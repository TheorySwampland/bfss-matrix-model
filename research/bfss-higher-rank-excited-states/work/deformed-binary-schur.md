# Deformed binary Schur reduction

Date: 2026-10-14. Batch: 040. Status: a new local SU(3) reduction on the unrestricted binary cone, awaiting independent review. The [entry](../ENTRY.md) was read in full. This note uses the actual common physical form from [nested binary balanced form](nested-binary-balanced-form.md) and [SU(3) cluster-compatible deformation](su3-cluster-compatible-deformation.md). It does not prove the global Fredholm theorem or exclude positive point spectrum.

## Result

Fix sufficiently small binary cone size and a fixed fast width, and then take the outer radius large. On each dyadic outer annulus, retain the real covariant fast section with a compact fast cutoff. Its projection is independent of the complex deformation parameter. On this fixed splitting the actual deformed Hamiltonian has a complementary form inverse with a uniform energy bound. Its Schur form is

\[
\boxed{\quad
S_{i\theta}(z)=H_2(i\theta)+e^{-2i\theta}T_C-z+V_{R,\theta}(z),
\qquad
\|V_{R,\theta}(z)\|_{\mathcal V_K\to\mathcal V_K^*}
\le C_{\theta,Z}R^{-\beta_\theta},
\quad}
\tag{1}
\]

where $z$ ranges over a fixed compact set $Z$, $\theta$ is fixed and sufficiently small, and $\beta_\theta>0$. Here $H_2(i\theta)$ is the physical deformed child Hamiltonian restricted as a form to the local coefficient base, $T_C$ is the complete relative-center kinetic form, and $\mathcal V_K$ is the form space of the undeformed physical child plus $T_C+1$. No child energy, child position independent of $R$, occupation, or angular cutoff is imposed. The condition is only $|B|<\epsilon|C|$.

The rate in (1) is deliberately weaker than the real-axis estimate. It follows by a two-constants argument applied to bounded holomorphic **form coefficients**. The complementary inverse is instead proved directly by coercivity. Thus no real spectral gap is continued into the complex plane without an estimate.

## Fixed physical domain

Write $r=|C|$ and work on a slow annulus and its actual fast tube,

\[
\mathcal O_R=\{R<r<2R,\ |B|<\epsilon r\},
\qquad |Y|<K.
\tag{2}
\]

Nested collars can replace the displayed boundaries. All constants are uniform over a finite intrinsic angular cover. Choose (2) inside an inner binary region on which the global deformation agrees exactly with

\[
(C,B,Y)\longmapsto
(e^sC,\Phi_s^{(2)}(B),e^{-s/2}Y).
\tag{3}
\]

The more distant angular, ratio, and fast transitions belong to the subsequent global gluing problem. They are not included by silently replacing the global map with (3) on an overlap.

Use the exact physical half-density and residual gauge action before taking the local Dirichlet closure. Denote the actual undeformed and deformed forms by $q_0$ and $q_s$. The positive reference form is

\[
q_{\rm ref}=q_2^{\rm ung}+t_C^{\rm hor}+q_{\rm ext},
\qquad
H_{\rm ext}=\frac1{16}\sum_\alpha E_\alpha^2.
\tag{4}
\]

The child in (4) remains ungauged with its arbitrary external spectator. In particular its color-angular derivative is retained. The nested form theorem gives, uniformly in $R$,

\[
c\bigl(q_{\rm ref}+\|\cdot\|^2\bigr)
\le q_0+C\|\cdot\|^2
\le C\bigl(q_{\rm ref}+\|\cdot\|^2\bigr),
\qquad
|q_s-q_0|\le C|s|(q_0+C\|\cdot\|^2).
\tag{5}
\]

The last inequality is interpreted by polarization for off-diagonal pairings. It defines a bounded holomorphic family on one completed physical form domain $\mathcal V$. Let its norm be the square root of $q_{\rm ref}+\|\cdot\|^2$ with a sufficiently large fixed scalar shift if needed.

Let $\Omega(C,B;Y)$ be the [covariant fast section](covariant-fast-moment.md), multiplied by a fixed-width smooth even cutoff supported in $|Y|<K/4$ and normalized. The cutoff is one on a smaller width. Every finite oscillator norm of its discarded tail, including the finite slow derivatives used below, is $O(R^{-m})$ for any prescribed $m$ after taking enough available moments. No Gaussian formula for the covariant spectral average is needed.

Set

\[
Jf=\Omega f,\qquad P=JJ^*,\qquad Q=1-P.
\tag{6}
\]

The section is external-fermion even. Consequently it commutes with the child Clifford action. Its exact gauge covariance identifies its retained physical coefficient with the usual physical SU(2) coefficient, tensor the outer-center Clifford factor. The retained space therefore has form

\[
k_0=q_2^{\rm phys}+t_C,
\qquad
\|f\|_{\mathcal V_K}^2=k_0[f]+\|f\|^2.
\tag{7}
\]

The section and its adjoint are bounded respectively $\mathcal V_K\to\mathcal V$ and $\mathcal V\to\mathcal V_K$. The companion [deformed binary complement](deformed-binary-complement.md) gives the details. In particular $P\mathcal V\subset\mathcal V$, so $\mathcal V_Q=Q\mathcal V$ is a closed form space in $Q\mathscr H$. Its norm can equivalently be taken from $q_{\rm ref}$ alone once $R$ is large.

For clarity, the domain argument uses the averaged child charge identity and

\[
\int r^{-3}V_B|u|^2
\le R^{-3}q_2^{\rm ung}[u]+C\epsilon R^{-2}\|u\|^2.
\tag{8}
\]

It does not use $T_B+V_B\lesssim H_2$ on the full child Hilbert space. Dirichlet traces are preserved because $J$ is fiberwise over the slow base and its fast section has an interior support collar.

## Real form coefficient

The [covariant diagonal calculation](covariant-channel-diagonal-form.md), followed by the unrestricted-child form argument in [binary Hamiltonian intertwining](binary-hamiltonian-intertwining.md#uniform-form-input), gives

\[
\begin{aligned}
|q_0[Jf,Jg]-k_0[f,g]|
&\le CR^{-2}\|f\|_{\mathcal V_K}\|g\|_{\mathcal V_K},\\
|q_0[w,Jf]|+|q_0[Jf,w]|
&\le CR^{-1}\|w\|_{\mathcal V_Q}\|f\|_{\mathcal V_K},
\qquad w\in\mathcal V_Q.
\end{aligned}
\tag{9}
\]

These are Hamiltonian **form** estimates, not estimates that identify a mixed Hamiltonian block with a mixed charge. Their unrestricted-child input on (2) is

\[
\|\nabla_{B,C}f\|^2+\|\kappa(B)f\|^2
\le C\bigl(k_0[f]+R\|f\|^2\bigr),
\qquad
\kappa(B)^2=\sum_{i<j}|[B_i,B_j]|^2.
\tag{10}
\]

Indeed the child Yukawa norm is at most $C|B|\le C\epsilon R$, whereas the averaged child charge square is nonnegative on its full ungauged domain. Combining (10) with the charge bounds

\[
\begin{aligned}
\|\Delta_\alpha f\|
&\le CR^{-3}\bigl(\|\kappa f\|+\|\nabla f\|\bigr)
 +CR^{-5/2}\|f\|,\\
\|B_\alpha f\|
&\le CR^{-3/2}\bigl(\|\kappa f\|+\|\nabla f\|\bigr)
 +CR^{-1}\|f\|
\end{aligned}
\tag{11}
\]

gives the first line of (9). For the second line, transfer finite fast derivatives in $B_\alpha^*w$ onto the covariant bra and use the actual complementary energy to control the remaining slow kinetic and quartic terms. The estimate is $\|B_\alpha^*w\|\le CR^{-3/2}\|w\|_{\mathcal V_Q}$; the Yukawa shift $CR\|w\|^2$ is absorbed by complementary coercivity. Insert these bounds into the exact averaged charge form identity. This is the full mixed-form argument in the cited intertwining note.

## Transported real section

For real $t$ small, let $U_t$ be the unitary physical pullback under (3), and let $V_t$ be the child-plus-center pullback under $(C,B)\mapsto(e^tC,\Phi_t^{(2)}B)$. The exact physical density flattening makes these ordinary product coordinate pullbacks in the flat slice measure. Put

\[
J_t=U_tJV_t^{-1},\qquad
k_t=q_2^{\rm phys}(t)+e^{-2t}t_C.
\tag{12}
\]

When a support moves, (12) is understood between its original and image collar; the real form estimates are applied on a slightly larger fixed relative cone. No Dirichlet boundary is asserted to be invariant under dilation.

The rank-two balanced map has

\[
\Phi_t^{(2)}(B)=\lambda B+\delta_t(B),
\qquad
\lambda=e^t,\quad \mu=e^{-t/2},
\qquad
\|\delta_t\|_\infty+\|D\delta_t\|_\infty\le C|t|.
\tag{13}
\]

Before the negligible cutoff adjustment, its transported external section is

\[
\Omega_t(C,B;Y)
=\mu^{d_f/2}\Omega(\lambda C,\lambda B+\delta_t(B);\mu Y).
\tag{14}
\]

The normalized covariant section is exactly homogeneous under a simultaneous positive dilation of its block-diagonal argument and the inverse square-root dilation of its fast argument. This follows directly from the homogeneous frozen charge and the positive scalar-reference normalization used to construct the covariant line. Thus (14) equals the section with $B$ replaced by $B+\lambda^{-1}\delta_t(B)$. Its dimensionless parameter changes by $O(R^{-1})$.

Uniform finite parameter and oscillator estimates imply, with $D_t=J_t-J$,

\[
\|D_t(C,B)\|_{\mathbb C\to\mathcal W_f^m}\le C_mR^{-1},
\qquad
\|\nabla_{B,C}^{\rm hor}D_t(C,B)\|_{\mathbb C\to\mathcal W_f^m}
\le C_mR^{-1}.
\tag{15}
\]

The oscillator norm in (15) uses the normalized variable $r^{1/2}Y$. The derivative estimate is intentionally only $O(R^{-1})$: $D\delta_t$ is bounded, and need not gain another inverse radius. For a fixed fast cutoff, the transformed cutoff differs from the original only in a remote oscillator collar; the corresponding errors are smaller than any prescribed inverse power. Take $|t|$ small so both supports remain inside $|Y|<K/2$.

If $S_{2,\alpha}$ is a child charge, its product rule gives

\[
S_{2,\alpha}(D_tf)
=D_tS_{2,\alpha}f+[S_{2,\alpha},D_t]f.
\tag{16}
\]

Only a first derivative of the even external section occurs in the commutator. The corresponding center product rule is the covariant horizontal one. The full fast energy of $D_tf$ is at most $CR$ times its normalized oscillator norm squared. Equations (15)--(16) therefore give

\[
\boxed{
\|D_tf\|_{\mathcal V}\le CR^{-1/2}\|f\|_{\mathcal V_K},
\qquad
\|D_t^*u\|_{\mathcal V_K}\le CR^{-1}\|u\|_{\mathcal V}.
}
\tag{17}
\]

For the second bound, apply the adjoint version of (16) and the child charge norm inside $q_{\rm ref}$. This is precisely where retaining the full ungauged child form avoids an angular-representation restriction. The fast-energy cost is needed for the first bound only.

## Fixed-section estimate on the real axis

Real unitary transport of (9), using the uniform real form equivalences for $U_t$ and $V_t$, gives the same estimates with $J_t$, $k_t$, and its orthogonal complement $Q_t=1-J_tJ_t^*$. In particular

\[
|q_t[J_tf,J_tg]-k_t[f,g]|
\le CR^{-2}\|f\|_{\mathcal V_K}\|g\|_{\mathcal V_K}.
\tag{18}
\]

The real child pullback preserves $\mathcal V_K$ with uniform norm because its actual form has the anchored estimate already proved for SU(2). Equations (5) and (17) then allow both occurrences of $J_t$ in (18) to be replaced by $J$ at cost $CR^{-1/2}$:

\[
|q_t[Jf,Jg]-k_t[f,g]|
\le CR^{-1/2}\|f\|_{\mathcal V_K}\|g\|_{\mathcal V_K}.
\tag{19}
\]

For the fixed complementary vector $w\in\mathcal V_Q$, decompose it relative to $P_t$ and observe

\[
a_t=J_t^*w=D_t^*w,
\qquad
\|a_t\|_{\mathcal V_K}\le CR^{-1}\|w\|_{\mathcal V_Q}.
\tag{20}
\]

The $Q_t w$ pairing with $J_t f$ has the transported $O(R^{-1})$ bound. The $J_ta_t$ pairing has that same bound by (20), and replacing $J_t f$ by $Jf$ costs $O(R^{-1/2})$ by (17). Hence both actual mixed forms obey

\[
|q_t[w,Jf]|+|q_t[Jf,w]|
\le CR^{-1/2}\|w\|_{\mathcal V_Q}\|f\|_{\mathcal V_K}.
\tag{21}
\]

The estimates are uniform for all real $|t|\le a$, for some fixed $a>0$, and all sufficiently large $R$. The proof uses the unrestricted cone throughout.

## Holomorphic transfer of decay

Keep $J$, $Q$, $\mathcal V_K$, and $\mathcal V_Q$ fixed. Define the bounded form maps

\[
\begin{aligned}
E_R(s)[f,g]&=q_s[Jf,Jg]-k_s[f,g],\\
M_R(s)[w,f]&=q_s[w,Jf],\\
N_R(s)[f,w]&=q_s[Jf,w],
\qquad
k_s=q_2^{\rm phys}(s)+e^{-2s}t_C.
\end{aligned}
\tag{22}
\]

The two mixed maps are kept separately: at complex $s$ they need not be adjoints. Common-domain holomorphy, (5), and the bounded maps in (6)--(7) show that all three are holomorphic and uniformly bounded on $|s|<s_0$, as maps between the indicated fixed form spaces. This step uses only the fixed real section, so no antiholomorphic normalization of a moving projection occurs.

Choose $a<s_0$ so that the closed disk of radius $a$ lies in a slightly larger such disk. For a scalar pairing of one of the maps in (22) against unit form vectors, the real diameter has bound $CR^{-1/2}$ by (19)--(21), while the upper semicircle has bound $C$ independent of $R$. The two-constants principle on the upper half disk gives

\[
|F_R(i\theta)|\le CR^{-\omega_\theta/2},
\qquad
\omega_\theta=1-\frac4\pi\arctan\frac\theta a,
\qquad 0<\theta<a.
\tag{23}
\]

Indeed $(a+s)/(a-s)$ maps this half disk to a quadrant, and the harmonic measure of its real diameter at $i\theta$ is the displayed $\omega_\theta$. Apply the scalar maximum principle first and then take the supremum over unit vectors. The lower half disk gives the same formula with $|\theta|$. Thus

\[
\|E_R(i\theta)\|+\|M_R(i\theta)\|+\|N_R(i\theta)\|
\le C_\theta R^{-\beta_\theta},
\qquad
\beta_\theta=\frac12\left(1-\frac4\pi\arctan\frac{|\theta|}a\right)>0.
\tag{24}
\]

The result requires a fixed angle strictly inside the disk. It makes no uniform positive-rate claim as $|\theta|\uparrow a$. An optimal power is unnecessary for an exterior form perturbation tending to zero.

## Actual complementary inverse

The [companion complement argument](deformed-binary-complement.md) begins with the scalar-center fast occupation gap. On $Q\mathcal V$, the covariant line is $O(\epsilon)$ from the scalar line, and the full nonnegative $H_{\rm ext}$ differs from the scalar oscillator by a relative $O(\epsilon)$ error plus $O(\epsilon r)$. For sufficiently small fixed $\epsilon$, this gives

\[
q_{\rm ext}[w]\ge c\|r^{1/2}w\|^2,
\qquad w\in\mathcal V_Q.
\tag{25}
\]

This is a lower bound on the complement of the chosen approximate line; it does not assert an exact zero mode for noncommuting $B$. Equations (5) and (25), followed by a sufficiently small fixed choice of $|s|$, give for $z\in Z$ and $R$ sufficiently large

\[
\operatorname{Re}\bigl(q_s[w]-z\|w\|^2\bigr)
\ge c_Z\|w\|_{\mathcal V_Q}^2,
\qquad
\|w\|_{\mathcal V_Q}^2\ge cR\|w\|^2.
\tag{26}
\]

Let $D_R(s)$ be the sectorial operator represented by the actual restricted form. Lax--Milgram gives the inverse as a bounded form map

\[
\mathcal R_Q(s,z):\mathcal V_Q^*\longrightarrow\mathcal V_Q,
\qquad
\|\mathcal R_Q(s,z)\|\le C_Z.
\tag{27}
\]

Its Hilbert-space realization satisfies $\|(D_R(s)-z)^{-1}\|\le C_Z/R$, and its two-sided $q_{\rm ref}^{1/2}$ sandwich is uniformly bounded. The compression has been defined on the actual physical form domain before invoking its inverse.

## Schur form

The fixed orthogonal splitting has diagonal retained form $k_s-z+E_R(s)$ and mixed forms $M_R(s),N_R(s)$. Its exact form Schur complement is

\[
S_R(s,z)
=k_s-z+E_R(s)-N_R(s)\mathcal R_Q(s,z)M_R(s).
\tag{28}
\]

Products here are between form spaces and their duals; the mixed differential operators need not be bounded on the Hilbert space. Equations (24) and (27) imply

\[
\|E_R(i\theta)-N_R(i\theta)\mathcal R_Q(i\theta,z)M_R(i\theta)\|
\le C_{\theta,Z}\bigl(R^{-\beta_\theta}+R^{-2\beta_\theta}\bigr),
\tag{29}
\]

which proves (1). The source transformation and reconstruction are the usual exact block equations: for retained coefficient $f$ and complementary source $h_Q$, set

\[
w=\mathcal R_Q(s,z)\bigl(h_Q-M_R(s)f\bigr).
\tag{30}
\]

Then $Jf+w$ belongs to the local physical form domain, and it solves the local weak equation exactly when $f$ solves the Schur equation with transformed source. If the source is in the Hilbert space, the resulting vector lies in the operator domain of the local sectorial realization by its representation theorem. No separate formal differential-domain assertion is required.

## Scope

The reduction is uniform in all allowed child sizes and angular modes. The child in the complementary estimate is ungauged with its full spectator action; the retained coefficient is the physical child because the covariant vacuum section is exactly equivariant. The noncommuting external operator is retained in the reference form and used only through positivity, its uniform oscillator control, and complementary coercivity.

For a global Fredholm construction, (29) should be extended by nested slow cutoffs into the full child-plus-center model form space. One must still invert that full tensor model away from its spectral set and estimate the physical commutators in the ratio, fast, and chart transitions. This note does not infer invertibility of a Dirichlet child cone from full-space model invertibility, nor does it call a decaying principal form coefficient compact without a parametrix. Those are separate gluing requirements.
