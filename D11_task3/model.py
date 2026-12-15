"""Load proposal data and format shared values."""
import json
from pathlib import Path

DATA_FILE = Path(__file__).resolve().parent.parent / "data" / "proposals.json"


def load(path=DATA_FILE):
    with open(path, encoding="utf-8") as handle:
        return json.load(handle)


def target_text(p):
    """Human-readable numeric target, e.g. 'Macro-F1 >= 0.85'."""
    sign = {">=": "≥", "<=": "≤"}[p["operator"]]
    value = f"{p['target']:.2f}" if p["unit"] == "" else f"{p['target']}{p['unit']}"
    return f"{p['metric']} {sign} {value}"


def by_id(data):
    return {p["id"]: p for p in data["proposals"]}
