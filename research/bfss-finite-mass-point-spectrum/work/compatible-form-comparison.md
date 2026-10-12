# Global comparison with a compatibility penalty

## Result

The exact global range reduction can be compared with a closed form on the ordinary direct sum of the core and canonical physical slow spaces. A bounded, explicitly defined compatibility penalty replaces the inverse range metric. At the mass scale this gives a quantitative two-sided comparison of resolvents and continuous spectral probes.

The construction retains the core. It does not turn an approximate eigenvector into a point-spectrum atom, and it does not justify transferring absence of embedded eigenvalues through a norm-resolvent approximation. Its use is to provide a computable global operator, with ordinary form domain and the complete frame connection, for further dynamical work.

The physical inputs are the common-band analysis map and both charge intertwiners in [Common frame connection](common-frame-connection.md). The abstract comparison below is proved here. Written 2026-10-12, thirteenth batch.

## Physical input and ordinary coefficient space

Write $H=H_N\ge0$, $h=q_N$, and $V=D(H^{1/2})$. The physical charges satisfy

$$
h[u]=\frac1{16}\sum_{\alpha=1}^{16}\|Q_\alpha u\|^2.
\tag{1}
$$

Let $F=F_R$ be the common-band analysis map, including the core component and the complete scalar root partition. Its coefficient Hilbert space is

$$
\mathcal K=\mathcal H_N\oplus
\bigoplus_j\mathcal H_{{\rm slow},j}^{\rm phys}.
\tag{2}
$$

The first component contains the retained physical core. Each other component is the full ordinary physical slow Hilbert space for its ordered binary split; coefficients produced by $F$ have the appropriate additional support. Put

$$
A=F^*F\le I,\qquad G=FF^*\le I.
\tag{3}
$$

The coefficient operator $G$ is given by the explicit synthesis and analysis kernels. No inverse of $G$ is used in this note.

The symmetric scalar-frame connection, compressed by the common fast rows, gives sixteen self-adjoint charges $D_\alpha$ on $\mathcal K$. They equal the direct sum of the core charge and the canonical slow charges plus a bounded self-adjoint connection. The common diagonal $W_\alpha$ is retained in the intertwining error, not silently canceled. Define

$$
\ell[\eta]=\frac1{16}\sum_\alpha\|D_\alpha\eta\|^2,
\qquad W=D(\ell).
\tag{4}
$$

This is a closed nonnegative form. Its domain is the ordinary direct-sum form domain, since the connection is bounded. The $D_\alpha$ themselves are not asserted to obey the physical Clifford algebra.

The actual input estimates, uniformly over the number of root charts, are

$$
F:V\longrightarrow W,
\qquad F^*:W\longrightarrow V,
\tag{5}
$$

$$
\begin{aligned}
\left(\frac1{16}\sum_\alpha
\|(D_\alpha F-FQ_\alpha)u\|^2\right)^{1/2}
&\le\kappa h[u]^{1/2}+\alpha_0\|u\|,\\
\left(\frac1{16}\sum_\alpha
\|(Q_\alpha F^*-F^*D_\alpha)\eta\|^2\right)^{1/2}
&\le\kappa\ell[\eta]^{1/2}+\alpha_0\|\eta\|,
\end{aligned}
\tag{6}
$$

where conservative coefficients at $R\ge C_0N^{19/2}$ are

$$
\kappa=CN^{77/4}R^{-3/2},
\qquad \alpha_0=CN^{17}R^{-1}.
\tag{7}
$$

The synthesis estimate is an actual $L^2$ charge-domain estimate. It is stronger than taking the formal adjoint of a map $V\to\mathcal K$, which alone would give only a form-dual statement. Replacing the direct-sum canonical form by (4) in its bound changes only the constant in (7).

The same common-band map obeys the all-form observation estimate

$$
\langle u,(I-A)u\rangle\le a h[u]+b\|u\|^2,
\tag{8}
$$

with

$$
a=\frac{CN^{9/2}}R,\qquad
b=C\left(\frac{N^{9/2}}R+rac{N^{10}}{R^2}
+\frac{N^{57/2}}{R^3}\right).
\tag{9}
$$

This includes both the removed fast-coordinate tail and the common-band cutoff transition. It holds without an eigenstate equation or positive exterior norm.

## Symmetric form comparison

For $u\in V$ and $\eta\in W$, write the two remainders in (6) as $R_\alpha u$ and $S_\alpha\eta$. Expanding the forms and using the Hilbert adjoint $F^*$ gives the exact identity

$$
\ell[Fu,\eta]-h[u,F^*\eta]
=\frac1{16}\sum_\alpha
\left(\langle R_\alpha u,D_\alpha\eta\rangle
-\langle Q_\alpha u,S_\alpha\eta\rangle\right).
\tag{10}
$$

Thus

$$
\begin{aligned}
|\ell[Fu,\eta]-h[u,F^*\eta]|
\le{}&2\kappa h[u]^{1/2}\ell[\eta]^{1/2}\\
&+\alpha_0\bigl(\|u\|\ell[\eta]^{1/2}
+h[u]^{1/2}\|\eta\|\bigr).
\end{aligned}
\tag{11}
$$

Fix a reference energy $\lambda>0$ and use the shifted form norms

$$
\|u\|_{h,\lambda}^2=h[u]+\lambda\|u\|^2,
\qquad
\|\eta\|_{\ell,\lambda}^2=\ell[\eta]+\lambda\|\eta\|^2.
$$

Then (11) is bounded by

$$
\beta\|u\|_{h,\lambda}\|\eta\|_{\ell,\lambda},
\qquad
\beta=2\kappa+2\alpha_0/\sqrt\lambda.
\tag{12}
$$

Only a form comparison is used below. Neither a second derivative of a localized physical vector nor an $L^2$ Hamiltonian residual is required.

## Compatibility penalty

For $t>0$, define a closed nonnegative form on the same ordinary domain $W$ by

$$
\boxed{\quad
\ell_t[\eta]=\ell[\eta]+t\langle\eta,(I-G)\eta\rangle,
\qquad L_t\text{ its associated operator}.
\quad}
\tag{13}
$$

The penalty is bounded for each $N,R,t$. Its meaning is exact:

$$
\langle\eta,(I-G)\eta\rangle
=\|\eta\|^2-\|F^*\eta\|^2.
\tag{14}
$$

It penalizes coefficient norm that disappears on physical synthesis. For a pure core coefficient, its diagonal part is $t\rho_1^2$; the full penalty also includes the explicit core-channel and cross-chart terms. The core has not been eliminated or replaced by an assumed spectral gap.

Put

$$
\delta=a\lambda+b.
\tag{15}
$$

Functional calculus for $0\le A\le I$ and (8) give

$$
\begin{aligned}
\|(I-G)^{1/2}Fu\|^2
&=\langle u,A(I-A)u\rangle\\
&\le ah[u]+b\|u\|^2
\le\frac\delta\lambda\|u\|_{h,\lambda}^2.
\end{aligned}
\tag{16}
$$

It follows that

$$
\begin{aligned}
|\ell_t[Fu,\eta]-h[u,F^*\eta]|
\le \epsilon_t\|u\|_{h,\lambda}\|\eta\|_{\ell_t,\lambda},
\qquad
\epsilon_t=\beta+\sqrt{t\delta/\lambda}.
\end{aligned}
\tag{17}
$$

The norm terms at energy $\lambda$ intertwine exactly because $F^*$ is the Hilbert adjoint. The second term in $\epsilon_t$ is the complete cost of the compatibility penalty on the physical image.

## Resolvent theorem

Let

$$
R_H=(H+\lambda)^{-1},\qquad R_t=(L_t+\lambda)^{-1}.
$$

Applying (17) to the weak resolvent solutions $R_Hf$ and $R_tg$ yields

$$
\boxed{\quad \|FR_H-R_tF\|\le\epsilon_t/\lambda.\quad}
\tag{18}
$$

Indeed their shifted form norms are at most $\lambda^{-1/2}\|f\|$ and $\lambda^{-1/2}\|g\|$, and their weak equations turn the form difference into the matrix element of the left side. Taking adjoints gives the corresponding reverse intertwining.

There are also two genuine resolvent comparisons, one on each original Hilbert space:

$$
\boxed{
\begin{aligned}
\lambda\|R_H-F^*R_tF\|&\le\sqrt\delta+\epsilon_t,\\
\lambda\|R_t-FR_HF^*\|&\le\tfrac12\sqrt{\lambda/t}+\epsilon_t.
\end{aligned}}
\tag{19}
$$

For the first, insert

$$
R_H-F^*R_tF=(I-A)R_H+F^*(FR_H-R_tF).
$$

Since $(I-A)^2\le I-A$, (8) and spectral calculus give

$$
\begin{aligned}
\|(I-A)R_H\|^2
&\le a\sup_{E\ge0}\frac E{(E+\lambda)^2}
+b\sup_{E\ge0}\frac1{(E+\lambda)^2}\\
&\le\frac{a}{4\lambda}+\frac b{\lambda^2}
\le\frac\delta{\lambda^2}.
\end{aligned}
$$

For the second, $t(I-G)\le L_t$ as forms and $(I-G)^2\le I-G$. Hence

$$
\|(I-G)R_t\|^2
\le t^{-1}\sup_{E\ge0}\frac E{(E+\lambda)^2}
=\frac1{4t\lambda}.
$$

Combine this with

$$
R_t-FR_HF^*=(I-G)R_t+F(F^*R_t-R_HF^*).
$$

When $0<\delta\le1$, the choice

$$
\boxed{\quad t=\lambda\delta^{-1/2}\quad}
\tag{20}
$$

balances loss of synthesized norm against the penalty cost. Equations (18)--(19) then give

$$
\boxed{
\begin{aligned}
\lambda\|FR_H-R_tF\|&\le\beta+\delta^{1/4},\\
\lambda\|R_H-F^*R_tF\|&\le\beta+2\delta^{1/4},\\
\lambda\|R_t-FR_HF^*\|&\le\beta+\tfrac32\delta^{1/4}.
\end{aligned}}
\tag{21}
$$

The operator $L_t$ is fixed after choosing the reference scale $\lambda$. It does not change with the spectral parameter inside a chosen window of that scale. This differs from the exact energy-dependent quotient pencil in [Global physical frame reduction](global-frame-reduction.md).

## Mass scale

Take $\lambda=N^{-1}$ and $t$ from (20). The proved coefficients give

$$
\begin{aligned}
\beta&\le C\left(N^{77/4}R^{-3/2}+N^{35/2}R^{-1}\right),\\
\delta&\le C\left(N^{9/2}R^{-1}+N^{10}R^{-2}
+N^{57/2}R^{-3}\right).
\end{aligned}
\tag{22}
$$

In particular, $R/N^{35/2}\to\infty$ makes every right side in (21) tend to zero. For $R=N^p$, $p>35/2$, one may use the explicit error

$$
C\left(
N^{77/4-3p/2}+N^{35/2-p}
+N^{9/8-p/4}+N^{5/2-p/2}+N^{57/8-3p/4}
\right).
\tag{23}
$$

Thus the physical Hamiltonian and the penalized ordinary coefficient operator have close resolvents after mass-scale normalization, in both directions of (21). The result covers the entire physical Hilbert space and every rotation type; it does not premise a nonzero exterior component.

For an exact physical eigenvector $H\Psi=\varepsilon\Psi$ with $\varepsilon\le B_0\lambda$, let $\eta=F\Psi$. Equations (8), (16), and (17) imply

$$
\begin{aligned}
\|\eta\|^2&\ge
\bigl(1-\max\{1,B_0\}\delta\bigr)\|\Psi\|^2,\\
t\langle\eta,(I-G)\eta\rangle
&\le\max\{1,B_0\}\lambda\sqrt\delta\,\|\Psi\|^2,\\
\|(L_t+\lambda)^{-1/2}(L_t-\varepsilon)\eta\|
&\le\epsilon_t\sqrt{\varepsilon+\lambda}\,\|\Psi\|.
\end{aligned}
\tag{24}
$$

The last expression is interpreted in the form dual and uses no additional Hamiltonian-domain assumption on $\eta$. Conversely, any coefficient vector with $\ell_t[\eta]\le B_0\lambda\|\eta\|^2$ satisfies

$$
\|F^*\eta\|^2\ge
\left(1-B_0\sqrt\delta\right)\|\eta\|^2.
\tag{25}
$$

Consequently low-energy coefficient norm cannot hide entirely in incompatible or mutually canceling chart components. The actual synthesis domain in (5) is essential to this interpretation.

## Spectral scope

Equation (21) also transfers every fixed continuous spectral probe of the normalized operators that vanishes at infinity. To see this directly, first take a polynomial in $(1+x)^{-1}$ with zero constant term. Resolvent telescoping uses (18), while the two synthesis comparisons use (19). Such polynomials uniformly approximate $C_0([0,\infty))$: under $y=(1+x)^{-1}$ they are polynomials on $[0,1]$ vanishing at zero. Contractivity of $F$ controls the uniform approximation errors. Therefore, for every fixed $f\in C_0([0,\infty))$,

$$
\begin{aligned}
\|f(H/\lambda)-F^*f(L_t/\lambda)F\|&\longrightarrow0,\\
\|f(L_t/\lambda)-Ff(H/\lambda)F^*\|&\longrightarrow0
\end{aligned}
\tag{26}
$$

at the stated rank-dependent radius scale.

Singleton spectral projections are not such continuous probes. Embedded atoms can disappear under arbitrarily small resolvent perturbations, as the explicit extraction example in [Point-spectrum retention](eigenstate-extraction.md) demonstrates. Neither (21), (24), nor (26) proves that $L_t$ or $H_N$ has or lacks an exact positive atom. A further on-shell, propagation, or exact-kernel argument is required.

The new concrete object is $L_t$: canonical physical slow charges, an explicit bounded symmetric geometric connection, and an explicit bounded compatibility penalty, all on an ordinary form domain. It retains a soft-confined core and cross-chart integral terms. Understanding those dynamics, rather than establishing abstract self-adjointness or discarding the range constraints, is the remaining global task.
