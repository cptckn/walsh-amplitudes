# Functions with several Walsh amplitudes: bounds and constructions

This repository contains the Python scripts accompanying the manuscript
*Functions with several Walsh amplitudes: bounds and constructions*, by
Egemen Çeken, Emek Demirci Akarsu, Tuğba Navdar Günay, Ahmet Sınak, and Oğuz Yayla.

## Manuscript

[Read the full manuscript (PDF)](manuscript.pdf)

The manuscript was submitted to the IACR Cryptology ePrint Archive on December 11, 2026, and is currently awaiting posting.

The scripts reproduce the computational checks and searches described in the
manuscript. Walsh coefficients are represented exactly as integer pairs
in Z[ω], where ω = exp(2πi/3), with ω² + ω + 1 = 0. The squared absolute value
of a + bω is a² − ab + b². No floating-point approximation is used.

## Requirements

Python 3 and NumPy (only required by `verify_s1neg.py`).

```sh
python -m pip install -r requirements.txt
```

## Reproducing the computations

Run the following scripts from the repository root. The third script is a
larger exhaustive search and takes substantially longer than the others.
The reduction to the two enumerated cases is justified in the corresponding
proposition in the manuscript; the script does not enumerate all functions
on F₃³.

### `verify_f33.py`

Verifies the example on F₃³ with three distinct nonzero Walsh amplitudes.

```sh
python verify_f33.py
```

Expected output:

```text
distinct squared amplitudes: [0, 27, 81, 243]
multiplicities: {0: 12, 27: 12, 81: 2, 243: 1}
```

### `verify_ea_p3.py`

Enumerates all 3⁹ functions F₃² → F₃ and compares the multi-plateaued
functions with the extended affine orbit of (x + 2y²)².

```sh
python verify_ea_p3.py
```

Expected output:

```text
multi-plateaued functions: 3888 profiles: {(2, 6, 1)}
EA-orbit of (x+2y^2)^2: 3888
single EA-class: True
```

### `verify_s1neg.py`

Performs the reduced exhaustive search used in the proof that negative
spectral parameters cannot occur for multi-plateaued functions on F₃³.

```sh
python verify_s1neg.py
```

Expected output:

```text
nonconstant-column configurations: {'A': 648, 'B': 7776}
functions checked: 7085880  with s1 = -1: 0
```

### `verify_f4_f5.py`

Computes the full squared Walsh amplitude distributions of the explicit
constructions F₄ and F₅ for p = 3, independently of the staircase theorem.

```sh
python verify_f4_f5.py
```

Expected output:

```text
F4: {0: 24, 27: 27, 81: 18, 243: 9, 729: 3}
F5: {0: 60, 27: 81, 81: 54, 243: 27, 729: 9, 2187: 9, 6561: 3}
```

## Citation

If you use these scripts, please cite the accompanying manuscript.
