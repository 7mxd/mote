import json
from pathlib import Path

APPROVALS_FILE = Path(__file__).resolve().parent.parent/"data/approvals.json"


def load_approvals():
    try:
        return json.loads(APPROVALS_FILE.read_text(encoding="utf-8"))
    except (FileNotFoundError, ValueError):
        return []


def approve_always(name): 
    approvals = load_approvals()
    approvals.append(name)
    APPROVALS_FILE.parent.mkdir(exist_ok=True)
    APPROVALS_FILE.write_text(json.dumps(approvals), encoding="utf-8")


def reset_approvals():
    APPROVALS_FILE.unlink(missing_ok=True)
    