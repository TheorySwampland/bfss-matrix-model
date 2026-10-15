# Prepared inner finite transport

Date: 2026-10-16. Batch: 051. Status: a finite inner construction, with a deliberately prepared boundary, for the exact outgoing central graph. Twenty-four corrections give an original-energy interior residual $o(h^{1/3})$. The compact graph-FIO remainder stays outside the recursion. Matching this deliberately chosen boundary to a compact source, and extending the construction beyond the switch radius, are separate tasks. The deduction awaits independent review.

The unit [ENTRY](../ENTRY.md) was read in full. The inputs are the exact [outgoing eikonal](exact-periodic-outgoing-eikonal.md), the full 32-mode moment estimate and weighted coefficient bounds in [nonlinear transverse transport](nonlinear-transverse-flux-transport.md), and the prepared quartic chart and complete finite-fiber normalization in [periodic metaplectic transport](periodic-metaplectic-flux-transport.md). For the entry comparison use also the complete weight-five resummation in [the resummed entry source](resummed-entry-source-graph.md). The compact, pre-squeezing $O(h^2)$ graph-FIO estimate is the one used in [the physical stationary construction](nonlinear-stationary-physical-detector.md). No inverse is taken on a selected Clifford eigenspace.

## Scale and conclusion

Set

$$
\varepsilon=h^{1/3},\qquad L=h^{-1/24},\qquad
r_0=\varepsilon L,\qquad \rho=h^{11/60},\qquad
d\mathfrak m=\frac{\varepsilon\,dr}{r^2}.
\tag{1}
$$

The construction is on $r_0\le r\le2\rho$, including the full overlap $[\rho,2\rho]$ with the outer construction. Fixed factors of two only change constants. In particular,

$$
\frac{\rho^2}{\varepsilon}=h^{1/30},\qquad
\frac{h}{\rho^5}=h^{1/12},\qquad
\sqrt{\frac{\varepsilon}{\rho}}=h^{3/40}.
\tag{2}
$$

The strict inequality $11/60>1/6$ makes the elementary fast-angle inverse below a small-power construction, including the loose flat-sector moment bound. It is not necessary to assume a spectral gap for the transverse oscillator.

After removing the exact central eikonal, construct an amplitude $v^{[24]}$ on the full transverse and finite-fiber space. Its boundary at $r_0$ is the boundary produced by the finite construction; it is not an arbitrary prescribed angular boundary value. The resulting uncut wave $W_{\mathrm{in},h}$, with unit radial flux normalization, satisfies

$$
\|W_{\mathrm{in},h}\|=O(L^{-1/2}),\qquad
\|(T_h-\overline z)W_{\mathrm{in},h}\|_{\mathrm{interior}}
=O(h^{11/16})+O(h^{97/240})
+O(h^{1/2}\sqrt{|\log h|})=o(\varepsilon).
\tag{3}
$$

Here $z$ ranges over a fixed bounded set. All constants may depend on a fixed finite collection of initial Schwartz seminorms, the ordinary representation, and the complete Clifford fiber. They are uniform in $h$. For a height-independent source, perform the construction at a fixed real $x$. Changing the tested operator to $T_h-x+i\eta$, with $0\le\eta\le Ch^{2/3}$, then adds only $O(h^{2/3}L^{-1/2})$ to (3).

## Failure of the unrestricted radial recursion

This construction is needed because the full radial Volterra inverse does not give a uniform small factor on the angular entry transients admitted by the earlier transport estimates. The exact collar model is

$$
D_0=r\partial_r+\frac A r\partial_\theta,\qquad
B=\lambda\frac h r\partial_r^2,
\qquad A>0,\quad \lambda\ne0.
\tag{4}
$$

Write $S$ for the zero-entry right inverse of $D_0$, and put

$$
\psi=\theta+A(1/r-1/r_0),\qquad
w_0=a_0e^{im\psi},\qquad m\ne0,\qquad
\Lambda=\frac h{r_0^5}.
\tag{5}
$$

For $t=r/r_0$, let $V_k f(t)=\int_1^t s^{-k}f(s)\,ds$. On $e^{im\psi}q(t)$, the exact rescaled operator $SB$ is

$$
\lambda\Lambda\left[
-m^2A^2V_6
+r_0(-2imAV_4\partial_t+2imAV_5)
+r_0^2V_2\partial_t^2\right]q.
\tag{6}
$$

Consequently, for each fixed $n$, uniformly on a fixed collar $1\le t\le2$ in each fixed finite $t$-derivative norm,

$$
(SB)^nw_0
=a_0e^{im\psi}(-\lambda m^2A^2\Lambda)^n
\frac1{n!}\left(\frac{1-t^{-5}}5\right)^n
+O(a_0\Lambda^n r_0).
\tag{7}
$$

The allowed flat metaplectic entry size is $a_0=r_0^3/\varepsilon=\varepsilon^2L^3$. Its first correction has amplitude of order $L^{-2}$, but its second has size $\varepsilon^{-2}L^{-7}$. At the older choice $L=h^{-1/30}=\varepsilon^{-1/10}$, the latter is $\varepsilon^{-13/10}$. The physical second-derivative residual of the first corrected transient already has flux norm of order

$$
L^{-3/2}\Lambda=\varepsilon^{-2}L^{-13/2}.
\tag{8}
$$

Local periodic canonical and matrix connections do not remove this term. In the physical chart the longitudinal Hessian has a nonzero $p_r^2/4$ term. On (5), it gives $h^2m^2A^2/(4r^4)$; the mixed $p_r,J$ and $J^2$ terms have at most $r^{-2}$ and $r^0$ in place of $r^{-4}$. Smooth local connections change lower terms or the nonzero leading coefficient. They do not erase the transported angular footpoint. This is an obstruction to a uniform recursion on that class; it does not assert that an unspecified actual Fourier coefficient is nonzero.

The boundedness threshold $h/r_0^5\lesssim1$ is $r_0\gtrsim h^{1/5}$. It differs from the root-expansion threshold $h/r_0^4\ll1$. Neither threshold holds at the growing core entry in (1).

## Finite operator representative

Work in the accepted periodic chart after the core scalar, Maslov, and full Clifford gauges and the complete weight-four primitive. For the source comparison apply also the exact weight-five unitary of the resummed entry note. Keep the exact central graph under this canonical change; its eikonal has the same weighted estimates as $S(\theta,r)$. For the amplitude density use a local, angle-independent positive factor proportional to $\overline v_r(r)^{-1/2}\asymp r^{-1}$, where the bar denotes the angular mean. This avoids introducing the homogeneous angular transient of an exactly transported density. The difference from the exact Liouville equation is a retained smooth coefficient of order $r^2$ after multiplication of the physical equation by $\varepsilon$. The conservative estimates below only need the weight-four preparation, so the additional unitary preserves them.

Let

$$
\mathcal A=\varepsilon(T_h-\overline z)
\tag{9}
$$

denote the conjugated amplitude expression. Its leading fast term is $\Omega D_\theta$, with $D_\theta=-i\partial_\theta$ and the fixed nonzero core frequency $\Omega$. The accepted core holonomy gauge makes this an ordinary periodic operator on the entire finite fiber.

There is a finite differential representative $\mathcal A_{\mathrm f}$ obtained by Taylor expansion through fluctuation degree 19 of the exact principal and subprincipal symbols about the exact central graph. Keep the fast momentum increment only to first order, with its complete coefficient; its quadratic remainder is treated below. All coefficients retain the exact dependence on $(\theta,r)$. This is an expansion in transverse and longitudinal increments, not an expansion of the central graph. It retains the exact first longitudinal transport, complete quadratic and central finite-fiber transport, all cubic and quartic fluctuations, and all the further terms through the stated finite degree.

Use the inner amplitude scales

$$
q_{\mathrm{even}}=O(\sigma),\quad
p_{\mathrm{even}}=O(r\sigma),\quad
q_{\mathrm{odd}}=O(\varepsilon),\quad
p_{\mathrm{odd}}=O(r\varepsilon),\qquad
\sigma=\sqrt{\varepsilon^3/r},
\tag{10}
$$

and $hD_r=O(\varepsilon^2)$, $hD_\theta=O(\varepsilon^3)$ on the amplitude class defined below. Relative to a position scale $r$ and a normal momentum scale $r^2$, every transverse or radial increment has moment size at most $\kappa_r=\varepsilon/r\le L^{-1}$; the radial increment in fact has size at most $\kappa_r^2$. The exact invariant subsystem excludes scalar linear transverse terms. The weighted smooth symbol bounds therefore give principal Taylor remainder $Cr^4\kappa_r^{20}$ and subprincipal remainder $Chr\kappa_r^{20}$. This follows from the finite integral Taylor formula on a radial dyadic chart, with the complete coefficients retained in the remainder.

These are operator estimates on the finite moment domain. In the dyadic variables a Weyl commutator has parameter $h/r^3=\kappa_r^3$. Replacing two increment factors by their commutator thus improves, rather than worsens, the counted power of $\kappa_r$. Coefficient commutators satisfy the same weighted estimate. A finite Weyl integral-remainder calculation using the stated symbol derivatives and 20 additional moments therefore has the same bounds. Fixed group and cone connection coefficients can be expanded in their dimensionless transverse arguments to this same finite order; their commutators have the same dyadic parameter. The $h^2/r^2$ connection term is retained.

The omitted second fast-momentum increment is $O(h^2)$ on the fixed angular-derivative class and has physical flux norm $O(\varepsilon^2L^{-1/2})$. The retained first fast increment includes its mixed radial and transverse coefficients. Direct integration of the two other remainder bounds gives

$$
\|\mathcal E_{\mathrm{loc}}w\|_{\mathrm{physical}}
\le C\left(L^{-33/2}+L^{-39/2}
+\varepsilon^2L^{-1/2}\right).
\tag{11}
$$

For example the squared principal remainder norm is bounded by $\varepsilon^{33}\int_{r_0}^{2\rho}r^{-34}\,dr=O(L^{-33})$; the squared matrix remainder norm is $\varepsilon^{39}\int_{r_0}^{2\rho}r^{-40}\,dr=O(L^{-39})$. The leading norm in (11) is $h^{11/16}$. The already established compact graph-FIO remainder is separately $O(h^2)$ as a bounded operator before squeezing. It therefore contributes

$$
O(\varepsilon^2\|w\|)=O(\varepsilon^2L^{-1/2})
\tag{12}
$$

in original energy units. It is never differentiated and never put into the recursion. Equation (12) uses the accepted bounded-operator estimate, not a formal symbolic assertion.

## Finite moment class

Let $\Pi$ be angular averaging and $Q=I-\Pi$ in the accepted scalar Bohr/Maslov and full Clifford orbit gauge, on the inherited periodic and half-return coefficient space. The constant normal section is present in that gauge. The averaging and its complement preserve the inherited covariance and leave the complete Clifford fiber intact. No further holonomy is set to zero.

Use polynomial moments in the four sets of scaled observables in (10), including all their ordered products. Add radial derivatives $\varepsilon\partial_r$ and ordinary angular derivatives. A fixed finite ladder suffices: start with radial and angular derivative order 2528 and transverse polynomial moment order 262144; at each of 24 applications lower each derivative order by 20 and the moment allowance by 8192. The remaining derivative order is 2048 and the remaining moment allowance is 65536. The moment allowance covers the degree-19 representative and up to two moment factors per differentiated quadratic insertion, even at the largest derivative order. These deliberately generous finite numbers cover the fixed order-512 outer requirement and avoid any assertion of invariance of an arbitrary finite Sobolev ball under an unbounded differential operator.

On the angular mean let $U_0(r,s)$ be the exact propagator of the averaged transverse quadratic and complete central finite matrix, with the averaged radial velocity and local scalar density. The same integrable perturbation argument used for the full transverse cocycle applies to its angular mean. Hence $U_0(r,s)$ preserves the scaled forward moment bounds uniformly for $r_0\le s\le r\le2\rho$. The massive block remains the full 25-mode block; the seven flat modes and their mixed coupling remain present.

Writing its radial generator as $K_0(r)$, the finite moment estimates give, for each fixed $j\le2528$,

$$
\|\partial_r^jK_0(r)\|
\le C_j\left(r^{-j-1}+\varepsilon^{-1}r^{-j}\right).
\tag{13}
$$

Differentiating $U_0$ inserts finitely many such quadratic operators or finite matrices. Since $\varepsilon/r\le L^{-1}$, each product has the required bounded norm after multiplication by its power of $\varepsilon$. The enlarged moment allowance covers these insertions. This proves the derivative statement through the stated finite order, including the flat contribution $\varepsilon^{-1}$.

For a mean source $f$ with pointwise moment envelope $F(r)$, its zero-entry radial inverse $S_0$ obeys

$$
\|S_0f\|_{\mathrm{finite}}
\le C\left[
\int_{r_0}^{2\rho}\frac{F(s)}{s^2}\,ds
+\sup_{r_0\le r\le2\rho}\frac{\varepsilon F(r)}{r^2}
\right].
\tag{14}
$$

The notation on the left includes the reduced finite derivative and moment allowance. The first term follows from the exact Duhamel formula and the forward moment estimate. Each derivative of that formula adds either a differentiated propagator or an endpoint derivative of $f/r^2$. After multiplication by its power of $\varepsilon$, the endpoint is bounded by the second term; coefficient derivatives cost $r^{-1}\le\varepsilon^{-1}L^{-1}$. Iterating this argument proves (14) through order 2528 on the ladder. In particular the homogeneous mean solution has no $r^{-2}\partial_\theta\psi$ derivative, and zero-entry inversion introduces no such derivative.

## Block inverse and coefficient bound

Let $\mathcal A_{0,\mathrm m}$ be the complete angular-mean first-order radial quadratic and central-matrix transport. Define

$$
\mathcal A_0=\Pi\mathcal A_{0,\mathrm m}\Pi
+\Omega D_\theta Q,
\qquad
\mathcal J=S_0\Pi+GQ,
\qquad
G=(\Omega D_\theta)^{-1}\big|_{Q}.
\tag{15}
$$

Then $\mathcal A_0\mathcal J=I$ on the finite smooth class. The mean inverse has zero boundary value. The fast inverse is a local periodic primitive at each radius and has no radial boundary condition. It is bounded in each of the angular seminorms used here. No claim about the spectrum of the transverse quadratic operator is used.

Put $\mathcal R=\mathcal A_{\mathrm f}-\mathcal A_0$, and set

$$
q=L^{-1/2},\qquad
d=\rho+\rho^2/\varepsilon+L^{-3},\qquad
k=\rho^2+\rho^3/\varepsilon+\varepsilon L^{-2}.
\tag{16}
$$

Thus $q=h^{1/48}$, $d=O(h^{1/30})$, and $k=O(h^{13/60})$. On successive levels of the finite ladder,

$$
\mathcal J\mathcal R
\quad\hbox{has block bound}\quad
C\begin{pmatrix}q&d\\k&d\end{pmatrix}
\quad\hbox{in the decomposition }\Pi\oplus Q.
\tag{17}
$$

Here is the direct coefficient count. The mean mixed cubic has normalized source size $F(r)=\sqrt{\varepsilon r}$; (14) gives $O(L^{-1/2})$. The other cubic and leading linear Clifford terms have $F(r)=\varepsilon^{3/2}r^{-1/2}$, giving $O(L^{-3/2})$. Quartic fluctuation, the bounded spectral offset, and $h\partial_r^2$ have envelope $F(r)=\varepsilon$, giving $O(L^{-1})$. The higher linear finite-fiber and mixed radial-transverse terms have $F(r)=\varepsilon r$, giving $O(\varepsilon|\log h|)$. The fixed group term has $F(r)=h/r^2$, giving $O(L^{-3})$. A retained principal fluctuation of degree $j\ge5$ has envelope at most $\varepsilon(\varepsilon/r)^{j-4}$, whose inverse costs $O(L^{3-j})$; further matrix fluctuations are smaller. Pure higher radial derivatives have the stronger factor $hD_r/r^2=O((\varepsilon/r)^2)$. This proves the upper-left entry. In particular the full radial second derivative gives $L^{-1}$ in the conservative flat class, rather than uniformly $L^{-3}$.

For an arbitrary mean-zero input, the slow transport and quadratic terms have size at most $C(r+r^2/\varepsilon)$, $h\partial_r^2$ has size $C\varepsilon$, and all other retained terms are smaller. The local inverse $G$ therefore gives the lower-right entry $Cd$.

Every coefficient that couples the mean and mean-zero sectors is oscillatory. The accepted complete weight-four primitive makes its leading quartic scalar and linear Clifford coefficient angle independent. The remaining oscillatory quadratic terms have moment size

$$
C(r^2+r^3/\varepsilon).
\tag{18}
$$

For example an $O(r)$ correction of a transverse kinetic coefficient acts on the loose odd momentum scale $r\varepsilon$ with size $r^3/\varepsilon$ after normalization by $h$. An $O(r^3)$ oscillatory transverse Hessian gives the same bound. The oscillatory radial velocity is $O(r^3)\partial_r$, also giving $r^3/\varepsilon$. The local scalar-density error is $O(r^2)$; the central finite-fiber oscillation is $O(r^2)$; higher cubic and linear matrix oscillations are smaller. The fixed group remainder contributes $h/r^2$. Applying $G$ gives $Ck$. Applying (14) instead gives $Cd$. These are respectively the lower-left and upper-right entries of (17).

This is where retaining the complete linear Clifford primitive matters. An unremoved angular term of size $rF_1(\theta)$ would give a logarithmic mean inverse and would not obey (17).

## Twenty-four correction

Choose the mean boundary profile with the accepted finite scaled Schwartz seminorms and full symmetry. Let $v_0$ be its exact mean quadratic and finite-fiber transport, so $\mathcal A_0v_0=0$. Define the actual finite functions

$$
v_{n+1}=-\mathcal J\mathcal Rv_n\quad(0\le n<24),
\qquad
v^{[24]}=\sum_{n=0}^{24}v_n.
\tag{19}
$$

Every term is a finite composition of a periodic primitive, a differential operator, and a quadratic Duhamel integral on a specified common finite moment domain. There is no assertion of an arbitrary cubic or quartic unitary evolution. The identity

$$
\mathcal A_{\mathrm f}v^{[24]}=\mathcal Rv_{24}
\tag{20}
$$

is exact. The nonzero angular boundary values in (19) are retained as part of the prepared boundary.

Since $d=o(q)$ and $dk=o(q^2)$, (17) gives, for each $1\le n\le24$,

$$
\|\Pi v_n\|_{\mathrm{finite}}\le C_nq^n,
\qquad
\|Qv_n\|_{\mathrm{finite}}\le C_nkq^{n-1}.
\tag{21}
$$

The stronger second estimate is necessary. A single undifferentiated $q^n$ estimate for both blocks would lose too much on restoring physical energy units.

The mean-to-mean remainder has original-energy flux norm $O(\sqrt{|\log h|})$ on a unit finite-class input; the mixed cubic is the largest term. An off-diagonal block has pointwise normalized size at most $Ck$. The remaining fast block has size at most $Cd$. Since the total flux mass is $O(L^{-1})$, (20)–(21) give the four physical residual bounds

$$
\begin{aligned}
\|\Pi\mathcal R\Pi v_{24}/\varepsilon\|
&\le Cq^{24}\sqrt{|\log h|}
=Ch^{1/2}\sqrt{|\log h|},\\
\|\Pi\mathcal RQv_{24}/\varepsilon\|
&\le C\varepsilon^{-1}k^2q^{23}L^{-1/2}
=O(h^{3/5}),\\
\|Q\mathcal R\Pi v_{24}/\varepsilon\|
&\le C\varepsilon^{-1}kq^{24}L^{-1/2}
=O(h^{97/240}),\\
\|Q\mathcal RQv_{24}/\varepsilon\|
&\le C\varepsilon^{-1}dkq^{23}L^{-1/2}
=O(h^{5/12}).
\end{aligned}
\tag{22}
$$

All four exponents exceed $1/3$. Equations (11)–(12) contribute at most $O(h^{11/16})$ and smaller terms. This proves (3). The discarded operator remainders are only applied once to the bounded finite sum, after (20); no differentiation of their unspecified bounded-operator part occurs.

## Outgoing switch condition

At $r\asymp\rho$, the surviving finite radial derivative bounds give, after removing the exact phase,

$$
\frac{hD_r}{\rho^2}=O\!\left(\frac{\varepsilon^2}{\rho^2}\right)
=O(h^{3/10})
\tag{23}
$$

in every surviving fixed polynomial moment. Derivatives of the local density are smaller, with ratio $h/\rho^3=h^{9/20}$. Hence the finite family is microlocal on the actual outgoing radial root at the switch. Taking powers through the retained order 2048 gives the corresponding powers needed by the [finite outer construction](finite-outgoing-root-transport.md) and its compact cutoffs. Ordinary angular derivatives are bounded, so $hD_\theta=O(h)$ at the switch as required there. The exact central phase is unchanged.

## Entry collar

For the compact-source use, take the mean boundary value in (19) from the actual [order-24 terminal normal packet](finite-terminal-normal-packet.md), including its first terminal coefficient $v_{1,x}$. Use the same unshifted exact $U_{4,h}U_{5,h}$ chart on both sides. The local fast primitives produced by (19) belong to the new boundary itself. No factor evaluated at a transported entry angle is subtracted from them.

On the fixed collar $L\le y=r/\varepsilon\le2L$, expand both amplitudes in the common massive quadratic and full Clifford transport frame. The normal mixed cubic has integrated size $q=L^{-1/2}$. All other leading mean corrections have integrated size $q^2=L^{-1}$ or smaller. The latter include the flat kinetic term and the complete first terminal coefficient, not only its scalar energy component. Re-expanding the exact quadratic flat evolution to first order, when it is included in one base propagator, gives exactly this same flat kinetic insertion; its second insertion is already $O(q^4)$.

The terms through size $q^2$ are consequently the common initial coefficient, the first mixed-cubic integral, the second ordered mixed-cubic integral, and the one-insertion mean correction contained in $v_{1,x}$. The zero-entry inverse does not erase the terminal coefficient. Its differential equation and Duhamel's formula give, schematically in the common frame,

$$
v_{1,x}(r)
=U_*(r,r_0)v_{1,x}(r_0)
-S_*(\mathcal C_x v_0)(r)
+O(q^3),
\tag{24}
$$

with the sign and normalization fixed by the actual normal equation. In particular the shared energy part is

$$
v_{1,x}-v_{1,0}=-i\sqrt{21}\,x\,y^{-1}v_0.
\tag{25}
$$

The first three covariant logarithmic derivatives of the remainder in (24) are $O(q^3)$. One proves this by differentiating the finite ordered integrals: each endpoint inserts the same logarithmic generator; the quadratic commutator with a polynomial observable preserves its fluctuation order. On this collar the sharper entry estimates apply: the massive width is $\varepsilon/\sqrt L$ up to the smaller displacement $O(\varepsilon^2L)$, while the flat momentum is $O(\varepsilon^2)$. Thus the common logarithmic quadratic generator is bounded in these moment norms. A bound for bare $\varepsilon\partial_r$ alone is not used to assert this collar statement.

The difference of the physical coefficients from their normal quartic values has the already established collar cost $O(\varepsilon L^2)$ for the quadratic term and $O(\varepsilon L^4)$ for the scalar phase. The leading scalar phase difference is independent of the fast angle. The first retained scalar periodic difference has size $O(\varepsilon^2L^5)$, and the full flat quadratic periodic factor has size $O(\varepsilon^2L^3)$; the matrix factor is no larger. These are unshifted local factors and their fixed angular derivatives have the same bounds. Finite primitive inversion in (19) preserves that property.

It follows, in the common covariant derivatives of the resummed entry note, that the complete collar difference $\delta a$ satisfies

$$
\begin{aligned}
\|\mathfrak D_y^j\delta a\|
&\le C_j\left(\varepsilon L^4+\varepsilon^2L^5
+\varepsilon^2L^3+L^{-3/2}\right),&&0\le j\le3,\\
\|\varepsilon^{-1}\mathfrak D_\theta
\mathfrak D_y^j\delta a\|
&\le C_j\left(\varepsilon L^5+\varepsilon L^3+L^{-1/2}\right),
&&0\le j\le1.
\end{aligned}
\tag{26}
$$

For the interaction part the common terms through $q^2$ have no free fast angular datum; the first unmatched integral is $O(q^3)$. The displayed $Lq^3$ allowance in the fast derivative is conservative. The other fast derivative terms in (26) follow by differentiating the retained local periodic primitives themselves. Thus (26) supplies the complete collar hypothesis with $\beta=3/2$ in the resummed entry source calculation. Its centered current conclusion still uses that separate complete-commutator calculation.

The present note proves the inner stationary residual, switch moment condition, and the stated covariant collar matching for a prepared boundary. The associated compact source and its centered graph use the separate resummed entry source calculation. Outer continuation is also separate. In particular the failure (7) is not repaired by declaring the old entry transient negligible and then iterating on it; that transient is absent because the nonzero angular block is inverted locally from the outset.
