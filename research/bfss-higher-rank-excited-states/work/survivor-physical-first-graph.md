# Survivor physical first graph

Date: 2026-10-23. Batch: 086. The [entry](../ENTRY.md) was read in full. This note reconstructs the first nonlinear affine spectral graph in the true binary normal chart and estimates the action of the complete physical BFSS Hamiltonian on it. The source is $O_K(R^{-1})$ on an explicit second-order slow and orbit differential graph. The bare normal Yukawa source has size $R^{-1/2}$; the first graph cancels that larger term.

The [nonlinear affine band](survivor-nonlinear-affine-band.md) and the exact binary metric of [multi-child ungauged normal form](multi-child-ungauged-normal-form.md) are accepted inputs. The construction below is a finite polynomial-Gaussian column, $O_K(R^{-5/2})$ from the complete affine spectral band. It is not an exact spectral subspace of the full physical Hamiltonian. The time and spatial localization sources remain explicit, and the estimate does not cover exponentially long survivor crossings.

## Open slow base

Use an annulus and a fixed angular chart

$$
R<r=|C|<2R,\qquad |B|<K,\qquad m=\sqrt{3/2}\,r,
\tag{1}
$$

with $R$ sufficiently large depending on $K$. Write $N_C=e^\perp\otimes\mathfrak f$, where $e$ is the spatial center direction, and use $z\in N_C$. All nine child components are retained. In particular $B_e$ is allowed to be nonzero: the special set $B_e=0$ used in the preceding affine note is not an open slow coordinate domain and cannot by itself support the coefficient functions used here.

Define the affine fiber by the full restricted potential and Yukawa multiplier at $C+B+z$, with kinetic $-\Delta_z/2$. Color parity still gives exactly a quadratic and a nonnegative quartic normal potential. For general bounded $B$, its quadratic matrix and fast frequencies satisfy

$$
\Omega_{\mathrm{aff}}^2=m^2I+O_K(m),\qquad
\Omega_{\mathrm{aff}}=mI+O_K(1),\qquad
|\lambda_{\mathrm f}|=m+O_K(1).
\tag{2}
$$

The $mB_e$ term is retained in (2). The anticommutation shortcut available when $B_e=0$ is not used. The fast ground remains unique and separated because its one-particle matrix differs from the scalar-center matrix by a bounded perturbation. Let $I_q(b)$ denote its product with the exact affine quadratic bosonic ground and the entire neutral identity.

With the notation of the affine-band note,

$$
H_{q,\mathrm{aff}}=H_{\mathrm{exc},\mathrm{aff}}+A_m(b),
\qquad \|A_m(b)\|\le C_K,
\qquad
H_{\mathrm{exc},\mathrm{aff}}\ge(m-C_K)(1-P_q),
\tag{3}
$$

where $A_m$ includes the exact child quartic and neutral Yukawa multipliers. Applying the same min–max argument, using the nonnegative quartic and the linear bound $\|V_Y(z)\|\le C|z|$, gives a nonlinear affine band of rank $2^{32}$ in $[-C_K,C_K]$, with remaining spectrum at least $m-C_K$. This extension requires no quartic relative boundedness assumption.

Its graph remains

$$
X_m=-\frac1{2m}V_YP_q+O_K(m^{-5/2}).
\tag{4}
$$

Indeed, $V_YI_q$ creates one boson and one fast fermion, with total excitation $2m+O_K(1)$, and its neutral commutator is bounded. The residual computation in the affine-band note therefore retains the same $O_K(m^{-3/2})$ source and the same additional gap gain. This explains precisely which part of that proof extends to an open bounded-child base.

## Explicit column and its derivative

Put

$$
J_1=I_q-\frac1{2m}V_YI_q,\qquad
\widehat J=J_1(J_1^*J_1)^{-1/2}.
\tag{5}
$$

The second term is orthogonal to the quadratic ground by bosonic parity. Consequently $J_1^*J_1=I+O_K(R^{-3})$, so (5) is an exact fiber isometry. Its range differs from the nonlinear affine low-band range by $O_K(R^{-5/2})$ in projection norm. The known leading graph coefficient is not recalculated.

For every fixed finite pair of normal multiindices and for $j\le2$, the finite column obeys

$$
\|z^\alpha\partial_z^\beta\nabla_b^j\widehat J\|
\le C_{K,\alpha,\beta,j}
R^{(|\beta|-|\alpha|)/2-j}.
\tag{6}
$$

Here the center derivative is the canonical horizontal derivative for $N_C$, and child derivatives are independent Cartesian derivatives. Smooth local fast-vacuum frames are chosen with their gap-controlled derivatives. To obtain (6), differentiate the normalized Gaussian with covariance $\Omega_{\mathrm{aff}}^{-1}$ and the separated finite Clifford projection. Each base derivative of their dimensionless parameters costs $R^{-1}$; each normal coordinate or derivative costs respectively $R^{-1/2}$ or $R^{1/2}$. The finite polynomial $V_YI_q$ and its Gram normalization preserve the bounds. No parameter derivative of the exact nonlinear spectral projection is required.

The corresponding commutators with the scaled coarse orbit derivative $k=S^{-1/2}\eta$ are also $O_K(R^{-1})$, and their second derivatives are $O_K(R^{-2})$. They include the finite Clifford frame action; the coefficient function's complete $\eta$ derivative is retained separately. No arbitrary orbital covector is replaced by bounded spin.

The affine operator action is

$$
\|H_{\mathrm{aff}}\widehat J-\widehat J A_m\|
\le C_KR^{-3/2}.
\tag{7}
$$

The Gram normalization only adds $O_K(R^{-3})$ through its commutator with the bounded matrix $A_m$. Thus (7) concerns an actual operator-domain column, not only a form-dual source.

## True normal potential

Let $T_b:N_C\to N_b$ be the canonical Kato isometry of the actual normal form, and set $Y=T_bz$. Since $|B|\le K$, its projection geometry gives the two different orders

$$
\|(1-\Pi_C)T_b\|\le C_KR^{-1},\qquad
\|\Pi_CT_b-I_{N_C}\|\le C_KR^{-2}.
\tag{8}
$$

The second bound follows from the polar formula for $T_b$: its $N_C$ block is the positive cosine of the angle between the two normal spaces, whose deviation from the identity is quadratic in that angle. It is essential when the center quadratic potential is compared.

On the full off-block ambient space the center quadratic matrix is $m^2\Pi_C$. Its pullback difference under $T_b$ is therefore $O_K(1)$ by (8). The term linear in $B$ has norm $O_K(m)$ and its pullback changes by $O_K(1)$; the remaining quadratic-in-$B$ matrix is bounded. Hence the complete quadratic normal potentials differ by at most $C_K|z|^2$. The exact quartic and Yukawa differences satisfy, respectively, $C_KR^{-1}|z|^4$ and $C_KR^{-1}|z|$. Altogether,

$$
\left\|
\bigl[V(C+B+T_bz)+F(C+B+T_bz)
-V(C+B+z)-F(C+B+z)\bigr]v
\right\|
\le C_K\left\|
\bigl(|z|^2+R^{-1}|z|+R^{-1}|z|^4\bigr)v
\right\|.
\tag{9}
$$

The fast and neutral multipliers at the base $C+B$ agree exactly. Using (6), (9) contributes $C_KR^{-1}$ on $\widehat J$. This leading geometric quadratic source has not been absorbed into a claimed scalar effective potential.

## Actual kinetic source

Use the exact associated-bundle chart, its full orbit covector $\eta$, and its half-density flattening. Let $D_b$ denote the independent child and canonical horizontal center derivatives. Set

$$
T_{\mathrm{slow},0}=\frac12D_b^*D_b+\frac12k^*k,
\qquad
K_R=T_{\mathrm{slow},0}+A_m(b).
\tag{10}
$$

The connections in (10) act on the full neutral coefficient bundle. In particular $K_R$ retains the child kinetic operator and its exact potential and fermion multipliers; no child eigenstate or spectral cutoff is selected.

For a smooth coefficient $f$ of compact support in (1), let

$$
\mathfrak G_{2,R}(f)
=\sum_{\substack{W\text{ an ordered word in }D_b,k\\0\le |W|\le2}}
\|Wf\|.
\tag{11}
$$

The zero-length word is the identity. Keeping all ordered words makes the definition insensitive to commutators of the nonconstant connection coefficients. This is an explicit differential graph, stronger than a form-energy bound.

In the binary symmetric pair, the exact inverse metric in covectors $(D_b,p_z,k)$ has leading off-diagonal coefficients $G_{bz},G_{bo}=O(|z|/R)$, diagonal deviations $O(|z|^2/R^2)$, and $G_{zo}=O(|z|^2/R^2)$. Its exact divergence form and half-density contribution are used before acting on the column. In particular the scalar density term is $O_K(R^{-2})$. The [physical kinetic source calculation](binary-physical-kinetic-source.md) supplies these operator orders with the full orbit covector retained.

On the finite column, the $bz$ term has size $R^{-1}$ times one slow derivative because $z\partial_z$ is uniformly bounded on its finite Gaussian moments. The $bo$ term costs $R^{-3/2}$ on the mixed slow/orbit graph. The remaining principal, divergence and density terms cost at most $C_KR^{-1}\mathfrak G_{2,R}(f)$. The derivatives of $\widehat J$ in the reference slow operator, estimated by (6), have the same bound. Consequently, if $\widetilde H_3$ denotes the full flattened physical differential operator in the true chart,

$$
\boxed{
\|\widetilde H_3\widehat Jf-\widehat J K_Rf\|
\le C_KR^{-1}\mathfrak G_{2,R}(f)
}
\tag{12}
$$

before the normal cutoff is added. The norm in (12) is taken over $|z|<1$, where the true chart and its differential expression are defined; the full-space operator-domain statement follows after the cutoff below. Equation (12) combines the actual affine source (7), the true normal potential difference (9), and the complete kinetic expression. Its proof has not discarded a gauge-spin, density or mixed kinetic term.

## Physical cutoff and time source

Choose a fixed smooth radial normal cutoff $\chi_f$, equal to one on $|z|\le1/2$ and supported in $|z|<1$. All columns in (5), their finitely many derivatives, and their full local operator actions have Gaussian tails there. Thus the Gram-normalized cutoff column

$$
I_R=\chi_f\widehat J
\bigl(\widehat J^*\chi_f^2\widehat J\bigr)^{-1/2}
\tag{13}
$$

differs from $\widehat J$ by $O_{K,N}(R^{-N})$ in every graph used above, for every fixed $N$. The exact physical map $\mathcal U$ applies $Y=T_bz$, the inverse half-density, and gauge reconstruction. Define

$$
\mathcal J_Rf=\mathcal U I_Rf.
\tag{14}
$$

It is an isometry on the coefficient core, its output has support in the genuine normal tube, and it belongs to the full BFSS operator domain after extension by zero. The coefficient is required to have the usual residual equivariance; the construction is covariant and therefore restricts to the physical gauge-singlet realization. The stronger associated-bundle estimate keeps the full orbit graph throughout.

Equations (12)–(14) prove the concrete physical source estimate

$$
\boxed{
\|H_3\mathcal J_Rf-\mathcal J_RK_Rf\|
\le C_KR^{-1}\mathfrak G_{2,R}(f).
}
\tag{15}
$$

The physical map in (14) realizes the first finite graph. The closeness to the exact affine spectral band does not identify an exact physical band or establish its differentiated graph bounds.

For a time-dependent coefficient and a real physical localization multiplier $\chi(t,X)$, the additional source is exactly

$$
\begin{aligned}
(H_3-i\partial_t)(\chi\mathcal J_Rf)
-\chi\mathcal J_R(K_R-i\partial_t)f
={}&\chi(H_3\mathcal J_R-\mathcal J_RK_R)f\\
&+[H_3,\chi]\mathcal J_Rf-i\dot\chi\mathcal J_Rf,
\end{aligned}
\tag{16}
$$

with the ambient kinetic commutator $[H_3,\chi]=-(\nabla_X\chi)\cdot\nabla_X-(\Delta_X\chi)/2$. If a reconstruction or frame itself is varied in time, $-i\chi\dot{\mathcal J}_Rf$ must additionally be kept; the corresponding coordinate-frame generator belongs in $K_R$. Formula (16) does not declare that term zero for a moving chart.

For a fixed chart and coefficient evolution for which the indicated differential graph and boundary source are integrable, Duhamel comparison costs at most

$$
C_KR^{-1}\int_0^T\mathfrak G_{2,R}(f(t))\,dt
+\int_0^T\|[H_3,\chi]\mathcal J_Rf-i\dot\chi\mathcal J_Rf\|\,dt,
\tag{17}
$$

plus any explicitly retained time-frame source. This is an estimate with a specified source, not a claim that an arbitrary coefficient stays in the bounded-child tube. Even a uniformly bounded graph in (17) only gives $O_K(T/R)$ before localization costs. It does not control the exponentially long odd-crossing window.

The new step is that the first nonlinear graph now has an actual full physical operator action with the larger bare Yukawa source canceled. The leading remaining source includes the true normal quadratic change and slow/fast kinetic coupling. Improving or propagating this source requires further physical dressing and tube control. Neither bounded total energy alone nor the static affine gap supplies those missing estimates. The original positive-point-spectrum assertion remains unresolved, and the new deductions await independent review.
