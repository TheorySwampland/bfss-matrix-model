# Degree-four scalar margin

Date: 2026-10-20. Batch: 070. Status: an explicit rank-three profile and rigorous coefficient enclosure giving scalar current margin \(c_4\ge11\). This evaluates the scalar input in [degree-four physical core current](degree-four-physical-core-current.md), equations (17)–(19). It does not evaluate the physical reconstruction, source, onset or core budgets in that note, and \(11\) must not be substituted for its physical constant \(\gamma\).

The [ENTRY](../ENTRY.md) was read fully. The geometric input is the explicit [normal radius floor](convex-normal-radius-floor.md), equations (5)–(8), used at the sole binary stage of the rank-three construction. The complete bounded current uses the adaptive weight of the [Mellin construction](fixed-rank-mellin-plateau-current.md). The two incompatible trees are retained using the separate [explicit derivative bound](degree-four-incompatible-tree-bound.md).

## Explicit profile

Use the bump-integral switch specified in [positive cluster plateau current](positive-cluster-plateau-current.md), with \(\chi(v)=1-\theta(v+1)\). The conservative derivative bounds
\(\|\theta'\|_\infty\le5\), \(\|\theta''\|_\infty\le80\), \(\|\theta'''\|_\infty\le2060\)
are sufficient. Choose

$$
\ell=64,\qquad
\delta=10^{-12},\qquad
a=\delta e^{-64},\qquad
\beta=10^{36}e^{96},\qquad
\eta=10^{-56}e^{-96},\qquad
B:=\beta\eta=10^{-20}.
\tag{1}
$$

Here \(a\) is a profile transition radius, not an energy-band endpoint. On the untrimmed ramp,

$$
m(t)=1+3\chi\!\left(\frac{\log(t/a)}{\ell}\right),\qquad
b(t)=\delta\exp\!\left[-\int_t^\delta m(v)\frac{dv}{v}\right],\qquad
H(t)=\frac{\delta^2}{2}-\int_t^\delta b(v)\,dv.
\tag{2}
$$

The bump is symmetric, so \(\int_0^1\chi=1/2\). Consequently \(b(t)=\beta t^4\) below \(a\), with exactly the value of \(\beta\) in (1). Below \(2\eta\), use the prescribed flat start \(H(t)=H_{\mathrm{old}}(0)+\beta\eta^5H_5(t/\eta)\), where \(H_5'=z^4\theta(z)\). Equation (1) gives \(2\eta<a\), so both matchings occur in their required regions. The resulting floor has
\(0\le H\le\delta^2/2\), \(0\le b=H'\le t\), and the convexity properties already proved in the floor note.

Let \(D=t\partial_t\). On the slow ramp and its untrimmed inner power segment,
\(1\le m\le4\), \(Dm\le0\),
\(|Dm|\le15/64<1\), and \(|D^2m|\le240/64^2<1\).
Define

$$
A=1+2H,\qquad
\sigma=b/t,\qquad
X=b'-b/t,\qquad Y=DX,\qquad Z=D^2X.
\tag{3}
$$

The slope formulas imply
\(0\le\sigma\le1\),
\(|X|\le3\sigma\),
\(|Y|\le10\sigma\), and
\(|Z|\le37\sigma\).

## Exact compatible expression

In one \(12\mid3\) Jacobi tube use \(r=|y|\), \(s=|x|\), \(t=s/r\). The potential and compatible weight are exactly

$$
\Phi_4=\frac{r^4A^2}{4},\qquad
q=r\sqrt A,\qquad
u=\frac{L}{L+q},\qquad h=u^3,\qquad
W_c=(r^2+s^2)^{-9/4}s^{-9/2}h^{-1/2}.
\tag{4}
$$

All derivatives below are taken at fixed \(L\). After dividing by \(h\) and setting \(r=1\), the exact eighteen-dimensional remainder is

$$
\frac{\mathcal R_{W_c}[\Psi_L(q)]}{h}
=A^2Q_3(u)+A I[H]
+\frac{P(t,H,\sigma,X,Y,Z,u)}
{4A^2(1+t^2)^2},
\qquad
I[H]=\frac{45\sigma/4+Y/2-Z/4}{t^2}.
\tag{5}
$$

Here \(Q_3(u)=12+3u/2-3u^2+3u^3/4\ge45/4\). The polynomial \(P\) has 399 monomials. Its full rational coefficient list is in [the exact record](degree-four-compatible-polynomial.json); [the generating source](degree_four_compatible_polynomial.py) derives (5) from the definition of the remainder, rather than sampling it.

For reproducibility, write \(\mathsf D_r=r\partial_r\), \(\mathsf D_s=r\partial_s\) on dimensionless functions and set \(d=1-t^2\sigma/A\), \(e=t\sigma/A\). The derivative rules used by the source are

$$
\begin{aligned}
\mathsf D_r&=-t\partial_t-t^2\sigma\partial_H-X\partial_\sigma
-Y\partial_X-Z\partial_Y-u(1-u)d\partial_u,\\
\mathsf D_s&=\partial_t+t\sigma\partial_H
+t^{-1}(X\partial_\sigma+Y\partial_X+Z\partial_Y)
-u(1-u)e\partial_u,\\
r^{-3}h^{-1}U_r&=A(A-t^2\sigma),\qquad
r^{-3}h^{-1}U_s=At\sigma.
\end{aligned}
\tag{6}
$$

The logarithmic weight derivatives are

$$
r(\log W_c)_r=-\frac{9}{2(1+t^2)}+\frac32(1-u)d,\qquad
r(\log W_c)_s=-\frac{9t}{2(1+t^2)}-\frac9{2t}
+\frac32(1-u)e.
\tag{7}
$$

Applying the radial Laplacians \(\partial_r^2+8r^{-1}\partial_r\) and \(\partial_s^2+8s^{-1}\partial_s\), together with (6)–(7), proves the polynomial identity (5). The source checks that after subtracting the singular normal term the denominator is exactly the displayed positive denominator. Every numerator monomial without \(\sigma,X,Y,Z\) has a factor \(t^2\). Thus the apparent total-origin and plateau singularities have already been factored before the enclosure.

Taking absolute coefficient sums, using \(0\le H,u,t,\sigma\le1\) and the bounds following (3), gives the exact rational estimate

$$
\left|\frac{P}{4A^2(1+t^2)^2}\right|
\le \frac{110253}{2}\sigma+\frac{37179}{4}t^2
\quad\text{on the slow ramp}.
\tag{8}
$$

This is a polynomial coefficient bound on the whole box, not a floating-point extremum. The critical normal identity gives \(I[H]\ge7\sigma/t^2\). Since \((110253/2)\delta^2<7\), its positive part absorbs the first term in (8). Hence the compatible margin there is at least
\(45/4-(37179/4)\delta^2\).

## Flat start

On \(t\le2\eta\), put \(\nu=\beta t^3\). The explicit switch bounds give

$$
0\le\sigma\le\nu,\qquad
|X|\le13\nu,\qquad
|Y|\le399\nu,\qquad
|Z|\le20717\nu,\qquad
0\le\nu\le8B\eta^2\le1.
\tag{9}
$$

The same polynomial coefficient list, with these bounds substituted, gives

$$
\left|\frac{P}{4A^2(1+t^2)^2}\right|
\le\frac{4760409}{2}\nu+\frac{37179}{4}t^2.
\tag{10}
$$

The exact flat-start normal formula from the radius-floor note gives
\(I[H]\ge-(23\cdot5+20\cdot80+4\cdot2060)B=-9955B\).
Since \(1\le A\le2\), the compatible flat-start loss is bounded by

$$
\epsilon_{\mathrm{flat}}
=19910B+\frac{37179}{4}\delta^2
+8\frac{4760409}{2}B\delta^2.
\tag{11}
$$

The same estimate includes the exact inner plateau, where all four normal jets vanish. No derivative is divided by the small value of the flat-start switch.

## Full three-tree margin

For the two incompatible trees, their total weight ratio to the compatible tree is at most \(6t^{9/2}\). The [explicit incompatible-tree calculation](degree-four-incompatible-tree-bound.md) proves their summed weighted negative contribution is at most

$$
2\cdot10^8h\left(\delta^{5/2}+\delta^{9/2}
+B\delta^{9/2}\right).
\tag{12}
$$

The remainder is linear in the weight before division by that weight. Therefore the full three-tree remainder is the weighted average of the three individual remainders. Reducing the compatible coefficient from one to its true weight fraction costs at most \((135/2)\delta^{9/2}\) when using its lower bound \(45/4-\epsilon_{\mathrm{flat}}\). Combining the two estimates gives

$$
\frac{\mathcal R_{W_4}[\Psi_L(q)]}{h}
\ge\frac{45}{4}-\epsilon_{\mathrm{flat}}
-\frac{135}{2}\delta^{9/2}
-2\cdot10^8\left(\delta^{5/2}+\delta^{9/2}
+B\delta^{9/2}\right)
>\frac{45}{4}-10^{-12}>11.
\tag{13}
$$

The last comparisons use only the rational values \(\delta=10^{-12}\) and \(B=10^{-20}\); they are recorded exactly in the JSON output. Outside the three disjoint tubes the isotropic calculation gives at least \(45/4\). On the actual two-center macro plateau \(q=\sqrt{1+2H(0)}\,r\), the radial margin is also at least \(45/4\). The factored limits \(t=0\), \(u=0\), and \(u=1\) preserve the bounds.

Thus the explicit profile (1) has
\(\operatorname{Hess}U_L\ge0\) and
\(\mathcal R_{W_4}[U_L]\ge11h_L\)
on every rank-three scalar region, uniformly in \(L>0\). This is the promised value \(c_4=11\). The very narrow widths are sufficient values; no optimization of the physical source constants or resulting observation size is asserted.
