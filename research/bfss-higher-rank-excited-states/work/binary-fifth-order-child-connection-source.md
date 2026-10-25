# Fifth-order child connection source

Date: 2026-10-25. Batch: 097. The [entry](../ENTRY.md) was read in full and the published batch-096 status inspected. This note gives a source formula for the actual $m^{-5}Bp_B$ coefficient of neutral Clifford degree two in the single positive-Gram Cartesian true-normal frame. It identifies the required static/geometric first child jet and the two additional dynamical terms. It does not evaluate that first child jet or duplicate the separate connection calculation.

The [order-four child connection](binary-child-clifford-connection.md) is an accepted zero coefficient. The [constant fifth-order source ledger](binary-fifth-order-differential-source.md) fixes the canonical force-frame correction, including $\kappa_{ec}=F_{ec}/4$ and $\kappa_{ic}=5F_{ic}/16$ for $i\perp e$. Here $F_a=\partial_{B_a}V_F$ and $a$ is a combined child spatial/color index. Complete child output and all neutral fermions remain present.

## Pointwise static column

Let $I_q(B)$ be the exact quadratic fast vacuum in the established positive-overlap phase and Kato normal coordinates. Write $Q=1-I_qI_q^*$, and let $H_f$ denote the positive quadratic excitation Hamiltonian after subtracting its scalar vacuum energy. The common neutral Hamiltonian is $V_F(B)$. Define the complementary Sylvester operator by

$$
\mathscr S_B X=(H_f+V_F)X-XV_F.
\tag{1}
$$

Its inverse uses only the positive fast gap. The first and second static graphs needed here are

$$
X_1=-\mathscr S_B^{-1}QV_YI_q,
\qquad
X_2=-\mathscr S_B^{-1}Q(V_YX_1+V_gI_q).
\tag{2}
$$

The notation $X_2$ denotes the graph, rather than the connected source called $Z$ in the frozen quartic ledger. Both the Yukawa and physical off-block Gauss-square terms are present in (2). Purely scalar second graphs have no degree-two pairing in the formula below and may be omitted for this specified coefficient. The neutral right action in (1) must remain: its first and second child jets contribute to the normalized first-graph derivative.

Let $T$ be the actual Kato normal frame. The required derivative of the entire fast column is

$$
\nabla_a=\partial_{B_a}-(\omega_a y)\cdot\partial_y,
\qquad \omega_a=T^T\partial_{B_a}T,
\qquad D_a=\nabla_aI_q.
\tag{3}
$$

The vector field in (3) is divergence-free on the normal fiber. The complete quadratic section has zero connection in the accepted phase, so $I_q^*D_a=0$.

The actual mixed metric has the leading Hermitian coefficient

$$
C_{g,a}=-2(\mathcal A_0S^{-1}g)_a,
\tag{4}
$$

where $g$ is the full off-block physical fermion gauge generator. Its omitted higher normal powers start too late for the present monomial. The normalized pointwise contribution to the child connection is

$$
\begin{aligned}
\mathcal A^{\mathrm{stat}}_a={}&
-\frac i2\left[X_1^*\nabla_aX_1-(\nabla_aX_1)^*X_1\right]\\
&-i\left[X_2^*D_a-D_a^*X_2\right]
+I_q^*C_{g,a}X_1+X_1^*C_{g,a}I_q.
\end{aligned}
\tag{5}
$$

Only its neutral-degree-two part is relevant. Positive Gram normalization supplies the anti-Hermitian derivative combination in the first line. Orthogonality $I_q^*X_2=0$ gives the second line's derivative pairing without differentiating an unknown retained component of $X_2$.

The required new static/geometric coefficient is the first child jet of (5), of order $m^{-5}B$. It requires $X_1$ through child degree two, $X_2$ through child degree one, and the quadratic section derivative through child degree one. The last two terms require the first child jets of $I_q$, $C_g$ and $X_1$. Keeping only $X_1$ to first child degree would miss the derivative of its second jet.

In particular the normal connection cannot be dropped from $X_1$. Although it annihilates the isotropic bare Gaussian at $B=0$, its first child jet has $\omega_a=O(B/m^2)$, and

$$
X_1^*\bigl((\omega_a y)\cdot\partial_y\bigr)X_1
=O(m^{-5}B)
\tag{6}
$$

has precisely the requested Clifford degree. It is included in (3)–(5).

## First common Yukawa insertion

The leading momentum source is $C(p)=-i\sum_aD_ap_a$. A single common-$V_F$ insertion has a possible linear momentum coefficient proportional to the antisymmetric part of the energy-weighted metric

$$
M_{ab}=D_a^*H_f^{-2}D_b.
\tag{7}
$$

That metric is real symmetric for the actual quadratic binary fiber, including its first child jet. This is stronger than merely knowing that the unweighted determinant Berry curvature vanishes.

To prove the required reality, fix two coordinate variations $a,b$ and choose one spatial unit vector $n$ perpendicular to the reference center, current center, the three child color vectors, and the two variation directions. Their span has dimension at most seven, less than nine. The same $n$ works on the small two-coordinate patch. The antiunitary $(\Lambda^{16}\Gamma_n)\star$ used in [determinant flatness](binary-determinant-flat-connection.md) fixes the occupied determinant section and its two derivatives. It also commutes with the number-preserving fermion excitation Hamiltonian: Hodge complement reverses the traceless one-particle lift, and conjugation by $\Gamma_n$ reverses it again. It therefore commutes with its positive inverses.

The bosonic quadratic operator, its Kato frame and normal connection are real. Their Gaussian derivative and inverse have the same reality property. The two excitation sectors are orthogonal. Consequently $M_{ab}$ is real, while self-adjointness gives $M_{ba}=\overline{M_{ab}}$. The first common insertion's linear coefficient is therefore

$$
\frac i2\sum_{a,b}M_{ab}(F_bp_a-F_ap_b)=0.
\tag{8}
$$

Possible multiplication terms from differentiating a coefficient are outside the $Bp_B$ monomial. Equation (8) does not eliminate the second common insertion.

## Second common Yukawa insertion

At the scalar leading point write $d_a=mD_a$ and $R=Qh_0^{-1}Q$, where $H_f=mh_0$. The accepted complete derivative metric and excitation energy give

$$
d_a^*R^3d_b=\frac14\delta_{ab}I_N.
\tag{9}
$$

For $C(p)=-im^{-1}d_ap_a$, the second term in the normalized symmetric massive inverse expansion is

$$
-\frac12\left[C^*H_f^{-3}[V_F,[V_F,C]]+\mathrm{h.c.}\right].
\tag{10}
$$

The first commutator differentiates $V_F$ and removes the momentum. The second gives $[V_F,F_a]$, a child-linear anti-Hermitian neutral bilinear. Equations (9)–(10) consequently yield the actual Hermitian contribution

$$
\boxed{
\Delta H^{\mathrm{two}\ V_F}_{Bp}
=-\frac{i}{8m^5}\sum_a\{p_a,[V_F,F_a]\}.
}
\tag{11}
$$

Its Weyl symbol is $-i\sum_a[V_F,F_a]p_a/(4m^5)$. A third common insertion needs one more inverse mass and begins at order six. No additional child jet of (9) is required in (11), since its commutator already has child degree one. Its Clifford degree is two, so it was correctly absent from the preceding constant quartic calculation.

## Canonical normalization

The [computed force-frame coefficient](binary-neutral-force-frame.md) compares pointwise static dressing followed by a momentum graph with the single positive-Gram graph over $I_q$. With $I_{\rm seq}=I_{\rm can}(1+K)$ it is

$$
K=im^{-5}\sum_a\kappa_ap_a+\cdots,
\qquad
\kappa_{ec}=\frac14F_{ec},\quad
\kappa_{ic}=\frac5{16}F_{ic}\ (i\perp e).
\tag{12}
$$

The change $H_{\rm can}=H_{\rm seq}-[H_2,K]+\cdots$ supplies both the previously calculated constant quartic and the child-linear momentum contribution

$$
\boxed{
\Delta H^{\mathrm{frame}}_{Bp}
=-im^{-5}\sum_a[V_F,\kappa_a]p_a
}
\tag{13}
$$

in Weyl form. The coefficient is Hermitian. The momentum-ordering divergence of (11) and (13) vanishes in these particular sums because $\partial_{B_a}[V_F,F_a]=[F_a,F_a]=0$ and each $\kappa_a$ is a fixed multiple of $F_a$. This does not discard the ordering terms of the still uncomputed static/geometric jet.

Together, the two explicitly known dynamical terms in (11) and (13) have coefficients

$$
-\frac{i}{2m^5}[V_F,F_{ec}]
\quad\text{and}\quad
-\frac{9i}{16m^5}[V_F,F_{ic}] (i\perp e).
\tag{14}
$$

These are not the complete connection until the actual first child jet of (5) is added.

## Exhaustion and physical Gauss

For the specified Cartesian $m^{-5}Bp_B$ Clifford-degree-two monomial, the source formula is therefore the first child jet of (5), plus (11) and (13). Static scalar fast insertions do not give the required neutral degree. Ordinary Born–Huang off-diagonal sources have either the wrong fast parity or an additional derivative/inverse-mass cost. Nonlinear corrections to the quadratic momentum–momentum return begin at order six. The first common insertion is zero by (7)–(8), while the second and the canonical normalization have been retained explicitly.

The scalar $m^{-5}B^2p_B^2$ tensor is a separate Cartesian coefficient, now [exactly certified](binary-fifth-order-child-metric-exact.md). Its ordered physical Gauss reduction can produce a neutral-bilinear current and must be included when matching a physical current representative. No principal symbol $L$ is silently replaced by $-S_N$ in the present formula. The actual child Gauss condition, lower ordering grades and complete child output remain part of that subsequent assembly.

This note does not compute the coefficients of the first child jet in (5), its static partners, or a complete order-five normal form. It supplies the finite source formula needed for that calculation, without a child spectral-gap inverse or a long-time claim. The new source exhaustion and weighted-metric argument await independent review.
