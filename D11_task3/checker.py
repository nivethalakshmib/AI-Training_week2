"""Automated review checklist.

Checks that each item is present and well formed. It cannot judge whether an
argument is convincing; that still needs a human reviewer.
"""
from numbers import Real

TEXT_FIELDS = {
    "problem clear": ("problem",),
    "approach justified": ("approach", "why"),
    "data needs realistic": ("data",),
}


def check(p):
    """Return {checklist item: passed} for one proposal."""
    results = {
        item: all(len(p.get(field, "").split()) >= 5 for field in fields)
        for item, fields in TEXT_FIELDS.items()
    }
    target = p.get("target")
    results["metric measurable"] = (
        isinstance(target, Real)
        and p.get("operator") in (">=", "<=")
        and bool(p.get("evaluation"))
    )
    weeks = p.get("weeks", 0)
    results["build time realistic"] = 1 <= weeks <= 12 and len(p.get("plan", [])) >= 3
    results["trade-offs honest"] = len(p.get("tradeoffs", [])) >= 2 and bool(p.get("mitigation"))
    results["assumptions listed"] = len(p.get("assumptions", [])) >= 3
    return results


def check_all(data):
    return {p["name"]: check(p) for p in data["proposals"]}


def check_ranking(data):
    """The ranking must list every proposal once, with exactly 5 lines."""
    ids = sorted(p["id"] for p in data["proposals"])
    ranking = data["ranking"]
    return sorted(ranking["order"]) == ids and len(ranking["justification"]) == 5
