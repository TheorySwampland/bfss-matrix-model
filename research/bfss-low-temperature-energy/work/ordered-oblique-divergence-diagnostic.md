# Ordered oblique divergence diagnostic

The complete moving divergence in the ordered oblique chart can have a negative coefficient growing with an internal amplitude, even at a commuting background. A three-color calculation below includes the full off-locus derivative of the physical quadratic potential. The growth survives that derivative. On a ball in the original oblique cross coordinate, however, anisotropic uncertainty gives an all-state compensation and a Dirichlet heat bound with an explicit scalar allowance of order \(r^{-2}\) at the coarea radius. The uncapped diagnostic therefore does not obstruct the capped frozen comparison.

The [entry](../ENTRY.md), [problem](../input/problem.md), and [ordered oblique kinetic form](ordered-oblique-block-kinetic.md) fix the setting. The calculation uses its actual moving term, equation (28), and the full quadratic Hessian underlying the [normal quadratic calculation](block-normal-quadratic.md). It does not replace an off-locus derivative by differentiation of an identity valid only on commuting tuples.

The complete twenty-equation argument and the preserved numerical calculation passed the [independent review](ordered-oblique-divergence-diagnostic-review.md).

## Background and normalization

Fix \(p=2\), \(q=1\), and \(N=3\). Let \(r>0\), \(R\ge0\), and set

\[
B_1=\operatorname{diag}(r,r,0)-\frac{2r}{3}I_3,
\qquad
B_2=\operatorname{diag}(R,0,0)-\frac R3I_3,
\qquad
B_j=0\quad(3\le j\le9),
\qquad
w=\sqrt{r^2+R^2}.
\tag{1}
\]

The actual cross gap of \(B_1\) is \(r\); this point lies in an open ordered chart with any sufficiently smaller prescribed gap. The scalar subtractions do not change any cross commutator. Write the eight cross Hermitian matrices as

\[
Y_j=\frac1{\sqrt2}
\begin{pmatrix}0&y_j\\y_j^*&0\end{pmatrix},
\qquad y_j\in\mathbb C^2,
\qquad
|Y|^2=\sum_{j=2}^9\sum_{a=1}^2|y_{ja}|^2.
\tag{2}
\]

The real and imaginary parts of the \(y_{ja}\) are real Hilbert--Schmidt orthonormal coordinates. In particular there are \(32\) real coordinates. The coefficient of their physical kinetic form is \(1/(2N)\).

In a neighborhood of (1), use the Hermitian cross operators \(D_I=B_I^+-B_I^-I_2\), and let \(D_\perp\) be the column with entries \(D_2,\ldots,D_9\). Define

\[
\begin{aligned}
S&=\sum_{I=1}^9D_I^2,\qquad A=D_1^2,\\
G&=I+D_\perp A^{-1}D_\perp^*,\\
K_{ij}&=\delta_{ij}S-D_iD_j+2[D_i,D_j]
=\delta_{ij}S+D_iD_j-2D_jD_i,
\qquad 2\le i,j\le9.
\end{aligned}
\tag{3}
\]

Here \(K\) is the actual axial quadratic Hessian, including the pairing of the background commutator with the quadratic cross commutator. At (1), its spatial \(2,2\) block is \(r^2I_2\), and its other seven diagonal blocks are \(S\). Thus \(K>0\) on an open neighborhood of this point.

Set

\[
\Omega=(G^{1/2}KG^{1/2})^{1/2},
\qquad
F=G^{1/2}\Omega G^{-1/2},
\qquad
\mathcal T=-S^{-1}D_\perp^*F.
\tag{4}
\]

The minus sign records that the actual orbit map \([k,B_I]\), in these cross coordinates, is \(-D_Ik\). With \(C_Yk=([k,Y_j])_j\), the moving scalar is exactly

\[
\mathcal V_{\rm move}(B,Y)
=\frac12\operatorname{div}_B(C_Y\mathcal T Y).
\tag{5}
\]

The divergence in (5) is over every internal Hermitian block coordinate. Its \(B_1\) component vanishes because \(Y_1=0\). Consequently the nonzero contraction contains all \(32\) real block directions belonging to \(B_2,\ldots,B_9\), including the relative trace and imaginary off-diagonal directions.

## Complete derivative

For a real Hilbert--Schmidt orthonormal basis of traceless block Hermitian matrices, the induced variations \(E=H^+-H^-I_2\) can be chosen as \(\sigma_z/\sqrt2,\sigma_x/\sqrt2,\sigma_y/\sqrt2,\sqrt{3/2}I_2\). If \(H^{(j)}\) is supported in spatial coordinate \(j\), they satisfy

\[
\sum_E E X E=\operatorname{Tr}(X)I_2+X,
\qquad
C_Y^*H^{(j)}=E y_j.
\tag{6}
\]

Put \(t_1=R\), \(t_2=0\), and \(\omega_a=\sqrt{r^2+t_a^2}\), so \((\omega_1,\omega_2)=(w,r)\). At (1), \(F\) is spatially diagonal with color entries \(\omega_a\). Differentiating the identity \(F^2=GK\) gives the Sylvester equation

\[
F\,dF+dF\,F=dG\,K+G\,dK,
\qquad
(dF)_{ia,jb}
=\frac{(dG\,K+G\,dK)_{ia,jb}}{\omega_a+\omega_b}.
\tag{7}
\]

This formula differentiates the full \(K\) in (3), including its curvature term. It does not require the perturbed matrices to commute.

For a variation of \(B_2\), the relevant part of \(\mathcal T\) is \(-f(D_2)\), where \(f(t)=t/\sqrt{r^2+t^2}\). Hence

\[
(d\mathcal T_2)_{ab}=-f[t_a,t_b]E_{ab},
\qquad
f[t,t]=\frac{r^2}{(r^2+t^2)^{3/2}}.
\tag{8}
\]

For a variation of \(B_j\), \(j\ge3\), equation (7) instead gives

\[
(d\mathcal T_j)_{ab}=-J_{ab}E_{ab},
\qquad
J_{ab}=\frac1{\omega_a}
+\frac{(t_a-t_b)^2}{r^2(\omega_a+\omega_b)}.
\tag{9}
\]

For example, the numerator in the \((2,j)\) block of \(dG\,K+G\,dK\) is
\(r^{-2}\{t_a(\omega_a^2+\omega_b^2)-2\omega_a^2t_b\}E_{ab}\).
Inserting it into \(d(S^{-1}D_\perp^*F)\) simplifies to (9). The second term of (9) is therefore part of the complete contracted derivative, rather than a bound on one intermediate term.

The basis contraction (6) has diagonal weight two and off-diagonal weight one. Thus the coefficient of \(|y_{ja}|^2\) is

\[
-\frac12\bigl(2f'(t_a)+f[t_a,t_b]\bigr)
\quad(j=2),
\qquad
-\frac12\bigl(2J_{aa}+J_{ba}\bigr)
\quad(j\ge3),
\qquad b\ne a.
\tag{10}
\]

All mixed entries vanish. Explicitly,

\[
\boxed{
\begin{aligned}
\mathcal V_{\rm move}
={}&-\frac12\left(\frac{2r^2}{w^3}+\frac1w\right)|y_{21}|^2
-\frac12\left(\frac2r+\frac1w\right)|y_{22}|^2\\
&-\frac12\left(\frac2w+\frac w{r^2}\right)
\sum_{j=3}^9|y_{j1}|^2\\
&-\frac12\left(\frac1r+\frac1w+\frac w{r^2}\right)
\sum_{j=3}^9|y_{j2}|^2.
\end{aligned}}
\tag{11}
\]

At \(R=0\), this is \(-3|Y|^2/(2r)\). In the normalized oscillator coordinate \(z=G^{-1/2}Y\), only \(y_{21}=(w/r)z_{21}\) changes. The three coefficient classes then are

\[
\begin{array}{c|c|c}
\text{coordinate class}&\text{coefficient}&\text{real multiplicity}\\ \hline
z_{j1},\ 2\le j\le9
&-\frac12\left(\frac2w+\frac w{r^2}\right)&16\\
z_{22}&-\frac12\left(\frac2r+\frac1w\right)&2\\
z_{j2},\ 3\le j\le9
&-\frac12\left(\frac1r+\frac1w+\frac w{r^2}\right)&14.
\end{array}
\tag{12}
\]

In particular the last coefficient grows as \(-R/(2r^2)\), although these modes have the fixed frequency \(r\).

## Uncapped diagnostic

At the fixed background let

\[
H_{\rm exc}
=\frac1{2N}P_Y^*GP_Y+\frac N2Y^*KY-E_0,
\qquad E_0=8(w+r),
\qquad H_{\rm exc}\ge0.
\tag{13}
\]

The real interpretation of the displayed quadratic terms is understood. This ordinary bosonic oscillator has zero orbital momentum shift. In its complete Gaussian ground state, \(\mathbb E|z_{ja}|^2=1/(N\omega_a)\). Summing (12) gives

\[
\boxed{
\langle\mathcal V_{\rm move}\rangle_0
=-\frac8{Nw^2}-\frac{17}{2Nr^2}
-\frac4{Nrw}-\frac{7w}{2Nr^3}.
}
\tag{14}
\]

Thus an unrestricted-fiber inequality of the form \(\mathcal V_{\rm move}\ge-\varepsilon H_{\rm exc}-C N^2/r^2\), with fixed \(C\) independent of \(R\), is false in this family. This conclusion is only about that signed scalar and ordinary frozen oscillator; the test Gaussian is not asserted to be a full physical singlet. It does not discard the positive live annihilation or horizontal terms of the full physical form.

The ground state in (14) is not confined to a fixed ball in the original coordinate \(Y\): its longitudinal high-frequency variance is \(\mathbb E|y_{21}|^2=w/(Nr^2)\). Consequently (14) is not a counterexample on a coarea Hilbert--Schmidt cap.

## Cap compensation

Let \(x=\rho^2>0\), and impose Dirichlet support in any open subset of \(\{|Y|<\rho\}\). For every compactly supported vector-valued state, integration by parts and Cauchy--Schwarz imply

\[
T_G:=\frac1{2N}\|G^{1/2}\nabla_Y\psi\|^2
\ge\frac{(\operatorname{Tr}_{\mathbb R}\sqrt G)^2}{8Nx}\|\psi\|^2
=\frac{(30+2w/r)^2}{8Nx}\|\psi\|^2
\ge\frac{w^2}{2Nr^2x}\|\psi\|^2.
\tag{15}
\]

Indeed \(\operatorname{Tr}\sqrt G\,\|\psi\|^2=-2\operatorname{Re}\langle\sqrt G\nabla\psi,Y\psi\rangle\), and \(\|Y\psi\|\le\rho\|\psi\|\). Both (15) and \(H_{\rm exc}\ge0\) extend to the Dirichlet form closure; the latter follows also by zero extension to the complete oscillator space.

Since \(w\ge r\), equation (11) gives the multiplication bound

\[
\mathcal V_{\rm move}
\ge-\left(\frac w{2r^2}+\frac1r\right)|Y|^2
\ge-\frac{xw}{2r^2}-\frac xr.
\tag{16}
\]

Assume \(x\le8r^2\), and put \(\delta=x/(16r^2)\le1/2\). Retain \((1-\delta)H_{\rm exc}\), and apply \(H_{\rm exc}\ge T_G-8(w+r)\) only to its remaining fraction. Equations (15)--(16) yield

\[
\begin{aligned}
H_{\rm exc}+\mathcal V_{\rm move}
&\ge(1-\delta)H_{\rm exc}
+\frac{w^2}{32Nr^4}-\frac{xw}{r^2}-\frac{3x}{2r}\\
&\ge(1-\delta)H_{\rm exc}-8Nx^2-\frac{3x}{2r}.
\end{aligned}
\tag{17}
\]

The last step minimizes the scalar quadratic in \(w\); allowing every real \(w\) only weakens the bound. Thus the complete all-state frozen comparison is

\[
\boxed{
H_{\rm exc}+\mathcal V_{\rm move}
\ge\left(1-\frac{x}{16r^2}\right)H_{\rm exc}
-8Nx^2-\frac{3x}{2r},
\qquad 0<x\le8r^2,
}
\tag{18}
\]

uniformly in \(R\). It is valid for arbitrary external Hilbert-space multiplicity. It also remains valid for constant finite Hermitian shifts of \(P_Y\): their contribution to the integration-by-parts pairing in (15) vanishes, while the frozen annihilation identity retains \(H_{\rm exc}\ge0\).

For the coarea radius parametrization \(x=Cpq/(Nr)=2C/(3r)\), equation (18) becomes

\[
\boxed{
H_{\rm exc}+\mathcal V_{\rm move}
\ge\left(1-\frac{C}{24r^3}\right)H_{\rm exc}
-\frac{32C^2/3+C}{r^2},
\qquad r^3\ge C/12.
}
\tag{19}
\]

The cap is in \(Y\), not in \(z\). Its anisotropic confinement is precisely the compensation absent from the uncapped Gaussian test.

## Frozen heat consequence

Let \(\mathcal O\) be any open subset of \(\{|Y|<\rho\}\), with \(0<\rho^2\le8r^2\). For the ordinary scalar oscillator (13), define \(A_{\mathcal O}=H_{\rm exc}^{\mathcal O}+\mathcal V_{\rm move}\) with Dirichlet form domain \(H_0^1(\mathcal O)\). At each fixed background the quadratic multiplication terms are bounded on this bounded domain, so the form is closed and semibounded. Put \(\delta=\rho^2/(16r^2)\). Equation (18), the min--max principle, and enlargement from \(\mathcal O\) to the full oscillator space give, for every \(\beta>0\),

\[
\boxed{
\begin{aligned}
\operatorname{Tr}e^{-\beta A_{\mathcal O}}
&\le e^{\beta(8N\rho^4+3\rho^2/(2r))}
\left[
\bigl(1-e^{-\beta(1-\delta)w}\bigr)
\bigl(1-e^{-\beta(1-\delta)r}\bigr)
\right]^{-16}\\
&\le e^{\beta(8N\rho^4+3\rho^2/(2r))}
\bigl(1-e^{-\beta(1-\delta)r}\bigr)^{-32}.
\end{aligned}}
\tag{20}
\]

The exponent \(16\) for each frequency counts its real oscillator coordinates. The full zero point has already been removed in (13). Equation (20) also proves trace class; it needs no regularity assumption on the boundary of \(\mathcal O\). A finite constant multiplicity contributes its dimension as a prefactor. This heat statement uses the ordinary unshifted scalar oscillator, while the all-state form statement (18) has the additional constant-shift extension described above.

## Numerical audit

The independent [numerical script](ordered-oblique-divergence-check.py) uses deterministic seed \(4317\) and an inline pinned NumPy dependency. From the repository root, run:

```sh
uv run research/bfss-low-temperature-energy/work/ordered-oblique-divergence-check.py
```

It constructs \(G^{1/2}\Omega G^{-1/2}\) off the commuting locus and centrally differentiates all \(32\) block directions in (5). It separately compares the quadratic value of (3) with the full \(3\times3\) commutator expansion, retaining both the squared linear term and the background--quadratic pairing. Ten random test tuples gave a maximum absolute discrepancy \(1.14\times10^{-12}\).

For \(r=1\) and \(R=0,1,10,100,1000\), the resulting complete divergence agreed with (11). Every perturbed \(K\) was positive, with the smallest tested eigenvalue at least \(0.9929\). Successive central-difference step reductions gave second-order convergence; at the smallest steps the largest raw-coordinate coefficient discrepancy was below \(7.1\times10^{-8}\). The more ill-conditioned normalized high-frequency coefficient at \(R=1000\) had absolute discrepancy below \(7.3\times10^{-5}\). The normalized low-frequency transverse coefficient was approximately \(-5.574690\), \(-50.507500\), and \(-500.500750\) at \(R=10,100,1000\), respectively.

The numerical calculation checks the complete derivative and its normalization. The proofs of the coefficient formula and the cap comparison are (6)--(12) and (15)--(18).

## Scope

The frozen cap estimate (18) and heat bound (20) resolve the apparent amplitude divergence for this three-color family, with a quantified cost. They do not estimate derivatives in the actual live annihilation square, supply a bound for the full noncommuting quadratic defect, or retain a canonical internal BFSS operator by themselves. In particular, replacing the constant frozen momentum shift by the live shift containing \(P_B\) introduces block derivatives and adjoint terms; the position commutator alone does not justify (15) for that operator. No broad-block heat factorization is inferred.

There is also a separate chart-selection limitation on the uncapped test. At fixed rank and \(R/r\to\infty\), \(B_2\) rather than \(B_1\) is the matrix of largest Hilbert--Schmidt norm. A [spectral coarea split](spectral-coarea-split.md) chosen from a largest coordinate would therefore use a different distinguished matrix. Neither the negative coefficient nor its capped repair proves a statement for every selected chart or a recursive block tree. Such a result still requires the rank dependence, cap size, inherited background condition, and live operator to be controlled together.
