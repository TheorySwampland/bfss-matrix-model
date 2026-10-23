# Second physical interaction coefficient

The second coefficient of the physical free-reference expansion, including all quartic and Yukawa contributions, has planar magnitude:

\[
\boxed{
|b_{2,N}(\tau)|
\le C(\tau^2+\tau)(N^2-1),
\qquad N\ge2,\quad \tau\ge\log32.
}
\tag{1}
\]

It also has a uniform boson-vacuum comparison,

\[
\boxed{
\left|
b_{2,N}(\tau)
-\frac{\tau^2}{2}\operatorname{Var}_s(A_N)
+\frac{21177}{80}\tau(N^2-1)
\right|
\le C e^{-\tau}(\tau^2+\tau)(N^2-1).
}
\tag{2}
\]

Here \(A_N\) is the actual effective fermion operator on the full fermion-singlet space, and \(\operatorname{Var}_s\) is its maximally mixed singlet variance. The constant in both estimates is independent of rank and temperature in the stated range. Equation (2) concerns this coefficient evaluated at the free reference; it is not a remainder estimate for a nonzero interacting coupling.

The [entry](../ENTRY.md) was read in full. The normalization is that of [free interaction coefficient](free-interaction-coefficient.md), and the pure fourth Yukawa contribution is treated in [uniform fourth Yukawa bound](free-yukawa-fourth-bound.md). The new mixed identity below preserves every connected subtraction. Its estimates use the [quartic holonomy mean](free-quartic-holonomy-mean.md), [connected vertex bound](free-physical-connected-vertex-bound.md), [mixed contact bound](free-mixed-yukawa-contact.md), and [free Casimir vacuum continuity](free-casimir-vacuum-continuity.md). These deductions have not undergone independent review.

## Physical coefficient

Put \(d=N^2-1\), let \(Q\) denote total bosonic occupation, and work on the simultaneous boson–fermion singlet space. Define

\[
\begin{aligned}
H_0&=Q+\frac92d,
&
C&=\sum_{I,a}a_{Ia}B_{Ia},
&
F&=\frac{C+C^\dagger}{\sqrt{2N}},\\
Y_I^a&=\frac{a_{Ia}+a_{Ia}^\dagger}{\sqrt{2N}},
&
V&=-\frac N4\sum_{I,J}\operatorname{Tr}[Y_I,Y_J]^2.
\end{aligned}
\tag{3}
\]

Thus \(V\ge0\), \([Q,C]=-C\), and the physical family is

\[
\mathcal Z_N(g,\tau)
=\operatorname{Tr}_{\mathrm{phys}}
e^{-\tau(H_0+\sqrt gF+gV)},\qquad g\ge0.
\tag{4}
\]

The coefficients used here are the actual fixed-rank right expansion

\[
\log\mathcal Z_N(g,\tau)
=\log\mathcal Z_N(0,\tau)
+b_{1,N}(\tau)g+b_{2,N}(\tau)g^2+o_N(g^2).
\tag{5}
\]

Equivalently, \(b_{2,N}\) is the fourth Taylor coefficient in \(h\) after substituting \(g=h^2\). Bosonic parity makes the trace of \(H_0+hF+h^2V\) even in \(h\).

These derivatives exist at fixed \(N,\tau>0\). In the oscillator Feynman–Kac representation, the scalar quartic factor is at most one for real \(h\), while the norm of the fermion evolution is bounded by \(\exp(c_N|h|\int|Y_s|\,ds)\). Four derivatives introduce only fixed polynomial coordinate insertions, including at most two quartic vertices. Gaussian exponential integrability dominates them locally in \(h\). The gauge projection is a Haar average of unitary insertions and does not obstruct this fixed-rank argument. The same reasoning gives two derivatives in a separate Yukawa parameter and a right derivative in a separate nonnegative quartic parameter. No rank-uniform interacting remainder is asserted.

## Ordered connected decomposition

Write \(\langle\cdot\rangle_q\) for the actual free physical expectation at \(q=e^{-\tau}\), let \(O(t)=e^{tH_0}Oe^{-tH_0}\), and set

\[
\Delta_k(\tau)=\{0<t_k<\cdots<t_1<\tau\},
\qquad v=\langle V\rangle_q.
\]

For the pure Yukawa terms, put

\[
Y_2=\int_{\Delta_2(\tau)}
\langle F(t_1)F(t_2)\rangle_q\,dt,
\qquad
Y_4=\int_{\Delta_4(\tau)}
\langle F(t_1)F(t_2)F(t_3)F(t_4)\rangle_q\,dt.
\tag{6}
\]

Their logarithmic fourth coefficient is \(a_{4,N}=Y_4-Y_2^2/2\). Define the connected quartic integral

\[
J_{VV}
=\int_{\Delta_2(\tau)}
\left[\langle V(t_1)V(t_2)\rangle_q-v^2\right]dt
\tag{7}
\]

and the mixed integral

\[
\begin{aligned}
J_{FFV}={}&
\int_{\Delta_3(\tau)}
\bigl[
\langle F(t_1)F(t_2)V(t_3)\rangle_q
+\langle F(t_1)V(t_2)F(t_3)\rangle_q\\
&\hspace{9em}
+\langle V(t_1)F(t_2)F(t_3)\rangle_q
\bigr]dt
-\tau vY_2.
\end{aligned}
\tag{8}
\]

The subtraction in (8) is exact: the disconnected quartic insertion can occupy any time in \([0,\tau]\), while the two Yukawa times remain ordered. There is no further disconnected partition because \(\langle F(t)\rangle_q=\langle F(t)V(s)\rangle_q=0\) by bosonic parity. Expansion of the logarithm now gives

\[
\boxed{
b_{2,N}=a_{4,N}+J_{VV}-J_{FFV}.
}
\tag{9}
\]

In particular, the three positions of \(V\) in (8) and their common minus sign cannot be replaced by one selected time order.

The first coefficient, for reference, is
\(b_{1,N}=-\tau v+Y_2\), with \(Y_2=\tau\langle D\rangle_q/(2N)\) and

\[
D=[C,C^\dagger],\qquad
K=[C^\dagger,[C,D]].
\]

The established exact pure Yukawa identity is

\[
a_{4,N}
=\frac{\tau^2\operatorname{Var}_q(D)-\tau\langle K\rangle_q}{8N^2}.
\tag{10}
\]

## Mixed displacement identity

Introduce the skew-adjoint displacement generator and the full contact operator

\[
T=\frac{C^\dagger-C}{\sqrt{2N}}
=-\frac1N\sum_A B_A\partial_{Y_A},
\qquad
\mathcal B_V=[T,[T,V]],
\tag{11}
\]

where \(A=(I,a)\). The generator is gauge invariant. On the Schwartz core,

\[
[T,H_0]=-F,\qquad [T,F]=-\frac DN.
\tag{12}
\]

The mixed connected coefficient has the exact form

\[
\boxed{
-J_{FFV}
=-\frac{\tau^2}{2N}\operatorname{Cov}_q(D,V)
-\frac{\tau}{2}\langle\mathcal B_V\rangle_q.
}
\tag{13}
\]

Here \(\operatorname{Cov}_q(D,V)=\langle DV\rangle_q-\langle D\rangle_q\langle V\rangle_q\). It is real: \(D\) commutes with \(H_0\), so thermal cyclicity gives \(\langle DV\rangle_q=\langle VD\rangle_q\). The operators need not commute with each other.

To derive (13), first introduce independent parameters \(\lambda\in\mathbb R\) and \(\delta\ge0\) in \(H_0+\lambda F+\delta V\). Its \(\lambda^2\delta\) logarithmic coefficient is \(-J_{FFV}\). Conjugation by \(e^{\lambda T}\), interpreted at the level of the required Taylor coefficients, gives

\[
\begin{aligned}
e^{\lambda T}(H_0+\lambda F+\delta V)e^{-\lambda T}
={}&H_0+\delta V-\frac{\lambda^2}{2N}D
+\lambda\delta[T,V]\\
&+\frac{\lambda^2\delta}{2}\mathcal B_V
+\text{terms of Yukawa degree at least three}.
\end{aligned}
\tag{14}
\]

There is no term of degree one in \(\lambda\). Therefore \(\lambda\delta[T,V]\) cannot contribute to degree \(\lambda^2\delta\). The first-order contact contribution to the logarithm is \(-\tau\langle\mathcal B_V\rangle_q/2\). The cross response of \(\delta V\) and \(-\lambda^2D/(2N)\) is

\[
-\frac{\tau}{2N}\int_0^\tau
\left[\langle D(s)V\rangle_q-\langle D\rangle_qv\right]ds
=-\frac{\tau^2}{2N}\operatorname{Cov}_q(D,V),
\]

because \(D(s)=D\). This proves (13).

The coefficient argument has a finite-dimensional justification. Let \(P_L\) project onto physical occupations at most \(L\), and compress \(C,F,T,V\) to that space. Since \(P_L\) commutes with \(H_0\), the first identity in (12) remains exact; the second holds with \(D_L=[C_L,C_L^\dagger]\). Finite-dimensional unitary conjugation then proves (13) with these compressed operators. Every operator involved is a fixed-degree oscillator polynomial with bounded fermion coefficients at fixed rank. Differences between a product of compressions and the compressed product are supported within a fixed occupation distance of \(L\), with polynomial growth in \(L\). Their free traces vanish as a polynomial times \(e^{-\tau L}\). The finite Duhamel coefficients converge by the same summability, proving the uncompressed identity. The derivative in \(\delta\) is taken from the nonnegative side; no negative quartic coupling is needed.

One may also realize \(T\) directly as an essentially skew-adjoint constant-coefficient differential operator: Fourier transformation makes it multiplication by \(-i\sum_Ap_AB_A/N\), a finite-dimensional skew-Hermitian matrix at each momentum. This observation does not assert a uniform Baker–Campbell–Hausdorff remainder for the interacting heat trace.

The coordinate expression shows why the entire double commutator is needed:

\[
\boxed{
\mathcal B_V
=\frac1{N^2}\sum_{A,B}
\left[
B_AB_BV_{AB}
+[B_A,B_B]V_B\partial_{Y_A}
\right],
\quad
V_B=\partial_{Y_B}V,\quad
V_{AB}=\partial_{Y_A}\partial_{Y_B}V.
}
\tag{15}
\]

The second term arises from noncommuting fermion bilinears. It is included in the contact estimate used below.

## Physical covariance reduction

Let \(S=\sum_{I,a}B_{Ia}^2\), and let \(C_{\mathrm F}\) be the fermionic gauge Casimir. On physical states,

\[
D=S-C_{\mathrm F}+\mathcal R.
\]

Every term of \(\mathcal R\) is odd under reflection of one of two distinct bosonic flavors. The quartic \(V\) is even under each such reflection. Hence \(\langle\mathcal RV\rangle_q=\langle V\mathcal R\rangle_q=0\).

Moreover, \(V\) commutes with all fermionic flavor rotations. The exact \(SO(16)\) average of \(S\), equivalently the [flavor covariance identity](free-fermion-casimir.md#flavor-covariance), therefore applies with a \(V\) insertion:

\[
\langle SV\rangle_q
=\frac{192}{5}Nd\,v
-\frac35\langle C_{\mathrm F}V\rangle_q.
\]

Applying the same identity without the insertion proves

\[
\boxed{
\operatorname{Cov}_q(D,V)
=-\frac85\operatorname{Cov}_q(C_{\mathrm F},V).
}
\tag{16}
\]

This is a symmetry identity in the actual gauge-correlated state, not a boson–fermion factorization. Combining (9), (10), (13), and (16) yields the useful full formula

\[
\boxed{
\begin{aligned}
b_{2,N}(\tau)
={}&
\frac{\tau^2\operatorname{Var}_q(D)-\tau\langle K\rangle_q}{8N^2}
+J_{VV}\\
&+\frac{4\tau^2}{5N}\operatorname{Cov}_q(C_{\mathrm F},V)
-\frac{\tau}{2}\langle\mathcal B_V\rangle_q.
\end{aligned}
}
\tag{17}
\]

## Occupation-charge form

The quartic has the finite charge decomposition

\[
V=\sum_{r\in\{-4,-2,0,2,4\}}V_r,
\qquad [Q,V_r]=rV_r,\qquad V_r^\dagger=V_{-r}.
\tag{18}
\]

It can be obtained by Fourier averaging \(e^{itQ}Ve^{-itQ}\). Since \(D\) has charge zero, \(\operatorname{Cov}_q(D,V)=\operatorname{Cov}_q(D,V_0)\).

The KMS relation for each raising–lowering pair and the elementary ordered integral give

\[
\boxed{
J_{VV}
=\frac{\tau^2}{2}\operatorname{Var}_q(V_0)
+\tau\sum_{r=2,4}\frac1r
\langle[V_{-r},V_r]\rangle_q.
}
\tag{19}
\]

Indeed, with \(L_r=\langle V_{-r}V_r\rangle_q\), the two nonzero-charge time correlations sum to
\((e^{-rs}+q^re^{rs})L_r\). Their ordered integral is \(\tau(1-q^r)L_r/r\), and \((1-q^r)L_r=\langle[V_{-r},V_r]\rangle_q\). The zero-charge piece supplies the variance in (19). Each term on its right side is nonnegative in the ordinary physical state.

Completing the variance in (10), (13), and (19), put \(W_0=V_0-D/(2N)\). Then

\[
\boxed{
b_{2,N}
=\frac{\tau^2}{2}\operatorname{Var}_q(W_0)
+\tau\sum_{r=2,4}\frac{\langle[V_{-r},V_r]\rangle_q}{r}
-\frac{\tau}{8N^2}\langle K\rangle_q
-\frac{\tau}{2}\langle\mathcal B_V\rangle_q.
}
\tag{20}
\]

No mutual commutativity of \(D\) and \(V_0\) is needed for the completion: thermal cyclicity identifies their two cross expectations. Equation (20) is an alternative exact connected representation of the same coefficient.

## Uniform physical bound

The four terms in (17) have separate actual-state bounds. First, the established fourth Yukawa estimate gives

\[
|a_{4,N}(\tau)|\le C_Y(\tau^2+\tau)d.
\tag{21}
\]

Second, the [connected quartic time estimate](free-physical-connected-vertex-bound.md#time-integral-and-physical-covariance), together with the [holonomy mean variance](free-quartic-holonomy-mean.md#actual-holonomy-variance), gives

\[
0\le J_{VV}
\le\frac{A_V}{2}\tau N^2
+\frac{C_V}{2}\tau^2q^2N^2.
\tag{22}
\]

The first term is the holonomy average of the conditional connected \(VV\) integral. The second is the variance of the conditional mean and is retained. Equivalently, the actual equal-time variance is
\(\operatorname{Var}_q(V)=\mathbb E_\mu\operatorname{Var}_U(V)+\operatorname{Var}_\mu(v)\le C N^2\); its positivity also gives the weaker general bound \(J_{VV}\le\tau^2\operatorname{Var}_q(V)/2\).

Third, the [physical Casimir covariance](free-quartic-holonomy-mean.md#physical-casimir-covariance) obeys

\[
|\operatorname{Cov}_q(C_{\mathrm F},V)|
\le C_{CV}qN^3,
\qquad 0\le q\le1/32.
\tag{23}
\]

Its proof transfers the bosonic gauge Casimir to the group Laplacian of the exact quartic character insertion, then uses collision-canceled smooth derivatives and the actual holonomy variance inequality.

Finally, the [full mixed contact estimate](free-mixed-yukawa-contact.md) proves

\[
\left|
\langle\mathcal B_V\rangle_q-\frac{1536}{5}d
\right|\le C_Tqd,
\qquad 0\le q\le1/4.
\tag{24}
\]

It bounds both terms of (15) by Hilbert–Schmidt color contractions and the uniform pair secant second moment. The result is independently consistent with the connected-vertex estimate.

Equations (13), (16), and (23)–(24) imply the more precise mixed comparison

\[
\boxed{
\left|J_{FFV}-\frac{768}{5}\tau d\right|
\le Cq(\tau^2+\tau)d.
}
\tag{25}
\]

For \(\tau\ge\log32\), both \(\tau q\) and \(\tau q^2\) are uniformly bounded. Thus (22) and (25) imply \(J_{VV}=O(\tau d)\) and \(J_{FFV}=O(\tau d)\), uniformly in rank. In particular,

\[
\boxed{
|b_{2,N}(\tau)-a_{4,N}(\tau)|
\le C\tau d.
}
\tag{26}
\]

Combining this with (21) proves (1).

## Vacuum coefficient

In the bosonic vacuum, \(D\) compresses to \(S\), and \(V_0\) compresses to \(9d\,1\). Hence \(W_0\) from (20) compresses to the actual effective fermion operator

\[
A_N=9d\,1-\frac{S}{2N}\Big|_{\mathcal F_s}.
\tag{27}
\]

The known nested and contact vacuum values are

\[
\langle K\rangle_{q=0}=\frac{5952}{5}N^2d,
\qquad
\langle\mathcal B_V\rangle_{q=0}=\frac{1536}{5}d.
\tag{28}
\]

The remaining quartic constant follows from its two vacuum excitation sectors. Write \(y_A=\sqrt N\,Y_A=(a_A+a_A^\dagger)/\sqrt2\). Normal ordering at vacuum covariance \(1/2\) gives

\[
V=9d+4\sum_A:y_A^2:+V^{(4)},
\tag{29}
\]

where \(V^{(4)}\) is the fourth Wick chaos. The two relevant squared norms and energy gaps are

| Vacuum excitation | Squared norm | Gap |
| --- | ---: | ---: |
| \(V_2\lvert0\rangle=2\sum_A(a_A^\dagger)^2\lvert0\rangle\) | \(72d\) | \(2\) |
| \(V_4\lvert0\rangle=V^{(4)}\lvert0\rangle\) | \(27d/4\) | \(4\) |

For the fourth-chaos entry, different unordered flavor pairs are orthogonal. Each pair has coefficient \(1/(2N)\) and symmetric color tensor

\[
\mathsf F_{aa';bb'}
=\frac12\sum_c
\left(f_{abc}f_{a'b'c}+f_{ab'c}f_{a'bc}\right).
\]

The two unsymmetrized squared norms are \(4N^2d\), and their cross contraction is \(2N^2d\). The latter follows from \(\sum_aT_aT_bT_a=-NT_b\). Thus \(\|\mathsf F\|_{\rm HS}^2=3N^2d\); Wick contraction with variance \(1/2\) gives \(3d/16\) per pair. There are \(36\) pairs, yielding \(27d/4\) as stated.

Consequently,

\[
\boxed{
\sum_{r=2,4}\frac1r
\langle[V_{-r},V_r]\rangle_{q=0}
=\frac{72d}{2}+\frac{27d/4}{4}
=\frac{603}{16}d.
}
\tag{30}
\]

At fixed rank, these polynomial insertions are analytic in \(q\) near zero. Equations (20), (27)–(30) therefore already give the fixed-rank vacuum expansion with linear coefficient

\[
\frac{603}{16}-\frac{744}{5}-\frac{768}{5}
=-\frac{21177}{80}.
\tag{31}
\]

## Uniform vacuum comparison

The comparison can be made uniform in rank. The [free Casimir continuity theorem](free-casimir-vacuum-continuity.md#physical-consequence), combined with the [flavor remainder estimate](free-yukawa-flavor-remainder.md), gives

\[
\left|
\operatorname{Var}_q(D)-4N^2\operatorname{Var}_s(A_N)
\right|\le CqN^4.
\tag{32}
\]

The [thermal nested bound](free-yukawa-thermal-nested-bound.md) gives
\(\left|\langle K\rangle_q-(5952/5)N^2d\right|\le CqN^2d\).
Substitution in (10) yields

\[
\left|
a_{4,N}(\tau)
-\frac{\tau^2}{2}\operatorname{Var}_s(A_N)
+\frac{744}{5}\tau d
\right|
\le Cq(\tau^2+\tau)d.
\tag{33}
\]

The vacuum comparison for the quartic charge sectors in the [connected vertex source](free-physical-connected-vertex-bound.md) gives

\[
\operatorname{Var}_q(V_0)\le CqN^2,
\qquad
\left|
\sum_{r=2,4}\frac{\langle[V_{-r},V_r]\rangle_q}{r}
-\frac{603}{16}d
\right|\le CqN^2.
\tag{34}
\]

Equation (19) consequently implies

\[
\left|J_{VV}-\frac{603}{16}\tau d\right|
\le Cq(\tau^2+\tau)d.
\tag{35}
\]

Finally combine (9), (25), (33), and (35), and use the arithmetic in (31). This proves (2).

The variance \(\operatorname{Var}_s(A_N)\) has the established order \(\Theta(N^2)\), so (2) identifies the surviving quadratic-in-\(\tau\) term and the explicit linear correction of the full physical coefficient. No full-sequence limit of that normalized variance or of \(b_{2,N}/N^2\) is asserted. The estimate controls one additional connected coefficient and its free-reference vacuum comparison; it supplies no common analyticity domain, nonzero-coupling remainder, fixed-mass pressure limit, or low-temperature energy coefficient.
