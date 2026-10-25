# An anisotropic harmonic floor for the actual gauge comparison

## Result and scope

The actual uncompressed Golden--Thompson comparison has a positive large-time exponential floor uniformly over every positive gauge-invariant quadratic harmonic reference, including a different frequency in each spatial direction. An unbalanced Pauli tuple supplies the missing ground seed. Its full-dimensional neighborhood lies strictly inside the radius-two core and passes the previously derived scalar color--potential restriction for every lower color parameter $0\le c\le2$.

The floor concerns the same positive physical gauge diagonal and original fermion exponential before either is replaced by a majorant. It therefore rules out repairing this particular uncompressed comparison by improving its Haar estimate or optimizing its harmonic frequencies on domains containing the specified neighborhood. It is not a physical heat lower bound. It does not transfer through an actual noncommuting fermion color compression, nor show that the actual source occupies this neighborhood. Those distinctions remain essential to the original point-spectrum problem. These batch-95 derivations await independent review.

## The actual unbalanced seed

Use $N=2m$, $d=N^2-1$, $h=d^{-1}$ and native time $\beta=td$. Fix positive amplitudes with $a^2+b^2=x^2$ and put

$$
y_1^0=\frac a{\sqrt N}\sigma_3\otimes I_m,
\qquad
y_2^0=\frac b{\sqrt N}\sigma_1\otimes I_m,
\qquad y_i^0=0\quad(i\ge3).
\tag{1}
$$

The [actual Pauli ground calculation](core-gauge-diagonal-fiber.md) and [retained displacement bound](core-pauli-displacement-correlation.md) apply to every $a,b>0$, not only to balanced amplitudes. They give a normalized full-Fock vector $\psi_N$ with

$$
\begin{gathered}
\Phi(y^0)\psi_N=-G_N\psi_N,
\qquad G_N=\frac{4Nx}{\sqrt d},
\qquad U(y^0)=\frac d{N^2}u,
\qquad u=2a^2b^2,\\
\varphi_N(g):=\langle\psi_N,U_g\psi_N\rangle\ge0,
\qquad H=I_2\otimes U(m),
\qquad U_h\psi_N=\psi_N\quad(h\in H).
\end{gathered}
\tag{2}
$$

In particular the ground-energy slope depends on $x$, whereas $u$ can be decreased by unbalancing the amplitudes. The balanced values $u=x^4/2$ are not a variational restriction of this family.

For later use, the seed can be rotated so that all nine component norms are equal. Suppose $a\ge b$. Choose an angle $\vartheta$ and nine coefficients by

$$
\begin{gathered}
\cos^2\vartheta=\frac{9a^2/x^2-1}{8},\\
(p_1,q_1)=(x/3,0),\qquad
(p_i,q_i)=\frac x3(\cos\vartheta,\sin\vartheta)\quad(2\le i\le5),\\
(p_i,q_i)=\frac x3(\cos\vartheta,-\sin\vartheta)\quad(6\le i\le9),\\
\bar y_i=\frac1{\sqrt N}(p_i\sigma_3+q_i\sigma_1)\otimes I_m.
\end{gathered}
\tag{3}
$$

The angle exists because $a^2/x^2\in[1/2,1)$. Direct summation gives $|p|^2=a^2$, $|q|^2=b^2$ and $p\cdot q=0$. Thus (3) is a genuine $SO(9)$ rotation of (1), with

$$
|\bar y_i|=x/3\quad(1\le i\le9),
\qquad
\left\|\sum_i\bar y_i^2\right\|=x^2/N.
\tag{4}
$$

The corresponding Spin(9) rotation of $\psi_N$ preserves (2), since spin and gauge rotations commute. The stabilizer and its nonnegative ground coefficient are unchanged.

## Every gauge-invariant harmonic reference

First take the reference in diagonal spatial coordinates:

$$
K_{\boldsymbol\omega}=-h^2\Delta+
\sum_{i=1}^9\omega_i^2|y_i|^2,
\qquad \ell_i=2t\omega_i\ge0.
\tag{5}
$$

Zero frequencies mean continuous limits. More generally a positive gauge-invariant quadratic potential has a positive symmetric coefficient matrix on the nine spatial labels and the identity on the adjoint color space. Diagonalizing that matrix reduces it to (5). The kinetic term remains the original isotropic kinetic term. When the domain is Spin(9) invariant, rotating the seed along with the spatial diagonalization costs no volume and changes none of the constants below.

Define

$$
\begin{gathered}
c_i=\frac{\ell_i}{2t\sinh\ell_i},\qquad
\kappa_i=dc_i,\qquad
a_i=\frac{d\ell_i\coth\ell_i}{2t},\qquad
0<c_i\le\frac1{2t},\\
m_{\boldsymbol\ell}=\prod_{i=1}^9
\left(\frac{\kappa_i}{2\pi}\right)^{d/2},\qquad
w(y)=(\sqrt{\kappa_i}y_i)_{i=1}^9.
\end{gathered}
\tag{6}
$$

Let $R_l(w)v=\Pi_l(w^{\otimes l}\otimes v)$, where $\Pi_l$ is the actual invariant projection in the $l$th symmetric bosonic tensor power tensored with the complete fermion space. The [positive coherent diagonal](core-correlated-gauge-heat.md) extends directly to the separate scalar Mehler kernels:

$$
\begin{aligned}
A_{\boldsymbol\ell}(y)
&=m_{\boldsymbol\ell}e^{-\sum_i a_i|y_i|^2}
\sum_{l\ge0}\frac1{l!}R_l(w(y))^*R_l(w(y)),\\
\mathcal C_N(t,\boldsymbol\ell;\Omega_N)
&=m_{\boldsymbol\ell}\int_{\Omega_N}
e^{d\sum_i b_i|y_i|^2-2tdU(y)}
\sum_{l\ge0}\frac1{l!}
\left\|R_l(w(y))e^{-td\Phi(y)}\right\|_{\rm HS}^2\,dy,\\
b_i&=\frac{\ell_i^2-2\ell_i\coth\ell_i}{4t}.
\end{aligned}
\tag{7}
$$

This is the actual uncompressed Golden--Thompson right side, with the original physical gauge projection. In particular the true physical Dirichlet heat satisfies $\operatorname{Tr}e^{-tdD_I}\le\mathcal C_N$. The tensor weights in (7) are positive. No absolute value of a holonomy character or thermal Hölder split has been used.

## A uniform ground weight with unequal frequencies

At the equal-component center (3), put

$$
s_0=|w(\bar y)|^2
=\frac{dx^2}{9}\sum_i c_i
\le\frac{dx^2}{2t}.
\tag{8}
$$

After division by the ordinary product oscillator diagonal, the ground contribution is

$$
I_N(\boldsymbol\kappa)=
\int_G
\exp\left[-\frac12\sum_i\kappa_i
|\bar y_i-g\bar y_i|^2\right]\varphi_N(g)\,dg.
\tag{9}
$$

The stabilizer-packing proof in the displacement note needs only the nonnegative coefficient in (2), its common stabilizer, and a quadratic displacement bound near that stabilizer. All three remain valid here. If $g=hu$ with $h\in H$ and $\|u-I\|\le\delta<1/2$, the weighted displacement exponent is at most $2s_0\delta^2$, and $\varphi_N(g)\ge(1-4\delta^2)^{N^2}$. Consequently exactly the same finite constant $L_N$ from that note gives

$$
\boxed{
I_N(\boldsymbol\kappa)\ge
L_N(1+s_0/N^2)^{-3N^2/8}
\ge\underline\iota_N(t):=
L_N(1+x^2/(2t))^{-3N^2/8}.
}
\tag{10}
$$

Here $-N^{-2}\log L_N\to C_L\approx4.440285$. Thus the extensive seed penalty is bounded uniformly over all nine frequencies. No uniform lower bound on the smallest $c_i$ is needed.

## The full-volume transfer

Use the centrally symmetric body from the [coherent spatial theorem](core-coherent-spatial-phase-lower.md):

$$
K_N(\rho)=\left\{z:|z|\le\rho,\quad
\left\|\sum_i z_i^2\right\|^{1/2}
\le\frac{16\rho}{\sqrt N}\right\},
\qquad
\operatorname{Vol}K_N(\rho)\ge\tfrac12\operatorname{Vol}B_{9d}(\rho).
\tag{11}
$$

For $0<\rho<x/3$, write $r_-=x/3-\rho$, $r_+=x/3+\rho$, $R=x+\rho$ and $\delta_U=2x\rho+16\rho^2$. On $\bar y+K_N(\rho)$ the actual pointwise bounds are

$$
\begin{gathered}
r_-\le |y_i|\le r_+\quad(1\le i\le9),
\qquad |y|\le R,
\qquad
\left\|\sum_i y_i^2\right\|^{1/2}
\le\frac{x+16\rho}{\sqrt N},\\
U(y)\le U_+:=(\sqrt u+\delta_U)^2,\qquad
\sqrt{U(y)}\ge
\max\{0,\sqrt{du/N^2}-\delta_U\}.
\end{gathered}
\tag{12}
$$

The quartic estimates follow from the original commutator row and retain the actual center energy. In particular they are not a global bound based solely on the cap.

The polynomial transfer in the spatial theorem also applies to (7). Here are the changes needed for uniformity. Retain $l\le L$ and the one ground column in (7), and Taylor-expand the original matrix exponential to degree $M$. The resulting Hilbert-valued polynomial has degree $D=L+M$. Its uniform truncation error on $|y|\le R$ is at most

$$
\delta_{N,M}\le
\exp\left[\frac{dR^2}{4t}+tdV\right]
\frac{(tdV)^{M+1}}{(M+1)!},
\qquad V=4\sqrt2R,
\tag{13}
$$

because $|w(y)|^2\le dR^2/(2t)$. At the center the omitted coherent tail is bounded by a Poisson tail of mean $s_0$, multiplied by $e^{2tdG_N+s_0}$. Thus $L=d$ is admissible for all sufficiently large fixed $t$, uniformly in the frequencies: its Poisson rate is bounded below by

$$
\log\frac{2t}{x^2}-1+\frac{x^2}{2t},
\tag{14}
$$

which eventually exceeds the bounded extensive penalty in (10). Choose $M=\lceil e^2Vtd\rceil$. The logarithm of (13), divided by $d$, is at most $R^2/(4t)-(e^2-1)Vt+o_N(1)$, whereas the center norm has logarithmic rate at least $tG_N-O(1)$. The polynomial evaluation loss is

$$
\mathcal K(9d,D)=
\binom{9d/2+\lfloor D/2\rfloor}{\lfloor D/2\rfloor}^{\!2},
\qquad
\frac1d\log\mathcal K(9d,D)
=9\log t+O(1)+o_N(1).
\tag{15}
$$

The constant in $O(1)$ depends on the fixed seed and $\rho$, not on the frequencies. Thus the Taylor error is smaller than one quarter of the center norm divided by $\sqrt{\mathcal K}$ for all sufficiently large $t$ and then large $N$, uniformly in $\boldsymbol\ell$. Applying the center-value inequality on $K_N$ gives

$$
\int_{\bar y+K_N}
\sum_{l\ge0}\frac1{l!}
\left\|R_l(w(y))e^{-td\Phi(y)}\right\|_{\rm HS}^2dy
\ge
\frac{\operatorname{Vol}K_N}{8\mathcal K}
e^{2tdG_N+s_0}\underline\iota_N(t).
\tag{16}
$$

Every truncation and error bound is uniform as some frequencies tend to zero or infinity. There is no Fock-dimension factor: only one actual column was retained. The original matrix exponential, with its noncommuting dependence on $y$, was changed only for this controlled polynomial estimate.

## Optimization over all frequencies

The exact ball volume and (11) imply, uniformly in the frequencies,

$$
\frac1d\log\left[m_{\boldsymbol\ell}\operatorname{Vol}K_N\right]
\ge\frac12\sum_i\log c_i
+\frac92\log\frac{e\rho^2}{9}+o_N(1).
\tag{17}
$$

The residual $o_N(1)$ here is independent of the $c_i$: their logarithms are retained exactly. The elementary bounds $\log c_i\ge-\ell_i-\log(2t)$ and $\ell_i\coth\ell_i\le\ell_i+1$ now give

$$
\begin{aligned}
\frac12\sum_i\log c_i+\sum_i b_i|y_i|^2
&\ge-\frac92\log(2t)
+\sum_{i=1}^9\left[
\frac{r_-^2\ell_i^2}{4t}
-\left(\frac12+\frac{r_+^2}{2t}\right)\ell_i
-\frac{r_+^2}{2t}\right],\\
\inf_{\boldsymbol\ell\ge0}
\sum_{i=1}^9\left[
\frac{r_-^2\ell_i^2}{4t}
-\left(\frac12+\frac{r_+^2}{2t}\right)\ell_i
-\frac{r_+^2}{2t}\right]
&=-\frac{9t}{r_-^2}
\left(\frac12+\frac{r_+^2}{2t}\right)^2
-\frac{9r_+^2}{2t}.
\end{aligned}
\tag{18}
$$

Combine (7), (10), (12), (15)--(18), and discard the nonnegative $s_0$. If the domain contains the stated neighborhood, this proves the uniform large-time bound

$$
\boxed{
\liminf_{\substack{N\to\infty\\N\ {\rm even}}}
\inf_{\boldsymbol\ell\ge0}
\frac1d\log\mathcal C_N(t,\boldsymbol\ell;\Omega_N)
\ge
\left[8x-2U_+-\frac{81}{4(x-3\rho)^2}\right]t
-\frac{27}{2}\log t-C.
}
\tag{19}
$$

Here $t\ge t_0$, and $C,t_0$ depend only on the fixed seed and $\rho$. For a general positive spatial coefficient matrix, require $\Omega_N$ to contain every Spin(9) rotation of the neighborhood; then (19) holds with the infimum over those matrices as well. This contains arbitrary rank-dependent harmonic parameters inside the rank limit. It does not exchange the rank and large-time limits.

At vanishing neighborhood width, the sufficient seed condition is

$$
8x-2u>\frac{81}{4x^2}.
\tag{20}
$$

For the balanced specialization it fails, since multiplying its margin by $x^2$ gives $-(x^3-4)^2-17/4$. For unbalanced amplitudes there is no such restriction on $u$. This identifies precisely why the balanced seed did not settle the oscillator optimization in the preceding spatial note.

## An explicit neighborhood inside the radius-two core

Choose

$$
x=\frac{31}{16},\qquad
u=\frac{25}{8},\qquad
\rho=\frac1{64},\qquad
a^2,b^2=\frac{x^2\pm\sqrt{x^4-2u}}2.
\tag{21}
$$

These amplitudes are positive and give exactly $2a^2b^2=u$. The full neighborhood and its spin and gauge saturation obey

$$
\frac{123}{64}\le |y|\le\frac{125}{64}<2,
\qquad
\left\|\sum_i y_i^2\right\|^{1/2}
\le\frac{35}{16\sqrt N},
\qquad
\delta_U=\frac{33}{512}.
\tag{22}
$$

The coefficient in (19) is the explicit positive number

$$
\boxed{
\gamma_*=\frac{31}{2}
-2\left(\frac5{2\sqrt2}+\frac{33}{512}\right)^2
-\frac{81\cdot1024}{121^2}
>3.12.
}
\tag{23}
$$

For even $N\ge16$, the same neighborhood also satisfies

$$
\begin{aligned}
2|y|^2U(y)
&\ge
2\left(\frac{123}{64}\right)^2
\left(\sqrt{\frac{255}{256}\frac{25}{8}}
-\frac{33}{512}\right)^2\\
&>\frac{81}{4}+1+\frac4{324}
\ge\frac{81}{4}+\frac c2+\frac{c^2}{324}
\qquad(0\le c\le2).
\end{aligned}
\tag{24}
$$

The strict numerical comparisons in (23)--(24) can be verified by squaring rational positive bounds for the displayed square roots. Thus the [scalar color--potential obstruction](core-joint-color-potential-observation.md) alone does not remove this patch at such lower color parameters. This is not a statement about its actual fermion color support or source occupation.

In particular, on any bounded invariant domain containing the spin and gauge saturation of this neighborhood,

$$
\liminf_{t\to\infty}\frac1t
\liminf_{\substack{N\to\infty\\N\ {\rm even}}}
\inf_{K\ {\rm harmonic,\ gauge\ invariant}}
\frac1d\log\mathcal C_N(t,K;\Omega_N)
\ge\gamma_*>0.
\tag{25}
$$

The estimate concerns a positive-volume part of the actual comparison, not a zero-volume Pauli orbit or an independently averaged scalar surrogate. Every Gaussian normalization, quartic term, fermion ground slope, gauge-overlap penalty and spatial transfer cost has been retained.

## Remaining interface

The companion [compressed polynomial theorem](core-compressed-pauli-polynomial.md) now supplies an actual two-sided color-window floor for isotropic harmonic references on a smaller explicit patch. It uses a different positive polynomial inequality; the anisotropic compressed coefficient budget remains open.

The full-inertia and direct Ward bounds of batch 94 are valid upper bounds on the same uncompressed gauge factor. On the domains above, no refinement of that factor can make the exact uncompressed majorant exponentially small at large fixed native time. A true heat estimate may still exploit chronological cancellations, and the retained color compression has a different matrix exponential. The low-color singlet part of the ground seed can matter when the harmonic frequencies grow; its removal cannot be justified from a small ordinary norm loss when the known diagonal weight is already exponentially small in $d$.

Accordingly the next useful interface is the actual compressed phase or full chronological heat, together with the actual source row. Domain avoidance would also need a proved source estimate. The present result establishes none of those premises and changes neither the canonical operator nor the increasing-rank positive point-spectrum target.

## Provenance

The entry and original problem were read in full for this batch. Accepted own-unit inputs are the complete Pauli one-particle spectrum and nonnegative ground overlap, finite stabilizer-packing constant, positive physical coherent diagonal, capped star-body volume and quartic perturbation estimate, and Hilbert-valued polynomial center-value inequality. The unbalanced seed choice, equal-component rotation, unequal-frequency transfer, uniform frequency optimization and explicit interior patch are derived here. The Markdown style skill remains applied. No external source, other research unit, forum or AGENTS2.md was used, and no independent audit of unchanged proofs is claimed.
