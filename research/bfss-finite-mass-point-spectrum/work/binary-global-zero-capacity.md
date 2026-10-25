# Global zero-mode capacity and the Dirichlet pole

Batch-93 update: the [capacity shape-flow theorem](binary-capacity-shape-flow.md) differentiates this exact whole-zero minimum and identifies a nonzero angular resistance correction on every radius interval when the kernel is nonzero. Its paid scalar observation flow makes vanishing integrated datum-transverse leakage necessary for sustained leading cancellation. Qualitative nonzero resistance is not a uniform strict coefficient, and the actual datum and true-trace complements remain distinct.

## Result

The remaining pole-energy factor has an exact global constrained-capacity description. It uses the whole true zero kernel and the original physical Dirichlet form. Its positive extension defect is explicit, and the complete low-pole cluster is identified by this capacity with a relative error $O(R^{-9})$. Thus this particular positive defect cannot by itself provide an order-$\sqrt R$ exclusion. The unresolved coefficient is a definite capacity-normalized observation of the actual boundary datum.

Let $\mathcal Z=\ker H_2$, let $\mathcal J_R:\mathcal Z\to L^2(B_R)$ be restriction, and put $D_R=H_R^D>0$. Define the positive matrix on the whole kernel

$$
\boxed{
\mathsf A_R=
\left(\mathcal J_R^*D_R^{-1}\mathcal J_R\right)^{-1}.
}
\tag{1}
$$

An empty kernel makes the associated statements vacuous. Otherwise the matrix is invertible at every fixed $R$. It has the exact variational meaning

$$
\boxed{
\langle\Omega,\mathsf A_R\Omega\rangle
=\min\left\{
q_2[v]:v\in H_0^1(B_R)_{\mathrm{phys}},
\quad \mathcal J_R^*v=\Omega
\right\}.
}
\tag{2}
$$

Here $\mathcal J_R^*v$ is precisely the projection onto the global zero kernel after zero extension. Equivalently, (2) is the least energy of a global reduced vector that agrees with $\Omega$ outside the ball. The overlap constraint is essential; omitting it would permit the global zero vector at zero cost.

Let $\mathsf T_R$ be the actual zero-mode trace map, let $f_R$ be the original normalized evanescent datum, and retain the complete source $g_R=H_2E_R$. The previous actual critical-tail theorem and the capacity below imply

$$
\boxed{
\frac{\mathcal S_R^{\mathrm{inv}}}{\sqrt R}
=k^2R^{1/2}
\left\|\mathsf A_R^{-1/2}\mathsf T_R^*f_R\right\|^2
+O(R^{-3/4}),
\qquad k=2\cdot2^{1/4},
}
\tag{3}
$$

where $\mathcal S_R^{\mathrm{inv}}$ is the complete raw invisible Dirichlet residue. This formula removes the unknown finite-ball eigenvectors and eigenvalues from the leading observation, while retaining them exactly through a defined global capacity. No strict upper coefficient for its right side is established. This batch-92 derivation awaits independent review.

## Minimum charge and exact extension excess

The bounded-domain operator $D_R$ is the positive physical Dirichlet realization already constructed in [exact boundary matching](binary-exact-boundary-matching.md). For a nonzero global zero vector, its restriction is nonzero by unique continuation. Therefore $\mathcal J_R^*D_R^{-1}\mathcal J_R$ is positive definite on the finite-dimensional kernel.

Define the capacitary column

$$
\mathcal V_R=D_R^{-1}\mathcal J_R\mathsf A_R.
\tag{4}
$$

It satisfies $\mathcal J_R^*\mathcal V_R=I$, $D_R\mathcal V_R=\mathcal J_R\mathsf A_R$ and $q_2[\mathcal V_R\Omega]=\langle\Omega,\mathsf A_R\Omega\rangle$. If $v$ has the same prescribed overlap, then $w=v-\mathcal V_R\Omega$ has $\mathcal J_R^*w=0$, and its form cross term with $\mathcal V_R\Omega$ vanishes. Hence

$$
\boxed{
q_2[v]=\langle\Omega,\mathsf A_R\Omega\rangle
+q_2[v-\mathcal V_R\Omega].
}
\tag{5}
$$

This proves existence, uniqueness and (2), without choosing a low-energy eigenbasis.

For the zero extension $\widetilde v$, set $u=\Omega-\widetilde v$. It lies in the original global charge-form domain, obeys $P_0u=0$, equals $\Omega$ outside $B_R$, and has $q_2[u]=q_2[v]$. Conversely every reduced global form vector with that exterior value gives an admissible $v$ by this difference. Thus

$$
\boxed{
\langle\Omega,\mathsf A_R\Omega\rangle
=\min\{q_2[u]:P_0u=0,
\quad u=\Omega\text{ on }r>R\}.
}
\tag{6}
$$

The actual reduced Hardy and normal-gap estimates from [the Cauchy-observation note](binary-zero-tail-cauchy-observation.md) apply to every admissible $u$. Its exterior observation is the same true-tail matrix $\mathsf G_R$. Taking the minimum gives the radius-uniform comparison

$$
\boxed{\mathsf A_R\succeq c\mathsf G_R.}
\tag{7}
$$

Only the auxiliary comparison constant is used here; no sharp coefficient is asserted.

For any actual invariant Dirichlet frame $\Phi_R$, write $\mathsf L_R=\Phi_R^*D_R\Phi_R$ and $\mathsf M_R=\mathcal J_R^*\Phi_R$. The form-orthogonal decomposition (5) gives

$$
\boxed{
\begin{aligned}
\mathsf L_R-\mathsf M_R^*\mathsf A_R\mathsf M_R
&=\mathcal E_R^*D_R\mathcal E_R\succeq0,\\
\mathcal E_R&=\Phi_R-\mathcal V_R\mathsf M_R,
\qquad \mathcal J_R^*\mathcal E_R=0,\\
\mathcal E_R^*D_R\mathcal E_R
&\succeq\frac{a_2}{1+R^2}\mathcal E_R^*\mathcal E_R.
\end{aligned}
}
\tag{8}
$$

The last line is the accepted global reduced Hardy inequality applied to zero-extended columns supported in $B_R$. In particular $\mathsf L_R^{-1/2}\mathsf M_R^*\mathsf A_R^{1/2}$ is a contraction with sharp bound one. The extension defect is a genuine positive correction, whose asymptotic size can now be identified on the complete low cluster.

## Relative identification of the complete pole cluster

Let $m=\dim\mathcal Z$, and let $P_R^0$ be the complete Dirichlet cluster of $m$ zero-kernel poles, including a possible amplitude-visible pole. Choose an orthonormal frame $\Phi_R^0$, with energy matrix $\mathsf L_R^0$ and overlap $\mathsf M_R^0=\mathcal J_R^*\Phi_R^0$. The accepted [visible/invisible separation](binary-visible-pole-observation.md) gives

$$
\lambda_{m+1}(D_R)\ge\frac{a_2}{1+R^2},
\qquad
\|\mathsf L_R^0\|\le CR^{-11},
\qquad
\|(\mathsf M_R^0)^{-1}\|\le C
\tag{9}
$$

for sufficiently large $R$. If every zero mode is invisible, the middle estimate is superpolynomial and has the stronger exponential bound already proved. No assumption about amplitude nonvanishing is made.

The exact restricted inverse splits as

$$
\begin{aligned}
\mathsf A_R^{-1}
&=\mathsf M_R^0(\mathsf L_R^0)^{-1}(\mathsf M_R^0)^*
+\mathsf K_R^{\mathrm{reg}},\\
\mathsf K_R^{\mathrm{reg}}
&=\mathcal J_R^*(1-P_R^0)D_R^{-1}(1-P_R^0)\mathcal J_R,
\qquad 0\preceq\mathsf K_R^{\mathrm{reg}}\preceq CR^2I.
\end{aligned}
\tag{10}
$$

Set $\mathsf A_R^0=(\mathsf M_R^0)^{-*}\mathsf L_R^0(\mathsf M_R^0)^{-1}$. No factors are commuted in the identity

$$
\mathsf A_R
=(\mathsf A_R^0)^{1/2}
\left[I+(\mathsf A_R^0)^{1/2}
\mathsf K_R^{\mathrm{reg}}(\mathsf A_R^0)^{1/2}\right]^{-1}
(\mathsf A_R^0)^{1/2}.
\tag{11}
$$

Equations (9)–(11) imply

$$
\boxed{
\frac1{1+\delta_R}\mathsf A_R^0
\preceq\mathsf A_R\preceq\mathsf A_R^0,
\qquad \delta_R\le CR^{-9}.
}
\tag{12}
$$

When the whole kernel is invisible, $\delta_R$ is smaller than every inverse power. This relative matrix comparison does not depend on the ratio of the largest and smallest pole energies.

For the complete cluster, the energy-normalized extension excess in (8) is therefore bounded above by $\delta_R I$. All singular values of $(\mathsf L_R^0)^{-1/2}(\mathsf M_R^0)^*\mathsf A_R^{1/2}$ tend to one. Consequently a uniform strict contraction cannot be obtained merely from this extension excess. Its positivity is real, but its proved size is too small to remove a leading order-$\sqrt R$ residue.

## Whole-kernel capacity observation of the source

Let $\mathsf a_R=P_0g_R$. The actual complete source has $\|g_R\|=O(R^{-3/2})$ and is supported in the fixed-width inward collar. The full zero-kernel tail estimate gives $\|\mathsf a_R\|\le CR^{-6}$. It follows that

$$
0\le\langle\mathsf a_R,\mathsf K_R^{\mathrm{reg}}\mathsf a_R\rangle
\le CR^{-10}.
\tag{13}
$$

If an amplitude-visible pole exists, it is unique and has energy comparable to $R^{-11}$. Its contribution to the zero-source quadratic form in (10) is $O(R^{-1})$. Hence, for the invisible overlap $\mathsf M_R$ and energy matrix $\mathsf L_R$,

$$
\begin{aligned}
\|\mathsf L_R^{-1/2}\mathsf M_R^*\mathsf a_R\|^2
&=\langle\mathsf a_R,\mathsf A_R^{-1}\mathsf a_R\rangle
-\mathcal R_R^{\mathrm{vis}}-\mathcal R_R^{\mathrm{reg}},\\
0\le\mathcal R_R^{\mathrm{vis}}&\le CR^{-1},
\qquad 0\le\mathcal R_R^{\mathrm{reg}}\le CR^{-10}.
\end{aligned}
\tag{14}
$$

The visible term is absent when there is no visible zero mode. The previous [relative-source estimate](binary-invisible-relative-flux.md) compares the left side with the complete raw residue to error $O(R^{-1/4})$.

By (7), the source-error transfer proved in [critical tail observation](binary-critical-tail-observation.md) also holds with $\mathsf A_R$:

$$
\left\|\mathsf A_R^{-1/2}
\bigl(\mathsf a_R+k\sqrt R\,\mathsf T_R^*f_R\bigr)\right\|
\le CR^{-1/2},
\qquad
R^{1/4}\|\mathsf A_R^{-1/2}\mathsf T_R^*f_R\|\le C.
\tag{15}
$$

Squaring (15), then using (14) and the retained raw-source error, proves (3). In particular leading cancellation would require

$$
\boxed{
R^{1/2}\|\mathsf A_R^{-1/2}\mathsf T_R^*f_R\|^2
\longrightarrow\frac1k.
}
\tag{16}
$$

This is a global capacity condition. A strict upper limit below $1/k$ would exclude leading cancellation, while the stronger little-oh target would leave the full leading inward cost. Neither is proved.

## Exact charge complement and retained lift

There is also a decomposition that does not use any spectral cluster. Let $\mathcal H_R^\perp=\ker\mathcal J_R^*$ in the interior $L^2$ space, and restrict the Dirichlet form to that subspace. Its associated operator $D_R^\perp$ satisfies $D_R^\perp\ge a_2/(1+R^2)$. Let $\mathcal R_R^\perp$ be its inverse preceded by the $L^2$ projection onto $\mathcal H_R^\perp$.

The form-orthogonal splitting into the capacitary range and this zero-overlap subspace gives the exact inverse identity

$$
\boxed{
D_R^{-1}
=\mathcal V_R\mathsf A_R^{-1}\mathcal V_R^*
+\mathcal R_R^\perp,
\qquad
0\preceq\mathcal R_R^\perp\preceq C(1+R^2)I.
}
\tag{17}
$$

Thus the original exact interior Schur form can be written

$$
\boxed{
\mathcal B_{\mathrm{int},R}[f_R]
=q_2[E_R]
-\|\mathsf A_R^{-1/2}\mathcal V_R^*g_R\|^2
-\langle g_R,\mathcal R_R^\perp g_R\rangle,
\qquad
0\le\langle g_R,\mathcal R_R^\perp g_R\rangle\le CR^{-1}.
}
\tag{18}
$$

The last positive quantity is subtracted. It is not a favorable new positive interior cost. Every component of $g_R$, including the bounded open component and its cutoff source, remains in both terms.

If $\mathcal N_R^{\mathrm{cap}}=\partial_\nu\mathcal V_R|_{\Sigma_R}$, Green's identity retains the exact capacity lift correction:

$$
\boxed{
\mathcal V_R^*g_R
=\mathsf A_R\mathcal J_R^*E_R
+\tfrac12(\mathcal N_R^{\mathrm{cap}})^*f_R.
}
\tag{19}
$$

This is the counterpart of the original raw/intrinsic pole bridge. The first term is not set to zero. Its normalized norm is at most $\|\mathsf A_R\|^{1/2}\|E_R\|$, which is $O(R^{-23/4})$ from (9), (12) and $\|E_R\|=O(R^{-1/4})$, and is superpolynomial when every zero mode is invisible. The earlier invisible-pole bridge remains unchanged.

## Actual Dirichlet-to-Neumann curvature

Fix $R$ and let $\mathcal N_R(z)$ be the outward interior Dirichlet-to-Neumann map for $(H_2-z)u=0$. The true zero trace is held fixed when differentiating in $z$. For $z\notin\sigma(D_R)$, the exact Poisson column is

$$
\mathcal P_R(z)\mathsf T_R
=\mathcal J_R+z(D_R-z)^{-1}\mathcal J_R.
\tag{20}
$$

Green's identity with the original kinetic coefficient $-1/2$ then gives

$$
\boxed{
\begin{aligned}
\mathsf T_R^*[\mathcal N_R(z)-\mathcal N_R(0)]\mathsf T_R
&=-2z\mathsf K_R
-2z^2\mathcal J_R^*(D_R-z)^{-1}\mathcal J_R,\\
\mathsf K_R&=\mathcal J_R^*\mathcal J_R,\qquad
\mathsf A_R^{-1}
=-\tfrac14\mathsf T_R^*\mathcal N_R''(0)\mathsf T_R.
\end{aligned}
}
\tag{21}
$$

This identifies the capacity by the actual interior Cauchy response, not a frozen normal model. The shrinking Dirichlet poles prevent an inference of a radius-uniform analytic neighborhood around zero.

The charge boundary form keeps its physical tangential term. With $\overline B_R$ as defined in the Cauchy-observation note, put $\beta_R(z)=\tfrac12[\mathcal N_R(z)-\overline B_R]$. Since $\mathcal N_R(0)\mathsf T_R=\overline B_R\mathsf T_R$,

$$
\mathsf T_R^*\beta_R(z)\mathsf T_R
=-z\mathsf K_R-z^2\mathcal J_R^*(D_R-z)^{-1}\mathcal J_R.
\tag{22}
$$

For real $z$, this is the boundary form of $q_{\mathrm{int}}[u]-z\|u\|^2$, not the unmodified charge energy. In particular, at $z=-t<0$ it is positive and has the variational formula

$$
\langle\Omega,\mathsf T_R^*\beta_R(-t)\mathsf T_R\Omega\rangle
=\min_v\left(q_2[v]+t\|\mathcal J_R\Omega-v\|^2\right).
\tag{23}
$$

Apply (2) to $\mathcal J_R^*v$ and project the norm onto $\operatorname{Ran}\mathcal J_R$. Minimizing the remaining finite-dimensional quadratic form gives the strict fixed-radius comparison

$$
\boxed{
\mathsf T_R^*\beta_R(-t)\mathsf T_R
\succ t\,\mathsf K_R
(\mathsf K_R+t\mathsf A_R^{-1})^{-1}\mathsf K_R,
\qquad t>0.
}
\tag{24}
$$

Equality for a nonzero input would require the nonzero minimizer $t(D_R+t)^{-1}\mathcal J_R\Omega$ to lie in $\operatorname{Ran}\mathcal J_R$. It has zero Dirichlet trace, whereas no nonzero restricted global zero vector does. This proves strictness. It supplies no uniform positive margin as $R$ grows or $t$ changes with the small poles.

## Radial global trial and its exact excess

A concrete upper comparison uses only the actual global zero-mode density, with no prescribed asymptotic tail. Let $\mathsf W(r)=\mathsf T_r^*\mathsf T_r$ and $\mathsf K(r)=\int_0^r\mathsf W(s)\,ds$, so $\mathsf K(R)=\mathsf K_R$. Fix $r_0>0$. Use radial coefficient vectors $h(r)$ that are constant below $r_0$ and vanish at $R$, multiplying the actual global zero basis. The common-charge equation gives exactly

$$
q_2[\Omega_{h(r)}]
=\tfrac12\int_{r_0}^R h'(r)^*\mathsf W(r)h'(r)\,dr,
\qquad
\mathcal J_R^*\Omega_{h(r)}
=\int_0^R\mathsf W(r)h(r)\,dr.
\tag{25}
$$

The resulting radial minimum, with overlap $\Omega$, is the positive matrix

$$
\boxed{
\mathsf A_R^{\mathrm{rad}}
=\left[2\int_{r_0}^R
\mathsf K(r)\mathsf W(r)^{-1}\mathsf K(r)\,dr\right]^{-1},
\qquad
\mathsf A_R\preceq\mathsf A_R^{\mathrm{rad}}.
}
\tag{26}
$$

For completeness, its optimizer on $r\ge r_0$ is $h(r)=2\int_r^R\mathsf W(s)^{-1}\mathsf K(s)\,ds\,\mathsf A_R^{\mathrm{rad}}\Omega$, extended constantly inside. Its overlap and energy follow by changing the order of integration in (25); the displayed matrix order is retained. Smooth form approximation at $r_0$ and $R$ gives admissible physical Dirichlet trials.

The difference between this radial trial energy and (2) is exactly the nonnegative extension excess in (5). Thus (26) is an upper capacity comparison, not a lower bound that could suppress its inverse observation. No closeness of the full minimizing section to this radial class is assumed. This supplies a concrete global density integral and an explicit vector-valued extension defect for future estimates, while allowing the full minimizer to use all physical fermion and spatial components.

## Remaining observation

The leading invisible residue is now the capacity observation (3). The capacity is a global constrained minimum, the curvature of an actual interior Dirichlet-to-Neumann response, and is bounded above by the explicit whole-kernel radial trial (26). Its extension excess is positive but nearly vanishes, in relative energy, on the complete low-pole cluster. The negative-energy comparison is strictly positive only at fixed parameters; no rank- or radius-uniform margin follows.

To exclude the proposed leading cancellation one must obtain a strict bound in (16), or equivalent new information about this global capacity and the actual trace direction. None of the previous local flat-residual constructions determines it. The $O(R^{-1/4})$ raw-source comparison remains too coarse for the $R^{-5/2}$ matching precision. No amplitude-injectivity theorem, additional zero vector or finite-mass positive eigenstate is claimed.

## Provenance

The own-unit entry was reread in full for batch 92. The route lead derived the constrained global capacity, exact charge complement, relative complete-pole comparison, capacity source reduction and whole-kernel radial trial. One focused helper derived the Dirichlet-to-Neumann curvature, the capacity extension excess and the strict fixed-parameter negative-energy comparison. The full physical charge boundary term, complete open source and both raw/intrinsic lift corrections remain. Only the affected interface was explored; no broad audit of unchanged proofs was performed. Only this unit and temporary resources were used; no other unit, forum or AGENTS2.md was consulted. The Markdown style skill is applied. Only this new note is written by this route; shared metadata and publication remain with the root.
