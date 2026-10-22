# SU(4) physical border absorption

Date: 2026-10-23. Batch: 079. Status: the original global physical partition admits an exact compact physical Grushin border, including its full-fast finite self-energy and positive reconstruction metric. A common physical border can separate distinct outgoing and adjoint finite distributional kernels without assuming square integrability. Once the actual selected global bordered family supplies its boundary convergence, the physical energy identity gives zero absorption in the entire physical form graph, the actual retained graph, and every original probe/source coordinate. The required global selected Fredholm equivalence and the identification of older local deep coefficients with these global coordinates remain separate. The unit [entry](../ENTRY.md) was reread in full. These deductions await independent review.

## Original global operator

Use exactly the global physical construction of [physical partition Feshbach assembly](su4-physical-partition-feshbach.md). Its original scalar partition lift \(\mathsf U_\chi\) is isometric, and
\[
\mathbb H_\chi\simeq H_4\oplus H_\perp,\qquad
H_\perp\ge\gamma>\sup\mathcal I,
\qquad C_\chi=\mathsf U_\chi\mathsf U_\chi^*.
\]
The full fast projection \(\mathsf Q=1-\mathsf P\) is taken before any finite child spectral restriction. All core siblings, continuous children, source multiplicities and original frame coefficients are retained.

Write
\[
\mathbb H_\chi-z=
\begin{pmatrix}
A(z)&B\\
B^*&D_{\mathrm f}-z
\end{pmatrix},
\qquad
R_{\mathrm f}(z)=(D_{\mathrm f}-z)^{-1},
\]
and retain
\[
\mathcal S(z)=A(z)-BR_{\mathrm f}(z)B^*,
\qquad
\mathcal D(z)=\binom1{-R_{\mathrm f}(z)B^*},
\qquad
D_{\mathrm{phys}}=\mathsf U_\chi^*\mathcal D,
\qquad \mathcal I=\binom10.
\]
Reflection is \(X^\sharp(z)=X(\bar z)^*\). The full fast inverse is holomorphic near the fixed real window and has the established fixed weighted form maps.

The auxiliary gap removes incoherent homogeneous fields in every admitted polynomially weighted form class. In particular the exact global retained kernel maps injectively to the physical distributional kernel by \(D_{\mathrm{phys}}\). No positive lower bound is assumed for the physical cut Gram
\[
\mathcal D^\sharp C_\chi\mathcal D.
\]

## Compact physical test

Let \(Z:\mathbb C^m\to\mathcal H_4\) have linearly independent smooth compact physical columns, with the prescribed gauge and permutation restrictions. Consider the actual reflected physical border

$$
\boxed{
\mathbb H_Z(z)=
\begin{pmatrix}
H_4-z&-Z\\
-Z^*&0
\end{pmatrix},
\qquad
\mathbb H_Z(z)\binom uc=\binom0{-d}.
}
\tag{1}
$$

Thus
\[
(H_4-z)u=Zc,\qquad Z^*u=d.
\]
This is a concrete nonreal global operator, not a border added independently to each product row. For nonreal \(z\) it is invertible on its natural Hilbert/form domains. Indeed \(H_4-z\) is invertible, and for \(c\ne0\)
\[
\operatorname{Im}\langle Zc,(H_4-z)^{-1}Zc\rangle
=(\operatorname{Im}z)\|(H_4-z)^{-1}Zc\|^2\ne0.
\]
Hence the finite Schur matrix \(Z^*(H_4-z)^{-1}Z\) is invertible. This proves nonreal existence only; it does not estimate a threshold boundary inverse.

Lift the physical columns without alteration:
\[
Z_\chi=\mathsf U_\chi Z,\qquad
p=\mathsf PZ_\chi,\qquad q=\mathsf QZ_\chi.
\]
Define

$$
\boxed{
\zeta(z)=p-BR_{\mathrm f}(z)q
=D_{\mathrm{phys}}^\sharp(z)Z,
\qquad
g(z)=q^*R_{\mathrm f}(z)q.
}
\tag{2}
$$

Eliminating the fast coordinate gives the exact retained border

$$
\boxed{
\begin{pmatrix}
\mathcal S(z)&-\zeta(z)\\
-\zeta^\sharp(z)&-g(z)
\end{pmatrix}
\binom fc=\binom0{-d}.
}
\tag{3}
$$

The finite diagonal is \(-g(z)\), not zero. It is the actual fast self-energy of the same physical test column. Its source and reflected placements are not independently normalized.

The exact row and physical reconstructions are

$$
\boxed{
V=\mathcal D(z)f+\mathsf Q R_{\mathrm f}(z)qc,
\qquad
u=\mathsf U_\chi^*V.
}
\tag{4}
$$

The full row equation is
\[
(\mathbb H_\chi-z)V=Z_\chi c.
\]
Its incoherent projection solves the homogeneous gapped equation, so \(V=\mathsf U_\chi u\) on the nonreal Hilbert domain and on the admitted selected weighted domain. Consequently

$$
\boxed{
f=\mathsf P\mathsf U_\chi u,\qquad
\|u\|^2=\|f\|^2+
\|R_{\mathrm f}(z)(qc-B^*f)\|^2.
}
\tag{5}
$$

The mixed term in this square remains. It is a positive physical metric even when a coordinate Gram has a kernel.

Compact physical \(Z\) has every required fixed spatial moment. The original projection maps and global weighted fast inverse therefore put \(\zeta(z)\) in each required positive retained form-dual space; the corresponding reflected finite rows have the dual bounds. The finite matrix \(g(z)\) is holomorphic near the window. In particular these are admissible finite columns for the mixed positive-dual data of the preceding batch, without a positive spatial moment of a modified child atom.

## Original source metric inside the border

The same border can be written in the original active-source variables, retaining their full metric. Let
\[
K_{\mathcal A}=H_4+\mathcal A\mathcal A^*,
\qquad
\mathcal A_\chi=\mathsf U_\chi\mathcal A,
\qquad
a=\mathsf P\mathcal A_\chi,\quad
d_{\mathrm f}=\mathsf Q\mathcal A_\chi,
\]
and keep
\[
j=a-BR_{\mathrm f}d_{\mathrm f},
\qquad
M_d=1+d_{\mathrm f}^*R_{\mathrm f}d_{\mathrm f},
\qquad
\mathcal S_{\mathcal A}
=\mathcal S+jM_d^{-1}j^\sharp.
\]
Every original probe and source cross entry remains in \(M_d\).

For the physical reconstruction (4), the unchanged source coordinate is exactly

$$
\boxed{
\xi=\mathcal A_\chi^*V
=j^\sharp f+d_{\mathrm f}^*R_{\mathrm f}qc.
}
\tag{6}
$$

It is not simply \(j^\sharp f\) when the border coefficient is nonzero.

For clarity, put
\[
R_{\mathrm f}^{\mathcal A}
=(D_{\mathrm f}+d_{\mathrm f}d_{\mathrm f}^*-z)^{-1},
\qquad
B_{\mathcal A}=B+ad_{\mathrm f}^*,
\]
\[
\mathcal D_{\mathcal A}
=\binom1{-R_{\mathrm f}^{\mathcal A}B_{\mathcal A}^*},
\qquad
\zeta_{\mathcal A}
=p-B_{\mathcal A}R_{\mathrm f}^{\mathcal A}q.
\]
Then the same full row is
\[
V=\mathcal D_{\mathcal A}f
+\mathsf Q R_{\mathrm f}^{\mathcal A}d_{\mathrm f}\xi
+\mathsf Q R_{\mathrm f}^{\mathcal A}qc.
\]
Its retained equation and source constraint are

$$
\begin{aligned}
\mathcal S_{\mathcal A}f-jM_d^{-1}\xi
&=\zeta_{\mathcal A}c,\\
\xi-j^\sharp f&=d_{\mathrm f}^*R_{\mathrm f}qc.
\end{aligned}
\tag{7}
$$

The identities
\[
M_d\,d_{\mathrm f}^*R_{\mathrm f}^{\mathcal A}
=d_{\mathrm f}^*R_{\mathrm f},
\qquad
\zeta_{\mathcal A}
=\zeta-jM_d^{-1}d_{\mathrm f}^*R_{\mathrm f}q
\]
reduce (7) exactly to the first row of (3). This retains the complete fast metric and every finite cross term. It does not apply a physical reference inverse to an arbitrary negative-weight \(\mathcal A\xi\).

The global incidence residual calculation of [global incidence residual](su4-global-incidence-residual.md) gives the corresponding coherence statement for an inhomogeneous retained residual. It preserves the weight that residual actually has; it does not manufacture a positive weight. In the exact physical border above, the reconstructed residual is the specified compact physical column \(Zc\).

## Complete residual pair

Before adding the explicit physical test column, there is a useful exact two-residual formulation. For
\[
V=\mathcal D_{\mathcal A}f+\mathsf Q R_{\mathrm f}^{\mathcal A}d_{\mathrm f}\xi,
\qquad u=\mathsf U_\chi^*V,
\]
define the literal residuals by

$$
\boxed{
\begin{pmatrix}
\mathcal S_{\mathcal A}&-jM_d^{-1}\\
-M_d^{-1}j^\sharp&M_d^{-1}
\end{pmatrix}
\binom f\xi
=\binom{r_s}{r_a}.
}
\tag{7a}
$$

The reconstruction gives
\[
\mathcal A^*u
=M_d^{-1}j^\sharp f+(1-M_d^{-1})\xi,
\qquad r_a=\xi-\mathcal A^*u.
\]
Combining the retained row equation with this source constraint yields the exact physical residual

$$
\boxed{
(H_4-z)u
=\mathcal A r_a+\mathsf U_\chi^*\mathcal I r_s.
}
\tag{7b}
$$

No inverse is applied to the negative-weight source \(\mathcal A\xi\). The auxiliary coherence error depends only on \(r_s\):
\[
(1-C_\chi)V
=(H_\perp-z)^{-1}(1-C_\chi)\mathcal I r_s.
\]
The gap preserves the actual supplied residual weight. In particular it does not turn an arbitrary negative residual into a positive one.

The complete matrix (7a) is reflected congruent to \(\operatorname{diag}(\mathcal S,M_d^{-1})\) through the triangular coordinate \(\beta=\xi-j^\sharp f\). Equivalently,
\[
\xi=j^\sharp f+M_dr_a,\qquad
\mathcal Sf=r_s+jr_a.
\]
Every entry of \(M_d\) remains. With the physical test column present, its explicit fast term changes the source constraint by precisely (6)–(7); those finite companions must not be omitted from (7a).

There is an immediate positive-dual consequence. In the exact finite-cap mixed frame with critical weight one and regular weight \(\sigma\in(1/2,1)\),
\[
X_1\hookrightarrow X_+^{\mathrm{mix}}\hookrightarrow X_\sigma,
\qquad
\mathcal Y_1^{\mathrm{ret}}
\hookrightarrow\mathcal Y_+^{\mathrm{ret,mix}}
\hookrightarrow\mathcal Y_\sigma^{\mathrm{ret}}.
\]
These embeddings follow from the dual quotient norm and the already established boundedness of the original caps on the uniform weighted graphs. The literal original weighted maps \(\mathcal A\) and \(\mathsf U_\chi^*\mathcal I\) therefore give

$$
\boxed{
\|\mathcal A r_a+\mathsf U_\chi^*\mathcal I r_s\|_{\mathcal Y_{4,\sigma}}
\le C\left(
\|r_a\|_{X_+^{\mathrm{mix}}}
+\|r_s\|_{\mathcal Y_+^{\mathrm{ret,mix}}}
\right).
}
\tag{7c}
$$

Convergence of the actual two residuals in these positive hybrid norms thus supplies physical positive-dual convergence directly. No global physical momentum-cap identification is needed for this transport into the uniform weight \(\sigma\). Establishing that the comparison residuals really have these memberships and converge remains a separate analytic task.

## One border for both selected obstructions

There is a precise finite-dimensional step that does not require physical kernel square integrability. Suppose an actual selected retained realization at \(E\) has been shown Fredholm of index zero. Assume also that its selected kernel and reflected adjoint obstruction are identified injectively with physical distributional solutions by the actual reconstruction and dual forcing maps.

For the global Schur kernel, the forward injectivity is the weighted kernel correspondence of the physical partition construction. The adjoint injectivity requires the corresponding reflected selected-domain identification. It is not an implication of Fredholmness alone.

Let the two finite physical distribution spaces have dimension \(m\). Smooth compact physical tests separate each of them. Choose \(m\)-column tests \(Z_+\) with invertible pairing on the outgoing kernel and \(Z_-\) with invertible pairing on the reflected adjoint obstruction. Put

$$
Z(\lambda)=Z_++\lambda Z_-,\qquad \lambda\in\mathbb R.
\tag{8}
$$

The determinant of its outgoing pairing matrix is a nonzero polynomial, because its constant term is nonzero. The determinant of its adjoint pairing matrix is also a nonzero polynomial, because its leading coefficient is nonzero. Thus one real \(\lambda\), outside a finite exceptional set, makes both pairing matrices invertible. The same compact physical column then serves both sides of (1).

The two obstruction spaces need not coincide. No \(L^2\) norm of a kernel vector or polar inverse of the physical Gram enters this construction.

The retained finite-dimensional criterion also allows the exact diagonal in (3). If \(T:X\to Y\) is Fredholm of index zero, and
\[
R_+|_{\ker T}:\ker T\to\mathbb C^m,
\qquad
q_{\mathrm{cok}}R_-:\mathbb C^m\to\operatorname{coker}T
\]
are isomorphisms, then

$$
\boxed{
\begin{pmatrix}
T&R_-\\
R_+&-g
\end{pmatrix}
\text{ is invertible for every finite }g.
}
\tag{9}
$$

To solve its equations, first take the quotient of the first row by \(\operatorname{Ran}T\); this determines the finite coefficient. Solve the resulting range equation, then use the kernel component to satisfy the second row. The displayed kernel map determines that component uniquely. Hence the actual \(-g(z)\) introduces no additional obstruction once the physical tests are transverse.

When this criterion is applied after an actual selected Fredholm normalization, the physical finite columns and rows must be transported through that normalization in their original order. The equality of the outgoing cokernel with an incoming physical obstruction must be established through the reflected maps, rather than inferred from their labels.

Equations (1)–(9) construct the physical border and its exact retained realization. They do not establish the missing global selected Fredholm comparison. Once that comparison supplies bounded selected bordered inverses and their strong boundary convergence on the finite data, (3) gives the required physical positive-dual residual convergence directly.

## Whole physical form absorption

Suppose the actual selected bordered family has a homogeneous boundary vector, and its nonreal realization satisfies
\[
(H_4-E-i\epsilon)u_\epsilon=Zc_\epsilon,
\qquad Z^*u_\epsilon=d,
\qquad c_\epsilon\to0.
\]
The exact imaginary and real energy identities are

$$
\begin{aligned}
\epsilon\|u_\epsilon\|^2
&=-\operatorname{Im}\langle d,c_\epsilon\rangle,\\
\|Q_4u_\epsilon\|^2
&=E\|u_\epsilon\|^2+\operatorname{Re}\langle d,c_\epsilon\rangle .
\end{aligned}
\tag{10}
$$

Therefore

$$
\boxed{
\epsilon\|u_\epsilon\|_{D(Q_4)}^2\longrightarrow0.
}
\tag{11}
$$

This needs no prior assertion that the limiting negatively weighted field is in \(L^2\). Each nonreal field is in the physical form domain, where (10) is legitimate. It also needs no branchwise radiation decomposition.

The original partition lift intertwines the physical charge exactly, and \(\mathsf P\) preserves the row form domain. Its closed-graph bound thus gives

$$
\boxed{
f_\epsilon=\mathsf P\mathsf U_\chi u_\epsilon,\qquad
\epsilon\|f_\epsilon\|_{\mathscr V}^2\longrightarrow0.
}
\tag{12}
$$

This is the actual retained graph, not an arbitrarily renamed model coefficient. Every actual family \(T(z)\) uniformly bounded from that graph to a physical Hilbert or form graph obeys
\[
\epsilon\|T(E+i\epsilon)f_\epsilon\|^2\longrightarrow0.
\]
Finite analytic border corrections multiplied by \(c_\epsilon\) have the same conclusion.

The unchanged original source has the still simpler estimate

$$
\boxed{
\xi_\epsilon=\mathcal A^*u_\epsilon,\qquad
\epsilon\|\xi_\epsilon\|^2
\le\|\mathcal A\|^2\epsilon\|u_\epsilon\|^2
\longrightarrow0.
}
\tag{13}
$$

It includes every persistent child-probe component, all original repeated source rows, and the full spectator source. Uniformly bounded unweighted source subdivisions, coherent transformations, momentum caps, and already bounded source-return corrections preserve (13). A physical resolvent with an open channel is not such a bounded transformation merely because its extracted return is bounded.

Thus a physical selected border controls the entire actual regular/probe source at once. The unresolved step is to realize the local model coefficients as these exact global coordinates through their proved uniformly form-bounded maps.

## Actual comparison residual

There is a quantitative way to state that remaining identification. The literal deep difference uses the modified child, so suppose it has the separately admitted selected representation
\[
\delta u_\epsilon
=G_h(E+i\epsilon)e_\epsilon,\qquad
G_h(z)=(h_3+T_y-z)^{-1}.
\]
Use precisely the outer mixed frame and positive dual quotient of [mixed deep-product selection](su4-mixed-deep-product-selection.md), now applying the arbitrary-nonnegative-child theorem of [asymmetric product source return](su4-asymmetric-product-source-return.md) directly to the unchanged \(h_3\). The bounded positive penalty \(h_3-H_3=C_3C_3^*\) commutes with outer weights, so the original and modified outer product form graphs are equivalent. The modified product has the same mixed bound and strong selected limits, retaining every modified point branch. This is a separately admitted \(h_3\)-product response, not a replacement of \(h_3\) by \(H_3\) in the original-child triple. Its uniform bound gives
\[
\|\delta u_\epsilon\|_{\mathscr X}
\le C\|e_\epsilon\|_{\mathscr Y}.
\]
Absorption and the real energy identity then imply

$$
\boxed{
\epsilon
\|\delta u_\epsilon\|_{D((h_3+T_y+1)^{1/2})}^2
\le C_E\|e_\epsilon\|_{\mathscr Y}^2,
\qquad 0<\epsilon\le1.
}
\tag{14}
$$

Indeed
\[
\epsilon\|\delta u_\epsilon\|^2
=\operatorname{Im}\langle e_\epsilon,\delta u_\epsilon\rangle
\le C\|e_\epsilon\|_{\mathscr Y}^2,
\]
and
\[
q_{h_3+T_y}[\delta u_\epsilon]
=E\|\delta u_\epsilon\|^2
+\operatorname{Re}\langle\delta u_\epsilon,e_\epsilon\rangle .
\]
Multiplication of the latter identity by \(\epsilon\) proves (14).

Consequently, \(e_\epsilon\to0\) in the actual positive dual norm transfers zero form absorption from the global field to the local model field and its uniformly bounded extraction or lift. Every source and modified point coordinate remains present. The same energy argument separately applies to the original product \(H_3+T_y\) on its own admitted selected range. A formal equation for the difference does not establish either selected representation or the positive placement and vanishing of its actual residual.

A compact error map on a bounded selected family generally gives convergence to a nonzero positive source. That alone does not give zero absorption on a regular open branch: its limiting optical pairing can be positive. Thus the explicit comparison residual in the global-incidence note must be estimated or shown optically null; it cannot be erased because it is compact or because the formal homogeneous equations resemble each other.

## Complete regular source

Keep the parent reconstruction in its exact established order,
\[
u_\epsilon=D_{\mathrm{mod}}(z)f_{\mathrm{mod},\epsilon}
+R_A(z)\Phi_\epsilon,
\qquad
\Phi_\epsilon=-\Omega(z)f_{\mathrm{mod},\epsilon},
\qquad z=E+i\epsilon .
\]
Suppose the actual global-to-model identification realizes the first term as a uniformly form-bounded function of the coordinate in (12), with its finite border companions. Equations (11)–(12) then give
\[
\epsilon\|u_\epsilon\|^2\to0,\qquad
\epsilon\|D_{\mathrm{mod}}f_{\mathrm{mod},\epsilon}\|^2\to0.
\]
Writing \(w_\epsilon=R_A(z)\Phi_\epsilon\), one obtains

$$
\epsilon\|w_\epsilon\|^2
\le2\epsilon\|u_\epsilon\|^2
+2\epsilon\|D_{\mathrm{mod}}f_{\mathrm{mod},\epsilon}\|^2
\longrightarrow0.
\tag{15}
$$

If, in addition, the full combined \(\Phi_\epsilon\) converges in a strictly positive physical form-dual space and the strict reference returns converge in its paired negative graph, the nonreal optical identity passes to the boundary:

$$
\boxed{
\operatorname{Im}
\langle\Phi,R_A^+(E)\Phi\rangle
=\lim_{\epsilon\downarrow0}
\epsilon\|R_A(E+i\epsilon)\Phi_\epsilon\|^2
=0.
}
\tag{16}
$$

Every term of \(\Phi=-\Omega f\) remains in this pairing. Neither an individual probe forcing nor an isolated point-neck term is assigned its own optical zero. Positive-dual residual convergence is still necessary even though all original probe coordinates in (13) have zero scaled Hilbert norm.

## Remaining global selection

The new exact global border retains the finite fast self-energy, its positive mixed physical metric, and the original source constraint. Its conditional finite-test construction removes the need to prove kernel square integrability or equality of the two selected kernels before choosing a reflected physical border. Equations (11)–(13) then settle absorption for all actual global retained and original source coordinates.

The remaining analytic premise is one actual global selected Fredholm realization with its reflected cokernel identification and bounded bordered boundary convergence. The whole deep-product triple from the preceding batch supplies an admitted block, not that entire geometric network. The local unpenalized field and regular/probe coefficients still require the exact residual comparison recorded in (14), rather than identification by notation. Finally, (16) requires convergence of the complete regular source in its positive physical dual norm. No global inverse or physical-kernel \(L^2\) conclusion is asserted without these inputs.
