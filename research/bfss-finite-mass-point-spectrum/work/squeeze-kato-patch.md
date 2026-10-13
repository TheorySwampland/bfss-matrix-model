# Scalar patch of the physical Kato observable

## Result and scope

The scalar patch of a bounded Gaussian correction to physical dilation has an exact factorization through the actual complete discard. Unlike the isolated coefficient connection current, this is a term in a physical observable. The [completed scalar jets](squeeze-scalar-jet.md) control its retained remainder with the same inverse-fourth-power rank bound. Its normal term acts on the actual discard without differentiation.

Use the physical scalar analysis $V$, derivative column $L_\alpha$, fast extraction $\Gamma$, squeeze row $\mathscr R$ and weights fixed in [Homogeneous current and rank cost](homogeneous-current-rank.md#conventions-and-the-actual-maps). Define

$$
\begin{gathered}
\mathsf B=\Gamma^*\Gamma,\qquad
\mathsf D=(I-\mathsf B)V,\qquad
d=\mathsf Du,\qquad
\mathsf H=\Gamma^*\mathscr R,\\
\mathsf C=\mathsf H+\mathsf H^*,\qquad
A_{\rm K}=A_0-\frac32V^*\mathsf C V.
\end{gathered}
\tag{1}
$$

The core block of $\mathsf H$ is zero. Its exterior blocks include the actual band, auxiliary collar and original fast gate. Since $\|\mathsf H\|\le Cn$, the correction in (1) is bounded and self-adjoint; $A_{\rm K}$ is self-adjoint on the ordinary physical dilation domain. This fact alone does not settle its charge-commutator form domain.

Let $\mathcal R_{{\rm patch},\alpha}$ be the scalar-partition contribution to $i[Q_\alpha,A_{\rm K}]-Q_\alpha$. On the common compact physical core, and then as the bounded operator represented below,

$$
\boxed{
\mathcal R_{{\rm patch},\alpha}
=-\frac{3i}{2}
\left[
\mathfrak E_{{\rm K},\alpha}
+\mathsf J_{{\rm K},\alpha}\mathsf D
-\left(\mathfrak E_{{\rm K},\alpha}
+\mathsf J_{{\rm K},\alpha}\mathsf D\right)^*
\right].}
\tag{2}
$$

At the established floor $R_0\ge Cn^{19/2}$,

$$
\boxed{
\begin{aligned}
\|\Omega^2\mathfrak E_{{\rm K},\alpha}\Omega^2\|
&\le Cn^9\delta^{-4},\\
\|\Omega\mathfrak E_{{\rm K},\alpha}\Omega\|
&\le Cn^9\delta^{-2}R_0^{-2},\\
\|\Omega^{5/2}\mathsf J_{{\rm K},\alpha}\Omega_\oplus^{-3/2}\|
&\le Cn^3\delta^{-1}.
\end{aligned}}
\tag{3}
$$

These bounds include every original gate and scalar label. This is a completed patch calculation, pending independent review. It does not control the remaining local chart current, the inherited forcing, recursive assembly or the massive spectral band.

## Exact scalar patch

Write $a_j$ for the real scalar factors, $L_{\alpha,j}=[Q_\alpha,a_j]$, and $C_j=\mathsf H_j+\mathsf H_j^*$. Their physical skew-adjointness gives $L_\alpha^*=-\operatorname{row}_jL_{\alpha,j}$. If $A_j=A_0-3C_j/2$, then $\sum_ja_jA_ja_j=A_{\rm K}$ because $\sum_ja_j[A_0,a_j]=0$. The charge product rule therefore gives

$$
i[Q_\alpha,A_{\rm K}]-Q_\alpha
=\sum_ja_j\bigl(i[Q_\alpha,A_j]-Q_\alpha\bigr)a_j
+\mathcal R_{{\rm patch},\alpha},
\tag{4}
$$

$$
\mathcal R_{{\rm patch},\alpha}
=-\frac{3i}{2}\sum_j
\left(L_{\alpha,j}C_ja_j+a_jC_jL_{\alpha,j}\right).
\tag{5}
$$

The $A_0$ contributions to the patch cancel by $\sum_ja_jL_{\alpha,j}=0$ and its Euler derivative. No homogeneity of the moving floor is required for this cancellation.

Put $T_\alpha=V^*\mathsf C L_\alpha$. Equation (5) is $-3i(T_\alpha-T_\alpha^*)/2$. Now define

$$
\mathsf W_\alpha
=V^*\mathsf HL_\alpha-L_\alpha^*\mathsf HV.
\tag{6}
$$

Direct expansion, using $\mathsf C=\mathsf H+\mathsf H^*$, gives

$$
T_\alpha-T_\alpha^*
=\mathsf W_\alpha-\mathsf W_\alpha^*.
\tag{7}
$$

This antisymmetrization is useful: it moves the normal $\mathsf H^*$ contribution to the adjoint of an expression containing $\mathsf HV$. The latter admits the actual retained/discarded split; no separate pointwise smallness of $\mathsf H^*\mathsf B$ is needed.

Use precisely the slow/fast scalar decomposition and notation of [the actual squeeze factorization](squeeze-discard-current.md#exact-discard-factorization):

$$
\begin{aligned}
\mathfrak E_\alpha
&=\sum_j\left([a_j,\mathsf H_j]L_{\alpha,j}
+[\mathsf H_j,L_{s,\alpha,j}]a_j\right),\\
\mathsf M_{f,\alpha}
&=\operatorname{row}_j(\mathsf H_jL_{f,\alpha,j}).
\end{aligned}
\tag{8}
$$

The exact fast-parity identity is $\mathsf H_jL_{f,\alpha,j}\mathsf B_j=0$. Commuting the scalar and slow factors before substituting $V=\mathsf BV+\mathsf D$ consequently gives

$$
V^*\mathsf HL_\alpha
=\mathfrak E_\alpha
+(-L_{s,\alpha}^*\mathsf H+\mathsf M_{f,\alpha})\mathsf D
-L_{s,\alpha}^*\mathsf H\mathsf BV.
\tag{9}
$$

Subtract $L_\alpha^*\mathsf HV=L_\alpha^*\mathsf H\mathsf D+L_\alpha^*\mathsf H\mathsf BV$ in (6). The exact definitions for (2) are

$$
\boxed{
\begin{aligned}
\mathsf J_{{\rm K},\alpha}
&=-(L_{s,\alpha}^*+L_\alpha^*)\mathsf H
+\mathsf M_{f,\alpha},\\
\mathsf T_{{\rm K},\alpha}
&=-(L_{s,\alpha}^*+L_\alpha^*)\mathsf H\mathsf BV,\\
\mathfrak E_{{\rm K},\alpha}
&=\mathfrak E_\alpha+\mathsf T_{{\rm K},\alpha},\\
\mathsf W_\alpha
&=\mathfrak E_{{\rm K},\alpha}
+\mathsf J_{{\rm K},\alpha}\mathsf D.
\end{aligned}}
\tag{10}
$$

With the inner product linear in its second argument, the signed insertion has the sign

$$
\langle u,\mathcal R_{{\rm patch},\alpha}u\rangle
=3\operatorname{Im}\left[
\langle u,\mathfrak E_{{\rm K},\alpha}u\rangle
+\langle u,\mathsf J_{{\rm K},\alpha}d\rangle
\right].
\tag{11}
$$

In particular the $\mathsf H^*$ term is accounted for through the adjoint in (2), and all normal pairings use the same actual $d$.

## Gate overlap and rank bound

The retained term in (10) is an original-gate overlap:

$$
\mathsf H\mathsf BV
=\Gamma^*(\mathscr R\Gamma^*)F,
\qquad F=\Gamma V.
\tag{12}
$$

For a fixed geometry, write $q=\vartheta\sigma$, $h=\zeta\chi^{\rm f}$ and $s=A_t\chi^{\rm f}$. The direct kernel is

$$
\mathsf H_j\mathsf B_j
=q^4|h\rangle
\langle s,\zeta^2\chi^{\rm f}\rangle
\langle h|.
\tag{13}
$$

Integration by parts in the normalized real Gaussian gives the exact overlap from [the original gate identity](squeeze-discard-current.md#exact-original-gate-overlap),

$$
\langle s,\zeta^2\chi^{\rm f}\rangle
=-i\langle\chi^{\rm f},\zeta(t\mathbin{\cdot}\partial_t\zeta)\chi^{\rm f}\rangle.
\tag{14}
$$

The multiplier is bounded and supported where $1\le|t|\le2$. For every fixed positive integer $k$, the accepted Gaussian moments yield

$$
\|\mathsf H_j\mathsf B_j\|
\le C_kn^{5k}B_j^{-k}.
\tag{15}
$$

Both ends of (13) retain $\zeta$. The endpoint weight comparison and collar inequality proved in [Scalar jet and weighted squeeze remainder](squeeze-scalar-jet.md#physical-weight-and-geometry-sum) therefore apply. Here $\mathsf H\mathsf B$ is diagonal, so no geometry count is needed. Combined with $\|\Omega(L_{s,\alpha}^*+L_\alpha^*)\|\le Cn^2\delta^{-1}$ and the isometry $V$, they give, for $k\ge3$,

$$
\begin{aligned}
\|\Omega^2\mathsf T_{{\rm K},\alpha}\Omega^2\|
&\le C_kn^{5k+2}\delta^{-4}R_0^{3-k},\\
\|\Omega\mathsf T_{{\rm K},\alpha}\Omega\|
&\le C_kn^{5k+2}\delta^{-2}R_0^{1-k}.
\end{aligned}
\tag{16}
$$

For example, the first estimate factors out the weighted derivative row and leaves a diagonal kernel carrying total weight three; this costs $\delta^{-3}R_0^{3-k}$. Taking $k=5$ gives $Cn^{27}/R_0^2$ relative to the two stated inverse-radius bounds. Thus already $R_0\ge Cn^9$ absorbs the gate contribution into $Cn^9$. The established floor $R_0\ge Cn^{19/2}$ is more than sufficient. Combining (16) with the proved bounds on $\mathfrak E_\alpha$ yields the first two estimates in (3).

For the discard row, weighted conjugation of the diagonal $\mathsf H$ costs $Cn$, while the complete scalar derivative row costs $Cn^2\delta^{-1}$. The fast term retains its stronger estimate from the scalar-jet calculation. Consequently

$$
\|\Omega^{5/2}\mathsf J_{{\rm K},\alpha}\Omega_\oplus^{-3/2}\|
\le C\delta^{-1}
\left(n^3+n^{9/2}R_0^{-3/2}\right).
\tag{17}
$$

This proves the last line of (3), even for an arbitrary vector with the actual discard weight. The signed physical form in (11) in particular obeys

$$
\left|\langle u,\mathcal R_{{\rm patch},\alpha}u\rangle\right|
\le Cn^9\delta^{-4}\|\Omega^{-2}u\|^2
+Cn^3\delta^{-1}\|\Omega^{-5/2}u\|
\|\Omega_\oplus^{3/2}d\|.
\tag{18}
$$

Equation (18) controls the scalar patch term of the physical observable (1). The local chart currents in (4) remain explicit; their slow differential, normal-column, gate and moving-floor contributions are not estimated here. Nor does the existing complete-discard estimate alone make the second term in (18) small on an arbitrary massive spectral band. These are the remaining physical steps before a virial conclusion.
