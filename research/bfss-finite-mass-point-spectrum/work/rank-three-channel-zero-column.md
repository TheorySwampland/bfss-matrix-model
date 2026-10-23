# Proper-child zero channels and the rank-three energy column

**Batch 88 continuation.** The [regularized-column reduction](rank-three-regularized-column-reduction.md) proves an $O(\sqrt e)$ inverse-energy column for the complete rank-three parent remainder after retaining $F^*M_2F$. Its child cutoff has a compatible $2/3<\alpha<1$ diagonal range; the remaining mixed current is an explicit correlated physical observable/connection expression, with complete source terms $O(e^{1/4})$. The full regularized column is still unproved.

## Result and scope

A proper-child zero channel creates an obstruction to a pure rank-three inverse-energy column. The obstruction is conditional on an actual rank-two ground-to-continuum transition below the chosen output energy. It uses physical rank-three spectral packets, not an independently prescribed product Hamiltonian.

Write \(P_I^{(n)}=\mathbf1_I(H_n)\), and retain the entire child zero projection \(P_{0,2}\). If

$$
\mathbf1_{(0,b]}(H_2)M_{2,\alpha}P_{0,2}\ne0
\qquad\text{for some }0<b<e,
\tag{1}
$$

then, for every fixed \(h>0\), the ordered weak-form column

$$
\boxed{
P_{[0,e]}^{(3)}M_{3,\alpha}
P_{(0,h]}^{(3)}H_3^{-1/2}
\quad\text{has no bounded extension}.
}
\tag{2}
$$

The input can occupy arbitrarily smaller positive energies inside \((0,h]\). On suitable annular input intervals of size \(\varepsilon\), its norm is bounded below by \(c_b/\sqrt\varepsilon\).

No nonvanishing assertion in (1) is proved here at arbitrarily small \(b\). Consequently this is neither an unconditional disproof nor a proof of the proposed rank-three threshold column. It identifies an additional actual spectral premise that such a column would force. A bounded correction observing proper-child zero channels is formulated below as an explicitly unproved replacement target.

This is a batch-87 derivation, pending independent review. It uses the [rank-two energy-column theorem](rank-two-curvature-energy-column.md#result), the actual [common fast band](common-fast-band.md), [physical line and row construction](block-line-row.md), the [signed physical charge-graph envelope](physical-charge-form-envelope.md#result), and the [whole-kernel quadratic Ward identity](point-quadratic-ward-resonance.md#ground-to-continuum-compression). The original rank-two theorem excludes zero input when dividing by \(H_2^{1/2}\); its whole-child square bound retains the separate zero-input term. Thus (2) does not contradict that theorem or its dimer-current consequence.

## Actual remote channel

Fix the physical \(2+1\) channel. Its canonical space contains the whole rank-two physical child and the complete nine-dimensional relative center, including its fermions. With the original grading convention,

$$
T_\alpha=Q_{2,\alpha}+\Pi_2D_{c,\alpha},
\qquad
T_\alpha^2=H_0:=H_2+K_c,
\qquad K_c=-\Delta_c/2.
\tag{3}
$$

The child zero state will be used only as a test vector in this full space. The child operator, its core, and its positive continuum are not replaced by a zero-state model.

Let \(J_R\) be the genuine physical channel synthesis with center translated to \(R\widehat c\). Use the original ordered \(2+1\) chart, fast gate, common-band section, slice half-density, fermion gauge action and honest Weyl extension. Slow cutoffs, bounded by one, can be chosen to equal one on every fixed compact child and translated-center set for sufficiently large \(R\), while remaining inside the original separating cone. The physical chart normalization makes these maps uniformly bounded, and their exact Gaussian normalization gives

$$
J_R^*J_R\longrightarrow I\quad\text{strongly},\qquad
(Q_{3,\alpha}J_R-J_RT_\alpha)a\longrightarrow0
\quad\text{for every }a\in\mathcal D_0.
\tag{4}
$$

Here \(\mathcal D_0\) is the smooth compact physical product core of (3), before the center translation. The convergence is in the physical Hilbert norm. On any fixed compact core class, it also bounds the physical charge graph of \(J_Ra\) uniformly.

For clarity, the fast error in (4) is retained. On a fixed compact child set the actual common fast column has residual \(O(\delta_{\rm child}R^{-3/2})\), by the common-band curvature estimate. The section derivative is \(O(R^{-1})\); the remaining physical line/row coefficients tend to zero on that core. The original fast-gate derivative has an exponentially small Gaussian norm. The slow cutoffs are eventually constant on the fixed test support. Thus (4) follows from the actual charge formula and its first-derivative column estimates. No exact common fast kernel on a noncommuting child is asserted.

The same physical chart gives, on this core,

$$
\lim_{R\to\infty}
M_{3,\alpha}[J_Ra,J_Rd]
=M_{2,\alpha}[a,d].
\tag{5}
$$

Indeed its exact multiplier decomposition is the retained child multiplier plus the linear fast term and the quadratic fast remainder. The linear term has zero Gaussian expectation by fast bosonic parity; the quadratic remainder has size \(O(R^{-1})\) on fixed compact slow tests. Keeping the original gate changes these expectations by a Gaussian tail. The density and gauge transformations are those of the exact physical slice unitary. Equation (5) is a convergence of signed forms, not a bound for the strong multiplier norm.

The compact physical root core is absent on these remote test supports. The complete child core remains inside the canonical child. Nothing in (4)–(5) replaces a coherent forest map or deletes a mixed connection from its current: these are tests directly in the physical Hilbert space for the prescribed \(Q_3\) and \(M_3\).

## Physical spectral transfer

The charge-core statement (4) suffices for spectral transfer. For \(\operatorname{Im}z\ne0\), its resolvent identity on \(a=(T_\alpha-z)d\), \(d\in\mathcal D_0\), is

$$
(Q_{3,\alpha}-z)^{-1}J_Ra
-J_R(T_\alpha-z)^{-1}a
=-(Q_{3,\alpha}-z)^{-1}
(Q_{3,\alpha}J_R-J_RT_\alpha)d.
\tag{6}
$$

The resolvent bound and density of \((T_\alpha-z)\mathcal D_0\) extend convergence to every canonical \(a\). Uniform boundedness of \(J_R\) is enough for this extension. Resolvent approximation then gives, for every continuous compactly supported function \(f\),

$$
f(Q_{3,\alpha})J_Ra-J_Rf(T_\alpha)a\longrightarrow0.
\tag{7}
$$

In particular (7) applies to \(f(t)=\phi(t^2)\), with \(\phi\) a smooth compact Hamiltonian-energy cutoff.

The charge-graph control needed for the curvature pairing can be proved without assigning spatial support to a filtered vector. For a compact core vector \(a\), (4), (7), and asymptotic isometry give

$$
\begin{aligned}
\|(\phi(H_3)-I)J_Ra\|^2
&+\|Q_{3,\alpha}(\phi(H_3)-I)J_Ra\|^2\\
&\longrightarrow
\|(\phi(H_0)-I)a\|^2
+\|T_\alpha(\phi(H_0)-I)a\|^2.
\end{aligned}
\tag{8}
$$

For the second term, commute the physical charge with its own filter and use \(Q_{3,\alpha}J_Ra=J_RT_\alpha a+o(1)\). The constant part of \((\phi-1)^2\) uses \(J_R^*J_R\to I\); its remaining part is covered by (7). No differentiated extraction residual or second charge graph is used.

At this fixed rank, the signed envelope supplies a finite constant \(C_3\) such that

$$
|M_{3,\alpha}[u,v]|
\le C_3\|u\|_{\mathcal Q_3}\|v\|_{\mathcal Q_3},
\qquad
\|u\|_{\mathcal Q_3}^2=\|u\|^2+\|H_3^{1/2}u\|^2.
\tag{9}
$$

Thus the filter errors in (8) are small in the actual multiplier pairing. Approximate canonical vectors in the product charge graph by \(\mathcal D_0\), send \(R\to\infty\) for each approximant, and only then remove the approximation. Equations (5), (8), and (9) transfer the filtered physical pairing. This order avoids assuming that a sharp energy projection preserves compact support, a position weight, or an unbounded multiplier domain.

## Positive spectral packet

Assumption (1) permits a unit \(\Omega\in\operatorname{Ran}P_{0,2}\) and a nonnegative \(\chi\in C_c^\infty((0,e))\), supported in some \([a,b']\) with \(0<a<b'<e\), such that

$$
g=\chi(H_2)M_{2,\alpha}\Omega\ne0,\qquad
m:=\langle g,M_{2,\alpha}\Omega\rangle>0.
\tag{10}
$$

The whole-kernel moment and Ward domain make \(M_{2,\alpha}\Omega\) an actual Hilbert vector. Nonnegativity of \(\chi\) makes the last pairing strictly positive. Both \(\Omega\) and \(g\) belong to the child charge domain.

Choose a unit center packet \(f_\varepsilon\) whose Fourier support satisfies \(K_c\in[\varepsilon,3\varepsilon/2]\), with a fixed unit center fermion vector understood. Take \(2\varepsilon<\min(h,e-b')\). The canonical input and output are

$$
a_\varepsilon=\Omega\otimes f_\varepsilon,\qquad
d_\varepsilon=g\otimes f_\varepsilon.
\tag{11}
$$

Their total energies lie respectively in \([\varepsilon,3\varepsilon/2]\) and \([a+\varepsilon,b'+3\varepsilon/2]\). Choose smooth physical energy filters \(\phi_\varepsilon,\psi_e\), supported respectively in \((0,2\varepsilon)\) and \((0,e)\), equal to one on these two canonical supports.

Apply the preceding core approximation and transfer argument. It produces a sequence of genuine physical vectors \(u_{\varepsilon,k},v_{\varepsilon,k}\) such that

$$
\begin{gathered}
u_{\varepsilon,k}\in\operatorname{Ran}P_{(0,2\varepsilon)}^{(3)},
\qquad
v_{\varepsilon,k}\in\operatorname{Ran}P_{(0,e)}^{(3)},\\
\|u_{\varepsilon,k}\|\to1,\qquad
\|v_{\varepsilon,k}\|\to\|g\|,\qquad
M_{3,\alpha}[v_{\varepsilon,k},u_{\varepsilon,k}]\to m.
\end{gathered}
\tag{12}
$$

The index \(k\) includes the compact approximation followed by a sufficiently large center translation. The filters remove the entire physical \(P_{0,3}\) exactly because they vanish at zero. No inference from remote support to orthogonality is needed, and no claim about absence of positive point spectrum is required.

Suppose the column in (2) had a bounded extension of norm \(L_{e,h}\). Its pairing with (12), using \(H_3^{1/2}u_{\varepsilon,k}\) as the input to that extension, would give

$$
m\le L_{e,h}\|g\|\sqrt{2\varepsilon}.
\tag{13}
$$

The positive number \(m\) is independent of \(\varepsilon\). Letting \(\varepsilon\downarrow0\) proves (2). If the physical input filter is kept inside a positive annulus comparable to \(\varepsilon\), the same calculation instead gives the stated annular lower growth \(c_b/\sqrt\varepsilon\).

## What a pure rank-three column would force

The exact child Ward formula gives, for every whole-kernel vector \(\Omega\),

$$
\|P_{(0,e)}^{(2)}M_{2,\alpha}\Omega\|^2
=\frac19\int_{(0,e)}\lambda^3\,d\mu_{f_2\Omega}(\lambda),
\qquad f_2=|x|^2/2.
\tag{14}
$$

Hence nonvanishing of the low child transition is equivalent to nonvanishing of the positive low spectral part of \(f_2P_{0,2}\). This equivalence is independent of the chosen physical charge direction.

In particular, a bounded pure rank-three inverse column at a fixed output \(e\), for an input interval \((0,h]\) touching zero, would require

$$
\boxed{
P_{(0,e)}^{(2)}M_{2,\alpha}P_{0,2}=0,
\qquad\text{equivalently}\qquad
P_{(0,e)}^{(2)}f_2P_{0,2}=0.
}
\tag{15}
$$

The accepted estimate \(\|P_{[0,e]}^{(2)}M_{2,\alpha}P_{0,2}\|\le C_0e^{3/2}\) is an upper bound and does not imply (15). Conversely it supplies no nonvanishing needed in (1). The visible rank-two asymptotic amplitude and its injectivity remain unresolved in the own-unit binary route; no implication from a presumed visible amplitude to low spectral support is inserted here.

Thus the next rank does not follow merely by repeating the rank-two proof or the earlier fixed-rank norm induction. A proof of the pure column would also need the special spectral vanishing (15), or would have to confront the actual channel packets above.

## A channel-zero correction target

A correction that is bounded and nonzero on the proper-child zero channel can avoid this obstruction. For specificity, let \(F_{3,\mathrm{ext}}\) be the actual complete grouped first-cut exterior map, with its original gates, scalar factors, density, Weyl action and mixed labels. Define the bounded observation row

$$
\mathsf Z_3u
=\bigl(P_{0,3}u,\,
P_{0,2,\oplus}F_{3,\mathrm{ext}}u\bigr),
\qquad \|\mathsf Z_3\|\le\sqrt2.
\tag{16}
$$

The second component observes every proper rank-two zero eigenspace after the genuine extraction. It is not a spatial cutoff or a replacement of the complete child module. No commutation of \(\mathsf Z_3^*\mathsf Z_3\) with \(H_3\) is asserted.

With \(B_3(e)=P_{[0,e]}^{(3)}M_{3,\alpha}P_{[0,e]}^{(3)}\), a useful replacement would be

$$
\boxed{
B_3(e)^2
\le \epsilon_3(e)^2H_3
+\delta_3(e)^2\mathsf Z_3^*\mathsf Z_3
\quad\text{on }\operatorname{Ran}P_{[0,e]}^{(3)},
\qquad
\epsilon_3(e)\to0,\quad \delta_3(e)=o(e).
}
\tag{17}
$$

Equation (17) is an unproved target, not a consequence of this note. The channel test explains why a term that survives on proper-child zero channels may be necessary even after the parent zero eigenspace is removed. Its natural available child debit is \(O(e^{3/2})\), which is compatible with \(\delta_3=o(e)\).

For example, the stronger regularized-column target

$$
\|B_3(e)(H_3+e^2)^{-1/2}\|\le C\sqrt e
\quad\Longrightarrow\quad
B_3(e)^2\le C^2eH_3+C^2e^3I
\tag{18}
$$

would also suffice. It is likewise unproved. The added \(e^2\) energy floor explicitly permits the proper-child zero transition; it does not assert a gap in the parent spectrum.

To see the mass-current relevance, suppose an estimate of type (17) were established uniformly over a fixed finite set of child ranks. For \(p\) such children, graded anticommutation before total-energy compression gives

$$
\|P_{\rm total}(e)M_{\rm sum}P_{\rm total}(e)\|
\le \epsilon(e)\sqrt e+C\sqrt p\,\delta(e).
\tag{19}
$$

The observations need only have uniformly bounded norms; they need not commute with their child Hamiltonians. For \(p=O(N)\) and \(e\asymp N^{-1}\), both terms in (19) are \(o(N^{-1/2})\) under the conditions in (17). The known rank-two square estimate already has \(\epsilon(e)=O(\sqrt e)\) and \(\delta(e)=O(e^{3/2})\). Thus an energy column with a bounded channel-zero debit can remain useful even when the pure rank-three inverse column fails.

Applying such a future estimate to physical terminal coefficients would still require the complete source insertion and actual signed-current capture. Neither those higher-rank estimates nor (17)–(18) are proved here. The surviving concrete issues are the actual low spectral support of \(f_2P_{0,2}\), and a corrected rank-three square estimate that retains its proper-child zero observation.

## Provenance

The unit entry was reread in full. One focused helper checked the physical remote-channel lift, charge-core spectral transfer and signed-form passage; no other exploration branch was opened. All zero kernels, physical spectral filters, child cores and original channel geometry remain explicit. Only this new own-unit note was written; no older proof, shared metadata or commit was changed. The Markdown style skill is applied. The original increasing-rank finite-mass question remains open.
