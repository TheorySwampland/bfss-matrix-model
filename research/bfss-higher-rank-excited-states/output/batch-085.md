# Research batch 085

Date: 2026-10-23. This batch continues [batch 084](batch-084.md), published at `7a44654`. The unit [ENTRY](../ENTRY.md) was read fully on continuation. The preceding goal turn made concrete progress through that published batch. The forum remains closed and there is no partner unit. **The assertion of unbounded positive point spectrum at every fixed rank remains unresolved.** No new BFSS eigenvalue or spectral exclusion is established here.

The work now targets actual continuations of the preceding local results: the fast-complement part of the high-energy resolvent, a canonically matched source port in the original positive-kinetic BFSS factor, and the remaining kinetic and padding terms of the original rank-four residual. A separate finite-dimensional low band is realized in the complete nonlinear affine normal fiber, with the physical gauge-slice and dynamical limitations retained.

## Actual complementary return

The [complementary source reinjection](../work/su3-complement-source-reinjection.md) estimates a concrete part of the actual Hamiltonian resolvent. On an original binary annulus let $L_0$ be the closed complementary Hamiltonian form, with $L_0\ge R/4$, and let $b=C^*B+U^*A$ be its complete off-diagonal form. The full child operator and all macro momenta remain. With $p=1+M$ and the complete retained norm $\|f\|_p^2=\|f\|^2+p^{-1}\|S_ff\|^2$, at $R\ge\max\{2^{17},64p\}$,

$$
\begin{aligned}
\|b^*(L_0-z)^{-1}\|_{L_Q^2\to\mathcal V_p^*}&\le2^{17}R^{-3/2},\\
\|\mathcal K(z)\|_{p\to p,*}&\le2^{31}R^{-2},\\
\|\partial_z\mathcal K(z)\|_{p\to p,*}&\le2^{33}R^{-3},
\qquad \mathcal K(z)=b^*(L_0-z)^{-1}b,
\end{aligned}
$$

uniformly for $\operatorname{Re}z\le M$. An energy-dual source has its separate $R^{-1}$ reinjection estimate; it is not promoted to a Hilbert source. The exact localized forcing is $s_P-b^*(L_0-z)^{-1}s_Q$, with all cutoff, exceptional and boundary sources kept coherently. The reflected reconstruction has the corresponding adjoint estimate. No child spectral spacing or exclusion of point branches is used.

The [binary Dirichlet return kernel](../work/su3-binary-dirichlet-return-kernel.md) then controls cancellation against the actual retained diagonal on the same annular form domain. Its inputs may touch the inner zero-trace interface and have arbitrarily high child energy in the complete graph. With the original outer and child-cone padding, the full Schur form satisfies

$$
\boxed{
\|\mathcal F_R(z)-(S^*S-z)\|_{p\to p^*}
\le2^{122}\sqrt{p/R}\,R^{-2},
\qquad |z|\le2p.
}
$$

The genuine minimal-charge cokernel is not discarded. A boundary strip of width $d=(pR)^{-1/4}$ controls its contribution by $2^{112}\sqrt{p/R}R^{-2}$, including the derivative of the strip cutoff and every physical fast/conic collar. The energy-dependent width balances the near-boundary zero-trace estimate against the complementary-gap suppression. At the present active scale $R\ge2^{4770}p$, the normalized Schur coefficient is at most $2^{-2263}$.

These are full fast-complement kernel and source estimates for an actual annular Dirichlet operator. They do not invert the retained dynamics, the nonlocal interactions between annuli and binary/regular rows, or the compact-core return. Those global steps remain necessary for the complete high-energy upper bound required by the linear-radius observation.

## Canonical BFSS port flight

The [canonical port lift](../work/bfss-axial-port-canonical-lift.md) makes a specified member of the existing normal source family concrete in the original three-amplitude BFSS factor. It includes the quadratic configuration correction, its inverse-transpose momentum correction, the fast-action contribution of the time-dependent Floquet frame, and projection onto the physical radial turning section. The exact fixed-energy launch then has normal-coordinate mismatch $O(\delta^3)$, momentum mismatch $O(\delta^4)$ and fast-action mismatch $O(\delta^6)$ in the stated averaging gauge. The last conclusion uses the full averaged scalar form and the matching jets; energy equality alone is insufficient.

The [single bounded flight](../work/bfss-axial-port-flight.md) chooses the exact admitted direction $\eta_0=-93/100$, $\delta=1/16$, energy one and fast phase zero. This is a specified member of the previously constructed source family, without identifying it with the separately enclosed distinguished direction. Its exact nonlinear section/cotangent prescription fixes a representative; the unique positive energy root fixes its radial coordinate. The unaveraged positive-kinetic equations are then integrated on the predetermined interval $0\le t\le128$.

The recorded first excursion near the commuting line $c=0$, $b=\sqrt2a$ is:

| Event | Original BFSS time | Matrix radius |
| --- | ---: | ---: |
| Outward crossing | 52.95218425 | 3 |
| Radius maximum | 58.44424403 | 5.64197957 |
| Inward crossing | 63.87605532 | 3 |

The [Python source](../work/bfss-axial-port-flight.py) and [JSON record](../work/bfss-axial-port-flight.json) retain the launch, event states, final state and 129 coarsened samples. The one DOP853 run used 5,121 accepted steps; the maximum sampled energy error was $3.40\times10^{-13}$, and sampled ambient Gauss and spatial charges were zero, consistent with their exact vanishing on the factor. Later smaller excursions occur, and the predetermined horizon ends during outward motion. No second trajectory or direction scan was run. These are floating-point observations, with no interval trajectory enclosure.

An exact mass-orthonormal valley coordinate gives

$$
V(u,v,w)=\frac{u^2}{2}(v^2+w^2)
+\frac{u}{2\sqrt2}v(v^2+2w^2)
+\frac{v^4}{16}+\frac34v^2w^2.
$$

Its longitudinal force points inward in the stated narrow negative-$u$ cone whenever the transverse displacement is nonzero. The same saved event states have transverse harmonic action near $0.17$–$0.18$. This is consistent with transverse energy causing the observed return, but no conserved-action or integrated-force bound is asserted. It is distinct from an argument based only on the sign of the sixth configuration coefficient.

The omitted launch constants and leading higher canonical coefficients remain unbounded numerically. Thus the observed finite return is not transferred to every nearby representative, the exact physical Poisson germ, or the distinguished normal ray. The factor remains a central scalar characteristic, with full transverse, gauge, Clifford and rest-source propagation still required. Neither asymptotic confinement nor a quantum reflected amplitude has been proved.

## Complete nonlinear affine band

The [nonlinear affine band](../work/survivor-nonlinear-affine-band.md) realizes the previously computed first Yukawa dressing in an exact spectral subspace. Fix the binary affine plane $X_5=eE$, $Y_5=B_5=0$, with bounded child $|B|\le K$ and $m=\sqrt3e$. The operator retains $-\Delta_Y/2$, the entire restricted BFSS quartic and Yukawa multipliers, all 32 real normal coordinates, and the complete neutral Clifford factor.

Color parity removes odd normal bosonic terms. The center supplies precisely $m^2|Y|^2/2$, the bounded-child quadratic correction is $O_K(|Y|^2)$, and the remaining quartic is nonnegative. Min–max and Gaussian trial columns therefore give a complete low spectral band of exact rank $2^{32}$ in $[-C_K,C_K]$, with the rest of the spectrum in $[m-C_K,\infty)$. The proof retains the quartic in its actual form domain; it does not assume that an unbounded quartic is relatively bounded by the oscillator.

Over the exact quadratic ground band $P_q$, the nonlinear spectral graph satisfies

$$
\boxed{
X_m=-\frac{1}{2m}V_YP_q+O_K(m^{-5/2}),
\qquad
I_q^*X_m^*X_mI_q=\frac{48}{m^3}I+O_K(m^{-4}).
}
$$

The coefficient $48$ is the earlier variance result, with its provenance retained. The advance is that this correction now describes the actual low spectral subspace of the whole nonlinear affine fiber, uniformly in all neutral states, rather than just a trial vector. It needs no gap inside the neutral band.

The affine kinetic operator is still different from the physical heavy horizontal slice. Gauge-spin, density, mixed and slow kinetic terms, the time derivative of the reconstruction, and localization sources remain to be controlled. The result supplies no physical long-time evolution, effective force, or resolution of the exponentially narrow survivor crossing. The existing physical local-energy estimate and this static affine band still need a common physical reconstruction.

## Physical kinetic incidence

The [physical fast incidence source](../work/su4-physical-fast-incidence-source.md) controls another actual term of the original global rank-four residual. For the unchanged complete row partition $Uu=(\chi_a u)_a$, $C=UU^*$, its exact physical projection identity is

$$
U^*\mathcal L_\Gamma(1-C)w
=\sum_a[H_4,\chi_a]w_a
+\frac12\sum_a|\nabla\chi_a|^2U^*w.
$$

The input $w=Q R_Q^A d\xi$ is genuinely fast, whereas $(1-C)w$ need not be. Applying the identity first restores that fast input before estimating the scalar kinetic current. The actual normal contact of the homogeneous neck gives one source-weight gain; the full global fast response supplies another. With every fast cross entry and the original source metric retained,

$$
\boxed{
\mathcal T_N=\eta_NU^*\mathcal L_\Gamma(1-C)Q R_Q^A d:
X_b\longrightarrow\mathcal Y_{4,b+2}.
}
$$

The map is compact into each strict smaller target weight. Critical input $X_{-1}$ now reaches $\mathcal Y_{4,1}$ and compactly reaches the positive strict-reference range $1/2<t<1$, improving the previous weight-one-half endpoint. Regular input $X_{-\sigma}$ reaches $2-\sigma>1$. This is a concrete comparison leg for the already established physical reference inverse.

The retained kinetic contribution is exactly $-\mathcal T_N\xi$ plus the connection applied to the auxiliary response of the retained residual $r_s$. That companion is kept with its actual supplied norm. The physical equation also retains both $A r_a$ and $U^*\mathcal I r_s$. Original gate companions and the coherent retained kinetic coupling remain separate; the new estimate does not set either residual to zero or prove whole-field convergence.

## Persistent padding range

The [selected padding range](../work/su4-child-padding-selected-range.md) treats the child-only companion that the preceding neck estimate could not assign a positive spectator weight. Its operator is the unchanged complete modified-child product

$$
K=H_3+C_3C_3^*+T_y,
\qquad C_3=(C_{\mathrm p},B_3).
$$

For an original child padding $p$ and $G(z)=(K-z)^{-1}$, the full nonlocal commutator satisfies

$$
G(z)[K,p]G(z)=pG(z)-G(z)p.
$$

This gives an actual selected response on the admitted positive hybrid source range. More generally, the already admitted old response $u_0=G r_0$ supplies the exact paired correction

$$
\ell_p=(1-p)u_0,
\qquad q_p=(1-p)r_0-[K,p]u_0,
\qquad Gq_p=\ell_p.
$$

The two source terms remain paired whenever $r_0$ has no independent positive norm. No unrestricted boundary inverse is applied to a negative-weight source. The selected outgoing or incoming side is inherited from the original response.

For the complete original sibling partition, subtracting this known response from each literal padded difference gives $d_j=p_j\Delta$, where $\Delta=u_0-\Pi_N\alpha_c$ is the unpadded old-versus-global field difference. The actual coherent lift transports the complete $K$ and preserves $C_3^*C_3$ with every source cross entry. It leaves precisely the unpadded source equation and its still-required selected-range condition. Thus persistent child padding is retained as an explicit propagated range term rather than assigned a nonexistent outer decay gain.

Independently propagated old siblings are not automatically coherent: their remaining mismatch is $p_ip_jG^\pm(r_{0,i}-r_{0,j})$ when that common selected product formula is admitted. It vanishes only if the actual old-source incidence vanishes. Neither the local two-slot inverse nor a global $H_4$ inverse has been substituted for $G$. Positive placement and selection of the full unpadded residual remain open.

## Record

This batch adds seven research notes, one new Python flight and its JSON record, and two summary documents. The bounded flight is the only new trajectory integration. Its energy and charge diagnostics are recorded, and the new exact valley identities passed symbolic checks. No earlier trajectory, coefficient calculation, interval certificate or old numerical run was repeated.

Each new note received its author's scoped source check. The flight script received a syntax check and its JSON record was read. The small retained-graph notation repair was checked only where changed. The new report and added or changed status text passed scoped format, equation and local-link checks. These checks do not replace independent mathematical review; all new deductions await that review.

All delegated agents and new computations have finished. Research writes stayed within this unit and temporary locations, and concurrent work in other units is excluded from the commit. No forum or partner input was used.

The next high-energy task is the actual global retained and compact-core inverse, now with a numerical fast-complement component available. The finite return motivates a controlled canonical launch and transverse return map, rather than an extrapolation from the scalar normal escape. The survivor still needs a common physical nonlinear reconstruction and complete dynamical source. The rank-four route still needs the unpadded residual's positive placement and selected-range condition, retaining the coherent kinetic coupling, gate companions and original old-source incidence. The assertion remains unresolved and the exploration goal remains active.
