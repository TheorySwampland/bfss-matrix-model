# Survivor section linearization

Date: 2026-10-20. Batch: 069. The unit [ENTRY](../ENTRY.md) was reread in full.

This note takes the actual infinite survivor and the complete cone estimate from [batch 068](anisotropic-critical-return-assembly.md) as established inputs. It derives growth and contraction scales for its section linearization, widths of selected finite itineraries, and the relation to physical time. The strip construction is not repeated. The previously established section-volume bound is also retained without reproof.

The main distinction is between expansion per resonance crossing and expansion per unit physical time. The largest section singular value grows like \(\exp(\pi m^2+O(m))\), while the \(m\)-th hitting time is comparable to \(\exp(2\pi m)\). This gives zero exponential rate in physical time for the section cocycle sampled at its hitting times. A statement about the entire continuous-time variational flow requires an additional within-flight estimate, specified below.

## Accepted input and coordinate

Fix one sufficiently large starting index \(N\) and one accepted survivor. Let \(x_n\) be its state on the \(n\)-th intrinsic critical section, and let

$$
F_n:x_n\longmapsto x_{n+1}
$$

be the actual return map, with its original child angle and both gain-root centers included. Use the centered strip coordinates

$$
x=(b,\beta,z),\qquad
z=\psi-\psi_{0,n}(b).
\tag{1}
$$

Here \(b\) consists of the two normalized physical scalar coordinates. The source center in \(F_n\) is \(\psi_{0,n}\), and its output center is \(\psi_{0,n+1}\). All angular derivatives use a continuous local lift along the chosen itinerary. No child phase is frozen or removed.

Write

$$
S_n=\mathcal S_n
=C_H\rho^n[1+O(n^{-1})],\qquad
\rho=e^{-2\pi}.
\tag{2}
$$

For fixed cone constants \(\eta,K_0\), the accepted cone is

$$
\mathcal C_n=
\left\{
(h_b,h_\beta,h_z):
\|h_b\|\le\eta |h_z|,\quad
|h_\beta|\le K_0|h_z|
\right\}.
\tag{3}
$$

There are constants \(a,C>0\), independent of all sufficiently large \(n\), such that

$$
DF_n\mathcal C_n\subseteq\mathcal C_{n+1},
\qquad
|dZ_n(h)|\ge\frac a{S_n}|h_z|
\quad(h\in\mathcal C_n),
\tag{4}
$$

with the sign of the phase component preserved, and

$$
\|DF_n\|\le \frac C{S_n}.
\tag{5}
$$

One may take \(a=d_0/2\) from the accepted cone estimate. Formula (5) follows from its component bounds: multiplying each derivative row by \(S_n\) gives a uniformly bounded row. The norm here is an ordinary norm of the four normalized strip coordinates. It is not a norm in which physical actions have already been restored.

All constants can depend on the chosen fixed \(M\), strip, and energy. That dependence contributes only a linear error in the number of iterates.

## Product growth on a fixed survivor

For \(m>N\), put

$$
J_{m,N}
=DF_{m-1}(x_{m-1})\cdots DF_N(x_N),
\qquad
A_{m,N}=-\sum_{n=N}^{m-1}\log S_n,
\qquad
k=m-N.
\tag{6}
$$

The cone norm and its phase component are uniformly comparable:

$$
|h_z|\le\|h\|\le C_{\mathcal C}|h_z|
\quad(h\in\mathcal C_n).
\tag{7}
$$

Iterating (4), then using (5), gives for every nonzero \(h\in\mathcal C_N\),

$$
\boxed{
C_{\mathcal C}^{-1}a^k e^{A_{m,N}}\|h\|
\le \|J_{m,N}h\|
\le C^k e^{A_{m,N}}\|h\|.
}
\tag{8}
$$

In particular,

$$
\boxed{\log\|J_{m,N}\|=A_{m,N}+O(k).}
\tag{9}
$$

The lower bound is a cone-vector bound, so it is stronger than merely finding a different maximizing singular vector at each \(m\).

From (2),

$$
\begin{aligned}
A_{m,N}
={}&\pi[m(m-1)-N(N-1)]\\
&-(m-N)\log C_H+O\!\left(\sum_{n=N}^{m-1}n^{-1}\right).
\end{aligned}
\tag{10}
$$

Thus, with \(N\) fixed,

$$
\boxed{
\log\|J_{m,N}\|=\pi m^2+O(m),\qquad
\log\frac{\|J_{m,N}h\|}{\|h\|}
=\pi m^2+O(m)\quad(h\in\mathcal C_N\setminus\{0\}).
}
\tag{11}
$$

These are two-sided estimates. If the one-step upper constant in (5) were instead only polynomial in \(n\), the direct product upper error would be \(O(m\log m)\). The \(O(m)\) conclusion here uses the uniform accepted strip derivative bound.

## Exact symplectic scale

Use the exact canonical section chart from [the canonical-section note](anisotropic-critical-canonical-section.md). At index \(n\), write its normalized coordinates as

$$
y_n=(p_n,q_n),\qquad
p_n=\left(\frac{I_{{\rm f},n}}{S_n^2},
\frac{K_{{\rm f},n}-K_H}{S_n^2}\right),\qquad
q_n=(\theta_n,B_n).
\tag{12}
$$

The exact section form is

$$
\omega_n=S_n^2\,\omega_0,\qquad
\omega_0=\sum_{i=1}^2dp_i\wedge dq_i.
\tag{13}
$$

The chart retains metric action. Its small canonical correction and short actual section transport are included, rather than replacing metric action by physical action inside a symplectic formula.

Let \(M_{m,N}\) be the derivative of the actual composite in these normalized canonical coordinates. Then

$$
\boxed{
M_{m,N}^{T}\mathsf J_4M_{m,N}
=q_{m,N}\mathsf J_4,\qquad
q_{m,N}=\left(\frac{S_N}{S_m}\right)^2.
}
\tag{14}
$$

Here \(\mathsf J_4\) is the standard orthogonal symplectic matrix in the order \((p,q)\). In particular,

$$
\boxed{
\det M_{m,N}=\left(\frac{S_N}{S_m}\right)^4.
}
\tag{15}
$$

Thus the normalized derivative is conformally symplectic, not symplectic with factor one. Its logarithmic determinant is only \(8\pi(m-N)+O(1)\), despite the quadratic logarithmic growth of its largest singular value.

The coordinate changes between (1) and (12) preserve the exact centers and original-child conventions. Their derivatives and inverses have at most a fixed polynomial in \(n,S_n^{-1}\) on the fixed-\(M\) critical tube, by the endpoint and canonical-section estimates. Hence the logarithms of their condition numbers are \(O(n)\). More precise uniform bounds in some of these charts are unnecessary.

These are endpoint changes. In the product they telescope:

$$
M_{m,N}=D\chi_m(x_m)\,J_{m,N}\,D\chi_N(x_N)^{-1}.
\tag{16}
$$

They therefore alter the logarithmic growth by \(O(m)\), rather than accumulating an additional quadratic error. Consequently

$$
\log\sigma_1(M_{m,N})=\pi m^2+O(m).
\tag{17}
$$

Let the singular values be ordered \(\sigma_1\ge\sigma_2\ge\sigma_3\ge\sigma_4>0\). Since \(q_{m,N}^{-1/2}M_{m,N}\) is symplectic, (14) implies the exact pairing

$$
\boxed{
\sigma_1\sigma_4=\sigma_2\sigma_3=q_{m,N}.
}
\tag{18}
$$

Therefore

$$
\boxed{
\log\sigma_4(M_{m,N})=-\pi m^2+O(m).
}
\tag{19}
$$

The middle pair is not determined by the single cone estimate. Its available restrictions include

$$
q_{m,N}^{1/2}\le\sigma_2\le\sigma_1,\qquad
\sigma_3=q_{m,N}/\sigma_2.
\tag{20}
$$

No second expanding direction or invariant hyperbolic splitting is inferred.

### Unscaled physical form

Restore unscaled Darboux actions by

$$
D_n=\operatorname{diag}(S_n^2I_2,I_2).
$$

The derivative in these unscaled canonical coordinates is

$$
\mathcal A_{m,N}=D_mM_{m,N}D_N^{-1}.
\tag{21}
$$

It satisfies

$$
\mathcal A_{m,N}^{T}\mathsf J_4\mathcal A_{m,N}
=\mathsf J_4,\qquad
\det\mathcal A_{m,N}=1.
\tag{22}
$$

For fixed \(N\), restoring the factors \(S_m^2\) changes logarithmic norms by at most \(2|\log S_m|+O(1)=O(m)\). Thus

$$
\boxed{
\log\sigma_1(\mathcal A_{m,N})=\pi m^2+O(m),\qquad
\log\sigma_4(\mathcal A_{m,N})=-\pi m^2+O(m).
}
\tag{23}
$$

The singular pairs in this chart multiply to one.

The same leading logarithmic estimates hold in the fixed physical section coordinates \((u,p_u,w,p_w)\), after the exact short transport from an intrinsic section to a fixed-\(e\) section. The endpoint action-angle chart degenerates as \(I_{\rm f}\to0\), but only by fixed powers of \(S_n^{-1}\) and polynomials in \(n\): the transverse polar radius is comparable to \(S_n\), the frame coefficients have the finite algebraic bounds displayed in the canonical-section note, and \(d=M\kappa_n\asymp S_n^{1/2}\). The resulting endpoint logarithmic condition cost is again \(O(m)\).

This comparison preserves the fixed physical symplectic form. The normalized determinant in (15) must not be interpreted as a change in physical section volume.

## Inverse contraction and its limitation

The inverse contracts vectors in the image of the forward cone. If \(v_m=J_{m,N}h\) with \(h\in\mathcal C_N\), (8) gives

$$
\boxed{
\|J_{m,N}^{-1}v_m\|
\le C_{\mathcal C}a^{-k}e^{-A_{m,N}}\|v_m\|
=\exp[-\pi m^2+O(m)]\|v_m\|.
}
\tag{24}
$$

This is contraction on the transported expanding cone. It is not contraction of the full inverse operator. Equations (17)–(19) instead give

$$
\log\|M_{m,N}^{-1}\|=\pi m^2+O(m),
\tag{25}
$$

and the same conclusion holds in the physical Darboux chart. The inverse expands directions associated with the small forward singular value.

The cone estimate does not by itself supply a uniquely defined unstable line, a stable manifold, or contraction of every allowed terminal perturbation. Those statements would require a further domination or projective-contraction argument.

## Width of a selected finite itinerary

Use the accepted initial phase curve

$$
\gamma_N(z)=(b_0,\beta_0,z),\qquad
z\in[-\delta,\delta],
\tag{26}
$$

with the original child angle \(\beta_0\) fixed. Choose one admissible branch at each return, using the exact lifted target centered phase and its integer translate. Let \(I_{m,N}\) be the resulting source interval whose \(m\)-th centered phase maps exactly across \([-\delta,\delta]\).

Its derivative is positive. Uniformly on that interval, (4)–(5) give

$$
a^k e^{A_{m,N}}
\le\frac{dz_m}{dz_N}
\le C_1^k e^{A_{m,N}}
\tag{27}
$$

for a fixed \(C_1\). Integrating the inverse derivative over the target interval yields

$$
2\delta\,C_1^{-k}e^{-A_{m,N}}
\le |I_{m,N}|
\le2\delta\,a^{-k}e^{-A_{m,N}}.
\tag{28}
$$

Hence

$$
\boxed{\log |I_{m,N}|=-\pi m^2+O(m).}
\tag{29}
$$

This controls each selected finite itinerary. It does not identify the total length of the union of all surviving branches, which can have a growing number of components.

For each specified admissible infinite itinerary, the nested intervals have diameter tending to zero, so they select exactly one point of this initial phase curve. This is uniqueness for the specified itinerary, not uniqueness of the escaping trajectory among all initial states or all itineraries.

No new four-dimensional volume bound is claimed. The accepted \(S_m^4\) survival-volume estimate concerns all initial states reaching the distant critical box; (29) is the additional one-dimensional width scale along a cone curve.

## Physical hitting time

Let \(t_n\) be the actual hitting time of the survivor at section \(n\), and \(e_n=e(t_n)\). The accepted gap-center asymptotic and energy estimate imply uniform positive bounds

$$
0<L_-\le e_{n+1}-e_n\le L_+<\infty
\tag{30}
$$

for sufficiently large \(n\). The intrinsic endpoint displacement is exponentially smaller than the separation of adjacent resonance centers.

The exact radial equation supplies a useful monotonicity:

$$
e''=-6eu^2\le0
\tag{31}
$$

on this positive-\(e\), positive-speed survivor. Therefore

$$
s_{n+1}\le s(t)\le s_n
\quad(t_n\le t\le t_{n+1}).
\tag{32}
$$

The critical box gives \(s_n\asymp S_n\), and adjacent \(S_n\)'s have a fixed positive limiting ratio. Combining (30)–(32) yields

$$
\frac{L_-}{s_n}
\le t_{n+1}-t_n
\le\frac{L_+}{s_{n+1}},
\qquad
t_{n+1}-t_n\asymp S_n^{-1}.
\tag{33}
$$

Summing this geometric scale gives the rigorous conclusion

$$
\boxed{
t_m-t_N\asymp S_m^{-1},\qquad
\log(t_m-t_N)=2\pi m+O(1)
}
\tag{34}
$$

for fixed \(N\). A limiting constant in \((t_m-t_N)S_m\) is not proved: the normalized speeds can vary within their compact strip. Thus (34) is a two-sided comparability statement, not a stronger asymptotic-equivalence assertion.

There is nevertheless a definite leading coefficient for the escape radius at every physical time. The accepted center asymptotic is

$$
r_n=\frac{2\alpha}{\sqrt3}n+O(n^{-1}),
\qquad
e_n=L_*n+O(1),
\qquad
L_*=\frac{2a_H\alpha}{\sqrt3}.
$$

If \(t_m\le t\le t_{m+1}\), monotonicity places \(e(t)\) between \(e_m\) and \(e_{m+1}\), while (34) gives \(\log(2+t)=2\pi m+O(1)\) uniformly on this whole flight. Therefore

$$
\boxed{
e(t)=\frac{L_*}{2\pi}\log(2+t)+O(1)
=\frac{a_H\alpha}{\pi\sqrt3}\log(2+t)+O(1).
}
\tag{34a}
$$

The fixed starting time changes the bounded remainder only. A limit of the normalized speed is not needed for (34a).

Equations (11), (23), (29), and (34) now give

$$
\boxed{
\log\sigma_1(\mathcal A_{m,N})
=\frac{[\log(t_m-t_N)]^2}{4\pi}
+O(\log(t_m-t_N)),
}
\tag{35}
$$

and

$$
\log|I_{m,N}|
=-\frac{[\log(t_m-t_N)]^2}{4\pi}
+O(\log(t_m-t_N)).
\tag{36}
$$

The expansion is faster than every fixed power of physical time but slower than every positive exponential in physical time.

## Physical-time exponent that follows

For the four-dimensional physical section cocycle, all singular values satisfy

$$
\boxed{
\lim_{m\to\infty}
\frac{\log\sigma_j(\mathcal A_{m,N})}{t_m-t_N}
=0,\qquad j=1,2,3,4.
}
\tag{37}
$$

Indeed the largest and smallest logarithms are bounded in absolute value by \(C m^2\), whereas the denominator grows like \(e^{2\pi m}\). Symplectic reciprocal pairing controls both signs. Thus (37) is a two-sided zero-rate statement, not merely an upper bound on the largest section exponent.

It is a statement sampled at actual hitting times and restricted to the fixed-energy transverse section dynamics inside the symmetric three-degree-of-freedom subsystem. It does not, by itself, prove zero Lyapunov exponents for that subsystem's entire continuous-time flow. Endpoint products allow large intermediate variation that subsequently cancels. Moreover, the derivative of a first-hitting map is the flow derivative followed by projection along the flow direction; controlling that projected derivative does not automatically control the hitting-time derivative.

A sufficient additional input would be a uniform finite-power estimate on each flight:

$$
\sup_{t_n\le t\le t_{n+1}}
\left(
\|\mathcal P_n(t)\|+\|\mathcal P_n(t)^{-1}\|
+\|D\tau_n(t)\|
\right)
\le P(n)S_n^{-K}
\tag{38}
$$

for one fixed \(K\), in physical fixed-energy coordinates. Here \(\mathcal P_n(t)\) denotes the transverse prefix map with its section conversion, and \(D\tau_n(t)\) the corresponding time-of-flight derivative; the section projection and flow-direction bases must have the same finite-power control.

Under (38), composing a prefix with (23), and retaining its time derivative, adds only \(O(n+\log n)\) to logarithmic growth on flight \(n\). Since \(t\ge t_n\asymp S_n^{-1}\), all resulting fixed-energy continuous-time rates are zero. This identifies an explicit sufficient next estimate. The present note does not establish (38), nor estimates for a variation normal to the fixed energy surface.

Normal variations outside the invariant symmetric subsystem are also excluded from \(J_{m,N}\). Zero rates for the section cocycle do not rule out nonzero normal exponents in a larger phase space.

## Result

Along a fixed accepted survivor, the largest section singular scale is \(\exp(\pi m^2+O(m))\), the smallest is \(\exp(-\pi m^2+O(m))\), and the inverse contracts the transported expanding cone at the reciprocal scale. A selected finite itinerary has initial phase width \(\exp(-\pi m^2+O(m))\).

The exact normalized symplectic factor and its determinant are retained in (14)–(15). Physical hitting times satisfy \(t_m-t_N\asymp S_m^{-1}\), and the actual radius obeys \(e(t)=L_*\log(2+t)/(2\pi)+O(1)\). Consequently every section singular-value exponent per unit physical time is zero along the hitting sequence. A continuous-time Lyapunov conclusion inside the symmetric subsystem remains conditional on the prefix and timing control in (38).

The same-batch companion [symmetric tangent block](anisotropic-survivor-normal-hyperbolicity.md#symmetric-tangent-block) independently proves that all six Lyapunov exponents of the actual continuous symmetric flow are zero, using a balanced generator and the child parabolic Floquet form. That proof does not depend on (38). Thus the condition above records the limit of this note's endpoint argument; it is not an outstanding condition for the companion's continuous-flow conclusion.
