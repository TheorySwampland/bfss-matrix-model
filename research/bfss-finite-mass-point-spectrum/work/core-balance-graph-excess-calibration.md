# Balance graph excess and actual current calibration

## Result

The exact positive remainder in the balance-image graph inequality controls the current matrix elements which determine the original source's balance law. This gives a quantitative closure of those matrix elements without a norm approximation to the current operator.

Write $Y=B/\sqrt h$, let $m_2=\|Y\Psi\|^2$, and retain the actual normalized capped spectral source and all sixteen physical charges. If $\Delta$ is the positive row excess defined below and $c=(2m_2-R_B/h)/(2\langle U\rangle)>0$, then, for every fixed $T$,

$$
\boxed{
\sup_{|t|\le T}
\left|
\langle e^{itY}\rangle-
\left\langle e^{-cUt^2/2}\right\rangle
\right|
\le\frac{p_*T^2}{4}\sqrt\Delta+C_T h^{1/4}.
}
\tag{1}
$$

Here $p_*^2=\sup 2U$ on the common cap, and the expectation of the scalar function of $U$ uses the actual spatial source density. The reference on the right is the characteristic function of a centered Gaussian variance mixture: sample $U$ from that actual density and, independently, a standard normal variable, with conditional variance $cU$. It is not a replacement of the actual conditional fermion state by a quasifree state.

The corresponding fourth cumulant differs from $3c^2\operatorname{Var}_\Psi(U)$ by an explicit $O(\sqrt\Delta+h^{1/4})$ term. In particular, an actual upper graph coefficient $192+o(1)$ on a shrinking scalar-well source would force $\Delta\to0$, $m_2\to8\sqrt6$, and convergence of the complete balance law to $N(0,8\sqrt6)$, with fourth moment $1152$.

No upper coefficient $192+o(1)$ is proved here. The [companion saturation calculation](core-balance-endpoint-rigidity.md) pursues its equality geometry and records why a tempting scalar-oscillator contradiction fails even after imposing all sixteen free Dirac equations and Gauss. The actual interacting graph excess or a competing numerical upper coefficient remains unbounded by the needed value. These batch-86 derivations are pending independent review; the finite-mass point-spectrum question remains unresolved.

## Actual source and positive excess

Use the native normalization and complete physical form

$$
\begin{gathered}
h=(N^2-1)^{-1},\qquad
L=-h^2\Delta_y+2\Phi+2U\ge0,\qquad B=\Phi+2U,\\
\mathsf A=L/h,\qquad S_\alpha=Q_\alpha/\sqrt h,
\qquad Y=B/\sqrt h,\qquad
P_\alpha^2=2UI,\qquad \{S_\alpha,P_\alpha\}=2Y,\\
\|f\|_{\mathcal H}^2=\|f\|^2+q_{\mathsf A}[f],
\qquad T_\alpha=[S_\alpha,Y].
\end{gathered}
\tag{2}
$$

The notation $\Delta_y$ denotes the spatial Laplacian, distinct from the scalar graph excess $\Delta$ below. The realization is the original global physical operator, with interior observations, or its full native Dirichlet realization. A passive environment is retained if present. No parity or spin sector is removed.

Assume $\|\Psi\|=1$, $u:=\langle U\rangle\ge u_->0$, and a common bounded capped region with $|\nabla U|\le g_*$. Retain exactly the original source module from [the current-transport note](core-balance-current-transport.md#original-source-module-for-transport):

$$
\begin{gathered}
E:=q_{\mathsf A}[\Psi]=O(h^{1/2}),\qquad
\delta_S:=\left(\frac1{16}\sum_\alpha
\|YS_\alpha\Psi\|^2\right)^{1/2}=O(h^{1/4}),\\
\|Y\Psi\|_{\mathcal H}+\|Y^2\Psi\|_{\mathcal H}\le C,\qquad
\|e^{itY}f\|_{\mathcal H}\le C_T\|f\|_{\mathcal H}
\quad (|t|\le T),\\
\|T_\alpha f\|\le C\|f\|_{\mathcal H},\qquad
\|[Y,T_\alpha]f\|\le Ch^{1/4}\|f\|_{\mathcal H}.
\end{gathered}
\tag{3}
$$

The constants concern the established original observation and a fixed positive lower bound on its norm. New localization or shrinking observation must independently preserve this module; its constants are not silently retained after an arbitrary cutoff.

Set $q_B=q_L[B\Psi]$ and retain the actual real pairing from the graph identity:

$$
\begin{gathered}
m_k=\langle Y^k\rangle\quad(1\le k\le4),\qquad
R_B=\frac1{16}\sum_\alpha
\operatorname{Re}\langle Q_\alpha\Psi,P_\alpha B\Psi\rangle,\\
\left|\frac{R_B}{h}\right|
\le p_*\sqrt{m_2E}=O(h^{1/4}),\qquad
c=\frac{2m_2-R_B/h}{2u},\\
e_\alpha=S_\alpha Y\Psi-cP_\alpha\Psi,\qquad
\boxed{
\Delta:=\frac1{16}\sum_\alpha\|e_\alpha\|^2
=\frac{q_B}{h^2}-2uc^2\ge0.
}
\end{gathered}
\tag{4}
$$

This is the exact positive-square decomposition, not the difference between two separately estimated bounds. In particular $c$ and $\Delta$ are uniformly bounded under (3), and

$$
T_\alpha\Psi=cP_\alpha\Psi+e_\alpha-YS_\alpha\Psi,
\qquad
cu=m_2-\frac{R_B}{2h}.
\tag{5}
$$

The Gaussian-mixture interpretation will use $c\ge0$. On the scalar-well sources considered below, the positive balance-variance lower bound ensures $c>0$ for sufficiently small $h$.

## Exact current decomposition

The force multiplier $G_\alpha=c(E(\nabla U)e_\alpha)$ obeys the accepted physical identities

$$
\begin{gathered}
[Y,P_\alpha]=-i\sqrt h\,G_\alpha,\qquad
[S_\alpha,U]=-i\sqrt h\,G_\alpha,\\
\{Q_\alpha,G_\alpha\}
=-ih\bigl(2\nabla U\cdot\nabla+\Delta_yU\bigr),
\qquad \Delta_yU=16h^{-1}r^2.
\end{gathered}
\tag{6}
$$

The force contraction, including its scalar Hessian and vanishing potential contraction, was derived in [the vanishing second-response note](core-diffuse-second-response.md#normal-mixed-relation). The graded product rule now gives an exact identity for each charge:

$$
\begin{aligned}
\{T_\alpha,P_\alpha\}
&=[\{S_\alpha,P_\alpha\},Y]
+\{S_\alpha,[Y,P_\alpha]\}\\
&=-i\{Q_\alpha,G_\alpha\}\\
&=-h\bigl(2\nabla U\cdot\nabla+\Delta_yU\bigr)
=[\mathsf A,U].
\end{aligned}
\tag{7}
$$

Let $Z$ denote precisely the current operator retained in the preceding batch:

$$
\boxed{
Z=-\frac1{4}\frac1{16}\sum_\alpha[T_\alpha,P_\alpha]
=\frac1{2}\frac1{16}\sum_\alpha P_\alpha T_\alpha
-\frac14[\mathsf A,U].
}
\tag{8}
$$

Equation (8) does not discard the angular fermion current or the force term in its explicit differential expression. It rewrites their sum using the actual row excess.

The commutator in (7) is small as a form-dual pairing. The scalar product rule for $S_\alpha$ gives, for any compact physical form test $f$ on the same buffer,

$$
\boxed{
\left|\langle f,[\mathsf A,U]\Psi\rangle\right|
\le\sqrt h\,g_*
\left(\sqrt{q_{\mathsf A}[f]}+
\sqrt E\,\|f\|\right).
}
\tag{9}
$$

One may derive this by subtracting the two form pairings $q_{\mathsf A}(f,U\Psi)$ and $q_{\mathsf A}(Uf,\Psi)$, then using $\|[S_\alpha,U]g\|\le\sqrt h\,g_*\|g\|$. The same identity holds with the averaged charge form. No $L^2$ bound of size $o(1)$ for $[\mathsf A,U]\Psi$ follows from (9): the differential expression in (7) contains the full source derivative and a term $-16r^2$.

Substitute (5) into (8), use $P_\alpha^2=2U$, and apply the row Cauchy inequality. This proves the finite calibration

$$
\boxed{
\begin{aligned}
\left|\langle f,(Z-cU)\Psi\rangle\right|
\le{}&\frac{p_*}{2}\|f\|
\left(\sqrt\Delta+\delta_S\right)\\
&+\frac{\sqrt h\,g_*}{4}
\left(\sqrt{q_{\mathsf A}[f]}+\sqrt E\,\|f\|\right).
\end{aligned}
}
\tag{10}
$$

Thus an actual small positive graph excess closes every bounded-form test of the current against the original source. The conclusion is weaker than $\|(Z-cU)\Psi\|\to0$, and no such norm conclusion is used below.

## Weighted characteristic equation

For a real $C^1$ function $a$ on the bounded range of $U$, put

$$
F_t=e^{itY},\qquad
\varphi_a(t)=\langle a(U)F_t\rangle.
\tag{11}
$$

The scalar function $a(U)$ commutes with $Y$, $P_\alpha$ and $F_t$. Its charge commutator has norm at most $\sqrt h\,g_*\|a'\|_\infty$. Insert $a(U)\{F_t,P_\alpha\}/2$ into the same physical charge pairing used for the unweighted transport identity. The only new term is $[S_\alpha,a(U)]\{F_t,P_\alpha\}/2$, whose expectation is $O_T(\sqrt h\|a'\|_\infty)$. Therefore

$$
\boxed{
\varphi_a'(t)
=-t\langle a(U)F_tZ\rangle
+O_{T,a}(h^{1/4}),\qquad |t|\le T.
}
\tag{12}
$$

The existing Duhamel estimate and second response in (3) control the remaining terms exactly as in the unweighted calculation. The errors are uniform when $\|a\|_\infty+\|a'\|_\infty$ is uniformly bounded. In (10), choose $f=F_{-t}a(U)\Psi$. Its form norm is uniformly bounded, by the scalar product rule and the phase bound in (3). This gives

$$
\boxed{
\varphi_a'(t)
=-ct\,\varphi_{Ua}(t)+\mathcal E_a(t),
\qquad
|\mathcal E_a(t)|
\le\frac{p_*}{2}|t|\|a\|_\infty\sqrt\Delta
+C_{T,a}h^{1/4}.
}
\tag{13}
$$

For $0\le s\le t\le T$, use the backward weight

$$
a_{t,s}(U)=\exp\left[-\frac{c}{2}(t^2-s^2)U\right].
\tag{14}
$$

When $c\ge0$, this weight has norm at most one; its first derivative in $U$ is uniformly bounded because $c$ is bounded. Differentiate $\langle a_{t,s}(U)e^{isY}\rangle$ in $s$. The derivative of $a_{t,s}$ cancels the main term in (13). Integration from $s=0$ to $s=t$ proves (1), and negative $t$ follows by complex conjugation. The same proof with an additional fixed scalar weight $a(U)$ gives

$$
\left|
\left\langle a(U)e^{itY}\right\rangle
-\left\langle a(U)e^{-cUt^2/2}\right\rangle
\right|
\le\frac{p_*t^2}{4}\|a\|_\infty\sqrt\Delta
+C_{T,a}h^{1/4}.
\tag{15}
$$

Consequently, if $\Delta\to0$, $c\to c_0\ge0$, and the actual distribution of $U$ converges along a subsequence, every corresponding joint limit of the commuting observables $(U,Y)$ is the Gaussian mixture with conditional variance $c_0U$. Tightness follows from bounded $U$ and $m_2$. Smooth scalar test functions are sufficient on the compact $U$ interval, and (15) identifies the joint characteristic functions. This statement concerns the complete spectral law in the physical source. It is distinct from the conditional fermion covariance or its four-Majorana connected defect.

## Fourth cumulant and scalar concentration

The linear polynomial version of the weighted test gives

$$
\langle a(U)Y^2\rangle
=\operatorname{Re}\langle a(U)Z\rangle
+O_a(h^{1/4}).
\tag{16}
$$

Indeed use $a(U)\{Y,P_\alpha\}/2$ in place of the bounded phase test. Its action on $\Psi$ is bounded by (3), and the extra scalar commutator is again controlled. The exact identity $\{S_\alpha,\{Y,P_\alpha\}/2\}=2Y^2+[T_\alpha,P_\alpha]/2$ gives (16) after averaging. No third image or new graph norm is required.

Write $u_2=\langle U^2\rangle$. Taking $a(U)=U$ and using (10) yields

$$
\left|\langle UY^2\rangle-cu_2\right|
\le\frac{p_*}{2}\sqrt{u_2}\sqrt\Delta+Ch^{1/4}.
\tag{17}
$$

The established cubic Ward test is $m_4=3\operatorname{Re}\langle Y^2\Psi,Z\Psi\rangle+O(h^{1/4})$. Apply (10) with $f=Y^2\Psi$ and then (17). This proves

$$
\boxed{
\left|m_4-3c^2u_2\right|
\le\frac{3p_*}{2}
\left(\sqrt{m_4}+|c|\sqrt{u_2}\right)\sqrt\Delta
+Ch^{1/4}.
}
\tag{18}
$$

Since $m_1=O(h^{1/4})$, the centered fourth cumulant and (5) give the more informative scalar-mixture formula

$$
\boxed{
\left|\kappa_4(Y)-3c^2\operatorname{Var}_\Psi(U)\right|
\le\frac{3p_*}{2}
\left(\sqrt{m_4}+|c|\sqrt{u_2}\right)\sqrt\Delta
+Ch^{1/4}.
}
\tag{19}
$$

The scalar variance of $U$ is therefore a possible nonzero global cumulant even when the graph row is asymptotically minimal. A Gaussian conclusion requires its concentration, whereas (1) and (15) do not.

For completeness, set $\sigma_U=\|(U-u)\Psi\|$. The elementary Lipschitz bound for the nonnegative exponential, together with (5), also gives a direct comparison to the single Gaussian having the actual second moment:

$$
\boxed{
\sup_{|t|\le T}
\left|\langle e^{itY}\rangle-e^{-m_2t^2/2}\right|
\le\frac{T^2}{2}
\left(\frac{p_*}{2}\sqrt\Delta+|c|\sigma_U\right)
+C_T h^{1/4}.
}
\tag{20}
$$

This also supplies an explicit converse criterion: any established discrepancy from the displayed Gaussian, beyond the paid $U$ spread and source remainder, gives a positive lower bound for $\sqrt\Delta$. No such discrepancy for the actual original source is asserted here.

## Critical coefficient at the scalar well

Suppose a sequence of normalized actual sources satisfies (3) uniformly, $u\to4$, $\sigma_U\to0$, and the radius and quartic moments required by the accepted physical uncertainty, for example support in $|r^2-3|+|U-4|\to0$. That uncertainty gives

$$
\liminf m_2\ge8\sqrt6,
\qquad
\liminf\frac{q_B}{h^2}\ge192.
\tag{21}
$$

If an independent actual estimate supplies $\limsup q_B/h^2\le192$, equation (4) forces all of the following limits:

$$
\boxed{
m_2\longrightarrow8\sqrt6,\qquad
c\longrightarrow2\sqrt6,\qquad
\Delta\longrightarrow0,\qquad
\frac{q_B}{h^2}\longrightarrow192.
}
\tag{22}
$$

Equations (18) and (20) then give

$$
\boxed{
Y\ \Longrightarrow\ N(0,8\sqrt6),\qquad
m_4\longrightarrow1152,\qquad
\kappa_4(Y)\longrightarrow0.
}
\tag{23}
$$

This is a conclusion about the complete balance law; it does not set the conditional connected defect $\mathcal W$ to zero. The local conditional mean, spatial variation and fermion correlations can still share that law.

There is a quantitative allowance above the critical coefficient. Under the same well hypotheses, an actual bound $\limsup q_B/h^2\le192+\eta$ with $\eta\ge0$ implies

$$
\boxed{
\limsup\Delta\le\eta,\qquad
8\sqrt6\le\liminf m_2\le\limsup m_2
\le\sqrt{384+2\eta}.
}
\tag{24}
$$

Thus the permitted current mismatch in (1), (19) and (20) is $O(\sqrt\eta)$, with the stated coefficients. The still-missing input is an actual graph upper coefficient or an actual lower graph excess, not a new higher moment assigned an unspecified bound.

## Domain and remaining obstruction

The algebra starts on compact smooth physical vectors. Scalar multiplication, the full charge row, and the form commutator extend by fixed-rank physical form approximation on the buffered domain. The scalar weights used above preserve that support. The proof only tests the original source against vectors whose actual form norm is controlled by (3); it never differentiates a norm-small row remainder or assumes a charge preserves a Dirichlet operator domain or a native spectral interval.

The new result closes a precise conditional mechanism. Small positive row excess makes the current behave, in the relevant matrix elements, as the actual scalar multiplier $cU$, and it determines the corresponding Gaussian mixture. The existing source module gives only $\Delta=O(1)$. The companion calculation shows that critical saturation is consistent with the previously retained normal response and with free physical monogenic oscillator geometry; it does not construct an interacting BFSS source or exclude one. No sharp upper coefficient, conditional fermion defect bound, actual well avoidance or extensive heat saving is proved.

The research-unit entry was reread in full. Accepted inputs are the existing physical graph decomposition, actual capped-source module, force contraction, and characteristic and cubic Ward identities. The new derivation consists of (7)--(10), its scalar-weighted transport and variance-mixture closure, and the explicit critical-coefficient consequence. One focused helper pursued the simultaneous equality geometry in the linked companion note. No other research unit, forum, `AGENTS2.md`, old-note edit, shared metadata or commit was used.
