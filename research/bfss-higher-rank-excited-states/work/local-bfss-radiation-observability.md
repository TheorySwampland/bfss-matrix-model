# Local BFSS radiation observability

Date: 2026-10-12. Status: an exact source-annihilator and finite-jet statement for the actual BFSS operator and the already constructed physical exterior inverse. It identifies the remaining channel data; it does not settle the matching kernel. These deductions have not been independently reviewed.

## Result

For the actual SU(3) Hamiltonian, fix an ordinary Spin(9) sector with $\lambda_3>4$, an optional conjugation sign, a positive energy, and the sufficiently distant exterior used in [global exterior Feshbach reduction](global-exterior-feshbach.md). Let $\mathcal R_E$ be its physical outgoing Dirichlet inverse and let $\mathscr A_Es$ be the open radiation amplitudes of $\mathcal R_Es$.

Every physical smooth function $\eta$ compactly supported strictly inside that exterior satisfies

$$
\boxed{\quad
\mathcal R_E(H_3-E)\eta=\eta,
\qquad
\mathscr A_E(H_3-E)\eta=0.
\quad}
\tag{1}
$$

At a regular point, the sources $(H_3-E)\eta$ in (1) realize **every prescribed finite jet compatible with the fixed gauge, ordinary-rotation, and conjugation sector**. Consequently no nonzero local polynomial coupling coefficient, or finite jet of the complete source, can by itself certify a nonzero actual radiation entry. Adding such a source can change every selected local source jet while leaving the entire actual radiation vector unchanged.

This is an identity for the actual BFSS source-to-radiation map. It introduces no comparison Hamiltonian. It also constructs no homogeneous BFSS eigenfunction: the source in (1) is generally nonzero. The missing condition is its restriction to sources produced by the genuine core matching problem.

## Exact polynomial recurrence

In the source normalization the physical Cartesian operator is

$$
H_3=-\frac12\Delta_X+V_4(X)+V_F(X),
$$

$$
V_4=\frac12\sum_{i<j}|[X_i,X_j]|^2,
\qquad
V_F=-\frac i2\theta^t\bigl(\operatorname{ad}(X_j)\otimes\gamma^j\bigr)\theta.
\tag{2}
$$

Its coefficients are the actual quartic and linear BFSS polynomials. The exact charge and Gauss formulas are those of the supplied [charge algebra](../input/openai/threshold-bound-state/sections/02-algebra.tex), as used in [local charge rigidity](local-charge-rigidity.md).

First take one Cartesian coordinate $s$ and write $X=(s,x')$, $V=V_4+V_F$. For $f=(H_3-E)\eta$, set $\eta_j=\partial_s^j\eta|_{s=0}$ and $f_j=\partial_s^jf|_{s=0}$. The exact recurrence is

$$
\boxed{\quad
\eta_{j+2}
=-\Delta_{x'}\eta_j-2E\eta_j
+2\sum_{r=0}^{\min(j,4)}\binom jr
(\partial_s^rV)|_{s=0}\,\eta_{j-r}
-2f_j.
\quad}
\tag{3}
$$

The upper limit four uses the actual polynomial degree. The coefficient of the newly determined normal derivative is the invertible scalar $-1/2$ from the kinetic energy. Given a finite source jet, one may choose the first two normal jets and solve (3) successively for the remaining jets. Polynomiality makes the coefficient list finite but does not make the solution space finite-dimensional: the first two tangential functions remain free.

Equation (3) alone uses Cartesian jets and does not silently treat them as independent physical jets. The physical version follows on a regular symmetry slice. On a principal patch, imposing gauge equivariance and a fixed ordinary type replaces the compact group directions by a finite-dimensional associated fiber. The remaining shape variables retain an elliptic scalar principal symbol. For SU(3), the ambient dimension is $72$, while gauge and spatial rotation orbits have dimension at most $8+36=44$; in particular shape directions remain after imposing the ordinary label.

Choose a local shape coordinate $s$ and a bundle trivialization. The reduced operator has the form

$$
P_E=a(q)\partial_s^2+
\sum_{\substack{|\beta|\le2\\\beta_s\le1}}
A_\beta(q)\partial^\beta,
\qquad a(q)\ne0,
\tag{4}
$$

with $a$ scalar. Differentiating $P_E\eta=f$ $j$ times in $s$ determines $\partial_s^{j+2}\eta$ from $\partial_s^jf$ and already chosen lower normal jets; derivatives of $a$ multiply only those lower jets. Thus the same triangular surjectivity holds for arbitrary admissible finite physical source jets.

Realize the resulting finite jet by a local polynomial times a smooth shape cutoff equal to one near the point. Lift it equivariantly over the compact gauge/rotation orbit and extend it by zero outside the saturated patch. This produces a smooth compactly supported vector in the prescribed physical isotypic sector. A conjugation eigensection is handled in its corresponding local symmetry bundle, or by taking the signed sum on disjoint conjugate patches. The construction can be placed arbitrarily far inside the exterior and away from its artificial boundary.

This proves the finite-jet assertion accompanying (1). If $s_0$ is any permitted source and $J$ is any prescribed compatible finite jet, choose $\eta$ so that

$$
j^k\bigl((H_3-E)\eta\bigr)=J-j^ks_0.
$$

Then

$$
j^k\bigl(s_0+(H_3-E)\eta\bigr)=J,
\qquad
\mathscr A_E\bigl(s_0+(H_3-E)\eta\bigr)=\mathscr A_Es_0.
\tag{5}
$$

Therefore the obstruction is not just a specially chosen zero jet or vanishing bare coupling.

## Actual radiation functional

Equation (1) follows directly from the established outgoing uniqueness: $\eta$ itself solves the inhomogeneous equation, has zero exterior Dirichlet trace, and has no tail. There is also a useful exact adjoint expression.

Let $\Xi_a^-$ be the actual homogeneous incoming scattering test for open channel $a$, with zero physical Dirichlet trace at the interface. With its nonzero normalization constant $\kappa_a$, the complete physical source formula is

$$
(\mathscr A_Es)_a=\kappa_a\langle\Xi_a^-,s\rangle.
\tag{6}
$$

This is the physical version of the adjoint test construction in [distorted exterior matching](distorted-exterior-matching.md#distorted-scattering-test), including complementary reconstruction. Since $(H_3-E)\Xi_a^-=0$, integration by parts gives

$$
\langle\Xi_a^-,(H_3-E)\eta\rangle=0
\qquad(\eta\in C_c^\infty(\Omega_{\rm ext})\text{ physical}).
\tag{7}
$$

All derivatives and all BFSS polynomial multipliers are included in this equality. Replacing (6) by the norm of a single local charge coefficient would discard (7).

For physical boundary value $b$, choose its compact collar extension $e_b$. The outgoing Poisson solution is $e_b-\mathcal R_E(H_3-E)e_b$. Writing $\partial_\nu/2$ for the complete physical conormal of the Cartesian Hamiltonian, Green's formula gives

$$
\mathcal A_a(E)b
=-\kappa_a\langle\Xi_a^-,(H_3-E)e_b\rangle
=-\kappa_a
\left\langle\frac12\partial_\nu\Xi_a^-,b\right\rangle_\Sigma.
\tag{8}
$$

The normal is the outward normal of the exterior. This formula supplies the exact bridge from a boundary observation to an actual radiation entry. Altering the extension by $\eta$ changes its local source jets as in (5), while leaving its trace and (8) unchanged.

The [physical boundary radiation rank calculation](bfss-boundary-radiation-rank.md) addresses the conormal rows in (8): their local linear independence follows from homogeneous elliptic Cauchy uniqueness. That statement concerns the actual homogeneous scattering tests and arbitrary boundary data. It does not contradict (5), which concerns inhomogeneous source jets, and it does not imply injectivity after the boundary data are restricted by core matching.

## Charge and unique continuation

The full local charge orbit supplies no extra annihilator of a positive-energy homogeneous solution. On a physical local eigengerm $u$, the exact algebra is

$$
\{Q_\alpha,Q_\beta\}u=2E\delta_{\alpha\beta}u,
$$

and the charge orbit is generated from $u$ by the same local differential operators. Gauss reduction has already been imposed in (4). The local compatibility calculation in [global Fourier charge](global-fourier-charge.md#exact-local-compatibility) shows that the eight polarized annihilating charges select a Clifford factor of the local solution space; they do not eliminate its infinitely many Cauchy germs.

For the analytic reduced equation, arbitrary analytic tangential Cauchy data on a noncharacteristic hypersurface generate local analytic solutions. Choosing those data to vanish to sufficiently high finite order gives nonzero local eigengerms whose entire jet through any prescribed finite order vanishes at the base point. The recurrence (3), or its physical version (4), displays why: a normal derivative of total order at most $k$ depends only on tangential Cauchy jets through order $k$. A sufficiently high vanishing order also makes any prescribed finite list of differentiated charge-orbit values vanish there.

Unique continuation would apply to zero full Cauchy data on an open hypersurface patch, or to an infinite-order zero. Vanishing a finite collection of global open amplitudes is neither condition. A finite-dimensional space of already globally matched analytic eigenfunctions can have an injective finite-jet observation, but obtaining that observation requires identifying the globally matched space; its existence cannot be substituted for the missing radiation rank calculation.

The exact local couplings in [common fast kernel](common-fast-kernel.md) and [global Fourier mass leakage](global-fourier-mass-leakage.md) remain valid. They force nonzero fast dressing of a bare channel. They do not change the exact annihilator (7) or supply a lower bound for its pairing on fully dressed matched solutions. The finite polynomial flux theorem in [polynomial channel absence](polynomial-channel-absence.md) uses an additional global shell condition and signed flux; no such BFSS implication is obtained by prolonging (3).

## Lowest-channel data

There is no unique smallest ordinary label across both weight lattices. Representative minimal choices with $\lambda_3>4$ are

$$
\lambda_{\mathbb Z}=(5,5,5,0),
\qquad
\lambda_{\mathbb Z+1/2}=(9/2,9/2,9/2,1/2).
\tag{9}
$$

For either choice, the existing channel selection says $\mu_2\ge\lambda_3-2>2$. The admitted internal SU(2) sectors are therefore in the established compact-resolvent sum. This guarantees discrete positive child levels and a lowest admitted threshold, but does not identify its eigenvalue, multiplicity, or eigenfunction.

For ordinary rather than superspin bookkeeping, an admitted channel uses

$$
\operatorname{Hom}_{\operatorname{Spin}(9)}
\bigl(V_\lambda,V_\mu\otimes F_\epsilon\otimes
V_{(\ell,0,0,0)}\bigr)\ne0,
\tag{10}
$$

where $F_+=44\oplus84$, $F_-=128$, and, in the product convention, $\chi=\eta\epsilon(-1)^\ell$. Here $\eta$ is the fixed fast-line sign. Neither (10) nor the inequality on $\mu_2$ orders the exact internal eigenvalues of different admitted types.

An actual numerical or symbolic radiation entry for the first open level therefore requires the following concrete data:

* The lowest admitted child eigenvalue $e_0$ and its full physical spectral projector, or a normalized basis of child eigenfunctions with their multiplicities.
* The corresponding fully distorted physical test $\Xi_a^-$, obtained with the actual exterior inverse and all virtual channel response.
* The boundary traces produced by the finite core lift on the Hermitian matching kernel.

If $x_j$ is a basis of that last kernel and $b_j$ is its lifted physical trace, the precise entries to test are

$$
(T_E)_{aj}
=-\sqrt{k_a/2}\,\kappa_a
\left\langle\frac12\partial_\nu\Xi_a^-,b_j\right\rangle_\Sigma.
\tag{11}
$$

The supplied SU(2) existence/confinement result and the completed exterior estimates do not evaluate these entries. No sign or nonzero minor of (11) is determined by the local polynomial charge coefficients. A rigorous finite-jet approximation to (11) would additionally need a remainder estimate for these actual solutions and their boundary pairings; analyticity alone supplies no numerical lower bound for that minor.

The present result closes the specific shortcut from nonzero local source jets to nonzero radiation. The remaining actual problem is still to evaluate or bound (11) on the core-compatible space, using information that survives the exact source equivalence (5).
