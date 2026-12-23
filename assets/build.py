"""Draws the profile header: one agent run that is killed, resumes from its checkpoint,
waits for a human and finishes. Text becomes outlines, so it looks the same everywhere.

    uv run --with fonttools assets/build.py
"""
from pathlib import Path

from fontTools.pens.svgPathPen import SVGPathPen
from fontTools.pens.transformPen import TransformPen
from fontTools.ttLib import TTFont
from fontTools.varLib.instancer import instantiateVariableFont

YELLOW, INK, RED, BLUE, PAPER = "#FFC21F", "#17122B", "#B81D0B", "#0A4FA8", "#FFF6DC"


def face(weight, width):
    font = instantiateVariableFont(TTFont("C:/Windows/Fonts/bahnschrift.ttf"), {"wght": weight, "wdth": width})
    return font, font.getGlyphSet(), font.getBestCmap(), font["hmtx"], font["head"].unitsPerEm


BOLD, TEXT = face(700, 87), face(600, 100)


def text(s, x, y, size, f=TEXT, fill=INK, anchor="start"):
    _, glyphs, cmap, hmtx, upm = f
    k = size / upm
    width = sum(hmtx[cmap[ord(c)]][0] for c in s) * k
    x -= {"start": 0, "middle": width / 2, "end": width}[anchor]
    pen = SVGPathPen(glyphs, ntos=lambda v: f"{v:.1f}".rstrip("0").rstrip("."))
    for c in s:
        name = cmap[ord(c)]
        glyphs[name].draw(TransformPen(pen, (k, 0, 0, -k, x, y)))
        x += hmtx[name][0] * k
    return f'<path fill="{fill}" d="{pen.getCommands()}"/>'


def group(delay, *parts):
    return f'<g class="in" style="animation-delay:{delay}s">{"".join(parts)}</g>'


def line(d, colour, delay, seconds):
    return (f'<path class="run" pathLength="1" d="{d}" stroke="{colour}" '
            f'style="animation-delay:{delay}s;animation-duration:{seconds}s"/>')


def stop(x, y, colour=INK, r=11):
    return f'<circle cx="{x}" cy="{y}" r="{r}" fill="{YELLOW}" stroke="{colour}" stroke-width="7"/>'


def cross(x, y, r=17):
    return f'<path d="M{x-r} {y-r}L{x+r} {y+r}M{x+r} {y-r}L{x-r} {y+r}" stroke="{RED}" stroke-width="11" stroke-linecap="round"/>'


def gate(x, y):
    return (f'<circle cx="{x}" cy="{y}" r="25" fill="{INK}"/>'
            f'<path d="M{x-7} {y-10}V{y+10}M{x+7} {y-10}V{y+10}" stroke="{PAPER}" stroke-width="6" stroke-linecap="round"/>')


def done(x, y):
    return (f'<circle cx="{x}" cy="{y}" r="25" fill="{BLUE}"/>'
            f'<path d="M{x-11} {y+1}L{x-3} {y+9}L{x+11} {y-8}" fill="none" stroke="{PAPER}" stroke-width="6" '
            'stroke-linecap="round" stroke-linejoin="round"/>')


def svg(w, h, body):
    return f'''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {w} {h}" role="img" aria-labelledby="t">
<title id="t">Aman Gupta. I build AI agents that take a crash and keep going.</title>
<style>
.run{{fill:none;stroke-width:9;stroke-linecap:round;stroke-linejoin:round;stroke-dasharray:1 1;animation:draw linear backwards}}
.in{{animation:show .25s backwards}}
@keyframes draw{{from{{stroke-dashoffset:1}}}}
@keyframes show{{from{{opacity:0}}}}
@media (prefers-reduced-motion:reduce){{.run,.in{{animation:none}}}}
</style>
<rect width="{w}" height="{h}" rx="18" fill="{YELLOW}"/>
{body}
</svg>
'''


def wide():
    a, b = 402, 500
    return svg(1200, 600, "\n".join([
        text("Aman Gupta", 50, 212, 226, BOLD),
        text("I build AI agents that take a crash and keep going.", 60, 300, 48),
        line(f"M71 {a}H610", INK, .3, 1.1),
        line(f"M340 {a}V{b-30}Q340 {b} 370 {b}H820", BLUE, 2, 1.1),
        line(f"M820 {b}H1118", BLUE, 4.1, .6),
        stop(71, a), stop(340, a),
        text("agent starts", 60, a - 30, 25), text("checkpoint saved", 340, a - 30, 25, anchor="middle"),
        group(1.4, cross(610, a), text("process killed", 646, a + 9, 25, fill=RED)),
        group(2.4, text("new worker, same step", 392, b + 54, 25, fill=BLUE)),
        group(3.1, gate(820, b), text("waits days for a human", 820, b + 54, 25, anchor="middle")),
        group(4.7, done(1118, b), text("done", 1118, b + 54, 25, fill=BLUE, anchor="middle")),
    ]))


def narrow():
    a, b = 372, 500
    return svg(640, 610, "\n".join([
        text("Aman Gupta", 34, 136, 118, BOLD),
        text("I build AI agents that take", 38, 206, 42), text("a crash and keep going.", 38, 258, 42),
        line(f"M52 {a}H376", INK, .3, 1.1),
        line(f"M214 {a}V{b-30}Q214 {b} 244 {b}H410", BLUE, 2, 1.1),
        line(f"M410 {b}H582", BLUE, 4.1, .6),
        stop(52, a), stop(214, a),
        text("checkpoint", 214, a - 32, 30, anchor="middle"),
        group(1.4, cross(376, a), text("process killed", 408, a + 10, 30, fill=RED)),
        group(2.4, text("resumes", 190, b + 10, 30, fill=BLUE, anchor="end")),
        group(3.1, gate(410, b), text("waits for a human", 410, b + 66, 30, anchor="middle")),
        group(4.7, done(582, b), text("done", 582, b - 42, 30, fill=BLUE, anchor="middle")),
    ]))


if __name__ == "__main__":
    here = Path(__file__).parent
    (here / "header.svg").write_text(wide(), encoding="utf-8", newline="\n")
    (here / "header-narrow.svg").write_text(narrow(), encoding="utf-8", newline="\n")
