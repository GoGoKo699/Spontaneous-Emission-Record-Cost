# Exact correction requires every site's worth of information

Take the affine matching code on $`n=2^m\ge4`$ sites and use one copy in each of $`k`$ arrays. Every exact recovery protocol needs at least $`n^k`$ possible messages from the photon helper to the decoder. The bound covers arbitrary collective photon measurements, private randomization and a separate, arbitrary joint recovery for each message. Measuring each photon in the site basis and sending all $`k`$ labels attains equality. The [physical model](model.md) supplies the emission trigger and excludes preshared entanglement.

## Site translations on the logical space

Write $`\Gamma=\mathbb F_2^m`$ for the site set and $`T_t|i\rangle=|i\oplus t\rangle`$ for regular translations on its full site-label space. The logical space is the span of the labels $`d\ne0`$. Let $`J`$ embed it in the full label space and write $`S_t=J^\dagger T_t J`$. For a nonzero $`t`$, this operator translates each logical basis label except $`d=t`$, which is sent to zero. With $`q=2/(n-2)`$, the branch isometries satisfy

```math
W_i^\dagger W_j =
\begin{cases}
I & i=j,\\
q S_{i\oplus j} & i\ne j .
\end{cases}
```

The shared third sites in the overlap formula of the [model](model.md) pair logical labels $`i\oplus t'`$ and $`j\oplus t'`$. This gives the stated formula. The operators $`S_t`$, including $`S_0=I`$, have disjoint matrix supports and each is nonzero because $`n\ge4`$. They are linearly independent.

## What an exact message may combine

An arbitrary environmental measurement and a classical outcome $`m`$ specify a completely positive subchannel. Its Kraus operators lie in the span of the unconditioned channel's Kraus operators. This follows directly by expanding the positive photon effect for $`m`$ in its site basis and factoring it as a sum of rank-one positive matrices. For $`k`$ photons the coefficient vectors lie in $`\mathbb C[\Gamma^k]`$, and may be entangled across the labels. For coefficient vector $`u`$ define

```math
A(u)=\sum_{\mathbf i\in\Gamma^k}u_{\mathbf i}\,
 W_{i_1}\otimes\cdots\otimes W_{i_k}.
```

The common first-jump normalization can be absorbed in the coefficients. Let $`U_m`$ be the span of the Kraus coefficient vectors for message $`m`$. Exact correction on the full logical register requires $`A(u)^\dagger A(v)`$ to be scalar for all $`u,v\in U_m`$. Indeed the recovered message branches are positive and sum to an identity channel with rank-one Choi state. Thus each recovered branch must itself be a scalar multiple of the identity channel, and the Knill–Laflamme condition applies to it. [Knill and Laflamme (1997)](https://doi.org/10.1103/PhysRevA.55.900) and [Gregoratti and Werner (2003)](https://arxiv.org/abs/quant-ph/0209025)

Let $`|\mathbf t|_0`$ be the number of nonzero coordinates, let $`T_{\mathbf t}`$ translate label tuples, and set $`S_{\mathbf t}=\bigotimes_\ell S_{t_\ell}`$. Grouping the cross products by their coordinatewise difference gives

```math
A(u)^\dagger A(v)=
\sum_{\mathbf t\in\Gamma^k}q^{|\mathbf t|_0}
 \langle u,T_{\mathbf t}v\rangle S_{\mathbf t}.
```

The product operators are linearly independent and $`q>0`$. A scalar cross product therefore forces $`\langle u,T_{\mathbf t}v\rangle=0`$ for all nonzero translations. Equivalently, if $`P_m`$ projects onto $`U_m`$, the compression $`P_mT_{\mathbf t}P_m`$ vanishes for every $`\mathbf t\ne0`$.

For any normalized Fourier character $`|\chi\rangle`$ of the finite site group $`\Gamma^k`$, its rank-one projector has the translation expansion $`n^{-k}\sum_{\mathbf t}\chi(\mathbf t)T_{\mathbf t}`$. Compress it to the coefficient subspace. Only the identity term survives, so

```math
P_m|\chi\rangle\langle\chi|P_m=\frac{P_m}{n^k}.
```

The left side has rank at most one. Consequently each nonempty exact message can contribute at most one independent Kraus operator. The unconditioned probed channel has Choi rank $`n^k`$ because its site-sequence branch vectors are orthogonal. It takes at least $`n^k`$ messages to sum to that rank.

The result also holds as an entropy bound for variable-length feedback. A subnormalized Choi state for any exact outcome has rank at most one and is dominated by the total state, a projector divided by $`n^k`$. Its probability is at most $`n^{-k}`$. Hence the message entropy, and the mean length of a binary prefix code, are at least $`k\log_2 n`$.

At four sites each array carries a qutrit, and exact recovery still requires $`4^k`$ messages. Allowing the whole-register infidelity to tend to zero changes the threshold to $`\log_2 3`$ bits per first emission. The [rate proof](optimal-rate.md) specifies the order of limits.

## Matched one-hole comparison

Use eight equal-rate emitters per array and seven logical levels per array. Hold each array after its first emission and count both emissions in every trial. The joint receiver must recover the entire 49-dimensional logical register and its correlations with an untouched reference. The photon helper may measure the two photons jointly, sends only a classical message, and shares no initial entanglement with the atomic receiver. The atomic recovery may act jointly on both arrays. The exact feedback alphabet has size 64, equivalent to six fixed-length bits for the batch.

| Code | First-emission rate per array | Measurement that attains the bound | Minimum messages for two arrays |
| --- | --- | --- | ---: |
| Two-hole affine matching | $`6\gamma`$ | Resolve each emitting site and send both site addresses | 64 |
| One-hole uniform hyperplane | $`7\gamma`$ | Apply the eight-port Householder mixer to each photon and send both port addresses | 64 |

The rates set the wait for the stopping signal. The normalized jump on the fixed excitation sector is independent of that wait. For the affine matching code, the translation and Fourier-character argument above gives the lower bound. For the uniform hyperplane, the 64 product Householder outcomes have nonscalar cross-Grams for every distinct pair. To cover coherent effects as well, the one-hole proof pulls a traceless logical test back to the two-photon coefficient space. The resulting Hermitian form has one positive and 63 negative eigenvalues. Exactness makes each message's effect support totally isotropic for this form, so the support has dimension at most one. Completeness on the 64-dimensional path-pair space then requires 64 effects. [One-hole proof](https://github.com/GoGoKo699/Fluorescence-Interference-Codes/blob/main/science/exact-feedback.md) · [Learning supplement](../learning/NIELSEN_CHUANG_EXACT_FEEDBACK.md)

The affine code's three-bit XOR report attains an entanglement fidelity of approximately 0.98685 for this batch. The exact theorem sets the alphabet when that fidelity must equal one. [Finite-batch calculation](finite-batches.md)
