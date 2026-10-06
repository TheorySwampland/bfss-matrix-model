# Live imbalance scaling check

Lacia independently checked equations (9)–(13), their surrounding “Inherited ambient coefficient” and “A summable gap scale” sections, and the subsequent path, gap, scalar, and minimum-cutoff estimates in “Complete algebraic tree budget” of [the live imbalance derivation](live-imbalance-refinement18.md). The complete current derivation was read. The inherited [problem](../input/problem.md) and the established [ambient dilation](../work/near-unit-two-block-heat.md#ambient-coefficient-by-dilation) fix the conventions. Equations (1)–(8) are inputs to this scoped check; the terminal-envelope and final recursive heat-product constants are left to the parent review.

**Verdict:** all scoped scaling and tree estimates pass. In the earlier gap-budget section, arbitrary \(R>0\) proves the displayed algebraic bounds but does not alone enforce the inherited condition \(\tau_v<1\); a sufficient condition there is \(R^{3/2}>2L\). The new complete tree assumptions automatically give the stronger bound \(\tau_v\le1/24\), so this qualification creates no gap in that stronger statement.

## Physical dilation

At total rank \(n\) with ambient coefficient \(K\), the kinetic, positive quartic, Yukawa, and mass terms have respective coefficient/degree pairs

\[
\frac1{2K}P_X^2,
\qquad -\frac K4\sum_{I,J}\operatorname{Tr}[X_I,X_J]^2,
\qquad F(X),
\qquad \frac{Km^2}{2}|X|^2,
\]

where \(F\) is linear in \(X\), with the canonical Majoranas unchanged. Under the unitary coordinate dilation \(X=\gamma Z\), \(P_X=\gamma^{-1}P_Z\), and \(\gamma^3=n/K\),

\[
\frac1{K\gamma^2}=\frac\gamma n,
\qquad K\gamma^4=\gamma n,
\qquad F(\gamma Z)=\gamma F(Z),
\qquad K\gamma^2m^2=\gamma n(m/\gamma)^2.
\]

Thus the exact physical equivalence is

\[
H_{n\mid K,m}\simeq\gamma H_{n\mid n,m/\gamma}.
\]

It is the same equivalence for each child whose inherited canonical ambient coefficient is \(n\), regardless of that child's own rank. Applying the common dilation therefore returns every child to ambient coefficient \(K\). No independent child-rank rescaling is used at this step.

Difference operators and the row/column cross norm are homogeneous of degree one, so

\[
r_Z=r/\gamma,
\qquad \rho(Y_Z)=\rho(Y_X)/\gamma.
\]

The canonical cap \(\rho(Y_Z)\le L/\sqrt{r_Z}\) is exactly

\[
\rho(Y_X)\le\frac{L\gamma^{3/2}}{\sqrt r}.
\]

The full physical cross radius consequently satisfies \(|Y_X|^2\le2qL^2\gamma^3/r\), using the same row/column-to-Hilbert–Schmidt bound as the established source. The box ratios \(a,b\), and hence \(g,k\), are unchanged. The canonical angular parameter is therefore

\[
\delta_{0,Z}=\frac{2L}{r_Z^{3/2}}
=\frac{2L\gamma^{3/2}}{r^{3/2}},
\]

which verifies equation (9), including the unchanged definitions \(z=n/\sqrt h\), \(\tau=z\delta_0\), and \(\varepsilon=\delta_0/z\).

## Scalar and gap factor

Every canonical energy allowance must first be written at \(r_Z=r/\gamma\) and then multiplied by the overall factor \(\gamma\). Applying that rule to the two terms of equation (6) gives

\[
\gamma\frac{C_0n\sqrt h}{\sqrt{r_Z}}
=\frac{C_0\gamma^{3/2}n\sqrt h}{\sqrt r},
\qquad
\gamma\frac{32hL^2}{\eta r_Z^2}
=\frac{32\gamma^3hL^2}{\eta r^2}.
\]

This is precisely equation (10). Similarly, each dressing scalar factor \(h/r_Z^2\) becomes \(\gamma^3h/r^2\). The dimensionless bosonic gap subtraction \(r_Z^{-3}\) becomes \(\gamma^3/r^3\), while its reference energy \(\gamma r_Z\mathsf n\) is \(r\mathsf n\). The fast gap is therefore the physical \(r\) times the displayed dimensionless coefficient.

If the physical curvature-column norm is \(c_{\rm curv}\), its canonical value is \(c_{{\rm curv},Z}=c_{\rm curv}/\gamma^2\), since each commutator has degree two. Hence

\[
\gamma\frac{c_{{\rm curv},Z}h}{r_Z}
=\frac{c_{\rm curv}h}{r},
\qquad
r_Z^2\ge2C_1c_{{\rm curv},Z}
\iff r^2\ge2C_1c_{\rm curv}.
\]

Both the physical curvature defect and the claimed invariance of its value condition are correct.

The canonical heat parameter is \(\beta\gamma\), with mass \(m/\gamma\). Undoing the same dilation in each complete child converts \((\beta\gamma)c\) back to physical inverse temperature \(\beta c\), at original mass \(m\), after the already established nonnegative child-mass surplus is discarded. The center frequency transforms from \((m/\gamma)\sqrt c\) to \(m\sqrt c\); equivalently its physical quadratic Hamiltonian is \(cP_C^2/(2K)+Km^2|C|^2/2\). All stated mass and center factors are consistent.

## Initial gap budget

At a node, abbreviate \(\gamma=(n/N)^{1/3}\), \(z=n/\sqrt h\), and \(w=\gamma^{3/2}z\). Equation (11) is \(r\ge R\max(1,w^2)\). Then

\[
\tau\le\frac{2L}{R^{3/2}}
\frac{w}{\max(1,w^2)^{3/2}}
\le\frac{2L}{R^{3/2}},
\]

and

\[
\frac{\gamma^{3/2}n\sqrt h}{\sqrt r}
=\frac{wh}{\sqrt r}
\le\frac h{\sqrt R},
\qquad
\frac{\gamma^3h}{r^2}\le\frac h{R^2},
\]

using \(\gamma\le1\). These prove all three bounds in (12). The first is a sufficient positivity guarantee when \(R^{3/2}>2L\), or whenever the local condition \(\tau<1\) is separately verified.

For a finite binary rank tree, \(n_v=p_v+q_v\) and

\[
2h_v=n_v^2-p_v^2-q_v^2.
\]

Summing telescopes to

\[
\sum_vh_v=\frac12\left(N^2-\sum_{\ell\ {\rm leaf}}n_\ell^2\right)
\le\frac{N^2}{2}.
\]

The constants in (13) follow immediately from (10) and (12), including the factor \(16L^2/(\eta R^2)\).

At the exact minimum in (11),

\[
\frac rn=R\max\left\{\frac1n,\frac{n^2}{Nh}\right\}.
\]

Since \(p\ge n/2\), \(q\ge1\), and \(n\le N\),

\[
\frac{n^2}{Npq}\le\frac{2n}{Nq}\le2,
\]

while \(1/n\le1/2\) at every internal node. Thus \(r/n\le2R\) exactly as stated. This is an upper bound for the minimum gaps, not for arbitrary enlargements of them.

## Path loss in the stronger budget

Now let

\[
x_v=\gamma_vz_v^2,
\qquad r_v\ge R\max(1,x_v),
\qquad
\Delta_v=\gamma_v-(l_v/N)^{1/3},
\qquad d_v=d_0\Delta_v.
\]

Here \(l_v=\max(p_v,q_v)\); call the smaller rank \(q_v\), in agreement with the source's orientation. Concavity of the cube root gives

\[
\Delta_v=\gamma_v\left[1-(1-q_v/n_v)^{1/3}\right]
\ge\frac{\gamma_vq_v}{3n_v}>0.
\]

Along any descending path, its next child rank is at most \(l_v\). Therefore

\[
\Delta_v\le\gamma_v-\gamma_{\text{next child}},
\]

and summing along the path yields \(\sum\Delta_v\le1\), hence \(\sum d_v\le d_0\). The estimate applies equally to a path that repeatedly chooses the smaller child.

The stronger gap gives the following exact useful rearrangement:

\[
\begin{aligned}
\varepsilon_v
&\le\frac{2L}{R^{3/2}}\frac{\gamma_v^{3/2}}{z_v\max(1,x_v)^{3/2}}\\
&=\frac{2L}{R^{3/2}}\frac{\gamma_v}{z_v^2}
\frac{\sqrt{x_v}}{\max(1,x_v^{3/2})}
\le\frac{2L}{R^{3/2}}\frac{\gamma_v}{z_v^2}.
\end{aligned}
\]

The ratio involving \(x_v\) is at most one. Moreover,

\[
\frac1{z_v^2}=\frac{p_vq_v}{n_v^2}\le\frac{q_v}{n_v},
\]

so \(\varepsilon_v\le(6L/R^{3/2})\Delta_v\) and \(\sum_{\rm path}\varepsilon_v\le6L/R^{3/2}\). Also,

\[
\tau_v\le\frac{2L}{R^{3/2}}
\frac{\gamma_v\sqrt{x_v}}{\max(1,x_v^{3/2})}
\le\frac{2L}{R^{3/2}}.
\]

Under \(R^{3/2}\ge48L\), one has \(\tau_v\le1/24\), and all local \(c_{0,v}\) are positive. Since \(0<d_v\le d_0\le1/8\), the dressing parameters are valid. The exact local coefficient satisfies

\[
1-c_v
=1-c_{0,v}(1-d_v)^2
\le2\varepsilon_v+2d_v.
\]

For factors in \([0,1]\), their product is at least one minus the sum of their losses. Thus every inherited temperature satisfies

\[
\beta_v\ge\beta\left(1-\frac{12L}{R^{3/2}}-2d_0\right)
=b_*\beta,
\qquad \beta_v\le\beta.
\]

The stated assumptions give \(b_*\ge1-1/4-1/4=1/2\). Every individual \(c_v\) also obeys \(c_v\ge b_*\), by the same one-node bound or by including that node in a root-to-leaf product.

## Positive fast coefficient

The true bosonic subtraction includes a prefactor \(c_{0,v}\theta_{F,v}\theta_{B,v}\le1\). Dropping it for an upper bound and using the lower bound on \(d_v\) gives

\[
\begin{aligned}
\frac{\beta_{\rm sq}\gamma_v^3}{d_vr_v^3}
&\le\frac{3\beta_{\rm sq}}{d_0R^3}
\frac{\gamma_v^2(n_v/q_v)}{\max(1,x_v^3)}\\
&\le\frac{3\beta_{\rm sq}}{d_0R^3}
\frac{\gamma_vx_v}{\max(1,x_v^3)}
\le\frac{3\beta_{\rm sq}}{d_0R^3}.
\end{aligned}
\]

Here \(n_v/q_v\le z_v^2\), and \(\gamma_vx_v/\max(1,x_v^3)\le1\). The condition \(R^3\ge12\beta_{\rm sq}\sqrt g/d_0\) makes this at most \(1/(4\sqrt g)\). Since \(\kappa_v\ge1/2\),

\[
\gamma_{B,v}\ge\frac1{4\sqrt g},
\qquad \gamma_F=\frac12.
\]

The physical fast gaps remain \(r_v\gamma_{B,v}\) and \(r_v/2\). No path-length factor enters this estimate. In the broad-curvature version, \(r_v\ge R\) and \(R^2\ge2C_1C_{\rm curv}\) also enforce every node's physical curvature value condition.

## Total scalar and minimum cutoff

Because \(\gamma_v\le1\), the stronger choice \(r_v\ge R\max(1,\gamma_vz_v^2)\) dominates (11). The freezing sum (13) therefore remains valid; at \(\eta=1/2\), its coefficient is \(C_0/(2\sqrt R)+32L^2/R^2\).

For \(C_D=C_F+8C_{\rm sq}\), both dressing scalars satisfy

\[
\frac{C_D\gamma_v^3h_v}{d_vr_v^2}
\le\frac{3C_D}{d_0R^2}
\frac{\gamma_vx_v}{\max(1,x_v^2)}h_v
\le\frac{3C_D}{d_0R^2}h_v.
\]

The physical curvature cost is bounded by \(C_{\rm curv}h_v/r_v\le C_{\rm curv}h_v/R\). Applying the same telescoping \(\sum_vh_v\le N^2/2\) proves exactly

\[
\sum_vR_{{\rm dressed},v}^{(N)}
\le A_RN^2,
\qquad
A_R=\frac{C_0}{2\sqrt R}+\frac{32L^2}{R^2}
+\frac{C_{\rm curv}}{2R}
+\frac{3(C_F+8C_{\rm sq})}{2d_0R^2}.
\]

All fixed-parameter terms tend to zero as \(R\to\infty\). This is an undamped sum of local allowances; temperature weights \(\beta_v\le\beta\) can only reduce the corresponding scalar exponent relative to \(\beta A_RN^2\).

At the stronger minimum gaps,

\[
\frac{r_v}{n_v}
=R\max\left\{\frac1{n_v},\frac{\gamma_vz_v^2}{n_v}\right\}
\le R\max\left\{\frac12,\frac{2\gamma_v}{q_v}\right\}
\le2R.
\]

A binary tree with positive integer leaf ranks summing to \(N\) has at most \(N-1\) internal nodes. Consequently \(\sum_vr_v/n_v\le2R(N-1)\). If the previously conditional physical cutoff gradient bound at width \(\vartheta\gamma_v^{3/2}/\sqrt{r_v}\) is supplied, the actual kinetic coefficient \(1/(2N)\) makes its local cost proportional to

\[
\frac1N\frac{r_v}{\gamma_v^3}=\frac{r_v}{n_v},
\]

so its total is indeed \(O(RN)\) at these minima. This check supplies no physical cutoff construction, coverage, or descendant-domain compatibility. Those remain hypotheses exactly as stated in the derivation.
