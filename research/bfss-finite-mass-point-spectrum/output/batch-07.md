# Seventh research batch

Date: 2026-10-12. **Physics Atlas #70 remains unresolved.** This batch extends the exact scalar-channel analysis to the natural slow form domain and unbounded separated cones, gives a spectral-count criterion for crossing the natural-scale core, and derives an exact cubic sum rule for the ground-state quadrupole response. The new results retain their stated localization and domain premises. They do not construct a positive spectral atom or prove global massive-window exclusion. New deductions await independent review.

## Target

The unchanged question is whether strictly increasing ranks admit exact positive eigenvalues with

$$
2N_j\varepsilon_j\longrightarrow\mu^2\in(0,\infty).
$$

All physical rotation types and both fermion parities remain in scope. A restriction imposed in one proof below is not added to the original question.

## Schur form

The earlier strong residual estimate used two slow derivatives. The [new form estimate](../work/form-schur.md) integrates one derivative against a test vector in the actual complement form domain. For $C=QH_\Omega Q\ge a_0K_s+\Delta Q$, the exact residual of the first corrected column is a form functional satisfying

$$
\|C^{-1/2}r_\varepsilon a\|
\le\mathcal F(a):=\Lambda_1\|D_sa\|+\Lambda_0\|a\|,
\qquad a\in H^1_0(\Omega).
$$

The left side denotes its Riesz norm; no $L^2$ residual or slow Hessian is presumed. The exact Hamiltonian inverse then gives

$$
\|C^{1/2}R_\varepsilon r_\varepsilon a\|
\le\frac\Delta{\Delta-\varepsilon}\mathcal F(a).
$$

The same weak integration by parts controls the residual's dilation derivative. Consequently both the completed-square Schur comparison and the energy-dependent dilation defect extend to the natural slow form domain. With the previously proved coefficient bounds, energy-scale first derivatives, $\kappa=O(N^k)$, $\rho=N^p$, and $k\ge1$, the sufficient condition

$$
p>\max\left\{k+\frac{13}{3},\frac{6k+19}{5}\right\}
$$

makes the exact defect $o(N^{-1})$. At $\kappa=O(N)$, $p>16/3$ suffices. The domain extension is the main improvement; these powers only quantify a channel already under control. The derivative is initially a moving-domain derivative. Physical source and fixed-boundary terms cannot be dropped on that basis.

## Unbounded cone

The [global form argument](../work/cone-form.md) removes the absolute upper bound on the center radius in a separated scalar cone. Write $u=J_0a+v$, $v=Qu$, initially on compact slow support. The exact charge row and column give coupled estimates for $\|D_sa\|$ and $\|Dv\|$; their small derivative coupling can be absorbed once $\rho_0^3\ge C\kappa N^6$. Closure yields

$$
q[Pu]+q[Qu]+K_s[u]+\|\sqrt\rho\,Qu\|^2
\le C\left(q[u]+\kappa^2N^8\|\rho^{-1}u\|^2\right).
$$

Thus $P,Q$ preserve the full form domain, the complement restriction is closed and gapped, and $PD(q)=J_0H^1_0$. The argument retains oscillator and fermion cancellation; it never assumes their individual expectations are finite. An alternative variable fast cutoff extends the general-shape full-form estimate, with its explicit logarithmic coefficient, to unbounded regions as well.

The [corrected-dilation argument](../work/global-dilation.md) then proves actual global transport of these moving form domains. This needs a block calculation: the bounded correction $L$ by itself fails to preserve the full form domain at infinity, as does ordinary total dilation. An explicit vacuum amplitude in $H^1\cap L^2$ with infinite first slow-radius moment demonstrates both failures. Their corrected sum preserves the vacuum exactly; the vacuum, cross, and complement blocks together give

$$
|M[u]|\le C\kappa N^2
\left(q[u]+[1+\kappa^2N^8R^{-2}]\|u\|^2\right).
$$

Core transport, Gronwall, and closure yield the genuine global flow and the exact complement-resolvent derivative. For a hypothetical eigenstate of the exterior-cone Dirichlet operator, its homogeneous Schur equation itself gives energy-scale first derivatives and vacuum norm $1-o(1)$. At the preceding separation power,

$$
M[\psi]=2\varepsilon+o(N^{-1})>0
$$

in a fixed massive window. This remains a positive virial expectation, not an absence theorem. Domain monotonicity of the exact closed-block minimum proves a favorable inner-boundary sign on compact slow amplitudes. Its extension to a one-sided eigenstate virial inequality is still missing: a compact-core sign does not make an arbitrary $H^1_0$ amplitude an admissible dilation test. Even a completed conic absence result would still require global physical norm capture.

The collision end remains distinct. The [exact SU(2) collision calculation](../work/collision-column.md) shows that, at projected gap $\delta\downarrow0$ and fixed nonzero transverse center difference, both the vacuum and its fast-dilation column have kinetic weight $\delta^{-4}$. A flat amplitude $\delta^\alpha f(v)$ is in the local form domain after either column precisely for $\alpha>3/2$. However, a smooth compactly supported physical input has projected coefficients $O(\delta^2)$ because both the slice density and broad-Gaussian normalization vanish. Hence this calculation does not prove that the bounded correction fails on physical inputs at a collision. It specifies the weighted domain issue that a global matching theorem must address.

## Natural-scale core

The [core argument](../work/core-separation.md) uses the exact positive-energy Clifford module, rather than uniqueness of the zero state. Let $P_\varepsilon$ be the global eigenspace projection, $\chi$ a gauge-invariant cutoff in an ambient ball, and $\kappa_\chi=\|\nabla\chi\|_\infty^2/2$. For the complete physical Dirichlet operator, including every rotation type and both parities, put

$$
g=\lambda_{256}^D(R)-\varepsilon>0.
$$

Clifford averaging of $P_\varepsilon\chi^2P_\varepsilon$ retains a factor equal to the square root of its localized mass. Min–max on a nearly maximally localized 256-dimensional multiplet then gives

$$
\boxed{\|\chi P_\varepsilon\|^2
\le\frac{2\kappa_\chi}{g}
+\frac{1024\kappa_\chi}{\varepsilon}.}
$$

At cutoff width $s_N=\sqrt{N^2-1}N^{-1/6}$ and $\varepsilon\asymp g\asymp N^{-1}$, this is $O(N^{-2/3})$. It requires no ground-state quantile, global moment, finite eigenspace multiplicity, or initial common localization of superpartners. The analogous constrained form level is the 255th level after imposing orthogonality to the global zero state. A second-level gap also suffices, using just two parity partners.

What remains unproved is the required local count beyond the radial turning region. A new exact Clifford-norm calculation does improve that region:

$$
\|F(X)\|=\frac14\operatorname{Tr}|\mathsf A(X)|
\le4\sqrt{2N(N^2-1)}|X|.
$$

The existing exponential radial proof therefore applies throughout $r\le cs_N$ for

$$
c<c_*:=\left(\frac{81}{32\sqrt2}\right)^{1/3}
=1.2141528\ldots.
$$

It also strengthens the necessary starting radius of a rank-uniform exterior charge estimate to $\liminf R_{N,\mathrm{ext}}/s_N\ge c_*$. This is a better constant at the same scale, not escape beyond all multiples of that scale.

The direct local heat-trace bound is explicitly too large: at the turning radius its logarithmic coefficient is $(9-\log2)N^2+o(N^2)$, far from a count below 256. Conversely, narrow radial trial functions built from the actual ground state would defeat such local gaps only if enough disjoint radial packets carried rank-uniform positive ground mass. Existing radius and moment bounds provide no such packet information and do not exclude a thin shell. Neither success nor failure of the proposed local-count route has been proved.

## Physical partition

The [spectral-tree construction](../work/tree-localization.md) gives an actual gauge-invariant Lipschitz quadratic partition, using all nine matrices, in a quantitatively near-commuting exterior. It retains every color. If $\delta^2=\sum_{i<j}\|[X_i,X_j]\|^2$ and $s=\tau r/N^{3/2}$, its good region is $\delta\le s^2/256$. Every tree edge has a genuine directional operator gap at least $s$. The final internal blocks have combined radius at most $3\tau r$, and their centers retain almost all of $r^2$ as $\tau\to0$.

The scalar derivative budget is $CN/s^2$. Including the near-commutation and exterior gates gives, for actual normalized eigenstates,

$$
\sum_\alpha q_N[\eta_\alpha\Psi]
\le\varepsilon\sum_\alpha\|\eta_\alpha\Psi\|^2
+\frac{C\tau^{-4}N^6}{R^2}.
$$

At $R\gg\tau^{-2}N^{7/2}$, the error is $o(N^{-1})$, and the discarded noncommuting component has both norm $o(1)$ and form energy $o(N^{-1})$. This preserves norm already present beyond $2R$; it does not force exterior escape. The moving projector connection also has an explicit multiscale bound using the exact telescope

$$
\sum_{v\text{ internal}}n_L(v)n_R(v)
=\frac12\left(N^2-\sum_an_a^2\right).
$$

No tree-depth factor is necessary. However, the final blocks need not have small internal diameter relative to each tree gap, or one common separating direction. The construction therefore does not contradict the earlier obstruction to a stronger cluster extraction. It does not identify the localized BFSS form with a sum of internal forms or yield the strong Schur source required by the scalar-chart theorem.

The [actual fixed-block inequality](../work/block-localization.md) supplies a complementary dynamical constraint. For a fixed embedded $\mathfrak{su}(n)$, let $r_n$ be its internal radius and $t$ the off-block radius. Splitting all sixteen charges and retaining the full background-dependent remainder as a positive square yields

$$
H_N\ge K_n+F_n-V_K(T)-C_{n,N}t,
\qquad V_K\le t^4/4,\qquad
C_{n,N}\le4(n^2-1)/\sqrt n.
$$

The potentially large $r_n^2t^2$ loss is absent. Averaging the charge squares removes the internal Gauss term, so separate internal gauge invariance is unnecessary. Internal uncertainty plus actual eigenstate IMS gives, uniformly for $N>n\to\infty$ and $\varepsilon\le b/(2N)$,

$$
\Pr\{r_n\le c\sqrt{n^2-1}\,n^{-1/6},\quad
t\le\kappa_0 n^{7/12}\}=O(n^{-7/2})
$$

for the stated small fixed $c,\kappa_0$. This has no moment or channel-vacuum premise. A direct-sum version retains the full energy only once. Its transfer to a configuration-selected tree requires the moving-projector kinetic terms; a fixed-projector estimate cannot be substituted for that comparison without them.

The [angular-source calculation](../work/angular-localization.md) resolves a separate term inside a common scalar chart. For a complete homogeneous slow partition and the same corrected generator $A_d=A_{\rm tot}-L$ on every piece, the summed source differs from the unpartitioned source by exactly $\langle i[L,W_\chi]\rangle$. Although $W_\chi$ is an unbounded quadratic fast multiplier, $L$ has finite Gaussian columns, and

$$
\|[L,W_\chi]\|
\le CN\kappa\rho^{-3}\sum_j|\partial_{c_\perp}\chi_j|^2
$$

holds on the whole fast Hilbert space, without a state-tail moment. Purely longitudinal collision partitions cancel exactly. The vacuum compression is positive, but the full commutator has trace zero and both signs. Different chart generators and the difference between physical and Schur source tests still require control.

## Exact ground response

Let $T$ be tracefree real symmetric with $\operatorname{Tr}T^2=1$, $f_T=\operatorname{Tr}(TG)$, and $v_T=f_T\Omega_N$. The [new response calculation](../work/ground-spectral-measure.md) upgrades this actual vector to

$$
v_T\in D(H_N^{3/2}),\qquad
\int E^3\,d\mu_T(E)=2\mathsf V,
\qquad \mathsf V=\langle\Omega_N,V\Omega_N\rangle>0.
$$

The proof first uses the established moments $M_p<\infty$, $p<5$, to obtain $r\nabla\Omega_N\in L^2$ and $Hv_T=-2L_T\Omega_N$. The exact anisotropic coordinate flow then has a controlled charge graph derivative. Its second form-energy derivative, combined with $\mathsf K=\mathsf V$ and $\mathsf Y=-2\mathsf V$, gives the cubic sum rule without an unproved double-commutator domain.

With $S_2=\langle\operatorname{Tr}G^2-r^4/9\rangle$ and $M_2=\langle r^2\rangle$, one obtains

$$
S_2\sqrt{\mathsf V}>\frac{88}{27}M_2^{3/2},
$$

and the positive response bound

$$
\mu_T\!\left(
\left[\frac{22M_2}{9S_2},\;6\sqrt{\frac{\mathsf V}{M_2}}\right]
\right)
\ge\frac{M_2^{3/2}}{27\sqrt{\mathsf V}}>0.
$$

The strict inequality uses the preceding batch's proof that this response is not a single atom. It does not show that the response has no atoms. The displayed interval has neither proved $1/N$ scaling nor proved atomic weight.

The same note identifies an exact affirmative interface. On a compact positive interval $I$,

$$
\lim_{\eta\downarrow0}\sup_{E\in I}
\eta^2\|(H-E-i\eta)^{-1}v_T\|^2
=\max_{E\in I}\mu_T(\{E\}).
$$

A positive limit in mass-scale intervals at unbounded ranks would give the required eigenvalues. A finite-resolution peak or the sum rules above do not provide this limit. A bounded primary-source search also found no theorem identifying a nonzero separated-channel tail coefficient for the exact accepted zero mode; formal asymptotic series therefore do not yet settle its scalar Poincaré gap.

## Remaining direction

The precise unresolved negative step is a norm-retaining physical localization across the noncommuting natural core and collision or proper-block regions, with the actual internal thresholds and whole physical source controlled. The new core spectral-count criterion is one concrete way to cross the first region. The form Schur estimate and global cone closure remove two analytic costs within an already separated region; they do not prove that every eigenstate has norm there.

The affirmative direction now has stronger exact response information, but still needs atomic retention at each selected finite rank. Existing protected zero states, collective levels, thermodynamic metastable-state counting, and finite-resolution response bounds do not supply that step.

## Record

The full entry was reread at continuation. The previous goal turn was substantive progress, and this batch adds new derivations to the authoritative research record. Verification is limited to integrating those derivations, checking local links, and checking whitespace; no separate proof audit or numerical spectrum calculation is added. Source authority and the permitted forum-only partner boundary remain unchanged. Publication details are recorded in [STATUS.md](../STATUS.md) and [source.md](../work/source.md).
