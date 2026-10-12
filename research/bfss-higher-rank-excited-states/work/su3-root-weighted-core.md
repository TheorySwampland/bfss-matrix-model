# SU(3) root-weighted core

Date: 2026-10-12. Status: new classical support and quantum form derivation, pending independent review. The unit [ENTRY.md](../ENTRY.md) was read in full. This note applies the direct quadratic-form transfer to the full SU(3) classical radius gap. A fixed shift separates the angular eigenvalues before constructing a global support, and the individual root variances pay its quadratic error. The resulting core reaches an absolute multiple of $n^{2/3}$ through every weight tie and every ratio of the four rows.

## Result

Let $\lambda=(n,b,m,r)$ be a dominant ordinary Spin(9) weight, and put

$$
\rho=|X|,\qquad
F_\lambda=F(b,m,r),\qquad
\Omega_\lambda=\frac{(1+b)^{2/3}}{(1+m+r)^{1/3}}.
\tag{1}
$$

There are absolute constants $C,D$ such that the bosonic SU(3) form, tensored with its fixed fermion module, satisfies on the total ordinary isotype

$$
\boxed{
q_{\rm bos}[\psi]
\ge(F_\lambda-C\Omega_\lambda)\|\psi\|^2
+\frac{(n-D)_+^2}{11}\int\rho^{-2}|\psi|^2.
}
\tag{2}
$$

This bound requires no Gauss constraint, coordinate-rank assumption, label-gap assumption, or positive lower bound on $m/n$. It therefore also holds on the physical subspace and on either color-conjugation sign. The fourth row may vanish.

Suppose the sector's own actual threshold obeys the established bound $\tau\le F_\lambda+C_\tau\Omega_\lambda$. Then there are absolute $n_0,\delta>0$ such that

$$
\boxed{
q_3[\psi]\ge\tau\|\psi\|^2
+\frac{n^2}{88}\int\rho^{-2}|\psi|^2,
\qquad
n\ge n_0,\quad
\operatorname{supp}\psi\subset\{\rho\le\delta n^{2/3}\}.
}
\tag{3}
$$

The threshold input is provided by [the fully anisotropic internal theorem](full-anisotropic-su2-remainder.md) on its parity-seed domain. Exact positive superspin has the same supported statement with its own threshold, after enlarging constants over the fixed ordinary constituent shifts. No equality of ordinary and superspin thresholds is assumed.

## A global weighted matrix estimate

Let $A=\operatorname{diag}(\eta_1,\ldots,\eta_q)$ be Hermitian with decreasing eigenvalues and adjacent gaps at least one. For a Hermitian perturbation $D$, define

$$
\mathcal R_A(D)=\sum_{i,j}
\frac{|D_{ij}|^2}{1+|\eta_i-\eta_j|}.
\tag{4}
$$

If $\zeta_i$ are the ordered eigenvalues of $A+D$, then

$$
\boxed{
|\zeta_i-\eta_i|\le\sqrt{\mathcal R_A(D)}+\frac12\mathcal R_A(D).
}
\tag{5}
$$

To prove the upper bound, take a unit vector in the span of the eigenvectors of $A$ with eigenvalues at most $\eta_k$, and set

$$
s=\sum_i(\eta_k-\eta_i)|v_i|^2\ge0.
$$

Weighted Cauchy–Schwarz gives

$$
|v^*Dv|^2
\le\mathcal R_A(D)
\sum_{i,j}(1+|\eta_i-\eta_j|)|v_i|^2|v_j|^2
\le\mathcal R_A(D)(1+2s).
$$

Consequently the Rayleigh quotient is at most $\eta_k-s+\sqrt{\mathcal R_A(D)(1+2s)}$. The inequality

$$
-s+\sqrt{R(1+2s)}\le\sqrt R+\frac R2
$$

and min–max prove the upper half of (5). The upper spectral subspace gives the lower half.

There is also an absolute $R_0>0$ such that

$$
\boxed{
\zeta_i-\eta_i=D_{ii}+O(\mathcal R_A(D))
\quad\text{if}\quad\mathcal R_A(D)\le R_0,
}
\tag{6}
$$

uniformly in every spectral gap and in $A$. Here one may take $R_0=1/100$. For a fixed index $i$, put $K_{jj}=|\eta_j-\eta_i|$ on its complementary coordinate subspace. For $j,k\ne i$,

$$
1+|\eta_j-\eta_k|
\le3|\eta_j-\eta_i|\,|\eta_k-\eta_i|.
$$

Hence

$$
\|K^{-1/2}D_{i^\perp,i^\perp}K^{-1/2}\|
\le\sqrt{3\mathcal R_A(D)}.
$$

Equation (5) makes $|\zeta_i-\eta_i|<1/4$ in the indicated range. The normalized complementary matrix is therefore a diagonal sign matrix plus a perturbation of norm less than $1/2$, and its inverse has norm at most two. Its Schur complement gives

$$
|\zeta_i-\eta_i-D_{ii}|
\le2\sum_{j\ne i}\frac{|D_{ij}|^2}{|\eta_j-\eta_i|}
\le4\mathcal R_A(D),
$$

proving (6). The argument is finite-dimensional and proves the global and local estimates directly; it assumes no perturbation bound in the unweighted operator norm.

## Shifted angular support

Let $J=\begin{psmallmatrix}0&1\\-1&0\end{psmallmatrix}$ and define

$$
h=(n+4,b+3,m+2,r+1),\qquad
M_h=h_1J\oplus h_2J\oplus h_3J\oplus h_4J\oplus0.
\tag{7}
$$

All adjacent eigenvalue gaps of $A_h=iM_h$ are at least one, including the gaps adjoining zero. For any real skew matrix $L$, apply (4) to $D_h=i(L-M_h)$ in an orthonormal eigenbasis of $A_h$, and denote the resulting real quadratic form by $\mathcal R_h(L-M_h)$. Put

$$
G(L)=F(l_2(L),l_3(L),l_4(L)),\qquad
F_h=F(h_2,h_3,h_4),
$$

where $l_1\ge l_2\ge l_3\ge l_4\ge0$ are the skew singular values. Define the linear functional

$$
\ell_h(D)=\sum_{i=2}^4g_iD_{2i-1,2i},\qquad
g_i=\partial_{i-1}F(h_2,h_3,h_4).
\tag{8}
$$

Then, with an absolute constant independent of every row ratio,

$$
\boxed{
G(L)\ge F_h+\ell_h(L-M_h)
-C\Omega_\lambda\mathcal R_h(L-M_h)
\qquad(L\in\mathfrak{so}(9)).
}
\tag{9}
$$

The shift in (7) is fixed; it separates the omitted largest eigenvalue even when $n=b$. It also makes the other three positive eigenvalues strictly positive and separated. It does not impose a gap on the physical target weight.

For small $\mathcal R_h$, equations (5)–(6) identify the four positive perturbed eigenvalues with their respective Cartan coordinates up to a quadratic error. The scalar derivative estimates proved in [the fully anisotropic remainder](full-anisotropic-su2-remainder.md#weighted-angular-support) imply, in a fixed neighborhood of the shifted triple,

$$
|\nabla F|+\|\nabla^2F\|\le C\Omega_\lambda.
\tag{10}
$$

Indeed its second and third charges are at least two and one, respectively; the anisotropic Hessian bounds and the compact-ratio case give (10) with the same scale. Scalar Taylor expansion and (6) prove (9) in the small range.

To extend the support globally, let $(a,u,v)=(h_2,h_3,h_4)$ and $B=u+v$. For every $s\ge0$,

$$
0\le F(a,u,v)-F((a-s)_+,(u-s)_+,(v-s)_+)
\le C\Omega_\lambda s.
\tag{11}
$$

For $s\le B/4$, integrate the frequency derivative bound along the decreasing path: its first charge is at most $a$, and the sum of its last two charges is at least $B/2$. For $s>B/4$, use $F(a,u,v)\le C a^{2/3}B^{2/3}\le C\Omega_\lambda s$. The shifted frequency scale is comparable to $\Omega_\lambda$ by the fixed-shift estimate.

If $\mathcal R_h\ge R_0$, equation (5) gives $\max_i|l_i-h_i|\le C\mathcal R_h$. Monotonicity of $F$ and (11) bound $F_h-G(L)$ by $C\Omega_\lambda\mathcal R_h$. Also $|\ell_h(L-M_h)|\le C\Omega_\lambda\sqrt{\mathcal R_h}\le C\Omega_\lambda\mathcal R_h$. Enlarging $C$ proves (9) in this remaining range. Thus its support is global, including distant changes of eigenvalue order and rank.

## Root variance

In an orthonormal real root-plane basis of $\mathfrak{so}(9)$, the quadratic form in (4) is, up to a fixed common normalization factor,

$$
\begin{aligned}
\mathcal R_h(D)\asymp{}&
\sum_{i=1}^4|D_{H_i}|^2
+\sum_{i<j}\frac{|D_{e_i-e_j}|^2}{1+h_i-h_j}
+\sum_{i<j}\frac{|D_{e_i+e_j}|^2}{1+h_i+h_j}
+\sum_i\frac{|D_{e_i}|^2}{1+h_i}.
\end{aligned}
\tag{12}
$$

Each root component contains its two real coordinates. This follows by writing $iD$ in the eigenbasis with eigenvalues $h_1,\ldots,h_4,0,-h_4,\ldots,-h_1$: a root matrix connects exactly the eigenvalue pairs with the displayed difference. With the skew norm $\sum_{i<j}D_{ij}^2$ and orthonormal real generators, the common factor is two.

Let $X_\alpha,Y_\alpha$ be such an orthonormal real root pair and $\psi$ a total highest-weight vector of weight $\lambda$. The exact highest-weight identity is

$$
\|X_\alpha\psi\|^2+\|Y_\alpha\psi\|^2
=\langle\lambda,\alpha\rangle\|\psi\|^2.
\tag{13}
$$

For example, for the root $e_i-e_j$, with $p=2i-1$, $q=2i$, $s=2j-1$, $t=2j$, one can take $(J_{ps}+J_{qt})/\sqrt2$ and $(J_{qs}-J_{pt})/\sqrt2$. Their raising combination annihilates the highest vector, and the root commutator gives (13). The sum-root pair uses the opposite signs; the short-root pair is $(J_{p9},J_{q9})$. In particular the short-root variance is $\lambda_i$, not twice that number.

Write $J^{\rm orb}=J-S$ with fixed fermionic matrices $S$. Every denominator in (12) is bounded below by a positive constant times $1+\langle\lambda,\alpha\rangle$. Thus each root pair contributes at most a constant to the expectation of $\mathcal R_h(J^{\rm orb}-M_h)$. The Cartan deviations are the fixed shifts $\lambda_i-h_i$ and the bounded $S_{H_i}$. There are only sixteen positive roots, so

$$
\boxed{
\mathcal R_h[J^{\rm orb}-M_h;\psi]\le C\|\psi\|^2,
\qquad
|\langle\ell_h(J^{\rm orb}-M_h)\rangle|
\le C\Omega_\lambda\|\psi\|^2.
}
\tag{14}
$$

Here the first expression means the sum of the squared operator norms with the positive coefficients of (12), rather than a product of noncommuting angular components. Formula (13) is what prevents a factor of the largest row from entering the error at a nearly tied root.

## Transfer with the centrifugal term

The Gauss-free [classical radius gap](classical-radius-gap.md#classical-result), with its radius-preserving proof, states

$$
H_{\rm cl}(X,P)\ge G(L(X,P))
+\frac{l_1(L(X,P))^2}{11\rho^2}
\ge G(L(X,P))+\frac{L_{12}(X,P)^2}{11\rho^2}.
\tag{15}
$$

The last inequality uses $|L_{12}|\le l_1(L)$. Combine (15) and (9). For fixed $X\ne0$ the expression

$$
H_{\rm cl}(X,P)-\frac{L_{12}^2}{11\rho^2}
-F_h-\ell_h(L-M_h)
+C\Omega_\lambda\mathcal R_h(L-M_h)
\tag{16}
$$

is nonnegative and is a real quadratic polynomial in momentum $P$. Homogenize it in $(P,t)$. Its real symmetric matrix is positive semidefinite, hence remains nonnegative on the complex vector $(-i\nabla\psi(X),\psi(X))$, componentwise in fermion space. Integration gives the exact form inequality

$$
\begin{aligned}
q_{\rm bos}[\psi]\ge{}&F_h\|\psi\|^2
+\langle\ell_h(J^{\rm orb}-M_h)\rangle
-C\Omega_\lambda\mathcal R_h[J^{\rm orb}-M_h;\psi]\\
&+\frac1{11}\|\rho^{-1}J^{\rm orb}_{12}\psi\|^2.
\end{aligned}
\tag{17}
$$

This is the same direct positive-matrix argument as in [the internal lower bound](full-anisotropic-su2-remainder.md#exact-transfer-to-the-quadratic-form). It is not a positivity assertion for Weyl quantization. No derivative of the momentum metric or of $\rho^{-2}$ occurs. The rotation field is divergence-free and preserves $\rho$; moreover $\rho^{-1}|v_{12}(X)|\le1$, so the retained square is controlled by the kinetic form on the initial core. One can work away from $X=0$ and pass to the form closure.

On the total highest-weight space,

$$
J^{\rm orb}_{12}\psi=(n-S_{12})\psi,
\qquad
\|\rho^{-1}J^{\rm orb}_{12}\psi\|^2
\ge(n-\|S_{12}\|)_+^2\|\rho^{-1}\psi\|^2.
\tag{18}
$$

Equations (14), (17), and (18), together with $F_h\ge F_\lambda$, prove (2). The final bound is scalar and radial. Rotational invariance and Schur decomposition extend it from the highest-weight multiplicity space to the entire ordinary isotype. None of these steps restricts the color representation.

## Supported full Hamiltonian

On bounded radial support the actual Yukawa term obeys $V_F\ge-B_3\rho$. Combining it with (2) gives

$$
q_3[\psi]\ge(F_\lambda-C\Omega_\lambda)\|\psi\|^2
+\frac{(n-D)_+^2}{11}\int\rho^{-2}|\psi|^2
-B_3\int\rho|\psi|^2.
\tag{19}
$$

Take $n\ge2D$, and use $\Omega_\lambda\le C_0n^{2/3}$. Inserting the actual threshold upper bound leaves a loss at most $(C+C_\tau)\Omega_\lambda+B_3\delta n^{2/3}$ on $\rho\le\delta n^{2/3}$. Choose the fixed $\delta>0$ so small that

$$
(C+C_\tau)C_0\delta^2+B_3\delta^3\le\frac1{88}.
\tag{20}
$$

The retained coefficient is at least $n^2/44$, and (20) absorbs the error with half of that coefficient, proving (3). In particular, for support in $\rho\le R\le\delta n^{2/3}$,

$$
q_3[\psi]\ge\left(\tau+\frac{n^2}{88R^2}\right)\|\psi\|^2.
\tag{21}
$$

For exact positive superspin, every ordinary constituent has a uniformly bounded label shift. Apply the ordinary estimate with one enlarged $D$, use the bounded-shift estimate for $F$ and $\Omega$, and compare to the exact superspin threshold upper bound. Radial localization need only preserve the finite ordinary constituent sum; it need not preserve superspin itself.

## Uniform exterior scale

The new core removes the earlier overlap restriction involving $b/n$ and $m/\sqrt n$. Indeed,

$$
\frac{\Omega_\lambda}{n^{2/3}}
\le C(1+m)^{-1/3}.
\tag{22}
$$

Thus for every $m\to\infty$, the frequency scale lies strictly below the core, irrespective of the other row ratios. If the needed exterior inequalities require only a sufficiently large fixed value of $R/\Omega_\lambda$, one can instead fix $R=\varepsilon n^{2/3}$ with $2\varepsilon\le\delta$ and choose a fixed sufficiently large cutoff $m_0$ after $\varepsilon$. Then $R/\Omega_\lambda\ge c\varepsilon m_0^{1/3}$ uniformly for every $n\ge b\ge m\ge m_0$ and $0\le r\le m$.

For the geometric lower scale, $F_\lambda\lesssim n^{4/3}$ and the threshold upper bound imply

$$
\frac{R^5}{(1+\tau)^2}\ge c_\varepsilon n^{2/3}
\tag{23}
$$

at $R=\varepsilon n^{2/3}$ for large $n$. The root-weighted core therefore supplies the missing uniform core input for gluing above a fixed third-row cutoff. The exterior compression, slow-channel gap, and final spectral conclusion remain the separate gluing steps.
