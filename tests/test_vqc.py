import math
import pytest
from vqc_expr import *


def circuit4():
    enc = feature_pair(0) + feature_pair(1)
    ans = (feature_pair(0, data=True) + [RY(q, f"ry{q+1}_1") for q in range(4)]
           + entangle(4, True, "cz") + [RX(q, f"rx{q+1}_1") for q in range(4)]
           + entangle(4, False, "cx"))
    return enc, ans


@pytest.mark.parametrize("obs", ["ZIII", "IXYZ", "YIIZ"])
def test_symbolic_matches_statevector(obs):
    enc, ans = circuit4()
    e = build_expression(4, enc, ans, obs, repeats=2, symbolic=True)
    assert e.check(trials=4) < 1e-12


def test_fixed_weights_matches_statevector():
    enc, ans = circuit4()
    e = build_expression(4, enc[:2], ans[2:], "ZZII", repeats=2, symbolic=False)
    assert e.check(trials=4) < 1e-12


def test_known_single_qubit_result():
    # <0|RY(t)† Z RY(t)|0> = cos t
    e = build_expression(1, [RY(0, "x")], [], "Z")
    assert e.text() == "cos(x)"
    assert abs(e(x=0.7) - math.cos(0.7)) < 1e-12


def test_harmonics_exact():
    enc = feature_pair(0)
    ans = [RY(q, f"ry{q+1}_1") for q in range(3)] + entangle(3) + [RZ(q, f"rz{q+1}_1") for q in range(3)]
    e = build_expression(3, enc, ans, "ZII", repeats=2, symbolic=False)
    e.harmonics()
    assert e.check_harmonics() < 1e-10


def test_harmonics_known_Y10():
    # RY(theta) on |0>, <Z> = cos(theta) = sqrt(4π/3) Y_10
    e = build_expression(1, feature_pair(0), [], "Z")
    sh = e.harmonics()
    a = evaluate(sh.coefs[(1, 0)], e.params, e.vals)
    assert abs(a - math.sqrt(4 * math.pi / 3)) < 1e-9


def test_term_limit():
    enc, ans = circuit4()
    with pytest.raises(TermLimitExceeded):
        build_expression(4, enc, ans, "YIIZ", repeats=2, limit=100)


def test_prng_deterministic():
    a, b = mulberry32(1), mulberry32(1)
    xs = [a() for _ in range(5)]
    assert xs == [b() for _ in range(5)] and all(0 <= x < 1 for x in xs)
