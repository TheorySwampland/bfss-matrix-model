# Spectator full rest flux balance

Date: 2026-10-20. Batch: 068. Status: a new exact full spin-three trace identity, uniform normal incoming and outgoing caps, and a source-preserving flux balance; new deductions await independent review. The unit [ENTRY](../ENTRY.md) was read fully. Inputs are the complete [spin-three coefficient](spectator-confined-quantum-route.md#complete-transverse-coefficient), the [tetrahedral feedback tensor](spectator-tetrahedral-feedback.md), the [open occupied region](spectator-open-occupied-region.md), and the regular physical construction in [independent rest entry](spectator-independent-rest-entry.md). No earlier coefficient certificate or numerical diagnostic is rerun.

## Result

The complete spin-three acceleration has an exact negative trace contribution from the occupied shear and spin-one variables. The entire perpendicular coupling has zero trace in the spin-three variables. This yields incoming and outgoing phase caps at every occupied point in a compact near-circular region, without aligning the spin-one axis with the shear frame.

These caps give actual fixed-time maps between nearby normal annular sections. They retain all forty-four transverse canonical pairs on the full scalar energy surface. Their regular zero-charge part can contain generic rank-five perpendicular configurations and small selected incoming data.

There is also an exact transport identity for the complete rest boundary:

$$
\text{outgoing flux}-\text{incoming flux}
=\text{bulk source}+\text{selected-cutoff term}
+\text{occupied-cutoff drift}.
\tag{1}
$$

The last term is \(O(r^2)\) times the interior mass in a normal tube of radius \(r\). The incoming term is retained in this identity. No positive conserved full spin-three action, global rest scattering map, or exclusion of arbitrary incoming data is obtained.

## Exact spin-three trace

Use the canonical mass coordinates

$$
\gamma=c/\sqrt\mu,\qquad
\pi=\sqrt\mu\,p_c,\qquad
\dot\gamma=-\pi.
\tag{2}
$$

Write

$$
n=|\gamma|^2,\qquad
Q=(\operatorname{tr}\Gamma_i\Gamma_j)_{ij},\qquad
Q_0=Q-\frac n3I,\qquad
C_b=\sum_\alpha B_\alpha^2-\frac{|b|^2}{3}I,
$$

and \(t_S=\operatorname{tr}S^2\). The complete part of the scalar potential depending on \(\gamma\) is

$$
\begin{aligned}
V_\gamma={}&36\mu^2
\left[-t_S n+3\operatorname{tr}(S^2Q)
-\sum_i(\operatorname{tr}S\Gamma_i)^2\right]\\
&+\frac{4\mu}{35}
\left(3a^{\mathsf T}Qa-2|a|^2n\right)
+\frac{9\mu^2}{2}\|Q_0\|^2
+\frac{36\mu^2}{5}\langle C_b,Q_0\rangle.
\end{aligned}
\tag{3}
$$

The actual acceleration is \(F_\gamma=\ddot\gamma=\nabla_\gamma V_\gamma\), because this block has negative kinetic energy.

There is no configuration-independent source \(f_0(z,b)\) in this actual spin-three force. The accepted scalar potential has independent canonical parity \((c,p_c)\mapsto(-c,-p_c)\), with the other blocks fixed. In particular, the [complete perpendicular coefficient](perpendicular-positive-channel.md#mixed-coefficient) explicitly excludes \(scb^2\) by conjugation parity and \(acb^2\) by time reflection of the periodic cell; odd perpendicular degree is excluded by the central \(-I\in\operatorname{SO}(6)\). Thus (3) contains every \(c\)-dependent term, and the normal force still has linear and cubic degrees only. A formal constant term would average to zero in the radial calculation below, but no such term is needed or asserted here.

Let \(\Delta_\gamma\) be the Euclidean Laplacian on the seven-dimensional harmonic-cubic space. Rotation invariance and the identity \(\operatorname{tr}Q=n\) give

$$
\Delta n=14,\qquad
\Delta Q=\frac{14}{3}I,\qquad
\Delta Q_0=0.
\tag{4}
$$

For an orthonormal cubic basis \(\Gamma^A\), Schur invariance gives

$$
\sum_A\sum_i(\operatorname{tr}S\Gamma_i^A)^2
=c_S\operatorname{tr}S^2.
$$

Sum this equation over an orthonormal basis of the five-dimensional trace-free symmetric \(S\)-space. Parseval gives seven on the left, so \(c_S=7/5\). Consequently,

$$
\Delta_\gamma\sum_i(\operatorname{tr}S\Gamma_i)^2
=\frac{14}{5}\operatorname{tr}S^2.
\tag{5}
$$

Finally, \(\Delta\|Q_0\|^2\) is a rotation-invariant quadratic form on the irreducible cubic space. At a unit tetrahedral tensor, the three accepted nonzero singular values of \(DQ_0\) are \(\sqrt{8/15}\), while \(Q_0=0\). Hence

$$
\Delta\|Q_0\|^2
=\frac{16}{5}|\gamma|^2.
\tag{6}
$$

Applying (4)–(6) to (3) proves the exact identity

$$
\boxed{
\operatorname{tr}D_\gamma F_\gamma
=-\frac{504\mu^2}{5}\operatorname{tr}S^2
-\frac{8\mu}{5}|a|^2
+\frac{72\mu^2}{5}|\gamma|^2.
}
\tag{7}
$$

In particular, the full \(b^2c^2\) coefficient contributes zero to this trace for every perpendicular configuration, not just for a selected polarization.

Write

$$
F_\gamma=K_c(z,b)\gamma+N_3(\gamma),
\qquad
N_3=\nabla_\gamma\left(\frac{9\mu^2}{2}\|Q_0\|^2\right),
\tag{8}
$$

where \(z\) denotes the occupied phase point. The symmetric matrix \(K_c\) includes all occupied and perpendicular terms quadratic in \(\gamma\). Equation (7) gives

$$
\operatorname{tr}K_c
=-\frac{504\mu^2}{5}\operatorname{tr}S^2
-\frac{8\mu}{5}|a|^2.
\tag{9}
$$

Neither (7) nor (9) asserts that the matrix is negative definite or that its dynamical cocycle is elliptic.

## Uniform near-circular bound

Set

$$
R_E=\left(\frac{4H_s}{3\kappa}\right)^{1/4},
\qquad
\Omega=\sqrt\kappa R_E,
\qquad
\vartheta=\frac{|s|^2}{R_E^2}
=\frac{2\operatorname{tr}S^2}{R_E^2}.
\tag{10}
$$

Only the coarse condition

$$
\vartheta\ge\frac34
\tag{11}
$$

is needed. It holds in the accepted near-circular region. For example, with

$$
\lambda_s=
\frac{|s\wedge p_s|}
{(4H_s/3)^{3/4}\kappa^{-1/4}},
$$

the central-energy inequality gives

$$
3\ge \frac{2\lambda_s^2}{\vartheta}+\vartheta^2.
$$

If \(\vartheta\le3/4\), it follows that \(\lambda_s^2\le117/128\). Thus the much stronger accepted near-circular condition implies (11), independently of the shear plane or spin-one orientation.

The accepted intervals \(\mu\in[0.456885,0.457115]\) and \(\kappa\in[0.7265196,0.7266804]\), quoted in the [confined-route coefficient bound](spectator-confined-quantum-route.md#circular-zero-charge-family), imply \(\mu>0.456\) and \(\kappa<0.727\), hence

$$
\varrho:=\frac{\mu^2}{\kappa}>\frac27.
\tag{12}
$$

Indeed \(7(0.456)^2=1.455552>1.454=2(0.727)\). This uses the accepted interval enclosure, not rounded numerical diagnostic values. From (9)–(12),

$$
\boxed{
\frac{\operatorname{tr}K_c}{\Omega^2}
\le-\frac{189}{5}\varrho
<-\frac{54}{5}.
}
\tag{13}
$$

Therefore the symmetric seven-dimensional matrix \(I+K_c/\Omega^2\) has a unit direction \(u\) with

$$
u^{\mathsf T}(I+K_c/\Omega^2)u<-\frac{19}{35}.
\tag{14}
$$

This conclusion holds for every spin-one axis and every shear polarization satisfying (11). The perpendicular contribution does not alter the trace inequality.

## Finite-amplitude radial average

The trace also gives an exact nonlinear statement. Averaging a quartic polynomial over the unit sphere in seven dimensions, equation (6) yields

$$
\operatorname*{avg}_{u\in S^6}\|Q_0(u)\|^2=\frac4{45}.
\tag{15}
$$

One way to see the constant is to average the polar-coordinate Laplacian: the average of the angular Laplacian vanishes, and the radial Laplacian of a degree-four homogeneous polynomial in seven dimensions contributes \(4(4+5)=36\) times its spherical average.

For \(\gamma=\varepsilon R_Eu\), Euler homogeneity and (8) give

$$
\begin{aligned}
\operatorname*{avg}_{u\in S^6}
\frac{\gamma\cdot(\gamma+F_\gamma/\Omega^2)}{|\gamma|^2}
&=1+\frac{\operatorname{tr}K_c}{7\Omega^2}
+\frac85\varrho\varepsilon^2\\
&\le1-\frac{27}{5}\varrho+\frac85\varrho\varepsilon^2.
\end{aligned}
\tag{16}
$$

For \(0<\varepsilon\le1/4\), (12) implies that the last line is at most

$$
-\frac{19}{35}+\frac{16}{35}\varepsilon^2
\le-\frac{18}{35}.
\tag{17}
$$

Thus some direction on every such configuration sphere realizes the strict negative bound (17), with the full cubic self-force retained. The trace-free perpendicular quadratic term is included in (16); it does not change its average.

## Actual incoming and outgoing cap

Define the positive spin-three phase radius

$$
\rho_c^2=\Omega|\gamma|^2+\Omega^{-1}|\pi|^2.
\tag{18}
$$

The coefficient \(\Omega\) is evaluated at the actual occupied point. Along the full scalar flow,

$$
H\rho_c^2
=-2\pi\cdot\left(\Omega\gamma+\frac{F_\gamma}{\Omega}\right)
+\dot\Omega\left(|\gamma|^2-\frac{|\pi|^2}{\Omega^2}\right).
\tag{19}
$$

Choose a direction realizing (17), and take

$$
\pi=-\Omega\gamma.
\tag{20}
$$

The \(\dot\Omega\) term cancels exactly at this point, even in the coupled full system. Equations (17)–(20) give

$$
\boxed{
H\rho_c^2
=2\Omega^2\gamma\cdot(\gamma+F_\gamma/\Omega^2)
\le-\frac{18}{35}\Omega\rho_c^2.
}
\tag{21}
$$

The opposite momentum, \(\pi=+\Omega\gamma\), gives the opposite strict sign. In both cases \(J_c=0\), because configuration and momentum are proportional. These points supply incoming and outgoing caps without a tetrahedral alignment requirement.

For the complete normal phase vector use

$$
\rho^2=
\Omega|\gamma|^2+\Omega^{-1}|\pi|^2
+2\Omega|b|^2+(2\Omega)^{-1}|p_b|^2.
\tag{22}
$$

At fixed occupied \(z\), these are the Euclidean coordinates of a linear symplectic transformation on the full seventy-four-dimensional normal phase space. On a compact positive occupied energy band, this radius is uniformly equivalent to the ordinary full normal norm.

Starting from the \(b=p_b=0\) points in (21), add arbitrary sufficiently small perpendicular phase data of size \(\epsilon_b r\), with \(\epsilon_b>0\) fixed. The additional radial derivative is \(O(\epsilon_b^2r^2)\), while all nonlinear occupied feedback contributes \(O(r^4)\) in the small tube. Hence the strict inward and outward signs persist when \(\epsilon_b\) and then \(r\) are sufficiently small.

Fix a compact occupied set \(K\) in the region above, and a slightly larger compact neighborhood. All coefficients and derivatives are bounded there. The strict margin in (21) therefore gives fixed-size angular neighborhoods of the normalized incoming and outgoing points and fixed time intervals on which the signs persist. If an eigendirection cannot be chosen globally smoothly, choose it in finitely many local charts; the strict inequality persists in each chart. Compactness supplies uniform constants.

After the normal rescaling \(y=rY\), the exact flow is smooth with quadratic occupied feedback and cubic normal correction, as in the independent-entry construction. It follows that each cap has an actual fixed-time map between nearby annular sections

$$
\{H=0,\ \rho=R_+r\}
\longrightarrow
\{H=0,\ \rho=R_-r\},
\qquad R_+>R_->0,
\tag{23}
$$

with the opposite orientation for an outgoing cap. The ratios and positive hitting-time bounds are independent of \(r\). These sections are noncharacteristic and the maps are local symplectic maps of eighty-eight-dimensional energy sections, retaining all forty-four transverse canonical pairs.

The finite collection covers the compact occupied parameter set by local ports. It does not cover the entire normal sphere and does not define a global rest return map. In particular the selected cubic eigendirection need not have a tetrahedral component; no identification with the earlier \(v=0\) common section is asserted.

## Physical regularity

On a compact regular \(H=J=0\) occupied core, the caps above admit the same physical completion as the independent-entry construction. The initial proportional spin-three momenta already give \(J_c=0\).

At a Cartan shear circle, the pair \((S,P_S)\) spans the diagonal plane. An infinitesimal physical rotation commuting with both matrices must vanish. Thus the rotational action on the occupied phase pair is locally free, and the occupied moment-map derivative has rank three, even at phases where \(S\) alone has a repeated eigenvalue. This rank persists in a small occupied neighborhood.

Add generic rank-five perpendicular data of size \(\epsilon_b r\). A symmetric color graph \(P=BK\) gives \(J_6=BP^{\mathsf T}-PB^{\mathsf T}=0\). The remaining normal physical moment is \(O(r^2)\); an occupied correction of size \(O(r^2)\) imposes \(J_3=0\). The scalar energy is corrected simultaneously using the nonzero positive occupied factor energy. The joint implicit-function construction is regular on the stated compact physical core.

The selected data can be kept incoming. Indeed the accepted form \(Q\) is negative on \(F=E^s\oplus E^0\). Choose a Lagrangian subspace in \(F\); a sufficiently small Lagrangian perturbation remains \(Q\)-negative and can be made transverse to the position projection. It is then a symmetric graph of the required type. Where the exact stable-plus-middle graph is already transverse, the stronger construction from the independent-entry note applies without this perturbation.

The resulting full-normal cap is relatively open in the regular joint constraint surface. Every normal mode remains available subject to the physical moment constraints. Small selected perpendicular data preserve the radial sign and do not require a previous selected outgoing history.

## Fiber flux balance

First freeze the occupied point \(z\). Let \(X_N\) denote the Hamiltonian vector field in the complete normal variables, keeping \(z\) as a parameter. The normal kinetic matrix is constant, and the normal potential depends only on normal configurations. Thus

$$
\operatorname{div}_yX_N=0.
\tag{24}
$$

Normal momentum reversal preserves the radius (22), the normal volume element, and the scalar energy, while reversing \(X_N\rho\). Consequently the unweighted inward and outward normal fiber fluxes are exactly equal:

$$
\int\delta(\rho-r)(X_N\rho)_+\,dy
=
\int\delta(\rho-r)(-X_N\rho)_+\,dy.
\tag{25}
$$

This uses all seventy-four normal phase coordinates.

For the actual full vector field, the difference from \(X_N\rho\) comes from the occupied dependence of \(\Omega\). Since \(\Omega\) is an occupied first integral and the actual occupied feedback is \(O(\rho^2)\),

$$
H\rho-X_N\rho=O(\rho^3).
\tag{26}
$$

All constants are uniform on \(K\). Define the actual frozen-base flux magnitudes

$$
F_\pm(z,r)=
\int\delta(\rho(z,y)-r)(\pm H\rho(z,y))_+\,dy.
\tag{27}
$$

The normal change of coordinates in (22) has determinant one. Its radius-\(r\) sphere therefore has coarea measure of order \(r^{73}\). Equations (25)–(26) imply

$$
\boxed{|F_+(z,r)-F_-(z,r)|\le Cr^{76}.}
\tag{28}
$$

The uniform caps constructed above have a fixed positive angular size, and their radial speed is bounded below by \(cr\). Hence, for sufficiently small \(r\),

$$
\boxed{
c_Kr^{74}\le F_+(z,r),F_-(z,r)\le C_Kr^{74}.
}
\tag{29}
$$

Thus the relative defect of this full normal phase-volume balance is \(O(r^2)\).

Equations (28)–(29) concern unweighted normal Liouville volume at fixed occupied \(z\). They are not statements that an arbitrary physical or quantum state places mass in the caps. The powers \(74\) and \(76\) are not transferred to a charge-reduced measure without its own density factors.

## Transport source identity

There is a separate exact identity appropriate for weighted transported mass. Let \(d\nu\) be an invariant Liouville measure for the scalar flow. It may be full phase volume, a regular energy-shell measure, or the invariant measure on a regular physical reduction. Work where the indicated flux traces exist, or interpret the identity first with a smooth radial collar.

Let \(f\ge0\) be a smooth density satisfying

$$
Hf=s,
\tag{30}
$$

with the signed source \(s\) retained. Choose a nonnegative compact occupied cutoff \(\chi_{\mathrm{occ}}\) with

$$
X_\Sigma\chi_{\mathrm{occ}}=0,
\qquad
|H\chi_{\mathrm{occ}}|\le C\rho^2,
\tag{31}
$$

and a nonnegative selected cutoff \(\chi_{\mathrm{sel}}\). The latter may depend on \(r\); its Hamilton derivative is not assumed small. Put \(\chi=\chi_{\mathrm{occ}}\chi_{\mathrm{sel}}\), and define

$$
\mathcal F_\pm(r;f)
=
\int \chi f\,\delta(\rho-r)(\pm H\rho)_+\,d\nu.
\tag{32}
$$

Integration of \(H(\chi f\,1_{\rho<r})\) against the invariant measure gives

$$
\boxed{
\begin{aligned}
\mathcal F_+(r;f)-\mathcal F_-(r;f)
={}&
\int_{\rho<r}\chi s\,d\nu\\
&+\int_{\rho<r}
f\chi_{\mathrm{occ}}H\chi_{\mathrm{sel}}\,d\nu\\
&+\int_{\rho<r}
f\chi_{\mathrm{sel}}H\chi_{\mathrm{occ}}\,d\nu.
\end{aligned}
}
\tag{33}
$$

In particular,

$$
\left|
\mathcal F_+-\mathcal F_-
-\int_{\rho<r}\chi s\,d\nu
-\int_{\rho<r}f\chi_{\mathrm{occ}}H\chi_{\mathrm{sel}}\,d\nu
\right|
\le Cr^2
\int_{\rho<r}f\chi_{\mathrm{sel}}\,d\nu.
\tag{34}
$$

For \(\chi_{\mathrm{sel}}=1\) and \(s=0\), this is an incoming–outgoing rest-flux balance up to occupied leakage of order \(r^2\) times the interior mass. With a selected cutoff, its full boundary term remains explicit. With a forced transport equation, the full bulk source remains explicit.

The identity does not replace the incoming flux by a selected outgoing flux or by zero. It requires no claimed global rest scattering map. For singular transported measures, the smooth-collar identity is valid in weak form; existence of sharp boundary traces is a separate issue.

## Scope

The new trace and spherical-average identities involve the complete seven-coordinate spin-three potential, including its cubic self-force and all perpendicular couplings. The actual annular caps and source identity keep every normal phase coordinate and allow generic nonalignment.

The trace bound supplies contracting and expanding radius directions, not a positive conserved fourteen-dimensional action and not exponential hyperbolicity. The local ports need not land on any previously chosen common return section. They establish neither global return matching nor a complete global incoming cover.

The source-preserving balance states exactly where independent rest input, selected localization, occupied leakage, and transport forcing enter. No global quasimode, residual gap, or conclusion about the inherited minimal-domain spectrum follows from these identities alone.
