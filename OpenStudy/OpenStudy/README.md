# OpenStudy
OpenStudy is a local open-source MVP for sharing educational resources. It supports SDG 4 (Quality Education) by exploring free access to learning materials. It is a DPG candidate concept, not a certified Digital Public Good.

## Run (Windows)
```powershell
py -m venv .venv
.venv\Scripts\python -m pip install -r requirements.txt
.venv\Scripts\python -m uvicorn app:app --reload
```
Open http://127.0.0.1:8000. Upload an original TXT, MD or PDF (up to 5 MB), search, filter and download it.

## Structure
`app.py`: FastAPI routes and SQLite storage; `templates/`: HTML; `static/`: CSS; `.github/`: dependency update configuration.

## Limitations
Local demo only; no accounts, moderation, malware scanning, or production deployment. Upload only material you have rights to share. Do not upload personal data. The software license does not automatically license uploaded content. Production use requires security, privacy, accessibility and content licensing review.

## Contributions
See CONTRIBUTING.md. MIT license applies to source code.

## AI disclosure
ChatGPT generated the initial implementation, documentation and pitch draft. The student must review, run, verify, publish and explain the project; record actual changes and contributions before submission.
