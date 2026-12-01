def rollback(state):
    if len(state["versions"])<2: raise ValueError("No previous version")
    state["versions"].append({"prompt":state["versions"][-2]["prompt"],"reason":"Rollback"}); state["proposal"]=None
