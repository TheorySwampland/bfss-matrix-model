# The integrated Gibbs bridge drift budget

## Result

The actual scalar Gibbs loop has an exact relative-entropy identity for its drift relative to the free bridge. The endpoint distribution contributes its own nonnegative entropy. After retaining that contribution, the bridge drift energy has coefficient $d/4$ in native time. The identity remains valid for every further finite-entropy path tilt, including the variational measures used to study a chronological-entropy Laplace transform.

On the actual scalar well, the known scalar pressure and the bounded potential give a rank-uniform integrated drift budget of order native time. This is an average energy bound, not a pointwise bound on a killed-bridge drift near the boundary. It therefore does not contradict the [conditional boundary obstruction](core-thermal-gibbs-curvature.md).

All endpoint integration, killing and the complete instantaneous Fock partition are retained. These are batch-85 forward derivations, pending independent review.

## The two loop laws

Let $D$ be an actual bounded open Dirichlet domain, $d=N^2-1$, $n=9d$, $h=d^{-1}$, and $\beta=td>0$. Freeze the thermal parameter $\beta$ in

$$
F_\beta(y)=\log\operatorname{Tr}_{\mathcal F}e^{-2\beta\Phi(y)},
\qquad
V_\beta(y)=2U(y)-\frac{F_\beta(y)}{\beta},
\qquad
L_\beta=-h^2\Delta_D+V_\beta.
\tag{1}
$$

In native time the scalar operator is $\mathcal L_\beta=dL_\beta=-d^{-1}\Delta_D+dV_\beta$. Let $k_\beta(s;x,y)$ be its killed kernel, and put

$$
Z_\beta=\operatorname{Tr}e^{-t\mathcal L_\beta}
=\operatorname{Tr}e^{-\beta L_\beta},
\qquad
p_s(x,y)=\left(\frac{d}{4\pi s}\right)^{n/2}
e^{-d|x-y|^2/(4s)},
\qquad
K_{\rm free}=|D|p_t(x,x).
\tag{2}
$$

The diagonal free kernel is independent of $x$.

Define a probability law $\mathbb P$ by taking $X$ uniformly in $D$ and, conditional on $X=x$, an unrestricted free bridge from $x$ back to $x$ of duration $t$ and diffusion coefficient $2/d$. The initial endpoint label $X$ is retained in the filtration. The actual scalar Gibbs loop law is

$$
\boxed{
\frac{d\mathbb Q}{d\mathbb P}
=\frac{K_{\rm free}}{Z_\beta}\,
\mathbf1_{\{Y\subset D\}}
\exp\left[-d\int_0^tV_\beta(Y_s)\,ds\right].
}
\tag{3}
$$

Its endpoint density relative to Lebesgue measure is $q(x)=k_\beta(t;x,x)/Z_\beta$. The normalization follows directly from the scalar Feynman–Kac formula, including its free diagonal prefactor. In particular, $\mathbb Q$ is the endpoint-integrated law of the complete scalar heat trace, not a selected endpoint bridge.

Since $V_\beta$ is bounded at each fixed rank on $D$, (3) has finite entropy. Its exact value is

$$
\boxed{
H(\mathbb Q\Vert\mathbb P)
=\log K_{\rm free}-\log Z_\beta
-d\,\mathbb E_{\mathbb Q}\int_0^tV_\beta(Y_s)\,ds.
}
\tag{4}
$$

The killing cost has not vanished: it is included in the actual partition function and in this relative entropy.

## Conditional bridge drift

Conditional on $X=x$, the free bridge drift is $b_0(s,y;x)=-(y-x)/(t-s)$. The actual scalar Gibbs bridge drift in the interior is

$$
\begin{aligned}
b_{\mathbb Q}(s,y;x)
&=\frac2d\nabla_y\log k_\beta(t-s;y,x),\\
u_{\mathbb Q}(s,y;x)
&:=b_{\mathbb Q}-b_0
=\frac2d\nabla_y
\log\frac{k_\beta(t-s;y,x)}{p_{t-s}(y,x)}.
\end{aligned}
\tag{5}
$$

These expressions are used on $0<s<t$ and inside the actual domain. No bound on their boundary behavior is assumed.

For a direct derivation, let $r_x=k_\beta(t;x,x)/p_t(x,x)$. Under the free bridge, the conditional density martingale through time $s<t$ is

$$
M_s^x=
\frac{\mathbf1_{\{Y_{[0,s]}\subset D\}}}{r_x}
\exp\left[-d\int_0^sV_\beta(Y_v)\,dv\right]
\frac{k_\beta(t-s;Y_s,x)}{p_{t-s}(Y_s,x)}.
\tag{6}
$$

The backward heat equations cancel its finite-variation term. Its stochastic logarithm has coefficient $\sqrt{d/2}\,u_{\mathbb Q}$. Under the Gibbs law, Itô's formula for $\log M_s^x$ therefore has mean drift $(d/4)|u_{\mathbb Q}|^2$.

Localize first away from the boundary and the two time endpoints. Passing to the full interval uses the increasing relative entropies of the restricted filtrations and the nonnegative drift energy. The final density has finite entropy by the bounded potential and positive killed return kernel. Consequently

$$
H(\mathbb Q_x\Vert\mathbb P_x)
=\frac d4\,
\mathbb E_{\mathbb Q_x}\int_0^t
|u_{\mathbb Q}(s,Y_s;x)|^2\,ds.
\tag{7}
$$

This argument retains the hard killing event and does not require a smooth boundary. The heat kernel and the stopped calculation are used only in the interior.

Apply the entropy chain rule to the endpoint label and then to its conditional bridge. Equations (4) and (7) give

$$
\boxed{
\begin{aligned}
H(\mathbb Q\Vert\mathbb P)
&=H(q\,dx\Vert |D|^{-1}dx)
+\frac d4\,
\mathbb E_{\mathbb Q}\int_0^t|u_{\mathbb Q}|^2\,ds,\\
\frac d4\,
\mathbb E_{\mathbb Q}\int_0^t|u_{\mathbb Q}|^2\,ds
&=\log K_{\rm free}-\log Z_\beta
-d\,\mathbb E_{\mathbb Q}\int_0^tV_\beta(Y_s)\,ds
-H(q\,dx\Vert |D|^{-1}dx).
\end{aligned}
}
\tag{8}
$$

The scalar loop law is invariant under cyclic time shifts. Thus every one-time marginal is $q(x)\,dx$, and the potential integral in (8) also equals $t\int_DV_\beta(x)q(x)\,dx$. This follows by splitting the scalar kernel at that time and using the semigroup property. No analogous stationarity is assumed for a further path tilt.

## Every finite-entropy tilt

Let $\mathbb R\ll\mathbb Q$ satisfy $H(\mathbb R\Vert\mathbb Q)<\infty$, and write $r(x)\,dx$ for its endpoint marginal. Equation (3) gives the exact chain identity

$$
H(\mathbb R\Vert\mathbb P)
=H(\mathbb R\Vert\mathbb Q)
+\log K_{\rm free}-\log Z_\beta
-d\,\mathbb E_{\mathbb R}\int_0^tV_\beta(Y_s)\,ds.
\tag{9}
$$

The right side is finite. Conditional martingale representation relative to the free bridge therefore supplies an adapted drift difference $u_{\mathbb R}$, with $dY_s=b_0(s,Y_s;X)\,ds+u_{\mathbb R,s}\,ds+\sqrt{2/d}\,dW_s^{\mathbb R}$. The tilted law need not be Markov. The same localized stochastic-logarithm calculation and endpoint chain rule prove

$$
\boxed{
\begin{aligned}
\frac d4\,
\mathbb E_{\mathbb R}\int_0^t|u_{\mathbb R,s}|^2\,ds
={}&H(\mathbb R\Vert\mathbb Q)
+\log K_{\rm free}-\log Z_\beta\\
&-d\,\mathbb E_{\mathbb R}\int_0^tV_\beta(Y_s)\,ds
-H(r\,dx\Vert |D|^{-1}dx).
\end{aligned}
}
\tag{10}
$$

This is the useful form for a path-space variational argument. All measures in (10) remain supported on the actual surviving loops. A signed or complex Fock trace is not being used as a probability density.

## Rank-uniform budget from the actual pressure

Suppose $D\subset\{|y|\le R_0\}$, $U\ge u_-$ on $D$, and the actual scalar pressure satisfies $\log Z_\beta\ge ctd$. The complete Fock trace and the original Yukawa norm bound give

$$
\begin{aligned}
\frac{F_\beta(y)}{\beta}
&\le2G(y)+\frac{8\log2}{t}
\le8\sqrt2R_0+\frac{8\log2}{t},\\
V_\beta(y)&\ge2u_--8\sqrt2R_0-\frac{8\log2}{t},\\
\log K_{\rm free}
&\le\frac{9d}{2}\log\frac{eR_0^2}{18t}.
\end{aligned}
\tag{11}
$$

The last inequality is the containing-ball volume estimate, multiplied by the original free diagonal kernel.

Define

$$
C_t=
8\log2+
t(8\sqrt2R_0-2u_--c)
+\frac92\log\frac{eR_0^2}{18t}.
\tag{12}
$$

The stated premises imply $C_t\ge0$, since (11) also bounds the nonnegative entropy in (4). One may replace $C_t$ by its positive part without weakening any subsequent bound.

Discarding only the nonnegative endpoint entropy in (10) proves

$$
\boxed{
\mathbb E_{\mathbb R}\int_0^t|u_{\mathbb R,s}|^2\,ds
\le\frac4d H(\mathbb R\Vert\mathbb Q)+4C_t.
}
\tag{13}
$$

In particular, the Gibbs drift itself has the rank-uniform bound $4C_t$ by taking $\mathbb R=\mathbb Q$. The same upper bound applies to its energy on the middle half. For the complete drift $b_{\mathbb R}=b_0+u_{\mathbb R}$ on that half, $|Y_s-X|\le2R_0$ gives the additional explicit estimate

$$
\boxed{
\left(\mathbb E_{\mathbb R}
\int_{t/4}^{3t/4}|b_{\mathbb R,s}|^2\,ds\right)^{1/2}
\le
2\sqrt{d^{-1}H(\mathbb R\Vert\mathbb Q)+C_t}
+\frac{4\sqrt2R_0}{\sqrt t}.
}
\tag{14}
$$

It is a triangle inequality in the joint probability-time $L^2$ space, using $\int_{t/4}^{3t/4}|b_0|^2\,ds\le32R_0^2/t$. Neither (13) nor (14) is a pathwise bound or an assertion that conditioning preserves a free bridge drift.

On the [actual scalar well](core-scalar-balance-well.md), take $R_0^2=3+\epsilon$, $u_-=4-\epsilon$, and any fixed $c=5/4-\eta$ with $\eta>0$, for all sufficiently large ranks. Then

$$
\boxed{
C_t=
8\log2+
t\left(8\sqrt{6+2\epsilon}-\frac{37}{4}
+2\epsilon+\eta\right)
+\frac92\log\frac{e(3+\epsilon)}{18t}.
}
\tag{15}
$$

In the narrow-well limit, the leading coefficient of the total drift-energy upper bound $4C_t$ is $32\sqrt6-37$. The formula is uniform in rank once the scalar pressure bound applies. It does not claim that this coefficient is optimal.

## Variational use and scope

For a nonnegative chronological loss $\mathcal E$, the exact variational formula $-\log\mathbb E_{\mathbb Q}e^{-\mathcal E} =\inf_{\mathbb R\ll\mathbb Q} \{\mathbb E_{\mathbb R}\mathcal E+ H(\mathbb R\Vert\mathbb Q)\}$ can now be combined with (10) or (13). A candidate tilt that suppresses the actual commutator noise must pay either its chronological loss, its relative entropy, or the explicit pressure-derived drift budget. This statement supplies the drift accounting; it does not by itself prove a positive weighted loss rate.

The [actual Gibbs observability theorem](core-thermal-gibbs-observability.md) combines this control cost with an Itô estimate valid under every finite-entropy tilt to prove a positive weighted half-path entropy Laplace rate, without an additive remainder. The endpoint entropy in (10) can still be retained for a sharper argument. The bound keeps the original scalar pressure rather than replacing it by a free heat normalization. No source capture of the well, thermal tracking, independent instantaneous state, or pointwise boundary control is assumed.

## Provenance

The own-unit ENTRY was reread in full. Accepted inputs are the complete Fock normalization, actual scalar well and pressure, bounded-domain Feynman–Kac bridge, and the original Cartesian Yukawa norm bound. The integrated reference law, endpoint-resolved drift entropy identity, extension to arbitrary finite-entropy tilts, and explicit native-time drift budget are derived here. No external premise, numerical certificate, independent review, other research unit, forum, partner material, AGENTS2.md, old-file edit, shared metadata edit or commit was used. A rate strong enough to overcome the scalar well remains unresolved.
