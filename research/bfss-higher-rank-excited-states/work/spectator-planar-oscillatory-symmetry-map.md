# Spectator planar oscillatory symmetry map

Date: 2026-10-23. Batch: 080. Status: an exact full scalar extension of the axial reflection, reduction of the four-port normal map to a twisted two-port map, and rigorous fixed-shape enclosure and stability-transfer criteria. The unit [ENTRY](../ENTRY.md) was read fully. Inputs are the accepted full scalar block parity in [the exact fixed-factor construction](spectator-hyperbolic-nonlinear-extension.md#exact-fixed-factor), the [certified return window](spectator-planar-return-window-certificate.md), the [global oscillatory channel](spectator-planar-oscillatory-channel.md), and the [full contact normal map](spectator-planar-oscillatory-normal-map.md). No ODE, old certificate, spectrum, or independent review is run here. The companion [occupied block calculation](spectator-planar-oscillatory-occupied-block.md) supplies its actual coefficients and rotation quotient.

The relevant reflection has a full scalar extension which is stronger than its previously used sector restriction. This makes the true four-port normalized Jacobi map the square of one appropriately twisted two-port map at the fixed shape. The normal event and amplitude corrections vanish exactly on all non-axial irreducible components. A new augmented Jacobi calculation can consequently target the two-port blocks directly. The exact identities below do not by themselves certify their numerical multipliers.

## Full scalar reflection

The complete scalar Hamiltonian is

$$
H(q,p)=\frac12p^{\mathsf T}Gp+V_4(q),\qquad
q=(s,c,a,b),
$$

with the accepted constant block-diagonal kinetic matrix. The accepted parity statement is that the full scalar quartic is separately even in each of \(s,c,a,b\); it is not merely a parity of an axial restriction. Define

$$
P=\operatorname{diag}(-I_5,I_7,I_3,I_{30}),\qquad
\widehat P=\operatorname{diag}(P,P).
\tag{1}
$$

Then \(\widehat P(q,p)=(Pq,Pp)\) is an orthogonal canonical involution, commutes with \(SO(3)\times SO(6)\), and satisfies

$$
H\circ\widehat P=H,\qquad
\Phi_H^t\widehat P=\widehat P\Phi_H^t.
\tag{2}
$$

On the actual axial sector it is exactly \((x,p_x)\mapsto(-x,-p_x)\), with \(z,p_z\) unchanged. It therefore extends the sector reflection used in batches 078–079. In the full scalar Hessian,

$$
\nabla^2V_4(Pq)=P\nabla^2V_4(q)P,
\qquad
\mathcal L(Pq)=\widehat P\mathcal L(q)\widehat P,
\quad
\mathcal L(q)=
\begin{pmatrix}0&G\\-\nabla^2V_4(q)&0\end{pmatrix}.
\tag{3}
$$

Thus the relation applies to the actual full Jacobi equation, including every mixed Hessian entry. It does not require replacing that equation by a limiting or coefficient-squared approximation.

For assembly in an axial weight basis, the action is particularly simple:

| Configuration block | Axial weights present | Action on both position and canonical momentum |
| --- | --- | --- |
| Shear \(s\) | \(m=0,1,2\) | \(-I\) on every weight |
| Cubic \(c\) | \(m=0,1,2,3\) | \(+I\) on every weight |
| Spin one \(a\) | \(m=0,1\) | \(+I\) on every weight |
| Perpendicular \(b\), in each of six spatial copies | \(m=0,1,2\) | \(+I\) on every weight |

In a coupled shear/cubic block ordered as
\((\delta s,\delta c,\delta p_s,\delta p_c)\), the twist is precisely
\(\operatorname{diag}(-1,1,-1,1)\), repeated on the real irreducible multiplicity. A pure shear scalar block has twist \(-I_2\); a pure cubic, spin-one, or perpendicular scalar block has twist \(+I_2\). These same signs hold if velocities are used in place of momenta, because the constant kinetic matrix commutes with \(P\).

No invariance of the full Clifford coefficient under (1) is inferred. The symmetry assertion concerns the scalar Hamiltonian and its complete Jacobi equation.

## True map and twisted map

Use the full invariant port
\(\psi=\langle c,p_c\rangle=0\), selecting the transverse cubic-zero events as in the accepted normal-map note, and the homogeneous amplitude \(R=|s|>0\). Both are invariant under \(\widehat P\). The full zero-energy two-port hitting map therefore has a homogeneous shape form

$$
P_2(R,\zeta)=\bigl(R\mathcal A(\zeta),F_2(\zeta)\bigr),
\qquad
F_2\widehat P=\widehat P F_2,\qquad
\mathcal A(\widehat P\zeta)=\mathcal A(\zeta).
$$

The specified event windows are transported by the symmetry, so these relations apply to the designated finite hitting maps. Set

$$
G_2:=\widehat P F_2.
\tag{4}
$$

The normalized axial restriction of \(G_2\) is the accepted interval map \(g\). At its unique fixed direction \(\eta_*\), write the full axial shape as \(\zeta_*\) and set \(a_*=A(\eta_*)\). Then \(G_2\zeta_*=\zeta_*\), although \(F_2\zeta_*=\widehat P\zeta_*\). Since (1) is an involution commuting with \(F_2\),

$$
\boxed{G_2^2=F_2^2=F_4.}
\tag{5}
$$

Here \(F_4\) is the actual four-port shape map of batch 079. Equation (5) is an identity of full scalar maps in their common local domains, not only an identity on the axial line.

Let \(N_2\) be \(DG_2\) on the eighty-six-dimensional contact normal space at \(\zeta_*\), and \(N_4\) the corresponding true four-port derivative. The exact contact factors and (5) give

$$
\boxed{
\begin{aligned}
N_2^*\omega_N&=a_*^{-3}\omega_N,\\
N_4&=N_2^2,\\
C_2:=a_*^{3/2}N_2&\in\operatorname{Sp}(86,\mathbb R),\\
C_4:=a_*^3N_4&=C_2^2.
\end{aligned}}
\tag{6}
$$

The same identities hold on the eighty-dimensional linear normal quotient after the three physical moment equations and three rotation directions are removed. The involution preserves those equations and directions because it is canonical and commutes with the physical group.

In particular,

$$
\rho(N_4)=\rho(N_2)^2,
\qquad
\sup_{n\ge0}\|N_4^n\|<\infty
\quad\Longleftrightarrow\quad
\sup_{n\ge0}\|N_2^n\|<\infty.
\tag{7}
$$

The reverse implication in the power-bound equivalence uses the even powers \(N_2^{2n}=N_4^n\) and the bounded fixed factor \(N_2\) for odd powers. Away from the fixed direction, compatible source and target normal frames give the exact two-step relation
\(N_4(\eta)=N_2(g\eta)N_2(\eta)\); replacing it by \(N_2(\eta)^2\) is not valid off the fixed shape.

## Event and amplitude projection

The pointwise stabilizer of the entire axial base is \(D_3\times SO(6)\). Its full phase fixed space is precisely the four-dimensional axial sector. Every remaining irreducible component is nontrivial. The full Jacobi equation preserves that decomposition at every point of the actual finite base segment.

The covectors \(dH,d\psi,dR\) and the invariant contact covector annihilate all these nontrivial components at an axial point. For the full fixed-time Jacobi transfer \(\mathcal J_2\), the derivative of a hitting map has the usual exact form

$$
DP_2v
=\mathcal J_2v
-X_H(Y_1)
\frac{d\psi_{Y_1}(\mathcal J_2v)}{d\psi_{Y_1}(X_H(Y_1))}.
\tag{8}
$$

The denominator is nonzero at the designated port. For every transverse irreducible input \(v\), the numerator vanishes because \(\mathcal J_2v\) stays in the same nontrivial representation. The endpoint amplitude derivative also vanishes. Consequently the normal twisted derivative is exactly

$$
\boxed{
N_2=
\widehat P
\begin{pmatrix}a_*^{-1}I&0\\0&a_*^{-2}I\end{pmatrix}
\mathcal J_2
\quad\text{on the full transverse representation.}
}
\tag{9}
$$

There is no omitted event-time or radius-projection term on these components. This includes the physical rotation directions before their subsequent moment reduction. The axial representation itself still requires its energy, event, and amplitude treatment; equation (9) is not asserted there.

The matrix \(\mathcal J_2\) must nevertheless be enclosed at the actual hitting time. Vanishing of the derivative correction in (8) does not permit replacing its endpoint by a nearby fixed-time output. A validated augmented event enclosure can evaluate the Jacobi variables together with the base event.

For pure scalar blocks the raw Jacobi transfer has determinant one. The endpoint scaling in (9) therefore gives determinant \(a_*^{-3}\), independently of the sign of the constant kinetic mass. The constant conversion between velocity and canonical-momentum frames preserves trace and determinant after normalization. Coupled shear/cubic blocks retain the explicit twist displayed after (3).

## Fixed-shape enclosure

The accepted interval is \(I=[-0.96,-0.925]\), and its exact derivative satisfies \(0<g'\le1/27\), uniformly over the accepted coefficient box. This supplies a rigorous enclosure of the unique fixed shape from one newly evaluated center residual.

Choose a rational center \(c\in I\). Suppose a new augmented base-and-Jacobi passage gives an interval \(\mathcal G_c\) containing \(g_{\mu,\kappa}(c)\) for every allowed coefficient pair. The mean-value theorem applied separately to each coefficient pair gives

$$
\eta_*-c
=\frac{g(c)-c}{1-g'(\xi)},
\qquad \xi\text{ between }c\text{ and }\eta_*.
$$

Thus the exact common fixed-shape enclosure is

$$
\boxed{
I_*:=I\cap
\left(c+\frac{\mathcal G_c-c}{[26/27,1]}\right),
\qquad \eta_*(\mu,\kappa)\in I_*.
}
\tag{10}
$$

The interval division has a positive denominator and covers either sign of the residual. In particular \(|\eta_*-c|\le(27/26)|g(c)-c|\). This uses the accepted contraction without rerunning its old interval cover.

A bounded new computation can perform two augmented passages inside its one declared run: first the center passage producing \(\mathcal G_c\) and its Jacobi data, then a final augmented family with initial \(\eta\in I_*\) and the complete coefficient box. The second passage encloses the actual fixed-shape graph \(\{(\eta_*(\mu,\kappa),\mu,\kappa)\}\), even though its rectangular input generally contains non-fixed shapes as well. The final output must enclose the true event values of the matrices and the actual amplitude factor.

Spectral formulas using a fixed shape are interpreted only on that graph. Interval evaluation of such a formula over the larger box is a valid enclosure of its fixed-shape value; it does not make the same formula a spectral identity at every non-fixed input. A trace enclosure that straddles a stability threshold supplies no decision by itself. No passage in this proposed protocol is executed by the present note.

## Normalized scalar criterion

Put \(\delta=a_*^{-3}\in(0,1)\). For any real two-dimensional normalized symplectic block \(M\) with \(\det M=\delta\), its characteristic polynomial is
\(\lambda^2-t\lambda+\delta\), where \(t=\operatorname{tr}M\). Therefore

$$
\boxed{
\begin{array}{ll}
|t|<1+\delta &\Longleftrightarrow\ \rho(M)<1,\\
|t|>1+\delta &\Longleftrightarrow\ \rho(M)>1,\\
|t|=1+\delta &\Longrightarrow\ M\text{ is power bounded}.
\end{array}}
\tag{11}
$$

For nonreal roots their common modulus is \(\sqrt\delta<1\). For real roots, their positive product makes them have the same sign, and the larger modulus crosses one exactly at \(t=\pm(1+\delta)\). At equality the two eigenvalues are \((1,\delta)\) or \((-1,-\delta)\), which are distinct. Thus the last line is a semisimplicity statement, not an assumption that every unit-circle eigenvalue is harmless.

For the balanced block \(C=a_*^{3/2}M\), the equivalent strict trace threshold is

$$
|\operatorname{tr}C|
<a_*^{3/2}+a_*^{-3/2}.
\tag{12}
$$

The value two only separates elliptic and hyperbolic balanced matrices; it does not decide normalized expansion. A balanced hyperbolic block can still have both normalized multipliers strictly inside the unit circle.

There is also a useful fixed-shape trace identity for the coupled off-axis rotation block. In one real component of its four-dimensional phase system, equivariance supplies an exact rotation multiplier one, and conservation of the corresponding physical moment supplies its dual multiplier \(\delta\). The remaining two-dimensional symplectic quotient consequently has

$$
\boxed{
t_{\rm red}=\operatorname{tr}N_{2,\rm coupled}-1-\delta,
\qquad \det N_{2,\rm red}=\delta.
}
\tag{13}
$$

The companion occupied note gives an explicit canonical input/output quotient realizing this block. Equation (13) also follows from the characteristic factor \((\lambda-1)(\lambda-\delta)\). It holds at the fixed shape. Evaluating its right side over \(I_*\) encloses the desired fixed-shape trace, while an actual off-fixed cocycle requires compatible moving quotient frames. Possible extensions involving a critical normal multiplier and a forced rotation multiplier are not silently declared semisimple in the unreduced space.

The contact factor and the axial action cannot replace these trace tests. For example, both \(\sqrt\delta I_2\) and \(\sqrt\delta\operatorname{diag}(e^r,e^{-r})\) have the same conformal symplectic factor \(\delta\). The second has a normalized expanding multiplier when \(e^r>\delta^{-1/2}\), whereas the first contracts. The scalar amplitude, volume, and base-action identities therefore do not determine the remaining normal spectrum.

## Transfer to the actual axial orbit

Use smooth compatible frames on the rotation-reduced eighty-dimensional normal bundle over \(I\), retaining the residual spatial moment geometry. Let \(N(\eta)\) denote the resulting twisted normalized two-port cocycle. Along the actual axial trajectory, \(\eta_n=g^n(\eta_2)\), and the accepted contraction gives

$$
N_n:=N(\eta_n)=N_*+E_n,\qquad
N_*:=N(\eta_*),\qquad
\|E_n\|\le C27^{-n}.
\tag{14}
$$

Smooth frames exist along this compact interval; the coefficient is smooth because the finite event is transverse. The true physical base alternates under \(\widehat P\), but the identifications in (4) are bounded canonical involutions. They do not alter power boundedness or exponential growth of the normalized cocycle. True four-port products are the corresponding products of consecutive pairs.

Suppose the fixed-shape calculation proves
\(\|N_*^k\|\le M r^k\) for \(k\ge0\). For strict Schur stability one can choose any \(r\in(\rho(N_*),1)\); for a proved power bound take \(r=1\). Writing
\(P_n=N_{n-1}\cdots N_0\), the exact discrete variation-of-constants formula is

$$
P_n=N_*^n+
\sum_{j=0}^{n-1}N_*^{n-1-j}E_jP_j.
$$

Dividing the norm inequality by \(r^n\) and applying discrete Gronwall yields

$$
\boxed{
\|P_n\|\le
M r^n
\exp\left(\frac Mr\sum_{j=0}^{\infty}\|E_j\|\right).
}
\tag{15}
$$

Thus a certified strict Schur gap at the actual fixed shape implies exponential normalized contraction along the actual batch-078 direction. A proved power bound at the fixed shape implies a bounded actual normalized product. This is a statement about the complete normal cocycle in the stated quotient, not merely about the scalar derivative of \(g\).

Conversely, a scalar block certified by the second line of (11) has one simple real multiplier of modulus greater than one and a complementary multiplier strictly inside the unit circle. The convergence in (14) preserves an expanding cone after sufficiently many iterates. Pulling that cone back through the finite invertible prefix produces actual normalized expanding variations along the distinguished axial orbit. Hence such a strict block gap disproves normal power boundedness of the actual cocycle, not just of a formal limiting matrix.

Uniform strict gaps over the coefficient box give uniform versions of these conclusions on compact positive initial-scale sets. In the power-bound case, uniformity requires a uniform fixed-shape power bound; a family approaching a unit-circle Jordan degeneracy cannot be treated by eigenvalue modulus alone. The scalar equality case in (11) has no such internal degeneracy because \(0<\delta<1\).

The spatial \(SO(6)\) symmetry fixes the axial base, so its residual quadratic moment condition remains present on the eighty-dimensional linear quotient. The equivariant conformally symplectic cocycle preserves its zero set. None of the formulas replaces that singular geometry by a regular smooth physical quotient. The present note gives an exact assembly and decision framework for the new Jacobi computation. It makes no numerical normal-stability claim before the actual block enclosures are supplied, and no Clifford, metaplectic endpoint, nonlinear infinite shadowing, or operator-domain conclusion is inferred from the scalar symmetry alone.
