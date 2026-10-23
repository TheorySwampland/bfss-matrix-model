# The angular Ward source in the mass window

Batch 81 continuation: [the actual filtered Ward source](point-ward-source-canonical-transfer.md) now transfers into the original exterior canonical resonance at fixed rank, with relative width $E_j^{1/4}$ and every connection retained. The [angular transport identity](point-angular-source-transport.md) separates the exact scalar-copy cancellation from its remaining fast and discard terms. A nonvanishing physical resonant fraction and useful rank-uniform control remain unproved.

## Result and scope

The physical resonant Ward source has an exact expression through a local angular differential and cubic multiplication operator. Its inverse-radius norm, after a smooth relative-energy restriction, has a rank-uniform upper bound requiring no upper position moment. Consequently a nonvanishing fraction of low-energy physical resonant leakage must occur at radii at least of order $N^{3/2}$, rather than inside the natural radius $N^{5/6}$.

Let $H_N\Psi_N=E_N\Psi_N$, $E_N=q_N^2>0$, be a normalized primitive point multiplet in the original physical Hilbert space, with

$$
\frac{a}{2N}\le E_N\le\frac{b}{2N},
\qquad 0<a<b<\infty.
\tag{1}
$$

Use the normalized column norm, $Q_\alpha\Psi=q\Psi\Gamma_\alpha$, and put

$$
C_\alpha=c_\alpha(X),\qquad C_\alpha^2=\frac{r^2}{2}I,
\qquad
\mathsf B_N=\frac{i}{16}\sum_{\alpha=1}^{16}[C_\alpha,Q_\alpha].
\tag{2}
$$

This $\mathsf B_N$ is a physical angular operator, unrelated to the canonical forest connection $B$. Let $\mathscr P^{\rm ph}$ be the full simultaneous resonant charge projection used in the [quadratic Ward identity](point-quadratic-ward-resonance.md). Its exact source satisfies

$$
\boxed{
W_N=\frac{\sqrt{H_N}+q_N}{3}\mathscr P^{\rm ph}\mathsf B_N\Psi_N.
}
\tag{3}
$$

Fix $0\le\chi\le1$ in $C_c^\infty((-2,2))$, equal to one on $[-1,1]$, and let

$$
\chi_\delta(H_N/E_N)
=\chi\left(\frac{H_N/E_N-1}{\delta}\right),
\qquad
Z_{N,\delta}=\chi_\delta(H_N/E_N)W_N,
\qquad 0<\delta\le\frac14.
\tag{4}
$$

Set

$$
\mathfrak s_N=\sqrt{N^2-1}\,N^{-1/6},
\qquad
\varrho_N=(\mathfrak s_N^2+r^2)^{1/2}.
\tag{5}
$$

Then

$$
\boxed{
\|\varrho_N^{-1}Z_{N,\delta}\|_{\rm col}
\le C_{a,b,\chi}q_NN^{1/6}
\left(1+\frac1{\delta q_N\mathfrak s_N}\right).
}
\tag{6}
$$

In particular this is $O(N^{-1/3})$ for any fixed $\delta$, and uniformly for shrinking widths with $\delta_NN^{1/3}$ bounded below by a positive constant. Let $\ell_N=\|R_N\|_{\rm rms,col}^2$ be the full physical curvature leakage from the quadratic Ward note. The accepted bosonic filling bound gives $\ell_N\ge cN^{7/3}$ for large $N$. Therefore, for every $R>0$,

$$
\boxed{
\frac{\|\mathbf1_{\{r\le R\}}Z_{N,\delta}\|_{\rm col}^2}{\ell_N}
\le C_{a,b,\chi}
\left(1+\frac1{\delta q_N\mathfrak s_N}\right)^2
\frac{\mathfrak s_N^2+R^2}{N^3}.
}
\tag{7}
$$

If $\|Z_{N,\delta_N}\|^2/\ell_N$ stays bounded below and $\delta_NN^{1/3}$ stays bounded below, its normalized spatial probability tends to zero in every ball of radius $R_N=o(N^{3/2})$. At $R=L\mathfrak s_N$ with fixed $L$, the right side of (7) is $O((1+L^2)N^{-4/3})$.

The source in (7) is the actual physical smooth energy restriction, followed by the displayed position restriction. No sharp energy projection is moved through that position restriction. The result does not lower-bound $\|Z_{N,\delta}\|$, identify $W_N$ with the canonical forest source, or exclude the original positive eigenvalue sequence. This is a batch-80 derivation, pending independent review.

## Exact joint-sector source

Write $H=H_N$, $E=q^2$, $F=f\Psi$ with $f=r^2/2$, and $\mathsf R_\alpha T=T\Gamma_\alpha$. The primitive Schwartz theorem supplies the closed domains of the polynomial expressions below. On column space define $\mathcal D_\alpha=Q_\alpha-q\mathsf R_\alpha$. Then $\mathcal D_\alpha\Psi=0$ and

$$
\mathcal D_\alpha F=[Q_\alpha,f]\Psi=-iC_\alpha\Psi,
\qquad
\mathcal D_\alpha^2F
=[Q_\alpha,[Q_\alpha,f]]\Psi
=i[C_\alpha,Q_\alpha]\Psi.
\tag{8}
$$

Thus $\mathsf B_N\Psi=\operatorname{av}_\alpha\mathcal D_\alpha^2F$. On positive energy let $\Pi_j$ select the simultaneous left/right charge sector with exactly $j$ negative signs, $0\le j\le16$, so $\Pi_0=\mathscr P^{\rm ph}$. The exact normal-operator identity gives

$$
\boxed{
\Pi_j\mathsf B_N\Psi
=\left[(\sqrt H-q)^2+\frac{q\sqrt H}{4}j\right]\Pi_jF.
}
\tag{9}
$$

At the separate zero atom, (8) instead gives

$$
P_0\mathsf B_N\Psi=E P_0F.
\tag{10}
$$

Every multiplicity and symmetry sector is retained. On $\Pi_0$, multiplying (9) by $(\sqrt H+q)/3$ recovers the accepted Ward multiplier $(H-E)^2/[3(\sqrt H+q)]$, proving (3). At the whole physical $E$ atom, the resonant component of $\mathsf B_N\Psi$ is zero, while its other sign sectors can remain. Thus this reformulation does not discard the atom obstruction identified in [the reduced quadratic response](point-reduced-quadratic-response.md).

## A local angular operator

For any smooth radial scalar $g(r)$, the physical scalar symbol gives

$$
[Q_\alpha,g]=-i\frac{g'(r)}rC_\alpha.
\tag{11}
$$

Since $C_\alpha$ commutes with $g$ and with its own scalar multiple, Jacobi's identity proves

$$
\boxed{[\mathsf B_N,g(r)]=0.}
\tag{12}
$$

The apparent radial derivatives in (2) therefore cancel. A complete coefficient formula makes the remaining terms explicit. Use the real bracket and Clifford convention of [the radial Clifford trial](radial-clifford-trial.md#convention-and-domain):

$$
Q_\alpha
=\sum_{i,A}\theta^A(\gamma^ie_\alpha)p_i^A
-\sum_{j<k,A}\theta^A(\gamma^{jk}e_\alpha)[X_j,X_k]^A,
\qquad
C_\alpha=\sum_{i,A}x_i^A\theta^A(\gamma^ie_\alpha).
\tag{13}
$$

Let $D=9(N^2-1)$ and define

$$
\begin{aligned}
T_{AB}&=(\theta^A)^{\mathsf T}\theta^B-8\delta_{AB},\\
L^{\rm col}_{AB}
&=\sum_i(x_i^Ap_i^B-x_i^Bp_i^A),\\
F^{AB}_{ij}&=(\theta^A)^{\mathsf T}\gamma^{ij}\theta^B,\\
S_3&=\sum_{i,j<k,A,B}x_i^A[X_j,X_k]^B
(\theta^A)^{\mathsf T}\gamma^i\gamma^{jk}\theta^B.
\end{aligned}
\tag{14}
$$

Then

$$
\boxed{
\mathsf B_N=-\frac D2+\frac i8\left[
\sum_{A<B}T_{AB}L^{\rm col}_{AB}
+\sum_{i<j,A,B}F^{AB}_{ij}
(x_i^Ap_j^B-x_j^Ap_i^B)+S_3
\right].
}
\tag{15}
$$

To verify the formula directly, the diagonal contraction in $\sum_\alpha C_\alpha Q_\alpha$ is $8X\cdot p$. The antisymmetric color contraction produces the first sum in (15), and the spatial two-gamma contraction produces the second. For the potential part, the transpose of the skew matrix $\gamma^{jk}$ cancels the minus sign in (13), producing $S_3$. The accepted radial identity is $\{Q_\alpha,C_\alpha\}=A$, with

$$
A=X\cdot p-\frac{iD}{2}.
\tag{16}
$$

Consequently $\mathsf B_N=(i/8)\sum_\alpha C_\alpha Q_\alpha-iA$, and its scalar part is $-D/2$, as in (15). The two angular sums and the full $S_3$ are anti-Hermitian before multiplication by $i$. The last assertion for $S_3$ also follows from $\{C_\alpha,M_\alpha\}=0$ for the actual quadratic charge multiplier. These are core identities; on the point vectors their expressions are in $L^2$ by primitive regularity.

All complete terms are gauge invariant and Spin(9) scalar. Rotation averaging therefore does not remove the angular-spin or cubic contraction. The operator has no general positive sign on the physical domain. Indeed, choose a normalized gauge-invariant Fock vacuum for eight complex adjoint flavors, and multiply it by a compact radial scalar $g(X)$. Each angular derivative in (15) annihilates this scalar. The expectation of the cubic multiplier integrates to zero under $X\mapsto-X$. Hence this genuine compact physical test satisfies

$$
\langle g\Omega_{\rm vac},\mathsf B_Ng\Omega_{\rm vac}\rangle
=-\frac D2\|g\Omega_{\rm vac}\|^2.
\tag{17}
$$

The adjoint color action preserves the chosen complex annihilation space and its vacuum, so the test obeys the original Gauss condition. It is not asserted to be an eigenvector.

## Exact radial covariance

The point equation gives an additional actual identity. For a compact smooth radial $g$, move one $\mathcal D_\alpha$ in (8) onto $g\Psi$:

$$
\begin{aligned}
\langle\Psi,g\mathsf B_N\Psi\rangle_{\rm col}
&=\operatorname{av}_\alpha
\langle\mathcal D_\alpha(g\Psi),\mathcal D_\alpha F\rangle_{\rm col}\\
&=\operatorname{av}_\alpha
\left\langle-i\frac{g'}rC_\alpha\Psi,-iC_\alpha\Psi\right\rangle_{\rm col}\\
&=\frac12\langle r g'(r)\rangle_\Psi.
\end{aligned}
\tag{18}
$$

Cutoff approximation extends this to polynomial radial $g$ and other weights with the displayed integrals and graph products finite. In particular,

$$
\langle\mathsf B_N\rangle_\Psi=0,\qquad
\langle r^k\mathsf B_N\rangle_\Psi=\frac k2m_k
\quad(k\ge0).
\tag{19}
$$

This is a signed angular-field covariance, not positivity of the operator. For example, (19) and Cauchy--Schwarz give

$$
\|\mathsf B_N\Psi\|_{\rm col}^2
\bigl(m_4-m_2^2\bigr)\ge m_2^2.
\tag{20}
$$

The relation retains all angular and cubic terms of (15); it cannot be assigned separately to the resonant sector of (9).

## Inverse-radius source bound

The same radial anticommutator gives an economical estimate without positive position moments. Applied to the actual point equation,

$$
\boxed{
\mathsf B_N\Psi
=2iq\,\operatorname{av}_\alpha C_\alpha\Psi\Gamma_\alpha-iA\Psi.
}
\tag{21}
$$

Let

$$
\mathscr T=\partial_r+\frac{D-1}{2r},
\qquad
A=-i\left(r\mathscr T+\frac12\right).
\tag{22}
$$

The accepted [whole-low-window radial estimate](low-window-radial-bound.md#radial-derivative) proves, uniformly on the full physical interval $[0,b/(2N)]$,

$$
\|\mathscr T\Psi_N\|\le C_bN^{1/6},
\qquad
\|r^{-1}\Psi_N\|\le C_b\mathfrak s_N^{-1}.
\tag{23}
$$

Since $\|r^{-1}C_\alpha\|=1/\sqrt2$ and every right $\Gamma_\alpha$ is unitary, (21)--(23) imply

$$
\boxed{
\|r^{-1}\mathsf B_N\Psi_N\|_{\rm col}
\le\sqrt2q_N+\|\mathscr T\Psi_N\|_{\rm col}
+\frac12\|r^{-1}\Psi_N\|_{\rm col}
\le C_bN^{1/6}.
}
\tag{24}
$$

Although $\mathsf B_N\Psi_N$ itself uses primitive polynomial domains, this inverse-radius estimate uses no upper moment. It keeps the full polar half-density derivative; replacing that derivative by the derivative of the scalar radial probability would not justify (24).

## Weighted smooth charge calculus

The physical polarization in (3) is nonlocal. Its radius weight can nevertheless be retained uniformly at the scale in (5). The required statement follows directly from bounded scalar-symbol commutators.

Let $Q$ be any one physical charge, $\varrho=(S^2+r^2)^{1/2}$ with $S\ge1$, and $u\in C_c^\infty(\mathbb R)$. The scalar symbol gives $\|[Q,\varrho]\|\le1/\sqrt2$. Fourier functional calculus and Duhamel's formula yield

$$
\|[\varrho,u(Q/q)]\|
\le\frac{C}{q}\int_{\mathbb R}|t|\,|\widehat u(t)|\,dt.
\tag{25}
$$

For an unbounded $\varrho$, first use bounded radial approximants with uniformly bounded gradient, then pass to the maximal multiplication domain. Thus

$$
\begin{aligned}
\|\varrho\,u(Q/q)\varrho^{-1}\|
&\le\|u\|_\infty+\frac{C_u}{qS},\\
\|\varrho^{-1}u(Q/q)\varrho\|
&\le\|u\|_\infty+\frac{C_{\overline u}}{qS}.
\end{aligned}
\tag{26}
$$

The second line is the adjoint of the first for $\overline u$. No derivative of the polynomial charge potential enters (25).

Choose a fixed $\vartheta\in C_c^\infty((0,\infty))$, equal to one on $[1/2,3/2]$. On the positive spectrum define

$$
\widetilde K_\alpha
=\frac12\left[
\vartheta(H/E)
+Q_\alpha H^{-1/2}\vartheta(H/E)\mathsf R_\alpha
\right].
\tag{27}
$$

Both summands in (27) are smooth compactly supported functions of $Q_\alpha/q$, with a right constant Clifford matrix in the second. They therefore obey (26). The complete source filter factors exactly as

$$
\chi_\delta(H/E)(\sqrt H+q)\mathscr P^{\rm ph}
=q\,k_\delta(Q_1/q)\prod_{\alpha=1}^{16}\widetilde K_\alpha,
\quad
k_\delta(t)=(|t|+1)\chi\left(\frac{t^2-1}{\delta}\right).
\tag{28}
$$

All energy cutoffs in the product equal one on the support of $k_\delta$, so the factorization retains the actual sixteen-charge projection. The order can be fixed once; no right Clifford matrix is commuted through the projection.

The functions $k_\delta$ have uniformly bounded supremum and satisfy

$$
\int |t|\,|\widehat{k_\delta}(t)|\,dt
\le C_\chi\delta^{-1}.
\tag{29}
$$

For example, split their supports near $+1$ and $-1$, then write the variable as $\pm1+\delta v$. The rescaled functions have fixed compact support and uniformly bounded derivatives of sufficiently high order for $0<\delta\le1/4$. Fourier scaling gives (29).

Apply (26) to each factor in (28), with $S=\mathfrak s_N$. Since (1) gives $q_N\mathfrak s_N\ge c_aN^{1/3}$, the sixteen fixed-cutoff factors have uniformly bounded weighted norm. The remaining factor gives

$$
\boxed{
\left\|\varrho_N^{-1}
\chi_\delta(H_N/E_N)(\sqrt{H_N}+q_N)\mathscr P^{\rm ph}
\varrho_N\right\|
\le C_{a,\chi}q_N
\left(1+\frac1{\delta q_N\mathfrak s_N}\right).
}
\tag{30}
$$

Combining (3), (24), (30), and $\varrho_N^{-1}\le r^{-1}$ proves (6). All weighted products have been defined through the bounded conjugations before they are applied to the actual source.

## Spatial escape of any retained resonant leakage

On the ball $r\le R$, the multiplication weight satisfies $\varrho_N\le(\mathfrak s_N^2+R^2)^{1/2}$. Hence (6) implies

$$
\|\mathbf1_{\{r\le R\}}Z_{N,\delta}\|^2
\le C_{a,b,\chi}(\mathfrak s_N^2+R^2)
q_N^2N^{1/3}
\left(1+\frac1{\delta q_N\mathfrak s_N}\right)^2.
\tag{31}
$$

The [bosonic filling theorem](point-bosonic-filling-bound.md#actual-point-state-consequence) gives $\ell_N\ge cN^{7/3}$, while $q_N^2\le b/(2N)$. Dividing (31) proves (7).

Thus for the actual filtered source, any nonvanishing leakage fraction must be outside every $R_N=o(N^{3/2})$ ball, even when the original point-state fourth moment is arbitrarily large. This supplies a spatial alternative to the earlier [moment-dependent physical-source estimate](point-quadratic-ward-resonance.md#rank-implication-and-limitation). It does not imply that such a fraction exists. A sharply restricted energy source can spread differently in position and is not substituted for (4).

The complete canonical connection still contains its original inherited order-one row and mixed physical extraction defects. Neither the angular source formula (3) nor the physical weighted estimate (6) identifies that row with $W_N$. Establishing an ordered physical-to-canonical source comparison, or showing that the far spatial alternative in (7) is incompatible with that complete source, remains necessary for the original finite-mass question.

## Provenance

The own-unit entry was reread in full. A focused helper derived the actual joint-sector source, its complete angular/cubic coefficient formula and radial covariance. The lead combined those identities with the accepted physical radial derivative estimate, proved the weighted smooth charge calculus at the rank-dependent radius, and obtained the spatial leakage bound. The primitive domain, exact radial charge algebra, low-window bound and bosonic filling result were used at their established scope. No unchanged certificate, external source or numerical computation was used. Only this new note is written; no shared metadata, commit, forum action, other-unit content or AGENTS2.md is involved. The new conclusions await independent review.
