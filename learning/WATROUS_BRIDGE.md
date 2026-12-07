# From quantum channels to the exact detector record

Start with §2.2 of John Watrous's *The Theory of Quantum Information* (Cambridge University Press, 2018). Section 2.2.2 identifies the Choi, Kraus, and Stinespring representations of a channel. Corollary 2.27 connects these representations to complete positivity and trace preservation. [Author's manuscript, chapter 2](https://jhwatrous.github.io/TQI.2.pdf#page=15)

## One first emission as a channel

For the affine matching code at $`n`$ sites, let $`W_i`$ be the normalized atomic isometry conditional on a photon from site $`i`$. The Stinespring isometry before detection is $`V=n^{-1/2}\sum_i W_i\otimes |i\rangle`$. The atoms are the channel output and the photon path is the environment. Tensoring the isometries represents stopped emissions from independent arrays. [Emission model](../science/model.md)

A helper's positive photon effect admits a sum of rank-one terms. Each term selects a Kraus operator, a coherent combination of the $`W_i`$ or of their products for several arrays. The terms belonging to one message share the same atomic recovery. The positive Choi operators of the recovered message branches sum to the rank-one Choi operator of the identity channel. Inserting the Kraus completeness relation of the recovery then shows that every pair of atomic Kraus operators $`A(z)`$ and $`A(z')`$ belonging to that message satisfies $`A(z)^\dagger A(z')=\lambda_{z,z'} I`$ on the logical register. [Exact feedback proof](../science/exact-recovery.md)

## Work through the eight-site comparison

1. At eight sites, compute $`W_i^\dagger W_j`$ for distinct $`i,j`$ by listing the three-hole outputs shared between the branches. Verify that it is $`1/3`$ times the translation by $`i\oplus j`$ compressed to the seven nonzero logical labels. The compressed translations have distinct matrix supports. [Translation calculation](../science/exact-recovery.md#site-translations-on-the-logical-space)
2. Compress each optical Fourier character projector to the Kraus coefficient space of one exact message. The scalar cross-Gram condition eliminates the nonidentity translations, leaving that projector's compression proportional to the identity on the coefficient space. Its rank is at most one, so each exact message contributes at most one Kraus direction. Two eight-site arrays require 64 messages, attained by reporting both sites. [Fourier converse](../science/exact-recovery.md#what-an-exact-message-may-combine)
3. Compare the one-hole uniform hyperplane. It has the same logical dimension and exact message count, and the optical detector uses Householder ports. The one-hole proof uses the structure of the optical operator image to show that every rank-one refinement in a complete exact POVM lies on a product Householder ray. [Same-size comparison](../science/exact-recovery.md#same-size-comparison-with-the-one-hole-code) · [One-hole exact bound](https://github.com/GoGoKo699/Fluorescence-Interference-Codes/blob/dd451162e9cc42b2c6fb6ddfc5c16cc95e19edc6/science/exact-feedback.md)

For quantum side information, conditional entropy, and the asymptotic communication threshold under vanishing infidelity, continue with the [Wilde bridge](WILDE_BRIDGE.md) and the [milestone map](MILESTONES.md).
