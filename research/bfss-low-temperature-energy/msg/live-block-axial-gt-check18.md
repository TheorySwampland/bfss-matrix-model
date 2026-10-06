# Fixed fast fiber and interacting slow heat trace

## Result and provenance

The proposed complete-block axial comparison can retain the actual interacting slow heat kernel. The required trace theorem is valid for an unbounded base and an infinite-dimensional fixed fast fiber. It does not require entrywise positivity of the slow matrix kernel or differentiation of fast eigenvectors.

The complete [entry](../ENTRY.md), [problem](../input/problem.md), and [axial extension instruction](live-axial-subfamily-root18.md) were read. The mechanism already appears in [coherent block stability](../work/coherent-block-stability.md), equations (15)–(17), with a bounded base and an explicitly checked fixed Hermite approximation. The present note records the general closed-form version, its canonical heat diagonal, and its unbounded-base justification. It does not claim a new physical slice construction or a new Golden–Thompson mechanism.

## Closed form

Let \((U,\mu)\) be a sigma-finite base, let \(\mathcal F_s\) be a finite-dimensional slow fermion space, and let \(\mathcal K_f\) be a separable fixed fast Hilbert space. Put

\[
\mathscr H_s=L^2(U,\mu;\mathcal F_s),\qquad
\mathscr H=\mathscr H_s\otimes\mathcal K_f.
\tag{1}
\]

Let \(A\) be a densely defined self-adjoint operator on \(\mathscr H_s\), bounded below. It may include the complete slow kinetic energy, interacting bosonic potential, matrix Yukawa potential, scalar regulator, and its actual base Dirichlet boundary. Let \(h(x)\) be a measurable self-adjoint family on \(\mathcal K_f\), with a common lower bound. Define

\[
\mathsf A=A\otimes I_f,\qquad
\mathsf B=\int_U^\oplus I_s\otimes h(x)\,d\mu(x),
\qquad
H=\mathsf A\dot+\mathsf B.
\tag{2}
\]

The dot denotes the sum of the closed semibounded forms. Its operator is taken on

\[
\mathscr H_0=\overline{D(q_{\mathsf A})\cap D(q_{\mathsf B})}^{\,\mathscr H}.
\tag{3}
\]

If the form intersection is dense, this is the full ambient space. Otherwise every heat operator of \(H\) below is extended by zero on \(\mathscr H_0^\perp\). Both individual summands in (2) remain densely defined. A fixed Dirichlet fast cap is handled by taking \(\mathcal K_f=L^2(\mathcal C;\mathcal F_f)\), with its Dirichlet operator inside \(h(x)\); no infinite wall is necessary.

Assume \(e^{-tA}\) has a measurable matrix kernel \(K_A(t;x,y)\), with the usual self-adjoint kernel symmetry. Specify its diagonal canonically, for the time in use, by

\[
D_A(\beta;y)
=\int_U K_A(\beta/2;x,y)^*K_A(\beta/2;x,y)\,d\mu(x),
\qquad d_A(\beta;y)=\operatorname{tr}_{\mathcal F_s}D_A(\beta;y).
\tag{4}
\]

For a continuous geometric heat kernel, \(D_A(\beta;y)=K_A(\beta;y,y)\). Formula (4), rather than an arbitrary representative on a measure-zero diagonal, is the convention in the general measurable case. It is positive semidefinite. Assume this diagonal is finite almost everywhere; the intended finite-dimensional Schrödinger kernels satisfy this condition. Set

\[
Z_f(\beta;x)=\operatorname{Tr}_{\mathcal K_f}e^{-\beta h(x)}.
\tag{5}
\]

Then, with extended nonnegative traces,

\[
\boxed{
\operatorname{Tr}_{\mathscr H_0}e^{-\beta H}
\le
\int_U d_A(\beta;x)Z_f(\beta;x)\,d\mu(x).
}
\tag{6}
\]

In particular, if \(Z_f(\beta;x)\le C_\beta\) almost everywhere, then

\[
\boxed{
\operatorname{Tr}_{\mathscr H_0}e^{-\beta H}
\le C_\beta\operatorname{Tr}_{\mathscr H_s}e^{-\beta A}.
}
\tag{7}
\]

The trace on the right retains the actual slow matrix Hamiltonian. No scalar replacement of its Yukawa term is part of (6) or (7).

## Positive sandwich

The closed-form Golden–Thompson inequality gives

\[
\operatorname{Tr}_{\mathscr H_0}e^{-\beta H}
\le
\operatorname{Tr}_{\mathscr H}
\left(e^{-\beta\mathsf A/2}e^{-\beta\mathsf B}e^{-\beta\mathsf A/2}\right).
\tag{8}
\]

A precise source is Fumio Hiai, *Log-majorizations and norm inequalities for exponential operators*, Banach Center Publications 38 (1997), 119–181: Theorem 3.6 specifies the form-sum convention and Corollary 3.9, equation (3.11), gives the trace inequality. Both summands may be unbounded and neither heat operator separately has to be trace class. See the [publisher's primary source](https://impan.pl/en/publishing-house/banach-center-publications/all/38/0/109710/log-majorizations-and-norm-inequalities-for-exponential-operators) and [full paper](https://matwbn.icm.edu.pl/ksiazki/bcp/bcp38/bcp3818.pdf).

Let \(W(x)=e^{-\beta h(x)/2}\) and define the bounded operator

\[
T=(e^{-\beta A/2}\otimes I_f)M_{I_s\otimes W}.
\tag{9}
\]

The positive sandwich in (8) is \(TT^*\), so its extended trace is \(\|T\|_{\mathrm{HS}}^2\). The kernel of (9) is exactly

\[
K_T(x,y)=K_A(\beta/2;x,y)\otimes W(y).
\tag{10}
\]

Thus tensor Hilbert–Schmidt norms, Tonelli, and (4) give

\[
\begin{aligned}
\operatorname{Tr}(TT^*)
&=\iint_{U\times U}
\|K_A(\beta/2;x,y)\|_{\mathrm{HS}(\mathcal F_s)}^2
\operatorname{Tr}_{\mathcal K_f}e^{-\beta h(y)}\,d\mu(x)d\mu(y)\\
&=\int_U d_A(\beta;y)Z_f(\beta;y)\,d\mu(y).
\end{aligned}
\tag{11}
\]

This is an equality, not a domination estimate for off-diagonal matrix entries. Positivity of the operator sandwich and of the canonical diagonal is sufficient.

For an explicit infinite-fiber and unbounded-base justification, choose a fixed fast orthonormal basis \((e_j)\), its increasing finite-rank projections \(P_\ell\), and finite-measure sets \(E_\ell\uparrow U\) on which \(d_A(\beta;\cdot)\) is bounded. Apply the Hilbert–Schmidt kernel identity first to \(TF_\ell\), where \(F_\ell=M_{1_{E_\ell}}\otimes I_s\otimes P_\ell\). Its squared norm is

\[
\|TF_\ell\|_{\mathrm{HS}}^2
=\int_{E_\ell}d_A(\beta;y)
\sum_{j\le\operatorname{rank}P_\ell}\|W(y)e_j\|^2\,d\mu(y).
\tag{12}
\]

The common fiber lower bound makes each integral finite. Since \(F_\ell\uparrow I\), normality of the positive trace and monotone convergence give (11), including the value infinity. The projections are only used to calculate the bounded sandwich. No compression of \(h(x)\), no uniform Hermite-core claim over an unbounded base, and no exchange of a trace with a strong limit are required here. The same half-time argument without the fast factor gives \(\int_U d_A(\beta;x)d\mu(x)=\operatorname{Tr}e^{-\beta A}\), proving (7).

## Product limit

For completeness, the inequality in (8) also follows directly from finite positive Trotter products. Shift the two summands separately so that they are nonnegative; their scalar shifts cancel in the final inequality. For an integer \(m\ge1\), put

\[
S_m=e^{-\beta\mathsf A/m},\qquad
Q_m=e^{-\beta\mathsf B/m},\qquad
L_m=(S_m^{1/2}Q_mS_m^{1/2})^m.
\tag{13}
\]

The Araki–Lieb–Thirring inequality for bounded positive operators gives, as extended positive traces,

\[
\operatorname{Tr}L_m
\le\operatorname{Tr}(S_m^{m/2}Q_m^mS_m^{m/2})
=\operatorname{Tr}\left(e^{-\beta\mathsf A/2}e^{-\beta\mathsf B}e^{-\beta\mathsf A/2}\right).
\tag{14}
\]

This follows from Hiai's Theorem 3.4 and its symmetric-norm Corollary 3.5. It does not require finite rank or invertibility. The closed-form product formula gives \((Q_mS_m)^m\to e^{-\beta H}P_0\) strongly. Its symmetric form follows from

\[
L_mS_m^{1/2}=S_m^{1/2}(Q_mS_m)^m,
\qquad S_m^{1/2}\longrightarrow I\quad\hbox{strongly},
\tag{15}
\]

because \(\|L_m\|\le1\). The possibly nondense common-domain version is also stated explicitly in [Arendt–Ulm, Theorem 5](https://www.uni-ulm.de/fileadmin/website_uni_ulm/mawi.inst.020/arendt/downloads/pubbib/short/1997-AreUlm-TrtPrdFrmPrj.pdf). Lower semicontinuity of the positive trace now gives (8). Finiteness of (11) proves trace-classness of the limit; convergence in trace norm was not presumed.

## Physical interface

For the complete-block axial candidate, the slow color space is the fixed block-diagonal traceless algebra and the fast color space is its fixed cross-block complement. With \(Y_1=0\), the fast bosonic space and its Gram cap are independent of \(B\). The full Clifford module has a fixed graded tensor factorization into slow and fast modules. The retained Hamiltonians are even, so they act as ordinary tensor factors in (2). In particular, block-diagonal \(B\) preserves both color spaces under commutation, and its Yukawa operator splits into the slow term in \(A\) and the fast term in \(h(B)\).

With all block-diagonal traceless colors assigned to the slow factor, their dimension is \(\sum_i n_i^2-1\). This includes the \(k-1\) relative-center colors and their \(2^{8(k-1)}\) fermion multiplicity. That factor is already part of the slow trace. The older coherent-block note assigns those relative fermions to its fast factor instead; the two conventions must not be combined by counting the same multiplicity twice.

Any remaining \(Y\)-dependent interaction mixing slow and fast fermions must first be retained in a valid more general comparison or bounded by the stated allowance. It cannot be put into an operator claimed to act as \(I_s\otimes h(B)\). The product of traces in (11) uses this tensor condition exactly.

Suppose an actual physical isometry \(V\) and a constant \(C\) satisfy

\[
V D(q_{\mathrm{phys}})\subset D(q_{\mathsf A})\cap D(q_{\mathsf B}),
\qquad
q_{\mathrm{phys}}[u]\ge q_H[Vu]-C\|u\|^2.
\tag{16}
\]

Then min–max and (6) yield

\[
\operatorname{Tr}_{\mathrm{phys}}e^{-\beta H_{\mathrm{phys}}}
\le e^{\beta C}\int_U d_A(\beta;B)Z_f(\beta;B)\,d\mu(B).
\tag{17}
\]

The image may obey the coupled residual \(S\prod_iU(n_i)\) equivariance condition. It is enlarged only after (16). The comparator need not preserve that image. The slow trace retained in (7) is the full slow trace on its coefficient space; it cannot be replaced by separately singlet child traces, since total residual invariants can pair nontrivial slow and fast charges.

A compact smooth physical core inside the actual product cap supplies the initial domain inclusion. If the core comparison is coercive after a common scalar shift, applying it to differences and using completeness passes the inclusion to the physical form closure. A maximal weak-Sobolev chart domain is not automatically the required Dirichlet domain.

At fixed rank and positive scalar mass, the actual slow matrix Schrödinger operator is separately semibounded. Its bosonic quartic potential is nonnegative, and its finite-dimensional Yukawa norm is at most \(c_N|B|\); completing the scalar square against part of the regulator gives a confining oscillator lower comparison. This establishes finite slow heat traces by min–max. The pointwise matrix-potential lower bound also supplies scalar semigroup domination for the usual Dirichlet Schrödinger realization, and the smooth interior coefficients supply its local heat kernel; kernel existence remains an explicit premise of the abstract statement. These auxiliary checks do not replace the actual slow operator in (6), (7), or (17), nor introduce their coercivity constant into the displayed heat allowance. If the regulator is removed, separate semiboundedness, kernel existence, and trace integrability must still be checked; the trace theorem does not infer them from a formal expression.

The only new task-specific physical inputs are the actual complete-block isometry and closed domain, the kinetic comparison retaining the desired coefficient of the slow Hamiltonian, and a uniform fast lower/heat bound. Those are not proved by this abstract trace step. No global cover, mass-removal interchange, planar limit, or low-temperature coefficient follows from (6).

## Independent check

An independent analytical checker verified the form-sum hypothesis, the canonical diagonal, the exact tensor Hilbert–Schmidt factorization, the unbounded-base trace criterion, and the positive Trotter limit. The checker found no counterexample under these assumptions. The physical complete-block construction remains a separate input.
