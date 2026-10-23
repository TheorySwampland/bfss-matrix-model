# Resonant angular flux and its localization defect

**Batch 84 continuation.** The [ordered source formula](point-regularized-source-transport.md) now transports the actual filtered Ward source through moving original floors while retaining the first response of the complete connection, the full canonical angular input and the whole physical atom. The [radial charge graph bound](point-radial-charge-graph.md) supplies fixed-rank weighted angular estimates. These transport bounds provide no rank-uniform source capture or resolution of the original increasing-rank question; the source note records the separately derived fixed-rank gap.

## Result and scope

The normalized-charge conditional mean of the actual angular Ward operator is a double commutator with $\sqrt H$. Radial localization produces an additional derivative term. That term carries an explicit component at the whole physical energy atom, so a nonzero localized angular flux does not by itself give capture by the original Ward source, which annihilates that atom.

The identity gives a new source-localization theorem. In a shrinking relative-energy shell, every wavelength-sized region of the original angular input contributes vanishing charge-normalized source. One may even remove an expanding multiple of the wavelength from that input while retaining the full filtered source up to $o(1)$ after division by $q$. This is localization before the physical nonlocal projection and energy filter; their order is unchanged.

The same calculation has an exact canonical counterpart: the conditional mean of the free-center angular operator is $-H_z/(2H_{\rm can})$. A quantitative consequence identifies the critical position-weighted charge residual needed to make that free kinetic fraction small. Neither result supplies a positive lower bound for the full physical Ward source or excludes a positive point sequence.

Let $\Psi$ be an actual normalized primitive point multiplet, with

$$
H\Psi=q^2\Psi,\qquad
Q_\alpha\Psi=q\Psi\Gamma_\alpha,\qquad
q>0,\qquad \|\Psi\|_{\rm col}=1.
\tag{1}
$$

Use the complete physical resonant projection $P=\mathscr P^{\rm ph}$, the whole energy atom $P_E=\mathbf1_{\{q^2\}}(H)$, $s=\sqrt H$, and the actual angular operator

$$
\mathsf B=i\operatorname{av}_\alpha[C_\alpha,Q_\alpha],
\qquad C_\alpha=c_\alpha(X),\qquad C_\alpha^2=r^2/2,
\qquad
W=\frac{s+q}{3}P\mathsf B\Psi,\qquad P_EW=0.
\tag{2}
$$

These are the operators of [the angular Ward identity](point-angular-ward-source.md), not the forest connection. All norms and expectations use the normalized column convention.

Fix $0\le\chi\le1$ in $C_c^\infty((-2,2))$, equal to one on $[-1,1]$, and a smooth radial profile $0\le g\le1$ equal to one on $[0,1]$ and zero on $[2,\infty)$. Put

$$
\chi_\delta(t)=\chi\left(\frac{t-1}{\delta}\right),\qquad
g_R(r)=g(r/R),\qquad 0<\delta\le\frac14.
\tag{3}
$$

The actual localized and atom-removed source satisfies

$$
\boxed{
\begin{aligned}
\mathcal L_{q,\delta,R}
&=\frac{s+q}{3q}\chi_\delta(H/q^2)
P(I-P_E)g_R\mathsf B\Psi,\\
\|\mathcal L_{q,\delta,R}\|
&\le C_g\left[(\delta qR)^2+
\|\mathbf1_{\{R\le r\le2R\}}\Psi\|\right].
\end{aligned}
}
\tag{4}
$$

The constant uses only the fixed scalar profiles and the normalization in (2); no rank-dependent form-envelope constant enters (4). Primitive regularity supplies the actual angular input. The bound does not assert that $g_R\mathsf B$ is a bounded global operator.

For a fixed-rank primitive sequence $q_j\downarrow0$, and for any prescribed $\delta_j\downarrow0$, there are radii $R_j$ with

$$
\boxed{
q_jR_j\longrightarrow\infty,\qquad
\delta_jq_jR_j\longrightarrow0,\qquad
\left\|
\frac{\chi_{\delta_j}(H/q_j^2)W_j}{q_j}
-
\frac{s+q_j}{3q_j}\chi_{\delta_j}(H/q_j^2)
P(I-P_{E_j})(1-g_{R_j})\mathsf B\Psi_j
\right\|\longrightarrow0.
}
\tag{5}
$$

Thus any surviving charge-normalized capture is supplied by the displayed outer angular input. This strengthens the distinction between input localization and the output wavelength escape proved in [the charge-scale transfer](point-ward-capture-scale.md). No bound tending to zero for the outer term in (5) is obtained here.

## Conditional averaging of the angular operator

On $\mathcal H_+=\mathbf1_{(0,\infty)}(H)\mathcal H$, let $L_\alpha=Q_\alpha/s$, and average over the $2^{16}$ ordered Clifford words:

$$
\mathcal E(A)
=2^{-16}\sum_I L_I P_+ A P_+L_I^*,
\qquad P_+=\mathbf1_{(0,\infty)}(H).
\tag{6}
$$

For bounded $A$, this is the actual completely positive conditional mean from [the preceding calculation](point-resonant-conditional-mean.md). On an actual primitive point multiplet, the finite sum also defines $\mathcal E(A)\Psi$ whenever $A\Psi$ has the required polynomial domain, and $\mathcal E(A)\Psi=P(A\Psi)$.

Put $f=r^2/2$. The physical scalar symbol gives $C_\alpha=i[Q_\alpha,f]$. Since $s$ commutes with every normalized charge and the averaging is invariant under conjugation by $L_\alpha$,

$$
\begin{aligned}
\mathcal E(C_\alpha L_\alpha)
&=i\mathcal E(sL_\alpha fL_\alpha-fs)
=i[s,\mathcal E(f)],\\
\mathcal E(L_\alpha C_\alpha)
&=\mathcal E(C_\alpha L_\alpha).
\end{aligned}
\tag{7}
$$

Positive-energy compressions are implicit in these products. In particular,

$$
\boxed{
\mathcal E(\mathsf B)=[s,[s,\mathcal E(f)]],
\qquad
\mathcal E(\mathsf B)\Psi=(s-q)^2Pf\Psi=P\mathsf B\Psi.
}
\tag{8}
$$

The second equality is an actual vector identity on the primitive domain. The unbounded first equality is a form identity on the common domain, not an assertion that the global angular operator is bounded. The bounded localized version below avoids any unbounded conditional-mean product.

## The exact derivative term created by localization

For real smooth compactly supported radial $g$, define

$$
G_g(r)=\int_0^r t\,g(t)\,dt,\qquad
h_g(r)=rg'(r).
\tag{9}
$$

Both $G_g$ and $h_g$ are bounded. In particular $G_g$ is constant beyond the support of $g$, and need not be compactly supported. The physical scalar symbol gives $[Q_\alpha,G_g]=-igC_\alpha$. Therefore

$$
\begin{aligned}
\operatorname{av}_\alpha[Q_\alpha,[Q_\alpha,G_g]]
&=-i\operatorname{av}_\alpha
\left([Q_\alpha,g]C_\alpha+g[Q_\alpha,C_\alpha]\right)\\
&=g\mathsf B-\frac12h_g,
\end{aligned}
\tag{10}
$$

because $[Q_\alpha,g]=-i(g'/r)C_\alpha$ and $C_\alpha^2=r^2/2$. This also retains the exact commutation $[\mathsf B,g]=0$.

Averaging (10) gives

$$
\boxed{
\mathcal E(g\mathsf B)
=[s,[s,\mathcal E(G_g)]]+\frac12\mathcal E(h_g),
\qquad
P(g\mathsf B\Psi)
=(s-q)^2P(G_g\Psi)+\frac12P(h_g\Psi).
}
\tag{11}
$$

Here $\mathcal E(G_g)$ and $\mathcal E(h_g)$ are bounded operators. For a finite positive-energy interval $J=[u,v]$, the double-commutator expression in (11), compressed on both sides by $P_J=\mathbf1_J(H)$, is bounded and obeys

$$
\left\|
P_J\mathcal E(g\mathsf B)P_J
-\frac12P_J\mathcal E(h_g)P_J
\right\|
\le(\sqrt v-\sqrt u)^2\|G_g\|.
\tag{12}
$$

Indeed $P_J$ commutes with $s$, so this is the double commutator of the bounded $s_J$ with $P_J\mathcal E(G_g)P_J$. Subtracting the midpoint of the interval of $s_J$ before taking each commutator proves the displayed constant.

The domain justification is direct. On finite energy intervals the weak expression $HG_g+G_gH-2Q_\alpha G_gQ_\alpha$ is bounded as a form, since $G_g$ is bounded. Its scalar-gradient identity agrees with (10) on the physical core. Finite charge averaging and closure then give (11)–(12). No derivative of a sharp spectral projection is taken.

The whole physical energy atom of the localized angular operator is explicit:

$$
\boxed{
P_EP(g\mathsf B\Psi)=\frac12P_EP(h_g\Psi),\qquad
P_E\frac{s+q}{3}P(g\mathsf B\Psi)
=\frac q3P_EP(h_g\Psi).
}
\tag{13}
$$

Its expectation against $\Psi$ is the radial flux

$$
\langle\Psi,g\mathsf B\Psi\rangle_{\rm col}
=\frac12\langle h_g\rangle_\Psi.
\tag{14}
$$

In particular, whenever $\langle h_g\rangle_\Psi\ne0$, the localized source in (13) has a nonzero component of norm at least $q|\langle h_g\rangle_\Psi|/3$ at the original atom. That is precisely an atom killed by the global source $W$. A lower bound obtained by retaining this localized atom is not a lower bound for the source in (2).

## Localization before the physical filter

For $g_R$ from (3), write $G_R=G_{g_R}$ and $h_R=rg_R'$. Then $\|G_R\|\le C_gR^2$, while $h_R$ is bounded by $C_g$ and supported in $R\le r\le2R$. On the support of $\chi_\delta(H/q^2)$,

$$
|s-q|\le2\delta q,\qquad
\frac{s+q}{3q}\le C,\qquad
\left\|
\chi_\delta(H/q^2)(s-q)^2P(G_R\Psi)
\right\|
\le C_g\delta^2q^2R^2.
\tag{15}
$$

Apply $I-P_E$ to (11), then use (15) and $\|h_R\Psi\|\le C_g\|\mathbf1_{\{R\le r\le2R\}}\Psi\|$. This proves (4), including the whole-atom removal.

The exact global decomposition is

$$
\frac{\chi_\delta(H/q^2)W}{q}
=\mathcal L_{q,\delta,R}
+\frac{s+q}{3q}\chi_\delta(H/q^2)
P(I-P_E)(1-g_R)\mathsf B\Psi.
\tag{16}
$$

No cutoff is moved through $P$, $P_E$ or the energy filter. For $R=A/q_j$ with fixed $A$, the annular term in (4) tends to zero by the actual [point-state wavelength escape](stopped-wavelength-escape.md). The first term in (4) tends to zero whenever $\delta_j\to0$.

For the stronger moving-radius statement, choose $a_j\to\infty$ so slowly that $\|\mathbf1_{\{q_jr\le2a_j\}}\Psi_j\|\to0$, and set

$$
A_j=\min\{a_j,\delta_j^{-1/2}\},\qquad
R_j=A_j/q_j.
\tag{17}
$$

Then $A_j\to\infty$, $\delta_jA_j\le\sqrt{\delta_j}\to0$, and the annular term is bounded by the norm on $q_jr\le2a_j$. Equations (4) and (16) prove (5). This selection uses no upper position moment or angular graph-tail bound.

The double-commutator term alone, corresponding to the bounded primitive $G_R$, has charge-normalized norm $O((\delta qR)^2)$. The derivative term in (11) is essential for the actual localized angular input. Dropping it would lose both the whole-atom flux (13) and the annular term in (4).

## The covariance that radial flux does not control

The conditional mean is not multiplicative on radial observables. On the actual point multiplet,

$$
\boxed{
\left(\mathcal E(g\mathsf B)-\mathcal E(g)\mathcal E(\mathsf B)\right)\Psi
=P g(I-P)\mathsf B\Psi.
}
\tag{18}
$$

For example, $\mathcal E(\mathsf B)\Psi=P\mathsf B\Psi$ lies in the intertwiner space, so applying $\mathcal E(g)$ to it gives $PgP\mathsf B\Psi$. This proves (18) directly from the finite charge average.

Consequently the exact radial flux splits as

$$
\begin{aligned}
\Phi_g:=\frac12\langle rg'\rangle_\Psi
&=\langle Pg\Psi,P\mathsf B\Psi\rangle+\kappa_g,\\
\kappa_g
&=\langle(I-P)g\Psi,(I-P)\mathsf B\Psi\rangle.
\end{aligned}
\tag{19}
$$

The complement $I-P$ includes the physical zero component. Individual terms on the right can be complex, though their sum is real. Signed comparisons use their real parts; the estimates below use moduli.

There is an exact Dirichlet budget for this defect. Put

$$
\mathcal D_\alpha=Q_\alpha-q\mathsf R_\alpha,\qquad
\mathcal N_q=\operatorname{av}_\alpha\mathcal D_\alpha^2,\qquad
F=f\Psi,\qquad
a=\frac12\langle r^2\rangle_\Psi,\qquad
a_g=\frac12\langle|g'|^2\rangle_\Psi.
\tag{20}
$$

Then $\mathcal N_qF=\mathsf B\Psi$, $\|\mathcal N_q^{1/2}F\|^2=a$ and $\|\mathcal N_q^{1/2}g\Psi\|^2=a_g$. The projection $P$ commutes with $\mathcal N_q$, and its restriction there is $(s-q)^2$. Therefore

$$
\boxed{
|\kappa_g|
\le
\sqrt{
\left(a_g-\|(s-q)Pg\Psi\|^2\right)
\left(a-\|(s-q)PF\|^2\right)
}.
}
\tag{21}
$$

This follows by writing $\kappa_g$ as the pairing of $\mathcal N_q^{1/2}(I-P)g\Psi$ and $\mathcal N_q^{1/2}(I-P)F$. The same decomposition identifies the resonant term in (19) with $\langle(s-q)Pg\Psi,(s-q)PF\rangle$. In particular the simpler covariance bound $\sqrt{aa_g}$ can cover the entire elementary flux bound $|\Phi_g|\le\sqrt{aa_g}$. These actual estimates supply no strictly positive resonant remainder by themselves; no artificial response measure is used to make that observation.

One can state precisely what a radial capture proof would still need. Let

$$
T_{g,\delta}
=\langle Pg\Psi,(1-\chi_\delta(H/q^2))P\mathsf B\Psi\rangle.
$$

If $Pg\Psi\ne0$, the original source satisfies

$$
\boxed{
\left\|\frac{\chi_\delta(H/q^2)W}{q}\right\|
\ge
\frac{1+\sqrt{1-2\delta}}{3}\,
\frac{\left(|\Phi_g|-|\kappa_g|-|T_{g,\delta}|\right)_+}
{\|Pg\Psi\|}.
}
\tag{22}
$$

Indeed (19) splits into the filtered resonant pairing, $\kappa_g$ and $T_{g,\delta}$, and the multiplier $(s+q)/(3q)$ is bounded below by the displayed constant on the filtered support. A uniform positive remainder in (22) is not proved. Neither the sign of a local radial flux nor positivity of $\mathcal E(f)$ bounds its two displayed losses.

## The exact canonical free-center mean

There is a useful exact comparison on an actual canonical product, before any claim of transfer from the physical angular input. Let

$$
\mathscr H=H_s+H_z,\qquad
H_z=\frac{|p_z|^2}{2},\qquad
T_\alpha^2=\mathscr H,\qquad
\sigma=\sqrt{\mathscr H},\qquad
f_z=\frac{|z|^2}{2}.
\tag{23}
$$

The proper physical children and their gradings are retained in $H_s$ and $T_\alpha$. Define $\mathcal E_{\rm can}$ by the same complete normalized-charge average, now with $\Lambda_\alpha=T_\alpha/\sigma$. Let

$$
\mathsf B_z
=\operatorname{av}_\alpha[T_\alpha,[T_\alpha,f_z]].
$$

Then its finite averaged expression has the bounded extension

$$
\boxed{
\mathcal E_{\rm can}(\mathsf B_z)
=-\frac{H_z}{2\mathscr H}
\quad\hbox{on }\operatorname{Ran}\mathbf1_{(0,\infty)}(\mathscr H),
\qquad
\|\mathcal E_{\rm can}(\mathsf B_z)\|\le\frac12.
}
\tag{24}
$$

This is an identity for the complete average. Individual energy-windowed angular terms need not be bounded.

To prove it, Fourier transform only the free coordinate. On the common smooth positive-energy core, each normalized word $\Lambda_I(p)$ commutes with $H_s$ and $\sigma(p)=\sqrt{H_s+|p|^2/2}$. Direct differentiation gives

$$
\mathcal E_{\rm can}(f_z)
=-\frac12\Delta_p
-2^{-16}\sum_I\Lambda_I(\partial_a\Lambda_I^*)\partial_a
-2^{-17}\sum_I\Lambda_I\Delta_p\Lambda_I^*.
\tag{25}
$$

Repeated free indices are summed. Every first- and zero-order coefficient in (25) commutes with $H_s$, hence with $\sigma$. Its second commutator with $\sigma$ vanishes. The principal term gives

$$
[\sigma,[\sigma,-\tfrac12\Delta_p]]
=-|\nabla_p\sigma|^2
=-\frac{|p|^2}{4\mathscr H}
=-\frac{H_z}{2\mathscr H}.
\tag{26}
$$

The normalized-charge algebra used in (7)–(8), now for $f_z$, proves (24).

For the domain statement, take smooth compactly supported free-momentum columns in bounded $H_s$ spectral subspaces, with a smooth total-energy cutoff away from zero. The normalized charge words and their momentum derivatives preserve this common core. For smooth compact positive-energy cutoffs $a,b$, the finite average $a(\mathscr H)\mathcal E_{\rm can}(\mathsf B_z)b(\mathscr H)$ agrees there with the bounded multiplier $-a(\mathscr H)b(\mathscr H)H_z/(2\mathscr H)$. Its closure is unique. Exhausting positive energy gives the extension in (24); sharp windows may then be applied to that bounded extension.

## The critical residual in the free angular identity

Formula (24) gives a direct quantitative statement about an actual canonical charge residual. Suppose $\eta$ is supported in

$$
\frac{q^2}{2}\le\mathscr H\le\frac{3q^2}{2},
\qquad
r_\alpha=(T_\alpha-q\mathsf R_\alpha)\eta,
\qquad |z|r_\alpha\in L^2.
\tag{27}
$$

Initially take $\eta$ in the common angular graph core, and let $d=\dim z$. The explicit bound is

$$
\boxed{
\left\langle\eta,\frac{H_z}{\mathscr H}\eta\right\rangle
\le 2\sqrt2\,\|\eta\|\||z|r\|_{\rm rms}
+\frac{\sqrt{2d}}q\,\|\eta\|\|r\|_{\rm rms}.
}
\tag{28}
$$

Single-charge averaging suffices to prove this sharper constant. Put $\mathsf B_{z,\alpha}=[T_\alpha,[T_\alpha,f_z]]$, $\mathcal D_\alpha=T_\alpha-q\mathsf R_\alpha$ and $\mathcal K_\alpha U=\Lambda_\alpha U\Gamma_\alpha$. The exact identities are

$$
\begin{aligned}
\frac12\left(
\mathsf B_{z,\alpha}
+\Lambda_\alpha\mathsf B_{z,\alpha}\Lambda_\alpha
\right)
&=-\frac{H_z}{2\mathscr H},\\
\mathcal D_\alpha\mathcal K_\alpha
&=\mathcal K_\alpha\mathcal D_\alpha,\\
\sum_a(\partial_a\Lambda_\alpha)^*(\partial_a\Lambda_\alpha)
&=\frac d{2\mathscr H}-\frac{|p|^2}{4\mathscr H^2}
\le\frac d{q^2}
\quad\hbox{on the band in (27).}
\end{aligned}
\tag{29}
$$

For the first identity, write $T_\alpha=S_\alpha+\sum_ap_aA_{\alpha,a}$, with the actual graded free Clifford matrices satisfying $A_{\alpha,a}^2=1/2$ and $\{T_\alpha,A_{\alpha,a}\}=p_a$. In momentum variables $\mathsf B_{z,\alpha}=-d/2-\sum_a[A_{\alpha,a},T_\alpha]\partial_a$. Conjugation by $\Lambda_\alpha$ changes the sign of every derivative coefficient. Using $\partial_a\Lambda_\alpha=A_{\alpha,a}/\sigma-p_a\Lambda_\alpha/(2\sigma^2)$, the remaining scalar term is $-|p|^2/(4\mathscr H)$. The same derivative formula gives the last line of (29). The middle identity follows from the left and right charge actions.

It follows that the residual of $\mathcal K_\alpha\eta$ has weighted norm at most $\||z|r_\alpha\|+\sqrt d\,\|r_\alpha\|/q$, with the same unweighted norm. No sum over charge words is needed for this estimate.

For any vector $v$ on this core, the double-commutator form gives

$$
\langle v,\mathsf B_{z,\alpha}v\rangle
=2\operatorname{Re}
\langle\mathcal D_\alpha v,-iC_{z,\alpha}v\rangle,
\qquad C_{z,\alpha}^2=|z|^2/2.
\tag{30}
$$

Move the free radius to the residual in this pairing and use Cauchy–Schwarz. Apply (30) to $\eta$ and $\mathcal K_\alpha\eta$, use the first line of (29) and normalized column-trace cyclicity, and then average over $\alpha$. Cauchy–Schwarz over the sixteen rows gives exactly (28).

The extension requires only the weighted residuals in (27), not $z\eta\in L^2$. Choose a smooth energy filter $b$ equal to one on that band and supported in a slightly larger positive band, and set $\eta_R=b(\mathscr H/q^2)\chi(z/R)\eta$. Its residual is $b\chi r_\alpha+b[T_\alpha,\chi]\eta$. The commutator $[z,b(\mathscr H/q^2)]$ is bounded, and $z[T_\alpha,\chi(z/R)]\eta\to0$ because its bounded coefficient lies in an escaping spatial annulus. Hence $\eta_R\to\eta$ and its residual converges to $r_\alpha$ in the full $z$-weighted graph norm. Applying the preceding identity and passing to the limit proves (28); shrinking the enlarged energy band recovers the displayed constants.

For the complete canonical coefficient of a physical point sequence, take a fixed smooth total-energy filter equal to one near $q_j^2$ and supported in the band of (27). The actual residual after this filter is the same ordered filter applied to the full source. The accepted unweighted source estimate is $o(q_j)$. At fixed rank and $\|\eta_j\|\le1$, a lower bound $\liminf_j\langle\eta_j,H_z\mathscr H^{-1}\eta_j\rangle\ge\beta>0$ therefore forces $\liminf_j\||z|r_j\|_{\rm rms}\ge\beta/(2\sqrt2)$. Conversely a proof that this critical weighted residual tends to zero would make that free kinetic fraction vanish. When rank varies, the factor $\sqrt d\,\|r_j\|/q_j$ must remain in the estimate.

The position weight in (28) is indispensable in this argument. Norm concentration in the canonical resonant polarization does not control an unbounded angular pairing. The bounded negative conditional mean in (24) cannot be substituted into that pairing without the displayed weighted residual or an equivalent angular graph estimate.

## Remaining question

The physical identity gives the explicit outer angular input in (5), and the covariance identity gives the losses required for a radial lower-capture argument in (22). Both are actual quantities of the originating point multiplet. Neither has been bounded strongly enough to decide whether the complete charge-normalized Ward source vanishes or retains norm.

The companion [angular connection limit](point-angular-connection-limit.md) isolates the complete surviving angular connection column before physical energy filtering. Moving the whole physical filter through the analysis on $\mathsf B\Psi$ remains a separate comparison; the large unfiltered angular vector cannot be replaced by its bounded filtered image in that defect. The canonical identity (24) preserves this distinction and retains the complete child Hamiltonian.

The results establish input localization, an exact atom correction, a physical conditional covariance and a canonical free-kinetic residual bound. They do not construct or exclude the increasing-rank positive point sequence of the original finite-mass problem.

## Provenance

The own-unit entry was reread in full for batch 83. The actual angular Ward identity, primitive domains, complete charge conditional mean, fixed-rank wavelength escape and charge-normalized source bounds are accepted own-unit inputs. The lead derived the localized-input theorem, moving-radius consequence and critical canonical residual estimate. A focused helper derived the conditional angular average, radial covariance and exact free-center mean; a separate focused helper developed the companion complete angular connection limit. The Markdown style skill is applied. No external source, other research unit, forum, old-note edit, shared metadata change or commit is part of this route. New conclusions await independent review.
