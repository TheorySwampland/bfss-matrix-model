# SU(2) relative spectral limit

The adaptive-coordinate [global upper bound](su2-global-heat-upper.md) and the [full-valley lower count](su2-infrared-count.md) match for the actual ordinary singlet trace at fixed rank \(N=2\). This note proves the spectral and thermal consequences of those two estimates. The Hamiltonian, positive scalar regulator, and energy zero are exactly those in [the problem](../input/problem.md).

The limit here takes \(m\downarrow0\) at fixed \(N=2\). It neither interchanges the prescribed limits nor establishes a statement uniform in rank.

The subsequent [fixed-rank Cartan theorem](fixed-rank-cartesian-infrared.md) proves the analogous full Cartan coefficient as a lower bound at every fixed \(N\): \(\liminf m^{9(N-1)}Z_{N,m}(\beta)\ge256^{N-1}/(N!\beta^{9(N-1)})\). The equality and relative thermal conclusions below still rely on the matching upper bound proved specifically for \(N=2\).

## Statement

Write

\[
Z_m(\beta)=\operatorname{Tr}_{\rm singlet}e^{-\beta H_{2,m}},
\qquad
\mathscr N_m(u)=\operatorname{Tr}_{\rm singlet}
\mathbf1_{[0,u]}(H_{2,m}).
\]

For every fixed \(\beta,u>0\),

\[
\boxed{
\lim_{m\downarrow0}m^9 Z_m(\beta)=128\beta^{-9},
\qquad
\lim_{m\downarrow0}m^9\mathscr N_m(u)=\frac{128u^9}{9!}.
}
\tag{1}
\]

Consequently, for any fixed \(a>0\),

\[
\boxed{
\lim_{m\downarrow0}\frac{Z_m(a\beta)}{Z_m(\beta)}=a^{-9},
\qquad
\lim_{m\downarrow0}\frac{\mathscr N_m(au)}{\mathscr N_m(u)}=a^9.
}
\tag{2}
\]

In particular, both \(Z_m(\beta/2)/Z_m(\beta)\) and \(\mathscr N_m(2u)/\mathscr N_m(u)\) tend to \(2^9=512\). The physical unnormalized Gibbs energy and the problem's normalized energy satisfy

\[
\boxed{
\lim_{m\downarrow0}
\frac{\operatorname{Tr}_{\rm singlet}(H_{2,m}e^{-\beta H_{2,m}})}{Z_m(\beta)}
=\frac9\beta,
\qquad
\lim_{m\downarrow0}E_{2,m}(t)=\frac94t.
}
\tag{3}
\]

Thus the fixed-rank thermal energy is bounded uniformly for sufficiently small positive mass at each fixed positive temperature. No ground-energy subtraction is used.

## Matching heat estimate

The two companion arguments prove, respectively,

\[
\limsup_{m\downarrow0}m^9Z_m(\beta)\le128\beta^{-9},
\qquad
\liminf_{m\downarrow0}m^9Z_m(\beta)\ge128\beta^{-9}.
\tag{4}
\]

Their agreement depends on retaining the complete commuting valley and its discrete gauge identification. The lower construction is an exact singlet isometry for all \(256\) Cartan fermion states, over a nine-dimensional slow Weyl halfspace. Its kinetic coefficient tends to the exact value \(1/4\). The upper argument chooses the principal color direction of the entire \(3\times9\) configuration, keeps the fast kinetic coefficient unchanged, and estimates all fast states by an annihilation-square inequality. Its gauge connection is retained through a finite-Hermite heat-kernel comparison. The Weyl projection contributes a factor \(1/2\) to the divergent identity term; the antipodal heat term stays bounded as \(m\downarrow0\). A global Dirichlet IMS cover gives mass-independent trace bounds on the remaining region.

These are bounds on the full singlet trace, not assertions that it equals an auxiliary Cartan trace at positive mass. Combining (4) proves the first limit in (1).

## Spectral measure

Heat convergence at every positive inverse temperature also fixes the leading count at every positive threshold. The following argument supplies that step without differentiating an asymptotic formula or assuming spectral-density convergence.

Let \(\nu_m\) be the counting measure of \(H_{2,m}\), including multiplicity. Its support lies in \([0,\infty)\). Fix \(\beta_0>0\) and define the finite measure

\[
d\mu_m(E)=m^9e^{-\beta_0E}\,d\nu_m(E).
\tag{5}
\]

Push it to \([0,1]\) by \(x=e^{-E}\), assigning no mass to \(x=0\), and denote the resulting measure by \(\widehat\mu_m\). For every integer \(k\ge0\), the heat limit gives

\[
\int_0^1x^k\,d\widehat\mu_m(x)
=m^9Z_m(\beta_0+k)
\longrightarrow128(\beta_0+k)^{-9}.
\tag{6}
\]

These are exactly the moments of the pushforward \(\widehat\mu_0\) of

\[
d\mu_0(E)=\frac{128}{8!}E^8e^{-\beta_0E}\,dE.
\tag{7}
\]

The \(k=0\) case bounds and determines the total masses. Uniform polynomial approximation of continuous functions on \([0,1]\), followed by (6), therefore proves weak convergence \(\widehat\mu_m\to\widehat\mu_0\). There is no unspecified mass escaping to \(x=0\): the zeroth moment is included in the compact-space argument.

For fixed \(u>0\),

\[
m^9\mathscr N_m(u)
=\int_0^1x^{-\beta_0}\mathbf1_{[e^{-u},1]}(x)
\,d\widehat\mu_m(x).
\tag{8}
\]

The integrand is bounded on its support and has only one discontinuity, at \(e^{-u}\). The limit measure has no atom there by (7), so bounded continuous approximations from above and below pass (8) to the limit. This gives

\[
\lim_{m\downarrow0}m^9\mathscr N_m(u)
=\frac{128}{8!}\int_0^u E^8\,dE
=\frac{128u^9}{9!},
\tag{9}
\]

and proves the second limit in (1). Since both limits in (1) are strictly positive, ordinary division proves (2).

## Thermal derivative

For each \(m>0\), set

\[
f_m(\beta)=\log\bigl(m^9Z_m(\beta)\bigr).
\tag{10}
\]

The finite heat trace at every positive inverse temperature implies differentiability: for example \(E e^{-\beta E}\le C_\beta e^{-\beta E/2}\) controls the first spectral derivative, and the same argument controls the second. Therefore \(f_m\) is convex and

\[
f_m'(\beta)=-\frac{\operatorname{Tr}_{\rm singlet}
(H_{2,m}e^{-\beta H_{2,m}})}{Z_m(\beta)}.
\tag{11}
\]

The heat limit proves pointwise convergence

\[
f_m(\beta)\longrightarrow f_0(\beta)=\log128-9\log\beta.
\tag{12}
\]

For \(0<h<\beta\), convexity gives

\[
\frac{f_m(\beta)-f_m(\beta-h)}h
\le f_m'(\beta)
\le\frac{f_m(\beta+h)-f_m(\beta)}h.
\tag{13}
\]

First take \(m\downarrow0\) using (12), and then \(h\downarrow0\). The two limiting secants converge to \(f_0'(\beta)=-9/\beta\), so (11) proves (3). This is a convexity argument for convergence of derivatives; it does not exchange a derivative with a bare pointwise limit. The normalization \(N^2=4\) and \(\beta=t^{-1}\) give the final factor \(9t/4\).

## Ground shift and scope

Let \(E_0(m)=\inf\sigma(H_{2,m})\). Positivity gives \(E_0(m)\ge0\). Equation (9) gives nonzero count below every fixed \(u>0\) for sufficiently small mass, so \(E_0(m)\to0\). If one separately defines the shifted count

\[
\mathscr N_m^{\rm sh}(u)
=\operatorname{Tr}_{\rm singlet}\mathbf1_{[0,u]}
(H_{2,m}-E_0(m)),
\]

then \(\mathscr N_m^{\rm sh}(u)=\mathscr N_m(u+E_0(m))\). For each fixed \(\epsilon>0\), eventually

\[
\mathscr N_m(u)\le\mathscr N_m^{\rm sh}(u)
\le\mathscr N_m(u+\epsilon).
\]

Equation (9), followed by \(\epsilon\downarrow0\), gives the same leading count and relative-count limit for this auxiliary shifted operator. The physical results (1)–(3) already hold without this shift.

The result identifies the leading infrared coefficient only at \(N=2\), where there is a single relative color direction and the complete noncommuting complement has a quartic trace bound. At higher rank, partially commuting cluster configurations add strata that this principal-color calculation does not cover. No fixed-window comparison uniform in rank, no simultaneous low-temperature estimate, and no conclusion about the prescribed \(N\to\infty\), then \(m\downarrow0\), then \(t\downarrow0\) sequence follows here. In particular, the linear fixed-rank law (3) does not contradict the proposed rank-first \(t^{14/5}\) law.

The spectral-measure and convexity arguments were independently reviewed. The geometric, gauge, operator-domain, and infinite-fiber details belong to the two companion proofs and their [independent review](su2-global-heat-review.md).
