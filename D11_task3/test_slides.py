from itertools import combinations

from pptx import Presentation

from proposal_kit.slides import build_deck, load_content

CONTENT = load_content()


def words(proposal_id):
    return sum(len(n.split()) for n in CONTENT["slides"][proposal_id]["notes"])


def test_two_proposals_give_eight_slides_with_notes(tmp_path):
    path = tmp_path / "deck.pptx"
    build_deck([1, 5], path)
    slides = Presentation(str(path)).slides
    assert len(slides) == 8
    assert all(s.notes_slide.notes_text_frame.text for s in slides)


def test_any_pair_fits_five_minutes():
    # about 130 spoken words per minute
    for a, b in combinations(CONTENT["slides"], 2):
        assert 4 <= (words(a) + words(b)) / 130 <= 5, (a, b)


def test_every_proposal_answers_both_questions():
    for slide in CONTENT["slides"].values():
        assert slide["why_not_llm"] and slide["how_we_know"]
