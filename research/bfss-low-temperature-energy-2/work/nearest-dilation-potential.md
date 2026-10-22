# Potential coercivity on a nearest-projection flow image

The outward nearest-projection flow produces a region with a uniformly favorable bosonic quadratic term, without a minimum joint eigenvalue gap or a fast-amplitude tube. The key input is convex gauge invariance: the quartic force along the nearest commuting projection is nonnegative. Expanding the commuting part while contracting its normal error then suppresses the cubic term relative to the quadratic one.

This is a concrete global geometric extension of [nearest commuting projection](nearest-commuting-projection.md). It is not yet a Gibbs comparison. The associated quantum transport has a separate form-domain obstruction, recorded in [nearest projection transport](nearest-flow-quantum-transport.md).

## Normal decomposition and positive force

Let \(C\) be a nearest traceless commuting tuple to \(X\), and write \(X=C+E\). Its convex projection scalar is

\[
\Phi(X)=\sup_{Z\ \mathrm{commuting}}
\left\{\langle X,Z\rangle-\tfrac12|Z|^2\right\}.
\]

At almost every configuration \(C=\nabla\Phi(X)\) is unique. The normal conditions include

\[
\langle C,E\rangle=0,
\qquad E_I\text{ has zero diagonal in a joint diagonal frame of }C,
\qquad\sum_I[C_I,E_I]=0.
\tag{1}
\]

Define, using unordered spatial pairs,

\[
\begin{aligned}
(\mathcal L_CE)_{IJ}&=([C_I,E_J]+[E_I,C_J])/i,\\
Q(E)_{IJ}&=[E_I,E_J]/i,\\
V_2&=\frac N2\|\mathcal L_CE\|^2,\qquad
V_3=N\langle\mathcal L_CE,Q(E)\rangle,\qquad
V_4=\frac N2\|Q(E)\|^2.
\end{aligned}
\tag{2}
\]

Then \(V(X)=V_2+V_3+V_4\). Here \(V_2,V_4\ge0\), while \(V_3\) has no assigned sign.

Convex gauge invariance supplies a further inequality that would fail for an arbitrary commuting approximation. For a Hermitian generator \(A\), the simultaneous-conjugation heat average \(e^{-h\operatorname{ad}_A^2}X\) is a convex average of gauge rotations of \(X\). Hence

\[
\Phi(e^{-h\operatorname{ad}_A^2}X)\le\Phi(X),
\qquad
\langle C,\operatorname{ad}_A^2X\rangle\ge0.
\]

The second inequality follows by differentiating at \(h=0\); it also follows from the subgradient inequality for any nearest maximizing choice \(C\). Since
\(\nabla_{X_I}V=N\sum_J[X_J,[X_J,X_I]]\),

\[
\boxed{
D_CV=N\sum_J\langle C,\operatorname{ad}_{X_J}^2X\rangle
=2V_2+V_3\ge0.}
\tag{3}
\]

At a smooth projection point this is equivalently
\(N\sum_J\nabla^2\Phi(i[X_J,X],i[X_J,X])\ge0\). The heat-average proof requires no pointwise Hessian and no division by a spectral gap.

## Anisotropic outward flow

For \(t\ge u>0\), put

\[
S_{t,u}(X)=tC+uE,
\qquad q=\frac ut\le1.
\tag{4}
\]

The [flow geometry](nearest-projection-flow.md) proves that \(tC\) is a nearest commuting projection of (4), uniquely so for \(t>u\) and \(C\ne0\). Thus the decomposition remains a true normal decomposition, rather than a chosen background plus an uncontrolled remainder. The exact potential scaling is

\[
V(S_{t,u}X)=t^2u^2V_2+tu^3V_3+u^4V_4.
\tag{5}
\]

Combining (3) and (5) gives two useful inequalities:

\[
\boxed{
V(S_{t,u}X)
\ge u^4V(X)+u^2(t-u)^2V_2,}
\tag{6}
\]

and, denoting the three pieces computed at the new nearest pair by \(V_j'\),

\[
\boxed{
V_3'\ge-2qV_2',\qquad
V(S_{t,u}X)\ge(1-2q)V_2'+V_4'.}
\tag{7}
\]

For \(q<1/2\), (7) is uniformly coercive in the center-generated quadratic form on the entire flow image. It imposes no smallest-root-gap condition and no bound on the original fast coordinates. It does not assert this coercivity on every normal fiber point before flowing; the fact that the starting \(C\) is globally nearest is essential.

For the purely outward map \(u=1\), (6) becomes

\[
V(tC+E)-V(C+E)\ge(t-1)^2V_2.
\tag{8}
\]

The scalar regulator and Yukawa multiplication terms obey the exact identities

\[
W(S_{t,u}X)=t^2W_C+u^2W_E,
\qquad F(S_{t,u}X)=tF(C)+uF(E),
\tag{9}
\]

where \(W_C=N|C|^2/2\), \(W_E=N|E|^2/2\). Orthogonality in (1) is needed for the mass identity. All terms in the original positive scalar regulator are retained.

## Balanced scaling and its limitation

The choice

\[
u=t^{-1/2},\qquad t>1,
\tag{10}
\]

is compatible with the frozen supersymmetric oscillator scaling. Its exact multiplication scaling is

\[
\begin{array}{c|ccccc}
\text{term}&V_2&V_3&V_4&F(C)&F(E)\\ \hline
\text{factor}&t&t^{-1/2}&t^{-2}&t&t^{-1/2}.
\end{array}
\tag{11}
\]

In a fixed flat normal coordinate system the normal kinetic energy also scales by \(u^{-2}=t\). Thus the frozen quadratic boson and background fermion Hamiltonian scale together. The full coordinate-dependent kinetic operator is not that frozen normal kinetic operator: its tangent metric, frame, and half-density derivatives must also be transformed. Equation (11) does not drop those terms.

For clarity, even a coarse frozen comparison must keep its zero-point cost. At a regular new commuting center let \(r_{ab}'=|c_a'-c_b'|\), \(\Omega_{ab}'=\sqrt{(r_{ab}')^2+s}\), and

\[
H_{f,s}=K_b+K_f+E_0,
\qquad
E_0=8\sum_{a<b}(\Omega_{ab}'-r_{ab}')\ge0,
\qquad E_b=8\sum_{a<b}\Omega_{ab}'.
\]

Here the normal fiber has eight complex bosons per root, and the original background fermion ground energy is retained. Equation (7), the oscillator position form bound \(V_2'\le K_b+E_b\), and annihilation completion for the normal-coordinate Yukawa term give, on the part of this fiber lying in the image,

\[
\begin{aligned}
H_{\rm normal,s}
\ge{}&(1-2q-\varepsilon)K_b+K_f+E_0+V_4'\\
&-2qE_b-\mathscr D_\varepsilon(C',s),\\
\mathscr D_\varepsilon(C',s)
={}&\frac1{2\varepsilon N}
\sum_\mu\frac{B_\mu^2}{(\Omega_\mu')^2}.
\end{aligned}
\tag{12}
\]

The \(B_\mu\) are the actual fermionic coefficients of the normal-coordinate Yukawa term. The last expression is a positive fermion operator; no assertion that a reset preserves it is made. The global force-Casimir bound only gives the coarse scalar estimate
\(\mathscr D_\varepsilon\le120(N^2-1)/(\varepsilon s)\), which is not useful for uniform mass removal. A sharper weighted estimate would be needed when small roots remain.

The zero-point loss in (12) is also explicit. Tracelessness gives \(\sum_{a<b}|c_a-c_b|^2=N|C|^2\), so

\[
\frac{2qE_b}{N^2}
\le16u\sqrt{w_C}+8q\sqrt s,
\qquad w_C=W_C/N^2.
\tag{13}
\]

For fixed input this decreases under (10) as \(t\to\infty\). But the simultaneous scalar mass cost in (9) grows as \(st^2W_C\), and neither this tradeoff nor the weighted term in (12) has been estimated in the actual Gibbs state. Equation (12) is a frozen local form comparison on the image, not a completed global thermal reset.

## Quantum transport remains separate

The flow is gauge equivariant and injective, and its inverse on the image is Lipschitz. These geometric facts do not make its half-density pushforward preserve the kinetic form domain. At \(N=2\), [the exact transport calculation](nearest-flow-quantum-transport.md) shows that the codimension-two cut locus of the rank-one projection becomes a codimension-one image boundary. The Jacobian diverges there, and the pushed wavefunction generally vanishes only as the square root of the boundary distance. Its gradient then has a logarithmic energy divergence. The unregularized transport of the actual Gibbs density has infinite kinetic energy.

Accordingly, no classical Jacobian entropy gain is inserted into a quantum Gibbs comparison. The Hilbert-space isometry preserves von Neumann entropy, but the required energy finiteness fails without additional regularization. A smooth convex approximation of the projection scalar gives a possible form-domain regularization; its loss of exact commutativity and its kinetic cost still require estimates.

The result established here is the global image coercivity (6)–(7), together with exact potential, regulator, and fermion scaling. It avoids the earlier geometric requirement of a thin separated cover. Turning it into an actual pressure or current estimate requires a controlled quantum transport and a weighted estimate for the remaining small-root and zero-point terms.
