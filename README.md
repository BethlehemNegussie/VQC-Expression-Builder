# vqc_expr

Exact analytical expression  f(x, w) = <0|U(x,w)† O U(x,w)|0>  for variational quantum
circuits, via Pauli propagation in the Heisenberg picture (no 2ⁿ×2ⁿ matrices), with an
optional spherical-harmonic expansion in (θ, φ).

## Run
    pip install -r requirements.txt
    python -m vqc_expr          # demo
    python -m pytest -q         # tests

## Use
    from vqc_expr import *
    enc = feature_pair(0)
    ans = [RY(q, f"ry{q+1}_1") for q in range(3)] + entangle(3) + [RZ(q, f"rz{q+1}_1") for q in range(3)]
    e = build_expression(3, enc, ans, "ZII", repeats=2, symbolic=False, seed=1)
    print(e.text()); print(e.latex()); print(e(theta=0.3, phi=1.2)); print(e.check())
    sh = e.harmonics(); print(e.check_harmonics())

## Layout
| module | role |
|---|---|
| `pauli.py` | Pauli tables: rotation splitting (EPS), CNOT/CZ conjugation |
| `circuit.py` | `Gate`, helpers (`RX/RY/RZ/CNOT/CZ/feature_pair/entangle`), `build_circuit` |
| `propagation.py` | `propagate` (core engine), `evaluate`, `TermLimitExceeded` |
| `weights.py` | Mulberry32 PRNG, seeded trained weights |
| `statevector.py` | brute-force simulator for verification |
| `formatting.py` | text / LaTeX formulas, notation legend |
| `harmonics.py` | real spherical-harmonic projection, complex-basis conversion |
| `api.py` | `build_expression` → `Expression` (text, latex, call, check, harmonics), `benchmark` |
| `demo.py` | `python -m vqc_expr` |

## Contributions
This project was developed collaboratively.
Bethlehem Negussie: supplied computational approach into a modular Python package, including implementation level integration and testing.
Getabalew Manegerew: Responsible for the original mathematical formulation and derivation underlying the analytical expression generation method.
