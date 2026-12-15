"""Check the proposals, then generate the Markdown and PDF documents."""
import sys
from pathlib import Path

from proposal_kit import checker, markdown, pdf
from proposal_kit.model import load

DOCS = Path(__file__).resolve().parent / "docs"


def main():
    data = load()
    failures = [f"{name}: {item}" for name, results in checker.check_all(data).items()
                for item, ok in results.items() if not ok]
    if not checker.check_ranking(data):
        failures.append("ranking: must list all 5 proposals with 5 justification lines")
    if failures:
        print("Checklist failed:\n" + "\n".join(failures))
        return 1

    DOCS.mkdir(exist_ok=True)
    for p in data["proposals"]:
        stem = f"{p['id']}-{p['slug']}"
        (DOCS / f"{stem}.md").write_text(markdown.proposal(p), encoding="utf-8")
        pdf.write_proposal(DOCS / f"{stem}.pdf", p)
    (DOCS / "comparison-summary.md").write_text(markdown.summary(data), encoding="utf-8")
    pdf.write_summary(DOCS / "comparison-summary.pdf", data)
    print("Checklist passed. Documents written to docs/")
    return 0


if __name__ == "__main__":
    sys.exit(main())
