from pathlib import Path
import sqlite3, uuid
from fastapi import FastAPI, Request, Form, UploadFile, File, HTTPException
from fastapi.responses import HTMLResponse, RedirectResponse, FileResponse
from fastapi.templating import Jinja2Templates
from fastapi.staticfiles import StaticFiles
BASE=Path(__file__).resolve().parent
UPLOAD=BASE/'uploads'; UPLOAD.mkdir(exist_ok=True)
DB=BASE/'study.db'
app=FastAPI(title='OpenStudy')
app.mount('/static', StaticFiles(directory=BASE/'static'), name='static')
templates=Jinja2Templates(directory=BASE/'templates')
SUBJECTS=['Computer Science','Mathematics','Economics','Languages','Other']
def connect():
    db=sqlite3.connect(DB); db.row_factory=sqlite3.Row; return db
with connect() as db:
    db.execute('CREATE TABLE IF NOT EXISTS materials (id INTEGER PRIMARY KEY, title TEXT NOT NULL, subject TEXT NOT NULL, description TEXT NOT NULL, filename TEXT NOT NULL, stored TEXT NOT NULL)')
@app.get('/', response_class=HTMLResponse)
def home(request:Request,q:str='',subject:str=''):
    with connect() as db:
        rows=db.execute('SELECT * FROM materials WHERE (title LIKE ? OR description LIKE ?) AND (? = \'\' OR subject = ?) ORDER BY id DESC',(f'%{q}%',f'%{q}%',subject,subject)).fetchall()
    return templates.TemplateResponse(request=request,name='index.html',context={'materials':rows,'subjects':SUBJECTS,'q':q,'subject':subject})
@app.post('/materials')
async def add(title:str=Form(...),subject:str=Form(...),description:str=Form(...),permission:bool=Form(False),file:UploadFile=File(...)):
    name=Path(file.filename or '').name
    if not permission or not title.strip() or len(title)>120 or len(description)>1000 or subject not in SUBJECTS or Path(name).suffix.lower() not in {'.pdf','.txt','.md'}:
        raise HTTPException(400,'Invalid input or missing sharing permission')
    data=await file.read(5*1024*1024+1)
    if not data or len(data)>5*1024*1024: raise HTTPException(400,'File must be 1 byte to 5 MB')
    stored=uuid.uuid4().hex+Path(name).suffix.lower(); (UPLOAD/stored).write_bytes(data)
    with connect() as db: db.execute('INSERT INTO materials(title,subject,description,filename,stored) VALUES(?,?,?,?,?)',(title.strip(),subject,description.strip(),name,stored))
    return RedirectResponse('/',status_code=303)
@app.get('/materials/{id}/download')
def download(id:int):
    with connect() as db: row=db.execute('SELECT * FROM materials WHERE id=?',(id,)).fetchone()
    if not row or not (UPLOAD/row['stored']).is_file(): raise HTTPException(404,'Material not found')
    return FileResponse(UPLOAD/row['stored'],filename=row['filename'],media_type='application/octet-stream')
