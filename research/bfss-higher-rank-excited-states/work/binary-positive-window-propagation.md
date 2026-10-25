# Binary positive window propagation

Date: 2026-10-25. Batch: 104. The [entry](../ENTRY.md) and current next step 2 were read fully. The exact moving-force model with its complete child space now has a propagated positive point window. For a fixed finite window, bounded initial center kinetic energy and the actual coefficient $a_R(C)=m(C)^{-5}$ outside a smooth inner cutoff, its full evolution differs from the finite-window evolution by

$$
\boxed{
\left\|e^{-itH_R}f-U_{W,R}(t)f\right\|
\le C_W\bigl(R^{-9/2}+|t|R^{-11/2}\bigr)
\bigl(\|f\|+\|p_Cf\|\bigr),
\qquad Pf=f.
}
\tag{1}
$$

In particular the norm error and complete off-window leakage are $O_T(R^{-1/2})$ on $|t|\le TR^5$, and tend to zero on every $|t|=o(R^{11/2})$ for a bounded initial kinetic family. The complement contains the entire continuous child spectrum and every omitted point state. Its full unbounded diagonal force perturbation and all repeated returns are retained in the exact evolution on the left of (1).

For a window above $24^{4/3}$, the reference in (1) can also be replaced by the strictly positive averaged reference constructed below, with the same error orders. This is an exact full-child moving-model theorem. The available physical graph is a one-time source comparison; no identification with the higher-rank parent propagator is made. These deductions await independent review.

## Actual model and initial space

Use the physical SU(2) child Hamiltonian and the completed fifth-order residual

$$
H=H_2\ge0,
\qquad
\mathcal M=\frac14\bigl(|\nabla U|^2+V_F(\nabla U)\bigr),
\qquad \mathcal M\ge-c_*I,
\qquad c_*=\frac{32}{3}.
\tag{2}
$$

The last bound and actual polynomial normalization are from the [force multiplier](binary-force-yukawa-bound.md) and [complete normal form](binary-fifth-order-normal-form.md). The Hilbert space is $L^2(\mathbb R^9_C)\otimes\mathscr H_2$, including every center Clifford component. Let $P$ be a fixed finite sum of entire positive physical eigenspaces of $H$, with energies in $[E_-,E_+]\Subset(0,\infty)$, and put $Q=1-P$. Its finite dimension and Schwartz range are the established [positive eigenfunction result](su2-positive-eigenfunction-decay.md).

Choose a fixed real radial $\chi$, equal to zero below $1/2$ and one above $1$, with $0\le\chi\le1$. Set

$$
\begin{aligned}
m(C)&=\sqrt{3/2}|C|,\\
a_R(C)&=\chi(|C|/R)m(C)^{-5},\\
\|\partial_C^\alpha a_R\|_\infty
&\le c_\alpha R^{-5-|\alpha|},
\qquad a_R=m^{-5}\quad (|C|\ge R).
\end{aligned}
\tag{3}
$$

There is no outer cutoff and no frozen substitution for $C$. Define

$$
H_R=T_C+H+a_R\mathcal M,
\qquad T_C=\frac12|p_C|^2,
\tag{4}
$$

by the sum of the nonnegative forms of $T_C+H$ and $a_R(\mathcal M+c_*)$, minus the bounded multiplier $c_*a_R$. Thus $H_R$ is self-adjoint and semibounded on the closed form sum, even though $a_R\mathcal M$ is not a bounded perturbation of $H$.

Write $H_W=H|_{\operatorname{Ran}P}$ and $M_W=P\mathcal MP$. The finite reference operator and its propagator are

$$
H_{W,R}=T_C+H_W+a_RM_W,
\qquad U_{W,R}(t)=e^{-itH_{W,R}}
\quad\hbox{on }L^2(\mathbb R^9_C;\operatorname{Ran}P).
\tag{5}
$$

The initial space in (1) is exactly $Pf=f$ with $f\in D(p_C)$. There is no initial position moment or annular support requirement for this model theorem. A bounded-carrier annular profile from the existing physical source theorem satisfies this condition, but that is not the only admitted model input.

## Full positive-energy response

For each distinct $e\in\sigma(H_W)$, let $P_e$ be its entire eigenspace projection and define

$$
S_e=Q\mathcal MP_e,
\qquad
X_{e,\delta}=(H-e-i\delta)^{-1}S_e,
\qquad 0<\delta\le\delta_0.
\tag{6}
$$

The source is Schwartz and has no spectral atom at $e$. The new [positive response domain](binary-positive-response-domain.md) proves, for this complete output,

$$
\boxed{
\|X_{e,\delta}\|\le C_W\delta^{-1/2},
\qquad
\|\mathcal M X_{e,\delta}\|\le C_W\delta^{-7/2},
\qquad X_{e,\delta}\operatorname{Ran}P_e\subset\mathcal S.
}
\tag{7}
$$

The first estimate uses the actual positive-energy reduced limiting absorption bound. Omitted point states are separated from the fixed selected energies; they are retained, with their separation entering the fixed constant. The continuum has no gap. The multiplier estimate uses the actual supercharge resolvent, polynomial-weight propagation and the force identity $|\nabla U|^2\lesssim\rho^2U$, not the false assertion that an unweighted positive-energy resolvent is uniformly bounded. All intermediate charge and resolvent outputs remain complete.

Let

$$
X_\delta=\sum_e X_{e,\delta},
\qquad S=Q\mathcal MP,
\qquad
K_\delta=X_\delta-X_\delta^*,
\qquad B_\delta=iK_\delta.
\tag{8}
$$

Then $X_\delta=QX_\delta P$, $K_\delta$ is anti-self-adjoint, and $B_\delta$ is bounded self-adjoint. The response equation is

$$
HX_\delta-X_\delta H_W=S+i\delta X_\delta,
\qquad
i[H,B_\delta]=-(S+S^*)-i\delta K_\delta.
\tag{9}
$$

Both commutators in (9) extend boundedly. Moreover

$$
\begin{aligned}
\|B_\delta\|&\le C_W\delta^{-1/2},\\
\|[H,B_\delta]\|&\le C_W,\\
\|[\mathcal M,B_\delta]\|
&\le2\bigl(\|\mathcal M X_\delta\|
+\|X_\delta\|\,\|\mathcal MP\|\bigr)
\le C_W\delta^{-7/2}.
\end{aligned}
\tag{10}
$$

The last line follows because $X_\delta=X_\delta P$ and $\mathcal MP$ is bounded. It keeps the force acting on the full regularized response. This is the domain input which makes the next transformation a genuine full-model calculation.

## Corrected unitary and exact remainder

Define

$$
V_{R,\delta}(C)=e^{ia_R(C)B_\delta},
\qquad
M_{\rm d}=P\mathcal MP+Q\mathcal MQ.
\tag{11}
$$

The sum in $M_{\rm d}$ is a closed semibounded diagonal form. Its $Q$ corner is the actual unbounded force form, with no spectral or spatial cutoff. The unitary (11) has

$$
\|V_{R,\delta}-I\|
\le C_WR^{-5}\delta^{-1/2}.
\tag{12}
$$

The exact varying-coordinate conjugation gives

$$
\boxed{
\begin{aligned}
V_{R,\delta}^*H_RV_{R,\delta}
={}&T_C+H+a_RM_{\rm d}
+\mathcal K_{R,\delta}
-i\delta a_RK_\delta+E_{R,\delta},\\
\mathcal K_{R,\delta}
={}&\left(\nabla a_R\cdot p_C-\frac i2\Delta_Ca_R\right)B_\delta
+\frac12|\nabla a_R|^2B_\delta^2,\\
\|E_{R,\delta}(C)\|
\le{}& C_Wa_R(C)^2\delta^{-7/2}.
\end{aligned}}
\tag{13}
$$

The center expression is the full expansion of $(p_C+B_\delta\nabla a_R)^2/2-T_C$. On $|C|\ge R$ it includes the actual derivatives $a_R'=-5a_R/|C|$, $a_R''=30a_R/|C|^2$ and $\Delta_{\mathbb R^9}a_R=-10a_R/|C|^2$. All inner-cutoff derivatives are also included by (13).

For completeness, with $D_\delta=i[H,B_\delta]$, the bounded child remainder is exactly

$$
\begin{aligned}
E_{R,\delta}(C)
={}&\int_0^{a_R(C)}
\bigl(e^{-isB_\delta}D_\delta e^{isB_\delta}-D_\delta\bigr)\,ds\\
&+a_R(C)\int_0^{a_R(C)}
e^{-isB_\delta}i[\mathcal M,B_\delta]e^{isB_\delta}\,ds.
\end{aligned}
\tag{14}
$$

The first integral costs $a_R^2\|B_\delta\|\|D_\delta\|$ and the second costs $a_R^2\|[\mathcal M,B_\delta]\|$. Equation (10) proves the stated estimate. Bounded commutators and the response domains ensure that the unitary preserves the required closed forms. On center $H^2$ data with child value in $P$, it also gives actual operator-domain vectors because every response in (7) lies in $D(H)\cap D(\mathcal M)$.

The off-diagonal cancellation in (13) used $a_R(S+S^*)$ in full. The remaining term $-i\delta a_RK_\delta$ is its actual regularization error, with norm at most $C_WR^{-5}\delta^{1/2}$. Nothing is inferred from a supertrace or from the absence of continuous spectrum.

## Uniform center kinetic control

Let $u(t)=U_{W,R}(t)f$ for $f\in D(p_C)$, $Pf=f$. The finite reference conserves its norm and closed-form energy. It need not preserve an individual child eigenspace, since $M_W$ can have cross-energy entries. Nevertheless

$$
\begin{aligned}
\frac12\|p_Cu(t)\|^2
&\le \langle f,H_{W,R}f\rangle
-\bigl(E_--\|a_R\|_\infty\|M_W\|\bigr)\|f\|^2\\
&\le\frac12\|p_Cf\|^2
+\bigl(E_+-E_-+2\|a_R\|_\infty\|M_W\|\bigr)\|f\|^2.
\end{aligned}
\tag{15}
$$

Thus $\|u(t)\|+\|p_Cu(t)\|\le C_W(\|f\|+\|p_Cf\|)$ for every real $t$, uniformly for large $R$. This bound controls the actual first-order center current throughout the entire propagation interval. It is not an assumption that the center stays at fixed radius.

## Full repeated-transition estimate

Restrict the diagonal reference $T_C+H+a_RM_{\rm d}$ in (13) to its $P$ space; it is exactly (5). Equations (3), (10), (13) and (15) give

$$
\begin{aligned}
&\left\|
\bigl(H_RV_{R,\delta}-V_{R,\delta}H_{W,R}\bigr)u(t)
\right\|\\
&\quad\le C_W\Bigl[
R^{-5}\delta^{1/2}
+R^{-10}\delta^{-7/2}
+R^{-6}\delta^{-1/2}
+R^{-7}\delta^{-1/2}
+R^{-12}\delta^{-1}
\Bigr]\bigl(\|f\|+\|p_Cf\|\bigr).
\end{aligned}
\tag{16}
$$

These five terms are, in order, the full response residual, the exact child conjugation remainder, the center-gradient current, its Laplacian term, and the center connection square. In particular the center terms are not included in the child regularization residual.

Duhamel's formula uses the exact full propagator on its left leg:

$$
\begin{aligned}
&e^{-itH_R}V_{R,\delta}f
-V_{R,\delta}U_{W,R}(t)f\\
&\qquad=-i\int_0^t e^{-i(t-s)H_R}
\bigl(H_RV_{R,\delta}-V_{R,\delta}H_{W,R}\bigr)u(s)\,ds.
\end{aligned}
\tag{17}
$$

This identity is first justified on center $H^2$ data; (15)–(16) extend it by density to the stated initial form space. It contains every repeated return through $Q$ and its full diagonal perturbation. It is not a first-insertion expansion of $e^{-itH_R}$.

Adding the two endpoint errors from (12), equations (16)–(17) show

$$
\begin{aligned}
\|e^{-itH_R}f-U_{W,R}(t)f\|
\le C_W\Bigl\{&R^{-5}\delta^{-1/2}\\
&+|t|\bigl[
R^{-5}\delta^{1/2}+R^{-10}\delta^{-7/2}
+R^{-6}\delta^{-1/2}+R^{-7}\delta^{-1/2}
+R^{-12}\delta^{-1}\bigr]\Bigr\}
\bigl(\|f\|+\|p_Cf\|\bigr).
\end{aligned}
\tag{18}
$$

Take $\delta=R^{-1}$. The endpoint is $O(R^{-9/2})$. The two largest integrated source sizes are $R^{-11/2}$, from the response residual and the center-gradient current. The child second-order term and the center Laplacian are both $O(R^{-13/2})$, while the connection square is $O(R^{-11})$. This proves (1), with a constant independent of $t$ and $R$ for sufficiently large $R$.

Because the reference takes values in $P$, the same bound gives

$$
\boxed{
\|Qe^{-itH_R}f\|
\le C_W\bigl(R^{-9/2}+|t|R^{-11/2}\bigr)
\bigl(\|f\|+\|p_Cf\|\bigr).
}
\tag{19}
$$

This is an approximate propagation theorem with an explicit time range, not exact invariance of the point window. Constants depend on the fixed window and may deteriorate when it changes.

## Strictly positive reference after the error budget

Suppose now $E_->24^{4/3}$. Fix an averaging time $\tau$ satisfying the explicit condition in [positive window outer average](binary-positive-window-outer-average.md#point-window-and-finite-averaging-matrix), and let its finite matrices be $A_\tau\ge\beta_\tau P>0$ and $B_\tau$. Define the positive finite reference

$$
H_{+,R}=T_C+H_W+a_RA_\tau,
\qquad U_{+,R}(t)=e^{-itH_{+,R}}.
\tag{20}
$$

The exact finite-window unitary $e^{ia_RB_\tau}$ intertwines (5) with (20) up to its retained center current $O(R^{-6})(1+|p_C|)$ and bounded $O(R^{-10})$ child remainder. Its endpoint norm is $O(R^{-5})$. The energy argument (15) also applies to (20), with the improved lower bound $H_{+,R}\ge T_C+E_-$. A second direct Duhamel estimate therefore gives

$$
\|U_{W,R}(t)f-U_{+,R}(t)f\|
\le C_{W,\tau}\bigl(R^{-5}+|t|R^{-6}\bigr)
\bigl(\|f\|+\|p_Cf\|\bigr).
\tag{21}
$$

Combining (1) and (21) preserves the main bound:

$$
\boxed{
\|e^{-itH_R}f-U_{+,R}(t)f\|
\le C_{W,\tau}\bigl(R^{-9/2}+|t|R^{-11/2}\bigr)
\bigl(\|f\|+\|p_Cf\|\bigr).
}
\tag{22}
$$

Thus the actual exact moving-force evolution on the complete child space admits a strictly positive finite-window reference throughout the natural $R^5$ phase interval, with norm error $O(R^{-1/2})$. This conclusion uses the complete leakage corrector and all five terms in (16) before invoking the earlier averaged sign.

## Physical scope

The coefficient in (3) is the actual $m(C)^{-5}$ throughout the exterior $|C|\ge R$ and retains its center dependence during the entire model evolution. The inner smoothing only defines a globally self-adjoint comparison model. No assertion is made that a model state remains in that exterior, or that the polynomial force model agrees with the physical higher-rank Hamiltonian when the child reaches a collision scale comparable to the center.

The existing [physical source comparison](binary-positive-window-outer-average.md#annular-physical-source) reconstructs a one-time prepared window and retains the full $a_RQ\mathcal MP$ output. It does not supply the propagated reconstruction graphs needed to identify (22) with a parent-Hamiltonian estimate. In particular the response vectors in (7) have $\delta$-dependent spatial and derivative norms, and an evolved center profile need not remain in the fixed annular source class. Those requirements remain separate. The new result establishes full repeated-transition control for the varying-coefficient force model without claiming a higher-rank eigenvalue or a parent propagation theorem.
