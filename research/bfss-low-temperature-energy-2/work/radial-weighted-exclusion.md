# Radial weighted exclusion in the actual Gibbs state

The full weighted-kinetic estimate in [polar thermal source](polar-thermal-source.md#actual-gibbs-localization) combines with [eigenvalue crowding](eigenvalue-crowding.md) to control inverse gaps after multiplication by the inverse normalized radius. A dyadic shell argument then supplies a first-radius-moment estimate for configurations having a macroscopic fraction of sufficiently small gaps. Retaining shell probabilities and energies improves the threshold to gap squared at most \(h w^{-5/2}\), with a first-radius bound proportional to \(\sqrt h\). These are estimates in the original positive-mass singlet Gibbs state; no trial density or replacement thermal measure enters.

The first-radius consequence requires a gap threshold that decreases with radius. It does not control the radius weight of configurations having a fixed fraction of gaps below a fixed absolute threshold, or the presence of a single weak color direction.

## Homogeneous exclusion

Fix

\[
\rho=Z_{N,\sqrt s}(\beta)^{-1}e^{-\beta H_s},
\qquad
w=\frac W{N^2}=\frac{|X|^2}{2N},
\qquad u=\frac{\langle H_s\rangle}{N^2},
\qquad s,\beta>0.
\]

Let \(f_R=\chi(\sqrt w/R)\), where the smooth cutoff \(\chi\) is zero on \((0,1]\), takes values in \([0,1]\), and equals one on \([2,\infty)\). Thus \(f_R\) vanishes on \(w\le R^2\) and equals one on \(w\ge4R^2\).

For every positive gauge-invariant trace-class operator \(\sigma\), the scalar-marginal and Vandermonde proof is homogeneous:

\[
\frac1{N^2}\operatorname{Tr}\left(\sigma
\sum_{i<j}\frac1{(\lambda_i-\lambda_j)^2+a}\right)
\le2\sqrt3\,a^{-1/2}
\sqrt{\operatorname{Tr}\sigma\,
\frac{\operatorname{Tr}(T_1\sigma)}{N^2}}.
\tag{1}
\]

For nonzero \(p=\operatorname{Tr}\sigma\), this follows by applying the normalized estimate to \(\sigma/p\) and multiplying by \(p\); for \(p=0\), both sides vanish. The hypothesis needed in the scalar-marginal argument is invariance of the density under the gauge action, rather than singlet support of each vector in an arbitrary representation of the density. In the application below, the scalar multiplier also preserves singlet support.

Set

\[
g_R=\frac{f_R}{\sqrt w}=\sqrt{2N}\,\frac{f_R}{|X|},
\qquad \sigma_R=g_R\rho g_R,
\qquad p_R=\operatorname{Tr}\sigma_R.
\]

The cutoff makes \(g_R\) a bounded smooth function, including at the origin, and

\[
p_R=\left\langle\frac{f_R^2}{w}\right\rangle\le R^{-2}.
\tag{2}
\]

Both \(\rho\) and \(g_R\) are invariant under spatial rotations. Consequently \(\operatorname{Tr}(T_1\sigma_R)=\operatorname{Tr}(T\sigma_R)/9\). Equation (7b) of the polar thermal source estimate, with the nonnegative quartic term dropped, gives

\[
k_R:=\frac{\operatorname{Tr}(T\sigma_R)}{N^2}
\le C_\chi\left[
\frac u{R^2}+\frac1R+\frac1{N^4R^4}
\right].
\tag{3}
\]

In fact the left side is \((2/N)\langle(f_R/|X|)T(f_R/|X|)\rangle\), so (3) follows with only a fixed numerical change of constant. All kinetic traces are quadratic-form traces and are finite by that localization estimate.

Define

\[
A_R=\frac{\sqrt u}{R^2}+\frac1{R^{3/2}}+\frac1{N^2R^3}.
\tag{4}
\]

Applying (1) to \(\sigma_R\), then using (2)–(3), proves

\[
\boxed{
\frac1{N^2}\left\langle\frac{f_R^2}{w}
\sum_{i<j}\frac1{(\lambda_i-\lambda_j)^2+a}\right\rangle
\le C_\chi a^{-1/2}A_R.
}
\tag{5}
\]

The stronger intermediate bound is \((2/\sqrt3)a^{-1/2}\sqrt{p_Rk_R}\); retaining the actual localized mass can be useful.

## Weak gap and color direction

Let

\[
q_a(X)=\frac1{N^2}\#\{i<j:(\lambda_i-\lambda_j)^2\le a\},
\qquad
J_a(X)=\operatorname{Tr}_{\rm ad}\mathbf1_{[0,a]}(\mathcal I_X),
\]

where \(\mathcal I_X=\sum_I\operatorname{ad}_{X_I}^2\). Since \(q_a\le(2a/N^2)\sum_{i<j}((\lambda_i-\lambda_j)^2+a)^{-1}\),

\[
\boxed{
\left\langle\frac{f_R^2}{w}q_a\right\rangle
\le C_\chi\sqrt a\,A_R.
}
\tag{6}
\]

The operator order \(\mathcal I_X\ge\operatorname{ad}_{X_1}^2\) and the min-max principle give the pointwise counting inequality

\[
\frac{J_a(X)}{N^2}
\le\frac{N-1}{N^2}+2q_a(X).
\tag{7}
\]

This uses an inequality between ordered eigenvalue lists, not operator monotonicity of an indicator function. The comparison operator has \(N-1\) Cartan zero modes and two copies of every pair gap squared. Thus

\[
\boxed{
\left\langle\frac{f_R^2}{w}\frac{J_a}{N^2}\right\rangle
\le\frac{N-1}{N^2R^2}+C_\chi\sqrt a\,A_R,
}
\tag{8}
\]

and the full resolvent obeys

\[
\boxed{
\frac1{N^2}\left\langle\frac{f_R^2}{w}
\operatorname{Tr}_{\rm ad}(\mathcal I_X+a)^{-1}\right\rangle
\le\frac{N-1}{N^2aR^2}+C_\chi a^{-1/2}A_R.
}
\tag{9}
\]

For example, on a compact positive inverse-temperature interval, use \(u\le C_I\ell(s)\), where \(\ell(s)=\log(e/s)\). With \(R^2=s^{-\delta}\), \(a=s\), and \(\delta>0\), the pair part of (9) is bounded by

\[
C_{I,\chi}\left[
s^{-1/2+\delta}\ell(s)^{1/2}
+s^{-1/2+3\delta/4}
+N^{-2}s^{-1/2+3\delta/2}
\right].
\tag{10}
\]

This is mass integrable uniformly in rank. The Cartan term is \((N-1)N^{-2}s^{\delta-1}\), also integrable for \(\delta>0\), and disappears in the rank limit at every positive mass. No existence of a planar observable is assumed in these envelope statements.

## First radius moment on a shrinking gap threshold

For \(h>0\), \(p>5/2\), and \(w>0\), define

\[
q_{h,p}(X)
=\frac1{N^2}\#\{i<j:(\lambda_i-\lambda_j)^2\le h w^{-p}\}.
\tag{11}
\]

Its value at \(w=0\) may be set to zero. Then

\[
\boxed{
\left\langle w\,\mathbf1_{\{w\ge R^2\}}q_{h,p}\right\rangle
\le C_{\chi,p}\sqrt h\left[
\sqrt u\,R^{2-p}+R^{5/2-p}+N^{-2}R^{1-p}
\right].
}
\tag{12}
\]

To prove (12), divide the exterior into shells \(L_j^2\le w<4L_j^2\), where \(L_j=2^jR\), \(j\ge0\). On one shell the threshold in (11) is at most \(a_j=hL_j^{-2p}\). Use (6) with cutoff radius \(L_j/2\), which equals one throughout that shell. Since \(w^2\le16L_j^4\) there,

\[
\begin{aligned}
\left\langle w\,\mathbf1_{\rm shell}q_{h,p}\right\rangle
&\le16L_j^4\left\langle
\frac{f_{L_j/2}^2}{w}q_{a_j}\right\rangle\\
&\le C_\chi\sqrt h\left[
\sqrt u\,L_j^{2-p}+L_j^{5/2-p}+N^{-2}L_j^{1-p}
\right].
\end{aligned}
\tag{13}
\]

The three geometric series converge for \(p>5/2\), giving (12). This summability condition belongs to this particular use of the coarse exterior bound; it does not assert an obstruction at smaller powers.

For the particularly simple threshold \(h=1\), \(p=3\), write \(q_*(X)=q_{1,3}(X)\). Then

\[
\boxed{
\left\langle w\,\mathbf1_{\{w\ge R^2\}}q_*\right\rangle
\le C_\chi\left[
\frac{\sqrt u}{R}+\frac1{\sqrt R}+\frac1{N^2R^2}
\right].
}
\tag{14}
\]

This is a first-radius-moment statement about the actual Gibbs density, stronger than the inverse-radius-weighted fraction in (6), at the price of testing the much smaller gaps \((\lambda_i-\lambda_j)^2\le w^{-3}\).

## Actual discarded source

Let

\[
\mathcal B_{R,\theta}
=\{w\ge R^2,\ q_*\ge\theta\},
\qquad b(X)=\mathbf1_{\mathcal B_{R,\theta}}X,
\qquad 0<\theta\le1.
\]

This measurable source is gauge equivariant. The weak complete-current functional is defined on such sources, with \(W_b/N^2=\mathbf1_{\mathcal B_{R,\theta}}w\). Equation (14) implies

\[
\frac{\langle W_b\rangle}{N^2}
\le\frac{C_\chi}{\theta}\left[
\frac{\sqrt u}{R}+\frac1{\sqrt R}+\frac1{N^2R^2}
\right].
\tag{15}
\]

Take \(R^2=s^{-\delta}\), \(\theta=s^\kappa\), with \(\delta>0\) and \(0<\kappa<\delta/4\). Then uniformly in rank and \(\beta\in I\),

\[
\frac{\langle W_b\rangle}{N^2}
\le C_{I,\chi}\left[
s^{\delta/2-\kappa}\ell(s)^{1/2}
+s^{\delta/4-\kappa}
+N^{-2}s^{\delta-\kappa}
\right]\longrightarrow0.
\tag{16}
\]

The [weak Ward bound](commuting-probe-reduction.md#weak-complete-current), together with \(\langle w\rangle\le u/s\), gives

\[
\boxed{
\frac{|\mathcal K_{N,\beta,s}(b)|}{s}
\le C_{I,\chi}\left[
s^{-1/2+\delta/4-\kappa/2}\ell(s)^{3/4}
+s^{-1/2+\delta/8-\kappa/2}\ell(s)^{1/2}
+N^{-1}s^{-1/2+\delta/2-\kappa/2}\ell(s)^{1/2}
\right].
}
\tag{17}
\]

All three terms are integrable at zero for the stated range. The second, most restrictive power is already integrable for \(\kappa<1+\delta/4\). In particular, the stronger range used to make the radius weight vanish is safely within the integrable range. Restricting \(b\) to any further measurable invariant set retains these bounds, so this exclusion can be combined with the nearly commuting exterior reduction in the polar thermal source estimate.

## Critical radius threshold

The apparent failure of the shell sum at \(p=5/2\) in (13) can be removed by keeping the probability and energy carried by each shell. Define

\[
q_h^{\rm c}(X)=\frac1{N^2}
\#\{i<j:(\lambda_i-\lambda_j)^2\le h w^{-5/2}\}.
\]

Then the stronger actual-state estimate is

\[
\boxed{
\left\langle w\,\mathbf1_{\{w\ge R^2\}}q_h^{\rm c}\right\rangle
\le C\sqrt h\left[
R^{-1/2}\sqrt u+1+N^{-2}R^{-3/2}
\right].
}
\tag{18}
\]

To prove it, put \(y=\sqrt w\), \(L_j=2^jR\), and \(A_j=\{L_j\le y<2L_j\}\). Choose smooth radial functions \(f_j\), equal to one on \(A_j\), supported in \(L_j/2<y<4L_j\), with derivatives obtained by rescaling one fixed smooth function. Choose \(\eta_j\), equal to one on the support of \(f_j\), supported in \(L_j/4<y<8L_j\), and satisfying \(0\le\eta_j\le1\). The supports of the \(\eta_j\) have uniformly bounded overlap. Set

\[
g_j=\frac{f_j}{y},\qquad
P_j=\langle\eta_j^2\rangle,\qquad
e_j=\frac1{N^2}\operatorname{Tr}(H_s\rho\eta_j^2).
\]

The operator \(H_s\rho\) is positive, so \(e_j\ge0\), \(\sum_jP_j\le C\), and \(\sum_je_j\le Cu\). This positivity concerns the trace of two positive factors and does not assert positivity of a pointwise differential energy expression. The direct localization identity (7a) in the polar thermal source note gives

\[
\begin{aligned}
\operatorname{Tr}(g_j\rho g_j)&\le C L_j^{-2}P_j,\\
\frac1{N^2}\operatorname{Tr}(Tg_j\rho g_j)
&\le C\left[
L_j^{-2}e_j+L_j^{-1}P_j+N^{-4}L_j^{-4}P_j
\right].
\end{aligned}
\tag{19}
\]

Indeed, \(g_j^2\le CL_j^{-2}\eta_j^2\), \(|\nabla g_j|^2\le C(NL_j^4)^{-1}\eta_j^2\), and \(g_j^2|X|\le C\sqrt N L_j^{-1}\eta_j^2\). These are precisely the energy, cutoff-gradient, and Yukawa-norm terms in that identity.

Apply homogeneous exclusion to \(g_j\rho g_j\) at \(a_j=hL_j^{-5}\). On \(A_j\), the gap threshold for \(q_h^{\rm c}\) is at most \(a_j\), \(g_j^2=1/w\), and \(w^2\le16L_j^4\). Equations (1) and (19) therefore give

\[
\left\langle w\,\mathbf1_{A_j}q_h^{\rm c}\right\rangle
\le C\sqrt h\left[
L_j^{-1/2}\sqrt{P_je_j}+P_j+N^{-2}L_j^{-3/2}P_j
\right].
\tag{20}
\]

Now sum over \(j\). The only mixed term satisfies

\[
\sum_j L_j^{-1/2}\sqrt{P_je_j}
\le\left(\sum_jL_j^{-1}P_j\right)^{1/2}
\left(\sum_je_j\right)^{1/2}
\le C R^{-1/2}\sqrt u.
\]

The remaining terms sum using \(\sum_jP_j\le C\), proving (18). In contrast to applying the global energy bound separately on every shell, this calculation spends the total probability and energy budget only once.

For a concrete source consequence, take \(R^2=s^{-\delta}\), \(h=s^\eta\), and

\[
b_{\rm c}(X)
=\mathbf1_{\{w\ge s^{-\delta}\}}
\mathbf1_{\{q_{s^\eta}^{\rm c}\ge s^\kappa\}}X,
\qquad \delta,\eta>0.
\]

Since \(s^{\delta/4}\ell(s)^{1/2}\) is bounded for sufficiently small positive \(s\), (18) yields

\[
\boxed{
\frac{\langle W_{b_{\rm c}}\rangle}{N^2}
\le C_{I,\delta}s^{\eta/2-\kappa},
\qquad
\frac{|\mathcal K_{N,\beta,s}(b_{\rm c})|}{s}
\le C_{I,\delta}s^{-1/2+\eta/4-\kappa/2}\ell(s)^{1/2}.
}
\tag{21}
\]

Thus \(0<\kappa<\eta/2\) gives both vanishing discarded radius weight and a rank-uniform mass-integrable complete-current error. The current envelope alone is integrable throughout \(\kappa<1+\eta/2\). This critical-threshold source is an additional choice; the simpler \(w^{-3}\) threshold in (14)–(17) needs no mass factor in the gap criterion.

## Full color source and rank order

Set

\[
j_*(X)=\frac1{N^2}
\operatorname{Tr}_{\rm ad}\mathbf1_{[0,w^{-3}]}(\mathcal I_X),
\qquad c_N=\frac{N-1}{N^2}.
\]

Pointwise, (7) gives \(j_*\le c_N+2q_*\). Consequently the excess weak fraction \((j_*-c_N)_+\) satisfies (14) with twice its right side. The source supported on

\[
\{w\ge R^2,\ j_*-c_N\ge\theta\}
\]

therefore satisfies (15)–(17) uniformly at every rank, with a fixed change of constant.

For the full event \(\{w\ge R^2,j_*\ge\theta\}\), take \(N\ge2/\theta\). Then \(c_N\le\theta/2\), and this event implies \(q_*\ge\theta/4\). Thus the actual full-color event obeys the same source estimate once rank is sufficiently large at the fixed positive mass. With \(\theta=s^\kappa\), this proves the corresponding bounds for \(\limsup_{N\to\infty}\sup_{\beta\in I}\) in the prescribed rank-first order, including a mass-integrable envelope for the discarded complete current. It does not supply a rank-uniform absolute current estimate for that full event before rank is taken first.

Exactly the same argument applies to the critical threshold: replace \(w^{-3}\) by \(s^\eta w^{-5/2}\), use \(q_{s^\eta}^{\rm c}\), and obtain (21) for the full-color discarded source after the rank limsup. For the excess weak fraction with \(c_N\) subtracted, (21) holds uniformly at every rank.

The controlled event concerns a fraction of the entire color space. Neither the smallest inertia eigenvalue nor the event that one weak color direction exists is bounded by this result. The retained source still has an unbounded signed current, so these estimates do not establish regulator removal or the low-temperature coefficient.
