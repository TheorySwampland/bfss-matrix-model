# Supersymmetric radiation matrix

Date: 2026-10-12. Status: exact charge transport on the actual fixed-energy solution and matching kernel, using the completed exterior and finite-boundary constructions. The deduction has not been independently reviewed. It identifies a redundancy in the proposed extra radiation constraints; it establishes neither a new eigenvalue nor radiation injectivity.

## Result

The sixteen physical supercharges preserve the genuine joint kernel of the [finite core radiation matrix](finite-core-radiation-matrix.md). Their induced matrices obey the complete positive-energy Clifford algebra and are self-adjoint for the physical reconstruction Gram matrix. Interior Dirichlet poles are included in this transport.

On actual outgoing channel amplitudes, each charge is represented by an explicit invertible Hermitian matrix whose square is $E$. Consequently imposing zero radiation on every member of a supercharge orbit gives exactly the original zero-radiation condition. A threshold coefficient remains in its threshold internal-energy block and gains no positive flux by charge application. The supersymmetric compatibility equations therefore supply no additional radiation-injectivity constraint.

This conclusion concerns actual Poisson solutions and their boundary Cauchy data. It does not assume that the arbitrary finite Schur coordinate space, or the Hermitian kernel $\ker A_E$, is a Clifford module. In fact the boundary jump calculation below explains why that assumption generally fails.

## Physical charge convention

Use the supplied physical self-adjoint charges, denoted here by $Q_\alpha$, with

$$
Q_\alpha^2=H_3,
\qquad
\{Q_\alpha,Q_\beta\}=2\delta_{\alpha\beta}H_3.
\tag{1}
$$

Their common form domain, physical closure and strong commutation with $H_3$ are the input already used in [the global superspin construction](superspin-route.md#global-superspin-action). On the actual eigenspace at $E>0$, the bounded operators $c_\alpha=E^{-1/2}Q_\alpha$ are self-adjoint Clifford generators. This use of $E^{-1/2}$ is on the fixed-energy solution; it does not replace $H^{-1/2}$ by a local operator on arbitrary vectors.

Fix an exact superspin $\kappa$ with $\kappa_3>6$ and a color-conjugation sign. Its ordinary support lies in the finite sum $\mathscr M_\kappa$ of types contained in $F_{256}\otimes V_\kappa$, all with third coordinate greater than four. The preceding finite matrix theorem applies to this ordinary sum. Write

$$
K_E=\ker M_E=\ker A_E\cap\ker T_E,
\qquad
\mathscr U_E:K_E\longrightarrow
\ker(H_3|_{\mathscr M_\kappa}-E)
\tag{2}
$$

for its actual reconstruction isomorphism, and let $K_{E,\kappa}$ be the inverse image of the exact superspin/sign eigenspace. The charges preserve $K_{E,\kappa}$ after transport by $\mathscr U_E$. They need not preserve all of $K_E$: the ordinary sum can also contain fragments of other superspin multiplets. No local boundary projector onto superspin is assumed.

## Charge on boundary Cauchy data

Let $n$ point outward from the bounded core, so it points into the exterior. In a smooth collar use signed distance $t$, with $\partial_t=\partial_n$ at the interface. Write the differential charge as

$$
Q_\alpha=-i a_\alpha(t,z)\partial_t+L_\alpha(t,z,\partial_z),
\tag{3}
$$

where $L_\alpha$ contains all tangential and zeroth-order terms, including the actual BFSS matrix potential term. The normal matrices satisfy

$$
\{a_\alpha,a_\beta\}=\delta_{\alpha\beta}I,
\qquad a_\alpha^2=I/2.
\tag{4}
$$

These are the normal principal-symbol identities of (1); no fast-vacuum approximation is involved.

For a smooth physical solution of $(H_3-E)u=0$ near the boundary, let

$$
b=u|_\Sigma,
\qquad d=\tfrac12\partial_nu|_\Sigma.
\tag{5}
$$

Then the charged Dirichlet datum is exactly

$$
\boxed{b_\alpha=L_\alpha b-2i a_\alpha d.}
\tag{6}
$$

The second Cauchy datum is also fixed by $(b,d)$. In the same collar write

$$
H_3-E=-\tfrac12\partial_t^2-\tfrac12h\partial_t+K_E^{\tan},
\qquad
K_E^{\tan}=-\tfrac12\Delta_{\Sigma_t}+V-E.
\tag{7}
$$

Differentiating (3) once and using $\partial_t^2u=-2hd+2K_E^{\tan}b$ gives

$$
\boxed{
\begin{pmatrix}b_\alpha\\d_\alpha\end{pmatrix}
=
\begin{pmatrix}
L_\alpha&-2ia_\alpha\\
\tfrac12\dot L_\alpha-ia_\alpha K_E^{\tan}
&L_\alpha+ih a_\alpha-i\dot a_\alpha
\end{pmatrix}
\begin{pmatrix}b\\d\end{pmatrix}.}
\tag{8}
$$

All coefficients in (8) are evaluated at $t=0$. The formula is on the Cauchy data of physical solutions, with the physical Gauss constraint retained. It is not a claim that arbitrary smooth elliptic Cauchy data admit a local solution. Charge commutation with $H_3$ and (1) give the same Clifford identities for these Cauchy operators on that admissible solution space.

For the outgoing exterior Poisson solution $u=P_{\rm ext}^+(E)b$, the outward exterior conormal is $\Lambda_{\rm ext}^+b=-d$. Thus

$$
\boxed{
b_\alpha=B_\alpha^+(E)b,
\qquad B_\alpha^+(E)=L_\alpha+2ia_\alpha\Lambda_{\rm ext}^+(E).}
\tag{9}
$$

Applying a charge preserves the outgoing asymptotic branch. Where the target ordinary sum is covered by the exterior inverse, uniqueness therefore gives

$$
Q_\alpha P_{\rm ext}^+(E)b
=P_{\rm ext}^+(E)B_\alpha^+(E)b.
\tag{10}
$$

Here and below this identity is used either between the appropriate source and target ordinary sums or on an invariant fixed-superspin solution class. One cannot clip a charge image back to an arbitrary ordinary sum and keep the Clifford identities. On smooth admissible traces in an invariant class, (1) and (10) imply $\{B_\alpha^+,B_\beta^+\}=2E\delta_{\alpha\beta}I$. The operators in (9) are boundary differential/pseudodifferential operators; no bounded Clifford action on the entire $H^{1/2}$ boundary space is asserted.

The outgoing statement in (10) can be checked directly with the already established charge block estimates. Choose the internal point window in complete charge multiplets, so the uncut internal charge preserves each point energy and has no low/high-window cross term. On that fixed window, the retained charge is the free/internal charge plus a graph error of order $r^{-5/2}$, and the retained image of the fast complement gains at least $r^{-3/2}$ in the physical charge graph. Cut finite-window columns add arbitrary-order internal-tail errors. For the outgoing weighted space with $1<s<5/4$, these errors have positive radial $L^2$ weight and carry no leading oscillatory amplitude. Differentiating the actual outgoing branch therefore yields the matrices below. Smooth Poisson data have the required local derivatives by elliptic regularity. This uses the completed estimates; it does not replace the exterior inverse by a bare channel ansatz.

## Matching jump and interior pole

First take an energy away from an interior Dirichlet pole. Interior and exterior solutions with common boundary value $b$ have conormals $d_{\rm int}=\Lambda_{\rm int}b$ and $d_{\rm ext}=\Lambda_{\rm ext}^+b$ in their respective outward directions. Equation (6) gives

$$
\boxed{
\gamma_0Q_\alpha u_{\rm int}
-\gamma_0Q_\alpha u_{\rm ext}
=-2ia_\alpha
(\Lambda_{\rm int}+\Lambda_{\rm ext}^+)b.}
\tag{11}
$$

The two charged Dirichlet traces agree when the full conormal mismatch is zero. Equation (8) then makes the charged normal traces agree as well, since the original Cauchy data and equation agree. Thus applying charges preserves actual matching automatically. It does not impose another independent interface equation.

At an interior pole let $Z_E=\ker(H_{{\rm int},D}-E)$, let $P_{\rm int}^{\rm reg}b$ be the regular interior reconstruction orthogonal to $Z_E$, and write

$$
u_{\rm int}=P_{\rm int}^{\rm reg}b+a,
\qquad a\in Z_E,
\qquad C_E^{\rm pole}b=0.
\tag{12}
$$

The last equality is the augmented compatibility equation. In (11), replace the interior conormal by

$$
d_{\rm int}=\Lambda_{\rm int}^{\rm reg}b+(C_E^{\rm pole})^*a.
\tag{13}
$$

For matched data the charged pole coordinate is exactly

$$
\boxed{
a_\alpha=P_{Z_E}Q_\alpha
\bigl(P_{\rm int}^{\rm reg}b+a\bigr).}
\tag{14}
$$

Indeed, the charged interior solution has boundary value (6), and its regular reconstruction is orthogonal to $Z_E$. Its compatibility equation follows from its being an actual homogeneous interior solution. The space $Z_E$ by itself is generally not charge invariant: a charge applied to a Dirichlet eigenvector can acquire nonzero boundary value through its normal derivative. Dropping (14), or imposing a separate Clifford multiplicity on $\dim Z_E$, would lose this boundary coupling.

This also explains the obstruction to acting on $\ker A_E$. If $A_Ex=0$ but $T_Ex\ne0$, then $M_Ex=-iT_E^*T_Ex\ne0$. Its lifted piecewise solution has a nonzero conormal mismatch; at a pole it may also have an interior compatibility residual. Equation (11) makes a nonzero charged trace jump in the former case, because $a_\alpha$ is invertible. Such a vector is not a global homogeneous solution, and the physical supercharges do not give an action on $\ker A_E$ by this construction.

## Actual radiation action

For an internal point energy $e<E$, put $k_e=\sqrt{2(E-e)}$. Retain the complete internal supermultiplet at that energy. Let $q_\alpha(e)$ be its actual SU(2) charges, $P_2$ its fermion parity, and $\theta_{{\rm rel},\beta}$ the relative fermions, normalized by $\{\theta_{{\rm rel},\alpha},\theta_{{\rm rel},\beta}\}=\delta_{\alpha\beta}$. On the channel amplitude at momentum $p=\sigma k_e\omega$, $\sigma=+$ for outgoing and $-$ for incoming, the charge is

$$
\boxed{
\mathsf Q_\alpha^\sigma(e,\omega)
=q_\alpha(e)\otimes I
+\sigma k_eP_2\otimes
(\Gamma\cdot\omega)_{\alpha\beta}\theta_{{\rm rel},\beta}.}
\tag{15}
$$

The parity factor implements the graded tensor product. Anticommutation of $q_\alpha(e)$ with $P_2$ cancels the mixed terms, so

$$
(\mathsf Q_\alpha^\sigma)^*=mathsf Q_\alpha^\sigma,
\qquad
\{\mathsf Q_\alpha^\sigma,\mathsf Q_\beta^\sigma\}
=2E\delta_{\alpha\beta}I.
\tag{16}
$$

The fixed-energy flux weight $k_e/2$ is scalar on this energy block and hence commutes with these matrices. The exact outgoing radiation map therefore obeys

$$
\boxed{
T_{\partial,E}B_\alpha^+(E)b
=\mathsf Q_\alpha^+(E)T_{\partial,E}b.}
\tag{17}
$$

This is an identity of actual amplitudes of the charged physical Poisson solution, rather than an identity for a free residual. Angular harmonic components can mix under the multiplication by $\Gamma\cdot\omega$, so all admitted target components must be retained. The companion [radiation Clifford action](radiation-clifford-action.md) records the angular/superspin multiplicity formulation and the incoming branch.

In particular,

$$
\|T_{\partial,E}B_\alpha^+b\|^2
=E\|T_{\partial,E}b\|^2,
\qquad
T_{\partial,E}B_\alpha^+b=0
\Longleftrightarrow T_{\partial,E}b=0.
\tag{18}
$$

For every normalized charge word the radiation norm is unchanged. All sixteen first-charge constraints, and every iterated constraint, are therefore redundant with the original zero-radiation condition. In particular a hypothetical embedded eigenfunction generates an entirely nonradiating multiplet.

Relative fermion parity conjugates $\mathsf Q_\alpha^+$ to $\mathsf Q_\alpha^-$; equivalently reverse $\omega$. Incoming and outgoing amplitudes thus carry equivalent Clifford modules. Where an actual scattering map is defined, its charge-intertwining relation constrains its multiplicity matrix but does not force that matrix to have full rank.

At an internal threshold $e=E$, the leading relative momentum in (15) is zero. The leading charge is $q_\alpha(E)\otimes I$ and still squares to $E$, but the flux weight is zero. Relative differentiation changes subleading threshold powers; it does not turn this energy block into an open block with $e<E$. Thus supersymmetry does not promote an allowed threshold multipole to a positive radiative loss.

The companion channel calculation makes this compatibility explicit: it conjugates the complete free/internal threshold charge to its internal Clifford action by a finite differential correction on harmonic tails. The correction preserves the leading decaying multipole and adds faster decaying harmonic descendants. Those tails and their whole charge multiplet are $L^2$ and have zero integrated flux. This is an exact channel-model calculation, not an interacting BFSS eigenstate construction; its role is to show why invertibility of the leading charge cannot remove a threshold coefficient.

## Finite kernel metric

Let $\Pi$ be the retained finite boundary/pole coordinate map of the finite core construction. For $x\in K_{E,\kappa}$, apply (6), (8), and (14) to $\psi_x=\mathscr U_Ex$, and retain the resulting low boundary and pole coordinates. This gives the exact finite charge action

$$
\mathsf q_\alpha x
=\mathscr U_E^{-1}Q_\alpha\mathscr U_Ex
=\Pi(b_\alpha,a_\alpha).
\tag{19}
$$

The eliminated high boundary coordinate is automatically the prescribed Schur lift, because the charged solution solves the matching equation. Equation (19) is defined on the genuine invariant kernel, not on arbitrary finite coordinates.

Define its positive physical Gram form by

$$
G_E(x,y)=\langle\mathscr U_Ex,\mathscr U_Ey\rangle_{L^2}.
\tag{20}
$$

Injectivity of reconstruction makes this positive definite. The charge domain and spectral identities give

$$
\boxed{
\mathsf q_\alpha^*G_E=G_E\mathsf q_\alpha,
\qquad
\{\mathsf q_\alpha,\mathsf q_\beta\}
=2E\delta_{\alpha\beta}I.}
\tag{21}
$$

In a $G_E$-orthonormal basis, $E^{-1/2}\mathsf q_\alpha$ are ordinary Hermitian generators of $\mathrm{Cl}_{16}\simeq M_{256}(\mathbb C)$. The exact superspin/sign kernel therefore has the form

$$
K_{E,\kappa}\simeq F_{256}\otimes V_\kappa\otimes\mathbb C^{m_{E,\kappa}},
\qquad
\dim K_{E,\kappa}=256\,\dim V_\kappa\,m_{E,\kappa}.
\tag{22}
$$

The charge action and ordinary rotations determine the exact superspin action on this reconstructed finite eigenspace by the usual normalized-charge formula. This permits exact superspin selection after the kernel is known; it does not supply the unknown multiplicity $m_{E,\kappa}$.

## Energy derivative on a genuine kernel

The physical Gram metric also appears in the energy derivative. The companion [matching kernel energy derivative](matching-kernel-energy-derivative.md) constructs a fixed-coordinate energy family through $E_0$, retaining the interior pole space rather than deleting it. Its augmented pole block is $(E_0-z)I$ near $E_0$, not an identically zero block.

For $x,y$ in the genuine joint kernel at $E_0$, the resulting finite form has the threshold-safe upper-half-plane limit

$$
\boxed{
\lim_{\substack{z\to E_0\\\operatorname{Im}z>0}}^{\rm nontangential}
\frac{\langle x,M(z)y\rangle}{z-E_0}
=-\langle\psi_x,\psi_y\rangle
=-G_{E_0}(x,y).}
\tag{23}
$$

The energy dependence of the high-boundary Schur lift does not add terms on the joint kernel: both the right and adjoint matching residual vanish there. Changing a valid fixed interface changes the finite coordinates but carries this form by the same reconstruction congruence. If a real $C^1$ energy chart is separately available, (23) is its negative definite derivative on the joint kernel. This supplies a nondegenerate crossing and the physical normalization metric. It supplies no sign for the derivative on general radiating vectors, and the non-tangential statement alone does not establish real $C^1$ threshold regularity or monotonicity.

## Remaining obstruction

The actual radiation map is an intertwiner on charge-invariant physical solution spaces. Splitting off the universal Clifford factor makes it the identity on $F_{256}$ tensored with an undetermined multiplicity map; including fixed superspin also splits off $V_\kappa$. Supersymmetry permits that multiplicity map to vanish or have a kernel. In the finite core problem one must additionally remember that $\ker A_E$ is not automatically such an invariant solution space.

Equations (11), (17), and (21) are the extra exact compatibility information obtained here. They show explicitly why neither applying all charges nor weighting them by the physical kernel metric proves $T_E|_{\ker A_E}$ injective. An exclusion needs a new dynamical lower bound for radiation on the complete matched core data, or an actual determination of the finite joint kernel. No such bound or kernel vector is produced in this note.
