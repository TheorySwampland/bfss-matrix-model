# Boundary of the absence route

Date: 2026-10-12. Status: explicit obstructions and conditional criteria; no absence theorem for BFSS is proved. The operator and rank quantifier are those of the [authoritative problem](../input/69-bfss-higher-rank-excited-states.md). The supplied papers at commit `adc7f1241b42e322a6451854ab7e4b4c146bf78a` are accepted within their stated scope, without a separate audit.

Batch 032 continuation: the [rank-five radiation structure](rank-five-radiation-structure.md) shows that fixing an ordinary angular type retains a nine-dimensional shape equation with infinitely many harmonic copies. Its free outgoing map is injective but superalgebraically ill-conditioned. Actual BFSS injectivity therefore needs more than a finite angular reduction or polynomial norm control of the interaction.

Subsequent result: [complex dilation and the sharp expectation cone](complex-dilation-obstruction.md), [balanced collision obstruction](balanced-dilation-collision.md), and a [global analytic coupled counterexample](analytic-coupled-counterexample.md) further delimit generic absence arguments. The separate [ordinary rectangular theorem](rectangular-global-gluing.md) excludes spectrum below that family's breakup threshold for large labels; it does not prove full positive-point-spectrum absence.

Batch-011 update: [polynomial channel absence](polynomial-channel-absence.md) proves an exact first-order Fourier-shell flux mechanism for a specified polynomial supersymmetric matrix model. [Infinite valley transport](infinite-valley-transport.md) proves toy decay while retaining exact nonzero one-ended solutions. These sharpen the structural test below; no BFSS radiation injectivity or all-rank conclusion is inferred.

## Result

The [singleton construction](singleton-threshold.md) puts zero at the essential bottom of every Spin(9) sector for $N\ge5$. This makes rank five a reasonable place to seek a negative answer, but supplies no exclusion of embedded point spectrum. Three concrete obstructions prevent turning it into such an exclusion by a standard shortcut:

* Ordinary dilation has no global positive high-energy commutator bound.
* The high-energy principal classical Hamiltonian has periodic trapped trajectories at every positive energy.
* A nonzero space of open channels does not imply injectivity of the on-shell radiation map. Even a nonvanishing local coupling has infinitely many nonradiating sources.

The last point identifies a sharper missing statement than “control scattering”: one must rule out solutions of the closed-channel equation lying in the kernel of the radiation map, with all cluster faces included.

## Exact dilation obstruction

Write $h_N=T+V_4+V_F$, where $T=-\Delta/2$, $V_4\ge0$ is scalar and homogeneous of degree four, and $V_F$ is a Hermitian matrix homogeneous of degree one. The gauge-preserving dilation generator is

\[
A=\frac12(X\cdot P+P\cdot X).
\]

On the physical smooth core,

\[
C:=i[h_N,A]=2T-4V_4-V_F
=2h_N-6V_4-3V_F.
\]

If a proposed eigenfunction has enough regularity for the virial identity, it gives only

\[
E=3\langle T-V_4\rangle
=3\langle V_4\rangle+\frac32\langle V_F\rangle.
\]

Neither expression has the sign needed for absence. This conditional identity is not asserted for every eigenfunction without a cutoff/domain argument.

There is a stronger, unconditional obstruction on the core. Choose a normalized physical core vector $u$ with $v=\langle u,V_4u\rangle>0$, and put $u_R(X)=R^{-D/2}u(X/R)$, $D=9(N^2-1)$. Such a vector exists by taking a gauge-invariant scalar cutoff in the noncommuting locus times a gauge-singlet fermionic vacuum. With $t=\langle T\rangle_u$ and $f=\langle V_F\rangle_u$,

\[
\begin{aligned}
\langle h_N\rangle_{u_R}&=R^{-2}t+R^4v+Rf,\\
\langle C\rangle_{u_R}&=2R^{-2}t-4R^4v-Rf.
\end{aligned}
\]

Consequently no constants $a>0$ and $b<\infty$ can satisfy $C\ge ah_N-b$ as a global physical form inequality. Likewise, the elementary sufficient cutoff based on $\sup_X\lambda_{\max}(6V_4I+3V_F)$ is infinite. This does not rule out a different conjugate operator or a spectrally localized estimate.

## High-energy classical obstruction

Under $X=E^{1/4}Y$, the unitary rescaling of $h_N/E$ is

\[
-\frac{\hbar^2}{2}\Delta_Y+V_4(Y)+\hbar V_F(Y),
\qquad \hbar=E^{-3/4}.
\]

The principal symbol is therefore $p(Y,\Xi)=|\Xi|^2/2+V_4(Y)$. Its gauge-reduced flow is not nontrapping. Choose a nontrivial $\mathfrak{su}(2)$ embedding in $\mathfrak{su}(N)$ with Hermitian generators $[T_i,T_j]=i\epsilon_{ijk}T_k$. Set

\[
Y_i(t)=q(t)T_i\quad(i=1,2,3),\qquad Y_i(t)=0\quad(i>3).
\]

The classical equation and Gauss constraint reduce to

\[
\ddot q=-2q^3,
\qquad\sum_i[Y_i,\dot Y_i]=0.
\]

Every nonzero amplitude yields a periodic quartic-oscillator trajectory; changing the amplitude gives every positive energy. Along such a trajectory the integral over one period of the derivative of any smooth, single-valued escape symbol is zero. Thus a global strictly positive Poisson-bracket escape estimate on an entire positive energy shell is impossible. This excludes a direct application of high-energy nontrapping methods, not quantum absence by another mechanism. The fermionic term is subprincipal in this scaling, while remaining essential to the quantum valley cancellation.

## Primary theorem comparison

The following are checks of applicability, not a survey of all possible absence theorems.

| Source and version | Relevant requirement or conclusion | BFSS boundary |
| --- | --- | --- |
| [Koch–Tataru, arXiv:math-ph/0508052v1](https://arxiv.org/abs/math-ph/0508052v1), 2005-08-25, introductory theorem | For $-\Delta-W$ on $\mathbb R^d$, $d\ge2$, $W\in L^{(d+1)/2}$ excludes positive eigenvalues. | The polynomial full BFSS potential is not in this class. A leading free Born–Oppenheimer operator is not an exact replacement for it. |
| [Cossetti–Fanelli–Krejčiřík, arXiv:1912.02443v1](https://arxiv.org/html/1912.02443v1#S3.SS1.SSS7), 2019-12-05, Theorem 3.4 | A matrix Schrödinger absence theorem with a scalar part $V^{(2)}$ and small matrix remainder; among its requirements is $\int[r\partial_rV^{(2)}]_+\lvert u\rvert^2\le\mathfrak b^2\int\lvert\nabla u\rvert^2$, together with bounds on the matrix remainder and constants satisfying (3.24). | The natural choice $V^{(2)}=2V_4$ for $2h_N$ makes the left side scale as $R^4$, while the right scales as $R^{-2}$. The condition fails for every finite constant. Moving the quartic term into the remainder instead fails its weighted kinetic-form bound. |
| [Tiedra de Aldecoa, arXiv:1208.3784v2](https://arxiv.org/pdf/1208.3784v2), Theorem 2.1 | With the required $C^{1+0}(A)$ regularity, a Mourre estimate $E_J i[H,A]E_J\ge aE_J+K$, $a>0$, $K$ compact, yields local finite point spectrum and absence of singular continuous spectrum. The strict estimate $K=0$ excludes eigenvalues. | A compact-error estimate would still allow embedded eigenvalues, including infinitely many escaping to high energy. Neither BFSS estimate has been proved here. |

For the matrix-multiplier comparison, the failing scalar repulsivity inequality is already sufficient to reject the natural decomposition; local regularity is not the problem because BFSS coefficients are polynomial. For Mourre theory, discarding a compact error after shrinking an interval is not an absence proof at an energy where a point eigenprojection may survive.

There is a second difficulty with an “above all thresholds” many-body argument. [Perry–Sigal–Simon, *Annals of Mathematics* 114 (1981), pp. 519–567](https://math.caltech.edu/SimonPapers/132.pdf), equation (1.17) and Theorem 1.5, uses proper-cluster internal eigenvalues as thresholds and gives finite multiplicity away from thresholds under its decaying-pair-potential Hypothesis M. It does not give general embedded-eigenvalue absence. Accepting the supplied SU(2) theorem, the asymptotic $2+1+\cdots+1$ channel model has internal thresholds $\varepsilon_{2,j}\to\infty$. It has no highest internal threshold. A full BFSS HVZ/Mourre theorem identifying its actual threshold set remains an additional task; the observation here concerns the channel model and does not assume that theorem.

More specifically, [Froese–Herbst, *Communications in Mathematical Physics* 87 (1982), pp. 429–447](https://doi.org/10.1007/BF01206033), Theorem 1.1 and Corollary 1.4, studies $\beta=\sup\{E+\alpha^2:e^{\alpha|x|}\psi\in L^2,\ \alpha\ge0\}$ in its $-\Delta$ normalization. Under its many-body hypotheses, $\beta$ is a threshold or infinity. Its absence argument inducts on the absence of positive cluster eigenvalues to eliminate finite positive thresholds, then invokes a separate superexponential uniqueness theorem. Even a successful BFSS adaptation of the decay step could stop at a positive SU(2) cluster threshold. The supplied SU(2) result prevents importing that induction.

## Radiation criterion and its unavoidable kernel

Here is an exact model calculation that separates channel occurrence from coupling. It is not a claimed exact global reduction of BFSS. On $\mathcal H_o\oplus\mathcal H_c$, let

\[
H=\begin{pmatrix}H_o&B\\B^*&K\end{pmatrix},
\qquad H_o=-\tfrac12\Delta\text{ on }L^2(\mathbb R^m).
\]

For an eigenvector $(u,v)$ at $E>0$, assume $f=Bv$ has enough decay and regularity that its Fourier transform is continuous near the sphere $|k|^2/2=E$ and the limiting resolvent formulas below exist. The open equation gives

\[
\widehat u(k)=-\frac{\widehat f(k)}{|k|^2/2-E}.
\]

Square-integrability forces the numerator to vanish on the energy sphere. Equivalently,

\[
\langle v,\Gamma(E)v\rangle=0,
\qquad\Gamma(E)=\pi B^*\delta(H_o-E)B\ge0.
\]

The remaining equation is

\[
F(E)v=0,
\qquad F(E)=K-E-B^*\operatorname{PV}(H_o-E)^{-1}B.
\]

Thus the concrete sufficient absence condition is

\[
\ker F(E)\cap\ker\Gamma(E)=\{0\},
\]

on the domain where this reduction is valid. Merely having an open channel supplies no such condition. In the model, $v=0$ also forces $u=0$, since the free Laplacian has no $L^2$ eigenvector at $E>0$.

An even stronger proposed condition, $\Gamma(E)\ge\gamma I$ on the entire closed space, is generally impossible for local coupling. Suppose $B$ is multiplication by a smooth scalar $b$, nonzero on an open set $U$. For arbitrary $g\in C_c^\infty(U)$ put

\[
v=b^{-1}(H_o-E)g.
\]

Then $Bv=(H_o-E)g$ and its Fourier transform vanishes identically on the energy sphere. These vectors form an infinite-dimensional subspace of $\ker\Gamma(E)$, because $(H_o-E)$ is injective on compactly supported smooth functions. They need not solve $F(E)v=0$; that intersection is precisely the unresolved issue. Consequently a proof should seek positivity on the relevant closed-channel solutions, not on every closed-channel source.

Rigorous perturbative results such as [Golénia, arXiv:0806.3992v2](https://arxiv.org/abs/0806.3992v2), 2008-07-08, explicitly assume a Fermi-golden-rule condition and small coupling to remove embedded eigenvalues. Their conclusion is not available just from a nonzero continuum multiplicity, and BFSS here has neither an established small-coupling reduction nor a proved radiation condition.

## Remaining BFSS task

For $N=5$, the ordinary Spin(9) label does not remove all singleton radiation targets. A negative resolution along this route would nevertheless need an exact exterior reduction with controlled error at every cluster face, followed by injectivity of the combined radiation map on its closed-channel solutions above some finite energy. A local free leading operator, unique continuation for the full elliptic system, or compact-error Mourre estimate does not provide this: vanishing of a projected open component is not vanishing of the full vector on an open set.

The useful near-term test is therefore structural: determine whether the exact BFSS couplings force every nonzero closed-channel solution to have nonzero on-shell radiation in at least one allowed channel. No source or derivation inspected here proves that statement, even at one rank. The high-energy and radiation-kernel obstructions explain why continuum access alone cannot settle the assertion.
