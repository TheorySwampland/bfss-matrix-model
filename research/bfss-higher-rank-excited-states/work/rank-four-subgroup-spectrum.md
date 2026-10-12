# Rank-four subgroup spectrum

Date: 2026-10-12. Status: new representation and angular-form derivation, pending independent review. The unit [ENTRY.md](../ENTRY.md) was read in full. This note resolves the SO(5) stabilizer before estimating the angular operator. It gives the exact spectrum bottom on the equal-axis rank-four stratum and a finite lower bound on a neighborhood with four small Gram eigenvalues. It does not establish a uniform comparison for every Gram shape.

## Result

Let $V_\nu$ be an ordinary SO(9) representation with integral highest weight $\nu_1\ge\nu_2\ge\nu_3\ge\nu_4\ge0$. These are the representations relevant to the bosonic orbital action. Split the spatial coordinates into $A=\{1,2,3,4\}$ and $B=\{5,6,7,8,9\}$, and let $H=\operatorname{SO}(B)$. Write

$$
C_4=\sum_{i<j\in A}J_{ij}^2,\qquad
C_5=\sum_{\alpha<\beta\in B}J_{\alpha\beta}^2,
\qquad
C_9=\mathcal C_9(\nu)I,
$$

where $\mathcal C_9(\nu)=\sum_{a=1}^4\nu_a(\nu_a+9-2a)$. Put

$$
d_1=\nu_1-\nu_4,\qquad d_2=\nu_2-\nu_3,\qquad
M_\nu=d_1(d_1+2)+d_2^2,\qquad
B_\nu=\max\{2,d_1+1\}.
\tag{1}
$$

The following two statements are exact:

$$
\boxed{\max\operatorname{spec}(C_4|_{V_\nu^H})=M_\nu,}
\qquad
\boxed{C_4\le M_\nu I+B_\nu C_5\quad\hbox{on }V_\nu.}
\tag{2}
$$

On the rank-four stratum $q_1=\cdots=q_4=s>0$, $q_5=\cdots=q_9=0$, the admissible multiplicity fiber is $V_\nu^H$. Its angular operator is

$$
\mathcal A_s=\frac{C_4}{2s}+\frac{C_9-C_4}{s},
$$

so its exact lowest eigenvalue is

$$
\boxed{
\lambda_{\min}(\mathcal A_s|_{V_\nu^H})
=\frac{\mathcal C_9(\nu)-M_\nu/2}{s}
=\frac{c_\nu+\ell_\nu}{s},
}
\tag{3}
$$

with

$$
c_\nu=\frac{(\nu_1+\nu_4)^2+(\nu_2+\nu_3)^2}{2},
\qquad
\ell_\nu=6\nu_1+5\nu_2+3\nu_3+2\nu_4.
\tag{4}
$$

The kinetic energy has the additional overall factor $1/2$.

For a full-rank physical Gram fiber, suppose $q_i\le S$ for $i\in A$, $0<q_\alpha\le\epsilon$ for $5\le\alpha\le8$, and $q_9=0$. Put $u=S+\epsilon$. If

$$
\boxed{
\frac{\epsilon}{u}\le\frac1{B_\nu+2}
=\min\left\{\frac14,\frac1{\nu_1-\nu_4+3}\right\},
}
\tag{5}
$$

then the full representation, with no projection imposed, obeys

$$
\boxed{
\sum_{i<j}\frac{J_{ij}^2}{q_i+q_j}
\ge\frac{\mathcal C_9(\nu)-M_\nu/2}{u}I
=\frac{c_\nu+\ell_\nu}{u}I.
}
\tag{6}
$$

In particular, this estimate has no negative error involving $\epsilon^{-1}$. For weights of size $k$ with spread of order $k$, its admissible collapsed-direction thickness is of order $S/k$. Bounded spread permits a fixed relative thickness.

## Invariant multiplicity module

The needed Stiefel branching statement is

$$
V_\nu^{\operatorname{SO}(5)}
\simeq S_\nu(\mathbb C^4)|_{\operatorname{SO}(4)}
\tag{7}
$$

as SO(4) modules, with a possible dual depending on the convention for the right action. The dual has the same SO(4) module here. This is the harmonic-polynomial decomposition of the four-frame Stiefel manifold. [Goodman, *Multiplicity-Free Spaces and Schur-Weyl-Howe Duality*, Theorem 10.1(c) and §10.3, equation (10.5), pp. 32 and 35](https://sites.math.rutgers.edu/~goodman/pub/webnuslect.pdf) gives the decomposition of harmonics on $M_{n\times k}$ into a GL($n$) module of highest weight dual to $\nu$ and the SO($k$) module $V_\nu$, and identifies its restriction with polynomial functions on $\operatorname{SO}(k)/\operatorname{SO}(k-n)$. The stated range is $n\le l$ for $k=2l+1$, so the endpoint $n=l=4$, $k=9$ used here is included. The right SO(4) action preserves the frame Gram matrix, and Peter–Weyl identifies its multiplicity space with the left side of (7).

Use the SO(4) torus whose embedding in GL(4) is

$$
\operatorname{diag}(z_1,z_2,z_2^{-1},z_1^{-1}).
$$

The GL(4) highest vector projects to the SO(4) highest weight $(d_1,d_2)$. Positive SO(4) root operators are upper triangular in this ordering, so this vector is SO(4) highest. Consequently $M_\nu$ occurs as a Casimir eigenvalue.

To prove it is maximal, every GL(4) weight $x$ belongs to the convex hull of permutations of $\nu$. Its projected torus weight is $(x_1-x_4,x_2-x_3)$. For any SO(4) highest weight $\mu$, its Casimir can be written, after a Weyl permutation, as

$$
\mathcal C_4(\mu)=\mu_1^2+\mu_2^2+2\mu_1
=|\mu|^2+2\|\mu\|_\infty.
$$

The last expression is convex on the torus-weight plane. It therefore suffices to maximize it on the projected permutations of $\nu$. Among the three ways to pair four ordered real numbers, the sum of the two squared differences is largest for the outer pair and the remaining inner pair. For example,

$$
(a-d)^2+(b-c)^2-(a-c)^2-(b-d)^2
=2(a-b)(c-d)\ge0
$$

when $a\ge b\ge c\ge d$; the other pairing follows in the same way. The largest single difference is also $a-d$. Thus the maximum is exactly $d_1^2+d_2^2+2d_1=M_\nu$. This proves the first part of (2) and then (3).

## Transfer from a nontrivial subgroup type

Consider an SO(4)$\times$SO(5) component $V_\mu\otimes V_\tau$ in $V_\nu$, where $\tau=(\tau_1,\tau_2)$, $\tau_1\ge\tau_2\ge0$. Let

$$
W=V_{(\tau_1,\tau_2,0,0)}
$$

be the corresponding SO(9) representation. It contains $1_{\operatorname{SO}(4)}\otimes V_\tau$: realize $V_\tau$ by trace-free Young tensors supported entirely in the five-dimensional space $B$. Their traces computed in $A\oplus B$ remain zero, and SO(4) acts trivially. SO(5) representations are self-dual, so contraction of the two $V_\tau$ factors gives a nonzero $V_\mu\otimes1$ inside $V_\nu\otimes W$. At least one SO(9) constituent $V_\eta$ therefore has an SO(5)-invariant SO(4) component of type $\mu$.

For clarity, the tensor weight shift used below needs no asymptotic assumption:

$$
V_\eta\subset V_\nu\otimes W
\quad\Longrightarrow\quad
\eta-\nu\text{ is a weight of }W.
\tag{8}
$$

One proof projects an SO(9) highest vector of total weight $\eta$ onto the highest-weight line of the first factor. This projection is injective on the space of highest vectors. Indeed, take a maximal first-factor weight occurring in a nonzero highest vector. Since raising that first-factor weight cannot be canceled by a term of still higher first-factor weight, all raising operators annihilate its coefficient in the first factor. Irreducibility forces that weight to be $\nu$. Thus the projected coefficient is nonzero and lies in $W_{\eta-\nu}$.

The weight polytope of $W$ is the convex hull of signed permutations of $(\tau_1,\tau_2,0,0)$. Equation (8) consequently gives the stronger joint bound

$$
\sum_{i=1}^4|\eta_i-\nu_i|\le t,\qquad t:=\tau_1+\tau_2.
\tag{9}
$$

Put $d'_1=\eta_1-\eta_4$, $d'_2=\eta_2-\eta_3$. The first part of (2), applied to $V_\eta$, bounds $\mathcal C_4(\mu)$ by $M_\eta$. Equation (9) implies $|d'_1-d_1|+|d'_2-d_2|\le t$. Since $d_1+1\ge d_2\ge0$,

$$
\begin{aligned}
\mathcal C_4(\mu)-M_\nu
&\le M_\eta-M_\nu\\
&\le 2(d_1+1)t+t^2.
\end{aligned}
\tag{10}
$$

The SO(5) Casimir is

$$
\mathcal C_5(\tau)=\tau_1^2+\tau_2^2+3\tau_1+\tau_2.
$$

Using $t^2\le2(\tau_1^2+\tau_2^2)$ and $2t\le3\tau_1+\tau_2$, equation (10) becomes

$$
\mathcal C_4(\mu)-M_\nu
\le2(\tau_1^2+\tau_2^2)+(d_1+1)(3\tau_1+\tau_2)
\le B_\nu\mathcal C_5(\tau).
\tag{11}
$$

The two subgroup Casimirs commute and the compact restriction is a direct sum of these components. This proves the second operator inequality in (2). The use of the joint weight bound (9), rather than four separate coordinate bounds, is responsible for the dependence on $\nu_1-\nu_4$ alone.

There is also a sharper nonlinear version useful for taking a classical limit. Since $t\le\sqrt{2\mathcal C_5(\tau)}$, equation (10) gives

$$
\boxed{
C_4\le M_\nu I+2\sqrt2(d_1+1)\sqrt{C_5}+2C_5.
}
\tag{11a}
$$

## Neighborhood comparison

For the Gram bounds preceding (5), each internal $A$ denominator is at most $2u$, each cross denominator is at most $u$, and each internal $B$ denominator is at most $2\epsilon$. Positivity of every $J_{ij}^2$ gives

$$
\begin{aligned}
\mathcal A(q)
&:=\sum_{i<j}\frac{J_{ij}^2}{q_i+q_j}\\
&\ge\frac{C_4}{2u}+\frac{C_9-C_4-C_5}{u}
+\frac{C_5}{2\epsilon}\\
&\ge\frac{\mathcal C_9(\nu)-M_\nu/2}{u}I
+\left[\frac1{2\epsilon}-\frac1u-\frac{B_\nu}{2u}\right]C_5.
\end{aligned}
\tag{12}
$$

The final coefficient is nonnegative precisely under (5), proving (6). No commutation between the original anisotropic angular operator and $C_5$ is asserted or needed: the first line is compared in operator order with the commuting Casimir expression.

The orbit-gradient inequality from [angular-matching-core.md](angular-matching-core.md#actual-orbit-kinetic-form) therefore gives the actual kinetic lower bound $[\mathcal C_9(\nu)-M_\nu/2]/(2u)$ on this Gram region. One can integrate this nonnegative estimate on the full-rank fibers and pass to the closed form. There is no need to subtract a divergent Gram multiplier or impose SO(5) invariance on full-rank wavefunctions. A localization into the region still requires its own derivative-error estimate.

## Classical realization

The quadratic quantity $c_\nu/s$ in (3) has an explicit angular-momentum realization at the same rank-four coordinate. It is also the exact constrained classical minimum, as shown after the construction.

For $\alpha\ge\beta\ge0$, let $J=\begin{psmallmatrix}0&1\\-1&0\end{psmallmatrix}$ and set

$$
L_{\alpha,\beta}=
\begin{pmatrix}
(\alpha-\beta)J&\sqrt{\alpha\beta}\,I_2\\
-\sqrt{\alpha\beta}\,I_2&0
\end{pmatrix}.
\tag{13}
$$

The characteristic polynomial is

$$
\det(zI-L_{\alpha,\beta})
=z^4+(\alpha^2+\beta^2)z^2+\alpha^2\beta^2
=(z^2+\alpha^2)(z^2+\beta^2).
$$

Thus its skew singular values are $\alpha,\beta$. Use the first block with $(\alpha,\beta)=(\nu_1,\nu_4)$ on $A$ coordinates $(1,2)$ and $B$ coordinates $(5,6)$; use the second with $(\nu_2,\nu_3)$ on $(3,4)$ and $(7,8)$, and set coordinate $9$ to zero. The resulting $L$ lies in the coadjoint orbit with skew singular values $\nu$, has $L_{BB}=0$, and obeys

$$
\sum_{i<j\in A}L_{ij}^2=d_1^2+d_2^2.
$$

At $q_A=s$, $q_B=0$, its angular cost is consequently

$$
\sum_{i<j\,;\,q_i+q_j>0}\frac{L_{ij}^2}{q_i+q_j}
=\frac{|\nu|^2-(d_1^2+d_2^2)/2}{s}
=\frac{c_\nu}{s}.
\tag{14}
$$

If $x_1,\ldots,x_4$ are orthogonal color rows of squared norm $s$ and the remaining rows vanish, set

$$
p_i=-\sum_{j\,;\,q_i+q_j>0}\frac{L_{ij}}{q_i+q_j}x_j.
$$

Then $x_i\cdot p_j-x_j\cdot p_i=L_{ij}$ and $\sum_i|p_i|^2=c_\nu/s$. Hence the established same-coordinate classical radius inequality applies directly to this realization. The positive linear correction $\ell_\nu/s$ in the quantum angular bound is retained rather than discarded by the subgroup argument.

## Classical minimum

For any nonnegative ordered real tuple $\Lambda$, let $\mathcal O_\Lambda$ be the real skew coadjoint orbit with those skew singular values. Then

$$
\boxed{
\max_{L\in\mathcal O_\Lambda\,;\,L_{BB}=0}
\sum_{i<j\in A}L_{ij}^2
=(\Lambda_1-\Lambda_4)^2+(\Lambda_2-\Lambda_3)^2.
}
\tag{15}
$$

Only the upper bound remains, because (13) attains the right side. A short coherent-vector limit proves it from (11a), using exact first moments and the total Casimir variance rather than any trace-weight angular approximation.

Fix $L\in\mathcal O_\Lambda$ with $L_{BB}=0$ and a rotation $g$ carrying the Cartan skew matrix for $\Lambda$ to $L$. For each positive integer $k$, choose the integral dominant tuple $\nu^{(k)}_i=\lfloor k\Lambda_i\rfloor$ and rotate its unit highest vector by $g$. Its generator expectation matrix $L^{(k)}$ satisfies

$$
L^{(k)}=kL+O(1),\qquad
\sum_{i<j}\operatorname{Var}J_{ij}
=\mathcal C_9(\nu^{(k)})-|\nu^{(k)}|^2=O(k).
\tag{16}
$$

The constants may depend on the fixed $\Lambda,L$, which is sufficient for the limit. Since $L_{BB}=0$, the $B$-block first moments are $O(1)$, and hence $\langle C_5\rangle=O(k)$. Positivity of the variances also gives

$$
\langle C_4\rangle
\ge\sum_{i<j\in A}(L^{(k)}_{ij})^2
=k^2\sum_{i<j\in A}L_{ij}^2+O(k).
$$

Apply (11a), and use $\langle\sqrt{C_5}\rangle\le\sqrt{\langle C_5\rangle}$. Its right side is

$$
k^2\bigl[(\Lambda_1-\Lambda_4)^2+(\Lambda_2-\Lambda_3)^2\bigr]
+O(k^{3/2}).
$$

Division by $k^2$ and passage to the limit prove (15), including Weyl walls and zero charges. Therefore the actual constrained classical minimum at the equal-axis rank-four coordinate is

$$
\boxed{
\min_{L\in\mathcal O_\Lambda\,;\,L_{BB}=0}
\sum_{i<j\,;\,q_i+q_j>0}\frac{L_{ij}^2}{q_i+q_j}
=\frac{(\Lambda_1+\Lambda_4)^2+(\Lambda_2+\Lambda_3)^2}{2s}.
}
\tag{17}
$$

For integral charges, equation (3) is thus this exact classical minimum plus the positive correction $\ell_\nu/s$. The limit argument establishes the classical formula; it is not used to replace the finite-dimensional neighborhood estimate (12).
