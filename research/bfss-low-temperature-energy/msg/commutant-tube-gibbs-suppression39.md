# Actual Gibbs suppression of the commutant tube union

A scalar translation of the complete normal radius suppresses a deep canonical tube union over every nonprincipal commutant type. The physical constants are independent of block count, irreducible dimensions, and multiplicities. The proof retains the complete multiblock cycle term, induced base measure, normal connection, original signed Hamiltonian, and actual charged Gibbs state. A coherent two-branch channel incurs only \(\log2\) entropy loss.

The complete [entry](../ENTRY.md), [prescribed problem](../input/problem.md), and the three continuation 38 sources were reread. The geometric input is the [canonical commutant tube theorem](commutant-normal-tube39.md). The actual positive moment is [the growing-charge Gibbs estimate, (22)](growing-charge-gibbs-energy30.md). The argument extends the physical radial mechanism to arbitrary commutant types; it does not assume that low inertia alone supplies the required tube representation.

## Statement

Fix \(m,B_*>0\) and \(I=[\beta_-,\beta_+]\Subset(0,\infty)\). For \(N\ge2\), let \(E\subset\operatorname{ad}^{\otimes s}\) be irreducible with \(0\le s\le B_*N\). Use the original spaces and operators

\[
\begin{gathered}
d=N^2-1,\qquad \mathscr F_N=\Lambda^*(\mathbb C^8\otimes\mathfrak{sl}_N),\qquad
\mathcal H_E=[L^2(\mathbb R^{9d})\otimes\mathscr F_N\otimes E]^{SU(N)},\\
H_E=(T+V+M_m+\mathcal F)|_{\mathcal H_E},\qquad
T=-\frac{\Delta_X}{2N},\qquad M_m=\frac{Nm^2R_X^2}{2},\\
R_X^2=\sum_{J=1}^9\operatorname{Tr}X_J^2,\qquad
\rho_E=\frac{e^{-\beta H_E}}{\operatorname{Tr}_{\mathcal H_E}e^{-\beta H_E}},
\qquad \beta\in I .
\end{gathered}
\tag{1}
\]

There is no division by \(\dim E\), and \(\mathcal F\) is the complete original Yukawa multiplier.

At a tuple \(B\), let \(\mathcal A\) be its unital coefficient algebra and \(\mathcal C=\mathcal A'\) its commutant. An exact type is an unordered list of pairs \((n_\alpha,m_\alpha)\), with

\[
\begin{gathered}
\mathbb C^N=\bigoplus_{\alpha=1}^{r}
(\mathbb C^{n_\alpha}\otimes\mathbb C^{m_\alpha}),\qquad
B_J=\bigoplus_\alpha(B_J^\alpha\otimes I_{m_\alpha}),\qquad
N=\sum_\alpha n_\alpha m_\alpha,\\
\mathcal A=\bigoplus_\alpha(M_{n_\alpha}\otimes I_{m_\alpha}),\qquad
\mathcal C=\bigoplus_\alpha(I_{n_\alpha}\otimes M_{m_\alpha}),\\
a=\sum_\alpha n_\alpha^2,\qquad c=\sum_\alpha m_\alpha^2,\qquad
o=N^2-a-c+r,\qquad
D=8(N^2-a)+c-r,\qquad \kappa=\frac D{8N}.
\end{gathered}
\tag{2}
\]

The factors \(B^\alpha\) are irreducible and pairwise inequivalent at an exact-type base. The principal type, \(a=N^2,c=r=1,D=0\), is excluded. Every other type has \(N^2-a\ge2N-2\), hence \(D\ge8N\) and \(\kappa\ge1\). Indeed, for at least two factors the maximal sum of squares is \((N-1)^2+1\); for one proper factor its multiplicity is at least two, so \(a\le N^2/4\). The scalar-origin type is \(B=0\), \(a=r=1,c=N^2,D=9d\).

The traceless inertia kernel has dimension \(c-1\). For a nonzero exact-type base put \(q(B)=\sqrt{\lambda_c(\mathcal I_B)}\), the square root of its first positive inertia eigenvalue. At the scalar origin set \(q(0)=+\infty\). For a common fixed \(G>0\), the geometric theorem supplies the atlas

\[
\begin{gathered}
c_{\rm tube}=2^{-24},\qquad
\Gamma_{\tau,G}=\{B\text{ of exact nonprincipal type }\tau:q(B)>\sqrt G\},\\
\mathcal U_G=
\bigsqcup_\tau\{X=B+Y:B\in\Gamma_{\tau,G},\
Y\in N_B\Gamma_{\tau,G},\ |Y|<c_{\rm tube}\sqrt G\},\\
X\longmapsto(B,Y,\tau)\text{ is canonical and gauge equivariant},\qquad
\|S_Y\|\le4|Y|/\sqrt G .
\end{gathered}
\tag{3}
\]

At fixed type, the base is uniquely nearest in the entire closed witness-type locus, including degenerate competitors. Different strong types have disjoint tubes at this common \(G\). The type, \(D\), and \(\kappa\) are locally constant on this atlas. At the scalar origin the base is a point, its normal space is the entire original configuration space, and its atlas radius is still \(c_{\rm tube}\sqrt G\). The convention \(q=+\infty\) does not enlarge that radius.

Fix \(\delta=2^{-30}\), set \(G=F/(4N)\), and define

\[
\begin{gathered}
R_\kappa^2=\min\left\{\frac{\kappa e}{N},\delta^2G\right\},\qquad
\mathcal T_{N,e,F}
=\{X=B+Y\in\mathcal U_G:q(B)\ge2\sqrt G,\ |Y|\le R_\kappa\},\\
K_{N,e,F}(X)=\sqrt{\kappa(X)}\,\mathbf1_{\mathcal T_{N,e,F}}(X),
\qquad K_{N,e,F}=0\text{ outside }\mathcal T_{N,e,F}.
\end{gathered}
\tag{4}
\]

There are an absolute \(C_0\ge1\) and \(C_{m,I,B_*}<\infty\) such that

\[
\boxed{\begin{gathered}
N\ge2,\qquad e\ge1,\qquad C_0e\le F\le4N\\
\Longrightarrow\quad
\sup_{\substack{\beta\in I\\E\subset\operatorname{ad}^{\otimes s},\ s\le B_*N}}
\operatorname{Tr}\rho_E K_{N,e,F}
\le C_{m,I,B_*}\left[
\frac{e^{3/2}}{\sqrt F}+\frac{e^{3/2}}{\sqrt N}
+\frac1{N^2}+\frac{e}{FN^2}+\frac e{N^2}\right].
\end{gathered}}
\tag{5}
\]

The constants are independent of type, multiplicity, \(N,e,F,E,\beta\). In particular,

\[
\begin{gathered}
e_N\longrightarrow\infty,\qquad 0<F_N\le4N,\qquad
\frac{e_N^3}{\min\{F_N,N\}}\longrightarrow0\\
\Longrightarrow\quad
\sup_{\beta,E}\operatorname{Tr}\rho_E K_{N,e_N,F_N}\longrightarrow0.
\end{gathered}
\tag{6}
\]

The same bound controls the probability of the entire selected union because \(\kappa\ge1\). Fixed \(0<G\le1\), with \(F=4NG\), is allowed. The theorem includes balanced decompositions and nonabelian commutants. Its positive gap is the gap above the **entire** commutant kernel; every nonzero internal inertia eigenvalue is included in that requirement.

## Full normal geometry

All orthogonality, adjoints, and matrix dimensions below use the original ambient Hilbert--Schmidt metric, including its multiplicity weights. Let \(K\) be the unitary stabilizer of the base. Its fixed tuple space is \(\mathsf H=(\mathcal A_0)^9\), where the subscript imposes the global trace constraint. Remove the full normalizer Lie algebra, not only the stabilizer, and put \(\mathfrak m=(\mathcal A+\mathcal C)^\perp\) in the anti-Hermitian traceless generator convention. Define \(O_ZL=([L,Z_J])_J\). Then

\[
\begin{gathered}
\dim\mathsf H=9(a-1),\qquad \dim\mathfrak m=o=N^2-a-c+r,\\
T_B\Gamma_{\tau,G}=\mathsf H\mathbin{\oplus}O_B\mathfrak m,\qquad
N_B\Gamma_{\tau,G}=\mathsf H^\perp\cap\ker O_B^*,\\
\Gamma=O_B^*O_B|_{\mathfrak m}\ge GI,\qquad
\mathcal R=\operatorname{Tr}_{\mathfrak m}\Gamma^{-1}
\le\frac oG\le\frac D{8G}.
\end{gathered}
\tag{7}
\]

The tangent sum is orthogonal: for a fixed-algebra variation \(H\), its commutator with \(B\) is again in \(\mathcal A\), perpendicular to \(\mathfrak m\). Internal conjugations generated by \(\mathcal A\) already lie in \(\mathsf H\); removing the full normalizer prevents counting them twice. The normal dimension is \(9(N^2-1)-9(a-1)-o=D\). Since \(O_B\) sends the normalizer into \(\mathsf H\), normality in (7) implies the full identity \(\sum_J[B_J,Y_J]=0\), not merely its projection onto \(\mathfrak m\).

Write \(P_{\mathsf H}\) for the fixed tuple projection and define
\(M_Y=P_{\mathsf H}O_Y\), \(C_Y=O_B^*O_Y|_{\mathfrak m}\). Full normality and Jacobi make \(C_Y\) self-adjoint. Differentiating the chart \(e^L(B+H)e^{-L}\) gives the complete shape matrix

\[
\begin{gathered}
S_Y=
\begin{pmatrix}
0&-M_Y\Gamma^{-1/2}\\
-\Gamma^{-1/2}M_Y^*&-\Gamma^{-1/2}C_Y\Gamma^{-1/2}
\end{pmatrix},\\
\operatorname{Tr}S_Z^2
\le3\|O_Z\Gamma^{-1/2}\|_{\rm HS}^2
\le\frac{6N}{G}|Z|^2,\qquad
\operatorname{Tr}S_Z=0 .
\end{gathered}
\tag{8}
\]

The mixed second fundamental form is the normal projection of \([L,H]\); the orbit--orbit form is the normal projection of \([L,[L',B]]\). Their antisymmetric part is an orbit tangent, giving the displayed symmetric shape. The lower-right cycle block is retained for arbitrary type. Its Hilbert--Schmidt norm is bounded using the isometry \(O_B\Gamma^{-1/2}\); the two mixed blocks contribute two more copies of the same bound. The full color identity \(\sum_t\|[t,Z]\|^2=2N|Z|^2\) bounds the restricted generator sum and proves the last inequality without any type count.

Minimality has an invariant proof. The mean-curvature vector is fixed by the stabilizer \(K\). Every ambient \(K\)-fixed tuple is in \(\mathsf H\), which is tangent. The normal space consequently has no nonzero \(K\)-fixed vector, so the mean curvature vanishes. This proves the trace identity in (8), including nonabelian multiplicities.

On the canonical cone let \(\mathsf A_Y=I-S_Y\), \(J=\det\mathsf A_Y>0\), and \(\ell=\log J\). The Schur determinant retains the cycle term:

\[
\begin{gathered}
s_0:=\sup_{|Y|<c_{\rm tube}\sqrt G}\|S_Y\|
\le4c_{\rm tube}<\tfrac14,\qquad
P_Y=\Gamma+C_Y-M_Y^*M_Y\ge\tfrac12\Gamma,\\
J(Y)=\frac{\det_{\mathbb R}P_Y}{\det_{\mathbb R}\Gamma},\qquad
dX=J(Y)\,d\operatorname{vol}_{\Gamma_{\tau,G}}\,dY .
\end{gathered}
\tag{9}
\]

The lower bound for \(P_Y\) follows by taking the Schur complement of the positive matrix \(I-S_Y\). No block-parity cancellation or symmetry of the shape spectrum is assumed.

## Complete density derivative

Here is the row estimate that prevents a hidden multiplicity or tangent-dimension factor. Suppose \(\|V\Gamma^{-1/2}\|_{\rm op}\le v\). In a real orthonormal basis \(e_l\) of \(\mathfrak m\), put \(L_l=P_Y^{-1/2}e_l\) and \(V_l=VP_Y^{-1/2}e_l\). Then

\[
\begin{gathered}
\sum_l\|L_l\|_{\rm HS}^2\le2\mathcal R,\qquad
\sum_l|V_l\rangle\langle V_l|\le2v^2I,\\
\sum_J\left\|\sum_l L_lV_{l,J}\right\|_{\rm HS}^2
\le2Nv^2\sum_l\|L_l\|_{\rm HS}^2
\le4Nv^2\mathcal R,\\
\left\|Z\longmapsto2\operatorname{Tr}
(P_Y^{-1}O_Z^*V)\right\|
\le8v\sqrt{N\mathcal R}.
\end{gathered}
\tag{10}
\]

For the middle inequality, rearrange the coefficient array \(V_{l,J,ab}\) as a matrix with row index \((J,b)\) and column index \((l,a)\). Its squared operator norm is at most \(2Nv^2\): this is the partial trace, over one color index, of the positive row bound in the first line. Apply this matrix to each color row of \(L_l\) and sum. The same bound holds for \(\sum_lV_{l,J}L_l\). Their difference represents the commutator functional, and its factor two gives the last line. Complexifying the real Hilbert--Schmidt spaces preserves these bounds. Projections to the trace-constrained tuple or fixed-algebra tangent space only reduce the functional norm.

For free derivatives, keep the algebra frame fixed and temporarily extend \(C_Y\) by the symmetric part of \(O_B^*O_Y\). Direct differentiation of (9) gives

\[
\begin{gathered}
d_B\ell[H]
=2\operatorname{Tr}\!\left(P_Y^{-1}O_H^*(O_B+\tfrac12O_Y)\right)
-2\operatorname{Tr}\!\left(\Gamma^{-1}O_H^*O_B\right),\\
d_Y\ell[Z]
=2\operatorname{Tr}\!\left(P_Y^{-1}O_Z^*
(\tfrac12O_B-P_{\mathsf H}O_Y)\right),\\
\|d_B\ell\|+\|d_Y\ell\|\le C\sqrt{N\mathcal R}.
\end{gathered}
\tag{11}
\]

Indeed \(\|O_Y\Gamma^{-1/2}\|\le2|Y|/\sqrt G\), so the normalized factors in the first two lines have uniformly bounded operator norm on this cone. Equation (10), also with \(P_Y=\Gamma\), proves the last line. It estimates each complete functional at once; no sum of separate bounds over base directions is introduced.

For a base tangent \(\xi=H+O_BL\), the complete normal-parallel derivative in the moving algebra frame is

\[
\begin{gathered}
\Pi=I-P_{\mathsf H}-O_B\Gamma^{-1}O_B^*,\qquad
\widehat Y'=O_B\Gamma^{-1}O_Y^*H-\Pi[L,Y],\\
|\widehat Y'|
\le\frac{2|Y|}{\sqrt G}\bigl(|H|+|O_BL|\bigr),\qquad
|\nabla^h\ell|^2\le CN\mathcal R\le C\frac{ND}{G}.
\end{gathered}
\tag{12}
\]

To obtain the first line, differentiate \(P_{\mathsf H}\widehat Y=0\) and \(O_B^*\widehat Y=0\) in the moving frame. The orbit-tangent component is \(O_B\Gamma^{-1}O_Y^*H\). Vanishing of the ambient normal derivative then makes its remaining normal component \(-\Pi[L,Y]\). These are all components because the fixed-algebra component is zero. Gauge invariance of \(\ell\) eliminates a separate orbit derivative. Combining this formula with (11) proves the final bound for one full horizontal row.

Linearity of \(S_Y\), minimality, and (8) also give

\[
\begin{gathered}
\Delta_Y\ell=-\sum_{\nu=1}^{D}
\operatorname{Tr}(\mathsf A_Y^{-1}S_\nu\mathsf A_Y^{-1}S_\nu),\qquad
|\Delta_Y\ell|\le\frac{6ND}{G(1-s_0)^2},\\
|\nabla_Y\ell|^2\le
\frac{36N^2|Y|^2}{G^2(1-s_0)^2},\qquad
V_J=\frac{\Delta_Y\ell}{4N}+\frac{|\nabla_Y\ell|^2}{8N},
\qquad |V_J|\le4\frac DG .
\end{gathered}
\tag{13}
\]

For the gradient bound, replace \(\mathsf A_Y^{-1}\) by \(\mathsf A_Y^{-1}-I\) inside its trace against \(S_Z\), then use (8) twice. For the final numerical allowance, \(s_0<1/4\) bounds the Laplacian contribution by \(8D/(3G)\) and the gradient contribution by \(8N|Y|^2/G^2\le c_{\rm tube}^2D/G\), since \(D\ge8N\).

Flatten only the normal density, \(u=J^{1/2}\psi\), while retaining the induced base measure and the entire fixed Cartesian fermion and carrier frame. The exact original kinetic form is

\[
\begin{gathered}
T[\psi]=T_v[u]+T_h[u]+\int V_J|u|^2,\qquad
T_v[u]=\frac1{2N}\int|\nabla_Yu|^2,\\
T_h[u]=\frac1{2N}\int
\left|\mathsf A_Y^{-1}
\left(\mathcal Hu-\tfrac12\nabla^h\ell\,u\right)\right|^2,\qquad
T_v[u]+T_h[u]\le T[\psi]+4D/G\,\|\psi\|^2 .
\end{gathered}
\tag{14}
\]

Every displayed integral uses \(d\operatorname{vol}_{\Gamma_{\tau,G}}\,dY\). At the scalar origin, the base is a point, \(J=1\), \(S=0\), \(T_h=V_J=0\), and (14) is ordinary Euclidean kinetic energy. All formulas involving the empty orbit Gram are then omitted or read as zero.

## Invariant cutoff

On each nonzero fixed-type base, \(q=\sqrt{\lambda_c(\mathcal I_B)}\) is locally Lipschitz. Its orbit derivative is zero, while a fixed-algebra tuple variation changes the commutator row by operator norm at most twice that variation. Thus

\[
\begin{gathered}
|\nabla_\Gamma q|\le2,\qquad
\|D\pi(X)\|\le(1-4|Y|/\sqrt G)^{-1},\qquad
|\nabla(q\circ\pi)|\le4,\\
r(X)=|Y|=\operatorname{dist}(X,\mathcal R_\tau),\qquad
|\nabla r|\le1 .
\end{gathered}
\tag{15}
\]

Here \(\mathcal R_\tau\) is the closed witness-type locus from the geometric theorem. The distance assertion includes degenerate competitors. At the origin the gap cutoff below is constant, so no derivative of \(+\infty\) is taken.

Choose a fixed smooth angle \(\vartheta\), zero below one and equal to \(\pi/2\) above two. On the atlas set

\[
\begin{gathered}
\theta_g=\vartheta(q/\sqrt G),\qquad
\theta_g=\pi/2\text{ on the origin component},\qquad
\theta_r=\vartheta(r/R_\kappa),\\
\chi=\sin\theta_g\cos\theta_r,\qquad
\chi=0\text{ outside }\mathcal U_G,\qquad
\chi=1\text{ on }\mathcal T_{N,e,F},\\
\Omega_\tau=\{X\in\mathcal U_G:\text{type}(X)=\tau,\ r<2R_\kappa\},\\
\frac{|\nabla\theta_g|^2+|\nabla\theta_r|^2}{2N}
\le w_N:=C_\delta(e^{-1}+F^{-1})\quad\text{on }\Omega_\tau .
\end{gathered}
\tag{16}
\]

The radial cap contributes \(1/(NR_\kappa^2)\le1/e+4/(\delta^2F)\). The cutoff vanishes at the finite base-gap boundary and before the atlas boundary. Its zero extension is weakly Lipschitz. Type and \(\kappa\) are locally constant wherever it is nonzero; there is no derivative of a type indicator.

Put \(w_\kappa=\kappa^{-1/2}\le1\), \(f=\sqrt{w_\kappa}\chi\), extended by zero, and \(b=\sqrt{1-f^2}\). The angle identity supplies both the actual and auxiliary IMS bounds:

\[
\begin{gathered}
b^2+f^2=1,\qquad
|\nabla b|^2+|\nabla f|^2
=\frac{w_\kappa|\nabla\chi|^2}{1-w_\kappa\chi^2}
\le\frac{|\nabla\chi|^2}{1-\chi^2}
\le|\nabla\theta_g|^2+|\nabla\theta_r|^2,\\
0\le W_{b,f}:=\frac{|\nabla b|^2+|\nabla f|^2}{2N}\le w_N,\qquad
0\le W_\chi:=
\frac{|\nabla\chi|^2+|\nabla\sqrt{1-\chi^2}|^2}{2N}\le w_N .
\end{gathered}
\tag{17}
\]

The squared coefficient sum in \(\nabla(\sin\theta_g\cos\theta_r)\) is at most \(1-\chi^2\). Weak continuation covers \(\chi=1\), also if \(w_\kappa=1\). The invariant metric, not a chosen matrix-unit coordinate system, determines every derivative.

## Retained radial decrease

On \(\Omega_\tau\), set \(a_\kappa=2R_\kappa\). The whole source and image satisfy

\[
\begin{gathered}
r<a_\kappa,\qquad r'=r+a_\kappa<2a_\kappa
\le4\delta\sqrt G=2^{-28}\sqrt G<c_{\rm tube}\sqrt G,\\
a_\kappa^2\le4\kappa e/N,\qquad
a_\kappa\le2\delta\sqrt G\le2\delta<1,\qquad
\eta_\kappa=a_\kappa/\sqrt G\le2\delta .
\end{gathered}
\tag{18}
\]

Translate the entire \(D\)-dimensional normal radius by this constant on the type component, with the exact physical half-density:

\[
\begin{gathered}
(U_\tau\psi)(B+(r+a_\kappa)\omega)
=\left(\frac r{r+a_\kappa}\right)^{(D-1)/2}
\left(\frac{J(B,r\omega)}{J(B,(r+a_\kappa)\omega)}\right)^{1/2}
\psi(B+r\omega),\\
v=r^{(D-1)/2}u,\qquad c_D=(D-1)(D-3)/4,\\
T_v[\mathcal U_\tau u]-T_v[u]
=-\frac1{2N}\int[r^{-2}-(r+a_\kappa)^{-2}]
\bigl(|\nabla_\omega v|^2+c_D|v|^2\bigr)
\le-\mathcal G_\tau[u],\\
\mathcal G_\tau[u]\ge
\frac{3D^2}{128Na_\kappa^2}\|\psi\|^2
=\frac32\frac{N\kappa^2}{a_\kappa^2}\|\psi\|^2
\ge\frac38\frac{N^2\kappa}{e}\|\psi\|^2 .
\end{gathered}
\tag{19}
\]

The scalar \(\mathcal G_\tau\) is the \(c_D|v|^2\) part of the inverse-square integral. The radial derivative norm is unchanged, the angular derivative gives another decrease, \(c_D\ge D^2/16\), and \(r<a_\kappa\) gives the factor \(3/(4a_\kappa^2)\). This is an exact full-normal calculation, without a symmetry assumption on the state.

Every orthogonal normal connection commutes with this complete scalar radial map. Linearity of the shape gives
\(\|\mathsf A_{Y'}^{-1}\mathsf A_Y-I\|\le C a_\kappa/\sqrt G\).
Comparing the two complete horizontal squares in (14), with Young parameter \(0<\eta\le1\), yields

\[
\begin{aligned}
T[U_\tau\psi]-T[\psi]
\le{}&-\mathcal G_\tau[u]
+C(a_\kappa/\sqrt G+\eta)T[\psi]\\
&+C(1+\eta^{-1})D/G\,\|\psi\|^2 .
\end{aligned}
\tag{20}
\]

In detail, the target horizontal vector is \(\mathsf A_{Y'}^{-1}\mathsf A_Y\) times the source horizontal vector plus the difference of the two logarithmic-density drifts. Equation (12) bounds the squared norm of that drift row by \(CND/G\); the original kinetic coefficient makes its Young cost \(C(1+\eta^{-1})D/G\). The vertical potentials cost at most \(8D/G\). Replacing the remaining nonnegative source forms by (14) adds only the same scalar allowance. Thus the negative term keeps coefficient one; no target vertical energy is spent on a connection error.

## Original Hamiltonian budget

For the actual displacement \(\Delta\), \(|\Delta|=a_\kappa\le1\), the original multiplication estimates are

\[
\begin{gathered}
|V(X+\Delta)-V(X)|
\le3a_\kappa V(X)+10a_\kappa NR_X^2+3Na_\kappa^3,\\
M_m(X+\Delta)-M_m(X)
\le\tfrac12m^2a_\kappa NR_X^2+m^2Na_\kappa,\\
\|\mathcal F(X+\Delta)-\mathcal F(X)\|
\le\sqrt{32N(N^2-1)}\,a_\kappa .
\end{gathered}
\tag{21}
\]

These are estimates of the same signed Hamiltonian, with the entire physical coefficient fiber. Half-density transport preserves multiplication expectations exactly. Set \(\eta=\eta_\kappa\) in (20). Dividing its geometric scalar allowance by \(N\kappa^2/a_\kappa^2\) gives at most \(C[e/F+\sqrt{e/F}]\). Choose the absolute \(C_0\) so that \(F\ge C_0e\) absorbs at most half of the gain. Then

\[
\begin{gathered}
H_E[U_\tau\psi]-H_E[\psi]
\le-\frac3{16}\frac{N^2\kappa}{e}\|\psi\|^2
+C\frac{a_\kappa}{\sqrt G}T[\psi]
+C_m a_\kappa\bigl[(V+NR_X^2)[\psi]+N^{3/2}\|\psi\|^2\bigr],\\
w_\kappa a_\kappa/\sqrt G\le4\sqrt{e/F},\qquad
w_\kappa a_\kappa\le2\sqrt{e/N},\qquad
w_\kappa\kappa=\sqrt\kappa .
\end{gathered}
\tag{22}
\]

For the origin, the geometric scalar allowance is zero and the same relaxed bound applies. No state-dependent kinetic or multiplication mean was absorbed into a scalar in deriving (22).

## Coherent actual Gibbs comparison

At fixed \(N\) the type set is finite. Canonical uniqueness makes each radial map injective on its complete type source, and every image remains in the common atlas by (18). Different types have disjoint images. Thus all \(U_\tau\) assemble into one isometry \(U\) on the full source sum, extended as a partial isometry on the ambient space. It is isometric on the range of \(f\). The channel

\[
\sigma=b\rho_Eb+Uf\rho_EfU^*,\qquad
\operatorname{Tr}\sigma=1,\qquad
S(\sigma)\ge S(\rho_E)-\log2
\tag{23}
\]

acts on the unchanged \(\mathcal H_E\). Indeed \(\psi\mapsto(b\psi,Uf\psi)\) is an isometry into two slots. Pinching those slots and then using entropy concavity loses at most their binary entropy. The density is never measured by type or rank, and coherence between distinct types survives within its transported output. Overlap between the final unchanged and transported densities causes no problem.

For quadratic estimates only, put \(\chi_\tau=\mathbf1_\tau\chi\), \(f_\tau=\sqrt{w_\kappa}\chi_\tau\). Locality and the auxiliary partition in (17) give

\[
\begin{gathered}
\sum_\tau T[\chi_\tau\rho_E\chi_\tau]
\le\operatorname{Tr}\rho_ET+w_N,\qquad
\sum_\tau(V+NR_X^2)[\chi_\tau\rho_E\chi_\tau]
\le\operatorname{Tr}\rho_E(V+NR_X^2),\\
\sum_\tau\frac{a_\kappa}{\sqrt G}T[f_\tau\rho_Ef_\tau]
\le4\sqrt{\frac eF}\bigl(\operatorname{Tr}\rho_ET+w_N\bigr),\\
H_E+\frac{32(N^2-1)}{m^2}\ge T+V+\tfrac12M_m,\qquad
\operatorname{Tr}\rho_E(T+V+NR_X^2)\le C_{m,I,B_*}N^2 .
\end{gathered}
\tag{24}
\]

The weight is kept inside the kinetic coefficient before taking a maximum. These type sums evaluate local forms on disjoint open supports; they do not replace the density by a block-diagonal density. The last line is the original actual growing-charge Gibbs estimate and its coercivity consequence.

Exact IMS for \(b,f\), the transport bound (22), and (24) yield

\[
\begin{aligned}
\operatorname{Tr}\sigma H_E-\operatorname{Tr}\rho_EH_E
\le{}&-\frac3{16}\frac{N^2}{e}
\operatorname{Tr}\rho_E\sqrt\kappa\,\chi^2\\
&+C_{m,I,B_*}N^2\left[\sqrt{\frac eF}+\sqrt{\frac eN}\right]
+Cw_N .
\end{aligned}
\tag{25}
\]

The additional kinetic IMS cost has bounded coefficient \(O(\sqrt{e/F})\). The weighted Yukawa scalar is at most \(2N\sqrt e\), covered by the second positive allowance. Gibbs minimality on the original charged Hilbert space and (23) therefore give

\[
\begin{gathered}
0\le\beta(\operatorname{Tr}\sigma H_E-\operatorname{Tr}\rho_EH_E)
-[S(\sigma)-S(\rho_E)],\\
\operatorname{Tr}\rho_EK_{N,e,F}
\le\operatorname{Tr}\rho_E\sqrt\kappa\,\chi^2
\le C_{m,I,B_*}\left[
\frac{e^{3/2}}{\sqrt F}+\frac{e^{3/2}}{\sqrt N}
+\frac{ew_N}{N^2}+\frac{e\log2}{N^2}\right].
\end{gathered}
\tag{26}
\]

The lower inverse-temperature endpoint pays the entropy term. Substitution of (16) proves (5), and (6) follows directly.

## Finite kinetic corollary

Large normal dimension also gives a simpler estimate inside this same geometric core, without thermality. On any source \(\Omega_\tau\), ordinary flat Hardy and \(D\ge16\) give

\[
\begin{gathered}
T_v[u]\ge\frac{D^2}{16N}\int r^{-2}|u|^2,\\
r<2R_\kappa
\quad\Longrightarrow\quad
T_v[u]\ge
N^2\max\left\{\frac\kappa e,\frac{4\kappa^2}{\delta^2F}\right\}\|\psi\|^2,\\
|V_J|\le4D/G=128N^2\kappa/F,\qquad
T[\psi]\ge\frac{N^2}{4}
\left(\frac\kappa e+\frac{\kappa^2}{F}\right)\|\psi\|^2 .
\end{gathered}
\tag{27}
\]

The Jacobian allowance is at most \(32\delta^2/\kappa\) times the second Hardy floor. Since \(\kappa\ge1\), our fixed \(\delta\) absorbs it into half of that floor. The nonnegative horizontal term in (14) is retained. Half of the maximum then dominates one quarter of the displayed sum.

For any normalized physical density \(\omega\) with finite original kinetic mean, applying (27) to \(\chi_\tau\omega\chi_\tau\) and using the same auxiliary IMS gives

\[
\begin{gathered}
\operatorname{Tr}\omega
\left(\frac\kappa e+\frac{\kappa^2}{F}\right)
\mathbf1_{\mathcal T_{N,e,F}}
\le\frac{4\operatorname{Tr}\omega T}{N^2}+\frac{4w_N}{N^2},\\
\operatorname{Tr}\omega T\le C_TN^2,\quad L\ge1
\quad\Longrightarrow\quad
\Pr_\omega\{\mathcal T_{N,e,F},\ \kappa\ge L\}
\le4\left(C_T+\frac{w_N}{N^2}\right)
\min\left\{\frac eL,\frac F{L^2}\right\}.
\end{gathered}
\tag{28}
\]

The type-dependent multipliers are zero off the core. This is a geometric-core estimate, not a deduction of global low-inertia suppression from first moments. It complements the actual Gibbs argument for small \(\kappa\).

## Ordinary domain

The scalar cutoffs vanish at finite base-gap and outer radial boundaries. Positive truncation of \(f\) or \(\chi\), compact exhaustion inside the open source, and the weak-gradient estimates in (15)--(17) place their products in the ordinary source Dirichlet domains. The ambient complement \(b\) preserves the original form domain. Gauge averaging preserves every source and cutoff. The origin component has no base boundary.

At fixed rank and type, the normal origin has codimension \(D\ge8N>2\). Capacity approximation removes it from a compact test without imposing a physical boundary. Ordinary Hardy controls the inverse-square term, and closure retains the exact decrease (19) and the floor (27). The translated half-density has zero trace at its new inner boundary. The complete physical estimate (20), compact-base exhaustion, and ambient zero extension put each image in the original Hamiltonian form domain.

The type and \(\kappa\) are locally constant in the common canonical atlas. Restricting a cutoff product by type therefore introduces no interior interface derivative. The full normal connection, including its nonabelian stabilizer action, is orthogonal and commutes with scalar radial transport. The maps preserve all original fermion and external-carrier components and intertwine the gauge action. They need no internal matrix-unit label or carrier replacement.

Actual source means are finite by IMS and (24); transported means are finite by (22). Positive mass and the ambient oscillator lower bound give finite entropy to the finite-energy states used here. Finite spectral approximation justifies pinching, concavity, local form traces, and Gibbs minimality with the uniform bounds retained. The finite kinetic corollary needs only the kinetic closure argument, not a Gibbs state or finite Hamiltonian entropy.

## Scope

This theorem covers all nonprincipal exact commutant types in the common gapped deep atlas, including balanced decompositions, nonabelian multiplicities, and the scalar-origin component. It requires neither a distinguished large irreducible block nor a fixed number of weak directions. Its proof pays the original signed interaction and derives a weight bound for the actual unrestricted Gibbs denominator.

The positive-gap requirement concerns every nonzero base inertia eigenvalue. It is stronger in this respect than the [coarse tube theorem of continuation 38](coarse-tube-gibbs-suppression38.md), which allows arbitrary internal inertia in its small block and requires only a strong large block and strong cross space. The two estimates control different, overlapping regions; the present theorem does not automatically contain the entire earlier coarse union.

The radius cap and base-gap condition still restrict coverage. The result does not show that an arbitrary configuration with low inertia lies in one of these tubes, nor estimate the Gibbs weight of the remaining annulus, unresolved collisions, or an arbitrary all-low event. Even with the large-\(\kappa\) corollary, an additional actual coverage argument is needed to reach the previous charged heat-comparison regions. No unrestricted growing-charge comparison, complete rank defect, pressure uniqueness, prescribed rank or mass limit, or \(14/5\) law is established here.

## Verification

Lacia independently developed the full-normal all-block mechanism before consulting the existing focused reviewer. That reviewer checked both the arbitrary-block calculation and the conditional arbitrary-type physical budget before this source was written. The canonical geometry was separately developed and checked. The author and coordinating author freshly read the entire assembled source and the complete 33-display geometry. The same reviewer then completed a fresh audit of all 28 displays and every paragraph, the complete geometry, the complete 24-display actual-moment source, and the operative inherited interaction and domain estimates; its record is the [sole full-source review](commutant-tube-gibbs-suppression-review39.md). The author also freshly read the complete actual-moment source and both complete sole reviews. All these checks passed; the only requested source clarification states that the present and earlier coarse estimates control different, overlapping regions. This is shared development followed by a complete written audit, not blind independent rediscovery. This final provenance update changes no mathematical statement.
