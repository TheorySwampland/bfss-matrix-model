# Growing charge at a shrinking third inertia gap

The whole two-weak-direction comparison extends to every fixed third-gap exponent \(0<b<1\). On the original ordinary Dirichlet region \(\lambda_3(\mathcal I_X)>N^{-b}\), its logarithmic heat cost against the original full-singlet trace is \(O(N^{2-(1-b)/36}\sqrt{\log N})=o(N^2)\), uniformly for carriers of adjoint degree \(O(N)\). In particular \(b=2/3\) gives the rate \(O(N^{215/108}\sqrt{\log N})\).

The proof makes the strong-gap dependence in the growing three-block construction explicit and retunes the one-weak comparison at every threshold exponent below one. No fixed-gap conclusion is applied with an unspecified gap-dependent constant.

## Statement

Fix \(m,B_*>0\), \(I=[\beta_-,\beta_+]\Subset(0,\infty)\), and \(0<b<1\). Retain the prescribed Hamiltonian, scalar mass, all nine matrix coordinates, and complete original fermion fiber \(\mathscr F_N\). Write \(d=N^2-1\), let the eigenvalues of \(\mathcal I_X=\sum_{J=1}^9\operatorname{ad}_{X_J}^2\) on traceless Hermitian matrices be increasing, and put

\[
\begin{gathered}
g=N^{-b},\qquad
\mathcal D_b^{(N)}=\{X:\lambda_3(\mathcal I_X)>g\},\\
Z_E^{\mathcal D_b^{(N)}}(\beta)
=\operatorname{Tr}_{[L^2(\mathcal D_b^{(N)})\otimes\mathscr F_N\otimes E]^{SU(N)}}
 e^{-\beta H_{E,m}^{\mathcal D_b^{(N)}}},\qquad
E\subset\operatorname{ad}^{\otimes s},\quad 1\le s\le B_*N,\\
\boxed{\displaystyle
\sup_{\beta\in I}\log
\frac{Z_E^{\mathcal D_b^{(N)}}(\beta)}{Z_s(\beta)}
\le C_{b,m,I,B_*}N^{2-(1-b)/36}\sqrt{\log(100N)}
\quad(N\ge N_{b,m,I,B_*}).}
\end{gathered}
\tag{1}
\]

Every restriction is the ordinary Dirichlet form of the original componentwise Hamiltonian. The numerator is a multiplicity trace, without a carrier factor or division by \(\dim E\). The denominator is the unrestricted original full-singlet trace at the same rank, mass, and final temperature. The trivial carrier follows by Dirichlet min--max.

The principal parameters are

\[
\begin{gathered}
c=\frac{2+b}{3},\qquad v=1-c=\frac{1-b}{3},\qquad
\kappa=\frac{1-b}{2},\qquad L_N=\log(100N),\\
\varepsilon=N^{-c},\qquad
K=2^{-8}N^\kappa,\qquad G=g/2,\qquad
h=\frac14N^{-c}.
\end{gathered}
\tag{2}
\]

Only sufficiently large ranks are used. Constants denoted by \(C\) in geometric estimates below are independent of the rank, ranks of the blocks, and shrinking gaps within their displayed ranges. Subscripts record other fixed dependencies. Write \(R_X^2=\sum_J\operatorname{Tr}X_J^2\). The original coercivity and degree bound are

\[
H_{N,m}+B_N\ge T+V+\tfrac12M_m,\qquad
T=-\frac{\Delta_X}{2N},\qquad
M_m=\frac{Nm^2R_X^2}{2},\qquad
B_N=\frac{32d}{m^2},\qquad
\log\dim E\le s\log d .
\tag{3}
\]

## Uniform one-weak comparison

We first establish the input at any fixed exponent \(0<c<1\), independently of the special choice in (2):

\[
\boxed{\displaystyle
\sup_{\beta\in I}\log
\frac{Z_E^{\{\lambda_2>N^{-c}\}}(\beta)}{Z_s(\beta)}
\le C_{c,m,I,B_*}N^{2-(1-c)/12}\sqrt{L_N}.}
\tag{4}
\]

Use the explicitly gap-uniform estimates of the [shrinking-gap proof, (4)--(17)](shrinking-gap-charge-heat31.md), rather than its specialized conclusion. Set \(v=1-c>0\) and

\[
\begin{gathered}
g_1=N^{-c},\qquad K_1=N^{2v/3},\qquad
h_1=2^{-40}g_1/K_1=2^{-40}N^{-(1-v/3)},\\
a_1=N^{-(c/2+v/12)},\qquad
\eta_1=N^{-v/12},\qquad a_1/\sqrt{g_1}=N^{-v/12},\\
\gamma_1=\frac{a_1^2}{64K_1}
 =\frac1{64}N^{-(1-v/6)},\qquad
\epsilon_{\rm h}=N^{-v/6}\sqrt{L_N},\qquad
\epsilon_{\rm t}=N^{-v/12}\sqrt{L_N}.
\end{gathered}
\tag{5}
\]

The spectral partition has a bad kinetic floor of order \(NK_1^2/g_1\), a high branch with actual first gap \(h_1\), and a canonical two-block radial branch transported to actual first gap greater than \(\gamma_1\). Its physical IMS cost is \(O(K_1/g_1)\). The cited source proves the following two form estimates with no further inverse-gap dependence:

\[
\begin{aligned}
H[U_{a_1}f]
&\le[1+C_m(a_1/\sqrt{g_1}+\eta_1+a_1)]H_E[f]\\
&\quad+C_m\left[
(a_1/\sqrt{g_1}+\eta_1+a_1)N^2
+(1+\eta_1^{-1})\frac{NK_1}{g_1}
+a_1N^{3/2}\right]\|f\|^2,\\
\mathbb H_{\rm out}[\mathcal W_{E,\gamma}f]
&\le(1+\epsilon+C_{m,I,B_*}/N)H_E[f]\\
&\quad+C_{m,I,B_*}\left[
\epsilon N^2+NL_N
+(1+\epsilon^{-1})\frac{NL_N}{\gamma}\right]\|f\|^2 .
\end{aligned}
\tag{6}
\]

The second estimate includes the full carrier, shell label energy, and ancillary heat sum. Use it at \((\gamma,\epsilon)=(h_1,\epsilon_{\rm h})\) and \((\gamma_1,\epsilon_{\rm t})\). The controlling powers are

\[
\begin{gathered}
\frac{NK_1^2}{g_1}=N^{2+v/3},\qquad
\frac{K_1}{g_1}=N^{1-v/3},\qquad
\frac{NK_1}{g_1\eta_1}=N^{2-v/4},\\
(a_1/\sqrt{g_1}+\eta_1)N^2=2N^{2-v/12},
\qquad a_1N^2\le N^{2-v/12},\\
\epsilon_{\rm h}^{-1}\frac{NL_N}{h_1}
=2^{40}N^{2-v/6}\sqrt{L_N},\qquad
\epsilon_{\rm t}^{-1}\frac{NL_N}{\gamma_1}
=64N^{2-v/12}\sqrt{L_N}.
\end{gathered}
\tag{7}
\]

Here \(a_1=o(\sqrt{g_1})\) preserves the normal-tube condition. All inverse gaps in (5) are fixed powers of \(N\), so the frame sampling parameter on shell \(j\) satisfies \(\log P_{R_j}\le C_c(L_N+j)\). Its label mean remains \(O_{c,I,B_*}(NL_N+R_X^2)\), and its ancillary heat sum is at most one at inverse temperature at least \(\beta_-/2\). The radial change of \(R_X^2\) is \(O(g_1)\). Mass coercivity therefore pays the same label energy.

Every domain argument is at its fixed rank: the normal origin has codimension greater than two, the translated half-density has zero trace at its inner boundary, and compact-base approximation, gauge averaging, locally finite shells, and ambient zero extension give the original form domain. The uniform estimates controlling the limit are exactly (6). No uniform capacity or boundary regularity constant is introduced.

For each good branch, (6)--(7) give an isometry with form bound \((1+\alpha)H_E+A\), where \(\alpha N^2+A\le C_{c,m,I,B_*}N^{2-v/12}\sqrt{L_N}\). Min--max uses \(u=\beta/(1+\alpha)\ge\beta_-/2\). The original full-singlet energy bound gives \(\log Z_s(u)-\log Z_s(\beta)\le C_{m,I}(\beta-u)N^2\), restoring the same temperature. The bad branch retains half its kinetic floor and the ambient oscillator from (3). Thus the three-branch assembly is

\[
\begin{aligned}
\log\frac{Z_E^{\{\lambda_2>N^{-c}\}}(\beta)}{Z_s(\beta)}
&\le C_{c,I}N^{1-v/3}\\
&\quad+\log\left[
e^{-c_I N^{2+v/3}+C_{m,I,B_*}N^2}
+2e^{C_{c,m,I,B_*}N^{2-v/12}\sqrt{L_N}}
\right]\\
&\le C_{c,m,I,B_*}N^{2-v/12}\sqrt{L_N}.
\end{aligned}
\tag{8}
\]

This proves (4). The carrier dimension contributes only \(s\log d=O_{B_*}(N\log N)\) to the ambient bad-branch bound. The comparison keeps the original signed interaction and mass throughout.

## Gap-explicit three-block tube

Return to the parameters (2). Let \(\mathcal B_N\) be the entire regular unordered three-block base with

\[
\begin{gathered}
\operatorname{Comm}(B)=\mathbb CP_0\oplus\mathbb CP_1\oplus\mathbb CP_2,\qquad
(n_0,n_1,n_2)=(N-k,p,q),\\
p,q\ge1,\qquad k=p+q\le N^\kappa,\qquad
\lambda_3(\mathcal I_B)>G,\qquad r_0=\sqrt G/1024,\\
Y\in N_B\mathcal B_N
=\{Y\text{ cross-block}:\sum_J[B_J,Y_J]=0\},\qquad \rho=|Y|,\\
\Omega_-=\{B+Y:B\in\mathcal B_N,\ \rho<r_0\},\qquad
\Omega_+=\{B+Y:B\in\mathcal B_N,\ \rho<2r_0\}.
\end{gathered}
\tag{9}
\]

The [global normal-tube theorem](three-block-inertia-rounding26.md#general-block-count) is uniform after scaling by \(\sqrt G\), and gives a smooth gauge-equivariant inverse on this entire union. The base is the unique nearest regular three-block tuple. Since \(k=o(N)\), the largest projector is unique; the smaller two projectors remain unordered. The map introduces no rank label.

On a component with smaller total rank \(k\), choose the common edge shift and Young parameter

\[
\begin{gathered}
a_k=\sqrt k\,N^{-c/2},\qquad
\eta_k=\frac{a_k}{\sqrt G},\qquad
a_*:=N^{(\kappa-c)/2}=N^{-(1+5b)/12},\\
a_k\le a_*,\qquad
\eta_k\le\sqrt2\,N^{-(1-b)/12}=:\eta_*,
\qquad
\frac{a_k^2}{4k}=h=\frac14N^{-c}.
\end{gathered}
\tag{10}
\]

In particular \((4+\sqrt3)a_*=o(\sqrt G)\). The function \(k(B)\), and hence \(a_k\), is locally constant on the regular base. It has no horizontal derivative, even when the two smaller projectors are exchanged.

We now expose every strong-gap factor in the [growing three-block geometry, (7)--(14)](growing-three-block-charge-heat33.md). In its notation let \(\Gamma=O_B^*O_B|_{\mathfrak m}\), where \(\mathfrak m\) is the real cross-generator space, let \(S_Y\) be the complete shape operator including the orbit-cycle block, and put \(A_Y=I-S_Y\), \(J=\det A_Y\), \(\ell=\log J\). On \(\Omega_+\), those exact identities give

\[
\begin{gathered}
\Gamma\ge GI,\qquad
\dim_{\mathbb R}\mathfrak m\le2Nk,\qquad
D:=\dim N_B\mathcal B_N\le16Nk,\qquad
\mathcal R:=\operatorname{Tr}_{\mathfrak m}\Gamma^{-1}
\le\frac{2Nk}{G},\\
\operatorname{Tr}S_Z=0,\qquad
\operatorname{Tr}S_Z^2\le\frac{6N}{G}|Z|^2,\qquad
\|S_Y\|\le\frac{84\rho}{\sqrt G}<\frac14,\\
|\nabla^h\ell|^2\le CN\mathcal R\le C\frac{N^2k}{G},\qquad
|\Delta_Y\ell|\le C\frac{ND}{G},\qquad
|\nabla_Y\ell|^2\le C\frac{N^2\rho^2}{G^2},\\
V_J=\frac{\Delta_Y\ell}{4N}
    +\frac{|\nabla_Y\ell|^2}{8N},\qquad
|V_J|\le C\left(\frac D G+\frac{N\rho^2}{G^2}\right)
\le C\frac{Nk}{G}.
\end{gathered}
\tag{11}
\]

The last inequality uses \(\rho^2\le4r_0^2=O(G)\) and \(k\ge2\). For the horizontal drift, the free determinant derivatives have bound \(C\sqrt{N\mathcal R}\). For a base tangent decomposed into a block-diagonal part \(H\) and orbit part \(O_BK_0\), the exact moving-normal term has norm at most \(2\rho(\|H\|+\|O_BK_0\|)/\sqrt G\), including its projected orbit action. The ratio \(\rho/\sqrt G\) is uniformly bounded, so it introduces no additional inverse gap in the first drift bound. No base-matrix norm or tangent-dimension factor is used.

Flatten only the normal Jacobian, \(u=J^{1/2}\psi\), and translate every edge radius by \(a_k\), using its exact radial half-density. Denote the resulting normal map by \(F_k\) and physical isometry by \(U_k\). There are exactly three edges, of real dimensions \(D_e=16n_in_j\ge16\). On the inner source \(\rho<4a_k\), the complete connection calculation gives

\[
\begin{gathered}
F_k(Y)_e=(r_e+a_k)Y_e/r_e,\qquad
|F_k(Y)-Y|=\sqrt3a_k,\qquad
J_{F_k}=\prod_e(1+a_k/r_e)^{D_e-1},\\
(\mathcal U_ku)(B,F_k(Y))=J_{F_k}(Y)^{-1/2}u(B,Y),\qquad
U_k=J(F_k(Y))^{-1/2}\mathcal U_kJ(Y)^{1/2},\\
\|\nabla_Y\mathcal U_ku\|_2^2\le\|\nabla_Yu\|_2^2,\\
\|A_{F_k(Y)}^{-1}A_Y-I\|\le C\frac{a_k}{\sqrt G},\\
\sum_l\left\|
(\mathcal U_k^{-1}\mathcal H'_l\mathcal U_k-\mathcal H_l)u
\right\|_2^2
\le C\frac{a_k^2}{G}\|\nabla_Yu\|_2^2 .
\end{gathered}
\tag{12}
\]

For the last line, let \(\Pi\) be the normal projector, \(K_l=\Gamma^{-1/2}e_l\) the generators of an orthonormal orbit basis, and \(A_l=\Pi\operatorname{ad}_{K_l}\Pi\). The exact conjugated connection is \(-v_l\cdot\nabla-\frac12\operatorname{div}v_l\), with \(v_l=(DF_k)^{-1}A_lF_k-A_lY\). The generator row is bounded by \(G^{-1/2}\), giving the derivative row \(C(\rho+a_k)^2/G\). The amplitude row is one scalar functional of the generator, not a sum of separate coordinate norms. Edgewise Hardy bounds its singular factors through \(\int (D_e-1)^2r_e^{-2}|u|^2\le(225/49)\int|\nabla_eu|^2\). Since \(\rho<4a_k\) and the edge count is fixed, this gives exactly (12). The full orbit-cycle connection and half-density amplitude are both retained. The transformation is extended by zero unless every target edge radius exceeds \(a_k\).

The exact flattened kinetic form is the sum of its normal derivative term, the nonnegative term \((2N)^{-1}|A_Y^{-1}(\mathcal Hu-\frac12\nabla^h\ell\,u)|^2\), and \(V_J|u|^2\), with the original base measure. Equations (11)--(12), Young's inequality with \(0<\eta\le1\), and conversion of these nonnegative source terms therefore yield

\[
\begin{aligned}
T[U_k\psi]
&\le\left[1+C\left(\frac{a_k}{\sqrt G}+\eta+
             \frac{a_k^2}{G\eta}\right)\right]T[\psi]\\
&\quad+C\frac{Nk}{G}
 \left(1+\eta^{-1}+\frac{a_k^2}{G\eta}\right)\|\psi\|^2,\\
T[U_k\psi]
&\le(1+C\eta_k)T[\psi]
   +C\frac{Nk}{a_k\sqrt G}\|\psi\|^2
\qquad(\eta=\eta_k\le1).
\end{aligned}
\tag{13}
\]

Thus all gap dependence is displayed. In particular the connection term has not been absorbed into an unspecified fixed-gap constant.

The target inertia is also the actual inertia of the translated tuple. Let \(\mathcal C_0\) be its two-dimensional space of traceless block scalars, and let \(Q_Y\) be the weak diagonal of \(\mathcal I_{B+Y}\). The exact normality and Schur bounds give

\[
\begin{gathered}
\mathcal I_{B+Y}\ge
\begin{pmatrix}Q_Y/2&0\\0&(G/4)I\end{pmatrix},\qquad
\operatorname{Tr}_{\mathcal C_0}Q_Y
=\sum_{i<j}r_{ij}^2(1/n_i+1/n_j)\ge\frac{\rho^2}{k},\\
\lambda_2(\mathcal I_{B+Y})\ge\frac{\rho^2}{4k},\\
\langle t,Q_{F_k(Y)}t\rangle>
\frac{a_k^2}{k}\|t\|_{\rm HS}^2
\quad(0\ne t\in\mathcal C_0),\qquad
\mathcal I_{B+F_k(Y)}>\frac{a_k^2}{2k}I>hI .
\end{gathered}
\tag{14}
\]

Every edge has an endpoint of rank at most \(k\), proving the trace bound. For the translated bound, write the two scalar differences from the largest block as \(u,v\); then \(\|t\|_{\rm HS}^2\le k(u^2+v^2)\), and the two edges meeting that block contribute more than \(a_k^2(u^2+v^2)\). The strong block remains at least \(G/4\), greater than \(a_k^2/(2k)\) for large rank. These estimates hold on the translated inner image because its radius is below \((4+\sqrt3)a_k<2r_0\).

Use a smooth angle, zero below one and \(\pi/2\) above two, with derivative at most two, to partition at \(\rho/(2a_k)\). This gives two invariant cutoffs satisfying

\[
\begin{gathered}
\chi_{\rm in}^2+\chi_{\rm out}^2=1,\qquad
\chi_{\rm in}\ne0\Longrightarrow\rho<4a_k,\qquad
\chi_{\rm out}\ne0\Longrightarrow\rho>2a_k
\Longrightarrow\lambda_2(\mathcal I_X)>N^{-c},\\
\frac1{2N}\sum_{j\in\{\rm in,out\}}|\nabla\chi_j|^2
\le\frac1{2Na_k^2}
=\frac{N^{c-1}}{2k}\le C N^{c-1}.
\end{gathered}
\tag{15}
\]

Here \(|\nabla_X\rho|=1\) away from the base, and the cutoffs are constant near it. Define \(\Omega_{\rm in}=\{X\in\Omega_-:\rho<4a_{k(B)}\}\) and \(\Omega_{\rm out}=\{X\in\Omega_-:\rho>2a_{k(B)}\}\). The outer union is therefore one ordinary Dirichlet subregion of the domain in (4).

## Original interaction, frame, and tube heat

The displacement has norm \(\sqrt3a_k\). The original quartic, mass, and complete full-Fock Yukawa difference bounds in the [radial transfer](radial-charge-transfer29.md#expanded-inertia-and-interaction) depend only on that norm, not on \(G\). Together with (3) and (13) they give the positive-form estimate

\[
\begin{aligned}
H[U_k\psi]
&\le H_E[\psi]
+C_m(\eta_k+a_k)(H_E+B_N)[\psi]\\
&\quad+C_m\left[
\frac{Nk}{a_k\sqrt G}+a_kN^{3/2}\right]\|\psi\|^2,\\
R_{B+F_k(Y)}^2-R_{B+Y}^2
&=2a_k\sum_e r_e+3a_k^2\le Ca_k^2 .
\end{aligned}
\tag{16}
\]

Specifically the quartic difference is bounded by \(3d_kV+10d_kNR_X^2+3Nd_k^3\), the mass difference by \(m^2d_kNR_X^2/2+m^2Nd_k\), and the Yukawa operator difference by \(\sqrt{32N(N^2-1)}\,d_k\), with \(d_k=\sqrt3a_k\). The terms \(Nd_k^3\) and \(Nd_k\) are absorbed by the displayed allowance for \(a_k<1\). The exact half-density transports multiplication expectations. The signed Hamiltonian is not assumed nonnegative.

Across the full rank union the relevant powers are

\[
\begin{gathered}
\eta_*N^2=\sqrt2\,N^{2-(1-b)/12},\qquad
a_*N^2\le N^{2-(1-b)/12},\\
\frac{Nk}{a_k\sqrt G}
=\sqrt2\,N^{1+(b+c)/2}\sqrt k
\le\sqrt2\,N^{2-5(1-b)/12},\qquad
a_kN^{3/2}\le a_*N^{3/2}.
\end{gathered}
\tag{17}
\]

Increasing only the coefficient of the nonnegative form \(H_E+B_N\) in (16) to its uniform value pays an additional \(O(\eta_*N^2)\). Thus one isometry on the entire inner union has relative error \(O_m(N^{-(1-b)/12})\) and scalar allowance \(O_m(N^{2-(1-b)/12})\).

The original full-carrier frame at actual gap \(h=N^{-c}/4\) has operator derivative row at most \(C_{B_*}N^2L_N/h\), uniformly in the radius cap. On the invariant shells indexed by \(j\ge0\), with \(R_j=4\sqrt{N2^{j+2}}\), its polynomial sampling parameter obeys \(\log P_{R_j}\le C_c(L_N+j)\). With label dimensions \(d_j\) and nonnegative label energies \(e_j\), the complete construction satisfies

\[
\begin{gathered}
\mathcal W_{E,h}^*\mathcal W_{E,h}=I_E,\qquad
Q_{\mathcal W_{E,h}}\le C_{c,B_*}\frac{N^2L_N}{h}I_E,\qquad
\log d_j\le C_{c,B_*}N(L_N+j),\\
\sum_j d_je^{-\nu e_j}\le1\quad(\nu\ge\beta_-/2),\qquad
\sum_j\chi_j(R_X)^2e_j\le C_{c,I,B_*}(NL_N+R_X^2).
\end{gathered}
\tag{18}
\]

These are the same full-carrier frame and labels used in (6); the Casimir and normal-insertion estimates are gap-uniform. The shell derivative row is \(O(1/N)\), with vanishing mixed term. Mass coercivity pays the label mean, including after (16). The rank union uses this single coordinate-defined frame and adds no rank enumeration label.

Choose its Young parameter \(\epsilon_0=N^{-(1-c)/2}\sqrt{L_N}=N^{-(1-b)/6}\sqrt{L_N}\). Composing (16) with the second estimate in (6) gives an exact isometry \(\mathscr V\) into the original full-singlet ancillary space with

\[
\begin{gathered}
\mathbb H_{\rm out}[\mathscr V\psi]
\le(1+\alpha_N)H_E^{\Omega_{\rm in}}[\psi]+A_N\|\psi\|^2,\\
\alpha_N\le C_{b,m,I,B_*}
\left[N^{-(1-b)/12}+N^{-(1-b)/6}\sqrt{L_N}\right],\\
A_N\le C_{b,m,I,B_*}
\left[N^{2-(1-b)/12}+N^{2-(1-b)/6}\sqrt{L_N}\right].
\end{gathered}
\tag{19}
\]

Indeed the physical frame row is \(O(NL_N/h)\), and its optimized Young allowance is \(O(N^{(3+c)/2}\sqrt{L_N})=O(N^{2-(1-b)/6}\sqrt{L_N})\). The label contribution is \(O(NL_N)\) plus a relative \(O(1/N)\), both smaller than (19).

For the full form domain, each edge origin has codimension \(D_e>2\). Its zero capacity permits compact tests away from the origins, and the radial half-density has zero trace at every translated inner boundary. Equation (13) extends the map by ordinary Dirichlet form closure. Compact-base exhaustion and gauge averaging handle the unbounded base; the image remains inside \(\Omega_+\), and zero extension gives the original ambient form domain. At fixed \(N\), the finitely many unordered rank types are relatively open and closed in the regular gapped base. Their tube images are disjoint by uniqueness of the nearest base, so the maps sum to one isometry without an interface cost. The locally finite shell frame and mass control then extend the full Hamiltonian comparison. No bound on a source Gibbs moment is used.

Min--max through (19), its ancillary heat sum, and the original full-singlet energy bound restore the temperature exactly as in (8). The outer branch uses (4) at exponent \(c\). Applying the two-cutoff IMS estimate (15) therefore gives

\[
\begin{aligned}
\log\frac{Z_E^{\Omega_{\rm in}}(\beta)}{Z_s(\beta)}
&\le C_{b,m,I,B_*}
\left[N^{2-(1-b)/12}+N^{2-(1-b)/6}\sqrt{L_N}\right],\\
Z_E^{\Omega_{\rm out}}(\beta)
&\le Z_E^{\{\lambda_2>N^{-c}\}}(\beta),\\
\log\frac{Z_E^{\Omega_-}(\beta)}{Z_s(\beta)}
&\le C_{b,m,I,B_*}N^{2-(1-b)/36}\sqrt{L_N}.
\end{aligned}
\tag{20}
\]

This is a gap-explicit comparison on the entire canonical tube union (9), with all three edges, the full moving connection, original signed interaction, and complete coefficient fiber.

## Entire third-gap region

On \(\mathcal D_b^{(N)}\cap\{\lambda_2<g/16\}\), let \(S_X\) be the full two-dimensional low spectral space and define \(\mu(X)=\min_{\|t\|_{\rm HS}=1,\ t\in S_X}\|t\|_{\rm op}\). Use the same three-branch partition as in the [whole two-weak theorem](two-weak-charge-heat33.md), with the new parameters (2). The branch domains are

\[
\begin{gathered}
\mathcal D_{\rm bad}=\{\lambda_3>g,\ \lambda_2<2\varepsilon,\ \mu<2/\sqrt K\},\\
\mathcal D_{\rm tube}=\{\lambda_3>g,\ \lambda_2<2\varepsilon,\ \mu>1/\sqrt K\},\\
\mathcal D_{\rm high}=\mathcal D_b^{(N)}\cap\{\lambda_2>\varepsilon\},\\
\frac{K\varepsilon}{g}=2^{-8}N^{-(1-b)/6}\longrightarrow0,\qquad
\frac{\varepsilon}{g}=N^{-2(1-b)/3}\longrightarrow0.
\end{gathered}
\tag{21}
\]

The concentrated two-cut rounding in that source, (16)--(26), is uniform in the gap: its only smallness requirements are \(K\lambda_2/g\le2^{-50}\), \(N\ge512K\), and the displayed spectral separation. It gives a nearest normal three-block base with \(\lambda_3(B)>g/2=G\), total smaller rank at most \(132K<N^\kappa\), and \(|Y|^2\le576K\lambda_2\). Equation (21) makes this squared radius less than \(G/1024^2\) for large rank. Thus the entire concentrated branch lies in \(\Omega_-\). The geometry uses no differentiable cubic maximizer or intermediate flag in the final partition; the actual nearest base is the canonical one.

For the bad branch use the [soft angular Hardy estimate, (38)--(39)](rank-free-weak-plane-hardy34.md), at low-cluster dimension two and strong gap \(g\). Its original kinetic floor is

\[
\begin{gathered}
T[f]\ge\Lambda_N\|f\|^2,\qquad
\Lambda_N=
\frac{NK}{10\varepsilon}
-C\frac{K\log^2(2K)}g
\ge c_bN^{2+(1-b)/6},\\
\log\frac{Z_E^{\mathcal D_{\rm bad}}(\beta)}{Z_s(\beta)}
\le-c_{b,I}N^{2+(1-b)/6}
+ C_{m,I,B_*}N^2 .
\end{gathered}
\tag{22}
\]

The positive term has the displayed superquadratic order; the subtracted term is \(O_b(N^{(1+b)/2}L_N^2)\). Splitting off half the floor in (3) leaves the full scalar oscillator \((T+M_m)/2\). Its ambient heat trace, multiplied by the full fermion and carrier dimensions, and the physical singlet Gaussian lower bound prove the second line. The sphere lift supplies only a kinetic inequality and creates no physical heat multiplicity.

The invariant spectral and concentration cutoffs can be written as the three products of \(\sin\) and \(\cos\) of smooth angles in \(\lambda_2/\varepsilon\) and \(\sqrt K\mu\). The low products are extended by zero outside \(\lambda_2<2\varepsilon<g/16\). The eigenvalue derivative bound and \(|\nabla\mu|^2\le4N/g\) from the rank-free spectral connection yield

\[
\sum_j\chi_j^2=1,\qquad
0\le W_{\rm IMS}
=\frac1{2N}\sum_j|\nabla\chi_j|^2
\le C\left(\frac1{N\varepsilon}+\frac K g\right)
\le C_b N^{(1+b)/2}=:w_N.
\tag{23}
\]

The domains remain the original ordinary Dirichlet domains. Positive truncations of the Lipschitz cutoffs, followed by compact-source approximation and gauge averaging, put their products inside the indicated branch domains. The derivatives are controlled by (23); multiplication forms follow by domination. Internal low-eigenvalue crossings, zero weak eigenvalues, and nonsmooth operator-norm minimizers cause no additional boundary. The pointwise geometric inclusion and ambient zero extension then permit Dirichlet min--max.

The high branch is a subregion of the domain in (4), and the tube branch is a subregion of \(\Omega_-\). Combining (4), (20), (22), and (23) gives

\[
\begin{aligned}
Z_E^{\mathcal D_b^{(N)}}(\beta)
&\le e^{\beta w_N}
\left[Z_E^{\mathcal D_{\rm bad}}(\beta)
     +Z_E^{\mathcal D_{\rm tube}}(\beta)
     +Z_E^{\mathcal D_{\rm high}}(\beta)\right],\\
\log\frac{Z_E^{\mathcal D_b^{(N)}}(\beta)}{Z_s(\beta)}
&\le C_b\beta N^{(1+b)/2}\\
&\quad+\log\left[
e^{-c_{b,I}N^{2+(1-b)/6}+C_{m,I,B_*}N^2}
+2e^{C_{b,m,I,B_*}N^{2-(1-b)/36}\sqrt{L_N}}
\right]\\
&\le C_{b,m,I,B_*}N^{2-(1-b)/36}\sqrt{L_N}.
\end{aligned}
\tag{24}
\]

This proves (1). Both heat assemblies are isometric variational min--max arguments; no operator monotonicity of the exponential is asserted. There are no sums over weak directions, cubic cuts, block flags, or rank-type labels.

## Actual charge law and scope

Let \(p_E\) be any probability law with a realizing adjoint degree \(q_E\), zero for the trivial carrier, satisfying \(\sum_Ep_Eq_E^2\le C_qN^2\). The ambient coercivity bound is independent of the Dirichlet region and gives \([\log(Z_E^{\mathcal D_b^{(N)}}/Z_s)]_+\le C_{m,I}N^2+q_E\log d\). Splitting at \(q_E=BN\), for fixed \(B\ge1\), and applying (1) to the head yields

\[
\begin{gathered}
\frac1{N^2}\sum_Ep_E
\left[\log\frac{Z_E^{\mathcal D_b^{(N)}}(\beta)}{Z_s(\beta)}\right]_+
\le C_{b,m,I,B}N^{-(1-b)/36}\sqrt{L_N}
+\frac{C_{m,I}C_q}{B^2}+\frac{C_q\log d}{BN},\\
\lim_{N\to\infty}\frac1{N^2}\sum_Ep_E
\left[\log\frac{Z_E^{\mathcal D_b^{(N)}}(\beta)}{Z_s(\beta)}\right]_+=0 .
\end{gathered}
\tag{25}
\]

The limit uses \(N\to\infty\) at fixed \(B\), then \(B\to\infty\), and is uniform on \(I\) under a uniform second moment. The actual fixed-color-deletion charge law has this moment by the [charge-length and adjoint-realization bound](../work/screening-control.md#charge-length), after relabeling the corner rank. No hard charge cutoff or replacement by a charged Gibbs state is made.

At \(b=2/3\), the parameters are \(\varepsilon=N^{-8/9}\), \(K=2^{-8}N^{1/6}\), \(a_k=\sqrt k\,N^{-4/9}\), and \(\eta_*=O(N^{-1/36})\). The theorem gives precisely the whole-region comparison on \(\lambda_3>N^{-2/3}\) with heat error \(O(N^{215/108}\sqrt{L_N})\).

The result covers shrinking third-gap regions for each fixed \(b<1\). It does not assert uniformity as \(b\uparrow1\), give a comparison at \(b=1\), or estimate the actual Gibbs or corner weight of the complementary region. The leading complete rank defect and the prescribed planar, mass-removal, and low-temperature limits remain unresolved.

## Provenance

The complete entry and problem were reread. Lacia and the same existing heat-insertion collaborator independently tracked the explicit strong-gap factors in the growing three-block source and the uniform one-weak retuning. Root independently found the concrete \(b=2/3\) balance and checked the general parameter range. The existing four-block author separately confirmed the same gap-explicit connection and drift bounds; the proof here has no dependency on a new four-block result. The author read the complete shrinking-gap, growing-three-block, and two-weak source inputs, together with the rank-free soft Hardy estimate. The author, root, and four-block author read and passed the complete assembled source. The same existing collaborator performed the sole complete source audit, passing all 25 displays, prose, domains, and quantifiers; its two notation clarifications were incorporated. The audit is recorded in [shrinking-third-gap-charge-heat-review35.md](shrinking-third-gap-charge-heat-review35.md). This records shared development followed by full verification, without claiming blind independent discovery.
