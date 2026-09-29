# Block-normal nonlinear completion

This note proves an all-state nonlinear fast-fiber comparison around a separated block-diagonal background. It keeps the actual background-dependent normal slice, the complete quadratic curvature term, every cubic and quartic normal interaction, and every fermion state. Its two inputs are the physical quadratic Hessian and zero-point estimate in [block-normal quadratic comparison](block-normal-quadratic.md), and a Gaussian commutator bound proved below for arbitrary covariance.

The complete [entry](../ENTRY.md), [problem](../input/problem.md), and [regular normal-fiber completion](normal-fiber-completion.md) were read. The result is an algebraic comparison on a frozen adapted normal fiber. It does not identify a slow kinetic operator, control the full coordinate metric, or bound the actual singlet heat trace.

## Adapted fiber and quadratic input

Fix a partition \(N=\sum_s n_s\), and a block-diagonal Hermitian tuple

\[
X_I=C_I+A_I,
\qquad
C_I=\bigoplus_s c_{s,I}1_{n_s},
\qquad
\operatorname{Tr}A_I^{(s)}=0.
\]

For one unordered block pair \(s<t\), work on the complex Hilbert space \(\mathcal V_{st}=\operatorname{Hom}(\mathbb C^{n_t},\mathbb C^{n_s})\). Define the Hermitian operators

\[
R_I Z=X_I^{(s)}Z-ZX_I^{(t)},
\qquad
K=\sum_I R_I^2,
\qquad
RZ=(R_IZ)_I,
\]

\[
(LY)_{IJ}=R_IY_J-R_JY_I,
\qquad
E_{IJ}=[R_I,R_J].
\tag{1}
\]

The block matrix \(E\) is self-adjoint on \(\mathbb C^9\otimes\mathcal V_{st}\). Assume, for every pair, that

\[
K\ge g^2 1,
\qquad
\|E\|_{\rm op}\le \frac{g^2}{4},
\qquad g>0.
\tag{2}
\]

The physical normal space is \(\ker R^*\), and \(P\) denotes its orthogonal projection. The full real normal space \(\mathcal S_X\) is the direct sum over block pairs, with Hermitian conjugate entries restored. It has real dimension \(16\sum_{s<t}n_sn_t\). Its coordinates are orthonormal for \(\sum_I\operatorname{Tr}Y_I^2\), so a raw complex off-block entry carries the usual factor two.

The actual quadratic potential, including its pairing with the internal commutator, has squared frequency operator

\[
\Omega^2=P(L^*L+E)P
=P(1_9\otimes K+2E)P.
\tag{3}
\]

Thus \(\Omega\ge\rho_{\rm f}1\), where

\[
\rho_{\rm f}=\frac g{\sqrt2}.
\tag{4}
\]

The use of the full Hessian in (3) is essential. Keeping only \(PL^*LP\) would omit the quadratic term pairing \([A_I,A_J]\) with \([Y_I,Y_J]\).

Let \(L_X\) denote the corresponding real map \(Y\mapsto([X_I,Y_J]-[X_J,Y_I])_{I<J}\), restricted to \(\mathcal S_X\). All these background maps preserve each unordered block pair. Put

\[
Q(Y)_{IJ}=[Y_I,Y_J],
\qquad
Q=Q_{\rm cross}+Q_{\rm diag},
\qquad
V_Q(Y)=\frac N2\|Q(Y)\|^2.
\]

Here the norm sums the Hilbert–Schmidt squares over unordered spatial pairs. If

\[
V_{\rm int}(X)=\frac N2\sum_{I<J}\|[A_I,A_J]\|_{\rm HS}^2,
\]

then the complete potential expansion is

\[
V(X+Y)-V_{\rm int}(X)
=
\frac N2\langle Y,\Omega^2Y\rangle
+N\langle L_XY,Q_{\rm cross}(Y)\rangle
+V_Q(Y).
\tag{5}
\]

The internal curvature pairing is already in the first term of (5); it is not discarded or estimated again.

Define the frozen bosonic operator and its reference zero-point energy by

\[
H_{\rm B}^{X}
=-\frac1{2N}\Delta_Y+V(X+Y)-V_{\rm int}(X),
\qquad
E_{\rm B}=\frac12\operatorname{Tr}_{\mathbb R}\Omega.
\tag{6}
\]

The fermion potential splits exactly as

\[
F(X+Y)=F_{\rm int}(A)+F_{\rm cross}(X)+F_Y(Y).
\tag{7}
\]

The last term is linear in the normal bosons and acts on the complete BFSS fermion space. Let \(e_{\rm F}=\inf\operatorname{spec}F_{\rm cross}\) and \(F_{\rm exc}=F_{\rm cross}-e_{\rm F}\ge0\). No fermion-vacuum or charge projection is made.

## Gaussian bound with arbitrary covariance

Write \(d=N^2-1\). Let \(Y\) be any centered Gaussian on a real subspace of nine traceless Hermitian matrices whose ambient covariance satisfies

\[
0\le C\le c1,
\qquad c=\frac1{2N\rho_{\rm f}}.
\]

No color diagonality or spatial independence is assumed. With \(q(Y)^2=\|Q(Y)\|^2\), one has

\[
\boxed{\mathbb E q(Y)^2\le\frac{36d}{N\rho_{\rm f}^2}.}
\tag{8}
\]

To prove this, choose the prescribed real orthonormal color basis \(t_a\), with \([t_a,t_b]=if^{abc}t_c\). For fixed \(I<J\) and output color \(c_0\), the real commutator coefficient is

\[
Q_{IJ,c_0}(Y)=\sum_{a,b}f^{ab c_0}Y_I^aY_J^b=Y^TM_{IJ,c_0}Y.
\]

The symmetric coefficient matrix has cross-spatial blocks \(f^{ab c_0}/2\), so \(\operatorname{Tr}M_{IJ,c_0}^2=N\). The centered quadratic Gaussian variance gives

\[
\operatorname{Var}(Q_{IJ,c_0})
=2\operatorname{Tr}(CM_{IJ,c_0}CM_{IJ,c_0})
\le2Nc^2.
\]

Summing the 36 spatial pairs and \(d\) output colors contributes at most \(72Ndc^2=18d/(N\rho_{\rm f}^2)\).

The means need not vanish. Let \(C_{IJ}\) be the \(d\)-by-\(d\) cross-spatial covariance block. Their vector is \(m_{c_0}=\sum_{a,b}f^{ab c_0}(C_{IJ})_{ab}\). The structure-constant contraction is

\[
\sum_{a,b}f^{ab c_0}f^{ab c_1}=2N\delta_{c_0c_1}.
\]

Thus the linear map from \(C_{IJ}\), with its Frobenius norm, to \(m\) has operator norm \(\sqrt{2N}\). Also \(\|C_{IJ}\|_{\rm op}\le c\), hence \(\|C_{IJ}\|_{\rm HS}^2\le dc^2\). Consequently

\[
\sum_{c_0}|m_{c_0}|^2\le2Ndc^2.
\]

Summing 36 pairs adds at most another \(18d/(N\rho_{\rm f}^2)\), proving (8). The argument allows a degenerate ambient covariance; the Gaussian is nondegenerate on its intrinsic support.

Let now \(\Omega\ge\rho_{\rm f}1\) be any positive frequency operator on such a real subspace, and set

\[
N_{\rm b}
=-\frac1{2N}\Delta_Y+\frac N2\langle Y,\Omega^2Y\rangle
-\frac12\operatorname{Tr}\Omega.
\]

For every finite auxiliary Hilbert space, on the Dirichlet cone \(\max_I\|Y_I\|_{\rm op}<\epsilon_Y\rho_{\rm f}\), equation (8) gives

\[
\boxed{
V_Q\le128\epsilon_Y^2 N_{\rm b}
+\frac{36d}{\rho_{\rm f}^2}
}
\tag{9}
\]

as an unnormalized quadratic-form inequality.

Here is the full passage from the Gaussian moment to the form estimate. The normalized ground-state Gaussian has covariance \((2N\Omega)^{-1}\). For a normalized vector \(\psi\), divide by this scalar ground state to obtain \(f\), and put \(d\nu=\|f\|^2d\mu\). The oscillator ground-state transform and Gaussian logarithmic Sobolev and transport inequalities give

\[
W_2(\nu,\mu)^2\le\frac{2}{N\rho_{\rm f}^2}\langle N_{\rm b}\rangle_\psi.
\]

As proved in [Gaussian fast quartic control](gaussian-fast-quartic.md), spectral clipping at operator norm \(\epsilon_Y\rho_{\rm f}\) extends \(q\) to a globally \(8\epsilon_Y\rho_{\rm f}\)-Lipschitz scalar function, with no larger Gaussian second moment. Clipping need not preserve the intrinsic subspace. Minkowski and (8) therefore yield

\[
\sqrt{\langle q^2\rangle_\psi}
\le
\sqrt{\frac{36d}{N\rho_{\rm f}^2}}
+8\sqrt2\,\epsilon_Y
\sqrt{\frac{\langle N_{\rm b}\rangle_\psi}{N}}.
\]

Squaring with \((x+y)^2\le2x^2+2y^2\) and multiplying by \(N/2\) proves (9). Homogeneity and compact-core approximation give the unnormalized Dirichlet statement. The constants do not depend on frequency ratios, the normal subspace, or the auxiliary dimension.

## Nonlinear square completion

Define the quadratic vector field

\[
b(Y)=\Omega^{-1}L_X^*Q_{\rm cross}(Y).
\tag{10}
\]

Its Euclidean divergence on the adapted normal fiber is zero. Indeed, the output block pair \(st\) of \(Q_{\rm cross}\) is a sum of products through a third block \(u\ne s,t\). It contains no input from the same unordered pair \(st\). The maps \(L_X^*\) and \(\Omega^{-1}\), as well as the normal constraint, act separately within each block pair. Thus every component of \(b\) is independent of all coordinates in its own block pair, which proves \(\operatorname{div}b=0\) after any orthonormal change of coordinates within those pair spaces.

Equation (3) also gives

\[
\|\Omega^{-1}L_X^*\|_{\rm op}^2
=\|\Omega^{-1}L_X^*L_X\Omega^{-1}\|_{\rm op}
\le1+\frac{\|E\|_{\rm op}}{\rho_{\rm f}^2}
\le\frac32.
\]

Consequently,

\[
|b(Y)|^2\le\frac32\|Q(Y)\|^2.
\tag{11}
\]

Let \(\mathscr A_j=\partial_j+N((\Omega Y)_j+b_j(Y))\). Expanding these first-order squares on the compact core gives the exact identity

\[
\boxed{
K_{\rm B}:=H_{\rm B}^X-E_{\rm B}
=
\frac1{2N}\sum_j\mathscr A_j^*\mathscr A_j
+V_Q-\frac N2|b|^2.
}
\tag{12}
\]

The cross term is precisely \(N\langle L_XY,Q_{\rm cross}\rangle\), and the zero divergence removes the extra divergence term. The residual in (12) need not be positive. Unlike the regular commuting completion, the map \(L_X\Omega^{-1}\) is not generally an isometry; inequality (11) is what controls that difference.

In a frequency eigenbasis, let \(a_j=\partial_j+N\omega_jY_j\), so \(N_{\rm b}=(2N)^{-1}\sum_j a_j^*a_j\). Since \(a=\mathscr A-Nb\), equations (11)–(12) imply

\[
\begin{aligned}
\langle N_{\rm b}\rangle
&\le\frac1N\sum_j\|\mathscr A_j\psi\|^2
+N\langle|b|^2\rangle\\
&=2\langle K_{\rm B}\rangle-2\langle V_Q\rangle
+2N\langle|b|^2\rangle\\
&\le2\langle K_{\rm B}\rangle+4\langle V_Q\rangle.
\end{aligned}
\]

Therefore (9) yields

\[
\boxed{
K_{\rm B}\ge
\left(\frac12-256\epsilon_Y^2\right)N_{\rm b}
-\frac{72d}{\rho_{\rm f}^2}.
}
\tag{13}
\]

This is an all-state comparison with the ordinary oscillator excitation. No oscillator commutation relation is asserted for the nonlinear \(\mathscr A_j\).

## Complete fermion bound

In any orthonormal real normal basis, write \(F_Y=\sum_jY_jB_j\). The complete fermion-space coefficient estimate from [the regular normal-fiber comparison](normal-fiber-completion.md#complete-fermion-comparison) gives \(\sum_jB_j^2\le240Nd\). Orthogonal restriction and frequency diagonalization preserve this upper bound.

Ordinary annihilation square completion, with all \(\omega_j\ge\rho_{\rm f}\), gives

\[
F_Y\ge-\delta N_{\rm b}
-\frac{120d}{\delta\rho_{\rm f}^2}.
\]

Choose \(\epsilon_Y=1/64\) and \(\delta=1/8\). Equation (13) then proves

\[
\boxed{
H_{\rm B}^X+F_{\rm cross}(X)+F_Y(Y)
\ge
\frac5{16}N_{\rm b}+F_{\rm exc}
+(E_{\rm B}+e_{\rm F})
-\frac{1032d}{\rho_{\rm f}^2}.
}
\tag{14}
\]

The constants are \(1/2-256/64^2-1/8=5/16\) and \(72+960=1032\).

For completeness, the [quadratic source](block-normal-quadratic.md) bounds the complete bosonic and fermionic zero-point discrepancy by

\[
E_{\rm B}+e_{\rm F}
\ge-\frac{1+2\sqrt2}{g^3}
\sum_{s<t}\sum_{I<J}\|[R_I,R_J]\|_{\rm HS}^2
\ge-\frac{2(1+2\sqrt2)}{g^3}V_{\rm int}.
\tag{15}
\]

The first inequality uses the full Hessian (3). For the second, traces of block commutators vanish, so the pair norm is
\(n_t\|[A_I^{(s)},A_J^{(s)}]\|_{\rm HS}^2+n_s\|[A_I^{(t)},A_J^{(t)}]\|_{\rm HS}^2\). Summing pairs is at most \(N\sum_s\|[A_I^{(s)},A_J^{(s)}]\|_{\rm HS}^2\), exactly twice the corresponding internal potential.

Combining (14) and (15) is the nonlinear adapted-fiber theorem:

\[
\boxed{
H_{\rm B}^X+F_{\rm cross}+F_Y
\ge
\frac5{16}N_{\rm b}+F_{\rm exc}
-\frac{2(1+2\sqrt2)}{g^3}V_{\rm int}
-\frac{1032d}{\rho_{\rm f}^2},
\qquad
\max_I\|Y_I\|_{\rm op}<\frac{\rho_{\rm f}}{64}.
}
\tag{16}
\]

This retains every normal cubic and quartic term and every fermion state. The internal-curvature cost is a coefficient of order \(g^{-3}\) times the internal quartic, rather than an uncancelled energy of order \(\|A\|^2/g\). Absorbing that cost into a coherent internal Hamiltonian also requires control of the internal Yukawa term; dropping the quartic loss without that step would be invalid.

## Domain and scope

All identities and inequalities are first proved for compactly supported smooth functions on the frozen normal fiber. The cone in (16) is bounded at each fixed rank, and all matrix-valued polynomial potentials are bounded on its closure. The associated Dirichlet realizations therefore have the usual Friedrichs form domains, and compact-core approximation extends (9), (12)–(14), and (16). The constants are uniform over the stated backgrounds and are independent of a positive mass. A nonnegative scalar mass term can be retained.

The internal background can be noncommuting. Its role in the adapted normal constraint and in the full quadratic Hessian is essential: a flat normal slice defined only by the scalar block centers need not have the required cancellation, even for commuting transverse internal matrices.

This theorem does not compare a varying family of these fibers with the full BFSS kinetic operator. The induced metric, horizontal connection, exact Jacobian, gauge-compatible coordinate cover, collision region, and the eventual actual singlet trace remain separate tasks. In particular, equation (16) is not itself an internal-plus-fast physical heat-trace factorization.

The Gaussian covariance argument, exact nonlinear completion, pairwise divergence, and constants in (13)–(16) were independently rederived. The complete source passed the [final written audit](block-normal-completion-review.md), including the real and complex normalizations, Gaussian constant 36, full quadratic input, signed residual, constants 1032 and \(1+2\sqrt2\), Friedrichs closure, and frozen-fiber scope. The audit requested only a wording correction to the divergence explanation; no equation changed.
