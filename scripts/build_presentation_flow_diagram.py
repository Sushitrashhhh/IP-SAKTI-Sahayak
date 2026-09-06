"""Render the pipeline flowchart for the SIH slide deck.

The deck's Technical Approach slide carries a boxes-and-arrows flowchart in a
pale-pastel palette. The diagrams in build_architecture_diagrams.py are for the
written documentation -- they are dense, list-shaped, and read badly from the
back of a hall. This one is drawn to the deck's own visual grammar so it can
replace the placeholder flowchart without the slide looking assembled from two
different documents.

What it shows that the placeholder did not:

  * The router runs BEFORE retrieval, on two axes at once.
  * There are three request paths out of it, and only ONE of them reaches a
    language model. Colour carries that: green boxes are deterministic, the
    single amber box is the model, and the gate sits directly beneath it.
  * Escalation is a rendered packet, not a transmission.

  python scripts/build_presentation_flow_diagram.py
"""
from __future__ import annotations

import sys
from pathlib import Path

import pymupdf

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT))

from scripts.build_architecture_diagrams import R, _latin1, text  # noqa: E402

OUTDIR = ROOT / "docs"
DPI = 300

# Portrait-ish, to sit in the left half of a 16:9 slide exactly as the
# placeholder flowchart does.
W, H = 660, 772

INK = (0.10, 0.11, 0.12)
MUTED = (0.42, 0.45, 0.46)
ARROW = (0.55, 0.58, 0.60)

# The deck's palette. Pale fill, saturated text, matching border -- so a box
# reads as a category at a glance and as a label on inspection.
GREY = ((0.965, 0.969, 0.973), (0.72, 0.75, 0.78), (0.20, 0.22, 0.25))
BLUE = ((0.878, 0.925, 0.976), (0.55, 0.70, 0.88), (0.11, 0.35, 0.62))
PURPLE = ((0.929, 0.906, 0.965), (0.70, 0.63, 0.85), (0.39, 0.24, 0.60))
GREEN = ((0.886, 0.949, 0.906), (0.55, 0.78, 0.62), (0.09, 0.42, 0.24))
AMBER = ((0.996, 0.953, 0.867), (0.90, 0.75, 0.42), (0.60, 0.38, 0.04))
RED = ((0.988, 0.906, 0.902), (0.90, 0.62, 0.58), (0.65, 0.15, 0.12))
ORANGE = ((0.996, 0.925, 0.855), (0.93, 0.72, 0.45), (0.63, 0.35, 0.05))


def node(page, x, y, w, h, palette, title, sub="", *, title_size=9.4):
    fill, line, head = palette
    page.draw_rect(R(x, y, w, h), color=line, fill=fill, width=1.1,
                   radius=0.10)
    if sub:
        text(page, R(x + 7, y + 7, w - 14, 14), title,
             size=title_size, font="hebo", color=head, align=1)
        text(page, R(x + 6, y + 7 + title_size + 3, w - 12,
                     h - title_size - 12), sub,
             size=6.9, color=MUTED, align=1, lh=1.22)
    else:
        text(page, R(x + 7, y + h / 2 - title_size * 0.72, w - 14,
                     title_size * 1.7), title,
             size=title_size, font="hebo", color=head, align=1)


def down(page, x, y0, y1, *, dashed=False):
    page.draw_line(pymupdf.Point(x, y0), pymupdf.Point(x, y1),
                   color=ARROW, width=1.15,
                   dashes="[2 2] 0" if dashed else None)
    page.draw_polyline([pymupdf.Point(x - 4, y1 - 4.5), pymupdf.Point(x, y1),
                        pymupdf.Point(x + 4, y1 - 4.5)],
                       color=ARROW, width=1.15)


def elbow(page, x0, y0, x1, y1, *, mid=None):
    """Down, across, down again -- the shape the deck's own arrows use."""
    m = mid if mid is not None else (y0 + y1) / 2
    page.draw_line(pymupdf.Point(x0, y0), pymupdf.Point(x0, m),
                   color=ARROW, width=1.15)
    page.draw_line(pymupdf.Point(x0, m), pymupdf.Point(x1, m),
                   color=ARROW, width=1.15)
    down(page, x1, m, y1)


def tag(page, x, y, label, palette, *, size=6.4):
    """A small pill. Used only for the no-model / model distinction."""
    fill, line, head = palette
    drawn = _latin1(label)
    w = pymupdf.get_text_length(drawn, fontname="hebo", fontsize=size) + 12
    h = size + 6.6
    page.draw_rect(R(x - w / 2, y, w, h), color=line, fill=fill, width=0.9,
                   radius=0.45)
    text(page, R(x - w / 2, y + 2.6, w, h - 2), drawn, size=size, font="hebo",
         color=head, align=1)


def note(page, x, y, w, s, *, align=1):
    text(page, R(x, y, w, 22), s, size=6.8, color=MUTED, align=align, lh=1.25)


def draw(page) -> None:
    cx = W / 2

    # --- the spine ---------------------------------------------------------
    node(page, cx - 95, 16, 190, 40, GREY, "Input",
         "any of 11 languages")
    down(page, cx, 56, 76)

    node(page, cx - 140, 76, 280, 48, BLUE,
         "Language + Concept Resolution",
         "lay phrasing -> statutory vocabulary  |  Bhashini translates for "
         "search only")
    down(page, cx, 124, 146)

    node(page, cx - 140, 146, 280, 48, BLUE,
         "Classifier + Jurisdiction Router",
         "product category and India / International, decided BEFORE retrieval")

    # --- the fan-out -------------------------------------------------------
    # Three paths, and the whole argument of the diagram is that only the
    # middle one reaches a model.
    lx, mx, rx = 108, cx, W - 108
    page.draw_line(pymupdf.Point(cx, 194), pymupdf.Point(cx, 214),
                   color=ARROW, width=1.15)
    page.draw_line(pymupdf.Point(lx, 214), pymupdf.Point(rx, 214),
                   color=ARROW, width=1.15)
    for x in (lx, mx, rx):
        down(page, x, 214, 236)

    node(page, lx - 92, 236, 184, 54, GREEN, "SUTRA Rule Engine",
         "declarative rules on resolved facts; every finding bound to a "
         "section and page")
    node(page, mx - 86, 236, 172, 54, GREEN, "SAMHITA Retrieval",
         "hybrid lexical + semantic over 3,491 provisions")
    node(page, rx - 92, 236, 184, 54, GREEN, "SAMBANDHA Graph",
         "walks species / TK / IP relations retrieval cannot reach")

    tag(page, lx, 296, "NO MODEL", GREEN)
    tag(page, rx, 296, "NO MODEL", GREEN)

    # --- the one model step, and its gate ----------------------------------
    down(page, mx, 290, 322)
    node(page, mx - 86, 322, 172, 44, AMBER, "LLM Draft",
         "phrases only what was retrieved")
    tag(page, mx, 370, "THE ONLY MODEL STEP", AMBER)

    down(page, mx, 384, 408)
    node(page, mx - 130, 408, 260, 48, RED, "PRAMANA Citation Verifier",
         "every sentence checked against its cited span; unsupported text "
         "deleted before display")

    # --- converge on one bus -----------------------------------------------
    # All three paths meet, and the request leaves as exactly one of two
    # things. Answer and Abstain are SIBLINGS: drawn in sequence they would
    # read as "answer, then abstain", which is the opposite of the claim.
    bus = 486
    for x in (lx, rx):
        page.draw_line(pymupdf.Point(x, 310), pymupdf.Point(x, bus),
                       color=ARROW, width=1.15)
    page.draw_line(pymupdf.Point(mx, 456), pymupdf.Point(mx, bus),
                   color=ARROW, width=1.15)
    page.draw_line(pymupdf.Point(lx, bus), pymupdf.Point(rx, bus),
                   color=ARROW, width=1.15)

    ax, bx = cx - 135, cx + 135
    down(page, ax, bus, 516)
    down(page, bx, bus, 516)
    note(page, ax - 90, 494, 84, "carried by the cited text", align=2)
    note(page, bx + 6, 494, 90, "nothing carries it", align=0)

    node(page, ax - 105, 516, 210, 48, GREEN, "Answer",
         "cited to section and page, badged with its legal layer")
    node(page, bx - 105, 516, 210, 48, ORANGE, "Abstain",
         "no authority in the corpus -> say so, and say why")

    # --- escalation --------------------------------------------------------
    # Dashed from Answer, solid from Abstain: an abstention ALWAYS offers a
    # route to a human, a good answer only sometimes needs one.
    page.draw_line(pymupdf.Point(ax, 564), pymupdf.Point(ax, 590),
                   color=ARROW, width=1.15, dashes="[2 2] 0")
    page.draw_line(pymupdf.Point(ax, 590), pymupdf.Point(cx - 40, 590),
                   color=ARROW, width=1.15, dashes="[2 2] 0")
    down(page, cx - 40, 590, 606)
    elbow(page, bx, 564, cx + 40, 606, mid=590)

    node(page, cx - 130, 606, 260, 48, PURPLE, "SAMPARK Escalation",
         "12 routes, each verified against the provision establishing the "
         "office")
    down(page, cx, 654, 678)

    node(page, cx - 95, 678, 190, 42, GREY, "Human Expert",
         "user carries the packet; nothing is transmitted")

    note(page, 24, 728, W - 48,
         "Green = deterministic, no language model.   Amber = the model may "
         "phrase text, and the gate below it runs on every sentence.")
    note(page, 24, 744, W - 48,
         "35 primary-source instruments  |  3,491 provisions  |  14/14 rules "
         "verified verbatim against the source PDFs")


# ============================================================== compact =====
# Titles only, tighter arrows, smaller canvas.
#
# The captioned version above explains itself on the page; this one does not,
# and is the better slide for it. A presenter has sixty seconds and a laser
# pointer, and a box the audience is reading is a box they are not listening
# over. Same structure, same colour argument, nothing to read.
#
# Note that shrinking the canvas makes the type BIGGER, not smaller: the
# diagram is scaled to the same width on the slide either way, so a 520pt-wide
# drawing at 8.4pt renders larger than a 660pt-wide one at 9.4pt.
CW, CH = 520, 474


def draw_compact(page) -> None:
    cx = CW / 2
    h = 30                                  # every box, so the rhythm is even

    def n(x, y, w, palette, title):
        node(page, x - w / 2, y, w, h, palette, title, title_size=8.4)

    n(cx, 14, 130, GREY, "Input")
    down(page, cx, 44, 60)
    n(cx, 60, 220, BLUE, "Language + Concept Resolution")
    down(page, cx, 90, 106)
    n(cx, 106, 220, BLUE, "Classifier + Jurisdiction Router")

    lx, mx, rx = 85, cx, CW - 85
    page.draw_line(pymupdf.Point(cx, 136), pymupdf.Point(cx, 150),
                   color=ARROW, width=1.15)
    page.draw_line(pymupdf.Point(lx, 150), pymupdf.Point(rx, 150),
                   color=ARROW, width=1.15)
    for x in (lx, mx, rx):
        down(page, x, 150, 166)

    n(lx, 166, 128, GREEN, "SUTRA Rule Engine")
    n(mx, 166, 128, GREEN, "SAMHITA Retrieval")
    n(rx, 166, 138, GREEN, "SAMBANDHA Graph")

    down(page, mx, 196, 212)
    n(mx, 212, 128, AMBER, "LLM Draft")
    down(page, mx, 242, 258)
    n(mx, 258, 170, RED, "PRAMANA Verifier")

    tag(page, lx, 210, "NO MODEL", GREEN, size=5.8)
    tag(page, rx, 210, "NO MODEL", GREEN, size=5.8)

    bus = 304
    for x in (lx, rx):
        page.draw_line(pymupdf.Point(x, 196), pymupdf.Point(x, bus),
                       color=ARROW, width=1.15)
    page.draw_line(pymupdf.Point(mx, 288), pymupdf.Point(mx, bus),
                   color=ARROW, width=1.15)
    page.draw_line(pymupdf.Point(lx, bus), pymupdf.Point(rx, bus),
                   color=ARROW, width=1.15)

    ax, bx = cx - 90, cx + 90
    down(page, ax, bus, 320)
    down(page, bx, bus, 320)
    n(ax, 320, 140, GREEN, "Answer")
    n(bx, 320, 140, ORANGE, "Abstain")

    # Dashed from Answer, solid from Abstain: an abstention always offers a
    # route to a human, a good answer only sometimes needs one.
    page.draw_line(pymupdf.Point(ax, 350), pymupdf.Point(ax, 366),
                   color=ARROW, width=1.15, dashes="[2 2] 0")
    page.draw_line(pymupdf.Point(ax, 366), pymupdf.Point(cx - 30, 366),
                   color=ARROW, width=1.15, dashes="[2 2] 0")
    down(page, cx - 30, 366, 382)
    elbow(page, bx, 350, cx + 30, 382, mid=366)

    n(cx, 382, 175, PURPLE, "SAMPARK Escalation")
    down(page, cx, 412, 428)
    n(cx, 428, 140, GREY, "Human Expert")


# =============================================================== render =====
def emit(name: str, draw_fn, w: float, hgt: float) -> None:
    doc = pymupdf.open()
    page = doc.new_page(width=w, height=hgt)
    draw_fn(page)

    OUTDIR.mkdir(exist_ok=True)
    doc.save(OUTDIR / f"{name}.pdf")
    (OUTDIR / f"{name}.svg").write_text(
        page.get_svg_image(text_as_path=False), encoding="utf-8")
    page.get_pixmap(dpi=DPI).save(OUTDIR / f"{name}.png")
    doc.close()
    print(f"  {name}.png / .svg / .pdf   "
          f"{int(w / 72 * DPI)} x {int(hgt / 72 * DPI)} px")


def main() -> int:
    emit("presentation-pipeline-flow-compact", draw_compact, CW, CH)
    emit("presentation-pipeline-flow", draw, W, H)
    print(f"\n  written to {OUTDIR}")
    print("  the COMPACT one is the slide; the captioned one is for the "
          "written documentation")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
