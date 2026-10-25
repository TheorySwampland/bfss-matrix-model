# Opposite-band commutator in the physical heat kernel

Batch-99 update: the [fiber heat-volume theorem](core-irreducible-fiber-heat-volume.md) retains the exact linear-force projection and proves that extensive endpoint suppression survives removal of all gauge tangents. A full four-unitary parameter cover pays the fixed capped neighborhood of the good irreducible Haar family: its contribution to the original full-domain majorant is at most $e^{-(5.22-o(1))d}$. The ambient complement remains unevaluated.

## Result and scope

The original-time two-slice Gaussian overlap gives an evaluated extensive heat gain without the exponentially small derivative of the covariance at the edge of the matrix cap. A finite-endpoint commutator bound converts the exact overlap metric into a quadratic form in the second spatial endpoint. The resulting anisotropic Gaussian integral is explicit and retains the physical gauge displacement.

The sharp adjoint Clifford force gap already proved in this unit makes that quadratic form extensive. A new fourth-moment estimate evaluates its thermal coefficient using the actual spatial radius, matrix cap and quartic potential. At $t=2$, radius $2$ and matrix cap $2$, the resulting guaranteed deficit is at least $0.0149718676d$. This is a pointwise coefficient in an upper bound for the remaining weighted spatial integral; it is not an evaluation of that integral or a strict capacity theorem.

The scalar potential, total physical time, kinetic normalization and final spatial domain are unchanged. A proper constant color compression enters through true-form restriction before the full Gaussian calculation. The new finite-endpoint conversion and convolution await independent review. The accepted force gap and batch-97 affinity identity are cited as inputs rather than counted again as new results.

## The original positive endpoint integral

Use a bounded gauge-invariant open domain $\Omega\subset\mathbb R^{9d}$ satisfying the native matrix cap, with

$$
\begin{gathered}
d=N^2-1,\qquad n=9d,\qquad h=d^{-1},\qquad t>0,\qquad \beta=td,\\
\sum_i y_i^2\preceq\frac{M^2}{N}I\quad(y\in\Omega),\qquad
c=t\sqrt{d/N},\qquad
\mathsf A_y=\sum_i\gamma_i\otimes\operatorname{ad}_{y_i},\\
L=\frac{6M}{\sqrt N},\qquad \|\mathsf A_y\|\le L.
\end{gathered}
\tag{1}
$$

The norm bound is the same row-operator estimate used in [the original-time overlap note](core-chronological-gaussian-overlap.md#original-time-yukawa-metric). The domain itself need not be convex; all retained block-tube exclusions may remain in place.

Let $P$ be a constant orthogonal fermion color projection commuting with gauge, and write

$$
\begin{gathered}
Z_{\Omega,P}(t)
=\operatorname{Tr}_{\rm phys}
e^{-t(-h^2\Delta_\Omega^D+2U+2\Phi_P)/h},\qquad
\Phi_P=P\Phi P\big|_{P\mathcal F_N},\\
\rho_y=\frac{e^{-2td\Phi(y)}}{Z_F(y,td)},\qquad
w(y)=e^{-tdU(y)}\sqrt{Z_F(y,td)},\\
\mathcal A(x,z)=\operatorname{Tr}\sqrt{\rho_x}\sqrt{\rho_z},\qquad
J(x,y)=\int_{SU(N)}k_{t/2}^D(x,gy)\sqrt{\mathcal A(x,gy)}\,dg.
\end{gathered}
\tag{2}
$$

Haar measure is normalized, and $k_s^D$ is the scalar kernel of $e^{hs\Delta_\Omega^D}$. True-form restriction and the actual two-slice positive formula give

$$
Z_{\Omega,P}(t)
\le Z_{\Omega,I}(t)
\le Z_{2,\Omega,I}(t)
\le\int_{\Omega^2}w(x)w(y)J(x,y)^2\,dx\,dy.
\tag{3}
$$

These are precisely the [full physical endpoint inequalities](core-chronological-gaussian-overlap.md#the-actual-two-slice-interface). There is no Gaussian assertion for $e^{-s\Phi_P}$ and no comparison between proper and full two-slice certificates.

The kernel $J$ is symmetric by gauge covariance, symmetry of the scalar killed kernel and symmetry of the affinity. Consequently, applying the scalar arithmetic--geometric mean inequality to the actual weighted integral in (3) proves

$$
\boxed{
Z_{\Omega,P}(t)
\le\int_\Omega w(x)^2\int_\Omega J(x,y)^2\,dy\,dx.
}
\tag{4}
$$

All subsequent Gaussian integrations occur after this explicit potential symmetrization. No variance under the original potential-weighted endpoint law is replaced by a free variance.

## A finite-endpoint commutator witness

Use the full original-time orthogonal thermal matrix and its exact overlap metric:

$$
\begin{gathered}
Q_x=\operatorname{sech}(c\mathsf A_x)-i\tanh(c\mathsf A_x),\qquad
Q_x^*Q_x=I_{16d},\\
\mathscr W(x,z)=\|Q_x-Q_z\|_{\rm HS}^2,\qquad
\sqrt{\mathcal A(x,z)}\le e^{-\mathscr W(x,z)/32}.
\end{gathered}
\tag{5}
$$

In the real Majorana basis, $Q_x$ is real orthogonal; the displayed complex notation is convenient for spectral calculus. The [exact noncommuting affinity determinant](core-chronological-gaussian-overlap.md#exact-noncommuting-gaussian-affinity) is the input to the last inequality.

For fixed $x$, define a real linear map on the configuration space and its positive Gram matrix by

$$
C_xz=[Q_x,\mathsf A_z],\qquad
G_x=C_x^*C_x,\qquad
\langle z,G_xz\rangle=\|[Q_x,\mathsf A_z]\|_{\rm HS}^2.
\tag{6}
$$

The adjoint in (6) uses the real configuration metric and the real part of the complex Hilbert--Schmidt inner product. Since $Q_z$ commutes with $\mathsf A_z$,

$$
\|[Q_x,\mathsf A_z]\|_{\rm HS}
=\|[Q_x-Q_z,\mathsf A_z]\|_{\rm HS}
\le2L\|Q_x-Q_z\|_{\rm HS},
\qquad x,z\in\Omega.
\tag{7}
$$

Thus, with a coefficient independent of the thermal derivative at the cap,

$$
\boxed{
\sqrt{\mathcal A(x,z)}
\le e^{-\eta\langle z,G_xz\rangle},\qquad
\eta=\frac1{128L^2}=\frac{N}{4608M^2},\qquad
G_xx=0.
}
\tag{8}
$$

This is a finite-endpoint inequality, not a tangent approximation. The zero direction $x$ is required because the commutator vanishes at identical endpoints.

The opposite-band content is explicit. If $\mathsf A_xu_a=\nu_au_a$, then

$$
\begin{aligned}
\langle z,G_xz\rangle
&=\sum_{a,b}
\frac{4\sinh^2[c(\nu_a-\nu_b)/2]}
{\cosh(c\nu_a)\cosh(c\nu_b)}
|\langle u_a,\mathsf A_zu_b\rangle|^2\\
&\ge4\tanh^2(c\nu_0)
\left(\|P_x^{\ge\nu_0}\mathsf A_zP_x^{\le-\nu_0}\|_{\rm HS}^2
+\|P_x^{\le-\nu_0}\mathsf A_zP_x^{\ge\nu_0}\|_{\rm HS}^2\right)
\end{aligned}
\tag{9}
$$

for every $\nu_0>0$. The coefficient on these opposite bands tends to four at low temperature. Unlike an overlap of the spectral projections of two endpoints, the expression in (6) is a quadratic form in $z$, so it can be integrated directly after (4).

## The anisotropic physical convolution

Put

$$
\begin{gathered}
k_s(v)=(4\pi hs)^{-n/2}e^{-|v|^2/(4hs)},\qquad
S_x=I_n+2ht\eta G_x,\\
f_x(v)=k_{t/2}(v)e^{-\eta\langle v,G_xv\rangle},\qquad
F_x(y)=\int_{SU(N)}f_x(x-gy)\,dg.
\end{gathered}
\tag{10}
$$

Scalar killed-kernel domination, (8) and $G_xx=0$ give $J(x,y)\le F_x(y)$ on $\Omega^2$. Hence

$$
Z_{\Omega,P}(t)
\le\int_\Omega w(x)^2\int_{\mathbb R^n}F_x(y)^2\,dy\,dx.
\tag{11}
$$

Only the nonnegative intermediate integral has been extended to full configuration space. The finite-endpoint estimate was used where both actual endpoints are in $\Omega$; its quadratic majorant is then a defined nonnegative function on all of $\mathbb R^n$.

Let $R_g$ denote the orthogonal gauge action on configuration space. Gauge covariance gives

$$
G_{gx}=R_gG_xR_g^*,\qquad S_{gx}=R_gS_xR_g^*.
\tag{12}
$$

Expanding the same two-gauge square in (11), making one orthogonal change of the intermediate variable and using Haar invariance yields an overlap of two Gaussians centered at $x$ and $gx$. Completing the square evaluates it exactly:

$$
\boxed{
\begin{aligned}
\int_{\mathbb R^n}F_x(y)^2\,dy
={}&k_t(0)\int_{SU(N)}
\det\!\left(\frac{S_x+S_{gx}}2\right)^{-1/2}\\
&\quad\times
\exp\!\left[-\frac1{2ht}
\left\langle x-gx,
(S_x^{-1}+S_{gx}^{-1})^{-1}(x-gx)
\right\rangle\right]dg.
\end{aligned}
}
\tag{13}
$$

For example, before removing the common scalar precision, the two precision matrices are $A_x=(2ht)^{-1}S_x$ and $A_{gx}$. Their Gaussian product has normalization $\pi^{n/2}\det(A_x+A_{gx})^{-1/2}$ and displacement form $(A_x^{-1}+A_{gx}^{-1})^{-1}$. This gives all constants in (13), including the original $k_t(0)$.

Since $S_x\succeq I$ and $S_{gx}$ is orthogonally conjugate to it, log-determinant concavity and order inversion give

$$
\det\!\left(\frac{S_x+S_{gx}}2\right)\ge\det S_x,
\qquad
(S_x^{-1}+S_{gx}^{-1})^{-1}\succeq\frac12I.
\tag{14}
$$

Therefore the simpler physical heat bound is

$$
\boxed{
Z_{\Omega,P}(t)
\le k_t(0)\int_\Omega
e^{-2tdU(x)}Z_F(x,td)
\det(I_n+2ht\eta G_x)^{-1/2}
\int_{SU(N)}e^{-|x-gx|^2/(4ht)}\,dg\,dx.
}
\tag{15}
$$

The determinant and gauge displacement in (15) arise from the same physical kernel square. No independent static fermionic character has been multiplied into the estimate. Formula (13) retains more orientation information than its simpler consequence (15).

## Extensive rank from the accepted force gap

Choose trace-orthonormal Hermitian color generators $t_a$ and write $T_{ia}=\gamma_i\otimes\operatorname{ad}_{t_a}$. The accepted [sharp adjoint Clifford force theorem](core-sharp-force-casimir.md#result-and-spin-reduction) proves, on all complex $16d\times16d$ matrices,

$$
\sum_{i,a}\|[T_{ia},Z]\|_{\rm HS}^2
\ge16N\left\|Z-\frac{\operatorname{Tr}Z}{16d}I\right\|_{\rm HS}^2.
\tag{16}
$$

Its [elementary color Casimir proof](core-sharp-force-casimir.md#color-casimir-bound-at-every-rank) gives $2N\le C\le4N+4$ on nonscalar color components and combines this with the five spin-channel values $9,-7,5,-3,1$. No representation classification is imported here. In particular, the already established $50N$ eigenvalue of the linear field is not assigned to the nonlinear thermal matrix $Q_x$.

Define the scalar thermal coefficient

$$
\xi(x)=1-
\left[\frac1{16d}\operatorname{Tr}\operatorname{sech}(c\mathsf A_x)\right]^2,
\qquad 0\le\xi(x)\le1.
\tag{17}
$$

Because $Q_x$ is unitary and $\operatorname{Tr}\tanh(c\mathsf A_x)=0$, its squared distance from the scalar matrix is $16d\xi(x)$. Apply (16) to $Q_x$ and use the exact symbol norm $\|\mathsf A_z\|_{\rm HS}^2=32N|z|^2$. This gives

$$
\boxed{
0\preceq G_x\preceq128NI_n,\qquad
\operatorname{Tr}G_x\ge256Nd\,\xi(x),\qquad
\operatorname{rank}G_x\ge2d\,\xi(x).
}
\tag{18}
$$

The upper bound uses $\|[Q_x,\mathsf A_z]\|_{\rm HS}\le2\|\mathsf A_z\|_{\rm HS}$. The rank statement allows the necessary radial zero direction and any other exact kernel.

For $0\le g\le128N$, concavity implies $\log(1+\alpha g)\ge[g/(128N)]\log(1+128N\alpha)$. Apply this to the spectrum of $G_x$ with $\alpha=2ht\eta$. Equations (1), (8) and (18) yield

$$
\boxed{
\det(I_n+2ht\eta G_x)^{-1/2}
\le
\exp\!\left[-d\,\xi(x)
\log\left(1+\frac{tN^2}{18dM^2}\right)\right].
}
\tag{19}
$$

Thus an extensive gain is available whenever the original-time thermal orthogonal matrix has an extensive nonscalar part. No minimum derivative of $\tanh$ enters.

## A moment evaluation using the actual quartic potential

At a fixed configuration, distinguish the spatial matrices

$$
Q_{\rm sp}=\sum_i x_i^2,\qquad
A_{\rm sp}=\sum_i|x_i\rangle\langle x_i|,\qquad
r^2=\operatorname{Tr}Q_{\rm sp}=\operatorname{Tr}A_{\rm sp},
\qquad \Lambda_x=\sum_i\operatorname{ad}_{x_i}^2.
\tag{20}
$$

The exact second and fourth moments of the actual linear symbol are

$$
\begin{gathered}
\operatorname{Tr}_{16d}\mathsf A_x^2=32Nr^2,\\
\boxed{
\operatorname{Tr}_{16d}\mathsf A_x^4
=16\left[
2N\operatorname{Tr}Q_{\rm sp}^2
+2r^4+4\operatorname{Tr}A_{\rm sp}^2
+\frac{4N^2}{d}U(x)
\right].
}
\end{gathered}
\tag{21}
$$

For a direct derivation, square $\mathsf A_x$ as $I_{16}\otimes\Lambda_x+C_x^{\rm curv}$, where $C_x^{\rm curv}=\sum_{i<j}\gamma_i\gamma_j\otimes[\operatorname{ad}_{x_i},\operatorname{ad}_{x_j}]$. The mixed spin trace is zero and Clifford orthogonality gives

$$
\begin{aligned}
\operatorname{Tr}(C_x^{\rm curv})^2
&=16\sum_{i<j}\|[\operatorname{ad}_{x_i},\operatorname{ad}_{x_j}]\|_{\rm HS}^2
=\frac{64N^2}{d}U(x),\\
\operatorname{Tr}\Lambda_x^2
&=2N\operatorname{Tr}Q_{\rm sp}^2+2r^4+4\operatorname{Tr}A_{\rm sp}^2.
\end{aligned}
\tag{22}
$$

For the second identity, compute on the full matrix space, where the scalar direction is annihilated. If $L_a$ and $R_a$ are left and right multiplication, then $\Lambda=L_{Q_{\rm sp}}+R_{Q_{\rm sp}}-2\sum_iL_{x_i}R_{x_i}$. Expanding its square and using $\operatorname{Tr}(L_aR_b)=\operatorname{Tr}(a)\operatorname{Tr}(b)$ proves the formula; all mixed terms with one $x_i$ trace vanish. The first line uses the original normalization $U=d\sum_{i<j}\|[x_i,x_j]\|_{\rm HS}^2/(2N)$. Thus the quartic potential in (21) is exactly the one in (15).

Normalize these moments by

$$
\begin{gathered}
\mu_1=\frac1{16d}\operatorname{Tr}(c^2\mathsf A_x^2)=2t^2r^2,\\
\mu_2=\frac1{16d}\operatorname{Tr}(c^4\mathsf A_x^4)
=\frac{t^4d}{N^2}
\left[2N\operatorname{Tr}Q_{\rm sp}^2+2r^4+4\operatorname{Tr}A_{\rm sp}^2
+\frac{4N^2}{d}U(x)\right],\\
p(x)=\frac{\mu_1^2}{2\mu_1+\mu_2},\qquad p(0)=0.
\end{gathered}
\tag{23}
$$

Let $\mathbb E$ denote the normalized empirical average of the $16d$ eigenvalues $s$ of $c^2\mathsf A_x^2$. Since $\cosh\sqrt s\ge1+s/2$ and Cauchy--Schwarz gives $\mathbb E[s/(2+s)]\ge(\mathbb Es)^2/\mathbb E[s(2+s)]$, one obtains

$$
\frac1{16d}\operatorname{Tr}\operatorname{sech}(c\mathsf A_x)
\le1-\mathbb E\frac{s}{2+s}
\le1-p(x),\qquad
\boxed{\xi(x)\ge2p(x)-p(x)^2.}
\tag{24}
$$

Here $0\le p\le1$. This uses the actual fourth moment; high quartic energy weakens this particular thermal coefficient but remains fully penalized by the original factor $e^{-2tdU}$ in the heat integral.

Combining (15), (19) and (24) gives the explicit moment-evaluated phase bound

$$
\boxed{
\begin{aligned}
Z_{\Omega,P}(t)\le{}&k_t(0)\int_\Omega e^{-2tdU(x)}Z_F(x,td)\\
&\times\exp\!\left[-d\bigl(2p(x)-p(x)^2\bigr)
\log\left(1+\frac{tN^2}{18dM^2}\right)\right]
\int_{SU(N)}e^{-|x-gx|^2/(4ht)}\,dg\,dx.
\end{aligned}
}
\tag{25}
$$

The full determinant in (15), or the orientation integral in (13), may be strictly stronger than this scalar consequence.

## An evaluated coefficient at radius and cap two

The cap alone gives

$$
\begin{gathered}
\operatorname{Tr}Q_{\rm sp}^2\le\frac{M^2r^2}{N},\qquad
\operatorname{Tr}A_{\rm sp}^2\le r^4,\qquad
U(x)\le\frac{dM^2r^2}{N^2},\qquad r\le M,\\
\mu_2\le\frac{6t^4d}{N^2}r^2(M^2+r^2),\qquad
p(x)\ge p_{\rm cap}(r):=
\frac{2t^2r^2}{2+3t^2(d/N^2)(M^2+r^2)}.
\end{gathered}
\tag{26}
$$

The quartic estimate follows from $\sum_{i<j}\|[x_i,x_j]\|_{\rm HS}^2\le2\operatorname{Tr}Q_{\rm sp}^2$. This can be checked by writing the left side as $\operatorname{Tr}Q_{\rm sp}^2-\sum_{ij}\operatorname{Tr}(x_ix_jx_ix_j)$ and applying Hilbert--Schmidt Cauchy--Schwarz termwise to the second sum.

At the actual radius point $t=2$, $M=2$, $r=2$, use $d/N^2\le1$. Then, uniformly for $N\ge2$,

$$
\begin{gathered}
\mu_1=32,\qquad \mu_2\le3072,\qquad
p(x)\ge\frac{16}{49},\qquad
\xi(x)\ge\frac{1312}{2401},\\
\boxed{
d\,\xi(x)\log\left(1+\frac{tN^2}{18dM^2}\right)
\ge d\,\frac{1312}{2401}\log\frac{37}{36}
=0.0149718676113\ldots\,d.
}
\end{gathered}
\tag{27}
$$

The defining rational-logarithmic expression, rather than its decimal rounding, is the bound. For radii below two, (26) supplies the corresponding coefficient. A lower radius bound on a particular retained domain may be inserted only when separately established. Equation (27) is not a uniform assertion that every point in the radius-two ball has that deficit: the coefficient vanishes at the origin.

At this target time, the earlier uniform derivative bound contains $\operatorname{sech}^2(24)$ in the large-rank limit. Equations (19) and (27) instead retain finite opposite-band variation through the commutator and the accepted force gap. The new coefficient is still modest relative to the unresolved complete spatial phase.

## Remaining interface

The new estimate reaches the actual proper-color true heat trace by form restriction and evaluates a genuine chronological endpoint penalty. Its final integrand still contains $e^{-2tdU}Z_F$, the original physical gauge displacement and the actual retained domain. A proof that this entire integral satisfies the required strict core threshold remains missing.

The full spectrum of $G_x$, its correlation with the quartic potential, and the stronger gauge-dependent Gaussian overlap in (13) remain possible improvements. Finer time subdivision by itself does not justify treating a chronological product as a commuting density, and no independent static fermion character is appended to the determinant here.

## Provenance

The unit entry was read in full for batch 98. The actual endpoint formula and full-time Gaussian metric are the accepted batch-97 inputs. The sharp $16N$ force gap, including its elementary Casimir proof and the distinct $50N$ linear-field identity, is the accepted batch-83 result linked above. The new argument is the finite-endpoint commutator conversion, anisotropic two-gauge Gaussian integral, original-time determinant factor and moment-evaluated coefficient. Focused helpers developed the channel and convolution checks and examined subdivision separately. The Markdown style skill remains applied. Work is confined to the research unit and temporary files; no shared metadata, other research unit, AGENTS2.md, forum or commit is involved.
