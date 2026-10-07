# Growing charge on a four-block tube

The canonical unordered abelian four-block tube with ranks \((N-k,p,q,r)\), \(k=p+q+r\le N^{5/12}\), admits a full growing-charge heat comparison with cost \(O(N^{2-1/108}\sqrt{\log N})=o(N^2)\). The inner part uses a radial translation in each of its six physical normal edge fibers. The outer part uses the [shrinking third-gap comparison](shrinking-third-gap-charge-heat35.md). The Hamiltonian, complete fermion fiber, mass, and final temperature remain the original ones.

The complete [entry](../ENTRY.md) and [problem](../input/problem.md) were reread. Root requested the four-block mechanism with explicit dependence on the strong gap, smaller total rank, and shift size. Lacia and the same existing focused reviewer checked the full cycle Jacobian, six-edge connection, weighted weak inertia, ordinary form domains, and canonical unordered union. Root selected the concrete parameters after coordinating the separate outer-gap proof and requested the general inner-union lemma. The author, root, and the same reviewer then read every paragraph and checked all 25 displayed formulas; no correction was needed in that audit. The author and reviewer also read the complete shrinking third-gap source used on the outer branch. The sole full-source review is [four-block-charge-heat-review35.md](four-block-charge-heat-review35.md). This records shared development followed by full verification, without claiming blind independent discovery.

## Statement

Fix \(m,g,B_*>0\), \(I=[\beta_-,\beta_+]\Subset(0,\infty)\), and \(N\ge8\). Put \(d=N^2-1\), retain the entire prescribed fermion fiber \(\mathscr F_N\), and order the eigenvalues of \(\mathcal I_X=\sum_I\operatorname{ad}_{X_I}^2\) on traceless Hermitian color matrices increasingly. Let \(\mathcal B_N\) be the union of the regular unordered components satisfying

\[
\begin{gathered}
\operatorname{Comm}(B)=\bigoplus_{i=0}^3\mathbb CP_i,\qquad
(n_0,n_1,n_2,n_3)=(N-k,p,q,r),\\
p,q,r\ge1,\qquad k=p+q+r\le N^{5/12},\qquad
\lambda_4(\mathcal I_B)>g,\qquad r_0=\sqrt g/1024,\\
Y\in N_B\mathcal B_N
=\{Y\text{ cross-block}:\sum_I[B_I,Y_I]=0\},\qquad \rho=|Y|,\\
\Omega_-^{(N)}=\{B+Y:B\in\mathcal B_N,\ \rho<r_0\},\qquad
\Omega_+^{(N)}=\{B+Y:B\in\mathcal B_N,\ \rho<2r_0\}.
\end{gathered}
\tag{1}
\]

The largest projector is intrinsic since \(k<N/2\). The three smaller projectors are unordered, including every exchange of equal ranks. The [general-block tube theorem, (31)](three-block-inertia-rounding26.md#general-block-count) makes the normal map a smooth globally injective local diffeomorphism on the whole larger union, with a gauge-equivariant inverse and unique nearest base in the set \(\mathcal R_4\) of tuples admitting four nonzero orthogonal commuting projectors. The base commutant is exactly \(\mathbb C^4\): those four projectors span a four-dimensional commutative algebra, while the positive fourth eigenvalue bounds the full commutant dimension by four. In particular an \(M_2\) commutant is excluded; it does not admit four such projectors. No base matrix cap is imposed, and all block-diagonal tangent variations are present.

Let \(E\subset\operatorname{ad}^{\otimes s}\) be irreducible, \(1\le s\le B_*N\), and use the ordinary Dirichlet restriction \(H_{E,m}^-\) of the original componentwise Hamiltonian. Then

\[
\begin{gathered}
Z_E^-(\beta)=
\operatorname{Tr}_{[L^2(\Omega_-^{(N)})\otimes\mathscr F_N\otimes E]^{SU(N)}}
e^{-\beta H_{E,m}^-},\\
\boxed{\displaystyle
\sup_{\beta\in I}\log\frac{Z_E^-(\beta)}{Z_s(\beta)}
\le C_{m,g,I,B_*}N^{2-1/108}\sqrt{\log(100N)}
\qquad(N\ge N_{m,g,I,B_*}).}
\end{gathered}
\tag{2}
\]

This is the multiplicity trace, without an additional carrier factor or division by \(\dim E\). The denominator is the unrestricted original full-singlet trace at the same rank, mass, and final temperature. The trivial carrier follows by Dirichlet min--max, and an empty source is harmless. The statement is about the canonical union in (1).

The concrete parameters on each rank component are

\[
\begin{gathered}
a_k=\sqrt k\,N^{-1/3},\qquad a_*:=N^{-1/8},\qquad
a_k\le a_*,\qquad R_k=\sqrt6\,a_k,\qquad
\eta_k=a_k/\sqrt g,\\
L_N=\log(100N),\qquad
\gamma=\frac{a_k^2}{4k}=\frac14N^{-2/3},\qquad
\epsilon=N^{-1/6}\sqrt{L_N}.
\end{gathered}
\tag{3}
\]

At sufficiently large rank, \(3\sqrt6\,a_*<r_0\), \(\sqrt6a_*\le1\), and \(\eta_k,\epsilon\le1\). The frame threshold and its Young parameter are common to every rank component.

## Weak graph and cutoff

Let \(\mathcal C_0\) be the three-dimensional real space of traceless block scalars, \(L_Zt=(i[t,Z_I])_I\), and \(Q=(L_Y|_{\mathcal C_0})^*L_Y|_{\mathcal C_0}\). True normality gives \(\mathcal I_{B+Y}t=\mathcal I_Yt\) for every \(t\in\mathcal C_0\). The mixed column \(M\) and strong diagonal therefore satisfy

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
\lambda_3(\mathcal I_{B+Y})\ge\frac{\rho^2}{6k}.
\end{gathered}
\tag{4}
\]

Here \(Y_{ij}\) is the Hermitian edge tuple and \(r_{ij}=|Y_{ij}|\), with six orthogonal edges. Young's inequality spends half of \(Q\) and at most \(8\rho^2\) of the strong diagonal, leaving \(g/4\). All three eigenvalues of \(Q/2\) lie below that retained strong value. Thus the third eigenvalue of the lower block operator is \(\lambda_{\max}(Q)/2\ge\operatorname{Tr}Q/6\). Every edge has an endpoint of rank at most \(k\), proving the trace bound. The factor six reflects the three weak dimensions.

The same Schur estimate gives the actual post-transfer gap. Shift every edge radius by \(a>0\), while keeping the image in the small cone. For a block scalar with \(\sum_i n_ix_i=0\), put \(u_i=x_i-x_0\), \(i=1,2,3\). Then

\[
\begin{gathered}
\|t\|_{\rm HS}^2
=\sum_{i=1}^3 n_i u_i^2
-\frac{(\sum_{i=1}^3n_i u_i)^2}{N}
\le k\sum_{i=1}^3u_i^2,\\
\langle t,Q_Ft\rangle
=\sum_{i<j}(r_{ij}+a)^2(x_i-x_j)^2
>a^2\sum_{i=1}^3u_i^2
\ge\frac{a^2}{k}\|t\|_{\rm HS}^2\quad(t\ne0),\\
\lambda_1(\mathcal I_{B+F_a(Y)})>\frac{a^2}{2k}
\quad\text{if }\frac{a^2}{2k}<\frac g4.
\end{gathered}
\tag{5}
\]

The three edges joining the largest block to the smaller blocks already prove the strict middle line. The condition on the strong value follows automatically from the cone and shift restrictions used below. With \(a=a_k\), the image has actual inertia greater than \(\tfrac12N^{-2/3}I\), with strict margin over \(\gamma\).

Choose a smooth angle \(\vartheta\), zero below one and \(\pi/2\) above two, with \(|\vartheta'|\le2\). On each canonical rank component set \(\chi_{\rm out}=\sin\vartheta(\rho/R_k)\), \(\chi_{\rm in}=\cos\vartheta(\rho/R_k)\). Then

\[
\begin{gathered}
\chi_{\rm in}^2+\chi_{\rm out}^2=1,\qquad
\chi_{\rm in}\ne0\Longrightarrow\rho<2R_k=2\sqrt6\,a_k,\\
\chi_{\rm out}\ne0\Longrightarrow\rho>R_k
\Longrightarrow\lambda_3(\mathcal I_X)>N^{-2/3},\\
w_N:=\sup_{X\in\Omega_-^{(N)}}\frac1{2N}
\sum_{j\in\{{\rm in},{\rm out}\}}|\nabla\chi_j|^2
\le\sup_k\frac2{NR_k^2}
=\sup_k\frac1{3kN^{1/3}}\le C N^{-1/3}.
\end{gathered}
\tag{6}
\]

The canonical distance has \(|\nabla_X\rho|=1\) off the base, and the cutoffs are constant near it. At fixed rank there are finitely many unordered rank types, each relatively open and closed in the regular gapped base. Minimal-projector ranks, \(k\), and \(a_k\) are locally constant. Consequently no derivative of a rank parameter occurs.

Define \(\Omega_{\rm in}\) and \(\Omega_{\rm out}\) by the respective componentwise conditions in (6) inside \(\Omega_-^{(N)}\). Their ordinary Dirichlet forms are the direct sums over the disjoint open rank-type subsets. A compact source core splits among these subsets without an interior interface. Positive cutoff truncation and source approximation put each product in its branch domain. The whole outer branch extends by zero into the ordinary Dirichlet domain on \(\mathcal D_{3,N}=\{\lambda_3>N^{-2/3}\}\).

## Full cycle geometry

The following estimates keep their dependence on \(g,k\) explicit. Put \(S=(N-k)k+pq+pr+qr\le Nk\). Use anti-Hermitian cross generators with \(O_ZK=([K,Z_I])_I\), and set \(\Gamma=O_B^*O_B|_{\mathfrak m}\), \(D_Y=P_{\rm diag}O_Y\), and \(C_Y=O_B^*O_Y\). The exact shape and dimensions are

\[
\begin{gathered}
\Gamma\ge gI,\qquad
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
s_0:=\sup_{\rho<2r_0}\|S_Y\|
\le\frac{84(2r_0)}{\sqrt g}<\frac14.
\end{gathered}
\tag{7}
\]

Normality makes \(C_Y\) self-adjoint: its antisymmetric pairing is the pairing of \(Y\) with the tangent generated by \([K,L]\). The two mixed shape blocks cost two copies of \(\|O_Z\Gamma^{-1/2}\|_{\rm HS}^2\), and the orbit-orbit block costs one more by contraction with \(O_B\Gamma^{-1/2}\). Color completeness bounds each copy by \(2N|Z|^2/g\). For minimality, diagonalize \(\Gamma\) in each edge. Each resulting diagonal orbit acceleration is block diagonal, hence has zero normal component. All additional cycles are retained in \(C_Y\); no cycle is dropped as a higher-order term.

The exact volume is \(J\,d\operatorname{vol}_{\mathcal B_N}\,dY\), with \(J=\det A_Y>0\) and \(\ell=\log J\). Its Schur determinant and free derivatives are

\[
\begin{gathered}
P_Y=\Gamma+C_Y-D_Y^*D_Y\ge\tfrac12\Gamma,\qquad
J=\frac{\det_{\mathbb R}P_Y}{\det_{\mathbb R}\Gamma},\\
d_B\ell[H]
=2\operatorname{Tr}\bigl(P_Y^{-1}O_H^*(O_B+\tfrac12O_Y)\bigr)
-2\operatorname{Tr}(\Gamma^{-1}O_H^*O_B),\\
d_Y\ell[Z]
=2\operatorname{Tr}\bigl(P_Y^{-1}O_Z^*(\tfrac12O_B-P_{\rm diag}O_Y)\bigr),
\qquad
\|d_B\ell\|+\|d_Y\ell\|\le C\sqrt{N\mathcal R}.
\end{gathered}
\tag{8}
\]

For the free derivatives extend \(C_Y\) by its symmetric part away from the normal constraint, holding the block splitting fixed. The [cap-free trace-gradient contraction](radial-charge-transfer29.md#normal-jacobian) applies with normalized operator factors bounded by \(1+\rho/\sqrt g\), \(1/2+2\rho/\sqrt g\), and one. Thus its constant is independent of \(g,k,N\) on the stated dimensionless cone.

With \(\Pi=P_{\rm cross}-O_B\Gamma^{-1}O_B^*\), normal-parallel transport along \(\xi=H+O_BK\) has the exact moving-frame derivative \(\widehat Y'=O_B\Gamma^{-1}O_Y^*H-\Pi[K,Y]\). The cycle block supplies the cross-orbit cancellation in this formula. It implies

\[
\begin{gathered}
\|\widehat Y'\|\le\frac{2\rho}{\sqrt g}
\bigl(\|H\|+\|O_BK\|\bigr),\qquad
|\nabla^h\ell|^2\le CN\mathcal R\le C\frac{N^2k}{g},\\
|\Delta_Y\ell|\le\frac{6ND}{g(1-s_0)^2},\qquad
|\nabla_Y\ell|^2\le\frac{36N^2\rho^2}{g^2(1-s_0)^2},\\
V_J=\frac{\Delta_Y\ell}{4N}+\frac{|\nabla_Y\ell|^2}{8N},
\qquad
|V_J|\le C\left(\frac Dg+\frac{N\rho^2}{g^2}\right)
\le C\frac{Nk}{g}.
\end{gathered}
\tag{9}
\]

The last step uses \(D\le16Nk\), \(\rho^2\le4r_0^2\), and \(k\ge3\). Minimality and the trace-square estimate give the normal derivatives. The horizontal estimate is one complete functional, so there is no extra tangent-dimension factor.

Flatten only the normal Jacobian, \(u=J^{1/2}\psi\). The full original kinetic form is

\[
T[\psi]=\frac1{2N}\int|\nabla_Yu|^2
+\frac1{2N}\int\left|A_Y^{-1}
\left(\mathcal Hu-\tfrac12\nabla^h\ell\,u\right)\right|^2
+\int V_J|u|^2.
\tag{10}
\]

Every integral retains the original induced base measure and the fixed Cartesian full-Fock and external-carrier frame. Each nonnegative term is bounded by \(T+C Nk\,\|\psi\|^2/g\). No base-volume density is flattened.

## Parametric six-edge transfer

Consider first one rank component, an arbitrary inner radius \(R\), and a shift \(a>0\), with \(R+\sqrt6a<2r_0\). On the six edge fibers of dimensions \(D_e=16n_in_j\ge16\), put \(u_e=Y_e/r_e\) away from their origins and define

\[
\begin{gathered}
F_a(Y)_e=(r_e+a)u_e,\qquad |F_a(Y)-Y|=\sqrt6a,\qquad
J_F=\prod_e(1+a/r_e)^{D_e-1},\\
(\mathcal U_au)(B,F_a(Y))=J_F(Y)^{-1/2}u(B,Y),\qquad
U_a=J(F_a(Y))^{-1/2}\mathcal U_aJ(Y)^{1/2},\\
D_F:=(DF_a)^{-1},\qquad \|D_F\|\le1,\qquad
\|\nabla_Y\mathcal U_au\|_2^2\le\|\nabla_Yu\|_2^2.
\end{gathered}
\tag{11}
\]

The image is extended by zero unless all six target radii exceed \(a\). This is an exact half-density isometry. For each edge, the radial identity preserves the radial derivative and decreases both the angular term and the nonnegative centrifugal term \((D_e-1)(D_e-3)/(4r_e^2)\). Fubini proves the final inequality with all other variables and full coefficient directions retained.

Block-diagonal base transport preserves each edge metric and commutes with (11). The cross-orbit connection is the skew normal endomorphism \(A_K=\Pi\operatorname{ad}_K\Pi\). Let \(K_l=\Gamma^{-1/2}e_l\) be the generators of a complete orthonormal orbit tangent basis, put \(A_l=A_{K_l}\), and set \(\sigma=R+\sqrt6a\). Exact half-density conjugation on \(\rho<R\) gives

\[
\begin{gathered}
v_l=D_FA_lF_a-A_lY,\qquad
\mathcal U_a^{-1}\mathcal H'_l\mathcal U_a-\mathcal H_l
=-\left(v_l\cdot\nabla+\tfrac12\operatorname{div}v_l\right),\\
\sum_l|v_l\cdot\nabla u|^2\le\frac{16\sigma^2}{g}|\nabla_Yu|^2,\\
Z=\sum_e\frac{(D_e-1)a}{r_e(r_e+a)}u_e,\qquad
\tfrac12\operatorname{div}v_l=\tfrac12\langle Z,[K_l,F_a]\rangle,\\
\sum_l|\tfrac12\operatorname{div}v_l|^2
\le\frac{\sigma^2}{g}\sum_e\frac{(D_e-1)^2}{r_e^2}.
\end{gathered}
\tag{12}
\]

The horizontal convention is \(\mathcal H_l=\partial_l-(A_lY)\cdot\nabla_Y\). The map from an orbit coefficient vector to its generator has norm at most \(g^{-1/2}\). Thus the map to \(v_l\) has norm at most \(2(|F_a|+\rho)/\sqrt g\le4\sigma/\sqrt g\), proving the entire first-order row by duality. For the amplitude term, the divergence change-of-variables identity is
\(\operatorname{div}(J_FD_FA_lF_a)=0\). It gives
\(\operatorname{div}v_l=-\langle D_FA_lF_a,\nabla\log J_F\rangle\), whose radial components yield the stated \(Z\). Pairing with the normal \(Z\) removes the projection. Hilbert--Schmidt duality and \(\|[K,F_a]\|\le2\|K\||F_a|\) prove the full amplitude row. No sum of separate generator norm estimates is used.

The six edge Hardy inequalities and the complete commutator bound are

\[
\begin{gathered}
\int\frac{(D_e-1)^2}{r_e^2}|u|^2
\le\frac{4(D_e-1)^2}{(D_e-2)^2}\int|\nabla_eu|^2
\le\frac{225}{49}\int|\nabla_eu|^2,\\
\frac1{2N}\sum_l
\left\|\left(v_l\cdot\nabla+\tfrac12\operatorname{div}v_l\right)u\right\|_2^2
\le\frac{42\sigma^2}{g}T_{\rm vert}[u],\qquad
T_{\rm vert}[u]=\frac1{2N}\|\nabla_Yu\|_2^2.
\end{gathered}
\tag{13}
\]

The constant follows from \(2(16+225/49)<42\). Summing the edge gradients gives the full vertical form; it adds no rank or orbit count. The only edge-count dependence needed in the radius estimate is the displacement \(\sqrt6a\).

Linearity of the complete shape gives \(\|A_{F_a}^{-1}A_Y-I\|\le C a/\sqrt g\). Combining (9)--(13), with \(0<\eta\le1\), yields the parametric kinetic inequality

\[
\begin{gathered}
T[U_a\psi]\le
\left[1+C\left(\frac a{\sqrt g}+\eta+\frac{\sigma^2}{g\eta}\right)\right]T[\psi]
+C\left(1+\eta^{-1}+\frac{\sigma^2}{g\eta}\right)
\frac{Nk}{g}\|\psi\|^2,\\
R\le C_0a,\quad \eta=a/\sqrt g\le1
\quad\Longrightarrow\quad
T[U_a\psi]\le\left(1+C_{C_0}\frac a{\sqrt g}\right)T[\psi]
+C_{C_0}\left(1+\frac{\sqrt g}{a}\right)\frac{Nk}{g}\|\psi\|^2.
\end{gathered}
\tag{14}
\]

All constants in (7)--(14) are independent of \(g,k,N,R,a\) in the stated ranges; the subscript \(C_0\) permits only dependence on that fixed radius ratio. The two horizontal Jacobian drifts contribute physical Young cost \(C(1+\eta^{-1})Nk/g\). The complete connection term contributes \(C\sigma^2T_{\rm vert}/(g\eta)\). The lower bound on \(V_J\) pays the conversion of the source vertical and horizontal squares, producing the remaining scalar term. Thus every inverse-gap occurrence is displayed.

The restriction \(R=O(a)\) matters for a relative error tending to zero. Formula (14) does not substitute a small error on an arbitrary fixed-radius source. The latter is treated by the inner/outer partition.

At fixed rank each omitted edge origin has codimension \(D_e>2\) and zero \(H^1\) capacity. The finite union of six origins may be removed from a compact core. The radial identity gives zero trace at every translated boundary \(r'_e=a\); the uniform form estimate extends the map to the complete ordinary source Dirichlet kinetic domain. Compact-base exhaustion, gauge averaging, and zero extension handle the base boundary and source radius boundary. No uniform capacity constant as \(N\) grows is needed.

For the concrete \(a_k,R=2R_k\), the image radius is less than \(3\sqrt6a_k<r_0\). A permutation of the three smaller blocks permutes the six factors and their dimensions in (11), preserving the map. Its base is unchanged, and uniqueness of the canonical nearest base makes the images from distinct rank types disjoint. The component maps therefore combine into one isometry \(U\) on \(\Omega_{\rm in}\), without a rank label or derivative of \(a_k\).

## Original Hamiltonian cost

For \(b=\sqrt6a\le1\), \(\Delta=F_a(Y)-Y\), and \(R_X^2=\sum_I\|X_I\|_{\rm HS}^2\), the original multiplication estimates give

\[
\begin{aligned}
|V(X+\Delta)-V(X)|&\le3bV(X)+10bNR_X^2+3Nb^3,\\
M_m(X+\Delta)-M_m(X)&\le\tfrac12m^2bNR_X^2+m^2Nb,\\
\|F(X+\Delta)-F(X)\|&\le\sqrt{32N(N^2-1)}\,b,\\
R_{X+\Delta}^2-R_X^2&=2a\sum_e r_e+6a^2
\le2\sqrt6aR+6a^2.
\end{aligned}
\tag{15}
\]

These are the [original quartic, mass, and full-Fock Yukawa bounds](radial-charge-transfer29.md#expanded-inertia-and-interaction) with the actual displacement norm. The quartic estimate requires no common radial direction, and \(B\perp Y,\Delta\). The half-density transports all multiplication expectations exactly.

Put \(B_N=32d/m^2\) and
\(\theta=a/\sqrt g+\eta+\sigma^2/(g\eta)\). Original coercivity \(H+B_N\ge T+V+M_m/2\ge0\) gives the parametric full-Hamiltonian estimate

\[
\begin{aligned}
H[U_a\psi]\le{}&H_{E,m}[\psi]
+C_m(\theta+a)(H_{E,m}+B_N)[\psi]\\
&+C_m\left[
\left(1+\eta^{-1}+\frac{\sigma^2}{g\eta}\right)\frac{Nk}{g}
+aN^{3/2}\right]\|\psi\|^2.
\end{aligned}
\tag{16}
\]

The mass remainder and \(Nb^3\) are absorbed in the displayed scalar allowance. The left side still retains the external carrier: this is transport before absorption. The constant in (16) contains no undisplayed gap dependence.

With the concrete parameters, \(C_0=2\sqrt6\) and \(\eta=a_k/\sqrt g\), the relevant powers and the uniform inner comparison are

\[
\begin{gathered}
a_kN^2=N^{5/3}\sqrt k\le N^{15/8},\qquad
\frac{Nk}{g}\le\frac{N^{17/12}}{g},\qquad
\frac{Nk}{a_k\sqrt g}
=\frac{N^{4/3}\sqrt k}{\sqrt g}\le\frac{N^{37/24}}{\sqrt g},\\
a_kN^{3/2}=N^{7/6}\sqrt k\le N^{11/8},\qquad
R_{X+\Delta}^2-R_X^2\le30a_k^2\le30N^{-1/4},\\
H[U\psi]\le(1+C_{m,g}N^{-1/8})H_{E,m}^{\Omega_{\rm in}}[\psi]
+C_{m,g}N^{15/8}\|\psi\|^2.
\end{gathered}
\tag{17}
\]

To make the component coefficient uniform, increase it only on the positive form \(H+B_N\) in (16). The resulting \(O(N^{-1/8}B_N)\) shift is included in (17). No positivity of the signed externally charged Hamiltonian is assumed. The source forms and the target forms sum on their disjoint rank components.

## Common frame and heat

The [full-carrier word frame](radial-charge-transfer29.md#full-carrier-frame) on an actual gap \(\mathcal I_X>\gamma I\), initially with cap \(R\), obeys

\[
\begin{gathered}
W_E^*W_E=I_E,\qquad W_E(UXU^*)\rho_E(U)=W_E(X),\\
Q_{W_E}:=\sum_\alpha(\partial_\alpha W_E)^*(\partial_\alpha W_E)
\le C_{B_*}\frac{N^2L_N}{\gamma}I_E,\\
\log d_{\rm label}\le271s\log P_R,\qquad
P_R=100(3+N+R+R^{-1}+\gamma+\gamma^{-1}).
\end{gathered}
\tag{18}
\]

The row constant is independent of the cap and gap. The tensor argument retains orthogonal normal insertions, the total carrier Casimir \(C_E\le2s(N+s-1)\), and the sampling residual power \((100N)^{-8}\). All full-Fock coefficients remain in this operator row. Equation (5) puts the concrete transported union in the common actual gap \(\gamma=N^{-2/3}/4\). A general common gap is retained next.

For \(0<\gamma\le1\), put \(\mathcal L_\gamma=L_N+\log(1+\gamma^{-1})\). Use the invariant shell partition indexed by \(j\ge0\) in \(\log_2(1+R_X^2/N)\), with caps \(R_j=4\sqrt{N2^{j+2}}\). The resulting global coordinate-defined frame and label energies satisfy

\[
\begin{gathered}
\mathcal W_E^*\mathcal W_E=I_E,\qquad
Q_{\mathcal W_E}\le C_{B_*}\frac{N^2L_N}{\gamma}I_E,\qquad
\log d_j\le C_{B_*}N(\mathcal L_\gamma+j),\\
e_j=\frac2{\beta_-}\bigl[\log d_j+2\log(j+2)+\log2\bigr],\qquad
\sum_{j\ge0}d_je^{-\nu e_j}\le1\quad(\nu\ge\beta_-/2),\\
\sum_{j\ge0}\chi_j(R_X)^2e_j\le C_{I,B_*}(N\mathcal L_\gamma+R_X^2).
\end{gathered}
\tag{19}
\]

The shell derivative adds \(C/N\), and its mixed term vanishes by the skew-Hermitian frame connection. Mass coercivity pays the last line by \(C(H+B_N)/N+CN\mathcal L_\gamma\). After transfer the last line of (15) adds only \(C_{C_0}a^2\) when \(R\le C_0a\). These shell labels account for their complete energy and heat cost; no rank-type label is added.

Here is the general inner-union lemma. In (1), replace the rank cap by \(3\le k\le K_N<N/2\), permit any \(g>0\), including \(N\)-dependent choices, and retain \(r_0=\sqrt g/1024\). Denote this base by \(\mathcal B_N(g,K_N)\). Fix \(C_0>0\) and choose parameters satisfying

\[
\begin{gathered}
\gamma>0,\qquad a_k=2\sqrt{k\gamma},\qquad
a_*^{\rm gen}=2\sqrt{K_N\gamma},\qquad 0<\epsilon\le1,\\
\sqrt6\,a_*^{\rm gen}\le1,\qquad
(C_0+\sqrt6)a_*^{\rm gen}<2r_0,\qquad
0<R_k\le C_0a_k,\\
\Omega_{\rm gen}=
\{B+Y:B\in\mathcal B_N(g,K_N),\ |Y|<R_k\},\\
\delta_*=
a_*^{\rm gen}+\frac{a_*^{\rm gen}}{\sqrt g},\qquad
\eta_k=\frac{a_k}{\sqrt g}\le1,\qquad
\mathcal L_\gamma=L_N+\log(1+\gamma^{-1}).
\end{gathered}
\tag{20}
\]

The radius \(R_k\) is constant on each rank type; choosing a different permitted constant for each type has the same proof. The conditions force \(\gamma<1\), place source and image in the global cone, and ensure \(a_k^2/(2k)<g/4\). Thus every image has the same actual gap greater than \(2\gamma\). The canonical unordered union and base-preserving maps combine into one \(U\), exactly as above.

Let \(\mathscr V=\mathcal W_EU\), with target the original full-singlet ancillary sum and Hamiltonian
\(\mathbb H_{\rm out}=\bigoplus_j[(H_{N,m}+e_j)\otimes I_{\mathbb C^{d_j}}]\).
The complete parametric comparison is

\[
\begin{gathered}
\mathbb H_{\rm out}[\mathscr V\psi]
\le(1+\alpha_N)H_{E,m}^{\Omega_{\rm gen}}[\psi]+A_N\|\psi\|^2,\qquad
0\le\alpha_N\le C_{m,I,B_*,C_0}(\delta_*+\epsilon+N^{-1}),\\
0\le A_N\le C_{m,I,B_*,C_0}\mathfrak B_N,\\
\mathfrak B_N:=
(\delta_*+\epsilon)N^2
+\frac{NK_N}{g}
+\frac{N\sqrt{K_N}}{2\sqrt{\gamma g}}
+(1+\epsilon^{-1})\frac{NL_N}{\gamma}
+N\mathcal L_\gamma
+a_*^{\rm gen}N^{3/2}.
\end{gathered}
\tag{21}
\]

The constants in (21) are independent of \(g,K_N,\gamma,N\). Indeed, (14), (16) with \(\eta_k=a_k/\sqrt g\) have relative cost \(C_{m,C_0}(a_k+a_k/\sqrt g)\) and geometric scalar cost
\((1+\sqrt g/a_k)Nk/g\). The latter increases with \(k\) and is bounded by
\(NK_N/g+N\sqrt{K_N}/(2\sqrt{\gamma g})\).
The physical common-frame row is \(C_{B_*}NL_N/\gamma\), giving its displayed Young allowance. The mass-controlled shell term gives the \(N^{-1}\) relative coefficient and \(N\mathcal L_\gamma\). Formula (15) pays the full Yukawa term by \(a_*^{\rm gen}N^{3/2}\). Increase every component coefficient only on \(H+B_N\ge0\); its scalar shift is included in \((\delta_*+\epsilon)N^2+N\mathcal L_\gamma\). These arguments preserve one common frame and add no rank label or heat-count factor.

The edge-capacity argument, locally finite shells, uniform derivative row, and mass control extend this single isometry to the complete source Hamiltonian form domain. It preserves the nonzero spectrum and entropy of any source density operator whenever the latter is defined. Every target vector extends into the original ambient full-singlet form domain. No source Gibbs moment enters the comparison.

Whenever the resulting \(\alpha_N\le1\), variational min--max with \(u=\beta/(1+\alpha_N)\ge\beta_-/2\), the ancillary heat bound, and the [original full-singlet energy estimate](unitary-word-adjoint-heat23.md#normalized-heat-comparison) on \([\beta_-/2,\beta_+]\) give

\[
\begin{gathered}
Z_E^{\Omega_{\rm gen}}(\beta)
\le e^{uA_N}\operatorname{Tr}e^{-u\mathbb H_{\rm out}}
\le e^{uA_N}Z_s(u),\\
\log Z_s(u)-\log Z_s(\beta)
\le(\beta-u)\mathcal E_{m,I}N^2,\qquad
\sup_{\beta\in I}\log\frac{Z_E^{\Omega_{\rm gen}}(\beta)}{Z_s(\beta)}
\le C_{m,I,B_*,C_0}\mathfrak B_N.
\end{gathered}
\tag{22}
\]

The term \(\alpha_NN^2\) is already bounded by \(C\mathfrak B_N\). In particular (22) applies to any parameter sequence satisfying (20) and \(\delta_*+\epsilon+N^{-1}\to0\), with all strong-gap dependence explicit.

Return to the concrete parameters (3), \(K_N=N^{5/12}\), and \(C_0=2\sqrt6\). Equations (17), (21) now give

\[
\begin{gathered}
\mathbb H_{\rm out}[\mathscr V\psi]
\le(1+\alpha_N)H_{E,m}^{\Omega_{\rm in}}[\psi]+A_N\|\psi\|^2,\\
0\le\alpha_N\le C_{m,g,I,B_*}
\left(N^{-1/8}+N^{-1/6}\sqrt{L_N}\right),\qquad
0\le A_N\le C_{m,g,I,B_*}
\left(N^{15/8}+N^{11/6}\sqrt{L_N}\right).
\end{gathered}
\tag{23}
\]

The physical frame row is \(O(N^{5/3}L_N)\). Its Young allowance and relative coercivity shift are \(O(N^{11/6}\sqrt{L_N})\), while the radial and original interaction cost is (17). Here \(\mathcal L_\gamma=O(L_N)\), so the label cost is \(O(NL_N)\). The same final-temperature conclusion is

\[
\log\frac{Z_E^{\Omega_{\rm in}}(\beta)}{Z_s(\beta)}
\le C_{m,g,I,B_*}\left(N^{15/8}+N^{11/6}\sqrt{L_N}\right).
\tag{24}
\]

The temperature change was retained until (22). On the whole outer union, zero extension into \(\mathcal D_{3,N}\) and the shrinking third-gap theorem give the first line below. The two-cutoff isometry then gives

\[
\begin{gathered}
Z_E^{\Omega_{\rm out}}(\beta)
\le Z_E^{\{\lambda_3>N^{-2/3}\}}(\beta)
\le Z_s(\beta)\exp\{C_{m,I,B_*}N^{2-1/108}\sqrt{L_N}\},\\
Z_E^-(\beta)\le e^{\beta w_N}
\left[Z_E^{\Omega_{\rm in}}(\beta)+Z_E^{\Omega_{\rm out}}(\beta)\right],\\
\log\frac{Z_E^-(\beta)}{Z_s(\beta)}
\le C_{m,g,I,B_*}N^{2-1/108}\sqrt{L_N}.
\end{gathered}
\tag{25}
\]

The outer rate dominates both terms in (24), and \(w_N=O(N^{-1/3})\). This proves (2). Both assemblies use isometric variational min--max, not operator monotonicity of the exponential. The outer union is compared as one Dirichlet domain; no sum of rank-type heat bounds or additional rank-count factor occurs.

## Scope

The theorem controls the full canonical unordered abelian four-block tube union with smaller total rank at most \(N^{5/12}\), fixed strong base gap, and adjoint degree \(O(N)\). The parametric transfer (14), (16) and inner-union lemma (20)--(22) keep every gap, rank-cap, and common-frame dependence explicit, including varying strong gaps. The concrete proof retains all six edge origins through ordinary Dirichlet closure, the entire moving connection and cycle Jacobian, and every original fermion direction.

No coverage of the whole region \(\lambda_4>g\), nonabelian commutants, or actual Gibbs or deleted-corner localization is inferred here. Larger smaller-block totals are covered only on the inner domains allowed by (20), with the budget (21); no fixed-radius comparison for them is claimed. The global rank defect and the prescribed planar, mass-removal, and low-temperature limits remain outside this theorem.
