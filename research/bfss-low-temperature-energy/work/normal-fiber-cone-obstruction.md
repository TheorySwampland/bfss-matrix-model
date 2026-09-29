# Global frozen-fiber obstruction

The small-amplitude hypothesis in the [normal-fiber comparison](normal-fiber-completion.md) cannot be removed on a fixed affine normal fiber. An explicit \(SU(3)\) fiber contains a second commuting configuration whose complete fermion ground energy exceeds, in absolute value, the zero-point energy of the bosonic Hessian restricted to that fiber. The full quartic potential does not repair the resulting negative term: normalized compact-core trial vectors have frozen energy at most \(-38R+201\) when every background root frequency is \(2R\).

The [entry](../ENTRY.md) and [problem](../input/problem.md) fix the Hamiltonian normalization. This is a counterexample for the frozen operator with its complete fermion space and Euclidean normal kinetic term. It is not a negative-energy statement about the physical BFSS singlet Hamiltonian. In particular, the fixed fiber does not contain the complete slow, angular, and Jacobian geometry of that operator. The complete proof passed an [independent audit](normal-fiber-cone-review.md), including exact symbolic checks of the commuting configuration and both planar Hessian blocks. The root's separately implemented [exact matrix certificate](check-normal-fiber-cone.py) verifies normality, the second commuting configuration, Cartan overlap, all forty-eight Hessian frequencies, and the zero-point coefficient using SymPy.

## Statement

Fix \(N=3\), so \(d=8\), and define the commuting traceless background

\[
D_1=\operatorname{diag}(-1,1,0),
\qquad
D_2=\frac1{\sqrt3}\operatorname{diag}(-1,-1,2),
\qquad D_I=0\quad(3\le I\le9).
\tag{1}
\]

Let \(\mathcal S_D\) be its real off-diagonal normal space: for each \(a<b\), the nine-component root entry obeys \((D_a-D_b)\cdot Y_{ab}=0\). Its real dimension is \(48\). For \(R\ge1\), one has \(\mathcal S_{RD}=\mathcal S_D\), and every root frequency of \(RD\) equals \(2R\).

On \(C_c^\infty(\mathcal S_D)\otimes\mathcal F_3\), consider the full frozen expression

\[
H_R^{\rm fib}
=-\frac16\Delta_Y
+\frac32\sum_{I<J}\|[RD_I+Y_I,RD_J+Y_J]\|_{\rm HS}^2
+F(RD+Y),
\tag{2}
\]

where \(F\) is the original BFSS fermion operator on all \(2^{64}\) fermion states. Let \(\lambda_{\rm fib}(R)\) be the infimum of its quadratic expression over normalized vectors in this compact core. Then

\[
\boxed{\lambda_{\rm fib}(R)\le-38R+201,\qquad R\ge1.}
\tag{3}
\]

The same upper bound applies to the spectral bottom of any global self-adjoint realization containing this operator core. The variational formulation does not assume a global semibounded Friedrichs realization outside the cone.

In particular, there is no finite background-independent constant \(C\) such that the all-amplitude fixed-fiber form obeys \(H_R^{\rm fib}\ge-Cd/\rho^2\), where \(\rho=2R\). Thus a comparison by any nonnegative excitation operator with scalar error \(Cd/\rho^2\) is also impossible globally. This failure already occurs at fixed rank and with all background frequency ratios equal to one.

## Second commuting configuration

Set

\[
Y_1^*=\begin{pmatrix}0&0&-2\\0&0&-2\\-2&-2&0\end{pmatrix},
\qquad
Y_2^*=\frac1{\sqrt3}
\begin{pmatrix}0&4&2\\4&0&-2\\2&-2&0\end{pmatrix},
\qquad Y_I^*=0\quad(I\ge3).
\tag{4}
\]

Every matrix is real symmetric and off diagonal. The root vectors of \(D_a-D_b\) are \((-2,0)\), \((-1,-\sqrt3)\), and \((1,-\sqrt3)\), for \(12,13,23\), respectively. Taking their scalar products with the corresponding entries of (4) gives zero in each case. Therefore \(Y^*\in\mathcal S_D\).

Write \(X^*=D+Y^*\). Direct multiplication gives

\[
X_1^*=\begin{pmatrix}-1&0&-2\\0&1&-2\\-2&-2&0\end{pmatrix},
\qquad
X_2^*=\frac{(X_1^*)^2-6\,1_3}{\sqrt3},
\qquad
\det(\lambda1_3-X_1^*)=\lambda(\lambda^2-9).
\tag{5}
\]

Hence \(X_1^*\) and \(X_2^*\) commute. Their joint eigenvalues are

\[
(-3,\sqrt3),\qquad (0,-2\sqrt3),\qquad (3,\sqrt3),
\tag{6}
\]

and all three joint gaps equal six. Also \(|D|^2=4\) and \(|X^*|^2=36\). The original fermion normalization therefore gives

\[
\min\sigma F(RX^*)=-8R\sum_{a<b}|X_a^*-X_b^*|=-144R.
\tag{7}
\]

Choose one normalized ground vector \(\chi_*\) of \(F(X^*)\). It remains a ground vector of \(F(RX^*)\) for every \(R>0\).

## Restricted Hessian

For \(z\in\mathcal S_D\), define

\[
(L_*z)_{IJ}=[X_I^*,z_J]-[X_J^*,z_I],
\qquad Q(z)_{IJ}=[z_I,z_J],
\qquad G=L_*^*L_*\big|_{\mathcal S_D}.
\tag{8}
\]

The adjoint and the restriction in (8) use the Euclidean normal metric. Near the second commuting point, with \(Y=RY^*+z\), the potential is exactly \(\tfrac32\|RL_*z+Q(z)\|^2\). We now compute every eigenvalue of \(G\).

First consider one spatial coordinate \(I\in\{3,\ldots,9\}\). Its allowed color matrix lies in the six-dimensional off-diagonal space for \(D\). On the complete eight-dimensional traceless Hermitian color space,

\[
\sum_{i=1}^2\|[X_i^*,h]\|_{\rm HS}^2
=36\|(1-P_*)h\|_{\rm HS}^2,
\tag{9}
\]

where \(P_*\) projects onto the joint Cartan space of \(X^*\). This follows from the equal gaps in (6). Orthonormal bases for the old and new Cartan spaces are respectively \(D_i/\sqrt2\) and \(X_i^*/(3\sqrt2)\), for \(i=1,2\). Their overlap matrix is \(\tfrac13 1_2\), because the diagonal part of \(X_i^*\) is \(D_i\). The two new Cartan vectors projected onto the old off-diagonal space are consequently orthogonal and each has squared norm \(8/9\).

It follows that the compression of \(P_*\) to that six-dimensional space has eigenvalues \(8/9\) twice and zero four times. Equation (9) therefore has restricted eigenvalues

\[
4\quad\text{twice},\qquad 36\quad\text{four times}.
\tag{10}
\]

The seven spatial coordinates \(3,\ldots,9\) give mutually orthogonal two-form outputs and are orthogonal to the planar sector. Their total frequencies are therefore two with multiplicity fourteen and six with multiplicity twenty-eight.

It remains to compute the six planar normal coordinates. In root order \(12,13,23\), choose the unit spatial normals

\[
p_{12}=(0,-1),\qquad
p_{13}=(\sqrt3/2,-1/2),\qquad
p_{23}=(\sqrt3/2,1/2).
\tag{11}
\]

For each root use the orthonormal Hermitian color generators \(S_{ab}=(E_{ab}+E_{ba})/\sqrt2\) and \(A_{ab}=i(E_{ab}-E_{ba})/\sqrt2\). The corresponding planar normal vectors are \(p_{ab}S_{ab}\) and \(p_{ab}A_{ab}\). In this basis the real and imaginary sectors are orthogonal. Substitution into \([X_1^*,z_2]-[X_2^*,z_1]\) gives their exact Gram matrices

\[
G_{\rm real}=\begin{pmatrix}12&-4&-4\\-4&12&-4\\-4&-4&12\end{pmatrix}
=16\,1_3-4\,\mathbf1\mathbf1^{\mathsf T},
\]
\[
G_{\rm imag}=12\begin{pmatrix}1&-1&1\\-1&1&-1\\1&-1&1\end{pmatrix}
=12vv^{\mathsf T},\qquad v=(1,-1,1)^{\mathsf T}.
\tag{12}
\]

Their eigenvalues are \(4,16,16\) and \(36,0,0\), respectively. Combining (10)–(12), the complete forty-eight frequencies of the restricted Hessian are

\[
\boxed{
\nu=6\ (29\text{ times}),\quad
\nu=4\ (2\text{ times}),\quad
\nu=2\ (15\text{ times}),\quad
\nu=0\ (2\text{ times}).
}
\tag{13}
\]

The quadratic bosonic zero point on this fixed fiber is thus

\[
\frac R2\sum_{\nu>0}\nu
=\frac R2(29\cdot6+2\cdot4+15\cdot2)=106R.
\tag{14}
\]

## Complete Gaussian trial

Choose orthonormal coordinates diagonalizing \(G\). In each of its forty-six positive directions, use the normalized real Gaussian of precision \(3R\nu\); in each of its two zero directions, use precision three. Let \(\phi_R(z)\) be their product, and set

\[
\Psi_R(RY^*+z)=\phi_R(z)\chi_*.
\tag{15}
\]

This is a normalized Schwartz vector on the full frozen fiber. Its kinetic plus quadratic-potential expectation equals \(106R+1/2\): the positive modes contribute (14), and the two zero modes each contribute kinetic energy \(1/4\).

The exact cubic term \(3R\operatorname{Re}\langle L_*z,Q(z)\rangle\) is odd under \(z\mapsto-z\), so its expectation vanishes. The remaining Yukawa term \(F(z)\) is also odd and has zero expectation in (15). No estimate or projection of either operator is used for these expectation identities. The full fermion constant is (7).

Every covariance eigenvalue of \(|\phi_R|^2\) is at most \(1/6\) for \(R\ge1\). In forty-eight dimensions its Gaussian fourth moment therefore satisfies

\[
\mathbb E|z|^4
=(\operatorname{Tr}\Sigma)^2+2\operatorname{Tr}\Sigma^2
\le\frac{48\cdot50}{36}=\frac{200}{3}.
\tag{16}
\]

The elementary commutator bound \(\|[A,B]\|_{\rm HS}\le2\|A\|_{\rm HS}\|B\|_{\rm HS}\) gives

\[
\|Q(z)\|^2
\le4\sum_{I<J}\|z_I\|_{\rm HS}^2\|z_J\|_{\rm HS}^2
\le2|z|^4.
\]

Thus the complete positive quartic expectation is at most \(\tfrac32\mathbb E\|Q(z)\|^2\le200\). Combining every kinetic, bosonic, and fermionic term yields

\[
\langle\Psi_R,H_R^{\rm fib}\Psi_R\rangle
\le106R+\frac12-144R+200
=-38R+\frac{401}{2}.
\tag{17}
\]

For each fixed \(R\), smooth compact cutoffs of this Schwartz vector converge in the kinetic and every polynomial multiplication expectation. After normalization, choose one such cutoff with energy increase below \(1/2\). This gives an actual compact-core vector with energy at most \(-38R+201\), proving (3).

## Consequence and scope

At the original background \(RD\), the minimum root gap is \(\rho=2R\), so \(d/\rho^2=2/R^2\). Equation (3) rules out every proposed all-amplitude fixed-fiber lower bound by a nonnegative operator minus a constant times this quantity. In particular, an unrestricted use of the nonlinear annihilators and the residual quartic cannot produce the cone theorem's global conclusion: that conclusion itself is false on this fiber.

The exact bosonic nonlinear square identity remains valid. There is no contradiction with its lower bound \(H_{\rm B}(RD)\ge48R\); the local trial's bosonic quadratic contribution is \(106R\). The failure arises when the complete fermions see the second commuting configuration with energy \(-144R\), while the kinetic space remains frozen at the original background.

The construction is outside the small-amplitude cone, and its vectors are not asserted to be physical singlet states obtained from an injective all-amplitude normal chart. The omitted geometry can therefore matter at leading order. This result blocks the all-amplitude extension of the existing fixed-fiber theorem. It does not block adaptive re-centering, a different global gauge atlas, or a proof retaining the full physical angular and slow kinetic terms.
