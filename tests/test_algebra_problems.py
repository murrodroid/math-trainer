"""Cross-check generated tasks independently of any browser or learner history."""

from random import Random

import pytest

from math_trainer.algebra_problems import build
from math_trainer.checks import check_number
from math_trainer.maths import render_math
from math_trainer.study import ROUTES


KEYS = {key for route, keys in ROUTES.items() if route.startswith('Linear algebra') for key in keys}
KEYS.update(('vectors', 'span', 'linear-maps', 'orthogonality', 'qr', 'eigenvectors',
             'diagonalisation', 'positive-definite', 'matrix-calculus'))


@pytest.mark.parametrize('key', sorted(KEYS))
def test_generated_algebra(key):
    for form in range(5):
        prompts = set()
        targets = set()
        for seed in range(60):
            task = build(key, form, Random(seed))
            assert task == build(key, form, Random(seed))
            ask, target, hint, explanation = task
            assert ask and hint and explanation
            for marker in ('{a}', '{b}', '{c}', '+-'):
                assert marker not in ask + hint + explanation
            prompts.add(ask)
            if form in (1, 3):
                assert target is None
            else:
                assert check_number(str(target), target, 0) == 'correct'
                targets.add(target)
            if seed < 3:
                for text in (ask, hint, explanation):
                    assert render_math(text)
        assert len(prompts) >= 8
        if targets:
            assert len(targets) >= 6


def test_reject_bad_key_or_form():
    with pytest.raises(KeyError):
        build('not-a-skill', 0, Random(0))
    for form in (-1, 5):
        with pytest.raises(ValueError):
            build('vectors', form, Random(0))


@pytest.mark.parametrize('seed', range(32))
def test_answers_against_constraints(seed):
    """Use substitution, geometry and independent witnesses for all 81 numerical forms."""
    from math import dist, hypot, sqrt

    random = Random(seed)
    a, b, c = random.randint(2, 12), random.randint(2, 12), random.randint(1, 11)
    checked = set()

    def answers(key):
        checked.add(key)
        return tuple(build(key, form, Random(seed))[1] for form in (0, 2, 4))

    first, inverse, field = answers('vectors')
    assert first == pytest.approx(dist((a, b), (-a*c, a))**2)
    assert c*inverse + b == a*c+b
    assert field == pytest.approx(dist((a, b), (-2*c, c))**2)

    first, inverse, field = answers('span')
    assert first - a*c == b
    assert inverse*a == a*b
    assert field + a*b == a*c

    first, inverse, field = answers('linear-maps')
    assert first == sum([1]*c + [b]*a)
    assert 2*inverse == c*((a+b)-(a-b))
    assert 2*field == (c+2)*(a+b)+(c-2)*(a-b)

    first, inverse, field = answers('elimination')
    x = a*b+c-a*first
    assert b*x+(a*b+1)*first == b*c+a*b*b+b
    assert inverse == b*c+c*(a-b)
    assert (2*a+1)*(a*b+c-field)/a + 2*field == (2*a+1)*b+2*c

    first, inverse, field = answers('determinants')
    assert first == (complex(a, 1).conjugate()*complex(c, b)).imag
    assert inverse-a*b == -c
    # Shape may be degenerate. Compute the triangle via Heron's formula.
    sides = hypot(a, 1), hypot(c, b), dist((a, 1), (c, b))
    p = sum(sides)/2
    assert field**2 == pytest.approx(p*(p-sides[0])*(p-sides[1])*(p-sides[2]), abs=1e-8)

    first, inverse, field = answers('rank-nullity')
    assert first + (b+c) == a+b+c
    assert inverse-c == a+b-b
    assert field+(a+b) == a+b+c

    first, inverse, field = answers('basis-change')
    assert first + a*c == b
    assert a + inverse*c == a+b*c
    assert a*c + field == b

    first, inverse, field = answers('polynomial-bases')

    def poly(t):
        return t*t+b*t+c

    assert 2*first == poly(a+1)-poly(a-1)
    assert b+(1-inverse)**2-inverse**2-1 == b-2*c
    assert field-3*(a+2*b+4*c)+3*(a+b+c)-a == 0

    first, inverse, field = answers('orthogonality')
    assert a*b + first == 0
    assert a-inverse == b+inverse
    assert field == c*(a+5) - c*(b+5)

    first, inverse, field = answers('orthogonal-fit')
    assert (first-a)+2*(2*first-b) == pytest.approx(0)
    assert (a-c)+(inverse-c) == 0
    assert (a-field)+(b-field)+(3*c-a-b-field) == 0

    first, inverse, field = answers('metric-fit')
    assert 3*(a-first) == first-b
    assert (a-(a+b))+inverse*((a+b+1)-(a+b)) == 0
    assert 4*(a-field) == pytest.approx(field-b)

    first, inverse, field = answers('minimum-norm')
    assert 2*(a-2*first) == pytest.approx(first)
    assert inverse-a*(a*c) == c
    assert field == pytest.approx((2*a/5)**2+(a/5)**2)

    first, inverse, field = answers('qr')
    assert 3*(a-3*first/5)+4*(b-4*first/5) == pytest.approx(0)
    assert inverse+a*c == b
    assert a*field+b == a*c+b

    first, inverse, field = answers('matrix-structure')
    assert first == (a+b)-a
    assert a*a+inverse**2 == a*a+b*b and inverse < 0
    assert field == b-(a+b)

    first, inverse, field = answers('eigenvectors')
    assert first == a+b
    assert a*c+inverse == (a+b*c)*c
    assert field == (-b)*(-b)*(-b)

    first, inverse, field = answers('diagonalisation')

    def step(x, y, d=a, e=b):
        return ((d+e)*x+(d-e)*y)/2, ((d-e)*x+(d+e)*y)/2

    assert first == step(*step(c+1, c-1))[1]
    assert (a*a+inverse**2)/2 == (a*a+b*b)/2 and inverse > 0
    assert field == step(*step(b+c, b, 2, a), 2, a)[0]

    first, inverse, field = answers('spectrum')
    assert (a-first)**2 == b*b and first > a
    assert (a+b)+inverse == 2*a+b and inverse < a+b
    assert 2*field == 2*(a+b)+2*b

    first, inverse, field = answers('svd')
    gram = [(a+b+c)**2, (a+b)**2, a*a]
    assert first == sum(gram)-max(gram)
    assert inverse*(a+b) == a*(a+b)
    assert field == min(gram)

    first, inverse, field = answers('matrix-norms')
    assert first == pytest.approx(hypot(a, b, c)**2)
    assert inverse > 0 and a*a+inverse**2 == a*a+c*c
    assert field == max(abs(c*a), abs(-c*b))

    first, inverse, field = answers('adjoints')
    assert first == (complex(a,b).conjugate()*complex(c,1)).imag
    assert inverse+2*b == 2*b+c
    assert field == sum(u*v for u, v in zip((a,b), (c,-1)))

    first, inverse, field = answers('normal-matrices')
    assert first+1+a*a == 1+b*b
    assert inverse > 0 and 1+inverse**2 == 1+a*a
    assert field == pytest.approx(abs(a+b*1j)**2+abs(c*1j*sqrt(2))**2)

    first, inverse, field = answers('spectral-bounds')
    assert first == max(-a+b, -a+c)
    assert inverse-a-b == 1
    assert field == -(a+b)+b

    first, inverse, field = answers('cholesky')
    assert first > 0 and b*b+first**2 == b*b+c*c
    assert inverse == (a*c/a)**2 + b*b
    assert field > 0 and (a*b/a)**2 + field**2 == b*b+c*c

    first, inverse, field = answers('positive-definite')
    assert first-a*a == 1
    assert min(-a+inverse, b+inverse) == c
    assert a*a-2*a*a+a*a+field == b

    first, inverse, field = answers('polar-factors')
    assert first == hypot(0,b)+hypot(-a,0)
    assert inverse > 0 and a*a+inverse**2 == a*a+b*b
    assert field*a == a*b*c

    first, inverse, field = answers('block-products')
    assert first == sum(1 for _ in range(a) for _ in range(b))
    assert inverse*b == a*b
    assert field == sum(c for _ in range(a+1))

    first, inverse, field = answers('matrix-calculus')
    # Symmetric differences are exact on these quadratic objectives.
    assert first == ((c+b)**2-(c-b)**2)/4
    assert ((inverse+a)**2-(inverse-a)**2)/2 == 2*a*c
    assert field == ((c+a)**2+(b-1)**2-(c-a)**2-(-1-b)**2)/4

    assert checked == KEYS
