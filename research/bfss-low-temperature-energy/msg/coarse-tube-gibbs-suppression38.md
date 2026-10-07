# Actual Gibbs suppression of the coarse tube union

The actual unrestricted charged Gibbs state assigns vanishing weight to a deep union of strong coarse normal tubes, simultaneously over every small rank below half the total rank. The small block may have any internal spectrum or commutant. A capped radial displacement retains the centrifugal decrease at every rank, and a coherent two-branch channel pays only a constant entropy loss. No weak spectral projector, fixed weak dimension, or operator-norm concentration cutoff enters this theorem.

The complete [entry](../ENTRY.md) and [prescribed problem](../input/problem.md) were reread. The proof uses the original scalar mass, complete fermion fiber, signed Yukawa interaction, and ordinary charged multiplicity trace. The geometric and physical input is the complete [coarse normal-tube theorem](coarse-block-normal-transfer37.md); the actual positive energy moment is [the growing-charge Gibbs bound, (22)](growing-charge-gibbs-energy30.md).

## Statement

Fix \(m,B>0\) and \(I=[\beta_-,\beta_+]\Subset(0,\infty)\). Let \(N\ge3\), let \(E\subset\operatorname{ad}^{\otimes s}\) be irreducible with \(0\le s\le BN\), and retain

\[
\begin{gathered}
d=N^2-1,\qquad \mathscr F_N=\Lambda^*(\mathbb C^8\otimes\mathfrak{sl}_N),\qquad
\mathcal H_E=[L^2(\mathbb R^{9d})\otimes\mathscr F_N\otimes E]^{SU(N)},\\
H_E=(T+V+M_m+\mathcal F)|_{\mathcal H_E},\qquad
T=-\frac{\Delta_X}{2N},\qquad M_m=\frac{Nm^2R_X^2}{2},\\
R_X^2=\sum_{J=1}^9\operatorname{Tr}X_J^2,\qquad
\rho_E=\frac{e^{-\beta H_E}}{\operatorname{Tr}_{\mathcal H_E}e^{-\beta H_E}},\qquad \beta\in I.
\end{gathered}
\tag{1}
\]

There is no division by \(\dim E\). Choose \(e,F>0\), set \(G=F/(4N)\), and fix \(\delta=2^{-10}\). For \(1\le k<N/2\), put \(n=N-k\). Let \(\Gamma_{k,G}\) be the coarse base manifold from the geometric input: \(B=A_n\oplus D_k\), with the traceless inertia of \(A_n\) and the full cross inertia both greater than \(G\). Its unique coarse flag, full cross normal fiber, and gap function satisfy

\[
\begin{gathered}
q(B)=\min\left\{\sqrt{\lambda_{\min}(\mathcal I_{A_n}|_{\operatorname{Herm}_0(n)})},
\sqrt{\lambda_{\min}(\mathcal I_B|_{\rm cross})}\right\}>\sqrt G,\\
N_B\Gamma_{k,G}
=\{Y\text{ cross-block}:\ \sum_J[B_J,Y_J]=0\},\qquad
D_k^{\perp}:=\dim_{\mathbb R}N_B\Gamma_{k,G}=16nk,\\
\mathcal U_G=\bigsqcup_{1\le k<N/2}
\{X=B+Y:B\in\Gamma_{k,G},\ Y\in N_B\Gamma_{k,G},\ |Y|<\sqrt G/100\}.
\end{gathered}
\tag{2}
\]

The notation \(D_k^{\perp}\) denotes a dimension, not the small tuple \(D_k\). The normal parametrization in (2) is injective, with smooth gauge-equivariant inverse \(X\mapsto(B,Y)\). Its rank \(k(X)\) is locally constant. At fixed \(k\), \(B\) is the unique nearest point in the entire closed locus \(\mathcal R_k\) of tuples admitting a rank-\(k\) reducing projector. Different strong-base rank components are disjoint. No nearest-point assertion in the unrestricted union of all reducible loci is used.

Define the rank-dependent core radius and the selected position event by

\[
\begin{gathered}
R_k^2=\min\left\{\frac{ke}{N},\delta^2G\right\},\qquad
\mathcal T_{N,e,F}
=\{X\in\mathcal U_G:q(B)\ge2\sqrt G,\ |Y|\le R_{k(X)}\},\\
K_{N,e,F}(X)=\sqrt{k(X)}\,\mathbf1_{\mathcal T_{N,e,F}}(X),
\qquad K_{N,e,F}(X)=0\quad\text{outside }\mathcal T_{N,e,F}.
\end{gathered}
\tag{3}
\]

Thus the core's two base gaps are at least \(4G=F/N\). There are an absolute constant \(C_0\ge1\) and a constant \(C_{m,I,B}<\infty\) such that, whenever

\[
\boxed{\begin{gathered}
N\ge3,\qquad e\ge1,\qquad C_0e\le F\le4N,\\
\sup_{\substack{\beta\in I\\E\subset\operatorname{ad}^{\otimes s},\ s\le BN}}
\operatorname{Tr}\rho_E K_{N,e,F}
\le C_{m,I,B}\left[
\frac{e^{3/2}}{\sqrt F}+\frac{e^{3/2}}{\sqrt N}
+\frac1{N^2}+\frac{e}{FN^2}+\frac e{N^2}\right].
\end{gathered}}
\tag{4}
\]

The constant is independent of \(N,e,F,E,\beta\); \(\delta\) has been fixed once and for all. The absolute \(C_0\) is chosen below to absorb only the geometric scalar errors. In particular, if

\[
\begin{gathered}
e=e_N\longrightarrow\infty,\qquad 0<F_N\le4N,\qquad
\frac{e_N^3}{\min\{F_N,N\}}\longrightarrow0,\\
\Longrightarrow\qquad
\sup_{\beta,E}\operatorname{Tr}\rho_E K_{N,e_N,F_N}\longrightarrow0.
\end{gathered}
\tag{5}
\]

The quantitative hypotheses in (4) then hold eventually. This includes fixed \(0<G\le1\), with \(F=4NG\), as well as the earlier subpolynomial regime \(e,F=N^{o(1)}\), \(e\to\infty\), \(F/e^3\to\infty\). Since \(\sqrt k\ge1\), the same conclusion bounds the actual probability of the whole core union. There is no upper bound on the allowed \(k\) beyond \(k<N/2\), and no bound on the small block's weak dimension or commutant type.

## Actual moment

Original coercivity and the cited growing-charge theorem give

\[
\begin{gathered}
H_E+\frac{32(N^2-1)}{m^2}\ge T+V+\tfrac12M_m,\\
\operatorname{Tr}\rho_E(T+V+NR_X^2)\le C_{m,I,B}N^2.
\end{gathered}
\tag{6}
\]

These are actual unconditioned positive form means of (1). No nonnegativity of \(H_E\), conditioned transverse moment, or replacement reference state is assumed.

## Invariant cutoff

The function \(q\) is locally Lipschitz on each base. A tangent vector is an orthogonal sum of a block-diagonal tuple variation \(H\) and a cross orbit variation \(L_BZ\). The latter changes neither gap. Along \(H\), each square-root gap is a minimum singular value of a commutator row, whose perturbation has norm at most \(2|H|\). The minimum of these two Lipschitz functions therefore has intrinsic weak gradient at most two. In the normal-connection splitting, the derivative of the nearest-base projection is the inverse of \(I-S_Y\) on tangent vectors. The exact two-block bound \(\|S_Y\|\le2|Y|/\sqrt G\) gives

\[
\begin{gathered}
|\nabla_{\Gamma_{k,G}}q|\le2,\qquad
\|D\pi(X)\|\le(1-2|Y|/\sqrt G)^{-1},\\
r(X):=|Y|=\operatorname{dist}(X,\mathcal R_k),\qquad |\nabla r|\le1,\\
r<2R_k\le2\delta\sqrt G
\quad\Longrightarrow\quad
|\nabla(q\circ\pi)|\le4.
\end{gathered}
\tag{7}
\]

The distance gradient is interpreted almost everywhere, including the normal origin. Internal eigenvalue crossings are harmless for singular-value Lipschitz bounds. This argument differentiates neither an inertia weak-space projector nor a selected minimizing vector. It contains no base-norm factor.

Let \(\vartheta:[0,\infty)\to[0,\pi/2]\) be smooth, zero on \([0,1]\), equal to \(\pi/2\) on \([2,\infty)\), and with bounded derivative. On \(\mathcal U_G\), define

\[
\begin{gathered}
\theta_g=\vartheta(q(B)/\sqrt G),\qquad
\theta_r=\vartheta(r/R_k),\qquad
\chi=\sin\theta_g\cos\theta_r,\\
\chi=0\text{ outside }\mathcal U_G,\qquad
\chi=1\text{ on }\mathcal T_{N,e,F},\\
\Omega_k=\{X\in\mathcal U_G:k(X)=k,\ r<2R_k\},\qquad
\{\chi>0\}\subset\bigsqcup_k\Omega_k,\\
\frac1{2N}\left(|\nabla\theta_g|^2+|\nabla\theta_r|^2\right)
\le C\left[\frac1{NG}+\frac1{NR_k^2}\right]
\le w_N:=C_\delta\left[\frac1F+\frac1e\right]
\quad\text{on }\Omega_k.
\end{gathered}
\tag{8}
\]

The estimate is used only on the displayed deeper source, where (7) applies; outside it the radial factor makes \(\chi=0\). The cutoff vanishes at the base-gap boundary \(q=\sqrt G\) and well before the outer radius \(\sqrt G/100\). It extends by zero as a globally weakly Lipschitz function. Locally constant rank creates no interface derivative. The factor \(1/(NR_k^2)\) is at most \(1/(ke)+4/(\delta^2F)\), so the radial cap costs only \(C_\delta/F\).

Put \(w_k=k^{-1/2}\), \(f=\sqrt{w_k}\chi\) on the tube union, \(f=0\) outside, and \(b=\sqrt{1-f^2}\). Coefficient Cauchy--Schwarz gives the complete two-cutoff estimate

\[
\begin{gathered}
b^2+f^2=1,\qquad
|\nabla b|^2+|\nabla f|^2
=\frac{w_k|\nabla\chi|^2}{1-w_k\chi^2}
\le\frac{|\nabla\chi|^2}{1-\chi^2}
\le |\nabla\theta_g|^2+|\nabla\theta_r|^2,\\
0\le W_{b,f}:=\frac{|\nabla b|^2+|\nabla f|^2}{2N}\le w_N,
\qquad
0\le W_\chi:=\frac{|\nabla\chi|^2+|\nabla\sqrt{1-\chi^2}|^2}{2N}\le w_N.
\end{gathered}
\tag{9}
\]

Indeed, the sum of squares of the two coefficients in \(\nabla\chi\) is \(\cos^2\theta_g\cos^2\theta_r+\sin^2\theta_g\sin^2\theta_r\le1-\sin^2\theta_g\cos^2\theta_r\). The expressions at \(\chi=1\) are understood by the angle representation and weak continuation. In particular the \(k=1\) branch, where \(w_k=1\), is included. These bounds prove that \(b,f\) and the auxiliary complementary cutoff preserve the required form domains.

## Capped physical transport

For each rank set \(a_k=2R_k\). On the whole source \(\Omega_k\), including every cutoff transition, the source and translated radii obey

\[
\begin{gathered}
r<a_k,\qquad r'=r+a_k<2a_k=4R_k
\le4\delta\sqrt G=\frac{\sqrt G}{256}<\frac{\sqrt G}{128},\\
a_k^2\le\frac{4ke}{N},\qquad
a_k\le2\delta\sqrt G=\delta\sqrt{F/N}\le2\delta<1,\qquad
\eta_k:=\frac{a_k}{\sqrt G}\le2\delta<1.
\end{gathered}
\tag{10}
\]

Thus both source and image are inside the physical cone of the existing theorem at every allowed rank. The cap, rather than an upper bound on \(k\), ensures this property.

Translate the entire true normal radius by \(a_k\), restore the exact normal Jacobian \(J\), and extend by zero outside the image. The original physical half-density isometry is

\[
\begin{gathered}
(U_k\psi)(B+(r+a_k)\omega)
=\left(\frac r{r+a_k}\right)^{(D_k^{\perp}-1)/2}
\left(\frac{J(B,r\omega)}{J(B,(r+a_k)\omega)}\right)^{1/2}
\psi(B+r\omega),\\
u=J^{1/2}\psi,\qquad v=r^{(D_k^{\perp}-1)/2}u,\qquad
c_D=\frac{(D-1)(D-3)}4,\\
T_v[\mathcal U_ku]-T_v[u]
=-\frac1{2N}\int\left[r^{-2}-(r+a_k)^{-2}\right]
\left[|\nabla_\omega v|^2+c_{D_k^{\perp}}|v|^2\right]
\le-\mathcal G_k[u],\\
\mathcal G_k[u]\ge\frac{3(D_k^{\perp})^2}{128Na_k^2}\|\psi\|^2
\ge\frac32\frac{Nk^2}{a_k^2}\|\psi\|^2
\ge\frac38\frac{N^2k}{e}\|\psi\|^2.
\end{gathered}
\tag{11}
\]

The integrals retain induced base measure and normal sphere measure, and \(\mathcal G_k\) is exactly the scalar \(c_{D_k^\perp}|v|^2\) part of the displayed inverse-square integral. Here \(D_k^{\perp}=16nk\ge8Nk\), \(c_D\ge D^2/16\), and \(r<a_k\) gives \(r^{-2}-(r+a_k)^{-2}\ge3/(4a_k^2)\). No radial invariance of the physical state is assumed; its angular derivative gives additional nonnegative decrease.

The complete [physical estimate, (29)--(31)](coarse-block-normal-transfer37.md#original-hamiltonian), including the original horizontal metric, Jacobian drift, normal connection, and signed interaction, yields

\[
\begin{aligned}
H_E[U_k\psi]-H_E[\psi]
\le{}&-\mathcal G_k[u]
+C\left(\frac{a_k}{\sqrt G}+\eta_k\right)T[\psi]
+C_m a_k(V+NR_X^2)[\psi]\\
&+C_m a_kN^{3/2}\|\psi\|^2
+C(1+\eta_k^{-1})\frac{nk}{G}\|\psi\|^2.
\end{aligned}
\tag{12}
\]

Only the interaction allowances carry an \(m\)-dependent constant. The radial map commutes with the full orthogonal normal connection, because it acts on the complete single cross fiber by a scalar radial rule. The induced base density is unchanged. In particular, the negative vertical term in (11) retains coefficient one in (12).

The geometric scalar error can be absorbed uniformly in every rank. Its ratio to \(Nk^2/a_k^2\) is at most

\[
\begin{gathered}
C\left[\frac{a_k^2}{kG}+\frac{a_k}{k\sqrt G}\right]
\le C\left[\frac eF+\sqrt{\frac eF}\right],\\
F\ge C_0e\quad\Longrightarrow\quad
H_E[U_k\psi]-H_E[\psi]
\le-\frac3{16}\frac{N^2k}{e}\|\psi\|^2
+C\frac{a_k}{\sqrt G}T[\psi]
+C_m a_k\left[(V+NR_X^2)[\psi]+N^{3/2}\|\psi\|^2\right].
\end{gathered}
\tag{13}
\]

Choose the absolute \(C_0\) large enough that the geometric scalar term consumes at most half of the first lower bound for \(\mathcal G_k\) in terms of \(Nk^2/a_k^2\). This proves the displayed coefficient using (11). It absorbs no state-dependent kinetic or interaction expectation. The coefficients needed for those expectations satisfy

\[
w_k\frac{a_k}{\sqrt G}\le4\sqrt{\frac eF},\qquad
w_ka_k\le2\sqrt{\frac eN},\qquad
w_kk=\sqrt k.
\tag{14}
\]

The inequalities use \(a_k^2\le4ke/N\), even when the radial cap is active.

## Coherent channel

The fixed-rank canonical inverse and radial injectivity make \(U_k\) an isometry on the entire source \(\Omega_k\), including all small tuples and all their internal commutant types. Its images remain in the canonical cone and preserve their bases. Different rank components have disjoint images. Consequently the \(U_k\) assemble into one isometry \(U\) on the direct sum of source spaces. Extended by zero on the ambient orthogonal complement, \(U\) is a partial isometry that is isometric on the range of \(f\).

Define the actual trial state on the unchanged charged Hilbert space by

\[
\begin{gathered}
\sigma=b\rho_Eb+Uf\rho_EfU^*,\qquad \operatorname{Tr}\sigma=1,\\
S(\sigma)\ge S(\rho_E)-H(p_0,p_1)\ge S(\rho_E)-\log2,\qquad
p_0=\operatorname{Tr}\rho_Eb^2,\quad p_1=\operatorname{Tr}\rho_Ef^2.
\end{gathered}
\tag{15}
\]

For clarity, \(\psi\mapsto(b\psi,f\psi)\) is an isometry into two output slots, and applying \(U\) in the second slot preserves the nonzero spectrum. Pinching only these two slots gives block entropy \(H(p_0,p_1)+\sum_i p_iS(\tau_i)\ge S(\rho_E)\). Concavity after summing the slots proves (15). There is no pinching by rank, flag, or internal type. The channel preserves coherence between different ranks within its transported output. Orthogonality between a transported output and the unchanged output is unnecessary.

For quadratic estimates only, write \(\chi_k=\mathbf1_{\{k(X)=k\}}\chi\) and \(f_k=\sqrt{w_k}\chi_k\). Locality and the disjoint open supports permit sums of kinetic forms without measuring these rank labels. The auxiliary partition in (9) gives

\[
\begin{gathered}
\sum_k T[\chi_k\rho_E\chi_k]
=T[\chi\rho_E\chi]
\le\operatorname{Tr}\rho_ET+\operatorname{Tr}\rho_EW_\chi,\\
\sum_k (V+NR_X^2)[\chi_k\rho_E\chi_k]
\le\operatorname{Tr}\rho_E(V+NR_X^2),\qquad
\sum_k\operatorname{Tr}\rho_E\chi_k^2\le1,\\
T[f\rho_Ef]=\sum_k w_kT[\chi_k\rho_E\chi_k],\qquad
\operatorname{Tr}\rho_E\sqrt{k}\,\chi^2
=\sum_k\sqrt k\,\operatorname{Tr}\rho_E\chi_k^2,\\
\sum_k\frac{a_k}{\sqrt G}T[f_k\rho_Ef_k]
\le4\sqrt{\frac eF}
\left(\operatorname{Tr}\rho_ET+\operatorname{Tr}\rho_EW_\chi\right).
\end{gathered}
\tag{16}
\]

The expectation containing \(\sqrt k\) is defined to be zero outside the tube union. The last line uses \(w_ka_k/\sqrt G\) before taking a maximum; bounding \(a_k/\sqrt G\) first would lose the vanishing coefficient. Source and target form cross terms between different rank components vanish by locality and their disjoint supports, not by a replacement of the density with its block diagonal part.

## Actual Gibbs comparison

Exact IMS for \(b,f\), followed by (13), (14), (16), and the actual moments (6), gives

\[
\begin{aligned}
\operatorname{Tr}\sigma H_E-\operatorname{Tr}\rho_EH_E
&=\operatorname{Tr}\rho_EW_{b,f}
+\operatorname{Tr}H_E(Uf\rho_EfU^*-f\rho_Ef)\\
&\le-\frac3{16}\frac{N^2}{e}
\operatorname{Tr}\rho_E\sqrt{k}\,\chi^2
+C_{m,I,B}N^2\left[\sqrt{\frac eF}+\sqrt{\frac eN}\right]
+Cw_N.
\end{aligned}
\tag{17}
\]

The additional kinetic localization error carries the coefficient \(O(\sqrt{e/F})\), bounded by an absolute constant under (4), and is covered by \(Cw_N\). The weighted Yukawa scalar is at most \(2N\sqrt e\), also covered by the second positive allowance. The same original \(H_E\) appears in both traces.

Gibbs minimality and the entropy estimate now give

\[
\begin{gathered}
0\le\beta\bigl(\operatorname{Tr}\sigma H_E-\operatorname{Tr}\rho_EH_E\bigr)
-\bigl(S(\sigma)-S(\rho_E)\bigr),\\
\operatorname{Tr}\rho_E K_{N,e,F}
\le\operatorname{Tr}\rho_E\sqrt{k}\,\chi^2
\le C_{m,I,B}\left[
\frac{e^{3/2}}{\sqrt F}+\frac{e^{3/2}}{\sqrt N}
+\frac{ew_N}{N^2}+\frac{e\log2}{N^2}\right].
\end{gathered}
\tag{18}
\]

The lower inverse-temperature endpoint pays the entropy term. Inserting (8) proves (4). Every term tends to zero under (5). No growing rank-label entropy and no angular concentration error remain.

## Ordinary domain

The scalar functions \(f\) and \(\chi\) vanish at the base-gap and outer radial boundaries of their open sources. Truncating them to \((f-\zeta)_+\) and \((\chi-\zeta)_+\), approximating compactly inside the open source, and then letting \(\zeta\downarrow0\) gives the ordinary Dirichlet form products. Equations (7)--(9) provide form convergence. The ambient function \(b\) preserves the original form domain. Gauge averaging respects every cutoff and source.

At each fixed rank the normal origin has real codimension \(16nk>2\), hence zero local \(H^1\) capacity. Approximation away from it proves (11) first for compact smooth tests. The ordinary Hardy inequality and closure retain its inverse-square decrease, while the translated half-density has zero trace at its new inner boundary. The complete physical form estimate (12), compact-base exhaustion, and ambient zero extension put the images in the original Hamiltonian form domain. No physical state is required to vanish at the source normal origin.

The locally constant coarse rank introduces no interface derivative on the larger canonical tube. Internal degenerations of the small tuple introduce no boundary at all. Cross-rank coherence is legitimate because \(U\) is assembled before the density is formed; the rank sums in (16)--(17) merely evaluate local quadratic integrals. All maps act componentwise on the entire original fermion and external-carrier fiber and intertwine the gauge action.

Kinetic IMS and (6) give finite source form means, and (13) gives finite target means. At positive mass, the ambient oscillator lower bound gives finite entropy for these finite-energy states. Finite spectral approximation then justifies the entropy, form-trace, and Gibbs variational calculations, with the displayed uniform bounds retained in the limit.

## Coverage and scope

This is an actual unrestricted Gibbs estimate for the stated coarse tube union. It removes every fixed weak-dimension and small-commutant restriction from that union. The gap and deep-radius requirements remain substantive. In particular, the core has radius at most \(\delta\sqrt G\), smaller than the whole canonical radius \(\sqrt G/100\); no assertion assigns a vanishing probability to the remainder of that canonical tube.

Low inertia alone does not imply membership. For a direct deterministic check,

\[
\begin{gathered}
\|\mathcal I_X\|\le4R_X^2,\qquad
R_X<\tfrac12\sqrt{e/N}\quad\Longrightarrow\quad
\lambda_j(\mathcal I_X)<e/N\quad\text{for every }j,\\
X=B+Y\in\mathcal T_{N,e,F}\quad\Longrightarrow\quad
q(B)\le2|B|,\quad |B|\ge\sqrt G,\quad
R_X^2=|B|^2+|Y|^2\ge G.
\end{gathered}
\tag{19}
\]

Since \(F>e\) in the eventual range, the displayed low-inertia ball lies outside the core. Likewise, a fully commuting tuple belongs to every \(\mathcal R_k\). If it belonged to \(\mathcal U_G\), the fixed-rank nearest-point assertion would force \(Y=0\), \(B=X\). The large block has rank at least two when \(N\ge3\), so its commuting tuple has a nonzero traceless commuting direction, hence zero minimum traceless inertia, and cannot meet the large-gap condition. These are deterministic failures of coverage, not claims that the omitted sets have appreciable actual Gibbs probability.

To use (4) on the all-low complement of earlier fixed-index localization, a further actual estimate must control the configurations lacking a strong irreducible block larger than half the total rank, or lying outside the capped normal radius. No such coverage statement is assumed here. The result does not itself establish unrestricted growing-charge heat comparison, the complete rank defect, pressure uniqueness, the prescribed rank or mass limit, or the \(14/5\) law.

## Verification

Lacia derived the invariant distance/gap cutoff and capped all-rank actual-state assembly, then read the complete assembled proof and final clarification. Root read every paragraph and all 19 displays and proposed the broader parameter range, which was checked and incorporated. The existing physical-form collaborator and the same physical reviewer each read the complete source and refreshed its operative physical and actual-moment inputs; both passed. The existing focused reviewer separately read every paragraph and all 19 displays, both complete dependencies including all 34 coarse geometry/physical displays and all 24 growing-charge Gibbs displays, and the operative inherited word-construction, Jacobian, radial, and shrinking-gap physical/domain passages. All mathematical and domain checks passed. The sole clarification made the commuting example explicitly refer to a zero minimum inertia eigenvalue; no formula required correction. The [sole full-source review](coarse-tube-gibbs-suppression-review38.md) records the detailed audit and accepted source hash. This is shared development followed by separate complete-source verification, not blind rediscovery.
