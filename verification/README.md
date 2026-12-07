# Reproducing the finite checks

From the repository root, use Python 3.11 or 3.12. The matrix checks use NumPy. The finite-batch calculations use the standard library.

```sh
python -m pip install -r verification/requirements.txt
python verification/check_code.py
python verification/compare_codes.py
python verification/check_finite_batches.py
```

| Program | What it checks |
| --- | --- |
| [Physical code and receiver](check_code.py) | Constructs every allowed three-hole amplitude at 4, 8 and 16 sites. Checks isometry, all cross products, the sector spectrum, and the trace-preserving logical channel obtained from the numerical polar decomposition. |
| [Encoding comparison](compare_codes.py) | Constructs the jump columns for binary matchings and round-robin matchings, with and without reproducible edge phases. Checks the mean and variance of the Gram spectrum, its upper endpoint, and the inferred communication rate at 8 and 16 sites. |
| [Finite batches](check_finite_batches.py) | Evaluates the direct-site one-array tradeoff, two-array parity reports, and the finite-length achievability and converse bounds. The fixed-size numerical intervals use binomial sums. |

The four-site test includes a rank-deficient incidence block. Its optimal zero-message fidelity is one third. The eight- and sixteen-site fidelities are approximately 0.897358423438 and 0.959555060628. At eight sites the affine code's threshold is 0.345005357 bits per emission, compared with 0.520359872 for the unphased round-robin construction. Both satisfy the same moment constraints.

For 1,000 arrays of 64 sites, the binomial bounds put the minimum whole-bit budget for 99% entanglement fidelity between 47 and 59 bits. For 10,000 arrays they give 374 to 388 bits. The lower endpoint is a necessary bit count; the upper endpoint is a sufficient one. The proofs specify which bounds apply to arbitrary photon measurements and which protocols use direct detection. [Finite-batch derivation](../science/finite-batches.md)

The [scientific account](../science/README.md) proves optimality over encoders and decoders, including dimensions beyond the finite tests. The scripts evaluate specified encodings and analytic bounds; they do not enumerate every admissible encoder or search over arbitrary optical measurements.
