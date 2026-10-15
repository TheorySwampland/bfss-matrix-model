# Binary finite-height escape

Date: 2026-10-16. Batch: 050. Status: quantitative finite-height estimates for the same completed binary defect, using actual physical finite propagation and an exact terminal-channel moment bound. The early interval, terminal subtraction, and original prepared endpoint remain. No new reconstruction order or new preparation is introduced. The unit [ENTRY](../ENTRY.md) was read in full. No unchanged certificate was rerun; the deduction awaits independent review.

## Same source

Keep the exact physical Hamiltonian $H=\mathbb H_h$, exact child comparison $K=K_h$, wave operator $W=W_h$, and all four retained histories of [binary terminal channel completion](binary-terminal-channel-completion.md). Put

$$
\begin{aligned}
v_{\rm loc}(t)&=\sum_{i=0}^3J_i(t)u_i(t),
&v^\sharp(t)&=v_{\rm loc}(t)+Wu_4(t),\\
b_4(t)&=r_3(t)u_3(t),
&q(t)&=(H-ih\partial_t)v_{\rm loc}(t),\\
\mathcal F^\sharp(t)&=q(t)-Wb_4(t),
&R_t&=1+t.
\end{aligned}
\tag{1}
$$

The actual output cutoffs make $q(t)$ compactly supported in the physical outgoing binary boxes at each finite time. All physical collar and gluing terms are included. The accepted estimates give

$$
\begin{aligned}
\|\mathcal F^\sharp(t)\|&\le Ch^6R_t^{-3},
&\|q(t)\|&\le Ch^5R_t^{-2},\\
\mathfrak n_t(b_4)&\le Ch^5R_t^{-2},
&\|(W-F_4(t+s))e^{-isK/h}b_4(t)\|
&\le \frac{Ch}{R_t+s}\mathfrak n_t(b_4),\qquad s\ge0.
\end{aligned}
\tag{2}
$$

Here $\mathfrak n_t$ is the established finite captured-birth seminorm, including its fixed filtered graphs. It is not replaced by the possibly smaller norm of the sum of its seed terms. The last estimate is the actual future Cook estimate on that birth. It holds with the same wave operator and the same outgoing coefficient as before.

Let $\chi_c$ be a bounded physical cutoff in a compact core, and put

$$
z=E+i\eta,
\qquad 0<\eta\le1,
\qquad E\in I\Subset(0,\infty),
\qquad \mathscr R(z)=(H-z)^{-1}.
\tag{3}
$$

The core may depend on $h$; its support radius is retained when deciding the escape time. All global resolvent estimates below use $\mathscr R$, not an exterior Dirichlet inverse substituted into the wave-operator identity.

## Physical resolvent escape

The full physical Hamiltonian is nonnegative on its gauge-invariant Hilbert space. Its principal differential part is $-h^2\Delta/2$ and its matrix potential is local. Thus its second-order wave group has propagation speed $h/\sqrt2$ in the unreduced physical metric. The potential, including its $h^{-2}$ coefficient, does not change the characteristic cone. The same statement holds for an actual invariant Dirichlet exterior: its Friedrichs form is a restriction of the nonnegative physical form, and Dirichlet reflection does not increase propagation speed. No assertion that this Dirichlet realization equals the square of a self-adjoint Dirichlet supercharge is needed.

For either realization $H_\Omega$, set $k=\sqrt z$ with $\operatorname{Im}k>0$. The spectral theorem gives the exact norm-convergent representation

$$
(H_\Omega-z)^{-1}
=\frac{i}{k}\int_0^\infty e^{iks}\cos(s\sqrt{H_\Omega})\,ds.
\tag{4}
$$

The scalar identity can be checked before integrating against the spectral measure. If two physical cutoff supports have distance $d$, finite propagation makes their sandwiched wave group vanish for $s<\sqrt2d/h$. Since the wave group has norm at most one,

$$
\|\chi_1(H_\Omega-z)^{-1}\chi_2\|
\le\frac{1}{|k|\operatorname{Im}k}
\exp\left(-\frac{\sqrt2\operatorname{Im}k\,d}{h}\right)
\le\frac2\eta
\exp\left(-\frac{c\eta d}{h\sqrt{1+\sup I}}\right).
\tag{5}
$$

Here $|k|\operatorname{Im}k\ge\eta/2$. An operator-valued Cauchy estimate on $|\zeta-z|\le\eta/4$ proves, for every fixed finite $j$,

$$
\boxed{
\|\chi_1\partial_z^j(H_\Omega-z)^{-1}\chi_2\|
\le C_j\eta^{-j-1}
\exp\left(-\frac{c_j\eta d}{h\sqrt{1+\sup I}}\right).
}
\tag{6}
$$

This estimates the actual Hamiltonian with every fast, child, angular and Clifford component present. It does not identify a moving filter with a global spectral filter. It is valid at positive height without removing a real threshold from $I$.

For a prescribed error power $h^N$, (6) is exponentially effective once
$\eta d/h\ge C_N\log(1/h)$, with the displayed energy factor and any required prefactor included in $C_N$. At $\eta\asymp h$, choosing $d=C\log(1/h)$ gives one fixed power depending on $C$, not all powers for that one choice. A single family with arbitrary powers requires $\eta d/[h\log(1/h)]\to\infty$. If $\eta\ge h^{1-\delta}$ and $d$ is bounded below, every prescribed power follows without enlarging the source construction. For $\eta=h^a$ with $a>1$, a prescribed power instead requires a distance of order $C_Nh^{1-a}\log(1/h)$.

There is also a physical exterior conormal version for the compact source. Let $H_D$ be the actual exterior Dirichlet realization and let $U_0\Subset U_1$ be boundary collars separated from the source. For $u=(H_D-z)^{-1}\chi_2f$, the homogeneous collar equation, its zero Dirichlet trace, and the localized energy identity give

$$
\|h\nabla(\chi u)\|^2
+\|h^{-1}V_4^{1/2}\chi u\|^2
\le C_\Sigma\|u\|_{U_1}^2.
\tag{7}
$$

The negative fermionic multiplier is bounded on this collar. To test $N_eu=h^2\partial_{n_e}u/2$, extend an $H^{1/2}(\Sigma)$ trace into a normal layer of width $h^2$. Its $L^2$ norm is $O(h)$ and its $h$-weighted gradient and $h^{-1}V_4^{1/2}$ norms are bounded by the trace norm, with the collar's potential and geometry constants retained. Green's identity and (7) therefore give

$$
\|N_e\partial_z^j(H_D-z)^{-1}\chi_2\|_{L^2\to H^{-1/2}(\Sigma)}
\le C_{\Sigma,j}\eta^{-j-1}
\exp\left(-\frac{c_j\eta d}{h\sqrt{1+\sup I}}\right),
\tag{8}
$$

where $d=\operatorname{dist}(U_1,\operatorname{supp}\chi_2)$. The derivatives follow by the same holomorphic estimate. On uniformly regular collars at radius $L_\Sigma\ge1$, choosing normal width $h^2/(1+L_\Sigma)^2$ gives, for example, a bound $C_\Sigma\le C_{\rm geom}(1+L_\Sigma)^{3/2}$ using $V_4=O(L_\Sigma^4)$ and $V_F=O(L_\Sigma)$. Arbitrary growing geometries require their actual constants. The current-scaled conormal $2N_e/(ih)$ adds its explicit $h^{-1}$ factor.

Equation (8) concerns compact exterior forcing. The following terminal-wave calculation concerns the global resolvent. Applying it to $R_D(z)(Wb_4|_{\Omega_e})$ would require additional boundary Poisson rows and is not done here.

## Terminal channel moment

Fix a source birth at $t$, abbreviate $R=R_t$, $b=b_4(t)$ and $n=\mathfrak n_t(b)$, and assume first that all its future reconstructed outputs are outside the core:

$$
\chi_cF_4(t+s)e^{-isK/h}b=0,
\qquad s\ge0.
\tag{9}
$$

This is an assertion about the actual physical output cutoffs. It holds after a sufficiently late time for any fixed $h$ and any fixed compact core. Exact intertwining and (2) then give

$$
\|\chi_c e^{-isH/h}Wb\|
=\|\chi_cWe^{-isK/h}b\|
\le\frac{Ch}{R+s}n.
\tag{10}
$$

Use the actual upper-half-plane formula

$$
\mathscr R(z)=\frac{i}{h}\int_0^\infty e^{izs/h}e^{-isH/h}\,ds.
\tag{11}
$$

Differentiating its scalar exponential and inserting (10) proves

$$
\boxed{
\|\chi_c\partial_z^j\mathscr R(z)Wb\|
\le Cn\eta^{-j}I_j(a),
\qquad
a=\frac{\eta R}{h},
\quad
I_j(a)=\int_0^\infty\frac{v^je^{-v}}{a+v}\,dv.
}
\tag{12}
$$

The convention is $\partial_z^j\mathscr R=j!\mathscr R^{j+1}$; there is no missing factorial in (12). The two moments needed here satisfy

$$
\begin{aligned}
I_0(a)&=e^aE_1(a)
\le\min\left\{\log(1+a^{-1}),a^{-1}\right\},\\
I_1(a)&=1-aI_0(a)
\le\min\{1,a^{-1}\}.
\end{aligned}
\tag{13}
$$

For the logarithmic bound, $I_0(a)=\int_0^\infty e^{-as}(1+s)^{-1}ds$ and the weight $e^{-as}$ has height at most one and total mass $1/a$; moving its mass to $[0,1/a]$ increases its integral against this decreasing function. For $j\ge1$, $I_j=(j-1)!-aI_{j-1}$ and $I_j\le\min\{(j-1)!,j!/a\}$. In particular the first derivative has no logarithmic factor.

No finite reconstruction is substituted for $Wb$. The bound uses the already proved exact future comparison for that same birth. It keeps the terminal contribution, rather than treating a small uncontrolled source as captured.

If the future output is known to avoid the core only after a lag $L\ge0$, the earlier interval remains explicit. Put $b_*=\eta L/h$. Isometry on $0\le s<L$ and (10) afterward give

$$
\begin{aligned}
\|\chi_c\mathscr R(z)Wb\|
&\le Cn\left\{\eta^{-1}(1-e^{-b_*})
+e^{-b_*}I_0(a+b_*)\right\},\\
\|\chi_c\partial_z\mathscr R(z)Wb\|
&\le Cn\left\{\eta^{-2}[1-(1+b_*)e^{-b_*}]
+\eta^{-1}e^{-b_*}[1-aI_0(a+b_*)]\right\}.
\end{aligned}
\tag{14}
$$

The original $a$ occurs in the last bracket. If $\eta L\ll h$, the early costs are $CnL/h$ and $CnL^2/(2h^2)$. Choosing a later cutoff cannot eliminate those costs.

## Completed source estimate

Let $d_t$ be the distance from the compact support of $q(t)$ to the core cutoff. At a time satisfying (9), combine the global instance of (6), (12), and the exact subtraction in (1). For $j=0,1$,

$$
\boxed{
\begin{aligned}
\|\chi_c\partial_z^j\mathscr R(z)\mathcal F^\sharp(t)\|
\le C_j\min\biggl\{&h^6\eta^{-j-1}R_t^{-3},\\
&h^5R_t^{-2}\eta^{-j-1}
e^{-c_j\eta d_t/(h\sqrt{1+\sup I})}
+h^5R_t^{-2}\eta^{-j}I_j(\eta R_t/h)
\biggr\}.
\end{aligned}
}
\tag{15}
$$

The first bound uses the full correlated $\mathcal F^\sharp$ and the self-adjoint resolvent estimate. The second resolves its compact physical part and its exact terminal channel part. Keeping the minimum prevents separation of $q$ and $Wb_4$ from losing the accepted extra factor $h/R_t$. At an earlier time one retains the first bound, or substitutes the full lag formula (14) into the second one. An enlarged stationary core can contain an early reconstructed source; (15) is not applied to it with a fictitious positive separation distance.

For $\eta R_t/h\gg1$, the terminal term has the same leading scale as the first bound. For $\eta R_t/h\ll1$, its zeroth moment is logarithmic and its first moment has one fewer inverse height, but the compact-source exponential is then weak unless its actual distance supplies more separation. These are quantitative alternatives, not an additional height gain for the whole source by themselves.

## Time integral and height

Choose a time $T$ after which the future output condition (9) holds, and put $R_*=1+T$. If necessary increase $T$ so that $d_t\ge cR_t$ for $t\ge T$; the required core radius is included in this choice. Define

$$
x=\frac{h}{\eta R_*},
\qquad
\Phi(x)=\frac{(1+x)\log(1+x)-x}{x},
\qquad
0\le\Phi(x)\le\min\{x/2,\log(1+x)\}.
\tag{16}
$$

Integrating (15), or its two summands separately, gives

$$
\begin{aligned}
\int_T^\infty\|\chi_c\mathscr R(z)\mathcal F^\sharp(t)\|\,dt
\le C\min\biggl\{&\frac{h^6}{\eta R_*^2},\\
&\frac{h^5}{\eta R_*}e^{-c\eta R_*/(h\sqrt{1+\sup I})}
+\frac{h^5}{R_*}\Phi(x)\biggr\},\\
\int_T^\infty\|\chi_c\partial_z\mathscr R(z)\mathcal F^\sharp(t)\|\,dt
\le C\min\biggl\{&\frac{h^6}{\eta^2R_*^2},\\
&\frac{h^5}{\eta^2R_*}e^{-c\eta R_*/(h\sqrt{1+\sup I})}
+\frac{h^5}{\eta R_*}\min\{1,x/2\}\biggr\}.
\end{aligned}
\tag{17}
$$

For example, the first terminal integral is bounded by
$h^5\int_{R_*}^\infty R^{-2}\log(1+h/(\eta R))\,dR
=(h^5/R_*)\Phi(x)$.
The second uses $I_1\le\min(1,h/(\eta R))$. Constants absorb harmless factors from $R_t$ and the physical speed.

The early interval remains

$$
\int_0^T
\|\chi_c\partial_z^j\mathscr R(z)\mathcal F^\sharp(t)\|\,dt
\le C_jh^6\eta^{-j-1}\int_0^T R_t^{-3}\,dt,
\qquad j=0,1.
\tag{18}
$$

Consequently the **same** complete source satisfies, without deleting any interval,

$$
\boxed{
\int_0^\infty\|\chi_c\mathscr R(z)\mathcal F^\sharp(t)\|\,dt
\le Ch^6\eta^{-1},
\qquad
\int_0^\infty\|\chi_c\partial_z\mathscr R(z)\mathcal F^\sharp(t)\|\,dt
\le Ch^6\eta^{-2}.
}
\tag{19}
$$

At $\eta\ge h$ these grades are $O(h^5)$ and $O(h^4)$. At $\eta\ge h^a$ they are $O(h^{6-a})$ and $O(h^{6-2a})$. The exponential estimate additionally suppresses the compact late forcing to any prescribed power once the actual distance meets the condition after (6). No new finite exterior order has been inserted to compensate for a smaller height. Neither (17) nor late escape removes the early contribution (18).

## Exact endpoint accounting

The time decomposition can be checked without an inequality. For $0\le\ell<S$, put $w(t)=e^{iz(t-\ell)/h}$. The exact equation for $q$ and $(ih\partial_t-K)u_4=b_4$ give

$$
\begin{aligned}
\int_\ell^S w\,\chi_c\mathscr R(z)q\,dt
&=\int_\ell^S w\,\chi_c v_{\rm loc}\,dt
-ih\,[w\,\chi_c\mathscr R(z)v_{\rm loc}]_\ell^S,\\
\int_\ell^S w\,\chi_c W(K-z)^{-1}b_4\,dt
&=ih\,[w\,\chi_c W(K-z)^{-1}u_4]_\ell^S
-\int_\ell^S w\,\chi_c Wu_4\,dt.
\end{aligned}
\tag{20}
$$

Subtracting and using exact intertwining proves

$$
\boxed{
\int_\ell^S w\,\chi_c\mathscr R(z)\mathcal F^\sharp\,dt
=\int_\ell^S w\,\chi_c v^\sharp\,dt
-ih\,[w\,\chi_c\mathscr R(z)v^\sharp]_\ell^S.
}
\tag{21}
$$

The upper endpoint vanishes as $S\to\infty$ at positive height because $v^\sharp$ is bounded. At $\ell=0$, $u_4(0)=0$, so the lower endpoint is exactly
$+ih\,\chi_c\mathscr R(z)J_0(0)f_h$.
If the interval is split at an escape time, its two intermediate endpoints cancel only after both intervals are retained. This identity preserves the initial preparation, all four histories, and the original $a_{\rm out}$.

## Centered terminal input graph

One part of the original real-energy graph can also be sharpened without a new physical wave-operator estimate. Write $u_3(t)=e^{-itK/h}a_3(t)$. The captured retained-source result in [binary on-shell tail derivative](binary-on-shell-tail-derivative.md) gives

$$
\|a_3(t)\|+\|T_Ka_3(t)\|\le Ch^3,
\qquad
\|[T_K,r_3(t)]\|\le Ch^3R_t^{-2}
\tag{22}
$$

on the original bounded input $T_K$ graph. Since $(T_K-t)e^{-itK/h}=e^{-itK/h}T_K$ on the strict-open plateaux,

$$
(T_K-t)b_4(t)
=r_3(t)e^{-itK/h}T_Ka_3(t)
+[T_K,r_3(t)]e^{-itK/h}a_3(t).
\tag{23}
$$

This identity has the same finite captured-source representation. Indeed $T_Ka_3$ is the finite ordered history with initial $T_Kf_h$ plus histories with one commutator insertion. The differentiated original position and momentum prefilters remain in finitely enlarged versions of the same fixed margins. The captured commutator maps retain their left cutoffs; differentiating them only enlarges the finite list of seed factors. Thus their seed norms have the displayed operator grades, and

$$
\boxed{
\mathfrak n_t((T_K-t)b_4(t))\le Ch^5R_t^{-2}.
}
\tag{24}
$$

Applying the existing birth-time Cook comparison to this differentiated source gives the actual inequality

$$
\boxed{
\|(W_h^*F_4(t)-I)(T_K-t)b_4(t)\|
\le Ch^6R_t^{-3}.
}
\tag{25}
$$

This improves the earlier estimate that spent an unnecessary factor $R_t$ on the centered input. The other term in the exact terminal graph identity, $[T_K,W_h^*F_4(t)]b_4(t)$, has not been bounded by (25). Positive-height estimates (15)--(19) are not silently substituted for its real-energy boundary value.

## Scope

The quantitative result is (15), with the actual time and height costs (17)--(19), the complete endpoint identity (21), and the centered-source improvement (24)--(25). The physical finite-wave estimate includes all closed and complementary channels. The terminal estimate uses the exact wave operator only through its already established future comparison on the same captured births.

The work gives no real-axis derivative bound, no removal of the original early forcing, and no nonzero prescribed-energy incoming coefficient. It preserves the original preparation and outgoing coefficient. Any additional finite reconstruction order, global normalization estimate, or passage from these positive-height estimates to a boundary value remains a separate step.
