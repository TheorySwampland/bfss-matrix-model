# Cutoff error of the physical squeeze observable

## Result and scope

The commutator error created by the actual band and fast gates of the physical squeeze correction has zero compression to the actual retained fast line, including the original gate. It therefore factors exactly through the actual complete discard. This does not require dividing by the band cutoff or by its complement, and does not differentiate the discard.

For the maps and weights of [Scalar patch of the physical Kato observable](squeeze-kato-patch.md), let $\mathcal M_\alpha$ be the diagonal cutoff-error operator defined below, and put

$$
\mathsf B=\Gamma^*\Gamma,\qquad
\mathsf D=(I-\mathsf B)V,\qquad
\mathsf J_{{\rm cut},\alpha}
=\frac12V^*(I+\mathsf B)\mathcal M_\alpha.
\tag{1}
$$

The exact physical insertion is

$$
\boxed{
V^*\mathcal M_\alpha V
=\mathsf J_{{\rm cut},\alpha}\mathsf D
+\bigl(\mathsf J_{{\rm cut},\alpha}\mathsf D\bigr)^*.}
\tag{2}
$$

At the established floor $R_0\ge Cn^{19/2}$,

$$
\boxed{
\|\Omega^{5/2}\mathsf J_{{\rm cut},\alpha}
\Omega_\oplus^{-3/2}\|
\le Cn^{29/4}\delta^{-1}.}
\tag{3}
$$

The constant does not count root labels or spectator coordinates. The band-derivative contribution is supported on the actual smooth band transition. The fast-gate contribution has arbitrarily high fixed polynomial decay from the Gaussian itself. The auxiliary-collar derivative vanishes in the physical insertion after the actual scalar factors.

The same calculation also gives the useful unconditional bound

$$
\|\mathcal M_\alpha\|+
\|V^*\mathcal M_\alpha V\|
\le Cn^{29/4}R_0^{-1}.
\tag{3a}
$$

Thus this cutoff-current term alone is perturbative at the established floor, even before using a forced-state discard estimate. The weighted factorization records its more precise tail structure.

This is a completed local calculation, pending independent review. It controls the cutoff commutator of the physical chart observable. It does not control its ungated local current, supply a global virial domain, improve the inherited forcing weight, or prove a point-spectrum statement.

## Actual chart and cutoff current

Fix one ordered binary geometry, suppress its exact slice unitary, and retain its original common fast section $\chi=\chi^{\rm f}$, scalar band cutoff $\sigma$, auxiliary collar $\vartheta$ and fast gate $\zeta=\zeta(|t|)$. Put

$$
\begin{gathered}
s=A_t\chi,\qquad
P=|\chi\rangle\langle\chi|,\qquad
H_0=|\chi\rangle\langle s|,\\
B_0=-\frac32(H_0+H_0^*),\qquad
q=\vartheta\sigma,\qquad
\phi=q\zeta,\qquad
A_\phi=A_0+\phi B_0\phi.
\end{gathered}
\tag{4}
$$

The symbol $B_0$ here is the bounded squeeze correction; the undecorated $B=\|b\|$ below is the slow radius. The actual retained operator in this chart is

$$
\mathsf B_j=\phi P\phi=q^2|h\rangle\langle h|,
\qquad h=\zeta\chi.
\tag{5}
$$

Let $\mathcal Q_\alpha$ be the exact sliced physical charge. The cutoff-error term isolated by its product rule is

$$
\mathcal M_{\alpha,j}
=i\left(
[\mathcal Q_\alpha,\phi]B_0\phi
+\phi B_0[\mathcal Q_\alpha,\phi]
\right).
\tag{6}
$$

It is self-adjoint because $[\mathcal Q_\alpha,\phi]$ is skew-adjoint. The core component is zero, and $\mathcal M_\alpha$ denotes the diagonal sum of (6). The other terms in the local chart-current product rule are not included in this notation.

The exact sliced charge from [Smooth common fast band](common-fast-band.md) gives

$$
[\mathcal Q_\alpha,\phi]
=\zeta K_{s,\alpha}
+\zeta K_{f,\alpha}
+qG_{f,\alpha},
\tag{7}
$$

$$
K_{s,\alpha}=-i\,c_{s,\alpha}(dq),\qquad
K_{f,\alpha}=-i\sum_{\mu\perp e}C_{\alpha\mu}\partial_\mu q,
\qquad
G_{f,\alpha}=[E_\alpha,\zeta].
\tag{8}
$$

Here $E_\alpha$ is the fast-odd frozen charge. The slow symbol includes spectator derivatives and preserves fast parity; it commutes with $H_0$, $H_0^*$ and every fast scalar multiplier. Each $C_{\alpha\mu}$ is a fast-odd Clifford multiplier linear in $t$. The binary slice has no additional fast-momentum remainder, so the last term of (8) is the full fast-gate commutator. These facts use the exact coefficient formula in [Ordered line remainder row](block-line-row.md#exact-coefficient).

## Zero actual retained compression

The fast section has the form $\chi(t)=\psi(t)f$, where $\psi$ is a real centered Gaussian and $f$ is a fast fermion vector independent of $t$. Thus

$$
s(t)=i\ell(t)\psi(t)f
\tag{9}
$$

for a real quadratic polynomial $\ell$. Both $\chi$ and $s$ have even fast parity. The contributions to (6) containing $K_f$ or $G_f$ are fast odd, so their compression between copies of $h=\zeta\chi$ is zero.

The remaining contribution is, exactly,

$$
\mathcal M_{s,\alpha,j}
=2iq\,K_{s,\alpha}\zeta B_0\zeta.
\tag{10}
$$

Since $K_s$ acts on the slow factor, its compression reduces to the scalar fast expectation $\langle\zeta^2\chi,B_0\zeta^2\chi\rangle$. For any real multiplication function $m(t)$ for which the expressions exist,

$$
\langle m\chi,B_0m\chi\rangle
=-3\operatorname{Re}
\left(\langle m\chi,\chi\rangle
\langle s,m\chi\rangle\right)=0:
\tag{11}
$$

the first factor is real and the second purely imaginary by (9). Apply this with $m=\zeta^2$. Together with fast parity, this proves the exact identity

$$
\boxed{\mathsf B_j\mathcal M_{\alpha,j}\mathsf B_j=0.}
\tag{12}
$$

The actual $\mathsf B_j$ need not be an orthogonal projection, $q$ need not equal one, and the Gaussian need not vanish outside the original gate. In particular, a gate-overlap tail is not needed for (12): the Hermitian squeeze combination in $B_0$ makes its real diagonal cancel exactly.

For any bounded self-adjoint $\mathsf B$ and $\mathcal M$ satisfying $\mathsf B\mathcal M\mathsf B=0$,

$$
\frac12\left[
(I+\mathsf B)\mathcal M(I-\mathsf B)
+(I-\mathsf B)\mathcal M(I+\mathsf B)
\right]=\mathcal M.
\tag{13}
$$

Insert $V$ and $V^*$, and use $\mathsf D=(I-\mathsf B)V$. Equations (1)--(2) follow. In quadratic form notation, for the actual $d=\mathsf Du$,

$$
\langle u,V^*\mathcal M_\alpha Vu\rangle
=2\operatorname{Re}\langle u,\mathsf J_{{\rm cut},\alpha}d\rangle.
\tag{14}
$$

This is a direct factorization on the physical chart copies, not a replacement of $d$ by an ideal orthogonal complement.

## Slow-cutoff row bound

The established common-band derivative and auxiliary-collar bounds are

$$
|d\sigma|\le Cn^{25/4}B^{-1}\mathbf1_{\rm tr},
\qquad
|d_b\vartheta|\le Cn^{3/2}B^{-1},\qquad
|d_z\vartheta|\le C\delta B^{-1}.
\tag{15}
$$

Here $\mathrm{tr}=\{1/32\le e_0/\delta_0\le1/24\}$ is the actual smooth band transition. The first estimate is [the common-band parameter estimate](common-fast-band.md#parameter-estimate); the latter two are [the ancestor collar bounds](ancestor-adapted-frame.md#fast-extraction-and-collar). Hence $|dq|\le Cn^{25/4}/B$, uniformly in the spectator dimension.

The exact missing-momentum coefficient bound and ordered gap give

$$
\|K_{s,\alpha}\|\le C|dq|,
\qquad
\|K_{f,\alpha}(t)\|
\le C\frac{\sqrt n}{g}|t|\,|dq|
\le Cn^2B^{-1}|t|\,|dq|.
\tag{16}
$$

The accepted Gaussian moments and squeeze moments imply

$$
\|\chi\|=1,\qquad \|s\|\le Cn,\qquad
\||t|\chi\|\le Cn^{5/2}B^{-1/2},\qquad
\||t|s\|\le Cn^{7/2}B^{-1/2}.
\tag{17}
$$

Using the rank-two kernel of $B_0$ at the multiplied endpoint, (16)--(17) bound the two slow-cutoff parts of (6) by

$$
\boxed{
\|\mathcal M_{q,\alpha,j}\|
\le C|dq|
\left(n+n^{11/2}B^{-3/2}\right)
\le C\left(n^{29/4}B^{-1}
+n^{47/4}B^{-5/2}\right).}
\tag{18}
$$

For example, the fast symbol costs $n^2/B$, while a first moment at either endpoint of the squeeze costs $n^{7/2}/\sqrt B$. This accounts for the second term without taking a fast-input radius moment. Keeping only $\vartheta\,d\sigma$ in $dq$ places the same bound on $\mathrm{tr}$.

Terms containing $d\vartheta$ vanish after the actual scalar factors: in either kernel orientation there is a factor $a_j\zeta_j$ at the differentiated collar's slow coordinate, where the plateau gives $d\vartheta_j=0$. The same observation applies to $a_j\mathsf B_j$ on the left. Thus their contribution to both $V^*\mathcal M_\alpha V$ and the row in (1) vanishes. The full bound (18) remains valid without using that cancellation.

## Original fast-gate row bound

The root geometry gives $|\nabla_Xt|\le Cn^{3/2}$. Equivalently the exact fast principal symbol in (8) yields

$$
\|G_{f,\alpha}(t)\|
\le Cn^{3/2}\mathbf1_{\{1\le|t|\le2\}}.
\tag{19}
$$

For each fixed nonnegative integer $m$, the same Gaussian moments give

$$
\|\mathbf1_{\{|t|\ge1\}}\chi\|
\le C_mn^{5m}B^{-m},\qquad
\|\mathbf1_{\{|t|\ge1\}}s\|
\le C_mn^{1+5m}B^{-m}.
\tag{20}
$$

Multiplying the two rank-one pieces of $B_0$ at the gate-derivative endpoint therefore proves

$$
\boxed{
\|\mathcal M_{\zeta,\alpha,j}\|
\le C_mn^{5m+5/2}B^{-m}.}
\tag{21}
$$

This decay comes from the Gaussian kernel, and does not assume that the physical input has a tail moment. Both endpoints remain in $|t|\le2$: one carries $\zeta$ and the other either $\zeta$ or its derivative.

## Actual weight and assembly

On each kernel in (18) and (21), the endpoint comparison is the same as in [the scalar-jet weight calculation](squeeze-scalar-jet.md#physical-weight-and-geometry-sum):

$$
\Omega(t)^2=\omega^2+|t|^2,\qquad
B\ge c\delta\omega,\qquad B\ge cR_0.
\tag{22}
$$

For a fixed power $p$, $\Omega_\oplus^p\mathsf B\Omega_\oplus^{-p}$ is uniformly bounded. $V$ is an isometry commuting with the physical weight, while $\mathcal M_\alpha$ is diagonal in the complete label space. Consequently no geometry or dyadic-label count is incurred when using (18), (21) in (1). Weight $5/2$ on the output and weight $-3/2$ on the input leave one total power in each kernel, giving

$$
\begin{aligned}
\|\Omega^{5/2}\mathsf J_{{\rm cut},\alpha}
\Omega_\oplus^{-3/2}\|
\le C\delta^{-1}\bigl(&n^{29/4}
+n^{47/4}R_0^{-3/2}\\
&+C_mn^{5m+5/2}R_0^{1-m}\bigr).
\end{aligned}
\tag{23}
$$

Take $m=2$. At $R_0\ge Cn^{19/2}$, the second and third terms are smaller than $Cn^{29/4}$. This proves (3). The band part of the row can retain the multiplier $\mathbf1_{\rm tr}$ on its input, since every factor preserves the slow coordinate in its own geometry.

Equations (3), (14) give the physical form estimate

$$
\left|\langle u,V^*\mathcal M_\alpha Vu\rangle\right|
\le Cn^{29/4}\delta^{-1}
\|\Omega^{-5/2}u\|\,
\|\Omega_\oplus^{3/2}d\|.
\tag{24}
$$

All calculations start on finite chart sums and common compact cores; the bounded weighted rows extend by completion. The existence of this bounded cutoff-current term does not assert that $A_\phi$ or the full patched observable preserves the physical charge domain. A full virial identity still needs that domain step or an appropriate bounded regularization, together with the remaining local current.
