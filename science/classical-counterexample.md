# Exact classical counterexample for collective input-blind extraction

## 1. Native channel and restricted access

Let the input $`A`$ and native outcome register $`C`$ be qubits (the other native output $`B`$ is one-dimensional), and let the accessible register $`Z`$ have three orthogonal classical labels. Write $`x,y\in\{0,1\}`$ for the computational-basis input and outcome. The extracted classical channel has conditional joint law

```math
P_{xy,z}=\frac1{10}
\begin{pmatrix}
1&1&0\\
0&4&4\\
0&4&4\\
1&1&0
\end{pmatrix},
\qquad (xy)=(00,01,10,11),\quad z=1,2,3.
```

For each fixed input $`x`$, the entries over $`y,z`$ sum to one. This is realized by a native channel with Kraus operators

```math
K_{yx}=\sqrt{p(y\mid x)}\,|y\rangle\langle x|,
\qquad p(y\mid x)=\sum_zP_{xy,z}
=\begin{cases}1/5& y=x,\\4/5& y\ne x.\end{cases}
```

They obey $`\sum_{x,y}K_{yx}^{\dagger}K_{yx}=I_A`$. A Stinespring isometry is $`V=\sum_{x,y}K_{yx}\otimes |yx\rangle_E`$. The four nonzero Kraus operators are linearly independent matrix units with positive scale factors, so the native channel has Choi rank four and this environment dimension is minimal. A restricted access map measures $`E`$ in the $`|yx\rangle`$ basis, prepares $`Z`$ with probabilities $`P_{xy,z}/p(y\mid x)`$, and does not expose the measurement outcome. Its prepared distributions are $`(1/2,1/2,0)`$ when $`y=x`$ and $`(0,1/2,1/2)`$ otherwise. Thus the accessible joint channel is

```math
\mathcal T(X)=\sum_{x,y,z}P_{xy,z}\langle x|X|x\rangle\,|y\rangle\langle y|_C\otimes|z\rangle\langle z|_Z.
```

This explicitly implements restricted access; access to the full coherent Stinespring environment is not assumed.

## 2. Exact reduction for arbitrary inputs and references

For $`k`$ identical copies, let a success outcome of a collective measurement on $`Z^k`$ have effect $`0\preceq M\preceq I`$. Since the accessible state is diagonal in $`Z^k`$, only its diagonal $`m_{z_1\cdots z_k}=\langle z_1\cdots z_k|M|z_1\cdots z_k\rangle\in[0,1]`$ affects the accepted native output. Conversely, any such real vector is the diagonal of a valid effect. The accepted (unnormalized) map on **every** operator $`X`$ is

```math
\mathcal S_m(X)=\sum_{\mathbf{x},\mathbf{y}}
\langle\mathbf{x}|X|\mathbf{x}\rangle
\left(\sum_{\mathbf{z}}m_{\mathbf{z}}\prod_{i=1}^k P_{x_i y_i,z_i}\right)
|\mathbf{y}\rangle\langle\mathbf{y}|.
```

Input-blind extraction asks for $`\mathcal S_m(X)=\mathrm{Tr}(X)\,\sigma`$ with a fixed positive operator $`\sigma`$, giving the input-independent success probability $`p=\mathrm{Tr}\sigma`$. Since the output is diagonal, $`\sigma`$ is diagonal. The bracketed coefficient depends only on the bit pattern $`r_i=x_i\oplus y_i`$; for each fixed $`\mathbf{y}`$, varying $`\mathbf{x}`$ obtains every such pattern. Thus input-blindness forces **every** coefficient to equal $`p/2^k`$, and necessarily $`\sigma=p I_{C^k}/2^k`$. This also suffices for the equality of maps on arbitrary operators. By tensoring this equality with the identity on any reference $`R`$, the exact accepted joint output for arbitrary input-reference density operator $`\rho_{A^kR}`$ is

```math
(\mathcal S_m\otimes\mathrm{id}_R)(\rho_{A^kR})
=p\frac{I_{C^k}}{2^k}\otimes\rho_R.
```

Hence the condition includes coherent and entangled inputs, not merely classical test states.

Put

```math
W=\begin{pmatrix}1&1&0\\0&4&4\end{pmatrix},
\qquad \lambda=5^k p.
```

The two rows of $`W`$ are indexed by $`r=0,1`$. The exact linear program is

```math
\max\lambda\quad\text{subject to}\quad
W^{\otimes k}m=\lambda\mathbf1_{2^k},\qquad 0\le m\le1.
```

The optimal success probability is $`p_k=\lambda_k/5^k`$.

## 3. Feasible effects

One copy:

```math
M_1=\mathrm{diag}(1,1/3,0),\qquad
Wm_1=(4/3)\mathbf1_2,
\qquad p_1=4/15.
```

Two copies: the following matrix lists the diagonal acceptance numbers $`m_{ij}`$ (it is **not** the quantum effect matrix itself; the effect is diagonal on $`Z^2`$):

```math
[m_{ij}]=\frac18\begin{pmatrix}8&4&0\\4&0&0\\0&0&1\end{pmatrix},
\qquad W^{\otimes2}m_2=2\mathbf1_4,
\qquad p_2=2/25.
```

Three copies: assign the same diagonal acceptance number to every permutation of each displayed unordered type:

```math
m_{111}=m_{112}=1,\qquad m_{133}=11/48,\qquad
m_{233}=1/48,
```

and set all other types to zero. For the four row types (ordered by the number of row-1 factors), multiplication by $`W^{\otimes3}`$ gives respectively

```math
1+3=4,\qquad 4=4,\qquad
16(11/48+1/48)=4,\qquad 3\cdot64/48=4.
```

Thus $`W^{\otimes3}m_3=4\mathbf1_8`$ and $`p_3=4/125`$. All diagonal numbers are in $`[0,1]`$, so each is a legitimate effect, with complementary failure effect $`I-M_k`$.

## 4. Matching analytic upper bounds

For any row-space certificate $`q\in\mathbb R^{2^k}`$ with $`\sum_{\mathbf{r}}q_{\mathbf{r}}=1`$, let $`d=q^TW^{\otimes k}`$. For any feasible effect,

```math
\lambda=q^T(W^{\otimes k}m)=d\cdot m
\le\sum_{\mathbf{z}}\max\{d_{\mathbf{z}},0\}.
```

Choose symmetric certificates indexed by the number $`h`$ of row-1 factors. Each listed value is assigned to every individual word of Hamming weight $`h`$, not divided by its multiplicity.

| $`k`$ | $`q_h`$, $`h=0,\ldots,k`$ | positive part of $`d`$ | upper bound on $`\lambda`$ |
|---|---|---|---|
| 1 | $`(4/3,-1/3)`$ | $`d_1=4/3`$ | $`4/3`$ |
| 2 | $`(2,-1/2,0)`$ | $`d_{11}=2`$ | $`2`$ |
| 3 | $`(8/5,-1/5,0,0)`$ | $`d_{111}=8/5`$; $`d_{112}=4/5`$ for each of 3 permutations | $`4`$ |

The normalization is immediate from the binomial multiplicities: $`4/3-1/3=1`$, $`2-2/2=1`$, and $`8/5-3/5=1`$. For completeness, the full row-space coefficients by sorted label type are

| Copies | Sorted label types | Coefficient |
|---:|---|---:|
| 1 | 1 | 4/3 |
| 1 | 2 | 0 |
| 1 | 3 | −4/3 |
| 2 | 11 | 2 |
| 2 | 12, 33 | 0 |
| 2 | 13, 22, 23 | −2 |
| 3 | 111 | 8/5 |
| 3 | 112 | 4/5 |
| 3 | 113, 123, 222, 223 | −4/5 |
| 3 | 122, 133, 233, 333 | 0 |

Every nonzero positive coefficient is paired with acceptance one; every negative coefficient is paired with acceptance zero. Thus the feasible effects attain the upper bounds exactly. No LP solver, floating-point optimization, or assumption of separable measurements is needed.

## 5. Strict collective advantages

```math
\boxed{p_1=\frac4{15},\quad p_2=\frac2{25},\quad p_3=\frac4{125}.}
```

In particular,

```math
\frac{p_2}{p_1^2}=\frac98\gt 1,
\qquad \frac{p_3}{p_1p_2}=\frac32\gt 1,
\qquad \frac{p_3^2}{p_2^3}=2\gt 1.
```

The best three-copy collective acceptance strictly improves over both repeating a single-copy effect and combining the optimal two-copy effect with a one-copy effect. The per-copy success scales satisfy $`p_3^{1/3}\gt p_2^{1/2}\gt p_1`$. This example concerns exact input-blind postselection with this specified restricted access map; it does not claim the same optimum if the full dilation is accessible or if additional native-output operations are allowed.

Run the [accompanying Python script](../verification/verify.py) to exhaustively verify the primal constraints for every input and output word, effect bounds, exact row-space certificates, and the strict inequalities using rational arithmetic.
