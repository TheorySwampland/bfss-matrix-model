# Spectator hyperbolic nonlinear extension

Date: 2026-10-20. Batch: 057. Status: an exact axial factor, a finite nonlinear normalization with a weighted spectator alternative, and an identified obstruction to a naive saturation argument; new results await independent review. The unit [ENTRY](../ENTRY.md) was read fully. Inputs are the accepted [complete mixed tensor](spectator-confined-quantum-route.md#complete-transverse-coefficient), [pure cubic tensor](active-spin-three-quartic.md), [axial hyperbolic pair](spectator-axial-uniform-hyperbolicity.md), and [smooth logarithmic construction](spectator-axial-mass-transfer.md). No old coefficient certificate is rerun.

## Result

There is an exact three-coordinate fixed-axis scalar factor containing the axial two-torus and its selected hyperbolic pair. Within this factor, every unequal-power hyperbolic monomial can be removed through any prescribed finite degree, without classifying the other 42 configuration directions. This gives a factor tube

$$
\rho_N(h)=\epsilon_Nh^{1/(2N)},\qquad N\ge3,
\tag{1}
$$

instead of the generic cubic radius \(h^{1/4}\).

The full operator still couples to its complement. The actual tensor has a nonzero coupling to the unclassified magnetic-weight-one cubic pair:

$$
\boxed{\quad
[QCuv]\mathcal V_{s^2c^2}=\frac{36\mu}{5\sqrt2}.
\quad}
\tag{2}
$$

Thus one cannot copy the favorable extra factor \(\rho\) in the earlier \(ab\)-spectator threshold. The safe new factor estimate retains the configuration moment

$$
\mathfrak W(u)=\||W|^2u\|+\||W|^3u\|.
\tag{3}
$$

For suitable factor cutoffs \(\chi_{F,N}\) and \(\Gamma_{F,N}\), every actual minimal-domain vector with the moments in (3) finite satisfies

$$
\boxed{
\begin{aligned}
\frac{ch}{L_h}\|\chi_{F,N}u\|^2
\le{}&C_N\|P_{h,\varepsilon}u\|\,\|u\|
+C_Nh\|\Gamma_{F,N}u\|^2\\
&+C_N\left(\frac{\sqrt h}{L_h}+\frac h{\rho_N}+h^2\right)
\mathfrak W(u)\,\|u\|
+o_N(h/L_h)\|u\|^2 ,
\end{aligned}}
\tag{4}
$$

where \(L_h=\log(1/h)\) and
\(P_{h,\varepsilon}=\tfrac12(hD)^{\mathsf T}G(hD)+\mathcal V_4+hF-\varepsilon h^{4/3}\).
There is no spectator momentum assumption in (4).

For factor-localized vectors with negligible factor collar, the \(ch/L_h\) residual floor follows if

$$
\mathfrak W(u)\le d_N\sqrt h\,\|u\|
\tag{5}
$$

with sufficiently small \(d_N>0\). Conversely, normalized target-residual vectors with positive factor mass and negligible collar must have \(\mathfrak W(u)\ge c_N\sqrt h\). Conventional configuration widths \(W=O(h^{1/4})\) fit this threshold, while the factor width in (1) can be much larger.

This is a fixed-axis theorem and a valid full-operator weighted alternative. A global small moment relative to one axis is generally incompatible with rotation covariance at nonzero amplitude. The final section explains why merely averaging these estimates over axes does not prove a wider saturated gap. The existing saturated all-normal \(h^{1/4}\) result is not enlarged by that averaging argument.

## Exact fixed factor

Fix the axis \(e_z\). The configuration fixed space of
\(\mathrm{SO}(2)_{e_z}\times\mathrm{SO}(6)\) is

$$
F=\operatorname{span}\{s_0,a_0,c_0\},
\qquad
s=Qs_0+W_s,\quad a=Ze_z+W_a,\quad c=Ce_0+W_c,\quad b=W_b.
\tag{6}
$$

Here \(s_0\) has shear matrix \(\operatorname{diag}(1,1,-2)/\sqrt{12}\), and \(e_0\) is the unit cubic tensor with polynomial
\((2z^3-3zx^2-3zy^2)/\sqrt{10}\). The complementary dimensions are \(4,2,6,30\), respectively.

The exact scalar Hamiltonian on \(T^*F\) is

$$
\begin{aligned}
p_F={}&
\frac12p_Q^2-\frac{3\mu}{4}p_Z^2-\frac\mu2p_C^2
+\frac\kappa4Q^4-\frac4{75}Z^4+\frac{12}{25}C^4\\
&-\frac{18\mu}{5}Q^2C^2-\frac4{175}Z^2C^2.
\end{aligned}
\tag{7}
$$

The zonal coefficient \(12/25\) is the accepted pure-spin-three coefficient. The two mixed coefficients are the accepted axial weight-zero entries. The complementary kinetic form is exactly

$$
T_W=\tfrac12|p_{W_s}|^2-\tfrac\mu2|p_{W_c}|^2
-\tfrac{3\mu}{4}|p_{W_a}|^2+\tfrac14|p_{W_b}|^2.
\tag{8}
$$

The group has no invariant vector in \(W\), so invariance of the full potential excludes every term linear in \(W\), at every \(F\)-point. Thus \(T^*F\) is a full-gradient invariant scalar submanifold.

The scalar quartic is separately even in \(s,c,a,b\). Indeed, conjugation and time reflection first give \(c\)-parity; the central perpendicular rotation gives \(b\)-parity; their combination with time reflection gives \(a\)-parity; quartic homogeneity then gives \(s\)-parity. Together with the accepted vanishing \(s^2a^2\) tensor, this gives the exact decomposition

$$
\begin{aligned}
\mathcal V_4(F,W)={}&V_F(F)+V_W(W)
+Q^2R_Q(W)+Z^2R_Z(W)+C^2R_C(W)\\
&+QC\,R_{QC}(W)+ZC\,R_{ZC}(W)\\
&+Q\,T_Q(W)+Z\,T_Z(W)+C\,T_C(W).
\end{aligned}
\tag{9}
$$

Every \(R\) is quadratic and every \(T\) cubic. In particular,
\(R_{QC}=O(|W_s||W_c|)\) and
\(R_{ZC}=O(|W_a||W_c|)\). There is no claim that the cubic \(T\)'s vanish.

The full Clifford term splits as

$$
hQ\mathcal F_1(s_0)
+h\bigl(\mathcal F_1(W_s)+\mathcal F_r(W_b)\bigr).
\tag{10}
$$

Both factors act on the same full Clifford module. A scalar operator acting only in \(F\) commutes exactly with the entire \(W\)-operator, including its unbounded kinetic energy and its matrix term. This is an operator identity, not a projection onto a quantum reducing scalar channel.

## Actual mixed coefficient

The nonzero coefficient (2) can be obtained by a new contraction of the already accepted tensor, without recomputing its periodic cell. Put

$$
S_0=\frac{\operatorname{diag}(1,1,-2)}{\sqrt{12}},
\qquad S_{13}=\frac{e_{13}+e_{31}}2,
\tag{11}
$$

and let \(e_1\) have the normalized tensor polynomial
\(3x(4z^2-x^2-y^2)/\sqrt{60}\). Substitute
\(S=QS_0+uS_{13}\) and \(c=Ce_0+ve_1\) into

$$
\mathcal V_{s^2c^2}
=36\mu(-I_1+3I_2-I_3),\quad
I_1=\operatorname{tr}S^2n_c,\quad
I_2=\operatorname{tr}(S^2Q_c),\quad
I_3=\sum_i[\operatorname{tr}(SC_i)]^2.
\tag{12}
$$

The respective \(QCuv\) coefficients are

$$
[QCuv]I_1=0,\qquad
[QCuv]I_2=-\frac1{15\sqrt2},\qquad
[QCuv]I_3=-\frac2{5\sqrt2}.
\tag{13}
$$

For the last identity, the four vectors
\(h_{\alpha\beta,i}=\operatorname{tr}(S_\alpha(e_\beta)_i)\) are

$$
h_{00}=-3e_z/\sqrt{30},\quad h_{01}=-e_x/\sqrt5,\quad
h_{10}=-e_x/\sqrt{10},\quad h_{11}=4e_z/\sqrt{60}.
\tag{14}
$$

Use \(2(h_{00}\cdot h_{11}+h_{01}\cdot h_{10})\), then substitute (13) in (12). This proves (2). It reaches the unclassified cubic weight-one block, rather than only the known bounded weight-two block.

For another concrete degree check, using \(S_{13}\), \(e_0\), and the weight-two tensor with polynomial \(3z(x^2-y^2)/\sqrt6\), the coefficient of \(Cu^2v\) is \(-18\mu/\sqrt{15}\). Thus the \(C\,T_C(W)\) term in (9) really occurs.

The coefficient (2) shows that the derivative of a mixed coefficient in a selected-pair direction need not vanish on the axial torus. It does not prove that its full homological equation is insoluble. Such an equation would involve the actual weight-one spectator cocycle; selected-pair hyperbolicity alone gives no bound for that additional transport.

## Finite normalization inside the factor

At \(C=p_C=0\), the two positive oscillator actions have an exact center Hamiltonian

$$
h_c(J_Q,J_Z)=a_QJ_Q^{4/3}-a_ZJ_Z^{4/3},
\qquad a_Q,a_Z>0.
\tag{15}
$$

The negative canonical \(Z\)-frequency is retained. On compact positive-action windows the center flow is \((\theta,J)\mapsto(\theta+t\,\partial_Jh_c(J),J)\); its differential and each fixed derivative grow at most polynomially in \(t\).

Use the smooth expanding and contracting pair from the preceding axial note, normalized to be symplectic duals with positive smooth rate \(\lambda(\theta)\ge\lambda_0>0\). Its canonical completion includes the quadratic action correction associated with the moving frame. Put

$$
I=J-J_*,\qquad
w=(I_Q,I_Z,X,\Xi),\qquad
\deg w=1,\quad\deg\theta=0.
\tag{16}
$$

The initial factor Hamiltonian is

$$
p_F=h_c(J_*+I)+\lambda(\theta)X\Xi+O_\perp(3).
\tag{17}
$$

At transverse degree \(j\), the principal homological operator is

$$
\mathcal L_j
=\omega\cdot\partial_\theta+
\lambda(\theta)(X\partial_X-\Xi\partial_\Xi),
\qquad \omega=\partial_Jh_c(J_*).
\tag{18}
$$

In particular,
\(-X\Xi\,\partial_\theta\lambda\cdot\partial_I G_j\)
and the angle/action bracket with the quadratic part of \(h_c\) have degree \(j+1\), not \(j\).

On a monomial \(f(\theta)I^\alpha X^a\Xi^b\), equation (18) acts through
\(\omega\cdot\partial_\theta+(a-b)\lambda(\theta)\).
If \(a>b\), invert by backward integration; if \(a<b\), invert by negative forward integration:

$$
G_{j,+}=\int_0^\infty P_{j,+}\circ\Phi_{-t}\,dt,\qquad
G_{j,-}=-\int_0^\infty P_{j,-}\circ\Phi_t\,dt.
\tag{19}
$$

The multiplier is the exact scalar
\(\exp((a-b)\int_0^t\lambda(\theta+\omega s)\,ds)\).
The chosen direction contracts exponentially, while every fixed derivative adds at most a polynomial factor. Thus (19) gives smooth real coefficients without dividing by a frequency or imposing a small-divisor hypothesis. This removes unequal powers even when both \(X\) and \(\Xi\) are present.

Keep every equal-power term. A finite induction through degree \(N\) gives an actual finite canonical map with

$$
\begin{aligned}
p_{F,N}={}&h_c(J_*+I)+\lambda(\theta)J\\
&+\sum_{j=3}^N
\sum_{\substack{k\ge1\\|\alpha|+2k=j}}
b_{\alpha k}(\theta)I^\alpha J^k
+R_{N+1},\qquad J=X\Xi,
\end{aligned}
\tag{20}
$$

where \(R_{N+1}=O_N(|w|^{N+1})\), with differentiated bounds. Pair brackets of degrees \(j,k\) have degree at least \(j+k-2\); angle/action brackets have degree at least \(j+k-1\). These inequalities make the induction triangular.

The reflection \((C,p_C)\mapsto(-C,-p_C)\) makes every generator pair-even and of pair degree at least two. Each finite map fixes the center cylinder exactly. In particular its restriction remains (15). It also follows that transformed \(Q,Z\) are pair-even and transformed \(C\) is pair-odd.

Every map acts only in \(F\). Consequently the exact degrees two and three in \(W\) in (9) are preserved, and no inversion involving the unclassified spectator dynamics enters (19).

## Quantum weighted alternative

Use the same bounded even pair logarithm as in the preceding note. The positive quadratic commutator has size \(ch/L_h\). The retained equal-power terms in (20) are a subset of the [finite mixed-word estimate](recurrent-torus-mixed-commutator.md): they contribute a relative \(O_N(\rho)\) error, plus its finite quantum remainder. The rate \(\lambda(\theta)\) commutes with the pair logarithm exactly.

The scalar remainder has the exact heat-functional-calculus bound

$$
\|i[\operatorname{Op}_h(R_{N+1,\rho}),A_h]\|
\le C_N\frac{\sqrt h\,\rho^N}{L_h}.
\tag{21}
$$

The full factor matrix variation costs \(O_N(h^{3/2}/L_h)\), and fixed quantum transfer errors cost \(O_N(h^2)\). Choosing (1), then \(\epsilon_N\) small, absorbs (21) with a fixed fraction of the quadratic uncertainty constant.

For a transformed coefficient in (9), its selected-pair derivative is uniformly bounded on a fixed neighborhood. Pair-even coefficients in fact have derivative \(O_N(\rho)\), but the \(QC\), \(ZC\), and \(C\) coefficients need not. The exact heat commutator therefore gives the safe interior bound

$$
\left|\langle u,i[V_{\mathrm{mix}},A_{F,h,N}]u\rangle\right|
\le C_N\left(\frac{\sqrt h}{L_h}+\frac h\rho+h^2\right)
\mathfrak W(u)\,\|u\|.
\tag{22}
$$

The \(h/\rho\) term retains the factor-cutoff commutator: an individual mixed coefficient does not generate a vector field tangent to the axial torus. It must not be dropped. Polynomial multiplication in \(W\) commutes with the factor logarithm, which is why (22) requires only configuration moments. The unchanged spectator kinetic energy and Clifford term commute with the pushed scalar factor observable exactly. Conjugating an unbounded spectator operator approximately is unnecessary and would introduce an unjustified error.

For arbitrary compact smooth full-fiber vectors, symmetrically localizing the factor observable gives the bounded quadratic collar term \(Ch\|\Gamma_{F,N}u\|^2\). Pair the resulting commutator with the original residual and use (22); this proves (4).

The same statement holds in the actual minimal domain whenever (3) is finite. For fixed \(h\), the commutator is a bounded operator plus finitely many \(W\)-polynomials of degree two or three times bounded factor operators. Thus the bounded observable sends such a vector into the maximal adjoint domain. The minimal–maximal adjoint pairing supplies the identity directly, as in [the spectator-threshold domain argument](recurrent-torus-spectator-threshold.md#actual-domain-alternative). No weighted core approximation or extension at infinity is assumed.

At (1),

$$
\frac{h/\rho_N}{\sqrt h/L_h}
=\frac{\sqrt h\,L_h}{\rho_N}\longrightarrow0.
\tag{23}
$$

Equations (4) and (23) prove (5) and its converse with small factor collar. A slow diagonal of the fixed-\(N\) statements can make the factor radius subpolynomial while its moment threshold has size \(h^{1/2+o(1)}\); this requires choosing the cutoffs, constants, and negligible collar together. No convergent normal form or fixed-radius estimate is asserted.

## Saturation obstruction

The fixed-axis conclusion must not be mistaken for a rotation-invariant narrowing of every spectator coordinate. Averaging scalar observables over the compact group preserves covariance, but does not by itself turn the weighted hypothesis (5) into small distance from the saturated axial family.

One precise attempted improvement exposes the issue. Let \(n\in S^2\), let \(\chi_{F,n}\) cut the corresponding factor at radius \(\rho\), and let \(\chi_{W,n}\) cut its full complementary phase coordinates at radius \(\tau\). Define

$$
X_n=\operatorname{Op}_h^w(\chi_{F,n}\chi_{W,n}),\qquad
\overline C_h=\tau^{-2}\int_{S^2}X_nA_{F,n}X_n\,dn.
\tag{24}
$$

For \(\tau=d h^{1/4}\), \(\rho\ge\tau\), the normalized observable is bounded. Indeed, the nonvanishing spin-one pair \((a,p_a)\) restricts contributing axes to two caps of area \(O(\tau^2)\). This remains true on supports of differentiated cutoffs. Hence the averaged symbol

$$
b_h(z)=\tau^{-2}\int_{S^2}(\chi_{F,n}\chi_{W,n})^2(z)\,dn
\tag{25}
$$

has derivatives \(O(\tau^{-|\alpha|})\) and bounded quantization. The first Weyl correction to a symbol squared vanishes, so

$$
\tau^{-2}\int X_n^2\,dn
=\operatorname{Op}_h^w(b_h)+O(h^2\tau^{-6})
=\operatorname{Op}_h^w(b_h)+o(1).
\tag{26}
$$

The form inequalities \(-CX_n^2\le X_nA_{F,n}X_n\le CX_n^2\) prove boundedness of (24), without differentiating the critical logarithm. A cap lower bound also detects positive mass in the intended saturated anisotropic tube: varying the axis by \(\theta\) changes complementary coordinates by \(O(\tau+\theta)\), but factor projections only by \(O(\theta\tau+\theta^2)\). Thus a cap of radius \(c\tau\) remains inside the outer cutoffs when \(\rho\gg\tau^2\).

These facts do not control its commutator collar. Even for a phase point exactly on \(M_A\), axes at angle comparable to \(\tau\) lie in the transition collar of \(\chi_{W,n}\). That annulus has area comparable to \(\tau^2\). After the normalization in (24), its averaged collar mass can therefore remain of order one. It is not a genuine exterior tail of the saturated family. The available \(Ch\) collar bound then exceeds the desired \(ch/L_h\) positive term, and cannot be discarded.

Thus the averaged norm and positive mass calculation is valid, but it does not prove a saturated logarithmic gap or a larger saturated tube. A successful saturation extension needs cancellation of this artificial orientation collar, or a shared canonical construction with orientation as a base coordinate and an actual retained spectator moment. The fixed-axis normalization and exact coupling alternative above remain valid independently of that unresolved step.

The nonzero coefficient (2) also explains why a full spectator normal form is a distinct problem. Its homological transport contains the unknown weight-one cocycle in addition to the selected exponential factor. Without a bound on that transport, the integral in (19) cannot simply be reused for this mixed term. No actual resonance or impossibility theorem for that cocycle is claimed. The present method avoids that unproved inversion by keeping the explicit moment in (22).

## Shared classical lead

There is a more compatible classical starting point for a future saturated construction. The shared symplectic tube over the four-dimensional axial family has the split model

$$
T^*M_A\oplus N_{sa}^{8}\oplus E^{2}
\oplus C_{\mathrm{bad}}^{12}\oplus B_{\mathrm{bad}}^{60},
\tag{27}
$$

where superscripts denote real phase-space rank. Use split connections and the already constructed flat-sign selected pair \(E\). Locally \(E\) is an exact symplectic factor, and the submanifold \(C_{\mathrm{bad}}=B_{\mathrm{bad}}=0\) is symplectic. Its good directions include the full \(sa\) block, rather than a frozen orientation.

The actual \(sa\) Jacobi flow along the axial family is polynomially bounded. In the separate dimensionless oscillator times, its scalar blocks are two longitudinal equations \(y''+6q^2y=0\) and six transverse equations \(y''+2q^2y=0\). The respective solutions \(q'\) and \(q\) are antiperiodic over the coefficient period; unit Wronskian determinant then makes both multipliers \(-1\), with at most a two-dimensional Jordan block. Hence the first-order propagator and its inverse are \(O(1+|t|)\), uniformly over compact positive-amplitude windows. Each fixed parameter derivative is still polynomial. The induced good cocycle in (27) inherits these bounds.

Consequently the selected-pair charge \(a-b\) still supplies a convergent homological inverse for every unequal pair power in the pure-good finite jet. One must use the full induced \(sa\) Jacobi transport, including any mixed quadratic action/normal term; the fixed-factor operator (18) alone is insufficient here. Extending the good generators covariantly preserves the bad-zero submanifold. Connection curvature changes good motion only at second order in the bad variables. Exact \(b\)-parity and the vanishing selected-pair/bad-\(c\) quadratic variational block then give, after each fixed finite normalization,

$$
\begin{aligned}
H_N&=H_{\mathrm{good},N}
+L_N(g)\cdot C_{\mathrm{bad}}+O_N(|W_{\mathrm{bad}}|^2),\\
\partial_E L_N&=O_N(|w_{\mathrm{good}}|),\\
\partial_E R_{\mathrm{mix},N}
&=O_N\!\left(\rho|C_{\mathrm{bad}}|+|W_{\mathrm{bad}}|^2\right)
\qquad\text{when }|w_{\mathrm{good}}|\le\rho .
\end{aligned}
\tag{28}
$$

The allowed cubic selected-\(c\)/good-\(sa\)/bad-\(c\) term supplies the first weight in (28). This classical improvement does not establish a new quantum theorem. The bad coordinates in (27) are phase-space variables, including momenta, so the exact Cartesian multiplication argument proving (22) does not apply. A quantum estimate with these actual weights, together with compatible collar transfer on the shared tube, remains to be proved. No saturated residual bound beyond the previously established result is asserted.
