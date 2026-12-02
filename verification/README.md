# Verification

Use Python 3.10 or later and NumPy. From a fresh checkout run:

```bash
python3 -m pip install numpy
python3 verification/verify_timing_law.py
```

The [verifier](verify_timing_law.py) runs deterministic exact arithmetic for the binomial moment conditions through order 15, checks the cross-rail support constraints, and verifies the spacing-three code for the specified one- and two-loss errors. It checks the normalization of the one-loss channel by integrating the physical trajectory independently, with unequal Kerr coefficients and equal loss rates. It also checks a bounded recurrence example, the exact small-case formulas, and the binomial loss probabilities.

The fitted infidelity exponents are close to two, four, and six for count-only photon budgets 4, 8, and 12, and for rail-labelled budgets 2, 4, and 6. The finite-time comparison at dimensionless Kerr phase 0.2 places the two examples on opposite sides of the all-attempt crossover. The script checks numerical values within stated tolerances.

The finite checks exercise the attaining codes and the channel formulas. The [all-encoder lower bound](../science/photon_threshold.md) follows from the compactness and ordered-moment arguments. Its validity is independent of the fitted slopes or the selected examples.
