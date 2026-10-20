# Spectator Cartan quantum tube

Date: 2026-10-20. Batch: 059. Status: a full-fiber logarithmic residual and collar estimate around the compact all-axis Cartan-circle family; new results await independent review. The unit [ENTRY](../ENTRY.md) was read fully. Inputs are the accepted [eighteen-pair dichotomy](spectator-cartan-instability.md), [complete transverse tensor](spectator-confined-quantum-route.md#complete-transverse-coefficient), and [shared logarithmic quantum construction](spectator-axial-mass-transfer.md). No coefficient certificate, cone validation, or old diagnostic is rerun.

## Result

Fix a shear-circle amplitude \(R_0>0\). Let \(M_C\) be the compact family containing every rotated commuting Cartan shear circle at this amplitude, both independent phases, and every axis of its equal-energy radial spin-one oscillator. This is a smooth seven-dimensional isotropic submanifold of the full ninety-dimensional phase space.

Keep the actual operator

$$
P_{h,\varepsilon}
=\tfrac12(hD)^{\mathsf T}G(hD)+\mathcal V_4+hF-\varepsilon h^{4/3}
\tag{1}
$$

on the inherited minimal domain, with all 45 configuration coordinates and the full finite Clifford module.

There are fixed constants \(\epsilon>0\), \(K_0>1\), and \(B>1\) with the following property. For every fixed \(0<\nu<1/4\), choose

$$
h^{1/2-\nu}\le r\le\epsilon h^{1/4},
\qquad L_r=\log(K_0^2r^2/h).
\tag{2}
$$

There are bounded invariant phase-space cutoffs \(\chi_r,\Gamma_r\), where \(\chi_r\) selects an inner radius-\(r\) tube about \(M_C\) and

$$
\operatorname{supp}\Gamma_r
\subset
\{r/B<\operatorname{dist}(\,\cdot\,,M_C)<Br\},
\tag{3}
$$

such that every actual minimal-domain vector satisfies

$$
\boxed{
\begin{aligned}
\frac{ch}{L_r}\|\chi_ru\|^2
\le{}&C\|P_{h,\varepsilon}u\|\,\|u\|
+Ch\|\Gamma_ru\|^2\\
&+C\left(\frac{h^2}{r}+\frac{h^3}{r^3}
+h^2+\frac{h^{3/2}}{L_r}\right)\|u\|^2
+O_\nu(h^N)\|u\|^2 .
\end{aligned}}
\tag{4}
$$

The last exponent \(N\) can be prescribed arbitrarily. The main constants are uniform in the radius interval (2); small-\(h\) thresholds and separated-support constants may depend on \(\nu\).

At \(r=\epsilon h^{1/4}\), the displayed error is \(o(h/L_r)\). Thus normalized vectors with positive inner mass and \(\|\Gamma_ru_h\|=o(L_r^{-1/2})\) have residual at least \(ch/\log(1/h)\). Conversely, if the target residual is \(o(h^{4/3})\), positive inner mass forces

$$
\|\Gamma_ru_h\|^2\ge c/L_r.
\tag{5}
$$

No concentration hypothesis is imposed in (4). The alternative is between actual residual, inner mass, and a genuine exterior collar of the whole saturated family.

The full-fiber positive Husimi measure of any normalized target-residual sequence also satisfies

$$
\limsup_{h\to0}
\mu_h\{\operatorname{dist}(\,\cdot\,,M_C)\le h^{1/2-\nu}\}
\le C_1\nu^\eta,
\qquad 0<\nu<1/4,
\tag{6}
$$

for fixed \(C_1,\eta>0\). In particular,

$$
\mu_h\{\operatorname{dist}(\,\cdot\,,M_C)\le r_h\}\longrightarrow0
\quad\text{if }r_h\le h^{1/2-o(1)}.
\tag{7}
$$

This includes every fixed logarithmic enlargement of the usual \(\sqrt h\) width. Neither (4) nor (7) excludes broad states, eccentric Cartan motion, other polarizations, or real approximate points of the unrestricted minimal normal operator.

## Compact all-axis family

Use the trace-orthonormal diagonal matrices

$$
E_0=\frac{\operatorname{diag}(1,1,-2)}{\sqrt6},
\qquad E_2=\frac{\operatorname{diag}(1,-1,0)}{\sqrt2},
\qquad
D_\theta=E_0\cos\theta+E_2\sin\theta.
\tag{8}
$$

Put \(\Omega=\sqrt\kappa R_0\). Let \(Z(\psi)\), \(\Pi(\psi)\) be the actual position and canonical momentum of the radial spin-one oscillator, parametrized by a full phase \(\psi\in\mathbb R/2\pi\mathbb Z\). Thus

$$
Z(\psi+\pi)=-Z(\psi),\qquad
\Pi(\psi+\pi)=-\Pi(\psi),\qquad
(Z,\Pi)\ne(0,0).
\tag{9}
$$

Its amplitude satisfies \(B_a^2=\sqrt3\,\gamma R_0^2\), with the accepted \(\gamma=\sqrt{75\kappa/16}\). More explicitly, \(Z(\psi)=B_a\operatorname{cn}(\psi/\alpha\mid1/2)\), where \(\alpha=\pi/(2K(1/2))\), and \(\Pi=-2\nu_C\Omega Z'/(3\mu)\), where \(\nu_C=\alpha\omega\) and \(\omega^2=6\mu/(5\sqrt\kappa)\). Thus \(\Pi=-2\dot Z/(3\mu)\) is the actual canonical momentum. The two positive factor energies equal \(3\kappa R_0^4/4\).

For \(R\in\mathrm{SO}(3)\), an absolute physical axis \(e\in S^2\), and independent full phases \(\theta,\psi\in\mathbb R/2\pi\mathbb Z\), define

$$
\begin{aligned}
S&=\frac{R_0}{\sqrt2}RD_\theta R^{\mathsf T},
&
P_S&=\frac{R_0\Omega}{\sqrt2}RD'_\theta R^{\mathsf T},\\
a&=Z(\psi)e,
&
p_a&=\Pi(\psi)e,
\end{aligned}
\tag{10}
$$

with \(c=p_c=b=p_b=0\). The normalization is \(|s|^2=2\operatorname{tr}S^2\), and \(P_S=\dot S\) represents the true shear momentum.

Let \(N_+\subset\mathrm{SO}(3)\) be the signed-permutation normalizer preserving the orientation of the diagonal Cartan plane. It has order twelve and is isomorphic to \(A_4\). Its kernel on that plane is the four-element diagonal sign group; its remaining action consists of rotations through \(0,\pm2\pi/3\). If

$$
gD_\theta g^{\mathsf T}=D_{\theta+\eta_g},
\tag{11}
$$

the shear parameter identification is

$$
(R,\theta)\sim(Rg,\theta-\eta_g),\qquad g\in N_+.
\tag{12}
$$

The spin-one identification is \((\psi,e)\sim(\psi+\pi,-e)\). Hence

$$
\boxed{\quad
M_C\cong
\bigl(\mathrm{SO}(3)\times\mathbb T^2\times S^2\bigr)/
(N_+\times\mathbb Z_2).
\quad}
\tag{13}
$$

Both finite actions are free. Odd Weyl permutations reverse the oriented Cartan plane and relate different points of this family; they are not extra identifications in (12). The circle's momentum fixes its orientation.

The joint pair \((S,P_S)\) always spans the whole Cartan plane. Its common one-dimensional eigenspaces are distinct even when \(S\) alone has a repeated eigenvalue: for \(i\ne j\), \((D_{\theta,ii}-D_{\theta,jj})^2+(D'_{\theta,ii}-D'_{\theta,jj})^2=2\). Consequently the joint Cartan frame is smooth locally, with only the finite ambiguity (12). Group variations are independent of the shear-phase variation, including at those crossings. The nonvanishing radial pair in (9) similarly separates its phase and two axis variations. Thus (10) is an injective immersion after the finite quotient; compactness gives an embedding.

The canonical one-form pulls back to

$$
2\operatorname{tr}(P_S\,dS)+p_a\cdot da
=R_0^2\Omega\,d\theta+\Pi(\psi)Z'(\psi)\,d\psi.
\tag{14}
$$

The rotation term vanishes because \([S,P_S]=0\), and the spin-axis term vanishes because \(e\cdot de=0\). The exterior derivative of (14) is zero. This proves isotropy directly, retaining the actual momentum signs.

On the cover, the scalar base flow fixes \(R,e\) and translates \(\theta,\psi\) at the constant velocities \(\Omega,\nu_C\Omega\), where \(\nu_C\) is the accepted normalized radial frequency. The product metric is preserved and descends through (12)–(13). Thus the compact base flow is isometric.

## Full hyperbolic bundle

Let \(\mathfrak h_m=\operatorname{span}\{S,P_S\}\) be the joint Cartan plane. With \(T=P_S/\Omega\), its intrinsic smooth projector is \(\Pi_{\mathfrak h}X=(2/R_0^2)[\operatorname{tr}(SX)S+\operatorname{tr}(TX)T]\). Its trace-orthogonal complement inside the five-dimensional space of symmetric trace-free matrices has dimension three. Define

$$
E_m=
\bigl(\mathbb R^6\otimes\mathfrak h_m^\perp\bigr)_{\!b}
\oplus
\bigl(\mathbb R^6\otimes\mathfrak h_m^\perp\bigr)_{\!p_b}.
\tag{15}
$$

This is a smooth symplectic rank-thirty-six bundle. It is defined by the joint Cartan plane, without selecting an instantaneous scalar eigenframe.

In a local joint frame, the three basis matrices are \(O_{ij}=(e_{ij}+e_{ji})/\sqrt2\). The accepted full transverse tensor is diagonal between these three directions, between them and the two diagonal perpendicular directions, and between the perpendicular block and the occupied and spin-three blocks. Its scalar coefficient is the one in the accepted Cartan certificate. Therefore (15) is an invariant symplectic direct summand of the full variational equation, with eighteen expanding and eighteen contracting directions.

All these directions survive the linearized physical moment constraint because the base has \(b=p_b=0\). No charge direction is removed. The symplectic normal bundle has rank \(90-2\cdot7=76\), so the shared isotropic model is

$$
T^*M_C\oplus E^{36}\oplus N_{\rm rest}^{40}.
\tag{16}
$$

The remaining forty normal phase directions consist of two occupied-factor normal directions, fourteen spin-three directions, and twenty-four diagonal perpendicular directions. They remain in the quantum operator.

The accepted scalar dichotomy gives smooth stable and unstable lines in each local block. Choose one fixed physical time \(T>0\) such that backward evolution contracts every unstable vector by at least a factor two, and define

$$
G_m^u(v,v)=\int_0^T\|\Phi_m(-t)v\|^2\,dt,
\qquad v\in E_m^u .
\tag{17}
$$

This metric is smooth, uniformly positive, and equivariant. Its derivative along the lifted flow is

$$
\mathcal L G^u(v,v)
=\|v\|^2-\|\Phi_m(-T)v\|^2
\ge\tfrac34\|v\|^2.
\tag{18}
$$

The eighteen scalar blocks are orthogonal, so (17) is a direct sum of three scalar metrics repeated in the six spatial copies. Choose local metric-unit unstable vectors and the stable vectors symplectically dual to them. Their selected coordinates satisfy

$$
\dot X_j=\lambda_j(m)X_j,\qquad
\dot\Xi_j=-\lambda_j(m)\Xi_j,\qquad
\lambda_j(m)\ge\lambda_0>0.
\tag{19}
$$

Local Cartan frames differ by the finite signed permutations described above. Scalar metric-unit line frames differ by locally constant signs. Thus the full unstable and dual stable frames have the same locally constant orthogonal signed-permutation transition. A global ordered scalar frame is not required. The resulting flat metric symplectic connection descends to \(E\). The physical \(\mathrm{SO}(6)\) action mixes the six identical copies by constant orthogonal matrices.

Use this connection and any invariant symplectic connection on \(N_{\rm rest}\) to form the shared isotropic tube. Locally \(E\) is an exact canonical factor \((X,\Xi)\in\mathbb R^{18}\times\mathbb R^{18}\), while all transitions act orthogonally and simultaneously on \(X,\Xi\). A fixed relative Moser map supplies the ambient canonical identification.

## Actual transverse jet

In this shared model the fixed full quantum transfer has the form

$$
\begin{aligned}
\widetilde P_{h,\varepsilon}
={}&Q_{{\rm rest},h}
+\frac12\sum_{j=1}^{18}\lambda_j(m)
(X_j\Xi_j+\Xi_jX_j)\\
&+\operatorname{Op}_h^w(R_3)
+hF_0(m)+h\operatorname{Op}_h^w(F_1)
+h^2E_h-\varepsilon h^{4/3},
\end{aligned}
\tag{20}
$$

where, on a fixed neighborhood,

$$
R_3=O(|w|^3),\qquad
\partial_E R_3=O(|w|^2),\qquad
F_1=O(|w|),\qquad
\|E_h\|\le C.
\tag{21}
$$

Here \(w\) contains all seven cotangent variables over \(M_C\) and all seventy-six symplectic-normal variables. The notation \(Q_{{\rm rest},h}\) includes tangential transport and every complementary quadratic term. The invariant direct-summand property excludes quadratic terms mixing \(E\) with these other variables. Their operators and \(F_0\) commute with the radial selected observable below.

There is no parity justification for discarding all selected/complementary cubic terms. A concrete new contraction of the accepted tensor shows this. In one spatial copy take \(S=\operatorname{diag}(s_1,s_2,s_3)\), a shear variation \(tO_{ij}\), and

$$
B=xO_{ij}+yD,\qquad
D=\operatorname{diag}(d_1,d_2,d_3),\quad
\operatorname{tr}D=0.
\tag{22}
$$

For the omitted index \(k\), the coefficient of \(txy\) in the actual \(s^2b^2\) potential is

$$
\boxed{\quad
(3\kappa-4)s_kd_k+2\kappa\operatorname{tr}(SD).
\quad}
\tag{23}
$$

Indeed, \(\left.\partial_t(S+tO_{ij})^2\right|_{t=0}=-s_kO_{ij}\), and the \(xy\) part of \(B^2\) is \(-d_kxyO_{ij}\). The term \(\kappa(\operatorname{tr}SB)^2\) supplies the second summand. The remaining trace term has zero first variation here.

At \(s_i=s_j\), choose \(D=S\). Then \(\operatorname{tr}S^2=3s_k^2/2\), and (23) is \((6\kappa-4)s_k^2>0\) in the accepted coefficient range. This is a genuine selected off-diagonal/perpendicular-diagonal/occupied-shear cubic coupling. Total \(b\)-parity allows it. No claim is made that its full homological equation is insoluble; no unproved inversion involving the complementary cocycle is used.

The generic Taylor bound (21) therefore supplies the controlled radius in (2). The full Hamilton vector field is tangent to \(M_C\), so a radius-\(r\) tube cutoff has \(H_p\chi_r=O(1)\). All normal variables have the same radius; no mismatched forcing-to-width ratio occurs.

## Radial logarithm

Write \(\Xi=hD_X\), \(Q_X=|X|^2\), and \(Q_\Xi=|\Xi|^2\). Define

$$
A_{h,r}
=\frac1{L_r}\left[
\log\frac{Q_X+h}{Q_X+K_0^2r^2}
-\log\frac{Q_\Xi+h}{Q_\Xi+K_0^2r^2}
\right],
\qquad \|A_{h,r}\|\le1.
\tag{24}
$$

This operator is invariant under every simultaneous orthogonal change of \(X,\Xi\), including root permutations, line signs, and physical spatial mixing. It therefore glues on the full bundle (15) and is scalar on the entire Clifford fiber. Degenerate scalar rates cause no change of definition.

For completeness, an arbitrary smooth orthogonal gauge gives the same construction. Its connection terms are skew angular generators \(\Xi\cdot a(m)X\), \(a(m)\in\mathfrak{so}(18)\). These commute exactly with \(Q_X,Q_\Xi\) and their functional calculi. Thus an orthogonal gauge change introduces no logarithmic commutator error.

Let \(\Lambda=\operatorname{diag}(\lambda_1,\ldots,\lambda_{18})\). The exact quadratic commutator is

$$
\begin{aligned}
\frac{i}{h}[H_E,A_{h,r}]
=\frac2{L_r}\bigg[
&\frac{X^{\mathsf T}\Lambda X}{Q_X+h}
+\frac{\Xi^{\mathsf T}\Lambda\Xi}{Q_\Xi+h}\\
&-\frac{X^{\mathsf T}\Lambda X}{Q_X+K_0^2r^2}
-\frac{\Xi^{\mathsf T}\Lambda\Xi}{Q_\Xi+K_0^2r^2}
\bigg].
\end{aligned}
\tag{25}
$$

Only the symmetric part of the rate matrix matters in another orthogonal gauge. Equations (18)–(19) bound it below by a positive constant.

The required uncertainty estimate is still the one-pair inequality:

$$
\frac{Q_X}{Q_X+h}+\frac{Q_\Xi}{Q_\Xi+h}\ge c_0I.
\tag{26}
$$

Indeed each fraction dominates the corresponding fraction for any one selected coordinate, and the accepted one-dimensional position–momentum projection argument gives \(c_0>0\). Tensoring the other seventeen pairs and all remaining variables does not change it. For a vector in the inner radius-\(r\) tube, the last two terms in (25) cost at most \(C/K_0^2\), up to separated-support errors. Choose \(K_0\) large.

The rank-eighteen heat commutator estimate is

$$
\|[D,A_{h,r}]\|
\le\frac{C}{\sqrt h\,L_r}
\sum_{j=1}^{18}\bigl(
\|[D,X_j]\|+\|[D,\Xi_j]\|\bigr).
\tag{27}
$$

It follows from Duhamel's formula for \(e^{-tQ_X}\), using
\(\|X_je^{-tQ_X}\|\le(2et)^{-1/2}\), and the analogous momentum formula. The logarithm heat integral supplies \(h^{-1/2}\). This is exact functional calculus, with no expansion of the logarithm at its critical \(\sqrt h\) scale.

Before inserting the selected cutoff, subtract \(R_3(0,z)\), where \(z\) denotes all variables other than \(E\). The removed operator commutes with (24). The difference is \(O(r^3)\) and has selected derivative \(O(r^2)\); a selected cutoff at radius \(r\) preserves the derivative bound. Linear-coordinate Weyl commutation is exact, so (21) and (27) give

$$
\|i[R_3^w,A_{h,r}]\|
\le C\frac{\sqrt h\,r^2}{L_r}.
\tag{28}
$$

At the upper radius in (2), this is at most \(C\epsilon^2h/L_r\), and is absorbed for sufficiently small \(\epsilon\). The full matrix variation contributes \(O(h^{3/2}/L_r)\), and the fixed transfer error contributes \(O(h^2)\). This proves the interior positive commutator with every complementary direction retained.

## Collar and actual domain

Choose \(\chi_r\) in the original polynomial variables, equal to one on an inner tube and supported in a slightly larger one. Let \(\Gamma_r\) cover its enlarged derivative support as in (3). Push back the bounded operator (24) and localize it symmetrically:

$$
C_{h,r}=\chi_rU^*A_{h,r}U\chi_r.
\tag{29}
$$

The transfer \(U\) and its outer compact phase supports are fixed. Shrinking-cutoff Egorov conjugation is unnecessary: separated-support FIO calculus places \(U\chi_ru\) in the enlarged shared tube. The fixed transfer identifies its norm with \(\|\chi_ru\|\), up to arbitrary powers of \(h\).

The original quartic polynomial operator supplies the cutoff commutator. Tangency gives the \(O(h)\) principal term; the linear Clifford coefficient contributes \(O(h^2/r)\), and the only higher odd scalar Moyal term contributes \(O(h^3/r^3)\). The logarithm is microlocally local on the smaller \(\sqrt h\) scale. Therefore both factors in the boundary pairing localize to the same enlarged exterior collar, giving

$$
Ch\|\Gamma_ru\|^2+
C\left(\frac{h^2}{r}+\frac{h^3}{r^3}+h^2\right)\|u\|^2
+O_\nu(h^N)\|u\|^2.
\tag{30}
$$

Base partitions commute with the radial logarithm. Their squared sum is one, so chart boundaries create no first-order collar; the symmetric partition correction is \(O(h^2)\). The invariant tube and observable respect the compact physical action and inherited finite identifications. Canonical conjugation shifts \(\psi\) by \(\pi\) and acts orthogonally on \(E\); the inherited half-return shifts \((\theta,\psi)\) by \((\pi,\pi)\) and acts on each spatial off-diagonal fiber by \(-R_6\). Both preserve (24). The actual fermionic/source unitaries and metaplectic signs are retained; the scalar radial observable commutes with them. Ordinary group averaging, if needed, uses the same tube and collar. There is no angular-cap normalization.

For each fixed \(h\), proper compact phase localization makes \(C_{h,r}\) and its full commutator bounded. On the inherited compact smooth core,

$$
|\langle u,i[P_{h,\varepsilon},C_{h,r}]u\rangle|
\le2\|P_{h,\varepsilon}u\|\,\|C_{h,r}u\|.
\tag{31}
$$

Graph closure, or the minimal–maximal adjoint pairing, passes this identity to the actual minimal domain. No additional momentum-domain condition, extension at normal infinity, or graph-small discarded tail is assumed. Combining (25)–(31) proves (4).

## Positive mass transfer

For the full-fiber Husimi measure put

$$
M(r)=\mu_h\{\operatorname{dist}(\,\cdot\,,M_C)\le r\}.
\tag{32}
$$

Weyl/anti-Wick comparison of the fixed rescaled cutoff profiles costs \(Ch/r^2\). Equation (4), with enlarged fixed collar constants, yields

$$
\begin{aligned}
M(r)\le{}&CL_r[M(Br)-M(r/B)]\\
&+CL_r\left[
\frac{\|P_{h,\varepsilon}u\|}{h}
+\frac h{r^2}+\frac h r+\frac{h^2}{r^3}+h
\right]+C\sqrt h+O_\nu(h^N).
\end{aligned}
\tag{33}
$$

Use \(r_j=B^jh^{1/2-\nu}\), stopping at a fixed small multiple of \(h^{1/4}\), and put \(\ell_j=1+L_{r_j}\). The errors in (33) are bounded by \(C\ell_j e_h\), where

$$
e_h=\frac{\|P_{h,\varepsilon}u_h\|}{h}+h^{2\nu}.
\tag{34}
$$

The first and last logarithmic lengths obey
\(\ell_0=2\nu\log(1/h)+O(1)\) and
\(\ell_J=\tfrac12\log(1/h)+O(1)\).
Positivity gives

$$
M_{j+1}-M_{j-1}\ge cM_j/\ell_j-Ce_h.
\tag{35}
$$

Adding a sufficiently large fixed multiple of \(e_h\ell_j\), then iterating on either parity, gives the same elementary product bound as in the [axial annular argument](spectator-axial-mass-transfer.md#positive-mass-and-annular-transfer):
\(M_0\le C(\ell_0/\ell_J)^\eta+o(1)\).
The target residual makes \(e_h\ell_J\to0\). This proves (6), and monotonicity followed by \(\nu\downarrow0\) proves (7).

The result uses the accepted eighteen-pair instability to obtain an actual quantum exclusion for a specified full phase-space concentration pattern. The other normal cocycles remain unclassified and are retained throughout.
