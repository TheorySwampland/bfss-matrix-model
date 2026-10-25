# Batch 107

Date: 2026-10-25. The unit [entry](../ENTRY.md) was reread in full. The preceding batch was classified as substantive progress. The objective remains to determine whether the positive point spectrum is unbounded at every fixed rank $N\ge3$. **The assertion is unresolved.** No positive eigenvalue at a new rank or complete high-energy exclusion is established.

This batch connects the actual binary radiation channels to arbitrary parent spectral data. It gives an operator aperture, a threshold-resolved stationary extraction and a stronger fixed-map ground-channel tail. The ground-tail matching question now has an exact finite boundary criterion. Separate admission results show both that the central weak source is substantial and that the continuous-current counterfamily cannot enter the original global problem at bounded cost.

## Uniform radiation aperture

The [point spectrum aperture](../work/binary-point-spectrum-aperture.md) upgrades the preceding packet theorem to an operator norm on every coefficient input. Let $\mathcal I_R$ be either actual exterior binary column, with full source exponent $\gamma>5$, and let $\eta_R(C)=\eta(C/R)$ be supported in a fixed annulus $8R<|C|<BR$. Put

$$
v_R=R^{-\kappa},\qquad 0<\kappa<1,\qquad
b_R(p)=\theta_{\rm hi}(p)
\bigl(1-\theta_{\rm lo}(p/v_R)\bigr),
$$

where the upper cap is fixed and the lower switch equals one near zero. Then

$$
\boxed{
\|P_{\rm sing}(H_{\rm phys})\mathcal I_R\eta_Rb_R(p_C)\|
\le C_\kappa R^{-2},
}
$$

where $P_{\rm sing}=1-P_{\rm ac}$ includes the entire point and singular continuous subspaces. Equivalently,

$$
\|b_R(p_C)^*\eta_R^*\widetilde{\mathcal I_R^*}
P_{\rm sing}(H_{\rm phys})\|\le C_\kappa R^{-2}.
$$

The adjoint coefficient is extended by zero from its exterior domain. This estimate is uniform over the whole parent singular spectral subspace; no center regularity of an extracted eigenvector is presumed.

For one escaping product $a(C/R)b(p)c(C/R)$, the complete initial weighted Sobolev norm is uniformly bounded as an operator on $L^2$. Its exact free kernel has a phase derivative bounded below by $c(R+tv_R)$. Integration in momentum gives an inner-return time integral bounded by

$$
C_NR^{10-N}v_R^{-N-1}
=C_NR^{10+\kappa-N(1-\kappa)},
$$

which is arbitrarily small after a fixed sufficiently large $N$ is chosen. The full finite potential contributes the previously proved $O(R^{-1})$ weighted derivative time integral, paying the complete inner current at order $R^{-2}$.

A finite product cover uses both time signs. For every position and nonzero momentum, one can choose the sign and a unit direction whose projections on both are at least their norms divided by $\sqrt2$. Thus tangential momenta are included. A finite right-position Taylor expansion pays the actual cutoff order, with coefficients $(Rv_R)^{-|\alpha|}$ and a rapidly decreasing remainder. No first-order interchange of position and momentum is hidden in the result.

The endpoint $\kappa=1$, the region above the fixed upper momentum cap, omitted child windows and the full physical complement remain. These are the actual family $\mathcal I_R$; no weighted conclusion for one fixed map follows without a separate argument.

## Stationary energy and threshold

The [stationary channel extraction](../work/binary-stationary-channel-extraction.md) uses the full normalized coefficient

$$
f_R=I_R^*\psi=N Z^*\mathcal U_R\mathcal J_R^*\psi,
\qquad
D_R=H_{\rm phys}I_R-I_Rh_R.
$$

For arbitrary $\psi\in D(H_{\rm phys})$ and real $\lambda$, its actual weak equation is

$$
\boxed{
(h_R-\lambda)f_R
=I_R^*(H_{\rm phys}-\lambda)\psi-D_R^*\psi.
}
$$

The full physical adjoint defect is retained. A fixed smooth momentum cap after an actual annular cutoff turns it into an $L^2$ source of size $R^{-\gamma}$. The literal annular current is handled distributionally, without taking a derivative of $f_R$. For $u_R=\theta(p_C)\eta_Rf_R$,

$$
\|(T_C+E_W-\lambda)u_R\|
\le\|(H_{\rm phys}-\lambda)\psi\|+CR^{-1}\|\psi\|.
$$

This gives the actual finite-window energy shell. Away from the child thresholds, a right-quantized local inverse keeps the entire noncommuting matrix $a_RM_W$ and makes the low-momentum extraction $O(R^{-\gamma})$. Its adjoint has literal annular support, so the physical source-domain bound applies. At an exact threshold the complementary block retains its $R^{-5}$ coupling from the full threshold block.

Combining this stationary inverse with the uniform radiation aperture, for every actual parent eigenvector at $\lambda$ and any fixed compact center momentum cap,

$$
\boxed{
\|u_R-\theta_{\rm lo}(p_C/R^{-\beta})P_\lambda u_R\|
\le C_\beta R^{-2}\|\psi\|,
\qquad 0<\beta<1.
}
$$

Here $P_\lambda$ is the entire retained child eigenspace at energy $\lambda$, or zero if that energy is not a child threshold. This identifies the remaining threshold block rather than declaring the finite window invariant under the force.

The [threshold momentum extraction](../work/binary-threshold-momentum-extraction.md) independently describes the unresolved scale. After smoothing a larger actual extraction and retaining two padding gaps, the full threshold equation has local kinetic source $O(R^{-5})$. Caccioppoli and an exact double commutator give

$$
\|T_C\theta(p_C)\eta_RP_\lambda f_R\|
\le CR^{-2}\|\psi\|.
$$

Thus the output above momentum $v$ is at most $C(Rv)^{-2}\|\psi\|$, while compact annular support bounds its very-low-momentum part by $C(Rv)^{9/2}\|\psi\|$. These bounds leave the inverse-radius scale. On a smaller annulus the larger smoothed coefficient has a harmonic replacement with the same two boundary traces, with errors $O(R^{-3})$ in norm and $O(R^{-4})$ in gradient. No angular harmonic, decay branch or core matching condition is selected.

## Fixed ground-channel tail

The [stationary ground extraction](../work/binary-stationary-ground-extraction.md) fixes one actual column $I=I_{R_*}$, one cutoff exponent $8/9<\alpha<1$ and its finite reference $h=T_C+a_{R_*}G\mathcal MG$. For a positive-energy parent eigenvector $\Psi$, a smooth compact spectral filter $\phi(h)$ equal to one near its energy, and every fixed derivative order $n$, it proves

$$
\boxed{
\sum_{|\eta|\le n}\|\langle C\rangle^t
p_C^\eta\phi(h)I^*\Psi\|<\infty,
\qquad t<\frac52+\frac92\alpha.
}
$$

The concrete column $\alpha=17/18$ gives every $t<27/4$. Any requested $t<7$ is available by choosing $\alpha$ first, then fixing the resulting map. No limiting common map as $\alpha\uparrow1$ is assumed.

The stronger weight uses the actual full parent moment $\|\langle X\rangle^b\Psi\|<\infty$, $b<5/2$. The complete physical source has a target-weight factorization

$$
\|\langle X\rangle^{-b}(H_{\rm phys}I-Ih)u\|
\le C\sum_{|\eta|\le J}
\|\langle C\rangle^{-\gamma-b}p_C^\eta u\|.
$$

Its proof retains the exact nonlocal Gram tails by weighted operator conjugation, rather than assigning them compact support. The adjoint forcing therefore belongs to a concrete weighted negative Sobolev class of weight $\gamma+b$. Actual spectral smoothing by $\phi(h)$ converts it to weighted $L^2$, and pays both the inner current and the filter/cutoff commutator. The complete complementary vector remains in that forcing.

The [positive-energy division theorem](../work/binary-center-positive-division.md) supplies the remaining stationary step. For a given $L^2$ solution of $(h-E)v=f$, with $E>0$ and $f\in L^2_s$, $1\le s<8$, it proves $v\in L^2_{s-1}$. The exact free-shell numerator is $f-Vv$; its trace vanishes because the solution is square-integrable. A Hilbert-valued normal Hardy division loses exactly one weight, including a valid endpoint when the source endpoint is given. Two applications pay the full $r^{-5}$ matrix potential.

The quantitative ground conclusion has weight $t\le\gamma+b-1$ and right side $C\|\langle X\rangle^b\Psi\|$. It also transfers to the actual uncorrected normalized proper ground preparation in the same fast frame: the weighted adjoint difference has every additional exponent below $19/4$. This is not an uncut child-ground projection.

No improvement for the entire parent eigenvector, its complete complement or its unfiltered high center-frequency coefficient follows. The shell trace condition remains a constraint on the full correlated forcing.

## Compact-core matching matrix

The [charge Cauchy identity](../work/su2-charge-cauchy-matching.md) works on a smooth physical interface in the unreduced Cartesian space. For the two outward normals, the tangential charge operators satisfy

$$
\mathcal B_\alpha(n)=ic_\alpha(n)Q_{\alpha,\Sigma},
\qquad \mathcal B_\alpha(-n)=-\mathcal B_\alpha(n).
$$

The gauge-normal and ambient curvature terms are retained. For actual zero Poisson maps $P_i,P_e$, the summed Schrödinger Dirichlet-to-Neumann map has the exact form identity

$$
\boxed{
M=N_i+N_e=C_i^*C_i+C_e^*C_e,
\qquad
C_jb=\tfrac14(Q_1P_jb,\ldots,Q_{16}P_jb).
}
$$

The identity holds from $H^{1/2}$ to $H^{-1/2}$ and does not assign a classical charge trace to rough data. Neither individual Schrödinger map is declared positive. For a trace of an exact exterior common-charge field, the quadratic form of $M$ is precisely the interior charge energy. It vanishes exactly when that field extends to a global ground vector.

The [ground tail boundary matrix](../work/su2-ground-tail-boundary-matrix.md) makes the remaining incidence finite. The actual growing Dirichlet exterior solution supplies a smooth conormal $\nu_+$ and tail row

$$
\ell(b)=\frac2{11}\langle\nu_+,b\rangle.
$$

The global ground space is identified with $\ker M$, and its zero-tail space with $\ker(M+\ell^*\ell)$. Write $M=\Lambda+K_0$, where $\Lambda=(1-\Delta_\Sigma)^{1/2}$ and $K_0$ is bounded. A cutoff $\mu>\|K_0\|+1$ makes the complete high block $D$ strictly positive. Its exact inverse gives the finite Schur matrix $S$, reconstruction $\mathfrak R$ and row $\lambda=\ell\mathfrak R$.

The augmented finite matrix is exactly

$$
\boxed{
S_{\rm aug}=S+\frac{\lambda^*\lambda}{1+c},
\qquad c=\ell_H D^{-1}\ell_H^*\ge0.
}
$$

Tail-map injectivity is equivalent to $S_{\rm aug}>0$, while nonzero tail incidence is equivalent to $\lambda|_{\ker S}\ne0$. With the actual physical ground Gram $G_K$ on $K=\ker S$,

$$
\|GT\|^2=\frac{121}{4}\lambda_KG_K^{-1}\lambda_K^*.
$$

The full high-boundary inverse and full Poisson maps remain. No matrix entry or kernel has been evaluated, and positivity alone does not settle these tests. This is a concrete compact-core target, not another exterior uniqueness claim.

## Substantial central weak admission

The [central weak admission](../work/su3-central-weak-admission.md) proves that the remaining actual SU(3) weak source cannot be discarded because of small source norm. At every original energy $E\in[M/2,M]$, it constructs an isometry $U_{M,E}$ from a complete physical coefficient space of dimension

$$
d_{M,E}=2^{15}\left\lfloor\frac{\sqrt s}{2^{18}}\right\rfloor^{18}
\ge2^{51},
\qquad s=2^{40}+8\log(2p).
$$

The exact original weak column satisfies

$$
\boxed{
\|\mathcal C_{\rm weak}U_{M,E}-U_{M,E}\|<1/8.
}
$$

It has at least $d_{M,E}$ singular values at least $7/8$, and its already defined central part has as many at least $3/4$. The actual central local energy interval therefore contains at least this many states counted with multiplicity.

The construction retains all envelope mixtures and the full positive free-charge Clifford multiplicity. An energy-shifted actual minimal complementary charge removes a previously too-large unshifted term; its cokernel is retained. Exact Weyl extension, physical Gram normalization and the original valley observation give actual source admission. A doubled minimal-charge operator converts the first-order residual into the Dirichlet functional calculus without squaring a rough envelope residual. The weak Gram stays in its original noncommuting order.

This is not a lower bound on the normalized full resolvent response: the charge width is much larger than the unchanged height. The constructed compact sources have not been identified with the full singleton radiation range. Their literal coherent transmission source and the complementary input space remain. The next task is their physical response, not another source-norm deletion.

## Continuous-current admission

The [upper cone current admission](../work/su4-upper-cone-current-admission.md) strengthens and then properly places the preceding product counterfamily. An actual physical cutoff puts it inside the original upper coarse cone. The full product residual changes by $o(1)$, while the complete current and its nonlocal bounded-continuous source projection are exactly unchanged. Hence upper-cone support alone still permits the isolated response to grow as $R^{1-t}$ despite bounded raw critical and zero-weight residual norms.

The original global norm supplies additional information. On a smaller complete-kernel plateau of the original larger padding, every genuinely extracted coefficient satisfies

$$
\boxed{
\|\beta(K-z)a_c\|_{\mathcal Y_\sigma^{\rm out}}\le C_\beta N,
\qquad \tfrac12<\sigma<1.
}
$$

This is positive weight for the full source, not for $(K-z)\beta a_c$ with its additional current. The proof retains the actual physical forcing, complete fast feedback and quadratic complementary-charge term. Reflection makes the padding current vanish only because the entire test kernel and its charge support lie in the verified plateau.

The counterfamily's nonzero leading-source test has exactly that placement. Any agreeing global extraction must therefore have

$$
N_R\ge cR^\sigma.
$$

Even its rescaling with raw norms tending to zero has $N_R\ge cR^{\sigma+t-1}\to\infty$. Thus this family does not disprove the remaining bound under the original global conditions.

The companion [global source admission test](../work/su4-global-source-admission-test.md) keeps the complete source metric and incidence in this distinction. Setting $\xi=A^*u$ generally changes the synthesized field by its omitted fast forcing; it does not set that reconstructed field's source residual to zero. The canonical choice $\xi=j^\sharp f$ has zero source residual but preserves the corresponding fast difference. Preserving a proposed physical field exactly requires a decomposition of its forcing in the actual two source ranges, with their original positive norms. No source-Gram inverse is assumed.

The general selected bound for the remaining correlated continuous current is still open. Both opposite currents, the full $31/22$ overlap and the independent old residual remain.

## Next direction

The stationary aperture leaves exact child-threshold coefficients near inverse-radius center momentum, high center momentum and the full physical complement. The new fixed ground-channel tail is stronger, but filtered and componentwise. A useful next step must control those missing pieces or connect the shell cancellation to an injective global matching condition; another prepared packet does not do so.

For the ground tail, the remaining issue is the actual null space and tail row of the finite boundary matrix, with its complete high return. The new criterion does not supply its entries. A further analytic core estimate or a certified evaluation must now determine incidence.

For the central observation, actual admission is quantitatively non-small on a large full-multiplicity space. The complete propagation response, including temporary-wall cancellation, remains the target.

For the collision join, the positively weighted global source excludes the explicit raw counterfamily. The next estimate should use that source and the actual joint child/center energy structure to control the complete correlated current. The literal upper cone by itself has been tested and is insufficient.

## Record

Ten new research notes and the report/status updates form this analytic batch. All delegated work finished. New-source and changed-summary checks passed; no unchanged calculation or certificate was rerun. No numerical spectral computation or independent review was added, and no partner/forum consultation or other unit's research was used. The deductions await independent review. The original assertion remains unresolved and the exploration goal remains active.
