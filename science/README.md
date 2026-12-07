# Recovering a quantum register after its first emission

The detector holds one photon from each array. The receiver holds the remaining emitters. The receiver's state can carry information about the emitting site without exposing the logical state that the array stored. This observation permits feedback compression. It also makes the size of the classical detector record a different question from the logical capacity of the memory.

| Question | Where the answer is established |
| --- | --- |
| What constitutes one trial, and why are there at most $`n-1`$ logical levels? | [Model and maximal encoders](model.md) |
| How do relative hole positions store a quantum state, and how does a receiver use them? | [Affine encoder and receiver](affine-receiver.md) |
| Why is the threshold the best possible across maximal encodings? | [Asymptotic rate and extremal spectrum](optimal-rate.md) |
| Can a collective optical measurement reduce the cost of exact recovery? | [Exact classical record](exact-recovery.md) |
| How does exact feedback compare with the one-hole code at eight emitters? | [Same-size comparison](exact-recovery.md#same-size-comparison-with-the-one-hole-code) |
| What fidelity is achievable without a message? | [Optimal unassisted recovery](no-feedback.md) |
| Which messages work at finite batch size and target fidelity? | [Finite batches](finite-batches.md) |

The principal distinction is between two orders of approximation. Exact recovery has zero error on every logical state at every batch size. Asymptotically faithful recovery allows a sequence of nonzero whole-register errors converging to zero at fixed emitter count. The optimal rates for these tasks move in opposite directions as the number of emitters grows.

For background and attribution, see [related work](../references/related-work.md). The [finite checks](../verification/README.md) reconstruct jumps from the physical basis and compare families of encoders and messages.
