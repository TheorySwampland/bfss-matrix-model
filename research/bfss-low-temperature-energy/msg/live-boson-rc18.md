# Axial precision in row and column norm

This branch proves a sufficient condition for rank-uniform row and column functional calculus and a directional derivative bound for the actual axial Riccati precision. The axial width may be arbitrary. The transverse difference column must satisfy the additional smallness condition below. The full broad-box case is not settled here.

The complete entry and problem, ordered Gaussian Fisher source, ordered live curl source, and earlier squeeze derivative source were read. All Hilbert--Schmidt norms on rectangular tuples below use the complex rectangular convention. The norm of a block variation is the full physical block Hilbert--Schmidt norm.

## Statement

Let `E=I_8 tensor e`, let `C_t` be the transverse curl, and retain

\[
rI\le e\le arI,\qquad \|D\|_{2\to2}\le br,
\qquad a\ge1,\qquad 0\le b\le\frac1{32(a+1)}.
\]

Set `P=De^{-2}D*`, `Q=C_t*C_t`, so that `G=I+P`, `K=E^2+Q`, and `AGA=K`. For tuples of any fixed spatial length use the rectangular row and column norm from the squeeze source. Then

\[
\|A-E\|_{\mathrm{rc}\to\mathrm{rc}}\le\frac r2,
\qquad
\|A^{-1/2}\|_{\mathrm{rc}\to\mathrm{rc}}
\le\sqrt{\frac2r},
\qquad
\|A^{1/2}\|_{\mathrm{rc}\to\mathrm{rc}}
\le\sqrt2\left(a+\frac12\right)\sqrt r.
\tag{1}
\]

For every Hermitian block variation `H`, including its first spatial component and relative central component, and every rectangular axial tuple `Y`,

\[
\boxed{\| (\partial_H A)Y\|_{\mathrm{HS}}
\le12a\,\|Y\|_{\mathrm{rc}}\|H\|_{\mathrm{HS}}.}
\tag{2}
\]

The physical real cross norm is `sqrt(2)` times the displayed output norm. Thus `12 sqrt(2) a`, or the conservative constant `17a`, proves the same estimate with a physical real cross output. All constants are independent of the block ranks.

## Elementary norm

For a Hermitian difference operator `T Z=U Z-Z V`, let the spectral intervals of `U,V` have centers `u,v` and radii `s,t`. Its Hilbert operator norm is `|u-v|+s+t`. Choosing a common scalar shift between `u` and `v` gives

\[
\|U-cI\|+\|V-cI\|=|u-v|+s+t=\|T\|_{2\to2}.
\]

Left and right multiplication act on every rectangular tuple in row and column norm with their usual matrix operator bounds. Consequently

\[
\|T\|_{\mathrm{rc}\to\mathrm{rc}}\le\|T\|_{2\to2}.
\tag{3}
\]

A scalar matrix on the spatial index has its ordinary Hilbert operator bound in row and column norm. Writing the column `D`, its adjoint, the curl `C_t`, and its adjoint as sums of their eight spatial coefficient maps therefore gives the conservative bounds

\[
\|D\|_{\mathrm{rc}},\ \|D^*\|_{\mathrm{rc}},
\ \|C_t\|_{\mathrm{rc}},\ \|C_t^*\|_{\mathrm{rc}}
\le8br.
\tag{4}
\]

Here each exterior multiplication or exterior contraction coefficient has spatial Hilbert norm one. For `e Z=B_1^+ Z-ZB_1^-`, ordering gives

\[
e^{-te}Z=e^{-tB_1^+}Ze^{tB_1^-},\qquad
\|e^{-tE}\|_{\mathrm{rc}}\le e^{-rt},\qquad
\|E\|_{\mathrm{rc}}\le ar.
\tag{5}
\]

In particular `||e^{-1}||rc <= r^{-1}`. With `s=64b^2`, (4)--(5) imply

\[
\|P\|_{\mathrm{rc}}\le s,\qquad
\|Q\|_{\mathrm{rc}}\le sr^2,\qquad
s\le\frac1{16(a+1)^2}.
\tag{6}
\]

## Riccati contraction

On the Banach algebra of operators on the rectangular tuple space equipped with row and column norm, define

\[
\mathcal T_E(F)=\int_0^\infty e^{-tE}F e^{-tE}\,dt,
\qquad \|\mathcal T_E\|\le\frac1{2r}.
\]

Writing `A=E+X`, the Riccati equation is equivalent to

\[
X=\mathcal T_E\bigl(Q-EPE-X^2-XPE-EPX-XPX\bigr).
\tag{7}
\]

On `||X||rc <= r/2`, the right side divided by `r` has norm at most

\[
\frac12\left[s\left(1+\left(a+\frac12\right)^2\right)+\frac14\right]
\le\frac5{32}<\frac12.
\]

The last inequality uses `1+(a+1/2)^2 <= (a+1)^2` for `a>=1`.

Its Lipschitz constant is at most

\[
\frac12+s\left(a+\frac12\right)
\le\frac12+\frac1{16(a+1)}<1.
\tag{8}
\]

Iteration from zero remains Hilbert self-adjoint. The resulting fixed point is Hilbert self-adjoint as well; its Hilbert operator norm is at most its row and column operator norm, because its spectral radius equals its Hilbert operator norm. Thus `E+X >= rI/2`. Uniqueness of the positive Riccati solution identifies this fixed point with the actual precision.

The bounded perturbation expansion for `E+X` and (5) now gives

\[
\|e^{-tA}\|_{\mathrm{rc}}\le e^{-rt/2},\qquad
\|(A+u)^{-1}\|_{\mathrm{rc}}\le(u+r/2)^{-1}.
\tag{9}
\]

The Laplace representation for the negative half power proves its bound in (1). Multiplication by `A`, whose row and column operator norm is at most `(a+1/2)r`, proves the positive half-power bound.

## Coefficient derivative

Write `h_1=||H_1||HS`, `h_t^2=sum_{j>=2}||H_j||HS^2`, and `h^2=h_1^2+h_t^2`. Rectangular row and column Cauchy--Schwarz gives

\[
\|\dot e\,Y\|_{\mathrm{HS}}\le\sqrt2 h_1\|Y\|_{\mathrm{rc}},
\qquad
\|\dot D\,Z\|_{\mathrm{HS}}\le\sqrt2 h_t\|Z\|_{\mathrm{op}},
\qquad
\|\dot D^*Y\|_{\mathrm{HS}}\le\sqrt2 h_t\|Y\|_{\mathrm{rc}}.
\tag{10}
\]

The first inequality also holds when `e` acts diagonally on a spatial tuple. For the full curl and its adjoint,

\[
\|\dot C Y\|_{\mathrm{HS}}\le2h\|Y\|_{\mathrm{rc}},
\qquad
\|\dot C^*W\|_{\mathrm{HS}}\le\sqrt{18}\,h\|W\|_{\mathrm{rc}}.
\tag{11}
\]

For the first bound, the transverse square sum is at most `4 h_t^2 ||Y||rc^2`, and the axial square sum is at most `2 h_1^2 ||Y||rc^2`. For the second, each of the eight transverse output components is bounded by `sqrt(2) h_t ||W||rc`; combining that `4h_t` bound with the axial `sqrt(2)h_1` bound gives `sqrt(18)h`.

Put `g=1+b^2`, `k=sqrt(a^2+2b^2)`. Since `||C||rc <= (a+8b)r` and `||C*||2->2 <= kr`, differentiation of `K=C*C` yields

\[
\|\dot K Y\|_{\mathrm{HS}}
\le d_K r h\|Y\|_{\mathrm{rc}},
\qquad
d_K=\sqrt{18}(a+8b)+2k.
\tag{12}
\]

For `M=De^{-1}`, retain the exact ordered formulas

\[
\dot M=(\dot D-M\dot e)e^{-1},
\qquad
\dot M^*=e^{-1}(\dot D^*-\dot e M^*).
\]

Using `||M||2->2 <= b`, `||M*||rc <= 8b`, and (10), one obtains

\[
\|\dot M Z\|_{\mathrm{HS}}
\le\frac{\sqrt{2g}}r h\|Z\|_{\mathrm{op}},
\qquad
\|\dot M^*Y\|_{\mathrm{HS}}
\le\frac{\sqrt{2(1+64b^2)}}r h\|Y\|_{\mathrm{rc}}.
\]

Therefore

\[
\|\dot G Y\|_{\mathrm{HS}}
\le\frac{d_G}r h\|Y\|_{\mathrm{rc}},
\qquad
d_G=\sqrt2 b\left(8\sqrt g+\sqrt{1+64b^2}\right)\le18b.
\tag{13}
\]

The final inequality uses the stated smallness condition, which implies `g<=2` and `64b^2<=1`.

## Precision derivative

The exact differentiated equation is

\[
(AG)\dot A+\dot A(GA)=R,
\qquad R=\dot K-A\dot G A.
\tag{14}
\]

Since `||A||2->2 <= kr` and (1) bounds its row and column norm,

\[
\|R Y\|_{\mathrm{HS}}
\le d_R r h\|Y\|_{\mathrm{rc}},
\qquad
d_R=d_K+k\left(a+\frac12\right)d_G.
\tag{15}
\]

Both `AG` and `GA` differ from `E` in row and column operator norm by at most

\[
r\left[\frac12+s\left(a+\frac12\right)\right]\le\frac9{16}r.
\]

Hence `||exp(-tGA)||rc <= exp(-7rt/16)`. On the Hilbert space, `AG=G^{-1/2} Omega G^{1/2}` with `Omega>=rI`, so `||exp(-tAG)||2->2 <= sqrt(g) exp(-rt)`. The exact Sylvester integral gives

\[
\dot A Y=\int_0^\infty e^{-tAG}R e^{-tGA}Y\,dt,
\qquad
\|\dot A Y\|_{\mathrm{HS}}
\le\frac{16}{23}\sqrt g\,d_R h\|Y\|_{\mathrm{rc}}.
\tag{16}
\]

For a simple constant, use `b<=1/64`, `k<=sqrt(2)a`, `g<=2`, and `d_G<=18b`. Then

\[
d_K\le\left(\frac98\sqrt{18}+2\sqrt2\right)a,
\qquad
k\left(a+\frac12\right)d_G\le\frac9{16}\sqrt2\,a,
\]

so `sqrt(g)d_R <= 95a/8 < 12a`. This proves (2), even after discarding the improvement `16/23`.

## Fractional derivative

The same proof also controls the derivatives of the half powers. Using (2), the two resolvent bounds with lower scale `r/2`, and the usual positive-matrix resolvent formula gives

\[
\| (\partial_H A^{-1/2})Y\|_{\mathrm{HS}}
\le\frac{12\sqrt2 a}{r^{3/2}}h\|Y\|_{\mathrm{rc}},
\qquad
\| (\partial_H A^{1/2})Y\|_{\mathrm{HS}}
\le\frac{6\sqrt2 a}{\sqrt r}h\|Y\|_{\mathrm{rc}}.
\tag{17}
\]

Here the left resolvent uses the Hilbert lower bound `A>=r/sqrt(g)>=r/2`, while the right resolvent uses (9). In particular

\[
\|A^{1/2}(\partial_H A^{-1/2})Y\|_{\mathrm{HS}}
\le\frac{12\sqrt{2k}a}{r}h\|Y\|_{\mathrm{rc}}.
\tag{18}
\]

## Scope

The condition allows noncentral axial blocks with arbitrary fixed spectral width `a`, including noncommutation with transverse blocks; it is distinct from a narrow perturbation of a scalar center in all nine spatial directions. It is nevertheless a genuine small-transverse-size assumption. The argument supplies neither the full broad-box row and column bound for arbitrary `b` nor a complete live heat-trace comparison.

An independent branch audit checked the elementary tuple bounds, Banach fixed point, spectral-radius positivity, physical normalization, Sylvester order, numerical constants, and fractional-power integrals. It found a missing `+s` contribution from `Q` in the initial ball estimate; the displayed estimate has been corrected, with no change to its bound or hypotheses. The corrected proof passed that audit. No canonical file was changed by this branch.
