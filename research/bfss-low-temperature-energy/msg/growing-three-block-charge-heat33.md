# Growing small blocks in the charge comparison

The complete three-block charge comparison extends uniformly to the canonical unordered rank union \((N-p-q,p,q)\) with \(p+q\le N^{5/12}\). At fixed positive mass and strong base-inertia gap, every carrier of adjoint degree \(O(N)\) has logarithmic Dirichlet heat cost \(O(N^{47/24}\sqrt{\log N})=o(N^2)\) against the original full-singlet trace. The construction uses one isometry on the entire union and introduces no rank label.

The complete [entry](../ENTRY.md) and [problem](../input/problem.md) were reread. Root requested this uniform growing-rank extension of the [three-block theorem](three-block-charge-heat32.md), with the stated rank cap chosen for the separate global rank investigation. Lacia and the same existing focused reviewer checked the weighted block-scalar gap, every rank factor in the normal geometry and full connection, and the canonical union. Lacia then read the complete written source. Root independently read every paragraph and all 21 displays, and the same existing reviewer completed the sole [full-file audit](growing-three-block-charge-heat-review33.md), including every form-domain, uniformity, and scope statement. Both complete audits passed without a correction. This records complete audits of shared development, without claiming blind discovery.

## Statement

Fix \(m,g,B_*>0\) and \(I=[\beta_-,\beta_+]\Subset(0,\infty)\). At rank \(N\ge8\), let \(d=N^2-1\), retain the entire prescribed fermion fiber \(\mathscr F_N\), and use the original inertia \(\mathcal I_X=\sum_{I=1}^9\operatorname{ad}_{X_I}^2\) on traceless Hermitian color matrices. Let \(\mathcal B_N\) be the union of all regular unordered block components satisfying

\[
\begin{gathered}
\operatorname{Comm}(B)=\mathbb CP_0\oplus\mathbb CP_1\oplus\mathbb CP_2,
\qquad (n_0,n_1,n_2)=(N-k,p,q),\\
p,q\ge1,\qquad k=p+q\le N^{5/12},\qquad
\lambda_3(\mathcal I_B)>g,\qquad r_0=\sqrt g/1024,\\
Y\in N_B\mathcal B_N
=\{Y\text{ cross-block}:\sum_I[B_I,Y_I]=0\},\qquad \rho=|Y|,\\
\Omega_-^{(N)}=\{B+Y:B\in\mathcal B_N,\ \rho<r_0\},\qquad
\Omega_+^{(N)}=\{B+Y:B\in\mathcal B_N,\ \rho<2r_0\}.
\end{gathered}
\tag{1}
\]

The rank-\((N-k)\) projector is the unique largest projector because \(k<N/2\). The two other projectors are unordered, including when \(p=q\). The [global normal-tube theorem, (31)](three-block-inertia-rounding26.md#general-block-count) applies to this entire union: the normal map is smooth and globally injective on \(\Omega_+^{(N)}\), with a gauge-equivariant inverse giving the unique nearest base in the three-block reducible set. All block-diagonal tangent variations are retained, and no cap on the base matrices is imposed.

For an irreducible carrier \(E\subset\operatorname{ad}^{\otimes s}\), \(1\le s\le B_*N\), let \(H_{E,m}^-\) be the ordinary Dirichlet restriction of the original componentwise Hamiltonian. Then

\[
\begin{gathered}
Z_E^-(\beta)=\operatorname{Tr}_{[L^2(\Omega_-^{(N)})\otimes\mathscr F_N\otimes E]^{SU(N)}}
e^{-\beta H_{E,m}^-},\\
\boxed{\displaystyle
\sup_{\beta\in I}\log\frac{Z_E^-(\beta)}{Z_s(\beta)}
\le C_{m,g,I,B_*}N^{47/24}\sqrt{\log(100N)}
\qquad(N\ge N_{m,g,I,B_*}).}
\end{gathered}
\tag{2}
\]

The numerator is a multiplicity trace without a carrier factor or division by \(\dim E\). The denominator is the unrestricted original full-singlet trace at the same rank, mass, and final temperature. The trivial carrier follows directly by Dirichlet min--max, and an empty source is harmless. The theorem concerns the canonical union in (1), without asserting that it covers the whole region \(\lambda_3(\mathcal I_X)>g\).

On a component with smaller total rank \(k\), set

\[
\begin{gathered}
a_k=\sqrt{k}\,N^{-1/4},\qquad R_k=2a_k,\qquad
a_*:=N^{-1/24},\qquad a_k\le a_*,\\
L_N=\log(100N),\qquad \eta_k=a_k,\qquad
\epsilon_0=N^{-1/4}\sqrt{L_N},\qquad
h=\frac{a_k^2}{4k}=\frac14N^{-1/2}.
\end{gathered}
\tag{3}
\]

The gap \(h\) and frame Young parameter \(\epsilon_0\) are common to every component. At sufficiently large rank, \((4+\sqrt3)a_*<r_0\) and all Young parameters are at most one. Constants below are uniform over the allowed ranks; dependence on the fixed positive \(g\) is permitted.

## Weighted weak inertia

Let \(\mathcal C_0\) be the two-dimensional real space of traceless block scalars. Use \(L_Zt=(i[t,Z_I])_I\), put \(Q=(L_Y|_{\mathcal C_0})^*L_Y|_{\mathcal C_0}\), and write \(M\) for the mixed column of \(\mathcal I_{B+Y}\) relative to \(\mathcal C_0\oplus\mathcal C_0^\perp\). Normality gives \(\mathcal I_{B+Y}t=\mathcal I_Yt\). The exact Schur estimates from the three-block proof retain their constants:

\[
\begin{gathered}
Q\le4\rho^2I,\qquad M^*M\le4\rho^2Q,\qquad
\mathcal I_{B+Y}|_{\mathcal C_0^\perp}\ge(\sqrt g-2\rho)^2I,\\
\mathcal I_{B+Y}\ge
\begin{pmatrix}Q/2&0\\0&(g/4)I\end{pmatrix}
\quad(\rho<2r_0),\\
\operatorname{Tr}_{\mathcal C_0}Q
=\sum_{i<j}r_{ij}^2\left(\frac1{n_i}+\frac1{n_j}\right)
\ge\frac{\rho^2}{k},\qquad
\lambda_2(\mathcal I_{B+Y})\ge\frac{\rho^2}{4k}.
\end{gathered}
\tag{4}
\]

Here \(Y_{ij}\) is the Hermitian edge tuple and \(r_{ij}=|Y_{ij}|\), so \(\rho^2=\sum_{i<j}r_{ij}^2\). To obtain the block lower bound, Young's inequality spends half of \(Q\) and at most \(8\rho^2\) from the strong diagonal, leaving at least \(g/4\). Both eigenvalues of \(Q/2\) lie below that value. Thus min--max identifies the second eigenvalue of the lower block operator as \(\lambda_{\max}(Q)/2\ge\operatorname{Tr}Q/4\). Every edge has an endpoint of rank at most \(k\), proving the displayed trace lower bound. This argument does not infer a first-eigenvalue floor from one nonzero edge.

Translate each of the three edge radii by \(a_k\). The actual target weak diagonal has a uniform lower bound. For a block scalar \(t=\sum_i x_iP_i\) with \((N-k)x_0+px_1+qx_2=0\), put \(u=x_1-x_0\) and \(v=x_2-x_0\). Then

\[
\begin{gathered}
\|t\|_{\rm HS}^2=p u^2+q v^2-\frac{(pu+qv)^2}{N}
\le k(u^2+v^2),\\
\langle t,Q_Ft\rangle
=\sum_{i<j}(r_{ij}+a_k)^2(x_i-x_j)^2
>a_k^2(u^2+v^2)\ge\frac{a_k^2}{k}\|t\|_{\rm HS}^2
\quad(t\ne0),\\
\mathcal I_{B+F_k(Y)}>\frac{a_k^2}{2k}I=\frac12N^{-1/2}I>hI.
\end{gathered}
\tag{5}
\]

The two edges joining the largest block to the smaller blocks already prove the middle line. The final line uses (4) at the actual translated tuple, whose radius will remain below \(2r_0\); \(g/4\) exceeds \(a_k^2/(2k)\) for large rank. The edge origins, omitted when writing this pointwise map, are restored by form closure below.

## Canonical union and cutoff

At each fixed \(N\), there are finitely many allowed unordered rank types. Each type is both open and closed relative to the regular gapped base, because the ranks of smooth minimal projectors are locally constant. The unique largest projector makes \(k(B)=N-\operatorname{rank}P_{\max}(B)\) intrinsic. It follows that \(a_k\) is locally constant on the base. Its derivatives vanish on every open tube component, including under an exchange of the two smaller blocks.

Choose a smooth angle \(\vartheta\), zero below one and \(\pi/2\) above two, with \(|\vartheta'|\le2\). On each canonical component set \(\chi_{\rm out}=\sin\vartheta(\rho/R_k)\), \(\chi_{\rm in}=\cos\vartheta(\rho/R_k)\). Since \(|\nabla_X\rho|=1\) away from the base and the cutoffs are constant near it,

\[
\begin{gathered}
\chi_{\rm in}^2+\chi_{\rm out}^2=1,\qquad
\chi_{\rm in}\ne0\Longrightarrow\rho<4a_k,\\
\chi_{\rm out}\ne0\Longrightarrow\rho>2a_k
\Longrightarrow\lambda_2(\mathcal I_X)>N^{-1/2},\\
w_N:=\sup_{X\in\Omega_-^{(N)}}\frac1{2N}
\sum_{j\in\{{\rm in},{\rm out}\}}|\nabla\chi_j|^2
\le\sup_k\frac2{NR_k^2}
=\sup_k\frac1{2kN^{1/2}}\le C N^{-1/2}.
\end{gathered}
\tag{6}
\]

Define \(\Omega_{\rm in}\) and \(\Omega_{\rm out}\) by the respective componentwise conditions \(\rho<4a_k\) and \(\rho>2a_k\) inside \(\Omega_-^{(N)}\). These are open sets. A compact source core splits over the finitely many disjoint open rank-type subsets; the ordinary Dirichlet form on the union is their direct sum. Their relative boundaries contain no point of the gapped canonical tube, so this split has no interior interface or derivative cost. Positive cutoff truncation and source form approximation put each product in the corresponding ordinary branch domain. The outer branch extends by zero into the Dirichlet domain on \(\mathcal D_N=\{\lambda_2>N^{-1/2}\}\).

## Rank dependence of the geometry

All exact three-block identities remain valid for these ranks. The rank dependence that was fixed in the preceding theorem must now be retained. Put \(S=(N-k)k+pq\). In the anti-Hermitian cross-generator convention \(O_ZK=([K,Z_I])_I\), let \(\Gamma=O_B^*O_B|_{\mathfrak m}\), \(D_Y=P_{\rm diag}O_Y\), and \(C_Y=O_B^*O_Y\). Then

\[
\begin{gathered}
\Gamma\ge gI,\qquad S=Nk-k^2+pq\le Nk,\qquad
\dim_{\mathbb R}\mathfrak m=2S,\qquad
D:=\dim N_B\mathcal B_N=16S,\qquad
\mathcal R:=\operatorname{Tr}_{\mathfrak m}\Gamma^{-1}\le\frac{2Nk}{g},\\
S_Y=\begin{pmatrix}
0&-D_Y\Gamma^{-1/2}\\
-\Gamma^{-1/2}D_Y^*&-\Gamma^{-1/2}C_Y\Gamma^{-1/2}
\end{pmatrix},\qquad
\operatorname{Tr}S_Z^2\le\frac{6N}{g}|Z|^2,\qquad
\operatorname{Tr}S_Z=0,\\
A_Y=I-S_Y,\qquad
s_0:=\sup_{\rho<2r_0}\|S_Y\|\le\frac{84(2r_0)}{\sqrt g}<\frac14.
\end{gathered}
\tag{7}
\]

The mixed shape and full orbit-orbit cycle block are retained. Normality makes \(C_Y\) self-adjoint. The trace-square estimate uses two mixed copies and one cycle copy of \(\|O_Z\Gamma^{-1/2}\|_{\rm HS}^2\le2N|Z|^2/g\); it does not acquire a factor \(k\). Minimality follows from an edgewise \(\Gamma\)-eigenbasis, whose diagonal orbit accelerations are block diagonal. These arguments and the uniform shape bound apply on the entire rank union.

For the exact normal volume \(J\,d\operatorname{vol}_{\mathcal B_N}\,dY\), write \(\ell=\log J\). The full Schur determinant and free derivatives are

\[
\begin{gathered}
P_Y=\Gamma+C_Y-D_Y^*D_Y\ge\tfrac12\Gamma,\qquad
J=\frac{\det_{\mathbb R}P_Y}{\det_{\mathbb R}\Gamma},\\
d_B\ell[H]
=2\operatorname{Tr}\bigl(P_Y^{-1}O_H^*(O_B+\tfrac12O_Y)\bigr)
-2\operatorname{Tr}(\Gamma^{-1}O_H^*O_B),\\
d_Y\ell[Z]
=2\operatorname{Tr}\bigl(P_Y^{-1}O_Z^*(\tfrac12O_B-P_{\rm diag}O_Y)\bigr),\qquad
\|d_B\ell\|+\|d_Y\ell\|\le C\sqrt{N\mathcal R}.
\end{gathered}
\tag{8}
\]

As before, extend \(C_Y\) off the normal constraint by its symmetric part when taking these free derivatives. The [cap-free trace-gradient contraction](radial-charge-transfer29.md#normal-jacobian) applies on \(\mathfrak m\). Its normalized operator factors have bounds \(1+\rho/\sqrt g\), \(1/2+2\rho/\sqrt g\), and one, independent of the ranks and base matrix norm.

With \(\Pi=P_{\rm cross}-O_B\Gamma^{-1}O_B^*\), the complete normal-parallel derivative for \(\xi=H+O_BK\) in the moving block frame is still \(\widehat Y'=O_B\Gamma^{-1}O_Y^*H-\Pi[K,Y]\). It follows that

\[
\begin{gathered}
\|\widehat Y'\|\le\frac{2\rho}{\sqrt g}
\bigl(\|H\|+\|O_BK\|\bigr),\qquad
|\nabla^h\ell|^2\le CN\mathcal R\le C_gN^2k,\\
|\Delta_Y\ell|\le\frac{6ND}{g(1-s_0)^2},\qquad
|\nabla_Y\ell|^2\le\frac{36N^2\rho^2}{g^2(1-s_0)^2},\\
V_J=\frac{\Delta_Y\ell}{4N}+\frac{|\nabla_Y\ell|^2}{8N},\qquad
|V_J|\le C\left(\frac Dg+\frac{N\rho^2}{g^2}\right)\le C_gNk.
\end{gathered}
\tag{9}
\]

The cycle block in (7) is essential to the cancellation giving \(\widehat Y'\). Its bound is on one complete horizontal functional, so no tangent-dimension factor is added. In the last line, \(D\le16Nk\), \(\rho^2\le4r_0^2\), and \(k\ge2\) absorb the normal-gradient contribution. Thus no hidden \(k^2\) occurs in either drift.

Flatten only the normal Jacobian, \(u=J^{1/2}\psi\). The original kinetic form, with the complete coefficient space and original base measure, is

\[
T[\psi]=\frac1{2N}\int|\nabla_Yu|^2
+\frac1{2N}\int\left|A_Y^{-1}
\left(\mathcal Hu-\tfrac12\nabla^h\ell\,u\right)\right|^2
+\int V_J|u|^2.
\tag{10}
\]

In particular each nonnegative term on the right is bounded by \(T+C_gNk\|\psi\|^2\) on a rank component. No base-density factor is flattened or differentiated.

## Edgewise transfer on the union

For each edge \(e=ij\), put \(D_e=16n_in_j\ge16\) and \(u_e=Y_e/r_e\) away from its origin. Define the same shift on all three edges of a component:

\[
\begin{gathered}
F_k(Y)_e=(r_e+a_k)u_e,\qquad
|F_k(Y)-Y|=\sqrt3a_k,\qquad
J_{F_k}=\prod_e(1+a_k/r_e)^{D_e-1},\\
(\mathcal U_ku)(B,F_k(Y))=J_{F_k}(Y)^{-1/2}u(B,Y),\qquad
U_k=J(F_k(Y))^{-1/2}\mathcal U_kJ(Y)^{1/2},\\
DF_k|_e=P_{r_e}+(1+a_k/r_e)P_{t_e},\qquad
D_k=(DF_k)^{-1},\qquad \|D_k\|\le1,\qquad
\|\nabla_Y\mathcal U_ku\|_2^2\le\|\nabla_Yu\|_2^2.
\end{gathered}
\tag{11}
\]

Extend by zero unless every target edge radius exceeds \(a_k\). The final inequality follows edge by edge from the radial half-density identity: the radial derivative is translated unchanged, while the angular and nonnegative centrifugal terms decrease. Its centrifugal coefficient is \((D_e-1)(D_e-3)/4\). This proof retains all other variables and arbitrary fermion and carrier coefficients.

The complete connection estimate is uniform in \(k\). Block-diagonal base transport preserves the individual edge metrics and commutes with (11). Along a pure cross orbit use \(A_K=\Pi\operatorname{ad}_K\Pi\), a skew endomorphism mixing the three edges. For a complete orthonormal orbit basis with \(K_l=\Gamma^{-1/2}e_l\), put \(A_l=A_{K_l}\). Exact half-density conjugation gives

\[
\begin{gathered}
v_l=D_kA_lF_k-A_lY,\qquad
\mathcal U_k^{-1}\mathcal H'_l\mathcal U_k-\mathcal H_l
=-\left(v_l\cdot\nabla+\tfrac12\operatorname{div}v_l\right),\\
\sum_l|v_l\cdot\nabla u|^2
\le\frac{C(\rho+a_k)^2}{g}|\nabla_Yu|^2,
\qquad \mathcal H_l=\partial_l-(A_lY)\cdot\nabla_Y.
\end{gathered}
\tag{12}
\]

Indeed the map from a unit orbit coefficient vector to its generator has norm at most \(g^{-1/2}\), and \(\|[K,Y]\|\le2\|K\|\rho\). Contraction of \(D_k\) bounds the map from these coefficients to \(v_l\) by \(2(|F_k|+\rho)/\sqrt g\). Duality controls the entire first-order row without a factor \(\dim\mathfrak m\).

The amplitude part is equally important. Skewness of \(A_l\) and change-of-variables divergence give

\[
\begin{gathered}
\operatorname{div}v_l
=-\langle D_kA_lF_k,\nabla\log J_{F_k}\rangle
=\sum_e\frac{(D_e-1)a_k}{r_e(r_e+a_k)}
\langle u_e,(A_lF_k)_e\rangle,\\
Z=\sum_e\frac{(D_e-1)a_k}{r_e(r_e+a_k)}u_e,\qquad
\tfrac12\operatorname{div}v_l=\tfrac12\langle Z,[K_l,F_k]\rangle,\\
\sum_l|\tfrac12\operatorname{div}v_l|^2
\le\frac{|F_k|^2|Z|^2}{g}
\le\frac{C(\rho+a_k)^2}{g}\sum_e\frac{(D_e-1)^2}{r_e^2},\\
\int\frac{(D_e-1)^2}{r_e^2}|u|^2
\le\frac{4(D_e-1)^2}{(D_e-2)^2}\int|\nabla_eu|^2
\le\frac{225}{49}\int|\nabla_eu|^2.
\end{gathered}
\tag{13}
\]

The amplitude row is one scalar Hilbert--Schmidt functional of the orbit generator. Thus its bound contains neither an orbit count nor a new factor \(k\). There remain exactly three edges, and the Hardy constant is uniform for every \(D_e\ge16\). On \(\rho<4a_k\), (12)--(13) bound the squared physical full connection error by \(C_g\sigma_k^2T_{\rm vert}[u]\), where \(\sigma_k=(4+\sqrt3)a_k\) and \(T_{\rm vert}=\|\nabla_Yu\|_2^2/(2N)\).

The complete shape is linear in the normal vector, so \(\|A_{F_k}^{-1}A_Y-I\|\le C_ga_k\). The two horizontal Jacobian drifts in (9) have squared row at most \(C_gN^2k\). Combining these facts with (10)--(13) and Young's inequality gives

\[
\begin{gathered}
T[U_k\psi]\le
\left[1+C_g\left(a_k+\eta+\frac{\sigma_k^2}{\eta}\right)\right]T[\psi]
+C_g\left(1+\eta^{-1}+\frac{\sigma_k^2}{\eta}\right)Nk\|\psi\|^2,\\
T[U_k\psi]\le(1+C_ga_k)T[\psi]
+C_g(1+a_k^{-1})Nk\|\psi\|^2
\qquad(\eta=a_k).
\end{gathered}
\tag{14}
\]

The complete connection error contributes \(C_g\sigma_k^2T_{\rm vert}/\eta\), while the horizontal Jacobian drift contributes \(C_g(1+\eta^{-1})Nk\). Conversion of the nonnegative source terms in (10) adds the displayed scalar \(\sigma_k^2Nk/\eta\). Keeping these contributions separate verifies every rank dependence in (14).

At each fixed rank, every edge origin has codimension \(D_e>2\) and zero \(H^1\) capacity. Their finite union may be omitted from a compact core. The radial identity gives zero trace at each translated inner boundary \(r'_e=a_k\); (14) extends the transformation to the full ordinary source Dirichlet kinetic form. Compact-base exhaustion and gauge averaging handle an unbounded base. The source boundary \(\rho=4a_k\) and all base boundaries are handled by Dirichlet approximation. The image radius is less than \((4+\sqrt3)a_k<r_0\), so zero extension lies in the original ambient form domain. No uniform capacity constant in \(N\) is required.

A permutation of the smaller projectors permutes the three factors in (11), including their dimensions, and leaves the transformation unchanged. Its base is fixed. Global uniqueness of the nearest base therefore keeps the images of distinct rank-type components disjoint. Combining their maps defines one isometry \(U\) on \(\Omega_{\rm in}\), with no rank enumeration label. Local constancy of \(a_k\) means that this combination introduces no horizontal derivative. Formula (5) gives the same actual gap \(h\) on the entire image.

## Original Hamiltonian and uniform coefficient

Let \(\Delta=F_k(Y)-Y\), \(b_k=\sqrt3a_k\), and \(R_X^2=\sum_I\|X_I\|_{\rm HS}^2\). The original multiplication estimates from [radial transfer](radial-charge-transfer29.md#expanded-inertia-and-interaction) hold for this displacement:

\[
\begin{aligned}
|V(X+\Delta)-V(X)|&\le3b_kV(X)+10b_kNR_X^2+3Nb_k^3,\\
M_m(X+\Delta)-M_m(X)&\le\tfrac12m^2b_kNR_X^2+m^2Nb_k,\\
\|F(X+\Delta)-F(X)\|&\le\sqrt{32N(N^2-1)}\,b_k,\\
R_{X+\Delta}^2-R_X^2&=2a_k\sum_e r_e+3a_k^2\le Ca_k^2\le C_g.
\end{aligned}
\tag{15}
\]

The quartic bound uses only the norm of the displacement, the mass cross term uses \(B\perp\Delta\), and the Yukawa estimate acts on the entire prescribed fermion fiber. The exact half-density transports all multiplication expectations. The physical Hamiltonian and mass have not been rescaled.

Use the original coercivity \(H+B_N\ge T+V+M_m/2\ge0\), with \(B_N=32d/m^2\). Equations (14)--(15) give the componentwise positive-form estimate and its uniform consequence

\[
\begin{gathered}
H[U_k\psi]\le H_{E,m}[\psi]
+C_{m,g}a_k(H_{E,m}+B_N)[\psi]
+C_{m,g}\bigl[(1+a_k^{-1})Nk+a_kN^{3/2}\bigr]\|\psi\|^2,\\
a_kN^2=N^{7/4}\sqrt k\le N^{47/24},\qquad
\frac{Nk}{a_k}=N^{5/4}\sqrt k\le N^{35/24},\qquad
a_kN^{3/2}=N^{5/4}\sqrt k,\\
H[U\psi]\le(1+C_{m,g}a_*)H_{E,m}^{\Omega_{\rm in}}[\psi]
+C_{m,g}N^{47/24}\|\psi\|^2.
\end{gathered}
\tag{16}
\]

The first line follows by placing every positive kinetic, quartic, and mass error under coercivity; the term \(Nb_k^3\) is absorbed in the displayed scalar allowance. To pass to the union, increase the coefficient only on \(H+B_N\), which is nonnegative. Its additional shift is \(O(a_*B_N)=O(N^{47/24})\). This does not assume that the signed Hamiltonian itself is nonnegative. The finitely many rank-type source forms sum directly, and the same target form sums on their disjoint images. Thus (16) is one all-input form inequality on the full inner union.

## Common frame and label

The [full-carrier word frame](radial-charge-transfer29.md#full-carrier-frame) on the actual region \(\mathcal I_X>hI\) has a rank-uniform cap-independent derivative row. For a cap \(R\), it satisfies

\[
\begin{gathered}
W_E^*W_E=I_E,\qquad W_E(UXU^*)\rho_E(U)=W_E(X),\\
Q_{W_E}:=\sum_\alpha(\partial_\alpha W_E)^*(\partial_\alpha W_E)
\le C_{B_*}\frac{N^2L_N}{h}I_E,\\
\log d_{\rm label}\le271s\log P_R,\qquad
P_R=100(3+N+R+R^{-1}+h+h^{-1}).
\end{gathered}
\tag{17}
\]

The tensor proof retains orthogonality of normal insertions, the total carrier Casimir \(C_E\le2s(N+s-1)\), and the sampled residual power \((100N)^{-8}\). The operator row includes arbitrary full-Fock coefficients. It depends on the actual tuple and common \(h\), not on its nearest-base rank type.

Use the same invariant shell partition indexed by \(j\ge0\) in \(\log_2(1+R_X^2/N)\), with caps \(R_j=4\sqrt{N2^{j+2}}\). Because \(h=N^{-1/2}/4\), its globally defined frame \(\mathcal W_E\), label dimensions \(d_j\), and nonnegative label energies obey

\[
\begin{gathered}
\mathcal W_E^*\mathcal W_E=I_E,\qquad
Q_{\mathcal W_E}\le C_{B_*}\frac{N^2L_N}{h}I_E,\qquad
\log d_j\le C_{B_*}N(L_N+j),\\
e_j=\frac2{\beta_-}\bigl[\log d_j+2\log(j+2)+\log2\bigr],\qquad
\sum_{j\ge0}d_je^{-\nu e_j}\le1\quad(\nu\ge\beta_-/2),\\
\sum_{j\ge0}\chi_j(R_X)^2e_j\le C_{I,B_*}(NL_N+R_X^2).
\end{gathered}
\tag{18}
\]

The shell derivative row is \(C/N\); its mixed term vanishes by the skew-Hermitian frame connection. The last line is paid by mass coercivity, and (15) retains the same bound after transfer. This accounts for the entire label energy and heat sum without a cap or an unbounded entropy assumption. These are shell labels only; no rank label is introduced.

Let \(\mathscr V=\mathcal W_EU\), with target the full-singlet ancillary space and Hamiltonian \(\mathbb H_{\rm out}=\bigoplus_j[(H_{N,m}+e_j)\otimes I_{\mathbb C^{d_j}}]\). The common frame product rule with \(\epsilon_0\) from (3), followed by (16), gives

\[
\begin{gathered}
\mathbb H_{\rm out}[\mathscr V\psi]
\le(1+\alpha_N)H_{E,m}^{\Omega_{\rm in}}[\psi]+A_N\|\psi\|^2,\\
0\le\alpha_N\le C_{m,g,I,B_*}
\left(N^{-1/24}+N^{-1/4}\sqrt{L_N}\right),\\
0\le A_N\le C_{m,g,I,B_*}
\left(N^{47/24}+N^{7/4}\sqrt{L_N}\right).
\end{gathered}
\tag{19}
\]

Indeed the physical frame row is \(O_{B_*}(N^{3/2}L_N)\). Its Young cost and relative coercivity shift are \(O_{B_*}(N^{7/4}\sqrt{L_N})\), while the full radial cost is (16). The ancillary contribution is \(O(NL_N)\) plus an \(O(1/N)\) relative coefficient. Coercivity also covers any increase to a uniform coefficient during this composition.

The edge-capacity argument, locally finite shells, uniform derivative row, and mass control extend \(\mathscr V\) to the complete source Hamiltonian form domain. It is a single exact isometry on the entire inner rank union; its range extends into the original ambient full-singlet form domain. It preserves the nonzero spectrum and entropy of every source density operator whenever the latter is defined. No source Gibbs moment or localization estimate enters this form construction.

## Heat comparison

Use variational min--max with \(u=\beta/(1+\alpha_N)\ge\beta_-/2\). The ancillary heat sum (18) and the [original fixed-mass full-singlet energy bound](unitary-word-adjoint-heat23.md#normalized-heat-comparison), on \([\beta_-/2,\beta_+]\), give

\[
\begin{gathered}
Z_E^{\Omega_{\rm in}}(\beta)
\le e^{uA_N}\operatorname{Tr}e^{-u\mathbb H_{\rm out}}
\le e^{uA_N}Z_s(u),\\
\log Z_s(u)-\log Z_s(\beta)\le(\beta-u)\mathcal E_{m,I}N^2,\\
\log\frac{Z_E^{\Omega_{\rm in}}(\beta)}{Z_s(\beta)}
\le C_{m,g,I,B_*}\left(N^{47/24}+N^{7/4}\sqrt{L_N}\right).
\end{gathered}
\tag{20}
\]

The temperature change is retained until the second line. The singlet trace and mass are the original ones.

The whole outer union is one ordinary Dirichlet subregion of \(\mathcal D_N\), by (4)--(6). Zero extension and the [shrinking-gap theorem](shrinking-gap-charge-heat31.md) apply directly to that union. The two-cutoff isometry then yields

\[
\begin{gathered}
Z_E^{\Omega_{\rm out}}(\beta)\le Z_E^{\mathcal D_N}(\beta)
\le Z_s(\beta)\exp\{C_{m,I,B_*}N^{47/24}\sqrt{L_N}\},\\
Z_E^-(\beta)\le e^{\beta w_N}
\left[Z_E^{\Omega_{\rm in}}(\beta)+Z_E^{\Omega_{\rm out}}(\beta)\right],\\
\log\frac{Z_E^-(\beta)}{Z_s(\beta)}
\le C_{m,g,I,B_*}N^{47/24}\sqrt{L_N}.
\end{gathered}
\tag{21}
\]

This proves (2). Both heat assemblies use isometric variational min--max, not operator monotonicity of the exponential. There is no sum over individual rank-type heat bounds and hence no rank-count heat factor. The physical IMS allowance is the single uniform \(w_N\) in (6).

## Scope

The theorem treats the complete canonical unordered three-block tube union with smaller total rank \(p+q\le N^{5/12}\), fixed strong base gap, and adjoint degree \(O(N)\). It includes every edge origin through ordinary Dirichlet closure, retains the full connection and cycle Jacobian, and uses the original Hamiltonian, fermion fiber, mass, and final temperature. Its constants are uniform across all allowed unordered ranks.

No coverage of the entire \(\lambda_3>g\) region or of larger smaller-block totals is inferred. The result does not localize the actual Gibbs or deleted-corner state into this union, control other weak-direction counts, or settle the remaining leading rank defect. It proves none of the prescribed planar, mass-removal, or low-temperature limits.
