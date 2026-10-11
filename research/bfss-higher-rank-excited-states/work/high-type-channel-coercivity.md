# High-type channel coercivity

Date: 2026-10-12. Status: a recorded deduction from the existing SU(2) oscillator estimate, exact fermion bound, channel branching, and gapped superspin projection lemma. The argument has not been independently reviewed. It supplies the internal coefficient and derivative bounds needed for weighted dual regularization of a channel residual; it does not itself establish the required residual estimate for an actual extracted eigenfunction.

## Result

Use the physical SU(2) Hamiltonian in the normalization of the supplied source,

\[
A=H_2=T+V+Y,\qquad
T=-\frac12\Delta_B,\qquad
V(B)=\sum_{a<b}|B^a\wedge B^b|^2.
\tag{1}
\]

Here \(B=(B^1,B^2,B^3)\in\mathbb R^{27}\) denotes the internal coordinate tuple and \(Y(B)\) denotes the Hermitian Yukawa matrix. This separates the coordinate notation \(B\) from the Yukawa notation \(B(x)\) used in the source. Write \(\Pi_9\) for the ordinary internal Spin(9) projection onto the whole reducing sum of physical types \(\mu\) with \(\mu_2\ge9\).

On this entire sum, the following are closed quadratic-form inequalities:

\[
\boxed{
T+V\le33A,\qquad
|B|\le2\sqrt2\,A,\qquad
|Y|\le32A.
}
\tag{2}
\]

In particular, \(T+V+|B|\le(33+2\sqrt2)A\) and \(T+V+|Y|\le65A\). No additive constant is needed. The constants are uniform over the full sum of internal types, and remain valid with arbitrary spectator multiplicity.

For the physical \(2+1\) channel, let

\[
K=A-\frac12\Delta_y,\qquad y\in\mathbb R^9,\qquad
P=P^{W_s}_{\kappa,\chi},\qquad \kappa_3\ge13,
\]

where \(P\) is the exact channel superspin/color-conjugation projector. Let \(S\) be any one of its physical charges, so \(S^2=K\), and set

\[
r=\langle y\rangle=(1+|y|^2)^{1/2},\qquad
J_0=(1+K)^{-1}P,\qquad
J_1=S(1+K)^{-1}P.
\tag{3}
\]

Suppose \(\mathcal C(B)\) is a matrix-valued multiplier satisfying \(\mathcal C(B)^*\mathcal C(B)\le cV(B)\). Its target fiber may be a larger tensor-valued space. For every \(|s|\le2\), and hence for \(s=3/2\),

\[
\boxed{
r^{-s}\mathcal C(B)J_\nu r^s,\qquad
r^{-s}\partial_{B_j}J_\nu r^s,\qquad
r^{-s}\partial_{y_j}J_\nu r^s
\text{ extend boundedly on }L^2,
\quad \nu=0,1.
}
\tag{4}
\]

The internal derivative index runs over all 27 internal coordinates. The bounds also hold for the combined internal gradient. Constants may depend on the fixed superspin label, its internal energy gap, the weight, and \(c\). The statement does not claim uniformity as \(\kappa\) grows.

## Source

The normalization in (1), the physical core, the transverse oscillator exclusion, and form-core closure come from the supplied [Positive eigenvalues of the relative SU(2) BFSS Hamiltonian](../input/openai/positive-eigenvalues/positive-eigenvalues-relative-su2-bfss.tex), dated 2026-10-05, at source commit `adc7f1241b42e322a6451854ab7e4b4c146bf78a`. The precise source items are `eq:form`, `eq:potential`, `lem:slice`, `lem:oscillator`, `lem:rotations`, and the closure argument in `prop:confinement`. Its authority is the one assigned in [input/README.md](../input/README.md).

The numerical refinements used here are the already derived [SU(2) fermion constant](su2-fermion-constant.md), sections “Fermion rotation constant” and “Sharp gauge average,” and [SU(2) explicit threshold bound](su2-explicit-threshold.md), equations (6)–(10). They give the exact transverse fermion weight bound six and the coefficient of the Yukawa norm relative to the sphere average. These are existing unit derivations, rather than constants asserted in the supplied source.

The channel representation input is the ordinary branching calculation in [channel analysis](channel-analysis.md), together with the active Clifford representation in [low-rank superspin channel](low-rank-superspin-channel.md). The weighted projection input is [fractional channel moment](fractional-channel-moment.md), section “Gapped superspin projection,” equations (7)–(9). The proof below uses these results and records the additional coercivity and weighted-duality consequence.

## Uniform internal form bound

Let \(X\) be the \(9\times3\) matrix with columns \(B^a\), and define the scalar multiplication function

\[
\mathfrak a(B)=\frac1{4\pi}\int_{S^2}|Xv|\,d\Omega(v).
\]

The exact fermion calculation and sphere-average inequality give the pointwise matrix and scalar bounds

\[
|Y(B)|\le\|Y(B)\|_{\mathrm{op}}I
\le16\sqrt2\,\mathfrak a(B)I,
\qquad
\mathfrak a(B)\ge\frac{|B|}{2}.
\tag{5}
\]

To recall the kinetic allocation explicitly, put \(\mathcal K[\phi]=\|\nabla_B\phi\|^2\), and for each color \(a\) let

\[
\mathcal K_a[\phi]
=\sum_{b\ne a}\int
|P_{(B^a)^\perp}\nabla_{B^b}\phi|^2,
\qquad
W_a(B)=\sum_{b\ne a}|B^a\wedge B^b|^2.
\]

The exact bookkeeping is

\[
\sum_a\mathcal K_a\le2\mathcal K,
\qquad \sum_aW_a=2V.
\tag{6}
\]

On the sixteen-dimensional transverse slice of the source, an oscillator level \(n\), including the internal fermion module, has first stabilizer weight at most \(n+6\). An ordinary internal type with \(\mu_2\ge9\) has only stabilizer types with first weight at least nine. Thus levels zero, one, and two are excluded. For the oscillator \(-\eta\Delta_z+|B^a|^2|z|^2\), the remaining energy is at least \(2\sqrt\eta\,11|B^a|\), for every \(\eta>0\). Integration of the slice inequality gives

\[
\eta\mathcal K_a[\phi]+\int W_a|\phi|^2
\ge2\sqrt\eta\,11\int|B^a|\,|\phi|^2.
\]

Sum over colors and use (6). At \(\eta=1/2\), the result is

\[
\langle T+V\rangle_\phi
\ge\frac{11}{\sqrt2}\int\sum_a|B^a|\,|\phi|^2.
\]

The same inequality holds in each fixed orthogonal color basis. Averaging these quadratic-form inequalities over SO(3) replaces the sum of three column lengths by \(3\mathfrak a(B)\). No derivative of a coordinate-dependent basis is introduced. Hence

\[
\boxed{T+V\ge\frac{33}{\sqrt2}\,\mathfrak a(B)}
\quad\text{on }\operatorname{Ran}\Pi_9.
\tag{7}
\]

Equations (5) and (7) imply

\[
|Y|\le\frac{32}{33}(T+V),
\qquad
A=T+V+Y\ge\frac1{33}(T+V).
\tag{8}
\]

They also give the separate lower bound

\[
A\ge
\left(\frac{33}{\sqrt2}-16\sqrt2\right)\mathfrak a(B)
=\frac1{\sqrt2}\mathfrak a(B)
\ge\frac{|B|}{2\sqrt2}.
\tag{9}
\]

Equations (8)–(9) prove (2), including \(|Y|\le32A\).

These estimates first hold on the physical smooth core in a finite sum of the stated isotypes. The forms \(T,V,Y,|Y|\), and \(\mathfrak a\) are invariant under ordinary internal rotations, so the inequalities sum orthogonally with the same constants. Finite sums of isotypes are dense in the restricted charge-form domain because those projections reduce \(A\). Within each finite sum, the source's rotation-invariant core approximation applies. Estimate (8), applied to differences, makes the gradients and \(V^{1/2}\phi\) Cauchy; the closedness of these operators identifies their limits. The same argument applies to \(|B|^{1/2}\phi\) and \(|Y|^{1/2}\phi\). This proves the stated inequalities on the full reducing sum, without assuming separate moments beforehand.

Equivalently, the charge-form norm and the norm from \(T+V+1\) are equivalent there: (8) supplies one comparison, and \(A\le T+V+|Y|\le(65/33)(T+V)\) supplies the other. The physical bosonic form core therefore gives

\[
D(A^{1/2})\cap\operatorname{Ran}\Pi_9
=D(T^{1/2})\cap D(V^{1/2})\cap\operatorname{Ran}\Pi_9.
\tag{10}
\]

All statements extend by tensoring with an identity on a spectator Hilbert space and integrating spectator variables.

## Physical angular support

It is necessary to locate the exact projector in the original physical internal rotation decomposition, because the multiplication operators in (2) use those coordinates.

On the positive channel Hilbert space, ordinary simultaneous rotation decomposes as the active Clifford representation times superspin:

\[
U_s\simeq F_{\mathrm{active}}\otimes W_s,
\qquad
F=44\oplus84\oplus128.
\]

Every orthogonal weight coordinate of \(F\) has absolute value at most two. Therefore every ordinary total Spin(9) type \(\rho\) occurring in the exact superspin type \(\kappa\) obeys

\[
\rho_3\ge\kappa_3-2.
\tag{11}
\]

In the original physical channel variables, the ordinary representation is the internal ordinary representation tensored with the relative Clifford module and scalar relative motion. The ordinary channel branching calculation gives

\[
\mu_2\ge\rho_3-2
\tag{12}
\]

for every contributing original internal type \(\mu\). For completeness, at the relative-direction stabilizer Spin(8), a shared type \(\nu\) satisfies \(\nu_2\ge\rho_3\). A constituent \(\zeta\) of the restricted internal type satisfies \(\zeta_2\le\mu_2\); tensoring it with the relative Clifford module can increase that coordinate by at most two. Thus \(\rho_3\le\nu_2\le\mu_2+2\), proving (12).

Combining (11) and (12) proves the physical support statement

\[
\boxed{
\operatorname{Ran}P^{W_s}_{\kappa,\chi}
\subseteq
\bigoplus_{\mu_2\ge\kappa_3-4}
\mathcal H_{2,\mu}\widehat\otimes
\mathcal H_{\mathrm{relative}}.
}
\tag{13}
\]

The conjugation condition can only remove states and does not weaken this implication. The free center makes \(\ker K=0\), since zero channel form would force a square-integrable vector to have zero center gradient. Thus the active Clifford construction covers the whole channel Hilbert space.

For \(\kappa_3\ge13\), equation (13) gives \(\Pi_9P=P\). Exact superspin and color conjugation commute with the channel charges and Hamiltonian. Consequently,

\[
\Pi_9SP=SP,\qquad \Pi_9J_\nu=J_\nu.
\tag{14}
\]

The projection \(\Pi_9\) acts only on the original internal coordinates and fermions. It is independent of the center coordinate and commutes with every scalar center weight \(r^t\). Therefore \(r^tJ_\nu f\), whenever defined, still lies in the high-type sum on which (2) holds. This is the support fact used below. There is no assertion that arbitrary internal isotypic projections commute with the exact superspin projector.

The sharper admission \(\mu_2\ge\kappa_3\) in the recoupled multiplicity representation is useful for internal spectral thresholds, but is not identified here with the original physical internal angular projection. Equation (13) is the cutoff required for the present multiplication and derivative estimates.

## Weighted projection and regularizer

The gapped projection lemma gives strong commutation \([P,A]=0\), an internal energy gap \(P=P\mathbf1_{[a,\infty)}(A)\), and boundedness of \(P\) in every internal energy graph scale with center weights of order between zero and two. Its applicability follows from \(\kappa_3>2\). For the present stronger cutoff, (13) and [su2-global-occupation-bound.md](su2-global-occupation-bound.md) give the explicit choice \(a=4\).

For real \(t\), define the internal energy graph scale with center weight \(\sigma\) by

\[
\|f\|_{t,\sigma}
=\|(1+A)^{t/2}r^\sigma f\|,
\]

using completion when needed for negative indices. The projection lemma gives

\[
\|Pf\|_{t,\sigma}\le C_{a,\kappa,\sigma}\|f\|_{t,\sigma},
\qquad 0\le\sigma\le2.
\]

Since \(P=P^*\) and \(P\) commutes strongly with \(A\), taking adjoints gives the same statement for \(-2\le\sigma\le0\). In particular,

\[
\boxed{
\|Pf\|_{t,\sigma}\le C_{a,\kappa,\sigma}\|f\|_{t,\sigma},
\qquad |\sigma|\le2.
}
\tag{15}
\]

This uses the full Haar projection argument from the cited lemma. It does not treat \(P\) as a pointwise multiplier in center momentum; its ordinary rotation factor acts on momentum directions.

To handle the remaining regularizer, Fourier transform only in \(y\). Write

\[
D(p)=1+A+|p|^2/2,\qquad R(p)=D(p)^{-1},
\]

\[
S(p)=Q_{\mathrm{int}}+\sum_j\Gamma_jp_j,
\qquad S(p)^2=A+|p|^2/2.
\]

The \(\Gamma_j\) are bounded constant Clifford matrices; they and the internal charge commute strongly with \(A\). Set

\[
B_0(p)=R(p),\qquad B_1(p)=S(p)R(p),
\]

\[
M_\nu(p)=(1+A)^{1/2}B_\nu(p),\qquad
N_{j,\nu}(p)=p_jB_\nu(p).
\tag{16}
\]

These are bounded operator-valued symbols with bounded derivatives through order two. Explicitly,

\[
\partial_iR=-p_iR^2,
\qquad
\partial_i\partial_jR=-\delta_{ij}R^2+2p_ip_jR^3,
\]

\[
\partial_i(SR)=\Gamma_iR-p_iSR^2,
\]

\[
\partial_i\partial_j(SR)
=-(p_j\Gamma_i+p_i\Gamma_j+\delta_{ij}S)R^2
+2p_ip_jSR^3.
\tag{17}
\]

The estimates \((1+A)^{1/2}\le D^{1/2}\), \(|S|\le D^{1/2}\), and \(|p|\le\sqrt2D^{1/2}\) bound every term. In fact, for \(|\beta|\le2\),

\[
\|\partial_p^\beta M_\nu(p)\|
+\|\partial_p^\beta N_{j,\nu}(p)\|
\le C_\beta(1+|p|^2/2)^{(\nu-1-|\beta|)/2}.
\tag{18}
\]

The Hilbert-valued product rule gives bounded multiplication by these symbols on \(H^0_p,H^1_p,H^2_p\), and interpolation gives the intermediate exponents. Their adjoints obey the same symbol estimates, so duality gives negative exponents. Equivalently, their Fourier multipliers are bounded on center-weighted \(L^2\) with \(|\sigma|\le2\). These bounds are uniform over the full internal spectrum; the gap is used for (15), not for (18).

Now factor \(J_\nu=B_\nu P\). Composition of the multiplier bounds with (15) gives

\[
\boxed{
\|r^\sigma(1+A)^{1/2}J_\nu f\|
+\sum_j\|r^\sigma\partial_{y_j}J_\nu f\|
\le C_\sigma\|r^\sigma f\|,
\qquad |\sigma|\le2.
}
\tag{19}
\]

For the derivative term, \(-i\partial_{y_j}J_\nu\) is simply the composition \(N_{j,\nu}P\) in Fourier variables. No commutation between \(P\) and \(p_j\) is used. The same argument works with any additional internal energy graph weight, since all factors in (16) and the projector commute with \(A\).

## Weighted dual bound

First use an input for which the preceding expressions are defined, and put \(u=J_\nu f\). Equations (14) and the center independence of \(\Pi_9\) imply that \(r^\sigma u\) belongs to the physical internal high-type sum. The internal multipliers and derivatives commute with the scalar center weight. Applying (2) to this weighted output gives

\[
\begin{aligned}
\|r^\sigma\mathcal C(B)J_\nu f\|^2
&\le33c\,\|r^\sigma A^{1/2}J_\nu f\|^2,\\
\|r^\sigma\nabla_BJ_\nu f\|^2
&\le66\,\|r^\sigma A^{1/2}J_\nu f\|^2.
\end{aligned}
\tag{20}
\]

The factor 66 in the second line uses \(T=-\Delta_B/2\). There is also the optional internal position estimate

\[
\||B|^{1/2}r^\sigma J_\nu f\|^2
\le2\sqrt2\,\|r^\sigma A^{1/2}J_\nu f\|^2.
\tag{21}
\]

Combine (19) and (20), take \(\sigma=-s\), and replace the input by \(r^sf\). This proves (4), including the center derivatives. Crucially, coercivity was applied to the full weighted output \(r^\sigma J_\nu f\), whose original physical angular support is known. It was not applied to an individually differentiated normalized-charge polynomial or differentiated Haar projector.

For domain precision, start with physical inputs smooth and compactly supported in the center, with a finite internal spectral cutoff. Multiplication by \(r^s\) preserves this dense class's internal domain. Spectral calculus puts \(J_\nu r^sf\) in the internal energy form domain, and the high-type coercivity puts it in the separate internal kinetic and quartic form domains. The weighted energy estimate (19), followed if necessary by bounded center cutoffs and closedness, justifies (20) for every input of finite right-hand norm. The resulting bounded extensions in (4) are therefore the distributional derivatives and multipliers on their natural dense domains, not newly chosen operators.

Since \(P\) commutes with \(S\) and \(K\), both \(J_0\) and \(J_1\) are bounded self-adjoint operators. Taking adjoints in (4) gives the useful dual version

\[
\boxed{
r^sJ_\nu\mathcal C(B)^*r^{-s},\qquad
r^sJ_\nu\partial_{B_j}^*r^{-s},\qquad
r^sJ_\nu\partial_{y_j}^*r^{-s}
\text{ are bounded},\qquad |s|\le2.
}
\tag{22}
\]

When a coefficient or derivative takes values outside the physical scalar fiber, the adjoint in (22) is understood between the corresponding ambient tensor-valued space and the physical channel space. This is exactly the form-dual interpretation needed for distributional sources. It does not require the unregularized differentiated source to belong to \(L^2\).

The bounds absorb an internal commutator multiplier whenever its square is bounded by a constant times \(V\). For the trace-metric SU(2) convention in (1), the collection of internal matrix commutators has such a bound directly from the quartic definition; using an unspecified fixed \(c\) avoids any dependence on whether ordered or unordered spatial pairs are used.

## Scope

The cutoff \(\kappa_3\ge13\) is a sufficient cutoff obtained from the explicit physical support loss four and the internal coercivity cutoff nine. No optimality claim is made. The proof retains the full exact superspin projector and its nonlocal action on center directions.

Equation (22) is an operator estimate available to the actual channel residual calculation. It does not alone prove that the assembled residual has the required \(r^{3/2}\) weight, does not handle a channel threshold in the Fourier division argument, and does not establish an unrestricted first spatial moment for an actual BFSS eigenfunction. Those dynamical steps remain separate from the completed coercivity and dual regularization recorded here.
