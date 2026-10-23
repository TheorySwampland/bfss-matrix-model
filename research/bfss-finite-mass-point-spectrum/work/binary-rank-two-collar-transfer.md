# Rank-two reconstruction and the moving collar

**Batch 79 update.** The [quantitative invisible-kernel theorem](binary-invisible-logarithmic-decay.md) upgrades the zero-amplitude all-moment conclusion to a uniform positive logarithmic-squared exponential weight, including ordinary derivative bounds and finite-word physical collar consequences. The complete normal boundary response and amplitude injectivity remain open.

## Result

Every actual physical $SU(2)$ common zero mode has every position moment strictly below nine. This improves the previously available moments below five for the **whole** rank-two state. Its component normal to the actual intrinsic pair column has every position moment below twelve. Consequently the accepted strong pair-coefficient asymptotic gives a full physical expansion, with a remainder of finite moment $q$ for every $9<q<19/2$.

The improvement also pays a concrete $SU(3)$ moving-collar mismatch. The coarse first-child-jet fast column and the complete three-singleton column need not be close as $R\to\infty$ on $|U|\asymp\delta R$. Even on a commuting collinear background their uncorrected fast-charge difference can have size $c\delta^2\sqrt R$. The actual rank-two child tail nevertheless makes this error summable in the quadratic-amplitude test: the required inequality is $p_0+2s>12$, where $p_0<5$ is a parent moment and $s<9/2$ is now an available child norm weight.

This is a result about the complete physical rank-two reconstruction and raw physical $SU(3)$ collar tests. It does not identify a common fast kernel on a noncommuting child, remove the full nonlocal Schur forcing, or prove a nonzero amplitude. No corresponding whole-state moment improvement at arbitrary rank is asserted.

A further consequence of the same actual interface is that $A_2=0$ implies **every finite polynomial physical position moment**. Exact singlet symmetry removes the higher-multipole endpoints from the radial coefficient inversion, and (10) then gains three whole-state moments at each step. This still leaves a normal inner-boundary uniqueness problem before injectivity can be concluded.

## Actual pair projection

Let $\Omega\in\mathcal Z_2$ be an actual physical common zero mode. Its normalization is arbitrary. Let $\rho$ be the physical rank-two radius, and use the canonical relative center $C\in\mathbb R^9$. Take the intrinsic pair column of [the actual amplitude definition](binary-smoothed-channel-amplitude.md), equation (3a), at child rank one. The first child jet and the child dilation are then absent.

Denote its physical realization by $E$, including the orbit-density unitary, fermion action, honest Weyl convention, and normalized physical fast cutoff. It is a fiber isometry on the intrinsic tube. Extend its physical projection by zero outside that tube:

$$
E^*E=I,\qquad P=EE^*,\qquad
a=E^*\Omega,\qquad n=(1-P)\Omega.
\tag{1}
$$

The cutoff has a fixed margin inside a larger physical tube. Its fast tails are Gaussian. The intrinsic construction uses the fast bundle over $S^8$ and does not choose a nonexistent global tangent frame. The binary double cover is restricted by its actual Weyl action.

For a fixed enlarged physical shell $\widetilde A_R=\{cR\le\rho\le CR\}$, put

$$
m_R=\|\mathbf1_{\widetilde A_R}\Omega\|^2.
\tag{2}
$$

All shell enlargements below have fixed finite overlap. The existing coefficient theorem gives

$$
\begin{aligned}
&\int\langle C\rangle^p|a(C)|^2\,dC<\infty
&&\text{for every }p<9,\\
&a(C)=A_2|C|^{-9}Y_*(C/|C|)+w(C),\qquad
\int_{|C|>C_0}|C|^q|w(C)|^2\,dC<\infty
&&\text{for }9<q<19/2.
\end{aligned}
\tag{3}
$$

Here $Y_*$ is the unit quadrupole singlet of [the full-module kernel calculation](binary-quadrupole-kernel.md). The coefficient result is [the strong conclusion](binary-weak-channel-asymptotic.md), equations (35)–(38). At rank two its child is scalar, so its hypotheses introduce no unknown child moment. The scalar $A_2$ is allowed to vanish.

## Shell capture with the full map

Choose a smooth physical radial multiplier $\zeta_R$ supported on an enlarged shell and equal to one on $A_R$. Put $u_R=\zeta_R\Omega$. The exact zero equation and scalar IMS give

$$
Q_{2,\alpha}u_R=[Q_{2,\alpha},\zeta_R]\Omega,
\qquad
q_2[u_R]\le C R^{-2}m_R.
\tag{4}
$$

The physical Yukawa lower bound $Y_2\ge-C\rho$, together with the nonnegative bosonic potential, also gives the ordinary local graph budget

$$
\|\nabla u_R\|^2+
\|V_{B,2}^{1/2}u_R\|^2
\le C R m_R.
\tag{5}
$$

The derivative is the native physical derivative before its exact gauge-slice transport. Thus (5) supplies the coordinate-flow derivative used below; it is not inferred from a position moment alone.

Use the complete fixed-rank extraction $F=\mathcal A V$ of [the child-frame construction](ancestor-adapted-frame.md), with a fixed admissible core radius. Its core vanishes on $u_R$ for large $R$. At rank two every retained block is scalar. The common band is therefore the actual single-pair Gaussian/sea line, and its common-band cutoff equals one on that line. The complete $\mathcal A$ still includes its original fast gate, auxiliary collar, phase, slice unitary and positive half-density.

Apply [forced child capture](forced-child-fast-source.md) with $g_\alpha=[Q_{2,\alpha},\zeta_R]\Omega$ and zero energy. Equations (4)–(5) and $\|\rho g_\alpha\|\le C\sqrt{m_R}$ give

$$
\begin{aligned}
\|\rho^{3/2}(1-F^*F)u_R\|&\le C\sqrt{m_R},\\
\|(1-F^*F)u_R\|&\le C R^{-3/2}\sqrt{m_R}.
\end{aligned}
\tag{6}
$$

The second line uses the actual support relation between a physical shell and its analyzed slow shell. In the gated slice, $\rho^2=B^2+|z|^2$ with $|z|\le2$. Analysis and synthesis preserve a fixed enlargement of the shell. Outside the retained tubes the complete discard is part of (6).

The constant in (6) is independent of $R$. In particular the forcing norm is paid once through the quadratic partition budget, without multiplying it by a number of charts.

## Physical chart comparison

At a scalar retained background, every single-pair fast section becomes the intrinsic section after the exact linear fast-coordinate identification and its density and fermion action. The remaining nonlinear physical gauge map has the structure supplied by [intrinsic chart comparison](binary-intrinsic-channel-gluing.md), equations (6)–(8):

$$
\delta C=O(|z|^2/R),\qquad
\delta z=O(|z|^3/R^2),\qquad
\text{spin mixing}=O(|z|/R).
\tag{7}
$$

All linear identifications are made before using (7). On the Gaussian scale, $z=O(R^{-1/2})$. The spin/amplitude row has norm $O(R^{-3/2})$. The center shift costs $O(R^{-2})\|\nabla u_R\|$, hence also $O(R^{-3/2})\sqrt{m_R}$ by (5). The nonlinear fast shift and half-density correction are smaller. The fixed original gate and the broader intrinsic gate differ only on a Gaussian tail. The original scalar axis factors differ from their zero-fast restrictions by $O(|z|^2/R^2)$ on this rank-two tube.

These are estimates for the actual integral kernels. Taylor's formula is applied along the genuine coordinate diffeomorphism, whose Jacobian is uniformly bounded on the enlarged tube. Cauchy–Schwarz in the fast variable uses its normalized Gaussian moments. No value of a physical wavefunction is substituted at a formal shifted coordinate.

Let $a_j^\infty$ denote the zero-fast scalar partition, with its original label measure, and let $W_j$ be its honest retained frame/Weyl identification. Analysis therefore gives

$$
\begin{aligned}
(Fu_R)_j&=a_j^\infty W_j(\zeta_R^C a)+\epsilon_{R,j},\\
\sum_j\|\epsilon_{R,j}\|^2&\le C R^{-3}m_R,
\qquad \sum_j|a_j^\infty|^2=1.
\end{aligned}
\tag{8}
$$

Here $\zeta_R^C$ is the center restriction of the same radial cutoff; changing the physical radius to the center radius has an additional $O(R^{-3})$ Gaussian error. All coefficients are restricted to a fixed enlarged center annulus.

The comparison also holds for synthesis. The required retained derivative bound is obtained by differentiating the actual Gaussian row: its parameter derivative is an $O(R^{-1})$ Gaussian-polynomial row, while the derivative of the physical input is bounded by (5). Thus, for the retained coefficients used in this comparison,

$$
\|p_C\eta_R\|\le C R^{1/2}\sqrt{m_R}.
\tag{9}
$$

The center shift in synthesis consequently has the same $R^{-3/2}$ cost. Summing the scalar factors on the common physical output uses the exact last identity in (8), with the complete coordinate and Weyl transports retained. Equations (6)–(9), with nested radial cutoffs, prove

$$
\boxed{
\begin{aligned}
\|\mathbf1_{A_R}\Omega\|^2
&\le C\|\mathbf1_{\widetilde A_R^C}a\|^2+C R^{-3}m_R,\\
\|\mathbf1_{A_R}n\|
&\le C R^{-3/2}\sqrt{m_R}.
\end{aligned}}
\tag{10}
$$

The second line compares the actual intrinsic projection with the complete physical reconstruction. It includes the part of the physical state outside its tube. It is stronger than agreement of vacua only at a commuting point.

## Whole-state moment and expansion

Initially $\sum_RR^p m_R<\infty$ for every $p<5$. Multiply the first line of (10) by $R^p$ and sum over dyadic shells. The first term is finite for $p<9$ by (3); the second is finite whenever the existing physical moment $p-3$ is finite. The first application gives every physical moment below eight. Applying the same unchanged inequality again gives

$$
\boxed{
\int\langle\rho\rangle^p|\Omega|^2<\infty
\quad(p<9),\qquad
\int\langle\rho\rangle^p|n|^2<\infty
\quad(p<12).
}
\tag{11}
$$

The second conclusion follows from the second line of (10) and the first conclusion. This is a weighted summation, rather than an absorption of an unproved tail norm. Finite-dimensionality of the full zero kernel, already proved in [the full-kernel observation](binary-full-kernel-observation.md), makes these bounds uniform over its unit sphere at this fixed rank.

The actual lift preserves each fixed position weight because physical and center radii are comparable on its gated support. Combining (1), (3) and (11) gives

$$
\boxed{
\Omega
=E\!\left[A_2|C|^{-9}Y_*(C/|C|)\right]+\mathcal R,
\qquad
\int_{\rho>\rho_0}\rho^q|\mathcal R|^2<\infty,
\quad 9<q<19/2.
}
\tag{12}
$$

The homogeneous center term is smoothly completed inside a fixed radius. This is the full physical rank-two state, not just one extracted coefficient. The fast profile in the leading term is its exact normalized physical column $E$.

With that completion fixed, $A_2:\mathcal Z_2\to\mathbb C$ and the remainder in (12) are linear maps. Finite-dimensionality therefore gives a bound $\|\langle\rho\rangle^{q/2}\mathcal R\|\le C_q\|\Omega\|$ on the entire zero kernel for every $9<q<19/2$, as well as the fixed-rank uniform bounds in (11). No assumption that $\dim\mathcal Z_2=1$ is made.

In particular,

$$
\boxed{
A_2=0
\quad\Longleftrightarrow\quad
\int\langle\rho\rangle^9|\Omega|^2<\infty
\quad\Longleftrightarrow\quad
\Omega\text{ has some position moment strictly above nine}.
}
\tag{13}
$$

For the forward implication use (12). For the converse, weighted contraction of $E^*$ would give a finite ninth center moment for $a$, contradicting (3) when $A_2\ne0$. This criterion does not prove $A_2\ne0$ for a nonzero zero mode.

## A concrete fast mismatch

The stronger child tail must not be confused with exact coarse/refined fast agreement. Consider a collinear commuting $SU(3)$ background, where the two outer pair frequencies are $r(1+\varepsilon)$ and $r(1-\varepsilon)$, with fixed small nonzero $\varepsilon\asymp\delta$. Each pair has $d=16$ real transverse bosonic coordinates. The sea is constant along this collinear positive-frequency variation.

In variables scaled by $\sqrt r$, put $D=|x_+|^2-|x_-|^2$, and write $J_0$ for the normalized central product Gaussian and sea. After the complete linear fast identification, the exact commuting outer column and the normalized first-jet reference are

$$
\begin{aligned}
J_{\rm ex}(\varepsilon)
&=(1-\varepsilon^2)^{d/4}
 e^{-\varepsilon D/2}J_0,\\
J_{\rm ref}(\varepsilon)
&=\frac{(1-\varepsilon D/2)J_0}
 {\sqrt{1+d\varepsilon^2/4}}.
\end{aligned}
\tag{14}
$$

Since $\langle D^2\rangle_{J_0}=d$ and $\langle D^3\rangle_{J_0}=0$,

$$
J_{\rm ex}-J_{\rm ref}
=\frac{\varepsilon^2}{8}(D^2-d)J_0+O(\varepsilon^3),
\qquad
\|(D^2-d)J_0\|^2=2d^2+6d>0.
\tag{15}
$$

The leading difference is orthogonal to both the central column and its first jet. The actual commuting fast Hamiltonian has a gap comparable to $r$. For each frozen charge $E_\alpha(\varepsilon)$, whose square is that Hamiltonian, it follows that

$$
\boxed{
c\varepsilon^2\sqrt r
\le\|E_\alpha(\varepsilon)J_{\rm ref}(\varepsilon)\|
\le C\varepsilon^2\sqrt r.
}
\tag{16}
$$

The bounds hold for sufficiently small fixed $|\varepsilon|>0$. The Gaussian fast cutoffs alter them exponentially. In the actual simultaneous three-center physical lift, the remaining gauge, density and interaction terms have smaller orders on a fixed scaled compact profile; the complete linear maps precede this calculation. Thus the first-jet target alone has an actual unsuppressed $\sqrt R$ fast-charge mismatch on this collar.

This example uses a commuting background to exhibit a specific mismatch. It supplies no joint-kernel assertion for a noncommuting retained child. There the accepted common lowest band of the averaged fast square remains the valid extraction.

## Actual rank-three collar budget

Now let $\Omega\in\mathcal Z_2$ be the actual child in an $SU(3)$ binary channel. On a physical parent shell $|C|\asymp R$, take a smooth child-collar multiplier supported in $c\delta R\le\rho_{\rm child}\le C\delta R$, with derivatives $O(R^{-1})$. Let $m_R^{\rm child}$ be the child mass on a fixed enlarged shell. Equation (11) implies

$$
\sqrt{m_R^{\rm child}}=o(R^{-s})
\quad\text{for every }s<9/2.
\tag{17}
$$

There are two concrete compact physical collar lifts of a normalized center test $\varphi_R(C)=R^{-9/2}\varphi(C/R)$: the coarse intrinsic first-jet column acting on the localized full $\Omega$, and actual rank-two child analysis $F_2$ followed by simultaneous three-singleton synthesis. The rank-two core is off on this collar, and its actual analysis coefficients are related to $a$ by (8). Both constructions retain their original fast cutoffs, physical half-densities, fermions, and honest Weyl action. Use the exact [simultaneous lift](three-center-channel.md), equations (6)–(12), on the latter side, with its finite regular overlap cover, retained Jacobi/Weyl transports, and physical chart partition. Its pair separations are all at least $c_\delta R$ on this collar.

Call these lifts $v_{R,\rm c}(\varphi)$ and $v_{R,\rm f}(\varphi)$. Native local IMS for the child supplies (5) with $m_R^{\rm child}$. Differentiating its actual Gaussian row supplies (9) for the fine coefficient. The complete physical coarse charge consists of bounded slow-coordinate transformations of that kinetic/potential budget and fast terms of size at most $C\sqrt R$; the actual fine column has its accepted normal row and column estimates. Consequently both lifts satisfy

$$
\begin{aligned}
\|v_{R,\bullet}(\varphi)\|
&\le C\sqrt{m_R^{\rm child}}\,\|\varphi\|_{H^1},\\
\|Q_{3,\alpha}v_{R,\bullet}(\varphi)\|
&\le C R^{1/2}\sqrt{m_R^{\rm child}}\,
\|\varphi\|_{H^1},\qquad \bullet\in\{{\rm c},{\rm f}\}.
\end{aligned}
\tag{18}
$$

Every derivative of the collar and center cutoff is included. The fast gates have a Gaussian tail, and their exact commutators are included as well. Equation (18) therefore bounds the actual difference $\Delta T_R=v_{R,\rm c}-v_{R,\rm f}$ by $o(R^{-s})$, and its charge by $o(R^{1/2-s})\|\varphi\|_{H^1}$. A scalar partition derivative times $\Delta T_R$ has the smaller size $o(R^{-1-s})$. These statements require no identification of the fast kernels.

For an actual parent zero mode with enlarged shell mass $M_R$ and finite moment $p_0<5$, any raw collar contribution bounded by the complete charge norm in (18) has paired size

$$
o(R^{1/2-s})\sqrt{M_R}\,\|\varphi\|_{H^1}.
\tag{19}
$$

For the quadratic-amplitude test, the center input is $D_\alpha(\vartheta(C/R)Z(C))$, where $Z$ is homogeneous harmonic of degree two. Its normalized-shell factor is $R^{11/2}$, as in [the amplitude calculation](binary-smoothed-channel-amplitude.md), equation (7). Thus the absolute collar budget is

$$
o(R^{6-s})\sqrt{M_R}.
\tag{20}
$$

Write $b_R=R^{p_0/2}\sqrt{M_R}\in\ell^2$. Cauchy–Schwarz over dyadic shells proves summability whenever

$$
\boxed{
p_0+2s>12,
\qquad
\delta_{\rm collar}=\frac{p_0+2s-12}{2}>0.
}
\tag{21}
$$

The resulting tail is $o(R^{-\delta_{\rm collar}})$. The available ranges $p_0<5$ and $s<9/2$ allow every $\delta_{\rm collar}<1$. Even the first bootstrap to child moments below eight permits a positive exponent. Thus the concrete mismatch (16) is harmless for this raw physical quadratic collar pairing at rank three.

This last assertion does not commute a child position weight through the normal Schur projection or its inverse. Those operators can spread center and child support, as retained in [the forced-boundary identity](binary-forced-boundary-moment.md). Nor does it equate a coefficient with a full refined parent state. At rank two the whole exterior retained module is the same full $256$-component pair coefficient in (3). At larger rank a selected child-zero projection omits interacting child continuum and other retained components, so the first line of (10) is unavailable from those selected coefficients. The full noncompact bulk forcing, general-rank coarse/refined transport, and nonvanishing or injectivity of the amplitude remain unresolved.

## Zero-amplitude bootstrap

The singlet property gives the exact angular shape $a(r\omega)=u(r)Y_*(\omega)$ at every exterior radius, as proved in [the angular constraint](binary-child-kernel-transport.md), equations (22)–(23). Put $t=\log r$ and $b(t)=r^9u(r)$. For any one charge row,

$$
D_\alpha a=r^{-10}b'(t)k_\alpha(\omega),
\qquad \|k_\alpha\|_{L^2(S^8)}^2=\frac12.
\tag{22}
$$

Fix $2<s<9/4$. The already proved [one-derivative interface](binary-low-test-regularity.md), equation (24), is a shell estimate before any parent moment is inserted. At rank two its child is scalar. Thus it remains valid with the actual improved parent shell mass:

$$
\delta_R:=\|R^{11/2}(D_\alpha a)(R\,\cdot)\|_{H^{-1}}
\le\varepsilon_RR^{-s}\sqrt{m_R},\qquad
\varepsilon_R\longrightarrow0.
\tag{23}
$$

If the full physical state has a finite $p$th moment, (23) gives $\sum_RR^q\delta_R^2<\infty$ for $q\le p+2s$. No new parametrix, higher source derivative, or change of the normal inverse is used.

For completeness, the required radial inversion has only the endpoint $q=9$. Fixed-annulus radial duality in (22) gives

$$
h_j:=\|b'\|_{H^{-1}(I_j^+)}
\le C R_j^{9/2}\delta_{R_j},
\qquad
\sum_j R_j^{q-9}h_j^2<\infty,
\quad R_j=2^j,
\tag{24}
$$

where $I_j$ has fixed length in $t$ and $I_j^+$ is a fixed enlargement. Smooth radial and angular multipliers have uniformly bounded norms on these intervals. The elementary one-dimensional negative-Sobolev Poincaré inequality bounds $b$ minus its interval mean by $Ch_j$ in $L^2(I_j)$. It also bounds successive means' difference by $C(h_j+h_{j+1})$, using overlapping enlarged intervals.

The previously established strong annular limit identifies those means' limit as $A_2$. If $A_2=0$, each mean is the negative sum of its future increments. For $q>9$, the geometric kernel $2^{-(q-9)k/2}$ is summable. Weighted discrete Young's inequality therefore proves

$$
\boxed{
\sum_j R_j^{q-9}\|b\|_{L^2(I_j)}^2<\infty,
\qquad
\int_{r>r_0}r^q|a|^2\,dC<\infty
\quad(q>9).
}
\tag{25}
$$

This argument retains the inner-boundary information through the actual constant $A_2$. It never extends the exterior coefficient by zero or drops its cutoff commutator. At $q=9$ the geometric inverse is unavailable; the strict inequality is necessary for this proof. There are no further multipole thresholds because the exact angular sector in (22) contains only this one radial coefficient.

Combining (23)–(25) with (10) now gives a repeatable gain: a physical moment $p$ supplies coefficient moments through $p+2s$ and normal moments through $p+3$. Since $2s>4$, the normal estimate is the limiting one. Starting from every $p<9$, the whole state consequently has every moment below twelve, then below fifteen, and so on. In particular,

$$
\boxed{
\ker A_2
=\left\{\Omega\in\mathcal Z_2:
\int\langle\rho\rangle^p|\Omega|^2<\infty
\text{ for every finite }p\ge0\right\}.
}
\tag{26}
$$

Each weighted norm is uniformly bounded on the unit sphere of $\ker A_2$ at this fixed rank, by finite-dimensionality. Equation (26) is a position-moment statement; no exponential decay or derivative-Schwartz assertion is needed.

The remaining uniqueness issue is concrete. In the actual localized normal Dirichlet realization of [the forced-boundary note](binary-forced-boundary-moment.md), keep the complete physical cutoff $\chi$, including its inner and fast boundaries. Write $x=\chi\Omega$, $\mathsf Q=1-EE^*$, $h=E^*x$, $\mathsf D=\mathsf QH_2\mathsf Q$, $\mathsf B=\mathsf QH_2E$, and $g=[H_2,\chi]\Omega$ in its form-dual meaning. The exact normal reconstruction and Schur equation are

$$
\begin{aligned}
\mathsf Qx
&=-\mathsf D^{-1}\mathsf B h+
\mathsf D^{-1}\mathsf Qg,\\
\mathsf Fh&=\Gamma^*g,
\qquad
\mathsf F=E^*H_2E-\mathsf B^*\mathsf D^{-1}\mathsf B,
\qquad \Gamma=E-\mathsf D^{-1}\mathsf B.
\end{aligned}
\tag{27}
$$

All cutoff commutators and the nonlocal normal inverse remain present. The condition $A_2=0$ removes the radial homogeneous constant; it does not set $g$ or the closed normal response in (27) to zero. The present argument provides no estimate controlling those complete boundary data by $|A_2|$. Consequently (26) does not prove that a rapidly decaying physical zero mode vanishes, and injectivity remains open.

## Provenance

The unit entry was reread in full for batch 78. Only this research unit was used; the forum is closed and no partner is available. The Markdown style skill is applied. The one focused helper derived the shell reconstruction transfer and its physical graph budget, and confirmed the final radial bootstrap; this note combines those arguments with the explicit collinear mismatch and the actual collar summation. The accepted fast capture, physical slice maps and coefficient asymptotic were used without a new audit. Only this new owned note is written. The new conclusions remain pending independent review.
