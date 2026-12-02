# Exact photon thresholds for unknown jump times

Consider two undriven oscillator modes with independent, equal Markovian single-photon loss rates and known, nonzero self-Kerr coefficients. The encoder stores one qubit in the sector of exactly $`N`$ photons and retains no system that bypasses the storage interval. After a duration $`T`$, a total-number measurement certifies that exactly one photon was lost. The decoder can use the surviving two-mode state and the classical record. We compare a record containing only the loss count with one that also identifies the lost rail. Neither record gives the jump time. The encoder and decoder may be arbitrary trace-preserving quantum operations chosen separately for each $`T`$.

For every integer $`r\geq 0`$, the minimum $`N`$ permitting conditional entanglement infidelity $`O(T^{2r+2})`$ as $`T\to 0`$ is $`4(r+1)`$ with only the loss count and $`2(r+1)`$ with the rail label. More precisely, if $`\varepsilon_N(T)`$ is the optimum infidelity in the exactly-one-loss branch, at fixed positive integer $`N`$ and fixed nonzero Kerr coefficients,

```math
\varepsilon_N(T)=
\begin{cases}
\Theta(T^{2\lfloor N/4\rfloor}) & \text{loss count only},\\
\Theta(T^{2\lfloor N/2\rfloor}) & \text{lost rail also identified}.
\end{cases}
```

The constants can depend on the fixed photon number and mode parameters. When the exponent is zero, no sequence of allowed protocols makes the conditional error vanish. The branch probability is counted separately below. Both claims use entanglement fidelity for transmission of a qubit initially maximally entangled with a reference.

## The conditional Kraus operators

Write $`\mathcal H_m`$ for the two-mode sector of total occupation $`m`$,
with basis $`|x,m-x\rangle`$ for $`0\leq x\leq m`$. In the
[normalized one-loss channel](model.md#the-one-loss-instrument), absorb
the final Kerr unwind into the decoder and drop each jump operator's
scalar phase. For $`s=\tau/T\in[0,1]`$, the operator amplitudes and time density are

```math
A_i(Ts)=\frac{1}{\sqrt N} a_i e^{-i\chi_i Ts n_i},
\qquad
w_T(s)=\frac{\kappa T e^{-\kappa Ts}}{1-e^{-\kappa T}}.
```

Each rail's Kraus contribution is integrated against $`w_T(s)\,ds`$.
The supplied rail label places those two contributions in separate
classical output blocks. The trace over both rails is normalized in
both cases since the probability of one loss is independent of the
input.

## From physical fidelity to polynomial error correction

Define $`E_{i,k}=a_i n_i^k:\mathcal H_N\rightarrow\mathcal H_{N-1}`$ for $`0\le k\le r`$. First consider exact correction of these polynomial errors. For an isometric encoder with image projector $`P`$, the Knill–Laflamme conditions require

```math
P E_{i,k}^\dagger E_{j,l}P = c_{i,k;j,l}P.
```

With an external rail label, impose the conditions only for $`i=j`$, since the remaining pairs have orthogonal classical output records. These conditions suffice: diagonalize the positive matrix $`c`$ on the relevant error set. Every nonzero eigenvalue supplies an isometric image of the logical qubit, up to a scalar. Its image is orthogonal to every other image. One decoder reverses each isometry and discards the image label, with arbitrary trace-preserving completion on the orthogonal complement. For the labelled model, do this separately in each rail block.

To obtain the physical upper bound, apply this decoder after the interval. For each $`i`$, the Taylor polynomial of $`A_i(Ts)`$ through order $`r`$ lies in the correctable error span. The remainder is $`O(T^{r+1})`$ in operator norm, uniformly for $`s\in[0,1]`$ at fixed $`N`$. Under the decoder's Stinespring isometry, each corrected error gives the identity logical map tensored with an environment vector. On a maximally entangled input, only the remainder contributes amplitude orthogonal to the original maximally entangled state. Its total squared norm gives the $`O(T^{2r+2})`$ conditional infidelity.

For the converse allow a different encoder and decoder at every $`T`$. Let $`V_T:\mathbb C^2\to\mathcal H_N\otimes\mathcal K`$ and $`D_{i,T}:\mathcal H_{N-1}\to\mathbb C^2\otimes\mathcal F`$ be encoder and decoder Stinespring isometries. The encoder's environment $`\mathcal K`$ is traced out, so the decoder acts only on the surviving modes. Set $`D_{1,T}=D_{2,T}`$ when the rail is hidden. Kraus rank bounds allow fixed finite dimensions for $`\mathcal K`$ and $`\mathcal F`$ at fixed $`N`$. Let $`\Pi`$ be the Hilbert–Schmidt orthogonal projection on maps of the form $`I_2\otimes |f\rangle`$ into the logical output and joint environment. Define the composite amplitude by

```math
M_i(T,s)=\bigl[(D_{i,T} A_i(Ts))\otimes I_{\mathcal K}\bigr]V_T.
```

For this encoder and decoder the conditional entanglement infidelity $`\varepsilon(T)`$ is exactly

```math
\varepsilon(T)=\frac12\sum_{i=1}^2\int_0^1
 w_T(s)\,\|(I-\Pi)M_i(T,s)\|_{\mathrm{HS}}^2\,ds.
```

Indeed, vectorization on a normalized maximally entangled input multiplies squared Hilbert–Schmidt norms by $`1/2`$, and projection of the logical output and reference onto that input projects the map onto the scalar-logical subspace. The normalized effective channel is trace-preserving, so the complementary squared norm equals the infidelity.

For small $`T`$, $`w_T`$ converges uniformly to one and is bounded below by a positive constant. Expand $`(I-\Pi)M_i(T,s)`$ through $`r`$ in powers of $`s`$, using $`A_i`$ above. The isometries have norm one, so the Hilbert–Schmidt remainder is $`O(T^{r+1})`$ uniformly in their choice. The Gram matrix of $`1,s,\ldots,s^r`$ in $`L^2([0,1])`$ is positive definite. Its least eigenvalue bounds the squared norm of any polynomial with vector coefficients below by a positive constant times the sum of squared coefficient norms. Consequently for every $`k\le r`$,

```math
T^k\big\|(I-\Pi)\bigl[(D_{i,T}E_{i,k})\otimes I_{\mathcal K}\bigr] V_T\big\|_{\mathrm{HS}}
\le C\bigl(\sqrt{\varepsilon(T)}+T^{r+1}\bigr).
```

Here the nonzero factors $`(-i\chi_i)^k/(\sqrt{N}\,k!)`$ have been absorbed into $`C`$. If $`\varepsilon(T)=o(T^{2r})`$ along a sequence $`T\to0`$, the projected coefficients converge to zero. By compactness, the encoder and decoder isometries have a convergent subsequence. The limits therefore map all the polynomial errors to scalar-logical amplitudes.

This conclusion produces a genuine isometric code even if the limiting encoder is mixed. Resolve the limiting encoder into Kraus maps $`V_b:\mathbb C^2\to\mathcal H_N`$ by using a basis of $`\mathcal K`$. For each $`b`$, the corresponding maps $`D_i E_{i,k} V_b`$ have scalar-logical form separately. The isometry of each decoder implies $`V_b^\dagger E_{i,k}^\dagger E_{j,l}V_b`$ is scalar for all pairs using the same decoder. In particular, summing the two $`k=l=0`$ same-rail products and using $`\sum_i E_{i,0}^\dagger E_{i,0}=NI`$ gives $`V_b^\dagger V_b=\lambda_b I_2`$. At least one $`\lambda_b`$ is positive because the encoding is trace-preserving. Normalizing that $`V_b`$ gives an isometric exact polynomial-error code, with cross-rail conditions in the hidden record model and within-rail conditions in the labelled model.

Absence of an exact code at order $`r`$ thus forces an $`\Omega(T^{2r})`$ optimized conditional error. If this lower bound failed, a sequence of protocols with error $`o(T^{2r})`$ would yield the excluded exact code by the preceding argument. The use of a positive moment matrix rules out trading a small residual at one power of $`T`$ against another through a duration-dependent encoder or recovery.

## Loss count only

### Lower bound

Suppose a rank-two code obeys the polynomial conditions through order $`r`$. The on-rail-1 products include $`n_1^{k+l+1}`$ for all $`0\le k,l\le r`$. Including the identity, every polynomial in $`n_1`$ of degree at most $`2r+1`$ therefore compresses to a scalar on the code.

We show that the matrix $`c`$ has rank $`2(r+1)`$. If it were singular, some nonzero coefficients would give a linear combination of the errors annihilating the whole code, as follows by taking the corresponding quadratic form of $`c`$. Write this operator as $`B=a_1 p(n_1)+a_2 q(n_2)`$, with $`p,q`$ polynomials of degree at most $`r`$, at least one nonzero. In output occupation $`x`$ of rail 1, its equation on an input vector $`u`$ is

```math
(Bu)_x=\sqrt{x+1}\,p(x+1)u_{x+1}
       +\sqrt{N-x}\,q(N-x)u_x,
\qquad 0\le x\lt N.
```

If $`p`$ is nonzero, at least $`N-r`$ rows have a nonzero coefficient at $`x+1`$. These rows are linearly independent because their last nonzero columns are distinct. If $`p=0`$, the nonzero $`q`$ gives the same rank bound using the $`x`$ column. Thus $`m=\dim\ker B\le r+1`$.

Every row with two nonzero coefficients links adjacent input positions and determines their ratio. A row with a single nonzero coefficient sets that position to zero. Along an interval of linked positions, one forced zero kills the entire interval. Otherwise the interval has a one-dimensional solution space and every entry on its support is nonzero. The remaining $`m`$ intervals give an orthonormal basis $`v_1,\ldots,v_m`$ of $`\ker B`$, ordered by occupation and with disjoint supports.

For $`0\le k\lt m`$, the compression of $`n_1^k`$ to this kernel is diagonal in that basis, with entries $`\langle v_j,n_1^k v_j\rangle`$. The matrix of these entries for the indicated powers is invertible. Its determinant equals

```math
\det\bigl[\mathbb E(X_j^k)\bigr]_{k=0,\ldots,m-1;\ j=1,\ldots,m}
=\mathbb E\!\left[\prod_{i\lt j}(X_j-X_i)\right]\gt 0,
```

where the $`X_j`$ are independent occupations drawn from the corresponding $`|v_j|^2`$ distributions. This uses multilinearity and the Vandermonde formula. The ordered supports give $`X_i\lt X_j`$ for $`i\lt j`$ in every draw. The projection on any one interval vector is therefore the compression to $`\ker B`$ of a polynomial of degree at most $`m-1\le r`$. Its compression to the code lying in $`\ker B`$ must be scalar by the moment conditions. Its rank is at most one, so the scalar on a rank-two subspace must be zero. This is impossible for every interval vector because their projectors sum to the kernel identity. This argument excludes a singular error Gram matrix without assuming a nondegenerate code.

The full-rank error Gram matrix provides $`2(r+1)`$ orthogonal two-dimensional error images after diagonalization. They must all fit in $`\mathcal H_{N-1}`$, whose dimension is $`N`$. Hence $`N\ge 4(r+1)`$.

### Attaining code

Put $`M=2r+2`$. For $`N\ge 2M`$ encode the two logical basis states as

```math
|b_L\rangle=
\frac{1}{2^{(M-1)/2}}
\sum_{\substack{0\le j\le M\\j\equiv b\pmod 2}}
\sqrt{\binom{M}{j}}\,|2j,N-2j\rangle,
\qquad b=0,1.
```

Both parities have total binomial weight $`2^{M-1}`$, and their supports are disjoint. The $`M`$th finite difference annihilates polynomials in $`j`$ of degree less than $`M`$. Thus the two logical states have identical expectations of every polynomial in $`n_1`$ of degree at most $`2r+1`$, with zero transition matrix elements for all such polynomials. Same-rail error products have this form because $`n_2=N-n_1`$ on the code sector. A cross-rail product changes $`n_1`$ by one and therefore compresses to zero on the even-occupation support. The polynomial conditions follow. Equivalently, surviving $`n_1`$ parity identifies the rail inside the decoder, without any detector record of it.

## Lost rail also identified

For a labelled rail one needs only same-rail error products. The diagonal moment condition already derived from rail 1 is necessary, and it also implies all same-rail conditions on rail 2. If $`N\le 2r+1`$, every occupation projector on $`\mathcal H_N`$ is a polynomial in $`n_1`$ of degree at most $`N`$ by interpolation. Each such rank-one projector would compress to zero on the code since its compression must be scalar. Their sum compresses to the code identity, a contradiction. Thus $`N\ge 2r+2`$.

At $`N\ge M=2r+2`$ use the same two normalized parity sums, now on $`|j,N-j\rangle`$ rather than spaced occupations. The finite-difference argument still verifies all diagonal moment conditions. The rail label permits independent decoders on the two conditional outputs. For each branch the decoder retains the coherence between occupations in a corrected logical state.

Combining these constructions with the compactness bound proves the exponents above. For hidden rail and $`m=\lfloor N/4\rfloor\ge1`$, the order-$`m-1`$ code achieves $`O(T^{2m})`$ whereas the impossibility at order $`m`$ forces $`\Omega(T^{2m})`$. The same argument with $`m=\lfloor N/2\rfloor`$ covers the labelled model. When $`m=0`$ the impossibility at order zero gives a positive limiting lower bound, and any fixed protocol gives the trivial bounded upper estimate.

## Relation to the code literature

The finite-difference argument uses the binomial moment identities of [Michael et al., Phys. Rev. X **6**, 031006 (2016)](https://doi.org/10.1103/PhysRevX.6.031006). The hidden-rail $`r=0`$ attaining code is the four-photon two-mode loss code of [Chuang, Leung and Yamamoto, Phys. Rev. A **56**, 1114 (1997)](https://doi.org/10.1103/PhysRevA.56.1114). Here the range of timing derivatives grows with $`r`$ while the accepted event remains a single loss. The dimension argument and rail comparison address the minimum photon number within this physical model.
