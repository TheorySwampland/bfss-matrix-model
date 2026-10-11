# Ground spectral measure

Status: new exact BFSS quadrupole sum rule, operator-domain upgrade, and a quantitative positive-response interval. The response measure is not proved to have a positive atom, and the scalar Poincaré gap remains undetermined. A bounded primary-source search identifies the missing nonzero asymptotic channel coefficient rather than supplying it. Written 2026-10-12. The new derivation has not received a separate independent review.

## Result

Fix $N\geq2$ and the accepted normalized Spin(9)-singlet zero mode $\Omega_N$; the input authority is fixed in [the input register](../input/README.md). Suppress $N$ temporarily. Write

$$
H=-\frac12\Delta+V+Y,
\qquad
V=\frac12\sum_{I<J}\|[X_I,X_J]\|_{\mathrm{HS}}^2,
\qquad
Y=\sum_{I,a}x_I^aY_I^a,
$$

$$
D=9(N^2-1),\qquad \rho=|\Omega|^2,\qquad
M_p=\int |X|^p\rho(X)\,dX.
\tag{1}
$$

For a real symmetric tracefree $T$ with $\operatorname{Tr}T^2=1$, put

$$
G_{IJ}=\operatorname{Tr}(X_IX_J),\qquad
f_T=\operatorname{Tr}(TG),\qquad v_T=f_T\Omega,
$$

$$
S_2=\int\left(\operatorname{Tr}G^2-\frac{|X|^4}{9}\right)\rho,
\qquad
\mu_T(B)=\langle v_T,\mathbf1_B(H)v_T\rangle.
\tag{2}
$$

This is an unnormalized positive spectral measure. The [finite-moment theorem](ground-measure.md) supplies $M_p<\infty$ for $p<5$. The consequences developed below are

$$
\boxed{\quad v_T\in D(H^{3/2}),\qquad
\int E^3\,d\mu_T(E)=2\mathsf V,\qquad
\mathsf V=\langle\Omega,V\Omega\rangle\in(0,\infty).\quad}
\tag{3}
$$

Together with the known zeroth and first moments, this gives the explicit global response bound

$$
\boxed{
\mu_T\!\left(
\left[\frac{22M_2}{9S_2},\;6\sqrt{\frac{\mathsf V}{M_2}}\right]
\right)
\geq\frac{M_2^{3/2}}{27\sqrt{\mathsf V}}>0.
}
\tag{4}
$$

Every object in (3)–(4) is a property of the exact finite-rank BFSS operator and its accepted zero mode. The measure in (4) includes continuous and atomic contributions. Its positive mass is not an eigenvalue assertion. No rank bounds presently place both endpoints of (4) in a fixed positive window after multiplication by $2N$.

## Weighted regularity

Choose the finite constant

$$
C_N=\left(\sum_{I,a}\|Y_I^a\|_{\mathrm{op}}^2\right)^{1/2},
\qquad \|Y(X)\|_{\mathrm{op}}\leq C_N|X|.
\tag{5}
$$

The proof needs no efficient rank estimate for $C_N$. For a smooth compactly supported real weight $w$, the distributional ground equation and integration by parts give

$$
\frac12\int w^2|\nabla\Omega|^2+\int w^2V\rho
=\frac14\int\Delta(w^2)\rho-\int w^2\Omega^\dagger Y\Omega.
\tag{6}
$$

One may equally use compactly supported Lipschitz $w$ when $w^2$ is smooth, by approximation. First take cutoffs tending to one. Since $M_1<\infty$, the right side is uniformly bounded and its Yukawa part is absolutely integrable. Positivity of the two terms on the left yields

$$
\mathsf K:=\frac12\int|\nabla\Omega|^2<\infty,
\qquad \mathsf V<\infty,
\qquad
\mathsf K+\mathsf V+\mathsf Y=0,
\quad \mathsf Y:=\int\Omega^\dagger Y\Omega.
\tag{7}
$$

Next use $w_R=r\chi(r/R)$, with $r=|X|$ and a fixed radial cutoff. Its squared weight has a uniformly bounded Laplacian, tends locally to $r^2$, and is bounded by $r^2$. Since $M_3<\infty$, (6), followed by dominated convergence after establishing finiteness of its positive left side, gives

$$
\boxed{
\frac12\int r^2|\nabla\Omega|^2+\int r^2V\rho
=\frac D2-\int r^2\Omega^\dagger Y\Omega
\leq\frac D2+C_NM_3.
}
\tag{8}
$$

Thus $r\nabla\Omega$ and $rV^{1/2}\Omega$ belong to $L^2$. Define

$$
L_T=\sum_{I,J,a}T_{IJ}x_J^a\partial_{x_I^a}.
\tag{9}
$$

The product identity yields $Hv_T=-2L_T\Omega$ distributionally, and (8) makes its right side square integrable. Also $v_T\in L^2$ by $M_4<\infty$. Essential self-adjointness of the physical core identifies this maximal distributional domain with $D(H)$, proving

$$
v_T\in D(H),\qquad Hv_T=-2L_T\Omega,
\qquad
\|Hv_T\|^2\leq4\|T\|_{\mathrm{op}}^2(D+2C_NM_3).
\tag{10}
$$

This domain conclusion is stronger than the previous form-domain construction. It is derived from the accepted moments and does not assume that $v_T$ is an eigenvector.

## Virial identity

The normalized isotropic dilation

$$
(U_s\Omega)(X)=e^{Ds/2}\Omega(e^sX)
$$

is physical and belongs to the form domain by (7). Homogeneity gives

$$
q(U_s\Omega)=e^{2s}\mathsf K+e^{-4s}\mathsf V+e^{-s}\mathsf Y\geq0.
\tag{11}
$$

It vanishes at $s=0$, so differentiation there, together with (7), gives

$$
2\mathsf K-4\mathsf V-\mathsf Y=0,
\qquad
\boxed{\mathsf K=\mathsf V,\qquad \mathsf Y=-2\mathsf V.}
\tag{12}
$$

The expectation $\mathsf V$ is strictly positive: a nonzero smooth $\Omega$ is nonzero on an open set, while the commuting locus $V=0$ has empty interior for $N\geq2$.

## Cubic sum rule

The trace condition makes $L_T$ skew-adjoint as the generator of the unitary anisotropic coordinate flow

$$
(W_t\Psi)(X)=\Psi(e^{tT}X).
\tag{13}
$$

Equation (8) ensures $L_T\Omega\in L^2$. For each accepted supercharge $Q_\alpha$, the commutator $[Q_\alpha,L_T]$ contains constant-coefficient first derivatives and quadratic commutator multipliers. Thus (7) implies

$$
[Q_\alpha,L_T]\Omega\in L^2.
\tag{14}
$$

In particular, $L_T\Omega$ belongs to the closed supersymmetric form domain. One can justify this without differentiating an unbounded double commutator: conjugate $Q_\alpha$ by $W_t$. Its coefficients are finite combinations of exponentials in $t$, multiplying precisely the first-derivative and commutator terms controlled in (7). Since $Q_\alpha\Omega=0$, the graph-norm difference quotient has the limit $[Q_\alpha,L_T]\Omega$, while its $L^2$ limit is $L_T\Omega$. Consequently

$$
q(W_t\Omega)=t^2q(L_T\Omega)+o(t^2),
\qquad
v_T\in D(H^{3/2}),
\qquad
\int E^3\,d\mu_T(E)=4q(L_T\Omega).
\tag{15}
$$

Diagonalize $T$ by a spatial rotation, writing its eigenvalues as $\lambda_I$. The accepted total Spin(9) invariance of $\Omega$ gives equal expectations of the nine directional kinetic and Yukawa contributions, and of the 36 pair contributions to $V$. Hence the exact form energy along (13) is

$$
q(W_t\Omega)
=\frac{\mathsf K}{9}\sum_I e^{2t\lambda_I}
+\frac{\mathsf V}{36}\sum_{I<J}e^{-2t(\lambda_I+\lambda_J)}
+\frac{\mathsf Y}{9}\sum_Ie^{-t\lambda_I}.
\tag{16}
$$

Now $\sum_I\lambda_I=0$, $\sum_I\lambda_I^2=1$, and

$$
\sum_{I<J}(\lambda_I+\lambda_J)^2=7.
$$

Therefore

$$
\left.\frac{d^2}{dt^2}q(W_t\Omega)\right|_{t=0}
=\frac{4\mathsf K+7\mathsf V+\mathsf Y}{9}
=\mathsf V.
\tag{17}
$$

Equations (15) and (17) prove the sum rule (3), including its domain assertion. The numerical factor uses the canonical kinetic normalization $-\Delta/2$ and $\operatorname{Tr}T^2=1$.

## Spectral moment

For $m_k=\int E^k\,d\mu_T(E)$, the complete information obtained here is

$$
\boxed{
m_0=\frac{S_2}{44},\qquad
m_1=\frac{2M_2}{9},\qquad
m_2=4\|L_T\Omega\|^2,\qquad
m_3=2\mathsf V.
}
\tag{18}
$$

The first two equalities are the [ground-measure calculation](ground-measure.md). The zero atom is absent because $f_T\Omega$ is orthogonal to the unique singlet zero mode. The [quadrupole lift theorem](quadrupole-ground-lift.md) proves that $\mu_T$ is not a single atom. Thus strict Jensen inequality gives

$$
m_1^3<m_0^2m_3,
\qquad
\boxed{S_2\sqrt{\mathsf V}>\frac{88}{27}M_2^{3/2}.}
\tag{19}
$$

Also $m_2^2\leq m_1m_3$ by Cauchy–Schwarz. These statements constrain actual ground-state observables; they do not classify the spectral measure.

To prove (4), set

$$
a=\frac{m_1}{4m_0},\qquad b=2\sqrt{\frac{m_3}{m_1}},
\qquad c=\frac{m_1^{3/2}}{\sqrt{m_3}}.
$$

The part of the first moment below $a$ is at most $m_1/4$. Hölder inequality on $[a,\infty)$ consequently gives

$$
\mu_T([a,\infty))\geq\left(\frac34\right)^{3/2}c.
$$

The cubic moment gives $\mu_T((b,\infty))\leq m_3/b^3=c/8$. Subtracting and using $(3/4)^{3/2}-1/8>1/2$ yields

$$
\mu_T([a,b])\geq\frac c2.
\tag{20}
$$

Substitution of (18) is exactly (4). This is a response bound on a finite strictly positive interval at every fixed rank. Its normalized version divides both sides by $S_2/44$.

## Atomic criterion

An atom requires information at arbitrarily fine energy resolution. For a compact positive interval $I$, the exact resolvent identity is

$$
\eta\operatorname{Im}\langle v_T,(H-E-i\eta)^{-1}v_T\rangle
=\eta^2\|(H-E-i\eta)^{-1}v_T\|^2
=\int\frac{\eta^2}{(\lambda-E)^2+\eta^2}\,d\mu_T(\lambda).
\tag{21}
$$

At fixed $E$, its limit as $\eta\downarrow0$ is $\mu_T(\{E\})$. More usefully, compactness of $I$ gives

$$
\lim_{\eta\downarrow0}\sup_{E\in I}
\eta^2\|(H-E-i\eta)^{-1}v_T\|^2
=\max_{E\in I}\mu_T(\{E\}).
\tag{22}
$$

For the upper bound in (22), take a convergent subsequence of maximizing energies; outside its limiting energy the integrand tends to zero, while it is bounded by one everywhere. The reverse bound follows by evaluating at each atom. In particular, a nonzero limit in (22), for $I_N=[a/(2N),b/(2N)]$ at unbounded ranks, would supply the eigenvalues needed for #70. The limit in resolution must be established at each finite rank. A peak observed only at one nonzero resolution need not be an atom.

Compact localization gives an equivalent dynamical target, but no automatic positive lower bound. Let $\chi_R$ be a bounded radial spatial cutoff and put $v_I=\mathbf1_I(H)v_T$. Elliptic local regularity makes $\chi_R(H+i)^{-1}$ compact; since $I$ is bounded, $\chi_R\mathbf1_I(H)$ is compact as well. Compact-operator approximation and the spectral theorem then give the local time-average identity

$$
\lim_{T\to\infty}\frac1T\int_0^T
\|\chi_Re^{-itH}v_I\|^2\,dt
=\sum_{E\in I}\|\chi_R\mathbf1_{\{E\}}(H)v_T\|^2.
\tag{23}
$$

The continuous contribution has zero limit; distinct eigenvalues have zero averaged cross term. Taking $R\to\infty$ after the time limit yields the total atomic weight in $I$. Thus a proved positive long-time local survival bound would be an affirmative mechanism. Local compactness alone only identifies this limit; it does not make it positive. Neither (18) nor (20) supplies a lower bound on (22) or (23).

## Tail route

A separate route would settle the scalar Poincaré gap, though still not positive atomic weight. The [ground-measure argument](ground-measure.md#exponential-moment-forced-by-a-positive-gap) proves that a positive scalar gap forces a nonzero radial exponential moment. Therefore any genuine polynomial lower tail of $\rho_N$ would prove that scalar gap is zero.

The bounded primary-source search found the following precise limitations.

* [Fröhlich–Graf–Hasler–Hoppe–Yau, hep-th/9904182v2](https://arxiv.org/pdf/hep-th/9904182v2), §3, states its SU(2) theorem for a formal asymptotic series with a nonzero leading coefficient. It determines the power in that class. The stated theorem does not prove that the accepted global zero mode has such a nonzero coefficient or an error estimate identifying it with that series.
* [Hasler–Hoppe, hep-th/0206043v1](https://arxiv.org/pdf/hep-th/0206043v1), pp. 3–4, derives the leading fast-vacuum projection and its free Cartan supercharge equation in a separated-eigenvalue regime. This identifies the candidate slow equation. The displayed asymptotic reduction supplies neither a quantitative lower bound on the projection of the normalized global zero mode nor a nonzero coefficient for a particular breakup channel.
* [Lin–Yin, arXiv:1402.0055v2](https://arxiv.org/html/1402.0055v2), §3.2, proposes a recursive asymptotic state whose two-block factor decays as the ninth inverse power of separation. Its two-body coefficients are undetermined, and the state is an asymptotic proposal. This is not a normalization or nonvanishing theorem for the tail of the exact state adopted here.

The accepted source's [profile theorem](../input/openai/threshold-bound-state/sections/06-profiles.tex), Proposition `prop:profile-compactness`, concerns families with its parameter $h\to\infty$ and locally bounded scaled charge graph norms. A fixed physical zero mode contributes to the full-collapse profile after the corresponding rescaling. Norm exhaustion for those families does not identify a nonzero separated-channel coefficient in the far tail of that fixed zero mode. Its [whole-block recovery construction](../input/openai/threshold-bound-state/sections/07-counting.tex), Lemma `count:whole-recovery`, uses the $L^2$ tail without giving a rate. These are scope distinctions; no independent re-audit of the accepted theorem is being asserted.

A concrete sufficient next theorem can be stated using an exact channel projection. Suppose some two-block channel has a projection $\Pi_C$ into its nine-dimensional relative coordinate, bounded uniformly on large annuli after the exact measure and fast fiber are normalized. If for a nonzero $A\in L^2(\{1<|y|<2\})$ one could prove

$$
R^9(\Pi_C\Omega_N)(Ry)\longrightarrow A(y)
\quad\text{in }L^2(\{1<|y|<2\})
\tag{24}
$$

with the projected portion supported at physical radius comparable to $R$, boundedness of $\Pi_C$ would give

$$
\int_{cR<|X|<CR}|\Omega_N(X)|^2\,dX\geq c_0R^{-9}
\tag{25}
$$

for all sufficiently large $R$. The factor $R^{-9}$ is the nine-dimensional slow Jacobian times the squared amplitude $R^{-18}$. Equation (25) would rule out every positive radial exponential moment and hence prove $\lambda_{\mathrm{sc},N}=0$. The missing content of (24) is its validity for the exact normalized state, the nonzero limit, and control of the remainder in the channel measure. A formal free solution or a nonzero value of $\Omega_N$ at finite radius does not supply these facts.

## Remaining target

The definite output is (3), (4), (8), and (19): global regularity, an exact cubic response sum rule, a positive finite-energy response window, and a strict ground-moment constraint. These strengthen the information available for an affirmative construction without assuming that response weight is atomic.

The most direct unresolved affirmative step is a positive limit in (22) or (23) in a shrinking $1/N$ energy window. The independent tail step is a nonvanishing exact-channel asymptotic theorem such as (24). Neither follows from the accepted zero-state existence and uniqueness theorem or the sum rules proved here. The probe in this note is the unbounded homogeneous quadrupole, so no fixed bounded-probe conclusion for #71 is claimed.
