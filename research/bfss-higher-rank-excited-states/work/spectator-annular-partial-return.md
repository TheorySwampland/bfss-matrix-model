# Spectator annular partial return

Date: 2026-10-20. Batch: 069. Status: an actual open full-normal annular return branch, its exact covered incoming image, and lossless classical flux transport; new deductions await independent review. The unit [ENTRY](../ENTRY.md) was read fully. Inputs are the accepted [thin flight](spectator-thin-channel-flight.md), the smooth full-normal scaling in [uniform thin return](spectator-uniform-thin-return-branch.md), and the regular physical completion and flux convention in [full rest flux balance](spectator-full-rest-flux-balance.md). No coefficient certificate or numerical integration is rerun.

## Actual return branch

Fix a compact positive occupied energy band and a compact neighborhood of a diagonal-shear circle with radial spin-one motion. There is a smooth positive full-normal radius \(\rho\), agreeing with the accepted energy-normalized spin-three radius when \(b=p_b=0\), with the following property.

For every sufficiently small \(r>0\), the full scalar zero-energy boundary \(\{H=0,\rho=r\}\) has nonempty open outgoing and incoming caps

$$
D_{\mathrm{out},r}\subset\{H\rho>0\},
\qquad
D_{\mathrm{in},r}\subset\{H\rho<0\},
\tag{1}
$$

and an actual first annular return map

$$
W_r:D_{\mathrm{out},r}
\longrightarrow D_{\mathrm{in},r},
\qquad
D_{\mathrm{in},r}=W_r(D_{\mathrm{out},r}).
\tag{2}
$$

Every trajectory in this branch satisfies

$$
r<\rho(\Phi^t x)<\frac53r
\quad(0<t<T_r(x)),
\qquad
0<T_-\le T_r(x)\le T_+<\infty.
\tag{3}
$$

The constants are independent of \(r\). The caps have fixed positive width after normal rescaling \(y=rY\). They are full eighty-eight-dimensional energy sections, and \(W_r\) is a local symplectic diffeomorphism retaining all forty-four transverse canonical pairs.

These caps also contain relatively open regular \(H=J=0\) subsets with generic rank-five perpendicular configurations. The full perpendicular amplitude can be kept sufficiently small that a selected cutoff equals one throughout the flight. Thus the returned input on \(D_{\mathrm{in},r}\) has a specified actual exterior history, with every normal mode retained.

This is an open partial return branch. Its incoming image is specified exactly, but it is not claimed to equal its outgoing domain or to cover the complete incoming boundary. Moreover, this annular interval lies inside the accepted first positive return to the common tetrahedral section. On matching retained caps it is a factor of that return, not an additional independent feedback operator. No indefinitely trapped open component is obtained.

## Transverse section from the accepted flight

Use the accepted notation

$$
k=\frac{12\mu^2}{25},\qquad
A=(4E/k)^{1/4},\qquad
\tau=A\sqrt{k}\,t.
$$

The symmetric exact tetrahedral flight has

$$
W=W_0+O(\epsilon^2),\qquad
V=\epsilon F+O(\epsilon^3),
\tag{4}
$$

where

$$
\begin{aligned}
W_0''&=-W_0^3,&W_0(0)&=1,&W_0'(0)&=0,\\
F''&=-\frac57W_0^2F,&F(0)&=1,&F'(0)&=0.
\end{aligned}
\tag{5}
$$

The first positive zero \(T_0\) of \(F\) and its slope \(d=-F'(T_0)\) obey the accepted bounds

$$
\frac{149}{64}<T_0<\frac{151}{64},
\qquad
\frac12<d<\frac{27}{50}.
\tag{6}
$$

At the exact nonlinear endpoints \(V=0\), the radius

$$
\rho_E^2=E^{-1/2}|c|^2+E^{-1}|p_c|^2
\tag{7}
$$

equals

$$
r_{\mathrm{end}}(\epsilon)
=\frac2{\sqrt{\mu}}\left(d\epsilon+O(\epsilon^3)\right).
\tag{8}
$$

Those endpoints are tangent to the radius: \(H\rho_E=0\) there. They therefore cannot directly serve as transverse exterior input and output sections.

Instead consider the limiting normalized phase radius

$$
R_0(\tau)^2
=
\frac{\frac5{\sqrt3}F(\tau)^2+
\frac4\mu F'(\tau)^2}
{\frac4\mu d^2}.
\tag{9}
$$

It is positive, even, and analytic on a neighborhood of \([-T_0,T_0]\). The accepted flight gives

$$
R_0(\pm T_0)=1,\qquad
R_0(0)>\frac{26}{25}.
\tag{10}
$$

While \(0<\tau<T_0\), one has \(0<F\le1\) and \(-d\le F'\le0\), because \(F''\le0\). Therefore

$$
R_0^2
\le1+\mathcal G^2,
\qquad
\mathcal G^2=\frac{5\mu}{4\sqrt3\,d^2}
<\frac32.
\tag{11}
$$

The last strict bound uses only \(\mu<1/2\), \(d>1/2\), and \(\sqrt3>5/3\). Consequently

$$
\max_{[-T_0,T_0]}R_0<\sqrt{\frac52}<\frac85.
\tag{12}
$$

Because \(R_0\) is analytic and nonconstant, its derivative has only finitely many zeros on this interval. Choose once and for all a regular value

$$
1<\lambda<\frac{26}{25}.
\tag{13}
$$

Let \((-\tau_\lambda,\tau_\lambda)\) be the connected component of \(\{R_0>\lambda\}\) containing zero. Then

$$
R_0'(-\tau_\lambda)>0,\qquad
R_0'(\tau_\lambda)<0.
\tag{14}
$$

The choice is existential but fixed; no numerical root or additional certificate is needed.

The exact symmetric flight, divided by (8), depends smoothly and evenly on \(\epsilon\). Equations (13)–(14) therefore persist as two transverse crossings of

$$
\rho_E=\lambda r_{\mathrm{end}}(\epsilon).
\tag{15}
$$

Use the positive derivative in (8) to choose \(\epsilon=\epsilon(r)\) so that the right side of (15) equals \(r\). Between these crossings the exact radius is strictly greater than \(r\), and (12) gives a strict upper bound below \(8r/5\) for sufficiently small \(r\).

The annular return time tends to

$$
\frac{2\tau_\lambda}{(4kE)^{1/4}},
\tag{16}
$$

which is uniformly positive and finite on a compact positive \(E\)-band. This proves a transverse exact reference branch. The replacement of the tangent endpoints by a regular intermediate level is essential.

## Position in the common return

Let \(v=\langle c,e\rangle/\sqrt{\mu}\) be the fixed tetrahedral coordinate, and let \(p_v=-\dot v\) on the reference. Use the two oriented common sections

$$
\Sigma_+=\{H=0,\ v=0,\ p_v<0\},
\qquad
\Sigma_-=\{H=0,\ v=0,\ p_v>0\}.
\tag{17a}
$$

The symmetric flight has opposite crossing orientations at its endpoints. In physical time, write

$$
t_a=-\frac{T_\epsilon}{A\sqrt{k}},
\quad
t_{\mathrm{out}}=-\frac{\tau_{\lambda,\epsilon}}{A\sqrt{k}},
\quad
t_{\mathrm{in}}=\frac{\tau_{\lambda,\epsilon}}{A\sqrt{k}},
\quad
t_b=\frac{T_\epsilon}{A\sqrt{k}}.
\tag{17b}
$$

Here \(t_a\) lies on \(\Sigma_+\), while \(t_b\) lies on \(\Sigma_-\). In particular the accepted symmetric flight from \(t_a\) to \(t_b\) is not itself a positive-to-positive common-section return.

The accepted uniform thin-return theorem, applied at \(t_a\), supplies the next positive crossing \(t_c>t_b\). It is the second subsequent zero of \(v\); its time and its nonzero rescaled crossing velocity are uniformly controlled. The full reference sequence is

$$
\boxed{
\Sigma_+\ \text{at }t_a
\;<\;
D_{\mathrm{out},r}\ \text{at }t_{\mathrm{out}}
\;<\;
D_{\mathrm{in},r}\ \text{at }t_{\mathrm{in}}
\;<\;
\Sigma_-\ \text{at }t_b
\;<\;
\Sigma_+\ \text{at }t_c.
}
\tag{17c}
$$

The reference has \(v>0\) on \((t_a,t_b)\) and \(v<0\) on \((t_b,t_c)\). The annular excursion therefore lies strictly between the launch positive crossing and the intervening negative crossing, and hence strictly inside the first positive common-section return.

All these sections are transverse after dividing their defining normal variables by \(r\). The accepted finite-time thin bound gives full normal size \(O(r)\) on the continuation from \(t_b\) to \(t_c\). Smooth dependence and the simple-zero argument preserve this ordered crossing sequence on a fixed rescaled neighborhood, with all normal modes present.

Choose a small common launch cap \(D_{a,r}\subset\Sigma_+\) in that neighborhood. Shrink it so that its first bridge lands in the annular outgoing cap, and then define the intermediate caps by their actual images. There are full local symplectic bridge maps

$$
K_{\mathrm{out},r}:D_{a,r}\longrightarrow D_{\mathrm{out},r},
\qquad
K_{\mathrm{in},r}:D_{\mathrm{in},r}\longrightarrow D_{c,r}\subset\Sigma_+,
\tag{17d}
$$

where \(K_{\mathrm{in},r}\) passes through \(\Sigma_-\). Their flight intervals are compact and uniformly bounded; all endpoint crossing velocities divided by \(r\) are bounded away from zero. The inward bridge may include further thin radial excursions before reaching \(\Sigma_+\); it is not asserted to stay below the annular boundary radius.

With exactly these domains and images, the actual first positive common-section map factors as

$$
\boxed{
U_{\mathrm{branch},r}
=K_{\mathrm{in},r}\circ W_r\circ K_{\mathrm{out},r}.
}
\tag{17e}
$$

This is a classical identity of maps, not a new closure equation. The annular branch contributes to the already retained common return wherever its two bridge images lie within the retained common-section cutoffs. It must not also be counted there as independent exterior feedback. Whether a separately prescribed pair of cutoffs contains these caps remains a support check for that prescription; this note constructs the matching caps but does not silently enlarge preexisting ones.

## Full-normal thickening

One concrete extension of (7) is

$$
\rho^2=
H_s^{-1/2}(|c|^2+|b|^2)
+H_s^{-1}(|p_c|^2+|p_b|^2).
\tag{17}
$$

Here \(H_s\) is evaluated at the actual occupied point. It is positive on the chosen neighborhood and equals the fixed \(E\) along the reference. Different fixed positive coefficients on the perpendicular terms give the same argument. The radius is uniformly equivalent to the full normal norm on this compact occupied band.

Let \(z\) denote all occupied variables and \(y=(c,p_c,b,p_b)\) all seventy-four normal phase variables. Independent normal parities and quartic homogeneity give, after \(y=rY\),

$$
\dot z=X_\Sigma(z)+r^2R_2(z,Y),
\qquad
\dot Y=A(z)Y+r^2R_3(Y).
\tag{18}
$$

All coefficients are smooth on the compact neighborhood. No normal mode is omitted from this equation.

The strict signs in (14) become a nonzero lower bound for \(|H\rho|/r\) at the rescaled reference endpoints. The implicit-function theorem gives a smooth hitting time and a return map for a fixed neighborhood of the reference launch in the rescaled section. By shrinking that neighborhood, the entire flight remains below \(5r/3\).

The return is the first positive boundary crossing. Near launch and landing this follows from the two derivative signs. On the remaining compact middle interval, the reference has a strictly positive gap \(\rho/r-1\); the same gap persists after sufficiently small perturbation. Thus no earlier crossing is hidden inside the chosen branch.

Hamiltonian flow preserves the symplectic form, and the variable hitting time adds only terms containing \(dH\). On the tangent space of \(H=0\), those terms vanish. Hence \(W_r\) preserves the induced symplectic forms on the two sections.

The reference has \(b=p_b=0\). Perpendicular parity makes this subspace invariant, and finite-time smooth dependence gives

$$
\sup_{0\le t\le T_r(x)}
|(b,p_b)(t)|
\le C\epsilon_b r
\tag{19}
$$

for sufficiently small initial perpendicular data of size \(\epsilon_b r\). For any fixed selected cutoff which is one on a sufficiently small selected tube, choose \(\epsilon_b>0\) correspondingly small. The selected cutoff then remains one throughout this exterior rest flight.

This does not place the launch in the selected outgoing cone. The outward sign in (1) refers to the full rest radius, and the actual return in (2) concerns that same radius.

## Regular physical cap

The reference has \(H=J=0\), because its shear energy equals its negative-factor energy and all occupied and spin-three momenta have the accepted zero-charge form.

At the launch, add a generic \(6\times5\) perpendicular configuration matrix \(B\) of rank five and size \(\epsilon_b r\), initially with \(P=\beta B\) for a fixed scalar \(\beta\). Then

$$
J_6=BP^{\mathsf T}-PB^{\mathsf T}=0,
\tag{20}
$$

and its derivative with respect to \(P\) is surjective onto \(\mathfrak{so}(6)^*\). Indeed the five-dimensional image of \(B\) supplies the ten internal antisymmetric directions and the five directions mixing that image with its one-dimensional orthogonal complement.

The scalar \(\beta\) may be chosen so the perpendicular configuration also has rank five at the annular and common output sections. The accepted symplectic-pencil argument applies at each of these finitely many times: \(\det(M_{qq}+\beta M_{qp})\) is a nonzero polynomial because \(M_{qq}+iM_{qp}\) is invertible. Avoid its finitely many real roots, and finite-time smooth dependence preserves the rank for small \(r\). No new propagator calculation is required.

The shear phase pair \((S,P_S)\) spans the diagonal Cartan plane. Its physical rotational action is locally free, so the occupied moment-map derivative has rank three. The remaining normal rotational charge under small full-normal perturbations is \(O(r^2)\), and can be canceled by an occupied correction of that size.

A separate occupied radial-energy variation imposes \(H=0\); it is independent of the moment constraints because the positive shear factor has nonzero energy. Finally the normal launch amplitude adjusts \(\rho=r\). These corrections are supplied jointly by the implicit-function theorem. The needed occupied correction is \(O(r^2)\), while the radius correction from the initial small perpendicular addition is \(O(\epsilon_b^2r)\).

At the resulting launch, the joint physical level is regular. Its relatively open intersection with \(D_{\mathrm{out},r}\) retains every normal mode subject to the actual moment constraints. Conservation of \(H\) and \(J\) maps it to a relatively open physical part of \(D_{\mathrm{in},r}\). Symplectic reduction, where desired, preserves the induced return map; the forty-four-pair statement above concerns the full scalar energy sections before that reduction.

Thus the open return is not confined to the original low-dimensional invariant subsystem.

## Exact covered flux

Let \(d\sigma_{\mathrm{out}}\) and \(d\sigma_{\mathrm{in}}\) be the positive Hamiltonian flux measures on the two sections of \(H=0\). Equivalently these are their symplectic volume measures, with the appropriate orientation. The exact return map satisfies

$$
W_r^*d\sigma_{\mathrm{in}}=d\sigma_{\mathrm{out}}.
\tag{21}
$$

For a scalar density \(f\) satisfying \(Hf=s\) along these trajectories,

$$
f(W_rx)-f(x)
=\int_0^{T_r(x)}s(\Phi^t x)\,dt.
\tag{22}
$$

Consequently

$$
\begin{aligned}
\int_{D_{\mathrm{in},r}} f\,d\sigma_{\mathrm{in}}
-\int_{D_{\mathrm{out},r}} f\,d\sigma_{\mathrm{out}}
={}&
\int_{D_{\mathrm{out},r}}
\int_0^{T_r(x)}s(\Phi^t x)\,dt\,
d\sigma_{\mathrm{out}}(x).
\end{aligned}
\tag{23}
$$

The same identity holds with matched weights
\(\chi_{\mathrm{in}}=\chi_{\mathrm{out}}\circ W_r^{-1}\).
There is no side-boundary term for this complete flow tube with matched lateral boundary. A source remains explicit.

For source-free scalar transport, (23) is the lossless covered-flux statement. No quantum operator norm, matrix transport approximation, or global boundary equation is inferred without constructing those objects.

Equation (23) identifies precisely the portion of incoming flux covered by this branch. Incoming flux outside \(D_{\mathrm{in},r}\) remains independent. Even within the image, the relevant past section is a rest-outgoing section, not an assumed selected-outgoing section.

## Fixed radial enlargement

The construction holds for every sufficiently small boundary radius. Replacing \(r\) by \(Cr\), for any fixed \(C>0\), therefore gives another open return branch in

$$
Cr<\rho<\frac53Cr.
\tag{24}
$$

This uses the already constructed thin-amplitude family; it does not assume an exact normal-amplitude scaling symmetry of the coupled full flow.

Hence a fixed enlargement of this radial tube can absorb a particular flight, but cannot remove all such thin return branches from its new boundary. A strict-loss conclusion cannot follow from finite radial enlargement alone.

The statement is specific to this phase-radius boundary and its sufficiently small smooth perturbations. An action-adapted boundary can be tangent to the scalar reference, as in the accepted [rest action bottleneck](spectator-rest-action-bottleneck.md). No assertion about every possible tube shape follows from (24). The annular relabeling also does not alter the factorization (17e): it does not turn a component already inside the common return into new independent feedback.

## Remaining geometry

The actual map (2) covers its stated incoming image and gives a lossless finite exterior component relative to the radial boundary. Equation (17e) places that component inside the accepted common first return. The construction supplies neither an open invariant set under repeated return nor a map from the complete outgoing boundary to the complete incoming boundary.

After the return, the selected and occupied variables need not match their launch values. Iteration would require a new coverage statement relating \(D_{\mathrm{in},r}\) to an interior propagation domain and its next outgoing image. The accepted all-spin-three ports alone do not establish that relation.

The concrete advance is therefore a nonzero full-normal partial return with exact covered input, regular physical data, and explicit source transport. A global return law or a minimal-domain spectral conclusion still requires additional geometry and operator analysis.
