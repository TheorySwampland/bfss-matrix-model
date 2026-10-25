# Bounded-child curvature in the massive window

**Batch 90 continuation.** The [fixed-rank regularized square](rank-four-regularized-square.md#actual-terminal-insertion-at-fixed-child-rank) now supplies the vanishing corrected-square prefactor needed to observe every leaf below any fixed rank cutoff, with arbitrary larger spectators. The complete actual source preserves the conclusion, and a slow cutoff may tend to infinity. No bound on the surviving signed large-rank current follows.

**Batch 86 update.** The [actual rank-two energy column](rank-two-curvature-energy-column.md#result) proves the missing positive-input estimate for $n=2$ and improves full compression to $O(e)$. The [all-dimer current theorem](dimer-mass-current-column.md#necessary-high-rank-current) makes every dimer-leaf contribution $O(N^{-1})$ at the original sufficient floor, so leaves of rank at least three must carry any leading massive point-state current. Columns for larger children and signed high-rank current capture remain unresolved.

## Result and scope

Graded anticommutation improves the curvature bound for $p$ retained interacting children from a sum of child norms to their Euclidean sum. From the available child spectral compression alone, the resulting factor $\sqrt p$ is optimal, even with a total-energy cutoff and purely continuous child spectra. The full BFSS zero-mode couplings are better: their aggregate contribution is $O_m(\sqrt p\,E^{3/2})$ when all child ranks are at most a fixed $m$.

There is a concrete conditional consequence for an actual massive positive point state. Suppose its complete physical current has remainder $o(\sqrt E)$ and its terminal reference source has norm $o(N^{-1})$ at $E\asymp N^{-1}$. If all interacting terminal children have rank two, the expected number of terminal dimers must be at least $cE^{-1/2}\asymp c\sqrt N$. Thus a captured row with expected dimer count $o(\sqrt N)$ would exclude such a state under those source/current hypotheses. For a selected bounded-rank row, the omitted terminal current must additionally be $o(\sqrt E)$; small omitted label norm alone is insufficient. No capture is proved here. The already available large-floor source estimate is recorded below.

A stronger child column estimate is identified below. If proved for every child rank at most $m$, it would give a strict charge-scale cluster bound uniformly for $p=O(N)$ and $E\asymp N^{-1}$. That column estimate is a genuine missing BFSS input, not a consequence of the known low-window norm theorem.

This is a batch-85 derivation, pending independent review. It uses the [signed physical envelope](physical-charge-form-envelope.md), the [whole-child spectral compression](fixed-rank-curvature-induction.md), the rank-two $E^{3/4}$ rate, the [ground-column Ward identity](point-quadratic-ward-resonance.md#ground-to-continuum-compression), and the [dominating-charge spectral insertion](deep-cluster-curvature-transfer.md#spectral-insertion-with-a-dominating-charge). The abstract example below limits deductions from these inputs; it is not a counterexample for BFSS.

## Exact graded product bound

For a terminal pattern $\sigma$, let its interacting children have ranks $2\le n_a\le m$, $1\le a\le p_\sigma$. Singleton blocks contribute no curvature. On the full graded child product put

$$
H_\sigma=\sum_{a=1}^{p_\sigma}H_{n_a},\qquad
M_{\sigma,\alpha}
=\sum_{a=1}^{p_\sigma}
\left(\prod_{b<a}\Pi_b\right)M_{n_a,\alpha}.
\tag{1}
$$

All free center, label and other spectator factors remain. The child Hamiltonians and their spectral projections are even; each $M_{n_a,\alpha}$ is odd.

Define the full child low-window norm, including its entire zero eigenspace,

$$
\omega_n(e)=\max_\alpha
\|\mathbf1_{[0,e]}(H_n)M_{n,\alpha}\mathbf1_{[0,e]}(H_n)\|,
\qquad
\omega_{\le m}(e)=\max_{2\le n\le m}\omega_n(e).
\tag{2}
$$

For fixed $e$, first insert the product cutoff $\mathcal P_\sigma(e)=\bigotimes_a\mathbf1_{[0,e]}(H_{n_a})$. On its range the individual compressed child operators $B_a(e)$ are bounded, self-adjoint and odd. Their graded lifts $\widetilde B_a(e)$ therefore satisfy the exact relations

$$
\{\widetilde B_a(e),\widetilde B_b(e)\}=0\quad(a\ne b),
\qquad
S_\sigma(e)^2=\sum_a B_a(e)^2,
\qquad
S_\sigma(e)=\sum_a\widetilde B_a(e).
\tag{3}
$$

The total-energy projection $P_\sigma(e)=\mathbf1_{[0,e]}(H_\sigma)$ need not preserve those anticommutators. It is, however, a subprojection of $\mathcal P_\sigma(e)$, so compression of (3) yields

$$
\boxed{
\|P_\sigma(e)M_{\sigma,\alpha}P_\sigma(e)\|
\le\left(\sum_a\omega_{n_a}(e)^2\right)^{1/2}
\le\sqrt{p_\sigma}\,\omega_{\le m}(e).
}
\tag{4}
$$

No commutation of $M_a$ with its child energy is asserted.

On the direct sum of actual terminal patterns, write $H_{\rm cl}=\bigoplus_\sigma H_\sigma$ and let $\mathsf p$ be multiplication by $p_\sigma$. For any vector $U$ in the total low-energy space, including a finite matrix-valued charge multiplet,

$$
\boxed{
|\langle U\Gamma_\alpha,M_{{\rm cl},\alpha}U\rangle|
\le\omega_{\le m}(e)\,\|U\|\,
\|\mathsf p^{1/2}U\|.
}
\tag{5}
$$

Here $\Gamma_\alpha$ is any self-adjoint unitary on a right multiplet factor; it commutes with every left pattern and energy operator. Indeed (3) gives $\|S(e)U\|^2\le\omega_{\le m}(e)^2\langle U,\mathsf pU\rangle$, and Cauchy–Schwarz proves (5). Inner products of multiplets mean the Hilbert–Schmidt pairing. This retains an expected count rather than replacing it by the largest allowed pattern count.

## Source insertion and its count dependence

The child signed envelope, tensoring with arbitrary spectators and summing the graded terms, gives

$$
|M_{{\rm cl},\alpha}[z,z]|
\le C_m\left(
\|H_{\rm cl}^{1/2}z\|^2
+\sqrt{p_*}\,\|H_{\rm cl}^{1/2}z\|\,\|z\|
\right),
\qquad p_*=\sup_\sigma p_\sigma.
\tag{6}
$$

One first applies the envelope to each child and then uses Cauchy–Schwarz in the at most $p_*$ child energies. Grading factors are commuting spectator unitaries for the relevant child estimate. No absolute-value multiplication estimate is used.

Let $Q^2=H$ be the physical parent charge. Let $F$ be the actual terminal contraction, and let $A_\alpha$ be its self-adjoint reference charge, with $A_\alpha^2\ge H_{\rm cl}$ and strong commutation with $H_{\rm cl}$. On the original parent interval $P_E=\mathbf1_{(0,E]}(H)$, put $q=\sqrt E$ and assume the strong source bound

$$
r_E=\|(A_\alpha F-FQ_\alpha)P_E\|.
\tag{7}
$$

Fix $c>1$ independently of $N$. With $U=\mathbf1_{[0,c^2E]}(H_{\rm cl})FP_E$ and $V=\mathbf1_{(c^2E,\infty)}(H_{\rm cl})FP_E$, the exact Neumann insertion gives

$$
\|V\|\le\frac{r_E}{(c-1)q},
\qquad
\|H_{\rm cl}^{1/2}V\|\le\frac c{c-1}r_E.
\tag{8}
$$

The center kinetic energy and center scalar connection are kept in $A_\alpha$; only its domination and strong commutation are used. A separate common square for the sixteen reference charges is unnecessary.

For $0<q\le1$, the positive form sandwich following from (6) is

$$
-\mathcal F_{q,p_*}\le M_{{\rm cl},\alpha}\le\mathcal F_{q,p_*},
\qquad
\mathcal F_{q,p_*}
=C_m\left[
(1+\sqrt{p_*}/q)H_{\rm cl}
+\frac{\sqrt{p_*}\,q}{4}I
\right].
\tag{9}
$$

For $p_*=0$ the curvature is zero and no sandwich is needed. Equations (8)–(9) give $\mathcal F[Uu]\le C_{m,c}\sqrt{p_*}\,q$ and $\mathcal F[Vu]\le C_{m,c}\sqrt{p_*}\,r_E^2/q$ for unit $u$. Thus the high diagonal and both mixed terms satisfy

$$
\boxed{
\left|
M_{\rm cl}[FP_Eu,FP_Eu]-M_{\rm cl}[Uu,Uu]
\right|
\le C_{m,c}\sqrt{p_*}
\left(r_E+\frac{r_E^2}{q}\right).
}
\tag{10}
$$

The identical estimate holds with a right $\Gamma_\alpha$ insertion by polarization of the positive sandwich. Combining (4) and (10) gives the uniform operator bound

$$
\boxed{
\|P_EF^*M_{{\rm cl},\alpha}FP_E\|
\le\sqrt{p_*}\,\omega_{\le m}(c^2E)
+C_{m,c}\sqrt{p_*}
\left(r_E+\frac{r_E^2}{\sqrt E}\right).
}
\tag{11}
$$

The error factor is explicit. At $E_N\asymp N^{-1}$ and $p_*\le N/2$, the sufficient condition $r_{E_N}=o(N^{-1})$ makes (10) $o(N^{-1/2})$. A merely fixed-rank source statement $r_E=o(\sqrt E)$ does not provide that uniform conclusion.

## Actual terminal-count consequence

Consider a normalized actual positive parent eigenmultiplet $\Psi_N$ at energy $E_N>0$, with $Q_{N,\alpha}\Psi_N=q_N\Psi_N\Gamma_\alpha$ and $q_N=\sqrt{E_N}$. Let $\eta=F\Psi_N$ be its actual terminal coefficient. Define its expected number of interacting children by

$$
\overline p_N
=\langle\eta,\mathsf p\eta\rangle
=\sum_\sigma p_\sigma\|\eta_\sigma\|^2,
\qquad \|\eta\|\le1.
\tag{12}
$$

This quantity includes the actual extraction norm loss. It is not a count attached to an ideal Gaussian reconstruction.

Assume the complete physical current has been justified on this multiplet, with every original source, connection, core, gate, normal and scalar term included, and gives

$$
\frac{q_N}{3}
=\operatorname{Re}\langle\eta\Gamma_\alpha,
M_{{\rm cl},\alpha}\eta\rangle+o(q_N).
\tag{13}
$$

This is a hypothesis about the complete physical remainder, using the exact point-state Ward value. Also assume $E_N\asymp N^{-1}$, all interacting terminal ranks are at most fixed $m$, and the reference source in (7), or its corresponding strong multiplet norm, is $o(N^{-1})$. If $F$ selects only good bounded-rank labels from a larger forest, (13) additionally requires the actual signed omitted bad-label current to be $o(q_N)$. It does not follow from $\|\eta_{\rm bad}\|\to0$, because the omitted curvature is unbounded and its high-rank envelope constant can grow.

The internal-energy projection commutes with $\mathsf p$ and with the right multiplet. Its low part therefore has expected count at most $\overline p_N$. Equations (5), (10) and (13) imply, for all sufficiently large $N$,

$$
\boxed{
\overline p_N\ge
\frac{E_N}{36\,\omega_{\le m}(c^2E_N)^2}.
}
\tag{14}
$$

The fixed numerical constant is inessential: the two strict errors can each be bounded by $q_N/12$, leaving a low-current magnitude at least $q_N/6$. If the denominator vanishes, the hypotheses already contradict (13).

For actual rank-two terminal children, the proved estimate $\omega_2(e)\le C_2e^{3/4}$ gives the concrete dimer requirement

$$
\boxed{
\overline p_N\ge
\frac1{36C_2^2c^3}\,E_N^{-1/2}
\asymp c_2\sqrt N.
}
\tag{15}
$$

Thus an actual captured terminal row consisting of dimers and singletons, with $\overline p_N=o(\sqrt N)$, would exclude a massive positive point state if the complete-current and strong-source hypotheses above hold. Neither capture nor those increasing-rank hypotheses are asserted here.

For a fixed $m$ with only $\omega_{\le m}(e)=o(\sqrt e)$ known, (14) forces $\overline p_N\to\infty$, but supplies no universal power of $N$. A proved bound $\omega_{\le m}(e)\le C_me^\gamma$ would instead require $\overline p_N\ge c_m E_N^{1-2\gamma}$.

## Relation to the original stopping forest

The [complete original massive-band source estimate](forest-suffix-source-current.md#original-massive-band), equation (24a), already gives a stronger source at the sufficient floor $R=C_0N^{227/14}$: $\sup_j\|\mathcal S_{j,\alpha}P_N\|_{\rm rms}\le C(C_0^{-7/4}N^{-3/2}+C_0^{-1}N^{-32/7})$. Taking $C_0\to\infty$ gives $o(N^{-3/2})$, while the complete fast-and-source current error is $o(N^{-1/2})$. Every original fixed and mixed connection is retained in that canonical source. These statements concern the original forest, including its stopped high-rank cores.

Projection onto the discrete set of terminal labels with all ranks at most $m$ commutes with the canonical product charges. Thus the good row has canonical source no larger than this full source, with no additional derivative or label-feedback term. Its reference can be the canonical product charge itself, whose square dominates the internal child Hamiltonian. If a different corrected reference is used, its actual connection feedback must instead be included in (7).

The large-floor source bound therefore already exceeds the sufficient source accuracy required in (10). It does not show that the good row captures the state, nor that the signed current of omitted high-rank cores is small. Norm capture and signed-current capture are distinct hypotheses. Bounded-rank capture, the omitted bad current and the positive-input column target below remain the relevant unresolved steps; the good-label projection alone does not remove them.

## Full ground-column debit

Keep every child's whole zero eigenspace $P_{0,n}=\mathbf1_{\{0\}}(H_n)$. The actual BFSS Ward identity is

$$
M_{n,\alpha}P_{0,n}
=\frac13Q_{n,\alpha}H_nf_nP_{0,n},
\qquad f_n=|x|^2/2,\qquad
P_{0,n}M_{n,\alpha}P_{0,n}=0.
\tag{16}
$$

The whole-kernel moment theorem makes $\|f_nP_{0,n}\|$ finite. Since the left low-energy projection commutes with $Q_n$ and $H_n$,

$$
\|\mathbf1_{[0,e]}(H_n)M_{n,\alpha}P_{0,n}\|
\le\rho_m(e),\qquad
\rho_m(e)=\frac{e^{3/2}}3
\max_{2\le n\le m}\|f_nP_{0,n}\|.
\tag{17}
$$

No uniqueness or parity restriction on the zero kernel is used.

Inside the product low-energy space, split each $B_a(e)$ into its positive-to-positive block and its two adjoint zero-to-positive blocks. The latter sum is odd and has norm at most $\rho_m(e)$. Across different children these odd ground-coupling operators still anticommute. Their full aggregate therefore has norm at most

$$
\boxed{
\sqrt{p_*}\,\rho_m(e)=O_m(\sqrt{p_*}\,e^{3/2}).
}
\tag{18}
$$

At $e\asymp N^{-1}$ and $p_*=O(N)$ this is $O_m(N^{-1})$, strictly below the charge scale. Thus the full-kernel terms can be paid quantitatively. The remaining obstruction to improving (4) concerns the positive-to-positive child spectral block, including the continuous spectrum.

## A sufficient missing BFSS column estimate

A stronger local statement would address that obstruction. For each fixed $n\le m$ let $B_n(e)=\mathbf1_{[0,e]}(H_n)M_{n,\alpha}\mathbf1_{[0,e]}(H_n)$. The proposed additional input is

$$
\boxed{
\|B_n(e)P_{+,n}z\|
\le\varepsilon_m(e)\|H_n^{1/2}z\|,
\qquad
z\in\operatorname{Ran}\mathbf1_{[0,e]}(H_n),
\qquad \varepsilon_m(e)\longrightarrow0.
}
\tag{19}
$$

Equivalently the positive-input column $B_n(e)P_{+,n}H_n^{-1/2}$ would have a bounded extension whose norm tends to zero, uniformly over the finitely many ranks and charges. Equation (19) is not proved here. It is substantially stronger than $\|B_n(e)\|=o(\sqrt e)$: it suppresses a transition from an arbitrarily smaller positive input energy to an output near $e$.

Its zero-output part is already controlled by the same Ward primitive:

$$
\|P_{0,n}B_n(e)P_{+,n}H_n^{-1/2}\|
\le\frac e3\|f_nP_{0,n}\|.
\tag{19a}
$$

Take the adjoint, use (16), and cancel $H_n^{-1/2}Q_n$ on the positive spectral subspace; the remaining left energy factor is at most $e$. Thus the genuinely missing part of (19) is the positive-to-positive energy column, not a finite-kernel repair.

Together with (17), it implies the positive operator inequality on the child low-energy space

$$
B_n(e)^2
\le2\varepsilon_m(e)^2H_n
+2\rho_m(e)^2P_{0,n}.
\tag{20}
$$

Sum (20) after the exact graded identity (3), then compress to the total-energy space. The resulting genuine sufficient bound is

$$
\boxed{
\|P_\sigma(e)M_{\sigma,\alpha}P_\sigma(e)\|
\le\sqrt2\,\varepsilon_m(e)\sqrt e
+\sqrt{2p_\sigma}\,\rho_m(e).
}
\tag{21}
$$

This is $o(N^{-1/2})$ uniformly for $p_\sigma=O(N)$ and $e\asymp N^{-1}$. Thus (19), together with the stated source/current hypotheses, would remove the count obstruction even for order-$N$ many bounded-rank children. The known zero-mode Ward identity already supplies the second term. The unproved positive-input column is the concrete missing target.

## Sharpness of the available spectral input

The factor $\sqrt p$ in (4) cannot be improved from the child compression, signed envelope and absence of child point spectrum alone. A fixed abstract child illustrates this. On $L^2((0,\infty);\mathbb C^2_{\rm level}\otimes\mathbb C^2_{\rm grade})$, let

$$
H(t)=\begin{pmatrix}t^2/4&0\\0&t/2\end{pmatrix}\otimes I,\quad
\Pi=I\otimes\sigma_z,\quad
Q(t)=\begin{pmatrix}t/2&0\\0&\sqrt{t/2}\end{pmatrix}\otimes\sigma_x,\quad
M(t)=f(t)t^\gamma\tau_x\otimes\sigma_x,
\tag{22}
$$

where $\gamma\ge1/2$ and $f$ is smooth, one below $1/2$ and zero above one. Then $Q^2=H$, $Q$ and $M$ are odd, and $H$ has purely continuous spectrum with no zero vector. For small $e$,

$$
\omega(e)=(2e)^\gamma,\qquad
|M[v,v]|\le2\sqrt2\,\|H^{1/2}v\|\,\|v\|.
\tag{23}
$$

In $p$ factors, take every $t_a$ in $[1/(4p),1/(3p)]$, initially in its low-level even state. The initial total energy is at most $1/(36p)$; every single-child $M_a$ output has energy less than $1/p$. All those outputs are mutually orthogonal, so the actual total-energy compression satisfies

$$
\boxed{
\|P_{\sum H_a\le1/p}M_{\rm sum}P_{\sum H_a\le1/p}\|
\ge4^{-\gamma}p^{1/2-\gamma}.
}
\tag{24}
$$

Thus neither redistribution of per-child spectral thresholds nor the total-energy simplex can justify a better universal bound. Tensoring a sufficiently low-energy free-center state leaves the example unchanged up to fixed margins.

The example can even satisfy an abstract charge-current identity $i[Q,A]=Q-3M$. Take the diagonal dilation generators $i(t\partial_t+1/2)$ and $i(2t\partial_t+1)$ and add the bounded multiplier $-3f(t)t^\gamma(t/2-\sqrt{t/2})^{-1}\tau_y\otimes I$. This does not model BFSS geometry; it shows why the abstract current identity alone supplies no missing positive-input estimate.

For $\gamma=3/4$, (24) is of order $p^{-1/4}$ at $E=1/p$, whereas the charge scale is $p^{-1/2}$. A generic power-rate argument based only on (4) would need $\omega_{\le m}(E)=o(E)$ to be strict at $p\asymp E^{-1}$. The column target (19) provides a different route by using the total child energy inside the square.

The $\sqrt p$ loss in the general source term (10) also cannot be deleted on the basis of its abstract hypotheses. For example, replace the child energies in (22) by $\operatorname{diag}(t^2,1+t)$ on $0<t<1$ and take $M=\tau_x\otimes\sigma_x$. Then $\omega(e)=0$ for $e<1$, the signed envelope holds, and $M_{\rm sum}^2=pI$. Let $J_0$ insert the all-low-level product, let $Q_0=J_0^*Q_{\rm cl}J_0$, set $S=M_{\rm sum}/\sqrt p$ and $R=\operatorname{sgn}Q_0$, and use the even isometry $F_\theta=\cos\theta J_0+\sin\theta S J_0R$. On a low parent window, its reference source is $O(\sin\theta)$, while

$$
F_\theta^*M_{\rm sum}F_\theta
=\sqrt p\,\sin(2\theta)R.
\tag{25}
$$

Indeed $J_0^*SJ_0=0$, $S^2=I$, and the second column has exactly one high level of energy between one and a fixed constant. This example also has no child point spectrum. It confirms the need to state the stronger source hypothesis explicitly when using (10); it is not a physical counterexample.

The completed conclusions are the exact graded product bound, its source insertion, the conditional expected-dimer criterion, and the quantitative debit for all child zero kernels. The positive-input column (19), actual bounded-rank terminal capture and control of any omitted high-rank current remain unproved requirements for using this mechanism to exclude a massive positive point state. The available large-floor source/current estimates do not supply those missing capture statements.
