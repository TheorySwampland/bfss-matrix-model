# Spectator planar quantum tail

Date: 2026-10-22. Batch: 073. Status: a full-coordinate quantum fluctuation equation along the actual planar tail, an explicit finite-Fock propagation budget, and a fixed-chart endpoint obstruction. New deductions await independent review. The unit [ENTRY](../ENTRY.md) was read fully on resuming, and the current status and accepted planar attachment notes were consulted. No earlier spectrum, coefficient certificate, flight enclosure, or unitarity calculation is rerun.

The inputs are the actual [finite-flight attachment](spectator-planar-finite-flight.md), its [quantified tail graph](spectator-planar-tail-graph-bound.md), the accepted [complete planar Hessian](spectator-planar-c-escape.md), the new [canonical indicial estimate](spectator-planar-canonical-indicial.md), and the exact full Clifford coefficient in [the weighted quartic operator](weighted-quartic-core-operator.md#fermion-transport). Every calculation below retains all forty-five configuration variables. A finite-Fock projection is an observation used in an estimate, not a quantum reducing sector.

## Result

Let \((q_*(t),p_*(t))\) be the actual attached tail, and write

$$
u=T-t,\qquad u_0=T-t_0>0,\qquad
R=\frac{u_0}{u},\qquad \tau=\log R,
$$

$$
\epsilon(u)=hu^3=\epsilon_0R^{-3},\qquad
\epsilon_0=hu_0^3.
\tag{1}
$$

The entry \(u_0\) is fixed. Constants may depend on its fixed tail patch but not on \(h\), \(u\), or \(R\). The exact actual quadratic fluctuation propagator is metaplectic on all forty-five variables, with a separate unitary matrix transport on the complete Clifford fiber. Its symplectic transfer satisfies

$$
\|S(\tau,0)\|\le CR^{7/2},\qquad
s_1(S)s_2(S)s_3(S)\ge cR^{17/2},
\tag{2}
$$

where \(s_j\) are the decreasing singular values. Thus, for fixed total oscillator cutoffs \(\Pi_{N_-},\Pi_{N_+}\),

$$
\boxed{
\|\Pi_{N_+}U_2(\tau,0)\Pi_{N_-}\|
\le C_{N_-,N_+}R^{-17/4}.
}
\tag{3}
$$

The bare quadratic evolution has no strong limit on a nonzero state in this fixed balanced Fock chart as \(u\downarrow0\). Its norm remains one, while all fixed finite-Fock matrix elements tend to zero.

For a fixed finite-Fock input, the exact scalar cubic and quartic terms and the full Clifford fluctuation give the explicit accumulated error

$$
\boxed{
\mathcal E_N(h,R)
\le C_N\left[
\sqrt{\epsilon_0}(R^9-1)
+\epsilon_0(R^{11}-1)
+\sqrt{\epsilon_0}(R^2-1)
\right].
}
\tag{4}
$$

These are respectively the scalar cubic, scalar quartic, and matrix-linear contributions. Consequently a sufficient range for comparison with the actual local evolution is

$$
R=o(\epsilon_0^{-1/18}),
\tag{5}
$$

or, conveniently, \(R=\epsilon_0^{-\kappa}\) with a fixed \(0<\kappa<1/18\). Proper moving-cutoff sources are retained below. Equation (5) is a controlled balanced family, not an optimized aperture theorem or an endpoint limit for the actual nonlinear equation.

The actual center Clifford coefficient is integrable at the endpoint. There is no nonzero \(F_*/u\) term on the planar profile. This removes a possible logarithmic matrix rotation, but does not remove the transverse spreading in (2).

## Exact fluctuation equation

The actual operator is

$$
P_0=\frac12(hD_q)^{\mathsf T}G(hD_q)+V_4(q)+hF(q),
$$

$$
G=\operatorname{diag}
\left(I_5,-\mu I_7,-\frac{3\mu}{2}I_3,\frac12I_{30}\right),
\qquad F=F_1(s)+F_r(b).
\tag{6}
$$

Here \(D=-i\partial\). The complete matrix \(F\) is Hermitian and linear. The inherited minimal graph domain is used for localized source identities; no selfadjoint realization at infinity is selected.

Perform the exact Weyl translation by the actual scalar trajectory, include its classical action phase, and use the unitary balanced dilation

$$
\delta q=\sqrt{hu}\,x,\qquad
\delta p=\sqrt{h/u}\,D_x.
\tag{7}
$$

Equivalently, before dividing by \(\sqrt h\), the canonical pair is \((u^{-1/2}\delta q,u^{1/2}\delta p)\). Put \(Q_*(\tau)=u q_*(t)\). The translated equation \(ih\partial_t\Psi=P_0\Psi\) is exactly

$$
\begin{aligned}
i\partial_\tau v
={}&\Bigl[
H_2(\tau)+uF(q_*(t))
+\sqrt{\epsilon(u)}\,V_3(Q_*(\tau);x)\\
&\hspace{27mm}+\epsilon(u)V_4(x)
+\sqrt{\epsilon(u)}F(x)
\Bigr]v,
\end{aligned}
\tag{8}
$$

where

$$
\begin{aligned}
H_2(\tau)
={}&\frac12D_x^{\mathsf T}GD_x
+\frac12x^{\mathsf T}D^2V_4(Q_*(\tau))x\\
&+\frac14(x\cdot D_x+D_x\cdot x),
\end{aligned}
\tag{9}
$$

$$
V_3(Q;x)=\frac16D^3V_4(Q)[x,x,x].
\tag{10}
$$

There is no omitted scalar Taylor remainder: \(V_4\) is quartic, and (8) retains its complete third and fourth variations. The kinetic matrix is constant. The full matrix fluctuation in (8) is exact because \(F\) is linear. A real scalar spectral shift only adds its scalar phase and does not alter the estimates below.

The complete translated Clifford fiber is retained in (8). In particular the matrix coefficients in \(F(x)\) need not commute with the center matrix transport. Their full norm, rather than an instantaneous eigenspace, is used in (4).

## Canonical rate

The quantified actual tail gives

$$
Q_*(\tau)=Ae_c+O(u^{1/2}),\qquad
D^2V_4(Q_*(\tau))=K_*+O(u^{1/2}),
\tag{11}
$$

with the possible fixed negative-profile parity understood. Here \(A=\sqrt{2/(3\mu)}\) and \(K_*=D^2V_4(Ae_c)\). The scalar quadratic Hamiltonian matrix in (9) is

$$
B(\tau)=
\begin{pmatrix}
I/2&G\\
-D^2V_4(Q_*(\tau))&-I/2
\end{pmatrix}.
\tag{12}
$$

Completing the square by \(\zeta=D_x+\tfrac12G^{-1}x\) gives the limiting quadratic form

$$
H_{2,*}=\frac12\zeta^{\mathsf T}G\zeta
+\frac12x^{\mathsf T}(K_*-\tfrac14G^{-1})x.
\tag{13}
$$

If \(\lambda\) is an accepted projectively rescaled root, its balanced canonical root is

$$
\nu=\lambda+\frac32,
\qquad
\nu^2=\ell+\frac94.
\tag{14}
$$

The complete count is twenty-nine real hyperbolic coordinate pairs and sixteen elliptic pairs. The latter contain twelve positive-kinetic perpendicular pairs and four negative-kinetic \(c,a\) pairs. These are all unitary metaplectic degrees of freedom. Projective stability of eighty-three directions is not a statement that the balanced quantum dynamics has eighty-three contracting canonical directions.

The three genuine expanding shear directions have

$$
\begin{array}{c|c|c|c}
\text{direction}&G&K_*&\nu\\ \hline
\text{axial shear}&1&-12&7/2\\
\text{two off-axis shears}&1&-6&5/2
\end{array}
\tag{15}
$$

Their corresponding projective roots are \(2,1,1\). They remain after the radial endpoint-time and energy pair is removed to form a transverse characteristic section. No such reduction is needed for the full forty-five-variable calculation (8).

The new canonical indicial result supplies a bounded invertible left frame

$$
S(\tau,0)=P(\tau)e^{B_*\tau}C,
\qquad
P(\tau)=I+O(e^{-\gamma\tau}),\quad 0<\gamma<1/2.
\tag{16}
$$

Its semisimple limiting matrix gives precisely (2), including the three-direction volume bound. This argument uses the left frame. It does not assume convergence of \(e^{-B_*\tau}S(\tau,0)\): conjugation by the hyperbolic limit can amplify a decaying off-diagonal correction.

For the same reason, integrability of the coefficient error in (11) does not itself prove an integrable quantum perturbation in the limiting metaplectic interaction picture. The exact actual \(H_2(\tau)\), rather than \(H_{2,*}\), is used throughout the propagation estimate.

## Clifford endpoint

The exact fermion formula in the accepted weighted quartic operator has only \(s,b\) coefficients. Its \(a,c\) coefficients vanish by the closed-excursion identities. Hence

$$
F(Ae_c)=0.
\tag{17}
$$

Along the actual attached tail, (11) and linearity give

$$
F(q_*(t))=O(u^{-1/2}),\qquad
uF(q_*(t))=F(Q_*(\tau))=O(u^{1/2}).
\tag{18}
$$

The center transport

$$
\partial_t\mathcal U_F(t)
=-iF(q_*(t))\mathcal U_F(t)
\tag{19}
$$

therefore has a unitary operator-norm limit at \(T\), with

$$
\|\mathcal U_F(T)-\mathcal U_F(t)\|\le Cu^{1/2}.
\tag{20}
$$

This is the full matrix holonomy. The fluctuation \(F(x)\) in (8) remains and accounts for the last term in (4). Integrability of the center coefficient must not be substituted for a bound on that fluctuation on a spreading packet.

## Finite-Fock observation

Let \(U_2\) denote the exact evolution generated by \(H_2(\tau)+uF(q_*(t))\). Its bosonic part is metaplectic; the center matrix factor is unitary and commutes with the bosonic operator. Let \(\Pi_N\) cut off total occupation in a fixed reference oscillator on all forty-five \(x\) variables, tensored with the identity on the complete internal fiber.

For a symplectic singular-value decomposition, write the expanding singular values as \(e^{r_j}\), \(r_j\ge0\). The compact symplectic factors preserve total oscillator number. Between fixed Hermite vectors, the diagonal squeeze has a bound

$$
|\langle\varphi_\alpha,\operatorname{Mp}(S)\varphi_\beta\rangle|
\le C_{\alpha,\beta}\prod_j(\cosh r_j)^{-1/2}.
\tag{21}
$$

Indeed the finite Hermite formula is its vacuum determinant factor times a finite sum of products of \(\tanh r_j\) and \(\operatorname{sech}r_j\), whose absolute values are at most one. The finite-dimensional compact factors do not change the bound on each fixed total-occupation space. Equations (2) and (21) prove (3).

On the exact ray the three-shear factor alone has squeezes \((7\tau/2,5\tau/2,5\tau/2)\), and its vacuum factor has the exponent \(17/4\). Other modes are retained in the full estimate. No assertion of an unrestricted-rest partial compression is needed.

Finite Hermite vectors are dense. Thus (3) implies weak convergence of the bare \(U_2\) to zero in this fixed balanced chart. Since \(U_2\) preserves norm, it has no strong endpoint limit on any nonzero vector. This does not rule out a further-renormalized trace construction or an actual nonlinear wave operator with additional structure. It does rule out obtaining an endpoint operator merely by taking the strong limit of the finite-\(u\) Fock transport.

## Actual nonlinear budget

For fixed total occupation \(N\), exact quadratic Egorov and (2) give

$$
\|x^{\otimes k}U_2(\tau,0)v\|
\le C_{N,k}R^{7k/2}\|v\|,
\qquad v\in\operatorname{Ran}\Pi_N.
\tag{22}
$$

The corresponding physical fluctuation moments are

$$
\|\delta q^{\otimes k}\Psi_2(t)\|
\le C_{N,k}
\left(\sqrt h\,u_0^{1/2}R^3\right)^k.
\tag{23}
$$

Since \(Q_*(\tau)\) stays bounded, the exact remainder in (8), evaluated on this quadratic state, obeys

$$
\begin{aligned}
\|\mathcal R(\tau)U_2v\|
\le C_N\bigl[
\sqrt{\epsilon_0}R^9
+\epsilon_0R^{11}
+\sqrt{\epsilon_0}R^2
\bigr]\|v\|.
\end{aligned}
\tag{24}
$$

Integrating \(d\tau=dR/R\) proves (4), with the harmless factors \(1/9,1/11,1/2\) included in \(C_N\). No cubic or matrix term is omitted to obtain this sufficient range.

For any Hermitian finite-interval local completion agreeing with the actual operator on the chosen moving tube, Duhamel gives the comparison error (4), plus the explicit cutoff source below. Such a completion is only a device for a finite microlocal comparison. It is not a selfadjoint boundary condition for the actual operator at \(u=0\).

In particular the actual local finite-Fock compression in this range is bounded by

$$
C_{N_-,N_+}R^{-17/4}
+\mathcal E_{N_-}(h,R)
+\text{proper-cutoff error}.
\tag{25}
$$

## Geometric aperture

The normalized geometric fluctuation variables are

$$
\delta Q=u\delta q,\qquad
\delta\Pi=u^2\delta p,
\qquad
[\delta Q_j,\delta\Pi_k]=ih u^3\delta_{jk}.
\tag{26}
$$

For the balanced family above, their largest root-mean-square width is bounded by

$$
C_N\sqrt{\epsilon_0}R^2.
\tag{27}
$$

Merely keeping this family within a fixed normalized aperture \(a>0\) requires \(R\ll\epsilon_0^{-1/4}\), up to its fixed constants. The sufficient actual comparison range (5) is stricter. Neither exponent is asserted to be the optimum over arbitrarily squeezed incoming states.

A fixed geometric aperture corresponds in the balanced Fock chart to an occupation scale

$$
N(u)\asymp\frac{a^2}{h u^3}.
\tag{28}
$$

It tends to infinity. The constants in (3) are for fixed \(N_-,N_+\), so (3) cannot be read as loss of flux from a fixed geometric aperture. The full evolution still preserves flux on each covered finite interval. A uniform endpoint aperture statement requires a separate uncertainty and matching argument.

## Proper source and minimal domain

Let \(B_h(t)\) be a proper moving phase cutoff around the actual center and a fixed normalized aperture, and put \(w_h=B_h\Psi_2\). If \(e_2=(ih\partial_t-P_0)\Psi_2\), the exact localized source is

$$
e_h=(ih\partial_t-P_0)w_h
=B_he_2+\bigl(ih\dot B_h-[P_0,B_h]\bigr)\Psi_2.
\tag{29}
$$

The second term is a genuine moving-boundary source. In the range (5), (27) leaves a fixed aperture margin. The Gaussian-polynomial moment bounds of arbitrary fixed order make its integrated contribution rapidly small after proper enlarged cutoffs; the finite powers of \(u^{-1}\) and \(h^{-1}\) are absorbed by taking the order sufficiently large. It nevertheless remains the explicit term in (29), rather than being silently set to zero.

There is an exact stationary source identity which does not assume a global propagator. For a smooth time weight \(a(t)\) on a finite interval and a real energy \(E\), define

$$
v_h=\int a(t)e^{iEt/h}w_h(t)\,dt.
\tag{30}
$$

Then

$$
\begin{aligned}
(P_0-E)v_h
={}&ih\,[a(t)e^{iEt/h}w_h(t)]_{\rm ends}\\
&-ih\int a'(t)e^{iEt/h}w_h(t)\,dt
-\int a(t)e^{iEt/h}e_h(t)\,dt.
\end{aligned}
\tag{31}
$$

For every fixed \(h\) and positive terminal \(u\), proper physical localization puts these vectors in the inherited compact core or its minimal graph closure. The identities extend there by graph approximation. Equivariant coefficient data are kept in their inherited physical charts; no lower-dimensional scalar plane or fixed fermion eigenspace is imposed.

A compact time weight removes the displayed endpoint value only by introducing its \(a'\) source. No lower bound on the norm of the oscillatory integral (30), cancellation of its endpoint sources, or normalized \(o(h^{4/3})\) quasimode is supplied by this construction.

The completed quantum statement is finite: the actual tail admits the full-coordinate equation (8), the exact quadratic estimate (3), the explicit sufficient nonlinear budget (4), and the source identity (31). The center Clifford transport reaches the endpoint in norm. The bare Fock transport does not, and the nonlinear finite-interval comparison does not extend to \(u=0\) at fixed \(h\).
