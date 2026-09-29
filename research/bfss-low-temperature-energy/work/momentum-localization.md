# Momentum localization

The momentum unitary from [unitary momentum trial](unitary-momentum-trial.md) propagates matrix operator norm at a speed bounded independently of rank. Consequently its Gaussian image admits a fixed operator-norm cutoff with exponentially small loss, uniformly over every initial fermion label. An invariant IMS partition and positivity of the physical Hamiltonian retain the average-energy improvement after exact Gram normalization. The same propagation argument controls all nine matrices and the spatial derivative tail.

The [entry](../ENTRY.md), [complete problem](../input/problem.md), [dilute block](dilute-block.md), and [multiple-block construction](multi-block-entropy.md) fix the scope. This note supplies localization for a possible correlated-block extension; it does not by itself verify the interface or angular estimate for that extension. The core proof below passed an [independent review](correlated-block-review.md), whose threshold-limit and quadratic-form domain clarifications are incorporated here.

## Statement

Let \(n\ge2\), \(d=n^2-1\), \(D=9d\), and \(\omega>0\). On the full position and fermion Hilbert space define

\[
U_\tau=\exp\left(\frac{i\tau F(P)}{n\omega}\right),
\qquad
F(P)=\sum_{I,a}P_I^aB_{Ia},
\qquad
J_\tau\chi=U_\tau(\phi_\omega\chi),
\]

\[
\phi_\omega(X)=\left(\frac{n\omega}{\pi}\right)^{D/4}
\exp\left(-\frac{n\omega|X|^2}{2}\right).
\tag{1}
\]

This is exactly the inverse Fourier transform of the momentum-space trial. Put

\[
v_n=\frac{8(n-1)}{n\omega}\le\frac8\omega,
\qquad
f_1(X)=\|X_1\|_{\rm op},
\qquad
f_9(X)=\max_{1\le I\le9}\|X_I\|_{\rm op}.
\tag{2}
\]

For either \(f=f_1\) or \(f=f_9\), every vector \(\psi\) in the full Hilbert space, every real \(\tau\), and every real \(r\),

\[
\boxed{
\|\mathbf1_{\{f>r+v_n|\tau|\}}U_\tau\psi\|^2
\le\|\mathbf1_{\{f>r\}}\psi\|^2.
}
\tag{3}
\]

The same statement with \(\ge\) follows by taking thresholds \(r_k\uparrow r\): the sets \(\{f>r_k\}\) decrease to \(\{f\ge r\}\), and likewise for the shifted threshold on the left.

Write \(L=1\) for \(f_1\) and \(L=9\) for \(f_9\). Every unit initial fermion label satisfies the explicit tail estimate

\[
\boxed{
\|\mathbf1_{\{f>r+v_n|\tau|\}}J_\tau\chi\|^2
\le\delta_n(r):=
2L\exp\left[n\left(2\log9-\frac{\omega r^2}{4}\right)\right],
\qquad r\ge0.
}
\tag{4}
\]

The right side can always be replaced by its minimum with one. For example, \(r=6/\sqrt\omega\) gives

\[
\delta_n(r)=2L e^{-c_0n},
\qquad c_0=9-2\log9>4.60.
\tag{5}
\]

No singlet restriction is required for (3)–(5). A singlet restriction enters only when Hamiltonian positivity is used below.

## Symbol bound

For a traceless Hermitian \(t=\sum_ac_at^a\) in the orthonormal color basis, define \(B_I(t)=\sum_ac_aB_{Ia}\). If \(\lambda_1,\ldots,\lambda_n\) are the eigenvalues of \(t\), then

\[
\boxed{
\|B_I(t)\|=8\sum_{a<b}|\lambda_a-\lambda_b|.
}
\tag{6}
\]

Here and below the norm is on the full fermion Hilbert space. To check the factor, diagonalize \(\Gamma^I\) by a real flavor rotation. The coefficient becomes \(\sum_{r=1}^{16}\epsilon_rQ_r(t)\), with eight signs of each kind. A real adjoint root plane \(ab\) contributes a commuting Majorana bilinear to \(Q_r(t)\) with eigenvalues \(\pm(\lambda_a-\lambda_b)/2\). These even bilinears commute for different root planes and flavors, and their sign choices occur in the full Clifford representation. The sum of their absolute extremal eigenvalues is \(16\cdot\tfrac12\sum_{a<b}|\lambda_a-\lambda_b|\). Cartan Majoranas contribute zero. This also proves the bound in any invariant subspace without needing equality there.

For a complex unit vector \(v\), the traceless projection of its rank-one projector is

\[
t_v=vv^\dagger-\frac1n1_n.
\]

Its spectrum is \(1-1/n\) once and \(-1/n\) with multiplicity \(n-1\). Thus

\[
\|B_I(\pm t_v)\|=8(n-1),
\qquad
\|t_v\|_{\rm HS}^2=1-\frac1n.
\tag{7}
\]

The variational characterization

\[
\|X_I\|_{\rm op}=\max_{\|v\|=1,\,\epsilon=\pm1}
\epsilon\operatorname{Tr}(vv^\dagger X_I)
\]

shows that every subgradient on the traceless space is a convex combination of \(\epsilon t_v\) from maximizing eigenvectors. For \(f_9\), its subgradient is a convex combination of the same vectors placed in one of the nine matrix slots. Convexity of the operator norm therefore proves, at every differentiability point of either \(f\),

\[
\left\|\sum_{I,a}B_{Ia}\partial_{I,a}f\right\|
\le8(n-1),
\qquad
|\nabla f|^2\le1-\frac1n.
\tag{8}
\]

Both functions are Lipschitz, so differentiability almost everywhere and the weak chain rule suffice. In particular no assertion that the largest absolute eigenvalue is unique is needed. This matters at rank two, where the two absolute eigenvalues always tie. The convex-subgradient argument covers this tie, repeated eigenvalues, and ties between different matrices uniformly.

## Propagation proof

Since \(P_j=-i\partial_j\), a Schwartz solution \(\psi_\tau=U_\tau\psi\) obeys

\[
\partial_\tau\psi_\tau
=\frac1{n\omega}\sum_jB_j\partial_j\psi_\tau,
\qquad
\partial_\tau\|\psi_\tau(X)\|^2
=\frac1{n\omega}\sum_j\partial_j
\langle\psi_\tau(X),B_j\psi_\tau(X)\rangle.
\tag{9}
\]

For \(\tau\ge0\), take a bounded smooth increasing function \(g\) and differentiate the moving exterior mass

\[
I(\tau)=\int g(f(X)-r-v_n\tau)\|\psi_\tau(X)\|^2\,dX.
\]

Integration by parts using the weak derivative of the Lipschitz multiplier gives

\[
I'(\tau)=-\int g'(f-r-v_n\tau)
\left[v_n\|\psi_\tau\|^2+
\frac1{n\omega}\left\langle\psi_\tau,
\Bigl(\sum_jB_j\partial_jf\Bigr)\psi_\tau\right\rangle\right]dX
\le0.
\tag{10}
\]

The last inequality is exactly (8). Schwartz decay justifies the integration at spatial infinity. Approximate the strict step function by bounded smooth increasing functions to obtain (3) for Schwartz data. Schwartz density and unitarity extend it to all \(L^2\) data. Replacing the generator by its negative proves the negative-time case. Equivalently, one may first mollify \(f\): the symbol bound survives convolution by convexity, and the multiplier converges locally uniformly. No second derivative of \(f\), boundary regularity, or diagonalization chart appears in this proof.

## Gaussian tail

Under \(\phi_\omega^2dX\), the coordinates of each traceless matrix are independent centered real Gaussians of variance \(1/(2n\omega)\). For every fixed unit \(v\in\mathbb C^n\),

\[
\operatorname{Var}(v^\dagger X_Iv)
=\frac{1-1/n}{2n\omega}\le\frac1{2n\omega}.
\tag{11}
\]

A \(1/4\)-net of the complex unit sphere has at most \(9^{2n}\) points, by the usual disjoint-ball volume comparison in \(\mathbb R^{2n}\). For Hermitian \(A\), approximating a norm-attaining unit vector by the net gives

\[
\|A\|_{\rm op}\le2\max_{v\ {\rm in\ the\ net}}|v^\dagger Av|.
\]

The scalar Gaussian tail and a union bound now give

\[
\mathbb P(\|X_I\|_{\rm op}>r)
\le2\cdot9^{2n}e^{-n\omega r^2/4}.
\tag{12}
\]

Taking a union over \(L\) matrices and applying (3) proves (4). Every initial label has the same scalar initial position density, which makes the estimate uniform on the full label sphere, rather than merely on one chosen basis.

## Cutoff and IMS bound

Fix \(r>\sqrt{8\log9/\omega}\), \(\ell>0\), and \(a=r+v_n|\tau|\). For a cutoff independent of rank, one can instead use \(a=r+8|\tau|/\omega\). Let the Lipschitz angle \(\theta(s)\) be zero for \(s\le a\), be \(\pi(s-a)/(2\ell)\) on \(a<s<a+\ell\), and be \(\pi/2\) for \(s\ge a+\ell\). Set

\[
\eta(X)=\cos\theta(f(X)),
\qquad \zeta(X)=\sin\theta(f(X)).
\tag{13}
\]

These are gauge invariant, \(\eta^2+\zeta^2=1\), \(\eta=1\) on \(f\le a\), and \(\eta=0\) on \(f\ge a+\ell\). Almost everywhere,

\[
|\nabla\eta|^2+|\nabla\zeta|^2
\le\frac{\pi^2}{4\ell^2}\left(1-\frac1n\right)
\mathbf1_{\{f>a\}}.
\tag{14}
\]

Let \(H_{n,m}\ge0\) be the unshifted physical Hamiltonian on singlets, including \(m=0\), and let \(q_{n,m}\) denote its quadratic form. Since its only derivative term is \(-\Delta/(2n)\), the form IMS identity is

\[
q_{n,m}(\eta\Psi)+q_{n,m}(\zeta\Psi)
=q_{n,m}(\Psi)+\frac1{2n}\int
(|\nabla\eta|^2+|\nabla\zeta|^2)\|\Psi\|^2dX.
\tag{15}
\]

For \(\Psi=J_\tau\chi\) with a unit singlet label, both localized vectors remain singlets. Positivity, (4), and (14) give

\[
\boxed{
q_{n,m}(\eta J_\tau\chi)
\le q_{n,m}(J_\tau\chi)+e_n,
\qquad
e_n=\frac{\pi^2(1-1/n)}{8n\ell^2}\delta_n(r).
}
\tag{16}
\]

This proves the desired upper energy estimate without taking an absolute value of the indefinite Yukawa term, discarding a Yukawa tail, or assuming that individual fermion labels obey the mixed-state Yukawa gain. Lipschitz multiplication is legitimate on the form domain; smooth invariant approximations give the same estimate with an arbitrarily small enlargement of the cutoff support. For \(f_9\) the cutoff is compact in the entire bosonic configuration space at each fixed rank. For \(f_1\), additional ordinary invariant radial cutoffs approximate the remaining Schwartz directions in form norm.

Let \(\mathcal F_{s,n}\) be the fermion-singlet space, \(M_n=\dim\mathcal F_{s,n}\), and restrict \(J_\tau\) to it. The cutoff Gram matrix satisfies

\[
G_n=J_\tau^*\eta^2J_\tau,
\qquad
(1-\delta_n(r))1\preceq G_n\preceq1.
\tag{17}
\]

When \(\delta_n(r)<1\), define the exact localized isometry

\[
K_n=\eta J_\tau G_n^{-1/2},
\qquad K_n^*K_n=1,
\qquad \rho_n^{\rm loc}=K_nK_n^*/M_n.
\tag{18}
\]

It has the same support bound and exact entropy \(S(\rho_n^{\rm loc})=\log M_n\). Define the positive matrices \(A_n\) and \(B_n\) by quadratic-form compression on the finite-dimensional label space:

\[
\langle\chi,A_n\chi\rangle=q_{n,m}(\eta J_\tau\chi),
\qquad
\langle\chi,B_n\chi\rangle=q_{n,m}(J_\tau\chi).
\]

Polarization defines their off-diagonal matrix elements. This definition only requires the form domain; the Lipschitz-localized vectors need not belong to the operator domain of \(H_{n,m}\). Equation (16) gives \(0\preceq A_n\preceq B_n+e_n1\). The finite-rank state's energy below is likewise its quadratic-form expectation, equivalently \(\operatorname{Tr}(H_{n,m}^{1/2}\rho_n^{\rm loc}H_{n,m}^{1/2})\). Therefore

\[
\boxed{
\operatorname{Tr}(H_{n,m}\rho_n^{\rm loc})
=\frac1{M_n}\operatorname{Tr}(A_nG_n^{-1})
\le\frac{M_n^{-1}\operatorname{Tr}B_n+e_n}{1-\delta_n(r)}.
}
\tag{19}
\]

This trace inequality uses positivity of \(A_n\) and the upper bound on \(G_n^{-1}\); it does not require these matrices to commute. Thus every \(O(n^2)\) average-energy estimate for the momentum-unitary mixture survives with an exponentially small normalized correction. In particular at \(\omega=2\), \(\tau=10^{-3}\), and \(0\le m\le1\), the proved bound from the unitary trial becomes

\[
\operatorname{Tr}(H_{n,m}\rho_n^{\rm loc})
\le(n^2-1)\left(\frac{27}{4}+\frac{9m^2}{8}-\frac1{100}\right)
+o(n^2),
\tag{20}
\]

with the full singlet entropy retained and either one or all nine matrix operator norms bounded by a constant independent of \(n\). The \(o(n^2)\) here is bounded by a polynomial in \(n\) times \(e^{-cn}\), at fixed cutoff parameters.

## Derivative and moment consequence

The stronger choice \(f=f_9\) implies stochastic tail domination by \(f_9\) of the initial Gaussian plus \(v_n|\tau|\). Consequently every increasing nonnegative function \(h\) for which the right side is finite obeys

\[
\langle J_\tau\chi,h(f_9)J_\tau\chi\rangle
\le\mathbb E_\omega h(f_9+v_n|\tau|).
\tag{21}
\]

For every fixed \(q>0\), this gives a rank-uniform bound on \(\langle f_9^q\rangle\), and also on the exponential moments of \(f_9\) at every fixed linear exponential parameter. These estimates are uniform in the fermion label and require no smallness assumption on fixed \(\tau\). For example, if \(b=6/\sqrt\omega+8|\tau|/\omega\), then (4) at \(n\ge2\) gives the explicit finite bound

\[
\langle f_9^q\rangle
\le b^q+18q\int_0^\infty(b+s)^{q-1}e^{-\omega s^2/2}\,ds.
\tag{22}
\]

For spatial derivatives, \(\partial_jU_\tau=U_\tau\partial_j\) as operators on position wavefunctions. Apply (3) to the direct sum of all \(D\) initial derivatives. Since \(\nabla\phi_\omega=-n\omega X\phi_\omega\), Gaussian Cauchy–Schwarz gives, with either \(f\) and its corresponding \(\delta_n(r)\),

\[
\begin{aligned}
\sum_j\|\mathbf1_{\{f>r+v_n|\tau|\}}
\partial_jJ_\tau\chi\|^2
&\le n^2\omega^2\mathbb E_\omega
\left[|X|^2\mathbf1_{\{f>r\}}\right]\\
&\le\frac{n\omega}{2}\sqrt{D(D+2)}\,\delta_n(r)^{1/2}.
\end{aligned}
\tag{23}
\]

The exact moment used is \(\mathbb E_\omega|X|^4=D(D+2)/(4n^2\omega^2)\). Dividing (23) by \(2n\) proves an \(O(n^2e^{-cn/2})\) kinetic-tail bound. Higher fixed spatial derivatives can be handled by the same argument with their Gaussian Hermite-polynomial weights. Unlike (16), these derivative-tail bounds do not use Hamiltonian positivity or a singlet restriction.

The support and moment bounds are also stable under the polar normalization in (18): \(\|G_n^{-1/2}\|\le(1-\delta_n(r))^{-1/2}\), and all the unnormalized estimates were uniform over the complete initial label sphere.

## Block dilation

For an internal rank-\(n\) block in the rank-\(N\) Hamiltonian, set \(f=n/N\) and \(A_I=f^{1/3}Y_I\). The exact dilation relation for its internal Hamiltonian is

\[
H_{\rm block}(N,n,m)
\simeq f^{1/3}H_{n,\,m f^{-1/3}}.
\tag{24}
\]

The kinetic, quartic, and Yukawa terms all acquire \(f^{1/3}\). A localized rank-\(n\) state with \(\|Y_I\|_{\rm op}\le M\) has \(\|A_I\|_{\rm op}\le f^{1/3}M\). Thus at any fixed positive block fraction, (20) transfers to the internal energy coefficient

\[
\left(\frac{27}{4}-\frac1{100}\right)f^{7/3}
+\frac98m^2f^{5/3}
\tag{25}
\]

per \(N^2\), with the same block entropy as before and a negligible cutoff correction. The exact isometry resolves the internal localization issue. Establishing the full many-block improvement still requires estimates for the changed bosonic angular derivative, the cross interaction, and the correlated transverse Yukawa term; the Gaussian factorization arguments in the original multiple-block note must not simply be reused for correlated states.
