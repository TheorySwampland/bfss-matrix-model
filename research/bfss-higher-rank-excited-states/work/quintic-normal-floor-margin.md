# Quintic normal floor margin

Date: 2026-10-20. Batch: 071. Status: a wider explicit flat profile for the rank-three degree-four current, retaining \(c_4\ge11\). The batch-070 profile and certificate remain unchanged. The [ENTRY](../ENTRY.md) was read fully. This calculation uses the saved 399-term identity from [degree-four scalar margin](degree-four-scalar-margin.md); it does not repeat its symbolic derivation.

The normal slope \(b=H'\) now has a quintic inner power. The current potential remains homogeneous of degree four. The new [incompatible-tree bound](quintic-floor-incompatible-tree-bound.md) retains the complete three-tree weight and gives global potential derivative constants.

## Profile and convexity

Use the same explicit symmetric bump-integral switches \(\theta,\chi\) as in the [earlier scalar certificate](degree-four-scalar-margin.md), with
\(\|\theta'\|\le5\), \(\|\theta''\|\le80\), and \(\|\theta'''\|\le2060\). Choose

$$
\ell=8,\qquad
\delta=10^{-4},\qquad
a=\delta e^{-8},\qquad
\beta=10^{16}e^{16},\qquad
\eta=10^{-11}e^{-8},\qquad
B:=\beta\eta^2=10^{-6}.
\tag{1}
$$

Define the untrimmed profile by

$$
m(t)=1+4\chi\!\left(\frac{\log(t/a)}{\ell}\right),\qquad
b(t)=\delta\exp\!\left[-\int_t^\delta m(v)\frac{dv}{v}\right],\qquad
H_{\mathrm{old}}(t)=\frac{\delta^2}{2}-\int_t^\delta b(v)\,dv.
\tag{2}
$$

Set \(b=t\) and \(H_{\mathrm{old}}=t^2/2\) beyond \(\delta\). Symmetry gives \(\int_0^1\chi=1/2\), so below \(a\) one has exactly \(b=\beta t^5\) with the value in (1). Moreover \(\beta a^4=e^{-16}<1\), \(2\eta/a=2\cdot10^{-7}<1\), and
\(t^2/2\le H_{\mathrm{old}}\le\delta^2/2\).

For the flat start define

$$
H_6(z)=\frac{2^6}{6}-\int_z^2v^5\theta(v)\,dv
\quad(z\le2),\qquad
H_6(z)=z^6/6\quad(z\ge2),
\qquad
H(t)=H_{\mathrm{old}}(0)+\beta\eta^6H_6(t/\eta)
\quad(t<2\eta).
\tag{3}
$$

Elsewhere let \(H=H_{\mathrm{old}}\). The switch is flat at its endpoints, so all derivatives match at \(2\eta\). The function \(H_6\) is constant below one, has derivative \(z^5\theta(z)\), and satisfies \(H_6\ge z^6/6\). Hence \(H\) is exactly constant below \(\eta\), while

$$
\frac{t^2}{2}\le H\le\frac{\delta^2}{2},\qquad
0\le H'=b\le t,\qquad b'\ge b/t.
\tag{4}
$$

The lower bound follows from \(H\ge H_{\mathrm{old}}\); the upper bound follows from monotonicity and matching. For \(g(t)=\sqrt{2H(t)}\), these inequalities give
\(g''=(2Hb'-b^2)/g^3\ge0\),
\(g-tg'=(2H-tb)/g\ge0\), and \(g'\ge0\).
Thus \(\mathsf G(r,s)=r g(s/r)\) is convex and nondecreasing in the two vector norms. Composing the old isotropic quartic with this floor gives the required convex potential
\(\Phi_4=r^4(1+2H(s/r))^2/4\).
It has an exact inner plateau and agrees with \((r^2+s^2)^2/4\) beyond the outer tube. This proves convexity for the new profile directly.

## Compatible coefficient enclosure

Retain \(A=1+2H\), \(\sigma=b/t\), \(X=b'-b/t\), \(Y=DX\), \(Z=D^2X\), and \(D=t\partial_t\). The exact identity (5) of the [earlier scalar note](degree-four-scalar-margin.md) remains unchanged:

$$
\mathcal R_{W_c}[U]/h
=A^2Q_3(u)+AI[H]
+\frac{P(t,H,\sigma,X,Y,Z,u)}{4A^2(1+t^2)^2},
\qquad
I[H]=\frac{45\sigma/4+Y/2-Z/4}{t^2}.
\tag{5}
$$

Only the admissible jet bounds change. On the untrimmed ramp,
\(1\le m\le5\), \(Dm\le0\), \(|Dm|\le5/2\), and \(|D^2m|\le5\).
Writing \(k=m-1\in[0,4]\), one obtains

$$
|X|\le4\sigma,\qquad |Y|\le19\sigma,\qquad |Z|\le99\sigma,
\qquad
\frac{t^2I[H]}{\sigma}
=\frac{45}{4}+\frac{k^2}{2}-\frac{k^3}{4}
+\left(\frac12-\frac{3k}{4}\right)Dm-\frac14D^2m
\ge2.
\tag{6}
$$

For \(k\le2/3\), the polynomial part is at least \(45/4\), and the two derivative costs total at most \(5/2\). For \(k\ge2/3\), the \(Dm\) term is nonnegative; the polynomial part is at least its endpoint value \(13/4\), and the last cost is at most \(5/4\). This proves the displayed lower bound without assuming the derivative terms have independent favorable signs.

The new exact coefficient sum of the saved polynomial gives

$$
\left|\frac{P}{4A^2(1+t^2)^2}\right|
\le\frac{161373}{2}\sigma+\frac{37179}{4}t^2.
\tag{7}
$$

Since \((161373/2)\delta^2<2\), the retained positive normal term absorbs the \(\sigma\) term. The compatible ramp loss from \(45/4\) is at most \((37179/4)\delta^2\).

On the flat start put \(\nu=\beta t^4\). Direct differentiation gives
\(|X|\le14\nu\), \(|Y|\le426\nu\), \(|Z|\le21954\nu\), and
\(\sigma\le\nu\le4Bt^2\le4B\delta^2\).
The exact normal expression is

$$
I[H]=\beta t^2
\left(\frac{13}{4}\theta-\frac{43}{4}z\theta'
-\frac{13}{4}z^2\theta''-\frac14z^3\theta'''\right)
\ge-21070B,\qquad z=t/\eta.
\tag{8}
$$

The saved polynomial now yields

$$
\left|\frac{P}{4A^2(1+t^2)^2}\right|
\le\frac{5061711}{2}\nu+\frac{37179}{4}t^2.
\tag{9}
$$

Using \(A\le2\), the compatible flat-start loss is therefore bounded by

$$
\epsilon_c
=42140B+\frac{37179}{4}\delta^2
+4\frac{5061711}{2}B\delta^2
=\frac{2111652436711}{50000000000000}.
\tag{10}
$$

This is also an upper bound for the ramp loss. All coefficient sums use exact rational arithmetic, with every numerator monomial retained.

## Full margin and derivative

The [new incompatible-tree estimate](quintic-floor-incompatible-tree-bound.md) gives the uniform coefficient \(4\cdot10^8\). The compatible fraction is still at least \(1-6\delta^{9/2}\). Consequently the total loss from \(45/4\) is bounded by

$$
\epsilon_c+\frac{135}{2}\delta^{9/2}
+4\cdot10^8\left(\delta^{5/2}+\delta^{9/2}
+B\delta^{9/2}\right)
=\frac{32893219653688187}{400000000000000000}
<\frac14.
\tag{11}
$$

Thus the complete three-tree current again has \(c_4\ge11\), including all endpoint limits. The normalized mass argument of [physical core current](degree-four-physical-core-current.md), equations (20)–(22), still gives \(\gamma=11/4\). The physical error and onset budgets must be evaluated for this new profile; their values are not inherited from the old profile.

For the subsequent source estimate, the incompatible-tree note also supplies

$$
\|D^2U_L\|\le45h_L\rho^2,\qquad
\|D^3U_L\|\le400\sqrt{K_0}\,h_L\rho,\qquad
K_0=\delta^{-2}e^8=10^8e^8.
\tag{12}
$$

The third-derivative bound has no inverse flat width. Its proof retains the factor \(\sigma\) in each normal derivative and uses \(\sigma/t\le\sqrt{K_0}\). These are potential bounds; the current energy still uses the exact derivative \(\nabla-\nabla\log W\).

The [new coefficient script](quintic_floor_coefficient_bound.py) reads the frozen polynomial and records its checksum, the updated rational sums, and (11) in [the new JSON record](quintic-floor-coefficient-bound.json). No symbolic current derivation or old-profile certificate was rerun.
