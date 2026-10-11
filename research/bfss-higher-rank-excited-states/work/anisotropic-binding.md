# Anisotropic binding

Date: 2026-10-12. The unit [ENTRY.md](../ENTRY.md) and [STATUS.md](../STATUS.md) were read in full. This exploration minimizes the classical SU(2)+1 breakup energy over angular redistribution, then compares it with two justified SU(3) families. All Hamiltonians use [the problem's normalization](../input/69-bfss-higher-rank-excited-states.md). These are new analytic deductions, not independently reviewed quantum spectral results.

## Result

Let the full spatial angular-momentum two-form have nonnegative skew singular values $a\ge b\ge c\ge d\ge0$. Its exact classical SU(2)+1 breakup infimum is

$$
\tau^{\mathrm{cl}}_{2+1}(a,b,c,d)=F(b,c,d),
\qquad
F(l_1,l_2,l_3)
=\inf_{q_i>0}\left[\sum_{i=1}^3\frac{l_i^2}{2q_i}+\sum_{i<j}q_iq_j\right].
$$

Here $F$ is the global classical SU(2) minimum with Gauss law, not merely the value of a rotating ansatz. The full proof is in [SU(2) classical minimum](su2-classical-minimum.md).

Two analytic obstructions follow.

* For three positive weights, every configuration inside the principal SU(2) subalgebra of SU(3) has energy at least $3/2^{4/3}\simeq1.19055$ times the lowest classical breakup value $F(b,c,0)$. The constant is sharp and is attained by equal weights. Anisotropy makes this comparison worse.
* A four-color family built from two mixed root generators and an arbitrary orthonormal Cartan pair interpolates between the reducible SU(2)$\oplus$U(1) channel and the principal SU(2) triple with a fourth Cartan direction. After minimizing all radii, the mixing angle, the Cartan orientation, and all assignments of the four angular weights, its infimum is exactly $F(b,c,d)$. Every interior mixing angle costs strictly more when this threshold is positive.

Thus neither family supplies a favorable leading semiclassical coefficient. The second obstruction covers continuous changes of color shape and arbitrary angular anisotropy; it is not a global SU(3) inequality. No new BFSS eigenvalue is established.

## Classical threshold

The angular two-form of a separated SU(2)+1 channel is $L=L_{\mathrm{int}}+r\wedge p$. The orbital summand is simple. Applying the Hermitian eigenvalue inequality to $iL$ gives

$$
\mu_i\ge\lambda_{i+1}\qquad(i=1,2,3),
$$

where $(\mu_1,\mu_2,\mu_3)$ are the internal skew singular values and $\lambda=(a,b,c,d)$ are the total values. Coordinatewise monotonicity of $F$ proves the lower bound $F(\mu)\ge F(b,c,d)$. It is attained as an infimum by carrying $a$ orbitally in one plane at separation $R\to\infty$, and realizing $(b,c,d)$ internally in three orthogonal planes. This construction needs only eight of the nine spatial directions. It includes arbitrary nonorthogonal angular redistribution in the lower bound; an orthogonal allocation subsequently attains it.

In particular, for $\lambda=(J,J,J,0)$ the channel minimum is

$$
F(J,J,0)=\frac3{2^{2/3}}J^{4/3}.
$$

Selecting an internal state with three comparable large angular labels and a low relative orbital degree overlooks this lower channel. Relative orbital angular momentum of size $J$ has energy tending to zero at fixed $J$ as the separation tends to infinity. It must be included when minimizing the threshold, even if it is costly for a compact molecular trial.

These are fixed full-angular-spectrum statements. Fixing only four commuting Cartan components would allow additional angular redistribution and does not impose the same constraint. The fermionic angular contribution and quantum highest-weight projection are separate issues.

The companion [semiclassical lower bound](su2-semiclassical-lower.md) and [exact-sector trial construction](su2-semiclassical-trial.md), completed in the same batch, now derive the matching quantum statement for ordinary SU(3) sectors:

$$
\frac{\lambda^{(k)}}k\longrightarrow\Lambda,
\quad\Lambda_3>0
\quad\Longrightarrow\quad
\lim_{k\to\infty}
\frac{\inf\sigma_{\mathrm{ess}}(h_{3,\lambda^{(k)}})}{k^{4/3}}
=F(\Lambda_2,\Lambda_3,\Lambda_4).
$$

That new derivation remains pending independent review. It identifies the correct ordinary-sector quantum comparator for the classical trials here; it supplies no subthreshold SU(3) vector and does not assert the same upper bound with an additional prescribed superspin or color-conjugation sign.

## Principal embedding

In an orthonormal basis of the principal SU(2) subalgebra of SU(3), the squared commutator coefficient is $1/2$, compared with $2$ for the normalized SU(2) block. The scalar potential therefore has coefficient $1/4$ in front of $\sum_{i<j}q_iq_j$. The exact SU(2) kinetic bound and a change of radius give

$$
E_{\mathrm{pr}}(a,b,c)=4^{-1/3}F(a,b,c).
$$

This is the minimum over all coordinate and momentum configurations confined to that subalgebra and satisfying Gauss law. The paired rotator attains it. The reducible embedding instead has minimum $F(a,b,c)$ and already obeys $F(a,b,c)\ge F(b,c,0)$ by monotonicity.

For $a\ge b\ge c>0$, monotonicity in $a$ reduces the principal comparison to $a=b$. Scale $b$ to one and write $t=c/b\in(0,1]$. At the minimum for $F(1,1,t)$ the first two radii agree. Eliminating the third radius leaves

$$
F(1,1,t)=\inf_{v>0}\left[v^{-1}+v^2+2t\sqrt v\right]
=3z^{1/3}(z+t),
\qquad
z=\frac{\sqrt{t^2+8}-t}{4}.
$$

Here $z=v^{3/2}$ and $2z^2+tz=1$. Since $F(1,t,0)=3(t/2)^{2/3}$, the energy ratio is bounded below by

$$
R(t)=\frac{F(1,1,t)}{3t^{2/3}}.
$$

The envelope formula gives $\partial_tF(1,1,t)=2z^{1/3}$, and therefore

$$
\frac{d\log R}{d\log t}
=-\frac{2z}{3(z+t)}<0.
$$

The minimum occurs at $t=1$, proving the sharp estimate

$$
\boxed{
\frac{E_{\mathrm{pr}}(a,b,c)}{F(b,c,0)}
\ge\frac3{2^{4/3}}>1.
}
$$

Equality requires $a=b=c$. If $c=0$, the breakup infimum is zero, so this case cannot provide positive subthreshold binding either.

## Four-color family

For matrix units $E_{ij}$, use normalized Hermitian root generators

$$
S_{ij}=\frac{E_{ij}+E_{ji}}{\sqrt2},
\qquad
A_{ij}=\frac{-i(E_{ij}-E_{ji})}{\sqrt2}.
$$

Choose $0\le\theta\le\pi/2$ and the orthonormal pair

$$
T_1=\cos\theta\,S_{12}+\sin\theta\,S_{23},
\qquad
T_2=\cos\theta\,A_{12}+\sin\theta\,A_{23}.
$$

Complete it by any trace-orthonormal pair $D_0,D_3$ in the diagonal traceless Cartan subalgebra. Enumerate these four color directions as $B_i$, $i=1,\ldots,4$, and take the paired coordinate and momentum configuration

$$
X_{2i-1}=\sqrt{q_i}B_i,
\quad X_{2i}=0,
\quad P_{2i-1}=0,
\quad P_{2i}=\frac{l_i}{\sqrt{q_i}}B_i,
\qquad q_i>0.
$$

Gauss law holds termwise, and trace orthogonality makes the four skew singular values of the angular two-form exactly the assigned $l_i$. The ninth spatial coordinate is zero. All four radii and all assignments of $(a,b,c,d)$ to these planes are allowed. Below, the root squared radii are labeled $q_1,q_2$ and the two Cartan squared radii are labeled $q_0,q_3$ according to their color directions.

Set

$$
u=\cos^2\theta,
\qquad K=1-3u(1-u)\in[1/4,1],
\qquad s=\sqrt K\in[1/2,1].
$$

Direct matrix multiplication gives

$$
\|[T_1,T_2]\|_{\mathrm{HS}}^2=2K.
$$

For a normalized diagonal matrix $D=\operatorname{diag}(d_1,d_2,d_3)$, each of $T_1,T_2$ has squared commutator norm

$$
k(D)=u(d_1-d_2)^2+(1-u)(d_2-d_3)^2.
$$

On the two-dimensional Cartan plane this quadratic form has trace two and determinant $3u(1-u)$, hence eigenvalues

$$
k_-=1-s,\qquad k_+=1+s.
$$

The Cartan directions commute with each other. If their squared norms are $q_0,q_3$ and commutator coefficients are $k_0,k_3$, the potential is

$$
V=Kq_1q_2+\frac12(q_1+q_2)(k_0q_0+k_3q_3),
\qquad k_0+k_3=2.
$$

### Cartan orientation

For fixed root radii $q_1,q_2$ and Cartan angular weights $l_0,l_3$, minimization in the two Cartan radii gives

$$
\bigl(l_0\sqrt{k_0}+l_3\sqrt{2-k_0}\bigr)\sqrt{q_1+q_2}.
$$

This is concave as a function of $k_0\in[k_-,k_+]$. Its minimum occurs at an endpoint. Thus no intermediate orientation improves on the eigenbasis of $k$, and the larger Cartan angular weight can be assigned to the softer eigenvector $D_-$.

### Angular assignment

The full minimum over all weight assignments can be taken with the largest weight $a$ on $D_-$. The following exchange argument establishes this without assuming it.

For any fixed four radii, the kinetic sum $\sum_i l_i^2/(2q_i)$ is minimized by assigning larger angular weights to larger radii. Keep each resulting radius-weight pair together. If a root radius $A$ exceeds the soft Cartan radius $B$, exchange these two pairs. With the other root radius $C$ and hard Cartan radius $D$, the potential change is

$$
\Delta V=(A-B)\left[\left(\frac{k_-}{2}-K\right)C-\frac{k_+}{2}D\right]\le0,
$$

because $k_-/2\le K$ for $s\ge1/2$. Exchanging a larger hard Cartan radius $A$ with a soft radius $B$ similarly changes the potential by

$$
\Delta V=(A-B)\frac{k_--k_+}{2}(q_1+q_2)\le0.
$$

In either exchange the kinetic energy stays fixed. Moving a largest radius-weight pair to the soft direction therefore cannot raise the energy. Consequently it suffices to place $a$ there and consider any remaining assignment $(x,y,z)$ of $(b,c,d)$, where $x,y$ occupy the roots and $z$ the hard Cartan direction.

### Reduced energy

Eliminating the Cartan radii gives

$$
\begin{aligned}
E_K(a;x,y,z)
&=\inf_{q_1,q_2>0}
\left[\frac{x^2}{2q_1}+\frac{y^2}{2q_2}+Kq_1q_2+D(K)\sqrt{q_1+q_2}\right],\\
D(K)&=a\sqrt{1-\sqrt K}+z\sqrt{1+\sqrt K}.
\end{aligned}
$$

A radius rescaling expresses the same answer through the exact SU(2) function:

$$
E_K(a;x,y,z)
=K^{1/3}F\left(x,y,\frac{D(K)}{\sqrt{2K}}\right).
$$

At the two endpoints,

$$
E_1=F(x,y,z)=F(b,c,d),
\qquad
E_{1/4}=4^{-1/3}F(x,y,a+\sqrt3z).
$$

The first endpoint is the reducible block plus its commuting U(1) direction; storing a nonzero $a$ there requires its radius to diverge to attain the infimum. The second endpoint consists of the principal SU(2) directions and their orthogonal Cartan direction.

## Endpoint reduction

Define

$$
G(K,D)=\inf_{q_1,q_2>0}
\left[\frac{x^2}{2q_1}+\frac{y^2}{2q_2}+Kq_1q_2+D\sqrt{q_1+q_2}\right].
$$

This is jointly concave in $(K,D)$, as an infimum of affine functions, and is nondecreasing in $D$. Set $\eta=4(1-K)/3\in[0,1]$. The function $\sqrt{1+\sqrt K}$ is concave in $K$. For the other term, the elementary inequality

$$
\sqrt{1-s}\ge\frac{2\sqrt2}{3}(1-s^2),\qquad \frac12\le s\le1,
$$

follows by squaring and using $(1+s)^2(1-s)\le9/8$; the latter decreases on this interval. Hence each contribution to $D(K)$ lies above its chord between $K=1/4$ and $K=1$, and

$$
D(K)\ge\eta D(1/4)+(1-\eta)D(1).
$$

Monotonicity and joint concavity of $G$ now give

$$
\boxed{
E_K\ge\eta E_{1/4}+(1-\eta)E_1.
}
$$

It remains to prove the endpoint comparison

$$
F(x,y,a+\sqrt3z)\ge2^{2/3}F(x,y,z)
\quad\text{when}\quad a\ge\max(x,y,z).
$$

The next section proves it for every nonnegative triple. Together with the chord bound this rules out binding throughout the four-color family.

## Endpoint inequality

Three elementary bounds on $F$ will be used. The first and third are proved in [SU(2) classical minimum](su2-classical-minimum.md):

$$
F(L,r,t)\ge3\left[\frac{L(r+t)}2\right]^{2/3},
\tag{1}
$$

$$
F(M,r,t)\le\frac94[M(r+t)]^{2/3}
\qquad(M\ge r,t),
\tag{2}
$$

$$
F(1,t,w)\le3(t/2)^{2/3}
 +\frac{2^{1/3}\sqrt{1+t^2}}{t^{1/3}}w
\qquad(t>0,\ w\ge0).
\tag{3}
$$

Bound (3) is the tangent bound from separate concavity in the third weight and the exact one-sided derivative at zero. To prove (2), Schur-concavity gives $F(M,r,t)\le F(M,B/2,B/2)$ for $B=r+t$. Put $v=B/(2M)\le1$. Direct radius minimization yields

$$
F(1,v,v)=3w^{1/3}(1+w),
\qquad
w=\frac{\sqrt{1+8v^2}-1}{4}\in[0,1/2].
$$

The ratio

$$
\frac{F(1,v,v)}{(2v)^{2/3}}
=\frac3{2^{2/3}}\frac{1+w}{(1+2w)^{1/3}}
$$

is increasing in $w$ and equals $9/4$ at $w=1/2$. Homogeneity proves (2). A zero denominator is handled by continuity.

Assume $x\ge y$ by symmetry, and write $L=a+\sqrt3z$.

### Case $z\ge y$

Take $M=\max(x,z)$ and let $B$ be the sum of the other two weights in $(x,y,z)$. Bounds (1) and (2) prove the endpoint inequality whenever

$$
\frac{L(x+y)}{MB}\ge\frac{3\sqrt3}{2}.
$$

If $z\ge x$, the left side is at least $1+\sqrt3>3\sqrt3/2$. If $y\le z\le x$, scale $x=1$. Because $(1+y)/(z+y)$ is nonincreasing in $y$ for $z\le1$,

$$
\begin{aligned}
\frac{L(x+y)}{MB}
&\ge\frac{(1+\sqrt3z)(1+y)}{z+y}\\
&\ge\frac{(1+\sqrt3z)(1+z)}{2z}\\
&\ge\frac{1+\sqrt3}{2}+3^{1/4}
>\frac{3\sqrt3}{2}.
\end{aligned}
$$

The penultimate step is the arithmetic-geometric mean inequality for $1/(2z)+(\sqrt3/2)z$. Cases with zero threshold are immediate. The final endpoint comparison is strict whenever the threshold is positive.

### Case $z\le y$

Scale $x=1$, write $y=t\in(0,1]$, and write $z=w\in[0,t]$. Since $a\ge1$, bounds (1) and (3) reduce the desired comparison to

$$
\left[\frac{(1+\sqrt3w)(1+t)}2\right]^{2/3}
\ge t^{2/3}+\frac23w\frac{\sqrt{1+t^2}}{t^{1/3}}.
\tag{4}
$$

The difference between the left and right sides is concave in $w$, so it suffices to check $w=0$ and $w=t$. At zero, (4) is $(1+t)/2\ge t$. At $w=t$, divide by $t^{2/3}$ and set

$$
B(t)=\frac{(1+\sqrt3t)(1+t)}{2t}
=\frac1{2t}+\frac{1+\sqrt3}{2}+\frac{\sqrt3}{2}t.
$$

Convexity gives the tangent lower bound

$$
B(t)\ge A_0+B_0t,
\qquad A_0=\frac{3+\sqrt3}{2},
\qquad B_0=\frac{\sqrt3-1}{2}.
$$

The function

$$
h(t)=(A_0+B_0t)^{2/3}-1-\frac23\sqrt{1+t^2}
$$

is concave on $[0,1]$ and positive at both endpoints. At zero this is $A_0^{2/3}>5/3$. At one it is

$$
(1+\sqrt3)^{2/3}>1+\frac{2\sqrt2}{3}.
$$

For an exact check of the last inequality, cubing reduces it to $9+54\sqrt3>70\sqrt2$, and squaring reduces that to $972\sqrt3>971$. Therefore $h(t)>0$, which proves the $w=t$ endpoint and then (4).

If $w=0$ and $t=1$, the auxiliary inequality (4) is an equality, but bound (1) is strict because the discarded transverse product is positive at the attained minimizer. In all other positive-threshold cases above there is already a strict inequality. Thus

$$
\boxed{
4^{-1/3}F(x,y,a+\sqrt3z)>F(x,y,z)
\quad\text{if}\quad F(x,y,z)>0.
}
$$

For a zero threshold the non-strict comparison follows from nonnegativity. This completes the endpoint proof.

## Consequence

For every assignment of the ordered angular spectrum to the four-color family, every radius choice, and every Cartan orientation,

$$
E\ge F(b,c,d).
$$

The infimum equals this value because the family contains the exact reducible channel. When $F(b,c,d)>0$, the minimized energy at each $K<1$ satisfies the explicit strict bound

$$
E_K-F(b,c,d)
\ge\frac{4(1-K)}3
\left[4^{-1/3}F(x,y,a+\sqrt3z)-F(b,c,d)\right]>0.
$$

No numerical search was required: radius elimination, rearrangement, and concavity settle this family for every angular ratio. The previous equal-four numerical minima are neither assumptions nor ingredients in the proof.

The obstruction leaves several genuine possibilities outside its scope. General SU(3) configurations need not have paired orthogonal coordinate and momentum planes, and even a paired configuration can use a color four-frame outside this mixed-root-plus-Cartan family. Quantum channel mixing and fermionic corrections can also matter when the leading coefficient approaches the channel value; the present result has no uniform positive gap as $K\to1$. A lower classical coefficient in another family, if found, would still require an actual symmetry-projected semiclassical variational construction. The matching essential-threshold coefficient is now derived for ordinary sectors in the companion notes linked above.

The useful new input for that program is the exact classical threshold and its dependence on all three remaining weights. The failed low-orbital three-row proposal and the complete four-color obstruction narrow the constructive search without claiming an absence theorem for excited eigenstates. The original all-rank assertion remains unresolved.
