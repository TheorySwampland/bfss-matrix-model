# Fixed-tail radiation tunnelling

Date: 2026-10-12. Status: exact free-channel coefficient and conormal identity, with a precise description of the additional actual BFSS estimate needed to use them. No interacting transmission lower bound or new absence theorem is proved. This is a new exploration, not an independent review.

The [uniform channel form](fixed-tail-channel-current.md) subsequently establishes the angular-uniform zero-trace estimate discussed below. Combining it with the all-angular free inverse and a compact Casimir barrier gives the separate [high-row resolvent theorem](fixed-tail-high-row-resolvent.md). That construction bypasses a nonzero-trace conormal comparison and makes no relative interacting transmission claim.

## Fixed-tail setting

Consider the ordinary family $\lambda=(n,b,m,r)$ with fixed lower rows, $m>4$, and $n\to\infty$. The [first-row threshold identity](first-row-threshold-stability.md) makes the threshold constant eventually on each fixed parity/sign subsequence. In a fixed internal energy window, the admitted center harmonic degrees have the form $\ell=n+O(1)$. Work at a fixed open channel energy difference $k^2/2=E-e_a>0$.

The existing finite point count below each fixed energy ceiling already has its own qualitative angular consequence. The purpose here is different: identify the exact size of the free exterior radiation coefficient, distinguish it from an absolute Feshbach error, and exhibit a much larger positive real conormal term that may support a quantitative route.

## Exact outgoing coefficient

Put

$$
L=\ell+3,\qquad x=kR.
$$

After $u=r^4f$, the free radial equation is

$$
-\frac12u''+\frac{L(L+1)}{2r^2}u-\frac{k^2}{2}u=0.
\tag{1}
$$

Its solution normalized by $h_L(kr)\sim e^{ikr}$ at infinity is the finite expression

$$
h_L(x)=e^{ix}\sum_{j=0}^{L}
\frac{i^j(L+j)!}{j!(L-j)!(2x)^j}.
\tag{2}
$$

For a unit radial Dirichlet value at $r=R$, the outgoing solution is $h_L(kr)/h_L(kR)$. Its outgoing amplitude is $1/h_L(x)$, and its flux-normalized transmission magnitude is

$$
d_L(k,R)=\sqrt{\frac{k}{2}}\,|h_L(kR)|^{-1}.
\tag{3}
$$

For fixed $x>0$ and $L\to\infty$, the large-order expansion of the two Bessel solutions, equivalently the finite expression (2), gives

$$
h_L(x)=i^L(2L-1)!!\,x^{-L}
\left[1+O_x(L^{-1})\right].
\tag{4}
$$

The magnitude refinement is $1+O(x^2/L)$ when $x$ stays in a fixed bounded interval. Stirling's formula gives

$$
(2L-1)!!
=\sqrt2\left(\frac{2L}{e}\right)^L
\left[1+O(L^{-1})\right].
$$

Consequently the exact free boundary coefficient has the asymptotic

$$
\boxed{
d_L(k,R)=\frac{\sqrt{k}}{2}
\left(\frac{e kR}{2L}\right)^L
\left[1+O_{kR}(L^{-1})\right].
}
\tag{5}
$$

In particular, at fixed $R$ and $k$, its logarithm is $-L\log L+O(L)$. This is smaller than every fixed exponential in $L$. It is never zero: the real Bessel solutions cannot vanish simultaneously, as their Wronskian is nonzero.

At a common wave number, bounded degree shifts change this scale only polynomially. For a fixed integer $q$,

$$
\frac{d_{L+q}(k,R)}{d_L(k,R)}
=\left(\frac{kR}{2L}\right)^q
\left[1+O_{kR,q}(L^{-1})\right].
\tag{6}
$$

Different fixed open wave numbers can instead give exponentially different coefficients through the factor $k^L$. Thus a simultaneous channel normalization must retain each actual channel energy.

For a compact radial source $g$, the exact free amplitude is

$$
a_L(g)=\frac{2}{h_L(kR)}\langle\phi_{L,k},g\rangle,
\tag{7}
$$

where $\phi_{L,k}(R)=0$ and $\phi_{L,k}'(R)=1$. Equation (5) identifies the boundary transmission factor in this formula; it does not make the source overlap nonzero or control its large-$L$ growth. In particular an arbitrary fixed source is not silently identified with a unit boundary value.

## Positive real conormal

The same exact solution has a real conormal contribution far larger than its radiation loss. The finite polynomial (2) obeys

$$
|h_L(x)|^2=P_L(x)
=\sum_{j=0}^{L}c_{L,j}x^{-2j},
\qquad
c_{L,j}=\frac{(L+j)!}{(L-j)!}
\frac{\binom{2j}{j}}{4^j}>0.
\tag{8}
$$

This identity follows by multiplying the finite expression in (2) by its conjugate and collecting even powers. Its leading coefficient is $c_{L,L}=[(2L-1)!!]^2$.

With the outward normal of the exterior directed toward decreasing $r$, the free conormal is

$$
\Lambda_{0,L}^+(E)=-\frac12\frac{\partial_rh_L(kr)}{h_L(kr)}\bigg|_{r=R}.
$$

The positive polynomial and the outgoing Wronskian give the exact identities

$$
\boxed{\begin{aligned}
\operatorname{Re}\Lambda_{0,L}^+(E)
&=\frac1{2R}\,
\frac{\sum_{j=0}^{L}j\,c_{L,j}x^{-2j}}{P_L(x)},\\
-\operatorname{Im}\Lambda_{0,L}^+(E)
&=\frac{k}{2P_L(x)}=d_L(k,R)^2.
\end{aligned}}
\tag{9}
$$

The real part is strictly positive for every finite $x>0$ and $L\ge1$. There is also a uniform barrier bound that does not require $x$ to remain fixed. Write $t_j=c_{L,j}x^{-2j}$ and regard $t_j/P_L$ as probability weights. The coefficient ratio is

$$
\frac{c_{L,j}}{c_{L,j-1}}
=(L+j)(L-j+1)\frac{2j-1}{2j}.
$$

Hence, for $1\le j\le L$,

$$
(L-j+1)t_{j-1}
=x^2\frac{2j}{(L+j)(2j-1)}t_j
\le\frac{2x^2}{L}t_j.
$$

Summing proves $L-\mathbb E[j]\le2x^2/L$. Therefore

$$
\boxed{
\frac{L}{2R}-\frac{(kR)^2}{LR}
\le\operatorname{Re}\Lambda_{0,L}^+(E)
\le\frac{L}{2R}.
}
\tag{10}
$$

In particular,

$$
\boxed{kR\le\frac L2
\quad\Longrightarrow\quad
\operatorname{Re}\Lambda_{0,L}^+(E)\ge\frac{L}{4R}.}
\tag{11}
$$

Thus, inside the centrifugal barrier, the Hermitian matching term is of order $L/R$ while its imaginary part can be of order $\exp[-2L\log L+O(L)]$. A route through the real matching form need not resolve the exponentially smaller flux.

## Actual error needed

The [global exterior Feshbach reduction](global-exterior-feshbach.md) controls the actual interaction $V_E$ on the zero-trace retained graph. The [near-threshold entry expansion](near-threshold-radiation-entry.md) uses it to bound an absolute radiation error by a geometric remainder. Neither statement provides a relative error after division by (5).

For example, an absolute error that is merely polynomially small in $n$ is much larger than $d_{n+O(1)}(k,R)$ at fixed $R,k$. A claim of nonzero interacting transmission by comparison with the free coefficient would require an estimate on a transmission-normalized map, schematically

$$
\|D_0^{-1}(T_{\rm actual}-T_0)\|<1,
\qquad D_0=\operatorname{diag}(d_{L_a}(k_a,R)),
\tag{12}
$$

on a specified open boundary subspace, with the free phases retained consistently. A bound on $\|T_{\rm actual}-T_0\|$ alone does not imply (12). Coupling to retained closed channels and the actual complementary reconstruction remain part of that map.

There are two concrete uniformity issues in the actual construction.

* The established global theorem fixes the ordinary reducing sum; it does not assert uniform constants as $n\to\infty$. The natural radial graph contains $\|u'\|^2+\|u\|^2+L(L+1)\|u/r\|^2$. Its equivalence with a plain radial $H^1$ graph has growing constants when $L/R$ grows. These angular factors cannot be dropped from a proposed uniform Feshbach estimate.
* The uniform $r^{-5/2}$ map is proved for zero-trace inputs. Its extension to nonzero boundary values has a bounded inner-collar term, without a uniform small estimate. Thus it does not yet control the difference between the actual conormal and the free conormal in (9). The actual fast boundary layer and its conormal contribution must be estimated.

The existing complementary weighted inverse also does not automatically permit a tunnelling weight with exponent proportional to $L$. Its coercive conjugation uses

$$
\operatorname{Re}\mathfrak a_{E,\varphi}[u]
=\mathfrak a_E[u]-\frac12\|\nabla\varphi\,u\|^2.
$$

For $\varphi\simeq L\log r$, using only the fixed complementary gap requires $L/R$ to be small compared with the square root of that gap. A deep fixed-radius barrier has the opposite scaling. Retaining additional angular coercivity might change this conclusion, but the fixed-gap estimate alone cannot be reinterpreted as a uniform large-$L$ tunnelling estimate.

Moving the interface beyond the turning radius can remove the free tunnelling factor at that interface. It moves the same propagation issue into the interior Poisson trace and does not supply a lower bound for the complete core radiation matrix.

## Remaining actual route

Equations (9)--(11) suggest a different quantitative target: prove that the actual exterior Hermitian conormal correction is $o(L/R)$ on the relevant retained boundary data, with the eliminated boundary component reconstructed. This is much weaker in scale than relative control of the flux in (12). Combined with an independently established positive interior matching form, such an estimate could make the complete Hermitian matching operator positive without estimating an exponentially small radiation singular value.

The completed deduction is the exact free coefficient (5), the positive real conormal bound (11), and the distinction between the two actual comparison estimates they require. The nonzero-trace conormal and fast boundary-layer estimate is not contained in the presently established Dirichlet $V_E$ map and remains to be proved before this route yields an interacting conclusion.
