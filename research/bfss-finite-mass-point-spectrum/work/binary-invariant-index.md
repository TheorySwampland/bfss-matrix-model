# Residual invariant index of the selected binary oscillator

## Result

Restricting the selected nonlinear oscillator to residual gauge singlets does not restore its transpose-reflection index at larger rank. With the grading normalized to be positive on the unperturbed $1+1$ vacuum,

$$
\boxed{
\operatorname{ind}_{G}\!\left(D_t\big|_{\mathcal H^{S(U(n)\times U(m))}}\right)
=\begin{cases}
256,&n=m=1,\\
0,&\max(n,m)\ge2.
\end{cases}
}
\tag{1}
$$

There are two direct explanations of the larger-child vanishing. The twined invariant character has a Haar integrand that vanishes at every group element. More strongly, an explicit gauge-invariant cubic Clifford unitary anticommutes with both the selected charge and the reflection grading whenever either child has size at least two. It pairs the positive and negative graded kernel spaces at every coupling, including after imposing the residual gauge constraint.

Neither statement proves absence of zero modes. Equation (1) says that this grading gives no protected lower count beyond the $1+1$ split. The new cubic pairing also explains why merely taking gauge singlets cannot change that conclusion.

The unit's [ENTRY.md](../ENTRY.md) was reread in full. This is a new invariant-theoretic continuation of [Nonlinear selected binary oscillator](binary-selected-oscillator.md), not an independent audit of its previous gap estimate. The calculation concerns its specified frozen selected operator on the complete fast Hilbert space. No fast occupation cutoff, slow kinetic operator, or additional physical spectral claim is introduced. The derivation is elementary and uses no external character table or source. It is pending independent review.

## General reflection

Use the real Hermitian color bracket $[X,Y]=-i(XY-YX)$ and the scalar binary axis of the selected-oscillator note. Let $R$ be transpose on the real off-block color space, equivalently entrywise conjugation of each complex rectangular matrix $Z_r$. Let $\tau$ be transpose on the slow algebra

$$
\mathfrak k_0=\mathfrak{su}(n)\oplus\mathfrak{su}(m)\oplus\mathbb RT_{n,m}.
\tag{2}
$$

Both are orthogonal involutions. Transpose reverses the Hermitian bracket, so the quadratic slow-color vector in the selected charge obeys

$$
b(Rz)=-\tau b(z).
\tag{3}
$$

In the canonical fast Clifford coordinates of that note,

$$
E=\alpha\cdot p+d\,\beta\cdot z,
\qquad D_t=E+t\theta_s(b(z)).
\tag{4}
$$

Let $P_R$ implement the bosonic reflection. Let $F_{-R}$ be the even fast Spin lift sending both $\alpha$ and $\beta$ to $-R\alpha$ and $-R\beta$. In the fast oscillator Fock representation this is exterior second quantization of $-R$, with its phase fixed to act as $+1$ on the fast fermionic vacuum. Let $S_\tau$ be the slow Spin lift of $I_{16}\otimes\tau$, with the analogous number-conserving vacuum convention below. Define

$$
G=P_RF_{-R}S_\tau.
\tag{5}
$$

Each factor is a self-adjoint involution, and the two Clifford factors are even and commute. Thus $G^*=G$ and $G^2=I$. The simultaneous action on the coordinate and Clifford coefficients sends $E$ to $-E$. Equation (3), followed by the slow lift, sends $\theta_s(b)$ to its negative. Hence

$$
\boxed{\quad GD_tG=-D_t\qquad\text{for every }t.\quad}
\tag{6}
$$

For the $1+1$ split, $R$ fixes the eight real $x$ coordinates and reverses the eight $y$ coordinates. Equation (5) is then exactly $P_y(-1)^{N_{x,F}}$ from the preceding note, with no slow transpose factor.

The lift phases used here are consistent Spin phases. On the fast annihilator space, $\det(-R)=(-1)^{8M}=1$. On the eight-complex-copy slow space, $\det(I_8\otimes\tau)=(-1)^{8a}=1$, where $a=[n(n-1)+m(m-1)]/2$. Their exterior lifts therefore realize the corresponding even real Clifford rotations without an additional nontrivial character. In particular $G$ acts on the unperturbed fast vacuum as $S_\tau$.

## Gauge normalization

Write $K=S(U(n)\times U(m))$ and let $\kappa(g)=\bar g$ on its two blocks. Transpose satisfies

$$
R\operatorname{Ad}_gR=\operatorname{Ad}_{\kappa(g)}
\quad\text{on the off-block space},
\qquad
\tau\operatorname{Ad}_g\tau=\operatorname{Ad}_{\kappa(g)}
\quad\text{on }\mathfrak k_0.
\tag{7}
$$

Consequently the full physical residual action $U_K(g)$ obeys

$$
G U_K(g)G^{-1}=U_K(\kappa(g)).
\tag{8}
$$

There is no unresolved projective sign in (8): the Clifford transformations agree on the Lie algebra, the chosen actions agree at the identity, and $K$ is connected. Thus $G$ need not commute with each gauge element, but it preserves the singlet subspace. The selected charge is gauge invariant and this subspace reduces it.

At $t=0$, the fast Gaussian and fermionic vacuum form a neutral gauge singlet, as in the scalar principal band. The slow residual center acts trivially. Therefore

$$
\ker D_0\big|_{\mathcal H^K}
\simeq S_s^{SU(n)\times SU(m)}.
\tag{9}
$$

The residual central quotient imposes no further condition on (9). The compact-resolvent selected operator and its invariant restriction have finite-dimensional kernels, so the grading trace defining (1) is well defined on the entire fast space.

## Invariant character

Pair the sixteen real slow spin components into eight complex fermions. With the vacuum convention used in (5), the slow Clifford representation is

$$
S_s\simeq
\Lambda^\bullet(\mathbb C^8\otimes\mathfrak{sl}_n)
\otimes\Lambda^\bullet(\mathbb C^8\otimes\mathfrak{sl}_m)
\otimes\Lambda^\bullet\mathbb C^8.
\tag{10}
$$

The last factor is the relative-center Clifford module and has dimension $256$. Transpose acts trivially there. For one child define

$$
I_k=\operatorname{Tr}\left[
\Lambda^\bullet(I_8\otimes\tau)
\big|_{(\Lambda^\bullet(\mathbb C^8\otimes\mathfrak{sl}_k))^{SU(k)}}
\right],
\qquad I_1=1.
\tag{11}
$$

Because transpose normalizes the group, it commutes with Haar projection even when it does not commute with each group element. Exterior-algebra trace gives the exact formula

$$
\boxed{\quad
I_k=\int_{SU(k)}
\det_{\mathfrak{sl}_k}\!\left(I+\tau\operatorname{Ad}_g\right)^8\,dg,
\qquad
\operatorname{Tr}_{\ker D_0\cap\mathcal H^K}G=256I_nI_m.
\quad}
\tag{12}
$$

The determinant in (12) is on the complexification of the real Hermitian traceless space. It is not obtained by inserting the Lie automorphism $-\tau$ in place of transpose; that sign would change the character being computed.

## Pointwise vanishing

For every $g\in SU(k)$ with $k\ge2$, the orthogonal operator $A_g=\tau\operatorname{Ad}_g$ on Hermitian traceless matrices has eigenvalue $-1$. Here is an elementary proof that does not invoke a classification of twisted conjugacy classes.

Let $\mathcal K$ be ordinary conjugation on $\mathbb C^k$ and put

$$
J=\bar g\mathcal K,
\qquad U=J^2=\bar gg.
\tag{13}
$$

Then $J$ is antiunitary and $A_g(X)=JXJ^{-1}$ on Hermitian matrices. For a skew-Hermitian matrix $Y$, the Hermitian matrix $X=iY$ satisfies $A_g(X)=-X$ precisely when $JYJ^{-1}=Y$. Such a fixed skew-Hermitian $Y$ is automatically traceless: its trace is imaginary by skew-Hermiticity and real because antiunitary conjugation conjugates the trace.

If $U^2\ne I$, the matrix $Y=U-U^{-1}$ is nonzero, skew-Hermitian and fixed by $J$, since $J$ commutes with $J^2$. If $U^2=I$, the $+1$ eigenspace of $U$ carries a real structure and the $-1$ eigenspace carries a quaternionic structure. The fixed skew-Hermitian algebra is $\mathfrak o(p)\oplus\mathfrak{sp}(r)$, where $k=p+2r$. It is nonzero whenever $k\ge2$.

More generally, nonreal eigenvalues of $U$ occur in conjugate pairs. If one representative of each pair has multiplicity $m_\lambda$, the same decomposition gives

$$
\dim\ker(I+A_g)
=\frac{p(p-1)}2+r(2r+1)+\sum_\lambda m_\lambda^2
\ge\left\lfloor\frac k2\right\rfloor,
\qquad k=p+2r+2\sum_\lambda m_\lambda.
\tag{14}
$$

In particular the Haar integrand vanishes at every $g$, and

$$
\boxed{\quad I_k=0\quad(k\ge2).\quad}
\tag{15}
$$

This proves the invariant index at $t=0$ without confusing the full slow Clifford trace with the singlet trace. Compact-resolvent continuation would preserve it. The next construction proves the same cancellation directly for every $t$.

## Gauge-invariant Clifford pairing

Suppose one child has size $k\ge2$. Use a trace-orthonormal Hermitian basis $t_a$ of that child with $[t_a,t_b]=f_{abc}t_c$ in the real Hermitian bracket, and define the selected slow Clifford components

$$
\xi_a=v^{\mathsf T}\theta_s^a,
\qquad \{\xi_a,\xi_b\}=\delta_{ab}.
\tag{16}
$$

The spinor $v$ is real and normalized. Since every $\gamma^{rs}$ is real skew, $v^{\mathsf T}\gamma^{rs}v=0$. Each $\xi_a$ therefore anticommutes with $\mathcal B_2=\theta_s(b(z))$. It also anticommutes with the odd fast charge $E$. Hence $\{\xi_a,D_t\}=0$.

Define the cubic Cartan Clifford element

$$
\mathscr C_k=\frac i6\sum_{a,b,c}f_{abc}\xi_a\xi_b\xi_c.
\tag{17}
$$

It is Hermitian, odd, and gauge invariant. Its square is scalar. Indeed the possible degree-four Clifford term in the square is proportional to $f_{a[bc}f_{de]a}$ and vanishes by Jacobi; the scalar contraction gives

$$
\mathscr C_k^2
=\frac1{48}\sum_{a,b,c}f_{abc}^2I
=\frac{k(k^2-1)}{24}I.
\tag{18}
$$

The final equality uses the trace-normalized adjoint Casimir $\sum_{b,c}f_{abc}f_{dbc}=2k\delta_{ad}$. Thus

$$
J_k=\sqrt{\frac{24}{k(k^2-1)}}\,\mathscr C_k
\tag{19}
$$

is a bounded self-adjoint unitary. It preserves residual gauge singlets. Because it is a cubic product of Clifford generators anticommuting with $D_t$, it also anticommutes with $D_t$.

Transpose is a Lie anti-automorphism, so its action on the invariant color three-form $f_{abc}$ is negative. The fast and coordinate factors of $G$ leave this slow cubic unchanged; its slow transpose factor negates it. Consequently

$$
\boxed{\quad
J_k^2=I,\qquad
\{J_k,D_t\}=0,\qquad
\{J_k,G\}=0,\qquad
[J_k,U_K(g)]=0.
\quad}
\tag{20}
$$

These identities hold on the compact smooth core and extend to the selected operator domain, since $J_k$ is a bounded constant Clifford multiplier. They have no occupation restriction. In particular

$$
J_k:\ker D_t\cap\mathcal H^K\cap\ker(G-I)
\longrightarrow
\ker D_t\cap\mathcal H^K\cap\ker(G+I)
\tag{21}
$$

is an isometric bijection. This proves zero invariant reflection index at every $t$ whenever a child is nontrivial. It also proves that any kernel in that case has equal positive and negative graded dimensions; it supplies no upper bound or vanishing statement for either dimension.

## Small child count

For $k=2$, the adjoint weights are $q,1,q^{-1}$. The ordinary character of the eight-copy exterior algebra is

$$
\operatorname{ch}\Lambda^\bullet(\mathbb C^8\otimes\mathfrak{sl}_2)
=2^8q^{-8}(1+q)^{16}.
\tag{22}
$$

The multiplicity of the trivial $SU(2)$ representation is the zero-weight coefficient minus the coefficient of the next integer weight. Therefore

$$
s_2:=\dim\bigl(\Lambda^\bullet(\mathbb C^8\otimes\mathfrak{sl}_2)\bigr)^{SU(2)}
=2^8\left[\binom{16}{8}-\binom{16}{9}\right]
=366080.
\tag{23}
$$

Here $-\tau$ is inner, so transpose acts on gauge singlets as exterior-degree parity. Its two eigenspaces both have dimension $183040$. Tensoring the two child invariant spaces and the center factor gives the following exact unperturbed counts.

| Split | Residual-invariant kernel dimension at $t=0$ | $G=+1$ dimension | $G=-1$ dimension | Index |
| --- | ---: | ---: | ---: | ---: |
| $1+1$ | $256$ | $256$ | $0$ | $256$ |
| $2+1$ | $93716480$ | $46858240$ | $46858240$ | $0$ |
| $2+2$ | $34307728998400$ | $17153864499200$ | $17153864499200$ | $0$ |

The large kernel counts in this table are for the unperturbed frozen oscillator, whose slow Clifford variables cost no energy. They are not claims about the kernel dimension at $t=1$. At nonzero coupling the cubic pairing (20) remains exact, while the total kernel count can change in balanced graded pairs.

## Physical scope

The result closes the specific possibility that the residual singlet projection might rescue this transpose-reflection index. It does not rule out another index, another symmetry, or actual zero modes of the nonlinear selected oscillator at growing rank.

The cubic pairing is specific to the frozen charge. Adding the slow kinetic charge destroys the simple anticommutation with $\xi_a$: its anticommutator contains the slow momentum coefficient $v^{\mathsf T}\gamma^Iv\,p_I^a$. The broader child-curvature and reconstructed-connection terms described in the selected-oscillator note also remain. Consequently (1) and (20) are not index statements for the canonical physical BFSS Hamiltonian and do not determine its positive point spectrum.
