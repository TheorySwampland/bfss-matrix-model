# Obstruction to a uniform \(X_1\)-fiber lower bound

The actual \(SU(2)\) BFSS eigenvalue fiber obtained after diagonalizing \(X_1\) does not admit a lower bound \(-CN^2\) with \(C\) independent of the scalar mass and the \(X_1\) eigenvalue gap. A physical singlet trial gives
\[
\inf H_{\lambda,s}^{\rm fiber}
\le-\frac1{2(s+\frac23\lambda^2)}
+O\!\left((s+\lambda^2)^{1/2}\right)
+\frac{s\lambda^2}{2}
\]
as \(\lambda,s\downarrow0\) through positive values.

The trial uses the actual eight remaining matrices and all original fermions. It is not a prescribed marginal or a different toy Hamiltonian. This disproves the proposed uniform fiber inequality; it does not prove divergence of an actual Gibbs radial kinetic expectation or contradict positivity of the full BFSS Hamiltonian.

## Actual \(SU(2)\) fiber

Use the Hamiltonian normalization in the [problem statement](../input/21-bfss-low-temperature-energy.md), with \(s=m^2>0\). Put
\[
X_1=D_\lambda=\frac{\lambda\sigma_3}{2},\qquad
\lambda>0,\qquad Y=(X_2,\ldots,X_9).
\]
After the exact \(SU(2)\) Vandermonde isometry, the radial kinetic operator is
\[
T_\lambda=-\frac12\partial_\lambda^2.
\]
The remaining fiber acts on residual-\(U(1)\)-invariant functions of \(Y\) and the original 48 real fermions. Let \(J_a\) denote the simultaneous \(SU(2)\) generators of these eight matrices and the fermions, normalized with fundamental generators \(\sigma_a/2\). On the residual sector \(J_3=0\),
\[
\begin{aligned}
H_{\lambda,s}^{\rm fiber}
={}&H_8+sW_Y+V_{\lambda,Y}+F_\lambda
+\frac{s\lambda^2}{2}
+\frac{J_1^2+J_2^2}{2\lambda^2},\\
H_8={}&T_Y+V_Y+F_Y,\qquad
W_Y=\sum_{j=2}^9\operatorname{Tr}Y_j^2,\\
V_{\lambda,Y}={}&
\sum_{j=2}^9\|[D_\lambda,Y_j]\|_{\rm HS}^2.
\end{aligned}
\tag{1}
\]
Here \(F_\lambda\) is the original Yukawa term linear in \(D_\lambda\), and \(F_Y\) is its part linear in \(Y\). The factors in (1) use \(N=2\). In particular, the coefficient \(N/2\) of each commutator norm is one.

The orbit term in (1) follows directly from the three-dimensional radial Laplacian for \(X_1\): writing its orthonormal color radius as \(\lambda/\sqrt2\), the angular kinetic coefficient is \(1/(2\lambda^2)\). The physical Gauss constraint identifies the \(X_1\) angular generator with minus \(J\). Multiplication by the radial Vandermonde factor \(\lambda\) removes the first radial derivative and introduces no extra scalar potential in this rank-two case. This is the same exact gauge-reduction mechanism used in the old [cluster comparison](../../bfss-low-temperature-energy/work/cluster-trace-upper.md#fast-fiber).

We shall use a normalized state of \(Y\) and the fermions that is invariant under the *entire* \(SU(2)\), not only its residual subgroup. For that state,
\[
J_a\Psi=0\quad(a=1,2,3),
\tag{2}
\]
so the last term of (1) vanishes exactly.

## Physical eight-matrix trial

Diagonalize \(Y_2\) to construct this invariant state:
\[
Y_2=\frac{\mu\sigma_3}{2},\qquad
Y_j=\frac{a_j\sigma_3}{2}
+\begin{pmatrix}0&z_j\\\overline z_j&0\end{pmatrix},
\quad j=3,\ldots,9,\qquad \mu>0.
\tag{3}
\]
In this auxiliary \(Y_2\) slice, there are seven complex normal bosons \(z_j\), seven real Cartan coordinates \(a_j\), and the radial coordinate \(\mu\).

Fix an even normalized \(\chi\in C_c^\infty((-1,1))\). For large \(t\), put
\[
\ell=t^{1/4},\qquad
\chi_{t,\ell}(\mu)=\ell^{-1/2}
\chi\!\left(\frac{\mu-t}{\ell}\right),
\]
and take
\[
g_\ell(a)=(\pi\ell^2)^{-7/4}
\exp\!\left(-\frac{|a|^2}{2\ell^2}\right).
\tag{4}
\]
Thus \(\langle\mu\rangle=t\), the radial support lies in
\([t-\ell,t+\ell]\), and
\(\langle a_j^2\rangle=\ell^2/2\).
In particular, \(\mu\) is bounded away from zero throughout the trial support.

The normalized seven-complex-mode Gaussian is
\[
\phi_\mu(z)=
\left(\frac{4\mu}{\pi}\right)^{7/2}
\exp\!\left(-2\mu\sum_{j=3}^9|z_j|^2\right).
\tag{5}
\]
It is the ground state of
\[
\sum_{j=3}^9
\left(-\frac18\Delta_{z_j}+2\mu^2|z_j|^2\right),
\]
with energy \(7\mu\) and
\[
\langle|z_j|^2\rangle=\frac1{4\mu},\qquad
\|\partial_\mu\phi_\mu\|^2=\frac7{4\mu^2}.
\tag{6}
\]

Let \(\eta_-\) be the original cross-fermion ground state for the background \(Y_2\), filling the eight negative eigenmodes of \(\Gamma^2\). Its Yukawa energy is \(-8\mu\). Let \(\xi\) be any normalized state of the sixteen Cartan Majoranas. The flat, Vandermonde-transformed seed is
\[
\Phi_t(\mu,a,z)
=\chi_{t,\ell}(\mu)g_\ell(a)\phi_\mu(z)
\,\eta_-\otimes\xi.
\tag{7}
\]
The Gaussian is invariant under the residual \(U(1)\), and the filled fermion ground has balanced charge \(8-8=0\). The Cartan fermions are neutral. Hence (7) is residual-\(U(1)\) invariant.

Undoing the \(Y_2\) Vandermonde and lifting by \(SU(2)\) equivariance gives a normalized genuine \(SU(2)\)-singlet state \(\Psi_t\) on the original eight-matrix configuration space. Concretely, if \(g\) diagonalizes \(Y_2\), its value is the fermion transform by \(g\) of \(\mu^{-1}\Phi_t\) evaluated on the simultaneously rotated remaining matrices. Residual invariance makes this definition independent of the choice of diagonalizing \(g\). It is smooth on its support \(\mu\ge t-\ell>0\). Gaussian decay and the compact radial cutoff put it in the required form domains; additional large-coordinate smooth cutoffs approximate it there if a compact core representative is desired.

## The trial's own orbit energy is retained

The auxiliary \(Y_2\) reduction of \(H_8\) contains its own nonnegative orbit term
\[
T_{\rm orb}^{(2)}
=\frac{(J^{\rm rest}_1)^2+(J^{\rm rest}_2)^2}{2\mu^2},
\tag{8}
\]
where \(J^{\rm rest}\) acts on \(Y_3,\ldots,Y_9\) and the fermions. These generators need not annihilate the seed (7). They are different from the total eight-matrix generators in (2).

The bosonic terms in \(J^{\rm rest}_{1,2}\) are fixed linear combinations of
\(a_j\partial_{z_j}\) and \(z_j\partial_{a_j}\). The fermionic terms are fixed finite-dimensional matrices. From the Gaussian moments,
\[
\|a_j\partial_{z_j}\Phi_t\|^2
\le C\ell^2\mu,\qquad
\|z_j\partial_{a_j}\Phi_t\|^2
\le \frac{C}{\mu\ell^2}.
\]
Using \(\mu\asymp t\) on the support gives
\[
\boxed{
\langle T_{\rm orb}^{(2)}\rangle_{\Psi_t}
\le C\left(\frac{\ell^2}{t}
+\frac1{\ell^2t^3}+\frac1{t^2}\right).}
\tag{9}
\]
Thus this orbit term is included, and is \(O(t^{-1/2})\) for the chosen width.

The radial and Cartan kinetic costs are
\(O(\ell^{-2}+t^{-2})\). The extra \(t^{-2}\) term comes from the derivative of (5); its mixed derivative pairing with the real normalized Gaussian vanishes because
\(\langle\phi_\mu,\partial_\mu\phi_\mu\rangle=0\).

## Eight-matrix energy and radius

The exact leading oscillator and fermion energies in this state are
\[
7\mu-8\mu=-\mu.
\tag{10}
\]
No vacuum energy is subtracted. The negative coefficient arises because the fiber has seven complex physical fast bosons while retaining all sixteen complex cross-fermion modes.

The remaining bosonic potential comes from pairs \(j,k\in\{3,\ldots,9\}\). Its Gaussian expectation at fixed \(\mu\) is
\[
\mathbb E\,V_{3,\ldots,9}
=\frac{21\ell^2}{2\mu}+\frac{21}{4\mu^2}.
\tag{11}
\]
The first term is the Cartan/normal quadratic interaction. The second is the quartic expectation of the seven complex Gaussians. The two commutators are respectively cross-color and diagonal-color, so their Hilbert–Schmidt cross term vanishes.

The Yukawa term linear in \(a_j\) has expectation zero:
\(\operatorname{tr}(\Pi_-(\Gamma^2)\Gamma^j)=0\) for \(j\ne2\).
The term linear in \(z_j\) has zero bosonic first moment. Consequently (9)–(11) and the kinetic estimates prove
\[
\boxed{
\langle H_8\rangle_{\Psi_t}
=-t+O(t^{-1/2}).}
\tag{12}
\]
The constants depend only on the fixed trial profile and the finite \(SU(2)\) fermion representation.

In the same state,
\[
W_Y=\frac{\mu^2}{2}
+\frac12\sum_{j=3}^9a_j^2
+2\sum_{j=3}^9|z_j|^2.
\]
Equations (4)–(6) therefore give
\[
\boxed{
\langle W_Y\rangle_{\Psi_t}
=\frac{t^2}{2}+O(t^{1/2}).}
\tag{13}
\]

## Insertion into the original \(X_1\) fiber

The exact singlet property (2) removes the original orbit term in (1), including its apparently singular \(1/\lambda^2\) coefficient.

Color invariance also implies
\[
\langle F_\lambda\rangle_{\Psi_t}=0.
\tag{14}
\]
Indeed \(F_\lambda\) is the contraction of a fixed color vector with a fermionic color-vector operator. Such a vector has zero expectation in a joint color singlet.

For the mixed potential, write \(Y_j=y_j\cdot\sigma/2\). Then
\[
\|[D_\lambda,Y_j]\|_{\rm HS}^2
=\frac{\lambda^2}{2}
\left(|y_j|^2-(y_j^3)^2\right).
\]
The singlet state has
\(\langle(y_j^3)^2\rangle=\frac13\langle|y_j|^2\rangle\).
Since \(W_Y=\frac12\sum_j|y_j|^2\), this proves the exact identity
\[
\boxed{
\langle V_{\lambda,Y}\rangle_{\Psi_t}
=\frac{2\lambda^2}{3}\langle W_Y\rangle_{\Psi_t}.}
\tag{15}
\]

Set
\[
\kappa=s+\frac23\lambda^2.
\]
Combining (1), (12)–(15) yields, uniformly for large \(t\),
\[
\langle H_{\lambda,s}^{\rm fiber}\rangle_{\Psi_t}
\le-t+\frac{\kappa t^2}{2}
+C\left(t^{-1/2}+\kappa t^{1/2}\right)
+\frac{s\lambda^2}{2}.
\tag{16}
\]
For positive \(\lambda,s\) with \(\kappa\downarrow0\), choose \(t=\kappa^{-1}\). The variational principle gives
\[
\boxed{
\inf H_{\lambda,s}^{\rm fiber}
\le-\frac1{2\kappa}
+C\kappa^{1/2}+\frac{s\lambda^2}{2},
\qquad
\kappa=s+\frac23\lambda^2.}
\tag{17}
\]
For example, along \(\lambda^2=s\),
\[
\inf H_{\sqrt s,s}^{\rm fiber}
\le-\frac{3}{10s}+O(s^{1/2}).
\tag{18}
\]
Thus no constant independent of \(\lambda,s\) can give
\(H_{\lambda,s}^{\rm fiber}\ge-CN^2\), already at \(N=2\).

The argument uses only \(\lambda>0\); it never assigns an operator to the singular diagonalization point \(\lambda=0\). It concerns a simultaneous small-gap/small-mass limit, and does not assert failure of a lower bound with a constant allowed to depend on a fixed positive \(\lambda\).

The full Hamiltonian also differentiates in \(\lambda\). A trial family optimized for each fiber moves its distant \(Y_2\) tube rapidly as \(\lambda\) changes, and its radial derivative cost is absent from a fiber Rayleigh quotient. Therefore (17) cannot be inserted as a negative full-Hamiltonian trial without that additional cost. In particular, no conclusion about an actual Gibbs expectation of \(T_\lambda\), or the target planar thermal coefficient, follows from this obstruction alone.
