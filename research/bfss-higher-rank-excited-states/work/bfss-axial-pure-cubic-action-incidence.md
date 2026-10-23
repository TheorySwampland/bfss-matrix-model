# BFSS axial pure cubic action incidence

Date: 2026-10-23. Batch: 087. Status: a formal fixed-action pure-cubic sixth coefficient in the orthogonal dynamical canonical gauge, with an explicit lower action incidence and a closed coefficient reduction. The unit [ENTRY](../ENTRY.md) was reread fully. Inputs are the [frozen sixth cell](core-axial-sixth-cell.md), [canonical fast-action lift](bfss-axial-port-canonical-lift.md), and [dynamical cubic jet](bfss-axial-port-dynamical-cubic-jet.md). No earlier numerical coefficient or trajectory calculation is rerun.

At \(x=P_s=P_c=0\), the pure configuration part of the averaged scalar Hamiltonian is

$$
H_{\rm can}=h_0(I)+\frac34y^4+\frac{d_{\rm can}}{A^2}y^6+\cdots,
\qquad
\boxed{d_{\rm can}=3-\frac9\mu\langle W^2\rangle.}
\tag{1}
$$

Here \(A\) is the breathing amplitude specified by the canonical fast action, \(q''=-2q^3\), \(q(0)=1\), \(\mu=\langle q^2\rangle\), and \(W'=q^2-\mu\), \(W(0)=0\). Brackets are normalized full-period averages. The gauge requires every cubic configuration correction to be orthogonal to the corresponding periodic Jacobi kernel, with canonical momenta supplied by the associated symplectic lift.

The result is a classical formal coefficient in that specified gauge. It does not supply the other momentum-dependent weight-six terms or establish any finite-amplitude orbit behavior.

## Routh incidence

Work first at \(A=1\). Write the physical position and momentum along the actual periodic canonical reconstruction as \(X\) and \(\Pi\), with mass matrix \(M=\operatorname{diag}(6,1,1)\). Let \(X_t\) mean differentiation only in the fast canonical angle, at its actual frequency \(\omega\). Exactness of the canonical one-form gives

$$
\langle\Pi\cdot X_t\rangle=\omega I.
\tag{2}
$$

Completing the kinetic square gives the exact identity

$$
H-\omega I
=-\mathcal L(X;\omega)
+\frac12\left\langle
(\Pi-MX_t)^{\mathsf T}M^{-1}(\Pi-MX_t)
\right\rangle,
\qquad
\mathcal L=\left\langle\frac12X_t^{\mathsf T}MX_t-V(X)\right\rangle.
\tag{3}
$$

At zero slow momentum, reversibility gives \(\dot Q=0\). The leading slow force on the pure cubic axis is \(\dot P_c=-3y^3\). Consequently the only weight-three component of the mismatch in (3) is

$$
(\Pi-MX_t)_b=-3g\,y^3,\qquad
g=-q'-qW.
\tag{4}
$$

The radial and shear mismatch begin at weight four, so they first enter the squared term in (3) at weight eight. They must nevertheless be retained in the action identity (2), where they can pair with a leading fast velocity.

Let \(W_3\) be the stationary frozen cubic cell, and define

$$
J_b=-\partial_t^2-2q^2,\qquad
h=q^3-\frac{q}{3\mu},\qquad
C=\left(\mu+\frac1\mu\right)q-2g',\qquad
\psi=J_b^\dagger C,\quad \langle q\psi\rangle=0.
\tag{5}
$$

The orthogonal dynamical correction is \(X_{3,b}=W_{3,b}+3\psi y^3\). Stationarity of the frozen cell makes the corresponding change in the sixth coefficient of \(\mathcal L\) exactly

$$
\Delta\mathcal L_6
=\frac92\langle C\psi\rangle y^6.
\tag{6}
$$

All occurrences of the higher configuration jets \(X_4,X_5\) in \(\mathcal L_6\) cancel using the background Euler equation, the Jacobi equation for the first response, and the second cell equation. This cancellation is performed in the Routh expression (3), not in energy alone. The higher jets can therefore enforce the actual action constraint without leaving an additional sixth energy coefficient. Combining (3), (4), and (6) yields

$$
\boxed{
d_{\rm can}
=d_{\rm cell}
+\frac92\bigl(\langle g^2\rangle-\langle C\psi\rangle\bigr),
\qquad
d_{\rm cell}=\frac{81}{2}\langle h,J_b^\dagger h\rangle.
}
\tag{7}
$$

There is also no leftover contribution from the small difference between the actual canonical fast frequency and the background frequency. The quadratic slow kinetic term and quartic potential are independent of \(I\), so the canonical frequency difference begins at weight six. Its linear contribution to \(-\mathcal L\) is \(-I\,\Delta\omega\); the same term occurs on the left side of (3). They cancel. An auxiliary reconstruction frequency can instead have an order-four shift when an uncorrected loop action is used; the explicit calculation below shows why such a shift cannot simply be declared absent.

## Explicit fourth-order action term

The quadratic Floquet lift already contains a radial term linear in \(yP_c\). At \(A=1\), the combined fast action and phase lift gives

$$
r=q-\frac q{12}y^2+\frac{q'+2qW}{12}\,yP_c+\cdots.
\tag{8}
$$

For completeness, let \(K=q^3-q'W\). The off-diagonal coefficient in \(M_F^{\mathsf T}JM_{F,t}\), for the cubic Floquet matrix \(M_F\), is

$$
B=-2q^3g-q'K.
$$

The action-induced radial coefficient is \(qB/12\), and the phase-induced coefficient is \(-gq'^2/12\). Their sum is

$$
\frac{qB-gq'^2}{12}=\frac{q'+2qW}{12},
$$

which proves (8). The diagonal \(y^2\) coefficient from the same lift is \(-q/12\), as required by the second cell.

At \(P_c=0\), differentiating (8) along \(\dot P_c=-3y^3\) gives

$$
(\Pi-MX_t)_r=-\frac32(q'+2qW)y^4+\cdots.
\tag{9}
$$

The order-\(y^4\) action cross term receives both radial and cubic contributions. With the unit fast derivative, their coefficients are

$$
\begin{aligned}
\left\langle q'\left[-\frac32(q'+2qW)\right]\right\rangle
&=-\frac12-\frac32\mu^2,\\
-3\langle q'g\rangle
&=\frac32+\frac32\mu^2.
\end{aligned}
\tag{10}
$$

Thus

$$
\boxed{
[y^4]\left\langle(\Pi-MX_t)\cdot X_t\right\rangle=1.
}
\tag{11}
$$

Here \(\langle q'^2\rangle=2/3\) and
\(\langle qq'W\rangle=-(1/3-\mu^2)/2\) were used. The slow-coordinate part of the radial velocity is essential to this cancellation. Equation (11) does not assert that the full action changes: the higher radial reconstruction compensates it when the canonical action is fixed. It proves that an action correction is present before that compensation, and explains why energy alone with the higher radial jet suppressed would not justify (7).

## Closed coefficient reduction

Choose any periodic primitive \(T\) of \(W\), so \(T'=W\) and \(T''=q^2-\mu\). Define

$$
\tau=T-\frac{\langle q^2T\rangle}{\mu},
\qquad
L=-q\tau.
\tag{12}
$$

The additive constant in \(T\) disappears from \(\tau\), and \(\langle qL\rangle=0\). A direct product calculation gives

$$
J_bL=2q'W+q(q^2-\mu)=3h+C.
\tag{13}
$$

It follows that

$$
\psi=L-3J_b^\dagger h,
\qquad
X_{3,b}=3Ly^3.
\tag{14}
$$

In particular, the pure-cubic dynamical configuration correction has an explicit periodic primitive representation; no second Green inversion is needed to describe it.

Put \(Q=\langle h,J_b^\dagger h\rangle\). Self-adjointness and (14) give

$$
\langle C\psi\rangle
=\langle L,J_bL\rangle-6\langle Lh\rangle+9Q.
\tag{15}
$$

The last term cancels \(d_{\rm cell}\) in (7). The remaining averages simplify without numerical evaluation. The ground-state identity for \(J_bq=0\) gives

$$
\langle L,J_bL\rangle=\langle q^2W^2\rangle.
\tag{16}
$$

Also,

$$
\langle g^2\rangle-\langle q^2W^2\rangle
=\frac13+\mu^2.
\tag{17}
$$

To compute the remaining mixed average, use

$$
\langle q^2T\rangle=\mu\langle T\rangle-\langle W^2\rangle,
\qquad
q^4=\frac13-\frac16(q^2)''.
$$

These identities imply

$$
\langle Lh\rangle
=\frac{1-3\mu^2}{18}-\frac{\langle W^2\rangle}{3\mu}.
\tag{18}
$$

Substitution of (15)–(18) into (7) gives

$$
d_{\rm can}
=\frac92\left[
\frac13+\mu^2
+6\left(\frac{1-3\mu^2}{18}
-\frac{\langle W^2\rangle}{3\mu}\right)
\right]
=3-\frac9\mu\langle W^2\rangle,
$$

as stated in (1).

## Analytic bound and scope

The function \(W\) has zero mean and half the period of \(q\). If \(\omega_*=\pi\sqrt2/(2K(1/2))\) is the fundamental frequency of \(q\), the periodic Poincare inequality gives

$$
0<\langle W^2\rangle
\le\frac{\langle(q^2-\mu)^2\rangle}{4\omega_*^2}
=\frac{1/3-\mu^2}{4\omega_*^2}.
\tag{19}
$$

Since \(\mu>1/3\) and \(\omega_*>1\), this proves the strict bounds

$$
\boxed{\frac32<d_{\rm can}<3.}
\tag{20}
$$

The first inequality for \(\mu\) follows pointwise from \(q^2\ge q^4\), with strict inequality on a set of positive measure. The frequency bound follows from the strict integral bound \(K(1/2)<\pi/\sqrt2\). No decimal coefficient or old Green computation is needed for (20).

At general amplitude the sixth term carries \(A^{-2}\), as do the dynamical cubic reconstruction and the squared leading velocity mismatch. The sign is therefore unchanged. The effective cubic kinetic energy is still negative, so a positive pure configuration coefficient by itself does not produce a classical outer turning point or identify the full normal source with a finite-amplitude BFSS orbit.
