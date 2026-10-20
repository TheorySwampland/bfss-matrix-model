# Spectator energy-family averaging

Date: 2026-10-20. Batch: 062. Status: an independent compact-energy averaging theorem, together with an exact sign-changing occupied-energy flux; new results await independent review. The unit [ENTRY](../ENTRY.md) was read fully. Inputs are the accepted [full-polarization logarithmic estimate](spectator-full-polarization-quantum-tube.md), [general-polarization geometry](spectator-general-polarization-geometry.md), [separate scalar parity](spectator-hyperbolic-nonlinear-extension.md#exact-fixed-factor), and [complete transverse coefficient](spectator-confined-quantum-route.md#complete-transverse-coefficient). No accepted proof, coefficient certificate, or numerical diagnostic is rerun.

The companion [occupied-region theorem](spectator-occupied-region-quantum-tube.md) treats a larger set of occupied parameters. The construction here is independent of its symplectic-base gluing: it averages the already available fixed-energy observables and uses the quadratic occupied-energy drift to absorb their artificial energy collars.

## Result

Fix one of the smooth strata covered by the accepted full-polarization theorem, including its polarization and occupied shape parameters. Let \(M_E\) be its compact saturation at positive occupied energy \(E\). Choose three compact positive energy intervals with strict interior inclusions,

$$
I_{\mathrm{in}}\Subset I_{\mathrm{mid}}\Subset I_{\mathrm{out}}\Subset(0,\infty),
\qquad
K_{\mathrm{out}}=\bigcup_{E\in I_{\mathrm{out}}}M_E.
\tag{1}
$$

All neighborhoods below stay away from the endpoint of \(I_{\mathrm{out}}\). No constants are asserted uniform through a change of stratum or as \(E\to0\).

Retain the actual operator

$$
P_{h,\varepsilon}
=\tfrac12(hD)^{\mathsf T}G(hD)+\mathcal V_4+hF-\varepsilon h^{4/3}
\tag{2}
$$

on its inherited minimal domain, with all 45 configuration variables, all their momenta, and the complete finite Clifford fiber.

There are fixed constants \(B>1\), \(K_0>1\), and \(\epsilon>0\) with the following property. Fix \(0<\nu<1/3\), and let

$$
h^{1/2-\nu}\le r\le\epsilon h^{1/6},
\qquad
L_r=\log(K_0^2r^2/h).
\tag{3}
$$

There is a bounded scalar phase-space cutoff \(\chi_{I,r}\), equal to one on an inner tube with \(H_s\in I_{\mathrm{in}}\), and a bounded scalar collar cutoff \(\Gamma_{I,r}\), supported where

$$
\frac rB<\operatorname{dist}(z,K_{\mathrm{out}})<Br,
\qquad
H_s(z)\in I_{\mathrm{mid}}+O(r),
\tag{4}
$$

such that every actual minimal-domain vector satisfies

$$
\boxed{
\begin{aligned}
\frac{ch}{L_r}\|\chi_{I,r}u\|^2
\le{}&C\|P_{h,\varepsilon}u\|\,\|u\|
+Ch\|\Gamma_{I,r}u\|^2\\
&+C\left(
hr+\frac{h^2}{r}+\frac{h^3}{r^3}+h^2
\right)\|u\|^2
+O_\nu(h^N)\|u\|^2 .
\end{aligned}}
\tag{5}
$$

Here \(N\) can be prescribed arbitrarily. The interior normal-form errors are those already absorbed in the accepted fixed-energy theorem, with \(\epsilon\) chosen uniformly over the compact energy interval.

The collar in (4) measures departure from the whole energy-family union. A neighboring dilation \(M_{E'}\) with \(E'\) in the interior energy window contributes no energy-direction collar merely because \(E'\ne E\). The new cost \(hr\) absorbs that artificial boundary. In the range (3),

$$
L_r\left(r+\frac hr+\frac{h^2}{r^3}+h\right)\longrightarrow0.
\tag{6}
$$

Consequently normalized target-residual vectors with positive inner mass must pay a genuine transverse collar mass of order \(1/L_r\). A negligible transverse collar gives the same \(ch/L_r\) residual floor as before. No transverse support hypothesis is imposed in (5), but the transverse collar is retained.

## Exact occupied-energy drift

Write

$$
S=H_s=\frac12|p_s|^2+\frac\kappa4|s|^4,
\qquad
S_h=\frac12|hD_s|^2+\frac\kappa4|s|^4.
\tag{7}
$$

Separate scalar parity, quartic degree, and the vanishing \(s^2a^2\) coefficient give the exact operator decomposition

$$
P_{h,\varepsilon}
=S_h+P_{\mathrm{rest},h,\varepsilon}
+\sum_{ij}s_is_jR_{ij}(c,b)+hF_s(s),
\tag{8}
$$

where each \(R_{ij}\) is quadratic in \(c,b\), and \(P_{\mathrm{rest},h,\varepsilon}\) commutes with every function of \(S_h\). It includes the complete spectator kinetic operator and the perpendicular Clifford term. Thus neither is approximately conjugated or discarded.

For the scalar principal symbol,

$$
\boxed{
Q_s:=H_pS
=-p_s\cdot\partial_s
\bigl(V_{s^2c^2}+V_{s^2b^2}\bigr).
}
\tag{9}
$$

In particular, on a fixed compact occupied neighborhood,

$$
Q_s=O(|c|^2+|b|^2).
\tag{10}
$$

This is an exact quadratic vanishing statement. It does not assert that \(Q_s\) has a sign.

The factor functional calculus also preserves the exact structure:

$$
[P_{h,\varepsilon},f(S_h)]
=\sum_{ij}R_{ij}(c,b)[s_is_j,f(S_h)]
+h[F_s(s),f(S_h)].
\tag{11}
$$

The quadratic multipliers in (11) are globally unbounded. Equation (11) is therefore not, by itself, an unweighted commutator identity for an arbitrary minimal-domain candidate. The bounded phase-space sandwiches below supply the required domain statement.

## Geometry of the energy union

Quartic dilation

$$
D_\lambda(q,p)=(\lambda q,\lambda^2p)
\tag{12}
$$

satisfies

$$
D_\lambda^*\omega=\lambda^3\omega,
\qquad
p\circ D_\lambda=\lambda^4p,
\qquad
\Phi_t\circ D_\lambda=D_\lambda\circ\Phi_{\lambda t}.
\tag{13}
$$

It therefore gives a smooth family \(D_\lambda M_E=M_{\lambda^4E}\). Positive compact energy intervals supply uniform smooth geometry and uniform constants in the accepted fixed-energy quantum construction. No canonical dilation of the whole operator is asserted in using (12).

The union in (1) is an embedded invariant manifold with boundary. Its members are disjoint because \(S=E\) on \(M_E\), and \(S\) is a valid coordinate in the energy direction. In a fixed neighborhood of the middle energy interval, choose tubular coordinates consisting of \(S\), coordinates along the fixed-energy member, and a normal variable \(y\) to the union. The notation \(y\) can be interpreted in finitely many bundle charts with an invariant normal metric.

The union need not be isotropic. Only its ordinary tubular geometry is used. Since \(c=b=p_c=p_b=0\) on every occupied member and the union is invariant,

$$
|c|+|b|\le C|y|,
\qquad
H_pS=O(|y|^2),
\qquad
H_py=O(|y|).
\tag{14}
$$

Distance to \(K_{\mathrm{out}}\) is uniformly comparable to \(|y|\) on the energy support under consideration.

## Bounded average before the residual estimate

Take real cutoff profiles \(\eta\) and \(\zeta\), equal to one on smaller neighborhoods, and a nonnegative smooth energy weight \(\omega\), supported inside \(I_{\mathrm{mid}}\) and positive on a neighborhood of \(I_{\mathrm{in}}\). Define

$$
x_{E,r}(z)
=\eta\!\left(\frac{S(z)-E}{r}\right)\zeta(y(z)/r),
\qquad
X_{E,r}=\operatorname{Op}_h^w(x_{E,r}).
\tag{15}
$$

Fixed proper configuration cutoffs are understood. Every support in (15) lies in a radius-\(Cr\) tube about \(M_E\). The accepted fixed-energy observable \(A_{E,h,r}\) can therefore be used with these cutoffs, after a fixed enlargement and a uniform reduction of \(\epsilon\). It is self-adjoint, scalar on the full finite fiber, and uniformly bounded in \(E,h,r\).

Set

$$
\boxed{
\overline C_{h,r}
=\frac1r\int
\omega(E)X_{E,r}A_{E,h,r}X_{E,r}\,dE .
}
\tag{16}
$$

The integral is formed before applying any residual norm estimate. Introduce the positive frame operator

$$
\mathcal A_{h,r}
=\frac1r\int\omega(E)X_{E,r}^2\,dE .
\tag{17}
$$

The form inequality

$$
-C\mathcal A_{h,r}\le\overline C_{h,r}\le C\mathcal A_{h,r}
\tag{18}
$$

is immediate from the bound on \(A_{E,h,r}\).

At every phase point, the contributing energy interval has length \(O(r)\). The principal symbol of (17) is

$$
a_{h,r}(z)
=\zeta(y/r)^2\frac1r\int
\omega(E)\eta((S-E)/r)^2\,dE.
\tag{19}
$$

It is uniformly bounded, has derivative bounds \(O(r^{-|\alpha|})\), and is uniformly positive on the chosen inner union tube. The first Weyl correction in \(X_{E,r}^2\) vanishes. After the energy integration, the remaining square correction is \(O(h^2/r^4)\) in the corresponding rescaled symbol class. There is no additional factor \(r^{-1}\): its energy support still has length \(O(r)\).

Because \(h/r^2\to0\), the rescaled calculus gives

$$
\|\mathcal A_{h,r}\|\le C,
\qquad
\|\overline C_{h,r}\|\le C.
\tag{20}
$$

It also gives a bounded local parametrix \(B_{h,r}\) with

$$
B_{h,r}\mathcal A_{h,r}
=\chi_{I,r}+O_\nu(h^N).
\tag{21}
$$

Here \(\chi_{I,r}\) is supported in the elliptic region of (19) and equals one on the inner tube specified in the result. Positivity of \(\mathcal A_{h,r}\), its bounded norm, and (21) imply

$$
\|\chi_{I,r}u\|^2
\le C\langle\mathcal A_{h,r}u,u\rangle
+O_\nu(h^N)\|u\|^2.
\tag{22}
$$

This avoids charging a Weyl-to-positive-measure error at the main commutator scale. One could instead retain \(\mathcal A_{h,r}\) itself as the positive bounded mass detector.

Bounding the residual separately for each \(E\) and then integrating would introduce a spurious factor \(r^{-1}\). The bounded operator (16), not that procedure, is essential.

## Genuine collar estimate

For compact smooth full-fiber vectors, integrate the exact identity

$$
\begin{aligned}
i[P_{h,\varepsilon},X_{E,r}A_{E,h,r}X_{E,r}]
={}&X_{E,r}i[P_{h,\varepsilon},A_{E,h,r}]X_{E,r}\\
&+i[P_{h,\varepsilon},X_{E,r}]A_{E,h,r}X_{E,r}\\
&+X_{E,r}A_{E,h,r}i[P_{h,\varepsilon},X_{E,r}].
\end{aligned}
\tag{23}
$$

The accepted interior estimate, uniform over the compact energy interval, supplies

$$
\frac{ch}{L_r}\langle\mathcal A_{h,r}u,u\rangle
\tag{24}
$$

after its already established normal-form errors have been absorbed.

The principal cutoff derivative separates into two terms:

$$
H_px_{E,r}
=\frac1r\eta'((S-E)/r)(H_pS)\zeta(y/r)
+\eta((S-E)/r)H_p\zeta(y/r).
\tag{25}
$$

By (14), the first term is \(O(r)\). Its normalized energy average has bounded total overlap, so its boundary pairing costs

$$
Chr\,\|u\|^2.
\tag{26}
$$

The second term is \(O(1)\) and is supported in a derivative annulus of \(y/r\). The accepted logarithm is microlocally local at the smaller scale \(\sqrt h\). Enlarged separated collars therefore place both factors of this boundary pairing in the genuine annulus (4). Cauchy–Schwarz in \(E\), followed by the same bounded-overlap estimate as in (17), gives

$$
Ch\|\Gamma_{I,r}u\|^2.
\tag{27}
$$

No orientation or energy cap is charged as an exterior tail of the union.

The original scalar symbol is polynomial of degree four, so its Weyl commutator has only the principal term and the cubic Moyal correction. The latter costs \(Ch^3/r^3\). The complete linear Clifford term costs \(Ch^2/r\), and fixed finite-order transfer errors cost \(Ch^2\). These symbols retain the same energy overlap, so averaging does not add an inverse power of \(r\). Separated-support errors are \(O_\nu(h^N)\) for arbitrary prescribed \(N\).

Finally,

$$
\left|\langle u,i[P_{h,\varepsilon},\overline C_{h,r}]u\rangle\right|
\le2\|\overline C_{h,r}\|\,\|P_{h,\varepsilon}u\|\,\|u\|.
\tag{28}
$$

Combining (22)–(28) proves (5). The real scalar energy center commutes with every observable and affects none of these constants.

## Actual domain and full fiber

All fixed-energy transfers and cutoffs retain the full Clifford module. The \(hF\) term enters both the accepted interior bound and the \(h^2/r\) boundary allowance; no instantaneous matrix eigenspace is selected.

Choose the fixed proper cutoffs symmetrically. For each fixed \(h\), the phase-space localized operators in (16), their relevant commutators, and their error terms are bounded. The observable maps into the compact smooth inherited core. The compact energy integral preserves these properties. Every cutoff can be chosen invariant, and the accepted fixed-energy observable already respects the inherited compact and finite symmetries.

The form identity (28) therefore passes by graph closure to every vector in the actual minimal domain. Equivalently, one may use the minimal–maximal adjoint pairing. No self-adjoint realization of the indefinite full operator at normal infinity is introduced. An auxiliary functional calculus for the positive factor \(S_h\), when used to interpret (11), does not alter this point.

## Energy-flux limitation

For an occupied-energy transition of width \(\Delta\), a compact phase-space localization with \(|(c,b)|\lesssim r\) gives the microlocal bound

$$
\left\|[P_{h,\varepsilon},f((S-E)/\Delta)]\right\|
\le C\left(
\frac{hr^2}{\Delta}
+\frac{h^2}{\Delta}
+\frac{h^3}{\Delta^3}
\right),
\tag{29}
$$

with the fixed outer localization understood. The first term is the scalar drift (9); the second retains the full Clifford contribution.

At \(r=h^{1/6}\), a fixed \(\Delta\) gives \(hr^2=h^{4/3}\), whereas resolving an energy-family boundary at \(\Delta\asymp r\) gives \(hr=h^{7/6}\). Both are smaller than \(h/L_h\), which is why (26) is absorbable. They should not be confused with an \(o(h^{4/3})\) current bound.

For an arbitrary minimal-domain candidate, a bounded phase-space sandwich is necessary unless an additional global moment hypothesis is supplied. Its commutator identity retains the transverse collar term. Even if that term is separately controlled, the resulting energy-flux expectation is signed. Small residual does not convert it into a positive mass estimate.

The cutoff \(f(H_s-H_a)\) has a further limitation: it equals \(f(0)\) on every balanced energy family \(M_E\). It cannot detect the common-energy displacement produced by dilation. It also supplies no compactness in either occupied energy separately, because arbitrarily large \(H_s\) and \(H_a\) can have small difference.

## Sharp sign-changing flux

The quadratic order in (10) is attained by the actual selected perpendicular coupling. This follows by a short contraction of the accepted tensor, without recomputing its coefficient.

Let

$$
D_1=\frac{\operatorname{diag}(1,-1,0)}{\sqrt2},
\qquad
D_2=\frac{\operatorname{diag}(1,1,-2)}{\sqrt6},
\tag{30}
$$

and take the Cartan circle

$$
S(\theta)=\frac{r_s}{\sqrt2}(D_1\cos\theta+D_2\sin\theta),
\qquad
\dot\theta=\omega_s=\sqrt\kappa\,r_s.
\tag{31}
$$

In one perpendicular spatial copy choose the off-diagonal selected mode

$$
B=t\frac{e_{12}+e_{21}}{\sqrt2}.
\tag{32}
$$

Then

$$
\operatorname{tr}S^2=\frac{r_s^2}{2},
\quad
\operatorname{tr}B^2=t^2,
\quad
\operatorname{tr}(SB)=0,
\quad
\operatorname{tr}(S^2B^2)
=t^2r_s^2\left(\frac1{12}+\frac{\cos^2\theta}{6}\right).
\tag{33}
$$

Substitution into the accepted \(s^2b^2\) coefficient gives

$$
V_{s^2b^2}
=t^2r_s^2\left[
\frac23+\left(\frac\kappa2-\frac23\right)\cos^2\theta
\right].
\tag{34}
$$

Consequently,

$$
\boxed{
Q_s
=t^2r_s^2\omega_s
\left(\frac\kappa2-\frac23\right)\sin(2\theta).
}
\tag{35}
$$

The accepted value \(\kappa\approx0.7266\) makes the coefficient nonzero. Thus the energy drift has sharp quadratic size and takes both signs within the actual selected hyperbolic perpendicular block.

These points can lie on the exact scalar characteristic and moment constraints. Set \(a=0\), \(c=p_c=p_b=0\), retain the diagonal circular \(s,p_s\), and choose \(|p_a|\) so that

$$
H_a=H_s+V_{s^2b^2}+V_{b^4}.
\tag{36}
$$

For small \(t\), this is a positive energy differing from \(H_s\) by \(O(t^2)\). It makes \(p=0\). The occupied diagonal matrices commute, the transverse momentum vanishes, and \(a=0\), so the physical moment map is also zero. Equation (35) therefore describes sign-changing quadratic forcing on an actual constrained characteristic collar.

This calculation establishes neither an approximate quantum eigenvector nor a return mechanism. It shows why occupied-energy current alone has no positive sign available for a global exclusion. The averaging theorem removes the artificial energy-family boundary while leaving the genuine transverse transport problem open.
