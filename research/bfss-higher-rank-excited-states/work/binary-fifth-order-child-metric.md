# Binary fifth-order child metric

Date: 2026-10-25. Batch: 096. The [entry](../ENTRY.md) was read in full and the current batch-095 status inspected. This note locates the complete scalar coefficient homogeneous of degree two in $B$ and degree two in $p_B$ at order $m^{-5}$. It gives an exact finite-matrix formula for that new second child jet, an exact longitudinal specialization, and a numerical identification of its fourteen invariant coefficients. No earlier coefficient calculation is rerun.

This is relevant to the static neutral quartic question because physical child Gauss reduction can trade a child orbital-current square into a neutral fermion-color square. Setting $B=0$ before that operation loses this route. The abstract Gauss ideal and its lower Clifford grades are handled separately in [the neutral quartic Gauss calculation](binary-neutral-quartic-gauss.md).

## Actual finite jet

Use the actual Kato normal frame and magnetic Hessian of [the static Clifford calculation](binary-child-static-clifford.md), equations (1)–(3). In real fast color coordinates, put

$$
K_i=-i\operatorname{ad}(b_i)|_{\mathfrak f},\quad
L=(K_i)_i,\quad S=L^TL,\quad
P=I-LS^{-1}L^T,\quad
T=PU(U^TPU)^{-1/2},
\tag{1}
$$

$$
\Omega=\left[T^T\mathcal MT\right]^{1/2},
\qquad \mathcal M_{ij}=S\delta_{ij}-2[K_i,K_j].
\tag{2}
$$

Here $U$ includes the scalar transverse normal space of real dimension 32. For a child momentum tuple $p$, define

$$
L_p=\sum_i\operatorname{ad}_{\mathbb R}(p_i)T_i,
\qquad \omega_p=T^T\partial_pT,
\qquad A_p=\partial_p\Omega+[\omega_p,\Omega].
\tag{3}
$$

The normal connection is retained in $A_p$. Indeed the actual source is $(\partial_p-C_t(p)\cdot\partial_y)I_q$, not the ordinary derivative of a Gaussian in a fixed affine plane. On its bosonic factor this source is the centered quadratic multiplier determined by $A_p$.

The direct inverse-metric formula from [compressed child metric](binary-compressed-child-metric.md), (9), gives

$$
k_{\mathrm{dir}}(B,p)
=\frac34\operatorname{Tr}
\left(S^{-1}L_p\Omega^{-1}L_p^T\right).
\tag{4}
$$

The next term in that inverse-metric expansion is $O(Y^4/m^4)$ and has compressed size $O(m^{-6})p^2$. It cannot affect the coefficient under consideration.

For a positive matrix $A$, let $\mathscr L_A X=AX+XA$. The bosonic two-excitation return is

$$
B_p=\Omega^{-1/2}A_p\Omega^{-1/2},
\qquad
k_{\mathrm{bos}}(B,p)
=-\frac18\operatorname{Tr}\left(B_p\mathscr L_\Omega^{-1}B_p\right).
\tag{5}
$$

In a frequency eigenbasis this is $-\frac18\sum_{ab}|(A_p)_{ab}|^2/[\omega_a\omega_b(\omega_a+\omega_b)]$. The factor includes the two contractions of a symmetric two-boson creation tensor.

For the fermionic part use the oriented complex $32\times32$ matrix

$$
\mathcal D=\sum_i\Gamma_i\otimes(me_iI_2+B_i),\qquad
\Pi_\pm=\tfrac12(1\pm\operatorname{sgn}\mathcal D),\qquad
Y_p=\Pi_+(\partial_p\mathcal D)\Pi_-.
\tag{6}
$$

The exact particle–hole return is

$$
k_{\mathrm{fer}}(B,p)
=-\operatorname{Tr}\left(Y_p^*\mathscr L_{|\mathcal D|}^{-3}Y_p\right).
\tag{7}
$$

Its eigenbasis denominator is the cube of the positive–negative energy difference: two powers come from the derivative of the occupied projection and one from the massive return.

Consequently the requested coefficient is the exact finite jet

$$
\boxed{
k_{BB,B^2}^{(5)}(C,B,p)
=m^{-5}[\varepsilon^2]
\left(k_{\mathrm{dir}}+k_{\mathrm{bos}}+k_{\mathrm{fer}}\right)
\big|_{m=1,\ B\mapsto\varepsilon B}.
}
\tag{8}
$$

The leading nonlinear Yukawa correction has odd fast fermion parity, so its first cross with the quadratic derivative source is zero. Its derivative or the gauge-momentum source has size $m^{-5/2}p$; its quadratic return starts at $m^{-6}p^2$. Common child Hamiltonian terms remain in the normalized Sylvester construction, but their commutators with momentum lower momentum degree and do not change (8). Density and differential ordering also leave this degree-two principal tensor unchanged. These observations make (8) complete for this monomial, without asserting completeness of the static order-five operator.

## Exact longitudinal specialization

Let only $B_e=h$ and $p_e=u$ be nonzero, regarded as trace-orthonormal child color vectors. The normal space is fixed, so the direct term is zero. For sufficiently large $m$, the complex bosonic frequency is $mI_2+h\cdot q$ and the fermionic occupied projection is independent of $h$; hence the fermionic derivative return is zero.

If $h\perp u$, the frequency derivative is off-diagonal between the two frequencies $m\pm|h|/\sqrt2$. Formula (5) gives exactly

$$
k_{\mathrm{bos}}(h,u)
=-\frac{|u|^2}{m(m^2-|h|^2/2)}
=-\frac{|u|^2}{m^3}-\frac{|h|^2|u|^2}{2m^5}+O(m^{-7}).
\tag{9}
$$

If $h\parallel u$, the two scalar root-frequency derivatives instead give the order-five coefficient $-3|h|^2|u|^2$. Color-invariant polarization therefore proves

$$
\boxed{
k_{BB,B^2}^{(5)}\big|_{B_\perp=p_\perp=0}
=-\frac1{m^5}\left[\frac12|h|^2|u|^2+\frac52(h\cdot u)^2\right]
=-\frac1{m^5}\left[\frac12|h\times u|^2+3(h\cdot u)^2\right].
}
\tag{10}
$$

On this specialization the child orbital color current is proportional to $h\times u$, with the same fixed color normalization as the physical Gauss law. Thus a nonzero current-square route is present. Equation (10) does not authorize discarding the accompanying momentum term or the other current sectors.

## Full invariant identification

Write $h=B_e$, $u=p_e$, $v_i=B_i$, and $w_i=p_i$ for $i\perp e$. A scalar invariant quadratic in both $B$ and $p$ has fourteen independent contractions: two with no transverse spatial index, seven with two, and five with four. Color invariants at this degree are products of Kronecker pairings. A spatial epsilon tensor cannot enter at rank four. The following table is a numerical identification from the exact finite Taylor prescription (8); its rational entries are not asserted to have an independent exact-arithmetic certificate.

| Invariant | Coefficient in $m^5 k_{BB,B^2}^{(5)}$ |
| --- | ---: |
| $|h|^2|u|^2$ | $-1/2$ |
| $(h\cdot u)^2$ | $-5/2$ |
| $|h|^2\sum_i|w_i|^2$ | $3/2$ |
| $\sum_i(h\cdot w_i)^2$ | $0$ |
| $|u|^2\sum_i|v_i|^2$ | $7/4$ |
| $\sum_i(u\cdot v_i)^2$ | $-1/4$ |
| $\sum_i(h\cdot v_i)(u\cdot w_i)$ | $-1/2$ |
| $(h\cdot u)\sum_i v_i\cdot w_i$ | $13/2$ |
| $\sum_i(h\cdot w_i)(u\cdot v_i)$ | $0$ |
| $(\sum_i|v_i|^2)(\sum_j|w_j|^2)$ | $-3/8$ |
| $\sum_{ij}(v_i\cdot w_j)^2$ | $0$ |
| $\sum_{ij}(v_i\cdot v_j)(w_i\cdot w_j)$ | $-3/4$ |
| $(\sum_i v_i\cdot w_i)^2$ | $-3/4$ |
| $\sum_{ij}(v_i\cdot w_j)(v_j\cdot w_i)$ | $3/4$ |

The [new script](binary-fifth-order-child-metric.py) uses finite bivariate matrix Taylor arithmetic through child degree two and one momentum-direction derivative. No finite-difference derivative is used. It retains the magnetic Hessian, the positive Kato frame, its normal connection, and the exact two-excitation inverse. The determining invariant matrix has rank fourteen. Three additional full nine-direction configurations give maximum identification residual $5.116\times10^{-13}$; see [the output](binary-fifth-order-child-metric.txt). Formula (10) independently establishes the first two entries analytically.

The transverse rows identify a term $-3|\sum_i v_i\times w_i|^2/(4m^5)$ together with other independent momentum contractions. A physical reduction must retain their complete combination and the linear-current/neutral-bilinear sector. The frozen-core quartic alone cannot establish their cancellation or absorb them without an ordered Gauss calculation.

## Coordinate and Gauss decomposition

There is an exact algebraic decomposition of the displayed rational table, which does not upgrade its numerical identification with the physical matrix jet. Set $L_e=h\times u$, $L_\perp=\sum_i v_i\times w_i$, $L=L_e+L_\perp$, and define the cubic coordinate vector field

$$
g_h=-h|h|^2+\frac74h\sum_i|v_i|^2
-\frac14\sum_iv_i(h\cdot v_i),
\qquad
g_{v_i}=\frac32v_i|h|^2-\frac38v_i\sum_j|v_j|^2.
\tag{11}
$$

Writing $(Dg)_{ab}=\partial g_a/\partial B_b$, the fourteen rational coefficients obey the polynomial identity

$$
m^5 k_{\mathrm{table}}
=p\cdot Dg(B)p+\frac12L\cdot L_e-\frac34L\cdot L_\perp.
\tag{12}
$$

The [physical Gauss relation](binary-neutral-quartic-gauss.md) turns the last two terms into spin–current terms and retains their partners; it does not make them zero. The coordinate part in (12) likewise requires its actual potential and Clifford partners before any coordinate-removal claim. Equation (12) is an algebraic organization of the rational table, not an exact-arithmetic certificate for all its physical coefficients.

The result is a local principal coefficient on the established finite child-Schwartz source class. It supplies neither the lower-order Weyl partners of this tensor nor the separate order-five Clifford connection. No child spectral-gap inverse or unrestricted momentum estimate is used. The new analytic deductions and numerical identification await independent review.
