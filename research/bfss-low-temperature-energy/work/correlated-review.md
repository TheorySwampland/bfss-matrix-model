# Correlated trial review

Independent mathematical review of [single-matrix fermion correlation](single-matrix-algebra.md) and the Gaussian operator lemma in [Gram entropy](gram-entropy.md). The [entry](../ENTRY.md), repository exploration instruction, and [Gibbs trial](gibbs-trial.md) were read. The requested reference to section 8 of the latter does not match its current unnumbered section structure; its correlated-fermion section supplies the conventions used here. No non-exploration instruction was consulted.

The reviewed kinetic bound and Gaussian operator lemma are valid. The argument below independently checks the Berry connection, metric coefficient, divided-difference comparison, kinetic cancellation, and operator rather than trace control. These results concern trial families and do not establish the target low-temperature law or any full-sequence planar limit.

## Berry connection

Use the spin basis of the algebra note, with \(\Gamma^1=\operatorname{diag}(1_8,-1_8)\), and write \(c=(u+iv)/\sqrt2\). For each spin copy and every real skew color matrix \(C_X\),

\[
F_1(X)=\frac i2\left(c^{\mathsf T}C_Xc+c^{\dagger\mathsf T}C_Xc^\dagger\right).
\]

The fixed phase rotation \(b=e^{i\pi/4}c\) gives

\[
F_1(X)=\frac12\left(b^{\mathsf T}C_Xb-b^{\dagger\mathsf T}C_Xb^\dagger\right).
\]

All creation and annihilation matrices have real entries in the \(b\)-occupation basis. Since the displayed expression is self-adjoint, it is real symmetric for every \(X\). The vacuum is real in this same fixed basis. Therefore the normalized vector

\[
u_\tau(X)=\frac{e^{-\tau F_1(X)/2}|0_J\rangle}
{\|e^{-\tau F_1(X)/2}|0_J\rangle\|}
\]

and all its coordinate derivatives are real. Its norm is everywhere nonzero, so this is a global phase convention. Differentiating its unit norm proves

\[
\langle u_\tau,\partial_Yu_\tau\rangle=0.
\]

No gauge-dependent diagonalization of \(X\), choice of eigenvectors near degeneracy, or local Berry gauge is needed.

## Metric coefficient

For the Hermitian covariance convention \(Q_{ab}=-\langle[\psi_a,\psi_b]\rangle\), a pure Gaussian satisfies \(Q^2=1\). Its tangent norm orthogonal to the state is

\[
g(Y,Y)=\frac1{16}\operatorname{Tr}_{16d}(\partial_YQ)^2.
\]

The coefficient follows directly at a Fock vacuum: a tangent orthogonal to the vacuum has the form \(\sum_{a<b}z_{ab}c_a^\dagger c_b^\dagger|0\rangle\), whose norm squared is \(\sum_{a<b}|z_{ab}|^2\). The covariance derivative has squared Hilbert–Schmidt norm \(16\sum_{a<b}|z_{ab}|^2\). Orthogonal changes of Majorana basis preserve both quantities. The Berry calculation above identifies this metric with the full derivative norm for the stated global phase.

With \(D=D_X=iC_X\), \(B=D_Y\), \(f(s)=\operatorname{sech}(\tau s)\), and \(h(s)=\tanh(\tau s)\), the covariance formula is

\[
Q=iJ\otimes f(D)-\Gamma^1\otimes h(D).
\]

The squares of \(iJ\) and \(\Gamma^1\) are both the identity, their spin traces are 16, and their mixed trace vanishes. Thus

\[
g(Y,Y)=\operatorname{Tr}_{\rm ad}
\left((\mathrm df_D[B])^2+(\mathrm dh_D[B])^2\right).
\]

This checks the cancellation of the spin dimension against the metric factor 16.

## Divided difference

The real curve \(s\mapsto(f(s),h(s))\) satisfies

\[
f'(s)^2+h'(s)^2=\tau^2\operatorname{sech}^2(\tau s)=\tau h'(s).
\]

For \(a\ne b\), integral Cauchy–Schwarz gives

\[
f^{[1]}(a,b)^2+h^{[1]}(a,b)^2
\le\tau h^{[1]}(a,b).
\]

The same inequality holds at \(a=b\) by continuity, and for either sign of \(\tau\). In an eigenbasis of \(D\), multiply this scalar inequality by \(|B_{rs}|^2\) and sum. For

\[
L(X)=4\operatorname{Tr}_{\rm ad}\log\cosh(\tau D_X),
\]

the spectral-trace differentiation rule gives

\[
\operatorname{Hess}L(X)[Y,Y]
=4\tau\sum_{r,s}h^{[1]}(\kappa_r,\kappa_s)|B_{rs}|^2.
\]

Consequently \(g(Y,Y)\le\operatorname{Hess}L[Y,Y]/4\). This is a matrix divided-difference statement; replacing the derivative of a matrix function by its scalar derivative without resolving the off-diagonal terms would not justify it.

## Kinetic cancellation

Let \(p(X)=\mathcal Z^{-1}e^{-N\omega\operatorname{Tr}X^2+L(X)}\) be the normalized density of the first matrix. The other eight matrices retain their independent Gaussian density. The Berry connection vanishes, hence the first-matrix kinetic expectation is

\[
\langle T_1\rangle
=\frac1{8N}\mathbb E_p|\nabla\log p|^2
+\frac1{2N}\mathbb E_p\sum_a g(t^a,t^a).
\]

Gaussian tails dominate the at-most-linear growth of \(L\), and the derivatives of \(L\) needed here are bounded at fixed \(N,\tau\). Integration by parts therefore yields the Fisher-information identity

\[
\mathbb E_p|\nabla\log p|^2
=-\mathbb E_p\Delta\log p
=2N\omega d-\mathbb E_p\Delta L.
\]

Adding the kinetic contribution \(2d\omega\) from the remaining eight matrices proves

\[
\langle T\rangle
=\frac{9d\omega}{4}
-\frac1{8N}\mathbb E_p\Delta L
+\frac1{2N}\mathbb E_p\sum_a g(t^a,t^a)
\le\frac{9d\omega}{4}.
\]

The factors \(1/(8N)\) and \(1/(2N)\) are both correct. The bound holds for every finite \(N\ge2\), \(\omega>0\), and real \(\tau\).

## Gaussian operator lemma

For finite-dimensional self-adjoint matrices \(A_i\), independent standard real Gaussian variables \(g_i\), and \(X=\sum_i g_iA_i\), define \(\sigma^2=\|\sum_iA_i^2\|\). The claim

\[
I\preceq\mathbb E e^{uX}\preceq e^{u^2\sigma^2/2}I
\]

is valid. The following checks the operator step explicitly.

Represent Gaussian multiplication on symmetric Fock space. On degree \(k\), the raising operator can be written as a composition of the insertion map

\[
\xi\longmapsto\sum_i e_i\otimes A_i\xi
\]

with orthogonal symmetrization, multiplied by \(\sqrt{k+1}\). The insertion map has norm at most \(\sigma\), because its squared norm is \(\langle\xi,(\sum_iA_i^2)\xi\rangle\). Therefore the raising block obeys \(\|C_k\|\le\sqrt{k+1}\sigma\); the lowering block is its adjoint.

Compressing the \(2p\)-th power to degree zero yields a finite sum over vacuum-return paths that move up or down one degree at each step and never pass below zero. Submultiplicativity bounds each path by the corresponding one-mode scalar creation-annihilation weight times \(\sigma^{2p}\). Summing these positive scalar weights gives the scalar Gaussian moment. Thus

\[
\|\mathbb E X^{2p}\|\le(2p-1)!!\,\sigma^{2p}.
\]

Each even moment is positive semidefinite. The odd moments vanish by Gaussian symmetry. Since \(\|X\|\le(\sum_i\|A_i\|^2)^{1/2}|g|\), the exponential series is integrable term by term. Hence

\[
\mathbb E e^{uX}
=\sum_{p\ge0}\frac{u^{2p}}{(2p)!}\mathbb E X^{2p}
\preceq\sum_{p\ge0}\frac{u^{2p}(2p-1)!!\sigma^{2p}}{(2p)!}I
=e^{u^2\sigma^2/2}I.
\]

The lower bound follows from \(\mathbb E e^{uX}=\mathbb E\cosh(uX)\succeq I\). The argument proves operator control directly and does not infer it from a trace-mgf inequality. It makes no stronger claim with \(\exp((u^2/2)\sum_iA_i^2)\) in place of the scalar upper bound.

## Casimir coefficient

The ancillary estimate in the Gram note was also checked. Every weight of \(\bigwedge(\mathbb C^k\otimes\mathfrak{sl}_N)\) lies below \(2k\rho\) in root order, because each positive root has at most \(k\) occupied copies. For a dominant highest weight \(\lambda\le2k\rho\), the Casimir \((\lambda,\lambda+2\rho)\) is at most \(4k(k+1)\|\rho\|^2=k(k+1)Nd/3\). With four complex species in each of the two eight-real-species sectors, the inequality \((Q_+^a-Q_-^a)^2\preceq2(Q_+^a)^2+2(Q_-^a)^2\) gives \(80Nd/3\) per spatial index and \(240Nd\) after summing nine indices. This reproduces the exponent \(60\tau^2d/\omega\) in the Gram comparison. No factor or root-normalization discrepancy was found.

## Finite-tilt energy bound

The subsequent [uniform correlated variational bound](single-matrix-bound.md) also passes review. The radius estimate follows from

\[
d=2N\omega\mathbb E_{\rho_\tau}R^2
-\mathbb E_{\rho_\tau}X\cdot\nabla L_\tau,
\qquad
0\le X\cdot\nabla L_\tau\le8N\tau^2R^2.
\]

The resulting bounds are \(d/(2N\omega)\le\mathbb E R^2\le d/[2N(\omega-4\tau^2)]\) for \(4\tau^2<\omega\), with the correct inequality direction.

For an independent check of the traceless Gaussian fourth moment, put \(v=(2N\omega)^{-1}\) and decompose an ordinary GUE matrix as \(G=X+sI\), where \(X\) is the traceless Gaussian matrix and \(s\) is independent with variance \(v/N\). Wick contraction for ordinary GUE gives \(\mathbb E\operatorname{Tr}G^4=(2N^3+N)v^2\). Since \(\mathbb E\operatorname{Tr}X^2=dv\), expansion of \((X+sI)^4\) yields

\[
\begin{aligned}
\mathbb E\operatorname{Tr}X^4
&=(2N^3+N)v^2-6\frac vN(dv)-3N\left(\frac vN\right)^2\\
&=(2N^3-5N+3/N)v^2.
\end{aligned}
\]

The independent scalar-radius identity \(\mathbb E R^4=d(d+2)v^2\), together with

\[
\sum_{i<j}(\lambda_i-\lambda_j)^4
=N\operatorname{Tr}X^4+3(\operatorname{Tr}X^2)^2,
\]

then gives precisely \(5d/(4\omega^2)\) for the expected root fourth power. Thus \(\log\cosh z\ge z^2/2-z^4/12\) and Jensen produce

\[
\ell(\tau)=\log Z_{\tau,\omega}
\ge\frac{2d\tau^2}{\omega}-\frac{5d\tau^4}{6\omega^2}.
\]

Convexity and \(\ell(0)=0\) imply \(\ell'(\tau)\ge\ell(\tau)/\tau\) for \(\tau>0\); applying the minus sign in \(\langle F\rangle=-\ell'\) gives the stated Yukawa upper bound. This secant estimate is deliberately weaker by a factor two at the origin; it does not contradict the exact slope.

The quartic pair count is 56 ordered pairs among the other eight matrices and 16 ordered pairs involving \(X_1\). For an independent traceless Gaussian \(Y\), the identity \(\mathbb E_Y[-\operatorname{Tr}[X,Y]^2]=R^2/\omega\) gives the potential \(7d/\omega^2+(4N/\omega)\mathbb E R^2\). The scalar-mass contribution is \(2dm^2/\omega+(Nm^2/2)\mathbb E R^2\). It is sharper to retain the exact radial identity,

\[
\mathbb E_{\rho_\tau}R^2
=\frac{d+\tau\ell'(\tau)}{2N\omega},
\]

which follows because \(X\cdot\nabla L_\tau=\tau\partial_\tau L_\tau\) and \(\mathbb E_{\rho_\tau}\partial_\tau L_\tau=\ell'(\tau)\). This identity is valid for all finite \(\tau\), since the original norm grows at most exponentially in \(R\) and the Gaussian tails justify integration by parts. Define \(b=2/\omega^2+m^2/(4\omega)\). Combining the exact radius, potential, and Yukawa terms with the reviewed kinetic estimate gives

\[
\frac{\langle H_{N,m}\rangle}{d}
\le c_m(\omega)-(1-b\tau)\frac{\ell'(\tau)}d
\le c_m(\omega)-(1-b\tau)
\left(\frac{2\tau}{\omega}-\frac{5\tau^3}{6\omega^2}\right)
\quad\text{if }b\tau\le1.
\]

The sign condition \(b\tau\le1\) is required for the second inequality. No restriction \(4\tau^2<\omega\) is needed for this argument.

At \(\omega=2\), \(\tau=2/3\), the lower derivative bound is \(49/81\) and \(1-b\tau=2/3-m^2/12\), which is nonnegative for \(m^2\le8\). Exact rational arithmetic therefore gives

\[
\frac{\langle H_{N,m}\rangle}{d}
\le\frac{6169}{972}+\frac{2285}{1944}m^2.
\]

The improvement over \(27/4+(9/8)m^2\) is \(98/243-49m^2/972\), and at \(0\le m\le1\) it is at least \(343/972\). These are ground-energy and pressure variational estimates with the stated singlet trial vector; they imply no thermal-energy upper bound.

## Gaussian-chaos kinetic extension

The creation-block proof of the operator lemma also proves the new kinetic estimate proposed for the full nine-matrix tilt. This extension is valid for both a single initial fermion vector and a mixture of \(M\) orthonormal initial vectors. Write \(g=\sqrt{2N\omega}\,x\), \(F(x)=X(g)=\sum_i g_iA_i\), and \(t=|\tau|\sigma/2\). Let \(\Pi_k\) project onto degree \(k\) of Gaussian chaos. Summing the block bounds over all paths from degree zero to degree \(k\) gives

\[
\|\Pi_k e^{-\tau X/2}(\Omega\otimes\chi)\|
\le e^{t^2/2}\frac{t^k}{\sqrt{k!}}\|\chi\|.
\]

Indeed, the positive scalar path sum is the degree-\(k\) coefficient of \(e^{t(a+a^\dagger)}\Omega\), and the Baker–Campbell–Hausdorff identity gives exactly the displayed coefficient. Squaring and summing proves, for the Gaussian-chaos number operator \(\mathcal N\) and every \(s>0\),

\[
\sum_{j=1}^M
\langle e^{-\tau X/2}\chi_j,e^{s\mathcal N}e^{-\tau X/2}\chi_j\rangle
\le M\exp\left[t^2(1+e^s)\right].
\]

The square summability of these explicit coefficients also justifies membership in the weighted number-operator domain; no domain inference from an unbounded formal series is needed. Let \(Z\) be the squared norm summed over the \(M\) initial vectors. Gaussian symmetry gives \(Z\ge M\). Jensen's inequality for the normalized spectral measure of \(\mathcal N\) now yields

\[
\langle\mathcal N\rangle
\le\frac{t^2(1+e^s)}s.
\]

The Gaussian Dirichlet-form identity and the coordinate rescaling give exactly

\[
\frac1{2NZ}\sum_j\mathbb E_\omega
\left|\nabla_x e^{-\tau F(x)/2}\chi_j\right|^2
=\omega\langle\mathcal N\rangle.
\]

For the BFSS coefficient bound \(\sigma^2\le120d/\omega\), choosing \(s=1\) therefore gives the rank-uniform bound \(30(1+e)\tau^2d\) on this derivative contribution. Inserting it in the exact kinetic integration-by-parts identity proves a full-tilt kinetic upper bound of \(9d\omega/4+30(1+e)\tau^2d\), with the additional nonpositive radial correction retained when desired. This extension does not by itself bound the quartic expectation.

The mixed single-matrix corollary in the Gram note also checks. Restricting the sum of coefficient squares to one spatial index gives \(\sigma_1^2\le40d/(3\omega)\), Gram logarithmic bound \(20\tau^2d/(3\omega)\), and derivative contribution at most \((10/3)(1+e)\tau^2d\). With \(L_{1,N}\) denoting its logarithmic normalization, the exact radius identity and the same Gaussian quartic contraction as above give

\[
\langle\operatorname{Tr}X_1^2\rangle
=\frac{d+\tau L_{1,N}'(\tau)}{2N\omega},
\qquad
\langle V_B\rangle
=\frac{9d}{\omega^2}+\frac{2\tau}{\omega^2}L_{1,N}'(\tau).
\]

The exact energy coefficient multiplying \(L_{1,N}'\) is consequently

\[
-1+\tau\left(-\frac\omega4+\frac{m^2}{4\omega}+\frac2{\omega^2}\right),
\]

as stated. At \(\omega=2\), the mass-independent terms inside the parentheses cancel. The remaining lack of a quantitative lower bound on \(L_{1,N}'\) prevents this estimate alone from proving an energy improvement for the entire fermion-singlet mixture.

## Full-tilt cumulant

A parallel independent audit checked equations (13)–(19) and (21)–(22) of [correlated control](correlated-control.md), including the primary determinant source, and found no mathematical defect. Here is the derivation and normalization check.

For Majoranas \(c=\sqrt2\psi\), one has \(F=c^{\mathsf T}hc/4\), with \(h=iA\). The zero-temperature limit of [Klich, equations (38)–(39)](https://arxiv.org/html/1403.7824v2#S4) gives

\[
\langle e^{-sF}\rangle_P^2
=\det\bigl(1-P+Pe^{-sh}\bigr).
\]

Thus its logarithm has coefficient \(1/2\). If a covariance sign convention is needed explicitly, take \(K_{ab}=(i/2)\langle[c_a,c_b]\rangle\) and \(P=(1+iK)/2=I-\langle cc^{\mathsf T}\rangle/2\). This avoids ambiguity between complementary projector conventions.

Expanding \((1/2)\operatorname{Tr}\log[I+P(e^{-sh}-I)]\) gives

\[
\kappa_3(F)=\frac12\operatorname{Tr}
\left(Ph^3-3PhPh^2+2PhPhPh\right).
\]

Schatten Hölder bounds each displayed trace by \(\operatorname{Tr}|h|^3\), so

\[
|\kappa_3(F)|\le3\operatorname{Tr}|h|^3
\le3\|A\|_{\rm op}\operatorname{Tr}(A^{\mathsf T}A).
\]

Imaginary evolution preserves pure Gaussianity. Applying this estimate to the normalized evolved state proves the asserted third-derivative bound uniformly in the scalar tilt parameter.

The net-tail calculation yields the slightly sharper explicit bound

\[
\mathbb E\|X\|_{\rm op}^2
\le\frac{40+(16/N)e^{-5N}}\omega
<\frac{41}\omega
\quad(N\ge2).
\]

The constants \(13284/\omega\), \(480\sqrt{13284}\,d/\omega^{3/2}<60000d/\omega^{3/2}\), and the Taylor remainder \(10000d|\tau|^3/\omega^{3/2}\) all follow with the displayed factors. The endpoint variance is \(8d/\omega\). Jensen and convexity therefore justify the claimed Yukawa gain on \(0<\tau\le\sqrt\omega/5000\). This is uniform scalar-parameter control, not a spatial Hessian bound.

## Spatial-Hessian counterexample

For the commuting \(SU(2)\) configuration in the control note, each color root line has one-particle generator \(\pm\sqrt2(b\Gamma^1+c\Gamma^3)\), up to a common sign. Compression to \(P\) removes \(\Gamma^1\). The restriction of \(\Gamma^3\) has eigenvalues \(+1,-1\), each with multiplicity four; another gamma matrix commuting with \(J\) and anticommuting with \(\Gamma^3\) pairs the two eigenspaces. Let \(R=(b^2+c^2)^{1/2}\) and \(a=\tau\sqrt2R\). Each root-line determinant is

\[
\left(\cosh^2a-\frac{c^2}{R^2}\sinh^2a\right)^4.
\]

Combining the two root lines and taking the determinant square root gives

\[
w_\tau(b,c)
=\left[1+\frac{b^2}{b^2+c^2}
\sinh^2\left(\tau\sqrt2\sqrt{b^2+c^2}\right)\right]^4.
\]

The \(b\) coordinate has unit length in the bosonic trace metric. At \(b=0\), differentiating twice gives exactly

\[
\partial_b^2\log w_\tau(0,c)
=\frac8{c^2}\sinh^2(\tau\sqrt2c).
\]

It diverges as \(|c|\to\infty\) for any fixed \(\tau>0\), so the proposed global Hessian upper bound and global log concavity both fail already at rank two. The integrated kinetic estimate above remains valid and does not use either false pointwise property.
