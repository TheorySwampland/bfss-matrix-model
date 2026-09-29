# Dilute block

This note constructs an entropy-preserving singlet embedding of one interacting block into a separated spectator background. The spectator and interface energy densities can be made arbitrarily small before removal of the positive scalar mass. Combined with the fermion-singlet count in [gibbs-trial.md](gibbs-trial.md), the construction gives exponentially many singlets at every positive energy density and a positive pressure lower bound at every positive temperature. It does not establish a planar pressure limit, finite thermal mass removal, or the proposed black-D0 equation of state. The construction and its quantitative consequences passed an [independent review](dilute-block-review.md).

The [entry](../ENTRY.md), [complete problem](../input/problem.md), [planar comparison](planar-existence.md), [Gibbs trial](gibbs-trial.md), and [smooth-frequency construction](smooth-frequency-trial.md) were read. The argument uses the stated, unshifted Hamiltonian and its complete singlet space.

## Claim

Put

\[
\mathcal N_{N,m}(u)=\operatorname{Tr}_{\rm singlet}
\mathbf1_{[0,N^2u]}(H_{N,m}),
\qquad
p_{N,m}(\beta)=N^{-2}\log Z_{N,m}(\beta).
\]

The construction proves, for every \(0<f<1\) and \(u>(27/4)f^{7/3}\),

\[
\boxed{
\liminf_{m\downarrow0}\liminf_{N\to\infty}
N^{-2}\log\mathcal N_{N,m}(u)\ge\frac74f^2.}
\tag{1}
\]

In particular, for \(0<u\le27/4\), taking the supremum over admissible \(f\) gives

\[
\liminf_{m\downarrow0}\liminf_{N\to\infty}
N^{-2}\log\mathcal N_{N,m}(u)
\ge\frac74\left(\frac{4u}{27}\right)^{6/7}.
\tag{2}
\]

The corresponding pressure statement is

\[
\liminf_{m\downarrow0}\liminf_{N\to\infty}p_{N,m}(\beta)
\ge\sup_{0<f<1}
\left\{\frac74f^2-\frac{27\beta}{4}f^{7/3}\right\}.
\tag{3}
\]

For \(\beta\ge2/9\), optimizing at \(f=(2/(9\beta))^3\), with the endpoint interpreted as a supremum, gives

\[
\boxed{
\liminf_{m\downarrow0}\liminf_{N\to\infty}p_{N,m}(\beta)
\ge\frac{16}{531441}\,\beta^{-6}>0.}
\tag{4}
\]

All lower limits have exactly the rank-first order indicated. No pressure or entropy limit is assumed.

## Scaling

Let \(k+n=N\), \(f_N=k/N\), and \(y_N=n/N\). The inherited \(k\)-block kinetic, quartic, Yukawa, and regulator terms have coefficients \(1/(2N)\), \(N/4\), the unchanged fermion coefficient, and \(Nm^2/2\), respectively. Under the unitary boson dilation \(A=f_N^{1/3}\widetilde A\), its momentum becomes \(P_A=f_N^{-1/3}P_{\widetilde A}\). Term by term,

\[
H^{\rm internal}_{k;N,m}
\cong f_N^{1/3}H_{k,m/f_N^{1/3}}.
\tag{5}
\]

The exponent \(7/3\) is the product of the block rank fraction \(f_N^2\) and the energy scale \(f_N^{1/3}\).

For the active block use the radial boson Gaussian with kinetic mass \(N\) and frequency

\[
\omega_N=2f_N^{1/3}.
\]

Tensor it with the entire space \(\mathcal F_{s,k}\) of eight-species adjoint fermion singlets. Its dimension \(M_k\) obeys

\[
\liminf_{k\to\infty}k^{-2}\log M_k\ge7/4
\tag{6}
\]

by the explicit positive character integral in [gibbs-trial.md](gibbs-trial.md#exponential-singlet-count). Before localization its internal Hamiltonian compression is scalar, with energy

\[
E_A=(k^2-1)\left[
\frac94\left(\omega_N+\frac{m^2}{\omega_N}\right)
+\frac{9k}{N\omega_N^2}\right].
\tag{7}
\]

Thus, when \(f_N\to f\in(0,1)\),

\[
N^{-2}E_A\longrightarrow
\frac{27}{4}f^{7/3}+\frac98m^2f^{5/3}.
\tag{8}
\]

The active Yukawa compression vanishes because the common boson density is even in every matrix coordinate.

## Spectral coordinate and exact singlet embedding

Distinguish \(X_1\). On a region with two ordered spectral clusters write

\[
D=X_1^{\rm frame}
=\operatorname{diag}\left(
A_1-\frac nN r1_k,
B_1+\frac kN r1_n\right),
\qquad \operatorname{Tr}A_1=\operatorname{Tr}B_1=0.
\tag{9}
\]

The corresponding relative coordinate in an orthonormal traceless basis is \(h=\sqrt{kn/N}\,r\). Thus the flat block-diagonal Laplacian below is \(\Delta_D=\Delta_{A_1}+\Delta_{B_1}+N(kn)^{-1}\partial_r^2\). Let \(G=SU(N)\), \(K=S(U(k)\times U(n))\). If \(a_i,b_j\) denote the eigenvalues of \(A_1,B_1\), put

\[
\delta_{ij}=r+b_j-a_i,
\qquad
\Delta_c(D)=\prod_{i=1}^k\prod_{j=1}^n\delta_{ij}>0.
\tag{10}
\]

The partial spectral decomposition has measure

\[
dX_1=c_{N,k}\Delta_c(D)^2\,dD\,d\mu(G/K),
\tag{11}
\]

where \(dD=dA_1\,dB_1\,dh\) is the flat block-diagonal measure. Its constant will cancel and need not be estimated.

For a \(K\)-equivariant reduced vector \(F(D,Y_2,\ldots,Y_9)\), define

\[
\Psi(gDg^{-1},gY_2g^{-1},\ldots)
=c_{N,k}^{-1/2}\Delta_c(D)^{-1}U_F(g)F(D,Y_2,\ldots).
\tag{12}
\]

Equivariance makes this independent of the representative of \(gK\); it is an exact \(SU(N)\) singlet. Equation (11) gives

\[
\langle\Psi_i,\Psi_j\rangle=\langle F_i,F_j\rangle.
\tag{13}
\]

This is an isometry, not projection of a fixed-block density matrix. It preserves the full number of mutually orthogonal active fermion labels.

### Jacobian cancellation

The cross Vandermonde is harmonic for the flat block-diagonal Laplacian:

\[
\Delta_D\Delta_c=0.
\tag{14}
\]

To verify this, diagonalize inside the blocks only for the calculation. If \(\Delta_k,\Delta_n\) are their internal Vandermondes, the Hermitian-matrix radial Laplacian gives

\[
\Delta_D\Delta_c
=(\Delta_k\Delta_n)^{-1}
\Delta_{\rm eig}(\Delta_k\Delta_n\Delta_c)
=(\Delta_k\Delta_n)^{-1}\Delta_{\rm eig}\Delta_N=0.
\]

The internal and full Vandermondes are harmonic: the Laplacian of an alternating polynomial is alternating of degree two lower, and an alternating polynomial of degree below the Vandermonde is zero. The omitted global trace coordinate acts trivially. The polynomial identity extends through internal eigenvalue coincidences.

For compactly supported \(F\) away from the cluster boundary, integration by parts therefore gives the componentwise identity

\[
\int\Delta_c^2\left|\nabla_D(\Delta_c^{-1}F)\right|^2dD
=\int|\nabla_DF|^2dD.
\tag{15}
\]

There is no scalar Jacobian potential. Ordinary envelope and cutoff derivatives remain on the right.

The remaining \(X_1\) kinetic contribution is the cross-orbit term

\[
T_{\rm orbit}
=\frac1{2N}\int\sum_{i,j,\sigma=1,2}
\delta_{ij}^{-2}
\left\|(Q_B(t_{ij}^{\sigma})+Q_F(t_{ij}^{\sigma}))F\right\|^2.
\tag{16}
\]

Here \(t_{ij}^1=(E_{ij}+E_{ji})/\sqrt2\), \(t_{ij}^2=-i(E_{ij}-E_{ji})/\sqrt2\); \(Q_B\) acts on the eight transverse matrices and \(Q_F\) on all fermions. The formula follows by inverting \(K\mapsto i[K,D]\) on the off-diagonal tangent space. It uses no lower bound on eigenvalue gaps inside either block.

## Reduced trial family

Take \(k=\lfloor fN\rfloor\), with \(f\in(0,1)\) fixed. The limits below only use ranks for which \(k,n\ge2\).

* The active block has the Gaussian and fermion labels of (7). Its \(A_1\) Gaussian is multiplied by a common, even, conjugation-invariant cutoff supported on \(\|A_1\|_{\rm op}\le M\), where \(M\) is fixed and sufficiently large for this \(f\). Normalize this common boson factor once. Orthogonality of the fermion labels is unchanged.
* The spectator \(B_1\) has normalized Gaussian amplitude proportional to \(\exp[-n\operatorname{Tr}B_1^2/(2L^2)]\), multiplied by a common even cutoff supported on \(\|B_1\|_{\rm op}\le C_0L\). Its eight transverse matrices and fermions use the smooth-frequency state with \(\Omega_B=(\operatorname{ad}_{B_1}^2+a^2)^{1/2}\), with the positive Hermitian commutator convention of [smooth-frequency-trial.md](smooth-frequency-trial.md). The transverse kinetic mass is \(N\), so their precision is \(N\Omega_B\).
* The relative coordinate \(r\) has a real normalized smooth amplitude supported in \([R-1,R+1]\), symmetric about \(R\), with \(\langle(r-R)^2\rangle\le1\) and bounded \(r\)-derivative norm. Each of the eight transverse relative coordinates has oscillator frequency \(a\), and the relative fermions use a fixed vacuum.
* Each cross-block transverse matrix coordinate has constant oscillator frequency \(R\), hence variance \(1/(2NR)\) per real coordinate. The cross fermions use the exact ground vector for \(\Gamma^1\otimes\operatorname{ad}_{D}\). Since every cross gap is positive, its occupied one-particle subspace is constant in this frame. It is independent of \(A_1,B_1,r\).

The cross ground vector is \(K\)-invariant. For example, choose a spin complex structure commuting with \(\Gamma^1\). Four complex species fill each orientation of \(\operatorname{Hom}(\mathbb C^k,\mathbb C^n)\); their opposite determinant characters cancel. Its energy is exactly

\[
E_{F,c}=-8\sum_{ij}\delta_{ij}=-8knr.
\tag{17}
\]

The spectator factor is equivariant by the smooth-frequency construction, and the active fermions are \(SU(k)\) singlets. The complete reduced family therefore satisfies the requirement of (12).

Choose

\[
R-1-M-C_0L\ge R/2=:g>0.
\tag{18}
\]

It follows that the full reduced support lies inside the separated chart and every cross gap is at least \(g\). The vector extended by zero outside this support lies in the full Hamiltonian form domain. Lipschitz invariant operator-norm cutoffs can be approximated in that domain by invariant smooth cutoffs. At fixed parameters every matrix moment and derivative needed here is finite.

### Cutoff estimate

At fixed \(f,L\), the active and spectator Gaussian operator-norm tails beyond sufficiently large constant multiples of their spectral widths are exponentially small in \(k\) and \(n\), respectively. An elementary proof takes a fixed fine net on the complex unit sphere, bounds \(\|A\|_{\rm op}\) by twice the maximum of \(|v^*Av|\) over that net, and applies the scalar Gaussian tail; the net has \(\exp(O(k))\) points and each tail has \(\exp(-cM^2k)\) decay. The traceless projection does not increase the variance of \(v^*Av\).

Choose cutoffs equal to one on a smaller operator-norm ball and with bounded Lipschitz constants. Their normalization tends to one exponentially. Gaussian polynomial moments control the removed kinetic, radius, and quartic integrals; the cutoff-gradient terms are also supported on an exponentially small event. Therefore the active energy compression differs from (7) by \(o(N^2)\), uniformly over the active fermion label. The spectator cutoff changes its kinetic envelope by \(o(N^2)\) and multiplies each nonnegative conditional interaction estimate by \(1+o(1)\). These statements are at fixed \(f,L,a,R,m\), as required by the order of limits.

## Angular estimate

At fixed \(D\), all eight transverse boson factors are real centered Gaussians with the same precision operator \(NW\). On the active, spectator, relative, and cross color subspaces, respectively,

\[
W=\omega_N1,\quad \Omega_B,\quad a1,\quad R1.
\]

On the localized support, for sufficiently large \(R\),

\[
w_{\min}=\min(a,\omega_N),
\qquad w_{\max}\le R,
\qquad \kappa=w_{\max}/w_{\min}\le R/\min(a,\omega_N).
\tag{19}
\]

For one normalized Gaussian \(b_W\), and \(C_t=i[t,\cdot]\), direct differentiation gives

\[
\|Q_B(t)b_W\|^2
=\frac18\operatorname{Tr}
\bigl(W^{-1}[C_t,W]W^{-1}[C_t,W]\bigr)
\le\frac\kappa8\|C_t\|_{\rm HS}^2.
\tag{20}
\]

Indeed, in an eigenbasis of \(W\), its coefficient is \((w_r-w_s)^2/(8w_rw_s)\), bounded by \(\kappa/8\). The adjoint completeness identity gives \(\sum_t\|C_t\|_{\rm HS}^2=2N(N^2-1)\). The eight Gaussian factors have zero individual charge expectation, so their derivative metrics add. Consequently

\[
\sum_{t\ {\rm cross}}\|Q_B(t)b_W^{\otimes8}\|^2
\le2\kappa N(N^2-1).
\tag{21}
\]

One may bound the fermion charge without using a special fast-state identity. In the exterior realization with eight complex adjoint species, every torus weight has coordinates \(\lambda_i\in[-8(N-1),8(N-1)]\) and \(\sum_i\lambda_i=0\). Every highest weight is an actual weight. With \(\operatorname{Tr}(t^at^b)=\delta_{ab}\), the quadratic Casimir is \(\sum_i\lambda_i(\lambda_i+N+1-2i)\), bounded above by \(72N(N-1)^2\le72N^3\). Thus on the entire fermion space,

\[
\sum_{t\ {\rm cross}}Q_F(t)^2\le72N^3.
\tag{22}
\]

The boson–fermion cross term in (16) vanishes: at fixed \(D\), the fermion vector is independent of the transverse bosons and \(\langle b_W,Q_B(t)b_W\rangle=0\). Equations (16), (18), (21), and (22) prove the conservative bound

\[
\boxed{
\frac{\langle T_{\rm orbit}\rangle}{N^2}
\le\frac{\kappa+36}{g^2}
\le\frac4{R\min(a,\omega_N)}+\frac{144}{R^2}.}
\tag{23}
\]

The stronger compressed identity \(\sum_{t\ {\rm cross}}Q_F(t)^2=8Nkn\) on the polarized cross ground sector is unnecessary for (23). The bound used here is valid for arbitrary spectator and active fermion labels.

## Energy estimate

Write \(d_k=k^2-1\), \(d_n=n^2-1\), and let

\[
R_B=\Omega_B^{-1},\qquad
\mathcal B_B=\sum_{i=1}^n\left(\sum_{j=1}^n
[(b_i-b_j)^2+a^2]^{-1/2}\right)^2-\frac n{a^2}.
\]

Without its harmless cutoff, the spectator's exact inherited energy is

\[
E_B=
\frac{nd_n}{4NL^2}+\frac{Nm^2d_nL^2}{4n}
+2(a^2+m^2)\mathbb E\operatorname{Tr}R_B
+\frac8N\mathbb E\mathcal B_B.
\tag{24}
\]

The same smooth-frequency cancellation, quartic Wick contraction, and derivative metric as in the original trial prove (24); only the longitudinal Gaussian scale has changed from kinetic mass \(n\) to \(N\).

For fixed \(a,L\), define

\[
b(a,L)=\frac{2\sqrt2}{\pi L}
\operatorname{arsinh}\left(\frac{\sqrt2L}{a}\right).
\]

The Gaussian inverse-gap estimate gives

\[
\limsup_{N\to\infty}\frac{E_B}{N^2}
\le\frac{y^3}{4L^2}+\frac{ym^2L^2}{4}
+2y^2(a^2+m^2)b(a,L)+8y^3b(a,L)^2,
\qquad y=1-f.
\tag{25}
\]

The cutoff estimate preserves this upper bound.

### Cross quadratic term

The constant cross frequency \(R\) is deliberately different from the exact variable cross gap. Its transverse kinetic energy is \(4knR\), and its \(X_1\) commutator energy is \((4/R)\sum_{ij}\delta_{ij}^2\). Since the block traces vanish,

\[
\sum_{ij}\delta_{ij}^2
=knr^2+n\operatorname{Tr}A_1^2+k\operatorname{Tr}B_1^2.
\]

Adding (17) and the cross scalar regulator gives the exact nonnegative remainder

\[
E_{c,2}=
\frac{4kn}{R}\langle(r-R)^2\rangle
+\frac4R\left(n\langle\operatorname{Tr}A_1^2\rangle
+k\langle\operatorname{Tr}B_1^2\rangle\right)
+\frac{4knm^2}{R}.
\tag{26}
\]

There is no block-radial derivative energy from this cross dressing: its boson and fermion factors are constant in the block frame.

The Gaussian radii and the cutoff estimate imply

\[
\limsup_{N\to\infty}\frac{E_{c,2}}{N^2}
\le\frac{4fy}{R}
+\frac2R\left(\frac{yf^2}{\omega}+fyL^2\right)
+\frac{4fym^2}{R},
\qquad \omega=2f^{1/3}.
\tag{27}
\]

### Cross transverse quartic term

For \(I=2,\ldots,9\), split

\[
Y_I=\operatorname{diag}(A_I,B_I)+q_It_0+Z_I,
\qquad
t_0=\operatorname{diag}\left(\sqrt{\frac n{kN}}1_k,
-\sqrt{\frac k{nN}}1_n\right).
\]

The signs of \(t_0\) do not matter for its squared contribution. Conditional on the block coordinates, each \(Z_I\) has isotropic cross covariance \(1/(2NR)\). All odd cross-Gaussian terms vanish. For fixed traceless \(A,B\),

\[
\mathbb E\|[\operatorname{diag}(A,B)+qt_0,Z_I]\|_{\rm HS}^2
=\frac1{NR}\left(n\operatorname{Tr}A^2+k\operatorname{Tr}B^2+Nq^2\right).
\tag{28}
\]

There are fourteen appearances of each block matrix among the two mixed terms in the 56 ordered unequal transverse pairs. The mixed quartic expectation is consequently

\[
E_{c,\rm mix}
=\frac{14}{R}\left[
\frac{nd_k}{N\omega_N}
+\frac{k}{N}\mathbb E\operatorname{Tr}R_B+\frac1a\right].
\tag{29}
\]

The purely cross quartic expectation is exactly

\[
E_{c,4}=\frac{7kn}{R^2}.
\tag{30}
\]

These are the eight-matrix versions of the Wick identities in [planar-existence.md](planar-existence.md#wick-calculation). Therefore

\[
\limsup_{N\to\infty}\frac{E_{c,\rm mix}+E_{c,4}}{N^2}
\le\frac{14}{R}\left(\frac{yf^2}{\omega}+fy^2b(a,L)\right)
+\frac{7fy}{R^2}.
\tag{31}
\]

The cross Yukawa terms involving transverse matrices have zero expectation because their boson factors are centered and independent of all fermions. This is valid for every matrix element between active fermion labels. The internal active \(X_1\) Yukawa compression remains zero by its even cutoff.

### Relative mode

The longitudinal relative kinetic term is \(-\partial_r^2/(2kn)\), giving \(O((kn)^{-1})\). The eight relative transverse modes have total oscillator-plus-regulator energy \(2(a+m^2/a)\). These are \(o(N^2)\) at fixed parameters. The longitudinal scalar potential contributes

\[
E_{\rm center,m}=\frac{knm^2}{2}\langle r^2\rangle
\le\frac{knm^2}{2}(R+1)^2.
\tag{32}
\]

Its interaction with the cross matrices is already included in (29).

## Parameter limit and spectral count

The exact isometry maps \(M_k\) orthogonal reduced vectors to an \(M_k\)-dimensional singlet trial space. Equations (8), (23), (25), (27), (31), and (32) bound the Hamiltonian compression uniformly on that entire space, not only on a chosen basis vector.

First fix \(f\in(0,1)\), then choose

\[
a=L^{-1/2},\qquad R=L^3,
\tag{33}
\]

with \(L\) sufficiently large to satisfy (18) and (19). At zero mass the spectator upper bound in (25) tends to zero. The angular bound (23) is \(O(L^{-5/2})\); the largest cross term is the spectator longitudinal radius contribution \(O(L^2/R)=O(L^{-1})\). Every other displayed interface term also tends to zero.

For any \(\varepsilon>0\), choose this finite \(L\) so that all zero-mass errors are below \(\varepsilon/2\). At these fixed parameters choose \(m_0>0\) so that the mass-dependent terms, including \(m^2(R+1)^2\), are below \(\varepsilon/2\) for \(0<m<m_0\). All parameters are independent of \(N\). The cutoff remainders then vanish as \(N\to\infty\), and

\[
\limsup_{N\to\infty}\frac1{N^2}
\left\|H_{N,m}^{\rm compression}\right\|
\le\frac{27}{4}f^{7/3}+\varepsilon
\qquad(0<m<m_0).
\tag{34}
\]

Here compression denotes the finite-dimensional form compression; its positivity follows from the full singlet Hamiltonian. The min-max principle gives at least \(M_k\) eigenvalues below any strictly larger threshold. Equation (6) proves (1). Equations (2)–(4) follow by taking suprema and retaining these eigenvalues in the ordinary heat trace.

This establishes a low-energy entropy lower bound. Its exponent \(6/7\) is a feature of this dilute Gaussian block construction. It neither predicts the sharp entropy exponent nor supplies an upper bound or the requested exact low-temperature coefficient.
