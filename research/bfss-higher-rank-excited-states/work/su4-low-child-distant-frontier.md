# SU(4) low child distant frontier

Date: 2026-10-25. Batch: 102. Status: the actual low continuous SU(2) product has a summable distant-input return from the original relative frontier into a deep child observation. The full low spectral cutoff has a rapidly small resonant annular block, proved by charge finite propagation and a complementary outer-time estimate. The continuous block retains an explicit ground return, whose actual tails give a summable weighted bound. Both physical form endpoints and both selected signs are included. The separate gapped outer complement is bounded globally. No estimate for the intervening child scale with a fixed low cutoff is inferred. The unit [entry](../ENTRY.md) and current status, including Next step 5, were read in full.

## Actual product and original frontier

Let
\[
H=H_2=D^2,\qquad K=H+T_Y,\qquad
T_Y=-\tfrac12\Delta_Y,\quad Y\in\mathbb R^{18},
\]
where \(D\) is one actual self-adjoint physical charge. Put
\[
r=\langle X_2\rangle,\qquad m=\langle Y\rangle,\qquad
I=[E_{\min},E_{\max}]\Subset(0,\infty).
\]
All physical angular, fermion and gauge restrictions are retained. Let \(\mathcal V=D((K+1)^{1/2})\), and let \(\mathcal Y_0=\mathcal V^*\) use the physical Hilbert pivot.

Fix the original relative-frontier constants \(0<c_0<c_1\). Its source on an outer annulus of radius \(R'\ge1\) has support inside
\[
m\asymp R',\qquad c_0R'\le r\le c_1R'.
\]
Choose a smooth bounding product multiplier \(I_{R'}\), equal to one near that support, with slightly enlarged fixed margins. It is inserted only as the identity on the actual source. The original current, source metric and its order are unchanged.

For the output use a smooth multiplier
\[
O_{R,\theta}=\beta_R(m)\psi_\theta(X_2,Y),\qquad
\operatorname{supp}\psi_\theta\subset\{r\le C m^\theta\},
\qquad 0\le\theta<1.
\]
Here \(m\asymp R\) on \(\beta_R\). These multipliers have bounded scaled derivatives. For a fixed sufficiently large annular ratio \(A\), the condition \(R'\ge AR\) implies

\[
\operatorname{dist}_{X_2}
\bigl(\operatorname{supp}_{X_2}O_{R,\theta},
\operatorname{supp}_{X_2}I_{R'}\bigr)\ge cR'.
\tag{1}
\]

The constant is determined by the original lower frontier margin. This is the geometry used below. A source at \(r\asymp (R')^\alpha\), \(\alpha<1\), does not satisfy (1).

For the tensor time estimate, insert a child ball cutoff equal to one near the full child support of \(O_{R,\theta}\), of radius \(L=C'R^\theta\). Its product with a larger outer annular cutoff bounds the output before multiplication by \(O_{R,\theta}\). The same insertion covers the derivatives of this output multiplier. Thus a coupled physical observation is estimated using bounding product cutoffs; it is not itself assumed to factor.

Choose a real smooth \(0\le\chi\le1\), supported below one and equal to one near zero. Let \(\varepsilon>0\) lie below the actual positive point-energy gap, below \(E_{\min}/4\), and below the geometric smallness bound specified in the proof. Write

\[
G=\mathbf1_{\{0\}}(H),\qquad
\Xi_\varepsilon=\chi(H/\varepsilon),\qquad
Q_\varepsilon=\Xi_\varepsilon(1-G).
\tag{2}
\]

Thus \(Q_\varepsilon\) is entirely continuous, while the full cutoff \(\Xi_\varepsilon\) retains the possible ground space.

## Outer spectral split

Choose one fixed real smooth \(\kappa\), supported in a compact interval
\([\tau_0,\tau_1]\Subset(0,\infty)\), equal to one on
\([E_{\min}/2,E_{\max}+1]\). On the support of
\(\Xi_\varepsilon(1-\kappa(T_Y))\), the joint spectral denominator has a genuine gap from \(I\). In the full product form,

\[
\boxed{
(K-z)^{-1}Q_\varepsilon(1-\kappa(T_Y)):
\mathcal Y_0\longrightarrow\mathcal V
\quad\text{bounded and norm continuous through }I.
}
\tag{3}
\]

Indeed the joint spectral supremum of
\[
\frac{(1+\lambda+\tau)\chi(\lambda/\varepsilon)
(1-\kappa(\tau))}{\lambda+\tau-z},
\qquad \lambda,\tau\ge0,
\]
is uniformly bounded, and its parameter difference has one additional gapped denominator. All child and spectator form factors are included by \(1+\lambda+\tau\).

Equation (3) is used globally before an outer annular split. No boundedness of a triangular truncation of this gapped operator is assumed. The remaining resonant block keeps \(\kappa(T_Y)\) in its displayed spectral slot.

## Charge finite propagation

The physical charge product rule gives
\[
[D,\varphi]=c(d\varphi),\qquad
\|c(d\varphi)\|\le v_D|d\varphi|
\]
for invariant scalar multipliers. The usual moving-support energy estimate for the unitary charge group therefore gives finite propagation speed \(v_D\): two child supports at distance \(d\) have
\[
A e^{ivD}B=0\qquad\text{if }v_D|v|<d.
\]
The polynomial zero-order charge coefficients do not alter this support estimate. Restriction to the physical invariant subspace preserves it.

For either time sign and each \(k=0,1,2\), define
\[
h_{t,k}^{\pm}(s)=s^k e^{\mp it s^2}\chi(s^2/\varepsilon),
\qquad t\ge0.
\]
Its spectral support has \(|s|\le\sqrt\varepsilon\). If
\[
|v|\ge d/v_D,\qquad 2\sqrt\varepsilon\,t\le d/(2v_D),
\]
the Fourier phase in \(s\) is nonstationary. Repeated integration by parts gives, for every prescribed \(N\),
\[
\int_{|v|\ge d/v_D}
|\widehat h_{t,k}^{\pm}(v)|\,dv
\le C_{N,k,\varepsilon}d^{-N}.
\]
The bound is uniform in the displayed time range: each factor \(t/|v|\) arising in the integration is bounded by a constant depending only on the fixed \(\varepsilon\). Functional calculus and finite propagation consequently prove

\[
\boxed{
\|A h_{t,k}^{\pm}(D)B\|
\le C_{N,k,\varepsilon}d^{-N}
\quad\text{for }0\le t\le d/(4v_D\sqrt\varepsilon).
}
\tag{4}
\]

Here \(A,B\) may be the child cutoff factors of (1), or their charge-product-rule derivatives. Their norms are uniformly bounded and their supports keep the same separation. No child position is replaced by a scattering coordinate.

## Complementary outer time

On the compact positive outer momentum band, the kernel with up to two spectator derivatives is
\[
K_{t,\alpha}^{\pm}(Y,Y')
=(2\pi)^{-18}
\int e^{i(Y-Y')\cdot p\mp it|p|^2/2}
p^\alpha\kappa(|p|^2/2)\,dp,
\qquad |\alpha|\le2.
\]
For the two outer annuli in (1), \(|Y-Y'|\le C_1R'\). Choose a fixed \(A_0\) so large that
\[
t\ge A_0R'\quad\Longrightarrow\quad
|(Y-Y')\mp tp|\ge c t
\]
throughout this momentum support. Repeated integration by parts gives
\[
|K_{t,\alpha}^{\pm}(Y,Y')|
\le C_{N,\alpha}(1+t)^{-N}.
\]
The square roots of the two outer support volumes cost at most \(CR^9(R')^9\le C(R')^{18}\). Thus

\[
\boxed{
\|\beta_R p_Y^\alpha e^{\mp itT_Y}
\kappa(T_Y)\beta_{R'}\|
\le C_N(R')^{18}(1+t)^{-N},
\qquad t\ge A_0R'.
}
\tag{5}
\]

There is no unbounded-volume step hidden in (5). Its fixed polynomial loss is paid by choosing the integration-by-parts order.

Choose \(\varepsilon\) small enough, in terms of \(A_0,v_D\) and the original margin in (1), that \(A_0R'\) belongs to the short-time range in (4). The child estimate then controls all \(t\le A_0R'\), while the outer estimate controls all later times. The same choice works for the two signs.

## Rapid full-cutoff annular block

For the upper half-plane the exact product identity is
\[
(K-z)^{-1}\Xi_\varepsilon\kappa(T_Y)
=i\int_0^\infty e^{itz}
e^{-itH}\Xi_\varepsilon e^{-itT_Y}\kappa(T_Y)\,dt.
\]
For the lower half-plane replace this by
\[
-i\int_0^\infty e^{-itz}
e^{itH}\Xi_\varepsilon e^{itT_Y}\kappa(T_Y)\,dt.
\]
At nonreal \(z\) these are the actual resolvents. Between the spatial supports in (1), equations (4)–(5) make the integrals converge in operator norm even at the real boundary.

The full graph observation is
\[
\mathcal A v=(v,Dv,p_{Y_j}v\ (1\le j\le18)).
\]
A source in \(\mathcal Y_0\) has a bounded graph-dual representation \(\mathcal A^*f\). Expand \(\mathcal A O_{R,\theta}\) and \(I_{R'}\mathcal A^*\) by the scalar charge and momentum product rules. The resulting entries contain at most two child charges and two total endpoint derivatives. The child spectral factors are precisely \(h_{t,k}^{\pm}(D)\), \(k\le2\), and the outer factors in (5) have \(|\alpha|\le2\). Derivatives of the spatial cuts are uniformly bounded and retain their supports. This proves both form endpoints without requiring an ordinary ambient gradient estimate for an unpenalized child field.

On the short interval the time integral costs one power of \(R'\), absorbed in (4). On the long interval, integrating (5) costs at most \((R')^{19-N}\), again arbitrarily small after increasing \(N\). A factor \(t^j\) for a parameter derivative causes only a further fixed power. Therefore

\[
\boxed{
\left\|
O_{R,\theta}\,\partial_z^j
\bigl((K-z)^{-1}\Xi_\varepsilon\kappa(T_Y)\bigr)I_{R'}
\right\|_{\mathcal Y_0\to\mathcal V}
\le C_{N,j}(R')^{-N},
\qquad R'\ge AR.
}
\tag{6}
\]

This holds on either closed selected side, for every fixed \(N,j\), with \(\varepsilon\) fixed as above. Enlarging the constants covers the finite initial annuli using the positive outer-energy product bound. The rapid statement (6) concerns \(\Xi_\varepsilon\), which still includes the ground component.

## Exact continuous and ground return

Removing the ground projection gives the exact resonant identity

\[
\boxed{
\begin{aligned}
&O_{R,\theta}(K-z)^{-1}Q_\varepsilon
\kappa(T_Y)I_{R'}\\
&\quad=
O_{R,\theta}(K-z)^{-1}\Xi_\varepsilon
\kappa(T_Y)I_{R'}
-
O_{R,\theta}G(T_Y-z)^{-1}\kappa(T_Y)I_{R'}.
\end{aligned}
}
\tag{7}
\]

The second term is retained. Finite propagation for the full smooth charge spectral function does not separately make this ground term rapidly small.

Choose any actual ground moment \(1<\mu<5/2\), already sufficient in the [zero resolvent](su2-zero-resolvent.md). The complete ground projection is finite, \(DG=0\), and its frontier tail obeys
\[
\|\beta(r/R')G\|+\|D(\beta(r/R')G)\|
\le C_\mu(R')^{-\mu}.
\]
The second norm uses the derivative of the cutoff and \(DG=0\). By reflection, ground extraction from the frontier is bounded from the full product dual into the outer form dual with this same tail. Every center derivative remains in the outer graph.

Take any strict \(s>1/2\). The ordinary positive-energy free outer form LAP, with its fixed smooth momentum factor, then gives

\[
\boxed{
\left\|
O_{R,\theta}G(T_Y-z)^{-1}\kappa(T_Y)I_{R'}
\right\|_{\mathcal Y_0\to\mathcal V}
\le C_{\mu,s}R^s(R')^{s-\mu}.
}
\tag{8}
\]

The left child observation has uniformly bounded form norm on the finite ground space, since its derivative is bounded and \(DG=0\). No extra ground moment depending on the growing output radius is needed. Equations (7)–(8) include the case \(G=0\) without an existence assumption.

## Summable actual current source

Let \(F_{R'}\) be the annular pieces of one original relative-frontier source, with
\[
F_{R'}=I_{R'}F_{R'},\qquad
\sum_{R'}\|F_{R'}\|_{\mathcal Y_0}^2\le C N^2.
\]
Dyadic radii are understood. For a literal ordered homogeneous current on a critical first-graph input, this is the existing charge-current estimate localized by a bounded-overlap outer partition. Both orders of an original scalar multiplier and current retain their complete zero-order companions. No derivative is moved off that current and discarded.

For the output norm with \(1/2<t<1\), choose
\[
\tfrac12<s<t,\qquad 1<\mu<\tfrac52.
\]
After multiplication by \(R^{-t}\), equations (6)–(8) give the distant-input matrix bound

\[
\boxed{
a_{R,R'}\le
C_N R^{-t}(R')^{-N}
+C_{\mu,s}R^{s-t}(R')^{s-\mu},
\qquad R'\ge AR.
}
\tag{9}
\]

Both dyadic row sums and column sums are finite. For the ground part, \(s-t<0\) and \(s-\mu<0\); for the rapid part take \(N>1\). Schur summation therefore proves

\[
\boxed{
\sum_R R^{-2t}
\left\|
\sum_{R'\ge AR}
O_{R,\theta}(K-z)^{-1}Q_\varepsilon
\kappa(T_Y)F_{R'}
\right\|_{\mathcal V}^{\,2}
\le C_tN^2.
}
\tag{10}
\]

The graph localization equivalence includes the bounded derivative of the output partition. This is a selected regular outer-weight bound for the distant-input portion, with the full physical child graph retained.

The rapid blocks in (6) are norm continuous on each selected side. The ground blocks have the usual positive outer-energy norm continuity on each fixed pair of annuli. The matrix tails in (9) are uniformly summable and tend to zero after removing a finite set of indices. Hence the annular operator in (10) is norm continuous on each selected side. Strongly convergent actual source families have strong output limits; bounded weakly convergent source families have their corresponding weak output limits. No strong limit is inferred from weak source convergence alone.

The gapped source response (3) is handled on the complete source before this annular sum and has unweighted form output. Multiplying that output by the original growing observation gives regular outer range. No compactness statement for this global gapped response is needed or asserted.

## Scope in the complete equation

The proof uses the actual charge, not a scalar scattering substitution. It supplies the distant-input part of
\[
\psi_\theta(K-z)^{-1}Q_\varepsilon B
\]
when the original source \(B\) lies on the relative frontier \(r\asymp c m\). Its complementary near-annulus estimate is a separate source-observation argument; no such estimate is inferred merely from (6).

For an intermediate source \(r\asymp m^\alpha\), \(\alpha<1\), the short-time separation condition would require
\[
\sqrt\varepsilon\,R'\ll (R')^\alpha.
\]
It therefore fails for a fixed \(\varepsilon\) as \(R'\to\infty\). Neither (6) nor (10) is assigned to that source. A changing low-energy cutoff or another complete-source mechanism would require its own proof.

All original ground, positive-point, high-child, fast and gate companions remain in the complete coarse equation. The factor \(\kappa(T_Y)\) is a proof decomposition of this response, not a new physical cap, and it is never commuted through a spatial padding. The original \(q\), child cut and source projection retain their actual order. In particular (7) keeps the exact ground return generated by the continuous projection, and the opposite selected resolvent sign uses the second time formula above.
