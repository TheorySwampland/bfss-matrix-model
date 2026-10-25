# Subleading capacity matching and the complete open lift

Batch-96 update: the [global capacity theorem](binary-global-capacity-flow.md) combines the interior and exterior maps into a homogeneous full matching flow and an exact whole-kernel isometric capacity identity. It also constructs a compact physical source whose zero projection is the binary amplitude. The growing-domain Fredholm count permits both visible and invisible alternatives, so nonzero source coupling remains the missing global condition.

## Result

The full physical inward lift can be improved enough to separate the $R^{-5/2}$ matching scale from its regular resolvent error. The resulting regular boundary response has a definite transverse coefficient and a universal scalar correction. The exact sixteen-charge matching flow shows how this response can be canceled by the actual capacity pole. Thus the quantitative leakage from [the preceding batch](binary-capacity-angular-leakage.md) does not by itself force a positive matching cost at the same order.

Work in the authorized alternative of a unique normalized invisible global zero vector $\Omega$. Keep $A_R,V_R,N_R,t_R,w_R,\nu_R$ from [global zero-mode capacity](binary-global-zero-capacity.md) and its continuation, and put

$$
\begin{aligned}
\beta_R&=\tfrac12(\mathcal N_{\mathrm{int},R}(0)-\overline B_R),
&
\mathfrak b_R&=\langle f_R,\beta_Rf_R\rangle,\\
\mathscr K_R&=\beta_R+\tfrac14w_Rw_R^*,
&
\kappa_R&=\langle f_R,\mathscr K_Rf_R\rangle,
&
\chi_R&=(1-P_{f_R})\mathscr K_Rf_R .
\end{aligned}
\tag{1}
$$

The symbol $\mathscr K_R$ here denotes the boundary operator after the capacity pole is added back; it is not the restriction Gram from the earlier capacity note. Let $\tau_R$ be the native-sphere trace norm of the [completed physical evanescent section](binary-evanescent-formal-completion.md) used to define $f_R$, and set $\ell_R=\tau_R'/\tau_R$. This $\tau_R$ is not the unknown norm $\|t_R\|$.

There is an actual interior lift with exact trace $f_R$ such that

$$
\boxed{
\|E_R\|=O(R^{-1/4}),\qquad
\|H_2E_R\|=O(R^{-3}),\qquad
q_2[E_R]
=k\sqrt R-\frac4R+c_2R^{-5/2}+O(R^{-4}).
}
\tag{2}
$$

The complete source includes its open component. The exact regular resolvent subtraction is now $O(R^{-4})$. More precisely, in the normalized fast chart,

$$
\boxed{
\chi_R=\frac{\chi_1}{R}+O_{L^2}(R^{-7/4}),
\qquad
\chi_1=-6k(\Lambda+k)^{-1}\mathcal A_{\mathrm f}v_0,
\qquad
\Lambda=\sqrt{2\widehat H_{\mathrm f}}.
}
\tag{3}
$$

With the physical constants fixed in the preceding notes,

$$
C_\chi:=\|\chi_1\|^2
=\frac{36}{128}\left[1+289(\sqrt2-1)^2\right]>0,
\qquad
\boxed{
\kappa_R+\ell_R+\frac1{4R}
=-\frac{3+C_\chi}{k}R^{-5/2}+O(R^{-4}).
}
\tag{4}
$$

This is an actual subleading regular-current coefficient, not a sign claim about the complete matching cost $\mathfrak b_R$.

There is also a sharp necessary consequence of sustained actual strong matching. If $\mathfrak b_R=o(R^{-5/2})$, then for every fixed $L>0$,

$$
\boxed{
\begin{aligned}
\int_R^{R+L/\sqrt R}\nu_s\,ds
&=\left(\frac{2C_\chi L}{k}+o(1)\right)R^{-3},\\
\frac{A_R}{\sqrt R\,\tau_R^2}
&=a_\infty\left[1-\frac4kR^{-3/2}+o(R^{-3/2})\right],
\qquad 0<a_\infty<\infty.
\end{aligned}
}
\tag{5}
$$

The positive leakage is present, but its contribution cancels the angular part of (4) in the normalized scalar capacity law. The remaining correction is integrable. These necessary laws are compatible with a globally matched invisible branch; they do not construct one or exclude it. This batch-95 derivation awaits independent review, and the original spectrum question remains unresolved.

## Matched inward lift

Use the original physical intrinsic representation, the actual ambient sphere, and the complete Hamiltonian coefficients. Put $\varepsilon=R^{-3/2}$ and $t=\sqrt R(R-s)$. Locally the inward Hamiltonian has the finite expansion $R(L_0+\varepsilon L_1+\varepsilon^2L_2+\cdots)$, where $L_0=-\partial_t^2/2+\widehat H_{\mathrm f}$. All density, gauge, angular, fast-scaling and potential terms enter the operators $L_j$.

The [first inward construction](binary-evanescent-boundary-pole.md) has leading profile $U_0=e^{-kt}v_0$. Split its first bounded jet as

$$
U_1(t)=h_1+V_1(t),
\qquad
h_1=\frac{12}{k}A_0
=\frac3{4\sqrt\lambda}\chi_e\otimes y_e,
\qquad A_0=P_{\mathrm f0}\mathcal A_{\mathrm f}v_0,
\tag{6}
$$

where $V_1$ decays exponentially with an allowed polynomial factor. The constant $h_1$ is the actual open feedback after the native-sphere correction. Cutting it off over width one was the dominant source in the earlier lift.

For a ground vector $h$, construct the physical macroscopic section $T_R(h)$ over $s\in[R/2,R]$ using the actual Gaussian column, a slow cutoff with derivatives $O(R^{-1})$, and its normal correction $-s^{-3/2}\widehat H_{\mathrm f}^{-1}F_0$. Here $s^{-1/2}F_0$ is the full leading normal Hamiltonian forcing, including the mixed Yukawa term. As in the preceding derivative-profile lift,

$$
\|T_R(h)\|\le C\sqrt R\,\|h\|,
\qquad
\|H_2T_R(h)\|\le CR^{-3/2}\|h\|,
\qquad
q_2[T_R(h)]\le CR^{-1}\|h\|^2 .
\tag{7}
$$

The inner expansion of this macroscopic section is $h+\varepsilon O_2(t)+\cdots$, and its actual first forcing cancels:

$$
L_0O_2+L_1h=0.
\tag{8}
$$

Consequently, after matching the first constant, the second inner equation has exponentially decaying forcing, schematically

$$
L_0U_2=-L_1V_1-L_2U_0.
\tag{9}
$$

The complete second boundary jet includes the ambient-sphere, normalization and macro-matching contributions. Solve it with the bounded half-line inverse and split $U_2=h_2+V_2$. Positive-level resonances give polynomial times exponential terms; the open inverse gives another constant. Continuing that constant macroscopically yields the composite

$$
E_R=\zeta_{\mathrm{in}}
\left(U_0+\varepsilon V_1+\varepsilon^2V_2\right)
+\varepsilon T_R(h_1)+\varepsilon^2T_R(h_2),
\tag{10}
$$

followed by the exact native trace repair. Formula (8) is essential: applying a bounded half-line inverse directly to the unremoved constant part of $L_1U_1$ would be invalid. No such inversion is made here.

The inner remainder is $O(R^{-7/2})$ per Gaussian slice on width $R^{-1/2}$, hence has $L^2$ norm $O(R^{-15/4})$. The first macroscopic remainder has norm $\varepsilon O(R^{-3/2})=O(R^{-3})$. The second open continuation and the exact $O(\varepsilon^3)$ boundary repair are smaller. The positive-fast cutoff contributes only flat errors. This proves the source and norm claims in (2).

The cost expansion follows from the complete boundary current and the exact identity

$$
q_2[E_R]
=\operatorname{Re}\langle E_R,H_2E_R\rangle
+\tfrac12\operatorname{Re}
\langle f_R,\partial_\nu E_R-\overline B_Rf_R\rangle.
\tag{11}
$$

The source pairing is $O(R^{-4})$ when its pieces are paired on their actual supports. The inner pairing has sizes $R^{-1/4}$ and $R^{-15/4}$. The macroscopic open energy and pairing have size $\varepsilon^2/R=R^{-4}$. Its overlap with the leading inner layer also costs $R^{-4}$. The weaker product of the two global norms is not used.

The first cost coefficient is fixed by the complete diagonal Hamiltonian transport. The outward decaying radial power is $-1/4$; the inward growing power is $-33/4$, because its radial kinetic transport reverses sign while the actual Yukawa mean remains $-4k$. Native trace normalization adds four to each power. Their logarithmic derivatives therefore have diagonal terms $15/(4R)$ and $-17/(4R)$, whose half difference is $-4/R$. The scalar curvature contribution cancels in the same difference. The normalized boundary first-jet mismatch affects the next coefficient $c_2$, which is determined by the full finite second current. No sign for $c_2$ alone is assumed.

## Improved regular normal return

The preceding batch gave a normal-trace estimate with factor $R^2$. The actual fast-ground virial cancellation improves that factor. Let $y=\mathcal R_R^\perp G$ be the complete zero-overlap Dirichlet inverse, extended by zero to the global space. Its established bounds are

$$
\|y\|\le CR^2\|G\|,
\qquad q_2[y]\le CR^2\|G\|^2,
\qquad \|H_2y\|\le C\|G\|.
\tag{12}
$$

Use the original intrinsic Gaussian projection $P=JJ^*$ and $n=(1-P)y$, with the exact adapted radius $\varrho$ that commutes with $P$. Reduced Hardy and the reduced normal estimate give $\|\varrho^{-1}Py\|^2+\|\sqrt{\varrho}\,n\|^2\le Cq_2[y]$, with a fixed compact region absorbed by Hardy.

Set $W=-6V_B-3Y$. On the actual ground line the central oscillator expectation of $W$ vanishes: its bosonic kinetic and quadratic potential expectations agree, while the central Yukawa mean is minus their sum. The quartic-fast remainder is $O(s^{-2})$ and the mixed Yukawa diagonal vanishes. Thus, in the full physical density representation,

$$
PWP=O(s^{-2}),
\qquad
\|\varrho^{-1/2}(1-P)WP\,a\|\le C\|\sqrt s\,a\|,
\qquad
W\le Cr .
\tag{13}
$$

These are Gaussian-column and quadratic-form bounds for the original potential. They do not discard its normal coupling. Since $y$ is supported in $r\le R$, its Gaussian projection is supported in $r\le C R$; the fixed macroscopic gate is retained. Splitting the potential form by $P$ therefore gives

$$
\langle y,Wy\rangle
\le Cq_2[y]+C\sqrt R\,\|y\|\,q_2[y]^{1/2}.
\tag{14}
$$

The physical Dirichlet Rellich identity from the preceding batch reads $R\|\partial_\nu y\|^2/2=2q_2[y]+\langle y,Wy\rangle -2\operatorname{Re}\langle H_2y,(X\cdot\nabla+27/2)y\rangle$. Also $\|\nabla y\|\le C(q_2[y]+R\|y\|^2)^{1/2}$. Inserting (12)–(14) proves the sharper actual estimate

$$
\boxed{
\|\partial_\nu\mathcal R_R^\perp G\|
\le CR^{5/4}\|G\|.
}
\tag{15}
$$

For the complete source in (2), the normal return is now $O(R^{-7/4})=o(R^{-1})$.

The exact capacity decomposition retains both the pole and the lift:

$$
\mathscr K_Rf_R
=\tfrac12\left(
\partial_\nu E_R-\overline B_Rf_R
-\partial_\nu\mathcal R_R^\perp H_2E_R
\right)
-\tfrac12N_R\mathcal J_R^*E_R.
\tag{16}
$$

The final overlap is flat because $E_R$ is supported at radii comparable to $R$ and $\Omega$ is invisible. A polynomial bound on $N_R$ follows from the same Dirichlet Rellich estimate applied to $V_R$; no division by the capacity is needed here. Consequently this retained lift term is flat.

The exact scalar Schur identity similarly gives

$$
\kappa_R
=q_2[E_R]
-\langle H_2E_R,\mathcal R_R^\perp H_2E_R\rangle
+\text{retained flat lift terms}
=q_2[E_R]+O(R^{-4}).
\tag{17}
$$

Thus the regular resolvent cannot change either displayed coefficient of (2).

## Actual transverse coefficient

The first local current can be determined without expanding every finite oscillator component. Let $D_+$ denote the local inward Hamiltonian normal current in the fixed-sphere representation. Its leading finite-profile operator is $\sqrt R\,\Lambda$. The actual equation on the unnormalized common datum $\tau_Rf_R$ gives, for the radialized Hamiltonian coefficient $L_R$,

$$
L_Rf_R=(\ell_R'+\ell_R^2)f_R+2\ell_Rf_R'+f_R''+\text{flat}.
\tag{18}
$$

The inward current obeys $D_+'+D_+^2=L_R$. Write its first column as $D_+f_R=(k\sqrt R-17/(4R))f_R+j_1/R+\cdots$, with $j_1$ transverse at leading order. Insert $f_R'=3\mathcal A_{\mathrm f}v_0/R+O_{\mathrm{graph}}(R^{-5/2})$. The transverse equation at order $R^{-1/2}$ is

$$
3k\mathcal A_{\mathrm f}v_0
=-6k\mathcal A_{\mathrm f}v_0
-(k+\Lambda)j_1
+3\Lambda\mathcal A_{\mathrm f}v_0.
\tag{19}
$$

Subtracting the first column of the full charge operator and dividing by two gives $\chi_1=(j_1-3\mathcal A_{\mathrm f}v_0)/2$, exactly as in (3). This is a coefficient calculation for the actual finite Hamiltonian jet. Equations (15)–(17) promote it to the full physical regular map with the stated $L^2$ remainder.

The lowering part of $\mathcal A_{\mathrm f}v_0$ has squared norm $1/128$ in the fast ground space. Its raising part has squared norm $289/128$, since the total squared norm is $145/64$. On those spaces $\Lambda$ equals zero and $\sqrt2k$, respectively. This proves the value of $C_\chi$ in (4), including the fast-ground contribution.

## Exact sixteen-row boundary flow

For each original real charge put $C_{\alpha,R}=B_{\alpha,R}+13/R$, and set $C_R=16^{-1}\sum_\alpha C_{\alpha,R}$ and $D_R=\mathcal N_{\mathrm{int},R}(0)+13/R$. Here $D_R$ denotes a boundary normal operator only in this section. In the fixed radial Hilbert space,

$$
Q_\alpha=-ia_\alpha(\partial_R-C_{\alpha,R}),
\qquad
\{a_\alpha,C_{\alpha,R}\}=0,
\qquad
H_{\mathrm{rad}}
=-\tfrac12\partial_R^2
+\tfrac12(C_{\alpha,R}'+C_{\alpha,R}^2).
\tag{20}
$$

Every row gives the same original Hamiltonian. Hence, with $F_R=16^{-1}\sum_\alpha(C_{\alpha,R}-C_R)^2\ge0$, the exact DN Riccati equation gives

$$
\boxed{
\beta_R'=\tfrac12F_R-C_R\beta_R-\beta_RC_R-2\beta_R^2.
}
\tag{21}
$$

Define the actual common-row residuals $r_{\alpha,R}=C_{\alpha,R}f_R-\ell_Rf_R-f_R'$ and their mean $\bar r_R$. They are flat in every required fixed graph norm. Differentiating the actual matching cost, retaining the sixteen-row variance, and completing the square gives

$$
\boxed{
\mathfrak b_R'+2\ell_R\mathfrak b_R
=-2\|\beta_Rf_R+\bar r_R/2\|^2
+\frac1{32}\sum_{\alpha=1}^{16}\|r_{\alpha,R}\|^2.
}
\tag{22}
$$

The $f_R'$ terms cancel exactly. No bound on $\|\beta_Rf_R\|$ is needed to pay the flat residual, because it remains inside the completed square. In particular there is no positive angular-leakage forcing on the right side.

Multiplication by $\tau_R^2$ and integration to infinity gives the exact weighted representation

$$
\mathfrak b_R
=\frac2{\tau_R^2}\int_R^\infty
\tau_s^2\|\beta_sf_s+\bar r_s/2\|^2\,ds
-\frac1{32\tau_R^2}\int_R^\infty
\tau_s^2\sum_\alpha\|r_{\alpha,s}\|^2\,ds.
\tag{23}
$$

The endpoint vanishes because $\mathfrak b_R\le C\sqrt R$ and $\tau_R$ decays exponentially. The last term is flat and has negative sign; it is not a new positive cost.

Adding back the exact capacity pole gives another closed physical identity:

$$
\boxed{
\mathscr K_R'
=\tfrac12F_R-C_R\mathscr K_R-\mathscr K_RC_R-2\mathscr K_R^2
-\tfrac12(N_Rt_R^*+t_RN_R^*).
}
\tag{24}
$$

The capacity-normalization terms cancel algebraically. Along $f_R$, the last term has size $O(A_R)$ by the paid complete-source relation and bounded critical coefficient. It is retained but flat in the invisible alternative. Completing the residual square as before therefore yields the scalar relation

$$
\kappa_R'
=-2\ell_R\kappa_R-2\kappa_R^2-2\|\chi_R\|^2
+\text{flat}.
\tag{25}
$$

Write $\ell_R=-k\sqrt R+15/(4R)+\ell_2R^{-5/2}+O(R^{-4})$ and use (2), (3), (17). At order $R^{-2}$, (25) gives $4=-2[k(\ell_2+c_2)+1+C_\chi]$. Thus $c_2=-\ell_2-(3+C_\chi)/k$, proving (4). This coefficient comparison can be performed by integrating (25) over one fixed natural layer; it does not differentiate the $O(R^{-4})$ scalar resolvent error.

## Sharp saturation law

Assume now the actual sustained condition $\mathfrak b_R=o(R^{-5/2})$. Equation (22), nonnegativity at the right endpoint of a natural layer, and the bounded ratio $\tau_s^2/\tau_R^2$ on that layer imply

$$
\int_R^{R+L/\sqrt R}\|\beta_sf_s\|^2\,ds
=o(R^{-5/2}).
\tag{26}
$$

Let $p_R=\langle f_R,w_R\rangle$ and $q_R=(1-P_{f_R})w_R$. The capacity decomposition gives exactly

$$
\kappa_R-\mathfrak b_R=\tfrac14|p_R|^2,
\qquad
\chi_R=(1-P_{f_R})\beta_Rf_R+\tfrac14\overline{p_R}\,q_R,
\qquad
\nu_R=\tfrac12\|q_R\|^2 .
\tag{27}
$$

In particular $|p_R|^2=4k\sqrt R+O(R^{-1})$. Equations (3), (26), and (27) determine the full layer integral: $\int\nu_s\,ds=(2C_\chi L/k+o(1))R^{-3}$. Thus the nonzero transverse regular current is canceled by the true capacity pole to the precision measured by (26). Both projections in (27) are onto the complement of the actual datum; no true-trace projection is substituted.

Finally, the exact [shape-flow identity](binary-capacity-shape-flow.md) gives $-A_R'/A_R=2(\kappa_R-\mathfrak b_R)+\nu_R$. Define $a_R=A_R/(\sqrt R\,\tau_R^2)$. Using (4) gives the actual next-order capacity equation

$$
\boxed{
(\log a_R)'
=\frac{2(3+C_\chi)}{k}R^{-5/2}
-\nu_R+2\mathfrak b_R+O(R^{-4}).
}
\tag{28}
$$

The sharp layer law can be summed over successive natural layers. Since $\nu_R\ge0$ and all the asymptotic errors are uniform at sufficiently large radii, it gives $\int_R^\infty\nu_s\,ds=(4C_\chi/(3k)+o(1))R^{-3/2}$. Also $\int_R^\infty\mathfrak b_s\,ds=o(R^{-3/2})$. Equation (28) therefore has an integrable logarithmic derivative, a finite positive limit $a_\infty$, and

$$
\log a_\infty-\log a_R
=\frac4kR^{-3/2}+o(R^{-3/2}).
\tag{29}
$$

This proves (5). The angular constant cancels; the remaining positive logarithmic increment is integrable and gives no contradiction to invisibility.

## Remaining global question

The complete regular error now lies below the requested matching scale, and the actual transverse and scalar coefficients at that scale are identified. The exact matching flow nevertheless has no positive forcing proportional to the leakage. Strong matching would require the explicit cancellation (27) and the sharp capacity asymptotic (5), and those requirements remain mutually compatible.

A positive $R^{-5/2}$ floor for the matching cost would need new global information preventing this pole cancellation. Neither the local sixteen-charge variance, the macroscopic open continuation, nor integration of the established shape flow provides that information. No amplitude-injectivity theorem or answer to the original finite-mass spectrum question is claimed.

## Provenance

The own-unit entry and published batch-94 note were reread in full. One focused helper derived the exact sixteen-row matching and regular-capacity flow; another developed the matched macroscopic open lift and its complete finite current. The route lead derived the improved normal-return bound from the actual ground virial cancellation, promoted the coefficients to the full regular DN map, and obtained the sharp leakage and normalized-capacity saturation law. The full source, actual fast-ground continuation, angular term, native sphere and raw/intrinsic lift remain. Only the affected interface was explored, and only this new note was written. No other unit, forum or AGENTS2.md was consulted; shared metadata and publication remain with the root. The Markdown style skill is applied.
