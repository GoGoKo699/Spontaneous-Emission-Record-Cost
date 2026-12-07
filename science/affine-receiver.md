# Encoding and recovering an unknown state

Label the $`n=2^m`$ sites by binary strings. A hole is a ground-state emitter in an otherwise excited array. The logical labels are the $`K=n-1`$ nonzero strings. Distinct matchings have disjoint physical support, so the encoding below also acts isometrically on inputs entangled with a reference. The [first-emission model](model.md) gives the physical assumptions.

## Prepare the two holes

For a logical basis label $`d`$, compute its most significant set bit into a work register. Prepare a uniform superposition of strings $`a`$ with zero in that position and compute $`a\oplus d`$. The resulting $`n/2`$ pairs are in ascending order and occur once each. Write those two holes to the physical array. From the occupied hole positions one can reversibly recompute the pair, its XOR and the selected bit to erase all working copies of the addresses and the logical label. Thus the released array contains

```math
V|d\rangle=\sqrt{\frac{2}{n}}\sum_{\substack{a:\;a_j=0\\j=\mathrm{msb}(d)}}
|\{a,a\oplus d\}\rangle .
```

Scanning the sites coherently is sufficient to translate between the physical occupation register and a short list of addresses. With known Hamming weight two or three, a reversible counter identifies the next occupied slot and copies its site index to the appropriate address register. A reverse pass can clear the physical occupations from the sorted addresses. These are isometries on the specified sectors and can be extended to ordinary reversible circuits.

## Run the receiver

If the detector sends the true site $`i`$, the normalized post-emission map $`W_i`$ is an isometry. The inverse on its range recovers the input exactly. Concretely, for every triple in that range remove $`i`$ and compute the difference $`d`$ of the remaining two sites. At fixed $`d`$ the physical register is then uniform on its $`n/2-1`$ allowed matching edges. Unprepare that conditional uniform state coherently. Distinct $`d`$ branches retain their relative phases.

When the detector sends nothing, let $`b`$ be the XOR of the three holes. Compute $`b`$ into a quantum register. Translate the three addresses by $`b`$ and sort them. The translated triple is a line $`L=\{s,t,s\oplus t\}`$ of distinct nonzero points, with XOR zero. The pair $`(b,L)`$ determines the original triple uniquely. For a particular emission at $`i`$, a logical basis component has $`b=i\oplus d`$. Its line register is uniform over the $`r=(n-2)/2`$ lines containing $`d`$. Measuring $`b`$ here would reveal part of an unknown superposition.

Let $`A`$ map a point to its normalized incidence vector of lines. On the occupied support apply the adjoint polar isometry of $`A`$. In a singular value decomposition $`A=U\Sigma V^\dagger`$, it sends each occupied left singular vector to the corresponding right singular vector. Consequently it sends the line vector $`A|d\rangle`$ to $`\sqrt{A^\dagger A}|d\rangle`$. Write $`\hat d`$ for the resulting point register. Replace $`b`$ by $`b\oplus \hat d`$, the inferred site, and discard that site register. The recovered register is $`\hat d`$. These operations act coherently across all XOR values. When $`n=4`$ the incidence matrix has rank one and the same polar isometry applies on its support.

The [optimality proof](no-feedback.md) gives the same guaranteed entanglement fidelity for an arbitrary input and reference as for a maximally entangled input. For eight sites it is about 0.897358. Independently repeating this receiver attains the zero-message optimum for any batch size. Joint decoding with a compressed detector report is a different operation and attains the threshold in the [rate theorem](optimal-rate.md).

## Circuit resources

With all-to-all controlled gates, a serial pass over the $`n`$ physical qubits uses $`O(n\,\mathrm{poly}(m))`$ elementary gates and $`O(m)`$ address and counter qubits. The encoder also needs $`n-2`$ initial excitations in its final array. External control supplies any work required by the occupation-register conversion. The count assumes ideal holding of the array after its first emission.

On the compressed address registers, there is a direct circuit for the polar step. Embed the two incidence preparations into the same register of line–point pairs:

```math
|L\rangle\longmapsto \frac{1}{\sqrt3}\sum_{d\in L}|L,d\rangle,
\qquad
|d\rangle\longmapsto \frac{1}{\sqrt r}\sum_{L\ni d}|L,d\rangle .
```

To draw a line through a nonzero $`d`$ coherently, prepare a uniform nonzero $`s`$ with zero at the most significant set bit of $`d`$. Each such $`s`$ gives exactly one line $`\{s,d,s\oplus d\}`$. Simple conditional rotations prepare the uniform nonzero string one bit at a time using the counts of eligible completions. The inverse computes $`s`$ from $`(L,d)`$. Sorting three addresses and computing XOR take polynomially many gates in $`m`$. The two isometries and their inverses provide a block encoding of $`A/\sqrt3`$. Its nonzero singular values are $`1`$ and, when $`n\ge8`$, $`\sqrt{(r-1)/(3r)}\ge1/3`$.

Singular-vector transformation with this constant gap implements the polar isometry to error $`\epsilon`$ on its support using $`O(\log(1/\epsilon))`$ incidence preparations or inverses. One may approximate the sign polynomial to error of order $`\epsilon^2`$ so that leakage amplitude is of order $`\epsilon`$. Finite gate-set synthesis of the rotations must be charged at the corresponding precision. This gives a polynomial in $`m`$ and $`\log(1/\epsilon)`$ for the address-register computation, in addition to the physical site scan. The batch rate theorem allows a general joint quantum decoder and gives no comparable circuit bound for it. [Gilyén, Su, Low and Wiebe](https://arxiv.org/abs/1806.01838)

The [matrix check](../verification/check_code.py) builds the emitted-site maps and their coherent recovery directly in the occupation basis. The [comparison check](../verification/compare_codes.py) repeats the spectral calculation for other perfect matchings and edge phases.
