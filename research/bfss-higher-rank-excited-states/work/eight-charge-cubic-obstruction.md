# Cubic derivative obstruction

Date: 2026-10-12. Status: exact finite-dimensional algebra, pending independent review. This note excludes a proposed simplification of the [full eight-charge Gaussian](superspin-eight-charge-trial.md); it does not evaluate its norm or energy.

## Result

The connected term in which two kinetic derivatives hit the same quadratic potential coefficient **does not vanish**, including after antisymmetrization in three positive-$h$ charge labels. Its restriction to the six middle charges is nonzero for every one of the twenty charge triples.

The term annihilates the undressed fermion seed and the immediate top-pair boundary, but it does not annihilate all gauge-invariant fermion states. Therefore neither a universal Fierz identity nor a gauge Ward identity permits its deletion from the full derivative expansion.

There is nevertheless an exact Fierz reduction: the cubic tensor factors through a gamma-traceless vector-spinor with only $128$ components, as described below.

## Tensor

Use the complex Jordan–Wigner convention of [the complex-charge reduction](eight-charge-complex-reduction.md), with $\gamma^9=\sigma_z^{\otimes4}$ and $\gamma^{IJ}=\frac12[\gamma^I,\gamma^J]$. Let

$$
K_v=-i\sum_{I,A}\theta^A(\gamma^Iv)\partial_{IA},\qquad
V_v=-\sum_{I<J,A,B,C}f_{ABC}X_I^AX_J^B\theta^C(\gamma^{IJ}v).
$$

The part of $K_vK_w(V_z\phi)$ in which both derivatives hit the coefficient of $V_z$ is

$$
\sum_{I,J,A,B,C}f_{ABC}
\theta^A(\gamma^Iv)\theta^B(\gamma^Jw)
\theta^C(\gamma^{IJ}z)\phi.
$$

Define the cyclic sum of this expression by $\mathfrak T(v,w,z)\phi$. It is already antisymmetric in $v,w,z$: exchanging $v,w$ gives a minus sign after exchanging $I,J$ and $A,B$, and the cyclic sum completes the antisymmetrization. No normalization factor $1/3$ is included here.

For a fixed ordered color triple $(A,B,C)=(1,2,3)$, the coefficient of

$$
\theta^1(e_a)\theta^2(e_b)\theta^3(e_c)
$$

is $f_{123}$ times

$$
\mathsf T_{abc}(v,w,z)
=\sum_{\mathrm{cyclic}(v,w,z)}\sum_{I,J}
\sum_{\pi\in S_3}
(\gamma^Iv)_{a_{\pi(1)}}
(\gamma^Jw)_{a_{\pi(2)}}
(\gamma^{IJ}z)_{a_{\pi(3)}},
\quad (a_1,a_2,a_3)=(a,b,c).
\tag{1}
$$

The spinor symmetrization occurs because interchanging two colors contributes one sign from $f_{ABC}$ and another from the fermions. Repeated colors have zero structure constant, so no Clifford contraction modifies this argument.

## Exact witness

Take three middle charge parameters

$$
v=e_{0010},\qquad w=e_{0011},\qquad z=e_{0100}.
$$

Direct signed-permutation multiplication of the nine gamma matrices gives

$$
\boxed{\mathsf T_{0010,0010,0101}(v,w,z)=-12.}
\tag{2}
$$

All three displayed fermion components are seed annihilators. At colors with $f_{123}\ne0$, the coefficient (2) gives a nonzero matrix element of $\mathfrak T$ from a three-creator state to the seed. Equivalently, $\mathfrak T^*s\ne0$. The operator $\mathfrak T$ is gauge invariant, since its color indices contract with the invariant tensor $f$; the seed is also gauge invariant. Hence $\mathfrak T^*s$ is a physical, coordinate-independent fermion state, and

$$
\langle s,\mathfrak T\mathfrak T^*s\rangle
=\|\mathfrak T^*s\|^2>0.
\tag{3}
$$

Thus the cubic term is not an operator that vanishes on the physical subspace.

Every positive-charge triple has positive total $h$. It follows that $\mathfrak T s=0$, because $s$ is the maximal-$h$ fermion state. For a triple of middle charges, the possible nonzero normal-ordered terms either contain a top annihilator or contain three middle annihilators. The immediate top-pair boundary has at most two middle creators and no bottom creators, so $\mathfrak T$ also kills that boundary. Later middle charges create the additional fermions on which the cubic term acts, making this initial cancellation insufficient for the full product.

## Vector-spinor reduction

Define

$$
r_I(v,w,z)=\sum_{\mathrm{cyclic}(v,w,z)}\sum_J
(v^tC\gamma^{IJ}w)\gamma^Jz.
\tag{4}
$$

The following identities hold for arbitrary complex spinors $v,w,z$:

$$
\sum_I\gamma^Ir_I=0,
\qquad
\boxed{
\mathsf T_{abc}
=\frac12\sum_{\pi\in S_3}\sum_I
(\gamma^IC)_{a_{\pi(1)}a_{\pi(2)}}
(r_I)_{a_{\pi(3)}}.
}
\tag{5}
$$

These are finite gamma-matrix identities. All maps are alternating and trilinear in $v,w,z$, so checking them on the $\binom{16}{3}=560$ distinct basis triples proves them universally. The certificate below performs this complete check using exact Gaussian-integer arithmetic, including a zero gamma trace on every basis triple. The result is independent of the displayed gamma frame by covariance.

In a real orthonormal spinor frame, where $C=I$, equation (5) gives the compact operator formula

$$
\boxed{
\mathfrak T(v,w,z)
=\frac12\sum_{I,A,B,C} f_{ABC}
\bigl(\theta^A\cdot\gamma^I\theta^B\bigr)
\theta^C(r_I).
}
\tag{6}
$$

The factor $1/2$ follows by replacing the unsymmetrized coefficient by $\mathsf T/6$ and using the spin symmetry of the color-contracted three-fermion product. Thus every connected cubic block is a component of the same gamma-traceless vector-spinor current; its relevant coefficient space has dimension $9\cdot16-16=128$. This can reduce the representation cost of the full derivative expansion, but it does not remove its cubic blocks.

## Complementary contraction

The cubic term also survives a contraction against the complementary three middle free creation symbols. This tests the particular charge subspace used by the eight-charge construction.

Order the six middle parameters as

$$
m=(e_{0010},e_{0011},e_{0100},e_{0101},e_{1000},e_{1001}).
$$

At the embedded-SU(2) configuration $X_1=T_1,X_3=T_2,X_5=T_3$, normalize $f_{123}=1$. Let $c_j^A$ be the seed creation projection of $\gamma^{2A-1}m_j$, and contract each of the three fermion factors in a cyclic cubic tensor against $c_j$ using the invariant bilinear metric $C$. Sum the resulting $3\times3$ determinant over the color tensor $f$. Call the result $B(S,S^c)$, where the cubic charge labels occupy the ordered three-element subset $S$ and the creation labels occupy its ordered complement. Then

$$
B(\{1,2,3\},\{4,5,6\})=18,
\qquad
\boxed{\sum_{|S|=3}\operatorname{sgn}(S,S^c)B(S,S^c)=288.}
\tag{7}
$$

These are determinant contractions, with the common kinetic/Gaussian phases omitted. A vacuum expectation with all three annihilators placed before three creators introduces the usual additional sign $(-1)^3$. Equation (7) is not asserted to be a coefficient of the full trial: other derivative partitions still contribute and may cancel particular components. It proves that the proposed termwise omission of connected cubic blocks is invalid even in the full six-label exterior combination.

## Certificate

The [signed-permutation certificate](eight-charge-cubic-obstruction.py) evaluates (1)–(7) using only Gaussian-integer arithmetic, with no random sampling. It finds nonzero tensors for $38$ of the $56$ positive-charge triples and all $20$ middle-charge triples, and verifies the universal vector-spinor reduction on all $560$ basis triples. Run from the unit root:

```sh
uv run --no-project python work/eight-charge-cubic-obstruction.py
```

The surviving route is a derivative expansion retaining blocks of size three, or a further identity that combines such blocks with other terms. This calculation establishes no closed Pfaffian formula for the complete trial.
