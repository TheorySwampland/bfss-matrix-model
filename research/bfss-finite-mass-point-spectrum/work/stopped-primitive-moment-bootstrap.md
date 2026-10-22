# Primitive moment bootstrap and the full connection source

Batch 75 continuation: the [shrinking-band resonant map](stopped-resonant-source-map.md) uses this fixed-state regularity to isolate the only joint polarization requiring the second source power. The remaining continuous-band source still needs a uniform bound near zero energy; finiteness of all the weights below does not supply it.

## Result and scope

Every positive point energy outside the exact proper-child point threshold set has a Schwartz eigenspace. The new step is a moment bootstrap through the complete inherited connection current, rather than a further estimate on scalar angular cutoffs.

Let $\rho=(1+|X|^2)^{1/2}$ on the physical space, and retain the exact threshold set $\mathcal T_N^{\rm pp}$ from the [compact-retention theorem](stopped-compact-retention.md). For every fixed $\beta\ge1/2$, the implication is

$$
\boxed{
\begin{gathered}
h_N\Psi=E\Psi,\qquad E>0,\qquad
\rho^{\beta-1/2}\Psi\in L^2,\qquad
\rho^\beta\Psi\notin L^2\\
\Longrightarrow\qquad E\in\mathcal T_N^{\rm pp}.
\end{gathered}}
\tag{1}
$$

The input may be organized into its finite Clifford cyclic multiplet. The moment hypotheses are preserved by that operation at the lower exponent used in (1).

Starting with $\beta=1/2$ and increasing $\beta$ by half-integer steps proves

$$
\boxed{
E\in\mathcal P_N\setminus\mathcal T_N^{\rm pp}
\quad\Longrightarrow\quad
\ker(h_N-E)\subset\mathcal S(\mathbb R^{9(N^2-1)};F_N).
}
\tag{2}
$$

The physical gauge restriction is understood. The eigenspace is finite dimensional by the preceding off-threshold result. No assertion of spectral isolation is made.

Consequently the complete canonical source $g_\alpha=e_\alpha-B_\alpha\eta$ of a primitive point state has every fixed polynomial total-position weight, including the previously missing $5/2$ weight. The entire $B_{{\rm aux},\alpha}+HB_{0,\alpha}H^*$ is retained. This is a finiteness and domain improvement. The estimates have no uniformity as primitive energies approach zero or as rank grows, and they do not give a small coefficient for the intrinsic connection.

There is a separate physical spectral consequence. At fixed rank, the normalized Ward leakage of any bounded-energy orthonormal primitive sequence escapes to arbitrarily high physical Hamiltonian energies. Thus the large leakage cannot be interpreted as a large low-energy channel source merely from its norm.

This is a seventy-fourth-batch forward derivation, pending independent review. The exact entry was reread in full. The accepted inputs are the [physical weak multiplier form](physical-virial-domain.md), [total-coordinate Euler transport](stopped-free-clifford-transport.md), [weighted point-packet comparison](stopped-weighted-charge-control.md), [complete compact-retention descent](stopped-compact-retention.md), and [finite-moment Ward compression](stopped-finite-moment-point.md). Their unchanged conclusions are used at their stated interfaces. The new work is the ordered weighted Euler extension, the lower-moment bound on the full inherited current, the resulting bootstrap, and the physical spectral consequence. No external source, forum, partner unit or numerical research calculation is used.

## Weighted Euler graph

Write $Q=Q_\alpha=D_\alpha+M_\alpha$, $Q^2=h_N$, $\nu=1/2$, and

$$
C_\alpha=c_\alpha(X),\qquad
A_{
\rm ph}=-i(X\cdot\nabla+D_N/2),\qquad D_N=9(N^2-1).
\tag{3}
$$

The accepted physical identities and weak form bound are

$$
\begin{aligned}
\{Q,C_\alpha\}&=2\nu A_{\rm ph},\\
[h_N,C_\alpha]&=-2i\nu(Q-3M_\alpha),\\
|M_\alpha[u,v]|&\le c_N\|u\|_Q\|v\|_Q,
\qquad \|u\|_Q^2=\|u\|^2+\|Qu\|^2.
\end{aligned}
\tag{4}
$$

For every real smooth compactly supported energy filter $b$ and every fixed real $p$,

$$
\boxed{
\rho^{p-1}A_{\rm ph}b(h_N)\rho^{-p}
\text{ is bounded.}
}
\tag{5}
$$

The preceding unweighted radial graph estimate is the case $p=0$. Here is the ordered extension needed for the bootstrap.

The accepted finite-propagation smooth charge calculus gives fixed polynomial radial conjugations of the charge resolvents, with their charge graph norms. Their constants have only a finite-order dependence on the nonreal spectral parameter for each fixed $p$, which is sufficient for smooth functional calculus. A scalar radial multiplier commutes with the multiplication form $M_\alpha$ on the compact physical core. Thus the same conjugations preserve the weak commutator sandwiches. For instance, with $R_z=(Q-z)^{-1}$, the compact-core identity

$$
\rho^pR_zM_\alpha R_z\rho^{-p}
=(\rho^pR_z\rho^{-p})M_\alpha
 (\rho^pR_z\rho^{-p})
\tag{6}
$$

extends as a bounded form sandwich by (4). The adjoint left factor has the corresponding conjugation with exponent $-p$ and conjugate spectral parameter, so both sides of the form are controlled in $D(Q)$. Bounded radial truncations first justify (6); the weighted graph estimates give its limit. This does not assert invariance of $D(Q)$ under an arbitrary unbounded position weight.

Apply this argument to the weak commutator $i[Q,A_{\rm ph}]=Q-3M_\alpha$ and to the second identity in (4), expressing Hamiltonian resolvents through charge resolvents when needed. Smooth functional calculus then gives

$$
[A_{\rm ph},d(h_N)],\quad [C_\alpha,d(h_N)]
\quad\text{bounded under every fixed radial conjugation.}
\tag{7}
$$

Choose $d=1$ on the support of $b$ and put $J_\alpha=[C_\alpha,d]$. Since $Q$ commutes with the filters,

$$
\{Q,J_\alpha\}=2\nu[A_{\rm ph},d],\qquad
QJ_\alpha b=2\nu[A_{\rm ph},d]b-J_\alpha Qb.
\tag{8}
$$

Every term in the second identity has the same fixed radial conjugations. Finally,

$$
2\nu A_{\rm ph}b
=QdC_\alpha b+QJ_\alpha b+C_\alpha Qb.
\tag{9}
$$

The bounded filtered charge has radial order zero, $C_\alpha$ has growth order one, and the middle term is bounded under radial conjugation by (8). This proves (5), including its distributional derivative and closed graph interpretation. No ordinary full-gradient estimate for $b(h_N)$ has been inserted.

## Ordered module on the actual forest

Retain the original complete maps, smooth physical filters and source:

$$
\begin{gathered}
\eta=F\Psi,\qquad Z=Fb,\qquad
\Pi=Fa^2F^*,\qquad K=I-\Pi,\\
(T_\alpha+B_\alpha)F-FQ_\alpha=E_\alpha,\qquad
B_\alpha=B_{{\rm aux},\alpha}+HB_{0,\alpha}H^*.
\end{gathered}
\tag{10}
$$

The filters equal one on the point energy where appropriate. The output total radius is denoted by $\Omega$, with a fixed positive floor. An operator has order $s$, written $\mathcal R_s$, when every fixed conjugation $\Omega_{\rm out}^{p+s}L\Omega_{\rm in}^{-p}$ used below is bounded. Constants may depend on rank, filters, the fixed forest and the finitely many exponents; they do not depend on the weight truncation.

The accepted ordered module gives

$$
\begin{gathered}
F,\Pi,Z\in\mathcal R_0,\qquad B_\alpha Z\in\mathcal R_1,\qquad
\Pi B_\alpha Z\in\mathcal R_{5/2},\\
KZ,\ T_\alpha KZ\in\mathcal R_{3/2},\qquad
E_\alpha b\in\mathcal R_{5/2}.
\end{gathered}
\tag{11}
$$

For $T_\alpha KZ$, use the exact corrected-charge identity, retaining the strong $[T+B,\Pi]$ term and the entire $BKZ$. This is the same normal graph identity used in the accepted compatible current, with bounded physical energy input.

Two ordered Euler consequences will be used:

$$
AZ\in\mathcal R_{-1},\qquad
[A,\Pi]\in\mathcal R_0,\qquad
AKZ\in\mathcal R_0,
\tag{12}
$$

where $A$ is total canonical dilation on each actual output product.

For the first two, the raw Euler defect $X_A=AF-FA_{\rm ph}$ has order zero. Its scalar, gate and Gaussian Euler rows have the same retained/removed radial covariance as the original extraction kernel; differentiation in the Euler direction changes the bounded scalar coefficients or inserts the already controlled fixed Gaussian moments. Conjugation by a fixed radial power preserves their row and column bounds. Telescoping the finite forest preserves this property. Thus (5) and $AF=FA_{\rm ph}+X_A$ give the first statement. The exact identity

$$
[A,\Pi]
=X_Aa^2F^*-Fa^2X_A^*+F[A_{\rm ph},a^2]F^*
\tag{13}
$$

gives the second by (7). This is an ordered extension of the actual Euler row, not a replacement of the extraction by an isometry.

For the third statement, the canonical Schrödinger form, nonnegative quartic potential and linear Yukawa bound imply, on each fixed pattern,

$$
\|\nabla v\|^2\le C_N\bigl(\|T_\alpha v\|^2
+\|\Omega^{1/2}v\|^2\bigr).
\tag{14}
$$

Apply (14) to $\Omega^{p+1}KZ\rho^{-p}u$, first with bounded radial truncations. The two order-$3/2$ graph bounds in (11), and the first-order product rule, control its right side. Therefore $\nabla KZ\in\mathcal R_1$. Multiplying by the total coordinate gives $AKZ\in\mathcal R_0$. The loss of one half power in this ordinary-gradient step is included; no stronger order-$3/2$ ordinary stopped gradient is assumed.

## Lower-moment bound for the complete inherited current

Fix $\beta\ge1/2$ and put $p=\beta-1/2$. Use

$$
w_{L,\beta}(t)=\left(\frac{Lt}{L+t}\right)^\beta,
\qquad W_L=w_{L,\beta}(\Omega),\qquad h_L=W_L^2,
\qquad A_{h,L}=W_LAW_L=\frac12\{h_L,A\}.
\tag{15}
$$

All symbol bounds below are uniform in $L$. The function $h_L$ has order $2\beta$, and its $k$th radial derivative has order $2\beta-k$. The actual smooth-filter commutator and radial covariance therefore give

$$
[h_L,\Pi]\in\mathcal R_{1-2\beta}.
\tag{16}
$$

For clarity, the leading loss in (16) comes from a first radial difference across the smooth physical filter; its rapid radial off-diagonal decay pays the remaining differences. The raw extraction changes squared total radius only by its controlled removed fast variables and has the stronger two-power covariance. This same first-difference proof works for every fixed $\beta$, using the uniform symbol bounds in (15).

Equations (12), (15) and (16) imply

$$
\begin{aligned}
A_{h,L}Z&\in\mathcal R_{-2\beta-1},\\
A_{h,L}KZ&\in\mathcal R_{-2\beta},\\
[A_{h,L},\Pi]Z&\in\mathcal R_{-2\beta}.
\end{aligned}
\tag{17}
$$

In the last line expand $[A_{h,L},\Pi]=h_L[A,\Pi]+[h_L,\Pi]A-\tfrac i2[\operatorname{Eul}(h_L),\Pi]$ in precisely that order. The middle term uses $AZ\in\mathcal R_{-1}$.

Insert $I=\Pi+K$ only in the first slot of the actual connection pairing. Its exact three-term identity is

$$
\begin{aligned}
\langle B_\alpha\eta\Gamma_\alpha,A_{h,L}\eta\rangle
={}&\langle\Pi B_\alpha\eta\Gamma_\alpha,A_{h,L}\eta\rangle\\
&+\langle B_\alpha\eta\Gamma_\alpha,A_{h,L}K\eta\rangle\\
&+\langle B_\alpha\eta\Gamma_\alpha,[A_{h,L},\Pi]\eta\rangle.
\end{aligned}
\tag{18}
$$

The paired orders are respectively $3/2-2\beta$, $1-2\beta$ and $1-2\beta$. An ordered quadratic form of order $-2p$ is bounded by $C\|\rho^p\Psi\|^2$, since $\rho^{-p}L\rho^{-p}$ is bounded. The first order is stronger than $-2p=1-2\beta$. Consequently

$$
\boxed{
\left|-2q\operatorname{av}_\alpha\operatorname{Im}
\langle B_\alpha\eta\Gamma_\alpha,W_LAW_L\eta\rangle\right|
\le C_{N,q,\beta}\|\rho^{\beta-1/2}\Psi\|^2.
}
\tag{19}
$$

This is the needed improvement of the inherited total Euler current. It contains the entire mixed $HB_{0,\alpha}H^*$ in every term of (18). There is no estimate of $T_\alpha B_\alpha\eta$, no insertion of a stopped projection into $B$, and no assertion that $W_LB_\alpha W_L^{-1}$ is Hermitian.

For each fixed $L$, $W_L$ is bounded and the original one-power connection norm permits removal of spatial cutoffs in the current. The ordered form bounds then make the resulting constant independent of $L$. This order of limits is retained in the normalized argument below.

## Weighted Gram and point-origin residual

Assume $U_p:=\|\rho^p\Psi\|<\infty$, with $p=\beta-1/2$. Let $W_{0,L}=w_{L,\beta}(\rho)$ on the physical space. There is the stronger comparison

$$
\boxed{
\left|\|W_LF\Psi\|^2-\|W_{0,L}\Psi\|^2\right|
\le C_\beta U_p^2.
}
\tag{20}
$$

To see the lower bound, use a smooth physical filter $c=1$ at $E$, write $v_L=W_{0,L}\Psi=cv_L+[W_{0,L},c]\Psi$, and use the positive actual Gram defect $D=I-F^*F$. The filter commutator costs only moment $\beta-1$. The filtered defect $cDc\in\mathcal R_{3/2}$ gives

$$
\|D^{1/2}cv_L\|^2
\le C\|\rho^{-3/4}v_L\|^2
\le C\|\rho^{\beta-3/4}\Psi\|^2
\le C U_p^2.
\tag{21}
$$

Positivity and the triangle inequality bound the complete $\|D^{1/2}v_L\|$ without an unknown weighted mass. The covariance difference $W_LF-FW_{0,L}$ has order $2-\beta$; its quadratic cross term costs moment $\beta-1$, also below $p$. These statements give (20), including the upper bound. Thus if the physical $\beta$ moment diverges,

$$
X_L:=\|W_L\eta\|^2\longrightarrow\infty,
\qquad \frac{\|W_{0,L}\Psi\|^2}{X_L}\longrightarrow1,
\qquad \xi_L=\frac{W_L\eta}{\sqrt{X_L}}
\tag{22}
$$

escapes every fixed total-radius ball.

The unchanged complete point equation gives

$$
\begin{aligned}
\mathfrak b_{\alpha,L}&=W_LB_\alpha\eta/\sqrt{X_L},\\
e^W_{\alpha,L}&=W_Le_\alpha/\sqrt{X_L},\\
g_{\alpha,L}&=[T_\alpha,W_L]W_L^{-1}\xi_L
=-i a_{\beta,L}(\Omega)C_\alpha\xi_L,\\
a_{\beta,L}(t)&=\frac{\beta L}{t^2(L+t)}\ge0,\\
\Delta_{\alpha,L}&=(T_\alpha-q\Gamma_\alpha^R)\xi_L
=e^W_{\alpha,L}-\mathfrak b_{\alpha,L}+g_{\alpha,L}.
\end{aligned}
\tag{23}
$$

The same ordered source bounds now give

$$
\begin{gathered}
\|\Omega\mathfrak b_L\|_{\rm rms}\le C_\beta,
\qquad \|\mathfrak b_L\|_{\rm rms}\le C_\beta U_p/\sqrt{X_L}\to0,\\
\|\Omega e_L^W\|_{\rm rms}\le C_\beta U_p/\sqrt{X_L}\to0,
\qquad \|\Omega g_L\|_{\rm rms}\le C_\beta,\\
\boxed{\|\Omega^{1/2}\Delta_L\|_{\rm rms}
\le C_\beta U_p/\sqrt{X_L}\longrightarrow0.}
\end{gathered}
\tag{24}
$$

For example the connection contribution in the last line costs $\Omega^{\beta-1/2}$ on the physical input, exactly the available moment. The original point error is stronger. The weight commutator costs the same moment because $|\nabla W_L|\le C_\beta\Omega^{\beta-1}$. For the first estimate, uniform truncated-weight conjugation of the order-one connection, together with (20), controls its ratio to $X_L$. Every fixed derivative of $a_{\beta,L}$ obeys $|\partial_t^ka_{\beta,L}(t)|\le C_{\beta,k}t^{-2-k}$.

These are the complete normalized point-origin estimates needed by the compact-retention construction; its input was not an arbitrary Weyl sequence.

## Exact threshold consequence of moment failure

Apply the accepted growing identity-core construction to $\xi_L$, retaining its identity row, refined row, all old free coordinates, and the original inherited kernels. Its auxiliary map and module estimates do not depend on the exponent of the external radial weight. The additional points required to use that construction are now verified explicitly.

* The half-weighted residual in (24) gives the same off-band charge and ordinary-gradient convergence after a smooth internal energy filter. Thus the bounded canonical input and all fixed-parameter identity-core graph estimates remain valid.
* The inherited total Euler current, divided by $X_L$, tends to zero by (19). Transport to old and new free directions uses the same ordered source pairings and remaining-stopped radius estimate as before. No total-radius weight is added to an internal refinement error.
* The new radial weight source has precisely the form in (23). Its coefficient is nonnegative and has the same order-minus-two derivative estimates. In the radial Ward calculation, its leading contribution is still the favorable term $-\nu\|\sqrt{a_{\beta,L}}A_F\rho_L\|^2$. The stopped cross term is controlled by the same arbitrarily small terminal geometry. Changing $\beta$ changes constants, not this sign or the limit order.
* The physical test remains the actual pullback $b_{\rm ph}F^*W_L(A_z+K_J^*A_uK_J)W_LFb_{\rm ph}$. At fixed $L$ it has exactly the previously justified cutoff meaning. The original point error vanishes after normalization by (24).

Therefore the same diagonal limit, first in the weight truncation, then in the growing identity core and finally in the small geometry parameters, produces actual point-origin canonical packets with

$$
\|\rho_n\|\to1,\qquad
\|\nabla_F\rho_n\|\to0,\qquad
\|r_s(T'_\alpha-q\Gamma_\alpha^R)\rho_n\|_{\rm rms}\to0.
\tag{25}
$$

The rank-$N$ no-split rows vanish by total-radius escape at each fixed identity-core size. The accepted finite observation then gives a nonzero compact internal observation at the exact energy $q^2=E$ on a pattern with only proper stopped factors. Spectral Fubini on its tensor factors gives an actual tuple of child point energies summing to $E$, rather than only membership in the closure of their sum set. This is $E\in\mathcal T_N^{\rm pp}$, proving (1).

The positivity $E>0$ is essential in this last finite descent: it prevents all retained energy from terminating in the zero-dimensional stopped factor. Nothing here asserts Schwartz regularity of a threshold zero state.

## Induction and Schwartz domain

For any $s\ge0$, a finite $\rho^s$ moment of a point vector is invariant under every physical charge. Indeed, bounded radial truncations of $w=\rho^s$ obey the exact eigenstate IMS identity, and the product rule gives

$$
\|wQ_\alpha\psi\|
\le\sqrt E\,\|w\psi\|+2\sqrt\nu\,\||\nabla w|\psi\|.
\tag{26}
$$

The derivative is bounded by $C_s\rho^{s-1}\le C_s\rho^s$. Fatou gives the invariant moment domain. The finite Clifford cyclic span therefore supplies a full multiplet with the lower moment in (1), and contains the original vector whose next moment is being tested.

Let $E\notin\mathcal T_N^{\rm pp}$. Starting from the unweighted norm, (1) with $\beta=1/2$ gives the half moment. The same implication at $\beta=1,3/2,\ldots$ gives

$$
\rho^m\psi\in L^2\quad\text{for every }m\ge0
\quad\text{and every }\psi\in\ker(h_N-E).
\tag{27}
$$

All ordinary derivatives follow from the exact Schrödinger equation

$$
-\nu\Delta\psi=(E-V_B-V_F)\psi.
\tag{28}
$$

The coefficients are finite matrices of polynomials of degree at most four. Equation (27) puts the right side of (28) in every polynomially weighted $L^2$ space. Integration by parts with bounded weight truncations first gives every weighted first derivative; the Cartesian elliptic estimate then gives every weighted second derivative. Differentiating (28) and repeating gives every fixed weighted derivative of every order. Sobolev embedding at the fixed finite ambient dimension gives a Schwartz representative. This proves (2).

For a fixed eigenspace each moment map is bounded by the closed graph theorem, and that eigenspace is already finite dimensional. The proof supplies no common bound as $E$ varies toward zero. An orthonormal sequence of individually Schwartz vectors can still escape spatially, and the preceding primitive escape mechanism is not contradicted.

## Complete canonical source at every polynomial weight

For a primitive point multiplet use the unchanged actual equation

$$
(T_\alpha-q\Gamma_\alpha^R)\eta
=g_\alpha,
\qquad
\eta=F\Psi,
\qquad
g_\alpha=e_\alpha-
(B_{{\rm aux},\alpha}+HB_{0,\alpha}H^*)\eta.
\tag{29}
$$

The ordered estimates $F\in\mathcal R_0$, $B\in\mathcal R_1$, and $E b\in\mathcal R_{5/2}$, together with (27), now imply

$$
\boxed{
\|\Omega^s\eta\|+
\|\Omega^sB\eta\|_{\rm rms}+
\|\Omega^sg\|_{\rm rms}<\infty
\qquad(s\ge0).
}
\tag{30}
$$

In particular the full source, not just its tangent compression or a scalar-cutoff contribution, has the $5/2$ weight. This is the new intrinsic-source consequence.

On any fixed canonical pattern with released free coordinate $z$, set $\zeta=(1+|z|^2)^{1/2}$. Since $\zeta\le\Omega$, the accepted [threshold-uniform product-charge division](threshold-uniform-charge.md) applies to the actual complete source in (29). A stopped projection $P_I=\mathbf1_I(H_s)$ commutes with this free-coordinate weight, so

$$
\|\zeta^{5/2}P_Ig\|\le\|\zeta^{5/2}g\|<\infty.
\tag{31}
$$

The source remains $P_I(e-B\eta)$, with the entire original coefficient on its right. No commutation of $P_I$ with the total-radius weight or with a mixed kernel is used. The division estimate is therefore legitimate even at an internal threshold, but its right side is not uniformly bounded over primitive energies. Bounding it by a higher moment of $\eta$ cannot close a lower-moment estimate by itself.

## Untruncated Ward relation and physical spectral escape

The Schwartz conclusion also gives an exact operator-domain form of the coordinate Ward identity. For a normalized primitive vector, let

$$
R_\alpha=M_\alpha\psi-\frac13Q_\alpha\psi,
\qquad \ell=\|R_\alpha\|^2,
\qquad P_E=\mathbf1_{\{E\}}(h_N).
\tag{32}
$$

Now $C_\alpha\psi\in D(h_N)$ and

$$
\boxed{(h_N-E)C_\alpha\psi=6i\nu R_\alpha.}
\tag{33}
$$

The reduced spectral inverse at the embedded energy is thus defined on this particular source:

$$
\boxed{
(h_N-E)^{-1}_{\rm red}R_\alpha
=\frac1{6i\nu}(I-P_E)C_\alpha\psi\in L^2.
}
\tag{34}
$$

The notation denotes multiplication by $(\lambda-E)^{-1}$ off the singleton in the spectral representation, not a bounded resolvent near $E$. In particular

$$
\int_{\lambda\ne E}\frac{d\mu_{R_\alpha}(\lambda)}{|\lambda-E|^2}
=\frac{\|(I-P_E)C_\alpha\psi\|^2}{36\nu^2}<\infty.
\tag{35}
$$

For any other physical point vector $\phi$ of energy $E'\ne E$, without requiring a position moment of $\phi$, (33) gives

$$
\langle\phi,M_\alpha\psi\rangle
=\frac{E'-E}{6i\nu}\langle\phi,C_\alpha\psi\rangle.
\tag{36}
$$

There is also a complementary high-energy constraint that already holds for every finite-half-moment point vector. The weak multiplier bound (4), identified with the actual $M_\alpha\psi\in L^2$ by compact-core approximation, gives

$$
\|(h_N+1)^{-1/2}M_\alpha\psi\|^2\le c_N^2(E+1).
\tag{37}
$$

The accepted full-eigenspace compression is $P_EM_\alpha\psi=Q_\alpha\psi/3$. Spectral orthogonality therefore gives

$$
\boxed{
\int\frac{d\mu_{R_\alpha}(\lambda)}{\lambda+1}
\le C_{N,E}:=c_N^2(E+1)-\frac{E}{9(E+1)}.
}
\tag{38}
$$

Since $\ell>0$, the right side is positive. For every $\Lambda\ge0$,

$$
\boxed{
\frac{\|\mathbf1_{[0,\Lambda]}(h_N)R_\alpha\|^2}{\ell}
\le\frac{(\Lambda+1)C_{N,E}}{\ell}.
}
\tag{39}
$$

At fixed rank a bounded-energy orthonormal primitive sequence has $\ell_j\to\infty$, by the preceding bosonic compactness result. Equation (39) proves that its normalized leakage spectral measure escapes every bounded interval of the physical Hamiltonian. A median physical energy is at least $\ell_j/(2C_{N,E_j})-1$. For the primitive Schwartz states the first spectral moment is finite, and Cauchy--Schwarz gives the additional bound

$$
\boxed{
\frac{\langle R_\alpha,h_NR_\alpha\rangle}{\ell}
\ge\frac{\ell}{C_{N,E}}-1.
}
\tag{40}
$$

This is compatible with fast supersymmetric cancellation: a quadratic multiplier acting on a fast vacuum can create a high-energy fast excitation even when the original full charge is small. The fixed-rank form constant $c_N$ is not a useful rank-uniform mass-window constant. Thus (39) cannot be converted into an increasing-rank exclusion by substituting the new bosonic filling bound alone.

## Remaining gap

The primitive branch now has a stronger exact domain: all position moments, all ordinary derivatives, the untruncated Ward source relation, and a complete intrinsic canonical source with every polynomial weight. The bootstrap controls the full inherited current and preserves every original stopped projection, angular neck, gate and mixed kernel.

The missing step is quantitative. None of (19), (27), or (30) gives a uniform bound as $E\downarrow0$ within primitive point spectrum. In fact the known fixed-rank escape forces ordinary bosonic energies and some moment norms to diverge. The physical spectral estimate (39) shows that the large multiplier leakage moves toward high physical energies; its norm does not by itself force a nonzero low-energy on-shell channel source.

Schwartz regularity alone is not a Rellich exclusion theorem for this interacting matrix operator. Proper stopped factors, symmetry-confined channels, the complete range connection and its threshold behavior remain. No positive eigenstate has been excluded or constructed here, and the original finite-mass accumulation question remains open.
