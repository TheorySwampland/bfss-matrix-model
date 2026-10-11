# Exact eliminated column from a Hamiltonian gap

## Result and setting

A gap for the full closed Hamiltonian block turns the finite-Hermite corrected lift into an estimate for the exact eliminated component. No boundedness of $GR_f$, and no Neumann series on the full fast Fock space, is needed. The resulting comparison with the free slow Hamiltonian is an exact quadratic-form identity. Its present quantitative error requires two slow derivatives of the test amplitude.

Work on a bounded smooth slow chart $\Omega$ whose closure lies in one ordered, separated scalar chamber. Retain the entire neutral fast fiber. Let $H_\Omega$ be the Friedrichs Hamiltonian with Dirichlet boundary condition in the slow variable only, and use the exact vacuum embedding and projection

$$
J_0a=\chi(c)a(c),\qquad P=J_0J_0^*,\qquad Q=1-P.
$$

The [closed-channel coercivity result](channel-coercivity.md) establishes that $P$ preserves the Hamiltonian form domain on such a chart. It defines the self-adjoint closed block by restricted quadratic form,

$$
C=QH_\Omega Q,
\qquad C\ge\Delta Q.
\tag{1}
$$

This is a bound for the entire fast fiber and slow Dirichlet problem, not a fiberwise oscillator assertion. Its nearly collinear regime supplies $\Delta=\rho_0/2$ when

$$
\rho(c)\ge\rho_0,
\quad
\tau(c)^2\bigl(1+4m\kappa(c)\bigr)\le\frac18,
\quad
\rho(c)^3\ge32768\bigl(1+\tau(c)^2\bigr)
N H_{N-1}^2
\tag{2}
$$

throughout the chart, with $m=N(N-1)$ and $\tau=\max_{a<b}|(c_a-c_b)_\perp|/|e\cdot(c_a-c_b)|$. A second, coarser generic separated-chart regime is also given in that note. All identities below require only (1) and the stated form-domain property.

Fix a real energy $\varepsilon<\Delta$ and write

$$
\gamma=\Delta-\varepsilon>0,
\qquad R_\varepsilon=(C-\varepsilon)^{-1},
\qquad \|R_\varepsilon\|\le\gamma^{-1}.
\tag{3}
$$

The charge $D$ is used below only as the closed first-order map representing the Hamiltonian form, $q_\Omega(v,w)=\langle Dv,Dw\rangle$. No self-adjoint Dirichlet realization of $D$ is assumed. All initial column calculations use smooth slow amplitudes compactly supported in $\Omega$ and Gaussian-polynomial fast sections; these lie in $D(H_\Omega)$.

## Exact residual identity

Use the first correction from [the channel-remainder note](channel-remainder.md):

$$
W=R_fV,\qquad J=J_0-W,\qquad
K=DJ-JD_s,
\qquad H_s=D_s^2=-\frac12\Delta_c.
\tag{4}
$$

The column $W$ is $Q$-valued and is a multiplication operator in the slow variable. Thus

$$
J^*J=I+W^*W.
\tag{5}
$$

Define, on the slow test core,

$$
T=QH_\Omega J_0,
\qquad
r_\varepsilon=Q(H_\Omega-\varepsilon)J.
\tag{6}
$$

Neither $T$ nor $r_\varepsilon$ is asserted to be bounded on slow $L^2$. Their finite-Hermite coefficients and finite slow differential order make each column well defined on the test core. Direct substitution gives

$$
r_\varepsilon
=T-(C-\varepsilon)W,
\qquad
\boxed{\quad R_\varepsilon T=W+R_\varepsilon r_\varepsilon.\quad}
\tag{7}
$$

Consequently the exact eliminated column has the genuine norm estimate

$$
\|R_\varepsilon Ta-Wa\|
\le\gamma^{-1}\|r_\varepsilon a\|.
\tag{8}
$$

The approximation is therefore applied only to the specified column; the inverse in (7)–(8) is the actual closed-block inverse. In particular, the unboundedness of $GR_f$ on arbitrary high oscillator levels does not invalidate (8).

For $0\le\varepsilon<\Delta$ the same error is controlled in the Hamiltonian form norm:

$$
\|D(R_\varepsilon Ta-Wa)\|
\le\frac{\sqrt\Delta}{\gamma}\|r_\varepsilon a\|.
\tag{8a}
$$

Indeed $R_\varepsilon Ta-Wa=R_\varepsilon r_\varepsilon a$ is $Q$-valued, and the spectral theorem gives $\|C^{1/2}(C-\varepsilon)^{-1}\|\le\sqrt\Delta/\gamma$. The form norm of a $Q$ vector is $\|Dv\|=\|C^{1/2}v\|$.

There is a convenient expression for the residual using the already computed charge-lift error. On the common test core,

$$
H_\Omega J-JH_s=DK+KD_s,
$$

and $QJ=-W$. Therefore

$$
\boxed{\quad
r_\varepsilon
=Q(DK+KD_s)-W(H_s-\varepsilon).
\quad}
\tag{9}
$$

This is an exact identity, not an asymptotic expansion. Since $K$ is first order in the slow variable, (9) has slow order at most two. The finite-Hermite coefficient estimates needed to bound its norm are recorded below.

## Exact Schur form

Let $s_\varepsilon$ be the Schur form of $H_\Omega-\varepsilon$ on the vacuum amplitude space. On the test core it is

$$
s_\varepsilon[a,b]
=\langle J_0a,(H_\Omega-\varepsilon)J_0b\rangle
-\langle Ta,R_\varepsilon Tb\rangle.
\tag{10}
$$

Define the exact lifting column

$$
Z_\varepsilon=J_0-R_\varepsilon T
=J-R_\varepsilon r_\varepsilon.
\tag{11}
$$

Its closed component solves $Q(H_\Omega-\varepsilon)Z_\varepsilon=0$. Completing the square in the closed component yields

$$
\boxed{\quad
s_\varepsilon[a,b]
=q_\Omega(Ja,Jb)-\varepsilon\langle Ja,Jb\rangle
-\langle r_\varepsilon a,R_\varepsilon r_\varepsilon b\rangle.
\quad}
\tag{12}
$$

For example, expand $T=(C-\varepsilon)W+r_\varepsilon$ in (10); the three terms containing at least one $W$ combine exactly with the corresponding terms in the form of $J_0-W$. This derivation avoids applying the potentially unbounded row $T^*$ to the norm error in (8).

Equation (12) gives both a sign and a norm estimate:

$$
0\le
q_\Omega(Ja,Ja)-\varepsilon\|Ja\|^2
-s_\varepsilon[a,a]
\le\gamma^{-1}\|r_\varepsilon a\|^2,
\tag{13}
$$

$$
\left|
s_\varepsilon[a,b]
-q_\Omega(Ja,Jb)+\varepsilon\langle Ja,Jb\rangle
\right|
\le\gamma^{-1}
\|r_\varepsilon a\|\,\|r_\varepsilon b\|.
\tag{14}
$$

These are exact Hamiltonian statements. They do not give a charge Schur map or a self-adjoint effective charge with the commutator bound used in [window-exclusion.md](window-exclusion.md).

## Free slow comparison

Suppose the support of the amplitudes has $\rho\ge\rho_0$ and $\kappa\le\kappa_0$. Use uniform coefficient bounds from the channel-remainder note,

$$
\|W\|\le w,
\qquad
\|Ka\|\le a_N\|D_sa\|+b_N\|a\|=:k(a),
\qquad j=\sqrt{1+w^2}.
\tag{15}
$$

In all bounds below the symbols $\rho,\kappa$ may be replaced by $\rho_0,\kappa_0$. A permitted choice is

$$
\begin{aligned}
w&=C\kappa N^4\rho^{-3/2},\\
a_N&=C\left(\kappa N^5\rho^{-3/2}
+\kappa^{3/2}N^7\rho^{-3}\right),\\
b_N&=C\left(\kappa^{5/2}N^8\rho^{-5/2}
+\kappa^3N^9\rho^{-4}\right).
\end{aligned}
\tag{16}
$$

Since $DJ=JD_s+K$, the difference between the graph form and the free form is exactly

$$
\begin{aligned}
&q_\Omega(Ja,Jb)-\varepsilon\langle Ja,Jb\rangle
-\langle D_sa,D_sb\rangle+\varepsilon\langle a,b\rangle\\
&=\langle WD_sa,WD_sb\rangle
-\varepsilon\langle Wa,Wb\rangle\\
&\quad+\langle JD_sa,Kb\rangle
+\langle Ka,JD_sb\rangle+\langle Ka,Kb\rangle.
\end{aligned}
\tag{17}
$$

Combining (12) and (17) gives the actual free-Hamiltonian Schur remainder estimate

$$
\begin{aligned}
&\left|s_\varepsilon[a,b]
-\langle D_sa,D_sb\rangle+\varepsilon\langle a,b\rangle\right|\\
&\le w^2\left(\|D_sa\|\|D_sb\|
+|\varepsilon|\|a\|\|b\|\right)\\
&\quad+j\left(\|D_sa\|k(b)+k(a)\|D_sb\|\right)
+k(a)k(b)\\
&\quad+\gamma^{-1}\|r_\varepsilon a\|\|r_\varepsilon b\|.
\end{aligned}
\tag{18}
$$

In particular the leading algebraic cancellation in the earlier channel calculation now enters an exact Schur identity. The last term retains the regularity cost of the residual; omitting it would lose exactness.

## Second slow derivative

The norm of $DK$ requires one additional derivative of the first-lift coefficients. This can be obtained on their finite-Hermite columns without a bound on the second derivative of the inverse on the entire Fock space.

First, the normalized vacuum obeys

$$
\|\partial_h\partial_k\partial_l\chi\|
\le C N^{3/2}\rho^{-3}|h||k||l|.
\tag{19}
$$

Here is a direct extension of the Gaussian calculation in the channel-remainder note. Before color duplication, the pair precision matrix is $M=A/r$ with $A=\delta^2I+|v|^2I-vv^t$ and $r^2=\delta^2+|v|^2$. The matrix $A$ has degree two; the first-relative-derivative bound and $\|M^{-1}\|=r/\delta^2$ bound its first two derivatives in the $M$ metric. Differentiating $r^{-1}$ then gives

$$
\|M^{-1/2}(\partial_h\partial_k\partial_lM)M^{-1/2}\|
\le C|h||k||l|/|\delta|^3.
$$

The first two relative derivatives have the corresponding bounds. Gaussian differentiation and finite-dimensional Wick moments give the same third-derivative bound for the normalized pair Gaussian; the pair spinor factor has a bound $C|h||k||l|/r^3$. For the product over pairs, decompose each pair derivative into vacuum and orthogonal parts and group terms by the set of excited pairs. Orthogonality and $\sum_{a<b}|h_a-h_b|^2=N|h|^2$ bound the third directional derivative by $C N^{3/2}|h|^3/\rho^3$. Polarization proves (19). Its bosonic degree is at most six.

On each fixed bosonic level, differentiation of the exact coefficients also gives

$$
\begin{aligned}
\|\partial_h\partial_kE\,u\|
&\le C_LN\kappa^{3/2}\rho^{-3/2}|h||k|\|u\|,\\
\|\partial_h\partial_kG\,u\|
&\le C_L\kappa N^4\rho^{-3}|h||k|\|u\|,\\
\|\partial_h\partial_kV\|
&\le C\kappa N^5\rho^{-3}|h||k|.
\end{aligned}
\tag{20}
$$

For the first line, only the second derivative of the kinetic ratio $\lambda_r/\lambda_e$ remains; the potential part of $E$ is linear. The second line differentiates $w_A=-K_e^{-1}n_A$ and the density coefficient twice. The third combines these bounds with (19) in $V=-i\sum_\mu\Gamma_\mu\partial_\mu\chi+G\chi$.

Twice differentiating $EW=V$ and $PW=0$ gives the exact column identity

$$
\begin{aligned}
W_{hk}
&=R_f\bigl(V_{hk}-E_{hk}W-E_hW_k-E_kW_h\bigr)\\
&\quad-P_{hk}W-P_hW_k-P_kW_h.
\end{aligned}
\tag{21}
$$

Together with $\|P_h\|\le C\sqrt N|h|/\rho$, $\|P_{hk}\|\le CN|h||k|/\rho^2$, and the first-derivative estimates already proved, this yields

$$
\boxed{\quad
\|W_{hk}\|\le C\kappa^4N^6\rho^{-7/2}|h||k|.
\quad}
\tag{22}
$$

The column $W_{hk}$ has bosonic degree at most seven. Thus every term in (21), and every subsequent coefficient estimate, remains in a fixed finite bosonic-level space. Arbitrary slow fermion states are allowed.

## Quantitative residual

Write the exact first-order residual as $K=\sum_\mu\mathsf A_\mu(c)p_\mu+\mathsf b(c)$. With a fixed enlargement of the constant in (16), its coefficient row and zeroth-order coefficient obey

$$
\|\mathsf A\|_{\mathrm{row}}\le A_0:=a_N,
\qquad \|\mathsf b\|\le B_0:=b_N,
$$

$$
\|\nabla_c\mathsf A\|_{\mathrm{row}}\le\ell A_0,
\qquad
\|\nabla_c\mathsf b\|\le\ell B_0,
\qquad
\ell=C\kappa^{3/2}N^{3/2}\rho^{-1}.
\tag{23}
$$

The derivative norms aggregate the orthonormal slow directions in $\ell^2$. For example the preceding estimates give the more explicit upper bounds

$$
\begin{aligned}
\|\nabla_c\mathsf A\|_{\mathrm{row}}
&\le C\left(\kappa^{5/2}N^6\rho^{-5/2}
+\kappa^3N^{17/2}\rho^{-4}\right),\\
\|\nabla_c\mathsf b\|
&\le C\left(\kappa^4N^{19/2}\rho^{-7/2}
+\kappa^{9/2}N^{10}\rho^{-5}\right),
\end{aligned}
$$

which are bounded by (23). These follow by differentiating $K=CJ_0-(BW-WD_s)-CW$, with the original charge piece $B=D_s+G$ as in the channel-remainder note. Formula (22) supplies its only new second derivative.

Introduce the coefficient bounds

$$
f=C\left(N\sqrt{\kappa\rho}+\kappa N^4\rho^{-1}\right),
\qquad
c=C\kappa^{1/2}N^3\rho^{-3/2}.
\tag{24}
$$

On the finite levels occurring here, $\|(E+G)u\|\le f\|u\|$ and the row multiplying $p_c$ in $C$ has norm at most $c$. The conservative factor $N$ in the $E$ bound allows the entire fast fermion module. Define

$$
\begin{aligned}
R_2&=C\bigl[(1+c)A_0+w\bigr],\\
R_1&=C\bigl[fA_0+(1+c)(B_0+\ell A_0)\bigr],\\
R_0&=C\bigl[(f+(1+c)\ell)B_0+|\varepsilon|w\bigr].
\end{aligned}
\tag{25}
$$

All these are explicit polynomial-rank bounds. Although $f$ alone grows with $\rho$, every monomial in the complete expressions (25) has a negative power of $\rho$. Thus one may evaluate the full expressions at $\rho_0,\kappa_0$ for a uniform bound on the support; there is no need to bound $f$ alone by its value at $\rho_0$.

The exact residual (9) satisfies

$$
\boxed{\quad
\|r_\varepsilon a\|
\le R_2\|\nabla_c^2a\|
+R_1\|\nabla_ca\|+R_0\|a\|.
\quad}
\tag{26}
$$

To verify the derivative count and bound, put $u=Ka$. Product differentiation and (23) give

$$
\|\nabla_cu\|
\le A_0\|\nabla_c^2a\|
+(B_0+\ell A_0)\|\nabla_ca\|
+\ell B_0\|a\|.
$$

The integrated identity $\|D_su\|=2^{-1/2}\|\nabla_cu\|$ holds for arbitrary compactly supported fast-fiber-valued $u$, since the slow Clifford matrices are constant and their antisymmetric cross terms cancel after integration. No additional factor $\sqrt N$ is needed for contracting the differentiated coefficient. The other pieces of $D$ give $\|(E+G)u\|\le f\|u\|$ and $\|Cu\|\le c\|\nabla_cu\|$. Finally, $KD_sa$ is bounded using one more slow derivative of $a$, and $W(H_s-\varepsilon)a$ contributes at most $w(\|\nabla_c^2a\|/2+|\varepsilon|\|a\|)$. These prove (25)–(26).

As an optional simpler bound, if $\eta=\kappa N^4\rho^{-3/2}\le1$, then

$$
\begin{aligned}
R_2&\le C\kappa N^5\rho^{-3/2},\\
R_1&\le C\left(\kappa^{3/2}N^6\rho^{-1}
+\kappa^{5/2}N^9\rho^{-5/2}\right),\\
R_0&\le C\left(\kappa^3N^9\rho^{-2}
+\kappa^4N^{12}\rho^{-7/2}
+|\varepsilon|\kappa N^4\rho^{-3/2}\right).
\end{aligned}
\tag{27}
$$

These deliberately coarse powers are sufficient bounds, not transition exponents. Combining (8) and (26) proves an actual operator estimate $H^2_0(\Omega)\to Q\mathcal H_\Omega$ for $R_\varepsilon T-W$, with two slow derivatives. Combining (14) and (26) bounds the Schur-form error on $H^2_0(\Omega)\times H^2_0(\Omega)$. In distribution language this is an $H^2_0\to H^{-2}$ bound; it does not assert an $L^2\to L^2$ bound for the Schur remainder.

For a family of test amplitudes satisfying $\|\nabla_ca\|\le p\|a\|$ and $\|\nabla_c^2a\|\le p^2\|a\|$, the last term of (18), on the diagonal, is bounded by

$$
\gamma^{-1}(R_2p^2+R_1p+R_0)^2\|a\|^2.
\tag{28}
$$

Replacing $p$ by a window scale such as $N^{-1/2}$ is an additional hypothesis on the amplitudes. It has not been proved for a projected exact global BFSS eigenvector merely from its energy. The subsequent [actual-state regularity estimate](projected-regularity.md) instead derives the first derivative from local form energy and a coarser second derivative from the forced equation. [Eigenstate-schur.md](eigenstate-schur.md) substitutes these genuine bounds into (18), obtaining $o(N^{-1})$ error at a larger explicit separation, with support and physical forcing still retained.

## Physical cutoff source

The Dirichlet chart calculation applies to an eigenvector of $H_\Omega$, but a cutoff of a global physical eigenvector is generally inhomogeneous. Let $\psi$ lie in the chart operator domain and solve

$$
(H_\Omega-\varepsilon)\psi=f,
\qquad a=J_0^*\psi.
$$

Then the exact closed component and weak slow equation are

$$
Q\psi=-R_\varepsilon Ta+R_\varepsilon Qf,
\qquad
\psi=Z_\varepsilon a+R_\varepsilon Qf,
\tag{29}
$$

$$
s_\varepsilon[b,a]=\langle Z_\varepsilon b,f\rangle.
\tag{30}
$$

For an arbitrary form-domain amplitude, (29)–(30) are interpreted using the form-dual extension of the inverse and of the closed coupling. For smooth amplitudes and $L^2$ source they agree with the displayed operator formulas. The test-column estimate gives

$$
|\langle Z_\varepsilon b,f\rangle|
\le j\|b\|\|f\|
+\gamma^{-1}\|r_\varepsilon b\|\|Qf\|.
\tag{31}
$$

If $\psi=\eta\Psi$ for a global eigenvector, then $f=[H,\eta]\Psi$ must remain in (29)–(31). A compact physical cutoff supported inside the chart ensures the required source-domain control. No estimate in this note discards that source or assumes that its size is set by the interior escape theorem.

There is also a useful form-dual estimate which avoids an $L^2$ norm of the cutoff source. For $0\le\varepsilon<\Delta$, choose a global charge eigenvector inside the physical energy eigenspace, as in the coercivity note. Its source obeys

$$
|f(v)|\le a_\eta\left(\|Dv\|+\sqrt\varepsilon\|v\|\right),
\qquad
a_\eta^2=\frac12\int|\nabla\eta|^2|\Psi|^2.
$$

Using (8a), (11), and $DJ=JD_s+K$ in the exact right side of (30) gives

$$
\begin{aligned}
|f(Z_\varepsilon b)|
\le a_\eta\Bigl[
&j\bigl(\|D_sb\|+\sqrt\varepsilon\|b\|\bigr)+k(b)\\
&+\frac{\sqrt\Delta+\sqrt\varepsilon}{\gamma}
\|r_\varepsilon b\|\Bigr].
\end{aligned}
\tag{32}
$$

Thus the exact reduced forcing can be estimated from the physical cutoff-gradient mass and the same finite-column residual. Estimating that gradient mass over a norm-exhausting family of charts is still a separate problem.

## Mass-scale corollary

Here is one explicit regime in which the exact Schur-form error is smaller than the massive window. Let $k\ge1$ be fixed, assume a chart with the gap (1) has

$$
\kappa\le C N^k,
\qquad \rho\ge N^p,
\qquad \Delta\ge cN^p,
\qquad 0\le\varepsilon\le\frac{b}{2N},
$$

and consider normalized smooth compactly supported slow amplitudes satisfying

$$
\|\nabla_ca\|\le C N^{-1/2},
\qquad
\|\nabla_c^2a\|\le C N^{-1}.
\tag{33}
$$

The constants in these hypotheses are independent of rank. Then the sufficient condition

$$
\boxed{\qquad p>\frac{6k+19}{5}\qquad}
\tag{34}
$$

implies, uniformly over this test family,

$$
\left|
s_\varepsilon[a,a]-\bigl(\|D_sa\|^2-\varepsilon\bigr)
\right|=o(N^{-1}).
\tag{35}
$$

The corresponding bilinear statement follows directly from (18) for two amplitudes obeying the same relative derivative bounds. The gap hypothesis is still required: (34) does not replace the angular or generic-chart assumptions used to prove it.

For the power count, (34) first makes $\eta=\kappa N^4\rho^{-3/2}$ tend to zero, so (27) applies. The graph-form terms in (18) are $o(N^{-1})$ provided

$$
p>\max\left\{\frac{2(k+5)}3,\ k+\frac{17}5\right\}.
$$

These inequalities say $a_N=o(1)$ and $b_N=o(N^{-1/2})$; they also ensure $w=o(1)$ and $j=1+o(1)$. For the remaining term, (27) and (33) give

$$
\begin{aligned}
\|r_\varepsilon a\|\le C\bigl[
&N^{k+4-3p/2}
+N^{3k/2+11/2-p}
+N^{5k/2+17/2-5p/2}\\
&+N^{3k+9-2p}
+N^{4k+12-7p/2}
+N^{k+3-3p/2}\bigr].
\end{aligned}
$$

Because $\gamma\ge c'N^p$ for large $N$, its contribution in (18) is $o(N^{-1})$ when each displayed exponent is strictly below $(p-1)/2$. The resulting six sufficient inequalities are

$$
p>\max\left\{
\frac k2+\frac94,
k+4,
\frac{5k}6+3,
\frac{6k+19}5,
k+\frac{25}8,
\frac k2+\frac74
\right\}.
$$

For $k\ge1$, (34) dominates this maximum and the two graph-form conditions. This proves (35).

In the concrete case $\kappa=O(N)$, choose

$$
\rho=N^{5+\delta},\qquad \delta>0.
$$

The same calculation gives the more explicit bound

$$
\left|
s_\varepsilon[a,a]-\bigl(\|D_sa\|^2-\varepsilon\bigr)
\right|
\le C\left(N^{-5/2-3\delta/2}+N^{-1-3\delta}\right).
\tag{36}
$$

Thus $p>5$ is sufficient for this coarse estimate. The strict inequality is meaningful: at $p=5$ the displayed inverse-residual estimate gives only $O(N^{-1})$.

The support and derivative hypotheses can be satisfied simultaneously. To exhibit a family, let the reference centers be equally spaced along $e$ with adjacent gap $2N^p$, and let $y\in\mathbb R^{n_s}$, $n_s=9(N-1)$, be orthonormal trace-metric coordinates about that reference. Take $\Omega_N$ to be the ball $|y|<2N\sqrt{n_s}$. Fix $g\in C_c^\infty((-1,1))$ with $\|g\|_2=1$ and a unit slow fermion spinor $\xi_N$, and set

$$
u_N(y)=N^{-n_s/2}
\prod_{\mu=1}^{n_s}g(y_\mu/N)\,\xi_N.
\tag{37}
$$

This product amplitude has compact support strictly inside $\Omega_N$. Its derivative norms satisfy

$$
\|\nabla_cu_N\|^2
=\frac{n_s}{N^2}\|g'\|_2^2=O(N^{-1}),
$$

$$
\|\nabla_c^2u_N\|^2
=\frac{n_s\|g''\|_2^2+n_s(n_s-1)\|g'\|_2^4}{N^4}
=O(N^{-2}).
$$

The whole ball perturbs each pair displacement by at most $CN^{3/2}$. Therefore, for $p>5$, it has $\rho(c)\ge N^p$, $\kappa(c)=O(N)$, and $\tau(c)\le CN^{3/2-p}$. In particular $\tau^2(1+4m\kappa)=O(N^{6-2p})\to0$ and the remaining condition (2) holds. It is a bounded smooth slow chart with the required actual closed-block gap. This exhibits test amplitudes and chart supports for which (35)–(36) apply; no inference about a global BFSS eigenvector is used.

This far-separated example does not bypass the [slow localization cost](channel-coercivity.md#slow-localization-cost). Near the minimal complement-gap scale $\rho^3\asymp N(\log N)^2$, the narrow cones analyzed there can have their entire Dirichlet Hamiltonian far above $1/N$. The large separation and explicit support of (37) are essential to the compatibility just demonstrated. Neither (33) nor that support localization has been established for a projected physical eigenvector, and the physical cutoff source in (29)–(32) remains present.

## Scope

The gap changes the status of the local approximation: (8) controls the actual eliminated column, and (12)–(18) control the actual Hamiltonian Schur form. They are no longer statements solely about the residual of a chosen test lift.

The estimates remain local to charts where closed-block coercivity holds. They do not cover every collision or proper-cluster threshold, and the strong rank powers in the first correction need not be small at the weakest separation allowed by (2). The residual estimate also requires two slow derivatives. Subsequent [projected regularity](projected-regularity.md) derives actual local derivative bounds from the forced equation, and [eigenstate-schur.md](eigenstate-schur.md) uses the coarse Hessian bound at a larger polynomial separation. The [corrected-dilation calculation](schur-dilation.md) controls the actual inverse derivative while retaining the distinction between moving-domain differentiation and a fixed-chart virial identity. Source and boundary control over a norm-exhausting physical localization remains necessary before a global finite-mass exclusion argument can use these results.
