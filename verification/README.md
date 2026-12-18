# Reproducible exact checks

From the repository root, run using Python 3.10 or newer (standard library only):

```bash
python verification/verify.py
python verification/verify_regularization.py
```

- The first program enumerates every input and output word for one, two and three copies, checks acceptance probabilities and equality, verifies exact row-space upper certificates, and calculates strict gain ratios.
- The second program evaluates the analytic first-moment packing upper bound, constructs a symmetric type table by greedy residual filling, and independently checks every contraction with integers and exact fractions. The default lengths are 1, 2, 3, 7, 15, 60, 100 and 200. Use `python verification/verify_regularization.py --large` for the additional exact 800-copy certificate and outward decimal rate bounds. Matching values certify the full linear-program optima at these lengths, not just the relaxation.

The scripts use no numerical optimizer and do not rely on floating-point feasibility. Floating-point roots are printed only for readability. Proofs of the model, general product theorem, two-copy frontier, upper bound and asymptotic rate existence appear in the [scientific account](../science/README.md). Finite checks do not establish a universal greedy theorem or identify the exact arbitrary-length rate.
