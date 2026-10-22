# Physical center parity

The center-dependent Yukawa energy is subplanar on the controlled separated regions, even for arbitrary correlated states. The center-dependent part of the gauge-orbit kinetic energy has the same property under a physical center-parity reflection. This explicitly retains the moving-frame kinetic term that prevents treating the centers as an independent fermion tensor factor.

The result is an actual localized Gibbs energy estimate. It is not a bound on the large center/internal current: a subplanar energy or relative-entropy change can still select an order-one normalized current. The exact frozen-vacuum second-order cancellation is recorded separately in [center Yukawa vertex](center-yukawa-vertex.md), with its narrower scope.

The [entry](../ENTRY.md) was read in full. This note uses the exact physical slice form in the old [multiple-block geometry, equation (11)](../../bfss-low-temperature-energy/work/multi-block-entropy.md#jacobian-cancellation) and the newly derived arbitrary-state center-vertex bound. The old material is used at its recorded scope, without a new independent audit.

## Optimized center-vertex bound

Fix a chart with \(b\) ordered blocks, \(q=b-1\) relative-center color directions, and every cross gap at least \(R>0\). Let \(N_b\) denote fast bosonic excitation energy, not the number of blocks. The center-vertex calculation proves, for every \(\varepsilon>0\),

\[
\pm V_{\rm cen}
\le\varepsilon N_b+\frac{512q}{\varepsilon R^2}
\tag{1}
\]

as quadratic forms. This is the part of the Yukawa operator containing one physical center fermion and one fast fermion, with an off-block bosonic coordinate. All center modes were combined before estimating their Clifford norm; no factor \(q^2\) occurs.

Let \(\eta\ge0\) have trace \(p\le1\), supported in this physical chart, and put \(E_b=\operatorname{Tr}(\eta N_b)\). Optimizing (1) over \(\varepsilon\) gives

\[
\boxed{
|\operatorname{Tr}(\eta V_{\rm cen})|
\le\frac{32\sqrt2}{R}\sqrt{q\,p\,E_b}.
}
\tag{2}
\]

The limiting case \(E_b=0\) follows by sending \(\varepsilon\to\infty\). This correctly gives zero vertex expectation for an exact bosonic fast vacuum, without asserting any vacuum probability in a thermal state.

Write \(k_b=E_b/N^2\). Then

\[
\frac{|\operatorname{Tr}(\eta V_{\rm cen})|}{N^2}
\le\frac{32\sqrt2}{NR}\sqrt{q\,p\,k_b}
\le\frac{32\sqrt2}{R}\sqrt{\frac{k_b}{N}}.
\tag{3}
\]

The last inequality uses \(q\le N-1\), \(p\le1\). On the actual distance-localized Gibbs states from [center-aware fast energy](center-aware-fast-energy.md), \(N_b\le K_f\) and the proved excitation budget bounds \(k_b\) uniformly in rank at every fixed positive mass. Thus (3) tends to zero when rank is taken first. It does not require center/internal factorization, small entropy, or a small probability of any fast excitation.

## Physical center parity

In the exact block frame, let \(P_c\) be the Clifford parity of the \(16q\) center Majoranas. It flips all center Majoranas and fixes all internal and fast Majoranas. The even dimension \(16q\) makes it a Hermitian unitary. It commutes with the residual block gauge group, so it defines a physical unitary in the associated singlet bundle. It is constant in the reduced block coordinates and therefore commutes with the flat slow and transverse derivatives.

In the original matrix coordinates, this operation depends on the spectral block frame. Its effect on the gauge-orbit kinetic form must therefore be kept. The exact slice form is

\[
T_{\rm orb}[F]
=\frac1{2N}\int
\sum_{a\ {\rm cross}}\delta_a^{-2}
\|\mathcal G_a F\|^2,
\qquad
\mathcal G_a=Q_B(t_a)+Q_F(t_a),
\tag{4}
\]

where each complex cross root supplies two orthonormal real generators, and \(\delta_a\ge R\). The full transverse bosonic orbital generator \(Q_B\) is included.

Split the fermion gauge generator into its center-fast and other parts:

\[
Q_F(t_a)=Q_{F,a}^{\rm even}+G_{a,c},
\qquad
P_cQ_F(t_a)P_c=Q_F(t_a)-2G_{a,c}.
\tag{5}
\]

Only \(G_{a,c}\) changes sign. For a root joining blocks \(p,r\), define

\[
a_{pr}=\frac1{n_p}+\frac1{n_r}.
\]

The same center completeness relation used in the Yukawa bound makes \(G_{a,c}\), up to a sign, the operator \(i\sum_{\alpha=1}^{16}\zeta^\alpha\eta^\alpha\), with
\(\{\zeta^\alpha,\zeta^\beta\}=a_{pr}\delta_{\alpha\beta}\).
Its norm is at most \(8\sqrt{a_{pr}}\). Summing the two real cross generators gives the operator bound

\[
\boxed{
\sum_{a\ {\rm cross}}G_{a,c}^2
\le128\sum_{p<r}n_pn_ra_{pr}
=128Nq.
}
\tag{6}
\]

Define the nonnegative center-change form

\[
D_c[F]
=\frac1{2N}\int
\sum_{a\ {\rm cross}}\delta_a^{-2}\|2G_{a,c}F\|^2.
\]

Equation (6) implies

\[
D_c[F]\le\frac{256q}{R^2}\|F\|^2.
\tag{7}
\]

This estimate does not discard the full fermionic gauge charge or its interference with the bosonic orbital generator.

## Orbit-energy change

Use (5) directly in (4), and apply Cauchy–Schwarz to the complete weighted cross-generator vector. For every form-domain vector,

\[
\left|T_{\rm orb}[P_cF]-T_{\rm orb}[F]\right|
\le2\sqrt{T_{\rm orb}[F]D_c[F]}+D_c[F].
\tag{8}
\]

The bound also shows that \(P_c\) preserves the Dirichlet form domain in the chart. Applying Cauchy–Schwarz to a spectral decomposition of a subnormalized \(\eta\) proves

\[
\boxed{
\left|\operatorname{Tr}\bigl[(P_c\eta P_c-\eta)T_{\rm orb}\bigr]\right|
\le\frac{32}{R}\sqrt{q\,p\,E_{\rm orb}}
+\frac{256q\,p}{R^2},
}
\tag{9}
\]

where \(E_{\rm orb}=\operatorname{Tr}(\eta T_{\rm orb})\). No product state or cancellation of the bosonic/fermionic charge cross term is assumed.

Every other bosonic potential and scalar mass is unchanged by \(P_c\). The flat kinetic pieces are unchanged in the reduced representation. All remaining Yukawa terms contain zero or two center fermions; in fact the nonzero center-dependent Yukawa contribution in this chart is exactly \(V_{\rm cen}\), which changes sign. Combining (2) and (9), and setting \(\tau_{\rm orb}=E_{\rm orb}/N^2\), gives

\[
\boxed{
\frac{\left|\operatorname{Tr}\bigl[H(P_c\eta P_c-\eta)\bigr]\right|}{N^2}
\le
\frac{64\sqrt2}{NR}\sqrt{q\,p\,k_b}
+\frac{32}{NR}\sqrt{q\,p\,\tau_{\rm orb}}
+\frac{256q\,p}{N^2R^2}.
}
\tag{10}
\]

These are quadratic-form energy expectations of physical states supported in the same region, not a claim that \(P_c\eta P_c\) is a Gibbs state.

## Actual Gibbs scaling

Take \(\eta=f_\Omega\rho_{N,\beta,s}f_\Omega\) with the distance multiplier from the center-aware comparison. Its derivative is uniformly bounded at fixed cutoff width. The actual fast excitation estimate bounds \(k_b\) by the established local budget. The orbit form is a nonnegative part of the full transformed kinetic form, so

\[
\tau_{\rm orb}
\le C\,\frac{\langle T\rangle_{\beta,s}}{N^2}
+\frac{C}{N^3\ell^2}.
\tag{11}
\]

This follows from the elementary kinetic product rule for \(f_\Omega\), not from an angular-factorization argument. The actual thermal kinetic bound is uniform in rank at every fixed \(s>0\) and on compact positive inverse-temperature intervals.

For any fixed positive \(s,R\), fixed geometric parameters, and any block partition,

\[
\frac{\left|\operatorname{Tr}\bigl[H(P_c\eta P_c-\eta)\bigr]\right|}{N^2}
\le
\frac{C}{\sqrt N\,R}\left(\sqrt{k_b}+\sqrt{\tau_{\rm orb}}\right)
+\frac{C}{NR^2}
\longrightarrow0.
\tag{12}
\]

The convergence is uniform over the partitions, since \(q\le N-1\). The same conclusion holds with \(R=R(s)>0\) prescribed before the rank limit. On every fixed compact positive-mass interval where the local parameters and energy budgets are controlled, this also gives a uniform integrated estimate. It does not exchange rank with a joint zero-mass limit.

Thus physical center parity is inexpensive at the \(N^2\) energy scale on these regions, including its exact gauge-orbit kinetic cost. This is stronger than simply observing that the frozen fast vacuum is center neutral.

## Second-order scope and rank loss

The [vertex calculation](center-yukawa-vertex.md#vacuum-contraction) proves the operator identity

\[
-P_0\left(V_HK_f^{-1}(1-P_0)V_T
+V_TK_f^{-1}(1-P_0)V_H\right)P_0=0
\tag{13}
\]

for a physical center color \(H\) and an internal color \(T\). Here \(P_0\) is the frozen fast vacuum and identity on the entire slow fermion space. Therefore (13) does not assume that the slow center and internal density matrices factorize. The complete center self-contraction is at most \(16q/R^2\).

What remains unproved is the replacement of that frozen excitation resolvent by an interacting thermal elimination. A total fast energy bound only yields

\[
\operatorname{Tr}\eta(1-P_0)
\le\min\!\left\{p,\frac{N^2k_f}{R}\right\},
\tag{14}
\]

which need not be small in the prescribed rank-first limit. Pair-creation intermediate states have gap \(\Omega+r\ge2R\), but excitation-exchange terms have \(\Omega-r=s/(\Omega+r)\). The latter cannot be eliminated by dividing by a claimed gap \(R\). Their occupation-density treatment is distinct from a global-vacuum approximation; see [fast Liouvillian dressing](fast-liouvillian-dressing.md). Moving coefficients and the internal Hamiltonian also enter any full homological inverse.

Equations (2) and (10) avoid those spectral substitutions entirely. Their limitation is different: they control energy change, not the selected weighted center/internal covariance.

## Why current control does not follow

The physical center probe can multiply a fermion bilinear by an unbounded coordinate/commutator coefficient. Subplanar energy change, or even subplanar relative entropy under parity, does not force such a normalized current to vanish.

A two-dimensional example isolates the logic. Let

\[
H_N=N^{3/2}(1+\sigma_z),\qquad
P=\sigma_x,\qquad
J_N=N^2\sigma_z.
\tag{15}
\]

At every fixed \(\beta>0\), its Gibbs state has
\(\langle J_N\rangle/N^2=-\tanh(\beta N^{3/2})\to-1\).
The parity energy change and the relative entropy between the Gibbs state and its parity transform are only \(O(N^{3/2})=o(N^2)\). Thus the normalized current remains nonzero despite a subplanar parity cost. This is not a BFSS construction or counterexample; it shows exactly which inference from (12) would be invalid.

A remaining estimate must control the actual selected-mode covariance with its physical weight, or give a current-source susceptibility bound that prevents this amplification. Neither the frozen second-order cancellation nor the energy estimate (12) supplies that last step.
