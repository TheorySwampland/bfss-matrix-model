# Spectator planar constraint slice

Date: 2026-10-22. Batch: 073. Status: constraint and symmetry geometry along the actual connected planar tail; new deductions await independent review. The unit [ENTRY](../ENTRY.md) was read fully. Inputs are the accepted [full ninety-dimensional planar spectrum](spectator-planar-c-escape.md#autonomous-rescaling-and-mode-count), the [actual connected negative-planar tail](spectator-planar-finite-flight.md#actual-attachment), and its [fixed-space embedding](spectator-fixed-section-outgoing-map.md#concrete-reduced-attachment-system). No CAPD flight, coefficient certificate, or Hessian is rerun.

## Result

The three positive shear exponents \(2,1,1\) of the planar projective dynamics are genuine transverse directions. The energy constraint removes the stable radial dual, and quotienting Hamiltonian time removes the positive radial exponent \(1\). The three physical rotation constraints remove stable rotational duals; quotienting rotations removes the three zero exponents. These operations do not remove a shear instability.

The actual batch-069 perpendicular phase has one common spatial direction throughout the tail, including its configuration zero crossings. Its exact \(SO(6)\) stabilizer is \(SO(5)\), and its full phase-space moment differential has rank five. The generic rank-fifteen argument for a rank-five perpendicular configuration does not apply.

After the linearized energy and moment constraints and their characteristic directions are removed, the resulting linear symplectic slice has dimension \(72\), with \(69\) stable and three unstable projective directions. It still carries an \(SO(5)\) action and a quadratic zero-moment condition. It is not a smooth seventy-two-dimensional physical quotient. The fixed rank-one orbit-type stratum has dimension \(32\) after energy and Hamiltonian-time reduction; the nearby principal stratum has dimension \(52\).

## Constraint dual and time direction

Write \(u=T-t\), \(\tau=-\log u\), \(Q=uq\), and \(P=u^2Gp\), with the actual kinetic matrix \(G\). The rescaled flow is

$$
Q'=P-Q,\qquad P'=-2P-G\nabla V_4(Q).
\tag{1}
$$

The limiting point of the actual tail is \((An,An)\), where \(A=\sqrt{2/(3\mu)}\) and \(n\) is the negative planar unit cubic. The sign does not change the accepted Hessian or mode counts. Define

$$
\mathcal H(Q,P)=\frac12P^{\mathsf T}G^{-1}P+V_4(Q),
\qquad
\mathcal J_\xi(Q,P)=P^{\mathsf T}G^{-1}\xi Q.
$$

Physical conservation gives the exact identities

$$
\mathcal H=u^4H,\qquad \mathcal H'=-4\mathcal H,
\qquad
\mathcal J_\xi=u^3J_\xi,\qquad
\mathcal J_\xi'=-3\mathcal J_\xi.
\tag{2}
$$

The same equations hold for their differentials along an actual variational solution. In particular, zero energy and charge select conserved linear conditions; they do not justify deleting whichever configuration coordinates appear inconvenient.

The constant two-form in these rescaled coordinates is
\(\Omega_0=dQ\wedge G^{-1}dP\). Equation (1) is conformally symplectic with multiplier \(e^{-3\tau}\). Thus two eigenmodes can pair symplectically only when their exponents add to \(-3\). At the ray, the relevant pairings are

| Pair | Constraint dual | Characteristic direction |
| --- | --- | --- |
| Radial \(c\) | \(-4\), detected by \(dH\) | \(+1\), Hamiltonian time or blowup-time change |
| Physical rotation, three copies | \(-3\), detected by \(dJ_{SO(3)}\) | \(0\), physical rotation |
| Axial shear | \(-5\) | \(+2\), genuine shear departure |
| Two off-axis shears | \(-4\) | \(+1\), genuine shear departure |

For example, at \(u=1\), a stable radial variation \((\delta Q,\delta P)=(\epsilon n,-3\epsilon n)\) has

$$
dH=\frac{5A}{\mu}\epsilon.
\tag{3}
$$

For \(r_i=\xi_i(An)\), a stable rotational variation \((r,-2r)\) has

$$
dJ_{\xi_i}=\frac3\mu\langle r_i,r\rangle.
\tag{4}
$$

The rotational Gram matrix is positive definite because the planar cubic has finite stabilizer. These accepted nonzero differentials identify one radial and three rotational stable duals. They do not select the other two stable \(-4\) shear modes merely because their exponents coincide with the radial one.

On the actual coupled tail, use the transported or smoothly corrected versions of these directions. Equations (2) remain exact, and the rank-four constraint block persists sufficiently far along the tail. A growing shear variation can be corrected by stable dual variations to have \(\delta H=\delta J_{SO(3)}=0\) without changing its leading growing shear coefficient. Thus the three positive shear directions survive on the constrained space. The argument is not raw-coordinate deletion at a nonzero coupled point.

Time and rotation themselves are tangent to the zero-constraint surface. The time Jacobi field is \((\dot q,\dot p)\); its leading rescaled term has exponent \(+1\) and is radial. Rotation Jacobi fields have limiting exponent zero. Consequently energy removes the radial stable dual, while the time quotient removes its positive partner; charge removes the rotational stable duals, while the rotation quotient removes their zero partners. Starting from the accepted \((83,3,4)\) stable/zero/unstable count gives

$$
(83-4)\text{ stable}+3\text{ unstable}=82
\tag{5}
$$

before treating the singular perpendicular moment geometry.

## Exact perpendicular stabilizer

Write the perpendicular configuration and momentum as real \(6\times5\) matrices \(B,\Pi\), using a trace-orthonormal color basis. On the actual connected orbit,

$$
B=n_6\otimes\beta(t)F,\qquad
\Pi=n_6\otimes\pi(t)F,
\qquad F=O_{12},\quad \|F\|=1,\quad \pi=2\dot\beta.
\tag{6}
$$

The spatial unit vector \(n_6\) is fixed. The scalar perpendicular equation is homogeneous in \(\beta\). Its nonzero initial phase therefore cannot reach \((\beta,\dot\beta)=(0,0)\) at a finite time, by uniqueness. At every finite point on the tail, an \(SO(6)\) element fixes (6) exactly when it fixes \(n_6\). Hence

$$
\operatorname{Stab}_{SO(6)}(B,\Pi)=SO(5),\qquad
\dim SO(6)\cdot(B,\Pi)=5.
\tag{7}
$$

This remains true when \(\beta=0\): then \(\pi\ne0\) fixes the same spatial direction. Configuration rank alone is insufficient to determine this phase stabilizer.

Use the moment convention \(J_6=\Pi B^{\mathsf T}-B\Pi^{\mathsf T}\), and take \(n_6=e_1\). Its only potentially nonzero differential entries at (6) are

$$
(\delta J_6)_{i1}
=\beta\langle\delta\Pi_i,F\rangle
-\pi\langle\delta B_i,F\rangle,
\qquad i=2,\ldots,6.
\tag{8}
$$

They are five independent functionals because \((\beta,\pi)\ne(0,0)\). All entries with both indices greater than one have zero differential. Thus \(\operatorname{rank}dJ_6=5\), not fifteen. At a zero of \(\beta\), this rank is supplied by position variations, so it is also incorrect to count it only in the momentum variables.

Sufficiently far along the negative-planar tail, the physical \(SO(3)\) action has no infinitesimal stabilizer: its action on \(c\) alone is injective near the planar limit. A combined stabilizer cannot cancel that action using \(SO(6)\), which acts only on \(b\). Therefore the identity component of the full physical stabilizer is \(SO(5)\), the physical orbit has dimension eight, and \(d(J_3,J_6)\) has rank eight. Possible remaining finite stabilizers only add finite local identifications. These conclusions propagate to every finite point of this same connected orbit: an equivariant flow map and its inverse preserve the point stabilizer exactly.

The Hamilton field is independent of these eight rotation fields because \(|c|\) is strictly increasing late in the tail, whereas rotations preserve it. This independence also holds at every finite point of the connected orbit. If the Hamilton field equaled a physical rotation field at one point, equivariance and uniqueness would make its entire trajectory the corresponding compact group orbit, contradicting the proved escape. Consequently the common linear constraint kernel has dimension \(90-9=81\), and the null space of its restricted symplectic form is the nine-dimensional span of time and physical rotation fields. Its linear symplectic quotient has dimension

$$
81-9=72.
\tag{9}
$$

## Five exact gauge pairs

For each unused spatial copy, the \(F\)-profile variational coordinate \(x_i\) obeys the same scalar equation as \(\beta\). Indeed, the exact \(SO(6)\) rotation Jacobi field is \(x_i=\beta\). The corresponding symmetric color Hessian therefore preserves the \(F\) line and its orthogonal complement; continuity extends this statement across zeros of \(\beta\). The moment variation is the exact Wronskian

$$
(\delta J_6)_{i1}
=2\left(\beta\dot x_i-\dot\beta x_i\right).
\tag{10}
$$

Imposing its zero value forces \(x_i=k_i\beta\). This follows by differentiating \(x_i/\beta\) where \(\beta\ne0\), and extends across its zeros by uniqueness for the common scalar ODE. The remaining variation is precisely a spatial rotation. Thus the moment condition and rotation quotient remove one complete two-dimensional phase pair in each of the five unused copies.

The accepted limiting \(F=O_{12}\) mode has projective roots
\(-3/2\pm i\sqrt{11/20}\). These ten removed directions are therefore projectively stable, not additional rotational zero roots. The [actual-tail transfer analysis](spectator-planar-tail-indicial.md) proves that the balanced oscillatory amplitude of \(\beta\) is nonzero. This prevents degeneration of the asymptotic gauge normalization, while (10) already gives the exact finite-time pair removal.

Removing these five pairs from (5) gives

$$
69\text{ stable}+3\text{ unstable}=72
\tag{11}
$$

for the linear slice. At the pure \(c\) limiting ray, by contrast, \(B=\Pi=0\) and \(dJ_6=0\). The rank-five reduction along the actual orbit cannot be replaced by the rank-zero differential at that limiting point.

## Residual quadratic constraint

The remaining \(SO(5)\) moment constraint is visible in elementary local coordinates. First work at a point with \(\beta\ne0\). Align the spatial vector in the \(F\) configuration column with the first axis and write

$$
B=\begin{pmatrix}r&a^{\mathsf T}\\0&N\end{pmatrix},\qquad
\Pi=\begin{pmatrix}p&d^{\mathsf T}\\z&K\end{pmatrix},
\qquad r\ne0,\qquad N,K\in\mathbb R^{5\times4}.
\tag{12}
$$

The five off-axis moment equations solve exactly for

$$
z=\frac{Nd-Ka}{r}.
$$

On this gauge section the canonical one-form is
\(p\,dr+d\cdot da+\operatorname{tr}(K^{\mathsf T}dN)\). The residual spatial group is \(SO(5)\), acting on the rows of \(N,K\), and its remaining moment is exactly

$$
J_5(N,K)=KN^{\mathsf T}-NK^{\mathsf T}.
\tag{13}
$$

At a zero of \(\beta\), an \(SO(6)\)-equivariant canonical interchange of the selected configuration and momentum columns makes the nonzero phase column into a configuration column. The same local construction applies. Thus a configuration zero does not change the local reduction type.

At the actual rank-one phase, \(N=K=0\). The ten components in (13) have zero differential there, but their quadratic condition is not vacuous. For instance, taking the first column of \(N\) along one row and that of \(K\) along a different row gives a nonzero antisymmetric matrix in (13). Such a direction satisfies every linearized residual moment equation but cannot be the derivative of a zero-moment curve unless its quadratic moment also vanishes.

After also reducing the three regular physical rotations, the local model consists of thirty-four smooth symplectic coordinates and the residual reduction

$$
T^*\mathbb R^{5\times4}\big/\!\big/_{0}SO(5),
\tag{14}
$$

up to finite identifications. Formula (12) gives the perpendicular part explicitly; a local orientation chart for the finite-isotropy cubic supplies the three physical rotation coordinates and their regular momenta. At the vertex of (14), its linear symplectic slice has dimension forty, explaining the seventy-four-dimensional rotation slice and the seventy-two-dimensional slice after energy and time. The quadratic equation (13) and its residual quotient remain to be performed.

The fixed rank-one orbit-type stratum instead sets \(N=K=0\). Equivalently, before taking the quotient, choose a common spatial line, arbitrary perpendicular position and momentum profiles in that line, and the thirty occupied phase coordinates. Its dimension is \(5+10+30=45\). Its \(SO(6)\) moment vanishes identically. Imposing \(H=J_3=0\) removes four dimensions; quotienting the eight physical orbit directions and Hamiltonian time removes nine more. Hence its reduced exterior-section dimension is

$$
45-4-8-1=32.
\tag{15}
$$

This is the local orbit-type stratum containing the actual tail; it is larger than the specially chosen twelve-dimensional fixed system used to construct that tail. Within it, the accepted limiting count is twenty-nine stable and three unstable projective directions. Restricting the local planar escape manifold to this stratum therefore retains three shear matching conditions; symmetry reduction has not turned it into an open attracting set.

On a nearby principal stratum of (14), a rank-four \(N\) has trivial \(SO(5)\) stabilizer. Its ten regular moment conditions and ten-dimensional quotient reduce forty dimensions to twenty. Thus the corresponding full physical quotient has dimension \(34+20=54\), or \(52\) after energy and time. Neither \(52\) nor \(32\) equals the unreduced linear-slice count \(72\).

## Projective and canonical count

A normalized configuration-momentum chart such as \((q/|c|,Gp/|c|^2)\) removes the radial dilation direction. At the exact ray that direction coincides with the time direction, so it removes the radial \(+1\) mode. It does not remove the two shear \(+1\) modes or the shear \(+2\) mode. On the actual coupled tail, dilation and time are generally different vectors: the dilation \((q,p)\mapsto(\lambda q,\lambda^2p)\) scales the symplectic form by \(\lambda^3\) and is not another canonical gauge symmetry. It must not be subtracted a second time from (9) or (15).

A fixed sufficiently large section \(|c|=R\) is a genuine local transversal to Hamiltonian time along this tail. On \(H=0\), using that section implements the time reduction without inventing a further dilation constraint.

The [canonical indicial calculation](spectator-planar-canonical-indicial.md) makes a separate metric distinction. Canonical balancing shifts each projective exponent by \(3/2\). A paired configuration eigenvalue \(\ell\) therefore gives canonical roots \(\pm\sqrt{\ell+9/4}\). The accepted forty-five configuration modes give twenty-nine real pairs and sixteen imaginary pairs, even though eighty-three first-order directions were stable in projective coordinates. Using only those accepted multiplicities, the successive counts are

| Space | Real canonical pairs | Imaginary canonical pairs | Real dimension |
| --- | ---: | ---: | ---: |
| Full balanced phase space | 29 | 16 | 90 |
| Energy/time and physical \(SO(3)\) reduced linear slice | 25 | 16 | 82 |
| Also remove the five effective \(SO(6)\) pairs | 25 | 11 | 72 |
| Fixed rank-one orbit-type stratum after energy/time | 10 | 6 | 32 |

The last row retains one spatial copy of all five perpendicular color profiles. The forty-dimensional residual \(SO(5)\) representation contributes fifteen real and five imaginary pairs to the preceding row, before its quadratic reduction. These are limiting balanced mode counts along the actual tail, with the transported interpretation supplied by the indicial analysis; they are not a declaration that raw coordinate blocks diagonalize the finite coupled system.

The distinction between projective attraction, canonical real or imaginary pairs, and genuine constraint reduction is essential. The actual connected orbit is a classical constrained trajectory. The calculations above supply neither an open escape basin in the full phase space nor a quantum domain, exterior boundary condition, or full-fiber normalizable state.
