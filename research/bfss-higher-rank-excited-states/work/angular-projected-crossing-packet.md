# Angular-projected crossing packet

Date: 2026-10-14. Status: an exact compact-group projection calculation for the established local crossing coefficient. It constructs nonzero Spin(8)-invariant contact data on which the projected leading transverse packet conversion vanishes. It does not contradict the prepared-packet theorem, whose hypothesis fixes a carrier direction and whose lower bound was never asserted in a fixed parent angular sector. The deduction awaits independent review. The unit [ENTRY](../ENTRY.md) was reread in full.

## Result

Fix a regular collinear SU(3) contact, with long-axis unit vector $e$. Its physical stabilizer is Spin(8), acting on the eight normal bend coordinates $q\in V=e^\perp$. Use unit normal coordinates as in [the transverse packet calculation](transverse-crossing-wavepacket.md). A common positive normal-coordinate factor in the vertex has no effect on the kernel identities below.

Let $C$ be a unit Spin(8)-invariant coefficient in the long-pair source space, including the Cartan Clifford factor. For a real vector $u\in V$, write

$$
J_u=\frac1{\sqrt{2\lambda}}
\bigl((K_{+,u}\otimes I)C,-(I\otimes K_{-,u})C\bigr),
\qquad \lambda=\frac{(a+b)^3}{2a^3b^3}.
\tag{1}
$$

The actual cross Gram and decorated kernel give

$$
\boxed{
\langle J_u,J_v\rangle=u\cdot v,
\qquad L_uJ_u=0,
\qquad \rho_T(R)J_u=J_{Ru}.
}
\tag{2}
$$

Here $L_u$ is the complete triangle-to-long-pair-and-double-pair derivative, and $\rho_T$ is the physical stabilizer action on the triangle fiber. The map $u\mapsto J_u$ is a linear isometric copy of the vector representation. The kernel identity is the full decorated one, retaining both occupations in its target and all Cartan states.

For fixed $\nu>0$, take the normalized normal Gaussian and a direction $u\in S^7$,

$$
\varphi_h(q)=(\pi h)^{-2}e^{-|q|^2/(2h)},
\qquad f_{h,u}(q)=\varphi_h(q)e^{i\nu u\cdot q/h}J_u.
\tag{3}
$$

Other contact variables may have a common normalized stabilizer-invariant envelope. Let $\mathsf P$ be orthogonal projection onto stabilizer-invariant states. Covariance gives its exact expression

$$
f_h(q):=\mathsf P f_{h,u}(q)
=\varphi_h(q)\int_{S^7}e^{i\nu v\cdot q/h}J_v\,d\omega(v),
\tag{4}
$$

where $d\omega$ is normalized sphere measure. Rotational symmetry makes the integral a scalar radial function times $J_q$. Consequently

$$
\boxed{L_qf_h(q)=0\quad\text{for every }q.}
\tag{5}
$$

The projected state is not zero. Its exact norm and leading asymptotic are

$$
\boxed{
\|f_h\|^2
=\int_{S^7}(u\cdot v)
\exp\left[-\frac{\nu^2}{2h}(1-u\cdot v)\right]d\omega(v)
=\frac{384}{\sqrt\pi\,\nu^7}h^{7/2}(1+O(h)).
}
\tag{6}
$$

Thus unit normalization after projection costs a factor of order $h^{-7/4}$. In particular, the old $O(h^{9/10})$ remainder cannot be divided by the projected norm to yield a useful angular-sector passage estimate.

The established leading double-pair amplitude for a fixed direction is proportional, in its exact outgoing reference, to

$$
h^{5/6}\varphi_h(q)e^{i\nu u\cdot q/h}L_{q/\sqrt h}J_u.
\tag{7}
$$

The proportionality coefficient is independent of $u$ by physical rotation covariance. Applying $\mathsf P$ to (7) gives $h^{5/6}h^{-1/2}L_qf_h(q)=0$ exactly. Therefore the previously positive transverse coefficient disappears under this legitimate stabilizer projection. A sharper analysis of the projected normalized state is necessary; positivity cannot be transferred by averaging the separate probabilities.

## Invariant coefficient

The premise that $C$ is invariant is nonempty for the actual fiber. The bosonic long coefficient

$$
C_B=\frac1{\sqrt8}\sum_{i=1}^8e_i\otimes e_i
\tag{8}
$$

is invariant in $U_{+,B}\otimes U_{-,B}$. The two independent Cartan directions give a graded tensor product of two sixteen-generator Clifford modules. Each such module has a real orthogonal realization of the Spin(9) action: the real symmetric Clifford generators give real skew rotation generators through their quadratic combinations. If $\{s_\alpha\}_{\alpha=1}^{256}$ is an orthonormal real module basis, then

$$
\sigma=\frac1{16}\sum_{\alpha=1}^{256}s_\alpha\otimes s_\alpha
\tag{9}
$$

is invariant under the diagonal physical Spin(9) action. Rotation generators are even, so the grading in the tensor product introduces no extra sign in this assertion. Hence $C=C_B\otimes\sigma$ is a unit stabilizer-invariant coefficient. Other invariant coefficients are allowed; one nonzero example suffices for (4)–(7).

The vector-copy identity in (2) follows directly from the orthogonality of the two triangle occupations and $K_{\pm,u}^*K_{\pm,v}=\lambda(u\cdot v)I$. Covariance of the actual splitting map then gives the last identity in (2), because $C$ is invariant. No choice of a frozen Cartan polarization outside the physical representation is made.

## Projection and norm

For $R\in\operatorname{Spin}(8)$, the action on contact data is

$$
(\mathcal U_Rf)(q)=\rho_T(R)f(R^{-1}q).
$$

Equation (2) implies $\mathcal U_Rf_{h,u}=f_{h,Ru}$. Haar integration therefore reduces to the sphere average (4). If

$$
A_h(q)=\int_{S^7}e^{i\nu v\cdot q/h}\,d\omega(v),
$$

then the fiber integral in (4) is $(h/(i\nu))J_{\nabla A_h(q)}$. Since $A_h$ is radial, it is proportional to $J_q$. This proves (5), including at $q=0$ by smoothness. In the fixed vector-copy frame the averaged state is odd in $q$ and vanishes at the origin. It is not a constant-polarization Gaussian packet.

For two carrier directions, Gaussian integration gives

$$
\langle f_{h,u},f_{h,v}\rangle
=(u\cdot v)e^{-\nu^2|u-v|^2/(4h)}.
\tag{10}
$$

Integrating either variable and using invariance proves the first equality of (6). Set $A=\nu^2/(2h)$. The density of $t=u\cdot v$ under normalized measure on $S^7$ is

$$
\frac{16}{5\pi}(1-t^2)^{5/2}\,dt,
\qquad -1<t<1.
\tag{11}
$$

The integral of $t e^{At}(1-t^2)^{5/2}$ is strictly positive for $A>0$, by pairing $t$ with $-t$. Thus the projection is nonzero for every $h>0$. Laplace expansion at $t=1$, with $s=1-t$, gives

$$
\begin{aligned}
\|f_h\|^2
&=\frac{16}{5\pi}\int_0^2
(1-s)e^{-As}(2s-s^2)^{5/2}\,ds\\
&=\frac{24\sqrt2}{\sqrt\pi}A^{-7/2}
\left(1-\frac{63}{8A}+O(A^{-2})\right).
\end{aligned}
\tag{12}
$$

Substitution of $A$ proves (6). No appeal to a nonuniform stationary-phase approximation near $q=0$ is needed.

## Transverse coefficient

Let the output stabilizer action on the two target occupations be $\rho_{P\oplus D}$. The actual derivative is equivariant:

$$
\rho_{P\oplus D}(R)L_q=L_{Rq}\rho_T(R).
\tag{13}
$$

Consequently the group average of the leading transverse output in (7) is

$$
\varphi_h(q)\int_{S^7}e^{i\nu v\cdot q/h}
L_{q/\sqrt h}J_v\,d\omega(v)
=\frac1{\sqrt h}L_qf_h(q)=0.
\tag{14}
$$

The exact within-occupation reference propagators commute with the stabilizer when the chart and cutoffs are chosen equivariantly. Thus this cancellation is unchanged by restoring the same reference propagators appearing in [the packet theorem](transverse-crossing-wavepacket.md). It concerns the leading term of that theorem; the uniform absolute remainder remains only the already proved bound.

It would be incorrect to average the positive numbers $\|L_{q/\sqrt h}J_u\|^2$ and infer positivity of (14). Projection adds amplitudes coherently. The direction-dependent fiber polarization is essential: replacing $J_u$ by a fixed vector during averaging would be a different state and would not obey (2).

## Radial subspace

The instantaneous cancellation is not an invariant subspace of the full BFSS dynamics. Its scalar kinetic behavior nevertheless clarifies the remaining calculation. For any smooth radial scalar $g(r)$,

$$
\Delta_q\bigl(J_qg(r)\bigr)
=J_q\left(g''(r)+\frac9r g'(r)\right),
\qquad r=|q|.
\tag{15}
$$

Here $d=8$, so the coefficient is $d+1=9$. A radial scalar potential preserves the same vector-harmonic subspace. The normalized state in (4) belongs to it. The actual internal Yukawa term need not preserve the derivative-dark fiber; its nonzero double-pair defect was established in [the internal crossing algebra](internal-crossing-algebra.md). Berry transport and higher coefficient terms must be retained as well.

Thus the next angularly constrained problem has a natural radial/vector-harmonic formulation. It cannot be replaced by the constant-polarization Gaussian calculation, even though both use the same contact and exact splitting tensor.

## Scope

The projection here fixes the Spin(8) stabilizer of a collinear contact, not an arbitrary full Spin(9) label by itself. It is a necessary local ingredient for the full Spin(9) singlet construction, and an equivariant section can be lifted over the collinear Spin(9)/Spin(8) orbit. No global propagation estimate for that lift is asserted here. Further full-group projection requires its own normalization and angular connection control.

Equations (5), (6), and (14) provide an exact obstruction to transferring the established prepared-packet lower bound into a fixed angular sector simply by symmetry projection. They do not construct an eigenstate or prove that every angularly projected passage vanishes. The full invariant contact matrix, its packet corrections, and stationary radiation injectivity remain unresolved.

The subsequent [normalized radial calculation](angular-radial-crossing-dynamics.md) obtains a positive $h^{7/6}$ double-pair amplitude for the stated quadratic normal model, retaining its internal Yukawa matrix and endpoint dressing. The separate [full angular projection](full-angular-projected-packet.md) gives the full Spin(9) normalization and exact two-row support of this particular invariant-coefficient seed at generic collinearity. The [fixed-type shape operator](fixed-type-shape-crossing.md) retains the nontrivial stabilizer content required for general angular labels. None of these results transfers the earlier absolute remainder through a vanishing projection norm.
