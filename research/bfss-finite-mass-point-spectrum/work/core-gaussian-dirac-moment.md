# Exact Gaussian adjoint Clifford moment and scalar deficit

The Gaussian adjoint Clifford operator has explicit finite-rank moments through degree eight. A globally valid polynomial minorant of its absolute value then gives a uniform lower bound strong enough to make the instantaneous-fermion scalar quadratic expression negative on the native radius-two Gaussian. This is information about the scalar comparison obtained after discarding temporal fermion transport. It is not a negative energy state of the full BFSS operator.

These are batch-81 results, pending independent review. The exact moment formula and polynomial certificate are reproduced by [the integer-arithmetic script](core-gaussian-dirac-moment.py). No planar limit, sampled spectrum, spectral cap or new external premise is used. The companion [scalar-balance well](core-scalar-balance-well.md) supplies the separate bounded capped Dirichlet localization and a stronger penalized negative-offset result. No whole-space scalar heat semigroup is asserted here.

## Gaussian normalization and result

Let $N\ge2$, $d=N^2-1$, and let $Z_1,\ldots,Z_9$ be independent full Hermitian Gaussian matrices with covariance

$$
\mathbb E(Z_i)_{ab}(Z_j)_{cd}
=\frac vN\delta_{ij}\delta_{ad}\delta_{bc},
\qquad v>0.
\tag{1}
$$

The identity component has no adjoint action. Thus one may equivalently subtract the scalar trace from every $Z_i$. On $\mathbb C^{16}\otimes\operatorname{End}(\mathbb C^N)$ put

$$
\mathcal B=\sum_{i=1}^9\gamma_i\otimes\operatorname{ad}_{Z_i},
\qquad \operatorname{ad}_{Z_i}(X)=Z_iX-XZ_i,
\qquad \{\gamma_i,\gamma_j\}=2\delta_{ij}I_{16}.
\tag{2}
$$

The matrices $\mathcal B$ are Hermitian. Their identity-color sector is zero, so every strictly positive moment and the trace norm agree with the restriction to the traceless color space of dimension $d$. The exact normalized moments are

$$
\boxed{
\begin{aligned}
\frac{\mathbb E\operatorname{Tr}\mathcal B^2}{16d}&=18v,\\
\frac{\mathbb E\operatorname{Tr}\mathcal B^4}{16d}&=522v^2,\\
\frac{\mathbb E\operatorname{Tr}\mathcal B^6}{16d}&=18198v^3,\\
\frac{\mathbb E\operatorname{Tr}\mathcal B^8}{16d}
&=\left(707148+\frac{17064}{N^2}\right)v^4.
\end{aligned}
}
\tag{3}
$$

Consequently,

$$
\boxed{
\frac{\mathbb E\operatorname{Tr}|\mathcal B|}{16d\sqrt v}
\ge c_N:=\frac{175278473}{48228544}
-\frac{43055}{753571N^2}
\ge c_*:=\frac{174589593}{48228544}.
}
\tag{4}
$$

In particular,

$$
\boxed{
c_*-\frac{2777}{768}
=\frac{2408449}{578742528}>0.
}
\tag{5}
$$

The threshold in (5) is the exact one for the native radius-two scalar Gaussian calculation below. The lower bound retains every zero mode and is uniform down to rank two.

## Finite Wick formula

The following formula supplies a finite combinatorial proof of (3). Fix $p\in\{1,2,3,4\}$ and a pair partition $\pi$ of the ordered set $\{0,\ldots,2p-1\}$. Its $p$ pairs form the vertices of a crossing graph: pairs $(a,b)$ and $(c,e)$, written with their smaller endpoint first, are adjacent when $a<c<b<e$ or $c<a<e<b$. Define the integer

$$
w_\pi(q)=\sum_{\ell\in\{1,\ldots,q\}^p}
\prod_{\{j,k\}\in E(\pi)}
\left(2\mathbf1_{\{\ell_j=\ell_k\}}-1\right).
\tag{6}
$$

For each Gaussian pairing, the spatial label is common to the two members of each pair and is summed independently over nine values. Moving the equal Clifford generators together gives one minus sign for each crossing pair with different spatial labels, and no sign when those labels coincide. Hence its normalized spin trace, summed over labels, is exactly $w_\pi(9)$. Equal labels on different Gaussian pairs are allowed in (6); treating all pair labels as distinct would give an incorrect moment.

Expand every adjoint as $L_{Z_i}-R_{Z_i}$, where $L_ZX=ZX$ and $R_ZX=XZ$. A subset $R$ of the $2p$ positions specifies the right multiplications. Their sign is $(-1)^{|R|}$. The trace on $\operatorname{End}(\mathbb C^N)$ is the product of two ordinary color traces: the left positions appear in their original order, and the right positions appear in reverse order. Let $\sigma_R$ be the permutation whose cycles are these two ordered words, omitting each empty word, and let $e_R$ be the number of empty words. Wick contraction of the color indices gives

$$
\mathbb E\bigl[\operatorname{Tr}(\text{left word})
\operatorname{Tr}(\text{reversed right word})\bigr]_{\pi}
=v^pN^{\#\operatorname{cyc}(\sigma_R\pi)+e_R-p}.
\tag{7}
$$

Each covariance in (1) supplies $v/N$. The remaining independent color loops are the cycles of $\sigma_R\pi$. An empty trace contributes the additional factor $N$ recorded by $e_R$. This also covers the all-left and all-right terms without a separate convention for an empty permutation cycle.

Combining the spin and color sums proves

$$
\boxed{
\frac{\mathbb E\operatorname{Tr}\mathcal B^{2p}}{16v^p}
=\sum_{\pi\in\mathfrak P_2(2p)}w_\pi(9)
\sum_{R\subset\{0,\ldots,2p-1\}}
(-1)^{|R|}N^{\#\operatorname{cyc}(\sigma_R\pi)+e_R-p}.
}
\tag{8}
$$

There are respectively $1,3,15,105$ pairings. Grouping the finite terms in (8) by their power of $N$ gives the following integer table. A blank entry is zero.

| $p$ | Coefficient of $N^{-2}$ | Coefficient of $N^0$ | Coefficient of $N^2$ |
| --- | --- | --- | --- |
| $1$ | $0$ | $-18$ | $18$ |
| $2$ | $0$ | $-522$ | $522$ |
| $3$ | $0$ | $-18198$ | $18198$ |
| $4$ | $-17064$ | $-690084$ | $707148$ |

For the first three rows the polynomial is the last coefficient times $N^2-1$. The fourth row factors as

$$
707148N^2-690084-17064N^{-2}
=(N^2-1)(707148+17064N^{-2}).
\tag{9}
$$

Dividing (8) by $d$ proves (3). The accompanying script enumerates exactly the displayed pairings, Clifford labels and left/right words using integers; it then performs the normalization and certificate calculations with rational arithmetic. No floating-point sign is a premise. The rank-one raw polynomial vanishes in every row, as required by the trivial adjoint.

An independent normalization check is available at $N=2$ with only one spatial direction. Its two nonzero adjoint eigenvalues are $\pm\sqrt2$ times the radius of three independent Gaussians of variance $v/2$. The exact normalized moment is therefore

$$
\frac{\mathbb E\operatorname{Tr}\mathcal B^{2p}}{16d v^p}
=\frac23(2p+1)!!,
\qquad N=2,\quad q=1.
\tag{10}
$$

The same finite formula returns $2,10,70,630$ for $p=1,2,3,4$, agreeing with (10). This tests the color-loop and variance normalization against a direct three-variable Gaussian formula.

## Global absolute-value certificate

For every real $z\ge0$, define

$$
P(z)=\frac{
1176334640z-47542065z^2+1059144z^3-8720z^4
}{2604341376}.
\tag{11}
$$

The exact factorization, with $t=\sqrt z$, is

$$
\boxed{
\begin{aligned}
2604341376\,[t-P(t^2)]
={}&t(t-4)^2(2t-13)^2\\
&\times(2180t^3+45780t^2+342889t+963144).
\end{aligned}
}
\tag{12}
$$

Every factor on the right is nonnegative for $t\ge0$. Thus $P(z)\le\sqrt z$ on the entire half-line. No bounded spectral support or approximation error is needed. The contact points are $t=4$ and $t=13/2$; the certificate is simply a degree-four polynomial in $z$ with those two double contacts and a zero constant.

Apply (12) to $z=\mathcal B^2/v$, take the normalized traceless-color trace and Gaussian expectation, and insert (3). Direct rational arithmetic gives

$$
\frac{\mathbb E\operatorname{Tr}P(\mathcal B^2/v)}{16d}
=\frac{175278473}{48228544}
-\frac{43055}{753571N^2}.
\tag{13}
$$

The negative coefficient of the eighth moment is why its finite-rank correction must be retained. Since $N^{-2}\le1/4$, (13) proves (4), and a single rational subtraction proves (5). The zero identity-color sector contributes nothing to either side because $P(0)=0$.

For comparison, the second and fourth moments alone give only

$$
\frac{\mathbb E\operatorname{Tr}|\mathcal B|}{16d\sqrt v}
\ge\frac{18^{3/2}}{\sqrt{522}}
=\frac{18}{\sqrt{29}}.
\tag{14}
$$

This is the ordinary interpolation inequality in the joint Gaussian/spectral probability measure. It is sufficient for some other Gaussian variances, but it is below the radius-two threshold $2777/768$. The new sixth and eighth moments supply the strict improvement needed at that radius.

## Native scalar Gaussian consequence

Relate the calculation to the normalization of [the moving-fermion heat comparison](core-moving-fermion-heat.md). In the $9d$ real traceless coordinates, use the scalar Gaussian

$$
g_{N,v}(y)=\left(\frac d{2\pi v}\right)^{9d/4}
\exp\left(-\frac d{4v}|y|^2\right),
\qquad \|g_{N,v}\|_2=1,
\qquad h=d^{-1}.
\tag{15}
$$

Its probability density has coordinate variance $v/d$. Therefore $Z_i=\sqrt{d/N}\,y_i$ has the traceless part of the covariance (1), and the full GUE representation gives the same adjoint operator. The elementary Gaussian identities are

$$
\begin{aligned}
\mathbb E_g|y|^2&=9v,\\
\langle g,-h^2\Delta g\rangle&=\frac9{4v},\\
\mathbb E_g U(y)&=36v^2,
\qquad U(y)=\frac d{2N}\sum_{i<j}\|[y_i,y_j]\|_{\rm HS}^2.
\end{aligned}
\tag{16}
$$

For the last identity each independent pair contributes $2Nv^2/d$, and there are thirty-six pairs. The scalar ground magnitude of the full Yukawa factor is

$$
G(y)=\frac1{4d}\operatorname{Tr}|\mathcal B(y)|,
\qquad
\mathbb E_g G\ge4\sqrt v\,c_N.
\tag{17}
$$

At every positive native time $\beta=td$, the exact finite-Fock free energy satisfies $F_\beta(y)/\beta\ge2G(y)$, since $\log(2\cosh a)\ge|a|$. Consequently the finite Gaussian integral of the scalar quadratic expression obeys

$$
\begin{aligned}
\mathcal Q_{\mathrm{sc},\beta}[g]
&:=h^2\|\nabla g\|^2
+\int\left(2U-\beta^{-1}F_\beta\right)|g|^2\,dy\\
&\le\frac9{4v}+72v^2-8\sqrt v\,c_N.
\end{aligned}
\tag{18}
$$

All terms in this Gaussian integral are finite. At $v=4/9$, the mean squared native radius is four and the complete scalar bound is uniformly negative:

$$
\boxed{
\mathcal Q_{\mathrm{sc},\beta}[g_{N,4/9}]
\le\frac{2777}{144}-\frac{16}{3}c_*
=-\frac{2408449}{108514224}<0,
\qquad N\ge2,\quad\beta>0.
}
\tag{19}
$$

The Gaussian is not compactly supported, so (19) is not yet a statement about a chosen capped Dirichlet domain. It also does not posit a bounded whole-space scalar heat semigroup: the instantaneous scalar potential can be unbounded below along commuting directions. The useful conclusion is a strict, rank-uniform, finite-integral deficit available before a paid compact localization. The actual full fermion evolution still contains the temporal mismatch omitted by the scalar comparison. Nothing in (19) constructs a physical negative-energy state or an exact positive point eigenvalue.

## Provenance and reproduction

The exact own-unit entry was read in full. The Wick formula, integer moment table and global polynomial certificate are new calculations; a focused helper constructed and factored the absolute-value minorant. The full-Clifford normalization and native scalar comparison are the accepted own-unit inputs cited above. No other research unit, forum, partner material or AGENTS2.md was used. No shared metadata or commit was changed.

Run the exact certificate with `uv run research/bfss-finite-mass-point-spectrum/work/core-gaussian-dirac-moment.py`. It checks all four moment polynomials, the rank-one zero, the direct rank-two one-direction normalization, the integer factorization, the rational finite-rank correction and the radius-two margin. No previous certificate is rerun. These exact calculations verify the stated finite identities; the new mathematical conclusions remain pending independent review.
