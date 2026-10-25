# Relative invisible pole and the true zero-mode tail

**Batch 90 continuation.** The [common-charge Cauchy observation](binary-zero-tail-cauchy-observation.md) removes the unknown zero-mode normal derivative from the exact source overlap and controls the error after normalization by the true boundary Gram. Its actual normal-gap estimate strengthens the spatial tail Gram by three powers of radius on the normal component. The remaining boundary-to-tail comparison and trace alignment are explicit and unproved.

## Result

The actual invisible Dirichlet pole can be reduced to the global zero-mode projection with an error that remains small after division by its eigenvalue. This is stronger than separate exponential estimates for the finite-ball spectral projection and its energy. The reduced Hardy estimate and the already established escape of normalized charge partners supply the relative estimate.

Let $H_R^D$ be the original physical rank-two Hamiltonian on the ball $B_R$, with zero Dirichlet trace. Let $P_0$ project onto its entire global zero kernel $\mathcal Z=\ker H_2$. For the nonempty invisible Dirichlet cluster, choose an orthonormal frame $\Phi_R:\mathbb C^d\longrightarrow L^2$, extended by zero outside $B_R$, and write

$$
\mathsf L_R=\Phi_R^*H_R^D\Phi_R>0,
\qquad
\mathsf M_R=P_0\Phi_R,
\qquad
\rho=\langle r\rangle.
\tag{1}
$$

No eigenbasis, parallel-frame choice or zero-mode uniqueness is needed for the following operator estimate:

$$
\boxed{
\left\|\rho^{-s}(1-P_0)\Phi_R\mathsf L_R^{-1/2}\right\|
\le C_sR^{1-s},
\qquad 1\le s<\frac72.
}
\tag{2}
$$

For the complete physical inward collar source $g_R=H_2E_R$ used in [visible pole observation](binary-visible-pole-observation.md), this gives

$$
\boxed{
\left\|\mathsf L_R^{-1/2}\Phi_R^*g_R
-\mathsf L_R^{-1/2}\mathsf M_R^*P_0g_R\right\|
=O(R^{-1/2}).
}
\tag{3}
$$

The original fast gate, the nonzero open component, the inner cutoff source and the ambient boundary correction are all retained in $g_R$. In particular, the entire leading order-$\sqrt R$ pole residue comes from its true global zero-mode overlap. The error in the squared residue is $O(R^{-1/4})$, as proved below. This error is small compared with the leading inward cost, but is too large for the requested $o(R^{-5/2})$ matching precision.

There is also a bound involving only the true zero kernel and the original source. Define its actual exterior tail Gram by

$$
\mathsf T_s(R)
=\left.P_0\mathbf1_{\{r>R\}}\rho^{-2s}P_0\right|_{\mathcal Z}.
\tag{4}
$$

It is positive definite at fixed $R$. Then

$$
\boxed{
\left\|\mathsf L_R^{-1/2}\Phi_R^*g_R\right\|
\le C_sR^{1-s}
\left\|\mathsf T_s(R)^{-1/2}P_0g_R\right\|
+O(R^{-1/2}),
\qquad 1\le s<\frac72.
}
\tag{5}
$$

Unlike an absolute tail estimate, (5) is an upper bound on the inverse-weighted pole. It removes the unknown finite-ball eigenvectors and energies from its right side. The remaining true-tail-normalized source is not presently controlled. Neither amplitude injectivity nor the original increasing-rank existence question follows. This batch-89 derivation awaits independent review.

## Accepted physical input

The [visible/invisible separation](binary-visible-pole-observation.md) gives an isolated invisible cluster of dimension $d=\dim\ker A_2$, whose eigenvalues tend to zero faster than every inverse power. The [exponential theorem](binary-invisible-exponential-transfer.md) improves their upper bound and projection convergence to every strict subcritical $r^{3/2}$ rate. No lower bound on an individual eigenvalue is inferred from those exponential conclusions.

For each original real physical charge $Q_\alpha$, $Q_\alpha^2=H_2$ on the physical core. The [improved reduced Hardy estimate](binary-improved-threshold-inverse.md), equation (2), is

$$
\|\rho^{-s}w\|
\le C_s\|\rho^{1-s}Q_\alpha w\|,
\qquad w\perp\mathcal Z,
\qquad 0<s<\frac72.
\tag{6}
$$

Its domain and projection refer to the full physical operator and entire kernel. All constants here are at fixed rank two.

For $c\in\mathbb C^d$ of norm one, put

$$
\mathsf U_{R,\alpha}(c)=Q_\alpha\Phi_R\mathsf L_R^{-1/2}c.
\tag{7}
$$

The zero extension of every Dirichlet frame vector is in the global charge domain. Thus $\mathsf U_{R,\alpha}$ is an ordinary $L^2$ vector, has norm one, and is orthogonal to $\mathcal Z$. The shared boundary distribution of its next charge derivative is retained exactly as in [the charge-partner note](binary-invisible-charge-partner.md), equations (10)–(11); it is not set to zero.

The same note's uniform escape estimate gives, for every $1\le t<7/2$ and $1\le L\le R/2$,

$$
\left\|\mathbf1_{\{r<L\}}\mathsf U_{R,\alpha}(c)\right\|
\le C_t\left(\frac{\langle L\rangle}{R}\right)^t.
\tag{8}
$$

The estimate applies to every coefficient vector, including mixtures of distinct invisible eigenvalues. It was proved by cutting off strictly inside the ball before using the global Hardy estimate, so the boundary source causes no omitted domain term.

## Relative energy column

For $0<p<5/2$, choose $t$ with $\max\{1,p\}<t<7/2$. The layer-cake formula for $\rho^{-2p}$ and (8), together with $\|\mathsf U_{R,\alpha}(c)\|=1$, imply

$$
\begin{aligned}
\|\rho^{-p}\mathsf U_{R,\alpha}(c)\|^2
&\le C_{p,t}\left[
R^{-2t}
+R^{-2t}\int_1^{R/2}L^{2t-2p-1}\,dL
+R^{-2p}\right]\\
&\le C_{p,t}'R^{-2p}.
\end{aligned}
\tag{9}
$$

The tail $r\ge R/2$ uses only the unit norm. The integral converges with the displayed power because $t>p$. For $p=0$ the assertion is simply the unit norm.

Set $\mathsf X_R=(1-P_0)\Phi_R\mathsf L_R^{-1/2}$. Its output lies in the global charge domain, is orthogonal to the entire kernel, and satisfies $Q_\alpha\mathsf X_Rc=\mathsf U_{R,\alpha}(c)$. Apply (6) with $p=s-1$ in (9). This proves (2), uniformly in the coefficient vector. The inverse square root is legitimate at each finite radius because the cluster is strictly positive; the bound is independent of its smallest eigenvalue.

A local consequence, not requiring a lower bound on that eigenvalue, is

$$
\left\|\mathbf1_{\{r<L\}}\mathsf X_R\right\|
\le C_s\langle L\rangle^sR^{1-s},
\qquad 1\le s<\frac72.
\tag{10}
$$

For a fixed compact region this is $O(R^{-5/2+\epsilon})$ for every $\epsilon>0$. It is a statement about the positive-kernel defect divided by the actual square root of its Dirichlet energy. It does not assert that the normalized charge partner has a global charge domain after zero extension.

For any physical $g$ with $\rho^sg\in L^2$, the exact decomposition and its bound are

$$
\begin{aligned}
\mathsf L_R^{-1/2}\Phi_R^*g
&=\mathsf L_R^{-1/2}\mathsf M_R^*P_0g+\mathsf X_R^*g,\\
\|\mathsf X_R^*g\|
&\le C_sR^{1-s}\|\rho^sg\|.
\end{aligned}
\tag{11}
$$

In particular, a fixed compactly supported source orthogonal to the whole zero kernel has invisible residue $O(R^{-5+\epsilon})$ for every $\epsilon>0$. The source in the actual matching problem is moving with $R$ and is not known to have that orthogonality.

## Complete collar residue

The accepted inward lift obeys

$$
\operatorname{tr}E_R=f_R,\qquad \|f_R\|=1,
\qquad q[E_R]=(k+o(1))\sqrt R,
\qquad \|g_R\|=O(R^{-3/2}),
\qquad k=2\cdot2^{1/4}.
\tag{12}
$$

Its complete source is supported in $R-O(1)<r<R$, so $\|\rho^sg_R\|=O(R^{s-3/2})$. Equation (11) proves (3). Define

$$
\begin{gathered}
\mathsf a_R=P_0g_R,\qquad
x_R=\mathsf L_R^{-1/2}\Phi_R^*g_R,\qquad
z_R=\mathsf L_R^{-1/2}\mathsf M_R^*\mathsf a_R,\\
\mathcal S_R=\|x_R\|^2,\qquad
\mathcal Z_R=\|z_R\|^2.
\end{gathered}
\tag{13}
$$

Here $\mathcal S_R$ is the raw source residue, which appears in the exact Schur identity of the previous note, equation (25). If $\mathsf N_Rc=\partial_\nu(\Phi_Rc)|_{\Sigma_R}$ is the actual normal trace column, Green's identity retains the lift correction exactly as $x_R=\mathsf L_R^{1/2}\Phi_R^*E_R+\tfrac12\mathsf L_R^{-1/2}\mathsf N_R^*f_R$. Its first term has norm at most $\sqrt{\lambda_{\max,\mathrm{inv}}(R)}\|E_R\|$, which is smaller than every inverse power. Hence the raw residue differs from the intrinsic normal residue $\tfrac14\|\mathsf L_R^{-1/2}\mathsf N_R^*f_R\|^2$ by $O_M(R^{-M})$ for every fixed $M$, exactly as in the previous note, equations (26)–(27). No lift correction is discarded in the definition (13).

The exact charge-partner projection identity gives $\mathcal S_R\le q[E_R]$. Therefore $\|x_R\|=O(R^{1/4})$, and $\|x_R-z_R\|=O(R^{-1/2})$ gives

$$
\boxed{
|\mathcal S_R-\mathcal Z_R|
\le \|x_R-z_R\|\bigl(2\|x_R\|+\|x_R-z_R\|\bigr)
=O(R^{-1/4}).
}
\tag{14}
$$

Let $\mathcal C_R^{\mathrm{inv}}$ keep its original exact definition after paying the visible pole and complementary Dirichlet spectrum. The previous matching identity and (14) yield

$$
\boxed{
\mathcal B_{\mathrm{int},R}[f_R]
=\mathcal C_R^{\mathrm{inv}}-\mathcal Z_R+O(R^{-1/4}),
\qquad
\mathcal C_R^{\mathrm{inv}}=(k+o(1))\sqrt R.
}
\tag{15}
$$

The error in (15) is not adequate to decide the smaller matching scale. It does prove that leading cancellation requires $\mathcal Z_R/\sqrt R\to k$. The physical source overlap with the true zero kernel, rather than an uncontrolled error of spectral projection, carries this necessary leading contribution.

## Lower pole energy from the actual tail

Because $\Phi_R$ vanishes outside $B_R$, the relative defect there is exactly

$$
\mathbf1_{\{r>R\}}\mathsf X_R
=-\mathbf1_{\{r>R\}}\mathsf M_R\mathsf L_R^{-1/2}.
\tag{16}
$$

Apply (2) to this exterior part. The result is the matrix inequality

$$
\begin{aligned}
\mathsf L_R^{-1/2}\mathsf M_R^*\mathsf T_s(R)
\mathsf M_R\mathsf L_R^{-1/2}
&\preceq C_s^2R^{2-2s}I,\\
\boxed{\quad
\mathsf L_R
\succeq C_s^{-2}R^{2s-2}
\mathsf M_R^*\mathsf T_s(R)\mathsf M_R.
\quad}
\end{aligned}
\tag{17}
$$

This is a lower bound on the energy matrix, complementing the upper bound from the zero-mode boundary-resistance identity in [the flux note](binary-invisible-pole-flux.md). It keeps the actual global exterior mass. It is not an absolute exponential lower bound, because the size of that mass is not bounded from below here.

The positive definiteness of $\mathsf T_s(R)$ follows from the same unique-continuation fact used for the zero-mode trace Gram in [exact boundary matching](binary-exact-boundary-matching.md): a global zero vector vanishing on the exterior open set is zero. The kernel is finite dimensional, so its inverse square root exists at fixed $R$. No bound on that inverse is assumed.

The first line of (17) directly bounds the norm of $\mathsf L_R^{-1/2}\mathsf M_R^*\mathsf T_s(R)^{1/2}$. Consequently

$$
\boxed{
\mathcal Z_R
\le C_s^2R^{2-2s}
\left\|\mathsf T_s(R)^{-1/2}\mathsf a_R\right\|^2.
}
\tag{18}
$$

This proof neither inverts a rectangular overlap matrix nor assumes that it commutes with the tail Gram. Equations (3) and (18) prove (5).

For example, an actual estimate at any one fixed $1\le s<7/2$ of the form

$$
\boxed{
\left\|\mathsf T_s(R)^{-1/2}P_0g_R\right\|^2
=o(R^{2s-3/2})
}
\tag{19}
$$

would imply $\mathcal S_R=o(\sqrt R)$ and hence $\mathcal B_{\mathrm{int},R}[f_R]=(k+o(1))\sqrt R$. It would exclude the proposed evanescent matching. Equation (19) is a sufficient true-tail observation, not a theorem proved by the present exponential bounds. Those bounds control $\mathsf a_R$ and $\mathsf T_s(R)$ from above separately and give no estimate of this ratio.

## Authorized single-line specialization

The secondary source may be adopted according to [the input authority](../input/README.md). In the supplied September 24, 2026 manuscript at source commit `adc7f12`, [the introduction](../input/openai/threshold-bound-state/sections/01-introduction.tex), `thm:main`, asserts $\dim\ker H_N=1$ for every fixed $N$. Its operator normalization and physical space agree with those used here. Adopting precisely that assertion gives a normalized $\Omega\in\ker H_2$ and two alternatives: $A_2\Omega\ne0$, in which case the invisible cluster is empty, or $A_2\Omega=0$, in which case it is one dimensional.

The theorem does not decide between these alternatives. In [the counting section](../input/openai/threshold-bound-state/sections/07-counting.tex), `count:limit-target` places the massless whole-block kernel and proper profile lines in distinct summands. `count:whole-recovery` recovers an arbitrary $L^2$ kernel vector by cutoff and dilation without an additional weighted-moment premise; `count:proper-recovery` supplies an asymptotically orthogonal proper profile. These conclusions do not identify the proper profile with the open tail of the same massless vector. An exponentially decaying invisible $\Omega$ is not excluded by any of those quoted conclusions.

In the invisible alternative, choose the Dirichlet phase so $m_R=\langle\Omega,\phi_R\rangle\ge0$. Then $m_R\to1$, and the exact scalar quantities in (13), (17), (18) become

$$
\begin{gathered}
a_R=\langle\Omega,g_R\rangle,
\qquad
t_s(R)=\int_{r>R}\rho^{-2s}|\Omega|^2,\\
\mathcal Z_R=\frac{m_R^2|a_R|^2}{\lambda_R},
\qquad
\lambda_R\ge C_s^{-2}m_R^2R^{2s-2}t_s(R),
\qquad
\mathcal Z_R\le C_s^2R^{2-2s}\frac{|a_R|^2}{t_s(R)}.
\end{gathered}
\tag{20}
$$

The overlap $a_R$ is an actual zero-mode Cauchy observation. With the convention that the inner product is linear in its second argument, Green's identity gives

$$
\boxed{
a_R=\frac12\left[
\langle\partial_\nu\Omega,f_R\rangle_{\Sigma_R}
-\langle\operatorname{tr}\Omega,\partial_\nu E_R\rangle_{\Sigma_R}
\right].
}
\tag{21}
$$

Every term uses the original ambient sphere and physical derivative. The polynomial matrix potential cancels in the identity; no normal fast projection is inserted. Thus (20)–(21) reduce the leading invisible residue to the true zero state's Cauchy data and exterior spatial tail. The relative size of those data is the remaining substantive question.

## Scope and next estimate

The result is a relative statement on the actual positive Dirichlet column and a genuine upper bound for its source residue. It does not replace the physical zero mode by the formal evanescent series, derive a lower bound on its tail, or infer a boundary angle from exponential decay. The whole-kernel matrix estimate (2)–(19) is independent of the secondary uniqueness assertion; only (20)–(21) use its single-line specialization.

The immediate sufficient target is (19), or a sharper estimate using the actual common-charge structure of the Cauchy expression (21). The current Hardy estimate alone leaves the tail-normalized overlap unpaid. Its $O(R^{-1/4})$ residue reduction also cannot decide cancellations at $R^{-5/2}$. No additional zero state, amplitude-injectivity theorem, rank-uniform bound or finite-mass positive eigenstate is obtained.

## Provenance

The own-unit entry was read in full for this continuation. The route lead derived the inverse-energy defect column, source reduction and true-tail upper observation from the accepted reduced Hardy and normalized-partner escape theorems. One focused helper checked only which precise assertions of the authorized threshold-state source bear on nonvanishing of the binary amplitude; no broad proof audit was undertaken. The complete physical source, all sixteen charges, actual Dirichlet domain and full zero kernel are retained. Only this unit and temporary resources were used; no forum, other unit or AGENTS2.md was consulted. The Markdown style skill is applied. Only this new note is written by this route; shared metadata and publication remain with the root.
