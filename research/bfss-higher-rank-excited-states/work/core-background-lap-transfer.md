# Core background LAP transfer

Date: 2026-10-14. Batch: 039. Status: the fixed-sector reference construction transfers to the exact background obtained by removing one retained core vector. On a compact positive energy interval, its scalar self-energy has a continuous boundary value after subtraction of finitely many positive atomic poles. This removes a possible regularity obstruction to a scalar conservative crossing argument. It supplies no quantitative inverse bound, radiation lower bound, or positive BFSS eigenvalue. The deduction awaits independent review.

The unit [ENTRY.md](../ENTRY.md) was read in full. The inputs are the fixed chart, weighted reference inverse, and radiation-free expansion in [threshold conormal response](threshold-conormal-response.md), together with the form-defined background self-energy in [core Fano reduction](core-fano-reduction.md). The assertion is restricted to the admitted finite ordinary SU(3) reducing sums of those constructions.

## Constrained background

Fix a compact interval $I\Subset(0,\infty)$ inside the fixed chart furnished by the reference construction. Its retained interior window $Z_{\mathrm{ref}}$ contains every interior Dirichlet eigenvalue in a slightly larger interval. Its finite coordinate space and reference operator are

$$
\mathscr V=\mathscr B_{\mathrm{fin}}\oplus Z_{\mathrm{ref}},
\qquad
\mathcal Ju=(P_L\operatorname{tr}_\Sigma u,P_{Z_{\mathrm{ref}}}u_{\mathrm{int}}),
\qquad
R_0(z)=(H_0-z)^{-1}.
\tag{1}
$$

The exterior, the high-boundary inverse, and $R_0(z)$ have continuous incoming and outgoing boundary values throughout $I$, including its finitely many internal channel thresholds. The complete construction acts on weighted form-dual sources; in particular it gives the stated $L^2_s\to L^2_{-s}$ bound for $1<s<5/4$.

Let $a\in Z_{\mathrm{ref}}$ be normalized, and write $\widetilde a$ for its extension by zero to the full physical form domain. Define $H_b$ by restricting the physical closed form to

$$
\mathscr D_b=D(q_H)\cap\widetilde a^\perp
\quad\text{in}\quad
\mathscr H_b=\widetilde a^\perp.
\tag{2}
$$

The fixed coordinate space for this background is

$$
\mathscr V_b=\mathscr B_{\mathrm{fin}}\oplus(Z_{\mathrm{ref}}\cap a^\perp).
\tag{3}
$$

Let $\iota_b:\mathscr V_b\hookrightarrow\mathscr V$ be the inclusion. The exact background matching matrix is the principal compression

$$
M_b(z)=\iota_b^*M(z)\iota_b.
\tag{4}
$$

Indeed, a physical vector is orthogonal to $\widetilde a$ exactly when its retained interior coordinate is orthogonal to $a$. All reference tests have zero full retained coordinate, so they already obey this constraint. Consequently the reference operator, exterior inverse, and high-boundary elimination remain the same. Only the finite matching equation is compressed. The reconstruction is $\Psi_z\iota_b$.

On the real axis the optical identity gives

$$
M_b(e)=A_b(e)-iT_b(e)^*T_b(e),
\qquad
\ker M_b(e)=\ker M_b(e)^*.
\tag{5}
$$

A vector in this kernel reconstructs an eigenfunction of $H_b$. Its global distributional equation may have a compact interior Lagrange-multiplier source parallel to $\widetilde a$; this source pairs to zero with every constrained form test. Its exterior equation is homogeneous. Therefore the same zero-radiation bootstrap gives $L^2_q$ decay for every $q<5/2$.

## Pole isolation

Fix $p\in I$ with $K=\ker M_b(p)\ne0$, and put

$$
\psi_x=\Psi_p^+\iota_bx,
\qquad
\mathcal G(x,y)=\langle\psi_x,\psi_y\rangle,
\qquad x,y\in K.
\tag{6}
$$

The reconstruction is injective, so $\mathcal G>0$. Set $t=z-p$. The constrained form equation gives exactly the same source identity as for the full matching kernel:

$$
\Psi_z\iota_bx
=\psi_x+tR_0(z)P_0\psi_x.
\tag{7}
$$

The additional source parallel to $\widetilde a$ disappears against the reference tests. For $x\in K$ and $y\in\mathscr V_b$, testing the constrained equation gives

$$
\begin{aligned}
\langle y,M_b(z)x\rangle
&=-t\langle\Psi_{\bar z}\iota_by,\psi_x\rangle,\\
\langle x,M_b(z)y\rangle
&=-t\langle\psi_x,\Psi_z\iota_by\rangle.
\end{aligned}
\tag{8}
$$

These pairings are continuous up to the appropriate real boundary: the kernel field belongs to $L^2_s$, and the finite-coordinate Poisson maps are continuous into $L^2_{-s}$. Thus both off-diagonal blocks divided by $t$ have continuous limits. This conclusion does not require differentiability of arbitrary radiating columns.

On $K$ itself,

$$
P_KM_b(z)P_K
=-t\mathcal G-t^2W^*R_0(z)W,
\qquad
Wx=P_0\psi_x.
\tag{9}
$$

The quadratic coefficient is continuous by the weighted reference estimate. In the splitting $K\oplus K^\perp$, write the remaining blocks as

$$
M_b(z)=
\begin{pmatrix}
-t\mathcal G+t^2B(z)&tC(z)\\
tD(z)&E(z)
\end{pmatrix},
\tag{10}
$$

where every displayed coefficient is continuous near $p$, and $E(p)$ is invertible by (5). The kernel Schur complement is consequently

$$
S_K(z)=-t\mathcal G+t^2L(z),
\qquad
L=B-CE^{-1}D,
\tag{11}
$$

with continuous $L$. It follows that $p$ is an isolated real zero of $M_b$, including when it is a channel threshold. Moreover,

$$
M_b(z)^{-1}
=-\frac{P_K\mathcal G^{-1}P_K}{z-p}+N_p(z),
\tag{12}
$$

where $N_p$ has a continuous outgoing boundary value near $p$. For example, the continuous remainder of the kernel inverse follows directly from

$$
[-t\mathcal G+t^2L]^{-1}
+\frac{\mathcal G^{-1}}t
=-(\mathcal G-tL)^{-1}L\mathcal G^{-1}.
\tag{13}
$$

The other inverse blocks are continuous by (10). Since the zero set of the continuous finite matrix $M_b(e)$ is closed, local isolation implies that it is finite on every compact subinterval of the chart. No lower bound on the spacing or on the complementary inverse is asserted.

## Scalar self-energy

Let $V$ be the off-diagonal form coupling of the core vector $\widetilde a$ to $\mathscr D_b$. It is a compactly supported form-dual source, including its complete conormal distribution. It is not replaced by an $L^2$ source. The same regular interior, exterior, and high-boundary source construction used for (1) applies to $V$ and to its pairings with reconstructed fields.

The exact scalar self-energy is

$$
\Sigma(z)=\langle V,(H_b-z)^{-1}V\rangle
=\int_{[0,\infty)}\frac{t+1}{t-z}\,d\Omega(t),
\qquad \Omega\ge0.
\tag{14}
$$

Finite matching reconstruction together with (7) and (12) gives the background resolvent's spectral pole plus a continuous weighted form remainder near each $p$. The quotient in (7) is continuous, so subtracting the physical pole does not leave an unaccounted singularity from its Poisson factors. Pairing with $V$ therefore yields, throughout a compact interval $I$,

$$
\boxed{
\Sigma(e+i0)
=\sigma(e)+\sum_{j=1}^N\frac{c_j}{p_j-e},
\qquad
\sigma\in C(I;\mathbb C),
\qquad c_j\ge0.
}
\tag{15}
$$

The coefficient is the spectral residue

$$
c_j=\|P_{\{p_j\}}(H_b)V\|^2
=(p_j+1)\Omega(\{p_j\}),
\tag{16}
$$

where the first expression means the finite sum of squared form pairings with an orthonormal basis of the background eigenspace. A background atom with $c_j=0$ is removable in this scalar self-energy. Such an atom can still prevent division through the full background matching matrix.

Formula (15) excludes singular-continuous coupling measure on $I$: after its finite atoms are removed, Stieltjes inversion gives a continuous local density. This is a consequence of the actual reference construction and the constrained kernel expansion, not a consequence of small total mass alone. The formula supplies continuity but no uniform bound for $\sigma$ or its modulus of continuity as the semiclassical parameter varies.

## Scalar crossing through an atom

Put

$$
f(e)=\lambda-e-\operatorname{Re}\Sigma(e+i0).
\tag{17}
$$

At every visible atom $c_j>0$, (15) gives

$$
\lim_{e\uparrow p_j}f(e)=-\infty,
\qquad
\lim_{e\downarrow p_j}f(e)=+\infty.
\tag{18}
$$

Suppose there is a regular point $e_L$ with $f(e_L)>0$ and a regular point $e_R>e_L$ with $f(e_R)<0$. If there is no visible pole between them, continuity gives a zero. Otherwise use the first visible pole to the right of $e_L$: its left-hand limit is negative, so continuity already gives a zero before that pole. No estimate of the distance to a background eigenvalue is needed.

When obtaining the two signs from a principal-value average, an interior atomic pole should be treated first. It itself supplies both signs on its two sides. If an averaging interval contains no interior pole, a semicircle weight makes a possible endpoint pole integrable, and its Abel limit is an ordinary signed integral. This avoids inferring a pointwise sign directly from a principal-value integral across a pole.

A zero of (17) is only a scalar conservative zero. Nonzero on-shell imaginary part prevents a real outgoing kernel, and neither (15) nor the crossing argument determines that imaginary part.

There is one distinction between scalar continuation and invertibility of the entire background. If the crossing falls at an invisible background atom $p_j$ with $c_j=0$, the scalar function is regular there but the full background inverse is not. In this case (16) says that $V$ annihilates the background eigenspace. Each of its eigenvectors consequently satisfies the full, unconstrained physical equation: the only missing core test also has zero residual. Thus the conclusion on the full background invertibility domain is a dichotomy: either there is a scalar conservative zero at a regular background energy, or an invisible background atom already supplies a full eigenstate in the interval. No actual occurrence of the latter alternative is asserted here.
