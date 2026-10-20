# Degree-four incompatible-tree bound

This note supplies one explicit scalar input for the rank-three construction in [degree-four physical core current](degree-four-physical-core-current.md). It bounds the two incompatible trees inside one binary tube, uniformly in the bounded-current parameter. It does not establish the compatible-tree margin or evaluate the physical reconstruction and source constants.

The profile is the one in [convex normal radius floor](convex-normal-radius-floor.md), equations (5)–(8), with the bump specified in [positive cluster plateau current](positive-cluster-plateau-current.md). The adaptive tree weight and remainder are those of [fixed-rank Mellin plateau current](fixed-rank-mellin-plateau-current.md).

## Bound

Use the orthonormal Jacobi variables \(x,y\in\mathbb R^9\) for the \(12\mid3\) tube, and put
\[
r=|y|,\qquad s=|x|,\qquad t=s/r,\qquad 0\le t\le\delta\le\tfrac18.
\]
The exact pair radii are
\[
\rho_{12}=s,\qquad
\rho_{13}=\left|\frac{x+\sqrt3\,y}{2}\right|,\qquad
\rho_{23}=\left|\frac{x-\sqrt3\,y}{2}\right|,\qquad
\rho=(r^2+s^2)^{1/2}.
\]
Define
\[
\begin{aligned}
K&=q^2=r^2\bigl(1+2H(t)\bigr),&
h&=(1+q/L)^{-3},&
U&=\Psi_L(q),&
\Psi_L'(q)&=q^3h,\\
w_j&=\rho^{-9/2}\rho_j^{-9/2},&
W_j&=w_jh^{-1/2},&
W&=W_{12}+W_{13}+W_{23},&
\pi_j&=W_j/W,
\end{aligned}
\tag{1}
\]
where \(L>0\) is independent of the logarithmic profile length \(\ell\). For any positive weight \(V\), let
\[
\mathcal R_V[U]
=-V^{-1}\operatorname{div}(\operatorname{Hess}U\,\nabla V)
-\tfrac14\Delta^2U.
\tag{2}
\]
The contribution being bounded is
\[
\mathcal C_{\mathrm{inc}}
=\pi_{13}\mathcal R_{W_{13}}[U]
+\pi_{23}\mathcal R_{W_{23}}[U].
\tag{3}
\]
The full remainder is exactly
\(\mathcal R_W[U]=\pi_{12}\mathcal R_{W_{12}}[U]+\mathcal C_{\mathrm{inc}}\).

Assume the floor profile satisfies its stated bounds
\[
0\le b=H'\le t,\qquad
\tfrac12t^2\le H\le\tfrac12\delta^2,\qquad
1\le m\le4,\qquad
|Dm|,|D^2m|\le1,
\tag{4}
\]
on its untrimmed part, where \(D=t\partial_t\) and \(b'=mb/t\). On the flat start, use \(b=\beta t^4\theta(t/\eta)\), \(2\eta<a=\delta e^{-\ell}\), and \(\beta a^3\le1\). Then the explicit bound is
\[
\boxed{\displaystyle
\mathcal C_{\mathrm{inc}}
\ge-200000000\,h
\left(\delta^{5/2}+\delta^{9/2}
+\beta\eta\,\delta^{9/2}\right).}
\tag{5}
\]
The stronger separate bounds proved below are
\[
\begin{array}{ll}
t\ge2\eta:
&\displaystyle\mathcal C_{\mathrm{inc}}
\ge-864000\,h\,\delta^{5/2},\\[2mm]
0\le t\le2\eta:
&\displaystyle\mathcal C_{\mathrm{inc}}
\ge-h\left(6600000\,\delta^{9/2}
+186000000\,\beta\eta\,\delta^{9/2}\right).
\end{array}
\tag{6}
\]
These include the endpoint \(t=0\) by continuity after factoring the compatible weight. No unknown profile constant occurs in (5).

## Profile derivative

Write
\[
\mathfrak b(v)=
\begin{cases}
\exp[-1/(v(1-v))],&0<v<1,\\
0,&\text{otherwise},
\end{cases}
\quad
I=\int_0^1\mathfrak b(v)\,dv,
\quad
\theta(z)=I^{-1}\int_{-\infty}^{z-1}\mathfrak b(v)\,dv.
\tag{7}
\]
The interval \([1/3,2/3]\) gives \(I\ge e^{-9/2}/3\). With \(X=[v(1-v)]^{-1}\ge4\),
\[
|\mathfrak b|\le e^{-4},\qquad
|\mathfrak b'|\le X^2e^{-X}\le16e^{-4},\qquad
|\mathfrak b''|\le(X^4+2X^3+2X^2)e^{-X}
\le416e^{-4}.
\]
Consequently,
\[
\|\theta'\|_\infty\le5,\qquad
\|\theta''\|_\infty\le80,\qquad
\|\theta'''\|_\infty\le2060.
\tag{8}
\]
For the logarithmic switch \(\chi(v)=1-\theta(v+1)\), the same first and second derivative bounds apply. In particular \(\ell\ge60\) implies
\[
|Dm|\le15/\ell<1,\qquad
|D^2m|\le240/\ell^2<1.
\tag{9}
\]

On the untrimmed part, direct differentiation gives
\[
\begin{aligned}
b'&=m\,b/t,\\
b''&=\bigl(m(m-1)+Dm\bigr)b/t^2,\\
b'''&=\bigl(m(m-1)(m-2)+3(m-1)Dm+D^2m\bigr)b/t^3.
\end{aligned}
\]
Thus the bounds used below are
\[
|b'|\le4,\qquad |b''|\le13/t,\qquad |b'''|\le34/t^2.
\tag{10}
\]
They also hold on the untrimmed quartic interval \(2\eta\le t\le a\).

On the flat start, \(z=t/\eta\le2\) and
\[
\begin{aligned}
b'&=\beta t^3(4\theta+z\theta'),\\
b''&=\beta t^2(12\theta+8z\theta'+z^2\theta''),\\
b'''&=\beta t(24\theta+36z\theta'
+12z^2\theta''+z^3\theta''').
\end{aligned}
\]
Equation (8) therefore gives
\[
|b'|\le14\beta t^3,\qquad
|b''|\le412\beta t^2,\qquad
|b'''|\le20704\beta t.
\tag{11}
\]
Here \(\beta t^3\le\beta a^3\le1\). We write \(B=\beta\eta\) below; no upper bound on \(B\) is needed for (5).

## Potential derivative

All derivative norms are real Fréchet multilinear operator norms in the full eighteen-dimensional Euclidean space. Normalize \(r=1\). This entails no loss: simultaneous spatial scaling replaces \(L\) by \(L/r\), while \(\mathcal R/h\) has degree zero.

Let \(T(r,s)=r^2H(s/r)\), so \(K=r^2+2T\). At \(r=1\),
\[
\begin{array}{lll}
T_s=b,&T_r=2H-tb,\\
T_{ss}=b',&T_{rs}=b-tb',&
T_{rr}=2H-2tb+t^2b',\\
T_{sss}=b'',&T_{rss}=-tb'',&
T_{rrs}=t^2b'',\quad T_{rrr}=-t^3b'',\\
T_{ssss}=b''',&
T_{rsss}=-b''-tb''',&
T_{rrss}=2tb''+t^2b''',\\
T_{rrrs}=-3t^2b''-t^3b''',&
T_{rrrr}=4t^3b''+t^4b'''.
\end{array}
\tag{12}
\]
For the Euclidean norm \(R=|v|\), the derivative bounds needed in this calculation are
\[
\|DR\|\le1,\quad
\|D^2R\|\le R^{-1},\quad
\|D^3R\|\le3R^{-2},\quad
\|D^4R\|\le15R^{-3}.
\tag{13}
\]
For example, decomposing each argument into its radial and perpendicular parts writes \(D^3R\) as a sum of three terms, and \(D^4R\) as six terms of coefficient two and three terms of coefficient minus one. This proves the last two bounds without a dimension factor.

Equations (10)–(13) give the following block bounds. A string such as \(xxy\) specifies the differentiated vector blocks; permutations give the same bound.

| Derivative of \(K\) | Untrimmed part | Flat start |
|---|---:|---:|
| \(xxx\) | \(56/t\) | \(914\beta t^2\) |
| \(xxy\) | \(36\) | \(854\beta t^3\) |
| \(xyy\) | \(36t\) | \(854\beta t^4\) |
| \(yyy\) | \(80\delta^2\) | \(12\delta^2+926\beta t^5\) |
| \(xxxx\) | \(374/t^2\) | \(46802\beta t\) |
| \(xxxy\) | \(202/t\) | \(44794\beta t^2\) |
| \(xxyy\) | \(182\) | \(44734\beta t^3\) |
| \(xyyy\) | \(254t\) | \(46442\beta t^4\) |
| \(yyyy\) | \(598\delta^2\) | \(60\delta^2+50158\beta t^5\) |

For clarity, the \(xxxx\) entry follows from
\[
2\left(
|b'''|+\frac{6|b''|}{t}
+\frac{15|b'|}{t^2}+\frac{15b}{t^3}
\right).
\tag{14}
\]
The mixed entries follow from the corresponding partial derivatives in (12), using (13) in each vector block.

For a unit full-space argument \(v=(v_x,v_y)\), one has \(|v_x|+|v_y|\le\sqrt2\). Thus the largest block bound is multiplied by at most \(2^{j/2}\) for the \(j\)-th full derivative. Also,
\[
1\le K\le65/64,\qquad \|DK\|\le3.
\]
The Hessian block bounds on the untrimmed part are \(8,10t,2+14\delta^2\) for \(xx,xy,yy\), respectively; on the flat start they are \(28,30t,2+34\delta^2\). The corresponding two-by-two row bounds suffice for the Hessian norm. The resulting full derivative bounds are
\[
\begin{array}{c|cc}
&\text{untrimmed part}&\text{flat start}\\ \hline
\|DK\|&3&3\\
\|D^2K\|&10&40\\
\|D^3K\|&160/t&1+700B\\
\|D^4K\|&1500/t^2&4+375000B.
\end{array}
\tag{15}
\]
For the flat third derivative, the table gives
\[
\|D^3K\|\le36\delta^2+2742\beta t^2
\le1+700B,
\]
using \(t\le2\eta\) and \(\eta<\delta/2\le1/16\). For the fourth derivative it gives
\[
\|D^4K\|\le240\delta^2+187208\beta t
\le4+375000B.
\]

Now set \(F_L(K)=\Psi_L(\sqrt K)\) and \(\tau=q/(L+q)\in(0,1)\). Differentiation at fixed \(L\) gives
\[
\begin{aligned}
F_L'&=\tfrac12hK,\\
F_L''&=h\left(\tfrac12-\tfrac34\tau\right),\\
F_L'''&=hK^{-1}\left(-\tfrac98\tau+\tfrac32\tau^2\right),\\
F_L''''&=hK^{-2}\left(\tfrac9{16}\tau+\tfrac94\tau^2-\tfrac{15}4\tau^3\right).
\end{aligned}
\tag{16}
\]
On the normalized tube these imply
\[
|F_L'|\le h,\quad |F_L''|\le h/2,\quad
|F_L'''|\le3h,\quad |F_L''''|\le7h.
\tag{17}
\]
Writing \(K_j=\|D^jK\|\), the chain rule yields
\[
\begin{aligned}
\|D^2U\|/h&\le\tfrac12K_1^2+K_2,\\
\|D^3U\|/h&\le3K_1^3+\tfrac32K_1K_2+K_3,\\
\|D^4U\|/h&\le7K_1^4+18K_1^2K_2
+\tfrac32K_2^2+2K_1K_3+K_4.
\end{aligned}
\tag{18}
\]
Substitution of (15) gives the numerical bounds
\[
\begin{array}{c|cc}
&\text{untrimmed part}&\text{flat start}\\ \hline
\|D^2U\|/h&15&45\\
\|D^3U\|/h&180/t&262+700B\\
\|D^4U\|/h&1700/t^2&10000+380000B.
\end{array}
\tag{19}
\]

## Weight derivative

For either incompatible pair, the linear map defining its nine-dimensional pair vector has operator norm one, and
\[
\rho_j\ge(\sqrt3-t)/2\ge4/5,\qquad \rho\ge1.
\]
Therefore
\[
|\nabla\log w_j|
\le\tfrac92(1+\tfrac54)=\tfrac{81}8,
\qquad
\|D^2\log w_j\|
\le\tfrac92(1+\tfrac{25}{16})=\tfrac{369}{32}.
\tag{20}
\]
Since \(q=\sqrt K\), (15) gives
\[
|\nabla q|\le\tfrac32,\qquad
\|D^2q\|\le\tfrac12K_2+\tfrac94.
\]
The added logarithm is
\(\log(h^{-1/2})=\tfrac32\log(1+q/L)\). Its first derivative has norm at most \(9/4\), and its Hessian has norm at most
\[
\tfrac32\left(\frac{\|D^2q\|}{q}
+\frac{|\nabla q|^2}{q^2}\right).
\]
Thus both incompatible adaptive weights obey
\[
\begin{array}{c|cc}
&\text{untrimmed part}&\text{flat start}\\ \hline
|\nabla\log W_j|&13&13\\
\|D^2\log W_j\|&26&49\\
\|W_j^{-1}D^2W_j\|&195&218.
\end{array}
\tag{21}
\]
The last row uses
\(W_j^{-1}D^2W_j=D^2\log W_j+\nabla\log W_j\otimes\nabla\log W_j\).

## Remainder and tree ratio

Expanding (2), and using \(\operatorname{div}(\operatorname{Hess}U)=\nabla\Delta U\), gives
\[
\mathcal R_{W_j}[U]
=-\operatorname{tr}\!\left(\operatorname{Hess}U\,
\frac{D^2W_j}{W_j}\right)
-\nabla\Delta U\cdot\nabla\log W_j-\tfrac14\Delta^2U.
\]
In dimension eighteen,
\[
|\nabla\Delta U|\le18\|D^3U\|,\qquad
|\Delta^2U|\le324\|D^4U\|.
\]
On the untrimmed part, (19)–(21) imply
\[
\begin{aligned}
|\mathcal R_{W_j}[U]|/h
&\le18\cdot15\cdot195
+18\cdot\frac{180}{t}\cdot13
+81\cdot\frac{1700}{t^2}\\
&=52650+\frac{42120}{t}+\frac{137700}{t^2}
\le\frac{144000}{t^2}.
\end{aligned}
\tag{22}
\]
On the flat start, they imply
\[
\begin{aligned}
|\mathcal R_{W_j}[U]|/h
&\le18\cdot45\cdot218
+18\cdot13(262+700B)
+81(10000+380000B)\\
&=1047888+30943800B
\le1100000+31000000B.
\end{aligned}
\tag{23}
\]

The adaptive factor is common to all three trees and cancels from their ratios. Hence
\[
\pi_{13}+\pi_{23}
\le\frac{w_{13}+w_{23}}{w_{12}}
\le2(5t/4)^{9/2}\le6t^{9/2}.
\tag{24}
\]
Multiplying (22) and (23) by (24) proves (6), and then (5). The estimate is uniform in \(L>0\) and includes the normalized cutoff limits by continuity. It also records the separate useful bound
\[
\pi_{12}\ge1-6\delta^{9/2}.
\tag{25}
\]

## Specified parameter

The proposed choice
\[
\ell=64,\qquad
\delta=10^{-12},\qquad
\beta=\delta^{-3}e^{96},\qquad
\eta=10^{-20}/\beta
\tag{26}
\]
satisfies every assumption above. Indeed, symmetry of the bump gives
\(\int_0^1\chi=1/2\), so the floor formula gives precisely
\(\beta=\delta^{-3}e^{3\ell/2}\). For \(a=\delta e^{-64}\),
\[
\beta a^3=e^{-96}<1,\qquad
\frac{2\eta}{a}=2\cdot10^{-44}e^{-32}<1,\qquad
\beta\eta=10^{-20}.
\]
The logarithmic derivative bounds follow from (9), and \(\delta<1/8\). In particular (5) gives the fully explicit normalized loss
\[
\mathcal C_{\mathrm{inc}}/h
\ge-2\cdot10^8(10^{-30}+10^{-54}+10^{-74})
>-2.1\cdot10^{-22},
\tag{27}
\]
while \(\pi_{12}\ge1-6\cdot10^{-54}\).

This is only the incompatible-tree input to \(c_4\). The compatible-tree lower bound must still be combined with (25) and (27), and the physical core estimate additionally uses its own reconstruction, source, onset and local-core budgets.
