# Spectator planar oscillatory channel

Date: 2026-10-23. Batch: 079. Status: a global oscillatory finite-time blowup channel and its attracting normalized return shape, deduced from the new finite return-window certificate; new deductions await independent review. The unit [ENTRY](../ENTRY.md) was read fully. Inputs are the new [uniform return-window certificate](spectator-planar-return-window-certificate.md), the accepted [actual second-port enclosure](spectator-planar-next-port-certificate.md), and the exact axial Hamiltonian and finite canonical section geometry. No old certificate, trajectory, spectrum, or numerical calculation is rerun here.

The distinguished actual axial trajectory from batch 078 undergoes infinitely many further cubic crossings in a finite remaining physical time. Its configuration norm tends to infinity, while its cubic coordinate has excursions of alternating sign. Its normalized direction converges to one exact relative discrete self-similar orbit. A shear reflection occurs after two returns; four returns give literal discrete self-similarity without that reflection. These are global statements inside the exact axial invariant sector of the full scalar model. General full-coordinate perturbations retain the previously proved finite compositions, not an infinite shadowing theorem.

## Certified return datum

Use the exact axial canonical coordinates

$$
q=(x,z),\qquad p=(p_x,p_z)=(\dot x,-\dot z),
$$

with Hamiltonian

$$
H=\frac12(p_x^2-p_z^2)
+\frac\kappa4x^4-\frac\beta2x^2z^2+\frac\alpha4z^4,
\qquad \alpha=3\mu^2,\quad \beta=18\mu^2.
$$

The original cubic coordinate is \(c=\sqrt\mu\,z e_c\). The fixed-space embedding is an exact invariant symplectic subspace of the full forty-five-coordinate scalar Hamiltonian, and every physical moment vanishes on it. Throughout this note the coefficients are fixed along each trajectory and range over the accepted box

$$
\begin{aligned}
\mu&\in[0.4569465810434636,\ 0.4569465810454636],\\
\kappa&\in[0.7266024339374262,\ 0.7266024339394262].
\end{aligned}
$$

Normalize a zero-energy port with positive cubic velocity by

$$
Y_\eta(0)=\left(1,0,\eta,-\sqrt{\eta^2+\kappa/2}\right),
\qquad
I=\left[-\frac{24}{25},-\frac{37}{40}\right]=[-0.96,-0.925].
\tag{1}
$$

The actual batch-078 second-port direction lies in \([-0.929875,-0.929824]\subset I\), uniformly over the same coefficient box.

Write

$$
D_R(q,p)=(Rq,R^2p),\qquad
\mathscr R(x,z,p_x,p_z)=(-x,z,-p_x,p_z).
$$

The reflection \(\mathscr R\) is canonical and commutes with this exact axial Hamiltonian. No extension of it to a symmetry of the complete forty-five-coordinate Hamiltonian is assumed.

Let \(S(\eta)\) be the physical duration from (1) to its second subsequent cubic zero. The new certificate proves existence of this finite segment for every \(\eta\in I\), excludes skipped cubic zeros, and proves transverse crossings with nonzero shear positions at its ports. Its endpoint has \(x<0\), \(p_x>0\), and \(\dot z>0\). Define the positive amplitude \(A(\eta)\) and normalized direction \(g(\eta)\) by the exact identity

$$
Y_\eta(S(\eta))
=D_{A(\eta)}\mathscr R Y_{g(\eta)}(0).
\tag{2}
$$

Thus \(A=-x_{\rm out}>0\) and \(g=-p_{x,\rm out}/|x_{\rm out}|^2\). The symbol \(g\) denotes this normalized two-return map, including the shear reflection which restores positive initial shear position. The certificate gives the uniform strict bounds

$$
\boxed{
g(I)\subset\operatorname{int}I,\qquad
3<A(\eta)<4,\qquad 2<S(\eta)<3.
}
\tag{3}
$$

All conclusions below use only these coarse thresholds and the stated finite-segment properties. The narrower numerical images and scale/time enclosures remain recorded in the certificate.

Transversality and smooth dependence for the polynomial Hamiltonian make \(g,A,S\) smooth on a neighborhood of the compact parameterized interval. No derivative integration is needed for the crucial identity. On the zero-energy section \(z=0\), the symplectic form is \(dx\wedge dp_x\). In coordinates \(x=R>0\), \(p_x=R^2\eta\), it is \(R^2dR\wedge d\eta\). The Hamiltonian hitting map followed by the canonical sector reflection is symplectic, so its expression \((R,\eta)\mapsto(RA(\eta),g(\eta))\) gives

$$
\boxed{A(\eta)^3g'(\eta)=1.}
\tag{4}
$$

This statement concerns the exact zero-energy port map, not the enclosing rectangular phase boxes used during validation.

## Contracting normalized direction

Equations (3)–(4) imply

$$
\frac1{64}<g'(\eta)<\frac1{27},\qquad \eta\in I.
$$

The closed interval \(I\) is complete and \(g\) maps it into itself. Hence there is a unique fixed direction \(\eta_*\in\operatorname{int}I\). For every \(\eta_0\in I\), including the actual batch-078 direction,

$$
\boxed{
\eta_n:=g^n(\eta_0),\qquad
|\eta_n-\eta_*|
\le27^{-n}|\eta_0-\eta_*|
\le\frac7{200}\,27^{-n}.
}
\tag{5}
$$

This is attraction of the normalized direction. The physical amplitude expands, so the assertion does not describe a bounded attracting orbit in the original phase space. Since \(g\) is increasing, an initial direction on either side of \(\eta_*\) stays on that side and moves toward it.

## Scale and physical time

Start at any physical scale \(R_0>0\) and time \(t_0\), with state \(D_{R_0}Y_{\eta_0}(0)\). Quartic homogeneity and the sector reflection give the exact recurrences

$$
\begin{aligned}
R_{n+1}&=R_n A(\eta_n),\\
t_{n+1}-t_n&=\frac{S(\eta_n)}{R_n},\\
Y(t_n)&=\mathscr R^nD_{R_n}Y_{\eta_n}(0).
\end{aligned}
\tag{6}
$$

Each step in (6) represents two actual cubic returns. The next step is justified by the actual symmetry of the restricted Hamiltonian and the inclusion \(\eta_{n+1}\in I\); no new numerical flight is required for later iterates.

For \(n\ge1\),
\(3^nR_0<R_n<4^nR_0\). Define

$$
T=t_0+\sum_{n=0}^{\infty}\frac{S(\eta_n)}{R_n}.
$$

The series converges. More precisely, applying (3) to the remaining series at every cycle port gives

$$
\boxed{
\frac83<R_n(T-t_n)<\frac92,
\qquad n\ge0.
}
\tag{7}
$$

Indeed \(R_{n+j}/R_n<4^j\), \(S(\eta_{n+j})>2\) give the lower geometric sum \(2/(1-1/4)=8/3\). The corresponding upper sum is \(3/(1-1/3)=9/2\). In particular the initial remaining physical time lies strictly between \(8/(3R_0)\) and \(9/(2R_0)\).

The finite validated segments concatenate into a solution on every \([t_0,t_n]\), hence on \([t_0,T)\). Since \(|x(t_n)|=R_n\to\infty\), no finite phase-space extension through \(T\) is possible. Thus \(T\) is its actual maximal forward time.

The divergence is not restricted to the port subsequence. Parameterize each normalized finite segment by its fractional time \(s/S(\eta)\in[0,1]\). These segments form a compact family. Their configuration vector \((x,z)\) never vanishes: in the interior away from ports one has \(z\ne0\), while each certified cubic zero has \(x\ne0\). Therefore there are constants \(m_Q,M_Q>0\) bounding the normalized configuration norm from below and above on the entire family. The same family gives a finite upper bound for normalized momentum.

For \(t\in[t_n,t_{n+1}]\), equation (7) and \(A(\eta_n)<4\) imply
\(2/3<R_n(T-t)<9/2\). Scaling the compact-family bounds consequently gives

$$
\boxed{
\frac{C_1}{T-t}\le |q(t)|\le\frac{C_2}{T-t},\qquad
|p(t)|\le\frac{C_3}{(T-t)^2},
\qquad t_0\le t<T,
}
\tag{8}
$$

with positive finite constants uniform over the coefficient box when the initial scale is restricted to a compact positive interval. The two-coordinate norm and its full scalar embedding are uniformly equivalent because \(\mu\) stays in a compact positive interval. No lower momentum norm bound is needed here.

Between the first and second new cubic zeros the sign of \(z\) is negative, and between the initial and first new zero it is positive. The shear reflection leaves \(z\) unchanged. Thus infinitely many sign changes and simple cubic zeros accumulate at \(T\). The profile convergence proved below gives positive and negative cubic excursions of size comparable to \(R_n\), so the cubic coordinate is unbounded in both signs. The shear positions at the cycle ports themselves alternate as \(x(t_n)=(-1)^nR_n\).

## Port energy growth

At every zero-energy cubic port, the positive shear energy and cubic momentum satisfy

$$
H_{s,n}=R_n^4\left(\frac{\eta_n^2}{2}+\frac\kappa4\right)
=\frac\mu2|p_{c,n}|^2.
$$

The accepted coefficient interval is contained in \(363/500<\kappa<3/4\). Consequently (3) and \(\eta_n,\eta_{n+1}\in I\) give the strict discrete growth bounds

$$
\boxed{
\begin{aligned}
\frac{H_{s,n+1}}{H_{s,n}}
&>81\,
\frac{2(37/40)^2+363/500}{2(24/25)^2+3/4}>76,\\
\frac{|p_{c,n+1}|}{|p_{c,n}|}&>\sqrt{76},\\
\frac{|x p_x|(t_{n+1})}{|x p_x|(t_n)}
&>27\frac{37/40}{24/25}>26.
\end{aligned}}
\tag{9}
$$

Here \(x p_x=R_n^3\eta_n<0\), independent of the reflection parity. These inequalities compare the cycle ports; no monotonicity between ports is asserted. The total Hamiltonian remains exactly zero, with the positive and negative contributions cancelling.

## Relative discrete self-similarity

Set

$$
a=A(\eta_*)\in(3,4),\qquad
S_*=S(\eta_*)\in(2,3),\qquad
B_*:=\frac{S_*}{1-a^{-1}}.
$$

The trajectory starting at \(Y_{\eta_*}(0)\) has exact cycle scales and times

$$
R_n=a^n,\qquad t_n=B_*(1-a^{-n}).
\tag{10}
$$

Each normalized cycle is the same finite segment, with the factor \(\mathscr R^n\). Copies indexed by all integers match under the Hamiltonian flow, so they define a trajectory \(Y_*(t)\) for \(-\infty<t<B_*\), tending to the origin backward and blowing up at \(B_*\). Its precise scaling identities are

$$
\boxed{
\begin{aligned}
Y_*\left(B_*-\frac\tau a\right)
&=D_a\mathscr R\,Y_*(B_*-\tau),\\
Y_*\left(B_*-\frac\tau{a^2}\right)
&=D_{a^2}Y_*(B_*-\tau),
\qquad \tau>0.
\end{aligned}}
\tag{11}
$$

The first line is relative discrete self-similarity inside the axial sector. The second line is literal discrete self-similarity after four subsequent cubic crossings, with configuration dilation \(a^2\) and momentum dilation \(a^4\). It uses \(\mathscr R^2=1\), not an unproved full-system extension of the reflection.

Define its balanced profile by

$$
\mathcal Q(u)=\tau q_*(B_*-\tau),\qquad
\mathcal P(u)=\tau^2p_*(B_*-\tau),\qquad u=-\log\tau.
$$

With \(L=\log a\), equation (11) gives

$$
\boxed{
(\mathcal Q,\mathcal P)(u+L)
=\mathscr R(\mathcal Q,\mathcal P)(u),\qquad
(\mathcal Q,\mathcal P)(u+2L)
=(\mathcal Q,\mathcal P)(u).
}
\tag{12}
$$

This is a smooth, nonconstant periodic balanced profile. In particular, its shear component reverses after \(L\), so \(L\) is not a period of the full profile. Its cubic component has both positive and negative excursions. The profile solves the usual exact homogeneous blowup equations \(\mathcal Q'=G\mathcal P-\mathcal Q\), \(\mathcal P'=-\nabla V_4(\mathcal Q)-2\mathcal P\), with \(G=\operatorname{diag}(1,-1)\) in the present axial canonical coordinates.

## Asymptotic profile of the actual channel

The global contraction bound (5) can be sharpened at its fixed point. Let

$$
d=g'(\eta_*)=a^{-3}\in(1/64,1/27),\qquad
\delta_n=\eta_n-\eta_*.
$$

Smoothness gives

$$
\delta_{n+1}=d\delta_n+O(\delta_n^2).
\tag{13}
$$

Equation (5) implies \(\sum_n|\delta_n|<\infty\). If the initial direction is not fixed, monotonicity of \(g\) makes every \(\delta_n\) nonzero with the same sign. For sufficiently large \(n\), the ratios \(\delta_{n+1}/(d\delta_n)=1+O(\delta_n)\) have a convergent nonzero product. Therefore \(\delta_n=O(d^n)\). The fixed initial direction satisfies the same bound trivially.

Smoothness of \(A,S\) and the summable direction error then give a finite constant

$$
R_\infty:=R_0\prod_{j=0}^{\infty}\frac{A(\eta_j)}a>0
$$

and the asymptotics

$$
\boxed{
\begin{aligned}
\eta_n-\eta_*&=O(a^{-3n}),\\
R_n&=R_\infty a^n\bigl[1+O(a^{-3n})\bigr],\\
R_n(T-t_n)&=B_*+O(a^{-3n}).
\end{aligned}}
\tag{14}
$$

For the second line, take logarithms and bound the tail of \(\sum_j[\log A(\eta_j)-\log a]\) by \(Ca^{-3n}\). For the third line, write the exact remaining-time series as

$$
R_n(T-t_n)=\sum_{j=0}^{\infty}
\frac{S(\eta_{n+j})}{\prod_{k=0}^{j-1}A(\eta_{n+k})}.
$$

Each product differs from \(a^j\) by a relative \(O(a^{-3n})\), uniformly in \(j\), and the summable geometric weights give the stated error.

There is also convergence throughout each cycle. Smooth dependence of the compact finite family gives, uniformly for \(0\le\sigma\le1\),

$$
Y_{\eta_n}(\sigma S(\eta_n))
=Y_{\eta_*}(\sigma S_*)+O(a^{-3n}).
$$

Its physical copy is multiplied by \(\mathscr R^nD_{R_n}\). At the corresponding physical time \(t=t_n+\sigma S(\eta_n)/R_n\), equation (14) gives

$$
R_n(T-t)=B_*-\sigma S_*+O(a^{-3n}).
$$

The leading factor is bounded below by \(B_*/a>0\). Comparing its logarithm with the profile phase in (12), and using \(R_n\sim R_\infty a^n\), proves the uniform physical-time profile estimate

$$
\boxed{
\begin{aligned}
(T-t)q(t)
&=\mathcal Q\bigl(-\log[R_\infty(T-t)]\bigr)
+O((T-t)^3),\\
(T-t)^2p(t)
&=\mathcal P\bigl(-\log[R_\infty(T-t)]\bigr)
+O((T-t)^3).
\end{aligned}}
\tag{15}
$$

The phase includes the parity of the cycle through the \(2L\)-periodic full profile; it is not reduced modulo \(L\). The power three comes from the exact derivative \(d=a^{-3}\), not from an unproved numerical contraction rate.

Equivalently, let \(Y_{\rm DSS}(t)\) be the exact discrete self-similar solution whose blowup time is \(T\) and whose logarithmic phase is matched by \(R_\infty\). It is obtained from \(Y_*\) by the physical dilation and time translation
\(Y_{\rm DSS}(t)=D_{R_\infty}Y_*(B_*-R_\infty(T-t))\). Then

$$
\boxed{
q(t)-q_{\rm DSS}(t)=O((T-t)^2),\qquad
p(t)-p_{\rm DSS}(t)=O(T-t).
}
\tag{16}
$$

These are classical trajectory estimates. They apply to the actual batch-078 direction because it lies in the certified interval, without assuming that it already equals the fixed direction. Choosing interior phases of the positive and negative cubic arcs in (15) also proves the two unbounded signs of the cubic excursions asserted above.

## Parameter and full-system scope

The contraction constant \(1/27\), scale bounds, remaining-time bounds, and port energy growth are uniform over the accepted \((\mu,\kappa)\) box. The fixed direction depends continuously, and locally smoothly, on these coefficients: its defining equation has derivative \(1-g'(\eta_*)\ge26/27\) in the fixed-point variable. Smooth finite-flow dependence and the same uniform gap give the corresponding parameter dependence of \(a,S_*\) and the normalized discrete self-similar profile. On compact positive initial-scale sets, the error bounds in (14)–(16) can also be chosen uniformly; the requisite finite-flow derivatives are bounded on the compact certified family, and \(1/64<d<1/27\).

The trajectory studied here is an actual solution of the full scalar Hamiltonian because its axial fixed sector is exactly invariant. Within that sector, the entire interval \(I\) at arbitrary positive scale has the proved future. The full physical moment constraints remain exactly zero.

For a general nearby trajectory carrying all forty-five coordinates, the accepted [strong-exit gluing](spectator-planar-strong-exit-gluing.md) and finite canonical maps imply each fixed finite number of return passages, after taking its initial perturbation sufficiently small. The quantifiers are \(\text{for every finite }N\text{, there exists an admissible perturbation size }\varepsilon_N>0\). The present one-dimensional contraction does not produce one positive full-coordinate neighborhood valid for all \(N\). In particular it supplies no normal Floquet stability theorem, no replacement of the original \(SO(5)\) stratum by a regular quotient, and no infinite full-coordinate shadowing result.

The large scales and finite-time singularity belong to the homogeneous quartic scalar normal Hamiltonian. They do not establish uniform validity of the original BFSS normal approximation at unbounded normal coordinates. No Clifford sector, quantum reducing axial space, endpoint operator domain, quantum reinjection, or normalizable state is inferred from this oscillatory classical channel.
