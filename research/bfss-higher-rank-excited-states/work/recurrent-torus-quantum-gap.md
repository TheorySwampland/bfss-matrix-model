# Recurrent torus quantum gap

Date: 2026-10-16. Batch: 050. Status: a localized quantum residual estimate and a phase-space collar alternative near the exact recurrent torus; pending independent review. The unit [ENTRY](../ENTRY.md) was reread fully. Inputs are the [complete quartic operator](weighted-quartic-core-operator.md), the [zero-charge recurrent torus](zero-charge-recurrent-torus.md), and the new [analytic physical Floquet pair](recurrent-torus-instability.md). No old coefficient calculation or Floquet integration is rerun.

## Result

Let $\Lambda$ be the compact symmetry saturation of the zero-charge recurrent torus at fixed nonzero amplitude. For the exact rescaled operator

$$
P_{h,R}=R^{-4}U_R(K-\lambda)U_R^{-1}
=\frac12(hD)^{\mathsf T}G(hD)+V_4+hF-\lambda R^{-4},
\qquad h=R^{-3},
\tag{1}
$$

there is a microlocal residual bound

$$
\boxed{\qquad
\|P_{h,R}v_h\|\ge
\frac{c h}{\log(1/h)}\|v_h\|
\qquad}
\tag{2}
$$

for profiles confined, with negligible microlocal tails, to an adapted phase-space tube of radius

$$
\rho_h=\varepsilon h^{1/4}
\tag{3}
$$

around $\Lambda$, with sufficiently small fixed $\varepsilon>0$. All directions normal to $\Lambda$ in phase space are included in this radius, including longitudinal action variables. For the uncut vector in (2), negligible tails means both $\|(1-\chi_{\rho,h})v_h\|=o(\|v_h\|)$ and $\|P_{h,R}(1-\chi_{\rho,h})v_h\|=o(h/L_h)\|v_h\|$, where $L_h=\log(1/h)$ and the cutoff is as in (21). The precise cutoff version, which does not require these tail assumptions, is (24) below. The estimate also holds for $\rho_h=h^\alpha$ with any fixed $1/4<\alpha<1/2$.

The complete 45-variable operator, full finite Clifford fiber, fixed inherited covariance, and actual minimal domain are retained. No stable normal ground state or scalar fermion expectation is introduced. Only the five analytically certified hyperbolic pairs are used; every other quadratic direction remains present.

In original quartic variables, (2) becomes

$$
\boxed{\qquad
\|(K-\lambda)u_R\|\ge
\frac{cR}{\log R}\|u_R\|.
\qquad}
\tag{4}
$$

The tube (3) allows configuration deviations $O(R^{1/4})$ and momentum deviations $O(R^{5/4})$ from the scaled recurrent set, in its adapted canonical coordinates. Thus a normalized minimal-domain approximate eigenvector with residual $o(1)$ cannot remain in this tube with the required negligible tails. A limiting measure supported on $\Lambda$ does not by itself impose this shrinking-tube condition.

The proof uses a bounded logarithmic observable and a fixed-period Floquet frame. It requires no propagation or Egorov estimate over a time growing like $\log(1/h)$.

## Uniform phase-space tube

The configuration stabilizer can increase at special alignments, so a configuration-only orbit slice is insufficient. The full phase-space stabilizer is constant. Along the torus the two vectors $(a,p_a)$ are nonzero and orthogonal, with fixed norms. An element of $\operatorname{SO}(3)$ fixing both is the identity. In the perpendicular spatial factor, $(b,p_b)$ occupies one common spatial line, leaving the unused $\operatorname{Spin}(5)$ as the continuous stabilizer.

The two torus phases are also independent modulo group motion. A group tangent equal to a torus-phase tangent must, from $(a,p_a)$, have its color generator along the third axis. The weight-zero components of both $B$ and $p_B$ then force the coefficient of the $B$ phase tangent to vanish: those two components are proportional to $\cos\phi_b$ and $\sin\phi_b$, and their squares cannot vanish together. The color generator must consequently vanish as well. Hence

$$
\dim\Lambda=8+2=10.
\tag{5}
$$

There are only finite phase identifications. After fixing the oriented frame supplied by $(a,p_a)$, the weight-zero components of $(B,p_B)$ determine $\phi_b$. Their joint weight-two component is nonzero and determines $\phi_a$ modulo $\pi$. The remaining identifications are the corresponding half turns, including $u\mapsto-u$ together with $\phi_b\mapsto\phi_b+\pi$. One may work on the resulting compact finite cover and retain its identifications in the coefficient bundle. There is no continuous rank collapse.

The torus is isotropic: its canonical one-form has constant coefficients in its two angle variables. The group orbit is isotropic because its moment map is zero, and the cross pairing of a group tangent with a torus tangent is a derivative of that same zero moment map. Therefore $\Lambda$ is a compact isotropic submanifold, with the harmless finite-cover description just stated.

Its symplectic normal bundle is

$$
N=(T\Lambda)^\omega/T\Lambda,
\qquad \operatorname{rank}_{\mathbb R}N=70.
$$

The analytic instability result supplies a rank-ten symplectic subbundle

$$
N=E_{\mathrm{hyp}}\oplus E_{\mathrm{rest}},
\qquad
E_{\mathrm{hyp}}\simeq E^u\oplus E^s,
\qquad \operatorname{rank}E^u=\operatorname{rank}E^s=5.
\tag{6}
$$

This is a physical subbundle of the full variational system. The unused spatial blocks decouple at quadratic order. Their hyperbolic modes satisfy the linearized moment constraint and are symplectically orthogonal to the neutral spatial-orbit modes. The invariant symplectic orthogonal complement therefore contains all remaining directions. In particular, this is not a selection of a quadratic subblock with unexamined cross terms.

Normalize the expanding and contracting Floquet vectors to be symplectic duals and use the same frame in all five spatial copies. Their common exponent is $\gamma>0$, with a positive lower bound supplied by the analytic coefficient box. Over the full $B$ phase period the real Floquet frame is periodic. The unused spatial group acts orthogonally and identically on the two five-dimensional factors.

For clarity, the finite-order tube construction can be made without a configuration quotient. Choose an invariant symplectic connection on $N$ preserving (6) and the Floquet Euclidean structure. The model $T^*\Lambda\oplus N$ carries the form obtained by differentiating

$$
I\,d\vartheta+\frac12\omega_N(z,\nabla z).
\tag{7}
$$

An equivariant tubular map with the prescribed symplectic derivative identifies this form with the ambient form along the zero section. The fiber-homotopy primitive of their difference vanishes to second order. Relative Moser integration consequently fixes $\Lambda$ and its derivative and gives a symplectic tube. Compactness supplies a uniform neighborhood. Choosing the prescribed derivative to be the Floquet splitting makes its full quadratic Hamiltonian split as in (8) below, including the connection contribution. This construction uses all ten longitudinal canonical pairs and all 35 normal pairs.

## Finite-order quantum normal form

Quantize the fixed symplectic tube locally by microlocally unitary Fourier integral maps. Only the expansion through order $h$ is needed: local generating functions give the canonical map, the leading half-density makes the map unitary at principal order, and the next amplitude equation makes the conjugated error $h^2$ times a uniformly bounded operator on a fixed compact phase neighborhood. These are fixed neighborhoods and fixed transformations; no $h$-dependent evolution time enters this step.

Action and Maslov holonomies are retained in the model section space. They need not satisfy a Bohr–Sommerfeld condition, because no global eigenfunction is being constructed. Their scalar or spectator action cancels in conjugation of the observable below. On $E_{\mathrm{hyp}}$, frame transitions are

$$
X'=OX,\qquad \Xi'=O\Xi,\qquad O\in O(5).
$$

The induced connection acts by the corresponding angular momenta. Both radial logarithms used below commute with these generators, so the observable glues. Central metaplectic signs and pair parity have the same property. Inherited finite identifications are kept as their prescribed unitary actions; they do not require selecting a scalar fermion state.

Only the selected five-pair bundle is given a global stable/unstable polarization. The remaining thirty pairs are local Darboux variables; their metaplectic transition operators act on the spectator factor and commute with the radial observable. No global cotangent-space realization of the entire normal bundle is assumed.

Write $\vartheta$ for the longitudinal variables, $I$ for their centered actions, and $(Z,\zeta)$ for the 35 normal pairs in these local charts. The selected five pairs are $(X,\Xi)$. The conjugated operator has the form

$$
\begin{aligned}
\widetilde P_{h,R}={}&T_{\Lambda,h}
+\frac\gamma2(X\cdot\Xi+\Xi\cdot X)
+Q_{\mathrm{rest},h}\\
&+\operatorname{Op}_h^w(r_3)
+hF_0(\vartheta)
+h\operatorname{Op}_h^w(F_1)
+h^2E_h-\lambda R^{-4}.
\end{aligned}
\tag{8}
$$

Here $\Xi=hD_X$. The tangential operator $T_{\Lambda,h}$ includes the torus motion and the connection. The operator $Q_{\mathrm{rest},h}$ is the complete remaining scalar quadratic form, including longitudinal actions; no sign assumption is imposed on it. Both commute with the fixed-frame radial observable below. Exact invariant symplectic splitting is essential: there is no untreated $IX$, $I\Xi$, or spectator-pair quadratic term.

Set $w=(I,Z,\zeta)$. On a fixed neighborhood,

$$
r_3(\vartheta,w)=O(|w|^3),
\qquad F_1(\vartheta,w)=O(|w|),
\qquad \|E_h\|\le C.
\tag{9}
$$

The corresponding differentiated Taylor bounds are uniform. The scalar $r_3$ includes the nonlinear Hamiltonian and the cubic terms generated by the canonical and Floquet changes. The entire matrix subprincipal term is retained in $F_0+F_1$. This includes the original Clifford term and any finite-type or frame contribution from the transfer. The operator $F_0(\vartheta)$ acts only on the finite coefficient fiber and the base, and hence commutes with the scalar transverse observable. No matrix eigenvalue or spin transport gap is needed.

The construction can be carried out equivariantly. Equivalently, the resulting scalar observable can be averaged over the compact inherited symmetry action: its norm does not increase, its positive-commutator inequality is preserved on the invariant tube, and it acts on the original fixed-covariance sector. This keeps the actual minimal-domain problem throughout.

## Bounded logarithmic observable

Put $L_h=\log(1/h)$ and define, by functional calculus,

$$
F_h(X)=\log\frac{|X|^2+h}{|X|^2+1},
\qquad
F_h(\Xi)=\log\frac{|\Xi|^2+h}{|\Xi|^2+1},
$$

$$
\boxed{\qquad A_h=\frac{F_h(X)-F_h(\Xi)}{L_h},
\qquad \|A_h\|\le1.\qquad}
\tag{10}
$$

The norm bound follows from $-L_hI\le F_h\le0$. This is an $O(5)$-invariant observable on the entire selected five-pair bundle.

The dilation commutator is exact:

$$
\begin{aligned}
\frac{i}{h}\left[
\frac\gamma2(X\cdot\Xi+\Xi\cdot X),A_h\right]
=\frac{2\gamma}{L_h}\left[
\frac{|X|^2}{|X|^2+h}
+\frac{|\Xi|^2}{|\Xi|^2+h}\right.\\
\left.-\frac{|X|^2}{|X|^2+1}
-\frac{|\Xi|^2}{|\Xi|^2+1}
\right].
\end{aligned}
\tag{11}
$$

The first two terms obey the dimension-independent uncertainty bound

$$
\frac{|X|^2}{|X|^2+h}
+\frac{|\Xi|^2}{|\Xi|^2+h}\ge c_0I,
\qquad c_0=\frac{1-1/\sqrt{2\pi}}5>0.
\tag{12}
$$

To prove it, scale one coordinate by $\sqrt h$ and let
$E=1_{\{|x|\le1/2\}}$, $F=1_{\{|D_x|\le1/2\}}$.
The Fourier kernel gives $\|EF\|\le1/\sqrt{2\pi}$, and the two-projection identity gives $E+F\le(1+\|EF\|)I$. Therefore

$$
\frac{x^2}{1+x^2}+\frac{D_x^2}{1+D_x^2}
\ge\frac{2-E-F}{5}\ge c_0I.
$$

The five-dimensional fractions dominate these one-coordinate fractions. Tensoring all other variables and the complete finite fiber preserves the bound.

For a profile in a phase tube of radius $\rho$, the final two terms in (11) have expectation at most $C\rho^2\|v\|^2$, up to negligible microlocal tails. Thus the quadratic normal form gives a positive term of order $h/L_h$, uniformly in every spectator direction.

## Exact remainder control

The logarithmic scale does not require a Moyal expansion with uncontrolled derivatives. For the radial logarithm use the exact heat representation

$$
F_h(X)=-\int_0^\infty
(e^{-ht}-e^{-t})e^{-t|X|^2}\,\frac{dt}{t}.
\tag{13}
$$

If $B$ and its commutators with the five components of $X$ are bounded, Duhamel's formula and
$\|X_j e^{-s|X|^2}\|\le C s^{-1/2}$ imply

$$
\|[B,e^{-t|X|^2}]\|
\le C\sqrt t\sum_{j=1}^5\|[B,X_j]\|.
$$

Integration of (13), and the corresponding formula for $\Xi$, give

$$
\boxed{\quad
\|[B,A_h]\|
\le\frac{C(h^{-1/2}-1)}{L_h}
\sum_{j=1}^5
\bigl(\|[B,X_j]\|+\|[B,\Xi_j]\|\bigr).
\quad}
\tag{14}
$$

For a Weyl operator the commutators with these linear coordinates are exact first derivatives of its symbol. Cut $r_3$ off smoothly inside an enlarged tube of radius $C\rho$. Its pair derivatives have operator norm at most $C\rho^2$:

$$
\|\operatorname{Op}_h(\partial_{X_j}r_{3,\rho})\|
+\|\operatorname{Op}_h(\partial_{\Xi_j}r_{3,\rho})\|
\le C\rho^2.
\tag{15}
$$

Indeed, after dividing the transverse coordinates and actions by $\rho$, their symbol derivatives are bounded and the effective normal semiclassical parameter is $h/\rho^2\le1$. Longitudinal derivatives remain uniformly bounded. Equation (14) then proves

$$
\left\|i[\operatorname{Op}_h(r_{3,\rho}),A_h]\right\|
\le\frac{C\sqrt h\,\rho^2}{L_h}.
\tag{16}
$$

The same argument for the smooth full matrix $hF_1$ gives

$$
\|i[h\operatorname{Op}_h(F_1),A_h]\|
\le\frac{Ch^{3/2}}{L_h}.
\tag{17}
$$

The term $hF_0(\vartheta)$ commutes exactly. Finally,

$$
\|i[h^2E_h,A_h]\|\le Ch^2.
\tag{18}
$$

These estimates use the entire Clifford operator. They also show why a cubic remainder is sufficient, while an untreated quadratic cross term would not be: its pair derivative would have size $O(\rho)$ in place of $O(\rho^2)$ in (15).

For $\rho=\varepsilon h^{1/4}$, (16) is at most $C\varepsilon^2h/L_h$. Choose $\varepsilon$ sufficiently small relative to $\gamma c_0$, then take $h$ small. Equations (11)–(18) yield

$$
\langle v,i[\widetilde P_{h,R},A_h]v\rangle
\ge\frac{c h}{L_h}\|v\|^2
\tag{19}
$$

on profiles in the inner tube, modulo negligible transfer and cutoff errors. The same absorption holds with $\rho=h^\alpha$, $1/4<\alpha<1/2$.

Here the lower restriction $\alpha<1/2$ is used for microlocal separation. Smooth nested cutoffs at scale $\rho$ have remainders $O_N((h/\rho^2)^N)$ for arbitrary fixed $N$. The logarithm acts at the smaller scale $\sqrt h$; its heat representation gives the same off-support control after inserting nested cutoffs. For the stated fixed powers of $h$, these errors are $O(h^N)$ to any prescribed order by taking enough terms. No assertion is made for an arbitrary width only marginally larger than $\sqrt h$.

Since $A_h$ is bounded, the exact residual pairing gives

$$
|\langle v,i[\widetilde P_{h,R},A_h]v\rangle|
\le2\|\widetilde P_{h,R}v\|\,\|v\|.
\tag{20}
$$

This proves (2) with a possibly smaller constant. A real energy shift commutes with $A_h$ and does not affect the argument.

## Actual candidate and collar estimate

Here is a cutoff formulation that makes the profile assumption precise. Choose invariant nested scalar phase-space cutoff symbols in the symplectic tube and pull them back to the original phase variables. Quantize them there directly as properly supported scalar Weyl operators. Let $\chi_{\rho,h}$ be bounded, equal to one on an inner tube, and supported in a tube of radius less than $\rho/2$. Let $\Gamma_{\rho,h}$ equal one on an enlarged full derivative support of the first symbol and be supported in a larger transition collar, away from the zero section. Both have uniform operator bounds. Fixed outer coordinate cutoffs provide proper support. Transfer to the normal chart is used only to apply (21), not to define the original cutoff commutator.

For any actual compact smooth inherited vector $u$, the transferred vector $\chi_{\rho,h}u$ satisfies the microlocal support conditions used above, with errors $O(h^N)\|u\|$ for any prescribed $N$. Thus

$$
\frac{ch}{L_h}\|\chi_{\rho,h}u\|
\le\|P_{h,R}\chi_{\rho,h}u\|+O(h^N)\|u\|.
\tag{21}
$$

For completeness, the cutoff commutator is bounded on the original full space. The Hamilton vector field is tangent to $\Lambda$, so on the shrinking collar
$H_p\chi_{\rho}=O(1)$, uniformly. The exact polynomial Weyl formula for the original operator gives

$$
\|[P_{h,R},\chi_{\rho,h}]u\|
\le Ch\|\Gamma_{\rho,h}u\|
+C\left(\frac{h^2}{\rho}+\frac{h^3}{\rho^3}+h^2\right)\|u\|
+O(h^N)\|u\|.
\tag{22}
$$

The first remainder is the full linear Clifford commutator, and the second is the cubic Moyal term of the quartic scalar potential. The $h^2$ allowance covers the fixed finite-order transfer. Since $\Gamma_{\rho,h}$ equals one near the entire derivative support, separated-support calculus factors the principal commutator through it with errors $O(h^N)$ to any prescribed order. The polynomial Moyal formula is applied literally in the original variables; no uniform Egorov expansion for an $h$-dependent cutoff is assumed. In particular, (22) is an operator bound on an arbitrary candidate, not a derivative assumption on that candidate.

Combining (21)–(22) gives

$$
\begin{aligned}
\|\chi_{\rho,h}u\|
\le{}&C\frac{L_h}{h}\|P_{h,R}u\|
+CL_h\|\Gamma_{\rho,h}u\|\\
&+C L_h\left(\frac h\rho+\frac{h^2}{\rho^3}+h\right)\|u\|
+O(h^N)\|u\|.
\end{aligned}
\tag{23}
$$

For every tube width stated above, the coefficient on the second line tends to zero. Therefore

$$
\boxed{\quad
\|\chi_{\rho,h}u\|
\le C\frac{\log(1/h)}h\|P_{h,R}u\|
+C\log(1/h)\|\Gamma_{\rho,h}u\|
+o(1)\|u\|.
\quad}
\tag{24}
$$

The formula is first proved on the actual compact smooth domain. The cutoffs and all terms in (22) are bounded operators for fixed $h$, so graph closure extends it to the actual minimal domain. No self-adjoint extension or incoming/outgoing condition at infinity is chosen.

If $u_h$ is normalized and its original quartic residual tends to zero, then (1) gives $\|P_{h,R}u_h\|=o(h^{4/3})$. The first term in (24) tends to zero. Positive inner-tube mass consequently forces

$$
\boxed{\qquad
\|\Gamma_{\rho,h}u_h\|\ge\frac c{\log(1/h)}
\qquad}
\tag{25}
$$

for small $h$. Thus the squared phase-space collar norm must be at least of order $\log(1/h)^{-2}$. In particular, concentration in the inner tube with collar norm $o(1/\log(1/h))$ is impossible at the target residual scale. The collar here is a bounded phase-space cutoff; it is not an unbounded derivative stress.

## Scope

This establishes a quantum obstruction near the recurrent set which was unavailable from strict classical escape: transverse uncertainty and the five physical unstable pairs give the localized $h/\log(1/h)$ gap, even though the longitudinal classical motion is recurrent.

It does not prove exclusion for every sequence whose limiting measure is supported on $\Lambda$. Such a sequence may approach the set more slowly than $h^{1/4}$, retain the collar mass required by (25), or distribute its mass over many configuration scales. Nor does the proof classify the remaining transverse Floquet directions, construct a Weyl sequence elsewhere, or establish a global residual gap. Its unconditional arbitrary-candidate consequence is the bounded-observable collar estimate (24), with the stated shrinking radius and the complete operator retained.
