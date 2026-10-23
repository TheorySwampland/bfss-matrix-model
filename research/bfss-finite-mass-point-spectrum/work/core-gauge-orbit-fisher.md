# Gauge-density Fisher cost and an ambient matrix comparison

**Batch 86 continuation.** The [buffered Casimir observation](core-low-casimir-buffered-observation.md) uses the actual adjoint propagation and force column to delete a fixed small color band with error $O(e)+O(e^{-cN})$ at the original source energy $e$, retaining an exact shell-supported Schur correction. The [joint well witness](core-joint-gauge-well-limitation.md) shows that the optimized multiplication potential below remains negative on an actual full-Fock density. A comparison retaining kinetic energy remains open.

## Result and scope

Gauge covariance identifies a genuine part of the actual spatial density derivative with a fermionic unitary-orbit tangent. It therefore supplies a spatial application of nonthermal Bures coercivity without identifying an arbitrary force rotation with a coordinate derivative. The exact denominator is an inverse-inertia-weighted contraction of the actual fourth moment. The full scalar Fisher energy is retained.

This applies both to physical source columns and to the diagonal density of the complete matrix heat kernel. In the latter application, individual kernel columns need not satisfy the physical Gauss constraint. Averaging an arbitrary ambient state over the compact gauge group further gives a family of ordinary matrix form comparisons on the whole ambient Hilbert space. No thermal density approximation or derivative-closeness premise is used.

The pure-vector inertia and color-column algebra was established in [the full inertia source](core-vacuum-inertia-source.md). Its Casimir and radial-removal improvements are accepted here, not claimed as new. The new step is the conditional-density Bures form, its actual covariance subtraction, the heat-density application, and its passage by gauge averaging to an ambient operator inequality. These batch-85 conclusions await independent review.

## Native field and color orbit

Use

$$
d=N^2-1,\qquad h=d^{-1},\qquad n=9d,\qquad
\delta=(Nd)^{-1/2},\qquad
L=-h^2\Delta+2U+2\Phi .
\tag{1}
$$

The full quadratic fermion convention and forces are those of [the nonthermal force theorem](core-nonthermal-force-fisher.md):

$$
\begin{gathered}
\mathcal Q(A)=\frac14\sum_{r,s}c_rA_{rs}c_s,\qquad
F_{ia}=\mathcal Q(\gamma_i\otimes\operatorname{ad}_{t_a}),\\
G_a=\mathcal Q(I_{16}\otimes\operatorname{ad}_{t_a}),\qquad
C_G=\sum_aG_a^2,\qquad
S_F=\sum_{i,a}F_{ia}^2,\qquad
\Phi(y)=\delta\sum_{i,a}y_i^aF_{ia}.
\end{gathered}
\tag{2}
$$

All $16d$ Majoranas and both fermion parities remain. The accepted exact color identity and full row bounds are

$$
\sum_a[G_a,[G_a,\Phi]]=2N\Phi,\qquad
0\le C_G\le24Nd\,I,\qquad
S_F+9C_G\le240Nd\,I .
\tag{3}
$$

These statements follow from the adjoint Casimir and the complete color decomposition in [the low-degree Yukawa calculation](core-low-degree-yukawa.md). They do not require a gauge-singlet fiber vector.

Write $r=|y|$ and let $R_y:\mathbb R^d\to\mathbb R^n$ be the real color-orbit tangent matrix, with columns $(i[t_a,y_i])_i$. Its inertia and norm are

$$
\Lambda_y=R_y^TR_y,\qquad
\lambda_y=\|\Lambda_y\|,\qquad
\mathfrak a_y=\frac dN\lambda_y .
\tag{4}
$$

The pseudoinverse $\Lambda_y^+$ is used only in nonnegative quadratic forms. No positive lower inertia eigenvalue is assumed. The orbit is orthogonal to the radial direction:

$$
R_y^Ty=0,\qquad
(R_yR_y^T)^2\le\lambda_y^2
\left(I-\frac{yy^T}{r^2}\right)
\quad(r>0).
\tag{5}
$$

The sign convention for the color lift can be chosen so that the density tangent is $X_a=i[G_a,\rho]$. Set $O_a=i[G_a,\Phi]$. Its coefficient row is $O=\delta R_y^TF$, with an immaterial common sign if the opposite lift convention is used.

## Actual covariant density

Let $\Psi(y)$ be a form-valued column, possibly with an infinite-dimensional unchanged auxiliary space, and put

$$
\Gamma(y)=\Psi(y)\Psi(y)^*,\qquad
p(y)=\operatorname{Tr}\Gamma(y),\qquad
\rho(y)=\Gamma(y)/p(y)\quad(p>0).
\tag{6}
$$

Assume only the density covariance

$$
\Gamma(gy)=U_g\Gamma(y)U_g^*.
\tag{7}
$$

Consequently $p$ is gauge invariant and, in the weak spatial sense on $p>0$,

$$
D_{R_ye_a}\rho=X_a=i[G_a,\rho].
\tag{8}
$$

A physical column satisfies (7), but it is not necessary that every auxiliary column be physical. This distinction is essential for heat kernels and group-averaged ambient states.

For a trace-zero Hermitian tangent $X$, use

$$
\mathfrak g_\rho(X,X)
=\frac12\sum_{j,k:p_j+p_k>0}
\frac{|X_{jk}|^2}{p_j+p_k},
\qquad \rho=\operatorname{diag}(p_j),
\tag{9}
$$

with the supported limiting convention at singular densities. Polarization gives its real bilinear form. Define the color-orbit metric matrix and the centered observable covariance matrix by

$$
\begin{aligned}
I_{ab}&=\mathfrak g_\rho(X_a,X_b),\\
V_{ab}&=\frac12\operatorname{Tr}\rho
\{O_a-\langle O_a\rangle_\rho,\,
O_b-\langle O_b\rangle_\rho\},\\
\mathscr V_y(\rho)&=\operatorname{Tr}(\Lambda_y V),\qquad
\mu=\operatorname{Tr}\rho\Phi .
\end{aligned}
\tag{10}
$$

Both matrices are positive semidefinite. Their entries involve the actual density, not its Gaussian replacement. In particular $\mathscr V$ uses actual fourth moments of Majoranas as well as actual force means.

The scalar and conditional square decomposition gives

$$
h^2\int\|\nabla\Psi\|_{\rm HS}^2
\ge h^2\int|\nabla\sqrt p|^2
+h^2\int p\sum_{\mu=1}^n
\mathfrak g_\rho(\partial_\mu\rho,\partial_\mu\rho).
\tag{11}
$$

One elementary proof writes $\Psi=\sqrt p\,W$, $\|W\|_{\rm HS}=1$. The scalar cross term has zero real part. For every centered Hermitian observable $A$, $\operatorname{Tr}(A\partial\rho) =2\operatorname{Re}\operatorname{Tr}((\partial W)^*AW)$, so Cauchy and optimization over $A$ give $\mathfrak g_\rho(\partial\rho)\le\|\partial W\|_{\rm HS}^2$. The spectral formula (9) is exactly this quadratic-observable optimization when all Hermitian observables are allowed.

Let $\mathsf G$ be the positive matrix of spatial Bures pairings. Equation (8) says $I=R_y^T\mathsf G R_y$. Hence

$$
\operatorname{Tr}(\Lambda_y^+I)
=\operatorname{Tr}\!\left(
R_y\Lambda_y^+R_y^T\mathsf G\right)
\le\operatorname{Tr}\mathsf G.
\tag{12}
$$

The multiplier $R_y\Lambda_y^+R_y^T$ is the orthogonal projection onto the actual orbit tangent space. It is never differentiated. Stabilizer directions annihilate $X$, so the pseudoinverse in (12) creates no unsupported tangent.

## Exact weighted force test

The finite-dimensional Bures dual inequality is

$$
|\operatorname{Tr}(XA)|^2
\le4\mathfrak g_\rho(X,X)\operatorname{Var}_\rho A.
\tag{13}
$$

Cyclicity and (3) give $|\sum_a\operatorname{Tr}(X_aO_a)|=2N|\mu|$. Diagonalize $\Lambda_y$ on its positive subspace, divide each transformed $X_a$ by the square root of its eigenvalue, and multiply the corresponding $O_a$ by that square root. Applying (13) and then finite Cauchy proves

$$
\boxed{
N^2\mu^2
\le\operatorname{Tr}(\Lambda_y^+I)\,
\mathscr V_y(\rho).
}
\tag{14}
$$

The null-inertia terms have $X_a=0$ and make no contribution. Combining (11)--(14) yields the actual kinetic inequality

$$
\boxed{
h^2\int\|\nabla\Psi\|_{\rm HS}^2
\ge h^2\int|\nabla\sqrt p|^2
+\int p\,\mathscr G_y(\rho),\qquad
\mathscr G_y(\rho)=
\frac{h^2N^2\mu^2}{\mathscr V_y(\rho)} .
}
\tag{15}
$$

If the denominator is zero, (14) forces $\mu=0$; the quotient is then assigned zero. Equation (15) is an unconditional density-covariant estimate. It has no covariance-matching or relative-cumulant hypothesis.

These arguments first apply to smooth finite columns on $p>0$. Truncation of auxiliary columns, scalar regularization of $p$, the variational characterization (13), and the form inequality (11) extend them to the stated form domain. At changing orbit rank, (12) is a bounded measurable projection identity. No derivative of an inertia inverse, or assumption of constant orbit dimension, enters this passage.

## Explicit moment denominator

Let $V_F$ denote the real centered covariance matrix of the complete force row $F$. The actual denominator is exactly

$$
\mathscr V_y(\rho)
=\delta^2\operatorname{Tr}\!\left[
(R_yR_y^T)^2 V_F\right].
\tag{16}
$$

Thus (5) gives an explicit refinement. Write $f_\mu=\operatorname{Tr}\rho F_\mu$, $f_\perp=f-y(y\cdot f)/r^2$, and

$$
c=\frac{\operatorname{Tr}\rho C_G}{Nd},\qquad
s_\Phi=\operatorname{Tr}\rho\Phi^2.
\tag{17}
$$

Then

$$
\begin{aligned}
\mathscr V_y(\rho)
&\le\lambda_y^2
\left[\delta^2\operatorname{Tr}\rho S_F
-\frac{s_\Phi}{r^2}
-\delta^2|f_\perp|^2\right]\\
&\le\lambda_y^2
\left[240-9c-\frac{s_\Phi}{r^2}
-\delta^2|f_\perp|^2\right].
\end{aligned}
\tag{18}
$$

The first line follows by subtracting the radial force variance from the full force covariance trace. In particular, the radial subtraction is $s_\Phi$, not only $\mu^2$. All brackets in (18) are nonnegative. The second line retains the accepted color-column deficit from (3).

Dropping only the last nonnegative subtraction gives

$$
\boxed{
\mathscr G_y(\rho)
\ge
\frac{\mu^2}
{\mathfrak a_y^2(240-9c-s_\Phi/r^2)}.
}
\tag{19}
$$

The same supported convention applies at a zero denominator. The exact denominator (16) is generally sharper than (19). Replacing it by a thermal Wick variance would change the theorem.

On the actual aggregate cap $\sum_i y_i^2\le M_0^2I_N/N$, $\lambda_y\le4M_0^2/N$: expand the commutator norm and bound each of its two cross terms by the aggregate matrix cap. Therefore

$$
\mathfrak a_y\le4\nu_NM_0^2,\qquad
\nu_N=\frac d{N^2},\qquad
\mathscr G_y(\rho)\ge
\frac{\mu^2}{3840\nu_N^2M_0^4}.
\tag{20}
$$

This last sufficient bound is independent of the rank of $\rho$. Its small coefficient is not asserted sufficient for the scalar well.

The [adaptive moment calibration](core-adaptive-moment-calibration.md) gives a different, often stronger conditional route: actual covariance geometry with an explicit relative fourth-moment susceptibility. Equation (15) instead uses only the actual gauge covariance and the exact force test; no such susceptibility bound is presumed.

## Heat-density application

Let $D$ be a bounded gauge-invariant native open set and let $L_D$ be the full ambient Dirichlet matrix operator, without projecting its fermion-position space onto gauge singlets. Its potential is bounded on $D$, and its heat operator is trace class. For $\beta>0$, write $Z_\beta=\operatorname{Tr}e^{-\beta L_D}$ and take the actual purification

$$
\Psi_\beta(y)(z)
=Z_\beta^{-1/2}K_{L_D}(\beta/2;y,z),\qquad
\Gamma_\beta(y)=Z_\beta^{-1}K_{L_D}(\beta;y,y).
\tag{21}
$$

The auxiliary space includes the full endpoint $z$ and its Fock index. Simultaneous covariance of the two kernel endpoints gives (7) for $\Gamma_\beta$. It need not give equivariance of an individual fixed-endpoint column. The kinetic trace is

$$
T_\beta
=\frac{\operatorname{Tr}((-h^2\Delta_D)e^{-\beta L_D})}{Z_\beta}
=h^2\int_D\|\nabla_y\Psi_\beta(y)\|_{\rm HS}^2.
\tag{22}
$$

The first trace is interpreted as the positive kinetic quadratic form. Equation (15) therefore applies to this exact heat density with its actual law $p_\beta(y)\,dy$. There is no midpoint endpoint removed or unweighted bridge substituted.

In particular the exact heat energy satisfies

$$
-\partial_\beta\log Z_\beta
\ge h^2\int_D|\nabla\sqrt{p_\beta}|^2
+\int_Dp_\beta
\left[2U+2\mu_\beta+\mathscr G_y(\rho_\beta)\right].
\tag{23}
$$

This is a differential constraint on the actual matrix heat trace. It is not by itself a closed pressure bound: the actual conditional force covariance and mean still occur. A fixed-endpoint conditional mean kernel from a bridge calculation cannot be substituted into (23) unless its requisite covariance in the variable being differentiated has been established.

## Gauge averaging and ambient matrix form

There is a useful consequence that eliminates the density from a weaker comparison. Let $\psi$ be any ambient full-Fock form vector in $H_0^1(D)$, with no physical Gauss condition. Introduce an auxiliary group coordinate and set

$$
\Psi_{\rm av}(y)(g)=U_g\psi(g^{-1}y),
\qquad dg\ \text{normalized Haar measure}.
\tag{24}
$$

This column has the density covariance (7). Its norm and kinetic energy are exactly those of $\psi$. The expectation of every gauge-covariant multiplication operator is likewise unchanged after integrating in $y$. This follows by the orthogonal coordinate change $y=gz$, retaining $D$ by its gauge invariance.

Define the positive matrix

$$
\mathcal D_y
=240I-\frac{9C_G}{Nd}-\frac{\Phi(y)^2}{r^2}
\succeq0
\qquad(r>0).
\tag{25}
$$

Positivity follows from $S_F-F(y/r)^2\succeq0$ and (3). Equation (19), followed by the elementary scalar conjugate $x^2/b\ge2ux-bu^2$, gives for any real gauge-invariant scalar $u(y)$

$$
\mathscr G_y(\rho)
\ge2u(y)\mu-u(y)^2\mathfrak a_y^2
\operatorname{Tr}\rho\mathcal D_y.
\tag{26}
$$

It is enough initially to take bounded $u$ on $D$; no derivative of $u$ is used. Apply (26) to (24), use the ordinary scalar Hardy inequality on $\sqrt{p_{\rm av}}$, and then undo the group average in the multiplication expectations. This proves the ambient matrix form inequality

$$
\boxed{
-h^2\Delta_D
\ge
\frac{\gamma_N}{r^2}I+2u(y)\Phi(y)
-u(y)^2\mathfrak a_y^2\mathcal D_y,
\qquad
\gamma_N=\frac{(9-2h)^2}{4}.
}
\tag{27}
$$

The Hardy term and the orbit-density term are distinct parts of (11), so no kinetic energy is counted twice. Since all three multiplication coefficients in (27) transform covariantly and $u$ is invariant, the averaging argument is valid on every ambient test vector. The original state itself need not have a covariant conditional density. Bounded measurable invariant $u$ follows by the same inequality; no coordinate derivative or smooth invariant partition is introduced.

For $0\le\theta<1$, retain the unused kinetic fraction explicitly:

$$
\boxed{
\begin{aligned}
L_D\ge{}&(1-\theta)(-h^2\Delta_D)+2U
+2(1+\theta u)\Phi+\frac{\theta\gamma_N}{r^2}I\\
&+\theta u^2\mathfrak a_y^2
\left(\frac{9C_G}{Nd}+\frac{\Phi^2}{r^2}-240I\right).
\end{aligned}
}
\tag{28}
$$

On a bounded domain the right side is a well-defined semibounded Dirichlet form with compact resolvent. The singular positive Hardy term is form bounded, while $\mathfrak a_y=O_N(r^2)$ and $\Phi=O_N(r)$ make the remaining coefficients bounded through the origin. Eigenvalue min--max consequently gives the corresponding heat trace upper comparison. The full joint $C_G$--$\Phi$ matrix remains; those operators are not assumed to commute.

For example, $u=-1/\theta$ at $\theta>0$ cancels the linear Yukawa term but retains its positive square and color term together with the negative scalar coefficient. No sign of the resulting total potential is claimed. On an unbounded domain a constant choice can introduce a negative quartic comparison; the bounded-domain form is the assertion used here.

## Well-scale consequence and limitation

Consider a normalized actual covariant source supported in a shrinking well with $r^2\to3$ and $U\to4$, with $q_L[\Psi]=o(h)$ and $\|(\Phi+2U)\Psi\|^2=O(h)$. These are the specified actual-source hypotheses from [the balance uncertainty](core-balance-graph-uncertainty.md); they are not a capture theorem. They imply

$$
\int p\,\mu\longrightarrow-8,\qquad
\int p\,s_\Phi\longrightarrow64,\qquad
h^2\int\|\nabla\Psi\|_{\rm HS}^2\longrightarrow8.
\tag{29}
$$

Scalar Hardy in the same column gives limiting scalar Fisher lower bound $27/4$. Thus (15) yields the necessary actual fourth-moment constraint

$$
\boxed{
\limsup\int p\,\mathscr G_y(\rho)\le\frac54.
}
\tag{30}
$$

An established lower bound exceeding $5/4$ for this same averaged quantity would exclude that normalized source. Equation (20) alone is much smaller: its well lower bound is only $1/(60M_0^4)$ in the increasing-rank limit. Neither the exact force covariance nor the inertia-dependent denominator has yet been bounded strongly enough on the actual source to contradict (30).

The ambient comparison (28) is a new matrix interface for this remaining task. It retains a genuine force-moment and color response without a Gaussian approximation, but it does not prove the required heat exponent or source avoidance. The original finite-mass positive point-spectrum question remains unresolved.

## Provenance

The unit entry was reread in full for batch 85. The native normalization, full color Casimir identity, force-column inequality, pure-vector inertia algebra and scalar Hardy estimate are accepted own-unit inputs. The conditional Bures argument, actual covariance denominator, heat-diagonal application and gauge-averaged ambient comparison are derived above. The Markdown style skill is applied. No external theorem, numerical certificate, other research unit, forum, AGENTS2.md, old-proof audit, shared metadata edit or commit is part of this note.
