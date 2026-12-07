# How many bits does a finite batch need?

Use the [affine two-hole encoding](model.md) on each of $`k`$ independent arrays. The score $`F`$ is entanglement fidelity for the entire logical register with a maximally mixed input. Let $`M^*(k,f)`$ be the least number of classical messages that attains $`F\ge f`$ with any one-way measurement of the emitted photons. For 64 emitters and a batch of 1,000, **a 99% target needs at least 47 fixed bits and can be reached with 59**. The leading asymptotic rate alone predicts about 30.4 bits for this batch.

For $`n=2^m>4`$ put $`K=n-1`$, $`q=2/(n-2)`$, $`a=1-q`$, and $`p=3/K`$. At fixed $`0\lt f<1`$ the first two orders are exact.

```math
\log_2 M^*(k,f)=kC_n+\sqrt{kV_n}\,\Phi^{-1}(f)+O_{n,f}(\log k),
\qquad V_n=p(1-p)\left[\log_2(3/a)\right]^2 .
```

Here $`C_n=p\log_2 3+(1-p)\log_2 a`$ is the [feedback threshold](optimal-rate.md) and $`\Phi`$ is the standard normal distribution function. At four emitters the correction is only $`O_f(1)`$ bits. The finite converse allows joint coherent photon measurements. The upper bounds use ordinary site detection, a pre-agreed classical hash, and a coherent joint receiver.

## One array with a site detector

Suppose the detector learns the emitting site and can send one of $`M`$ messages. For $`r\ge1`$ write

```math
u_r(z)=\frac{\sqrt{1+(r-1)z}+(r-1)\sqrt{1-z}}r,\qquad u_0(z)=0 .
```

If one message designates a set of $`s`$ sites, its **optimal conditional fidelity** is

```math
F_s=\left[\frac{(s-1)u_{s-1}(q)+(n-s)u_s(q)}{K}\right]^2 .
```

The one-array optimum is the largest $`\sum_j s_jF_{s_j}/n`$ over partitions of $`n`$ into at most $`M`$ positive bin sizes. The verifier computes this by dynamic programming. For fixed decoders the score is linear in every site's reporting probabilities, so a deterministic assignment always attains the optimum. This finite tradeoff fixes the detector to site measurement.

| Fixed detector bits | Best bin sizes at eight emitters | Optimal fidelity |
|---:|---|---:|
| 0 | 8 | 0.897358 |
| 1 | 4, 4 | 0.940260 |
| 2 | 2, 2, 2, 2 | 0.975464 |
| 3 | eight singletons | 1 |

To prove the formula, fix a bin $`S`$. In sector $`b`$ its possible sites are $`S\setminus\{b\}`$, of size $`r_b`$. Their pure survivor vectors $`v_i^b`$ have Gram matrix $`(1-q)I+qJ`$, with $`J`$ the all-ones matrix. Its square root has constant diagonal $`u_{r_b}(q)`$. The square-root measurement optimally distinguishes these equiprobable symmetric vectors. The coherent recovery uses a Kraus operator per guessed site. In each sector it applies the corresponding square-root measurement bra and outputs $`|i\oplus b\rangle`$. Thus the correct-guess amplitude is $`u_{r_b}(q)`$, and the sectors are kept coherent. Incorrect guesses change the logical basis label and their Kraus operators have zero trace. [Symmetric state discrimination, Eldar and Forney](https://arxiv.org/abs/quant-ph/0005132)

For the converse let $`P_{i,b}`$ be the probability that any proposed channel restores the correct basis label for input vector $`v_i^b`$. Within one sector this would identify the correct site, so $`\sum_{i\in S\setminus\{b\}}P_{i,b}\le r_bu_{r_b}(q)^2`$. In the entanglement fidelity each trace sums amplitudes over $`b\ne i`$. The triangle inequality on the vector of decoder Kraus amplitudes and weighted Cauchy–Schwarz give

```math
F\le\frac{L}{sK^2}\sum_{b:\,r_b>0}\sum_{i\in S\setminus\{b\}}\frac{P_{i,b}}{u_{r_b}(q)},
\qquad L=(s-1)u_{s-1}(q)+(n-s)u_s(q).
```

The weights sum to $`L`$ for each true site. Substituting the sector discrimination bounds gives $`F\le (L/K)^2`$, as achieved above.

## A two-array protocol

Send $`i_1\oplus i_2`$, using $`\log_2 n`$ bits for the pair. Within a fixed pair of sectors, the compatible site pairs have either $`K`$ or $`K-1`$ elements. Every distinct pair of hypotheses differs in both coordinates, giving Gram off-diagonal $`q^2`$. For each true pair, the larger case occurs when the two logical basis labels agree, a fraction $`1/K`$. The same weighted proof, with $`b`$ now a sector pair and weights $`u_{r_b}(q^2)`$, gives the exact optimum for this specified message.

```math
F_{\mathrm{XOR}}=\left[\frac{u_K(q^2)+(K-1)u_{K-1}(q^2)}K\right]^2 .
```

At eight emitters this gives **0.986848** with three bits for two arrays. Sending both sites takes six bits. The optimal receiver with no message has fidelity $`0.897358^2\simeq0.805252`$.

## Joint linear records

There is also an exact decoder formula for any given linear map on the $`mk`$ binary site-label bits. Its messages are cosets $`S`$ of the kernel, each containing $`s`$ strings. Form the Gram matrix $`G_S`$ of the vectors $`W_x|d\rangle`$ indexed by $`x\in S`$ and all $`K^k`$ logical strings $`d`$. This matrix splits into the XOR sectors $`b=x\oplus d`$. In each sector its off-diagonal entries are $`q^{d_H(x,y)}`$, where the Hamming distance counts coordinates on which the two site strings differ. Conditional on this message, the best entanglement fidelity is exactly

```math
F(S)=\left[\frac{\mathrm{Tr}\sqrt{G_S}}{sK^k}\right]^2 .
```

For the proof, purify the conditional channel using an environment register indexed by $`x\in S`$. Its reference–environment marginal is $`G_S^T/(sK^k)`$ in the logical and site bases. Uhlmann's theorem expresses the best recovery fidelity as the squared maximum root fidelity of this marginal with $`I_R/K^k\otimes\sigma_E`$ over all $`\sigma_E`$. Indeed, a decoder isometry on the purifying survivors realizes the purification overlap, with enough ancillary dimensions. The identical binary character phases applied to $`d`$ and to $`x`$ have product depending only on $`b`$, leaving the Gram matrix invariant. Concavity of root fidelity therefore allows the optimizer to dephase $`\sigma_E`$ in the site basis. Translation of every $`x`$ by an element of the kernel preserves $`S`$, permutes the XOR blocks and preserves the Gram entries. Averaging these translations now makes the optimizing diagonal uniform. Substituting $`\sigma_E=I_S/s`$ gives the formula. It certifies the optimum of a proposed linear record and leaves optimization over all many-array measurements open.

## Bounds for any batch size

For $`n>4`$, let $`J\sim\mathrm{Bin}(k,p)`$ and $`J_0\sim\mathrm{Bin}(k,1/K)`$. Put $`\Lambda_j=3^j a^{k-j}`$. The survivor marginal has eigenvalues $`\Lambda_j/(nK)^k`$. The fraction of eigenvalue slots on the branch Gram space at index $`j`$ is $`\Pr(J_0=j)`$, while their total probability mass is $`\Pr(J=j)`$. These follow by tensoring the one-array Gram eigenvalues $`3,a,\ldots,a`$ in each XOR sector.

For each cutoff $`t`$ the following inequalities give an upper bound on every receiver's fidelity and a lower bound attained by some site-record hash of alphabet size $`M`$. Define $`B_t=\Pr(J\le t)`$ and $`A_t=\mathbb E[\Lambda_J\mathbf1_{J\le t}]`$. The two cutoffs may be optimized separately.

```math
\begin{aligned}
\sqrt{F_{\mathrm{all}}}&\le\sqrt{M\Pr(J_0\ge t)}+\sqrt{\Pr(J\lt t)},\\
F_{\mathrm{hash}}&\ge B_t\left[1-\frac{A_t/B_t^2-1}{2M}\right]_+^2 .
\end{aligned}
```

| Emitters | Independent arrays | Target fidelity | Necessary fixed bits | Sufficient fixed bits |
|---:|---:|---:|---:|---:|
| 8 | 32 | 0.99 | 17 | 28 |
| 64 | 100 | 0.99 | 4 | 15 |
| 64 | 1,000 | 0.99 | 47 | 59 |
| 64 | 10,000 | 0.99 | 374 | 388 |

The [finite-batch verifier](../verification/check_finite_batches.py) selects cutoffs numerically, then proves each displayed integer endpoint with rational arithmetic. The interval between the bounds is unresolved. The hash construction is an existence result with a coherent measurement. Its computational complexity is open.

**Converse.** The joint state of reference and survivors is $`\Pi/n^k`$ for a projection onto the orthogonal Choi branch vectors. The subnormalized state $`\rho_m`$ for any message is bounded above by $`I/n^k`$. Pull the final maximally entangled test back through decoder $`m`$, calling it $`\Gamma_m`$. For a survivor projection $`Q`$, trace preservation gives $`\mathrm{Tr}[(I\otimes Q)\Gamma_m]=\mathrm{rank}(Q)/K^k`$. Split $`\sqrt{\Gamma_m}\sqrt{\rho_m}`$ by inserting $`I\otimes Q`$ and its complement. Apply the triangle inequality to the direct sum of these matrices in Hilbert–Schmidt norm. The first squared norm is at most $`M\mathrm{rank}(Q)/(nK)^k`$. The second is at most the survivor mass outside $`Q`$, since $`0\le\Gamma_m\le I`$. Choose the eigenspaces with $`j\ge t`$ for $`Q`$.

**Achievability.** Work within one sector $`b`$ of the batch, which allows $`K^k`$ site strings. Collect their normalized vectors in the columns of $`V_b`$. Their Gram matrix is a tensor power of the equal-overlap matrix. Project onto the eigenspaces $`j\le t`$ of the physical frame operator $`V_bV_b^\dagger`$ with $`Q`$. The diagonal entries of $`G'=V_b^\dagger QV_b`$ and of $`(G')^2`$ are respectively $`B_t`$ and $`A_t`$. Each diagonal is constant by permutation symmetry, so it equals the normalized trace.

Assign site strings independently to $`M`$ bins. For the true bin and sector, use the square-root measurement on the normalized projected vectors $`Qv_i^b/\sqrt{B_t}`$. Its Gram matrix $`H`$ has diagonal one. Its correct-guess bra applied to the original vector has amplitude $`\sqrt{B_t}(\sqrt H)_{ii}`$. One Kraus operator per guess combines these bras across all sectors, with output $`|i\oplus b\rangle`$. Extend the recovery on unused subspaces to be trace preserving. For a singular Gram matrix use the inverse square root on its support.

The scalar inequality $`(\sqrt{x}-1)^2\le(x-1)^2`$ implies $`(\sqrt H)_{ii}\ge1-[(H-I)^2]_{ii}/2`$. The expected squared off-diagonal sum in this row is $`(A_t/B_t^2-1)/M`$, since each competing label collides with probability $`1/M`$. In entanglement fidelity the correct-guess term squares the amplitude averaged over the logical basis sectors. Jensen's inequality over true sites and hash choices gives the stated lower bound, hence one fixed hash attains it.

## Deriving the second-order term

Tomamichel and Hayashi derived second-order asymptotics for classical source compression with quantum side information. The score here is the entanglement fidelity of the recovered logical register. The projected coherent receiver and the converse for any one-way photon measurement give its normal-quantile dependence directly. [Tomamichel and Hayashi](https://arxiv.org/abs/1208.1478)

The mass and multiplicity laws obey $`\Pr(J=j)=\Lambda_j\Pr(J_0=j)`$. Write $`z_f=\Phi^{-1}(f)`$. A binomial quantile near $`f\pm k^{-1/2}`$ has index $`kp+\sqrt{kp(1-p)}z_f+O_{n,f}(1)`$ by the Berry–Esseen bound and the bounded binomial point masses. For the converse take the largest cutoff with $`\Pr(J\lt t)\le f-k^{-1/2}`$. Then $`\Pr(J_0\ge t)\le 1/\Lambda_t`$ and $`(\sqrt f-\sqrt{\Pr(J\lt t)})^2`$ is bounded below by a constant times $`1/k`$. For achievability take the smallest cutoff with $`B_t\ge f+k^{-1/2}`$. Now $`A_t\le B_t\Lambda_t`$, and $`1-\sqrt{f/B_t}`$ is bounded below by a constant times $`1/\sqrt{k}`$. Thus $`\log_2 M^*(k,f)=\log_2\Lambda_t+O_{n,f}(\log k)`$ at either quantile. Substitution gives the displayed dispersion. The fixed-fidelity expansion concerns the full-register entanglement-fidelity criterion and holds at fixed $`n`$.

For $`n=4`$ the occupied survivor Gram eigenvalues all equal $`3^k`$. Taking the entire occupied space in the converse gives $`F\le M/3^k`$. Using the full projection in the hash receiver gives $`F\ge[1-(3^k-1)/(2M)]_+^2`$. These certify $`\log_2 M^*(k,f)=k\log_2 3+O_f(1)`$.
