# Quartic forced physical response

Date: 2026-10-16. Batch: 046. Status: a specified compact source forces a nonzero normal escape-boundary response for every actual subsequential BFSS generalized-resolvent limit. A finite collection of compact physical probes detects this response, with a strictly positive high-energy lower bound at fixed nonreal energy. The limiting response has a quantitative tail on every sufficiently distant normal annulus. The physical reflected component remains undetermined; no self-adjoint normal extension is chosen. The deduction awaits independent review.

The unit [ENTRY](../ENTRY.md) was read in full. Inputs are the actual [maximal-domain packet](quartic-escape-maximal-domain.md), the [compact-source defect](quartic-compact-source-defect.md), and the [physical generalized-resolvent limit](compact-core-spectral-limit.md). The companion [physical boundary detector](quartic-physical-boundary-detector.md) gives the concrete forced-tail extraction. The selected occupation/superspin/carrier case is treated by the [selected escape flux](selected-quartic-escape-flux.md). All normal operators retain the 45 coordinates and complete linear Clifford matrix.

## Physical contraction

First work in the complete inherited $\Lambda=(10,10,10,0)$ normal sector, with canonical-conjugation sign minus and either fixed half-return character. Let $S$ be the closure of its compact smooth normal expression. Write

$$
T_h=E(P_h-1),\qquad E=h^{-4/3},\qquad
R_h(z)=(T_h-z)^{-1},\qquad z=x+i\eta,\quad\eta>0.
\tag{1}
$$

The physical operator $EP_h$ is unitarily equivalent to the original BFSS Hamiltonian. The accepted compact-profile transfer supplies $I_h$ with asymptotic inner-product preservation and
$T_hI_h\psi-I_hS\psi\to0$ for each fixed compact profile. Every fast sequence has a subsequence with a compressed generalized-resolvent limit $G(z)$ satisfying

$$
G(z)(S-z)=I,\qquad (S^*-z)G(z)=I,
\qquad \|G(z)\|\le\eta^{-1}.
\tag{2}
$$

There is a further constraint inherited from the actual physical resolvent:

$$
\boxed{\operatorname{Im}G(z)-\eta G(z)^*G(z)\ge0.}
\tag{3}
$$

Indeed the exact physical identity is
$\|R_h(z)I_hf\|^2=\eta^{-1}\operatorname{Im}\langle I_hf,R_h(z)I_hf\rangle$.
Project the physical response onto any finite span of transferred compact normal profiles, take the fixed-profile limit, and then exhaust a dense normal set. The resulting norm inequality is (3). Thus no assertion that the physical resolvent stays entirely within the normal-profile subspace is needed.

Define

$$
C(z)=I+2i\eta G(z),\qquad
\mathcal N_z=\ker(S^*-z).
$$

By (3), $C(z)$ is a contraction. On the closed range of $S-z$ it is the known minimal Cayley isometry

$$
C(z)(S-z)\psi=(S-\overline z)\psi.
$$

A contraction which is isometric on a closed subspace maps its orthogonal complement orthogonally to the image of that subspace. Consequently

$$
\boxed{
C(z)=V_{\min}(z)\oplus C_{\mathrm{phys}}(z),
\qquad
C_{\mathrm{phys}}(z):\mathcal N_{\overline z}\to\mathcal N_z,
\qquad \|C_{\mathrm{phys}}(z)\|\le1.
}
\tag{4}
$$

The orthogonal decompositions in (4) are
$\operatorname{Ran}(S-z)\oplus\mathcal N_{\overline z}$ on the input and
$\operatorname{Ran}(S-\overline z)\oplus\mathcal N_z$ on the output. Equation (4) defines the boundary parameter selected by the actual physical subsequence; it does not evaluate that parameter or choose it in advance.

For $f=f_0+f_-$ in the input decomposition, the response has the exact von Neumann form

$$
G(z)f=(S-z)^{-1}_{\operatorname{Ran}(S-z)}f_0
+\frac{C_{\mathrm{phys}}(z)f_-}{2i\eta}
-\frac{f_-}{2i\eta}.
\tag{5}
$$

The last term is its $\mathcal N_{\overline z}$ component and is forced by the source. The $\mathcal N_z$ component is the reflected part controlled by (4). These are graph-domain components; no Hilbert orthogonality between the two deficiency spaces is asserted.

There is also an exact interpretation of the contraction defect. Put

$$
\ell_f(z)=\eta^{-1}\operatorname{Im}\langle f,G(z)f\rangle
-\|G(z)f\|^2\ge0.
$$

Then

$$
\boxed{
\ell_f(z)=\frac{\|f_-\|^2-
\|C_{\mathrm{phys}}(z)f_-\|^2}{4\eta^2}.
}
\tag{6}
$$

For a compact source, the left side is the norm left outside an exhausting family of compact normal-profile spans in the physical resolvent limit. The same quadratic expression extends continuously to other normal sources. It vanishes for an ordinary self-adjoint extension acting entirely in the normal Hilbert space. The present construction does not prove that it is positive for the BFSS limit.

## Forced boundary response

Let $u\in D(S^*)$ be the explicit outgoing packet. Its full Green form and tails obey

$$
\begin{aligned}
\mathcal B(u,u)&:=\langle u,S^*u\rangle-
\langle S^*u,u\rangle=-i\mathfrak f,\qquad\mathfrak f>0,\\
\|\mathbf1_{r>R}u\|+\|\mathbf1_{r>R}S^*u\|&\le C_uR^{-1/2}.
\end{aligned}
\tag{7}
$$

For the normalized initial transverse section, $\mathfrak f=1/\sqrt{21}$. Define the square-integrable source and response

$$
f=(S^*-z)u,\qquad w=G(z)f,
\qquad n=u-w\in\mathcal N_z,
$$

and let

$$
q_f=\operatorname{Im}\langle f,G(z)f\rangle-
\eta\|G(z)f\|^2\ge0.
$$

The actual physical condition (3), rather than any chosen normal boundary condition, implies

$$
\boxed{
\operatorname{Im}\mathcal B(u,G(z)f)
=-\frac{\mathfrak f}{2}-q_f-\eta\|u-G(z)f\|^2
\le-\frac{\mathfrak f}{2}.
}
\tag{8}
$$

To verify the equality, $\mathcal B(w,w)=-2iq_f$ follows from $(S^*-z)w=f$, while $\mathcal B(n,n)=2i\eta\|n\|^2$. Expand $\mathcal B(u,u)$ with $u=w+n$ and use
$\mathcal B(w,n)=-\overline{\mathcal B(n,w)}$. This gives (8) with the stated sign.

Thus every physically allowed generalized-resolvent limit responds nontrivially to this source in the outgoing boundary direction. This is stronger than merely showing a nonzero deficiency space. It does not force a nonzero net outgoing flux of $w$: the reflected component can still balance its outgoing component.

## Fixed compact source

Use the invariant radial cutoff $\zeta_R$ from the packet construction and set

$$
f_R=\zeta_R(S^*-z)u\in\mathcal D,
\qquad \delta_R=\|f-f_R\|\le C_{u,z}R^{-1/2}.
\tag{9}
$$

Put $g=(S^*-\overline z)u$. For any source $a$,

$$
\mathcal B(u,G(z)a)=\langle u,a\rangle-
\langle g,G(z)a\rangle.
\tag{10}
$$

It follows that replacing $f$ by the compact $f_R$ changes (8) by at most

$$
A_z\delta_R,\qquad A_z=\|u\|+\eta^{-1}\|g\|.
$$

Choose one fixed $R_0$ so large that $A_z\delta_{R_0}\le\mathfrak f/8$, and thereafter keep

$$
f_*=f_{R_0}
\tag{11}
$$

fixed while $h\to0$. For every actual generalized-resolvent limit,

$$
\boxed{
\operatorname{Im}\mathcal B(u,G(z)f_*)
\le-\frac{3\mathfrak f}{8}.
}
\tag{12}
$$

All constants in this source construction come from the fixed exact transport packet and its proved tail estimates. No unknown inverse norm occurs in selecting $R_0$ beyond the physical bound $\eta^{-1}$.

## Compact physical measurement

For a second, independently chosen detector radius $L$, define

$$
p_L=\zeta_Lu,\qquad q_L=\zeta_Lg,\qquad
j_L=[K,\zeta_L]u.
\tag{13}
$$

These are compact smooth normal profiles. The two bounded probes $p_L,q_L$ give

$$
\beta_L(z;f_*)=\langle p_L,f_*\rangle-
\langle q_L,G(z)f_*\rangle
=\langle j_L,G(z)f_*\rangle.
\tag{14}
$$

The last equality is Green's identity with the compact test $p_L$. The detector error is uniformly bounded over all actual limits by

$$
\left|\beta_L-\mathcal B(u,G(z)f_*)\right|
\le\left(\|(1-\zeta_L)u\|+
\eta^{-1}\|(1-\zeta_L)g\|\right)\|f_*\|
\le C_{u,z,f_*}L^{-1/2}.
\tag{15}
$$

Choose $L_0>2R_0$ so that this error is at most $\mathfrak f/8$. Equations (12)–(15) imply, for every $L\ge L_0$ and every actual subsequential limit,

$$
\boxed{\operatorname{Im}\beta_L(z;f_*)\le-\mathfrak f/4.}
\tag{16}
$$

Now use only actual physical compact sources and the actual BFSS resolvent:

$$
\beta_{h,L}(z)=
\langle I_hp_L,I_hf_*\rangle-
\langle I_hq_L,R_h(z)I_hf_*\rangle.
\tag{17}
$$

Every subsequence of these fixed-profile matrix elements has a further limit of the form (14). Therefore the bound is valid for the full high-energy family:

$$
\boxed{
\limsup_{h\downarrow0}\operatorname{Im}\beta_{h,L}(z)
\le-\mathfrak f/4,
\qquad L\ge L_0\text{ fixed}.
}
\tag{18}
$$

In particular, the left side of (17) has magnitude at least $\mathfrak f/8$ for all sufficiently small $h$. The construction gives a uniform nonzero physical response for a specified compact source, even if the physical boundary parameter has no unique subsequential limit.

The same quantity is a physical shell-probe matrix element. The compact transfer and exact physical resolvent identity give

$$
\beta_{h,L}(z)
=\langle I_hj_L,R_h(z)I_hf_*\rangle+o_{L}(1).
\tag{19}
$$

Indeed $(T_h-\overline z)I_hp_L=I_hq_L+I_hj_L+o_L(1)$. Formula (19) is useful for interpretation; (17) uses probe norms bounded uniformly as $L\to\infty$ and is the more stable way to compute the detector.

## Response tail

For the fixed-ratio radial cutoff, the explicit packet calculation gives

$$
\|j_L\|\le C_u\sqrt L,
\qquad
\operatorname{supp}j_L\subset
\{L<r<2L\}\cap\operatorname{supp}u.
\tag{20}
$$

The leading squared norm is proportional to
$L\|v\|^2\int_1^2s^2|\zeta'(s)|^2ds/21$; lower transport and tube-cutoff terms are smaller. From (14), (16), and Cauchy–Schwarz,

$$
\boxed{
\|\mathbf1_{\{L<r<2L\}\cap\mathrm{tube}}G(z)f_*\|
\ge\frac{\mathfrak f}{4C_u\sqrt L},
\qquad L\ge L_0.
}
\tag{21}
$$

This lower bound holds for every actual normal response limit. In particular that response is not compactly supported and does not have an annulus tail $o(L^{-1/2})$ in this escape tube. For the physical response itself, (18)–(20) give a nonzero projection onto the transferred shell probe $I_hj_L$, of size at least $cL^{-1/2}$ in the fixed-$L$ high-energy limit. This last statement concerns a concrete transferred probe; it does not identify its support with a simple physical configuration-space annulus.

The order of limits matters. Here the source radius $R_0$ is fixed, then each detector radius $L$ is fixed before $h\to0$. No uniform estimate for a growing $L=L_h$ or a decreasing $\eta=\eta_h$ is obtained.

## Selected complete-frame quotient

Let $A_0$ be one nonzero leading occupation/superspin/carrier selection of the actual fixed high-angular compact profile, and let

$$
S_A=\overline{\left[A_0\psi\mapsto A_0K\psi\right]},
\qquad \mathcal H_A=\overline{A_0\mathcal D}.
\tag{22}
$$

The selected escape-flux construction supplies an actual $u_A\in D(S_A^*)$ with
$\mathcal B_A(u_A,u_A)=-i\mathfrak f_A$, $\mathfrak f_A>0$, and the same $R^{-1/2}$ tail bounds. It uses $W=A_0^*A_0$, its exact compact-domain commutation with $K$, and a nonzero selected transverse polynomial jet. It does not identify this quotient with an unprojected local differential operator. For this particular polynomial the fourth-jet refinement gives
$\mathfrak f_A=c_J\|A_0\phi\|^2/\sqrt{21}$, where $c_J>0$ is the explicit ratio of two scalar polynomial integrals in that note.

Equations (3)–(19) apply verbatim in $\mathcal H_A$, using the actual selected compact transfer and $u_A$. Thus the corresponding new compact selected source has a uniformly nonzero actual physical shell-probe response. The source is represented by $A_0\zeta_{R_0}(K-z)u$; its physical realization uses the denominator-cleared $A_h$ acting on the corrected compact transfer. The shell response is measured by the actual compact probes corresponding to $A_0[K,\zeta_L]u$. This formulation requires no configuration-space localization for an abstract quotient.

The actual frame chooses among finitely many such maps, with $\|A_0\phi\|$ uniformly bounded below. The fourth-jet packet $u$ can be chosen before that finite selection. The displayed flux bound, the maximum of the finitely many operator norms $\|A_0\|$, and the common unselected tail estimates therefore permit the same $R_0,L_0$ and a common positive response bound for every selected index. Passing to a fixed-index subsequence proves (18) for a frame choice that varies with $h$ as well. The resulting selected compact sources have norms bounded above and below, so normalizing their physical transfers preserves a positive lower bound.

This is a new selected source derived from the outgoing packet. It is not the previously fixed completed-core column $A_0\phi/\|A_0\phi\|$. Nonvanishing of the latter's selected polynomial jet produces a boundary witness, but by itself does not prove that the original column has nonzero deficiency projection or nonzero outgoing width.

The remaining original-column test is concrete. Insert that column as $f_*$ in (17), using the selected outgoing detector just constructed. Any certified nonzero limiting entry proves its nonzero boundary response. The old column's nonvanishing jet does not sign this entry. The exact actual-domain identity

$$
a=(S_A-z)\psi,\quad \psi\in A_0\mathcal D
\quad\Longrightarrow\quad
G_A(z)a=\psi,\qquad
\mathcal B_A(u_A,G_A(z)a)=0
\tag{23}
$$

shows why nonzero compact input and a nonzero boundary space alone are insufficient. These are sources in the actual selected normal domain, not a substitute model. To decide the original column one must determine its component outside $\operatorname{Ran}(S_A-z)$, or evaluate its actual compact detector entry. The present forced-source construction supplies that component for a different, explicitly prescribed source.

## Remaining selection

The forced response and the contraction parameter (4) give distinct information. The former is now nonzero for specified compact physical sources, including the selected quotient sources above. The latter still contains the actual reflected amplitudes and possible norm transfer outside the normal-profile space. The argument neither computes $C_{\mathrm{phys}}(z)$ nor proves that its contraction defect in (6) is positive.

The result is at a fixed nonreal original-energy offset $z$. It supplies no uniform passage to a real conservative center, and no lower bound for an on-shell radiation Gram. Those steps require quantitative physical matching or boundary-height control for this high-energy core. A fixed-window exterior limiting-absorption or differentiability estimate does not provide that uniform control by itself.
