"""Build the 5-minute presentation for any 2 proposals.

Usage: python build_slides.py 1 5     (proposal numbers assigned by the trainer)
"""
import argparse
from pathlib import Path

from proposal_kit.model import load
from proposal_kit.slides import build_deck, load_content, qa_markdown

ROOT = Path(__file__).resolve().parent


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("ids", type=int, nargs=2, choices=range(1, 6), help="two proposal numbers")
    ids = parser.parse_args().ids
    if ids[0] == ids[1]:
        parser.error("choose two different proposals")
    out = ROOT / "presentation"
    out.mkdir(exist_ok=True)
    path = out / f"proposals-{ids[0]}-and-{ids[1]}.pptx"
    build_deck(ids, path)
    build_deck([1, 2, 3, 4, 5], out / "all-proposals.pptx")
    (ROOT / "docs" / "qa-prep.md").write_text(qa_markdown(load(), load_content()), encoding="utf-8")
    print(f"Wrote {path.name}, all-proposals.pptx and docs/qa-prep.md")


if __name__ == "__main__":
    main()
