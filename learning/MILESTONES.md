# Thirty project milestones

The project requires 14 background/preliminary milestones to connect ordinary probability to a quantum instrument with restricted environment access. The 16 narrative/innovation milestones then follow the exact counterexample, the structural product theorem and the asymptotic question. Both phases build from local objects and operations to the whole scientific statement.

**Source key.** W1, W2 and W5 refer to chapters [1](https://jhwatrous.github.io/TQI.1.pdf), [2](https://jhwatrous.github.io/TQI.2.pdf) and [5](https://jhwatrous.github.io/TQI.5.pdf) of the selected anchor, John Watrous, *The Theory of Quantum Information* (2018). The [source bridge](WATROUS_BRIDGE.md) translates the notation. Project-specific results are established in the linked scientific pages, not in the anchor.

## Phase I — background and preliminaries (M01–M14)

### M01 — Conditional probability and accepted mass

- **Central question:** What changes when a classical record determines whether a trial is accepted?
- **Understanding target:** Read a conditional law for two observed outputs given one input; distinguish accepted subprobability mass from a normalized conditional output.
- **Dependencies and story role:** None; establishes the classical experiment.
- **Conceptual connection:** The ternary construction is a conditional probability table with input-dependent weights and a record-dependent acceptance rule.
- **Sources:** W1 §1.2.2; [classical counterexample](../science/classical-counterexample.md), transition table.

### M02 — Positive operators and binary effects

- **Central question:** How does a matrix specify a physically valid probabilistic yes/no decision?
- **Understanding target:** Distinguish density operators, positive effects and their complements; explain why an effect is bounded above by identity.
- **Dependencies and story role:** M01; generalizes an acceptance probability from a scalar to an operator.
- **Conceptual connection:** Cross-copy acceptance is one effect on the supplied registers; on a classical record its diagonal entries are ordinary probabilities.
- **Sources:** W1 §1.1.2; W2 §§2.1.2, 2.3.1; [model](../science/model-and-tensorization.md).

### M03 — Composite systems and partial trace

- **Central question:** What information remains when one register is discarded?
- **Understanding target:** Reason about tensor products, reduced states and discarding registers without assuming that a joint state factors.
- **Dependencies and story role:** M02; adds the distinction between joint and local information.
- **Conceptual connection:** After testing an accessible record, the model retains the public output and traces out the record.
- **Sources:** W2 §2.1.3; [model](../science/model-and-tensorization.md).

### M04 — Complete positivity and references

- **Central question:** Why must an acceptable operation remain physical even when the input is entangled with an untouched register?
- **Understanding target:** State the difference between positivity and complete positivity; understand why equality as a linear map is stronger than agreement on a selected classical ensemble.
- **Dependencies and story role:** M02–M03; establishes the reference-complete model.
- **Conceptual connection:** Exact accepted-map blindness guarantees independence of a reference, not merely independence for a chosen prior.
- **Sources:** W2 §2.2.1; [model](../science/model-and-tensorization.md), all-input condition.

### M05 — Channels, branches and instruments

- **Central question:** How can an operation produce both a random success flag and a quantum state?
- **Understanding target:** Distinguish a trace-preserving channel from a trace-nonincreasing branch and explain how the successful and failed branches form a physical instrument.
- **Dependencies and story role:** M01–M04; connects accepted mass to quantum dynamics.
- **Conceptual connection:** The optimized output is a subnormalized branch, and failures also consume channel calls.
- **Sources:** W2 §§2.2.1, 2.3.2, equations 2.258–2.262; [model](../science/model-and-tensorization.md).

### M06 — The replacement map

- **Central question:** What does it mean for a successful branch to contain no information about its input?
- **Understanding target:** Explain the difference between a fixed output for all inputs and an output fixed only after averaging over a prior; distinguish success probability from normalized accepted state.
- **Dependencies and story role:** M04–M05; defines the specific blindness target.
- **Conceptual connection:** A subnormalized replacement map is input-independent both in success probability and in its conditional public state.
- **Sources:** W2 §2.2.3; [model](../science/model-and-tensorization.md), accepted-map condition.

### M07 — Choi operators

- **Central question:** How can an equality between maps on every input operator become one matrix equality?
- **Understanding target:** Relate the images of matrix units to the unnormalized Choi operator, its positivity criterion and the Choi form of replacement; translate to the project’s normalized reference-first Choi convention.
- **Dependencies and story role:** M04–M06; introduces the exact linear constraint used for optimization.
- **Conceptual connection:** The effect-to-public-Choi map packages all input-blindness tests at once.
- **Sources:** W2 §2.2.2, equations 2.64–2.66; [model](../science/model-and-tensorization.md).

### M08 — Kraus and Stinespring descriptions

- **Central question:** How can a public channel arise from a reversible coupling to an unobserved environment?
- **Understanding target:** Connect Kraus operators to a Stinespring isometry; explain how the Choi rank controls the minimal environment dimension.
- **Dependencies and story role:** M03–M04, M07; exposes the origin of the record that is later restricted.
- **Conceptual connection:** The ternary example has a legitimate access channel applied to a minimal Stinespring environment, rather than an unrelated side signal.
- **Sources:** W2 §2.2.2, equations 2.68, 2.71; [classical counterexample](../science/classical-counterexample.md), realization.

### M09 — Restricted environment access

- **Central question:** Why is access to a processed environment different from unrestricted access to its dilation?
- **Understanding target:** Distinguish the hidden dilation, the fixed access channel and the surviving accessible register; recognize that record processing can erase which effect preimages are possible.
- **Dependencies and story role:** M05, M08; specifies the physically controlled resource.
- **Conceptual connection:** The scientific optimization is over effects on the accessible register, not arbitrary subchannels of the public channel.
- **Sources:** W2 §§2.2.1–2.2.2, 2.3; [model](../science/model-and-tensorization.md).

### M10 — Independent extensions, collective decisions

- **Central question:** When the supplied channel calls are independent, must the accepting decision factor across calls?
- **Understanding target:** Distinguish a tensor product of supplied extensions from a tensor product of accepting effects; identify the classical case as a rule on a record string.
- **Dependencies and story role:** M03, M09; introduces the operational comparison.
- **Conceptual connection:** The collective protocol does not change the individual channel calls; it only enlarges the allowed final accepting rule.
- **Sources:** W2 §§2.1.3, 2.3.1; [model](../science/model-and-tensorization.md).

### M11 — Linear information loss and kernels

- **Central question:** What happens when different effects generate the same public accepting map?
- **Understanding target:** Explain injectivity, a kernel and equivalence under a linear map; distinguish a linear representative from a physically valid positive effect.
- **Dependencies and story role:** M07, M09; introduces the linear-algebraic bottleneck.
- **Conceptual connection:** Noninjectivity can hide differences among accessible effects. The physical order interval, not just the linear image, determines feasible joint actions.
- **Sources:** W1 §1.1.2; [model](../science/model-and-tensorization.md), effect-map criterion.

### M12 — Convex feasibility and certificates

- **Central question:** What establishes that an accepting rule is best, rather than just feasible?
- **Understanding target:** Explain why maximizing a linear objective over positivity and equality constraints is a semidefinite program; in a diagonal example, distinguish a feasible table from a matching linear upper bound.
- **Dependencies and story role:** M02, M07, M11; prepares the exact optimum proofs.
- **Conceptual connection:** The finite examples supply explicit attaining tables and algebraic converses, not numerical optimization alone.
- **Sources:** W1 §§1.2.1, 1.2.3; [classical counterexample](../science/classical-counterexample.md).

### M13 — Entropy of correlated records

- **Central question:** How can per-coordinate restrictions control the effective number of possible record strings even when those records are correlated?
- **Understanding target:** Interpret Shannon entropy, binary entropy, maximum-probability bounds and subadditivity; explain why no product-distribution assumption is needed for the inequality.
- **Dependencies and story role:** M01, M03; prepares a global upper bound from local probability constraints.
- **Conceptual connection:** The regularization proof converts accepted mass and a per-coordinate symbol bound into an exponential limit.
- **Sources:** W5 §§5.1.1–5.1.2; [regularization](../science/regularization.md).

### M14 — Assemble the restricted extraction question

- **Central question:** What exactly is fixed, what is optimized, and what counts as success across one or many uses?
- **Understanding target:** Reconstruct the model using the preceding ingredients: fixed access channel, effect interval, all-input replacement identity, acceptance weight, independent use benchmark and joint decision.
- **Dependencies and story role:** M01–M13; integrates all local prerequisites into the complete operational question.
- **Conceptual connection:** It becomes meaningful to ask whether the single-use optimum multiplies, without altering the public channel or the access model.
- **Sources:** [Model](../science/model-and-tensorization.md); [source bridge](WATROUS_BRIDGE.md).

## Phase II — narrative and innovation (M15–M30)

### M15 — A single optimization for the all-input constraint

- **Central question:** Which expression must be tested to decide whether a given effect is an admissible input-blind extraction?
- **Understanding target:** Construct the effect-to-public-Choi map and explain the replacement subspace constraint, the objective and why they describe the same physical acceptance problem.
- **Dependencies and story role:** M05–M07, M12, M14; turns the whole model into the working optimization.
- **Conceptual connection:** Both the one-use and joint problems differ only in supplied tensor-product extensions and the domain of the accepting effect.
- **Sources:** [Model](../science/model-and-tensorization.md), formal optimization.

### M16 — The product benchmark

- **Central question:** Why can the product of two optimal accepting rules never be worse than the joint optimum?
- **Understanding target:** Show that the product rule is admissible, that its accepted state is a tensor product, and that its success probability multiplies.
- **Dependencies and story role:** M10, M15; establishes the benchmark all proposed gains must beat.
- **Conceptual connection:** The product lower bound follows from feasibility, not from assuming that every optimal joint rule factors.
- **Sources:** [Model](../science/model-and-tensorization.md), product lower bound.

### M17 — Marginal compression and no zero activation

- **Central question:** What can a joint protocol achieve if it is known to accept blindly?
- **Understanding target:** Explain how fixing an input and discarding the other public output induces a local accepting effect; derive the upper bound by the smaller single-use optimum and the zero-activation exclusion.
- **Dependencies and story role:** M03, M15–M16; identifies the gap in which strict gain can occur.
- **Conceptual connection:** Joint acceptance can improve the product rate but cannot create positive extraction from a zero-extraction factor.
- **Sources:** [Model](../science/model-and-tensorization.md), marginal upper bound.

### M18 — A three-label classical environment

- **Central question:** Where does the smallest strict-gain example come from physically?
- **Understanding target:** Read the four-row probability table, explain how its public channel can be dilated minimally, and reconstruct the classical access channel that supplies only three labels.
- **Dependencies and story role:** M08–M09, M14; builds the concrete instance from the general model.
- **Conceptual connection:** The accessible system is classical even though the model is a genuine quantum channel extension.
- **Sources:** [Classical counterexample](../science/classical-counterexample.md), table and physical realization.

### M19 — Two row vectors for exact blindness

- **Central question:** What replaces the all-input map identity in the classical example?
- **Understanding target:** Identify r=(1,1,0) and s=(0,1,1); explain why an accepting table must give contractions in the specified 4-to-1 ratio on every coordinate and why no off-diagonal effect component is useful.
- **Dependencies and story role:** M07, M15, M18; eliminates irrelevant degrees of freedom without weakening exact blindness.
- **Conceptual connection:** A small linear system captures the constraint for every input and all public output strings.
- **Sources:** [Classical counterexample](../science/classical-counterexample.md), row-space constraints.

### M20 — Exact one-use optimum

- **Central question:** Why is 4/15 the best one-use acceptance probability?
- **Understanding target:** Use the relation m1=3m2+4m3 and effect bounds to identify both the achieving rule and the matching upper bound.
- **Dependencies and story role:** M12, M19; solves the benchmark exactly.
- **Conceptual connection:** Only a restricted effect preimage is allowed; arbitrary public-map extraction would be a different task.
- **Sources:** [Classical counterexample](../science/classical-counterexample.md), one-use proof; [source bridge](WATROUS_BRIDGE.md), worked example.

### M21 — A correlated pair acceptance rule

- **Central question:** How does a two-record rule achieve a success probability of 2/25?
- **Understanding target:** Read the pair acceptance table; contract it with rr, rs, sr and ss; explain the independence of public outputs from both inputs upon success.
- **Dependencies and story role:** M10, M19–M20; constructs the mechanism that defeats the product benchmark.
- **Conceptual connection:** The rule is diagonal on classical label pairs, not an entangled quantum measurement.
- **Sources:** [Classical counterexample](../science/classical-counterexample.md), two-use table; [source bridge](WATROUS_BRIDGE.md).

### M22 — Exact two-use converse

- **Central question:** How do the blindness equalities prevent any other pair rule from accepting more often?
- **Understanding target:** Follow the linear identity bounding the sum of relevant contractions using individual table entries in [0,1]; connect it to the attained value and the 9/8 product ratio.
- **Dependencies and story role:** M12, M19–M21; converts a strict-gain example into an exact optimum.
- **Conceptual connection:** The proof uses all-input blindness and the actual effect bounds, rather than an assumed symmetry of all optimal rules.
- **Sources:** [Classical counterexample](../science/classical-counterexample.md), two-use upper bound.

### M23 — Exact three-use gain

- **Central question:** What does accepting triples of accessible records achieve that repeating one-use rules cannot?
- **Understanding target:** Explain symmetrization of the acceptance table, its contraction equalities, the matching three-use upper bound and the optimum 4/125.
- **Dependencies and story role:** M19–M22; develops a larger exact block and the stronger product ratio 27/16.
- **Conceptual connection:** Correlation among accepted records is compatible with independent channel uses.
- **Sources:** [Classical counterexample](../science/classical-counterexample.md), three-use proof.

### M24 — Why three classical labels are necessary

- **Central question:** Could a strict gain arise with a smaller accessible classical alphabet in the same exact model?
- **Understanding target:** Distinguish a full-rank two-column effect map from proportional columns; explain why injectivity or an already-blind public channel rules out strict gain for one or two labels.
- **Dependencies and story role:** M11, M15, M17–M23; locates the minimal mechanism.
- **Conceptual connection:** Minimality concerns the number of accessible classical labels, not a minimum quantum Hilbert-space dimension in all settings.
- **Sources:** [Model](../science/model-and-tensorization.md), classical accessible alphabet threshold and injectivity.

### M25 — Repeating a successful block

- **Central question:** Does a constant block advantage remain only a constant when the number of uses grows?
- **Understanding target:** Explain how independent repetitions of the three-use accepting rule retain all-input blindness and amplify the product advantage exponentially.
- **Dependencies and story role:** M16, M23; moves from finite examples to a sequence of protocols.
- **Conceptual connection:** The baseline is optimal separate one-use screening under the same access model; every failed attempt is counted.
- **Sources:** [Regularization](../science/regularization.md), repeated-block lower bound.

### M26 — Injectivity and positive slices

- **Central question:** What structural property makes collective extraction unable to beat the product benchmark?
- **Understanding target:** Explain why injectivity on one side allows blindness constraints for the other side to be inferred before applying the first effect map; understand how normalized positive slices produce admissible local effects and hence the product upper bound.
- **Dependencies and story role:** M11, M15–M17, M24; proves the sufficient product theorem for finite quantum records.
- **Conceptual connection:** It separates the mechanism of hidden effect degrees of freedom from merely having more than one channel use.
- **Sources:** [Model](../science/model-and-tensorization.md), injective-map tensorization.

### M27 — A physical quotient rather than an arbitrary linear inverse

- **Central question:** When can an effect map with nontrivial kernel nevertheless be treated as injective for the optimization?
- **Understanding target:** Explain why a compatible completely positive unital projection preserves admissible effects and relevant public maps, and why injectivity on its range then suffices.
- **Dependencies and story role:** M02, M11, M26; generalizes the useful structural boundary.
- **Conceptual connection:** Noninjectivity alone does not establish a collective advantage; the way in which its equivalence classes meet the positive effect interval matters.
- **Sources:** [Model](../science/model-and-tensorization.md), quotient-projection criterion.

### M28 — An entropy converse for arbitrary block length

- **Central question:** How can all-input blindness restrict collective acceptance even beyond blocks that can be solved exactly?
- **Understanding target:** Explain the wildcard contraction, the normalized accepted distribution on two of the labels, the bound on its symbol-2 marginals, and how entropy bounds its total accepted mass.
- **Dependencies and story role:** M13, M19, M25; provides a distinct asymptotic upper-bound mechanism.
- **Conceptual connection:** Correlated acceptances need not be enumerated; subadditivity controls their entropy.
- **Sources:** [Regularization](../science/regularization.md), entropy upper bound.

### M29 — A regularized acceptance rate

- **Central question:** Which limit exists, and what is currently established about it?
- **Understanding target:** Explain supermultiplicativity, the resulting regularized root rate and why the exact finite block and entropy bounds give a rigorous interval rather than the exact answer.
- **Dependencies and story role:** M16, M25, M28; combines constructive and converse asymptotic evidence.
- **Conceptual connection:** A strict finite-block violation matters at macroscopic scale even if the optimal asymptotic exponent remains unknown.
- **Sources:** [Regularization](../science/regularization.md), Fekete argument and rate bounds.

### M30 — The complete scientific distinction

- **Central question:** What has collective input-blind extraction shown about the relationship between information access and multiplicativity, and what has it not shown?
- **Understanding target:** Reconcile the fixed-access model, minimal classical counterexample, exact one-, two- and three-use values, injectivity criterion, no-zero-activation result and regularized interval; distinguish these claims from ordinary intrinsic extraction and from a quantum-measurement advantage.
- **Dependencies and story role:** M14–M29; integrates the full narrative and its boundary.
- **Conceptual connection:** The collective gain is a physical result of correlated acceptance under restricted effect access, not an assertion about arbitrary channels, adaptive access or approximate blindness.
- **Sources:** [Scientific account](../science/README.md); [model](../science/model-and-tensorization.md); [classical counterexample](../science/classical-counterexample.md); [regularization](../science/regularization.md); [limitations](../science/limitations.md).
