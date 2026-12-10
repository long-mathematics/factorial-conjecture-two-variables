# Endpoint transport and phase-balanced collisions

Historical proof draft. The original source leaves the all-orders symbol extraction open. See the current repository manuscript for the later development. [October source conversation](https://chatgpt.com/c/6ac4b312-ff7c-83e9-bff7-d3fb8b62b425).

**The calculation closes substantial zero-endpoint and critical-endpoint cases, but it does not establish the unrestricted nonzero-arm variation lemma.** The obstacle is now precise: vanishing of the *full* local variation does not automatically imply vanishing of its diagonal logarithmic symbol.

There is nevertheless a useful theorem here. In particular, the argument below proves factorial-moment nonvanishing for every polynomial of the form
```math
\boxed{
f(x,y)
=
xyH_{D-2}(x,y)
+(x+y)^{D-2}(ux+vy)
+g(x,y),
}
```
where $D\ge2$, $H_{D-2}\ne0$ is homogeneous of degree $D-2$, $u\ne v$, and $\deg g\le D-2$. All coefficients may be complex, and the lower layers are arbitrary.

I will establish the local calculation, derive this and other consequences, and then explain exactly where the proposed unrestricted argument stops.

## 1. The correction to the proposed plan

Two parts of the plan survive examination.

First, with consistently oriented star arms, the incidence vectors satisfy
```math
\boxed{\sum_s f_s=0.}
\tag{1}
```
At every vertex over the regular center, the lifted interval path enters once and leaves once, or does not pass through the vertex. Its signed incidence therefore sums to zero. Pakovich–Muzychuk explicitly record this dependence immediately before their Theorem 2.2. Consequently, **once all nonzero-arm incidence identities are established**, the zero-arm identity follows.

Second, genuine local variation can be localized near the special fiber. But localization does not separate simultaneous contributions: Berghoff–Panzer’s globalized formula is a **sum over the pinch points**, not a statement that each summand vanishes when the total period vanishes.

There is also an important correction to my use of Pakovich–Muzychuk’s endpoint averages. Their proof of Proposition 2.4 starts with an incidence relation and averages its monodromy conjugates. Thus:

$$
\boxed{\text{Inertia averaging is downstream of the incidence relation we still need.}}
$$

It does not independently supply that relation for our parameter-dependent kernel.

The valid replacement is to extract a **particular nonzero singular coefficient** whenever it cannot cancel. That is enough for the results below.

## 2. The exact local input

Write
```math
f(rt,r(1-t))
=
P(t,r)
=
A(t)r^D+A_1(t)r^{D-1}+\cdots+A_D(t),
```
where
```math
A(t)=f_D(t,1-t),
\qquad
R(t)=\frac{A_1(t)}{DA(t)}.
```

Set
```math
I_n=\frac{\mathcal L(f^n)}{\Gamma(Dn+2)},
\qquad
K(w)=\frac1w\sum_{n\ge0}\frac{I_n}{Dn+2}w^{-n}.
```
The exact Mittag–Leffler representation is
```math
K(w)=\int_0^1 B(w,t)\,dt,
\qquad
B(w,t)=\frac1w\int_0^\infty
e^{-r}r\,E_{D,3}\!\left(\frac{P(t,r)}w\right)\,dr.
\tag{2}
```
These are the draft’s exact generating identities.

If only finitely many factorial moments are nonzero, then $K$ is a polynomial in $w^{-1}$. In particular, it is holomorphic at every nonzero $w$. Therefore, exhibiting any genuine singularity at a nonzero parameter proves
```math
\mathcal L(f^n)\ne0
\quad\text{for infinitely many }n.
\tag{3}
```

Near $w=A(t)\ne0$, radial reversion gives
```math
B(w,t)
=
b(w,t)\log(w-A(t))+h(w,t),
\tag{4}
```
with $b,h$ jointly holomorphic locally and
```math
\boxed{
b(A(t),t)=-\frac{e^{R(t)}}{DA(t)}.
}
\tag{5}
```
In particular, this diagonal coefficient never vanishes. The reversion calculation retains the arbitrary lower homogeneous layers; they enter the higher logarithmic coefficients.

For the local arguments below, the remaining contour can be kept away from the relevant fiber $A^{-1}(s)$. Its continued kernel then extends holomorphically across a disk about $s\ne0$. One can see this directly from the root-of-unity decomposition in the radial variable: away from $w=0,A(t)$, the continued Laplace terms have no local singularity.

This uses one continued contour and one actual disk about the special value. It does **not** identify two unrelated global continuations near an artificial cut.

## 3. A local noncancellation lemma

Choose a star containing all critical values of $A$ and the endpoint values, and let $\mu$ be its lifted tree path from $0$ to $1$. The polynomial-cover construction and this unique path are those used in Pakovich–Muzychuk’s constellation representation.

Call a vertex over a special value *active* when $\mu$ passes through it or ends there.

Suppose an active vertex $\tau$ lies over $s\ne0$, and write
```math
A(t)-s=a(t-\tau)^e+O((t-\tau)^{e+1}),
\qquad a\ne0.
```
Thus $e$ is its multiplicity in the fiber.

There is a local coordinate $z$ such that
```math
A(t)=s+z^e,
\qquad
t=\tau+\lambda z+O(z^2),
\qquad \lambda\ne0.
\tag{6}
```

### Interior critical vertices

If $\tau$ is an interior vertex of $\mu$, the path enters and leaves on two distinct local branches. With
```math
\zeta=e^{2\pi i/e},
```
their leading inverse expansions are
```math
t_p(s+u)=\tau+\lambda\zeta^p u^{1/e}+O(u^{2/e}),
```
```math
t_q(s+u)=\tau+\lambda\zeta^q u^{1/e}+O(u^{2/e}),
\qquad p\ne q.
```

After changing variables to $u=A(t)-s$, the leading logarithmic density is, up to the overall orientation,
```math
\frac{b(s,\tau)\lambda}{e}
(\zeta^p-\zeta^q)
u^{1/e-1}\log(w-s-u).
\tag{7}
```

Every factor in its coefficient is nonzero.

The elementary singular integral
```math
J_\alpha(\delta)
=
\int_0^\varepsilon u^{\alpha-1}\log(\delta-u)\,du,
\qquad 0<\alpha<1,
```
has a nonzero $(-\delta)^\alpha$ term. For example, setting $\delta=-z$ and differentiating with respect to $z$, the singular part is governed by
```math
\int_0^\infty\frac{u^{\alpha-1}}{z+u}\,du
=
\frac{\pi}{\sin(\pi\alpha)}z^{\alpha-1}.
```
Integration gives the nonzero coefficient
```math
\frac{\pi}{\alpha\sin(\pi\alpha)}z^\alpha.
```

Taking $\alpha=1/e$, (7) therefore contributes a nonzero multiple of
```math
(w-s)^{1/e}.
\tag{8}
```

The higher kernel term
```math
(w-A(t))\,b_1(w,t)\log(w-A(t))
```
starts one full power of $w-s$ later. Variations of the diagonal coefficient in $t$ also begin at higher fractional orders. Neither changes the coefficient in (8).

### Critical endpoints

At an endpoint there is only one incident branch. The factor
```math
\zeta^p-\zeta^q
```
is replaced by $\pm\zeta^p$, which is again nonzero.

Thus a critical endpoint of multiplicity $e\ge2$ contributes a nonzero $(w-s)^{1/e}$ term. A regular endpoint, $e=1$, instead contributes a nonzero
```math
(w-s)\log(w-s)
```
term.

We obtain:

> **Unique-largest-multiplicity criterion.**
> Suppose that, over some $s\ne0$, one active vertex has strictly larger fiber multiplicity than every other active vertex. Then
> ```math
> \mathcal L(f^n)\ne0
> ```
> for infinitely many $n$.
>
> In particular, the conclusion holds when there is exactly one active special vertex over $s$.

For multiplicity $e\ge2$, its fractional power $1/e$ is smaller than all competing singular exponents, so it cannot cancel. The regular-endpoint case is the usual uncancelled logarithm.

**This criterion is valid with arbitrary complex coefficients and arbitrary lower homogeneous layers.**

## 4. Zero endpoints: a complete noncollision theorem

The local criterion gives a direct solution to a broad part of the zero-value case.

> **Theorem A.**
> Let $f\in\mathbb C[x,y]$ have nonconstant projective leading polynomial $A$. Assume
> ```math
> A(0)=A(1)=0,
> \tag{9}
> ```
> and that every nonzero critical value of $A$ has at most one critical point above it. Then
> ```math
> \boxed{\mathcal L(f^n)\ne0\quad\text{for infinitely many }n.}
> ```

**Proof.** Include $0$ among the star’s terminal values.

The inverse image of the zero arm is a forest whose components correspond to the distinct roots of $A$. Each component contains precisely one point of $A^{-1}(0)$, with its incident lifts of the zero arm.

The points $0$ and $1$ are distinct roots, so they lie in different components of that forest. Consequently, the tree path $\mu$ joining them must pass through a vertex above some nonzero special value.

Such a vertex cannot be a regular preimage of that value: a regular terminal vertex is a leaf, whereas neither endpoint of $\mu$ lies over a nonzero value. Hence $\mu$ passes through a critical point $\tau$ with
```math
A(\tau)=s\ne0.
```

By hypothesis, $\tau$ is the only critical point over $s$. No regular point over $s$ can be an interior vertex of $\mu$, and neither endpoint lies over $s$. Thus $\tau$ is the unique active special vertex over $s$.

The local criterion applies. ∎

Notice what was avoided: **there was no expansion at $w=0$** and no need to control the essential expression $e^{A_1/(DA)}$ at a zero of $A$.

### Consequence for projective degree at most three

Two distinct critical points with the same value would give two distinct multiple roots of $A(t)-s$, forcing
```math
\deg A\ge4.
```
Therefore Theorem A covers every nonconstant $A$ of degree at most three satisfying (9).

In particular, it covers the genuinely noncollinear example
```math
A(t)=t(1-t)(1+it)
```
from our previous discussion.

Equivalently, for every $D\ge3$, arbitrary lower layers may be added to
```math
f_D(x,y)=xy\bigl((1+i)x+y\bigr)(x+y)^{D-3}
```
without producing a factorial-moment counterexample.

This resolves that example uniformly, not by checking finitely many moments.

## 5. Critical-value collisions can be separated arithmetically

There is a further improvement. Multiple critical points above the same nonzero value need not defeat the calculation.

For this section, first suppose the coefficients of $f$ are algebraic.

Fix a nonzero value $s$, and let $e\ge2$ be the largest multiplicity among its active critical vertices. Denote the set of those vertices by $E_s$.

For each $\tau\in E_s$, define the nonzero algebraic number
```math
\kappa_\tau
=
\lambda_\tau(\zeta^{p_\tau}-\zeta^{q_\tau})
\tag{10}
```
for an interior vertex; use $\pm\lambda_\tau\zeta^{p_\tau}$ at an endpoint.

The coefficient of the smallest fractional power $(w-s)^{1/e}$ is a common nonzero factor times
```math
\boxed{
\sum_{\tau\in E_s}
\kappa_\tau
\exp\!\left(\frac{A_1(\tau)}{Ds}\right).
}
\tag{11}
```

If the numbers $A_1(\tau)$, $\tau\in E_s$, are distinct, then the exponents in (11) are distinct algebraic numbers. Lindemann–Weierstrass makes their exponentials linearly independent over $\overline{\mathbb Q}$. Since each $\kappa_\tau\ne0$, (11) cannot vanish.

This proves:

> **Theorem B.**
> Let $f\in\overline{\mathbb Q}[x,y]$, with
> ```math
> A(0)=A(1)=0.
> ```
> Suppose that, on every nonzero critical fiber of $A$, the polynomial $A_1$ takes distinct values at distinct critical points. Then
> ```math
> \mathcal L(f^n)\ne0
> ```
> for infinitely many $n$.

**Proof.** The tree argument in Theorem A still supplies an active critical vertex over some $s\ne0$. Choose the largest active multiplicity over that value. Formula (11) and Lindemann–Weierstrass prevent cancellation of its leading singular coefficient. ∎

### An explicit family with unrestricted leading polynomial

A particularly useful sufficient condition is
```math
A_1(t)=\alpha t+\beta,
\qquad \alpha\ne0.
\tag{12}
```
It separates every pair of distinct critical points, regardless of how many critical values collide.

In homogeneous coordinates this gives the family announced at the beginning:

> **Corollary.**
> Let $D\ge2$, let $H_{D-2}\ne0$ be homogeneous of degree $D-2$, and let $u\ne v$. For every $g$ of degree at most $D-2$,
> ```math
> f=xyH_{D-2}+(x+y)^{D-2}(ux+vy)+g
> ```
> has infinitely many nonzero factorial moments.

Indeed,
```math
A(t)=t(1-t)H_{D-2}(t,1-t),
\qquad
A_1(t)=ut+v(1-t),
```
so $A(0)=A(1)=0$ and $A_1$ is affine and nonconstant.

The corollary holds over $\mathbb C$, not only over $\overline{\mathbb Q}$. To see this, suppose a complex member had all sufficiently large moments zero. Those moment equations, together with the displayed structural form, are polynomial equations over $\mathbb Q$ in the coefficients. Adjoin inverses to preserve $u-v\ne0$ and one nonzero coefficient of $H_{D-2}$. The resulting proper ideal has an algebraic point by the Nullstellensatz. That algebraic member would contradict Theorem B.

Thus this family allows **arbitrary critical-value collisions in the leading polynomial**.

## 6. A direct critical-endpoint theorem

The same local calculation also treats ramified endpoints without inertia averaging.

> **Theorem C.**
> Suppose that, for $`a\in\{0,1\}`$,
> ```math
> A(a)\ne0,\qquad A'(a)=0,
> ```
> and $a$ is the only critical point above the value $A(a)$. Then
> ```math
> \mathcal L(f^n)\ne0
> ```
> for infinitely many $n$.

The endpoint $a$ is necessarily active. Its multiplicity $e\ge2$ gives a nonzero $(w-A(a))^{1/e}$ term. Any other active vertex above the same value can only be the other endpoint, and that endpoint is regular. Its logarithmic term is of smaller asymptotic order and cannot cancel the fractional term.

For example,
```math
A(t)=1+t^2+it^3
```
has critical points
```math
0,\qquad \frac{2i}{3},
```
with respective critical values
```math
1,\qquad \frac{23}{27}.
```
The critical endpoint $0$ therefore satisfies Theorem C. Arbitrary lower homogeneous layers are again permitted.

These results show that neither “zero endpoint” nor “critical endpoint” is, by itself, the obstruction. The difficult cases require **colliding active contributions that survive the leading-coefficient tests**.

## 7. Why the unrestricted symbol-extraction step still fails

The distinction between the complete logarithmic coefficient and its diagonal restriction is essential:
```math
b(w,t)
=
b_0(t)+(w-A(t))b_1(w,t)+\cdots,
\qquad
b_0(t)=-\frac{e^{R(t)}}{DA(t)}.
\tag{13}
```

A local variation involves integrals of the complete function $b(w,t)$. It is not generally an integral of $b_0$ alone.

Here is an exact model demonstrating the problem, even with exponential diagonal data.

Put
```math
F(\delta)
=
\sum_{n\ge0}\frac{\delta^n}{n!(2n+1)}
=
\int_0^1e^{\delta y^2}\,dy,
```
and define the entire function
```math
h(\delta)=\frac{3}{2\delta}\bigl(1-F(\delta)\bigr),
```
where the apparent singularity at $0$ is removable.

Consider two local Morse contributions with coefficients
```math
b^{(1)}(\delta,z)=1,
```
```math
b^{(2)}(\delta,z)
=
e^{z^2}+(\delta-z^2)h(\delta).
\tag{14}
```
Their diagonal restrictions are different:
```math
b^{(1)}(z^2,z)=1,
\qquad
b^{(2)}(z^2,z)=e^{z^2}.
\tag{15}
```

Nevertheless, their complete vanishing-arc integrals agree identically:
```math
\begin{aligned}
\int_{-\sqrt\delta}^{\sqrt\delta}
b^{(2)}(\delta,z)\,dz
&=
2\sqrt\delta\,F(\delta)
+\frac43\delta^{3/2}h(\delta)\\[0pt]
&=2\sqrt\delta\\[0pt]
&=
\int_{-\sqrt\delta}^{\sqrt\delta}
b^{(1)}(\delta,z)\,dz.
\end{aligned}
\tag{16}
```

Everything is explicit; both diagonal symbols are nonvanishing exponentials of polynomials with algebraic coefficients.

This is **not a counterexample to FC(2)**, nor have I asserted that (14) comes from a factorial Mittag–Leffler kernel. It is a counterexample to the proposed *formal inference* that local-period cancellation, holomorphy, and an exponential diagonal symbol are sufficient to force diagonal-symbol cancellation.

The actual factorial kernel has additional structure. That structure must do indispensable work in an unrestricted proof.

### The first higher factorial coefficient already matters

The dependence on lower layers is visible explicitly.

Radial reversion begins
```math
\chi(t,Y)
=
Y-R(t)
+\frac{c(t)}Y+O(Y^{-2}),
```
where
```math
c(t)=\frac{D-1}{2}R(t)^2-\frac{A_2(t)}{DA(t)}.
```
Consequently,
```math
e^{Y-\chi}\frac{\chi\chi_Y}{Y^2}
=
\frac{e^R}{Y}
+\frac{e^R(-R-c)}{Y^2}
+O(Y^{-3}).
```
Applying the Laplace logarithm calculation yields
```math
\begin{aligned}
b(w,t)
={}&-\frac{e^R}{DA}\\[0pt]
&+(w-A)\frac{e^R}{D^2A^2}
\left(
D-2-R-\frac{D-1}{2}R^2+\frac{A_2}{DA}
\right)
+O((w-A)^2).
\end{aligned}
\tag{17}
```

Thus, after leading contributions cancel, $A_2$ enters the next singular equation. Subsequent equations involve further radial coefficients.

**Extracting the first nonzero singular coefficient is legitimate. Replacing the whole hierarchy by an identity in $b_0$ is not yet justified.**

## 8. The remaining class is more sharply constrained

For an algebraic hypothetical counterexample with $A(0)=A(1)=0$, formula (11) gives a concrete necessary condition.

At every nonzero active value $s$, take the vertices of largest active multiplicity. Group them according to
```math
\rho_\tau=\frac{A_1(\tau)}{Ds}.
```
Lindemann–Weierstrass forces, separately for each common phase $\rho$,
```math
\boxed{
\sum_{\substack{\tau\in E_s\\ \rho_\tau=\rho}}
\kappa_\tau=0.
}
\tag{18}
```

Since every $\kappa_\tau\ne0$, every such group must contain at least two vertices. A surviving configuration therefore requires simultaneous agreement of the critical value, the maximal ramification order, and the penultimate-layer phase, together with exact cancellation of the corresponding inverse-branch coefficients.

Equation (18) is only the first necessary condition. Once it holds, the higher equations must be computed using the full coefficient (17) and its successors.

So the outcome is:

**The zero-endpoint case is proved when nonzero critical fibers do not collide, and also when the penultimate layer separates the colliding critical points. Isolated nonzero critical endpoints are proved as well.** These statements include the explicit complex-coefficient family above.

**The unrestricted nonzero-arm variation lemma remains unproved.** The next substantive task is an all-orders analysis of the phase-balanced collision groups in (18), using the exact radial-coefficient constraints. The missing step is not supplied by inertia averaging or relative Picard–Lefschetz localization alone.
