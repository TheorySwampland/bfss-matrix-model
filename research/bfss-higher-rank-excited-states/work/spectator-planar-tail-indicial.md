# Spectator planar tail indicial asymptotic

Date: 2026-10-22. Batch: 073. Status: a full ninety-dimensional variational asymptotic statement along the actual coupled planar tail constructed in batch 069. The unit [ENTRY](../ENTRY.md) was reread fully. The accepted inputs are the [full mass matrix and planar Hessian spectrum](spectator-planar-c-escape.md#exact-ray-and-complete-hessian), the [actual finite-flight attachment](spectator-planar-finite-flight.md), and the [quantified tail graph](spectator-planar-tail-graph-bound.md#quantified-graph). No CAPD computation, Hessian calculation, spectrum script, or earlier certificate is rerun. The conclusions below follow analytically from those inputs.

The principal indicial spectrum transfers to the actual coupled tail. It supplies a complete asymptotic basis in the full ninety-dimensional phase space, including repeated eigenvalues and oscillatory clusters. It does not supply a complete subleading Frobenius series. In particular, the physical momentum of the constant-position indicial mode requires a separate qualification.

## Actual coefficient limit

Fix the actual physical coefficients and one of the batch 069 attached trajectories. Use all forty-five canonical coordinates and momenta,

$$
H(q,p)=\frac12p^{\mathsf T}Gp+V_4(q),\qquad
G=\operatorname{diag}\left(I_5,-\mu I_7,-\frac{3\mu}{2}I_3,\frac12I_{30}\right).
\tag{1}
$$

The base trajectory belongs to the twelve-dimensional invariant fixed space, but its variations in this note range over all ninety phase directions. Neither energy nor angular-momentum variations are removed.

Let its actual endpoint be \(T\), and put

$$
u=T-t,\qquad \tau=-\log u,\qquad
Q=uq,\quad P=u^2Gp,\quad
r_*=\sqrt{\frac2{3\mu}}.
\tag{2}
$$

The time \(T\) in this coordinate change is held fixed at the base trajectory's value when taking variations. Variations that change the neighboring trajectory's blowup time remain in the variational system.

The actual negative planar tail satisfies

$$
(Q,P)=(-r_*e_c,-r_*e_c)+O(u^{1/2}).
\tag{3}
$$

Here the constant follows from the quantified graph after a fixed linear embedding of its adapted coordinates into the full phase space. Because \(D^2V_4\) is a quadratic polynomial,

$$
\mathcal H(u):=D^2V_4(Q(u))
=\mathcal H_*+O(u^{1/2}),\qquad
\mathcal H_*=D^2V_4(-r_*e_c)=D^2V_4(r_*e_c).
\tag{4}
$$

The last equality follows from quartic homogeneity. Every mixed Hessian entry along the actual coupled orbit is retained in the error in (4); no decoupling away from the limiting profile is assumed. Since \(V_4\) is a fixed finite polynomial and \(Q\) stays in a compact tail chart, the bound in (4) has a finite constant. Its exponential version is integrable in \(\tau\).

## Regular-singular system

At fixed model parameters, the exact full variation satisfies

$$
\delta\dot q=G\delta p,\qquad
\delta\dot p=-u^{-2}\mathcal H(u)\delta q.
\tag{5}
$$

For the physical weighted vector \(w=(\delta q,u\delta p)\), this becomes

$$
u\frac{dw}{du}=\mathcal B(u)w,\qquad
\mathcal B(u)=
\begin{pmatrix}
0&-G\\
\mathcal H(u)&I
\end{pmatrix}
=\mathcal B_*+O(u^{1/2}).
\tag{6}
$$

This is a regular-singular system with a continuous limiting coefficient and a specified decaying error. Analyticity of its coefficient at \(u=0\) is not asserted.

The projective variation

$$
X=(\delta Q,\delta P)=(u\delta q,u^2G\delta p)
\tag{7}
$$

instead obeys

$$
X'=\bigl(\mathcal A_*+E(\tau)\bigr)X,\qquad
\mathcal A_*=
\begin{pmatrix}
-I&I\\
-G\mathcal H_*&-2I
\end{pmatrix},\qquad
E(\tau)=O(e^{-\tau/2}).
\tag{8}
$$

Write \(K_*=-G\mathcal H_*\) and \(L_*=K_*-2I\). If \(L_*v=\ell v\), then

$$
\lambda^2+3\lambda=\ell,\qquad
v_\lambda=\binom{v}{(\lambda+1)v},\qquad
\mathcal A_*v_\lambda=\lambda v_\lambda.
\tag{9}
$$

The corresponding physical indicial exponent is

$$
\boxed{\beta=-\lambda-1},\qquad
\beta(\beta-1)v=K_*v,\qquad
\mathcal B_*\binom{v}{-\beta G^{-1}v}
=\beta\binom{v}{-\beta G^{-1}v}.
\tag{10}
$$

The accepted Hessian has no mixed block at the limiting profile, and \(G\) is scalar on each of its four coordinate blocks. Thus \(L_*\) is diagonalizable over the reals. None of its eigenvalues equals \(-9/4\), so both roots in (9) are distinct for each configuration eigenvector. The full \(\mathcal A_*\) and \(\mathcal B_*\) are therefore semisimple over the complex numbers, including repeated roots shared by different blocks.

## Complete physical exponent table

The table lists the accepted configuration spectrum and its new physical coordinate and momentum translation. A multiplicity \(m\) means \(m\) copies of each displayed root, hence \(2m\) phase dimensions. The upper and lower signs in every row are correlated. Define

$$
d_a=\sqrt{19/35},\qquad d_{b,1}=\sqrt{21/5},\qquad
d_{b,2}=\sqrt{13/5},
$$

$$
\nu_{c,1}=\sqrt{3/20},\quad
\nu_{c,2}=\sqrt{27/20},\quad
\nu_a=\sqrt{29/140},\quad
\nu_b=\sqrt{11/20}.
$$

| Configuration block | \(m\) | \(\ell\) | Projective \(\lambda\) | Physical coordinate exponent \(\beta\) | Momentum exponent \(\beta-1\) |
| --- | ---: | --- | --- | --- | --- |
| \(c\), radial | 1 | \(4\) | \(1,-4\) | \(-2,3\) | \(-3,2\) |
| \(c\), rotation | 3 | \(0\) | \(0,-3\) | \(-1,2\) | \(-2,1\) |
| \(c\), first shape | 2 | \(-12/5\) | \(-3/2\pm i\nu_{c,1}\) | \(1/2\mp i\nu_{c,1}\) | \(-1/2\mp i\nu_{c,1}\) |
| \(c\), second shape | 1 | \(-18/5\) | \(-3/2\pm i\nu_{c,2}\) | \(1/2\mp i\nu_{c,2}\) | \(-1/2\mp i\nu_{c,2}\) |
| \(s\), axial | 1 | \(10\) | \(2,-5\) | \(-3,4\) | \(-4,3\) |
| \(s\), off-axis | 2 | \(4\) | \(1,-4\) | \(-2,3\) | \(-3,2\) |
| \(s\), planar trace-free | 2 | \(-2\) | \(-1,-2\) | \(0,1\) | first leading coefficient vanishes; \(0\) for the second root |
| \(a\), planar | 2 | \(-74/35\) | \((-3\pm d_a)/2\) | \((1\mp d_a)/2\) | \((-1\mp d_a)/2\) |
| \(a\), axial | 1 | \(-86/35\) | \(-3/2\pm i\nu_a\) | \(1/2\mp i\nu_a\) | \(-1/2\mp i\nu_a\) |
| all \(b\), first profile | 6 | \(-6/5\) | \((-3\pm d_{b,1})/2\) | \((1\mp d_{b,1})/2\) | \((-1\mp d_{b,1})/2\) |
| all \(b\), second profile | 12 | \(-8/5\) | \((-3\pm d_{b,2})/2\) | \((1\mp d_{b,2})/2\) | \((-1\mp d_{b,2})/2\) |
| all \(b\), third profile | 12 | \(-14/5\) | \(-3/2\pm i\nu_b\) | \(1/2\mp i\nu_b\) | \(-1/2\mp i\nu_b\) |

The configuration multiplicities sum to \(45\), and the phase multiplicities to \(90\). The projective real-part counts remain \(83\) negative, \(3\) zero, and \(4\) positive. These counts describe the variational equation along the actual tail; they do not assert that arbitrary nonlinear perturbations stay on that tail.

## Asymptotic transfer theorem

For every \(0<\gamma<1/2\), on a sufficiently late tail interval there exists a real invertible matrix \(\mathcal P(\tau)\) such that

$$
\mathcal P(\tau)=I+O(e^{-\gamma\tau}),\qquad
\mathcal P'=(\mathcal A_*+E)\mathcal P-\mathcal P\mathcal A_*.
\tag{11}
$$

Consequently the exact variational transfer is

$$
\Phi(\tau_2,\tau_1)
=\mathcal P(\tau_2)e^{\mathcal A_*(\tau_2-\tau_1)}
\mathcal P(\tau_1)^{-1}.
\tag{12}
$$

In particular, every chosen principal eigenbasis has a corresponding complete complex solution basis satisfying

$$
\boxed{
X_\lambda(\tau)
=e^{\lambda\tau}
\left[\binom{v}{(\lambda+1)v}+O(e^{-\gamma\tau})\right].
}
\tag{13}
$$

Taking real and imaginary parts gives a complete real basis. Normalizations associated with translating \(\tau\) are absorbed into the constant eigenvectors.

Here is a direct proof that also covers the repeated roots. On the space of matrices define
\(\mathcal C H=\mathcal A_*H-H\mathcal A_*\). It is semisimple, with eigenvalues \(\lambda_i-\lambda_j\). Choose
\(\gamma<\eta<1/2\) such that \(\mathcal C+\eta I\) has no eigenvalue with zero real part; only finitely many \(\eta\) are excluded. On a translated interval \(s=\tau-\tau_0\ge0\), the stable-forward and unstable-backward Green operator for \(H'-\mathcal C H=f\) is bounded in

$$
\|H\|_\eta=\sup_{s\ge0}e^{\eta s}|H(s)|.
\tag{14}
$$

More explicitly, its stable projector is that of \(\mathcal C+\eta I\), and it integrates the stable part from \(0\) to \(s\) and the unstable part from \(s\) to infinity, with a minus sign on the latter. This weighted splitting includes all equal-real-part pairs in its backward-integrated part, so repeated real roots and oscillatory clusters cause no missing direction.

Putting \(\mathcal P=I+H\) reduces (11) to

$$
H=\mathcal G\bigl(E+EH\bigr).
\tag{15}
$$

The operator norm of \(\mathcal G\) is finite. The bound \(E(\tau_0+s)=O(e^{-\tau_0/2}e^{-s/2})\) makes (15) a contraction after increasing \(\tau_0\). Its solution has arbitrarily small \(\|H\|_\eta\), so \(I+H\) is invertible and \(H=O(e^{-\eta\tau})=O(e^{-\gamma\tau})\). Real coefficients and conjugation-invariant spectral projections give a real solution. Differentiating the Green formula proves the conjugacy equation. Equation (12) then follows by uniqueness of the linear initial-value problem. This proof uses only the decay in (4) and the accepted semisimple principal matrix.

The balanced shift is an immediate corollary: \(u^{-3/2}X\) satisfies the same system with principal matrix \(\mathcal A_*+3I/2\), and the same \(\mathcal P\) conjugates it. Thus its exponents are \(\lambda+3/2\). The canonical quadratic form and the resulting pair classification belong to the companion analysis.

## Physical interpretation and limitation

Combining (7), (10), and (13) gives the precise physical statement

$$
\boxed{
\begin{aligned}
\delta q_\lambda(u)&=u^\beta\bigl(v+O(u^\gamma)\bigr),\\
\delta p_\lambda(u)&=u^{\beta-1}
\bigl(-\beta G^{-1}v+O(u^\gamma)\bigr),
\qquad \beta=-\lambda-1.
\end{aligned}}
\tag{16}
$$

This formula applies to the selected asymptotic complex basis. For a pure block, \(G^{-1}\) is multiplication by \(1,-1/\mu,-2/(3\mu),2\) in the \(s,c,a,b\) blocks respectively. In real oscillatory pairs, the powers in the table describe an envelope and a logarithmic oscillation; the individual real coordinate or momentum may have infinitely many zeros. They are not pointwise lower bounds on each real component.

For the planar-shear root \(\lambda=-1\), one has \(\beta=0\) and the leading momentum coefficient vanishes. The valid conclusion is

$$
\delta q=v+O(u^\gamma),\qquad
u\delta p=O(u^\gamma),\qquad t\uparrow T,
\tag{17}
$$

or, without a selected quantitative exponent, \(u\delta p=o(1)\). Bounded momentum does not follow. This is a real limitation of the coefficient hypothesis: the scalar solution \(y(u)=1+u\log u\) obeys
\(u^2y''=[u/(1+u\log u)]y\), whose indicial roots are \(0,1\) and whose coefficient error is \(O(u)\), while \(y'=1+\log u\) is unbounded. This example illustrates the inference that is unavailable; it is not an assertion that the actual BFSS coefficient produces that logarithm.

Repeated eigenvalues cause a freedom of basis within their eigenspaces. In particular, \(\lambda=1\) and \(-4\) each have multiplicity three, and the rotation and planar-shear roots retain their displayed multiplicities. Equation (13) permits a prescribed basis in each principal eigenspace. An arbitrary finite-time initial basis generally acquires a constant mixing matrix before it reaches this asymptotic basis.

All complex rates have real part \(-3/2\); their distinct frequencies and multiplicities are retained, rather than replaced by one scalar decay estimate. The corresponding real cluster has dimension \(32\). On any fixed real-part cluster, principal evolution after removing its common exponential factor is uniformly bounded with uniformly bounded inverse. Equation (13) therefore gives the full asymptotic growth filtration, with the multiplicities in the table. Semisimplicity and the decaying conjugacy exclude a compulsory polynomial factor at leading order.

Subleading powers and logarithms require more coefficient information. For example, if a coefficient contains \(e^{-a\tau}E_{ij}\) and \(\lambda_i=\lambda_j-a\), the induced term may be
\(\tau e^{(\lambda_j-a)\tau}\), or \(u^{a-\lambda_j}\log u\) in projective variables. An oscillatory coefficient has the corresponding complex resonance condition. Such a term is smaller than the leading mode and is compatible with (13), but prevents a general claim of an error \(O(u^{1/2})\) with no loss, or a pure power expansion to all orders. The available tail bound does not determine which possible subleading resonances actually occur.

The side of the near-identity factor also matters. Equations (11)–(13) give a left factor \(\mathcal P\). They do not assert convergence of the global interaction-picture matrix \(e^{-\mathcal A_*\tau}\Phi(\tau,\tau_0)\). Different real parts can magnify its off-diagonal entries. For example, with \(\mathcal A_*=\operatorname{diag}(1,-1)\) and \(E_{21}=e^{-a\tau}\), \(0<a<2\), a solution is
\(e^\tau(e_1+e^{-a\tau}e_2/(2-a))\), while its interaction-picture second component grows as \(e^{(2-a)\tau}\). Thus global unweighted scattering convergence would be an additional and generally false conclusion.

## Nonzero actual perpendicular amplitude

One particular two-dimensional transfer has a stronger elementary conclusion needed for the geometry of the actual coupled tail. In the accepted fixed system, write its active scalar perpendicular coordinate as \(b(t)\). Its exact equation is

$$
\ddot b=g(t)b,
$$

$$
g=-\frac{\kappa-4/7}{2}b^2-\frac23A^2-\frac\kappa2P^2
+\frac{8\mu}{25}z^2-\frac{6\mu}{5}r^2+\frac{18\mu}{25}h^2.
\tag{18}
$$

Here \(A,P,z,r,h\) are the physical fixed-space coordinates, not projective variables. From (3),

$$
u^2g=-\frac45+O(u^{1/2}).
\tag{19}
$$

Set \(\nu_b=\sqrt{11/20}\) and

$$
x=u^{-1/2}b,\qquad
y=\frac{u^{1/2}\dot b+\tfrac12u^{-1/2}b}{\nu_b},\qquad
z_b=\binom{x}{y}.
\tag{20}
$$

Then

$$
z_b'=\left[
\begin{pmatrix}0&\nu_b\\-\nu_b&0\end{pmatrix}
+\begin{pmatrix}0&0\\\varepsilon(\tau)/\nu_b&0\end{pmatrix}
\right]z_b,
\qquad
\varepsilon=u^2g+\frac45=O(e^{-\tau/2}).
\tag{21}
$$

The principal flow \(R_b(\tau)\) is an orthogonal rotation. In its rotating frame, \(a=R_b^{-1}z_b\) satisfies \(a'=F(\tau)a\) with \(F\in L^1\), \(F=O(e^{-\tau/2})\), and \(\operatorname{tr}F=0\). Its transfer matrix has a finite limit with error \(O(e^{-\tau/2})\). Liouville's determinant identity gives determinant one at every time and at the limit, so this limit is invertible.

The launch has nonzero perpendicular data. Uniqueness for the scalar equation along the actual trajectory prevents \((b,\dot b)\) from vanishing simultaneously. It follows that the limiting rotating amplitude is nonzero. There exist real \(a_1,a_2\), with \(a_1^2+a_2^2>0\), such that, writing \(f(\tau)=a_1\cos(\nu_b\tau)+a_2\sin(\nu_b\tau)\),

$$
\boxed{
\begin{aligned}
b(u)&=u^{1/2}\bigl(f(\tau)+O(u^{1/2})\bigr),\\
p_b(u)=2\dot b(u)
&=2u^{-1/2}\bigl(f'(\tau)-\tfrac12f(\tau)+O(u^{1/2})\bigr).
\end{aligned}}
\tag{22}
$$

The derivative estimate here comes from the two-component system (21), rather than from differentiating an uncontrolled scalar error. Individual zeros of \(b\) are compatible with its nonzero limiting phase amplitude. This statement concerns the actual coupled solution, including all terms in (18).

The full result is a variational and regular-singular description of an established classical tail. It supplies no open escape basin, energy/charge reduction, quantum polarization, Fock representation, self-adjoint boundary condition, or quantum spectral conclusion.
