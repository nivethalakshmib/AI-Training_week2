#!/usr/bin/env python3
"""Checklist checker for ML proposals (Markdown).

Checks each proposal for:
  1. Problem clear          -> '## Problem' present, >= 25 words
  2. Approach justified     -> '## Approach' present and contains a justification
                               word (because / since / fits / handle / ...) and a baseline
  3. Data needs realistic   -> '## Data' present and contains a number
  4. Metric measurable      -> '## Metric' with a bold numeric target (>, >=, <, <=)
  5. Build time realistic   -> '## Build' with a duration in weeks
  6. Trade-offs honest      -> '## Trade-offs' with >= 2 bullet points
  +  Assumptions last       -> '## Assumptions' is the LAST section, >= 3 items
  +  One page               -> <= 450 words and <= 70 lines

Usage:
  python tools/check_proposals.py proposals/            # report
  python tools/check_proposals.py proposals/ --readme   # also write README.md index
Exit code 1 if any proposal fails.
"""
import re
import sys
from pathlib import Path

MAX_WORDS, MAX_LINES = 450, 70
TARGET_RE = re.compile(r"\*\*[^*]*?(>=|<=|>|<|above|below)\s*\$?\d[\d.,]*[^*]*?\*\*", re.I)
JUSTIFY_RE = re.compile(r"\b(because|since|fits?|handles?|capture[s]?|strong|works?|improves?|give[s]?)\b", re.I)


def sections(text):
    """Return ordered {heading: body} for '## ' sections."""
    parts = re.split(r"^## +(.+)$", text, flags=re.M)
    # keep the heading text inside the body so "## Build Time (6 weeks)" counts
    return [(n, n + "\n" + b) for n, b in zip(parts[1::2], parts[2::2])]


def find(secs, prefix):
    for name, body in secs:
        if name.lower().startswith(prefix):
            return body
    return None


def bullets(body):
    return re.findall(r"^\s*(?:[-*]|\d+\.)\s+\S", body, flags=re.M)


def check(path):
    text = path.read_text(encoding="utf-8")
    secs = sections(text)
    res = {}

    prob = find(secs, "problem")
    res["Problem clear"] = bool(prob) and len(prob.split()) >= 25

    app = find(secs, "approach")
    res["Approach justified"] = bool(app) and bool(JUSTIFY_RE.search(app)) and "baseline" in app.lower()

    data = find(secs, "data")
    res["Data realistic"] = bool(data) and bool(re.search(r"\d", data))

    met = find(secs, "metric")
    res["Metric numeric"] = bool(met) and bool(TARGET_RE.search(met))

    build = find(secs, "build")
    res["Build time (weeks)"] = bool(build) and bool(re.search(r"\d+\s*weeks?", build, re.I))

    trade = find(secs, "trade")
    res["Trade-offs honest"] = bool(trade) and len(bullets(trade)) >= 2

    assum = find(secs, "assumptions")
    last_ok = bool(secs) and secs[-1][0].lower().startswith("assumptions")
    res["Assumptions last"] = bool(assum) and last_ok and len(bullets(assum)) >= 3

    words = len(re.findall(r"\S+", text))
    lines = len(text.splitlines())
    res["One page"] = words <= MAX_WORDS and lines <= MAX_LINES
    return res, words


def main():
    args = [a for a in sys.argv[1:] if not a.startswith("--")]
    folder = Path(args[0] if args else "proposals")
    files = sorted(folder.glob("*.md"))
    if not files:
        sys.exit(f"No .md files in {folder}")

    failed, rows = 0, []
    for f in files:
        res, words = check(f)
        title = f.read_text(encoding="utf-8").splitlines()[0].lstrip("# ").strip()
        ok = all(res.values())
        failed += not ok
        print(f"\n{'PASS' if ok else 'FAIL'}  {f.name}  ({words} words)")
        for k, v in res.items():
            print(f"   [{'x' if v else ' '}] {k}")
        target = re.search(r"\*\*(.+?)\*\*", find(sections(f.read_text(encoding='utf-8')), "metric") or "")
        rows.append((f.name, title, target.group(1).replace("Primary: ", "") if target else "n/a"))

    print(f"\n{len(files) - failed}/{len(files)} proposals pass.")

    if "--readme" in sys.argv:
        lines = ["# ML Project Proposals", "",
                 "Five one-page proposals, each with a numeric target and stated assumptions.", "",
                 "| # | Proposal | Target |", "|---|----------|--------|"]
        for i, (fn, t, tg) in enumerate(rows, 1):
            lines.append(f"| {i} | [{t.split(': ', 1)[-1]}](proposals/{fn}) | {tg} |")
        lines += ["", "## Check them", "", "```bash", "python tools/check_proposals.py proposals/ --readme", "```", ""]
        Path("README.md").write_text("\n".join(lines), encoding="utf-8")
        print("README.md written.")
    sys.exit(1 if failed else 0)


if __name__ == "__main__":
    main()
