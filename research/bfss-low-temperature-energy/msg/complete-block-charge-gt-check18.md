# Complete-block projected matrix heat

## Result and input

The complete-block axial heat argument admits an exact residual-projected Golden–Thompson bound with the actual interacting slow Hamiltonian. The resulting fast weight is a positive, generally nonlocal operator on the slow space. It is not a scalar multiplicity weight obtained by diagonalizing a frozen fast fiber. An operator estimate on its slow isotypic components is a sufficient charge criterion. A frozen excitation gap and covariance alone do not imply that criterion.

The complete [entry](../ENTRY.md), [problem](../input/problem.md), and [charge task](complete-block-charge-task18.md) were read. The required prior comparison uses [cluster charge control](../work/cluster-charge-control.md), [charge amplitude control](../work/charge-amplitude-control.md), and [bounded charge-to-singlet comparison](../work/bounded-charge-singlet.md). The [committed axial theorem](../work/complete-block-axial-heat.md) supplies the actual geometric isometry and closed-domain method. This note proves the projected trace statement and isolates its missing charge estimate; the new fermionic occupation comparison remains a separate input.

## Covariant fixed fiber

Let a compact group \(H\) act on a sigma-finite measure space \((\mathcal B,dB)\), preserving its measure, and let \(R_s\) and \(V_f\) be unitary representations on a finite-dimensional slow coefficient space \(\mathcal F_s\) and a separable fast space \(\mathcal K_f\). Set

\[
\mathscr H_s=L^2(\mathcal B;\mathcal F_s),\qquad
(U_s(g)u)(B)=R_s(g)u(g^{-1}B),\qquad
\mathscr H=\mathscr H_s\otimes\mathcal K_f.
\tag{1}
\]

All representations are strongly continuous. Let \(A\) be a semibounded self-adjoint operator on \(\mathscr H_s\), commuting with \(U_s\). Let \(b(B)\) be a measurable nonnegative self-adjoint fast family with covariance

\[
b(gB)=V_f(g)b(B)V_f(g)^*,\qquad
\mathsf b=\int_{\mathcal B}^{\oplus}I_s\otimes b(B)\,dB,
\qquad
P=\int_H U_s(g)\otimes V_f(g)\,dg.
\tag{2}
\]

The covariance is understood in the spectral or semigroup sense for each group element. It implies that \(P\) reduces \(\mathsf b\). It does not assert that a frozen \(b(B)\) commutes with \(V_f(H)\).

Assume the intersection of the two closed form domains is dense, and define

\[
L=(A\otimes I_f)\dotplus\mathsf b.
\tag{3}
\]

Both forms are invariant under the total group action, and \(P\) preserves their domains. The restricted intersection is dense in \(P\mathscr H\): apply the bounded projection \(P\) to an ambient form-core approximation. The restriction of (3) is consequently the sum of the restricted closed forms. This is the domain statement needed before applying Golden–Thompson on the invariant subspace.

At a fixed \(\beta>0\), put

\[
T_\beta(B)=e^{-\beta b(B)},\qquad
E_\beta=e^{-\beta\mathsf b},\qquad
Z_f(\beta;B)=\operatorname{Tr}_fT_\beta(B),
\qquad
\operatorname*{ess\,sup}_B Z_f(\beta;B)\le C_\beta<\infty.
\tag{4}
\]

The global decomposable operator \(E_\beta\) need not be trace class on \(\mathscr H\), even though every fiber trace in (4) is finite.

For a finite numerical heat bound, assume additionally \(\operatorname{Tr}_{\mathscr H_s}e^{-\beta A}<\infty\), or directly that the weighted sandwich below is finite. Without this extra integrability, the inequalities remain valid as extended nonnegative trace statements. The actual positive-mass slow operator meets the finite-heat condition.

## Positive partial trace

Since \(P\) commutes with \(E_\beta\),

\[
0\le PE_\beta=E_\beta^{1/2}PE_\beta^{1/2}\le E_\beta.
\tag{5}
\]

Choose any orthonormal fast basis \((e_j)\), and let \(J_j u=u\otimes e_j\). The finite partial sums obey

\[
Q_{\beta,n}=\sum_{j=1}^nJ_j^*PE_\beta J_j,
\qquad
0\le Q_{\beta,n}\uparrow Q_\beta
\le M_{Z_f(\beta;\cdot)}\le C_\beta I_s.
\tag{6}
\]

Indeed, the partial trace of the upper bound in (5) is multiplication by the sum of the first \(n\) diagonal matrix elements of \(T_\beta(B)\), bounded by (4). Monotone bounded positive operators converge strongly, which defines \(Q_\beta\). For each slow vector, its quadratic form is the ordinary positive trace of a fast compression of \(PE_\beta\). This proves basis independence and gives the precise meaning of

\[
Q_\beta=\operatorname{Tr}_f(PE_\beta).
\tag{7}
\]

No global trace-class assumption on \(PE_\beta\) is needed. Total covariance and invariance of the fast trace under unitary changes of basis give

\[
U_s(g)Q_\beta U_s(g)^*=Q_\beta.
\tag{8}
\]

For every positive trace-class slow test \(D\), positive basis sums and Tonelli give the useful pairing identity

\[
\operatorname{Tr}_{\mathscr H}
\bigl[(D^{1/2}\otimes I_f)PE_\beta(D^{1/2}\otimes I_f)\bigr]
=\operatorname{Tr}_{\mathscr H_s}(D^{1/2}Q_\beta D^{1/2})
\le C_\beta\operatorname{Tr}D.
\tag{9}
\]

This identity also holds with extended positive traces when the two sides are defined by increasing positive basis sums.

## Projected Golden–Thompson

Apply closed-form Golden–Thompson to the two restricted semibounded operators on \(P\mathscr H\). Since their semigroups commute with \(P\), the resulting positive sandwich is

\[
\begin{aligned}
\operatorname{Tr}_{P\mathscr H}e^{-\beta L|_{P\mathscr H}}
&\le\operatorname{Tr}_{\mathscr H}
\bigl[(e^{-\beta A/2}\otimes I_f)PE_\beta
(e^{-\beta A/2}\otimes I_f)\bigr]\\
&=\operatorname{Tr}_{\mathscr H_s}
\bigl(e^{-\beta A/2}Q_\beta e^{-\beta A/2}\bigr)\\
&\le C_\beta\operatorname{Tr}_{\mathscr H_s}e^{-\beta A}.
\end{aligned}
\tag{10}
\]

The precise trace theorem is Hiai's Corollary 3.9, equation (3.11), with the closed-form convention of Theorem 3.6 in [the primary paper](https://matwbn.icm.edu.pl/ksiazki/bcp/bcp38/bcp3818.pdf). The [fixed-fiber proof](live-block-axial-gt-check18.md) also supplies the positive-product derivation. Formula (9) proves the middle equality, including an unbounded base and infinite-dimensional fiber. Finite-dimensional fast projections need not commute with the group because they are used only to define the partial trace after (5); they are not compressed comparison Hamiltonians.

For an actual physical isometry \(U\), suppose its closed-domain comparison has already established

\[
UD(q_{\rm phys})\subset D(q_L)\cap P\mathscr H,
\qquad
q_{\rm phys}[\Psi]\ge q_L[U\Psi]-\mathcal E\|\Psi\|^2.
\tag{11}
\]

Then min–max, retaining the residual invariant space, and (10) yield

\[
\boxed{
Z_{\rm phys}(\beta)
\le e^{\beta\mathcal E}
\operatorname{Tr}_{\mathscr H_s}
\bigl(e^{-\beta A/2}Q_\beta e^{-\beta A/2}\bigr).
}
\tag{12}
\]

The physical image need not exhaust the invariant comparison form domain. The invariant comparison space is enlarged only after (11). No scalar replacement of the slow Yukawa, change of its kinetic coefficient, or positivity assumption on its heat character occurs.

## Kernel orientation

Define the generally complex fast twisted trace

\[
\chi_\beta(B,g)
=\operatorname{Tr}_f\!\left[V_f(g)T_\beta(g^{-1}B)\right]
=\operatorname{Tr}_f\!\left[T_\beta(B)V_f(g)\right].
\tag{13}
\]

The second equality uses covariance and cyclicity of a trace-class factor. Its absolute value is at most \(Z_f(\beta;B)\le C_\beta\). The exact weak operator formula is

\[
\boxed{
(Q_\beta u)(B)
=\int_H\chi_\beta(B,g)R_s(g)u(g^{-1}B)\,dg.
}
\tag{14}
\]

For slow vectors \(u,v\), the absolute value of the integrand in the corresponding \((B,g)\) pairing is bounded in integral by \(C_\beta\|u\|\|v\|\), by Cauchy–Schwarz and invariance of the base measure. Taking fast diagonal matrix elements before the group integral is justified because the sum of their absolute values is bounded by the trace norm of \(V_f(g)T_\beta(g^{-1}B)\), again at most \(C_\beta\). Thus (14) is valid without finite fast rank or finite base measure. It describes an operator supported along group orbits, and generally has no ordinary pointwise integral kernel with respect to two independent base variables.

When the slow heat semigroup has its usual continuous matrix kernel \(K_A\) and finite trace, the same expression can be written

\[
\operatorname{Tr}\bigl(e^{-\beta A/2}Q_\beta e^{-\beta A/2}\bigr)
=\int_Hdg\int_{\mathcal B}dB\,
\chi_\beta(B,g)
\operatorname{tr}_{\mathcal F_s}\!\left[
R_s(g)K_A(\beta;g^{-1}B,B)\right].
\tag{15}
\]

The equivalent orientation is \(\operatorname{tr}[K_A(\beta;B,gB)R_s(g)]\). Half-time kernel Cauchy–Schwarz bounds the slow factor by the geometric mean of the two canonical heat diagonals; covariance makes those scalar diagonals equal. Thus the absolute integral is at most \(C_\beta\operatorname{Tr}e^{-\beta A}\). Formula (10), rather than (15), is the primary statement when only measurable kernels are available. Individual integrands in (15) need not be positive; positivity belongs to the complete operator in (5) and its partial trace.

## Charge criterion

The compact-group decompositions are

\[
\mathscr H_s=\bigoplus_{\pi\in\widehat H}V_\pi\otimes\mathcal M_\pi,
\qquad
A=\bigoplus_\pi I_{V_\pi}\otimes A_\pi,
\qquad
Q_\beta=\bigoplus_\pi I_{V_\pi}\otimes Q_{\beta,\pi}.
\tag{16}
\]

The two multiplicity-space operators need not commute. Equation (12) has the exact positive right-hand expression

\[
e^{\beta\mathcal E}
\sum_\pi d_\pi\operatorname{Tr}_{\mathcal M_\pi}
\bigl(e^{-\beta A_\pi/2}Q_{\beta,\pi}e^{-\beta A_\pi/2}\bigr),
\qquad d_\pi=\dim V_\pi.
\tag{17}
\]

For prescribed nonnegative charge labels \(p_\pi\), let \(\mathcal P\) act by \(p_\pi\) on the entire slow isotypic component. The following is a sufficient operator criterion:

\[
Q_{\beta,\pi}\le C_{\beta,s}e^{-sp_\pi}I_{\mathcal M_\pi}
\quad\hbox{for every occurring }\pi,
\qquad\Longleftrightarrow\qquad
Q_\beta\le C_{\beta,s}e^{-s\mathcal P}.
\tag{18}
\]

Since \(A\) commutes with \(\mathcal P\), it gives

\[
\boxed{
Z_{\rm phys}(\beta)
\le e^{\beta\mathcal E}C_{\beta,s}
\operatorname{Tr}_{\mathscr H_s}
e^{-\beta A-s\mathcal P}.
}
\tag{19}
\]

This remains a charge-weighted ordinary slow trace. A criterion with the stronger scalar \(C_{\beta,s}e^{-sp_\pi}/d_\pi^2\) in (18) instead produces a sum of normalized multiplicity traces \(Z_\pi/d_\pi\). Equation (18) is equivalent to its trace inequality against every positive equivariant trace-class test: rank-one tests in a multiplicity space prove necessity in that universal statement. It is only sufficient for a single specified slow Hamiltonian; its thermally weighted average may obey a sharper bound than its operator norm.

For comparison, if the fast operator is independent of all slow variables and commutes with \(V_f(H)\), decompose its heat operator into fast isotypes and let \(w_\mu\) be its multiplicity trace. Schur orthogonality then gives

\[
Q_{\beta,\pi}=\frac{w_{\pi^*}}{d_\pi}I,
\qquad
\operatorname{Tr}\bigl(e^{-\beta A/2}Q_\beta e^{-\beta A/2}\bigr)
=\sum_\pi Z_\pi(\beta)w_{\pi^*},
\quad
Z_\pi(\beta)=\operatorname{Tr}_{\mathcal M_\pi}e^{-\beta A_\pi}.
\tag{20}
\]

This is the exact normalization of the older Gauss representation sum. A center-dependent reference with center-independent fast representation heat multiplicities gives the same formula after the center step. Mere covariance of the actual fast family does not give (20).

## Actual axial fast family

On the fixed axial fast cap or full fast space, let \(H_b(B)\) be the axial bosonic oscillator and let \(E_0(B)\) be its full-space zero-point energy. Put \(N_b(B)=H_b(B)-E_0(B)\), using the cap Dirichlet realization when appropriate. It is nonnegative by min–max. Suppose the independent fermionic comparison retains a fixed, residual-invariant balanced excitation number \(N_F^0\). For \(0<\theta<1\), the family proposed in the task is

\[
b_\theta(B)=N_b(B)+\theta rN_F^0\ge0,
\qquad
\operatorname{Tr}_f e^{-\beta b_\theta(B)}
\le
\left(\frac{1+e^{-\beta\theta r}}{1-e^{-\beta r}}\right)^{8d_f}.
\tag{21}
\]

There are \(8d_f\) real bosonic modes and \(8d_f\) complex fermionic modes. The bosonic frequencies are at least \(r\), and cap restriction only increases the shifted oscillator eigenvalues. The bosonic and fermionic terms act on independent factors, proving (21). The fast cap is preserved by \(H\), and the bosonic family is covariant. The fermionic number commutes with the fixed fast residual action. Hence (2)–(4) hold with the explicit constant in (21).

The slow space still contains all block-diagonal colors, including \(k-1\) relative-center colors and their \(2^{8(k-1)}\) fermion multiplicity. This factor must not be inserted again into (21). The slow residual central action is trivial, so only central-neutral slow types occur in (16). The coupled spectral-and-Gram base generally prevents an internal/center product formula at this stage.

For the physical domain, the proof of (11) must use the new all-state fermion occupation estimate, not just its frozen heat trace. Once that form estimate is supplied with allowance \(\mathcal E\), the committed axial closure argument applies to the new nonnegative fast form: \(E_0(B)\) grows at most linearly in \(|B_1|\), the positive regulator controls it, and the additional fixed fermion number is bounded at fixed rank. These facts keep the separate form domains controlled by the physical regulated form norm. Positive mass also gives finite heat trace for the actual slow operator. None of these checks proves (18).

## Positive fermion expansion

Let \(D_f=8d_f\), and let \(\Pi_q\) be the fixed fast-fermion projection onto occupation \(q\), of rank \(\binom{D_f}{q}\). Both \(\Pi_q\) and the globally covariant bosonic semigroup commute with the total residual projector. Define

\[
Q_{\beta,q}
=\operatorname{Tr}_f\!\left[P\left(e^{-\beta N_b(\cdot)}\otimes\Pi_q\right)\right],
\qquad
Q_\beta=\sum_{q=0}^{D_f}e^{-\beta\theta rq}Q_{\beta,q}.
\tag{22}
\]

This is an exact finite positive operator polynomial in \(e^{-\beta\theta r}\). Each product inside the partial trace is positive: the bosonic heat factor and the two commuting projections act as a positive sandwich. Partial-trace monotonicity gives

\[
0\le Q_{\beta,q}
\le\binom{D_f}{q}(1-e^{-\beta r})^{-D_f}I,
\qquad
[Q_{\beta,q},U_s(g)]=0.
\tag{23}
\]

Consequently every isotypic term in (17) itself has this finite positive expansion, with the same representation-dimension normalization. This separates the penalty for fixed fermion occupation without asserting that a charged slow representation requires positive fermion occupation. Even \(q=0\) retains the full bosonic heat operator and can have nontrivial slow isotypic weight.

The relative-center fermion module \(\mathcal F_{\rm rel}\) has dimension \(2^{8(k-1)}\), carries the trivial residual representation, and is untouched by both retained operators. In a fixed factorization \(\mathscr H_s=\widetilde{\mathscr H}_s\otimes\mathcal F_{\rm rel}\),

\[
A=\widetilde A\otimes I_{\rm rel},\qquad
Q_{\beta,q}=\widetilde Q_{\beta,q}\otimes I_{\rm rel},\qquad
\operatorname{Tr}_{\mathscr H_s}
\bigl(e^{-\beta A/2}Q_{\beta,q}e^{-\beta A/2}\bigr)
=2^{8(k-1)}\operatorname{Tr}_{\widetilde{\mathscr H}_s}
\bigl(e^{-\beta\widetilde A/2}\widetilde Q_{\beta,q}e^{-\beta\widetilde A/2}\bigr).
\tag{24}
\]

This extraction is exact even on the coupled slow base. It is the only extra slow fermion factor. The relative-center bosons remain among the base variables of both \(\widetilde A\) and the nonlocal weight; their oscillator factor cannot be extracted here. A uniform weight bound followed by a justified slow-domain enlargement is needed before the familiar center oscillator and child product can be used.

## Covariant-vacuum obstruction

A concrete example shows why covariance and a frozen gap cannot supply the missing charge estimate. Take \(H=U(1)\), the base circle with normalized Lebesgue measure, the slow action \((U_s(\vartheta)u)(x)=u(x-\vartheta)\), and fast space \(\mathbb C^2\). Set

\[
V_f(\vartheta)=\begin{pmatrix}1&0\\0&e^{i\vartheta}\end{pmatrix},
\qquad
v_x=\frac1{\sqrt2}\begin{pmatrix}1\\e^{ix}\end{pmatrix},
\qquad
b_R(x)=R(I-|v_x\rangle\langle v_x|).
\tag{25}
\]

This is covariant, nonnegative, and has frozen spectrum \(\{0,R\}\). Take the heat-finite equivariant slow operator \(A=-\partial_x^2\). Writing \(q=e^{-\beta R}\), direct substitution in (13) gives

\[
\chi_\beta(x,\vartheta)=\frac{1+q}{2}(1+e^{i\vartheta}),
\qquad
Q_\beta=\frac{1+q}{2}(P_0+P_1),
\tag{26}
\]

where \(P_n\) projects onto the Fourier mode \(e^{inx}\). In particular, the nontrivial slow type at mode one has \(Q\)-eigenvalue tending to \(1/2\) as \(R\to\infty\), although the frozen fiber trace tends to one and the frozen excitation gap diverges. Therefore (18) cannot follow from these hypotheses with \(p_1>0\), \(s\to\infty\), and a prefactor subexponential in \(s\).

An infinite-dimensional version appends a trivial fast representation with eigenvalues \(R+j\), \(j\ge1\). It adds \(e^{-\beta R}/(e^\beta-1)\) to the fiber trace and the same multiple of \(P_0\) to \(Q_\beta\), leaving the charged obstruction unchanged. This is an abstract counterexample to an implication from covariance and a gap, not a counterexample to a BFSS charge estimate. It expresses the same obstruction as the anisotropic Gaussian example already recorded in cluster charge control: a moving exact-frequency vacuum can carry nontrivial fast orbital representation content.

## Prior comparison and check

The earlier cluster charge theorem replaces the actual oscillator by an internally independent block-pair reference. Its complete reference occupation commutes with the internal group and controls internal Casimir or highest-weight degree on total singlets. This requires an axial amplitude bound and pays a quadratic amplitude error or uses regulator absorption. The present theorem avoids that replacement at the projected trace stage and keeps the exact slow coefficient, but leaves (18) unproved.

Charge amplitude control is a full-amplitude form estimate for charge-aligned linear multiplication operators obtained from the BFSS supercharges. It does not estimate \(Q_{\beta,\pi}\), provide a positive interacting character, or compare charged heat with singlet heat. Bounded charge-to-singlet comparison does supply a normalized multiplicity envelope on a symmetric bounded internal domain, using scalar reference character positivity and parity; its explicit amplitude cost persists. Neither theorem proves the unbounded-axial criterion here.

The [Gauss heat theorem](../work/two-block-gauss-heat.md), [external-charge theorem](../work/two-block-external-charge-heat.md), and [near-unit theorem](../work/near-unit-two-block-heat.md) already prove projected heat statements. Their internal-independent dressed reference is precisely what permits the exact scalar weights in (20); they pay controlled dressing derivatives and retain their stated amplitude and tube hypotheses. This note is a covariant-family formulation of the projected matrix heat step, not a new Golden–Thompson principle. Its gain is an exact positive slow weight before ordinary-trace relaxation, at coefficient one and without imposing an axial upper bound. Its remaining bottleneck is a quantitative estimate of that nonlocal weight on charged slow sectors, or a weaker bound on its actual slow Gibbs average.

An independent analytical checker read all twenty-six displays and the complete supporting prose. The projected form restriction, positive partial trace on a non-trace-class decomposable operator, group-action orientation, infinite-fiber convergence, isotypic normalization, weighted-criterion scope, finite positive fermion polynomial, exact center-fermion extraction, and explicit covariant-vacuum obstruction all pass without correction. No frozen axial source or older file is changed by this note.
