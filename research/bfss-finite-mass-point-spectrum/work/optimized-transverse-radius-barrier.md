# Optimized transverse radius barrier

## Result

The transverse product barrier remains valid when the longitudinal spatial axis is chosen separately at every matrix configuration. It applies to the whole actual low spectral subspace, without a rotation-singlet restriction, an eigenvector premise or an outer-radius moment.

Write a configuration as a real $9\times d$ matrix in an orthonormal color basis, where $d=N^2-1$, and put

$$
G_{ij}=\operatorname{Tr}X_iX_j,
\qquad r^2=\operatorname{Tr}G,
\qquad
\rho_*^2=r^2-\lambda_{\max}(G),
\qquad F_* =\rho_*^2r.
\tag{1}
$$

Thus $\rho_*$ is the smallest transverse trace radius over all choices of longitudinal spatial axis. It is also the Frobenius distance from $X$ to the cone of matrices of rank at most one. Both $\rho_*$ and $F_*$ are invariant under gauge transformations and spatial rotations.

Let

$$
\kappa_N=4\sqrt{2Nd},
\qquad \mathfrak s_N=\sqrt d\,N^{-1/6},
\qquad T_{*,N}=\sqrt2\,\mathfrak s_N^3.
\tag{2}
$$

For the actual physical projection $\Pi_{N,E_N}=\mathbf1_{[0,E_N]}(H_N)$, assume $E_N=o(N^{7/3})$. Then, for every fixed $a\in(0,1)$, there are $c_a>0$ and $N_a$ such that

$$
\boxed{
\|\mathbf1_{\{F_*\le aT_{*,N}\}}\Pi_{N,E_N}\|^2
\le e^{-c_aN^2}
\qquad(N\ge N_a).
}
\tag{3}
$$

For every fixed $s>0$,

$$
\boxed{
\limsup_{N\to\infty}
T_{*,N}^{s}\|F_*^{-s/2}\Pi_{N,E_N}\|^2\le1.
}
\tag{4}
$$

In particular, in the mass window $E_N=b/(2N)$,

$$
\limsup_{N\to\infty}
N^{5s/2}\|F_*^{-s/2}\Pi_{N,b/(2N)}\|^2
\le2^{-s/2}.
\tag{5}
$$

The leading scale and constant coincide with the eight-dimensional fixed-axis result in [Transverse radius barrier](transverse-radius-barrier.md). The first proof uses a global Hardy inequality for a smooth approximation to the distance from the rank-one cone. The subsequent [determinant extension](#determinant-extension) proves a stronger finite-rank statement for every optimized spatial projection dimension: if $\rho_{*,m}^2$ is the sum of the $m$ smallest Gram eigenvalues, its product $\rho_{*,m}^2r$ has threshold

$$
T_{N,m}^{\det}
=\frac{m^2(d-10)^2}{8\kappa_N}
=\frac{m^2}{32\sqrt2}
\left(1-\frac{10}{d}\right)^2\mathfrak s_N^3,
\qquad 1\le m\le9,\quad N\ge4.
$$

Both constructions avoid choosing a spatial eigenvector or differentiating individual eigenvalues. The determinant estimate follows from a single harmonic-mean Gram radius and includes the smallest singular value. This note records a continuation of the twenty-fifth batch.

## Smooth transverse defect

For an integer $p\ge2$, define

$$
L_p(G)=(\operatorname{Tr}G^p)^{1/p},
\qquad q_p(X)=r^2-L_p(G),
\qquad \rho_p=\sqrt{q_p},
\qquad F_p=q_pr.
\tag{6}
$$

The elementary comparison of the largest eigenvalue, the $p$-norm and the sum of nonnegative eigenvalues gives

$$
0\le q_p\le\rho_*^2\le r^2,
\qquad F_p\le F_*.
\tag{7}
$$

The zero set of $q_p$ is precisely the rank-at-most-one cone. The function $L_p(XX^T)$, and hence $q_p$, is smooth away from $X=0$, including at every nonzero Gram-eigenvalue collision. Homogeneity of degree two and boundedness of the Hessian on the unit sphere show that $q_p$ extends to a globally $C^{1,1}$ function, with no distributional Laplacian mass at the origin.

Let $\lambda_i\ge0$ be the nine eigenvalues of $G$, with zero eigenvalues included, and set $t_i=(\lambda_i/L_p)^{p-1}$ when $r>0$. Since $0\le t_i\le1$ and $\sum_i\lambda_it_i=L_p$, direct differentiation gives

$$
\begin{aligned}
|\nabla q_p|^2
&=4\sum_{i=1}^9\lambda_i(1-t_i)^2\\
&\le4\sum_{i=1}^9\lambda_i(1-t_i)
=4q_p.
\end{aligned}
\tag{8}
$$

Consequently $\rho_p$ is globally $1$-Lipschitz. In particular, almost everywhere,

$$
|\nabla\rho_p|\le1,
\qquad
|\nabla F_p|\le3\rho_pr,
\qquad
\rho_p|\nabla F_p|\le3F_p.
\tag{9}
$$

These constants are independent of $p$, $d$ and the total longitudinal radius.

## Laplacian estimate

An explicit dimension-uniform remainder suffices for the Hardy inequality. Put

$$
c_p=9^{1/p},
\qquad
\alpha_{d,p}=d(9-c_p)-10(p-1)c_p.
\tag{10}
$$

Then the distributional inequality

$$
\boxed{\Delta q_p\ge2\alpha_{d,p}}
\tag{11}
$$

holds globally.

Here is a polynomial derivation that does not differentiate individual eigenvalues. Write $S_p=\operatorname{Tr}G^p$. Differentiating $G=XX^T$ in its $9d$ real coordinates gives

$$
\begin{aligned}
\Delta S_p
={}&2p[d+(p-1)]\operatorname{Tr}G^{p-1}\\
&+2p\sum_{j=0}^{p-2}
(\operatorname{Tr}G^j)(\operatorname{Tr}G^{p-1-j}).
\end{aligned}
\tag{12}
$$

The second derivative of the scalar map $S\mapsto S^{1/p}$ is nonpositive. Therefore

$$
\begin{aligned}
\Delta L_p
\le{}&2[d+(p-1)]L_p^{1-p}\operatorname{Tr}G^{p-1}\\
&+2L_p^{1-p}\sum_{j=0}^{p-2}
(\operatorname{Tr}G^j)(\operatorname{Tr}G^{p-1-j}).
\end{aligned}
\tag{13}
$$

Normalize $x_i=\lambda_i/L_p$, so $\sum_i x_i^p=1$. For $0\le j\le p$, the finite-dimensional power-mean bound is $\sum_i x_i^j\le9^{1-j/p}$, with $\operatorname{Tr}G^0=9$ at $j=0$. It follows that the first trace quotient in (13) is at most $c_p$, and each product quotient is at most $9c_p$. Hence

$$
\Delta L_p\le2dc_p+20(p-1)c_p.
\tag{14}
$$

Subtracting this from $\Delta r^2=18d$ proves (11) away from the origin; the $C^{1,1}$ extension proves it distributionally everywhere. The remainder is explicit and independent of the number of color coordinates.

## Global Hardy inequality

Suppose $\alpha_{d,p}>2$, and set

$$
h_{d,p}=\frac{(\alpha_{d,p}-2)^2}{8}.
\tag{15}
$$

For any smooth compactly supported vector-valued function $v$, including every compact physical core vector,

$$
\boxed{
\frac12\|\nabla v\|^2
\ge h_{d,p}\|q_p^{-1/2}v\|^2
\ge h_{d,p}\|\rho_*^{-1}v\|^2.
}
\tag{16}
$$

The regularization is useful because $q_p$ vanishes on a noncompact cone. For $\varepsilon>0$ and a scalar $c>0$, take the real vector field

$$
Z_\varepsilon=c\frac{\nabla q_p}{q_p+\varepsilon}.
\tag{17}
$$

Equations (8) and (11) imply

$$
\begin{aligned}
\operatorname{div}Z_\varepsilon-|Z_\varepsilon|^2
&=\frac{c\Delta q_p}{q_p+\varepsilon}
-\frac{c(1+c)|\nabla q_p|^2}{(q_p+\varepsilon)^2}\\
&\ge\frac{2c(\alpha_{d,p}-2)-4c^2}{q_p+\varepsilon}.
\end{aligned}
\tag{18}
$$

Square completion, $\|\nabla v+Z_\varepsilon v\|^2\ge0$, now gives (16) with $q_p+\varepsilon$ in place of $q_p$ after choosing $c=(\alpha_{d,p}-2)/4$. Monotone convergence as $\varepsilon\downarrow0$ proves the stated inequality. There is no boundary term from the rank-one cone or from an eigenvalue collision. The comparison in (7) gives the last inequality in (16).

This is an inequality in the full matrix coordinate space with arbitrary fermion values. Gauge invariance of the multipliers permits its use on the physical form core, and no invariance of $v$ under spatial rotations was used.

## Actual spectral multiplier

Use the canonical physical form and the accepted Yukawa estimate

$$
H_N=-\tfrac12\Delta+V+F_{\rm Y},
\qquad V\ge0,
\qquad \|F_{\rm Y}(X)\|\le\kappa_Nr.
\tag{19}
$$

Fix $p$ with $\alpha_{d,p}>2$. Let $0\le\chi\le1$ be a Lipschitz scalar cutoff supported on $F_p\le T$, with $F_p\chi'(F_p)$ bounded, and put $f=\rho_p\chi(F_p)$. Since $\rho_p^3\le F_p$, equations (7) and (9) show that $f$ and its gradient are bounded. It is therefore a bounded multiplier of the physical charge form domain. Equations (16) and (19), first on the physical core and then by form approximation, give

$$
q_H[f\psi]\ge(h_{d,p}-\kappa_NT)\|\chi(F_p)\psi\|^2.
\tag{20}
$$

No unweighted global kinetic integral is assumed in this extension. The bounded multiplier converges in the charge form norm under core approximation, which is enough to pass this combined lower bound.

For $\psi\in\operatorname{Ran}\Pi_{N,E}$, scalar IMS gives

$$
q_H[f\psi]
=\operatorname{Re}\langle f^2\psi,H_N\psi\rangle
+\tfrac12\||\nabla f|\psi\|^2.
\tag{21}
$$

Let $M_\chi=\|\chi(F_p)\Pi_{N,E}\|$. Because $H_N$ preserves this spectral subspace,

$$
|\langle f^2\psi,H_N\psi\rangle|
\le ET^{2/3}M_\chi^2\|\psi\|^2.
\tag{22}
$$

This uses $\rho_p\le T^{1/3}$ on the cutoff support and $\|\chi H_N\psi\|\le M_\chi E\|\psi\|$. It does not replace the spectral equation by a false local pointwise bound.

Set $T_{N,p}=h_{d,p}/\kappa_N$ and $A_p(t)=\|\mathbf1_{\{F_p\le t\}}\Pi_{N,E}\|$. The iteration in [Transverse radius barrier](transverse-radius-barrier.md#spectral-norm-absorption) now applies using only (9), (20)--(22). Explicitly, fix $0<a<b<1$, put $\lambda=b/a$, subdivide $[t,\lambda t]$ into $J$ equal intervals, and use nested cutoffs. Their multiplier gradients are bounded by $C_{a,b}J$, independently of $p$ and $N$. Provided

$$
\frac{ET_{N,p}^{2/3}}{h_{d,p}}\longrightarrow0,
\tag{23}
$$

one can choose $J\asymp\sqrt{h_{d,p}}$ so that, for all $0<t\le aT_{N,p}$,

$$
A_p(t)^2\le4^{-J}A_p(\lambda t)^2.
\tag{24}
$$

In particular $A_p(aT_{N,p})^2\le4^{-J}$. Repetition towards the origin gives $A_p(t)^2\le[t/(aT_{N,p})]^{\beta_N}$, with $\beta_N=J\log4/\log\lambda$. Layer-cake integration then gives, for $0<s<\beta_N$,

$$
\|F_p^{-s/2}\Pi_{N,E}\|^2
\le(aT_{N,p})^{-s}
\left(1+\frac{s}{\beta_N-s}\right).
\tag{25}
$$

This proves the singular multiplier domain as part of the estimate. Finally, (7) implies

$$
\|\mathbf1_{\{F_*\le t\}}\Pi_{N,E}\|
\le A_p(t),
\qquad
\|F_*^{-s/2}\Pi_{N,E}\|
\le\|F_p^{-s/2}\Pi_{N,E}\|.
\tag{26}
$$

All statements apply to the whole spectral range and to all its rotation types and parities.

## Leading constant

For fixed $p$, the Hardy coefficient satisfies

$$
\frac{h_{d,p}}{d^2}\longrightarrow\frac{(9-9^{1/p})^2}{8}.
\tag{27}
$$

Letting $p\to\infty$ after the large-rank limit therefore approaches the coefficient $8$. An explicit single sequence also works because every multiplier gradient bound above is uniform in $p$. For example, take $p_N=\max(2,\lfloor\sqrt d\rfloor)$. Then $\alpha_{d,p_N}>2$ for sufficiently large $N$, and

$$
\begin{aligned}
\alpha_{d,p_N}-2
&=8d-(\log9+10)\sqrt d+O(1),\\
h_{d,p_N}
&=8d^2\left[1-\frac{\log9+10}{4\sqrt d}+O(d^{-1})\right],\\
T_{N,p_N}
&=T_{*,N}\,[1-O(N^{-1})].
\end{aligned}
\tag{28}
$$

The energy condition (23) is consequently satisfied by every $E_N=o(N^{7/3})$, and $\sqrt{h_{d,p_N}}\asymp N^2$. For any fixed $a<1$, choose $a<a'<b<1$. For sufficiently large $N$, $aT_{*,N}\le a'T_{N,p_N}$, so (24) and (26) prove (3). Equations (25)--(26), followed by $N\to\infty$ and then $a\uparrow1$, prove (4). Equation (5) follows from $\mathfrak s_N^3\sim N^{5/2}$.

## Determinant extension

A different global Hardy field controls the complete inverse Gram trace and improves the preceding finite-rank correction. Assume $d>10$, which holds for $N\ge4$. For $\varepsilon>0$, write

$$
R_\varepsilon=(G+\varepsilon I_9)^{-1},
\qquad \ell_\varepsilon(X)=\log\det(G+\varepsilon I_9).
\tag{29}
$$

Direct matrix differentiation gives the identities

$$
\begin{aligned}
\nabla\ell_\varepsilon&=2R_\varepsilon X,\\
|\nabla\ell_\varepsilon|^2
&=4\operatorname{Tr}(GR_\varepsilon^2)
\le4\operatorname{Tr}R_\varepsilon,\\
\Delta\ell_\varepsilon
&=2(d-10)\operatorname{Tr}R_\varepsilon
+2\varepsilon\left[
(\operatorname{Tr}R_\varepsilon)^2+
\operatorname{Tr}R_\varepsilon^2\right].
\end{aligned}
\tag{30}
$$

For completeness, the divergence before simplification is
$2d\operatorname{Tr}R_\varepsilon-2(\operatorname{Tr}R_\varepsilon)\operatorname{Tr}(GR_\varepsilon)-2\operatorname{Tr}(GR_\varepsilon^2)$.
Using $GR_\varepsilon=I_9-\varepsilon R_\varepsilon$ yields the last line of (30).

Choose $Z_\varepsilon=(d-10)\nabla\ell_\varepsilon/4$ in the square-completion identity. Since $d-10>0$, the last term in (30) is nonnegative, and for every smooth compactly supported vector-valued $v$,

$$
\frac12\|\nabla v\|^2
\ge\frac{(d-10)^2}{8}
\int\operatorname{Tr}R_\varepsilon\,|v|^2.
\tag{31}
$$

The regularized field is smooth on the entire coordinate space. Monotone convergence as $\varepsilon\downarrow0$ therefore proves the global inverse-Gram Hardy inequality

$$
\boxed{
\frac12\|\nabla v\|^2
\ge h_d^{\det}\int\operatorname{Tr}(G^{-1})|v|^2,
\qquad h_d^{\det}=\frac{(d-10)^2}{8}.
}
\tag{32}
$$

The inverse trace is interpreted by this monotone limit at deficient rank. For $d>10$ the deficient-rank set has Lebesgue measure zero, and the inequality establishes the needed local integrability for its left-hand domain. No boundary is introduced at that set.

On the full-rank set define the harmonic-mean Gram defect and its product by

$$
q_{\det}=(\operatorname{Tr}G^{-1})^{-1},
\qquad \rho_{\det}=\sqrt{q_{\det}},
\qquad F_{\det}=q_{\det}r,
\qquad T_N^{\det}=\frac{h_d^{\det}}{\kappa_N}.
\tag{33}
$$

Set $q_{\det}=0$ at deficient rank. This is a continuous extension because $q_{\det}\le\lambda_{\min}(G)$. Matrix differentiation on the full-rank set gives

$$
\nabla q_{\det}=2q_{\det}^2G^{-2}X,
\qquad
|\nabla q_{\det}|^2
=4q_{\det}^4\operatorname{Tr}G^{-3}
\le4q_{\det}.
\tag{34}
$$

The last inequality is $\sum a_i^3\le(\sum a_i)^3$ for $a_i=\lambda_i^{-1}$. Thus $\rho_{\det}$ is globally $1$-Lipschitz. One can verify the extension along any straight segment: its Gram determinant is either identically zero on the segment, or has only finitely many zeros; on each intervening interval the gradient bound applies, and continuity joins the intervals. Also $\rho_{\det}\le r$. It follows that $\rho_{\det}|\nabla F_{\det}|\le3F_{\det}$ almost everywhere.

Consequently the entire argument (20)--(25) applies with $q_p$, $F_p$ and $h_{d,p}$ replaced by $q_{\det}$, $F_{\det}$ and $h_d^{\det}$. In particular, for $E_N=o(N^{7/3})$, every fixed $a\in(0,1)$ and $s>0$ satisfy

$$
\boxed{\begin{aligned}
\|\mathbf1_{\{F_{\det}\le aT_N^{\det}\}}\Pi_{N,E_N}\|^2
&\le e^{-c_aN^2}\quad\text{for sufficiently large }N,\\
\limsup_{N\to\infty}(T_N^{\det})^s
\|F_{\det}^{-s/2}\Pi_{N,E_N}\|^2
&\le1.
\end{aligned}}
\tag{35}
$$

This is a theorem for the whole actual spectral subspace. The multiplier is gauge and rotation invariant, but the vector being estimated need not be a rotation singlet. As before, bounded charge-form multipliers justify the passage from the physical core without an outer moment or an eigenvector assumption.

## Every optimized projection dimension

Order the Gram eigenvalues increasingly, $0\le\lambda_1\le\cdots\le\lambda_9$, and define

$$
\rho_{*,m}^2=\sum_{i=1}^m\lambda_i
=\min_{\substack{P^2=P=P^T\\\operatorname{rank}P=m}}\|PX\|_{\rm F}^2,
\qquad F_{*,m}=\rho_{*,m}^2r,
\qquad 1\le m\le9.
\tag{36}
$$

Each radius is $1$-Lipschitz, since it is the infimum of functions $X\mapsto\|PX\|_{\rm F}$ with the same Lipschitz constant one. In particular $\rho_{*,1}$ is the smallest singular value of $X$, $\rho_{*,8}=\rho_*$ from (1), and $\rho_{*,9}=r$.

On the full-rank set, Cauchy's inequality gives

$$
\operatorname{Tr}G^{-1}
\ge\sum_{i=1}^m\lambda_i^{-1}
\ge\frac{m^2}{\rho_{*,m}^2}.
\tag{37}
$$

Thus (32) also gives a direct optimized Hardy coefficient $m^2h_d^{\det}$. Equivalently, $q_{\det}\le\rho_{*,m}^2/m^2$ and $F_{*,m}\ge m^2F_{\det}$. Applying this comparison to (35) proves, with the explicit threshold

$$
T_{N,m}^{\det}=m^2T_N^{\det}
=\frac{m^2}{32\sqrt2}
\left(1-\frac{10}{d}\right)^2\mathfrak s_N^3,
\tag{38}
$$

the entire family of bounds

$$
\boxed{\begin{aligned}
\|\mathbf1_{\{F_{*,m}\le aT_{N,m}^{\det}\}}\Pi_{N,E_N}\|^2
&\le e^{-c_aN^2},\\
\limsup_{N\to\infty}(T_{N,m}^{\det})^s
\|F_{*,m}^{-s/2}\Pi_{N,E_N}\|^2
&\le1.
\end{aligned}}
\tag{39}
$$

The first inequality holds for sufficiently large $N$; all dimensions $1\le m\le9$ follow from the same master estimate. For $m=8$, the threshold is $\sqrt2\,\mathfrak s_N^3(1-10/d)^2$, whose relative error is $O(N^{-2})$. This improves the finite-rank correction in (28) while preserving (3)--(5). For $m=1$ it controls $\lambda_{\min}(G)r$ without choosing or covering spatial axes. For $m=9$ it recovers the sharp leading radial constant, though the ordinary radial Hardy inequality gives a better finite-rank radial coefficient.

The master estimate also records more shape information than any one projection dimension. On the full-rank set, write $f_i=\lambda_i/r^2$, so $\sum_i f_i=1$. Then

$$
F_{\det}=\frac{r^3}{\sum_{i=1}^9f_i^{-1}},
\qquad \sum_{i=1}^9f_i^{-1}\ge81.
\tag{40}
$$

Thus (35) exponentially suppresses the entire observation region $r^3\le aT_N^{\det}\sum_i f_i^{-1}$. This is a spectral concentration bound, not a pointwise support restriction. It quantifies the extra total radius required when the normalized Gram shape approaches deficient rank.

## Scope

The optimized radius treats a long matrix configuration with any configuration-dependent spatial subspace, in every projection dimension. It removes the need for a fixed-axis choice or a covering argument whose resolution depends on the uncontrolled total radius. In particular, a scalar observation supported on $\rho_{*,m}^2\le L^2$ and $r\le R$ is exponentially suppressed on the whole low spectral range whenever $L^2R\le aT_{N,m}^{\det}$.

The result constrains the simultaneous transverse width and longitudinal size of actual spectral packets. It remains compatible with packets whose transverse width decreases while their longitudinal size increases. It neither separates atoms from the continuum nor excludes positive point spectrum, and supplies no upper outer-radius moment or $O(N^{-1})$ selected-ground profile estimate.
