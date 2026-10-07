# Growing charge at a shrinking inertia gap

The full growing-charge comparison extends to the concrete threshold \(g_N=N^{-1/2}\). On the actual Dirichlet region \(\lambda_2(\mathcal I_X)>N^{-1/2}\), its logarithmic heat cost against the original full-singlet trace is \(O(N^{47/24}\sqrt{\log N})=o(N^2)\). This follows by making every gap-dependent term in the [one-weak-inertia theorem](high-charge-one-weak-heat30.md) explicit and retuning its spectral and radial parameters.

The complete [entry](../ENTRY.md) and [problem](../input/problem.md) were reread. Root requested this specific shrinking threshold and identified the geometric allowances that required an explicit audit. Lacia and the same existing focused reviewer separately tracked the full Jacobian, moving normal connection, inverse metric, physical interactions, word-frame row, and ancillary label cost. Root independently checked the resulting parameter balance, then read the complete source. The same existing reviewer completed the sole [full-file audit](shrinking-gap-charge-heat-review31.md), covering every paragraph, all 21 displays, the full form domains, and the actual-law corollary. No mathematical correction was required. This records a complete audit of shared development, without claiming blind discovery. No uniformity in an unspecified shrinking gap is inferred.

## Statement

Fix \(m,B_*>0\) and \(I=[\beta_-,\beta_+]\Subset(0,\infty)\). At rank \(N\), let \(d=N^2-1\), retain the entire prescribed fermion fiber \(\mathscr F_N\), and let \(E\subset{\rm ad}^{\otimes s}\) be an irreducible carrier with \(1\le s\le B_*N\). The source is the ordinary Dirichlet restriction of the original componentwise Hamiltonian on
\([L^2(\mathcal D_N)\otimes\mathscr F_N\otimes E]^{SU(N)}\), where

\[
\begin{gathered}
g_N=N^{-1/2},\qquad
\mathcal D_N=\{X:\lambda_2(\mathcal I_X)>g_N\},\qquad
\mathcal I_X=\sum_{I=1}^9{\rm ad}_{X_I}^2,\\
Z_E^{\mathcal D_N}(\beta)
={\rm Tr}_{[L^2(\mathcal D_N)\otimes\mathscr F_N\otimes E]^{SU(N)}}
e^{-\beta H_{E,m}^{\mathcal D_N}},\\
\boxed{\displaystyle
\sup_{\beta\in I}\log\frac{Z_E^{\mathcal D_N}(\beta)}{Z_s(\beta)}
\le C_{m,I,B_*}N^{47/24}\sqrt{\log(100N)}
\qquad(N\ge N_{m,I,B_*}).}
\end{gathered}
\tag{1}
\]

The multiplicity trace has no additional carrier factor or division by \(\dim E\). The denominator is the unrestricted original full-singlet trace at the same rank, mass, and temperature. For \(E\) trivial, (1) follows directly by Dirichlet min--max.

Use the following parameters throughout:

\[
\begin{gathered}
g=g_N,\qquad G=g/2,\qquad
K=N^{1/3},\qquad c_0=2^{-40},\qquad
h=c_0g/K=c_0N^{-5/6},\\
r_0=\sqrt G/256,\qquad
a=N^{-7/24},\qquad \eta=N^{-1/24},\qquad
L_N=\log(100N),\\
\epsilon_{\rm h}=N^{-1/12}\sqrt{L_N},\qquad
\epsilon_{\rm t}=N^{-1/24}\sqrt{L_N},\qquad
a/\sqrt g=N^{-1/24}\longrightarrow0.
\end{gathered}
\tag{2}
\]

Thus \(a<r_0\), \(a<1\), and all Young parameters are at most one at sufficiently large rank. In particular the radial Young parameter is retuned; it is not kept equal to \(a\).

We use constants \(C\), \(C_m\), and \(C_{m,I,B_*}\) independent of \(g,N,K,a\) in the stated ranges. The original ambient coercivity is

\[
H_{N,m}+B_N\ge T+V+\frac12M_m,\qquad
T=-\frac{\Delta_X}{2N},\qquad
M_m=\frac{Nm^2R_X^2}{2},\qquad
B_N=\frac{32d}{m^2}.
\tag{3}
\]

No coordinate dilation or Hamiltonian rescaling is made. All derivative estimates below use the original Euclidean coordinates and kinetic coefficient.

## Spectral decomposition

The low-eigenvector and rounding arguments in the preceding theorem are uniform in \(g>0\). For completeness, their exact gap dependence is as follows. On \(\lambda=\lambda_1<g/16\), \(\lambda_2>g\), choose a local unit Hermitian lowest eigenvector \(t\) and set \(M=\|t\|_{\rm op}\). The [strong spectral contraction](global-inertia-hardy27.md#strong-spectral-contraction) gives

\[
\begin{gathered}
\Delta\lambda=36N-2S,\qquad S\le24N/5,\qquad
\sum_\alpha\|\partial_\alpha t\|_{\rm HS}^2
\le\frac{S}{g-\lambda}\le\frac{128N}{25g},\\
|\nabla\lambda|^2\le16M^2\lambda,\qquad
|\nabla\lambda|^2\le8\lambda,\qquad
\Delta\log(\lambda+\delta)\ge\frac{18N}{\lambda+\delta}
\quad(\delta>0).
\end{gathered}
\tag{4}
\]

The eigenvector is only a local choice; \(M\) is sign-independent and locally Lipschitz, with squared weak-gradient row bounded by (4). No derivative of the spectral gap itself is used.

On the delocalized low branch
\(\mathcal D_{\rm bad}=\{X\in\mathcal D_N:\lambda_1<2h,\ M<2/\sqrt K\}\),
the regularized logarithmic ground-state identity with exponent \(9NK/64\) gives

\[
\begin{gathered}
T[f]\ge\frac{81NK}{128}
\int\frac{\|f(X)\|^2}{\lambda_1(X)}\,dX
\ge\Lambda_N\|f\|^2,\qquad
\Lambda_N=\frac{81NK^2}{256c_0g}\asymp N^{13/6},\\
H_{E,m}^{\mathcal D_{\rm bad}}
\ge\frac12(T+M_m)+\frac12\Lambda_N-B_N,\\
\log\frac{Z_E^{\mathcal D_{\rm bad}}(\beta)}{Z_s(\beta)}
\le-\frac{\beta\Lambda_N}{2}
+C_{m,I}N^2+s\log d
\le-c_I N^{13/6}+C_{m,I,B_*}N^2 .
\end{gathered}
\tag{5}
\]

Indeed \(|\nabla\log(\lambda+\delta)|^2\le64/[K(\lambda+\delta)]\) on this branch, and the auxiliary scalar potential is at least \(81N^2K/[64(\lambda+\delta)]\). Monotone convergence and ordinary Dirichlet form closure give the first line. Splitting off half its kinetic floor in (3) leaves the full scalar oscillator \((T+M_m)/2\). Its ambient heat trace is
\((\dim E)2^{8d}[2\sinh(\beta m/4)]^{-9d}\).
The physical singlet Gaussian lower bound then gives (5). All constants in this heat estimate are independent of \(g\); the gap occurs only through the explicit floor.

On the other low branch
\(\mathcal D_{\rm tube}=\{X\in\mathcal D_N:\lambda_1<2h,\ M>1/\sqrt K\}\),
the rank-adapted rounding is scale invariant in \(\lambda_1/g\). In the notation of the preceding theorem, the residual \(Q=t^2-({\rm Tr}t^3)t-I/N\) satisfies
\(\|Q\|_{\rm HS}^2\le4M^2\lambda_1/g\).
Its total squared nearest-root error is at most \(64\lambda_1/g\). The same two-root and nearest-projector argument therefore gives

\[
\begin{gathered}
X=B+Y,\qquad
{\rm Comm}(B)=\mathbb CP_B\oplus\mathbb CQ_B,\qquad
{\rm rank}P_B=p,\quad {\rm rank}Q_B=q,\quad p+q=N,\\
\lambda_2(B)>G,\qquad
\frac{pq}{N}\le16K,\qquad
|Y|^2\le\frac{4pq}{N}\lambda_1<128c_0g<r_0^2,\\
Y\text{ is cross-block},\qquad
\sum_I[B_I,Y_I]=0.
\end{gathered}
\tag{6}
\]

For clarity, the root separation in that argument is at least \(1/(2\sqrt K)\), the unit block-scalar gap is at least \(1/(4\sqrt K)\), and the final cross gap of the original eigenvector is at least half that block-scalar gap. The numerical choice \(c_0=2^{-40}\) is independent of \(g\). Projector rounding between the first block projection and the actual nearest reducible base has squared error at most \(16|X-B_0|^2/g<1\), so it preserves the unordered ranks. The [global unordered tube theorem](three-block-inertia-rounding26.md#general-block-count) gives a unique smooth gauge-equivariant base on the entire larger cone \(|Y|<2r_0<\sqrt G/100\), with no chart count.

Use the same smooth angle \(\vartheta\), equal to zero below one and \(\pi/2\) above two, with \(|\vartheta'|\le2\). Put
\(\theta_\lambda=\vartheta(\lambda_1/h)\), \(\theta_M=\vartheta(\sqrt K M)\),
and take the three cutoffs
\(\chi_{\rm bad}=\cos\theta_\lambda\cos\theta_M\),
\(\chi_{\rm tube}=\cos\theta_\lambda\sin\theta_M\),
\(\chi_{\rm high}=\sin\theta_\lambda\).
The low factors are extended by zero where \(\lambda_1\ge2h\). They satisfy

\[
\begin{gathered}
\chi_{\rm bad}^2+\chi_{\rm tube}^2+\chi_{\rm high}^2=1,\qquad
\chi_{\rm high}\ne0\ \Longrightarrow\ \lambda_1>h,\\
\frac1{2N}\sum_j|\nabla\chi_j|^2
\le\frac{32}{Nh}+\frac{12K}{g}
\le C\frac K g
=CN^{5/6}.
\end{gathered}
\tag{7}
\]

This includes the operator-norm cutoff cost from (4). Products belong to their ordinary Dirichlet branch domains by the positive cutoff truncation \((\chi-\varepsilon)_+\) and source form approximation. Each approximation is taken at its fixed finite rank; no uniform boundary regularity is assumed.

## Explicit normal geometry

Let \(\mathcal B\) be the union of the regular unordered two-block base components with \(\lambda_2(B)>G\) and \(pq/N\le16K\), and use the injective normal coordinates on \(|Y|<2r_0\). All block-diagonal tangent variations are retained. In the real cross-generator convention of the radial source, \(L_BK=(i[K,B_I])_I\) for Hermitian generators; after multiplication by \(i\), write \(O_ZK=([K,Z_I])_I\) for anti-Hermitian generators. Put

\[
\begin{gathered}
D=16pq,\qquad
\Gamma=L_B^*L_B|_{\mathfrak m}\ge GI,\qquad
\mathcal R={\rm Tr}_{\mathfrak m}\Gamma^{-1}\le\frac{2pq}{G},\\
S_Y=\begin{pmatrix}0&-O_Y\Gamma^{-1/2}\\
-\Gamma^{-1/2}O_Y^*&0\end{pmatrix},\qquad
\|S_Y\|\le\frac{2|Y|}{\sqrt G},\qquad
{\rm Tr}S_Z^2\le\frac{4N}{G}|Z|^2,\\
A_Y=I-S_Y,\qquad J=\det A_Y,\qquad \ell=\log J,\qquad
s_0:=\sup_{|Y|<2r_0}\|S_Y\|\le1/64 .
\end{gathered}
\tag{8}
\]

The shape operator is purely mixed, so \({\rm Tr}S_Y=0\). The exact volume is \(J\,d{\rm vol}_{\mathcal B}\,dY\), and its Schur determinant is
\(J=\det_{\mathbb R}(\Gamma-O_Y^*O_Y)/\det_{\mathbb R}\Gamma\),
with \(\Gamma-O_Y^*O_Y\ge\Gamma/2\).

The gap dependence of both Jacobian drifts is explicit:

\[
\begin{gathered}
|\Delta_Y\ell|
\le\frac{4ND}{G(1-s_0)^2},\qquad
|\nabla_Y\ell|^2
\le\frac{16N^2|Y|^2}{G^2(1-s_0)^2},\\
V_J=\frac{\Delta_Y\ell}{4N}
+\frac{|\nabla_Y\ell|^2}{8N},\qquad
|V_J|\le C\frac{pq}{G}\le C\frac{NK}{g},\\
|\nabla^h\ell|
\le\left(36+\frac{96|Y|^2}{G}\right)\sqrt{N\mathcal R}
\le37\sqrt{N\mathcal R},\qquad
|\nabla^h\ell|^2\le C\frac{Npq}{G}
\le C\frac{N^2K}{g}.
\end{gathered}
\tag{9}
\]

The Laplacian bound sums the last shape estimate in (8) over all \(D\) normal directions. Minimality supplies the displayed normal-gradient bound. Since \(|Y|^2<G/128^2\) and \(pq\ge N-1\), the gradient contribution to \(V_J\), of size \(O(N/G)\), is absorbed in \(O(pq/G)\).

For the horizontal estimate, the cap-free trace-gradient contraction gives the free derivatives
\(\|d_B\ell\|\le36\sqrt{N\mathcal R}\) and
\(\|d_Y\ell\|\le48|Y|\sqrt{N\mathcal R/G}\).
The exact moving-normal term is
\(\widehat Y'=O_B\Gamma^{-1}O_Y^*H\), with
\(\|\widehat Y'\|\le2|Y|\|H\|/\sqrt G\).
The orbital contributions cancel. Combining these bounds gives exactly the third line of (9); the second factor \(G^{-1/2}\) is paired with \(|Y|\), rather than producing another unabsorbed inverse gap. No derivative of a base density or of a chosen block label is introduced.

Flatten only this normal Jacobian: \(u=J^{1/2}\psi\). The original kinetic form and its radial isometry are

\[
\begin{gathered}
T[\psi]=\frac1{2N}\int|\nabla_Yu|^2
+\frac1{2N}\int
\left|A_Y^{-1}\left(\mathcal Hu-\tfrac12\nabla^h\ell\,u\right)\right|^2
+\int V_J|u|^2,\\
(\mathcal U_au)(B,r'\omega)=
\begin{cases}
((r'-a)/r')^{(D-1)/2}u(B,(r'-a)\omega),&r'>a,\\
0,&0\le r'\le a,
\end{cases}
\qquad
U_a=J^{-1/2}\mathcal U_aJ^{1/2},\\
\|\nabla_Y\mathcal U_au\|_2^2\le\|\nabla_Yu\|_2^2,\qquad
\mathcal H\mathcal U_a=\mathcal U_a\mathcal H,\qquad
\|A_{Y+a\omega}^{-1}A_Y-I\|
\le\frac{2a}{\sqrt G(1-s_0)}.
\end{gathered}
\tag{10}
\]

All integrals retain the original base measure. The vertical contraction follows from the radial half-density identity, whose angular and centrifugal terms decrease under additive radial translation. The normal connection acts by rotations and therefore commutes with this map. The final bound compares the two tangent inverse metrics directly. It requires no estimate of the connection coefficients themselves.

Using Young's inequality with \(\eta\), and the two-sided \(V_J\) estimate, (9)--(10) give the uniform full kinetic inequality

\[
T[U_a\psi]\le
\left[1+C\left(\frac a{\sqrt g}+\eta\right)\right]T[\psi]
+C(1+\eta^{-1})\frac{NK}{g}\|\psi\|^2 .
\tag{11}
\]

The complete horizontal drift difference has squared row at most \(CN^2K/g\); its physical Young cost is precisely the second term in (11). The source horizontal contribution to the kinetic form is bounded by \(T+CNK/g\). Thus (11) contains every metric and Jacobian contribution, without an opaque gap-dependent constant.

## Actual target and Hamiltonian

Let \(t_B=\sqrt{N/(pq)}(P_B-pI/N)\) and \(\kappa^2=N/(pq)\). True normality gives
\(\mathcal I_{B+Y}t_B=\mathcal I_Yt_B\).
Its weak diagonal is \(\kappa^2|Y|^2\), its mixed column has norm at most \(2\kappa|Y|^2\), and its strong block is at least \((\sqrt G-2|Y|)^2\). Spending half the weak diagonal costs at most \(8|Y|^2\) from the strong block, uniformly in the ranks. Hence

\[
\begin{gathered}
\mathcal I_{B+Y}\ge\frac{\kappa^2|Y|^2}{2}I
\quad(|Y|<2r_0),\qquad
\kappa^2\ge\frac1{16K},\\
\mathcal I_{B+Y+aY/|Y|}>\frac{a^2}{32K}I,\qquad
h_{\rm t}=\frac{a^2}{64K}=\frac1{64}N^{-11/12}.
\end{gathered}
\tag{12}
\]

All these are statements about the actual shifted tuple. The source geometry is not substituted for its inertia in the word frame.

The displacement \(\Delta=aY/|Y|\) has norm \(a\), independently of \(g\), and \(B\perp Y\). The original quartic, mass, and full-Fock Yukawa bounds are therefore

\[
\begin{aligned}
|V(X+\Delta)-V(X)|&\le3aV(X)+10aNR_X^2+3Na^3,\\
M_m(X+\Delta)-M_m(X)&\le\tfrac12m^2aNR_X^2+m^2Na,\\
\|F(X+\Delta)-F(X)\|&\le\sqrt{32N(N^2-1)}\,a,\\
H[U_a\psi]&\le[1+C_m(a/\sqrt g+\eta+a)]H_E[\psi]\\
&\quad+C_m\left[
(a/\sqrt g+\eta+a)N^2
+(1+\eta^{-1})\frac{NK}{g}
+aN^{3/2}\right]\|\psi\|^2 .
\end{aligned}
\tag{13}
\]

The last line follows from (3) and (11), with the exact half-density transporting multiplication expectations. No constant in (13) contains an additional inverse power of \(g\). The displayed left-hand Hamiltonian still acts on the external carrier before absorption.

For the parameter values (2), the largest radial and multiplication allowances have the explicit sizes

\[
\begin{gathered}
\frac a{\sqrt g}N^2=\eta N^2=N^{47/24},\qquad
\frac{NK}{g\eta}=N^{15/8},\qquad
aN^2=N^{41/24},\qquad
aN^{3/2}=N^{29/24},\\
\frac{NK}{g}=N^{11/6},\qquad
R_{X+\Delta}^2-R_X^2=2a|Y|+a^2\le Cg\le C.
\end{gathered}
\tag{14}
\]

The latter bound will pay the ancillary shell energy without any inverse-gap loss.

The domain argument is unchanged at each fixed \(N\): \(D=16pq>2\) makes the normal origin have zero \(H^1\) capacity. The translated half-density has zero trace at \(r'=a\), and (11) extends the isometry to the source Dirichlet form. The image radius is less than \(r_0+a<2r_0\), and the base is unchanged. Compact-base exhaustion, gauge averaging, and zero extension supply the original ambient form domain. Uniform capacity or boundary regularity constants as \(N\to\infty\) are not needed; the uniform form bound is (11).

## Frame and label

The full-carrier frame from [radial charge transfer, (16)--(23)](radial-charge-transfer29.md#full-carrier-frame) has a gap-uniform operator row. For a fixed cap \(R\) and actual gap \(\gamma>0\),

\[
\begin{gathered}
W_E^*W_E=I_E,\qquad
W_E(UXU^*)\rho_E(U)=W_E(X)\quad(U\in SU(N)),\\
Q_{W_E}:=\sum_\alpha(\partial_\alpha W_E)^*
(\partial_\alpha W_E)
\le C_{B_*}\frac{N^2L_N}{\gamma}I_E,\\
\log d_{\rm label}\le271s\log P_R,\qquad
P_R=100(3+N+R+R^{-1}+\gamma+\gamma^{-1}).
\end{gathered}
\tag{15}
\]

The constant in the row is independent of \(\gamma,R,g\). Its tensor proof retains orthogonality of normal insertions and the total carrier Casimir \(C_E\le2s(N+s-1)\). The sampled residual is suppressed by the fixed power \((100N)^{-8}\); the polynomial sampling parameter in (15) does not introduce a further derivative loss.

Use the same invariant shell partition in
\(\log_2(1+R_X^2/N)\), with caps \(R_j=4\sqrt{N2^{j+2}}\).
For \(\gamma=h=c_0N^{-5/6}\) and for \(\gamma=h_{\rm t}=N^{-11/12}/64\), the explicit expression in (15) gives
\(\log P_{R_j}\le C(L_N+j)\).
Thus the global frame \(\mathcal W_{E,\gamma}\), with shell label dimension \(d_j\), and the same nonnegative ancillary energies satisfy

\[
\begin{gathered}
\mathcal W_{E,\gamma}^*\mathcal W_{E,\gamma}=I_E,\qquad
Q_{\mathcal W_{E,\gamma}}\le
C_{B_*}\frac{N^2L_N}{\gamma}I_E,\qquad
\log d_j\le C_{B_*}N(L_N+j),\\
e_j=\frac2{\beta_-}\bigl[\log d_j+2\log(j+2)+\log2\bigr],
\qquad
\sum_jd_je^{-\nu e_j}\le1\quad(\nu\ge\beta_-/2),\\
\sum_j\chi_j(R_X)^2e_j\le C_{I,B_*}(NL_N+R_X^2).
\end{gathered}
\tag{16}
\]

The shell derivative row is \(C/N\); its cross term vanishes by the skew-Hermitian frame connection. Coercivity (3) pays the last line by \(C_{m,I,B_*}(H+B_N)/N+C_{I,B_*}NL_N\). Equation (14) preserves the same bound after radial transfer. No gap-dependent shell entropy or label multiplicity is discarded.

With
\(\mathbb H_{\rm out}=\bigoplus_j[(H_{N,m}+e_j)\otimes I_{\mathbb C^{d_j}}]\),
the complete frame form comparison is

\[
\mathbb H_{\rm out}[\mathcal W_{E,\gamma}f]
\le(1+\epsilon+C_{m,I,B_*}/N)H_E[f]
+C_{m,I,B_*}\left[
\epsilon N^2+NL_N
+(1+\epsilon^{-1})\frac{NL_N}{\gamma}
\right]\|f\|^2 .
\tag{17}
\]

This uses the full original multiplication terms and fermion space. The constants are independent of \(g\); the inverse gap is displayed only in \(NL_N/\gamma\).

On \(\mathcal D_{\rm high}=\{X\in\mathcal D_N:\lambda_1>h\}\), use \(\gamma=h\) and \(\epsilon=\epsilon_{\rm h}\). On the tube branch, first use \(U_a\), then \(\gamma=h_{\rm t}\) and \(\epsilon=\epsilon_{\rm t}\). The isometries into the full-singlet ancillary space satisfy

\[
\begin{gathered}
\mathbb H_{{\rm out},j}[\mathscr V_j f]
\le(1+\alpha_j)H_E^{\mathcal D_j}[f]
+A_j\|f\|^2,\qquad j\in\{{\rm high},{\rm tube}\},\\
\alpha_{\rm h}\le C_{m,I,B_*}N^{-1/12}\sqrt{L_N},\qquad
A_{\rm h}\le C_{m,I,B_*}N^{23/12}\sqrt{L_N},\\
\alpha_{\rm t}\le C_{m,I,B_*}N^{-1/24}\sqrt{L_N},\qquad
A_{\rm t}\le C_{m,I,B_*}N^{47/24}\sqrt{L_N}.
\end{gathered}
\tag{18}
\]

For the high branch the physical frame row is \(O(N^{11/6}L_N)\), whose Young allowance is \(O(N^{23/12}\sqrt{L_N})\). For the tube it is \(O(N^{23/12}L_N)\), whose Young allowance is \(O(N^{47/24}\sqrt{L_N})\). Equations (13)--(14) bound the remaining radial terms below the latter rate. The label contribution is \(O(NL_N)\) plus an \(O(1/N)\) relative coefficient.

Locally finite shells, their uniform row, the radial domain argument, and the mass control of the label energy extend (18) to the complete source Hamiltonian form domains. The maps preserve the nonzero spectrum and entropy of each density operator. Unordered ranks are locally constant in the canonical tube, and their union uses the same coordinate-defined frame; no extra rank or chart label is introduced.

## Heat and actual charge law

For the two good branches, min--max through (18), with \(u_j=\beta/(1+\alpha_j)\ge\beta_-/2\), gives

\[
\begin{gathered}
Z_E^{\mathcal D_j}(\beta)
\le e^{u_jA_j}{\rm Tr}\,e^{-u_j\mathbb H_{{\rm out},j}}
\le e^{u_jA_j}Z_s(u_j),\\
\log Z_s(u_j)-\log Z_s(\beta)
\le(\beta-u_j)\mathcal E_{m,I}N^2 .
\end{gathered}
\tag{19}
\]

The second line is the [original fixed-mass full-singlet energy bound](unitary-word-adjoint-heat23.md#normalized-heat-comparison) on \([\beta_-/2,\beta_+]\); its constants have no inertia-gap dependence. The temperature change is retained until this step.

The three-cutoff IMS map is an isometry into the three original Dirichlet spaces with form allowance \(w_N\le CN^{5/6}\). A second min--max comparison gives

\[
\begin{aligned}
Z_E^{\mathcal D_N}(\beta)
&\le e^{\beta w_N}
\left[Z_E^{\mathcal D_{\rm bad}}(\beta)
+Z_E^{\mathcal D_{\rm high}}(\beta)
+Z_E^{\mathcal D_{\rm tube}}(\beta)\right],\\
\log\frac{Z_E^{\mathcal D_N}(\beta)}{Z_s(\beta)}
&\le\beta w_N+
\log\left[
e^{-c_IN^{13/6}+C_{m,I,B_*}N^2}
+2e^{C_{m,I,B_*}N^{47/24}\sqrt{L_N}}
\right]\\
&\le C_{m,I,B_*}N^{47/24}\sqrt{L_N}.
\end{aligned}
\tag{20}
\]

This proves (1). Both spectral comparisons use isometric variational min--max, not operator monotonicity of the exponential. The unscreened bad summand is controlled by its actual Dirichlet kinetic floor, without a charged-Gibbs moment.

The immediate actual-law corollary from the preceding theorem also holds at this concrete threshold. Let \(p_E\) be a probability law, and let \(q_E\) be a realizing adjoint degree, zero for the trivial carrier, with \(\sum_Ep_Eq_E^2\le C_qN^2\). For any fixed \(B\ge1\), split at \(q_E=BN\). The arbitrary-degree ambient estimate is still
\([\log(Z_E^{\mathcal D_N}/Z_s)]_+\le C_{m,I}N^2+q_E\log d\);
it is independent of the shape of the Dirichlet region. Equation (1) on the head and the second-moment tail bounds imply

\[
\begin{gathered}
\frac1{N^2}\sum_Ep_E
\left[\log\frac{Z_E^{\mathcal D_N}(\beta)}{Z_s(\beta)}\right]_+
\le C_{m,I,B}N^{-1/24}\sqrt{L_N}
+\frac{C_{m,I}C_q}{B^2}
+\frac{C_q\log d}{BN},\\
\lim_{N\to\infty}\frac1{N^2}\sum_Ep_E
\left[\log\frac{Z_E^{\mathcal D_N}(\beta)}{Z_s(\beta)}\right]_+=0 .
\end{gathered}
\tag{21}
\]

First take \(N\to\infty\) at fixed \(B\), then \(B\to\infty\). Uniformity on \(I\) follows from a uniform second moment. The [actual deleted-corner charge moment and adjoint realization](../work/screening-control.md#charge-length) supply this hypothesis for any fixed number of deleted colors after relabeling the corner rank. This retains the actual charge law.

## Scope

The theorem proves an original full-fermion charged heat comparison on the actual shrinking-threshold region \(\lambda_2>N^{-1/2}\), at unchanged mass and the same final temperature. Every inverse-gap occurrence in the geometry, spectral cutoff, frame, and ancillary construction has been accounted for. Equation (21) controls its weighted heat defect under the established actual charge second moment, without a hard degree cutoff.

Neither result asserts that the actual Gibbs or corner state has appreciable weight in this region. Configurations with \(\lambda_2\le N^{-1/2}\), localization of actual states into \(\mathcal D_N\), and the remaining leading rank defect are still uncontrolled. This source makes no extension to another shrinking threshold and proves no prescribed planar limit, mass-removal limit, low-temperature exponent, or numerical coefficient.
