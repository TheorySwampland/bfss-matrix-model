# Quintic-floor incompatible-tree bound

This note gives the explicit incompatible-tree input for the quintic normal-floor improvement of [degree-four physical core current](degree-four-physical-core-current.md). It uses the derivative method of [degree-four incompatible-tree bound](degree-four-incompatible-tree-bound.md), with new profile bounds. The degree-four potential, adaptive regularization and three-tree weight are unchanged; “quintic” refers to the inner normal derivative \(b=H'\).

The original radius-floor construction is in [convex normal radius floor](convex-normal-radius-floor.md), and the fixed smooth switch is specified in [positive cluster plateau current](positive-cluster-plateau-current.md). Convexity and matching for the modified floor, and its compatible-tree contribution, are separate inputs. This note supplies only the incompatible-tree scalar bound.

## Statement

In the \(12\mid3\) tube use \(x,y\in\mathbb R^9\) and
\[
r=|y|,\qquad s=|x|,\qquad t=s/r,\qquad
0\le t\le\delta\le\tfrac18.
\]
Set
\[
\begin{aligned}
\rho&=(r^2+s^2)^{1/2},&
\rho_{12}&=s,&
\rho_{13}&=\left|\frac{x+\sqrt3\,y}{2}\right|,&
\rho_{23}&=\left|\frac{x-\sqrt3\,y}{2}\right|,\\
K&=q^2=r^2(1+2H(t)),&
h&=(1+q/L)^{-3},&
U&=\Psi_L(q),&
\Psi_L'(q)&=q^3h.
\end{aligned}
\tag{1}
\]
Here \(L>0\) is the bounded-current parameter, distinct from the logarithmic floor length \(\ell\). For \(j\in\{12,13,23\}\), put
\[
w_j=\rho^{-9/2}\rho_j^{-9/2},\qquad
W_j=w_jh^{-1/2},\qquad
W=\sum_jW_j,\qquad \pi_j=W_j/W.
\]
The remainder and its incompatible contribution are
\[
\begin{aligned}
\mathcal R_V[U]
&=-V^{-1}\operatorname{div}(\operatorname{Hess}U\,\nabla V)
-\tfrac14\Delta^2U,\\
\mathcal C_{\mathrm{inc}}
&=\pi_{13}\mathcal R_{W_{13}}[U]
+\pi_{23}\mathcal R_{W_{23}}[U].
\end{aligned}
\tag{2}
\]
Thus \(\mathcal R_W[U]=\pi_{12}\mathcal R_{W_{12}}[U]+\mathcal C_{\mathrm{inc}}\) exactly.

Assume
\[
0\le b=H'\le t,\qquad
\tfrac12t^2\le H\le\tfrac12\delta^2.
\tag{3}
\]
On the untrimmed part use \(b'=mb/t\), where
\[
1\le m\le5,\qquad |Dm|\le\tfrac52,\qquad |D^2m|\le5,
\qquad D=t\partial_t.
\tag{4}
\]
Below \(2\eta<a=\delta e^{-\ell}\), use
\[
b(t)=\beta t^5\theta(t/\eta),\qquad
\beta a^4\le1,\qquad B=\beta\eta^2.
\tag{5}
\]
Then, uniformly in \(L>0\),
\[
\boxed{\displaystyle
\mathcal C_{\mathrm{inc}}
\ge-400000000\,h
\left(\delta^{5/2}+\delta^{9/2}
+B\delta^{9/2}\right).}
\tag{6}
\]
The separate, stronger estimates are
\[
\begin{array}{ll}
t\ge2\eta:
&\displaystyle\mathcal C_{\mathrm{inc}}
\ge-1464000\,h\,\delta^{5/2},\\[2mm]
0\le t\le2\eta:
&\displaystyle\mathcal C_{\mathrm{inc}}
\ge-h\left(6600000+396000000B\right)\delta^{9/2}.
\end{array}
\tag{7}
\]
The coefficient in (6) is fully numerical. No unevaluated switch-derivative constant remains.

## Profile derivative

Use the fixed switch
\[
\mathfrak b(v)=
\begin{cases}
e^{-1/(v(1-v))},&0<v<1,\\
0,&\text{otherwise},
\end{cases}
\qquad
\theta(z)=\frac{\int_{-\infty}^{z-1}\mathfrak b(v)\,dv}
{\int_0^1\mathfrak b(v)\,dv},
\qquad
\chi(v)=1-\theta(v+1).
\tag{8}
\]
The explicit bounds established from this formula in [the degree-four bound](degree-four-incompatible-tree-bound.md) are
\[
\|\theta'\|_\infty\le5,\qquad
\|\theta''\|_\infty\le80,\qquad
\|\theta'''\|_\infty\le2060.
\tag{9}
\]
They follow from \(\int_0^1\mathfrak b\ge e^{-9/2}/3\), together with the bounds \(e^{-4},16e^{-4},416e^{-4}\) for \(\mathfrak b,\mathfrak b',\mathfrak b''\).

For \(m=1+4\chi(\log(t/a)/\ell)\), taking \(\ell=8\) gives exactly
\[
|Dm|\le4\cdot5/8=\tfrac52,\qquad
|D^2m|\le4\cdot80/8^2=5.
\tag{10}
\]
On the untrimmed part,
\[
\begin{aligned}
b'&=m\,b/t,\\
b''&=\bigl(m(m-1)+Dm\bigr)b/t^2,\\
b'''&=\bigl(m(m-1)(m-2)+3(m-1)Dm+D^2m\bigr)b/t^3.
\end{aligned}
\]
Equations (3)–(4) therefore give
\[
|b'|\le5,\qquad |b''|\le23/t,\qquad |b'''|\le95/t^2.
\tag{11}
\]
These include the untrimmed inner power \(b=\beta t^5\).

On the flat start, with \(z=t/\eta\le2\),
\[
\begin{aligned}
b'&=\beta t^4(5\theta+z\theta'),\\
b''&=\beta t^3(20\theta+10z\theta'+z^2\theta''),\\
b'''&=\beta t^2(60\theta+60z\theta'
+15z^2\theta''+z^3\theta''').
\end{aligned}
\]
Using (9),
\[
|b'|\le15\beta t^4,\qquad
|b''|\le440\beta t^3,\qquad
|b'''|\le21940\beta t^2.
\tag{12}
\]
Also \(\beta t^4\le\beta a^4\le1\). No bound on \(B\) is required until the specified parameter is substituted.

## Potential derivative

All norms below are real Fréchet multilinear operator norms on the full eighteen-dimensional Euclidean space. Normalize \(r=1\). Simultaneous scaling replaces \(L\) by \(L/r\); the quotient \(\mathcal R/h\) has degree zero, so this normalization preserves the required uniform bound.

Let \(T(r,s)=r^2H(s/r)\), so \(K=r^2+2T\). At \(r=1\), the scalar partial derivatives used here are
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
\tag{13}
\]
The Euclidean norm \(R=|v|\) obeys
\[
\|DR\|\le1,\qquad
\|D^2R\|\le R^{-1},\qquad
\|D^3R\|\le3R^{-2},\qquad
\|D^4R\|\le15R^{-3}.
\tag{14}
\]
Applying (11)–(14) gives the following new block bounds. A string such as \(xxy\) identifies the vector blocks differentiated, and permutations have the same bound.

| Derivative of \(K\) | Untrimmed part | Flat start |
|---|---:|---:|
| \(xxx\) | \(82/t\) | \(976\beta t^3\) |
| \(xxy\) | \(58\) | \(912\beta t^4\) |
| \(xyy\) | \(58t\) | \(912\beta t^5\) |
| \(yyy\) | \(106\delta^2\) | \(12\delta^2+988\beta t^6\) |
| \(xxxx\) | \(646/t^2\) | \(49640\beta t^2\) |
| \(xxxy\) | \(410/t\) | \(47496\beta t^3\) |
| \(xxyy\) | \(386\) | \(47432\beta t^4\) |
| \(xyyy\) | \(502t\) | \(49256\beta t^5\) |
| \(yyyy\) | \(950\delta^2\) | \(60\delta^2+53220\beta t^6\) |

For example, the \(xxxx\) block is bounded by
\[
2\left(
|b'''|+\frac{6|b''|}{t}
+\frac{15|b'|}{t^2}+\frac{15b}{t^3}
\right),
\]
which gives \(646/t^2\) and \(49640\beta t^2\), respectively.

For a unit full-space vector \(v=(v_x,v_y)\), \(|v_x|+|v_y|\le\sqrt2\). The largest block bound is therefore multiplied by at most \(2^{j/2}\) for the \(j\)-th full derivative. Furthermore,
\[
1\le K\le65/64,\qquad \|DK\|\le3.
\]
The Hessian blocks \(xx,xy,yy\) are bounded by \(10,12t,2+16\delta^2\) on the untrimmed part and by \(30,32t,2+36\delta^2\) on the flat start. Taking the row bounds of the corresponding two-by-two matrix proves the second-derivative entries below:
\[
\begin{array}{c|cc}
&\text{untrimmed part}&\text{flat start}\\ \hline
\|DK\|&3&3\\
\|D^2K\|&12&40\\
\|D^3K\|&250/t&1+1500B\\
\|D^4K\|&2600/t^2&4+795000B.
\end{array}
\tag{15}
\]
For the flat start, the higher-derivative bounds follow explicitly from
\[
\begin{aligned}
\|D^3K\|
&\le36\delta^2+2928\beta t^3
\le36\delta^2+23424B\eta
\le1+1500B,\\
\|D^4K\|
&\le240\delta^2+198560\beta t^2
\le240\delta^2+794240B
\le4+795000B,
\end{aligned}
\]
where \(t\le2\eta\) and \(\eta<\delta/2\le1/16\).

The adaptive chain rule is unchanged. Put \(F_L(K)=\Psi_L(\sqrt K)\) and \(\tau=q/(L+q)\). Differentiating at fixed \(L\),
\[
\begin{aligned}
F_L'&=\tfrac12hK,\\
F_L''&=h(\tfrac12-\tfrac34\tau),\\
F_L'''&=hK^{-1}(-\tfrac98\tau+\tfrac32\tau^2),\\
F_L''''&=hK^{-2}(\tfrac9{16}\tau+\tfrac94\tau^2-\tfrac{15}4\tau^3).
\end{aligned}
\tag{16}
\]
Thus \(|F_L'|/h,|F_L''|/h,|F_L'''|/h,|F_L''''|/h\) are bounded by \(1,1/2,3,7\), respectively. With \(K_j=\|D^jK\|\),
\[
\begin{aligned}
\|D^2U\|/h&\le\tfrac12K_1^2+K_2,\\
\|D^3U\|/h&\le3K_1^3+\tfrac32K_1K_2+K_3,\\
\|D^4U\|/h&\le7K_1^4+18K_1^2K_2
+\tfrac32K_2^2+2K_1K_3+K_4.
\end{aligned}
\]
Consequently,
\[
\begin{array}{c|cc}
&\text{untrimmed part}&\text{flat start}\\ \hline
\|D^2U\|/h&17&45\\
\|D^3U\|/h&270/t&262+1500B\\
\|D^4U\|/h&2900/t^2&10000+805000B.
\end{array}
\tag{17}
\]

## Weight derivative

For either incompatible tree, the pair-vector map has operator norm one and
\[
\rho_j\ge(\sqrt3-t)/2\ge4/5,\qquad \rho\ge1.
\]
It follows that
\[
|\nabla\log w_j|\le81/8,\qquad
\|D^2\log w_j\|\le369/32.
\tag{18}
\]
Since \(q=\sqrt K\),
\[
|\nabla q|\le3/2,\qquad
\|D^2q\|\le K_2/2+9/4.
\]
The adaptive logarithm \(\log(h^{-1/2})=\tfrac32\log(1+q/L)\) has gradient norm at most \(9/4\), and Hessian norm at most
\[
\tfrac32\left(\frac{\|D^2q\|}{q}
+\frac{|\nabla q|^2}{q^2}\right).
\]
Combining this with (15) and (18) gives
\[
\begin{array}{c|cc}
&\text{untrimmed part}&\text{flat start}\\ \hline
|\nabla\log W_j|&13&13\\
\|D^2\log W_j\|&28&49\\
\|W_j^{-1}D^2W_j\|&197&218.
\end{array}
\tag{19}
\]
The last row adds \(|\nabla\log W_j|^2\) to the preceding row.

## Remainder and ratio

In eighteen dimensions, expansion of (2) gives
\[
|\mathcal R_{W_j}[U]|
\le18\|D^2U\|\,\|W_j^{-1}D^2W_j\|
+18\|D^3U\|\,|\nabla\log W_j|
+81\|D^4U\|.
\tag{20}
\]
The untrimmed bounds are therefore
\[
\begin{aligned}
|\mathcal R_{W_j}[U]|/h
&\le18\cdot17\cdot197
+18\cdot13\cdot270/t+81\cdot2900/t^2\\
&=60282+63180/t+234900/t^2
\le244000/t^2,
\end{aligned}
\tag{21}
\]
where \(t\le1/8\). On the flat start,
\[
\begin{aligned}
|\mathcal R_{W_j}[U]|/h
&\le18\cdot45\cdot218
+18\cdot13(262+1500B)
+81(10000+805000B)\\
&=1047888+65556000B
\le1100000+66000000B.
\end{aligned}
\tag{22}
\]

The common adaptive factor cancels from the ratios, so
\[
\pi_{13}+\pi_{23}
\le\frac{w_{13}+w_{23}}{w_{12}}
\le2(5t/4)^{9/2}\le6t^{9/2}.
\tag{23}
\]
Multiplying (21) and (22) by (23) proves (7), and then (6). It also gives
\[
\pi_{12}\ge1-6\delta^{9/2}.
\tag{24}
\]
All derivatives were taken at fixed \(L\). The estimates are uniform for \(L>0\), and the normalized endpoint values follow by continuity. At \(t=0\), factor the compatible weight before taking the limit; the two incompatible ratios vanish.

## Specified parameter

Take
\[
\ell=8,\qquad \delta=10^{-4},\qquad
\beta=\delta^{-4}e^{16}=10^{16}e^{16},\qquad
\eta=10^{-11}e^{-8}.
\tag{25}
\]
Symmetry of the bump gives \(\int_0^1\chi=1/2\). Thus \(m=1+4\chi\) has logarithmic average three, and matching the quintic power to the logarithmic profile gives exactly \(\beta=\delta^{-4}e^{2\ell}\). With \(a=\delta e^{-8}\),
\[
\beta a^4=e^{-16}<1,\qquad
\frac{2\eta}{a}=2\cdot10^{-7}<1,\qquad
B=\beta\eta^2=10^{-6}.
\tag{26}
\]
The bounds on \(Dm,D^2m\) are exactly (10); \(\delta<1/8\). Hence all assumptions used in the incompatible estimate hold.

For use with one common coefficient, (6) gives
\[
\mathcal C_{\mathrm{inc}}/h
\ge-4\cdot10^8(10^{-10}+10^{-18}+10^{-24})
=-0.0400000004000004.
\tag{27}
\]
The optional stronger regional bounds are
\[
t\ge2\eta:\quad
\mathcal C_{\mathrm{inc}}/h\ge-0.0001464,
\qquad
t\le2\eta:\quad
\mathcal C_{\mathrm{inc}}/h\ge-6.600396\cdot10^{-12}.
\tag{28}
\]
Also \(\pi_{12}\ge1-6\cdot10^{-18}\).

## Global derivative

For the specified profile, the full-space derivative constants can also be bounded without a negative power of the flat-start width. Write \(\sigma=b/t\le1\) on the untrimmed part and set
\[
K_0=\sup_{t>0}\frac{b(t)}{t^3}.
\]
On the logarithmic ramp,
\[
D\log(b/t^3)=m-3=4\chi-2.
\]
The symmetric bump has \(\chi(1/2)=1/2\); hence \(b/t^3\) reaches its ramp maximum at \(t=\delta e^{-\ell/2}\). Starting from \(b(\delta)/\delta^3=\delta^{-2}\), the logarithmic distance to this point is \(\ell/2\), and \(|m-3|\le2\). Thus the ramp maximum is at most \(\delta^{-2}e^\ell\). On the inner power and its flat start,
\[
b/t^3\le\beta t^2\le\beta a^2=\delta^{-2},
\]
and outside the ramp \(b=t\) gives \(b/t^3\le\delta^{-2}\). Consequently,
\[
K_0\le\delta^{-2}e^\ell=10^8e^8.
\tag{29}
\]

Retaining \(\sigma\) in (11) gives
\[
|b'|\le5\sigma,\qquad
|b''|\le23\sigma/t,\qquad
|b'''|\le95\sigma/t^2.
\]
The four third-derivative blocks in the table can therefore be bounded more usefully by
\[
\begin{array}{c|cccc}
\text{block}&xxx&xxy&xyy&yyy\\ \hline
\text{bound}&82\sigma/t&58\sigma&58t\sigma&
12\delta^2+94t^2\sigma.
\end{array}
\]
Using \(t,\delta\le1/8\) and the full-space factor \(2^{3/2}<3\) yields
\[
\|D^3K\|\le36\delta^2+246\sigma/t
\le1+250\sigma/t.
\tag{30}
\]
Moreover,
\[
(\sigma/t)^2=\sigma\,(\sigma/t^2)\le K_0,
\]
because \(\sigma\le1\). The unchanged bounds \(K_1\le3\), \(K_2\le12\) and the chain rule following (16) then give, at \(r=1\),
\[
\|D^3U\|/h
\le136+250\sqrt{K_0}
\le400\sqrt{\overline K_0},
\qquad \overline K_0:=\delta^{-2}e^\ell\ge1.
\tag{31}
\]
On the flat start, (17) instead gives
\(\|D^3U\|/h\le262+1500B=262.0015\), also below the right side of (31).

Scaling back from \(r=1\) gives the tube bounds
\[
\|D^2U\|\le45hr^2,\qquad
\|D^3U\|\le400\sqrt{\overline K_0}\,hr.
\]
Outside the three tubes the potential is isotropic, \(q=\rho\). Substituting \(K=\rho^2\), with \(K_1=2\rho\), \(K_2=2\), \(K_3=0\), into the same chain rule gives
\[
\|D^2U\|\le3h\rho^2,\qquad
\|D^3U\|\le30h\rho.
\]
The exact two-center plateau has \(q=c\,r\) with \(1\le c^2\le1+\delta^2\); its corresponding bounds are at most \(4hr^2\) and \(31hr\). Since the tube radius satisfies \(r\le\rho\), the complete field therefore obeys
\[
\boxed{\displaystyle
M_2:=\sup_{\rho>0,L>0}
\frac{\|D^2U\|}{h\rho^2}\le45,\qquad
M_3:=\sup_{\rho>0,L>0}
\frac{\|D^3U\|}{h\rho}
\le400\sqrt{\overline K_0}
=4\cdot10^6e^4<2.2\cdot10^8.}
\tag{32}
\]
These estimates have no \(\eta^{-1}\) factor. They use only the specified scalar field and its exact matching; no physical source estimate is asserted here.

Equation (27) is the specified \(C=4\cdot10^8\) input to the combined rational enclosure. The compatible-tree margin and its weight dilution must be included separately before asserting a full value of \(c_4\); physical reconstruction and source constants are outside this note.
