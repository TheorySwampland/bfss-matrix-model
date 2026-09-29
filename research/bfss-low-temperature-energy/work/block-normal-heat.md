# Block normal heat bound

This note proves an actual singlet Dirichlet heat bound on an injective adapted normal tube over a block branch with bounded internal amplitudes. It keeps every internal state and every fast excitation. The separation requirement is independent of the scalar mass. A fixed fraction of internal kinetic energy suffices here because the bounded internal Yukawa potential is paid for by a scalar cost of order \(N^2M\).

The complete [entry](../ENTRY.md) and [problem](../input/problem.md) were read. The inputs are [block normal geometry](block-normal-geometry.md), the [physical quadratic estimate](block-normal-quadratic.md), and the [nonlinear adapted-fiber theorem](block-normal-completion.md). The new steps are the horizontal Jacobian bound on the partially noncommuting branch, positivity of the block orbit-density flattening potential, and the complete physical trace comparison. No frozen internal model is identified with the physical horizontal kinetic operator.

## Statement and domain

Fix a partition \(N=n_1+\cdots+n_k\), with \(N\ge2\) and \(k\ge2\). Set

\[
d=N^2-1,\qquad q=N^2-\sum_p n_p^2,
\qquad d_A=\sum_p(n_p^2-1),
\qquad d_0=\sum_p n_p^2-1=d_A+k-1.
\tag{1}
\]

Use a chosen smooth, gauge-invariant branch of block-diagonal tuples up to conjugation. In labeled block coordinates write

\[
B_I=\bigoplus_p(c_{p,I}1_{n_p}+A_I^p),
\qquad \operatorname{Tr}A_I^p=0,
\qquad \sum_p n_pc_p=0.
\]

The branch is represented by the associated block parametrization modulo its residual group \(S(\prod_pU(n_p))\) and any finite block relabeling. Its map into the ambient matrix space is assumed embedded on the chosen region. Different decomposition branches are not silently identified at an intersection.

Let \(r\ge2\), \(0<M\le r/100\). For every pair \(p<s\), define on \(\operatorname{Hom}(\mathbb C^{n_s},\mathbb C^{n_p})\)

\[
D_I Z=B_I^pZ-ZB_I^s,
\qquad S_{ps}=\sum_I D_I^2.
\]

Assume throughout the base that

\[
S_{ps}\ge r^2 1,
\qquad \max_{I,p}\|A_I^p\|_{\rm op}<M.
\tag{2}
\]

Let \(\mathscr U\) be a gauge-invariant open subset of the normal bundle over this branch, with

\[
Y\text{ cross block},\qquad
\sum_I[B_I,Y_I]=0,
\qquad
\max_I\|Y_I\|_{\rm op}<\frac{r}{64\sqrt2}.
\tag{3}
\]

Assume separately that normal addition \(\Phi(B,Y)=B+Y\) is injective on \(\mathscr U\), and put \(\Omega=\Phi(\mathscr U)\). The shape estimate makes this map locally nonsingular. Neither (2) nor (3) is asserted to imply global branch selection or injectivity.

For the full singlet Dirichlet restriction of the prescribed Hamiltonian, every \(m,\beta>0\) satisfies

\[
\boxed{\begin{aligned}
\operatorname{Tr}_{\rm singlet}e^{-\beta H^D_{\Omega,N,m}}
\le{}&
\exp\!\left[\beta d\left(72M+\frac{2076}{r^2}\right)
+\frac{9N^2}{2e}\right]
2^{8d_0}\coth\!\left(\frac{5\beta r}{64}\right)^{8q}\\
&\times\left(4\sqrt{\frac e3}\frac M{\sqrt\beta}\right)^{9d_A}
\left[2\sinh\!\left(\frac{\beta m}{4}\right)\right]^{-9(k-1)}.
\end{aligned}}
\tag{4}
\]

A factor with exponent zero is one. The bound is uniform in the block ranks, the center amplitudes, and the positive mass. For example, joint center separation at least \(r+6M\) implies the intertwiner condition in (2), since the internal perturbation of the nine-component intertwiner has operator norm at most \(6M\). This sufficient condition is also independent of \(m\).

## Horizontal Jacobian

Let \(\mathcal L_BK=([K,B_I])_I\) on cross anti-Hermitian color matrices. The tangent space splits orthogonally into all block-diagonal variations and \(\operatorname{ran}\mathcal L_B\). The lower singular value of \(\mathcal L_B\) is at least \(r\). For a normal tuple \(Y\), let \(\mathsf S_Y\) be the shape operator and put

\[
\mathcal R=1-\mathsf S_Y,
\qquad J=\det\mathcal R,
\qquad \ell=\log J,
\qquad a=\max_I\|Y_I\|_{\rm op}.
\]

The established bounds are \(\|\mathsf S_Y\|\le10a/r\), minimality, and \(|\mathrm{II}|^2\le20Nq/r^2\). The exact metric retains the normal kinetic coefficient \(1/(2N)\); flattening \(J\) contributes a vertical scalar potential bounded below by \(-11q/r^2\) on \(a\le r/32\).

The horizontal estimate from the regular stratum extends with the same constants. To verify this without assuming commuting intertwiners, choose an orthonormal orbit frame \(U\), write \(K=\mathcal L_B^+U\), and set \(C_YK=([K,Y_I])_I\), \(W=C_YK\). The shape matrix in the block-diagonal and orbit splitting is

\[
\mathsf S_Y=
\begin{pmatrix}
0&-P_{\rm block}W\\
-W^*P_{\rm block}&-U^*W
\end{pmatrix}.
\tag{5}
\]

The adjoint Casimir therefore gives

\[
\|\mathsf S_Z\|_{\rm HS}^2\le\frac{4N}{r^2}\|Z\|^2,
\qquad
\|\nabla_Y\ell\|\le\frac{4N\|Y\|}{r^2(1-\kappa)},
\qquad \|\mathsf S_Y\|\le\kappa<1.
\tag{6}
\]

Here \(\|W\|\le b=6a/r\) and \(\|Y\|^2\le9Na^2\). Minimality is used to replace \(\mathcal R^{-1}\) by \(\mathcal R^{-1}-1\) in the derivative of its log determinant.

Along \(B+tH\), with \(H\) block diagonal, choose the orbit frame parallel, \(U^*U'=0\). Its derivative has no block-diagonal component, so it is intrinsically normal. Differentiating \(\mathcal L_BK=U\) gives exactly

\[
K'=-\mathcal L_B^+\mathcal L'_H K,
\qquad U'=(1-UU^*)\mathcal L'_H K.
\tag{7}
\]

Parallel normal transport gives \(Y'=-\mathsf S_YH=UW^*H\). The Casimir estimate \(\|\mathcal L'_H\|_{\rm HS}\le\sqrt{2N}\|H\|\) implies, with \(u=\sqrt{2N}\|H\|/r\),

\[
\|U'\|_{\rm HS}\le u,
\qquad \|Y'\|\le b\|H\|,
\qquad \|W'\|_{\rm HS}\le2bu,
\qquad \|\mathsf S_Y'\|_{\rm HS}\le(2\sqrt2+1)bu.
\tag{8}
\]

For the third bound use \(W'=C_{Y'}K-C_Y\mathcal L_B^+\mathcal L'_HK\) and \(\|C_Y\mathcal L_B^+\|=\|WU^*\|\le b\). These formulas avoid differentiation of noncommuting frequency eigenvectors.

Along orbit directions, gauge invariance gives \(\mathcal H_{[K,B]}\ell=-\langle\nabla_Y\ell,[K,Y]\rangle\). The inverse-generator frame bound \(KK^*\le r^{-2}\) and color Parseval estimate apply just as in the regular case. Combining this with (6)–(8) gives

\[
|\nabla^h\ell|^2
\le\frac{16\cdot9^2(22+8\sqrt2)}{(1-\kappa)^2}
\frac{N^3a^4}{r^6}.
\tag{9}
\]

The estimate in internal directions is a bound on the entire derivative functional applied to arbitrary \(H\); no additional tangent-dimension factor is inserted. On \(a\le r/32\), one may use \(\kappa=5/16\), yielding \(|\nabla^h\ell|^2\le N^3/(10r^2)\) and \(|\mathcal R^{-1}\nabla^h\ell|^2\le N^3/(5r^2)\). Consequently the exact flattened horizontal form obeys

\[
\boxed{
K_{\rm hor}^{J}
\ge\frac{64}{441N}\int|\mathcal H u|^2
-\frac{N^2}{40r^2}\|u\|^2
\ge\frac1{8N}\int|\mathcal H u|^2
-\frac{d}{30r^2}\|u\|^2.
}
\tag{10}
\]

The remaining connection is unitary: it consists of orthogonal normal transport and any unitary fermion-frame transport. The real Jacobian drift has been bounded explicitly.

## Coarse physical comparison

The amplitude condition gives \(\|[D_I,D_J]\|\le4M^2\). Thus the vector curvature satisfies \(\|2\mathscr C\|\le64M^2<r^2/2\), and the Clifford curvature satisfies

\[
\left\|\sum_{I<J}\Gamma^I\Gamma^J\otimes[D_I,D_J]\right\|
\le144M^2<r^2/2.
\tag{11}
\]

In particular, both the normal boson and cross-fermion excitation frequencies are at least \(r/2\). The nonlinear fiber theorem on (3) retains \((5/16)N_b+F_{\rm exc}\), with scalar error \(2064d/r^2\) and internal quartic loss \(2(1+2\sqrt2)V_{\rm int}/r^3\). Since \(r\ge2\), the remaining coefficient of \(V_{\rm int}\) is nonnegative and can be dropped.

The internal Yukawa term is bounded without using internal supersymmetry. For a rank-\(n\) block, the one-particle trace norm gives \(\|F(A)\|\le8n\sum_I\|A_I\|_1\). Hence

\[
\|F_{\rm int}(A)\|
\le72M\sum_p n_p^2\le72Md,
\tag{12}
\]

where the last inequality uses \(k\ge2\). This retains every internal fermion vector. It introduces no scalar mass denominator.

The center, internal, and normal mass terms split exactly. Drop only the last two, retaining \(Nm^2\sum_pn_p|c_p|^2/2\). Combining the fiber estimate, the vertical Jacobian cost, and (10) proves on the physical compact singlet core

\[
\widetilde H^D_{\Omega,N,m}
\ge\frac1{8N}\mathcal H^*\mathcal H
+\frac5{16}N_b(B)+F_{\rm exc}(B)
+\frac{Nm^2}{2}|C|^2-E_*,
\qquad
E_*=d\left(72M+\frac{2076}{r^2}\right).
\tag{13}
\]

Indeed, \(2064d+11q+d/30\le2076d\). All retained forms are nonnegative. The bounded scalar shift now permits closed-form passage over the entire stated base, even when its centers are unbounded. This is the step that was unavailable for an unbounded internal amplitude in the earlier physical block comparison.

## Singlet quotient and orbit density

In labeled block coordinates the tangent metric is the orthogonal sum of the flat block-diagonal metric and the cross-orbit Gram matrix. A complex pair contributes \(S_{ps}\) to the latter; its realification has determinant \((\det_{\mathbb C}S_{ps})^2\). Thus the orbit-volume density is exactly

\[
J_0(B)=\prod_{p<s}\det_{\mathbb C}S_{ps}.
\tag{14}
\]

Constants from Haar measure and finite label multiplicities are absorbed into the quotient isometry. A singlet restricts to a residual-block-equivariant section over all labeled block-diagonal coordinates, with measure \(J_0(B)\,dB\,dY\). Internal gauge orbits are still contained in the block-diagonal coordinates; they have not been replaced by singlet block traces.

Drop the positive cross-orbit derivative squares in (13). The remaining derivative is the unitary normal-fiber connection over the flat block-diagonal base. Multiply by \(J_0^{1/2}\), leaving the scalar potential

\[
V_0=\frac{\Delta_B\log J_0}{16N}
+\frac{|\nabla_B\log J_0|^2}{32N}.
\tag{15}
\]

In fact \(V_0\ge0\), also for noncommuting internal blocks. The following calculation proves this with the full center-free base Laplacian.

For one pair put \(R=S^{-1}\), \(c=n_p+n_s\), and let \(T_\alpha\) be the induced derivative of one \(D_I\) along a complete orthonormal block-diagonal color basis. Then

\[
\sum_\alpha T_\alpha^2=c1,
\qquad
\Phi(X)=\sum_\alpha T_\alpha XT_\alpha
=1_{n_p}\otimes\operatorname{Tr}_{p}X
+(\operatorname{Tr}_{s}X)\otimes1_{n_s}.
\tag{16}
\]

Transpose conventions in the right factor do not change these identities. Besides being completely positive, \(\Phi\) is positive as an operator on the Hilbert–Schmidt space:
\(\langle X,\Phi(X)\rangle_{\rm HS}=\|\operatorname{Tr}_{p}X\|_{\rm HS}^2+\|\operatorname{Tr}_{s}X\|_{\rm HS}^2\ge0\).
This latter positivity is needed below; complete positivity alone would not suffice. Local-unitary covariance gives \(\Phi[D_I,X]=[D_I,\Phi(X)]\).

Differentiating the log determinant over all nine spatial components gives

\[
\begin{aligned}
\Delta_B\log\det S
&=18c\operatorname{Tr}R
-\sum_{I,\alpha}
\|R^{1/2}\{D_I,T_\alpha\}R^{1/2}\|_{\rm HS}^2\\
&\ge18c\operatorname{Tr}R
-4\operatorname{Tr}\Phi(R)\sum_I D_IRD_I.
\end{aligned}
\tag{17}
\]

Because \(RS=SR=1\), expansion of the commutators gives

\[
\begin{aligned}
\operatorname{Tr}\Phi(R)\sum_I D_IRD_I-c\operatorname{Tr}R
&=\frac12\sum_I\operatorname{Tr}[D_I,\Phi(R)][D_I,R]\\
&=-\frac12\sum_I
\langle[D_I,R],\Phi([D_I,R])\rangle_{\rm HS}\le0.
\end{aligned}
\tag{18}
\]

The commutators are anti-Hermitian. Equations (17)–(18) prove

\[
\boxed{
\Delta_B\log J_0
\ge14\sum_{p<s}(n_p+n_s)\operatorname{Tr}S_{ps}^{-1}>0.
}
\tag{19}
\]

Removing the global scalar color direction does not alter the calculation: its induced derivative is \(T_\alpha=0\). For rank-one pairs (19) gives exactly \(28/|c_p-c_s|^2\), agreeing with the regular commuting calculation. The unitary connection contributes no additional scalar term in (15), since the real derivative pairing differentiates the fiber norm.

## Complete bundle trace

Drop \(V_0\), extend compact-core sections by zero from their actual normal Dirichlet domain to the full normal fibers over the labeled base projection \(\mathcal B\), and forget residual block and finite label conditions. These are favorable form-domain enlargements. Min–max bounds the physical trace by \(e^{\beta E_*}\) times the complete bundle trace of

\[
L_{\mathcal B}=
\frac1{8N}(\nabla^{\mathcal E})^*\nabla^{\mathcal E}
+\frac{Nm^2}{2}|C|^2
+\frac5{16}N_b(B)+F_{\rm exc}(B).
\tag{20}
\]

No multiplicative permutation factorial is introduced. The normal bundle has real dimension \(8q\), and the full fermion space is retained.

There are \(8q\) cross boson excitation modes and \(8q\) complex cross fermion modes. The remaining internal and center fermions have multiplicity \(2^{8d_0}\) after (12). From the gaps in (11),

\[
\operatorname{Tr}_{\mathcal E_B}
\exp[-\beta((5/16)N_b+F_{\rm exc})]
\le 2^{8d_0}\coth(5\beta r/64)^{8q}
=:C_{\rm f}.
\tag{21}
\]

This counts all occupations, not a fast vacuum or neutral subsector.

Use intrinsic total-level projections of a fixed isotropic oscillator on the Euclidean normal fibers, tensored with the entire fermion space. Orthogonal normal transport preserves these projections, so they define parallel finite-rank bundles. Fiber min–max bounds the compressed fast heat trace by (21), without requiring commutation with the varying-frequency fast Hamiltonian.

On each finite bundle, the finite-dimensional Feynman–Kac and Schatten Hölder argument in [regular-tube heat](regular-tube-heat.md#finite-bundle-heat-estimate) gives

\[
\operatorname{Tr}e^{-\beta L_{\mathcal B,R}}
\le C_{\rm f}\operatorname{Tr}e^{-\beta A_{\mathcal B}},
\qquad
A_{\mathcal B}=-\frac{\Delta_B}{8N}+\frac{Nm^2}{2}|C|^2.
\tag{22}
\]

Endpoint holonomy and all intermediate transports are unitary, and Hölder uses the complete fiber trace rather than its dimension. Equivalently one can use ordinary trace Golden–Thompson followed by unitary-connection kernel domination. No operator-valued exponential-order inequality is used.

The argument is performed on the original separated base. Its connection is not extended across collision points. Compact base exhaustion and the fixed-oscillator form core give strong convergence of the embedded Galerkin semigroups; trace lower semicontinuity passes (22) to the full fibers. The core argument is exactly applicable here: on each compact base set, positive fast frequencies have finite upper and positive lower bounds, and the parallel Hermite projections converge in both the oscillator and horizontal form norms. Radial normal cutoffs place finite-Hermite sections in the closure of the full-fiber comparison form (20), after the normal-domain enlargement. They are not asserted to belong to the original physical cone's Dirichlet domain. This proves trace class as part of the comparison.

## Scalar internal volume

Only the scalar Dirichlet domain is now enlarged, to all center coordinates and to the product of internal Hilbert–Schmidt balls \(\|A_I^p\|_{\rm HS}<\sqrt{n_p}M\). In orthonormal center coordinates the dimension is \(9(k-1)\), and the scalar center oscillator has frequency \(m/2\). Its trace is the last factor in (4).

For \(d_p=n_p^2-1>0\), the free diagonal kernel at kinetic coefficient \(1/(8N)\) and the ball volume give the internal factor

\[
\prod_{p:n_p\ge2}
\left[
\frac{(2Nn_pM^2/\beta)^{d_p/2}}
{\Gamma(1+d_p/2)}
\right]^9.
\tag{23}
\]

Using \(\Gamma(1+x)\ge(x/e)^x\), \(d_p\ge3n_p^2/4\), and

\[
\sum_p d_p\log(N/n_p)
\le\sum_p n_p^2\log(N/n_p)\le\frac{N^2}{e},
\]

bounds (23) by

\[
\exp\!\left(\frac{9N^2}{2e}\right)
\left(4\sqrt{\frac e3}\frac M{\sqrt\beta}\right)^{9d_A}.
\tag{24}
\]

For the last rank inequality, set \(x_p=n_p/N\) and use \(x\log(1/x)\le1/e\) together with \(\sum_px_p=1\). Thus highly unequal blocks introduce no \(N^2\log N\) cost. Combining (13), (21), (22), and (24) proves (4).

## Rank-first scope

For fixed \(M,r,\beta>0\), the only mass-dependent factor in (4) has exponent \(9(k-1)\le9(N-1)\). Its logarithm is \(O(N\log(1/m))\) as \(m\downarrow0\), and vanishes after division by \(N^2\) in the prescribed first rank limit. Every other normalized term has a finite upper bound independent of the partition and of \(m\).

The result is an actual local singlet heat theorem on the stated bounded-internal domain. It removes the old mass-dependent separation condition for this domain, while accepting the explicit \(72MN^2\) internal cost. It does not cover arbitrarily large internal amplitudes, construct a global injective decomposition, or supply IMS overlap control. A Dirichlet trace estimate also does not by itself bound the multiplication-weighted full Gibbs trace of the region. No full-sequence thermal limit or \(14/5\) law follows from this local theorem alone.

## Independent check

The complete physical theorem and its domain passage have an independent [review](block-normal-heat-review.md).

Separate reviewers checked the horizontal derivative in the parallel orbit frame, the orbit density and its Hilbert–Schmidt-positive partial-trace argument, the scalar volume and rank cancellation, and the complete fiber multiplicity and gaps. The determinant calculation was additionally checked in noncommuting finite examples with ranks \((1,1),(2,1),(2,3),(3,3)\): the commutator identity residual was below \(7.1\times10^{-17}\), and finite-difference Laplacians agreed within \(2.4\times10^{-5}\). These checks support the explicit derivations above; the final physical conclusion also requires the branch and domain hypotheses stated at the start.
