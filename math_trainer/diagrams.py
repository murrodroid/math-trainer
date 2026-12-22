"""Small mathematical illustrations for the topic browser only."""

from math import cos, exp, sin

INK = "#116448"
GOLD = "#b66520"


def _path(points, colour=INK, width=2):
    coords = " ".join(f"{x:.2f},{y:.2f}" for x, y in points)
    return f'<polyline points="{coords}" fill="none" stroke="{colour}" stroke-width="{width}"/>'


def _dot(x, y, radius=4, fill=INK, stroke="none"):
    return f'<circle cx="{x}" cy="{y}" r="{radius}" fill="{fill}" stroke="{stroke}" stroke-width="2"/>'


def _network():
    layers = [[(110, y) for y in (43, 95, 147)], [(300, y) for y in (22, 70, 120, 168)],
              [(490, y) for y in (67, 123)]]
    paths = [_path([a, b], "#86ac99", 1.35) for left, right in zip(layers, layers[1:])
             for a in left for b in right]
    paths.append(_path([(110, 147), (300, 70), (490, 67)], GOLD, 3))
    for group in layers:
        for i, (x, y) in enumerate(group):
            active = (x, y) in ((110, 147), (300, 70), (490, 67))
            paths.append(_dot(x, y, 13, "#fff5db" if active else "#fcfaf4", GOLD if active else INK))
            paths.append(_dot(x, y, 5, GOLD if active else INK))
    for x, y, angle in ((210, 106, -22), (408, 68, 0)):
        paths.append(f'<path d="M -8 0 L 6 -6 L 6 6 Z" fill="{GOLD}" transform="translate({x} {y}) rotate({angle})"/>')
    return "".join(paths)


def _geometry(key):
    parts = [_path([(72, 152), (530, 152)], "#86ac99", 1),
             _path([(115, 18), (115, 176)], "#86ac99", 1)]
    if key == "linear-maps":
        for i in range(-3, 4):
            for direction in (1, -1):
                parts.append(_path([(300 + 50 * i + 19 * j * direction, 95 + 6 * i - 18 * j * direction)
                                    for j in (0, 3)], INK, 1.4))
                parts.append(_path([(300 + 50 * j * direction + 19 * i, 95 + 6 * j * direction - 18 * i)
                                    for j in (0, 3)], INK, 1.4))
        parts.extend([_path([(300, 95), (450, 113)], GOLD, 4), _path([(300, 95), (357, 41)], GOLD, 4)])
    elif key in ("projection", "regression"):
        for i in range(34):
            x = 132 + i * 11
            y = 185 - x * .29 + 23 * sin(7 * i) + 10 * cos(3 * i)
            parts.append(_dot(x, y, 4.5, INK))
            parts.append(_path([(x, y), (x, 185 - x * .29)], "#87ab98", 1))
        parts.append(_path([(98, 156.58), (510, 37.1)], GOLD, 3))
    elif key == "linear-flow":
        for i in range(1, 7):
            parts.append(_path([(115 + 380 * t, 152 - 21 * i * t ** 2)
                                for t in (j / 60 for j in range(61))], INK, 1.6))
            parts.append(_dot(400, 152 - 21 * i * .75 ** 2, 4, GOLD))
    elif key in ("filter-fit", "online-update"):
        for noise in (True, False):
            pts = [(110 + i, 99 - 42 * sin(i / 29) - 13 * cos(i / 14)
                    + noise * (18 * sin(5 * i) + 8 * sin(i / 2))) for i in range(410)]
            parts.append(_path(pts, "#8caea0" if noise else INK, 1 if noise else 3))
    else:
        def curve(x):
            if key == "logistic-regression":
                return 151 - 122 / (1 + exp(-(x - 310) / 32))
            return 142 - (x - 312) ** 2 / 330
        parts.append(_path([(x, curve(x)) for x in range(115, 512, 2)], INK, 3))
        if key == "gradient-descent":
            for x in (132, 212, 260, 292, 312):
                parts.append(_dot(x, curve(x), 6, GOLD))
        else:
            parts.append(_path([(210, curve(310) + 100 * (curve(309) - curve(310))),
                                (410, curve(310) - 100 * (curve(309) - curve(310)))], GOLD, 2))
            parts.append(_dot(310, curve(310), 5, GOLD))
    return "".join(parts)


def diagram(key):
    body = _network() if key == "backpropagation" else _geometry(key)
    return f'<svg viewBox="0 0 600 190" xmlns="http://www.w3.org/2000/svg">{body}</svg>'
