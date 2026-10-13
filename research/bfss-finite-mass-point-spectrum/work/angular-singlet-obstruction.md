# Angular singlet obstruction

## Result

Let $d=N^2-1$, $D=9d$, $a=(D-1)/2$, and let $A_\alpha$ be the angular radial-charge operator from [Radial charge profile](radial-charge-profile.md#actual-radial-operator). Its charge average is

$$
\overline A=\frac1{16}\sum_{\alpha=1}^{16}A_\alpha.
\tag{1}
$$

For every fixed $N\ge3$,

$$
\boxed{
\inf_{\substack{u\in C^\infty(S^{D-1};\mathcal F_N),\ \|u\|=1\\
u\text{ gauge and Spin}(9)\text{ singlet}}}
\langle u,\overline A u\rangle=-\infty.
}
\tag{2}
$$

Thus gauge and spatial singlet symmetry alone cannot imply positivity, or a lower bound of order $N^2$, for this expectation. The explicit gauge and spatial Casimir contributions have negative signs; additional tensor couplings remain. A free group orbit and the common negative principal Clifford vacuum give the smooth singlets proving (2).

These are arbitrary angular singlets, not actual normalizable BFSS zero states or vectors in a low spectral window. In particular, the construction does not obey the full radial charge equations. It does not conflict with the actual low-state angular tail estimate in [Angular transfer in the natural core](core-angular-transfer.md#vanishing-angular-tail-of-the-actual-low-window). This note preserves a twenty-ninth-batch derivation, without a separate review.

## Exact averaged decomposition

Use the real symmetric gamma matrices and CAR normalization

$$
\{\theta_\rho^A,\theta_\sigma^B\}=\delta^{AB}\delta_{\rho\sigma}I,
\qquad
\Gamma_{iA}(\alpha)=\sqrt2\,\theta^A(\gamma^i e_\alpha),
\qquad
C_\alpha=\sum_{i,A}n_i^A\Gamma_{iA}(\alpha).
\tag{3}
$$

Here $\gamma^{ij}=\tfrac12[\gamma^i,\gamma^j]$, and $\partial^S_{jB}$ denotes the ambient component of the spherical gradient. Contraction over the sixteen charge labels gives

$$
\boxed{
\overline A
=a-\frac18\sum_{i,j,A,B}n_i^A
\left(\delta_{ij}\,\theta^A\!\cdot\theta^B
+\theta^A\gamma^{ij}\theta^B\right)\partial^S_{jB}.
}
\tag{4}
$$

Indeed, $\sum_\alpha(\gamma^i)_{\rho\alpha}(\gamma^j)_{\sigma\alpha}=(\gamma^i\gamma^j)_{\rho\sigma}$. The diagonal scalar contribution in the first term vanishes because $n\cdot\nabla_S=0$.

Define the full color rotation generators, the spatial generators, and the traceless color tensor by

$$
\begin{aligned}
L_{AB}&=-i\sum_i(n_i^A\partial^S_{iB}-n_i^B\partial^S_{iA}),
&T_{AB}&=-i\,\theta^A\!\cdot\theta^B\quad(A<B),\\
L_{ij}&=-i\sum_A(n_i^A\partial^S_{jA}-n_j^A\partial^S_{iA}),
&S_{ij}&=-\frac i4\sum_A\theta^A\gamma^{ij}\theta^A\quad(i<j),\\
H_{ij}^{AB}&=\theta^A\gamma^{ij}\theta^B
-\frac{\delta^{AB}}d\sum_C\theta^C\gamma^{ij}\theta^C.
\end{aligned}
\tag{5}
$$

The tensor $\theta^A\gamma^{ij}\theta^B$ is symmetric in $A,B$ and antisymmetric in $i,j$. Splitting its color trace in (4) therefore yields

$$
\boxed{
\overline A
=a+\frac18\sum_{A<B}T_{AB}L_{AB}
+\frac1{2d}\sum_{i<j}S_{ij}L_{ij}
-\frac18\sum_{i,j,A,B}n_i^AH_{ij}^{AB}\partial^S_{jB}.
}
\tag{6}
$$

The first coupling involves all of $\mathfrak{so}(d)$, not only its gauge $\mathfrak{su}(N)$ subalgebra. To make the gauge part explicit, use $\operatorname{Tr}(t_At_B)=\delta_{AB}$ and $[t_A,t_B]=f_{ABC}t_C$, with the real Hermitian-matrix bracket of the coefficient convention. Put

$$
L_C^{\rm g}=\sum_{A<B}f_{CAB}L_{AB},
\qquad T_C^{\rm g}=\sum_{A<B}f_{CAB}T_{AB}.
\tag{7}
$$

Since $\sum_{A<B}f_{CAB}f_{EAB}=N\delta_{CE}$, an orthonormal basis of the orthogonal complement of the gauge subalgebra supplies operators $T_\kappa^\perp,L_\kappa^\perp$ such that

$$
\sum_{A<B}T_{AB}L_{AB}
=\frac1N\sum_C T_C^{\rm g}L_C^{\rm g}
+\sum_\kappa T_\kappa^\perp L_\kappa^\perp.
\tag{8}
$$

For a gauge and Spin(9) singlet $u$, the total generators give $L_C^{\rm g}u=-T_C^{\rm g}u$ and $L_{ij}u=-S_{ij}u$. Consequently (6) becomes, on that subspace,

$$
\boxed{\begin{aligned}
\overline A u
={}&\left(a-\frac{C_{{\rm g},F}}{8N}
-\frac{C_{{\rm Spin}(9),F}}{2d}\right)u
+\frac18\sum_\kappa T_\kappa^\perp L_\kappa^\perp u\\
&-\frac18\sum_{i,j,A,B}n_i^AH_{ij}^{AB}\partial^S_{jB}u,\\
C_{{\rm g},F}&=\sum_C(T_C^{\rm g})^2,
\qquad C_{{\rm Spin}(9),F}=\sum_{i<j}S_{ij}^2.
\end{aligned}}
\tag{9}
$$

The last two terms are not removed by the singlet equations. Equation (2) shows that their combined effect cannot be bounded below by a rank-dependent constant on all smooth singlets.

## Free orbit

Let the effective group $G=PSU(N)\times SO(9)$ act on the sphere by the adjoint color action and the spatial vector action. For $N\ge3$, it has a free orbit with a positive-dimensional local quotient.

Choose a traceless real diagonal Hermitian matrix $H$ with distinct eigenvalues and $\operatorname{Tr}H^3\ne0$. For $N=3$, one can take $H=\operatorname{diag}(-3,1,2)$. For general $N\ge3$, these conditions hold on a nonempty open subset of the traceless diagonal matrices. Choose a real symmetric Hermitian matrix $X$ whose diagonal entries vanish and whose off-diagonal entries are strictly positive. Then

$$
\operatorname{Tr}(HX)=0,
\qquad
\operatorname{Tr}X^3
=6\sum_{a<b<c}X_{ab}X_{bc}X_{ca}>0.
\tag{10}
$$

A unitary matrix commuting with $H$ is diagonal, and commuting also with $X$ forces all its diagonal phases equal. Thus the common $SU(N)$ centralizer of $H,X$ is exactly the center.

Put $m=\min(9,d)$. Complete $H,X$ to $m$ mutually orthogonal nonzero color vectors, assign them distinct positive lengths, and normalize their sum of squared lengths to one. Use these as $n_1,\ldots,n_m$, with $n_i=0$ for $i>m$. The spatial Gram matrix is diagonal, with distinct positive entries followed by zeros.

If $(g,R)$ stabilizes $n$, its spatial part preserves that Gram matrix. It acts by a sign on each of the first $m$ axes and by an orthogonal transformation on the remaining $9-m$ axes. Thus $\operatorname{Ad}_g n_i=\varepsilon_i n_i$ for $i\le m$. Invariance of the two nonzero cubic traces in (10) forces $\varepsilon_1=\varepsilon_2=1$. The common-centralizer property then forces $g$ to be central, so every active sign is positive.

For $N\ge4$, $d\ge15$ and $m=9$, leaving no unused spatial axis. For $N=3$, $d=m=8$ and there is one unused axis. Its sign must be positive because $R\in SO(9)$ and every active sign is positive. Hence the stabilizer in $G$ is trivial in both cases. In the covering group $SU(N)\times\operatorname{Spin}(9)$ the stabilizer consists only of the gauge center and the Spin(9) center.

The quotient dimension at this free orbit is

$$
(9d-1)-(d+36)=8d-37>0.
\tag{11}
$$

There are therefore nonzero tangent covectors horizontal to both symmetry orbits.

## Negative principal vacuum and central action

Fix the free point $n$ and a horizontal unit covector $\eta$, identified with a real tangent vector. In the real fermion coefficient space $\mathcal E=\mathfrak k\otimes\mathbb R^{16}$, use the two frames

$$
e_\alpha(n)^A=\sum_i n_i^A\gamma^i e_\alpha,
\qquad
p_\alpha(n,\eta)^A=\sum_i\eta_i^A\gamma^i e_\alpha.
\tag{12}
$$

They satisfy

$$
\langle e_\alpha,e_\beta\rangle
=\langle p_\alpha,p_\beta\rangle=\delta_{\alpha\beta},
\qquad
\langle e_\alpha,p_\beta\rangle
+\langle e_\beta,p_\alpha\rangle=0.
\tag{13}
$$

The last identity follows from $n\cdot\eta=0$. Hence the complex fermionic operators

$$
q_\alpha=\theta(p_\alpha)+i\theta(e_\alpha)
\tag{14}
$$

anticommute pairwise. Their coefficient span is an isotropic complex subspace of dimension $s\le16$. The ordinary Clifford Fock construction gives a nonzero common kernel. On that kernel,

$$
\theta(p_\alpha)\psi=-i\theta(e_\alpha)\psi,
\qquad
\sigma_1(A_\alpha)(n,\eta)\psi
=-2i\theta(e_\alpha)\theta(p_\alpha)\psi=-\psi.
\tag{15}
$$

The same equation holds for every real unit charge label and therefore for $\sigma_1(\overline A)$. This is the negative vacuum of the [common principal vacuum construction](radial-charge-profile.md#common-principal-vacuum).

The common kernel also contains vectors compatible with the central stabilizer. There are $8d$ complex fermionic modes in total. Extending the $s$ annihilators in (14) to a maximal isotropic basis leaves $8d-s\ge1$ unused modes, so their common kernel contains both fermion parities. The central element of Spin(9) acts on the real fermions as $-I$, and on the Clifford module as fermion parity up to a fixed overall sign. Choose the parity on which that central element acts as $+1$.

The gauge center acts trivially on this Clifford module. One way to see this is that its orthogonal coefficient representation is sixteen copies of the adjoint representation. The obstruction to descending its spin lift from $SU(N)$ to $PSU(N)$ is the adjoint loop class in $\pi_1(SO)$ multiplied by sixteen, which vanishes. Thus a nonzero vector $\psi$ in (15) can be chosen invariant under the entire central stabilizer. No additional noncentral stabilizer condition remains at the free point.

## Oscillatory singlet

A local slice through the free orbit identifies equivariant fermion sections with sections of a smooth finite-dimensional bundle over the local quotient, using the central-invariant fiber just described. Choose a real smooth quotient phase $\phi$ with differential $\eta$ at the chosen point, and extend it as an invariant phase over the orbit neighborhood.

Extend $\psi$ to a smooth equivariant section over that neighborhood. Continuity of the principal symbol permits a sufficiently small support and a smooth cutoff so that the resulting nonzero singlet amplitude $b$ satisfies

$$
\langle b(n'),\sigma_1(\overline A)(n',d\phi)b(n')\rangle
\le-c\,\|b(n')\|^2
\tag{16}
$$

throughout its support, for some $c>0$. The cutoff is supported strictly inside the slice neighborhood, so extension by zero is smooth. Normalize $\|b\|=1$ and set

$$
u_k=e^{ik\phi}b,\qquad k=1,2,\ldots.
\tag{17}
$$

Each $u_k$ is a smooth gauge and Spin(9) singlet of norm one. The exact first-order product rule gives

$$
\begin{aligned}
\overline A(e^{ik\phi}b)
&=e^{ik\phi}\left(\overline A b
+k\sigma_1(\overline A)(d\phi)b\right),\\
\langle u_k,\overline A u_k\rangle
&=\langle b,\overline A b\rangle
+k\int\langle b,\sigma_1(\overline A)(d\phi)b\rangle
\le-ck+O(1).
\end{aligned}
\tag{18}
$$

This proves (2), including the actual gauge and Spin(9) singlet restrictions, without requiring a global common-monogenic sequence.

## Scope

The construction shows that replacing the full charge system by singlet symmetry loses essential information. Its phase has nonzero angular gradient on the amplitude support, so $\|\nabla_Su_k\|$ grows linearly in $k$. Multiplying by a fixed smooth radial function supported in an annulus gives normalizable physical singlets with kinetic energy growing quadratically in $k$; these do not constitute a low-energy family.

The actual normalized ground-state profile must additionally solve the simultaneous radial equations and their polarized angular constraints. Equation (2) neither establishes a negative expectation for that profile nor rules out a useful estimate obtained from those additional equations. It excludes a symmetry-only positive Casimir argument and leaves the retained angular matrix and radial boundary problem identified in [Angular transfer in the natural core](core-angular-transfer.md#remaining-finite-radial-datum).
