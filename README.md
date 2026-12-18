# Collective Input-Blind Extraction

**Can joint access to independent restricted environment records increase the probability of making the native public output completely independent of its input?**

Yes. Even a purely classical record with only three labels suffices. Two or three records can be screened jointly with a higher probability of exact input-blind extraction than independent screening.

## Model

A fixed public channel is coupled to its minimal Stinespring environment, and a fixed access channel exposes only a register $`Z`$. For each independent use, the helper receives that register. The helper chooses a binary acceptance effect on all exposed records together, without acting on the native public systems. On success the public subchannel must have the form

```math
\mathcal S(X)=\mathrm{Tr}(X)\,\kappa,\qquad \kappa\succeq0.
```

Thus both the acceptance probability $`p=\mathrm{Tr}\kappa`$ and the normalized public output are input-independent, including for an input entangled with an untouched reference. Rejected blocks also consume all their channel uses.

## Results

For a binary native input and outcome and a ternary accessible record, the exact optimal success probabilities are:

| Independent uses | Best joint effect | Best repeated one-use effect |
|---:|---:|---:|
| 1 | 4/15 | 4/15 |
| 2 | 2/25 | 16/225 |
| 3 | 4/125 | 64/3375 |

The optimal two-use effect gains a factor 9/8; the optimal three-use effect gains a factor 27/16 over repeated one-use screening. Repeating the latter construction yields an exponential relative improvement. The [exact witness and matching converses](science/classical-counterexample.md) need only correlated classical acceptance, not entangled measurement.

For arbitrary finite-dimensional independent extensions, write $`p_1,p_2,p_{12}`$ for the separate and joint optima. We prove

```math
p_1p_2\le p_{12}\le\min(p_1,p_2).
```

The lower bound is attained whenever either factor has an injective accessible-effect-to-public-Choi map, including an injective reduced range after a completely positive unital projection. In particular, at most two classical labels in either factor cannot generate strict collective advantage, even alongside a quantum factor. Full access to a minimal Stinespring environment also satisfies injectivity. The three-label example therefore attains the smallest possible classical accessible alphabet for failure of tensorization.

### Many-copy rate

The family of ternary devices has an exact threshold: all block lengths tensorize at ratios up to 2, while every ratio above 2 exhibits strict two-copy gain. A polynomial-size symmetric linear program, an analytic upper bound and exact rational finite-block certificates yield the following interval at ratio 4:

```math
0.3498054\lt\rho(4)\lt0.3509531 .
```

Here the rate is the limiting per-use success base; it is not the success probability of a single operation. Its exact value is open. See [regularization](science/regularization.md) for the precise definition and certificates.

## Reading routes

- [Scientific account](science/README.md): exact model, product theorem, counterexample, many-copy regularization and boundaries.
- [Learning route](learning/README.md): Watrous's textbook, source-to-project bridge and [30 milestones](learning/MILESTONES.md).
- [Reproducible checks](verification/README.md): exact rational feasibility and matching finite-block bounds.
- [Related work and bibliography](references/RELATED_WORK.md): relationship to input-blind extraction, positive Doeblin coefficients and SDP product rules.

Run the exact finite-block checks, including the 800-copy certificate, from the repository root:

```bash
python verification/verify.py
python verification/verify_regularization.py --large
```

## Open question

Determine the exact regularized success base for the ternary example, and characterize the lossy access maps for which strict collective improvement is possible. The [regularization account](science/regularization.md) separates proved bounds from open questions.

## Purpose and contact

This repository serves as a record of the work and a guide for the author’s self-directed learning. For discussion or potential collaboration, please contact Ruge Lin at [gogoko699@gmail.com](mailto:gogoko699@gmail.com).
