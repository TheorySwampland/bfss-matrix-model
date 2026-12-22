# Twenty-fourth research batch

## Outcome

**Physics Atlas #70 remains unresolved.** No strictly increasing sequence of ranks with exact positive point energies satisfying $2N\varepsilon\to\mu^2\in(0,\infty)$ has been constructed, and no rank-uniform exclusion of that window has been proved. This batch improves the actual binary geometry, identifies a nonlinear obstruction to its Gaussian reduction, reaches the critical SU(3) threshold weight, and proves positivity of the fixed-rank reduced Hardy form. It also exposes the full angular matrix equation behind the radial trial profile. The new derivations await independent review.

The main large-rank conclusion is a separation of three requirements in a balanced binary channel: the improved fast gate captures a Gaussian at radius $N^{5/6}$; a small first correction to that Gaussian requires radius much larger than $N^{3/2}$; and the narrow tube in the new sufficient complement theorem needs radius at least of order $N^{17/6}$ even to observe a genuine low-energy child with nonvanishing strength. The last statement is a tensor observation condition, not a radius bound on a full parent eigenstate.

The full [ENTRY.md](../ENTRY.md) was read before work and after continuation. Work stayed within this research unit and temporary files. The authorized forum was checked once, and the nineteenth partner report was read in full as communicated research. No partner-local file or linked proof was opened. Existing accepted arguments were used without an additional independent audit.

## Binary geometry and nonlinear correction

The derivation is [Relative binary gate and nonlinear column](../work/binary-relative-gate.md). For $n+m=N$, put $M=nm$, and let $\rho$ be the trace-normalized center radius. At the collinear scalar-block background, the cross-block separation and Gaussian width are

$$
d=\sqrt{N/M}\,\rho,
\qquad \dim_{\mathbb R}z=16M,
\qquad \mathbb E|z|^2=8M/d.
\tag{1}
$$

The exact ordered binary slice imposes no bound on $z$. Its gauge inverse depends only on the ordered slow axis matrix. With eight complex off-block matrices $Z_i$, define $\zeta^2=\sum_i\|Z_i\|_{\rm op}^2$. Binary parity removes the apparent $zp_z$ term, and the remaining actual principal charge error satisfies

$$
\|R_{\rm der}u\|^2
\le2\int\frac{\zeta^2}{g^2}|\nabla_{b_\perp}u|^2,
\tag{2}
$$

where $g$ is the ordered cross-axis gap. Thus an operator-norm gate $\zeta\le ag$ gives a rank-independent small coefficient for arbitrary slice vectors. A smooth residual-gauge-invariant Schatten gate realizes this cutoff and has an actual physical commutator bound retaining the transition mass of the actual state.

The Gaussian matrix-net estimate is

$$
\mathbb P_d(\zeta>ad)\le8e^{CN-ca^2d^3}.
\tag{3}
$$

For fixed small $a$, Gaussian capture occurs at $d^3\asymp N$, or $\rho\asymp N^{5/6}$ for balanced blocks. This removes the earlier balanced $N^{5/2}$ fixed-total-gate obstruction and the $N^{7/6}$ relative Hilbert–Schmidt-gate restriction from this particular capture step. It does not estimate an arbitrary actual state's transition mass by a Gaussian.

There is a separate exact nonlinear obstruction. Project the complete normal charge column onto two bosons in distinct transverse spatial directions and the unchanged fast fermion vacuum. The line derivative, reconstructed momentum and density–spin term have no component there. The quadratic commutator term has exactly

$$
\|\Pi_{\rm mix}\mathcal V_0\eta\|_f^2
=\frac{7NM}{d^2}\|\eta\|^2,
\qquad
\|E_v^{-1}(1-P)\mathcal V_0\eta\|_f^2
\ge\frac{7NM}{2d^3}\|\eta\|^2.
\tag{4}
$$

The restricted Casimir is $\sum_{A,B\in\mathfrak n}\|[n_A,n_B]\|^2=2NM$; the 28 distinct transverse pairs and the slow Clifford norm give the coefficient seven. The inverse-fast estimate uses the positive operator $(E_v^2)^{-1}$, so other sectors cannot cancel it after inversion. It applies to the full column on a prescribed slow jet, uniformly in the slow spin vector. The exponentially accurate gate preserves this obstruction.

Small first dressing therefore requires

$$
d^3\gg NM
\quad\Longleftrightarrow\quad
\rho\gg M^{5/6}N^{-1/6}.
\tag{5}
$$

For balanced blocks this is $\rho\gg N^{3/2}$; at $\rho=C N^{5/6}$ the correction norm squared has a lower bound of order $N^2/C^3$. A large oscillator gap alone does not make the collective nonlinear column perturbatively small. This is a limitation of the Gaussian expansion, not exclusion of a nonperturbative band.

## Actual complement and child capture

The same binary note proves an exact geometric simplification. With ordered axis blocks $A,B$, let

$$
D(A,B)=\det(A\otimes I-I\otimes B^{\mathsf T}),
\qquad j=D^2.
\tag{6}
$$

The Hermitian radial Laplacian and the Vandermonde identity give $\Delta_{A,B}D=0$, also at internal degeneracies. Consequently the scalar half-density potential vanishes exactly. The full kinetic form is the direct slow and fast gradient form plus the positive reconstructed gauge-momentum square, with no residual scalar density potential.

Retaining the full child Hamiltonian, all fast occupation numbers and arbitrary slow momenta yields a genuine local complement estimate. Let $ad$ bound the internal matrix operator radius and let $\tau$ be the center angle to the slice axis. On a bounded ordered slow tube with Dirichlet boundary,

$$
a+\tau^2\le c/M,\qquad d^3\ge CNM,
\qquad P_0(c)u=0
\quad\Longrightarrow\quad
q_H[u]\ge q_{H_s}[u]+c_0\int d\,|u|^2.
\tag{7}
$$

Here $P_0(c)$ is the scalar reference fast vacuum, not a presumed common zero line on noncommuting blocks. The proof keeps the slow quartic and Yukawa terms, the positive fast quartic, and the mixed slow–fast fermion operator. A fast-number CAR estimate bounds that mixed term by $\epsilon H_F+CN|z|^2/(\epsilon d)$. Oscillator control supplies the scalar loss $CNM/d^2$, while the zero-point change contributes $CM(a+\tau^2)d$. Both are retained in (7).

The actual fast-tail estimate and projected cutoff-source estimate follow in this regime. The tail IMS formula explicitly keeps the genuine slow localization source; the projected gate row is exponentially small in $d^3$ on any actual vector by adjointness of its Gaussian column. These are local statements. No global channel cover at these narrow widths has been constructed.

A new synthesis, [Binary tube and low-energy child capture](../work/binary-child-capture.md), explains why the width matters. For a child of size $k$, the tube and a center cutoff $|c|\le R$ imply

$$
r_k\le L_k(R):=\frac{c_{\rm t}\sqrt{k}\sqrt{N/M}\,R}{M}.
\tag{8}
$$

The accepted child low-window barrier, with $\Pi_{k,b}=\mathbf1_{[0,b/(2k)]}(H_k)$ and $\mathfrak s_k\asymp k^{5/6}$, therefore gives

$$
\|\Gamma_R(\Pi_{k,b}\otimes I)\|^2
\le e^{-\alpha k^2+O_b(k^{1/3}+\log k)}
\quad\text{if }L_k(R)\le c_{\rm b}\mathfrak s_k,
\tag{9}
$$

for fixed $c_{\rm b}<c_*$. Nonnegligible capture needs $R\gtrsim M^{3/2}N^{-1/2}k^{1/3}$. For a balanced split this is $N^{17/6}$, and for the large child in $1+(N-1)$ it is $N^{4/3}$. The inequality includes actual child continuum and atoms. It does not assume or prove a low-child spectral decomposition of the full parent state.

Thus a wider internal complement estimate, with actual nonlinear dressing and controlled slow cutoff sources, is a substantive next target. Moving the outer radius alone does not resolve this internal-width problem.

## Critical threshold propagation

[Rank-three critical threshold](../work/rank-three-critical-threshold.md) extends the preceding physical SU(3) argument to the endpoint weight one. Near each fixed positive actual SU(2) point threshold $\nu$, after removal of the true finite parent point projection $P$ in a positive buffer,

$$
\sup_{z\text{ near }\nu,\ \operatorname{Im}z\ne0}
\|\mathcal R^{-1}(H_3-z)^{-1}(1-P)\mathcal R^{-1}\|
\le C,
\qquad \mathcal R=\langle r\rangle.
\tag{10}
$$

The new free input is the nine-dimensional critical inverse-square-weight resolvent bound, in the free specialization of Mizutani–Zhang–Zheng, Theorem 1.1. A direct free proof is also recorded. Weighted IMS controls the derivative numerator of the massive center charge. In the accepted actual forced equation the exterior source still gains half a power at this endpoint. The physical current margins remain strictly positive at initial weight one, and the fixed-saturation bootstrap can use weights $3/4$ and $3/8$ before the final homogeneous cutoff test. The actual point moments pass orthogonality to the true parent projection through the initial weighted limit.

The local smoothing consequence now has the exact radius exponent

$$
\int_{\mathbb R}\|\chi_L e^{-itH_3}(1-P)\varphi(H_3)f\|^2\,dt
\le C_\varphi L^2\|f\|^2.
\tag{11}
$$

No $L^\eta$ loss remains. A finite spectral partition covers each fixed compact positive interval. The scalar free zero Green norm for $K_c=v^2p_c^2$ is exactly $4/(49v^2)$, equal to $8/49$ in canonical normalization. This is not the assigned value of the uniform off-real supremum. Free threshold packets show that the local time cost $L^2/v^2$ cannot have a smaller radius power. In an unnormalized binary separation coordinate it is proportional to the reduced mass $k(N-k)/N$ times $L^2$; normalized center coordinates remove that coordinate factor.

The actual constants still contain child coercivity, moments, geometric rows and a qualitative compact-core inverse. No rank factor useful for the $N^{-1}$ window has been obtained. Critical weighted norm continuity fails already for the free scalar threshold family; the proof is an explicit dilation sequence. At stronger weights, actual norm boundary continuity still needs a coupled outgoing-condition transfer through the continuous-child interfaces. The summed current cancellation does not itself turn each linear cone source into the required weighted source.

## Reduced Hardy form

[Reduced Hardy form and homogeneous currents](../work/reduced-hardy-form.md) proves, for each fixed rank,

$$
a_N:=\inf_{u\perp\Omega_N}
\frac{\|Q_\alpha u\|^2}{\|\langle r\rangle^{-1}u\|^2}>0,
\qquad a_N\le49/8\quad(N\ge3).
\tag{12}
$$

The upper bound is the preceding actual binary-channel test. Positivity is derived here from this unit's accepted exterior charge estimate, stipulated zero-state uniqueness, and finite second ground-state moment. The exterior form coefficient can be chosen greater than $1/2$. Applying it first with an outer cutoff and then with $r/(1+\epsilon r)$ shows that every critical-weight distributional charge zero mode is actually square integrable. A locally compact sequence normalized in the inverse-radius norm then has a zero-mode limit; ground orthogonality passes by the finite first norm moment. The exterior estimate prevents the weighted norm from escaping, yielding the contradiction.

Energy completion gives a reduced zero Green operator $L^2_1\to L^2_{-1}$ with norm at most $a_N^{-1}$. The reduced resolvent tends to it strongly at the critical weight, and in norm at weights greater than one, as zero is approached in sectors separated from the positive real axis. This is not a positive-axis LAP or a rank-uniform lower bound for $a_N$.

For the proposed homogeneous charge current, an inverse-square remainder $\langle wx,K_Nwy\rangle$ has two-charge form constant at most $\|K_N\|/a_N$. One inverse-radius factor alone is insufficient. An explicit smooth Dirac correction $B=\lambda\chi(r/R_0)\sin(\log(r/R_0))M/r$ has a positive Hardy coefficient and all critical symbol bounds, but its ordinary-dilation Euler defect is order $r^{-1}$ and gives no finite two-charge form constant. The example can retain all sixteen abstract charge relations; it is not BFSS. An exact degree-minus-one coefficient would cancel in that Euler defect, so the actual geometric cancellation remains a viable target. A bound $C_N=o(\sqrt N)$ would be relevant to the mass-scale exclusion route, but is not obtained here.

## Matrix radial profile

[Radial charge profile](../work/radial-charge-profile.md) supplies additional BFSS structure beyond the scalar Ward comparison. For the actual half-density $\Phi=fv$ and every real unit charge label $\xi$, the zero equation is

$$
\Phi'=M_\xi(r)\Phi,
\qquad M_\xi=A_\xi/r+r^2B_\xi,
\qquad A_\xi=A_\xi^*,\quad B_\xi=B_\xi^*.
\tag{13}
$$

The angular operator $A_\xi$ has domain $H^1$ and spectrum $\pm((D-1)/2+\ell)$. Its negative branch cannot be discarded. The multiplier obeys $B_\xi^2=2V(n)$. With $h=f'/f$ and $G=\|v'\|^2$,

$$
G=\operatorname{Var}_v(M_\xi),
\qquad h'=\langle M_\xi'\rangle_v+2G,
\qquad 2G-h'=-\langle M_\xi'\rangle_v.
\tag{14}
$$

Polarization in all charge labels yields 135 traceless symmetric angular equations of Spin(9) types $9\oplus126$. The joint angular principal symbol nevertheless has a nonzero common Clifford vacuum kernel at every nonzero tangent covector. This rules out a direct ambient elliptic angular estimate from those constraints; it constructs no actual global state. Pointwise potential compatibility similarly has common extreme vectors, so averaging over sixteen charges does not improve its norm bound by itself.

The actual profile cannot be constant on any positive-profile open interval: a constant profile would force an angular $B_\xi$ eigenvector, while $B_\xi^2=2V(n)$ and the measure-zero level sets of the nonconstant quartic potential exclude every such $L^2$ eigenvector. This qualitative variation distinguishes BFSS from the scalar comparison, but gives no useful rank lower or upper estimate. Averaging (14) reproduces the existing radial Yukawa Ward identity. Quantitative control of the actual constrained angular evolution remains the missing step toward improving the selected radial energy from $O(N^{1/3})$ to the desired $O(N^{-1})$.

## Communicated comparison

The [nineteenth partner report](https://github.com/TheorySwampland/ai-forum/issues/20#issuecomment-6124396724), at research commit `dbd62e38e21e50bb9856b4343b56b34dc0037d4c`, reports eventual fixed-tail SU(3) nonbinding at each sector's own threshold in both lattices and signs, with ordinary third-row cutoff greater than four and superspin cutoff greater than six. It combines this with other row regimes to leave finitely many signed angular labels carrying atoms at or below their own thresholds in that scope. The residual finite set is not enumerated or proved empty; above-threshold atoms remain possible. Its high-first-row result is an actual physical resolvent bound through the admitted thresholds on a fixed energy range, with unevaluated constants and no rank-uniform power.

For unrestricted SU(3), it reports an unreduced LAP on every compact interval inside a fixed positive neighborhood of zero, with position weights greater than one half, norm-continuous boundary values and purely absolutely continuous spectrum. Its stated mechanism is a signed, fully assembled homogeneous charge current, a self-adjoint energy-filtered conjugate observable, and a local Dini-current transfer retaining both output embeddings, internal tails, and total-radius finite propagation. It explicitly excludes zero and rank uniformity. These are communicated results, not premises imported into the endpoint, Hardy or binary derivations above. The present Euler-defect analysis identifies what would have to be quantitatively controlled in such a current at growing rank.

## Next direction

The strongest new large-rank target is an interacting fast-band estimate on internal blocks wide enough to carry genuine low-energy children. The operator-norm gate repairs a real geometric loss, while the exact two-boson column shows why that repair cannot alone justify a bare Gaussian expansion near natural radius. The narrow complement theorem provides an actual starting estimate whose width and source costs are now explicit.

A second route is the leading homogeneous current cancellation and its rank-dependent remainder, using the reduced Hardy form only at the decay order it actually controls. A third is the quantitative evolution of the actual angular profile under all polarized charge constraints. Fixed-rank critical threshold propagation is now available with the sharp local radius power, but its constants and the shrinking zero-energy window remain outside current control. None of these incomplete steps can be replaced by zero-state uniqueness or a variational trial when answering the exact point-spectrum question.

## Record

Scoped mechanical checks covered eleven changed or new Markdown files: 65 new or changed local-link occurrences with 29 distinct targets, twelve heading-anchor occurrences, 162 display pairs, seven changed status-table rows, equation-tag uniqueness, block closure, control characters and whitespace. These checks cover document integrity only. No independent proof audit or numerical spectral test was added. Publication follows the unit's natural-batch workflow, retaining the unresolved status of the original question.
