# SU(2) scalar heat asymptotic

The exact scalar fermion-minimum comparison has a nine-dimensional infrared heat asymptotic at rank two. The proof retains the original scalar kinetic and quartic terms, treats every fast scalar excitation, and covers the full bosonic singlet space. Its new ingredient is a trace-norm block inequality that bounds the change of the fermion minimum by a quadratic transverse term. This is a fixed-rank result and does not establish the rank-uniform scalar estimate needed for the planar problem.

The complete [entry](../ENTRY.md), [problem](../input/problem.md), [scalar fermion heat reduction](scalar-fermion-heat-reduction.md), its [review](scalar-fermion-heat-reduction-review.md), [SU(2) global heat upper bound](su2-global-heat-upper.md), its [review](su2-global-heat-review.md), and [SU(2) infrared count](su2-infrared-count.md) were read. The principal-coordinate metric, Jacobian, bundle, and global partition below are exactly those established in the rank-two upper source. The new comparison concerns the exact scalar potential, rather than the original fermion-valued heat operator.

All thirty-four equations, the complete scalar heat asymptotic, and the compact-core obstruction passed the [independent review](su2-scalar-heat-review.md).

## Statement

Use \(t^a=\sigma^a/\sqrt2\), and regard \(X\) as a real \(3\times9\) matrix with color rows. Let \(F(X)\) be the complete physical Yukawa operator, and put

\[
\epsilon_F(X)=\lambda_{\min}F(X),\qquad
\mathcal H_m=-\frac14\Delta_X+V(X)+m^2|X|^2+\epsilon_F(X),
\qquad
Z_m^{\min}(\beta)=\operatorname{Tr}_{\rm bos,sing}e^{-\beta\mathcal H_m}.
\tag{1}
\]

Thus \(\mathcal H_m=\mathcal H^{\min}_{2,m}\) in the scalar reduction. Its positive-mass Friedrichs realization and heat-trace finiteness, and its massless lower bound, are those proved in equations (13) and (23) of that source.

For every fixed \(\beta>0\),

\[
\boxed{\qquad
\lim_{m\downarrow0}m^9 Z_m^{\min}(\beta)
=\frac12\beta^{-9}.
\qquad}
\tag{2}
\]

In particular \(Z_m^{\min}(\beta)=O_\beta(m^{-9})\). The coefficient \(1/2\) comes from the color Weyl identification of the nine slow coordinates. There is no Cartan fermion multiplicity in the scalar trace (1). The finite fermion space is used only to compute its scalar potential.

## Trace-norm block lemma

Let \(A=A^*\) be an invertible finite-dimensional Hermitian matrix with \( |A|\ge gI\), where \(g>0\), and let \(C\) be rectangular. Then

\[
\boxed{\quad
\|A\|_1
\le\left\|\begin{pmatrix}A&C\\C^*&0\end{pmatrix}\right\|_1
\le\|A\|_1+2\operatorname{Tr}(C^*|A|^{-1}C)
\le\|A\|_1+\frac2g\|C\|_{\rm HS}^2.
\quad}
\tag{3}
\]

The lower bound follows from pinching to the two diagonal blocks, which is the average of a matrix and its conjugate by \(\operatorname{diag}(I,-I)\), and contractivity of that average in trace norm.

For positive definite \(A\), use the exact positive Schur completion

\[
\begin{pmatrix}A&C\\C^*&0\end{pmatrix}
=
\underbrace{\begin{pmatrix}A&C\\C^*&C^*A^{-1}C\end{pmatrix}}_{\displaystyle \succeq0}
-\underbrace{\begin{pmatrix}0&0\\0&C^*A^{-1}C\end{pmatrix}}_{\displaystyle \succeq0}.
\tag{4}
\]

The trace-norm triangle inequality bounds (4) by \(\operatorname{Tr}A+2\operatorname{Tr}(C^*A^{-1}C)\). For general invertible \(A\), split its fast space into its positive and negative spectral subspaces, and split \(C=C_+\oplus C_-\) accordingly. Decompose the block matrix into the two corresponding matrices, each acting on one fast subspace and the shared lower space. Apply the positive case to the first and to the negative of the second, then use the triangle inequality. This gives

\[
\left\|\begin{pmatrix}A&C\\C^*&0\end{pmatrix}\right\|_1
\le\operatorname{Tr}|A|+
2\operatorname{Tr}(C_+^*A_+^{-1}C_+)
+2\operatorname{Tr}(C_-^*|A_-|^{-1}C_-),
\tag{5}
\]

which proves (3). No smallness assumption on \(C\), sign assumption on \(A\), or commutation assumption is used.

## Exact scalar minimum

On the principal-coordinate region, let \(r^2\) be the simple largest eigenvalue of \(XX^{\mathsf T}\). In a color frame with its third axis along the principal eigenline, write

\[
X=(a,b,z),\qquad r=|z|,\qquad a,b\in z^\perp,\qquad
A=\begin{pmatrix}a^{\mathsf T}\\b^{\mathsf T}\end{pmatrix},\qquad
G=AA^{\mathsf T},\qquad s=\operatorname{Tr}G.
\tag{6}
\]

The signs of the principal color axis are still identified. The sixteen real fast coordinates form the bundle \(z^\perp\oplus z^\perp\) over \(z\ne0\); no global tangent frame on the sphere is chosen.

The one-particle Hermitian Yukawa matrix is \(\mathscr D(X)=\sum_I\Gamma^I\otimes\operatorname{ad}_{X_I}\), of dimension \(48\). Its relation to the complete fermion minimum is the exact identity \(\epsilon_F=-\frac14\operatorname{Tr}|\mathscr D|\). Split the color space into the two directions perpendicular to the principal color axis and that axis. Since an \(SU(2)\) commutator of two perpendicular color directions is along the remaining color direction, this gives

\[
\mathscr D(X)=
\begin{pmatrix}\mathscr A(z)&C(A)\\C(A)^*&0\end{pmatrix},
\qquad
|\mathscr A(z)|=\omega I_{32},\qquad
\omega=\sqrt2r,\qquad
\|C(A)\|_{\rm HS}^2=32s.
\tag{7}
\]

For the last equality, the general adjoint identity gives \(\operatorname{Tr}\mathscr D(Y)^2=16\operatorname{Tr}_{\rm ad}\sum_I\operatorname{ad}_{Y_I}^2=64|Y|^2\) at rank two. The transverse \(\mathscr D(Y)\) consists only of the two off-diagonal blocks in (7), so its squared Hilbert–Schmidt norm is \(2\|C\|_{\rm HS}^2=64s\). Applying both sides of (3) proves the pointwise estimate

\[
\boxed{\qquad
-8\sqrt2r-\frac{8\sqrt2}{r}s
\le\epsilon_F(X)\le-8\sqrt2r.
\qquad}
\tag{8}
\]

The inequality is valid wherever the displayed color splitting is made, with no smallness condition on \(s/r^2\). The principal cone is needed for the physical coordinate geometry, not for the trace-norm lemma.

The exact quartic and mass potentials in these coordinates are

\[
V=2r^2s+2\det G,\qquad M_m=m^2(r^2+s).
\tag{9}
\]

Set \(R_0=(8\sqrt2)^{1/3}\), and for \(r\ge R_0\) define

\[
\Omega(r)^2=2r^2-\frac{8\sqrt2}{r},\qquad
N_\Omega(r)=-\frac14\Delta_A+\Omega(r)^2s-8\Omega(r).
\tag{10}
\]

This is a sixteen-dimensional nonnegative scalar oscillator number operator. Its frequency and the loss of its zero point obey

\[
\Omega(r)\ge r,\qquad
0\le8\bigl(\omega-\Omega(r)\bigr)
=\frac{64\sqrt2}{r(\omega+\Omega(r))}
\le\frac{64}{r^2}.
\tag{11}
\]

Thus (8) loses only an inverse-square scalar energy after the full transverse oscillator is retained.

## Principal cone comparison

Fix \(0<\eta<1\), \(R\ge R_0\), and let \(\mathcal O_{\eta,R}=\{r>R,\ s<\eta^2r^2\}\). Equations (6)–(15) of the [rank-two upper source](su2-global-heat-upper.md#metric-and-measure) give the exact Jacobian \(J\), the horizontal metric comparison, and its half-density correction. With trivial fermion coefficient space they give

\[
\begin{aligned}
J(r,A)&=\frac{\det(r^2I_2-G)}{r^2},\\
q_T[J^{-1/2}f]
&\ge\frac14\int\left(|\nabla_A f|^2+|\nabla_z^{\rm nat}f|^2\right)\,dz\,dA
-\int\frac{C_\eta}{r^2}|f|^2\,dz\,dA,\\
C_\eta&=\frac32+\frac{1+\eta^2}{2(1-\eta^2)^2}.
\end{aligned}
\tag{12}
\]

Here \(\nabla_z^{\rm nat}\) is the metric connection of the fast bundle. It rotates fast coordinates orthogonally and must be retained. The mechanical connection involving fermion color generators is zero for the scalar singlet, and the separate nonnegative color-orbit form can be omitted. The fast kinetic coefficient in (12) is exactly \(1/4\).

These are compact-core form identities and inequalities after the exact gauge reduction; the scalar function still obeys residual \(SO(2)\) invariance and the Weyl condition. Combining (8)–(12), and dropping the nonnegative terms \(2\det G\) and \(m^2s\), gives

\[
\mathcal H_m^{D,\mathcal O_{\eta,R}}
\ge-\frac14(\nabla_z^{\rm nat})^2+m^2r^2+N_\Omega(r)
-\frac{C_\eta+64}{R^2}.
\tag{13}
\]

The covariant Laplacian notation denotes its positive quadratic form. Extend a Dirichlet section by zero from the cone to the complete fast fiber at each \(r>R\), and drop the continuous residual \(SO(2)\) invariance to enlarge the comparison space. The natural connection and \(N_\Omega\) are defined on this complete bundle. Retain the Weyl involution

\[
(\mathcal W f)(z,a,b)=f(-z,a,-b),\qquad \mathcal W^2=I,
\qquad
\mathcal L_{R,m}=-\frac14(\nabla_z^{\rm nat})^2+m^2r^2+N_\Omega(r),
\tag{14}
\]

with slow Dirichlet boundary \(r=R\). The physical scalar space maps into \(\mathcal W=+1\). All coefficients commute with this action. The full fast trace has the uniform bound

\[
\operatorname{Tr}_{L^2(\mathbb R^{16})}e^{-\beta N_\Omega(r)}
=(1-e^{-\beta\Omega(r)})^{-16}
\le C_{\beta,R}:=(1-e^{-\beta R})^{-16}.
\tag{15}
\]

The corresponding complete bundle heat estimate is

\[
\operatorname{Tr}_{\mathcal W=+1}e^{-\beta\mathcal L_{R,m}}
\le\frac{C_{\beta,R}}2
\left([2\sinh(\beta m/2)]^{-9}+2^{-9}\right).
\tag{16}
\]

Here is the precise passage behind (16). Compress onto finitely many total Hermite levels of a fixed-frequency isotropic oscillator in the fast fiber. These projections are globally defined, commute with the natural connection and the Weyl action, and approximate the compact-base Schwartz-fast form core. Fiber min–max bounds the compressed fiber heat traces by (15). The finite-bundle heat argument in equations (24)–(28) of the [rank-two upper source](su2-global-heat-upper.md#connection-heat-estimate) applies with no fermion factor: unitary parallel transport and Schatten Hölder give, for each time-sliced loop or Weyl-twisted path,

\[
\left|\operatorname{tr}\left(U_0e^{-\beta B_\ell(z_1)/k}
U_1\cdots e^{-\beta B_\ell(z_k)/k}U_k\right)\right|
\le\prod_{j=1}^k
\left(\operatorname{tr}e^{-\beta B_\ell(z_j)}\right)^{1/k}
\le C_{\beta,R}.
\tag{17}
\]

The ordinary base trace is bounded by the complete nine-dimensional oscillator trace in (16). For the twisted trace, scalar domination by the free kernel of \(-\Delta_z/4\) gives

\[
\int_{|z|>R}k^D_{R,m}(\beta;z,-z)\,dz
\le\int_{\mathbb R^9}(\pi\beta)^{-9/2}e^{-4|z|^2/\beta}\,dz
=2^{-9}.
\tag{18}
\]

Projection by \(\frac12(I+\mathcal W)\) gives (16) at every finite compression. On compact base sets, \(\Omega(r)\) is bounded above and below by positive constants. The fixed Hermite projections therefore approximate the fast derivative and oscillator-moment forms, and their commutation with the natural connection handles the slow form. Compact base exhaustion and positive heat-trace lower semicontinuity prove (16) for the complete fiber. This is also a proof of its trace class property. No infinite-dimensional bundle heat formula or monotonicity of a twisted trace is assumed.

Consequently the genuine scalar cone Dirichlet trace satisfies

\[
\boxed{\quad
\operatorname{Tr}_{\rm bos,sing}e^{-\beta\mathcal H_m^{D,\mathcal O_{\eta,R}}}
\le\frac12e^{\beta(C_\eta+64)/R^2}(1-e^{-\beta R})^{-16}
\left([2\sinh(\beta m/2)]^{-9}+2^{-9}\right).
\quad}
\tag{19}
\]

## Global scalar cover

The global cover is precisely equations (30)–(37) of the [rank-two upper source](su2-global-heat-upper.md#global-cover). For clarity, fix \(0<\varepsilon<1/4\), put \(\rho=|X|\) and \(\kappa=(\rho^2-r^2)/r^2\), and choose smooth angle functions with the following plateaus: \(\alpha(\rho/(\sqrt3R))=0\) below \(\rho=\sqrt3R\) and \(\pi/2\) above \(\rho=2\sqrt3R\); \(\vartheta(\kappa)=0\) for \(\kappa\le\varepsilon^2\) and \(\pi/2\) for \(\kappa\ge4\varepsilon^2\). Set

\[
\chi_{\rm c}=\cos\alpha,\qquad
\chi_{\rm v}=\sin\alpha\cos\vartheta,\qquad
\chi_{\rm o}=\sin\alpha\sin\vartheta,
\qquad
\sum_j\chi_j^2=1,\qquad
\frac14\sum_j|\nabla\chi_j|^2\le\frac{C_\varepsilon'}{R^2}.
\tag{20}
\]

These are smooth gauge-invariant functions. At a degeneracy of the largest singular value, \(\kappa\ge1\), so the angular factors are locally constant. Where their derivatives are supported, that singular value has a fixed relative spectral gap. The principal-coordinate derivative bounds therefore prove the final inequality in (20). The central cutoff handles the origin.

Enlarge the supports slightly to Dirichlet regions. The valley region can be taken as \(\mathcal O_{3\varepsilon,R/2}\), the central region as a fixed larger ball, and the outer region inside \(\kappa>\varepsilon^2/2\). The rank-two adjoint trace identity and trace Cauchy give globally

\[
\epsilon_F(X)=-\tfrac14\|\mathscr D(X)\|_1
\ge-8\sqrt3\,\rho,
\qquad
V\ge\frac{\varepsilon^2}{9}\rho^4
\quad\text{on }\kappa\ge\varepsilon^2/2.
\tag{21}
\]

The second inequality follows from \(V=2r^2s+2\det G\), \(s/r^2=\kappa\), and \(\rho^2\le3r^2\). Thus the central and outer scalar Dirichlet forms satisfy, for some \(c_\varepsilon>0\) and finite \(C_{\varepsilon,R}\),

\[
\mathcal H_m^{D,\mathrm{bad}}
\ge-\tfrac14\Delta^{D}+c_\varepsilon\rho^4-C_{\varepsilon,R},
\qquad
\operatorname{Tr}_{\rm bos,sing}e^{-\beta\mathcal H_m^{D,\mathrm{bad}}}
\le e^{\beta C_{\varepsilon,R}}(\pi\beta)^{-27/2}
\int_{\mathbb R^{27}}e^{-\beta c_\varepsilon|X|^4}\,dX<\infty.
\tag{22}
\]

The bound is uniform in \(m\ge0\) for fixed \(R,\varepsilon\). On the central ball the polynomial comparison follows by enlarging the constant. For its trace, first forget scalar singlet invariance and then use the scalar Golden–Thompson and free Dirichlet-kernel bounds. There is no finite fermion multiplicity in (22).

Multiplication by the partition in (20) is a singlet-preserving isometry into the direct sum of these enlarged scalar Dirichlet form domains. IMS and min–max give

\[
Z_m^{\min}(\beta)
\le e^{\beta C_\varepsilon'/R^2}
\left(
\operatorname{Tr}_{\rm bos,sing}e^{-\beta\mathcal H_m^{D,\mathcal O_{3\varepsilon,R/2}}}
+\sum_{\rm bad}\operatorname{Tr}_{\rm bos,sing}e^{-\beta\mathcal H_m^{D,\mathrm{bad}}}
\right).
\tag{23}
\]

Take \(R\ge2R_0\), apply (19) and (22), and first let \(m\downarrow0\) at fixed \(R\). Both bad-region traces and the twisted constant disappear after multiplication by \(m^9\), while \(m^9[2\sinh(\beta m/2)]^{-9}\to\beta^{-9}\). Hence

\[
\limsup_{m\downarrow0}m^9Z_m^{\min}(\beta)
\le\frac12\beta^{-9}
e^{\beta C_\varepsilon''/R^2}(1-e^{-\beta R/2})^{-16}.
\tag{24}
\]

Letting \(R\to\infty\) proves the upper bound in (2). All comparison directions use closed forms, zero extension, min–max, and positive trace limits. No comparison of heat exponentials in operator order is needed.

## Fixed bosonic-fraction obstruction

Let \(H_b=-\Delta_X/4+V\) on scalar singlets at rank two. The following obstruction concerns the exact scalar model, rather than an artificial potential obtained by dropping quartic terms:

\[
\boxed{\qquad
\inf_{\substack{\psi\in C_c^\infty(\mathbb R^{27})^{SU(2)}\\\|\psi\|=1}}
\left(q_{\mathcal H_0}[\psi]-\delta q_{H_b}[\psi]\right)
=-\infty
\quad\text{for every }\delta>0.
\qquad}
\tag{25}
\]

Here is an explicit admissible family. Use the principal tube \(r>R\ge4\), \(s<1\), and fix the sign of the principal color axis by \(z_1>0\). This covers the slow half-space once, with gauge-orbit area \(4\pi\). Choose a smooth radial fast cutoff \(\chi\), equal to one for \(s\le1/4\) and zero for \(s\ge1\), and set

\[
g_r(A)=\left(\frac{2\sqrt2r}{\pi}\right)^4e^{-\sqrt2r s},\qquad
\widehat g_r=\frac{\chi g_r}{\|\chi g_r\|_2},\qquad
(I_R^{\rm sc}f)(X)=(4\pi)^{-1/2}J(r,A)^{-1/2}\widehat g_r(A)f(z).
\tag{26}
\]

The seed is invariant under the residual \(SO(2)\) action. The sign convention and compact slow support avoid the sign-selection boundary. Therefore (26), extended by zero, defines a compact smooth scalar singlet whenever \(f\in C_c^\infty(\{z_1>0,\ |z|>R\})\). The exact Jacobian identity gives \(\|I_R^{\rm sc}f\|=\|f\|\).

The metric and Gaussian calculation in equations (5)–(19) of [SU(2) infrared count](su2-infrared-count.md#compressed-form-estimate) applies with no fermion frame. In detail, the sixteen fast directions have the exact Euclidean inverse metric; the angular/color inverse metric is bounded by \(1+4/r\) in its normalized coframe on \(s<1\); and the natural frame connection kills the radial Gaussian and Jacobian amplitudes. The needed Gaussian moments and derivative bounds are

\[
\langle s\rangle_{g_r}=\frac{2\sqrt2}{r},\qquad
\langle s^2\rangle_{g_r}=\frac9{r^2},\qquad
\|\partial_rg_r\|^2=\frac2{r^2},\qquad
|\nabla_A\log J|\le\frac{C\sqrt s}{r^2},\qquad
|\partial_r\log J|\le\frac Cr.
\tag{27}
\]

The cutoff has an exponentially small tail and a normalization bounded away from zero. Its fast oscillator energy is \(8\sqrt2r+O(r^{-2})\), including its cutoff derivative. The fast Jacobian derivative changes this by \(O(r^{-2})\); for example its cross term with \(\nabla_Ag_r=-2\sqrt2r A g_r\) is bounded by \(Cr^{-1}\langle s\rangle=O(r^{-2})\). The right inequality of (8) cancels that full oscillator zero point pointwise. The remaining quartic is bounded by \(2\det G\le s^2/2\), and the slow amplitude derivative has fiber norm \(O(r^{-1})\). Cauchy's inequality with parameter \(R^{-1/2}\), together with the displayed inverse metric bound, therefore gives

\[
q_{\mathcal H_m}[I_R^{\rm sc}f]
\le\frac{1+CR^{-1/2}}4\int|\nabla f|^2\,dz
+\int\left(m^2|z|^2+CR^{-3/2}+\frac{Cm^2}{R}\right)|f|^2\,dz.
\tag{28}
\]

This estimate is an upper comparison on actual scalar trial vectors; it is separate from the lower cone comparison (13). The exact scalar potential (8) is used in both directions of the argument, rather than a frozen replacement.

Fix a normalized \(f_0\in C_c^\infty(B(0,1))\) and take \(f_R(z)=f_0(z-2Re_1)\), \(\psi_R=I_R^{\rm sc}f_R\). Equation (28) at \(m=0\) gives a constant \(C_0\), independent of large \(R\), such that \(q_{\mathcal H_0}[\psi_R]\le C_0\). The massless scalar stability bound from the scalar reduction is \(\mathcal H_0\ge-3C_*\). Combining it with the right inequality of (8) yields

\[
q_{H_b}[\psi_R]
=q_{\mathcal H_0}[\psi_R]-\langle\epsilon_F\rangle_{\psi_R}
\ge8\sqrt2(2R-1)-3C_*,
\qquad
q_{\mathcal H_0}[\psi_R]\le C_0.
\tag{29}
\]

Consequently

\[
q_{\mathcal H_0}[\psi_R]-\delta q_{H_b}[\psi_R]
\le C_0+3\delta C_*-8\sqrt2\delta(2R-1)
\longrightarrow-\infty,
\tag{30}
\]

proving (25). Thus global scalar stability cannot be combined with a fixed positive fraction of the confining bosonic Hamiltonian by paying only a finite scalar constant. The transverse cancellation has to be retained in any heat argument of that kind.

## Matching lower count

The same scalar isometry proves the matching lower bound. Because \(\mathcal H_m\) is semibounded rather than assumed nonnegative, use the complete lower spectral interval:

\[
\mathscr N_m^{\min}(u)=
\operatorname{Tr}_{\rm bos,sing}\mathbf1_{(-\infty,u]}(\mathcal H_m),
\qquad
\liminf_{m\downarrow0}m^9\mathscr N_m^{\min}(u)
\ge\frac{u^9}{2\,9!},
\quad u>0.
\tag{31}
\]

To prove the count, fix a compact union \(K\) of finitely many disjoint Dirichlet cubes in \(\{s_1>0\}\), with \(c_K=\inf_{s\in K}|s|>0\), and use the scaled slow coordinate \(s=mz\). Set \(R=c_K/(2m)\) in (26)–(28). Exact isometry, the upper form bound (28), and the common scalar lower bound extend the map from compact smooth envelopes to these \(H_0^1\) cube domains by form closure; consequently their Dirichlet spectral subspaces are admissible. The slow rescaling is unitary, the scalar isometry remains exact, and (28) yields on the entire Dirichlet envelope space supported in \(K\)

\[
(I_R^{\rm sc})^*\mathcal H_m I_R^{\rm sc}
\le(1+o(1))\left(-\frac{m^2}{4}\Delta_s\right)
+|s|^2+o(1)
\qquad(m\downarrow0).
\tag{32}
\]

Both errors are uniform on this whole envelope space: the kinetic coefficient error is \(O(m^{1/2})\), and the scalar errors are \(O(m^{3/2})+O(m^3)\). On each cube, replace \(|s|^2\) by its supremum and take the Dirichlet Laplacian spectral subspace below the remaining energy allowance, with a fixed small margin. For all sufficiently small \(m\), every Rayleigh quotient in the direct sum is at most \(u\). Exact isometry and disjoint supports permit min–max on the actual scalar singlet space, irrespective of the presence of negative eigenvalues.

The elementary Dirichlet cube lattice count used in equations (21)–(22) of [SU(2) infrared count](su2-infrared-count.md#spectral-count), now with one scalar component, gives after refining the cubes, exhausting the slow half-space, and removing the energy margin

\[
\begin{aligned}
\liminf_{m\downarrow0}m^9\mathscr N_m^{\min}(u)
&\ge\frac1{(2\pi)^9}
\int_{s_1>0}\int_{\mathbb R^9}
\mathbf1\!\left\{\frac14|p|^2+|s|^2\le u\right\}\,dp\,ds\\
&=\frac{u^9}{2\,9!}.
\end{aligned}
\tag{33}
\]

The excluded origin and equator have zero phase volume. The final integral is half the eighteen-dimensional oscillator phase volume, by the unit-Jacobian change \(q=\sqrt2s\), \(\xi=p/\sqrt2\).

For each real eigenvalue \(\lambda\), one has \(e^{-\beta\lambda}\ge\beta\int_0^\infty e^{-\beta u}\mathbf1_{\{\lambda\le u\}}\,du\). Equality holds for \(\lambda\ge0\); for \(\lambda<0\), the integral is one and the inequality remains valid. Tonelli followed by Fatou and (33) therefore gives

\[
\begin{aligned}
Z_m^{\min}(\beta)
&\ge\beta\int_0^\infty e^{-\beta u}\mathscr N_m^{\min}(u)\,du,\\
\liminf_{m\downarrow0}m^9 Z_m^{\min}(\beta)
&\ge\frac{\beta}{2\,9!}\int_0^\infty e^{-\beta u}u^9\,du
=\frac12\beta^{-9}.
\end{aligned}
\tag{34}
\]

Together with (24), this proves the exact limit (2). The finite massless lower bound is sufficient; positivity of \(\mathcal H_m\) was not used in this lower-count argument.

## Scope

The theorem establishes the exact scalar infrared heat asymptotic at \(N=2\), with its Weyl coefficient and a complete cover of configuration space. It is not a statement uniform in rank. At larger rank, transverse root components also couple different fast root spaces; the simple fast–Cartan block form (7) is special to the rank-two color algebra. The global scalar heat estimate (32) in the scalar reduction, its rank-uniform constants, and the prescribed ordered thermal limits remain unproved by this note.
