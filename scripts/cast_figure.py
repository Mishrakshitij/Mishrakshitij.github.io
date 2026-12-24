"""Draw the CAST figure: a neural network inside a loop of the four research aims.

Consistent, Adaptive, Strategic and Trustworthy sit on the loop; each feeds the network in the middle. The home page shows
the figure in full, and the menu bar shows the same figure in small (assets/cast-symbol.svg).
Run: python3 scripts/cast_figure.py   # rewrites index.html and scripts/social-card.html between cast:start and cast:end, and the symbol
"""
from math import cos, hypot, pi, radians, sin
from pathlib import Path
import re

ROOT = Path(__file__).resolve().parents[1]
SIZE, C = 480, 240                     # the drawing is SIZE by SIZE, centred on C
LOOP, AIM = 192, 33                    # radius of the loop, radius of an aim's circle
RINGS = ((120, 20, 4.2), (72, 10, 5.4))  # network layers: radius, number of units, unit size
CORE = 35                              # radius of the circle in the middle
AIMS = (('C', 'Consistent', -135), ('A', 'Adaptive', -45), ('S', 'Strategic', 45), ('T', 'Trustworthy', 135))  # clockwise from top left
INK, BLUE = '#11213b', '#1d5aa6'       # the colours of the symbol, as in styles.css
# The letters of the symbol as outlines, because an image cannot use the fonts of the page: Source Serif 4, bold, its cut for
# the smallest sizes, 44 units high, centred on 0, 0.
LETTERS = {
    'C': 'M3.1 15.2Q-.4 15.2 -3.4 14.3Q-6.5 13.4 -8.7 11.6Q-11 9.7 -12.3 6.9Q-13.6 4 -13.6 0.1Q-13.6 -3.8 -12.3 -6.7Q-10.9 -9.6 -8.6 -11.5Q-6.2 -13.3 -3.2 -14.3Q-.1 -15.2 3.3 -15.2Q6.7 -15.2 9.2 -14.5Q11.7 -13.9 13.1 -13.1L13.4 -6.2H9.8L7.8 -12.5H11.2V-9.7Q9.7 -10.7 8.1 -11.3Q6.5 -11.8 4.3 -11.8Q1.6 -11.8 -.5 -10.5Q-2.7 -9.2 -3.9 -6.6Q-5.2 -4 -5.2 -.1Q-5.2 3.9 -4 6.5Q-2.8 9.2 -.6 10.5Q1.5 11.8 4.4 11.8Q6.5 11.8 8.2 11.3Q9.9 10.7 11.5 9.7V12.5H8L10.1 6.1H13.6L13.3 13.1Q11.7 13.9 9.2 14.5Q6.8 15.2 3.1 15.2Z',
    'A': 'M-15.8 14.5V11.2H-11.3H-10.2H-5.5V14.5ZM-13.9 14.5 -3.7 -14.5H3.3L13.8 14.5H5.3L-2.8 -10.2H-3.4L-5 -1.8L-10.2 14.5ZM-8.7 6.5V3.4H6.1V6.5ZM0.5 14.5V11.2H6H10.3H15.8V14.5Z',
    'S': 'M-1.4 15.2Q-4.5 15.2 -7.2 14.6Q-9.8 14 -11.5 13.2V6H-7.9L-6.5 12.6H-9.3V10Q-8.4 10.6 -7.2 11Q-6.1 11.5 -4.7 11.7Q-3.3 12 -1.7 12Q0.5 12 1.7 11.5Q3 11 3.6 10.1Q4.2 9.2 4.2 8.1Q4.2 7 3.7 6.2Q3.2 5.4 2.1 4.8Q1 4.2 -.8 3.6L-1.7 3.2Q-4.5 2.1 -6.7 0.9Q-8.9 -.3 -10.1 -2Q-11.3 -3.8 -11.3 -6.4Q-11.3 -9.3 -9.8 -11.3Q-8.2 -13.2 -5.5 -14.2Q-2.9 -15.2 0.3 -15.2Q3.5 -15.2 5.8 -14.6Q8.2 -14 9.4 -13.4V-6.6H5.9L4.5 -12.9H7.5V-10.4Q6.1 -11.1 4.6 -11.6Q3 -12.1 0.8 -12.1Q-.8 -12.1 -1.9 -11.7Q-3 -11.2 -3.5 -10.4Q-4 -9.6 -4 -8.6Q-4 -7.6 -3.5 -6.8Q-3 -6.1 -2 -5.5Q-.9 -4.8 0.9 -4.2L1.9 -3.8Q4.7 -2.7 6.8 -1.5Q9 -.3 10.3 1.5Q11.5 3.2 11.5 5.9Q11.5 8.9 9.9 10.9Q8.2 13 5.3 14.1Q2.4 15.2 -1.4 15.2Z',
    'T': 'M-8.3 14.5V11.1H-2.3H2H8.3V14.5ZM-4.1 14.5Q-4.1 12.3 -4.1 10.2Q-4.1 8 -4.1 5.9Q-4.1 3.7 -4.1 1.6V-1.6Q-4.1 -3.8 -4.1 -5.9Q-4.1 -8.1 -4.1 -10.2Q-4.1 -12.3 -4.1 -14.5H4.1Q4.1 -12.3 4.1 -10.2Q4.1 -8 4.1 -5.9Q4.1 -3.8 4.1 -1.6V1.6Q4.1 3.7 4.1 5.9Q4.1 8 4.1 10.2Q4.1 12.3 4.1 14.5ZM-14.3 -5.7 -14.1 -14.5H14.1L14.3 -5.7H10.9L9.3 -13.3L11.4 -11.3H-11.4L-9.3 -13.3L-10.9 -5.7Z',
}


def at(radius, degrees):
    return C + radius * cos(radians(degrees)), C + radius * sin(radians(degrees))


def nearest(point, points, count):
    return sorted(points, key=lambda p: hypot(p[0] - point[0], p[1] - point[1]))[:count]


def line(a, b):
    return f'M{a[0]:.1f} {a[1]:.1f}L{b[0]:.1f} {b[1]:.1f}'


def parts(head):
    """What the figure and the symbol share; `head` is the size of the arrow heads on the loop."""
    outer, inner = ([at(r, 360 / n * (i + .5)) for i in range(n)] for r, n, _ in RINGS)
    aims = [at(LOOP, angle) for _, _, angle in AIMS]
    links = [line(a, p) for a in aims for p in nearest(a, outer, 5)]
    links += [line(p, q) for p in outer for q in nearest(p, inner, 3)]
    links += [line(q, (C, C)) for q in inner]
    # the loop: one arc between neighbouring aims, with an arrow head halfway
    gap = (AIM + 9) / LOOP * 180 / pi
    arcs, heads = [], []
    for _, _, angle in AIMS:
        (x1, y1), (x2, y2) = at(LOOP, angle + gap), at(LOOP, angle + 90 - gap)
        arcs.append(f'M{x1:.1f} {y1:.1f}A{LOOP} {LOOP} 0 0 1 {x2:.1f} {y2:.1f}')
        x, y = at(LOOP, angle + 45 + 1.5)
        heads.append(f'<path d="M{-head:.3f}{-head:.3f}L{head * 3 / 11:.3f} 0L{-head:.3f} {head:.3f}" transform="translate({x:.1f} {y:.1f}) rotate({angle + 135})"/>')
    units, units2 = (''.join(f'<circle cx="{x:.1f}" cy="{y:.1f}" r="{size}"/>' for x, y in ring) for ring, (_, _, size) in zip((outer, inner), RINGS))
    return outer, inner, aims, ''.join(links), f'<path d="{"".join(arcs)}"/>{"".join(heads)}', units, units2


def svg():
    """The figure in full."""
    outer, inner, aims, links, loop, units, units2 = parts(head=5.5)
    # one signal per aim, travelling through the network to the middle
    signals = []
    for i, aim in enumerate(aims):
        a = nearest(aim, outer, 1)[0]
        b = nearest(a, inner, 1)[0]
        path = f'M{aim[0]:.1f} {aim[1]:.1f}L{a[0]:.1f} {a[1]:.1f}L{b[0]:.1f} {b[1]:.1f}L{C} {C}'
        signals.append(f'<path d="{path}" pathLength="100" style="--i:{i}"/>')
    nodes = ''.join(f'<g transform="translate({x:.1f} {y:.1f})"><circle r="{AIM}"/><text y="11">{letter}</text><text class="cast-name" y="{-AIM - 12 if y < C else AIM + 25}">{name}</text></g>'
                    for (letter, name, _), (x, y) in zip(AIMS, aims))
    names = ', '.join(name for _, name, _ in AIMS[:3]) + f' and {AIMS[3][1]}'
    return (f'<svg class="cast" viewBox="0 0 {SIZE} {SIZE}" role="img" aria-label="CAST: {names}, the four aims around one learning agent">'
            f'<path class="cast-links" d="{links}"/><g class="cast-signals">{"".join(signals)}</g>'
            f'<g class="cast-loop">{loop}</g>'
            f'<g class="cast-outer">{units}</g><g class="cast-inner">{units2}</g>'
            f'<g class="cast-core" transform="translate({C} {C})"><circle r="{CORE}"/><text y="-2">AI</text><text y="15">agent</text></g>'
            f'<g class="cast-aims">{nodes}</g></svg>')


def symbol():
    """The figure in small. The words are left out, because nobody could read them at that size, and the lines are stronger."""
    _, _, aims, links, loop, units, units2 = parts(head=8)
    nodes = ''.join(f'<g transform="translate({x:.1f} {y:.1f})"><circle r="{AIM}" fill="{INK}"/><path d="{LETTERS[letter]}" fill="#fff"/></g>' for (letter, _, _), (x, y) in zip(AIMS, aims))
    return (f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="37 37 406 406" fill="none" stroke-linecap="round" stroke-linejoin="round"><!-- drawn by scripts/cast_figure.py -->'
            f'<path d="{links}" stroke="#8fa9cd" stroke-width="2.2"/><g stroke="{INK}" stroke-width="5">{loop}</g>'
            f'<g fill="#fff" stroke="{BLUE}" stroke-width="3.4">{units}</g><g fill="{BLUE}">{units2}</g>'
            f'<circle cx="{C}" cy="{C}" r="{CORE}" fill="#fff" stroke="{INK}" stroke-width="5"/>{nodes}</svg>\n')


def main():
    for page in (ROOT / 'index.html', ROOT / 'scripts' / 'social-card.html'):
        new, count = re.subn(r'(<!-- cast:start -->).*?(<!-- cast:end -->)', lambda m: m[1] + svg() + m[2], page.read_text(encoding='utf-8'), flags=re.S)
        if count != 1:
            raise SystemExit(f'{page.name} needs one cast:start and one cast:end comment')
        page.write_text(new, encoding='utf-8')
    (ROOT / 'assets' / 'cast-symbol.svg').write_text(symbol(), encoding='utf-8')
    print('Updated the CAST figure in index.html and assets/cast-symbol.svg')


if __name__ == '__main__':
    main()
