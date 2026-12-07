# Spontaneous emission and the cost of the detector record

How much information must a photon detector send to recover an unknown quantum state after an atom emits? In an array of 64 two-level emitters, a code can store 63 logical levels in the relative position of two unexcited atoms. Exact recovery takes **6 bits per emission**. Across independent arrays held after their first emission, the threshold for the entanglement fidelity of the entire register to approach one is **0.03042 bits per emission**. The surviving atoms supply quantum information about which atom decayed.

| Emitters | Logical levels | Exact bits per emission | Asymptotic bits per emission | Optimal one-array entanglement fidelity with zero bits |
| ---: | ---: | ---: | ---: | ---: |
| 4 | 3 | 2 | 1.58496 | 0.33333 |
| 8 | 7 | 3 | 0.34501 | 0.89736 |
| 16 | 15 | 4 | 0.13908 | 0.95956 |
| 64 | 63 | 6 | 0.03042 | 0.99125 |

## What the decoder uses

Give the $`n=2^m`$ sites binary addresses. A logical basis state labelled by a nonzero string $`d`$ is an equal superposition over pairs of initially unexcited sites whose addresses have bitwise XOR $`d`$. When site $`i`$ emits, the XOR of the three unexcited sites is $`i\oplus d`$. The decoder can process these alternatives coherently and preserve a superposition of logical labels. A measurement that lists the three unexcited sites would destroy that coherence.

This encoding reaches the maximum payload of $`n-1`$ logical levels in the two-hole sector for a code that corrects every identified emission. Within that class of encoders, it minimizes the asymptotic classical communication rate. Even a joint measurement of the emitted photons cannot lower the threshold. At eight emitters, a different matching code with the same payload and exact identified-loss guarantee requires **0.52036** bits per emission, compared with **0.34501** here.

The finite-batch question also has an operational answer. For two eight-emitter arrays, sending the three-bit XOR of the emitting sites gives an entanglement fidelity of **0.98685**. Sending both complete addresses gives unit fidelity at a cost of six bits. For **1,000 arrays of 64 emitters at 99% whole-register fidelity**, the optimal fixed-length budget lies between **47 and 59 bits** in total. [Finite-batch protocols and bounds](science/finite-batches.md)

The one-hole uniform hyperplane code also stores seven logical levels per eight-emitter array. With two arrays stopped after one emission each, both codes require **64 possible feedback messages** for exact recovery of the 49-dimensional register, even with a joint optical measurement and a joint atomic recovery. The one-hole code attains the bound by coherently mixing the optical paths before detection. [Matched comparison](science/exact-recovery.md#matched-one-hole-comparison) · [One-hole proof](https://github.com/GoGoKo699/Fluorescence-Interference-Codes/blob/main/science/exact-feedback.md)

A gate-model version of the zero-message receiver first converts the three-hole occupation state into binary addresses with a reversible scan. It then applies a polar isometry on a point–line incidence matrix. The scan costs $`O(n\,\mathrm{poly}(\log n))`$ gates. The address-register step has gate cost polynomial in $`\log n`$ and $`\log(1/\epsilon)`$ for error $`\epsilon`$. [Receiver circuit and resource accounting](science/affine-receiver.md)

## Read the results

- [Scientific account](science/README.md) for the model, encoder, converses and finite-batch calculations.
- [Exact feedback](science/exact-recovery.md) for the lower bound on the message count under collective optical measurements.
- [Optimal communication rate](science/optimal-rate.md) for the comparison across maximal encodings and the order of limits.
- [Zero-message recovery](science/no-feedback.md) for the optimal single-array fidelity and its behavior across independent arrays.
- [Prior work](references/related-work.md) for the detected-jump codes and information-theoretic results used here.
- [Learning milestones](learning/MILESTONES.md), the [guide to Wilde](learning/WILDE_BRIDGE.md) for feedback compression, and the [Nielsen–Chuang supplement](learning/NIELSEN_CHUANG_EXACT_FEEDBACK.md) for exact feedback. [LLM reading guide](llms.txt)

## Reproduce the checks

From the repository root, run the three numerical checks with Python and NumPy.

```sh
python -m pip install -r verification/requirements.txt
python verification/check_code.py
python verification/compare_codes.py
python verification/check_finite_batches.py
```

The verifiers construct physical jump amplitudes and compare encodings and finite protocols. Sizes, expected outputs and numerical tolerances are in the [verification guide](verification/README.md).

## Physical scope

Each array begins with exactly two holes and equally fast, independent radiative decay. All arrays count. The first emission triggers a hold that preserves the survivors until decoding. The message rate counts classical bits sent from the detector to the decoder. The trigger, protected storage, joint operations, and energy to prepare or replenish the excitations are separate physical resources. The asymptotic result fixes the array size before increasing the number of arrays. The code comparison uses one fixed, maximum-dimensional encoder per array, repeated independently.

## Purpose and contact

This repository serves as a record of the work and a guide for the author’s self-directed learning. For discussion or potential collaboration, please contact Ruge Lin at [gogoko699@gmail.com](mailto:gogoko699@gmail.com).
