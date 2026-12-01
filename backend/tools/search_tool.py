from pathlib import Path
def search_manual(query: str):
    """Retrieve the demonstration equipment manual."""
    return Path("knowledge_base/manual.txt").read_text()
