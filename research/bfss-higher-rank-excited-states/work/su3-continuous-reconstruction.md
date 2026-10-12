# SU(3) continuous reconstruction

Date: 2026-10-12. Status: unrestricted channel reduction, including control of the bounded point-child band and the closed high-energy band. The subsequent [coupled escape theorem](su3-coupled-escape.md) uses these estimates to prove the complete all-label SU(3) first moment and finite total point multiplicity on every compact positive energy interval. It uses a weak physical current rather than an independently self-adjoint assembled global channel operator. The estimates below retain their stated energy ranges; the completed first-moment constant is not uniform down to zero. These deductions have not been independently reviewed.

## Result

Fix a finite energy ceiling $E_{\max}$ and an actual physical eigenvector $H_3\psi=E\psi$, with $0<E\le E_{\max}$. There is no angular restriction. In a fixed $2+1$ tube write

$$
\tau\psi=Jf+g,\qquad
f=J^*\tau\psi,\qquad
g=(1-JJ^*)\tau\psi,
\qquad K=H_2-\tfrac12\Delta_y,
\qquad r=\langle y\rangle.
\tag{1}
$$

All coordinate changes, the positive physical half-density, and compact fast cutoffs are included. The full physical radius is comparable to $r$ on this tube. Choose $\Lambda>E_{\max}+1$ and define internal spectral projections

$$
P_{\mathrm b}=\mathbf1_{[0,\Lambda]}(H_2)P_{\mathrm{pp}},\qquad
P_{\mathrm h}=\mathbf1_{(\Lambda,\infty)}(H_2),\qquad
P_{\mathrm o}=\mathbf1_{[0,\Lambda]}(H_2)P_{\mathrm c}.
\tag{2}
$$

They sum to the identity. The subscript $\mathrm b$ denotes the bounded point-child band, not an internal coordinate. The actual estimates below give

$$
\boxed{
\|r^{3/2}g\|+\|r g\|_{D(H_3^{1/2})}
+\|r^{1/2}P_{\mathrm b}f\|+\|rP_{\mathrm h}f\|
\le C_{E_{\max},\Lambda}\|\psi\|.
}
\tag{3}
$$

The same assertions hold on the finite normalized-charge orbit, with one common constant. Zero internal modes are included in $P_{\mathrm b}$. The bounded-energy continuous component $P_{\mathrm o}f$ and its connection to the regular three-singleton coefficient remain to be controlled globally.

Three new inputs distinguish this reduction from an invocation of the decoupled product LAP:

* [Actual continuous source map](su3-continuous-source-map.md) proves the unrestricted complementary bound and an exact decomposition into a bulk source of weight $5/2$ and a retained cutoff commutator of size $r^{-1}$.
* [Regular chart graph comparison](regular-chart-graph-comparison.md) proves actual extraction matching on every fixed regular overlap. Its source cancellation has the required $r^{-5/2}$ rate when the outputs lie in the same fully scalar space. [Overlap transition](su3-overlap-transition.md) records the exact leading density and Clifford identification.
* [Continuous division](su3-continuous-division.md) separates exact on-shell cancellation from a positive position-moment estimate. The existing threshold-uniform center division already permits an arbitrary nonnegative internal operator, including its continuous spectrum.

## Actual source

Let $\zeta_I$ be the finite normalized-charge orbit of $\psi$, and write $f_I=L\zeta_I$. For one physical charge, let $S_\alpha^2=K$ and

$$
F_\alpha=S_\alpha L-LQ_\alpha.
$$

The source-map note gives the actual identity

$$
\boxed{
F_\alpha\zeta_I
=F_{\alpha,I}^{\mathrm{bulk}}+[S_\alpha,\vartheta]f_{+,I},
\qquad
\|r^{5/2}F_{\alpha,I}^{\mathrm{bulk}}\|\le C_{E_{\max}}\|\psi\|.
}
\tag{4}
$$

Here $f_{+,I}$ is extracted with an enlarged cutoff, $\vartheta$ is the internal tube factor, and

$$
\operatorname{supp}d\vartheta
\subset\{\delta_1\le |B|/|y|\le\delta_2\},
\qquad |d\vartheta|\le C/r.
\tag{5}
$$

The fast complement has the first two bounds in (3) without any input moment. Its improved suppression follows from the actual localized eigen-equation, not from a fast gap alone. The retained graph estimates need only

$$
T_B[f]+V_{4,B}[f]\le q_{H_2}[f]+CR\|f\|^2
\quad\text{on }|B|\le\delta R.
\tag{6}
$$

The $R^{1/2}$ graph loss in (6) preserves the required powers in the raw charge blocks. Thus no false global inequality $T_B+V_{4,B}\lesssim H_2+1$ is being used on the low-type continuum.

The corresponding bounded Hamiltonian residual is

$$
G_I=(1+K)^{-1}(K-E)f_I
=S_\alpha(1+K)^{-1}F_\alpha\zeta_I
+(1+K)^{-1}F_\alpha Q_\alpha\zeta_I.
\tag{7}
$$

Both negative-energy regularizers preserve every fixed center-weight space uniformly over the nonnegative internal spectrum. Equations (4)–(5) therefore always give

$$
\|rG_I\|\le C_{E_{\max}}\|\psi\|.
\tag{8}
$$

The stronger $r^{5/2}$ norm requires additional information only for the displayed cutoff term. An individual coefficient has that term even when neighboring charts describe the same physical state.

## Bounded point-child band

Write $b=\langle B\rangle$. The [positive SU(2) eigenfunction theorem](su2-positive-eigenfunction-decay.md) gives finitely many positive point eigenvalues below $\Lambda$, counting multiplicity, and Schwartz regularity of their eigenvectors. The [zero-mode moment theorem](zero-mode-moment.md) puts every zero mode in $D(b^q)$ for $q<5/2$. Restriction of the closed multiplier $b^q$ to the closed zero eigenspace is bounded by the closed graph theorem. Consequently

$$
\boxed{\|b^{3/2}P_{\mathrm b}\|<\infty.}
\tag{9}
$$

This uses a finite positive point band and the separate zero-mode estimate. It does not assert Schwartz decay of a zero mode or a weighted bound on the entire point-spectral projection.

The slow charge has a constant Clifford principal symbol in the original internal and center coordinates. Write

$$
[S_\alpha,\vartheta]
=\sum_j\Gamma_{\alpha j}\,\partial_j\vartheta,
\tag{10}
$$

with the fixed normalization included in the bounded matrices $\Gamma_{\alpha j}$. Individual symbol components can be estimated in the ambient internal Hilbert space, extending $P_{\mathrm b}$ by zero off the physical subspace; only their sum is required to preserve the physical space. For fixed $y$, the adjoint estimate and (5) give

$$
\begin{aligned}
\|P_{\mathrm b}\Gamma_{\alpha j}\partial_j\vartheta(\cdot,y)\|
&=\|\overline{\partial_j\vartheta(\cdot,y)}\,
\Gamma_{\alpha j}^*P_{\mathrm b}\|\\
&\le Cr^{-1-3/2}\|b^{3/2}P_{\mathrm b}\|.
\end{aligned}
\tag{11}
$$

The finite matrices commute with the scalar internal radius. They need not commute with $P_{\mathrm b}$. Integration over $y$ proves

$$
\boxed{
\|r^{5/2}P_{\mathrm b}[S_\alpha,\vartheta]f_{+,I}\|
\le C_\Lambda\|f_{+,I}\|.
}
\tag{12}
$$

Thus the retained boundary source is controlled after projection onto this child band, even though neither $P_{\mathrm b}\vartheta=\vartheta P_{\mathrm b}$ nor internal support of $P_{\mathrm b}f$ is asserted.

The full internal energy projection $P_{\mathrm b}$ commutes with every slow charge, $K$, and the center weight. Applying it to (7), then using (4), (12), and the center-weight regularizers, gives

$$
\|r^{5/2}P_{\mathrm b}G_I\|
\le C_{E_{\max},\Lambda}\|\psi\|.
\tag{13}
$$

The established threshold-uniform division estimate, valid for every nonnegative child, is

$$
\|r^{1/2}u\|
\le C_9(1+E)\left\|r^{5/2}(1+K)^{-1}(K-E)u\right\|.
\tag{14}
$$

Equations (13)–(14) prove the $P_{\mathrm b}f$ bound in (3), including when $E$ equals one of the child point energies. No internal-threshold exclusion occurs. The internal position moment of this coefficient is also controlled by (9), so restoring a tube cutoff does not introduce an uncontrolled internal tail.

## Closed high-energy band

For $a>\Lambda$ and $t=|p|^2/2$, define

$$
m_E(a,p)=\frac{1+a+t}{a+t-E}
=1+\frac{1+E}{a+t-E}.
\tag{15}
$$

The gap $a-E>1$ implies uniform bounds on $m_E$ and its first $p$ derivatives for $0<E\le E_{\max}$. In an internal spectral representation and center Fourier variables, the Hilbert-valued product rule therefore proves

$$
\|r\,m_E(H_2,D_y)P_{\mathrm h}v\|
\le C_{E_{\max},\Lambda}\|rv\|.
\tag{16}
$$

The multiplier is an exact inverse on this band:

$$
P_{\mathrm h}f_I
=m_E(H_2,D_y)P_{\mathrm h}G_I.
\tag{17}
$$

Equations (8), (16), and (17) prove $rP_{\mathrm h}f_I\in L^2$ with the bound in (3). This includes both point and continuous internal spectrum above $\Lambda$. No internal spatial localization is assumed after applying the spectral projection.

## Open continuous component

The only unresolved internal band is now $P_{\mathrm o}f$. The source-map note strengthens the decoupled continuous estimate to the full slow radius

$$
\rho_s=(1+|B|^2+|y|^2)^{1/2}:
\qquad
\sup_{E\in I,\ 0<|\epsilon|\le1}
\|\rho_s^{-s}(K-E-i\epsilon)^{-1}P_c\rho_s^{-s}\|<\infty
\tag{18}
$$

for $I\Subset(0,\infty)$ and $s>1/2$. Its proof combines an outer-weight bound at low internal energy with an internal-weight bound on the complementary band; bounded ratios of position weights give (18). It covers the internal zero-energy strip.

On (5), $\rho_s\asymp r$. Thus the actual cutoff source enters the dual space in (18) for $1/2<s<1$, since $\rho_s^s r^{-1}$ is bounded outside the inner radius. The charge regularization in (7) preserves these source weights. This is genuine source admission, not merely a decoupled spectral assertion.

It gives no positive output moment. Multiplication by $r^{-1}$ is unbounded from $L^2_{-s}$ to $L^2_s$ on the overlap because its conjugated multiplier is $r^{2s-1}$. Therefore the LAP also does not make this term a small perturbation on its output space. The exact incoming/outgoing cancellation for an $L^2$ coefficient, proved in the division note, does not change this norm issue.

## What the overlap comparison proves

On a fixed regular three-center overlap, let $T_j$ be the doubly extracted nested maps, transported to one eighteen-dimensional Cartan coordinate and Clifford frame, and let $T_*$ be the regular scalar extraction. The actual graph comparison is

$$
\|(T_j-T_*)u_R\|
\le CR^{-3/2}\|u_R\|+CR^{-2}q_3[u_R]^{1/2}.
\tag{19}
$$

The leading oblique slice transformation and its half-density must first be included exactly; it is generally of order one. The remaining nonlinear coordinate displacement is quadratic in the fast variable, and Gaussian moments give (19). This is an actual graph estimate, not a small operator norm for translation on unrestricted $L^2$.

For a common scalar partition $\sum_j\eta_j=1$, the principal cutoff terms satisfy the exact identity

$$
\sum_j[S_*,\eta_j]T_ju_R
=\sum_j[S_*,\eta_j](T_j-T_*)u_R.
\tag{20}
$$

Since $d\eta_j=O(R^{-1})$, (19) gives an $R^{-5/2}$ mass term and an $R^{-3}$ charge-form term. The actual eigenfunction localization identity makes these terms summable at source weight $5/2$. The subprincipal chart-symbol error has the same bound. For a squared partition, (20) is replaced by $\sum_j\eta_jd\eta_j=0$ with the same additional factor in the assembled source.

This proves cancellation after every output in the sum has been placed in the common fully scalar target. It does not remove the separate source $[S_\alpha,\vartheta]f_+$ from a singly extracted coefficient in the full SU(2) child Hilbert space.

## Assembly still needed

The distinction persists even with identical free channels. Take a nonconstant angular squared partition $\sum_j\eta_j^2=1$, one free charge $S$, and a scalar coefficient $u$. The reconstructed source vanishes exactly:

$$
\sum_j\eta_j[S,\eta_j]u=0.
\tag{21}
$$

Nevertheless its direct-sum norm is

$$
\sum_j\|r^{5/2}[S,\eta_j]u\|^2
=\frac12\int r^5\sum_j|d\eta_j|^2|u|^2,
\tag{22}
$$

which requires an $r^{3/2}$ boundary coefficient and does not vanish. Applying a division theorem separately to the cut coefficients sees (22), not (21). An actual global coefficient or an operator on the compatible overlap quotient is what allows the cancellation to enter the equation.

In SU(3), the three collision collars have different full SU(2) child spaces. Their common scalar restriction agrees by (19), but a singly extracted child coefficient also contains its internal fast complement. A complete first-moment argument must therefore supply one of the following concrete constructions:

* A closed assembled comparison operator with a common domain, actual intertwining source of the required weight, and a weighted division estimate for that operator.
* A global resolvent or propagation estimate whose summed commutator cancels the principal partition source before individual channel norms are taken, together with a positive-moment gain.

The [adapted-channel analysis](su3-adapted-channel-obstruction.md) identifies the corresponding Mourre issue: individual conic identification defects times dilation need not be compact even in the free duplicated-channel example. The summed commutator, or sufficient differentiated complementary reconstruction, must be estimated. Local chart matching does not by itself prove that global operator statement.

A covariant derivative suggests a possible route to the latter estimate. For the exact untruncated scalar fast projection $P$, put $D_j=\partial_j+[P,\partial_jP]$. Then $[D_j,P]=0$, and $H_{\mathrm{fast}}P=0$ implies $[D_j,H_{\mathrm{fast}}]P=0$. These oscillator identities remove one leading differentiated vacuum term. They do not establish uniform form control of $[D_j,H_3]$ for the actual moving-slice Hamiltonian, or the required retained slow $H^2$ bound. The current fixed-radius domain statement and parameter derivatives of a known fast section do not supply either estimate for the unknown complementary vector. No differentiated closure is used here.

The reduction (3) and local cancellation (20) are actual progress toward low-superspin reconstruction. They leave only the bounded-energy continuous child and its common scalar end, rather than an uncontrolled point-child band or a missing local kinetic estimate. The global assembly and positive-moment estimate remain open, so this batch does not extend the whole-SU(3) first-moment or finite-point-multiplicity theorem to $\kappa_3\le6$.
