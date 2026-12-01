from fastapi import FastAPI,HTTPException
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel
from pathlib import Path
import sqlite3,json,threading
from core.workflow import execute
from core.monitoring import metrics
from core.feedback_engine import summarize
from core.validation_gate import validate
from core.rollback import rollback
from agents.improvement_agent import propose
app=FastAPI(title="ReviewAI")
app.add_middleware(CORSMiddleware,allow_origins=["http://localhost:5173","http://127.0.0.1:5173"],allow_methods=["*"],allow_headers=["*"])
lock=threading.Lock()
def load():
    with sqlite3.connect("database/review.db") as db:
        db.execute("create table if not exists state (id integer primary key, data text)")
        row=db.execute("select data from state where id=1").fetchone()
        return json.loads(row[0]) if row else {"runs":[],"versions":[{"prompt":Path("prompts/target_prompt.txt").read_text(),"reason":"Initial"}],"proposal":None}
def save(s):
    with sqlite3.connect("database/review.db") as db: db.execute("insert or replace into state values (1,?)",(json.dumps(s),))
class Task(BaseModel): task:str
@app.get("/api/state")
def state():
    with lock:
        s=load(); return {**s,"metrics":metrics(s["runs"]),"errors":summarize(s["runs"])}
@app.post("/api/run")
def run(t:Task):
    with lock:
        try:
            s=load(); r=execute(t.task,s["versions"][-1]["prompt"]); r["version"]=len(s["versions"]); s["runs"].append(r); save(s); return r
        except Exception as e: raise HTTPException(400,str(e))
@app.post("/api/propose")
def proposal():
    with lock:
        try:
            s=load()
            if not s["runs"]: raise ValueError("Run a task first")
            s["proposal"]=propose(s["versions"][-1]["prompt"],summarize(s["runs"])); save(s); return s["proposal"]
        except Exception as e: raise HTTPException(400,str(e))
@app.post("/api/validate")
def validation():
    with lock:
        try:
            s=load(); p=s["proposal"]
            if not p: raise ValueError("Create a proposal first")
            p["validation"]=validate(s["versions"][-1]["prompt"],p["prompt"]); save(s); return p
        except Exception as e: raise HTTPException(400,str(e))
@app.post("/api/approve")
def approve():
    with lock:
        s=load(); p=s["proposal"]
        if not p or not p.get("validation",{}).get("passed"): raise HTTPException(400,"Validation must pass first")
        s["versions"].append({"prompt":p["prompt"],"reason":p.get("rationale","Approved")}); s["proposal"]=None; save(s); return s
@app.post("/api/rollback")
def restore():
    with lock:
        s=load()
        try: rollback(s); save(s); return s
        except ValueError as e: raise HTTPException(400,str(e))
