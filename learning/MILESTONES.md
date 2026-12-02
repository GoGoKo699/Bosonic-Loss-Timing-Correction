# Project understanding map

The 30 milestones connect the physics of two lossy Kerr modes to the minimum photon count for a specified one-loss error power. The **12 background and preliminaries milestones** cover the interface, the loss channel and the exact correction criterion. The **18 narrative and innovation milestones** build the dimension bound and attaining code, then connect the conditional law to finite-time memory performance.

The [binomial-code bridge](BINOMIAL_CODE_BRIDGE.md) links the relevant parts of Michael et al. to this project. The [scientific account](../science/README.md) gives the exact statements and proofs.

| Phase | Milestones | Connection |
|---|---|---|
| Background and preliminaries | [M01](#m01-a-qubit-at-fixed-total-photon-number)–[M04](#m04-loss-trajectories-with-equal-rates) | Occupation, loss and Kerr evolution |
| Background and preliminaries | [M05](#m05-an-endpoint-count-flag)–[M08](#m08-entanglement-fidelity) | The endpoint record, conditioned channel and fidelity |
| Background and preliminaries | [M09](#m09-the-knilllaflamme-condition)–[M12](#m12-the-complete-endpoint-memory-question) | Exact recovery, moments and syndrome capacity |
| Research | [M13](#m13-the-first-timing-derivatives)–[M18](#m18-packing-the-error-images) | Timing derivatives and the photon lower bounds |
| Research | [M19](#m19-even-and-odd-binomial-moments)–[M22](#m22-the-asymptotic-upper-bound) | Binomial words and deterministic endpoint recovery |
| Research | [M23](#m23-extracting-unavoidable-timing-modes)–[M25](#m25-the-sharp-photon-thresholds) | The optimized short-time law and photon thresholds |
| Research | [M26](#m26-a-finite-interval-coherence-check)–[M30](#m30-the-full-resource-account) | Finite-time coherence, ordinary loss and performance per attempt |

## Phase I. Background and preliminaries

### M01 A qubit at fixed total photon number

**Central question.** What physical degrees of freedom hold the logical qubit?

**Understanding target.** Describe the fixed-number sector as the span of the two-mode occupations with the same total. Explain why its dimension grows by one for each added photon and why the logical input can be entangled with an inert reference.

**Prerequisites.** None within this map.

**Conceptual connection.** The total energy budget fixes the code's ambient dimension while leaving many ways to distribute the photons between the two modes.

**Sources.** [Physical model and loss statistics](../science/model.md) · [Michael et al., Sec. V.A](https://arxiv.org/pdf/1602.00008v3#page=9)

### M02 Annihilation and survivor occupations

**Central question.** What does a jump in one mode do to a two-mode basis state?

**Understanding target.** Apply the square-root occupation amplitude for the lost mode. Track both the shifted occupations and the change from the input sector to the survivor sector.

**Prerequisites.** [M01](#m01-a-qubit-at-fixed-total-photon-number).

**Conceptual connection.** Different physical loss histories can arrive at the same survivor occupation. These overlaps determine whether a common decoder can separate them.

**Sources.** [Physical model and loss statistics](../science/model.md) · [Michael et al., Sec. I](https://arxiv.org/pdf/1602.00008v3#page=2)

### M03 Occupation-dependent phase

**Central question.** Why can the same lost photon produce different logical phases?

**Understanding target.** Compare the Kerr energies at occupations before and after a jump. Identify the first difference of the quadratic spectrum as a linear function of the lost mode's initial occupation.

**Prerequisites.** [M02](#m02-annihilation-and-survivor-occupations).

**Conceptual connection.** The slope of the transition energy is the term that changes relative phases across a superposition when the jump time varies.

**Sources.** [Physical model and loss statistics](../science/model.md) · [Michael et al., Sec. IV](https://arxiv.org/pdf/1602.00008v3#page=9)

### M04 Loss trajectories with equal rates

**Central question.** How can the dissipative evolution be organized by loss count?

**Understanding target.** Describe the vacuum baths as two independent Markovian loss channels. Derive the total instantaneous loss rate from the sum of the two occupation operators.

**Prerequisites.** [M01](#m01-a-qubit-at-fixed-total-photon-number), [M02](#m02-annihilation-and-survivor-occupations).

**Conceptual connection.** Equal decay rates make the total rate scalar in each sector. The count statistics then separate from the unknown logical state.

**Sources.** [Physical model and loss statistics](../science/model.md) · [Michael et al., Sec. III](https://arxiv.org/pdf/1602.00008v3#page=5)

### M05 An endpoint count flag

**Central question.** What information can one terminal total-number measurement reveal?

**Understanding target.** Read the initial total minus the survivor total as the loss count. Explain why a fixed count gives an orthogonal flag while leaving the lost mode and its time unresolved.

**Prerequisites.** [M02](#m02-annihilation-and-survivor-occupations), [M04](#m04-loss-trajectories-with-equal-rates).

**Conceptual connection.** The same loss flag can conceal environments that carry different amounts of information. The extra record studied here is the mode label alone.

**Sources.** [Physical model and loss statistics](../science/model.md) · [Michael et al., Sec. V.A](https://arxiv.org/pdf/1602.00008v3#page=10)

### M06 Removing the known Kerr frame

**Central question.** What phase evolution can the endpoint always undo?

**Understanding target.** Separate free evolution after the jump from the input-sector evolution before it. When no photon is lost, explain why inverse Kerr evolution fully restores the state on that branch.

**Prerequisites.** [M03](#m03-occupation-dependent-phase), [M04](#m04-loss-trajectories-with-equal-rates), [M05](#m05-an-endpoint-count-flag).

**Conceptual connection.** After exactly one loss, undoing the final-sector Kerr evolution leaves a phase accumulated from a transition frequency acting for the unknown jump time.

**Sources.** [Physical model and loss statistics](../science/model.md) · [Michael et al., Sec. IV](https://arxiv.org/pdf/1602.00008v3#page=9)

### M07 The conditional channel

**Central question.** How does conditioning on exactly one loss yield a normalized quantum channel?

**Understanding target.** Integrate over the physical jump time and sum over the two modes. Verify trace preservation after normalization using the fixed total input photon number.

**Prerequisites.** [M04](#m04-loss-trajectories-with-equal-rates), [M05](#m05-an-endpoint-count-flag), [M06](#m06-removing-the-known-kerr-frame).

**Conceptual connection.** The one-loss map has a state-independent normalization. Its entanglement fidelity measures recovery in a definite detected branch.

**Sources.** [Physical model and loss statistics](../science/model.md) · [Michael et al., Sec. III](https://arxiv.org/pdf/1602.00008v3#page=5)

### M08 Entanglement fidelity

**Central question.** How do we test whether endpoint recovery preserves quantum coherence?

**Understanding target.** Use a maximally entangled logical qubit and reference. Interpret decoder infidelity as probability outside their original maximally entangled state.

**Prerequisites.** [M01](#m01-a-qubit-at-fixed-total-photon-number), [M07](#m07-the-conditional-channel).

**Conceptual connection.** Restoring populations alone can preserve a classical bit while destroying coherence. Fidelity with a reference detects the distinction.

**Sources.** [Physical model and loss statistics](../science/model.md) · [Photon threshold and proof](../science/photon_threshold.md)

### M09 The Knill–Laflamme condition

**Central question.** What does exact correctability demand of two errors on the same code?

**Understanding target.** Read the compressed product of two errors as a scalar times the logical identity. Explain why this gives identical overlaps for both logical states and zero overlaps between differing logical states.

**Prerequisites.** [M02](#m02-annihilation-and-survivor-occupations), [M08](#m08-entanglement-fidelity).

**Conceptual connection.** Scalar overlaps make it possible to transfer error information into a syndrome while preserving the unknown logical amplitudes.

**Sources.** [Photon threshold and proof](../science/photon_threshold.md) · [Michael et al., Sec. I](https://arxiv.org/pdf/1602.00008v3#page=2)

### M10 Occupation moments as overlap data

**Central question.** Why do powers of photon number appear in an error correction criterion?

**Understanding target.** For loss followed by occupation-dependent phase, recognize same-mode error products as polynomials of the occupation. Relate scalar compression of diagonal polynomials to matching moments between logical words with disjoint supports.

**Prerequisites.** [M03](#m03-occupation-dependent-phase), [M09](#m09-the-knilllaflamme-condition).

**Conceptual connection.** A simple condition on number distributions can protect coherence from the timing of an error, even when the recovery acts on quantum states.

**Sources.** [Photon threshold and proof](../science/photon_threshold.md) · [Michael et al., Sec. II](https://arxiv.org/pdf/1602.00008v3#page=4)

### M11 Error rank and syndrome capacity

**Central question.** How much survivor space does exact recovery need?

**Understanding target.** Diagonalize the error Gram matrix and distinguish its rank from the number of error operators in a chosen list. Account for two physical dimensions for every independent syndrome direction of a logical qubit.

**Prerequisites.** [M01](#m01-a-qubit-at-fixed-total-photon-number), [M09](#m09-the-knilllaflamme-condition).

**Conceptual connection.** A dimension bound requires a proof of rank. A degenerate code can share a syndrome between error operators that act identically on the code.

**Sources.** [Photon threshold and proof](../science/photon_threshold.md) · [Michael et al., Sec. I](https://arxiv.org/pdf/1602.00008v3#page=2)

### M12 The complete endpoint memory question

**Central question.** Which resources and accuracy notions define the two comparisons?

**Understanding target.** Specify two modes, a fixed input photon number, equal decay rates, known nonzero Kerr slopes, no protected bypass, and deterministic endpoint decoding. Contrast the count record with the count and mode record, keeping jump time hidden in both.

**Prerequisites.** [M05](#m05-an-endpoint-count-flag), [M07](#m07-the-conditional-channel), [M08](#m08-entanglement-fidelity), [M11](#m11-error-rank-and-syndrome-capacity).

**Conceptual connection.** The optimization asks how photon cost changes when the decoder learns one bit. It fixes photon number as the interval tends to zero and measures the one-loss branch separately from run frequency.

**Sources.** [Physical model and loss statistics](../science/model.md) · [Photon threshold and proof](../science/photon_threshold.md)

## Phase II. Research

### M13 The first timing derivatives

**Central question.** Which errors determine increasingly high orders of short-time protection?

**Understanding target.** Expand the residual Kerr exponential after a loss. Identify one operator for each mode and each derivative degree through the selected order.

**Prerequisites.** [M06](#m06-removing-the-known-kerr-frame), [M10](#m10-occupation-moments-as-overlap-data), [M12](#m12-the-complete-endpoint-memory-question).

**Conceptual connection.** Random timing creates different scaled error amplitudes from one physical loss. Correcting annihilation covers degree zero alone.

**Sources.** [Physical model and loss statistics](../science/model.md) · [Photon threshold and proof](../science/photon_threshold.md) · [Michael et al., Sec. IV](https://arxiv.org/pdf/1602.00008v3#page=9)

### M14 The same-mode moment bound

**Central question.** How do diagonal products give a photon lower bound even when the mode is known?

**Understanding target.** Use the same-mode products and the identity to obtain scalar compression of every diagonal occupation polynomial through degree twice the derivative order plus one. Explain why interpolation would otherwise isolate each number state.

**Prerequisites.** [M09](#m09-the-knilllaflamme-condition), [M10](#m10-occupation-moments-as-overlap-data), [M13](#m13-the-first-timing-derivatives).

**Conceptual connection.** A rank-one occupation projector can compress to a scalar on a qubit only if that scalar is zero. A complete set of number projectors cannot all compress to zero.

**Sources.** [Photon threshold and proof](../science/photon_threshold.md)

### M15 A null syndrome imposes a recurrence

**Central question.** What form would a degeneracy of the count-only error Gram matrix take?

**Understanding target.** Write a vanishing linear combination of errors as two polynomials multiplying the two loss shifts. In the occupation basis each survivor row constrains two neighboring input coordinates.

**Prerequisites.** [M02](#m02-annihilation-and-survivor-occupations), [M11](#m11-error-rank-and-syndrome-capacity), [M13](#m13-the-first-timing-derivatives), [M14](#m14-the-same-mode-moment-bound).

**Conceptual connection.** The two loss operators coincide in total count but differ by one step of the first-mode occupation. That physical geometry makes a putative degeneracy a two-diagonal kernel problem.

**Sources.** [Photon threshold and proof](../science/photon_threshold.md)

### M16 Ordered intervals in the recurrence kernel

**Central question.** What structure survives when some recurrence coefficients vanish?

**Understanding target.** Separate equations with two nonzero coefficients from one-coordinate constraints. Explain why surviving components each support one ordered-interval kernel vector and why polynomial root counting limits their number.

**Prerequisites.** [M15](#m15-a-null-syndrome-imposes-a-recurrence).

**Conceptual connection.** A polynomial of bounded degree can remove only a limited number of pivots. The nullspace is therefore small and organized by disjoint occupation intervals.

**Sources.** [Photon threshold and proof](../science/photon_threshold.md)

### M17 Occupation moments resolve the intervals

**Central question.** How can diagonal moments rule out a qubit encoded across the kernel intervals?

**Understanding target.** Read the moment determinant as an average of a Vandermonde product over independent draws from ordered intervals. Show why the determinant is positive and why the interval projectors then lie in the span of the compressed moments.

**Prerequisites.** [M14](#m14-the-same-mode-moment-bound), [M16](#m16-ordered-intervals-in-the-recurrence-kernel).

**Conceptual connection.** The moments would expose each interval's rank-one component to the bath. A valid qubit code must evade this exposure, which rules out Gram degeneracy here.

**Sources.** [Photon threshold and proof](../science/photon_threshold.md)

### M18 Packing the error images

**Central question.** Where does the count-only factor of four come from?

**Understanding target.** Combine the full error Gram rank with the dimension of the one-loss sector. Count the two logical dimensions per syndrome and the two modes contributing independent timing derivatives.

**Prerequisites.** [M11](#m11-error-rank-and-syndrome-capacity), [M13](#m13-the-first-timing-derivatives), [M17](#m17-occupation-moments-resolve-the-intervals).

**Conceptual connection.** The count record leaves both modes in one output sector. Orthogonal syndrome directions consume optical degrees of freedom even if the decoder eventually infers the lost mode.

**Sources.** [Photon threshold and proof](../science/photon_threshold.md)

### M19 Even and odd binomial moments

**Central question.** What code realizes the required occupation-moment identities?

**Understanding target.** Use the alternating binomial sum as a finite difference of a polynomial. Explain why the even and odd binomial distributions agree through the desired moment degree.

**Prerequisites.** [M10](#m10-occupation-moments-as-overlap-data), [M13](#m13-the-first-timing-derivatives), [M14](#m14-the-same-mode-moment-bound).

**Conceptual connection.** Assigning these distributions to orthogonal codewords turns the moment identities into scalar compressions of all same-mode products.

**Sources.** [Photon threshold and proof](../science/photon_threshold.md) · [Michael et al., Sec. II](https://arxiv.org/pdf/1602.00008v3#page=4) · [Sec. V.A](https://arxiv.org/pdf/1602.00008v3#page=9)

### M20 Occupation spacing replaces the external record

**Central question.** Why do the two code constructions use different spacing?

**Understanding target.** For the count-only code, track how a cross-mode product shifts the occupation by one and leaves the spacing-two support. For a supplied mode label, explain why the same products vanish by orthogonality of the classical labels.

**Prerequisites.** [M05](#m05-an-endpoint-count-flag), [M09](#m09-the-knilllaflamme-condition), [M18](#m18-packing-the-error-images), [M19](#m19-even-and-odd-binomial-moments).

**Conceptual connection.** Either the physical survivor space or the external flag supplies the separation. With the flag the code can use consecutive occupations, giving the factor of two.

**Sources.** [Photon threshold and proof](../science/photon_threshold.md) · [Michael et al., Sec. V.A](https://arxiv.org/pdf/1602.00008v3#page=10)

### M21 The endpoint decoder

**Central question.** How does exact correction of the derivative errors produce a physical recovery map?

**Understanding target.** Construct the syndrome isometry from the Gram eigenvectors and correct the logical state with the same map on every syndrome. Allow a deterministic extension to any unused survivor subspace.

**Prerequisites.** [M09](#m09-the-knilllaflamme-condition), [M11](#m11-error-rank-and-syndrome-capacity), [M19](#m19-even-and-odd-binomial-moments), [M20](#m20-occupation-spacing-replaces-the-external-record).

**Conceptual connection.** The mode label tells which recovery to apply when present. In its absence a parity check in the spacing-two construction can extract that distinction from the survivors without resolving the logical occupation.

**Sources.** [Photon threshold and proof](../science/photon_threshold.md) · [Michael et al., Sec. V.A](https://arxiv.org/pdf/1602.00008v3#page=10)

### M22 The asymptotic upper bound

**Central question.** Why does correcting amplitudes through degree r give infidelity of order twice the next degree?

**Understanding target.** Bound the Taylor remainder uniformly at fixed photon number. Project the decoded Choi vector outside the target state and square the residual norm before averaging over the physical loss trajectories.

**Prerequisites.** [M07](#m07-the-conditional-channel), [M08](#m08-entanglement-fidelity), [M13](#m13-the-first-timing-derivatives), [M21](#m21-the-endpoint-decoder).

**Conceptual connection.** The remainder describes error amplitudes of order T to the next degree. The entanglement test sees their probability, which has twice the power.

**Sources.** [Photon threshold and proof](../science/photon_threshold.md) · [Michael et al., Sec. III](https://arxiv.org/pdf/1602.00008v3#page=5)

### M23 Extracting unavoidable timing modes

**Central question.** Why can a continuum of random jump times force the derivative errors on every good decoder?

**Understanding target.** Use the positive Gram matrix of timing monomials to bound every Taylor coefficient by the integrated error, after accounting for the uniform Taylor remainder.

**Prerequisites.** [M07](#m07-the-conditional-channel), [M08](#m08-entanglement-fidelity), [M13](#m13-the-first-timing-derivatives), [M22](#m22-the-asymptotic-upper-bound).

**Conceptual connection.** A cancellation at one jump time cannot cancel a polynomial throughout the interval. Integrating the squared error over all jump times makes this principle quantitative.

**Sources.** [Photon threshold and proof](../science/photon_threshold.md)

### M24 Encoders and decoders that vary with duration

**Central question.** How does an exact derivative obstruction constrain duration-dependent recovery?

**Understanding target.** Take a convergent subsequence of encoders and decoders or their fixed finite-dimensional dilations. Divide each Choi error component by its leading interval power before taking the limit.

**Prerequisites.** [M09](#m09-the-knilllaflamme-condition), [M18](#m18-packing-the-error-images), [M23](#m23-extracting-unavoidable-timing-modes).

**Conceptual connection.** If the optimized infidelity vanished too rapidly, the limiting maps would exactly correct derivative errors that cannot fit at the given photon count. Fixed photon number supplies the compact ambient spaces.

**Sources.** [Photon threshold and proof](../science/photon_threshold.md)

### M25 The sharp photon thresholds

**Central question.** How do the exact lower bounds and realizing codes combine for both records?

**Understanding target.** Recover the two minimum photon counts for each target order. Convert them into short-time exponents at fixed N, including the constant-error sectors below the first nontrivial threshold.

**Prerequisites.** [M14](#m14-the-same-mode-moment-bound), [M18](#m18-packing-the-error-images), [M20](#m20-occupation-spacing-replaces-the-external-record), [M22](#m22-the-asymptotic-upper-bound), [M24](#m24-encoders-and-decoders-that-vary-with-duration).

**Conceptual connection.** Quadratic suppression begins at four photons with count only or two with a mode label. Quartic suppression begins at eight or four, respectively.

**Sources.** [Photon threshold and proof](../science/photon_threshold.md)

### M26 A finite-interval coherence check

**Central question.** How can we compute the actual one-loss fidelity for the displayed binomial code?

**Understanding target.** Connect the unknown timing to the time average of a phase difference between occupation pairs. Explain how the off-diagonal survivor block measures logical coherence and why its trace norm gives the optimized value for these fixed words.

**Prerequisites.** [M06](#m06-removing-the-known-kerr-frame), [M07](#m07-the-conditional-channel), [M20](#m20-occupation-spacing-replaces-the-external-record), [M21](#m21-the-endpoint-decoder), [M25](#m25-the-sharp-photon-thresholds).

**Conceptual connection.** This gives finite-duration checks without replacing the asymptotic lower bound by a numerical optimization over selected codes.

**Sources.** [Finite-time and all-attempt analysis](../science/finite_time.md)

### M27 Timing protection and ordinary loss distance

**Central question.** Why can a code that corrects more ordinary losses still incur a quadratic timing error?

**Understanding target.** Compare the error operators for several pure losses with the derivatives of one Kerr-dressed loss. Use the seven-photon pure-loss example alongside the eight-photon count-only timing threshold.

**Prerequisites.** [M13](#m13-the-first-timing-derivatives), [M18](#m18-packing-the-error-images), [M25](#m25-the-sharp-photon-thresholds).

**Conceptual connection.** Ordinary loss distance counts jumps. Hidden-time protection depends on how each jump's amplitude varies with occupation during the storage interval.

**Sources.** [Photon threshold and proof](../science/photon_threshold.md) · [Related work](../references/RELATED_WORK.md)

### M28 Counting every attempt

**Central question.** When does higher-order conditional fidelity improve the full flagged memory?

**Understanding target.** Combine exact no-loss recovery, the probability-weighted one-loss infidelity and the probability of flagged higher losses. Keep an erasure, a successfully decoded branch and logical distortion distinct.

**Prerequisites.** [M04](#m04-loss-trajectories-with-equal-rates), [M07](#m07-the-conditional-channel), [M22](#m22-the-asymptotic-upper-bound), [M26](#m26-a-finite-interval-coherence-check).

**Conceptual connection.** Two or more losses may dominate the total loss of fidelity even if the one-loss conditional error improves substantially. Compare the two-loss erasures of the four- and eight-photon strategies with the three-loss erasures of the spacing-three example.

**Sources.** [Physical model and loss statistics](../science/model.md) · [Finite-time and all-attempt analysis](../science/finite_time.md)

### M29 What numerical checks establish

**Central question.** Which parts of the result can be verified at selected photon counts and intervals?

**Understanding target.** Distinguish a direct moment check, a finite-time fixed-code calculation and a proof for arbitrary codes and sufficiently short times. Interpret a fitted power alongside its limiting assumptions.

**Prerequisites.** [M19](#m19-even-and-odd-binomial-moments), [M24](#m24-encoders-and-decoders-that-vary-with-duration), [M26](#m26-a-finite-interval-coherence-check), [M28](#m28-counting-every-attempt).

**Conceptual connection.** Exact binomial identities and numerical fidelity checks diagnose different failure modes. The converse establishes that no different encoder improves the power at fixed photon count.

**Sources.** [Photon threshold and proof](../science/photon_threshold.md) · [Finite-time and all-attempt analysis](../science/finite_time.md)

### M30 The full resource account

**Central question.** How should both figures of merit guide an endpoint-memory design?

**Understanding target.** Explain why hidden Kerr timing creates a photon cost, why retaining the mode label reduces it, and how the physical count distribution affects the gain. Identify assumptions that changing the apparatus would change.

**Prerequisites.** [M12](#m12-the-complete-endpoint-memory-question), [M25](#m25-the-sharp-photon-thresholds), [M26](#m26-a-finite-interval-coherence-check), [M27](#m27-timing-protection-and-ordinary-loss-distance), [M28](#m28-counting-every-attempt), [M29](#m29-what-numerical-checks-establish).

**Conceptual connection.** The photon thresholds answer what one-loss protection is possible with a specified record. Finite-time and all-attempt performance then determine how that protection appears in a memory run.

**Sources.** [Physical model and loss statistics](../science/model.md) · [Photon threshold and proof](../science/photon_threshold.md) · [Finite-time and all-attempt analysis](../science/finite_time.md) · [Related work](../references/RELATED_WORK.md)
