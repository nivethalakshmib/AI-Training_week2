"""Render the proposals and the comparison summary as one-page PDFs."""
from xml.sax.saxutils import escape

from reportlab.lib import colors
from reportlab.lib.pagesizes import A4, landscape
from reportlab.lib.styles import ParagraphStyle
from reportlab.lib.units import mm
from reportlab.pdfgen import canvas
from reportlab.platypus import Frame, Paragraph, Spacer, Table, TableStyle

from .model import by_id, target_text

INK = colors.HexColor("#111827")
MUTED = colors.HexColor("#6B7280")
PALE = colors.HexColor("#F3F4F6")
VALUE_COLORS = {"High": "#D1FAE5", "Medium": "#FEF3C7", "Low": "#E5E7EB"}


def style(size=9.5, bold=False, color=INK, **extra):
    return ParagraphStyle(
        "s", fontName="Helvetica-Bold" if bold else "Helvetica",
        fontSize=size, leading=size * 1.35, textColor=color, **extra)


def para(text, **kwargs):
    return Paragraph(escape(str(text)), style(**kwargs))


def header(c, size, color, kicker, title):
    width, height = size
    c.setFillColor(color)
    c.rect(0, height - 30 * mm, width, 30 * mm, fill=1, stroke=0)
    c.setFillColor(colors.white)
    c.setFont("Helvetica", 9)
    c.drawString(14 * mm, height - 11 * mm, kicker)
    c.setFont("Helvetica-Bold", 20)
    c.drawString(14 * mm, height - 22 * mm, title)


def fill_page(c, size, story):
    """Place the story in the page body; fail loudly if it does not fit."""
    width, height = size
    frame = Frame(14 * mm, 9 * mm, width - 28 * mm, height - 43 * mm,
                  leftPadding=0, rightPadding=0, topPadding=0, bottomPadding=0)
    frame.addFromList(story, c)
    if story:
        raise ValueError("Content does not fit on one page")
    c.showPage()


def proposal_page(c, p):
    accent = colors.HexColor(p["color"])
    header(c, A4, accent, f"PROJECT PROPOSAL {p['id']} OF 5", p["name"])
    width = A4[0] - 28 * mm

    cards = Table(
        [[para(label, size=8, color=MUTED) for label in ("NUMERIC TARGET", "BUILD TIME", "BUSINESS VALUE")],
         [para(v, size=11.5, bold=True) for v in (target_text(p), f"{p['weeks']} weeks", p["value"])]],
        colWidths=[width * 0.5, width * 0.22, width * 0.28])
    cards.setStyle(TableStyle([
        ("BACKGROUND", (0, 0), (-1, -1), PALE),
        ("LINEABOVE", (0, 0), (-1, 0), 2, accent),
        ("LEFTPADDING", (0, 0), (-1, -1), 8),
        ("BOTTOMPADDING", (0, -1), (-1, -1), 8),
    ]))
    story = [cards]

    def section(title, *texts):
        story.append(Spacer(1, 7))
        story.append(para(title.upper(), size=9, bold=True, color=accent))
        story.extend(para(t, size=10.5) for t in texts)

    section("Problem", p["problem"])
    section("Approach", p["approach"], "Why: " + p["why"])
    section("Data needed", p["data"])
    section("Success metric", f"{target_text(p)}. {p['evaluation']}")
    section("Build plan", *p["plan"])
    section("Trade-offs", *["• " + t for t in p["tradeoffs"]])
    section("Biggest risk", f"{p['risk']}. Mitigation: {p['mitigation']}")
    section("Human in the loop", f"{p['human_level']}: {p['human']}")
    section("Assumptions", *["• " + a for a in p["assumptions"]])
    fill_page(c, A4, story)


def summary_page(c, data):
    size = landscape(A4)
    header(c, size, INK, "TASK 2  |  ESTIMATION, PRIORITISATION, TRADE-OFFS", "Comparison Summary")
    width = size[0] - 28 * mm
    items = by_id(data)

    heads = ["Scenario", "Approach", "Data needed", "Metric", "Build time", "Biggest risk", "Business value"]
    rows = [[para(h, size=8.5, bold=True, color=colors.white) for h in heads]]
    for p in data["proposals"]:
        cells = [p["approach"], p["data_short"], target_text(p), f"{p['weeks']} weeks", p["risk"], p["value"]]
        rows.append([para(f"{p['id']}. {p['name']}", size=8.5, bold=True)] + [para(x, size=8.5) for x in cells])
    table = Table(rows, colWidths=[width * f for f in (.15, .24, .15, .15, .08, .13, .10)])
    rules = [
        ("BACKGROUND", (0, 0), (-1, 0), INK),
        ("VALIGN", (0, 0), (-1, -1), "MIDDLE"),
        ("LINEBELOW", (0, 0), (-1, -1), 0.5, colors.HexColor("#D1D5DB")),
    ]
    for row, p in enumerate(data["proposals"], start=1):
        rules.append(("LINEBEFORE", (0, row), (0, row), 4, colors.HexColor(p["color"])))
        rules.append(("BACKGROUND", (-1, row), (-1, row), colors.HexColor(VALUE_COLORS[p["value"]])))
    table.setStyle(TableStyle(rules))

    left = [para("RANKING: EASIEST TO HARDEST", size=10, bold=True)]
    left += [para(line, size=8.5) for line in data["ranking"]["justification"]]
    right = [para("HUMAN IN THE LOOP", size=10, bold=True)]
    for p in sorted(data["proposals"], key=lambda x: x["human_level"] != "Mandatory"):
        right.append(para(f"{p['name']} ({p['human_level'].lower()}): {p['human']}", size=8.5))
    lower = Table([[left, right]], colWidths=[width * .5, width * .5])
    lower.setStyle(TableStyle([("VALIGN", (0, 0), (-1, -1), "TOP"), ("LEFTPADDING", (0, 0), (0, -1), 0)]))

    first = items[data["build_first"]["id"]]
    decision = Table([[[
        para(f"BUILD FIRST: {first['name'].upper()}", size=11, bold=True),
        para(data["build_first"]["reason"], size=9)]]], colWidths=[width])
    decision.setStyle(TableStyle([
        ("BACKGROUND", (0, 0), (-1, -1), colors.HexColor("#ECFDF5")),
        ("LINEBEFORE", (0, 0), (0, -1), 4, colors.HexColor("#059669")),
        ("BOTTOMPADDING", (0, 0), (-1, -1), 8),
    ]))
    note = "Build times, targets and business values are planning estimates, not measured results."
    fill_page(c, size, [table, Spacer(1, 10), lower, Spacer(1, 10), decision,
                        Spacer(1, 6), para(note, size=8, color=MUTED)])


def write_proposal(path, p):
    c = canvas.Canvas(str(path), pagesize=A4, invariant=1)
    c.setTitle(p["name"])
    proposal_page(c, p)
    c.save()


def write_summary(path, data):
    c = canvas.Canvas(str(path), pagesize=landscape(A4), invariant=1)
    c.setTitle("Comparison Summary")
    summary_page(c, data)
    c.save()
