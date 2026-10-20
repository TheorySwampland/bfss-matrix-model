# Critical intermediate bridge with a retained phase

Date: 2026-10-20. Batch: 067. The unit [ENTRY](../ENTRY.md) was reread in full.

This note connects the outer shrinking endpoint of the actual tail to the fixed-detuning bulk. The main result is an outgoing mixed \(C^1\) estimate for the source coordinates delivered by the actual tail. The two source phase derivatives have different sizes, and keeping that distinction removes an apparent inverse-detuning obstruction.

An incoming passage has a different derivative estimate. Its scalar derivatives need not stay bounded. A separate Volterra estimate below allows their localized growth while controlling the weighted clock derivatives. Neither statement alone asserts the full return-map cone condition or an infinite survivor.

## Scale and phase convention

Write

$$
\kappa=\widehat\kappa_n,\qquad
v\asymp_H\mathcal S_n\asymp_H\kappa^2,\qquad
h=\kappa^{3/4}.
\tag{1}
$$

Let \(d\) be outward detuning from the current resonance on its stable side. Constant changes between physical and intrinsic detuning are immaterial in the estimates below. The bridge is

$$
h\le d\le\delta,
\tag{2}
$$

where \(\delta>0\) is fixed, sufficiently small that the frozen slow frequency has absolute value less than one eighth of the child frequency. The incoming version uses the stable side before the next resonance and reverses the orientation of (2).

Fix

$$
\frac{3\pi}{4}<\gamma<\pi,\qquad
\epsilon_n=e^{-\gamma n}.
\tag{3}
$$

Polynomial factors in \(n\) will be displayed as \(P(n)\). The quantities that tend to zero are

$$
\frac{v}{h^2}\longrightarrow0,\qquad
P(n)\frac{\epsilon_n}{h}\longrightarrow0.
\tag{4}
$$

The gap asymptotic \(\kappa\asymp e^{-\pi n}\) is used only for these comparisons.

Keep exactly the folded frame used at the outer endpoint of the inner tail:

$$
U=Q_n^{1/2}P_n^{-1}X
=\sqrt{I_{\mathrm{met}}}
\begin{pmatrix}\cos\vartheta\\-\sin\vartheta\end{pmatrix}.
\tag{5}
$$

The angle \(\vartheta\) is clockwise. With \(R(t)=e^{t\mathsf J}\), unfold by \(Z=2R(n\beta)U\), including the constant normalization appropriate to the canonical physical pair. Then

$$
I=\frac{|Z|^2}{2}=2I_{\mathrm{met}},\qquad
\phi=n\beta+\vartheta.
\tag{6}
$$

The harmless changes in reference frequency are included in the exact frame, rather than appended as a new phase gauge.

After canonical completion the child angle is \(B\). Define the current-resonance angle

$$
\theta=\phi-nB.
\tag{7}
$$

Before the small completion of the child coordinate, (7) equals the inner-tail angle \(\vartheta\) exactly. In particular, the bridge does not introduce an independently chosen child-periodic phase rotation at \(d=h\).

The normalized canonical scalar coordinates are

$$
\sigma=\frac{p}{2v},\qquad
\iota=\frac{I}{v^2}.
\tag{8}
$$

All statements concern a fixed compact positive scalar set with a positive speed margin throughout the bridge.

## Frozen sector and canonical connection

The exact canonical completion in the [bulk derivative note](anisotropic-critical-bulk-derivative.md) applies before taking any derivative estimate. For the unfolded physical frame \(T\), it is

$$
C_j=\frac12Z^TT^T\mathsf JT_jZ,\qquad
p_{\mathrm{old}}=p+C_e,\quad
K_{\mathrm{old}}=K+C_\beta,\quad
B=\beta+C_K.
\tag{9}
$$

Its Liouville identity and exact quadratic reduction remain valid. On the critical tube the implicit equation for the old child angle is invertible: its small parameter is bounded by a polynomial times \(I\epsilon_n/d^2\), in addition to the regular inverse-power terms.

The [frozen-metric derivative estimate](anisotropic-frozen-metric-derivative.md) separates an analytic regular part from a resonant part. A fixed number of physical parameter derivatives of the resonant part costs one additional inverse detuning:

$$
\partial_{\mathrm{par}}^r(\text{resonant part})
=O\!\left(P(n)\frac{\epsilon_n}{d^{r+1}}\right).
\tag{10}
$$

The regular part has analytic child-phase bounds of order \(n^{-2}\) for the symmetric metric correction. Its phase rotation is of order \(n^{-1}\). The frame can be taken with the same \(P_n,Q_n\) as (5): its initial rotation is fixed by that frame, and the remaining periodic rotation follows by integrating the scalar rotation rate after applying the positive metric. This operation introduces no additional small denominator in \(d\).

One further structural fact is needed; an undifferentiated norm bound alone would not give it. In folded variables,

$$
T_{\mathrm f}=N_{\mathrm{ref}}P_nQ_n^{-1/2}.
\tag{11}
$$

The term containing \((Q_n^{-1/2})_e\) in \(T_{\mathrm f}^T\mathsf J(T_{\mathrm f})_e\) is independent of the original child angle. It contains the strongest \(d^{-2}\) singularity. Derivatives of \(P_n\) are obtained from its finite-period definition and an analytic matrix logarithm; they have no inverse gap denominator. Conjugating them by \(Q_n^{-1/2}\) adds at most the smaller \(d^{-1}\) resonant factor. The [child-gauge construction](anisotropic-critical-tail-child-gauge.md) gives this exact separation.

In the variables \((B,\theta)\), call the mean over \(B\) at fixed \(\theta\) the slow sector. The remaining modes form the fast-child sector. For a quadratic transverse function, the frozen homological operator is

$$
\mathcal L=\omega_c\partial_B+\omega\partial_\theta,
\qquad |\omega|\asymp d.
\tag{12}
$$

Its slow nonconstant modes have denominators \(\pm2\omega\). Its fast modes have denominators

$$
m\omega_c+\ell\omega,\qquad
m\ne0,\quad \ell=0,\pm2,
\tag{13}
$$

which are bounded below by \(c|m|\) on (2). There is no high child-harmonic small denominator in (13).

The regular analytic part has exponentially small projection on the slow transverse harmonic after folding: that projection is the original harmonic at index \(n\). It is therefore included in the \(\epsilon_n\) terms. In particular, a polynomially small regular term is not divided by \(d\) as if it were resonant.

## One radial normal-form step

As in the bulk note, the completed exact Hamiltonian begins as

$$
H=H_0+pI\,a+I^2r,\qquad
H_0=\frac{p^2}{4}+H_c(K)+\Omega(e,K)I.
\tag{14}
$$

The unfolded frequency is retained exactly. In folded angles its relative frequency is \(\omega=\Omega-n\omega_c\); the large carrier is not differentiated as an independent term.

Solve the quadratic homological equation for the nonconstant part of \(a\), leaving the full mean in the integrable Hamiltonian. For a generating Hamiltonian \(pI f\), the resonant bounds are

$$
f_{\mathrm s}
=O\!\left(P(n)\frac{\epsilon_n}{d^3}\right),\qquad
f_{\mathrm f}
=O\!\left(P(n)\frac{\epsilon_n}{d^2}\right).
\tag{15}
$$

The second bound is deliberately conservative. The strongest original fast connection has one fewer inverse detuning than the slow connection. Terms generated by its interaction with the regular part still obey (15). The regular traceless quadratic part gains the high oscillator denominator and gives \(f_{\mathrm{reg}}=O(n^{-2})\). A regular trace depending only on the child angle may be \(O(n^{-1})\); it does not change the transverse action.

After the exact time-one canonical flow of this generator, put every angle-independent term into \(\overline H\). The remaining Hamiltonian can be written

$$
H=\overline H+R,\qquad
R=p^2I\,b+I^2r_4.
\tag{16}
$$

The coefficient functions in (16) may depend smoothly on \(p,I\). This notation includes the integral Taylor remainders of the canonical flow. On the critical tube their resonant bounds are

| Coefficient | Slow sector | Fast-child sector |
| --- | --- | --- |
| \(b\) | \(P(n)\epsilon_n/d^4\) | \(P(n)\epsilon_n/d^3\) |
| \(r_4\) | \(P(n)\epsilon_n/d^3\) | \(P(n)\epsilon_n/d^2\) |

The same table holds for fixed phase derivatives. An \(e\) or \(K\) derivative adds at most one inverse \(d\), with a further polynomial factor for \(K\). Derivatives in the normalized critical scalar coordinates preserve the table. The regular action-changing part is \(O(n^{-2})\); a regular child-only trace is allowed at order \(n^{-1}\).

For completeness, the leading sources of this table can be checked without a formal infinite expansion. The radial bracket of \(pI f\) with \(p^2/4\) gives \(p^2I f_e\), hence the first row. Its radial bracket with \(\Omega I\) gives \(I^2\Omega_e f\), hence the second row. The original quartic term contains \(C_e^2\). The square of the strongest connection is slow and has size \(\epsilon_n^2/d^4\le\epsilon_n/d^3\). A product with a fast connection has one fewer denominator and is at most \(\epsilon_n/d^2\). The child-energy Taylor terms and the derivative of the transverse energy at fixed physical variables satisfy the same or stronger bounds.

Further terms are controlled by the small local ratios

$$
\frac{\epsilon_n}{d},\qquad
\frac{v}{d^2},\qquad
P(n)\frac{v^2\epsilon_n}{d^4}.
\tag{17}
$$

For example, repeated quadratic commutators beyond the first have size at most \(p^{j+1}I\,P(n)\epsilon_n/d^{2j+2}\). Relative to the first row of the table, their critical sizes gain powers of \(v/d^2\). The corresponding quartic terms have size at most \(p^jI^2P(n)\epsilon_n/d^{2j+3}\). Terms of higher action degree gain at least the last small ratio in (17). These estimates bound the exact integral remainder, as well as its required derivatives, on a slightly enlarged critical tube.

No quartic homological equation is used. Thus the proof does not require excluding secondary quartic resonances.

## Outgoing source estimate

Let \(\xi\) be the source parameters of the inner critical window and tail. At \(d=h\), assume

$$
|D_\xi\sigma_h|+|D_\xi\iota_h|\le C,
$$

$$
|D_\xi B_h|\le C(1+h/v),\qquad
|D_\xi\theta_h|\le C(1+h^2/v).
\tag{18}
$$

These are the bounds supplied by retaining the actual child clock and exact frozen dispersion in the inner tail. They are not bounds on arbitrary tangent vectors at the shrinking section.

Let the reference flight be the integrable flow of \(\overline H\), with the same completed input state. It keeps the exact frozen dispersion and all mean connection terms. Its normalized action and child action are constant. Energy determines its radial speed from the exact integrable Hamiltonian.

The actual and reference equations are compared with \(e\) as independent variable. The physical energy equation determines the child action, with derivative bounded away from zero; its variation is multiplied by the critical factor \(v^2\). The main equations have the form

$$
\sigma_e=-\frac{H_e}{2vH_p},\qquad
\iota_e=-\frac{H_\phi}{v^2H_p},\qquad
B_e=\frac{H_K}{H_p},\qquad
\theta_e=\frac{H_I-nH_K}{H_p}.
\tag{19}
$$

Here \(H_p\asymp v\). The last numerator is the exact slow frequency plus small nonlinear corrections.

The useful bootstrap for source derivatives is

$$
|D_\xi\sigma|+|D_\xi\iota|\le C,\qquad
|D_\xi B(d)|\le C(1+d/v),\qquad
|D_\xi\theta(d)|\le C(1+d^2/v).
\tag{20}
$$

The two phase bounds follow by integrating the reference frequency equations once the scalar bounds hold. They also close for the actual equations, as the following estimates show.

The \(p^2I b\) term gives a normalized action force of size \(v b\). Its slow phase derivative, using (20), has integrated size

$$
\int_h^\delta
v\,P(n)\frac{\epsilon_n}{d^4}
\frac{d^2}{v}\,dd
\le P(n)\frac{\epsilon_n}{h}.
\tag{21}
$$

The fast-child part has one fewer denominator and the phase derivative \(d/v\), giving exactly the same bound. The \(I^2r_4\) term gives instead

$$
\int_h^\delta
v\,P(n)\frac{\epsilon_n}{d^3}
\frac{d^2}{v}\,dd
\le P(n)\epsilon_n\log(\delta/h),
\tag{22}
$$

again with the same result for its fast sector. The regular part contributes \(O(n^{-1})\): the old transverse phase is \(\phi=\theta+nB\), so one factor \(n\) is permitted when differentiating it.

Radial derivatives have an additional parameter derivative, but also an additional factor \(v\). For example their strongest integrated phase contribution is bounded by \(P(n)v\epsilon_n/h^2\). Direct contributions to the two clock equations, after using the growth weights in (20), are bounded by the same quantities or by \(P(n)v\epsilon_n/h^3\). All of them are smaller than the bound in (21), by (4).

Define

$$
\eta_n=\frac{C}{n}+P(n)\frac{\epsilon_n}{h}.
\tag{23}
$$

The scalar variation equation and the integrated clock equations now close a joint bootstrap. One first bounds scalar variation in terms of the largest weighted clock variation; the clock equations bound that variation by the scalar one plus an \(O(\eta_n)\) multiple of the joint bound. Absorbing this last term gives (20), without assuming the desired transverse derivative estimate.

The same integral inequalities applied to the difference from the reference flow give, uniformly on every prefix,

$$
\boxed{
\begin{aligned}
&\|(\sigma,\iota)-(\overline\sigma,\overline\iota)\|_{C^1_\xi}
\le C\eta_n,\\
&\frac{v}{d}\|B-\overline B\|_{C^1_\xi}
+\frac{v}{d^2}\|\theta-\overline\theta\|_{C^1_\xi}
\le C\eta_n.
\end{aligned}
}
\tag{24}
$$

The positive speed margin closes at the same time. Thus (24) concerns an actual passage of the coupled system.

Using one global bound \(D_\xi\theta=O(v^{-1})\) in (21) would incorrectly replace \(\epsilon_n/h\) by \(\epsilon_n/h^3\). The source-dependent growth in (20) is the reason the outgoing estimate reaches \(h=\kappa^{3/4}\).

## Incoming Volterra block

An incoming tangent produced by the preceding bulk need not satisfy (18) at a shrinking detuning. It can already have a slow-angle derivative of order \(v^{-1}\). Therefore the outgoing estimate is not simply reused backward.

There is a weaker incoming estimate. At fixed \(d=\delta\), suppose the scalar input derivatives are bounded and

$$
v|D_\xi B_\delta|+v|D_\xi\theta_\delta|\le C.
\tag{25}
$$

Compare the inward passage in detuning with the integrable reference starting at the same state. All speeds remain positive in physical time; “inward” here only means approaching the next spectral edge from its stable side.

For one source derivative, let \(A(d)\) be the action-derivative error, \(P_s(d)\) the normalized speed-derivative error, and \(U(d)\) the sum of the two \(v\)-weighted clock-derivative errors. The table following (16) gives the following successive bounds:

$$
|A(d)|
\le Cn^{-1}+P(n)\epsilon_n d^{-3}\,[1+\sup U],
\tag{26}
$$

$$
|P_s(d)|
\le Cn^{-1}+P(n)\epsilon_n d^{-2}\,[1+\sup U],
\tag{27}
$$

$$
U(d)
\le Cn^{-1}
+P(n)\left(\frac{\epsilon_n}{d}
+\frac{v\epsilon_n}{d^3}\right)[1+\sup U].
\tag{28}
$$

These inequalities include the scalar self-couplings, which are absorbed using \(P(n)v\epsilon_n/h^3=o(1)\).

Here is the integration behind them. A bounded \(vD_\xi\theta\) makes the slow \(p^2I b\) forcing in the action variation at most \(P(n)\epsilon_n/d^4\). Its integral is \(P(n)\epsilon_n/d^3\), giving (26). The fast-child part is less singular. The principal radial equation integrates this action error once, giving \(P(n)\epsilon_n/d^2\). Its direct nonintegrable force is no larger because it carries \(v/d^2=o(1)\), giving (27). Integrating the speed error into the child clock costs one more integration, giving \(P(n)\epsilon_n/d\). The slow clock is less sensitive, having an additional detuning factor in its principal frequency. Its direct normal-form term is bounded by \(P(n)v\epsilon_n/d^3\). This gives (28).

To check that this is a coupled estimate, use the trial weights \(1+\epsilon_n/d^3\) and \(1+\epsilon_n/d^2\) in the scalar equations. Their self-interaction kernels have total relative size \(P(n)v\epsilon_n/h^3\), or smaller. Thus (26)–(27) follow in terms of \(\sup U\), without presupposing scalar boundedness. Equation (28) then absorbs \(\sup U\), since \(\epsilon_n/h\to0\) and \(v/h^2\to0\).

At the shrinking endpoint this proves

$$
\boxed{
\begin{aligned}
|D_\xi\iota_h|&\le C+P(n)\epsilon_n/h^3,\\
|D_\xi\sigma_h|&\le C+P(n)\epsilon_n/h^2,\\
v|D_\xi B_h-D_\xi\overline B_h|
+v|D_\xi\theta_h-D_\xi\overline\theta_h|
&\le C\eta_n.
\end{aligned}
}
\tag{29}
$$

The scalar derivatives in (29) can grow. Their \(v\)-weighted contributions nevertheless vanish:

$$
P(n)\frac{v\epsilon_n}{h^3}\longrightarrow0,\qquad
P(n)\frac{v\epsilon_n}{h^2}\longrightarrow0.
\tag{30}
$$

This is an incoming block estimate, not a claim that the incoming map has a uniformly small ordinary scalar Jacobian.

## Exact endpoint and section conversion

The estimates must retain the phase convention (5). The unfolding in (6) then identifies the slow metric angle with (7), up to the canonical child correction. Switching to an unrelated square-root-metric phase at the shrinking endpoint is not part of the argument.

The leading physical radial oscillation is first removed by

$$
p_{\mathrm{vir}}=e'-\frac{3euu'}{3e^2+2w^2}.
\tag{31}
$$

The remaining exact completion in (9) contains the trace and resonant connections. Its source derivatives obey the outgoing estimates (21)–(22). For an incoming tangent, its action and speed conversions obey the respective growth bounds in (29), and its weighted phase conversion is \(O(\eta_n)\).

The generator \(pIf\) moves \(e\) by \(If\). At \(d=h\), its strongest size is \(P(n)v^2\epsilon_n/h^3\). Differentiating its section equation and dividing by a speed of order \(v\) gives the hitting-time correction. In the outgoing source chart, use the two phase bounds in (18); in the incoming chart, use (29). The resulting scalar and weighted clock corrections have exactly the sizes already allowed by (24) and (29). In particular the incoming weighted clock correction is bounded by \(P(n)v\epsilon_n/h^3\le P(n)\epsilon_n/h\).

Intrinsic sections \(e/a=\text{constant}\) are treated by differentiating the exact energy equation for the physical child amplitude. Its derivative is bounded away from zero. The value \(a-a_H=O(nv^2)\) is small, but its source derivative is not silently assigned the same size: the phase derivatives of the energy are retained. Multiplying the resulting section displacement by the local frequencies \(O(v^{-1})\) and \(O(d/v)\), respectively, gives corrections within the outgoing and incoming bounds above. The powers of \(v\) in the energy variation compensate the possible inverse detuning and phase derivative.

## Scope for the return map

The outgoing block (24) matches the source derivatives supplied by the actual inner tail and joins the accepted [fixed-detuning bulk](anisotropic-critical-bulk-derivative.md). The incoming block (29) explains why a bounded ordinary scalar derivative should not be required at the other shrinking endpoint.

Composing (29) with the incoming inner tail and critical window still requires their derivatives in these possibly large scalar directions to be retained. For the child hitting time, the speed and action directions must be distinguished: the leading speed derivative is of order \(\kappa^{-1}\), whereas a normalized action change modifies the scaled radial speed only at order \(\kappa\). Treating both by the same coarse \(\kappa^{-1}\) bound would lose a power unnecessarily. This final composition is not asserted by the present note.

The established result is the actual intermediate bridge with the exact frozen dispersion, exact folded phase convention, source-compatible outgoing derivative, and the separate incoming Volterra block. No full return cone or actual infinite critical survivor is claimed here.
