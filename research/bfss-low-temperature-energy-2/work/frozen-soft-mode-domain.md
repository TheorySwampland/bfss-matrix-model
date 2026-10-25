# Frozen soft-mode domain bound

A scalar harmonic regulator controls the soft modes of a frozen quadratic supercharge on its original bounded normal domain. The argument never sends that domain through a Williamson transformation. It retains the controlled heat product of the hard modes, costs only a polynomial factor for each soft mode, and uses the center-radius identity to avoid a rank-squared logarithm of the rank.

Combined with [robust spinor selection](robust-spinor-selection.md), this closes that note's compact-domain step for frozen coefficient matrices with a uniformly elliptic physical momentum coefficient. It does not compare a variable-coefficient angular chart with its frozen operator. The [entry](../ENTRY.md) was read in full, and the Markdown style skill was applied. The proof below is an elementary quadratic form and oscillator calculation. The deduction has not undergone independent review.

## Quadratic supercharge on the original domain

Let \(q,p\in\mathbb R^D\) be canonical position and momentum coordinates, with \(p=-i\nabla_q\). Let \(\theta\) be \(2D\) Majoranas, normalized by \(\{\theta_a,\theta_b\}=\delta_{ab}\). Write

\[
Q=\theta^{\mathsf T}(Ap+Bq),
\qquad C=(A\ B),
\qquad A^{\mathsf T}A\succeq\kappa I_D,
\quad \kappa>0.
\tag{1}
\]

The matrices \(A,B\) are real and constant. The square on the Schwartz core is

\[
H=Q^2
=\frac12\Xi^{\mathsf T}G\Xi+F,
\qquad G=C^{\mathsf T}C,
\quad \Xi=(p,q),
\tag{2}
\]

where the bosonic expression is Weyl ordered and the constant fermion matrix is determined by \(CJC^{\mathsf T}\). Denote its \(D\) nonnegative frequency parameters by \(\nu_1\ge\cdots\ge\nu_D\ge0\), including zeros. They are also the symplectic frequency parameters of \(G\), by continuity from invertible \(C\). The square may have free or magnetically flat directions and need not have a finite full-space trace.

Let \(\Omega\subset\{|q|\le L\}\) be any bounded open set. The Dirichlet form is the closure of \(\|Q\psi\|^2\) on compactly supported smooth spinors in \(\Omega\). Uniform ellipticity in (1), boundedness of \(q\) on \(\Omega\), and the elementary first-order form bounds give a closed form with compact resolvent. No regularity of \(\partial\Omega\) beyond that definition is needed.

For \(a>0\), add a physical coordinate regulator:

\[
H_a=H+\frac a2|q|^2,
\qquad
G_a=G+a\begin{pmatrix}0&0\\0&I_D\end{pmatrix}.
\tag{3}
\]

The full matrix \(G_a\) is positive definite. On the original Dirichlet domain,

\[
H^D\succeq H_a^D-\frac a2L^2.
\]

Min-max, followed by enlargement of the regulated Dirichlet form domain to the full-space form domain, proves

\[
\boxed{
\operatorname{Tr}e^{-\beta H^D}
\le e^{\beta aL^2/2}\operatorname{Tr}e^{-\beta H_a}.
}
\tag{4}
\]

The sign and placement of the regulator matter: it is added before taking the full-space trace, and its bounded cost on \(\Omega\) is paid explicitly. There is no comparison with the divergent unregulated full trace.

## Regulated frequency

Put \(b=\|B\|\) and \(T=(A^{\mathsf T}A)^{-1}A^{\mathsf T}B\). Then \(\|T\|\le b/\sqrt\kappa\). Orthogonally decomposing \(Bq\) into the range of \(A\) and its complement gives

\[
\begin{aligned}
\langle(p,q),G_a(p,q)\rangle
&=|A(p+Tq)|^2+|(1-P_A)Bq|^2+a|q|^2\\
&\ge\kappa|p+Tq|^2+a|q|^2.
\end{aligned}
\tag{5}
\]

Also

\[
|p|^2+|q|^2
\le2|p+Tq|^2+(1+2b^2/\kappa)|q|^2.
\]

Consequently

\[
\boxed{
G_a\succeq h_a I_{2D},
\qquad h_a=\frac{\kappa a}{\kappa+2b^2+2a}.
}
\tag{6}
\]

Every symplectic frequency \(\omega_j(a)\) of \(G_a\) is at least \(h_a\). Indeed, the inverse of \(G_a^{1/2}JG_a^{1/2}\) has norm at most \(h_a^{-1}\).

With frequencies in decreasing order, positive-semidefinite monotonicity gives

\[
\boxed{\omega_j(a)\ge\nu_j,\qquad 1\le j\le D.}
\tag{7}
\]

One direct proof for strictly positive matrices is to write
\(G_2^{1/2}JG_2^{1/2}=T_0(G_1^{1/2}JG_1^{1/2})T_0^{\mathsf T}\), with \(T_0=G_2^{1/2}G_1^{-1/2}\). If \(G_2\succeq G_1\), then \(s_{\min}(T_0)\ge1\). The Hermitian min-max principle on positive spectral subspaces of \(iG_1^{1/2}JG_1^{1/2}\) proves the ordered positive-eigenvalue comparison. Approximation by positive matrices proves (7) when \(G\) is singular.

The constant fermion term in (2) is unchanged by the regulator. Its lowest energy is \(-\frac12\sum_j\nu_j\), while the regulated boson ground energy is \(\frac12\sum_j\omega_j(a)\). Thus the new ground shift is nonnegative, and the exact trace is

\[
\operatorname{Tr}e^{-\beta H_a}
=\exp\!\left[-\frac\beta2\sum_j(\omega_j(a)-\nu_j)\right]
\prod_{j=1}^D\frac{1+e^{-\beta\nu_j}}{1-e^{-\beta\omega_j(a)}}.
\tag{8}
\]

This formula includes each zero fermion frequency, which contributes a numerator equal to two. No vacuum-energy subtraction is introduced.

## Hard and soft mode

Suppose the first \(D-R\) frequencies have a known hard-mode heat product. By (7), their factors in (8) are bounded by \(\coth(\beta\nu_j/2)\). For the remaining \(R\) frequencies, (6) and \((1-e^{-x})^{-1}\le1+x^{-1}\) give

\[
\frac{1+e^{-\beta\nu_j}}{1-e^{-\beta\omega_j(a)}}
\le2\left(1+\frac1{\beta h_a}\right).
\]

Dropping only the nonpositive exponential in (8), equation (4) becomes

\[
\boxed{
\operatorname{Tr}e^{-\beta H^D}
\le e^{\beta aL^2/2}
\prod_{j=1}^{D-R}\coth(\beta\nu_j/2)
\left[2\left(1+\frac{\kappa+2b^2+2a}{\beta\kappa a}\right)\right]^R.
}
\tag{9}
\]

The same proof works for a direct sum of coefficient blocks, with \(D_e\), \(R_e\), and \(b_e\) attached to each block, and one common coordinate regulator \(a|q|^2/2\). The exponential domain cost is still paid once for the total \(L^2\), while the last factor is the product of the block factors to powers \(R_e\). The physical domain need not factor across those blocks.

## Matrix-model radius budget

Apply the block version to frozen normal pairs \(e=(i,j)\), with

\[
D_e=16n_in_j,
\quad \Delta=n^2-\sum_i n_i^2,
\quad D=8\Delta,
\quad r_e=|c_i-c_j|,
\quad n=\sum_i n_i\le N.
\tag{10}
\]

Use the physical canonical normal variable \(q=\sqrt N\,Y\). Assume the frozen coefficient bounds

\[
A_e^{\mathsf T}A_e\succeq\kappa I,
\qquad \|B_e\|\le C_1r_e,
\tag{11}
\]

with \(\kappa,C_1\) independent of rank and pair gap. The small dimensionless coefficient perturbations in [robust spinor selection](robust-spinor-selection.md) have (11) whenever their physical momentum columns retain the scalar-center ellipticity. This is a hypothesis to be checked for an actual chart, not a conclusion of symplectic frequency control alone.

Suppose the original domain and center locations obey

\[
|q|^2\le C_0N^2y^2,
\qquad
\sum_i n_i|c_i|^2\le C_0Ny^2,
\qquad y\ge1.
\tag{12}
\]

The weighted identity

\[
\begin{aligned}
\sum_{i<j}n_in_j|c_i-c_j|^2
&=n\sum_i n_i|c_i|^2-\left|\sum_i n_ic_i\right|^2\\
&\le C_0N^2y^2
\end{aligned}
\tag{13}
\]

is what removes the apparently dangerous largest-gap factor. Choose

\[
\Xi=1+y^2,\qquad a=\Xi^{-1}.
\tag{14}
\]

For \(\beta\) in a fixed compact positive interval \(I\), each soft logarithm in (9) is at most

\[
C_{I,\kappa,C_1}+2\log\Xi+
\log\left(1+\frac{r_e^2}{\Xi}\right).
\tag{15}
\]

Since \(R_e\le D_e\), equations (10), (13), and \(\log(1+x)\le x\) imply

\[
\sum_eR_e\log\left(1+\frac{r_e^2}{\Xi}\right)
\le\frac{16}{\Xi}\sum_{i<j}n_in_jr_{ij}^2
\le16C_0N^2.
\tag{16}
\]

The regulator cost also satisfies \(\beta aL^2/2\le C_IN^2\). Therefore, if

\[
\sum_e\sum_{j=1}^{D_e-R_e}
\log\coth(\beta\nu_{e,j}/2)\le C_I\Delta,
\qquad R=\sum_eR_e,
\tag{17}
\]

then the original-domain Dirichlet trace has the bound

\[
\boxed{
\log\operatorname{Tr}e^{-\beta H^D}
\le C_IN^2+C_I R\log(\mathrm e+y).
}
\tag{18}
\]

Neither the maximum pair gap nor a factor \(N^2\log N\) appears. The rank-squared term in (18) uses the ambient radius bound once. Repeated use in a recursive block argument requires corresponding additive radius accounting and is not obtained merely by charging \(C_IN^2\) at every node.

## Composition with the spinor rank budget

For the frozen perturbed coefficient family in [robust spinor selection](robust-spinor-selection.md), fix \(0<p<4\). Its selected spinor gives the hard product (17) and

\[
R\le C_p\Delta\varepsilon^{2p},
\tag{19}
\]

provided the dimensionless coefficient perturbation is at most \(\varepsilon\), and \(\beta\min_e r_e\) is bounded below as required there. Under the independent physical ellipticity and radius hypotheses (11)–(12), equations (18)–(19) prove

\[
\boxed{
\log\operatorname{Tr}e^{-\beta H^D}
\le C_{I,p}N^2+
C_{I,p}\Delta\varepsilon^{2p}\log(\mathrm e+y).
}
\tag{20}
\]

In particular, \(\varepsilon^{2p}\log(\mathrm e+y)\le C\) is sufficient for an \(e^{C_IN^2}\) frozen normal Dirichlet heat bound, including singular perturbed coefficient matrices and every fast charge sector. No positive lower bound is imposed on the uncontrolled symplectic frequencies.

The estimate closes a specific domain issue: bounded physical normal coordinates can control the omitted soft modes without a bound on the Williamson transformation of the domain. It leaves the actual coefficient-freezing comparison, slow derivatives, scalar and spin connections, angular radius constraint, and joint Gauss implementation to be proved. A frozen mode count and the scalar regulator do not provide those operator transfers.
