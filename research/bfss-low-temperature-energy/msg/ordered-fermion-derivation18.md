# Ordered fermion dressing derivation

This is the root's new working argument, requiring independent review before promotion. It extends the completed [block fermion dressing](../work/block-fermion-dressing.md) from the small-internal-amplitude cone to every ordered positive first difference. It uses that note's established Fourier sign-derivative and bare Clifford–color estimates without repeating their old audits.

## Positive first difference

Let \(N=p+q\), \(h=pq\), \(d=N^2-1\), and \(\mathcal H=\operatorname{Hom}(\mathbb C^q,\mathbb C^p)\). Put

\[
\mathsf h=\sum_{I=1}^9\Gamma^I\otimes D_I,
\qquad D_1=e\ge rI>0,\qquad S_0=\Gamma^1\otimes I.
\]

All transverse differences are arbitrary Hermitian physical block differences. The anticommutator \(\{S_0,\mathsf h\}=2I\otimes e\) gives \(|\mathsf h|\ge rI\): for an eigenvector with eigenvalue \(\lambda\), \(\lambda\langle S_0\rangle=\langle e\rangle\ge r\). The path scaling all transverse differences to zero keeps this gap, so its negative rank is \(8h\).

Let \(P=1_{(-\infty,0)}(\mathsf h)\), \(P_0=(1-S_0)/2\), and \(A=-\mathsf h|_{\operatorname{ran}P}>0\). Compressing the anticommutator gives

\[
A(PS_0P)+(PS_0P)A=-2P(I\otimes e)P,
\qquad
PS_0P=-2\int_0^\infty e^{-tA}P(I\otimes e)Pe^{-tA}\,dt<0.
\]

Consequently \(\|P_0u\|^2>\|u\|^2/2\) for every nonzero \(u\in\operatorname{ran}P\). Since both projections have rank \(8h\), all principal angles are strictly below \(\pi/4\), and uniformly \(\|P-P_0\|\le1/\sqrt2\). Thus the principal direct rotation

\[
U=(SS_0)^{1/2},\qquad S=1-2P,
\]

is globally smooth on \(e>0\), has eigenangles in \((-\pi/4,\pi/4)\), maps the fixed polarization to the actual one, and has \(U=I\) when all transverse differences vanish. The angle estimate is independent of transverse amplitudes, commutators, and the upper spectrum of \(e\).

## Common derivative filter

For every real orthonormal block-coordinate direction \(i\), let \(H_i=\partial_i\mathsf h\), \(G_i=[\partial_iP,P]\), and \(a_i=(\partial_iU)U^*\). The completed sign-derivative Fourier formula represents \(G_i\) as a common linear combination of unitary conjugates of \(H_i\), with coefficient variation at most \(\sqrt{2/3}/r\). The common map property across every \(i\) is essential to preserving the Clifford contraction.

Because \(S_0\) is constant for all block coordinates, including the relative center,

\[
(1+\operatorname{Ad}_U)a_i=2G_i.
\]

The adjoint eigenangles lie in \([-\pi/2,\pi/2]\). Choose an even periodic cutoff \(\chi\) equal to one for \(|\theta|\le\pi/2\), decreasing linearly to zero at \(3\pi/4\), and zero thereafter. Then

\[
m(\theta)=1-i\chi(\theta)\tan(\theta/2)
=\sum_{k\in\mathbb Z}m_ke^{ik\theta}
\]

equals \(2/(1+e^{i\theta})\) on that spectrum. On its support, \(|\tan(\theta/2)|\le1+\sqrt2\) and

\[
|m'|\le\frac4\pi(1+\sqrt2)+(2+\sqrt2).
\]

The periodic \(H^1\) Fourier bound yields

\[
\sum_k|m_k|
\le\left\{\pi\coth\pi\left[1+
\frac34(1+\sqrt2)^2+
\frac34\left(\frac4\pi(1+\sqrt2)+2+\sqrt2\right)^2\right]\right\}^{1/2}<12.
\]

Therefore \(a_i\), and after a final common conjugation \(U^*\partial_iU\), is a common unitary-conjugation filter of \(H_i\), with coefficient variation less than \(12\sqrt{2/3}/r\). This bound also lifts to the entire finite exterior Fock space.

## Relative center in the bare bound

Let \(c_{\alpha,I,a}=\sum_\beta\Gamma^I_{\alpha\beta}\psi_\beta^a\) be the actual slow Majorana coefficient. For a fixed spatial index, the completed source bounds the two block-traceless contributions by

\[
\|T_{\alpha I}^{\rm tr}\|^2
\le128Nh+\frac{p(p^2-1)+q(q^2-1)}8.
\]

Add the normalized relative-center direction. Its difference is \(\sqrt{N/h}\,I_{\mathcal H}\), so the corresponding fast current is \(\sqrt{N/h}\,d\Gamma(\Gamma^I\otimes I)\), with norm at most \(8\sqrt{Nh}\). Multiplication by its slow Majorana gives squared norm at most \(32Nh\). For the fixed spatial index this current commutes with both block-traceless currents, while its slow Majorana anticommutes with their coefficients. Hence their squares add exactly. Since \(2h\le d\) and \(p(p^2-1)+q(q^2-1)\le Nd\),

\[
\|T_{\alpha I}^{\rm full}\|^2\le81Nd,
\qquad
\left\|\sum_{I,a}c_{\alpha,I,a}d\Gamma(H_{I,a})\right\|^2
\le6561Nd.
\]

The last factor is nine-term Cauchy–Schwarz. No anticommutation between different spatial indices is asserted.

For \(\mathcal U=\Gamma(U)\), define

\[
\mathcal L_\alpha=-\frac i{\sqrt N}
\sum_i c_{\alpha i}\,\mathcal U^*\partial_i\mathcal U.
\]

The preceding common-filter argument gives the all-state bound

\[
\frac1{16}\sum_\alpha\mathcal L_\alpha^*\mathcal L_\alpha
\le629856\frac{d}{r^2}I.
\]

This is not claimed to be sharp in \(pq\) at unbalanced ranks.

## Coherent consequence and scope

The complete child operator has all block coordinates, both child Clifford factors, and the free relative center. The even fast unitary commutes with its slow Clifford coefficients, potential, and mass. Conjugating the actual child supercharges adds exactly \(\mathcal L_\alpha\). Therefore for any \(0<\theta<1\),

\[
\mathcal U^*H_{{\rm ch},m}\mathcal U
\ge\theta H_{{\rm ch},m}
-\frac{\theta}{1-\theta}\,629856\frac{d}{r^2}I.
\]

The inequality initially concerns the ordered Dirichlet core; smoothness and the same form-norm estimate should give its closure, including arbitrary finite external factors. No bare kinetic term is bounded by child energy.

Residual covariance is exact because \(S_0\) commutes with every residual color action. The fixed negative polarization fills eight copies of \(\mathcal H\); its determinant character cancels the normal-ordering prefactor exactly as in the completed source. Thus the fixed fast vacuum remains residual trivial, and in the reference polarization

\[
\widetilde F_{\rm ex}\ge r\mathsf n_{\rm ex},\qquad
C_{H,\rm f}\le17N\mathsf n_{\rm ex}
\le\frac{17N}{r}\widetilde F_{\rm ex}.
\]

This controls the complete fast Fock dressing and full block derivative on arbitrary ordered backgrounds. It does not control the bosonic dressing or live angular operator, nor combine the signed curvature remainder with a complete heat trace. An ordinary scalar Berry-free vacuum derivative is not asserted or needed: the full unitary is compared through coherent child supercharges.
