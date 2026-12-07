# The best recovery with an empty detector record

Discard the photon after the registered first emission and give the decoder the surviving array. Among all maximum-dimensional two-hole encodings that correct every identified first emission, the best possible entanglement fidelity at $`n=2^m\ge4`$ sites is

```math
F_0(n)=\left(\frac{\sqrt3+(n-2)\sqrt{(n-4)/(n-2)}}{n-1}\right)^2.
```

The affine matching code attains this bound with a coherent recovery of the logical register. At eight sites it stores a seven-dimensional state with entanglement fidelity $`0.897358\ldots`$ after one emission and zero transmitted site bits. The [model and maximality proof](model.md) give the comparison class.

## A coherent recovery for the affine code

In the orthogonal triple-XOR sector $`b`$ let $`v_i^b=W_i|b\oplus i\rangle`$ for $`i\ne b`$. For fixed $`b`$, these $`K=n-1`$ normalized vectors have Gram matrix $`G_b=(1-q)I+q\mathbf1\mathbf1^\dagger`$ with $`q=2/(n-2)`$. Write $`V_b`$ for the matrix with these vectors as columns. Its square-root measurement vectors $`\nu_i^b`$ are the columns of $`V_bG_b^{-1/2}`$, using the inverse on the support. The sum of their outer products is the projector onto the signal span. Also $`\langle \nu_i^b,v_j^b\rangle=(\sqrt{G_b})_{ij}`$. All diagonal entries are equal to

```math
\alpha=\frac{\mathrm{Tr}\sqrt{G_b}}K
=\frac{\sqrt3+(n-2)\sqrt{1-q}}{n-1}.
```

Conditionally on an inferred site $`h`$, use the recovery Kraus operator

```math
D_h=\sum_{b\ne h}|b\oplus h\rangle\langle \nu_h^b|.
```

For a fixed $`h`$, the output logical labels in this sum are distinct. Consequently $`\sum_hD_h^\dagger D_h`$ is the projector onto the full signal span. The channel may be completed arbitrarily on its orthogonal complement. The [affine receiver](affine-receiver.md) gives the occupation-space construction. Since $`D_iW_i=\alpha I`$, the total recovered channel contains an identity branch of weight $`\alpha^2`$. Each erroneous guess $`h\ne i`$ sends a surviving basis label $`d`$ to $`d\oplus i\oplus h`$ or zero, so its contribution to the Bell overlap is zero. The complete channel therefore has $`F_e=\alpha^2`$. Crucially, the sum over $`b`$ is coherent. Physically measuring $`b`$ would reveal part of a superposition. The square-root measurement is familiar from symmetric signal discrimination. [Eldar and Forney (2001)](https://arxiv.org/abs/quant-ph/0005132)

These same Kraus operators protect arbitrary reference-entangled inputs with worst-case fidelity at least $`\alpha^2`$. The maximally entangled input realizes equality. The normalized diamond distance (one half of the diamond norm of the difference from the identity channel) is exactly $`1-\alpha^2`$. Indeed the corrected channel is $`\alpha^2`$ times the identity plus $`1-\alpha^2`$ times a channel, and the latter has Choi state orthogonal to the identity Choi state.

## A converse over all maximum-dimensional codes

The following bound permits any joint quantum operation on a single surviving array and an arbitrary admissible complex encoding. Write $`G=[W_i^\dagger W_j]_{ij}`$ for its Gram matrix and take an unmeasured photon $`E`$ in a coherent purification of the experiment. In consistent site and logical bases the reference–photon state is $`\rho_{ER}=G^T/(nK)`$. This follows by tracing the surviving array from the pure state $`(nK)^{-1/2}\sum_{i,d}|i\rangle_E|d\rangle_R W_i|d\rangle_B`$. The global transpose preserves the spectrum. Furthermore $`\mathrm{Tr}_R G^T=K I_E`$ by orthogonality of the branch Choi vectors.

Let $`\mathcal F(A,B)=\|\sqrt A\sqrt B\|_1`$ denote root fidelity. Uhlmann's theorem, applied to a recovery isometry and an auxiliary state, gives the fixed-input recovery identity

```math
\sqrt{F_{e,\mathrm{opt}}}
=\max_{\sigma_E}\mathcal F\big(\rho_{ER},\,\sigma_E\otimes I_R/K\big).
```

On the recovered side a purification of a perfect logical Bell pair factors as that Bell pair times a purification of $`\sigma_E`$. Optimizing the overlap over recovery isometries gives the displayed expression. The operational formulations of conditional entropy give the same identity. [König, Renner and Schaffner (2009)](https://arxiv.org/abs/0807.1338)

For positive definite $`Y`$, the variational bound on root fidelity is $`2\mathcal F(A,B)\le\mathrm{Tr}(AY^{-1})+\mathrm{Tr}(BY)`$. It follows by applying Hilbert–Schmidt Cauchy–Schwarz to the unitary variational formula for the trace norm, then using the arithmetic–geometric mean inequality. Take $`a=(n-4)/(n-2)>0`$ and choose $`c,d>0`$ so that $`c+dx=\sqrt x`$ at both $`x=a`$ and $`x=3`$. Explicitly,

```math
d=\frac1{\sqrt a+\sqrt3},\qquad
c=\frac{\sqrt{3a}}{\sqrt a+\sqrt3},\qquad Y=cI+dG^T.
```

For $`B=\sigma_E\otimes I_R/K`$ the second trace is $`c+d`$ for every $`\sigma_E`$. The first is $`\mathbb E h(X)`$ with $`X`$ a uniformly sampled eigenvalue of $`G`$ and $`h(x)=x/(c+dx)`$. The spectrum has the common first two moments and support $`[0,3]`$ derived in the [bandwidth proof](optimal-rate.md). Now $`h'''(x)=6cd^2/(c+dx)^4>0`$. Hermite interpolation at the double node $`a`$ and the single node $`3`$ bounds $`h`$ from above throughout this interval, since $`(x-a)^2(x-3)\le0`$. The expectation of this quadratic is fixed by the common moments and equals $`\mathbb E h(X)`$ for the affine spectrum. On the affine spectrum both $`h(x)`$ and $`c+dx`$ equal $`\sqrt x`$. It follows that $`\sqrt{F_{e,\mathrm{opt}}}\le\alpha`$ for every admissible maximal code. This establishes global optimality of the explicit recovery above.

At $`n=4`$ the moment identity forces support on $`\{0,3\}`$, with mass $`1/3`$ at three. Use $`Y=(G^T+\delta I)/\sqrt3`$ and send $`\delta\downarrow0`$. Each trace tends to $`1/\sqrt3`$, so the best four-site qutrit fidelity is $`1/3`$.

## Many arrays and the order of limits

For a normalized state $`\rho_{RB}`$ with logical dimension $`K`$ the dual recovery semidefinite program is

```math
F_{e,\mathrm{opt}}=\frac1K\min_{Z_B}
\left\{\mathrm{Tr}Z_B:\ I_R\otimes Z_B\ge\rho_{RB}\right\}.
```

A tensor product of optimal dual certificates remains feasible for the product state. Product decoders attain the product of the individual optimal fidelities, so even a joint decoder gives exactly $`F_0(n)^k`$ for $`k`$ independent copies of the affine encoding. The same bound applies to product encodings using other admissible maximum-dimensional codes. [König, Renner and Schaffner (2009)](https://arxiv.org/abs/0807.1338)

At fixed $`n`$ this tends to zero for large batches. For large $`n`$ one has $`1-F_0(n)=(4-2\sqrt3)/n+O(n^{-2})`$. Along sequences with $`k/n\to\lambda<\infty`$, the zero-message fidelity tends to $`\exp[-(4-2\sqrt3)\lambda]`$. The [positive-rate threshold](optimal-rate.md) instead holds $`n`$ fixed while the entire growing register is required to recover with fidelity tending to one.
