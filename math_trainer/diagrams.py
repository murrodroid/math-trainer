"""Small mathematical illustrations for the topic browser only."""

from math import cos, exp, sin, tau

INK = "var(--pine)"
GOLD = "var(--plot-gold)"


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
            paths.append(_dot(x, y, 13, "var(--hint)" if active else "var(--surface)", GOLD if active else INK))
            paths.append(_dot(x, y, 5, GOLD if active else INK))
    for x, y, angle in ((210, 106, -22), (408, 68, 0)):
        paths.append(f'<path d="M -8 0 L 6 -6 L 6 6 Z" fill="{GOLD}" transform="translate({x} {y}) rotate({angle})"/>')
    return "".join(paths)


def _geometry(key):
    parts = [_path([(72, 152), (530, 152)], "#86ac99", 1),
             _path([(115, 18), (115, 176)], "#86ac99", 1)]
    if key == "sampling":
        def wave(f, n):
            return 82 + 43*n, 95 - 61*cos(tau*f*n)
        parts = [_path([wave(f, i/40) for i in range(401)], colour)
                 for f, colour in ((.3, INK), (.7, GOLD))]
        parts.extend(_dot(*wave(.3, n), 5) for n in range(11))
    elif key in ("counting", "bellman"):
        def level(k):
            return [(100 + 100*k, 95 + (2*j-k)*18) for j in range(k + 1)]
        parts = []
        for k in range(4):
            for i, point in enumerate(level(k)):
                for end in level(k+1)[i:i+2]:
                    parts.append(_path([point, end], "#84ab97", 1.8))
        route = [0, 0, 1, 1, 2] if key == "counting" else [0, 1, 2, 2, 3]
        parts.append(_path([level(k)[i] for k, i in enumerate(route)], GOLD, 4))
        for k in range(5):
            parts.extend(_dot(*point, 7, "var(--paper)", INK) for point in level(k))
    elif key == "conditioning":
        parts = [_dot(138+36*col, 41+36*row, 10, GOLD if col < 2 else INK)
                 for col in range(10) for row in range(4)]
        parts.append(_path([(111, 21), (264, 21), (264, 94), (192, 94), (192, 131),
                            (111, 131), (111, 21)], INK))
    elif key == "risk-decision":
        # The lower envelope is the expected loss of the better choice.
        parts = [_path([(100, 30), (100, 158), (500, 158)], "#84ab97", 1.6),
                 _path([(100, 158), (500, 18)], "#84ab97", 2),
                 _path([(100, 98), (500, 158)], "#84ab97", 2),
                 _path([(220, 116), (220, 158)], INK, 1.5),
                 _path([(100, 158), (220, 116), (500, 158)], INK, 4),
                 _dot(220, 116, 7, GOLD)]
    elif key == "rank":
        for i in range(-3, 4):
            parts.append(_path([(100, 95+i*22), (245, 95+i*22), (405, 95)], INK))
            parts.append(_dot(245, 95+i*22))
        parts.append(_dot(405, 95, 8, GOLD))
    elif key == "linear-maps":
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
            foot = (x - .29 * (y - 185)) / (1 + .29**2) if key == "projection" else x
            parts.append(_path([(x, y), (foot, 185 - foot * .29)], "#87ab98", 1))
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
