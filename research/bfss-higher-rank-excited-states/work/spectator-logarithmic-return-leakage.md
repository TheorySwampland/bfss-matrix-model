# Spectator logarithmic return leakage

Date: 2026-10-20. Batch: 065. Status: a quantitative many-return loss theorem for an actual full-fiber first-\(c\)-return compression, obtained from the inherited logarithmic positive commutator and its actual section flux. This is not a global exterior return theorem or a determination of the real approximate spectrum. New results await independent review. The unit [ENTRY](../ENTRY.md) was read fully. No unchanged coefficient, certificate, or proof is rerun.

The inputs are the [occupied-region positive commutator](spectator-occupied-region-quantum-tube.md), [actual full-fiber thin return](spectator-thin-section-quantum-return.md), and the new [return flux balance](spectator-return-flux-balance.md). The [thin-channel action estimate](spectator-thin-channel-action.md) supplies actual scalar trajectories which make the relevant number of crossings; it is not used to discard the other normal directions.

## Result

Fix one compact positive-energy occupied region strictly inside the certified open set. Retain

$$
P_{h,\zeta}
=\tfrac12(hD)^{\mathsf T}G(hD)+\mathcal V_4
+h\bigl(F_1(s)+F_r(b)\bigr)-\zeta h^{4/3},
\qquad \zeta\in\mathbb R,
\tag{1}
$$

on its actual minimal domain, with all 45 configuration variables and the complete Clifford and intertwiner fiber.

Use the common positive-crossing section

$$
\Sigma^+=\{v=0,\quad p_v<0,\quad p=0\},
\tag{2}
$$

where \(c=\sqrt\mu\,v e+c_\perp\) in the tetrahedral frame. Its full trace space has 44 configuration variables. Near the thin tetrahedral family, retain a compact rescaled section patch with

$$
c_1r\le |p_v|\le c_2r,\qquad
|y_N|\le C_1r,
\qquad y_N=(b,p_b,c,p_c).
\tag{3}
$$

The patch is small enough that every retained input ray has a finite first positive return, with

$$
0<\tau_-\le\tau\le\tau_+<\infty,
\tag{4}
$$

and its whole flight lies inside an enlarged full-normal tube \(|y_N|\le C_2r\) over the certified occupied region. This is a condition on every input retained by the cutoff, not only on rays whose endpoints survive the final cutoff. The batch-064 uniform return construction supplies such patches, including nonzero perpendicular phase variables.

Put

$$
r=\epsilon h^{1/6},\qquad
\vartheta=h/r^2,\qquad
L=\log(K_0^2r^2/h),
\tag{5}
$$

with fixed \(\epsilon>0\) sufficiently small for the enlarged positivity tube. Let \(U_{h,r}\) be the actual full-fiber flux-normalized first return, and let \(E_{h,r}\) be a smooth retained-section contraction. The compression is

$$
M_{h,r}=E_{h,r}U_{h,r}E_{h,r}.
\tag{6}
$$

The cutoff includes its normal, \(p_v\)-window, occupied-support, and local-return-branch conditions. These losses are retained explicitly below.

There are constants \(C,c>0\), independent of \(h\), such that

$$
\boxed{
\sum_{j=0}^{N-1}\|M_{h,r}^{\,j}a\|^2
\le CL\|a\|^2
\quad\text{for every }N\ge1,
}
\tag{7}
$$

after an \(O(\vartheta^\infty)\) contraction normalization. Consequently, for \(N_h=\lceil CL\rceil\) with a sufficiently large fixed constant,

$$
\|M_{h,r}^{\,N_h}\|\le\frac1{\sqrt2}.
\tag{8}
$$

Without that harmless normalization, the actual microlocal compression satisfies, for all sufficiently small \(h\),

$$
\|M_{h,r}^{\,N_h}\|\le\frac34,
\qquad
\|(I-M_{h,r})^{-1}\|\le CL.
\tag{9}
$$

The normalization changes the map by an arbitrarily high power of \(\vartheta\), so it has no effect at the \(h^{4/3}\) residual scale.

Thus a fixed proportion of retained section norm is lost after \(O(\log(1/h))\) actual returns. This coexists with the batch-064 one-step lower bound \(\|M_{h,r}\|\ge1-o(1)\) on a plateau containing a returned packet.

The map (6) is the full first positive \(c\)-return on its specified branch. It is neither the narrow radial annular map nor the selected perpendicular outgoing-to-incoming map. Its cutoff loss cannot be renamed global escape.

## Actual branch and positivity region

The [thin-channel action theorem](spectator-thin-channel-action.md) proves that the exact tetrahedral scalar channel remains of size \(r\) for time \(cr^{-2}\), with positive crossings separated by uniformly bounded times. It therefore contains \(\asymp\log(1/h)\) genuine crossings at (5). This confirms that the many-return problem is dynamically populated; the theorem is not merely a statement about an empty chain.

The full return operator retains the other six spin-three coordinates, all thirty perpendicular coordinates, and their momenta. A nearby ray that fails to remain in the selected local return domain is rejected by the corresponding cutoff. No stability of all those complementary modes is assumed.

Let \(A=A_{h,r}\) be the bounded self-adjoint logarithmic escape observable inherited from the occupied tube construction. Cap it outside a slightly larger selected-normal region, and take the occupied support inside the region of the established certificate. The canonical construction leaves \((c,p_c)\) unchanged, so \(A\) acts in the occupied and perpendicular variables and is tangential to the section (2).

The enlarged tube constant \(C_2\) is fixed before choosing \(\epsilon\). On the whole retained flight region, the accepted calculation gives

$$
\frac ih[P_{h,\zeta},A]
\ge \frac{c_0}{L}I-\rho_h I
\tag{10}
$$

as a properly localized bounded quadratic form, with

$$
L\rho_h\longrightarrow0.
\tag{11}
$$

The normal quartic heat error is \(C(C_2r)^3/(\sqrt h\,L)\). It is absorbed into \(c_0/L\) by the fixed small choice of \(\epsilon\). The remaining occupied, cutoff, Clifford, and canonical-transfer errors are bounded by the accepted expressions

$$
C\left(
r^2+\frac hr+\frac{h^2}{r^3}
+h+\frac{\sqrt h}{L}
\right)
$$

and arbitrarily small microlocal tails. Each is \(o(1/L)\) at (5). A strict interior is used for (10); normal and occupied transitions outside it are not asserted to have a positive commutator.

The actual quartic Hamiltonian remains in the return operator. No comparison with its quadratic propagator is made. Such a comparison would cost \(Tr^4/h\), which diverges at this radius even for fixed positive \(T\).

## One compatible section observable

An arbitrary endpoint quantization of the classical logarithm would not give the exact weighted flux. The section observable is instead defined from the actual local Poisson operator.

Let \(K_D\) be the local Dirichlet Poisson operator on (2), normalized by \(\operatorname{tr}K_D=I\). Set

$$
\mathcal N=-\operatorname{tr}(hD_vK_D),\qquad
\mathcal G=\frac{\mathcal N+\mathcal N^*}{2},\qquad
\Lambda=\mathcal G^{1/2}.
\tag{12}
$$

On the branch (3), \(\mathcal G\ge cr\) microlocally. The flux-normalized Poisson operator is \(K=K_D\Lambda^{-1}\). Define the same self-adjoint section observable at every crossing by

$$
A_\Sigma
=\Lambda^{-1}
\frac{A\mathcal N+\mathcal N^*A}{2}
\Lambda^{-1}.
\tag{13}
$$

All these operators act on the full 44-variable section space and the inherited fiber. Formula (13) is the symmetrized \(A\)-weighted Green current. It does not introduce a boundary condition on the minimal operator.

The uniform rescaling of batch 064 scales all occupied momenta by \(r^2\), leaves occupied positions fixed, and scales all 37 normal pairs by \(r\). Its semiclassical parameter is \(\vartheta=h/r^2\). In that calculus,

$$
\|A_\Sigma\|\le C_A,\qquad
A_\Sigma=A|_\Sigma+
O\!\left(\frac{\sqrt\vartheta}{L}+\vartheta\right).
\tag{14}
$$

The physical factor \(|p_v|^{1/2}\asymp r^{1/2}\) has already been included in \(\Lambda\). No \(p_v^{-1}\) loss remains in the normalized estimate.

For any fixed smooth retained-section cutoff \(E\), and its smooth complementary cutoff \(F\), the same heat calculus gives

$$
\|[E,A_\Sigma]\|+\|[F,A_\Sigma]\|
\le C\left(\frac{\sqrt\vartheta}{L}+\vartheta\right)
=o(1/L).
\tag{15}
$$

The definition (13), including compatible endpoint charts and fiber transport, is used throughout the iteration. Independent choices of endpoint observables are not substituted.

## Weighted return identity

For a homogeneous local solution, the actual weighted Green identity is

$$
U_{h,r}^*A_\Sigma U_{h,r}-A_\Sigma
=K_{\rm flight}^*
\left(\frac ih[P_{h,\zeta},A]\right)
K_{\rm flight}
+O(\vartheta^N)
\tag{16}
$$

on the retained input patch, for any fixed \(N\). The flight Poisson operator includes its finite interval and the full matrix transport. Its norm is tied to the physical flight time:

$$
K_{\rm flight}^*K_{\rm flight}
=\operatorname{Op}(\tau)+O(\vartheta),
\qquad
\tau_-\le\tau\le\tau_+.
\tag{17}
$$

Equations (10)–(17) give

$$
E(U^*A_\Sigma U-A_\Sigma)E
\ge\gamma_hE^2-\epsilon_hI,
\qquad
\gamma_h=\frac{c\tau_-}{L},
\qquad
\epsilon_h=o(1/L).
\tag{18}
$$

This is the positive commutator translated into actual weighted section flux. Its right side is not a generic unweighted collar mass.

For inhomogeneous solutions the same calculation adds the actual source pairing. With proper compact-phase localization, its absolute value is at most

$$
\frac{C}{h}\|P_{h,\zeta}u\|_{\rm flight}
\|u\|_{\rm flight}.
\tag{19}
$$

It is defined on the actual minimal domain by the bounded graph form. An ordinary pointwise section trace for every minimal-domain vector is not required.

## Exact cutoff loss

Choose smooth self-adjoint operators

$$
E=\cos\Theta,\qquad F=\sin\Theta,
\qquad E^2+F^2=I.
\tag{20}
$$

Their principal symbols are the retained and complementary section masks. The exact identity

$$
EA_\Sigma E+FA_\Sigma F-A_\Sigma
=-\frac12\left(
[E,[E,A_\Sigma]]+[F,[F,A_\Sigma]]
\right)
\tag{21}
$$

has norm \(\delta_h=o(1/L)\) by (15).

For the moment write the microlocally unitary \(U\) as exactly unitary; its \(O(\vartheta^N)\) defects are included afterward. The one-step norm defect of \(M=EUE\) is

$$
D:=I-M^*M
=F^2+EU^*F^2UE.
\tag{22}
$$

Thus

$$
\langle a,Da\rangle
=\|Fa\|^2+\|FUEa\|^2.
\tag{23}
$$

These are the actual input and output cutoff losses. Using (21) at the two endpoints and (18) in the interior gives

$$
\boxed{
M^*A_\Sigma M-A_\Sigma
\ge
\gamma_h I-(C_A+\gamma_h)D
-(\epsilon_h+2\delta_h)I.
}
\tag{24}
$$

The loss is linear in the lost squared norm. Estimating arbitrary projection cross terms by Cauchy–Schwarz alone would give a square-root loss and would not give the logarithmic iteration count.

The microlocal unitarity defects of the actual return are \(O(\vartheta^N)\) for arbitrary \(N\). They are \(o(1/L)\) in (24). A multiplication of \(M\) by \(1+O(\vartheta^N)\) makes it an exact contraction if desired. This is a normalization of a local return parametrix, not a self-adjoint extension of the full normal operator.

If the retained mask is implemented by several cutoffs, apply (21) at each one. The defect is then the exact sum of their propagated squared complementary norms. This retains separate labels for the normal-radius, normal-direction, \(p_v\)-window, occupied-support, and return-branch masks.

## Logarithmic iteration

Let \(a_j=M^ja\), using the contraction normalization. Sum (24) for \(0\le j<N\). The left side telescopes, and (22) gives

$$
\sum_{j=0}^{N-1}\langle a_j,Da_j\rangle
=\|a\|^2-\|a_N\|^2.
\tag{25}
$$

Since \(\|A_\Sigma\|\le C_A\),

$$
\left(\gamma_h-\epsilon_h-2\delta_h\right)
\sum_{j=0}^{N-1}\|a_j\|^2
\le(2C_A+\gamma_h)\|a\|^2.
\tag{26}
$$

This proves (7). Monotonicity of \(\|a_j\|\) yields

$$
\|M^Na\|^2\le\frac{CL}{N}\|a\|^2.
\tag{27}
$$

Choosing \(N_h\) sufficiently large proves (8), and at least half the normalized input squared norm appears in the cumulative defect (25).

Only a one-step semiclassical construction is iterated. Its errors are summed as bounded-operator errors over \(O(L)\) steps. No long-time Egorov theorem, no approximation of the iterated classical map by a quadratic map, and no uniform stability of all complementary modes is used.

The actual map differs by \(O(\vartheta^N)\) per step from its contraction normalization. Since \(L\vartheta^N\to0\), the bound \(3/4\) in (9) follows after enlarging the fixed iteration constant if necessary. The inverse follows from

$$
(I-M)^{-1}
=(I+M+\cdots+M^{N_h-1})(I-M^{N_h})^{-1}.
\tag{28}
$$

## What is lost

The positive defect in (22) includes every mask used to define the retained return problem. Depending on the chosen implementation, it can record departure from the normal radius window, departure from its normal-direction patch, failure of the \(p_v\)-window, leaving the chosen first-return branch, or reaching an occupied-support transition.

The last two are not automatically physical escape to normal infinity. Normal-direction or branch departure may feed a different actual return branch. The normal-radius part reaches only the specified enlarged tube; it is not a statement about an arbitrarily larger radial factor.

Accordingly (7)–(9) prove that a full quantum state cannot keep its flux norm indefinitely while following only this retained sequence of thin \(c\)-returns. They do not prove that all flux from the original logarithmic tube belongs to that sequence. The new [selected boundary refinement](spectator-selected-boundary-flux.md) keeps the distinction: selected faces carry logarithmically weighted directed flux, whereas complementary-normal faces can still contribute with their own weights.

## Actual matching equation

The finite-time Poisson construction also gives a source operator \(G_{\rm ret}\), with

$$
\|G_{\rm ret}f\|\le\frac Ch\|f\|_{\rm flight}.
\tag{29}
$$

For a localized actual minimal-domain vector, the retained positive-section data satisfy

$$
a=M_{h,r}a+G_{\rm ret}P_{h,\zeta}u+d_{\rm other}.
\tag{30}
$$

Here \(d_{\rm other}\) is the actual unretained incoming trace and cutoff mismatch. It includes data arriving from another normal direction or return branch, and retained section regions not reached by the chosen branch. For example, if full input and output traces obey \(b_1=Ub_0+g\), then \(a_j=Eb_j\) satisfy the exact identity

$$
a_1-(EUE)a_0=EUF^2b_0+Eg.
\tag{30a}
$$

The first term cannot be deleted. After the compatible common-section identification, it is part of \(d_{\rm other}\) in (30). Neither formula imposes a vanishing trace as a boundary condition.

The inverse bound gives

$$
\|a\|
\le CL\left(
\frac1h\|P_{h,\zeta}u\|_{\rm flight}
+\|d_{\rm other}\|
\right).
\tag{31}
$$

Let \(u_{\rm ret}=K_{\rm flight}a+E_{\rm flight}P_{h,\zeta}u\) denote the corresponding retained Poisson component, with the finite-time source operator \(E_{\rm flight}\). Reconstruction gives

$$
\|u_{\rm ret}\|
\le
\frac{CL}{h}\|P_{h,\zeta}u\|_{\rm flight}
+CL\|d_{\rm other}\|,
\tag{32}
$$

up to the stated proper localization errors. This is not a bound for a discarded incoming component merely because it occupies the same configuration region. These estimates use the full actual source and trace spaces.

If a separate argument makes \(d_{\rm other}=o(1/L)\) and places positive unit-scale mass in \(u_{\rm ret}\), (32) forces an \(h/L\) residual floor. Such a result would exclude the target \(o(h^{4/3})\) residual there. The present theorem instead shows explicitly what incoming data would be needed to evade that floor.

## Remaining target

The new [classical positive-cone argument](spectator-selected-return-cone.md) and the batch-064 selected \(U\)-to-\(S\) separation are consistent with this quantum leakage: while the full trajectory stays in the certified small tube, a selected unstable component does not become a selected stable incoming component merely by making more spin-three returns.

The missing step remains the complete exterior matching. One must control \(d_{\rm other}\), identify which pieces of the logarithmic tube flux enter which actual return maps, and follow the leakage beyond the retained branch. Neither the scalar long residence nor the operator-norm contraction above settles whether the complete minimal normal operator has a real approximate spectral point.
