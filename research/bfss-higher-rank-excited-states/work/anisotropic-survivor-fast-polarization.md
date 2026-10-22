# Fast polarization at the survivor's odd resonance

Date: 2026-10-23. Batch: 080. The unit [ENTRY](../ENTRY.md) was reread for this batch. The completed [full fermion comparison](anisotropic-survivor-full-fermion-transport.md) remains an accepted input and is not rechecked here.

The remaining fast two-level reference does not preserve an asymptotically pure positive or negative instantaneous polarization. It crosses infinitely many odd Floquet avoided crossings whose widths are comparable to the square root of the actual drift speed. Each sufficiently late crossing has a transition probability bounded away from zero. The statement is about transport along the prescribed survivor; it does not supply a quantum BFSS state or a statement about its point spectrum.

The proof below obtains the frozen width from an exact complex-period monodromy identity, then compares the actual finite crossing window with the two-level Landau–Zener equation. Infinite products of crossing matrices, their interference phases, and a final mixed occupation distribution are not determined.

## Actual equation and normalization

One coupled fast block of the exact reference evolution is

\[
i\psi_t=(m(t)\sigma_3+2w(t)\sigma_1)\psi,
\qquad m=\sqrt3e,\qquad w=aC(\theta),
\qquad C(\theta)=\operatorname{cn}(\theta\mid1/2).
\tag{1}
\]

Here \(a,\theta,e\) are the actual survivor coefficients, with

\[
a'=-u^2CC',\qquad
\theta'=2a+u^2C^2/a,\qquad
k=\frac{m}{2a}.
\tag{2}
\]

Changing to \(\theta\) gives

\[
i\psi_\theta=(k(\theta)\sigma_3+C(\theta)\sigma_1+E_\theta)\psi,
\qquad \|E_\theta\|\le C(k+1)u^2.
\tag{3}
\]

Thus the frozen equation relevant to this problem is exactly

\[
i\psi_\theta=(k\sigma_3+C(\theta)\sigma_1)\psi,
\qquad k\in\mathbb R.
\tag{4}
\]

The error in (3) is retained below; the actual coefficients are not replaced globally by a decoupled child trajectory. Put

\[
K=K(1/2)=K',\qquad \alpha=\frac{\pi}{2K},\qquad
q=e^{-\pi},\qquad c_0=\langle C^2\rangle>0.
\tag{5}
\]

The average is over the full child period \(4K\).

## Finite-band source check

Equation (4) is unitarily equivalent, by a constant rotation about \(\sigma_3\), to

\[
v_\theta=\left[-ik\sigma_3+
\begin{pmatrix}0&C\\-C&0\end{pmatrix}\right]v.
\tag{6}
\]

This identifies its spectral parameter with the real parameter of the focusing Zakharov–Shabat/Dirac equation; it does not identify a gap on the real Dirac spectrum with a time-evolution instability. The time evolution in (4) is unitary.

[Biondini, Luo, Oregero and Tovbis, *Elliptic finite-band potentials of a non-self-adjoint Dirac operator*, Appendix A.7, Corollary A.3, pp. 40–41 of the arXiv version](https://arxiv.org/pdf/2210.07303) prove that the real potential \(A\operatorname{cn}(\theta\mid m_{\rm ell})\) is finite-band precisely when \(A/\sqrt{m_{\rm ell}}\) is an integer. Here that ratio is \(\sqrt2\), so this model is not finite-band. Their local criterion is consistent with the pole exponents \(\pm\sqrt2\) computed below.

Non-finite-band character alone does not prove a transition on the actual time-dependent orbit. The following exact identity supplies the relevant real-parameter avoided crossing and its width.

## Twisted monodromy

Let \(U(z,z_0;k)\) denote analytic transport for (4), away from the poles of \(C\), and use base point \(z_0=K\). Since

\[
C(z+2K)=-C(z),\qquad C(z+2iK')=-C(z),
\]

define the twisted transports

\[
A(k)=i\sigma_3U(K+2K,K;k),\qquad
B(k)=i\sigma_3U(K+2iK',K;k).
\tag{7}
\]

Both have determinant one. The rectangle of widths \(2K,2iK'\) contains exactly the pole \(2K+iK'\). Its coefficient residue has eigenvalues \(\pm\sqrt2\): the residue of \(C\) is \(\pm i\sqrt2\), and the first-order generator is \(-i(k\sigma_3+C\sigma_1)\). The exponent difference is nonintegral, so the local monodromy has eigenvalues \(e^{\pm2\pi i\sqrt2}\).

Transfers on opposite rectangle edges are conjugated by \(\sigma_3\). Multiplying the four edge transports expresses the rectangle holonomy as a commutator of \(A,B\), up to inversion and conjugation. Consequently

\[
\boxed{\operatorname{tr}[A,B]=2\cos(2\pi\sqrt2).}
\tag{8}
\]

The factors \(i\sigma_3\) commute, so they add no scalar factor to this commutator.

For real \(k\), \(A\in SU(2)\). On the vertical segment write

\[
C(K+iy)=-ih(y),\qquad
h(y)=\frac{\operatorname{sn}(y\mid1/2)}{\sqrt2\operatorname{dn}(y\mid1/2)},
\qquad 0\le y\le2K'.
\]

Here \(h\) is real, \(h(2K'-y)=h(y)\), and the vertical equation is
\(Y_y=(k\sigma_3-ih\sigma_1)Y\). Its endpoint matrix satisfies \(Y^T=Y\) by reflection symmetry and \(Y^*=\sigma_3Y\sigma_3\) by conjugation. Therefore \(B=i\sigma_3Y\) is anti-Hermitian. A unitary rotation about \(\sigma_1\) puts the two twisted matrices into the form

\[
B=\begin{pmatrix}ie^\beta&0\\0&-ie^{-\beta}\end{pmatrix},\qquad
A=\begin{pmatrix}\zeta&b\\-b&\overline\zeta\end{pmatrix},
\qquad b\in\mathbb R,\quad |\zeta|^2+b^2=1.
\tag{9}
\]

The same real-plane symmetry gives the real off-diagonal entry in (9). Direct multiplication in (8) now yields the exact identity

\[
\boxed{|b(k)|=|\sin(\pi\sqrt2)|\operatorname{sech}\beta(k).}
\tag{10}
\]

In particular \(b\) never vanishes and has a fixed sign. The full-period monodromy is

\[
U(K+4K,K;k)=-A(k)^2.
\tag{11}
\]

Thus an odd, antiperiodic degeneracy \(U(4K)=-I\) would require \(A=\pm I\), contradicting (10). Even degeneracies \(U(4K)=I\) correspond to \(\operatorname{tr}A=0\) and are not excluded. Equivalently, the frozen Fourier problem preserves the glide label \(\sigma_3(-1)^r\); the two resonant spin states have equal glide label only for an odd Fourier-index difference.

## High odd width

The large-\(k\) estimates needed for (10) can be obtained on fixed intervals. For the growing vertical direction write its component ratio as \(-iz(y)\). It solves

\[
z'+2kz=h(1+z^2),\qquad z(2K')=-z(0).
\tag{12}
\]

The inverse of \(\partial_y+2k\) on antiperiodic functions has norm \(O(k^{-1})\). Its contraction on a ball \(\|z\|\le C/k\), followed by differentiation in \(k\), gives

\[
\beta=\int_0^{2K'}(k-hz)\,dy=2K'k+O(k^{-1}),
\qquad \beta'=2K'+O(k^{-2}).
\tag{13}
\]

Since \(h(0)=h(2K')=0\), one further integration by parts gives the endpoint tilt \(O(k^{-2})\), with derivative \(O(k^{-3})\). These are the bounds for the diagonalizing rotation in (9).

For the real half-period, instantaneous diagonalization by the angle \(\arctan(C/k)\) is the identity at both endpoints. Its diagonal phase is
\(\int_K^{3K}\sqrt{k^2+C^2}\,d\theta\). After removing that phase, the remaining generator is off-diagonal and \(O(k^{-1})\), including its first \(k\) derivative on this fixed interval. Its diagonal correction needs two off-diagonal factors in the Volterra series, hence is \(O_{C^1}(k^{-2})\). Together with the vertical endpoint tilt this proves

\[
\arg\zeta(k)=\frac\pi2-2Kk-\frac{Kc_0}{k}+O(k^{-2}),
\qquad (\arg\zeta)'=-2K+O(k^{-2}).
\tag{14}
\]

There is therefore one center \(k_n\) near each \((n+\tfrac12)\alpha\), defined by \(\arg\zeta(k_n)=-n\pi\), with

\[
k_n=(n+\tfrac12)\alpha-
\frac{c_0}{2(n+\tfrac12)\alpha}+O(n^{-2}).
\tag{15}
\]

Equations (10), (13), and (15) give the actual exponentially small scale

\[
\boxed{
\gamma_n:=\frac{|b(k_n)|}{2K}
=\frac{|\sin(\pi\sqrt2)|}{K}
q^{n+1/2}[1+O(n^{-1})].
}
\tag{16}
\]

This coefficient comes from the pole monodromy, not from retaining a single Fourier harmonic. The exact transverse coefficient at the center is \(\arcsin|b(k_n)|/(2K)=\gamma_n[1+O(\gamma_n^2)]\).

For a fixed finite \(M\), the analytic matrix logarithm

\[
h_n(k)=\frac{i}{2K}\log[(-1)^nA(k)]
\tag{17}
\]

is nonsingular throughout \(|k-k_n|\le M\gamma_n\). A constant Pauli rotation fixes the transverse sign and gives

\[
h_n(k)=
\bigl[(k-k_n)(1+O(n^{-2}))+O((k-k_n)^2)\bigr]\sigma_3
+\gamma_n[1+O(|k-k_n|)+O(\gamma_n^2)]\sigma_1.
\tag{18}
\]

Here \(b'/b=-\beta'\tanh\beta=O(1)\); no exponentially large phase derivative is hidden in (18). Fixed-period Duhamel estimates and the analytic logarithm give a Floquet micromotion frame with \(\partial_kP=O(1)\) on this window. One may obtain a genuinely periodic frame by including the scalar carrier \((n+\tfrac12)\alpha I\), whose full-period exponential is \(-I\). Its off-diagonal part in the physical \(\sigma_3\) basis is \(O(k^{-1})\). Consequently it changes the positive/negative physical polarization projectors by \(O(k^{-1})\), even though its diagonal phases need not be small.

## Actual clock

The scalar survivor's critical centers have \(k\sim n\alpha\); this follows from its accepted fixed-order Lamé gap normalization. Hence (15) lies in the interior of the stable flight from scalar gap \(n\) to gap \(n+1\), separated from both ends by a fixed positive amount for large \(n\).

Let \(t_{f,n}\) be the actual time when \(k(t)=k_n\), and set \(s_{f,n}=e'(t_{f,n})\). The accepted [stable-flight radial law](anisotropic-critical-stable-flight.md) and return strip keep

\[
c_-\le\frac{s_{f,n}}{S_n}\le c_+,
\qquad
S_n=\frac{8a_H^2\alpha^2}{\pi\sqrt3}
\sin^2(\pi\nu)q^{2n}[1+O(n^{-1})],
\qquad \nu=\frac{\sqrt5-1}{2},
\tag{19}
\]

for fixed positive constants \(c_-,c_+\). No limit of this normalized speed is assumed. Differentiating \(k=m/(2a)\) using the actual equations gives

\[
\dot k(t_{f,n})=\frac{\sqrt3s_{f,n}}{2a_H}+O(S_n^2),
\qquad
v_n:=k_\theta(t_{f,n})
=\frac{\sqrt3s_{f,n}}{4a_H^2}[1+o(1)].
\tag{20}
\]

The local dimensionless transition parameter is therefore

\[
\boxed{
\Lambda_n=\frac{\gamma_n^2}{v_n}
=\frac{2q}{\pi}
\frac{\sin^2(\pi\sqrt2)}{\sin^2(\pi\nu)}
\frac{S_n}{s_{f,n}}[1+o(1)].
}
\tag{21}
\]

It stays in a fixed compact subinterval of \((0,\infty)\). The increasing separation does not drive this parameter to zero or infinity.

The previously established complete-flight bounds are
\(|u|+|u'|/m\le CS_n/\sqrt n\), \(m'\le CS_n\), and \(a-a_H=O(nS_n^2)\). They imply \(\ddot k=O(\operatorname{poly}(n)S_n^2)\). The duration of \(|k-k_n|\le M\gamma_n\) is \(O_M(\gamma_n/S_n)=O_M(\gamma_n^{-1})\); thus the relative change of \(\dot k\) on this window is \(O_M(\operatorname{poly}(n)\gamma_n)\to0\). The amplitude change and the error in (3) are smaller still. This verifies the linear sweep on the actual trajectory rather than assuming it from a frozen coefficient.

## Finite-window transition

Fix \(M\), then let \(n\to\infty\), and use

\[
z=\frac{k(t)-k_n}{\gamma_n},\qquad -M\le z\le M.
\]

Transform by the Floquet frame just described and discard its scalar phase. Equations (3), (18), and (20) give

\[
\boxed{
i\frac{d\chi}{dz}
=\Lambda_n(z\sigma_3+\sigma_1)\chi+R_{n,M}(z)\chi,
\qquad
\sup_{|z|\le M}\|R_{n,M}(z)\|\longrightarrow0.
}
\tag{22}
\]

In particular, the moving-frame connection contributes \(\gamma_nP^*P_k=O(\gamma_n)\) in this variable. The correction in (3) contributes at most \(O_M(k u^2/\gamma_n)\to0\). Variation of the actual sweep rate gives the preceding \(O_M(\operatorname{poly}(n)\gamma_n)\) error. These bounds establish (22) through the full crossing; no inverse avoided-gap derivative is used.

Unitary Duhamel comparison on the fixed interval gives convergence to the transfer matrix of the displayed Landau–Zener equation, uniformly for \(\Lambda_n\) in its compact interval. For
\(i\chi_z=\Lambda(z\sigma_3+\sigma_1)\chi\), the exact diabatic staying probability is \(e^{-\pi\Lambda}\). This normalization follows by the rescaling \(x=\sqrt\Lambda z\), which gives diagonal entries \(\pm x\) and off-diagonal entry \(\sqrt\Lambda\). The resulting Weber connection formula is also the linear model treated in [Joye, *Proof of the Landau–Zener formula*](https://doi.org/10.3233/ASY-1994-9302).

Truncating this model to \([-M,M]\) changes its transition probability by \(O(M^{-1})\), uniformly for the allowed \(\Lambda\): outside that interval the diagonalizing angle has integrable derivative \(O(|z|^{-2})\), and its endpoint rotation is \(O(M^{-1})\). Including the physical-projector error \(O(n^{-1})\), the actual crossing therefore satisfies

\[
\boxed{
P_{\mathrm{stay},n,M}
=e^{-\pi\Lambda_n}+O(M^{-1})+o_n(1),
\qquad
P_{\mathrm{flip},n,M}
=1-e^{-\pi\Lambda_n}+O(M^{-1})+o_n(1).
}
\tag{23}
\]

The probabilities refer to preparation in one physical positive or negative fast polarization at the incoming window and observation in the same or opposite polarization at its outgoing window. First choose \(M\) sufficiently large, then \(n\) sufficiently large. Equation (21) makes both probabilities bounded away from zero. It is a uniform local scattering statement; \(\Lambda_n\) need not converge.

## Vacuum consequence and limitation

The instantaneous projectors for (1) converge to the \(\sigma_3\) projectors, with error \(O(m^{-1})\). If a normalized solution of (1) approached either pure instantaneous polarization at all late times, it would approach that polarization at the incoming endpoints of all the windows above. Equation (23) would then force a uniformly positive opposite-polarization probability at their outgoing endpoints, a contradiction. Thus no solution asymptotically tracks a pure positive or pure negative fast polarization on the entire escaping end.

The coupled cross-block fermion factor contains eight identical two-level copies, with one occupied negative mode in each copy in the instantaneous fast vacuum. The uncoupled \(\pm m\) copies contribute only phases. A fast vacuum prepared at an incoming late window consequently has outgoing fast-vacuum probability

\[
P_{\mathrm{vac},n,M}
=e^{-8\pi\Lambda_n}+O(M^{-1})+o_n(1),
\tag{24}
\]

which is uniformly below one after the same order of choices. This is compatible with cancellation of the leading instantaneous zero-point energy: energy cancellation does not make the driven vacuum an invariant transported line.

An arbitrary coherent state can interfere across many crossings. The proof does not claim monotone fermion production, convergence to a universal occupation fraction, or a particular infinite-product limit. Nor does it replace the reference \(U_0\) in the accepted full-fermion theorem by a diagonal phase evolution. Its concrete conclusion is the repeated, nonvanishing local mixing and the failure of asymptotic pure-vacuum tracking for this exact fast reference with the actual survivor coefficients.

All statements remain finite-dimensional transport statements on a prescribed classical background. They do not impose the interacting quantum Gauss constraint or resolve the fixed-rank positive-point-spectrum assertion.
