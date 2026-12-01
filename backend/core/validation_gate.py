import json
from pathlib import Path
from core.workflow import execute
def validate(old,new):
    cases=sum([json.loads(Path("datasets/"+f).read_text()) for f in ["benchmark.json","regression_tests.json"]],[])
    results=[]
    for c in cases:
        a,b=[execute(c["task"],p) for p in [old,new]]
        ok=all(x.lower() in (b["answer"] or "").lower() for x in c["required"]) and set(c["tools"])<=set(t["tool"] for t in b["trace"]) and all(x["passed"] for x in b["reviews"]) and b["score"]>=a["score"]
        results.append({"task":c["task"],"baseline":a["score"],"candidate":b["score"],"passed":ok})
    return {"passed":all(r["passed"] for r in results),"results":results}
