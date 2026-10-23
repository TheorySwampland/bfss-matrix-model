# Buffered radial heat transfer

A current supported beyond twice a Dirichlet radius has the same unnormalized heat trace in the full physical problem and the exterior Dirichlet problem, up to an exponentially small error. The estimate holds for the complete radial interpolation, includes observables bounded as energy forms, and therefore covers both the normalized source current and the localized radial kinetic term. After normalization by the original full Gibbs partition function, the error divided by the squared mass is integrable and tends to zero with rank.

The comparison retains the exterior partition weight. It does not assert that the normalized full and exterior Gibbs states are close. The proof uses radial finite propagation, a localized energy identity, and Schatten factorization; it requires no pointwise positivity of the fermionic interaction or of a matrix heat kernel.

The [entry](../ENTRY.md) was read in full, and the Markdown style skill was applied. The inputs are the [polar supercharge form](polar-supercharge-form.md), the [angular heat comparison](angular-heat-trace-reduction.md), the [actual logarithmic energy bound](../../bfss-low-temperature-energy/work/thermal-scaling.md#logarithmic-bound), and the observables defined in [exterior radial current Dyson](exterior-radial-current-dyson.md) and [radial reference current response](radial-reference-current-response.md). The deduction below has not undergone independent review.

## Physical family

Fix one original supercharge index, suppress that index, and put

\[
d_N=N^2-1,\qquad
y=\frac{|X|}{\sqrt{2N}},\qquad
\eta_N=\frac1{2N},\qquad a_N=\eta_N^2.
\]

On the original physical radial half-density space define

\[
\begin{aligned}
S(y)&=iUA(y),& M(y)&=S(y)^2=A(y)^2,\\
H_{\rm ref}&=-a_N\partial_y^2+M(y)+sN^2y^2,
&V_{\rm rad}&=-\eta_NS'(y),\\
H_t&=H_{\rm ref}+tV_{\rm rad},&& |t|\le1.
\end{aligned}
\tag{1}
\]

Here the prime is the \(y\) derivative, and \(s>0\). The operator \(H_1=H_s\) is the original Hamiltonian. The radial unitary is independent of \(y\), so

\[
UH_{\rm ref}U=H_{\rm ref},\qquad
UV_{\rm rad}U=-V_{\rm rad},\qquad
H_t=\frac{1+t}{2}H_s+\frac{1-t}{2}UH_sU\succeq0.
\tag{2}
\]

All equalities between unbounded operators are first understood on the common physical core and then as closed-form identities.

For \(R\ge1\), let \(H_t^R\) be the Friedrichs restriction to \(y>R\), with Dirichlet form at \(R\). Write \(\iota_R\) for extension by zero and set

\[
\begin{aligned}
P_t(\tau)&=e^{-\tau H_t},&
P_t^R(\tau)&=\iota_Re^{-\tau H_t^R}\iota_R^*,\\
D_t(\tau)&=P_t(\tau)-P_t^R(\tau),&
Z_t(\tau)&=\operatorname{Tr}P_t(\tau),\\
Z_t^R(\tau)&=\operatorname{Tr}P_t^R(\tau),&
Z(\tau,s)&=\operatorname{Tr}e^{-\tau H_s}.
\end{aligned}
\tag{3}
\]

Dirichlet compression and trace convexity give

\[
\boxed{Z_t^R(\tau)\le Z_t(\tau)\le Z(\tau,s),\qquad |t|\le1.}
\tag{4}
\]

For the second inequality, apply convexity of \(\operatorname{Tr}e^{-\tau H}\) to (2); the endpoint traces are equal by unitary conjugacy. Finite form-core compressions and heat-trace convergence justify this argument without assuming operator monotonicity of the exponential.

## Common energy form

There are numerical constants \(C_0,C\), independent of \(N,s,t\), such that

\[
\boxed{
K:=H_{\rm ref}+1\preceq C(H_t+\mu_N),\qquad
\mu_N=C_0d_N^{1/3}+1.
}
\tag{5}
\]

Here is a direct single-index justification. Write \(B=K_{\rm ang}+V+\mathcal F\), where \(V\) is the original quartic potential. The polar arguments in the angular heat comparison hold for an individual index because \(L_\alpha^2=V\). They give, at fixed radius \(r\),

\[
B\succeq\frac15A^2-f_Nr,
\qquad
B\succeq\frac12A^2-
\frac{14c^2}{r^2}-\frac{3c\sqrt{f_N}}{\sqrt r},
\tag{6}
\]

where \(c=(2N)^{-1/2}\) and \(f_N=\sqrt{32Nd_N}\). Use the first inequality for \(r\le(c^2/f_N)^{1/3}\) and the second for larger \(r\). This proves

\[
B\succeq\frac15A^2-C_0d_N^{1/3},
\qquad C_0=17\,2^{4/3}.
\]

Consequently \(H_s\succeq H_{\rm ref}/5-C_0d_N^{1/3}\). Conjugation by \(U\) preserves \(H_{\rm ref}\), so (2) proves the same lower bound for every \(H_t\). This proves (5), also after Dirichlet restriction.

These bounds identify equivalent form domains after addition of a constant. Smooth radial multipliers with bounded derivative preserve those domains. For a real such multiplier \(g\), the scalar localized identity is

\[
q_t[gu]=\operatorname{Re}q_t[u,g^2u]
+a_N\|g'u\|^2,
\tag{7}
\]

where \(q_t\) is the form of \(H_t\). Every angular term commutes with \(g\).

## One-leg boundary estimate

Let \(g\) be a bounded radial multiplier supported in \(y\ge R+\rho\), with \(\rho>0\). Then

\[
\boxed{
\|D_t(\tau)g\|,\ \|gD_t(\tau)\|
\le2\|g\|_\infty
\exp\left[-\frac{\rho^2}{4a_N\tau}\right].
}
\tag{8}
\]

The argument uses positivity of the self-adjoint operators in (2), not positivity of their matrix-valued potentials. For a real bounded Lipschitz radial weight \(\phi\), the scalar kinetic term gives

\[
\operatorname{Re}q_t[e^{-\phi}u,e^\phi u]
=q_t[u]-a_N\|\phi'u\|^2
\ge-a_N\|\phi'\|_\infty^2\|u\|^2.
\]

The usual weighted-semigroup argument therefore gives radial Davies--Gaffney estimates. These imply finite propagation of \(\cos(v\sqrt{H_t})\) at radial speed \(\sqrt{a_N}\); the equivalence follows from [Coulhon and Sikora, Theorem 3.4](https://arxiv.org/abs/math/0609429). The proof uses support projections and Hilbert-space pairings and applies to the angular Hilbert-space-valued radial problem.

Before time \(\rho/\sqrt{a_N}\), a full wave initiated in the support of \(g\) remains strictly beyond the Dirichlet wall. Its restriction is the exterior weak wave solution with the same initial data. Local equality of the forms and uniqueness therefore give

\[
\left[
\cos(v\sqrt{H_t})-
\iota_R\cos(v\sqrt{H_t^R})\iota_R^*
\right]g=0,
\qquad |v|<\rho/\sqrt{a_N}.
\tag{9}
\]

One first uses smooth supported finite-energy data and then density. The Gaussian wave formula

\[
e^{-\tau H}
=\frac1{\sqrt{\pi\tau}}
\int_0^\infty e^{-v^2/(4\tau)}\cos(v\sqrt H)\,dv
\]

and the bound \(\|\cos(v\sqrt H)\|\le1\) prove (8): the omitted Gaussian tail is at most \(2e^{-\rho^2/(4a_N\tau)}\). The adjoint gives the other one-leg estimate. In particular, there is no omitted factor \(e^{\tau\mu_N}\); the shift in (5) is only needed for the energy form.

## Energy-graph boundary estimate

Choose a fixed-shape smooth cutoff \(\zeta\) satisfying

\[
0\le\zeta\le1,\qquad
\zeta=0\text{ for }y\le3R/2,\qquad
\zeta=1\text{ for }y\ge2R,\qquad
\|\zeta'\|_\infty\le C/R.
\tag{10}
\]

Thus the support of \(\zeta\), and of \(\zeta'\), is a distance at least \(\rho=R/2\) from the wall. Put

\[
\mathcal P_\tau^2=
\mu_N+\tau^{-1}+a_N\|\zeta'\|_\infty^2.
\]

The needed operator estimate is

\[
\boxed{
\|K^{1/2}\zeta D_t(\tau)\|
\le C\mathcal P_\tau
\exp\left[-\frac{\rho^2}{8a_N\tau}\right].
}
\tag{11}
\]

To prove it, take \(u=D_t(\tau)v\). Although the extended Dirichlet heat solution can have a boundary distribution when the full differential expression is applied, that distribution is outside the support of \(\zeta\). In the localized form pairing, (7) therefore gives

\[
q_t[\zeta u]
=\operatorname{Re}\left\langle
\zeta^2u,
H_tP_t(\tau)v-
\iota_RH_t^Re^{-\tau H_t^R}\iota_R^*v
\right\rangle
+a_N\|\zeta'u\|^2.
\tag{12}
\]

Both heat generators on the right have operator norm at most \((e\tau)^{-1}\). Apply (8) to \(\zeta\) and \(\zeta'\), add \(\mu_N\|\zeta u\|^2\), and use (5). The resulting bound is at most a constant times

\[
\left(\tau^{-1}+\mu_N+a_N\|\zeta'\|_\infty^2\right)
e^{-\rho^2/(4a_N\tau)}\|v\|^2,
\]

which proves (11). This is a localized energy argument; it does not estimate a radial derivative by the indefinite angular potential alone.

The same localized identity without the boundary difference proves

\[
\|K^{1/2}\zeta P_t(\tau)\|,
\quad
\|K^{1/2}\zeta\iota_Re^{-\tau H_t^R}\|
\le C\mathcal P_\tau.
\tag{13}
\]

Factor each heat operator at \(\tau/2\), use the trace ideal inequality, and then (4). Equations (11)--(13) imply

\[
\begin{aligned}
\|K^{1/2}\zeta D_t(\tau)\|_1
&\le C\mathcal P_\tau Z_t(\tau/2),\\
\|K^{1/2}\zeta D_t(\tau)\|_2
&\le C\mathcal P_\tau
e^{-\rho^2/(16a_N\tau)}\sqrt{Z_t(\tau/2)},\\
\|K^{1/2}\zeta P_t(\tau)\|_2
+\|K^{1/2}\zeta P_t^R(\tau)\|_2
&\le C\mathcal P_\tau\sqrt{Z_t(\tau)}.
\end{aligned}
\tag{14}
\]

The second line uses \(\|A\|_2^2\le\|A\|\|A\|_1\). These estimates use smaller positive heat times, not a claim that a bounded multiplier is contractive in a thermal graph norm.

## Form-observable trace comparison

Let \(O\) be a self-adjoint quadratic-form observable satisfying

\[
O=\zeta O\zeta,
\qquad
C_O:=K^{-1/2}OK^{-1/2}\in\mathcal B(\mathscr H),
\qquad \|C_O\|\le b_O.
\tag{15}
\]

Then, with \(\tau=\beta/2\),

\[
\boxed{
\begin{aligned}
&\left|\operatorname{Tr}\left[O\bigl(P_t(\beta)-P_t^R(\beta)\bigr)\right]\right|\\
&\quad\le
C b_O\mathcal P_{\beta/2}^2
\exp\left[-\frac{N^2R^2}{8\beta}\right]
\sqrt{Z_t(\beta/4)Z_t(\beta/2)}.
\end{aligned}
}
\tag{16}
\]

Indeed, set

\[
X=K^{1/2}\zeta P_t(\tau),\qquad
Y=K^{1/2}\zeta P_t^R(\tau).
\]

Since \(O=\zeta K^{1/2}C_OK^{1/2}\zeta\), the trace difference is
\(\operatorname{Tr}C_O(XX^*-YY^*)\). Its absolute value is at most

\[
b_O\|X-Y\|_2(\|X\|_2+\|Y\|_2).
\]

Insert (14), use \(a_N=(4N^2)^{-1}\), and \(\rho=R/2\). This proves (16). The Hilbert--Schmidt factors also define the unbounded-observable traces and justify their form-core cutoff limits.

## Current and localized kinetic term

Let \(0\le f\le1\) vanish on \(y\le2R\). The odd normalized current used in the exterior Dyson calculation is

\[
\widehat J_f=-\frac{2yfS}{N}.
\]

Since \(y,f,S\) commute on angular fibers,

\[
|\widehat J_f|
\preceq\frac{M+sN^2y^2}{N^2\sqrt s}
\preceq\frac{K}{N^2\sqrt s}.
\tag{17}
\]

Thus (15) holds with \(b_O=(N^2\sqrt s)^{-1}\). No derivative of \(f\) is needed for this current comparison.

For the full source current, assume \(f\) is smooth and put \(h=yf\). Its normalized expression is

\[
\frac{J_f}{N^2}=\frac{h'}{2N^2}+\widehat J_f.
\tag{18}
\]

If \(\|h'\|_\infty\le C_f\), the contact has graph constant \(C_f/(2N^2)\), so the full current has \(b_O\le C_f/(N^2\sqrt s)\) for \(0<s\le1\).

The localized radial kinetic observable in the cutoff virial identity is

\[
\mathcal T_h=\frac{a_N}{N^2}p_yh'p_y,
\qquad p_y=-i\partial_y.
\tag{19}
\]

It satisfies

\[
|\langle u,\mathcal T_hu\rangle|
\le\frac{\|h'\|_\infty}{N^2}
\langle u,T_{\rm rad}u\rangle
\le\frac{\|h'\|_\infty}{N^2}\langle u,Ku\rangle.
\tag{20}
\]

The support condition in (15) holds as a form identity: \(h'\) vanishes where \(\zeta\ne1\), and \(h'\zeta'=0\). Hence (16) applies with \(b_O=\|h'\|_\infty/N^2\). No self-adjoint half-line momentum is required. When \(h'\ge0\), this is a positive energy-form observable.

This transfers precisely the cutoff kinetic term in the reference virial formula. For example, any available full-reference bound on \(\langle T_{\rm rad}\rangle_{\rm ref}/N^2\) also bounds

\[
\frac{Z_0^R(\beta)}{Z(\beta,s)}
\langle\mathcal T_h\rangle_{0,R}
\]

up to (16), because \(Z_0/Z\le1\) and (20). It does not require a separate bound on the normalized exterior kinetic expectation. At \(t=1\), the established [actual radial kinetic bound](radial-kinetic-pressure.md) supplies the corresponding full-state input on compact positive mass intervals. No uniform small-mass extension of that kinetic bound is inferred here.

## Actual normalization and mass ordering

Fix a compact positive inverse-temperature interval \(I\), and enlarge it to contain every \(\beta/4\), \(\beta/2\), and \(\beta\) used above. The actual energy estimate implies

\[
\log\frac{Z(\beta/4,s)}{Z(\beta,s)}
\le C_I N^2\ell(s),\qquad
\ell(s)=\log(e/s),\qquad 0<s\le1.
\tag{21}
\]

Together with (4), equation (16) therefore gives, uniformly in \(|t|\le1\),

\[
\boxed{
\begin{aligned}
&\frac{\left|\operatorname{Tr}\left[O\bigl(P_t(\beta)-P_t^R(\beta)\bigr)\right]\right|}{Z(\beta,s)}\\
&\quad\le C_I b_O
\left(N^{2/3}+1+\frac1{N^2R^2}\right)
\exp\left[-\frac{N^2R^2}{8\beta}+C_I N^2\ell(s)\right].
\end{aligned}
}
\tag{22}
\]

Choose

\[
R(s)^2=R_0^2s^{-\delta},\qquad 0<\delta<1.
\tag{23}
\]

Since \(\sup_{0<s\le1}s^\delta\ell(s)<\infty\), one can choose \(R_0\), depending only on \(I,\delta\) and the fixed cutoff shape, so large that the exponential in (22) is at most
\(e^{-c_{I,\delta}N^2s^{-\delta}}\). The exterior Dyson condition \(sR(s)^2\le C_0\) remains valid with the fixed constant \(C_0=R_0^2\).

Let \(\operatorname{Err}_O\) denote the left side of (22). For the normalized full source current and the normalized kinetic observable, respectively,

\[
\boxed{
\begin{aligned}
\frac{\operatorname{Err}_{J_f/N^2}}s
&\le C_{I,f}N^{-4/3}s^{-3/2}
e^{-c_{I,\delta}N^2s^{-\delta}},\\
\frac{\operatorname{Err}_{\mathcal T_h}}s
&\le C_{I,f}N^{-4/3}s^{-1}
e^{-c_{I,\delta}N^2s^{-\delta}}.
\end{aligned}
}
\tag{24}
\]

Both envelopes are integrable on \((0,1]\). Splitting off half of the exponential gives, after adjusting constants,

\[
\boxed{
\int_0^1\sup_{\beta\in I,\,|t|\le1}
\frac{\operatorname{Err}_{J_f/N^2}+\operatorname{Err}_{\mathcal T_h}}s\,ds
\le C_{I,f,\delta}N^{-4/3}e^{-c_{I,\delta}N^2/2}
\longrightarrow0.
}
\tag{25}
\]

Thus the boundary-transfer error can be removed before or after taking the positive lower mass cutoff to zero. This statement concerns the error, not the existence of an infrared limit for either current separately.

At the physical endpoint \(t=1\), the current comparison reads

\[
\left|
\left\langle\frac{J_f}{N^2}\right\rangle_{\rm full}
-\frac{Z_1^R(\beta)}{Z(\beta,s)}
\left\langle\frac{J_f}{N^2}\right\rangle_{1,R}
\right|
\le\operatorname{Err}_{J_f/N^2}.
\tag{26}
\]

The partition weight remains in (26), and is only bounded by one. The same estimates apply to a difference of two temperatures by summing the endpoint errors.

## Use with the exterior expansion

Equation (26) transfers the complete cutoff heat-current trace into the exterior Dirichlet problem. Every subsequent Dyson vertex can then be evaluated inside that Dirichlet problem using the established exterior theorem. A cutoff on the current alone was not assumed to keep intermediate vertices outside the wall.

The comparison is uniform for real \(|t|\le1\), but no differentiation of the exponentially small error in \(t\) is asserted. In particular, this note does not claim an independent comparison of every full-space Dyson coefficient with its exterior counterpart. Such a coefficient comparison is unnecessary when the full physical numerator is first replaced by its exterior numerator and the exterior expansion is then applied there.

The kinetic version of (16) similarly transfers the localized term in the cutoff virial identity, with its partition weight retained. The retained radial commutator in the reference linear response remains a separate quantity; the present heat-boundary argument does not estimate that commutator or complete the original thermal proposition.
