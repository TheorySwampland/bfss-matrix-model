# Stopped cross-cut kernel

## Result

The finite first-cut connection from [Stopped first-cut source](stopped-first-cut-source.md) is

$$
K_{cd,\alpha}=P_cC_{cd,\alpha}P_d^*,
\qquad C_{cd,\alpha}=-i\,c_\alpha(\beta_{cd}),
\qquad \beta_{cd}=r_d\,dr_c-r_c\,dr_d,
\tag{1}
$$

where every $P_c=H_c\Gamma_c$ is the original extraction with its actual suffix. This note proves two comparisons for these genuine different-cut blocks.

* For two cuts on the same axis, an admissible common three-block refinement has an exact scalar cross Gram kernel. Keeping every original scalar amplitude and fast gate, its difference from a common frozen-line kernel has weight three-halves and its retained derivative has weight five-halves. Its contribution to (1) therefore has weight five-halves. On a common plateau the actual retained diagonals also agree, after the original phase transition, modulo a five-halves source on the ordinary canonical graph domain.
* For different axes, a Kato direct rotation aligns their finite fermion color decompositions on the original connection support. Inserting only this finite-dimensional rotation changes (1) by an operator with five-halves weights at both ends. The orbital coordinate kernel, original Gaussians and original phases remain in the aligned term.

These statements use no discrete stopped-child spectrum and no separation from $H_s=q^2$. They close specific kernel, phase and diagonal errors. They do not prove that every original overlap has an admissible common refinement, or that the retained scalar connection and every different-axis orbital kernel satisfy the full stopped-band criterion.

Throughout, $P_N$ denotes an allowed polynomial rank constant, with the original fixed exterior and collar parameters included. All radius comparisons refer to actual marked components. A weight estimate for a new error does not authorize a change to an original extraction.

## Common same-axis chart

Let $c=(e,h)$ and $d=(e,k)$, $h<k$, and use the ordered color blocks

$$
A=\{1,\ldots,h\},\qquad
B=\{h+1,\ldots,k\},\qquad
C=\{k+1,\ldots,n\}.
\tag{2}
$$

The two refinement orders are

$$
T=(A\mid BC)\text{ followed by }(B\mid C),
\qquad
U=(AB\mid C)\text{ followed by }(A\mid B).
\tag{3}
$$

Work first on a buffered region where both original two-step maps are defined with their original collars, and where all the needed common fast sections are in their simple regions. Require the macroscopic child-gap conditions needed for the output-refinement result in [Stopped first-cut source](stopped-first-cut-source.md#macroscopic-gap-capture-on-a-stopped-band) when that result is invoked. In particular, a scalar first-cut overlap alone is not used to verify a child collar. A fixed additional localization used to describe this region must have the inherited first-derivative budget; it is a proof localization, not a replacement forest partition.

Both orders have exactly the same fine axial slice. Write

$$
X=b+t,\qquad
b\in\mathfrak k^9,\qquad
t=(t_{AB},t_{AC},t_{BC}),\qquad t_e=0,
\tag{4}
$$

with $\mathfrak k$ the three-block diagonal algebra, including the block centers. Native Jacobi center coordinates are identified by their fixed trace-metric orthogonal transformation. There is no retained-coordinate displacement in this identification.

The half-densities agree exactly. At a fine block-diagonal $b_e$, the cross-block determinant for $A\mid BC$ factors into the $AB$ and $AC$ determinants. Multiplying by the $BC$ determinant gives the same product as $AB\mid C$ followed by $A\mid B$. Disintegration of the ordered color-flag quotient gives the same measure. Use one fine ordered flag and one even graded regrouping convention for the fermions. These facts identify the two two-step synthesis maps as fiber multiplication over the same retained $b$, rather than as kernels between displaced slow variables.

Denote their exact real scalar amplitudes by $A_T(b,t)$ and $A_U(b,t)$. They include all original collars, common-band cutoffs and fast gates. For example,

$$
\begin{aligned}
A_T(b,t)
={}&\zeta_{A\mid BC}(t_{AB},t_{AC})\,
\zeta_{B\mid C}(t_{BC})\\
&\times[\vartheta\sigma]_{A\mid BC}(b+t_{BC})
[\vartheta\sigma]_{B\mid C}(b),
\end{aligned}
\tag{5}
$$

with all spectator dependence and original stage radii understood. The formula for $A_U$ uses $t_{AB}$ as the descendant fast variable. In particular, the ancestor cutoff in (5) is not silently evaluated at $t_{BC}=0$.

The normalized nested fast sections are

$$
\begin{aligned}
\Phi_T(b,t)&=
\chi_{A\mid BC}(b+t_{BC};t_{AB},t_{AC})
\chi_{B\mid C}(b;t_{BC}),\\
\Phi_U(b,t)&=
\chi_{AB\mid C}(b+t_{AB};t_{AC},t_{BC})
\chi_{A\mid B}(b;t_{AB}).
\end{aligned}
\tag{6}
$$

Both have even total fast fermion parity. The actual maps are

$$
(L_Tv)(b,t)=A_T(b,t)\Phi_T(b,t)v(b),
\qquad
(L_Uv)(b,t)=A_U(b,t)\Phi_U(b,t)v(b).
\tag{7}
$$

These are the original composite lifts on the region under consideration; no normalization of their scalar amplitudes is made.

## Frozen line and original phase

Freeze only the descendant fast variable in each ancestor section in (6), and call the resulting products $\Phi_T^0$ and $\Phi_U^0$. At the resulting three-block diagonal background, the selected frozen charges and the common frozen Hamiltonian factor over

$$
\operatorname{Hom}(A,B)\oplus
\operatorname{Hom}(A,C)\oplus
\operatorname{Hom}(B,C).
\tag{8}
$$

The factors are exact even when the retained matrices inside $A,B,C$ do not commute. This follows directly from the frozen linear phase-to-fermion symbol in [Ordered fast line](block-fast-line.md): each $\Delta_i$ preserves these pair spaces. The common Hamiltonian is the sum of their Hamiltonians. On the stated common simple region, the product ground line is therefore the same in both associations.

Retain the phase

$$
\lambda(b)=\langle\Phi_T^0(b),\Phi_U^0(b)\rangle_f,
\qquad
\Phi_U^0=\lambda\Phi_T^0,
\qquad |\lambda|=1.
\tag{9}
$$

The sections in (9) are the original common sections. Their phases were fixed by the selected-reference transport and positive-overlap normalization in [Ordered line connection](block-line-connection.md#equivariant-phase) and [Smooth common fast band](common-fast-band.md). The two block-center homotopies need not coincide. Thus (9) is not replaced by $\lambda=1$. The established first two section derivatives give

$$
|d\lambda|\le P_N\Omega^{-1},
\qquad |d^2\lambda|\le P_N\Omega^{-2}
\tag{10}
$$

on the buffered common region. A fixed phase convention changes all sixteen comparisons by the same unitary multiplier.

The section Taylor estimate is

$$
\begin{aligned}
\|\Phi_V-\Phi_V^0\|_f&\le P_N\Omega^{-3/2},\\
\|d_b(\Phi_V-\Phi_V^0)\|_f&\le P_N\Omega^{-5/2},
\qquad V=T,U.
\end{aligned}
\tag{11}
$$

The same estimates hold with any fixed fast oscillator moment needed below. Indeed, the ancestor section changes by its first parameter derivative, of size $P_N\Omega^{-1}$, times the descendant fast coordinate. Its original Gaussian first moment is $P_N\Omega^{-1/2}$. Differentiating that Taylor difference uses the second parameter derivative, of size $P_N\Omega^{-2}$, and differentiating the descendant section costs another $P_N\Omega^{-1}$. The original fast gates keep the Taylor segment in the buffered simple region. One can extend the normalized section outside that gate by a normalized interpolation to its frozen section; the interpolation is legitimate because their overlap is uniformly close to one there. Gaussian tails make the chosen extension irrelevant to every stated finite inverse-power estimate. No derivative of the original gap profiles beyond their accepted first-derivative bounds enters (11).

## Exact scalar Gram and connection kernel

Equations (4)--(7) give an exact multiplication operator,

$$
L_T^*L_U=M_\mu,
\qquad
\mu(b)=\int A_TA_U
\langle\Phi_T(b,t),\Phi_U(b,t)\rangle_{\rm fast\ fermion}\,dt.
\tag{12}
$$

It acts as the identity on the retained fermions. Define the real overlap amplitude

$$
m(b)=\int A_T(b,t)A_U(b,t)|\Phi_T^0(b,t)|^2\,dt.
\tag{13}
$$

This retains the full original amplitudes at their original arguments. In particular, $m$ is not set equal to one. From (11), Cauchy--Schwarz, and the original first-derivative amplitude budget,

$$
\boxed{
\|\Omega^{3/2}(\mu-\lambda m)\|_\infty
+\|\Omega^{5/2}d_b(\mu-\lambda m)\|_\infty
\le P_N.
}
\tag{14}
$$

For the derivative bound, differentiate the difference of the integrands in (12) and $\lambda$ times (13). A differentiated amplitude contributes $P_N\Omega^{-1}$ times the undifferentiated section difference in (11). A differentiated frozen section has the same additional inverse power, and the differentiated difference is the second line of (11). This argument also applies with weak derivatives at the original scalar-profile interfaces.

There is an exact parity simplification for the first-cut connection. In the fine slice, the principal symbol of a physical scalar commutator has the form

$$
U_{\rm fine}\,c_\alpha(\beta)\,U_{\rm fine}^*
=c_{s,\alpha}(\beta_b(b,t))
+\text{a term odd in total fast fermion parity}.
\tag{15}
$$

Here $\beta_b$ is the retained component of the original one-form in the common fine coordinates. Eliminating off-block axial momentum with the fine Gauss equation produces corrections carrying one off-block fermion; density and orbit-spin zeroth-order terms commute with a scalar multiplier. This proves (15) also for the additional three-block $[t,p_t]_{\mathfrak n}$ term. Since both sections in (6) are even, the odd part has zero contraction exactly.

Consequently the genuine refined block of (1) obeys

$$
\begin{aligned}
L_T^*C_{cd,\alpha}L_U
&=-i\int A_TA_U
\langle\Phi_T,\Phi_U\rangle\,
c_{s,\alpha}(\beta_{cd,b}(b,t))\,dt\\
&=-i\lambda\int A_TA_U|\Phi_T^0|^2
c_{s,\alpha}(\beta_{cd,b}(b,t))\,dt
+E_{TU,\alpha},\\
\|\Omega^{5/2}E_{TU,\alpha}\|_\infty&\le P_N.
\end{aligned}
\tag{16}
$$

The last estimate is the first line of (11) multiplied by the original critical bound $|\beta_{cd,b}|\le P_N\Omega^{-1}$. The integral in the last line retains the original one-form. No Hessian bound at an internal spectral collision, and no replacement of $\beta_{cd,b}(b,t)$ by $\beta_{cd,b}(b,0)$, is needed. Actual common suffixes preserve this five-halves error by their established weighted analysis and synthesis bounds.

Equation (16) closes the actual same-axis fast-section mismatch in the first-cut source. Its leading term is still an explicitly phase-weighted scalar connection on the common retained product.

## Actual diagonal on a common plateau

There is a stronger comparison where the original scalar collars and common-band factors for both orders equal one on their fast-gate support. The gates themselves remain present. Their removed tails have arbitrary finite inverse powers by the original Gaussian moment estimates.

First use the normalized nested isometry $J_Vv=\Phi_Vv$, $V=T,U$, with the harmless extension described after (11). Its normalization is exact: integrate the normalized ancestor section for each descendant fast coordinate, then integrate the normalized descendant section. The literal gated $L_V$ is not an isometry; it is restored below.

Let $\mathfrak n$ be the sum of the three off-block pair spaces. The fine Gauss equation is schematically, with its original operator ordering,

$$
p_e^{\mathfrak n}
=-K_e^{-1}\left\{
\sum_{i\ne e}\left(
[b_i,p_i^{\mathfrak n}]
+[t_i,p_i^{\mathfrak k}]
+\operatorname{pr}_{\mathfrak n}[t_i,p_i^{\mathfrak n}]
\right)
+G_{\rm spin}^{\mathfrak n}\right\},
\qquad K_e=\operatorname{ad}(b_e)|_{\mathfrak n}.
\tag{17}
$$

Upon multiplication by the axial off-block fermion, all three differential groups in (17) are odd in total fast fermion parity. The extra three-block $t\,p_t$ term therefore causes no diagonal derivative error. For an off-block $w$, the spin generator $G_{\rm spin}(w)$ contains either one fast and one retained fermion, or two fast fermions. There is no two-retained-fermion term since $[\mathfrak k,\mathfrak k]\subset\mathfrak k$. Its even contribution after axial multiplication consists of two fast fermions and one retained fermion, including the contractions produced by symmetric ordering.

The potential splits into the unchanged canonical retained charge, odd fast terms, and

$$
-\sum_{i<j}\theta_{\mathfrak k}\gamma^{ij}
\operatorname{pr}_{\mathfrak k}[t_i,t_j].
\tag{18}
$$

The positive half-density depends only on $b_e$. Its derivative and the spin ordering have size $P_N/g$, where every relevant fine gap is at least $c_N\Omega$. Thus the entire even-fast remainder $\mathcal R^{\rm ev}_\alpha$ contains only the quadratic-fast multiplier (18) and critical spin/density multipliers. It contains no retained or fast derivative. This extends the binary parity decomposition in [Ordered line remainder row](block-line-row.md#exact-coefficient) to this fine three-block slice. On the sections and Taylor differences used in (11), its fixed Gaussian-moment bound is

$$
\|\mathcal R^{\rm ev}_\alpha\Phi_V^0\|_f\le P_N\Omega^{-1},
\qquad
\|\mathcal R^{\rm ev}_\alpha(\Phi_V-\Phi_V^0)\|_f
\le P_N\Omega^{-5/2}.
\tag{19}
$$

All odd terms have zero contraction even when they differentiate the nested section. Therefore

$$
\begin{aligned}
J_V^*T_\alpha J_V&=T_{s,\alpha}+W_{V,\alpha},\\
W_{V,\alpha}
&=-i\,c_{s,\alpha}(\langle\Phi_V,d_b\Phi_V\rangle_f)
+\langle\Phi_V,\mathcal R^{\rm ev}_\alpha\Phi_V\rangle_f.
\end{aligned}
\tag{20}
$$

This is the retained diagonal of the actual nested normalized section, not just of its frozen model. In particular, the possibly large canonical internal potential has coefficient exactly one. It never has to be bounded against a three-halves section difference.

Write $W_{V,\alpha}^0$ for (20) with $\Phi_V^0$. Expanding the Berry difference uses $\delta\Phi\,d\Phi^0$, $d\delta\Phi$ and $\delta\Phi\,d\delta\Phi$; (11) bounds them by $P_N\Omega^{-5/2}$. Equation (19) gives the same bound for the static difference. Hence, simultaneously for all sixteen charges,

$$
\boxed{
\|\Omega^{5/2}(W_{V,\alpha}-W_{V,\alpha}^0)\|_\infty
\le P_N.
}
\tag{21}
$$

The zero sections have the exact phase covariance

$$
T_{s,\alpha}+W_{U,\alpha}^0
=M_\lambda^*(T_{s,\alpha}+W_{T,\alpha}^0)M_\lambda.
\tag{22}
$$

For example, their Berry terms differ by $-i\bar\lambda c_{s,\alpha}(d\lambda)$. Thus (21)--(22) give

$$
\boxed{
M_\lambda(T_{s,\alpha}+W_{U,\alpha})M_\lambda^*
-(T_{s,\alpha}+W_{T,\alpha})
=D_{TU,\alpha},
\quad
\|\Omega^{5/2}D_{TU,\alpha}\|_\infty\le P_N.
}
\tag{23}
$$

The critical derivative of the original phase cancels covariantly; it is not incorrectly estimated as a five-halves multiplier by itself.

To restore the original fast gates, put $M_V=L_V^*L_V$ on the common plateau. Then $M_V-1$ and its retained derivative have arbitrary fixed inverse powers. The symmetric principal term of $L_V^*T_\alpha L_V$ is $(M_VT_{s,\alpha}+T_{s,\alpha}M_V)/2$, not $T_{s,\alpha}$. Its difference from $T_{s,\alpha}$, the differentiated gate term, and the changed remainder expectations have five-halves source norm on the already available ordinary canonical graph domain. This uses Gaussian tails and the ordinary graph norm; it assumes no extra radius moment of the coefficient. Thus (23) is also a source comparison for the original gated retained diagonals on this plateau.

There is a related scalar-kernel check. Set $e=\mu-\lambda m$. Since $e$ is scalar on the common canonical product, its commutator with the full retained charge is exactly

$$
[T_{s,\alpha},M_e]=-i\,c_{s,\alpha}(d_be),
\qquad
\|\Omega^{5/2}[T_{s,\alpha},M_e]\|\le P_N.
\tag{24}
$$

The internal potential commutes with $e$. On the common plateau $m-1$ and $dm$ are rapidly decreasing gate-tail terms. Equations (14), (21)--(24) show that the actual Gram intertwining error for the two retained diagonal charges is a five-halves source. Outside that plateau the exact $m$ and the integral in (16) must be kept.

These regions are not empty artificial hypotheses. On a same-axis scalar three-block configuration one can put the earlier root gap strictly in its original transition $1<t_h<2$ and the later gap well above that scale. Both descendant gaps then obey their original collars after a sufficiently large common rescaling, and every common fast ground energy is zero. The first-cut connection (the original expression (28) in [Stopped first-cut source](stopped-first-cut-source.md)) is nonzero on this transition. Buffered neighborhoods retain both the common plateaus and a nontrivial first-cut source. This example does not establish coverage of arbitrary overlaps with noncommuting large children.

## Different-axis finite color alignment

Now take $c=(e,h)$, $d=(f,k)$ with $e\ne f$. The nonnegative original amplitudes have weak derivative zero almost everywhere on their own zero sets. Hence the nonzero support of $\beta_{cd}$ lies, up to a null set, where both original first cuts are active. Their flat profiles give

$$
g_c(X),g_d(X)\ge s(X)
=\frac{r_{\rm anc}(X)}{16n^{3/2}}
\ge a_N\Omega(X).
\tag{25}
$$

Use the original $c$ slice $X=b+t_c$, with $|t_c|\le2$. Let $\Pi_c$ be its fixed color projection, and set

$$
Q=\mathbf1_{\text{lower }k}(X_f),
\qquad Q_0=\mathbf1_{\text{lower }k}(b_f).
\tag{26}
$$

Weyl's inequality and the original sufficiently large exterior floor give

$$
g_k(b_f)\ge g_d(X)-2\|t_{c,f}\|_{\rm op}
\ge \tfrac12a_N\Omega.
\tag{27}
$$

Since $b_f$ is $c$-block diagonal, $Q_0$ commutes exactly with $\Pi_c$. The four products of $\Pi_c,1-\Pi_c$ with $Q_0,1-Q_0$ define orthogonal color sectors. Their ranks are locally constant on the gapped region. Splitting by the finitely many ranks is allowed as a measurable decomposition; no derivative of a rank-sector indicator is introduced. The inherited $f$ gaps do not by themselves verify the smaller-rank original child collars.

The cross-block Sylvester estimate gives

$$
\|Q-Q_0\|_{\rm HS}
\le\frac{\sqrt2\,\|t_{c,f}\|_{\rm HS}}
{g_d(X)-\|t_{c,f}\|_{\rm op}}
\le P_N\frac{|t_c|}{\Omega}.
\tag{28}
$$

Define the Kato direct rotation and its finite fermion lift by

$$
\begin{aligned}
A&=Q_0Q+(1-Q_0)(1-Q),\\
V&=A[I-(Q-Q_0)^2]^{-1/2},\qquad VQV^*=Q_0,\\
S_{cd}&=\exp\bigl(\rho_*(\log V)\bigr).
\end{aligned}
\tag{29}
$$

The principal logarithm is unambiguous near the identity. The finite color-fermion generator bound from [Spectral tree frame](tree-frame.md) yields

$$
\|V-I\|+\|\log V\|_{\rm HS}\le P_N\frac{|t_c|}{\Omega},
\qquad
\|S_{cd}-I\|\le P_N\frac{|t_c|}{\Omega}.
\tag{30}
$$

This lift is even, unitary, gauge equivariant and common to all sixteen charges. It aligns the finite fermion color decompositions exactly. Extend it measurably by the identity off a neighborhood of the original connection support. Only a multiplication insertion is used, so this extension creates no derivative source.

Keep the full original orbital and Gaussian kernel and define

$$
\begin{aligned}
\widetilde K_{cd,\alpha}&=P_cC_{cd,\alpha}S_{cd}P_d^*,\\
E_{cd,\alpha}&=P_cC_{cd,\alpha}(1-S_{cd})P_d^*,\\
K_{cd,\alpha}&=\widetilde K_{cd,\alpha}+E_{cd,\alpha}.
\end{aligned}
\tag{31}
$$

The middle multiplier is bounded by $P_N|t_c|/\Omega^2$. The original $c$ Gaussian has first moment at most $P_N\Omega^{-1/2}$. Fiber Cauchy--Schwarz, followed by the original weighted suffix estimates, therefore proves

$$
\boxed{
\|\Omega_c'^{5/2}E_{cd,\alpha}\|
+\|E_{cd,\alpha}\Omega_d'^{5/2}\|
\le P_N.
}
\tag{32}
$$

For the second bound, with $M=C_{cd,\alpha}(1-S_{cd})$, factor

$$
E_{cd,\alpha}\Omega_d'^{5/2}
=(P_cM\Omega^{5/2})
(\Omega^{-5/2}P_d^*\Omega_d'^{5/2}).
\tag{33}
$$

The first factor uses the same $c$ Gaussian moment, and the second is the adjoint of the original weighted $d$ analysis. This proves the second direction without exchanging a column norm for an unrelated row norm. For each unordered cut pair choose one orientation in (31) and set its opposite block to its adjoint. The original connection remains self-adjoint, and (32) controls the output error in both directions. The finite first-cut sum costs only a polynomial rank factor.

No orbital pullback, scalar amplitude, half-density or common phase has been replaced by $S_{cd}$. In particular, (31) does not identify the two complete extraction maps.

## Remaining orbital displacement

The full path $X_\tau=V_\tau XV_\tau^*$, $V_\tau=\exp(\tau\log V)$, is a pure gauge transformation. For an arbitrary original physical synthesis vector $\phi=P_d^*\xi_d$, complete covariance gives

$$
\rho(V_\tau)^*\phi(X_\tau)=\phi(X).
\tag{34}
$$

It does not produce a nontrivial small translation of the coefficient while the other parts of the kernel stay fixed.

The genuine displacement after color alignment can nevertheless be located. Put

$$
B=\operatorname{pinch}_{\Pi_c,Q_0}X,
\qquad
u=\operatorname{off}_{Q_0}b,
\qquad X=B+u+t_c.
\tag{35}
$$

On the original two-gate support, (30) and $|X|\le P_N\Omega$ give $|u|\le |t_d|+P_N|t_c|$. The direct-rotation generator $Z=\log V$ is off diagonal relative to $Q_0$, so $\operatorname{pinch}_{Q_0}[Z,B]=0$. Expanding the exact conjugation with an integral remainder yields

$$
\begin{aligned}
b_d'&:=\operatorname{pinch}_{Q_0}(VXV^*)
=B+\operatorname{pinch}_{Q_0}t_c+\mathcal E,\\
|\mathcal E|&\le
P_N\frac{|t_c|(|t_c|+|t_d|)}{\Omega}.
\end{aligned}
\tag{36}
$$

The linear term is the collection of color pairs cut by $c$ but retained inside a $d$ child. It is a genuine input internal coordinate. A further common pinching removes that term and leaves the quadratic displacement in (36), but that operation is a new reduction of variables. Replacing $\xi_d(B+\tau\operatorname{pinch}_{Q_0}t_c)$ by its value at $\tau=0$ would require a trace of an arbitrary $L^2$ internal input. The original maps do not supply this trace.

For the same reason, calling this internal displacement a divergence does not place it in the stopped propagation current: that criterion uses divergence in the output free centers. Equations (34)--(36) identify the missing common fast variable without claiming a new divergence estimate. An actual admissible auxiliary extraction is still needed before this part of the kernel can be reduced further.

## Stopped source consequence

Every five-halves error proved above has the required two stopped-band numerator bounds. For an actual stopped product, put $P_I=\mathbf1_I(H_s)$, $I\subset(a,b)$, $0<a<b<\infty$, and let $\zeta$ be its unchanged free-center radius. Since $\zeta$ commutes with $H_s$ and the stopped charges, the argument of [Stopped first-cut source, equation (29)](stopped-first-cut-source.md#stopped-band-scope) gives

$$
\begin{aligned}
\left\|\zeta^{5/2}\frac1{16}\sum_\alpha
(S_\alpha+q\Gamma_\alpha^R)P_I e_\alpha\right\|
&\le(\sqrt b+q)\|\Omega'^{5/2}e\|_{\rm rms},\\
\left(\sum_j\left\|\zeta^{3/2}\frac1{16}\sum_\alpha
c_{\alpha j}P_Ie_\alpha\right\|^2\right)^{1/2}
&\le C_NR^{-1}\|\Omega'^{5/2}e\|_{\rm rms}.
\end{aligned}
\tag{37}
$$

No output spectral projection is moved through a cross-cut kernel. For a gated diagonal error, the right side is controlled by the ordinary canonical graph norm as specified after (23).

The new closed contributions are the same-axis section-mismatch source (16), the same-axis phase and diagonal mismatch on a common plateau (23)--(24), and the different-axis finite-color mismatch (32). The original finite first-cut connection still contains the explicit leading integral in (16), scalar transition regions outside the common plateau, and the orbital kernel retained in (31). Covering these regions with the original admissible refinements, and comparing the remaining different-axis diagonal and Gaussian terms, are not established here. Consequently this note does not assert full positive-band propagation or a resolution of the spectral-existence question.

The [forty-ninth-batch common refinement](stopped-common-refinement.md) establishes actual fixed-radius auxiliary common coverage, the bounded-right-module three-halves reconstruction bound, and insertion of both endpoint extractions with the required source weights. On matching-leaf blocks it also derives an orbital current with an $\Omega^3$ weight and closes its internal divergence after stopped-band filtering. Retained products of different dimensions, the original free-center current, and the remaining phase, scalar and diagonal comparison remain open.
