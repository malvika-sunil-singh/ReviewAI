# ReviewAI
TECHgium proof of concept: tool-using industrial assistant, two rubric reviewers, stored traces, prompt proposals, regression gate, approval and rollback.

## Windows setup
Open two PowerShell terminals in the extracted ReviewAI folder.

Terminal 1:
```powershell
cd backend
python -m venv .venv
.\.venv\Scripts\python.exe -m pip install -r requirements.txt
```
Edit backend/.env and set GEMINI_API_KEY (https://aistudio.google.com/apikey). Set GEMINI_MODEL to a model available to your account.
```powershell
.\.venv\Scripts\python.exe -m uvicorn main:app --port 8000
```
Terminal 2:
```powershell
cd frontend
npm install
npm run dev
```
Open http://localhost:5173. API docs: http://localhost:8000/docs.

## Demo
Run the default task in Agent playground. Inspect traces and reviewers, generate a proposal, validate, approve if passed, then inspect versions and rollback. Validation makes many API calls. Data persists in SQLite. No fake performance scores are preloaded.

## Limitations
Local single-user prototype, not production security. Both reviewers use the same Gemini model with distinct rubrics; no independent-provider comparison yet. Equipment data is fictional. Search returns a small manual, not vector RAG. Three sample benchmark cases are insufficient for research claims; human-labelled reviewer calibration, safety testing, cost/token tracking, semantic clustering, authentication and automatic production monitoring remain future work. Rollback is manual. The gate uses simple string/tool checks and reviewer verdicts; human approval remains essential. No hidden model reasoning is collected. API availability and quota depend on your account.

## Tests
From backend: `python -m pytest` (after installing requirements). Never commit .env.
