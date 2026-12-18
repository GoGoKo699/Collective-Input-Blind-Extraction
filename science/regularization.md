# Parallel blocks and the regularized success rate

This account uses the binary-input, binary-public-output, three-record family. It extends the finite collective advantage to arbitrary block lengths, with an exact polynomial-size optimization and an analytic asymptotic upper bound. The exact regularized rate above the threshold remains open.

## The family and the block optimization

Write the two real row vectors

```math
r=(1,1,0),\qquad s=(0,1,1).
```

For a ratio parameter $`R\geq1`$, let the four rows indexed by input/output pairs $`(x,y)=(0,0),(0,1),(1,0),(1,1)`$ be

```math
P_R=\frac{1}{2(1+R)}
\begin{pmatrix}
r\\
Rs\\
Rs\\
r
\end{pmatrix}.
```

For each fixed input, its two rows sum to total probability one. The parameter $`R=4`$ gives the three-record example in the main result. A block acceptance rule is an array $`M_z\in[0,1]`$, indexed by the three accessible labels per use, with $`z\in\{1,2,3\}^n`$. All accepted outputs are left unmodified. For a tensor product $`v=v_1\otimes\cdots\otimes v_n`$ of row vectors, write $`v\cdot M=\sum_z v_zM_z`$.

Exact blindness for all inputs is equivalent to requiring that, for every tensor product of $`n`$ rows from $`\{r,s\}`$,

```math
(v_1\otimes\cdots\otimes v_n)\cdot M
  = R^{\#\{i:v_i=r\}}t.
```

Indeed, changing one input swaps its public-output row between $`r`$ and $`Rs`$; requiring equality for all public-output strings is precisely this relation. The scalar $`t=s^{\otimes n}\cdot M`$ is nonnegative. This also suffices for arbitrary quantum inputs, including inputs entangled with a reference, because the extension first dephases each input in its specified classical basis. Every public-output string then has the same unnormalized probability $`[R/(2(1+R))]^nt`$. Thus, putting $`t_n(R)`$ for the maximum feasible $`t`$ and $`p_n(R)`$ for the physical success probability,

```math
p_n(R)=\left(\frac{R}{R+1}\right)^nt_n(R).
```

In particular, the accepted public state is the uniform distribution on $`n`$ output bits times its success probability. No restriction to identical input strings is used.

### An exact polynomial-size linear program

The problem and its objective are invariant under simultaneous permutations of the copies. Averaging a feasible acceptance rule over these permutations preserves its score and exact blindness. A symmetric table can be indexed by the numbers $`a,b,c`$ of labels 1, 2, 3, respectively, with $`a+b+c=n`$. Denote the common acceptance probability by $`w_{a,b,c}`$.

Fix a product row containing $`h`$ copies of $`s`$, and hence $`n-h`$ copies of $`r`$. A compatible accessible string has label 1 only at positions of $`r`$, and label 3 only at positions of $`s`$. The remaining positions contain label 2. Exactly $`\binom{n-h}{a}\binom hc`$ compatible strings have these counts. Therefore the necessary and sufficient constraints on the symmetric table are

```math
\begin{aligned}
\sum_{a=0}^{n-h}\sum_{c=0}^h
\binom{n-h}{a}\binom hc\,
w_{a,n-a-c,c}
 &=R^{n-h}t, \qquad h=0,1,\ldots,n,\\
0&\leq w_{a,b,c}\leq1.
\end{aligned}
```

This maximization of $`t`$ is an exact LP with $`\binom{n+2}{2}`$ acceptance variables and $`n+1`$ equalities. It replaces an exponential-size table without assuming independent effects or a product success criterion.

There is also a direct implementation: process the classical records, count the three labels, and accept with the table entry for that type. The implementation requires no quantum memory. For a fixed table, the three counts require logarithmic classical storage in block length; arbitrary rational table entries can be realized with a classical random coin of the prescribed bias (or with standard exact sampling using fair random bits). No claim of optimal classical implementation cost is needed in the probabilistic task.

## Exact threshold and two-copy frontier

For one copy write its acceptance entries as $`m_1,m_2,m_3`$. The constraint is $`m_1+m_2=R(m_2+m_3)`$. Two regimes follow.

- For $`1\leq R\leq2`$, $`t_1=2/R`$, attained by $`(1,1,2/R-1)`$. For every block, the all-$`r`$ contraction contains only $`2^n`$ entries bounded by one, so $`R^nt_n\leq2^n`$. Repeating the one-copy rule attains equality. Thus $`p_n=(2/(R+1))^n`$: it tensorizes at every block length.
- For $`R\gt 2`$, the one-copy constraint gives $`m_1=(R-1)m_2+Rm_3`$ and hence $`t_1=m_2+m_3\leq1/(R-1)`$. Equality is attained at $`(1,1/(R-1),0)`$.

The two-copy problem can be solved exactly for every $`R\gt 2`$. Write its symmetric table as

```math
M=\begin{pmatrix}a&b&c\\b&d&e\\c&e&f\end{pmatrix},
\qquad a,b,c,d,e,f\in[0,1].
```

Its three row contractions are

```math
a+2b+d=R^2t,\quad b+c+d+e=Rt,\quad d+2e+f=t.
```

Subtracting one or twice the middle equality from the first yields the respective upper bounds

```math
(R^2-R)t=a+b-c-e\leq2,\qquad
(R^2-2R)t=a-d-2c-2e\leq1.
```

For $`2\lt R\leq3`$, the first bound is attained at
$`a=b=1`$, $`c=e=0`$, $`d=(3-R)/(R-1)`$, $`f=(R-2)/R`$.
For $`R\geq3`$, the second bound is attained at
$`a=1`$, $`b=1/(R-2)`$, $`c=d=e=0`$, $`f=1/[R(R-2)]`$.
The resulting exact value is

```math
t_2(R)=
\begin{cases}
2/[R(R-1)],&2\lt R\leq3,\\
1/[R(R-2)],&R\geq3.
\end{cases}
```

Consequently, every $`R\gt 2`$ is strictly collective:

```math
\frac{p_2(R)}{p_1(R)^2}=
\begin{cases}
2(R-1)/R,&2\lt R\leq3,\\
(R-1)^2/[R(R-2)],&R\geq3
\end{cases}
\gt 1.
```

The largest two-copy ratio in this family is $`4/3`$, achieved at $`R=3`$. The boundary $`R=2`$ separates all-block tensorization from strict two-block improvement.

## A finite-block upper bound from the all-r sector

For a feasible block rule, put

```math
A=R^nt.
```

The all-$`r`$ contraction says that the total acceptance weight on strings consisting only of labels 1 and 2 is $`A`$. Identify such a string with the subset $`B`$ of positions carrying label 2. Let its weight be $`u_B`$. Every weight lies in $`[0,1]`$. Replacing the row at one position $`i`$ with $`s`$ gives total weight $`A/R`$ on all strings compatible with that row pattern. It includes all all-$`r`$ strings for which $`i\in B`$. Nonnegativity therefore gives

```math
\sum_B u_B=A,
\qquad
\sum_{B\ni i}u_B\leq A/R .
```

Summing over positions yields

```math
\sum_B |B|u_B\leq nA/R.
```

Let $`A_n^\star(R)`$ be the maximum total mass of weights $`u_B\in[0,1]`$ obeying this last mean constraint. Then

```math
p_n(R)\leq\frac{A_n^\star(R)}{(R+1)^n}.
```

The relaxed maximization is a fractional packing problem with $`\binom nb`$ available subsets of size $`b`$. For any fixed mass, a minimum moment is achieved by filling the smallest subset sizes first: if some larger size has positive weight and a smaller size is not full, transfer mass to the smaller size to reduce the moment. Thus $`A_n^\star(R)`$ is computed by filling size classes $`b=0,1,\ldots,n`$ until the mean reaches $`n/R`$, using a fraction of the last class if necessary. If the full classes already have total mass $`A_0`$ and total moment $`B_0`$, and the next class $`b`$ would exceed the mean, add precisely

```math
\frac{(n/R)A_0-B_0}{b-n/R}
```

units of mass from that class. This is between zero and $`\binom nb`$ by the crossing condition; $`b\gt n/R`$ at the first crossing. For an independent upper certificate, every $`k\gt n/R`$ gives

```math
(k-n/R)A
\leq\sum_B(k-|B|)u_B
\leq\sum_{b\lt k}(k-b)\binom nb.
```

Taking $`k`$ to be the first crossing class gives exactly the fractional-packing bound. This relaxation has not been proved to be attainable by a full block acceptance rule at all lengths.

## Certified larger blocks for R = 4

The exact LP can be certified with rational arithmetic without any numerical optimizer. Here is a particularly compact explicit algorithm for constructing and checking block candidates from the relaxed optimum.

Take $`A=A_n^\star(4)`$ and initialize residuals $`D_h=A/4^h`$ for $`0\leq h\leq n`$. Use the equivalent type indexing $`w_{c,b}=w_{n-c-b,b,c}`$.

1. Process $`c=0,1,\ldots,n`$ in order. If $`D_c\lt 0`$, stop: this construction failed.
2. For each $`b=0,1,\ldots,n-c`$, allocate as much of the remaining $`D_c`$ as possible to the current class, up to $`\binom{n-c}{b}`$. Equivalently choose the smaller of one and the remaining desired mass divided by that binomial coefficient. This determines $`w_{c,b}\in[0,1]`$.
3. Subtract this entry's contributions $`\binom hc\binom{n-h}{b-h+c}w_{c,b}`$ from all residuals with $`c\leq h\leq c+b`$. For the other residuals its contribution is zero.
4. After processing each class, the residual at its own $`c`$ must vanish. After all classes, separately recompute every contraction and check the desired equality.

The [verification script](../verification/verify_regularization.py) implements this algorithm, fails explicitly on negative or unsatisfied residuals, then checks the LP equalities afresh using only integer binomial counts and rational arithmetic. It verifies that the following block sizes attain the relaxed upper bound exactly:

| Block length $`n`$ | Exact $`A_n^\star(4)=5^n p_n(4)`$ | Success base $`p_n(4)^{1/n}`$ (rounded) |
| ---: | ---: | ---: |
| 1 | $`4/3`$ | 0.266667 |
| 2 | $`2`$ | 0.282843 |
| 3 | $`4`$ | 0.317480 |
| 7 | $`152/5`$ | 0.325738 |
| 15 | $`2124`$ | 0.333304 |
| 60 | $`111277770811984`$ | 0.342876 |
| 100 | $`520669050053364668290200`$ | 0.345299 |
| 200 | $`996070193633931012638638526655774330821289878732`$ | 0.347553 |

An optional 800-copy check (run the verifier with `--large`) also attains the fractional-packing bound computed by the formula above; the table has 22,034 nonzero type entries and success base approximately 0.349805437166. The exact mass is generated by the code rather than printed here.

The large-block numbers are exact finite certificates, not fits to an asymptotic law. Each row is justified by the general analytical upper bound and the exact feasible table returned and independently checked by the script. No theorem that the greedy construction always succeeds is asserted.

## Asymptotic bounds

Product acceptance on two independent blocks proves $`p_{n+m}\geq p_np_m`$. Each $`p_n`$ is positive for finite $`R`$, because the product one-copy rule is feasible. By the superadditive form of Fekete's lemma, the success base has a limit

```math
\rho(R)=\lim_{n\to\infty}p_n(R)^{1/n}
       =\sup_{n\geq1}p_n(R)^{1/n}.
```

For ratios greater than 1 the success probability decays exponentially under this repeated-device model; at ratio 1 it is identically one. For $`R\leq2`$ the exact rate is already known, namely $`\rho(R)=2/(R+1)`$.

For $`R\gt 2`$, normalize the all-$`r`$ weights of any positive-success block to a probability law $`Q(B)=u_B/A`$. Each membership indicator has mean at most $`1/R\lt 1/2`$, and every atom has probability at most $`1/A`$. With base-two entropy and binary entropy function $`h_2`$, subadditivity and monotonicity on $`[0,1/2]`$ imply

```math
\log_2 A\leq H(Q)\leq\sum_{i=1}^n H(1_{i\in B})
\leq n h_2(1/R).
```

Consequently the rate satisfies

```math
\sqrt{p_2(R)}\leq\rho(R)
\leq\frac{2^{h_2(1/R)}}{R+1}.
```

The lower bound exceeds $`p_1(R)`$ for all $`R\gt 2`$, proving a strict asymptotic exponent advantage over independent single-copy rules. For $`R=4`$, the certified 800-copy block sharpens the bound substantially:

```math
0.3498054\lt\rho(4)\le\frac{2^{h_2(1/4)}}5\lt0.3509531 .
```

For comparison, merely repeating independent single-copy acceptance has base $`4/15\approx0.266667`$, while repeating the optimal two-copy acceptance has base $`\sqrt{2}/5\approx0.282843`$. These are exact input-blindness statements with all attempts counted. The rate comparison does not claim that a genuinely quantum detector is needed: the collective rules operate on entirely classical records.

The displayed outward decimal bounds can also be checked exactly: the lower comparison raises to the 800th power using the certified mass; the upper comparison uses the fourth power of the entropy expression.

The fractional-packing relaxation itself has an asymptotically matching entropy exponent. Its lower bound follows by filling every subset of size at most $`\lfloor n/R\rfloor`$, whose mean is at most $`n/R`$. The count has exponential base $`2^{h_2(1/R)}`$ by the elementary binomial-coefficient asymptotics at fixed $`R\gt 2`$. This establishes the exponent of the relaxation, not of the full LP. Extending all such near-optimal all-r weights to the other row constraints, or proving that the explicit greedy construction always succeeds, is the precise remaining obstacle to identifying $`\rho(R)`$ above the threshold. The finite certificates and asymptotic bounds do not rely on either unresolved assertion.
