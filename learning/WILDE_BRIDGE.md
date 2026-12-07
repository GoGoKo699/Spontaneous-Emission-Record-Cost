# From a photon click to a quantum communication cost

A detector can record which atom emitted a photon. If the receiver also holds the atoms, how much of that record must travel over a classical wire? The answer depends on what the receiver must recover. This project asks for the original quantum state of an encoded register, including correlations with any reference used to test it.

The educational anchor is **Mark M. Wilde, *Quantum Information Theory*, second edition, Cambridge University Press (2017)**. The author's freely accessible manuscript is titled *From Classical to Quantum Shannon Theory*. Its December 5, 2021 version uses the section numbers below. Use the section names to navigate across editions with different pagination. [Publisher's contents](https://assets.cambridge.org/97811071/76164/toc/9781107176164_toc.pdf) · [Author's manuscript](https://www.markwilde.com/qit-notes.pdf)

| Section in Wilde | What to take into the experiment |
|---|---|
| §§5.1–5.4, purification, isometric evolution, coherent instruments and measurements | Track the initially untouched reference, the atoms the receiver keeps, and the photon that reaches the helper. Conditional on a correct site label, the atomic branch is an isometry on the code. |
| §§9.4–9.5, gentle measurement and channel fidelity | Implement a likely identification with a square-root measurement update. Test recovery on a register entangled with a reference. |
| §§11.1, 11.2 and 11.4, quantum, joint and conditional entropy | Compute the entropy of the joint classical site and quantum survivors, then subtract the entropy of the survivors alone. |
| §15.1, the typical subspace | Bound the dimension needed for the probable receiver outputs across independent arrays. This dimension limits how much a fixed number of classical messages can help. |

## Four emitters, one click

Label four emitters 0, 1, 2 and 3 by their two-bit binary representations. A *hole* is a site in its ground state. Write “01” for the occupation state whose holes are sites 0 and 1. Each row below represents an equal, coherent superposition of two occupations. XOR means bitwise addition modulo two.

| Logical label, given by the hole-pair XOR | Two initial hole pairs | Final holes if site 0 emits | XOR of final holes |
|---|---|---|---|
| 1 | 01 and 23 | 023 | 1 |
| 2 | 02 and 13 | 013 | 2 |
| 3 | 03 and 12 | 012 | 3 |

Only the term where site 0 was excited can contribute to that click. Its weight in every row is one half. The system has two excitations in total, so the conditional probability that the first emission comes from site 0 is one quarter. The three final occupations are orthogonal. A decoder told “site 0” can map them back to their three logical labels, carrying all amplitudes and their relative phases through one isometry. The other site labels work the same way. [Physical normalization and code](../science/model.md)

Now hide the site label. The physical triple 023 has XOR 1. It could result from site 0 emitting with logical label 1, site 2 emitting with label 3, or site 3 emitting with label 2. Thus the same survivor occupation is compatible with three different logical values. Directly measuring which triple occurred would also reveal information about an encoded superposition. The receiver needs a quantum operation that can use its information while preserving coherence. [Coherent receiver](../science/affine-receiver.md)

For the maximally mixed logical qutrit, each known-site survivor state is uniform on a three-dimensional space. Averaged over sites, the survivor state is uniform on all four triples. The site label has two bits of entropy. The joint site–survivor entropy is therefore two bits plus the base-two logarithm of three, and the survivor entropy is two bits. Their difference is **log₂ 3 bits**. That is the threshold rate for large batches with vanishing recovery error at four sites. Exact correction of one array requires four possible messages, or two bits. With 64 sites the same construction stores 63 levels, the exact record costs six bits and the threshold falls to approximately **0.030421 bits per emission**. The fractional rate is achieved by coding across many stopped arrays. [Rate calculation](../science/optimal-rate.md) · [Exact message bound](../science/exact-recovery.md)

## Reading the proofs with Wilde

**Registers.** Wilde's classical variable takes the values of the emitting site. Write it as $`I`$. The quantum side information $`B`$ is the surviving array of atoms. A separate reference purifies the logical input and stays outside the decoder. In formulas for the communicated rate, the logarithm is base two. The number of emitters is $`n`$, the dimension per encoded register is $`K=n-1`$, and $`k`$ counts independent arrays. The bit cost per emission is the logarithm of the full message alphabet divided by $`k`$. [Model](../science/model.md)

**From entropy to a decoder.** The conditional entropy subtracts uncertainty the surviving array can resolve coherently. Devetak and Winter's theorem lets a helper who has read the sites send a compressed index for a whole sequence. The receiver uses this index and its quantum systems to identify the sequence with high probability. Applying the square root of the successful detection effect disturbs the joint state with the reference only a little, as quantified by Wilde §9.4. The decoder then applies the inverse of the identified branch. Every outcome contributes to the channel fidelity. [Devetak and Winter](https://doi.org/10.1103/PhysRevA.68.042301) · [Project decoder and converse](../science/optimal-rate.md)

**From typical dimension to a converse.** A different helper could measure all emitted photons coherently and simply choose a recovery instruction. Such a helper need never reconstruct or transmit a site sequence. On a maximally entangled test input the possible site branches are mutually orthogonal in the combined reference and survivors. Each instruction selects a positive part of this flat joint state. Only a typical subspace of survivor outputs needs appreciable weight at large $`k`$. Pulling the final entanglement test backwards through each recovery bounds how much of the flat state a single instruction can pass. The sum over all instructions gives the same threshold from below. [Optimal rate](../science/optimal-rate.md)

**What is particular to the memory.** The hole matchings fix how the survivor states overlap. In each XOR sector, their Gram matrix has one eigenvalue 3 and $`n-2`$ equal smaller eigenvalues. For any competing maximal code in the same sector, the Gram eigenvalues obey two common moment constraints and an upper bound of 3. The affine spectrum minimizes the resulting conditional entropy. Exact correction uses a different property of these branches: Fourier projectors rule out combining two linearly independent error operators under one exact recovery instruction. [Spectral optimization](../science/optimal-rate.md) · [Fourier argument](../science/exact-recovery.md)

The [30-milestone map](MILESTONES.md) connects this example to the proof. For intermediate message budgets, use the [finite-batch analysis](../science/finite-batches.md) alongside the [zero-message decoder](../science/no-feedback.md).

The [Watrous channel bridge](WATROUS_BRIDGE.md) uses Choi, Kraus, and Stinespring representations to compare exact feedback for the affine matching and one-hole Householder codes.
