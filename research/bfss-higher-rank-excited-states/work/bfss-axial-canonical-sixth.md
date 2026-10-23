# BFSS axial canonical sixth coefficient

Date: 2026-10-23. Batch: 087. Status: the complete pure-cubic canonical sixth coefficient at zero slow momentum, together with the conversion formula for the whole axial zero-momentum configuration plane. The unit [ENTRY](../ENTRY.md) was reread in full. Inputs are the [static sixth cell](core-axial-sixth-cell.md), [dynamical cubic jet](bfss-axial-port-dynamical-cubic-jet.md), and exact positive-kinetic axial factor. The [independent pure-cubic action calculation](bfss-axial-pure-cubic-action-incidence.md) supplies an explicit radial action check and the cancellation used below. The new formal coefficient and its enclosure await independent review.

At fixed fast action, zero classical charges, and in the orthogonal dynamical configuration gauge, the canonical pure-cubic term is

$$
\boxed{
H_{6,A}(0,y,0,0)=A^{-2}d_{\rm can}y^6,\qquad
d_{\rm can}=3-\frac9\mu\langle W^2\rangle,\qquad
W'=q^2-\mu,\quad \langle W\rangle=0.
}
\tag{1}
$$

It satisfies the analytic bound and new certified enclosure

$$
\boxed{\frac32<d_{\rm can}<3,\qquad
2.575222039228<d_{\rm can}<2.575222039232.}
\tag{2}
$$

At principal energy one, \(A=3^{-1/4}\), so its coefficient is \(\sqrt3\,d_{\rm can}\simeq4.46041541272\). This is a canonical coefficient derived from the dynamical embedding. The earlier uncertified static value \(d_{\rm cell}\simeq0.1037090954\) remains a different variational coefficient.

No momentum-dependent sixth terms or quantum matrix terms are computed here. In particular (1) is not the full sixth symbol on the outgoing phase port, where the slow momentum is nonzero.

## Canonical gauge and action

Use coordinates \(X=(r,s,b)\) on the exact factor, with mass metric and potential

$$
M=\operatorname{diag}(6,1,1),\qquad
H(X,\Pi)=\frac12\Pi^{\mathsf T}M^{-1}\Pi+V(X),
$$

$$
V=3r^4+\frac{rs^3}{2\sqrt3}+\frac{s^4}{16}
+r^2b^2-\frac5{\sqrt3}rsb^2+\frac7{12}s^2b^2+\frac14b^4.
\tag{3}
$$

Its full bosonic gauge and spatial charges vanish identically for arbitrary velocities. The factor is used as a scalar invariant phase space, not as a reducing quantum Hilbert space.

Let \((\theta,I,Q,P)\), \(Q=(x,y)\), be averaged canonical variables, with fast angle of period \(2\pi\). Write

$$
h_0(I)=3A^4,\qquad
\omega(A)=h_0'(I),\qquad
I=\frac{4A^3}{\omega_0},\qquad
\omega(A)=A\omega_0,
\quad \omega_0=\frac{\pi\sqrt2}{2K(1/2)}.
\tag{4}
$$

The leading normal Hamiltonian is

$$
H_4(Q,P)=\frac12P_s^2-\frac\mu2P_c^2+\mathcal V_4(x,y),
\qquad
\mathcal V_4=\frac\kappa4x^4-9\mu x^2y^2+\frac34y^4.
\tag{5}
$$

It is independent of \(I\). The scalar fifth weight vanishes in the symmetry-preserving averaged gauge. Time reversal makes the averaged axial Hamiltonian even in \(P\).

The cubic configuration normalization is the actual dynamical orthogonal one,

$$
\langle B_{3,s}\rangle=0,\qquad
\langle qB_{3,b}\rangle=0.
\tag{6}
$$

The time-independent cubic point change needed to impose (6), together with its cotangent momentum change, is part of the canonical gauge. Merely setting each nonresonant Lie generator to zero fast mean would give a different sixth coefficient. This normalization was explicitly constructed in the dynamical-jet note.

## Exact one-form subtraction

Freeze \(I,Q,P=0\) and differentiate the canonical reconstruction only in its fast variable. Write \(X_t=\omega\partial_\theta X\), and use normalized fast-period averages. The canonical Liouville identity gives

$$
\boxed{\langle\Pi\cdot X_t\rangle=\omega I.}
\tag{7}
$$

Indeed the pullback of the original one-form is \(I\,d\theta+P\,dQ+dS\), with the fast action normalized at the breathing orbit. The derivative of the periodic generating term has zero average. The equality uses the complete radial and normal reconstruction; it is not a statement that the physical radial action equals \(I\).

For any physical momentum \(\Pi\), completing the square gives

$$
H-\Pi\cdot X_t
=-L(X,X_t)
+\frac12(\Pi-MX_t)^{\mathsf T}M^{-1}(\Pi-MX_t),
$$

$$
L(X,X_t)=\frac12X_t^{\mathsf T}MX_t-V(X).
\tag{8}
$$

Thus, on the actual canonical embedding,

$$
\boxed{
H_{\rm can}(I,Q,0)-\omega I
=-\langle L(X,X_t)\rangle
+\frac12\left\langle
\|\Pi-MX_t\|_{M^{-1}}^2
\right\rangle.
}
\tag{9}
$$

This identity fixes the fast-action incidence before any unknown higher radial coefficient is discarded.

The explicit companion calculation illustrates why this step is necessary. At \(A=1,x=0\), the quadratic fast-action/phase lift has a radial position term \((q'+2qW)yP_c/12\). When \(\dot P_c=-3y^3\), it gives a radial defect of weight four, while the cubic defect has weight three. Their linear contributions to \(\langle(\Pi-MX_t)\cdot X_t\rangle\) add to \(+y^4\). An additional radial jet must therefore compensate the action. Identity (9) retains and cancels this linear incidence exactly; the radial defect squared first occurs at weight eight.

## Sixth conversion on the axial configuration plane

First set \(A=1\). Let \(g=-q'-qW\), \(K=q^3-q'W\), and

$$
C=(\mu^{-1}-\mu)q-2K,\qquad
\psi=J_b^\dagger C,\qquad J_b=-\partial_t^2-2q^2.
\tag{10}
$$

The inverse is on the complement of the periodic kernel \(q\), and \(\langle qC\rangle=\langle q\psi\rangle=0\). The established dynamical response is

$$
B_3-W_3=(0,0,\psi F),\qquad
F=\mathcal V_{4,y}=-18\mu x^2y+3y^3,
\tag{11}
$$

where \(W_3\) is the frozen stationary cell and both reconstructions have the same lower jets.

At \(P=0\), time reversal gives \(\dot Q=0\) to the required order. Also \(\dot I=0\), and \(\dot\theta-\omega\) begins at weight six because (5) is action independent. The physical momentum differs from the frozen derivative because \(\dot P=-\nabla\mathcal V_4\). Only the linear cubic momentum column \(g\) contributes at weight three:

$$
\Pi-MX_t=(0,0,-gF)+O_{\rm w}(4).
\tag{12}
$$

The shear momentum column in its position is zero. Higher coordinate derivatives and the radial/fast defect cannot contribute to the squared expression in (9) at weight six.

Expand \(X=X_0+\epsilon Z+\epsilon^2W_2+\epsilon^3B_3+\cdots\). The sixth averaged Lagrangian, as a function of its cubic shape, is

$$
L_6(B_3)=\frac12\langle B_3,JB_3\rangle-\langle D,B_3\rangle
-\left\langle[\epsilon^6]V(X_0+\epsilon Z+\epsilon^2W_2)\right\rangle.
\tag{13}
$$

Every term containing the unknown fourth shape cancels by \(JW_2=\tfrac12D^3V[Z,Z]\); the fifth shape pairs with the Jacobi field and vanishes. The base Euler equation removes the remaining first-variation terms. These cancellations apply to the higher radial terms that enforce (7), as well as to the normal terms.

Since \(W_3=J^\dagger D\) is stationary on the kernel complement, (11) gives

$$
L_6(B_3)-L_6(W_3)=\frac12F^2\langle C,\psi\rangle.
\tag{14}
$$

Combining (9), (12), and (14) proves the complete zero-momentum conversion:

$$
\boxed{
H_{6,A}(x,y,0,0)
=A^{-2}\left[
\mathcal V_{6,\rm cell}(x,y)
+\frac12\bigl(\langle g^2\rangle-\langle C,J_b^\dagger C\rangle\bigr)
\bigl(\mathcal V_{4,y}(x,y)\bigr)^2
\right].
}
\tag{15}
$$

This is not a substitution of the static coefficient into a canonical Hamiltonian. The extra term comes from both the dynamical shape and the momentum defect. The factor \(A^{-2}\) follows from \(g_A=g/A\), \(J_A^{-1}=A^{-2}J^{-1}\), and the already established static scaling.

More explicitly, put \(\Delta=\tfrac12(\langle g^2\rangle-\langle C,J_b^\dagger C\rangle)\), and use the static coefficient notation \(\mathcal V_{6,\rm cell}=a_{\rm cell}x^6+b_{\rm cell}x^4y^2+c_{\rm cell}x^2y^4+d_{\rm cell}y^6\). Then all four zero-momentum coefficient transformations are

$$
\boxed{\begin{aligned}
a_{\rm can}&=a_{\rm cell},\\
b_{\rm can}&=b_{\rm cell}+324\mu^2\Delta,\\
c_{\rm can}&=c_{\rm cell}-108\mu\Delta,\\
d_{\rm can}&=d_{\rm cell}+9\Delta.
\end{aligned}}
$$

The previous mixed-cell decimals retain their original uncertified status; these are exact coefficient identities, with no new evaluation of those older Green pairings. Formula (15) determines the pure-configuration plane in this gauge. Terms such as \(Q^2P^2\) are still needed for a general phase-space evaluation of \(H_6\).

## Pure-cubic cancellation

At \(x=0\), put

$$
h=q^3-\frac{q}{3\mu},\qquad
T'=W,\qquad
\tau=T-\frac{\langle q^2T\rangle}{\mu},\qquad
\Lambda=-q\tau.
\tag{16}
$$

The arbitrary constant in \(T\) cancels. One has \(\langle q\Lambda\rangle=0\) and the exact identity

$$
J_b\Lambda=3h+C,\qquad
\psi=\Lambda-3J_b^\dagger h.
\tag{17}
$$

Thus the full dynamical cubic position response is \(B_{3,b}=3\Lambda y^3\). The old static coefficient is \(d_{\rm cell}=(81/2)\langle h,J_b^\dagger h\rangle\). Applying (15) and using (17), its Green pairing cancels completely:

$$
d_{\rm can}
=\frac92\left[
\langle g^2\rangle-\langle\Lambda,J_b\Lambda\rangle
+6\langle\Lambda,h\rangle
\right].
\tag{18}
$$

The remaining identities are elementary integration by parts:

$$
\langle\Lambda,J_b\Lambda\rangle=\langle q^2W^2\rangle,\qquad
\langle g^2\rangle-\langle q^2W^2\rangle=\frac13+\mu^2,
$$

$$
\langle\tau\rangle=\frac{\langle W^2\rangle}{\mu},\qquad
\langle\Lambda,h\rangle
=\frac{1-3\mu^2}{18}-\frac{\langle W^2\rangle}{3\mu}.
\tag{19}
$$

For the last identity use \(q^4=1/3-(q^2)''/6\), \(\tau''=q^2-\mu\), and \(\langle q^2\tau\rangle=0\). Substitution into (18) gives (1). No old numerical Green value is used in this cancellation.

The mean-zero function \(W\) has half the period of \(q\). Poincaré's inequality gives

$$
0<\langle W^2\rangle
\le\frac{\langle(q^2-\mu)^2\rangle}{4\omega_0^2}
=\frac{1/3-\mu^2}{4\omega_0^2}.
\tag{20}
$$

Since \(0\le q^2\le1\) and it is nonconstant, \(\mu=\langle q^2\rangle>\langle q^4\rangle=1/3\). The integral definition gives \(K(1/2)<\pi/\sqrt2\), so \(\omega_0>1\). Consequently

$$
0<\frac{9\langle W^2\rangle}{\mu}
<\frac94\left(\frac1{3\mu}-\mu\right)<\frac32.
\tag{21}
$$

This proves the parameter-free strict bounds in (2).

## New direct enclosure

The [new source](bfss-axial-canonical-sixth.py) evaluates the closed coefficient (1) with python-flint 0.9.0 and Arb precision 224 bits. It reuses the accepted enclosure \(\mu\in0.4569465810444636+[-10^{-12},10^{-12}]\). No earlier Green solver, static-cell evaluation, launch certificate, or trajectory is executed.

For \(\nu=e^{-\pi}\), the sine coefficients of \(W\) give the direct positive series

$$
\langle W^2\rangle
=8\omega_0^2\sum_{n\ge1}\frac{\nu^{2n}}{(1-\nu^{2n})^2}.
\tag{22}
$$

The calculation keeps twelve terms. Writing \(r=\nu^2\), its omitted tail is at most

$$
\frac{r^{13}}{(1-r)(1-r^{13})^2}<3.366\cdot10^{-36}.
\tag{23}
$$

A 160-term binomial series with its explicit geometric tail encloses \(K(1/2)\). All arithmetic is outward ball arithmetic. The [record](bfss-axial-canonical-sixth.json) gives

$$
\langle W^2\rangle
\in[0.0215667596529563731724955265628362
\mathbin{\pm}8.12\cdot10^{-35}],
$$

$$
d_{\rm can}\in[2.57522203923\mathbin{\pm}1.55\cdot10^{-12}],\qquad
\sqrt3\,d_{\rm can}\in[4.46041541272\mathbin{\pm}3.05\cdot10^{-12}].
\tag{24}
$$

The uncertainty in the reused \(\mu\) enclosure dominates the coefficient interval. The analytic identity, numerical enclosure, and normal-form interpretation are separate parts of the result.

## Dynamical scope

The result supplies a complete canonical sixth coefficient, including the missing slow-acceleration and fixed-action incidence, rather than another launch-only coefficient. It does not provide a finite-size bound on the remaining canonical map or a certified launch ball at \(\delta=1/16\).

Positive \(d_{\rm can}\) does not establish a turning mechanism in the normal model. The cubic slow kinetic term is negative, and an escaping phase orbit has \(P_c\) of quadratic size, so the uncomputed momentum-dependent sixth terms contribute at the same weighted order. The exact finite-amplitude valley-return theorem concerns the original positive-kinetic factor and does not follow from truncating this coefficient.

The physical source still retains its full transverse variables, Clifford transport, orbit covariance, and rest outputs. Formula (15) is a scalar finite-order statement on the exact axial factor; it neither constructs the full returning Poisson germ nor cancels its endpoint current. Those continuation and quantum matching questions, and the original positive-point-spectrum assertion, remain open.
