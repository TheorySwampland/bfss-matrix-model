# Abelian vacuum compression

This note proves a physical two-sided fast-vacuum reset comparison on a regular one-matrix spectral chart. The exact upper compression retains the complete gauge-orbit kinetic term, and the lower bound absorbs the off-diagonal Yukawa term into boson excitation energy without a zero-point loss. All transverse Cartan coordinates and Cartan fermions remain quantum slow variables. The chosen vacuum depends only on the first matrix; its explicit energy cost measures the departure from collinear centers. The result supplies the energy hypothesis of [local thermal reset](local-thermal-reset.md) for this chart. The fully separated singleton chart has vanishing rank-first Gibbs weight, so this is a controlled local prototype, not a resolution of the thermal proposition. The [entry](../ENTRY.md) was read in full.

## Exact spectral chart

Use an orthonormal Hermitian color basis, with \(\operatorname{Tr}(t_at_b)=\delta_{ab}\), and write

\[
X_1=\operatorname{diag}(\lambda_1,\ldots,\lambda_N),\qquad
X_r=\operatorname{diag}(y_{r1},\ldots,y_{rN})+Z_r,
\quad r=2,\ldots,9,
\]

where \(Z_r\) has zero diagonal and all diagonal vectors have zero sum. Work in the chamber \(\lambda_1<\cdots<\lambda_N\), away from its boundary. Put

\[
\delta_{ij}=\lambda_j-\lambda_i>0\quad(i<j),\qquad
b_{ij}=(y_{2i}-y_{2j},\ldots,y_{9i}-y_{9j}),
\qquad \Omega_{ij}=\sqrt{\delta_{ij}^2+s}.
\]

Multiplication by the positive Vandermonde on this chamber turns the spectral measure into flat \(d\lambda\). The other eight matrices retain their original flat measures. The remaining constraint is simultaneous Cartan invariance of the fast bosons and fermions. Let \(G_{Y,a}\) generate conjugation of those eight matrices and let \(G_{F,a}\) be the original fermion gauge generator. The exact singlet kinetic form is

\[
\boxed{
\mathfrak t[\Psi]=\frac1{2N}\left\{
\|\nabla_\lambda\Psi\|^2+
\sum_{r=2}^9\|\nabla_{Y_r}\Psi\|^2+
\sum_{i<j}\frac{
\|(G_{Y,t^x_{ij}}+G_{F,t^x_{ij}})\Psi\|^2+
\|(G_{Y,t^y_{ij}}+G_{F,t^y_{ij}})\Psi\|^2}
{\delta_{ij}^2}\right\}.
}
\tag{1}
\]

Here \(t^x_{ij}=(E_{ij}+E_{ji})/\sqrt2\) and \(t^y_{ij}=(-iE_{ij}+iE_{ji})/\sqrt2\). Equation (1) follows directly by resolving each off-diagonal tangent of \(X_1\) into its eigenvector rotation. That rotation acts simultaneously on \(Y\) and on the fermion spin space. The scalar radial Vandermonde potential is zero because the Vandermonde is harmonic. Thus (1) contains the full original metric; it is not obtained by discarding gauge derivatives. Compact support away from the chamber wall is enough for its form interpretation.

## Physical embedding

For every positive root, take the normalized Gaussian in its sixteen real transverse boson coordinates with precision \(N\Omega_{ij}\). Let \(B_\lambda(Z)\) denote their product. Choose the fast fermion Slater vacuum \(\omega\) that fills the eight negative modes of the collinear root operator \(\Gamma^1(\lambda_i-\lambda_j)\). The signs are fixed on the chamber, so this fermion vector is independent of \(\lambda\). It has zero residual Cartan charge: each root fills eight of its sixteen complex modes.

For a slow wavefunction \(\phi(\lambda,y)\) valued in the Cartan-fermion space, define

\[
(I\phi)(\lambda,y,Z)=B_\lambda(Z)\,\omega\otimes\phi(\lambda,y).
\tag{2}
\]

The embedding is isometric, and its image is physical. Equivariance reconstructs the full singlet wavefunction from the spectral chart. A slow density \(\eta_{\rm s}\) can therefore be embedded as \(I\eta_{\rm s}I^*\), without discarding retained Cartan fermions. The associated reset is \(\mathcal R\eta=I(\operatorname{Tr}_{\rm f}\eta)I^*\), using the fixed spectral-chart fast coordinates. Its entropy is exactly \(S(\operatorname{Tr}_{\rm f}\eta)\).

A slow cutoff in \(\lambda,y\) is preserved. A cutoff in \(Z\) is not preserved by the Gaussian. A global trial state may release that fast support condition whenever the upper compression is valid on its image; truncation is needed only if a later argument requires the output to retain the tube support. The comparison below requires no fast tube.

## Exact kinetic compression

Write

\[
D_{ij,r}=\partial_{y_{ri}}-\partial_{y_{rj}},\qquad
T_{\rm s}=-\frac1{2N}(\Delta_\lambda+\Delta_y),
\qquad
s_i=\sum_{j\ne i}\Omega_{ij}^{-1}.
\]

The radial Gaussian metric gives

\[
V_{\rm rad}=\frac2N\sum_{i<j}\frac{\delta_{ij}^2}{\Omega_{ij}^4}.
\tag{3}
\]

Indeed, one root has Gaussian metric \(2(d\log\Omega_{ij})^2\), and \(|\nabla_\lambda\delta_{ij}|^2=2\). The scalar Berry connection vanishes.

For either real generator of root \(ij\), the part of \(G_Y\) mixing two off-diagonal root spaces has squared vacuum norm

\[
q^{\rm B}_{ij}=2\sum_{k\ne i,j}
\frac{(\Omega_{ik}-\Omega_{jk})^2}{\Omega_{ik}\Omega_{jk}}.
\tag{4}
\]

For each intermediate \(k\), the adjoint rotation consists of two real two-dimensional rotations of strength \(1/\sqrt2\). The Gaussian metric of a real rotation with strength \(a\), between frequencies \(u,v\), is \(a^2(u-v)^2/(4uv)\). Multiplying the two rotations by the eight spatial species proves (4).

The fermionic squared norm is also scalar on the entire retained Cartan-fermion space:

\[
P_\omega G_{F,t^x_{ij}}^2P_\omega
=P_\omega G_{F,t^y_{ij}}^2P_\omega
=q^{\rm F}_{ij}P_\omega,
\qquad q^{\rm F}_{ij}=8(j-i).
\tag{5}
\]

The more general commuting-center formula, before specializing to the collinear vacuum, is

\[
q^{\rm F}_{ij}=8+4\sum_{k\ne i,j}(1-n_{ik}\cdot n_{jk}),
\qquad n_{ij}=\frac{c_i-c_j}{|c_i-c_j|}.
\tag{6}
\]

The constant eight comes from the retained Cartan difference \(\theta_i-\theta_j\), whose sixteen Majoranas have anticommutator \(2\delta_{\alpha\beta}\), contracted with the symmetric rank-eight occupied-spin projector. Each intermediate root contributes the overlap \(4(1-n_{ik}\cdot n_{jk})\). In the collinear case only indices strictly between \(i\) and \(j\) contribute, each contributing eight. In particular, residual neutrality does not set the non-Cartan gauge variance to zero. Also \(P_\omega G_{F,a}P_\omega=0\), so all cross terms with the bosonic orbit operator vanish.

The part of the orbit generator mixing Cartan and off-diagonal bosons gives the positive slow differential form

\[
\mathfrak a[\phi]=\frac1{2N^2}\sum_{i<j}\sum_{r=2}^9
\int\frac{
|(D_{ij,r}+N\Omega_{ij}b_{ij,r})\phi|^2}
{\delta_{ij}^2\Omega_{ij}}\,d\lambda\,dy.
\tag{7}
\]

For example, the real generator maps the relevant diagonal difference to one off-diagonal real coordinate, and maps that coordinate back to minus the diagonal difference. Acting on \(B_\lambda\phi\) gives that coordinate times \((D_{ij,r}+N\Omega_{ij}b_{ij,r})\phi\). Its variance is \((2N\Omega_{ij})^{-1}\). The second real generator gives an equal contribution. Gaussian parity kills cross terms between this linear expression and (4).

Consequently the exact compression of (1) is

\[
\boxed{
\langle I\phi,T I\phi\rangle
=\langle\phi,T_{\rm s}\phi\rangle
+\int\left[4\sum_{i<j}\Omega_{ij}+V_{\rm rad}+
\frac1N\sum_{i<j}\frac{q^{\rm B}_{ij}+q^{\rm F}_{ij}}{\delta_{ij}^2}\right]|\phi|^2
+\mathfrak a[\phi].
}
\tag{8}
\]

The term \(4\sum_{i<j}\Omega_{ij}\) is the flat fast-boson kinetic energy. The identity includes the full gauge charge and all slow-derivative terms. It is stronger than evaluating a vacuum derivative only along the collinear locus.

## Rank bound

Assume \(\delta_{ij}\ge R\) and \(0\le s\le R^2\). The Lipschitz property of \(u\mapsto\sqrt{u^2+s}\) gives

\[
V_{\rm rad}+\frac1N\sum_{i<j}\frac{q^{\rm B}_{ij}}{\delta_{ij}^2}
\le\frac1N\sum_i s_i^2\le\frac{(N-1)^2}{R^2}.
\tag{9}
\]

The fermion term obeys

\[
\frac1N\sum_{i<j}\frac{q^{\rm F}_{ij}}{\delta_{ij}^2}
\le\frac{4(N-1)^2}{R^2}.
\tag{10}
\]

A sharper explicitly collinear bound uses successive gaps at least \(R\):

\[
\frac8N\sum_{i<j}\frac{j-i}{\delta_{ij}^2}
\le\frac8{R^2}\left(H_{N-1}-\frac{N-1}{N}\right),
\tag{11}
\]

with equality for uniformly spaced eigenvalues. Thus the coarse \(O(N^2/R^2)\) estimate is uniform but is not sharp on the fully ordered separated chart.

Let \(T_y=-(2N)^{-1}\Delta_y\) and \(W_y=(N/2)\sum_{r,i}y_{ri}^2\). The identity \(\sum_{i<j}|D_{ij,r}\phi|^2=N\sum_i|\partial_{y_{ri}}\phi|^2\) on traceless coordinates and \(|u+v|^2\le2|u|^2+2|v|^2\) imply

\[
\boxed{
\mathfrak a[\phi]\le\frac2{R^3}\langle T_y\rangle_\phi
+\frac{2\sqrt2}{R}\langle W_y\rangle_\phi.
}
\tag{12}
\]

The slow kinetic expectation on the right is preserved by the fixed-coordinate partial trace. It is not an uncontrolled derivative of a moving Fock-space trivialization.

## Full Hamiltonian compression

Put \(W_{\rm c}=(N/2)(|\lambda|^2+|y|^2)\). For the regulated original Hamiltonian, all cubic bosonic and off-diagonal Yukawa expectations vanish. Wick contraction gives

\[
\langle V_{\rm transverse\ quartic}\rangle_{\rm f}
=\frac7N\sum_i s_i^2,
\qquad
\langle V_{\rm transverse\ center}\rangle_{\rm f}
=\frac72\sum_{i<j}\frac{|b_{ij}|^2}{\Omega_{ij}}.
\tag{13}
\]

The first identity uses the zero-diagonal covariance \(\mathbb E(Z_{ij}Z_{kl})=(2N\Omega_{ij})^{-1}\delta_{il}\delta_{jk}\), with \(\Omega_{ii}^{-1}=0\). The frozen quadratic boson and fermion terms have nonnegative energy

\[
E_0=8\sum_{i<j}(\Omega_{ij}-\delta_{ij})
\le4s\sum_{i<j}\delta_{ij}^{-1}.
\tag{14}
\]

Combining these exact formulas,

\[
\begin{aligned}
\langle I\phi,H_s I\phi\rangle={}&
\langle\phi,(T_{\rm s}+sW_{\rm c})\phi\rangle+\mathfrak a[\phi]\\
&+\int\left[E_0+V_{\rm rad}
+\frac1N\sum_{i<j}\frac{q^{\rm B}_{ij}+q^{\rm F}_{ij}}{\delta_{ij}^2}
+\frac7N\sum_i s_i^2
+\frac72\sum_{i<j}\frac{|b_{ij}|^2}{\Omega_{ij}}\right]|\phi|^2.
\end{aligned}
\tag{15}
\]

In particular, with an absolute constant \(C\), the exact upper compression satisfies

\[
\boxed{
I^*H_sI\le T_{\rm s}+sW_{\rm c}
+\frac2{R^3}T_y+\frac{C}{R}W_y
+CN^2\left(R^{-2}+sR^{-1}\right).
}
\tag{16}
\]

Alternatively, a slow support condition \(\max_{i,j}|b_{ij}|\le B\) replaces the position error by \(CN^2 B^2/R\). Hence a tube around collinear centers with \(B=o(\sqrt R)\) has a decaying potential compression error per \(N^2\), in addition to the small slow kinetic coefficient.

## Input lower bound

The collinear comparison admits a direct lower bound on the entire fast space, so no fast tube is required. Let \(K_{\rm b}\) be the sum of the \(\Omega_{ij}\)-frequency boson excitation operators, let \(K_{\rm f}=F_\lambda+8\sum_{i<j}\delta_{ij}\) be the nonnegative collinear fermion excitation operator, and put \(K=K_{\rm b}+K_{\rm f}\). These operators depend on \(\lambda\), but act in the fixed chart fast space. The exact Hamiltonian decomposes as

\[
H_s=T_{\rm s}+sW_{\rm c}+T_{\rm orbit}
+K_{\rm b}+K_{\rm f}+E_0+V_{\perp\perp}+F_y+F_Z,
\]

where \(T_{\rm orbit}\ge0\), \(E_0\ge0\), and the full transverse commutator potential \(V_{\perp\perp}\ge0\). The last positivity holds before splitting that potential into quadratic, cubic, and quartic terms.

Write \(F_Z=\sum_A z_AB_A\), where \(A\) ranges over transverse off-diagonal real matrix coordinates and \(B_A\) is the actual fermion Yukawa coefficient. The established [color Casimir bound](free-fermion-insertion.md#word-gram-bound) is \(\sum_{I,a}B_{Ia}^2\le240N(N^2-1)\). Since the displayed subset is positive, the same upper bound applies to \(\sum_A B_A^2\). For the appropriate root frequency,

\[
z_A=\frac{a_A+a_A^*}{\sqrt{2N\Omega_A}},
\qquad
K_{\rm b}=\sum_A\Omega_Aa_A^*a_A.
\]

The operators \(B_A\) commute with the boson creation and annihilation operators, including their \(\lambda\)-dependent coefficients. Hence, on the form core,

\[
\begin{aligned}
|\langle F_Z\rangle|
&\le\varepsilon\sum_A\Omega_A\|a_A\Psi\|^2
+\frac1{2\varepsilon N}\sum_A\Omega_A^{-2}\|B_A\Psi\|^2\\
&\le\varepsilon\langle K_{\rm b}\rangle
+\frac{120(N^2-1)}{\varepsilon R^2}\|\Psi\|^2.
\end{aligned}
\tag{17}
\]

There is no bosonic zero-point term in this bound. Completing a square in the multiplication potential alone would introduce such a term unnecessarily; the annihilation identity retains the exact excitation operator.

For the transverse-center Yukawa term, each root has spin matrix \(\delta\Gamma^1+\Gamma\cdot b\). Anticommutation of \(\Gamma^1\) with the transverse gamma matrices gives the exact lowest fermion energy \(-8\sqrt{\varepsilon^2\delta^2+|b|^2}\) for \(\varepsilon F_\lambda+F_y\). It follows that

\[
F_\lambda+F_y
\ge(1-\varepsilon)K_{\rm f}-8\sum_{i<j}\delta_{ij}
-\frac4\varepsilon\sum_{i<j}\frac{|b_{ij}|^2}{\delta_{ij}},
\qquad 0<\varepsilon<1.
\tag{18}
\]

Combining (17) and (18), and discarding only the three positive terms identified above, proves the genuine form inequality

\[
\boxed{
H_s\ge T_{\rm s}+sW_{\rm c}+(1-\varepsilon)K
-\frac4\varepsilon\sum_{i<j}\frac{|b_{ij}|^2}{\delta_{ij}}
-\frac{120(N^2-1)}{\varepsilon R^2}.
}
\tag{19}
\]

This lower bound does not assume that the input is a vacuum, Gaussian, Gibbs density of a local Hamiltonian, or a product state.

## Physical reset comparison

Let \(\eta\ge0\) have finite energy and be supported where every longitudinal root gap is at least \(R\), with \(0\le s\le R^2\). Its slow marginal is \(\eta_{\rm s}=\operatorname{Tr}_{\rm f}\eta\). Define the physical reset by (2). Applying (16) to \(\eta_{\rm s}\) and (19) to \(\eta\) gives

\[
\boxed{
\begin{aligned}
\operatorname{Tr}H_s\mathcal R\eta-\operatorname{Tr}H_s\eta
\le{}&-(1-\varepsilon)\operatorname{Tr}(\eta K)
+\frac2{R^3}\operatorname{Tr}(\eta T_y)\\
&+\frac{C}{\varepsilon R}\operatorname{Tr}(\eta W_y)
+CN^2\left(\frac1{\varepsilon R^2}+\frac{s}{R}\right)\operatorname{Tr}\eta.
\end{aligned}
}
\tag{20}
\]

Every error on the right is a slow operator, and its expectation is preserved by the reset. In particular (20) supplies the energy comparison required by [local thermal reset](local-thermal-reset.md) for this chart. A slow localization is preserved exactly, and the output has finite energy whenever the displayed right side is finite. There is no fast-support condition to restore.

The variable-frequency conditional-entropy argument in [moving fast reset](moving-fast-reset.md) applies in the fixed coordinates. At every \(\lambda\), the joint-neutral excitation trace is bounded by the unrestricted oscillator trace,

\[
\operatorname{Tr}_{\rm f,neutral}e^{-tK(\lambda)}
\le\prod_{i<j}
\left(\frac{1+e^{-t\delta_{ij}}}{1-e^{-t\Omega_{ij}}}\right)^{16}
\le\coth(tR/2)^{8N(N-1)}.
\tag{21}
\]

Thus the energy and entropy ingredients of an actual localized reset are both controlled. If the slow support also has transverse center diameter at most \(B\), (20) has error per \(N^2\) bounded by

\[
\frac2{R^3}\frac{\operatorname{Tr}(\eta T_y)}{N^2}
+C\left(\frac{B^2}{\varepsilon R}+\frac1{\varepsilon R^2}+\frac{s}{R}\right)\operatorname{Tr}\eta.
\tag{22}
\]

The position error decays when \(B=o(\sqrt R)\). A controlled choice of the slow localization angle then fits directly into the actual-Gibbs inequality in the local-reset note.

The limitation is geometric coverage, rather than a missing comparison for this prototype. A fixed lower bound on every singleton pair gap forces eigenvalue spread growing with rank. This fully separated singleton region has vanishing weight in the rank-first regulated Gibbs state, as proved in [radius packing control](radius-packing-control.md). Extension to a bounded number of macroscopic blocks is needed for a dominant-region argument, and its physical charge compatibility remains separate from the kinetic estimate below.

## Block orbit extension

The fermionic orbit calculation extends beyond singleton blocks. Let scalar commuting centers \(c_A\in\mathbb R^9\) have block sizes \(n_A\), and retain all block-diagonal fermions, including relative block trace modes. Let \(P\) project onto the product inter-block fast vacuum. This vacuum is invariant under \(K=S(U(n_1)\times\cdots\times U(n_k))\): in each spin eigenspace the occupied determinant transforms by the appropriate block determinant, and the normal-ordered charge of eight occupied modes cancels the vacuum charge. Nonabelian determinant characters are trivial. The following identities hold as operators on the full retained block-fermion space.

Put \(n_{AB}=(c_A-c_B)/|c_A-c_B|\), and, for \(i\) in block \(A\), define

\[
\mathcal K_i^A(n)=\sum_{k\in A}\sum_{\alpha,\beta}
\theta^A_{ik,\alpha}(\Gamma\cdot n)_{\alpha\beta}\theta^A_{ki,\beta}.
\]

For either normalized real cross-block generator with \(i\in A,j\in B\),

\[
\begin{aligned}
P G_{F,t^x_{ij}}^2P=P G_{F,t^y_{ij}}^2P
=\Bigg[&4(n_A+n_B)
+\frac{-\mathcal K_i^A(n_{AB})+\mathcal K_j^B(n_{AB})}{2}\\
&+4\sum_{C\ne A,B}n_C(1-n_{AC}\cdot n_{BC})\Bigg]P.
\end{aligned}
\tag{23}
\]

To derive this, write the complex generator as \(A_{ij}=-\sum_{k,\alpha}\psi_{ik,\alpha}\psi_{kj,\alpha}\), so \(A_{ij}^*=A_{ji}\), \(G_x=(A+A^*)/\sqrt2\), and \(G_y=i(A-A^*)/\sqrt2\). Fast block-center neutrality kills \(PA^2P\) and \(P(A^*)^2P\). Both real squares therefore equal \(P(AA^*+A^*A)P/2\). The fast two-point projector is \((1+\Gamma\cdot n_{AB})/2\). The shared diagonal terms combine into \(-(\theta_{ii}-\theta_{jj})\psi_{ij}\) and contribute sixteen to the anticommutator. Each other index in \(A\) contributes \(8-\theta_{ik}(\Gamma\cdot n_{AB})\theta_{ki}\), each other index in \(B\) contributes the corresponding plus sign, and each index in a third block contributes \(8(1-n_{AC}\cdot n_{BC})\). Odd fast-degree cross terms vanish. This proves (23).

Symmetry of \(\Gamma\cdot n\), the CAR, and \(\operatorname{tr}(\Gamma\cdot n)=0\) give

\[
\sum_{i\in A}\mathcal K_i^A(n)=0,
\qquad
\|\mathcal K_i^A(n)\|\le8(n_A-1).
\tag{24}
\]

For the trace identity, exchange the two matrix indices and the two spin indices; the expression changes sign, while its CAR scalar vanishes by the spin trace. For the norm bound, each off-diagonal summand is a sixteen-mode number bilinear with eight coefficients \(+1\) and eight coefficients \(-1\), of norm eight. The diagonal summand vanishes. In particular, every real cross generator satisfies

\[
8P\le P G_{F,t_{ij}}^2P\le8(N-1)P.
\tag{25}
\]

Summing the equal-gap root pair cancels all retained-fermion operators:

\[
\boxed{
\sum_{i\in A,j\in B}P\left(G_{F,t^x_{ij}}^2+G_{F,t^y_{ij}}^2\right)P
=8n_An_B\left[n_A+n_B+
\sum_{C\ne A,B}n_C(1-n_{AC}\cdot n_{BC})\right]P.
}
\tag{26}
\]

No occupation or factorization assumption on the slow block fermions enters (26). Mixed cross-generator covariances need not vanish as slow operators; the complete equal-gap contraction is the safe exact identity. More generally, if the angular inverse metric is bounded by \(R^{-2}\) times the identity, its fermionic compression is bounded by \(R^{-2}\) times the sum of the displayed squares. Including the original factor \((2N)^{-1}\), this is at most \(CN^2/R^2\), independently of the number and sizes of blocks.

For exactly two blocks, the fermionic kinetic contribution with scalar longitudinal gap \(\delta_{AB}\) is exactly \(4n_An_B/\delta_{AB}^2\). Thus macroscopic blocks have a nonzero planar cost \(4(n_A/N)(n_B/N)/\delta_{AB}^2\), with the desired inverse-square separation decay.

This removes a possible rank obstruction in the fermionic orbit cost. It does not solve the physical charge compatibility of a block reset: the neutral fast vacuum can accompany only a \(K\)-singlet slow vector. A general physical input may have a nontrivial slow \(K\) representation compensated by its fast representation, and its slow partial trace need not be a singlet. Resetting that input to the neutral fast vacuum would violate the constraint. A physical channel must preserve the matching representations or otherwise control their mandatory energy.

## Next target

An unproved route to the missing macroscopic-block upper compression is to retain the same exact spectral chart, group consecutive eigenvalues into separated clusters, and reset only inter-block roots. The slow Hilbert space then retains all intra-block transverse matrices and fermions. Use the actual longitudinal gaps in the Gaussian frequencies, so no longitudinal internal-matrix remainder is introduced.

For an intra-block gauge generator, mixing two inter-block Gaussian coordinates produces a factor \(\Omega_{ik}-\Omega_{jk}\). The elementary estimate \(|\Omega_{ik}-\Omega_{jk}|\le|\lambda_i-\lambda_j|\) cancels its possibly small intra-block angular denominator. The collinear fast fermion vacuum is invariant under each block group because its occupied spin subspace is constant on each ordered block pair. For a cross-block generator, the remaining bosonic action is a matrix version of the slow-fast differential expression in (7).

These observations suggest an upper error of the form \(CR^{-3}T_{\rm slow}+CN^2[R^{-2}+s/R+(a^2+B^2)/R]\), where \(a\) bounds retained internal matrix operator norms and \(B\) bounds transverse block-center differences. This estimate has not been proved here: the complete contraction of the slow-fast bosonic differential terms and the exact spectral-density identification still need to be written down. Even such an upper bound would apply directly only to slow states that can be paired with the neutral fast vacuum; the matching nonabelian charge sectors remain a separate requirement for an actual general-input reset.

Two pieces of that next target can already be stated exactly. If \(L_t=P_{\rm fast}\,i[t,\cdot]\vert_{\rm slow}\) is the real color map for a cross-block generator, the slow-fast bosonic orbit form is

\[
\frac1{4N^2}\sum_{t\ \mathrm{cross},r}\delta_t^{-2}
\left\|\Omega^{-1/2}L_t\nabla_{Y_r}\phi
+N\Omega^{1/2}L_tY_r\,\phi\right\|^2.
\]

Here the sum notation means cross-block generators. Its derivative part, after splitting the square, is at most \(2R^{-3}\langle T_Y\rangle\), using \(\sum_t\|L_tU\|^2\le2N\|U\|^2\). The remaining position bound involves \(\tfrac12\sum_{t,r}\delta_t^{-2}\|\Omega^{1/2}L_tY_r\|^2\) and has not been controlled here at the proposed scale.

For \(i,j\) in the same block \(A\), the fast Gaussian variance per real generator is exactly \(2\sum_{k\notin A}(\Omega_{ik}-\Omega_{jk})^2/(\Omega_{ik}\Omega_{jk})\). Its first moment is zero, so its cross term with the slow block Gauss generator vanishes. Dividing by the internal angular denominator and using the frequency-difference inequality above bounds the sum of these intra-block corrections by \(CN^2/R^2\), without a lower bound on internal eigenvalue gaps. These two partial estimates do not establish the full macroscopic-block upper compression.
