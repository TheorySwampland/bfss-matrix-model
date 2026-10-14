# Multi-child ungauged normal form

Date: 2026-10-14. Batch: 044. Status: a conditional local common-form and individual-charge lemma for every fixed rank and coarse partition. The proof retains the complete coarse-orbit momentum and assumes the actual same-map ungauged charge theorem for each proper child. The new deduction awaits independent review. The [entry](../ENTRY.md) was read in full. This note does not prove a global deformation induction.

## Result and child hypothesis

Fix a rank \(N\), a partition \(N=n_1+\cdots+n_r\), \(r\ge2\), and coarse centers satisfying

$$
\sum_a n_ac_a=0,\qquad
\rho^2=\sum_a n_a|c_a|^2,\qquad
\min_{a\ne b}|c_a-c_b|\ge\delta\rho.
\tag{1}
$$

Let \(B_a\in\mathbb R^9\otimes\mathfrak{su}(n_a)\) be the complete Cartesian child; a singleton has no child variable. Work in a local tube

$$
\rho>R_0,\qquad
\sum_a|B_a|<\epsilon\delta\rho,\qquad |Y|<K.
\tag{2}
$$

The constants may depend on \(N\), the partition, \(\delta\), and fixed \(K\). There is no assertion of uniformity as \(N\to\infty\), no absolute child cutoff, and no angular or occupation cutoff.

For each proper child assume an equivariant real coordinate deformation with holomorphic parameter continuation,

$$
\Phi^{(n_a)}_s(B_a)=e^sB_a+\Delta_a(s,B_a),\qquad
\|\partial_{B_a}^j\Delta_a(s,\cdot)\|_\infty\le C_a|s|\quad(0\le j\le3),
\tag{3}
$$

on a fixed small complex disk, with uniformly invertible differential. Assume its actual half-density-pulled-back charges \(\widetilde Q_{a,\alpha}(s)\) are coefficientwise holomorphic on the compact core and obey

$$
\sup_{|s|<s_*}\sum_\alpha
\|\widetilde Q_{a,\alpha}(s)v\|^2
\le C_a\bigl(q_a^{\rm ung}[v]+C_a\|v\|^2\bigr).
\tag{4}
$$

The estimate must hold after tensoring with every spectator Hilbert space. A theorem only for child singlets, or only a holomorphic child form without its actual charge estimate, is not hypothesis (4). The [SU(2) ungauged construction](su2-ungauged-balanced-form.md) and the direct charge argument in equations (34a)--(34b) of the [double-singleton note](su4-double-singleton-form.md) supply this input for a rank-two child.

On the complete ungauged parent, including the coarse flag coordinate, the local map defined below has a common closed sectorial form domain \(\mathcal V\) and satisfies

$$
\begin{aligned}
|q_{N,s}[u]-q_{N,0}[u]|
&\le C|s|\bigl(q_{N,0}[u]+C\|u\|^2\bigr),\\
\sup_{|s|<s_1}\sum_{\alpha=1}^{16}\|Q_{N,\alpha}(s)u\|^2
&\le C\bigl(q_{N,0}[u]+C\|u\|^2\bigr).
\end{aligned}
\tag{5}
$$

Every \(Q_{N,\alpha}(s):\mathcal V\to L^2\) is a bounded holomorphic operator on a smaller disk. The real family is the exact ambient half-density pullback between the tube and its image collar. The estimates remain valid with arbitrary spectators and on invariant subspaces preserved by the equivariant map.

## External algebra and normal oscillator

Use the real bracket \([U,V]_{\mathbb R}=(UV-VU)/i\). Set

$$
b_i=\operatorname{diag}(c_{a,i}I_{n_a}+B_{a,i})_a,
\quad \mathfrak k=\mathfrak s\bigl(\bigoplus_a\mathfrak u(n_a)\bigr),
\quad \mathfrak n=\mathfrak k^\perp,
\quad d=\dim_{\mathbb R}\mathfrak n=N^2-\sum_a n_a^2.
\tag{6}
$$

The external operator \(K_i=\operatorname{ad}_{\mathbb R}(b_i)|_{\mathfrak n}\) acts on the \(ab\) matrix block by

$$
K_iZ=-i\bigl((c_a-c_b)_iZ+B_{a,i}Z-ZB_{b,i}\bigr).
\tag{7}
$$

For \(F_{a,ij}=[B_{a,i},B_{a,j}]_{\mathbb R}\), put
\(\kappa_a^2=\sum_{i<j}|F_{a,ij}|^2\) and \(\kappa=\sum_a\kappa_a\). Direct commutation gives

$$
[K_i,K_j]Z=-i(F_{a,ij}Z-ZF_{b,ij}),\qquad
\|K_i\|\le C\rho,\quad
\|[K_i,K_j]\|\le C\kappa,\quad
\kappa\le C\epsilon^2\delta^2\rho^2.
\tag{8}
$$

Thus simultaneous noncommutativity of two children creates the difference of their left and right curvatures; it creates no product of the two curvatures in this estimate.

On \(\mathbb R^9\otimes\mathfrak n\), define

$$
Lw=(K_iw)_i,\qquad S=L^*L=-\sum_iK_i^2,\qquad
\Pi_b=I-LS^{-1}L^*,\qquad N_b=\operatorname{Ran}\Pi_b.
\tag{9}
$$

For sufficiently small \(\epsilon\),
\(c_\delta\rho^2I\le S\le C_\delta\rho^2I\).
The normal space has dimension \(8d\). Let \(P\) be its Euclidean momentum and define the actual frozen normal charge

$$
E_\alpha
=\theta_f\cdot\sum_iP_i\otimes\gamma^i e_\alpha
-\theta_f\cdot\sum_{i<j}(K_iY_j-K_jY_i)\otimes\gamma^{ij}e_\alpha.
\tag{10}
$$

The same finite Clifford contraction as in the [normal calculation](su4-double-singleton-form.md#true-normal-frozen-form), with the arbitrary finite color space \(\mathfrak n\), gives

$$
\begin{aligned}
H_{\rm ext}=\frac1{16}\sum_\alpha E_\alpha^2
&=T_{N_b}+\frac12\|J_bY\|^2+\widetilde M_N\ge0,\\
\widetilde M_N-V_{F,f}(b)
&=-\frac i{16}\theta_f^T
\left[\sum_{k,i<j}K_kS^{-1}[K_i,K_j]
\otimes\gamma^k\gamma^{ij}\right]\theta_f,\\
\|\widetilde M_N-V_{F,f}(b)\|&\le C\kappa/\rho,\\
T_{N_b}+\rho^2|Y|^2&\le C(H_{\rm ext}+\rho).
\end{aligned}
\tag{11}
$$

Here \((J_bY)_{ij}=K_iY_j-K_jY_i\). The last inequality follows from the uniform scalar-center oscillator estimate and a small matrix perturbation in \(B/\rho\); the finite fermionic multiplier has norm \(O(\rho)\). Positivity is the averaged charge square on the entire fast Clifford module, before any residual gauge or torus restriction.

The exact potential expansion is

$$
V_N(b+Y)=\sum_aV_a+\frac12\|J_bY\|^2
+\langle F_B,\Pi_{\mathfrak k}\mathcal F(Y)\rangle
+\langle J_bY,\Pi_{\mathfrak n}\mathcal F(Y)\rangle+V_Y.
\tag{12}
$$

For every \(a\ne b\), the new external part is explicitly

$$
(\Pi_{\mathfrak n}\mathcal F(Y)_{ij})_{ab}
=-i\sum_{c\ne a,b}(Y_{i,ac}Y_{j,cb}-Y_{j,ac}Y_{i,cb}).
\tag{13}
$$

This includes every triangle, independently of its block sizes. Consequently the three corrections in (12) are bounded respectively by
\(C\kappa|Y|^2\), \(C\rho|Y|^3\), and \(C|Y|^4\).
The remaining Yukawa term \(V_F(Y)\) is bounded by \(C|Y|\); it may contain a purely external fermion bilinear.

## Scalar normal identification and full orbit

Let \(N_C\) and \(\Pi_C\) denote (9) with every child zero. The canonical isometry

$$
T_b=\Pi_b|_{N_C}
\left[(\Pi_C\Pi_b\Pi_C)|_{N_C}\right]^{-1/2}:N_C\longrightarrow N_b,
\qquad Y=T_by,
\tag{14}
$$

has unit fiber Jacobian and obeys

$$
\|T_b-I\|\le C\sum_a|B_a|/\rho,
\qquad \|\partial_b^jT_b\|\le C_j\rho^{-j}\ (j\ge1),
\qquad T_{\lambda b}=T_b.
\tag{15}
$$

Finite derivatives are taken on fixed angular patches of the separated center cone. In these coordinates the child derivatives are the ordinary independent Cartesian derivatives. The reference center derivative is horizontal for \(N_C\). The remaining normal connection is \(\Gamma_by\cdot p_y\), with \(\Gamma_b=O(\rho^{-1})\).

The ungauged ambient chart is the associated bundle
\(G\times_{K_0}\{(C,B,y)\}\), with \(G=SU(N)\) and
\(K_0=S(U(n_1)\times\cdots\times U(n_r))\).
Its coarse flag \(G/K_0\) has dimension \(d\). Let \(\eta\) be the full horizontal coarse covector for a fixed invariant connection on this bundle. It includes every orbital and representation contribution present in that description. It is not replaced by a finite fermion generator.

Put \(V=LS^{-1/2}\), and, for a coarse tangent \(w\in\mathfrak n\), write

$$
\mathcal A_0w=\Pi_{\mathfrak k}[Y,w]_{\mathbb R},\quad
\mathsf D_Yw=\Pi_b\Pi_{\mathfrak n}[Y,w]_{\mathbb R},\quad
\mathcal A_\ell w=V^*\Pi_{\mathfrak n}[Y,w]_{\mathbb R}.
\tag{16}
$$

All are \(O(|Y|)\). Normality differentiated in a slow direction gives
\(C_\ell\delta b=-S^{-1/2}(dL[\delta b])^*Y\), hence
\(C_\ell=O(|Y|/\rho)\). With \(C_t\) the normal connection, the exact differential has the matrix

$$
\begin{pmatrix}
I&0&\mathcal A_0\\
C_t&I&\mathsf D_Y\\
C_\ell&0&S^{1/2}+\mathcal A_\ell
\end{pmatrix}.
\tag{17}
$$

Set \(p_h=p_b-C_t^*p_y\) and
\(\mathsf H=S^{1/2}+\mathcal A_\ell-C_\ell\mathcal A_0\).
The exact ambient covectors are

$$
\xi_t=p_y,\qquad
\xi_\ell=\mathsf H^{-*}(\eta-\mathcal A_0^*p_h-\mathsf D_Y^*p_y),
\qquad
\xi_s=p_h-C_\ell^*\xi_\ell.
\tag{18}
$$

This is ordinary metric inversion, valid without a Gauss constraint. Define
\(k=S^{-1/2}\eta\) and the retained positive orbit form

$$
t_{\rm orb}[u]=\frac12\|ku\|^2,
\qquad
t_{\rm orb}\asymp\|\rho^{-1}\eta\,\cdot\,\|^2.
\tag{19}
$$

Since \(\mathsf H^{-*}S^{1/2}=I+O(|Y|/\rho)\), (18) is the reference covector triple \((p_b,p_y,k)\) plus coefficients \(O(|Y|/\rho)\) multiplying these same covectors. After (14), the independent slow covectors are \((p_{B_a},p_C^{\rm hor})\), with the additional \(O(|Y|/\rho)p_y\) connection. Thus the raw metric error is bounded by

$$
|\mathcal E_{\rm kin}[u]|
\le C_K\int\rho^{-1}
\left(\sum_aT_{B_a}+t_C^{\rm hor}+T_y+t_{\rm orb}\right)[u]
+C_K\|u\|^2.
\tag{20}
$$

The linear \(O(|Y|/\rho)\) orbit error is retained. The stronger physical estimate obtained by substituting a bounded spin for \(\eta\) would not establish (20) on the ungauged space.

For completeness the exact density, relative to base Lebesgue measure, normal fiber measure, and invariant flag measure, is
\(j=|\det_{\mathbb R}\mathsf H|\).
Its slow and normal logarithmic derivatives are \(O(\rho^{-1})\), with second derivatives \(O(\rho^{-2})\). The full horizontal orbit derivative annihilates the invariant scalar \(j\). If \(G^{-1}\) denotes the inverse metric in these covectors, half-density flattening contributes
\(\tfrac14\operatorname{div}_\nu(G^{-1}d\log j)+\tfrac18|d\log j|_{G^{-1}}^2\), which is \(O_K(\rho^{-2})\). This follows from (17)--(18), whose remaining differentiated coefficients carry the same inverse powers of \(\rho\). Hence no unbounded orbit-density term is omitted in (20).

## Real reference graph

The reference form is

$$
q_{\rm ref}=\sum_aq_a^{\rm ung}+t_C^{\rm hor}+t_{\rm orb}+q_{\rm ext}.
\tag{21}
$$

It is a sum of positive forms on the associated bundle; it is not asserted to be a global tensor product. The averaged ungauged charge identity and the child Yukawa bound give

$$
q_a^{\rm ung}=\frac1{16}\sum_\alpha\|Q_{a,\alpha}\,\cdot\,\|^2,
\qquad \|V_{F,a}\|\le C|B_a|.
\tag{22}
$$

Because \(\rho\) depends only on centers, for every \(p\ge1\),

$$
\int\rho^{-p}\sum_a(T_{B_a}+V_a)[u]
\le R_0^{-p}\sum_aq_a^{\rm ung}[u]
+C\epsilon\delta R_0^{1-p}\|u\|^2.
\tag{23}
$$

These are fiberwise child identities, valid for all other variables and representations as spectators. They control (20). The oscillator estimate (11) gives

$$
\begin{aligned}
|\langle F_B,\Pi_{\mathfrak k}\mathcal F(Y)\rangle|
&\le C(\kappa/\rho^2)H_{\rm ext}+C\kappa/\rho,\\
|\langle J_bY,\Pi_{\mathfrak n}\mathcal F(Y)\rangle|
&\le CK\rho^{-1}H_{\rm ext}+CK.
\end{aligned}
\tag{24}
$$

The inequalities mean forms in the fast variable at fixed slow base. In the first line, \(\kappa/\rho^2\le C\epsilon^2\), while
\(\kappa/\rho\le C\rho^{-1}(\sum_aV_a+1)\) is controlled by (23). The same bound handles the finite discrepancy in (11). The quartic and remaining Yukawa multipliers are bounded on \(|Y|<K\). Consequently

$$
|q_{N,0}[u]-q_{\rm ref}[u]|
\le\left(C\epsilon^2+\frac{C_K}{R_0}\right)q_{\rm ref}[u]
+C_{K,\epsilon}\|u\|^2.
\tag{25}
$$

Choose \(\epsilon\) and then \(R_0\) so the relative coefficient is below \(1/2\). On the ungauged compact ambient core, spinor averaging eliminates the Gauss term because each \(\gamma^i\) has zero trace, giving

$$
q_{N,0}[u]=\frac1{16}\sum_\alpha\|Q_{N,\alpha}u\|^2\ge0.
\tag{26}
$$

Completion in \(q_{\rm ref}+C\|\cdot\|^2\) is therefore precisely the actual local Dirichlet charge graph \(\mathcal V\). No coarse momentum or child representation has been truncated before this completion.

## Actual deformation and complex charge

In the scalar normal coordinates the local map fixes the coarse flag and is exactly

$$
(gK_0,C,(B_a)_a,y)
\longmapsto
(gK_0,e^sC,(\Phi_s^{(n_a)}B_a)_a,e^{-s/2}y).
\tag{27}
$$

Its equivariance makes it well-defined on the associated bundle. The fixed coarse connection commutes with this equivariant fiber map, so its complete covector \(\eta\) is retained under pullback. In the true normal fibers,
\(Y_s=e^{-s/2}T_{b_s}T_b^*Y\), with
\(b_s=e^sb+\operatorname{diag}(\Delta_a)_a\).
The finite sum of bounded child corrections gives

$$
\begin{aligned}
T_{b_s}-T_b&=O(|s|/\rho),\\
K(b_s)-e^sK(b)&=O(|s|),\\
S(b_s)^{-1/2}S(b)^{1/2}-e^{-s}I&=O(|s|/\rho).
\end{aligned}
\tag{28}
$$

Square roots and inverse matrices use their analytic continuation from the real positive matrices, with transpose rather than parameter conjugation. The gap in (9) makes their normalized continuations uniform on a small disk.

Let \(C_\alpha\) be the reference horizontal center charge, and let \(A_\alpha\) be the longitudinal Clifford contraction of \(Vk\); then
\(\|C_\alpha u\|^2\le Ct_C^{\rm hor}[u]\) and
\(\|A_\alpha u\|^2\le Ct_{\rm orb}[u]\).
Inserting (18) into the actual ambient charge, and keeping each complete child charge grouped, gives

$$
Q_{N,\alpha}(s)
=\sum_a\widetilde Q_{a,\alpha}(s)
+e^{-s}(C_\alpha+A_\alpha)
+e^{s/2}E_\alpha+\mathcal R_\alpha(s).
\tag{29}
$$

The external derivative and linear bracket have the common factor \(e^{s/2}\) under uniform scaling. The correction in (28) changes this frozen charge by at most

$$
C|s|\bigl(\|\rho^{-1}p_yu\|+\|Yu\|\bigr),
\tag{30}
$$

and changes the leading orbit charge by at most
\(C|s|\|\rho^{-1}ku\|\).
The finite-fast metric and scalar-normal connection in (18), the bounded inverse child differentials, the density multiplier, and the bounded quadratic bracket \(\mathcal F(Y)\) give the full remainder bound

$$
\begin{aligned}
\sum_\alpha\|\mathcal R_\alpha(s)u\|^2
\le C_K\biggl(&\sum_a\|\rho^{-1}p_{B_a}u\|^2
+\|\rho^{-1}p_C^{\rm hor}u\|^2
+\|\rho^{-1}p_yu\|^2\\
&+\|\rho^{-1}ku\|^2+\|Yu\|^2+\|u\|^2\biggr).
\end{aligned}
\tag{31}
$$

Every constant here is independent of the size of the angular covector. The child derivative terms use (23) with \(p=2\); the center and orbit terms are bounded by \(CR_0^{-2}(t_C^{\rm hor}+t_{\rm orb})\). Finally (11) gives

$$
\|\rho^{-1}p_yu\|^2+\|Yu\|^2
\le C\bigl(R_0^{-2}q_{\rm ext}[u]+R_0^{-1}\|u\|^2\bigr).
\tag{32}
$$

The assumed child estimate (4), the exact external charge identity (11), and (29)--(32) now prove

$$
\boxed{
\sup_{|s|<s_1}\sum_\alpha\|Q_{N,\alpha}(s)u\|^2
\le C\bigl(q_{\rm ref}[u]+C\|u\|^2\bigr)
\le C'\bigl(q_{N,0}[u]+C'\|u\|^2\bigr).
}
\tag{33}
$$

Thus each actual charge extends to a uniformly bounded map \(\mathcal V\to L^2\). Holomorphy of the core coefficients and graph approximation give operator holomorphy on smaller disks. The Cauchy formula also gives
\(\|Q_{N,\alpha}(s)-Q_{N,\alpha}(0)\|_{\mathcal V\to L^2}\le C|s|\).

Define the continued sesquilinear form, with inner product antilinear in its first argument, by

$$
q_{N,s}[u,v]=\frac1{16}\sum_\alpha
\langle Q_{N,\alpha}(\bar s)u,Q_{N,\alpha}(s)v\rangle.
\tag{34}
$$

On the core this is the actual Hamiltonian pullback for real \(s\), by (26), and is its holomorphic continuation. The last operator difference estimate proves the first line of (5). Small relative form perturbation then gives a common closed sectorial domain. This argument obtains the complex form from the controlled actual charges; it does not infer their boundedness from form holomorphy.

## Induction boundary

On this fixed tube, (27) differs from uniform ambient scaling by a bounded \(O(|s|)\) correction. Equations (3), (15), and the inverse differential (17) bound its first three ambient derivatives as well: coarse-coordinate derivatives acquire \(\rho^{-1}\), while all fast coordinates remain within fixed width. Thus the local map has the geometric form needed in (3) for an induction.

For fixed rank there is no additional obstruction in this calculation when rank five first combines larger or multiple nontrivial children with triangles. The new terms are exhausted by the two-sided curvature (8), the triangle sum (13), and the retained orbit square (19). Their estimates use sums of child forms and constants depending on the finite partition.

The result remains conditional on the actual child maps and uniform ungauged charge estimate (3)--(4). It does not construct a globally compatible rank-\(N\) map, prove the weighted overlap estimate for a patched map, or prove that the global map obtained by patching has the same actual charge bounds. Those are the remaining induction steps. In particular this note alone does not establish a global rank-five common form, a Schur reduction with unrestricted angular momentum, or a spectral conclusion. Its unconditional low-rank use is limited to partitions whose child hypotheses have already been established, together with the separate global assembly for the chosen same map.
