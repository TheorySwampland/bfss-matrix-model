# Exponential transfer in the invisible binary kernel

## Result

Every actual amplitude-invisible physical rank-two common zero mode has the strict subcritical exponential weight predicted by the first positive neutral fast level. Put

$$
\mathcal Z_{\rm inv}=\ker(A_2:\ker H_2\longrightarrow\mathbb C),
\qquad \gamma=2\sqrt2,
\qquad k=\sqrt{2\gamma}=2\cdot2^{1/4}.
\tag{1}
$$

If $r=|X|$ is the native physical radius in the trace-normalized color basis $t^a=\sigma^a/\sqrt2$, then

$$
\boxed{
\|e^{a r^{3/2}}\Omega\|
\le C_a\|\Omega\|,
\qquad
\Omega\in\mathcal Z_{\rm inv},
\quad 0<a<\frac{2k}{3}.
}
\tag{2}
$$

The norm contains the entire physical state, including its normal component and mass outside the binary tube. The bound is uniform over the invisible kernel at this fixed rank. No dimension-one assumption is made. Every fixed ordinary derivative and polynomial coordinate multiplier has the same bound at each strict subcritical rate, with its own constant.

The new input is an exact retained-row transfer estimate with bounded nondecreasing weights. It controls open-channel mass by normal mass without differentiating the latter or the weight. A physical radial multiplier that commutes exactly with the intrinsic Gaussian projection then closes the normal-gap and zero-mode IMS estimates. This upgrades [the logarithmic decay theorem](binary-invisible-logarithmic-decay.md) to (2); it does not prove amplitude injectivity.

For every actual invisible Dirichlet pole on the physical ball $r<R$, (2) gives

$$
\boxed{
\lambda_j(R)
\le C_\varepsilon
\exp\!\left[-\left(\frac{4k}{3}-\varepsilon\right)R^{3/2}\right],
\qquad 0<\varepsilon<\frac{4k}{3}.
}
\tag{3}
$$

Thus the determinant decay required by [sustained evanescent matching](binary-invisible-pole-flux.md) is compatible with an invisible zero mode. The relative flux and inverse-weighted residue remain unpaid.

## Actual column and commuting radius

Use the complete intrinsic rank-two chart and its positive half-density unitary. In color rows it has

$$
X=(z_1,z_2,C),
\qquad C\cdot z_A=0,
\qquad s=|C|,
\qquad r^2=s^2+|z_1|^2+|z_2|^2.
\tag{4}
$$

The transverse bundle, physical fermion action, residual Gauss condition and honest Weyl identification are retained. There is no global choice of a tangent frame on $S^8$.

Fix a small tube width $\delta>0$. Let $J=J_\delta$ be the normalized central Gaussian/sea column with a smooth invariant fast gate supported in $|z|\le\delta s$, equal to one on a smaller tube. Here $\delta s$ is the outer support radius, including the support of differentiated gate coefficients. Define, on sufficiently large $s$,

$$
J^*J=I,\qquad P=JJ^*,\qquad \mathsf Q=1-P,
\qquad a=J^*\Omega,
\qquad n=\mathsf Q\Omega.
\tag{5}
$$

The projection is extended by zero outside its physical tube. The Gaussian gate error is $O(e^{-c_\delta s^3})$, with its fixed derivatives. A fixed-width fast gate would instead leave an $e^{-cs}$ error and is unsuitable for the exponential weights below.

The accepted [rank-two reconstruction](binary-rank-two-collar-transfer.md) already gives every physical polynomial moment of $\Omega\in\mathcal Z_{\rm inv}$. The new column preserves every such moment because $r\asymp s$ on its support. Consequently both $a$ and $n$ have all polynomial moments. This observation permits the macroscopic gate without assuming that a previously extracted coefficient is unchanged at exponential precision. Exact Spin(9) singlet symmetry gives

$$
a(s\omega)=u(s)Y_*(\omega),
\qquad \|Y_*\|_{L^2(S^8)}=1.
\tag{6}
$$

View the physical coordinate $X$ as a real $3\times9$ matrix and let $\sigma(X)$ be its largest singular value. It is gauge and Spin(9) invariant and is $1$-Lipschitz in the native Frobenius metric. On $|z|<\delta s$, with $\delta<1$, the constraints in (4) imply $\sigma=s$ exactly. Introduce

$$
c_\delta=(1+\delta^2)^{-1/2},
\qquad
\rho_\delta(X)=\max\{\sigma(X),c_\delta r(X)\}.
\tag{7}
$$

This function is invariant, $1$-Lipschitz, satisfies $c_\delta r\le\rho_\delta\le r$, and equals $s$ on the entire support of $J$ and its differentiated columns. Thus every scalar bounded measurable function of this radius obeys the exact operator identities

$$
\boxed{
m(\rho_\delta)J=Jm(s),
\qquad [m(\rho_\delta),P]=0.
}
\tag{8}
$$

Both endpoints of the integral kernel of $P$ have the same value $s$ of $\rho_\delta$. This is why (8) is exact despite the nonlocality of $P$ in the fast variable. On the enlarged tube $|z|\le2\delta s$, one has $s\le\rho_\delta\le(1+O(\delta^2))s$.

## Exact retained row

Write $Q_\alpha$ for the original physical charges. The actual coefficient classes in [the one-derivative intrinsic construction](binary-low-test-regularity.md), equations (10)–(13), specialize at child rank one to

$$
\begin{aligned}
A_\alpha:=J^*Q_\alpha J
&=D_\alpha+O(s^{-3})(1+\nabla_C),\\
T_\alpha:=\mathsf Q Q_\alpha J
&=K_{\alpha,0}(C)+\sum_{i=1}^9K_{\alpha,i}(C)\partial_{C_i},\\
\|K_{\alpha,0}(C)\|&\le C_\delta s^{-1},
\qquad
\|K_{\alpha,i}(C)\|\le C_\delta s^{-3/2}.
\end{aligned}
\tag{9}
$$

These are Gaussian-column norms, with every fixed polynomial fast weight if needed. Their parameter derivatives have the corresponding additional inverse powers of $s$. The direct compression includes the zero-Berry and orbit/density cancellation. The leading normal multiplication terms are $s^{-1}$ Gaussian-polynomial columns; the mixed center derivative comes from the actual $s^{-3/2}x\,p_C$ coefficient, where $x\asymp\sqrt s\,z$. Exact analytic coefficients need not have finite excitation bandwidth.

Self-adjointness of each physical charge gives, distributionally in the slow variable,

$$
G_\alpha n:=J^*Q_\alpha\mathsf Qn
=K_{\alpha,0}^*n
-\sum_i\partial_{C_i}(K_{\alpha,i}^*n).
\tag{10}
$$

All fast derivatives have been integrated onto the Gaussian row. In particular (10) uses the ordinary fast $L^2$ norm of $n$, without an excitation norm of the unknown normal state. The exact retained equation is $A_\alpha a=-G_\alpha n$ for all sixteen rows.

Project these equations onto the free singlet radial output of $D_\alpha(uY_*)$. Its nonzero radial symbol has squared norm $1/2$ in each row. Angular integration by parts turns the derivative term of (10) into a radial divergence plus a multiplication term. Dividing by the radial coefficient $1+O(s^{-3})$ yields scalar functions $f,h$ such that

$$
\boxed{
u'(s)+b(s)u(s)=f(s)+h'(s),
\qquad b(s)=\frac9s+O(s^{-3}),
}
\tag{11}
$$

and

$$
|f(s)|\le C_\delta s^{-1}N(s),
\qquad |h(s)|\le C_\delta s^{-3/2}N(s),
\qquad
N(s)^2=\int_{S^8}\|n(s\omega,\cdot)\|_{\rm fast,tube}^2\,d\omega.
\tag{12}
$$

The fast norm may use the enlarged $2\delta$ tube. The differentiated coefficient in the division step has order $s^{-4}$ and is absorbed in $f$. Angular derivatives of the smooth radial test, the physical density and the moving frame are included in $f$. Equations (11)–(12) are an actual distributional first-order equation, not a normal inverse or a formal expansion of $n$.

Put $v=u-h$ and choose a nonzero integrating factor $\mu$ with $\mu'=b\mu$ and $\mu(s)/s^9\to1$. Then

$$
(\mu v)'=\mu(f-bh),
\qquad
u(s)=h(s)-\mu(s)^{-1}
\int_s^\infty\mu(t)[f(t)-b(t)h(t)]\,dt.
\tag{13}
$$

To justify the endpoint, all polynomial moments make the derivative in the first identity absolutely integrable. Thus $\mu v$ has a finite limit. Any nonzero limit would give a nonintegrable $s^{-9}$ term in a moment of order $p>9$, whereas $u$ and $h$ have that moment. The limit is therefore zero. This does not infer a pointwise limit for $s^9h$ merely from a moment estimate.

The integrating-factor ratio and (12) imply

$$
\boxed{
|u(s)|\le C_\delta s^{-3/2}N(s)
+C_\delta s^{-9}\int_s^\infty t^8N(t)\,dt.
}
\tag{14}
$$

## Monotone weighted transfer

Let $m$ be any bounded nonnegative nondecreasing function on $[R_0,\infty)$, and let $p>9$. With the slow measure $s^8ds\,d\omega$, (14) gives

$$
\boxed{
\|s^{p/2}m(s)a\|_{s>R_0}
\le h_{p,R_0}\,
\|\rho_\delta^{p/2}m(\rho_\delta)n\|_{\rho_\delta>R_0},
\qquad
h_{p,R_0}\le C_\delta\left(R_0^{-3/2}+\frac1{p-9}\right).
}
\tag{15}
$$

The constant is independent of the value and derivative of $m$. Indeed the local term of (14) costs $C_\delta R_0^{-3/2}$. For the integral term use $s=e^x$ and the weighted input $g(x)=e^{(p+9)x/2}m(e^x)N(e^x)$. The transformed future integral is bounded pointwise by

$$
\int_0^\infty
e^{-(p-9)y/2}|g(x+y)|\,dy,
\qquad
\int_0^\infty e^{-(p-9)y/2}\,dy=\frac2{p-9},
\tag{16}
$$

because $m(e^x)\le m(e^{x+y})$. Young's inequality proves (15). Replacing $s$ by $\rho_\delta$ on the normal side can only increase that side: $\rho_\delta\ge s$ on the enlarged tube. Its complement is also included there.

A nondecreasing inner cutoff can be included in $m$. Thus no inner-boundary term is introduced by applying (15) to the cutoff weight used below. The inner-boundary cost will occur only in the exact zero-mode IMS identity.

## Sharp normal form allowance

The residual-neutral central oscillator has

$$
H_f=\sqrt2s\,(N_+^B+N_-^B+N_+^F+N_-^F),
\qquad
G_f=N_+^B-N_-^B+N_+^F-N_-^F.
\tag{17}
$$

Its Gaussian/sea has zero energy and charge. All slow Cartan variables are residual-neutral. Hence $G_f=0$ forces at least two excitations on its positive spectrum, so the exact first positive neutral energy is $\gamma s=2\sqrt2s$. This is the physical level used in [the common-charge evanescent construction](binary-evanescent-common-charge.md), equations (5)–(6). Orthogonality to the gated column instead of the ungated Gaussian changes this gap by an exponentially small amount.

For completeness, the needed intrinsic metric comparison can be made before any charge truncation. Put $Z\dot C=(z_A\cdot\dot C)_A$ and $\mathsf G_{AB}=z_A\cdot z_B$. Write $\dot z_A=Dz_A-e(z_A\cdot\dot C)/s$, where $e=C/s$. Eliminating the two broken color-orbit velocities gives the horizontal quadratic metric

$$
|\dot C|^2+\sum_A|Dz_A|^2
+s^{-2}|Z\dot C|^2
-4(Z\dot C)^*(s^2I+\mathsf G)^{-1}(Z\dot C).
\tag{18}
$$

It differs from the product metric by $O(|z|^2/s^2)$. The exact residual $SO(2)$ Gauss action is retained. The finite fermion orbit connection is $O(s^{-1})$; the half-density logarithmic derivatives have the same size. Completing squares, with an arbitrarily small fixed allowance, compares the positive physical kinetic form to its product kinetic form with a loss $O(\delta^2)$ and a bounded $C s^{-2}$ term.

The rank-two bosonic potential is the central positive quadratic fast potential plus a nonnegative quartic term. The difference of the Yukawa potential from its central fast part is bounded by $C|z|$. On the normal space, the oscillator gap controls this linear error and the full positive oscillator form. Outside the enlarged tube, the singular-value decomposition gives $V_B\ge c_\delta r^4$, while $Y\ge-Cr$. An invariant partition has derivative cost $O(r^{-2})$; its inner member can be chosen equal to one on the entire support of $J$, and consequently preserves $P$-orthogonality.

These comparisons give the following useful quantified statement. For every $\eta>0$, first choose $\delta$ sufficiently small and then $R_0$ sufficiently large. The actual normal form satisfies

$$
q_2[n]\ge(\gamma-\eta)\|\sqrt{\rho_\delta}\,n\|^2
+c_\eta\|\nabla_C n\|_{\rm tube}^2,
\qquad Pn=0,
\quad \operatorname{supp}n\subset\{\rho_\delta>R_0\},
\tag{19}
$$

and controls the other positive local kinetic and oscillator terms as well. To retain the coefficient $\gamma-\eta$, use a small convex part of the normal form for those graph norms and the rest for its gap. The replacement of $s$ by $\rho_\delta$ loses only $O(\delta^2)$ on the tube; the off-tube quartic bound absorbs any fixed linear gap there. This is the intrinsic rank-two specialization of the actual normal form argument in [effective-channel transport](binary-effective-channel-transport.md), with its sharp neutral gap kept. It is not a frozen normal denominator.

The retained-output row is small relative to this normal form. Integrating its fast derivatives onto the Gaussian as in (10), now allowing one native slow derivative, gives

$$
\|G n\|
\le C_\delta\bigl(\|s^{-1}n\|_{\rm tube}
+\|s^{-3/2}\nabla_Cn\|_{\rm tube}\bigr)
\le C_{\delta,\eta}R_0^{-3/2}q_2[n]^{1/2}.
\tag{20}
$$

Here and below row norms contain the factor $1/4$ in each of the sixteen components. Thus $\mathcal D=(Q_\alpha/4)_\alpha$ satisfies $q_2[w]=\|\mathcal Dw\|^2$.

For an arbitrary exterior vector $w=Ja+n$, split each output into its retained and normal parts. With $A,T,G,N$ the resulting blocks of $\mathcal D$,

$$
q_2[w]=\|Aa+Gn\|^2+\|Ta+Nn\|^2,
\qquad
q_2[n]=\|Gn\|^2+\|Nn\|^2.
\tag{21}
$$

The complete Clifford symbol gives $\|Aa\|^2\ge c\|\nabla_Ca\|^2-C\|s^{-3}a\|^2$. Equation (9) gives $\|Ta\|\le C(\|s^{-1}a\|+\|s^{-3/2}\nabla_Ca\|)$. Apply the two-square inequality with coefficients $1-\epsilon$, and then take $R_0$ large. Equation (20) absorbs the negative $\|Gn\|^2$ term and the center derivative loss. Choosing each allowance sufficiently small in terms of $\eta$ proves

$$
\boxed{
q_2[Ja+n]\ge
(\gamma-\eta)\|\sqrt{\rho_\delta}\,n\|^2
-C_\eta\|s^{-1}a\|^2.
}
\tag{22}
$$

This estimate retains the open channel, its entire Clifford module, and both actual off-diagonal rows. A fixed factor $1/2$ loss in the two squares would unnecessarily weaken the exponential rate.

## Zero-mode IMS closure

Fix a desired native exponent $a_0<2k/3$. Choose $a$ with $a_0<a<2k/3$. The strict inequality is exactly

$$
\frac{9a^2}{8}<\gamma.
\tag{23}
$$

Choose the gap allowance $\eta$ small and the tube width $\delta$ small enough for (22), also imposing $a_0<a c_\delta^{3/2}$. Next take $p>9$ large and then $R_0$ large so that the constant $h_{p+1,R_0}$ in (15) is as small as required by the margin in (23).

Let $\chi$ be a smooth nondecreasing function of $\rho_\delta$, zero below $R_0$ and one above $2R_0$. For $T>2R_0$ define the bounded nondecreasing exponential factor and the weighted state

$$
m_T(t)=\exp[a\min(t,T)^{3/2}],
\qquad
w_T=\chi(\rho_\delta)\rho_\delta^{p/2}m_T(\rho_\delta),
\qquad v_T=w_T\Omega.
\tag{24}
$$

Lipschitz scalar weights are sufficient; they may also be approximated in the form domain. For fixed $T$, all polynomial moments and outer cutoff approximation put $v_T$ in the physical charge domain. The common-zero equation gives the exact identity

$$
\boxed{
q_2[v_T]=\frac12\int|\nabla w_T|^2|\Omega|^2.
}
\tag{25}
$$

Put

$$
\mathcal N_T^2=\|\sqrt{\rho_\delta}\,w_Tn\|^2,
\qquad
\mathcal A_T^2=\|\sqrt{\rho_\delta}\,w_TJa\|^2.
\tag{26}
$$

Exact commutation (8) and (15), applied with power $p+1$ and bounded nondecreasing multiplier $\chi m_T$, give

$$
\mathcal A_T\le h_{p+1,R_0}\mathcal N_T.
\tag{27}
$$

There is no $T$-dependent remainder and no derivative of $m_T$ in this transfer step. Applying (22) to $v_T$ then gives

$$
q_2[v_T]\ge
\left[\gamma-\eta-C_\eta R_0^{-3}h_{p+1,R_0}^2\right]\mathcal N_T^2.
\tag{28}
$$

Outside the fixed inner transition, $|\nabla\rho_\delta|\le1$ and

$$
\frac12|w_T'(t)|^2
\le \left[\frac{9a^2}{8}
+\frac{3ap}{4}R_0^{-3/2}
+\frac{p^2}{8}R_0^{-3}\right]t\,w_T(t)^2,
\qquad t\ge2R_0.
\tag{29}
$$

For $t>T$ the exponential derivative vanishes, which only improves the estimate. The inner transition lies in a fixed compact physical set, where $m_T\le e^{a(2R_0)^{3/2}}$. Equations (25)–(29) imply, after increasing $R_0$,

$$
q_2[v_T]\le
\left(\frac{9a^2}{8}+\eta\right)
(1+h_{p+1,R_0}^2)\mathcal N_T^2
+C_{a,p,R_0}\|\Omega\|^2.
\tag{30}
$$

Choose $\eta$, $p$ and $R_0$ in the order above so that the coefficient in (28) strictly exceeds this product. It follows that $\mathcal N_T^2+\mathcal A_T^2\le C\|\Omega\|^2$ uniformly in $T$. Fatou's lemma gives

$$
\|\rho_\delta^{(p+1)/2}e^{a\rho_\delta^{3/2}}\Omega\|_{\rho_\delta>2R_0}
\le C\|\Omega\|.
\tag{31}
$$

Since $\rho_\delta\ge c_\delta r$ and $a_0<a c_\delta^{3/2}$, the compact interior and (31) prove (2) with exponent $a_0$. All constants in the argument are operator and geometric constants; the uniform bound does not require choosing an individual zero-mode basis. The already known polynomial moments justify the bounded-weight argument but their constants do not enter the final estimate.

## Native graph and invisible pole

The ambient physical Hamiltonian is $H_2=-\frac12\Delta+V(X)$ with a fixed finite matrix potential of polynomial degree at most four. Local elliptic estimates on bounded-overlap unit balls, followed by the equation $\Delta\Omega=2V\Omega$, bound every fixed derivative by a polynomial factor times the nearby $L^2$ norm. Applying (2) at a slightly larger exponent pays that polynomial and the $O(\sqrt r)$ change of $r^{3/2}$ on each ball. Hence

$$
\boxed{
\|e^{a r^{3/2}}F(X)\partial^\beta\Omega\|
\le C_{a,F,\beta}\|\Omega\|,
\qquad 0<a<\frac{2k}{3},
}
\tag{32}
$$

for every fixed polynomial $F$ and multi-index $\beta$.

Let $d=\dim\mathcal Z_{\rm inv}$. If $d=0$, the remaining assertions concerning invisible poles are empty. Otherwise choose a radial cutoff $\eta_R$ equal to one below $R-2R^{-1/2}$ and zero above $R-R^{-1/2}$. For a unit invisible zero vector,

$$
q_2[\eta_R\Omega]
=\frac12\|\nabla\eta_R\,\Omega\|^2
\le C_a R e^{-2aR^{3/2}},
\qquad
\|(1-\eta_R)\Omega\|\le C_a e^{-aR^{3/2}},
\tag{33}
$$

where changing the radius by $O(R^{-1/2})$ changes its $3/2$ power by $O(1)$. The estimates are uniform on the finite-dimensional invisible kernel. Its cutoff Gram matrix tends to the identity. Min–max and a small decrease of $a$ prove (3) for all $d$ invisible eigenvalues.

Denote their Dirichlet spectral projection, with zero extension, by $P_R^{\rm inv}$. The accepted [visible-pole separation](binary-visible-pole-observation.md) gives a complementary gap of order $R^{-11}$ if a visible zero mode exists, and at least order $R^{-2}$ otherwise. Projecting the cutoff zero vectors through this gap and using equality of the dimensions gives

$$
\boxed{
\|P_R^{\rm inv}-P_{\rm inv}\|
\le C_a e^{-aR^{3/2}},
\qquad 0<a<\frac{2k}{3}.
}
\tag{34}
$$

Polynomial gap losses are absorbed by first applying (33) at a slightly larger strict subcritical exponent. The same argument treats the case where every zero mode is invisible.

For the complete fixed-width inward collar source $g_R=H_2E_R$ of [the boundary-pole construction](binary-evanescent-boundary-pole.md), $\|g_R\|=O(R^{-3/2})$ and its support lies in $R-O(1)<r<R$. Equations (2) and (34) therefore give

$$
\|P_R^{\rm inv}g_R\|
\le C_a e^{-aR^{3/2}},
\qquad 0<a<\frac{2k}{3}.
\tag{35}
$$

The fixed-width collar changes the exponential by $e^{O(\sqrt R)}$, paid by the same strict decrease of exponent. The nonzero open component of this source is still included.

## Remaining boundary observation

Let $\mathsf L_R$ be the actual positive invisible cluster matrix in a parallel orthonormal frame, as in [the flux note](binary-invisible-pole-flux.md). For $d>0$, (3) implies

$$
\liminf_{R\to\infty}
\frac{-\log\det\mathsf L_R}{R^{3/2}}
\ge\frac{4dk}{3}.
\tag{36}
$$

Its exact matrix Hadamard identity remains

$$
\mathsf L_R'=-\frac12\mathsf N_R^*\mathsf N_R,
\qquad
\mathcal J_R[f]
=\frac14\langle f,\mathsf N_R\mathsf L_R^{-1}\mathsf N_R^*f\rangle.
\tag{37}
$$

The upper bound on the eigenvalues and the absolute source bound (35) do not bound this inverse-weighted quantity. In particular they do not bound $-\partial_R\log\det\mathsf L_R$ from above or force the normal-derivative columns to miss the prescribed evanescent polarization.

Sustained matching at every sufficiently large radius previously required determinant growth at least $4k/3$ in the normalization of (36). The actual zero-mode theorem now supplies that lower rate whenever $d\ge1$, and a larger aggregate lower rate when $d>1$. Thus that necessary rate is not an exclusion mechanism. Sparse-radius matching still carries only its pointwise flux condition; the present theorem adds no inference from sparse radii to sustained matching.

The exact [charge-partner capture formulation](binary-invisible-charge-partner.md) is also unchanged: its normalized pole partner can in principle concentrate in the $O(\log R/\sqrt R)$ boundary collar. Exponential decay of the underlying global invisible state does not control the normalization by its Dirichlet eigenvalue. Neither an exact invisible state nor its absence is constructed here. Amplitude injectivity, the remaining interior residue, and the original finite-mass existence question remain unresolved.

## Provenance

The own-unit entry was reread in full after continuation for batch 86. The route lead derived the actual adjoint-row transfer and exact commuting radius; a focused helper developed the intrinsic normal-gap comparison and sharp-rate closure. The complete physical common-charge equations, full invisible kernel and open feedback are retained. Existing polynomial-moment and Dirichlet-cluster results are used at their stated scope, with no broad re-audit. Only this unit and temporary resources were used; no forum, other unit or AGENTS2.md was consulted. The Markdown style skill is applied. This is new exploration pending independent review; no shared metadata or commit is changed by this route.
