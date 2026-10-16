# A local angular gap and a strong vacuum source

## Result

There are two new operator estimates for the original observed packet. Let $L_0=P_0LP_0$, $\mathsf A_0=L_0/h$, and let $\theta$ be an inner observation whose enclosing cutoff is identically one on a neighborhood of its support. For the actual vacuum representative $\psi$ and its actual radial derivative $v_0=\mathscr D\psi/\sqrt h$,

$$
\boxed{
\theta\mathsf A_0\psi=o_{L^2}(1),
\qquad
\theta(\mathsf A_0-6\nu_d)v_0=o_{L^2}(1).
}
\tag{1}
$$

These are local strong source equations. The corresponding angular operator also has a strong local second-moment bound. With $\mathcal F_0=q^0+\omega+h/2$, $\omega=x\nu$, and $r_h=(\mathscr D+\mathcal F_0)\psi$,

$$
\boxed{
\theta J_h\psi=-\theta\mathcal F_0r_h+o_{L^2}(h),
\qquad
\|\theta J_h\psi\|=O(h).
}
\tag{2}
$$

The term $\mathcal F_0r_h$ is retained. It has not been shown to be $o(h)$. Equation (2) does not assert a bound for $J_h(\theta\psi)$ or a global angular spectral second moment.

Independently, the exact positive angular form gives a uniform physical form gap on the subcritical region. Put $c_h=9/2-h$. There are constants $c,C>0$, depending only on the fixed balanced patch, such that every compact physical vacuum section $z$ supported in $\omega\le c_h-\delta$ obeys

$$
\boxed{
q_L[z]\ge c\delta^2\|z\|^2
\quad\text{if}\quad
0<\delta\le1,\qquad h\le c\delta^2.
}
\tag{3}
$$

This is an operator form theorem for all such sections. It is distinct from the parallel Gauss/Casimir exclusion, which applies to the actual packet and removes a fixed strip above the centrifugal threshold on a fixed balanced cap. Neither result establishes disappearance of the surviving compressed commutator. The sixty-eighth-batch derivations below are pending independent review.

## Actual interface and localization

Use the notation of the accepted [vacuum angular coercivity theorem](core-vacuum-commutator-coercivity.md):

$$
\begin{gathered}
d=N^2-1,\quad h=d^{-1},\quad D_N=9d,\quad
\mathsf A=L/h,\quad S_\alpha=Q_\alpha/\sqrt h,\\
\nu=\sqrt{2U},\quad \nu_d=\nu/x,\quad
\eta=\nu/x^2,\quad \omega=\eta x^3=x\nu,\\
B=\Phi+2U,\quad B^0=P_0BP_0,\quad
q^0=\frac{P_0(\Phi/x)P_0}{\eta},\quad
\mathcal F=P_0(B/\nu_d)P_0=q^0+\omega,\\
\mathscr D=h(y\cdot\nabla+D_N/2),\quad
\mathcal F_0=\mathcal F+h/2,\quad
\mathcal T=\mathscr D+\mathcal F_0.
\end{gathered}
\tag{4}
$$

The balanced patch has fixed positive lower bounds for $x$, $\nu$ and the canonical CAR matrix $H=I+iM$, and fixed upper bounds for the corresponding coefficients. The full physical Gauss constraint and unselected Fock factor are retained. The original global realization or native full Dirichlet realization remains in force.

Choose an enclosing compact scalar cutoff $\chi$ and an inner scalar observation $\theta$, with $\chi=1$ on an open neighborhood of $\operatorname{supp}\theta$. A fixed smooth gap mask is also one there, and all expressions are supported inside its good-gap enlargement. Put

$$
\begin{gathered}
u\in\operatorname{Ran}\mathbf1_{[0,\varepsilon]}(L),\quad
\|u\|=1,\quad \varepsilon\le C_0h^{5/3},\\
t=\chi u,\quad \psi=P_0t,\quad
v=\mathscr Dt/\sqrt h,\quad v_0=P_0v=\mathscr D\psi/\sqrt h.
\end{gathered}
\tag{5}
$$

The fixed-mask extensions make all these native form expressions meaningful. The accepted actual estimates are

$$
\begin{gathered}
\|t-\psi\|_{\mathcal H_{\mathsf A}}=o(1),\quad
q_{\mathsf A}[t]+q_{\mathsf A}[\psi]=o(1),\quad
\|v\|_{\mathcal H_{\mathsf A}}+\|v_0\|_{\mathcal H_{\mathsf A}}\le C,\\
\|v-v_0\|_{\mathcal H_{\mathsf A}}=o(1),\quad
r_h=\mathcal T\psi=o_{L^2}(\sqrt h),\\
\mathcal T v_0=-3\sqrt h\,\omega\psi+o_{L^2}(\sqrt h),\quad
[\mathsf A,P_0]:\mathcal H_{\mathsf A}\longrightarrow L^2
\ \text{uniformly on the enlargement}.
\end{gathered}
\tag{6}
$$

The last commutator is the local estimate with its fixed gap extension. It follows from the complete Hessian bounds for the canonical coefficients and the finite CAR product for $P_0$. No further Hessian bound on $\chi$ or $\theta$ is imposed in deriving (1)--(2).

Write $\widehat z=x^{D_N/2}z$ and $r=\log x$. The accepted exact positive form is

$$
q_L[z]
=\|x^{-1}(h\partial_r+q^0+\eta e^{3r}+h/2)\widehat z\|^2
+\int e^{-2r}j_h[\widehat z(r,\cdot)]\,dr,
\tag{7}
$$

$$
\begin{gathered}
J_h=h^2P_0(-\Delta_S)P_0+c_h^2P_0-(q^0+3h/2)^2\ge0,\\
j_h[\xi]
=\frac1{16}\sum_\alpha\|xQ_\alpha^0\xi\|^2
+\frac1{64}\sum_\alpha
\langle x\mathcal C_{\cdot\alpha}\xi,
H^{-1}x\mathcal C_{\cdot\alpha}\xi\rangle
+\frac{h^2}{16}\sum_\alpha\|\Xi_\alpha\xi\|^2.
\end{gathered}
\tag{8}
$$

Here $\mathcal C=\mathcal A^0-iM\sigma$ is the completed purely angular one-occupation operator, $\sigma=-2ix^{-1}\mathcal T$, and $\Xi$ is the bounded higher-occupation remainder. In particular the full $H^{-1}$ weight and its resolved cross terms are part of (8). The angular derivative in $P_0(-\Delta_S)P_0$ differentiates the complete moving vacuum section.

## Strong inner source equation

On a smooth interior core the block identity

$$
P_0\mathsf A(1-P_0)=-P_0[\mathsf A,P_0](1-P_0)
\tag{9}
$$

is exact. Since $\chi=1$ near $\operatorname{supp}\theta$, its derivative terms do not meet $\theta$. Consequently

$$
\begin{aligned}
\theta\mathsf A_0\psi
&=\theta P_0\mathsf Au
+\theta P_0[\mathsf A,P_0](1-P_0)t,\\
\|\theta P_0\mathsf Au\|&\le C\varepsilon/h=O(h^{2/3}),\qquad
\|\theta P_0[\mathsf A,P_0](1-P_0)t\|=o(1).
\end{aligned}
\tag{10}
$$

The second bound uses (6). At each fixed rank, interior regularity for the original spectral vector and the local first-order commutator identify the right side as an $L^2$ distribution. Approximation by the interior core then gives the first equation in (1). This argument does not assert that $\mathsf A_0(g\psi)$ is small for an arbitrary observation cutoff $g$.

The uncompressed radial source is stronger in the interior than its globally localized dual formulation. Before localization the accepted dilation identity is

$$
\left(\mathsf A-W\right)\frac{\mathscr Du}{\sqrt h}
=-W\frac{(\mathscr D+B/\nu_d)u}{\sqrt h}
+\frac{\mathscr DLu}{h\sqrt h}
+\frac{2Lu}{\sqrt h},\qquad W=6\nu_d.
\tag{11}
$$

Every term on its right is locally $o(1)$ in $L^2$. The first is the actual negative-constraint equation; the two spectral terms are controlled by the original mass window and the accepted local dilation bound. These are the local estimates underlying the weak frequency equation in the [radial-leakage theorem](core-negative-radial-leakage.md).

On $\operatorname{supp}\theta$, $v=\mathscr Du/\sqrt h$. Since $W$ is scalar and $P_0$ is angular, (9) gives

$$
\theta(\mathsf A_0-W)v_0
=\theta P_0(\mathsf A-W)v
+\theta P_0[\mathsf A,P_0](1-P_0)v
=o_{L^2}(1).
\tag{12}
$$

The last term is small by the native form convergence of $v-v_0$ in (6). This proves the second equation in (1). Both strong source statements concern the same actual vector on the inner region; no radial model has replaced it.

## A Ward bound on the radial multiplier

There is a uniform estimate on every compact physical form vector $z$ in the fixed enlargement:

$$
\boxed{
\|Bz\|\le C\bigl(q_L[z]^{1/2}+\sqrt h\|z\|\bigr).
}
\tag{13}
$$

Indeed, the full same-charge physical identity is $\{Q_\alpha,P_\alpha\}=2B$. The potential multiplier $P_\alpha$ is uniformly bounded on the native form space. Therefore

$$
\|Bz\|
\le\tfrac12\bigl(\|Q_\alpha P_\alpha z\|
+\|P_\alpha Q_\alpha z\|\bigr)
\le C\sqrt h\,\|z\|_{\mathcal H_{\mathsf A}}.
\tag{14}
$$

All domains in (14) are justified by the accepted native multiplier estimate; there is no assumption that a charge preserves the original spectral window. Since $\nu_d$ is bounded away from zero, projection gives, on any compact physical vacuum section,

$$
\boxed{
\|\mathcal Fz\|+\|\mathcal F_0z\|
\le C\bigl(q_L[z]^{1/2}+\sqrt h\|z\|\bigr).
}
\tag{15}
$$

The added $h/2$ is harmless. This uniform form estimate is stronger in scope than a bound only on the actual packet.

For use in (2), the actual multiplier image also has its accepted native form bound:

$$
\|\mathcal F_0\psi/\sqrt h\|_{\mathcal H_{\mathsf A}}\le C.
\tag{16}
$$

This does not follow by dividing $t-\psi=o_{\mathcal H_{\mathsf A}}(1)$ by $\sqrt h$. To justify the transfer, use the actual bound for $(B/\nu_d)t/\sqrt h$ and the off-vacuum block
$\mathcal R=(1-P_0)\Phi P_0/h$ from the [vacuum equation](core-negative-vacuum-equation.md). Its already accepted bound
$\|\mathcal R^*\|_{\mathcal H_{\mathsf A}\to\mathcal H_{\mathsf A}}\le Ch^{-1/8}$ suffices, because

$$
\frac{\mathcal F\psi}{\sqrt h}
=P_0\frac{(B/\nu_d)t}{\sqrt h}
-\sqrt h\,\nu_d^{-1}\mathcal R^*(1-P_0)t.
\tag{17}
$$

The last term is $o(h^{3/8})$ in the native form norm. Thus no newer uniform force bound is needed for (16).

## A strong local angular moment

Since $q^0$ is angular and $\omega=\eta x^3$,
$[\mathscr D,\mathcal T]=3h\omega$.
Applying the actual differentiated trace equation in (6) gives

$$
\mathscr Dr_h
=\mathcal T\mathscr D\psi+3h\omega\psi
=\sqrt h\,\mathcal T v_0+3h\omega\psi
=o_{L^2}(h).
\tag{18}
$$

Equations (15)--(16), together with the native bound on $v_0$, also imply

$$
\|\mathcal F_0^2\psi\|\le Ch,\qquad
\|\mathcal F_0\mathscr D\psi\|\le Ch,
\qquad
\|\mathcal F_0r_h\|\le Ch.
\tag{19}
$$

For example, apply (15) to $\mathcal F_0\psi/\sqrt h$ and to $v_0$, both of which have bounded native form norm. The vector $r_h/\sqrt h$ is also native-form bounded, but its energy has not been shown to vanish.

The operator form of (7) in radial half-density coordinates is

$$
x^2L_0\psi
=(-\mathscr D+\mathcal F_0+2h)\mathcal T\psi+J_h\psi.
\tag{20}
$$

The $2h$ comes from commuting the radial adjoint through $x^{-2}$; $\mathscr D$ becomes $h\partial_r$ under the unitary transform. Equation (20) first holds on the compact interior core and then as a local distribution. Multiplying by $\theta$ and using (10), (18), (19) and $r_h=o(\sqrt h)$ yields

$$
\theta J_h\psi
=\theta x^2L_0\psi+\theta\mathscr Dr_h
-\theta(\mathcal F_0+2h)r_h
=-\theta\mathcal F_0r_h+o_{L^2}(h).
\tag{21}
$$

This proves (2), including the local $L^2$ interpretation of $J_h\psi$. The earlier estimate $\int j_h[\widehat\psi]dr=o(h)$ controlled one angular form moment. Equation (21) additionally controls the local norm of the angular operator image at scale $h$, while retaining its leading source.

The placement of the cutoff is essential: (21) estimates $\theta J_h\psi$. Passing $J_h$ through $\theta$ would introduce its own angular derivative terms. The statement therefore does not claim a global spectral second moment for $\theta\psi$.

## A uniform subcritical form gap

For a compact physical vacuum section $z$, let
$n=\|z\|$, $\ell=q_L[z]^{1/2}$ and
$\mathbf j[z]=\int j_h[\widehat z(r,\cdot)]dr$.
The fixed annulus and (7) imply $\mathbf j[z]\le C\ell^2$. The explicit angular form in (8) also gives

$$
c_h^2 n^2
\le \mathbf j[z]+\|(q^0+3h/2)z\|^2,
\qquad
c_h n\le C\ell+\|(q^0+3h/2)z\|.
\tag{22}
$$

The omitted term in the first inequality is the nonnegative full angular kinetic norm, not a connection remainder. Suppose $\operatorname{supp}z\subset\{\omega\le c_h-\delta\}$, where $0<\delta\le1$. On the fixed positive patch and for sufficiently small $h$,

$$
q^0+3h/2=\mathcal F-\omega+3h/2,
\qquad
\|(-\omega+3h/2)z\|\le(c_h-\delta)n.
$$

Combining this with (15) and (22) gives

$$
\delta n\le C\ell+C\sqrt h\,n.
\tag{23}
$$

If $h\le c\delta^2$ with $c$ sufficiently small, the last term can be absorbed. This proves (3). The constants are uniform in rank on the fixed patch. The proof applies to all compact physical vacuum sections there and retains the complete moving-frame gradient and all fermion modes.

There is a quantitative consequence for the actual packet. Choose a real scalar cutoff $\vartheta_\delta(\omega)$ equal to one for $\omega\le c_h-2\delta$ and zero for $\omega\ge c_h-\delta$, with derivative bounded by $C/\delta$. On the fixed annulus $|\nabla\omega|\le C$. The physical charge product rule therefore gives

$$
q_L[\vartheta_\delta\psi]
\le Cq_L[\psi]+Ch^2\delta^{-2}\|\psi\|^2.
\tag{24}
$$

Applying (3) to this scalar-localized vacuum vector yields

$$
\boxed{
\|\vartheta_\delta\psi\|^2
\le C\delta^{-2}q_L[\psi]+Ch^2\delta^{-4}
=o(h/\delta^2)+Ch^2\delta^{-4}.
}
\tag{25}
$$

For fixed $\delta>0$ the mass is $o(h)$. More generally, for sufficiently large fixed $K$ and $\delta=K\sqrt h$,

$$
\limsup_{h\to0}\|\vartheta_{K\sqrt h}\psi\|^2\le CK^{-4}.
\tag{26}
$$

Thus the actual deficit below $c_h$ has a quantitative $\sqrt h$ scale. This strengthens the previously known qualitative centrifugal floor through a uniform form estimate; it does not provide a gap for the unrestricted angular low sector.

## Interface with the Gauss constraint

The parallel [vacuum zero-source theorem](core-vacuum-zero-source.md) supplies a stronger exclusion for the actual packet on a fixed balanced cap. Its potential variable is

$$
t_{\mathrm{pot}}=2Ux^2=\omega^2,
\qquad \tau=81/4.
\tag{27}
$$

On a cap with fixed $x\le\rho$ and the stated balanced one-particle bound, its physical Gauss/Casimir inequality rules out actual mass in
$t_{\mathrm{pot}}\le\tau+\delta_*$ for a fixed $\delta_*>0$ depending on that cap. The same argument localizes the actual raw response and its zero-occupation source there. This is an actual-state statement; it is not asserted as a uniform strict lower bound for $J_h$ on every vacuum section.

The scopes are compatible. Equation (3) is an independent form theorem on a subcritical support and gives the quantitative estimate (25). The parallel Gauss argument removes an additional strip above the threshold for the actual packet under its fixed cap assumptions. Equations (1)--(2) remain local strong equations on the surviving region. None of these statements extends the cap exclusion to a global shell or establishes fixed-$\mathsf A$ norm tightness of the surviving raw tuple.

## Remaining estimate

The actual response still satisfies

$$
k_\alpha=h^{-1}[Q_\alpha^0,B^0]\psi+o_{L^2}(1).
\tag{28}
$$

The new bounds give stronger actual source regularity and a genuine subcritical form gap. They do not prove that the term $\mathcal F_0r_h/h$ in (21) tends to zero. Controlling the energy of the norm-small trace residual still involves the full angular matrix commutator $[\mathcal F_0,[J_h,\mathcal F_0]]$. Its first-order transport part cannot be dropped, and its contribution has not been shown to be $o(h^2)$.

The accepted raw radial graph bounds and the parallel zero-occupation higher source remain available for further work, but no additional implication from them is claimed here. No radial profile has been substituted for the actual vector in an uncontrolled angular form norm. The full Gauss constraint, CAR weight, inactive Fock factor and original native domain remain in the estimates above. The original finite-mass point-spectrum question is unresolved.

## Provenance

The new derivations are the strong inner compressed equations (9)--(12), the use of the uniform Ward multiplier estimate (13)--(17), the strong local angular operator bound (18)--(21), and the uniform subcritical form gap with quantitative actual localization (22)--(26). The two existing helpers supplied the finite local source argument and the form-gap calculation, then froze. The new Gauss/Casimir interface was exchanged directly with the parallel diffuse lead and is proved in its separate note; it was not used to justify the independent form theorem (3). Accepted proofs were used as inputs without an independent audit. No external source, search snippet, download, numerical research calculation, other research unit, local or linked partner derivation, additional helper, old-note edit, index edit, git action or forum action was used.

## Forward interface

The sixty-ninth batch gives a positive weighted identity for the surviving angular source, a full-CAR Born estimate and an explicit complete current. The gauge-orbit square completion isolates the inverse-inertia Casimir double commutator, whose sign remains uncontrolled. See the [new derivation](core-vacuum-angular-transport.md).
