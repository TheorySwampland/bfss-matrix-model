# Full radial variance and its moving kernel

## Result

The thirty-fifth-batch [radial-equation estimate](core-radial-equation.md) bounds the derivative of the complete defect, including outgoing components, on the entire retained low spectral subspace. The [joint-constraint calculation](core-joint-constraint.md) proves that a nonzero joint kinetic/potential kernel cannot be invariant under scalar-potential multiplication; its endpoint Yukawa image has strictly positive potential variance. Neither statement proves kernel absence, a uniform gap or the radial count, and the conditional exact transport below retains its stated regularity premise.

The thirty-fourth-batch [approximate-variance extension](core-approximate-variance.md) now controls retained defect transport without assuming kernel regularity or a variance gap. It keeps all outgoing sources and proves a full angular-potential second moment for low radial sections. The [actual angular mean](core-angular-mean.md) also identifies the surviving mixed tensor and an explicit common negative kinetic branch. Neither extension yet supplies the radial count.

The actual sixteen-charge curvature identity fixes the normal motion of the full angular variance kernel. If that kernel admits a differentiable orthogonal projection, its normal velocity equals the normal part of the mean radial drift. Consequently a radial section lying in this moving kernel has no separate positive energy from its normal angular motion: that motion cancels the normal mean drift exactly.

There is also a stronger restriction at a common angular eigenvector. If all sixteen radial drifts have the same eigenvector and eigenvalue at one radius, then the centered kinetic and centered potential rows annihilate that vector separately. In particular, a common angular zero cannot result from cancellation between nonzero centered kinetic and potential rows.

These are actual BFSS identities on the physical angular domain, derived below from the established charge algebra. The moving-kernel statement does not assert that the full kernel has constant rank or a differentiable projection, and it is not a theorem about the kernel of the finite retained outgoing variance. Neither statement bounds the 256th radial level. They identify the exact geometric cancellation that a count based on the full variance must retain. The derivation is part of the thirty-third batch and is pending independent review.

## Algebra

Use the [actual polar charge convention](core-angular-transfer.md#convention), with

$$
M_\alpha(r)=A_\alpha/r+r^2B_\alpha,
\qquad
\overline A=\frac1{16}\sum_\alpha A_\alpha,
\qquad
\overline B=\frac1{16}\sum_\alpha B_\alpha,
\qquad
\overline M=\overline A/r+r^2\overline B.
\tag{1}
$$

All angular operators act on the physical gauge-invariant angular space. Put

$$
\mathcal L=-\Delta_S+a(a-1),\qquad a=(9d-1)/2,\qquad d=N^2-1.
\tag{2}
$$

The identities holding for every charge label are

$$
A_\alpha^2-A_\alpha=\mathcal L,
\qquad B_\alpha^2=2v,
\qquad \{A_\alpha+1,B_\alpha\}=2F.
\tag{3}
$$

Define the centered rows

$$
\delta A_\alpha=A_\alpha-\overline A,
\qquad \delta B_\alpha=B_\alpha-\overline B,
\qquad \delta M_\alpha=M_\alpha-\overline M.
\tag{4}
$$

Their full angular variance forms have the exact expressions

$$
\boxed{\begin{aligned}
S_A&=\frac1{16}\sum_\alpha(\delta A_\alpha)^2
 =\mathcal L+\overline A-\overline A^2,\\
S_B&=\frac1{16}\sum_\alpha(\delta B_\alpha)^2
 =2v-\overline B^2,\\
S_{AB}&=\frac1{16}\sum_\alpha
 \{\delta A_\alpha,\delta B_\alpha\}
 =2F-2\overline B-\{\overline A,\overline B\},\\
S_M(r)&=\frac1{16}\sum_\alpha(\delta M_\alpha(r))^2
 =r^{-2}S_A+rS_{AB}+r^4S_B.
\end{aligned}}
\tag{5}
$$

For example, the mixed identity follows by expanding the centered product and averaging the last identity of (3). The square identities are first identities on a smooth common domain and then identities of nonnegative quadratic forms. No commutation of different charge rows is assumed.

The free angular mean preserves ordinary harmonic degree. On degree $\ell$, put $\tau=a+\ell$. Since $\mathcal L=\tau(\tau-1)$ there,

$$
\boxed{\quad S_A=(\tau-\overline A)(\tau-1+\overline A).\quad}
\tag{6}
$$

Every $A_\alpha$ has eigenvalues $\tau$ and $1-\tau$ on that degree, so the spectrum of $\overline A$ lies in $[1-\tau,\tau]$. Formula (6) identifies the kinetic-variance kernel with the two extreme spectral spaces of this mean. Positivity alone supplies no lower bound for its positive spectrum. In particular the [explicit highest-weight family](core-joint-highest-weight.md) gives a large physical common positive extreme space; its dimension cannot be inferred to be small from (6).

## Retained outgoing term

Let $P$ be any fixed finite angular projection with smooth range, including the common projection of the [joint radial reduction](core-joint-radial-transport.md). The retained mean is $m=P\overline M P$. The exact retained variance is

$$
J_P=\frac1{16}\sum_\alpha(PM_\alpha P-m)^2
+\frac1{16}\sum_\alpha PM_\alpha(I-P)M_\alpha P.
\tag{7}
$$

Expanding both sides gives another useful exact decomposition:

$$
\boxed{\quad
J_P=P S_M P+P\overline M(I-P)\overline M P.
\quad}
\tag{8}
$$

Thus the finite outgoing variance contains both the full centered variance and outgoing mean energy. For $u\in\operatorname{Ran}P$,

$$
u\in\ker J_P
\quad\Longleftrightarrow\quad
\delta M_\alpha u=0\ \text{for every }\alpha,
\quad (I-P)\overline M u=0.
\tag{9}
$$

A statement about $\ker S_M$ alone is consequently not a statement about the finite retained kernel. Formula (8) also explains the different full and retained variance values on the fixed highest-weight orbit discussed in the companion note.

## Common angular eigenvector

For $\alpha\ne\beta$, write

$$
D_{\alpha\beta}=M_\alpha-M_\beta,
\qquad
E_{\alpha\beta}=C_\beta M_\alpha C_\beta-M_\alpha.
\tag{10}
$$

The [actual curvature factorization](radial-compatibility-curvature.md#curvature-propagation) is

$$
[M_\alpha,M_\beta]+D_{\alpha\beta}'
=E_{\alpha\beta}D_{\alpha\beta}.
\tag{11}
$$

Fix $r_0>0$. Suppose a nonzero physical angular vector $u$ is in the common operator domain and

$$
M_\alpha(r_0)u=\lambda u\qquad(\alpha=1,\ldots,16).
\tag{12}
$$

The common-eigenvector hypothesis puts $u$ in the needed product domains: each first image is the scalar multiple $\lambda u$. It gives $D_{\alpha\beta}u=0$ and $[M_\alpha,M_\beta]u=0$. Hence (11) yields $D_{\alpha\beta}'u=0$. The two resulting equations are

$$
\frac{(A_\alpha-A_\beta)u}{r_0}
+r_0^2(B_\alpha-B_\beta)u=0,
\qquad
-\frac{(A_\alpha-A_\beta)u}{r_0^2}
+2r_0(B_\alpha-B_\beta)u=0.
\tag{13}
$$

Solving them proves

$$
\boxed{\quad
(A_\alpha-A_\beta)u=0,
\qquad (B_\alpha-B_\beta)u=0
\quad\text{for all }\alpha,\beta.
\quad}
\tag{14}
$$

Equivalently, $u\in\ker S_A\cap\ker S_B$. This includes $\lambda=0$, but is stronger than a statement about exact angular crossings alone.

The scalar-eigenvalue premise is essential. If only $u\in\ker S_M(r_0)$, then the common image is $\overline M u$ and need not be parallel to $u$. The commutator instead satisfies

$$
[M_\alpha,M_\beta]u
=D_{\alpha\beta}\overline M u,
\qquad
D_{\alpha\beta}'u=-D_{\alpha\beta}\overline M u.
\tag{15}
$$

The second term records the motion of the constraint space. Dropping it would incorrectly extend (14) to every variance-kernel vector.

## Kernel motion

Let

$$
\mathcal V(r)=\bigcap_{\alpha<\beta}\ker D_{\alpha\beta}(r)
=\ker S_M(r).
\tag{16}
$$

There is an unconditional smooth-section version of the transport statement. On a compact annulus let $\Phi(r)$ be a differentiable physical angular section in the common domain of the expressions below, with $\Phi(r)\in\mathcal V(r)$. Differentiating $D_{\alpha\beta}\Phi=0$ and using (15) gives

$$
\boxed{\quad
D_{\alpha\beta}\bigl(\Phi'-\overline M\Phi\bigr)=0
\qquad\text{for every }\alpha,\beta.
\quad}
\tag{17}
$$

Thus the mean-transport defect of a constrained section is itself in the constraint space. This is a consequence of the actual curvature algebra, not an assumed invariance of an arbitrary angular subspace.

To state its geometric form, suppose on an open radial interval that the closed spaces $\mathcal V(r)$ have orthogonal projections $R(r)$ satisfying the following regularity conditions. The projection is strongly differentiable on the sections used, its derivative has the indicated bounded action there, and $R$, $R'$ and $\overline M R$ map those sections into the common domains needed to differentiate $D_{\alpha\beta}R=0$. One sufficient setting is a smooth finite-rank kernel bundle of smooth vectors. No such regularity or finite-rank statement for the actual full kernel is proved here.

Applying (17) to sections of the form $R(r)u(r)$, and using the characterization of the full kernel in (16), yields

$$
\boxed{\quad
(I-R)R'R=(I-R)\overline M R.
\quad}
\tag{18}
$$

Indeed $D_{\alpha\beta}(R'-\overline M)R=0$ for every pair; its image is therefore in $\mathcal V$, whose normal projection is zero. This proof does not divide by a positive spectral gap of $S_M$.

For $\Phi=R\Phi$, differentiating the constraint $R\Phi=\Phi$ and using (18) gives

$$
(I-R)\Phi'=(I-R)\overline M\Phi.
\tag{19}
$$

The exact sixteen-charge form on a smooth compact radial test is

$$
q_H[\Phi]=\frac12\int
\left(\|\Phi'-\overline M\Phi\|^2
+\langle\Phi,S_M\Phi\rangle\right)\,dr.
\tag{20}
$$

On the constrained section, both the variance term and the normal part of the first norm vanish. Consequently

$$
\boxed{\quad
q_H[\Phi]
=\frac12\int
\|R\Phi'-R\overline M R\Phi\|^2\,dr,
\qquad \Phi=R\Phi.
\quad}
\tag{21}
$$

The covariant derivative $R\partial_r$ is the metric connection of the moving angular bundle. If the stated regularity permits Kato unitary transport $U$ with

$$
U'=[R',R]U,\qquad U^*RU=R(r_*),
\tag{22}
$$

then $R U'=0$ on the reference range. In the fixed coordinate $\Phi=Uz$, (21) becomes

$$
q_H[Uz]=\frac12\int\|z'-m_0(r)z\|^2\,dr,
\qquad
m_0=U^*R\overline M R U.
\tag{23}
$$

The drift $m_0$ is self-adjoint on the transported range. On a finite smooth bundle, the corresponding second-order expression is

$$
-\frac12\partial_r^2+\frac12(m_0^2+m_0').
\tag{24}
$$

The derivative term has no predetermined sign. In particular, replacing the moving angular derivative by a positive term $\|(I-R)R'\Phi\|^2$ while omitting the normal mean drift would change the actual energy. Equations (18)--(21) show the precise cancellation of that proposed term.

## Natural scale

With $r=\mathfrak s_N x$, $\mathfrak s_N=\sqrt d\,N^{-1/6}$, $h=d^{-1}$ and $M_\alpha=(d/\mathfrak s_N)k_\alpha$, the curvature relation becomes

$$
[k_\alpha,k_\beta]+h\,\partial_x(k_\alpha-k_\beta)
=e_{\alpha\beta}(k_\alpha-k_\beta).
\tag{25}
$$

Here $e_{\alpha\beta}=C_\beta k_\alpha C_\beta-k_\alpha$. Whenever the projection hypothesis above holds, (18) reads

$$
\boxed{\quad
h(I-R)\partial_xR\,R=(I-R)\overline k R.
\quad}
\tag{26}
$$

Even a bounded nonzero normal mean coefficient is therefore compatible with angular-kernel motion of order $h^{-1}$. Uniform bounds on the coefficients in the common-space radial system do not, by themselves, justify treating an exact full constraint kernel as slowly varying. On that kernel the normal contributions to $h\partial_x-\overline k$ cancel, rather than yielding a separate energy penalty.

## Remaining count

Formula (14) restricts common angular eigenvectors; it supplies no uniform estimate for approximate eigenvectors at the mass-window scale. Formula (21) identifies the exact constrained radial form; it supplies neither a smooth finite-rank full kernel nor a spectral separation from its complement. Formula (8) further requires that any use inside the actual fixed finite angular reduction retain the outgoing mean energy.

A count still needs information on the actual tangent drift and boundary behavior, or quantitative control of sections with small but nonzero full variance. If a regular finite constrained bundle is available, its low radial levels depend on the matrix drift in (23), including its derivative and the two radial boundary conditions. The existence of the bundle and its dimension alone do not determine that count. No positive spectral atom or exclusion of a massive window follows from the identities in this note.
