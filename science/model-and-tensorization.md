# Restricted-access model and tensorization

## Operational task

Consider a finite-dimensional instrument with input system $`A`$ and
associated public classical--quantum channel
$`\mathcal{N}:A\to CB`$. The native outcome register $`C`$ is classical
in a prescribed basis; $`B`$ is the quantum output. Fix a minimal
Stinespring isometry $`V:A\to CBE`$ for $`\mathcal{N}`$, and a
trace-preserving completely positive (CPTP) environmental access
channel $`\mathcal{A}:E\to Z`$. The assistant can act only on $`Z`$, not
on the public output $`CB`$. The resulting extension is

```math
\mathcal{T}(X)=(\mathrm{id}_{CB}\otimes\mathcal{A})(VXV^\dagger).
```

This is a CPTP channel with public marginal $`\mathcal{N}`$.
Conversely, every finite-dimensional CPTP extension of this
public channel arises from a suitable access channel on its
minimal Stinespring environment. To see this, take an isometric
dilation of the extension $`A\to CBZF`$ and regard it as a
dilation of the public channel with environment $`ZF`$.
Stinespring minimality supplies an isometry $`U:E\to ZF`$
such that the latter dilation is $`(I_{CB}\otimes U)V`$.
Tracing out $`F`$ produces the desired access channel
$`Y\mapsto\mathrm{Tr}_F(UYU^\dagger)`$.
A binary success/failure measurement on $`Z`$ has a success effect
$`0\preceq M\preceq I_Z`$. Its unnormalized successful public
subchannel is

```math
\mathcal{S}_M(X)=\mathrm{Tr}_Z\big[(I_{CB}\otimes\sqrt M)
\mathcal{T}(X)(I_{CB}\otimes\sqrt M)\big].
```

No processing of the public output and no communication from that
output to the assistant is allowed. An arbitrary measurement
implementation with the same success effect induces the same
subchannel when the accessible system is discarded. Exact input
blindness means, for all operators $`X`$,

```math
\mathcal{S}_M(X)=\sigma_{CB}\,\mathrm{Tr}(X),
\qquad
\sigma_{CB}=\sum_a |a\rangle\langle a|_C\otimes\kappa_a,
\quad \kappa_a\succeq 0 .
```

The success probability is $`p_M=\mathrm{Tr}(\sigma_{CB})`$ on
every normalized input. This is a condition on the unnormalized
successful map, not merely on its conditional output for a
chosen ensemble. In particular, for any reference $`Q`$ and any
state $`\rho_{QA}`$, success leaves the product
$`\rho_Q\otimes\sigma_{CB}`$, with trace $`p_M`$. The failure branch is
unconstrained.

For two devices, we use independent copies of the fixed extensions
$`\mathcal{T}_1\otimes\mathcal{T}_2`$. Arbitrarily entangled inputs are
allowed. The assistant may perform any joint binary measurement on
$`Z_1Z_2`$, but still may not alter or access the public registers.
The replacement condition covers the entire joint public output
and requires its native outcome registers to be jointly diagonal in
the product classical basis.

The quantity of interest is the maximum success probability $`p_i`$
for one device and $`p_{12}`$ for two devices. Independent one-device
blind filters yield the baseline $`p_1p_2`$. A correlated acceptance
rule need not itself decompose into independent blind filters,
even when all access records are classical.

## Effect-to-public-Choi map

Let $`R`$ be a reference isomorphic to $`A`$, $`d=\dim A`$, and
$`|\Phi\rangle_{RA}=d^{-1/2}\sum_j|j\rangle_R|j\rangle_A`$.
Use the normalized Choi convention and define

```math
\Omega=(\mathrm{id}_R\otimes\mathcal{T})(|\Phi\rangle\langle\Phi|),
\qquad
L(M)=\mathrm{Tr}_Z[(I_{RCB}\otimes M)\Omega].
```

The latter formula is linear in Hermitian $`M`$ and equals the
representation with square roots when $`M\succeq0`$ by cyclicity of
the partial trace. Thus $`L(M)`$ is the Choi operator of
$`\mathcal{S}_M`$. The map $`L`$ is positive on Hermitian operators;
no complete positivity of $`L`$ is assumed. Let $`\mathcal{D}_{CB}`$
denote the real vector space of Hermitian operators that are block
diagonal in $`C`$, and let

```math
\mathcal{W}=\{(I_R/d)\otimes H: H\in\mathcal{D}_{CB}\}.
```

Then an effect is admissible precisely when $`L(M)\in\mathcal{W}`$.
Positivity of $`L(M)`$ ensures that its replacement operator is
positive. The normalized trace formula is

```math
p_M=\mathrm{Tr}(L(M))=\mathrm{Tr}(\Gamma M),
\qquad
\Gamma=\mathrm{Tr}_{RCB}(\Omega)
       =\mathrm{Tr}_{CB}\mathcal{T}(I_A/d).
```

In particular, $`\Gamma`$ is a density operator on $`Z`$; it depends
on the extension, but not on the selected effect.

The optimization is therefore the finite-dimensional SDP

```math
p=\max\{\mathrm{Tr}(\Gamma M):\ 0\preceq M\preceq I_Z,
\ L(M)\in\mathcal{W}\}.
```

It attains its maximum: the feasible effect set is closed, bounded,
and contains zero. For a product of two devices, reordering tensor
factors in the obvious way, the effect-to-Choi map is $`L_1\otimes L_2`$
on the real Hermitian tensor product, the objective is
$`\mathrm{Tr}[(\Gamma_1\otimes\Gamma_2)M]`$, and the linear
constraint is $`(L_1\otimes L_2)(M)\in\mathcal{W}_1\otimes\mathcal{W}_2`$.
This last equivalence uses the exact product reference identity and
the real space of Hermitian operators block diagonal in both native
outcome registers. It does not assume a product replacement state.

## Universal bounds and zero-probability nonactivation

**Theorem 1.** For arbitrary independent finite-dimensional fixed
extensions,

```math
p_1p_2\le p_{12}\le\min(p_1,p_2).
```

**Proof.** If $`M_1,M_2`$ are one-device optimal effects then
$`M_1\otimes M_2`$ is feasible and attains $`p_1p_2`$.

For the converse, let $`M`$ be any feasible joint effect. Fix the
second input to $`I_{A_2}/d_2`$ and trace out its public output.
The induced first-device effect is

```math
N_1=\mathrm{Tr}_{Z_2}[(I_{Z_1}\otimes\sqrt{\Gamma_2})
M(I_{Z_1}\otimes\sqrt{\Gamma_2})].
```

The map on joint effects defined by this partial contraction is
positive and unital, because $`\Gamma_2`$ has unit trace. Consequently,
$`0\preceq N_1\preceq I_{Z_1}`$. The first successful public
subchannel replaces every input by the marginal of the joint
replacement operator on $`C_1B_1`$; this proves its admissibility,
with the same trace (success probability) as the joint map.
Equivalently, $`L_1(N_1)`$ is obtained from the joint Choi by tracing
over the second reference and public system. Therefore the joint
success is at most $`p_1`$. Reversing the roles gives the second
bound. $`\square`$

Thus there is no zero-to-positive activation under independent
extensions. Any strict collective advantage must instead be a
failure of multiplicativity for positive one-device optima.
If either one-device optimum equals zero or one, the two bounds
already coincide.

## A sufficient tensorization condition

**Theorem 2.** If the effect-to-public-Choi map of either device
is injective on the real space of Hermitian operators, then

```math
p_{12}=p_1p_2 .
```

More generally, it suffices that for one device there exists a
completely positive unital linear map $`\mathcal{P}`$ on its
accessible effects satisfying $`L\circ\mathcal{P}=L`$, with
$`L`$ injective on the image of $`\mathcal{P}`$. Such a map is necessarily
a projection: $`\mathcal{P}^2=\mathcal{P}`$ follows from injectivity on
its image and $`L\circ\mathcal{P}^2=L\circ\mathcal{P}`$.
No algebra structure on the image is presumed.

**Proof.** Suppose the condition holds for device 1.
For injective $`L_1`$ take $`\mathcal{P}=\mathrm{id}`$.
For the general case, replace an arbitrary feasible joint effect
$`M`$ by $`M'=(\mathcal{P}\otimes\mathrm{id})(M)`$.
Complete positivity and unitality preserve the effect interval.
The joint Choi and success probability are unchanged because
$`L_1\circ\mathcal{P}=L_1`$. Accordingly, we need only analyze
effects in $`\mathrm{im}(\mathcal{P})\otimes\mathrm{Herm}(Z_2)`$.

For every density operator $`\tau`$ on $`Z_1`$, let

```math
N_2(\tau)=\mathrm{Tr}_{Z_1}[(\sqrt\tau\otimes I_{Z_2})
M'(\sqrt\tau\otimes I_{Z_2})].
```

This is an effect on $`Z_2`$. The functional
$`H\mapsto\mathrm{Tr}(\tau H)`$ on $`\mathrm{im}(\mathcal{P})`$
factors through $`L_1`$ since $`L_1`$ is injective there: it is
$`\ell_\tau\circ L_1`$ for a real linear functional $`\ell_\tau`$ on
the image of that restricted linear map, extended arbitrarily
to all public Hermitian Choi operators. The extension need not
be positive. Using linearity of the tensor-product Choi map,

```math
L_2(N_2(\tau))
=(\ell_\tau\otimes\mathrm{id})
  [(L_1\otimes L_2)(M')]
\in\mathcal{W}_2 .
```

Thus $`N_2(\tau)`$ is admissible for every $`\tau`$. Now set

```math
N_1=\mathrm{Tr}_{Z_2}[(I_{Z_1}\otimes\sqrt{\Gamma_2})
M'(I_{Z_1}\otimes\sqrt{\Gamma_2})].
```

For every density operator $`\tau`$ on $`Z_1`$,

```math
\mathrm{Tr}(\tau N_1)
=\mathrm{Tr}(\Gamma_2N_2(\tau))\le p_2 .
```

It follows from the variational characterization of the largest
eigenvalue of $`N_1`$ that $`0\preceq N_1\preceq p_2 I_{Z_1}`$.
By the marginal argument in Theorem 1, $`L_1(N_1)\in\mathcal{W}_1`$.
If $`p_2=0`$, Theorem 1 already gives zero joint success.
Otherwise $`N_1/p_2`$ is an admissible one-device effect. Therefore

```math
\mathrm{Tr}[(\Gamma_1\otimes\Gamma_2)M']
=\mathrm{Tr}(\Gamma_1 N_1)\le p_1p_2 .
```

The product strategy gives equality. $`\square`$

Only one factor must satisfy the sufficient condition; the other
may have a large kernel and a quantum accessible system. The proof
uses no claim about efficient inversion of $`L_1`$. It is an
exact-blindness result, not a stability claim for approximate
blindness or a bound uniform in the conditioning of $`L_1`$.
It also shows that a strict advantage requires failure of this
condition on both factors, but does not claim that failure of the
condition is sufficient for a strict advantage.

### Full environmental access

For a minimal Stinespring dilation and unrestricted access
$`\mathcal{A}=\mathrm{id}_E`$, the Choi map is injective.
Indeed, write $`V=\sum_i K_i\otimes|i\rangle_E`$ with linearly
independent minimal Kraus operators $`K_i`$. If the columns of
$`W`$ are the normalized vectorizations
$`(I_R\otimes K_i)|\Phi\rangle`$, then

```math
L(M)=W M^{\mathrm T}W^\dagger .
```

The matrix $`W`$ has full column rank. Hence the linear map
$`M\mapsto L(M)`$ is injective, as one sees by multiplying by a
left inverse of $`W`$ and its adjoint. This recovers full-access
multiplicativity as a special case and also treats compositions
in which only one factor has full minimal environmental access.
The full-access result itself is known; the restricted-access
criterion specifies when that product argument extends.

## Classical accessible alphabet: a sharp threshold

Suppose the accessible register $`Z`$ is classical in a fixed
basis and the joint extension is block diagonal in that basis.
Then $`L`$ depends only on the diagonal entries of its argument.
The deletion of off-diagonal entries is a completely positive
unital projection $`\mathcal{P}`$ leaving $`L`$ unchanged.

If the classical accessible alphabet has one or two labels, there
are only two possible cases (apart from the impossible rank-zero
case):

- The map on the diagonal Hermitian subspace has full column
  rank. Theorem 2 applies with $`\mathcal{P}`$ the diagonal projection.
- The map has rank one. Its image is the line spanned by the
  nonzero Choi of the full public channel $`L(I_Z)`$. Every admissible
  effect maps to a nonnegative multiple of this operator. If the
  operator is in the replacement subspace, choosing $`I_Z`$ gives
  $`p=1`$. Otherwise the intersection of its line with the replacement
  subspace is zero, so $`p=0`$. Either case tensorizes by Theorem 1.

Consequently a classical access alphabet with at most two labels
in *either* independent device forbids a strict collective
advantage, even when the other device has an arbitrary quantum
access system. The three-label counterexample in the accompanying
construction attains strict advantage. Thus three is the smallest
classical alphabet size permitting a failure for repeated uses of
a single extension. This lower bound is about classical labels;
it makes no corresponding claim about the minimum dimension of
a genuinely quantum accessible system.

## Relation to existing results

The operational model follows He, Hong, Luo, Zhou, and Ying,
[*Operational Characterizations and Resource Structure of the
Interactive Weight of Quantum Instruments*](https://arxiv.org/abs/2611.07371),
arXiv:2611.07371 (2026), especially Appendix G, Eqs. (G.1)--(G.6).
Their Proposition 2 and Appendix F give full-access/intrinsic
multiplicativity; their restricted-access Appendix G gives
single-use upper and data-processing bounds; their conclusion
asks about approximate and multicopy restricted access.
The product criteria above do not assume full environmental
access.

The full-access positive quantum Doeblin coefficient is also
studied by George, Hirche, Nuradha, and Wilde,
[*Quantum Doeblin Coefficients: Interpretations and
Applications*](https://arxiv.org/abs/2503.22823).
That optimization is over intrinsic replacement subprocesses,
not over only those implementable by a fixed restricted-access
channel.

Standard product rules for semidefinite programming and
parallel quantum interactive measurements are relevant methods
and comparisons, not claims of priority for SDP product failures
in general. In Mittal and Szegedy,
[*Product Rules in Semidefinite Programming*](https://doi.org/10.1007/978-3-540-74240-1_38)
(FCT 2007), the product operation tensors the defining affine
constraints. Here the physical two-device experiment does not
require a product of local complement effects: one global binary
effect is constrained through its successful public Choi, while
the complement is constrained only by positivity. Thus the
standard product of the one-device SDP data is not automatically
the optimization defined by this experiment. For example, Molina and Watrous,
[*Hedging bets with correlated quantum
strategies*](https://arxiv.org/abs/1104.1140), optimize pass/fail
outcomes in independently administered interactive tests. The
present constraint instead forces a single accepted public
subprocess to erase *every* input dependence. In the classical
counterexample, access labels may be measured individually and
a randomized joint acceptance predicate is sufficient; the effect
need not require entanglement or quantum memory. The advantage is
over a product of separately input-blind extraction filters, not
over every scheme based on local measurements.
