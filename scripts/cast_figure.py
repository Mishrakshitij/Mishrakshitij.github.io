"""Draw the CAST figure on the home page: a small neural network inside a loop of the four research aims.

Consistent, Adaptive, Strategic and Trustworthy sit on the loop; each feeds the network in the middle.
Run: python3 scripts/cast_figure.py   # rewrites index.html and scripts/social-card.html between cast:start and cast:end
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


def at(radius, degrees):
    return C + radius * cos(radians(degrees)), C + radius * sin(radians(degrees))


def nearest(point, points, count):
    return sorted(points, key=lambda p: hypot(p[0] - point[0], p[1] - point[1]))[:count]


def line(a, b):
    return f'M{a[0]:.1f} {a[1]:.1f}L{b[0]:.1f} {b[1]:.1f}'


def svg():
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
        heads.append(f'<path d="M-5.500-5.500L1.500 0L-5.500 5.500" transform="translate({x:.1f} {y:.1f}) rotate({angle + 135})"/>')
    # one signal per aim, travelling through the network to the middle
    signals = []
    for i, aim in enumerate(aims):
        a = nearest(aim, outer, 1)[0]
        b = nearest(a, inner, 1)[0]
        path = f'M{aim[0]:.1f} {aim[1]:.1f}L{a[0]:.1f} {a[1]:.1f}L{b[0]:.1f} {b[1]:.1f}L{C} {C}'
        signals.append(f'<path d="{path}" pathLength="100" style="--i:{i}"/>')
    units = ''.join(f'<circle cx="{x:.1f}" cy="{y:.1f}" r="{RINGS[0][2]}"/>' for x, y in outer)
    units2 = ''.join(f'<circle cx="{x:.1f}" cy="{y:.1f}" r="{RINGS[1][2]}"/>' for x, y in inner)
    nodes = ''.join(f'<g transform="translate({x:.1f} {y:.1f})"><circle r="{AIM}"/><text y="11">{letter}</text><text class="cast-name" y="{-AIM - 12 if y < C else AIM + 25}">{name}</text></g>'
                    for (letter, name, _), (x, y) in zip(AIMS, aims))
    names = ', '.join(name for _, name, _ in AIMS[:3]) + f' and {AIMS[3][1]}'
    return (f'<svg class="cast" viewBox="0 0 {SIZE} {SIZE}" role="img" aria-label="CAST: {names}, the four aims around one learning agent">'
            f'<path class="cast-links" d="{"".join(links)}"/><g class="cast-signals">{"".join(signals)}</g>'
            f'<g class="cast-loop"><path d="{"".join(arcs)}"/>{"".join(heads)}</g>'
            f'<g class="cast-outer">{units}</g><g class="cast-inner">{units2}</g>'
            f'<g class="cast-core" transform="translate({C} {C})"><circle r="{CORE}"/><text y="-2">AI</text><text y="15">agent</text></g>'
            f'<g class="cast-aims">{nodes}</g></svg>')


def main():
    for page in (ROOT / 'index.html', ROOT / 'scripts' / 'social-card.html'):
        new, count = re.subn(r'(<!-- cast:start -->).*?(<!-- cast:end -->)', lambda m: m[1] + svg() + m[2], page.read_text(encoding='utf-8'), flags=re.S)
        if count != 1:
            raise SystemExit(f'{page.name} needs one cast:start and one cast:end comment')
        page.write_text(new, encoding='utf-8')
    print('Updated the CAST figure in index.html')


if __name__ == '__main__':
    main()
