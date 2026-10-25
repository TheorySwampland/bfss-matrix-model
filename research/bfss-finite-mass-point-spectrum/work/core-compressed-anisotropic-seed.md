# An actual compressed seed for every spatial harmonic reference

## Result and scope

The proper-color polynomial seed from [the preceding calculation](core-compressed-pauli-polynomial.md) survives every positive spatial harmonic reference, with the original isotropic kinetic term retained. The key is to order the nine frequencies and align the larger Pauli amplitude with the largest frequency. Its quadratic oscillator compensation then pays the worst weighted polynomial coefficient cost. The other seven frequencies are bounded by the second largest frequency. A constrained two-variable minimization recovers the same leading coefficient $169/4$ as in the isotropic estimate, up to the explicitly paid neighborhood width.

The result is a positive large-time floor for the actual compressed Golden--Thompson right side. It applies on domains containing all spatial rotations of one specified Pauli neighborhood, which fits strictly inside the radius-two core and native matrix cap two. It retains a proper two-sided color projection and the exponential of the compressed fermion field. No convexity under spatial averaging or sign assumption on a compressed holonomy character is used.

This is not a lower bound for true physical heat. It does not prove that the actual source occupies this neighborhood or satisfies a balance restriction there. These batch-96 derivations await independent review.

## The unchanged polynomial seed

Let $N=2m$, $d=N^2-1$, $k=N^2$ and $h=d^{-1}$. Fix $a\ge b>0$ with $a^2+b^2=x^2$, and write $u=2a^2b^2$. In a chosen spatial orthonormal basis, take

$$
y_1^0=\frac a{\sqrt N}\sigma_3\otimes I_m,\qquad
y_2^0=\frac b{\sqrt N}\sigma_1\otimes I_m,\qquad
y_i^0=0\quad(i\ge3).
\tag{1}
$$

The preceding note supplies a gauge-equivariant full-Fock polynomial $F_N$, depending only on the first two components, and its actual normalized ground value:

$$
\begin{gathered}
F_N(y^0)=\psi_N,\qquad \deg F_N\le2k,\\
\Phi(y^0)\psi_N=-G_N\psi_N,\qquad
G_N=\frac{4Nx}{\sqrt d},\qquad
U(y^0)=\frac d{N^2}u,\\
\|F_N(z)\|
\le\left[e\left(\frac12+\frac{2|z|^2}{x^2}\right)\right]^k
\qquad(z\text{ in the complexified active two-plane}).
\end{gathered}
\tag{2}
$$

These statements concern the original field. The polynomial is the normalized top pair power of $P_-(z)J$, where $P_-(z)=(D(z)^2-D(z))/2$ and $J$ is the Kramers symplectic matrix. Its values away from the Pauli orbit are polynomial vectors, not claimed ground states.

Let $P_N$ be the same constant color spectral projection as in that note, or any larger constant color spectral projection. Its ground retention and actual compression-energy estimates are

$$
\begin{gathered}
p_N=\|P_N\psi_N\|^2=1-\delta_N\longrightarrow1,\qquad
v_N=P_N\psi_N/\sqrt{p_N},\\
\langle v_N,\Phi_P(y^0)v_N\rangle
\le-\widetilde G_N,\qquad
\widetilde G_N=G_N\left(1-\frac{2\delta_N}{p_N}\right)
\longrightarrow4x,\qquad
\Phi_P=P_N\Phi P_N.
\end{gathered}
\tag{3}
$$

For example, this holds whenever the retained interval of $C_G/(Nd)$ contains the limiting mean $2-u/(2x^4)$ in its interior. The accepted Casimir variance is $O(d^{-1})$, so a fixed interior interval gives $\delta_N=O(d^{-1})$. Since the color Casimir commutes with Spin(9), spatially rotating the seed and its spin vector leaves $p_N$ and (3) unchanged.

## Ordering the reference before choosing the seed

A positive gauge-invariant quadratic potential is a positive symmetric matrix on the nine spatial labels, tensored with the identity on the irreducible adjoint color space. Diagonalize it by a spatial rotation and order its frequencies:

$$
K_{\boldsymbol\omega}
=-h^2\Delta+\sum_{i=1}^9\omega_i^2|y_i|^2,
\qquad
\ell_i=2t\omega_i,\qquad
\ell_1\ge\ell_2\ge\cdots\ge\ell_9\ge0.
\tag{4}
$$

The kinetic operator in (4) is unchanged. Zero frequencies mean continuous limits. After this diagonalization, choose the rotated seed so that the amplitude $a$ in (1) lies on the first axis and $b$ lies on the second. This is an adaptive choice of one point inside the required rotated family; it is not an average over rotations.

Set

$$
\begin{gathered}
c_i=\frac{\ell_i}{2t\sinh\ell_i},\qquad
\kappa_i=dc_i,\qquad
a_i=\frac{d\ell_i\coth\ell_i}{2t},\\
m_{\boldsymbol\ell}
=\prod_{i=1}^9\left(\frac{\kappa_i}{2\pi}\right)^{d/2},
\qquad
b_i=\frac{\ell_i^2-2\ell_i\coth\ell_i}{4t}.
\end{gathered}
\tag{5}
$$

The function $\ell/\sinh\ell$ is decreasing on $[0,\infty)$, since its derivative has numerator $\sinh\ell-\ell\cosh\ell\le0$. Therefore

$$
0<c_1\le c_2\le\cdots\le c_9\le\frac1{2t}.
\tag{6}
$$

In particular the largest reference frequency carries the smallest coherent variance parameter.

## The actual weighted coefficient norm

Define $w(y)=(\sqrt{\kappa_i}y_i)_{i=1}^9$. The positive physical oscillator diagonal has the exact expansion

$$
A_{\boldsymbol\ell}(y)
=m_{\boldsymbol\ell}e^{-\sum_i a_i|y_i|^2}
\sum_{l\ge0}\frac1{l!}R_l(w(y))^*R_l(w(y)),
\qquad
R_l(w)v=\Pi_l(w^{\otimes l}\otimes v).
\tag{7}
$$

Here $\Pi_l$ is the original gauge-invariant projection. Rewrite $F_N(y)$ as a polynomial in $w(y)$. The resulting coefficient tensors remain gauge invariant, since the separate scalar factors on spatial components commute with the gauge action. If their squared Gaussian coefficient norm is denoted by $\mathfrak D_N(\boldsymbol\kappa)$, the same exact complex Wick contraction as before gives

$$
\mathfrak D_N(\boldsymbol\kappa)
=\mathbb E\|F_N(Z_1,Z_2)\|^2,
\qquad
Z_i\sim\mathcal N_{\mathbb C}(0,\kappa_i^{-1}I_d)
\quad(i=1,2),
\tag{8}
$$

with independent $Z_1,Z_2$. No other frequency enters this coefficient norm, because the polynomial uses only the active two-plane.

The actual weighted radial moment is

$$
\mathbb E(|Z_1|^2+|Z_2|^2)^{2k}
=
\sum_{j=0}^{2k}\binom{2k}{j}
(d)_j(d)_{2k-j}
\kappa_1^{-j}\kappa_2^{-(2k-j)}.
\tag{9}
$$

By (6), it is at most $\kappa_1^{-2k}(2d)_{2k}$. Applying (2), Minkowski's inequality and $(2d)_{2k}^{1/(2k)}\le4k$ yields

$$
\boxed{
\mathfrak D_N(\boldsymbol\kappa)
\le
\left[e\left(\frac12+\frac{8k}{\kappa_1x^2}\right)\right]^{2k}.
}
\tag{10}
$$

This bound uses the worst of the two active variances. Its apparent anisotropic loss will be paid by the first active component's actual quadratic compensation, rather than replaced by an equal allocation among nine frequencies.

Weighted Cauchy--Schwarz in (7), applied to the invariant coefficients in (8), gives the global rank-one inequality

$$
\boxed{
P_NA_{\boldsymbol\ell}(y)P_N
\ge
\frac{m_{\boldsymbol\ell}e^{-\sum_i a_i|y_i|^2}}
{\mathfrak D_N(\boldsymbol\kappa)}
|P_NF_N(y)\rangle\langle P_NF_N(y)|.
}
\tag{11}
$$

Consequently the actual compressed matrix exponential satisfies

$$
\operatorname{Tr}_{P_N\mathcal F_N}
\left(P_NA_{\boldsymbol\ell}(y)P_Ne^{-2td\Phi_P(y)}\right)
\ge
\frac{m_{\boldsymbol\ell}e^{-\sum_i a_i|y_i|^2}}
{\mathfrak D_N(\boldsymbol\kappa)}
\left\|e^{-td\Phi_P(y)}P_NF_N(y)\right\|^2.
\tag{12}
$$

Neither (11) nor (12) requires the color projection to commute with the original field. They do not use the sign of any individual gauge coefficient.

## The full-volume neighborhood

Take the centrally symmetric capped body from [the coherent spatial theorem](core-coherent-spatial-phase-lower.md),

$$
K_N(\rho)=
\left\{z:|z|\le\rho,\quad
\left\|\sum_i z_i^2\right\|^{1/2}
\le\frac{16\rho}{\sqrt N}\right\},
\qquad
\operatorname{Vol}K_N(\rho)\ge\tfrac12\operatorname{Vol}B_{9d}(\rho).
\tag{13}
$$

It is invariant under simultaneous gauge and orthogonal spatial rotations. Assume $0<\rho<b$. Put

$$
\alpha=(a-\rho)^2,\qquad
\beta=(b-\rho)^2,\qquad
R=x+\rho,\qquad
U_+=(\sqrt u+2x\rho+16\rho^2)^2.
\tag{14}
$$

On the reference-adapted translate $y^0+K_N(\rho)$, one has $|y_1|^2\ge\alpha$, $|y_2|^2\ge\beta$, $|y|^2\le R^2$ and $U(y)\le U_+$. Since $\ell_i\coth\ell_i\le\ell_i+1\le\ell_1+1$,

$$
\sum_i b_i|y_i|^2
\ge
\frac{\alpha\ell_1^2+\beta\ell_2^2}{4t}
-\frac{R^2(\ell_1+1)}{2t}.
\tag{15}
$$

The positive quadratic terms from the other seven components have only been discarded after their actual values entered this inequality.

The spatial polynomial transfer from the preceding note is uniform in these rotations and frequencies. Indeed the polynomial $F_N$ on the radius-$R$ ball has the same norm bound (2), and the original compressed field satisfies $\|\Phi_P(y)\|\le4\sqrt2R$. Taylor truncation of $e^{-td\Phi_P(y)}P_NF_N(y)$ to degree $2k+O(td)$ therefore gives, for large fixed $t$ and then large $N$,

$$
\begin{gathered}
\int_{y^0+K_N(\rho)}
\left\|e^{-td\Phi_P(y)}P_NF_N(y)\right\|^2dy
\ge
\frac{\operatorname{Vol}K_N(\rho)}{8\mathcal K_N}
p_Ne^{2td\widetilde G_N},\\
\frac1d\log\mathcal K_N=9\log t+O(1)+o_N(1).
\end{gathered}
\tag{16}
$$

The constants in this statement are independent of the reference and the adapted spatial rotation. The proof uses the same bounded-degree polynomial center-value inequality, with the same original compressed exponential; no Fock-dimension factor or coherent Poisson tail is introduced.

Let $\mathcal C_{N,P}(t,\boldsymbol\ell;\Omega_N)$ be the exact anisotropic compressed Golden--Thompson right side. If the domain contains this translate, (12), (15) and (16) give the finite-rank lower bound

$$
\begin{aligned}
\mathcal C_{N,P}
\ge{}&
\frac{m_{\boldsymbol\ell}\operatorname{Vol}K_N(\rho)}
{8\mathcal K_N\mathfrak D_N(\boldsymbol\kappa)}
p_N\\
&\times
\exp\left\{
d\left[
\frac{\alpha\ell_1^2+\beta\ell_2^2}{4t}
-\frac{R^2(\ell_1+1)}{2t}
+2t(\widetilde G_N-U_+)
\right]\right\}.
\end{aligned}
\tag{17}
$$

## Paying all nine frequencies

The exact ball volume and (13) give, uniformly in the frequencies,

$$
\frac1d\log\left[m_{\boldsymbol\ell}\operatorname{Vol}K_N(\rho)\right]
\ge
\frac12\sum_{i=1}^9\log c_i
+\frac92\log\frac{e\rho^2}{9}+o_N(1).
\tag{18}
$$

For $t\ge1$, (10) gives $-d^{-1}\log\mathfrak D_N\ge(2k/d)\log c_1-C_x$, with the fixed $C_x$ displayed in the preceding note. Using $\log c_i\ge-\ell_i-\log(2t)$ and the ordering in (4), one obtains

$$
\begin{aligned}
\frac12\sum_i\log c_i+\frac{2k}{d}\log c_1
&\ge
-\left(\frac92+\frac{2k}{d}\right)\log(2t)
-\left(\frac12+\frac{2k}{d}\right)\ell_1
-\frac12\sum_{i=2}^9\ell_i\\
&\ge
-\left(\frac92+\frac{2k}{d}\right)\log(2t)
-\left(\frac12+\frac{2k}{d}\right)\ell_1
-4\ell_2.
\end{aligned}
\tag{19}
$$

Thus all seven inactive directions are paid. Only the ordered pair $(\ell_1,\ell_2)$ remains.

Set

$$
A_N(t)=\frac12+\frac{2k}{d}+\frac{R^2}{2t}.
\tag{20}
$$

For $N\ge2$ and $t\ge\max\{1,R^2\}$, $A_N(t)\le11/3<4$. Since $a\ge b>\rho$, $\alpha\ge\beta>0$. The exact constrained quadratic minimum is therefore

$$
\boxed{
\inf_{\ell_1\ge\ell_2\ge0}
\left[
\frac{\alpha\ell_1^2+\beta\ell_2^2}{4t}
-A_N(t)\ell_1-4\ell_2
\right]
=
-\frac{t(A_N(t)+4)^2}{\alpha+\beta}.
}
\tag{21}
$$

For completeness, the unrestricted critical point has $\ell_1=2tA_N/\alpha$ and $\ell_2=8t/\beta$, violating the ordering. On the boundary the minimum is at $\ell_1=\ell_2=2t(A_N+4)/(\alpha+\beta)$. The derivative into the allowed direction $\ell_1-\ell_2\ge0$ there is proportional to $4\alpha-A_N\beta\ge0$. Strict convexity proves (21). This is a minimization of the paid lower certificate, not a claim that the exact comparison itself is minimized by an isotropic reference.

Crucially, the finite-rank factor $2k/d=2+2/d$ remains inside (21). Thus arbitrary rank-dependent frequencies are controlled before the rank limit.

## The uniform anisotropic floor

Combining (3), (16)--(21) proves, for all sufficiently large fixed $t$,

$$
\boxed{
\liminf_{\substack{N\to\infty\\N\ {\rm even}}}
\inf_{\boldsymbol\ell\ge0}
\frac1d\log\mathcal C_{N,P}(t,\boldsymbol\ell;\Omega_N)
\ge
\left[
8x-2U_+-\frac{169}{4((a-\rho)^2+(b-\rho)^2)}
\right]t
-\frac{31}{2}\log t-C.
}
\tag{22}
$$

For (22), the domain must contain the reference-adapted neighborhood for every reference in the infimum. A sufficient fixed hypothesis is that $\Omega_N$ contains the Spin(9) and gauge saturation of $y^0+K_N(\rho)$. The same estimate then applies to every positive symmetric spatial coefficient matrix, before diagonalization. All constants are independent of that matrix.

Since $a+b\le\sqrt2x$,

$$
(a-\rho)^2+(b-\rho)^2
=x^2-2\rho(a+b)+2\rho^2
\ge(x-\sqrt2\rho)^2.
\tag{23}
$$

The simpler coefficient $8x-2U_+-169/[4(x-\sqrt2\rho)^2]$ is consequently also valid. Its difference from the isotropic coefficient is entirely a fixed neighborhood-width debit.

## The same proper-color core patch

Keep exactly the preceding fixed seed and color window:

$$
\begin{gathered}
x=\frac{1999}{1000},\qquad
u=\frac{533}{200},\qquad
\rho=\frac1{100000},\\
a^2,b^2=\frac{x^2\pm\sqrt{x^4-2u}}2,\qquad
P_N=\mathbf1_{[37/20,\,99/50]}
\left(\frac{C_G}{Nd}\right).
\end{gathered}
\tag{24}
$$

The limiting normalized color mean is approximately $1.916552$, strictly inside this proper window. Every rotated neighborhood has radius at most $1.99901<2$ and native matrix cap $1.99916<2$. The actual scalar color--potential restriction remains satisfied for even $N\ge32$ and every $0\le c\le2$, as proved for this same patch in the preceding note. These geometric properties are invariant under the reference-adapted rotation.

The exact coefficient in (22) is approximately $0.0885356$. A simpler rigorous bound from (23) is

$$
\boxed{
\gamma_{\rm an}:=
8x-2(\sqrt u+2x\rho+16\rho^2)^2
-\frac{169}{4(x-\sqrt2\rho)^2}
>0.0885.
}
\tag{25}
$$

For an explicit rational verification, use $\sqrt u<1632483/10^6$ and $\sqrt2<1414214/10^6$. Substitution gives a rational lower bound greater than $0.0885173$; both square-root inequalities follow by squaring positive rationals.

Therefore, on any bounded gauge-invariant domain containing the full spatially rotated patch,

$$
\liminf_{t\to\infty}\frac1t
\liminf_{\substack{N\to\infty\\N\ {\rm even}}}
\inf_{K\ {\rm spatial\ harmonic}}
\frac1d\log\mathcal C_{N,P}(t,K;\Omega_N)
\ge\gamma_{\rm an}>0.
\tag{26}
$$

The reference class in (26) keeps the original kinetic term and permits every positive gauge-invariant spatial quadratic potential. The rank limit is taken before large time, while the reference infimum is taken before rank.

## Remaining interface

Unequal spatial oscillator frequencies no longer avoid the actual compressed comparison floor on the stated rotated domain. The proof uses a single adapted seed for each reference and pays its true weighted Gaussian coefficient norm. It does not average nonpositive gauge integrands or presume spatial convexity.

The next distinction is the actual source restriction. The polynomial ground seed does not satisfy an imposed balance equation merely because it passes the scalar color--potential test. A further balance restriction, a chronological heat estimate, or a proved source avoidance of the rotated patch remains a different problem. The floor supplies no positive point eigenvector and no exclusion theorem for the original increasing-rank mass target.

## Provenance

The entry was reread in full for this batch. Accepted own-unit inputs are the actual Pauli polynomial and its norm bound, Casimir concentration and compression energy, coherent physical diagonal, capped spatial body and polynomial transfer. The weighted two-component Gaussian coefficient identity, frequency ordering and adaptive orientation, full nine-frequency payment, constrained minimization and uniform anisotropic consequence are derived here. The Markdown style skill remains applied. No external source, other research unit, forum, AGENTS2.md, shared metadata edit or commit was used. Unchanged earlier proofs were not independently re-audited.
