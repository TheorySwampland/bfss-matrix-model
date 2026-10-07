# Centrifugal Gibbs localization at fixed weak dimension

For every fixed number of weak inertia directions, the actual unrestricted charged Gibbs state has vanishing probability of a sufficiently separated pair of consecutive inertia scales. Coarse rounding isolates a large irreducible block, while exact normality bounds the cross radius in terms of the actual smaller rank. Retaining the centrifugal decrease of a single physical normal radial map then gives the probability estimate through Gibbs minimality.

The complete [entry](../ENTRY.md) and [prescribed problem](../input/problem.md) were reread. Every state below uses the original scalar mass, complete fermion fiber, signed interaction, and ordinary charged multiplicity trace. The result includes the [previous one-weak theorem](centrifugal-gibbs-localization36.md) and the cases of two, three, and four weak directions. No classification of the small sector's commutant is required.

## Statement

Fix an integer \(\ell\ge1\), \(m,B>0\), and \(I=[\beta_-,\beta_+]\Subset(0,\infty)\). At rank \(N\), let \(E\subset\operatorname{ad}^{\otimes s}\) be irreducible, with \(0\le s\le BN\). For sufficiently large \(N\), so that \(\ell<N^2-1\), put

\[
\begin{gathered}
d=N^2-1,\qquad
\mathscr F_N=\Lambda^*(\mathbb C^8\otimes\mathfrak{sl}_N),\qquad
\mathcal H_E=[L^2(\mathbb R^{9d})\otimes\mathscr F_N\otimes E]^{SU(N)},\\
H_E=(T+V+M_m+\mathcal F)|_{\mathcal H_E},\qquad
T=-\frac{\Delta_X}{2N},\qquad
M_m=\frac{Nm^2R_X^2}{2},\\
\rho_E=\frac{e^{-\beta H_E}}{\operatorname{Tr}_{\mathcal H_E}e^{-\beta H_E}},
\qquad
\mathcal I_X=\sum_{J=1}^9\operatorname{ad}_{X_J}^2,
\qquad \lambda_1\le\lambda_2\le\cdots .
\end{gathered}
\tag{1}
\]

Here \(\mathcal F\) is the original Yukawa operator, and the eigenvalues are on traceless Hermitian matrices. There is no extra carrier factor or division by \(\dim E\). Let positive scales satisfy

\[
\begin{gathered}
e=e_N\longrightarrow\infty,\qquad e_N,F_N=N^{o(1)},\qquad
F=F_N,\qquad \frac{F}{e^3}\longrightarrow\infty,\\
\boxed{\displaystyle
\sup_{\substack{\beta\in I\\E\subset\operatorname{ad}^{\otimes s},\ s\le BN}}
\operatorname{Tr}\rho_E\,
\mathbf1_{\{\lambda_\ell\le e/N,\ \lambda_{\ell+1}\ge F/N\}}
\longrightarrow0.}
\end{gathered}
\tag{2}
\]

For every fixed \(A\ge1\), all sufficiently large ranks obey the quantitative estimate

\[
\boxed{\begin{aligned}
\operatorname{Tr}\rho_E\,
\mathbf1_{\{\lambda_\ell\le e/N,\ \lambda_{\ell+1}\ge F/N\}}
\le{}&\frac{C_{\ell,m,I,B}}A\\
&+C_{\ell,m,I,B}\left[
\frac{e^{3/2}}{\sqrt F}
+\frac{e^{3/2}}{\sqrt N}
+\frac{Ae^2}{NF}
+\frac{e\log(2N)}{N^2}
+\frac1{N^2}\right].
\end{aligned}}
\tag{3}
\]

The constant is independent of \(A,e,F,N,E,\beta\). The eventual rank may depend on the two scale sequences and on the fixed \(A,\ell,m,I,B\). Fix \(A\), take \(N\to\infty\), and then take \(A\to\infty\). The weak dimension is fixed; no uniformity for \(\ell=\ell_N\to\infty\) is asserted. In particular \(e^3/N\to0\), needed for the second rate, follows from the subpolynomial hypothesis.

## Actual moment and cutoff

The [actual growing-charge Gibbs bound, (22)](growing-charge-gibbs-energy30.md), together with the original coercivity, gives

\[
\begin{gathered}
H_E+\mathfrak b_N\ge T+V+\tfrac12M_m,\qquad
\mathfrak b_N=\frac{32(N^2-1)}{m^2},\\
\operatorname{Tr}\rho_E(T+V+NR_X^2)\le C_{m,I,B}N^2.
\end{gathered}
\tag{4}
\]

These are positive moments of the actual state in (1). No conditioned density or transverse kinetic projection replaces them, and no nonnegativity of \(H_E\) is used. Set

\[
\varepsilon=\frac eN,\qquad
g=\frac F{2N},\qquad
G=\frac g2=\frac F{4N},\qquad K=Ae.
\tag{5}
\]

Let \(\vartheta\) be a fixed smooth angle, zero below one and equal to \(\pi/2\) above two, with bounded derivative. On \(\lambda_\ell<2\varepsilon\), \(\lambda_{\ell+1}>g\), let \(W_\ell(X)\) be the entire lowest \(\ell\)-dimensional spectral space and let \(\mu_\ell\) be the minimum operator norm on its Hilbert--Schmidt unit sphere. Define

\[
\begin{gathered}
\theta_s=\vartheta(\lambda_{\ell+1}/g),\qquad
\theta_l=\vartheta(\lambda_\ell/\varepsilon),\qquad
\theta_\mu=\vartheta(\sqrt K\mu_\ell),\\
\chi_0=\cos\theta_s,\qquad
\chi_1=\sin\theta_s\sin\theta_l,\\
\chi_b=\sin\theta_s\cos\theta_l\cos\theta_\mu,\qquad
\chi_t=\sin\theta_s\cos\theta_l\sin\theta_\mu,\\
\chi_0^2+\chi_1^2+\chi_b^2+\chi_t^2=1,\\
\mathcal D_b=\{\lambda_\ell<2\varepsilon,\ \lambda_{\ell+1}>g,\ \mu_\ell<2/\sqrt K\},\qquad
\mathcal D_t=\{\lambda_\ell<2\varepsilon,\ \lambda_{\ell+1}>g,\ \mu_\ell>1/\sqrt K\}.
\end{gathered}
\tag{6}
\]

The last two products are extended by zero away from the low/strong overlap. Eventually \(2\varepsilon<g/16\), so the low spectral projector is smooth even at internal eigenvalue crossings. The [whole-sphere parallel-transport estimate, (26)](rank-free-weak-plane-hardy34.md#operator-norm-cutoff) makes \(\mu_\ell\) locally Lipschitz without differentiating a minimizing vector. For every ordered eigenvalue, \(\sqrt{\lambda_a}\) is a singular value of \(L_X:t\mapsto(i[t,X_J])_J\); \(\|L_{\Delta X}\|\le2|\Delta X|\) gives

\[
\begin{gathered}
|\nabla\mu_\ell|^2\le\frac{4N}{g},\qquad
|\nabla\lambda_a|^2\le16\lambda_a\quad\text{almost everywhere},\\
0\le W_{\rm IMS}:=\frac1{2N}\sum_{a=0,1,b,t}|\nabla\chi_a|^2
\le w_N:=C\left[\frac1e+\frac1F+\frac{NK}{F}\right],\\
\mathbf1_{\{\lambda_\ell\le e/N,\ \lambda_{\ell+1}\ge F/N\}}
\le\chi_b^2+\chi_t^2.
\end{gathered}
\tag{7}
\]

The strong-eigenvalue transition is included in the original physical IMS multiplier. There is no hard conditioning on its gap event.

The [soft weak-sphere Hardy estimate, (38)](rank-free-weak-plane-hardy34.md#soft-angular-weight) gives, on the full ordinary Dirichlet domain of \(\mathcal D_b\),

\[
\begin{gathered}
T[\psi]\ge
\left[\frac{NK}{10\varepsilon}
-C_\ell\frac K g\log^2(2K)\right]\|\psi\|^2
\ge\frac A{20}N^2\|\psi\|^2,\\
p_b:=\operatorname{Tr}\rho_E\chi_b^2
\le\frac{C_{m,I,B}}A+\frac{Cw_N}{AN^2}.
\end{gathered}
\tag{8}
\]

For \(\ell=1\), its angular weight is constant and the subtraction can be omitted. For fixed larger \(\ell\), the source's soft parameter is \(O_\ell(\log(2K))\). The subtraction divided by \(AN^2\) is at most \(C_\ell e\log^2(2Ae)/(NF)\), tending to zero at every fixed \(A\). Thus the final floor holds eventually for every \(A\ge1\). Applying it to \(\chi_b\rho_E\chi_b\), followed by kinetic IMS and (4), proves the second line. The auxiliary sphere introduces no physical state multiplicity.

## Coarse source and actual radius

Use the [fixed-weak coarse rounding theorem, (1)--(3)](fixed-weak-coarse-rounding37.md) with weak energy \(2\varepsilon\). Its numerical constants are

\[
\begin{gathered}
A_\ell=\frac{64(8^\ell-1)}7,\qquad
B_\ell=\frac{4(4^\ell-1)}3,\qquad
\delta_\ell=2^{-100-4(\ell-1)},\\
N\ge4B_\ell K,\qquad \frac{2K\varepsilon}{g}\le\delta_\ell
\quad\text{eventually},\\
X=B+Y,\qquad B=A_n\oplus D_k,\qquad
n=N-k\ge3N/4,\qquad 1\le k\le B_\ell K,\\
\mathcal I_{A_n}|_{\operatorname{Herm}_0(n)}>GI,\qquad
\mathcal I_B|_{\rm cross}>GI,\qquad
Y\text{ is cross-block},\qquad \sum_J[B_J,Y_J]=0,\\
\rho^2:=|Y|^2\le2A_\ell K\varepsilon .
\end{gathered}
\tag{9}
\]

The large block is irreducible. The small block \(D_k\) can be reducible, have noncommutative multiplicities, or have zero internal inertia eigenvalues. The theorem obtains a true normal endpoint by constrained minimization with inactive gap constraints, not merely an intermediate grouped competitor.

The [coarse-block normal-tube theorem](coarse-block-normal-transfer37.md) makes this endpoint canonical on the tube of radius \(c_{\rm tube}\sqrt G\), with \(c_{\rm tube}=1/100\). For each fixed \(k<N/2\), a permitted base is uniquely nearest in the entire closed rank-\(k\) reducible locus. The small block requires no internal gap. Tubes about permitted bases with different \(k\) are disjoint, by the two-sided rank-alignment estimate. This last assertion supplies cross-rank uniqueness; no nearest-point claim in the unrestricted union of all rank loci is used. The inverse on the permitted tube union is smooth and gauge-equivariant, and \(k\) is locally constant. The rough radius in (9) lies in this tube eventually because \(K\varepsilon/G=4Ae^2/F\to0\).

For completeness, the [sharper actual-radius argument, (23)--(25)](fixed-weak-coarse-rounding37.md#radius-in-terms-of-the-actual-small-rank) is the following. Let \(P\) be the rank-\(k\) projector and set

\[
\begin{gathered}
t_0=\sqrt{\frac n{Nk}}P-\sqrt{\frac k{Nn}}(1-P),\qquad
\|t_0\|_{\rm HS}=1,\qquad [B_J,t_0]=0,\\
\mathcal I_Xt_0=\mathcal I_Yt_0,\qquad
E_0:=\langle t_0,\mathcal I_Xt_0\rangle=\frac N{nk}\rho^2,\qquad
\|\mathcal I_Yt_0\|^2\le4\rho^2E_0,\\
E_0\le2\varepsilon+\frac1g\|\mathcal I_Xt_0\|^2
\le2\varepsilon+\frac{4\rho^2}{g}E_0,\qquad
\rho^2\le\frac g8\ \Longrightarrow\
\rho^2\le\frac{4nk}{N}\varepsilon\le4k\varepsilon .
\end{gathered}
\tag{10}
\]

Normality and Jacobi cancel the sole mixed term \(\sum_J[B_J,[Y_J,t_0]]\). The energy inequality splits \(t_0\) by the actual spectral projector of \(X\), using its low energy at most \(2\varepsilon\) and its strong spectrum at least \(g\). It assumes no alignment of \(t_0\) with that weak space. The squared relative-scalar gap is exactly \(N/(nk)\); \(|Y|^2\) already includes both Hermitian cross blocks. The rough bound in (9) ensures the displayed smallness.

Set \(a_k^2=8ke/N\). Use the smaller cone of radius \(\sqrt G/128\) required by the complete physical estimate. The following conditions all hold eventually:

\[
\begin{gathered}
\rho^2\le4k\varepsilon=\tfrac12a_k^2,\qquad
D=16nk\ge8Nk,\qquad
a_k^2=\frac{8ke}{N},\\
a_*^2:=\max_{k\le B_\ell K}a_k^2
\le\frac{8B_\ell Ae^2}{N}\longrightarrow0,\qquad
\frac{a_*^2}{G}\le\frac{32B_\ell Ae^2}{F}\longrightarrow0,\\
2a_*<\frac{\sqrt G}{128}<c_{\rm tube}\sqrt G,\qquad a_*<1.
\end{gathered}
\tag{11}
\]

The whole selected branch, including every cutoff transition shell, has \(\rho<a_k\). Its image radius is \(\rho+a_k<2a_k\). No radial partition, added radial IMS term, or hard boundary is inserted.

## Retained radial decrease

The actual normal fiber has real dimension \(D=16nk\). Translate its radius \(r\) to \(r+a_k\), with the exact radial half-density, restore the original normal Jacobian \(J\) at the target, and extend by zero outside the image. This gives the physical isometry \(U_k\). If \(u=J^{1/2}\psi\), \(v=r^{(D-1)/2}u\), and \(c_D=(D-1)(D-3)/4\), its formula and flat vertical identity are

\[
\begin{aligned}
(U_k\psi)(B+(r+a_k)\omega)
&=\left(\frac r{r+a_k}\right)^{(D-1)/2}
\left(\frac{J(B,r\omega)}{J(B,(r+a_k)\omega)}\right)^{1/2}
\psi(B+r\omega),\\
T_v[u]&=\frac1{2N}\int
\left[|\partial_rv|^2+
\frac{|\nabla_\omega v|^2+c_D|v|^2}{r^2}\right],\\
T_v[\mathcal U_ku]-T_v[u]
&=-\frac1{2N}\int
\left[r^{-2}-(r+a_k)^{-2}\right]
\left[|\nabla_\omega v|^2+c_D|v|^2\right]\\
&\le-\frac{3D^2}{128Na_k^2}\|\psi\|^2
\le-\frac3{16}\frac{N^2k}{e}\|\psi\|^2.
\end{aligned}
\tag{12}
\]

All integrals retain the original induced base measure and normal sphere measure. On the source, \(r<a_k\) gives \(r^{-2}-(r+a_k)^{-2}\ge3/(4a_k^2)\), and \(D\ge16\) gives \(c_D\ge D^2/16\). The radial derivative norm is unchanged, and the angular term contributes another nonnegative decrease. This is an exact transport calculation, not an imposed transverse moment of the Gibbs state.

The coarse physical form is the original two-block tubular form. With \(\ell_J=\log J\), \(\mathsf A_Y=I-S_Y\), and the complete normal covariant derivative \(\mathcal H\),

\[
\begin{gathered}
T[\psi]=T_v[u]+T_h[u]+\int V_J|u|^2,\qquad
T_h[u]=\frac1{2N}\int
\left|\mathsf A_Y^{-1}
\left(\mathcal Hu-\tfrac12\nabla^h\ell_J\,u\right)\right|^2,\\
|V_J|\le C\frac{nk}{G},\qquad
|\nabla^h\ell_J|^2\le C\frac{Nnk}{G},\qquad
T_v[u]+T_h[u]\le T[\psi]+C\frac{nk}{G}\|\psi\|^2,\\
\|\mathsf A_{Y'}^{-1}\mathsf A_Y-I\|\le C\frac{a_k}{\sqrt G},
\qquad Y'=(r+a_k)Y/r.
\end{gathered}
\tag{13}
\]

These are the complete [coarse physical estimates, (20)--(24)](coarse-block-normal-transfer37.md#complete-physical-normal-form), with the same local calculations as [shrinking-gap transfer, (8)--(11)](shrinking-gap-charge-heat31.md#explicit-normal-geometry). The entire normal dimension is \(16nk\), and the inverse cross Gram trace is at most \(2nk/G\). The small block's internal gap never enters. Since a cross normal \(Y\) sends a cross orbit generator to a block-diagonal tuple, the two-block shape has no orbit-cycle diagonal term. Its determinant and both normal-density drifts remain in (13). The induced base volume has not been flattened.

Scalar radial translation commutes with every orthogonal normal connection: it is invariant under all orthogonal transformations of this single complete fiber, including the moving frame. Its shift \(a_k\) is locally constant on each rank component. Thus the negative vertical term in (12) has coefficient exactly one when restoring the full physical form. Young's inequality on the target horizontal square gives, for \(0<\eta\le1\),

\[
\begin{aligned}
T[U_k\psi]-T[\psi]
\le{}&-\frac3{16}\frac{N^2k}{e}\|\psi\|^2
+C\left(\frac{a_k}{\sqrt G}+\eta\right)T[\psi]\\
&+C(1+\eta^{-1})\frac{nk}{G}\|\psi\|^2.
\end{aligned}
\tag{14}
\]

The two horizontal logarithmic-density drifts cost \(C(1+\eta^{-1})nk/G\), and the difference of the two vertical potentials costs \(Cnk/G\). The relative error initially multiplies the nonnegative source horizontal form; its replacement by \(T+|V_J|\) adds only the displayed scalar allowance. Consequently the negative term is retained through the complete original metric, density, and connection.

Take \(\eta=a_k/\sqrt G\le1\). Using \(nk\le Nk\), (5), and (11),

\[
\begin{aligned}
T[U_k\psi]-T[\psi]
\le{}&-\frac3{16}\frac{N^2k}{e}\|\psi\|^2
+C\sqrt{\frac{ke}{F}}\,T[\psi]\\
&+CN^2\left[\frac kF+\frac{\sqrt k}{\sqrt{eF}}\right]\|\psi\|^2 .
\end{aligned}
\tag{15}
\]

The additive terms divided by \(N^2k/e\) are at most \(C[e/F+\sqrt{e/F}]\), uniformly for \(k\ge1\). They consume at most half the gain eventually, leaving \(3/32\). The relative kinetic term is retained for the actual-state argument; it cannot be scalar-absorbed for arbitrary high-energy vectors.

## Original interaction

The actual displacement has norm \(a_k\le1\). The original multiplication bounds, including the full signed Yukawa operator, are

\[
\begin{aligned}
V(X+\Delta)-V(X)&\le3a_kV(X)+10a_kNR_X^2+3Na_k^3,\\
M_m(X+\Delta)-M_m(X)&\le\tfrac12m^2a_kNR_X^2+m^2Na_k,\\
\|\mathcal F(X+\Delta)-\mathcal F(X)\|
&\le\sqrt{32N(N^2-1)}\,a_k .
\end{aligned}
\tag{16}
\]

These are the [original interaction estimates, (13)](shrinking-gap-charge-heat31.md#actual-target-and-hamiltonian). The physical half-density transports multiplication expectations exactly. Together with (15), after absorbing only the geometric scalar errors just described, they give

\[
\begin{aligned}
H_E[U_k\psi]-H_E[\psi]
\le{}&-c\frac{N^2k}{e}\|\psi\|^2
+C\sqrt{\frac{ke}{F}}T[\psi]\\
&+C_m a_k\left[(V+NR_X^2)[\psi]
+N^{3/2}\|\psi\|^2\right],\qquad c=3/32 .
\end{aligned}
\tag{17}
\]

The mass and cubic scalar remainders are covered by the final allowance because \(a_k\le1\). Every term in the same original Hamiltonian has now been accounted for. No carrier absorption or singlet replacement is performed.

## Canonical grouping and entropy

At fixed \(N,k\), take the entire permitted coarse source, including every small tuple \(D_k\) and all its internal commutant types. The fixed-rank canonical inverse identifies its base and projector uniquely. Radial translation is injective on each fiber and keeps that base. Its images remain in the same canonical cone by (11). Thus it defines one physical half-density isometry \(U_k\) on the entire source union, preserving all coherence within that union.

Across different \(k\), the permitted tube images are disjoint by the coarse theorem's two-sided rank-alignment result. Only this disjointness, rather than a nearest-point assertion in an unrestricted all-rank locus, is used. Small-sector degenerations remain ordinary points of the fixed coarse chart; no label or derivative is assigned to an internal commutant type.

Split only the tube cutoff by its locally constant coarse rank:

\[
\begin{gathered}
\chi_{t,k}=\mathbf1_k\chi_t,\qquad
\rho_a=\chi_a\rho_E\chi_a,\qquad
p_a=\operatorname{Tr}\rho_a,\qquad
\tau_a=\rho_a/p_a\quad(p_a>0),\\
a\in\{0,1,b\}\cup\{(t,k):1\le k<N/2\},\qquad
L\le\lfloor N/2\rfloor+3\le2N,\\
\sum_a\chi_a^2=1,\qquad
\sum_a|\nabla\chi_a|^2
=\sum_{a=0,1,b,t}|\nabla\chi_a|^2
\quad\text{almost everywhere}.
\end{gathered}
\tag{18}
\]

There is no derivative of a locally constant rank; the ordinary domain passage is explained below. With \(w_k=k^{-1/2}\), the normalized trial density on the unchanged \(\mathcal H_E\) is

\[
\begin{gathered}
\sigma=\rho_0+\rho_1+\rho_b
+\sum_k\left[(1-w_k)\rho_{t,k}
+w_kU_k\rho_{t,k}U_k^*\right],\\
S(\sigma)\ge\sum_a p_aS(\tau_a)
\ge S(\rho_E)-H(p_a)
\ge S(\rho_E)-\log(2N).
\end{gathered}
\tag{19}
\]

The cutoff isometry followed by block pinching gives the middle inequality. Within each rank branch, isometry preserves the nonzero spectrum and concavity applies to its randomized mixture. Concavity again applies to the final mixture. The transported density need not be orthogonal to an unchanged branch or to another final mixture term. Randomization requires no extra entropy label. There is no hidden projector, block-frame, or internal-type multiplicity; zero-weight branches are omitted.

## Gibbs comparison

Write \(p_t=\sum_kp_{t,k}\). Exact kinetic IMS, unchanged multiplication under the scalar cutoff partition, and the chosen weights give

\[
\begin{gathered}
\sum_aT[\rho_a]
=\operatorname{Tr}\rho_ET+\operatorname{Tr}\rho_EW_{\rm IMS},\qquad
\sum_a(V+NR_X^2)[\rho_a]
=\operatorname{Tr}\rho_E(V+NR_X^2),\\
w_k\sqrt{ke/F}=\sqrt{e/F},\qquad
w_ka_k=\sqrt{8e/N},\qquad
w_kk=\sqrt k\ge1 .
\end{gathered}
\tag{20}
\]

Apply (17) to a spectral decomposition of each \(\rho_{t,k}\), and use (4), (7), and (20). The source kinetic errors are paid by the actual total kinetic mean; the other positive errors are paid by the actual multiplication means. This yields

\[
\operatorname{Tr}\sigma H_E-\operatorname{Tr}\rho_EH_E
\le-c\frac{N^2}{e}p_t
+C_{m,I,B}N^2\left[\sqrt{\frac eF}+\sqrt{\frac eN}\right]
+Cw_N .
\tag{21}
\]

The weighted Yukawa scalar is only \(O(N\sqrt e)\) and is covered by the second positive allowance. The full Hamiltonian IMS contributes its original \(W_{\rm IMS}\); the additional kinetic IMS contribution is multiplied by \(O(\sqrt{e/F})\), hence also covered by \(Cw_N\) eventually.

Gibbs minimality on the unchanged charged Hilbert space, with (19)--(21), gives

\[
\begin{gathered}
0\le\beta\left[\operatorname{Tr}\sigma H_E-\operatorname{Tr}\rho_EH_E\right]
-[S(\sigma)-S(\rho_E)],\\
p_t\le C_{m,I,B}\left[
\frac{e^{3/2}}{\sqrt F}+\frac{e^{3/2}}{\sqrt N}
+\frac{ew_N}{N^2}+\frac{e\log(2N)}{N^2}\right],\\
\frac{ew_N}{N^2}
\le C\left[\frac1{N^2}+\frac{Ae^2}{NF}\right]
\quad\text{eventually}.
\end{gathered}
\tag{22}
\]

The lower inverse-temperature endpoint pays the entropy term. Combining (7), (8), and (22) proves (3); the smaller bad-branch IMS term is absorbed into its displayed rates. Every bracketed term vanishes under (2), at fixed \(A\). The subsequent limit \(A\to\infty\) proves (2).

The constants of the physical form, interaction, and cutoff rows are independent of \(A\). The fixed-\(\ell\) rounding constants and soft-sphere parameter only affect the eventual rank and the allowed \(C_{\ell,m,I,B}\). Increasing fixed \(A\) changes the rounding threshold, cone inclusion, \(a_*\le1\), and the rank at which the angular subtraction is absorbed. It introduces no unrecorded varying coefficient into the limiting argument.

## Finite cascade

For any fixed \(r\ge1\), let \(e_0(N)\to\infty\) be subpolynomial and put \(e_j=e_0^{\,4^j}\), \(0\le j\le r\). Each pair \((e_{j-1},e_j)\) satisfies (2). On the event \(\lambda_1\le e_0/N\), \(\lambda_{r+1}\ge e_r/N\), take the first index \(j\) at which \(\lambda_{j+1}\ge e_j/N\). Then \(\lambda_j\le e_{j-1}/N\), so

\[
\begin{gathered}
\mathbf1_{\{\lambda_1\le e_0/N,\ \lambda_{r+1}\ge e_r/N\}}
\le\sum_{j=1}^r
\mathbf1_{\{\lambda_j\le e_{j-1}/N,\ \lambda_{j+1}\ge e_j/N\}},\\
\sup_{\substack{\beta\in I\\E\subset\operatorname{ad}^{\otimes s},\ s\le BN}}
\Pr_{\rho_E}\{\lambda_1\le e_0/N,\ \lambda_{r+1}\ge e_r/N\}
\longrightarrow0 .
\end{gathered}
\tag{23}
\]

The same argument works for any fixed finite chain with \(e_j/e_{j-1}^3\to\infty\) and subpolynomial scales. It assigns no probability to \(\lambda_1\le e_0/N\) itself, or to its complement.

## Domain and scope

Every cutoff uses its ordinary open Dirichlet domain. For a compact smooth physical vector, truncate each scalar cutoff to \((\chi-\zeta)_+\), approximate inside its open support, and let \(\zeta\downarrow0\). The weak gradients in (7) give form convergence. Gauge averaging preserves the invariant domains. The low projector is separated on the entire support where \(\mu_\ell\) is used, so internal weak eigenvalue crossings introduce no extra boundary. Restricting a compactly supported tube vector to a locally constant coarse rank in the larger canonical tube adds no interface derivative. Form closure gives the split products in (18).

The normal origin has real codimension \(D=16nk>2\), hence zero local \(H^1\) capacity at each fixed rank. Approximation away from it proves the flat radial identity first on regular compact tests. Hardy's inequality controls its inverse-square term, and lower semicontinuity retains the uniform decrease in (12) on the full source domain. The translated radial half-density has zero trace at its new inner boundary. The complete metric and density estimate (14), compact-base exhaustion, and ambient zero extension place each image in the original charged Hamiltonian form domain. No uniform capacity constant, positive-radius restriction on physical states, or extra hard radial cutoff is used.

All maps preserve true coarse normality and gauge equivariance and act on the entire original fermion and external-carrier fiber. Internal degenerations of \(D_k\) do not change the coarse normal dimension or the physical form. Fixed-rank canonical uniqueness and cross-rank tube disjointness justify one isometry per coarse rank before the entropy estimate. Kinetic IMS and (4) give finite positive form means for the cutoff densities, while (17) gives finite transported means. Fixed positive mass and the ambient oscillator comparison imply finite entropies for these finite-energy states. Finite spectral approximation then justifies all sums, pinching, concavity, and the Gibbs variational step.

This is an actual position-probability estimate with the original unrestricted interacting Gibbs denominator. It holds for every fixed weak dimension, including all noncommutative structures retained within the small sector. It does not control a growing number of weak directions, the low-\(\lambda_{\ell+1}\) complement, or an actual conditioned corner state. Neither (2) nor the finite cascade puts the full Gibbs state into a retained fourth- or fifth-gap region. No unrestricted growing-charge heat comparison, full leading rank-defect estimate, complete rank limit, mass-removal limit, or prescribed low-temperature law follows here.

## Verification

Lacia derived the actual-state assembly and its retained radial gain. Root proposed the general coarse relative-scalar identity and finite cascade; the coarse-rounding author, the existing geometry/form collaborator, and the existing focused reviewer separately checked the relevant identities and form mechanism during development. Lacia then read the complete assembled proof and both complete new dependencies, including all 26 coarse-rounding displays and all 34 coarse geometry/physical displays. The geometry/form collaborator and the same focused reviewer each read every paragraph, all 23 displays of this source, both complete dependencies, and the final physical-cone clarification; all passed without a mathematical correction. The [sole complete-source review](multiweak-centrifugal-gibbs-review37.md) records the detailed audit. Root also read and accepted the complete proof, both dependencies, and the explicit \(\sqrt G/128\) physical-cone clarification. This is shared development followed by separate complete-source verification, not blind rediscovery.
