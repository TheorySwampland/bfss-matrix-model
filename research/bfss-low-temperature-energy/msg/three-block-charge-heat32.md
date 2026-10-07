# Growing charge on a three-block tube

On the canonical unordered \((N-2,1,1)\) normal tube with a fixed positive strong base-inertia gap, every charged multiplicity of adjoint degree \(O(N)\) has logarithmic heat cost \(O(N^{47/24}\sqrt{\log N})=o(N^2)\) against the original unrestricted full-singlet trace. The inner part uses a separate radial translation in each of the three normal edge fibers. Its complete connection cost is small because this part of the tube shrinks with rank. The outer part is covered by the [shrinking second-gap theorem](shrinking-gap-charge-heat31.md).

The complete [entry](../ENTRY.md) and [problem](../input/problem.md) were reread. Root requested this bounded three-block test and identified the weak-eigenvalue, form-domain, and unordered-label checks. Lacia and the same existing focused reviewer developed and checked the full three-cycle Jacobian, edgewise half-density connection, and inner/outer construction. Lacia then read the complete written source. Root independently read every paragraph and all 25 displays, and the same existing reviewer completed the sole [full-file audit](three-block-charge-heat-review32.md), including every form-domain and scope statement. Both complete audits passed without a mathematical correction. Root's two precision requests were to specify the shell range and the enlarged temperature interval in the final energy estimate; both are included below. This records complete audits of shared development, without claiming blind discovery.

## Statement

Fix \(m,g,B_*>0\) and \(I=[\beta_-,\beta_+]\Subset(0,\infty)\). Let \(N\ge4\), \(n=N-2\), \(d=N^2-1\), and retain the entire prescribed fermion fiber \(\mathscr F_N\). Write \(\mathcal I_X=\sum_{I=1}^9\operatorname{ad}_{X_I}^2\) on traceless Hermitian color matrices, with eigenvalues in increasing order. Let \(\mathcal B\) be the union of the regular unordered block components specified by

\[
\begin{gathered}
\operatorname{Comm}(B)=\mathbb CP_0\oplus\mathbb CP_1\oplus\mathbb CP_2,
\qquad (\operatorname{rank}P_0,\operatorname{rank}P_1,\operatorname{rank}P_2)=(n,1,1),\\
\lambda_3(\mathcal I_B)>g,\qquad r_0=\sqrt g/1024,\\
\Phi(B,Y)=B+Y,\qquad
Y\in N_B\mathcal B=\{Y\text{ cross-block}:\sum_I[B_I,Y_I]=0\},\\
\Omega_-=\{\Phi(B,Y):B\in\mathcal B,\ |Y|<r_0\},\qquad
\Omega_+=\{\Phi(B,Y):B\in\mathcal B,\ |Y|<2r_0\}.
\end{gathered}
\tag{1}
\]

The labels in (1) are local notation: only the rank-\(n\) block is distinguished, and the two rank-one blocks are unordered. The [global normal-tube theorem, (31)](three-block-inertia-rounding26.md#general-block-count) makes \(\Phi\) a smooth globally injective local diffeomorphism on \(\Omega_+\). Its inverse is gauge-equivariant and gives the unique nearest point in the three-block reducible set. In particular these are canonical open subsets of the original Euclidean configuration space. All block-diagonal tangent variations are included. No upper bound on \(B\) is imposed.

For an irreducible carrier \(E\subset\operatorname{ad}^{\otimes s}\), \(1\le s\le B_*N\), use the ordinary Dirichlet restriction of the original componentwise Hamiltonian, and define

\[
\begin{gathered}
\mathscr H_E^-=[L^2(\Omega_-)\otimes\mathscr F_N\otimes E]^{SU(N)},\qquad
Z_E^-(\beta)=\operatorname{Tr}_{\mathscr H_E^-}e^{-\beta H_{E,m}^-},\\
\boxed{\displaystyle
\sup_{\beta\in I}\log\frac{Z_E^-(\beta)}{Z_s(\beta)}
\le C_{m,g,I,B_*}N^{47/24}\sqrt{\log(100N)}
\qquad(N\ge N_{m,g,I,B_*}).}
\end{gathered}
\tag{2}
\]

The numerator is a multiplicity trace, without an additional carrier factor or division by \(\dim E\). The denominator is the original unrestricted full-singlet trace at the same rank, mass, and final temperature. The trivial carrier follows directly by Dirichlet min--max. An empty source is harmless. This theorem concerns \(\Omega_-\), not the entire region \(\lambda_3(\mathcal I_X)>g\).

Use the parameters

\[
a=N^{-1/4},\qquad R_N=2a,\qquad
L_N=\log(100N),\qquad \eta=a,\qquad
\epsilon=a\sqrt{L_N},\qquad h=a^2/4.
\tag{3}
\]

All estimates below are for sufficiently large rank, so \((4+\sqrt3)a<r_0\) and \(\epsilon\le1\). Constants may depend on the fixed gap \(g\); no shrinking-gap assertion is made for the three-block base.

## Weak inertia and cutoff

Let \(\mathcal C_0\) be the two-dimensional real space of traceless block scalars at \(B\), put \(\rho=|Y|\), and write \(L_Zt=(i[t,Z_I])_I\) for Hermitian generators. True normality gives \(\mathcal I_{B+Y}t=\mathcal I_Yt\) for every \(t\in\mathcal C_0\): expand the cross term and use both \([B_I,t]=0\) and \(\sum_I[B_I,Y_I]=0\). With respect to \(\mathcal C_0\oplus\mathcal C_0^\perp\), write the weak diagonal as \(Q=(L_Y|_{\mathcal C_0})^*L_Y|_{\mathcal C_0}\), and the mixed column as \(M\). Then

\[
\begin{gathered}
Q\le4\rho^2I,\qquad M^*M\le4\rho^2Q,\qquad
\mathcal I_{B+Y}|_{\mathcal C_0^\perp}\ge(\sqrt g-2\rho)^2I,\\
2|\langle v,Mt\rangle|
\le\tfrac12\langle t,Qt\rangle+8\rho^2|v|^2,\qquad
\mathcal I_{B+Y}\ge
\begin{pmatrix}Q/2&0\\0&(g/4)I\end{pmatrix}
\quad(\rho<2r_0).
\end{gathered}
\tag{4}
\]

Indeed the strong diagonal is at least \(g/2\), and subtracting \(8\rho^2\) leaves at least \(g/4\) in this radius range. The upper bound on \(Q\) puts both eigenvalues of \(Q/2\) below \(g/4\). Thus the second eigenvalue of the block operator on the right of (4) is exactly \(\lambda_{\max}(Q)/2\); ordinary eigenvalue min--max preserves this ordering.

For an edge \(e=ij\), let \(Y_e\) be the corresponding real Hermitian block-pair tuple and \(r_e=|Y_e|\). The edges are \(01,02,12\), mutually orthogonal, and \(\rho^2=\sum_e r_e^2\). On block scalars with the Hilbert--Schmidt norm, the squared norm of the functional \(x_i-x_j\) is \(1/n_i+1/n_j\). Consequently

\[
\operatorname{Tr}_{\mathcal C_0}Q
=\sum_{i<j}r_{ij}^2\left(\frac1{n_i}+\frac1{n_j}\right)
\ge\rho^2,\qquad
\lambda_{\max}(Q)\ge\tfrac12\operatorname{Tr}Q,\qquad
\lambda_2(\mathcal I_{B+Y})\ge\rho^2/4.
\tag{5}
\]

The factor one half in the middle uses the actual dimension two of the weak space. A single large edge can leave one weak eigenvalue zero; (5) estimates the second eigenvalue only.

Choose a smooth angle \(\vartheta\), zero below one and \(\pi/2\) above two, with \(|\vartheta'|\le2\). Set \(\chi_{\rm out}=\sin\vartheta(\rho/R_N)\) and \(\chi_{\rm in}=\cos\vartheta(\rho/R_N)\). The distance function \(\rho\) satisfies \(|\nabla_X\rho|=1\) away from the base, and these cutoffs are constant near it. Therefore

\[
\begin{gathered}
\chi_{\rm in}^2+\chi_{\rm out}^2=1,\qquad
\chi_{\rm in}\ne0\Longrightarrow\rho<4a,\qquad
\chi_{\rm out}\ne0\Longrightarrow
\rho>2a\Longrightarrow\lambda_2(\mathcal I_X)>N^{-1/2},\\
w_N:=\sup_{X\in\Omega_-}\frac1{2N}\sum_{j\in\{{\rm in},{\rm out}\}}|\nabla\chi_j|^2
\le\frac2{NR_N^2}=O(N^{-1/2}).
\end{gathered}
\tag{6}
\]

Let \(\Omega_{\rm in}=\Omega_-\cap\{\rho<4a\}\) and \(\Omega_{\rm out}=\Omega_-\cap\{\rho>2a\}\), with ordinary Dirichlet forms. Source form approximation and the positive cutoff truncation \((\chi-\delta)_+\) put each product in its branch form domain. Zero extension of the outer branch lies in the Dirichlet domain on \(\mathcal D_N=\{\lambda_2>N^{-1/2}\}\). These statements use compact approximation at each fixed rank, without assumptions on the boundary of the base-gap region.

## Three-cycle Jacobian

Use anti-Hermitian cross generators and \(O_ZK=([K,Z_I])_I\); the equivalent Hermitian convention inserts \(i\). Let \(\mathfrak m\) be the real cross-generator space and \(\Gamma=O_B^*O_B|_{\mathfrak m}\). For fixed local block splitting put \(D_Y=P_{\rm diag}O_Y\) and \(C_Y=O_B^*O_Y\). On the normal fiber \(C_Y\) is self-adjoint: its antisymmetric pairing is the pairing of \(Y\) with the orbit tangent generated by \([K,L]\), which vanishes by normality. The second fundamental form from the [block geometry](../work/block-normal-geometry.md) gives

\[
\begin{gathered}
\Gamma\ge gI,\qquad
\mathcal R:=\operatorname{Tr}_{\mathfrak m}\Gamma^{-1}
\le\frac{4N-6}{g},\qquad
D:=\dim N_B\mathcal B=16(2n+1)=32N-48,\\
S_Y=\begin{pmatrix}
0&-D_Y\Gamma^{-1/2}\\
-\Gamma^{-1/2}D_Y^*&-\Gamma^{-1/2}C_Y\Gamma^{-1/2}
\end{pmatrix},\qquad
\operatorname{Tr}S_Z^2\le\frac{6N}{g}|Z|^2,\qquad
\operatorname{Tr}S_Z=0,\\
A_Y=I-S_Y,\qquad \sup_{\rho<2r_0}\|S_Y\|\le\frac{84(2r_0)}{\sqrt g}<\frac14.
\end{gathered}
\tag{7}
\]

The tangent factors in this matrix are all block-diagonal variations and the normalized cross orbit. The orbit-orbit block is retained; it need not vanish with three blocks. For the trace-square bound, the mixed part is bounded by twice \(\|O_Z\Gamma^{-1/2}\|_{\rm HS}^2\), and the orbit-orbit part by one more copy. Full color completeness gives \(\|O_Z\Gamma^{-1/2}\|_{\rm HS}^2\le2N|Z|^2/g\). To see minimality, diagonalize \(\Gamma\) separately in each edge. The diagonal orbit acceleration of such an eigenvector is block diagonal, so its normal component vanishes. The block-diagonal affine tangent directions also have zero diagonal second fundamental form.

The exact volume is \(J\,d\operatorname{vol}_{\mathcal B}\,dY\), where \(J=\det A_Y>0\). Taking the Schur determinant in (7) gives the full cycle term with its sign:

\[
\begin{gathered}
P_Y=\Gamma+C_Y-D_Y^*D_Y\ge\tfrac12\Gamma,\qquad
J=\frac{\det_{\mathbb R}P_Y}{\det_{\mathbb R}\Gamma},\qquad \ell=\log J,\\
d_B\ell[H]
=2\operatorname{Tr}\bigl(P_Y^{-1}O_H^*(O_B+\tfrac12O_Y)\bigr)
-2\operatorname{Tr}(\Gamma^{-1}O_H^*O_B),\\
d_Y\ell[Z]
=2\operatorname{Tr}\bigl(P_Y^{-1}O_Z^*(\tfrac12O_B-P_{\rm diag}O_Y)\bigr).
\end{gathered}
\tag{8}
\]

For the free derivatives, extend \(C_Y\) off the normal constraint as \((O_B^*O_Y+O_Y^*O_B)/2\), holding the block splitting fixed. This gives exactly the two displayed derivatives. The cap-free trace-gradient contraction from [radial transfer, (6)](radial-charge-transfer29.md#normal-jacobian) applies on \(\mathfrak m\): a functional \(2\operatorname{Tr}(P_Y^{-1}O_Z^*V)\) has norm at most \(24v\sqrt{N\mathcal R}\) if \(\|V\Gamma^{-1/2}\|\le v\). Here the normalized norms in (8) are bounded by \(1+\rho/\sqrt g\), \(1/2+2\rho/\sqrt g\), and one. Hence no matrix-norm cap enters.

Let \(\Pi\) be orthogonal projection onto the whole normal fiber. For a tangent vector \(\xi=H+O_BK\), the exact normal-parallel derivative in the moving block frame is

\[
\begin{gathered}
\widehat Y'=O_B\Gamma^{-1}O_Y^*H-\Pi[K,Y],\qquad
\|\widehat Y'\|\le\frac{2\rho}{\sqrt g}
\bigl(\|H\|+\|O_BK\|\bigr),\\
\|d_B\ell\|+\|d_Y\ell\|\le C\sqrt{N\mathcal R},\qquad
|\nabla^h\ell|^2\le CN\mathcal R\le C_gN^2.
\end{gathered}
\tag{9}
\]

Indeed the ambient normal-parallel derivative is \(-S_Y\xi\). Conjugating back subtracts \([K,Y]\); the diagonal term cancels its diagonal part, and the orbit-orbit term in (7) removes its cross-orbit projection. What remains is (9), since \(\Pi=P_{\rm cross}-O_B\Gamma^{-1}O_B^*\). Gauge invariance of the determinant leaves the free block derivative and its pairing with \(\widehat Y'\). Thus (9) bounds the complete horizontal functional, without summing a separate bound over tangent dimension.

The normal derivatives follow directly from minimality and (7). If \(s_0=\sup\|S_Y\|<1/4\), then

\[
\begin{gathered}
|\Delta_Y\ell|\le\frac{6ND}{g(1-s_0)^2},\qquad
|\nabla_Y\ell|^2\le\frac{36N^2\rho^2}{g^2(1-s_0)^2},\\
V_J=\frac{\Delta_Y\ell}{4N}+\frac{|\nabla_Y\ell|^2}{8N},\qquad
|V_J|\le C_gN,\\
T[\psi]=\frac1{2N}\int|\nabla_Yu|^2
+\frac1{2N}\int\left|A_Y^{-1}
\left(\mathcal Hu-\tfrac12\nabla^h\ell\,u\right)\right|^2
+\int V_J|u|^2,\qquad u=J^{1/2}\psi.
\end{gathered}
\tag{10}
\]

The Laplacian is \(-\sum_\nu\operatorname{Tr}(A_Y^{-1}S_\nu A_Y^{-1}S_\nu)\). The gradient bound follows by replacing \(A_Y^{-1}\) by \(A_Y^{-1}-I\) inside its trace, then using the trace-square bound twice. The physical coefficient \(1/N\) makes both contributions to \(V_J\) of order \(N\). The last line is the exact original kinetic form in fixed Cartesian fermion and carrier coordinates. Every integral retains the original base measure; only the normal Jacobian is flattened.

## Edgewise isometry

The normal fiber splits orthogonally into the three edge fibers of dimensions \(D_{ij}=16n_in_j\ge16\). Away from their origins put \(u_e=Y_e/r_e\) and define

\[
\begin{gathered}
F_a(Y)_e=(r_e+a)u_e,\qquad |F_a(Y)-Y|=\sqrt3a,\qquad
J_F=\det DF_a=\prod_e(1+a/r_e)^{D_e-1},\\
(\mathcal U_a u)(B,F_a(Y))=J_F(Y)^{-1/2}u(B,Y),\qquad
U_a=J(F_a(Y))^{-1/2}\mathcal U_aJ(Y)^{1/2},\\
DF_a|_e=P_{r_e}+(1+a/r_e)P_{t_e},\qquad
D_a:=(DF_a)^{-1},\qquad \|D_a\|\le1.
\end{gathered}
\tag{11}
\]

Extend the image by zero unless all three target radii exceed \(a\). This is an exact isometry with the indicated Jacobian measures. It preserves all fermion and external-carrier coefficients. A permutation of the two rank-one blocks merely permutes the three edge factors and their dimensions, so the map is globally well-defined on the unordered tube. No local block label is appended to the Hilbert space.

For an individual edge of dimension \(D_e\), set \(k_e=(D_e-1)/2\) and \(v=r_e^{k_e}u\), retaining all other variables as coefficients. The radial identity gives

\[
\begin{gathered}
\int|\nabla_eu|^2
=\int\left(|\partial_{r_e}v|^2+
\frac{|\nabla_{\mathbb S^{D_e-1}}v|^2+k_e(k_e-1)|v|^2}{r_e^2}\right),\\
\|\nabla_Y\mathcal U_au\|_2^2\le\|\nabla_Yu\|_2^2.
\end{gathered}
\tag{12}
\]

Translate each radial variable by \(a\). The radial derivative is unchanged, and its angular and nonnegative centrifugal terms decrease. Fubini gives the last line for the product transformation.

The normal connection along block-diagonal base variations preserves each edge fiber and its metric. Thus it commutes with (11), including its half-density. Along a pure cross orbit, the moving-frame normal connection is the skew endomorphism

\[
A_K=\Pi\operatorname{ad}_K\Pi,\qquad
(A_KY)_{ij}=\Pi_{ij}\sum_{l\ne i,j}(K_{il}Y_{lj}-Y_{il}K_{lj}),\qquad
\|A_K\|\le2\|K\|.
\tag{13}
\]

It mixes different edges and cannot be discarded. At a fixed base choose a complete orthonormal cross-orbit tangent basis with generators \(K_l=\Gamma^{-1/2}e_l\), and put \(A_l=A_{K_l}\). With horizontal convention \(\mathcal H_l=\partial_l-(A_lY)\cdot\nabla_Y\), exact conjugation of the half-density gives

\[
\begin{gathered}
v_l(Y)=D_aA_lF_a(Y)-A_lY,\\
\mathcal U_a^{-1}\mathcal H'_l\mathcal U_a-\mathcal H_l
=-\left(v_l\cdot\nabla_Y+\tfrac12\operatorname{div}_Yv_l\right),\\
\sum_l|v_l\cdot\nabla_Yu|^2
\le\frac{C(\rho+a)^2}{g}|\nabla_Yu|^2.
\end{gathered}
\tag{14}
\]

For the last line, the linear map from a unit combination of the orbit basis to its generator has norm at most \(g^{-1/2}\). Both \(D_a\) and \(\Pi\) are contractions. Consequently the map from these coefficients to \(v_l\) has norm at most \(2(|F_a(Y)|+\rho)/\sqrt g\). Duality gives the entire squared derivative row in (14), with no factor counting orbit dimension.

The amplitude term in (14) has the same smallness after a Hardy estimate. Since \(A_l\) is skew, both \(\operatorname{div}_Y(A_lY)\) and \(\operatorname{div}_Z(A_lZ)\) vanish. The change-of-variables divergence identity gives \(\operatorname{div}_Y(J_FD_aA_lF_a)=0\), and hence

\[
\begin{gathered}
\operatorname{div}v_l
=-\langle D_aA_lF_a,\nabla\log J_F\rangle
=\sum_e\frac{(D_e-1)a}{r_e(r_e+a)}
\langle u_e,(A_lF_a)_e\rangle,\\
Z=\sum_e\frac{(D_e-1)a}{r_e(r_e+a)}u_e,\qquad
\tfrac12\operatorname{div}v_l=\tfrac12\langle Z,[K_l,F_a]\rangle,\\
\sum_l|\tfrac12\operatorname{div}v_l|^2
\le\frac{|F_a|^2}{g}|Z|^2
\le\frac{C(\rho+a)^2}{g}
\sum_e\frac{(D_e-1)^2}{r_e^2}.
\end{gathered}
\tag{15}
\]

The middle expression pairs with a normal \(Z\), so its projection may be omitted. Hilbert--Schmidt duality and \(\|[K,F_a]\|\le2\|K\||F_a|\) prove the whole row in the last line. In particular the color dimension does not multiply the Hardy cost.

For the flat normal measure, the edge Hardy inequality is valid with all other variables and the full coefficient space retained. It yields

\[
\begin{gathered}
\int\frac{(D_e-1)^2}{r_e^2}|u|^2
\le\frac{4(D_e-1)^2}{(D_e-2)^2}\int|\nabla_eu|^2
\le\frac{225}{49}\int|\nabla_eu|^2,\\
\frac1{2N}\sum_l
\left\|\left(v_l\cdot\nabla+\tfrac12\operatorname{div}v_l\right)u\right\|_2^2
\le C_g\sigma^2\,T_{\rm vert}[u],\qquad
T_{\rm vert}[u]=\frac1{2N}\|\nabla_Yu\|_2^2,\qquad
\sigma=4a+\sqrt3a,
\end{gathered}
\tag{16}
\]

where the second line uses source support \(\rho<4a\). This controls both the first-order and the amplitude part of the full connection commutator. The inequality is first proved away from the edge origins; its form extension is given below.

Linearity of the complete shape operator, including its cycle block, gives
\(A_{F_a}^{-1}A_Y-I=A_{F_a}^{-1}S_{F_a-Y}\), of norm at most \(C_g a\). Combine this metric comparison, (9)--(10), (12), and (16), using Young's inequality with \(\eta\). Each source nonnegative square in (10) is bounded by \(T+C_gN\). Therefore

\[
\begin{gathered}
T[U_a\psi]\le
\left[1+C_g\left(a+\eta+\frac{\sigma^2}{\eta}\right)\right]T[\psi]
+C_g\left(1+\eta^{-1}+\frac{\sigma^2}{\eta}\right)N\|\psi\|^2,\\
T[U_a\psi]\le(1+C_ga)T[\psi]+C_g(1+a^{-1})N\|\psi\|^2
\qquad(\eta=a).
\end{gathered}
\tag{17}
\]

The two horizontal Jacobian drifts contribute squared row \(O_g(N^2)\), hence physical Young cost \(O_g((1+\eta^{-1})N)\). The commutator contributes \(O_g(\sigma^2/\eta)T_{\rm vert}\). These are separate terms; the latter is small precisely because the source radius is \(O(a)\). A rank-independent fixed-radius estimate is not being substituted here.

At fixed rank each omitted edge origin has normal codimension \(D_e>2\) and zero \(H^1\) capacity. Their finite union may be removed from a compact form core. The fiber radial identity gives zero trace at each translated boundary \(r'_e=a\). Compact-base exhaustion and gauge averaging, followed by (17), extend \(U_a\) to the entire ordinary source Dirichlet kinetic domain. The image has \(|F_a(Y)|<(4+\sqrt3)a<r_0\), its base is unchanged, and zero extension belongs to the original ambient form domain. The source boundary at \(\rho=4a\) and every base boundary are handled by the same Dirichlet approximation. Neither uniform capacity constants nor extra conditions at an edge origin are required.

## Actual gap and original interaction

At the target all three radii exceed \(a\). For a block scalar with \(nx_0+x_1+x_2=0\), put \(u=x_1-x_0\), \(v=x_2-x_0\). Then

\[
\begin{gathered}
\|t\|_{\rm HS}^2=u^2+v^2-\frac{(u+v)^2}{N}\le u^2+v^2,\\
\langle t,Q_{F_a}t\rangle
=\sum_{i<j}(r_{ij}+a)^2(x_i-x_j)^2
>a^2(u^2+v^2)\ge a^2\|t\|_{\rm HS}^2\quad(t\ne0),\\
\mathcal I_{B+F_a(Y)}>\frac{a^2}{2}I>hI,\qquad h=a^2/4.
\end{gathered}
\tag{18}
\]

The last line follows from (4), applied at the target; the retained strong value \(g/4\) exceeds \(a^2/2\) for large rank. Thus the subsequent word frame uses the actual inertia of the transported tuple. No choice of a weak eigenvector is used.

Write \(\Delta=F_a(Y)-Y\), \(b=|\Delta|=\sqrt3a\), and \(R_X^2=\sum_I\|X_I\|_{\rm HS}^2\). The original quartic, mass, and full-Fock linear Yukawa estimates from [radial transfer](radial-charge-transfer29.md#expanded-inertia-and-interaction) give

\[
\begin{aligned}
|V(X+\Delta)-V(X)|&\le3bV(X)+10bNR_X^2+3Nb^3,\\
M_m(X+\Delta)-M_m(X)&\le\tfrac12m^2bNR_X^2+m^2Nb,\\
\|F(X+\Delta)-F(X)\|&\le\sqrt{32N(N^2-1)}\,b,\\
R_{X+\Delta}^2-R_X^2&=2a\sum_e r_e+3a^2\le C a^2\le C_g.
\end{aligned}
\tag{19}
\]

These use only \(b\le1\), \(B\perp Y,\Delta\), and \(\rho<4a\). In particular the mass cross term is bounded by \(bR_X\). The quartic proof bounds the change of the ordered commutator array by \(4bR_X+2b^2\); it does not require a common radial direction. All multiplication expectations are transported exactly by the half-density.

The original ambient coercivity is \(H+B_N\ge T+V+M_m/2\), with \(B_N=32d/m^2\). Combining it with (17)--(19) yields, before carrier absorption,

\[
H[U_a\psi]\le(1+C_{m,g}a)H_{E,m}^{\Omega_{\rm in}}[\psi]
+C_{m,g}\bigl[aN^2+(1+a^{-1})N+aN^{3/2}\bigr]\|\psi\|^2.
\tag{20}
\]

The largest scalar term here is \(O_{m,g}(N^{7/4})\). This all-input form inequality retains the original mass, signed Yukawa operator, and full fermion fiber. No source Gibbs estimate enters it.

## Frame and heat comparison

The [full-carrier word frame, (16)--(23)](radial-charge-transfer29.md#full-carrier-frame) supplies, on an actual gap region \(\mathcal I_X>hI\) and cap \(R\), an exact covariant isometry with

\[
\begin{gathered}
W_E^*W_E=I_E,\qquad W_E(UXU^*)\rho_E(U)=W_E(X),\\
Q_{W_E}:=\sum_\alpha(\partial_\alpha W_E)^*(\partial_\alpha W_E)
\le C_{B_*}\frac{N^2L_N}{h}I_E,\\
\log d_{\rm label}\le271s\log P_R,\qquad
P_R=100(3+N+R+R^{-1}+h+h^{-1}).
\end{gathered}
\tag{21}
\]

The row constant is independent of the cap and gap. Its tensor argument uses orthogonal normal insertions and the total carrier Casimir \(C_E\le2s(N+s-1)\). The residual is suppressed by the fixed sampling power \((100N)^{-8}\). Arbitrary full-Fock coefficients are retained in this operator row.

Use the invariant shell partition in \(\log_2(1+R_X^2/N)\), indexed by \(j\ge0\), with caps \(R_j=4\sqrt{N2^{j+2}}\). At \(h=N^{-1/2}/4\), \(\log P_{R_j}\le C(L_N+j)\). The resulting global frame \(\mathcal W_E\), label dimensions \(d_j\), and label energies obey

\[
\begin{gathered}
\mathcal W_E^*\mathcal W_E=I_E,\qquad
Q_{\mathcal W_E}\le C_{B_*}\frac{N^2L_N}{h}I_E,\qquad
\log d_j\le C_{B_*}N(L_N+j),\\
e_j=\frac2{\beta_-}\bigl[\log d_j+2\log(j+2)+\log2\bigr],\qquad
\sum_jd_je^{-\nu e_j}\le1\quad(\nu\ge\beta_-/2),\\
\sum_j\chi_j(R_X)^2e_j\le C_{I,B_*}(NL_N+R_X^2).
\end{gathered}
\tag{22}
\]

The shell derivative row adds \(C/N\), with mixed derivative canceled by the skew-Hermitian frame connection. The ancillary expectation in the last line, including after (19), is paid by \(C_{m,g,I,B_*}(H+B_N)/N+C_{g,I,B_*}NL_N\). Thus no unbounded label entropy or matrix cap is discarded.

Let \(\mathscr V=\mathcal W_EU_a\) on \(\Omega_{\rm in}\), with target the full-singlet ancillary sum and Hamiltonian \(\mathbb H_{\rm out}=\bigoplus_j[(H_{N,m}+e_j)\otimes I_{\mathbb C^{d_j}}]\). The frame product rule with \(\epsilon\) from (3), together with (20)--(22), gives

\[
\begin{gathered}
\mathbb H_{\rm out}[\mathscr V\psi]
\le(1+\alpha_N)H_{E,m}^{\Omega_{\rm in}}[\psi]+A_N\|\psi\|^2,\\
0\le\alpha_N\le C_{m,g,I,B_*}N^{-1/4}\sqrt{L_N},\qquad
0\le A_N\le C_{m,g,I,B_*}N^{7/4}\sqrt{L_N}.
\end{gathered}
\tag{23}
\]

Indeed the physical frame row is \(O_{B_*}(N^{3/2}L_N)\), and its Young allowance is \(O_{B_*}(N^{7/4}\sqrt{L_N})\). Its relative coefficient costs \(\epsilon N^2\) through coercivity. The radial and original-interaction allowance (20) and the label cost (22) are smaller. Locally finite shells, their uniform derivative row, the capacity argument after (17), and mass control extend (23) to the full source Hamiltonian form domain. Both maps are exact isometries, and their composition preserves the nonzero spectrum and entropy of every source density operator whenever the latter is defined. All target functions extend into the original ambient full-singlet form domain.

Apply variational min--max to (23), taking \(u=\beta/(1+\alpha_N)\ge\beta_-/2\). The auxiliary heat sum in (22) and the [original fixed-mass full-singlet energy bound](unitary-word-adjoint-heat23.md#normalized-heat-comparison), used on the enlarged compact interval \([\beta_-/2,\beta_+]\), imply

\[
\begin{gathered}
Z_E^{\Omega_{\rm in}}(\beta)
\le e^{uA_N}\operatorname{Tr}e^{-u\mathbb H_{\rm out}}
\le e^{uA_N}Z_s(u),\\
\log Z_s(u)-\log Z_s(\beta)\le(\beta-u)\mathcal E_{m,I}N^2,\qquad
\log\frac{Z_E^{\Omega_{\rm in}}(\beta)}{Z_s(\beta)}
\le C_{m,g,I,B_*}N^{7/4}\sqrt{L_N}.
\end{gathered}
\tag{24}
\]

The temperature change is retained until this step. It is the original full-singlet trace at the original mass.

For the outer branch, Dirichlet min--max through its zero extension into \(\mathcal D_N\), followed by the shrinking-gap theorem, gives the first line below. A second isometric min--max comparison uses the cutoff map from (6):

\[
\begin{gathered}
Z_E^{\Omega_{\rm out}}(\beta)\le Z_E^{\mathcal D_N}(\beta)
\le Z_s(\beta)\exp\{C_{m,I,B_*}N^{47/24}\sqrt{L_N}\},\\
Z_E^-(\beta)\le e^{\beta w_N}
\left[Z_E^{\Omega_{\rm in}}(\beta)+Z_E^{\Omega_{\rm out}}(\beta)\right],\\
\log\frac{Z_E^-(\beta)}{Z_s(\beta)}
\le C_{m,g,I,B_*}N^{47/24}\sqrt{L_N}.
\end{gathered}
\tag{25}
\]

This proves (2). The two variational comparisons do not invoke operator monotonicity of the exponential. They retain the actual Dirichlet source, the full coefficient fiber, and the ancillary heat cost.

## Scope

The result is a growing-charge comparison on the entire fixed canonical unordered \((N-2,1,1)\) tube in (1), including all edge origins in its ordinary Dirichlet form domain. Its inner construction controls the complete three-block moving connection, including the half-density amplitude derivative and the three-cycle Jacobian. The outer part uses the previously proved concrete shrinking second-gap comparison. The final Hamiltonian, mass, fermion space, and temperature are the original ones.

No coverage of the whole \(\lambda_3>g\) region is asserted. Other block ranks, other numbers of weak directions, localization of the actual Gibbs or deleted-corner state into this tube, and the remaining leading rank defect are not controlled by this source. It proves none of the prescribed planar, mass-removal, or low-temperature limits.
