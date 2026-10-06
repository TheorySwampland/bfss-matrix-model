# Complete-block axial physical heat

## Result and input

This source proves the complete-block axial heat comparison requested in the [root instruction](../msg/live-axial-subfamily-root18.md), with the normalization of the [entry](../ENTRY.md) and [problem](../input/problem.md). It promotes the fully reviewed [assembled proof](../msg/live-block-axial-heat18.md); all twenty-six numbered displays are preserved. The [geometry proof](../msg/live-block-axial-geometry18.md) supplies the exact associated bundle and harmonic density. The [interaction proof](../msg/live-block-axial-interaction18.md) supplies the actual bosonic comparison and full cross-fermion estimate. This note proves the physical domain passage, the trace comparison retaining the complete interacting slow Hamiltonian, its precise charge scope, and the canonical block dilation.

The resulting local physical bound has coefficient one on every retained slow BFSS Hamiltonian. Its child traces are ordinary traces over all internal representations. They are not child singlet traces. No upper bound on the axial internal matrices is needed in the final statement, but both transverse Gram caps remain hypotheses.

The matrix-valued slow heat mechanism already occurs in [coherent block stability, (15)–(17)](coherent-block-stability.md). The present application uses its actual complete-block axial domain and independently checked closed-form version; it is not a new Golden–Thompson principle.

## Physical space and comparison

Fix a partition \(N=n_1+\cdots+n_k\), with \(k\ge2\), and put

\[
H=S\!\left(\prod_{a=1}^kU(n_a)\right),\qquad
d=N^2-1,\qquad
d_s=\sum_a n_a^2-1,\qquad
d_f=N^2-\sum_a n_a^2.
\tag{1}
\]

Let \(\mathfrak s\) be the full block-diagonal Hermitian algebra with total trace zero, and \(\mathfrak f=\mathfrak s^\perp\). The fixed axial slice is

\[
X_1=B_1,\qquad X_\mu=B_\mu+Y_\mu\quad(2\le\mu\le9),
\qquad B_I\in\mathfrak s,\quad Y_\mu\in\mathfrak f,\quad Y_1=0.
\tag{2}
\]

All coordinates are real orthonormal for the physical Hilbert–Schmidt metric. On each complex block pair \(a<b\), the ordered Sylvester gap is
\(\Omega_{ab}Z=ZB_1^b-B_1^aZ\). Use the open base and the fixed fast cap

\[
\begin{split}
\mathcal B&=\{B:\Omega_{ab}>rI\ \text{for every }a<b,\
\sum_{\mu=2}^9B_\mu^2<L^2I_N\},\\
\mathcal C_\tau&=\{Y:\sum_{\mu=2}^9Y_\mu^2<\tau^2I_N\},
\qquad \mathcal P=\mathcal B\times\mathcal C_\tau,
\end{split}
\tag{3}
\]

where \(r,L,\tau>0\). The internal axial spectra may have arbitrary spread and arbitrary internal collisions. A finite exhaustion uses \(\mathcal B_M=\mathcal B\cap\{\|B_1\|_{\rm HS}<M\}\). Both the base and cap are invariant under the actual residual group \(H\).

The physical domain is

\[
\Omega=\{\operatorname{Ad}_g(B+Y):g\in SU(N),\ (B,Y)\in\mathcal P\}
\simeq SU(N)\times_H\mathcal P.
\tag{4}
\]

It is open and nonempty. Ordered block spectral subspaces determine the decomposition uniquely up to \(H\), including at internal eigenvalue collisions. Let

\[
p(B_1)=\prod_{a<b}\det_{\mathbb C}\Omega_{ab}>0.
\tag{5}
\]

The geometry proof establishes the exact density \(c_{\boldsymbol n}p^2\,dB\,dY\,d\nu_{G/H}\), with probability measure \(d\nu_{G/H}\), and the harmonic identity \(\Delta_{\mathfrak s}p=0\). This Laplacian includes the relative block-center directions and removes only the common trace.

Write the complete fermion module as the fixed graded tensor product
\(\mathcal F_N=\mathcal F_s\widehat\otimes\mathcal F_f\).
The retained Yukawa operators are even, so their slow and fast factors act as ordinary tensor factors. The actual singlet isometry is

\[
U\Psi=u=\sqrt{c_{\boldsymbol n}}\,p f,\qquad
\|u\|_{L^2(\mathcal P;\mathcal F_s\otimes\mathcal F_f)}=\|\Psi\|,
\qquad
f(hBh^{-1},hYh^{-1})=R(h)f(B,Y).
\tag{6}
\]

This is a coupled residual equivariance condition, not a separate singlet condition on either tensor factor. The exact physical isometry can also be obtained with the explicit chart and flag localizers in the geometry proof; their full Haar averages cancel before differentiation.

Projection of the full physical gradient onto the linear slice and the harmonic half-density give, on the physical compact core,

\[
q_T[\Psi]\ge
\frac1{2N}\int_{\mathcal P}
\left(|\nabla_Bu|^2+|\nabla_Yu|^2\right)dB\,dY.
\tag{7}
\]

The complete angular Gauss derivative remains in a nonnegative complementary gradient component. No angular charge estimate or replacement of its generator by zero is used.

Let \(A_{\mathcal B,m}\) denote the actual slow Dirichlet operator on
\(\mathscr H_s=L^2(\mathcal B;\mathcal F_s)\):

\[
A_{\mathcal B,m}
=-\frac{\Delta_B}{2N}+V_N(B)+F_s(B)+\frac{Nm^2}{2}|B|^2.
\tag{8}
\]

Here \(F_s(B)\) is the full Yukawa on slow colors. It is not bounded away in the trace estimate. On the fixed fast space
\(\mathcal K_f=L^2(\mathcal C_\tau;\mathcal F_f)\), let

\[
h_B=-\frac{\Delta_Y^{\rm D}}{2N}
+\frac N2\sum_{\mu=2}^9\|[B_1,Y_\mu]\|_{\rm HS}^2
+F_f(B).
\tag{9}
\]

The square in (9) means the nonnegative commutator Hilbert–Schmidt norm; \(F_f(B)\) is the complete cross-color Yukawa at all nine block-diagonal matrices.

The interaction proof gives the actual all-state estimates

\[
V_N(B+Y)\ge V_N(B)+V_{\rm ax}(B_1,Y)-N^2L^2\tau^2,
\qquad
\|F(Y)\|\le16\sqrt2\,d\,\tau.
\tag{10}
\]

All multiblock triangle terms remain inside the complete positive square used for the first inequality. The second uses the full Clifford norm. In particular it removes every \(Y\)-dependent mixed slow-fast fermion term before (9) is regarded as an operator acting only on \(\mathcal K_f\).

Define

\[
R_0=N^2L^2\tau^2+16\sqrt2\,d\,\tau,\qquad
E_f=\min(8d_f,4N^2)\frac{L^2}{r}.
\tag{11}
\]

The fast comparison is

\[
h_B\ge-E_f,\qquad
Z_f(\beta;B):=\operatorname{Tr}_{\mathcal K_f}e^{-\beta h_B}
\le e^{\beta E_f}\coth(\beta r/2)^{8d_f}.
\tag{12}
\]

The fermion excitation gap is exactly at least \(r\), with no condition \(r>CL\). Indeed, \(S=\operatorname{sign}(\operatorname{ad}_{\mathfrak f}B_1)\) is constant on the ordered block-pair orientations and commutes with every transverse block adjoint. For the full one-particle cross matrix \(M\), the involution \(J=\Gamma^1\otimes S\) obeys \(\{J,M\}=2|\operatorname{ad}_{\mathfrak f}B_1|\ge2r\). The vacuum defect is bounded by \(E_f\) using the vanishing first trace variation. There are \(8d_f\) real axial bosons and \(8d_f\) complex cross fermions; no slow Clifford multiplicity is included in (12).

## Actual closed domain

A physical compact smooth core state pulls back under (4) to a residual-equivariant compact smooth slice state. Compactness of \(G/H\) preserves compact support, and the ordered block projections vary smoothly even at internal collisions. Thus its image under (6) lies in \(C_c^\infty(\mathcal P;\mathcal F_s\otimes\mathcal F_f)\). It has the actual base Dirichlet boundary and the actual fast-cap Dirichlet boundary before any comparison-space enlargement.

For \(m>0\), one may take \(c_{F,N}=24d\) in \(\|F(X)\|\le c_{F,N}|X|\): the nine-gamma row norm is three, the adjoint commutator column is at most \(2|X|\), and full Clifford quantization contributes at most one quarter of the \(16d\)-dimensional one-particle trace norm. The original physical form satisfies

\[
q_{H_{N,m}}[\Psi]+\frac{c_{F,N}^2}{Nm^2}\|\Psi\|^2
\ge q_T[\Psi]+\langle V_N(X)\rangle_\Psi
+\frac{Nm^2}{4}\||X|\Psi\|^2.
\tag{13}
\]

This is a domain-coercivity constant, not part of \(R_0+E_f\). By (7), (10), and \(|B|\le|X|\), the right side controls the image base and fast kinetic forms, the two positive potentials \(V_N(B)\) and \(V_{\rm ax}\), and the base mass. The separate multiplication norms of \(F_s(B)\) and \(F_f(B)\) are at most a finite rank-dependent multiple of \(|B|\), and are also controlled by this regulator. A coarser bound \(V_N(B)+V_{\rm ax}\le V_N(X)+56N^2L^4\), obtained by retaining the direction-one squares and bounding the transverse slow quartic, would already suffice for this domain argument.

Consequently the images of any sequence Cauchy in the physical regulated form norm are Cauchy in the sum of the base form and the shifted fast direct-integral form. Each is closed and semibounded separately; (12) supplies the common fast lower bound. Completeness and the isometry identify their common limit with \(U\Psi\). This proves

\[
U D(q_{H_{N,m},\Omega}^{\rm sing})
\subset D(q_{A_{\mathcal B,m}\otimes I_f})
\cap D\!\left(q_{\int_{\mathcal B}^{\oplus}I_s\otimes h_B\,dB}\right).
\tag{14}
\]

The intersection is dense in the full comparison space because it contains compact smooth tensor sections. It carries the closed sum form. Equations (7), (10), and the exact potential expectations therefore extend from the physical core to

\[
\boxed{
H_{N,m,\Omega}^{\rm sing}
\ \ge_U\
\mathcal L-R_0,\qquad
\mathcal L=(A_{\mathcal B,m}\otimes I_f)
\dotplus\int_{\mathcal B}^{\oplus}I_s\otimes h_B\,dB.
}
\tag{15}
\]

The positive fast mass has been discarded. The symbol \(\ge_U\) denotes an isometric form comparison with (14), not an equality of Hilbert spaces. Residual equivariance is relaxed only after (15). The image need not be invariant under every separate comparison term for this upper-trace relaxation.

This argument also supplies the unbounded-\(B_1\) limit. Alternatively, prove (14) on each bounded base \(\mathcal B_M\) and use the uniform estimate (13) before taking the Dirichlet exhaustion. There is no unproved massless separate-integral closure in this statement.

## Matrix slow heat

The [fixed-fiber heat proof](../msg/live-block-axial-gt-check18.md) gives the following general result. Let \(A\) be a semibounded self-adjoint operator on \(L^2(U;\mathcal F_s)\), and let \(h(x)\) be a measurable self-adjoint family on a fixed separable fast space with a common lower bound. Assume the slow heat semigroup has a measurable matrix kernel with its self-adjoint symmetry and a finite almost-everywhere half-time diagonal at the time in use. Form the closed sum \(L=A\otimes I+\int^\oplus I_s\otimes h(x)\). Its canonical slow heat diagonal is specified by

\[
d_A(\beta;x)
=\int_U\|K_A(\beta/2;y,x)\|_{\rm HS(\mathcal F_s)}^2\,dy.
\tag{16}
\]

For a continuous heat kernel this is \(\operatorname{tr}_{\mathcal F_s}K_A(\beta;x,x)\). The half-time definition removes the ambiguity of a merely measurable kernel on its measure-zero diagonal.

Closed-form Golden–Thompson and the exact Hilbert–Schmidt kernel factorization give

\[
\begin{split}
\operatorname{Tr}e^{-\beta L}
&\le
\left\|(e^{-\beta A/2}\otimes I_f)
M_{I_s\otimes e^{-\beta h(x)/2}}\right\|_{\rm HS}^2\\
&=\int_U d_A(\beta;x)
\operatorname{Tr}_f e^{-\beta h(x)}\,dx.
\end{split}
\tag{17}
\]

The kernel of the operator in the first line is exactly
\(K_A(\beta/2;y,x)\otimes e^{-\beta h(x)/2}\).
Tensor Hilbert–Schmidt norms and Tonelli prove the second line, including an infinite-dimensional fiber and an unbounded base. No positivity of off-diagonal slow matrix kernels or ordered fermion path weights is used.

For the unbounded closed forms, the precise Golden–Thompson statement is [Hiai, Corollary 3.9, (3.11)](https://matwbn.icm.edu.pl/ksiazki/bcp/bcp38/bcp3818.pdf), with the common-form-domain convention of Theorem 3.6. One can also take symmetric positive Trotter products, bound their traces by the positive sandwich using Corollary 3.5, and apply strong form-sum convergence plus lower semicontinuity of the positive trace. No trace-norm convergence is assumed.

In this application the actual fast cap is fixed. A second direct verification uses a base-independent finite Dirichlet-Laplacian eigenbasis of \(\mathcal C_\tau\), tensored with all fast fermions, and bounded base exhaustions. These projections commute with the complete slow operator, are a common fast form core on each compact base set, and their fiber heat traces are bounded by (12) by min–max. The bounded-matrix Golden–Thompson and partial-trace proof from the earlier coherent-block theorem then passes to the form limit. This avoids compressing onto functions that fail the cap's Dirichlet condition.

At positive \(m\), the full actual slow operator is separately semibounded and has finite heat trace. Completing the square against its linear Yukawa norm gives a confining oscillator lower comparison; min–max proves heat finiteness. Its half-time semigroup is therefore Hilbert–Schmidt and has a measurable matrix kernel whose canonical diagonal is finite almost everywhere. These facts verify the hypotheses used in (16)–(17); they do not replace the slow operator there or add the auxiliary coercivity constant to the final allowance.

Applying (17) to (15), then the uniform fast bound (12), proves

\[
\boxed{
Z_{\Omega,N,m}^{D,\rm sing}(\beta)
\le
e^{\beta(R_0+E_f)}
\coth(\beta r/2)^{8d_f}
\operatorname{Tr}_{L^2(\mathcal B;\mathcal F_s)}
e^{-\beta A_{\mathcal B,m}}.
}
\tag{18}
\]

Every slow interaction remains in the last factor with coefficient one.

## Canonical block trace

First enlarge the slow Dirichlet domain from its coupled spectral-and-Gram region \(\mathcal B\) to all of \(\mathfrak s^9\), by ordinary zero extension and min–max. Only after this enlargement does its Hamiltonian factor into independent internal blocks and relative centers.

Write

\[
B_I^a=A_I^a+c_I^a I_{n_a},\qquad
\operatorname{Tr}A_I^a=0,\qquad
\sum_a n_a c_I^a=0.
\tag{19}
\]

The relative center has \(9(k-1)\) orthonormal bosonic coordinates for the metric
\(\sum_a n_a|dc^a|^2\), and \(8(k-1)\) complex fermion zero modes. Its bosonic kinetic coefficient is \(1/(2N)\), its mass coefficient is \(Nm^2/2\), and its oscillator frequency is exactly \(m\).

For each internal block put

\[
\alpha_a=\frac{n_a}{N},\qquad s_a=\alpha_a^{1/3},
\qquad A^a=s_a Z^a.
\tag{20}
\]

The unitary coordinate dilation, including its coordinate Jacobian, gives exactly

\[
H_{n_a\mid N,m}^{\rm all}\simeq
s_a H_{n_a,m/s_a}^{\rm all}.
\tag{21}
\]

Indeed the parent kinetic, quartic, and Yukawa coefficients all become \(s_a\) times their native-rank values, while \(Nm^2s_a^2=n_as_a(m/s_a)^2\). The dilation commutes with the block gauge action. Here \(H_{n,m}^{\rm all}\) means the full unprojected BFSS matrix Hamiltonian on the traceless rank-\(n\) coordinate and Clifford space with its positive regulator, not the singlet restriction denoted \(H_n\) in the problem. A rank-one internal factor is one.

Define \(Z_{n,\mu}^{\rm all}(t)=\operatorname{Tr}_{\rm all}e^{-tH_{n,\mu}^{\rm all}}\). The exact whole-space slow factor is

\[
\operatorname{Tr}e^{-\beta A_{\rm all,m}}
=
\frac{2^{8(k-1)}}{[2\sinh(\beta m/2)]^{9(k-1)}}
\prod_{a=1}^k Z_{n_a,m/s_a}^{\rm all}(\beta s_a).
\tag{22}
\]

Combining (18) with this Dirichlet enlargement yields the actual local physical theorem

\[
\boxed{
\begin{split}
Z_{\Omega,N,m}^{D,\rm sing}(\beta)
\le{}&
\exp\!\left[
\beta\left(
N^2L^2\tau^2+16\sqrt2\,d\,\tau
+4N^2L^2/r\right)\right]
\coth(\beta r/2)^{8d_f}\\
&\times
\frac{2^{8(k-1)}}{[2\sinh(\beta m/2)]^{9(k-1)}}
\prod_{a=1}^k Z_{n_a,m/s_a}^{\rm all}(\beta s_a),
\qquad \beta,m>0.
\end{split}
}
\tag{23}
\]

The sharper \(E_f\) in (11) may replace \(4N^2L^2/r\). No slow Clifford factor \(2^{8d_s}\) should be added: those fermions are already included in (22). The only separate slow multiplicity there is the relative-center factor.

For fixed \(L,\ell\) and \(\tau=\ell/\sqrt r\), the scalar allowance in (23) obeys

\[
\frac{R_0+E_f}{N^2}
\le
\frac{L^2\ell^2+4L^2}{r}
+\frac{16\sqrt2\,\ell}{\sqrt r}.
\tag{24}
\]

It tends to zero with the gap and does not require an upper axial frequency. The statement holds for every fixed partition, including a fixed number of macroscopic blocks.

## Residual charge

The slow trace in (18) is ordinary. After (22) each child factor has the decomposition

\[
\mathscr H_n^{\rm all}
=\bigoplus_{\lambda\in\widehat{SU(n)}}
V_\lambda\otimes\mathcal M_\lambda,\qquad
Z_{n,\mu}^{\rm all}(t)
=\sum_\lambda(\dim V_\lambda)
Z_{n,\mu,\lambda}^{\rm mult}(t).
\tag{25}
\]

The child singlet trace is only the \(\lambda=0\) term. Before relaxation, the physical residual space consists of total invariants in the slow-coordinate-and-fermion space tensored with the fast space. Nontrivial slow representations can pair with dual fast representations. Enlarging this total-invariant space proves (18), but cannot replace its ordinary slow trace by a smaller singlet trace.

Nor does (12) by itself give a useful charged penalty. The actual fiber operator depends on the internal block matrices, and its eigenvectors or vacuum need not be independent of those variables. An invariant, internal-coordinate-independent reference excitation operator and a justified coherent comparison to it would be needed for the representation sum used in [two-block Gauss heat, (19)–(30)](two-block-gauss-heat.md). That earlier result explains precisely why its vacuum term is a singlet product while its excited terms contain charged multiplicity traces.

An immediate finite-external-representation consequence is available. For a finite-dimensional \(SU(N)\) representation \(R\), define the local multiplicity trace on
\((V_R^*\otimes L^2(\Omega;\mathcal F_N))^{SU(N)}\), using the same ambient differential operator. The isometry, projection, and domain proof tensor with \(V_R^*\), with all constants unchanged. Relaxing residual equivariance then yields

\[
Z_{\Omega,R}^{\rm mult}(\beta)
\le(\dim R)\,\mathcal R_{\boldsymbol n}(\beta,m,r,L,\tau),
\tag{26}
\]

where \(\mathcal R_{\boldsymbol n}\) is the complete right side of (23). For irreducible \(R\), the physical isotypic trace includes a further factor \(\dim R\). Equation (26) is not a replacement of ordinary child traces by representation-normalized singlet data.

## Prior result and scope

The [multiple-block geometry](dilute-geometry-review.md), equations (12)–(14), already proves the associated bundle and harmonic partial Vandermonde with the physical relative-center metric. The [local cluster theorem](cluster-local-trace.md) already gives actual multiblock axial Dirichlet heat bounds; its coarse trace proof replaces bounded internal Yukawa terms and its estimates have different amplitude and separation conditions. Its internal-quartic recovery also retains complete coefficients at the form level, while leaving the charged trace issue explicit.

The [two-block canonical heat theorem](two-block-canonical-heat.md) already retains ordinary interacting child traces on an actual normal tube, with internal time \(\beta/4\), a bound on all internal matrices, and its stated normal-branch hypothesis. The matrix heat mechanism in (17) is also already present in the coherent-block source. The exact dilation (21) appears in [the external-charge theorem, (26)](two-block-external-charge-heat.md).

The new combination here is the actual complete-block axial domain, a transverse-only block cap, no upper bound on the axial spread, coefficient one on the full slow Hamiltonian, and a direct arbitrary-block ordinary-child bound. No claim of a first multiblock heat theorem or new trace inequality is intended.

For a fixed number of macroscopic blocks, the gap condition allows block-scalar axial configurations whose regulator cost is only of order \(m^2r^2N^2\); it does not force the \(N^4\) cost of separating every individual eigenvalue. The transverse cap nevertheless excludes an uncontrolled part of the full physical thermal region. A global cover, localization cost, control of charged child traces, and every prescribed thermal limit remain open.

## Independent check

The [domain and dilation check](../msg/live-block-axial-domain-check18.md) and [matrix heat check](../msg/live-block-axial-gt-check18.md) were completed independently. The geometry and interaction components have separate audits. The [complete assembled review](complete-block-axial-heat-review.md) passed all 26 displays and the full supporting argument. A second whole-source reader independently passed the physical closure, constants, kernel hypothesis, charge scope, block dilation, center factor, and external-representation normalization. The only requested clarification was the explicit kernel hypothesis before (16), now stated and verified. No correction remains.
