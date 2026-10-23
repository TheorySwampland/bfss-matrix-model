# BFSS axial return criterion

Date: 2026-10-23. Batch: 094. The [entry](../ENTRY.md) and newest current status were reread. Inputs are the exact [three-coordinate factor](bfss-axial-cubic-factor.md), its [nonfree valley return theorem](bfss-axial-valley-return.md), and the [same-source terminal class](bfss-old-source-uniform-transport.md). No old trajectory, coefficient or certificate is reevaluated. The new bounds and phase-volume deduction await independent review.

There are two concrete return statements for the unexpanded factor. A specified outer entry family with positive transverse-energy and outward-speed floors has a uniform finite return time and a uniform inward speed. Separately, the factor has finite microcanonical measure, which gives an explicit return-time tail bound in its classical section flux. Neither result identifies the old occupied terminal class with such an outer entry family or with a uniformly bounded factor-flux density. They therefore distinguish a large-valley return from the separate fixed-spatial-core continuation near the breathing orbit.

## Uniform outer entry

Use the exact valley coordinates of the accepted theorem:

$$
H=\frac12s^2+e=E>0,\qquad
e=\frac12|\dot z|^2+V_2(r,z)+V_3(r,z)+V_4(z),
\qquad s=\dot r.
\tag{1}
$$

There are six ray corridors, one for each direction of the three commuting lines. Fix any one of them. In

$$
r\ge R,\qquad |z|<r/4,\qquad R\ge4E^{1/4},
\tag{2}
$$

the exact energy barrier prevents exit through the angular boundary. The accepted inequalities are

$$
e\ge\frac12|\dot z|^2+\frac14r^2|z|^2,
\qquad
\ddot r\le-\frac12r|z|^2,
\qquad |z\cdot\dot z|\le\frac{2E}{r}.
\tag{3}
$$

Consider the entire factor entry set satisfying

$$
r(0)=R,\qquad s(0)\ge s_*>0,
\qquad e(0)\ge e_*>0,
\qquad H=E.
\tag{4}
$$

Both transverse phases and both transverse modes are free within these inequalities. Necessarily \(e_*<E\) and \(s_*^2<2(E-e_*)\) for a nonempty open family. Define

$$
\eta_* =\frac{\sqrt{2E}}{R^2},\qquad
\Lambda_* =\frac{(4\sqrt2+9)\sqrt E}{R^2}
+\frac{24E}{R^4},
\tag{5}
$$

$$
L_*=
\frac{1+\eta_*}{1-\eta_*}
\frac{ER}{e_*}e^{\Lambda_*}.
\tag{6}
$$

Here \(\eta_*\le\sqrt2/16<1\). The corrected action in the accepted theorem has initial value at least \((1-\eta_*)e_*/R\). Its established logarithmic bound therefore gives the uniform height bound

$$
r(t)\le L_*
\tag{7}
$$

through the entire outward leg. Its outward duration is at most

$$
T_{\mathrm{out},*}
=\frac{2E/R+6L_*^2\sqrt{2E}/R}{e_*}.
\tag{8}
$$

These are uniform versions of the existing action and virial bounds; no transverse oscillator action is assumed conserved.

## Inward time and speed

Let \(t_*\) be the turning time. During the inward leg, \(s\le0\) is nonincreasing, \(R\le r\le L_*\), and the exact transverse virial gives

$$
e\le\frac12\frac{d}{dt}(z\cdot\dot z)
+3L_*^2|z|^2.
\tag{9}
$$

Until either the return \(r=R\) or the first time \(s=-\sqrt E\), one has \(e=E-s^2/2\ge E/2\). Integrating (3) and (9) from the turn yields

$$
\int|z|^2\,dt\le\frac{2\sqrt E}{R},\qquad
\frac E2(t-t_*)
\le\frac{2E}{R}+\frac{6L_*^2\sqrt E}{R}.
\tag{10}
$$

If \(s=-\sqrt E\) is reached first, the remaining travel time is at most \((L_*-R)/\sqrt E\). Thus the total inward duration is at most

$$
\boxed{
T_{\mathrm{in},*}
=\frac4R+\frac{12L_*^2}{R\sqrt E}
+\frac{L_*-R}{\sqrt E}.
}
\tag{11}
$$

There is also an explicit transverse return margin. For an off-axis valley the exact potential gives

$$
|\ddot r|
\le r|z|^2+\frac{|z|^3}{\sqrt2}
\le\frac{4E}{r}+\frac{4\sqrt2 E^{3/2}}{r^3}
<\frac{5E}{R}.
\tag{12}
$$

For the remaining valley, \(|\ddot r|=2V_2/r\le2E/r\), so the same final bound holds. The initial speed floor in (4) consequently gives a stopping distance of at least

$$
r(t_*)-R\ge\frac{Rs_*^2}{10E}.
\tag{13}
$$

During the return, \(|s|\) is nondecreasing. The total inward distance is at most its terminal speed times its duration. Combining (11)–(13), the inward return time \(t_{\mathrm{ret}}\) and speed obey

$$
\boxed{
t_{\mathrm{ret}}\le T_{\mathrm{out},*}+T_{\mathrm{in},*},
\qquad
s(t_{\mathrm{ret}})
\le-\frac{Rs_*^2}{10E T_{\mathrm{in},*}}<0.
}
\tag{14}
$$

This is an all-ray statement on the precise entry family (4), valid for every transverse phase in that family. It yields a smooth return map on compact subfamilies, with bounded flight and noncharacteristic margin. The constants worsen as \(e_*\to0\) or \(s_*\to0\). Positivity of the transverse energy at each individual entry alone does not supply either uniform floor. The resulting return is to the outer section of the same valley, not automatically to the occupied normal core port.

## Finite factor phase volume

The factor has another exact global property. Introduce mass-one canonical coordinates

$$
x=2a,\qquad y=b,\qquad z=\sqrt2c,
\qquad
p_x=p_a/2,\quad p_y=p_b,\quad p_z=p_c/\sqrt2.
\tag{15}
$$

Their symplectic volume is the original factor volume, and

$$
H=\frac12|p|^2+V(x,y,z),\qquad
V=\left(\frac{x^2}{4}-\frac{y^2}{2}\right)^2
+z^2\left(\frac{x^2}{4}+y^2\right).
\tag{16}
$$

Every \(E>0\) is a regular energy value: a critical point would have \(p=0\), and the homogeneous Euler identity would force \(V=0\), hence \(E=0\). Define the microcanonical measure by

$$
d\mu_E=\delta(H-E)\,d^3x\,d^3p.
\tag{17}
$$

The momentum integral is \(4\pi\sqrt{2(E-V)}\) on \(V<E\). Write \(x=\rho\cos\phi\), \(y=\rho\sin\phi\), and set

$$
\alpha(\phi)=\frac{\cos^2\phi}{4}-\frac{\sin^2\phi}{2},
\qquad
\beta(\phi)=\frac{\cos^2\phi}{4}+\sin^2\phi.
\tag{18}
$$

For fixed \(x,y\), the \(z\)-integral of \(\sqrt{E-V}\) is \(\pi(E-\alpha^2\rho^4)/(2\rho\sqrt\beta)\). The remaining radial integral is

$$
\int_0^{E^{1/4}/\sqrt{|\alpha|}}
(E-\alpha^2\rho^4)\,d\rho
=\frac45\frac{E^{5/4}}{\sqrt{|\alpha|}}.
\tag{19}
$$

Consequently the complete measure of the noncompact energy shell is

$$
\boxed{
\mu_E(H^{-1}(E))
=\frac{8\sqrt2\pi^2}{5}E^{5/4}\mathcal I,
\qquad
\mathcal I=\int_0^{2\pi}
\frac{d\phi}{\sqrt{\beta(\phi)|\alpha(\phi)|}}
<40.
}
\tag{20}
$$

The four zeros of \(\alpha\) are simple and \(\beta\ge1/4\), so the displayed integral is finite. For the stated bound, \(u=\tan\phi\) on a quadrant gives

$$
\mathcal I
=16\int_0^\infty
\frac{du}{\sqrt{(1+4u^2)|1-2u^2|}}.
\tag{21}
$$

The integrals on \([0,1/2]\) and \([1,\infty)\) are at most \(1/\sqrt2\) and \(1/2\). On \([1/2,1]\), put \(u_*=1/\sqrt2\); the integrand is at most \(2^{-3/4}|u-u_*|^{-1/2}\), whose integral is at most \(2^{1/4}\). Their sum is less than \(5/2\), proving (20). In particular

$$
\mu_E(H^{-1}(E))<64\sqrt2\pi^2E^{5/4}.
\tag{22}
$$

This is an exact factor statement, including both transverse oscillators and all three valleys. It is not a volume calculation on the full constrained BFSS phase space.

## Return in section measure

Let \(A\) be a relatively compact factor aperture on a smooth transverse energy section, with positive Hamiltonian flux measure \(d\lambda_A\). Choose its closure inside a flow box, so successive intersections have a positive local separation. Let \(\tau_A(a)\) be the first positive return time to that same aperture, allowing infinity initially.

Before the first return, the map \((a,t)\mapsto\Phi^t(a)\), \(0\le t<\tau_A(a)\), is injective up to its boundaries. Two overlapping orbit segments would otherwise provide an earlier intersection with \(A\). Hamiltonian invariance and the flow-box volume identity give

$$
\boxed{
\int_A\tau_A\,d\lambda_A
\le\mu_E(H^{-1}(E))
<64\sqrt2\pi^2E^{5/4}.
}
\tag{23}
$$

The same argument applied first to truncated intervals justifies (23) without assuming recurrence. It implies \(\tau_A<\infty\) for almost every point of \(A\). Flux preservation of the return map gives infinitely many returns almost everywhere. In particular,

$$
\boxed{
\lambda_A\{a:\tau_A(a)>T\}
\le\frac{64\sqrt2\pi^2E^{5/4}}{T}.
}
\tag{24}
$$

This returns to the same factor aperture, which is stronger than merely returning to a large configuration ball, but it is a measure statement. It does not bound the return time for every ray or exclude exceptional nonrecurrent rays. For a density \(\rho\) satisfying \(0\le\rho\le M\) relative to \(\lambda_A\), the occupied tail is at most \(M\) times (24). Without such a density bound, small classical flux measure is not a bound on the mass carried by an arbitrary normalized family concentrated there.

## Incidence of the old terminal class

The old source now reaches a fixed small normal band with its whole fast circle, full transverse aperture and complete Clifford coefficient. A large-valley application of (14) would require its actual outgoing relation to reach an outer section \(r=R\), with uniform floors \(e_*,s_*\) and control of every ray whose current is to be counted. The theorem that each nonfree factor excursion returns does not establish this entry relation. It also does not keep the transverse entry action bounded below after an intervening central passage.

The exact factor contains the central breathing, axial shear and cubic geometry, but the full occupied class has normal directions outside that factor. Its classical phase submanifold is not a quantum reducing subspace. Even on a factor restriction, (23)–(24) need an identified aperture and occupied flux density to give a quantitative mass return; the old source provides neither a uniform density bound of this kind nor an all-ray return-time bound. A null exceptional set in factor Liouville measure cannot be discarded from an arbitrary semiclassically concentrated source.

Finally, an outer return to \(r=R\), or recurrence of almost every factor point, is not a statement that the returned full coefficient matches the original shrinking normal port. That requires its actual canonical relation, phase, complete matrix transport, current and retained source. The concrete new results here are the uniform criterion (14) and the measure bound (24). They leave the large-valley entry incidence and occupied reinjection explicit, while remaining compatible with a separate uniform return to a fixed spatial-core section near the breathing orbit.
