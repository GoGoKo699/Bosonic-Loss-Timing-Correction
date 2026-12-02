# Bosonic Loss Timing Correction

**How many photons does a two-mode Kerr memory need when it detects a loss but cannot tell when it happened?** With only the total loss count, a qubit needs eight photons for quartic suppression of the entanglement infidelity after one loss. With the lost mode identified, four photons suffice.

The modes have equal Markovian loss and known, nonzero self-Kerr. The encoder uses exactly $`N`$ photons, recovery acts at the end of an undriven hold of length $`T`$, and the jump time remains hidden. The photon thresholds hold for arbitrary encoders and deterministic endpoint decoders, including operations chosen as a function of $`T`$.

| Record supplied to the decoder | Minimum photons for $`O(T^{2r+2})`$ one-loss infidelity |
| --- | ---: |
| Total loss count | $`4(r+1)`$ |
| Total loss count and which mode lost the photon | $`2(r+1)`$ |

The recovery encodes into an even–odd pair of binomial number distributions whose moments match. With a mode label, consecutive occupations suffice. With only the count, spacing the occupied numbers by two creates a parity syndrome that distinguishes the two modes without resolving the logical state. A syndrome-dependent isometry recovers the qubit. The converse proves that no degenerate code can fit the required independent error images below the photon threshold.

## Science

- [Model and conditional channel](science/model.md) derives the quantum instrument and states the allowed records.
- [Exact photon thresholds](science/photon_threshold.md) proves the resource law and constructs the optimal codes for the short-time exponent.
- [Finite-time recovery and multiple losses](science/finite_time.md) gives the best decoder for the specified binomial encodings, counts every attempt, and constructs a twelve-photon code protecting the leading two-loss error.
- [Related work](references/RELATED_WORK.md) traces the binomial encoding and the known timing mechanism, and compares the threshold with pure-loss distance and Hamiltonian engineering.

The one-loss theorem concerns that conditional branch. If every run with two or more losses is flagged as an erasure, a larger photon count also raises the erasure probability. The finite-time comparison identifies when the eight-photon code improves over the four-photon code under this policy.

## Learn the project

The educational anchor is **Michael et al., *New class of quantum error-correcting codes for a bosonic mode***. The [source bridge](learning/BINOMIAL_CODE_BRIDGE.md) connects its loss and dephasing conditions to the time-dependent error operators. The [30 milestones](learning/MILESTONES.md) develop the model, proof, and recovery in order. The [LLM reading guide](llms.txt) maps questions to the corresponding scientific sections.

## Reproduce the checks

With Python and NumPy installed, run from the repository root:

```bash
python3 verification/verify_timing_law.py
```

The [verification guide](verification/README.md) identifies the exact moment checks, the independent channel calculations, and the finite-time examples they reproduce.

## Purpose and contact

This repository serves as a record of the work and a guide for the author’s self-directed learning. For discussion or potential collaboration, please contact Ruge Lin at [gogoko699@gmail.com](mailto:gogoko699@gmail.com).
