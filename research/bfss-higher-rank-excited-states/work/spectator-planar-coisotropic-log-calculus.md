# Spectator planar coisotropic logarithmic calculus

Date: 2026-10-22. Batch: 077. Status: a uniform nonlinear coisotropic normal form and an exact fiber Fourier calculation for the actual full planar tail. New deductions await independent review. The unit [ENTRY](../ENTRY.md) was read fully. The accepted inputs are [whole-family coisotropy](spectator-planar-nonlinear-coisotropic.md), the [nonlinear projective block](spectator-planar-hyperbolic-block.md), and the [full one-way factorization](spectator-planar-one-way-flux.md). No earlier trajectory, Hessian, spectrum, or finite-propagation certificate is rerun.

The result below retains all forty-four tangential canonical pairs, the complete Clifford coefficient, and the inherited physical coefficient space. Its normal form is nonlinear and uniform in the radius. It does not compare the actual evolution with a quadratic evolution over an increasing time interval. The final endpoint conclusion still requires the actual side and source assembly: the logarithm has a critical, nonlocal fiber kernel, so a local symbol calculation cannot discard those terms.

## Radial section

Write \(r=|c|\), let \(z=(s,a,b)\in\mathbb R^{38}\), and retain \(\omega\in S^6\). On the outgoing zero-energy root, solve the radial covector as

$$
p_r=-k_0(r,z,p_z,\omega,\eta),\qquad k_0>0.
\tag{1}
$$

The section at a fixed \(r\) has forty-four tangential pairs. Normalize them by

$$
Z=\frac zr,\qquad \Xi=\frac{p_z}{r^2},
\qquad \widehat\eta=\frac{\eta}{r^3}.
\tag{2}
$$

Its symplectic form is exactly \(r^3\omega_0\), where

$$
\omega_0=dZ\wedge d\Xi+d\omega\wedge d\widehat\eta
\tag{3}
$$

is understood in the usual cotangent charts of \(S^6\). Quartic homogeneity makes both the normalized outgoing root and the normalized escape family independent of \(r\).

Let \(\mathscr E_\Sigma\) be the intersection of the physical escape family with the zero-energy outgoing section. The accepted characteristic distribution is tangent to the energy level. Reduction by the transverse Hamiltonian direction therefore makes \(\mathscr E_\Sigma\) a codimension-three coisotropic submanifold of this eighty-eight-dimensional section:

$$
\dim\mathscr E_\Sigma=85,\qquad
\dim(T\mathscr E_\Sigma)^{\omega_0}=3.
\tag{4}
$$

This reduction removes only the radial energy and clock pair. It does not remove any of the forty-four tangential pairs or impose a quantum sector.

Consequently a fixed normalized coisotropic chart, rather than a new arbitrary chart at each radius, can be used throughout the tail. Conjugating that chart by (2) gives a canonical chart on every physical radial section.

## Global fiber model

The construction can be made over the complete compact orientation orbit

$$
\mathcal N=SO(3)/D_3.
\tag{5}
$$

Here \(D_3\) is the finite stabilizer of the planar profile. The following bundle construction avoids differentiating a partition of the orientation orbit.

Choose an invariant complement to the characteristic distribution inside \(T\mathscr E_\Sigma\) along \(\mathcal N\), containing \(T\mathcal N\). Its restriction of \(\omega_0\) is nondegenerate. An invariant tubular construction gives an eighty-two-dimensional submanifold \(B\subset\mathscr E_\Sigma\), containing \(\mathcal N\), transverse to every nearby characteristic leaf. Its symplectic form is

$$
\omega_B=\omega_0|_B.
\tag{6}
$$

After decreasing the common neighborhood, a leafwise exponential map identifies \(\mathscr E_\Sigma\) with a disk bundle \(F\to B\) of rank three. This map is a diffeomorphism near the zero section by the inverse function theorem, uniformly near compact \(\mathcal N\). Characteristic integrability makes its fibers actual characteristic leaves. Since the closed form on \(\mathscr E_\Sigma\) annihilates those fibers, it is basic:

$$
\omega_0|_{\mathscr E_\Sigma}=\pi^*\omega_B.
\tag{7}
$$

The \(SO(3)\) slice at the planar orbit has the form

$$
B\simeq SO(3)\times_{D_3}W_B,
\tag{8}
$$

where \(W_B\) is a sufficiently small invariant slice of dimension seventy-nine. Choose an invariant connection on \(F\) and trivialize it radially over the contractible slice. This produces

$$
F\simeq SO(3)\times_{D_3}(W_B\times\mathbb R^3).
\tag{9}
$$

The transition functions in (9) are the constant matrices of the \(D_3\) representation on the three fast stable shear duals. They preserve the decomposition into the axial line and the off-axis plane. Choose its invariant Euclidean metric so that they are orthogonal and commute with

$$
C=\operatorname{diag}(5,4,4).
\tag{10}
$$

The \(SO(6)\) action is retained on the slice and the other variables. It is trivial on these three shear directions. All metrics, transversals, and radial trivializations can be chosen \(SO(3)\times SO(6)\)-equivariantly by averaging their auxiliary choices.

On the corresponding neighborhood in \(F\oplus F^*\), the two-form

$$
\omega_{\rm mod}=\pi^*\omega_B+\sum_{j=1}^3dx_j\wedge d\xi_j
\tag{11}
$$

is global: the fiber transitions are constant and orthogonal. Its zero-normal submanifold \(\{\xi=0\}\) has the same presymplectic form (7) as the actual coisotropic submanifold.

For completeness, the local symplectic identification can be obtained by relative Moser. Identify the normal bundle with the dual characteristic bundle through \(\omega_0\), choosing invariant normal complements so that the actual and model forms agree along the zero-normal submanifold. Their difference is closed and has a relative primitive obtained by integration in the normal \(\xi\) direction. The resulting Moser field vanishes on \(\{\xi=0\}\). Its flow exists on one common smaller neighborhood of compact \(\mathcal N\), and is equivariant because every construction entering the relative primitive is equivariant. It gives the desired symplectic identification

$$
\kappa:\quad
(\text{actual normalized section},\omega_0)
\longrightarrow
(F\oplus F^*,\omega_{\rm mod}),
\qquad
\kappa(\mathscr E_\Sigma)=\{\xi=0\}.
\tag{12}
$$

Thus the three fiber variables \(x,\xi\) are canonical, while the symplectic base \(B\) carries the remaining forty-one pairs. No global trivialization of the fiber bundle is asserted.

Base Darboux changes act only on \(B\). On overlaps the fiber change is a constant orthogonal \(D_3\) matrix, so the fiber operators \(|D_x|^2\) and every scalar function of them agree exactly. A metaplectic or Clifford lift can contribute constant unitary matrices and central signs; these also commute with the scalar fiber logarithm. Hence the logarithmic observable used below is global over the orientation orbit. There is no extra orientation face or term estimated merely by the first power of the distance from \(\mathcal N\).

## Conformal generator

Put

$$
\tau=\log(r/r_0),\qquad
\epsilon=\frac{h}{r^3}=\epsilon_0e^{-3\tau}.
\tag{13}
$$

The physical one-way flux equation, expressed in increasing \(r\), has principal generator \(r k_0\) in logarithmic time. The unitary configuration dilation \(z=rZ\) contributes the exact dilation term. Before applying \(\kappa\), the normalized scalar equation therefore has principal form

$$
i\partial_\tau v
=\epsilon^{-1}\operatorname{Op}_\epsilon^w(g)v,
\qquad
g=k_{\rm norm}-Z\cdot\Xi.
\tag{14}
$$

The symbol \(k_{\rm norm}\) is the full normalized radial root. The normalized classical field is

$$
V=H_g-3L,\qquad
L=\Xi\cdot\partial_\Xi+
\widehat\eta\cdot\partial_{\widehat\eta}.
\tag{15}
$$

In particular \(\mathcal L_V\omega_0=-3\omega_0\). The term \(-3L\) records \(\epsilon'=-3\epsilon\); dropping it would give the wrong leaf and unstable rates.

In the bundle model choose a base Liouville field \(L_B\) and put

$$
L_{\rm mod}=L_B+\xi\cdot\partial_\xi.
\tag{16}
$$

The exact symplectic identification can be chosen with compatible primitives. Equivalently, its difference of Liouville fields is Hamiltonian:

$$
\kappa_*L-L_{\rm mod}=H_s.
\tag{17}
$$

One can see the primitive compatibility directly by first removing the exact leafwise primitive on the disk bundle and then using relative Moser. There is also no real first-cohomology obstruction near (5), whose fundamental group is finite.

The actual transformed scalar generator is consequently

$$
g_\kappa=g\circ\kappa^{-1}-3s,
\qquad
\kappa_*V=H_{g_\kappa}-3L_{\rm mod}.
\tag{18}
$$

The same correction \(-3s\) is the principal contribution of the radial derivative of a quantized family \(T_\epsilon\) for \(\kappa\). It cannot be omitted by treating \(T_\epsilon\) as independent of \(\tau\).

Both the actual field and \(L_{\rm mod}\) preserve \(\{\xi=0\}\). Hamiltonian invariance now implies the exact identity

$$
g_\kappa(x,\beta,0)=g_0(\beta),
\tag{19}
$$

where \(\beta\in B\). Smooth division gives, without a Taylor truncation,

$$
g_\kappa=g_0(\beta)+\xi\cdot V_1(x,\beta,\xi).
\tag{20}
$$

At the planar orbit, the three normal unstable rates are \(2,1,1\). Equation (18) pairs them with the leaf rates \(-5,-4,-4\), because the conformal rate is \(-3\). Choose the canonical differential of (12) in those paired frames. Uniformly over the compact orbit,

$$
\partial_xV_1=-C+O(\eta)
\tag{21}
$$

on a fixed normalized neighborhood of width \(\eta\). All remaining variables are still present in \(V_1\). The error in (21) is a smooth nonlinear coefficient error on a fixed neighborhood, not a growing-time approximation along one trajectory.

## Full quantum coefficient

Quantize the fixed normalized canonical identification by a microlocally unitary family \(T_\epsilon\), using half-densities. On a fixed proper normalized neighborhood, the transformed generator has the form

$$
G(\tau)
=\epsilon^{-1}\operatorname{Op}_\epsilon^w(g_\kappa)
+\operatorname{Op}_\epsilon^w(b_1)
+\epsilon R_\epsilon+D_\zeta(\tau).
\tag{22}
$$

The matrix \(b_1\) is Hermitian on the entire Clifford and coefficient fiber. It includes the actual Clifford term, the scalar subprincipal term, and the contribution of the time-dependent quantization. All its fixed-order symbol derivatives are bounded on the common neighborhood. The remainder \(R_\epsilon\) is bounded there after proper localization, with the usual uniform symbol expansion. Nothing requires \(b_1\) to be scalar, to commute with itself at different points, or to vanish.

Indeed the physical Clifford term in the one-way root is \(hF/(\mu k_0)\). In logarithmic time its contribution after division by \(h\) is

$$
\frac{rF}{\mu k_0}
=\frac{F_{\rm norm}}{\mu k_{\rm norm}},
\tag{23}
$$

which is a smooth full matrix coefficient of order one. The accepted identity \(F=F_1(s)+F_r(b)\) is consistent with its vanishing at the pure planar profile, but that vanishing is not needed to drop any matrix term.

For the actual real spectral shift \(\zeta h^{4/3}\), on a fixed compact set of \(\zeta\),

$$
\|D_\zeta(\tau)\|
+\text{its fixed-order proper symbol bounds}
\le C_\zeta\frac{h^{1/3}}r.
\tag{24}
$$

This follows from \(k_\zeta-k_0=O(h^{4/3}r^{-2})\) and the factor \(r/h\) in the logarithmic generator. It is integrable in \(\tau\) at fixed \(h,r_0>0\). The \(\epsilon R_\epsilon\) term is integrable as well.

Any base quantization connection in (16) acts only on the remaining factor and commutes with a scalar function of \(D_x\). The constant fiber transition matrices discussed after (12) introduce no additional derivative. Thus (22) is compatible with the global fiber logarithm.

These statements concern the actual operator on its proper neighborhood and finite radial intervals. Smooth Hermitian extensions used to perform a Fourier calculation outside that neighborhood are auxiliary symbol extensions. They do not prescribe a self-adjoint realization of the physical operator at infinity. Actual cutoff and source terms remain to be included when the calculation is inserted into a physical current.

## Exact Fourier commutator

Set

$$
a_\delta(p)=\log(1+|p|^2/\delta^2),\qquad \delta\ge1.
\tag{25}
$$

For every \(p,k\in\mathbb R^3\),

$$
|a_\delta(p+k/2)-a_\delta(p-k/2)|
\le\frac{2|k|}{\delta},
\tag{26}
$$

$$
|p|\,|a_\delta(p+k/2)-a_\delta(p-k/2)|
\le C|k|\left(1+\frac{|k|}{\delta}\right).
\tag{27}
$$

To prove these, integrate the gradient along the segment between the two arguments and use

$$
|\nabla a_\delta(q)|=\frac{2|q|}{\delta^2+|q|^2},
\qquad |p|\le |q|+|k|/2.
$$

These bounds apply at the scale \(\xi=\epsilon p\) without differentiating a critical symbol in an ordinary \(\epsilon\)-symbol expansion.

Take the Fourier transform only in the three leaf coordinates. In Weyl quantization the leaf Fourier kernel of
\(\epsilon^{-1}\operatorname{Op}_\epsilon^w(W\cdot\xi)\)
has the coefficient

$$
\widehat W\bigl(k,\beta,\epsilon(p-k/2)\bigr)
\cdot(p-k/2),
\tag{28}
$$

with the remaining variables quantized as operators on their complete Hilbert factor. Commutation with \(a_\delta(D_x)\) multiplies this exact kernel by
\(a_\delta(p)-a_\delta(p-k)\).
The operator-valued Schur bound and (27) give

$$
\left\|
\frac ih\left[
h\epsilon^{-1}\operatorname{Op}_\epsilon^w(W\cdot\xi),
a_\delta(D_x)
\right]\right\|
\le C\left(\mathcal M_1(W)+\delta^{-1}\mathcal M_2(W)\right),
\tag{29}
$$

where

$$
\mathcal M_j(W)
=\int |k|^j\sup_p
\left\|\widehat W
\bigl(k,\beta,\epsilon p\bigr)^w_{\epsilon,B}\right\|\,dk.
\tag{30}
$$

Equivalently, the left side of (29) is the norm of
\(i[\epsilon^{-1}\operatorname{Op}_\epsilon^w(W\cdot\xi),a_\delta(D_x)]\).
The displayed \(h\) only makes the physical commutator normalization explicit.

Similarly, an order-one matrix coefficient obeys

$$
\left\|i[\operatorname{Op}_\epsilon^w(b),a_\delta(D_x)]\right\|
\le C\delta^{-1}\mathcal M_1(b).
\tag{31}
$$

No diagonalization of the matrix coefficient is used. Coefficients independent of \(x\), including ones depending on \(\xi\), commute with \(a_\delta(D_x)\) exactly.

Here is the useful extension estimate. In (20) subtract \(V_1(0,\beta,\xi)\), which is independent of \(x\), and the linear ray term \(-Cx\). The remaining coefficient \(W\) satisfies

$$
W=O(\eta|x|),\qquad \partial_xW=O(\eta)
\tag{32}
$$

on the full block of width \(\eta\). Extend it with a smooth \(x\)-cutoff at that same width. Scaling \(x=\eta X\) gives

$$
\mathcal M_1(W)\le C\eta+\epsilon C_\eta,\qquad
\mathcal M_2(W)\le C+\epsilon C_\eta.
\tag{33}
$$

For \(b_1-b_1(0,\beta,\xi)=O(|x|)\), the analogous bound is

$$
\mathcal M_1\bigl(b_1-b_1(0,\beta,\xi)\bigr)
\le C+\epsilon C_\eta.
\tag{34}
$$

The constants \(C_\eta\) may depend on fixed proper base and phase cutoffs. To obtain the displayed leading constants, partial quantization on \(B\) may be compared with anti-Wick quantization: its norm is bounded by the supremum matrix norm, with an \(O(\epsilon)\) remainder controlled by finitely many symbol derivatives. Integrating those derivative bounds in the leaf Fourier variable proves (33)–(34). All cutoff widths are fixed before \(\epsilon\to0\).

Equations (29)–(34) show that the entire nonlinear principal perturbation contributes

$$
C\eta+C/\delta+\epsilon C_\eta,
\tag{35}
$$

and the complete matrix and scalar subprincipal contribution contributes
\(C/\delta+\epsilon C_\eta\).
In particular the constants do not depend on a subsequently chosen smaller inner leaf cap.

## Bounded logarithmic current

Choose a fixed upper normalized momentum scale \(a>0\), and start sufficiently late that \(\lambda=a/\epsilon>\delta\). Define

$$
\lambda(\tau)=\frac a\epsilon,\qquad
L(\tau)=2\log\frac{\lambda(\tau)}\delta,
\tag{36}
$$

$$
B_\tau=a_\delta(D_x)-a_{\lambda(\tau)}(D_x),
\qquad A_\tau=\frac{B_\tau}{L(\tau)}.
\tag{37}
$$

Then

$$
0\le B_\tau\le L(\tau)I,\qquad
0\le A_\tau\le I,\qquad L'(\tau)=6.
\tag{38}
$$

For the exact ray leaf generator

$$
G_{\rm ray}
=-\frac12\sum_{j=1}^3 C_j(x_jD_{x_j}+D_{x_j}x_j),
\qquad (C_1,C_2,C_3)=(5,4,4),
\tag{39}
$$

direct Fourier calculation gives

$$
\begin{aligned}
\partial_\tau B_\tau+i[G_{\rm ray},B_\tau]
={}&2\sum_j C_j\frac{D_{x_j}^2}{\delta^2+|D_x|^2}\\
&-2\sum_j(C_j-3)
\frac{D_{x_j}^2}{\lambda^2+|D_x|^2}.
\end{aligned}
\tag{40}
$$

The \(3\) in the second line comes from \(\lambda'=3\lambda\). It is the same conformal correction as in (15)–(18).

Let

$$
M_\delta=\frac{\delta^2}{\delta^2+|D_x|^2},
\qquad
N_\lambda=\frac{|D_x|^2}{\lambda^2+|D_x|^2}
=\frac{\epsilon^2|D_x|^2}{a^2+\epsilon^2|D_x|^2}.
\tag{41}
$$

Using (38), (40), and the exact Fourier perturbation bounds proves the following local form estimate for the extended proper generator:

$$
\boxed{
\begin{aligned}
\langle v,(\partial_\tau A_\tau+i[G,A_\tau])v\rangle
\ge{}&
\frac{2-C\eta-C/\delta}{L(\tau)}\|v\|^2\\
&-\frac8{L(\tau)}\langle v,M_\delta v\rangle
-\frac4{L(\tau)}\langle v,N_\lambda v\rangle\\
&-C_\eta\left(\epsilon+\frac{h^{1/3}}r\right)\|v\|^2.
\end{aligned}}
\tag{42}
$$

The calculation starts on a smooth proper core. All operators in its commutator form are bounded after the indicated symbol extensions and regularization, so the form extends on each finite interval. The error from a merely bounded \(\epsilon R_\epsilon\) is at most \(2\epsilon\|R_\epsilon\|\), because \(\|A_\tau\|\le1\). Thus its estimate requires no critical-scale pseudolocality.

The positive constant \(2=2\min(2,1,1)\) in (42) is the actual unstable margin. It is what remains after the leaf contraction contribution \(8\) pays the normalization derivative \(6\).

The upper regularizer \(N_\lambda\) is an ordinary smooth function of normalized momentum at the fixed scale \(a\). On a smaller fixed normalized momentum aperture it costs \(O(\eta^2/a^2)\), together with its proper cutoff errors. It is kept explicit in (42) so that one does not impose incompatible exact compact position and momentum supports.

## Nested cap and remaining assembly

The local algebra permits the following order of choices:

$$
\eta\ \text{small},\qquad
\delta\ \text{large with }\delta\eta\gg1,\qquad
b\ \text{small with }\delta b\ll1.
\tag{43}
$$

The canonical chart and coefficient extensions use the wide width \(\eta\), not the inner width \(b\). Therefore (33)–(35) do not deteriorate when \(b\) decreases.

For a vector supported in the three-dimensional leaf ball \(|x|\le b\), the exact kernel

$$
M_\delta(x,y)
=\frac{\delta^2e^{-\delta|x-y|}}{4\pi|x-y|}
\tag{44}
$$

and Schur's test give

$$
\langle v,M_\delta v\rangle
\le2\delta^2b^2\|v\|^2.
\tag{45}
$$

The same inequality holds with the identity on all remaining variables and on the full matrix fiber. No finite occupation cutoff or unentangled input is required.

The inner cap in (45) and a wide side at distance comparable with \(\eta\) have different roles. The former supplies uncertainty; the latter separates the actual face from the critical Fourier kernel. Inserting (42) into the actual physical aperture still requires an estimate for every commutator with those caps, the localized physical source, and the actual incoming and outgoing ports. A term of size \(O(L^{-1})\) cannot simply be called integrable.

The scalar log is global over (5), so this remaining task has no artificial orientation face. Its fiber nonlocality is real, however. It must be treated by the exact off-diagonal Fourier kernel and, where used, an independently proved integrable observation of the annulus between the inner and wide caps. Ordinary \(\epsilon\)-pseudolocality does not apply to the lower regularizer \(\delta\epsilon\).

Accordingly (42) is a uniform actual nonlinear current calculation, not by itself a proof that an endpoint trace vanishes. It replaces the previous finite-\(R\) quadratic comparison at the generator level and isolates the complete cap, source, and side estimate still needed for that conclusion. Those actual terms must remain in the maximal- or minimal-domain argument until their own bounds have been established.
