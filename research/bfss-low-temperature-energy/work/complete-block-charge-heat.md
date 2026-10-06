# Complete block charge heat

This source promotes the [reviewed manuscript](../msg/complete-block-charge-heat18.md). All sixteen numbered displays and the supporting mathematical prose are preserved; only provenance and relative links change.

## Statement

The [charge task](../msg/complete-block-charge-task18.md) admits a coefficient-one physical heat comparison that retains exact residual projection and a finite positive polynomial in the fixed fermion occupation weight. Its coefficients are positive operators on the slow space. They are generally not scalar representation multiplicities. The zero-fermion coefficient already has a nonvanishing charged contribution from the moving bosonic vacuum, including on the actual fixed fast cap. Thus the frozen gap does not supply a uniform exponentially decaying bound on these charged operators.

This statement preserves the Hamiltonian, singlet space, positive regulator, normalization, and order of limits in the complete [entry](../ENTRY.md) and [problem](../input/problem.md). It uses the [committed complete-block axial theorem](complete-block-axial-heat.md), the new [fixed fermion estimate](../msg/complete-block-charge-fermion18.md), and the [projected heat proof](../msg/complete-block-charge-gt-check18.md). The [prior comparison](../msg/complete-block-charge-prior18.md) records the distinction from the three required charge sources. The result is local on the actual axial domain. No global singlet recurrence or thermal limit is proved.

## Physical input

Use the axial theorem's partition, spaces, group, base, cap, physical domain, and exact singlet isometry:

\[
N=\sum_{a=1}^k n_a,\qquad
H=S\!\left(\prod_aU(n_a)\right),\qquad
d=N^2-1,\quad d_s=\sum_an_a^2-1,\quad d_f=N^2-\sum_an_a^2,
\qquad D_f=8d_f.
\tag{1}
\]

Thus \(\mathscr H_s=L^2(\mathcal B;\mathcal F_s)\), \(\mathcal K_f=L^2(\mathcal C_\tau)\otimes\mathcal F_f\), and the actual physical image consists of total residual invariants in \(\mathscr H_s\otimes\mathcal K_f\). The open base imposes ordered cross-Sylvester gaps greater than \(r\) and \(\sum_{\mu=2}^9B_\mu^2<L^2I\), but no upper axial spectral bound. The fixed cap is \(\sum_{\mu=2}^9Y_\mu^2<\tau^2I\). All subsequent physical trace statements take \(\beta,m,r,L,\tau>0\).

The complete interacting slow Dirichlet operator and shifted fast boson are

\[
\begin{split}
A=-\frac{\Delta_B^{\rm D}}{2N}+V_N(B)+F_s(B)+\frac{Nm^2}{2}|B|^2,\\
H_b^{\rm D}(B)=-\frac{\Delta_Y^{\rm D}}{2N}
+\frac N2\sum_{\mu=2}^9\|[B_1,Y_\mu]\|_{\rm HS}^2,\qquad
N_b(B)=H_b^{\rm D}(B)-E_0(B)\ge0.
\end{split}
\tag{2}
\]

Here \(E_0(B)\) is the full-fast-space oscillator zero-point energy, rather than the larger cap ground energy. There are \(D_f\) real oscillator coordinates. The nonnegativity follows by Dirichlet min–max. The fixed axial sea in the fermion source defines an \(H\)-invariant number \(N_F^0\) with \(D_f\) complex modes and an \(H\)-trivial vacuum. For \(0<\theta<1\), put

\[
\begin{split}
b_\theta(B)&=N_b(B)+\theta rN_F^0,\\
R_\theta&=N^2L^2\tau^2+16\sqrt2\,d\,\tau+
\frac{\min(8d_f,4N^2)L^2}{(1-\theta)r},\\
\mathcal L_\theta&=(A\otimes I_f)\dotplus
\int_{\mathcal B}^{\oplus}I_s\otimes b_\theta(B)\,dB.
\end{split}
\tag{3}
\]

The fixed fermion source proves the complete-Fock lower bound needed for

\[
UD(q_{H_{N,m,\Omega}^{D,\mathrm{sing}}})
\subset D(q_{\mathcal L_\theta})\cap P(\mathscr H_s\otimes\mathcal K_f),
\qquad
q_{H_{N,m,\Omega}^{D,\mathrm{sing}}}[\Psi]
\ge q_{\mathcal L_\theta}[U\Psi]-R_\theta\|\Psi\|^2.
\tag{4}
\]

The domain assertion follows from the axial theorem's actual regulated coercivity, not from a fiberwise heat estimate. Its physical form norm controls the base and fast gradients, the positive slow and axial potentials, and \(|B|\). At fixed rank \(E_0(B)\) grows at most linearly in \(|B_1|\); \(N_F^0\) is bounded. Consequently each new separate form in (3) is controlled on the physical core, and completion proves (4). The form intersection contains compact smooth tensor sections and is dense. Both forms are invariant under the total residual action, so their intersection and its closure restrict to the invariant space. The auxiliary mass-dependent coercivity constant is used only to prove this inclusion; it is absent from \(R_\theta\).

In particular, the complete \(A\), including all slow Yukawa terms and the full slow mass, has coefficient one. The positive fast mass is discarded as in the axial theorem.

## Positive residual weight

Let \((U_s(h)f)(B)=R_s(h)f(h^{-1}B)\), and let \(V_f(h)\) be the fixed fast action. With normalized Haar measure,

\[
P=\int_HU_s(h)\otimes V_f(h)\,dh,\qquad
T_\beta(B)=e^{-\beta b_\theta(B)},\qquad
Q_\beta=\operatorname{Tr}_f\!\left(PM_{T_\beta}\right).
\tag{5}
\]

The actual bosonic family is covariant under simultaneous transformation of \(B\) and \(Y\). It need not be invariant under rotation of \(Y\) alone at a fixed \(B\). Covariance implies \([P,M_{T_\beta}]=0\), so their product is positive. The partial trace in (5) means the strong limit of its increasing positive diagonal sums in any fixed fast basis. It is well-defined although the decomposable operator \(M_{T_\beta}\) is not globally trace class. The projected heat source proves

\[
0\le Q_\beta\le C_{\beta,\theta}I,\qquad
[Q_\beta,U_s(h)]=0,\qquad
C_{\beta,\theta}=
\left(\frac{1+e^{-\beta\theta r}}{1-e^{-\beta r}}\right)^{D_f}.
\tag{6}
\]

The constant uses the exact fixed fermion trace and the bosonic frequency lower bound. In particular, it contains no slow Clifford multiplicity.

Min–max applied to (4), followed by closed-form Golden–Thompson on the residual invariant subspace, gives the actual projected physical estimate

\[
\boxed{\;
Z_{\Omega,N,m}^{D,\mathrm{sing}}(\beta)
\le e^{\beta R_\theta}
\operatorname{Tr}_{\mathscr H_s}
\!\left(e^{-\beta A/2}Q_\beta e^{-\beta A/2}\right).
\;}
\tag{7}
\]

The positive sandwich is finite because \(m>0\) gives a finite slow heat trace and (6) is uniform. The invariant comparison form domain may be larger than the physical image; this is a justified min–max enlargement. The exact abstract domain, partial-trace, and Golden–Thompson details are equations (1)–(12) of the projected heat source.

The corresponding weak operator formula makes the orbit dependence explicit:

\[
(Q_\beta f)(B)=
\int_H
\operatorname{Tr}_f\!\left(T_\beta(B)V_f(h)\right)
R_s(h)f(h^{-1}B)\,dh.
\tag{8}
\]

Covariance gives the equivalent fast factor
\(\operatorname{Tr}_f[V_f(h)T_\beta(h^{-1}B)]\). Its absolute value is bounded by \(C_{\beta,\theta}\), which justifies the weak integral. Individual factors in (8), or in the associated twisted slow heat-kernel formula, need not be nonnegative. The positivity used in (7) belongs to the complete operator in (5). No positive character expansion of the interacting slow kernel is assumed.

## Finite fermion polynomial

Let \(\Pi_q=1_{\{q\}}(N_F^0)\), \(0\le q\le D_f\). Each is a fixed invariant fast-fermion projection of rank \(\binom{D_f}{q}\). Define

\[
Q_{\beta,q}=
\operatorname{Tr}_f\!\left[
P\left(M_{e^{-\beta N_b(\cdot)}}\otimes\Pi_q\right)\right].
\tag{9}
\]

The bosonic heat factor and the two invariant projections commute on the total space. Partial-trace positivity and monotonicity therefore prove the exact finite positive expansion

\[
\boxed{\;
Q_\beta=\sum_{q=0}^{D_f}e^{-\beta\theta rq}Q_{\beta,q},
\qquad
0\le Q_{\beta,q}
\le\binom{D_f}{q}(1-e^{-\beta r})^{-D_f}I,
\qquad [Q_{\beta,q},U_s(h)]=0.
\;}
\tag{10}
\]

Equivalently, replace the fast factor in (8) by the product
\(\operatorname{Tr}_{b}[e^{-\beta N_b(B)}V_b(h)]\,
\operatorname{Tr}_{\mathcal F_f}[\Pi_qR_f(h)]\).
Thus all actual fermion representation multiplicities remain encoded in (9); the binomial bound is optional. The \(q=0\) term keeps the complete moving bosonic heat operator. It is not a slow singlet projection.

Write the compact-group decomposition, including the slow orbital action, as

\[
\mathscr H_s=\bigoplus_{\pi\in\widehat H}V_\pi\otimes\mathcal M_\pi,\qquad
A=\bigoplus_\pi I\otimes A_\pi,\qquad
Q_{\beta,q}=\bigoplus_\pi I\otimes Q_{\beta,q,\pi}.
\tag{11}
\]

Only occurring representations are included, and \(d_\pi=\dim V_\pi\). The exact right side of (7) becomes

\[
\boxed{\;
e^{\beta R_\theta}
\sum_{\pi\in\widehat H}d_\pi
\sum_{q=0}^{D_f}e^{-\beta\theta rq}
\operatorname{Tr}_{\mathcal M_\pi}
\!\left(e^{-\beta A_\pi/2}
Q_{\beta,q,\pi}e^{-\beta A_\pi/2}\right).
\;}
\tag{12}
\]

Every summand is nonnegative. The multiplicity operators \(Q_{\beta,q,\pi}\) need not commute with \(A_\pi\). This is the weighted charged heat expression actually established at coefficient one. For a slow-coordinate-independent invariant fast reference, Schur orthogonality instead gives \(Q_{\beta,\pi}=w_{\pi^*}/d_\pi\), recovering the earlier scalar sum \(\sum_\pi Z_\pi^{\rm mult}w_{\pi^*}\). That special reduction does not apply to the present actual fiber.

## Charge criterion

For any prescribed nonnegative representation labels \(p_\pi\), a sufficient uniform estimate would be

\[
Q_{\beta,\pi}:=\sum_qe^{-\beta\theta rq}Q_{\beta,q,\pi}
\le C_{\beta,s}e^{-sp_\pi}I_{\mathcal M_\pi}.
\tag{13}
\]

It would immediately yield
\(Z_{\Omega,N,m}^{D,\mathrm{sing}}(\beta)
\le e^{\beta R_\theta}C_{\beta,s}
\sum_\pi d_\pi e^{-sp_\pi}Z_\pi^{\rm mult}(\beta)\).
For the normalization used in the bounded charged-to-singlet theorem, the stronger right side \(C_{\beta,s}e^{-sp_\pi}/d_\pi^2\) in (13) instead yields normalized multiplicity traces \(Z_\pi^{\rm mult}/d_\pi\).

Criterion (13) is sufficient for this particular slow Hamiltonian, rather than necessary. A weaker estimate of the thermally weighted traces in (12) could succeed even if (13) fails. It is equivalent to its trace inequality against every positive equivariant slow test operator, which explains both its strength and the scope of the following obstruction.

## Actual bosonic obstruction

The [bosonic check](../msg/complete-block-charge-boson-check18.md) proves an explicit instance on the \(N=3\), \(2+1\) partition. Set \(B_\mu=0\) initially for \(\mu\ge2\), and choose

\[
B_1(\mathbf n)=
\operatorname{diag}\!\left(-\frac\mu3I_2+t\,\mathbf n\cdot\boldsymbol\sigma,
\frac{2\mu}3\right),\qquad
E_{\mathbf n}=\mu I_2-t\,\mathbf n\cdot\boldsymbol\sigma,\qquad
\mu=ar,\quad t=br,\quad a-b>1,\quad b>0.
\tag{14}
\]

Here \(\mathbf n\in S^2\), and each of the eight complex \(\mathbb C^2\) fast species has frequency matrix \(E_{\mathbf n}\). The full-space normalized Gaussian vacuum \(\Omega_{\mathbf n}\) is covariant and has zero \(N_b\)-energy. With \(\eta=b/a\in(0,1)\), its overlap and the adjoint eigenvalue of the vacuum partial-trace kernel on the normalized orbit are

\[
\begin{split}
\langle\Omega_{\mathbf n},\Omega_{\mathbf n'}\rangle
&=w(\mathbf n\cdot\mathbf n'),\qquad
w(s)=
\left(\frac{1-\eta^2}{1-\eta^2(1+s)/2}\right)^8,\\
\lambda_1&=\frac12\int_{-1}^1s\,w(s)\,ds
\ge\frac43\eta^2(1-\eta^2)^8>0 .
\end{split}
\tag{15}
\]

The overlap is a direct complex-Gaussian determinant integral. Its derivative is at least \(4\eta^2(1-\eta^2)^8\), proving the displayed lower bound by antisymmetrizing the integral over \(s>0\). The spherical convolution eigenvalue is the standard normalized degree-one integral, so the slow adjoint weight is independent of \(r\). Invariant compact shell cutoffs in \((\mu,t)\) and a transverse invariant bump give slow \(L^2\) tests supported on a positive-volume part of the actual base. A single measure-zero orbit is not used as an operator test.

This also transfers to the actual cap at any fixed \(\tau>0\). On a compact shell let \(\gamma=a_{\min}-b_{\max}>1\), so every frequency is at least \(\gamma r\). A radial cutoff of the Gaussian, supported in the Hilbert–Schmidt ball contained in \(\mathcal C_\tau\), has shifted oscillator Rayleigh quotient at most \(C(N\tau^2)^{-1}e^{-cr\tau^2}\), with constants uniform on the shell. Denote the cap ground shift by \(\delta_r\). Full-space oscillator min–max gives a gap at least \(\gamma r\) above the full Gaussian and bounds all excited cap eigenvalues from below by the corresponding full-space levels. If the cap ground state is extended by zero, its squared component orthogonal to the Gaussian is at most \(\delta_r/(\gamma r)\). Consequently the zero-extended cap semigroup converges in trace norm to the Gaussian projector as \(r\to\infty\), uniformly on the shell: the ground exponential tends to one, the ground projection converges, and the excited trace is bounded by \((1-e^{-\beta\gamma r})^{-32}-1\).

The twisted trace converges uniformly in the residual group because every group operator has norm one. Equation (15) therefore gives, for all sufficiently large \(r\), a positive constant lower bound on an actual capped \(Q_{\beta,0}\) adjoint test. Since \(Q_\beta\ge Q_{\beta,0}\), criterion (13) cannot hold uniformly over these allowed backgrounds with fixed positive adjoint label, \(s\) proportional to \(\beta r\), and a prefactor subexponential in \(\beta r\).

The argument also works for a shrinking cap \(\tau_r=r^{-a_0}\) with \(0<a_0<1/2\): the ground-shift bound is \(O(r^{2a_0}e^{-c r^{1-2a_0}})\), which still tends to zero. At fixed \(L,\theta\), this choice simultaneously gives \(R_\theta/N^2\to0\). Thus a vanishing normalized scalar allowance alone does not repair (13).

The oscillator-width cap requires a separate analysis. For \(\tau=\ell/\sqrt r\) with fixed \(\ell\), the scaled cap is fixed and its ground shift grows as \(r\) times a positive scaled Dirichlet defect. No nonzero limiting capped weight is asserted in that regime. Nor does the example disprove a physical projected heat estimate exploiting the complete slow kinetic energy, its regulator, or its Gibbs distribution. It rules out a uniform fast-weight extraction based on the frozen gap and residual covariance alone. The earlier cluster source already records the frozen anisotropic-vacuum issue; (14)–(15) and the cap passage test its precise projected operator form.

## Multiplicity and ordinary fallback

The relative-center fermion module is neutral under \(H\) and has dimension \(2^{8(k-1)}\). It is untouched by \(A\) and by every \(Q_{\beta,q}\). Hence that factor extracts exactly from (7), (10), or each trace in (12), even on the coupled base. The relative-center bosons remain variables in both the slow operator and the weight. Their frequencies cannot be factored out of (12).

If one uses only (6), the justified Dirichlet enlargement of the slow base to all block coordinates gives the ordinary fallback

\[
\boxed{\;
Z_{\Omega,N,m}^{D,\mathrm{sing}}(\beta)
\le e^{\beta R_\theta}
\left(\frac{1+e^{-\beta\theta r}}{1-e^{-\beta r}}\right)^{D_f}
\frac{2^{8(k-1)}}{[2\sinh(\beta m/2)]^{9(k-1)}}
\prod_{a=1}^kZ_{n_a,m/s_a}^{\rm all}(\beta s_a),
\qquad
s_a=(n_a/N)^{1/3}.
\;}
\tag{16}
\]

The exact center oscillator frequency is \(m\); the internal dilation is
\(H_{n_a\mid N,m}^{\rm all}\simeq s_aH_{n_a,m/s_a}^{\rm all}\).
These are the already proved axial dilation and multiplicity. A rank-one internal factor is one, and no additional factor \(2^{8d_s}\) is present. For fixed \(\theta<1\), \(L,\ell\), and \(\tau=\ell/\sqrt r\), \(R_\theta/N^2\) tends to zero with \(r\). Formula (16) need not improve the previous scalar fast bound; the gain is the retained positive operator information in (10)–(12).

## Comparison and remaining work

The cluster charge theorem already converts complete reference occupation into Casimir or degree penalties, but its independently invariant bosonic reference needs bounded longitudinal amplitude and a controlled comparison cost. Charge-amplitude control absorbs a specifically derived charge-aligned force; it neither identifies the moving-vacuum weight with such a force nor bounds charged heat by singlet heat. The bounded charge-to-singlet theorem needs a symmetric bounded internal domain and pays a nondecaying amplitude cost. Those hypotheses remain material on the present unbounded axial base.

The two-block Gauss, external-charge, and near-unit theorems already use projected matrix heat and scalar representation weights for a dressed reference independent of the internal coordinates. The present statement is not a new Golden–Thompson mechanism. Its additional output is the actual covariant-fiber positive weight, with all fixed fermion occupation sectors retained, under the coefficient-one and no-axial-upper-bound hypotheses.

The next analytic question is a bound on the actual slow Gibbs averages in (12), or a coherent bosonic reference comparison whose derivative and squeezing costs are controlled under the desired scaling. Covariance alone supplies neither. The [squeezing check](../msg/complete-block-charge-squeeze-check18.md) also shows that a coordinate-dependent squeeze changes the slow derivative; its connection cannot simply be dropped while keeping coefficient one.

## Independent check

The [complete independent review](complete-block-charge-heat-review.md) passes all sixteen numbered displays and the complete supporting prose, including the actual physical closure, positive polynomial, multiplicity, Gaussian obstruction, uniform shell gap, actual-cap passage, and ordinary fallback. A separate checker passed all twenty-four bosonic-source displays and their complete prose. The projected heat source also has an independent analytical audit of the restricted forms, positive partial trace, group-action orientation, and multiplicity normalization. No frozen axial source, status, journal, or commit is modified here.
