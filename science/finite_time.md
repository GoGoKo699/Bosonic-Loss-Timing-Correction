# Finite-time recovery and the cost of multiple losses

The optimal recovery for the fixed binomial encodings can be found at finite time. It gives an exact comparison between the four- and eight-photon encodings when two or more losses are flagged as erasures. A spacing-three twelve-photon encoding also corrects the leading error from two losses, which moves the erasure threshold to three losses.

## Optimal recovery for the fixed binomial code

Let $`h=\kappa T`$, $`\delta_i=\chi_iT`$, and $`N=4q`$ with $`q\geq1`$. The two codewords use even and odd values of $`j`$ respectively, with first-mode occupation $`n_1=2j`$ and squared amplitudes $`\binom{2q}{j}/2^{2q-1}`$. Condition on exactly one loss, and undo the known Kerr evolution in the $`N-1`$ sector. The scaled jump time $`u=t/T`$ then has density $`w_h(u)=he^{-hu}/(1-e^{-h})`$ on $`[0,1]`$. The characteristic function used below is

```math
\Phi_h(v)=\int_0^1w_h(u)e^{-ivu}\,du
=\frac{h\bigl(1-e^{-h-iv}\bigr)}{(1-e^{-h})(h+iv)}.
```

At $`h=0`$ the continuous extension is $`\Phi_0(v)=e^{-iv/2}\mathrm{sinc}(v/2)`$, with $`\mathrm{sinc}(x)=\sin(x)/x`$. The extension is a limit of the conditional channel. The unconditioned probability of one loss is zero at $`h=0`$.

The parity of the final first-mode occupation distinguishes the two loss modes because the initial first-mode occupation is even. This syndrome can be extracted coherently or measured without resolving the occupation. In each parity sector the recovered system still has two disjoint subspaces corresponding to the two logical supports. The probability of each loss mode, conditional on one loss, is $`1/2`$ for all encoded inputs. This follows from the common mean $`N/2`$ in each mode and the disjoint logical supports.

Let $`p_{i,\mu}(a)`$ be the probability of initial occupation $`a`$ in the losing mode $`i`$, conditional on codeword $`\mu`$ and a loss in mode $`i`$. It is the initial probability of that occupation multiplied by $`2a/N`$. Use the initial occupation to index the corresponding post-loss basis vector. In mode sector $`i`$ the image of the logical coherence $`|0\rangle\langle1|`$ is the matrix

```math
(M_i)_{ab}=\sqrt{p_{i,0}(a)p_{i,1}(b)}\,\Phi_h\bigl(\delta_i(a-b)\bigr).
```

The optimal entanglement fidelity in this sector is $`(1+\lVert M_i\rVert_1)/2`$, where $`\lVert\cdot\rVert_1`$ is the sum of singular values. To see the upper bound, write the fidelity as one quarter of the sum of the two population terms and twice the real part of the coherence term. Each population term is at most one. The coherence term is the pairing of $`M_i`$ with the appropriate block of the adjoint of the decoding channel applied to a logical matrix unit. That block is an operator-norm contraction, by unital complete positivity of the adjoint. The pairing has magnitude at most $`\lVert M_i\rVert_1`$.

For equality, use a recovery isometry that maps each support labelled by $`\mu`$ into $`|\mu\rangle`$ tensored with a common syndrome space. Choose the two syndrome isometries using the left and right singular vectors of $`M_i`$, so that discarding the syndrome gives the positive coherence $`\lVert M_i\rVert_1`$. This maps both logical populations correctly and aligns the surviving coherence. The isometry can be extended arbitrarily outside the occupied subspaces. Combining the optimal recoveries across the two parity sectors gives

```math
\epsilon_N^{\mathrm{bin}}(h,\delta_1,\delta_2)
= \frac{1}{2}-\frac{\lVert M_1\rVert_1+\lVert M_2\rVert_1}{4}.
```

This optimization is over all endpoint decoders for the specified binomial code. The optimal exponent over arbitrary encoders is a separate statement.

## Four and eight photons

For equal Kerr coefficients write $`\delta=\chi T`$. The two mode sectors give the same fidelity because exchanging the modes preserves both codewords. With four photons, conditional on a specified rail losing a photon, its initial occupation is four for one logical support and two for the other. Thus

```math
\epsilon_4^{\mathrm{bin}}(h,\delta,\delta)
=\frac{1-|\Phi_h(2\delta)|}{2}.
```

With eight photons, the occupation lists for the two logical supports are $`(4,8)`$ and $`(2,6)`$ after omitting zero-weight occupations. Their loss-weighted probabilities are $`(3/4,1/4)`$ and $`(1/4,3/4)`$. The coherence matrix in either mode is

```math
M=\frac14\begin{pmatrix}
\sqrt{3}\,\Phi_h(2\delta) & 3\Phi_h(-2\delta)\\
\Phi_h(6\delta) & \sqrt{3}\,\Phi_h(2\delta)
\end{pmatrix}.
```

For a two-by-two matrix, $`\lVert M\rVert_1^2=\lVert M\rVert_{\mathrm F}^2+2|\det M|`$. In the uniform time limit, the row and column phase factors cancel from the singular values. Write $`s=\mathrm{sinc}(\delta)`$ and $`t=\mathrm{sinc}(3\delta)`$. Near zero the real matrix has nonnegative determinant, and $`\lVert M\rVert_1^2=(21s^2+t^2-6st)/16`$. The two fixed-code infidelities are

```math
\begin{aligned}
\epsilon_4^{\mathrm{bin}}(0,\delta,\delta)&=\delta^2/12+O(\delta^4),\\
\epsilon_8^{\mathrm{bin}}(0,\delta,\delta)&=\delta^4/60+O(\delta^6).
\end{aligned}
```

The coefficients use the best decoder for each displayed code. The exact formula with $`\Phi_h`$ applies at finite $`h`$.

## Counting every attempt

From a fixed total occupation $`N`$, each loss reduces the occupation by one. At occupation $`m`$ the total jump rate is $`m\kappa`$, since the two modes decay at the same rate. The total count is thus the elementary pure-death process with the distribution

```math
p_\ell(N,h)=\binom N\ell (1-e^{-h})^\ell e^{-(N-\ell)h}.
```

This distribution is independent of the encoded state. A final total-number measurement detects the count. When no photon is lost the attenuation is a scalar on the code, so undoing the deterministic Kerr evolution restores the logical state exactly. If the decoder accepts exactly the zero- and one-loss branches and flags all other attempts as erasures, its entanglement infidelity on the output that includes the erasure flag is

```math
E_N(h,\delta)=p_{\geq2}(N,h)+p_1(N,h)\epsilon_N^{\mathrm{bin}}(h,\delta,\delta).
```

Here an erasure is orthogonal to the target logical output and counts as unit infidelity for that attempt. For the four- and eight-photon codes, $`p_{\geq2}(N,h)=\binom N2h^2+O(h^3)`$ and $`p_1(N,h)=Nh+O(h^2)`$. The four-photon formula gives $`\epsilon_4^{\mathrm{bin}}(h,\delta,\delta)=\delta^2/12+O(h\delta^2+\delta^4)`$. The eight-photon recovery gives $`O(\delta^4)`$ uniformly for bounded $`h`$. Therefore

```math
E_8-E_4=22h^2-\frac{h\delta^2}{3}+O(h^3+h^2\delta^2+h\delta^4).
```

When $`h,|\delta|\to0`$ jointly with $`h/\delta^2`$ tending to a positive finite value, the leading comparison switches at $`h/\delta^2=1/66`$. The eight-photon strategy is better below that value and the four-photon strategy is better above it. At fixed positive $`\kappa`$ and fixed nonzero $`\chi`$, taking $`T\to0`$ instead makes $`h/\delta^2\to\infty`$. The multiple-loss erasures then dominate this comparison. The crossover concerns the two specified encodings and erase-on-two strategies.

For example, evaluating the finite-time expressions at $`|\delta|=0.2`$ gives the following all-attempt infidelities.

| $`h`$ | Four photons | Eight photons |
| ---: | ---: | ---: |
| 0.0003 | $`4.52744\times 10^{-6}`$ | $`2.58185\times 10^{-6}`$ |
| 0.0012 | $`2.45170\times 10^{-5}`$ | $`4.03396\times 10^{-5}`$ |

## A twelve-photon code accepting two losses

A two-loss example follows from the same moment-matching construction. Set $`N=12`$ and use first-mode occupations $`n_1=3j`$ with $`j=0,1,2,3,4`$. The codeword for each logical basis state uses one parity of $`j`$ and squared amplitudes $`\binom4j/8`$. Their occupation moments through degree three agree.

Consider an ordered trajectory with $`\ell`$ losses, at times $`t_1,\ldots,t_\ell`$ in modes $`i_1,\ldots,i_\ell`$. If $`d`$ losses occur in mode one, the interaction-picture trajectory operator after undoing the final Kerr unitary is proportional to

```math
a_1^{d}a_2^{\ell-d}\exp\biggl[-i\sum_{j=1}^{\ell}\chi_{i_j} n_{i_j}t_j\biggr].
```

To see this, evaluate the operator on an initial occupation pair. At the $`j`$th loss, if there have been $`r_j`$ earlier losses in mode $`i_j`$, the energy difference is $`\chi_{i_j}(n_{i_j}-r_j-1)`$. The term containing $`r_j+1`$ gives an occupation-independent phase. The nonunitary attenuation also contributes an occupation-independent factor, $`\exp[-\kappa((N-\ell)T+\sum_j t_j)/2]`$. The remaining ladder factors give the powers of $`a_1`$ and $`a_2`$ shown above.

For a fixed $`\ell`$, expanding through order $`r`$ in the Kerr phases produces the ladder operators followed by polynomials in $`n_1`$ of degree at most $`r`$, since $`n_2=N-n_1`$. Two different loss splits give an off-diagonal Knill–Laflamme operator shifting $`n_1`$ by their nonzero difference. For $`\ell\leq2`$ it has zero compression to the code because the code uses spacing three. Within a split the products are diagonal polynomials of degree at most $`\ell+2r`$, from the falling factorials of the two occupations and the two Taylor factors. Moment matching makes their compressions scalar whenever $`\ell+2r\leq3`$.

The twelve-photon code therefore admits one recovery in the one-loss sector correcting the Taylor terms through first order and another in the two-loss sector correcting the zeroth-order terms. The measured total count selects the recovery. For $`\delta_* = T\max_i|\chi_i|`$, the conditional infidelities are $`O(\delta_*^4)`$ and $`O(\delta_*^2)`$ respectively. The bound follows by applying each exact recovery to the corresponding Taylor expansion. The error amplitude has uniform order $`\delta_*^{r+1}`$, and the projection onto the component orthogonal to a maximally entangled logical pair detects that amplitude only through its squared norm. Division by the loss-count probability introduces no divergent factor. In scaled times $`u_j=t_j/T`$, the normalized scalar density on the ordered simplex is $`\prod_{j=1}^{\ell}w_h(u_j)/\binom{N}{\ell}`$ for each ordered mode sequence, times its squared ladder amplitude. Summing the squared ladder amplitudes over sequences gives $`(N)_\ell`$. The integral of the product over ordered times is $`1/\ell!`$, which gives total probability one.

With three or more losses flagged as erasures, this construction gives all-attempt infidelity

```math
p_{\geq3}(12,h)+O\bigl(p_1(12,h)\delta_*^4+p_2(12,h)\delta_*^2\bigr).
```

At fixed rates the erasure probability is $`\binom{12}{3}(\kappa T)^3+O(T^4)`$, and the accepted branches contribute at most $`O(T^4)`$ of unflagged entanglement infidelity per attempt. The twelve-photon value is a sufficient upper bound on the photon requirement for these two protected loss sectors.
