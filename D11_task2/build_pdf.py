#!/usr/bin/env python3
"""Render the Markdown proposals as a designed one-page-each PDF.
Usage: python tools/build_pdf.py proposals/ ML_Proposals.pdf
Markdown stays the single source of truth; this script only styles it."""
import re, sys
from pathlib import Path
from xml.sax.saxutils import escape
from reportlab.lib.pagesizes import A4
from reportlab.lib import colors
from reportlab.lib.styles import ParagraphStyle
from reportlab.pdfgen import canvas
from reportlab.platypus import Paragraph, Spacer, Table, TableStyle, KeepInFrame, Flowable

W, H = A4
M = 34
PALETTE = ["#0F766E", "#15803D", "#B45309", "#4338CA", "#BE123C"]
INK, MUTED = colors.HexColor("#1F2937"), colors.HexColor("#6B7280")

def md(t):
    t = escape(t)
    t = re.sub(r"\*\*(.+?)\*\*", r"<b>\1</b>", t)
    return t

def st(name, size, lead=None, color=INK, font="Helvetica", **kw):
    return ParagraphStyle(name, fontName=font, fontSize=size, leading=lead or size * 1.35, textColor=color, **kw)

BODY = st("b", 10.8, 14.6, spaceAfter=5)
SMALL = st("s", 9.8, 13, spaceAfter=3)
HANG = ParagraphStyle("h", parent=SMALL, leftIndent=12, firstLineIndent=-12, spaceAfter=3)

class SectionTitle(Flowable):
    def __init__(self, text, color, w):
        super().__init__(); self.t, self.c, self.w = text.upper(), color, w
    def wrap(self, aw, ah): return self.w, 22
    def draw(self):
        c = self.canv
        c.setFillColor(self.c); c.rect(0, 5, 4, 12, stroke=0, fill=1)
        c.setFont("Helvetica-Bold", 9.5); c.drawString(10, 8, self.t)

def parse(path):
    lines = path.read_text(encoding="utf-8").splitlines()
    title = lines[0].lstrip("# ").strip()
    secs, cur = {}, None
    for ln in lines[1:]:
        if ln.startswith("## "): cur = ln[3:].strip(); secs[cur] = []
        elif cur and ln.strip(): secs[cur].append(ln.rstrip())
    return title, secs

def key(secs, p):
    return next(k for k in secs if k.lower().startswith(p))

def is_b(l): return bool(re.match(r"\s*(?:[-*]|\d+\.)\s+", l))
def strip_b(l): return re.sub(r"^\s*(?:[-*]|\d+\.)\s+", "", l)

def text_flow(lines, w, style=BODY):
    out = []
    for l in lines:
        if is_b(l): out.append(Paragraph(md(strip_b(l)), style, bulletText="\u2022"))
        else: out.append(Paragraph(md(l), style))
    return out

def bullets_flow(lines, color, style=BODY):
    s = ParagraphStyle("bl", parent=style, leftIndent=11, bulletIndent=1, bulletColor=color)
    return [Paragraph(md(strip_b(l)), s, bulletText="\u2022") for l in lines if is_b(l)]

def draw_flow(c, flows, x, ytop, w, ybottom, label=""):
    """Draw flowables top-down from ytop; warn if they run past ybottom."""
    y = ytop
    for f in flows:
        _, fh = f.wrap(w, 10000)
        y -= fh
        f.drawOn(c, x, y)
        y -= f.getSpaceAfter()
    if y < ybottom:
        print(f"WARNING: {label} overflows by {ybottom - y:.0f}pt")

def page(c, idx, total, path, color_hex):
    col = colors.HexColor(color_hex)
    tint = colors.HexColor(color_hex + "14") if False else colors.Color(col.red, col.green, col.blue, alpha=0.09)
    title, secs = parse(path)
    name = title.split(": ", 1)[-1]
    # ---- header
    hh = 128
    c.setFillColor(col); c.rect(0, H - hh, W, hh, stroke=0, fill=1)
    c.setFillColor(colors.Color(1, 1, 1, alpha=0.12)); c.circle(W - 40, H - 20, 90, stroke=0, fill=1)
    c.setFillColor(colors.white); c.setFont("Helvetica-Bold", 9)
    c.drawString(M, H - 34, f"ML PROPOSAL  {idx:02d} / {total:02d}")
    ts = st("t", 24, 28, colors.white, "Helvetica-Bold")
    p = Paragraph(escape(name), ts); pw, ph = p.wrap(W - 2 * M - 215, 90); p.drawOn(c, M, H - 52 - ph)
    # target badge
    mk = key(secs, "metric")
    prim = next(l for l in secs[mk] if "**" in l)
    target = re.sub(r"^.*?\*\*(.+?)\*\*.*$", r"\1", prim).replace("Primary: ", "")
    bx, bw, bh = W - M - 190, 190, 78
    c.setFillColor(colors.white); c.roundRect(bx, H - 38 - bh, bw, bh, 8, stroke=0, fill=1)
    c.setFillColor(MUTED); c.setFont("Helvetica-Bold", 7.5); c.drawString(bx + 12, H - 38 - 16, "SUCCESS TARGET")
    tp = Paragraph(escape(target), st("tg", 14, 17, col, "Helvetica-Bold"))
    tw, th = tp.wrap(bw - 24, bh - 26); tp.drawOn(c, bx + 12, H - 38 - 22 - th)
    # ---- body
    top = H - hh - 18; bottom = 172
    gap = 16; lw = (W - 2 * M - gap) * 0.54; rw = W - 2 * M - gap - lw
    # left
    L = []
    for p_, label in (("problem", "The problem"), ("approach", "Approach & why"), ("data", "Data we need")):
        k = key(secs, p_)
        L += [SectionTitle(label, col, lw), *text_flow(secs[k], lw), Spacer(1, 12)]
    draw_flow(c, L, M, top, lw, bottom, f"{path.name} left")
    # right
    R = []
    sec_lines = secs[mk]
    sec_flow = [Paragraph(md(l), SMALL) if not is_b(l) else Paragraph(md(strip_b(l)), SMALL, bulletText="\u2022") for l in sec_lines]
    card = Table([[sec_flow]], colWidths=[rw])
    card.setStyle(TableStyle([("BACKGROUND", (0, 0), (-1, -1), tint), ("BOX", (0, 0), (-1, -1), 0.8, col),
                              ("LEFTPADDING", (0, 0), (-1, -1), 9), ("RIGHTPADDING", (0, 0), (-1, -1), 9),
                              ("TOPPADDING", (0, 0), (-1, -1), 7), ("BOTTOMPADDING", (0, 0), (-1, -1), 5)]))
    R += [SectionTitle("How we measure", col, rw), card, Spacer(1, 14)]
    bk = key(secs, "build")
    dur = re.search(r"\(([^)]*)\)", bk); dur = dur.group(1).replace("weeks", "wks").replace("engineers", "eng").replace("engineer", "eng") if dur else ""
    steps = re.split(r"(Wk [\d\-]+):", " ".join(secs[bk]))
    pairs = [(steps[i].strip(), steps[i + 1].strip()) for i in range(1, len(steps) - 1, 2)]
    rows = [[Paragraph(f"<b>{a}</b>", st("w", 8.4, 10, colors.white, alignment=1)), Paragraph(md(b[:1].upper() + b[1:]), SMALL)] for a, b in pairs]
    tl = Table(rows, colWidths=[48, rw - 48], hAlign="LEFT")
    ts_ = [("VALIGN", (0, 0), (-1, -1), "MIDDLE"), ("BACKGROUND", (0, 0), (0, -1), col),
           ("LINEBELOW", (0, 0), (-1, -2), 2, colors.white), ("TOPPADDING", (0, 0), (-1, -1), 3),
           ("BOTTOMPADDING", (0, 0), (-1, -1), 3), ("LEFTPADDING", (1, 0), (1, -1), 7)]
    tl.setStyle(TableStyle(ts_))
    R += [SectionTitle(f"Build time  \u00b7  {dur}", col, rw), tl, Spacer(1, 14)]
    tk = key(secs, "trade")
    R += [SectionTitle("Honest trade-offs", col, rw), *bullets_flow(secs[tk], col, SMALL)]
    draw_flow(c, R, M + lw + gap, top, rw, bottom, f"{path.name} right")
    # ---- assumptions footer
    ak = key(secs, "assumptions"); items = [strip_b(l) for l in secs[ak] if is_b(l)]
    fh = 128; fy = 34
    c.setFillColor(colors.HexColor("#F3F4F6")); c.roundRect(M, fy, W - 2 * M, fh, 8, stroke=0, fill=1)
    c.setFillColor(col); c.rect(M, fy, 4, fh, stroke=0, fill=1)
    c.setFillColor(INK); c.setFont("Helvetica-Bold", 9.5); c.drawString(M + 16, fy + fh - 17, "ASSUMPTIONS WE MADE")
    half = (len(items) + 1) // 2; cw = (W - 2 * M - 44) / 2
    for ci, chunk in enumerate((items[:half], items[half:])):
        fl = [Paragraph(f"<b>{i + 1 + ci * half}.</b> {md(t)}", HANG)
              for i, t in enumerate(chunk)]
        draw_flow(c, fl, M + 16 + ci * (cw + 12), fy + fh - 28, cw, fy + 4, f"{path.name} assumptions")
    c.setFillColor(MUTED); c.setFont("Helvetica", 7.5)
    c.drawString(M, 20, "ML Project Proposals  \u00b7  one page each  \u00b7  every proposal has a numeric target")
    c.drawRightString(W - M, 20, f"{idx} / {total}")

def main():
    folder = Path(sys.argv[1] if len(sys.argv) > 1 else "proposals")
    out = sys.argv[2] if len(sys.argv) > 2 else "ML_Proposals.pdf"
    files = sorted(folder.glob("*.md"))
    c = canvas.Canvas(out, pagesize=A4); c.setTitle("ML Project Proposals")
    for i, f in enumerate(files, 1):
        page(c, i, len(files), f, PALETTE[(i - 1) % len(PALETTE)]); c.showPage()
    c.save(); print(f"Wrote {out} ({len(files)} pages)")

if __name__ == "__main__":
    main()
