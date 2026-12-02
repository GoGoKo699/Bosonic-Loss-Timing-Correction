# From binomial codes to recovery after a time-hidden Kerr loss

A final number measurement can tell a two-mode memory that it lost one photon. If the modes have Kerr nonlinearities, the lost photon also changes how the surviving occupations accumulate phase. A loss early in the interval and the same loss near its end leave different relative phases. The project asks how accurately an endpoint decoder can preserve a qubit when it learns the number lost, and how much it gains from a record identifying the mode.

The educational anchor is Michael, Silveri, Brierley, Albert, Salmilehto, Jiang and Girvin, *New class of quantum error-correcting codes for a bosonic mode*, Phys. Rev. X **6**, 031006 (2016). The section and equation numbers here refer to the [published-version preprint, arXiv:1602.00008v3](https://arxiv.org/pdf/1602.00008v3). It develops Knill–Laflamme correction for bosonic channels, explains how matching number moments protects a code, and describes the fixed-total-number family used here. [Journal version](https://doi.org/10.1103/PhysRevX.6.031006)

## Targeted reading

| Anchor location | What it supplies | Where this project uses it |
|---|---|---|
| [Section I, especially Eq. (1)](https://arxiv.org/pdf/1602.00008v3#page=2) | The error-overlap condition and a first loss-correction example. | The decoder preserves logical amplitudes while transferring error information to a syndrome. |
| [Section II, especially Eqs. (7)–(8)](https://arxiv.org/pdf/1602.00008v3#page=4) | Binomial number distributions, spacing and equal occupation moments. | The protected moment order sets the number of occupied levels. The classical record determines whether those levels need to be spaced apart. |
| [Section III](https://arxiv.org/pdf/1602.00008v3#page=5) | Kraus operators for damping and short-interval expansion. | The project derives a time average in the one-loss sector, where each trajectory has a Kerr phase before endpoint recovery. |
| [Section IV, paragraphs on self-Kerr](https://arxiv.org/pdf/1602.00008v3#page=9) | Known Kerr motion can be reversed on the no-loss branch. Averaging over unknown jump times produces dephasing on jump branches. | This phase spread becomes the error to suppress, at fixed photon number and at success probability one within the detected one-loss branch. |
| [Section V.A, Eqs. (27)–(30)](https://arxiv.org/pdf/1602.00008v3#page=9) | Fixed-total-number words and parity-based recovery of the simplest two-mode code. | The four-photon worked example below is inherited. The project proves the sharp photon threshold and the benefit of the optional rail flag. |

Use the [30-milestone map](MILESTONES.md) alongside these readings. The [model](../science/model.md) specifies the instruments and resource assumptions. The [threshold proof](../science/photon_threshold.md) establishes optimality over arbitrary encoders and deterministic decoders.

## Notation between the source and the project

| In Michael et al. | In this project | Meaning |
|---|---|---|
| The number operator for a mode | $`n_i=a_i^\dagger a_i`$ | Occupation of mode $`i\in\{1,2\}`$. |
| The total $`N_{\mathrm{tot}}`$ in Eq. (27) | $`N`$ | Photon count in every encoded state. The one-loss output space has dimension $`N`$. |
| The order parameter $`N`$ of Eqs. (7) and (27) | $`M-1`$, with $`M=2r+2`$ | One less than the highest binomial index. Here $`r`$ is the greatest timing derivative order corrected. |
| The Fock spacing $`S+1`$ | $`g\in\{1,2\}`$ | Separation between successive candidate occupations of the first mode. |
| The correction interval | $`T`$ | Storage duration. The physical jump time $`t`$ varies inside that interval and is hidden from the decoder. |
| The boson loss jump operator | $`a_i`$ apart from the common rate factor | It lowers the occupation of mode $`i`$ by one with a square-root amplitude. |

## A phase that survives the endpoint correction

Take two independent modes with the same loss rate. If a photon in mode $`i`$ is lost at time $`t`$, known Kerr evolution after the loss can be removed by undoing the full-duration Kerr frame in the survivor sector. This leaves the energy change across the jump acting for time $`t`$. In mode $`i`$, the energy of occupation $`n`$ is $`\chi_i n(n-1)/2`$. Its difference between adjacent occupations is $`\chi_i(n-1)`$, so the mode's contribution to the corrected jump is

```math
a_i\,e^{-i\chi_i(n_i-1)t}.
```

The remaining angle is proportional to an unknown time. Even with identical survival probabilities for both logical states, a mixture of different relative phase rotations can lower their transmitted coherence. The shift from $`n_i-1`$ to $`n_i`$ contributes only a scalar phase for a fixed trajectory. This is why the [proof](../science/photon_threshold.md) can use the powers $`a_i n_i^k`$ as its timing operators.

In the no-loss branch the total loss attenuation is a scalar on the fixed-number sector, and the full Kerr motion is known. On the one-loss branch the common decay rate again makes the branch probability independent of the input. The normalized jump time $`u=t/T`$ has a truncated exponential density. In the short-interval limit it approaches a uniform density, but for a finite interval the exact weight is needed. [Loss record and trajectory density](../science/model.md)

## Four and two photons at the first threshold

The four-photon words of the anchor's Eq. (28) put the first-mode occupation on even numbers:

```math
\lvert 0_L\rangle=\frac{\lvert0,4\rangle+\lvert4,0\rangle}{\sqrt{2}},
\qquad
\lvert 1_L\rangle=\lvert2,2\rangle .
```

Each entry below is the normalized survivor state after applying the indicated loss operator alone. Each nonzero unnormalized column vector has norm $`\sqrt{2}`$.

| Lost mode | Survivor from $`\lvert0_L\rangle`$ | Survivor from $`\lvert1_L\rangle`$ | First-mode parity |
|---|---|---|---|
| 1 | $`\lvert3,0\rangle`$ | $`\lvert1,2\rangle`$ | Odd |
| 2 | $`\lvert0,3\rangle`$ | $`\lvert2,1\rangle`$ | Even |

Parity identifies the lost mode without revealing the logical state. Measuring the full occupation separately would distinguish the two logical states and destroy their coherence. The four-dimensional survivor sector holds a pair of logical states for each parity. In one rail the physical phases of the two words differ by $`2\chi_i t`$. Under uniform jump timing with equal Kerr coefficients $`\chi_1=\chi_2=\chi`$, averaging gives coherence magnitude $`\lvert\operatorname{sinc}(\chi T)\rvert`$, where $`\operatorname{sinc}(z)=\sin(z)/z`$. The decoder can undo the known phase of the average. The conditional entanglement infidelity of this code is then

```math
\frac{1-\lvert\operatorname{sinc}(\chi T)\rvert}{2}
=\frac{(\chi T)^2}{12}+O((\chi T)^4).
```

The exact finite-loss-density formula uses the true timing weight. The displayed expansion uses uniform timing to illustrate the origin of the quadratic error. [Finite-interval calculation](../science/finite_time.md)

If the decoder gets the lost-mode label from the bath, the two-photon words $`(\lvert0,2\rangle+\lvert2,0\rangle)/\sqrt{2}`$ and $`\lvert1,1\rangle`$ suffice for quadratic suppression. Losing one photon from mode 1 maps the words to $`\lvert1,0\rangle`$ and $`\lvert0,1\rangle`$. Losing one from mode 2 maps them in reverse order. The two recovery maps can use the same two physical basis states because the external flag tells the decoder which inverse to apply.

## From the example to the sharp thresholds

The binomial family has parity classes of an index $`j`$ from zero to $`M=2r+2`$. Place the two logical words on the even and odd values of $`j`$, with amplitudes proportional to the square roots of the binomial coefficients. Their moments agree for every polynomial in $`j`$ of degree below $`M`$ because the difference of the two parity sums is a signed finite difference of order $`M`$. In the two-mode basis with first occupation $`g j`$, the partner occupation is $`N-g j`$, so both modes inherit the moment equality.

For timing errors $`E_{i,k}=a_i n_i^k`$ through order $`r`$, the same-mode overlap $`E_{i,k}^\dagger E_{i,l}`$ has occupation degree $`k+l+1`$. The extra degree comes from the norm of a loss, $`a_i^\dagger a_i=n_i`$. Matching moments through degree $`2r+1`$ therefore gives the required scalar compression of every same-mode overlap. With a rail flag, errors from distinct modes arrive in orthogonal classical records, and the code occupies consecutive possible first-mode levels by taking $`g=1`$. With only the count available, cross-mode overlaps shift the first-mode occupation by one. Taking $`g=2`$ makes the shifted vector orthogonal to the code support and lets the decoder separate the mode syndromes itself.

The converse accounts for arbitrary encodings. In the labelled setting, too few levels would let low-degree polynomials isolate each rank-one occupation projector, which prevents a two-dimensional subspace from giving scalar overlaps. In the count-only setting, a hidden dependence among mode syndromes would put the code inside the kernel of a two-term recurrence between neighboring occupations. Its basis vectors would have separate ordered supports. Low moments distinguish those supports and again isolate rank-one projections on the code. The kernel cannot contain a code correcting the timing errors. Consequently, all $`2(r+1)`$ timing syndromes must fit with two logical dimensions each in the $`N`$-dimensional survivor sector. [Both dimension bounds](../science/photon_threshold.md)

The short-time statement uses the physical channel, rather than positing exact access to each timing derivative. A decoder that corrects the Taylor polynomial has a residual amplitude of order $`T^{r+1}`$ and hence infidelity of order $`T^{2r+2}`$. Conversely, the squared norm of a timing polynomial integrated over the whole interval bounds the size of every coefficient. Even if the encoder and recovery depend on $`T`$, infidelity vanishing too rapidly would force a convergent subsequence to correct all required timing derivatives exactly. Combining this implication with the dimension bounds gives the two minimum counts.

## Relating conditional accuracy to a full memory run

The result concerns a fixed input photon number, both Kerr slopes nonzero, equal loss rates and ideal endpoint recovery with neither mid-interval control nor a protected bypass for the logical state. The denominator for the conditional infidelity is the state-independent probability of exactly one loss. For an experiment, the no-loss branch, every decoded one-loss branch and every branch with multiple losses all enter the count of attempts.

When the receiver flags two or more losses as erasures, the overall entanglement infidelity with an orthogonal erasure output has two terms. One is the erasure probability. The other is the one-loss probability times the conditional infidelity. The four- and eight-photon examples isolate this tradeoff. At fixed physical rates and short intervals, the additional two-loss erasures outweigh the improvement in the eight-photon code's one-loss branch. With sufficiently weak damping relative to the timing spread, the ordering reverses. The [finite-time account](../science/finite_time.md) computes the crossover for those two fixed codes and shows how spacing three lets a twelve-photon code also accept two losses, changing the leading erasure power.

The anchor supplies the binomial encoding and the original physical explanation of Kerr timing dephasing. The short-time converse, the comparison between the two endpoint records and the resulting photon thresholds are developed in the [project proof](../science/photon_threshold.md). [Related work and boundaries](../references/RELATED_WORK.md)
