# Angular matching core

Date: 2026-10-12. Status: new exact angular and form inequalities, pending independent review. The unit [ENTRY.md](../ENTRY.md) was read in full. This note replaces the coherent-state angular estimate for rectangular high-spin sectors by a finite-dimensional representation inequality. It improves their proved physical core radius from $c k^{8/15}$ to $c k^{2/3}$. It does not establish the full exterior comparison or absence of excited states.

## Result

Put $\rho=|X|$ for the physical SU(3) coordinate $X\in\mathbb R^{9\times8}$, and set

$$
C_*=F(1,1,1)=9\,2^{-4/3}.
$$

For a pure orbital Spin(9) highest weight $\nu$, define

$$
\begin{aligned}
\mathcal C_9(\nu)&=\nu_1(\nu_1+7)+\nu_2(\nu_2+5)
+\nu_3(\nu_3+3)+\nu_4(\nu_4+1),\\
K_\nu&=\nu_1^2+7\nu_1-\nu_2-\nu_3-\nu_4,\\
\gamma_\nu&=[\mathcal C_9(\nu)-3K_\nu]_+.
\end{aligned}
\tag{1}
$$

The actual bosonic form on that orbital isotype obeys

$$
\boxed{
T+V_4\ge C_*\gamma_\nu^{2/3}
+\frac{\gamma_\nu}{11\rho^2}.
}
\tag{2}
$$

Equation (2) is a quadratic-form inequality, with the first term multiplied by the norm squared and the last term interpreted as a multiplication form. No Gauss constraint is needed. For the exact orbital rectangle $\nu=(k,k,k,k)$,

$$
\gamma_\nu=k(k+4).
\tag{3}
$$

For ordinary total rotation types $(k,k,k,k)+O(1)$, the fixed fermion representation changes the coefficient to a uniform $\gamma_k=k^2-O(k)$. Consequently every normalized vector in their finite reducing sum, supported in $\rho\le L$, satisfies

$$
\boxed{
q_3[\psi]\ge C_*k^{4/3}-C_0k^{1/3}
+\frac{\gamma_k}{11L^2}-B_3L,
\qquad B_3\le16\sqrt3.
}
\tag{4}
$$

In particular, at $L=c k^{2/3}$ with a sufficiently small fixed $c>0$, the positive term above the leading coefficient has order $k^{2/3}$. It dominates the $O(k^{1/3})$ threshold upper remainder already proved for both signs of the exact superspin rectangle.

## Matching inequality for a representation

Let $J_{ij}$ be the self-adjoint rotation generators on $V_\nu$, normalized so that $\sum_{i<j}J_{ij}^2=\mathcal C_9(\nu)I$. For any nonnegative edge weights $w_{ij}$ on the complete graph with nine vertices, define

$$
\mathfrak m_4(w)=\min_{\substack{M\text{ a matching}\\|M|=4}}
\sum_{\{i,j\}\in M}w_{ij}.
$$

Then the exact operator inequality is

$$
\boxed{
\sum_{i<j}w_{ij}J_{ij}^2
\ge\gamma_\nu\,\mathfrak m_4(w)I.
}
\tag{5}
$$

The trivial representation has $K_\nu=\gamma_\nu=0$ and needs no argument. Otherwise $K_\nu>0$. For any unit vector $v$, put

$$
c_{ij}=\frac{\langle v,J_{ij}^2v\rangle}{K_\nu}.
$$

These nonnegative numbers satisfy the matching-polytope inequalities. To see the degree constraint, fix a coordinate $i$. The operator $\sum_{j\ne i}J_{ij}^2$ is the difference between the Spin(9) Casimir and the Casimir of the Spin(8) subgroup fixing that coordinate. Under branching to Spin(8), the latter's minimum is at least

$$
\nu_2(\nu_2+6)+\nu_3(\nu_3+4)+\nu_4(\nu_4+2).
$$

The last Spin(8) coordinate contributes a further nonnegative square. Subtraction gives

$$
\sum_{j\ne i}J_{ij}^2\le K_\nu I,
\qquad \sum_{j\ne i}c_{ij}\le1.
\tag{6}
$$

For an odd coordinate subset $S$ with $|S|=2r+1$, $1\le r\le4$, the internal edge sum is the Casimir of its Spin($2r+1$) subgroup. Every highest coordinate in that restriction is at most $\nu_1$, hence

$$
\sum_{i<j\,;\,i,j\in S}J_{ij}^2
\le r\nu_1(\nu_1+r)I\le rK_\nu I.
\tag{7}
$$

The second inequality follows from

$$
K_\nu-\nu_1(\nu_1+4)
=3\nu_1-\nu_2-\nu_3-\nu_4\ge0.
$$

Thus $\sum_{i<j\,;\,i,j\in S}c_{ij}\le r$ for every odd $S$.

[Edmonds' matching-polytope theorem, Theorem (P), pp. 125--126](https://nvlpubs.nist.gov/nistpubs/jres/69B/jresv69Bn1-2p125_A1b.pdf), states that nonnegativity, these vertex-degree bounds, and the odd-subset bounds describe the convex hull of matching incidence vectors. This is the only external combinatorial theorem used here.

Express $c$ as such a convex combination and regard it as the edge-incidence expectation of a random matching $M$. The total Casimir gives

$$
\mathbb E|M|=\frac{\mathcal C_9(\nu)}{K_\nu}.
$$

Every matching has at most four edges, and every matching outside the four-edge class has at most three. Therefore

$$
\mathbb P(|M|=4)\ge\frac{\mathcal C_9(\nu)}{K_\nu}-3.
\tag{8}
$$

Dropping the nonnegative cost of the smaller matchings proves (5). This step retains a positive four-edge mass even for bounded perturbations of a rectangular weight. It loses no factor depending on ratios between the edge weights.

For the exact rectangle, $K_\nu=k(k+4)$ and the total Casimir is $4k(k+4)$. The matching combination is then supported entirely on four-edge matchings. For $|\nu_i-k|\le D$ with fixed $D$, one convenient explicit lower coefficient is

$$
\gamma_\nu\ge\gamma_k:=[k^2-10Dk-2D^2-32D]_+.
\tag{9}
$$

This follows by expanding (1) with $\nu_i=k+\beta_i$, $|\beta_i|\le D$. In particular $\gamma_k=k^2-O(k)$ uniformly over the allowed weights.

## Actual orbit kinetic form

The full-rank set of $X\in\mathbb R^{9\times8}$ has full Lebesgue measure. Fix its Gram matrix $G=X^tX>0$. The fiber is a spatial SO(9) orbit, with Haar conditional measure. Choose a color-coordinate diagonalizer of $G$ and a spatial body frame so that the representative is

$$
X_0=\begin{pmatrix}
\sqrt{q_1}&&0\\
&\ddots&\\
0&&\sqrt{q_8}\\
0&\cdots&0
\end{pmatrix}O^t,
\qquad q_a>0,
\qquad q_9:=0.
\tag{10}
$$

The matrix $O$ is only an orthonormal coordinate change in the color vector space; no preservation of the fixed SU(3) structure-constant array is assumed. The configuration and its potential remain the original ones.

At $gX_0$ the body-frame orbit tangent vectors $gE_{ij}X_0$ are mutually orthogonal in the Euclidean configuration metric, and

$$
\|E_{ij}X_0\|^2=q_i+q_j.
$$

Pointwise Bessel's inequality for the ambient gradient therefore gives

$$
\frac12|\nabla_X\psi|^2
\ge\frac12\sum_{i<j}
\frac{|\mathcal R_{ij}\psi|^2}{q_i+q_j},
\tag{11}
$$

where $\mathcal R_{ij}$ differentiates along $g\mapsto g\exp(tE_{ij})$. This is the orthogonal projection of the gradient onto the actual spatial orbit. It does not discard a cross term by assumption, choose a horizontal connection, or replace the Euclidean kinetic operator by a formal rigid-body expression.

Integrate (11) on the Haar fiber. If $\psi$ is in orbital type $\nu$, the right-regular generators on that fiber act in copies of $V_\nu^*$, with the same Casimir and branching bounds. Thus (5), with $w_{ij}=(q_i+q_j)^{-1}$, gives

$$
T_{\mathrm{orbit},G}
\ge\frac{\gamma_\nu}{2}
\min_{|M|=4}\sum_{\{i,j\}\in M}\frac1{q_i+q_j}.
\tag{12}
$$

The remaining part of the ambient kinetic form is nonnegative. A measurable choice of body frame suffices, since no shape derivative of that choice occurs in (11)--(12). The potential and $\rho^2=\operatorname{tr}G$ are constant along each spatial orbit.

## Classical comparison at the same coordinate

The scalar expression on the right of (12) has an exact real-momentum realization at the same $X$. In the representative (10), let $x_i$ be its mutually orthogonal color rows, so $|x_i|^2=q_i$ and $x_9=0$. Fix a four-edge matching and a nonnegative number $a$. For each matched pair $i,j$, choose

$$
p_i=-\frac{a\,x_j}{q_i+q_j},\qquad
p_j=\frac{a\,x_i}{q_i+q_j}.
\tag{13}
$$

Set all other momenta to zero. Then the only nonzero angular entries are $L_{ij}=a$ on the matched pairs, the four skew singular values all equal $a$, and

$$
T(X,P)=\frac{a^2}{2}\sum_{\{i,j\}\in M}\frac1{q_i+q_j}.
\tag{14}
$$

All denominators are positive on the full-rank set, including pairs involving the ninth row. The construction need not satisfy Gauss law; the [classical radius inequality](classical-radius-gap.md#classical-result) was proved without that constraint.

Take $a=\sqrt{\gamma_\nu}$ and a minimizing matching. Applying that classical theorem to (13) at the same coordinate gives

$$
\frac{\gamma_\nu}{2}\min_{|M|=4}
\sum_{\{i,j\}\in M}\frac1{q_i+q_j}+V_4(X)
\ge C_*\gamma_\nu^{2/3}+\frac{\gamma_\nu}{11\rho^2}.
\tag{15}
$$

Combining (11)--(15) and integrating over the Gram matrix proves (2). In particular, no angular coherent states, position smoothing, or momentum cutoffs enter the argument.

## Form domain and fermion shift

Initially apply the proof to smooth compactly supported orbital-isotypic vectors. The full-rank set has full measure, and (11) holds pointwise there. Nonnegativity permits integration without imposing a cutoff around the singular-rank locus. Finite-dimensional representation decomposition on each Haar fiber extends to the weak orbit derivatives by closure. Finally, bosonic form-core approximation and Fatou's lemma extend (2) to the full closed form domain of $T+V_4$. This avoids differentiating a singular polar frame and does not assume that the singular-rank set has zero Sobolev capacity.

The fermionic space for SU(3) is fixed. If the total ordinary type $\lambda^{(k)}$ satisfies $\lambda_i^{(k)}=k+O(1)$, every orbital type $\nu$ occurring after separation of the fermion factor satisfies $\nu_i=k+O(1)$, with a uniform bound on the shifts. This is the usual finite tensor-factor weight bound already used in the high-spin comparison. One may use any fixed $D$ bounding these orbital shifts in (9).

The bosonic form commutes with the orbital isotypic projectors. Sum (2) over those components and use (9). This gives the global bosonic inequality

$$
T+V_4\ge C_*\gamma_k^{2/3}+\frac{\gamma_k}{11\rho^2}
\tag{16}
$$

on the indicated total ordinary reducing sum, including its physical gauge-invariant part. Since $\gamma_k=k^2-O(k)$,

$$
C_*\gamma_k^{2/3}\ge C_*k^{4/3}-C_0k^{1/3}
\tag{17}
$$

for all sufficiently large $k$.

The Yukawa matrix has the pointwise lower bound $V_F(X)\ge-B_3\rho$. Adding it to (16) proves (4) for vectors supported in $\rho\le L$. The same estimate follows under $\langle\rho^2\rangle\le L^2$ whenever the separate forms are finite, using $\langle\rho^{-2}\rangle\ge\langle\rho^2\rangle^{-1}$ and $\langle\rho\rangle\le L$. For the localized full BFSS form, local ellipticity and boundedness of the multiplication potentials give the required form-core approximation. Thus the supported statement applies to actual radial localizations of eigenfunctions.

For exact positive superspin $\kappa=(k,k,k,k)$, its ordinary constituents lie in $V_{256}\otimes\kappa$ and have another bounded weight shift. They therefore satisfy the same estimates with a larger fixed $D$. Radial multiplication preserves this finite sum of ordinary types. It need not preserve the superspin sector itself.

## Enlarged core and eigenstate escape

Fix an energy upper bound

$$
E_k\le C_*k^{4/3}+C_Ek^{1/3}.
\tag{18}
$$

For large $k$, $\gamma_k\ge k^2/2$. Choose $c_0>0$ sufficiently small that $B_3c_0^3\le1/44$. Then every vector $v$ in the above ordinary reducing sum supported in $\rho\le c_0k^{2/3}$ obeys, for all sufficiently large $k$,

$$
\boxed{
q_3[v]-E_k\|v\|^2\ge d_0 k^{2/3}\|v\|^2,
\qquad d_0=\frac1{88c_0^2}>0.
}
\tag{19}
$$

Indeed, the inverse-radius term minus the Yukawa loss is at least

$$
\left(\frac1{22c_0^2}-B_3c_0\right)k^{2/3}
\ge\frac{k^{2/3}}{44c_0^2},
$$

and the total $O(k^{1/3})$ error is eventually at most half this quantity.

Let $\psi_k$ be a normalized exact eigenfunction satisfying (18), in either such an ordinary sector or the exact superspin rectangle with either conjugation sign. Set $c_*=c_0/2$. For every $N$, choose nested radial cutoffs between the balls of radii $c_*k^{2/3}$ and $c_0k^{2/3}$. Their derivatives are $O_N(k^{-2/3})$. The exact localized eigenfunction identity and (19) give at each step

$$
d_0k^{2/3}\|\chi_j\psi_k\|^2
\le\frac12\|\nabla\chi_j\,\psi_k\|^2
\le C_Nk^{-4/3}\|\chi_{j+1}\psi_k\|^2.
\tag{20}
$$

Every iteration therefore gains $k^{-2}$ in squared norm. An arbitrary fixed number of iterations proves

$$
\boxed{
\|\mathbf1_{\{|X|\le c_*k^{2/3}\}}\psi_k\|
=O(k^{-\infty}).
}
\tag{21}
$$

The same fixed $c_*$ works for every inverse power; the constants in the bounds may depend on that power. Every fixed prefactor at exponent $2/3-\epsilon$, $\epsilon>0$, is consequently covered as well.

For the superspin rectangle, the [explicit threshold upper remainder](rectangular-threshold-remainder.md) gives (18) for every subthreshold eigenvalue, uniformly in either canonical conjugation sign. The ordinary rectangle's explicit upper bound in [threshold-relative-occupation.md](threshold-relative-occupation.md), equation (15), likewise gives (18) for every ordinary rectangular subthreshold eigenvalue. Hence (21) unconditionally strengthens the earlier [growing-radius escape result](growing-radius-eigenstate-escape.md) for both families. A general near-rectangular ordinary sequence only requires the stated energy hypothesis (18); no additional threshold formula is asserted for that sequence.

The elementary Yukawa bound becomes comparable to the positive inverse-radius term at $|X|\asymp k^{2/3}$. This locates the endpoint of the present core argument. Beyond it, the fast oscillator cancellation and the actual threshold-relative exterior comparison remain separate requirements. The result does not rule out positive point spectrum and does not resolve the all-rank assertion.
