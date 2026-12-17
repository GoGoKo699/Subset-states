# Entropy maximum: asymptotic estimates

This note records the analytical estimates underlying the peak-support calculations. It complements the [finite-ensemble identities](RESEARCH.md) and the [numerical provenance](../PROVENANCE.md). All entropies in this note use natural logarithms (nats). Divide by $`\ln 2`$ to obtain bits.

## 1. Support scale and Page gap

Let $`n`$ be even, $`N=2^n=d^2`$ and $`C=X/\sqrt{M}`$, where the binary matrix $`X`$ occupies a uniform random set of exactly $`M`$ cells. Write

```math
p=M/N,\quad q=M/d,\quad
S(C)=-\mathrm{tr}(CC^{\mathsf T}\ln(CC^{\mathsf T})),
\quad \bar S_M=\mathbb E S(C).
```

With $`H_j`$ the harmonic numbers, set $`S_{\rm P}=H_N-H_d-(d-1)/(2d)=\ln d-1/2+O(d^{-2})`$. This is the complex Haar Page mean. Define

```math
q_0=\sqrt{\frac{2d}{3\ln d}},\qquad M_0=dq_0,\qquad a_d=\frac{2}{3q_0}.
```

**Analytical results.** As $`d\to\infty`$, every maximizing integer $`M_*`$ of the mean entropy satisfies

```math
\frac{M_*}{M_0}\to1,\qquad
M_0=\frac{2N^{3/4}}{\sqrt{3\ln N}},\qquad
\frac{S_{\rm P}-\bar S_{M_*}}{a_d}\to1,\qquad a_d=\sqrt{\frac{\ln N}{3\sqrt N}}.
```

Uniformly when $`x=M/M_0`$ belongs to a fixed compact subinterval of the positive real line, the scaled deficit converges to

```math
\frac{S_{\rm P}-\bar S_M}{a_d}\ \longrightarrow\ \Phi(x)=\frac{x+x^{-1}}2
```

in the sense that the difference tends uniformly to zero. For arbitrary sequences of support sizes the exact asymptotic criterion is

```math
\bar S_M-S_{\rm P}\to0\quad\Longleftrightarrow\quad
\frac{M}{\sqrt N}\to\infty,\quad \frac{M\ln N}{N}\to0.
```

For fixed $`b>1`$, the smallest and largest sizes with $`\bar S_{M_*}-\bar S_M\le(b-1)a_d`$, divided by $`M_0`$, approach $`b-\sqrt{b^2-1}`$ and $`b+\sqrt{b^2-1}`$, respectively. These are limiting endpoints, without any assumption of finite-size unimodality or unique maximization.

## 2. Separating and centring the support

Let $`e=d^{-1/2}(1,\ldots,1)^{\mathsf T}`$, $`P=ee^{\mathsf T}`$, $`Q=I-P`$ and $`J=dP`$. For an interior support size,

```math
Y=\frac{X-pJ}{\sqrt{M(1-p)}},\qquad C=\sqrt p\,P+\sqrt{1-p}\,Y.
```

Here $`p`$ equals the squared overlap with the uniform product state. It need not equal the largest squared Schmidt coefficient. The matrix $`Y`$ has zero entry sum and Frobenius norm one.

For any real matrix $`V`$ define $`F(V)=\mathrm{tr}(VV^{\mathsf T}\ln(dVV^{\mathsf T}))`$, with the zero singular-value contribution defined by continuity. A useful perturbation inequality, uniform on the Frobenius ball of radius $`2d`$, is

<a id="perturbation"></a>
```math
\begin{aligned}
F(V+Z)-F(V)&=\langle D(V),Z\rangle_F+
O(d^{-2}+\ln d\,\|Z\|_F^2),\\
\|D(V)\|_F&=O(\ln d\,\|V\|_F).
\end{aligned}
```

Both endpoints must belong to this ball. Obtain the linear form from the smooth singular-value sum with summand $`g(t)=t^2\ln(dt^2+d^{-2})`$. The original sum differs by at most $`d^{-2}`$ because each increment is bounded by $`d^{-3}`$. On the ball, $`|g'(t)|=O(|t|\ln d)`$ and $`|g''(t)|=O(\ln d)`$. Applying scalar Taylor to the eigenvalues of the symmetric dilation of each endpoint, weighted by squared eigenvector overlaps, bounds the trace remainder by half the supremum of $`|g''|`$ times the squared Frobenius displacement of the dilation. The dilation doubles both trace and squared norm. This establishes the estimate even at zero singular values.

The reflection $`Q-P`$ fixes $`QYQ`$ and $`P`$ under simultaneous conjugation and negates $`Z=PYQ+QYP`$. Averaging the perturbation estimate for the two signs cancels the first derivative. In particular,

```math
\mathbb E\|Z\|_F^2=\frac{2}{d+1}.
```

To see this, exchangeability gives $`\mathbb E Y_a^2=1/N`$ and $`\mathbb E Y_aY_b=-1/[N(N-1)]`$ for distinct cells, while $`PYP=0`$. Sum over each row and column. The exact block sum for $`C_0=\sqrt p P+\sqrt{1-p}QYQ`$ is

```math
F(C_0)=p\ln(dp)+(1-p)F(QYQ)
 +(1-p)\|QYQ\|_F^2\ln(1-p).
```

Since $`\|QYQ\|_F^2=1-\|Z\|_F^2`$, this and the reflection imply, uniformly over interior sizes,

<a id="separation"></a>
```math
\mathbb E|S(C)-h(p)-(1-p)S(Y)|=O(\ln d/d),
\quad h(p)=-p\ln p-(1-p)\ln(1-p).
```

The mean absolute error estimate avoids treating the uniform component and the centred component as exactly disjoint Schmidt blocks.

## 3. Random matrix estimate and fixed-cardinality transfer

For independent Bernoulli entries $`B_{ij}`$ with mean $`p`$, define $`\kappa=dp(1-p)`$ and $`W=(B-pJ)/\sqrt\kappa`$. Its entries have variance $`1/d`$. Use the scalar spectral statistic

```math
L_d(p)=d^{-1}\mathbb E\mathrm{tr}(WW^{\mathsf T}\ln(WW^{\mathsf T})).
```

Couple the Bernoulli and fixed-cardinality matrices using the first $`K`$ and $`M`$ entries of the same uniform ordering, with independent $`K\sim\mathrm{Bin}(N,p)`$. By complement symmetry it suffices to consider $`p\le1/2`$. The difference $`Z=W/\sqrt d-Y`$ then has $`\mathbb E\|Z\|_F^2\le(d\kappa)^{-1/2}`$. Conditional on $`X,K`$, changed entries are uniform within either the occupied or unoccupied pool, so $`\mathbb E\|\mathbb E[Z\mid X,K]\|_F\le M^{-1/2}`$. Applying the perturbation bound to $`Y`$ uses this conditional mean in the linear term and the unconditional squared norm in the remainder. Hence

```math
|\ln d-\mathbb E S(Y)-L_d(p)|=O\left(\frac{\ln d}{\sqrt{d\kappa}}\right).
```

The dimension and sparsity estimate needed for entropy is, uniformly for $`\kappa\ge1`$,

<a id="spectral-correction"></a>
```math
\left|\kappa(L_d(p)-1/2)-1/3\right|
=O\left(\kappa^{-1/2}+\sqrt{\kappa/d}\right).
```

The coefficient agrees with the square case of [Noiry's sparse Wishart moment expansion](https://doi.org/10.30757/ALEA.v15-34). The aspect-ratio-one correction to the deterministic resolvent polynomial in [Hwang, Lee and Schnelli](https://arxiv.org/abs/1806.03186) gives the same first-order transform. Applying a fixed-degree moment expansion directly to $`x\ln x`$ would require additional control near zero. The following integral estimates supply that control at finite $`d`$.

For $`u>0`$, use $`G=u(uI+WW^{\mathsf T})^{-1}`$, $`H=u(uI+W^{\mathsf T}W)^{-1}`$, $`R=\mathrm{tr}G/d=\mathrm{tr}H/d`$ and $`m=\mathbb E R`$. The square Marchenko–Pastur transform $`r`$ solves $`r^2+ur=u`$ with $`0<r<1`$. Integrating the representation $`x\ln x=\int_0^\infty [x/(1+u)-x/(x+u)]\,du`$ gives $`L_d(p)-1/2=\int_0^\infty(m-r)\,du`$.

Remove row $`w^{\mathsf T}`$ of index $`i`$. Define $`H_i`$ by replacing $`W`$ with the deleted-row matrix in $`H`$, and let $`\mu=\mathrm{tr}H_i/d`$, $`\xi=w^{\mathsf T}H_iw`$, $`s=G_{ii}`$. The Schur complement and conditional mean give $`s=u/(u+\xi)`$ and $`\mathbb E(\xi\mid H_i)=\mu`$. Row exchangeability yields the exact identity

```math
(m-r)(m+r+u)=
\underbrace{\mathbb E\frac{s(\xi-\mu)^2}{u+\mu}}_{\delta}
-\mathrm{Var}(R)-\mathbb E[s(\mu-R)].
```

Set $`\ell=\min(1,u^{-1})`$ and $`b(u)=\min(u^{-1/2},u^{-2})`$. The rank-one update gives $`0\le\mu-R\le\min(1,\|w\|^2/u)/d`$. The Efron–Stein bound then gives $`\mathrm{Var}(R)=O(\ell^2/d)`$ whenever $`\kappa`$ is bounded below by a positive constant. Decompose $`\xi-\mu=A+B'`$ into the diagonal sum $`A=\sum_j (H_i)_{jj}(w_j^2-1/d)`$ and the off-diagonal sum $`B'`$. Their conditional variances are

```math
\mathbb E_i A^2=\frac{1-4\kappa/d}{d\kappa}
\sum_j(H_i)_{jj}^2\le\frac{\mu}{\kappa},\qquad
\mathbb E_i(B')^2\le\frac{2\mu}{d}.
```

They have zero conditional covariance. These bounds give $`\delta=O(\ell/\kappa)`$ and $`-O(b(u)/d)\le m-r\le O(b(u)/\kappa)`$. The one-sided orders are useful when the row occupancy stays bounded.

For the finer estimate set $`T=\|\mu-r\|_2`$ and $`D_2=\|s-r\|_2`$ (probability norms). The preceding bounds yield $`T=O(d^{-1/2}+b(u)/\kappa)`$ and $`D_2=O((\sqrt{\mathbb E\mu/\kappa}+T)/(u+r))`$. Three substitutions evaluate the main term.

- Replacing $`(\xi-\mu)^2`$ by $`A^2`$ in $`\kappa\delta`$ costs $`O(\ell\sqrt{\kappa/d})`$ by conditional Cauchy–Schwarz.
- For $`u\ge1/\kappa`$, the fourth-moment bound $`\mathbb E_i A^4=O(\mu^2/\kappa^2+\mu/\kappa^3)`$ bounds the probability norm $`\|\kappa A^2/(u+\mu)\|_2=O(\ell)`$. Replace $`s/(u+\mu)`$ by $`1-r`$ using the identity $`s-(1-r)(u+\mu)=s-r+(1-r)(r-\mu)`$. The cost is $`O(\ell(D_2+T))`$.
- The trace of $`H_i-H`$ is at most one and the difference is positive. Thus the sums of squared diagonal entries differ by at most two. Transposition symmetry gives $`\kappa\mathbb E A^2=r^2+O(D_2+d^{-1}+\kappa/d)`$.

Inserting the substitutions in the row identity produces the integrated correction, using

```math
f(u)=\frac{r^2(1-r)}{2r+u},\qquad
|\kappa(m-r)-f(u)|=
O(b(u)(\sqrt{\kappa/d}+D_2+T)+|m-r|)
```

for $`u\ge1/\kappa`$. On $`[1/\kappa,1]`$, $`\mathbb E\mu=O(\sqrt u)`$, so $`D_2=O(\kappa^{-1/2}u^{-1/4}+(du)^{-1/2}+(\kappa u)^{-1})`$. On $`[1,\infty)`$, $`D_2+T=O(\kappa^{-1/2})`$. Below $`1/\kappa`$ the integrable bound $`b(u)`$ controls both $`\kappa(m-r)`$ and $`f`$. Integration gives an error $`O(\kappa^{-1/2}+\sqrt{\kappa/d})`$ since $`\ln\kappa=O(\sqrt\kappa)`$. Finally, $`u=r^2/(1-r)`$ gives $`f(u)\,du=r^2\,dr`$, whose integral equals $`1/3`$. This establishes the spectral correction without needing eigenvalue-by-eigenvalue estimates.

## 4. Optimization and numerical interpretation

Combine the separation, transfer and spectral estimates. For $`p\le1/2`$ and $`\kappa\ge1`$ the result is

<a id="entropy-prediction"></a>
```math
\begin{aligned}
\ln d-\bar S_M-\tfrac12
&=g_d(q)+O(\mathcal E_d(q)),\\
g_d(q)&=\frac1{3q}+\frac qd(\ln q-\tfrac32),\\
\mathcal E_d(q)&=p^2+q^{-3/2}+\frac{\ln d}{\sqrt{dq}} .
\end{aligned}
```

The mixing entropy $`h(p)`$ removes part of the product-mode cost $`p\ln d`$, leaving the logarithm of $`q`$. The positive sparse penalty and increasing product-mode penalty compete at $`q_0`$. Their normalized leading sum is $`\Phi`$.

Global confinement requires more than expansion at $`q_0`$. For $`q\to\infty`$, the coarser entropy estimate is $`\bar S_M=h(p)+(1-p)(\ln d-1/2)+o(1)`$, extending to near-full support by the separation bound. This excludes subsequences with $`p`$ bounded away from zero. For $`q\le1/2`$ the rank bound gives a deficit of at least $`\ln2`$ relative to $`\ln d`$. For $`1/2\le q\le Q`$ with fixed $`Q`$, a removed Bernoulli row is empty with probability bounded below. Independently, with probability at least one half, the deleted-row covariance has normalized trace at most two, which gives $`\mu\ge1/3`$ on $`1\le u\le2`$. The empty row gives $`\xi\le p/(1-p)=o(1)`$. On the joint event, the positive term $`\delta`$ in the row identity has a uniform positive lower bound. The two subtractive terms are $`O(d^{-1})`$ there, and the negative part of $`m-r`$ integrates to $`O(d^{-1})`$ elsewhere. Thus the deficit relative to the Page mean stays positive in this bounded-occupancy range.

Only $`q\to\infty,\ p\to0`$ remains for near-Page maximizers. Here the preceding expansion gives $`S_{\rm P}-\bar S_M\sim 1/(3q)+p\ln q`$. This proves the Page criterion and excludes $`q/q_0\to0`$ and $`q/q_0\to\infty`$ at the peak. The unique minimum of the limiting profile gives the scale and its two level-set roots give the width.

A finite-dimension prediction uses the strictly convex $`g_d`$ in place of its leading form. Its minimizer solves

```math
\bar q^2(\ln\bar q-\tfrac12)=d/3,\qquad
\bar q=\sqrt{\frac{2d}{3W_0(2d/(3e))}}.
```

Here $`W_0`$ is the principal Lambert function, and the predicted support is the closest integer to $`d\bar q`$. On the localized scale, $`\mathcal E_d=O(q_0^{-3/2}\sqrt{\ln d})`$ and $`g_d''(q)=2/(3q^3)+1/(dq)`$ is bounded above and below by constant multiples of $`q_0^{-3}`$. Comparison with the rounded minimizer thus yields $`M_*/(d\bar q)=1+O((\ln d/q_0)^{1/4})`$ and $`S_{\rm P}-\bar S_{M_*}=2/(3\bar q)-\bar q/d+O(q_0^{-3/2}\sqrt{\ln d})`$. This predicts the location asymptotically, with no exact maximizer certificate at a particular finite dimension. In contrast, the exact mean purity is minimized at $`2^{-1/3}N^{2/3}+O(1)`$ as derived in the [finite-ensemble notes](RESEARCH.md). Minimizing mean purity and maximizing mean entropy therefore lead to parametrically different support sizes.

For interpreting simulation output define $`c=\kappa(\ln d-S(Y)-1/2)`$ for an individual sample and $`R_{\rm sep}=h(p)+(1-p)S(Y)-S(C)`$. An exact finite-size identity in nats decomposes the difference between the prediction and observation into

```math
\ln d-\tfrac12-g_d(q)-S(C)=R_{\rm sep}
+\frac{c-1/3}{q}+p+(1-p)\ln(1-p).
```

Taking sample means preserves this identity. The first term is the error introduced by the separated spectra, the second measures the centred spectral correction, and the last is the remainder of the mixing entropy expansion.

## 5. Random support trajectories

Let $`A_M`$ be the first $`M`$ labels of one uniformly random ordering, and write $`S_{M,c}`$ for the entropy on cut $`c`$. For any fixed $`B>0`$ the event

```math
|S_{M,c}-\bar S_M|\le K_B(\ln d)^2/\sqrt M
\quad\text{for all sizes and balanced cuts}
```

has probability at least $`1-d^{-B}`$ for a suitable constant $`K_B`$.

To verify the tail bound, swap a uniformly chosen occupied cell with a uniformly chosen empty one. The martingale variance decomposition after revealing the smaller of the occupied and empty sets, of size $`l=\min(M,N-M)`$, gives $`\mathrm{Var}(f(A))\le(l/2)\mathbb E(f(A')-f(A))^2`$ for the uniform fixed-size ensemble. Each reveal may be coupled to another reveal by transposition, yielding coincident or adjacent sets. Averaging the squared entropy increment from the matrix perturbation estimate gives $`\mathbb E[(S(A')-S(A))^2\mid A]\le v^2/l`$ with $`v=O(\ln d/\sqrt M)`$. For centred entropy $`U=S(A)-\bar S_M`$, applying the variance inequality to powers and using exchangeability implies $`\mathbb E U^{2j}\le3^j(j!)^2v^{2j}`$. Markov's inequality therefore gives $`\mathbb P(|U|>e\sqrt3 jv)\le e^{-2j}`$. Choosing $`j=\lceil(B+4)\ln d/2\rceil`$ permits a union bound over $`d^2`$ sizes and at most $`d^2`$ cuts. Full support has deterministic zero entropy.

In the peak regime this error is $`o(a_d)`$. More generally it is $`o(a_d+1/q)`$ uniformly in the support size, by $`\sup_M (\ln d)^2/[\sqrt M(a_d+1/q)]\le(\ln d)^2/(2\sqrt{d a_d})`$. The same confinement argument and profile apply in probability, uniformly across balanced cuts, to the maximum entropy, maximizing support, and width along one trajectory. The statements concern random orderings. A deterministic permutation-matrix support already achieves $`\ln d`$ with $`M=d`$.
