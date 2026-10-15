# Free radial energy regularity

Date: 2026-10-16. Batch: 046. Status: explicit kernel estimates prove physical energy differentiability with asymmetric weights and a linear height estimate for compact free response. The unit [entry](../ENTRY.md) was read in full. Constants concern one fixed finite radial channel window and one bounded energy neighborhood. No independent review is claimed.

## Result

The free reference is the finite direct sum of its retained child and angular channels,

$$
K_0=\bigoplus_j\left(a_j+H_{\nu_j}\right),\qquad
H_\nu=-\frac12\partial_r^2+\frac{\nu^2-1/4}{2r^2},
\qquad r>R_0,
\tag{1}
$$

with the fixed Dirichlet boundary and $\nu=\ell+7/2$. Every admitted lower open channel remains in this sum. This is the scalar channel decomposition of the free reference, not a simultaneous diagonalization claim about a general pair of noncommuting matrix potentials. Set $X_b=H^1_b$ with Dirichlet trace and $Y_b=(X_{-b})^*$.

On each physical closed half-neighborhood of the energy interval, write $G_0^\pm(z)$ for the outgoing or incoming family. All comparisons below are on the same physical side. For

$$
s,q>\frac32,\qquad s+q>4,
\tag{2}
$$

the derivative exists in operator norm and is continuous through every retained threshold:

$$
\boxed{\partial_zG_0^\pm(z):Y_q\longrightarrow X_{-s}.}
\tag{3}
$$

More precisely, for every

$$
0<\alpha<\min\left\{1,s-\frac32,q-\frac32,
\frac{s+q-4}{2}\right\},
\tag{4}
$$

the derivative is $\alpha$-Hölder in this norm. In particular,

$$
\begin{aligned}
\|G_0(E\pm i\eta)-G_0^\pm(E)\|_{Y_q\to X_{-s}}
&\le C\eta,\\
\|\partial_zG_0(E\pm i\eta)-\partial_EG_0^\pm(E)\|_{Y_q\to X_{-s}}
&\le C_\alpha\eta^\alpha.
\end{aligned}
\tag{5}
$$

Thus the four-weight interaction route can use $q=4-s_0>11/4$, with $1<s_0<5/4$, and any $s\in(3/2,2)$ satisfying $s+q>4$. Alternatively the symmetric choice $s=q>2$ already proves $C^1$ regularity for compact-source free response. These conclusions do not differentiate the old inverse on $Y_{s_0}\to X_{-s_0}$.

## Exact kernel and its derivative bound

It suffices to prove the assertion for one channel, with $\zeta=z-a_j$ and $k=\sqrt{2\zeta}$ in the first quadrant on the upper physical side. Put $n=\nu-1/2=\ell+3\ge3$ and

$$
h_n(k,r)=e^{ikr}\sum_{j=0}^n
\frac{i^j(n+j)!}{2^j j!(n-j)!(kr)^j}.
\tag{6}
$$

This is the outgoing solution normalized to $e^{ikr}$ at infinity. Formula (6) is the finite half-integer Hankel formula, with its harmless constant phase removed; see [DLMF 10.49.1 and 10.49.6](https://dlmf.nist.gov/10.49). If $x=\min(r,t)$ and $y=\max(r,t)$, the exact Dirichlet kernel is

$$
G_\nu(\zeta;r,t)=\frac{i}{k}h_n(k,y)
\left[h_n(-k,x)-\frac{h_n(-k,R_0)}{h_n(k,R_0)}h_n(k,x)\right].
\tag{7}
$$

Indeed the two Jost solutions have Wronskian $2ik$, the bracket vanishes at $R_0$, and the derivative jump of (7) is $-2$. The denominator has no zero in the physical first quadrant: a zero in its interior or on the positive imaginary axis would produce an eigenfunction of the nonnegative self-adjoint Dirichlet operator at a nonphysical or negative energy; a positive real zero is excluded by the nonzero outgoing flux. The zero at $k=0$ in a cleared polynomial expression is removable in (7).

For $m=0,1,2$, uniformly on the fixed closed physical energy neighborhood,

$$
\boxed{
|\partial_\zeta^mG_\nu(\zeta;r,t)|
\le C_m x^{m+1}y^m.
}
\tag{8}
$$

Here is a direct proof which retains the threshold cancellation. Define the entire-in-$\zeta$ solutions

$$
\begin{aligned}
U_\zeta(r)&=r^{n+1}\,{}_0F_1(n+3/2;-\zeta r^2/2),\\
V_\zeta(r)&=r^{-n}\,{}_0F_1(1/2-n;-\zeta r^2/2),\\
c_\zeta&=U_\zeta(R_0)/V_\zeta(R_0),\qquad
F_\zeta=U_\zeta-c_\zeta V_\zeta,\\
\beta_\nu(\zeta)&=\frac{i\pi\zeta^\nu}{2^\nu\Gamma(\nu)\Gamma(\nu+1)}.
\end{aligned}
\tag{9}
$$

For $|k|R_0$ sufficiently small, all denominators below are bounded away from zero after their displayed normalization. The outgoing solution is proportional to $V_\zeta+\beta_\nu U_\zeta$, and the Wronskian $W(U,V)=-2\nu$ gives

$$
G_\nu(\zeta;r,t)=
\frac{F_\zeta(x)[V_\zeta(y)+\beta_\nu(\zeta)U_\zeta(y)]}
{\nu[1+\beta_\nu(\zeta)c_\zeta]}.
\tag{10}
$$

The power $\zeta^\nu$ uses the upper physical branch, with argument in $[0,\pi]$. In a bounded small-argument region, the series in (9) give

$$
|\partial_\zeta^j F_\zeta(x)|\le Cx^{n+1+2j},\qquad
|\partial_\zeta^j(V_\zeta+\beta_\nu U_\zeta)(y)|
\le Cy^{2j-n},\qquad j\le2.
\tag{11}
$$

The second estimate includes the differentiated branch term: $\nu>2$ and $|\zeta|y^2\lesssim1$ imply
$|\zeta|^{\nu-j}y^{n+1}\lesssim y^{2j-n}$. Derivatives of the denominator in (10) obey the corresponding bounds with $R_0$ in place of $y$.

There are three regions, with fixed overlap constants.

* If $|k|y\lesssim1$, differentiating (10) gives $C x^{n+1}y^{2m-n}$. This is at most $Cx^{m+1}y^m$, since $n\ge m$ and $x\le y$.
* If $|k|x\lesssim1\lesssim|k|y$, use (11) on the left factor and the finite outgoing expression (6) on the right. Restoring its normalization contributes $k^n$. Differentiation by $\partial_\zeta=k^{-1}\partial_k$ gives
  $$
  |\partial_\zeta^mG_\nu|
  \le Cx^{n+1}|k|^{n-2m}(1+|k|y)^m.
  $$
  The decaying outgoing exponential has magnitude at most one; the left small-argument region has bounded exponential magnitude. This is at most $Cx^{n+1}|k|^{n-m}y^m\le Cx^{m+1}y^m$.
* If $1\lesssim|k|x$, use (7). Its direct and reflected exponentials have lengths $y-x$ and $y+x-2R_0$, both nonnegative. The finite rational factors and their derivatives are bounded after the appropriate powers of $k$ are removed. Differentiating at most twice therefore gives $C|k|^{-m-1}y^m\le Cx^{m+1}y^m$.

These arguments cover a neighborhood of the channel opening. On a fixed energy set separated from that opening, the same finite formula has $|k|$ bounded below and no physical denominator zero, and gives the weaker bound $C(1+r+t)^m$, which also implies (8). This includes every lower open channel. All constants may depend on the fixed $R_0$, channel labels and bounded energy set. Reflection gives the incoming estimates.

## Weighted summation and form-dual input

The estimate for $m=1$ in (8) yields a weighted Hilbert–Schmidt kernel. On $r\le t$ its squared majorant is

$$
C r^{4-2s}t^{2-2q}.
\tag{12}
$$

Integration first in $t\ge r$ is finite if $q>3/2$; the remaining radial integral behaves as $\int^\infty r^{7-2s-2q}\,dr$, and is finite if $s+q>4$. On $t\le r$ the same argument requires $s>3/2$. Consequently

$$
\partial_zG_0(z):L^2_q\longrightarrow L^2_{-s}
\tag{13}
$$

is uniformly bounded under (2). Pointwise continuity of the differentiated exact kernel and this integrable majorant prove norm continuity, including the opening.

For the quantitative modulus, join $z,w$ by their straight segment on one closed physical side. Interpolation of the $m=1$ bound with the integrated $m=2$ bound gives

$$
|G_0'(z;r,t)-G_0'(w;r,t)|
\le C_\alpha|z-w|^\alpha x^{2+\alpha}y^{1+\alpha}.
\tag{14}
$$

The same integration requires $s,q>3/2+\alpha$ and $s+q>4+2\alpha$, exactly (4). The corresponding $m=0$ estimate proves boundedness of $G_0:L^2_q\to L^2_{-s}$ if $s,q>1/2$ and $s+q>2$. Under (2), integrating (13) also gives its Lipschitz modulus.

To pass to the actual form scales without taking distributional mixed derivatives of the Green kernel, fix $B=K_0+c>0$, with $c$ sufficiently large for the two chosen weights. Weighted coercivity and ordinary elliptic regularity give

$$
B^{-1}:Y_q\to L^2_q,\qquad
B^{-1}:L^2_{-s}\to X_{-s}.
\tag{15}
$$

For completeness, conjugation by $r^b$ changes the real part of the kinetic form by only $-b^2/(2r^2)$, which is absorbed by increasing $c$ on the fixed exterior. Bounded truncated weights justify the argument. The Dirichlet form trace is preserved.

Put $a=z+c$. The exact algebraic identities are

$$
\begin{aligned}
B G_0(z) B&=B+aI+a^2G_0(z),\\
G_0'(z)&=B^{-1}\bigl[I+2aG_0(z)+a^2G_0'(z)\bigr]B^{-1}.
\end{aligned}
\tag{16}
$$

On the right side of the second identity the resolvent and derivative are the already controlled $L^2$ kernels. Initially (16) holds off the real spectrum on test vectors; the weighted estimates extend it to (3). Applying the same identity to differences transfers (14). Integrating this continuous derivative transfers the operator-norm differentiability itself and proves (5). No high power of $K_0$ is commuted through a weight or its boundary domain.

## Compact response and the old symmetric obstruction

For fixed compact form-dual columns $S:\mathbb C^d\to Y_q$, every finite $q$ is allowed. Taking $s=q>2$ in (3) proves

$$
S^*G_0^\pm(E)S\ \text{is }C^1,\qquad
\|S^*G_0(E\pm i\eta)S-S^*G_0^\pm(E)S\|\le C_S\eta.
\tag{17}
$$

Rapidly decaying columns obey the same statement. If the columns depend holomorphically on energy with uniform weighted bounds, keep the response $S(\bar z)^*G_0(z)S(z)$ and differentiate both column factors as well.

The exact local expansion (10) explains why compact response has much better regularity than the old weighted operator. It can be rewritten as

$$
G_\nu(\zeta;r,t)=\frac1\nu F_\zeta(x)V_\zeta(y)
+\frac{\beta_\nu(\zeta)}{\nu[1+\beta_\nu(\zeta)c_\zeta]}
F_\zeta(r)F_\zeta(t).
\tag{18}
$$

At the opening, $F_0(r)=r^{\nu+1/2}-R_0^{2\nu}r^{1/2-\nu}$. The nonanalytic term begins at $\zeta^\nu$, while the first energy derivative is entirely in the analytic term. For compact ordinary source functions it also has the convergent kernel representation

$$
\partial_\zeta G_\nu(0;r,t)
=\int_{R_0}^\infty G_\nu(0;r,u)G_\nu(0;u,t)\,du.
\tag{19}
$$

For form-dual compact sources, (17) follows directly from (15)–(16). There is also an exact local justification for differentiating (18). Choose $b$ beyond the source supports and let $R^D_{[R_0,b]}(\zeta)$ be the finite-interval Dirichlet inverse. Near zero it is analytic from $H^{-1}$ to $H^1_0$, and $F_\zeta(b)\ne0$. On the source collar,

$$
G_\nu(\zeta)=R^D_{[R_0,b]}(\zeta)
+\left[\frac{V_\zeta(b)}{\nu F_\zeta(b)}
+\frac{\beta_\nu(\zeta)}{\nu[1+\beta_\nu(\zeta)c_\zeta]}\right]
F_\zeta\otimes F_\zeta.
$$

After compact source cutoffs, the last factors are analytic $H^1_0$ test vectors. This proves the first-derivative assertion directly for compact form-dual data. The diagonal kernel jump in the resolvent is energy independent and creates no additional first-derivative singularity. A noncompact source is handled by (3), not by pairing it against the growing $F_0$ without additional moment assumptions.

For comparison, the same kernel interpolation at order zero gives

$$
\boxed{
\|G_0(z)-G_0(w)\|_{Y_b\to X_{-b}}
\le C_\alpha|z-w|^\alpha,
\qquad 1<b<2,\quad 0<\alpha<b-1.
}
\tag{20}
$$

Indeed the pointwise bound is $C|z-w|^\alpha x^{1+\alpha}y^\alpha$, and its weighted square is integrable precisely for the displayed strict range. This also gives the corresponding $|\operatorname{Im}z|^\alpha$ height bound.

The threshold prevents a derivative in those small symmetric spaces. In one opening channel take smooth sources on $r\asymp L$, normalized in $Y_b$, and compare $\zeta=-L^{-2}$ with $0$. Under $r=Lx$, the exact inverse kernel scales by $L$, while the boundary becomes $R_0/L$. On a fixed annulus in $x$ the latter tends to the regular-origin Bessel problem. Its kernels at $-1$ and $0$ differ nontrivially. The resulting pairing therefore has size bounded below by

$$
cL^{2-2b}=c|\zeta|^{b-1}.
\tag{21}
$$

One can use source columns $L^{-b-1/2}f(r/L)$ and $L^{-b-1/2}g(r/L)$ with fixed smooth annular $f,g$; their $Y_b$ norms stay bounded. Dividing (21) by $|\zeta|$ diverges for $b<2$. Thus no exponent greater than $b-1$, and no bounded threshold derivative, is possible in that scale. At $b=2$ scaling also obstructs operator-norm convergence of the difference quotient to the pointwise derivative: the rescaled difference between the quotient at $-1$ and the derivative at $0$ is nonzero and has constant size. No endpoint norm differentiability is asserted.

The estimate needed for an actual interacting compact response is (3), applied to the improved source produced by the four-weight interaction, together with an actual invertible interacting factor. The present note supplies this free input and its physical height modulus; it does not by itself prove invertibility, remove a physical eigenpole, or continue an interacting threshold germ.
