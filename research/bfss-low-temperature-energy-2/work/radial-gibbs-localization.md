# Actual radial Gibbs localization

The positive-mass BFSS Gibbs state admits a quantitative decomposition into Gibbs states of exact physical Dirichlet radius intervals. Randomizing the interval boundaries and making their overlap thin gives a relative-entropy error that tends to zero with rank, independently of the scalar mass. Both the full interval angular operator and the original fermion interaction are retained. This is an actual Gibbs approximation, not a replacement by a frozen angular ensemble.

Write \(y=\sqrt W/N=|X|/\sqrt{2N}\). For interval width \(\delta>0\), overlap parameter \(0<\varepsilon<1/4\), and \(\beta,s>0\), the construction below gives an averaged physical Dirichlet partition function \(\overline Z\) and its normalized Gibbs mixture \(\overline\gamma\), with

\[
\boxed{
e^{-\beta\Delta}\le\frac{\overline Z}{Z}\le1+2\varepsilon,
\qquad
\|\rho-\overline\gamma\|_1
\le\sqrt{2\beta\Delta}
+\sqrt{2\log(1+2\varepsilon)+2\beta\Delta},
\qquad
\Delta=\frac{C_\vartheta}{4N^2\varepsilon\delta^2}.
}
\tag{1}
\]

In particular, on any compact positive inverse-temperature interval, take \(\delta_N=N^{-\alpha}\), \(\varepsilon_N=N^{\alpha-1}\), with \(0<\alpha<1\), for sufficiently large \(N\). The radial mesh tends to zero, \(\overline Z/Z\to1\), and \(\|\rho-\overline\gamma\|_1\to0\), uniformly over all positive masses. The average conditional Gibbs approximation also holds in trace norm, as specified in (14) below.

The [entry](../ENTRY.md) was read in full. The exact radial Hilbert decomposition is that of [angular heat trace reduction](angular-heat-trace-reduction.md). The same radial kinetic normalization appears in [band-limited radius transport](band-limited-radius-transport.md). The proof here uses the scalar radial IMS identity and Gibbs relative entropy; it does not require the filtered supercharge to be an isometry.

## Exact interval Hamiltonian

Fix the original physical operator \(H=H_s\), its heat trace \(Z=\operatorname{Tr}_{\rm phys}e^{-\beta H}\), and \(\rho=e^{-\beta H}/Z\). In radial half-density variables,

\[
\mathcal H_{\rm phys}=L^2((0,\infty),dy)\otimes\mathcal H_{\rm ang,N},
\qquad
H=-\frac1{4N^2}\partial_y^2+B_N(y)+sN^2y^2.
\tag{2}
\]

The angular operator \(B_N(y)\) is the exact physical angular part of \(H_0\), including its centrifugal and fermionic terms. It is not replaced anywhere below.

For an open interval \(I\subset(0,\infty)\), possibly adjacent to zero, let \(H_I\) be the Friedrichs restriction of the physical form to vectors supported in \(I\). At finite interval endpoints this is the Dirichlet form restriction. At zero it retains the original physical Friedrichs boundary condition. The corresponding heat operator is embedded into the full physical Hilbert space by extending vectors by zero. Positive mass gives finite \(Z_I=\operatorname{Tr}e^{-\beta H_I}\).

If \(P_I\) denotes the position projection onto the interval, compression Jensen gives

\[
Z_I\le\operatorname{Tr}(P_Ie^{-\beta H}).
\tag{3}
\]

Indeed, for a normalized eigenvector \(\phi_k\) of \(H_I\), its zero extension has the same physical form expectation, and scalar spectral Jensen gives \(e^{-\beta\langle\phi_k,H\phi_k\rangle}\le\langle\phi_k,e^{-\beta H}\phi_k\rangle\). Sum over its orthonormal basis. This is a trace compression inequality, not an operator inequality between two exponentials.

## Shifted smooth partition

Choose a fixed smooth function \(\vartheta:\mathbb R\to[0,\pi/2]\) equal to zero on \(( -\infty,-1]\) and to \(\pi/2\) on \([1,\infty)\). Put

\[
C_\vartheta=\int_{\mathbb R}|\vartheta'(v)|^2\,dv,
\qquad a=\varepsilon\delta,
\qquad b_j(t)=t+j\delta,
\qquad 0\le t<\delta,
\]

and define, on \(y>0\),

\[
\chi_j^t(y)
=\sin\vartheta\left(\frac{y-b_j(t)}a\right)
\cos\vartheta\left(\frac{y-b_{j+1}(t)}a\right),
\qquad j\in\mathbb Z.
\tag{4}
\]

The transition strips are disjoint. At each boundary, the two nonzero functions are the sine and cosine of the same angle, so

\[
\sum_j(\chi_j^t)^2=1.
\]

Their supports lie in

\[
I_j(t)=(b_j(t)-a,b_{j+1}(t)+a)\cap(0,\infty),
\]

of length at most \((1+2\varepsilon)\delta\). Empty intervals are omitted. Write \(d\nu(t)=dt/\delta\). Translation averaging gives the exact pointwise identities, for every \(y>0\),

\[
\int_0^\delta\sum_j\mathbf1_{I_j(t)}(y)\,d\nu(t)=1+2\varepsilon,
\qquad
\int_0^\delta\sum_j|(\chi_j^t)'(y)|^2\,d\nu(t)
=\frac{C_\vartheta}{\varepsilon\delta^2}.
\tag{5}
\]

Clipping intervals at the origin does not change either identity at positive \(y\). The radial multipliers are bounded and Lipschitz in the original Cartesian coordinates, which suffices for form localization. The inherited boundary condition handles the origin; no boundary value of a self-adjoint radial momentum is used.

## Localization channel and entropy

For fixed \(t\), define the self-dual, trace-preserving and unital channel

\[
\Phi_t(\rho)=\sum_j\chi_j^t\rho\chi_j^t.
\]

The radial IMS identity gives the exact energy increase

\[
\Delta_t
:=\operatorname{Tr}(H\Phi_t(\rho))-\operatorname{Tr}(H\rho)
=\frac1{4N^2}\left\langle
\sum_j|(\chi_j^t)'|^2\right\rangle.
\tag{6}
\]

Every angular and scalar potential term commutes with the cutoff. Equation (5) therefore yields

\[
\int\Delta_t\,d\nu(t)=\Delta
=\frac{C_\vartheta}{4N^2\varepsilon\delta^2}.
\tag{7}
\]

The channel increases entropy. One direct justification uses Ky Fan majorization: for every finite-rank projection \(P\), \(0\le\Phi_t(P)\le1\) and \(\operatorname{Tr}\Phi_t(P)=\operatorname{rank}P\). Thus the ordered eigenvalue sums of \(\Phi_t(\rho)\) do not exceed those of \(\rho\), and entropy is Schur concave. All entropies here are finite: (6) gives finite energy, and comparison with a physical Gibbs state at \(\beta/2\) bounds the entropy of the output. Consequently

\[
0\le S(\Phi_t(\rho))-S(\rho),
\qquad
D(\Phi_t(\rho)\|\rho)
=\beta\Delta_t-\bigl[S(\Phi_t(\rho))-S(\rho)\bigr]
\le\beta\Delta_t.
\tag{8}
\]

The averaged output \(\overline\rho=\int\Phi_t(\rho)d\nu(t)\) therefore satisfies

\[
D(\overline\rho\|\rho)\le\beta\Delta,
\qquad
\|\overline\rho-\rho\|_1\le\sqrt{2\beta\Delta}.
\tag{9}
\]

For every bounded function of radius, and for every positive radius moment with finite expectation, the channel preserves the expectation exactly. This follows from \(\sum_j(\chi_j^t)^2=1\) and commutation with radial multiplication. Thus the localization step itself does not alter the mass expectation.

## Conditional Gibbs family

Put

\[
p_j(t)=\operatorname{Tr}(\chi_j^t\rho\chi_j^t),
\qquad
\sigma_j(t)=\frac{\chi_j^t\rho\chi_j^t}{p_j(t)},
\]

omitting terms of zero weight. For \(H_j(t)=H_{I_j(t)}\), set

\[
Z_j(t)=\operatorname{Tr}e^{-\beta H_j(t)},
\qquad
\gamma_j(t)=\frac{e^{-\beta H_j(t)}}{Z_j(t)},
\qquad
\overline Z=\int\sum_jZ_j(t)\,d\nu(t),
\qquad
\pi_j(t)=\frac{Z_j(t)}{\overline Z}.
\tag{10}
\]

Both \(p_j(t)d\nu(t)\) and \(\pi_j(t)d\nu(t)\) are probability distributions on the classical flag \((t,j)\). The first has a uniform shift marginal; the second need not. Equation (3), followed by the first identity in (5), gives

\[
\overline Z\le(1+2\varepsilon)Z.
\tag{11}
\]

Define their classical–quantum relative entropy by

\[
\mathscr D
=D_{\rm cl}(p\|\pi)
+\int\sum_jp_j(t)D(\sigma_j(t)\|\gamma_j(t))\,d\nu(t).
\]

This definition uses relative-entropy densities with respect to \(d\nu\) and counting measure; no absolute differential entropy of the continuous shift is needed. For fixed \(t\), let

\[
S_t=H(p(t))+\sum_jp_j(t)S(\sigma_j(t))
\]

be the entropy of its discrete flagged state. Since its system marginal is \(\Phi_t(\rho)\), the nonnegativity of classical conditional entropy gives \(S_t\ge S(\Phi_t(\rho))\ge S(\rho)\). Expanding the local Gibbs logarithms proves the exact identity

\[
\boxed{
\mathscr D
=\beta\Delta+\log\frac{\overline Z}{Z}
-\int\bigl[S_t-S(\rho)\bigr]d\nu(t).
}
\tag{12}
\]

Therefore

\[
\boxed{
0\le\mathscr D\le\log(1+2\varepsilon)+\beta\Delta,
\qquad
e^{-\beta\Delta}Z\le\overline Z\le(1+2\varepsilon)Z.
}
\tag{13}
\]

All terms are finite in the countable construction. In particular, the interval index has a finite second moment because \(\langle y^2\rangle<\infty\), so its Shannon entropy is finite by comparison with a discrete Gaussian. Each localized state has finite Dirichlet energy by (6). Local Gibbs variational inequalities bound its entropy, and \(-\beta\operatorname{Tr}(H_j\sigma_j)\le\log Z_j\le\log Z\) ensures integrability of the weighted local partition logarithms. Finite sums and finite-energy approximants therefore justify the expansion in (12), after which the limits follow by the displayed energy and entropy bounds.

Pinsker's inequality and the relative-entropy decomposition give both

\[
\boxed{
\int\sum_j|p_j(t)-\pi_j(t)|\,d\nu(t)\le\sqrt{2\mathscr D},
\qquad
\int\sum_jp_j(t)\|\sigma_j(t)-\gamma_j(t)\|_1\,d\nu(t)
\le\sqrt{2\mathscr D}.
}
\tag{14}
\]

The second assertion is an average over the actual conditional weights. It does not claim uniform trace distance for every interval, including intervals of negligible probability.

Finally define the normalized mixture of exact interval Gibbs states,

\[
\overline\gamma
=\frac1{\overline Z}\int\sum_j e^{-\beta H_j(t)}\,d\nu(t)
=\int\sum_j\pi_j(t)\gamma_j(t)\,d\nu(t),
\tag{15}
\]

with all interval operators extended by zero. Discarding the classical flag is a channel, so \(D(\overline\rho\|\overline\gamma)\le\mathscr D\). Combining this with (9) and (13) proves (1).

## Rank limit and remaining angular dependence

For \(\beta\) in a fixed compact positive interval, choose \(\delta_N=N^{-\alpha}\), \(\varepsilon_N=N^{\alpha-1}\), \(0<\alpha<1\). Then

\[
\mathscr D=O_I(N^{\alpha-1}),
\qquad
\left|\log\frac{\overline Z}{Z}\right|=O_I(N^{\alpha-1}),
\qquad
\|\rho-\overline\gamma\|_1=O_I(N^{(\alpha-1)/2}).
\tag{16}
\]

The constants in these errors do not depend on \(s>0\). The supports shrink in normalized radius, while their transition width \(\varepsilon_N\delta_N=N^{-1}\) matches the small radial kinetic scale. The construction and interval Hamiltonians are independent of temperature, so the same partition may be used simultaneously at two inverse temperatures.

This identifies the actual coarse radial Gibbs weights with the exact interval partition weights \(Z_j(t)/\overline Z\), and identifies the localized conditional states with their physical interval Gibbs states, in the averaged senses (14). For every bounded radial observable, the approximation to its actual expectation follows immediately from (1). The same is true of any bounded observable on the full physical space.

Trace-norm approximation alone does not control an unbounded radius moment or its signed temperature response. The exact channel \(\rho\mapsto\overline\rho\) preserves that moment, but replacing \(\overline\rho\) by \(\overline\gamma\) still requires a tail estimate for the observable in question. More fundamentally, the functions \(Z_j(t;\beta,s)\) retain the entire interacting angular spectrum inside each interval. Small radial transport and a small supercharge commutator do not determine their dependence on \(\beta\), radius, or mass. Controlling this interval angular free energy, and any needed radius-weighted temperature difference, remains the substantive open step toward the signed mass-current cancellation.
