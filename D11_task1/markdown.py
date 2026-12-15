"""Render the same content as Markdown, for reading directly on GitHub."""
from .model import by_id, target_text


def bullets(items):
    return "\n".join(f"- {item}" for item in items)


def proposal(p):
    return f"""# Proposal {p['id']}: {p['name']}

| Numeric target | Build time | Business value |
|---|---|---|
| **{target_text(p)}** | {p['weeks']} weeks | {p['value']}: {p['value_why']} |

## Problem
{p['problem']}

## Approach
{p['approach']}

**Why:** {p['why']}

## Data needed
{p['data']}

## Success metric
{target_text(p)}. {p['evaluation']}

## Build plan
{bullets(p['plan'])}

## Trade-offs
{bullets(p['tradeoffs'])}

## Biggest risk
{p['risk']}. Mitigation: {p['mitigation']}

## Human in the loop
{p['human_level']}: {p['human']}

## Assumptions
{bullets(p['assumptions'])}
"""


def summary(data):
    lines = [
        "# Comparison Summary", "",
        "| Scenario | Approach | Data needed | Metric | Build time | Biggest risk | Business value |",
        "|---|---|---|---|---|---|---|",
    ]
    for p in data["proposals"]:
        lines.append(f"| {p['id']}. {p['name']} | {p['approach']} | {p['data_short']} | "
                     f"{target_text(p)} | {p['weeks']} weeks | {p['risk']} | {p['value']} |")
    lines += ["", "## Ranking: easiest to hardest", ""]
    lines += [line + "  " for line in data["ranking"]["justification"]]
    lines += ["", "## Human in the loop", ""]
    lines += [f"- **{p['name']}** ({p['human_level'].lower()}): {p['human']}" for p in data["proposals"]]
    first = by_id(data)[data["build_first"]["id"]]
    lines += ["", f"## Build first: {first['name']}", "", data["build_first"]["reason"], "",
              "_Build times, targets and business values are planning estimates, not measured results._", ""]
    return "\n".join(lines)
