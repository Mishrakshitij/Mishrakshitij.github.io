"""Draw the two rings of the home page, and the symbol in the menu bar.

CAST: a neural network inside a ring of the four research aims. Consistent, Adaptive, Strategic and Trustworthy sit on the
ring; each feeds the network in the middle. The menu bar shows the same figure in small (assets/cast-symbol.svg).
Curiosity: the ring beside the Sanskrit line, from curiosity to learning, experience, innovation, and back to curiosity.
styles.css sets both rings in motion: a line runs from one node to the next, and the node it reaches lights up.

Run: python3 scripts/cast_figure.py   # rewrites index.html and scripts/social-card.html between the start and end comments, and the symbol
"""
from math import cos, hypot, pi, radians, sin
from pathlib import Path
import re

ROOT = Path(__file__).resolve().parents[1]
ANGLES = (-135, -45, 45, 135)          # the four nodes of a ring, clockwise from the top left
SIZE, C = 480, 240                     # CAST is SIZE by SIZE, centred on C
LOOP, AIM = 192, 33                    # radius of its ring, radius of an aim's circle
RINGS = ((120, 20, 4.2), (72, 10, 5.4))  # network layers: radius, number of units, unit size
CORE = 35                              # radius of the circle in the middle
AIMS = (('C', 'Consistent'), ('A', 'Adaptive'), ('S', 'Strategic'), ('T', 'Trustworthy'))
STAGES = ('Curiosity', 'Learning', 'Experience', 'Innovation')
INK, BLUE = '#11213b', '#1d5aa6'       # the colours of the symbol, as in styles.css
# The letters of the symbol as outlines, because an image cannot use the fonts of the page: Source Serif 4, bold, its cut for
# the smallest sizes, 44 units high, centred on 0, 0.
LETTERS = {
    'C': 'M3.1 15.2Q-.4 15.2 -3.4 14.3Q-6.5 13.4 -8.7 11.6Q-11 9.7 -12.3 6.9Q-13.6 4 -13.6 0.1Q-13.6 -3.8 -12.3 -6.7Q-10.9 -9.6 -8.6 -11.5Q-6.2 -13.3 -3.2 -14.3Q-.1 -15.2 3.3 -15.2Q6.7 -15.2 9.2 -14.5Q11.7 -13.9 13.1 -13.1L13.4 -6.2H9.8L7.8 -12.5H11.2V-9.7Q9.7 -10.7 8.1 -11.3Q6.5 -11.8 4.3 -11.8Q1.6 -11.8 -.5 -10.5Q-2.7 -9.2 -3.9 -6.6Q-5.2 -4 -5.2 -.1Q-5.2 3.9 -4 6.5Q-2.8 9.2 -.6 10.5Q1.5 11.8 4.4 11.8Q6.5 11.8 8.2 11.3Q9.9 10.7 11.5 9.7V12.5H8L10.1 6.1H13.6L13.3 13.1Q11.7 13.9 9.2 14.5Q6.8 15.2 3.1 15.2Z',
    'A': 'M-15.8 14.5V11.2H-11.3H-10.2H-5.5V14.5ZM-13.9 14.5 -3.7 -14.5H3.3L13.8 14.5H5.3L-2.8 -10.2H-3.4L-5 -1.8L-10.2 14.5ZM-8.7 6.5V3.4H6.1V6.5ZM0.5 14.5V11.2H6H10.3H15.8V14.5Z',
    'S': 'M-1.4 15.2Q-4.5 15.2 -7.2 14.6Q-9.8 14 -11.5 13.2V6H-7.9L-6.5 12.6H-9.3V10Q-8.4 10.6 -7.2 11Q-6.1 11.5 -4.7 11.7Q-3.3 12 -1.7 12Q0.5 12 1.7 11.5Q3 11 3.6 10.1Q4.2 9.2 4.2 8.1Q4.2 7 3.7 6.2Q3.2 5.4 2.1 4.8Q1 4.2 -.8 3.6L-1.7 3.2Q-4.5 2.1 -6.7 0.9Q-8.9 -.3 -10.1 -2Q-11.3 -3.8 -11.3 -6.4Q-11.3 -9.3 -9.8 -11.3Q-8.2 -13.2 -5.5 -14.2Q-2.9 -15.2 0.3 -15.2Q3.5 -15.2 5.8 -14.6Q8.2 -14 9.4 -13.4V-6.6H5.9L4.5 -12.9H7.5V-10.4Q6.1 -11.1 4.6 -11.6Q3 -12.1 0.8 -12.1Q-.8 -12.1 -1.9 -11.7Q-3 -11.2 -3.5 -10.4Q-4 -9.6 -4 -8.6Q-4 -7.6 -3.5 -6.8Q-3 -6.1 -2 -5.5Q-.9 -4.8 0.9 -4.2L1.9 -3.8Q4.7 -2.7 6.8 -1.5Q9 -.3 10.3 1.5Q11.5 3.2 11.5 5.9Q11.5 8.9 9.9 10.9Q8.2 13 5.3 14.1Q2.4 15.2 -1.4 15.2Z',
    'T': 'M-8.3 14.5V11.1H-2.3H2H8.3V14.5ZM-4.1 14.5Q-4.1 12.3 -4.1 10.2Q-4.1 8 -4.1 5.9Q-4.1 3.7 -4.1 1.6V-1.6Q-4.1 -3.8 -4.1 -5.9Q-4.1 -8.1 -4.1 -10.2Q-4.1 -12.3 -4.1 -14.5H4.1Q4.1 -12.3 4.1 -10.2Q4.1 -8 4.1 -5.9Q4.1 -3.8 4.1 -1.6V1.6Q4.1 3.7 4.1 5.9Q4.1 8 4.1 10.2Q4.1 12.3 4.1 14.5ZM-14.3 -5.7 -14.1 -14.5H14.1L14.3 -5.7H10.9L9.3 -13.3L11.4 -11.3H-11.4L-9.3 -13.3L-10.9 -5.7Z',
}


def at(radius, degrees, centre=(C, C)):
    return centre[0] + radius * cos(radians(degrees)), centre[1] + radius * sin(radians(degrees))


def nearest(point, points, count):
    return sorted(points, key=lambda p: hypot(p[0] - point[0], p[1] - point[1]))[:count]


def line(a, b):
    return f'M{a[0]:.1f} {a[1]:.1f}L{b[0]:.1f} {b[1]:.1f}'


def arc(radius, start, end, centre=(C, C)):
    (x1, y1), (x2, y2) = at(radius, start, centre), at(radius, end, centre)
    return f'M{x1:.1f} {y1:.1f}A{radius} {radius} 0 0 1 {x2:.1f} {y2:.1f}'


def arrow(size, point, turn):
    """An arrow head at a point, as attributes of a path; at turn 0 it points to the right."""
    return f'd="M{-size:.3f}{-size:.3f}L{size * 3 / 11:.3f} 0L{-size:.3f} {size:.3f}" transform="translate({point[0]:.1f} {point[1]:.1f}) rotate({turn:g})"'


def ring(radius, gap, head, centre=(C, C)):
    """The arcs between the nodes, each starting and ending `gap` away from a node's centre, and an arrow head halfway along each."""
    step = gap / radius * 180 / pi
    return (''.join(arc(radius, angle + step, angle + 90 - step, centre) for angle in ANGLES),
            [arrow(head, at(radius, angle + 45 + 1.5, centre), angle + 135) for angle in ANGLES])


def moving_ring(radius, gap, head, centre=(C, C)):
    """The ring for the page: the still arcs and arrow heads, and the lines that run over them. Also the angle a line covers."""
    arcs, heads = ring(radius, gap, head, centre)
    step = gap / radius * 180 / pi
    still = ''.join(f'<path class="ring-mark" style="--i:{i}" {h}/>' for i, h in enumerate(heads))
    # one line for each arc: the first arc, turned by a quarter for each of the others
    first, start = arc(radius, ANGLES[0] + step, ANGLES[0] + 90 - step, centre), at(radius, ANGLES[0] + step, centre)
    tip = arrow(head * 1.25, start, round(ANGLES[0] + step + 90, 2))
    runs = ''.join(f'<g class="ring-run" style="--i:{i}" transform="rotate({90 * i} {centre[0]} {centre[1]})"><path class="ring-line" d="{first}" pathLength="100"/><g class="ring-tip"><path {tip}/></g></g>' for i in range(4))
    return f'<g class="ring-base"><path d="{arcs}"/>{still}</g>{runs}', 90 - 2 * step


def network():
    """The network of CAST: its links, its outer and inner units, and the places of all of them and of the aims."""
    outer, inner = ([at(r, 360 / n * (i + .5)) for i in range(n)] for r, n, _ in RINGS)
    aims = [at(LOOP, angle) for angle in ANGLES]
    links = [line(a, p) for a in aims for p in nearest(a, outer, 5)]
    links += [line(p, q) for p in outer for q in nearest(p, inner, 3)]
    links += [line(q, (C, C)) for q in inner]
    units, units2 = (''.join(f'<circle cx="{x:.1f}" cy="{y:.1f}" r="{size}"/>' for x, y in layer) for layer, (_, _, size) in zip((outer, inner), RINGS))
    return ''.join(links), units, units2, outer, inner, aims


def cast():
    """The CAST figure in full."""
    links, units, units2, outer, inner, aims = network()
    # one signal per aim, travelling through the network to the middle
    signals = []
    for i, aim in enumerate(aims):
        a = nearest(aim, outer, 1)[0]
        b = nearest(a, inner, 1)[0]
        path = f'M{aim[0]:.1f} {aim[1]:.1f}L{a[0]:.1f} {a[1]:.1f}L{b[0]:.1f} {b[1]:.1f}L{C} {C}'
        signals.append(f'<path d="{path}" pathLength="100" style="--i:{i}"/>')
    lines, span = moving_ring(LOOP, AIM + 9, 5.5)
    nodes = ''.join(f'<g transform="translate({x:.1f} {y:.1f})" style="--i:{i}"><circle class="ring-halo" r="{AIM}"/><g class="ring-node"><circle r="{AIM}"/><text y="11">{letter}</text></g>'
                    f'<text class="ring-word" y="{-AIM - 16 if y < C else AIM + 29}">{name}</text></g>' for i, ((letter, name), (x, y)) in enumerate(zip(AIMS, aims)))
    names = ', '.join(name for _, name in AIMS[:3]) + f' and {AIMS[3][1]}'
    return (f'<svg class="ring cast" viewBox="0 0 {SIZE} {SIZE}" style="--span:{span:.2f}deg" role="img" aria-label="CAST: {names}, the four aims around one learning agent">'
            f'<path class="cast-links" d="{links}"/><g class="cast-signals">{"".join(signals)}</g>{lines}'
            f'<g class="cast-outer">{units}</g><g class="cast-inner">{units2}</g>'
            f'<g class="cast-core" transform="translate({C} {C})"><circle r="{CORE}"/><text y="-2">AI</text><text y="15">agent</text></g>{nodes}</svg>')


def symbol():
    """The CAST figure in small. The words are left out, because nobody could read them at that size, and the lines are stronger."""
    links, units, units2, _, _, aims = network()
    arcs, heads = ring(LOOP, AIM + 9, 8)
    still = ''.join(f'<path {h}/>' for h in heads)
    nodes = ''.join(f'<g transform="translate({x:.1f} {y:.1f})"><circle r="{AIM}" fill="{INK}"/><path d="{LETTERS[letter]}" fill="#fff"/></g>' for (letter, _), (x, y) in zip(AIMS, aims))
    return (f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="37 37 406 406" fill="none" stroke-linecap="round" stroke-linejoin="round"><!-- drawn by scripts/cast_figure.py -->'
            f'<path d="{links}" stroke="#8fa9cd" stroke-width="2.2"/><g stroke="{INK}" stroke-width="5"><path d="{arcs}"/>{still}</g>'
            f'<g fill="#fff" stroke="{BLUE}" stroke-width="3.4">{units}</g><g fill="{BLUE}">{units2}</g>'
            f'<circle cx="{C}" cy="{C}" r="{CORE}" fill="#fff" stroke="{INK}" stroke-width="5"/>{nodes}</svg>\n')


def curiosity():
    """The ring beside the Sanskrit line. Its words stand outside, to the left and right of the nodes."""
    centre, radius, dot = (170, 104), 90, 8
    lines, span = moving_ring(radius, dot + 9, 5, centre)
    nodes = ''
    for i, (name, angle) in enumerate(zip(STAGES, ANGLES)):
        x, y = at(radius, angle, centre)
        side = -1 if x < centre[0] else 1
        nodes += (f'<g transform="translate({x:.1f} {y:.1f})" style="--i:{i}"><circle class="ring-halo" r="{dot}"/><g class="ring-node"><circle r="{dot}"/></g>'
                  f'<text class="ring-word {"to-left" if side < 0 else "to-right"}" x="{side * 19}" y="6">{name}</text></g>')
    return (f'<svg class="ring curiosity" viewBox="0 0 {2 * centre[0]} {2 * centre[1]}" style="--span:{span:.2f}deg" role="img" '
            f'aria-label="Curiosity leads to learning, learning to experience, experience to innovation, and innovation back to curiosity">{lines}{nodes}</svg>')


def main():
    for name, drawings in (('index.html', {'cast': cast(), 'curiosity': curiosity()}), ('scripts/social-card.html', {'cast': cast()})):
        text = (ROOT / name).read_text(encoding='utf-8')
        for key, drawing in drawings.items():
            text, count = re.subn(f'(<!-- {key}:start -->).*?(<!-- {key}:end -->)', lambda m: m[1] + drawing + m[2], text, flags=re.S)
            if count != 1:
                raise SystemExit(f'{name} needs one {key}:start and one {key}:end comment')
        (ROOT / name).write_text(text, encoding='utf-8')
    (ROOT / 'assets' / 'cast-symbol.svg').write_text(symbol(), encoding='utf-8')
    print('Updated the two rings in index.html and assets/cast-symbol.svg')


if __name__ == '__main__':
    main()
