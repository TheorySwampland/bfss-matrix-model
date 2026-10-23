# Adjoint effective variance

The actual free adjoint and singlet sectors have the same leading effective-fermion variance:

\[
\boxed{
|v_{\mathrm{ad},n}-v_{0,n}|=O(n^2)=o(n^4),
\qquad
v_{\mathrm{ad},n}\asymp v_{0,n}\asymp n^4.
}
\tag{1}
\]

Here \(v_{\lambda,n}\) is the normalized variance of \(C=\sum_{I,a}B_{Ia}^2\) in the full fermion multiplicity space of the gauge representation \(\lambda\), at zero effective source. No selected Fock subspace replaces either sector.

The exact identity behind (1) is a signed-character covariance with a nonnegative geometric observable. The adjoint character is retained with its sign throughout; it is not treated as a positive probability weight. The new [angular clustering theorem](fermion-angular-clustering.md) controls both factors' concentration and the positive character mean. The [global antipodal moment theorem](fermion-global-antipodal-bound.md) supplies the required eighth and sixteenth secant moments.

The [entry](../ENTRY.md) was reread in full. This joint algebraic and concentration calculation uses the charged covariance extension in [positive effective gauge reference](effective-gauge-positivity.md) and the positive insertion established in [free fermion Casimir fluctuation](free-fermion-casimir-fluctuation.md). The deductions await independent review.

## Trace convention

Fix \(n\ge2\), \(d=n^2-1\), and decompose the full sixteen-real-adjoint-fermion space as

\[
\mathcal F=\bigoplus_\lambda V_\lambda\otimes A_\lambda,
\qquad
m_\lambda=\dim A_\lambda,
\qquad
c_\lambda=C_2(\lambda),
\qquad
c_{\mathrm{ad}}=2n.
\tag{2}
\]

Write \(\tau_\lambda\) for normalized trace on \(A_\lambda\), and

\[
\mu_\lambda=\tau_\lambda(C)
=\frac{192}{5}nd-\frac35c_\lambda,
\qquad
v_\lambda=\tau_\lambda[(C-\mu_\lambda)^2].
\tag{3}
\]

Let \(C_{\mathrm F}=G^2\) be the total fermion gauge Casimir. Split the real flavor space into two groups of eight using one gamma matrix, with half-Casimirs \(C_+\), \(C_-\), and put

\[
T=C_++C_-,
\qquad
\alpha=\frac7{15},
\qquad
b=\frac{32}{15}nd,
\qquad
Z=T-\alpha C_{\mathrm F}-b.
\tag{4}
\]

The charged flavor-tensor calculation gives

\[
\tau_\lambda(Z)=0,
\qquad
\boxed{v_\lambda=54\,\tau_\lambda(Z^2).}
\tag{5}
\]

Equivalently, \(v_\lambda=54\operatorname{Var}_{p_\lambda}(c_\mu+c_\nu)\) for the exact half-module fusion distribution in [the charged intermediate-Casimir formula](effective-gauge-positivity.md#charged-intermediate-casimir). Equation (5) includes the scalar gauge-Casimir shift; discarding it before squaring would give an incorrect insertion.

## Positive geometric insertion

Equip \(SU(n)\) with the invariant metric induced by \(-\operatorname{tr}\) on its Lie algebra, let \(\Delta_G\) be the nonpositive Laplacian, and put \(L=-\Delta_G\). For the Weyl-vector character,

\[
L\chi_\rho=c\chi_\rho,
\qquad c=\frac{nd}{4}.
\tag{6}
\]

Each eight-real-flavor half has character proportional to \(f=\chi_\rho^8\); the full character is proportional to \(F=f^2=\chi_\rho^{16}\). The proportionality constants do not depend on the gauge element and cancel below. Define the positive probability law

\[
d\nu_n(g)=\frac{F(g)\,dg}{\int F(g)\,dg},
\qquad
h=\log|\chi_\rho|,
\qquad
s=|\nabla_Gh|^2,
\tag{7}
\]

on the complement of the character zero set. Its eigenangle law is exactly the singlet angular law in the cited clustering theorem.

The observable

\[
\mathcal B_n=\Gamma_2(h)
=\|\nabla_G^2h\|_{\mathrm{HS}}^2
+\frac n2|\nabla_Gh|^2
\ge0
\tag{8}
\]

uses \(\operatorname{Ric}_{SU(n)}=(n/2)\,\mathrm{metric}\) in this normalization. The exact twisted insertion is

\[
\boxed{
\operatorname{Tr}_{\mathcal F}(U(g)Z^2)
=\frac{1792}{15}\,\mathcal B_n(g)\,
\operatorname{Tr}_{\mathcal F}U(g).
}
\tag{9}
\]

Here are the derivative cancellations needed for using (9) in a charged sector. Gauge-Casimir insertion is \(L\), so the half-factorization gives

\[
\operatorname{Tr}(UT)\ \propto 2fLf,
\qquad
\operatorname{Tr}(UT^2)\ \propto
2fL^2f+2(Lf)^2.
\tag{10}
\]

The one-point relation is \(2fLf=\alpha LF+bF\), or \(\operatorname{Tr}(UZ)=0\) pointwise. Because \(T\) and \(C_{\mathrm F}\) commute, expanding \(Z^2\) and retaining the \(L\) and \(L^2\) insertions gives

\[
\operatorname{Tr}(UZ^2)\ \propto
2fL^2f+2(Lf)^2-\alpha^2L^2F-2\alpha b\,LF-b^2F.
\tag{11}
\]

For a direct simplification, \(Lf/f=8c-56s\) and \(LF/F=16c-240s\). The product rule reduces (11), divided by \(F\), to

\[
\frac{896}{15}\Delta_Gs
+\frac{1792}{15}\nabla_Gh\cdot\nabla_Gs
=\frac{1792}{15}\Gamma_2(h),
\tag{12}
\]

where Bochner's identity and \(\Delta_Gh=-c-s\) give the equality. This proves (9).

Projection onto a nontrivial character retains the same cancellations: self-adjointness gives
\(\int\overline{\chi_\lambda}LF=c_\lambda\int\overline{\chi_\lambda}F\) and
\(\int\overline{\chi_\lambda}L^2F=c_\lambda^2\int\overline{\chi_\lambda}F\).
Thus no derivative of the gauge character has been set to zero. These identities can be applied first to the smooth finite-character expression (11), avoiding any boundary issue at the zeros of \(\chi_\rho\). The moment bounds below justify the equivalent singular expression (9).

## Exact charged covariance

Character projection in (5) and (9) yields, for every present gauge representation,

\[
\boxed{
v_\lambda
=\frac{32256}{5}\,
\frac{\mathbb E_{\nu_n}[
\overline{\chi_\lambda}\,\mathcal B_n]}
{\mathbb E_{\nu_n}\overline{\chi_\lambda}},
\qquad
\mathbb E_{\nu_n}\overline{\chi_\lambda}
=\frac{m_\lambda}{m_0}.
}
\tag{13}
\]

For the adjoint, \(\chi_{\mathrm{ad}}(g)=|\operatorname{tr}_{\mathrm{fund}}g|^2-1\) is real and lies in \([-1,d]\). Put \(r_n=m_{\mathrm{ad}}/m_0=\mathbb E_{\nu_n}\chi_{\mathrm{ad}}\). Subtracting the singlet formula gives

\[
\boxed{
v_{\mathrm{ad}}-v_0
=\frac{32256}{5}\,
\frac{\operatorname{Cov}_{\nu_n}
(\chi_{\mathrm{ad}},\mathcal B_n)}{r_n}.
}
\tag{14}
\]

There is no positivity assumption on \(\chi_{\mathrm{ad}}\). The numerator in (13) is nonnegative because it is an actual variance insertion, but its pointwise integrand may have either sign.

## Geometric second moment

Let \(x_{ij}=(\theta_i-\theta_j)/2\), and define

\[
H_0=\frac14\sum_{i<j}\sec^2x_{ij}\,
\alpha_{ij}\alpha_{ij}^{\mathsf T},
\qquad
H_w=\frac12\sum_{i<j}\csc^2x_{ij}\,
\alpha_{ij}\alpha_{ij}^{\mathsf T},
\qquad
g=\nabla_\theta h.
\tag{15}
\]

The exact group-Hessian formula and the established [root estimate](fermion-antipodal-moment.md#root-estimate) give

\[
\mathcal B_n=\operatorname{tr}H_0^2+g^{\mathsf T}H_wg,
\qquad
\mathcal B_n\le\frac{n(n+1)}8
\sum_{i<j}\sec^4x_{ij}.
\tag{16}
\]

The group Ricci contribution is included in this expression; replacing the full group Hessian by its Cartan block would miss it.

Let

\[
M_8=\sup_{n\ge2}
\mathbb E_{\nu_n}\sec^8x_{12}<\infty,
\tag{17}
\]

which is supplied by the global antipodal theorem. Minkowski's inequality applied to (16) gives the explicit bound

\[
\boxed{
\|\mathcal B_n\|_{L^2(\nu_n)}
\le\frac{n(n+1)}8\binom n2\sqrt{M_8}
=\frac{n^2(n^2-1)}{16}\sqrt{M_8}.
}
\tag{18}
\]

No restriction to a selected angular chamber occurs in (17)–(18).

## Adjoint-character concentration

Let \(\mathcal G_n=\{L_{\mathrm{arc}}<\pi\}\), where \(L_{\mathrm{arc}}\) is the shortest containing arc length, and set

\[
\delta_n=\nu_n(\mathcal G_n^c),
\qquad
\eta_n=\nu_n(L_{\mathrm{arc}}>5/2).
\tag{19}
\]

The angular clustering theorem proves that both are \(O(e^{-cn})\). Conditional on \(\mathcal G_n\), the centered lifts have the Hermitian-matrix law \(\mathbb Q_n\) whose potential is \(4n\)-strongly convex.

Put \(f_n=\chi_{\mathrm{ad}}/n^2\). For a traceless Hermitian matrix \(X\), let \(z=\operatorname{tr}e^{iX}\). Cyclicity of the differential of the matrix exponential gives, without assuming \([X,H]=0\),

\[
Df_n(X)[H]
=\frac2{n^2}\operatorname{Re}
\left(i\overline z\,\operatorname{tr}(e^{iX}H)\right).
\tag{20}
\]

Since \(|z|\le n\) and
\(|\operatorname{tr}(e^{iX}H)|\le\sqrt n\,\|H\|_{\mathrm{HS}}\),
the gradient norm is at most \(2/\sqrt n\). The conditional Brascamp–Lieb inequality therefore gives

\[
\operatorname{Var}(f_n\mid\mathcal G_n)\le\frac1{n^2}.
\tag{21}
\]

Globally \(f_n\) lies in an interval of length one. Centering at its conditional mean \(a_n=\mathbb E(f_n\mid\mathcal G_n)\), rather than at its full mean, proves

\[
\operatorname{Var}_{\nu_n}(f_n)
\le\mathbb E_{\nu_n}(f_n-a_n)^2
\le\frac{1-\delta_n}{n^2}+\delta_n.
\]

Consequently

\[
\boxed{
\operatorname{Var}_{\nu_n}(\chi_{\mathrm{ad}})
\le n^2+n^4\delta_n=O(n^2).
}
\tag{22}
\]

The same cluster estimate supplies the positive denominator in (14). On \(L_{\mathrm{arc}}\le5/2\), rotate the midpoint of a containing arc to zero; every eigenvalue then has real part at least \(\cos(5/4)\). On the complement, \(\chi_{\mathrm{ad}}\ge-1\). Thus

\[
\boxed{
r_n\ge n^2\cos^2(5/4)(1-\eta_n)-1
\ge\frac{\cos^2(5/4)}2\,n^2
}
\tag{23}
\]

for all sufficiently large \(n\). Also \(r_n\le d\). The adjoint is present at every rank, for example in the one-complex-fermion subspace, so finitely many remaining ranks cause no asymptotic denominator problem.

## Geometric concentration

The second-moment estimate (18) alone would give an \(O(n^3)\) bound in (1). Concentrating \(\mathcal B_n\) itself improves this by one power of rank.

Choose a fixed bounded \(C^1\) odd function \(T:\mathbb R\to\mathbb R\) equal to \(\tan(u/2)\) on \(|u|\le5/2\). For example, multiply the tangent by a smooth even cutoff supported in \((-3,3)\) and equal to one on that smaller interval. Put \(b_0=\|T\|_\infty\), \(b_1=\|T'\|_\infty\), \(A_*=1+b_0^2\). For arbitrary real eigenvalues \(x_i\), set

\[
\begin{aligned}
\widetilde a_{ij}&=1+T(x_i-x_j)^2,\\
\widetilde B_{ij}
&=2+\sum_{k\ne i,j}
\left[1+T(x_i-x_k)T(x_j-x_k)\right],\\
\widetilde{\mathcal B}_n
&=\frac18\left[
2\sum_{i<j}\widetilde a_{ij}^2
+\sum_i\sum_{\substack{j<k\\j,k\ne i}}
\widetilde a_{ij}\widetilde a_{ik}
+\sum_{i<j}\widetilde a_{ij}\widetilde B_{ij}^2
\right].
\end{aligned}
\tag{24}
\]

The exact tangent/root identities in the cited root estimate show
\(\widetilde{\mathcal B}_n=\mathcal B_n\) whenever the centered lifts have width at most \(5/2\). The clipped expression is globally symmetric and translation invariant. It also satisfies
\(0\le\widetilde{\mathcal B}_n\le A_*^3n^4/8\).

Its global derivative bound is explicit. We have
\(|\widetilde B_{ij}|\le nA_*\),
\(|\partial_\ell\widetilde a_{ij}|\le2b_0b_1\) only on incident pairs, and
\(|\partial_\ell\widetilde B_{ij}|\le nb_0b_1\) for \(\ell=i,j\), or \(2b_0b_1\) otherwise. The derivative of the last sum in (24) is at most \(6b_0b_1A_*^2n^3\): incident pairs contribute at most \(4b_0b_1A_*^2n^3\), and all other pairs at most \(2b_0b_1A_*^2n^3\). After division by eight, the first two sums contribute at most \(A_*b_0b_1n^2\). Therefore, with the fixed constant \(K=2b_0b_1A_*^2\),

\[
|\partial_\ell\widetilde{\mathcal B}_n|\le Kn^3,
\qquad
\|\nabla_x\widetilde{\mathcal B}_n\|\le Kn^{7/2}.
\tag{25}
\]

Symmetry and the Hoffman–Wielandt inequality lift this to the same Hilbert–Schmidt Lipschitz bound on Hermitian matrices. Applying Brascamp–Lieb to the \(4n\)-strongly convex conditional matrix law gives

\[
\operatorname{Var}_{\mathbb Q_n}
(\widetilde{\mathcal B}_n)\le\frac{K^2}{4}n^6.
\tag{26}
\]

The exceptional set can be removed using the actual law. Let
\(M_{16}=\sup_n\mathbb E_{\nu_n}\sec^{16}x_{12}<\infty\), which is available because \(16<17\). Equation (16) and Minkowski give

\[
\|\mathcal B_n\|_{L^4(\nu_n)}
\le\frac{n^2(n^2-1)}{16}M_{16}^{1/4}.
\tag{27}
\]

Set \(m_n=\mathbb E_{\mathbb Q_n}\widetilde{\mathcal B}_n\). On \(L_{\mathrm{arc}}\le5/2\), the actual and clipped functions agree, and that event lies within \(\mathcal G_n\). Centering the full variance at \(m_n\), using (26), and bounding the complementary event therefore gives

\[
\begin{aligned}
\operatorname{Var}_{\nu_n}(\mathcal B_n)
&\le\frac{K^2}{4}n^6
+2\|\mathcal B_n\|_{L^4(\nu_n)}^2\eta_n^{1/2}
+2m_n^2\eta_n\\
&\le\frac{K^2}{4}n^6
+O(n^8\eta_n^{1/2})
=O(n^6).
\end{aligned}
\tag{28}
\]

The bound \(|m_n|\le A_*^3n^4/8\) was used here. This argument needs no global choice of circular lifts outside the clustered event: the clipped function is evaluated only under the conditional real-matrix law, and the tail is bounded by the actual moment (27). It proves

\[
\boxed{\operatorname{Var}_{\nu_n}(\mathcal B_n)=O(n^6).}
\tag{29}
\]

## Variance comparison

Cauchy–Schwarz in the signed covariance formula (14), followed by (22), (23), and (29), gives

\[
|v_{\mathrm{ad}}-v_0|
\le
\frac{32256}{5r_n}
\sqrt{\operatorname{Var}_{\nu_n}(\chi_{\mathrm{ad}})}
\sqrt{\operatorname{Var}_{\nu_n}(\mathcal B_n)}
=O(n^2).
\tag{30}
\]

Even without concentration, the positive observable in (13) and \(\chi_{\mathrm{ad}}\le d\) give \(v_{\mathrm{ad}}\le(d/r_n)v_0=O(n^4)\). The sharper estimate (30), together with the established \(v_0\asymp n^4\), proves (1) and

\[
\boxed{
\frac{v_{\mathrm{ad}}}{v_0}=1+O(n^{-2}),
\qquad
\left|
\operatorname{Var}_{\mathrm{ad}}(A_{\mathrm{eff}})
-\operatorname{Var}_0(A_{\mathrm{eff}})
\right|=O(1),
\quad
A_{\mathrm{eff}}=9d-\frac C{2n}.
}
\tag{31}
\]

Both effective-energy variances are of order \(n^2\). No limiting value of their common normalized coefficient is assumed.

## Charge-response consequence

Let

\[
\mathcal R_n(u)=
\log\frac{\mathcal Z_{\mathrm{ad}}(u/n)}
{d\,\mathcal Z_0(u/n)},
\qquad
\mathcal Z_\lambda(a)=\operatorname{Tr}_{A_\lambda}e^{aC}.
\tag{32}
\]

The free character is nonnegative, so \(r_n\le d\); (23) supplies a rank-independent positive lower bound for \(r_n/d\). Equations (3) and (30) consequently give the actual charge-ratio coefficients

\[
\boxed{
\mathcal R_n(0)=\log(r_n/d)\in[-C_*,0],
\qquad
\mathcal R_n'(0)=-\frac65,
\qquad
\mathcal R_n''(0)=\frac{v_{\mathrm{ad}}-v_0}{n^2}=O(1).
}
\tag{33}
\]

For the five-direction gap in [positive effective gauge reference](effective-gauge-positivity.md), \(J_{\lambda,5}''(0)=v_\lambda/2\). Thus

\[
\boxed{
\left.\frac{d^2}{du^2}
\frac{J_{0,5}(u/n)-J_{\mathrm{ad},5}(u/n)}{n^2}
\right|_{u=0}
=\frac{v_0-v_{\mathrm{ad}}}{2n^4}
=O(n^{-2}).
}
\tag{34}
\]

The planar-normalized charge ratio \(n^{-2}\mathcal R_n\) therefore has value and first two derivatives of order \(n^{-2}\) at zero source. The common planar quadratic gap cancels between the adjoint and singlet. These statements concern actual free-sector susceptibilities: they give neither the sign of the variance difference nor a uniform nonzero-source Taylor remainder, and therefore do not establish a finite-coupling charged-trace inequality or the full interacting BFSS comparison.
