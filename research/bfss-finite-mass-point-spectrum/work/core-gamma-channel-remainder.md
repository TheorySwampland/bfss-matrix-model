# Universal gamma-channel remainder and rank comparison

Batch 78 continuation: the [universal fractional determinant theorem](core-universal-fractional-determinant.md) proves the missing finite-parameter bridge for arbitrary positive inputs and the positive Stieltjes function class. It gives universal strict averaged pressure and zero-point bounds. The rank and remainder results below remain valid; their formerly open determinant target is closed.

## Result

For every finite-dimensional Hermitian nine-tuple $D_1,\ldots,D_9$, the fermionic and bosonic matrices satisfy the universal rank inequality

$$
\boxed{\operatorname{rank}M\ge\frac12\operatorname{rank}A^2.}
\tag{1}
$$

Thus the determinant deficit $\log\det(I+uM)-\frac12\log\det(I+uA^2)$ never has a negative coefficient of $\log u$ as $u\to\infty$. If the rank inequality is strict, this deficit is positive for all sufficiently large $u$. The assertion applies in particular to every actual BFSS tuple $D_i=\operatorname{ad}_{y_i}$, with no representation-family assumption.

The same universal gamma channel has an exact positive resolvent expression for its trace-log Jensen remainder. A lower bound retaining the kernel of the source captures the remainder's exact logarithmic growth, which a scalar variance estimate cannot do. These results retain information lost by the weakened-curvature comparison in [the determinant coupling analysis](core-determinant-coupling-gap.md#universal-spin-channel-boundary).

Neither the finite-parameter determinant comparison nor the unrestricted all-time pressure comparison is proved here. The rank endpoint and the kernel-sensitive remainder are complete internal derivations, pending independent review. This is a batch 77 result; the unit's `ENTRY.md` was read in full, the forum was closed, and no partner unit was used. The original positive point-spectrum question remains open.

## Operator convention

Let $\mathcal R$ be an $n$-dimensional complex Hilbert space and let the $D_i$ be Hermitian on it. Write

$$
\begin{gathered}
\Lambda=\sum_iD_i^2,\qquad
Dw=(D_iw)_i,\qquad
(Lv)_{ij}=D_iv_j-D_jv_i\quad(i<j),\\
M=L^*L,\qquad M_{ij}=\delta_{ij}\Lambda-D_jD_i,\qquad
H=M+DD^*=I_9\otimes\Lambda+C_B,\\
F_{ij}=[D_i,D_j],\qquad(C_B)_{ij}=F_{ij},\\
A=\sum_i\gamma_i\otimes D_i,\qquad
C_A=A^2-I_{16}\otimes\Lambda
=\sum_{i<j}\gamma_i\gamma_j\otimes F_{ij}.
\end{gathered}
\tag{2}
$$

The matrices $\gamma_i$ are real symmetric Clifford generators on $S=\mathbb C^{16}$. All of $A^2,M,H,\Lambda$ are positive. We use $F_{ji}=-F_{ij}$ and $F_{ii}=0$ throughout.

The normalized gamma embedding and its compression map are

$$
W:\mathbb C^9\longrightarrow S\otimes S,
\qquad We_i=\frac14\operatorname{vec}(\gamma_i),
\qquad
\mathcal Q(X)=W^*(X\otimes I_{16})W.
\tag{3}
$$

The Clifford trace identities make $W$ isometric. The map $\mathcal Q$ is completely positive and unital, and it preserves normalized trace:

$$
\operatorname{Tr}\mathcal Q(X)=\frac9{16}\operatorname{Tr}X.
\tag{4}
$$

We implicitly extend it by the identity on color operators. Direct Clifford contraction gives the stronger unbalanced identity

$$
\mathcal Q(A^2)=H.
\tag{5}
$$

Indeed $\mathcal Q(I_{16}\otimes\Lambda)=I_9\otimes\Lambda$ and $\mathcal Q(C_A)=C_B$. This also proves the universal norm bound

$$
0\le M\le H\le\|A\|^2 I_{9n}.
\tag{6}
$$

Normalized spinor partial trace sends $A^2$ to $\Lambda$, so $\|\Lambda\|\le\|A\|^2$ as well.

## Rank comparison

First consider an arbitrary Hermitian $d$-tuple and define $D,L,M,H$ as in (2), with $d$ in place of nine. Let

$$
K=\ker L,\qquad T=K\cap\ker D^*=\ker H,
\qquad k=\dim K,\quad t=\dim T,\quad
q=\operatorname{rank}(D^*|_K)=k-t.
\tag{7}
$$

Set $U=(D^*K)^\perp\subset\mathcal R$, so $\dim U=n-q$. For $v\in T$, $z\in K$, and each spatial index $i$, Hermiticity and the two relations $Lv=Lz=0$ give

$$
\begin{aligned}
\langle D^*z,v_i\rangle
&=\sum_j\langle z_j,D_jv_i\rangle
=\sum_j\langle z_j,D_iv_j\rangle\\
&=\sum_j\langle D_iz_j,v_j\rangle
=\sum_j\langle D_jz_i,v_j\rangle
=\langle z_i,D^*v\rangle=0.
\end{aligned}
\tag{8}
$$

Hence every component $v_i$ lies in $U$, so $T\subset\mathbb C^d\otimes U$ and $t\le d(n-q)$. Substitution of $q=k-t$ yields $dk\le dn+(d-1)t$, or

$$
\boxed{
\operatorname{rank}M=dn-k
\ge\frac{d-1}{d}(dn-t)
=\frac{d-1}{d}\operatorname{rank}H.
}
\tag{9}
$$

This argument does not assume that any $D_i$, any real combination of them, or $\Lambda$ is invertible.

For $d=9$, let $P_A$ and $P_H$ be the support projections of $A^2$ and $H$. Equation (5), positivity, and unitality imply

$$
0\le\mathcal Q(P_A)\le P_H.
\tag{10}
$$

To justify the support assertion, choose $c>0$ with $A^2\ge cP_A$ on its nonzero spectral subspace; then $H\ge c\mathcal Q(P_A)$, so the latter is supported inside $P_H$. Unitality gives $\mathcal Q(P_A)\le I$, and together these give (10). Taking traces and using (4),

$$
\operatorname{rank}H\ge\frac9{16}\operatorname{rank}A^2.
\tag{11}
$$

Combining (9) and (11) proves (1). If $A=0$, the conclusion is immediate and the argument does not require a positive $c$.

Let $\det'$ denote the product of the nonzero eigenvalues, with empty product one. The universal large-parameter expansion is consequently

$$
\begin{aligned}
\Delta(u)
&:=\log\det(I+uM)-\frac12\log\det(I+uA^2)\\
&=\left(\operatorname{rank}M-\frac12\operatorname{rank}A^2\right)\log u
+\log\det'M-\frac12\log\det'A^2+o(1),
\end{aligned}
\tag{12}
$$

with nonnegative coefficient of $\log u$. When that coefficient vanishes, (1) does not determine the sign of the remaining constant. At the other endpoint, the universal fourth-moment identity gives $\Delta(u)=4u^2\sum_{i<j}\|F_{ij}\|_{\mathrm{HS}}^2+O(u^3)$; it likewise leaves the intermediate parameter range unresolved.

## Balanced dilation

Set $\alpha=8/9$, $\beta=1/9$, and

$$
H_\alpha=I_9\otimes\Lambda+\alpha C_B
=\alpha H+\beta(I_9\otimes\Lambda).
\tag{13}
$$

The balanced channel in the preceding analysis is conveniently expressed as a Stinespring compression on a single output copy. On the first summand below, $A^2$ acts on the first spin factor and the color factor; the second spin factor is an identity ancilla. Define

$$
\widetilde B=(A^2\otimes I_{16})\oplus(I_9\otimes\Lambda),
\qquad
\mathcal V=\sqrt\alpha\,(W\otimes I_{\mathcal R})\oplus\sqrt\beta\,I_{9n}.
\tag{14}
$$

The harmless permutation of spin and color factors in the first summand is implicit. Then $\mathcal V^*\mathcal V=I$ and $\mathcal V^*\widetilde B\mathcal V=H_\alpha$. Introduce

$$
E=\widetilde B\mathcal V-\mathcal V H_\alpha.
\tag{15}
$$

For every scalar function $f$ defined on the relevant spectra, (4) gives

$$
\operatorname{Tr}\mathcal V^*f(\widetilde B)\mathcal V
=\alpha\frac9{16}\operatorname{Tr}f(A^2)
+9\beta\operatorname{Tr}f(\Lambda)
=\frac12\operatorname{Tr}f(A^2)+\operatorname{Tr}f(\Lambda).
\tag{16}
$$

Thus the trace-log Jensen remainder is precisely

$$
\begin{aligned}
J_\alpha(u)
&=\operatorname{Tr}\log(I+uH_\alpha)
-\operatorname{Tr}\mathcal V^*\log(I+u\widetilde B)\mathcal V\\
&=\log\det(I+uH_\alpha)
-\frac12\log\det(I+uA^2)-\log\det(I+u\Lambda).
\end{aligned}
\tag{17}
$$

## Exact variance

Write

$$
S_0=-\sum_{i<j}F_{ij}^2\ge0,
\qquad T_0=C_B^2,
\qquad \mathcal C=\operatorname{Tr}S_0
=\sum_{i<j}\|F_{ij}\|_{\mathrm{HS}}^2.
\tag{18}
$$

For a block matrix $Z$, its spatial transpose $Z^\tau$ has blocks $(Z^\tau)_{ij}=Z_{ji}$, with no transpose on the color entries. Clifford contraction gives

$$
\mathcal Q(C_A^2)=I_9\otimes S_0+T_0-T_0^\tau.
\tag{19}
$$

The scalar Clifford component of $C_A^2$ is $I_{16}\otimes S_0$. Its coefficient of $\gamma_i\gamma_j$ is $\sum_k[F_{ik},F_{kj}]$, which is exactly $(T_0-T_0^\tau)_{ij}$; the remaining Clifford degree-four part is killed by $\mathcal Q$. This establishes (19) without a spectral decomposition of the color operators.

In the variance $E^*E=\mathcal V^*\widetilde B^2\mathcal V-H_\alpha^2$, all terms involving $\Lambda^2$ or the anticommutator of $\Lambda$ with $C_B$ cancel. Hence

$$
\boxed{
E^*E
=\alpha I_9\otimes S_0
+\alpha(1-\alpha)T_0-\alpha T_0^\tau
\ge0.
}
\tag{20}
$$

Because $\operatorname{Tr}T_0=2\mathcal C$ and spatial transpose preserves trace,

$$
\operatorname{Tr}E^*E
=(9\alpha-2\alpha^2)\mathcal C
=\frac{520}{81}\mathcal C.
\tag{21}
$$

In particular, $J_\alpha(u)=\frac{260}{81}u^2\mathcal C+O(u^3)$ near zero. The variance formula requires no commutation of $\Lambda$ with $C_B$.

## Exact resolvent remainder

For $s>0$, set $R_s=(s+H_\alpha)^{-1}$. Direct expansion using (15) proves

$$
\boxed{
\mathcal V^*(s+\widetilde B)^{-1}\mathcal V-R_s
=R_sE^*(s+\widetilde B)^{-1}ER_s.
}
\tag{22}
$$

For example, writing $K_s=\mathcal V^*(s+\widetilde B)^{-1}\mathcal V$, expansion of the middle quadratic form gives

$$
E^*(s+\widetilde B)^{-1}E
=(s+H_\alpha)K_s(s+H_\alpha)-(s+H_\alpha),
\tag{23}
$$

which is equivalent to (22). This avoids a loss from estimating the off-diagonal compression block before inversion.

Integrating the scalar resolvent representation of $\log(I+uX)$ now gives the exact identity

$$
\boxed{
J_\alpha(u)=\int_{1/u}^{\infty}
\operatorname{Tr}\left[
R_sE^*(s+\widetilde B)^{-1}ER_s
\right]ds\ge0,
\qquad u>0.
}
\tag{24}
$$

If $K=\|A\|^2=\|\widetilde B\|$, scalar lower bounds on the three resolvents imply

$$
J_\alpha(u)
\ge\frac{u^2}{2(1+uK)^2}\operatorname{Tr}E^*E
=\frac{260}{81}\frac{u^2\mathcal C}{(1+uK)^2}.
\tag{25}
$$

This bound is uniform and quantitative but remains bounded as $u\to\infty$ when $K>0$. It cannot supply the missing logarithmic compensation in the star example from the preceding analysis.

## Kernel-sensitive bound

The common color kernel $\ker\Lambda=\bigcap_i\ker D_i$ is a reducing subspace for every $D_i$ and contributes zero to all determinant expressions. Restrict for this section to its orthogonal complement, still denoted $\mathcal R$, so $\Lambda>0$. Let

$$
\kappa=\dim\ker A^2,
\qquad P_0=P_{\ker\widetilde B},
\qquad\Gamma=\mathcal V^*P_0\mathcal V.
\tag{26}
$$

Then $0\le\Gamma\le I$ and (16), applied to the zero-eigenspace projection, gives

$$
\operatorname{Tr}\Gamma=\frac\kappa2.
\tag{27}
$$

Since $(s+\widetilde B)^{-1}\ge P_0/s$ and $P_0E=-P_0\mathcal V H_\alpha$, equation (24) implies

$$
\begin{aligned}
J_\alpha(u)
&\ge\int_{1/u}^{\infty}\frac1s
\operatorname{Tr}\left[
\Gamma H_\alpha^2(s+H_\alpha)^{-2}
\right]ds\\
&=\boxed{\operatorname{Tr}\Gamma\,g(uH_\alpha)},
\qquad
g(x)=\log(1+x)-\frac{x}{1+x}.
\end{aligned}
\tag{28}
$$

The matrix product inside the last trace need not commute; positivity and the trace identity are sufficient. The scalar function $g$ is increasing on $[0,\infty)$, and $H_\alpha\ge\Lambda/9$ in the spatially amplified sense. Consequently

$$
\boxed{
J_\alpha(u)
\ge\frac\kappa2\,
g\!\left(\frac{u\lambda_{\min}(\Lambda)}9\right).
}
\tag{29}
$$

This lower bound has the exact logarithmic coefficient of the Jensen remainder. In fact, $H_\alpha>0$ on the reduced color space and rank counting in (17) gives

$$
J_\alpha(u)=\frac\kappa2\log u+O(1).
\tag{30}
$$

Equation (28) preserves precisely this coefficient, whereas (25) discards it. It does not alone compare the finite parts of the Jensen remainder with the remaining bosonic determinant expression.

## Open finite-parameter bridge

The exact target deficit decomposes as

$$
\Delta(u)=J_\alpha(u)
+\log\det(I+uM)+\log\det(I+u\Lambda)
-\log\det(I+uH_\alpha).
\tag{31}
$$

The final three terms need not be nonnegative. The new bound (28) retains information that can compensate their negative logarithmic growth; a universal comparison of the full finite-parameter expressions is still missing. The separate [spin-channel moment remainder](core-spin-channel-moment-remainder.md) develops a different quantitative estimate using channel moments.

A potentially simpler sufficient bridge uses the unbalanced channel (5). Normalized trace Jensen for a concave function $\varphi$ gives

$$
\frac12\operatorname{Tr}\varphi(A^2)
\le\frac89\operatorname{Tr}\varphi(H).
\tag{32}
$$

Thus the conjectural fractional Gram comparison

$$
\operatorname{Tr}\varphi(M)
\mathrel{\stackrel{?}{\ge}}\frac{d-1}{d}\operatorname{Tr}\varphi(H),
\qquad\varphi(0)=0,
\tag{33}
$$

would settle the full concave comparison at $d=9$. Equation (9) proves its rank endpoint, not (33) itself. For the operator-concave logarithm, a sufficient weighted condition follows by writing $X=DD^*$, $T=H^{-1/2}XH^{-1/2}$ on the support of $H$, and applying contraction Jensen to $M=H^{1/2}(I-T)H^{1/2}$:

$$
\operatorname{Tr}\varphi(H)H^{-1}X
\mathrel{\stackrel{?}{\le}}\frac1d\operatorname{Tr}\varphi(H).
\tag{34}
$$

The inverse is the support inverse. This weighted inequality remains open here.

There is a further algebraic relaxation worth distinguishing from the established result. If $X$ is any positive matrix on $\mathbb C^d\otimes\mathcal R$, define

$$
\mathscr R(X)=I_d\otimes\operatorname{Tr}_{\mathbb C^d}X-X^\tau.
\tag{35}
$$

This map is completely positive: its spatial Choi matrix is $I-\mathrm{Swap}\ge0$. The actual Gram matrices obey $M=\mathscr R(DD^*)$ and $H=M+DD^*$. A version of (33) with $M=\mathscr R(X)$ and $H=\mathscr R(X)+X$ for arbitrary $X\ge0$ would be stronger still.

That stronger version does hold for rank-one $X=|b\rangle\langle b|$. Let $s_i$ be the Schmidt coefficients of $b$, padded with zeros to length $d$, and $r=\sum_i s_i^2$. The nonzero eigenvalues of $\mathscr R(X)$ are $s_i^2+s_j^2$ for $i<j$. They lie in $[0,r]$ and sum to $(d-1)r$, so concavity and $\varphi(0)=0$ give $\operatorname{Tr}\varphi(\mathscr R(X))\ge(d-1)\varphi(r)$. Trace subadditivity gives

$$
\operatorname{Tr}\varphi(\mathscr R(X)+X)
\le\operatorname{Tr}\varphi(\mathscr R(X))+\varphi(r)
\le\frac d{d-1}\operatorname{Tr}\varphi(\mathscr R(X)).
\tag{36}
$$

Only the spectrum of $\mathscr R(X)$ is computed in Schmidt coordinates; no assertion that $X$ and $\mathscr R(X)$ have orthogonal support in the original coordinates is needed. Extending this argument to a sum of rank-one inputs is not justified by trace concavity alone and remains a missing step.
