# Exact Gibbs midpoint Gram identity

**Batch 84 update.** The [exact operator innovation theorem](core-thermal-gibbs-innovation.md) identifies this conditional variance with an actual Gibbs Dirichlet integral and proves a force-variance floor for the Gaussian prefix density; the conditional mean-kernel density need not be Gaussian. The [graph theorem](core-thermal-gibbs-graph.md) gives local velocity noise and a sharp floor on the absolute-overlap comparison quantity, not on the true heat ratio. The [replica curvature theorem](core-thermal-gibbs-curvature.md) retains the killed-path constraint and its boundary obstruction. These local estimates do not yet give the required integrated decay rate.

## Result

The ratio of the complete matrix heat trace to its instantaneous scalar comparison is exactly an average of squared Hilbert–Schmidt norms of conditional mean half-path propagators. The conditioning uses the actual killed scalar Gibbs bridge, with its endpoint distribution kept explicitly. A variance identity separates half-path chronological entropy from conditional amplitude variation and full-Fock directional cancellation.

This provides an exact weighted representation, rather than a new lower bound on its size. It requires no Haar assumption, fermion gap, spectral cutoff or replacement of the endpoint trace by a norm. The complementary [terminal trace-frame theorem](core-thermal-polar-terminal-frame.md) explains why the polar factor alone cannot have a positive all-time Gibbs decay rate at fixed rank. That obstruction does not remove the half-path entropy or the conditional mean appearing here.

The new statements are batch-83 forward derivations, pending independent review.

## Actual scalar bridge

Fix the rank and a bounded actual Dirichlet domain $D$. Use

$$
\begin{aligned}
\mathscr H_D&=-h^2\Delta_D+2U+V,\qquad V(y)=2\Phi(y),\\
\mathfrak F_\beta(y)&=\log\operatorname{Tr}_{\mathcal F}e^{-\beta V(y)},\\
W_\beta(y)&=2U(y)-\beta^{-1}\mathfrak F_\beta(y),\qquad
\mathscr L_{\beta,D}=-h^2\Delta_D+W_\beta.
\end{aligned}
\tag{1}
$$

The native parameters are $h=d^{-1}$ and $\beta=td$, but the identity below holds at every positive $\beta$. Put $s=\beta/2$. Write $k_\beta(s;z,x)$ for the scalar kernel of $e^{-s\mathscr L_{\beta,D}}$ and $K_{\mathscr H}(s;z,x)$ for the full Fock matrix kernel of $e^{-s\mathscr H_D}$.

For each pair with $k_\beta(s;z,x)>0$, let $\Pi_{\beta;x,z}$ be the original Brownian bridge from $x$ to $z$ over time $s$, with diffusion generator $h^2\Delta$, weighted by $\mathbf1_{\{Y\subset D\}}\exp[-\int_0^sW_\beta(Y_u)\,du]$ and normalized by its actual scalar kernel. Define

$$
T_u'=-V(Y_u)T_u,\qquad T_0=I,\qquad
A[Y]=\exp\!\left[-\frac1\beta\int_0^s
\mathfrak F_\beta(Y_u)\,du\right]T_s[Y].
\tag{2}
$$

Matrix Feynman–Kac, with the same path and killing event in both kernels, gives

$$
\boxed{
K_{\mathscr H}(s;z,x)
=k_\beta(s;z,x)\,
M_{\beta;x,z},\qquad
M_{\beta;x,z}:=\mathbb E_{\Pi_{\beta;x,z}}A[Y].
}
\tag{3}
$$

No positivity of the matrix $A[Y]$ or its trace is asserted. The [scalar ground-state transform](core-thermal-gibbs-dirichlet.md) gives an equivalent reversible-diffusion description of this same Gibbs law; the kernel normalization here keeps the midpoint endpoint measure explicit.

## Half-path entropy

The changing-Schatten identity from [the chronological entropy note](core-thermal-path-entropy.md) can be stopped at $s=\beta/2$, where its Schatten exponent is two. With

$$
\begin{aligned}
\rho_u&=\frac{e^{-\beta V(Y_u)}}{\operatorname{Tr}e^{-\beta V(Y_u)}},\\
\sigma_u&=\frac{(T_uT_u^*)^{\beta/(2u)}}
{\operatorname{Tr}(T_uT_u^*)^{\beta/(2u)}},\\
\mathcal E_{\beta,1/2}[Y]
&=\frac1\beta\int_0^{\beta/2}
D(\sigma_u\Vert\rho_u)\,du,
\end{aligned}
\tag{4}
$$

the exact norm identity is

$$
\boxed{
\|A[Y]\|_{\mathrm{HS}}
=e^{-\mathcal E_{\beta,1/2}[Y]}\le1.
}
\tag{5}
$$

The normalization in (2) is essential: it places the complete Fock operator inside the Hilbert–Schmidt unit ball, without an exponential Fock-dimension factor. Its covariance description retains all one-particle modes.

## Weighted Gram formula

Set

$$
Z_{\mathscr H}(\beta)=\operatorname{Tr}e^{-\beta\mathscr H_D},
\quad
Z_{\rm sc}(\beta)=\operatorname{Tr}e^{-\beta\mathscr L_{\beta,D}},
\quad
\nu_\beta(dx\,dz)
=\frac{k_\beta(s;z,x)^2}{Z_{\rm sc}(\beta)}\,dx\,dz.
\tag{6}
$$

The scalar semigroup property makes $\nu_\beta$ a probability measure. Self-adjointness and the matrix semigroup property give $Z_{\mathscr H}(\beta)=\int_{D^2}\|K_{\mathscr H}(s;z,x)\|_{\mathrm{HS}}^2\,dx\,dz$. Consequently (3) implies the exact identity

$$
\boxed{
\frac{Z_{\mathscr H}(\beta)}{Z_{\rm sc}(\beta)}
=\mathbb E_{\nu_\beta}
\left\|\mathbb E_{\Pi_{\beta;x,z}}A[Y]\right\|_{\mathrm{HS}}^2.
}
\tag{7}
$$

Equivalently, split an actual scalar Gibbs loop at its midpoint. Conditional on its two endpoints, the first half and the time reversal of the second half are independent and have the same law $\Pi_{\beta;x,z}$. The adjoint relation under reversal turns their full chronological trace into the Gram pairing in (7). Thus the endpoint trace and its phase are already included.

Let $Y_1,Y_2$ be those conditionally independent half bridges, and write $A_j=A[Y_j]$. Hilbert-space variance now proves

$$
\boxed{
1-\frac{Z_{\mathscr H}(\beta)}{Z_{\rm sc}(\beta)}
=\mathbb E_{\nu_\beta}\left[
\mathbb E_{\Pi_{\beta;x,z}}
\left(1-e^{-2\mathcal E_{\beta,1/2}}\right)
+\frac12\mathbb E_{\Pi_{\beta;x,z}^{\otimes2}}
\|A_1-A_2\|_{\mathrm{HS}}^2
\right].
}
\tag{8}
$$

Every term on the right is nonnegative. The first is the exact half-path entropy loss. The second is the conditional spread of the actual weighted Gaussian operators. It includes cancellation after averaging different paths and is not identified with the single-loop polar loss.

## Full Gaussian overlap

Write $a_j=\|A_j\|_{\mathrm{HS}}=e^{-\mathcal E_{\beta,1/2}[Y_j]}$, $\Xi_j=T_s[Y_j]/\|T_s[Y_j]\|_{\mathrm{HS}}$ and $\alpha_{12}=\operatorname{Tr}_{\mathcal F}\Xi_1^*\Xi_2$. Then $\|\Xi_j\|_{\mathrm{HS}}=1$, $A_j=a_j\Xi_j$, and

$$
\begin{aligned}
\frac{Z_{\mathscr H}(\beta)}{Z_{\rm sc}(\beta)}
&=\mathbb E_{\nu_\beta,\Pi_{\beta;x,z}^{\otimes2}}
\left[a_1a_2\operatorname{Re}\alpha_{12}\right],\\
\frac12\|A_1-A_2\|_{\mathrm{HS}}^2
&=\frac12(a_1-a_2)^2
+a_1a_2(1-\operatorname{Re}\alpha_{12}).
\end{aligned}
\tag{9}
$$

The real part appears because the two independent copies can be exchanged. Pointwise $\alpha_{12}$ may have a phase; replacing it by its absolute value is an upper bound, not an identity.

The magnitude has a complete one-particle determinant formula. Let $R_j$ be the actual one-particle action of $T_s[Y_j]$. The full-spin character identity and its positive version from [the polar-loss note](core-thermal-polar-loss.md) give

$$
\boxed{
|\alpha_{12}|^2
=
\frac{|\det(I+R_2R_1^*)|}
{\sqrt{\det(I+R_1R_1^*)\det(I+R_2R_2^*)}}
\le1.
}
\tag{10}
$$

Indeed the reversed product convention makes $R_2R_1^*$ the action of $T_s[Y_1]^*T_s[Y_2]$, while $\|T_s[Y_j]\|_{\mathrm{HS}}^4=\det(I+R_jR_j^*)$. The possible spin-lift sign disappears in (10), but must be retained when using the real overlap in (9). Soft modes remain inside all determinants.

## Required quantitative input

For any event $\mathcal B$ in the exact joint measure $\nu_\beta(dx\,dz)\Pi_{\beta;x,z}^{\otimes2}$, and any $q\ge0$, equations (5) and (9) imply

$$
\boxed{
|\alpha_{12}|\le e^{-q}\text{ on }\mathcal B^c
\quad\Longrightarrow\quad
\frac{Z_{\mathscr H}(\beta)}{Z_{\rm sc}(\beta)}
\le e^{-q}+\mathbb P_{\nu_\beta,\Pi^{\otimes2}}(\mathcal B).
}
\tag{11}
$$

One can also keep the factors $a_1a_2$ in this inequality, or exploit the real phase directly in (9). Formula (11) does not transfer a free-bridge probability to the scalar Gibbs law. Its event and endpoint distribution are exactly the weighted ones displayed above.

An additive variance lower bound in (8) only gives a bounded reduction of the trace ratio. To pay an extensive scalar heat exponent, one needs exponentially small conditional means in (7), a sufficient pair-overlap estimate such as (11) at the required scale, or accumulated half-path entropy with the same weight. None of those quantitative estimates follows merely from nonzero quadratic variation or a noncommuting path.

The [terminal-frame obstruction](core-thermal-polar-terminal-frame.md) concerns the absolute single-path polar factor at fixed rank and long time. It does not bound the conditional mean in (7), remove the chronological amplitudes $a_j$, or settle the limit of increasing rank at fixed native time. These are distinct remaining mechanisms.

## Provenance

The own-unit ENTRY was reread in full. The accepted inputs are the actual bounded-domain matrix Feynman–Kac formula, full Clifford normalization, changing-Schatten identity and full-spin character formula. The Gibbs midpoint normalization, Gram and variance identities, and actual two-half Gaussian overlap representation are derived here. No Haar model, gap, numerical certificate, new external premise, forum, partner material, other unit, AGENTS2.md, old-file edit, shared metadata edit or commit is used. The original spectral question remains unresolved.
