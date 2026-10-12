# Anisotropic SU(2) Husimi remainder

Date: 2026-10-12. Status: new classical and quantum lower-bound derivation, pending independent review. The unit [ENTRY.md](../ENTRY.md) was read in full. This note proves a uniform anisotropic lower remainder of order $k^{1/3}$ when the second internal angular row is of order $k$. It includes a vanishing or degenerating third row and allows every color representation. It supplies a lower bound rather than an upper trial or a higher-rank eigenstate.

## Result

Let $H_2^{\rm ung}$ be the SU(2) Schrödinger expression before the color Gauss restriction, in the normalization of [su2-angular-remainder.md](su2-angular-remainder.md). For a nonzero ordinary Spin(9) type $\mu$ and any total color type $\tau$, write $e_2(\mu,\tau)$ for its spectral bottom. Fix $0<a<M<\infty$. There are constants $C,k_0$, independent of $\tau$, such that

$$
\boxed{
e_2(\mu,\tau)\ge F(\mu_1,\mu_2,\mu_3)-Ck^{1/3}
\quad\text{if}\quad ak\le\mu_2\le\mu_1\le Mk,\quad k\ge k_0.
}
\tag{1}
$$

Here

$$
F(a,b,c)=\inf_{q_i>0}\left[\frac12\sum_{i=1}^3\frac{l_i^2}{q_i}+\sum_{i<j}q_iq_j\right],
\qquad (l_1,l_2,l_3)=(a,b,c).
\tag{2}
$$

The entries may be integral or half-integral, repeated positive rows are allowed, and $\mu_3$ may be zero, bounded, or diverge sublinearly. The fourth row is automatically bounded by six in every nonzero total sector. There is no assumption on the size of the color Casimir. A restriction to a physical singlet, a color-conjugation sign, or any further commuting symmetry only increases the spectral bottom and preserves (1).

The proof has three ingredients: a Gauss-free classical SU(2) comparison, a second position moment obtained from the accepted high-angular-sector confinement, and a quadratic supporting estimate for $F$ applied to the angular momentum of a positive Husimi distribution. At a vanishing third charge the required estimate is one-sided; the norm cusp has the favorable sign. The proof does not quantize an inverse Gram matrix or choose a Gram eigenframe.

## Classical comparison without Gauss law

Let $X,P\in\mathbb R^{9\times3}$ be arbitrary. Write $q_i$ for the eigenvalues of $X^tX$, and let $l_1\ge l_2\ge l_3\ge0$ be the nonnegative skew singular values of

$$
L=XP^t-PX^t.
$$

Then

$$
\boxed{\frac12|P|^2+\sum_{i<j}q_iq_j\ge F(l_1,l_2,l_3).}
\tag{3}
$$

Unlike the stronger fixed-Gram inequality in [su2-classical-minimum.md](su2-classical-minimum.md), (3) does not require $X^tP=P^tX$. This follows by specializing the nuclear-majorization and exchange-concavity argument of [full-classical-obstruction.md](full-classical-obstruction.md) to the exact SU(2) potential.

For detail, diagonalize the color Gram matrix and let $x_i,p_i$ be the resulting columns. Put $y_i=\sqrt{q_i}|p_i|$. Then

$$
T\ge\frac12\sum_i\frac{y_i^2}{q_i},\qquad
\sum_{i>r}y_i^\downarrow\ge\sum_{j>r}l_j\quad(r=0,1,2).
\tag{4}
$$

The second assertion is the nuclear-norm best-rank approximation inequality: any $r$ column bivectors have rank at most $2r$, while $\|x_i\wedge p_i\|_*\le2y_i$. Zero $y_i$ may be deleted, decreasing the potential. The case $l_3>0$ has three positive remaining entries; the other cases follow by continuity. Set

$$
S_y=\sum_i y_i,\qquad \Lambda=(S_y-l_2-l_3,l_2,l_3).
$$

Equation (4) gives $\Lambda_1\ge l_1$ and $y\prec\Lambda$. Fix $a_i=y_i/q_i>0$ and define

$$
f(z)=\frac12\sum_i a_i z_i+\sum_{i<j}\frac{z_i z_j}{a_i a_j}.
\tag{5}
$$

Along $z+t e_i-t e_j$ its second derivative is $-2/(a_i a_j)<0$. Its minimum on the permutahedron of $\Lambda$ is therefore attained at a vertex: move along an edge direction to a lower-dimensional face and iterate. At such a vertex $z^*$, set $q_i^*=z_i^*/a_i$. Then

$$
H(X,P)\ge f(y)\ge f(z^*)
\ge F(\Lambda_1,l_2,l_3)\ge F(l_1,l_2,l_3).
$$

The last step uses coordinatewise monotonicity of (2). This proves (3). In particular the color-smallness condition in the earlier [charged leading lower bound](charged-su2-semiclassical-lower.md) is unnecessary for this classical comparison or for the quantitative result below.

## Scaled eigenstate and position moment

Put $h=k^{-1}$ and $X=k^{1/3}Y$. The scaled expression is

$$
\mathsf H_h=-\frac{h^2}{2}\Delta_Y+V_4(Y)+hV_F(Y),
\qquad \|V_F(Y)\|\le C_F|Y|.
\tag{6}
$$

The accepted confinement argument, extended before Gauss restriction in [charged-su2-semiclassical-lower.md](charged-su2-semiclassical-lower.md), gives, for an integer $m<\mu_2-M_F$,

$$
\mathsf H_h\ge-\frac{h^2}{4}\Delta_Y
+h\left(\frac{m+9}{3}-C_F\right)|Y|.
\tag{7}
$$

Choose $m=\mu_2+O(1)$ below that bound. The coefficient of $|Y|$ is uniformly positive in the regime of (1). The same note's angular Casimir estimate gives

$$
T_h\ge\frac{h^2}{2}
\bigl(\sqrt{\mathcal C_9(\mu)}-s_F\bigr)_+^2\rho^{-2},
\qquad T_h=-h^2\Delta/2,
$$

where $s_F$ is a fixed fermionic angular norm. Since $\mu_1\ge\mu_2\ge ak$, this coefficient is also bounded below uniformly. Consequently

$$
\boxed{\mathsf H_h\ge\tfrac12T_h+c_0\rho,\qquad T_h\ge c_1\rho^{-2},\qquad \rho=|Y|.}
\tag{8}
$$

All these form inequalities remain valid in every color type. When $\mu_3\ge ak$, they can alternatively be obtained directly from the exact inverse-Gram estimate of [su2-angular-remainder.md](su2-angular-remainder.md): reserve half the kinetic form, then use $(\sum q_i^{-1})(\sum_{i<j}q_iq_j)\ge3\sum q_i$ and subtract the Yukawa norm. The confinement formulation in (7) is what also covers $\mu_3=0$.

The high-angular-sector confinement argument in [charged-su2-semiclassical-lower.md](charged-su2-semiclassical-lower.md) gives a compact Friedrichs realization. Choose a normalized lowest eigenvector $u$, and choose it to be highest weight for the total Spin(9) action. Write its scaled energy as $E$. It suffices to treat $E\le C_0$, where $C_0$ is larger than the maximum of $F$ on the compact angular set in (1). Larger energies already satisfy the desired lower bound. Equation (8) gives

$$
\langle T_h\rangle+\langle\rho\rangle+\langle\rho^{-2}\rangle\le C.
\tag{9}
$$

A second position moment follows from the eigenfunction identity, rather than being assumed. Let $f_R^2=\min(\rho,R)$, with smooth approximations at zero and at $R$. Radial multiplication preserves all the angular and color types. Thus

$$
c_0\langle\rho f_R^2\rangle
\le q_h[f_Ru]
=E\langle f_R^2\rangle+\frac{h^2}{2}\langle|\nabla f_R|^2\rangle
\le C\langle\rho\rangle+Ch^2\langle\rho^{-1}\rangle.
\tag{10}
$$

The right side is bounded by (9), independently of $R$. One can first use $\sqrt{\rho+\varepsilon}$ below the upper cutoff, for which the gradient is bounded, then send $\varepsilon\downarrow0$. Monotone convergence as $R\to\infty$ proves

$$
\boxed{\langle|Y|^2\rangle+\langle|-ih\nabla_Y|^2\rangle\le C.}
\tag{11}
$$

The argument only uses a bounded-energy eigenvector; it is not a claim that every bounded-form-energy vector has a bounded second position moment.

## Positive phase-space distribution

Let $d\mathcal H_u(Y,\Pi)$ be the standard normalized Husimi probability distribution of $u$, summed over its finite Clifford components, with isotropic coherent-state variance $h/2$ in position and momentum. For a polynomial $a$,

$$
\int a\,d\mathcal H_u
=\langle\operatorname{Op}_h^W(e^{h\Delta_{Y,\Pi}/4}a)\rangle.
\tag{12}
$$

For the quartic potential in nine spatial dimensions and three colors,

$$
\Delta_YV_4=32|Y|^2,\qquad \Delta_Y^2V_4=1728.
$$

Therefore (6), (9), and (11) give the exact energy identity and its bound

$$
\begin{aligned}
\int\left(\tfrac12|\Pi|^2+V_4(Y)\right)d\mathcal H_u
&=E-h\langle V_F\rangle+\frac{27h}{4}+8h\langle|Y|^2\rangle+54h^2\\
&\le E+Ch.
\end{aligned}
\tag{13}
$$

The second moment in (11) is what makes the quartic smoothing error $O(h)$ uniformly, despite the noncompact configuration space.

## Angular mean and variance

Use the Euclidean norm $|L|^2=\sum_{i<j}L_{ij}^2$ on skew matrices. Let $J_{ij}^{\rm orb}$ denote the unscaled orbital generator and $S_{ij}$ the fixed fermionic generator, so $J_{ij}=J_{ij}^{\rm orb}+S_{ij}$. Define the canonical skew matrix $M_h$ by its Cartan entries

$$
(h\mu_1,h\mu_2,h\mu_3,0).
\tag{14}
$$

Only scalar orbital types $b_4=0$ occur on three color vectors. The finite fermion shift $|b_i-\mu_i|\le6$ from the angular-remainder note therefore gives $\mu_4\le6$.

The highest-weight choice has exact total angular mean $(\mu_1,\mu_2,\mu_3,\mu_4)$ in the Cartan and zero off it. Also

$$
\sum_{i<j}\left\|(J_{ij}-\langle J_{ij}\rangle)u\right\|^2
=\mathcal C_9(\mu)-|\mu|^2
=7\mu_1+5\mu_2+3\mu_3+\mu_4=O(k).
\tag{15}
$$

The bounded $S_{ij}$ change the scaled means by $O(h)$ and the sum of scaled square deviations by at most $O(h)$. The classical angular symbol is

$$
L(Y,\Pi)=Y\Pi^t-\Pi Y^t,
$$

whose Weyl quantization is $hJ^{\rm orb}$. Its Husimi mean equals its quantum mean because $\Delta_{Y,\Pi}L_{ij}=0$. For the square, Weyl multiplication and (12) give

$$
\int|L-M_h|^2d\mathcal H_u
=\sum_{i<j}\|(hJ_{ij}^{\rm orb}-(M_h)_{ij})u\|^2
+4h\langle|Y|^2+|-ih\nabla|^2\rangle+108h^2.
\tag{16}
$$

For example, $\Delta|L|^2=16(|Y|^2+|\Pi|^2)$; the Weyl square correction summed over the $36$ spatial planes and three colors is $54h^2$, and the second heat correction is another $54h^2$. Equations (11), (15), and (16) prove

$$
\boxed{
\int L\,d\mathcal H_u=M_h+O(h),\qquad
\int|L-M_h|^2d\mathcal H_u\le Ch.
}
\tag{17}
$$

No color generator appears in this calculation. The classical $L$ has rank at most six at every phase-space point, including every point of this positive distribution.

The polynomial identities (13) and (16) may first be proved on a smooth rapidly decreasing core. They extend to the present vector as quadratic-form identities: the energy expression needs only $\langle V_4\rangle$, the kinetic norm, and the second position moment; the angular expression needs only the orbital-generator norms and the same second moments. These quantities are finite by (9), (11), and the finite total angular type. No separate assumption that every product $Y_{ia}\partial_{Y_{jb}}u$ is square integrable is required.

## Quadratic support through rank degeneration

Let $G(L)=F(l_1(L),l_2(L),l_3(L))$ on skew matrices of rank at most six. For the compact family of matrices $M_h$ in (14), there are uniformly bounded linear functionals $\ell_{M_h}$ and a uniform constant $C$ such that

$$
G(L)\ge G(M_h)+\ell_{M_h}[L-M_h]-C|L-M_h|^2.
\tag{18}
$$

First suppose the third charge of $M_h$ is bounded away from zero. Then $G$ has a $C^2$ extension to all nearby skew matrices with uniformly bounded Hessian, and $\ell_{M_h}=DG(M_h)$.

To justify the regularity, the objective (2) is strictly convex in $\log q$ and has a positive-definite Hessian and a unique interior minimizer when all $l_i>0$. The implicit function theorem makes its minimum a smooth symmetric function of the three positive charges. In a neighborhood of $M_h$, the first three positive eigenvalues of the Hermitian matrix $iL$ remain separated from the remaining spectrum by a fixed gap. Applying the symmetric spectral-function calculus to this cluster gives a $C^2$ function even when two positive charges coincide. The corresponding second-differentiability principle and Hessian calculus are given by [Lewis and Sendov, *Twice Differentiable Spectral Functions*, Theorem 3.3](https://people.orie.cornell.edu/aslewis/publications/01-twice.pdf); the Hermitian version uses the same eigenbasis calculation. Thus this argument imposes no separation between $\mu_1,\mu_2,\mu_3$.

It remains to prove uniformity as the third charge tends to zero. Minimizing (2) explicitly over $q_3$ gives, for $a,b>0$ and $c\ge0$,

$$
F(a,b,c)=\inf_{q_1,q_2>0}
\left[\frac{a^2}{2q_1}+\frac{b^2}{2q_2}+q_1q_2
+\sqrt2c\sqrt{q_1+q_2}\right].
\tag{18a}
$$

At $c=0$ the objective is strictly convex in $(\log q_1,\log q_2)$ with a unique minimizer. Its Hessian there is a positive multiple of $\begin{psmallmatrix}2&1\\1&2\end{psmallmatrix}$. The implicit function theorem therefore gives a smooth extension of $F(a,b,c)$ to a neighborhood of $c=0$, uniformly on compact positive $(a,b)$ sets. Moreover

$$
\partial_cF(a,b,c)=\sqrt{2(q_1^*+q_2^*)}>0.
\tag{18b}
$$

Now suppose the second charge of $M_h$ is at least $a$ and the third at most $a/2$. The two largest positive charges are separated from the remaining spectral cluster. Let $P(L)$ be the smooth orthogonal spectral projector of $-L^2$ onto that remaining cluster, and put

$$
S(L)=P(L)LP(L),\qquad r(L)=|S(L)|.
$$

The norm is the skew norm used in (16). For rank-at-most-six $L$ in this neighborhood, $S(L)$ has rank at most two, so $r(L)=l_3(L)$. The function

$$
\mathcal J(L,r)=F(l_1(L),l_2(L),r)
$$

is jointly $C^2$ in $L,r\ge0$ nearby, with uniformly bounded derivatives: the two-charge spectral function is symmetric, so a tie of its two charges is harmless, and (18a) handles $r=0$. Its $r$ derivative is nonnegative.

Write $M=M_h$ and $D=L-M$. If $r(M)>0$, let $\xi=S(M)/|S(M)|$; if $r(M)=0$, let $\xi=0$. Convexity of the norm and the smoothness of $S$ give

$$
r(L)-r(M)\ge\langle\xi,DS(M)[D]\rangle-C|D|^2,
\qquad |r(L)-r(M)|\le C|D|.
\tag{18c}
$$

Taylor-expand the smooth function $\mathcal J$ in both arguments. Its nonnegative $r$ derivative allows (18c) to be substituted as a lower bound, yielding (18) locally with

$$
\ell_M[D]=\partial_L\mathcal J(M,r(M))[D]
+\partial_r\mathcal J(M,r(M))\langle\xi,DS(M)[D]\rangle.
$$

This linear functional has a uniform norm even as $r(M)\downarrow0$. Together with the positive-third-charge case it covers the entire compact angular set in (1). Thus the norm cusp at a vanishing third charge contributes a supporting linear term with a favorable sign; no inverse power of that charge enters the negative quadratic remainder.

Finally enlarge $C$ to obtain (18) for every rank-at-most-six $L$. Outside a fixed smaller neighborhood of $M$, nonnegativity of $G$ and boundedness of $G(M)$ and $\ell_M$ suffice: for $|L-M|\ge\delta$, their constant and linear terms are bounded above by a fixed multiple of $|L-M|^2$. No regularity at a distant rank degeneration is needed.

Integrating (18) and using (17) yields

$$
\int G(L)\,d\mathcal H_u
\ge F(h\mu_1,h\mu_2,h\mu_3)-Ch.
\tag{19}
$$

At every phase-space point (3) gives $H_{\rm cl}\ge G(L)$. Combine this with (13) and (19), then multiply by $k^{4/3}$ and use the homogeneity of $F$. This proves (1).

## Channel consequence

Suppose a target internal triple $v^{(k)}$ lies in a compact cone with $v_2^{(k)}/k\ge a>0$, allowing $v_3^{(k)}=0$, and admitted internal types satisfy

$$
\mu_i\ge v_i^{(k)}-A(n+1),\qquad i=1,2,3,
\tag{20}
$$

where the retained occupation $n\le\varepsilon k$ and $\varepsilon>0$ is sufficiently small. Monotonicity, local Lipschitz continuity, and degree-$4/3$ homogeneity of $F$ give

$$
\boxed{
e_2(\mu,\tau)\ge F(v^{(k)})-C(n+1)k^{1/3}.
}
\tag{21}
$$

The constants are uniform in the allowed color type. When $\mu_1/k$ is not a priori bounded, restrict attention to energies below a fixed $C_0k^{4/3}$: the existing Casimir-confinement estimate $e_2\ge c\mu_1^{2/3}k^{2/3}$ forces the required bound. Higher energies satisfy (21) directly after increasing $C_0$.

Consequently the charged occupied-channel lower estimate previously established only near a rectangle now holds throughout any fixed cone with positive second internal row. A matching actual-channel upper remainder is needed before replacing $F(v^{(k)})$ in (21) by the exact anisotropic threshold. The companion [quantitative polynomial trial](su2-anisotropic-trial-remainder.md) now supplies that upper bound for a strict positive internal ray and for a strict two-row ray with bounded third label, including both actual superspin signs through the constant parity seeds. The finite ordinary/superspin threshold relation supplies the corresponding ordinary signed upper bound. Vacuum-channel extraction and the actual exterior comparison remain separate requirements.

The argument does not cover a second internal charge tending to zero relative to $k$: confinement and the two-charge spectral cluster both use its positive lower bound. It also does not assert a two-sided asymptotic for every color representation, for which no matching upper trial has been supplied.
