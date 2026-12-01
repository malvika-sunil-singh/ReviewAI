from collections import Counter
def summarize(runs):
    return dict(Counter(str(i) for r in runs for review in r["reviews"] for i in review["issues"]))
