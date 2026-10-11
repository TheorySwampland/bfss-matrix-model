# Zero edge in the SU(3) superspin sector

Date: 2026-10-12. Status: research derivation from the authorized threshold manuscript and this unit's fast-slice construction; not independently reviewed.

## Result

Write $H=h_3$, let $\mathcal H^+=\mathbf 1_{(0,\infty)}(H)\mathcal H$, and use the exact superspin action $W$ and color-conjugation action $C$ defined in [superspin route](superspin-route.md). Then

$$
\boxed{0\notin\sigma\!\left(H\vert_{\mathcal H^+_{3,\lambda,\chi}}\right)
\qquad\text{if }\lambda_3>2,\quad \chi=\pm1.}
\tag{1}
$$

The conclusion also holds without imposing $\chi$. It concerns the zero edge only. Together with a positive-energy essential-threshold comparison, it removes the possibility that zero survives as an isolated essential spectral point below a positive channel threshold.

Two ingredients handle the singular normalization $c_\alpha=D_\alpha H^{-1/2}$. First, narrow positive spectral packets of energy $E\downarrow0$ escape beyond every fixed multiple of $E^{-1/2}$. Second, the exact fast projection belonging to each individual charge has a charge comparison error of order $r^{-1}$. One changes from that charge-dependent projection to the common rotation-equivariant projection **after** taking the bounded sign of the slow charge. The resulting projection-change error is $O(\delta)$, rather than $O(\delta/\sqrt E)$.

No uniform normalized-charge estimate is inferred from the scalar graph comparison with an additive $O(\delta)$ charge error. That inference would be invalid at zero energy.

## Source

The authority convention is [the input guide](../input/README.md). The supplied threshold manuscript is the 2026-09-24 version at OpenAI/math commit `adc7f1241b42e322a6451854ab7e4b4c146bf78a`.

* [Section 2](../input/openai/threshold-bound-state/sections/02-algebra.tex) supplies the closed charges, their common square, and their domains.
* [Section 4](../input/openai/threshold-bound-state/sections/04-fast-analysis.tex), especially `lem:fast-line`, `fast:projected-remainder`, and the proof of `lem:fast-projection`, supplies the exact charge-dependent fast projection and its projected charge identity.
* [Section 5](../input/openai/threshold-bound-state/sections/05-lifts.tex), `prop:test-lifts`, supplies corrected test lifts whose charge outputs converge in norm.
* [Section 6](../input/openai/threshold-bound-state/sections/06-profiles.tex), `prop:profile-compactness`, `lem:collision-removal`, `lem:intermediate-scales`, and `prof:full-exhaustion`, supplies proper profiles, full-space center graph domains, exclusion of intermediate collapse, and the full-collapse profile. Its fixed-annulus estimate also gives the optional quantitative Hardy bound below.
* [Positive-energy fast projection](positive-energy-projection.md) supplies quantitative fast concentration and the intrinsic rotation-equivariant SU(3) slice. The charge-dependent version of its projection is used below.
* [Low-rank superspin channel](low-rank-superspin-channel.md) identifies the exact channel superspin multiplicity and proves $\mu_2\ge\lambda_3$ for an internal ordinary SU(2) type $\mu$ contributing to superspin $\lambda$.
* [The SU(3) exterior argument](su3-exterior-threshold.md), its annular partition and positivity section, supplies the invariant two-stratum localization and the strictly positive gap $\gamma_2$ of the full SU(2) ordinary subspace $\mu_2>2$.

## Escape beyond the energy scale

This step works at any fixed rank for which the supplied profile theorem holds. Let $E_j\downarrow0$, $\varepsilon_j\downarrow0$, and let normalized vectors $\psi_j\in\mathcal H_N^+$ satisfy

$$
\psi_j=\mathbf 1_{[E_j(1-\varepsilon_j),\,E_j(1+\varepsilon_j)]}(H_N)\psi_j.
\tag{2}
$$

The claim is

$$
\boxed{\forall A<\infty,\qquad
\bigl\|\mathbf 1_{\{r\sqrt{E_j}\le A\}}\psi_j\bigr\|\longrightarrow0.}
\tag{3}
$$

Fix one unit spinor $u$. Put $L_j=E_j^{-1/2}$ and $h_j=L_j^3$. In the source convention the unitary dilation $U_L\psi(x)=L^{d/2}\psi(Lx)$ satisfies

$$
D_u(h_j,0)U_{L_j}\psi=L_jU_{L_j}D_u(1,0)\psi.
$$

Let $f_j=U_{L_j}\psi_j$ and $g_j=U_{L_j}c_u\psi_j$. Both sequences have asymptotic norm one, and spectral calculus gives

$$
D_u(h_j,0)f_j=g_j+o_{L^2}(1),\qquad
D_u(h_j,0)g_j=f_j+o_{L^2}(1).
\tag{4}
$$

Thus both global charge norms are bounded. Extract their profiles simultaneously using `prop:profile-compactness`. Write $F_C,G_C$ for the pair on a proper stratum. Move the self-adjoint charge in (4) onto each corrected test lift. Its norm convergence and the test-overlap identity give

$$
D_u^C(0)F_C=G_C,\qquad D_u^C(0)G_C=F_C
\tag{5}
$$

distributionally away from collisions. Collision removal makes these full-space graph identities. All internal factors in the profile are actual zero kernels. Therefore the square of the center charge is the free center Laplacian, and

$$
-\tfrac12\Delta_C F_C=F_C.
\tag{6}
$$

The coefficient-valued Fourier transform is supported on $|p|^2=2$, a measure-zero subset of Euclidean center momentum space. An $L^2$ function with this support vanishes. Hence $F_C=G_C=0$ for every proper stratum, including the permutation-equivariant profile subspaces.

The full-collapse profile also vanishes. Indeed the spectral projections in (2) converge strongly to zero, so $\psi_j\rightharpoonup0$. On fixed balls, the charge graph bound and local ellipticity give strong local $L^2$ convergence to zero. Undoing the microscopic rescaling in the source's full-collapse construction sends a localized $f_j$ to $a(y/L_j)\psi_j(y)$, which has precisely this zero local limit. The source's intermediate-scale estimate identifies the entire atom at zero with the norm of that full-collapse profile; it leaves no additional norm at intermediate scales.

Every vague limit of the squared norm measures is supported on the commuting quotient. This quotient is the disjoint union of zero and the finitely many proper strata. All these restricted measures are zero. Compact quotient balls therefore carry asymptotically zero mass, which proves (3). Tightness of the rescaled sequence is not required; in fact its failure is the conclusion.

The same statement applies to each normalized-charge descendant $c_{\alpha_1}\cdots c_{\alpha_m}\psi_j$, since the descendants remain in (2). For the argument below only (3) for $\psi_j$ is needed: all charge-transfer errors are bounded uniformly on its entire spectral window.

## Charge-dependent extraction

Consider a physical annulus $R\le r\le2R$ in a fixed sufficiently small $2+1$ tube. Use dimensionless slow coordinates $b=c+w$, $|w|\le\delta$, fast variable $t$, and $h=R^3$. The exact charge has the form

$$
D_\alpha(h,0)=\sqrt h\,\mathcal E_\alpha(b)+D^s_\alpha(h,0)+\mathcal R_\alpha.
\tag{7}
$$

Let $P_\alpha(b)$ be the exact neutral kernel of $\mathcal E_\alpha(b)$ and choose its smooth normalized section $\chi_\alpha(b)$. At $b=c$ every section agrees with the common scalar-center section $\chi_0(c)$. Write $T_{\alpha,R}$ for contraction with $\chi_\alpha$, including the unitary slice density and return to physical slow variables. Write $T_{0,R}$ for contraction with $\chi_0$. On the intrinsic slice, $T_{0,R}$ intertwines physical rotations and color conjugation exactly. Smoothness gives

$$
\|T_{\alpha,R}-T_{0,R}\|\le C\delta.
\tag{8}
$$

Unlike scalar extraction, charge-dependent extraction kills the fast charge exactly. Projecting (7), removing the section, and using `fast:projected-remainder` gives

$$
\boxed{\left\|D^s_\alpha T_{\alpha,R}v-T_{\alpha,R}D_\alpha v\right\|
\le C\left(R^{-1}\|v\|+R^{-3/2}\|D_\alpha v\|\right).}
\tag{9}
$$

Here $D^s_\alpha$ is the physical internal SU(2) plus free-center charge, and $D_\alpha$ is the physical full charge. Constants are uniform as $\delta\downarrow0$ inside a fixed small tube. To see the scaling, the source projected remainder and the derivative of the bra cost

$$
C\left(\|v\|+h^{-1/2}\|p_bv\|\right)
\le C\left(\|v\|+R^{-1/2}\|D_\alpha v\|\right)
$$

before division by $R$. The exact fast term is absent. The even fast projection commutes with every slow Clifford multiplier, including the large internal bracket term. Thus no internal potential term has been bounded by a coordinate supremum. The extra moving-slice terms in the intrinsic construction obey the same projected bound after transferring fast derivatives onto the Schwartz bra.

Quantitative concentration in the same chart gives

$$
\|(1-P_\alpha)v\|\le C R^{-1/2}\left(\|D_\alpha v\|+\|v\|\right).
\tag{10}
$$

The regular singleton chart has the same statements, with no internal perturbation and one common fast section. Its constants may depend on the fixed distance $\delta$ from the $2+1$ stratum.

## Bounded sign comparison

The following elementary identity is the reason (9) suffices at zero. Let $D_s$ be a self-adjoint slow charge with no kernel, $c_s=\operatorname{sgn}(D_s)$, and suppose

$$
D_sf=\sqrt E\,g+r_1,\qquad D_sg=\sqrt E\,f+r_2.
$$

Then, in the graph domain,

$$
(|D_s|+\sqrt E)(c_sf-g)=r_1-c_sr_2,
$$

and therefore

$$
\boxed{\|c_sf-g\|\le E^{-1/2}\left(\|r_1\|+\|r_2\|\right).}
\tag{11}
$$

The channel charges used here have zero kernel: their square includes the free Laplacian on a nonzero Euclidean center space, whose zero spectral projection is zero. This remains true when an internal SU(2) kernel is present.

For a vector $\xi$ in (2), apply (11) to

$$
f=T_{\alpha,R}(\zeta\xi),\qquad
g=T_{\alpha,R}(\zeta c_\alpha\xi),
$$

where $\zeta$ is an invariant annular and shape cutoff. Equations (9) and (2) show that both residuals are bounded by the spectral-window error $O(\varepsilon\sqrt E)$ plus the extraction and cutoff errors. If $|\nabla\zeta|\le C_\delta/R$, the normalized error is bounded by

$$
C_\delta\left(\varepsilon+(R\sqrt E)^{-1}+R^{-3/2}\right)\|\xi\|.
\tag{12}
$$

Only now replace $T_{\alpha,R}$ by $T_{0,R}$ on both sides. Since $c^s_\alpha$ and $c_\alpha$ have norm one, (8) costs at most $2C\delta\|\xi\|$. Hence

$$
\boxed{\left\|c^s_\alpha T_{0,R}(\zeta\xi)-T_{0,R}(\zeta c_\alpha\xi)\right\|
\le C\delta\|\xi\|+
C_\delta\left(\varepsilon+(R\sqrt E)^{-1}+R^{-3/2}\right)\|\xi\|.}
\tag{13}
$$

The multiplication by $E^{-1/2}$ in (11) has not disappeared. It multiplies the order-$R^{-1}$ charge error. The order-$\delta$ change of fast projection occurs afterward and is never divided by $\sqrt E$.

## Exterior direct sum

Suppose, toward a contradiction to (1), that zero belongs to the spectrum of one indicated positive-energy restriction. Because the restriction has no zero eigenvector, there are vectors $\psi_j$ of exact superspin $\lambda$ and color sign $\chi$ satisfying (2).

By (3), choose $A_j\to\infty$ sufficiently slowly that an invariant outer cutoff $\eta_j$, supported in $r>R_j=A_j/\sqrt{E_j}$ and equal to one for $r>2R_j$, retains norm $1-o(1)$. Arrange $|\nabla\eta_j|\le C/R_j$. For fixed $\delta>0$, apply a squared dyadic annular partition and the invariant $2+1$/regular-singleton/discarded-region partition from the exterior argument. Write the retained cutoffs as $\zeta_{j,k}$; their derivative squares satisfy

$$
\sum_k|\nabla\zeta_{j,k}|^2\le C_\delta r^{-2}
\quad\text{on }r>R_j.
\tag{14}
$$

The raw commutator estimate makes the norm of the discarded region tend to zero. Indeed on an annulus its squared discarded norm is bounded by a constant depending on $\delta$ times $R^{-4}q(v)+R^{-3}\|v\|^2$; summing uses IMS and $R\ge R_j$. This argument applies to every vector in the spectral window with uniform constants.

Let $\mathscr T_{0,j}$ be the direct sum of $T_{0,R}\zeta_{j,k}$ over retained annuli and chart types, with each extracted vector placed in a copy of its full physical channel Hilbert space. Define $\mathscr T_{\alpha,j}$ similarly. The target direct sum has a common Hamiltonian $H_s$, sixteen charges $D^s_\alpha$, normalized charges $c^s_\alpha$, superspin $W_s$, and conjugation $C_s$. Its operator is a direct sum of exact $2+1$ and singleton channel operators. Equations (8), (10), and the discarded-norm estimate give

$$
\|\mathscr T_{0,j}-\mathscr T_{\alpha,j}\|\le C\delta,
\qquad
\|\mathscr T_{0,j}\psi_j\|^2\ge1-C\delta^2-o_j(1).
\tag{15}
$$

All norm estimates below are on the spectral window in (2). Summing squared extraction and cutoff errors using (14) gives

$$
\left\|c^s_\alpha\mathscr T_{0,j}\xi-
\mathscr T_{0,j}c_\alpha\xi\right\|
\le\left(C\delta+o_{j,\delta}(1)\right)\|\xi\|,
\tag{16}
$$

because $R_j\sqrt{E_j}=A_j\to\infty$. The same bound applies when $\xi$ is replaced by any product of normalized charges acting on it. Such products are bounded and preserve the spectral window. Induction therefore transfers every Clifford monomial. Since the active Spin(9) implementers are finite Clifford polynomials with uniformly bounded coefficients on the compact group, and $\mathscr T_{0,j}$ intertwines physical rotations exactly, Haar projection gives

$$
\left\|(1-P_\lambda^{W_s}P_\chi^{C_s})
\mathscr T_{0,j}\psi_j\right\|
\le C_\lambda\delta+o_{j,\delta}(1).
\tag{17}
$$

No spatial cutoff was assumed to commute with the nonlocal full superspin action. Its commutator with the local charges is included in (14); the actual superspin transfer follows from (16).

Finally fix one charge $\alpha$. Equations (9), (14), and the energy window show

$$
\|H_s^{1/2}\mathscr T_{\alpha,j}\psi_j\|
=\|D^s_\alpha\mathscr T_{\alpha,j}\psi_j\|
\le C_\delta\left(\sqrt{E_j}+R_j^{-1}\right)\longrightarrow0.
\tag{18}
$$

For every fixed $b>0$, (15) and (18) imply

$$
\left\|\mathbf 1_{[b,\infty)}(H_s)
\mathscr T_{0,j}\psi_j\right\|
\le C\delta+o_{j,\delta}(1).
\tag{19}
$$

This step requires no small-energy graph estimate for the scalar-extracted vector itself: its norm distance from the charge-dependent extraction is sufficient.

## Channel contradiction

The singleton superspin representation contains no type with $\lambda_3>2$. In the $2+1$ channel, the exact Clifford recoupling identifies its superspin multiplicity with ordinary internal SU(2) states tensored with scalar relative orbital states. A contributing internal ordinary type obeys $\mu_2\ge\lambda_3$. Thus, for $\lambda_3>2$, the internal state lies in the entire ordinary subspace $\mu_2>2$. The exterior argument proves that this subspace has compact resolvent and zero kernel, hence a strictly positive gap $\gamma_2$.

Consequently, on every copy in the channel direct sum,

$$
H_s\ge\gamma_2
\quad\text{on }\operatorname{Ran}P_\lambda^{W_s}P_\chi^{C_s},
\qquad \lambda_3>2.
\tag{20}
$$

The singleton summand of that range is zero. Choose $0<b<\gamma_2$. Equations (17) and (20) force all but $C_\lambda\delta+o(1)$ of $\mathscr T_{0,j}\psi_j$ into $\mathbf 1_{[b,\infty)}(H_s)$. Equation (19) puts at most $C\delta+o(1)$ there. Their combination contradicts the norm lower bound (15), first taking $j\to\infty$ at fixed $\delta$, then taking $\delta\downarrow0$.

This proves (1). The proof excludes an accumulation of positive eigenvalues at zero and also excludes a continuous spectral accumulation there. It does not provide a numerical lower bound for the resulting full-operator gap, nor a state below the positive channel threshold.

## Quantitative Hardy supplement

There is an independent useful estimate for actual low-energy eigenstates. The source's fixed-annulus lower limit is $5/(2\sqrt2)$ for $\|rD_uF\|/\|F\|$. Its logarithmic IMS argument can retain any exterior constant

$$
c_w<\frac5{2\sqrt2}
$$

by first choosing an annular constant strictly between $c_w$ and this limit, then a logarithmic width with sufficiently small IMS loss. Applying the resulting weighted estimate to $F/r$ yields

$$
\|D_uF\|\ge a\|F/r\|,
\qquad a=c_w-\frac1{\sqrt2}.
\tag{21}
$$

Choose $c_w>\sqrt2$, so $a^2>1/2$. Let $H\psi_E=E\psi_E$, $\|\psi_E\|=1$, with distinct positive energies tending to zero. Choose a fixed radial cutoff $\eta$ vanishing for $r\le R_0$ and equal to one for $r\ge2R_0$, and put

$$
g_R(r)=\eta(r)\min(r,R),\qquad
C_\eta=\sup|\eta+r\eta'|.
$$

The bounded Lipschitz multiplier $g_R$ is admissible in the exact eigenstate IMS identity. Combining it with (21) gives, with $m_E(A)=\|\mathbf 1_A\psi_E\|^2$,

$$
\left(a^2-\frac12\right)m_E(2R_0<r<R)
+a^2R^2\int_{r>R}r^{-2}|\psi_E|^2
\le ER^2+\frac{C_\eta^2}{2}m_E(R_0<r<2R_0).
\tag{22}
$$

The fixed core mass tends to zero by local compactness and orthogonality. Taking $R=\delta/\sqrt E$, then allowing $c_w\uparrow5/(2\sqrt2)$, proves

$$
\limsup_{E\downarrow0}
m_E(r<\delta/\sqrt E)\le\frac85\delta^2.
\tag{23}
$$

There is no division of the core mass by $E$. This is why the multiplier $\min(r,R)$ is useful. Estimate (23) is weaker than the profile conclusion (3), but it is explicit and follows directly from the exterior Hardy estimate and the eigenstate equation. The retained tail term also gives

$$
\limsup_{E\downarrow0}E^{-1}
\int_{r>\delta/\sqrt E}r^{-2}|\psi_E|^2\le\frac89.
\tag{24}
$$

Neither (23) nor (24) alone proves the superspin gap. The charge-dependent bounded-sign comparison and the channel representation exclusion are the additional ingredients.
