# Quartic quadratic localization

Date: 2026-10-16. Batch: 048. The unit [ENTRY](../ENTRY.md) was reread fully. This note identifies the exact boundary form left by quadratic localization of the accepted tetrahedral multiplier. It uses the full operator, the smooth multiplier in [tetrahedral localization absorption](tetrahedral-localization-absorption.md), and the actual-sector null packet in [tetrahedral microlocal flux](tetrahedral-microlocal-flux.md). No old coefficient certificate is rerun.

## Result

Scalar IMS errors and signed probability current are harmless when paired with a normalized approximate eigenvector. Localizing the positive commutator needed for the tetrahedral estimate has a different outcome: it introduces a quadratic derivative stress on the outer collar. That stress is not uniformly continuous in the full operator graph norm.

More precisely, let $P=H-e=-(K-\lambda)$ and use the accepted smooth multiplier $(v,m)$ near the tetrahedral cone. There are compact smooth vectors $w_R$ in every nonzero inherited sector, retaining all 45 coordinates and the complete Clifford fiber, and actual outer positive-coordinate cutoffs $\chi_R$, such that

$$
\|w_R\|+\sup_{|\lambda|\le L}\|(K-\lambda)w_R\|\longrightarrow0,
\tag{1}
$$

but

$$
\langle\chi_Rw_R,\mathcal B(v,m)\chi_Rw_R\rangle
\longrightarrow C_*>0,
\qquad
\mathcal T_{\chi_R}(w_R)\longrightarrow-C_*.
\tag{2}
$$

Here $\mathcal B(v,m)=i[P,A(v)]+mP+Pm$, and the exact boundary stress is

$$
\boxed{\quad
\mathcal T_\chi(u)
=2\operatorname{Re}\int\chi\,
\bigl[(G\nabla\chi)\cdot Du\bigr]^\dagger
\bigl[v\cdot Du\bigr].
\quad}
\tag{3}
$$

The scalar localization remainder tends to zero. The positive interior energy in (2) is therefore canceled by a negative boundary stress, even though the perturbation is small in both mass and residual. This rules out dropping this stress by a uniform graph-norm estimate. It does not rule out candidate-level mass localization using bounded observables or a separately controlled regularized multiplier.

## Exact scalar identity

First work with any constant real symmetric kinetic matrix $G$ and smooth Hermitian matrix multiplication term $W$:

$$
P=\frac12D^{\mathsf T}GD+W,
\qquad D=-i\nabla.
\tag{4}
$$

All identities below hold on compact smooth vectors in the full coefficient fiber. They therefore apply directly to the actual inherited domain when the scalar cutoffs and vector fields respect its covariance. No scalar replacement of $W$ is made.

For a real cutoff $\chi$, the exact commutator and IMS identity are

$$
[P,\chi]
=-i(G\nabla\chi)\cdot D-\frac12\Delta_G\chi,
\tag{5}
$$

$$
\boxed{\quad
\langle\chi u,P\chi u\rangle
=\operatorname{Re}\langle\chi^2u,Pu\rangle
+\frac12\int(\nabla\chi)^{\mathsf T}G\nabla\chi\,|u|^2.
\quad}
\tag{6}
$$

For a finite quadratic partition $\sum_j\chi_j^2=1$, summing (6) leaves only the displayed multiplication error. Its absolute value is bounded by

$$
\frac{\|G\|}{2}\sum_j\|\nabla\chi_j\|_\infty^2\|u\|^2.
$$

Thus slowly varying scalar partitions have small IMS error on normalized candidates, without any momentum bound. However, $P$ is indefinite. A lower bound on $\|P\chi u\|$ supplies no positive lower bound on $\langle\chi u,P\chi u\rangle$. Equation (6) alone cannot turn the supported residual estimate into mass exclusion.

The probability current is

$$
j=G\operatorname{Im}(u^\dagger\nabla u),
\qquad
\operatorname{div}j=-2\operatorname{Im}(u^\dagger Pu).
$$

Consequently

$$
\boxed{\quad
\int\nabla\chi\cdot j
=2\operatorname{Im}\langle\chi u,Pu\rangle,
\qquad
\left|\int\nabla\chi\cdot j\right|
\le2\|\chi\|_\infty\|u\|\|Pu\|.
\quad}
\tag{7}
$$

For uniformly bounded $\chi$, this signed net current vanishes on normalized approximate eigenvectors. It does not bound the two opposing currents separately or the quadratic derivative stress (3).

## Exact positive-commutator boundary form

For a real vector field $v$ and real function $m$, put

$$
A(v)=\frac12(v\cdot D+D\cdot v),
\qquad
\mathcal B(v,m)=i[P,A(v)]+mP+Pm.
$$

Writing

$$
S_{v,ij}=\frac12\left(G_{ik}\partial_kv_j+G_{jk}\partial_kv_i\right),
\qquad M=S_v+mG,
$$

the exact differential expression is

$$
\mathcal B(v,m)=D^{\mathsf T}MD+N,
\tag{8}
$$

$$
N=-v\cdot\nabla W+2mW
-\frac14\Delta_G\operatorname{div}v
-\frac12\Delta_Gm.
\tag{9}
$$

Localize the multiplier symmetrically:

$$
A_\chi=\chi A(v)\chi=A(\chi^2v),
\qquad m_\chi=\chi^2m,
\qquad \mathcal B_\chi=\mathcal B(\chi^2v,\chi^2m).
$$

Then

$$
\boxed{\quad
\langle u,\mathcal B_\chi u\rangle
=\langle\chi u,\mathcal B(v,m)\chi u\rangle
+\mathcal T_\chi(u)+\int\mathcal R_\chi|u|^2,
\quad}
\tag{10}
$$

where $\mathcal T_\chi$ is (3), and the scalar remainder is exactly

$$
\begin{aligned}
\mathcal R_\chi={}&\chi\operatorname{div}(M\nabla\chi)\\
&-\frac14\left[
\Delta_G\operatorname{div}(\chi^2v)
-\chi^2\Delta_G\operatorname{div}v\right]\\
&-\frac12\left[
\Delta_G(\chi^2m)-\chi^2\Delta_Gm\right].
\end{aligned}
\tag{11}
$$

In particular, the complete potential and Clifford matrix cancel out of both boundary terms. To verify (10), use

$$
S_{\chi^2v}+\chi^2mG
=\chi^2M+\chi\bigl[(G\nabla\chi)\otimes v
+v\otimes(G\nabla\chi)\bigr].
$$

Integration by parts gives

$$
\langle\chi u,D^{\mathsf T}MD\chi u\rangle
=\int\chi^2(Du)^\dagger M Du
-\int\chi\operatorname{div}(M\nabla\chi)|u|^2.
$$

The remaining multiplication terms yield (11). For a cutoff varying at scale $\ell$, the remainder is bounded on its transition by

$$
|\mathcal R_\chi|
\le C\left[
|v|\ell^{-3}+(|Dv|+|m|)\ell^{-2}
+(|D^2v|+|Dm|)\ell^{-1}\right].
\tag{12}
$$

By contrast, the principal boundary symbol is
$2\chi((G\nabla\chi)\cdot p)(v\cdot p)$, which has no fixed sign. Pairing the left side of (10) with the residual only gives

$$
|\langle u,\mathcal B_\chi u\rangle|
\le2\|Pu\|\bigl(\|A_\chi u\|+\|\chi^2mu\|\bigr).
\tag{13}
$$

This identity retains, rather than removes, the quadratic collar stress.

## Actual tetrahedral perturbation

Use $x=(s,b)$ and $z=(c,a)$, and reverse the sign of the actual operator:

$$
P=H-e=-(K-\lambda),
\qquad
G=(-G_+)\oplus J,
\qquad
G_+=I_5\oplus\tfrac12I_{30},
\quad J=\mu I_7\oplus\tfrac{3\mu}{2}I_3.
$$

Let $q(z)=-V(0,z)$, $r=|z|$, and take the accepted smooth field

$$
v_z=-\frac{\nabla q}{r^3},
\qquad v_x=-\frac{2x}{r},
\qquad m=\frac1r.
\tag{14}
$$

It may be extended smoothly outside the radial annulus under consideration; all ensuing identities depend only on its values near the packet. At a pure tetrahedral point the coefficient $M$ in (8) is $1/r$ on the $s$ block and $\mu/r$ on the radial $c$ direction. The accepted estimate makes the whole form coercive in the narrow region used below.

Let $\psi_{R,M}$ be the normalized angularly localized packet from [tetrahedral microlocal flux](tetrahedral-microlocal-flux.md#tetrahedral-angular-localization). Set $\rho=|s|$ and $r_c=|c|$. In that construction,

$$
\psi_{R,M}
=\frac{g_s(\rho/R)g_c(r_c/R)}{N_sN_c}
F_{5,l_s,\sqrt\mu M}(\rho)
F_{7,l_c,M}(r_c)
A_{D_R/R}(\omega_s,\omega_c,a,b).
\tag{15}
$$

The full-fiber angular coefficient has norm one, retains every inherited covariance condition, is confined to angular distance $O(D_R/R)$ from the tetrahedral link, and has bounded $(a,b)$ support and derivatives. Its first two $c$ angular derivatives have norms $O((R/D_R)^j)$. The $s$ angular degree is fixed. The regular radial factors obey

$$
F_{d,l,k}(t)=t^{-(d-1)/2}
\bigl[\sin(kt-\alpha_{d,l})+O((kt)^{-1})\bigr],
$$

$$
F'_{d,l,k}(t)=k t^{-(d-1)/2}
\bigl[\cos(kt-\alpha_{d,l})+O((kt)^{-1})\bigr].
\tag{16}
$$

Here $g_s=1$ near zero and $g_c$ is supported in a fixed positive annulus. With

$$
I_s=\int_0^\infty g_s(t)^2dt,
\qquad I_c=\int_0^\infty g_c(t)^2dt,
$$

their normalizations and the complete residual satisfy

$$
N_s^2\sim\frac R2I_s,
\qquad N_c^2\sim\frac R2I_c,
\qquad
\sup_{|\lambda|\le L}\|(K-\lambda)\psi_{R,M}\|
\le C(M/R+R^4+D_R^{-2}).
\tag{17}
$$

These are accepted packet estimates. The calculation below uses a new amplitude and computes the quadratic boundary form, rather than only its commutator norm.

Fix small positive $\kappa,\kappa'$ and a nonconstant real smooth cutoff $\chi$ equal to one near $[0,1]$ and zero on $[2,\infty)$. Choose

$$
\ell_R=\kappa R^{1/4},
\qquad D_R=\kappa'R^{1/4},
\qquad M_R=R^6,
\qquad
\chi_R(Y)=\chi(|x|/\ell_R),
$$

$$
\boxed{\quad w_R=\frac{R}{M_R\sqrt{\ell_R}}\psi_{R,M_R}.\quad}
\tag{18}
$$

Equation (17) gives

$$
\|w_R\|=\frac{R}{M_R\sqrt{\ell_R}}\longrightarrow0,
$$

$$
\sup_{|\lambda|\le L}\|(K-\lambda)w_R\|
\le C\left[
\ell_R^{-1/2}
+\frac{R^5}{M_R\sqrt{\ell_R}}
+\frac{R}{M_R\sqrt{\ell_R}D_R^2}\right]
\longrightarrow0.
\tag{19}
$$

The radial and tetrahedral-distance localization factors can be chosen identically one on this packet, exactly as in the accepted angular refinement. Thus $\chi_R$ is the sole outer collar under examination. The uncut packet has $s$ extent of order $R$; it is not confined to the supported-gap region.

## Nonvanishing stress calculation

Put

$$
I_\chi=\int_0^\infty\chi(t)^2dt,
\qquad
J_c=\int_0^\infty\frac{g_c(t)^2}{t}\,dt,
\qquad
C_* =\frac{2\mu I_\chi J_c}{I_sI_c}>0.
\tag{20}
$$

On the support of $\chi_Rw_R$, the $s$ and radial $c$ derivatives dominate. Each contributes

$$
\frac{\mu I_\chi J_c}{I_sI_c}+o(1)
$$

to $\langle\chi_Rw_R,\mathcal B(v,m)\chi_Rw_R\rangle$. This follows by inserting (16), averaging the squared sine or cosine, and using (17). For example, the $s$ contribution before multiplying by the squared amplitude in (18) is

$$
\frac{\mu M_R^2\ell_R I_\chi J_c}
{R^2I_sI_c}(1+o(1)).
\tag{21}
$$

The coefficient perturbation away from the cone is relatively
$O((D_R+\ell_R)/R)=o(1)$. Mixed radial terms have the same small relative factor. Angular derivatives, bounded $(a,b)$ derivatives, and derivatives of $\chi_R$ contribute $o(1)$. In the $s$ factor, the regular-origin interval of length $O(M_R^{-1})$ contributes only $O((M_R\ell_R)^{-1})$ relative to (21), so it creates no hidden origin term.

Also

$$
\|1_{\{|x|\le2\ell_R\}}w_R\|^2=O(R/M_R^2).
\tag{22}
$$

On this support the full multiplication term $N$ in (9) has norm at most $CR^3$, uniformly in bounded $\lambda$. Its expectation is therefore $O(R^4/M_R^2)=o(1)$, including the complete Clifford term. This proves the first limit in (2).

For the stress, the leading derivative directions are the radial $s$ terms in both factors of (3). Since $G_s=-I_5$ and $v_s=-2s/r$, their contribution is

$$
4\int\chi(\rho/\ell_R)\chi'(\rho/\ell_R)
\frac{\rho}{r\ell_R}|\partial_\rho w_R|^2.
\tag{23}
$$

Its limit is

$$
\frac{4\mu J_c}{I_sI_c}
\int_0^\infty t\chi(t)\chi'(t)\,dt
=-\frac{2\mu I_\chi J_c}{I_sI_c}
=-C_*.
\tag{24}
$$

The integration by parts has no endpoint contribution. The radial $c$ component of $v_c$ is $O(D_R^2/R^2)$: homogeneity gives $c\cdot\nabla_cq=O(R^2D_R^2)$ on this support, with bounded $a$. Its possible high-frequency cross term in (3) is consequently $O(D_R^2/(\ell_RR))=o(1)$. The other derivative terms are smaller. Replacing $\rho$ by $|x|$ changes the leading radial coefficient relatively by $O(\ell_R^{-2})$ because $b$ is bounded; its extra $b$ derivative acts on a uniformly bounded derivative of the angular coefficient. Thus (24) holds for the actual cutoff in (18), proving the second limit in (2).

For the scalar remainder, (12) and $D_R\asymp\ell_R$ give

$$
|\mathcal R_{\chi_R}|
\le C\left[(R\ell_R^2)^{-1}+(R^2\ell_R)^{-1}\right]
$$

on the collar. Together with (22), this shows

$$
\int\mathcal R_{\chi_R}|w_R|^2\longrightarrow0.
\tag{25}
$$

The left side of (10) also tends to zero directly. Radial $s$ differentiation, radial $c$ differentiation, and the remaining derivatives respectively give

$$
\|A_{\chi_R}w_R\|
\le C\left[
\frac{\ell_R}{\sqrt R}
+\frac{D_R^2}{R^{3/2}}
+\frac1{M_R\sqrt R}\right]\longrightarrow0,
\qquad
\|\chi_R^2mw_R\|\le\frac C{M_R\sqrt R}.
\tag{26}
$$

Equations (13) and (19) imply
$\langle w_R,\mathcal B_{\chi_R}w_R\rangle\to0$.
Thus the cancellation in (2) is consistent with the exact residual pairing, including its localized multiplier norm.

## Consequence for a normalized candidate

The perturbation $w_R$ itself is not normalized and proves no existence of approximate eigenvectors. Suppose conditionally that $u_R$ is a normalized approximate-eigenvector family in the same inherited sector at bounded real energies. Then both

$$
\widehat u_R^{\,\pm}
=\frac{u_R\pm w_R}{\|u_R\pm w_R\|}
$$

are normalized approximate-eigenvector families. For every uniformly bounded operator family $O_R$, their bounded-observable expectations differ from those of $u_R$ by $o(1)$, since $\|w_R\|\to0$.

Nevertheless, the quadratic parallelogram identity gives

$$
\mathcal T_{\chi_R}(u_R+w_R)
+\mathcal T_{\chi_R}(u_R-w_R)
-2\mathcal T_{\chi_R}(u_R)
=2\mathcal T_{\chi_R}(w_R)\longrightarrow-2C_*.
\tag{27}
$$

Since both normalization factors tend to one, the stress cannot tend to zero for all three normalized candidate families. Hence an assertion that every normalized approximate eigenvector has negligible stress on these collars is false whenever such candidates exist. In particular, (1)–(2) rule out a uniform estimate

$$
|\mathcal T_{\chi_R}(u)|
\le C\bigl(\|Pu\|+\|u\|\bigr)^2
\tag{28}
$$

with $C$ independent of $R$ on the actual compact smooth inherited domain.

The conclusion concerns the unbounded coercive energy and its boundary stress. Bounded mass observables remain stable under the perturbation. A bounded phase-space observable or regularized multiplier may therefore still localize candidate mass, provided its coercivity and all remainders are proved uniformly. The identities here identify the precise term that the direct unbounded tetrahedral multiplier cannot discard; they do not establish a global spectral obstruction or a no-go theorem for microlocal localization.
