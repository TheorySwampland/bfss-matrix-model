# SU(2) classical minimum

Date: 2026-10-12. This note proves the exact classical SU(2) minimum at fixed spatial angular-momentum two-form spectrum, then determines the classical SU(2)+1 breakup infimum. The argument uses the bosonic Hamiltonian and classical Gauss constraint in the normalization of [the problem](../input/69-bfss-higher-rank-excited-states.md). It establishes no quantum eigenvalue or quantum threshold asymptotic. The derivation is new work in this unit and has not been independently reviewed.

## Convention

Choose Hermitian SU(2) generators $T_a=\sigma_a/\sqrt2$, so $\operatorname{Tr}(T_aT_b)=\delta_{ab}$ and $[T_a,T_b]=i\sqrt2\epsilon_{abc}T_c$. Write the nine spatial matrices and their momenta as coefficient matrices $X,P\in\mathbb R^{9\times3}$. Their columns are $x_a,p_a\in\mathbb R^9$. Set

$$
Q=X^TX,\qquad S=X^TP,\qquad L=XP^T-PX^T.
$$

The classical Gauss constraint is exactly $S=S^T$. The Hamiltonian is

$$
H(X,P)=\frac12\operatorname{Tr}(P^TP)
+\frac12\bigl[(\operatorname{Tr}Q)^2-\operatorname{Tr}(Q^2)\bigr].
$$

For $Q$ with eigenvalues $q_1,q_2,q_3$, its potential is $\sum_{i<j}q_iq_j$. The skew matrix $L$ has rank at most six. Denote its nonnegative skew singular values by $l_1\ge l_2\ge l_3\ge0$: the ordinary singular-value list is $(l_1,l_1,l_2,l_2,l_3,l_3,0,0,0)$. A simultaneous spatial rotation changes the orientation of $L$ without changing energy or Gauss law, so fixing this list is equivalent to fixing any chosen representative of its SO(9) orbit.

## Kinetic bound

**Proposition.** Suppose $Q$ is positive definite, with $q_1\ge q_2\ge q_3>0$, and Gauss law holds. Then

$$
\operatorname{Tr}(P^TP)\ge\sum_{i=1}^3\frac{l_i^2}{q_i}.
$$

**Proof.** Apply a simultaneous orthogonal change of color basis to diagonalize $Q$ in the displayed order. Such a change preserves the constraint, energy, and $L$; its determinant can be chosen positive. The columns $x_i$ are now mutually orthogonal, with $\|x_i\|^2=q_i$. Define

$$
L_i=x_ip_i^T-p_ix_i^T,\qquad L=\sum_{i=1}^3L_i.
$$

Each $L_i$ has rank at most two. Consequently $A_k=\sum_{i<k}L_i$ has rank at most $2(k-1)$. The Frobenius best-rank-approximation inequality gives

$$
\sum_{j=k}^3l_j^2
\le\frac12\|L-A_k\|_F^2
=\frac12\left\|\sum_{i=k}^3L_i\right\|_F^2.
$$

For completeness, the inequality follows directly by taking an orthogonal projector $\Pi$ onto a $(9-2(k-1))$-dimensional subspace of $\ker A_k$. Then $\|L-A_k\|_F^2\ge\|(L-A_k)\Pi\|_F^2=\|L\Pi\|_F^2$. Minimizing the last expression over projectors of that rank gives the sum of the smallest $9-2(k-1)$ squared singular values of $L$, namely $2\sum_{j=k}^3l_j^2$. The factor two is essential because every skew singular value occurs twice.

Let $I_k=\{k,\ldots,3\}$. Expanding the residual norm gives

$$
\begin{aligned}
\frac12\left\|\sum_{i\in I_k}L_i\right\|_F^2
&=\sum_{i,j\in I_k}\bigl[(x_i\cdot x_j)(p_i\cdot p_j)
 -(x_i\cdot p_j)(p_i\cdot x_j)\bigr]\\
&=\sum_{i=k}^3q_i\|p_i\|^2
 -\|S_{I_k,I_k}\|_F^2.
\end{aligned}
$$

The last equality uses both orthogonality of the $x_i$ and symmetry of $S$. Gauss law is therefore a substantive hypothesis, not an optional restriction.

Set

$$
\alpha_1=q_1^{-1},\qquad
\alpha_k=q_k^{-1}-q_{k-1}^{-1}\ge0\quad(k=2,3).
$$

Multiply the $k$th tail inequality by $\alpha_k$ and sum. Since $\sum_{k\le i}\alpha_k=q_i^{-1}$, both sides telescope, yielding the stronger statement

$$
\operatorname{Tr}(P^TP)-\sum_{i=1}^3\frac{l_i^2}{q_i}
\ge\sum_{k=1}^3\alpha_k\|S_{I_k,I_k}\|_F^2
\ge\frac{\|S\|_F^2}{q_1}\ge0.
$$

This proves the proposition. In particular equality requires $X^TP=0$.

The bound is attained: choose six orthonormal spatial vectors $e_i,f_i$ and put

$$
x_i=\sqrt{q_i}\,e_i,\qquad
p_i=\frac{l_i}{\sqrt{q_i}}f_i.
$$

Then $S=0$ and $L=\sum_i l_i(e_if_i^T-f_ie_i^T)$. Nine spatial dimensions provide sufficient room for this construction.

If $Q$ has rank $r<3$, apply the same argument to its active columns. A zero coordinate column contributes nothing to $L$ or the potential; its momentum may be dropped, lowering kinetic energy and preserving Gauss law. Thus $l_i=0$ for $i>r$, and the proposition extends to rank-deficient configurations with the natural boundary convention.

## Minimum

**Theorem.** The exact classical energy infimum over all gauge-constrained SU(2) configurations with skew singular values $a\ge b\ge c\ge0$ is

$$
F(a,b,c)=\inf_{q_i>0}
\left[\frac{a^2}{2q_1}+\frac{b^2}{2q_2}+\frac{c^2}{2q_3}
+q_1q_2+q_1q_3+q_2q_3\right].
$$

The formula is understood by boundary limits when weights vanish. The kinetic proposition gives the lower bound for arbitrary configurations, and the paired orthogonal construction gives the matching upper bound. Sorting the $q_i$ in the same order as the $l_i$ can only decrease the kinetic term, while leaving the potential unchanged, so the unrestricted displayed minimization has the same value as its ordered version.

For three positive weights the minimum is attained uniquely in the $q_i$. Indeed, with $t_i=\log q_i$, the objective becomes

$$
\frac12\sum_i l_i^2e^{-t_i}+\sum_{i<j}e^{t_i+t_j},
$$

which is strictly convex. Its sublevel sets are compact: the kinetic terms bound every $t_i$ below, and the pair terms then bound every $t_i$ above. The stationary equations and the scaling identity are

$$
l_i^2=2q_i^2\sum_{j\ne i}q_j,
\qquad T=2V,
\qquad F=3V=3\sum_{i<j}q_iq_j.
$$

Moreover $q_i>q_j$ if and only if $l_i>l_j$, since

$$
l_i^2-l_j^2
=2(q_i-q_j)\bigl[q_iq_j+q_k(q_i+q_j)\bigr]
\quad(\{i,j,k\}=\{1,2,3\}).
$$

## Dependence

The function $F$ is symmetric, continuous on the nonnegative octant, homogeneous of degree $4/3$, and coordinatewise nondecreasing. Monotonicity follows directly from the objective. At positive weights the envelope formula gives

$$
\frac{\partial F}{\partial l_i}
=\frac{l_i}{q_i}
=\sqrt{2\sum_{j\ne i}q_j}.
$$

Thus the derivative order is opposite to the weight order. In particular

$$
(l_i-l_j)\left(\frac{\partial F}{\partial l_i}
-\frac{\partial F}{\partial l_j}\right)\le0,
$$

so $F$ is Schur-concave in the ordinary angular weights: at fixed sum, making their distribution more unequal lowers or preserves $F$. The statement extends to the boundary by continuity. This is distinct from ordinary joint concavity; the latter would conflict with its degree-$4/3$ homogeneity.

Two concavity statements do hold. First, $F$ is jointly concave as a function of $(a^2,b^2,c^2)$, being an infimum of affine functions of those variables. Second, eliminating $q_i$ exactly gives

$$
F(l_i,l_j,l_k)=\inf_{q_j,q_k>0}
\left[l_i\sqrt{2(q_j+q_k)}
+\frac{l_j^2}{2q_j}+\frac{l_k^2}{2q_k}+q_jq_k\right].
$$

It is therefore separately concave in each nonnegative angular weight, as an infimum of affine functions of that weight.

## Boundary

For $a,b>0$, setting $c=0$ permits $q_3=0$ and gives

$$
q_1=\frac{a^{4/3}}{2^{1/3}b^{2/3}},\qquad
q_2=\frac{b^{4/3}}{2^{1/3}a^{2/3}},\qquad
F(a,b,0)=3\left(\frac{ab}{2}\right)^{2/3}.
$$

This is an attained minimum among rank-deficient configurations. By contrast $F(a,0,0)=0$ for $a>0$, but no finite configuration attains it: zero energy forces $P=0$, hence $L=0$. The infimum is approached by taking the single nonzero coordinate radius to infinity. Also $F(0,0,0)=0$ is attained, and

$$
F(l,l,l)=\frac9{2^{4/3}}l^{4/3}.
$$

For fixed $a,b>0$, the exact elimination formula and the nondegenerate two-variable minimum at $c=0$ give the one-sided expansion

$$
F(a,b,c)
=3\left(\frac{ab}{2}\right)^{2/3}
+\frac{2^{1/3}\sqrt{a^2+b^2}}{(ab)^{1/3}}c+O(c^2)
\qquad(c\downarrow0).
$$

To obtain the coefficient, differentiate the reduced objective with respect to $c$ at its $c=0$ minimizer: it is $\sqrt{2(q_1+q_2)}$. The Hessian of the reduced $c=0$ objective there is

$$
\begin{pmatrix}2q_2/q_1&1\\1&2q_1/q_2\end{pmatrix},
$$

which is positive definite with determinant three, justifying the local expansion.

## Anisotropic limit

Let $a>0$ and $B=b+c>0$. Dropping the nonnegative term $q_2q_3$, then minimizing $q_2,q_3$, leaves

$$
\inf_{q_1>0}\left[\frac{a^2}{2q_1}+B\sqrt{2q_1}\right]
=3\left(\frac{aB}{2}\right)^{2/3}.
$$

The dropped-term problem is minimized at

$$
q_1^{(0)}=\frac{a^{4/3}}{2^{1/3}B^{2/3}},\qquad
q_2^{(0)}=\frac{bB^{1/3}}{2^{1/3}a^{2/3}},\qquad
q_3^{(0)}=\frac{cB^{1/3}}{2^{1/3}a^{2/3}}.
$$

Evaluating the omitted term at this configuration proves the exact two-sided bound

$$
3\left(\frac{aB}{2}\right)^{2/3}
\le F(a,b,c)
\le\left(3+\frac{bc}{a^2}\right)
\left(\frac{aB}{2}\right)^{2/3}.
$$

The inequalities require only $a>0$ and $B>0$; choosing $a$ as the largest weight gives their most natural anisotropic use. In particular, for fixed $b,c$ with $B>0$,

$$
F(a,b,c)=3\left(\frac{a(b+c)}2\right)^{2/3}
\left[1+O\left(\frac{bc}{a^2}\right)\right]
\qquad(a\to\infty),
$$

with relative error between zero and $bc/(3a^2)$. The formula is exact when $bc=0$. It shows why increasing only one internal angular weight has an $a^{2/3}$ leading cost when transverse weights stay fixed.

## Breakup threshold

Consider the classical SU(2)+1 channel inside SU(3), with the inherited normalization above. Its angular two-form is

$$
L=L_{\mathrm{int}}+L_{\mathrm{orb}},
$$

where the internal SU(2) form has at most three nonnegative skew singular values $\mu_1\ge\mu_2\ge\mu_3$, and the orbital form is simple, $L_{\mathrm{orb}}=r\wedge p$. Let the total form have skew singular values $\lambda_1\ge\lambda_2\ge\lambda_3\ge\lambda_4\ge0$.

The Hermitian matrix $iL_{\mathrm{orb}}$ has eigenvalues $(\beta,0,\ldots,0,-\beta)$ for some $\beta\ge0$, so its second eigenvalue is zero. The Hermitian eigenvalue inequality $\nu_{i+j-1}(A+B)\le\nu_i(A)+\nu_j(B)$ with $j=2$ gives

$$
\lambda_{i+1}\le\mu_i\qquad(i=1,2,3).
$$

Since relative kinetic energy is nonnegative, the exact SU(2) minimum and its coordinatewise monotonicity imply

$$
H_{2+1}\ge F(\mu_1,\mu_2,\mu_3)
\ge F(\lambda_2,\lambda_3,\lambda_4).
$$

This bound is sharp as a channel infimum. Carry $\lambda_1$ orbitally in one spatial two-plane and realize the paired SU(2) rotator with weights $(\lambda_2,\lambda_3,\lambda_4)$ in three orthogonal two-planes. These use eight of the nine spatial directions. With fixed orbital bivector, take $r=R e_1$ and the corresponding momentum proportional to $R^{-1}e_2$; relative kinetic energy tends to zero as $R\to\infty$. Block-diagonal matrices have no cross-block commutator potential. Therefore

$$
\boxed{\tau^{\mathrm{cl}}_{2+1}(\lambda)
=F(\lambda_2,\lambda_3,\lambda_4).}
$$

Zero weights are handled by the boundary limits already described. This proves that the comparator used in [the variational search](variational-route.md) is the exact classical $2+1$ breakup infimum for the full fixed angular two-form spectrum. It does not assert that it equals the global SU(3) minimum or the bottom of any exact quantum essential spectrum.

## Scope

The result settles the classical SU(2) minimization over all coordinate and momentum configurations satisfying Gauss law. In-plane angular motion and nonspherical coordinate shapes were included in the kinetic lower bound; no restriction to the paired ansatz was assumed in proving it. The paired ansatz subsequently attains that bound.

To transfer these formulas to a quantum high-angular-momentum sequence, one still needs lower and upper semiclassical bounds in the actual gauge and Spin(9) sector, with control of the fermionic term, finite weight shifts, and noncompact configurations. Classical minimization alone supplies none of those operator estimates and proves no normalizable excited state.
