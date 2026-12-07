# The least feedback that preserves a full register

Fix $`n=2^m\ge4`$ and a separate copy of a maximum-dimensional, identified-emission-correcting encoding in each array. Entanglement fidelity is the overlap of the recovered register and its reference with their original maximally entangled state. For the affine matching code in the [model](model.md), the threshold for this fidelity to approach one as $`k\to\infty`$ is

```math
C_n=\frac{3\log_2 3+(n-4)\log_2\big((n-4)/(n-2)\big)}{n-1}
\quad\text{bits per first emission}.
```

Use $`0\log 0=0`$. Rates strictly above the threshold suffice using ordinary site detection. At any fixed rate strictly below it, whole-register fidelity tends exponentially to zero even for an arbitrary collective measurement of the photons. Among all maximum-dimensional codes in the same identified-loss comparison class, the affine construction minimizes this threshold. The value at the boundary is an infimum of achievable rates.

## The communication cost of a fixed code

Write $`K=n-1`$ and let $`|\Phi_K\rangle`$ be maximally entangled on the reference $`R`$ and the logical input. The branch vectors $`|\phi_i\rangle=(I_R\otimes W_i)|\Phi_K\rangle`$ are orthonormal because their inner products are $`\mathrm{Tr}(W_i^\dagger W_j)/K`$. With the photon traced out, the state on reference and survivors is a normalized rank-$`n`$ projector. Its survivor marginal is

```math
\rho_{RB}=\frac1n\sum_i|\phi_i\rangle\langle\phi_i|,\qquad
\rho_B=\frac1{nK}\sum_i W_iW_i^\dagger.
```

If the helper performs site detection, the uniformly random label $`I`$ leaves $`B`$ conditionally maximally mixed on a subspace of dimension $`K`$. Hence

```math
H(I|B)=\log_2 n+\log_2 K-S(\rho_B).
```

Devetak–Winter compression with quantum side information supplies, above this rate, a classical encoder of the site sequence and a collective decoding measurement on the survivors with average sequence error tending to zero. Implement the measurement gently, retaining a guessed label register. If its mean error is $`\epsilon`$, the gentle measurement bound on a purification gives average trace-norm disturbance $`O(\sqrt{\epsilon})`$ for the successful branches, while the failure branches contribute $`O(\epsilon)`$. Conditional inverse isometries therefore recover the whole maximally entangled input with fidelity tending to one. This coding theorem uses joint decoding and permits growing delay. [Devetak and Winter (2003)](https://doi.org/10.1103/PhysRevA.68.042301)

### Strong converse for an arbitrary optical measurement

Let $`\sigma_m`$ be the subnormalized state on reference and survivors for a message $`m`$, after any measurement of all $`k`$ photons. Their sum is $`\rho_{RB}^{\otimes k}`$, hence $`0\le \sigma_m\le I/n^k`$. Pull the final Bell projector back through the decoder for message $`m`$ to obtain an effect $`Q_m`$. For any survivor projector $`P`$, trace preservation gives

```math
\mathrm{Tr}\big[(I_R\otimes P)Q_m\big]
=\frac{\mathrm{rank} P}{K^k}.
```

Indeed, the partial trace of the Bell projector over the reference is $`I/K^k`$, and the decoder adjoint is unital. Split $`Q_m^{1/2}\sigma_m^{1/2}`$ by inserting the two complementary survivor projectors. Apply the triangle inequality for the Hilbert–Schmidt norm on the direct sum over messages. On $`P`$ use the bound on $`\sigma_m`$. On its complement use $`Q_m\le I`$. This gives

```math
\sqrt{F_e}\le
\sqrt{\frac{M\,\mathrm{rank}P}{(nK)^k}}+
\sqrt{\mathrm{Tr}[(I-P)\rho_B^{\otimes k}]}.
```

The spectral typical projector has rank at most $`2^{k(S(\rho_B)+\delta)}`$ and omitted probability exponentially small at every fixed $`\delta>0`$. For a rate strictly below $`\log_2(nK)-S(\rho_B)`$ choose $`\delta`$ smaller than the gap. Both terms decay exponentially. This converse also covers stochastic encoders and message-dependent joint quantum decoders. The entropy expression equals the quantum mutual information between the reference and the coherent photon in the purified experiment, the classical communication quantity appearing in quantum state merging. [Horodecki, Oppenheim and Winter (2007)](https://arxiv.org/abs/quant-ph/0512247)

## Why the affine matching code minimizes this cost

Put the isometries side by side as columns of $`W`$ and form the $`nK`$-dimensional Gram matrix $`G=W^\dagger W=[W_i^\dagger W_j]_{ij}`$. Its positive eigenvalues are those of $`nK\rho_B`$. Include its zero eigenvalues and let $`X`$ be a uniformly sampled eigenvalue. The identity blocks and rank-$`n-2`$ off-diagonal partial isometries in the [model](model.md) give

```math
\mathbb E X=1,\qquad
\mathbb E[(X-1)^2]=
\frac{n(n-1)(n-2)q^2}{nK}=\frac4{n-2},
\qquad q=\frac2{n-2}.
```

Each projector $`W_iW_i^\dagger`$ is bounded by the occupation projector onto triples containing $`i`$. Summing these latter projectors counts every triple three times, so $`0\le X\le3`$. Thus the cost for any maximum-dimensional code is $`\mathbb E[X\log_2 X]`$ under these moment constraints.

For the affine code group its branch columns by $`b=i\oplus d`$. Within a sector there is one column for each $`i\ne b`$. Two distinct columns at $`i,j`$ share exactly the triple $`\{i,j,b\oplus i\oplus j\}`$ and their overlap is $`q`$. Columns in different sectors are orthogonal. Each of the $`n`$ Gram blocks equals $`(1-q)I+q\mathbf1\mathbf1^\dagger`$, with one eigenvalue $`3`$ and $`n-2`$ eigenvalues $`a=1-q`$.

For $`n>4`$, set $`f(x)=x\log_2 x`$ and choose the unique quadratic $`p`$ matching $`f(a), f'(a), f(3)`$. For $`0\lt x<3`$ the Hermite interpolation error has the sign of $`f'''(\xi)(x-a)^2(x-3)`$. Since $`f'''(\xi)<0`$, we have $`p(x)\le f(x)`$ throughout the interval, including zero by continuity. The first two moments fix $`\mathbb E p(X)`$. The affine spectrum is supported on the two contact points, so it attains this lower bound. Its cost is the stated $`C_n`$. When $`n=4`$, the moments yield $`\mathbb E[X(3-X)]=0`$. The spectrum is forced onto $`\{0,3\}`$ and $`C_4=\log_2 3`$.

Only after the many-array threshold is taken at each fixed $`n`$ do we expand the rate for large arrays,

```math
C_n=\frac{3\log_2 3-2\log_2 e}{n}+O(n^{-2})
=\frac{1.869497\ldots}{n}+O(n^{-2}).
```

For eight emitters the minimum is 0.345005 bits per emission at a seven-dimensional payload. Imposing [perfect recovery](exact-recovery.md) at finite batch length changes the affine code's cost to three bits per emission. The [zero-message optimum](no-feedback.md) quantifies the cost of simply discarding the photon.
