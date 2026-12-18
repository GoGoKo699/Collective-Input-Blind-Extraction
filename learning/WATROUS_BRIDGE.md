# From quantum instruments to collective input-blind extraction

## Selected source

John Watrous, *The Theory of Quantum Information*, Cambridge University Press (2018). The [author's manuscript page](https://jhwatrous.github.io/books-and-courses.html) supplies the text for personal study. The links below identify the relevant sections of that one source; the author-hosted chapters were inspected on 18 December 2026. No separate textbook reading is required before following this bridge.

| Source | Use in this project |
| --- | --- |
| [Chapter 1](https://jhwatrous.github.io/TQI.1.pdf), §§1.1.1–1.1.2 | Linear spaces, operators, tensor products, matrix units, adjoints, positivity and trace. |
| Chapter 1, §§1.2.1–1.2.3 | Convex sets, probability and semidefinite optimization; finite classical cases become linear programs. |
| [Chapter 2](https://jhwatrous.github.io/TQI.2.pdf), §§2.1.1–2.1.3 | Classical and quantum registers, composite systems and reduced states. |
| Chapter 2, §§2.2.1–2.2.2 | Complete positivity, channels, Choi representation (equations 2.64–2.66), Kraus and Stinespring representations (equations 2.68, 2.71), and minimal environment dimension (Choi rank). |
| Chapter 2, §2.2.3 | Replacement channels: the accepted public state in this project is a subnormalized replacement, rather than a trace-preserving channel. |
| Chapter 2, §§2.3.1–2.3.2 | Measurement effects, probabilities and quantum instruments (equations 2.258–2.262). |
| [Chapter 5](https://jhwatrous.github.io/TQI.5.pdf), §§5.1.1–5.1.2 | Shannon entropy, marginal distributions and subadditivity; needed for an exponential upper bound. |

The book supplies the common language and foundations. The fixed accessible-environment constraint, the failure of multiplicativity, the exact finite optimizations, the tensorization criterion and the project's rate bounds are developed locally in the [scientific account](../science/README.md).

## Notation and the physical task

Consider a channel with input register A and public output CB, consisting of the native classical outcome register C and quantum register B. A dilation couples A to an environment E. Rather than permitting a full measurement on E, the experiment supplies an access channel from E to an accessible register Z. Write T for the resulting extension from A to the joint public and accessible registers CB and Z. The access channel is fixed; it is not chosen again for each optimization.

A binary measurement on Z has an accepting effect M satisfying

```math
0\leq M\leq I_Z.
```

The other effect is I minus M. A rejected trial still consumed a channel use. The unnormalized accepting map from A to CB is

```math
\mathcal{S}_M(X)=\mathrm{Tr}_Z[(I_{CB}\otimes M)\mathcal{T}(X)].
```

The partial trace permits replacing the one-sided multiplication by the equivalent sandwich using the positive square root of M. This makes complete positivity transparent. The output trace is the acceptance probability for a normalized input state; when that probability is nonzero, division by it gives the public conditional state.

The requirement is stronger than keeping a particular test distribution unchanged:

```math
\mathcal{S}_M(X)=\sigma_{CB}\,\mathrm{Tr}(X),\qquad \sigma_{CB}\geq0.
```

Here the acceptance probability is p = Tr σ and the normalized accepted public state is σ/p (with σ denoting the public operator on CB). Its native outcome register C is diagonal in the prescribed basis, so the outcome blocks are positive operators on B. The identity holds for all input operators X, so it also implies that the accepting branch produces a fixed public state independent of any reference entangled with the input. For p = 0 no conditional state is defined; zero acceptance is allowed in the optimization.

In Watrous's unnormalized Choi convention, with output before input, the Choi operator of the accepting map is

```math
J(\mathcal{S}_M)=\sigma_{CB}\otimes I_A.
```

The project instead puts an isomorphic reference register R first, uses a normalized maximally entangled state, and writes the effect-to-public-Choi map as L. Reorder the tensor factors and divide by d = dim A to obtain

```math
L(M)=(I_R/d)\otimes\sigma_{CB}.
```

Both sides are linear in the unknown accepting effect and the public replacement operator. Positivity, the upper bound by identity and the Choi equality yield a semidefinite optimization for the maximum p. The optimum is not the ordinary intrinsic extraction quantity of the public channel alone: it is sensitive to which accepting effects have a realizable preimage in Z. A product of independent channel uses supplies a tensor-product extension, but the admissible joint binary effect on all accessible registers need not be a product of one-use effects.

## Worked example: binary public input and output, three accessible labels

Use the following conditional probabilities. A row gives the joint probabilities of the indicated public output y and accessible label z, given input x; the two rows for each fixed x sum to one.

| (x, y) | z=1 | z=2 | z=3 |
|---|---:|---:|---:|
| (0,0) | 1/10 | 1/10 | 0 |
| (0,1) | 0 | 4/10 | 4/10 |
| (1,0) | 0 | 4/10 | 4/10 |
| (1,1) | 1/10 | 1/10 | 0 |

A classical accepting rule has three probabilities m1, m2, m3 in the interval [0,1]. For x=0 the accepted public output y=0 occurs with probability (m1+m2)/10, while y=1 occurs with probability 4(m2+m3)/10. For x=1 the probabilities exchange roles. Exact input blindness requires

```math
m_1+m_2=4(m_2+m_3).
```

Set m1=1, m2=1/3, m3=0. Both accepted public outcomes then have probability 2/15 for each input, so the total acceptance is 4/15. The equality also gives m1=3m2+4m3. Because m1 is at most 1, m2+m3 is at most 1/3; therefore the rule is optimal.

Now store the two accessible labels from two independent calls and choose a **single** accepting probability for the pair. The following matrix is one feasible rule. Row and column order is 1, 2, 3.

```math
M=\begin{pmatrix}
1&1/2&0\\
1/2&0&0\\
0&0&1/8
\end{pmatrix}.
```

This is a table of classical acceptance probabilities, not a quantum matrix effect on the three-dimensional register. The corresponding joint effect is diagonal on the nine label pairs. Put r=(1,1,0) and s=(0,1,1). Contracting the table with rr, rs, sr and ss gives respectively 2, 1/2, 1/2 and 1/8. After multiplying by the probability weights from the conditional law, each of the four accepted public output strings has probability 1/50 for **every** input string. Acceptance is therefore 2/25, compared with 16/225 for the product of the optimal one-use rules. There is no coherent memory or entangled measurement in this example, only a correlated accepting decision on two classical records.

The [classical counterexample](../science/classical-counterexample.md) proves this two-use value optimal and exhibits the exact three-use optimum. The [structural proof](../science/model-and-tensorization.md) explains why at most two accessible classical labels cannot give such a strict gain. The example is realized by measuring a minimal environment of the corresponding classical public channel and passing the resulting information through a fixed stochastic access channel. The all-input statement then extends from the classical conditional law to arbitrary operator inputs because this realized extension annihilates the off-diagonal input matrix units.

## Where the new mathematics enters

For independent extensions, denote the one-copy effect-to-public-Choi map by L. Product effects produce product accepted maps; this yields the product lower bound. Marginalizing a blind joint accepting branch to either copy yields the matching single-use feasibility constraints but only the upper bound by the smaller one-use optimum. In particular, zero extraction on one copy remains zero jointly.

The [tensorization proof](../science/model-and-tensorization.md) identifies an additional condition under which the product bound is exact. Injectivity of either effect-to-public-Choi map allows the joint blindness equations to be converted into blindness of positive slices on the other side. One-copy bounds on these slices then control the induced accepting effect on the first side. A suitable completely positive unital projection onto an injective range extends this argument; arbitrary linear quotient representatives need not remain positive and bounded by identity.

Finally the [regularization argument](../science/regularization.md) repeats the three-use rule to obtain an exponential gain relative to repeated one-use screening. It also bounds the attainable rate by Shannon entropy. In the ternary example, the unnormalized accepted mass on records in {1,2}^n is at most the effective number of such strings whose individual coordinates have symbol 2 with probability at most 1/4. The entropy upper bound uses subadditivity, not independence of the accepted record distribution. These bounds do not determine the exact regularized rate.

## Continue

Use the [milestone map](MILESTONES.md) for the complete conceptual route. Read the exact proof statements in the [science account](../science/README.md) when a distinction matters, especially the fixed access map, all-input blindness, the actual effect constraints, and the distinction between finite block gain and the asymptotic rate.
