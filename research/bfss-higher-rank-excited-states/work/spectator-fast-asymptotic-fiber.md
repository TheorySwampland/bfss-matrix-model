# Spectator fast asymptotic fiber

Date: 2026-10-20. Batch: 062. Status: exact nonlinear fast stable and unstable fibers inside the invariant spin-three zero section, their parity and symplectic geometry, and a distinct obstruction to inferring a smooth retained-center graph; new results await independent review. The unit [ENTRY](../ENTRY.md) was read fully. Inputs are the [separate scalar parity](spectator-hyperbolic-nonlinear-extension.md#exact-fixed-factor), [occupied Jacobi bound](spectator-full-polarization-quantum-tube.md#occupied-jacobi-transport), [open occupied region and smooth splitting](spectator-open-occupied-region.md), and [occupied characteristic geometry](spectator-occupied-characteristic-geometry.md). No previous certificate, coefficient computation, or validation is rerun.

## Exact restriction and result

Separate \(c\)-parity and the diagonal kinetic form make

$$
\mathcal C=\{c=p_c=0\}
\tag{1}
$$

an exact symplectic invariant submanifold of the complete scalar normal flow. Its phase dimension is \(76\). Its occupied zero section is

$$
\Sigma_0=\{b=p_b=0\}\cap\mathcal C
\cong T^*(\mathbb R_s^5\times\mathbb R_w^3),
\qquad \dim\Sigma_0=16.
\tag{2}
$$

Use the invariant open occupied region \(\mathcal U\subset\Sigma_0\) from the companion note. On it the full perpendicular bundle has smooth intrinsic ranks \(18+24+18\), with normalized fast and middle rates

$$
a_+=\frac{1201}{240000},\qquad
a_0=\frac{1199}{240000},\qquad
\Omega(m)=\sqrt\kappa\left(\frac{4H_s(m)}{3\kappa}\right)^{1/4}.
\tag{3}
$$

Physical rates are multiplied by \(\Omega(m)\). The entire occupied Jacobi flow has locally subexponential growth in both directions. This includes all sixteen occupied directions and does not use a spin-three estimate.

There are smooth local disk bundles

$$
\iota^s:\mathcal E^s(\delta)\longrightarrow\mathcal C,
\qquad
\iota^u:\mathcal E^u(\delta)\longrightarrow\mathcal C,
\tag{4}
$$

over \(\mathcal U\), with a positive fiber radius chosen locally in the base. They fix the zero section and are tangent there to the corresponding eighteen-dimensional fast bundle. Their points satisfy

$$
\begin{aligned}
|\Phi_t(\iota^s(m,v))-\phi_t(m)|
&\le C e^{-\beta t}|v|,\qquad t\ge0,\\
|\Phi_{-t}(\iota^u(m,v))-\phi_{-t}(m)|
&\le C e^{-\beta t}|v|,\qquad t\ge0.
\end{aligned}
\tag{5}
$$

Here \(\Phi_t\) is the actual full scalar flow, \(\phi_t\) its restriction to \(\Sigma_0\), and the constants and physical rate \(\beta\) are local in the occupied base. They may be chosen uniformly on a sufficiently narrow compact energy band, with

$$
a_0\Omega_+<\beta<a_+\Omega_-.
\tag{6}
$$

A wide amplitude band is covered by such neighborhoods; one must not replace (6) by a comparison of its global extreme rates without checking it. Equivalently, the construction at each reference orbit uses its conserved normalization \(\tau=\Omega(m)t\).

The asymptotic projections \(\pi^s,\pi^u\) send \(\iota^{s,u}(m,v)\) to \(m\). Their fibers form smooth foliations of the respective \(34\)-dimensional local images. They intertwine the actual flows wherever the local images are defined. These are exact incoming and outgoing sets inside (1), not a foliation of a full ninety-dimensional neighborhood.

The full spin-three block has not been classified. Setting \(c=p_c=0\) in (1) is essential to this theorem. This classical invariant restriction is not a quantum reducing subspace.

## Half-line construction

In \(\mathcal C\), the full variational splitting along an occupied orbit is

$$
T\mathcal C|_{\mathcal U}
=\mathcal E^s_{18}\oplus
\bigl(T\Sigma_0^{16}\oplus\mathcal E_b^0{}^{24}\bigr)
\oplus\mathcal E^u_{18}.
\tag{7}
$$

The middle space in parentheses has dimension forty. On a sufficiently small invariant occupied neighborhood choose physical rates

$$
a_0\Omega_+<\gamma<\beta<\alpha<a_+\Omega_-.
\tag{8}
$$

The occupied bound and perpendicular splitting imply, for \(t\ge s\),

$$
\|\Psi_s(t,s)\|\le C e^{-\alpha(t-s)},\qquad
\|\Psi_{cu}(s,t)\|\le C e^{\gamma(t-s)}.
\tag{9}
$$

The second inequality includes the backward contracting unstable block and the backward middle block. Let \(m(t)=\phi_t(m)\). In the original affine phase coordinates of \(\mathcal C\), write

$$
x(t)=m(t)+\xi(t),\qquad
\xi'=A_m(t)\xi+N_m(t,\xi),
\qquad N_m(t,\xi)=O(|\xi|^2).
\tag{10}
$$

The nonlinear bound is uniform along the reference orbits in a compact occupied energy window. With the smooth moving projections understood, the stable equation is

$$
\begin{aligned}
\xi(t)={}&\Psi_s(t,0)v
+\int_0^t\Psi_s(t,s)N_m(s,\xi(s))\,ds\\
&-\int_t^\infty\Psi_{cu}(t,s)N_m(s,\xi(s))\,ds.
\end{aligned}
\tag{11}
$$

Use the norm \(\|\xi\|_\beta=\sup_{t\ge0}e^{\beta t}|\xi(t)|\). On a small ball, the nonlinear integral has Lipschitz norm at most

$$
C\delta\left((\alpha-\beta)^{-1}+(\beta-\gamma)^{-1}\right).
\tag{12}
$$

Choose \(\delta\) so this is less than one half and then take \(v\) sufficiently small. The contraction gives a unique solution of (11). It stays in the original small tube for all positive time, so it solves the actual scalar equation, without modifying its dynamics outside that tube. Set
\(\iota^s(m,v)=m+\xi(0)\). The stable projection of \(\xi(0)\) is exactly \(v\). Reversing time gives \(\iota^u\).

Smoothness here does not require a retained-center manifold. For each finite derivative order, the reference occupied transport has arbitrarily small local exponential growth, by the singularity-safe compact-invariant-level argument in the open-region note. The smooth restricted perpendicular transport has the same separated rates after allowing arbitrarily small exponent losses and polynomial derivative factors. Choose those losses smaller than the strict margins in (8). Differentiating the kernels in (11) therefore gives bounded operators in the same weighted space. Derivatives of \(N_m\) in the base retain its quadratic vanishing in \(\xi\); derivatives in \(\xi\) contain products of exponentially decaying variations. The implicit-function theorem applied to the contraction proves each finite differentiability order.

For a higher order the base neighborhood can shrink, while the graph already defined by (11) is unchanged by uniqueness. This proves smoothness at every occupied point, including circular and radial loci; no uniform polynomial estimate across a degenerating action-angle chart is asserted. On a fixed compact saturated torus, the base flow is isometric and the same argument uses polynomial factors directly.

The construction is independent of the chosen intermediate decay rate in the gap. Indeed the quadratic remainder in (10) improves a decaying solution's rate up to every rate strictly below the fast bound, by substitution in (11). Solutions obtained in overlapping rate intervals coincide. This also glues the narrow energy neighborhoods.

An asymptotic phase is unique. Two occupied reference solutions exponentially close for all positive time must have the same initial point: the backward occupied derivative grows more slowly than that exponential on a suitable invariant neighborhood. Applying the backward occupied flow and letting time tend to infinity proves equality. Thus (4) gives embedded local disk bundles and genuine asymptotic projections, rather than different parametrizations of intersecting leaves.

## Parity and conserved quantity

The involution

$$
\mathscr R_b:(s,a,b,p_s,p_a,p_b)
\longmapsto(s,a,-b,p_s,p_a,-p_b)
\tag{13}
$$

commutes with the restricted scalar flow and fixes \(\Sigma_0\). It acts by \(v\mapsto-v\) on each selected fast fiber. Uniqueness in (11) therefore gives

$$
\iota^{s,u}(m,-v)=\mathscr R_b\iota^{s,u}(m,v).
\tag{14}
$$

In the original occupied and perpendicular phase coordinates, this yields the actual graph orders

$$
\boxed{\qquad
\bigl(\iota^{s,u}(m,v)\bigr)_{sa}=m+O(|v|^2),\qquad
\bigl(\iota^{s,u}(m,v)\bigr)_b=v+O(|v|^3),\qquad
c=p_c=0.
\qquad}
\tag{15}
$$

The second remainder lies in the complementary perpendicular projection when the fast initial projection is used as the parameter. The occupied correction is even and the perpendicular correction odd. These are nonlinear statements about the exact fibers, not just formal jets.

Their first occupied bending is also constructively determined. If \(N_{sa,2}\) denotes the quadratic occupied component of (10), the stable quadratic graph coefficient is the convergent integral

$$
F^s_{sa,2}(m)[v,v]
=-\int_0^\infty
\Psi_{sa}(0,t)\,
N_{sa,2}\bigl(m(t);\Psi_s(t,0)v,\Psi_s(t,0)v\bigr)\,dt.
\tag{16}
$$

The occupied inverse has slow growth and the two fast factors decay. No spin-three homological inversion occurs.

Every conserved smooth quantity has the same value at a point of a fiber and its occupied asymptotic phase, by (5) and continuity on the bounded forward or backward orbit. In particular,

$$
p\circ\iota^{s,u}=p|_{\mathcal U},\qquad
J\circ\iota^{s,u}=J|_{\mathcal U}.
\tag{17}
$$

This applies to the complete conserved scalar physical moment map. All fibers over a zero-charge, zero-energy occupied base are actual zero-charge, zero-energy trajectories. Equivariance of the fibers under the inherited compact symmetries follows from the same uniqueness argument.

## Pulled-back symplectic form

Let \(\omega_{\mathcal C}\) be the restricted actual symplectic form and \(\omega_0\) its occupied restriction. Then

$$
\boxed{\qquad
\omega_{\mathcal C}|_{W^s(\mathcal U)}=(\pi^s)^*\omega_0,
\qquad
\omega_{\mathcal C}|_{W^u(\mathcal U)}=(\pi^u)^*\omega_0.
\qquad}
\tag{18}
$$

Equivalently, on the disk-bundle parameter space, \((\iota^{s,u})^*\omega_{\mathcal C}=\operatorname{pr}^*\omega_0\), where \(\operatorname{pr}(m,v)=m\). To prove (18), apply symplectic invariance at time \(t\) to two tangent vectors of the stable image. Their evolved vectors differ from the corresponding occupied tangent vectors by exponentially decaying terms, with the differentiated bounds established above. Occupied tangent growth is subexponential and can be chosen smaller than the decay margin. All cross terms tend to zero. The remaining occupied symplectic pairing is constant in time. The unstable argument uses negative time.

Thus the kernel of the form on either \(34\)-dimensional image over \(\mathcal U\) is exactly its eighteen-dimensional fast-fiber tangent distribution. More generally, for any invariant occupied submanifold \(A\subset\mathcal U\), define the local image \(W^{s,u}(A)=(\pi^{s,u})^{-1}(A)\). Then

$$
\dim W^{s,u}(A)=\dim A+18,\qquad
\operatorname{rank}\omega|_{W^{s,u}(A)}
=\operatorname{rank}\omega|_A.
\tag{19}
$$

The companion occupied geometry supplies the following applications.

| Occupied base \(A\) | Dimension of \(W^{s,u}(A)\) | Symplectic-form rank | Kernel dimension |
| --- | --- | --- | --- |
| Open \(\mathcal U\subset\Sigma_0\) | \(34\) | \(16\) | \(18\) |
| Physical characteristic \(Z=\{J=0,\ H_s-H_a=0\}\) | \(30\) | \(8\) | \(22\) |
| Fixed compact isotropic \(K\), \(\dim K=m\) | \(m+18\) | \(0\) | \(m+18\) |
| Dilation band of \(K\) | \(m+19\) | \(2\) | \(m+17\) |

The second row uses the actual smooth twelve-dimensional coisotropic \(Z\) in the occupied space. The last row uses its actual rank-two dilation-band form. These lifted images are not asserted coisotropic in the entire seventy-six- or ninety-dimensional space. In particular, their existence does not fill the retained twenty-four perpendicular middle directions.

## Retained-center obstruction

Even inside \(c=p_c=0\), the accepted fast/middle rate separation alone does not supply a smooth invariant graph eliminating the selected pairs while retaining all middle data. A new elementary model isolates this issue without an unknown spin-three rate.

Take canonical vector pairs \((U_\alpha,S_\alpha)\), \(1\le\alpha\le3\), and \((Z_r,W_r)\), \(1\le r\le2\), all with vectors in \(\mathbb R^6\), over a compact angle torus. Put

$$
H_*=\omega\cdot I
+\lambda\sum_{\alpha=1}^3U_\alpha\cdot S_\alpha
+\mu\sum_{r=1}^2Z_r\cdot W_r
+g(S_1\cdot Z_1)|Z_1|^2,
\qquad
\lambda=a_+,\quad \mu=\lambda/3,\quad g\ne0.
\tag{20}
$$

This Hamiltonian is invariant under simultaneous \(\mathrm{SO}(6)\) rotation and total perpendicular parity. Its selected block has exactly eighteen hyperbolic pairs of rates \(\pm a_+\); its twenty-four middle directions obey the accepted envelope because \(\mu<a_0\).

Suppose a \(C^3\) invariant graph \(U=f(\theta,w),S=g_0(\theta,w)\), with \(f,g_0=O(|w|^2)\), eliminated the selected block while retaining \(w=(I,Z,W)\). The equations include

$$
U_1'=\lambda U_1+gZ_1|Z_1|^2,\qquad
Z_1'=\mu Z_1,
$$

and the nonlinear correction to \(W_1'\) is quadratic in \(Z_1\) and linear in \(S_1\). On the graph it begins in degree four, so its contribution to the cubic graph equation is absent. The cubic coefficient of \(f_1\) must satisfy

$$
\left(\omega\cdot\partial_\theta
+\mu\sum_r(Z_r\cdot\partial_{Z_r}-W_r\cdot\partial_{W_r})
-\lambda\right)f_{1,3}
=gZ_1|Z_1|^2.
\tag{21}
$$

Because \(3\mu=\lambda\), the coefficient of any component \(Z_{1j}^3\) requires
\(\omega\cdot\partial_\theta A=g e_j\). Integration over the angle torus is impossible. Thus no such \(C^3\) graph exists in this model.

This is a counterexample to an inference from the rate and symmetry information, not an assertion about the actual BFSS quartic coefficient. It complements the earlier [spin-three graph obstruction](recurrent-torus-persistent-escape.md#a-symmetry-compatible-graph-obstruction): classifying or otherwise controlling the actual middle dynamics is still necessary for a smooth retained-center manifold. The finite-regularity role of domination is also discussed in [Eldering's primary treatment, §1.2.1](https://www.jaapeldering.nl/files/NHIM-noncompact-book.pdf).

The exact fast fibers proved here require no such graph. Their complementary initial data are chosen by the convergent half-line condition (11); arbitrary middle or spin-three initial data are not retained. They therefore give new scalar incoming and outgoing geometry while leaving the full normal quantum spectrum and whole-neighborhood persistence question open.
