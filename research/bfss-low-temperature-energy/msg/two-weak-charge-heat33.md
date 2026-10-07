# Growing charge with two weak inertia directions

## Statement

Fix \(m,g,B_*>0\) and \(I=[\beta_-,\beta_+]\Subset(0,\infty)\). At rank \(N\), retain the original Hamiltonian, scalar mass, complete fermion fiber \(\mathscr F_N\), and trace-orthonormal real matrix coordinates. Write \(d=N^2-1\), and let the eigenvalues of \(\mathcal I_X=\sum_{J=1}^9\operatorname{ad}_{X_J}^2\) on traceless Hermitian matrices be increasing. For an irreducible carrier \(E\) in the stated range, set

\[
\begin{gathered}
\mathcal U_g=\{X:\lambda_3(\mathcal I_X)>g\},\qquad
\mathscr H_E^{\mathcal U_g}
=[L^2(\mathcal U_g)\otimes\mathscr F_N\otimes E]^{SU(N)},\\
Z_E^{\mathcal U_g}(\beta)
=\operatorname{Tr}_{\mathscr H_E^{\mathcal U_g}}
e^{-\beta H_{E,m}^{\mathcal U_g}},\qquad
E\subset\operatorname{ad}^{\otimes s},\quad 1\le s\le B_*N,\\
\boxed{\displaystyle
\sup_{\beta\in I}\log\frac{Z_E^{\mathcal U_g}(\beta)}{Z_s(\beta)}
\le C_{m,g,I,B_*}N^{71/36}\sqrt{\log(100N)}
\qquad(N\ge N_{m,g,I,B_*}).}
\end{gathered}
\tag{1}
\]

Every restriction in (1) is the ordinary Dirichlet form of the original componentwise Hamiltonian. The numerator is a multiplicity trace, without an additional carrier factor or division by \(\dim E\). The denominator is the unrestricted original full-singlet trace at the same rank, mass, and final temperature. The trivial carrier follows by Dirichlet min--max.

The new estimate covers the entire actual third-gap region. A direction in its weak plane with small operator norm gives a large kinetic floor through an auxiliary circle-bundle inequality. If every direction in that plane has large operator norm, two successive spectral cuts place the tuple inside the canonical growing-small-block tube. The larger second-eigenvalue branch uses an explicit further specialization of the gap-uniform estimates in the preceding one-weak proof.

We use the established componentwise coercivity and degree bound

\[
H_{N,m}+B_N\ge T+V+\frac12M_m,\qquad
T=-\frac{\Delta_X}{2N},\qquad
B_N=\frac{32d}{m^2},\qquad
\log\dim E\le s\log d.
\tag{2}
\]

Here \(M_m=Nm^2R_X^2/2\), where \(R_X^2=\sum_J\operatorname{Tr}X_J^2\).

The parameters for the global partition are

\[
\varepsilon=N^{-2/3},\qquad
K=2^{-8}N^{5/12},\qquad
L_N=\log(100N).
\tag{3}
\]

Only sufficiently large \(N\) is used. In particular \(K\ge1\), \(N\ge512K\), \(2\varepsilon<g/16\), and \(2K\varepsilon/g\le2^{-50}\). All constants in the fixed-gap parts may depend on \(g\).

## Weak-plane connection

On \(\lambda_2<g/16\) inside \(\mathcal U_g\), let \(P=P(X)\) be the smooth real spectral projection onto the lowest two-dimensional eigenspace \(S_X\). There is no assumption that these two eigenvalues are distinct. Consider its unit-circle bundle, equipped with the metric connection induced by orthogonal projection of the ambient derivative and normalized circle measure \(d\nu_X\).

In a local orthonormal frame \(V:\mathbb R^2\to S_X\), write

\[
H=V^*\mathcal I_XV,\qquad Q=1-P,\qquad
Z_\alpha=Q\partial_\alpha V,\qquad
C=\sum_\alpha Z_\alpha^*Z_\alpha,\qquad
D=\sum_\alpha Z_\alpha^*\mathcal I_XZ_\alpha.
\tag{4}
\]

Here \(\alpha\) ranges over all \(9d\) original coordinates. The operator \(\mathcal I_X\) in \(D\) acts on \(Q\), where it is at least \(g\). The quantities in (4) transform by orthogonal conjugation when the local frame changes.

Let \(\nabla^h\) denote horizontal differentiation on the circle bundle and the corresponding covariant derivative on \(H\). The first derivative is \(\nabla_\alpha H=V^*(\partial_\alpha\mathcal I_X)V\). Differentiating this identity once more covariantly and using \(Q(\partial_\alpha\mathcal I_X)V=Z_\alpha H-\mathcal I_XZ_\alpha\) gives

\[
\begin{aligned}
\Delta^h H
&=V^*(\Delta_X\mathcal I_X)V
 +\sum_\alpha
\left[Z_\alpha^*(\partial_\alpha\mathcal I_X)V
 +V^*(\partial_\alpha\mathcal I_X)Z_\alpha\right]\\
&=36N I_2+\{C,H\}-2D .
\end{aligned}
\tag{5}
\]

The connection terms are included in this covariant identity; no second derivative of a chosen weak eigenvector is omitted.

At the point of calculation choose an inertia eigenbasis in \(S_X\), with eigenvalues \(\lambda_a\), \(a=1,2\). The [strong spectral contraction, (11)](global-inertia-hardy27.md#strong-spectral-contraction), applied to the complementary spectral projection, gives

\[
\begin{gathered}
\sum_{\alpha,j>2}
\frac{|\langle t_j,(\partial_\alpha\mathcal I_X)t_a\rangle|^2}
{\lambda_j-\lambda_a}
\le\frac{24}{5}N,\\
D_{aa}=
\sum_{\alpha,j>2}
\frac{\lambda_j|\langle t_j,(\partial_\alpha\mathcal I_X)t_a\rangle|^2}
{(\lambda_j-\lambda_a)^2}
\le\frac{128}{25}N,\\
0\le D\le\frac{256}{25}NI_2,\qquad
0\le C\le\frac{256}{25g}NI_2.
\end{gathered}
\tag{6}
\]

The second line uses \(\lambda_j/(\lambda_j-\lambda_a)\le16/15\); the third uses the trace of the positive \(2\times2\) matrix \(D\), followed by \(D\ge gC\). This proof is valid at a repeated low eigenvalue as well.

For a horizontal unit vector \(v\in S_X\), put \(E(X,v)=\langle v,\mathcal I_Xv\rangle\). Horizontal motion has \(\partial_\alpha v\perp S_X\), so its first derivative contains only \(\langle v,(\partial_\alpha\mathcal I_X)v\rangle\). The ordinary commutator derivative and (5)--(6) yield

\[
\begin{gathered}
0\le E\le\lambda_2,\qquad
\Delta^h E\ge
\left(36-\frac{512}{25}-\frac{32}{25}\right)N
=\frac{356}{25}N,\\
|\nabla^h E|^2\le16\|v\|_{\mathrm{op}}^2 E,\qquad
|\nabla^h E|^2\le8E .
\end{gathered}
\tag{7}
\]

The anticommutator in (5) is not assumed positive: its lower bound is \(-2\|C\|\|H\|I_2\), and \(\|H\|\le g/16\), which accounts for the term \(32N/25\).

For \(\delta>0\), let \(F_\delta=\log(E+\delta)\). For \(N\ge2\), (7) implies

\[
\Delta^h F_\delta\ge\frac{10N}{E+\delta},\qquad
|\nabla^h F_\delta|^2
\le\frac{256}{K(E+\delta)}
\quad\text{where }\|v\|_{\mathrm{op}}\le4/\sqrt K.
\tag{8}
\]

Indeed \(356N/25-8\ge10N\). With the positive scalar function \(\phi_\delta=(E+\delta)^{-5NK/256}\), the corresponding ground-state potential is

\[
-\frac{\Delta^h\phi_\delta}{\phi_\delta}
\ge\frac{25N^2K}{256(E+\delta)}
\quad\text{on that same subset.}
\tag{9}
\]

The horizontal ground-state identity uses precisely the measure \(dX\,d\nu_X(v)\). In a local circle coordinate, a horizontal vector field has the form \(D_\alpha=\partial_\alpha-a_\alpha(X)\partial_\theta\); it has zero divergence for \(dX\,d\theta\). Orthogonal frame changes preserve normalized circle measure, including orientation reversal. Therefore \(D_\alpha^*=-D_\alpha\), and integration by parts gives the ordinary scalar ground-state identity with \(\sum_\alpha|D_\alpha f|^2\). Curvature does not require commuting these vector fields. Compactly supported local calculations glue to the bundle identity. No vertical kinetic term is asserted or needed.

## Diffuse-plane kinetic floor

Define the gauge-invariant concentration quantity

\[
\mu(X)=\min_{\substack{v\in S_X\\\|v\|_{\mathrm{HS}}=1}}
\|v\|_{\mathrm{op}}.
\tag{10}
\]

This minimum is taken over the whole weak-plane circle, without a selected minimizing direction. On the open set
\(\mathcal D_{\rm bad}=\{\lambda_3>g,\ \lambda_2<2\varepsilon,\ \mu<2/\sqrt K\}\),
choose a scalar Lipschitz cutoff \(\zeta\), equal to one on \([0,3]\), zero on \([4,\infty)\), with \(0\le\zeta\le1\) and \(|\zeta'|\le2\). Set

\[
\chi(X,v)=\zeta(\sqrt K\|v\|_{\mathrm{op}}),\qquad
A(X)=\int\chi(X,v)^2\,d\nu_X(v),\qquad
w(X,v)=\frac{\chi(X,v)}{\sqrt{A(X)}},\qquad
A(X)\ge\frac1{\pi\sqrt K}.
\tag{11}
\]

For the last inequality, choose any minimizing unit vector at the point. The operator norm is one-Lipschitz along the unit circle in its angular distance. On the arc of angular radius \(K^{-1/2}\) about that vector, the operator norm is below \(3/\sqrt K\), so \(\chi=1\). This establishes the pointwise lower bound without differentiating a minimizer.

The normalized lift has an exact Fisher identity. Parallel circle measure and \(\int w^2\,d\nu_X=1\) give

\[
\begin{aligned}
\int wD_\alpha w\,d\nu_X&=0,\\
\int|\nabla^h w|^2\,d\nu_X
&=\frac1A\int|\nabla^h\chi|^2\,d\nu_X
 -\frac{|\nabla A|^2}{4A^2}\\
&\le\frac{1024\pi}{25}\frac{NK^{3/2}}g.
\end{aligned}
\tag{12}
\]

Here horizontal differentiation of \(\|v\|_{\rm op}\) costs at most the Hilbert--Schmidt norm of the horizontal ambient motion. The squared row is bounded by \(\langle v,Cv\rangle\le256N/(25g)\). Multiplication by \(|\zeta'|\sqrt K\) and (11) gives the final line.

For any compactly supported coefficient-valued test \(f\) in \(\mathcal D_{\rm bad}\), the function \(wf\) is an isometric lift. Its horizontal energy obeys

\[
\frac1{2N}\int|\nabla^h(wf)|^2\,dX\,d\nu_X
=T[f]+\frac1{2N}\int\|f(X)\|^2
 \int|\nabla^h w|^2\,d\nu_X\,dX
\le T[f]+\frac{512\pi}{25}\frac{K^{3/2}}g\|f\|^2.
\tag{13}
\]

The cross term vanishes by the first line of (12), including for arbitrary full fermion and carrier coefficients. Apply (9) through the horizontal ground-state identity to \(wf\), then let \(\delta\downarrow0\). On its support \(E\le2\varepsilon\). This proves the original, unlifted Dirichlet floor

\[
\boxed{\displaystyle
T[f]\ge
\left[\frac{25NK}{1024\varepsilon}
-\frac{512\pi}{25}\frac{K^{3/2}}g\right]\|f\|^2
=:\Lambda_N\|f\|^2,\qquad
\Lambda_N\ge c_gN^{25/12}
}
\tag{14}
\]

for all sufficiently large \(N\), with the parameters (3).

Lipschitz bundle cutoffs can first be approximated on a compact base support. For each fixed positive regularizer, \(\phi_\delta\) is smooth even where \(E=0\). The identity is componentwise; monotone convergence and ordinary Dirichlet form closure give (14) on \(H_0^1(\mathcal D_{\rm bad})\) with the complete coefficient space. No set \(\lambda_1=0\), no internal eigenvalue crossing, and no circle direction is removed from the physical form domain. The circle lift proves a kinetic inequality only; there is no trace over an added circle Hamiltonian and no circle multiplicity factor.

The same parallel-transport argument controls the scalar cutoff variable itself. Taking infima over the parallel transported unit circles in both directions, and then applying the almost-everywhere differentiation theorem for Lipschitz functions, gives

\[
|\nabla\mu|^2\le\|C\|\le\frac{256}{25g}N .
\tag{15}
\]

Thus neither the floor nor its subsequent IMS partition needs a smooth minimizing direction.

## Concentrated-plane rounding

We now give a quantitative geometric implication. Suppose
\(\lambda=\lambda_2(X)\), \(\lambda_3(X)\ge g\), \(K\ge1\), \(N\ge512K\),
\(\mu(X)>1/\sqrt K\), and \(K\lambda/g\le2^{-50}\).
Choose a unit \(t\in S_X\) maximizing \(\operatorname{Tr}t^3\) on that circle. Put \(a=\operatorname{Tr}t^3\ge0\), \(M=\|t\|_{\rm op}\), and \(q=t^2-at-I/N\). Stationarity gives \(q\perp(\mathbb RI\oplus S_X)\). Since the inertia preserves \(S_X\), the residual satisfies the sharper exact identity

\[
\mathcal E_X(q)
=\mathcal E_X(t^2)-a^2\mathcal E_X(t)
\le4M^2\mathcal E_X(t)\le4M^2\lambda,\qquad
\|q\|_{\rm HS}^2\le4M^2\lambda/g.
\tag{16}
\]

Here \(\mathcal E_X(z)=\sum_J\|[X_J,z]\|_{\rm HS}^2\). The first equality uses \(P_{S_X}(t^2)=at\); \(t\) need not be an inertia eigenvector.

The two-root argument in [rank-adapted rounding, (9)--(12)](high-charge-one-weak-heat30.md#rank-adapted-rounding) now applies verbatim to this residual with energy budget \(\lambda\). For clarity, the root separation \(\Delta=(a^2+4/N)^{1/2}\) obeys \(M<2\Delta\), the total squared nearest-root error is at most \(64\lambda/g\), and both roots are occupied. The resulting projectors \(P_0,Q_0\), of ranks \(p_0,q_0\), give

\[
\frac{p_0q_0}{N}\le16K,\qquad
\min(p_0,q_0)\le32K,\qquad
B_0=P_0XP_0+Q_0XQ_0,\qquad
\|X-B_0\|^2\le64K\lambda.
\tag{17}
\]

For example, \(M\ge2\Delta\) would force \(M^2\le1024\lambda/(49g)<1/K\), contradicting the concentration assumption. The total assignment error gives a nonzero traceless block-scalar projection of norm at least \((1-64\lambda/g)^{1/2}\); its gap is at least \(1/(4\sqrt K)\). Opposite-cluster entries of \(t\) differ by at least half this block-scalar gap, which proves (17). These are precisely the estimates that avoid a factor \(N\) in the displacement.

Take a nearest point \(B\) to \(X\) in the entire two-block reducible locus and put \(Y=X-B\), \(\rho=\|Y\|\). Such a minimum exists by compactness of each proper Grassmannian and the finite union of possible ranks. Its chosen minimizing two-block flag gives cross-block \(Y\), and orbit stationarity gives \(\sum_J[B_J,Y_J]=0\). Moreover

\[
\rho^2\le64K\lambda,\qquad
G_B:=\lambda_3(B)\ge(\sqrt g-2\rho)^2>g/2.
\tag{18}
\]

The full commutant of \(B\) is either \(\mathbb C^2\) or \(\mathbb C^3\). On the cross-block Hermitian color space of the chosen flag, \(\mathcal I_B\ge G_B\): that restriction is a complex-linear operator viewed over the reals, so every cross eigenvalue has even real multiplicity, while the flag already supplies a traceless scalar zero mode. A cross eigenvalue below \(G_B=\lambda_3(B)\) is therefore impossible.

Write an arbitrary color matrix as \(u=d+c\), block diagonal plus cross-block. The exact normality calculation in [three-block rounding, (12)--(13)](three-block-inertia-rounding26.md#normality-transfer) gives

\[
\mathcal E_X(d+c)
\ge a_0\mathcal E_B(d)+\frac{G_B}{2}\|c\|_{\rm HS}^2,
\qquad
a_0=1-\frac{32\rho^2}{G_B}\ge\frac34.
\tag{19}
\]

This statement uses the chosen two-block flag only and applies to both commutant cases. Briefly, the two mixed real sums in the expanded energy are equal by normality and Jacobi; each is at most \(2\rho\sqrt{\mathcal E_B(d)}\|c\|\). Completing the square against the cross gap proves (19).

For \(u\in S_X\), the diagonal projection is injective and has dimension two. Min--max and (19), with \(2\lambda/G_B\le1/4\), imply

\[
\lambda_2(B)\le
\frac{\lambda}{a_0(1-2\lambda/G_B)}
\le2\lambda<G_B.
\tag{20}
\]

Let \(S_B\) be this entire two-dimensional low spectral space of \(B\). It is block diagonal. For every unit \(u\in S_X\), (19) bounds the squared cross component by \(2\lambda/G_B\), and the squared diagonal component orthogonal to \(S_B\) by \(\lambda/(a_0G_B)\). Thus the two equal-dimensional planes satisfy

\[
\begin{gathered}
\|(1-P_{S_B})P_{S_X}\|^2\le4\lambda/G_B,\\
\text{every unit }w\in S_B\text{ is within }
4\sqrt{\lambda/g}\text{ of a unit }u\in S_X,\\
\min_{\substack{w\in S_B\\\|w\|_{\rm HS}=1}}\|w\|_{\rm op}
>\frac1{\sqrt K}-4\sqrt{\lambda/g}
\ge\frac1{2\sqrt K}.
\end{gathered}
\tag{21}
\]

For the middle line, equal-rank orthogonal projections have the same maximal principal angle in either direction; normalizing the projection of \(w\) into \(S_X\) costs at most \(\sqrt2\) times its orthogonal error. This transfer retains \(\sqrt{\lambda/g}\), rather than the larger displacement scale \(\sqrt{K\lambda/g}\).

If the commutant is \(\mathbb C^3\), \(S_B\) is its traceless central plane. Let the block ranks be \(n_0\ge n_1\ge n_2\). The normalized central cut isolating the block of rank \(n_1\le N/2\) has operator norm at most \(1/\sqrt{n_1}\). Equation (21) forces \(n_1\le4K\), and hence \(n_1+n_2\le8K\). In this case \(B\) itself is already a suitable three-block competitor.

If the commutant is \(\mathbb C^2\), write its two ranks as \(p\le q\). Its normalized relative scalar lies in \(S_B\), with squared operator norm \(q/(Np)\le1/p\). Therefore

\[
p\le4K.
\tag{22}
\]

No matching of the first cut's ranks with these nearest-point ranks is required.

The second eigenvalue of \(B\) is now positive and simple. It belongs to the traceless color space of one child, because the cross spectrum is at least \(G_B\). Its normalized eigenvector \(w\) and child spectrum obey

\[
\lambda_1^{\rm child}\le2\lambda,\qquad
\lambda_2^{\rm child}\ge G_B,\qquad
\|w\|_{\rm op}\ge\frac1{2\sqrt K}.
\tag{23}
\]

Apply the one-weak rank-adapted two-root construction in that child with parameter \(K_{\rm child}=4K\). The smallness hypothesis follows from \(K\lambda/g\le2^{-50}\). It gives a smaller child block of rank at most \(128K\) and squared displacement at most \(512K\lambda\). This second displacement is block diagonal in the first minimizing flag, and hence orthogonal to \(Y\). Consequently there is a three-block tuple \(C_3\) with

\[
\|X-C_3\|^2\le576K\lambda,\qquad
\text{sum of its two smaller block ranks}\le132K.
\tag{24}
\]

If the split occurs in the rank-\(p\) child, the smaller total is at most \(p\le4K\). If it occurs in the rank-\(q\) child, the other small block has rank at most \(128K\); \(N\ge512K\) makes the remaining block uniquely largest. The earlier \(\mathbb C^3\) case satisfies the same bounds.

Finally minimize over the entire three-block reducible locus, obtaining \(B_3\), and set \(Y_3=X-B_3\). Both \(C_3\) and \(B_3\) have third inertia eigenvalue at least \((\sqrt g-2\sqrt{576K\lambda})^2>g/2\), and are regular three-block tuples. They are within \(2\sqrt{576K\lambda}\) of each other. Conditional expectation of the three minimal projectors of \(B_3\) onto the commutant of \(C_3\), followed by rounding at \(1/2\), is the [projector alignment argument, (18)--(21)](three-block-inertia-rounding26.md#projector-alignment). Its aggregate squared expectation error is at most \(16(576K\lambda)/g<1/4\). The rounded projections are the three minimal projectors of \(C_3\), up to permutation, and each projector distance is below one. Their ranks therefore agree. This argument does not require the competitor displacement \(X-C_3\) to be normal.

Nearest-point stationarity at \(B_3\) supplies true three-block normality. We have proved

\[
\begin{gathered}
X=B_3+Y_3,\qquad
\lambda_3(B_3)>g/2,\qquad
\operatorname{Comm}(B_3)=\mathbb C^3,\\
\|Y_3\|^2\le576K\lambda,\qquad
Y_3\text{ cross-block},\qquad
\sum_J[B_{3,J},Y_{3,J}]=0,\\
\text{sum of the two smaller ranks of }B_3\le132K.
\end{gathered}
\tag{25}
\]

For the parameters (3), \(132K<N^{5/12}\) and \(576K(2\varepsilon)<(g/2)/1024^2\) at sufficiently large rank. The [global unordered tube theorem](three-block-inertia-rounding26.md#general-block-count) therefore places the whole concentrated branch in the canonical open tube

\[
\begin{gathered}
\mathcal D_{\rm tube}
=\{\lambda_3>g,\ \lambda_2<2\varepsilon,\ \mu>1/\sqrt K\}
\subset\Omega_{-,g/2}^{(N)},\\
\Omega_{-,G}^{(N)}
=\left\{B+Y:
\begin{array}{l}
\operatorname{Comm}(B)=\mathbb C^3,\quad
\lambda_3(B)>G,\quad n_1+n_2\le N^{5/12},\\
Y\in N_B\mathcal B,\quad |Y|<\sqrt G/1024
\end{array}
\right\}.
\end{gathered}
\tag{26}
\]

Here \(\mathcal B\) is the regular three-block base with the displayed gap and rank conditions; its two smaller blocks are unordered. Every choice made during the two-cut argument was only a competitor used to prove this inclusion. The final nearest base is globally unique and smooth on the larger tube. No derivative of a cubic maximizer, an intermediate flag, or an ordering of block ranks enters the physical partition.

## Smaller second-gap comparison

We need the comparison on the actual upper branch \(\{\lambda_2>\varepsilon\}\). This requires a further explicit parameter choice, rather than inserting \(\varepsilon\) into an unspecified gap-dependent constant.

Use the pre-specialization, gap-uniform inequalities in [the shrinking-gap proof, (5)--(17)](shrinking-gap-charge-heat31.md). Set

\[
\begin{gathered}
g_1=N^{-2/3},\qquad K_1=N^{2/9},\qquad
h_1=2^{-40}g_1/K_1=2^{-40}N^{-8/9},\\
a_1=N^{-13/36},\qquad
\eta_1=N^{-1/36},\qquad
\frac{a_1}{\sqrt{g_1}}=N^{-1/36},\\
\gamma_{\rm t}=\frac{a_1^2}{64K_1}
=\frac1{64}N^{-17/18},\qquad
\epsilon_{\rm h}=N^{-1/18}\sqrt{L_N},\qquad
\epsilon_{\rm t}=N^{-1/36}\sqrt{L_N}.
\end{gathered}
\tag{27}
\]

The one-weak spectral partition at this \(g_1\) has a bad kinetic floor comparable to \(NK_1^2/g_1\), IMS cost \(O(K_1/g_1)\), a high branch with actual gap \(h_1\), and a canonical two-block radial branch with actual transported gap \(\gamma_{\rm t}\). The cited uniform inequalities retain, for the latter branch and for subsequent carrier absorption, respectively,

\[
\begin{aligned}
H[U_{a_1}f]
&\le[1+C_m(a_1/\sqrt{g_1}+\eta_1+a_1)]H_E[f]\\
&\quad+C_m\left[
(a_1/\sqrt{g_1}+\eta_1+a_1)N^2
+(1+\eta_1^{-1})\frac{NK_1}{g_1}
+a_1N^{3/2}\right]\|f\|^2,\\
\mathbb H_{\rm out}[\mathcal W_{E,\gamma}f]
&\le(1+\epsilon+C/N)H_E[f]
+C\left[\epsilon N^2+NL_N
+(1+\epsilon^{-1})\frac{NL_N}{\gamma}\right]\|f\|^2 .
\end{aligned}
\tag{28}
\]

The second inequality is used at \((\gamma,\epsilon)=(h_1,\epsilon_{\rm h})\) or \((\gamma_{\rm t},\epsilon_{\rm t})\); \(C\) may depend on \(m,I,B_*\), but contains no omitted dependence on \(g_1\). It includes the complete carrier and ancillary label energy. The explicit orders are

\[
\begin{gathered}
\frac{NK_1^2}{g_1}=N^{19/9},\qquad
\frac{K_1}{g_1}=N^{8/9},\qquad
\frac{NK_1}{g_1\eta_1}=N^{23/12},\\
\left(\frac{a_1}{\sqrt{g_1}}+\eta_1\right)N^2=2N^{71/36},
\qquad a_1N^2=N^{59/36},\\
\epsilon_{\rm h}^{-1}\frac{NL_N}{h_1}
=2^{40}N^{35/18}\sqrt{L_N},\qquad
\epsilon_{\rm t}^{-1}\frac{NL_N}{\gamma_{\rm t}}
=64N^{71/36}\sqrt{L_N}.
\end{gathered}
\tag{29}
\]

All chosen inverse gaps are fixed powers of rank. Thus the source's shell parameter still obeys \(\log P_{R_j}\le C(L_N+j)\), its label heat sum is at most one at inverse temperature at least \(\beta_-/2\), and its mean label energy is bounded by \(C(NL_N+R_X^2)\). The radial tube condition \(a_1=o(\sqrt{g_1})\), the full Jacobian and moving-normal estimates in (28), and the stated Young parameters retain every geometric allowance. The original interaction cost and mass control are included in the first inequality of (28).

The ordinary Dirichlet domain argument of that source applies at each fixed \(N\): radial translation, its zero trace at the translated origin, compact-base approximation, locally finite shells, and ambient zero extension are unchanged. No uniform capacity or boundary regularity constant is introduced. Min--max through the two isometries, the original fixed-mass full-singlet energy bound on \([\beta_-/2,\beta_+]\), and the three-cutoff IMS assembly therefore give the concrete specialization

\[
\boxed{\displaystyle
\sup_{\beta\in I}\log
\frac{Z_E^{\{\lambda_2>N^{-2/3}\}}(\beta)}{Z_s(\beta)}
\le C_{m,I,B_*}N^{71/36}\sqrt{L_N}.}
\tag{30}
\]

In this assembly the bad summand has logarithm at most
\(-c_I N^{19/9}+C_{m,I,B_*}N^2\), while the upper and transported branches have the allowances in (29). The temperature is restored only after the variational comparison, exactly as in the cited proof. This establishes (30) from explicit uniform estimates, without claiming uniformity of its earlier specialized conclusion.

For the tube in (26), the independently checked [growing three-block theorem](growing-three-block-charge-heat33.md) applies with fixed base gap \(G=g/2\). Its complete union, including every allowed unordered rank type, satisfies

\[
\sup_{\beta\in I}\log
\frac{Z_E^{\Omega_{-,g/2}^{(N)}}(\beta)}{Z_s(\beta)}
\le C_{m,g,I,B_*}N^{47/24}\sqrt{L_N}.
\tag{31}
\]

This input retains the complete moving connection, three-cycle Jacobian, original signed interaction, coefficient fiber, and same-temperature denominator. Its source is precisely the ordinary canonical tube in (26), with no additional rank-label sum.

## Global partition and heat

Choose a smooth nondecreasing angle \(\vartheta\), zero below one, equal to \(\pi/2\) above two, and with \(|\vartheta'|\le2\). On \(\mathcal U_g\), set

\[
\begin{gathered}
\theta_\lambda=\vartheta(\lambda_2/\varepsilon),\qquad
\theta_\mu=\vartheta(\sqrt K\,\mu),\\
\chi_{\rm bad}=\cos\theta_\lambda\cos\theta_\mu,\qquad
\chi_{\rm tube}=\cos\theta_\lambda\sin\theta_\mu,\qquad
\chi_{\rm high}=\sin\theta_\lambda,\qquad
\sum_j\chi_j^2=1.
\end{gathered}
\tag{32}
\]

The factors involving \(\mu\) are used only on \(\lambda_2<2\varepsilon<g/16\). Extend both low products by zero beyond that set. This defines globally invariant locally Lipschitz cutoffs without extending the weak plane through a third-eigenvalue crossing.

The eigenvalue gradient bound \(|\nabla\lambda_2|^2\le8\lambda_2\) holds almost everywhere, including internal crossings. The angular cancellation and (15) imply the complete physical IMS bound

\[
\begin{aligned}
\sum_j|\nabla\chi_j|^2
&=|\nabla\theta_\lambda|^2
+\cos^2\theta_\lambda|\nabla\theta_\mu|^2
\le\frac{64}{\varepsilon}+\frac{1024}{25}\frac{NK}{g},\\
0\le W_{\rm IMS}
&=\frac1{2N}\sum_j|\nabla\chi_j|^2
\le w_N:=\frac{32}{N\varepsilon}
+\frac{512}{25}\frac K g
=O_g(N^{5/12}).
\end{aligned}
\tag{33}
\]

The three nonzero supports lie respectively in \(\mathcal D_{\rm bad}\), \(\mathcal D_{\rm tube}\), and
\(\mathcal D_{\rm high}=\mathcal U_g\cap\{\lambda_2>\varepsilon\}\).
For compact source tests, the positive truncations \((\chi_j-\delta)_+\) have compact support inside the indicated open branch. Lipschitz convergence in the kinetic form follows from (33) and the vanishing weak gradient almost everywhere on a zero set. Domination controls the multiplication forms. Source form approximation and gauge averaging then put every cutoff product in its full ordinary branch Dirichlet domain. No boundary regularity is assumed.

On the bad branch, splitting off half the kinetic floor (14) in (2) leaves the ambient scalar oscillator:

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
\tag{34}
\]

The last line uses the original physical Gaussian-vacuum lower bound \(Z_s(\beta)\ge e^{-C_{m,I}N^2}\). The carrier dimension appears only in the ambient upper bound. This is an actual Dirichlet heat estimate; no moment of a charged Gibbs state is assumed.

The geometric inclusion (26) and the actual upper-branch inclusion allow ordinary zero extension, followed by Dirichlet min--max. Equations (30)--(31) give

\[
\begin{aligned}
\log\frac{Z_E^{\mathcal D_{\rm tube}}(\beta)}{Z_s(\beta)}
&\le C_{m,g,I,B_*}N^{47/24}\sqrt{L_N},\\
\log\frac{Z_E^{\mathcal D_{\rm high}}(\beta)}{Z_s(\beta)}
&\le C_{m,I,B_*}N^{71/36}\sqrt{L_N}.
\end{aligned}
\tag{35}
\]

Finally the cutoff map into the direct sum of the three original Dirichlet spaces is an isometry. Exact IMS gives its direct-sum form at most \(H_{E,m}^{\mathcal U_g}+w_N\). Variational min--max therefore proves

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
+e^{C_{m,g,I,B_*}N^{47/24}\sqrt{L_N}}
+e^{C_{m,I,B_*}N^{71/36}\sqrt{L_N}}
\right]\\
&\le C_{m,g,I,B_*}N^{71/36}\sqrt{L_N}.
\end{aligned}
\tag{36}
\]

This is (1). Every exponential comparison here is variational min--max, rather than operator monotonicity of the exponential. There are exactly three physical IMS branches, and no sum over cubic cuts, weak-plane directions, block flags, or unordered rank types.

## Actual charge law and scope

The theorem also controls the weighted local heat defect for any probability law \(p_E\) with a realizing adjoint degree \(q_E\) satisfying \(\sum_Ep_Eq_E^2\le C_qN^2\), where \(q_E=0\) for the trivial carrier. For arbitrary degree, (2) and the singlet trial give
\([\log(Z_E^{\mathcal U_g}/Z_s)]_+\le C_{m,I}N^2+q_E\log d\).
Splitting at \(q_E=BN\), with fixed \(B\ge1\), and using (1) on the head gives

\[
\begin{gathered}
\frac1{N^2}\sum_Ep_E
\left[\log\frac{Z_E^{\mathcal U_g}(\beta)}{Z_s(\beta)}\right]_+
\le C_{m,g,I,B}N^{-1/36}\sqrt{L_N}
+\frac{C_{m,I}C_q}{B^2}
+\frac{C_q\log d}{BN},\\
\lim_{N\to\infty}\frac1{N^2}\sum_Ep_E
\left[\log\frac{Z_E^{\mathcal U_g}(\beta)}{Z_s(\beta)}\right]_+=0.
\end{gathered}
\tag{37}
\]

The order is \(N\to\infty\) at fixed \(B\), followed by \(B\to\infty\). Uniformity on \(I\) follows from a uniform second moment. The [actual deleted-corner charge-length bound and adjoint realization](../work/screening-control.md#charge-length) supply this hypothesis for a fixed number of deleted colors, after relabeling the corner rank. This retains the actual charge law and imposes no hard cutoff on it.

The result covers every original configuration with a fixed positive third inertia eigenvalue through an ordinary Dirichlet comparison. It retains both weak directions, their crossings and zero eigenvalues, the complete fermion space, original interaction and mass, and the same final inverse temperature. It neither estimates the actual Gibbs or corner weight of \(\mathcal U_g\) nor controls \(\lambda_3\le g\). The remaining leading rank defect and the prescribed planar, mass-removal, and low-temperature limits are not settled.

## Provenance

The complete entry and problem were reread. The proof was developed collaboratively in continuation 33: the same existing focused reviewer contributed the horizontal circle-bundle Hardy argument and independently checked the rank-adapted two-cut geometry; root supplied and checked the further shrinking-gap parameter choice and independently checked the bundle identity. The author read the complete geometric, one-weak, shrinking-gap, and growing-three-block source inputs cited above. The fresh full-source verification passed and is recorded in the sole [two-weak-charge-heat-review33.md](two-weak-charge-heat-review33.md), including the complete growing-three-block and shrinking-gap inputs and the actual charge-length application. The author and root also read and passed the complete source and sole review. This records shared development followed by complete verification, without claiming blind independent discovery.
