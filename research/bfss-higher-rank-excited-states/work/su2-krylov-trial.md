# SU(2) three-state channel certificate

Date: 2026-10-12. Status: new exact moment calculation and exact three-state form compression, pending independent review. The result strengthens the ordinary SU(3) breakup-threshold upper bound; it establishes no SU(3) eigenstate.

## Result

In the specified normalization $h_2=-\Delta/2+V+B$, the physical SU(2) sector $\mu=(7,7,3,0)$ satisfies

$$
\boxed{
e_2(7,7,3,0)
\leq\frac{57977197}{1505844}
=38.501462966947\ldots<38.502.
}
\tag{1}
$$

This is a rational certificate from an explicit trial, rather than a quadrature estimate. The [previously established channel inclusion](su2-explicit-threshold.md) gives

$$
\boxed{
\tau_{(8,8,8,0)}\leq e_2(7,7,3,0)
\leq\frac{57977197}{1505844}.
}
\tag{2}
$$

It applies to the ordinary sector without a prescribed color-conjugation sign. The earlier two-state certificate was $41.68549694\ldots$. Equation (2) is an upper bound on the actual essential threshold; comparing a SU(3) trial with a larger number cannot establish binding.

## Trial

Let $s_2$ be the normalized constant gauge-invariant highest fermion vector of type $(3,3,3,0)$, with the covariance in [extremal-fermion-seed.md](extremal-fermion-seed.md). Put

$$
z_j^a=x_{2j-1}^a+i x_{2j}^a,
\qquad Z_2=(z_j^a)_{1\leq j\leq2,\,1\leq a\leq3},
\qquad P=\det(Z_2Z_2^t)^2.
$$

The polynomial $P$ is gauge invariant, harmonic, homogeneous of degree $p=8$, and a highest vector of weight $(4,4,0,0)$. For $\omega>0$, normalize

$$
f_\omega=c_\omega P e^{-\omega r^2/2}s_2,
\qquad r=|X|,
\qquad \|f_\omega\|=1.
$$

The proposed finite Krylov space is

$$
\operatorname{span}\{f_\omega,Bf_\omega,B^2f_\omega\}.
$$

Every vector lies in the same exact physical type $(7,7,3,0)$: multiplication by $B$ commutes with the full gauge and Spin(9) actions. A polynomial times this Gaussian lies in the operator domain. The concrete trial giving (1) is

$$
\boxed{
\Psi=\left(1-\frac7{15}B+\frac1{30}B^2\right)f_3.
}
\tag{3}
$$

No projection onto an approximate rotation type is used.

## Exact fourth moment

Let $Z\in\mathbb C^{3\times3}$ include all three paired spatial planes, and let $Y\in\mathbb R^{3\times3}$ contain the last three real rows. Define

$$
A=ZZ^\dagger,\quad t=\operatorname{tr}A,\quad
P_c=\operatorname{Re}(Z^\dagger Z),\quad
R=Y^tY,\quad u=\operatorname{tr}R,\quad c=\operatorname{tr}(P_cR).
$$

The [pointwise Clifford calculation](su2-krylov-moment.md) proves

$$
\langle s_2,B^2s_2\rangle=8t,
\qquad
\boxed{
\langle s_2,B^4s_2\rangle
=184t^2-24\operatorname{tr}(A^2)+16tu+48c.
}
\tag{4}
$$

Its proof uses the complete space of quartic $U(3)\times\operatorname{Spin}(3)\times\operatorname{SO}(3)$ invariants, followed by five exact $48\times48$ cumulant trace evaluations. The [rational matrix certificate](su2_krylov_moment.py) fixes all coefficients without statistical sampling or construction of the full fermion Fock space.

At unit Gaussian width, integration against normalized $|P|^2e^{-r^2}$ gives the following exact values:

| Invariant | Expectation | Expectation with $V$ |
| --- | ---: | ---: |
| $t^2$ | $306$ | $48649$ |
| $\operatorname{tr}(A^2)$ | $166$ | $26207$ |
| $tu$ | $153/2$ | $12258$ |
| $c$ | $51/2$ | $8031/2$ |

Consequently, at arbitrary width,

$$
\begin{aligned}
M_2&:=\langle f_\omega,B^2f_\omega\rangle=\frac{136}{\omega},\\
M_4&:=\langle f_\omega,B^4f_\omega\rangle=\frac{54768}{\omega^2},\\
V_0&:=\langle f_\omega,Vf_\omega\rangle=\frac{134}{\omega^2},\\
V_2&:=\langle f_\omega,VB^2f_\omega\rangle=\frac{19888}{\omega^3},\\
V_4^{\mathrm{ins}}&:=\langle f_\omega,VB^4f_\omega\rangle=\frac{8711320}{\omega^4}.
\end{aligned}
\tag{5}
$$

The subscript on the last quantity counts Yukawa powers; $V$ itself is always the BFSS quartic scalar potential.

### Finite factorial integration

The [Gaussian integration program](krylov_gaussian_moment.py) expands $P$ into 42 holomorphic monomials. Its Bargmann norm is $14400$. If $P=\sum_\rho a_\rho z^\rho$, every inserted monomial is integrated by the finite formula

$$
\mathbb E[z^\alpha\bar z^\beta]
=\frac1{14400}\sum_\rho
a_\rho a_{\rho+\alpha-\beta}
\prod_j(\rho_j+\alpha_j)!,
\tag{6}
$$

with coefficients outside the support of $P$ taken to be zero. The third complex row is included as an unweighted Gaussian; the remaining three real rows are integrated first by real Gaussian contractions.

For an explicit description of that first integration, put $q=\operatorname{tr}P_c^2$ and $w=(t^2-q)/2$. The conditional identities are

$$
\begin{aligned}
\mathbb E_Y[V]&=w+3t+\tfrac92,\\
\mathbb E_Y[Vtu]&=\tfrac92tw+\tfrac{33}{2}t^2+\tfrac{117}{4}t,\\
\mathbb E_Y[Vc]&=\tfrac32tw+6t^2-\tfrac32q+\tfrac{39}{4}t.
\end{aligned}
\tag{7}
$$

Together with $q=[\operatorname{tr}(A^2)+\operatorname{tr}((ZZ^t)(ZZ^t)^\dagger)]/2$, these reduce every entry of the table to (6). The [moment record](krylov-gaussian-moment.json) retains the exact rational outputs. Thus no error bar enters (5).

## Exact kinetic entry

The polynomials $Ps_2$ and $PBs_2$ are harmonic of degrees $p$ and $p+1$, respectively. The latter follows from the holomorphic seed identity. The polynomial $PB^2s_2$ is homogeneous of degree $p+2$, but it must not be treated as harmonic.

Set $D=27$ and $s=p+D/2=43/2$. In the unnormalized basis $\{f_\omega,Bf_\omega,B^2f_\omega\}$, the exact first two kinetic diagonal entries and the even cross entry are

$$
T_{00}=\frac{s\omega}{2},\qquad
T_{11}=\frac{(s+1)\omega}{2}M_2,
\qquad
T_{02}=\frac{(s-1)\omega}{2}M_2.
\tag{8}
$$

For the cross entry, apply the kinetic operator to the harmonic first polynomial and use the radial moment $\langle r^2B^2\rangle=(s+1)M_2/\omega$. Spatial parity removes the other kinetic cross entries.

Write $F_0=c_\omega Ps_2$ and $F_2=c_\omega PB^2s_2$, with Gaussian weight $e^{-\omega r^2}$ understood in polynomial inner products. Their norms satisfy $\|F_0\|_\omega=1$ and $\langle F_0,F_2\rangle_\omega=M_2$. Homogeneity and integration by parts give

$$
T_{22}=\frac{(s+2)\omega}{2}M_4
-\frac12\langle F_2,\Delta F_2\rangle_\omega.
\tag{9}
$$

The [holomorphic Laplacian identity](su2-krylov-moment.md), equation (9), gives the complete vector equality $\Delta F_2=544F_0$. Its short derivation uses the unique maximal eigenspace of the fermion Cartan sum $H=M_{12}+M_{34}+M_{56}$. The operator $D_j^a=B_{2j-1}^a+iB_{2j}^a$ raises $H$ by one, and $D_j^aB(X)s_2$ must therefore lie in the seed line. The two-point contraction fixes its value to $16z_j^as_2$. For any holomorphic homogeneous polynomial of degree $p$, the product rule then gives $\Delta(PB^2s_2)=(288+32p)Ps_2$. At $p=8$, equation (9) consequently becomes

$$
\boxed{
T_{22}=\frac{47}{4}\omega M_4-272M_2
=\frac{606532}{\omega}.
}
\tag{9a}
$$

### Fischer upper bound

The same value remains an independently justified upper bound without the last vector identity. Apply the orthogonal Fischer decomposition

$$
F_2=H_{p+2}+r^2H_p+r^4H_{p-2}+\cdots,
$$

where each $H_k$ is vector-valued harmonic. Distinct angular degrees are orthogonal both in Gaussian norm and in $\langle F_2,\Delta F_2\rangle_\omega$. Every trace component contributes nonnegatively to this last expression. Its degree-$p$ term contributes

$$
4s\langle r^2H_p,H_p\rangle_\omega
=\frac{4s^2}{\omega}\|H_p\|_\omega^2.
$$

Only this component overlaps $F_0$, and

$$
M_2=\frac{s}{\omega}\langle F_0,H_p\rangle_\omega.
$$

Cauchy–Schwarz therefore proves

$$
\langle F_2,\Delta F_2\rangle_\omega\geq4\omega M_2^2,
\qquad
\boxed{
T_{22}\leq\omega\left(\frac{s+2}{2}M_4-2M_2^2\right)
=\frac{606532}{\omega}.
}
\tag{10}
$$

This argument alone proves an upper bound and retains the required Laplacian correction. The exact vector identity above shows that the bound is saturated here: the full trace component is proportional to $r^2F_0$, with no additional trace contribution.

## Finite matrix and rational evaluation

Using the scaled basis $\{f_\omega,\sqrt\omega Bf_\omega,\omega B^2f_\omega\}$ makes its Gram matrix constant:

$$
S=
\begin{pmatrix}
1&0&136\\
0&136&0\\
136&0&54768
\end{pmatrix}>0.
$$

The exact kinetic, potential, and Yukawa matrices are

$$
T=\omega
\begin{pmatrix}
43/4&0&1394\\
0&1530&0\\
1394&0&606532
\end{pmatrix},
\qquad
V=\omega^{-2}
\begin{pmatrix}
134&0&19888\\
0&19888&0\\
19888&0&8711320
\end{pmatrix},
$$

$$
B=\omega^{-1/2}
\begin{pmatrix}
0&136&0\\
136&0&54768\\
0&54768&0
\end{pmatrix}.
\tag{11}
$$

Every entry is exact. Odd spatial parity explains the zeros, and the two nonzero Yukawa entries are the second and fourth moments. The Fischer argument also supplies the same variational certificate if the final kinetic diagonal is used only as an upper comparison.

For the concrete unscaled coefficients $(1,-7/15,1/30)$ at width $\omega=3$, exact rational evaluation gives

$$
\|\Psi\|^2=\frac{13943}{675},
\qquad
q_2[\Psi]=\frac{57977197}{72900}.
\tag{12}
$$

Dividing proves (1). The [certificate program](su2_krylov_trial.py) computes the moments, forms these rational matrices, and compares the final fraction with $38.502$ using exact integer arithmetic; its [output](su2-krylov-result.json) retains the separate form contributions.

Numerically minimizing the exact compressed generalized eigenvalue in (11) gives approximately $38.35064586$ at $\omega\approx2.84118704$. That number is only supplementary optimization information. The published certificate is the explicit rational trial (3), and requires no numerical optimizer or integration error estimate.

## Scope

This calculation supplies a rigorous stronger channel upper bound requested by the finite-moment approach. It also shows that the smaller two-state trial substantially overestimates the available internal channel energy. Higher Yukawa powers could lower this certificate further, but are unnecessary for the conclusion $\tau_{(8,8,8,0)}<38.502$. The question of a normalizable excited SU(3) state remains unresolved.
