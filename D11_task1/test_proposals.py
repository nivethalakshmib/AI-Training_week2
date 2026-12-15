import copy

from pypdf import PdfReader

from proposal_kit import checker, pdf
from proposal_kit.model import load, target_text

DATA = load()


def test_five_proposals_pass_checklist():
    assert len(DATA["proposals"]) == 5
    for name, results in checker.check_all(DATA).items():
        assert all(results.values()), (name, results)


def test_missing_numeric_target_is_caught():
    broken = copy.deepcopy(DATA["proposals"][0])
    broken["target"] = "good"
    assert not checker.check(broken)["metric measurable"]


def test_ranking_is_complete_and_matches_build_time():
    assert checker.check_ranking(DATA)
    weeks = {p["id"]: p["weeks"] for p in DATA["proposals"]}
    ordered = [weeks[i] for i in DATA["ranking"]["order"]]
    assert ordered == sorted(ordered)


def test_target_formatting():
    assert target_text(DATA["proposals"][0]) == "Macro-F1 ≥ 0.85"


def test_every_pdf_is_one_page(tmp_path):
    for p in DATA["proposals"]:
        path = tmp_path / f"{p['id']}.pdf"
        pdf.write_proposal(path, p)
        assert len(PdfReader(path).pages) == 1
    path = tmp_path / "summary.pdf"
    pdf.write_summary(path, DATA)
    assert len(PdfReader(path).pages) == 1
