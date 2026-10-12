# SU(2) continuous channel

Date: 2026-10-12. Status: new operator-level continuous-channel deduction. The exact exterior Schur estimate and adapted Mourre construction are developed in the two companion notes linked below. This note states their continuous-spectrum consequence, removes the allowed positive eigenvalues by a finite-rank argument, and identifies the precise energy region they control in an SU(3) proper-cluster channel. These deductions have not been independently reviewed.

## Result

Subsequent extension: [SU(2) zero resolvent](su2-zero-resolvent.md) proves a common operator-norm limit through zero with physical weights $s>1$, uniformly in all angular support and complex approach directions. The positive-energy proof below retains its lighter range $s>1/2$. The separate [scattering construction](su2-continuous-scattering-transform.md) gives asymptotically complete wave operators intertwining all sixteen charges. Neither extension identifies physical child position with free scattering position in an interacting higher-rank channel.

Let $H=H_2$ be the actual physical relative SU(2) BFSS Hamiltonian, let $\rho=\langle X\rangle$, and let $P_{\mathrm c}=1-P_{\mathrm{pp}}$ be the orthogonal complement of its entire point-spectral subspace. For every compact interval $I\Subset(0,\infty)$ and every $s>1/2$,

$$
\boxed{
\sup_{\substack{\lambda\in I\\0<|\epsilon|\le1}}
\left\|\rho^{-s}(H-\lambda-i\epsilon)^{-1}
P_{\mathrm c}\rho^{-s}\right\|<\infty.
}
\tag{1}
$$

The boundary resolvents exist in the weighted weak sense supplied by the limiting-absorption theorem. The continuous positive spectrum is absolutely continuous. The estimate is uniform over every angular label and includes intervals containing positive eigenvalues, because those eigenspaces have been removed. It does not assert their absence.

For the decoupled $2+1$ channel, (26) below gives a second consequence: weights $\rho_B^{-s_B}\langle y\rangle^{-s_y}$, with both exponents greater than $1/2$, control its reduced resolvent on every compact positive total-energy interval, including zero internal energy.

The two actual BFSS inputs are:

* [SU(2) Schur resolvent map](su2-schur-resolvent-map.md): the exact complex-energy exterior remainder satisfies $V(z):H^1_a\to H^{-1}_{a+2}$ at every finite polynomial weight, with compact cutoff commutators and a polynomially weighted complementary inverse.
* [SU(2) adapted Mourre](su2-adapted-mourre.md): a self-adjoint conjugate operator constructed from the scalar channel satisfies $H\in C^{1+0}(\mathcal A)$ and a compact-error Mourre estimate at every positive energy. Its position-weight comparison converts the abstract conjugate-operator LAP into physical $\rho$ weights.

The positive eigenfunctions and finite point-spectrum multiplicity used below are already established in [SU(2) positive eigenfunction decay](su2-positive-eigenfunction-decay.md). The operator estimates here do not follow just by applying that eigenfunction theorem to a resolvent vector.

## Actual exterior operator

The normalized nonzero SU(2) commuting locus has only the $1+1$ cluster type. Its scalar fast vacuum defines an exact isometry $J$ with a smooth compact fast cutoff. Choose a smooth invariant exterior radius $r_{\mathrm{ext}}\asymp\rho$ equal to $\langle y\rangle$ on a neighborhood of the embedding support and with bounded gradient. On the full physical exterior $\Omega=\{r_{\mathrm{ext}}>R_0\}$, the projection $P=JJ^*$ preserves the minimal charge domain and commutes with functions of $r_{\mathrm{ext}}$.

The complement includes the region outside the fast tube. It is not an oscillator model with an independently imposed conic boundary. Conic IMS, the actual fast concentration estimate, and $V_4\ge c\rho^4$ off the commuting tube give the global complementary form inequality

$$
\ell_0[g]\ge c\|r_{\mathrm{ext}}^{1/2}g\|^2,
\qquad L_0\leftrightarrow\ell_0.
\tag{2}
$$

Thus $L_0$ has compact resolvent and, after choosing $R_0$ using an energy ceiling, $R_Q(z)=(L_0-z)^{-1}$ is uniformly bounded from its form dual $\mathcal E^*$ to $\mathcal E=D(L_0^{1/2})$ throughout the required complex-energy neighborhood.

For one physical charge, write the actual exterior charge blocks as

$$
D=\begin{pmatrix}A&U\\B&C\end{pmatrix},\qquad
S^2=K=-\frac12\Delta_y.
\tag{3}
$$

The scalar diagonal cancellation and raw complementary estimate give, on $r\asymp R$,

$$
\begin{aligned}
\|(A-S)f\|&\le C(R^{-3}\|\nabla f\|+R^{-5/2}\|f\|),\\
\|Bf\|&\le C(R^{-3/2}\|\nabla f\|+R^{-1}\|f\|),\\
\|Ug\|&\le C(R^{-3/2}\ell_0[g]^{1/2}+R^{-1}\|g\|).
\end{aligned}
\tag{4}
$$

These are estimates on arbitrary localized form vectors. In particular they do not require the homogeneous eigen-equation or a moment of a retained coefficient.

The exact off-diagonal Hamiltonian is the form map

$$
\langle g,Mf\rangle=\langle Ug,Af\rangle+\langle Cg,Bf\rangle.
\tag{5}
$$

It is not replaced by the charge block $B$. Set

$$
\eta_a(f)^2=\|r^{a-3/2}\nabla f\|^2+\|r^{a-1}f\|^2.
\tag{6}
$$

Dyadic summation, whose commutators are absorbed by (2), proves

$$
\|r^{3/2}Ug\|\le C\ell_0[g]^{1/2},\qquad
\|r^aMf\|_{\mathcal E^*}\le C_a\eta_a(f).
\tag{7}
$$

Consequently the full complex Schur form is exactly

$$
F(z)=K-z+V(z),\qquad
V(z)=A^*A-K+B^*B-M^*R_Q(z)M.
\tag{8}
$$

All products in (5)–(8) are charge-form products; no domain for a product of unbounded compressed blocks is being presumed.

## Nonlocal weight estimate

The complementary inverse preserves any fixed finite polynomial weight. Indeed, for $m=r^a$, the difference between $m(L_0-z)m^{-1}$ and $L_0-z$ is a bounded form perturbation generated by $m^{-1}[D,m]$. The bound $|d\log m|\le C_a/r$ and (2) make its relative form norm small sufficiently far out. The diagonal real part has only the quadratic loss

$$
\operatorname{Re}\ell_{a,z}[g]
\ge\left(1-Ca^2R_0^{-3}-\frac{|\operatorname{Re}z|}{cR_0}\right)\ell_0[g].
\tag{9}
$$

Bounded logarithmic weight truncations and complex Lax–Milgram therefore give

$$
\|r^aR_Q(z)r^{-a}\|_{\mathcal E^*\to\mathcal E}\le C_{a,I}.
\tag{10}
$$

At a fixed exterior realization, flatten the weight below a larger radius depending on $a$. This changes the norm by a finite factor and proves (10) for every fixed finite $a$ without redefining the operator.

Combining (7) and (10) on both sides of the Schur term proves

$$
\boxed{
\|V(z)f\|_{H^{-1}_{a+2}}\le C_{a,I}\|f\|_{H^1_a},
\qquad
\|f\|_{H^1_a}=\|r^af\|+\|r^a\nabla f\|.
}
\tag{11}
$$

Here $H^{-1}_a=(H^1_{-a})^*$. In particular, for $1/2<s<1$,

$$
\|V(z)\|_{H^1_{-s}\to H^{-1}_s}
\le C_{s,I}R_0^{2s-2}.
\tag{12}
$$

This is the required short-range operator statement, stronger than an annular lower Schur inequality. It controls the energy-dependent nonlocal complementary inverse itself.

If $\chi(r)$ is constant outside a compact annulus, the charge Leibniz identity gives compact maps $[L_0,\chi]:\mathcal E\to\mathcal E^*$ and $[M,\chi]:H^1_a\to\mathcal E^*$. Each term contains one locally compact $H^1\to L^2$ restriction and one bounded charge map. The resolvent identity then yields

$$
[\chi,M^*R_Q(z)M]:H^1_{-s}\longrightarrow H^{-1}_s
\quad\text{compact}.
\tag{13}
$$

The detailed closed-form derivation is in the Schur companion note. It also explains why the second-order local part of $V(z)$ itself is generally not compact between these form spaces: local high-frequency sequences remain an obstruction. A free comparison must use exterior smallness (12) plus compact transition errors, not assert compactness of the full perturbation.

## Adapted conjugate operator

Let $a=\frac12(y\cdot p+p\cdot y)$ on the slow free space. Insert a smooth radial cutoff $\chi$ which vanishes near the artificial inner boundary and equals one at infinity, and set

$$
I=J\chi,\qquad
\mathcal A=I a I^*.
\tag{14}
$$

On the retained subspace this is the generator with complete vector field $\chi^2(y)y$; on its orthogonal complement it is zero. This defines a self-adjoint operator. It is different from ambient matrix dilation, whose commutator has the sign obstruction recorded in [absence route](absence-route.md).

The new proof of [adapted Mourre](su2-adapted-mourre.md) works with resolvents, not an unsupported third-order form commutator. Its substantive steps are:

* For arbitrary $u=(H+1)^{-1}\xi$, actual complementary reconstruction with the inhomogeneous source proves $\|rg\|+\|r^{1/2}g\|_{D(H^{1/2})}\le C\|\xi\|$.
* The exact resolvent-intertwining defect $\mathcal B(z)=(H-z)^{-1}I-I(K-z)^{-1}$ satisfies $\mathcal B(z)a\in\mathcal K$.
* The cutoff approximation of the bounded first resolvent commutator has tail norm $O(R^{-1/2})$; each compactly localized approximant has conjugate-operator commutator bounded by a finite polynomial in $R$. Optimizing the cutoff against the conjugation parameter gives a positive Hölder exponent, and hence the required Dini regularity $C^{1+0}(\mathcal A)$.

The exact scalar-vacuum embedding supplies the finite-order coefficient and parameter bounds used in that cutoff argument. Local ambient elliptic regularity supplies the localized resolvent derivatives. This is why a bare compact resolvent difference, or an eigenfunction-only complementary estimate, would not have sufficed.

The two-Hilbert-space transfer theorem then gives, on every sufficiently small positive spectral interval $J_0$,

$$
E_H(J_0)\,i[H,\mathcal A]E_H(J_0)
\ge c_{J_0}E_H(J_0)+K_{J_0},
\qquad c_{J_0}>0,\quad K_{J_0}\text{ compact}.
\tag{15}
$$

The transfer used here is [Richard–Tiedra de Aldecoa, arXiv:1104.1665, Theorem 3.1 and Proposition 3.3–3.4](https://web.ma.utexas.edu/mp_arc/c/11/11-54.pdf). Its comparison hypotheses are checked by the actual resolvent estimates in the companion note. The abstract limiting-absorption consequence under $C^{1+0}$ is [Sahbani, *The conjugate operator method for locally regular Hamiltonians*, Theorem 0.1](https://jot.theta.ro/jot/archive/1997-038-002/1997-038-002-005.pdf). Its Besov estimate supplies conjugate-operator weights $\langle\mathcal A\rangle^{-s}$ for $s>1/2$ away from the point spectrum. No strict global Mourre estimate or eigenvalue absence is inferred from (15).

## Physical position weight

The position-weight passage can be proved directly from the charge calculus. Let $w\asymp\rho$ be the smooth bounded-gradient radius used above, equal to $r$ along the fast fibers on the embedding support. The principal charge symbol gives $[Q,w]\in\mathcal B(L^2)$.

For $\eta\in C_c^\infty(\mathbb R)$ put $f(q)=\eta(q^2)$ and $g(q)=qf(q)$. Both are Schwartz functions of the real variable. The Fourier/Duhamel formula for a function of the self-adjoint charge implies that $[f(Q),w]$ and $[g(Q),w]$ are bounded. Since

$$
Q[f(Q),w]=[g(Q),w]-[Q,w]f(Q),
\tag{16}
$$

the first commutator is bounded into the physical charge form domain. As $f(Q)=\eta(H)$,

$$
w\eta(H)w^{-1}:L^2\longrightarrow D(H^{1/2})
\quad\text{is bounded}.
\tag{17}
$$

Weighted extraction, with $w$ constant along the contracted fast fiber, gives

$$
\|\mathcal A\phi\|\le C\|w\phi\|_{D(H^{1/2})}.
\tag{18}
$$

Equations (17)–(18), the unweighted bound, and complex interpolation prove

$$
\boxed{\langle\mathcal A\rangle^t\eta(H)w^{-t}\in\mathcal B(L^2),
\qquad 0\le t\le1.}
\tag{19}
$$

Factor a spectrally localized resolvent through $\langle\mathcal A\rangle^{-s}$ on both sides and apply (19), first for $1/2<s\le1$. The complementary spectral cutoff is uniformly bounded by the spectral theorem. Since $w\asymp\rho$, this proves the physical weighted LAP away from eigenvalues. Exponents $s>1$ follow by adding the bounded extra position multipliers.

## Allowed eigenvalue removal

Fix $I\Subset(0,\infty)$ and choose a bounded open interval $J\Subset(0,\infty)$ containing $I$ with a positive margin. The previous SU(2) result makes

$$
P_J^{\mathrm{pp}}=\sum_{e\in J\cap\sigma_{\mathrm p}(H)}P_e
\tag{20}
$$

finite rank. Every vector in its range is Schwartz. In particular those vectors belong to $D(\mathcal A^m)$ for every fixed $m$, by extraction and the finite-order scalar-vacuum estimates.

Choose positive numbers $c_e$ so that $e+c_e$ lies outside a larger neighborhood of $I$, and define

$$
\widetilde H=H+\sum_{e\in J\cap\sigma_{\mathrm p}(H)}c_eP_e.
\tag{21}
$$

The added operator has finite rank, has a Schwartz kernel, and belongs to $C^\infty(\mathcal A)$. Resolvent identities preserve $C^{1+0}$ under this bounded perturbation. The compact-error Mourre estimate is stable: the resolvent difference and the added commutator are compact, so the same localized comparison applies to $\widetilde H$. Also, $\widetilde H$ has no eigenvalue in $I$, because (21) changes exactly the specified point eigenvalues and acts as zero on their orthogonal complement.

The abstract and physical-weight LAP therefore apply to $\widetilde H$ throughout $I$. Its position-weight comparison follows either from the Schwartz finite-rank correction to (17), or directly from

$$
\eta(\widetilde H)-\eta(H)
=\sum_e\bigl(\eta(e+c_e)-\eta(e)\bigr)P_e.
\tag{22}
$$

On $1-P_J^{\mathrm{pp}}$ the two resolvents coincide. The shifted finite-rank resolvent term is uniformly bounded after position weighting, and every remaining point eigenvalue is a fixed positive distance from $I$. Removing those latter point projections costs a uniformly bounded spectral-theorem term. This proves (1), even when $I$ contains eigenvalues of the original $H$.

The construction is an analytic proof device; it does not change the physical Hamiltonian in the result. The usual local spectral consequence of the LAP excludes singular continuous spectrum on each compact positive interval. Because $H\ge0$, no singular continuous measure can remain supported just at the single point zero.

## Proper-cluster consequence

This gives a concrete bound on the continuous part of the $2+1$ channel without an internal angular cutoff. Let

$$
K_{\mathrm c}=H_2|_{\operatorname{Ran}P_{\mathrm c}}-\frac12\Delta_y
\tag{23}
$$

and Fourier transform the outer relative center $y$ to $p$. Its internal spectral parameter is

$$
\lambda(p)=E-\frac{|p|^2}{2}.
\tag{24}
$$

Fix $\delta>0$ and a finite total energy ceiling. On the momentum region where $\delta\le\lambda(p)\le E_{\max}$, the direct integral of (1) gives

$$
\boxed{
\sup_{0<|\epsilon|\le1}
\left\|\rho_B^{-s}\,\Xi_\delta(p)
(K_{\mathrm c}-E-i\epsilon)^{-1}
\Xi_\delta(p)\,\rho_B^{-s}\right\|
\le C_{\delta,E_{\max},s},
\quad s>\tfrac12.
}
\tag{25}
$$

Here $\|\Xi_\delta\|_\infty\le1$ and its support is in that region, while $\rho_B=\langle B\rangle$ is the full internal SU(2) matrix radius. The restricted resolvent is extended by zero on the point-spectral subspace before applying the position multipliers, which need not preserve $\operatorname{Ran}P_{\mathrm c}$. No smoothness of an internal spectral transform, multiplicity bound for the continuous spectrum, or angular decomposition is used in taking this direct integral. Where $\lambda(p)\le-\delta$, the ordinary resolvent bound supplies the corresponding estimate.

The remaining strip $|\lambda(p)|<\delta$ is the internal zero-energy threshold. The present theorem provides no constant uniform as $\delta\downarrow0$. For $1/2<s<1$, such uniformity already fails for the free model: scaling a fixed source to radius $R$ at spectral parameter $(e+i)R^{-2}$ makes its doubly weighted free resolvent matrix element grow like $R^{2-2s}$. Removing a finite zero eigenspace does not remove this free continuum scaling obstruction.

## Two-position proper-cluster estimate

The decoupled proper-cluster channel can nevertheless cover that strip by using an outer position weight. Write $T_y=-\Delta_y/2$, fix $0<E_{\min}\le E\le E_{\max}$, and set

$$
W_B=\rho_B^{-s_B},\qquad W_y=\langle y\rangle^{-s_y},
\qquad s_B,s_y>\tfrac12.
$$

Then the reduced product resolvent, again extended by zero on the internal point-spectral subspace, satisfies

$$
\boxed{
\sup_{\substack{E\in[E_{\min},E_{\max}]\\0<|\epsilon|\le1}}
\left\|W_BW_y(K_{\mathrm c}-E-i\epsilon)^{-1}W_yW_B\right\|<\infty.
}
\tag{26}
$$

Choose a real $\chi_\ell\in C_c^\infty(\mathbb R)$, equal to one on $[0,E_{\min}/4]$ and zero for $t\ge E_{\min}/2$, and set $\chi_h=1-\chi_\ell$. They partition the internal spectrum. On the low part, the spectral theorem for $H_2|_{P_{\mathrm c}}$ gives a direct integral of outer free resolvents at energy

$$
E-t\in[E_{\min}/2,E_{\max}],\qquad t\in\operatorname{supp}\chi_\ell\cap[0,\infty).
$$

The free position-weight LAP, which also follows from the Mourre theorem used above, therefore proves

$$
\left\|W_y\chi_\ell(H_2)(K_{\mathrm c}-E-i\epsilon)^{-1}W_y\right\|\le C.
\tag{27}
$$

Multiplying both sides by the bounded internal weight $W_B$ gives the low contribution to (26). This argument needs only the internal spectral theorem, with no regularity assumption on its spectral representation.

For the high part, first take $1/2<s_B\le1$. The charge commutator argument (17), its adjoint, and interpolation give

$$
W_B\chi_h(H_2)W_B^{-1}\in\mathcal B.
\tag{28}
$$

Fourier transform the outer variable and put $\lambda=E-|p|^2/2$. If $\lambda\ge E_{\min}/8$, then $\lambda\le E_{\max}$, so (1) and (28) give the internal weighted bound. If $\lambda<E_{\min}/8$, then $\chi_h(H_2)$ is supported at internal energies at least $E_{\min}/4$, and the ordinary resolvent estimate gives a uniform spectral gap. Consequently

$$
\left\|W_B\chi_h(H_2)(K_{\mathrm c}-E-i\epsilon)^{-1}W_B\right\|\le C.
\tag{29}
$$

Multiplying by the bounded outer weight $W_y$ supplies the high contribution to (26). Internal position weights need not commute with $\chi_\ell(H_2)$ or $\chi_h(H_2)$: the low argument brackets the already bounded operator by $W_B$, while the high argument uses the explicit conjugation (28). Larger $s_B$ follow by adding bounded position multipliers, as in the SU(2) theorem.

Thus the decoupled continuous proper-cluster resolvent has a concrete estimate with weights in both variables, including the internal zero-energy strip. The purely internal estimate (25) still has no zero-uniform constant. The unresolved SU(3) task is to match (26) to the actual channel coupling, cutoff commutators, and the overlap of the $2+1$ and three-singleton regions. Neither (1) nor (26) is a replacement for the internal coercive form inequality $T_B+V_{4,B}\lesssim H_2$, which fails on the low-type continuum. Asymptotic completeness and higher-rank positive-eigenvalue existence are not asserted here.
