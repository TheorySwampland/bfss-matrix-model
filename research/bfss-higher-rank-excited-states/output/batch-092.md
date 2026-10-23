# Research batch 092

Date: 2026-10-23. This batch continues [batch 091](batch-091.md), published at 911b182. The unit [ENTRY](../ENTRY.md) was read fully on continuation, and the unit tree was initially clean. The preceding goal turn made concrete progress through its published results. The forum remains closed and there is no partner unit. **The assertion of unbounded positive point spectrum at every fixed rank remains unresolved.** No new higher-rank eigenvalue or upper spectral endpoint is established here.

## High-frequency return

The [exponential boundary estimate](../work/su3-exponential-boundary-return.md) improves the actual high-frequency elimination and bounds its complete return into the remaining low block. On the fixed physical collar, the quartic and Yukawa potentials change full spherical degree by at most four. A finite sequence of free-Dirichlet corrections therefore stays at high degree and produces a compact physical Poisson lift with exponentially small residual.

Reinjection uses the complete physical interior/exterior Dirichlet resolvent, including every point branch and continuum. Its height loss is retained. With $p=1+M$, a sufficient integer degree cut is now

$$
L\ge A\sqrt p+1024\log(C_1p/\zeta),
$$

where the fixed collar constants $A,C_1$ are not numerically evaluated. The exact compressed high block remains coercive. Both actual low/high cross blocks have norm $O(L^{-2}+(p/\zeta)e^{-L/512})$ in the fixed trace norms, so the complete high-mediated return satisfies

$$
\boxed{
\|P_L\mathcal M Q_L(Q_L\mathcal M Q_L)^{-1}Q_L\mathcal M P_L\|
\le C\left[L^{-4}+(p/\zeta)^2e^{-L/256}\right].}
$$

All degrees below $L$, including the intermediate collar degrees, remain in $P_L$. The estimate is for the actual physical maps after exterior reinjection, not only the local approximate lift.

At the active height $\zeta_M=2^{-19500}\sqrt M(1+M)^{-5}$, the sufficient cutoff is $O(\sqrt M)$, the high inverse has $L^2$ norm $O(M^{-1/2})$, and its return into the low block is $O(M^{-2})$. The direct low block $P_L\mathcal M P_L$ remains uncontrolled. Smallness of its high-mediated correction does not supply a lower singular value or exclude its point poles; the cutoff also still grows as $\zeta\downarrow0$.

## Bounded center momentum

The [bounded-momentum calculation](../work/binary-bounded-center-momentum.md), with the [center-linear source analysis](../work/binary-center-linear-coefficient.md), extends the completed physical coefficient from unmodulated annular profiles to bounded physical plane-wave carriers. Write $m=|\kappa C|$, $\kappa=\sqrt{3/2}$, and $A=m^{-3}(I-3ee^T)$. In the matched normalized true-chart graph,

$$
H_{\mathrm{eff}}-H_2-T_C
=S_{A/2}+\operatorname{Op}^{\mathrm W}_C\left(\tfrac32p_C\cdot A p_C\right)
+\mathcal R_4,
$$

with $\|\mathcal R_4 f_{R,k}\|\le C_P R^{-4}p(F)$ for $f_{R,k}=e^{ik\cdot C}R^{-9/2}F(C/R)$ and $|k|\le P$. Complete child output and the neutral Clifford fiber remain. This is a finite-profile expansion, without an unrestricted momentum-superposition or long-time estimate.

The new center-linear coefficient through order $m^{-3}$ is zero. An antiunitary symmetry makes the actual fast determinant's center Berry covector odd under $B\mapsto-B$; child color invariance removes its linear term. Thus its first possible bounded-child contribution is $O(m^{-4})$. The actual geometric, gauge-spin, massive-return and Gram terms likewise supply no surviving order-three center-linear operator.

The first nonzero child–center quadratic symbol is instead determined at order four:

$$
\boxed{k_{CB}^{(4)}
=\sum_a p_{C,i}B_k^ap_{B,j}^a\,\partial_{C_k}A_{ij}.}
$$

It follows from the two commuting root-plane coefficients and the unique invariant first child-color pairing, and acts as the neutral identity. Its Hermitian realization requires Weyl ordering; the remaining first-order, Clifford and multiplication coefficients at order four have not been computed.

The concrete joint coordinate function $Q=-2/m+\tfrac12\sum_aB^a\cdot A B^a$ organizes the identified center, child-stress and mixed quadratic terms as the corresponding pieces of $-[H_2+T_C,[H_2+T_C,Q]]/2$. This agreement is not substituted for the missing coefficients or higher physical remainder.

## Second stress return

The [complete second-return calculation](../work/quantum-stress-second-return.md) determines what remains when the identified frozen child stress is inserted twice. For a positive Schwartz eigenspace $HP=\lambda P$, let $G_A=i[H,Q_A]/2$ and $S_A=i[H,G_A]$, with the full Yukawa term retained. The actual full-child resolvent gives

$$
K_A(\eta)=-PS_A(H-\lambda-i\eta)^{-1}S_AP
\longrightarrow
K_A=P\frac i2[G_A,S_A]P,
$$

with error at most $\eta\|G_AP\|^2$. All lower levels and continuous output are kept, and no child gap is assumed. The absorptive part tends to zero.

The local polynomial can be evaluated explicitly. For a diagonal $A$ with eigenvalues $a_i$,

$$
C_A=\frac i2[G_A,S_A]
=-\sum_i a_i^2|p_i|^2
-2\sum_{i<j}(a_i+a_j)^2V_{ij}
-\frac12\sum_i a_i^2Y_i.
$$

The full isotropic virial identity then fixes the orientation average. For the matched physical tensor $A_e=(I-3ee^T)/(2m^3)$,

$$
\boxed{
\int_{S^8}K_{A_e}\,de
=-m^{-6}P(T+V)P
\le-\frac{\lambda}{3m^6}P.}
$$

This strictly negative average is a definite second-return contribution, including all neutral fermions. It is not a sign assumption about excited-state energy denominators. The response need not be negative on every vector at a fixed direction.

It also does not prove physical attraction. The exact coordinate family $e^{-i\varepsilon G_A}He^{i\varepsilon G_A}$ contains the direct term $-\varepsilon^2C_A$, which cancels this response and preserves the spectrum. Thus the actual order-$m^{-6}$ ledger must include the direct and graph terms before drawing a physical conclusion. Neither an embedded eigenvalue branch nor a complete binary interaction is constructed by this sum rule.

## Retained positive-image current

The [positive-leaf estimate](../work/su4-on-shell-positive-leaf-current.md) advances the retained part of the actual independent old field. The physical penalized child operator $h_3=H_3+V_3$ and its original proper/probe source stay fixed. An auxiliary comparison uses the unchanged intrinsic whole positive $H_2$ matching band, with the complete original penalty remainder included in its source.

For $v=m(T_y)u_0$ and its original regular source $r=m(T_y)r_0$, the reflected massive identity gives

$$
I^*v=D_y^{-1/2}
\bigl(\mathcal P_y^\sharp r-\mathcal F_y^\sharp v\bigr).
$$

The known local source placement and supplied old graph imply $I^*v\in H^1_{q,-1}$ for $1<q<3/2$. No on-shell old-resolvent derivative or extra outer source moment is needed. On the literal comparable neck, the matched positive image therefore satisfies

$$
\boxed{J_{\mathrm o}[L,\chi]II^*m(T_y)u_0
\in\mathcal Y_{4,q},\qquad 1<q<3/2,}
$$

and is compact into source weight one. This is a bound on the supplied actual old solution graph, not a source-only limiting absorption estimate.

The exact continuous-current decomposition retains the remainder $P\tau v-II^*v$, alongside the already controlled genuine fast and original finite-$H_3$ point terms. The remainder still contains the unpenalized child ground space, continuum, higher point branches and literal cutoff differences. No spectral projection is commuted through the physical cutoff or source column.

The [matched-source calculation](../work/su4-matched-source-current-remainder.md) separately tests the stronger coordinate condition $\beta_j=q_j^\sharp\xi$ for every old sibling. Under that additional condition, the independent old residual disappears from the comparison equation, whose left side becomes the original modified product $(K_j-z)\Theta_j$. Both global residuals and the literal source-inclusion and physical extraction defects remain.

The scalar-cut part of the extraction defect produces an ordered physical double-current term. Its fixed-section reflected block is $T_jG_j(z)T_j^*$, retaining both original outer caps. At nonreal $z=E+i\eta$ its imaginary pairing is $\eta\|G_jT_j^*u\|^2$. This shows why a linear squared-partition identity does not by itself erase that reflected term. No sign is assigned to the point-projected, externally padded, or fully assembled source, and no real-energy radiation bound is inferred by dropping $\eta$. The whole retained-current estimate is still open.

## Actual classical continuation

The [full scalar tube argument](../work/bfss-old-source-classical-tube.md) continues the original slow entrance to a fixed sufficiently small amplitude band $[\Delta,17\Delta]$. It keeps the exact fast phase and action, every normal mode and the complete zero bosonic group moment, in the same finite canonical gauge as the old source.

The actual scalar Hamiltonian has the form

$$
H=h_0(I_0+J)+H_4(Z)+R_6(\theta,Z)+J A(\theta,J,Z),
$$

where $A$ has normal weight at least two. On the exact energy surface,

$$
J=\frac{E-E_0-H_4(Z)}{\omega_0}+O(\delta^6)=O(\delta^4).
$$

Thus the allowed $JQ^2$ term contributes at order six and is retained. Using the monotone fast angle as time, the exact normalized slow vector field equals the complete quartic field plus a uniformly bounded $O(\delta^2)$ perturbation, including its rapid phase dependence.

The transverse event comparison is uniform in the fast phase. It gives a projected $C^0$ return error $O(\delta^2)$. The enlarged quartic tube includes its normalized energy direction, with eighty-five stable and three neutral orientation directions. Its actual successive shape displacement obeys

$$
\|v_{j+1}\|\le\tfrac78\|v_j\|+C\delta_j^2,
\qquad 8<\delta_{j+1}/\delta_j<17.
$$

The cumulative perturbation is $O(\Delta^2)$, so a fixed smaller entrance and sufficiently small fixed $\Delta$ stay inside the actual tube until that amplitude band. Total physical time is of order $\delta_{\mathrm{in}}^{-1}$, and the final fast phase is unrestricted.

This is an actual scalar principal-flow continuation; it does not import the old quantum cutoff estimates into the displaced support. Nonzero quantum charge, full Clifford transport, fast-complement output and uniform semiclassical source estimates still need their own treatment. It does not place the source in the separate certified fixed-turn aperture.

The [anchored scalar phase](../work/bfss-old-source-scalar-phase.md) preserves the old entrance phase, including its fast action covector. It adjusts only the transverse slow momentum root, by $O(\delta_{\mathrm{in}}^4)$, rather than changing a tangential fast covector and calling it the same source. The original group-saturated port preserves the complete zero classical moment under this normal correction.

A homotopy to the actual scalar Hamiltonian gives the fixed-endpoint Hamilton–Jacobi variation $\partial_sS_s=-\int D\,dt_s$, with the fast carrier and mixed endpoint terms retained. Each annulus contributes $O(\delta^5)$, so the total phase correction is $O(\Delta^5)$. Its exponential has modulus one; a large quotient $\Delta^5/h$ is not itself norm loss. The accompanying actual displacement of the canonical relation must also be retained.

Along each actual ray the complete Hermitian Clifford transport is unitary. Its remaining matrix term has size $O(\delta^2)$, with integrated norm $O(\Delta)$ over the chain. This compares matrices on the same actual ray, without projecting to an eigenvector or comparing it silently to a different quartic ray. The full tangential quantum evolution, shrinking entrance symbol estimates, fast-action complement and proper source matching remain unproved. The new symbolic record checks only the new energy-root, action and geometric identities.

## Fixed-observation angular incidence

The [static charge construction](../work/binary-static-charge-radiation.md), together with an [explicit outgoing packet](../work/binary-explicit-outgoing-packet.md), closes the previously unevaluated observation radius for the concrete additional type $(15,0,0,0)$.

The accepted compact charge corrections are assembled into a static identification $D$, retaining every cokernel and cutoff source. If $\mathcal R=QD-DS$, $Q^2=H$ and $S^2=K$, a bounded global physical spectral cutoff gives $\mathcal J=\mathcal P D E$ and the exact actual-domain identity

$$
H\mathcal J-\mathcal J K
=Q\mathcal P\mathcal R E+\mathcal P\mathcal R S E.
$$

This controls the Hamiltonian defect from the numerical first-charge residual without requiring an unfiltered second charge or an unknown time-connection coefficient. The global spectral cutoff is used only in that comparison; it does not replace the fixed compact Dirichlet observation.

An explicit compact physical child singlet at radius $2^{120}$ has charge energy below $2^{-222}$. Its even full-child charge filter, an outer degree-$13$ harmonic and the outer Clifford $44$ give the required type. Exact finite-speed child propagation and finite half-integer Bessel formulas yield numerical cone and cutoff tails through three channel-charge factors. No child point projection or free replacement of its Hamiltonian occurs.

With shell radius $r_0=2^{6016}$, the complete Cook and endpoint bounds produce a unit radiation vector $w=Wf$ and a unit compact physical source $g$, both in that type, satisfying

$$
\operatorname{supp}g\subset B_{3r_0}\Subset B_{2^{6019}},
\qquad q_H[g]<1,
\qquad \|w-g\|<2^{-1808}.
$$

The observation $P$ at radius $2^{6019}+2^{14}$ and filter $F(E)=Ee^{-(E-3/4)^2}$ are unchanged. Their actual incidence is

$$
\boxed{\operatorname{Re}\langle w,F(H)Pg\rangle>31/64.}
$$

This supplies a reducing radiation range outside the old contact sector and its finite charge orbit, inside the original observation. If the old radiation projection is confined to $(6,6,6,0)$, adding this orthogonal range lowers the squared Hilbert–Schmidt deficit by more than $(31/64)^2$.

It still gives no upper bound for the aggregate remaining deficit and does not reach the exclusion target $2^{-18030}$. Complete angular, child and observation-multiplicity coverage remains open, as does the original infinite source-graph question.

## Record

This batch adds eleven research notes, one new symbolic source and its record, and two summary updates. The new symbolic calculation verifies only the implicit-energy expansion, anchored normal-root and action signs, and geometric sums used in the scalar-phase argument. It passed. No earlier coefficient, trajectory, numerical collar constant or certificate was rerun.

The authors checked their new artifacts. The root read every new note, the new symbolic source and its record, checked its own second-return derivation and checked the report and changed status scope. Inline math delimiters in two new notes were repaired before publication; the affected scopes were read back. These source checks are not independent mathematical review. The new estimates and deductions await that review.

All delegated work for the batch finished. No other unit's research was used or staged, and no forum or partner communication occurred. The original assertion remains unresolved and the exploration goal remains active.

The main remaining work is now the direct low boundary matching block; complete order-four and higher physical band coefficients; uniform all-output quantum propagation along the actual old-source classical bridge; aggregate fixed-observation radiation coverage; and the unpenalized retained old/global current with its complete extraction and source assembly. None of the new partial inverses, classical continuations or radiation packets is an exact higher-rank normalizable eigenstate.
