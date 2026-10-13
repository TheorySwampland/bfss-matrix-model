# Regular band dressed dynamics

Date: 2026-10-13. Status: a new energy-filtered dynamical reconstruction for the actual regular tubular Dirichlet BFSS operator at fixed occupation cutoff. It closes the full-tube-to-band dynamical step left open in [regular band subprincipal form](regular-band-subprincipal.md), while retaining the distinction between this artificial-boundary operator and full-space BFSS evolution. The unit [ENTRY](../ENTRY.md) supplies the scope. This is a new derivation from the established global tube forms, not an independent audit.

The [second-order continuation](second-order-band-dressing.md) adds the actual bounded virtual correction and normalized graph, improving dressed propagation to $O(h^2)$ while retaining the energy filters and endpoint reconstruction. The first-order theorem below is unchanged.

## Result

Fix the regular base, tube, rank, and occupation cutoff $M$ of [regular occupation chart gluing](regular-occupation-chart-gluing.md). Work in the actual physical Dirichlet Hilbert space of that tube. Let

$$
H=H_h\ge0,\qquad
I=J_{h,M},\qquad
P=II^*,\qquad Q=1-P,
\tag{1}
$$

where $I$ is the exact isometry from the retained neutral bundle into the physical tube. Let $A=A_h$ be the actual band compression and $D=D_h$ the actual complementary operator, each defined by restricting the full quadratic form. Thus $A\ge0$ and, after choosing $M$ sufficiently large for the fixed energy range,

$$
D\ge d>\Lambda_1>\Lambda_0\ge0
\tag{2}
$$

uniformly for small $h$. The energy margins in (2) are fixed. All constants below may depend on these margins and on fixed $M$.

Choose real smooth compactly supported functions $\phi,\chi$ such that

$$
\operatorname{supp}\phi\subset(-\infty,\Lambda_0),\qquad
\chi=1\text{ near }\operatorname{supp}\phi,\qquad
\operatorname{supp}\chi\subset(-\infty,\Lambda_1).
\tag{3}
$$

Define the filtered reconstruction

$$
\boxed{\mathcal J_h=\chi(H)I\phi(A).}
\tag{4}
$$

It maps into the **actual operator domain** $D(H)$ and satisfies

$$
\boxed{
\|\mathcal J_h-I\phi(A)\|\le Ch,
\qquad
\|H\mathcal J_h-\mathcal J_hA\|\le Ch^2.
}
\tag{5}
$$

The second difference in (5) is an actual bounded Hilbert-space operator, not only a form-dual estimate. Consequently, with $U_H(\tau)=e^{-i\tau H/h}$ and $U_A(\tau)=e^{-i\tau A/h}$,

$$
\boxed{
\|U_H(\tau)\mathcal J_h-\mathcal J_hU_A(\tau)\|
\le Ch|\tau|,
}
\tag{6}
$$

and the undressed band initialization obeys

$$
\boxed{
\|U_H(\tau)I\phi(A)-I U_A(\tau)\phi(A)\|
\le Ch(1+|\tau|).
}
\tag{7}
$$

Let $B=B_h$ be the complete first-order Taylor generator in [regular band subprincipal form](regular-band-subprincipal.md#coefficient). For a smooth fixed energy cutoff $\vartheta$ supported below $\Lambda_0$, the same result holds directly with

$$
\mathcal J_h^{\rm Tay}=\chi(H)I\vartheta(B),
\tag{8}
$$

provided $\chi=1$ near $\operatorname{supp}\vartheta$:

$$
\boxed{
\begin{aligned}
\|\mathcal J_h^{\rm Tay}-I\vartheta(B)\|&\le Ch,\\
\|H\mathcal J_h^{\rm Tay}-\mathcal J_h^{\rm Tay}B\|&\le Ch^2,\\
\|U_H(\tau)I\vartheta(B)-I e^{-i\tau B/h}\vartheta(B)\|
&\le Ch(1+|\tau|).
\end{aligned}
}
\tag{9}
$$

In particular, on a fixed semiclassical time interval the actual full-tube reconstruction error is $O(h)=o(h^{2/3})$. A reduction of the Taylor PDE to a particular crossing transport ODE remains separate, as does removal of the artificial tube boundary.

## Form input

The [actual-complement estimate](regular-occupation-chart-gluing.md#actual-complement) and the fixed-$M$ compressed comparison give precisely the following uniform form bound. With

$$
\mathcal V_A=D((A+1)^{1/2}),\qquad
\mathcal V_D=D(D^{1/2}),
$$

write the mixed form as

$$
b_h(v,f)=q_h[v,If],
\qquad
|b_h(v,f)|
\le Ch\|D^{1/2}v\|\|(A+1)^{1/2}f\|.
\tag{10}
$$

Indeed, the earlier parameter is $\eta=h\sqrt{M+1}=O_M(h)$. The actual $D$ form controls the full complementary oscillator/slow graph, while the actual $A+1$ form is uniformly equivalent to the retained Born–Oppenheimer graph. This converts the earlier mixed estimate into (10).

The projection $P$ preserves the full form domain. Under the identification $f\oplus v\mapsto If+v$,

$$
\begin{aligned}
D(q_h)&=\mathcal V_A\oplus\mathcal V_D,\\
q_h[If+v]&=a_h[f]+d_h[v]+2\operatorname{Re}b_h(v,f).
\end{aligned}
\tag{11}
$$

The full tube operator is nonnegative because it is the Dirichlet closure of the actual physical BFSS form. Its band and complementary restrictions are therefore nonnegative as well. No positivity is inferred from a truncated oscillator Hamiltonian.

Set $H_0=A\oplus D$ on this orthogonal decomposition. From (10),

$$
|q_h[u]-q_{H_0}[u]|
\le Ch\bigl(q_{H_0}[u]+\|u\|^2\bigr),
\tag{12}
$$

and hence, as forms,

$$
\boxed{
(1-Ch)(H_0+1)\le H+1\le(1+Ch)(H_0+1).
}
\tag{13}
$$

Equations (10)–(13), together with the strict complementary gap (2), are the entire abstract input for (4)–(7). No small unweighted norm of the full unbounded off-diagonal differential operator is assumed.

## Smooth spectral comparison

Here is the functional-calculus consequence of (12) that will be used. If two self-adjoint lower-bounded operators $K_1,K_0$ have a common form domain and

$$
|q_{K_1}[u]-q_{K_0}[u]|
\le\epsilon\langle u,(K_0+c)u\rangle,
\qquad K_0+c\ge1,
\tag{14}
$$

with $\epsilon$ small, then for every fixed $\chi\in C_c^\infty(\mathbb R)$,

$$
\|\chi(K_1)-\chi(K_0)\|\le C_\chi\epsilon.
\tag{15}
$$

To see this, let $K=K_0+c$ and represent the form difference as $K^{1/2}SK^{1/2}$, where $S=S^*$ and $\|S\|\le\epsilon$. The form resolvent identity is

$$
(K_1-z)^{-1}-(K_0-z)^{-1}
=-[(K_1-z)^{-1}K^{1/2}]\,S\,[K^{1/2}(K_0-z)^{-1}].
\tag{16}
$$

For $\operatorname{Re}z$ in a fixed compact interval and $0<|\operatorname{Im}z|\le1$, comparability of $K$ with $K_1+c$ and the spectral theorem bound each weighted resolvent by $C|\operatorname{Im}z|^{-1}$. Thus the difference in (16) is bounded by $C\epsilon|\operatorname{Im}z|^{-2}$. Integrating against a compact almost-analytic extension with $\bar\partial\widetilde\chi=O(|\operatorname{Im}z|^2)$ proves (15) in operator norm.

Apply this argument to $H,H_0$ with $\epsilon=Ch$. Because $\chi$ is supported below the complementary gap,

$$
\|\chi(H)-\chi(H_0)\|\le Ch,
\qquad
\chi(H_0)=I\chi(A)I^*.
\tag{17}
$$

The first conclusion in (5) now follows immediately from $\chi(A)\phi(A)=\phi(A)$. This argument also proves

$$
\|\mathcal J_h^*\mathcal J_h-\phi(A)^2\|\le Ch.
\tag{18}
$$

Thus the reconstruction is a near-isometry on any smaller spectral interval where $\phi=1$. It need not be an isometry on the entire retained Hilbert space, since it deliberately includes an energy filter.

## Weighted leakage

The decisive gain uses the equation of the actual low-energy spectral subspace. Put

$$
E=\mathbf1_{[0,\Lambda_1]}(H),\qquad K_E=HE,
\qquad \|K_E\|\le\Lambda_1.
\tag{19}
$$

Since $E$ has bounded spectral support, it maps into $D(H)$. The form comparison (13) gives initial uniform bounds

$$
\|(A+1)^{1/2}I^*E\|+\|D^{1/2}QE\|\le C.
\tag{20}
$$

Define the form coupling $C_h:\mathcal V_A\to\mathcal V_D^*$ by $C_hf(v)=b_h(v,f)$. The notation $D^{-1/2}C_hf$ denotes its Riesz representative in the complementary Hilbert space; (10) means

$$
\|D^{-1/2}C_hf\|\le Ch\|(A+1)^{1/2}f\|.
\tag{21}
$$

For $u=Ew$, test $Hu=K_Ew$ against an arbitrary $v\in\mathcal V_D$. The complementary block equation holds in the form dual:

$$
DQu+C_hI^*u=QHu.
\tag{22}
$$

Multiplying this identity by $D^{-1/2}$ is legitimate in the form-dual sense. With the bounded operator $T=D^{1/2}QE$, it gives

$$
\boxed{
T=-D^{-1/2}C_hI^*E+D^{-1}TK_E.
}
\tag{23}
$$

For the last term, use $EK_E=K_E$ and $QE=D^{-1/2}T$. The first term has norm $O(h)$ by (20)–(21), while the second has norm at most $(\Lambda_1/d)\|T\|$. The strict inequality in (2) therefore yields

$$
\boxed{
\|D^{1/2}QE\|\le\frac{Ch}{1-\Lambda_1/d}.
}
\tag{24}
$$

In particular $\|QE\|\le Ch/\sqrt d$. This is stronger than the arbitrary-vector Markov estimate: it uses the actual spectral equation through (22), not only a form-energy ceiling.

Since $\chi(H)=E\chi(H)$, (24) implies

$$
\boxed{
\|D^{1/2}Q\chi(H)\|\le Ch,
\qquad
\|\chi(H)QD^{1/2}\|\le Ch.
}
\tag{25}
$$

The second expression means the bounded extension of the operator initially defined on $D(D^{1/2})$; it is the adjoint of the first, since $\chi$ is real.

## Actual defect

Both products in $H\mathcal J_h-\mathcal J_hA$ are individually bounded: $H\chi(H)$ is bounded, and $A\phi(A)$ is bounded. Moreover $\mathcal J_h$ maps into $D(H)$. This resolves the operator-domain issue before estimating the defect.

For arbitrary full-space $w$ and retained $f$, set $u=\chi(H)w\in D(H)$ and $g=\phi(A)f\in D(A)$. The exact form decomposition gives

$$
\begin{aligned}
\langle w,(H\mathcal J_h-\mathcal J_hA)f\rangle
&=q_h[u,Ig]-a_h[I^*u,g]\\
&=b_h(Qu,g).
\end{aligned}
\tag{26}
$$

Equations (10) and (25) give

$$
|b_h(Q\chi(H)w,\phi(A)f)|
\le Ch^2\|w\|\|f\|.
\tag{27}
$$

Equivalently, the exact defect has the factorization

$$
\boxed{
H\mathcal J_h-\mathcal J_hA
=[\chi(H)QD^{1/2}]
[D^{-1/2}C_h\phi(A)],
}
\tag{28}
$$

where each displayed bracket is a bounded $O(h)$ operator. This proves the second assertion in (5). The expression $\chi(H)QC_h\phi(A)$ is meaningful through (28); it is not an assertion that the unsmoothed coupling $C_h$ is a bounded Hilbert-space operator.

For retained inputs in $D(A)$, differentiate the two propagators on their actual domains and integrate. The bounded defect then extends the identity to all retained inputs:

$$
U_H(\tau)\mathcal J_h-\mathcal J_hU_A(\tau)
=-\frac ih\int_0^\tau
U_H(\tau-s)(H\mathcal J_h-\mathcal J_hA)U_A(s)\,ds.
\tag{29}
$$

Unitarity proves (6). Inserting $\mathcal J_h=I\phi(A)+O(h)$ at both endpoints and using the commutation of $\phi(A)$ with $U_A$ proves (7). The same argument covers negative times.

## Taylor generator

The fixed-$M$ subprincipal note gives a common Dirichlet operator domain for $A$ and $B$, the relative form difference $O(h^2)$, and the stronger estimate

$$
\|(A-B)\vartheta(B)\|\le Ch^2
\tag{30}
$$

for any fixed smooth compact energy filter. The elliptic graph estimate there also gives $\|(A+1)^{1/2}\vartheta(B)\|\le C$.

Applying the spectral comparison (15) to $A,B$, with a fixed positive shift if needed for $B$, gives

$$
\|\chi(A)-\chi(B)\|\le Ch^2.
\tag{31}
$$

Therefore

$$
\begin{aligned}
\mathcal J_h^{\rm Tay}-I\vartheta(B)
&=[\chi(H)-\chi(H_0)]I\vartheta(B)\\
&\quad+I[\chi(A)-\chi(B)]\vartheta(B)
=O(h),
\end{aligned}
\tag{32}
$$

where $\chi(B)\vartheta(B)=\vartheta(B)$. The common operator domain allows the same mixed-form computation as (26), now with $g=\vartheta(B)f\in D(A)\cap D(B)$. It yields the actual operator identity

$$
\begin{aligned}
H\mathcal J_h^{\rm Tay}-\mathcal J_h^{\rm Tay}B
&=[\chi(H)QD^{1/2}]
[D^{-1/2}C_h\vartheta(B)]\\
&\quad+\chi(H)I(A-B)\vartheta(B).
\end{aligned}
\tag{33}
$$

The first term is $O(h^2)$ by (21), (25), and the bounded filtered $A$ form graph. The second is $O(h^2)$ by (30). Both $H\mathcal J_h^{\rm Tay}$ and $\mathcal J_h^{\rm Tay}B$ are individually bounded, owing to their smooth energy cutoffs. Equations (32)–(33), followed by the same Duhamel argument, prove every assertion in (9).

This direct composition retains the complete matrix Taylor generator, including its exact Berry connection and its first-order shape, cubic, and Yukawa contributions. It does not replace the energy-dependent stationary Feshbach form by a putative time generator.

## Reverse extraction

There is also a comparison for arbitrary actual low-energy tube states, rather than only prepared retained inputs. With the same filters, set

$$
\mathcal K_h=\chi(A)I^*\phi(H).
\tag{34}
$$

This maps into $D(A)$, and both $A\mathcal K_h$ and $\mathcal K_hH$ are bounded. Equation (17), together with $\chi(H)\phi(H)=\phi(H)$, gives

$$
\mathcal K_h-I^*\phi(H)
=I^*[\chi(H_0)-\chi(H)]\phi(H)=O(h).
\tag{35}
$$

The same mixed-form calculation as (26), with its arguments reversed, yields the actual bounded defect

$$
\boxed{
A\mathcal K_h-\mathcal K_hH
=-[D^{-1/2}C_h\chi(A)]^*
[D^{1/2}Q\phi(H)],
\qquad
\|A\mathcal K_h-\mathcal K_hH\|\le Ch^2.
}
\tag{36}
$$

Both factors in (36) are $O(h)$ by (21), (24). Duhamel therefore gives

$$
\|U_A(\tau)\mathcal K_h-\mathcal K_hU_H(\tau)\|
\le Ch|\tau|.
\tag{37}
$$

Combining (35), (37), and $\|Q\phi(H)\|\le Ch$ proves the full-state reconstruction estimate

$$
\boxed{
\|U_H(\tau)\phi(H)-I U_A(\tau)I^*\phi(H)\|
\le Ch(1+|\tau|).
}
\tag{38}
$$

This includes every actual tube state in a smaller spectral interval on which $\phi=1$. Its retained datum is the ordinary exact extraction $I^*$; the omitted component is controlled by the actual spectral equation (22).

The same estimate holds with $U_A$ replaced by $e^{-i\tau B/h}$. To justify this last replacement, (35) first makes $I^*\phi(H)$ differ by $O(h)$ from $\chi(A)I^*\phi(H)$. The common elliptic graph estimate gives $\|(A-B)\chi(A)\|\le Ch^2$ as well as (30). Duhamel for $A,B$ on this filtered input then costs $Ch|\tau|$. No energy localization of the actual extraction is assumed without this preceding argument.

## Scope

The reconstruction and all spectral cutoffs preserve gauge, Weyl, and Spin(9) covariance whenever the tube/base domain has those symmetries. They retain the full physical neutral fiber. Internal occupation-energy crossings cause no difficulty because neither the leakage argument nor the functional calculus separates their eigenlines.

The proof is uniform for a **fixed** occupation cutoff and a fixed strict distance below the actual complementary gap. It does not establish uniform constants for growing $M$, a gap-touching energy window, a collision limit, or times diverging sufficiently rapidly with $h^{-1}$.

The operator $H$ throughout is the actual regular **tubular Dirichlet** operator. The result supplies a full-tube-to-band propagator comparison, so that particular dynamical reconstruction gap is closed. A full-space state entering or leaving this tube produces boundary/localization effects that are absent from this Dirichlet evolution. The subsequent [interior propagation theorem](regular-tube-interior-propagation.md) controls these effects for prepared interior packets by exact wave functional calculus; it also gives a longer fixed-time comparison under an explicit model collar-tail bound. These are local statements, and do not supply global BFSS scattering.

For the proposed degenerate crossing, the subsequent [matrix wavepacket theorem](quadratic-crossing-wavepacket.md) proves the $h^{2/3}$ law directly from the Taylor PDE with $O(h^{7/10})$ error. The present $O(h)$ comparison and the interior theorem preserve that coefficient for the prepared full-space packets. Collision/core matching, global radiation injectivity, and the higher-rank positive point-spectrum assertion remain unresolved.
