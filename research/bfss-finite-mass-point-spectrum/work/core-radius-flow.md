# Multiplicity from Dirichlet radius persistence

If any one of the first 255 physical Dirichlet levels remains between $a/(2N)$ and $b/(2N)$ across a radius interval much wider than $\sqrt N$, then the outer ball has at least 256 levels below $(b+\varepsilon)/(2N)$ for every fixed $\varepsilon>0$ and all sufficiently large $N$. The selected level index may depend on $N$. No lower-cluster gap is assumed in this count theorem. In particular, it applies at the natural BFSS radius $s_N=\sqrt{N^2-1}N^{-1/6}$.

The central estimate first proves that an isolated massive packet persisting across such an interval has dimension divisible by 256. It compares nested Dirichlet subspaces in the energy norm and cuts off an actual superpartner. A finite monotone-selection argument then removes the gap hypothesis. The proof does not use the coefficient bound for the Yukawa term or an ultraviolet resolvent estimate. Written 2026-10-12, tenth batch; the derivation has not received a separate independent review.

The finite dimensional input is the exact complete-leakage theorem in [core-clifford-compression.md](core-clifford-compression.md). The physical Dirichlet domain, charge form norm, Hadamard pressure formula, and boundary matrix identity are those proved in [core-count.md](core-count.md). These are the actual physical ball operators, including both fermion parities and all rotation types.

## Finite radius theorem

Fix $N\ge2$, $0<R_0<R_1$, and integers $0\le K<J$. Write $\lambda_j(R)$ for the ordered physical Dirichlet eigenvalues on $B_R$. Let

$$
0<E_-\le E_+<\Lambda,
\qquad g=\Lambda-E_+>0,
$$

and assume the endpoint bounds

$$
\lambda_J(R_0)\le E_+,
\qquad
\lambda_{J+1}(R_1)\ge\Lambda,
\qquad
\lambda_{K+1}(R_1)\ge E_-.
\tag{1}
$$

When $K>0$, also assume

$$
\lambda_K(R_0)\le E_0<E_-,
\qquad g_{\mathrm{lo}}=E_--E_0>0.
\tag{2}
$$

Thus the first $J$ levels consist of a lower cluster of dimension $K$ and a massive packet of dimension $J-K$ throughout the interval. Choose a collar width $0<\ell<R_1-R_0$ and set

$$
L=R_1-R_0-\ell,
\qquad
\alpha=\frac{2\ell J E_+}{L}.
\tag{3}
$$

Suppose $\alpha<g$. Define

$$
d^2=
\frac{\alpha(1+E_+/g)}{E_-(1-\alpha/g)},
\tag{4}
$$

and

$$
\eta=
\begin{cases}
\displaystyle\frac{J^2 E_+^2}{2E_-g_{\mathrm{lo}}^2L^2},&K>0,\\[6pt]
0,&K=0.
\end{cases}
\tag{5}
$$

If $256\nmid(J-K)$, then necessarily

$$
\boxed{
\Lambda\left[1-d^2-(\sqrt\eta+d)^2\right]
\le E_++\frac{2d^2}{\ell^2}.
}
\tag{6}
$$

Consequently the reverse strict inequality in (6) is an explicit sufficient condition for $256\mid(J-K)$. The constants in (3)–(6) depend only on the displayed eigenvalue bounds, the finite level count, and the radius interval. They contain no norm of the BFSS potential.

## Joint radius selection

Put $F(R)=\sum_{j=1}^J\lambda_j(R)$. At a regular radius let $u_j(R)$ be an orthonormal eigenbasis for the first $J$ levels and define its total boundary pressure

$$
S(R)=\sum_{j=1}^J
\|\partial_\nu u_j(R)\|_{L^2(\partial B_R)}^2.
$$

The value of this sum is independent of the chosen orthonormal eigenbasis. The Hadamard formula gives $S(R)=-2F'(R)$ almost everywhere. For $R\in(R_0+\ell,R_1)$ define the nested-radius eigenvalue drop

$$
D(R)=F(R-\ell)-F(R)\ge0.
\tag{7}
$$

Positivity, domain monotonicity, and (1) imply

$$
\begin{aligned}
\int_{R_0+\ell}^{R_1}D(R)\,dR
&\le\ell F(R_0)\le\ell J E_+,\\
\int_{R_0+\ell}^{R_1}\frac{S(R)}2\,dR
&\le F(R_0)\le J E_+.
\end{aligned}
\tag{8}
$$

For the first inequality, write $D(R)=\int_{R-\ell}^R[-F'(t)]\,dt$ and use Fubini: every $t$ contributes for a set of $R$ of length at most $\ell$. Hence there is a common regular radius $R\in(R_0+\ell,R_1)$ at which

$$
\frac{D(R)}\ell+\frac{S(R)}2
\le\frac{2J E_+}{L}.
$$

In particular,

$$
D(R)\le\alpha,
\qquad
S(R)\le\frac{4J E_+}{L}.
\tag{9}
$$

Both estimates hold at this one radius, before choosing a charge direction or a packet vector. Eigenvalue crossings inside either cluster do not affect the trace identities.

## Comparison of nested subspaces

Fix the radius from (9), put $r=R-\ell$, and work in the physical Hilbert space on $B_R$. Let $H=H_D(B_R)$, $q=q_R$, and $P_J$ be its first $J$ spectral projection. Let $S$ denote the orthogonal projection onto the first $J$ Dirichlet eigenvectors on $B_r$, extended by zero to $B_R$. This use of $S$ as a projection is distinct from the scalar pressure $S(R)$.

The zero extensions lie in the outer Dirichlet form domain. Their form energies remain the inner eigenvalues. In an outer eigenbasis $e_k$, set $a_k=\langle e_k,S e_k\rangle$. Then $0\le a_k\le1$, $\sum_k a_k=J$, and

$$
\theta:=\operatorname{Tr}((I-P_J)S)
=\sum_{k>J}a_k
=\sum_{k\le J}(1-a_k).
$$

The form trace excess is exactly $D=D(R)$:

$$
D=
\sum_{k>J}\lambda_k(R)a_k
-\sum_{k\le J}\lambda_k(R)(1-a_k).
\tag{10}
$$

By (1), $\lambda_k(R)\ge\Lambda$ for $k>J$, while $\lambda_k(R)\le E_+$ for $k\le J$. Therefore

$$
\theta\le\frac Dg,
\qquad
\operatorname{Tr}\bigl(H(I-P_J)S\bigr)
\le D+E_+\theta
\le D(1+E_+/g).
\tag{11}
$$

The traces involving $H$ here mean finite dimensional form traces; no zero-extended inner eigenvector is claimed to lie in the outer operator domain.

Since $D\le\alpha<g$, the map $P_J:\operatorname{ran}S\to\operatorname{ran}P_J$ is invertible. Indeed, for $s\in\operatorname{ran}S$,

$$
\|(I-P_J)s\|^2\le\theta\|s\|^2,
\qquad
\|P_Js\|^2\ge(1-D/g)\|s\|^2.
$$

For every $u\in\operatorname{ran}P_J$, choose its unique lift $s\in\operatorname{ran}S$ with $P_Js=u$. Then

$$
\|s\|^2\le\frac{\|u\|^2}{1-D/g},
\qquad
\boxed{
q[u-s]\le
\frac{D(1+E_+/g)}{1-D/g}\|u\|^2.
}
\tag{12}
$$

To obtain the second bound, use $u-s=-(I-P_J)s$ and bound the squared operator norm of $H^{1/2}(I-P_J)$ restricted to $\operatorname{ran}S$ by its squared Hilbert–Schmidt norm, which is the form trace in (11).

## Uniform charge collar bound

Let $Z$ be the first $K$ outer spectral projection, with $Z=0$ when $K=0$, and let $P=P_J-Z$ be the packet projection. For every real unit charge direction $v$, write

$$
V_v=Q_vH^{-1/2}.
$$

This is the isometry supplied by the physical Dirichlet form identity. For a unit vector $w\in\operatorname{ran}P$, set $u=H^{-1/2}w$. Its norm satisfies $\|u\|^2\le E_-^{-1}$. Choose the inner lift $s$ from (12). Locality of the first order charge and the zero Dirichlet trace of $s$ imply that $Q_vs$ vanishes outside $B_r$. The physical form norm gives $\|Q_v(u-s)\|^2=q[u-s]$. Consequently,

$$
\boxed{
\|\mathbf1_{B_R\setminus B_r}V_vw\|^2
\le
\frac{D(1+E_+/g)}{E_-(1-D/g)}
\le d^2.
}
\tag{13}
$$

The bound holds uniformly for every $w$ in the packet and every real unit $v$, not merely for a selected eigenvector or one of the sixteen basis charges. It controls the actual unmodified partner in a collar. No estimate on its Dirichlet form energy is asserted.

## Lower cluster bound

At the chosen radius, the exact boundary matrix identity and $\|c_v(\nu)\|=1/\sqrt2$ give

$$
|\langle u_k,Q_vu_j\rangle|^2
\le
\frac{p_kp_j}{8(\lambda_k-\lambda_j)^2},
\qquad
p_j=\|\partial_\nu u_j\|^2.
$$

The endpoint gap (2) persists by domain monotonicity. Thus, uniformly in $v$,

$$
\begin{aligned}
\|ZV_vP\|^2
&\le\|ZV_vP\|_{\mathrm{HS}}^2\\
&\le
\frac{(\sum_{k\le K}p_k)(\sum_{K<j\le J}p_j)}
{8E_-g_{\mathrm{lo}}^2}
\le\frac{S(R)^2}{32E_-g_{\mathrm{lo}}^2}
\le\eta.
\end{aligned}
\tag{14}
$$

For $K=0$ the left side vanishes and no lower gap is needed.

## Cutoff of a completely leaking partner

Suppose $256\nmid(J-K)$. The exact finite-compression theorem supplies a real unit $v$ and a unit $w\in\operatorname{ran}P$ such that

$$
y=V_vw,
\qquad\|y\|=1,
\qquad Py=0.
\tag{15}
$$

By (14), $\|P_Jy\|=\|Zy\|\le\sqrt\eta$.

Choose a real radial Lipschitz cutoff $0\le\chi\le1$ that equals one on $B_r$, has zero trace on $\partial B_R$, and satisfies $\|\nabla\chi\|_\infty\le2/\ell$. For example, the piecewise linear radial cutoff $\min\{1,(R-|X|)/\ell\}$ satisfies an even smaller bound. The vector $f=\chi y$ is physical and belongs to the outer Dirichlet form domain. Equation (13) gives

$$
\|f\|^2\ge1-d^2,
\qquad
\|P_Jf\|\le\|P_Jy\|+\|(1-\chi)y\|
\le\sqrt\eta+d.
\tag{16}
$$

Although $w$ may combine distinct energies, there is an exact interior equation

$$
H_{\mathrm{diff}}y=V_vHw.
\tag{17}
$$

It follows by applying the interior commutation $H_{\mathrm{diff}}Q_v=Q_vH_{\mathrm{diff}}$ separately to the finitely many Dirichlet eigenvectors in $H^{-1/2}w$. It is not an assertion that $y$ lies in the Dirichlet operator or form domain. The isometry of $V_v$ gives $\|V_vHw\|=\|Hw\|\le E_+$.

Integration by parts with the cutoff, for the actual matrix Schrödinger differential operator, yields

$$
\begin{aligned}
q[f]
&=\operatorname{Re}\langle\chi^2y,H_{\mathrm{diff}}y\rangle
+\frac12\|\,|\nabla\chi|y\|^2\\
&\le\|\chi^2y\|\,\|V_vHw\|
+\frac{2d^2}{\ell^2}
\le E_++\frac{2d^2}{\ell^2}.
\end{aligned}
\tag{18}
$$

The matrix potential contributes exactly to the interior equation; it is never estimated by its supremum norm. The cutoff removes the boundary trace that prevented the unmodified $y$ from having finite Dirichlet form energy.

On the other hand, positivity of $H$ and the gap above $P_J$ give

$$
q[f]\ge\Lambda\|(I-P_J)f\|^2
\ge\Lambda\left[1-d^2-(\sqrt\eta+d)^2\right].
\tag{19}
$$

Combining (18) and (19) proves (6).

## Massive scale

Let $J,K$ and $0<a\le b<c$ be fixed. Set

$$
E_-=\frac a{2N},
\qquad E_+=\frac b{2N},
\qquad\Lambda=\frac c{2N}.
$$

When $K>0$, set $E_0=a_0/(2N)$ with fixed $0\le a_0<a$. Assume the endpoint inequalities (1)–(2) at radii $R_0(N)<R_1(N)$ whose separation $t_N=R_1(N)-R_0(N)$ satisfies

$$
\frac{t_N}{\sqrt N}\longrightarrow\infty.
\tag{20}
$$

Choose $\ell=\sqrt N$. Then $L\sim t_N$, and the explicit bounds above give

$$
\frac\alpha g=O\!\left(\frac{\sqrt N}{t_N}\right),
\qquad
d^2=O\!\left(\frac{\sqrt N}{t_N}\right),
\qquad
\eta=O\!\left(\frac N{t_N^2}\right),
\qquad
\frac{Nd^2}{\ell^2}
=O\!\left(\frac{\sqrt N}{t_N}\right).
\tag{21}
$$

The constants depend on the fixed spectral endpoints and level counts. For a packet dimension not divisible by 256, multiplying (6) by $2N$ would give

$$
c\,[1-o(1)]\le b+o(1),
$$

contradicting $c>b$. Therefore

$$
\boxed{
\text{Under (1), (2), and (20),}\qquad
256\mid(J-K)\quad\text{for all sufficiently large }N.
}
\tag{22}
$$

For $R_i=C_i s_N$ with fixed $0<C_0<C_1$, the small parameter $\sqrt N/t_N$ is $O(N^{-1/3})$. Thus the obstruction to a persistent isolated nonmultiplet packet is already effective at the natural radius. The conclusion is a radius-persistence statement: it forces a gap to fail, a window endpoint to be crossed, or the packet to have the required multiplicity. It does not by itself exclude positive global point spectrum.

## Count from one persistent level

Let $0<a\le b$ be fixed, and let $R_0(N)<R_1(N)$ satisfy (20). Suppose there are indices $j_N\in\{1,\ldots,255\}$ such that

$$
\frac a{2N}\le\lambda_{j_N}(R_1(N))
\le\lambda_{j_N}(R_0(N))\le\frac b{2N}.
\tag{23}
$$

Then

$$
\boxed{
\limsup_{N\to\infty}2N\lambda_{256}(R_1(N))\le b.
}
\tag{24}
$$

More precisely, for every fixed $\varepsilon>0$, the 256th outer eigenvalue is strictly below $(b+\varepsilon)/(2N)$ for all sufficiently large $N$. All statements may instead be restricted to any unbounded rank subsequence on which the hypotheses hold. Thus neither the index $j_N$ nor the ranks selected below must stabilize; they range over a fixed finite set.

Here is the full gap-selection argument. Fix $\varepsilon>0$ and suppose, towards a contradiction, that along an unbounded subsequence

$$
2N\lambda_{256}(R_1(N))\ge B:=b+\varepsilon.
\tag{25}
$$

Write $\mu_i(R)=2N\lambda_i(R)$ and define the clipped monotone sum

$$
F_*(R)=\sum_{i=1}^{255}\min\{\mu_i(R),B\},
\qquad 0\le F_*(R)\le255B.
\tag{26}
$$

Choose constants

$$
\delta=\min\{a/4096,\varepsilon/2048\},
\qquad M\in\mathbb N,\quad M>255B/\delta.
$$

Divide $[R_0(N),R_1(N)]$ into $M$ equal radius intervals. Since the sum of the drops of $F_*$ over these intervals is at most $255B$, one interval $[r_0,r_1]$ satisfies

$$
F_*(r_0)-F_*(r_1)<\delta.
\tag{27}
$$

Every summand is nonincreasing, so each individual clipped eigenvalue drops by less than $\delta$ on this interval. In particular, for every $i\le255$ and every $0<t<B$, the implication

$$
\mu_i(r_0)\ge t
\quad\Longrightarrow\quad
\mu_i(r_1)>t-\delta
\tag{28}
$$

holds. For $i=256$, the needed analogous lower bound follows directly from (25) and domain monotonicity.

Partition $[a/4,a/2]$ into 256 cells of width $w_{\mathrm{lo}}=a/1024$. At most 255 eigenvalues at $r_0$ lie below $B$, by (25), so some open cell $(u_0,u_1)$ contains none of them. Values exactly at cell endpoints cause no problem. Let $K$ be the number of eigenvalues with $\mu_i(r_0)\le u_0$. Then

$$
\mu_K(r_0)\le u_0\quad(K>0),
\qquad
\mu_{K+1}(r_1)\ge u_1-\delta.
$$

The second inequality follows from the empty cell and (28). Also $K<j_N$, because the persistent level has $\mu_{j_N}(r_0)\ge a$.

Likewise partition $[b+\varepsilon/4,b+3\varepsilon/4]$ into 256 cells of width $w_{\mathrm{hi}}=\varepsilon/512$, and select an empty open cell $(v_0,v_1)$ at $r_0$. Let $J$ be the number of eigenvalues with $\mu_i(r_0)\le v_0$. Then

$$
j_N\le J\le255,
\qquad
\mu_J(r_0)\le v_0,
\qquad
\mu_{J+1}(r_1)\ge v_1-\delta.
$$

For $J=255$, the final inequality uses (25). For smaller $J$, it follows from (28). Thus $0\le K<J\le255$ and the finite-radius theorem applies on $[r_0,r_1]$ with

$$
E_0=\frac{u_0}{2N},\qquad
E_-=\frac{u_1-\delta}{2N},\qquad
E_+=\frac{v_0}{2N},\qquad
\Lambda=\frac{v_1-\delta}{2N},
\tag{29}
$$

where $E_0$ is omitted when $K=0$. Both mass gaps are uniformly positive: $2N(E_--E_0)\ge3w_{\mathrm{lo}}/4$ and $2N(\Lambda-E_+)\ge3w_{\mathrm{hi}}/4$. The remaining mass coefficients stay in fixed positive bounded ranges. The interval width is $(R_1-R_0)/M\gg\sqrt N$.

The estimates (21) are therefore uniform over all choices of the interval, cells, and ranks $K,J$. Equation (22) would force $256\mid(J-K)$ for large $N$, contradicting $1\le J-K\le255$. This disproves (25) and proves (24).

Equivalently, if an outer ball keeps its 256th level above $(b+\varepsilon)/(2N)$ while an inner level of index at most 255 lies below $b/(2N)$, that level cannot retain any fixed positive lower mass bound at the outer radius. At $R_i=C_i s_N$, this is an actual natural-radius count-or-downward-flow alternative. It does not construct a global positive eigenvector, nor does it supply the endpoint persistence (23).

## Count above a separated lower cluster

A related conclusion retains the number of low directions. Fix an integer $K\ge0$, $0<a\le b$, and $\varepsilon>0$. When $K>0$, also fix $0\le a_0<a$. Assume (20) and

$$
\lambda_{K+1}(R_0)\le\frac b{2N},
\qquad
\lambda_K(R_0)\le\frac{a_0}{2N}\quad(K>0).
$$

For all sufficiently large $N$, one has the alternative

$$
\boxed{
\lambda_{K+1}(R_1)<\frac a{2N}
\quad\text{or}\quad
\lambda_{K+256}(R_1)<\frac{b+\varepsilon}{2N}.
}
\tag{30}
$$

To prove it, suppose the first inequality fails. Partition the radius interval into 255 equal pieces with endpoints $r_l$, and put $b_l=b+l\varepsilon/255$. Inductively suppose $\lambda_{K+l+1}(r_l)\le b_l/(2N)$, starting with $l=0$. If $\lambda_{K+l+2}(r_{l+1})\ge b_{l+1}/(2N)$, then the packet with indices $K+1,\ldots,K+l+1$ persists on this interval with the fixed lower gap, a positive fixed upper mass gap, and dimension $l+1\in\{1,\ldots,255\}$. Equation (22) rules this out for large $N$, uniformly over the 255 steps. Hence the next level lies strictly below the next ceiling, and induction proves (30). On the second branch, the first branch having failed, all 256 levels from $K+1$ through $K+256$ lie between $a/(2N)$ and $(b+\varepsilon)/(2N)$ at the outer radius.

The lower-cluster gap in this final refinement is an explicit additional hypothesis. The gap-free count theorem (24) counts all levels below its upper endpoint, including any that tend to zero mass.
