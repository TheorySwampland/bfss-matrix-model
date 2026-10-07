# Growing charge with a three-dimensional weak inertia space

## Statement

Fix \(m,g,B_*>0\) and \(I=[\beta_-,\beta_+]\Subset(0,\infty)\). Retain the original Hamiltonian, scalar mass, complete fermion fiber \(\mathscr F_N\), and trace-orthonormal real coordinates. For \(N\ge3\), put \(d=N^2-1\) and order the eigenvalues of \(\mathcal I_X=\sum_{J=1}^9\operatorname{ad}_{X_J}^2\) on traceless Hermitian matrices increasingly. For an irreducible carrier \(E\), define

\[
\begin{gathered}
\mathcal U_g=\{X:\lambda_4(\mathcal I_X)>g\},\qquad
\mathscr H_E^{\mathcal U_g}
=[L^2(\mathcal U_g)\otimes\mathscr F_N\otimes E]^{SU(N)},\\
Z_E^{\mathcal U_g}(\beta)
=\operatorname{Tr}_{\mathscr H_E^{\mathcal U_g}}
e^{-\beta H_{E,m}^{\mathcal U_g}},\qquad
E\subset\operatorname{ad}^{\otimes s},\quad1\le s\le B_*N,\\
\boxed{\displaystyle
\sup_{\beta\in I}\log\frac{Z_E^{\mathcal U_g}(\beta)}{Z_s(\beta)}
\le C_{m,g,I,B_*}N^{215/108}\sqrt{\log(100N)}
\qquad(N\ge N_{m,g,I,B_*}).}
\end{gathered}
\tag{1}
\]

Every restriction is the ordinary Dirichlet form of the original componentwise Hamiltonian. The numerator is a multiplicity trace, without division by \(\dim E\) or an additional carrier factor. The denominator is the unrestricted original full-singlet trace at the same rank, mass, and final temperature. The trivial carrier follows directly by Dirichlet min--max.

The same source also proves a shrinking fourth-gap extension: for every fixed \(0<b<1\), the region \(\lambda_4>N^{-b}\) has heat cost \(O(N^{2-(1-b)/108}\sqrt{\log N})\), as stated in (42). That extension uses an explicit parametric four-block inner comparison, rather than substituting a shrinking gap into the constant in (1).

The new geometric step handles a possible weak complex cross pair at a nearest two-block tuple. Normality transfers the entire three-dimensional low space before any cross-gap assumption. Concentration then forces a small block, and a rectangular rank inequality excludes the cross pair. The remaining two child directions reduce to the established one-weak and two-weak cuts. This produces the full canonical four-block tube inclusion needed for (1).

The componentwise coercivity and degree estimates are

\[
H_{N,m}+B_N\ge T+V+\frac12M_m,\qquad
T=-\frac{\Delta_X}{2N},\qquad
M_m=\frac{Nm^2}{2}\sum_J\operatorname{Tr}X_J^2,\qquad
B_N=\frac{32d}{m^2},\qquad
\log\dim E\le s\log d .
\tag{2}
\]

In particular all the positive-mass Dirichlet operators below have compact resolvent and finite heat traces. The global parameters are

\[
\varepsilon=N^{-2/3},\qquad
K=2^{-10}N^{5/12},\qquad
L_N=\log(100N).
\tag{3}
\]

Only sufficiently large \(N\) is used. Then \(K\ge1\), \(N\ge4096K\), \(2\varepsilon<g/16\), and \(2K\varepsilon/g\le2^{-80}\).

## Diffuse weak sphere

On \(\lambda_3<g/16\) inside \(\mathcal U_g\), let \(S_X\) be the smooth three-dimensional low spectral space, and set

\[
\begin{gathered}
\mu(X)=\min_{\substack{v\in S_X\\\|v\|_{\rm HS}=1}}\|v\|_{\rm op},\\
\mathcal D_{\rm bad}
=\{X:\lambda_4>g,\ \lambda_3<2\varepsilon,\ \mu<2/\sqrt K\},\\
|\nabla\mu|^2\le\frac{4N}{g},\qquad
|\nabla\lambda_3|^2\le8\lambda_3
\quad\text{almost everywhere}.
\end{gathered}
\tag{4}
\]

The first gradient bound is the whole-sphere parallel-transport estimate in the [rank-free weak-plane Hardy theorem, (26)](rank-free-weak-plane-hardy34.md#operator-norm-cutoff). It does not differentiate a minimizing vector. The second is the ordinary commutator eigenvalue bound, valid almost everywhere across crossings.

Apply the [soft angular inequality, (37)--(38)](rank-free-weak-plane-hardy34.md#soft-angular-weight), with cluster dimension three and strong gap \(g\). Its cap constant is \(a_3=1/8\), so \(s_{3,K}=\log(8K)\) for \(K\ge1\). On the complete ordinary Dirichlet kinetic domain of \(\mathcal D_{\rm bad}\),

\[
\begin{gathered}
T[f]\ge\Lambda_N\|f\|^2,\qquad
\Lambda_N=\frac{NK}{10\varepsilon}
-\frac{20K}{g}\log^2(8K),\\
\Lambda_N\ge c_gN^{25/12}
\qquad\text{for all sufficiently large }N .
\end{gathered}
\tag{5}
\]

The positive term has order \(N^{25/12}\), whereas the angular normalization cost is \(O_g(N^{5/12}\log^2N)\). This is an inequality for the original kinetic form with arbitrary full coefficient vectors. The sphere adds no physical heat trace, and the regularized proof keeps all zero inertia eigenvalues and internal crossings.

## First spectral cut

We prove the concentrated geometric implication with an independent energy variable. Suppose

\[
\begin{gathered}
\lambda=\lambda_3(X),\qquad \lambda_4(X)\ge g,\qquad
K\ge1,\qquad N\ge4096K,\qquad
\frac{K\lambda}{g}\le2^{-80},\\
\|v\|_{\rm op}\ge\frac1{\sqrt K}
\quad\text{for every unit }v\in S_X .
\end{gathered}
\tag{6}
\]

Let \(\mathcal E_X(u)=\sum_J\|[X_J,u]\|_{\rm HS}^2\).
Choose a unit \(t\in S_X\) maximizing \(\operatorname{Tr}t^3\) on its unit sphere. Put \(a=\operatorname{Tr}t^3\ge0\), \(M=\|t\|_{\rm op}\), and \(q=t^2-at-I/N\). Cubic stationarity gives \(P_{S_X}(t^2)=at\), so \(q\) is orthogonal to the identity and to the entire three-dimensional low space. Spectral invariance of \(S_X\) gives the exact residual estimate

\[
\mathcal E_X(q)
=\mathcal E_X(t^2)-a^2\mathcal E_X(t)
\le4M^2\mathcal E_X(t)\le4M^2\lambda,\qquad
\|q\|_{\rm HS}^2\le4M^2\lambda/g .
\tag{7}
\]

The rank-adapted two-root calculation now has precisely its original hypotheses. To spell out the dimension-independent part, let \(\Delta=(a^2+4/N)^{1/2}\). If \(M\ge2\Delta\), evaluation at an eigenvalue of absolute value \(M\) gives \(\|q\|_{\rm HS}\ge7M^2/16\), hence \(M^2\le1024\lambda/(49g)<1/K\), a contradiction. Thus \(M<2\Delta\), and the total squared nearest-root assignment error is at most \(4\|q\|_{\rm HS}^2/\Delta^2\le64\lambda/g\). Both roots are occupied, since assignment to a single scalar would have squared error at least one.

The argument in [rank-adapted rounding, (9)--(12)](high-charge-one-weak-heat30.md#rank-adapted-rounding) then gives a two-projector flag \(P_0,Q_0\), with a unit block-scalar gap at least \(1/(4\sqrt K)\). Opposite-cluster eigenvalues of \(t\) differ by at least half that gap. In particular,

\[
\begin{gathered}
p_0=\operatorname{rank}P_0,\qquad
q_0=\operatorname{rank}Q_0,\qquad
\frac{p_0q_0}{N}\le16K,\qquad
\min(p_0,q_0)\le32K,\\
B_0=P_0XP_0+Q_0XQ_0,\qquad
\|X-B_0\|^2\le64K\lambda .
\end{gathered}
\tag{8}
\]

The total assignment error, rather than a sum of \(N\) uniform pointwise errors, is essential here. No differentiable choice of the cubic maximizer or of its cut is needed.

Take a nearest point \(B\) to \(X\) in the entire two-block reducible locus \(\mathcal R_2\). Existence follows by minimizing over the finite union of compact proper Grassmannians and taking orthogonal block projection for each flag. In a chosen minimizing flag write \(B=\operatorname{diag}(A,C)\), with child ranks \(p\le q\), and put \(Y=X-B\). Then

\[
\begin{gathered}
\rho^2:=\|Y\|^2\le64K\lambda,\qquad
Y\text{ cross-block},\qquad
\sum_J[B_J,Y_J]=0,\\
G:=\lambda_4(B)\ge(\sqrt g-2\rho)^2>g/2,\qquad
a_0:=1-\frac{32\rho^2}{G}\ge\frac34 .
\end{gathered}
\tag{9}
\]

The gap estimate is singular-value perturbation for \(L_Xu=(i[u,X_J])_J\), using \(\|L_Y\|\le2\rho\). No ranks of this minimizing flag have yet been inferred from the first cut.

## Normality transfer before a cross gap

Write a Hermitian traceless color matrix as \(u=d+c\), block diagonal plus cross-block in the minimizing flag. Block parity gives

\[
\begin{aligned}
\mathcal E_X(d+c)
={}&\mathcal E_B(d)+\mathcal E_B(c)
+\mathcal E_Y(d)+\mathcal E_Y(c)+4\mathfrak m(d,c),\\
\mathfrak m(d,c)
:={}&\operatorname{Re}\sum_J
\langle[B_J,d],[Y_J,c]\rangle_{\rm HS}\\
={}&\operatorname{Re}\sum_J
\langle[B_J,c],[Y_J,d]\rangle_{\rm HS}.
\end{aligned}
\tag{10}
\]

The equality of the two mixed sums follows from normality in (9) and the Jacobi identity, exactly as in the [complete normality calculation](three-block-inertia-rounding26.md#normality-transfer). Both expressions must be retained, because the useful gapped parity differs between the following cases.

First suppose every cross eigenvalue of \(\mathcal I_B\) is at least \(G\). The first expression in (10) has absolute value at most \(2\rho\sqrt{\mathcal E_B(d)}\|c\|\). Young's inequality spends half of the full cross energy, giving

\[
\mathcal E_X(d+c)
\ge\left(1-\frac{32\rho^2}{G}\right)\mathcal E_B(d)
+\frac12\mathcal E_B(c)
\ge\frac12\mathcal E_B(d+c).
\tag{11}
\]

Next suppose some cross eigenvalue is below \(G\). The cross operator is complex-linear on \(\operatorname{Hom}(\mathbb C^q,\mathbb C^p)\); every cross eigenvalue consequently has even real multiplicity. The flag already supplies a relative-scalar zero mode. Since \(G=\lambda_4(B)>0\), there is exactly one complex cross eigendirection below \(G\), and its real pair and that central zero exhaust the three lower spectral slots. Every child traceless direction therefore has inertia at least \(G\).

Write \(d=d_0+d_+\), where \(d_0\) is the relative block scalar and \(d_+\) is traceless in each child. The first mixed expression in (10) vanishes on \(d_0\), so the second summed expression also vanishes on it. Thus
\(|\mathfrak m(d,c)|\le2\rho\sqrt{\mathcal E_B(c)}\|d_+\|\).
Using \(\mathcal E_B(d_+)\ge G\|d_+\|^2\) now gives the reversed estimate

\[
\mathcal E_X(d+c)
\ge\frac12\mathcal E_B(d_+)
+\left(1-\frac{32\rho^2}{G}\right)\mathcal E_B(c)
\ge\frac12\mathcal E_B(d+c).
\tag{12}
\]

This includes a zero cross eigenvalue and the possible nonabelian \(M_2\) commutant. It assumes the diagonal gap forced by spectral counting, not the cross gap that remains to be proved.

Equations (11)–(12) give a single pointwise operator inequality in both cases. By min--max and the strong spectral gap,

\[
\begin{gathered}
\mathcal I_B\le2\mathcal I_X,\qquad
\lambda_3(B)\le2\lambda<G,\\
S_B=\text{the entire three-dimensional spectral space below }G,\qquad
\|(1-P_{S_B})P_{S_X}\|^2\le\frac{2\lambda}{G}.
\end{gathered}
\tag{13}
\]

Equal-rank orthogonal projections have the same largest principal angle in both directions. Normalizing the projection of any unit \(w\in S_B\) into \(S_X\) costs at most \(\sqrt2\) times its orthogonal error. Consequently

\[
\begin{gathered}
\text{every unit }w\in S_B\text{ is within }
4\sqrt{\lambda/g}\text{ of a unit }v\in S_X,\\
\min_{\substack{w\in S_B\\\|w\|_{\rm HS}=1}}\|w\|_{\rm op}
\ge\frac1{\sqrt K}-4\sqrt{\lambda/g}
>\frac1{2\sqrt K}.
\end{gathered}
\tag{14}
\]

The transfer error is \(O(\sqrt{\lambda/g})\). In particular the larger displacement scale \(O(\sqrt{K\lambda/g})\) has not been substituted into concentration.

The relative block scalar belongs to \(S_B\) and has squared operator norm \(q/(Np)\le1/p\). Therefore

\[
p\le4K,\qquad q=N-p\ge N-4K .
\tag{15}
\]

This rank conclusion holds before excluding the exceptional cross pair and does not compare the minimizing flag with the first cubic cut.

## Rectangular pair exclusion

Suppose the exceptional case of (12) occurs, and let \(\lambda_{\rm c}<G\) be its cross eigenvalue. By (13), \(\lambda_{\rm c}\le2\lambda\), and both child traceless inertias are at least \(G\). Choose a complex rectangular eigenmatrix \(T:\mathbb C^q\to\mathbb C^p\), normalized by \(\|T\|_{\rm HS}=1\), and put \(D_J=A_JT-TC_J\). Then

\[
\begin{gathered}
\sum_J\|D_J\|_{\rm HS}^2=\lambda_{\rm c},\qquad
[C_J,T^*T]=T^*D_J-D_J^*T,\\
G\left\|T^*T-\frac1qI_q\right\|_{\rm HS}^2
\le\sum_J\|[C_J,T^*T]\|_{\rm HS}^2
\le4\|T\|_{\rm op}^2\lambda_{\rm c}.
\end{gathered}
\tag{16}
\]

The trace subtraction in the second line has zero trace. The Hermitian cross realization has the same eigenvalue as this complex rectangular operator, so no multiplicity normalization changes the first line.

Let \(z=\|T\|_{\rm op}\). Equation (16) implies
\(z^2-1/q\le2z\sqrt{\lambda_{\rm c}/G}\), hence
\(z\le q^{-1/2}+2\sqrt{\lambda_{\rm c}/G}\).
The rank bound \(\operatorname{rank}T\le p\) now yields

\[
1=\|T\|_{\rm HS}^2
\le pz^2
\le\frac{2p}{q}+\frac{8p\lambda_{\rm c}}G
\le\frac{8K}{N-4K}+\frac{128K\lambda}{g}
<1 .
\tag{17}
\]

For example, the final strict inequality already follows from \(N\ge32K\) and \(K\lambda/g\le1/512\), both weaker than (6). This contradiction also excludes \(\lambda_{\rm c}=0\). Thus the minimizing flag actually has a full cross gap, including in cases where dimension counting alone would have permitted \(M_2\).

The entire low space \(S_B\) is now block diagonal. If \(r_p,r_q\) count the child traceless eigenvalues below \(G\), with multiplicity and including zeros, then

\[
\begin{gathered}
\mathcal I_B|_{\rm cross}\ge G,\qquad
r_p+r_q=2,\qquad
(r_p,r_q)\in\{(2,0),(1,1),(0,2)\},\\
\text{every such child eigenvalue is at most }2\lambda,\qquad
\text{the next child eigenvalue is at least }G,\\
\|w\|_{\rm op}>\frac1{2\sqrt K}
\quad\text{for every unit vector in either child low space}.
\end{gathered}
\tag{18}
\]

If a child has rank one, its traceless space is empty and its count is zero. For applying the child lemmas, subtract its scalar center in each matrix and restore it afterwards. This changes neither commutators nor displacement, and preserves all original traces.

## Child refinement

If both low directions lie in the large child, its rank is \(q\ge N-4K\ge2048K\). Apply the [concentrated two-plane geometry](two-weak-charge-heat33.md#concentrated-plane-rounding) inside that child, with parameter \(K_{\rm child}=4K\), energy budget \(2\lambda\), and strong gap \(G\). The size hypothesis is \(q\ge512K_{\rm child}\), and its smallness condition follows from
\(K_{\rm child}(2\lambda)/G\le16K\lambda/g\le2^{-76}<2^{-50}\).
It splits this child into three blocks, with

\[
\text{squared child displacement}\le4608K\lambda,\qquad
\text{sum of its two smaller ranks}\le528K .
\tag{19}
\]

Together with the unchanged rank-\(p\) child, this gives four blocks and total smaller rank at most \(532K\).

If both low directions lie instead in the small child, its size need not satisfy that rank-adapted lemma's size hypothesis. Use the [ordinary three-block rounding theorem, (2)--(3)](three-block-inertia-rounding26.md#statement). Its condition is satisfied because
\(p(2\lambda)/G\le16K\lambda/g\le2^{-76}<2^{-20}\).
Its three child blocks obey

\[
\text{squared child displacement}\le3p(2\lambda)\le24K\lambda,\qquad
\text{total rank of all three child pieces}=p\le4K .
\tag{20}
\]

The unchanged rank-\(q\) child is the largest block. This step avoids applying a large-child hypothesis to the small child.

If there is one low direction in each child, apply the rank-adapted one-weak two-root construction in each, again with \(K_{\rm child}=4K\), energy at most \(2\lambda\), and gap \(G\). The construction (9)–(12) of the linked one-weak source requires no lower bound on the child size relative to \(K_{\rm child}\). The same smallness bound verifies its root-separation condition. It gives

\[
\begin{gathered}
\text{squared displacement in each child}\le512K\lambda,\\
\text{smaller rank in the large child}\le128K,\qquad
\text{sum of the final three smaller ranks}\le p+128K\le132K .
\end{gathered}
\tag{21}
\]

All subsequent displacements lie in the first two diagonal blocks, and hence are orthogonal to \(Y\). In the last case they are also orthogonal to each other. Combining (9), (19)–(21) produces a four-block competitor \(C_4\) satisfying

\[
\begin{gathered}
\|X-C_4\|^2\le4672K\lambda,\qquad
\text{sum of its three smaller block ranks}\le532K,\\
N\ge4096K\quad\Longrightarrow\quad
\text{its largest block is unique}.
\end{gathered}
\tag{22}
\]

These cases include child zero eigenvalues. No abelian classification of a three-dimensional traceless kernel was assumed before the cross-pair exclusion.

## Canonical four-block endpoint

Let \(\mathcal R_4\) be the set of tuples admitting four nonzero mutually orthogonal commuting projectors that sum to the identity. Minimize over this entire locus to obtain \(B_4\), and put \(Y_4=X-B_4\). The same compact-flag argument proves existence. Both \(B_4\) and \(C_4\) satisfy

\[
\begin{gathered}
\|Y_4\|^2\le4672K\lambda,\qquad
\lambda_4(B_4),\lambda_4(C_4)
\ge\left(\sqrt g-2\sqrt{4672K\lambda}\right)^2>g/2,\\
\operatorname{Comm}(B_4)\simeq\mathbb C^4,\qquad
\operatorname{Comm}(C_4)\simeq\mathbb C^4 .
\end{gathered}
\tag{23}
\]

Indeed four commuting orthogonal projectors span a four-dimensional commutative algebra, whereas the positive fourth inertia eigenvalue bounds the full complex commutant dimension by four. Thus the commutant is exactly that algebra. In particular membership in \(\mathcal R_4\), not a dimension count alone, excludes a nonabelian commutant here.

The unordered ranks of \(B_4\) and \(C_4\) agree. To see this, let \(P'_1,\ldots,P'_4\) be the minimal projectors of \(\operatorname{Comm}(B_4)\), and let \(\mathbb E_{C_4}\) be conditional expectation onto \(\operatorname{Comm}(C_4)\). With \(e_i=\|P'_i-\mathbb E_{C_4}(P'_i)\|_{\rm HS}\), the aggregate commutator identity gives

\[
\sum_{i=1}^4e_i^2
\le\frac{2\|B_4-C_4\|^2}{g/2}
\le\frac{16(4672K\lambda)}g<\frac14 .
\tag{24}
\]

Rounding every coefficient of \(\mathbb E_{C_4}(P'_i)\) at \(1/2\) gives a projection \(Q_i\) with \(\|P'_i-Q_i\|_{\rm HS}^2\le2e_i^2<1\). No coefficient can equal \(1/2\), and the coefficient sums are one. Therefore the \(Q_i\) are four nonzero pairwise orthogonal projections in \(\mathbb C^4\), hence its minimal projectors up to permutation. Distance below one preserves each rank. This is the [general-block projector alignment](three-block-inertia-rounding26.md#general-block-count); normality of the competitor \(C_4\) was not needed.

Orthogonal projection onto the minimizing flag and orbit stationarity at \(B_4\) give

\[
\boxed{\begin{gathered}
X=B_4+Y_4,\qquad
\operatorname{Comm}(B_4)=\mathbb C^4,\qquad
\lambda_4(B_4)>g/2,\\
\|Y_4\|^2\le4672K\lambda,\qquad
Y_4\text{ cross-block},\qquad
\sum_J[B_{4,J},Y_{4,J}]=0,\\
\text{sum of its three smaller ranks}\le532K .
\end{gathered}}
\tag{25}
\]

The smallness in (6) also gives \(\|Y_4\|<\sqrt{g/2}/1024\). The general-block tube theorem therefore makes this nearest endpoint unique, smooth, and gauge-equivariant on a larger open tube. No derivative of the preliminary cubic cut, minimizing two-block flag, or ordering of smaller ranks enters this canonical representation.

With the global parameters (3), define the concentrated branch and canonical union by

\[
\begin{gathered}
\mathcal D_{\rm tube}
=\{X:\lambda_4>g,\ \lambda_3<2\varepsilon,\ \mu>1/\sqrt K\},\\
\Omega_{4,G}^{(N)}
=\left\{B+Y:
\begin{array}{l}
\operatorname{Comm}(B)=\mathbb C^4,\quad\lambda_4(B)>G,\\
\text{sum of the three smaller ranks}\le N^{5/12},\\
Y\in N_B\mathcal B,\quad |Y|<\sqrt G/1024
\end{array}\right\},\\
\boxed{\displaystyle\mathcal D_{\rm tube}\subset\Omega_{4,g/2}^{(N)}.}
\end{gathered}
\tag{26}
\]

Here \(\mathcal B\) is the full regular unordered four-block base satisfying the displayed gap and rank conditions. Indeed \(532K<N^{5/12}\), and
\(4672K(2\varepsilon)=(73/8)N^{-1/4}\to0\).
Thus (6) and the strict canonical radius hold throughout this branch at sufficiently large rank.

## Heat input

The [shrinking third-gap theorem](shrinking-third-gap-charge-heat35.md), at exponent \(b=2/3\), supplies the actual ordinary Dirichlet comparison

\[
\log\frac{Z_E^{\{\lambda_3>N^{-2/3}\}}(\beta)}{Z_s(\beta)}
\le C_{m,I,B_*}N^{215/108}\sqrt{L_N}
\qquad(\beta\in I).
\tag{27}
\]

This is the full third-gap region at its stated shrinking threshold. It retains the original Hamiltonian and final temperature, and is not an insertion of a shrinking gap into an unspecified fixed-gap constant.

The [four-block tube theorem](four-block-charge-heat35.md), at fixed base gap \(G=g/2\), gives

\[
\log\frac{Z_E^{\Omega_{4,g/2}^{(N)}}(\beta)}{Z_s(\beta)}
\le C_{m,g,I,B_*}N^{215/108}\sqrt{L_N}
\qquad(\beta\in I).
\tag{28}
\]

Its source is exactly the canonical unordered union in (26), including every allowed smaller-rank type. It uses the complete six-edge radial transfer, moving connection, cycle Jacobian, original interaction, and full coefficient fiber. Its outer branch uses (27). Its frame and shell labels have a common heat bound, and no rank-type label is added. The temporary temperature change in its variational transfer has already been returned to the original \(\beta\).

## Global Dirichlet assembly

Choose a smooth nondecreasing angle \(\vartheta\), zero on \([0,1]\), equal to \(\pi/2\) on \([2,\infty)\), with \(|\vartheta'|\le2\). On \(\mathcal U_g\), set

\[
\begin{gathered}
\theta_\lambda=\vartheta(\lambda_3/\varepsilon),\qquad
\theta_\mu=\vartheta(\sqrt K\,\mu),\\
\chi_{\rm bad}=\cos\theta_\lambda\cos\theta_\mu,\qquad
\chi_{\rm tube}=\cos\theta_\lambda\sin\theta_\mu,\qquad
\chi_{\rm high}=\sin\theta_\lambda,\qquad
\sum_j\chi_j^2=1 .
\end{gathered}
\tag{29}
\]

The weak-sphere factors are used only where \(\lambda_3<2\varepsilon<g/16\). Extend the two low products by zero beyond that set. They are globally invariant locally Lipschitz functions on \(\mathcal U_g\), without continuing a weak eigenspace through a fourth-eigenvalue crossing.

The angular cancellation and (4) give the complete physical IMS multiplier:

\[
\begin{aligned}
\sum_j|\nabla\chi_j|^2
&=|\nabla\theta_\lambda|^2
+\cos^2\theta_\lambda|\nabla\theta_\mu|^2
\le\frac{64}{\varepsilon}+\frac{16NK}{g},\\
0\le W_{\rm IMS}
&=\frac1{2N}\sum_j|\nabla\chi_j|^2
\le w_N:=\frac{32}{N\varepsilon}+\frac{8K}{g}
=O_g(N^{5/12}).
\end{aligned}
\tag{30}
\]

The nonzero supports lie respectively in \(\mathcal D_{\rm bad}\), \(\mathcal D_{\rm tube}\), and
\(\mathcal D_{\rm high}=\mathcal U_g\cap\{\lambda_3>\varepsilon\}\).
For a compact source test, the positive truncations \((\chi_j-\delta)_+\) have compact support inside the corresponding open branch. Equation (30), together with the vanishing weak gradient almost everywhere on a zero set, gives convergence in kinetic form. Multiplication forms converge by domination. Source approximation and gauge averaging therefore place each product in its full ordinary branch Dirichlet domain. No regularity of a spectral or concentration boundary is assumed.

On the bad branch, combine (2) and (5), retaining half of the source kinetic form and the scalar mass:

\[
\begin{gathered}
H_{E,m}^{\mathcal D_{\rm bad}}
\ge\frac12(T+M_m)+\frac12\Lambda_N-B_N,\\
Z_E^{\mathcal D_{\rm bad}}(\beta)
\le(\dim E)\,2^{8d}
e^{\beta B_N-\beta\Lambda_N/2}
[2\sinh(\beta m/4)]^{-9d},\\
\log\frac{Z_E^{\mathcal D_{\rm bad}}(\beta)}{Z_s(\beta)}
\le-c_{g,I}N^{25/12}+C_{m,I,B_*}N^2 .
\end{gathered}
\tag{31}
\]

The last line uses the established original singlet Gaussian-vacuum trial
\(Z_s(\beta)\ge e^{-C_{m,I}N^2}\).
The external dimension occurs only in this ambient upper bound. No charged Gibbs moment or localization assumption enters.

The inclusions in (26) and in the definition of \(\mathcal D_{\rm high}\) permit ordinary zero extension, followed by Dirichlet min--max. Thus (27)–(28) imply

\[
\log\frac{Z_E^{\mathcal D_{\rm tube}}(\beta)}{Z_s(\beta)},
\quad
\log\frac{Z_E^{\mathcal D_{\rm high}}(\beta)}{Z_s(\beta)}
\le C_{m,g,I,B_*}N^{215/108}\sqrt{L_N}.
\tag{32}
\]

The three-cutoff map is isometric into the direct sum of the three original branch spaces. Exact IMS bounds its direct-sum form by \(H_{E,m}^{\mathcal U_g}+w_N\). Variational min--max gives

\[
\begin{aligned}
Z_E^{\mathcal U_g}(\beta)
&\le e^{\beta w_N}
\left[
Z_E^{\mathcal D_{\rm bad}}(\beta)
+Z_E^{\mathcal D_{\rm tube}}(\beta)
+Z_E^{\mathcal D_{\rm high}}(\beta)\right],\\
\log\frac{Z_E^{\mathcal U_g}(\beta)}{Z_s(\beta)}
&\le\beta w_N+
\log\!\left[
e^{-c_{g,I}N^{25/12}+C_{m,I,B_*}N^2}
+2e^{C_{m,g,I,B_*}N^{215/108}\sqrt{L_N}}\right]\\
&\le C_{m,g,I,B_*}N^{215/108}\sqrt{L_N}.
\end{aligned}
\tag{33}
\]

This proves (1). Every exponential comparison is variational min--max. There are exactly three physical IMS branches and no sum over weak directions, cubic cuts, flags, or unordered rank types.

## Actual charge law

Let \(p_E\) be any probability law on carriers with realizing adjoint degrees \(q_E\), where \(q_E=0\) for the trivial carrier, and suppose
\(\sum_Ep_Eq_E^2\le C_qN^2\).
For arbitrary degree, the ambient oscillator bound and the original singlet trial give
\([\log(Z_E^{\mathcal U_g}/Z_s)]_+\le C_{m,I}N^2+q_E\log d\).
Splitting at \(q_E=BN\), for fixed \(B\ge1\), and applying (1) on the head gives

\[
\begin{gathered}
\frac1{N^2}\sum_Ep_E
\left[\log\frac{Z_E^{\mathcal U_g}(\beta)}{Z_s(\beta)}\right]_+
\le C_{m,g,I,B}N^{-1/108}\sqrt{L_N}
+\frac{C_{m,I}C_q}{B^2}
+\frac{C_q\log d}{BN},\\
\lim_{N\to\infty}\frac1{N^2}\sum_Ep_E
\left[\log\frac{Z_E^{\mathcal U_g}(\beta)}{Z_s(\beta)}\right]_+=0 .
\end{gathered}
\tag{34}
\]

The order is \(N\to\infty\) at fixed \(B\), followed by \(B\to\infty\). A uniform second moment gives uniformity on \(I\). The [actual corner charge-length bound and adjoint realization, (10)--(13)](../work/screening-control.md#charge-length) supply this hypothesis for a fixed number of deleted colors, after relabeling the corner rank. The actual charge law is retained; the proof does not impose a hard degree cutoff.

## Shrinking fourth gap

Fix \(0<b<1\). In this section replace the fixed-gap parameters by

\[
\begin{gathered}
\tau=1-b,\qquad c=\frac{2+b}{3}=1-\frac{\tau}{3},
\qquad \kappa=\frac{\tau}{2},\\
g_N=N^{-b},\qquad G_N=g_N/2,\qquad
\varepsilon_N=N^{-c},\qquad K_N=2^{-10}N^\kappa,\qquad
\mathcal K_N=N^\kappa,\\
\mathcal U_{b,N}=\{X:\lambda_4(\mathcal I_X)>g_N\}.
\end{gathered}
\tag{35}
\]

The geometric proof (6)–(25) has numerical constants independent of \(g\); every use of its gap is displayed in a ratio or singular-value perturbation. The rank-free sphere and weak-gradient estimates have the same property. For these new parameters,

\[
\begin{gathered}
\frac{K_N\varepsilon_N}{g_N}
=2^{-10}N^{-\tau/6}\longrightarrow0,\qquad
\frac{\varepsilon_N}{g_N}=N^{-2\tau/3}\longrightarrow0,\qquad
\frac{N}{K_N}\longrightarrow\infty,\\
\Lambda_N=
\frac{NK_N}{10\varepsilon_N}
-\frac{20K_N}{g_N}\log^2(8K_N)
\ge c_bN^{2+\tau/6},\\
w_N\le\frac{32}{N\varepsilon_N}+\frac{8K_N}{g_N}
\le C_bN^{(1+b)/2}.
\end{gathered}
\tag{36}
\]

The angular subtraction in the second line is only \(O_b(N^{(1+b)/2}L_N^2)\). Thus the same bad branch is exponentially small relative to the original singlet trace. The same three physical cutoffs apply to the entire domain \(\mathcal U_{b,N}\).

Define the varying canonical union

\[
\begin{gathered}
\Omega_N=
\left\{B+Y:
\begin{array}{l}
\operatorname{Comm}(B)=\mathbb C^4,\quad\lambda_4(B)>G_N,\\
\text{sum of the three smaller ranks}\le\mathcal K_N,\\
Y\in N_B\mathcal B_N,\quad |Y|<\sqrt{G_N}/1024
\end{array}\right\},\\
\{X:\lambda_4>g_N,\ \lambda_3<2\varepsilon_N,\
\mu>1/\sqrt{K_N}\}\subset\Omega_N .
\end{gathered}
\tag{37}
\]

Indeed \(532K_N<\mathcal K_N=o(N)\), and the squared geometric displacement divided by \(G_N\) is \(O(K_N\varepsilon_N/g_N)\to0\). The largest block is therefore intrinsic and the smaller three ranks remain unordered. The fixed rank cap \(N^{5/12}\) in (28) is not used for this varying union.

Instead apply the [parametric inner-union theorem, (20)--(22)](four-block-charge-heat35.md#common-frame-and-heat). For a component whose smaller total rank is \(k\le\mathcal K_N\), choose

\[
\begin{gathered}
\gamma_N=\frac14N^{-c},\qquad
a_k=2\sqrt{k\gamma_N}=\sqrt k\,N^{-c/2},\qquad
R_k=\sqrt6\,a_k,\\
a_*=\sqrt{\mathcal K_N}\,N^{-c/2}
=N^{-(1+5b)/12},\qquad
\frac{a_*}{\sqrt{G_N}}=\sqrt2\,N^{-\tau/12},\\
\epsilon_{\rm f}=N^{-\tau/6}\sqrt{L_N},\qquad
\delta_*=a_*(1+G_N^{-1/2})=O_b(N^{-\tau/12}).
\end{gathered}
\tag{38}
\]

The inner source has \(\rho<2R_k\), so the radius-ratio constant in that theorem is \(C_0=2\sqrt6\). The image radius is below \(3\sqrt6a_*\), which is \(o(\sqrt{G_N})\). Also \(\sqrt6a_*\le1\), \(\epsilon_{\rm f}\le1\), and \(\delta_*+\epsilon_{\rm f}+N^{-1}\to0\). These verify its complete domain and small-error hypotheses. Every image has the same actual first inertia gap greater than \(2\gamma_N\).

For clarity, every term in its heat budget has the following order:

\[
\begin{gathered}
\delta_*N^2=O_b(N^{2-\tau/12}),\qquad
\epsilon_{\rm f}N^2=N^{2-\tau/6}\sqrt{L_N},\\
\frac{N\mathcal K_N}{G_N}=2N^{2-\tau/2},\qquad
\frac{N\sqrt{\mathcal K_N}}{2\sqrt{\gamma_NG_N}}
=\sqrt2\,N^{2-5\tau/12},\\
(1+\epsilon_{\rm f}^{-1})\frac{NL_N}{\gamma_N}
=O_b(N^{2-\tau/6}\sqrt{L_N}),\\
N[L_N+\log(1+\gamma_N^{-1})]=O_b(NL_N),\qquad
a_*N^{3/2}=N^{1+5\tau/12}.
\end{gathered}
\tag{39}
\]

The constants in the parametric theorem are independent of the strong gap, rank cap, and frame gap. Increasing component coefficients only on \(H+B_N\ge0\), then using its full frame, shell heat sum, and original singlet energy bound, consequently gives

\[
\begin{gathered}
\alpha_N\le C_{b,m,I,B_*}
(\delta_*+\epsilon_{\rm f}+N^{-1})\longrightarrow0,\\
\log\frac{Z_E^{\Omega_{N,\rm in}}(\beta)}{Z_s(\beta)}
\le C_{b,m,I,B_*}N^{2-\tau/12}\sqrt{L_N},
\qquad
\Omega_{N,\rm in}=\Omega_N\cap\{\rho<2R_k\}.
\end{gathered}
\tag{40}
\]

Thus no dependence on a shrinking strong gap is hidden in a fixed-gap constant. The inner comparison is one isometry on the whole canonical union and retains the six edge origins by ordinary form closure.

Partition \(\Omega_N\) at \(\rho/R_k\) with the two sine and cosine cutoffs of the four-block source. Its exact weak-graph bound is \(\lambda_3(\mathcal I_{B+Y})\ge\rho^2/(6k)\), so the outer branch and radial IMS multiplier satisfy

\[
\begin{gathered}
\rho>R_k\Longrightarrow\lambda_3(\mathcal I_X)>N^{-c},\qquad
w_{N,\rm rad}\le\sup_{k\ge3}\frac{2}{NR_k^2}
\le C N^{c-1},\\
Z_E^{\Omega_{N,\rm out}}(\beta)
\le Z_E^{\{\lambda_3>N^{-c}\}}(\beta),\\
\log\frac{Z_E^{\Omega_N}(\beta)}{Z_s(\beta)}
\le C_{b,m,I,B_*}N^{2-\tau/108}\sqrt{L_N}.
\end{gathered}
\tag{41}
\]

For the last line, apply the full shrinking third-gap theorem at exponent \(c<1\). Its rate is \(2-(1-c)/36=2-\tau/108\), which dominates (40). The two-cutoff map is isometric, and the rank types are disjoint open components of the canonical domain; there is no rank-count heat factor.

The original upper branch of \(\mathcal U_{b,N}\) also lies in \(\{\lambda_3>\varepsilon_N\}=\{\lambda_3>N^{-c}\}\). Use (36), the geometric inclusion (37), and (41) in the same three-branch min--max assembly as (33). This proves

\[
\boxed{\displaystyle
\sup_{\beta\in I}
\log\frac{Z_E^{\mathcal U_{b,N}}(\beta)}{Z_s(\beta)}
\le C_{b,m,I,B_*}N^{\,2-(1-b)/108}\sqrt{L_N}
\qquad(0<b<1,\ N\ge N_{b,m,I,B_*}).
}
\tag{42}
\]

The bad exponent is \(2+\tau/6>2\), the global IMS cost has exponent \((1+b)/2<1\), and both good branches have the rate displayed in (42). All temporary temperature changes occur inside the input isometry estimates and are restored there; the final numerator and denominator again use the same original \(\beta\).

The actual charge-law argument also applies to this shrinking domain. Under the same second-moment assumption as in (34), the ambient tail estimate is independent of the domain, and

\[
\begin{gathered}
\frac1{N^2}\sum_Ep_E
\left[\log\frac{Z_E^{\mathcal U_{b,N}}(\beta)}{Z_s(\beta)}\right]_+
\le C_{b,m,I,B}N^{-(1-b)/108}\sqrt{L_N}
+\frac{C_{m,I}C_q}{B^2}+\frac{C_q\log d}{BN},\\
\lim_{N\to\infty}\frac1{N^2}\sum_Ep_E
\left[\log\frac{Z_E^{\mathcal U_{b,N}}(\beta)}{Z_s(\beta)}\right]_+=0 .
\end{gathered}
\tag{43}
\]

As before, take \(N\to\infty\) at fixed \(B\), then \(B\to\infty\). The limit is uniform on \(I\) under a uniform second moment and retains the actual fixed-color-deletion charge law.

## Scope

The result covers the entire ordinary Dirichlet region with a fixed positive fourth inertia gap, and also every threshold \(N^{-b}\) with fixed \(0<b<1\). It includes three weak directions, their crossings, and zero eigenvalues. The cross-pair exclusion uses concentration and rank, rather than an incorrect abelian classification by commutant dimension. The original interaction, complete fermion space, mass, and final inverse temperature are retained.

The shrinking-gap assertion is not uniform as \(b\uparrow1\), and no theorem at the endpoint \(b=1\) is claimed. These comparisons estimate neither the actual Gibbs or deleted-corner weight of their domains nor the complementary region below their threshold. The remaining leading rank defect and the prescribed planar, mass-removal, and low-temperature limits are not settled.

## Provenance

The complete entry and problem were reread for continuation 35. Root proposed the rectangular rank mechanism, and the author and the same existing focused reviewer derived and checked the parity-reversed normality estimate that makes its application noncircular. Both checked the child-size split, all rounding constants, and the four-projector alignment. The proof uses the completed rank-free sphere Hardy source and the separately developed shrinking third-gap and four-block transport inputs. The author read both complete new heat inputs, including the gap-explicit parametric inner-union theorem, before adding the shrinking fourth-gap extension. Root and the author separately checked all extension powers. The same focused reviewer then freshly read and verified every paragraph, all 43 numbered displays, both complete new heat inputs, the sphere and domain arguments, and both actual-charge-law passages in the sole [three-weak-charge-heat-review35.md](three-weak-charge-heat-review35.md). The author and root each read the complete final mathematical source; the author also read the complete sole review. This records shared development followed by complete verification, without claiming blind independent discovery.
