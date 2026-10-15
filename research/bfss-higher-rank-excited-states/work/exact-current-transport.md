# Exact current transport

Date: 2026-10-16. Batch: 053. Status: an exact unitary continuation of the same compact-source identity, with no accumulated stationary residual and no terminal-current norm loss. A fixed finite Weyl-commutator estimate identifies the continued current with an actual moving physical phase-space detector up to $O(h^{31/32})$ for a specified logarithmic time. This is enough for the existing source-response and complete-frame background bounds at every fixed height $\eta=h^\beta$, $0<\beta<3/4$. The deduction awaits independent review. The unit [ENTRY](../ENTRY.md) was read in full.

The source and initial current are those of [target-height compact core response](target-height-compact-core-response.md). The finite-time quantum construction in [finite-time quantum return](finite-time-quantum-return.md) supplies the same interface at any of its fixed returning sections. The full classical derivative estimate below uses the ambient energy method of [full transverse logarithmic propagation](full-transverse-logarithmic-propagation.md). The stronger local core-access bound is proved in [parabolic core access time](parabolic-core-access-time.md).

## Exact continuation identity

Write the actual original-energy identity as

$$
\begin{gathered}
\varepsilon=h^{1/3},\qquad
A_h=T_h-x=\varepsilon^{-4}(P_h-1)-x,\\
A_hU_h=G_h+J_h+e_h,\qquad
\|U_h\|\le C,\quad \|G_h\|\asymp1,\\
\|J_h\|\le C\varepsilon^{-1/2},\qquad
\|e_h\|\le Ch^{3/8}.
\end{gathered}
\tag{1}
$$

Here $G_h$ is exactly the previously constructed height-independent compact core source, including its complete finite fiber and bounded centered graph. In particular it is not an outer-detector forcing. Define the exact physical unitary group

$$
V_h(t)=e^{-it\varepsilon A_h}
=\exp\!\left[-\frac{it}{h}(P_h-1-\varepsilon^4x)\right].
\tag{2}
$$

For any $T\ge0$, set

$$
W_{T,h}=-i\varepsilon\int_0^T V_h(t)J_h\,dt,
\qquad U_{T,h}=U_h+W_{T,h},\qquad
J_{T,h}=V_h(T)J_h.
\tag{3}
$$

The spectral multiplier defining $W_{T,h}$ is

$$
f_T(\lambda)=\frac{e^{-i\varepsilon T\lambda}-1}{\lambda},
\qquad f_T(0)=-i\varepsilon T.
\tag{4}
$$

It satisfies $|f_T|\le\varepsilon T$ and $|\lambda f_T(\lambda)|\le2$. Thus $W_{T,h}\in D(A_h)$ even if only $J_h\in L^2$ is assumed. The exact identity is

$$
\boxed{A_hU_{T,h}=G_h+J_{T,h}+e_h.}
\tag{5}
$$

In particular,

$$
\|J_{T,h}\|=\|J_h\|\le C\varepsilon^{-1/2},\qquad
\|W_{T,h}\|\le C\sqrt\varepsilon\,T.
\tag{6}
$$

There is no new physical bulk error in (5). Neither the factor $\varepsilon^{-4}$ nor the number of intervening coordinate turns creates a remainder. The original compact source and its graph bound remain unchanged. All exact commuting physical symmetry projectors commute with (2), so the original ordinary representation, Clifford module, and discrete selection are preserved.

The terminal vector $J_{T,h}$ is an exactly transported current pulse. Its initial support has a finite flow-time collar, and its propagated support is the image of that collar. It need not be the literal commutator of a newly constructed stationary Poisson wave with a scalar endpoint cutoff. Equation (5), which is the identity used by the signed response argument, is exact regardless of that distinction.

For $T=O(\log(1/h))$, (6) gives $\|W_{T,h}\|=o(1)$ and $\|U_{T,h}\|\le C$. Hence the original source sign remains:

$$
\operatorname{Im}\langle U_{T,h},G_h\rangle
=\operatorname{Im}\langle U_h,G_h\rangle+o(1).
\tag{7}
$$

The algebraic estimates (5)--(7) hold whenever $T=o(h^{-1/6})$. The geometric localization proved next uses a smaller, explicit logarithmic interval.

## Finite classical derivative budget

Use the ambient physical coordinates before taking the bounded symmetry projectors. There are $n=72$ bosonic configuration coordinates and

$$
P_h=p^w(X,hD_X)+hF(X),\qquad
p(X,\Xi)=\tfrac12|\Xi|^2+V_4(X),
\tag{8}
$$

where $V_4$ is the scalar quartic BFSS potential and $F$ is the complete Hermitian linear Yukawa matrix. Let $E_*$ bound the scalar energies on a fixed compact neighborhood of the initial current collar and its symmetry orbit. Energy conservation gives

$$
|\Xi(t)|\le C_{E_*},\qquad |X(t)|\le C(1+|t|).
\tag{9}
$$

The exact Hessian has the form $L_X^*L_X+B_X$, where $L_X$ is the linearized commutator map. In the normalization of (8), the ambient energy estimate gives

$$
\|B_X\|\le4\sqrt{E_*},\qquad
\|\dot L_X\|\le4\sqrt{E_*}.
\tag{10}
$$

For a variational solution $Y$, the positive quantity

$$
\mathcal Q_Y=|\dot Y|^2+|L_XY|^2+|Y|^2
\tag{11}
$$

obeys $|\dot{\mathcal Q}_Y|\le(1+8\sqrt{E_*})\mathcal Q_Y$. Put

$$
\kappa=\frac{1+8\sqrt{E_*}}2.
\tag{12}
$$

The resulting propagator estimate is

$$
\|D\phi_{t-s}(\phi_s z)\|
\le C(1+|s|)e^{\kappa|t-s|}
\tag{13}
$$

on a trajectory started in the fixed initial neighborhood. The same statement for the reversed trajectory on $[0,T]$ has prefactor $C(1+T)$. No diagonalization of a possibly indefinite Hessian is used.

Only finitely many higher derivatives will be needed. The Hamilton vector field of (8) has $D^2H_p=O(1+T)$, bounded $D^3H_p$, and vanishing derivatives of order at least four along $[0,T]$. Variation of constants therefore gives, for $1\le m\le149$,

$$
\|D^m\phi_{\pm t}\|
\le C_m(1+T)^{3m-2}e^{m\kappa t},
\qquad 0\le t\le T,
\tag{14}
$$

on the corresponding initial or final image neighborhoods. One explicit induction is as follows. The $m$th variational equation has quadratic forcing $D^2H_p[Y_a,Y_b]$, $a+b=m$, and cubic forcing $D^3H_p[Y_a,Y_b,Y_c]$, $a+b+c=m$. If $Y_j$ has polynomial exponent $3j-2$, the quadratic term followed by (13) has exponent at most $2+(3a-2)+(3b-2)=3m-2$. The cubic term has exponent at most $1+(3a-2)+(3b-2)+(3c-2)=3m-5$. Integrating $e^{\kappa(t-s)}e^{m\kappa s}$ costs a fixed factor for $m\ge2$. This proves the stated fixed derivative budget in both time directions.

## Actual moving detector

Let $\mathcal C_0$ be the compact central phase family supporting the initial current collar, including its compact symmetry orbit and a fixed longitudinal buffer. Choose a real scalar cutoff $a_{0,h}$ equal to one on its $h^\alpha$ tube and supported on its $2h^\alpha$ tube, where

$$
\alpha=\frac1{64}.
\tag{15}
$$

Use fixed longitudinal and energy cutoffs inside the chosen initial neighborhood. Average over the compact physical symmetry group and the required finite symmetry when needed. The resulting Weyl operator preserves the selected sector. Its transverse derivatives satisfy $|\partial^m a_{0,h}|\le C_mh^{-m\alpha}$.

The initial current has normal widths at most $h^{1/3}$ and fixed higher moment bounds from its actual finite construction. Thus this wider cutoff captures it to the required finite precision. For example, twelve normal moments give

$$
\|(I-a_{0,h}^w)J_h\|=O(h^3).
\tag{16}
$$

Indeed the moment loss from the shrinking cutoff is at most $h^{12(1/3-1/64)}$, before the factor $\|J_h\|=O(h^{-1/6})$. Fixed canonical-chart and Weyl cutoff corrections can be taken to the same finite precision. The prepared packet has this finite moment budget; no preservation of its nonlinear Schwartz seminorms is assumed.

Define the exact transported detector and its scalar classical candidate by

$$
\mathcal D_{T,h}=V_h(T)a_{0,h}^wV_h(-T),\qquad
B_{T,h}=a_{T,h}^w,\qquad
a_{T,h}=a_{0,h}\circ\phi_{-T}.
\tag{17}
$$

The first is uniformly bounded by unitarity. The second is an actual physical phase-space probe around $\phi_T(\mathcal C_0)$. Fix

$$
0\le T\le c_*\log(1/h),\qquad
c_* =\frac1{192\kappa},\qquad
\delta=\alpha+\kappa c_* =\frac1{48}.
\tag{18}
$$

Equation (14) and the chain rule imply, for $m\le149$,

$$
|\partial^m a_{t,h}|
\le C_m(1+T)^{3m}h^{-m\delta}.
\tag{19}
$$

Its support lies within

$$
C(1+T)h^\alpha e^{\kappa T}
\le C(1+T)h^{1/96}
\tag{20}
$$

of the flowed central family. This support estimate uses forward flow derivatives; the derivative estimate (19) uses the inverse flow. Confusing these two exponents would lose the shrinking tube.

## One finite commutator estimate

For scalar $a$, the Weyl commutator with (8) terminates exactly. Its classical transport part is $\{p,a\}$. The only additional terms have the forms

$$
h\{F,a\},\qquad h^2\mathcal M_3(p,a),
\tag{21}
$$

up to fixed factors and signs, where $\mathcal M_3$ is the third Moyal bidifferential expression. There is no leading matrix commutator because $a$ is scalar, no higher Yukawa term because $F$ is linear, and no fifth Moyal term because $p$ is quartic. Thus the full Clifford matrix is present in (21), with no scalar replacement of its dynamics.

For completeness, a rescaled Calderón--Vaillancourt bound in dimension $n=72$ is

$$
\|r^w(X,hD)\|
\le C\sum_{|\gamma|\le146}
h^{|\gamma|/2}\|\partial^\gamma r\|_\infty.
\tag{22}
$$

It follows by dilating both symbol variables by $\sqrt h$ and applying the usual finite-derivative $h=1$ estimate. The standard Weyl composition and boundedness formulas are given in [Evans--Zworski, Lectures on Semiclassical Analysis, Section 4](https://math.mit.edu/~vwg/semiclassicalEvansZworski.pdf). Here the use of polynomial symbols makes (21) an exact finite calculation.

Combine (19), (21), and (22). Derivatives falling on $\partial^3p$ cost at most $C(1+T)$, while derivatives of $F$ in (21) are constant. Since $\delta<1/2$, each extra derivative in (22) contributes a nonnegative power $h^{1/2-\delta}$. Unitary Duhamel integration then gives the explicit bound

$$
\|\mathcal D_{T,h}-B_{T,h}\|
\le C(1+T)^{450}
\left(h^{1-\delta}+h^{2-3\delta}\right).
\tag{23}
$$

The deliberately loose power 450 covers the time integration and all derivatives through order 149: $1+3\cdot149=448$ before integration. No number of coordinate charts or caustics appears. For (18), absorb the fixed logarithmic factor into $h^{-1/96}$. Consequently

$$
\boxed{\|\mathcal D_{T,h}-B_{T,h}\|=O(h^{31/32}),
\qquad \|B_{T,h}\|\le C.}
\tag{24}
$$

The constants and the small-$h$ threshold may be large. The estimate asserts an explicit asymptotic time interval, not a useful numerical Ehrenfest threshold. Its proof uses exactly one scalar transport and the fixed derivative budget above; it does not invoke an unspecified arbitrary-order parametrix.

## Same-source response

Apply the same correlated resolvent inequality to (5). Equations (1), (6), and (7) give

$$
\operatorname{Im}\langle J_{T,h},R_h(x+i\eta)G_h\rangle
\le-b+
\frac{(\eta\|U_{T,h}\|+\|e_h\|)^2}{4\eta},
\tag{25}
$$

with $b>0$ independent of $h$ and $T$ in (18). At every fixed $\eta=h^\beta$, $0<\beta<3/4$, the last term tends to zero. Equation (16) transports exactly, so the terminal current is captured by $\mathcal D_{T,h}$ with the same $O(h^3)$ error. Its pairing with the resolvent costs at most $O(h^{3-\beta})$. Using (6) gives

$$
\|\mathcal D_{T,h}R_h(x+ih^\beta)g_h\|
\ge c_\beta h^{1/6},\qquad g_h=G_h/\|G_h\|.
\tag{26}
$$

Replacing the exact detector by the actual scalar probe in (17) costs at most $Ch^{31/32-\beta}$ by (24) and $\|R_h(x+ih^\beta)\|\le h^{-\beta}$. Since

$$
\frac{31}{32}>\frac34+\frac16=\frac{11}{12},
\tag{27}
$$

this is $o(h^{1/6})$ throughout the same height range. Hence

$$
\boxed{\|B_{T,h}R_h(x+ih^\beta)g_h\|
\ge c_\beta h^{1/6}.}
\tag{28}
$$

In particular the target height $\eta=h^{2/3}$ has exactly the same $h^{1/6}$ lower bound as the fixed detector. The propagated current norm has no time-dependent loss.

## Core separation and full frame

The central clock in [parabolic core access time](parabolic-core-access-time.md) gives normal phase distance at least $c(1+T)^{-2}$ from the breathing family whenever a departed central trajectory reenters its fixed local chart. Equation (20) is much smaller than this gap on (18). The initial fixed flow-time collar only changes the origin of $T$ by a bounded amount. Thus the moving detector is separated from the shrinking core occupied by the unchanged compact source and complete finite frame.

There is also a chart-free separation budget. The full color phase matrix of the central family has five nonzero singular values. The companion gives its distance from every phase matrix of rank at most three as $ce^{-aT}$, where $a=(1+\sqrt{2E_*})/2\le\kappa$. On (18) this is at least $ch^{1/192}$, still larger than the tube width $C(1+T)h^{1/96}$. This estimate can be used for other specified target families with that phase-rank bound; it is not an assertion about an unspecified breakup state with unrestricted momentum.

The existing finite source and frame moment estimates and pseudolocal cutoff budget consequently give, at the precision needed here,

$$
\|B_{T,h}\mathcal J_h\|=O(h^{31/32}).
\tag{29}
$$

The same conclusion for the exactly transported detector follows from (24). The scalar probe has actual phase support outside the core; the error in (29) is a finite quantum cutoff error, not a statement that a phase-space cutoff is a sharp spatial projection.

The exact complete-frame Schur identity can now be applied directly with $B_{T,h}$. It gives

$$
\|B_{T,h}(B_h-x-ih^\beta)^{-1}\mathbf F_h\|
\ge h^\beta\|B_{T,h}R_h(x+ih^\beta)\mathcal J_h\|
-\|B_{T,h}\mathcal J_h\|.
\tag{30}
$$

The same normalized source is an actual column of $\mathcal J_h$. Equations (27)--(30) therefore imply

$$
\boxed{\|B_{T,h}(B_h-x-ih^\beta)^{-1}\mathbf F_h\|
\ge c_\beta h^{\beta+1/6}.}
\tag{31}
$$

At the target height this is $c h^{5/6}$. The single factor of $\eta$ in the complete-frame background estimate is retained.

## Coherent history and scope

The evolution in (2) is the actual full physical propagator. It therefore keeps the complete classical action, Maslov lift, 32-mode metaplectic trace, full path-ordered Clifford transport, and every coherent overlap of the propagated current. No return event resets those factors. The leading finite-time expression for these factors is the one in [full transverse central return](full-transverse-central-return.md); the exact identity (5) does not replace the evolution by that leading expression or accumulate its approximation errors.

The detector (17) follows the elapsed-time image of a finite current collar. It can pass through several turns and central crossings. This does not prove that a prescribed $h$-dependent crossing section has a uniformly regular hitting map. Such a section requires its own transversality and multiplicity estimate. Nor does it turn the exact transported current pulse into a prescribed incoming breathing coefficient.

In fact the central clock requires at least $c h^{-1/3}$ semiclassical time to reach the genuine incoming quartic port, and at least $c h^{-7/24}$ to reach its enlarged entry radial phase tube. Both exceed (18). The growing continuation proved here thus extends the same compact source's forced response to a moving logarithmic-time detector while remaining separated from the shrinking incoming port. It supplies neither a radiation coefficient nor a real-axis spectral width, and does not decide whether a normalizable excited BFSS eigenstate exists.
