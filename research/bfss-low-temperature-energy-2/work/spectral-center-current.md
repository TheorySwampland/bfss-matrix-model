# Spectral center current

Status: an exact kinetic and potential decomposition of the single-matrix spectral-center current on physical singlets, an exact auxiliary two-block cancellation, and an explicit remaining Gibbs correlation. Gauss' law extracts a nonpositive weighted fermionic Casimir. Its normalized fermion trace cancels the cross-band contact, leaving a rank-linear diagonal contact and a centered Casimir fluctuation. The same contact cancels in the balanced two-block fast fermion vacuum, or its thermal state, independently of the slow fermion state. No such decoupling statement is proved for the actual Gibbs density. Physical states with vanishing fermionic gauge charge demonstrate that the large contact is not cancelled by Gauss' law alone.

The [entry](../ENTRY.md) was reread in full. This continues the [spectral-center probe](spectral-center-probe.md) and uses the normalization and adjoint-color projection of the [invariant current](invariant-supercharge-current.md). The earlier internal cubic obstruction remains present.

## Definition

Let \(f:\mathbb R\to\mathbb R\) be a smooth nondecreasing function with bounded derivatives and at most linear growth. The smooth staircase of the preceding note is one example at each fixed choice of its parameters. Set

\[
v=f(X_1)_0,\qquad
C_{v,\alpha}=\sqrt N\,v^a\Gamma^1_{\alpha\beta}\psi_\beta^a,
\qquad
\overline J_v=\frac1{16}\sum_\alpha i[Q_\alpha,C_{v,\alpha}]
=\overline J_{K,v}+\overline J_{L,v}.
\tag{1}
\]

The scalar trace projection is \(A_0=A-N^{-1}\operatorname{Tr}(A)\mathbf1\). The field \(v\) is the gradient, on the traceless Hermitian matrix space, of \(\operatorname{Tr}F(X_1)\), where \(F'=f\). Thus its Jacobian

\[
R_f=D_{X_1}[f(X_1)_0]
\tag{2}
\]

is real symmetric. It is positive as a linear operator for the Hilbert–Schmidt inner product: in a diagonal frame its off-diagonal eigenvalues are divided differences of a nondecreasing function, and its diagonal block is the compression of \(\operatorname{diag}(f')\). This statement is about a linear operator on the real matrix-coordinate space; it does not assert that \(f\) is operator monotone.

All identities below first hold on the invariant compact smooth core. At each fixed positive mass and fixed \(f\), their separate terms have finite Gibbs expectations by the established polynomial position and first-derivative bounds. The operators are the full interacting operators, and no conditional factorization is imposed.

## Kinetic identity

Define the antisymmetric color tensors

\[
O^v_{ab}=v^ap_1^b-v^bp_1^a,\qquad
S_{ab}=-\frac i2\sum_\beta[\psi_\beta^a,\psi_\beta^b],
\qquad a<b.
\tag{3}
\]

Direct multiplication of the kinetic supercharge and (1) gives

\[
\boxed{
\overline J_{K,v}
=\frac12\operatorname{Tr}_{\rm ad}R_f
+\frac18 O^v\cdot S+K_{\rm tr},
}
\tag{4}
\]

where

\[
K_{\rm tr}
=\frac i{16}
\sum_{\substack{i>1\\a,b,\beta,\gamma}}
v^bp_i^a\Gamma^{i1}_{\beta\gamma}
[\psi_\beta^a,\psi_\gamma^b].
\tag{5}
\]

The derivative contribution in (4) is only the scalar divergence. Indeed, before spinor averaging it is
\((\partial_{1a}v^b)\chi_{1a}\chi_{1b}\); symmetry of the Jacobian and the CAR reduce it to \(\operatorname{div}v/2\). The momenta in (5) commute with \(v(X_1)\), so this transverse two-gamma current is Hermitian. It is not removed by rotation symmetry around the first spatial axis.

Write the original gauge generators as

\[
G_c^{(1)}=f_{cab}x_1^ap_1^b,\qquad
G_c^{\rm tr}=\sum_{i>1}f_{cab}x_i^ap_i^b,\qquad
G_c^{\rm F}=\sum_{a<b}f_{cab}S_{ab}.
\tag{6}
\]

Gauss' law is \(G^{(1)}+G^{\rm tr}+G^{\rm F}=0\) on physical states. Let the superscript \({\rm ng}\) denote the orthogonal complement, among antisymmetric color tensors, of the span of \(f_{cab}\). The normalization is

\[
\sum_{a<b}f_{cab}f_{eab}=N\delta_{ce}.
\]

Gauge covariance of the spectral function implies the exact differential identity

\[
G^{\rm orb}(v):=\sum_{a<b}f_{cab}O^v_{ab}
=R_fG^{(1)}.
\tag{7}
\]

Projection onto the adjoint generators, followed by Gauss' law, therefore gives

\[
\boxed{
\begin{aligned}
\overline J_{K,v}
={}&\frac12\operatorname{Tr}_{\rm ad}R_f
-\frac1{8N}G^{\rm F}\cdot R_fG^{\rm F}
-\frac1{8N}G^{\rm tr}\cdot R_fG^{\rm F}\\
&+\frac18(O^v)^{\rm ng}\cdot S^{\rm ng}
+K_{\rm tr}.
\end{aligned}
}
\tag{8}
\]

The first Casimir term is nonpositive. The mixed gauge term is Hermitian because \(R_f(X_1)\), \(G^{\rm tr}\), and the fermionic operators commute across those three factors. The nongauge color-angular tensor and the two-gamma term remain. In particular, replacing all color rotations by the much smaller adjoint gauge algebra would delete part of (8).

## Diagonal frame

Take \(X_1=\operatorname{diag}(\lambda_1,\ldots,\lambda_N)\). Define

\[
\omega_{ab}
=\frac{f(\lambda_a)-f(\lambda_b)}{\lambda_a-\lambda_b},
\qquad
\omega_{ab}=f'(\lambda_a)\ \text{when }\lambda_a=\lambda_b.
\tag{9}
\]

On the real off-diagonal root plane \((a,b)\), \(R_f\) is multiplication by \(\omega_{ab}\). Its diagonal block is \(P_0\operatorname{diag}(f')P_0\). Hence the contact is exactly

\[
\boxed{
\frac12\operatorname{Tr}_{\rm ad}R_f
=d_f+\sum_{a<b}\omega_{ab},
\qquad
d_f=\frac{N-1}{2N}\sum_a f'(\lambda_a).
}
\tag{10}
\]

For \(f(t)=t\), this is \((N^2-1)/2\). For a staircase with every eigenvalue inside a plateau, \(d_f=0\), but each pair of distinct bands can still contribute to the second term. If \(|f(t)-t|\le L\) and two groups are separated by at least \(4L\), each cross-group weight is at least \(1/2\). Two groups of sizes \(n_1,n_2\) therefore contribute at least \(n_1n_2/2\). Spectral-center rounding does not turn this contact into a count of band centers.

For clarity, use root generators

\[
t_{ab,+}=\frac{E_{ab}+E_{ba}}{\sqrt2},
\qquad
t_{ab,-}=-\frac{i(E_{ab}-E_{ba})}{\sqrt2},
\qquad
\Delta_{ab}=\lambda_a-\lambda_b.
\]

The Cartesian gauge components, evaluated in that frame, satisfy

\[
G^{(1)}_{ab,+}=-\Delta_{ab}p_{1,ab,-},
\qquad
G^{(1)}_{ab,-}=\Delta_{ab}p_{1,ab,+}.
\tag{11}
\]

On a physical vector and away from coincident eigenvalues this means

\[
p_{1,ab,+}\Phi
=-\frac{G^{\rm tr}_{ab,-}+G^{\rm F}_{ab,-}}{\Delta_{ab}}\Phi,
\qquad
p_{1,ab,-}\Phi
=\frac{G^{\rm tr}_{ab,+}+G^{\rm F}_{ab,+}}{\Delta_{ab}}\Phi.
\tag{12}
\]

Together with (7), these equations explain the divided-difference weights in the Casimir:

\[
-\frac1{8N}\sum_{a<b}\omega_{ab}
\left[(G^{\rm F}_{ab,+})^2+(G^{\rm F}_{ab,-})^2\right].
\tag{13}
\]

Equations (11)–(12) describe Cartesian operators evaluated on a diagonal slice. They do not replace a self-adjoint reduced radial momentum by a bare eigenvalue derivative; no claim about omitting a Vandermonde or frame connection is made. The invariant identity (8) avoids that issue.

At simple spectrum, let \(D_f\) agree with \(R_f\) on the off-diagonal root planes and vanish on the Cartan subspace. Then \(R_fG^{(1)}=D_fG^{(1)}\), so (8) also holds with \(R_f\) replaced by \(D_f\) in the two gauge terms, while its scalar contact remains (10). The difference cancels by the residual Cartan Gauss constraint. This bounded measurable version is sufficient inside Gibbs expectations because repeated eigenvalues have matrix-coordinate measure zero. The smooth form (8) remains available globally.

## Centered Casimir

Let \(\tau_{\rm F}\) be normalized trace over the entire original fermion Clifford module. Its elementary bilinear trace is

\[
\tau_{\rm F}(S_{ab}S_{cd})
=4\,\delta_{(ab),(cd)}
\quad(a<b,\ c<d),
\qquad
\tau_{\rm F}(G_c^{\rm F}G_e^{\rm F})=4N\delta_{ce}.
\tag{14}
\]

Indeed, each of the sixteen spinor components contributes variance \(1/4\) to \(S_{ab}\), and distinct Clifford bilinears are orthogonal. Thus

\[
\tau_{\rm F}(G^{\rm F}\cdot D_fG^{\rm F})
=4N\operatorname{Tr}_{\rm ad}D_f
=8N\sum_{a<b}\omega_{ab}.
\tag{15}
\]

Define the centered weighted charge square

\[
\mathcal Q_f
=G^{\rm F}\cdot D_fG^{\rm F}
-4N\operatorname{Tr}_{\rm ad}D_f.
\tag{16}
\]

Combining (8), (10), and (15) gives the useful exact reorganization

\[
\boxed{
\overline J_{K,v}
=d_f-\frac{\mathcal Q_f}{8N}
-\frac1{8N}G^{\rm tr}\cdot D_fG^{\rm F}
+\frac18(O^v)^{\rm ng}\cdot S^{\rm ng}
+K_{\rm tr}.
}
\tag{17}
\]

This displays a diagonal contact of rank-linear size for fixed \(f'\), followed by a precise charge fluctuation and two remaining kinetic correlations. The reference trace in (14)–(16) is only an algebraic centering convention. The actual conditional fermion density is not asserted to be maximally mixed, and \(\mathcal Q_f\) is not nonnegative.

The loss of sign is essential. Pair the sixteen real spinor fermions into eight complex adjoint species. Their Fock vacuum is a singlet under the full fermionic color-rotation algebra, and in particular

\[
G_c^{\rm F}|0\rangle=0,\qquad S_{ab}|0\rangle=0.
\tag{18}
\]

For any real compactly supported gauge-invariant bosonic wavefunction \(\phi\), the physical state \(\phi\otimes|0\rangle\) has

\[
\langle\overline J_{K,v}\rangle_{\phi\otimes0}
=\frac12\langle\operatorname{Tr}_{\rm ad}R_f\rangle_\phi.
\tag{19}
\]

The color-angular term annihilates the fermion vacuum. The expectation of (5) vanishes by integration by parts because \(v\) depends only on \(X_1\) and \(\phi\) is real. The support of \(\phi\) can place two macroscopic eigenvalue groups well inside separated plateaus, so (19) can have the \(n_1n_2\) scale in (10) while the negative Casimir is zero. This refutes an algebraic lower bound on that Casimir sufficient to cancel the contact. It is not a counterexample to a Gibbs estimate involving energy, interaction, or additional correlations.

## Two-block cancellation

There is nevertheless an exact auxiliary cancellation in the separated fermion model. Freeze

\[
X_1=\operatorname{diag}(\lambda_A\mathbf1_{n_A},
\lambda_B\mathbf1_{n_B}),\qquad
\lambda_A\ne\lambda_B,\qquad n_A+n_B=N.
\tag{19a}
\]

Assume that \(f\) is constant near each of \(\lambda_A,\lambda_B\), as inside two staircase plateaus. Split the real color algebra as \(\mathfrak h\oplus\mathfrak m\), where \(\mathfrak h\) is block diagonal and \(\mathfrak m\) is off block. Then
\([\mathfrak h,\mathfrak h]\subset\mathfrak h\),
\([\mathfrak h,\mathfrak m]\subset\mathfrak m\), and
\([\mathfrak m,\mathfrak m]\subset\mathfrak h\).
The cross-root weight is a common number \(\omega\ge0\), so \(D_f=\omega P_{\mathfrak m}\) and the cross contact is \(\omega n_An_B\).

Let \(u,v\) denote slow color indices and \(r,s,c\) fast color indices. Every fast gauge generator has exactly one fast and one slow fermion:

\[
G_c^{\rm F}
=-i\sum_{r\in\mathfrak m,\ u\in\mathfrak h,\ \beta}
f_{cru}\psi_\beta^r\psi_\beta^u.
\]

Let \(J\) be the orthogonal complex structure on the real off-block color space, obtained by dividing \(\operatorname{ad}_{X_1}/i\) by its nonzero gap. In the balanced auxiliary fast fermion vacuum, the two-point function has the form

\[
\langle\psi_\beta^r\psi_\gamma^s\rangle_{\rm f}
=\frac12\delta_{rs}\delta_{\beta\gamma}
-\frac{i\sigma}{2}J_{rs}\Gamma^1_{\beta\gamma},
\qquad \sigma=\pm1.
\tag{19b}
\]

The sign depends on the orientation convention and is immaterial below. The corresponding thermal state replaces \(\sigma\) by
\(\sigma\tanh(\beta|\lambda_A-\lambda_B|/2)\).

Partial expectation over this fast state gives an operator identity on the entire slow fermion module:

\[
\boxed{
\left\langle
\sum_{c\in\mathfrak m}(G_c^{\rm F})^2
\right\rangle_{\rm f}
=4N\dim\mathfrak m\,\mathbf1_{\rm slow}
=8Nn_An_B\,\mathbf1_{\rm slow}.
}
\tag{19c}
\]

For the symmetric part of (19b), the CAR give
\((16/4)\sum_{c,r,u}f_{cru}^2\).
For each fast \(c\), \(\sum_{r,u}f_{cru}^2=N\), proving the scalar in (19c). For the antisymmetric part, put
\((A_u)_{cr}=f_{cru}\) on \(\mathfrak m\). These real skew matrices commute with \(J\), since block-diagonal adjoint actions preserve the off-block complex structure. Its color coefficient is, up to an irrelevant sign,

\[
\operatorname{Tr}_{\mathfrak m}(A_uA_vJ)
=\frac12\operatorname{Tr}_{\mathfrak m}(J[A_u,A_v])=0.
\]

The first equality uses transpose and skew symmetry; the second follows from cyclicity and commutation with \(J\). Therefore the antisymmetric fast covariance contributes nothing, including at finite temperature.

Consequently,

\[
\boxed{
\left\langle
\omega n_An_B
-\frac1{8N}G^{\rm F}\cdot D_fG^{\rm F}
\right\rangle_{\rm f}=0
}
\tag{19d}
\]

as an identity on arbitrary slow fermions. Also
\(\langle G_c^{\rm F}\rangle_{\rm f}=0\) for fast \(c\), so the mixed term
\(G^{\rm tr}\cdot D_fG^{\rm F}\) has zero partial expectation in this frozen model. For vacuum compression the latter remains valid with \(X_1\)-dependent fast projections because \(G^{\rm tr}\) differentiates only the other eight matrices.

This is a cancellation mechanism beyond the trace-centering convention (15). It uses only the displayed fast two-point function and independence from the slow sector; Wick factorization of four fast fermions is not needed because each term contains only two. The vacuum statement can equivalently be written
\(P_{\rm f}\sum_{c\in\mathfrak m}(G_c^{\rm F})^2P_{\rm f}
=8Nn_An_BP_{\rm f}\).

It is still not a statement about the actual conditional Gibbs density. In that density the centered Casimir measures correlations between a fast fermion bilinear and a slow fermion bilinear, together with any departure of the fast two-point function from (19b). Moreover, the \(p_1\)-dependent nongauge term differentiates the moving fast projection and is not removed by (19c). The internal/center potential correlation below remains even after this auxiliary fast cancellation.

## Potential correlation

Put

\[
F_{ij}^a=f_{abc}x_i^bx_j^c
=([X_i,X_j]/i)^a.
\]

The potential current is

\[
\boxed{
\begin{aligned}
\overline J_{L,v}
={}&J_{1,v}+J_{3,v},\\
J_{1,v}
={}&\frac{iN}{16}
\sum_{\substack{j>1\\a,d,\beta,\gamma}}
F_{1j}^av^d\Gamma^j_{\beta\gamma}
[\psi_\beta^a,\psi_\gamma^d],\\
J_{3,v}
={}&-\frac{iN}{16}
\sum_{\substack{2\le i<j\le9\\a,d,\beta,\gamma}}
F_{ij}^av^d\Gamma^{1ij}_{\beta\gamma}
[\psi_\beta^a,\psi_\gamma^d].
\end{aligned}
}
\tag{20}
\]

This follows by contracting the spinor index in
\(-iN\sum_{i,j}F_{ij}^av^d(\Gamma^{ij}\Gamma^1)_{\beta\gamma}[\psi_\beta^a,\psi_\gamma^d]/32\).
The one-gamma term involves only commutators with \(X_1\), whereas the three-gamma term retains the internal commutators of the eight transverse matrices.

The color tensor of \(J_{1,v}\) is antisymmetric and can be replaced by
\((F_{1j}^av^d-v^aF_{1j}^d)/2\). That of \(J_{3,v}\) is symmetric and can be replaced by
\((F_{ij}^av^d+v^aF_{ij}^d)/2\). Thus the three-gamma term has zero projection onto the antisymmetric color tensor in Gauss' law, while the one-gamma term has the wrong spin tensor to be the original fermionic gauge generator. Neither is removed by the linear constraint.

To identify the internal correlation explicitly, write

\[
\chi_{ij,\beta}=F_{ij}^a\psi_\beta^a,\qquad
\zeta_{v,\gamma}=v^d\psi_\gamma^d.
\]

Then

\[
\boxed{
J_{3,v}=-\frac N8\sum_{2\le i<j\le9}
i\,\chi_{ij}^{\mathsf T}\Gamma^{1ij}\zeta_v.
}
\tag{21}
\]

At block-diagonal configurations where \(v\) is block central, this couples an internal-commutator fermion to a center fermion. The nonzero physical example in the preceding note is exactly of this form. Spectrality still gives \(\{L_\alpha,C_{v,\alpha}\}=0\); it does not make (20) or (21) vanish.

For the actual conditional fermion density \(\gamma_X\), define

\[
(\mathcal C_X)_{a\beta,d\gamma}
=\delta_{ad}\delta_{\beta\gamma}
-2\operatorname{Tr}_{\rm F}
(\gamma_X\psi_\beta^a\psi_\gamma^d).
\]

Its exact contribution to (21) is

\[
\operatorname{Tr}_{\rm F}(\gamma_XJ_{3,v})
=\frac{iN}{16}
\sum_{\substack{2\le i<j\le9\\a,d,\beta,\gamma}}
F_{ij}^av^d\Gamma^{1ij}_{\beta\gamma}
(\mathcal C_X)_{a\beta,d\gamma}.
\tag{22}
\]

This specifies the mixed covariance that a thermal center-decoupling estimate would have to control. Replacing \(\gamma_X\) by the static conditional Gaussian would impose an extra statement about the original Gibbs density.

## Actual signed residual

Collect the terms other than \(d_f\) in (17), together with both terms in (20), into

\[
\begin{aligned}
\mathcal M_f={}&-\frac{\mathcal Q_f}{8N}
-\frac1{8N}G^{\rm tr}\cdot D_fG^{\rm F}
+\frac18(O^v)^{\rm ng}\cdot S^{\rm ng}\\
&+K_{\rm tr}+J_{1,v}+J_{3,v}.
\end{aligned}
\tag{23}
\]

Thus \(\overline J_v=d_f+\mathcal M_f\) on physical states. For the shifted staircase \(f_\theta\), normalized as in the preceding note,

\[
\mathbb E_\theta f_\theta(t)=t,\qquad
\mathbb E_\theta f_\theta'(t)=1.
\]

The first identity recovers the directional current; the second gives
\(\mathbb E_\theta d_{f_\theta}=(N-1)/2\). Therefore the exact actual-Gibbs identity is

\[
\boxed{
\frac{j_N(\beta,s)}9
=\frac{N-1}{2N^2}
+\frac1{N^2}
\left\langle\mathbb E_\theta\mathcal M_{f_\theta}\right\rangle_{\beta,s}.
}
\tag{24}
\]

In particular, the remaining signed response can be written

\[
\boxed{
\frac{j_N(\beta,s)-j_N(\beta_*,s)}s
=\frac9{sN^2}
\left[
\left\langle\mathbb E_\theta\mathcal M_{f_\theta}\right\rangle_{\beta,s}
-\left\langle\mathbb E_\theta\mathcal M_{f_\theta}\right\rangle_{\beta_*,s}
\right].
}
\tag{25}
\]

The same mass-dependent staircase is used at both temperatures. The explicit rank-linear contact cancels exactly between them. Formula (25) keeps the charge fluctuation, transverse orbital/gauge correlation, nongauge color-angular term, two-gamma kinetic term, and both potential correlations. No estimate yet bounds their complete signed expectation by a rank-uniform function integrable in \(s\). The two-block calculation establishes a concrete cancellation in the auxiliary fast state; transferring it to these actual-state correlations remains necessary for the original infrared and low-temperature claims.

The subsequent [spectral angular calculation](spectral-angular-cancellation.md) retains the whole Hermitian cross-block angular operator and its moving-frame correction. Its auxiliary fast expectation cancels the full cross contact for arbitrary block counts and unequal gaps. For three or more blocks the isolated Casimir has an extensive defect, which the nongauge angular term cancels. The actual Gibbs transfer and the surviving slow, transverse and potential correlations remain open.
