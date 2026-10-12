# First block line projection

The tenth-batch [projected equation](block-channel-equation.md) uses this capture to transfer the actual charge pair, retaining its full source. The [Gaussian remainder row](block-line-row.md) and [weighted complement](block-complement-moment.md) strengthen the intrinsic source estimate without imposing a radius moment on the retained coefficient.

## Result

The retained far-exterior part of an actual low-energy physical eigenstate concentrates on the selected fast ground line of its first binary spectral split. This follows from the full charge, the canonical slow form including relative-center kinetic energy, and an exact estimate of the sliced-charge remainder. No upper bound on internal diameter relative to the separating gap is needed, and no fast oscillator level is discarded in proving the estimate.

Use the binary version of the [ordered root partition](root-partition.md). Every branch $\alpha$ has two ordered color blocks of ranks $n_\alpha$ and $N-n_\alpha$, separated in a fixed coordinate axis $e_\alpha$ by a gap

$$
g_\alpha\ge s(X),
\qquad s(X)=\frac{r(X)}{16N^{3/2}},
\qquad r^2=\sum_i\|X_i\|_{\rm HS}^2.
\tag{1}
$$

The scalar chart multiplier is unchanged when all selected intervals on either side of one boundary are merged into these two blocks. This binary choice incurs no extra localization cost.

Let $h_N\Psi=\varepsilon\Psi$, $\|\Psi\|=1$. Let $\phi_\alpha$ be the root-localized vectors supported in $r>R$, with total norm $M_0$, total full form energy $Q_0$, and

$$
\begin{aligned}
M_0&\ge\Pr_\Psi\{r\ge2R\},
&Q_0&\le\varepsilon M_0+CN^4/R^2,\\
\mathcal T_2
&=CN^3\left\{\frac{Q_0}{R^2}
+\left(\frac{C_N}{R}+\frac1{R^4}\right)M_0\right\},
&C_N&=4\sqrt{2N(N^2-1)}.
\end{aligned}
\tag{2}
$$

Write $T$ for the off-block tuple and $t=\|T\|$. Choose a fixed scalar cutoff $\zeta(t)$ equal to one on $t\le1$ and zero on $t\ge2$. Put $\psi_\alpha=\zeta(t_\alpha)\phi_\alpha$. Their actual total norm and energy satisfy

$$
\begin{aligned}
M&:=\sum_\alpha\|\psi_\alpha\|^2
\ge\Pr_\Psi\{r\ge2R\}-\mathcal T_2,\\
Q&:=\sum_\alpha q_N(\psi_\alpha)
\le\varepsilon M+CN^4/R^2+CN^3\mathcal T_2.
\end{aligned}
\tag{3}
$$

Let $u_\alpha(b,t)$ be the exact flat-measure slice representations, and let

$$
\mathcal S=\sum_\alpha q_{{\rm slow},\alpha}(u_\alpha),
\qquad
q_{{\rm slow},\alpha}
=q_{n_\alpha}^{\rm amb}+q_{N-n_\alpha}^{\rm amb}
+\frac12\|\nabla_c\,\cdot\,\|^2,
\tag{4}
$$

where $c$ denotes orthonormal relative-center coordinates. The [moving-block comparison](moving-block.md), applied to the full block-diagonal algebra, gives the explicit bound for $\mathcal S$ stated in (12) below.

For each branch choose a spatial axis $d_\alpha\perp e_\alpha$ and a real unit spinor $v_\alpha$ with $\gamma^{d_\alpha}v_\alpha=v_\alpha$. Let $E_{v_\alpha}(b)$ and $P_{v_\alpha}(b)$ be the exact fast charge and its rank-one kernel projection from [Ordered block fast line](block-fast-line.md). Define

$$
\boxed{
\mathcal R_2=C\left[
\mathcal T_2
+N^4\left\{\frac Q{R^2}
+\left(\frac{C_N}{R}+\frac1{R^4}\right)M\right\}
+\frac{N^8M}{R^2}
\right].
}
\tag{5}
$$

Then

$$
\boxed{
\begin{aligned}
\sum_\alpha\|E_{v_\alpha}(b)u_\alpha\|^2
&\le\left(\sqrt Q+4\sqrt{\mathcal S}
+\sqrt{\mathcal R_2}\right)^2,\\
\mathcal L
&:=\sum_\alpha\|(1-P_{v_\alpha}(b))u_\alpha\|^2\\
&\le\frac{CN^{9/2}}R
\left(\sqrt Q+4\sqrt{\mathcal S}
+\sqrt{\mathcal R_2}\right)^2.
\end{aligned}
}
\tag{6}
$$

In particular, for $0\le\varepsilon\le b_*/(2N)$,

$$
\boxed{
R\gg N^{23/2}\quad\Longrightarrow\quad
\mathcal L=O_{b_*}(N^{7/2}/R)=o(1),
\qquad
\sum_\alpha\|P_{v_\alpha}u_\alpha\|^2
\ge\Pr_\Psi\{r\ge2R\}-o(1).
}
\tag{7}
$$

The implicit constant in the first estimate is uniform along such sequences once the error budgets are sufficiently small. This is norm concentration on one selected line per binary branch. It does not assert that the sixteen fast charges have a common line for noncommuting backgrounds. It preserves existing exterior norm and does not prove that this norm is positive. Derivatives of the moving projection are unnecessary for (6); they are needed to bound the energy of the projected slow coefficient.

## Exact slice

Suppress the branch label. Use the real Hermitian bracket $[A,B]=-i(AB-BA)$ and the fixed color decomposition

$$
\mathfrak{su}(N)=\mathfrak k_0\oplus\mathfrak n,
\qquad
\mathfrak k_0=\mathfrak s\bigl(\mathfrak u(n)\oplus\mathfrak u(N-n)\bigr).
\tag{8}
$$

The symbol $\mathfrak n$ denotes off-block colors. Its real dimension is $m=2n(N-n)\le N^2$. The exact slice is $X=b+t$, with $b_i\in\mathfrak k_0$, $t_i\in\mathfrak n$, and $t_e=0$. Let $K_i=\operatorname{ad}(b_i)|_{\mathfrak n}$, let $(n_A)_{A=1}^m$ be an orthonormal off-block basis, and set

$$
w_A=-K_e^{-1}n_A,
\qquad [w_A,b_e]=n_A,
\qquad j(b)=|\det_{\mathfrak n}K_e(b)|.
\tag{9}
$$

The unitary pullback is $u=V_C^{1/2}j^{1/2}\psi|_{\rm slice}$, with the constant orbit volume $V_C$ fixed as in the accepted [exact slice formula](../input/openai/threshold-bound-state/sections/04-fast-analysis.tex). No rescaling of $t$ is used here: the physical coupling parameter is one. The density depends only on $b_e$, and $r^2=\|b\|^2+\|t\|^2$ exactly. Physical vectors correspond to ordinary $K_0$-equivariant slice vectors, including all fast and slow fermions.

The first-root slice allows arbitrary $t$. Ordering of $b_e$ is the only spectral requirement. Compactly supported branch vectors can be extended by zero outside their ordered domains; the branch cutoff and charge-form closure supply the domain interpretation for the localized states in (3).

## Slow charge

Including the relative center is essential. Let $\pi_0(X)$ be the moving projection onto all block-diagonal colors, and put $P_0=I_9\otimes\pi_0$. Every block-diagonal variation preserves the two spectral subspaces locally. Thus $D_VP_0=0$ in all slow directions, including the center direction. The affine-leaf argument in [Spectral tree frame](tree-frame.md) gives

$$
\operatorname{div}P_0
=\nabla_{b_e}\log j
\quad\text{in the }e\text{ component, and zero otherwise}.
\tag{10}
$$

The symmetric projected kinetic charge consequently has the half-density derivative $\partial_{b_e}+\frac12\partial_{b_e}\log j$. Conjugation by $j^{1/2}$ removes it exactly. After adding the canonical $[b_i,b_j]$ curvature, the resulting charge is precisely the slow charge $D_v^s$ in the accepted slice formula, not a different approximate operator.

The spinor-averaged square of this canonical slow charge is (4). The relative center is abelian and contributes only its free kinetic energy. On the full slow kinematic space,

$$
\frac1{16}\sum_{\beta=1}^{16}\|D_{e_\beta}^s u\|^2
=q_{\rm slow}(u),
\qquad
\boxed{\ \|D_v^s u\|^2\le16q_{\rm slow}(u)\ }
\tag{11}
$$

for every real unit spinor $v$. The inequality is Cauchy--Schwarz in the spinor index. It does not identify one selected slow charge square with the slow Hamiltonian, and requires no separate block Gauss invariance of $u$.

For completeness, the all-charge comparison used in (4) is

$$
\begin{aligned}
\sqrt{\mathcal S}
&\le\sqrt{Q+CN^{3/2}\sqrt{M\mathcal T_2}
+\mathcal E_{\rm con}(Q,M)}+\sqrt{C\mathcal T_2},\\
\mathcal E_{\rm con}(Q,M)
&=C\left\{\frac aR\sqrt{QM}
+\left[a\sqrt{\frac{C_N}{R}}
+\frac{a^2+a}{R^2}\right]M\right\},
\qquad a=CN^4.
\end{aligned}
\tag{12}
$$

To obtain it, allocate the full $\mathfrak k_0$-fermion component of the full curvature to the projected charge, as in [Moving block energy](moving-block.md#curvature-allocation). This includes the relative-center component of $[t_i,t_j]$. The complementary square is nonnegative. The mixed Yukawa term obeys $\|F_{\rm mix}\|\le8N^{3/2}t$, and the removed curvature has averaged square at most $t^4/2$. The same projection derivative estimates and measured $t\le2$ cutoff therefore prove (12). The exact identification above shows that (12) controls the actual $D_v^s$ appearing below.

## Charge remainder

Write $\theta_f$ and $\theta_s$ for the fast and slow color Clifford variables. The accepted exact slice formula, at physical coupling one and mass zero, reads

$$
UQ_vU^{-1}=E_v(b)+D_v^s+\mathcal R_v.
\tag{13}
$$

The fast charge is exactly the operator in [Ordered block fast line](block-fast-line.md#exact-symbol). In particular it retains the missing momentum

$$
\pi_r=p_{t_r}\quad(r\ne e),
\qquad
\pi_e=-K_e^{-1}\sum_{r\ne e}K_rp_{t_r}.
\tag{14}
$$

The inverse and the $K_r$ appear in the displayed order. They need not commute. The fast curvature is the full linear expression $[b_i,t_j]+[t_i,b_j]$, including arbitrary internal block matrices.

The binary split has the symmetric-pair identity

$$
[\mathfrak n,\mathfrak n]\subset\mathfrak k_0.
\tag{15}
$$

It eliminates the $t p_t$ term $-\sum_{A,r}\theta_f^A(\gamma^ev)\langle\pi_{\mathfrak n}[w_A,t_r],p_{t_r}\rangle$ from the exact remainder. The remaining terms before combining spin and density are

$$
\begin{aligned}
\mathcal R_v={}&
-\sum_{i<j}\theta_s(\gamma^{ij}v)\cdot[t_i,t_j]\\
&-\sum_{A,r\ne e}\theta_f^A(\gamma^ev)
  \langle[w_A,t_r],p_{b_r}\rangle\\
&+\sum_A\lambda_A G(w_A)
+\frac i2\theta_s(\gamma^ev)\cdot\nabla_{b_e}\log j,\\
\lambda_A&=\theta_f^A(\gamma^ev),
\qquad G(w)=-\frac i2\theta^t\operatorname{ad}(w)\theta.
\end{aligned}
\tag{16}
$$

All coefficients multiply derivatives on their left. The quadratic curvature term includes both traceless internal and relative-center colors. The second line is the missing-momentum term involving slow derivatives. The third line contains the fermionic gauge generator and the exact half-density correction. There are no omitted internal-curvature terms: $[b_i,b_j]$ belongs to $D_v^s$, the linear mixed curvature belongs to $E_v$, and $[t_i,t_j]$ is displayed in (16).

## Density and spin cancellation

There is an exact cancellation for every ordered background, without a scalar-block approximation. Differentiating the determinant gives

$$
\nabla_{b_e}\log j=-\sum_A[w_A,n_A].
\tag{17}
$$

The Clifford commutator is $[\lambda_A,G(w_A)]=i\theta_s(\gamma^ev)\cdot[w_A,n_A]$. Thus the last line of (16) equals the Hermitian multiplier

$$
\boxed{
\mathcal C_v
=\frac12\sum_A\{\lambda_A,G(w_A)\}.
}
\tag{18}
$$

It has pure Clifford degree three. Formula (18) does not assert that its expectation in the noncommuting fast line vanishes.

Here is an elementary polynomial bound that avoids separately estimating every color generator. For one of the sixteen spin components, write

$$
G_\sigma(q)=-\frac i2\theta_\sigma^t\operatorname{ad}(q)\theta_\sigma.
$$

For an orthonormal basis $q$ of $\mathfrak{su}(N)$,

$$
\sum_qG_\sigma(q)^2
=\frac{N(N^2-1)}4I.
\tag{19}
$$

In its Clifford expansion the degree-four coefficient is the alternating Jacobi sum, hence zero; the degree-two coefficient vanishes by symmetry. The scalar coefficient is $\frac18\sum_{abc}f_{abc}^2=N(N^2-1)/4$, using the adjoint Casimir $2N$ in the trace normalization. Cauchy--Schwarz over the sixteen spin components therefore gives

$$
\sum_qG(q)^2\le64N(N^2-1)I.
\tag{20}
$$

Since $\sum_Aw_A\otimes w_A\le g^{-2}I$ and the Clifford row $(\lambda_A)_A$ has operator norm $\sqrt{m/2}$, the product of this row with the column $(G(w_A))_A$ is bounded by

$$
\left\|\sum_A\lambda_AG(w_A)\right\|
\le\frac{4\sqrt{2mN(N^2-1)}}g.
$$

Taking its Hermitian part proves

$$
\boxed{
\|\mathcal C_v\|
\le\frac{4\sqrt{2mN(N^2-1)}}g
\le\frac{CN^{5/2}}g
\le\frac{CN^4}r.
}
\tag{21}
$$

The last inequality uses (1). This cancellation and bound concern the full sliced charge and require no projection onto its fast line.

## Actual remainder bound

The quadratic curvature multiplier in (16) has pointwise norm at most $Ct^2$. On $t\le2$ its squared norm is at most $Ct^2$. The actual measured moment in (2) consequently gives

$$
\sum_\alpha
\left\|\sum_{i<j}\theta_s(\gamma^{ij}v_\alpha)
\cdot[t_i,t_j]u_\alpha\right\|^2
\le C\mathcal T_2.
\tag{22}
$$

For the derivative term, let $(q_a)$ be an orthonormal slow color basis. The coefficient of $p_{b_r^a}$ is a linear fast Clifford multiplier with color vector, up to an immaterial sign, $K_e^{-1}\pi_{\mathfrak n}[t_r,q_a]$. The adjoint Casimir gives

$$
\sum_{r,a}\|K_e^{-1}\pi_{\mathfrak n}[t_r,q_a]\|^2
\le\frac{2N t^2}{g^2}.
\tag{23}
$$

Cauchy--Schwarz over the derivative index and the Clifford relation therefore imply the pointwise bound

$$
\left|\sum_{A,r\ne e}\theta_f^A(\gamma^ev)
\langle[w_A,t_r],p_{b_r}\rangle u\right|^2
\le\frac{CNt^2}{g^2}
\sum_{r\ne e}|\nabla_{b_r}u|^2
\le\frac{CN^4}{r^2}\sum_{r\ne e}|\nabla_{b_r}u|^2.
\tag{24}
$$

Only $r\ne e$ derivatives occur. Since $j$ depends solely on $b_e$, these derivatives receive no density correction under $u=V_C^{1/2}j^{1/2}\psi|_{\rm slice}$. The frame is constant under block-diagonal variations. Their squared norms, integrated with the exact slice density and gauge-orbit measure, are therefore bounded by the corresponding ambient Cartesian gradient norms.

The weighted physical estimate proved in [Moving block energy](moving-block.md#weighted-physical-form) gives

$$
\sum_\alpha\int\frac{|\nabla\psi_\alpha|^2}{r^2}
\le C\left\{\frac Q{R^2}
+\left(\frac{C_N}{R}+\frac1{R^4}\right)M\right\}.
\tag{25}
$$

Combining (24) and (25) proves the middle term of (5). Equation (21) contributes at most $CN^8M/R^2$. Together with (22), and a fixed three-term Cauchy--Schwarz bound, this proves

$$
\boxed{\ \sum_\alpha\|\mathcal R_{v_\alpha}u_\alpha\|^2
\le\mathcal R_2.\ }
\tag{26}
$$

Every quantity in this estimate is measured on the actual localized state or bounded by its physical charge form. No global kinetic or radius moment has been inserted. Compact exhaustion and charge-form closure extend the calculation from the branch core to the states in (3); (12), (25), and (26) supply the required finite norms.

## Norm concentration

On physical vectors the full selected charge obeys $\|Q_v\psi\|^2=q_N(\psi)$. Its slice representative is unitary. Apply the Hilbert direct-sum triangle inequality to (13), use (11), and then use (26):

$$
\left(\sum_\alpha\|E_{v_\alpha}u_\alpha\|^2\right)^{1/2}
\le\sqrt Q+4\sqrt{\mathcal S}+\sqrt{\mathcal R_2}.
\tag{27}
$$

This step uses all sixteen slow charges to control the chosen one. A small value of one slow charge square alone would not justify it.

The frozen theorem gives

$$
E_v(b)^2\ge
\frac{g(b)}{3+4\|K_d(b)\|^2/g(b)^2}(1-P_v(b)).
\tag{28}
$$

For every slow background occurring in the support of $u$, some $t$ has $r>R$ and $g\ge r/(16N^{3/2})$. Also $\|K_d\|\le2\|b_d\|\le2r$. Hence the denominator in (28) is at most $CN^3$, and its numerator is at least $R/(16N^{3/2})$. Thus the square gap is at least $cR/N^{9/2}$ uniformly on the relevant slow support. Apply (28) fiberwise on the full fast Hilbert space and integrate to obtain (6). The Gaussian projection may create fast tails outside the original $t$ cutoff; this does not affect the argument, since the gap is a statement on the complete fast fiber at fixed $b$.

At $R\gg N^{23/2}$, (2), (3), and (12) yield

$$
Q=O(N^{-1}),
\qquad \mathcal S=O(N^{-1}),
\qquad \mathcal T_2=o(N^{-1}).
\tag{29}
$$

The leading new derivative contribution to (5) is $CN^{11/2}/R$; the spin contribution is $CN^8/R^2$. Both are $o(N^{-1})$ at this scale, as are the remaining terms. Therefore $\mathcal R_2=o(N^{-1})$, and (27)--(28) imply (7).

## Projected coefficient

The frozen line has an even, normalized, block-gauge-equivariant section $\chi_v(b,t)$ and has no central-torus character. Thus

$$
P_v(b)u(b,t)=\chi_v(b,t)\eta(b),
\qquad
\eta(b)=\langle\chi_v(b),u(b)\rangle_{\rm fast}.
\tag{30}
$$

Gauge equivariance of $u$ and $\chi_v$ implies ordinary slow block-gauge equivariance of $\eta$. Consequently its internal block variables and slow fermions obey the block Gauss constraints. This removes the purely kinematic gauge-type ambiguity at the level of the projected coefficient. Moreover,

$$
\sum_\alpha\|\eta_\alpha\|^2=M-\mathcal L.
\tag{31}
$$

Norm concentration alone gives no estimate for the canonical energy of $\eta$: differentiating (30) introduces derivatives and the Berry connection of $\chi_v$. The subsequent [physical block energy comparison](physical-block-transfer.md) uses the [moving-line connection bounds](block-line-connection.md) to handle those terms. The present result establishes the actual fast-line capture and its exact physical coefficient; it makes no claim of positive exterior norm.
