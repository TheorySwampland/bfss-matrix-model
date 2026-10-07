# Signed dilation of the actual Gibbs state

A positive mixture of the complete normal dilations \(Y\mapsto2Y\) and \(Y\mapsto-2Y\), with probabilities \(3/4\) and \(1/4\), cancels the first-order horizontal metric change and every first-order multiplication change. The complete signed Yukawa change vanishes exactly. On the canonical commutant core, the resulting actual Gibbs probability bound requires square-scale separation, improving the cubic separation in the earlier translation argument. The probability here is unweighted; the earlier \(\sqrt\kappa\)-weighted theorem remains a separate result.

The complete [entry](../ENTRY.md), [prescribed problem](../input/problem.md), and committed continuation-39 journal were freshly read. The inputs are the [canonical commutant geometry](commutant-normal-tube39.md), the complete physical coordinate calculation in [commutant-tube Gibbs suppression](commutant-tube-gibbs-suppression39.md), and the actual positive moment in [growing-charge Gibbs energy, (22)](growing-charge-gibbs-energy30.md). The present proof does not assume coverage of the factor-two residual low-inertia event.

## Statement

Fix \(m,B_*>0\) and \(I=[\beta_-,\beta_+]\Subset(0,\infty)\). For \(N\ge2\), let \(E\subset\operatorname{ad}^{\otimes q}\) be irreducible with \(q\le B_*N\). Retain the original charged physical space, signed Hamiltonian, and unrestricted Gibbs density:

\[
\begin{gathered}
d=N^2-1,\qquad
\mathcal H_E=[L^2(\mathbb R^{9d})\otimes
\Lambda^*(\mathbb C^8\otimes\mathfrak{sl}_N)\otimes E]^{SU(N)},\\
H_E=T+V+M_m+\mathcal F,\qquad
T=-\Delta_X/(2N),\qquad
V=\frac N4\sum_{I,J}\|[X_I,X_J]\|_{\rm HS}^2,\qquad
M_m=\frac{Nm^2R_X^2}{2},\\
R_X^2=\sum_I\operatorname{Tr}X_I^2,\qquad
\rho_E=\frac{e^{-\beta H_E}}{\operatorname{Tr}_{\mathcal H_E}e^{-\beta H_E}},
\qquad \beta\in I .
\end{gathered}
\tag{1}
\]

There is no external-carrier normalization. The multiplier \(\mathcal F\) is the full original Yukawa operator.

At an exact-type base \(B\), use the original trace metric and put

\[
\begin{gathered}
\mathcal A=\bigoplus_{\alpha=1}^{r_0}
(M_{n_\alpha}\otimes I_{m_\alpha}),\qquad
\mathcal C=\mathcal A',\qquad N=\sum_\alpha n_\alpha m_\alpha,\\
a=\sum_\alpha n_\alpha^2,\qquad c=\sum_\alpha m_\alpha^2,\qquad
D=8(N^2-a)+c-r_0,\qquad \kappa=\frac D{8N}\ge1,\\
G=\frac F{4N},\qquad c_{\rm tube}=2^{-24},\qquad
\delta=2^{-30},\qquad
R_\kappa^2=\min\{\kappa e/N,\delta^2G\}.
\end{gathered}
\tag{2}
\]

The principal type \(D=0\) is excluded. For a non-scalar type, let \(q(B)=\sqrt{\lambda_c(\mathcal I_B)}\) be the square root of the first positive traceless inertia eigenvalue. At the scalar origin use \(q(0)=+\infty\), with the same fixed tube radius. The common-gap geometric theorem gives a disjoint canonical atlas

\[
\begin{gathered}
\mathcal U_G=\bigsqcup_\tau
\{B+Y:\ B\text{ has exact nonprincipal type }\tau,\quad
q(B)>\sqrt G,\quad
Y\in N_B\mathcal S_\tau,\ |Y|<c_{\rm tube}\sqrt G\},\\
\mathcal T_{N,e,F}=
\{B+Y\in\mathcal U_G:q(B)\ge2\sqrt G,\ |Y|\le R_\kappa\}.
\end{gathered}
\tag{3}
\]

The inverse \(X\mapsto(B,Y,\tau)\) is unique and gauge equivariant. The normal radius \(r=|Y|\) is distance to the entire closed witness-type locus. Type, \(D\), and \(\kappa\) are locally constant on the atlas. The scalar-origin component has \(D=9d\), \(J=1\), and no base direction.

With the absolute choice \(C_0=2^{20}\), there is \(C_{m,I,B_*}<\infty\) such that

\[
\boxed{\begin{gathered}
N\ge2,\qquad e\ge1,\qquad C_0e\le F\le4N\\
\Longrightarrow\quad
\sup_{\beta,E}\Pr_{\rho_E}\{\mathcal T_{N,e,F}\}
\le C_{m,I,B_*}\left[
\frac{e^2}{F}+\frac{e^2}{N}
+\frac1{N^2}+\frac e{FN^2}+\frac e{N^2}\right].
\end{gathered}}
\tag{4}
\]

The constants do not depend on the type, multiplicities, rank, charge representation, or displayed scale parameters. In particular,

\[
\begin{gathered}
e_N\longrightarrow\infty,\qquad 0<F_N\le4N,\qquad
\frac{e_N^2}{\min\{F_N,N\}}\longrightarrow0\\
\Longrightarrow\quad
\sup_{\beta,E}\Pr_{\rho_E}\{\mathcal T_{N,e_N,F_N}\}
\longrightarrow0 .
\end{gathered}
\tag{5}
\]

This includes fixed \(0<G\le1\), with \(F=4NG\).

## Complete density refinement

The following argument refines the complete horizontal logarithmic-density row, not just a derivative along a fixed algebra slice. Use the notation of the physical continuation-39 proof: \(\mathsf H=(\mathcal A_0)^9\), \(\mathfrak m=(\mathcal A+\mathcal C)^\perp\) in the anti-Hermitian generator convention, \(O_ZL=([L,Z_I])_I\), and

\[
\begin{gathered}
\Gamma=O_B^*O_B|_{\mathfrak m}\ge GI,\qquad
\mathcal R=\operatorname{Tr}_{\mathfrak m}\Gamma^{-1}
\le\frac D{8G},\\
M_Y=P_{\mathsf H}O_Y,\qquad C_Y=O_B^*O_Y,\qquad
P_Y=\Gamma+C_Y-M_Y^*M_Y\ge\tfrac12\Gamma,\\
S_Y=
\begin{pmatrix}
0&-M_Y\Gamma^{-1/2}\\
-\Gamma^{-1/2}M_Y^*&-\Gamma^{-1/2}C_Y\Gamma^{-1/2}
\end{pmatrix},\qquad
\mathsf A_Y=I-S_Y,\qquad
J(Y)=\frac{\det_{\mathbb R}P_Y}{\det_{\mathbb R}\Gamma},\qquad
\ell=\log J .
\end{gathered}
\tag{6}
\]

The entire normalizer has been removed from the orbit generators. The lower-right cycle block, induced base volume, and original multiplicity weights are retained. The established bounds are \(\|S_Y\|\le4r/\sqrt G\), \(\operatorname{Tr}S_Y=0\), and \(|V_J|\le4D/G\) for the normal half-density potential.

Write \(s=r/\sqrt G\). On the cone used below, \(s\le1/32\). Normalizing the Schur complement gives

\[
\begin{gathered}
\mathsf E=\Gamma^{-1/2}(P_Y-\Gamma)\Gamma^{-1/2},
\qquad \|\mathsf E\|\le2s+4s^2\le3s,\\
Q=\Gamma^{1/2}(P_Y^{-1}-\Gamma^{-1})\Gamma^{1/2}
=(I+\mathsf E)^{-1}-I,\qquad \|Q\|\le6s .
\end{gathered}
\tag{7}
\]

Here \(\|O_B\Gamma^{-1/2}\|=1\), \(\|O_Y\Gamma^{-1/2}\|\le2s\), and \(P_Y\ge\Gamma/2\) supply all constants.

The complete covariance-row estimate from continuation 39 says that the functional \(Z\mapsto2\operatorname{Tr}(P^{-1}O_Z^*W)\) has norm at most \(8v\sqrt{N\mathcal R}\) if \(P\ge\Gamma/2\) and \(\|W\Gamma^{-1/2}\|\le v\). It also applies with \(P=\Gamma\). Set \(W_0=O_B(P_Y^{-1}-\Gamma^{-1})\Gamma\); then \(\|W_0\Gamma^{-1/2}\|\le6s\). The free derivatives, with the algebra frame held fixed and the symmetric extension of \(C_Y\), are therefore

\[
\begin{gathered}
d_B\ell[H]
=2\operatorname{Tr}(\Gamma^{-1}O_H^*W_0)
+\operatorname{Tr}(P_Y^{-1}O_H^*O_Y),
\qquad \|d_B\ell\|\le56s\sqrt{N\mathcal R},\\
d_Y\ell[Z]
=2\operatorname{Tr}\!\left[
P_Y^{-1}O_Z^*(\tfrac12O_B-P_{\mathsf H}O_Y)\right],
\qquad \|d_Y\ell\|\le8\sqrt{N\mathcal R}.
\end{gathered}
\tag{8}
\]

The first line subtracts the inverse-Gram term before estimating it. The second normalized multiplier has norm at most \(1/2+2s\le1\). The covariance-row estimate uses the full coefficient array and its one-color partial trace, so no tangent-dimension or type-count factor enters.

For a unit base tangent \(\xi=H+O_BL\), the summands are orthogonal. The complete normal-parallel derivative in the moving algebra frame is

\[
\begin{gathered}
\Pi=I-P_{\mathsf H}-O_B\Gamma^{-1}O_B^*,\qquad
\widehat Y'=O_B\Gamma^{-1}O_Y^*H-\Pi[L,Y],\\
|\widehat Y'|\le2s(|H|+|O_BL|)\le2\sqrt2s|\xi|,\\
d_h\ell[\xi]=d_B\ell[H]+d_Y\ell[\widehat Y'],
\qquad
|\nabla^h\ell|\le80s\sqrt{N\mathcal R}.
\end{gathered}
\tag{9}
\]

The first term in \(\widehat Y'\) differentiates the orbit-orthogonality constraint; the second is the entire normal connection. Gauge invariance removes a separate derivative along the rotating algebra frame. Since \(56+16\sqrt2<80\), (8) proves the final bound. At the scalar origin these rows vanish and the empty Gram formulas are omitted.

Flatten only the normal density, \(u=J^{1/2}\psi\). The original exact kinetic form, with induced base volume retained, is

\[
\begin{gathered}
T[\psi]=T_v[u]+T_h[u]+\int V_J|u|^2,\qquad
T_v[u]=\frac1{2N}\int|\nabla_Yu|^2,\\
T_h[u]=\frac1{2N}\int
\left|\mathsf A_Y^{-1}
(\mathcal Hu-\tfrac12\nabla^h\ell\,u)\right|^2,
\qquad |V_J|\le4D/G,\qquad
T_h[u]\le T[\psi]+4D/G\,\|\psi\|^2 .
\end{gathered}
\tag{10}
\]

Every integral uses \(d\operatorname{vol}_{\mathcal S_\tau}\,dY\) and the full fixed Cartesian coefficient fiber.

## Cutoff and dilation

Choose a fixed smooth angle \(\vartheta\), zero below one and equal to \(\pi/2\) above two. On the common atlas put

\[
\begin{gathered}
\theta_g=\vartheta(q(B)/\sqrt G),\qquad
\theta_r=\vartheta(r/R_\kappa),\qquad
\chi=\sin\theta_g\cos\theta_r,\\
\theta_g=\pi/2\text{ on the scalar-origin component},\qquad
\chi=0\text{ outside the atlas},\qquad
\chi=1\text{ on }\mathcal T_{N,e,F},\\
\Omega_\tau=\{X\in\mathcal U_G:\operatorname{type}(X)=\tau,\ r<2R_\kappa\},
\qquad
\frac{|\nabla\theta_g|^2+|\nabla\theta_r|^2}{2N}
\le w_N=C_\delta(e^{-1}+F^{-1}).
\end{gathered}
\tag{11}
\]

The canonical projection and intrinsic gap bounds give \(|\nabla(q\circ\pi)|\le4\); the distance radius has gradient at most one. Thus \(1/(NR_\kappa^2)\le1/e+4/(\delta^2F)\) proves the last line. The zero extension is weakly Lipschitz and vanishes at finite base-gap and outer radial boundaries.

Use the weight \(w_\kappa=\kappa^{-1}\), and set \(f=\sqrt{w_\kappa}\chi\), \(b=\sqrt{1-f^2}\). The same angle calculation as before gives

\[
\begin{gathered}
b^2+f^2=1,\qquad
W_{b,f}:=\frac{|\nabla b|^2+|\nabla f|^2}{2N}\le w_N,\\
W_\chi:=
\frac{|\nabla\chi|^2+|\nabla\sqrt{1-\chi^2}|^2}{2N}\le w_N .
\end{gathered}
\tag{12}
\]

There is no derivative of the locally constant type or weight. Weak continuation covers \(\chi=1\), also when \(\kappa=1\).

On each \(\Omega_\tau\) define the two physical half-density maps by

\[
\begin{gathered}
(U_{\tau,+}\psi)(B+2Y)
=2^{-D/2}\left(\frac{J(B,Y)}{J(B,2Y)}\right)^{1/2}\psi(B+Y),\\
(U_{\tau,-}\psi)(B-2Y)
=2^{-D/2}\left(\frac{J(B,Y)}{J(B,-2Y)}\right)^{1/2}\psi(B+Y),\\
2r<4R_\kappa\le4\delta\sqrt G<c_{\rm tube}\sqrt G,
\qquad
T_v[\mathcal U_{\tau,\pm}u]=\tfrac14T_v[u].
\end{gathered}
\tag{13}
\]

Each map is an isometry on the complete source. Complete scalar dilation and central reflection commute with every orthogonal normal connection. They are regular through \(Y=0\); there is no translated inner boundary.

## Signed horizontal cancellation

Put \(p_+=3/4\), \(p_-=1/4\). The linearity \(S_{\pm2Y}=\pm2S_Y\) gives an exact scalar identity:

\[
\begin{gathered}
\frac{\frac34(1-2x)^{-2}+\frac14(1+2x)^{-2}}
{(1-x)^{-2}}
=1+\frac{3x^2(3-2x-4x^2)}{(1-4x^2)^2}
\le1+12x^2\qquad (|x|\le1/8),\\
\mathsf M:=\tfrac34\mathsf A_{2Y}^{-2}
+\tfrac14\mathsf A_{-2Y}^{-2}
\le(1+192s^2)\mathsf A_Y^{-2}.
\end{gathered}
\tag{14}
\]

All matrices in this comparison are functions of the same self-adjoint \(S_Y\), so scalar functional calculus applies. The signed first moment \(p_+2+p_-(-2)=1\) cancels its linear term.

Let \(b_Y^{\rm den}=\tfrac12\nabla^h\ell(Y)\), and use the common source horizontal covector \(\zeta=\mathcal Hu-b_Y^{\rm den}u\). Equation (9) at \(Y,\pm2Y\) and \(\|\mathsf A_{\pm2Y}^{-1}\|^2<2\) give

\[
\begin{gathered}
|b_{\pm2Y}^{\rm den}-b_Y^{\rm den}|
\le120s\sqrt{N\mathcal R},\\
\sum_{\pm}p_\pm T_h[\mathcal U_{\tau,\pm}u]-T_h[u]
\le194\int s^2\,dT_h[u]+2000D/G\,\|\psi\|^2 .
\end{gathered}
\tag{15}
\]

For clarity, \(dT_h[u]\) denotes the nonnegative integrand of \(T_h[u]\), including its measure and coefficient. The target horizontal covectors are \(\zeta+(b_Y^{\rm den}-b_{\pm2Y}^{\rm den})u\). Young's inequality with the pointwise parameter \(\eta=s^2\), followed by (14), bounds their kinetic coefficient by
\((1+s^2)(1+192s^2)\le1+194s^2\).
The drift allowance is at most
\(14400(1+s^2)\mathcal R<2000D/G\).
At \(r=0\), use the continuous limiting bound; both drift differences vanish. No target vertical kinetic energy is spent on this estimate.

Write \(s_{\max}^2=4R_\kappa^2/G\le16\kappa e/F\). Combining (10), (13), (15), and both Jacobian-potential bounds gives

\[
\begin{gathered}
\sum_\pm p_\pm T[U_{\tau,\pm}\psi]-T[\psi]
\le-\tfrac34T_v[u]+194s_{\max}^2T[\psi]
+2010D/G\,\|\psi\|^2,\\
T_v[u]\ge\frac{D^2}{16N}\int r^{-2}|u|^2
\ge\frac{N^2\kappa}{e}\|\psi\|^2,\qquad
2010D/G=\frac{64320N^2\kappa}{F},\\
F\ge2^{20}e
\quad\Longrightarrow\quad
\sum_\pm p_\pm T[U_{\tau,\pm}\psi]-T[\psi]
\le-\frac38\frac{N^2\kappa}{e}\|\psi\|^2
+3104\frac{\kappa e}{F}T[\psi].
\end{gathered}
\tag{16}
\]

The ordinary Hardy coefficient \((D-2)^2/(8N)\) is at least \(D^2/(16N)\), since \(D\ge8N\ge16\). On \(r<2R_\kappa\), its floor gives the second line. The numerical choice \(2^{20}\) absorbs less than half of the retained \(3/4\) Hardy decrease. The scalar-origin case has no geometric scalar allowance and satisfies the same relaxed bound.

## Original signed multiplication

In source coordinates \(X=B+Y\), the targets are \(X+hY\), with \(h=1\) of probability \(3/4\) and \(h=-3\) of probability \(1/4\). Their moments are

\[
\mathbb Eh=0,\qquad \mathbb Eh^2=3,\qquad
\mathbb Eh^3=-6,\qquad \mathbb Eh^4=21.
\tag{17}
\]

Use the ordered commutator arrays \(C_{IJ}=[X_I,X_J]\), \(L_{IJ}=[X_I,Y_J]+[Y_I,X_J]\), and \(Q_{IJ}=[Y_I,Y_J]\), with the real Hilbert--Schmidt pairing on those arrays. Then

\[
\begin{aligned}
\mathbb EV(X+hY)-V(X)
&=\frac N4\left[
3\|L\|^2+6\langle C,Q\rangle
-12\langle L,Q\rangle+21\|Q\|^2\right],\\
\|C\|&\le2R_X^2,\qquad
\|L\|\le4R_Xr,\qquad \|Q\|\le2r^2,\\
\mathbb EV(X+hY)-V(X)
&\le30Nr^2R_X^2+33Nr^4 .
\end{aligned}
\tag{18}
\]

The first-order quartic term cancels by \(\mathbb Eh=0\). The displayed commutator bounds give
\(72R_X^2r^2+96R_Xr^3+84r^4\) inside the \(N/4\) factor. The inequality
\(96R_Xr^3\le48R_X^2r^2+48r^4\) gives the last line.

The remaining original multipliers satisfy exact identities:

\[
\mathbb EM_m(X+hY)-M_m(X)=\frac32Nm^2r^2,
\qquad
\mathbb E\mathcal F(X+hY)-\mathcal F(X)=0.
\tag{19}
\]

The second identity is equality of the complete fixed-Cartesian fermion operators, because the original Yukawa multiplier is linear in \(X\). No absolute Yukawa bound or quartic mean is needed here. The physical half-density maps preserve multiplication expectations under change of variables, so (18)--(19) apply to every physical source vector with its full coefficient fiber.

Together with (16), they give the original averaged Hamiltonian budget

\[
\begin{aligned}
\sum_\pm p_\pm H_E[U_{\tau,\pm}\psi]-H_E[\psi]
\le{}&-\frac38\frac{N^2\kappa}{e}\|\psi\|^2
+3104\frac{\kappa e}{F}T[\psi]\\
&+\int\left(30Nr^2R_X^2+33Nr^4
+\tfrac32Nm^2r^2\right)|\psi|^2\,dX .
\end{aligned}
\tag{20}
\]

All signs and original coefficients have been retained. Individual transported energies are finite by the original multiplication bounds on this bounded displacement; their signed average has the stronger cancellation just proved.

## Coherent Gibbs comparison

At fixed \(N\), the type set is finite. Each sign separately assembles the canonical type maps into one isometry \(U_\pm\) on the source sum, extended as a partial isometry. Its images remain in the common atlas and are disjoint across types. The two signs may have overlapping images. Define

\[
\begin{gathered}
\sigma=b\rho_Eb+\tfrac34U_+f\rho_EfU_+^*
+\tfrac14U_-f\rho_EfU_-^*,\\
\operatorname{Tr}\sigma=1,\qquad
S(\sigma)\ge S(\rho_E)-\log3 .
\end{gathered}
\tag{21}
\]

Indeed, \(\psi\mapsto(b\psi,\sqrt{3/4}\,U_+f\psi,\sqrt{1/4}\,U_-f\psi)\) is an isometry into three slots. Pinching the slots and then forgetting the slot label loses at most their entropy, which is at most \(\log3\). The density is not measured by type, and its coherence between types survives within each transported branch.

For local quadratic estimates only, put \(\chi_\tau=\mathbf1_\tau\chi\) and \(f_\tau=\kappa^{-1/2}\chi_\tau\). Auxiliary IMS and the exact weight identities give

\[
\begin{gathered}
\sum_\tau T[\chi_\tau\rho_E\chi_\tau]\le
\operatorname{Tr}\rho_ET+w_N,\qquad
\sum_\tau\frac{\kappa e}{F}T[f_\tau\rho_Ef_\tau]
\le\frac eF(\operatorname{Tr}\rho_ET+w_N),\\
\kappa^{-1}r^2\le4e/N,\qquad
r^2\le4\delta^2G\le4\delta^2,\qquad
\operatorname{Tr}\rho_E(T+NR_X^2)\le C_{m,I,B_*}N^2 .
\end{gathered}
\tag{22}
\]

The kinetic weight is kept inside its coefficient before taking a maximum. The weighted quartic term is bounded by \(120e\,\operatorname{Tr}\rho_ER_X^2=O(eN)\). The weighted \(r^4\) term is at most \(528\delta^2e\), and the mass term at most \(6m^2e\). Thus the total signed multiplication allowance is \(O_m(eN)\). These local type sums do not replace the density by a type-diagonal density.

Exact IMS for \(b,f\), (20), and (22) now yield

\[
\operatorname{Tr}\sigma H_E-\operatorname{Tr}\rho_EH_E
\le-\frac38\frac{N^2}{e}\operatorname{Tr}\rho_E\chi^2
+C_{m,I,B_*}\left(\frac{N^2e}{F}+eN\right)+Cw_N .
\tag{23}
\]

Here \(e/F\le2^{-20}\) bounds the extra IMS coefficient. Gibbs minimality on the unchanged charged space, together with (21), proves

\[
\begin{gathered}
0\le\beta(\operatorname{Tr}\sigma H_E-\operatorname{Tr}\rho_EH_E)
-[S(\sigma)-S(\rho_E)],\\
\Pr_{\rho_E}\{\mathcal T_{N,e,F}\}
\le\operatorname{Tr}\rho_E\chi^2
\le C_{m,I,B_*}\left[
\frac{e^2}{F}+\frac{e^2}{N}
+\frac{ew_N}{N^2}+\frac{e\log3}{N^2}\right].
\end{gathered}
\tag{24}
\]

The lower inverse-temperature endpoint pays the entropy term. Substitution of (11) proves (4). The hypotheses of (5) imply \(F/e\to\infty\) and the quantitative range eventually, and every displayed error vanishes.

## Ordinary domain

The invariant cutoffs vanish at finite gap and outer radial boundaries. Positive cutoff truncation, compact exhaustion inside the open type sources, and the weak-gradient estimates place their products in the ordinary Dirichlet source domains. The complement \(b\) preserves the original form domain. Restriction by type introduces no interior derivative because the type is locally constant wherever a cutoff is nonzero.

The full normal maps \(Y\mapsto\pm2Y\) are smooth at the normal origin. Capacity approximation at codimension \(D>2\) justifies the Hardy calculation on punctured compact tests, and closure removes that auxiliary puncture. Dilation does not create an inner boundary. The complete kinetic comparison and ordinary zero extension at the outer source-image boundary place each transported vector in the original Hamiltonian form domain. Compact-base exhaustion and gauge averaging preserve these statements.

Every original fermion and carrier component is retained in its fixed Cartesian frame. Canonical equivariance and the scalar action on the entire normal fiber ensure gauge equivariance. The full normal connection, including its nonabelian action, commutes with both signs of the dilation. Actual source and transported means are finite by the moment and form estimates. Positive mass and the ambient oscillator lower bound give finite entropy to the finite-energy states in the three-slot comparison; finite spectral approximation justifies its entropy inequalities and Gibbs minimality.

## Limitation

Within convex mixtures of scalar dilations, the quadratic horizontal term cannot be canceled while retaining a strict normal kinetic decrease. Positivity here concerns the probability weights; the nonzero real dilation scales may be signed. Suppose \(z\) has a finitely supported probability law on nonzero real scales, with \(\mathbb Ez=1\) and \(\alpha=\mathbb Ez^{-2}<1\). Cauchy--Schwarz and expansion near \(x=0\) give

\[
\mathbb Ez^2\ge\frac1\alpha>1,\qquad
\mathbb E(1-zx)^{-2}-(1-x)^{-2}
=3(\mathbb Ez^2-1)x^2+O(x^3)
\tag{25}
\]

The first condition cancels the linear metric term. The kinetic multiplier is \(\alpha\), so its strict decrease forces a positive quadratic coefficient. Our two-point mixture is such a finite mixture. This observation concerns only this family of convex scalar channels; it does not obstruct a further actual-Gibbs cancellation or a different transport.

The theorem concerns the selected canonical core, with a gap above the entire commutant kernel and the capped deep normal radius. It does not supply geometric coverage or actual weight control for the remaining annulus, unresolved collisions, or the event \(\{\lambda_j\le e/N,\lambda_{8j}>2e/N\}\) outside known cores. The improved square scale does not prove that residual estimate. The earlier coarse theorem permits arbitrary internal small-block inertia and controls a different, overlapping region. The earlier \(\sqrt\kappa\)-weighted translation theorem and the present unweighted theorem have distinct conclusions.

No unrestricted charged-to-singlet heat comparison, complete rank defect, pressure uniqueness, prescribed full-sequence rank or mass limit, or low-temperature \(14/5\) law is obtained here.

## Verification

Lacia independently developed the signed geometric cancellation and refined complete density row before consulting the existing focused reviewer. The coordinating author observed the simultaneous signed multiplication cancellation; author and reviewer checked its exact polynomial independently. The same reviewer and coordinating author checked the complete mechanism, constants, original interaction budget, ordinary domains, and restricted scope before this source was written. The author and coordinating author then freshly read the entire assembled source. The same reviewer freshly audited every paragraph and all 25 displays, the complete 28-display physical dependency, the complete 33-display canonical geometry, and the complete 24-display actual-moment source; its record is the [sole full-source review](signed-dilation-gibbs-suppression-review40.md). The author freshly read that complete review. All checks passed. The coordinating author's sole precision edit explicitly describes a finitely supported law on nonzero real scales in the limitation; it changes no formula. This is shared development followed by separate complete written verification. The final provenance update changes no mathematical statement.
