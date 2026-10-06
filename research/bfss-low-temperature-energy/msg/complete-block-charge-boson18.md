# Complete block boson charge

This note addresses the bosonic part of the [charge task](complete-block-charge-task18.md) on the actual domain of the [complete-block axial theorem](../work/complete-block-axial-heat.md). The [entry](../ENTRY.md), [problem](../input/problem.md), and all three prior charge sources were read in full. The [prior comparison](complete-block-charge-prior18.md) records the distinction from those results.

The main result is a capped, joint residual-invariant counterexample to extracting an unbounded slow representation penalty from the retained fast operator alone, uniformly in the axial spread. It retains every fermion and lies in the actual physical compact core. A second result identifies the slow derivative connection created by an equivariant oscillator squeeze and rules out discarding its mixed term by a direct form comparison with slow coefficient one and only a scalar or occupation error. Neither result disproves a joint slow-fast heat estimate or a statement about the complete physical Hamiltonian.

## Actual comparison space

Use the block partition, base, cap, and physical isometry of the complete-block theorem:

\[
\begin{gathered}
H=S\!\left(\prod_aU(n_a)\right),\qquad
d_s=\sum_an_a^2-1,\qquad d_f=N^2-\sum_an_a^2,\\
\mathcal B=\left\{B:\Omega_{ab}=R_{B_1^b}-L_{B_1^a}>rI,
\quad\sum_{\mu=2}^9B_\mu^2<L^2I\right\},\qquad
\mathcal C_\tau=\left\{Y:\sum_{\mu=2}^9Y_\mu^2<\tau^2I\right\}.
\end{gathered}
\tag{1}
\]

All nine slow block matrices have only their common total trace removed. In particular all relative block-center coordinates and their fermions remain. The actual physical singlet core is isometric, after multiplication by the harmonic partial Vandermonde, to the residual-equivariant compact smooth core in
\(L^2(\mathcal B\times\mathcal C_\tau;\mathcal F_s\otimes\mathcal F_f)\). Its separate slow and fast actions are denoted by \(U_s(h)\) and \(U_f(h)\); residual equivariance means invariance under their product.

The actual retained fast operator is

\[
\begin{split}
h_B&=H_b^{\rm D}(B_1)+F_f(B_1+B_\perp),\\
H_b^{\rm D}(B_1)
&=-\frac{\Delta_Y^{\rm D}}{2N}
+\frac N2\sum_{\mu=2}^9\|\Omega Y_\mu\|_{\rm HS}^2,\qquad
E_0(B_1)=4\operatorname{Tr}_{\mathfrak f}\Omega.
\end{split}
\tag{2}
\]

There are \(8d_f\) real oscillator coordinates and \(8d_f\) complex fast fermion modes. The ordered axial polarization has an \(H\)-invariant balanced sea \(\Omega_F\), with

\[
F_f(B_1)\Omega_F=-E_0(B_1)\Omega_F,\qquad
\langle\Omega_F,F_f(B_\perp)\Omega_F\rangle=0.
\tag{3}
\]

The first assertion and invariance are proved with the complete mode count in the [fermion source](complete-block-charge-fermion18.md). For the second, the sea covariance commutes with \(\Gamma^1\), whereas each \(\Gamma^\mu\), \(\mu\ge2\), reverses its eigenspaces. Thus every transverse one-particle trace vanishes, including for noncommuting transverse block matrices. The use of this one state does not truncate the fermion module.

## Capped physical section

Fix \(N=3\), the partition \(2+1\), and arbitrary \(r,L,\tau>0\). Then \(d_f=4\), with 32 real fast bosons and 32 complex fast fermions. Write

\[
\Omega=B_1^3I_2-B_1^{(2)}>0,\qquad
B_1^3=\tfrac13\operatorname{Tr}\Omega,\qquad
B_1^{(2)}=\tfrac13(\operatorname{Tr}\Omega)I_2-\Omega.
\tag{4}
\]

This parameterizes the complete traceless axial slow space by a positive Hermitian two-by-two matrix, including its relative center. Let its eigenvalues be \(\omega_+>\omega_-\), and put \(\rho=\omega_+/\omega_-\). For each sufficiently large \(\kappa\), choose a real normalized \(H\)-invariant smooth slow function \(f_\kappa\) with compact support satisfying

\[
\omega_-\ge\frac{3r}{2},\qquad
\frac\kappa2\le\rho\le2\kappa,\qquad
\sum_{\mu=2}^9B_\mu^2<L^2I.
\tag{5}
\]

Such a function exists on a positive-volume open set: choose spectral bumps near \((\omega_+,\omega_-)=(2\kappa r,2r)\), and an invariant radial bump in all eight transverse slow matrices strictly inside their Gram cap. The axial support has finite radius \(M_\kappa\). No uniform bound on that radius is imposed or claimed.

In each transverse direction use physical complex coordinates

\[
Y_\mu=\frac1{\sqrt2}
\begin{pmatrix}0&z_\mu\\z_\mu^*&0\end{pmatrix},\qquad
z_\mu\in\mathbb C^2,\qquad
|Y|_{\rm HS}^2=\sum_{\mu=2}^9|z_\mu|^2.
\tag{6}
\]

The normalized unrestricted boson vacuum is the product of eight copies of

\[
\phi_\Omega(z)
=\left(\frac{N^2\det_{\mathbb C}\Omega}{\pi^2}\right)^{1/2}
\exp\!\left(-\frac N2z^*\Omega z\right),
\qquad
\Phi_B(Y)=\prod_{\mu=2}^9\phi_\Omega(z_\mu).
\tag{7}
\]

The positive choice is exactly covariant: \(\Phi_{hB}=U_b(h)\Phi_B\). Its real coordinate variances in an eigenbasis are \((2N\omega_\pm)^{-1}\).

Choose a fixed smooth function \(\zeta\) with \(0\le\zeta\le1\), equal to one on \([0,1/4]\) and zero on \([1,\infty)\), and set

\[
\chi_\tau(Y)=\zeta(4|Y|_{\rm HS}^2/\tau^2),\qquad
|\nabla\chi_\tau|\le C_\chi/\tau,\qquad
b_B=\|\chi_\tau\Phi_B\|^2,\qquad
v_B=b_B^{-1/2}\chi_\tau\Phi_B.
\tag{8}
\]

The cutoff is one for \(|Y|\le\tau/4\), vanishes for \(|Y|\ge\tau/2\), and is invariant under the full residual group. Its support is strictly inside the actual Gram cap. An explicit smooth choice follows from \(\theta(t)=e^{-1/t}\) for \(t>0\), zero otherwise, by
\(\zeta(s)=\theta(1-s)/[\theta(1-s)+\theta(s-1/4)]\).

The common lower frequency gives the uniform normalization bound

\[
b_B\ge\delta:=
\Pr\!\left\{\chi_{32}^2\le\frac{Nr\tau^2}{8}\right\}
=\Pr\!\left\{\chi_{32}^2\le\frac{3r\tau^2}{8}\right\}>0.
\tag{9}
\]

Indeed one may couple the real Gaussian coordinates to independent standard normals so that \(|Y|^2\le\chi_{32}^2/(2Nr)\). This estimate remains uniform in \(\kappa\), however anisotropic \(\Omega\) becomes.

Choose an invariant vector \(\Omega_s\) in the complete slow Clifford module, for example the exterior-algebra vacuum in its eight-complex-adjoint realization. Define the normalized joint section

\[
u_\kappa(B,Y)=f_\kappa(B)v_B(Y)\otimes\Omega_s\otimes\Omega_F,
\qquad \|u_\kappa\|=1.
\tag{10}
\]

It is smooth, compactly supported in the actual base and fast cap, and invariant under the product residual action. Consequently the inverse physical isometry reconstructs an actual \(SU(3)\)-singlet compact-core state on the complete-block physical domain. This uses an open set of every slow coordinate, not just an orbit of fixed eigenvalues.

The exact oscillator ground-state identity, followed by (3), proves

\[
\begin{split}
\langle u_\kappa,h_Bu_\kappa\rangle
&=\int |f_\kappa(B)|^2
\frac{\int|\nabla\chi_\tau|^2|\Phi_B|^2\,dY}{2Nb_B}\,dB\\
&\le\frac{C_\chi^2}{2N\tau^2\delta}
=\frac{C_\chi^2}{6\tau^2\delta}.
\end{split}
\tag{11}
\]

Thus the expectation of the actual retained fast family is bounded independently of the axial spread. A retained fast mass would add at most \(Nm^2\tau^2/8\), also uniform in \(\kappa\). The complete slow kinetic and regulator energies are finite for each section, but no uniform bound on them is asserted.

## Escaping representation charge

Restrict to the \(SU(2)\) factor acting on the first block. For a diagonal \(\Omega\) and \(g\in SU(2)\), Gaussian integration gives

\[
\begin{split}
\langle\Phi_B,U_b(g)\Phi_B\rangle
&=\left[1+a_\rho|g_{12}|^2\right]^{-8},\\
a_\rho&=\frac{(\rho-1)^2}{4\rho}.
\end{split}
\tag{12}
\]

For one complex species, the ratio is
\(\det\Omega/\det[(\Omega+g\Omega g^*)/2]\); eight species give the exponent in (12). Positivity of both Gaussians and \(0\le\chi_\tau\le1\) imply

\[
0\le\langle v_B,U_b(g)v_B\rangle
\le\delta^{-1}\left[1+a_\rho|g_{12}|^2\right]^{-8}.
\tag{13}
\]

Haar measure on \(SU(2)\) is normalized to one, and \(t=|g_{12}|^2\) is uniform on \([0,1]\). Thus

\[
\int_{SU(2)}\left[1+a|g_{12}|^2\right]^{-8}dg
=\frac{1-(1+a)^{-7}}{7a}\le\frac1{7a}.
\tag{14}
\]

Let \(p_j(B)\) be the squared norm of the spin-\(j\) isotypic projection of \(v_B\). Only integer spins occur: \(-I_2\) reverses every fast vector and fixes the even Gaussian and cutoff. The central \(U(1)\) character is also zero because the Gaussian and cutoff are invariant under their common complex phase. The character-projector formula and \(|\chi_j(g)|\le2j+1\) give

\[
p_j(B)\le\frac{(2j+1)^2}{7\delta a_\rho},\qquad
\sum_{j=0}^Jp_j(B)
\le\frac{128(J+1)^3}{7\delta\kappa}.
\tag{15}
\]

For the second bound use \(\rho\ge\kappa/2\ge2\), whence \(a_\rho\ge\rho/16\ge\kappa/32\), and \(\sum_{j=0}^J(2j+1)^2\le4(J+1)^3\).

By joint invariance, \(U_s(g)u_\kappa=U_f(g)^{-1}u_\kappa\). The invariant fermion vectors contribute no charge, so the slow spin distribution equals the average of \(p_j(B)\) with weight \(|f_\kappa|^2\). In the physical Hilbert–Schmidt normalization the slow Casimir and the earlier degree penalty on these sectors are

\[
C_s=2j(j+1),\qquad
\varphi_3(C)=\frac{\sqrt{1+8C}-1}{4},\qquad
\varphi_3(2j(j+1))\ge j,\qquad D_H=2j.
\tag{16}
\]

For sufficiently large \(\kappa\), let

\[
J_\kappa=
\left\lfloor\left(\frac{7\delta\kappa}{256}\right)^{1/3}\right\rfloor-1\ge0.
\tag{17}
\]

Equation (15) places at least half the slow charge probability above \(J_\kappa\). Therefore

\[
\langle u_\kappa,\varphi_3(C_s)u_\kappa\rangle
\ge\frac{J_\kappa+1}{2}\longrightarrow\infty,
\qquad
\langle u_\kappa,D_Hu_\kappa\rangle
\ge J_\kappa+1\longrightarrow\infty.
\tag{18}
\]

Together with (11), this disproves a full-state form bound on the actual residual-invariant comparison space of either form

\[
h_B\ge c r\varphi_3(C_s)-C,
\qquad\text{or}\qquad
h_B\ge c rD_H-C,
\qquad c>0,
\tag{19}
\]

when \(C\) is finite and independent of the axial spread. It may depend on \(r,L,\tau,N,m\). The contradiction already holds at the fixed rank three. It also holds at the particular cap scaling \(\tau=\ell/\sqrt r\) with any fixed positive \(r,\ell\): \(\delta\) remains positive and \(\kappa\) is the diverging parameter. This is a fast-form statement, distinct from a large-gap heat statement.

## Equivariant squeeze

There is nevertheless a useful positive construction. On the real cross-color space put \(S=\sqrt\Omega\), \(A=S/\sqrt r\), and lift \(A\) to all eight spatial species. The fiber unitary

\[
(U_Bf)(z)=\det(A^{\oplus8})^{-1/2}
f((A^{\oplus8})^{-1}z)
\tag{20}
\]

sends the actual Gaussian vacuum to the fixed isotropic vacuum with precision \(NrI\). It is smooth throughout the positive-gap base, including internal collisions, and covariant under the residual group. Its decomposable action therefore preserves joint residual invariance. The actual fixed cap becomes \(A_B^{\oplus8}\mathcal C_\tau\), a moving cap; it is not a fixed-fiber domain after this transformation.

For an orthonormal axial slow direction \(h\), set \(D_h=\partial_h\Omega\), \(X_h=\partial_hS\), and \(E_h=X_hS^{-1}\). The exact derivative formulas are

\[
\begin{split}
SX_h+X_hS&=D_h,
&X_h&=\int_0^\infty e^{-tS}D_he^{-tS}\,dt,\\
U_B\partial_hU_B^{-1}&=\partial_h+\mathcal A_h,
&\mathcal A_h&=(E_h^{\oplus8}z)\cdot\nabla_z
+\tfrac12\operatorname{Tr}(E_h^{\oplus8}).
\end{split}
\tag{21}
\]

On the full Euclidean fast fiber, the connection is essentially skew-adjoint on \(C_c^\infty\). Its restriction to the compact core inside a bounded transformed cap is skew-symmetric; no essential skew-adjointness on that cap is asserted. Both its sign and the half-trace follow by differentiating \(U_B^{-1}\) at fixed original coordinate. Completeness in the full slow metric, including relative centers, gives

\[
\sum_hD_h^2\big|_{ab}=(n_a+n_b)I_{ab}\le NI,
\qquad
\sum_hE_h^*E_h\le\frac{N}{4r^2}I,
\qquad
\sum_hE_hE_h^*\le\frac{N}{4r^2}I.
\tag{22}
\]

For example, apply the row and column triangle inequalities to the integral in (21), using \(S\ge\sqrt r\). No largest-frequency bound is required.

The [independent squeeze calculation](complete-block-charge-squeeze-check18.md), equations (6)–(13), proves the full Fock estimate and the sharper vacuum value

\[
\begin{split}
\sum_h\|\mathcal A_h\psi\|^2
&\le\frac{27N}{4r^2}\langle\psi,Q_b^2\psi\rangle
+\frac{3N(8d_f)}{8r^2}\|\psi\|^2,\\
\sum_h\|\mathcal A_h|0\rangle\|^2
&=\sum_h\operatorname{Tr}_{\mathfrak f}
(\Omega^{-1}D_h\Omega^{-1}D_h)
\le\frac{Nd_f}{r^2}.
\end{split}
\tag{23}
\]

Here \(Q_b\) is the fixed isotropic boson number. The physical vacuum kinetic cost is consequently at most \(d_f/(2r^2)\). The first line is quadratic in number and requires its operator domain. It cannot be absorbed merely by a linear occupation gap on the natural fast-energy form domain. Moreover, controlling the connection norm does not remove the mixed slow derivative with coefficient one.

## Coefficient-one form obstruction

The latter limitation has an explicit compact-core test. Choose a block-scalar axial point \(B_*\) with every gap strictly above \(r\). Choose a normalized relative-center direction \(h=\operatorname{diag}(\nu_aI_{n_a})\), with \(\sum_an_a\nu_a=0\), unequal on some pair \(a<b\). Write \(x(B)=\langle h,B_1\rangle\). At this point, on that pair,

\[
E_h\big|_{ab}=\frac{\nu_b-\nu_a}{2d_{ab}}I,
\qquad d_{ab}=c_b-c_a>r.
\tag{24}
\]

Take a real invariant normalized smooth fast bump \(b(z)\), compactly supported in a small Hilbert–Schmidt ball, with nonzero second moment on this pair. Put
\(v(z)=b(z)\exp(i\gamma|z_{ab}|^2)\), \(\gamma\ne0\), and tensor it with invariant vectors in the complete fermion modules. This is invariant under \(H\). Its support may be chosen inside every transformed cap over a compact neighborhood: \(\|A_B^{-1}\|\le1\) makes a small Euclidean ball sufficient. Equation (21) gives

\[
\langle v,\mathcal A_h(B_*)v\rangle=ia_*,\qquad
a_*=
\frac{\gamma(\nu_b-\nu_a)}{d_{ab}}
\int|z_{ab}|^2b(z)^2\,dz\ne0.
\tag{25}
\]

Choose a real normalized invariant slow bump \(\chi\), supported close enough to \(B_*\) that
\(a(B)=-i\langle v,\mathcal A_h(B)v\rangle\) has constant nonzero sign. All transverse slow coordinates may range over an open neighborhood inside their cap. The normalized sections

\[
\psi_k(B,z)=\chi(B)e^{ikx(B)}v(z)
\tag{26}
\]

belong to the transformed actual residual-invariant compact core. Their fixed-number moments and every multiplication expectation are independent of \(k\). However, the difference between the covariant and flat slow kinetic forms is exactly

\[
\begin{split}
q_{\rm cov}[\psi_k]-q_{\rm flat}[\psi_k]
&=\frac{k}{N}\int |\chi(B)|^2a(B)\,dB\\
&\quad+\frac1{2N}\int |\chi(B)|^2
\sum_j\|\mathcal A_j(B)v\|^2\,dB.
\end{split}
\tag{27}
\]

The terms involving real derivatives of \(\chi\) have zero real part by skew-symmetry of every \(\mathcal A_j\) on the compact core. Taking \(k\) with the opposite sign makes (27) tend to minus infinity. Therefore no finite scalar error, or fixed function of fast occupation alone, yields
\(q_{\rm cov}\ge q_{\rm flat}-\text{error}\) on this core.

Keeping the actual positive axial angular complement does not remove this particular obstruction. In the exact slice metric its cross term has the form

\[
\left\langle j-C^*\xi,
(L_{B_1}^*L_{B_1})^{-1}(j-C^*\xi)\right\rangle,
\qquad
(C\theta)_\mu=\Pi_{\rm slice}\,i[\theta,B_\mu+Y_\mu],
\quad \mu\ge2.
\tag{28}
\]

There is no axial slow component of \(C\): \(i[\theta,B_1]\) is entirely cross-color and supplies \(L_{B_1}\), while \(Y_1=0\). After squeezing, \(C^*\xi\) still differentiates only the transverse slow coordinates and fast coordinates. The angular charge \(j\) acts on the full fermion module and is not set to zero. Neither part differentiates the relative-center phase \(e^{ikx}\). Its expectation is consequently independent of \(k\), so adding it to the left side cannot offset (27). This observation concerns this direct kinetic comparison; it does not assert that the angular complement is irrelevant to other charge estimates.

## Prior result and remaining estimate

The [cluster charge theorem](../work/cluster-charge-control.md) already explains that an anisotropic actual vacuum can carry angular charge, and proves a charge penalty after comparison to a scalar block-pair reference oscillator. That comparison uses an upper internal axial amplitude and pays an amplitude-dependent error. Equations (10)–(19) strengthen the frozen-vacuum observation to the actual capped, positive-volume, residual-invariant physical core, with unbounded charge and uniformly bounded retained fast energy. They do not invalidate the earlier reference theorem.

The [charge-amplitude theorem](../work/charge-amplitude-control.md) bounds an actual charge-aligned force and can absorb it at a reduced slow coefficient. Neither the scalar vacuum error nor the derivative connection above has been identified with that force. The [bounded charge-to-singlet theorem](../work/bounded-charge-singlet.md) assumes a bounded symmetric internal domain and pays an amplitude-dependent Yukawa allowance. The present axial base has no such bound.

The [projected heat construction](complete-block-charge-heat18.md) preserves coefficient one on the interacting slow operator by retaining a positive operator-valued fast partial trace. Its remaining scalar charge estimate is a separate question. The [projected vacuum check](complete-block-charge-boson-check18.md) gives an additional obstruction to one operator-norm charge criterion, with an explicit distinction between large-gap cap scalings. That heat obstruction and the fixed-gap, unbounded-spread form obstruction (19) use different limiting parameters and should not be conflated.

The positive connection bounds (22)–(23) may help a future joint slow-fast estimate. A proof would still have to control the full moving domain and slow dynamics, or supply a coherent reference comparison with its actual cost. No charged child-singlet heat theorem, collision cover, regulator limit, or low-temperature law follows from the present note.

## Independent check

The [complete companion review](complete-block-charge-boson-review18.md) passes all 28 equations and the full prose. The capped physical-section construction and the squeeze-connection section each received independent derivations and a second check. The final full-fiber versus capped-core distinction and cutoff-support wording were also checked. No correction remains outstanding.
