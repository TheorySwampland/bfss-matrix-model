# SU(3) nonthreshold continuous resolvent

Date: 2026-10-16. Batch: 051. Status: a fixed-energy extension of the actual assembled current gives a pole-subtracted physical limiting absorption principle at every positive energy outside the SU(2) point-energy set, without an angular restriction. The construction uses a bounded child correction and the established signed overlap calculation. It also excludes singular continuous spectrum on the whole positive axis. It gives no constant uniform at a positive child threshold or in a growing energy window. These deductions await independent review.

The unit [entry](../ENTRY.md) was read in full. The main inputs are the actual [localized child intertwiner](su3-local-child-intertwiner.md), [current domain](su3-low-current-domain.md), [current regularity](su3-low-current-dini.md), and [all-label eigenfunction decay](su3-all-label-polynomial-decay.md). Their geometric comparisons and regularity arguments hold on any fixed compact energy support; their earlier restriction to small positive energy entered in the final positivity estimate. The argument below replaces that last estimate.

## Statement

Write $H=H_3$, $\rho=\langle X\rangle$, and

$$
\Sigma_2^+=\sigma_{\mathrm p}(H_2)\cap(0,\infty).
\tag{1}
$$

This set has finite total multiplicity below every finite ceiling. Let $I$ be a compact subset of $(0,\infty)\setminus\Sigma_2^+$, and choose a slightly larger compact positive neighborhood $I_+$ still disjoint from $\Sigma_2^+$. Let $\Pi_I$ be the sum of all actual parent eigenprojections whose energies lie in $I_+$, and put $Q_I=1-\Pi_I$. The parent first-moment theorem makes $\Pi_I$ finite rank. Then, for every $s>1/2$,

$$
\boxed{
\sup_{\lambda\in I,\ 0<|\mu|\le1}
\|\rho^{-s}Q_I(H-\lambda-i\mu)^{-1}Q_I\rho^{-s}\|
<\infty.
}
\tag{2}
$$

The two boundary values exist and are norm continuous on $I$. Only the finitely many specified physical eigenprojections are subtracted. The result includes the entire continuous child and every parent angular type; no finite ordinary or superspin sum is imposed.

Consequently,

$$
\boxed{\ \sigma_{\mathrm{sc}}(H_3)\cap(0,\infty)=\varnothing.\ }
\tag{3}
$$

Equation (3) is not an endpoint resolvent estimate. At a positive child threshold the continuous spectral density may still have a singular boundary behavior not controlled by (2).

## Bounded child correction

Put $h=H_2$, let $a_2$ be the actual adapted SU(2) generator, and first remove the complete child ground space as in the existing current:

$$
a_2^0=(1-\Pi_{02})a_2(1-\Pi_{02}).
\tag{4}
$$

Choose a finite ceiling $\Lambda$ above all model energies needed below. Let $\pi_+$ be the sum of the positive child eigenprojections in $(0,\Lambda]$, and set

$$
\pi=\Pi_{02}+\pi_+,
\qquad a_\pi=(1-\pi_+)a_2^0(1-\pi_+).
\tag{5}
$$

The positive child eigenvectors are Schwartz. The ground correction in (4) is already bounded, with bounded charge commutators and a positive power of internal spatial decay. Thus

$$
d_\pi:=a_\pi-a_2^0
\tag{6}
$$

is bounded and finite rank. Its ranges and the ranges of its adjoint have a positive internal spatial moment, including the ground components produced by (4). Local derivative bounds follow from the physical eigen-equation and the known extraction kernel. The operator $a_\pi$ is self-adjoint on $D(a_2^0)$, annihilates $\pi$, and has no matrix elements between $\pi$ and $1-\pi$.

Choose a real smooth child filter $\eta$ with support below $\Lambda$, equal to one on all the child energies in the model window. Define

$$
K_\eta
=\eta(h)\bigl(i[h,a_\pi]-2h(1-\pi)\bigr)\eta(h).
\tag{7}
$$

This is a compact self-adjoint operator. Indeed it is the compression of the actual SU(2) compact virial remainder by $1-\pi$, with the same smooth energy factors. It annihilates $\pi$, and its remaining energy support is entirely continuous. The [current window calculation](su2-current-window-certificate.md) and the internal-tail argument in the localized-intertwiner note give power-tail approximants and polynomial bounds for their first spatial moments. Finite-rank corrections in (6) have the same properties.

For $T<\infty$, set

$$
\begin{aligned}
\overline K_T
&=\frac1T\int_0^T e^{ith}K_\eta e^{-ith}\,dt,\\
d_T
&=\int_0^T\left(1-\frac tT\right)e^{ith}K_\eta e^{-ith}\,dt,\\
a_*&=a_\pi+d_T.
\end{aligned}
\tag{8}
$$

All integrals in (8) are norm integrals of bounded operators. Compactness makes the conjugated integrand norm continuous. Since $K_\eta$ is energy localized, differentiating that integrand also holds in norm and gives

$$
\boxed{\ i[h,d_T]=\overline K_T-K_\eta.\ }
\tag{9}
$$

The sign in (9) follows by integrating the derivative against $1-t/T$: its lower endpoint is $-K_\eta$.

The continuous compact average satisfies

$$
\|\overline K_T\|\longrightarrow0\qquad(T\to\infty).
\tag{10}
$$

One can see (10) directly from finite-rank approximation. For a rank-one operator with a continuous spectral measure, the squared Hilbert--Schmidt norm of its average is the integral of $|T^{-1}\int_0^T e^{it(\lambda-\nu)}dt|^2$ against the product measure. The diagonal has measure zero, so dominated convergence applies. Polarization treats the off-diagonal rank-one terms. Approximation in operator norm treats $K_\eta$. This proves existence of a finite $T$ for a prescribed fixed error; it supplies no rate in $\Lambda$.

On both sides of any child spectral factor supported where $\eta=1$, equations (7)--(9) give the exact identity

$$
i[h,a_*]=2h(1-\pi)+\overline K_T.
\tag{11}
$$

The identity is only claimed on that plateau. The unfiltered operator $a_*$ differs from $a_2^0$ by the bounded operator $d=d_\pi+d_T$; no unbounded high-energy filtering correction has been inserted into the principal channel generator.

## Product positivity

Take one compact energy neighborhood $U\Subset(0,\infty)\setminus\Sigma_2^+$ at a time, with the model filter supported inside it. Put

$$
e_-:=\inf U>0,
\qquad
\delta_U:=\inf\{e-\lambda:e\in U,\ \lambda\in\sigma_{\mathrm p}(h),\ \lambda\le e\}>0.
\tag{12}
$$

The child ground level is included in (12). Positivity follows from local finiteness of the positive child point set and separation of $U$ from that set. A compact set meeting several complementary intervals is treated by a finite cover.

For the exact proper product $K=h+T_y$, $T_y=-\Delta_y/2$, use $a_*+a_y$. On a vector with total energy in $U$, every child energy lies below the chosen plateau ceiling. The $1-\pi$ component is continuous and, by (11), its current is at least $2K-\|\overline K_T\|$. On the $\pi$ component the internal current vanishes exactly and the current is $2T_y\ge2\delta_U$. There are no cross terms between these components. Choose $T$ so that $\|\overline K_T\|<e_-$. Then

$$
\boxed{
f(K)i[K,a_*+a_y]f(K)\ge c_U f(K)^2,
\qquad c_U:=\min\{e_-,2\delta_U\}>0,
}
\tag{13}
$$

for every real $f$ supported in $U$. The regular three-singleton model has the stronger current $2K_0\ge2e_-$ on the same window. Equation (13) does not assume a positive lower bound on the continuous child energy. It uses the positive total energy there, and the positive outer kinetic energy on every admitted point-child channel.

## Actual bounded lift

Let $A_0$ be the self-adjoint parent-filtered generator of the current-domain note, with parent filter $F=1$ on a sufficiently large neighborhood of $U$. In each proper channel let $L_a$ be the original cut extraction, including the exact half-density and compact fast section, and write $I_a=L_a^*$. Replace the child generator by $a_*$ through

$$
A_*=A_0+D,
\qquad
D=F(H)P\sum_{\mathrm{proper}\ a}I_a d L_aPF(H),
\qquad P=1-\Pi_0(H).
\tag{14}
$$

The finite sum $D$ is bounded and self-adjoint. Hence $A_*$ is self-adjoint on $D(A_0)$ and has the same cores. In particular,

$$
D(\rho)\subset D(A_*),
\qquad A_*\rho^{-1}\in\mathcal B.
\tag{15}
$$

The output cutoff in $I_a$ stays in (14). A nonlocal internal output is never assigned the original cone support before it is cut back into the physical tube.

Here is the needed commutator comparison for this bounded correction. Write $S_a^2=K_a$ and

$$
\mathcal F_a=S_aL_a-L_aQ.
\tag{16}
$$

The arbitrary-vector extraction estimate gives $r_a\mathcal F_a:D(Q)\to L^2$ bounded. The internal operators $d$ and $[Q_2,d]$ are bounded; the latter follows for $d_T$ from its compact child energy support, and for $d_\pi$ from the finite eigenvector graphs and the established ground correction. Outer derivatives commute with $d$. On a fixed parent energy support, expand the weak charge commutator of $I_adL_a$, insert (16), and then use the exact charge-square identity. Its model term is $I_ai[K_a,d]L_a$. Every remaining bilinear term contains one $\mathcal F_a$, with a bounded charge-graph factor in the other slot. Beyond outer radius $R$, its bounded representative is therefore $O(R^{-1})$.

For example, the charge identity before taking the square is

$$
i[Q,I_adL_a]
=I_ai[S_a,d]L_a
+i\bigl(I_ad\mathcal F_a-\mathcal F_a^*dL_a\bigr),
\tag{17}
$$

as a form on the physical weighted core. In converting its first term to the Hamiltonian commutator, the replacement $L_aQ=S_aL_a-\mathcal F_a$ produces only further terms of the same kind. Smooth parent and model filters make every displayed charge factor bounded. Thus the full $i[H,D]$ is bounded, and the resolvent core argument used for $A_0$ proves $H\in C^1(A_*)$.

The radius-truncated error in (17) has both physical slots inside a compact ball, since the original cone cutoffs are retained. Its representation has finite differential order and polynomial coefficient bounds. Local ellipticity after the parent spectral factors makes that truncation compact. Consequently the correction error is compact. This includes all internal-cutoff transport: it is $O(R^{-1})$ here because the added current $d$ is bounded. The cancellation required for the unbounded common dilation remains the previously proved signed aggregate cancellation.

The old decaying current error is compact for the same reason. Its tail is $O(R^{-1/2})$ on a fixed spectral window; its truncated physical kernel, sandwiched by smooth energy factors, is compact by local ellipticity. The omitted-mass and model-energy-insertion errors are also compact. In particular, the extraction energy comparison gives, modulo compact operators on this window,

$$
\sum_a\eta_3(H)L_a^*f_a(K_a)^2L_a\eta_3(H)
=\eta_3(H)^2,
\tag{18}
$$

where $f_a=1$ near the support of $\eta_3$ and every $f_a$ is supported in $U$. The spectral leakage is $O(R^{-1})$ in the model charge graph. The omitted fast mass is compact after energy localization by its growing gap and compact localization in the interior.

Combining the existing assembled current identity with (17)--(18) gives the physical Mourre estimate

$$
\boxed{
\eta_3(H)i[H,A_*]\eta_3(H)
\ge c_U\eta_3(H)^2+K_U,
\qquad K_U=K_U^*\in\mathcal K.
}
\tag{19}
$$

Equivalently, before applying (13), the current is the sum of the actual lifted model currents $f_a(K_a)i[K_a,a_{*,a}]f_a(K_a)$ plus a compact error. Proper channels contain $a_*+a_y$ and regular channels contain total Cartan dilation. Compactness here is global physical compactness after spectral localization. The persistent child remainder itself has not been declared globally compact.

## Local Dini regularity

The construction also preserves the regularity needed for the [local Dini criterion](local-mourre-dini-criterion.md). The following details ensure that (19) alone is not being used as a limiting absorption theorem.

First, the compact child operator (7) has a Dini orbit under $a_\pi$ and the established power-tail approximation. The finite-rank change from $a_2^0$ is bounded, so the change of conjugating group costs $O(|t|)$ for any bounded observable. On a fixed child energy support, $e^{ish}\eta(h)$ has a bounded commutator with $a_\pi$, locally uniformly for $s$ in a finite interval. This is ordinary first-order functional calculus for the smooth compact function $\lambda\mapsto e^{is\lambda}\eta(\lambda)$. It transfers the Dini modulus of $K_\eta$ to both $d_T$ and $\overline K_T$.

Their internal power tails are retained as well. If $K_{\eta,L}$ is an approximant with a polynomial first-position bound, then $e^{ish}\eta(h)K_{\eta,L}\eta(h)e^{-ish}$ has such a bound for $0\le s\le T$. Indeed $[\langle B\rangle,e^{ish}\eta(h)]$ is bounded by the physical charge Fourier calculus, uniformly on this finite $s$ interval. Its approximation error is unchanged in norm. Optimization of the cutoff scale supplies a positive power tail. The fixed positive-eigenvector and ground factors in (6) obey the same approximation scheme.

Second, the established internally truncated intertwiner transfers these product Dini bounds to the actual persistent lift. If $T_L=g(H)I_a\kappa_L f(K_a)$ is the old intertwiner and $a_a$ its old product generator, then

$$
A_*T_L-T_L(a_a+d)
=(A_0T_L-T_La_a)+DT_L-T_Ld.
\tag{20}
$$

The first term has the proved polynomial bound in $L$, and the last two are bounded. This proves the same domain inclusion and polynomial bound for the new pair. Duhamel and the internal power tail therefore give a Dini modulus for the new localized child current, exactly as in the localized-intertwiner argument.

Finally, the radius-decaying errors in (17) have compact truncations with polynomial physical first-position bounds. The finite differential order is unchanged, and the internally nonlocal factors have the compact approximants just described. With the spectral factors fixed, these statements give

$$
\|E-E_R\|\le CR^{-\epsilon},
\qquad
\|\rho E_R\|+\|\rho E_R^*\|\le CR^M
\tag{21}
$$

for some fixed $\epsilon>0$ and $M<\infty$. Apply (15) and optimize $R$ to obtain a Hölder modulus. The old decaying errors already have this property. Also, replacing the conjugating group of $A_0$ by that of $A_*$ costs at most $2|t|\|D\|\|E\|$ for any bounded $E$. Therefore

$$
\boxed{
\int_0^1
\|e^{itA_*}\eta_3(H)i[H,A_*]\eta_3(H)e^{-itA_*}
-\eta_3(H)i[H,A_*]\eta_3(H)\|\,\frac{dt}{t}<\infty.
}
\tag{22}
$$

Every assertion here is local on a fixed spectral plateau. No global Dini inheritance under a parent filter is invoked.

## Parent point removal

Let $\Pi_I$ be as in the statement. Every vector in its range belongs to $D(\rho)$ by the all-label moment theorem, and hence to $D(A_*)$ by (15). Thus $A_*\Pi_I$ is bounded finite rank. The operator

$$
A_Q=Q_IA_*Q_I
\tag{23}
$$

is a bounded self-adjoint perturbation of $A_*$ on the same domain and reduces $Q_I\mathcal H$. Since $\Pi_I$ commutes with $H$,

$$
i[H,A_Q]=Q_Ii[H,A_*]Q_I.
\tag{24}
$$

The finite projection $\Pi_I$ is of class $C^1(A_*)$ because its range lies in $D(A_*)$. Multiplication of the localized current by $Q_I$ therefore preserves its Dini modulus, and the bounded change of group from $A_*$ to $A_Q$ preserves it again. This needs only the first spatial moment, not an unproved high graph power at a threshold.

On the reduced space, a shrinking spectral interval about any $e\in I$ converges strongly to zero: the eigenprojection at $e$ has been removed. Its compression of $K_U$ therefore tends to zero in norm. Shrinking that interval in (19) gives a strict positive commutator on $Q_I\mathcal H$. A finite cover of $I$ and the local Dini criterion give its $\langle A_Q\rangle^{-q}$ weighted resolvent bound and continuous boundary values for $q>1/2$.

The physical weight conversion follows from

$$
\langle A_Q\rangle^qQ_I\rho^{-q}\in\mathcal B,
\qquad 0\le q\le1.
\tag{25}
$$

For $q=1$, this uses $A_Q\rho^{-1}\in\mathcal B$ and $A_QQ_I=A_Q$; the finite-rank correction in (23) is bounded. Interpolation gives the other exponents. For $s>1/2$, take $1/2<q\le\min\{s,1\}$ and multiply by the remaining bounded spatial weight. The spectral portion separated from $I$ is uniformly bounded by elementary spectral calculus. This proves (2), including norm continuity of its two boundary values.

## Product localization

The physical bound has an immediate higher-rank product consequence. Choose a fixed smooth $\omega$ supported in the interior of $I$, and retain the same point removal $Q_I$. For $1/2<s<1$, the positive imaginary part of the resolvent at height $a$ gives, uniformly for a centered interval contained in the fixed neighborhood,

$$
\|\chi_{\rho\le L}Q_I\mathbf1_{[e-a,e+a]}(H)\|^2
\le C_s a\langle L\rangle^{2s}.
\tag{26}
$$

Indeed the scalar imaginary resolvent multiplier is at least $1/(2a)$ on that interval. Apply (2) between the same physical weights, then use $\|\chi_{\rho\le L}\rho^s\|\le\langle L\rangle^s$. Spectral cutoffs and $Q_I$ remain inside the spectral sandwich; they need not commute with the spatial cutoff.

For the exact product $\mathcal K=H_3+T_y$ with any independent nonnegative outer kinetic operator, direct integration over its spectral resolution yields

$$
\boxed{
\|\chi_{\rho\le\delta R}Q_I\omega(H_3)
\mathbf1_{\{|\mathcal K-E|\le cR^{-2}\}}\|
\le C_{s,\omega}\sqrt c\,R^{-1}\langle\delta R\rangle^s.
}
\tag{27}
$$

Take $R$ large enough that any interval meeting $\operatorname{supp}\omega$ lies in the fixed LAP neighborhood; spectral fibers outside that neighborhood then vanish after $\omega$. The estimate permits arbitrary child/outer energy correlations. For fixed $\delta,c>0$ it tends to zero as $R\to\infty$ because $s<1$.

This treats every fixed nonthreshold positive child window in the complete SU(3) angular space, including neighborhoods of actual SU(3) eigenvalues after their physical projections have been removed. The inherited point channels removed by $Q_I$ still require their own treatment. The estimate concerns the exact product; passing to the actual SU(4) extraction requires the separate interaction and source control.

## Spectral consequence and endpoint boundary

Equation (2) excludes singular continuous spectral measure on $(0,\infty)\setminus\Sigma_2^+$. The remaining set $\Sigma_2^+$ is countable, indeed locally finite. A continuous measure gives zero mass to a countable set. This proves (3) without a limiting absorption estimate at any of its points.

The threshold limitation is visible in (12): when $e$ approaches a child point energy from above, the corresponding outer kinetic lower bound tends to zero. At the exact threshold the product current on that child eigenspace is $2T_y$ and has no positive constant. Neither compact-error absorption in (19) nor the strict local Dini criterion handles that degeneracy. The previously established [critical positive-threshold bound](positive-threshold-endpoint-localization.md) remains restricted to its finite high ordinary sector; this note does not extend it to unrestricted low rows.

All correction times, tail constants, model cutoffs, compact-error radii and parent spectral neighborhoods depend on the fixed energy window and its distance from the child point set. No polynomial upper-energy budget follows from the qualitative average (10). The result provides the full positive absolutely continuous spectral representation, with true point states retained as a separate locally finite possibility. Existence, absence and unboundedness of those positive point states remain unresolved.
