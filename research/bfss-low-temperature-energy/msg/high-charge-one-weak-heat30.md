# Growing charge with one weak inertia

For every irreducible external representation of adjoint degree \(O(N)\), the original charged multiplicity trace on the actual region \(\lambda _2(\mathcal I_X)>g\), with fixed \(g>0\), is bounded by the original same-rank full-singlet trace at logarithmic cost \(O(N^{23/12}\sqrt{\log N})=o(N^2)\). The region is not a prescribed block tube. A spectral partition covers it completely, including configurations where the weak eigenvector does not identify a small block.

The new partition uses the operator norm of the lowest inertia eigenvector. A delocalized eigenvector gives an enhanced Hardy penalty and an exponentially small Dirichlet heat trace. A localized eigenvector, together with a sufficiently small eigenvalue, gives a rank-adapted two-block rounding. Radial expansion on the resulting canonical normal tube then permits the complete growing carrier to be absorbed by the covariant word frame. Every original fermion mode and interaction remains present.

The complete [entry](../ENTRY.md) and [problem](../input/problem.md) were reread. Root proposed separating small and large block ranks after the preceding radial theorem. Lacia developed the operator-norm dichotomy, enhanced low-spectrum Hardy bound, and rank-adapted rounding; root and the same existing focused reviewer independently checked their constants during development. Root supplied the final parameter balance and heat-assembly checks; root and the strategy branch checked the final actual-charge-law corollary. The proof reuses the [low spectral logarithm](global-inertia-hardy27.md), [two-block rounding and nearest-point argument](one-weak-inertia-heat25.md), [global unordered tube theorem](three-block-inertia-rounding26.md#general-block-count), and [radial transfer with the full carrier frame](radial-charge-transfer29.md). Root read the complete 33-display source and its final scope. The same existing focused reviewer completed the sole [full-file review](high-charge-one-weak-heat-review30.md), covering every paragraph, all 33 displays, the full form domains, and the final scope. No mathematical correction was required. This records a complete audit of shared development, without claiming blind discovery.

## Statement

Let \(N\ge3\), \(d=N^2-1\), \(m,g,B_*>0\), and \(I=[\beta_-,\beta_+]\Subset(0,\infty)\). All these parameters except \(N\) are fixed. Let \(E\) be an irreducible representation with a fixed isometric intertwiner into \({\rm ad}^{\otimes s}\), where \(1\le s\le B_*N\). For all sufficiently large \(N\), the theorem is

\[
\begin{gathered}
\mathcal D_g=\{X:\lambda_2(\mathcal I_X)>g\},\qquad
\mathcal I_X=\sum_{I=1}^9{\rm ad}_{X_I}^2,\\
\mathscr H_E^{\mathcal D_g}
 =[L^2(\mathcal D_g)\otimes\mathscr F_N\otimes E]^{SU(N)},
\qquad
Z_E^{\mathcal D_g}(\beta)
 ={\rm Tr}_{\mathscr H_E^{\mathcal D_g}}
 e^{-\beta H_{E,m}^{\mathcal D_g}},\\
\boxed{\displaystyle
\sup_{\beta\in I}
\log\frac{Z_E^{\mathcal D_g}(\beta)}{Z_s(\beta)}
\le C_{m,g,I,B_*}\,
N^{23/12}\sqrt{\log(100N)}.}
\end{gathered}
\tag{1}
\]

The numerator uses the ordinary Dirichlet restriction of the original Hamiltonian, componentwise on \(E\). It is the multiplicity trace of the invariant tensor product displayed in (1), with neither division by \(\dim E\) nor an additional carrier factor. The denominator is the original unrestricted full-singlet partition function at the same rank, mass, and temperature. The trivial representation also satisfies (1), directly by Dirichlet min--max. Constants are uniform over the stated representation family.

Write \(R_X^2=\sum_I{\rm Tr}X_I^2\), \(T=-\Delta_X/(2N)\), and \(M_m=Nm^2R_X^2/2\). The established ambient coercivity, valid with any coefficient space, and the elementary degree bound are

\[
H_{N,m}+B_N\ge T+V+\frac12M_m,\qquad
B_N=\frac{32d}{m^2},\qquad
\log\dim E\le s\log d\le C_{B_*}N\log(100N).
\tag{2}
\]

All Dirichlet operators below consequently have compact resolvent and finite heat traces. No kinetic mean of a charged Gibbs state is assumed.

The fixed choices for the proof are

\[
K=N^{2/3},\qquad c_0=2^{-40},\qquad
h=\frac{c_0g}{K},\qquad
a=N^{-1/12},\qquad L_N=\log(100N).
\tag{3}
\]

Only sufficiently large \(N\), with constants depending on the fixed parameters, will be needed.

## Delocalized eigenvector

On \(\lambda:=\lambda_1<g/16\) inside \(\mathcal D_g\), the lowest inertia eigenspace is a smooth real line. Choose a local unit Hermitian eigenvector \(t\), with \({\rm Tr}t=0\), and set \(M=\|t\|_{\rm op}\). Changing its local sign changes neither \(M\) nor any estimate below. The strong contraction of the low-logarithm source gives

\[
\begin{gathered}
\Delta_X\lambda=36N-2S,\qquad
S=\sum_{\alpha}\sum_{j>1}
\frac{|\langle t_j,(\partial_\alpha\mathcal I_X)t\rangle|^2}
{\lambda_j-\lambda}
\le\frac{24}{5}N,\\
\sum_\alpha\|\partial_\alpha t\|_{\rm HS}^2
\le\frac{S}{g-\lambda}\le\frac{128N}{25g}.
\end{gathered}
\tag{4}
\]

Here \(\alpha\) runs over all \(9d\) original real coordinates. The first identity is ordinary differentiation of the simple lowest eigenvalue. The second follows by squaring the reduced-resolvent expression for \(\partial_\alpha t\) and using one additional factor \((g-\lambda)^{-1}\). No norm of \(X\) enters. Since the matrix operator norm is one-Lipschitz in Hilbert--Schmidt norm, \(M\) is locally Lipschitz, with its squared weak-gradient row bounded by the last line of (4).

The gradient estimate can retain \(M\), instead of using only \(\|t\|_{\rm HS}=1\). For every \(\epsilon>0\), put \(F_\epsilon=\log(\lambda+\epsilon)\). Differentiation of \(\sum_I\|[X_I,t]\|^2\) at its eigenvector gives

\[
\begin{gathered}
|\nabla\lambda|^2\le16M^2\lambda,\qquad
|\nabla\lambda|^2\le8\lambda,\\
\Delta F_\epsilon
\ge\frac{18N}{\lambda+\epsilon},\qquad
|\nabla F_\epsilon|^2
\le\frac{16M^2}{\lambda+\epsilon}.
\end{gathered}
\tag{5}
\]

The first estimate uses \(\|{\rm ad}_t\|\le2M\); the second is the sharper universal Hilbert--Schmidt estimate already proved in the low-logarithm source. Equations (4) and the second estimate imply the Laplacian inequality, since \(36N-48N/5-8\ge18N\) for \(N\ge2\). The bound is uniform in the regularizer.

On the open set where \(\lambda<2h\), \(\lambda_2>g\), and \(M<2/\sqrt K\), take the positive auxiliary function \(\phi_\epsilon=\exp[-(9NK/64)F_\epsilon]\). The scalar ground-state identity, componentwise for the entire coefficient space, gives

\[
\begin{gathered}
-\frac{\Delta\phi_\epsilon}{\phi_\epsilon}
\ge\frac{81N^2K}{64(\lambda+\epsilon)},\\
\boxed{\displaystyle
T[f]\ge\frac{81NK}{128}
\int\frac{\|f(X)\|^2}{\lambda_1(X)}\,dX
\ge\Lambda_N\|f\|^2,\qquad
\Lambda_N=\frac{81NK^2}{256c_0g}.}
\end{gathered}
\tag{6}
\]

Initially \(f\) is a compactly supported smooth test in that open set. The first inequality follows from (5) and \(M^2<4/K\), so the squared logarithmic gradient is at most \(64/[K(\lambda+\epsilon)]\). Monotone convergence as \(\epsilon\downarrow0\), followed by form closure, proves (6) on its full Dirichlet form domain. The regularizer includes configurations where \(\lambda_1=0\); no boundary is imposed there.

Call this open set \(\mathcal D_{\rm bad}\). Splitting off half the kinetic form in (2) yields

\[
H_{E,m}^{\mathcal D_{\rm bad}}
\ge\frac12(T+M_m)+\frac12\Lambda_N-B_N.
\tag{7}
\]

The first term on the right is the original scalar oscillator multiplied by one half. Enlarging its Dirichlet space to the full ambient coefficient space gives

\[
\begin{aligned}
Z_E^{\mathcal D_{\rm bad}}(\beta)
&\le(\dim E)\,2^{8d}
e^{\beta B_N-\beta\Lambda_N/2}
[2\sinh(\beta m/4)]^{-9d},\\
\log\frac{Z_E^{\mathcal D_{\rm bad}}(\beta)}{Z_s(\beta)}
&\le-\frac{\beta\Lambda_N}{2}
+C_{m,I}N^2+\log\dim E
\le-c_{g,I}N^{7/3}+C_{m,I,B_*}N^2.
\end{aligned}
\tag{8}
\]

The singlet lower bound used here is the established physical Gaussian-vacuum trial \(Z_s(\beta)\ge e^{-C_{m,I}N^2}\). The external dimension occurs only in the ambient upper bound, not in the definition of the multiplicity trace. The bad branch is therefore exponentially small relative to the original singlet trace, uniformly on \(I\).

## Rank-adapted rounding

Consider the complementary low-eigenvalue case
\(\lambda_2>g\), \(\lambda=\lambda_1<2h\), and \(M>1/\sqrt K\).
Put \(\delta=\lambda/g\), \(b={\rm Tr}t^3\), and
\(\Delta=(b^2+4/N)^{1/2}\). The quadratic residual is

\[
Q=t^2-bt-I/N,\qquad
Q\perp{\rm span}\{I,t\},\qquad
\|Q\|_{\rm HS}^2\le4M^2\delta.
\tag{9}
\]

The last inequality is the exact residual-energy argument of the earlier rounding source: \(\langle Q,\mathcal I_XQ\rangle=\langle t^2,\mathcal I_Xt^2\rangle-b^2\lambda\le4M^2\lambda\), while the orthogonal complement of the lowest eigenvector has inertia at least \(g\).

If \(M\ge2\Delta\), evaluating the scalar residual polynomial at an eigenvalue of absolute value \(M\) gives \(\|Q\|_{\rm HS}\ge7M^2/16\). This would force \(M^2\le1024\delta/49<1/K\), contradicting the branch condition. Thus

\[
M<2\Delta,\qquad
\Delta^2>\frac1{4K},\qquad
\delta<\frac{2c_0}{K}.
\tag{10}
\]

The roots \(r_\pm=(b\pm\Delta)/2\) have separation \(\Delta\). Assign each eigenvalue of \(t\) to its nearer root. Scalar polynomial factorization and (9)--(10) bound the **total** squared assignment error:

\[
\sum_{i=1}^N|t_i-r_{\pm(i)}|^2
\le\frac{4\|Q\|_{\rm HS}^2}{\Delta^2}
\le64\delta.
\tag{11}
\]

This total Hilbert--Schmidt bound avoids multiplying a pointwise error by \(N\). Both roots are occupied, since assignment to a single root would have error
\(\|t-rI\|_{\rm HS}^2=1+Nr^2\ge1\).
The two cluster intervals are disjoint because every individual error is at most \(8\sqrt\delta\) and \(\delta/\Delta^2<8c_0\).

Let \(P,Q_0\) be the two cluster projectors, of ranks \(p,q\), and let their means define a traceless block-scalar matrix of norm \(m_0\). Orthogonal projection onto those two scalars gives \(m_0^2\ge1-64\delta\), and \(\kappa=\sqrt{N/(pq)}\) is their unit-norm scalar gap. The mean gap differs from \(\Delta\) by at most \(16\sqrt\delta\). With \(c_0=2^{-40}\), this implies

\[
\begin{gathered}
\kappa\ge\Delta/2\ge\frac1{4\sqrt K},\qquad
\frac{pq}{N}\le16K,\qquad
\min(p,q)\le32K,\\
|t_i-t_j|\ge\kappa/2
\quad(i\in P,\ j\in Q_0),\\
B_0=(PX_IP+Q_0X_IQ_0)_{I=1}^9,\qquad
\rho_0^2:=|X-B_0|^2
\le\frac{4pq}{N}\lambda
\le128c_0g.
\end{gathered}
\tag{12}
\]

For the cross gap, each within-mean error is at most \(8\sqrt\delta\), so the gap is at least \(m_0\kappa-16\sqrt\delta\ge\kappa/2\). The last line then follows directly by retaining the cross entries in the commutator energy of \(t\). The first line follows from the same mean-gap estimate and \(m_0\le1\).

Take a nearest tuple \(B\) in the complete reducible locus \(\mathcal R_2\), minimizing over all proper Grassmannians, and write \(Y=X-B\). Singular-value perturbation gives a positive second inertia gap both at \(B_0\) and at \(B\). Their unordered ranks agree: they are within \(2\rho_0\), and conditional expectation of either nontrivial commutant projector of \(B\) onto the two-dimensional commutant of \(B_0\), followed by rounding at \(1/2\), has squared projector error at most \(16\rho_0^2/g<1\). The rounded projector is neither zero nor the identity and hence is \(P\) or \(Q_0\). Operator-norm distance below one preserves its rank. Write the canonical projectors of \(B\) as \(P_B,Q_B\), with those same ranks. Consequently

\[
\begin{gathered}
|Y|^2\le\frac{4pq}{N}\lambda,\qquad
\lambda_2(B)>g/2,\qquad
{\rm Comm}(B)=\mathbb CP_B\oplus\mathbb CQ_B,\\
Y\ \hbox{is cross-block},\qquad
\sum_I[B_I,Y_I]=0,\qquad
\frac{pq}{N}\le16K,\qquad |Y|<r_0,\\
G=g/2,\qquad r_0=\frac{\sqrt G}{256}.
\end{gathered}
\tag{13}
\]

Orthogonal block projection and stationarity under changes of the minimizing projection give the two normality assertions. The numerical bound in (12) is strictly smaller than \(r_0^2\). The global unordered tube theorem applies on the entire larger cone \(|Y|<2r_0<\sqrt G/100\). It supplies a unique smooth gauge-equivariant nearest base, including across all unordered rank components. No choice of a global eigenvector sign, ordered block label, or local chart is needed in (13).

## Spectral partition

Choose a smooth nondecreasing \(\vartheta:[0,\infty)\to[0,\pi/2]\), zero on \([0,1]\), equal to \(\pi/2\) on \([2,\infty)\), with \(|\vartheta'|\le2\). On \(\mathcal D_g\), define

\[
\begin{gathered}
\theta_\lambda=\vartheta(\lambda_1/h),\qquad
\theta_M=\vartheta(\sqrt K M),\\
\chi_{\rm bad}=\cos\theta_\lambda\cos\theta_M,\qquad
\chi_{\rm tube}=\cos\theta_\lambda\sin\theta_M,\qquad
\chi_{\rm high}=\sin\theta_\lambda,\qquad
\sum_j\chi_j^2=1.
\end{gathered}
\tag{14}
\]

The factors involving \(M\) are used only where \(\lambda_1<2h<g/16\); both low cutoffs are extended by zero beyond that set. Hence (14) gives globally defined invariant locally Lipschitz functions on \(\mathcal D_g\). There is no attempted extension of an eigenvector through a spectral crossing. The exact angular identity and (4)--(5) give

\[
\begin{gathered}
\sum_j|\nabla\chi_j|^2
=|\nabla\theta_\lambda|^2
 +\cos^2\theta_\lambda|\nabla\theta_M|^2
\le\frac{64}{h}+\frac{24NK}{g},\\
0\le W_{\rm IMS}
=\frac1{2N}\sum_j|\nabla\chi_j|^2
\le w_N:=C_gK.
\end{gathered}
\tag{15}
\]

The three nonzero supports lie, respectively, in

\[
\begin{aligned}
\mathcal D_{\rm bad}
 &=\{X\in\mathcal D_g:\lambda_1<2h,\ M<2/\sqrt K\},\\
\mathcal D_{\rm tube}
 &=\{X\in\mathcal D_g:\lambda_1<2h,\ M>1/\sqrt K\},\\
\mathcal D_{\rm high}
 &=\{X\in\mathcal D_g:\lambda_1>h\}.
\end{aligned}
\tag{16}
\]

Each product maps the original source form domain into the corresponding ordinary Dirichlet form domain. To see this without assuming boundary regularity, first use compact source tests and replace a cutoff \(\chi\) by \((\chi-\epsilon)_+\); these have compact support in the indicated open set. Lipschitz convergence in the kinetic form follows from (15) and \(\nabla\chi=0\) almost everywhere on its zero set. The multiplication forms converge by domination, and source form approximation completes the argument. Gauge averaging preserves every support and equivariance. By (13), the entire tube branch lies strictly in the canonical normal tube with \(pq/N\le16K\).

## Growing block radial transfer

The rank-one radial theorem extends to the just obtained ranks by keeping its normal dimension and cross-resolvent trace explicit. Let \(\mathcal B\) be the union of the regular unordered two-block base components satisfying \(\lambda_2(B)>G\) and \(pq/N\le16K\). The canonical tube is globally injective for \(|Y|<2r_0\). On a component of ranks \(p,q\), put

\[
\begin{gathered}
D=16pq,\qquad
t_B=\sqrt{\frac N{pq}}\left(P_B-\frac pN I\right),\qquad
\kappa^2=\frac N{pq}\ge\frac1{16K},\\
\Gamma=L_B^*L_B|_{\mathfrak m}\ge GI,\qquad
\mathcal R={\rm Tr}_{\mathfrak m}\Gamma^{-1}
\le\frac{2pq}{G}\le C_gNK,\\
S_Y=\begin{pmatrix}0&-O_Y\Gamma^{-1/2}\\
-\Gamma^{-1/2}O_Y^*&0\end{pmatrix},\qquad
\|S_Y\|\le2|Y|/\sqrt G,\qquad
{\rm Tr}S_Z^2\le\frac{4N}{G}|Z|^2.
\end{gathered}
\tag{17}
\]

Here \(\mathfrak m\) is the real cross-generator space, of dimension \(2pq\), and \(O_ZK=([K,Z_I])_I\) in the anti-Hermitian generator convention. All block-diagonal variations are retained. The shape formula and the full color Casimir contraction are unchanged from the radial source; only \(D\) and \(\mathcal R\) have grown.

Write \(A_Y=I-S_Y\), \(J=\det A_Y\), and \(\ell=\log J\). The exact measure is \(J\,d{\rm vol}_{\mathcal B}\,dY\). The same Schur determinant and trace-gradient calculation, with the now explicit value of \(\mathcal R\), give

\[
\begin{gathered}
J=\frac{\det_{\mathbb R}(\Gamma-O_Y^*O_Y)}
        {\det_{\mathbb R}\Gamma},\qquad
\Gamma-O_Y^*O_Y\ge\frac12\Gamma,\\
\left|\frac{\Delta_Y\ell}{4N}
       +\frac{|\nabla_Y\ell|^2}{8N}\right|
 \le C_gNK,\qquad
|\nabla^h\ell|^2\le C_gN^2K .
\end{gathered}
\tag{18}
\]

For the vertical bound, sum \({\rm Tr}S_Z^2\) over the \(D=16pq\) orthonormal normal directions; this gives \(4ND/G\), hence physical size \(O_g(pq)=O_g(NK)\). Minimality, \({\rm Tr}S_Y=0\), gives
\(|\nabla_Y\ell|^2\le C_gN^2|Y|^2\), whose physical size is smaller. For the horizontal bound, the free determinant derivatives obey
\(\|d_B\ell\|\le36\sqrt{N\mathcal R}\) and
\(\|d_Y\ell\|\le48|Y|\sqrt{N\mathcal R/G}\).
The true moving-normal derivative uses
\(\widehat Y'=O_B\Gamma^{-1}O_Y^*H\), with
\(\|\widehat Y'\|\le2|Y|\|H\|/\sqrt G\).
The orbital terms cancel exactly, as in the radial source. These are bounds on the complete derivative functional, so no additional factor equal to the block dimension is inserted. This proves (18) without a matrix-norm cap.

For \(u=J^{1/2}\psi\), the exact kinetic form is

\[
T[\psi]=\frac1{2N}\int|\nabla_Yu|^2
 +\frac1{2N}\int
 \left|A_Y^{-1}\left(\mathcal Hu-\tfrac12\nabla^h\ell\,u\right)\right|^2
 +\int V_J|u|^2,
\qquad
V_J=\frac{\Delta_Y\ell}{4N}
       +\frac{|\nabla_Y\ell|^2}{8N}.
\tag{19}
\]

The base measure, including its orbit volume, is not flattened. \(\mathcal H\) is the metric-compatible normal horizontal derivative, in the fixed Cartesian fermion and external-carrier frame.

On each component write \(Y=r\omega\), \(k=(D-1)/2\), and use the same additive radial isometry:

\[
\begin{gathered}
(\mathcal U_au)(B,r'\omega)
 =\begin{cases}
 ((r'-a)/r')^k u(B,(r'-a)\omega),&r'>a,\\
 0,&0\le r'\le a,
 \end{cases}
\qquad
U_a=J^{-1/2}\mathcal U_aJ^{1/2},\\
\|\nabla_Y\mathcal U_au\|_2^2\le\|\nabla_Yu\|_2^2,\qquad
\mathcal H\mathcal U_a=\mathcal U_a\mathcal H,\qquad
\|A_{Y+a\omega}^{-1}A_Y-I\|\le C_ga.
\end{gathered}
\tag{20}
\]

The vertical inequality follows from the exact half-density expression
\(|\partial_r(r^ku)|^2+r^{-2}(|\nabla_{\mathbb S}(r^ku)|^2+k(k-1)|r^ku|^2)\): translation preserves the radial derivative and decreases the other two terms. The connection acts by fiber rotations and therefore commutes with the translation. The inverse-metric estimate follows directly from the linearity of \(S_Y\). These statements are uniform in \(D>3\). The locally constant unordered rank data introduce no derivative; the globally injective larger tube makes the union of these component maps one isometry.

Equations (18)--(20), with Young parameter \(0<\eta\le1\), imply

\[
T[U_a\psi]\le[1+C_g(a+\eta)]T[\psi]
 +C_g(1+\eta^{-1})NK\,\|\psi\|^2.
\tag{21}
\]

In detail, the squared horizontal drift difference is at most \(C_gN^2K\), and its physical Young allowance is \(C_g(1+\eta^{-1})NK\). The two-sided \(V_J\) bound controls the horizontal square by \(T+C_gNK\). Thus (21) is an estimate for the full original kinetic form, including all moving-frame and Jacobian terms.

Normality also controls the **actual** target inertia. At \(X=B+Y\),

\[
\begin{gathered}
\langle t_B,\mathcal I_Xt_B\rangle=\kappa^2|Y|^2,\qquad
\mathcal I_Xt_B=\mathcal I_Yt_B,\qquad
\|P_{t_B^\perp}\mathcal I_Xt_B\|\le2\kappa|Y|^2,\\
\mathcal I_X|_{t_B^\perp}\ge(\sqrt G-2|Y|)^2I,\qquad
\mathcal I_X\ge\frac{\kappa^2|Y|^2}{2}I
\quad(|Y|<2r_0),\\
\mathcal I_{B+Y+aY/|Y|}>\frac{a^2}{32K}I,\qquad
h_{\rm t}:=\frac{a^2}{64K}.
\end{gathered}
\tag{22}
\]

The exact identity in the first line uses
\(\sum_I[B_I,Y_I]=0\) and \([B_I,t_B]=0\). Young's inequality spends half the weak diagonal and at most \(8|Y|^2\) from the strong block; the remainder exceeds the retained weak value on this cone. This proves the lower bound independently of any identification of the original weak eigenvector with \(t_B\).

The displacement has norm exactly \(a\). The original multiplication estimates from the radial source, unchanged for these ranks, are

\[
\begin{aligned}
|V(X+aY/|Y|)-V(X)|
 &\le3aV(X)+10aNR_X^2+3Na^3,\\
M_m(X+aY/|Y|)-M_m(X)
 &\le\tfrac12m^2aNR_X^2+m^2Na,\\
\|F(X+aY/|Y|)-F(X)\|
 &\le\sqrt{32N(N^2-1)}\,a .
\end{aligned}
\tag{23}
\]

The half-density is an exact change of measure, so these pointwise values give the transferred expectations. Using (2) in (21)--(23) proves, on the source tube Dirichlet form,

\[
\begin{aligned}
H[U_a\psi]\le{}&
[1+C_{m,g}(a+\eta)]H_E[\psi]\\
&+C_{m,g}\bigl[(a+\eta)N^2
 +(1+\eta^{-1})NK+aN^{3/2}\bigr]\|\psi\|^2.
\end{aligned}
\tag{24}
\]

The external carrier is still present in (24). All original fermions remain in its coefficient space.

The normal origin has zero \(H^1\) capacity since \(D=16pq>2\). Compact tests may first omit it; their radial half-density has zero trace at \(r=0\), so the translated function has zero Dirichlet trace at \(r'=a\). Equation (21) then extends the isometry to the entire source Dirichlet form. Compact-base exhaustion handles unbounded bases. Radial transport leaves \(B\) unchanged and maps \(|Y|<r_0\) into \(|Y|<r_0+a<2r_0\); it introduces no condition at a base boundary. Zero extension yields a vector in the original full ambient form domain.

## Complete carrier absorption

The full-carrier word estimate established in the preceding radial source applies on every actual positive-gap region \(\mathcal I_X>\gamma I\). For \(E\subset{\rm ad}^{\otimes s}\), \(s\le B_*N\), its capped frame has

\[
W_E^*W_E=I_E,\qquad
W_E(UXU^*)\rho_E(U)=W_E(X)\quad(U\in SU(N)),\qquad
\sum_\alpha(\partial_\alpha W_E)^*(\partial_\alpha W_E)
\le C_{B_*}\frac{N^2L_N}{\gamma}I_E.
\tag{25}
\]

This is an operator row estimate on the entire carrier, with arbitrary original fermion coefficients. Its degree dependence uses orthogonality of normal insertions at different tensor positions and the total Casimir \(C_E\le2s(N+s-1)\). It does not replace the full tensor connection by \(s\) unrelated copies of its worst scalar bound. The sampled word list is fixed before differentiation.

Use the countable invariant partition in
\(\log_2(1+R_X^2/N)\), exactly as in that source, to remove the cap. Its derivative row is at most \(C/N\), and its mixed product-rule term vanishes because the frame connection is skew-Hermitian. For either \(\gamma=h\) or \(\gamma=h_{\rm t}\), both fixed at each rank, the resulting global frame \(\mathcal W_{E,\gamma}\), label dimensions \(d_j\), and nonnegative label energies \(e_j\) satisfy

\[
\begin{gathered}
\mathcal W_{E,\gamma}^*\mathcal W_{E,\gamma}=I_E,\qquad
Q_{\mathcal W_{E,\gamma}}
\le C_{B_*}\frac{N^2L_N}{\gamma}I_E,\qquad
\log d_j\le C_{g,B_*}N(L_N+j),\\
\sum_jd_je^{-\nu e_j}\le1
\quad(\nu\ge\beta_-/2),\qquad
\sum_j\chi_j(R_X)^2e_j
\le C_{g,I,B_*}(NL_N+R_X^2).
\end{gathered}
\tag{26}
\]

For example take \(e_j=(2/\beta_-)[\log d_j+2\log(j+2)+\log2]\). Both chosen inverse gaps grow only as a fixed power of \(N\), which is why their logarithms fit the stated label bound. The ancillary cost is controlled by the original mass form; after radial translation \(R_{X+aY/|Y|}^2\le R_X^2+C_g\). No shell entropy or coefficient multiplicity is omitted.

For any \(\epsilon\in(0,1]\), the frame product rule and (2), (26) give an isometric form comparison into a direct sum of the original full-singlet space, with Hamiltonian \(\mathbb H_{\rm out}=\bigoplus_j[(H_{N,m}+e_j)\otimes I_{\mathbb C^{d_j}}]\):

\[
\mathbb H_{\rm out}[\mathcal W_{E,\gamma}f]
\le(1+\epsilon+C_{m,g,I,B_*}/N)H_E[f]
+C_{m,g,I,B_*}
\left[\epsilon N^2+NL_N
 +(1+\epsilon^{-1})\frac{NL_N}{\gamma}\right]\|f\|^2.
\tag{27}
\]

The frame preserves every original multiplication operator pointwise, and the coercivity shift pays for the kinetic Young term. This proves (27) for the complete signed Hamiltonian.

For the high branch use \(\gamma=h\) and
\(\epsilon=N^{-1/6}\sqrt{L_N}\). For sufficiently large \(N\), its complete comparison has

\[
\mathbb H_{\rm out}[\mathscr V_{\rm high}f]
\le(1+\alpha_{\rm h})H_E^{\mathcal D_{\rm high}}[f]
+A_{\rm h}\|f\|^2,\qquad
\alpha_{\rm h}\le C N^{-1/6}\sqrt{L_N},\qquad
A_{\rm h}\le C N^{11/6}\sqrt{L_N}.
\tag{28}
\]

For the tube branch first zero-extend into the canonical tube, apply \(U_a\), and then use \(\gamma=h_{\rm t}\). Take \(\eta=a\) in (24) and \(\epsilon=a\sqrt{L_N}\) in (27). Equations (3), (22), and (24)--(27) yield

\[
\boxed{\begin{gathered}
\mathbb H_{\rm out}[\mathscr V_{\rm tube}f]
\le(1+\alpha_{\rm t})H_E^{\mathcal D_{\rm tube}}[f]
+A_{\rm t}\|f\|^2,\\
\alpha_{\rm t}\le C_{m,g,I,B_*}N^{-1/12}\sqrt{L_N},
\qquad
A_{\rm t}\le C_{m,g,I,B_*}N^{23/12}\sqrt{L_N}.
\end{gathered}}
\tag{29}
\]

Indeed the unabsorbed physical frame row is
\(O(NK L_N/a^2)=O(N^{11/6}L_N)\); multiplying by \(\epsilon^{-1}\) gives \(O(N^{23/12}\sqrt{L_N})\). The relative coefficient and original interaction allowance cost \(O(N^{23/12}\sqrt{L_N})\) after the coercivity shift. The full geometric Young allowance is \(NK/\eta=N^{7/4}\), and the ancillary term is \(O(NL_N)\). Thus every displayed allowance is below the rate in (29).

The maps in (28)--(29) extend to the complete source Hamiltonian form domains by the radial closure argument, the uniform frame row, local finiteness of the shell partition, and the mass bound on the label energy. Their targets use zero extension into the original full-singlet form domain. The maps preserve the nonzero spectrum, and hence the entropy, of every source density operator. Their label heat costs are the explicit ones in (26).

## Heat assembly

For \(j\in\{{\rm high},{\rm tube}\}\), min--max through its isometry gives, with \(u_j=\beta/(1+\alpha_j)\),

\[
Z_E^{\mathcal D_j}(\beta)
\le e^{u_jA_j}{\rm Tr}\,e^{-u_j\mathbb H_{{\rm out},j}}
\le e^{u_jA_j}Z_s(u_j),
\qquad
\beta\in I,\quad \alpha_j\le1.
\tag{30}
\]

The inverse-temperature change is retained here. This is a variational eigenvalue comparison, not operator monotonicity of the exponential. The [original fixed-mass full-singlet energy bound](unitary-word-adjoint-heat23.md#normalized-heat-comparison) on \([\beta_-/2,\beta_+]\) then restores the temperature:

\[
\begin{gathered}
\log Z_s(u_j)-\log Z_s(\beta)
\le(\beta-u_j)\mathcal E_{m,I}N^2,\\
\log\frac{Z_E^{\mathcal D_{\rm high}}(\beta)}{Z_s(\beta)}
\le C N^{11/6}\sqrt{L_N},\qquad
\log\frac{Z_E^{\mathcal D_{\rm tube}}(\beta)}{Z_s(\beta)}
\le C N^{23/12}\sqrt{L_N}.
\end{gathered}
\tag{31}
\]

Finally the cutoff map \(f\mapsto(\chi_{\rm bad}f,\chi_{\rm tube}f,\chi_{\rm high}f)\) is an isometry into the direct sum of the three original Dirichlet spaces. Exact IMS gives its direct-sum form at most \(H_E^{\mathcal D_g}+w_N\). A second min--max comparison, followed by (8), (15), and (31), yields

\[
\begin{aligned}
Z_E^{\mathcal D_g}(\beta)
&\le e^{\beta w_N}
\left[Z_E^{\mathcal D_{\rm bad}}(\beta)
 +Z_E^{\mathcal D_{\rm tube}}(\beta)
 +Z_E^{\mathcal D_{\rm high}}(\beta)\right],\\
\log\frac{Z_E^{\mathcal D_g}(\beta)}{Z_s(\beta)}
&\le\beta w_N+
\log\left[e^{-c_{g,I}N^{7/3}+C_{m,I,B_*}N^2}
 +2e^{C_{m,g,I,B_*}N^{23/12}\sqrt{L_N}}\right]\\
&\le C_{m,g,I,B_*}N^{23/12}\sqrt{L_N}.
\end{aligned}
\tag{32}
\]

This proves (1) on the entire actual one-weak-inertia region. There is no sum over block charts or rank choices: the spectral partition has exactly three branches, and the tube uses the globally unique unordered nearest-base map. All boundaries are handled by ordinary Dirichlet closure, with their cutoff cost included in (15).

There is also a quantitative consequence for an actual charge law without a hard degree cutoff. Let \(q_E\) be an adjoint degree realizing \(E\), with \(q_E=0\) for the trivial representation, and suppose \(\sum_Ep_Eq_E^2\le C_qN^2\). For arbitrary degree, the ambient oscillator bound from (2) and the singlet Gaussian trial give \([\log(Z_E^{\mathcal D_g}/Z_s)]_+\le C_{m,I}N^2+q_E\log d\). Splitting the law at \(q_E=B N\), with fixed \(B\ge1\), uses (1) on the head, while \(\sum_{q_E>BN}p_E\le C_q/B^2\) and \(\sum_{q_E>BN}p_Eq_E\le C_qN/B\) control the tail. Thus

\[
\begin{gathered}
\frac1{N^2}\sum_Ep_E
\left[\log\frac{Z_E^{\mathcal D_g}(\beta)}{Z_s(\beta)}\right]_+
\le C_{m,g,I,B}N^{-1/12}\sqrt{L_N}
 +\frac{C_{m,I}C_q}{B^2}
 +\frac{C_q\log d}{BN},\\
\lim_{N\to\infty}\frac1{N^2}\sum_Ep_E
\left[\log\frac{Z_E^{\mathcal D_g}(\beta)}{Z_s(\beta)}\right]_+
=0.
\end{gathered}
\tag{33}
\]

The limit follows by taking \(N\to\infty\) at fixed \(B\), then \(B\to\infty\). It is uniform on \(I\) whenever the second-moment hypothesis is uniform there. The [actual charge-length moment and adjoint realization, (10)--(13)](../work/screening-control.md#charge-length) provide this hypothesis for a fixed number of deleted colors, after relabeling the corner rank as \(N\); choose the realizing degree at most the charge length. This retains that actual charge law and makes no replacement by a reference Gibbs distribution. The Dirichlet region in every numerator remains \(\mathcal D_g\).

## Scope

The theorem removes the prescribed rank-one-tube restriction from the growing-charge transfer. It covers every configuration with \(\lambda_2>g\), including the intermediate low-eigenvalue band, and controls the complete external carrier of degree \(O(N)\). The proof retains the original full fermion fiber, quartic and mass terms, signed Yukawa multiplier, kinetic normalization, auxiliary labels, and same-temperature unrestricted singlet denominator. It uses neither a charged-Gibbs moment assumption nor a separate tail-entropy estimate.

The strong threshold \(g\) remains fixed. The result does not control \(\lambda_2\le g\), establish the Gibbs weight of \(\mathcal D_g\), or justify substituting a rank-dependent shrinking \(g\) into its constants. Equation (33) controls the charge tail in the weighted local heat defect under the stated actual second-moment bound; it does not localize the actual corner states in \(\mathcal D_g\). More than one weak inertia direction and the remaining leading rank defect are still outside this theorem. No prescribed full-sequence planar limit, mass-removal limit, low-temperature exponent, or numerical coefficient is claimed.
