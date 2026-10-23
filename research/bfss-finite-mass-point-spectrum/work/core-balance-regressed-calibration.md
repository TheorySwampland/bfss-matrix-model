# Balance regression of the actual covariance calibration

The actual balance observable can improve the covariance-derived kinetic test without assuming a small connected fourth moment. Regressing the centered Gaussian test against centered balance removes its mixed fourth-moment defect and adds an explicit nonnegative term to the signed gain. Optimizing both coefficients gives a positive two-dimensional susceptibility formula and retains the entire scalar Fisher energy.

The original source bound $\|B\Psi\|^2=O(h)$ pays the integrated variance of this balance direction. Its stronger bound $\|B^2\Psi\|^2=O(h^2)$ permits a second controlled observation, $B^2/h$, using a three-dimensional Gram matrix. These improvements isolate the susceptibility remaining after balance regression. No rank-uniform bound for that residual is proved. An exact charge test expresses the mixed regression datum through a retained transport commutator, rather than closing it from the covariance alone.

These are batch-86 derivations, pending independent review. Every conditional density and derivative below comes from the same actual spatial column. The stronger source moment bounds are used only on the established original capped source, not assigned to arbitrary low-energy vectors.

## Actual source and conditional square

Use the complete native physical realization, with unchanged auxiliary columns,

$$
\begin{gathered}
d=N^2-1,\qquad h=d^{-1},\qquad
L=-h^2\Delta+2\Phi+2U,\qquad B=\Phi+2U,\\
\|\Psi\|=1,\qquad p=\operatorname{Tr}\Psi\Psi^*,\qquad
V=p^{-1/2}\Psi,\qquad \rho=VV^*\quad(p>0).
\end{gathered}
\tag{1}
$$

The accepted [original balance-current source module](core-balance-current-transport.md#original-source-module-for-transport), after normalization by a retained norm bounded below, supplies

$$
e=q_L[\Psi]=o(h),\qquad
\|B\Psi\|^2\le C_Bh,\qquad
\|B^2\Psi\|^2\le C_4h^2,
\qquad C_B,C_4<\infty.
\tag{2}
$$

The constants are actual source constants, not numerically calibrated small constants. The factorwise physical charge and Gauss conditions remain part of that source premise. Only the corresponding moment bound is needed for each regression estimate below.

For any measurable Hermitian multiplier $T_\mu$ centered at the actual density, define its response and variance by $q_\mu=\operatorname{Tr}(T_\mu D_\mu\rho)$ and $s_\mu=\operatorname{Tr}\rho T_\mu^2$. The exact conditional square gives

$$
\begin{aligned}
\|D_\mu V\|_{\rm HS}^2
&=\|D_\mu V-T_\mu V\|_{\rm HS}^2+q_\mu-s_\mu,\\
h^2\int\|D\Psi\|_{\rm HS}^2
&\ge h^2\int|\nabla\sqrt p|^2
+h^2\int p\sum_\mu(q_\mu-s_\mu).
\end{aligned}
\tag{3}
$$

All derivatives transport the original laboratory derivative if an actual Majorana frame is used. No derivative of the chosen coefficient enters (3). This permits source-dependent measurable regressions. Supported regularization below handles singular conditional Gram matrices.

## Gaussian test and mixed balance defect

Retain the covariance and quadratic convention of [the adaptive calibration](core-adaptive-moment-calibration.md):

$$
\begin{gathered}
K_{ab}=\operatorname{Tr}\rho c_ac_b-\delta_{ab},\qquad
Q(a)=\frac14\sum_{a,b}c_a a_{ab}c_b,\qquad
\mathcal L_K(a)=a-KaK,\\
X_\mu=D_\mu K,\qquad
a_\mu=-\mathcal L_K^+X_\mu,\qquad
A_\mu=Q(a_\mu)+\frac14\operatorname{Tr}(a_\mu K)I,\\
G_\mu=\frac18\operatorname{Tr}(X_\mu\mathcal L_K^+X_\mu),\qquad
S_\mu=\operatorname{Tr}\rho A_\mu^2
=G_\mu+w_\rho(a_\mu,a_\mu).
\end{gathered}
\tag{4}
$$

Thus $\operatorname{Tr}\rho A_\mu=0$ and $\operatorname{Tr}(A_\mu D_\mu\rho)=2G_\mu$. The supported covariance construction and its regulator are already proved in the preceding note.

Write $\Phi=Q(J)$, with $J=(Nd)^{-1/2}\mathcal A_y$, and define

$$
\begin{gathered}
m=\operatorname{Tr}\rho B,\qquad C_B^{\rm op}=B-mI,\qquad
v=\operatorname{Tr}\rho(C_B^{\rm op})^2=V_\rho(J,J),\\
t_\mu=\operatorname{Tr}(C_B^{\rm op}D_\mu\rho)
=D_\mu m-\operatorname{Tr}\rho D_\mu B
 =-\frac14\operatorname{Tr}(JX_\mu),\\
c_\mu=\operatorname{Re}\operatorname{Tr}\rho A_\mu C_B^{\rm op}
=V_\rho(a_\mu,J).
\end{gathered}
\tag{5}
$$

The symbol $C_B^{\rm op}$ is an operator field; the source constant $C_B$ in (2) is a scalar. The susceptibility $V_\rho$ is the actual real symmetrized covariance.

Self-adjointness of $\mathcal L_K$ gives an exact Gaussian mixed identity:

$$
\boxed{
V_{\rm qf}(K,a_\mu,J)
=\frac18\operatorname{Tr}\bigl(J\mathcal L_K(a_\mu)\bigr)
=-\frac18\operatorname{Tr}(JX_\mu)
=\frac12t_\mu,
\qquad
w_\mu:=c_\mu-\frac12t_\mu.
}
\tag{6}
$$

Thus $w_\mu$ is exactly a mixed connected-four-Majorana contraction. It is distinct from the total balance defect and from the adaptive self-contraction $\sum_\mu w_\rho(a_\mu,a_\mu)$.

Use $T_\mu=A_\mu+\beta_\mu C_B^{\rm op}$ in (3). Its gain is

$$
2G_\mu+\beta_\mu t_\mu
-S_\mu-2\beta_\mu c_\mu-\beta_\mu^2v
=G_\mu-w_\rho(a_\mu,a_\mu)-2\beta_\mu w_\mu-\beta_\mu^2v.
\tag{7}
$$

For $v>0$, the optimum is $\beta_\mu=-w_\mu/v$. Consequently

$$
\boxed{
h^2\int\|D\Psi\|_{\rm HS}^2
\ge h^2\int|\nabla\sqrt p|^2
+h^2\int p\left[
\mathcal G_K-\mathcal W_K^{\rm raw}
+\frac{\sum_\mu w_\mu^2}{v}
\right],
}
\qquad
\mathcal G_K=\sum_\mu G_\mu,\quad
\mathcal W_K^{\rm raw}=\sum_\mu w_\rho(a_\mu,a_\mu).
\tag{8}
$$

The added term can compensate a positive self-defect; it does not assert that the self-defect is small. If $v=0$, finite actual conditional kinetic energy forces $t_\mu=0$, while covariance Cauchy–Schwarz forces $c_\mu=0$. Then $w_\mu=0$, and the displayed quotient is zero.

## Positive susceptibility optimum

Allow both coefficients to vary: $T_\mu=\alpha_\mu A_\mu+\beta_\mu C_B^{\rm op}$. Its actual Gram matrix and response are

$$
M_\mu=
\begin{pmatrix}
S_\mu&c_\mu\\
c_\mu&v
\end{pmatrix}\ge0,
\qquad
q_\mu=\binom{2G_\mu}{t_\mu},
\qquad
\mathcal J_\mu=\frac14q_\mu^{\mathsf T}M_\mu^+q_\mu.
\tag{9}
$$

The exact optimum is nonnegative and has the Schur-complement expression

$$
\boxed{
\mathcal J_\mu
=\frac{t_\mu^2}{4v}
+\frac{\bigl(2G_\mu-c_\mu t_\mu/v\bigr)^2}
{4\bigl(S_\mu-c_\mu^2/v\bigr)}.
}
\tag{10}
$$

Equation (10) applies directly when its denominators are positive and otherwise has the supported meaning in (9). The first term uses balance alone. The second tests the component of $A_\mu$ orthogonal to balance in the actual susceptibility. Its denominator is the residual variance

$$
S_\mu^\perp
=\operatorname{Tr}\rho
\left(A_\mu-\frac{c_\mu}{v}C_B^{\rm op}\right)^2
=S_\mu-\frac{c_\mu^2}{v}\ge0.
\tag{11}
$$

Discarding the balance test is an allowed choice in this optimization. Hence

$$
\sum_\mu\mathcal J_\mu
\ge\sum_\mu\frac{G_\mu^2}{S_\mu}
\ge\frac{\mathcal G_K^2}{\sum_\mu S_\mu}
=\frac{\mathcal G_K^2}{\mathcal G_K+\mathcal W_K^{\rm raw}}.
\tag{12}
$$

The second inequality is Cauchy–Schwarz. The complete original physical form therefore obeys

$$
\boxed{
q_L[\Psi]
\ge h^2\int|\nabla\sqrt p|^2
+\int p\left[2U+2\operatorname{Tr}\rho\Phi
+h^2\sum_\mu\mathcal J_\mu\right].
}
\tag{13}
$$

No potential or scalar Fisher term is removed to pay for the regression.

For completeness, use the finite-dimensional regularization

$$
\theta_{\mu,\epsilon}
=\frac12(M_\mu+\epsilon I)^{-1}q_\mu,
\qquad
q_\mu^{\mathsf T}\theta_{\mu,\epsilon}
-\theta_{\mu,\epsilon}^{\mathsf T}M_\mu\theta_{\mu,\epsilon}
\ge\frac14q_\mu^{\mathsf T}(M_\mu+\epsilon I)^{-1}q_\mu.
\tag{14}
$$

The right side increases to (9). For every coefficient vector $z$, actual tangent Cauchy–Schwarz gives $|z^{\mathsf T}q_\mu|\le2\|D_\mu V\|_{\rm HS}\sqrt{z^{\mathsf T}M_\mu z}$. Thus $q_\mu$ lies in the supported range and the limit is finite on finite-energy actual tangents. Coefficient truncation and Fatou's lemma give the integrated statement; no derivative of $M_\mu^+$ is required.

## What the actual balance bound pays

The actual source, including its conditional mean, satisfies

$$
\int pv
=\|B\Psi\|^2-\int pm^2
\le C_Bh.
\tag{15}
$$

This is an integrated bound. It does not give $v(y)\le C_Bh$ pointwise. The mixed-defect correction in (8) consequently obeys

$$
\boxed{
\int p\,\frac{\sum_\mu w_\mu^2}{v}
\ge
\frac{\left(\int p\sqrt{\sum_\mu w_\mu^2}\right)^2}
{\int pv}
\ge
\frac{\left(\int p\sqrt{\sum_\mu w_\mu^2}\right)^2}
{C_Bh}.
}
\tag{16}
$$

Use the supported undivided statement if the denominator vanishes. Equation (16) pays the regression using an established source moment; the mixed-defect numerator remains the actual one.

One explicit sufficient condition for a rank-uniform gain is a bound for the remaining signed debit:

$$
\boxed{
\int p\left[
\mathcal W_K^{\rm raw}
-\frac{\sum_\mu w_\mu^2}{v}
\right]
\le c\int p\mathcal G_K,\qquad c<1.
}
\tag{17}
$$

Under (17), (8) retains at least $(1-c)h^2\int p\mathcal G_K$, so the actual Gauss-covariance floor from the preceding note also applies after integration. Condition (17) permits a self-defect larger than the Gaussian geometry when the mixed correction pays it. Neither (2) nor the existing current identities prove (17), and no value of $c<1$ is supplied. Formula (10) can improve further even when this sufficient condition is unavailable.

## Second balance observation

The original fourth balance moment in (2) permits a controlled enlargement. Put $b_k=\operatorname{Tr}\rho B^k$ and use the normalized observable bank

$$
F_1=B/\sqrt h,\qquad F_2=B^2/h,\qquad
\widetilde F_i=F_i-\operatorname{Tr}\rho F_i,
\qquad
C=
\begin{pmatrix}
(b_2-b_1^2)/h&(b_3-b_1b_2)/h^{3/2}\\
(b_3-b_1b_2)/h^{3/2}&(b_4-b_2^2)/h^2
\end{pmatrix}\ge0.
\tag{18}
$$

The two responses retain the differentiation of the actual polynomial multiplier:

$$
t_{\mu,1}
=\frac{D_\mu b_1-\operatorname{Tr}\rho D_\mu B}{\sqrt h},
\qquad
t_{\mu,2}
=\frac{D_\mu b_2-\operatorname{Tr}\rho\{B,D_\mu B\}}h.
\tag{19}
$$

In particular $D_\mu(B^2)=\{B,D_\mu B\}$; these operators need not commute. Let

$$
(c_\mu)_i=\operatorname{Re}\operatorname{Tr}\rho A_\mu\widetilde F_i,
\qquad
u_\mu=2G_\mu,\qquad
\widehat M_\mu=
\begin{pmatrix}
S_\mu&c_\mu^{\mathsf T}\\
c_\mu&C
\end{pmatrix}\ge0.
\tag{20}
$$

Optimizing $T_\mu=\alpha_\mu A_\mu+\sum_i\beta_{\mu,i}\widetilde F_i$ gives the three-dimensional formula

$$
\boxed{
\widehat{\mathcal J}_\mu
=\frac14
\binom{u_\mu}{t_\mu}^{\mathsf T}
\widehat M_\mu^+
\binom{u_\mu}{t_\mu}
=\frac14t_\mu^{\mathsf T}C^+t_\mu
+\frac{(u_\mu-c_\mu^{\mathsf T}C^+t_\mu)^2}
{4(S_\mu-c_\mu^{\mathsf T}C^+c_\mu)}.
}
\tag{21}
$$

The same supported convention and regularization as (14) apply. This gain can replace $\mathcal J_\mu$ in (13) and cannot decrease it.

Keeping the Gaussian coefficient equal to one gives a simpler additive correction. With $r_\mu=c_\mu-t_\mu/2$, optimize only the bank coefficients:

$$
\boxed{
\beta_\mu=-C^+r_\mu,\qquad
\text{gain}
=G_\mu-w_\rho(a_\mu,a_\mu)+r_\mu^{\mathsf T}C^+r_\mu.
}
\tag{22}
$$

The first component of $r_\mu$ is $w_\mu/\sqrt h$. Its second component includes the actual derivative of a fourth fermion moment; it is not merely a static sixth cumulant.

The accepted source bounds pay the bank's integrated diagonal and mixed Gram entries:

$$
\int pC_{11}\le C_B,\qquad
\int pC_{22}\le C_4,\qquad
\int p|C_{12}|\le\sqrt{C_BC_4}.
\tag{23}
$$

Since $C\le(\operatorname{Tr}C)I$, a useful integrated correction bound is

$$
\boxed{
\int p\sum_\mu r_\mu^{\mathsf T}C^+r_\mu
\ge
\frac{\left(\int p\sqrt{\sum_\mu|r_\mu|^2}\right)^2}
{C_B+C_4}.
}
\tag{24}
$$

The supported convention again handles a zero denominator. Computing this bank uses conditional moments through degree eight in the Majoranas: $B^3$ and $B^4$ occur in $C$, and $A_\mu B^2$ has degree six. The source bound in (2) pays the integrated degree-eight diagonal; it does not estimate the residual $S_\mu-c_\mu^{\mathsf T}C^+c_\mu$ relative to the covariance geometry.

## Charge transport of the mixed datum

There is a direct charge identity for the mixed susceptibility appearing above. Let $A=A^*$ be a smooth bounded even multiplier centered on the actual density, with its multiplication images in the physical form domain. Use the original same-charge relation $\{Q_\alpha,P_\alpha\}=2B$ and set

$$
T_\alpha(A)=\frac12\{A,P_\alpha\},\qquad
\mathscr D_A=\frac1{16}\sum_\alpha[[Q_\alpha,A],P_\alpha],
\qquad
R_A=\frac1{16}\sum_\alpha
\operatorname{Re}\langle Q_\alpha\Psi,T_\alpha(A)\Psi\rangle.
\tag{25}
$$

Exact operator algebra gives

$$
\{Q_\alpha,T_\alpha(A)\}
=\{A,B\}+\frac12[[Q_\alpha,A],P_\alpha],
\qquad
\boxed{
\int p\,\operatorname{Re}\operatorname{Tr}\rho A(B-m)
=R_A-\frac14\langle\Psi,\mathscr D_A\Psi\rangle.
}
\tag{26}
$$

For a gauge-covariant contraction $A=\sum_\mu\xi_\mu A_\mu$ satisfying these multiplier domains, the left side is $\int p\sum_\mu\xi_\mu c_\mu$. The individual coordinate component $A_\mu$ need not preserve physicality, so applying the physical charge identity to it alone would require retaining its Gauss remainder. Inserting a gauge-invariant scalar test into an allowed $A$ gives the corresponding weighted identity, with all derivatives of that test retained in $\mathscr D_A$.

If $p_*^2=\sup 2U$, the physical charge norm $\|Q_\alpha\Psi\|=\sqrt e$ and $T_\alpha(A)=P_\alpha A+[A,P_\alpha]/2$ imply

$$
\boxed{
|R_A|
\le\sqrt e\left[
p_*\|A\Psi\|
+\frac12\left(\frac1{16}\sum_\alpha
\|[A,P_\alpha]\Psi\|^2\right)^{1/2}
\right].
}
\tag{27}
$$

For a quadratic $A$, its commutator with the linear Clifford multiplier $P_\alpha$ is linear Clifford multiplication. This makes the second term explicit in its one-particle coefficient, but does not bound $\|A\Psi\|$ independently of the actual susceptibility.

The transport commutator retains a genuine differential term. Writing $Q_\alpha=-ih\sum_j\Gamma_{\alpha j}\partial_j+P_\alpha$,

$$
[Q_\alpha,A]
=-ih\sum_j\Gamma_{\alpha j}(\partial_jA)
-ih\sum_j[\Gamma_{\alpha j},A]\partial_j
+[P_\alpha,A].
\tag{28}
$$

Thus $\mathscr D_A$ retains coefficient derivatives and a principal term with coefficient $-ih[[\Gamma_{\alpha j},A],P_\alpha]$. The already proved balance-current identity is the special case $A=B$ with its scalar centering treated explicitly. It does not give a uniform bound for (28) with the derivative-dependent adaptive coefficient $A_\mu$.

Equations (25)–(28) start on the compact smooth physical core, with covariance-preserving auxiliary columns allowed. For an adaptive coefficient they require the corresponding regularization and multiplier domains; no bound for its second covariance derivative is asserted. In contrast, (3)–(24) require only the original first conditional derivative and measurable finite-Gram coefficients.

## Remaining source estimate

The new optimization uses actual balance moments and keeps their correlations with the adaptive test. It turns the missing fourth-moment input into a precise residual susceptibility after one or two controlled observations. The charge identity supplies a transport expression for the first mixed datum, but its derivative current and coefficient bounds remain to be controlled. The global characteristic and fourth-cumulant identities in [the actual current calculation](core-balance-current-transport.md) concern the spectral law of $B/\sqrt h$ and do not by themselves bound these conditional residuals.

The strongest unconditional conclusion here is the positive gain (13), improved by (21), with the established integrated denominator bounds (15) and (23). A bound such as (17), or a direct lower estimate for the optimized residual response in (10) or (21), would provide the missing quantitative improvement. No such coefficient, scalar-well exclusion or finite-mass point-spectrum conclusion is claimed.

The own-unit entry was reread in full. Accepted inputs are the actual conditional square and covariance convention, the original physical charge algebra, and the original capped-source first and second balance-image bounds at their stated scopes. A focused helper derived the finite-Gram regression formulas. No other unit, forum, AGENTS2.md, earlier proof edit, shared metadata or commit was used.
