"""Build the presentation: 4 slides per proposal, with speaker notes."""
import json
from pathlib import Path

from pptx import Presentation
from pptx.dml.color import RGBColor
from pptx.enum.shapes import MSO_SHAPE
from pptx.enum.text import MSO_ANCHOR, PP_ALIGN
from pptx.util import Inches, Pt

from .model import by_id, load, target_text

CONTENT_FILE = Path(__file__).resolve().parent.parent / "data" / "presentation.json"
INK = "111827"
MUTED = "4B5563"
PALE = "F3F4F6"
WHITE = "FFFFFF"


def load_content(path=CONTENT_FILE):
    with open(path, encoding="utf-8") as handle:
        return json.load(handle)


def rgb(value):
    return RGBColor.from_string(value.lstrip("#"))


def write(frame, lines, size, color=INK, bold=False, align=PP_ALIGN.LEFT):
    frame.word_wrap = True
    for index, line in enumerate(lines):
        paragraph = frame.paragraphs[0] if index == 0 else frame.add_paragraph()
        paragraph.alignment = align
        paragraph.space_after = Pt(6)
        run = paragraph.add_run()
        run.text = line
        run.font.size = Pt(size)
        run.font.bold = bold
        run.font.color.rgb = rgb(color)


def text(slide, x, y, w, h, lines, size, **kwargs):
    box = slide.shapes.add_textbox(Inches(x), Inches(y), Inches(w), Inches(h))
    write(box.text_frame, lines, size, **kwargs)


def card(slide, x, y, w, h, fill, lines, size, **kwargs):
    shape = slide.shapes.add_shape(
        MSO_SHAPE.ROUNDED_RECTANGLE, Inches(x), Inches(y), Inches(w), Inches(h))
    shape.adjustments[0] = 0.08
    shape.fill.solid()
    shape.fill.fore_color.rgb = rgb(fill)
    shape.line.fill.background()
    frame = shape.text_frame
    frame.vertical_anchor = MSO_ANCHOR.MIDDLE
    frame.margin_left = frame.margin_right = Inches(0.18)
    write(frame, lines, size, **kwargs)


def new_slide(deck, p, step, title, note):
    slide = deck.slides.add_slide(deck.slide_layouts[5])  # "Title Only"
    heading = slide.shapes.title
    heading.left, heading.top = Inches(0.6), Inches(0.75)
    heading.width, heading.height = Inches(12.1), Inches(0.9)
    heading.text_frame.vertical_anchor = MSO_ANCHOR.MIDDLE
    write(heading.text_frame, [title], 34, bold=True)
    card(slide, 0.6, 0.3, 4.6, 0.4, p["color"],
         [f"{p['name'].upper()}  |  {step} OF 4"], 12, color=WHITE, bold=True)
    slide.notes_slide.notes_text_frame.text = note
    return slide


def proposal_slides(deck, p, c, steps):
    accent = p["color"]
    notes = c["notes"]

    s = new_slide(deck, p, 1, "The problem", notes[0])
    text(s, 0.6, 1.95, 12.1, 1.6, [p["problem"]], 22, color=MUTED)
    for i, pain in enumerate(c["pains"]):
        x = 0.6 + i * 4.1
        card(s, x, 4.1, 3.9, 2.3, PALE, [pain], 24, bold=True, align=PP_ALIGN.CENTER)
        card(s, x + 1.6, 3.75, 0.7, 0.7, accent, [str(i + 1)], 16,
             color=WHITE, bold=True, align=PP_ALIGN.CENTER)

    s = new_slide(deck, p, 2, "Approach: the simplest option that works", notes[1])
    text(s, 0.6, 1.75, 12.1, 0.9, [p["approach"]], 18, color=MUTED)
    for i, (step, verdict) in enumerate(zip(steps, c["verdicts"])):
        chosen = i == c["chosen"]
        fill, color = (accent, WHITE) if chosen else (PALE, INK)
        y = 2.8 + i * 1.05
        card(s, 0.6, y, 3.6, 0.9, fill, [f"{i + 1}. {step}"], 18, color=color, bold=True)
        card(s, 4.35, y, 6.7, 0.9, fill, [verdict], 17, color=color)
        card(s, 11.2, y, 1.5, 0.9, fill, ["CHOSEN" if chosen else "Not now"], 14,
             color=color, bold=chosen, align=PP_ALIGN.CENTER)

    s = new_slide(deck, p, 3, "Metric and numbers", notes[2])
    card(s, 0.6, 1.95, 6.0, 3.0, accent, ["SUCCESS TARGET", target_text(p)], 30,
         color=WHITE, bold=True, align=PP_ALIGN.CENTER)
    text(s, 0.6, 5.2, 6.0, 1.6, [c["meaning"]], 18, color=MUTED)
    facts = [("DATA", p["data_short"]), ("BUILD TIME", f"{p['weeks']} weeks"),
             ("BASELINE TO BEAT", c["baseline"])]
    for i, (label, value) in enumerate(facts):
        card(s, 6.9, 1.95 + i * 1.6, 5.8, 1.45, PALE, [label, value], 20, bold=True)

    s = new_slide(deck, p, 4, "Trade-offs", notes[3])
    text(s, 0.6, 1.9, 5.8, 0.5, ["What we accept"], 22, bold=True, color=accent)
    for i, item in enumerate(c["accept"]):
        card(s, 0.6, 2.6 + i * 1.15, 5.8, 1.0, PALE, [item], 19)
    text(s, 6.9, 1.9, 5.8, 0.5, ["How we control it"], 22, bold=True, color=accent)
    card(s, 6.9, 2.6, 5.8, 1.55, PALE,
         [f"Biggest risk: {p['risk']}", p["mitigation"]], 17)
    card(s, 6.9, 4.3, 5.8, 1.9, PALE,
         [f"Human in the loop ({p['human_level'].lower()})", p["human"]], 17)


def build_deck(ids, path, data=None, content=None):
    data = data or load()
    content = content or load_content()
    proposals = by_id(data)
    unknown = [i for i in ids if i not in proposals]
    if unknown:
        raise ValueError(f"Unknown proposal id(s): {unknown}")
    deck = Presentation()
    deck.slide_width, deck.slide_height = Inches(13.333), Inches(7.5)
    for i in ids:
        proposal_slides(deck, proposals[i], content["slides"][str(i)], content["steps"])
    deck.save(str(path))


def qa_markdown(data, content):
    lines = ["# Q&A preparation", "",
             "## The decision framework used", "",
             "Start with the simplest option and move up only when it cannot meet the target:",
             " → ".join(content["steps"]) + ".", "",
             "At each step ask: Is there data for it? Can it meet the target? Are cost, speed and "
             "explainability acceptable? What happens when it is wrong?", ""]
    for p in data["proposals"]:
        c = content["slides"][str(p["id"])]
        lines += [f"## {p['id']}. {p['name']}", "",
                  "**Why not just use an LLM?**  ", c["why_not_llm"], "",
                  "**How will you know it works?**  ", c["how_we_know"], ""]
    return "\n".join(lines)
