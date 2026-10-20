# Actual centered critical return and infinite survivor

Date: 2026-10-20. Batch: 068. The unit [ENTRY](../ENTRY.md) was reread in full.

This note proves the actual complete return estimate required by the [one-phase strip criterion](anisotropic-critical-strip-covering.md). It retains the original child angle, both gain-root centers, the growing scalar derivatives at the outer incoming section, and the physical-action conversion at the target. The positive leading twist and the actual incoming-tail theorem verify that criterion and yield a nonzero infinite survivor in the classical symmetric-child subsystem.

The implication is useful because ordinary \(C^1\) closeness of the scalar map is neither available nor needed. The required target speed derivative is smaller than the target action derivative. The latter may have an ordinary size of order \((M^3\mathcal S_n)^{-1}\).

The [intermediate bridge](anisotropic-critical-intermediate-bridge.md) supplies the incoming tangent class. The [actual incoming-tail theorem](anisotropic-critical-incoming-tail-variation.md), using the exact [canonical section](anisotropic-critical-canonical-section.md), transmits that class with the four separate component bounds used below. The last section verifies the complete return and invokes the already proved nested-curve implication. This is a classical trajectory result, not a quantum-state or spectral result.

## Source gain and center

Write

$$
v=\mathcal S_n,\qquad
c=\frac{s}{v}=c_*x,\qquad
j=\frac{d_nJ}{s^2}=j_*q,\qquad
b=(x,q),
\tag{1}
$$

on the scalar rectangle of the strip theorem. The remaining input variables are the original child angle \(\beta\) and a centered transverse angle \(z\).

For the leading stable flight, the useful gain is the gain from the physical incoming action to the transported outgoing metric action. It can be selected without assuming differentiability of a small error between two gains.

Let \(T_M(c)\) be the Weber transfer from \(-M\) to \(M\), let \(Q(M)\) be the positive Weber metric, and let \(T_+(M,c)\) be the outgoing rotation-removed tail transfer to infinity. With the WKB phase \(\Phi_+(M,c)\) from the [endpoint calculation](anisotropic-critical-endpoint-coordinate.md), put

$$
\mathcal W_M(c)
=T_+(M,c)R(-\Phi_+(M,c))Q(M)^{1/2}T_M(c),
$$

$$
\Gamma_M(c,\psi)=|\mathcal W_M(c)v_\psi|^2.
\tag{2}
$$

The output of (2) is the asymptotic metric action. The input remains the raw incoming transverse direction. For the sign of the coefficient below, use the phase convention \(\psi=nB-\phi_{\rm full}\), where \(\phi_{\rm full}\) is the positive clockwise physical phase. Thus this \(\psi\) is the negative of the clockwise folded angle used in the tail notes. Conjugate the direction and rotation conventions in (2) consistently. The target phase then has positive leading accumulated detuning \((n+1)\omega_c-\Omega\). Equivalently, one can retain clockwise folded angles throughout and choose the branch with \(\partial_\psi\Gamma_M<0\); the final positive derivative is the same.

Equation (2) defines a limiting Weber gain, not an exact finite-\(n\) quadratic gain on a physical-action oval. At the actual incoming section, the premetric vector \(Y=P_n^{-1}X\) satisfies

$$
J=Y^TP_n^TW_-P_nY+O(|Y|^4/n^3).
$$

For fixed \(M\), \(P_n^TW_-P_n=I_2+O(n^{-1})\), including its first child derivative, by the cancellation in the endpoint proof. Consequently the exact finite-\(n\) physical-input gain is a quadratic quotient plus a negligible nonlinear term. Its limiting denominator in the raw \(Y\) direction is one. The [full local variation theorem](anisotropic-critical-window-variation.md) gives the required \(C^1\) conversion at fixed \(M\), with an \(o_n(1)\) original-child column. No identity between physical action and metric action is imposed at finite \(n\).

The accepted estimates \(Q(M)=1+O(M^{-1})\) and \(T_+(M,c)=1+O(M^{-3})\) imply

$$
\Gamma_M-G_M=O(M^{-1})
\tag{3}
$$

in values, uniformly on the fixed speed compact set and direction circle. No \(C^1\) consequence is inferred from (3). Instead, \(\Gamma_M\) itself is a positive quadratic form whose eigenvalues retain the strict gain-level margins for sufficiently large \(M\).

Choose the regular root

$$
\Gamma_M(c_*x,\psi_{0,n}(b))
=H_n(b),\qquad
H_n(b)=\frac{1-(\rho_n/x)^2}{j_*q},
\tag{4}
$$

and orient its branch so that \(\partial_\psi\Gamma_M>0\). This is the same scalar-strip construction with the transported gain. It changes its scalar error by at most \(O(M^{-1})+o_n(1)\), so the strict scalar margin persists after increasing the fixed \(M\).

Define the centered gain

$$
\Gamma_{n,M}(b,z)
=\Gamma_M(c_*x,\psi_{0,n}(b)+z).
\tag{5}
$$

There are constants \(g_-,g_+,C_0>0\), independent of sufficiently large \(M,n\), and a positive strip width \(\delta_M\) such that

$$
g_-\le\partial_z\Gamma_{n,M}\le g_+,\qquad
|D_b\Gamma_{n,M}|\le C_0
\quad\text{for }|z|\le\delta_M.
\tag{6}
$$

To prove the first bound at the center, use the quadratic-form identity

$$
|\partial_\psi\Gamma_M|
=2\sqrt{(\Gamma_M-m_{-,M})(m_{+,M}-\Gamma_M)}
\tag{7}
$$

and the uniform strict level margins. The eigenvalues are uniformly bounded, so the upper bound is uniform as well. For the scalar derivative, the exact center identity gives

$$
D_b\Gamma_{n,M}(b,0)=D_bH_n(b).
\tag{8}
$$

The right side is uniformly bounded. For each fixed \(M\), compactness and continuity then give (6) after narrowing the strip. The sequence \(H_n\) and its derivatives remain in a compact smooth family, so one width works for all sufficiently large \(n\).

This order avoids a circular choice of the eventual cone constants. The raw derivative \(D_b\psi_{0,n}\) can still have size \(O(1+M^2)\); its cancellation inside the centered gain is supplied by (8). One should not replace this argument by differentiating (3).

## Explicit phase coefficient

Let \(L=L_n\), \(\Omega_H=2a_H\alpha\), and set

$$
a(b,z)=j\,\Gamma_{n,M}(b,z),\qquad
r(b,z)=\sqrt{1-a(b,z)}.
\tag{9}
$$

The scalar strip keeps \(c,j,r\) in fixed positive compact intervals, with \(r\) near \(\rho=e^{-2\pi}\). The leading relative phase and original child phase, multiplied by \(v\), are

$$
\mathcal F_n(b,z)=\frac{\sqrt3L_n^2}{c}f(a),
\qquad
\mathcal T_n(b,z)=\frac{\Omega_HL_n}{c}t(a),
\tag{10}
$$

where

$$
f(a)=\int_0^1\frac{1-y}{\sqrt{1-ay}}\,dy
=\frac{2(1+2r)}{3(1+r)^2},
\qquad
t(a)=\frac{2}{1+r}.
\tag{11}
$$

Differentiation gives the exact elementary formulas

$$
f'(a)=\frac{2}{3(1+r)^3}>0,\qquad
t'(a)=\frac{1}{r(1+r)^2}.
\tag{12}
$$

In particular,

$$
\boxed{
\partial_z\mathcal F_n
=\frac{\sqrt3L_n^2}{c}
\frac{2j\,\partial_z\Gamma_{n,M}}{3(1+r)^3}
\ge d_*>0.
}
\tag{13}
$$

The constant \(d_*\) can be chosen independently of sufficiently large \(M,n\), using (6) and the positive scalar compact set. The first derivatives of both functions in (10) are bounded by one constant \(C_*\), also independent of \(M,n\) after the strip has been narrowed as above. Both functions are independent of the source \(\beta\).

The leading child-to-relative-phase slope in the \(z\) direction is

$$
\frac{\partial_z\mathcal T_n}
{\partial_z\mathcal F_n}
=\frac{\Omega_H}{\sqrt3L_n}
\frac{3(1+r)}{2r}.
\tag{14}
$$

It can be large because \(r\) is small, but it is a fixed finite number on the scalar box. The cone criterion allows this through its child-phase slope constant.

## Homogeneous incoming tangent class

The incoming bridge estimates are homogeneous estimates on tangent vectors. This matters for the source-child column, which is already small in the weighted variables before entering the incoming bridge.

At the fixed-detuning incoming section, write one tangent vector as

$$
\xi=(\delta\sigma_\delta,\delta\iota_\delta,
\delta B_\delta,\delta\theta_\delta),
$$

$$
\|\xi\|_v
=|\delta\sigma_\delta|+|\delta\iota_\delta|
+v|\delta B_\delta|+v|\delta\theta_\delta|.
\tag{15}
$$

Here \(\sigma=p/(2v)\), \(\iota=I/v^2\), \(B\) is the completed child angle, and \(\theta\) is the slow folded transverse angle. Let \(h=\kappa^{3/4}\) and \(E_n=P(n)e^{-\gamma n}\), with \(3\pi/4<\gamma<\pi\). The bridge proof gives, at every \(h\le d\le\delta\),

$$
|\delta\iota(d)|
\le C(1+E_n/d^3)\|\xi\|_v,
$$

$$
|\delta\sigma(d)|
\le C(1+E_n/d^2)\|\xi\|_v,
$$

$$
v|\delta B(d)|+v|\delta\theta(d)|
\le C\|\xi\|_v.
\tag{16}
$$

The difference of the last two quantities from the integrable reference is bounded by

$$
C(n^{-1}+E_n/d)\|\xi\|_v.
\tag{17}
$$

These follow by applying the linear variational integral inequalities to a general initial tangent, with the initial norm as the inhomogeneous factor. No fresh unit term is added when \(\xi\) is a small source-child column.

For an incoming tail written in canonical action coordinates, the useful child action is \(k=(K+nI)/v^2\), since

$$
K\,dB+I\,d\phi=(K+nI)\,dB+I\,d\theta,
\qquad
\theta=\phi-nB.
\tag{18}
$$

Differentiating the energy equation on a fixed section gives, to leading order,

$$
\delta k
=-\frac{2\sigma}{\omega_c}\delta\sigma
-\frac{\omega}{\omega_c}\delta\iota
+\text{smaller completed terms},
\qquad
\omega=\Omega-n\omega_c=O(d).
\tag{19}
$$

Thus (16) implies the sharper action pair bound

$$
|\delta k(d)|\le C(1+E_n/d^2)\|\xi\|_v.
\tag{20}
$$

The completed nonintegrable energy terms obey the same bound: their strongest direct phase term contains \(vE_n/d^4\), which is smaller than \(E_n/d^2\) because \(v/d^2=o(1)\). The distinction between \(\iota\) and \(k\) in (16), (20) is relevant to a symplectic inverse-tail argument.

## Component estimate at the target

Let an actual return family reach the fixed-\(M\) incoming section of gap \(n+1\). Use target variables

$$
(\widehat c,\widehat j,\beta_1,\chi),
\tag{21}
$$

where \(\widehat c\) is a normalized corrected radial speed, \(\widehat j\) is a normalized metric action, \(\beta_1\) is the original physical child angle, and \(\chi\) is the exact metric angle with the chosen folded convention. Adjacent factors \(\rho_n\) in the scalar normalizations are bounded positive constants and do not affect the stated scales.

Let \(D\) mean all first derivatives in the centered source variables \((b,\beta,z)\), using local real angle lifts. The required component estimates are

$$
\begin{aligned}
vD\chi&=D\mathcal F_n+R_{\chi,n,M},\\
vD\beta_1&=D\mathcal T_n+R_{\beta,n,M},\\
v|D\widehat c|&\le r_{c,n,M},\\
v|D\widehat j|&\le CM^{-3}+r_{j,n,M},
\end{aligned}
\tag{22}
$$

with

$$
|R_{\chi,n,M}|+|R_{\beta,n,M}|
\le CM^{-1}+r_{n,M},
\qquad
r_{n,M}+r_{c,n,M}+r_{j,n,M}\longrightarrow0
\tag{23}
$$

as \(n\to\infty\) for each fixed \(M\). The coefficients of the displayed powers of \(M^{-1}\) are independent of large \(M\). The \(r\)-terms may depend on the already fixed \(M\).

The speed row in (22) is stronger than a uniform \(O(M^{-1})\) bound. This is needed if raw gain centers have speed derivative \(O(M^2)\). The action row permits a nonvanishing \(O(M^{-3})\) weighted derivative, exactly as in the frozen incoming transfer.

These estimates concern the actual coupled map. Their verification below uses the actual incoming-tail theorem, including homogeneous preservation of the small source-child tangent in (16). The frozen theorem alone would not verify them.

## Exact endpoint conversion

The exact [endpoint chart](anisotropic-critical-endpoint-coordinate.md) expresses the target strip coordinate as

$$
Z=\psi_{\rm target}
-\psi_{0,n+1}(b_{\rm target})
=Z(\widehat c,\widehat j,\beta_1,\chi).
\tag{24}
$$

For either the raw regular gain center or the transported center (4), the same implicit action derivative and fiber proof give

$$
Z_\chi=1+O(M^{-1})+o_n(1),\qquad
Z_{\beta_1}=o_n(1),
$$

$$
|Z_{\widehat j}|\le C,\qquad
|Z_{\widehat c}|\le C_M,\qquad C_M=O(1+M^2).
\tag{25}
$$

The action bound is uniform in \(M\). It follows from the regular-root identity

$$
q\,\partial_q\psi_{0,n+1}
=-\frac{H_{n+1}}{\partial_\psi\Gamma_M}.
\tag{26}
$$

The explicit correction for keeping corrected radial momentum rather than physical speed fixed is \(o_n(1)\) for each fixed \(M\), as proved in the endpoint note.

Applying the full chain rule, including both scalar rows, yields

$$
vDZ
=Z_\chi\,vD\chi
+Z_{\beta_1}\,vD\beta_1
+Z_{\widehat c}\,vD\widehat c
+Z_{\widehat j}\,vD\widehat j.
\tag{27}
$$

Equations (22)–(25) therefore imply

$$
\boxed{
vDZ=D\mathcal F_n+O(M^{-1})+o_n(1).
}
\tag{28}
$$

In particular, the potentially large raw speed-center derivative multiplies \(r_{c,n,M}\to0\), while the action-center derivative multiplies \(O(M^{-3})\). Replacing these two rows by one coarse scalar error would not establish (28).

Let \(B_{\rm phys}\) be the two physical scalar coordinates at the target. The physical-action conversion has a transverse phase derivative \(O(M^{-1})+o_n(1)\), an original-child derivative \(o_n(1)\), and bounded scalar derivatives. The physical speed correction has phase derivatives \(o_n(1)\) in normalized variables. Applying the same componentwise chain rule gives

$$
v\|DB_{\rm phys}\|
\le CM^{-1}+o_n(1).
\tag{29}
$$

This is the allowed small physical-action micromotion term. It does not require boundedness of the ordinary target scalar Jacobian.

## Consequence for the phase cone

Equations (13), (22), (28), and (29) give, in the actual centered coordinates,

$$
\begin{aligned}
v\,\partial_zZ&\ge d_*-CM^{-1}-o_n(1),\\
v\|D_bZ\|+v\|D_{(b,z)}\beta_1\|&\le C_*+CM^{-1}+o_n(1),\\
v\bigl(
|\partial_\beta Z|+|\partial_\beta\beta_1|
+\|DB_{\rm phys}\|
\bigr)&\le CM^{-1}+o_n(1).
\end{aligned}
\tag{30}
$$

The source-child terms have no leading contribution because both functions in (10) are independent of the source \(\beta\). This uses the original child angle throughout; it is not a frozen-child approximation.

Choose the cone constants using \(d_*/2\) and a fixed upper bound for \(C_*\). Then choose \(M\) sufficiently large that the displayed \(CM^{-1}\) errors meet the smallness conditions in the strip criterion. Narrow the source strip to obtain (6), and finally take \(n\) sufficiently large for all fixed-\(M\) remainders, including \(C_Mr_{c,n,M}\). This proves that the component estimates (22)–(23) imply the exact derivative criterion.

The actual verification of (22)–(23) and the resulting infinite-survivor consequence are given below, after the prefix calculation. The scalar margin is the established strict margin of the strip construction with the transported center (4).

## Actual prefix to the outer incoming section

The leading phase part of (22) can already be obtained at the outer incoming section \(d=h\), before the final inner tail. This uses the accepted actual [local window](anisotropic-critical-window-variation.md), [outgoing tail](anisotropic-critical-tail-variation.md), [central bulk](anisotropic-critical-bulk-derivative.md), and intermediate bridge. The last incoming-tail passage is excluded from this prefix statement.

Use the transported center (4), and let \(\chi_h\) have the sign convention fixed after (2). For each fixed \(M\), uniformly on the centered source strip,

$$
\boxed{
vD\chi_h=D\mathcal F_n+o_n(1),\qquad
vD\beta_h=D\mathcal T_n+o_n(1).
}
\tag{31}
$$

The original child angle in (31) is the physical angle. The scalar derivatives at this section have the growth bounds (16), rather than uniform ordinary bounds.

Here is the composition argument, including identification of the transported action. First fix \(R>M\). The full finite-window theorem, applied on the fixed interval from the source section to detuning \(R\kappa\), gives \(C^1\) convergence of the normalized transverse and radial map to its Weber map. The source physical-action conversion is the exact conversion described after (2).

From \(R\kappa\) to \(h\), the actual outgoing-tail theorem compares the transfer with the exact frozen transfer in \(C^1\), after removal of the exact frozen dispersion. The oscillatory frozen-tail estimate gives a transfer error \(O(R^{-3})+o_n(1)\), with speed derivative \(O(R^{-1})+o_n(1)\). The finite source-to-\(R\) Weber transfer is uniformly bounded, and its raw speed derivative is \(O(1+R^2)\). Hence the product rule still gives an \(O(R^{-1})\) error in the transported gain derivative. Taking \(n\to\infty\) first and then \(R\to\infty\), the outgoing adapted action therefore has the \(C^1\) limit

$$
I_{\rm can,h}
=2J_{\rm in}\Gamma_{n,M}(b,z)
+o_{C^1}(v^2).
\tag{32}
$$

The factor two is the canonical action convention of the bulk note. In (32), the \(C^1\) error means the error after normalization by \(v^2\); it includes the derivative in the original source child angle. The proof uses a finite intermediate cutoff and a uniform tail estimate, so it does not replace the exact dispersion by Weber dispersion over a growing interval.

At the same outgoing section, the radial and clock estimates give

$$
\frac{p_h}{2v}=c+o_{C^1}(1),\qquad
vD\beta_h^{\rm out}=O(h)+o_n(1),\qquad
vD\theta_h^{\rm out}=O(h^2)+o_n(1).
\tag{33}
$$

Here \(p/2\) denotes the completed physical radial velocity convention of the bulk note; the leading virial correction and the exact completion are already included. The fixed critical window contributes only \(O_M(\kappa)\) to a weighted clock derivative. The outgoing-tail source bounds then give (33). All normal-form endpoint changes satisfy the source-compatible bridge bounds.

The outgoing bridge, central bulk, and incoming bridge compare their actual source derivatives with the integrable references in the same completed coordinates. At their fixed-detuning joins, the exact canonical conversions are included. The errors in the two weighted phase rows tend to zero; on the incoming bridge this is precisely (17), even though its scalar rows grow as in (16).

The integrable reference keeps the canonical action constant. Its leading speed and frequencies, with \(\ell\) measured from the outgoing critical section, are

$$
\frac{s_{\rm ref}(\ell)}{v}
=c\sqrt{1-a\ell/L_n}+o_{C^1}(1),
$$

$$
\omega_{c,\rm ref}=\Omega_H+o_{C^1}(1),\qquad
(n+1)\omega_{c,\rm ref}-\Omega_{\rm ref}
=\sqrt3(L_n-\ell)+o_{C^1}(1).
\tag{34}
$$

The errors in (34) are used in the weighted phase integrals. The fixed-detuning statement follows from the bulk comparison. On a bridge, retain the exact frozen dispersion and mean connections until integration. Their parameter derivatives and the endpoint canonical conversions have the bounds already used in (24), (29) of the bridge note. The frozen high-energy expansion then gives their integrated limiting contribution in (34). In particular, the small resonant correction is integrated with its exact detuning denominator; it is not differentiated after discarding that denominator.

Substituting (32) into the reference radial law gives \(a=j\Gamma_{n,M}\). Integrating (34), and using the positive speed margin, gives the two integrals in (10). Omitting the final interval of length \(O(h)\) changes the weighted original-child integral and its bounded-model scalar derivatives by \(O(h)\), and the relative-phase integral by \(O(h^2)\). The omitted initial interval and the source phase values contribute \(o_n(1)\) by (33). This proves (31).

For the original source-child column, (32) has derivative \(o_n(1)\), and the weighted input clock column in (33) tends to zero. Homogeneity of the bridge estimates therefore propagates a small column; replacing that column by a generic bounded tangent would lose the assertion \(\partial_\beta\mathcal F_n=\partial_\beta\mathcal T_n=0\).

Thus the actual prefix supplies the leading phase derivatives and the precise incoming tangent class. The actual inner-tail theorem has exactly the four required components: positive transverse multiplier \(1+O(M^{-3})+o_n(1)\), original-child mixing \(O(M^{-1})+o_n(1)\), weighted action derivative \(O(M^{-3})+o_n(1)\), and weighted speed derivative \(o_n(1)\). The following substitution finishes the centered return.

## Actual return theorem

There exist a sufficiently large fixed finite \(M\), a scalar rectangle \(K\) as in the strip construction, a fixed width \(\delta>0\), and an integer \(N\) such that every actual incoming state

$$
(b,\beta,z)\in K\times\mathbb T\times[-\delta,\delta],
\qquad n\ge N,
\tag{35}
$$

crosses gap \(n\) and the following stable interval with positive radial speed. The exact return to the incoming section of gap \(n+1\), written

$$
F_n(b,\beta,z)
=\bigl(B_n(b,\beta,z),A_n(b,\beta,z),Z_n(b,\beta,z)\bigr),
\tag{36}
$$

has \(B_n\in\operatorname{int}K\) with a uniform margin and satisfies every inequality of the weighted derivative criterion (12) in the strip note. Here \(A_n\) is the original physical child angle, and \(Z_n\) uses the transported target center (4).

To verify the derivative assertion, take a source tangent and propagate it through the prefix. Equations (16), (20), and (31) place it in the exact incoming tangent class (3) of the actual incoming-tail note. Its equations (4)–(5), after simultaneously reversing both folded phase orientations as specified after (2), give

$$
\begin{aligned}
vD\chi_m
&=\bigl[1+O(M^{-3})+o_n(1)\bigr]D\mathcal F_n+o_n(1),\\
vD\beta_m
&=D\mathcal T_n+O(M^{-1})D\mathcal F_n+o_n(1),\\
vD\widehat j_m
&=O(M^{-3})D\mathcal F_n+o_n(1),\\
vD\widehat c_m&=o_n(1).
\end{aligned}
\tag{37}
$$

These are applications of tangent identities. No derivative of an unspecified small state error, or of the tangent coefficients themselves, is taken. The canonical-section theorem and the physical version of the incoming-tail theorem justify using the exact physical metric phase and the original child angle in (37). Adjacent area scales only change bounded positive normalization factors.

The derivatives of \(\mathcal F_n,\mathcal T_n\) are bounded uniformly in large \(M\) on the narrowed strip. Thus (37) verifies (22)–(23). In the source-child column, the incoming norm is \(o_n(1)\) by the last paragraph of the prefix proof. The homogeneous incoming theorem carries that small norm through the final tail. This checks the original-child column without treating \(\beta\) as frozen.

The exact target conversion is already included in (25)–(29). It also follows directly from equation (36) of the actual incoming-tail note. The metric-action contribution has a uniformly bounded center multiplier. The speed-center multiplier \(C_M\) is harmless only after \(M\) is fixed and \(n\) is taken large. The physical-action derivative is allowed its \(O(M^{-1})\) micromotion, as recorded in (29).

Here is the complete order of choices. First fix the small scalar rectangle with a strict model margin and the uniform regular-gain margins. Obtain \(d_*>0\) and a uniform leading derivative bound from (6), (13). Choose the cone constants from the strip criterion using \(d_*/2\) and that derivative bound. Next fix one finite \(M\) sufficiently large for both the scalar margin and all \(O(M^{-1})\) derivative errors. For this fixed \(M\), choose one positive strip width small enough for (6) and the strict scalar margin, uniformly for all sufficiently large indices. Finally increase \(N\) so that every fixed-\(M\) remainder, including \(C_Mr_{c,n,M}\), has the required size for all \(n\ge N\). No limit \(M\to\infty\) is taken along the orbit.

The strip width may shrink when \(M\) is chosen, but it is thereafter fixed and positive. All maps in (36) act on the same scalar rectangle, child circle, and centered phase interval. The dependence of the centers on \(n\) is already part of the exact source and target coordinate definitions.

## Infinite survivor

The return theorem verifies the hypotheses of the nested-curve theorem in the strip note; that implication can now be applied to the actual maps.

Fix one starting index \(N\), a base point \(b_0\in\operatorname{int}K\), and one original child angle \(\beta_0\). Start with the full phase interval \(z\in[-\delta,\delta]\) at that fixed section. Increase \(N\), if necessary, so the lower expansion bound makes its returned phase lift cover an interval longer than \(2\pi+2\delta\) at every later step. This is possible because \(\mathcal S_n\to0\), while \(\delta\) and the cone constants are fixed.

The exact scalar return remains in the strict interior of \(K\), and the derivative criterion preserves the one-phase tangent cone. At each step, the returned phase therefore selects a closed subinterval that crosses the next centered strip. Pulling these intervals back to the first section gives nested nonempty compact intervals. Any point in their intersection defines one actual trajectory surviving every later return. The argument matches full states of one orbit; it does not concatenate separately chosen crossings.

At the fixed starting section its physical speed and action are positive. In particular the limiting initial state cannot lose its transverse amplitude by sending the starting index to infinity: that index was fixed before taking the nested intersection. Uniqueness for the homogeneous transverse equation keeps \((u,u')\ne(0,0)\) at every finite time.

At the successive sections, the scalar rectangle gives

$$
s_n\asymp\mathcal S_n,\qquad
J_n\asymp\mathcal S_n^2,\qquad
a_n-a_H=O(n\mathcal S_n^2),\qquad
e_n=a_nr_n\longrightarrow+\infty.
\tag{38}
$$

All intervening crossings have positive radial speed. The conserved energy bounds that speed, so the section times cannot accumulate at a finite physical time. The polynomial ODE also extends for every finite time: energy bounds \(u,w\) and all velocities, and \(e\) grows at most linearly on a finite interval. Consequently the survivor is a nonzero actual classical solution with \(e(t)\to+\infty\) as \(t\to+\infty\).

This conclusion is confined to the exact classical symmetric-child subsystem studied here. It supplies neither a quantum wavefunction nor a normalizable excited eigenstate of the BFSS Hamiltonian.
