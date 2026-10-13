# Moving short sector

Date: 2026-10-14. Status: exact common-kernel and geometric-jet calculation in the collinear resonant coefficient model, pending independent review. The unit [ENTRY.md](../ENTRY.md) was reread in full. This continues the frozen short-sector protection in [the moving-bend algebra](moving-bend-channel-algebra.md), using the actual [aspect rotation](aspect-ratio-clifford-rotation.md) and [internal generator](collinear-internal-transport.md). No full BFSS invariant subspace or radiation conclusion is asserted.

## Result

For one orientation, a nonzero subspace survives every positive aspect ratio, every first bend vertex, and the actual resonant Yukawa operator:

$$
\boxed{\mathcal H_{\mathrm{short}}=\operatorname{Sym}^4_0(S),
\qquad \dim\mathcal H_{\mathrm{short}}=294.}
\tag{1}
$$

Here $S$ is that orientation's physical fast half-spinor representation. Its four factors are two original fast-root Clifford modules and two orthogonal Cartan Clifford modules. The dimension already includes Cartan; there is no remaining factor of $256$.

Equation (1) is the **largest** one-orientation subspace that is annihilated by every merging vertex at every aspect ratio in the physical parallel frame and is invariant under the actual Yukawa operator. Its Yukawa action is zero. All fast and Cartan frame generators needed below also annihilate it, so its protection is not an artifact of freezing a moving collective factor.

The larger equal-spacing frozen protected space has dimension $256\cdot35=8960$. Its first geometric merging derivative has rank $7168$ and kernel dimension $1792$. Combining this derivative with one internal Yukawa action reduces the common kernel exactly to (1). Along a path with nonzero aspect velocity at equal spacing, these are also the kernels of the first and first-two local interaction-frame observation jets, respectively.

## Physical common kernel

Fix the collinearity axis and keep the original normalized root frames and the diagonal Cartan frame parallel. At this order, changing positive root frequencies has no within-occupation Berry matrix: their bosonic squeezing changes occupation by $\pm2$, while the fermionic polarization is fixed. The statement is for the resonant cluster, not the entire finite occupation band.

Write $U=V\oplus S$, with $V$ the bosonic $8$-vector, and let $q_{1,A},q_{2,A}$ be the graded short-root Clifford families. Set

$$
\theta=\arctan\sqrt{b/a},\qquad
\lambda=\frac{(a+b)^3}{2a^3b^3},\qquad
G=\frac12\sum_Aq_{1,A}q_{2,A}.
\tag{2}
$$

The normalized actual splitting maps satisfy

$$
F_v(\theta)=\lambda^{-1/2}K_v(a,b)
=e^{-\theta G}F_v(0),\qquad
F_v(0)x=x\widehat\otimes v_B.
\tag{3}
$$

The endpoint in (3) is an algebraic continuation of the coefficient, not a physical collision configuration. At zero, the all-bend active range is $U\otimes V$ and its orthogonal complement is $U\otimes S$. The generator $G$ exchanges these two spaces. Therefore

$$
\begin{aligned}
\bigcap_{0<\theta<\pi/2,\ v\in V}\ker F_v(\theta)^*
&=(U\otimes S)\cap\ker G\\
&=\operatorname{Sym}^2_0(S)
\subset S_1\otimes S_2.
\end{aligned}
\tag{4}
$$

For the first equality, analyticity extends a common-kernel identity to zero. Its first angular derivative says $G\psi=0$, because $G$ takes the inactive half into the active half. Conversely this equation makes the entire exponential constant on $\psi$.

For the second equality, the pair contraction has no kernel on $V\otimes S$; on $S\otimes S$ its kernel is precisely the symmetric traceless $35_S$. The same elementary pair algebra is recorded explicitly in [the joint short Clifford kernel](joint-short-clifford-kernel.md).

There are three different $35$-spaces in this calculation:

| Space | Factors | Role |
| --- | --- | --- |
| $35_V$ | Bosonic source and bend | Kernel of the all-bend active aspect derivative |
| Frozen $35_S$ | Relative fast spinor and relative Cartan spinor | Equal-spacing Yukawa and merging protection, with collective spectator |
| Physical $35_S$ in (4) | The two original fast-root spinors | Common merging kernel over all aspect ratios, before Yukawa |

The first space cannot replace either of the last two.

## Yukawa restriction

Use fixed orthogonal normalized Cartan generators

$$
E_A=\eta_{1,A}+\eta_{2,A},\qquad
C_A=\frac{\eta_{1,A}-\eta_{2,A}}{\sqrt3},
\qquad
\{E_A,C_B\}=0.
\tag{5}
$$

Each family has anticommutator $2\delta_{AB}$. Thus the complete one-orientation short fiber consists of four graded Clifford modules,

$$
(q_1,q_2,E,C),\qquad
\dim\bigl(U^{\widehat\otimes4}\bigr)=16^4=65536.
$$

Let $T_{ij}=\frac12\sum_A\gamma_{i,A}\gamma_{j,A}$ for these four families. These are skew-Hermitian generators of the family-index $\mathfrak{so}(4)$. The physical short Yukawa operator is

$$
Y_W(a,b)=\frac{i}{\sqrt{2a}}(T_{13}+\sqrt3T_{14})
+\frac{i}{\sqrt{2b}}(T_{23}-\sqrt3T_{24}).
\tag{6}
$$

Consider a subspace inside (4) tensored with the full Cartan module. Its fast part is entirely fermion–fermion. The two terms in (6) send it into orthogonal boson–fermion and fermion–boson outputs. Both outputs are outside (4). Consequently invariance under $Y_W$ at even one positive pair $(a,b)$ forces

$$
(T_{13}+\sqrt3T_{14})\psi=0,
\qquad (T_{23}-\sqrt3T_{24})\psi=0.
\tag{7}
$$

Together with $G\psi=T_{12}\psi=0$, their commutators give all six equations $T_{ij}\psi=0$. For example,

$$
[T_{12},T_{13}+\sqrt3T_{14}]
=-T_{23}-\sqrt3T_{24},
$$

which combines with (7) to give $T_{23}\psi=T_{24}\psi=0$. Commuting these with $T_{12}$ gives $T_{13}\psi=T_{14}\psi=0$, and their commutator gives $T_{34}\psi=0$.

The two-family kernel identity is

$$
\ker T_{ij}
=(\operatorname{Sym}^2_0 V)_{ij}
\oplus(\operatorname{Sym}^2_0 S)_{ij},
\tag{8}
$$

with no mixed-parity kernel. In (8), the notation means the symmetric traceless tensors after identifying the two copies of the same representation. Since the first two factors of $\psi$ are in $S$, the $T_{13}$ and $T_{14}$ conditions force both Cartan factors into $S$ as well. Every pair of indices must then be symmetric and have zero contraction. This is exactly $\operatorname{Sym}^4_0(S)$, of dimension

$$
\binom{11}{4}-\binom92=294.
\tag{9}
$$

Conversely such a tensor is annihilated by every $T_{ij}$, so it satisfies all merges and every positive-length Yukawa operator. This proves the maximality stated in (1). The companion [joint-kernel proof](joint-short-clifford-kernel.md) gives the pair singular values and an explicit nonzero tensor witness. No complete $65536$-dimensional matrix is constructed.

## Moving frame

The Cartan combination used in the Ward factorization is not orthogonal to its collective partner away from equal spacing. This is the point at which retaining a frozen collective spectator would give an incorrect conclusion.

Put $s=a+b$, $k=(2s)^{-1/2}$, and use the moving fast generators

$$
Q_A=\cos\theta\,q_{1,A}+\sin\theta\,q_{2,A},
\qquad
R_A=\sin\theta\,q_{1,A}-\cos\theta\,q_{2,A}.
$$

Then

$$
\begin{aligned}
\zeta&=\sqrt{b/a}\,\eta_1-\sqrt{a/b}\,\eta_2
=\alpha E+\beta C,\\
\alpha&=-\cot2\theta=\frac{b-a}{2\sqrt{ab}},
\qquad \beta=\sqrt3\csc2\theta=\frac{\sqrt3s}{2\sqrt{ab}},\\
Y_W&=ik\sum_A\left[Q_AE_A+R_A(\alpha E_A+\beta C_A)\right].
\end{aligned}
\tag{10}
$$

The $R\cdot E$ term couples what were the relative and collective factors. Every term in (10) nevertheless lies in the six-generator algebra annihilating (1).

For an explicitly orthogonal Cartan frame, let $c=\alpha^2+\beta^2$, choose $\sin\phi=\alpha/\sqrt c$, $\cos\phi=\beta/\sqrt c$, and set

$$
E_\phi=\cos\phi E-\sin\phi C,
\qquad C_\phi=\sin\phi E+\cos\phi C.
$$

The Cartan rotation is generated by $J_C=\frac12\sum_AE_AC_A$. In the fast and Cartan adapted frames the long and short skew connections are

$$
\mathcal A_U=J_C\,d\phi,
\qquad
\mathcal A_W=-G\,d\theta+J_C\,d\phi.
\tag{11}
$$

The normalized splitting matrix is constant in these frames. Since it acts as Cartan identity, its covariant derivative is

$$
\nabla F=\mathcal A_WF-F\mathcal A_U=-GF\,d\theta.
\tag{12}
$$

The Cartan terms cancel only when the long-source transport is included. They cannot cancel the genuine fast normal motion or create an additional merging defect. In the same frame the source Yukawa operator is $ik\,q\cdot(\cos\phi E_\phi+\sin\phi C_\phi)$; the corresponding $Q$ term occurs in the short operator as well.

All generators in (11) annihilate (1). The protected space is already constant in the physical rootwise parallel frame, and every relevant orthogonal Clifford-frame change fixes it pointwise. Multiplication by the short principal energy, arbitrary common scalar slow differential operators, and the complete first bend family preserve it in this specified resonant model.

## First geometric defect

At equal spacing, $\theta_0=\pi/4$, the frozen protected subspace is

$$
\mathcal D_0=(U_Q\widehat\otimes U_E)
\widehat\otimes(\operatorname{Sym}^2_0 S)_{R,C},
\qquad \dim\mathcal D_0=8960.
\tag{13}
$$

Its Yukawa operator reduces to the collective part

$$
Y_0\big|_{\mathcal D_0}=A\big|_{\mathcal D_0},
\qquad A=ik\sum_AQ_AE_A,
$$

because $Z=ik\sqrt3\sum_AR_AC_A$ kills its relative $35_S$. Thus $Y_0$ preserves $\mathcal D_0$.

For an orthonormal bend basis $e_\mu$, define the aggregate first merging derivative

$$
(\mathscr J\psi)_\mu
=\left.\partial_\theta K_{e_\mu}(\theta)^*\psi\right|_{\theta_0}
=\sqrt{\lambda_0}\,F_{e_\mu}(\theta_0)^*G\psi,
\qquad \psi\in\mathcal D_0.
\tag{14}
$$

A possible derivative of $\lambda$ vanishes here because the original merging map kills $\mathcal D_0$. Since $G$ takes its relative fast spinor into the all-bend active vector half,

$$
\boxed{\|\mathscr J\psi\|^2=\lambda_0\|G\psi\|^2.}
\tag{15}
$$

The complete spectrum of the compressed Gram $\lambda_0^{-1}\mathscr J^*\mathscr J$ on $\mathcal D_0$ is

| Eigenvalue | Multiplicity |
| --- | --- |
| $0$ | $1792$ |
| $1$ | $3584$ |
| $3$ | $2560$ |
| $6$ | $896$ |
| $10$ | $128$ |

In particular,

$$
\boxed{
\ker\mathscr J
= (\operatorname{Sym}^3_0 S)_{Q,R,C}
\widehat\otimes U_E,
\qquad \dim\ker\mathscr J=112\cdot16=1792.
}
\tag{16}
$$

The notation again identifies the three copies of $S$. On the orthogonal complement of this kernel, (15) has the sharp lower bound $\lambda_0\|\psi\|^2$. For the ratio coordinate $r=a/b$, the entire Gram is multiplied by $\theta_r^2$; at $r=1$, $\theta_r=-1/4$.

The spectrum requires only a $560$-dimensional tensor calculation before restoring the untouched $U_E$ factor. On $S_Q\otimes\operatorname{Sym}^2_0(S)$, write $T_{ijk}=T_{ikj}$, $\sum_jT_{ijj}=0$, and $c_k=\sum_iT_{iik}$. The compressed Gram is

$$
(BT)_{ijk}=2T_{ijk}-T_{jik}-T_{kij}
+\delta_{ij}c_k+\delta_{ik}c_j.
\tag{17}
$$

It has eigenvalue zero on the $112$-dimensional symmetric traceless rank-three tensor, eigenvalue $3$ on the $160$-dimensional traceless hook tensor, and eigenvalue $10$ on the $8$-dimensional trace vector. A representative of the last summand is $T_{ijk}=\delta_{ij}v_k+\delta_{ik}v_j-\frac14\delta_{jk}v_i$.

On $V_Q\otimes\operatorname{Sym}^2_0(S)$, the Gram is $I+L^*L$, where $L$ contracts the $V_Q,S_R$ pair with the triality tensor. Its image is the gamma-traceless $56$ in $S'\otimes S_C$, and $LL^*=5P_{56}$. Thus its eigenvalues are $1$ on dimension $224$ and $6$ on dimension $56$. One direct calculation writes $(L^*C)_i=P_{\mathrm{sym},0}(g_iC)$ and obtains

$$
LL^*C=4C+\frac12\sum_i g_i^tC^tg_i^t
-\frac18\sum_i\operatorname{tr}(g_iC)g_i^t.
$$

On the gamma-traceless $56$, the middle sum is $2C$ and the last term is zero. On the complementary span of $g_j^t$, the middle sum is $-6C$ and the last term is $-C$, giving zero. These Clifford identities yield the stated spectrum without allocating a full decorated operator.

## Remaining kernel

The first geometric kernel (16) still contains collective Yukawa motion. On it the collective fast factor is in $S_Q$. Applying $A$ changes it to $V_Q$, where the geometric map has no kernel. Hence

$$
\mathscr JY_0\psi=0,\quad\psi\in\ker\mathscr J
\quad\Longleftrightarrow\quad A\psi=0.
$$

The pair kernel for $Q,E$ forces $E$ into $S$ and symmetrizes its index with the other three. Therefore

$$
\boxed{\ker\mathscr J\cap\ker(\mathscr JY_0)
=\operatorname{Sym}^4_0(S).}
\tag{18}
$$

The second observation has rank $1792-294=1498$ on the first kernel. This is an operator-family statement; it does not omit the varying Yukawa coefficient. In fact its actual product derivative obeys

$$
\left.\partial_\theta(K_v(\theta)^*Y_W(\theta))\psi\right|_{\theta_0}
=2(\mathscr JY_0\psi)_v,
\qquad \psi\in\ker\mathscr J.
\tag{19}
$$

To see the factor two, at equal spacing $Q'=-R$, $R'=Q$, and $\zeta'=2E$. The physical derivative of $Y_W$ is $ik\sum_A(R_AE_A+\sqrt3Q_AC_A)$, up to a scale derivative whose merged action vanishes. Only its first term survives merging on $\mathcal D_0$. On (16), $G\psi=0$ and $[G,A]=ik\sum_AR_AE_A$, so $K_v^*Y_W'\psi=(\partial_\theta K_v^*)Y_0\psi$. This proves (19).

There is also a precise local transport interpretation. Let $a(t),b(t)$ cross equal spacing with $\dot\theta(0)\ne0$, and let the actual within-occupation matrices satisfy $i\dot U_U=Y_U(t)U_U$, $i\dot U_W=Y_W(t)U_W$, with initial identity. Define

$$
\mathscr C_v(t)=U_U(t)^*K_v(t)^*U_W(t).
$$

On $\mathcal D_0$ its first derivative is $\dot\theta(0)\mathscr J_v$. On the remainder (16), the second derivative is exactly

$$
\boxed{\mathscr C_v''(0)\psi
=-3i\dot\theta(0)(\mathscr JY_0\psi)_v.}
\tag{20}
$$

Indeed all purely geometric derivatives of $K_v^*\psi$ vanish there, because $G\psi=0$. Also $K_v^*Y_0^n\psi=0$, since $Y_0$ preserves $\mathcal D_0$. The only remaining terms are $-i(2\dot K_v^*Y_0+K_v^*\dot Y_W)\psi$, and (19) fixes their sum. Thus the joint first-two local time-jet kernel is exactly $294$ dimensional. These jets do not determine a centered oscillatory passage coefficient.

## Cluster consequence

The two orientations use $S_+$ and $S_-$, respectively. They therefore supply protected representations $294_+$ and $294_-$ in their permanently short factors. Each complete one-orientation long-plus-short factor, including Cartan, has dimension $69632$. Consequently

$$
(\mathcal H_{\mathrm{short},+}\otimes\mathcal E_-)
+(\mathcal E_+\otimes\mathcal H_{\mathrm{short},-})
\tag{21}
$$

is invariant and orthogonal to the long-pair occupation for the fixed-axis resonant model with arbitrary positive aspect functions and arbitrary first-bend coefficients. Its dimension is $2\cdot294\cdot69632-294^2=40857180$; its decorated triangle intersection has dimension $2\cdot294\cdot4096=2408448$. All Cartan factors are included in these counts. The triangle states may still split the other orientation and enter the double-short-pair occupation.

The later [higher-coupling calculation](short-sector-higher-coupling.md) computes an actual canonical $H_2$ long-pair matrix element of magnitude $\sqrt2$ from this protected space and an actual noncollinear internal derivative. The aggregate derivative–merging Gram has eigenvalues $12,26$ and no kernel on the old $294$ factor with arbitrary Cartan entanglement. These coefficients break the protection beyond the present model, while their coherent passage still requires a separate calculation.

This is a representation-theoretic surviving obstruction to a uniform long-pair observation estimate for the specified moving model. It does not establish invariance under noncollinear coefficient corrections, occupation-changing Berry terms, second-order Gauss-spin or virtual terms, the full physical angular-sector restriction, or the complete BFSS dynamics. Those mechanisms remain necessary to investigate; aspect motion and the actual resonant Yukawa term alone do not remove this sector.
