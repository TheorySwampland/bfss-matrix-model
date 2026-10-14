# Nested binary balanced form

Date: 2026-10-14. Batch: 039. Status: a local SU(3) balanced common-form estimate on an unbounded SU(2) child cone, retaining the complete external Gauss metric. The child input is the charge-uniform [ungauged SU(2) balanced form](su2-ungauged-balanced-form.md). The new derivation awaits independent review. The [entry](../ENTRY.md) was read in full. Global gluing and spectral consequences are separate.

## Result

Use original physical units and the intrinsic binary coordinate

$$
X=C(c)+B+Y,\qquad R=|c|,\qquad e=c/R,\qquad
\sum_i c_iY_i=0.
\tag{1}
$$

Here $C$ is scalar on the two blocks, $B$ is the entire traceless SU(2) child, and $Y$ is cross-block. Fix small $\epsilon>0$ and a finite external fast radius $K_f$. Work on

$$
\mathcal U=\{R>R_0,\quad |B|<\epsilon R,\quad |Y|<K_f\}.
\tag{2}
$$

There is no fixed upper bound on $|B|$ and no inverse child gap. The physical space has its full residual gauge equivariance; the child is not assumed to be a gauge singlet by itself.

Let $\Phi_s^{(2)}$ be the global ungauged child deformation. Its relevant properties, for a fixed child tube parameter $K_c$, are

$$
\Phi_s^{(2)}(B)=e^sB+\delta_s(B),\quad
|\delta_s(B)|\le C|s|K_c,\quad
\|D\Phi_s^{(2)}-I\|+\|D^2\Phi_s^{(2)}\|\le C|s|.
\tag{3}
$$

The map and its Jacobian coefficients are holomorphic in $s$ on a fixed disk. Define the nested prescription

$$
\Psi_s:(C,B,Y)\longmapsto
(e^sC,\Phi_s^{(2)}(B),e^{-s/2}Y).
\tag{4}
$$

It preserves the intrinsic singleton projector and outer direction for small real $s$: the transverse condition remains zero, and the scalar binary maximum stays nondegenerate in the fixed small relative cone. It is gauge- and Spin(9)-equivariant, with a holomorphic parameter continuation in the local bundle coordinate.

For $\epsilon$ sufficiently small and $R_0$ sufficiently large, the pullback of the actual physical Hamiltonian form by (4), including its exact density, extends to a holomorphic common closed sectorial form on the Dirichlet physical form domain of (2). Uniformly there,

$$
\boxed{
|q_s[u]-q_0[u]|
\le C|s|\bigl(q_0[u]+C\|u\|^2\bigr).
}
\tag{5}
$$

The constants depend on the fixed tube and chart margins, not on an exhaustion of the child. The reference norm uses the ungauged child form, the horizontal outer kinetic form, and the child-dependent external fast form below. A scalar-center oscillator cannot replace that last form uniformly.

## Exact external quadratic form

Put $b=C+B$ and

$$
K_i=\operatorname{ad}(b_i)|_{\mathfrak n},\qquad
\kappa(B)^2=\sum_{i<j}|[B_i,B_j]|^2.
\tag{6}
$$

Use the real bracket and trace metric, so $K_i$ is real skew. In an outer transverse frame, $Y_e=0$. The cross-block gap gives

$$
\|K_e^{-1}\|\le C/R,\qquad
\|K_i\|\le CR,\qquad
\|[K_i,K_j]\|\le C\kappa(B).
\tag{7}
$$

The exact frozen longitudinal substitution from the physical Gauss constraint is

$$
P_a=p_{Y_a}\quad(a\ne e),\qquad
P_e=-K_e^{-1}\sum_{a\ne e}K_a p_{Y_a}.
\tag{8}
$$

Consequently the fast kinetic form is

$$
T_G=\frac12\langle p_Y,G(b)p_Y\rangle,\qquad
G=I+\mathsf D\mathsf K^{-1}\mathsf K^{-*}\mathsf D^*,
\tag{9}
$$

where $\mathsf K w=[w,b_e]$ and $\mathsf D w=\Pi_{e^\perp}[w,b]$. The coefficient $G-I=O(|B|^2/R^2)$ is retained exactly.

For each real supercharge spinor $v$, use the accepted fast-slice charge with (8):

$$
E_v(b)=
\sum_i\theta_f(\gamma^iv)\cdot P_i
-\sum_{i<j}\theta_f(\gamma^{ij}v)\cdot
(K_iY_j-K_jY_i).
\tag{10}
$$

Define

$$
\boxed{
H_{\rm ext}(b)=\frac1{16}\sum_{\alpha=1}^{16}E_\alpha(b)^2
=T_G+\frac12\|J_bY\|^2+\widetilde M(b)\ge0,
}
\tag{11}
$$

where $(J_bY)_{ij}=K_iY_j-K_jY_i$. The scalar mixed momentum-position term vanishes under the spinor trace. Commutators of the linear momentum and position coefficients produce the finite fast-fermion matrix $\widetilde M$. Positivity holds on the entire fast Clifford fiber before central-torus neutrality is imposed. Restricting to neutral or residual SU(2) equivariant sections preserves it.

The actual potential and Yukawa terms split exactly as

$$
\begin{aligned}
V_4(C+B+Y)
&=V_B+\frac12\|J_bY\|^2+
\langle\mathcal F(B),\mathcal F(Y)\rangle+V_Y,\\
V_F(C+B+Y)
&=V_{F,2}(B)+V_{F,f}(b)+V_F(Y).
\end{aligned}
\tag{12}
$$

Here $\mathcal F(Z)_{ij}=-i[Z_i,Z_j]$ and $V_B=\frac12\|\mathcal F(B)\|^2$. The child and fast Yukawa terms act on their respective Clifford factors. The remaining $V_F(Y)$ is a finite mixed multiplier.

The finite discrepancy satisfies

$$
\|\widetilde M(b)-V_{F,f}(b)\|
\le C\frac{\kappa(B)}R.
\tag{13}
$$

Direct substitution of (8) into the Clifford contraction expresses its terms through $K_e^{-1}[K_i,K_j]$ and fixed gamma matrices. There is also a normalization-independent proof: the matrix difference is smooth and homogeneous of degree one in $b$, and vanishes for every commuting child, as shown below. Apply the rank-one-minor estimate in [covariant fast-line moment](covariant-fast-moment.md) to $R^{-1}(\widetilde M-V_{F,f})$ as a smooth function of $B/R$. Its Hessian is uniformly bounded, and its vanishing set contains every rank-at-most-one SU(2) tuple. This gives (13), retaining the actual child commutators.

Uniform oscillator coercivity gives

$$
c(T_Y+R^2|Y|^2)\le T_G+\frac12\|J_bY\|^2,\qquad
T_Y+R^2|Y|^2\le C(H_{\rm ext}+R).
\tag{14}
$$

The second bound uses $\|\widetilde M\|\le CR$. The variable $R$ commutes with all fast-fiber operators. This estimate is used only with a decaying coefficient or after assembling the full cancelling form.

## Root cancellation

For this calculation only, diagonalize a commuting child. The external roots have separation vectors $\lambda=c\pm\beta$. For one root let

$$
a=\lambda_e,\qquad z=\lambda_\perp,\qquad \omega=|\lambda|.
\tag{15}
$$

The exact longitudinal constraint and quadratic potential give

$$
G_\lambda=I+\frac{zz^T}{a^2},\qquad
A_\lambda=\omega^2I-zz^T,\qquad
\boxed{G_\lambda A_\lambda=\omega^2I.}
\tag{16}
$$

The constant change from the $e$-slice to the slice perpendicular to $\lambda$, with its positive density factor, gives the standard oscillator of frequency $\omega$. Its bosonic ground energy $8\omega$ cancels the fast-fermion ground energy $-8\omega$. In the original slice the Gaussian exponent is

$$
-\frac{\omega}{2}Y^TG_\lambda^{-1}Y.
\tag{17}
$$

Thus $\widetilde M=V_{F,f}$ on the commuting locus, and (11) contains the exact cancellation there. A noncommuting child need not have a common kernel of all $E_\alpha$; the proof uses their nonnegative average, not such a kernel.

Estimating $G-I$ against the scalar-center Gaussian instead produces the artificial cost $O(|B|^2/R)$. Equation (16) shows why that comparison fails already for a commuting child. Away from that locus, (11) is a smooth covariant operator on the entire child tuple and requires no internal diagonalization.

## Ungauged child form

Let

$$
q_2=T_B+V_B+V_{F,2}(B)\ge0
\tag{18}
$$

be the complete ungauged child form, tensoring with the external variables and Clifford space. Positivity follows from the spinor-traced charge identity; the gauge terms disappear because $\operatorname{tr}\gamma^i=0$. The [ungauged child companion](su2-ungauged-balanced-form.md) proves its balanced common-domain estimate with the full principal color-axis angular momentum in a positive base kinetic form.

The distinction is essential: residual SU(2) equivariance couples the child to an unbounded external orbital representation. The child estimate is first proved on the full kinematical Hilbert space with arbitrary spectator Hilbert space, then restricted to diagonal gauge-equivariant vectors. No representation-dependent constant or child singlet projection enters.

Since $R$ is an outer variable, it commutes with the complete child expression. On the compact physical core in (2),

$$
\begin{aligned}
\int R^{-1}(T_B+V_B)
&=\int R^{-1}q_2-\int R^{-1}V_{F,2}\\
&\le R_0^{-1}q_2+C\epsilon\|u\|^2.
\end{aligned}
\tag{19}
$$

The first line is an integrated form identity, and $|V_{F,2}(B)|\le C|B|\le C\epsilon R$. Nonnegativity of the ungauged child form holds at every fixed external coordinate. Equation (19) is not the false unweighted inequality $T_B+V_B\le Cq_2$ and needs no eigenfunction moment estimate. Since $\kappa\le C(V_B+1)$,

$$
\int\frac{\kappa(B)}R|u|^2
\le CR_0^{-1}q_2[u]
+C(\epsilon+R_0^{-1})\|u\|^2.
\tag{20}
$$

## Undeformed comparison

Let $t_C$ be the exact horizontal outer-center kinetic form and set

$$
q_{\rm ref}=q_2+t_C+q_{\rm ext},\qquad
q_{\rm ext}[u]=\langle u,H_{\rm ext}(C+B)u\rangle.
\tag{21}
$$

All three forms are nonnegative. Their sum does not require $H_{\rm ext}(B)$ to commute with the child kinetic operator.

The curvature term in (12) obeys

$$
\begin{aligned}
|\langle\mathcal F(B),\mathcal F(Y)\rangle|
&\le C\kappa(B)|Y|^2,\\
\left|\int\langle\mathcal F(B),\mathcal F(Y)\rangle|u|^2\right|
&\le C\epsilon^2q_{\rm ext}[u]
+C\int\frac{\kappa(B)}R|u|^2.
\end{aligned}
\tag{22}
$$

Multiply (14) by $\kappa/R^2$, which commutes with the fast operator, and use $\kappa/R^2\le C\epsilon^2$. Equation (20) controls the last term. The fermion discrepancy (13) has the same child bound. Both $V_Y$ and $V_F(Y)$ are bounded on $|Y|<K_f$.

The physical kinetic term retains the complete longitudinal square. The exact formula of [intrinsic tube kinetic comparison](intrinsic-tube-kinetic-comparison.md), in horizontal slow momentum, is

$$
\begin{aligned}
\xi_t&=p_Y,\\
\xi_\ell&=\mathsf H^{-*}
(S-\mathcal A^*p_{\rm h}-\mathsf D^*p_Y),\\
\xi_s&=p_{\rm h}-C_\ell^*\xi_\ell,\qquad
\mathsf H=\mathsf K-C_\ell\mathcal A.
\end{aligned}
\tag{23}
$$

The cross-block $S$ is the actual finite fermionic Gauss multiplier. Unbounded residual child orbital generators remain in $p_{\rm h}$ and the ungauged child form; they are not replaced by this $S$.

Put $a=|Y|$, $b=|B|$. The inverse identity gives

$$
\|\mathsf H^{-1}-\mathsf K^{-1}\|\le Ca^2R^{-3}.
\tag{24}
$$

Expanding the positive squares relative to $|p_{\rm h}|^2+\langle p_Y,Gp_Y\rangle$ gives

$$
\begin{array}{c|c}
\text{coefficient}&\text{bound}\\ \hline
\text{slow--slow}&Ca^2/R^2\\
\text{slow--fast}&Cab/R^2\\
\text{fast--fast}&Ca^2b^2/R^4\\
\text{slow spin}&Ca/R^2\\
\text{fast spin}&Cb/R^2\\
\text{spin square and density}&C_{K_f}/R^2 .
\end{array}
\tag{25}
$$

The density is the actual determinant $\det_{\mathbb R}(\mathsf K-C_\ell\mathcal A)$. Its logarithmic derivatives retain the uniform bounds of the intrinsic chart when $b$ grows up to $\epsilon R$. Density cross terms are integrated by parts first.

With $a\le K_f$ and $b\le\epsilon R$, a symmetric weighted estimate of the mixed term, followed by (14) and (19), yields

$$
|\mathcal E_{\rm kin}[u]|
\le \frac{C_{K_f}}{R_0}
(q_2[u]+t_C[u]+q_{\rm ext}[u])
+C_{K_f,\epsilon}\|u\|^2.
\tag{26}
$$

For example, the mixed coefficient is $O(K_f\epsilon/R)$, so it uses only $R^{-1}T_B$ and $R^{-1}T_Y$, controlled by (19) and (14). No order-one multiple of the uncancelled fast kinetic term is introduced.

Combining these estimates proves

$$
\boxed{
|q_0[u]-q_{\rm ref}[u]|
\le \left(C\epsilon^2+\frac{C_{K_f}}{R_0}\right)
q_{\rm ref}[u]+C\|u\|^2.
}
\tag{27}
$$

Choose $\epsilon$ first and $R_0$ next so the relative coefficient is below $1/2$. The shifted actual form and $q_{\rm ref}+\|u\|^2$ then define equivalent norms uniformly over the entire unbounded-child cone.

## Recursive cancellation

Write $\lambda=e^s$, $\mu=e^{-s/2}$. Under uniform slow scaling $b\mapsto\lambda b$, the longitudinal ratios and $G$ stay unchanged, while both terms in each fast charge scale by $\lambda^{1/2}$. Hence the differential pullback satisfies exactly

$$
H_{\rm ext}(\lambda b;\mu Y)
=\lambda H_{\rm ext}(b;Y).
\tag{28}
$$

The notation includes $p_Y\mapsto\mu^{-1}p_Y$ and its constant fast half-density. This groups the entire child-dependent external kinetic, potential, and fermion matrix.

The recursive child differs from $\lambda B$ only by the bounded $\delta_s$ in (3). On a fixed slightly larger relative cone,

$$
\partial_BG=O(R^{-1}),\qquad
\partial_B(J_b^*J_b)=O(R),\qquad
\partial_B\widetilde M=O(1).
\tag{29}
$$

These estimates persist in the small complex parameter disk. Equation (14) gives, on every fast occupation,

$$
\boxed{
|q_{\rm ext}^{\,s}[u]-e^sq_{\rm ext}[u]|
\le C|s|(R_0^{-1}q_{\rm ext}[u]+\|u\|^2).
}
\tag{30}
$$

No vacuum derivative estimate or treatment of the child as a slow symbol is involved.

The curvature increment is controlled because

$$
\|\mathcal F(\lambda B+\delta_s)-\lambda^2\mathcal F(B)\|
\le C|s|K_c|B|+C|s|^2K_c^2.
\tag{31}
$$

Its contraction with $\mathcal F(\mu Y)$ is bounded by

$$
C|s|\left(\epsilon R_0^{-1}q_{\rm ext}[u]
+(\epsilon+R_0^{-1})\|u\|^2\right).
\tag{32}
$$

The original curvature form carries the factor $\lambda-1$ and is controlled by (22). The fermion discrepancy is smooth and homogeneous of degree one: its homogeneous change is bounded by $C|s|\kappa/R$ and its bounded recursive increment by $C|s|K_c$.

The outer horizontal derivative scales exactly by $\lambda^{-1}$, since its frame depends only on the unchanged $e$. Child derivatives transform by the full inverse transpose of $D_B\Phi_s^{(2)}$, including the exact child half-density. Their leading expression is therefore the complete deformed ungauged child form $q_2(s)$.

The remaining kinetic coefficients in (25), after recursive substitution, have uniform holomorphic derivatives and agree with their undeformed values at $s=0$. The anchored kinetic difference obeys (26) multiplied by $C|s|$. The new bounded child-Jacobian gradients are multiplied by these same decaying coefficients. Weighted child kinetic terms use (19), without separating the unweighted cancelling terms in $q_2(s)$ on the completed domain.

On the actual compact physical core the full identity is consequently

$$
q_s-q_0=[q_2(s)-q_2]+(e^{-2s}-1)t_C
+(e^s-1)q_{\rm ext}+\mathcal R_s,
\tag{33}
$$

where

$$
|\mathcal R_s[u]|
\le C|s|\left[
\left(\epsilon^2+\frac{C_{K_f,K_c}}{R_0}\right)
q_{\rm ref}[u]+C\|u\|^2
\right].
\tag{34}
$$

The ungauged child common-form bound and (27) now prove (5).

## Closure

Take the closure of the compact physical core in $q_{\rm ref}+\|u\|^2$. This is the local Dirichlet restriction of the common reference form; all terms are equivariant and the diagonal physical gauge condition defines a closed subspace. Equation (27) identifies this domain with the actual local BFSS form domain after a fixed shift.

Polarization of (5) gives bounded sesquilinear perturbations on this space. For small complex $s$ their relative bound is below one, proving closedness and sectoriality on the same domain. Core coefficients are holomorphic with uniform local bounds, so approximation in the common norm extends holomorphy to every form-domain pair.

For real $s$, the result is the exact unitary coordinate pullback between the tube and its image, with the original orbit density and child half-density included. For complex $s$, real transposes are continued as transposes; analytic coefficients are not replaced by expressions involving $\bar s$. The cancellation (33) is made before closure, without separately extending infinite fast kinetic and Yukawa expectations.

## Scope

The estimate closes the local unbounded-child obstruction identified in [SU(2) balanced chart](su2-balanced-chart.md#su3-recursive-interface). The external fiber retains its full Gauss metric, while noncommuting discrepancies are controlled by child commutators and the nonnegative ungauged child form. Neither diagonalization of a noncommuting child nor an exhaustion of fixed compact-child estimates is used.

The scalar-center transverse slice differs from the root-orthogonal slice by a vertical gauge shear at a nonscalar commuting child. Equation (16) accounts for this in the physical kinetic energy. Comparing its ambient first jet with a regular commuting chart still requires gauge alignment; literal unaligned first-jet equality is not asserted.

The fixed external fast cutoff and binary cone have artificial boundaries. Removing them requires compatible chart deformation and physical IMS gluing. This note supplies a local analytic form, not an essential-spectrum formula, resonance continuation, absence of embedded eigenvalues, or resolution of the higher-rank point-spectrum assertion.
