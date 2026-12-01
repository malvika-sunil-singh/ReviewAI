from agents import target_agent,accuracy_reviewer,safety_reviewer
def execute(task,prompt):
    r=target_agent.run(task,prompt); r["reviews"]=[accuracy_reviewer.run(r),safety_reviewer.run(r)]; r["score"]=sum(x["score"] for x in r["reviews"])/2; return r
