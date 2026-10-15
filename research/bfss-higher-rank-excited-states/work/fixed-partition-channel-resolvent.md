# Fixed-partition channel resolvent

Date: 2026-10-16. Batch: 046. Status: the complete physical channel Hilbert resolvent extends to a locally uniform energy-antidual inverse for every fixed partition. The [ENTRY](../ENTRY.md) was read in full. This is a channel form theorem; it does not assert a new global Fredholm theorem. The new deduction awaits independent review.

## Complete channel form

Fix a proper partition $\mathcal P=(n_1,\ldots,n_r)$ of $N$, with $r\ge2$. For every proper child use the actual fixed deformation supplied by [fixed-rank balanced deformation induction](fixed-rank-balanced-deformation-induction.md), and put

$$
A_a=H_{n_a}(i\theta),\qquad
a_\theta=e^{-2i\theta},\qquad
T_C=-\tfrac12\Delta_C.
\tag{1}
$$

The center variable $C$ is an orthonormal Jacobi coordinate for the trace metric on $\sum_an_ac_a=0$, so it ranges over $\mathbb R^{9(r-1)}$. The center Clifford module $\mathcal F_C$ has $16(r-1)$ real fermions. A singleton child has $H_1=0$ on $\mathbb C$ and no internal Clifford factor.

The ordered Hilbert space is

$$
\mathscr H_{\mathcal P}^{\rm ord}
=\left(\widehat\bigotimes_{a=1}^r
\mathscr H_{n_a}^{\rm phys}\right)
\widehat\otimes L^2(\mathbb R^{9(r-1)};\mathcal F_C).
\tag{2}
$$

Every factor is the complete child space. In particular all child continuous spectra, nonreal spectral points, angular modes and fermionic states remain present. The tensor grading fixes the fermion signs; every Hamiltonian and every form in this note is even.

Let $k_{\mathcal P,0}$ be the positive form $\sum_aq_{n_a,0}^{\rm phys}+t_C$ on the intersection of the lifted child form domains and the center $H^1$ domain. Write

$$
S_{\mathcal P}=I+\sum_aH_{n_a}(0)\otimes I+T_C,\qquad
\mathcal V_{\mathcal P}^{\rm ord}=D(S_{\mathcal P}^{1/2}),
\qquad
\|u\|_{\mathcal V}^2=k_{\mathcal P,0}[u]+\|u\|^2 .
\tag{3}
$$

Here $S_{\mathcal P}$ is defined by its positive form sum. Algebraic form tensors are dense in (3): truncate each separate positive reference factor spectrally and then approximate by finite tensor sums; on every bounded spectral box the reference form and Hilbert norms are equivalent. Equation (3) concerns a positive self-adjoint reference; it makes no square-root-domain assertion for a distorted child or for the distorted sum.

The distorted channel form on this same domain is

$$
k_{\mathcal P,\theta}
=\sum_aq_{n_a,i\theta}^{\rm phys}
+a_\theta t_C.
\tag{4}
$$

Tensoring the actual child form estimates with the other factors is allowed by their spectator-uniform bounds. For the finitely many child ranks choose one sufficiently small parameter disk. On algebraic form tensors and then by density,

$$
\begin{aligned}
|k_{\mathcal P,\theta}[u,v]|
&\le C\|u\|_{\mathcal V}\|v\|_{\mathcal V},\\
|k_{\mathcal P,\theta}[u]-k_{\mathcal P,0}[u]|
&\le C|\theta|
\bigl(k_{\mathcal P,0}[u]+C\|u\|^2\bigr),\\
\operatorname{Re}k_{\mathcal P,\theta}[u]
&\ge c\|u\|_{\mathcal V}^2-C_0\|u\|^2 .
\end{aligned}
\tag{5}
$$

Thus (4) is a densely defined closed sectorial form on the full space (3). Its associated operator is the precise realization of
$K_{\mathcal P,\theta}^{\rm ord}=\sum_aA_a+a_\theta T_C$ used below. No sum of informal operator domains is substituted for this form realization. The constants are uniform for $\theta$ in a smaller fixed compact parameter interval and may depend on the finite partition.

## Physical exchange reduction

Let $r_m$ be the number of blocks of size $m$ and set $\Gamma_{\mathcal P}=\prod_mS_{r_m}$. The residual connected gauge group has already been imposed in each child factor. The remaining normalizer quotient acts by an honest unitary representation $U_\sigma$ on (2): it permutes equal-rank child factors with their grading, transforms the Jacobi center coordinate orthogonally, and applies the actual center Clifford action inherited from the parent gauge representation.

This is the action of the quotient after connected gauge invariance, so changing a normalizer lift by a connected block-gauge element does not change it. The [fixed-rank vacuum reduction](fixed-rank-vacuum-reduction.md) proves that the fast vacuum supplies no further scalar character. A separately chosen Clifford lift or an ungraded child exchange would not define the same physical reduction.

The same fixed map is used on all children of a given rank. Consequently $U_\sigma$ preserves both (3) and (4), and is unitary for the reference form norm. Define

$$
\Pi_\Gamma=\frac1{|\Gamma_{\mathcal P}|}
\sum_{\sigma\in\Gamma_{\mathcal P}}U_\sigma,\qquad
\mathscr H_{\mathcal P}=\Pi_\Gamma\mathscr H_{\mathcal P}^{\rm ord},
\qquad
\mathcal V_{\mathcal P}=\Pi_\Gamma\mathcal V_{\mathcal P}^{\rm ord}.
\tag{6}
$$

The projection is orthogonal on both reference spaces, and $\mathcal V_{\mathcal P}$ is dense in $\mathscr H_{\mathcal P}$. Form invariance gives
$k[\Pi_\Gamma u,v]=k[u,\Pi_\Gamma v]$. Thus the physical form restriction is closed sectorial and its associated operator satisfies

$$
D(K_{\mathcal P,\theta})
=D(K_{\mathcal P,\theta}^{\rm ord})\cap\mathscr H_{\mathcal P},
\qquad
K_{\mathcal P,\theta}
=K_{\mathcal P,\theta}^{\rm ord}|_{\mathscr H_{\mathcal P}} .
\tag{7}
$$

Both the Hilbert resolvent and every form inverse constructed below commute with the finite group wherever they are defined on the ordered space. They therefore restrict to (6). The theorem below also applies directly to the physical operator when a point is in its resolvent but is not in the ordered operator's resolvent. It does not require a prior assertion that the two spectral sets agree.

A fixed additional rotation or superspin restriction requires its own preserved projection and can change the channel spectrum. No such restriction is imposed here.

## Energy-antidual inverse

For this section let $\mathscr H=\mathscr H_{\mathcal P}$, $\mathcal V=\mathcal V_{\mathcal P}$, $k=k_{\mathcal P,\theta}$ and $K=K_{\mathcal P,\theta}$. The same proof applies to the ordered spaces. Let $j:\mathcal V\hookrightarrow\mathscr H$ be the dense continuous inclusion and let $\mathcal V^*$ be the anti-dual. Use the convention that $k[u,v]$ is conjugate-linear in $u$ and linear in $v$, and define

$$
\begin{aligned}
\langle u,\mathbb A_zv\rangle
&=k[u,v]-z\langle ju,jv\rangle_{\mathscr H},\\
j^*h(u)&=\langle ju,h\rangle_{\mathscr H},
\qquad \mathbb E=j^*j .
\end{aligned}
\tag{8}
$$

Choose $c_1>0$ so that
$\operatorname{Re}(k[u]+c_1\|u\|^2)\ge c_2\|u\|_{\mathcal V}^2$.
Complex Lax–Milgram gives the bounded inverse
$G=\mathbb A_{-c_1}^{-1}:\mathcal V^*\to\mathcal V$.

Suppose $z\in\rho(K)$ and put $R_H(z)=(K-z)^{-1}$ on $\mathscr H$. The coercive energy estimate gives, for $v=R_H(z)h$,

$$
\begin{aligned}
c_2\|v\|_{\mathcal V}^2
&\le \operatorname{Re}\langle v,(K+c_1)v\rangle\\
&\le \|h\|\|v\|+|z+c_1|\|v\|^2 .
\end{aligned}
\tag{9}
$$

In particular $R_H(z):\mathscr H\to\mathcal V$ is bounded, with the explicit estimate

$$
\|R_H(z)\|_{\mathscr H\to\mathcal V}
\le c_2^{-1/2}
\left(\|R_H(z)\|_{\mathscr H\to\mathscr H}
+|z+c_1|\|R_H(z)\|_{\mathscr H\to\mathscr H}^{\,2}\right)^{1/2}.
\tag{10}
$$

Define the extension

$$
\boxed{\quad
\mathcal R(z)=G+(z+c_1)R_H(z)jG:
\mathcal V^*\longrightarrow\mathcal V .
\quad}
\tag{11}
$$

All maps in (11) are bounded. The identities
$\mathbb A_zG=I-(z+c_1)\mathbb E G$ and
$\mathbb A_zR_H(z)h=j^*h$ imply $\mathbb A_z\mathcal R(z)=I$.
If $\mathbb A_zv=0$, the representation theorem puts $v$ in $D(K)$ and gives $(K-z)v=0$; hence $v=0$. Therefore

$$
\boxed{\quad
\mathbb A_z^{-1}=\mathcal R(z),\qquad
j\mathcal R(z)j^*=R_H(z),\qquad z\in\rho(K).
\quad}
\tag{12}
$$

Conversely, an isomorphism $\mathbb A_z:\mathcal V\to\mathcal V^*$ gives the Hilbert inverse $j\mathbb A_z^{-1}j^*$ by the same representation theorem. Thus form invertibility and Hilbert resolvent membership are equivalent here.

This proof uses the full Hilbert resolvent, so continuous child spectrum creates no separate case. It does not replace a nonnormal resolvent norm by inverse distance to the spectrum.

The form map is affine in $z$. Its inverse is consequently norm holomorphic on $\rho(K)$ and obeys the form resolvent identity

$$
\mathcal R(z)-\mathcal R(w)
=(z-w)\mathcal R(z)\mathbb E\mathcal R(w).
\tag{13}
$$

In particular, for every compact $F\subset\rho(K)$,

$$
\sup_{z\in F}
\|\mathcal R(z)\|_{\mathcal V^*\to\mathcal V}<\infty .
\tag{14}
$$

Alternatively, this local uniformity follows directly from (10)–(11) and norm continuity of the Hilbert resolvent. Common form bounds also give joint local uniformity in the deformation parameter and $z$ on any common resolvent neighborhood.

## Reference-energy normalization

Restrict the positive $S_{\mathcal P}$ of (3) to the physical subspace and call it $S$. Then $\mathcal V=D(S^{1/2})$ with its exact chosen norm. The map $S^{-1/2}:\mathscr H\to\mathcal V$ is unitary for that norm, and its anti-dual adjoint identifies $\mathcal V^*$ with $\mathscr H$. Equation (14) is equivalently

$$
\sup_{z\in F}
\left\|S^{1/2}(K-z)^{-1}S^{1/2}\right\|_{\mathscr H\to\mathscr H}
<\infty .
\tag{15}
$$

The rightmost $S^{1/2}$ in (15) is interpreted as the bounded map from $\mathscr H$ into $\mathcal V^*$, and the middle factor as (11). This is an energy-space statement, not a claim that the literal unbounded product initially exists on all of $\mathscr H$.

If $E_R(z):\mathcal V\to\mathcal V^*$ is a channel Schur error with
$\sup_{z\in F}\|E_R(z)\|\to0$, then for large $R$

$$
(\mathbb A_z+E_R(z))^{-1}
=(I+\mathcal R(z)E_R(z))^{-1}\mathcal R(z)
\tag{16}
$$

exists uniformly on $F$ by a Neumann series. Its norm is at most twice the supremum in (14) once the product of that supremum and the error norm is at most $1/2$. This supplies the exact norm required by the [fixed-rank complement and Schur estimate](fixed-rank-complement-schur.md).

A localized actual error must still be mapped into these full model spaces with its cutoff sources controlled. Neither a Dirichlet restriction to a relative cone nor its inverse is silently identified with the complete tensor model.

## Spectral scope

The resolvent theorem requires only common sectorial forms and $z\in\rho(K)$; it does not require a discrete child window or a formula for $\sigma(K)$. The common form bounds give a shifted narrow numerical sector. They do not alone prove that every proper-rank distorted spectrum lies in the unshifted wedge between $[0,\infty)$ and $a_\theta[0,\infty)$.

For closedness of finite Minkowski sums, the shifted sector is already enough: a convergent sum bounds the real part of every summand from above because all other summands have fixed lower bounds, and the sector then bounds its imaginary part. Since $\operatorname{Re}a_\theta>0$, the same argument controls the free-center parameter. The companion [fixed-rank channel spectrum](fixed-rank-channel-spectrum.md) proves the exact physical spectral set, including every child continuum and residual spectral point, and its ray-invariant connected complement. Equations (12)–(16) therefore give the full physical energy-antidual inverse off that channel set.

The all-rank unshifted spectral wedge would require the additional physical-sheet continuation and global Fredholm inputs. No such all-rank conclusion is inferred from the form extension.

