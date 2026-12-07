# Understanding the detector record

The first 12 milestones build the model from a single empty site to a complete communication task. The next 18 follow the proof from one encoded state through three recovery regimes, then compare encoders at the same payload. Within each entry, the question identifies the target, the explanation gives its place in the argument, and the final line points to prerequisites and sources. The [Wilde bridge](WILDE_BRIDGE.md) gives the anchor sections and a worked four-site example. The [Watrous channel bridge](WATROUS_BRIDGE.md) develops the exact message bound and compares the affine matching code with the one-hole Householder code.

## Background and preliminaries

### M01 Occupations and holes

**What does a pair of holes specify?** Name the two sites in their ground state. Every other site is excited, and exchanging the two hole names describes the same occupation. Counting unordered pairs gives the physical basis in which the code is written.

Start here. [Occupation model](../science/model.md)

### M02 Logical amplitudes

**What does it mean to store a state in several hole pairs?** The encoder sends each logical basis vector to an orthonormal vector of amplitudes over occupations. Linearity then fixes the stored state for every superposition. Keeping only occupation probabilities would lose relative phase.

Builds on M01. [Encoder](../science/model.md) · [Four-site example](WILDE_BRIDGE.md#four-emitters-one-click)

### M03 One stopped emission

**How does the first photon change a basis occupation?** A lowering operator adds a hole at the emitting site if that site was excited. Equal independent rates and a fixed excitation count give the same total first-event rate for every encoded input. Freezing the survivors makes the three-hole system available to the decoder.

Builds on M01–M02. [Timing and channels](../science/model.md)

### M04 The two outputs

**Who receives the light and who receives the atoms?** Follow the photon site mode to the helper and the three-hole state to the receiver. Only a classical instruction crosses from helper to receiver. Separating those systems defines the resource used in every comparison.

Builds on M03. [Helper and decoder](../science/model.md) · [Wilde §§5.2–5.4](WILDE_BRIDGE.md)

### M05 Reversing an identified branch

**When can a decoder invert a particular click?** The squared norm of the branch must be constant on the unit sphere in the logical space. After division by that constant's square root the branch preserves inner products, so the decoder can reverse it on its image. This translates exact correction into an operator equation.

Builds on M02–M04. [Single-branch condition](../science/model.md)

### M06 A reference test

**How can a recovery pass every basis test and still fail on quantum data?** A basis measurement followed by repreparation can return each basis label while erasing the off-diagonal terms. Entangling the input with an inaccessible reference tests whether those correlations survive. The maximally entangled test defines the entanglement fidelity used for the converse.

Builds on M02 and M05. [Wilde §§5.1 and 9.5](WILDE_BRIDGE.md) · [No-feedback fidelity](../science/no-feedback.md)

### M07 An ordinary site label

**How many bits identify a site before using the survivors?** A direct click takes one of $`n`$ values. At the maximal payload the sites are equiprobable. Sending a full label for each array consumes $`\log_2 n`$ bits per first emission when $`n`$ is a power of two.

Builds on M03–M05. [Direct detection and uniformity](../science/model.md)

### M08 Quantum side information

**What can the atoms tell a decoder that already has part of a message?** A site label specifies a conditional survivor density operator. Those operators can have different supports or overlapping supports. Quantum side information enters the protocol through a measurement chosen in light of the received message.

Builds on M04 and M07. [Four-site overlap](WILDE_BRIDGE.md#four-emitters-one-click) · [Affine receiver](../science/affine-receiver.md)

### M09 Conditional entropy

**How is the uncertainty of a site conditioned on quantum survivors computed?** Form the joint classical site and quantum survivor state. Subtract the survivor entropy from its joint entropy. The order matters because these are physically different registers, and only the site is being compressed.

Builds on M07–M08. [Wilde §§11.1, 11.2 and 11.4](WILDE_BRIDGE.md) · [Rate theorem](../science/optimal-rate.md)

### M10 The Gram matrix

**How does a list of possible output vectors describe a mixed state?** Assemble the vectors as columns of a matrix. Multiplying by its adjoint in the two possible orders gives a Gram matrix on the column indices and an output operator on the survivors. Their nonzero eigenvalues coincide. This observation converts a physical entropy into an overlap calculation.

Builds on M05 and M08–M09. [Affine structure](../science/affine-receiver.md) · [Spectrum and rate](../science/optimal-rate.md)

### M11 A typical survivor space

**How can many large registers have a smaller effective dimension?** At fixed array size, independent preparations of the average survivor state place nearly all their weight in a subspace of dimension at most $`2^{k(S(B)+\delta)}`$ for any fixed positive slack $`\delta`$ and sufficiently large batch size $`k`$. This is the dimension available to the converse.

Builds on M09–M10. [Wilde §15.1](WILDE_BRIDGE.md) · [Typical-projector argument](../science/optimal-rate.md)

### M12 The resource contract

**What result would demonstrate a small detector-to-receiver rate?** Fix the array size and one admissible maximal encoder. Repeat the encoder separately on independent arrays and charge the logarithm of the total message alphabet. Evaluate recovery of the *entire* register. Only after taking the long-batch limit compare different array sizes. Exact correction uses a separate criterion.

Builds on M03–M11. [Full experiment](../science/model.md) · [Finite batches](../science/finite-batches.md)

## Narrative and innovation

### M13 The largest possible payload

**Why can the logical dimension never exceed $`n-1`$ for the comparison class?** At least one site has positive hole occupancy on the code. The identified-jump condition makes projection onto its incident hole pairs injective on the code. Exactly $`n-1`$ such pairs are available, which bounds the logical dimension.

Builds on M01, M05 and M12. [Maximum dimension](../science/model.md)

### M14 Equality constrains every site

**What additional information follows when the dimension reaches the bound?** The vectors on edges incident to any active site form a scaled orthonormal basis. A shared edge ties the scale at its endpoints. Propagating this identity yields equal hole occupancy and uniform site probabilities throughout the array, even for a complex encoder.

Builds on M07 and M13. [Edge vectors at equality](../science/model.md)

### M15 Binary matchings encode the register

**How can all $`n-1`$ logical labels attain the bound at once?** Give the sites binary addresses. For each nonzero XOR difference, take the uniform superposition on the corresponding disjoint pairs. Different differences use disjoint occupations and each matching meets every site once. These two facts supply orthogonality and equal occupancy.

Builds on M02 and M13–M14. [Affine encoding](../science/model.md) · [Four-site example](WILDE_BRIDGE.md#four-emitters-one-click)

### M16 The XOR of three holes

**Which relation survives a jump at site $`i`$?** Every triple in the conditional image of label $`d`$ has XOR $`b=i\oplus d`$. For a known site this separates all labels into orthogonal output sectors. For a hidden site it organizes the remaining ambiguity. A coherent decoder can control operations by the sector while retaining superpositions across sectors.

Builds on M05, M08 and M15. [Receiver sectors](../science/affine-receiver.md)

### M17 A two-eigenvalue spectrum

**Why is it enough to diagonalize one simple block?** For a fixed XOR, branches from distinct candidate sites share one triple and have equal pairwise overlap. Each block therefore has a uniform eigenvector with eigenvalue 3. Its $`n-2`$ orthogonal directions share eigenvalue $`(n-4)/(n-2)`$. This gives the complete nonzero survivor spectrum after normalization.

Builds on M10 and M16. [Gram blocks](../science/affine-receiver.md) · [Rate](../science/optimal-rate.md)

### M18 The communication achievable with direct clicks

**How does a measured sequence of sites become a shorter message?** The helper sends the index of a bin containing the observed sequence. The receiver uses its coherent arrays and the bin index to resolve the sequence with vanishing error above the conditional entropy rate. This applies the Devetak–Winter theorem to the physical side information.

Builds on M08–M09 and M17. [Achievability](../science/optimal-rate.md) · [Devetak and Winter](https://doi.org/10.1103/PhysRevA.68.042301)

### M19 Gentle decoding and inversion

**Why does success in learning a classical label help recover entanglement?** Use the square root of the correct identification effect on the survivors. Its high success probability bounds the disturbance of their joint state with the untouched reference. Applying the inverse identified isometry then repairs the encoded state. This is the passage from a compression theorem to quantum recovery.

Builds on M05–M06 and M18. [Wilde §9.4](WILDE_BRIDGE.md) · [Recovery proof](../science/optimal-rate.md)

### M20 The power of a coherent helper

**Could a helper avoid this rate by measuring all photons together?** Such a helper may send an instruction that identifies no particular loss sequence. Each instruction nevertheless selects a subnormalized part of the same unconditioned reference–survivor state. Orthogonality of its Choi branch vectors caps the operator norm of every part.

Builds on M04, M06, M14 and M19. [Helper converse](../science/optimal-rate.md)

### M21 Pulling the fidelity test backward

**How much fidelity can one instruction contribute?** Apply the decoder's adjoint to the maximally entangled output test, then restrict the survivor leg to its typical subspace. Trace preservation bounds the trace of that test by the subspace rank divided by the logical dimension of the batch. Summing the contributions gives fidelity tending to zero below the threshold.

Builds on M11 and M20. [Strong converse](../science/optimal-rate.md)

### M22 Optimizing across encoders

**Why can changing the maximal code fail to improve the asymptotic rate?** For every such code, the Gram spectrum has the same first two moments and lies between 0 and 3. A quadratic lower bound on $`x\log_2 x`$ touches at the affine eigenvalues, so the affine code minimizes the entropy cost. For four sites the two moments force the spectrum directly.

Builds on M10, M14, M17 and M21. [Moment argument](../science/optimal-rate.md)

### M23 Keeping every error exactly reversible

**What restriction appears if one instruction must give perfect recovery?** The correction conditions must hold between every pair of Kraus operators sharing that instruction. Their linear combinations also obey the conditions. This converts an optical measurement outcome into a constraint on a whole subspace of coefficient vectors.

Builds on M05, M12 and M20. [Exact branch correction](../science/exact-recovery.md)

### M24 Counting messages with translations

**How does one prove that exact recovery needs the full alphabet, even across a batch?** Cross-products of different affine site maps translate the nonzero logical differences. Their disjoint supports isolate distinct translations. Fourier inversion turns the correction constraints into compressions of rank-one character projectors. Each exact outcome has Kraus rank at most one, while the whole channel has rank $`n^k`$.

Builds on M15–M16 and M23. [Translation and rank proof](../science/exact-recovery.md) · [Matched one-hole comparison](../science/exact-recovery.md#same-size-comparison-with-the-one-hole-code)

### M25 Recovering with a silent detector

**What should the receiver do when it gets no instruction?** For each XOR sector, use the square-root measurement for the equiprobable, equal-overlap site vectors. Carry it out coherently across the XOR sectors and reconstruct the logical differences from the inferred site. The correct-site amplitude is the same for every logical basis state. To see how to implement this, translate a triple by its XOR to get a three-point line. Its incidence relation with logical labels supplies the polar isometry used by the receiver.

Builds on M06, M16 and M17. [Zero-message receiver](../science/no-feedback.md)

### M26 Certifying the zero-message optimum

**Could a joint decoder fix a long batch better than the product receiver?** For a single array, a purification expresses optimal entanglement fidelity as the best overlap with a reference that has decoupled from the photon. The common spectral moments bound that overlap for every admissible maximal code, and the affine receiver attains it. Tensoring the dual recovery certificates bounds the fidelity of a joint decoder on independent arrays. Separate affine decoders attain that product fidelity.

Builds on M06, M12 and M25. [Product bound and attainment](../science/no-feedback.md)

### M27 Finite messages and finite storage

**What can one infer at a specified batch length?** For one eight-site array, the best two-message strategy among binnings of a measured site has fidelity about 0.94026. For a batch of 1,000 independent 64-site affine arrays, spectral bounds put the minimum fixed-length message for 99% whole-register entanglement fidelity between 47 and 59 bits inclusive. Identify which figure optimizes a restricted detector and which pair bounds arbitrary one-way help, then compare with the long-batch threshold.

Builds on M12, M21, M24 and M26. [Finite-message guarantees](../science/finite-batches.md)

### M28 A concrete comparison at 64 sites

**How can six exact bits, 0.030421 asymptotic bits and about 0.99125 zero-message fidelity refer to the same memory?** Identify the common 63-level payload, then attach each number to its criterion and batch limit. The zero-message fidelity refers to one array. Its product over many arrays decays even though a small positive asymptotic rate permits recovery of the whole register.

Builds on M22, M24 and M26–M27. [Optimal rate](../science/optimal-rate.md) · [Silent detector](../science/no-feedback.md)

### M29 Attribution and verification

**What do numerical examples check independently of the analytic proofs?** Build normalized jump maps from physical triples at small array sizes. Their Gram spectra and inferred fidelities test the calculations. Compare the affine construction with other encoders. Universal encoder optimality and the collective-helper converse still rely on the moment and operator arguments.

Builds on M14, M17, M21–M22 and M25. [Reproducible checks](../verification/README.md) · [Prior work](../references/related-work.md)

### M30 The complete resource account

**Which physical resources make the bandwidth saving possible?** The device registers a first emission, preserves each three-hole output, and later decodes those arrays coherently with a one-way classical message. The same quantum correlations that permit compression leave an exact ambiguity resolved by the full alphabet. State the message cost alongside the two-hole preparation, storage, joint processing and stopping rule before translating the result to another memory architecture.

Builds on M12 and M18–M29. [Experiment](../science/model.md) · [Rate](../science/optimal-rate.md) · [Exact cost](../science/exact-recovery.md) · [Finite batches](../science/finite-batches.md)
