# SU(4) critical unpenalized homogeneous field

Date: 2026-10-23. Batch: 094. Status: the actual complete fine product has a nonzero homogeneous field in its critical graph and outside every regular graph of exponent below one. The construction uses a nonzero low positive SU(2) continuum component and keeps physical child position. It also gives an unbounded positive-weight scalar neck current on exact homogeneous fields. These are obstructions to deductions from the critical coefficient graph alone, not counterexamples to the full original coupled selected family. The unit [entry](../ENTRY.md) was reread in full. These deductions await independent review.

## Original factor and actual continuous seed

Keep the original finite positive matching projection \(P\), containing all positive \(H_2\) point energies through \(M\), and let \(q=1-P\). Fix \(E\in I\Subset(0,M)\). On the complete fine physical carrier write

\[
K=H_2+T_{18},\qquad T_{18}=-\tfrac12\Delta_Y,\qquad
Y=(x,y),\quad r=|Y|,\quad
\rho=\langle B,Y\rangle,
\]
\[
\mathcal V_s=\{v:\rho^sv\in D((K+1)^{1/2})\},
\qquad
\mathcal Y_s=(\mathcal V_{-s})^*.
\tag{1}
\]

All child ground, continuous and higher-point branches remain in \(q\). The fixed Clifford and physical permutation factors are retained. The field constructed below occupies an actual continuous subspace; it does not replace \(H_2\) or its position by a free model.

The actual [SU(2) continuous scattering transform](su2-continuous-scattering-transform.md), equations (2)–(3), gives a nonzero continuous spectral subspace in every positive open energy interval. The finite point removal and physical charge calculus are also recorded in [SU(2) continuous channel](su2-continuous-channel.md). Consequently, for arbitrarily small \(b>0\), one can choose

\[
0<a<b<E/4,\qquad
\chi\in C_c^\infty((a,b)),\qquad
h=\chi(H_2)g\ne0,\qquad \|h\|=1,
\tag{2}
\]

where \(g\) is a compact smooth physical child vector and the support of \(\chi\) avoids the finite positive point spectrum. Thus \(qh=h\), and the spectral measure of \(h\) is continuous. Rescaling \(g\) achieves the displayed normalization. Existence of a child ground state is unnecessary.

Use one actual physical charge \(Q_2\), normalized by \(Q_2^2=H_2\). Its unitary group has finite propagation speed \(c_Q\le1\) in physical child radius, and its scalar multiplier commutator is bounded by the multiplier's gradient. These are the charge inputs used in [explicit outgoing packet](binary-explicit-outgoing-packet.md), in its complete child tail argument. No inequality controlling the full ordinary child kinetic form by \(H_2\) is used.

## Exact separated field

Let \(Z_\ell\) be a unit spherical harmonic of degree \(\ell\) on \(S^{17}\), with an allowed fixed Clifford coefficient. Physical finite-group equivariance can be imposed on an unbounded arithmetic progression \(\mathcal L\) of degrees; the finite symmetrization used below preserves each degree. Put

\[
\nu_\ell=\ell+8,\qquad
k(\lambda)=\sqrt{2(E-\lambda)},\qquad
a_\ell(r)=r^{-8}J_{\nu_\ell}\bigl(rk(H_2)\bigr)h,
\]
\[
u_\ell(B,r\omega)=a_\ell(r)(B)Z_\ell(\omega).
\tag{3}
\]

Only the spectral support in (2) is used in \(k(H_2)h\). The Bessel equation, in dimension eighteen, gives

\[
qu_\ell=u_\ell,\qquad (K-E)u_\ell=0.
\tag{4}
\]

There is no singular source at \(r=0\): \(r^{-8}J_{\ell+8}(kr)Z_\ell\) starts with a constant multiple of the solid harmonic \(r^\ell Z_\ell\). The field is locally in the actual product form graph, with the bounded child spectral support in (2).

The exact Bessel integral
\[
\int_0^\infty J_\nu(kr)^2\,\frac{dr}{r}=\frac1{2\nu},
\qquad \nu>0,\ k>0,
\]
is the equal-order, exponent-one case of [DLMF 10.22.57](https://dlmf.nist.gov/10.22.E57). The spectral theorem therefore gives

\[
\int_0^\infty
\frac{r^{17}}{1+r^2}\|a_\ell(r)\|^2\,dr
\le\frac1{2\nu_\ell}.
\tag{5}
\]

The same bound with \(Q_2a_\ell\) has the extra factor at most \(b\). A weighted center energy identity for
\((T_{18}-(E-H_2))u_\ell=0\), with weight \(\langle Y\rangle^{-1}\), controls the weighted center derivatives by the right side of (5). Finally \(\rho^{-1}\le\langle Y\rangle^{-1}\), and the physical charge and center commutators with \(\rho^{-1}\) are bounded scalar-gradient terms. Hence

\[
\|u_\ell\|_{\mathcal V_{-1}}^2\le\frac{C}{\nu_\ell}.
\tag{6}
\]

The full weighted graph is orthogonal between different spherical degrees: its weight is radial in \(Y\), its child charge acts only in \(B\), and the integrated center angular form is diagonal in spherical harmonics. This orthogonality, rather than a triangle inequality, will be used in the infinite sum.

## Physical small-child cone

Fix any sufficiently small geometric \(\varepsilon>0\). Choose the band in (2) low enough that

\[
d_b:=\sup_{s^2\in\operatorname{supp}\chi}
\left|\frac{d}{ds}k(s^2)\right|
=\sup_{s^2\in\operatorname{supp}\chi}
\frac{2|s|}{\sqrt{2(E-s^2)}}
<\frac{\varepsilon}{4c_Q}.
\tag{7}
\]

This choice selects a test vector inside the original continuous spectrum. It does not change the original projection or the reference operator.

Because \(\nu_\ell\) is an integer, the [integer-order Bessel integral](https://dlmf.nist.gov/10.9.E2) can be written

\[
J_{\nu_\ell}(rk(s^2))
=\frac1{2\pi}\int_{-\pi}^{\pi}
e^{i\nu_\ell\theta-ir k(s^2)\sin\theta}\,d\theta.
\tag{8}
\]

Consider the charge multiplier
\(f_{\ell,r}(s)=r^{-8}J_{\nu_\ell}(rk(s^2))\chi(s^2)\).
For Fourier times \(|t|\ge vr\), where
\(d_b<v<\varepsilon/(2c_Q)\), its phase derivative in \(s\) has magnitude at least a fixed multiple of \(|t|\). Repeated integration by parts in \(s\) gives
\[
|\widehat f_{\ell,r}(t)|
\le C_Nr^{-8}|t|^{-N},
\qquad |t|\ge vr.
\]
The estimate is uniform in \(\ell\), because the factor \(e^{i\nu_\ell\theta}\) has modulus one and is not differentiated. The support of \(e^{itQ_2}g\) lies within the initial compact child support enlarged by \(c_Q|t|\). The charge Fourier representation consequently proves, for all sufficiently large \(r\),

\[
\boxed{
\|\mathbf1_{\{|B|>\varepsilon r\}}a_\ell(r)\|
+\|\mathbf1_{\{|B|>\varepsilon r\}}Q_2a_\ell(r)\|
+\|\mathbf1_{\{|B|>\varepsilon r\}}\partial_ra_\ell(r)\|
\le C_Nr^{-N}
}
\tag{9}
\]

for every prescribed \(N\), uniformly in \(\ell\). Multiplying the charge multiplier by \(s\), or differentiating (8) in \(r\), proves the last two terms by the same argument. Thus the physical child remains in the small-child cone needed for comparison of the total and center weights. No scattering-position substitution occurs.

## Annular lower bound

Let \(k_-=\min_{\operatorname{supp}\chi}k(\lambda)>0\), and choose \(A\) with \(Ak_->2\). On \(r\in[A\nu,2A\nu]\), uniformly in that child energy band, elementary stationary phase in (8) gives

\[
J_\nu(kr)
=\left(\frac2\pi\right)^{1/2}
\bigl((kr)^2-\nu^2\bigr)^{-1/4}
\cos\left(
\sqrt{(kr)^2-\nu^2}
-\nu\arccos\frac{\nu}{kr}-\frac\pi4
\right)
+O(\nu^{-3/2}).
\tag{10}
\]

This is the nonturning region of [DLMF 10.19.6](https://dlmf.nist.gov/10.19.E6); the two stationary points stay uniformly nondegenerate. The derivative of the phase in \(r\) is \(k\sqrt{1-(\nu/(kr))^2}\), bounded above and below by positive constants. The nonoscillatory half of \(\cos^2\) therefore gives, with its oscillatory integral bounded by \(O(1)\),
\[
\int_{A\nu}^{2A\nu}rJ_\nu(kr)^2\,dr\ge c\nu.
\]
The spectral theorem and (9) imply

\[
\int_{\substack{A\nu_\ell\le r\le2A\nu_\ell\\ |B|\le\varepsilon r}}
|u_\ell(B,Y)|^2\,dB\,dY\ge c\nu_\ell.
\tag{11}
\]

The same estimate holds on any fixed smaller annulus of positive relative width. Here the cone tail from (9) has arbitrarily smaller order than \(\nu_\ell\). Since \(\rho\asymp\nu_\ell\) on this region,

\[
\|u_\ell\|_{L^2_{-\sigma}}^2
\ge c_\sigma\nu_\ell^{\,1-2\sigma},
\qquad
c\nu_\ell^{-1}\le
\|u_\ell\|_{\mathcal V_{-1}}^2
\le C\nu_\ell^{-1}.
\tag{12}
\]

In particular, the lower bound uses the actual physical total radius.

## Critical field outside every regular graph

Set

\[
\boxed{
u=\sum_{\ell\in\mathcal L}
\frac{u_\ell}{\log(\ell+2)}.
}
\tag{13}
\]

The orthogonality following (6) and
\(\sum_{\ell\in\mathcal L}[\nu_\ell\log^2(\ell+2)]^{-1}<\infty\)
show that the sum converges in \(\mathcal V_{-1}\). The weighted form operator \(K-E:\mathcal V_{-1}\to\mathcal Y_{-1}\) is continuous, so (4) passes to the limit. Different degrees remain orthogonal after any total-radius weight is inserted. Equation (12) then gives

\[
\boxed{
qu=u\ne0,\qquad (K-E)u=0,\qquad
u\in\mathcal V_{-1},\qquad
u\notin\mathcal V_{-\sigma}\quad(1/2<\sigma<1).
}
\tag{14}
\]

Indeed the squared \(L^2_{-\sigma}\) norm dominates
\(\sum_{\ell\in\mathcal L}\nu_\ell^{1-2\sigma}/\log^2(\ell+2)\), which diverges for every \(\sigma<1\). This is an exact field of the actual unpenalized product. The obstruction is not conditional on any point eigenvalue.

## Same-side nonreal approximation

Let \(u^{(n)}\) be finite partial sums of (13), and let
\(\zeta_R(Y)=\zeta(r/R)\) be a smooth center cutoff, equal to one near the origin. For each fixed partial sum, the large-\(r\) Bessel estimates give
\[
\|[T_{18},\zeta_R]u^{(n)}\|_{L^2}
\le C_nR^{-1/2}\longrightarrow0.
\]
Choose \(R_n\to\infty\) so that
\(U_n=\zeta_{R_n}u^{(n)}\to u\) in \(\mathcal V_{-1}\) and this commutator norm tends to zero. Every \(U_n\) belongs to the unweighted operator domain \(D(K)\), because its center variable is compactly supported and its child spectral support stays in (2). For a fixed sign choose \(\eta_n\downarrow0\) with \(\eta_n\|U_n\|_{L^2}\to0\), and put

\[
z_n=E\pm i\eta_n,\qquad
F_n=(K-z_n)U_n
=[T_{18},\zeta_{R_n}]u^{(n)}
\mp i\eta_nU_n.
\tag{15}
\]

Self-adjoint uniqueness gives the actual Hilbert resolvent identity

\[
\boxed{
U_n=(K-z_n)^{-1}qF_n,\qquad
F_n\longrightarrow0\text{ in }L^2
\text{ and }\mathcal Y_{-1},\qquad
U_n\longrightarrow u\ne0\text{ in }\mathcal V_{-1}.
}
\tag{16}
\]

Each \(F_n\) has every fixed positive spatial moment: its child multiplier is smooth and compactly supported in charge spectrum, applied to the compact vector \(g\), and its center support is compact. Their positive norms are not uniform. In fact the complete product estimate from [unpenalized fine product](su4-unpenalized-fine-product.md), equations (1)–(11), forces

\[
\|F_n\|_{\mathcal Y_\sigma}\longrightarrow\infty,
\qquad 1/2<\sigma<1.
\tag{17}
\]

Otherwise a bounded subsequence would give bounded \(U_n\) in \(\mathcal V_{-\sigma}\); weak compactness and its continuous embedding into \(\mathcal V_{-1}\) would put the strong critical limit \(u\) in \(\mathcal V_{-\sigma}\), contradicting (14).

Thus an actual same-side nonreal identity and strong critical convergence, even with unweighted forcing tending to zero, do not select the zero homogeneous limit. If the forcing instead converges in a supplied positive \(\mathcal Y_\sigma\) norm, the same complete product LAP does select its norm-continuous regular response; positive forcing tending to zero forces that response to zero. This is a statement about the selected range, not uniqueness of all regular homogeneous distributions.

## Scalar comparable-neck current

There is also a direct current obstruction on exact homogeneous fields. Let \(\vartheta(Y)\) be an original scalar center-neck factor, homogeneous outside its fixed inner padding, whose exterior value is a smooth function \(\vartheta(|x|/|y|)\) with a nonconstant transition at a comparable ratio. This statement concerns that literal center multiplier. It does not identify it with an entire physical current containing other cuts or reconstruction terms.

Choose orthogonal unit vectors \(e_x\) and \(e_y\), respectively in an \(x\) and a \(y\) coordinate, and take the normalized highest-weight harmonic
\[
Z_\ell(\omega)=c_\ell
\bigl(\omega\cdot e_x+i\omega\cdot e_y\bigr)^\ell.
\]
Its squared mass concentrates on the great circle
\(\omega(\theta)=\cos\theta\,e_x+\sin\theta\,e_y\),
uniformly in \(\theta\). Along this circle the neck factor is nonconstant. Since its tangential derivative acts on \(e^{i\ell\theta}\), while transverse errors have smaller order, one obtains

\[
W_\ell=[\Delta_{S^{17}},\vartheta]Z_\ell,\qquad
c\ell\le\|W_\ell\|\le C\ell,\qquad
\|\nabla_SW_\ell\|\le C\ell^2.
\tag{18}
\]

For example, the first limit follows by dividing by \(\ell\): the leading squared norm tends to \(4\) times the circle average of \(|d\vartheta(\omega(\theta))/d\theta|^2>0\). These estimates also follow directly by differentiating the displayed polynomial and its Gaussian transverse concentration.

The original finite-group condition can be retained. Apply the finite physical symmetrizer with its unitary Clifford action. Distinct image circles have disjoint open arcs away from their finitely many intersections, so on one transition arc the other beams are exponentially small. A circle stabilizer gives only a finite phase/parity condition; choose an allowed arithmetic progression of \(\ell\). Normalization then changes the constants in (18) by fixed factors. Equivalently, induce the fixed-label coefficient and the corresponding literal neck to the finitely many physical labels. No different surviving pair is identified by a center rotation.

Use this harmonic family in (3), and put \(w_\ell=\sqrt{\nu_\ell}\,u_\ell\). Equations (4) and (12) give bounded, nonvanishing critical norms. On the exterior annulus,

\[
G_\ell=[K,\vartheta]w_\ell
=-\frac{\sqrt{\nu_\ell}}{2}\,
r^{-10}J_{\nu_\ell}(rk(H_2))h\,W_\ell.
\tag{19}
\]

Choose a smooth annular cutoff supported in
\(A\nu_\ell<r<2A\nu_\ell\) and equal to one on a smaller fixed relative annulus. Equations (10)–(12) and (18) give upper and lower bounds independent of \(\ell\) for the annular \(L^2\) norm of \(G_\ell\). Its child-charge and center first-derivative norms on that annulus are bounded as well: \(Q_2\) costs at most \(\sqrt b\), radial differentiation has bounded oscillatory frequency, and the extra angular derivative costs \(\ell/r=O(1)\). This uses no ordinary child-gradient estimate.

Let \(m_\ell\) be a nonnegative smooth cutoff to this annulus and to \(|B|<2\varepsilon r\), equal to one on a smaller annulus and \(|B|\le\varepsilon r\). The cone tail (9), also after the needed derivatives, preserves the lower bound. The actual scalar cutoff commutators with the charge are \(O(\nu_\ell^{-1})\). For every fixed \(t>0\), the form test
\[
v_\ell=\nu_\ell^{2t}m_\ell G_\ell
\]
therefore satisfies

\[
\|v_\ell\|_{\mathcal V_{-t}}\le C_t\nu_\ell^t,
\qquad
\langle G_\ell,v_\ell\rangle
\ge c\nu_\ell^{2t}.
\tag{20}
\]

The dual definition of the source norm proves

\[
\boxed{
\|[K,\vartheta]w_\ell\|_{\mathcal Y_t}
\ge c_t\nu_\ell^t,\qquad
\|w_\ell\|_{\mathcal V_{-1}}\asymp1,\qquad
(K-E)w_\ell=0,\quad qw_\ell=w_\ell.
}
\tag{21}
\]

If a full current is not in \(\mathcal Y_t\), the first inequality is interpreted through these compactly supported tests. In particular the scalar neck current has no bounded map from the critical homogeneous solution graph into \(\mathcal Y_1\). The lower bound does not come from increasing physical momentum: on the witnessing annulus \(r\asymp\ell\), both radial frequency and \(\ell/r\) stay bounded.

## Coupled scope

The construction preserves the actual complete child operator, its physical charge and position, the fixed point removal, and the physical finite-group condition. It does not realize \(F_n\) as any specified old pencil residual, global source residual \(r_a\), or global retained residual \(r_s\). Those residuals, the full source Gram and metric, and every original cap remain independent. No equality \(\beta_j=q_j^\sharp\xi\) is imposed or inferred.

Consequently (14), (16), and (21) rule out closing the remaining coefficient-selection and scalar-current steps using only the critical graph and the homogeneous limit equation. They do not show that the original coupled family permits this homogeneous component, nor that it cannot cancel in the complete current and discrepancy of [multirow reconstruction](su4-multirow-physical-reconstruction.md). The [unpenalized whole-current equation](su4-unpenalized-whole-current-equation.md) retains the exact undifferentiated source cancellation and the complete kinetic remainder. Positive placement of that whole forcing, or a genuine inherited selected-range condition for that whole equation, remains the required additional input.
