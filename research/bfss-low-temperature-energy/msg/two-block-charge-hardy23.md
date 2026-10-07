# Two-block charge Hardy estimate

This note bounds the **vertical Gauss-charge difference only** on a regular two-block normal tube of the actual BFSS configuration space. It retains the full prescribed fermion Fock space. A single-direction charge bound, the complete inverse-inertia Schur complement, and a weighted normal Hardy inequality give a rank improvement on that local form. No charge-absorption frame, whole-Gibbs estimate, complete Hamiltonian work bound, or normalized charged-to-singlet heat comparison is constructed.

The [entry](../ENTRY.md), [problem](../input/problem.md), and current charged-frame journal record were read. The normal geometry is the partially noncommuting branch of [block normal geometry](../work/block-normal-geometry.md), specialized to exactly two blocks.

## Physical form and tube

Put \(N=p+q\), \(p,q\ge1\), \(d=N^2-1\). Identify the real Lie algebra with traceless Hermitian matrices of norm \(\|K\|^2=\operatorname{Tr}K^2\), acting on the nine-matrix configuration by

\[
L_XK=(i[K,X_I])_{I=1}^9,
\qquad \mathcal I_X=L_X^*L_X.
\tag{1}
\]

Thus \(\mathcal I_X\) omits the kinetic coefficient \(N\). The physical kinetic form is \(T[\Psi]=(2N)^{-1}\int\|\nabla_X\Psi\|^2dX\). The source adjoint multiplicity space is

\[
\mathcal M_{\rm adj}
=\left[V_{\rm adj}\otimes L^2(\mathbb R^{9d})\otimes\mathcal F_N\right]^{SU(N)},
\qquad \dim\mathcal F_N=2^{8d}.
\]

There is no factor \(d\) in a trace over this multiplicity space. Write \(G_F(K)\) and \(G_e(K)\) for the fermion and external-adjoint self-adjoint generators, respectively.

Take a labeled local reducible branch with representative \(B_I=\operatorname{diag}(B_I^p,B_I^q)\), and assume its Lie stabilizer is precisely the relative \(U(1)\). Its unit generator and nonzero root difference are

\[
t=\operatorname{diag}\left(\sqrt{\frac q{pN}}1_p,-\sqrt{\frac p{qN}}1_q\right),
\qquad \kappa=\sqrt{\frac N{pq}}.
\tag{2}
\]

At every base point in the selected patch assume the **full strong gap** and the cross gap

\[
\mathcal I_B\big|_{t^\perp}\ge g1,
\qquad
L_B^*L_B\big|_{\mathfrak m}\ge r^2 1,
\qquad g,r>0,
\tag{3}
\]

where \(\mathfrak m\) is the real cross-block Lie subspace, of dimension \(2pq\). The constants are uniform on this patch. The cross gap alone does not imply the full strong gap: the internal blocks can approach further reducibility.

All block-diagonal variations and the cross gauge-orbit directions are tangent. The normal vector satisfies

\[
Y\text{ is cross-block},\qquad L_B^*Y=0,
\qquad \rho^2=\sum_I\operatorname{Tr}Y_I^2,
\qquad c:=\dim N_B\mathcal B=16pq.
\tag{4}
\]

Choose a conjugation-compatible injective normal patch \(X=B+Y\), with orthonormal fiber coordinate \(z\), \(|z|=\rho\). Require throughout its support

\[
\rho^2\le g/64,\qquad \|S_Y\|\le\theta<1,
\qquad J(B,Y)=\det(1-S_Y)>0.
\tag{5}
\]

Here \(S_Y\) is the shape operator of the branch. The Euclidean volume is \(dX=J\,d\mathrm{vol}_{\mathcal B}\,dz\). The initial core consists of smooth equivariant vectors compactly supported inside this injective tube and away from \(\rho=0\). All inequalities below are quadratic-form inequalities on that core. They also hold for non-equivariant coefficient-valued tests where the Gauss interpretation is not needed.

Use the original wavefunction and measure, without a \(J^{1/2}\) transformation. The normal kinetic form is

\[
T_\perp[\Psi]=\frac1{2N}\int J\,\|\nabla_z\Psi\|^2\,d\mathrm{vol}_{\mathcal B}\,dz.
\tag{6}
\]

It is a positive part of the original physical kinetic form. The remaining horizontal square retains the moving normal connection; it is not estimated or removed here.

## Statement

At a regular point, write

\[
\mathscr Q_X(G;\Psi)
=\frac1{2N}\sum_{a,b}(\mathcal I_X^{-1})_{ab}
\langle G(t_a)\Psi,G(t_b)\Psi\rangle.
\]

The exact vertical Gauss difference is

\[
\Delta q_{\rm vert}[\Psi]
=\int\left[\mathscr Q_X(G_F;\Psi)
-\mathscr Q_X(G_F+G_e;\Psi)\right]dX.
\tag{7}
\]

Indeed the original charged section has orbital derivative \(-(G_F+G_e)\), whereas a physical singlet has orbital derivative \(-G_F\). Equation (7) retains the cross term and the negative external square. It specifies the vertical normal-form comparison before any charge-absorption map is constructed.

Under (3)–(5),

\[
\boxed{
\begin{aligned}
\Delta q_{\rm vert}[\Psi]\le{}&
\frac{128pq}{(16pq-2)^2}\,T_\perp[\Psi]\\
&+\left[
\frac{128pq}{(16pq-2)r^2(1-\theta^2)}
+\frac{256N}{g}\right]\|\Psi\|^2.
\end{aligned}}
\tag{8}
\]

In particular its right side is at most

\[
\frac{32}{49pq}\,T_\perp[\Psi]
+\left[\frac{64}{7r^2(1-\theta^2)}+\frac{256N}{g}\right]\|\Psi\|^2.
\tag{9}
\]

For fixed positive lower bounds on \(g,r\), fixed \(\theta<1\), and a normalized local input with \(T_\perp=O(N^2)\), this is \(O(N)\), because \(pq\ge N-1\). This conditional local statement assigns neither support nor a conditional energy bound to the actual whole Gibbs state.

## Directional shape bound and weighted Hardy inequality

Let \(H\) be a block-diagonal tangent and \(v_K=L_BK\) an orbit tangent. The branch has
\(\mathrm{II}(H,H')=0\). For exactly two blocks, both \(K\) and \([L,B]\) are cross-block, so \([K,[L,B]]\) is block diagonal and tangent. Consequently \(\mathrm{II}(v_K,v_L)=0\) as well. The shape operator has only the mixed blocks \(H\leftrightarrow v_K\).

Choose an orthonormal orbit basis \(v_{K_j}\). The cross gap gives \(\sum_j|K_j\rangle\langle K_j|\le r^{-2}1_{\mathfrak m}\). A complete orthonormal block-diagonal tangent basis, followed by the full color Casimir identity, gives

\[
\begin{aligned}
\operatorname{Tr}S_Y^2
&=2\sum_{j,H}|\langle Y,i[K_j,H]\rangle|^2\\
&=2\sum_j\sum_I\|[K_j,Y_I]\|^2\\
&\le\frac2{r^2}\sum_{a,I}\|[t_a,Y_I]\|^2
=\frac{4N\rho^2}{r^2}.
\end{aligned}
\tag{10}
\]

The middle equality uses that a commutator of two cross-block matrices is block diagonal and traceless. This is a **single-normal-direction** bound, not a sum over all normal directions.

Since \(S_Y\) has only mixed blocks, its nonzero eigenvalues occur in pairs \(\pm s_j\). At fixed \(B\) and fixed normal direction they scale linearly with \(\rho\). Thus

\[
\frac{\partial_\rho\log J}{\rho}
=-\frac2{\rho^2}\sum_j\frac{s_j^2}{1-s_j^2}
\ge-\frac{4N}{r^2(1-\theta^2)}.
\tag{11}
\]

For the weighted normal divergence,
\(\operatorname{div}_J(z/\rho^2)=(c-2)/\rho^2+(\partial_\rho\log J)/\rho\).
Complete the square \(\int J\|\nabla_z\Psi+a z\Psi/\rho^2\|^2\ge0\), with \(a=(c-2)/2\). The compact core has no boundary term. Equations (10)–(11) imply

\[
\int\frac{\|\Psi\|^2}{\rho^2}\,dX
\le\frac4{(c-2)^2}\int J\|\nabla_z\Psi\|^2
+\frac{8N}{(c-2)r^2(1-\theta^2)}\|\Psi\|^2.
\tag{12}
\]

This retains the actual tube Jacobian. It requires no flat-measure substitution and no estimate of a Gibbs inverse-radius moment.

## Full fermion charge and Schur complement

If a traceless Hermitian matrix \(K\) has eigenvalues \(k_a\), the complete fermion generator obeys

\[
\|G_F(K)\|=8\sum_{a<b}|k_a-k_b|
\le C_N\|K\|,
\qquad C_N=4\sqrt2\,N\sqrt{N-1},
\qquad \|G_e(K)\|\le\sqrt2\|K\|.
\tag{13}
\]

The equality follows from sixteen independent centered complex root modes per positive color root, each with extremal charge \(|k_a-k_b|/2\). The inequality uses \(\sum_{a<b}(k_a-k_b)^2=N\|K\|^2\). No root mode, internal fermion, or spectator occupation is discarded. In the special direction (2),

\[
\|G_F(t)\|=8pq\kappa,
\qquad \|G_e(t)\|=\kappa,
\qquad \|G_F(t)\|\,\|G_e(t)\|=8N.
\tag{14}
\]

We also use the full row bounds

\[
\sum_aG_F(t_a)^2\le64Nd\,1,
\qquad \sum_aG_e(t_a)^2=2N\,1.
\tag{15}
\]

For the first, the established [one-adjoint Clifford Casimir estimate](../work/charge-amplitude-control.md) is \(Nd/4\); the column triangle inequality over the sixteen real spin species gives \(16^2Nd/4=64Nd\). The second is the adjoint Casimir in the prescribed trace-orthonormal convention.

Now split the **complete** inertia on \(\mathbb Rt\oplus t^\perp\):

\[
\mathcal I_X=\begin{pmatrix}a_0&b^*\\b&A\end{pmatrix},
\qquad a_0=\kappa^2\rho^2.
\]

Normality and \([t,B]=0\) imply \(L_B^*L_Yt=0\): for every Hermitian generator \(K\), invariance of the trace pairing gives \(\langle L_BK,L_Yt\rangle=-\langle L_B(i[t,K]),Y\rangle=0\). The elementary commutator bound gives \(\|L_Y\|\le2\rho\). Consequently (3) and (5) give

\[
\begin{gathered}
b=P_{t^\perp}L_Y^*L_Yt,
\qquad \|b\|\le2\kappa\rho^2,
\qquad A\ge(\sqrt g-2\rho)^2 1\ge g1/4,\\
h=A^{-1}b,
\qquad \|h\|\le\frac{8\kappa\rho^2}{g},
\qquad S=a_0-b^*A^{-1}b\ge\frac34\kappa^2\rho^2.
\end{gathered}
\tag{16}
\]

For example \(b^*A^{-1}b\le16\kappa^2\rho^4/g\), proving the last bound. In two blocks the uncompleted mixed inertia between \(t\) and a cross generator also vanishes exactly: its term linear in \(Y\) vanishes by normality, and its quadratic term pairs a cross matrix with a block-diagonal matrix. Nevertheless \(A^{-1}b\) can have cross components, and none are removed from (16).

For either charge system \(G\), complete the quadratic form as

\[
\|G\Psi\|_{\mathcal I_X^{-1}}^2
=\|G_{t^\perp}\Psi\|_{A^{-1}}^2
+S^{-1}\|G(v)\Psi\|^2,
\qquad v=t-h.
\tag{17}
\]

The same corrected direction \(v\) occurs for both the fermion and external charge. No derivative of \(v\) enters this pointwise vertical form.

Dropping only the negative external square in the difference (7), the strong block is at most
\(32\sqrt2\sqrt d\,\|\Psi\|^2/g\), by (15)–(16). For the weak block, (13)–(16) give the upper coefficient

\[
\begin{aligned}
\frac{2(8pq\kappa+C_N\|h\|)(\kappa+\sqrt2\|h\|)}{N\kappa^2\rho^2}
\le{}&\frac{16pq}{N\rho^2}\\
&+\frac1g\left[
\frac{128\sqrt2pq}{N}
+\frac{(16+2\sqrt2)C_N}{N}\right].
\end{aligned}
\tag{18}
\]

Here \(S^{-1}\le2/(\kappa^2\rho^2)\) was used. The quadratic \(\|h\|^2\) term uses \(\rho^2\le g/64\). In particular the mixed fermion term costs \(O(\sqrt N/g)\), not an additional inverse-radius pole. This depends on using the single-direction external bound in (13), rather than inserting the full external Casimir a second time.

Since \(pq\le N^2/4\), \(\sqrt d\le N\), and \(C_N/N\le4\sqrt2N\), the regular coefficients in (18) and the strong block sum to at most \((128\sqrt2+16)N/g<256N/g\). We have proved the pointwise bound

\[
\mathscr Q_X(G_F;\Psi)-\mathscr Q_X(G_F+G_e;\Psi)
\le\left[\frac{16pq}{N\rho^2}+\frac{256N}{g}\right]\|\Psi\|^2.
\tag{19}
\]

Multiply (12) by \(16pq/N\), use \(\int J\|\nabla_z\Psi\|^2=2NT_\perp[\Psi]\), and add the regular term in (19). This proves (8). The elementary inequality \(16pq-2\ge14pq\) gives (9).

## Domain and scope

One may equivalently write (8) as an upper bound for the nonnegative \(G_F\)-vertical form by the nonnegative source \((G_F+G_e)\)-vertical form, \(T_\perp\), and the norm. Weighted Hardy and closure then extend it to the local kinetic-form closure of the stated compact core; the left multiplication form is lower semicontinuous. This is a local weighted form-domain statement. It does not identify the entire global Gibbs form domain with that closure or provide cutoffs of uniform cost.

The genuine improvement is the control of the relative-charge radial pole, including its full Schur mixing and actual Jacobian, with a coefficient \(O((pq)^{-1})\) on physical normal kinetic energy. The required full strong gap \(g\) is still an assumption. Approaching further reducibility, intersecting branches, and moving between patches requires control that is not supplied here. No estimate of the actual Gibbs mass of a fixed-gap tube, no global invariant cover or overlap bound, and no horizontal charge-frame derivative bound is inferred. The full Hamiltonian work and charged-to-singlet ratio remain open.

The root and the author shared and independently rederived the main mechanism and constants before this source was written. The root subsequently read the complete source and recomputed its constants. The same existing focused collaborator checked the evolving calculation and then independently verified the complete final source, all nineteen equations, and its local closure and scope; the [scoped review](two-block-charge-hardy-review23.md) passes without correction and records this shared provenance. No additional reviewer tree or numerical surrogate is used.
