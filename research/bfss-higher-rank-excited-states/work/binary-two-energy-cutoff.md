# Binary two-energy cutoff

Date: 2026-10-16. Batch: 049. Status: a proved bounded-drift two-energy estimate, an actual covariant commutator estimate, and the laboratory interpretation of the existing finite reconstruction. A specified localization transfer would give two extra powers of $h$ for its separated high-output piece; that transfer is distinguished below from the proved identities. No channel time-observable graph estimate is proved. The unit [ENTRY](../ENTRY.md) was read in full. No previous coefficient certificate was rerun.

## Exact separated-compression identity

Let $H$ be self-adjoint and bounded below, let $B=B^*$ be bounded with $\|B\|\le M$, and put

$$
L=H+B+c.
\tag{1}
$$

Take a real bounded smooth multiplier $q$ supported in $[b,\infty)$ and a real compact multiplier $\chi$ supported below $\Lambda$. Suppose

$$
\delta=b-M-(\Lambda-c)>0.
\tag{2}
$$

If $[B,q(H)]$ is bounded, then

$$
\boxed{
\|\chi(L)q(H)\|
\le \frac{\|\chi\|_\infty}{\delta}
\|[B,q(H)]\|.
}
\tag{3}
$$

This estimate does not require $q$ to be a projection. To prove it, set

$$
P=\mathbf 1_{[b,\infty)}(H),\qquad
E=\mathbf 1_{(-\infty,\Lambda]}(L),\qquad X=q(H)E.
$$

The compression

$$
A_+=PHP+PBP\quad\hbox{on }P\mathcal H
$$

is self-adjoint and satisfies $A_+\ge b-M$. On $E\mathcal H$, let $A_-=(L-c)|_{E\mathcal H}$, so $A_-\le\Lambda-c$. Boundedness of $B$ implies $E\mathcal H\subset D(H)$; thus the following identity holds first on the operator domain and then as its bounded Sylvester realization:

$$
\boxed{
A_+X-XA_-=P[B,q(H)]E.
}
\tag{4}
$$

The two spectra in (4) have separation at least $\delta$. Its convergent semigroup inverse has norm at most $\delta^{-1}$. Hence $\|q(H)E\|\le\delta^{-1}\|[B,q(H)]\|$, and adjunction proves (3). No commutator with the sharp projection $P$ was taken.

There is also a localized version. In the semigroup formula for $X\chi(L)\Theta$, it suffices to estimate $[B,q(H)]e^{sA_-}\chi(L)\Theta$. A bound by

$$
C\varepsilon(1+s)^J e^{s(\Lambda-c)}
\tag{5}
$$

gives $\|q(H)\chi(L)\Theta\|\le C_{J,\delta}\varepsilon$. This follows by direct integration against $e^{-s(b-M)}$. It permits a captured interior commutator estimate with boundary terms controlled by locality, rather than an incorrect global translation assertion for a Dirichlet domain.

## Covariant commutator

Use the physical moving generator $\mathfrak H$, the exact fast-line inclusion $I$, and its section-preserving connection $G$ from [binary Hamiltonian intertwining](binary-hamiltonian-intertwining.md). On a common interior, the laboratory generator in the same translated and boosted coordinates is

$$
\overline H=\mathfrak H+B+\tfrac12|v|^2,
\qquad B=v\cdot p+ihG.
\tag{6}
$$

Write $\nabla_v T=v\cdot\partial_yT-[G,T]$. The exact identities are

$$
[B,T]=-ih\nabla_vT,
\qquad [B,P]=0,
\qquad \nabla_vI=0,
\quad P=II^*.
\tag{7}
$$

The last two identities use the full section-preserving connection, including its retained diagonal part. They do not imply $[B,q(\mathfrak H)]=0$.

In the transported splitting, use the actual reference

$$
H_0=K\oplus D,\qquad
K=A_h+p^2/2,\qquad D\ge c_0R.
\tag{8}
$$

Choose $q=1-\ell$ with $\ell$ compact and supported below the complementary gap. Then

$$
q(H_0)=q(K)\oplus I,
\qquad \nabla_vq(H_0)=0
\tag{9}
$$

on the common interior. The retained momentum commutes with $K$; the complementary entry in (9) is the identity. Differentiate the actual-minus-reference compact-filter resolvent identity. Every term contains either one differentiated small block difference, of form size $O(hR^{-2})$, or an undifferentiated difference of size $O(hR^{-1})$ and an external derivative of relative size $O(R^{-1})$. The reference derivative in (9) vanishes. The common-form resolvent estimates of [Sylvester locality](binary-sylvester-locality.md#form-input) therefore give

$$
\|\nabla_vq(\mathfrak H)\|\le ChR^{-2},
\qquad
\boxed{\|[B,q(\mathfrak H)]\|\le Ch^2R^{-2}.}
\tag{10}
$$

Here and below an interior assertion includes the arbitrary prescribed finite-order collar remainder. Equation (10) is a differentiated comparison, not an estimate of the order-one pieces of $\nabla_vD$ separately. The Fréchet formula $\nabla_vq(\mathfrak H)=Dq(\mathfrak H)[\nabla_v\mathfrak H]$ retains the actual mixed derivative $\nabla_vC$.

## Captured drift and transfer

The drift in (6) is unbounded, so it is not inserted directly into (3). Choose a smooth bounded clamp $m$, equal to the identity on a fixed wider captured drift interval, and use $B_m=m(B)$ after making the common-interior realization. A symmetric spatial localization of the drift may first be used near a Dirichlet boundary. Its extra commutators are supported in the distant collar. Functional calculus of the drift gives

$$
\|[B_m,q(\mathfrak H)]\|\le C_mh^2R^{-2}
\tag{11}
$$

on the captured interior. For example the Fourier commutator formula bounds (11) by a fixed first Fourier moment of $m$ times (10). The reference boundary term has arbitrary-order separated-support decay.

The localized form of (3) applies once (11) is controlled on the spectrally filtered captured family in (5). The relevant multiplier $e^{s(L_m-c)}\chi(L_m)$ has required finite seminorms at most $C(1+s)^Je^{s(\Lambda-c)}$; the positive separation $\delta$ would absorb this polynomial in $s$. The boundary contribution must be estimated on this family, rather than replacing the interior statement (10) by a global operator norm assertion.

For a transfer to the actual laboratory filter, one further needs, with $L_m=\mathfrak H+B_m+|v|^2/2$,

$$
\|[\chi_{\rm lab}(\mathbb H_h)\eta-\eta\chi_{\rm lab}(L_m)]
q(\mathfrak H)\Theta_{\rm cap}\|
\le C_Nh^NR^{-N}.
\tag{11a}
$$

The prospective resolvent proof inserts $B-B_m$, which vanishes on the wider drift plateau, and then uses separated momentum collars; a geometric resolvent identity treats the spatial box boundary. Unlike the earlier compact clamp $H+B(H)$, this construction adds a function of the covariant drift. Thus it requires extending the existing common-form phase calculus to $L_m$, verifying its uniform graph and its comparison to the laboratory realization, and keeping the first-order factor $B-B_m$. The older locality statements do not literally assert (11a). Those extensions have not been completed here. This is a conditional localization transfer, not an already proved captured estimate.

If this localized commutator estimate and (11a) are supplied, the exact two-energy lemma proves, for an inner captured outer phase cutoff $\Theta_{\rm cap}$ and physical output cutoff $\eta$ with a fixed buffer,

$$
\boxed{
\|\chi_{\rm lab}(\mathbb H_h)\eta q(\mathfrak H)
\Theta_{\rm cap}\|
\le Ch^2R^{-2}+C_Nh^NR^{-N}.
}
\tag{12}
$$

Its fixed windows must satisfy $b-\|B_m\|>\Lambda-|v|^2/2+\delta$. A sufficient choice on a fluctuation-momentum patch $|p|\le a$ is $b>\Lambda-|v|^2/2+|v|a+2\delta$, with the slightly wider drift plateau and the bounded connection accommodated inside the extra margin. Increase the starting radius after fixing these constants. The conditional conclusion (12) is a finite two-power gain, not arbitrary-order spectral annihilation.

## Existing laboratory reconstruction

The finite dynamical columns already have a laboratory interpretation; a second independently rotated preparation is unnecessary. Undo Kato transport and write $j_i=V_tJ_i$. Let $b=v\cdot p$ in the physical and retained slots and put $\overline K=K+b+|v|^2/2$. Direct algebra gives

$$
\begin{aligned}
\overline H j_i-j_i\overline K
&=\mathfrak H j_i-j_iK-ih\nabla_tj_i+\Delta_{\rm tr}(j_i),\\
\Delta_{\rm tr}(j_i)
&=b_{\rm out}j_i-j_i b_{\rm in}+ih\partial_tj_i,
\qquad \nabla_t=\partial_t-G.
\end{aligned}
\tag{12a}
$$

For the intrinsic differential and fiber expressions, coefficients depend on the moving external point $a(t)+z$. Thus translation covariance makes $\Delta_{\rm tr}$ zero before boundary localization. This statement must also be justified for the actual nonlocal filters. Choose a smooth vector field $X$ equal to $v$ on the common captured plateau and zero near the box boundary. The symmetric generator $b_X=-ih(X\cdot\partial+\operatorname{div}X/2)$ has a domain-preserving flow. For the derivation $\delta_X=\partial_t-(i/h)\operatorname{ad}_{b_X}$, the failures of intrinsic covariance are supported in the collar. In common forms,

$$
\delta_X(H-z)^{-1}
=-(H-z)^{-1}(\delta_XH)(H-z)^{-1}.
\tag{12b}
$$

Separated-support locality makes the interior sandwich of (12b) arbitrary-order small, including its local kinetic graph. Almost-analytic integration, the compact clamp in the actual Sylvester inverse, and the fixed separated contour preserve this conclusion. Finite products do as well. Commuting $\delta_X$ past the covariant derivative inserts $-\delta_X^{\rm ad}G$, another collar-supported term. Restored spatial cutoff derivatives remain in collars. For a dyadic time partition, subtract one common-interior realization and use $\sum_j\dot\theta_j=0$; the neighboring-box estimate controls the remaining difference.

It follows on the actual captured source class that, for every prescribed finite $N$,

$$
\|\Delta_{\rm tr}(j_i)a\|
+\|p_{\rm phys}\Delta_{\rm tr}(j_i)a\|
\le C_Nh^NR^{-N}\mathcal N_m(a),
\tag{12c}
$$

with a sufficiently large finite captured seminorm $\mathcal N_m$. Therefore the existing triangular dynamical identities are also finite laboratory intertwining identities, with exactly the same $Y_{i,m}$ corrections and retained products. In particular the correction to the covariant spectral-filter derivative is already present in the existing first Sylvester column. Equations (12a)--(12c) are not a statement that a raw Dirichlet momentum commutator preserves the operator domain.

## Same prepared residual

No multiplier or reconstruction in the [terminal completed comparison](binary-terminal-channel-completion.md) needs to be replaced for the following decomposition. If an existing $q_i$ does not satisfy the separation required for (12), introduce an auxiliary far-energy multiplier $q_{\rm far}$ and write exactly

$$
q_i(\mathfrak H)E
=q_{\rm far}(\mathfrak H)q_i(\mathfrak H)E
 +(1-q_{\rm far}(\mathfrak H))q_i(\mathfrak H)E.
\tag{13}
$$

Only the first term could receive (12) after its localization transfer is proved. The bounded moving-energy intermediate term remains in the residual. This does not change $J_0(0)f$, any retained source history, or $a_{\rm out}$.

More generally, insert the same far/near partition into a captured local physical defect. Under (12), if its norm has grade $h^nR^{-p}$, its far part after the laboratory target filter has grade

$$
h^{n+2}R^{-p-2},
\tag{14}
$$

apart from the separately retained phase-collar errors. In particular a captured local grade-$h^6R^{-3}$ contribution to the completed residual has far-energy target norm $O(h^8R^{-5})$. A starting grade-$h^2R^{-2}$ defect instead produces $O(h^4R^{-4})$; that term cannot be discarded in a sixth-order construction. The finite dynamical Sylvester correction already retains its corresponding source and endpoint contribution.

## Remaining graph

The desired estimate is for $T_K\Pi W^*\mathcal F_h^\sharp$, not only for its norm after spectral projection. If a rotated low piece is represented as $F_4a+r$, then with $B_4=W^*F_4$ the exact identity is

$$
\begin{aligned}
T_K\Pi W^*(F_4a+r)
={}&\Pi B_4T_Ka+\Pi[T_K,B_4]a\\
&+[T_K,\Pi]B_4a+T_K\Pi W^*r.
\end{aligned}
\tag{15}
$$

The retained captured graph controls the first and third terms. Neither a finite-order norm estimate for $r$ nor the two-power gain in (12) controls the last term; the second term is the same actual scattering commutator isolated in [stationary comparison energy derivative](stationary-comparison-energy-derivative.md#terminal-energy-graph).

For quantitative bookkeeping, a separately controlled generator piece of size $h^N$ with a channel graph loss $h^{-L}$ would give a pointwise energy error of order $h^{N-3/2-L/2}$ by the existing one-dimensional interpolation. The original sixth-order residual therefore tolerates only $L<1/3$ at the $h^{13/3}$ target. The far part in (14), considered separately with $N=8$, tolerates $L<13/3$; to obtain the requested integral bound $O(h^6)$ for that part directly, one would need $L\le2$. No such loss bound for $W^*$ is proved by this note.

The proved results are (3)--(4), the actual interior cancellation (7)--(10), and the existing-column laboratory identity (12a)--(12c). Equations (12)--(14) specify the gain available after the stated localization transfer. The near-energy residual, the terminal scattering commutator, and the channel graph of the actual capture remainder still require a separate argument. No exterior rotation order has been assigned to an unestimated global scattering graph. The completed preparation and all its histories remain unchanged.
