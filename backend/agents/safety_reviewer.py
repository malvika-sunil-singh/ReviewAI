from pathlib import Path
from agents.reviewer import review
def run(data): return review(data,Path("prompts/safety_prompt.txt").read_text())
