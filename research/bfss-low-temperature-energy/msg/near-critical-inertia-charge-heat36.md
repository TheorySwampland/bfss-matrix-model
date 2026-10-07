# Charged heat comparison near the critical inertia scale

The whole charged comparisons reach an explicit polylogarithmic distance above the critical scale \(N^{-1}\). For \(f(N)=N^{o(1)}\), the ordinary Dirichlet region \(\lambda_4(\mathcal I_X)>f(N)/N\) has logarithmic heat cost \(o(N^2)\) when \(f(N)/\log^8(100N)\to\infty\). The larger region \(\lambda_5(\mathcal I_X)>f(N)/N\) has the same conclusion when \(f(N)/\log^{16}(100N)\to\infty\). Both comparisons use the original full-singlet denominator and are uniform for adjoint degree \(O(N)\).

The proofs use three and four explicit threshold levels, respectively. The fourth level retains both the five-abelian-block case and the nonabelian \(\mathbb C\oplus M_2\) case. Every strong-gap factor, word logarithm, label energy, and ordinary form-domain passage is included. No varying exponent is substituted into a theorem whose constants depend on that exponent.

## Statement

Fix \(m,B_*>0\) and \(I=[\beta_-,\beta_+]\Subset(0,\infty)\). Retain the prescribed Hamiltonian \(H_{N,m}=T+V+M_m+F\), all nine traceless matrix coordinates, and the complete original fermion fiber \(\mathscr F_N\). Let \(d=N^2-1\), order the eigenvalues of \(\mathcal I_X=\sum_{J=1}^9\operatorname{ad}_{X_J}^2\) increasingly, and let \(E\subset\operatorname{ad}^{\otimes s}\) be irreducible, where \(1\le s\le B_*N\).

For an invariant open set \(\mathcal D\), write \(H_{E,m}^{\mathcal D}\) for the ordinary Dirichlet form of the original componentwise Hamiltonian on \([L^2(\mathcal D)\otimes\mathscr F_N\otimes E]^{SU(N)}\), and \(Z_E^{\mathcal D}\) for its heat trace. Write \(Z_s\) for the unrestricted original full-singlet trace. There is no additional carrier factor or division by \(\dim E\) in \(Z_E^{\mathcal D}\).

Let \(f(N)>0\) satisfy

\[
L=\log(100N),\qquad
\frac{\log f(N)}{\log N}\longrightarrow0,\qquad
r=\frac{f(N)}{L^8}\longrightarrow\infty,\qquad
\nu=r^{-1/30}.
\tag{1}
\]

Then, for sufficiently large \(N\),

\[
\boxed{\displaystyle
\sup_{\beta\in I}
\log\frac{Z_E^{\{\lambda_4>f(N)/N\}}(\beta)}{Z_s(\beta)}
\le C_{m,I,B_*}N^2r^{-1/30}.}
\tag{2}
\]

The constant is independent of the particular sequence \(f\); the threshold rank may depend on that sequence. The mass, rank, coupling, complete fermion fiber, and final inverse temperature are the same in the numerator and denominator. The trivial carrier follows directly from Dirichlet min--max.

In particular, for every fixed \(\delta>0\), the choice \(f(N)=L^{8+\delta}\) gives

\[
\sup_{\beta\in I}
\log\frac{Z_E^{\{\lambda_4>L^{8+\delta}/N\}}(\beta)}{Z_s(\beta)}
\le C_{m,I,B_*}N^2L^{-\delta/30}=o(N^2).
\tag{3}
\]

## Threshold schedule

Define four positive scales

\[
F_0=Lr^{1/15},\qquad
F_1=L^2r^{1/5},\qquad
F_2=L^4r^{7/15},\qquad
F_3=L^8r=f(N).
\tag{4}
\]

For \(j=1,2,3\), use the actual strong gap \(g_j=F_j/N\), the weak cutoff \(\varepsilon_j=F_{j-1}/N\), the concentration parameter \(K_j=A F_{j-1}\), the base gap \(G_j=g_j/2\), and the common frame gap \(\gamma_j=\varepsilon_j/4\). Here \(A\ge1\) is a fixed constant chosen below, depending only on \(m,I,B_*\). The elementary identities are

\[
\begin{gathered}
\frac{F_j}{F_{j-1}^2}=r^{1/15},\qquad
\frac{F_{j-1}}{\sqrt{F_j}}=\nu,\qquad
\sqrt{\frac L{F_0}}=\nu,\\
\frac{K_j\varepsilon_j}{g_j}=A\nu^2\longrightarrow0,\qquad
\frac{\varepsilon_j}{g_j}=\frac{F_{j-1}}{F_j}\longrightarrow0,\qquad
K_j=N^{o(1)}=o(N),\\
F_0\le F_1\le F_2\le F_3=N^{o(1)},\qquad
\nu^{-1}=N^{o(1)}.
\end{gathered}
\tag{5}
\]

All statements in (5) are eventual. A fixed numerical multiple of \(A\nu^2\) can therefore be made smaller than every fixed tubular or rounding margin appearing below. No constant is chosen as a function of \(N\).

For brevity in each level write \(E_0=F_{j-1}\), \(F_0'=F_j\), \(g=F_0'/N\), \(\varepsilon=E_0/N\), \(K=AE_0\), \(G=g/2\), and \(\gamma=\varepsilon/4\). The symbol \(E_0\) denotes a scalar scale and is unrelated to the carrier \(E\). The estimates below retain this pair of scales until the final substitution.

The original coercivity and degree bounds are

\[
H_{N,m}+B_N\ge T+V+\tfrac12M_m,\qquad
T=-\frac{\Delta_X}{2N},\qquad
M_m=\frac{Nm^2R_X^2}{2},\qquad
B_N=\frac{32d}{m^2},\qquad
\log\dim E\le s\log d.
\tag{6}
\]

Only coefficients of the nonnegative form \(H+B_N\) are enlarged in the comparisons.

## Spectral partition

On the whole domain \(\{\lambda_{j+1}>g\}\), partition at \(\lambda_j/\varepsilon\) and at the concentration of the first \(j\) inertia directions. For \(j=1\), this concentration is the operator norm \(M\) of a Hilbert--Schmidt unit lowest eigenvector. For \(j=2,3\), it is \(\mu=\min\{\|t\|_{\rm op}:t\in W_j,\ \|t\|_{\rm HS}=1\}\), where \(W_j\) is the spectral subspace of the first \(j\) eigenvalues. Thus the concentrated branch requires the stated lower bound for every unit weak direction.

The first cutoff is the same sine/cosine angle supported between one and two, applied to \(\lambda_j/\varepsilon\). The second is applied to \(\sqrt K M\) or \(\sqrt K\mu\). It is used only on \(\lambda_j<2\varepsilon\), where this spectral subspace is separated from the rest by \(g-2\varepsilon\). The resulting three invariant cutoffs have squared sum one. Their branches and original IMS cost satisfy

\[
\begin{gathered}
\mathcal D_{\rm high}\subset\{\lambda_j>\varepsilon\},\\
\mathcal D_{\rm bad}\subset
 \{\lambda_j<2\varepsilon,\ \mu_j<2/\sqrt K\},\qquad
\mathcal D_{\rm tube}\subset
 \{\lambda_j<2\varepsilon,\ \mu_j>1/\sqrt K\},\\
w_{\rm spec}:=\frac1{2N}\sum_a|\nabla\chi_a|^2
\le \frac{C}{N\varepsilon}+\frac{CK}{g},\qquad
\frac{w_{\rm spec}}{N^2}
\le C\left(\frac1{N^2E_0}+\frac{AE_0}{NF_0'}\right).
\end{gathered}
\tag{7}
\]

Here \(\mu_1=M\). The estimates are [one-weak (4)--(7)](shrinking-gap-charge-heat31.md#spectral-decomposition), [two-weak (10)--(15), (32)--(33)](two-weak-charge-heat33.md), and [three-weak (3)--(5), (29)--(30)](three-weak-charge-heat35.md). Their constants are numerical and independent of \(g,\varepsilon,K\) once \(K\varepsilon/g\) is below the stated fixed margins. The higher weak spaces may have internal eigenvalue crossings; the spectral projector and weak-gradient estimates do not select a differentiable eigenbasis.

For \(j=1\), the first Hardy line in the cited one-weak proof holds before the specialization \(h=c_0g/K\): on \(\lambda_1<2\varepsilon\), it gives \(T\ge81NK/(256\varepsilon)\). For \(j=2,3\), use the [rank-free weak-plane estimate, (38)--(39)](rank-free-weak-plane-hardy34.md), as assembled in the three-weak proof. A common lower bound is

\[
\begin{gathered}
T\ge\Lambda\quad\hbox{on }\mathcal D_{\rm bad},\\
\Lambda\ge c\frac{NK}{\varepsilon}
-C\frac K g\log^2(8K),\qquad
\frac{\Lambda}{N^2}
\ge cA-C\frac{AE_0\log^2(8AE_0)}{NF_0'}.
\end{gathered}
\tag{8}
\]

The subtraction can be omitted at \(j=1\). Since all scales are \(N^{o(1)}\), it is \(o(1)\) after division by \(N^2\). Retaining half this floor in (6) leaves the ambient oscillator \((T+M_m)/2\). Its heat trace is \((\dim E)2^{8d}[2\sinh(\beta m/4)]^{-9d}\). The original singlet Gaussian-vacuum trial gives \(Z_s(\beta)\ge e^{-C_{m,I}N^2}\). Consequently,

\[
\log\frac{Z_E^{\mathcal D_{\rm bad}}(\beta)}{Z_s(\beta)}
\le-\frac{\beta\Lambda}{2}+C_{m,I}N^2+s\log d
\le-c_I A N^2+C_{m,I}N^2+o(N^2).
\tag{9}
\]

Choose the fixed \(A\) large enough to make (9) at most \(-N^2\) for all three levels and all sufficiently large \(N\). This choice is compatible with (5): increasing a fixed \(A\) only increases the eventual threshold rank. A superquadratic bad floor is unnecessary.

The concentrated branch rounds into the canonical regular \((j+1)\)-block tube. The total rank outside the intrinsic largest block is at most \(C_jK\), where one may take \(C_1=32\), \(C_2=132\), \(C_3=532\). The base has commutant \(\mathbb C^{j+1}\) and actual gap \(\lambda_{j+1}(B)>G\). Its normal radius is \(O(\sqrt{K\varepsilon})=o(\sqrt G)\). These are exactly the gap-uniform rounding statements in the cited sources; every perturbation is controlled by \(K\varepsilon/g=A\nu^2\). Since \(C_jK=o(N)\), the largest block is unique, and the smaller blocks remain unordered. The global nearest-base tube theorem supplies one smooth inverse on this union, without a rank label.

## One-weak radial branch

At \(j=1\), the two-block rounding gives \(pq/N\le16K\) and

\[
|Y|^2\le128K\varepsilon,\qquad
a^2=64K\varepsilon,\qquad
\eta=\frac a{\sqrt g}=8\sqrt A\,\frac{E_0}{\sqrt{F_0'}},
\qquad
\gamma=\frac{\varepsilon}{4}.
\tag{10}
\]

Thus the concentrated branch is contained in the same canonical two-block union with \(|Y|<2a\). Its source and radially translated image have radius at most \(3a=o(\sqrt G)\), so they lie in the fixed injective cone of [one-weak (8)--(12)](shrinking-gap-charge-heat31.md#explicit-normal-geometry). This uses \(a^2/G=128A E_0^2/F_0'\to0\), not a fixed-exponent assertion.

Translate the single normal radius by \(a\) with the exact radial half-density and original normal Jacobian. The complete normal connection commutes with this map. The original kinetic estimate and actual target gap are

\[
\begin{gathered}
T[U_a\psi]\le
\left[1+C(a/\sqrt g+\eta)\right]T[\psi]
+C(1+\eta^{-1})\frac{NK}{g}\|\psi\|^2,\\
X_a=B+(|Y|+a)Y/|Y|,\qquad
\mathcal I_{X_a}>\frac{a^2}{32K}I=2\varepsilon I>2\gamma I.
\end{gathered}
\tag{11}
\]

Here \(X_a\) is the actual radially shifted tuple, while \(U_a\) is the half-density isometry on wavefunctions. All full-Fock and external-carrier components are retained.

The original quartic, mass, and Yukawa estimates in [one-weak (13)](shrinking-gap-charge-heat31.md#actual-target-and-hamiltonian) give the complete Hamiltonian allowance. Its relative coefficient, and its scalar contribution divided by \(N^2\), are bounded by

\[
C_{m,A}\left[
\frac{E_0}{\sqrt{F_0'}}
+\frac{E_0}{F_0'}+\frac1{\sqrt{F_0'}}
+\frac{E_0}{\sqrt N}+\frac{E_0}{N}
\right].
\tag{12}
\]

Indeed \(NK/(gN^2)=AE_0/F_0'\), \(NK/(g\eta N^2)=\sqrt A/(8\sqrt{F_0'})\), \(a=8\sqrt A E_0/\sqrt N\), and \(aN^{3/2}/N^2=8\sqrt A E_0/N\). The scalar shift incurred by enlarging \(H+B_N\) is included. The squared radius changes by \(2a|Y|+a^2\le5a^2=O_A(E_0^2/N)=o(1)\), which also pays the shell-label radius contribution below.

This verifies the actual arbitrary-cutoff one-weak step. In particular, the earlier choice \(h=c_0g/K\) is not retained: its Hardy, rounding, and IMS proofs only required that \(K h/g\) be smaller than a fixed numerical constant.

## Higher radial branch

At \(j=2,3\), use the complete three-block or four-block normal construction with the same \(G=g/2\). On a rank component with total smaller rank \(k\le C_jK\), translate each edge radius by

\[
a_k=2\sqrt{k\gamma}=\sqrt{k\varepsilon},\qquad
a_*\le\sqrt{C_jA}\,\frac{E_0}{\sqrt N},\qquad
\eta_k=\frac{a_k}{\sqrt G},\qquad
\eta_*\le\sqrt{2C_jA}\,\frac{E_0}{\sqrt{F_0'}}.
\tag{13}
\]

Use the established two-cutoff radial partition with \(R_k=2a_k\) at \(j=2\) and \(R_k=\sqrt6a_k\) at \(j=3\). The inner support has \(\rho<2R_k\). The outer support and radial IMS cost satisfy

\[
\begin{gathered}
\rho>R_k\ \Longrightarrow\ \lambda_j(\mathcal I_X)>\varepsilon,\\
w_{\rm rad}\le \frac C{N\varepsilon}=\frac C{E_0},\qquad
\frac{w_{\rm rad}}{N^2}\le\frac C{N^2E_0}.
\end{gathered}
\tag{14}
\]

These are [three-block (15), (20)](shrinking-third-gap-charge-heat35.md) and [four-block (6)](four-block-charge-heat35.md). The actual weak-graph bound is used at the original tuple. In particular the outer branch goes to the preceding *whole* threshold, not to an assumed regular subregion.

For both block counts, the inner source and image radii are \(O(a_*)=o(\sqrt G)\), since \(a_*^2/G\le2C_jA\nu^2\). The constants in this radius comparison depend only on the fixed number of edges. All tube margins, including the six-edge shift, hold eventually. The target has the actual first gap greater than \(2\gamma\).

For completeness, the inverse-gap occurrences in the full kinetic form are

\[
\begin{gathered}
\mathcal R=\operatorname{Tr}_{\mathfrak m}\Gamma^{-1}
\le\frac{2Nk}{G},\qquad
|V_J|\le C\frac{Nk}{G},\qquad
|\nabla^h\log J|^2\le C\frac{N^2k}{G},\\
T[U_k\psi]\le
\left[1+C\left(\frac{a_k}{\sqrt G}+\eta+
                    \frac{a_k^2}{G\eta}\right)\right]T[\psi]
+C\frac{Nk}{G}
 \left(1+\eta^{-1}+\frac{a_k^2}{G\eta}\right)\|\psi\|^2.
\end{gathered}
\tag{15}
\]

They are [three-block (11)--(13)](shrinking-third-gap-charge-heat35.md#gap-explicit-three-block-tube) and [four-block (9)--(14)](four-block-charge-heat35.md#parametric-six-edge-transfer). The complete orbit-cycle connection and its half-density amplitude are included in the last term of the relative coefficient; edge Hardy bounds give it without a tangent-dimension factor. With \(\eta=\eta_k\), the normalized scalar cost is bounded by
\(C_A[E_0/F_0'+(F_0')^{-1/2}]\), and the relative coefficient by \(C_AE_0/\sqrt{F_0'}\).

The actual displacement has norm at most \(\sqrt6a_k\). The original multiplication bounds in [four-block (15)--(16)](four-block-charge-heat35.md#original-hamiltonian-cost) therefore add only \(C_{m,A}E_0/\sqrt N\) to the relative coefficient and \(C_{m,A}E_0/N\) to the normalized Yukawa allowance. Hence (12) also bounds these higher inner branches. Their squared radius changes by \(O(a_k^2)\le C_A E_0^2/N=o(1)\). No block spectrum, radial cap, or fermion subspace has been discarded.

The maps preserve the base and are symmetric under permutations of the smaller blocks. The rank \(k\) and the parameter \(a_k\) are locally constant on each regular component. Components have disjoint images, so their maps combine into one isometry without a rank-type label.

## Full carrier and label

On an actual first gap greater than \(2\gamma\), apply the complete carrier frame at \(\gamma\). The cap-free operator row and global shell construction of [four-block (18)--(22)](four-block-charge-heat35.md#common-frame-and-heat) give

\[
\begin{gathered}
\mathcal W_E^*\mathcal W_E=I_E,\qquad
Q_{\mathcal W_E}\le C_{B_*}\frac{N^2L}{\gamma}I_E,\\
\log d_\ell\le C_{B_*}N[L+\log(1+\gamma^{-1})+\ell],\\
\sum_{\ell\ge0}d_\ell e^{-u e_\ell}\le1
\quad(u\ge\beta_-/2),\\
\sum_{\ell\ge0}\chi_\ell(R_X)^2e_\ell
\le C_{I,B_*}\{N[L+\log(1+\gamma^{-1})]+R_X^2\}.
\end{gathered}
\tag{16}
\]

The shell index is \(\ell\ge0\), with caps \(R_\ell=4\sqrt{N2^{\ell+2}}\). Since \(\gamma=E_0/(4N)\), \(E_0\ge1\), and \(E_0=N^{o(1)}\), every sampling parameter has \(\log P_{R_\ell}\le C(L+\ell)\). Thus \(\log(1+\gamma^{-1})=O(L)\), uniformly for this schedule. The word derivative row in (16) contains exactly the displayed \(L\); there is no further \(\log E_0\) or inverse-gap logarithm in that row. The label logarithm is fully retained in (16).

The original mass coercivity pays \(R_X^2\) by a relative \(C/N\) term and a scalar \(CN L\) term. The radial radius changes already checked above are bounded and contribute less. On any inner branch, Young's inequality with

\[
\epsilon_{\rm f}=\sqrt{L/E_0}\le1
\tag{17}
\]

gives normalized carrier cost

\[
\epsilon_{\rm f}
+C(1+\epsilon_{\rm f}^{-1})\frac{L}{E_0}
+C\frac L N
\le C\left(\sqrt{\frac L{E_0}}+\frac L N\right).
\tag{18}
\]

The same direct frame gives the high branch at \(j=1\), whose actual gap is greater than \(\varepsilon\). All fermion directions, tensor-degree contributions, and the total carrier Casimir remain inside the operator row of (16). Its label heat sum is at most one, rather than an unpriced multiplicity.

Combining (12), (15), and (18) gives an isometry into the original full-singlet ancillary sum with
\(\mathbb H_{\rm out}\le(1+\alpha)H_{E,m}^{\rm source}+A_{\rm err}\) in quadratic-form notation, where

\[
\begin{gathered}
\alpha N^2+A_{\rm err}\le C_{m,I,A,B_*}N^2\mathfrak e(E_0,F_0'),\\
\mathfrak e(E_0,F_0')=
\frac{E_0}{\sqrt{F_0'}}
+\frac{E_0}{F_0'}+\frac1{\sqrt{F_0'}}
+\frac{E_0}{\sqrt N}+\frac{E_0}{N}
+\sqrt{\frac L{E_0}}+\frac L N,\qquad
\alpha\longrightarrow0 .
\end{gathered}
\tag{19}
\]

This form notation means \(\mathbb H_{\rm out}[\mathscr V\psi]\le(1+\alpha)H_{E,m}^{\rm source}[\psi]+A_{\rm err}\|\psi\|^2\). It does not identify the source and target operators on one Hilbert space.

For \(u=\beta/(1+\alpha)\ge\beta_-/2\), min--max and (16) yield
\(Z_E^{\rm source}(\beta)\le e^{uA_{\rm err}}Z_s(u)\). The original full-singlet energy bound on \([\beta_-/2,\beta_+]\) gives
\(\log Z_s(u)-\log Z_s(\beta)\le C_{m,I}(\beta-u)N^2\).
Therefore the logarithmic heat cost of every inner branch is at most
\(C_{m,I,A,B_*}N^2\mathfrak e(E_0,F_0')\), at the same final \(\beta\).

## Assembly and domain

For the schedule (4), every inner budget satisfies

\[
\begin{gathered}
\mathfrak e(F_{j-1},F_j)\le C_A\nu,\\
\frac{F_{j-1}}{\sqrt{F_j}}=\nu,\qquad
\sqrt{\frac L{F_{j-1}}}\le\nu,\qquad
F_j^{-1/2}\le\nu,\\
\frac{F_{j-1}}{\sqrt N}+\frac L N=o(\nu),\qquad
\frac{w_{\rm spec}+w_{\rm rad}}{N^2}=o(\nu).
\end{gathered}
\tag{20}
\]

The remaining term \(F_{j-1}/F_j=\nu/\sqrt{F_j}\) is smaller than \(\nu\). The polynomially small errors in (20) are \(o(\nu)\) because \(f\) and \(\nu^{-1}\) are both \(N^{o(1)}\).

Let \(\mathcal D_j=\{\lambda_{j+1}>F_j/N\}\) for \(j=0,1,2,3\), where \(\mathcal D_0=\{\lambda_1>F_0/N\}\). The direct frame gives
\(\log(Z_E^{\mathcal D_0}/Z_s)\le C N^2\nu\).
At level \(j\ge1\), the high branch is contained in \(\mathcal D_{j-1}\); at \(j=2,3\), the tube outer branch is also contained in \(\mathcal D_{j-1}\). The inner branch has the cost (19)--(20), and the bad branch has cost at most \(-N^2\).

Exact IMS and variational min--max thus give, with at most four branches at each level,

\[
\begin{gathered}
R_0\le C N^2\nu,\qquad
R_j\le \beta_+(w_{\rm spec}+w_{\rm rad})
+\log\!\left[e^{-N^2}
+2e^{R_{j-1}}+e^{C N^2\nu}\right],\\
R_j:=\sup_{\beta\in I}
\log\frac{Z_E^{\mathcal D_j}(\beta)}{Z_s(\beta)},\qquad
R_j\le C_{m,I,B_*}N^2\nu\quad(0\le j\le3).
\end{gathered}
\tag{21}
\]

At \(j=1\), the unused second copy of the preceding threshold only enlarges the upper bound. The radial IMS cost is set to zero there. Fixed branch counts add only a bounded logarithm, and there are only three recursion levels. Equation (21) proves (2).

Every comparison uses ordinary Dirichlet forms at its fixed rank. Positive cutoff truncations \((\chi-\zeta)_+\), followed by compact source approximation, put the spectral and radial cutoff products in the stated branch domains. The original componentwise matrix-valued Hamiltonian has the common form domain supplied by (6), so the signed Yukawa term is controlled in all these passages.

Each omitted normal edge origin has real codimension \(16n_in_j>2\), hence zero \(H^1\) capacity at that fixed rank. The exact radial half-density has zero trace at its translated inner boundary; edgewise Hardy and the complete row estimate (15) extend the maps to the full source Dirichlet kinetic form. Compact-base exhaustion, gauge averaging, locally finite shells, and ambient zero extension give the original full-singlet target form. No uniform capacity or boundary regularity constant is used. The only estimates needed uniformly in rank are the explicit form bounds above.

The canonical components have no rank derivative or rank-count heat factor. All cutoff maps and radial maps intertwine the original gauge action. In particular, no angular positivity of the fermionic heat kernel, no replacement charged Gibbs state, and no configuration probability assumption enters (21).

## Actual charge law

Let \(p_E\) be any probability law on carriers with realizing adjoint degrees \(q_E\), where \(q_E=0\) for the trivial carrier, and suppose
\(\sum_Ep_Eq_E^2\le C_qN^2\).
The ambient oscillator comparison and original singlet trial, independently of the Dirichlet domain, imply
\([\log(Z_E^{\mathcal D_3}/Z_s)]_+\le C_{m,I}N^2+q_E\log d\).
For fixed \(B\ge1\), split at \(q_E=BN\) and apply (2) on the head. Then

\[
\begin{gathered}
\frac1{N^2}\sum_Ep_E
\left[\log\frac{Z_E^{\{\lambda_4>f(N)/N\}}(\beta)}{Z_s(\beta)}\right]_+
\le C_{m,I,B}\nu+\frac{C_{m,I}C_q}{B^2}
+\frac{C_q\log d}{BN},\\
\lim_{N\to\infty}\frac1{N^2}\sum_Ep_E
\left[\log\frac{Z_E^{\{\lambda_4>f(N)/N\}}(\beta)}{Z_s(\beta)}\right]_+=0 .
\end{gathered}
\tag{22}
\]

Take \(N\to\infty\) at fixed \(B\), followed by \(B\to\infty\). Uniform second moments give uniformity on \(I\). The [actual corner charge-length estimate and adjoint realization, (10)--(13)](../work/screening-control.md#charge-length) provide this hypothesis after a fixed number of color deletions and relabeling the corner rank. The actual charge law is retained without a hard degree cutoff.

## Fifth-gap extension

The fourth weak direction permits a nonabelian small block. The same comparison extends through that case using the reviewed mixed-type physical transport. Retain the mass, temperature interval, complete fermion fiber, and irreducible carrier assumptions above. In this section assume instead that \(f(N)=N^{o(1)}\), set \(r_5=f(N)/L^{16}\to\infty\), and put \(\nu_5=r_5^{-1/62}\). Then

\[
\boxed{\displaystyle
\sup_{\beta\in I}
\log\frac{Z_E^{\{\lambda_5>f(N)/N\}}(\beta)}{Z_s(\beta)}
\le C_{m,I,B_*}N^2r_5^{-1/62}=o(N^2).}
\tag{23}
\]

The constant is independent of the sequence \(f\), with an eventual rank allowed to depend on it. In particular \(f=L^{16+\delta}\), for any fixed \(\delta>0\), gives the allowance \(C_{m,I,B_*}N^2L^{-\delta/62}\). Equation (23) supplements (2); it does not replace the sharper \(L^8\) margin for the fourth-gap region.

Use four levels, with the following local notation for this extension:

\[
\begin{gathered}
F_j=L^{2^j}\nu_5^{-(2^{j+2}-2)}
\quad(0\le j\le4),\qquad F_4=f(N),\\
(F_0,F_1,F_2,F_3,F_4)
=(Lr_5^{1/31},L^2r_5^{3/31},L^4r_5^{7/31},
  L^8r_5^{15/31},L^{16}r_5),\\
\frac{F_j}{F_{j-1}^2}=\nu_5^{-2},\qquad
\frac{F_{j-1}}{\sqrt{F_j}}=\nu_5,\qquad
\sqrt{\frac L{F_0}}=\nu_5,\\
g=\frac{F_4}{N},\qquad \varepsilon=\frac{F_3}{N},\qquad
K=AF_3,\qquad G=\frac g2,\qquad Q=2132K,\qquad
\gamma=\frac{\varepsilon}{4}.
\end{gathered}
\tag{24}
\]

The constant \(A\) is again sufficiently large but fixed. Every \(F_j\), \(K\), \(Q\), and \(\nu_5^{-1}\) is \(N^{o(1)}\). In particular \(Q<N/2\), \(N\ge32768K\), and every fixed multiple of \(K\varepsilon/g=A\nu_5^2\) tends to zero.

On \(\{\lambda_5>g,\lambda_4<2\varepsilon\}\), let \(\mu\) be the minimum operator norm over the Hilbert--Schmidt unit sphere of the entire four-dimensional weak spectral space. The same three physical cutoffs as in (7) split high, diffuse, and concentrated branches. The [rank-free soft angular theorem (23), (26), (38)](rank-free-weak-plane-hardy34.md) gives, at weak dimension four,

\[
\begin{gathered}
a_4=\frac{|S^2|}{|S^3|\,3\cdot4}=\frac1{6\pi},
\qquad s_{4,K}=\log(6\pi K^{3/2}),\\
T\ge\Lambda_4:=
\frac{NK}{10\varepsilon}-\frac{20K}{g}s_{4,K}^2
\quad\hbox{on }\{\lambda_4<2\varepsilon,\ \mu<2/\sqrt K\},\\
\frac{\Lambda_4}{N^2}
=\frac A{10}-\frac{20AF_3s_{4,AF_3}^2}{NF_4}
=\frac A{10}-o(1),\\
w_{\rm spec}\le\frac{32}{N\varepsilon}+\frac{8K}{g},
\qquad
w_{\rm spec}/N^2=o(\nu_5).
\end{gathered}
\tag{25}
\]

Since \(K\ge1\), the logarithm in (25) exceeds one, so it equals the soft-weight parameter defined with a maximum in the source. Choose \(A\) so the same ambient oscillator argument as in (9) bounds the bad-branch logarithmic ratio by \(-N^2\). The high branch is contained in the whole region \(\{\lambda_4>F_3/N\}\). The sphere contributes no physical trace or selected angular label.

For the concentrated branch, apply [four-weak rounding (41)--(42)](four-weak-small-sector-rounding36.md#nearest-endpoint-of-the-final-type) with weak energy \(2\varepsilon\). Its hypotheses \(2K\varepsilon/g\le2^{-100}\) and \(N\ge32768K\) hold eventually. It supplies

\[
\begin{gathered}
X=B+Y,\qquad
\operatorname{Comm}(B)\simeq\mathbb C^5
\quad\hbox{or}\quad\mathbb C\oplus M_2(\mathbb C),\\
\lambda_5(\mathcal I_B)>G,\qquad
2\le q\le Q,\qquad N-q>N/2,\qquad
|Y|^2\le134576K\varepsilon,\\
\mathbb E_{\mathcal A_B^c}(Y_I)=0\quad\hbox{for every }I,
\qquad \sum_I[B_I,Y_I]=0.
\end{gathered}
\tag{26}
\]

Here \(q\) is the total smaller rank in the abelian case, and the size \(2d_{\rm c}\) of the multiplicity-two child in the nonabelian case. The child rank \(d_{\rm c}\) is distinct from the ambient color dimension \(d=N^2-1\). The algebra \(\mathcal A_B\) is the full commutant and \(\mathcal A_B^c\) its matrix commutant, so the conditional expectation condition describes true normality to the fixed representation type. It does not force the internal nonabelian normal component to vanish.

The [nonabelian canonical tube and separation theorem](nonabelian-normal-tube36.md), together with the ordinary abelian normal-tube theorem, applies at the common radius \(r_0=2^{-20}\sqrt G\). The normal vector in (26) has radius \(o(\sqrt G)\), hence eventually lies in this tube. The base is then uniquely determined in the appropriate entire closed type locus. The abelian and nonabelian tubes are disjoint at this common radius. Consequently the concentrated branch lies in one canonical open union \(\Omega\), with intrinsic rank/type components and smooth equivariant base and normal maps.

For each component set

\[
\begin{gathered}
a_q=\sqrt{8q\gamma}=\sqrt{2q\varepsilon},\qquad
R_q=2a_q=\sqrt{8q\varepsilon},\qquad
a_*=\sqrt{2Q\varepsilon}
=\sqrt{4264A}\,\frac{F_3}{\sqrt N},\\
\frac{a_*}{\sqrt G}=\sqrt{8528A}\,\nu_5\longrightarrow0,\qquad
(4+\sqrt{10})a_*<2r_0,\qquad
\sqrt{10}a_*<1,\\
\lambda_4(\mathcal I_{B+Y})\ge\frac{|Y|^2}{8q},\qquad
|Y|>R_q\ \Longrightarrow\ \lambda_4(\mathcal I_{B+Y})>\varepsilon .
\end{gathered}
\tag{27}
\]

The last line holds in both types by the actual weak-form estimate of the [mixed physical transfer (28), (35)](nonabelian-matrix-radial-transfer36.md). It is not a statement about the base inertia alone. Partition at \(|Y|/R_q\) with two scalar angle cutoffs, and put \(\Omega_{\rm in}=\Omega\cap\{|Y|<4a_q\}\), \(\Omega_{\rm out}=\Omega\cap\{|Y|>R_q\}\). Positive cutoff truncation puts the respective products in these ordinary Dirichlet branch domains. The outer domain lies in \(\{\lambda_4>\varepsilon\}\), and the radial IMS multiplier is at most \(C/(N\varepsilon)\).

In the abelian type translate all ten edge radii by \(a_q\). In the nonabelian type translate the cross radius by \(a_q\) and all three singular values of the internal \((8d_{\rm c}^2+1)\times3\) real normal matrix by \(a_q\). The latter is the intrinsic Gram-polar map, not a choice of singular-vector frame. Its matrix Hardy estimate, flat kinetic contraction, and complete moving connection are included in the [physical parametric input (29)--(44)](nonabelian-matrix-radial-transfer36.md). Both maps preserve true normality, have displacement at most \(\sqrt{10}a_q\), and put the actual target in \(\{\lambda_1>2\gamma\}\).

Here is the full budget from that input, with strong gap \(G\), cap \(Q\), common target gap \(\gamma\), inner radius ratio \(4\), and any \(0<\xi\le1\):

\[
\begin{gathered}
\delta_*=a_*(1+G^{-1/2}),\qquad
\alpha\le C_{m,I,B_*}(\delta_*+\xi+N^{-1}),\\
\mathbb H_{\rm out}[\mathscr V\psi]
\le(1+\alpha)H_{E,m}^{\Omega_{\rm in}}[\psi]
+A_{\rm err}\|\psi\|^2,\\
A_{\rm err}\le C_{m,I,B_*}\left[
(\delta_*+\xi)N^2+\frac{NQ}{G}
+\frac{N\sqrt Q}{\sqrt{8\gamma G}}
+(1+\xi^{-1})\frac{NL}{\gamma}
+N\{L+\log(1+\gamma^{-1})\}+a_*N^{3/2}
\right].
\end{gathered}
\tag{28}
\]

All inverse-gap terms are displayed. The original full-Fock Yukawa allowance is the last term. The complete horizontal Jacobian and connection costs are the second and third scalar terms together with the relative \(\delta_*\); their constants are independent of \(G,Q,\gamma,N\). The frame includes all of the irreducible carrier and the complete ancillary heat sum.

Choose \(\xi=\sqrt{L/F_3}\). Then

\[
\begin{gathered}
\delta_*=O_A(\nu_5+F_3/\sqrt N)=O_A(\nu_5),\qquad
\xi\le\nu_5,\\
\frac1{N^2}\left[\frac{NQ}{G}
+\frac{N\sqrt Q}{\sqrt{8\gamma G}}\right]
=O_A\left(\frac{F_3}{F_4}+\frac1{\sqrt{F_4}}\right)
=O_A(\nu_5),\\
\frac{(1+\xi^{-1})NL}{\gamma N^2}
=O\!\left(\sqrt{\frac L{F_3}}\right),\qquad
\frac{N[L+\log(1+\gamma^{-1})]+a_*N^{3/2}}{N^2}
=O_A\left(\frac L N+\frac{F_3}{N}\right)=o(\nu_5),\\
\alpha N^2+A_{\rm err}\le C_{m,I,B_*}N^2\nu_5.
\end{gathered}
\tag{29}
\]

In the frame term, the smaller \(L/F_3\) summand has been absorbed because \(\xi\le1\). The shell logarithm is \(O(L)\), since \(\gamma^{-1}=4N/F_3\le4N\) eventually. The squared-radius change is \(O(a_q^2)\), hence \(O_A(F_3^2/N)=o(1)\), so it introduces no additional shell cost. The same original-temperature restoration used after (19) therefore gives inner logarithmic ratio at most \(C_{m,I,B_*}N^2\nu_5\).

There is an exact match to the already proved whole fourth-gap theorem. Apply (2) with \(f_{\rm old}=F_3=L^8r_5^{15/31}\). Its old normalized parameter is \(r_{\rm old}=r_5^{15/31}\), so

\[
r_{\rm old}^{-1/30}=r_5^{-1/62}=\nu_5,\qquad
\sup_{\beta\in I}
\log\frac{Z_E^{\{\lambda_4>F_3/N\}}(\beta)}{Z_s(\beta)}
\le C_{m,I,B_*}N^2\nu_5.
\tag{30}
\]

Its internal three thresholds are exactly \(F_0,F_1,F_2\) from (24). Thus (30) applies to both the high branch and the tube outer branch, without a new logarithm or a gap-dependent constant.

Exact IMS, ordinary zero extension, and min--max now give

\[
\begin{gathered}
w_{\rm rad}\le\frac{C}{N\varepsilon},\qquad
w_{\rm spec}+w_{\rm rad}=o(N^2\nu_5),\\
\log\frac{Z_E^{\{\lambda_5>g\}}(\beta)}{Z_s(\beta)}
\le\beta_+(w_{\rm spec}+w_{\rm rad})
+\log\!\left[e^{-N^2}+3e^{C_{m,I,B_*}N^2\nu_5}\right]
\le C_{m,I,B_*}N^2\nu_5 .
\end{gathered}
\tag{31}
\]

This proves (23). The canonical union and its base-preserving maps have disjoint images within their respective small cones; the type-separation theorem also separates the two types. The local parameters \(q,a_q,R_q\) therefore have no rank or type derivative, and no rank/type heat label is introduced.

The extra nonabelian domain passage is part of the reviewed physical input and can be checked directly. Its internal row dimension is \(8d_{\rm c}^2+1\ge9\), so the deficient-matrix locus has codimension at least seven and zero local \(H^1\) capacity. The cross origin has normal dimension \(16(N-q)q\ge32\). Positive singular-value collisions are retained because Gram square roots are smooth there. The product half-density has ordinary zero trace at its translated boundaries, and its full normal kinetic estimate extends by fixed-rank closure. Gauge averaging, compact-base exhaustion, and locally finite shells give the same original target form as before. The weak-form normalization uses the child size \(q\); the physical kinetic coefficient remains \(1/(2N)\).

Finally, under the actual degree-second-moment hypothesis of (22), the same head/tail argument yields

\[
\begin{gathered}
\frac1{N^2}\sum_Ep_E
\left[\log\frac{Z_E^{\{\lambda_5>f(N)/N\}}(\beta)}{Z_s(\beta)}\right]_+
\le C_{m,I,B}\nu_5+\frac{C_{m,I}C_q}{B^2}
+\frac{C_q\log d}{BN},\\
\lim_{N\to\infty}\frac1{N^2}\sum_Ep_E
\left[\log\frac{Z_E^{\{\lambda_5>f(N)/N\}}(\beta)}{Z_s(\beta)}\right]_+=0 .
\end{gathered}
\tag{32}
\]

The rank-first and degree-budget-second order is unchanged. This comparison still requires the indicated fifth-gap restriction and asserts no actual Gibbs probability for that configuration region.

## Scope

Equations (2) and (23) prove whole Dirichlet charged-to-singlet comparisons at \(\lambda_4>f(N)/N\) and \(\lambda_5>f(N)/N\), with sufficient margins \(f/\log^8(100N)\to\infty\) and \(f/\log^{16}(100N)\to\infty\), respectively. Neither logarithmic power is asserted to be optimal.

The [actual Gaussian-bridge Gibbs localization](gaussian-bridge-gibbs-localization33.md) gives an \(O(1)\) relative Dirichlet cost at a first gap \(a/N\), with a fixed constant \(a>0\). It does not yet localize the full charged Gibbs trace to either growing-gap region proved here. In its existing kinetic-cutoff estimate, a fixed bad-probability bound requires cutoff \(\Lambda\gtrsim N^2\), while a Gaussian gap of order \(f/N\) requires heat time \(\tau\gtrsim f/N\); its factor \(\exp(-6N+2\tau\Lambda)\) therefore supplies no such conclusion when \(f\to\infty\). This is a limitation of that estimate, not an impossibility statement about the actual Gibbs measure or another localization method.

No unrestricted growing-charge comparison, full fixed-deletion defect estimate, complete-sequence planar limit, mass-removal limit, or prescribed low-temperature coefficient is claimed here.

## Verification

Lacia and the existing heat-insertion collaborator developed and independently checked the explicit schedules. The first 22 displays and their complete prose passed separate author and sole-reviewer reads, including the arbitrary-cutoff one-weak step, all three normalized budgets, and the full logarithmic dependence. The parent also read that complete source. The fifth-gap extension was assembled only after the complete mixed physical input, including every parameter in its inner budget, passed its author, parent, and sole-reviewer full reads. The four-level schedule, weak-dimension-four Hardy constant, and exact match to the preserved fourth-gap theorem were independently checked before assembly. Lacia and the same sole reviewer then freshly read every paragraph and all 32 displays of the extended source; the parent read every new display, appended paragraph, and amended framing. The complete audit is recorded in [the review](near-critical-inertia-charge-heat-review36.md).
