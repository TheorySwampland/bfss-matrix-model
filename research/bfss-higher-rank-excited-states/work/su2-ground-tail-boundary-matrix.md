# SU(2) ground tail boundary matrix

Date: 2026-10-25. Batch: 107. The [entry](../ENTRY.md) and current next step 2 were read fully. The compact-core matching problem has an exact positive boundary form and an exact finite matrix criterion for tail injectivity and nonzero compact incidence. The full high-boundary inverse remains in that matrix. No sign or rank of its unevaluated entries is asserted.

The inputs are the actual [zero-energy core construction](su2-zero-core-inversion.md), [ground amplitude and zero-response theorem](su2-ground-force-valley-response.md), [growing exterior solution](su2-ground-tail-core-obstruction.md), and [exact exterior stable singlet](su2-exact-exterior-stable-singlet.md). The companion [charge Cauchy identity](su2-charge-cauchy-matching.md) gives the individual tangential charge boundary operators and their exact opposite-normal cancellation. The new deductions await independent review. No preceding exterior construction or unchanged calculation is repeated.

## Physical boundary and Poisson map

Fix a sufficiently distant smooth invariant proper interface \(\Sigma\), with bounded interior \(\Omega_i\) and whole physical exterior \(\Omega_e\). Work on the unreduced Cartesian configuration space, imposing physical gauge equivariance, the even Spin(9)-singlet restriction and the actual finite identifications. Let \(\mathscr B=L^2_{\rm phys,s}(\Sigma)\).

The accepted interior Dirichlet operator has a strictly positive first eigenvalue. The actual exterior zero Dirichlet inverse exists in its weighted spaces and has no zero kernel. They define exact zero Poisson maps

\[
P_jb=L_jb-E_j(0)HL_jb,\qquad
j=i,e,
\tag{BM1}
\]

initially on \(H^{3/2}_{\rm phys,s}(\Sigma)\), where \(L_j\) is a compact collar lift. Their weak extensions use \(H^{1/2}\) trace and \(H^{-1/2}\) conormal spaces. The exterior map includes the full fast complement and its nonlocal response.

Let \(n_j\) be the outward normal from \(\Omega_j\), and define

\[
N_jb=\tfrac12\partial_{n_j}P_jb,\qquad
M=N_i+N_e,\qquad
\mathcal Pb=(P_ib,P_eb).
\tag{BM2}
\]

The pair \(\mathcal Pb\) has a common trace. Its exterior component is in \(L^2\) and the physical charge form domain by the actual zero bootstrap; no global ground equation is presumed. Gluing the equal traces gives a global form-domain field.

## Positive matching form

Integration by parts, first for smooth traces and then by form closure, gives

\[
\boxed{
\langle b,Mb\rangle_\Sigma
=q_H[\mathcal Pb]
=\frac1{16}\sum_{\alpha=1}^{16}
\left(
\|Q_\alpha P_ib\|_{\Omega_i}^2+
\|Q_\alpha P_eb\|_{\Omega_e}^2
\right)\ge0.
}
\tag{BM3}
\]

There is no missing interface term: the Schrödinger conormals produce \(M\), while the opposite first-order boundary terms cancel because the traces agree. Neither individual Schrödinger DN map is declared nonnegative.

The operator \(M\) has scalar principal symbol \(|\xi|_\Sigma I\), and is a self-adjoint nonnegative elliptic order-one operator on \(\mathscr B\), with domain \(H^1_{\rm phys,s}(\Sigma)\) and form domain \(H^{1/2}_{\rm phys,s}(\Sigma)\). Its kernel is finite dimensional. The actual trace map gives an isomorphism

\[
\boxed{
\gamma:\mathscr G=\ker H\xrightarrow{\ \sim\ }\ker M,
\qquad \gamma^{-1}b=\mathcal Pb.
}
\tag{BM4}
\]

Indeed \(Mb=0\) matches the two conormals, or equivalently makes every summand of (BM3) zero. The glued field is then a global physical ground vector. Conversely a ground vector has these matching data. A zero ground trace would give an interior Dirichlet zero mode, hence vanishing by unique continuation. Operator-domain identification may also be obtained directly from the global form identity and form-core testing.

For a boundary trace \(b\) of an exact exterior common-charge field, uniqueness of the exterior Dirichlet solution identifies that field with \(P_eb\). Equation (BM3) then becomes the exact core test

\[
\boxed{
\langle b,Mb\rangle_\Sigma
=\frac1{16}\sum_\alpha\|Q_\alpha P_ib\|^2.
}
\tag{BM5}
\]

Thus this exterior field matches a global ground vector exactly when the interior charge energy is zero. Its inner trace is retained. Positivity supplies a nonnegative mismatch, not an automatically strict one.

If the interior and exterior fields are both common-charge solutions with the same trace, no additional first-order matching condition is missing. In the decomposition
\(Q_\alpha=-ic_\alpha(n)\partial_n+Q_\alpha^{\tan}+\mathcal P_\alpha\),
one has \(c_\alpha(n)^2=I/2\). The common tangential trace and any one charge equation determine the same normal derivative from both sides. This agrees with the conormal criterion in (BM4).

## A concrete tail covector

Let \(\Psi_+\) be the actual exterior growing zero solution, with zero Dirichlet trace on \(\Sigma\), normalized by retained leading term \(r^2\Xi\). It includes its complete complementary reconstruction. Write \(n\) for the normal pointing from the core into the exterior and set

\[
\nu_+=\tfrac12\partial_n\Psi_+|_\Sigma.
\tag{BM6}
\]

This is a smooth physical boundary field. The retained coefficient of \(P_eb\) has an actual \(r^{-9}\) amplitude, denoted \(\ell(b)\). The exterior Green identity gives

\[
\boxed{
\ell(b)=\frac2{11}\langle\nu_+,b\rangle_\Sigma.
}
\tag{BM7}
\]

The coefficient \(11/2\) is the same radial Wronskian as in the accepted growing-solution proof. At the inner boundary \(\Psi_+=0\); its only boundary contribution is the displayed conormal pairing. At infinity the full fast cross terms vanish by the accepted complementary weights. Hence the formula contains the actual full boundary conormal, not a scalar-channel approximation at \(\Sigma\).

The amplitude proof applies to these singlet exterior Poisson fields: their cut equation has compact collar source and the same exact Schur reduction. It does not require the global ground charge equations. Formula (BM7) also extends \(\ell\) continuously to \(L^2(\Sigma)\).

On the matched space,

\[
\mathsf A\mathcal Pb=\ell(b),\qquad b\in\ker M.
\tag{BM8}
\]

Consequently the rank-one boundary augmentation has

\[
\boxed{
\ker(M+\ell^*\ell)
=\ker M\cap\ker\ell
=\gamma(\ker\mathsf A).
}
\tag{BM9}
\]

All kernels are taken on the actual physical singlet space. A nonzero vector in (BM9) gives a global zero-tail ground vector; the accepted theorem then gives all polynomial moments. Exact exterior exponential traces have \(\ell(b)=0\), but no converse exponential regularity is needed here.

## Exact finite reduction

Choose the invariant reference operator
\(\Lambda=(1-\Delta_\Sigma)^{1/2}\), acting on the full boundary Clifford bundle, with the invariant restriction understood. Since the principal symbols agree,

\[
M=\Lambda+K_0,\qquad
K_0:\mathscr B\longrightarrow\mathscr B
\quad\text{bounded and self-adjoint}.
\tag{BM10}
\]

Choose \(\mu>\|K_0\|+1\), let \(L=\mathbf1_{\{\Lambda\le\mu\}}\), and let \(U=1-L\). The low space \(L\mathscr B\) is finite dimensional. On the high space,

\[
D=UMU\ge(\mu-\|K_0\|)U>0.
\tag{BM11}
\]

The inverse \(D^{-1}\) is the complete high-boundary inverse, with its order-one domain. It is not replaced by a finite truncation. Define

\[
\begin{aligned}
\mathfrak R x&=x-D^{-1}UMLx,\\
\mathsf S&=LML-LMU D^{-1}UML,\\
\lambda&=\ell\,\mathfrak R,
\qquad x\in L\mathscr B.
\end{aligned}
\tag{BM12}
\]

The matrix \(\mathsf S\) is Hermitian and nonnegative. Completing the high-variable square gives

\[
\langle x+y,M(x+y)\rangle
=\langle x,\mathsf Sx\rangle
+\left\langle y+D^{-1}UMLx,\,
D\bigl(y+D^{-1}UMLx\bigr)\right\rangle.
\tag{BM13}
\]

Thus \(\ker M=\mathfrak R\ker\mathsf S\). The high component in every candidate ground trace is fixed exactly by \(\mathfrak R\).

There is also an exact finite Schur matrix for the augmented operator. Put

\[
c=\ell U D^{-1}U\ell^*\ge0,\qquad
\mathsf S_{\rm aug}
=\mathsf S+\frac1{1+c}\lambda^*\lambda.
\tag{BM14}
\]

Eliminating the high block of \(M+\ell^*\ell\), or completing the same square with the rank-one term retained, gives precisely \(\mathsf S_{\rm aug}\). In particular,

\[
\boxed{
\begin{aligned}
\mathsf A\text{ is injective on }\mathscr G
&\Longleftrightarrow \mathsf S_{\rm aug}>0,\\
\mathsf A\ne0
&\Longleftrightarrow \lambda|_{\ker\mathsf S}\ne0,\\
\dim\ker\mathsf A
&=\dim\ker\mathsf S_{\rm aug}.
\end{aligned}
}
\tag{BM15}
\]

Strict positivity includes the vacuous zero-ground-space case in the first line. These are finite-dimensional tests on explicit actual boundary maps. The full high-frequency and fast information survives in \(D^{-1}\), the Poisson maps and \(\nu_+\).

## Compact-incidence norm and coercivity

Let \(K=\ker\mathsf S\). The physical ground norm is represented on this finite space by the positive Gram matrix

\[
\mathsf G_K[x,y]
=\langle\mathcal P\mathfrak R x,\mathcal P\mathfrak R y\rangle_{L^2},
\qquad x,y\in K.
\tag{BM16}
\]

It is positive definite because the trace map is injective. With \(\lambda_K=\lambda|_K\), the compact source \(T\) from the accepted growing-exterior construction satisfies

\[
\boxed{
\|GT\|^2
=\frac{121}{4}\lambda_K\mathsf G_K^{-1}\lambda_K^*.
}
\tag{BM17}
\]

The right side is zero when \(K=0\). This follows from
\(GT=-(11/2)\mathsf A^*1\) and the exact ground Gram, so no Euclidean normalization of a boundary null vector is substituted for its physical \(L^2\) normalization.

If the finite matrix \(\mathsf S_{\rm aug}\) is strictly positive, the positive high block and ellipticity give the actual coercive estimate

\[
\|b\|_{H^{1/2}(\Sigma)}^2
\le C\bigl(\langle b,Mb\rangle+|\ell(b)|^2\bigr).
\tag{BM18}
\]

Conversely (BM18) excludes the kernel in (BM9) and implies that matrix condition. Restricted to exact exterior stable traces, \(\ell(b)=0\) and (BM5) turn it into a lower bound for the interior charge energy. This is a compact-core estimate; it does not conflict with the existence of exponentially decreasing common-charge solutions on an unrestricted exterior.

Without assuming strict positivity, the same elliptic spectral argument gives coercivity modulo the finite space \(\ker M\cap\ker\ell\). Thus only finitely many combinations of zero-tail exterior traces can match global ground vectors, although the actual exterior stable space need not be finite dimensional.

## Remaining incidence

The unresolved quantities are the finite null space of \(\mathsf S\) and the action of its actual tail row \(\lambda\). Neither positivity of the global charge form nor existence of exterior stable fields determines their intersection. In particular (BM5) does not make every stable trace match, and nonnegativity does not supply the strict bound in (BM18).

Equations (BM12)–(BM17) provide concrete targets for a certified core computation or a further analytic coercive argument. No entries have been evaluated here, and no global ground existence, uniqueness, tail nonvanishing or injectivity is claimed. The finite center Clifford spectator tensors through the construction; the single tail row refers to the child problem before that tensor product.
