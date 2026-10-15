# Actual selected-vacuum compatibility in the quadratic slice

Status: the actual corrected physical projections control the dispersion of their modified Gaussian–Slater vacua with squared error of order $s^{-2}$. The complete slow-spinor space, complex Gaussian phase, graph Spin multiplier and physical cutoff are retained. Written 2026-10-16.

## Setting

Fix one slow geometry in the accepted buffered quadratic channel. All selected-spinor labels below use this same geometry, the same rectangular color basis, and the same orthonormal frame $E_b$ of $\ker L$. In particular, no label-dependent spatial coordinate rotation is made. Use

$$
h=(N^2-1)^{-1},\qquad s^2=(N^2-1)/N,\qquad
\lambda=hs,\qquad \varepsilon=h/s,\qquad
m=2k\ell=O_K(N).
\tag{1}
$$

The coarea density $j$ is independent of the selected spinor. After the common unitary $\psi\mapsto j^{1/2}\psi$, the fiber Hilbert space is

$$
\mathscr H=\mathscr S\widehat\otimes
L^2(\ker L)\widehat\otimes\mathscr F_f,
\tag{2}
$$

where $\mathscr S$ is the entire slow spinor module. Let $J_g:\mathscr S\to\mathscr H$ be tensoring with the actual normalized modified selected vacuum $\Omega_g$. Its Gaussian phase and actual Slater polarization are retained. Its fast parity is even. The graph Spin multiplier is $\mathsf U_g=e^{G_g}$, with the sign convention of the actual transformed charge. Thus its reconstructed bare physical column in (2) is

$$
V_g=\mathsf U_g^{-1}J_g.
\tag{3}
$$

All formulas are first written with uncut Gaussian columns. The accepted common interior fast cutoff, its positive Gram normalization, and its exponentially small errors are restored below. Every statement concerns the actual modified $E'_g$, including its Gauss-dependent correction. No result concerning the old unmodified common kernel is substituted for this oscillator.

## Exact overlap

The exact physical overlap is an operator on the full slow spinor module:

$$
K_{gh}=V_g^*V_h
=J_g^*\mathsf U_g\mathsf U_h^{-1}J_h.
\tag{4}
$$

Equivalently,

$$
K_{gh}=\int_{\ker L}
\overline{\Omega_{B,g}(t)}\Omega_{B,h}(t)
\left\langle\Omega_{F,g},
\mathsf U_g(t)\mathsf U_h(t)^{-1}\Omega_{F,h}
\right\rangle_f\,dt.
\tag{5}
$$

The fast matrix element in (5) leaves all slow Clifford operators in place. This is a Gaussian integral of a finite fermionic matrix, not a scalar Slater determinant after the graph rotation. The common density cancels exactly. The same formula with the actual cut Gaussian factors gives the exact cut overlap.

For comparison define the scalar unrotated overlap

$$
\kappa_{gh}=\langle\Omega_g,\Omega_h\rangle.
\tag{6}
$$

Write $d=\dim\ker L$, $M_g=M_g^t$ and $R_g=\operatorname{Re}M_g>0$, so that

$$
\Omega_{B,g}(t)=
\frac{\det(R_g)^{1/4}}{(\pi\varepsilon)^{d/4}}
\exp\!\left[-\frac{t^tM_gt}{2\varepsilon}\right].
\tag{7}
$$

Let $U_g$ be an orthonormal occupied frame in the common complex fast one-particle space, with its wedge phase chosen to give the actual Slater section. Then

$$
\kappa_{gh}
=\frac{2^{d/2}\det(R_g)^{1/4}\det(R_h)^{1/4}}
{\det(\overline M_g+M_h)^{1/2}}
\det(U_g^*U_h).
\tag{8}
$$

The Gaussian square-root branch is the continuous branch on matrices with positive real part. In particular,

$$
\boxed{
|\kappa_{gh}|^2
=\frac{2^d\sqrt{\det R_g\det R_h}}
{|\det(\overline M_g+M_h)|}
\det\!\left(P_g^FP_h^FP_g^F\bigm|_{\operatorname{ran}P_g^F}\right).
}
\tag{9}
$$

Here $P_g^F=U_gU_g^*$. Formula (9) is phase independent, retains the imaginary Gaussian matrix, and is directly computable from the actual finite oscillator matrices at the fixed geometry.

## Graph estimate

The exact graph map is

$$
T_g(z)=-C_{f,g}L^*\mathcal A_0^{-*}Z(z)^*C_{s,g}^*.
\tag{10}
$$

It is linear in $z$, has rank $O(m)$, and satisfies $\|T_g(z)\|\le C|z|$. Put

$$
X_{1,g}=
\begin{pmatrix}0&-T_g^*\\T_g&0\end{pmatrix}.
\tag{11}
$$

For the canonical graph rotation, up to the common sign fixing the Spin convention,

$$
X_g=\log O(T_g)
=X_{1,g}\frac{\arctan\sqrt{-X_{1,g}^2}}
{\sqrt{-X_{1,g}^2}}.
\tag{12}
$$

Let $G_{1,g}$ be its linear Spin generator and put $\Delta_g=G_g-G_{1,g}$. The one-particle relation in (12) gives the exact pointwise commutation

$$
[G_g,G_{1,g}]=0,\qquad
e^{-G_g}=e^{-G_{1,g}}e^{-\Delta_g}.
\tag{13}
$$

This avoids any estimate on an evolved infinite-occupation vector.

Let $\Pi_{\le M,g}$ denote a fixed total occupation window for the actual Gaussian/Slater oscillator. The dimension-uniform bounds are

$$
\boxed{
\|G_{1,g}\Pi_{\le M,g}\|
\le C_M\sqrt{\varepsilon Nm}\le C_Ms^{-1/2},
\qquad
\|\Delta_g\Pi_{\le M,g}\|
\le C_Mm(\varepsilon m)^{3/2}=O(N^{-5/4}).
}
\tag{14}
$$

For the first bound, whiten the actual Gaussian position covariance and write the linear graph generator using boson creation/annihilation and fast-fermion creation/annihilation. Every coefficient is linear in the full slow Clifford family. Its total squared Euclidean coefficient norm is $O(Nm)$: for an orthonormal position basis, the rank and norm bounds in (10) give $O(m^2)\le O_K(Nm)$; the bounded covariance and fermion changes of basis preserve this bound. The complex Clifford inequality bounds the complete coefficient column by the square root of this sum. Pair creation is this column followed by boson symmetrization and fermion antisymmetrization. On occupation $(n,q)$ their factors are at most $\sqrt{(n+1)(q+1)}$. Pair annihilation follows by adjoint; the two mixed terms factor through the corresponding coefficient matrix and fixed-occupation creation/annihilation maps. They obey the same $C_M$ bound. No slow-spin dimension factor or unweighted sum of component operator norms is used.

For the second bound, $|\arctan x-x|\le Cx^3$ and $\operatorname{rank}X_{1,g}=O(m)$ give the full-spin pointwise estimate $\|\Delta_g(z)\|\le Cm|z|^3$. Fixed-occupation Gaussian multiplication gives $\||z|^3\Pi_{\le M,g}\|\le C_M(\varepsilon m)^{3/2}$. This relatively coarse estimate already suffices here.

In particular, the bare physical column obeys $\|V_g-J_g\|\le Cs^{-1/2}$. Consequently $\|K_{gh}-\kappa_{gh}I\|\le Cs^{-1/2}$. The next argument improves the relevant quadratic defect comparison by using fast parity rather than estimating this overlap difference directly.

## Dressed column

Use the actual finite trial

$$
Y_{0,g}=E_g'^\dagger B_{0,g},\qquad
\|Y_{0,g}\|\le Cs^{-1/2},
\tag{15}
$$

which is an odd boson–fermion pair column on the full slow module. The normalized reconstructed column is

$$
\widehat V_g=e^{-G_g}(J_g-Y_{0,g})
(I+Y_{0,g}^*Y_{0,g})^{-1/2}.
\tag{16}
$$

Define, algebraically,

$$
Y_{r,g}=Y_{0,g}+G_{1,g}J_g,
\qquad
W_g=(J_g-Y_{r,g})(I+Y_{r,g}^*Y_{r,g})^{-1/2}.
\tag{17}
$$

The column $Y_{r,g}$ is odd, has occupation two, and has norm $O(s^{-1/2})$. Thus $W_g$ is an isometry. This definition is sufficient for the proof. The leading-source ledger also identifies the graph contribution in $Y_0$ as $-G_1J$, but no termwise source cancellation is needed for (17).

The actual comparison is

$$
\boxed{\ \|\widehat V_g-W_g\|\le C/s.\ }
\tag{18}
$$

Indeed, (14) implies

$$
\|G_{1,g}^2J_g\|+\|G_{1,g}Y_{0,g}\|\le C/s.
\tag{19}
$$

The unitary Taylor formula gives
$\|(e^{-G_1}-I+G_1)J\|\le\frac12\|G_1^2J\|$ and
$\|(e^{-G_1}-I)Y_0\|\le\|G_1Y_0\|$.
By (13), replacing $e^{-G_1}$ by $e^{-G}$ on either finite-band column costs at most its $\Delta$ norm. Therefore

$$
\|e^{-G_g}(J_g-Y_{0,g})-(J_g-Y_{r,g})\|\le C/s.
\tag{20}
$$

Both positive normalization factors in (16)–(17) differ from the identity by $O(s^{-1})$, proving (18). All estimates are operator bounds on the entire slow module.

For clarity, the exact benchmark overlap itself retains an operator correction:

$$
W_g^*W_h
=N_g\left(\kappa_{gh}I+Y_{r,g}^*Y_{r,h}\right)N_h,
\qquad N_g=(I+Y_{r,g}^*Y_{r,g})^{-1/2}.
\tag{21}
$$

The cross terms vanish by the common fast parity, including when $g\ne h$. There is no partial-trace cyclicity or scalarization of $Y_{r,g}^*Y_{r,h}$.

## Scalar dispersion

At the fixed geometry let $w_g\,dg$ be any probability measure on the active labels, and define the fast density operator

$$
\Phi_0=\int w_g|\Omega_g\rangle\langle\Omega_g|\,dg,
\qquad d_0=1-\|\Phi_0\|.
\tag{22}
$$

It is positive trace class with trace one. Its dispersion has the exact pair formula

$$
\boxed{
D_2:=\iint w_gw_h(1-|\kappa_{gh}|^2)\,dg\,dh
=1-\operatorname{Tr}\Phi_0^2,
\qquad d_0\le D_2\le2d_0.
}
\tag{23}
$$

The inequalities follow from
$\|\Phi_0\|^2\le\operatorname{Tr}\Phi_0^2\le\|\Phi_0\|$.
In particular, $d_0=0$ exactly when the actual unrotated modified vacuum lines agree for almost every active label. Formula (23) and the determinant expression (9) provide a scalar finite-matrix measure of their disagreement. This assertion alone does not identify its zero set with commuting block geometries.

## Parity coercivity

For $u\in\mathscr H$ write $u=u_++u_-$ in fast parity and set

$$
\delta_W(u)=\int w_g\|(I-W_gW_g^*)u\|^2\,dg.
\tag{24}
$$

Let $P_{0,g}=J_gJ_g^*$. The even range of $W_g$ lies in $\operatorname{ran}J_g$, so the exact identity

$$
(I-P_{0,g})\mathsf E_+(I-W_gW_g^*)u
=(I-P_{0,g})u_+
\tag{25}
$$

implies

$$
\delta_W(u)\ge d_0\|u_+\|^2.
\tag{26}
$$

The odd range satisfies $\|\mathsf E_-W_g\|\le Cs^{-1/2}$. Therefore

$$
\delta_W(u)\ge
\bigl(\|u_-\|-Cs^{-1/2}\|u\|\bigr)_+^2.
\tag{27}
$$

For large $N$, splitting according to $\|u_+\|^2\ge\|u\|^2/2$ or its complement gives

$$
\boxed{\ \delta_W(u)\ge c\,d_0\|u\|^2.\ }
\tag{28}
$$

The constant is independent of the slow-spin dimension and of the number or continuity of labels. For example $c=1/8$ works once the constant in (27) times $s^{-1/2}$ is at most $1/(2\sqrt2)$.

Set $\widehat P_g=\widehat V_g\widehat V_g^*$ and
$\widehat\delta(u)=\int w_g\|(I-\widehat P_g)u\|^2dg$.
By (18), the triangle inequality in the label direct integral gives

$$
\boxed{
\widehat\delta(u)\ge
\left(\sqrt{c d_0}-\frac C s\right)_+^2\|u\|^2,
\qquad
d_0\|u\|^2\le C\widehat\delta(u)+Cs^{-2}\|u\|^2.
}
\tag{29}
$$

Thus a dressed physical packet that is simultaneously captured by the selected channels forces the scalar dispersion of the actual modified Gaussian/Slater lines to be small with an $s^{-2}$ floor. The graph Spin multiplier is retained in the physical projections throughout; it is not discarded at the larger $s^{-1}$ quadratic cost.

## Packet interface

The actual reconstruction estimate supplied by the [corrected quadratic packet calculation](core-quadratic-vacuum-compatibility.md) is

$$
\widehat\delta(u)\le
C\left(\mathcal Q/\lambda+s^{-2}\|u\|^2\right),
\tag{30}
$$

after its scalar selected-charge and channel sum. Combining it with (23) and (29), pointwise in the slow geometry before integration, gives

$$
\boxed{
\int d_0(b)\,\|u(b)\|^2\,db
\le C\left(\mathcal Q/\lambda+s^{-2}\mathcal M\right),
\qquad
\int D_2(b)\,\|u(b)\|^2\,db
\le C\left(\mathcal Q/\lambda+s^{-2}\mathcal M\right).
}
\tag{31}
$$

Here $\mathcal M=\|u\|^2$, and the precise scalar-row weights and summed physical form are those of that packet calculation. In particular, outside $d_0(b)\le\tau$, the retained norm is at most
$C\tau^{-1}(\mathcal Q/\lambda+s^{-2}\mathcal M)$.
The proof uses the pointwise weight measure only algebraically and differentiates no selected-spinor label or spectral projector.

The new [actual cubic-spinor source](core-quadratic-spinor-curvature.md), read in full for integration, proves for the actual bounded scalar frame weights

$$
d_0(b)\ge c\min\{1,\mathfrak C(b)\},\qquad
\mathfrak C(b)=\sum_{j=1}^9
\|x\longmapsto Z(E_bx)^*\mathcal F_j\|_{\rm HS}^2,
$$

where $(\mathcal F_j)_i=-[b_i,b_j]$ in the source convention. Therefore (31) gives the additional physical consequence

$$
\boxed{
\int\min\{1,\mathfrak C(b)\}\|u(b)\|^2\,db
\le C\left(\mathcal Q/\lambda+s^{-2}\mathcal M\right).
}
$$

The full $\mathfrak C$ moment is controlled on $\{d_0\le1/8\}$. This is transverse curvature action on the actual normal slice; no equivalence with the entire internal curvature is needed or asserted.

## Common band

Independently of any geometric characterization, the exact averaged physical projection

$$
\widehat A=\int w_g\widehat P_g\,dg
\tag{32}
$$

is a positive contraction. For $0<\tau<1$ define
$\mathcal P_\tau=1_{[1-\tau,1]}(\widehat A)$. Then

$$
\|(I-\mathcal P_\tau)u\|^2
\le\tau^{-1}\widehat\delta(u),
\qquad
\int w_g\|(I-\widehat P_g)\mathcal P_\tau u\|^2dg
\le\tau\|\mathcal P_\tau u\|^2.
\tag{33}
$$

Since $\operatorname{Tr}\widehat A=\dim\mathscr S$,
$\operatorname{rank}\mathcal P_\tau\le\dim\mathscr S/(1-\tau)$.
This is an actual physical common band. It need not be one vacuum line tensored with all slow spinors, and no differentiability or canonical-energy bound for its spectral projector is asserted. Its nonzero spectrum can equivalently be constructed from the exact operator-valued Gram kernel $\widehat V_g^*\widehat V_h$ on the weighted label direct integral.

## Cutoff and scope

The common buffered fast cutoff commutes with the graph Spin multiplication and with fast parity. Cutting the uncut finite-occupation columns changes their norms, moments, and positive Gram factors by the accepted exponential error. Consequently (18), (29), and (31) hold for the actual normalized cut columns, with those errors absorbed in $C/s$ or $Cs^{-2}$. Formula (9) uses the full Gaussian overlap; its difference from the corresponding cut scalar overlap is exponentially small. Alternatively one can keep the weighted Gaussian integral exactly before making that comparison.

The phase, full slow-spin space, and actual Gauss contribution inside $J_g,Y_{0,g}$ are retained. The construction is equivariant under the common residual block group. The new transverse-curvature consequence uses the separate actual-modified-spinor source identified above. The old component-slice common-kernel obstruction is not used to supply that estimate or to identify the full zero set.

This proof uses the accepted own-unit quadratic-slice and finite-source results at their stated scope. One existing helper supplied the fixed-occupation graph estimate and the exact logarithm commutation. That helper also ran an exploratory finite-matrix numerical probe before returning to the analytic graph calculation; no numerical result is used here. No unchanged-proof audit, other-unit source, partner-linked source, excluded batch-30 material, or forum action was used.

The helper also made one exploratory finite-matrix numerical probe before being redirected to the analytic graph estimate. That probe supplies no premise or evidence for any statement in this draft; the proof and its constants are analytic.

## Fifty-eighth-batch continuation

The [vacuum-geometry continuation](core-quadratic-vacuum-geometry.md) gives a rank-independent pairwise scalar overlap bound in the complete weighted child curvature, a common approximate modified-fast vacuum, and a two-sided scalar dispersion theorem. The full physical projection comparison keeps the odd trial and its stated floor. The [paid canonical collar](core-quadratic-curvature-collar.md) provides shrinking curvature support after filtering with an explicit mass-compatible cost.
