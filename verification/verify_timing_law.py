#!/usr/bin/env python3
"""Verify exact correction conditions and finite-time Kerr loss calculations.

Run with Python 3 and NumPy. All checks use small in-memory photon sectors.
"""

from fractions import Fraction
from math import comb, exp, expm1, isclose, prod

import numpy as np
from numpy.polynomial.legendre import leggauss


def binomial_words(degree, spacing):
    return [
        {spacing * j: comb(degree, j) for j in range(parity, degree + 1, 2)}
        for parity in (0, 1)
    ]


def falling_power(n, k):
    return prod(range(n - k + 1, n + 1))


def verify_kl(degree, spacing, losses, order, labelled=False):
    """Check all Knill–Laflamme products for the stated loss sector."""
    photons = degree * spacing
    words = binomial_words(degree, spacing)
    assert sum(words[0].values()) == sum(words[1].values())
    for lost_first in range(losses + 1):
        lost_second = losses - lost_first
        supported = [
            {n - lost_first for n in word
             if n >= lost_first and photons - n >= lost_second}
            for word in words
        ]
        assert supported[0].isdisjoint(supported[1])
        # For a hidden allocation, differences smaller than the spacing
        # place distinct loss syndromes in distinct occupation residues.
        assert labelled or losses < spacing
        for power in range(2 * order + 1):
            moments = [
                sum(weight * falling_power(n, lost_first)
                    * falling_power(photons - n, lost_second) * n ** power
                    for n, weight in word.items())
                for word in words
            ]
            assert moments[0] == moments[1], (photons, lost_first, power, moments)
        if losses == 1 and degree == 2 * order + 2:
            # Distinct nodes make the Vandermonde square and invertible,
            # so the derivative images are linearly independent.
            assert all(len(support) == order + 1 for support in supported)


def verify_recurrence_example():
    """Check an N=8 kernel where a simultaneous coefficient zero splits it."""
    photons = 8
    # In an unnormalized polynomial Fock basis a_i acts by multiplication
    # by the occupation, followed by lowering. Rank is invariant under this
    # basis change. P(x)=x-4 and Q(x)=x-5 vanish together at row j=3.
    first = [(j + 1) * (j - 3) for j in range(photons)]
    second = [(photons - j) * (3 - j) for j in range(photons)]
    assert [j for j in range(photons) if first[j] == second[j] == 0] == [3]
    mean = []
    for start, stop in ((0, 3), (4, 8)):
        vector = {start: Fraction(1)}
        for j in range(start, stop):
            vector[j + 1] = -vector[j] * second[j] / first[j]
        for j in range(photons):
            assert first[j] * vector.get(j + 1, 0) + second[j] * vector.get(j, 0) == 0
        # Multiplying by binom(N,n)^-1 gives the relative squared norm
        # of a monomial basis vector in the normalized Fock inner product.
        # The full monomial norm is n!(N-n)! = N!/binom(N,n).
        weights = {n: amplitude ** 2 / comb(photons, n) for n, amplitude in vector.items()}
        mean.append(sum(n * weight for n, weight in weights.items()) / sum(weights.values()))
    assert mean[0] <= 3 < 4 <= mean[1]


def count_probabilities(photons, loss):
    """Physical loss count probabilities at loss=κT, with stable rare tails."""
    survival = exp(-loss)
    jump = -expm1(-loss)
    return np.array([
        comb(photons, lost) * jump ** lost * survival ** (photons - lost)
        for lost in range(photons + 1)
    ])


def timing_characteristic(loss, phase):
    """Characteristic integral over conditional, unobserved jump time."""
    argument = np.asarray(loss + 1j * phase, dtype=complex)
    normalizer = loss / -expm1(-loss) if loss else 1.0
    return normalizer * np.divide(
        -np.expm1(-argument), argument,
        out=np.ones_like(argument), where=argument != 0,
    )


def rail_infidelity(degree, spacing, rail, loss, angle):
    """Optimal deterministic decoder's conditional error for one fixed rail."""
    photons = degree * spacing
    occupations = []
    probabilities = []
    for distribution in binomial_words(degree, spacing):
        occupation = np.array(list(distribution))
        if rail == 1:
            occupation = photons - occupation
        weights = np.array(list(distribution.values()), dtype=float) * occupation
        surviving = occupation > 0
        occupations.append(occupation[surviving] - 1)
        probabilities.append(weights[surviving] / weights.sum())
    gaps = occupations[0][:, None] - occupations[1][None, :]
    cross = (np.sqrt(probabilities[0][:, None] * probabilities[1][None, :])
             * timing_characteristic(loss, angle * gaps))
    norm = np.linalg.svd(cross, compute_uv=False).sum()
    return (1 - norm) / 2


def infidelity(degree, spacing, loss, angles):
    # These witnesses have logical-independent rail probabilities 1/2.
    return sum(rail_infidelity(degree, spacing, rail, loss, angle)
               for rail, angle in enumerate(angles)) / 2


def verify_physical_channel(photons, loss, angles):
    """Compare the normalized integral against direct jump trajectories."""
    nodes, quadrature_weights = leggauss(32)
    times = (nodes + 1) / 2
    quadrature_weights /= 2
    norm_sum = np.zeros(photons + 1)
    p1 = count_probabilities(photons, loss)[1]
    occupations = np.arange(photons + 1)
    input_occupations = (occupations, photons - occupations)
    input_energy = sum(angle * n * (n - 1) / 2
                       for angle, n in zip(angles, input_occupations))
    for rail, angle in enumerate(angles):
        n = input_occupations[rail]
        valid = n > 0
        post_jump = list(input_occupations)
        post_jump[rail] = n - 1
        output_energy = sum(value * m * (m - 1) / 2
                            for value, m in zip(angles, post_jump))
        pre = np.exp(times[:, None] * (-loss * photons / 2 - 1j * input_energy))
        post = np.exp((1 - times[:, None])
                      * (-loss * (photons - 1) / 2 - 1j * output_energy))
        jump = (pre * post * np.exp(1j * output_energy)
                * np.sqrt(loss * n / p1))
        integrated = jump.T @ (quadrature_weights[:, None] * jump.conj())
        predicted = (np.sqrt(n[:, None] * n[None, :]) / photons
                     * timing_characteristic(loss, angle * (n[:, None] - n[None, :])))
        np.testing.assert_allclose(integrated[valid][:, valid], predicted[valid][:, valid],
                                   atol=2e-14, rtol=2e-14)
        norm_sum += integrated.diagonal().real
    np.testing.assert_allclose(norm_sum, 1, atol=2e-14, rtol=2e-14)


def verify_counts_and_examples():
    for photons in (1, 2, 4, 8, 12):
        for loss in (0.0003, 0.0012, 0.13, 1.8):
            counts = count_probabilities(photons, loss)
            np.testing.assert_allclose(counts.sum(), 1, atol=2e-14, rtol=2e-14)
            assert isclose(counts[0], exp(-photons * loss), rel_tol=2e-14)
            assert isclose(counts[1], -photons * exp(-(photons - 1) * loss) * expm1(-loss),
                           rel_tol=2e-14)
            verify_physical_channel(photons, loss, (0.27, -0.17))
    for loss, reference in (
        (0.0003, (4.5274403534e-6, 2.5818451385e-6)),
        (0.0012, (2.4516951498e-5, 4.0339617683e-5)),
    ):
        errors = []
        for degree in (2, 4):
            counts = count_probabilities(2 * degree, loss)
            errors.append(counts[2:].sum() + counts[1] * infidelity(degree, 2, loss, (0.2, 0.2)))
        np.testing.assert_allclose(errors, reference, atol=2e-14, rtol=2e-9)
        print(f"All-attempt errors at κT={loss:g}, |KT|=0.2 "
              f"are {errors[0]:.10g} (N=4) and {errors[1]:.10g} (N=8).")


def main():
    for order in range(16):
        degree = 2 * order + 2
        verify_kl(degree, 2, losses=1, order=order)
        verify_kl(degree, 1, losses=1, order=order, labelled=True)
    verify_kl(4, 3, losses=1, order=1)
    verify_kl(4, 3, losses=2, order=0)
    verify_recurrence_example()
    verify_counts_and_examples()
    for spacing, label in ((2, "hidden rail"), (1, "known rail")):
        for order in range(3):
            degree = 2 * order + 2
            phases = np.array([0.045, 0.035, 0.027, 0.022])
            errors = [infidelity(degree, spacing, 0.3 * phase, (phase, phase))
                      for phase in phases]
            exponent = np.polyfit(np.log(phases), np.log(errors), 1)[0]
            assert abs(exponent - 2 * (order + 1)) < 0.03, (label, degree, exponent)
            print(f"{label}, N={spacing * degree:d}, fitted short-time exponent {exponent:.5f}")
        phase = 0.02
        for order, coefficient in ((0, 1 / 12), (1, 1 / 60)):
            expected = coefficient * (spacing / 2) ** (2 * (order + 1))
            scaled = infidelity(2 * order + 2, spacing, 0, (phase, phase))
            assert isclose(scaled / phase ** (2 * (order + 1)), expected, rel_tol=0.002)
    print("Verified exact KL products, normalized jump trajectories, decoder witnesses and loss counts.")


if __name__ == "__main__":
    main()
