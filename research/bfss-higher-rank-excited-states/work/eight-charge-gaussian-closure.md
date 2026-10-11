# Gaussian closure of the middle charge

Date: 2026-10-12. Status: new algebraic reduction with an exact coefficient certificate, pending review. This concerns the complete differential charges at finite coupling. It does not evaluate the eight-charge energy.

The first middle charge preserves the pure Gaussian boundary from the [complex-charge reduction](eight-charge-complex-reduction.md). The second generally breaks single-Gaussian closure, but its result is a sum of at most four pure Gaussian states. Thus replacing every differential charge by its pointwise Gaussian-conjugated symbol is incorrect; a small exact mixture is nevertheless available after four of the eight charges have acted.

## First charge

Let $A=e^{-|X|^2/2}$ and write the two-top-charge boundary as

$$
B_0=a+u\wedge v,
\qquad a=-3igW(Z),\quad u=gu_0(Z),\quad v=gu_1(Z).
$$

Its coefficients are holomorphic in $Z_j=X_{2j-1}+iX_{2j}$. Its fermions are all negative-middle modes, with $h=-1/2$; it has no bottom modes of $h=-3/2$. For a middle charge parameter $v_i$, put

$$
k_i^\mu=e_A\otimes\gamma^Iv_i,
\qquad
w_i=i\sum_\mu X_\mu k_i^\mu+gV_i,
\qquad
\widetilde D_i=A^{-1}D_iA=L_{w_i}-i\sum_\mu L_{k_i^\mu}\partial_\mu.
\tag{1}
$$

Here $V_i$ denotes the one-particle coefficient vector of the potential charge and $L_w=w^t\theta$; the combined index is $\mu=(I,A)$.

Every holomorphic fermion-valued polynomial $F(Z)$ supported in the negative-middle modes satisfies

$$
\sum_\mu L_{k_i^\mu}\partial_\mu F=0.
\tag{2}
$$

Indeed, flipping either positive first-three spinor bit produces a creator multiplying $\partial_x+i\partial_y=2\partial_{\bar Z}$, which annihilates its holomorphic coefficient. Flipping the unique negative bit produces a top annihilator; that annihilator contracts only a bottom fermion, which is absent. The remaining gamma matrices multiply transverse derivatives, and the coefficient is independent of those coordinates.

Consequently

$$
\widetilde D_1B_0=L_{w_1}B_0.
\tag{3}
$$

The boundary is a pure even Gaussian, including its limiting chart at $a=0$. A nonzero linear Clifford operator maps a pure Gaussian to a pure Gaussian. Thus the first middle output remains a pure odd Gaussian exactly.

## Second charge

Applying a different middle charge gives the exact identity

$$
\boxed{
\widetilde D_2\widetilde D_1B_0
=L_{w_2}L_{w_1}B_0+\Omega_{21}B_0-i\beta_{21}\cdot\partial B_0,
}
\tag{4}
$$

where

$$
\Omega_{21}=-i\sum_\mu L_{k_2^\mu}L_{\partial_\mu w_1},
\qquad
\beta_{21}^\mu=(k_2^\mu)^tw_1.
\tag{5}
$$

To obtain (4), commute $L_{k_2^\mu}$ through $L_{w_1}$ in the derivative of their product, then use (2). These are actual ordered Clifford products; their derivatives cannot be dropped.

Normal ordering $\Omega_{21}$ produces an annihilator-pair block and a one-body block $M$. It has no creator-pair block. The operator has total $h=1$, while its coordinate coefficients have degree at most one and hence $h\leq1$. Two negative-$h$ creators would require a coordinate coefficient with $h\geq2$. Its vacuum scalar is also zero: the free part has positive weight and constant coefficients, while the interaction part has a repeated index in its antisymmetric color structure constant.

Write $\alpha(u,v)$ for the scalar obtained from the annihilator-pair block acting on $u\wedge v$. Then the correction in (4) is

$$
\Omega_{21}B_0-i\beta_{21}\cdot\partial B_0
=c+r\wedge v+u\wedge s,
\tag{6}
$$

with

$$
c=\alpha(u,v)-i\beta_{21}\cdot\partial a,
\qquad
r=Mu-i\beta_{21}\cdot\partial u,
\qquad
s=Mv-i\beta_{21}\cdot\partial v.
\tag{7}
$$

The first term in (4) is one pure Gaussian. Each of the three terms in (6) is a scalar vacuum or a decomposable two-particle state, hence also Gaussian when nonzero. This proves an exact pointwise mixture of at most four Gaussian states. The amplitudes must be retained coherently: their norm includes cross terms.

For the useful ordering in which $v_1,v_2$ have the same first-three minus-bit position and opposite fourth signs, the three correction branches in (6) are again holomorphic and supported in negative-middle modes. The one-body block acting on $u,v$ can use only $Z$ coefficients by its $h$ weight. Likewise the vector field $\beta\cdot\partial_Z$ can use only holomorphic quadratic coefficients. A possible transverse-coordinate scalar from the annihilator-pair interaction block vanishes: both annihilators have identical first-three bits, so it contracts the same gradient color vector twice with an antisymmetric color tensor. Equation (2) therefore applies again to each correction branch when the next middle charge acts. Derivatives of the main $L_{w_2}L_{w_1}B_0$ branch still remain.

## Exact obstruction

The [certificate](eight_charge_gaussian_closure.py) works over $\mathbb Q(i)[h]$ in an embedded three-color SU(2) algebra, normalized by $[T_1,T_2]=T_3$ cyclically. The coupling in this normalization is denoted $h$. Set

$$
X_1=T_1,\quad X_3=T_2,\quad X_5=T_3,
\qquad X_I=0\quad(I\notin\{1,3,5\}),
$$

and take the two middle parameters with spinor bits $0010$ and $0011$. If the second output has exterior components $b_0,b_2,b_4$, then a pure even Gaussian necessarily satisfies

$$
2b_0b_4-b_2\wedge b_2=0.
\tag{8}
$$

The exact computation gives

$$
b_0=-12h^2,
\qquad
\bigl(L_{w_2}L_{w_1}B_0\bigr)_0=-3h^2.
\tag{9}
$$

In the ordered four-mode component with color $T_3$ and spinor bits $1100,1101,1110,1111$, the left side of (8) is

$$
18h^6\neq0\qquad(h\neq0).
\tag{10}
$$

For a trace-orthonormal SU(3) color triple the cyclic bracket constant is $\sqrt2$, so $h=\sqrt2g$ at this configuration and (10) becomes $144g^6$. Spectator colors cannot alter the displayed component: their pointwise symbols vanish; derivative contractions into a spectator vacuum have repeated color indices and vanish. The free spectator scalar vanishes by its positive spin weight. Thus this is also an obstruction for the actual SU(3) trial.

The certificate runs with

```sh
uv run --no-project --with sympy python work/eight_charge_gaussian_closure.py
```

It verifies (3), (9), and (10) with exact coefficients. The resulting four-state representation still requires differentiation through the remaining four middle charges, followed by coherent norm and energy evaluation; those steps are not supplied by Gaussian closure alone.
