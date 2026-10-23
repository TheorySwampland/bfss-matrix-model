# BFSS axial full matrix tube

Date: 2026-10-23. Batch: 089. Status: an explicit full bosonic matrix neighborhood of the new certified corrected launch aperture, with exact physical constraints and preserved outward/return crossings. The unit [ENTRY](../ENTRY.md) was reread fully. The [new aperture source](bfss-axial-corrected-aperture.cpp) and its [interval record](bfss-axial-corrected-aperture.txt) supply the central propagation data. This note does not execute a trajectory or use the old floating flight as a validated enclosure.

The new four-parameter aperture admits a full-matrix thickening of weighted radius \(10^{-400}\) within the exact energy-one, zero-Gauss, zero-spatial-charge set. Every point in that thickening crosses matrix radius three outward and then inward in the certified time brackets below. The neighborhood contains explicitly constructed data outside every symmetry image of the axial factor.

The radius is intentionally conservative. This is a finite classical return statement. It does not identify an unbounded canonical remainder with that neighborhood or supply a quantum return amplitude.

## Ambient normalization

Let \(X=(X_I)_{I=1}^9\) and \(P=(P_I)_{I=1}^9\) be traceless Hermitian \(3\times3\) matrices. Use the mass-one Frobenius norm

$$
|X|^2=\sum_I\operatorname{Tr}X_I^2,\qquad
H(X,P)=\frac12|P|^2+V(X),
\qquad
V(X)=\frac12\sum_{I<J}\|[X_I,X_J]\|_{\rm F}^2.
\tag{1}
$$

Thus (1) is exactly the convention
\(-\frac14\sum_{I,J}\operatorname{Tr}[X_I,X_J]^2\). The equations are

$$
\dot X=P,\qquad
\dot P=F(X),\qquad
F_I(X)=-\sum_J[X_J,[X_J,X_I]].
\tag{2}
$$

For Hermitian matrices, diagonalizing one factor gives

$$
\|[A,B]\|_{\rm F}\le\sqrt2\|A\|_{\rm F}\|B\|_{\rm F}.
\tag{3}
$$

The same inequality applies when one factor is anti-Hermitian, after multiplication by \(i\). Applying it to each of the three derivative terms in (2) yields the dimension-independent bounds

$$
\boxed{|F(X)|\le2|X|^3,\qquad
\|DF(X)\|\le6|X|^2.}
\tag{4}
$$

For example, each of
\([Y_J,[X_J,X_I]]\), \([X_J,[Y_J,X_I]]\), and
\([X_J,[X_J,Y_I]]\), summed over \(J\) and then over \(I\) in the tuple norm, is bounded by \(2|X|^2|Y|\).

At energy \(E\), one also has

$$
|P|\le\sqrt{2E},\qquad
|F(X)|\le2\sqrt{2E}\,|X|.
\tag{5}
$$

The second estimate follows by Cauchy–Schwarz against
\(\sum_{I,J}\|[X_I,X_J]\|_{\rm F}^2=4V(X)\). In particular, finite-energy solutions are complete. All bounds act on the entire 144-dimensional bosonic phase space; no projection onto the factor or a reduced transverse slice has been made.

## Accepted central enclosure

Let \(\mathcal K\) denote the exact energy-one factor aperture defined by the linked source: the cubic-corrected turning-section center has independent physical variations of size at most \(10^{-10}\) in \(s,b,p_s,p_b\), with \(p_r=0\) and the positive radial root chosen from \(H=1\). The source encloses the exact coefficient constants and every such radial root. Its enclosing rectangular product set contains additional points whose energies are slightly different; \(\mathcal K\) itself consists of the exact energy-one points.

Embed \(\mathcal K\) into the full matrix space by the accepted [exact factor](bfss-axial-cubic-factor.md). The interval record gives, for every central trajectory from \(\mathcal K\),

$$
|X_c(t)|<4.837116<5,\qquad
0\le t\le t_*<59.4877343751<60.
\tag{6}
$$

With \(\mathcal R=|X|\) and radial flux \(Q=\langle X,P\rangle=\mathcal R\dot{\mathcal R}\), outward-rounded usable margins are:

| Crossing | Time bracket | Radius before | Radius after | Flux throughout bracket |
| --- | --- | --- | --- | --- |
| Outward | \([50.9174218749,50.9682031251]\) | \(<2.972011\) | \(>3.012096\) | \(>2.286898\) |
| Inward | \([59.3881249999,59.4877343751]\) | \(>3.041620\) | \(<2.952750\) | \(<-2.772115\) |

Here \(t_*\) is the final validated endpoint time. The time columns are outward decimal enclosures of the actual brackets in the raw interval record; radius and flux assertions use those actual endpoint times and the intervening enclosures. The raw record has additional margin beyond every rounded radius and flux number in this table. These are bounds on the new aperture, rather than estimates inferred from sampled energy conservation.

## Explicit ambient tube

For phase-space differences define

$$
N_{15}(\Delta X,\Delta P)
=\left(225|\Delta X|^2+|\Delta P|^2\right)^{1/2}.
\tag{7}
$$

Compare any nearby exact full-matrix trajectory with a central trajectory from \(\mathcal K\). As long as \(|\Delta X|\le1\), the segment joining their configurations lies in \(|X|\le6\). Thus (4) gives

$$
|\Delta F|\le216|\Delta X|.
$$

Differentiating (7), or taking an upper Dini derivative at zero, gives

$$
\frac{d}{dt}N_{15}\le15N_{15}.
\tag{8}
$$

Indeed the derivative of \(N_{15}^2\) is at most
\(2(225+216)|\Delta X||\Delta P|\le30N_{15}^2\).
If \(N_{15}(0)<10^{-400}\), then throughout the certified horizon,

$$
\boxed{
N_{15}(t)\le e^{15t}N_{15}(0)
<e^{900}10^{-400}<10^{-9}.
}
\tag{9}
$$

The bound implies \(|\Delta X|<10^{-9}/15<1\), so the bootstrap closes on the entire interval. This argument does not require the perturbed trajectory to stay in the factor.

Radius and radial flux consequently satisfy

$$
|\mathcal R-\mathcal R_c|<\frac{10^{-9}}{15},
\qquad
|Q-Q_c|
\le\left(5+\frac{\sqrt2}{15}\right)10^{-9}
+\frac{10^{-18}}{15}
<5.1\cdot10^{-9}.
\tag{10}
$$

Here the reference energy is exactly one, so \(|P_c|\le\sqrt2\). The errors in (10) preserve all endpoint signs and whole-bracket flux signs. Therefore every perturbed trajectory has a unique outward radius-three crossing in the first actual validated bracket and a unique inward crossing in the second; their times belong to the outward decimal enclosures displayed above. At the crossings, the rounded uniform bounds

$$
\dot{\mathcal R}_{\rm out}>0.76,\qquad
\dot{\mathcal R}_{\rm in}<-0.92
\tag{11}
$$

hold. The assertion of uniqueness is within each actual validated bracket; no assertion about later excursions is made.

## Exact physical neighborhood

Define the full bosonic physical constraint set

$$
\mathcal C=
\left\{
H=1,\quad
\mathcal G:=i\sum_I[X_I,P_I]=0,\quad
\mathcal J_{IJ}:=\operatorname{Tr}(X_IP_J-X_JP_I)=0
\ \text{for all }I,J
\right\}.
\tag{12}
$$

The explicit neighborhood is

$$
\boxed{
\mathcal U=
\left\{z\in\mathcal C:
\inf_{z_c\in\mathcal K}
N_{15}(z-z_c)<10^{-400}
\right\}.
}
\tag{13}
$$

It is relatively open in the exact constraint set. Energy, Gauss charge and spatial charge are conserved by the full equations, so every trajectory from (13) remains physical throughout the tube. This definition imposes the nonlinear constraints themselves; it does not replace them by linearized constraints. It also makes no regular-manifold claim at the residual spatial stabilizer.

If the original turning hyperplane is desired as part of the launch definition, intersect (13) with

$$
\sum_{i=1}^3\operatorname{Tr}(T_iP_i)=0.
\tag{14}
$$

On the axial factor, (14) is precisely \(p_r=0\). The explicit off-factor construction below also satisfies (14).

## Nonfactor constrained data

For any reference launch in \(\mathcal K\), take the unit traceless Hermitian matrix

$$
Y_0=\frac1{\sqrt6}\operatorname{diag}(1,1,-2).
\tag{15}
$$

It is orthogonal to all reference \(X_i,P_i\), which lie in the span of
\(T_1,T_2,T_3,C_1,C_2\). It commutes with \(C_1,C_2,T_3\), and

$$
\frac12\sum_{i=1}^3\|[X_i,Y_0]\|_{\rm F}^2=3a^2.
\tag{16}
$$

Put \(T_0=|P|^2/2>0\), add

$$
\widetilde X_4=\varepsilon Y_0,\qquad
\widetilde P_4=0,
$$

leave the original configurations unchanged, and multiply all original momenta by

$$
\chi=\sqrt{1-\frac{3a^2\varepsilon^2}{T_0}}.
\tag{17}
$$

All remaining inactive matrices and momenta stay zero. For
\(3a^2\varepsilon^2<T_0\), this is an exact real construction. The potential increment is \(3a^2\varepsilon^2\), precisely compensated by the kinetic decrement in (17). Gauss charge and the original spatial charges scale from zero. The new spatial charges vanish because
\(\operatorname{Tr}(Y_0P_i)=0\). Thus the new point lies in \(\mathcal C\), and it preserves (14).

Moreover,

$$
N_{15}(\widetilde z-z_c)
\le15|\varepsilon|
+3a^2\sqrt{\frac2{T_0}}\,\varepsilon^2.
\tag{18}
$$

Choosing any nonzero \(\varepsilon\) satisfying the explicit right side of (18) \(<10^{-400}\), together with the positivity condition in (17), places it in \(\mathcal U\). Such choices exist arbitrarily close to zero.

There is also one explicit common choice for every center in the certified aperture. The accepted initial intervals give \(|a|<0.78\) and \(T_0=(p_s^2+p_b^2)/2>1.8\cdot10^{-5}\), hence \(3a^2\sqrt{2/T_0}<700\). Taking \(\varepsilon=10^{-403}\) therefore gives

$$
N_{15}(\widetilde z-z_c)
\le15\cdot10^{-403}+700\cdot10^{-806}<10^{-400},
\qquad
3a^2\varepsilon^2<T_0.
\tag{19}
$$

Thus (15)–(17), with this same nonzero value of \(\varepsilon\), define a concrete point of \(\mathcal U\) for every reference launch.

These are genuinely nonfactor physical data. The original three nonzero configuration matrices are linearly independent throughout this launch aperture. Since \(Y_0\) is orthogonal to their span, adding \(X_4\ne0\) raises the dimension of the color span of the spatial tuple from three to four. This dimension is invariant under simultaneous color conjugation and spatial rotation. Therefore the new points are outside every \(SU(3)\times SO(9)\) symmetry image of the three-amplitude factor.

## Scope

The result supplies an explicit constrained full-matrix classical thickening of one finite return aperture. It uses only the new certified central bounds, the exact matrix equations and an analytic perturbation estimate. Neither an additional variational integration nor a repetition of the earlier floating trajectory is needed.

The bound is too conservative to absorb an unspecified finite canonical remainder. Such a remainder must still be bounded and compared with the actual launch neighborhood. The return section is matrix radius three, not the shrinking incoming breathing-core extractor. Fermionic/Clifford transport, quantum amplitudes, repeated-return stability and the original positive-point-spectrum assertion are not established by this bosonic tube.
