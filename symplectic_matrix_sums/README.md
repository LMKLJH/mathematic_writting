# Additive Decompositions into Symplectic Matrices over Arbitrary Fields

**Author:** Jiahao Liang  
**Status:** Research manuscript, December 2026. Not peer-reviewed.

The manuscript studies additive decompositions of even-dimensional square matrices into symplectic matrices over arbitrary fields, including characteristic two. It contains the optimal uniform additive width, a complete two-summand criterion, constructive proofs, and deterministic arithmetic-complexity bounds. The corresponding complex-field results are credited to de la Cruz, Merino and Paras (2017) and de la Cruz and Paras (2020).

## Files

- [`symplectic_sums.tex`](symplectic_sums.tex): self-contained English LaTeX source with references.
- [`verify_f2.py`](verify_f2.py): exhaustive check of the two-summand criterion and three-summand coverage in `M_4(F_2)`.
- [`verification_results.txt`](verification_results.txt): output of the verification script.

## Build and reproduce

Use a standard TeX Live distribution with the AMS packages:

```sh
pdflatex symplectic_sums.tex
pdflatex symplectic_sums.tex
python3 verify_f2.py
```

The Python script requires only the standard library. Its finite computation is a consistency check, not a substitute for the general proofs. No Lean formalization is included in this version.

## Research methodology

This manuscript was developed through human–AI collaboration. See the declaration in the paper for the substantial contribution of ChatGPT (OpenAI) to mathematical exploration, proofs and manuscript development. The human author is responsible for the final manuscript.

No license has been selected for this draft. The author's affiliation does not imply institutional approval or endorsement of the results.
