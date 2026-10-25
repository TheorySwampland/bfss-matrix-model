# Energy bound for the linear-pair seed

## Result and scope

The number-projected linear-pair family has sharp thermodynamic Pauli energy bias $\beta_*=0.55499475941078768\ldots$ at filling $n=N^2$, along the even ranks of the actual Pauli family. Allowing any filling $0\le n\le N^2$, or allowing the pair parameter to depend arbitrarily on rank, does not improve this limit.

At radius two, this is insufficient for the stated scalar-barrier and harmonic-cost criterion. It fails even if the extra polynomial-degree cost is dropped and only the ambient nine-matrix harmonic cost is charged. This is a limitation of the specified linear-pair powers. It is not a bound for arbitrary degree-$N^2$ vector polynomials, independently added invariant pairs, or a separately analyzed color-projected state.

The result is obtained from the exact finite-rank coefficient law. An elementary conditioning and covariance argument controls its limit uniformly, including parameters approaching zero, one, or infinity. No conclusion about finite-rank maxima is inferred solely from a formal saddle. New batch-96 conclusions await independent review.

## Exact coefficient law

Let $N=2m$ with $m\ge1$, put $k=N^2$, and consider

$$
F_{s,n}(z)=\frac1{n!}
\left[\frac12a^\dagger((I-sD(z))J)a^\dagger\right]^n|0\rangle,
\qquad 0\le n\le k,\qquad s\ge0.
\tag{1}
$$

Each pair matrix is affine in $z$, so the global polynomial degree is at most $n$. At the specified Pauli center, the eigenvalues of $D$ are $-1,0,+1$, with Kramers-pair multiplicities $k,2k-4,k$. The squared pair weights and multiplicities are therefore

$$
w_-=(1+s)^2,\qquad w_0=1,\qquad w_+=(1-s)^2,
\qquad m_-=k,\quad m_0=2k-4,\quad m_+=k.
\tag{2}
$$

Expanding in orthonormal pair-occupation states gives exactly

$$
Z_{k,n}(s)=\|F_{s,n}\|^2
=[t^n](1+w_-t)^k(1+t)^{2k-4}(1+w_+t)^k.
\tag{3}
$$

The coefficient algebra and optimization below also hold abstractly for every integer $k\ge4$, independently of an actual Pauli realization. Physical rank limits run over even $N$.

In particular the degree-$k$ candidate has norm $Z_{k,k}$. For $n\le k$, it is nonzero for every finite $s\ge0$, including $s=1$. The probability of group occupancies $(n_-,n_0,n_+)$ is

$$
\frac{\binom{k}{n_-}\binom{2k-4}{n_0}\binom{k}{n_+}
w_-^{n_-}w_+^{n_+}}{Z_{k,n}},
\qquad n_-+n_0+n_+=n.
\tag{4}
$$

The normalized energy bias is

$$
\beta_{k,n}(s)=\frac{\mathbb E n_--\mathbb E n_+}{k}
=\frac1k(w_-\partial_{w_-}-w_+\partial_{w_+})\log Z_{k,n}.
\tag{5}
$$

The expression at a zero weight is interpreted through the coefficient polynomial, or directly through (4). It gives zero occupation in that group.

## Uniform control of the finite-rank law

Choose one specified negative pair slot and one specified positive pair slot. Exchanging their occupations changes their probability ratio by $w_-/w_+$. If $p_-,p_+$ are the individual occupation probabilities, this proves

$$
\boxed{
\beta_{k,n}(s)
=\frac{2s}{1+s^2}
\mathbb P(\text{exactly one of the two slots is occupied}),
\qquad
0\le\beta_{k,n}(s)\le
\frac{2s}{1+s^2}\min\{1,n/k\}.
}
\tag{6}
$$

Continuity covers $s=1$. The bound excludes a nonzero maximizing limit escaping to $s=0$ or $s=\infty$, uniformly in $k$ and $n\le k$.

The remaining coefficient limit can be proved without a local central limit theorem. A weighted subset of fixed size $n$ is equivalently a collection of independent Bernoulli slots with probabilities $\tau w_j/(1+\tau w_j)$, conditioned on their total being $n$, for any $\tau>0$. The conditioning law is independent of $\tau$.

The conditioned slot indicators are pairwise negatively correlated. To verify this directly, remove two slots of weights $u,v$, and let $e_j$ be the elementary symmetric coefficients of the remaining weights. Their covariance is

$$
\operatorname{Cov}(I_u,I_v)
=\frac{uv(e_{n-2}e_n-e_{n-1}^2)}
{[e_n+(u+v)e_{n-1}+uv e_{n-2}]^2}\le0.
\tag{7}
$$

Coefficients outside their range are zero. The needed log-concavity follows directly from the negative real roots of $\prod_j(1+w_jz)$: its derivatives also have negative real roots by Rolle's theorem, and $(Q')^2-QQ''\ge0$ at zero for any such derivative polynomial $Q$. This gives $e_j^2\ge e_{j-1}e_{j+1}$. Zero weights follow by continuity.

Consequently each group count satisfies $\operatorname{Var}(n_a)\le m_a/4$. Symmetry within each group and Cauchy--Schwarz give, for slots in distinct groups,

$$
|\operatorname{Cov}(I_a,I_b)|
=\frac{|\operatorname{Cov}(n_a,n_b)|}{m_am_b}
\le\frac1{4\sqrt{m_am_b}}
\le\frac1{4k}.
\tag{8}
$$

For arbitrary distinct groups, the same exact occupation exchange as above gives

$$
w_b p_a(1-p_b)-w_a p_b(1-p_a)
=(w_b-w_a)\operatorname{Cov}(I_a,I_b).
\tag{9}
$$

Normalize all three weights by $w_-$, which does not change the fixed-number law. The normalized weights are $1,(1+s)^{-2},[(1-s)/(1+s)]^2$. They extend continuously to $s=\infty$, with values $1,0,1$. Thus the parameter space is compact after adjoining infinity, and the error in (9) tends to zero uniformly.

Suppose $n_k/k\to\alpha\in(0,1]$. In every subsequential limit with finite $s\ne1$, (9) forces a common activity $t>0$ and

$$
\begin{gathered}
P=\frac{(1+s)^2t}{1+(1+s)^2t},\qquad
R=\frac{t}{1+t},\qquad
Q=\frac{(1-s)^2t}{1+(1-s)^2t},\\
P+2R+Q=\alpha,\qquad
\beta_\alpha(s)=P-Q.
\end{gathered}
\tag{10}
$$

The occupancy equation is strictly increasing in $t$, hence has a unique solution. Its factor two is the limit of the exact multiplicity ratio $2-4/k$.

At $s=1$, the zero positive weight and (9) force $Q=0$: the alternative would require both nonzero-weight groups to be completely filled, contradicting $\alpha\le1$. The other two groups again have the unique common activity in (10). At $s=\infty$, the zero middle weight similarly forces $R=0$ and $P=Q=\alpha/2$. At $s=0$ all groups have occupation $\alpha/4$. At $\alpha=0$, the elementary bound $\beta_{k,n}\le n/k$ suffices. These limits are unique and continuous on the compactified parameter space.

Compactness now proves the uniform convergence needed for rank-dependent optimization:

$$
\boxed{
\sup_{\substack{0\le n\le k\\s\ge0}}
\left|\beta_{k,n}(s)-\beta_{n/k}(s)\right|\longrightarrow0.
}
\tag{11}
$$

Indeed any sequence violating (11) has a convergent parameter subsequence and convergent group occupation probabilities; (8)--(10) force precisely the unique limit just identified. This also supplies a rigorous derivation of the usual coefficient saddle.

## Sharp optimizer at filling one

Set $\alpha=1$ in (10), and write $a=P(1-P)$, $b=Q(1-Q)$, $c_0=R(1-R)$, and $V=a+b+2c_0$. Differentiating the occupancy constraint gives

$$
\left.\frac{d\beta_1}{ds}\right|_{\alpha=1}
=\frac4V
\left[\frac{a(b+c_0)}{1+s}
-\frac{b(a+c_0)}{s-1}\right].
\tag{12}
$$

For $0<s<1$ both displayed contributions are positive. The limit at $s=1$ is also positive. For $s>1$, stationarity reduces, with all denominators positive, to

$$
\boxed{
1=(s^2-1)\left[1+4t+(3s^2+2)t^2\right].
}
\tag{13}
$$

In particular every stationary point has $1<s<\sqrt2$. To eliminate the activity reversibly, put $u=s^2$. The occupancy equation and (13), respectively, are

$$
\begin{aligned}
P_0(t,u)
&=3t^3u^2-6t^3u+3t^3+t^2u^2+2t^2u+5t^2+t-1=0,\\
Q_0(t,u)
&=(u-1)[1+4t+t^2(3u+2)]-1=0.
\end{aligned}
\tag{14}
$$

Their combination $3P_0-(3t+1)Q_0$ is linear in $u$. Since its denominator below is positive for $t>0$, every solution satisfies

$$
u=\frac{15t^3+29t^2+13t-1}{15t^3+5t^2+7t+1}
=:\frac{A(t)}{B(t)}.
\tag{15}
$$

There are no hidden zero-denominator substitutions. In fact direct substitution gives

$$
\begin{gathered}
Q_0(t,A/B)=\frac{3(t+1)^2}{B(t)^2}\,\Pi(t),\qquad
P_0(t,A/B)=\frac{(t+1)^2(3t+1)}{B(t)^2}\,\Pi(t),\\
\boxed{\Pi(t)=600t^5+131t^4+56t^3+6t^2-8t-1.}
\end{gathered}
\tag{16}
$$

The coefficients of $\Pi$, in descending order, have exactly one sign change. Descartes' rule therefore gives at most one positive root; its values at zero and infinity give exactly one. The root lies between $0.27$ and $0.28$, and (15) there gives $1<u<2$. Equations (15)--(16) thus reconstruct a valid stationary point, not an extraneous resultant root.

The bias is zero at $s=0$ and tends uniformly to zero at infinity by (6). It increases through $s=1$ and has exactly one stationary point for $s>1$. That point is consequently the unique global maximum. In exact form,

$$
\boxed{
\begin{gathered}
\Pi(t_*)=0,\quad t_*>0,\qquad u_*=A(t_*)/B(t_*),\qquad s_*=\sqrt{u_*},\\
\beta_*=
\frac{4s_*t_*}{1+2t_*(u_*+1)+t_*^2(u_*-1)^2}.
\end{gathered}
}
\tag{17}
$$

For orientation, rational endpoint substitution gives $0.2718506581737167267<t_*<0.2718506581737167268$. Interval substitution in (15)--(17) gives

$$
s_*=1.18028466703346957\ldots,\qquad
0.55499475941078768<\beta_*<0.55499475941078769.
\tag{18}
$$

The polynomial and reversible formulas define the optimum; rounded numerical optimization is not used as its proof.

## Filling below the degree budget

For fixed $s$ and $0<\alpha\le1$, differentiating (10) in $\log t$ gives

$$
\frac{d\beta_\alpha}{d\alpha}
=\frac{a-b}{a+b+2c_0},\qquad
a-b=(P-Q)(1-P-Q)\ge0.
\tag{19}
$$

Here $P\ge Q$ and $P+Q=\alpha-2R<1$ at finite activity. Thus increasing the allowed filling cannot lower the bias, and $\beta_\alpha(s)\le\beta_1(s)$ for every $\alpha\le1$. Combining this with the uniform finite-rank limit gives

$$
\boxed{
\lim_{\substack{N\to\infty\\N\ {\rm even}}}\sup_{s\ge0}\beta_{N^2,N^2}(s)
=
\lim_{\substack{N\to\infty\\N\ {\rm even}}}
\sup_{\substack{0\le n\le N^2\\s\ge0}}\beta_{N^2,n}(s)
=\beta_*.
}
\tag{20}
$$

This covers all pair parameters and fillings depending on rank within the stated family. It does not claim that a power with $n>N^2$ can be assigned degree $N^2$ from the rank of its pair matrix at a single center; the polynomial degree is a global property.

## Radius-two scalar barrier

The [accepted actual Pauli normalization](core-interacting-band-quantum.md#normalization-and-pauli-decomposition) has ground bias $G_N=4Nx/\sqrt{N^2-1}$, tending to $4x$ along even ranks, and this family's center bias is $g_N=G_N\beta_{N^2,n}$. The scalar admissibility condition used here is the weaker, color-free part of [the joint color--potential support restriction](core-joint-color-potential-observation.md#consequence-for-actual-joint-distributions):

$$
2x^2U\ge\frac{81}{4}.
\tag{21}
$$

At $x=2$ it forces $U\ge81/32$, while (20) gives $\limsup_{\substack{N\to\infty\\N\ {\rm even}}}g_N\le8\beta_*=4.43995807528630\ldots$. For the degree-$k$ candidate, the required strict margin is $2(g-U)-121/(4x^2)>0$. The [compressed polynomial's isotropic optimization](core-compressed-pauli-polynomial.md#uniform-isotropic-optimization) charges $A_N=9/2+2k/d$ for degree $2k$. For degree $k$, the same degree term is $A_N=9/2+k/d\to11/2$, whose squared harmonic cost is $121/(4x^2)$. Instead,

$$
\boxed{
\limsup_{\substack{N\to\infty\\N\ {\rm even}}}\left[2(g_N-U)-\frac{121}{16}\right]
\le16\beta_*-\frac{202}{16}
<-3.74508.
}
\tag{22}
$$

The degree-budget conclusion is stronger than this fixed-filling calculation. Even granting every $n\le k$ seed the smaller ambient harmonic cost $81/(4x^2)$, the bound remains

$$
\boxed{
\limsup_{\substack{N\to\infty\\N\ {\rm even}}}\sup_{\substack{0\le n\le N^2\\s\ge0}}
\left[2(g_N-U)-\frac{81}{16}\right]
\le16\beta_*-\frac{162}{16}
<-1.24508.
}
\tag{23}
$$

Thus reducing the filling and its polynomial-degree cost cannot rescue this radius-two certificate. Adding a positive color contribution to the scalar barrier only increases the required energy bias. No actual color mean or variance is needed for this family-level conclusion.

The inequalities are thermodynamic no-go statements for the specified seed criterion. They are not assertions that every individual finite $N$ has the same maximum, that arbitrary color projection preserves its bias, or that an actual spectral state is excluded. Other polynomial families and separately controlled compressed constructions remain outside the result.

## Provenance

The unit entry was reread in full. The Pauli eigenvalue and pair-multiplicity data, ground-bias normalization, scalar barrier and proposed harmonic cost are the stated actual inputs. The finite coefficient law, uniform conditioned limit, unique optimizer, filling comparison and numerical interval bounds are derived here. A focused helper independently derived the stationarity curve and the finite-slot exchange/covariance argument. Exact symbolic substitution and rational endpoint signs were checked locally.

The Markdown style skill remains applied. Only this research unit and temporary calculations were used; no other research unit, forum or AGENTS2.md was accessed. No metadata or commit was changed. The original point-spectrum problem remains unresolved.
