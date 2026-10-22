# Gauge-orbit kinetic cost of the Pauli Yukawa sea

Batch 76 continuation: [the complete spatial derivative cost](core-yukawa-sea-spatial-cost.md) is $669/128+O(\sqrt h)$ for the selected-plus-fast vacuum bundle at radius two, uniformly over central Fock states. It includes the orbit cost below and must not be added to it again. The remaining angular budget is positive, and transfer from the actual excitation-density bound still needs its annihilator derivative residual.

## Result

The explicit selected-vacuum sea from [the current obstruction](core-yukawa-sea-current-obstruction.md) has a nonzero but affordable gauge-orbit kinetic cost. At its balanced radius $x=2$,

$$
\boxed{
q_{\rm orb}[\Omega_N]=\frac{23}{32}+O(h),\qquad
2Ux^2-\frac{81}{4}=\frac{47}{4}+O(h).
}
\tag{1}
$$

The available angular margin is therefore

$$
\boxed{
2Ux^2-\frac{81}{4}-q_{\rm orb}[\Omega_N]
=\frac{353}{32}+O(h)>0.
}
\tag{2}
$$

This is the exact forced kinetic cost along the gauge orbit, evaluated to a controlled $O(h)$ error for the selected $P_0$ sea. It does not construct a neighborhood section or control horizontal derivatives, radial transport, or the full native Hamiltonian.

For the same balanced sea family at a general fixed radius, the limiting necessary orbit-budget comparison raises its candidate radial boundary from $x^3\ge81/16$ to

$$
\boxed{x^3\ge\frac{21+\sqrt{437}}8.}
\tag{3}
$$

This is a statement about this specified fiber family. It is not a universal radial gap for the original operator.

## Existing interface and new calculation

The earlier [endpoint kinetic calculation](core-endpoint-kinetic.md) supplies the exact orbital derivative formula and general Casimir bounds, and computes a different four-block inertia spectrum. The Pauli geometry in [the interacting band calculation](core-interacting-band-quantum.md) identifies its orbit dimension and tangent directions. Neither calculation evaluates the inverse-inertia-weighted covariance of the pure two-direction sea considered here.

The new step below computes that covariance by finite Pauli and spin traces, then estimates the entire selected-mode correction using the weighted adjoint Casimir before summation.

## Pauli inertia

Let $N=2k$, $d=N^2-1$, $h=d^{-1}$, and

$$
y_1=\frac a{\sqrt N}\sigma_3\otimes I_k,\qquad
y_2=\frac b{\sqrt N}\sigma_1\otimes I_k,\qquad
a^2+b^2=x^2.
\tag{4}
$$

Use the trace-normalized Pauli basis $\tau_0=I_2/\sqrt2$, $\tau_r=\sigma_r/\sqrt2$ for $r=1,2,3$, and an orthonormal Hermitian basis $(t_\mu)_{\mu=1}^{k^2}$ of $\operatorname{Herm}(k)$.

The exact color inertia $\Lambda_y=\sum_i\operatorname{ad}_{y_i}^*\operatorname{ad}_{y_i}$ has

| Color sector | Inertia eigenvalue | Multiplicity |
| --- | ---: | ---: |
| $\tau_1\otimes\operatorname{Herm}(k)$ | $4a^2/N$ | $k^2$ |
| $\tau_3\otimes\operatorname{Herm}(k)$ | $4b^2/N$ | $k^2$ |
| $\tau_2\otimes\operatorname{Herm}(k)$ | $4x^2/N$ | $k^2$ |
| $\tau_0\otimes\mathfrak{su}(k)$ | $0$ | $k^2-1$ |

The last sector is the stabilizer algebra. For a stabilizer-fixed fiber vector $\Omega$, its physical orbit extension has ordinary Cartesian kinetic density $h^2\langle G\Omega,\Lambda_y^\dagger G\Omega\rangle$. The corresponding angular density is

$$
q_{\rm orb}[\Omega]
=h^2x^2
\langle G\Omega,\Lambda_y^\dagger G\Omega\rangle.
\tag{5}
$$

This is a necessary part of its ordinary angular derivative. It includes every nonzero orbit direction and does not assign an independent kinetic operator on a quotient.

## Full pure sea before selected replacement

Set

$$
u=\frac a x,\qquad v=\frac b x,\qquad u^2+v^2=1,\qquad
r=u^2v^2.
\tag{6}
$$

On the four-dimensional Pauli color space, let $L_r$ be the real cross-product matrix on the three nonscalar coordinates, extended by zero on the scalar coordinate. Let $S_r$ interchange the scalar coordinate with coordinate $r$.

The normalized real skew Yukawa matrix is

$$
T=uL_3\gamma_1+vL_1\gamma_2,\qquad T^3=-T.
\tag{7}
$$

Thus $P_{\rm ker}=I+T^2$ is its zero-mode projection. Choose two unused gamma matrices and put $J_\gamma=\gamma_\ell\gamma_m$. The full pure sea covariance used here is

$$
K_{\rm sea}=\varepsilon T+(I+T^2)J_\gamma,
\tag{8}
$$

where $\varepsilon$ is the sign selecting the negative Yukawa sea. The two parts have orthogonal support, and $K_{\rm sea}^2=-I$.

The covariance acts on the Pauli color and spin factors, tensored with the identity on $\operatorname{Herm}(k)$. It preserves the scalar color line. Every adjoint generator annihilates that line, so including or removing it makes no difference to the charge-commutator traces below.

All total color means vanish by the unused-gamma symmetry established in the preceding note. Therefore

$$
\langle G_X^2\rangle_{\rm sea}
=\frac1{16}\|[A_X,K_{\rm sea}]\|_{\rm HS}^2.
\tag{9}
$$

The sign $\varepsilon$ does not affect the following squared traces.

## Finite color and spin trace

For $X=\tau_r\otimes t_\mu$, the real adjoint action decomposes as

$$
A_X=\frac1{\sqrt2}
\left(
L_r\otimes\{t_\mu,\cdot\}
+S_r\otimes(-i[t_\mu,\cdot])
\right).
\tag{10}
$$

The spin factor is implicit. Completeness of the Hermitian $k$-by-$k$ basis gives

$$
\begin{gathered}
\sum_\mu\|\{t_\mu,\cdot\}\|_{\rm HS}^2
=2k(k^2+1),\\
\sum_\mu\|-i[t_\mu,\cdot]\|_{\rm HS}^2
=2k(k^2-1).
\end{gathered}
\tag{11}
$$

The mixed trace is zero. One can verify (11) from $\sum_\mu t_\mu^2=kI$ and $\sum_\mu t_\mu Xt_\mu=\operatorname{Tr}(X)I$.

Only fixed-dimensional Pauli and spin traces remain. They are

$$
\begin{aligned}
\|[S_r,K_{\rm sea}]\|_{\rm HS}^2
&=64\,(u^2,1,v^2)_r,\\
\|[L_r,K_{\rm sea}]\|_{\rm HS}^2
&=64\,(u^2,1-2u^2v^2,v^2)_r.
\end{aligned}
\tag{12}
$$

For completeness, the two components of (8) have orthogonal spin grades in these traces. The $T$ part gives $32(u^2,1,v^2)$ in each line. On the nonscalar color space,

$$
I+T^2
=\operatorname{diag}(v^2,0,u^2)
+uvL_2\gamma_{12}.
\tag{13}
$$

The kernel-projection part contributes another $32(u^2,1,v^2)$ to the $S_r$ line, and $32(u^2,(u^2-v^2)^2,v^2)$ to the $L_r$ line. This proves (12), including the middle coefficient that survives inverse-inertia weighting.

Let

$$
\mathcal S_r
=\sum_{\mu=1}^{k^2}
\langle G_{\tau_r\otimes t_\mu}^2\rangle_{\rm sea}.
\tag{14}
$$

Combining (9)--(12) gives

$$
\mathcal S_r
=\frac1{16}
\left[
(k^3-k)\|[S_r,K_{\rm sea}]\|_{\rm HS}^2
+(k^3+k)\|[L_r,K_{\rm sea}]\|_{\rm HS}^2
\right].
\tag{15}
$$

Therefore the exact sector variances are

$$
\boxed{
\mathcal S_1=N^3u^2,\qquad
\mathcal S_3=N^3v^2,\qquad
\mathcal S_2=N^3-(N^3+4N)u^2v^2.
}
\tag{16}
$$

The stabilizer generators have zero variance because the covariance commutes with their one-particle action and the pure vacuum is stabilizer fixed.

## Exact sea orbit cost

Insert (16) and the inertia table into (5):

$$
\begin{aligned}
q_{\rm orb}^{\rm sea}
&=h^2x^2\left(
\frac N{4a^2}\mathcal S_1+
\frac N{4b^2}\mathcal S_3+
\frac N{4x^2}\mathcal S_2
\right)\\
&=\boxed{
\frac{N^4}{4d^2}(3-r)-\frac{N^2}{d^2}r
}.
\end{aligned}
\tag{17}
$$

This finite-$N$ formula is for the specified full pure sea and zero-mode covariance (8). It is not a minimization over all possible zero-mode occupations.

## Total selected-mode correction

The actual vector in the preceding note uses the selected covariance on the $32$-dimensional real active space $W$ and the ground sea of the inactive compression. Let its full covariance be $K_0$.

The difference from (8) is supported in the cyclic subspace

$$
\mathcal L=\operatorname{span}(W,\mathcal A_yW,\mathcal A_y^2W),
\qquad \dim\mathcal L\le96.
\tag{18}
$$

Indeed $\mathcal A_y^3=-\nu_0^2\mathcal A_y$, so $\mathcal L$ is invariant under $\mathcal A_y$. It is also invariant under $J_\gamma$, since the active space is and $J_\gamma$ commutes with the Yukawa matrix. On $\mathcal L^\perp$ the active projection is absent, the inactive compression equals the original matrix, and the two sea constructions coincide. Thus

$$
\Delta K=K_0-K_{\rm sea},\qquad
\operatorname{rank}\Delta K\le96,\qquad
\|\Delta K\|\le2.
\tag{19}
$$

An estimate per color direction is unnecessary and would lose the number of directions. Instead let $A_a$ be the complete one-particle color generators and $w_a$ the positive inertia inverse eigenvalues, extended by zero on the stabilizer. For fixed $a,b>0$,

$$
\max_aw_a\le CN,\qquad
\left\|\sum_aw_aA_a^*A_a\right\|\le CN^2.
\tag{20}
$$

The second bound uses the complete adjoint Casimir $\sum_aA_a^*A_a=2NI$. The weighted channel $\mathcal L_w(X)=\sum_aw_aA_aXA_a$ therefore obeys $\|\mathcal L_w(X)\|\le CN^2\|X\|$.

For a pure covariance with zero color means, the weighted variance is

$$
\frac18\left(
\sum_aw_a\|A_a\|_{\rm HS}^2
-\operatorname{Tr}(\mathcal L_w(K)K)
\right).
\tag{21}
$$

Both $K_0$ and $K_{\rm sea}$ have exactly zero color means. Subtract their formulas in (21), move the weighted channel across the trace, and use (19)--(20). The entire change is at most $CN^2$ before multiplication by $h^2x^2$. Consequently

$$
\boxed{
q_{\rm orb}[\Omega_N]
=q_{\rm orb}^{\rm sea}+O(h).
}
\tag{22}
$$

This retains the selected vacuum exactly. The error is controlled by a finite-rank trace estimate after the complete weighted color sum.

## Comparison with the actual angular budget

For the balanced family, choose

$$
a^2b^2=\frac{xN^3}{d^{3/2}},\qquad
U=\frac{2xN}{\sqrt d}.
\tag{23}
$$

The full Yukawa floor then equals $-2U$, and the selected sea obeys $\|B\Omega_N\|=O(h)$. For fixed feasible radius, $r\to x^{-3}$, and (17)--(22) yield

$$
q_{\rm orb}[\Omega_N]
=\frac{3-x^{-3}}4+O(h).
\tag{24}
$$

The angular budget of an actual packet with the accepted radial source is

$$
2Ux^2-\frac{81}{4}
=4x^3-\frac{81}{4}+O(h).
\tag{25}
$$

Thus the limiting necessary inequality for this sea to fit within that budget is

$$
4x^3-\frac{81}{4}\ge\frac{3-x^{-3}}4.
\tag{26}
$$

On the feasible branch $x^3\ge4$, equation (26) is equivalent to (3): with $z=x^3$, it is $16z^2-84z+1\ge0$. It removes a small interval above the scalar threshold $z=81/16$, but does not remove the chosen $x=2$ fiber.

At $x=2$, $r\to1/8$, so (24)--(25) give precisely (1)--(2). The Cartesian orbit density is correspondingly $23/128+O(h)$. The large positive angular margin remains available for horizontal derivatives; this statement does not prove that those derivatives can satisfy all actual constraints.

## Scope and provenance

The forced orbit derivative is nonzero, as required by the negative Yukawa expectation and the full Casimir. Its exact scale is nevertheless too small to exclude the specified balanced $x=2$ sea. The remaining spatial question concerns horizontal variation, the moving polarization, and the full coupled source. The present calculation cannot replace those by a pointwise fiber choice.

The earlier general orbit identity and four-block inertia results were used only to locate the existing interface. The new content is the exact three-sector Pauli covariance (12)--(16), its inverse-inertia sum (17), the complete selected-mode error bound (18)--(22), and the explicit budget comparison (23)--(26). One targeted helper independently derived the finite Pauli trace and weighted Casimir estimate. No native packet or eigenstate was constructed. No external source, forum, partner, other research unit, shared metadata edit, or git action was used.
