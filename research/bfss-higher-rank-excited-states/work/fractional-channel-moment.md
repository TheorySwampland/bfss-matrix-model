# Fractional channel moment

Date: 2026-10-12. Status: a new Fourier deduction for the specified channel operator, not an independent review. The conclusion assumes the stated weighted residual. The subsequent [high-superspin theorem](high-superspin-first-moment.md) supplies this hypothesis for actual SU(3) eigenfunctions with $\kappa_3\ge13$, away from its specified discrete internal threshold set.

## Criterion

Let $A\ge0$ be self-adjoint on an internal Hilbert space $\mathcal H_{\mathrm{int}}$ and put

\[
K=A-\frac12\Delta_y,
\qquad y\in\mathbb R^d,
\qquad d>2.
\]

Fix $E>0$. Assume that for some $\delta>0$ the spectral subspace of $A$ below $E+\delta$ is a finite sum of isolated finite-multiplicity eigenspaces, with eigenvalues $a_1,\ldots,a_J$, and

\[
E\notin\{a_1,\ldots,a_J\}.
\tag{1}
\]

Equivalently, after removing these finitely many internal channels, the remaining internal operator is at least $E+\delta$; continuous internal spectrum is permitted there. This assumption excludes continuous internal spectrum below $E+\delta$ and excludes a channel threshold at $E$. Finiteness makes the distance from $E$ to the listed thresholds strictly positive.

For $u\in L^2$, define the boundedly regularized residual

\[
g=(1+K)^{-1}(K-E)u
=\bigl[1-(1+E)(1+K)^{-1}\bigr]u.
\tag{2}
\]

Then

\[
\boxed{
\langle y\rangle^{3/2}g\in L^2
\quad\Longrightarrow\quad
\langle y\rangle^{1/2}u\in L^2,
\qquad \langle y\rangle=\sqrt{1+|y|^2}.
}
\tag{3}

In fact the conclusion has a norm bound by a constant times $\|\langle y\rangle^{3/2}g\|$, with the constant depending on the fixed energy, threshold gaps, and channel data. No $u\in D(K)$ assumption is needed. The conclusion is a first moment of the center coordinate only; an internal spatial moment requires additional information.

## Division estimate

The endpoint in (3) follows from an exact loss of one Sobolev derivative at a smooth energy shell. Let $G(z,t)$ be Hilbert-space-valued, belong to $H^{1+s}(\mathbb R^{d-1}\times\mathbb R)$, and have zero trace at $t=0$. For $0\le s\le1$,

\[
\frac{G(z,t)}t=\int_0^1\partial_tG(z,at)\,da,
\qquad
\left\|\frac Gt\right\|_{H^s}
\le2\|\partial_tG\|_{H^s}
\le2\|G\|_{H^{1+s}}.
\tag{4}
\]

To justify the bound, let $T_af(z,t)=f(z,at)$, $0<a\le1$. Its Fourier transform gives

\[
\begin{aligned}
\|T_af\|_{H^s}^2
&=a^{-1}\int
\bigl(1+|\zeta|^2+a^2|\tau|^2\bigr)^s
|\widehat f(\zeta,\tau)|^2\,d\zeta\,d\tau\\
&\le a^{-1}\|f\|_{H^s}^2.
\end{aligned}
\]

Thus Minkowski's inequality and $\int_0^1a^{-1/2}da=2$ prove (4). The identity first follows from the fundamental theorem of calculus for smooth trace-zero functions. It extends by Sobolev approximation, or by the $H^1$ fundamental theorem with values in the tangential $L^2$ space. At $s=1/2$, equation (4) gives $H^{3/2}\to H^{1/2}$ exactly, without an additional positive power or an $\epsilon$ loss.

## Open channel

Fourier transformation in $y$ converts the hypothesis in (3) into

\[
\widehat g\in H^{3/2}(\mathbb R^d_p;\mathcal H_{\mathrm{int}}),
\]

and the desired conclusion into $\widehat u\in H^{1/2}$. Internal spectral projections commute with this Fourier transform and with the center weight.

For an internal eigenvalue $a_j<E$, put

\[
t_j(p)=a_j+\frac{|p|^2}{2}-E.
\]

Its zero set is the smooth sphere of radius $\sqrt{2(E-a_j)}>0$. The residual relation is

\[
t_j(p)\widehat u_j(p)
=\left(1+a_j+\frac{|p|^2}{2}\right)\widehat g_j(p).
\tag{5}
\]

Cover the sphere by finitely many smooth tubular charts using $t=t_j(p)$ as the normal coordinate. Localize strictly inside each chart, and denote the localized right side of (5), in these coordinates, by $G(z,t)$. Smooth cutoff multiplication and the coordinate change preserve $H^{3/2}$, so $G\in H^{3/2}$. Moreover, $G/t\in L^2$ because $u\in L^2$.

This forces the trace $G(z,0)$ to vanish. Indeed, $H^{3/2}\subset H^1$ gives continuity in $t$ with values in the tangential $L^2$ space. A nonzero trace would keep that norm bounded below near zero, making $\int\|G(\cdot,t)\|^2t^{-2}dt$ infinite. Apply (4) with $s=1/2$ to obtain $G/t\in H^{1/2}$. Pulling back proves the desired regularity near the sphere.

Away from the sphere, the cut-off multiplier

\[
\frac{1+a_j+|p|^2/2}{a_j+|p|^2/2-E}
\]

has bounded derivatives through order two, including at large $p$. It therefore preserves the required Sobolev spaces. This completes the open-channel argument. The finitely many channels with $E<a_j<E+\delta$ have a strictly positive denominator and need no division at a shell.

## Closed complement

On the remaining internal subspace, $A\ge E+\delta$. There

\[
\widehat u(p)=M(p)\widehat g(p),
\qquad
M(p)=1+(1+E)\left(A+\frac{|p|^2}{2}-E\right)^{-1}.
\tag{6}
\]

Write $R(p)=(A+|p|^2/2-E)^{-1}$. Uniformly over the internal spectrum,

\[
\|R(p)\|\le\frac1{\delta+|p|^2/2},
\]

and

\[
\partial_iM=-(1+E)p_iR^2,
\qquad
\partial_i\partial_jM
=-(1+E)\delta_{ij}R^2+2(1+E)p_ip_jR^3.
\]

These derivatives and $M$ are uniformly bounded. The Hilbert-valued product rule gives bounded multiplication on $H^0,H^1,H^2$; interpolation gives the same on $H^{1/2}$ and $H^{3/2}$. Thus the closed complement satisfies the desired bound as well. Summing it with the finitely many channel estimates proves (3).

## Gapped superspin projection

There is a useful separate weight statement for the exact SU(3) $2+1$ channel. Write $A=H_{\mathrm{int}}=h_2$, $K=A-\Delta_y/2$, and let $P=P^W_{\kappa,\chi}$ be its exact superspin/color-conjugation projector. For $\kappa_3>2$, there is $a>0$ such that

\[
[P,A]=0,
\qquad P=P\mathbf1_{[a,\infty)}(A),
\qquad
\|\langle y\rangle^sPf\|
\le C_{a,\kappa,s}\|\langle y\rangle^sf\|
\quad(0\le s\le2).
\tag{7}
\]

The commutation is strong. Every internal charge strongly commutes with $A$, as do the free center charges, ordinary simultaneous rotations, and color conjugation. Therefore the normalized channel charges, their Clifford rotation implementation, and its superspin Haar projector all commute with $A$.

The spectral support assertion follows from the exact [channel recoupling](low-rank-superspin-channel.md), rather than from the gap of the full channel Hamiltonian. That recoupling is defined fiberwise in the internal energy and preserves $A$. In the recoupled multiplicity representation, an admitted ordinary internal type satisfies $\mu_2\ge\kappa_3$. The [SU(3) exterior threshold note](su3-exterior-threshold.md), equation (11a), establishes that the full internal reducing sum over $\mu_2>2$ has compact resolvent, no zero mode, and a positive bottom $g_*$. Hence one can take $a=g_*>0$: internal energies below $a$ cannot contribute to $P$. This argument does not assert that $P$ preserves each ordinary internal isotypic subspace in the original charge representation.

To prove the weight estimate, put $G_a=\mathbf1_{[a,\infty)}(A)$ and work first on its range. In center Fourier coordinates,

\[
S_\alpha(p)=Q_{\alpha,\mathrm{int}}+\sum_j\Gamma_{\alpha j}p_j,
\qquad D(p)=\left(A+\frac{|p|^2}{2}\right)^{1/2},
\qquad s_\alpha(p)=S_\alpha(p)D(p)^{-1}.
\]

The graded charge algebra gives $S_\alpha^2=D^2$ and $D\ge\sqrt{a+|p|^2/2}$ on this subspace. For one charge, suppressing its index,

\[
\partial_i s=\Gamma_iD^{-1}-\frac{p_i}{2}SD^{-3},
\]

\[
\partial_i\partial_j s
=-\frac{p_j\Gamma_i+p_i\Gamma_j}{2}D^{-3}
-\frac{\delta_{ij}}2SD^{-3}
+\frac{3p_ip_j}{4}SD^{-5}.
\]

Consequently all these operator-valued multipliers obey

\[
\|s_\alpha\|\le1,
\qquad \|\partial_i s_\alpha\|\le C a^{-1/2},
\qquad \|\partial_i\partial_j s_\alpha\|\le C a^{-1},
\tag{8}
\]

uniformly in $p$ and the remaining internal spectrum. Unlike the ungapped estimates, (8) has no $|p|^{-1}$ singularity at the origin.

Each Clifford rotation implementation is a finite polynomial in the sixteen signs, with coefficients uniformly bounded on the compact rotation group. The product rule and (8) bound it on the Fourier Sobolev spaces $H^0,H^1,H^2$. Ordinary simultaneous rotations are isometries of these center Sobolev spaces; color conjugation is an isometry as well. The finite-word formula followed by Haar integration therefore bounds $PG_a$ on these three spaces. Interpolation gives every $H^s$ with $0\le s\le2$. Finally, $P=PG_a$ and $G_a$ commutes with the center weight, giving (7) for arbitrary input $f$ with the stated weight. No internal spatial moment is used.

The same statement holds in every internal energy graph scale. For any real $t$, interpret

\[
\|f\|_{t,s}
=\|(1+A)^{t/2}\langle y\rangle^sf\|
\]

using the usual completion when $t<0$. Every multiplier and center derivative appearing above commutes with $A$, so the proof gives

\[
\|Pf\|_{t,s}\le C_{a,\kappa,s}\|f\|_{t,s},
\qquad 0\le s\le2.
\tag{9}
\]

In particular this includes the internal operator graph norm ($t=2$), form norm ($t=1$), and dual form norm ($t=-1$). It supplies the $3/2$-power projection bound needed when the residual in (3) has that weight.

This energy-scale statement does not control a separate internal quartic-potential norm. Neither the spectral gap nor commutation with $A$ implies commutation with $V_{4,\mathrm{int}}$. Center derivatives of the normalized-charge polynomial can change ordinary internal rotation types, although they preserve internal energy and its spectral gap. A proof using separate internal potential forms must establish coercivity on all relevant intermediate types and account for their bounded rotation shifts; it cannot use only the recoupled admission $\mu_2\ge\kappa_3$. The actual residual analysis must supply that additional argument where needed.

## BFSS use

The [slow-channel note](slow-channel-moment.md) identifies SU(3) internal reducing sums where compactness supplies the finite-channel assumption: ordinary $\lambda_3>4$, or the corresponding exact superspin channel with $\kappa_3>2$. Applying (3) still requires explicit exclusion of $E$ from the relevant internal eigenvalue thresholds and the stated weighted residual for the actual reduced coefficient. A local threshold equality alone does not supply that residual.

The [weighted covariant charge defect](weighted-covariant-charge-defect.md) and [weighted normalized-charge transfer](weighted-normalized-charge-transfer.md) provide actual weighted extraction and control of the exact superspin projection error. Their one-power bound alone does not imply the stronger $3/2$-power hypothesis in (3). The subsequent [high-superspin theorem](high-superspin-first-moment.md) obtains that stronger bound from internal coercivity, weighted dual regularization, retained diagonal cancellation, and a single global extraction. Its scope is actual SU(3) eigenfunctions with $\kappa_3\ge13$ and energy outside $\Sigma_9$. Lower labels and the excluded threshold case remain open. The earlier two-power sufficient criterion remains valid.

At an internal threshold $E=a_j$, the energy shell collapses to $p=0$ and the normal coordinate used above is invalid. The separate [inverse-square threshold criterion](zero-mode-moment.md) addresses that case conditionally. Neither this Fourier result nor weighted projection transfer proves an unrestricted first spatial moment for actual positive BFSS eigenstates.
