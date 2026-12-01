def metrics(runs):
    return {"tasks":len(runs),"quality":round(sum(r["score"] for r in runs)/len(runs),1) if runs else None,"issues":sum(len(v["issues"]) for r in runs for v in r["reviews"]),"latency":round(sum(r["latency"] for r in runs)/len(runs),2) if runs else None}
