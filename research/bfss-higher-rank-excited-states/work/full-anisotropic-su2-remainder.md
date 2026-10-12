# Fully anisotropic SU(2) remainder

Date: 2026-10-12. Status: new quantitative continuation, pending independent review. The unit [ENTRY.md](../ENTRY.md) was read in full. This note removes the bounded first-to-second-row ratio from both the Gaussian upper estimate and the all-color lower estimate. The lower argument uses a weighted classical angular support and transfers its positivity directly to the quantum quadratic form; it requires no phase-space smoothing.

## Result

For dominant nonnegative common-parity integers $m=(a,b,c)$, set

$$
B=b+c,\qquad
\Omega_+(m)=\frac{(1+a)^{2/3}}{(1+B)^{1/3}}.
\tag{1}
$$

There is an absolute constant $C$ such that the physical ordinary SU(2) sector has the exact-type upper bound

$$
\boxed{e_2(a,b,c,0)\le F(a,b,c)+C\Omega_+(m).}
\tag{2}
$$

This includes $b=0$, bounded $b$, $a/b\to\infty$, all ties, and every $0\le c\le b$. A fixed constant gauge-singlet fermionic highest vector gives the corresponding fixed type shift with the same scale. The constant is independent of $a/b$. For $b\ge1$,

$$
F(a,b,c)\asymp a^{2/3}B^{2/3},\qquad
\Omega_+(m)\asymp a^{2/3}B^{-1/3},
\tag{3}
$$

so the error in this upper bound divided by the classical energy is $O(B^{-1})$. For bounded $b$, (2) supplies an upper growth bound, rather than a relative asymptotic.

The corresponding actual signed superspin and ordinary thresholds satisfy, throughout the already established parity-seed domain $\kappa_3\ge1$,

$$
\boxed{
\tau_{\kappa,\chi}
\le F(\kappa_2,\kappa_3,\kappa_4)
+C\frac{(1+\kappa_2)^{2/3}}{(1+\kappa_3+\kappa_4)^{1/3}},
\qquad \chi=\pm1.
}
\tag{4}
$$

There is an absolute constant $C$ such that, for every nonzero total ordinary Spin(9) type $\mu=(a,b,c,\mu_4)$ and every total color type $\tau$,

$$
\boxed{e_2(\mu,\tau)\ge F(a,b,c)-C\Omega_+(a,b,c).}
\tag{4a}
$$

The allowed fourth row is automatically bounded by the fixed fermionic module. The substantive lower argument treats $b$ above a fixed cutoff; below it, nonnegativity implies the same additive estimate after increasing $C$. Combining (4a) with (4) and the finite angular-label loss gives the actual-threshold occupied comparison below. For bounded second rows this additive bound does not determine a leading coefficient.

## Shifted Gaussian frequency

Use the exact highest polynomial, positive color-weight mixture, and square-root gauge-density average from [the uniform Gaussian note](su2-uniform-gaussian-upper.md). Let $d$ be its random column-degree weight, so $d\prec m$ and $\sum d_i=\sum m_i$. Put

$$
s=\frac92,\qquad r=m+s\mathbf1.
$$

All entries of $r$ are strictly positive. Choose its classical minimizing radii $q_i$ and frequencies

$$
\omega_i=\sqrt{2\sum_{j\ne i}q_j},\qquad
r_i=q_i\omega_i,\qquad
\omega_1\le\omega_2\le\omega_3.
\tag{5}
$$

The exact kinetic formula and the upper quartic formula for this physical trial are

$$
\langle H_2\rangle
\le\mathbb E_\Omega\left[
\frac12\sum_i\omega_i(d_i+s)
+\sum_{i<j}\frac{(d_i+s)(d_j+s)}{\omega_i\omega_j}
\right].
\tag{6}
$$

The fixed fermion has zero pointwise Yukawa expectation. The $s$ shifts in (6) are exactly the nine-dimensional Gaussian zero-point terms, so choosing the optimizer at $r$ absorbs them before estimating the remainder.

Write $\delta=d-m=(d+s\mathbf1)-r$ and

$$
D(d)=\sum_i\log\omega_i\,(d_i-m_i)\ge0.
$$

The same exact expansion as in the uniform Gaussian note gives

$$
\mathcal E_\Omega(r+\delta)-F(r)
=\omega\cdot\delta
+\sum_{i<j}\frac{\delta_i\delta_j}{\omega_i\omega_j}
\le\omega_3D(d).
\tag{7}
$$

Here $\sum\delta_i=0$, and the quadratic term is nonpositive because $\omega_3^2\le\omega_1^2+\omega_2^2$. Summation by parts on the nonnegative prefix deficits proves the final linear bound. Translation by $s\mathbf1$ does not change either the prefix deficits or $D$.

The source-dependent estimate already proved in [equation (35) of the uniform Gaussian note](su2-uniform-gaussian-upper.md#sharp-improvement-from-the-spherical-function-estimate) is

$$
\mathbb E_\Omega D\le C_0
\tag{8}
$$

for every ordered positive frequency triple, with no bound on its ratio. Indeed each spherical root factor has the halving ratio at most two for all nonnegative arguments; that proof did not use a compact frequency cone. Equations (6)–(8) therefore prove

$$
\boxed{e_2(m,0)\le F(m+s\mathbf1)+C_0\omega_3(m+s\mathbf1).}
\tag{9}
$$

The notation in (9) appends the fourth ordinary spatial row zero to $m$. No new source normalization or asymptotic spherical-function statement is needed in this continuation.

## Frequency scale and finite shift

For any ordered positive charge triple $(A,u,v)$, set $D_*=u+v$ and write $q_1\ge q_2\ge q_3$ for its classical optimizer. With $S=q_2+q_3$, stationarity gives

$$
A^2=2q_1^2S,\qquad
\sqrt{2q_1}\,S\le D_*\le2\sqrt{q_1}\,S.
$$

Thus

$$
2^{-1/3}A^{4/3}D_*^{-2/3}
\le q_1\le A^{4/3}D_*^{-2/3},
\qquad
2^{1/3}A^{2/3}D_*^{-1/3}
\le\omega_3\le2A^{2/3}D_*^{-1/3}.
\tag{10}
$$

The estimates extend to $v=0$ by continuity when $u>0$. They also give $\omega_1\asymp A^{-1/3}D_*^{2/3}$ and $\omega_2\asymp\omega_3$ with absolute constants.

Apply (10) with $A=a+t$ and $D_*=B+2t$. The envelope identity $\partial_{m_i}F=\omega_i$ gives, for $t>0$,

$$
\frac d{dt}F(m+t\mathbf1)
=\sum_i\omega_i(m+t\mathbf1)
\le6\frac{(a+t)^{2/3}}{(B+2t)^{1/3}}.
\tag{11}
$$

Integrating (11) over $0<t<s$ proves

$$
0\le F(m+s\mathbf1)-F(m)\le C_s\Omega_+(m),
\qquad
\omega_3(m+s\mathbf1)\le C_s\Omega_+(m).
\tag{12}
$$

For $B\ge1$, the denominator in (11) is bounded below by $B^{1/3}$. For $B<1$, its possible $t^{-1/3}$ singularity is integrable. This is why zero second and third rows are permitted in (2). Combining (9) and (12) proves that result.

More generally, for fixed $L$, any two dominant nonnegative triples satisfying $|m'-m|_\infty\le L$ obey

$$
|F(m')-F(m)|\le C_L\Omega_+(m).
\tag{13}
$$

When $B>4L$, integrate the envelope derivative along the joining segment, where the second-plus-third charge stays comparable to $B$. When $B\le4L$, both classical energies are bounded by $C_L(1+a)^{2/3}$, which is comparable to the right side of (13). The [constant parity seed](superspin-parity-seed.md), the [superspin exterior equality](superspin-exterior-threshold.md), and the [finite ordinary/superspin relation](ordinary-superspin-threshold-relation.md) now prove (4). All label shifts in those constructions are fixed, including when the scalar polynomial's second row becomes zero.

For a growing label loss $h\le\varepsilon b$ with fixed sufficiently small $\varepsilon$, the same argument gives

$$
F((m-h\mathbf1)_+)
\ge F(m)-Ch\Omega_+(m).
\tag{14}
$$

Thus $\Omega_+$ is the coefficient of the classical occupied-channel label loss. The all-color lower bound below supplies its quantum counterpart.

## Coarse all-color lower bound

There are absolute $b_*,a_*,c_*>0$ such that, in every total color type,

$$
\boxed{
e_2(\mu,\tau)\ge c_*\mu_1^{2/3}\mu_2^{2/3}
\qquad (\mu_1\ge a_*,\ \mu_2\ge b_*).
}
\tag{15}
$$

This is the ratio-independent consequence of the accepted [charged-sector confinement inequality](charged-su2-semiclassical-lower.md#coercivity-before-the-gauss-restriction). For $\rho=|X|$, choosing its transverse degree parameter $\mu_2+O(1)$ gives

$$
H_2^{\rm ung}\ge\frac14\|\nabla\cdot\|^2+c\mu_2\rho.
$$

The spatial Casimir estimate gives the form inequality

$$
\|\nabla\cdot\|^2
\ge(\sqrt{\mathcal C_9(\mu)}-s_F)_+^2\rho^{-2}
\ge c'\mu_1^2\rho^{-2}
$$

for $\mu_1\ge a_*$. Minimizing $c'\mu_1^2/(4\rho^2)+c\mu_2\rho$ over $\rho>0$ proves (15). No color Casimir or first-to-second-row ratio enters these constants. In particular a fixed second-row cutoff above $b_*$ already gives $e_2\ge c\mu_1^{2/3}$.

The coarse bound (15) has the correct growth order but does not identify the leading constant. The next argument proves (4a), with constants independent of the ratio $a/b$.

## Weighted angular support

Set $B=b+c>0$, $W=a^{2/3}B^{-1/3}$, and $E_0=WB$. First consider $a\ge4B$. Let $J=\begin{psmallmatrix}0&1\\-1&0\end{psmallmatrix}$, let $E$ be the first Cartan two-plane, and let $Q=E^\perp$. Write

$$
M=aJ\oplus N,\qquad N=bJ\oplus cJ\oplus0_3,
\qquad
D=L-M=\begin{pmatrix}uJ&Z\\-Z^t&C\end{pmatrix}.
$$

Use the skew norm $|L|^2=\sum_{i<j}L_{ij}^2$, with the corresponding Euclidean norm on the cross block $Z$. Define

$$
\mathcal R_M(D)
=\frac{WB}{a^2}u^2+\frac Wa|Z|^2+\frac WB|C|^2.
\tag{16}
$$

For $G(L)=F(l_1(L),l_2(L),l_3(L))$ on skew matrices of rank at most six, there is an absolute $C_*$ such that

$$
\boxed{
G(L)\ge F(a,b,c)+\ell_M(D)-C_*\mathcal R_M(D).
}
\tag{17}
$$

When $c>0$, $\ell_M$ has Cartan coefficients $(F_a,F_b,F_c,0)$ and vanishes on the other angular coordinates. At $c=0$, take its third coefficient to be zero. In both cases,

$$
|F_a|\le C\frac{WB}{a},\qquad
|F_b|+|F_c|\le CW,
\qquad
|\ell_M(D)|\le C\sqrt{E_0\mathcal R_M(D)}.
\tag{18}
$$

Here and below $F_c$ at zero refers to its positive one-sided scalar derivative, even though the chosen matrix support coefficient there is zero.

To prove uniformity of the scalar derivatives, put $\varepsilon=B/a\le1/4$. Rescaling the three minimizing radii and eliminating the third gives

$$
\frac{F(at,Br,Bv)}{E_0}
=\inf_{x,y>0}
\left[
\frac{t^2}{2x}+\frac{r^2}{2y}+xy
+v\sqrt{2(x+\varepsilon^2y)}
\right].
\tag{19}
$$

Take $t$ near one, $r$ near $b/B\ge1/2$, and $v$ near $c/B\in[0,1/2]$ with $v\ge0$. The two reciprocal terms and $xy$ confine the minimizer to a fixed compact subset of the positive quadrant. In logarithmic variables the objective is strictly convex with a uniformly positive Hessian: the reciprocal terms already supply a positive diagonal Hessian, and the remaining terms are convex. The implicit function theorem therefore gives uniform first and second derivative bounds, including a local smooth scalar extension through $v=0$. In the original variables these are

$$
|F_{aa}|\le C\frac{WB}{a^2},\qquad
|F_{ab}|+|F_{ac}|\le C\frac Wa,
\qquad
|F_{bb}|+|F_{bc}|+|F_{cc}|\le C\frac WB.
\tag{20}
$$

The low-block spectral support is uniform at $b=c$ by symmetry of $F$ in its last two arguments. Near $c=0$, separate the positive $b$ pair from the residual spectral cluster. The latter has rank at most two on the rank-four low-block domain, so its remaining singular value is the norm of the smoothly projected residual skew matrix. The norm has a supporting linear functional, and $F_c\ge0$ makes its cusp favorable for a lower support. The quadratic error from the spectral projector has a uniform bound after scaling the low block by $B$. This is the same spectral-support argument used in [the compact-cone lower note](anisotropic-su2-husimi-remainder.md#quadratic-support-through-rank-degeneration), here applied to one large positive low-block pair and a possibly vanishing second pair.

For a fixed small absolute $\delta$, consider the weighted neighborhood

$$
|u|\le\delta a,\qquad |Z|\le\delta\sqrt{aB},\qquad |C|\le\delta B.
\tag{21}
$$

The top spectral pair is separated from the low block by a gap comparable to $a$. Orthogonal block diagonalization gives a top charge and a low skew block of the form

$$
\alpha=a+u+O(|Z|^2/a),\qquad
T=N+C+O(|Z|^2/a).
\tag{22}
$$

One way to obtain (22) is the invariant graph construction for the separated spectral subspace: its graph has norm $O(|Z|/a)$, and the diagonal compression changes only at second order. All constants are uniform in (21). Since $L$ has rank at most six, $T$ has rank at most four. Apply the scalar and low-block spectral support to $(\alpha,T)$. The diagonal errors are controlled by the first and third terms of (16); the compression errors cost at most $CW|Z|^2/a$. Mixed errors are absorbed by the same quadratic expression. This proves (17) inside (21).

Outside (21), $\mathcal R_M(D)\ge\delta^2E_0$. Also $F(a,b,c)\le CE_0$ and (18) holds. Thus nonnegativity of $G$ proves (17) outside the neighborhood after increasing $C_*$. This establishes its global form, which is essential for the next step.

When $a\le4B$, the earlier compact-cone support has coefficient $CW/B$ on $|D|^2$. All three coefficients in (16) are comparable to $W/B$ because $B\le2a$ and $a\le4B$. Consequently (17) holds in that regime as well, after changing the same absolute constant. There is no gap between the two cases.

## Exact transfer to the quadratic form

The [Gauss-free classical comparison](anisotropic-su2-husimi-remainder.md#classical-comparison-without-gauss-law) gives $H_{\rm cl}(X,P)\ge G(L(X,P))$ with $L=XP^t-PX^t$. Write the quadratic remainder $C_*\mathcal R_M$ as $\sum_\alpha w_\alpha(L_\alpha-M_\alpha)^2$, with weights constant on the $EE$, $EQ$, and $QQ$ angular blocks. Therefore

$$
p_X(P):=\frac12|P|^2+V_4(X)-F(a,b,c)
-\ell_M(L-M)+\sum_\alpha w_\alpha(L_\alpha-M_\alpha)^2
\ge0
\tag{23}
$$

for every real $X,P$. For fixed $X$ this is a real quadratic polynomial in $P$, because $L_\alpha=v_\alpha(X)\cdot P$ is linear in momentum. Its homogenized real symmetric matrix in $(P,t)$ is positive semidefinite: positivity for $t\ne0$ follows by applying (23) to $P/t$, and the $t=0$ case follows by continuity. The same matrix is therefore nonnegative on complex vectors.

For a scalar wavefunction, evaluate that positive matrix pointwise on

$$
(-i\nabla\psi(X),\psi(X)).
$$

For a fermion-valued wavefunction, sum this inequality over its fixed finite components. The resulting squares are exactly

$$
\bigl|v_\alpha\cdot(-i\nabla\psi)-M_\alpha\psi\bigr|^2.
$$

Upon integration they give $\|(J_\alpha^{\rm orb}-M_\alpha)\psi\|^2$. The angular fields are divergence-free, so the integrated linear term is the real expectation of the symmetric orbital angular generator. We obtain the exact form inequality

$$
\boxed{
H_{\rm bos}\ge F(a,b,c)
+\ell_M(J^{\rm orb}-M)
-\sum_\alpha w_\alpha(J_\alpha^{\rm orb}-M_\alpha)^2.
}
\tag{24}
$$

This step uses pointwise positivity of a real quadratic form, rather than Weyl or normal quantization of a nonnegative symbol. No derivative of a variable momentum metric and no ordering correction is introduced. The derivation on a smooth compactly supported core extends to the sector form by closure.

## Highest-weight variance

Choose a total Spin(9) highest-weight vector of type $\mu=(a,b,c,d)$ and write $J^{\rm orb}=J-S$, where the fermionic generators $S$ are fixed finite matrices. The scalar orbital fourth row vanishes, so $d$ is bounded by the fixed fermion shift. For the total angular generators, the $EE$ Cartan generator is exactly $a$, and the complementary $\mathfrak{so}(7)$ highest weight is $(b,c,d)$. The exact Casimir identities give

$$
\sum_{\alpha\in EQ}\|J_\alpha\psi\|^2=7a\|\psi\|^2,
\qquad
\sum_{\alpha\in QQ}\|(J_\alpha-M_\alpha)\psi\|^2
=(5b+3c+d+d^2)\|\psi\|^2.
\tag{25}
$$

The $d^2$ term appears because $M$ has zero fourth Cartan coordinate. The orbital squared deviations are therefore bounded by $C$, $C(a+1)$, and $C(B+1)$ in the three respective blocks. With the weights in (16), for $b$ above a fixed positive cutoff,

$$
\sum_\alpha w_\alpha
\|(J_\alpha^{\rm orb}-M_\alpha)\psi\|^2
\le CW\|\psi\|^2.
\tag{26}
$$

The mean orbital angular shift from $M$ is bounded, so (18) also gives an absolute bound $CW$ for the linear term in (24). Consequently

$$
H_{\rm bos}\ge F(a,b,c)-CW
\tag{27}
$$

on the total highest-weight multiplicity space. The bosonic Hamiltonian commutes with the total Spin(9) action; hence Schur decomposition extends the same bound to the full isotype. All these statements are independent of the color representation.

## Yukawa absorption and occupied channel

The fixed fermionic norm bound and the established confinement inequality give, for $b\ge b_*$,

$$
H_2^{\rm ung}\ge F(a,b,c)-CW-C_F\rho,
\qquad
H_2^{\rm ung}\ge c_{\rm conf}b\rho,
$$

Here $c_{\rm conf}>0$ is an absolute confinement constant. Add $C_F/(c_{\rm conf}b)$ times the second inequality to the first. This yields

$$
\left(1+\frac{C_F}{c_{\rm conf}b}\right)H_2^{\rm ung}
\ge F(a,b,c)-CW.
\tag{28}
$$

Since $F(a,b,c)/b\le CWB/b\le2CW$, dividing (28) proves (4a), with $W\asymp\Omega_+$ in this range. This is a sector form bound; no eigenvector, second position moment, or Husimi estimate is needed.

For completeness, the ungauged internal expression is nonnegative: averaging its sixteen charge squares cancels the color Gauss terms because each spatial gamma matrix has zero spinor trace, as in [the charged-sector charge identity](charged-su2-semiclassical-lower.md#averaging-the-slow-charge-square). When $0\le b<b_*$, the classical bound (3) gives $F(a,b,c)\le C_{b_*}\Omega_+(a,b,c)$; it is zero if $b=c=0$. Thus nonnegativity extends (4a) to all remaining second rows. The constant still depends only on the fixed model, since $b_*$ is fixed.

Let $v=(\kappa_2,\kappa_3,\kappa_4)$, suppose $v_2$ is sufficiently large, and assume the retained occupation $N$ gives the standard admitted-label condition $\mu_i\ge v_i-A(N+1)$. For $N+1\le\varepsilon v_2$ with fixed small $\varepsilon$, low internal energies and (15) imply $\mu_1\le C v_1$; larger energies already exceed the target comparator. Also $\mu_2\ge cv_2$, so $\Omega_+(\mu_1,\mu_2,\mu_3)\le C\Omega_+(v)$. Equations (4a), (14), and (4) then give

$$
\boxed{
e_2(\mu,\tau)
\ge\tau_{\kappa,\chi}
-C(N+1)\Omega_+(v).
}
\tag{29}
$$

Thus a retained positive occupation cost $cNR$ absorbs this internal loss whenever $R/\Omega_+(v)\to\infty$, with the vacuum threshold handled separately. Equation (29) is uniform in the retained color type. It supplies the sharp internal input but does not itself prove a uniform exterior comparison or settle the gluing regime where $R$ is only a fixed multiple of $\Omega_+$.

In fact (29) extends to every occupation $N$: if $N+1>\varepsilon v_2$, then (4) implies $\tau_{\kappa,\chi}\le C v_2\Omega_+(v)$ for $v_2$ above a fixed cutoff, and a larger constant makes its right side nonpositive. Nonnegativity of $H_2^{\rm ung}$ then proves the bound without any angular or color condition. For bounded $v_2$, the same conclusion follows from $\tau_{\kappa,\chi}\le C\Omega_+(v)$. The small-occupation argument is the part that uses the admitted-label condition.

Applying (4a) to the necessary vacuum-channel internal labels and using their fixed label loss also gives the matching actual threshold lower bound. Consequently the parity-seed domain has the fully anisotropic two-sided estimate

$$
\boxed{
\bigl|\tau_{\kappa,\chi}-F(\kappa_2,\kappa_3,\kappa_4)\bigr|
\le C\Omega_+(\kappa_2,\kappa_3,\kappa_4).
}
\tag{30}
$$

For large second internal row the proof uses (15) to bound the first row of every low-energy admitted type, then (4a) and monotonicity of $F$; high-energy types already satisfy the desired lower bound. For a fixed small second internal row, threshold nonnegativity gives the lower side after increasing the constant. The finite ordinary/superspin relation preserves this estimate.

## Separated first-row consequence

The completed [separated-first-row gluing argument](separated-first-row-gluing.md) already uses the upper threshold estimate and the fixed-second-row form of (15) to obtain nonbinding when the largest total row $n$ satisfies $n\gg(1+b)(1+m)$, with $b$ the second total row and $m$ the third. That argument does not require the sharp lower estimate (4a). Its exact representation domain and exterior hypotheses are stated in the linked note.
