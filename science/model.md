# A memory stopped at its first emission

An array has $`n`$ distinguishable two-level emitters, exactly $`n-2`$ excitations, and therefore two vacancies, called holes. Write $`|ij\rangle=|ji\rangle`$ for the occupation state with holes at distinct sites $`i,j`$. An isometry $`V`$ embeds a logical space of dimension $`K`$ into this two-hole space. The experiment must preserve superpositions of logical states and their entanglement with a reference.

## What the detector and decoder receive

Work in a frame in which coherent dynamics before the click have been removed. Each excited site decays at the same rate $`\gamma>0`$ into its own orthogonal photon mode. An emission at site $`i`$ has lowering operator $`L_i`$, with the common factor $`\sqrt{\gamma}`$ omitted. It adds a hole at $`i`$ if that site was excited and gives zero otherwise. On the initial sector, $`\sum_iL_i^\dagger L_i=(n-2)I`$. The time to the first emission has exponential rate $`(n-2)\gamma`$, independent of the input. Conditioning on this time leaves the normalized input unchanged before the jump. The array is held after its first emission, leaving the decoder a system $`B`$ with three holes. Every first emission counts.

The occurrence of each emission, its block identity, and any timing needed to hold that block are supplied separately. A helper has access to the emitted photon, including its site modes. For a batch of $`k`$ independent arrays it may measure the photons jointly and send one classical message chosen from $`M`$ possibilities. The decoder may act jointly on all surviving arrays, using ideal storage and quantum operations. No entanglement is supplied between helper and decoder. The charged resource is $`\log_2 M`$ bits per batch. A fixed encoding is used separately on each array. The results concern this stopped experiment. Continuous operation would also require a model for delay, repeated emissions, control and re-excitation.

The comparison class consists of subspace encodings for which every possible first emission is perfectly reversible when its site is given. This is the detected-jump setting introduced by Alber and colleagues. Its combinatorial constructions include superpositions over classes of designs. [Alber et al. (2001)](https://doi.org/10.1103/PhysRevLett.86.4402) and [Alber et al. (2003)](https://doi.org/10.1103/PhysRevA.68.012316)

## Maximum logical dimension

Let $`H_i`$ be the projector onto pairs containing site $`i`$. Then $`L_i^\dagger L_i=I-H_i`$. The single-branch Knill–Laflamme condition for an identified emission is

```math
V^\dagger H_i V = p_i I,\qquad 0\le p_i\le 1,\qquad \sum_i p_i=2.
```

Summing the hole projectors counts the two holes in each basis state. At least one $`p_i`$ is positive. For that site $`H_i V`$ has rank $`K`$, while $`H_i`$ has rank $`n-1`$. Thus **every identified-emission-correcting code has $`K\le n-1`$**. [Knill and Laflamme (1997)](https://doi.org/10.1103/PhysRevA.55.900)

At equality let $`v_{ij}=V^\dagger|ij\rangle=v_{ji}`$. The condition becomes

```math
\sum_{j\ne i}|v_{ij}\rangle\langle v_{ij}|=p_i I.
```

For an active site with $`p_i>0`$, the sum has exactly $`K`$ terms in dimension $`K`$. The incident vectors divided by $`\sqrt{p_i}`$ form an orthonormal basis. Hence every neighbor also has a nonzero incident vector. All sites are active and the shared edge gives $`p_i=\|v_{ij}\|^2=p_j`$. Consequently $`p_i=2/n`$ at all sites. The jump at any identified site occurs with probability $`1/n`$ in the first-emission channel. Its normalized isometry is

```math
W_i=\sqrt{\frac{n}{n-2}}\,L_i V,\qquad W_i^\dagger W_i=I.
```

With $`u_{ij}=\sqrt{n/2}\,v_{ij}`$ and $`q=2/(n-2)`$, two distinct branches satisfy

```math
W_i^\dagger W_j=q\sum_{t\notin\{i,j\}} |u_{jt}\rangle\langle u_{it}|.
```

Only triples containing both $`i`$ and $`j`$ occur in the overlap. The vectors on each side of the sum are orthonormal by the incident basis property. The sum is a rank-$`n-2`$ partial isometry. Each summand has zero trace since $`u_{jt}`$ and $`u_{it}`$ belong to distinct edges at $`t`$. These facts apply to complex encoders as well.

## An encoding attaining the dimension bound

Choose $`n=2^m\ge4`$ and label sites by binary strings of length $`m`$, with addition given by bitwise XOR. Each nonzero difference $`d`$ supplies a perfect matching, the $`n/2`$ distinct unordered pairs $`\{a,a\oplus d\}`$. Encode $`|d\rangle`$ as the normalized uniform superposition over this matching. Matchings have disjoint edges, and each contains one edge at every site, so the code has $`K=n-1`$ and $`p_i=2/n`$. One-factorizations are an established ingredient of spontaneous-emission error designs. [Jimbo and Shiromoto](https://www.math.uniri.hr/NATO-ASI/abstracts/jimbo.pdf)

After emission at $`i`$, the surviving branch $`W_i|d\rangle`$ is uniform over the $`n/2-1`$ triples obtained by adjoining $`i`$ to an edge avoiding $`i`$. Their XOR is always $`b=i\oplus d`$. This divides the output into orthogonal sectors labelled $`b`$. Occupation or sector measurements can reveal logical information, so a quantum recovery must preserve coherence across the sectors.

The [optimal feedback rate](optimal-rate.md), [exact-recovery cost](exact-recovery.md), and [best recovery without feedback](no-feedback.md) use this same first-emission channel and payload.
