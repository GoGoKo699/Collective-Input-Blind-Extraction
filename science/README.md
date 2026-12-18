# Scientific account

Can exact input-blind extraction through a fixed, lossy environment access channel fail tensorization under independent uses? We answer yes, locate a region of equality and quantify finite-block and regularized performance.

## 1. Model and tensorization

[Restricted-access model and tensorization](model-and-tensorization.md) gives a reference-complete channel definition and normalized Choi formulation. Independent acceptance is feasible, and joint acceptance cannot exceed either separate optimum. If either accessible-effect-to-public-Choi map is injective, the optimum is the product. The same holds after a completely positive unital projection to an injective range. Full minimal environment access is injective; classical access registers with at most two labels also tensorize, even with an arbitrary quantum partner.

## 2. Minimal counterexample

[Exact classical counterexample](classical-counterexample.md) specifies a binary-input, binary-output channel, a minimal four-dimensional environment with restricted access to three labels, and optimal joint acceptance effects for one, two, and three copies. The certificates are exact:

```math
p_1=4/15,\qquad p_2=2/25,\qquad p_3=4/125.
```

The result requires no quantum coherence in the helper register. Three accessible classical labels are necessary for a strict collective improvement.

## 3. Larger blocks and threshold

[Parallel blocks and the regularized success rate](regularization.md) extends the example to a continuous ratio parameter $`R\geq1`$. The threshold $`R=2`$ is exact: at or below it the device tensorizes for all block lengths; above it there is strict two-copy advantage. A symmetric linear program specifies arbitrary finite blocks exactly. A first-moment bound yields an analytic entropy exponent; a rational construction certifies the relaxation at specific finite lengths.

At ratio 4, the regularized base lies in a narrow interval even though its exact value remains open. Every trial counts; the probabilities concern extracting an input-independent output, not preserving or recovering the input.

## 4. Scope

[Scope and limitations](limitations.md) records the exact assumptions, boundaries and remaining questions. See also [related work](../references/RELATED_WORK.md) and the [verification instructions](../verification/README.md).
