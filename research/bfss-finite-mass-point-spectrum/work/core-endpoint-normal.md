# Centralizer normal connection at a potential endpoint

## Result

The four-block endpoint family of the [preceding construction](core-polar-endpoint.md#actual-family-with-residual-multiplicity) has an explicit differential cost in its centralizer directions. These directions are genuine angular normals to the gauge orbit. Their scalar-potential Hessian is negative, while differentiating an exact endpoint section forces a nonzero component outside the endpoint.

Write $N=8k$, $d=N^2-1$, $h=d^{-1}$, and $s=\sqrt{d/N}$. At the configuration $n_0=n(99/100)$, its common color centralizer $\mathfrak h$ has dimension $r=4k^2-1$. Put

$$
m=9r,\qquad
t=\sqrt{\frac{891}{39700}}<1.
$$

For every differentiable section $\psi$ of either exact potential endpoint, the $m$ centralizer tangent directions contribute at least

$$
\boxed{
\sum_{j=1}^{m}\|(1-P_\sigma)\nabla_j\psi\|^2
\ge\frac{4m}{1+t}\|\psi\|^2
}
\tag{1}
$$

at $n_0$. Thus their ordinary angular kinetic density is bounded below by $4m h^2/[x^2(1+t)]$ times the section norm squared. At $x=3$, this coefficient divided by $h$ tends to $1/[4(1+t)]>0$. The estimate holds for every residual occupation, including the stabilizer-invariant fibers of [the invariant construction](core-stabilizer-endpoint.md).

The exact quadratic expression behind (1) retains its dependence on the residual fermions. The same forced derivative gives an explicit normal supercharge term of order $hm=O(1)$, in the same active one-particle sector as the potential charge. The positive ordinary kinetic density therefore does not by itself imply a lower bound for the full supersymmetric operator.

These are forty-sixth-batch direct derivations, pending independent review. The calculation is pointwise along an actual coordinate chart. An integrated endpoint approximation for a true packet is not asserted.

## Actual centralizer chart

Use the trace-orthonormal color convention and

$$
v(Y)=\frac12\sum_{i<j}\|[Y_i,Y_j]_{\mathfrak g}\|_{\rm HS}^2,
\qquad V=s^2v.
$$

The common centralizer of the nine matrices in $n_0$ is

$$
\mathfrak h=
\left\{\bigoplus_{a=1}^{4}I_2\otimes Z_a:
Z_a=Z_a^*,\ \sum_a\operatorname{Tr}Z_a=0\right\}.
\tag{2}
$$

Every $Z=(Z_1,\ldots,Z_9)\in\mathfrak h^9$ is orthogonal to $n_0$. Moreover $[n_{0,i},Z_j]_{\mathfrak g}=0$ for all $i,j$. The Pauli-traceless part containing $[n_{0,i},n_{0,j}]_{\mathfrak g}$ is orthogonal to $\mathfrak h$, which contains $[Z_i,Z_j]_{\mathfrak g}$. Consequently the actual unit-sphere chart

$$
n(Z)=\frac{n_0+Z}{\sqrt{1+|Z|^2}}
$$

satisfies the exact identity

$$
\boxed{
V(n(Z))=\frac{V_0+s^2v(Z)}{(1+|Z|^2)^2},
\qquad V_0=V(n_0).
}
\tag{3}
$$

In particular,

$$
\operatorname{Hess}_{S}V(n_0)[Z,Z]
=-4V_0|Z|^2
\qquad(Z\in\mathfrak h^9).
\tag{4}
$$

These directions are orthogonal to every infinitesimal gauge orbit vector: invariance of the trace pairing gives $\sum_i\langle Z_i,[T,n_{0,i}]_{\mathfrak g}\rangle=0$. The negative Hessian is therefore not a gauge direction. The configuration need not be critical in its other angular directions.

Choose orthonormal linear coordinates $z_1,\ldots,z_m$ on $\mathfrak h^9$. The induced metric, volume density, and intrinsic scalar Laplacian on this great-sphere chart are

$$
\begin{gathered}
g_{ab}=\frac{\delta_{ab}}{1+|z|^2}
-\frac{z_a z_b}{(1+|z|^2)^2},\qquad
\sqrt{\det g}=(1+|z|^2)^{-(m+1)/2},\\
\Delta_g=(1+|z|^2)
\left(\Delta_z+(z\cdot\nabla_z)^2+z\cdot\nabla_z\right).
\end{gathered}
\tag{5}
$$

At $z=0$ these are actual orthonormal angular directions and their Christoffel symbols vanish. Equation (5) identifies their induced kinetic metric; it is not an assertion that restricting the full physical Laplacian to this slice gives an autonomous operator.

The one-particle Yukawa matrix has the equally direct restriction

$$
A(n(Z))=\frac{A_0+A_Z}{\sqrt{1+|Z|^2}},
\qquad
A_Z=\sum_i\operatorname{ad}_{Z_i}\otimes\gamma^i.
\tag{6}
$$

On the original residual zero-mode space $\mathfrak h\otimes\mathbb R^{16}$, $A_0=0$ and $A_Z$ is the Yukawa matrix of the centralizer itself. Thus general centralizer variations lift those zero modes linearly. If each $Z_i$ lies in the three-dimensional center of $\mathfrak h$, then $A_Z$ still vanishes on this entire coefficient space and $v(Z)=0$. Those twenty-seven bosonic directions preserve the centralizer zero modes, but (1) concerns all $m$ directions at the original configuration.

## Endpoint derivative

Use the actual real coefficient maps

$$
E^TE=F^TF=I_{16},\qquad
F=B/\nu,\qquad \nu=\sqrt{2V},\qquad
M=E^TF,\qquad M^T=-M.
$$

For this noncritical configuration, $\|M\|=t<1$ and the active space $W=\operatorname{Ran}E+\operatorname{Ran}F$ has dimension thirty-two. The endpoint projection $P_\sigma$, $\sigma=\pm1$, is characterized by

$$
-ic(Ee_\alpha)c(Fe_\alpha)\psi=\sigma\psi,
\qquad
a_\alpha\psi=0,\qquad
a_\alpha=c(Ee_\alpha)+i\sigma c(Fe_\alpha).
\tag{7}
$$

Let $Z\in\mathfrak h^9$ be a unit tangent and put

$$
D_Z\xi=\left(\sum_i Z_i^a\gamma^i\xi\right)_a.
$$

The chart (3) gives, at $Z=0$,

$$
\partial_ZE=D_Z,\qquad
\partial_ZF=0,\qquad
D_Z^TD_Z=I_{16},\qquad
D_Z^TE=D_Z^TF=0.
\tag{8}
$$

Here $\partial_ZB=0$ follows from the vanishing mixed brackets, and $\partial_Z\nu=0$ follows from (3). Thus $\partial_ZM=0$ as well. This is the first-order information needed for the endpoint derivative; finite centralizer displacements need not keep $F$ fixed.

The annihilators obey

$$
\{a_\alpha,a_\beta^*\}=4(H_\sigma)_{\alpha\beta},
\qquad H_\sigma=I-i\sigma M>0.
\tag{9}
$$

Differentiate $a_\alpha\psi=0$. Since $c(D_Ze_\gamma)$ anticommutes with every active annihilator and creation operator, the uniquely forced component outside the endpoint is

$$
\boxed{
(1-P_\sigma)\partial_Z\psi
=-\frac14\sum_{\beta,\gamma}
a_\beta^*(H_\sigma^{-1})_{\beta\gamma}
c(D_Ze_\gamma)\psi.
}
\tag{10}
$$

Indeed applying $a_\alpha$ to the right side gives $-c(D_Ze_\alpha)\psi$. Any difference between two such solutions is killed by all $a_\alpha$ and hence lies in $\operatorname{Ran}P_\sigma$. Formula (10) also shows that the forced component has exactly one active excitation.

Its exact squared norm is the residual quadratic form

$$
\begin{aligned}
\|(1-P_\sigma)\partial_Z\psi\|^2
&=\frac14\sum_{\gamma,\gamma'}
(H_\sigma^{-1})_{\gamma\gamma'}
\langle\psi,c(D_Ze_\gamma)c(D_Ze_{\gamma'})\psi\rangle\\
&=\left\langle\psi,
\left[
\frac14\operatorname{Tr}(I+M^2)^{-1}
-\sigma\mathcal J_{D_Z}\!\left(M(I+M^2)^{-1}\right)
\right]\psi\right\rangle,
\end{aligned}
\tag{11}
$$

where $\mathcal J_D(K)=-\frac i4\sum_{\alpha,\beta}K_{\alpha\beta}c(De_\alpha)c(De_\beta)$. The second term is generally nonzero and depends on residual occupation. Since the eigenvalues of $H_\sigma^{-1}$ lie in $[(1+t)^{-1},(1-t)^{-1}]$ and $\sum_\alpha\|c(D_Ze_\alpha)\psi\|^2=16\|\psi\|^2$, (11) gives

$$
\frac4{1+t}\|\psi\|^2
\le\|(1-P_\sigma)\partial_Z\psi\|^2
\le\frac4{1-t}\|\psi\|^2.
\tag{12}
$$

Summing the lower bound over an orthonormal basis of $\mathfrak h^9$ proves (1). No choice of derivative inside the endpoint, phase convention, or residual occupation can cancel the displayed orthogonal derivative.

## Normal supercharge source

Let $\{T_a\}_{a=1}^{r}$ be an orthonormal basis of $\mathfrak h$, and index the centralizer tangent basis by $j=(i,a)$, $1\le i\le9$. Write

$$
D_j e_\alpha=T_a\otimes\gamma^i e_\alpha,\qquad
c_{j,\alpha}=c(D_je_\alpha),\qquad
\mathcal B_{\alpha\gamma}=\sum_{j=1}^{m}c_{j,\alpha}c_{j,\gamma}.
\tag{13}
$$

The actual Cartesian charge is $Q_\alpha=-ih\sum_\ell c(E_\ell e_\alpha)\partial_{y_\ell}+c(B(y)e_\alpha)$ in [the charge convention](core-force-packet.md#actual-cartesian-charge). At radius $x$, its centralizer angular derivative part is therefore

$$
Q_\alpha^{\mathfrak h}
=-\frac{ih}{x}\sum_{j=1}^{m}c_{j,\alpha}\nabla_j.
$$

Each $c_{j,\alpha}$ preserves the active endpoint. Thus the derivative of $\psi$ inside that endpoint contributes nothing after projection onto its orthogonal complement. Inserting (10) and anticommuting past $a_\beta^*$ gives the exact normal source

$$
\boxed{
(1-P_\sigma)Q_\alpha^{\mathfrak h}\psi
=-\frac{ih}{4x}\sum_{\beta,\gamma}
a_\beta^*(H_\sigma^{-1})_{\beta\gamma}
\mathcal B_{\alpha\gamma}\psi.
}
\tag{14}
$$

The residual fermion matrix remains explicit. Its diagonal is $\mathcal B_{\alpha\alpha}=mI$, and its off-diagonal part is quadratic in the centralizer Clifford generators. As a matrix on $\mathbb C^{16}$ tensored with the residual module it is positive, with $\operatorname{Tr}_{16}\mathcal B=16mI$ and $\|\mathcal B\|\le16m$. For the norm bound, each summand is the Gram matrix of the Clifford row $(c_{j,\gamma})_\gamma$, whose row norm squared is sixteen. In particular the natural coefficient of (14) is $hm$, which tends to $9/16$; the term need not be small.

The potential charge belongs to the same one-excitation sector:

$$
x^2c(Be_\alpha)\psi
=\frac{i\sigma x^2\nu}{2}a_\alpha^*\psi.
$$

Consequently their combined component is

$$
\boxed{
(1-P_\sigma)
\left(Q_\alpha^{\mathfrak h}+x^2c(Be_\alpha)\right)\psi
=\frac i2\sum_\beta a_\beta^*
\left[
\sigma x^2\nu\,\delta_{\beta\alpha}
-\frac h{2x}\sum_\gamma
(H_\sigma^{-1})_{\beta\gamma}\mathcal B_{\alpha\gamma}
\right]\psi.
}
\tag{15}
$$

The radial derivative and the other angular derivatives of the actual charge remain to be included. Equation (15) identifies the coupled residual operator they would have to cancel; neither the scalar part $mI$ nor the residual quadratic part of $\mathcal B$ may be dropped.

## Scope

The centralizer scalar potential decreases quadratically on the angular sphere, while the exact endpoint subbundle has an unavoidable normal derivative of order one in each of order $N^2$ directions. These are compatible facts: the full operator contains the Yukawa term and the coupled first-order charge, not just a positive scalar angular Laplacian.

The derivation supplies an actual coordinate Hessian, an exact occupation-dependent normal connection, and its off-endpoint supercharge source. It does not establish that a true compact packet is close to an exact endpoint section in a derivative norm, nor that the remaining charge terms cannot cancel (15). Those are the additional differential statements needed before using this calculation for a physical channel count or a spectral exclusion.

The forty-seventh-batch [residual charge spectrum](core-normal-charge-spectrum.md) retains the residual Clifford matrix and its collective Casimir operators, then removes the entire space of common radial and potential sources by exact orthogonal projection. At the same actual configuration and $x=3$, the remaining normal source has squared norm at least $[6t/(1+t)]h-Ch^2$ times the endpoint section norm squared, uniformly over the complete residual space. Thus radial and potential terms alone cannot remove this order-$h$ source. Compensation by the other angular derivatives, and transfer from an exact differentiable endpoint section to a true spectral packet, remain unresolved.
