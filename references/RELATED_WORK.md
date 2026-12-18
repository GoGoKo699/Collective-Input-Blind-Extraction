# Related work

This project concerns the success probability of exact input-blind
extraction through a **fixed restricted environmental access channel**.
The public instrument is not altered, and the joint successful map
must replace every input, including inputs correlated with a reference.
Its dependence on the accessible environment is essential: the
intrinsic public channel alone does not encode the allowed success
effects.

## Environment-assisted input-blind extraction and Doeblin coefficients

Yongxi He, Xin Hong, Yu Luo, Xiangzhen Zhou, and Shenggang Ying,
[*Operational Characterizations and Resource Structure of the
Interactive Weight of Quantum Instruments*](https://arxiv.org/abs/2611.07371),
arXiv:2611.07371v1 (5 November 2026), establish the operational
interpretation of maximal non-interactive content through
environment-assisted input-blind extraction (Section 4,
Interpretation 4). Proposition 2 and Appendix F establish
multiplicativity of the intrinsic maximal non-interactive content.
Under full access to a minimal Stinespring environment, that content
equals the optimal extraction probability.

Their Appendix G, in particular Eqs. (G.1)--(G.6), introduces the
fixed-restricted-access model, including the unmodified public output,
the success effect on the access register, and the exact blindness
constraint. Propositions G2.1 and G2.2 give a universal upper bound
by the intrinsic quantity and an environmental access data-processing
inequality. Section 6 explicitly identifies approximate and multicopy
restricted-access extraction as questions for subsequent research.
The present model and one-device SDP follow that work; the new
conclusions concern the product of **specified access channels**:
bounds, sufficient conditions for equality, and an explicit
failure of multiplicativity with classical access. These conclusions
do not contradict intrinsic multiplicativity.

Christoph Hirche,
[*Quantum Doeblin coefficients: A simple upper bound on contraction
coefficients*](https://arxiv.org/abs/2405.00105), arXiv:2405.00105v2
(23 May 2024), develops erasure-degradability and semidefinite
formulations of quantum Doeblin coefficients. These depend on the
public channel and characterize its contraction properties. The
present extraction problem imposes an additional implementability
constraint: a replacement subprocess may be available in the
intrinsic public-channel order without its success effect being
available via the fixed restricted access.

Ian George, Christoph Hirche, Theshani Nuradha, and Mark M. Wilde,
[*Quantum Doeblin Coefficients: Interpretations and
Applications*](https://arxiv.org/abs/2503.22823), arXiv:2503.22823v3
(19 May 2026), develop several related coefficients. Definition 7,
Eq. (3.25), specifies the positive variant by optimizing a positive
replacement operator under a Choi-order constraint. Section 5.4
examines product properties of the intrinsic quantities: Proposition
21 gives submultiplicativity for the Hermitian-variable coefficient,
and Lemma 2 gives equality when positive optimizers suffice. Their
nonmultiplicativity examples for the Hermitian-variable coefficient
must not be identified with the present positive-subprocess problem.
Here success is implemented by an accessible environmental effect, not
an arbitrary Hermitian Choi-order optimizer. In particular, a joint
effect can be more effective than independent blind acceptance even
when the intrinsic positive quantity is exactly multiplicative.

## Semidefinite product rules and quantum hedging

Rajat Mittal and Mario Szegedy,
[*Product Rules in Semidefinite
Programming*](https://doi.org/10.1007/978-3-540-74240-1_38)
(FCT 2007, pp. 435--445), establish general sufficient conditions
for product optimization and study failure of these conditions.
Troy Lee and Rajat Mittal,
[*Product theorems via semidefinite
programming*](https://arxiv.org/abs/0803.4206),
arXiv:0803.4206v2 (1 May 2008), extend the product-rule framework to
additional classes of SDPs.

The SDP perspective is useful here, but the physical product
experiment permits a single joint binary effect, with its complement
constrained only to be positive, rather than requiring products of
local effects and their complements. The restricted-access Choi map
also changes under product. Consequently the canonical tensoring of
affine SDP data in general product-rule results does not by itself
establish the value of this experiment. The sufficient condition
proved here specifically uses injectivity (or a completely positive
unital reduction to an injective range) of an effect-to-public-Choi
map. Product-rule failures for general SDPs are not themselves novel.

Abel Molina and John Watrous,
[*Hedging bets with correlated quantum
strategies*](https://arxiv.org/abs/1104.1140),
arXiv:1104.1140v2 (13 April 2011), study independent interactive tests
and correlations that improve the probability of passing at least one
test. Their perfect hedging phenomenon cannot occur in the classical
variants they consider. The optimization here differs: a **single**
success event must produce an exactly input-blind joint replacement
map. The three-label classical example needs no entangled
measurement or quantum memory; its correlated acceptance event can be
implemented after reading classical access labels. The gain is over
separate one-copy input-blind acceptance, not over all local
measurements. No contradiction with the classical non-hedging
statement follows.

## Mathematical background and scope

John Watrous,
[*The Theory of Quantum Information*](https://doi.org/10.1017/9781316848142)
(Cambridge University Press, 2018), Chapter 2,
[Basic notions of quantum information](https://cs.uwaterloo.ca/~watrous/TQI/TQI.2.pdf),
especially Sections 2.2.1--2.2.2 (quantum channels, Choi, Kraus, and
Stinespring representations) and 2.3 (measurements), supplies the
background for the operational model. The author provides a
[personal-use manuscript](https://cs.uwaterloo.ca/~watrous/TQI/)
and chapter-level access; this repository neither reproduces nor
redistributes the text.

These comparisons identify the inherited model and the distinctions
from nearby results. They are not an exhaustive literature search
or an unconditional priority claim. The main claims are exact
finite-dimensional results for a specified access restriction. They
do not assert unrestricted optimality for a different physical
interface, an advantage requiring quantum coherence, or a solution
of the approximate extraction problem.
