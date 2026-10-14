# Holomorphic physical supercharge

Date: 2026-10-14. Batch: 040. Status: a common-domain first-order refinement of the actual global SU(2) and SU(3) balanced forms, and its consequence for finite isolated pole spaces. The deduction awaits independent review. The unit [ENTRY](../ENTRY.md) was reread in full. This note does not prove a new positive eigenvalue or an SU(3) Fredholm essential-spectrum formula.

## Result

Let $N=2$ or $3$, let $H_N$ be the full physical BFSS Hamiltonian, and use the actual global balanced map constructed in [the SU(2) form](su2-global-balanced-form.md) or [the SU(3) assembly](su3-cluster-compatible-deformation.md). Write $\mathcal Q_N=D(H_N^{1/2})$. For each of the sixteen real supercharges there is a holomorphic closed family

\[
Q_\alpha(s):\mathcal Q_N\longrightarrow\mathcal H_N,
\qquad
\|(Q_\alpha(s)-Q_\alpha(0))u\|
\le C|s|\bigl(q_0[u]+C\|u\|^2\bigr)^{1/2}.
\tag{1}
\]

Its domain is exactly the original physical form domain. For real $s$ it is the exact unitary pullback. For small complex $s$,

\[
\boxed{
Q_\alpha(s)^*=Q_\alpha(\bar s),
\qquad Q_\alpha(s)^2=H_N(s),
\qquad D(Q_\alpha(s)^2)=D(H_N(s)).
}
\tag{2}
\]

The sixteen squares are the same operator, not sixteen separately chosen extensions. On its operator domain,

\[
\boxed{
Q_\alpha(s)Q_\beta(s)+Q_\beta(s)Q_\alpha(s)
=2\delta_{\alpha\beta}H_N(s).
}
\tag{3}
\]

Consequently every finite-dimensional isolated spectral subspace at a nonzero complex spectral value has algebraic dimension divisible by $256$, with equal even and odd dimensions. The nilpotent part, when present, acts on a multiplicity factor. For the real SU(2) poles identified in [the physical-pole correspondence](su2-real-distorted-pole.md), that nilpotent part is zero. The companion [SU(3) Fredholm theorem](su3-distorted-essential-spectrum.md) establishes such a region away from the complete child channel set; this first-order argument does not itself establish that region.

The new input beyond a common quadratic form is the anchored first-order norm estimate (1). A scalar holomorphic form bound alone would not supply it.

## Original charge domain

Use the conventional normalization of the actual supercharges, as displayed in [the frozen charge calculation](frozen-charge-square.md#source-and-convention). On the physical compact smooth core $\mathcal C_N$, the full algebra gives

\[
\{Q_\alpha,Q_\beta\}=2\delta_{\alpha\beta}H_N,
\qquad
\|Q_\alpha u\|^2=q_0[u]
\quad(u\in\mathcal C_N).
\tag{4}
\]

The gauge terms in the ambient algebra vanish on this physical core. The assertion concerns the complete charge, including all slow derivatives. A frozen transverse charge does not satisfy (4).

For completeness, each physical charge is essentially self-adjoint on this core. Its principal symbol is a constant Clifford symbol, so it is elliptic before restriction to the physical subspace, and its propagation speed is bounded. There is also a direct deficiency argument. A physical distributional deficiency vector $Q_\alpha^*u=\pm iu$ satisfies the full ambient weak equation: gauge averaging an arbitrary compact test vector commutes with $Q_\alpha$. Local elliptic regularity gives local $H^1$. For an invariant cutoff $\chi_R$ equal to one on the radius-$R$ ball,

\[
\|[Q_\alpha,\chi_R]\|\le C/R.
\tag{5}
\]

Pair the deficiency equation with $\chi_R^2u$ and take the imaginary part. Symmetry of the polynomial matrix multiplier removes it from this identity, giving

\[
\|\chi_Ru\|^2
\le C R^{-1}\|u\|^2.
\tag{6}
\]

Compact approximation justifies the pairing. Letting $R\to\infty$ gives $u=0$. The two deficiency spaces vanish. Equation (4) then identifies the closure of each charge graph norm with $q_0+\|u\|^2$, so $D(Q_\alpha)=\mathcal Q_N$ and $Q_\alpha^2=H_N$ by the closed-form construction. No boundary condition at a cluster face is introduced.

Before imposing child Gauss invariance, the individual charge squares need not equal the child Hamiltonian. The identity needed below is instead

\[
\frac1{16}\sum_\alpha\|Q_{2,\alpha}^{\rm ung}u\|^2
=q_2^{\rm ung}[u].
\tag{7}
\]

It follows from the spinor trace of the gauge term, as proved in [the ungauged child form](su2-ungauged-balanced-form.md). Thus each charged child supercharge is bounded from the common child form domain to $L^2$, uniformly in an arbitrary spectator representation. We do not assert that this intersection domain is the full self-adjoint domain of each individual ungauged charge.

## First-order pullback

For a real coordinate map $\Phi_s$, its exact half-density pullback conjugates a Cartesian momentum as

\[
U_s(-i\partial_j)U_s^{-1}
=-i\sum_k (D\Phi_s)^{-T}_{jk}
\left(\partial_k-\tfrac12\partial_k\log\det D\Phi_s\right).
\tag{8}
\]

The finite quadratic superpotential is evaluated at $\Phi_s(X)$. Equation (8), continued with ordinary transposes, defines $Q_\alpha(s)$ on $\mathcal C_N$. Every coefficient is holomorphic in $s$; no inverse spatial map is evaluated at complex $s$. It is a first-order operator with uniformly controlled derivative coefficients and polynomial multiplication coefficients.

A direct Cartesian estimate by separate $T+V$ would fail on the cancelling valley domain. The required estimate groups the linear fast charge before taking its norm. The following local arguments all apply to the vector of sixteen charges, and therefore to each charge separately.

## Child estimate

On the SU(2) inner tube write $X=re\,a^T+Y$, $|Y|<K$, and retain both spatial and color horizontal covectors as in the ungauged child note. The complete charge is the sum of:

* A base first-order term involving $\partial_r$, $r^{-1}\nabla_e^{\rm hor}$ and $r^{-1}\nabla_a^{\rm hor}$, with the exact bounded angular coefficient matrix.
* The linear transverse charge $F_\alpha(r,e,a)$, containing both $p_Y$ and $rY$.
* A quadratic $Y$ multiplier and the exact density correction, bounded on this fixed-width tube.

The base term has norm bounded by $Ct_{\rm base}^{1/2}$. The fast charges obey the exact averaged identity

\[
\frac1{16}\sum_\alpha\|F_\alpha u\|^2=q_f[u],
\tag{9}
\]

with the nonnegative complete oscillator $H_f$. In particular each fast charge, unlike its separate derivative and multiplication terms, is bounded by $4q_f^{1/2}$.

For $r\mapsto e^sr$ and $Y\mapsto e^{-s/2}Y$, the leading base charge has coefficient $e^{-s}$ and the entire $F_\alpha$ has coefficient $e^{s/2}$. The exact angular matrix in the ungauged note depends rationally on $E=Y/r$. Replacing $E$ by $e^{-3s/2}E$ changes it by $O(|s||Y|/r)$ in the full base covectors. It introduces no independent fast derivative. The density correction has size $O(r^{-1})$, with anchored difference $O(|s|r^{-1})$, and the quadratic-$Y$ term is bounded with anchored difference $O_K(|s|)$.

It follows on the inner core that

\[
\sum_\alpha\|(Q_{2,\alpha}(s)-Q_{2,\alpha})u\|^2
\le C_K|s|^2(t_{\rm base}[u]+q_f[u]+\|u\|^2)
\le C_K|s|^2(q_2^{\rm ung}[u]+C_K\|u\|^2).
\tag{10}
\]

The estimate retains the full color derivative and is uniform after tensoring with any spectator. On the outer support the actual form controls $T+V$ after a bounded shift, so the Cartesian coefficient estimate from (8) applies. An invariant partition with bounded derivative, together with the bounded first-order commutators in (5), gives the global ungauged version of (10). In particular it proves (1) in the physical SU(2) space.

## Nested SU(3) estimate

Use the actual binary slice $X=C+B+Y$, $R=|C|$, $|B|<\epsilon R$, $|Y|<K_f$. The [nested binary form](nested-binary-balanced-form.md) proves equivalence, after a bounded shift, with

\[
q_{\rm ref}=q_2^{\rm ung}+t_C+q_{\rm ext}.
\tag{11}
\]

The complete frozen longitudinal Gauss substitution gives fast charges $E_\alpha(C+B)$ satisfying

\[
\frac1{16}\sum_\alpha\|E_\alpha(C+B)u\|^2=q_{\rm ext}[u].
\tag{12}
\]

They include the full $B$-dependent fast metric. The leading remaining terms are the ungauged child charge and the outer horizontal momentum charge. Their squared norms are bounded by (7) and $Ct_C$, respectively.

Here is the first-order remainder check from the exact momenta in [intrinsic tube kinetic comparison](intrinsic-tube-kinetic-comparison.md). In its horizontal slow momentum $p_{\rm h}$,

\[
\begin{aligned}
\xi_t&=p_Y,\\
\xi_\ell&=\mathsf H^{-*}
(S-\mathcal A^*p_{\rm h}-\mathsf D^*p_Y),\\
\xi_s&=p_{\rm h}-C_\ell^*\xi_\ell,
\qquad
\mathsf H=\mathsf K-C_\ell\mathcal A.
\end{aligned}
\tag{13}
\]

The piece $-\mathsf K^{-*}\mathsf D^*p_Y$ is already in $E_\alpha$. On the fixed fast tube, the other derivative coefficients have the bounds

\[
\begin{array}{c|c}
\text{remainder term}&\text{coefficient bound}\\ \hline
p_{\rm h}\text{ in the longitudinal component}&C K_f/R\\
p_{\rm h}\text{ in the slow correction}&C K_f^2/R^2\\
p_Y\text{ in the longitudinal correction}&C K_f^2|B|/R^3\\
p_Y\text{ in the slow correction}&C K_f|B|/R^2.
\end{array}
\tag{14}
\]

The finite cross-block Gauss spin and flattened density contribute bounded inverse-radius multipliers. The remaining quadratic superpotential is $[Y,Y]$, hence bounded. Slow internal color generators have not been replaced by bounded spin; they are retained in (7).

Squaring the error bounds in (14) uses only decaying weights multiplying the separate child and fast kinetic forms. The exact inequalities

\[
\int R^{-1}(T_B+V_B)
\le R_0^{-1}q_2^{\rm ung}+C\epsilon\|u\|^2,
\qquad
T_Y+R^2|Y|^2\le C(H_{\rm ext}+R)
\tag{15}
\]

therefore control every error by $C(q_{\rm ref}+\|u\|^2)$. The constants are uniform in the unbounded child and its spectator representation.

For the recursive map, the child charge obeys (10), the outer momentum has coefficient $e^{-s}$, and the complete external charge has coefficient $e^{s/2}$ under uniform dilation of $C+B$. The recursive child differs from that dilation by $\delta_s(B)$, bounded by $C|s|K_c$. Its change in the longitudinal fast coefficient is $O(|s|K_c/R)$; its change in the linear fast superpotential is bounded by $C|s|K_c|Y|$. Equation (15) controls the former after taking the squared norm, and the latter is bounded multiplication. The residual coefficients (14), including the child Jacobian derivatives, have the same bounds with an additional factor $C|s|$ when anchored at $s=0$. Thus

\[
\sum_\alpha\|(Q_{3,\alpha}(s)-Q_{3,\alpha})u\|^2
\le C|s|^2(q_{\rm ref}[u]+C\|u\|^2)
\le C|s|^2(q_0[u]+C\|u\|^2).
\tag{16}
\]

This argument uses the sum of fast charge squares only as a positive norm bound. It does not require the noncommuting external oscillator to have a common zero mode or the child to be independently physical.

## Regular overlap and global bound

On the regular commuting tube, the leading charge is the sum of the flat slow charge and the three complete root fast charges. Their squared norm sum is controlled by $t_{\rm slow}+q_f$. Fermi geometry changes derivative coefficients by $O_K(R^{-1})$; its fast cost is controlled after squaring by

\[
R^{-2}T_Y\le C R^{-2}H_f+C R^{-1}.
\tag{17}
\]

The nonlinear quadratic-superpotential remainder is $[Y,Y]$, bounded on the tube. The balanced map again multiplies each leading complete fast charge by $e^{s/2}$.

The global SU(3) map first gauge-aligns the binary map with this regular map. Their value difference is $O(|s||Y|^2/R)$ and differential difference is $O(|s||Y|/R)$. The difference of their quadratic superpotentials is consequently bounded by $C_K|s|$, since a commutator with the commuting coordinate costs $O(R)$. Their derivative difference has graph norm controlled by (17) and the slow form. The finite Clifford-frame rotation used to express the alignment has bounded coefficients and inverse-radius derivatives; its additional first-order terms obey the same estimate. Thus blending preserves (16) on regular overlaps.

On coercive transitions the separate bosonic form controls the generic Cartesian estimate. All partition commutators of a first-order charge are bounded multipliers. Localizing the norm of the charge difference and using the undeformed IMS identity gives (1) globally. This is a norm estimate before closure; no infinite fast kinetic expectation is separately extended.

## Closed analytic family

Put $Q=Q_\alpha(0)$ and $B_s=Q_\alpha(s)-Q$ on $\mathcal Q_N=D(Q)$. Equation (1) implies

\[
\|B_su\|\le a_s\|Qu\|+b_s\|u\|,
\qquad a_s+b_s\le C|s|.
\tag{18}
\]

For small $s$, $a_s<1/2$. The graph norms are equivalent, so $Q_\alpha(s)$ is closed on the same domain. Core coefficient holomorphy and the locally uniform bound (1) give holomorphy as a bounded operator $\mathcal Q_N\to\mathcal H_N$ by graph-norm approximation.

The real unitary identity gives on the core, then by holomorphic continuation,

\[
\langle Q_\alpha(\bar s)u,v\rangle
=\langle u,Q_\alpha(s)v\rangle.
\tag{19}
\]

To verify equality of adjoint domains, choose a large real $L$. Self-adjointness of $Q$ and (18) give

\[
\|B_s(Q\pm iL)^{-1}\|\le a_s+b_s/L<1.
\tag{20}
\]

Both signs therefore lie in the resolvent of $Q_\alpha(s)$ and of $Q_\alpha(\bar s)$. The formal adjoint inclusion from (19), together with these surjective resolvents, is an equality. This proves the first assertion in (2), including its domains.

For real $s$, unitary equivalence gives on the core

\[
q_s[u,v]=\langle Q_\alpha(s)u,Q_\alpha(s)v\rangle.
\]

Its holomorphic continuation is

\[
\boxed{q_s[u,v]=\langle Q_\alpha(\bar s)u,Q_\alpha(s)v\rangle,
\qquad u,v\in\mathcal Q_N.}
\tag{21}
\]

Equation (1) extends it from the core to the full form domain. The representation of a closed form and the adjoint-domain equality in (2) show that its associated operator is exactly $Q_\alpha(s)^2$: the form functional in $u$ is $L^2$-bounded precisely when $Q_\alpha(s)v$ belongs to $D(Q_\alpha(\bar s)^*)=\mathcal Q_N$. This proves all of (2).

Likewise the polarized mixed-charge identity extends to the form domain:

\[
\langle Q_\alpha(\bar s)u,Q_\beta(s)v\rangle
+\langle Q_\beta(\bar s)u,Q_\alpha(s)v\rangle
=2\delta_{\alpha\beta}q_s[u,v].
\tag{22}
\]

For $v\in D(H_N(s))$, equation (2) says $Q_\beta(s)v\in\mathcal Q_N$ for every $\beta$. Apply the adjoint identity to (22). This yields (3) as an operator identity on $D(H_N(s))$, without presuming that the compact core is an operator core for every complex square.

## Isolated spectral space

Fix $s$ and a finite-rank Riesz projection $\Pi$ for an isolated spectral value $z_0\ne0$ of $H_N(s)$. Each charge commutes with the resolvent on its domain because its square is $H_N(s)$. More explicitly, if $w^2=z$ and $z$ is in the Hamiltonian resolvent set, the bounded operators

\[
(Q_\alpha(s)\pm w)(H_N(s)-z)^{-1}
\]

provide the inverses of $Q_\alpha(s)\mp w$. The charge-resolvent commutation and contour integration then show that $\operatorname{Ran}\Pi$ is invariant under every charge. The finite restriction $H_\Pi$ is invertible. Choose a holomorphic branch of its square root near $z_0$ and define

\[
\Gamma_\alpha=Q_\alpha(s)|_{\operatorname{Ran}\Pi}\,H_\Pi^{-1/2}.
\tag{23}
\]

Functional calculus and (3) give

\[
\{\Gamma_\alpha,\Gamma_\beta\}=2\delta_{\alpha\beta}I.
\tag{24}
\]

The complex algebra generated by sixteen such Clifford generators is the full matrix algebra on a $256$-dimensional irreducible module $S$. Thus

\[
\operatorname{Ran}\Pi\cong S\otimes M,
\qquad H_\Pi=I_S\otimes h_M.
\tag{25}
\]

This is an algebraic assertion; the nonself-adjoint Riesz space is not assigned an artificial positive Clifford inner product. The fermion parity anticommutes with each charge and commutes with the scalar coordinate deformation. It has equal even and odd dimensions on (25), since any $\Gamma_\alpha$ is an invertible parity-exchanging map. In particular

\[
\operatorname{rank}\Pi=256\dim M,
\qquad \dim\Pi\mathcal H_N^{\rm even}
=\dim\Pi\mathcal H_N^{\rm odd}=128\dim M.
\tag{26}
\]

Spin(9) covariance is also retained: the map is equivariant and the sixteen charges transform as the real spinor. Projection onto a single ordinary type can discard charge partners; (25) concerns the complete physical pole space.

## Spectral scope

At SU(2), the established distorted Fredholm theorem and real-pole correspondence make (26) applicable to every positive physical eigenvalue, with no Jordan part. It also constrains every finite isolated nonreal pole of the actual distorted operator. At SU(3), the companion [global Fredholm theorem](su3-distorted-essential-spectrum.md) identifies the essential channel set and proves the same real-pole correspondence away from positive child point energies. Equation (26) therefore applies to those parent real poles, and to every other finite isolated nonzero pole. At a positive child threshold the distorted operator is essential, so the finite Riesz-space hypothesis is not supplied there.

The charge algebra does not force a pole to lie on the real axis, remove a positive real pole, or set a scalar outgoing width to zero. A one-vector core reduction is not a complete supersymmetry multiplet. Eliminating its remaining charge and rotation partners changes the background and can leave invisible atomic poles. Consequently the first-order structure here must be used on the actual whole spectral space or in an exact compatible source identity, rather than imposed on a truncated scalar core.
