# Spectator planar symplectic frame

Date: 2026-10-22. Batch: 074. Status: an exact symplectic asymptotic frame for the full ninety-dimensional Jacobi flow along the actual coupled planar tail, with three exactly transported canonical pairs. The unit [ENTRY](../ENTRY.md) was reread fully. This is an analytic continuation of the [actual-tail left conjugacy](spectator-planar-tail-indicial.md#asymptotic-transfer-theorem), the [canonical balance](spectator-planar-canonical-indicial.md#canonical-balance), and the normalization in the [principal aperture calculation](spectator-planar-quantum-aperture.md#canonical-shear-pair). No spectrum calculation, CAPD run, previous certificate, or numerical test is repeated.

The new point is that the previously constructed general-linear left conjugacy can be repaired to an exact symplectic one without changing its conjugacy equation or decay rate. This produces exact canonical commutation relations for adapted expanding observables. The corresponding metaplectic factorization concerns the full quadratic Jacobi Hamiltonian along the coupled trajectory.

## Canonical equation

Fix the base tail and its actual endpoint \(T\). Let \(u=T-t=u_0e^{-\tau}\), where \(\tau=0\) denotes a chosen finite entry. For all forty-five position and momentum variations \((y,\pi)\), use

$$
\xi=u^{-1/2}y,\qquad
\zeta=u^{1/2}\pi+\frac12G^{-1}\xi,\qquad
z=\binom{\xi}{\zeta},\qquad
J=\begin{pmatrix}0&I_{45}\\-I_{45}&0\end{pmatrix}.
\tag{1}
$$

The variables \(z\) are canonical at each fixed \(u\). The exact actual-tail equation is

$$
z'=A(\tau)z,\qquad
A(\tau)=
\begin{pmatrix}
0&G\\
\frac14G^{-1}-H_\tau&0
\end{pmatrix}
=A_*+E(\tau),
\tag{2}
$$

$$
H_\tau=D^2V_4(uq_0(t)),\qquad
E(\tau)=
\begin{pmatrix}0&0\\-(H_\tau-H_*)&0\end{pmatrix}
=O(e^{-\tau/2}).
\tag{3}
$$

Both \(A_*\) and \(E(\tau)\) are Hamiltonian matrices:
\(A_*^{\mathsf T}J+JA_*=0\) and \(E^{\mathsf T}J+JE=0\). This uses the symmetry of the full Hessian, including its mixed entries along the coupled orbit. The principal \(A_*\) is semisimple by the accepted indicial calculation.

The batch 073 construction, followed by the fixed coordinate changes in (1), gives, for any fixed \(0<\gamma<1/2\), a real invertible left conjugacy

$$
P'=A(\tau)P-PA_*,\qquad
P(\tau)=I+O(e^{-\gamma\tau}).
\tag{4}
$$

Only (4) is used below. It does not initially assert that \(P\) is symplectic.

## Exact symplectic repair

On a sufficiently late interval define

$$
M=P^{\mathsf T}JP,\qquad
D=J^{-1}M,\qquad
R=D^{-1/2},\qquad
S=PR.
\tag{5}
$$

The inverse square root is the real analytic matrix branch through \(D=I\). Since \(D=I+O(e^{-\gamma\tau})\), it is defined by the convergent binomial series after making \(\|D-I\|<1\). No positivity of \(D\) as a Euclidean symmetric matrix is needed.

The skew symmetry of \(M\) implies

$$
D^{\mathsf T}J=JD.
\tag{6}
$$

By (4) and the Hamiltonian identity for \(A(\tau)\),

$$
M'=-A_*^{\mathsf T}M-MA_*,
\qquad
D'=A_*D-DA_*.
\tag{7}
$$

Every analytic function of \(D\) inherits the commutator equation and the \(J\)-selfadjoint identity. In particular,

$$
R'=[A_*,R],\qquad R^{\mathsf T}J=JR,\qquad RD=DR.
\tag{8}
$$

These identities follow term by term from the convergent power series; no commutativity of \(D\) with \(D'\) is assumed. Consequently

$$
S^{\mathsf T}JS
=R^{\mathsf T}JDR
=JRDR
=J,
$$

$$
S'=A(\tau)S-SA_*,
\qquad
S=I+O(e^{-\gamma\tau}).
\tag{9}
$$

Thus \(S\) is an exact symplectic left conjugacy, with the same decay order as \(P\). If the construction begins later than the chosen entry, extend \(S\) back to that finite entry by its conjugacy equation. Equivalently, using the actual symplectic flow \(F\),

$$
S(\tau)=F(\tau,\tau_1)S(\tau_1)e^{A_*(\tau_1-\tau)}.
\tag{10}
$$

All factors are symplectic, so the extension remains symplectic. The exact propagator therefore has the factorization

$$
\boxed{
F(\tau,\sigma)=S(\tau)e^{A_*(\tau-\sigma)}S(\sigma)^{-1}.
}
\tag{11}
$$

One such frame is fixed throughout the rest of this note. Its uniqueness is not required.

This construction can preserve any already established finite canonical symmetry group. If its matrices \(\Gamma\) commute with \(A_*\) and \(A(\tau)\), first average the general-linear conjugacy as
\(|\mathcal G|^{-1}\sum_{\Gamma\in\mathcal G}\Gamma^{-1}P\Gamma\). The conjugacy equation is linear in \(P\), so the average still satisfies (4), is near the identity, and is invertible sufficiently late. Its \(D,R,S\) in (5) then also commute with the group. This is a compatibility statement; the specific fixed-space character identities are established separately.

## Three exact canonical pairs

Choose the principal axial shear and the two off-axis shear pairs. Their kinetic masses are one. Write

$$
(k_1,k_2,k_3)=(2,1,1),\qquad
\nu_j=k_j+\frac32,\qquad
N=\operatorname{diag}(7/2,5/2,5/2).
\tag{12}
$$

For the principal balanced coordinates define constant real row matrices \(L_U,L_W\), supported on these three pairs, by

$$
(L_Uz)_j=\frac{\zeta_j+\nu_j\xi_j}{2\nu_j},
\qquad
(L_Wz)_j=\zeta_j-\nu_j\xi_j.
\tag{13}
$$

They obey the exact identities

$$
L_UJL_U^{\mathsf T}=0,\qquad
L_WJL_W^{\mathsf T}=0,\qquad
L_UJL_W^{\mathsf T}=I_3,
$$

$$
L_UA_*=NL_U,\qquad L_WA_*=-NL_W.
\tag{14}
$$

For the actual coupled system put \(\widetilde z=S(\tau)^{-1}z\). At each time this is a canonical change of all ninety coordinates. Set

$$
\widetilde Q_j=u^{3/2}\widetilde\xi_j,\qquad
\widetilde\Pi_j=u^{3/2}
\left(\widetilde\zeta_j-\frac12\widetilde\xi_j\right),
$$

$$
\boxed{
U_j(\tau)=
\frac{\widetilde\Pi_j+(k_j+2)\widetilde Q_j}{2k_j+3}
=u^{3/2}(L_US(\tau)^{-1}z)_j,
}
$$

$$
\boxed{
W_j(\tau)=
\widetilde\Pi_j-(k_j+1)\widetilde Q_j
=u^{3/2}(L_WS(\tau)^{-1}z)_j.
}
\tag{15}
$$

This is exactly the principal aperture normalization, applied after the symplectic asymptotic frame. In particular, no unspecified eigenvector factor enters its Poisson bracket. At a fixed time,

$$
\{U_i,U_j\}=0,\qquad
\{W_i,W_j\}=0,\qquad
\{U_i,W_j\}=u^3\delta_{ij}.
\tag{16}
$$

At the entry define \(U_0=U(0)\), \(W_0=W(0)\). Equations (11) and (14), with \(r=u/u_0=e^{-\tau}\), give the exact actual-flow pullbacks

$$
\boxed{
U_j(\tau)\circ F(\tau,0)=r^{-k_j}U_{0,j},
\qquad
W_j(\tau)\circ F(\tau,0)=r^{k_j+3}W_{0,j}.
}
\tag{17}
$$

These are equalities for the time-dependent adapted observables, not asymptotic estimates. Their scale-factor product is \(r^3\), as required by (16). The entry rows are fixed linear combinations of all entry variables once the base tail and frame have been fixed; they need not equal the uncorrected entry shear rows.

## Expanding coisotropic kernel

Let

$$
\mathcal C_\tau=\ker\!\left(L_US(\tau)^{-1}\right).
\tag{18}
$$

The row rank is three, and the rows are mutually Poisson commuting. Hence \(\mathcal C_\tau\) is a codimension-three coisotropic linear subspace. Explicitly,

$$
\mathcal C_\tau^\omega
=\operatorname{ran}\!\left(JS(\tau)^{-\mathsf T}L_U^{\mathsf T}\right)
\subset\mathcal C_\tau,
\qquad
\dim\mathcal C_\tau^\omega=3.
\tag{19}
$$

The inclusion follows directly from the first identity in (14) and symplecticity of \(S\). Since every factor \(e^{\nu_j\tau}\) is nonzero, (17) gives

$$
F(\tau,0)\mathcal C_0=\mathcal C_\tau.
\tag{20}
$$

This constructs the required three commuting expanding covectors and their conjugates within the full phase space. It does not perform the physical energy or angular-momentum reduction, nor identify a nonlinear escape set with this linear kernel.

## Metaplectic lift and exact CCR

Let \(\mathcal M(\tau,\sigma)\) be the exact metaplectic evolution of the full real quadratic Jacobi Hamiltonian generating (2), on \(L^2(\mathbb R^{45})\). Choose the lift \(\widehat S(\tau)\) of \(S(\tau)\) which is near the identity on a sufficiently late tail. Extend it continuously to the finite entry, and let \(\mathcal M_*(\tau-\sigma)\) be the principal one-parameter metaplectic group. Then

$$
\boxed{
\mathcal M(\tau,\sigma)
=\widehat S(\tau)\,
\mathcal M_*(\tau-\sigma)\,
\widehat S(\sigma)^{-1}.
}
\tag{21}
$$

The right side is a continuous lift of (11) and equals the identity when \(\tau=\sigma\); thus it is the lift defining the actual propagator. No remaining sign choice is used in (21).

The near-identity lift satisfies

$$
\widehat S(\tau)\longrightarrow I
\quad\text{strongly as }\tau\to\infty.
\tag{22}
$$

This follows from strong continuity of the metaplectic representation in a neighborhood where its covering map has the chosen branch. Operator-norm convergence is not asserted. Nor does (22) justify replacing \(\widehat S(\tau)\) by \(I\) on the moving vectors \(\mathcal M_*(\tau)f\), or commuting it past the expanding classical matrix \(e^{A_*\tau}\).

Quantize the real linear observables in (15). On their common Schwartz core,

$$
[\widehat U_i(\tau),\widehat U_j(\tau)]=0,\qquad
[\widehat W_i(\tau),\widehat W_j(\tau)]=0,\qquad
[\widehat U_i(\tau),\widehat W_j(\tau)]
=i\hbar u^3\delta_{ij}.
\tag{23}
$$

In particular,

$$
\boxed{
[\widehat U_{0,i},\widehat W_{0,j}]
=i\epsilon_0\delta_{ij},\qquad
\epsilon_0=\hbar u_0^3.
}
\tag{24}
$$

Each family of three rows is strongly commuting. Indeed, (13) is a canonical transformation on three principal pairs, extendible by the other forty-two pairs, and \(S^{-1}\) is a full canonical transformation. Thus these real linear operators have the standard joint spectral calculus after a metaplectic change of variables. The exact Weyl CCR, rather than only a formal commutator calculation, apply.

Metaplectic covariance turns (17) into the Heisenberg identities

$$
\boxed{
\begin{aligned}
\mathcal M(\tau,0)^*\widehat U_j(\tau)\mathcal M(\tau,0)
&=r^{-k_j}\widehat U_{0,j},\\
\mathcal M(\tau,0)^*\widehat W_j(\tau)\mathcal M(\tau,0)
&=r^{k_j+3}\widehat W_{0,j}.
\end{aligned}}
\tag{25}
$$

Consequently the same identities hold for their spectral projections. They provide the finite-dimensional canonical input for aperture estimates; no Hilbert–Schmidt or transmission-norm bound is derived here.

## Raw row comparison

The frame estimate gives a coefficient comparison, not a bounded-operator comparison:

$$
L_US(\tau)^{-1}=L_U+O(e^{-\gamma\tau}),\qquad
L_WS(\tau)^{-1}=L_W+O(e^{-\gamma\tau}).
\tag{26}
$$

After restoring the common \(u^{3/2}\) factor, (15) approaches the raw geometric projective rows in this coefficient sense. Their difference remains an unbounded linear observable on unrestricted \(L^2\), and (26) alone gives no operator-norm estimate between their cap projections.

There is also a classical mode-mixing issue if one tries to replace adapted rows by raw rows before pullback. In the absence of further invariant-block information,

$$
e^{-\nu_j\tau}L_U^{(j)}(S(\tau)-I)e^{A_*\tau}
=O\!\left(e^{(7/2-\nu_j-\gamma)\tau}\right)
\tag{27}
$$

is the available general bound. For an off-axis row \(\nu_j=5/2\), it allows axial contamination of order \(e^{(1-\gamma)\tau}\) in the normalized pullback. Small instantaneous coefficients therefore do not by themselves establish convergence of a raw off-axis row. Exact fixed-space characters can exclude that particular coupling, but their verification is separate from the present frame construction. The adapted identities (17) and (25) require no such exclusion.

The [actual geometric-row calculation](spectator-planar-geometric-row.md) supplies that additional character separation: each selected row is the unique leading row in its own invariant character block. Choose \(S\) to respect these characters by the averaging construction above. For the raw geometric row \(U_j^{\rm geom}(\tau)=u^{3/2}L_U^{(j)}z\), one then has

$$
r^{k_j}\bigl(U_j^{\rm geom}(\tau)\circ F(\tau,0)\bigr)
=u_0^{3/2}e^{-\nu_j\tau}
L_U^{(j)}S(\tau)e^{A_*\tau}S(0)^{-1}z_0
\longrightarrow U_{0,j}.
\tag{28}
$$

Indeed the principal exponential restricted to that character block has maximal real rate \(\nu_j\), so the error from \(S-I\) tends to zero after the displayed normalization. The companion calculation gives the sharper \(O(r^{1/2})\) rate directly. This identifies its three geometric row limits with the \(U_0\) in (24); the commuting \(W_0\) constructed here are therefore exact canonical conjugates of those limits. The identification is still a statement about finite-dimensional row coefficients, not an unrestricted operator-norm limit.

All statements concern the full bosonic quadratic Jacobi flow along the established coupled tail. A fixed ancillary Clifford fiber may be tensored throughout, but a position-dependent Clifford term and the nonlinear quartic propagation are not included in this metaplectic factorization. The frame does not select a quantum boundary condition or replace the inherited physical constraints and operator domain.
