# Point penalty exact superspin

Date: 2026-10-20. Batch: 063. Status: the physical penalty admits an exact superspin restriction with a complete threshold limit, a moving-shell oscillator ladder, and a superspin-resolved parent-point count. Every symmetry restriction is made by the true positive-energy projector. New deductions await review. The parent multiplicities remain unknown.

The unit [ENTRY](../ENTRY.md) was read fully. Accepted inputs are the [physical threshold limit](point-penalty-threshold-limit.md), the [fixed ordinary-type ladder](point-penalty-fixed-type-ladder.md), [normalized charge transfer](normalized-charge-transfer.md), [uniform Clifford transfer](uniform-clifford-transfer.md), the [exact positive-energy decomposition](ordinary-superspin-threshold-relation.md), and the [parent-band separation](point-penalty-continuum-scale.md). No unchanged calculation or independent audit is rerun. The forum is closed and there is no partner unit.

## Physical restriction

Fix an actual positive SU(2) child point energy $\tau$. Let

$$
H=H_3,\qquad \rho=\langle X\rangle,\qquad
P_\tau=\mathbf1_{\{\tau\}}(H),\qquad Q_\tau=1-P_\tau.
\tag{1}
$$

Use the same fixed neighborhood of $\tau$ with no other child point energy and no other parent eigenvalue. On the positive physical spectral space, the normalized charges $c_\alpha$ generate the active Clifford module

$$
F=44\oplus84\oplus128,\qquad \dim F=256.
\tag{2}
$$

Write $U_J(g)$ for ordinary rotations and $V_c(g)$ for their Clifford implementation. The exact superspin action is $U_W(g)=V_c(g)^{-1}U_J(g)$. For one fixed irreducible representation $\sigma$, let $\Pi_\sigma$ be its exact isotypic projector, extended by zero on $\ker H$.

The form studied here is

$$
\mathfrak a_{\delta,e}^\sigma[u]
=\|(H-e)u\|^2+\delta\|\rho u\|^2,
\qquad
u\in\Pi_\sigma\mathcal H\cap D(H)\cap D(\rho).
\tag{3}
$$

This is a form restriction to the exact reducing subspace of $H$. In general $\Pi_\sigma$ does not commute with $\rho$, so its associated operator is a compression of the moment form, rather than a reducing block of the unrestricted penalty operator. The first-moment commutator proved below ensures that (3) is densely defined. It is closed, and its compact resolvent follows by restriction of the physical graph-and-position compactness argument.

Define

$$
P_{\tau,\sigma}=P_\tau\Pi_\sigma,\qquad
Q_\sigma=\Pi_\sigma-P_{\tau,\sigma},\qquad
d_{\tau,\sigma}=\operatorname{rank}P_{\tau,\sigma}.
\tag{4}
$$

The ordered levels of (3) and its restriction to $Q_\sigma\mathcal H$ are denoted by $\lambda_j^\sigma(\delta,e)$ and $\lambda_j^{Q,\sigma}(\delta,e)$. These labels include the complete active Clifford factor and all magnetic components of $V_\sigma$. No color-conjugation sign is imposed.

## Actual opening multiplicity

Let $E_\tau$ be the complete finite physical SU(2) eigenspace at $\tau$. Its exact positive-energy Clifford decomposition is

$$
E_\tau\simeq F_a\otimes M_\tau,\qquad
U_{J,2}=U_{F_a}\otimes U_{M_\tau},
\tag{5}
$$

where the sixteen normalized child charges act on $F_a$, and $M_\tau$ is their superspin multiplicity space. The relative center has its own Clifford module $F_b\simeq F$. Thus the complete opening fiber is $E_\tau\otimes F_b$.

At zero center momentum the child charges are the active charges. Set

$$
G_\tau=M_\tau\otimes F_b,\qquad
\mathscr K_{\tau,\sigma}^{\,0}
=F_a\otimes
\bigl[L^2(\mathbb R^9;G_\tau)\bigr]_\sigma.
\tag{6}
$$

As unsigned ordinary rotation representations, $G_\tau\simeq E_\tau$, because $F_a$ and $F_b$ carry the same representation (2). Keeping $G_\tau$ in the notation records which Clifford factor is active.

The finite angular dimension in (6) is

$$
\begin{aligned}
D_{\tau,\sigma}
&=256\dim\bigl[L^2(S^8;G_\tau)\bigr]_\sigma\\
&=256\,\dim V_\sigma\,
\dim\operatorname{Hom}_{\operatorname{Spin}(8)}
\left(V_\sigma|_{\operatorname{Spin}(8)},
G_\tau|_{\operatorname{Spin}(8)}\right).
\end{aligned}
\tag{7}
$$

Equivalently, with $\mathcal H_\ell$ the scalar spherical harmonics of degree $\ell$,

$$
n_{\sigma,\ell}
=\dim\operatorname{Hom}_{\operatorname{Spin}(9)}
(V_\sigma,G_\tau\otimes\mathcal H_\ell),
\qquad
D_{\tau,\sigma}
=256\,\dim V_\sigma\sum_\ell n_{\sigma,\ell}.
\tag{8}
$$

Only finitely many $\ell$ occur for fixed $\sigma$ and finite $G_\tau$. These multiplicities use the actual complete child eigenspace at the actual energy $\tau$; they are not obtained by assigning independent energies to representation labels. Physical gauge and Weyl identifications have already been made in the opening. Directional frame copies contribute no extra multiplicity.

## Threshold limit and parent count

On (6), let

$$
\mathcal Q_a^{\tau,\sigma}
=(T-a)^2+|y|^2,\qquad T=-\Delta_y/2,
\tag{9}
$$

with its form-sum meaning. Denote its levels by $\nu_j^{\tau,\sigma}(a)$. In radial momentum variables it is the finite angular sum of

$$
-\frac{d^2}{dp^2}
+\frac{(\ell+3)(\ell+4)}{p^2}
+\left(\frac{p^2}{2}-a\right)^2,
\qquad p>0,
\tag{10}
$$

with the Friedrichs boundary condition, repeated $256\,\dim V_\sigma\,n_{\sigma,\ell}$ times. If $D_{\tau,\sigma}=0$, this limiting channel space is empty.

For each fixed $j$ and each real bounded detuning parameter $a$,

$$
\boxed{
\delta^{-2/3}
\lambda_j^{Q,\sigma}
(\delta,\tau+a\delta^{1/3})
\longrightarrow \nu_j^{\tau,\sigma}(a).
}
\tag{11}
$$

Convergence is uniform for $a$ in each compact interval. If the channel space is empty, the left side tends to $+\infty$ for every fixed existing level.

For the full exact-sector form (3), the limiting list is the ordered union

$$
\boxed{
\delta^{-2/3}
\{\lambda_j^\sigma(\delta,\tau+a\delta^{1/3})\}_{j\ge1}
\ \longrightarrow\
\{\underbrace{a^2,\ldots,a^2}_{d_{\tau,\sigma}}\}
\ \cup\
\{\nu_j^{\tau,\sigma}(a)\}_{j\ge1},
}
\tag{12}
$$

where convergence means convergence of every fixed ordered level. With an empty channel space, levels after the finite parent list diverge at this scale.

At $a=0$, this gives a superspin-resolved diagnostic of actual parent point spectrum. More precisely, let $\mu_j^{\tau,\sigma}$ be the eigenvalues of

$$
M_{\tau,\sigma}
=P_{\tau,\sigma}\rho^2P_{\tau,\sigma}
\quad\text{on }\operatorname{Ran}P_{\tau,\sigma}.
\tag{13}
$$

Then

$$
\begin{gathered}
\lambda_j^\sigma(\delta,\tau)
=\delta\mu_j^{\tau,\sigma}+O(\delta^{4/3}),
\qquad 1\le j\le d_{\tau,\sigma},\\
\lambda_{d_{\tau,\sigma}+1}^\sigma(\delta,\tau)
\ge c_{\tau,\sigma}\delta^{2/3}
\quad\text{for sufficiently small }\delta.
\end{gathered}
\tag{14}
$$

The second line applies whenever that level exists. In particular, for every fixed $2/3<\beta<1$,

$$
\boxed{
\operatorname{rank}
\mathbf1_{[0,\delta^\beta]}
(A_{\delta,\tau}^\sigma)
=d_{\tau,\sigma},
\qquad
\left\|
\mathbf1_{[0,\delta^\beta]}(A_{\delta,\tau}^\sigma)
-P_{\tau,\sigma}
\right\|=O(\delta^{1/3}),
}
\tag{15}
$$

for sufficiently small $\delta$. The spectral projector is extended by zero off $\Pi_\sigma\mathcal H$ in the norm comparison.

The exact Clifford decomposition additionally forces

$$
\boxed{
d_{\tau,\sigma}
=256\,\dim V_\sigma\,m_{\tau,\sigma},
\qquad m_{\tau,\sigma}\in\mathbb Z_{\ge0}.
}
\tag{16}
$$

Thus the low penalty count determines the number of actual parent superspin multiplets. The parent moment eigenvalues in (14) need not themselves have active-Clifford degeneracy: the physical moment operator does not commute with every normalized charge. Equation (16) is a statement about the complete low-band rank.

Neither an onset for “sufficiently small” nor a nonzero count has been numerically bounded here. The result separates the exact parent sector from continuum penalty levels; it does not infer that $m_{\tau,\sigma}>0$.

## Moving-shell limit

When the opening admits $\sigma$, the entire moving-shell ladder is

$$
\boxed{
\frac{\lambda_j^{Q,\sigma}(\delta,\tau+\kappa)}
{\sqrt{2\kappa\delta}},
\quad
\frac{\lambda_j^\sigma(\delta,\tau+\kappa)}
{\sqrt{2\kappa\delta}}
\ \longrightarrow\
2\left\lfloor\frac{j-1}{D_{\tau,\sigma}}\right\rfloor+1,
\qquad
\kappa\downarrow0,\quad \delta/\kappa^3\longrightarrow0.
}
\tag{17}
$$

This holds along every sequence in the displayed regime. For $D_{\tau,\sigma}=0$, both quotients tend to $+\infty$ at every fixed existing index. In particular only the first $D_{\tau,\sigma}$ levels have coefficient one.

Equations (11)--(17) concern the actual exact-superspin form restriction (3). The proof below explains why neither a spatial cutoff nor a finite dressed column is assigned that exact physical label before applying $\Pi_\sigma$.

## Positive-band moment commutator

Choose $0\le F_0\in C_c^\infty((0,\infty))$, equal to one near $\tau$. The key domain estimate is

$$
\boxed{
[\rho,\Pi_\sigma F_0(H)]\in\mathcal B(\mathcal H),
\qquad
\|\rho\Pi_\sigma F_0(H)u\|
\le\|\rho u\|+C_{\sigma,F_0}\|u\|.
}
\tag{18}
$$

Here the coefficient of the original moment norm is exactly one.

For a direct proof, let $D_\alpha^2=H$ be a normalized self-adjoint physical charge. Its scalar radius commutator is bounded. Choose $G\in C_c^\infty((0,\infty))$ equal to one on $\operatorname{supp}F_0$. Then

$$
c_\alpha G(H)=g_\alpha(D_\alpha),
\qquad
g_\alpha(s)=\operatorname{sgn}(s)G(s^2)\in C_c^\infty(\mathbb R).
\tag{19}
$$

The Fourier functional calculus and bounded $[D_\alpha,\rho]$ give a bounded commutator of $g_\alpha(D_\alpha)$ with $\rho$. This can first be proved with smooth bounded radius truncations having uniformly bounded gradients; the integral of $|t\widehat g_\alpha(t)|$ is finite. The same argument applies to $F_0(H)$.

Every finite Clifford word followed by $F_0(H)$ may have $G(H)$ inserted after each normalized charge. The bounded commutator therefore telescopes through the word. The finite Clifford expansion of $V_c(g)$ has coefficients bounded uniformly over the compact rotation group. Ordinary rotations commute exactly with $\rho$. Haar integration in the isotypic formula for $\Pi_\sigma$ proves the first assertion of (18). The second follows because $\Pi_\sigma F_0(H)$ is a contraction.

The estimate shows that $\Pi_\sigma F_0(H)$ maps the physical moment domain into itself. It also preserves $D(H)$ and contracts every residual:

$$
\|(H-e)\Pi_\sigma F_0(H)u\|
\le\|(H-e)u\|.
\tag{20}
$$

Approximating vectors in $\Pi_\sigma\mathcal H$ by positive compact energy bands and then by projected physical core vectors proves density of the domain in (3). No assertion that $\Pi_\sigma$ preserves compact spatial support is used.

Every fixed exact superspin sector has finite ordinary rotation support. In the exact decomposition

$$
\mathcal H^+\simeq
F\otimes\bigoplus_{\sigma'}V_{\sigma'}\otimes\mathscr M_{\sigma'},
\qquad H=I_F\otimes h,
\tag{21}
$$

its ordinary constituents belong to the finite tensor product $F\otimes V_\sigma$. Thus all angular compactness arguments needed below take place in one fixed finite sum of ordinary types.

## Smooth opening Clifford frame

On $E_\tau\otimes F_b$, let $a_\alpha$ be the normalized child charges and let $b_\alpha$ be the graded relative Clifford generators, so that the two Clifford families anticommute. With real gamma matrices normalized by $(\Gamma\cdot p)^2=|p|^2$, the normalized channel charges are

$$
c_\alpha^{\rm ch}(p)
=
\frac{\sqrt\tau\,a_\alpha
+2^{-1/2}\sum_\beta(\Gamma\cdot p)_{\alpha\beta}b_\beta}
{\sqrt{\tau+|p|^2/2}}.
\tag{22}
$$

Because $\tau>0$, these charges have a smooth frame at $p=0$. Put $r=|p|$, $\theta(r)=\arctan(r/\sqrt{2\tau})$, and

$$
\mathcal U_\tau(p)
=\exp\left\{
-\frac{\theta(r)}{2r}
\sum_{\alpha,\beta}
a_\alpha(\Gamma\cdot p)_{\alpha\beta}b_\beta
\right\},
\qquad \mathcal U_\tau(0)=1.
\tag{23}
$$

The quotient $\theta(r)/r$ is analytic as a function of $r^2$ near zero. The exponent is skew-adjoint. The elementary Clifford rotation therefore gives

$$
c_\alpha^{\rm ch}(p)
=\mathcal U_\tau(p)a_\alpha\mathcal U_\tau(p)^*,
\qquad
\|\mathcal U_\tau(p)-1\|\le C_\tau|p|,
\tag{24}
$$

and its first momentum derivatives are bounded near zero.

The multiplier $\mathcal U_\tau$ is covariant under physical ordinary rotations. Hence, if $\Pi_{\sigma,0}$ is the projector onto (6), the exact channel superspin projector satisfies

$$
\Pi_\sigma^{\rm ch}
=\mathcal U_\tau\Pi_{\sigma,0}\mathcal U_\tau^*,
\qquad
\|(\Pi_\sigma^{\rm ch}-\Pi_{\sigma,0})f\|
\le C_{\tau,\sigma}\|T^{1/2}f\|.
\tag{25}
$$

For the last bound, $\Pi_{\sigma,0}$ commutes with $|p|$, and the norm estimate in (24) may be used globally after increasing its constant. Thus no angular singularity appears as the center kinetic energy tends to zero. The frozen projector $\Pi_{\sigma,0}$ commutes with $T$, $|y|^2$, radial dilations, and radial spatial cutoffs. These are properties of the limiting channel projector; they do not assert the same commutation for the physical $\Pi_\sigma$.

The present result is unsigned. A color-conjugation refinement would have to retain its transformed action in the smooth frame (23), including the relative Clifford parity; a harmonic parity convention from a different active frame is not imposed here.

## Transfer on concentrated families

The accepted physical concentration arguments supply, in both regimes of this note, a fixed-band family $v_n=F_0(H)u_n$ and an extracted opening coefficient $f_n$ with

$$
\|v_n-I_\tau f_n\|\longrightarrow0,\qquad
\|\rho^{-1}v_n\|\longrightarrow0,\qquad
\|T^{1/2}f_n\|\longrightarrow0.
\tag{26}
$$

Here $I_\tau$ is the actual covariant normalized opening with its proper child and fast output cutoffs. For bounded threshold detuning these are the concentration and kinetic bounds in the threshold-limit note. For the moving shell they follow from the leading-crossover extraction, its relative kinetic concentration, and $k=\sqrt{2\kappa}\to0$.

To transfer the exact physical projector, fix a small tube ratio $\epsilon>0$ and a large radius $L$. Use the actual covariant scalar extraction $\mathcal T$ with a smooth cutoff supported in

$$
r>L,\qquad |B|<2\epsilon r,
\tag{27}
$$

strictly inside one fixed larger proper tube, with the original angular transitions and physical identifications. Define

$$
\mathcal L_{\epsilon,L}
=\Pi_\tau^{(2)}\mathcal T\chi_{\epsilon,L},
\tag{28}
$$

where $\Pi_\tau^{(2)}$ is the complete child eigenprojection. It commutes with the child charges, their full product-channel normalized charges, and rotations.

The established first-order normalized-charge transfer gives, on the fixed positive physical band,

$$
\left\|
\bigl(\Pi_\sigma^{\rm ch}\mathcal L_{\epsilon,L}
-\mathcal L_{\epsilon,L}\Pi_\sigma\bigr)F_0(H)
\right\|
\le C\bigl(\epsilon+L^{-1}+(\epsilon L)^{-1}\bigr).
\tag{29}
$$

The ratio cutoff is applied inside $\mathcal L_{\epsilon,L}$ in this operator identity. It is not assigned an exact superspin label.

For clarity, retain the proper-cut Gram explicitly. Write

$$
I_\tau=J\theta_0\Pi_\tau^{(2)}G_\tau(r)^{-1/2},
\qquad
G_\tau(r)=\Pi_\tau^{(2)}\theta_0^2\Pi_\tau^{(2)}.
\tag{30}
$$

With compatible scalar extraction and a narrower ratio cutoff $\theta_\epsilon$,

$$
\begin{aligned}
\mathcal L_{\epsilon,L}I_\tau
&=\chi_{\rm far}(r/L)M_\epsilon(r),\\
M_\epsilon(r)
&=\Pi_\tau^{(2)}\theta_\epsilon\theta_0
\Pi_\tau^{(2)}G_\tau(r)^{-1/2}
=1+O_N((\epsilon r)^{-N}).
\end{aligned}
\tag{31}
$$

The finite child eigenspace has the needed Schwartz moments. Together with (26), this gives

$$
\|\mathcal L_{\epsilon,L}v_n-f_n\|\longrightarrow0
\quad\text{for each fixed }\epsilon,L.
\tag{32}
$$

Indeed every fixed-radius mass tends to zero, and the bounded Gram error in (31) tends to zero as $r\to\infty$. The proper physical output support, where $\rho\le Cr$, justifies passing this escape statement between the physical and center coordinates.

If $v_n=\Pi_\sigma v_n$, equations (29)--(32), with the limit order $n\to\infty$, then $L\to\infty$, then $\epsilon\downarrow0$, give

$$
\|(1-\Pi_\sigma^{\rm ch})f_n\|\longrightarrow0.
\tag{33}
$$

Finally (25)--(26) imply

$$
\boxed{\|(1-\Pi_{\sigma,0})f_n\|\longrightarrow0.}
\tag{34}
$$

This is the exact-sector constraint on the limiting opening coefficient.

The converse needed for recovery follows by taking the adjoint of (29). For escaping channel packets selected by $\Pi_{\sigma,0}$ and with $T^{1/2}f_n\to0$, (25) makes their channel superspin defect tend to zero. The adjoint lift $\mathcal L_{\epsilon,L}^*f_n$ approaches $I_\tau f_n$ in norm, by the same finite-child cutoff and Gram comparison. The accepted finite dressing and, in the moving regime, the complex-resolvent correction also tend to zero in norm. Thus every physical recovery family $w_n$ constructed from such packets satisfies

$$
\boxed{
\|\Pi_\sigma F_0(H)w_n-w_n\|\longrightarrow0.
}
\tag{35}
$$

Its actual exact-sector recovery vector is $\Pi_\sigma F_0(H)w_n$. Equations (18) and (20) control its moment and residual directly. The small norm error in (35) need not itself be smaller than the residual scale.

## Threshold proof

For $\delta=R^{-6}$ and $e=\tau+aR^{-2}$, the accepted reduced physical theorem supplies compact extraction at the scale

$$
R^4\|(H-e)u\|^2+R^{-2}\|\rho u\|^2.
\tag{36}
$$

Its norm-preserving dilation limit obeys the lower form inequality for $(T-a)^2+|y|^2$. If $u$ lies in the exact physical sector, (34) puts that limiting coefficient in $\mathscr K_{\tau,\sigma}^{\,0}$, because $\Pi_{\sigma,0}$ commutes with radial dilation. Thus the same physical lower argument gives the restricted lower min-max bound in (11).

For the upper bound, approximate any fixed finite trial space of (9) by smooth channel vectors with annular spatial support. This approximation preserves $\Pi_{\sigma,0}$ because it commutes with radial spatial cutoffs. Apply the accepted complete finite-column physical recovery construction. Its vectors need not have exact superspin before projection. Equation (35) shows that their final exact projection preserves the Gram matrix asymptotically; (18) changes the scaled moment by $o(1)$, and (20) contracts the residual. This gives the upper bound in (11). All inputs and the projection comparison are uniform for $a$ in a fixed compact interval.

If $\mathscr K_{\tau,\sigma}^{\,0}$ is empty, (34) contradicts the norm-one extracted limit of any normalized family with bounded (36). Therefore the reduced scaled levels diverge.

The parent block inside $\Pi_\sigma\mathcal H$ is exact. The actual parent moment theorem makes

$$
P_{\tau,\sigma}\rho^2P_{\tau,\sigma},\qquad
Q_\sigma\rho^2P_{\tau,\sigma}
\tag{37}
$$

bounded, and the off-diagonal block has norm $O(\delta)$. At $e=\tau+a\delta^{1/3}$ the parent diagonal block is

$$
a^2\delta^{2/3}I+\delta M_{\tau,\sigma}.
\tag{38}
$$

Its moment correction and the off-diagonal block vanish after division by $\delta^{2/3}$. Ordered min-max proves (12), including crossings between the parent list and the continuum list.

## Moving-shell proof

Use

$$
k=\sqrt{2\kappa},\qquad
R=(k^2/\delta)^{1/4},\qquad
\Lambda=kR,\qquad S=k^2/R^2.
\tag{39}
$$

The exact physical sector has finite ordinary support by (21). Thus the accepted finite-angular shell estimates and physical complex-resolvent recovery apply on this entire finite sum of ordinary types.

For a fixed compact smooth radial momentum profile with angular values in the $\Pi_{\sigma,0}$ range, the accepted physical recovery has residual squared of order $S$, moment of order $R$, and norm tending to the profile norm. Its channel kinetic energy tends to zero. Apply the true physical projector as in (35). Its residual contracts and its moment is at most the original moment plus $O(1)$ by (18). This proves the oscillator-ladder upper bound with angular dimension (7).

For the lower bound, the accepted shell transformation is

$$
q_{k,R}(t,\omega)
=R^{-1/2}p^4\widehat f(p,\omega),
\qquad p=k+t/R.
\tag{40}
$$

The exact-source tightness estimate and first-moment bound give strong $L^2$ compactness of $q_{k,R}$ in the finite ordinary angular sum, together with the lower oscillator form

$$
\|q'\|^2+\|tq\|^2
\le\liminf S^{-1}\mathfrak a_{\delta,\tau+\kappa}[u].
\tag{41}
$$

Equation (34) survives (40), since $\Pi_{\sigma,0}$ acts only on the angular and finite internal factors. The limiting angular space therefore has dimension exactly $D_{\tau,\sigma}$. Finite-family Gram convergence and oscillator min-max give the reduced ladder in (17).

For the full exact-sector restriction, the parent block has energy $\kappa^2+O(\delta)$, and

$$
\frac{\kappa^2}{S}=\frac{\Lambda^2}{4}\longrightarrow\infty,
\qquad \frac{\delta}{S}=R^{-2}\longrightarrow0.
\tag{42}
$$

The parent block therefore leaves every fixed bottom index, and its bounded off-diagonal coupling is negligible. This proves the second limit in (17). If $D_{\tau,\sigma}=0$, any bounded quotient would again contradict norm-preserving extraction and (34), proving divergence.

## Parent-band separation

The global critical reduced bound at $\tau$ applies to every $u\in Q_\sigma\mathcal H$, since it is a subspace of $Q_\tau\mathcal H$. The accepted residual-moment inequality therefore supplies

$$
A_{\delta,\tau}^{Q,\sigma}\ge c_\tau\delta^{2/3}
\tag{43}
$$

for small $\delta$, regardless of whether the opening admits $\sigma$. In the decomposition $P_{\tau,\sigma}\oplus Q_\sigma$, the exact-sector penalty has parent diagonal $\delta M_{\tau,\sigma}$ and bounded off-diagonal $\delta B_{\tau,\sigma}$, where $B_{\tau,\sigma}=Q_\sigma\rho^2P_{\tau,\sigma}$.

The same finite-dimensional Schur estimate as in the accepted parent-band theorem gives a parent eigenvalue correction bounded by

$$
C\delta^2\bigl(c_\tau\delta^{2/3}\bigr)^{-1}
=C\delta^{4/3}.
\tag{44}
$$

The reduced component of a normalized low eigenvector is bounded by $C\delta^{1/3}$. Equality of the low-band and parent dimensions then gives the projector estimate in (15). Since

$$
\delta\ll\delta^\beta\ll\delta^{2/3}
\qquad(2/3<\beta<1),
\tag{45}
$$

there are exactly $d_{\tau,\sigma}$ levels below that cutoff for small $\delta$. This proves (14)--(15). When $d_{\tau,\sigma}=0$, the low-band projection is eventually zero.

Finally, restrict (21) to the finite true eigenspace at $\tau$. Its exact $\sigma$ component is

$$
\operatorname{Ran}P_{\tau,\sigma}
\simeq F\otimes V_\sigma\otimes\mathbb C^{m_{\tau,\sigma}}.
\tag{46}
$$

This proves the divisibility (16) without assuming a nonzero parent. It also identifies what the penalty count measures: the multiplicity of the true parent superspin representation, while (7)--(10) separately describe the complete continuum opening supplied by the child eigenspace.

The new symmetry restriction and multiplicities are exact; the separation exponents are inherited from the established physical reduced bound and parent moment theorem. No BFSS parent value, lower numerical enclosure, or high-energy uniformity is supplied. Determining whether any of the integers $m_{\tau,\sigma}$ are positive remains a physical point-spectrum problem.
