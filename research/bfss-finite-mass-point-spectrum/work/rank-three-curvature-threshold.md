# Rank-three curvature compression and a rank-four point gap

The full physical rank-three curvature compression is smaller than the charge scale at zero energy, including its continuous spectrum and entire zero eigenspace. This closes the fixed-rank continuous-child step left open by the rank-three point-gap theorem. Applying the original actual source transfer then excludes positive point accumulation at zero at rank four.

These are batch-80 results, pending independent review. The constants and the compression modulus are not controlled uniformly in rank. Neither result decides whether exact positive eigenvalues at increasing rank can have $2N E$ converge to a positive finite limit.

The batch-83 [rank-four curvature theorem](rank-four-curvature-threshold.md) advances the next continuous step to $\omega_4(E)=o(\sqrt E)$ on the whole physical interval and gives the corresponding rank-five positive point gap. Its [coherent cluster cover](rank-four-coherent-cover.md), [logarithmic source partition](logarithmic-child-source-partition.md), and [deep-cluster transfer](deep-cluster-curvature-transfer.md) retain the full child modules and actual current feedback. These later fixed-rank conclusions remain pending independent review and have no rank-uniform implication.

## Result

Let $H_n=h_n$ be the prescribed physical relative operator, and let $M_{n,\alpha}$ be the signed weak quadratic part of its physical charge. With the entire zero eigenspace included, define

$$
P_n(E)=\mathbf1_{[0,E]}(H_n),\qquad
\omega_n(E)=\max_{1\le\alpha\le16}
\|P_n(E)M_{n,\alpha}P_n(E)\|.
\tag{1}
$$

Then

$$
\boxed{\omega_3(E)=o(\sqrt E),\qquad E\downarrow0.}
\tag{2}
$$

No particular power beyond one-half is claimed. The new commutator estimate has the explicit two-limit modulus stated below. In addition,

$$
\boxed{
\exists\,e_4^*>0:\qquad
\sigma_{\rm p}(H_4)\cap(0,e_4^*)=\varnothing.
}
\tag{3}
$$

This is a gap in the positive point spectrum near zero, not a gap in the continuous spectrum and not exclusion of all positive rank-four eigenvalues. All physical rotation types and both fermion parities remain in scope.

## Complete rank-three current

Fix an admissible original root floor. Write $P_3^+(E)=\mathbf1_{(0,E]}(H_3)$ and keep the complete physical one-refinement current. The [normal threshold theorem](normal-curvature-threshold-error.md), the [parent squeeze compression](low-energy-squeeze-compression.md) and [paired first-cut contraction](paired-first-cut-curvature.md) give

$$
\left\|P_3^+(E)
\left(M_{3,\alpha}-F^*M_{s,\alpha}F\right)
P_3^+(E)\right\|
\le C E^{3/4}.
\tag{4}
$$

Here $F=N_0^*F_{\rm dec}$ is the original polar-contracted exterior map. Every actual first cut remains, with its complete rank-two child and free center. The compact core is $O(E)$, the parent bounded-correction current is $O(E^{5/6})$, the complete normal/current error is $O(E^{3/4})$, and redundant decoration costs $O(E)$. These are separate actual terms in (4), not an assertion that the extraction is unitary.

The [ground-current theorem](first-cut-ground-current.md) removes the entire child ground cross block at $O(E^{3/4})$. The [positive-child squeeze reduction](positive-child-squeeze-current.md) treats the remaining positive-to-positive block as a bounded current plus a strict all-form remainder. After transferring that current through the actual complete equation, it yields

$$
P_3^+(E)F^*M_{s,\alpha}FP_3^+(E)
=\frac13P_3^+(E)F^*i[K_\alpha^r,C_{2,\oplus}]FP_3^+(E)
+O_{\mathcal B}(E^{3/4}).
\tag{5}
$$

The actual first-cut connection $K_\alpha^r$ remains in (5). The physical pullback of the child squeeze has compression $O(E^{1/3})$ and therefore physical current $O(E^{5/6})$. The complete corrected first-cut source is $O(E^{3/4})$. The finite child-ground repair has an energy-order connection commutator. These are precisely the terms retained by that reduction.

The [actual paired squeeze theorem](first-cut-child-squeeze-commutator.md) supplies the remaining estimate. For sufficiently small fixed $\delta>0$ and every sufficiently large fixed $S$,

$$
\begin{aligned}
\limsup_{E\downarrow0} E^{-1/2}
\left\|P_3^+(E)F^*i[K_\alpha^r,C_{2,\oplus}]FP_3^+(E)\right\|
\le C\delta+C_\delta(S^{-3/2}+S^{-2}).
\end{aligned}
\tag{6}
$$

That proof partitions a bounded paired form, retaining its partition commutators. It compares the deep two-block kernel with the exact free-center reference and compares the complementary fully broken kernel with the full three-pair vacuum at its actual pair separations. The latter has zero frozen overlap with every child degree-two squeeze, including the full Clifford coefficient. Its normal reconstruction defect, original fast tail, root/child core, density, spin and Weyl changes remain in the displayed error budget. It differentiates no new cutoff in the canonical source equation.

Take $S\to\infty$ at fixed $\delta$ in (6), and then $\delta\downarrow0$. Combining (4)--(6) proves

$$
\|P_3^+(E)M_{3,\alpha}P_3^+(E)\|=o(\sqrt E).
\tag{7}
$$

Uniformity over the sixteen charges follows by their finite number and the common map. Polarization is legitimate throughout because these are uniformly bounded compressions of Hermitian weak forms.

## Inclusion of the whole zero eigenspace

Let $P_{0,3}=\mathbf1_{\{0\}}(H_3)$ and $f=r^2/2$. The accepted whole-kernel quadratic Ward identity gives

$$
P_{0,3}M_{3,\alpha}P_{0,3}=0,
\qquad
M_{3,\alpha}P_{0,3}=\frac13Q_{3,\alpha}H_3fP_{0,3}.
\tag{8}
$$

Its actual domain and finite whole-kernel norm are supplied by [the quadratic primitive](binary-quadratic-threshold-primitive.md) and [the full-kernel observation theorem](binary-full-kernel-observation.md). Spectral calculus therefore gives

$$
\|P_3^+(E)M_{3,\alpha}P_{0,3}\|
\le\frac13E^{3/2}\|fP_{0,3}\|.
\tag{9}
$$

The opposite cross block is its adjoint. Thus adding the entire zero eigenspace changes (7) only by $O(E^{3/2})$, proving (2). No ground-state uniqueness or selected rotation sector was used.

## Actual rank-four point argument

Suppose, for contradiction, that there are actual positive rank-four eigenvalues $q_j^2\downarrow0$. Choose normalized finite charge multiplets $\Psi_j$ with

$$
Q_{4,\alpha}\Psi_j=q_j\Psi_j\Gamma_\alpha,
\qquad \|\Psi_j\|_{\rm HS}=1.
\tag{10}
$$

The established rank-two and rank-three point gaps also make these states primitive for large $j$, if the primitive source description is used. The following proof only needs the weighted all-form allocation and actual point wavelength escape, so no upper position-moment bound is necessary.

Fix one original rank-four root floor $R$. Denote its actual exterior coefficient by $\eta_{j,R}$ and retain its complete canonical residual, including every mixed connection and the original core on the source side. [Weighted actual allocation](physical-charge-form-envelope.md#weighted-actual-allocation), together with the actual fixed-rank estimate $\|\rho^{-1}\Psi_j\|=o(q_j)$ from [wavelength escape](stopped-wavelength-escape.md), gives

$$
\begin{aligned}
r_{j,R}
&:=\|(T_{\rm ext}-q_j\mathsf R)\eta_{j,R}\|_{\rm rms}
\le\kappa_Rq_j+o_R(q_j),\\
\kappa_R&=C\,4^{77/4}R^{-3/2}\longrightarrow0.
\end{aligned}
\tag{11}
$$

The bound is for the entire original residual. Exterior selection is made after that source is formed. Proper children have ranks at most three, and nonnegativity of every factor Hamiltonian permits the exact source-controlled canonical spectral insertion from [source-compatible curvature transfer](source-compatible-curvature-transfer.md).

Fix its spectral ratio $c>1$ and put $\omega_{<4}(E)=\max\{\omega_2(E),\omega_3(E)\}$. Its quantitative conclusion is

$$
\begin{aligned}
|M_{s,\alpha}[\eta_{j,R}\Gamma_\alpha,\eta_{j,R}]|
\le C\omega_{<4}(c^2q_j^2)
+C_\star\left(r_{j,R}+r_{j,R}^2/q_j\right).
\end{aligned}
\tag{12}
$$

Both children in a $2+2$ cut and the complete $3+1$ child are retained. The signed form envelope controls every high-energy and mixed spectral term; no forced coefficient is assumed to be a child eigenvector. The constants $C,C_\star$ depend on the fixed canonical child products and $c$, and are independent of the parent root floor $R$. This independence follows from contraction of the original analysis map and the fact that spectral insertion takes place on those ordinary products.

Rank two has $\omega_2(E)=O(E^{3/4})$, and (2) supplies $\omega_3(E)=o(\sqrt E)$. Hence the first term of (12) is $o(q_j)$. Evaluate the complete original physical one-refinement current on $(\Psi_j\Gamma_\alpha,\Psi_j)$. The weak physical Ward value is $q_j/3$. The actual bounded correction current is exactly zero on this point multiplet. At each fixed $R$, the retained compact core is $o(q_j)$, and the complete normal/current error is $O(q_j^{3/2})$. Consequently, after inserting (11)--(12) and taking $j\to\infty$,

$$
1\le3C_\star(\kappa_R+\kappa_R^2).
\tag{13}
$$

Only now increase the fixed floor $R$. Since $\kappa_R\to0$, (13) is impossible. This proves (3). Floor-dependent constants in the core and remainder estimates may grow; the stated order of limits permits that growth. The proof is the actual conditional higher-rank argument of [the earlier rank-three point theorem](point-rank-three-gap.md#what-the-same-argument-would-require-at-higher-rank), now with its formerly missing rank-three continuous premise established.

## Scope and next rank

The rank-four point gap does not supply rank-four continuous curvature compression. Repeating the continuous argument would require the corresponding compatible root-connection commutator for higher-rank child squeeze observables and their full cluster overlaps. A positive point gap alone cannot replace that statement.

More decisively for the original target, no lower bound on $e_n^*$ as $n\to\infty$ is proved. A family of strictly positive fixed-rank gaps can still decrease faster than $1/n$. Thus neither an all-rank qualitative point-gap statement nor the two completed low-rank results would by themselves prove massive-window exclusion.

The exact unit entry was read in full. The proof integrates the new actual positive-child current and paired squeeze comparison with accepted whole-kernel, source and physical current results at their stated scopes. No external premise, numerical computation, unchanged certificate rerun, other research unit, forum or AGENTS2.md was used. The new mathematical conclusions remain pending independent review; the original finite-mass existence question remains unresolved.
