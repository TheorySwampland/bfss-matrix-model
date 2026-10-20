# Spectator tetrahedral feedback

Date: 2026-10-20. Batch: 063. Status: an exact stiffness spectrum, its reciprocal shape force, and a zero-energy, zero-charge escape family with nonzero perpendicular motion; the new deductions await independent review. The unit [ENTRY](../ENTRY.md) was reread fully. Accepted inputs are the complete [mixed perpendicular coefficient](perpendicular-positive-channel.md#mixed-coefficient), [spin-three quartic and cone Hessian](active-spin-three-quartic.md), [global tetrahedral classification](isotropic-harmonic-cubic.md), and [shear–spin-three tensor](spectator-confined-quantum-route.md#complete-transverse-coefficient). No earlier coefficient calculation or certificate is rerun.

The companion [tetrahedral return theorem](spectator-tetrahedral-channel-return.md) proves actual nonlinear return in a different exact invariant subsystem, where a nontrivial radial spin-one oscillator exchanges energy with the spin-three coordinate. The present note identifies precisely which perpendicular coupling vanishes on that cone and which reciprocal force survives.

## Result

Use the trace norm on each perpendicular spin-two matrix \(B_\alpha\in W=\operatorname{Sym}_0(3,\mathbb R)\). For the real harmonic-cubic tensor \(c=(C_{ijk})\), put

$$
Q_c=(\operatorname{tr}C_iC_j)_{ij},\qquad
Q=Q_c-\frac{|c|^2}{3}I,\qquad
C_b=\sum_{\alpha=1}^6B_\alpha^2-\frac{|b|^2}{3}I,\qquad
\alpha_0=\frac{36\mu}{5}.
\tag{1}
$$

The accepted complete coefficient is

$$
V_{c^2b^2}=\alpha_0\langle C_b,Q\rangle.
\tag{2}
$$

Its contribution to the actual perpendicular acceleration is

$$
\ddot B_\alpha\big|_{c^2b^2}
=-\mathsf K_c B_\alpha,\qquad
\mathsf K_c=\alpha_0\mathsf J_Q,\qquad
\mathsf J_Q B
=\Pi_W\frac{BQ+QB}{2}.
\tag{3}
$$

Here the perpendicular kinetic term is \(|p_b|^2/4\), so \(\dot b=p_b/2\). If \(q_1,q_2,q_3\) are the eigenvalues of \(Q\), its exact five-dimensional stiffness spectrum is

$$
\boxed{
\operatorname{spec}\mathsf K_c
=\alpha_0
\left\{
-\frac{q_1}{2},-\frac{q_2}{2},-\frac{q_3}{2},
-\frac{\|Q\|_F}{\sqrt6},\frac{\|Q\|_F}{\sqrt6}
\right\}.
}
\tag{4}
$$

Thus \(\|\mathsf K_c\|=\alpha_0\|Q\|_F/\sqrt6\), and every nonzero \(Q\) contributes both signs. Most importantly, for every point \(c\) on the tetrahedral cone \(\mathcal C_c\),

$$
\boxed{
V_{c^2b^2}(c,b)=0\ \text{for every }b,\qquad
D_b^2V_{c^2b^2}(c,b)=0.
}
\tag{5}
$$

This is disappearance of the entire \(30\)-dimensional perpendicular Hessian contribution, at every amplitude on the cone. It does not follow merely from setting \(b=0\).

The reverse derivative is different. At a nonzero cone point \(\beta\), let \(\mathcal D_\beta\subset W\) be its complementary Cartan plane and let \(P_{\mathrm{off},\beta}\) project onto its three-dimensional orthogonal complement. Then

$$
\boxed{
\nabla_cV_{c^2b^2}(\beta,b)
=\alpha_0\,D Q_0(\beta)^*
P_{\mathrm{off},\beta}C_b,\qquad
\left|\nabla_cV_{c^2b^2}(\beta,b)\right|
=\alpha_0|\beta|\sqrt{\frac8{15}}\,
\left|P_{\mathrm{off},\beta}C_b\right|.
}
\tag{6}
$$

This force lies in the three shape directions normal to the cone. Consequently the vanishing of (5) does not decouple arbitrary perpendicular motion from the spin-three shape.

There is also a fully decoupled exact subfamily with \(b\ne0\): take a fixed tetrahedral frame, put both shear and one spatially polarized perpendicular matrix in its diagonal Cartan plane, and set \(a=0\). The spin-three amplitude is then free, while the shear–perpendicular factor is a bounded positive-energy mechanical system. Matching its positive energy with the free negative kinetic energy gives exact \(H=J=0\) trajectories with \(|c(t)|\to\infty\). This construction and the companion nonlinear return theorem distinguish actual escape from actual return within the scalar model; neither establishes a quantum reducing subspace.

## Stiffness spectrum

For a variation \(\delta B\in W\),

$$
d_B\operatorname{tr}(B^2Q)[\delta B]
=\operatorname{tr}\bigl((BQ+QB)\delta B\bigr).
$$

Hence the scalar Hessian on one copy is \(2\alpha_0\mathsf J_Q\). Multiplication by the kinetic coefficient \(1/2\) gives (3). The same operator acts independently on all six copies.

Diagonalize \(Q\) by a physical rotation. On the three off-diagonal unit matrices \(O_{ij}=(E_{ij}+E_{ji})/\sqrt2\), the eigenvalues of \(\mathsf J_Q\) are

$$
\frac{q_i+q_j}{2}=-\frac{q_k}{2},
\qquad \{i,j,k\}=\{1,2,3\}.
\tag{7}
$$

On the diagonal traceless plane, \(\mathsf J_Q\) is the compression of \(\operatorname{diag}(q_1,q_2,q_3)\) to \((1,1,1)^\perp\). Its trace is zero and the trace of its square is \((q_1^2+q_2^2+q_3^2)/3\). Its two eigenvalues are therefore \(\pm\|Q\|_F/\sqrt6\). Finally,

$$
q_k^2\le\frac23(q_1^2+q_2^2+q_3^2)
$$

because \(q_i+q_j=-q_k\). This proves both (4) and the exact operator norm.

When \(Q\ne0\), there are at least two positive and two negative stiffness eigenvalues per copy. If \(q_1\ge q_2\ge q_3\), the inertia is \((2+,3-)\) for \(q_2>0\), \((3+,2-)\) for \(q_2<0\), and \((2+,2-,1\,0)\) for \(q_2=0\). These are instantaneous contributions to the full stiffness; they alone do not determine a Floquet exponent or a dynamical splitting in the presence of the shear and spin-one terms.

The accepted global cone estimate gives, with \(d_c=\operatorname{dist}(c,\mathcal C_c)\),

$$
\frac2{75}|c|^2d_c^2
\le\|Q\|_F^2
\le4|c|^2d_c^2.
$$

Thus the exact direct stiffness also satisfies the global two-sided comparison

$$
\boxed{
\frac{12\mu}{25}|c|d_c
\le\|\mathsf K_c\|
\le\frac{12\sqrt6\,\mu}{5}|c|d_c.
}
\tag{8}
$$

In particular, its size near the cone is controlled by amplitude times shape displacement. A bound using only \(|c|^2\) loses this vanishing. In the velocity first-order coordinates \((b,\dot b)\), the norm of the added lower-left block is \(\|\mathsf K_c\|\); in the canonical coordinates \((b,p_b)\), the corresponding lower-left block is twice as large.

## Reciprocal shape force

In the standard tetrahedral frame, let

$$
e_{ijk}=
\begin{cases}
1/\sqrt6,&(i,j,k)\text{ is a permutation of }(1,2,3),\\
0,&\text{otherwise}.
\end{cases}
$$

Then \(Q_e=I/3\), and its complementary Cartan plane is the diagonal traceless plane. The accepted linearization of \(Q_0\) shows that

$$
L_\beta:=DQ_0(\beta):
N_\beta\mathcal C_c\longrightarrow\mathcal D_\beta^\perp
\tag{9}
$$

is an isomorphism; it annihilates the radial and three rotational tangent directions. The accepted pure-spin-three identity \(V_c=(9/2)\|Q_0\|^2\), together with its normal Hessian \(24|\beta|^2/5\), gives

$$
9L_\beta^*L_\beta=\frac{24|\beta|^2}{5}I_{N_\beta},
\qquad
L_\beta^*L_\beta=\frac{8|\beta|^2}{15}I_{N_\beta}.
\tag{10}
$$

Because both spaces in (9) have dimension three, \(L_\beta\) is a scaled isometry with factor \(|\beta|\sqrt{8/15}\). Differentiating (2) proves (6). With the actual negative kinetic coefficient in the \(c\) block, the resulting acceleration is

$$
\ddot c\big|_{c^2b^2}
=\mu\alpha_0 L_\beta^*P_{\mathrm{off},\beta}C_b.
\tag{11}
$$

There is no radial or rotational component of this particular force at the cone point. It vanishes precisely when \(C_b\) lies in \(\mathcal D_\beta\).

For example, in the standard frame take one perpendicular copy

$$
B=xO_{13}+yE_0,\qquad
E_0=\frac{\operatorname{diag}(1,1,-2)}{\sqrt6}.
$$

Then

$$
P_{\mathrm{off}}C_b=-\frac{xy}{\sqrt6}O_{13},
$$

and (6) gives the nonzero exact force magnitude

$$
\left|\nabla_cV_{c^2b^2}(re,b)\right|
=\frac{24\mu}{5\sqrt5}|rxy|.
\tag{12}
$$

Thus the same selected–diagonal mixture that appears in the accepted [fourth-order limitation](spectator-full-polarization-quantum-tube.md#fourth-order-limitation) can push a tetrahedral spin-three point off its zero cone, even though the direct \(b\) stiffness at that point is zero.

The complete square makes the reciprocal nature explicit:

$$
\boxed{
V_c+V_{c^2b^2}
=\frac92\left\|Q_0(c)+\frac{4\mu}{5}C_b\right\|^2
-\frac{72\mu^2}{25}\|C_b\|^2.
}
\tag{13}
$$

The range of \(Q_0\) near a fixed cone point is restricted, so (13) does not permit arbitrary cancellation of all five components of \(C_b\). In the fixed normal fiber \(c=\beta+z\), the implicit function theorem gives, for \(|b|\le\epsilon|\beta|\), a unique small stationary point of \(z\mapsto V_c(\beta+z)+V_{c^2b^2}(\beta+z,b)\). Its expansion is

$$
z_*(b)
=-\frac{4\mu}{5}L_\beta^{-1}
P_{\mathrm{off},\beta}C_b
+O\!\left(\frac{|b|^4}{|\beta|^3}\right).
\tag{14}
$$

Substitution gives the actual induced fourth-order scalar coefficient

$$
\left(V_c+V_{c^2b^2}\right)(\beta+z_*(b),b)
=-\frac{72\mu^2}{25}
\left\|P_{\mathrm{off},\beta}C_b\right\|^2
+O\!\left(\frac{|b|^6}{|\beta|^2}\right).
\tag{15}
$$

This calculation only eliminates the three shape coordinates in a scalar Taylor expansion. The negative \(c\) kinetic term remains present, tangential forces need not vanish, and the stationary graph is not asserted invariant under the Hamilton flow.

## Exact escape with perpendicular motion

Fix the standard tetrahedral frame and a unit perpendicular spatial vector \(u\in\mathbb R^6\). Consider the linear cotangent subspace

$$
S\in\mathcal D,\qquad
b=B\otimes u,\quad B\in\mathcal D,\qquad
c=ye,\qquad
a=0,
\tag{16}
$$

with momenta in the same linear subspaces. Its configuration dimension is \(2+2+1=5\). It is the fixed subspace of the three physical half-turns in the tetrahedral frame together with the \(\operatorname{SO}(5)\) fixing \(u\); hence it is an exact invariant symplectic subspace of the full scalar Hamiltonian.

The absence of the reciprocal force can also be checked directly. Since \(B\) is diagonal, \(C_b=B^2-\operatorname{tr}(B^2)I/3\) lies in \(\mathcal D\), so (6) vanishes. For the shear, the accepted complete tensor is

$$
V_{s^2c^2}
=36\mu\left[
-\operatorname{tr}(S^2)|c|^2
+3\operatorname{tr}(S^2Q_c)
-\sum_i\bigl(\operatorname{tr}(SC_i)\bigr)^2
\right].
\tag{17}
$$

At \(c=ye\) and diagonal \(S\), the bracket is zero. Its shear derivative is zero because \(\operatorname{tr}(SC_i)=0\), and its \(c\) derivative is zero because \(DQ_0(ye)\) is off-diagonal while \(S^2\) is diagonal. The pure \(c\) gradient is also zero. Thus the Hamiltonian on (16) separates exactly as

$$
H=H_+(s,B)-\frac{\mu}{2}p_y^2,
\qquad
H_+=\frac12|p_s|^2+\frac14|p_B|^2+V_+(s,B).
\tag{18}
$$

The accepted positive one-polarization inequality is

$$
V_+(s,B)
\ge\beta_b\left(|s|^2+|B|^2\right)^2,
\qquad
\beta_b=\frac{\kappa-4/7}{4}>0.
\tag{19}
$$

Consequently every positive-energy trajectory \(H_+=E\) is global and remains in a compact phase-space set. The spin-three coordinate is independent:

$$
y(t)=y_0+vt,\qquad p_y=-v/\mu.
$$

Choose

$$
v=\pm\sqrt{2\mu E}.
\tag{20}
$$

Then the complete scalar trajectory has \(H=0\) and \(|c(t)|\to\infty\) in both time directions. All physical charges vanish identically: the shear and perpendicular color momenta commute with their configurations in the same diagonal plane, the spin-three configuration and momentum are proportional to \(e\), and the single perpendicular spatial polarization carries no \(\operatorname{SO}(6)\) angular momentum.

A concrete nonzero-\(b\) example sets \(s=0\), takes any fixed trace-unit \(B_0\in\mathcal D\), and writes \(B=x(t)B_0\). The exact positive factor is

$$
\ddot x=-2\beta_bx^3,\qquad
E=\dot x^2+\beta_bx^4>0.
\tag{21}
$$

Together with (20), this is a quartic perpendicular oscillator and a linearly escaping spin-three amplitude on the exact scalar characteristic set. The shear can instead remain nonzero through any trajectory of the bounded system (18).

This escape family explains why the nontrivial spin-one hypothesis in the companion return theorem matters. It also shows that vanishing direct \(c\)-to-\(b\) curvature is compatible with substantial perpendicular motion. Arbitrary perpendicular perturbations need not stay in (16), because the normal force (6) then generally reappears.

## Scope

Equations (4), (6), and (8) give the actual full \(c^2b^2\) coefficient structure without restricting \(b\) to one selected direction. The escape construction (16) is a lower-dimensional exact scalar invariant family, and the companion return construction is another such family. Neither provides a normal-return theorem for a neighborhood in the full ninety-dimensional scalar phase space.

The accepted [flat-channel obstruction](flat-core-channel-obstruction.md) remains applicable: the transverse quantum operator at the tetrahedral cone has inverted directions and no fixed square-integrable oscillator band. A scalar invariant subspace in phase space does not remove any quantum derivative or inherited covariance condition. These classical results do not produce a normalizable state, a full-fiber approximate eigenvector, or a new self-adjoint realization at infinity.
