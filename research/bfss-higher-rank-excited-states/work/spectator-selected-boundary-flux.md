# Spectator selected boundary flux

Date: 2026-10-20. Batch: 065. Status: a selected-face refinement of the logarithmic tube boundary form, with an exact commuting-rest estimate and explicit full-operator error; new deductions await independent review. The unit [ENTRY](../ENTRY.md) was reread fully. Inputs are the accepted [occupied-region quantum tube](spectator-occupied-region-quantum-tube.md), [full-polarization radial calculus](spectator-full-polarization-quantum-tube.md), and [thin-section quantum return](spectator-thin-section-quantum-return.md). No unchanged certificate or coefficient is recomputed.

The selected variables below comprise all eighteen hyperbolic pairs. Every complementary normal variable, occupied variable, and Clifford component is retained. The refinement distinguishes selected outgoing and incoming faces from a boundary reached solely in the complementary variables. It does not identify arbitrary spin-three collar data with selected outgoing flux.

## Radial observable

Work first in an adapted local quantum chart. Write the selected canonical variables as \(X,\Xi=hD_X\), and put

$$
Q_X=|X|^2,\qquad Q_\Xi=|\Xi|^2,\qquad
R^2=K^2r^2,\qquad L=\log(R^2/h),\qquad
\vartheta=h/r^2.
\tag{1}
$$

Here \(K>1\) is fixed and sufficiently large. The accepted bounded observable is

$$
A=\frac{F(Q_X)-F(Q_\Xi)}L,\qquad
F(t)=\log\frac{t+h}{t+R^2},\qquad \|A\|\le1.
\tag{2}
$$

Define the positive bounded weight

$$
w(t)=-\frac{F(t)}L
=\frac1L\log\frac{t+R^2}{t+h},
\qquad 0\le w(t)\le1.
\tag{3}
$$

Then \(A=w(Q_\Xi)-w(Q_X)\) exactly. If \(Q_X\asymp r^2\), functional calculus on that face gives

$$
A=w(Q_\Xi)+O(L^{-1});
\tag{4}
$$

on the face \(Q_\Xi\asymp r^2\), it gives

$$
-A=w(Q_X)+O(L^{-1}).
\tag{5}
$$

These are localized form statements when another selected cutoff is present. Their ordering error is estimated below. For \(0\le t\le Cr^2\), the face weight has the useful equivalent expression

$$
w(t)=1-\frac{\log(1+t/h)}L+O(L^{-1}).
\tag{6}
$$

The exact expression (3) remains nonnegative at a corner where both selected variables have classical size. Replacing it by the leading expression in (6) is unnecessary.

## Exact quadratic face

Let

$$
Q_{\mathrm{hyp}}=(\Xi^{\mathsf T}BX)^w,\qquad
S=\operatorname{Sym}B\ge\lambda I.
\tag{7}
$$

This includes occupied operator coefficients acting on a separate tensor factor and commuting with \(X,\Xi\); the fixed occupied quantization has the accepted lower bound \(S_h\ge\lambda I-O(h)\), hence a positive bound for small \(h\). Connection generators that are skew-angular commute with both selected radii.

Choose a real smooth decreasing profile \(0\le\psi\le1\), constant near the inner region and outside a larger region, and set

$$
\chi_X=\psi(Q_X/r^2),\qquad
\chi_\Xi=\psi(Q_\Xi/r^2).
\tag{8}
$$

The two exact directional derivatives are

$$
\begin{aligned}
D_X&=-\frac ih[Q_{\mathrm{hyp}},\chi_X]
 =-\frac2{r^2}X^{\mathsf T}SX\,\psi'(Q_X/r^2)\ge0,\\
D_\Xi&=\frac ih[Q_{\mathrm{hyp}},\chi_\Xi]
 =-\frac2{r^2}\Xi^{\mathsf T}S\Xi\,\psi'(Q_\Xi/r^2)\ge0.
\end{aligned}
\tag{9}
$$

Thus \(D_X\) is the positive outgoing derivative and \(D_\Xi\) the positive incoming derivative. The signs follow from \(\dot X=BX\), \(\dot\Xi=-B^{\mathsf T}\Xi\); no scalar polarization has been selected.

For a self-adjoint compactly localized cutoff \(\chi\), the boundary part of the exact commutator identity is

$$
i[Q_{\mathrm{hyp}},\chi A\chi]
 =\chi i[Q_{\mathrm{hyp}},A]\chi
 +i[Q_{\mathrm{hyp}},\chi]A\chi
 +\chi A\,i[Q_{\mathrm{hyp}},\chi].
\tag{10}
$$

Use a symmetric realization of the product of the two selected cutoffs and a complementary cutoff. The selected factors in (8) need not commute. To display its leading boundary form, put \(J_X=2\chi_XD_X\), \(J_\Xi=2\chi_\Xi D_\Xi\), and absorb the complementary and opposite-face cutoffs into vectors \(v_X,v_\Xi\). Both \(J_X,J_\Xi\) are positive. Equations (4), (5), and (10) give the selected boundary loss

$$
\begin{aligned}
\mathcal B_{\mathrm{sel}}
={}&-h\,\mathfrak F_{\mathrm{out}}
    -h\,\mathfrak F_{\mathrm{in}}
    +\mathcal E_{\mathrm{face}},\\
\mathfrak F_{\mathrm{out}}
={}&\left\langle J_X^{1/2}v_X,\,
                   w(Q_\Xi)J_X^{1/2}v_X\right\rangle\ge0,\\
\mathfrak F_{\mathrm{in}}
={}&\left\langle J_\Xi^{1/2}v_\Xi,\,
                   w(Q_X)J_\Xi^{1/2}v_\Xi\right\rangle\ge0.
\end{aligned}
\tag{11}
$$

For example, the leading product realization uses \(v_X=\chi_{\mathrm{rest}}\chi_\Xi u\), \(v_\Xi=\chi_{\mathrm{rest}}\chi_Xu\). Changing to a symmetric realization is part of the ordering error. With enlarged selected-face cutoffs \(\Gamma_X,\Gamma_\Xi\),

$$
|\mathcal E_{\mathrm{face}}|
\le \frac{Ch}{L}
 \bigl(\|\Gamma_Xu\|^2+\|\Gamma_\Xi u\|^2\bigr)
 +\frac{Ch\sqrt\vartheta}{L}\|u\|^2.
\tag{12}
$$

The first term comes from the bounded value of \(F\) on the active face. For the second, the heat functional calculus gives, for a smooth radius-\(r\) selected cutoff \(a_r\),

$$
\|[a_r,A]\|\le C\frac{\sqrt h}{rL}
=C\frac{\sqrt\vartheta}{L}.
\tag{13}
$$

Smooth cutoff-to-cutoff reorderings cost \(O(\vartheta)\), which is bounded by \(C\sqrt\vartheta/L\) for small \(\vartheta\). One can choose profiles with smooth square roots in (11). Equation (11) is an identity up to (12), not an assertion that noncommuting selected cutoffs multiply exactly.

On an outgoing face with \(Q_\Xi\lesssim h\), the outgoing weight is \(1+O(L^{-1})\). If both selected radii are comparable to \(r\), that weight is only \(O(L^{-1})\). These are the actual logarithmic weights of the observable. Neither positivity of the two forms nor their orientation identifies them with all complementary boundary flux.

## Commuting rest form

Suppose the adapted quadratic complementary Hamiltonian and its cutoff are selected-independent. Its properly localized self-adjoint boundary generator \(B_{\mathrm{rest}}\) then satisfies

$$
\|B_{\mathrm{rest}}\|\le Ch,\qquad
[B_{\mathrm{rest}},Q_X]=[B_{\mathrm{rest}},Q_\Xi]=0.
\tag{14}
$$

For a pure complementary cutoff it is \(B_{\mathrm{rest}}=i[Q_{\mathrm{rest}},\chi_{\mathrm{rest}}^2]\). Enlarging its complementary collar allows the form to be evaluated on \(v=\Gamma_{\mathrm{rest}}u\), up to the usual separated-support error.

Set

$$
N_{\mathrm{sel}}=\frac{Q_X+Q_\Xi}{h},\qquad
k(t)=\log(1+t/h)-\log(1+t/R^2).
\tag{15}
$$

For \(t\ge0\), one has \(0\le k(t)\le\log(1+t/h)\), and

$$
A=\frac{k(Q_X)-k(Q_\Xi)}L.
\tag{16}
$$

Because \(B_{\mathrm{rest}}\) commutes with each positive operator \(k(Q_X)\), \(k(Q_\Xi)\), the two forms can be bounded separately:

$$
\begin{aligned}
\left|\langle v,B_{\mathrm{rest}}Av\rangle\right|
&\le\frac{\|B_{\mathrm{rest}}\|}{L}
 \left\langle v,[k(Q_X)+k(Q_\Xi)]v\right\rangle\\
&\le\frac{2\|B_{\mathrm{rest}}\|}{L}
 \left\langle v,\log(1+N_{\mathrm{sel}})v\right\rangle.
\end{aligned}
\tag{17}
$$

The last step uses the operator monotonicity of the logarithm, applied separately to \(Q_X/h\le N_{\mathrm{sel}}\) and \(Q_\Xi/h\le N_{\mathrm{sel}}\). It is a quadratic-form inequality on the logarithmic form domain, extended by spectral truncation when needed.

In particular,

$$
\boxed{
|\mathcal B_{\mathrm{rest}}|
\le\frac{Ch}{L}
\left\langle\Gamma_{\mathrm{rest}}u,\,
\log(1+N_{\mathrm{sel}})
\Gamma_{\mathrm{rest}}u\right\rangle .
}
\tag{18}
$$

No inequality of the form \(|f(Q_X)-f(Q_\Xi)|\le f(Q_X)+f(Q_\Xi)\) is used: that is not an available general operator inequality for noncommuting positive operators. Commutation of the rest generator with each logarithm is what makes (17) valid.

On data in the selected oscillator spectral range \(N_{\mathrm{sel}}\le M\), (18) becomes

$$
|\mathcal B_{\mathrm{rest}}|
\le \frac{Ch\log(1+M)}{L}
\|\Gamma_{\mathrm{rest}}u\|^2.
\tag{19}
$$

This is an estimate on a component of full section or bulk data, not a restriction of the physical operator to an invariant oscillator subspace. The actual evolution need not preserve that spectral range.

## Full operator error

The [occupied-region normal form](spectator-occupied-region-quantum-tube.md#local-normal-form) has

$$
p_{\mathrm{nf}}
=p_\Sigma+Q_{\mathrm{hyp}}+Q_{\mathrm{rest}}+R_4,
\qquad R_4=O(|y|^4),
\tag{20}
$$

with all seventy-four normal phase coordinates retained. Its canonical construction is the identity on the Cartesian spin-three factor. The exact quadratic statement above therefore extends locally to the full operator with the following already controlled additions:

* The quartic interior commutator has norm \(C\sqrt h\,r^3/L\). Its derivative across a normal cutoff is \(Chr^2\).
* The occupied invariant cutoff costs \(Chr^2+Ch^2\).
* The full Hermitian Clifford/subprincipal variation costs \(Ch^{3/2}/L\) in the interior, and \(Ch^2/r\) at a normal cutoff.
* Scalar cutoff ordering and Moyal terms cost \(Ch^3/r^3\); fixed quantum transfer costs \(Ch^2\).
* Nonflat chart matching has the same \(C\sqrt h\,r^3/L+Ch^{3/2}/L+Ch^2\) error as the accepted quantum tube.

These terms are not asserted to inherit the logarithmic oscillator suppression (18). They remain explicit errors. With \(\mathfrak F_{\mathrm{sel}}=\mathfrak F_{\mathrm{out}}+\mathfrak F_{\mathrm{in}}\) and

$$
\mathfrak M_{\mathrm{rest}}(u)
=\left\langle\Gamma_{\mathrm{rest}}u,\,
\log(1+N_{\mathrm{sel}})
\Gamma_{\mathrm{rest}}u\right\rangle,
\tag{21}
$$

the resulting local positive-commutator estimate has the form

$$
\begin{aligned}
\frac{ch}{L}\|\chi u\|^2
\le{}& C\|P_{h,\zeta}u\|\,\|u\|
 +Ch\,\mathfrak F_{\mathrm{sel}}
 +\frac{Ch}{L}\mathfrak M_{\mathrm{rest}}(u)\\
&+\frac{Ch}{L}
 \bigl(\|\Gamma_Xu\|^2+\|\Gamma_\Xi u\|^2\bigr)
 +\mathcal E_{h,r}\|u\|^2,
\end{aligned}
\tag{22}
$$

where before absorption one may take

$$
\mathcal E_{h,r}
\le C\left(
\frac{\sqrt h\,r^3}{L}
 +hr^2+\frac{h^2}{r}+\frac{h^3}{r^3}
 +h^2+\frac{h^{3/2}}L
 +\frac{h\sqrt\vartheta}{L}
\right).
\tag{23}
$$

The statement is local in adapted charts; a finite invariant occupied partition gives the corresponding sum of forms. The selected radial observable is intrinsic under the leading orthogonal transitions. The noncommuting phase-base and higher transition errors are included in (23), as in the accepted open-region construction. The forms are microlocal face measurements in the actual full quantum space, obtained by conjugating the adapted operators back; they are not sharp projectors onto classical cones.

At \(r=\epsilon h^{1/6}\), the first term in (23) is \(C\epsilon^3h/L\) and is absorbed by fixing \(\epsilon>0\) small. Every remaining term is \(o(h/L)\), including \(hr^2=O(h^{4/3})\). Thus an \(o(h^{4/3})\) residual is negligible on the scale of (22).

For example, suppose normalized data have residual \(o(h^{4/3})\), a positive inner mass, negligible selected-face mass, and \(\mathfrak F_{\mathrm{sel}}=o(L^{-1})\). Then (22) forces

$$
\liminf_{h\to0}\mathfrak M_{\mathrm{rest}}(u_h)>0.
\tag{24}
$$

If their rest-collar component also lies in \(N_{\mathrm{sel}}\le M_h\), this gives a collar squared-mass lower bound of order \(1/\log(1+M_h)\). For fixed \(M_h\), it is a positive constant, improving the unweighted \(1/L\) alternative. The hypotheses on selected-face terms are necessary; (24) is not a conclusion about every target-residual state.

All identities are first established with proper compact phase localization on the inherited smooth core. The [accepted minimal-domain argument](spectator-occupied-region-quantum-tube.md#occupied-transition-and-actual-domain) then extends the bounded commutator form by graph closure. No global self-adjoint boundary condition or scalar invariant quantum sector is added.

## Section trace and cutoff loss

The adapted observable acts only in the occupied and perpendicular variables, so it commutes with the Cartesian tetrahedral section coordinate \(v\) and its momentum. On a uniformly transverse thin branch, write \(\Lambda=|p_v|/r\), which is positive and uniformly elliptic on the rescaled section patch. The leading flux-normalized weighted trace observable is

$$
A_\Sigma
=\frac12\left(
\Lambda^{1/2}A\Lambda^{-1/2}
+\Lambda^{-1/2}A\Lambda^{1/2}
\right).
\tag{25}
$$

The exact microlocal factorization adds \(O(\vartheta)\). Heat calculus gives

$$
\|A_\Sigma-A\|
\le C\frac{\sqrt\vartheta}{L}+O(\vartheta),
\qquad
\|[\chi_\Sigma,A_\Sigma]\|
\le C\frac{\sqrt\vartheta}{L}+O(\vartheta)
\tag{26}
$$

for smooth cutoffs on the fixed rescaled return patch. The common factor \(r^{1/2}\) in the flux normalization cancels. Hence there is no remaining \(p_v^{-1}\) loss. Eliminating \(p_v\) on \(v=0\) leaves all selected canonical pairs in the section, so the selected uncertainty estimate remains available.

For a positive bounded shift \(B=A_\Sigma+C_0I\), choose a self-adjoint cutoff \(0\le\chi\le1\) with smooth complementary profile \(\sigma=(I-\chi^2)^{1/2}\). The exact two-channel IMS identity is

$$
\chi B\chi-B
=-\sigma B\sigma
-\frac12\bigl([\chi,[\chi,B]]+[\sigma,[\sigma,B]]\bigr).
\tag{27}
$$

Consequently the compression error is bounded below by a constant times the lost squared norm, with an \(o(L^{-1})\) remainder from (26). It need not be bounded by the square root of that loss.

For an actual finite-time flux-unitary return \(U\), applying (27) at both ends of \(M=\chi_{\mathrm{out}}U\chi_{\mathrm{in}}\) combines the losses into \(I-M^*M\). When the complete retained flight lies in the positive-commutator region and its duration is uniformly bounded above and below, the weighted Green identity yields

$$
M^*BM-B
\ge\frac{\alpha}{L}I-C(I-M^*M),
\qquad \alpha>0,
\tag{28}
$$

after the stated errors are absorbed. This is the finite-return input for the many-return argument: telescoping gives \(\sum_{j<N}\|M^ja\|^2\le CL\|a\|^2\), hence a fixed norm contraction after \(N\asymp L\) compressions. Only finite-time actual propagation is used in each application; no comparison with the quadratic propagator is made.

The complete many-return statement is in [logarithmic return leakage](spectator-logarithmic-return-leakage.md). The full-section flux construction and its local-domain scope are in [thin-section quantum return](spectator-thin-section-quantum-return.md) and [tetrahedral quantum section](spectator-tetrahedral-quantum-section.md). Formula (28) applies only to a return compression retaining complete flights inside the stated region. It does not assign all exterior collar data to that return map or exclude an excursion beyond the region followed by an external return.
