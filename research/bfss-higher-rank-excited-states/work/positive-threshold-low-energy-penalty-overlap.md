# Positive threshold low energy penalty overlap

Date: 2026-10-20. Batch: 069. Status: the actual bare positive-opening penalty column has a weighted overlap with a fixed physical low-energy filter, with every weight strictly below $3/2$. The proof retains its actual fast dressing and full opening momentum. It also gives a quantitative continuous low-energy overlap, the exact penalty commutator, and the weighted finite lifted-ground column. The oblique dressing is controlled in its actual first-charge graph; unrestricted Hilbert boundedness is not assumed. The unit [entry](../ENTRY.md) was read in full.

The actual source input is [opening threshold fast dressing](opening-threshold-fast-dressing.md), equations (11), (14), and (19), with the fixed inner collar retained. The penalty and finite probe are the original columns of [smooth opening return elimination](smooth-opening-return-elimination.md). The low-energy spectral input is the accepted [physical zero-energy estimate](fixed-rank-physical-current-regularity.md). The distinction between the true child operator and the regular child reference is the one in [complete child Schur lift](su4-complete-child-schur-lift.md).

## Actual column and target

Write

$$
H=H_3,\qquad \rho=\langle X_3\rangle,\qquad
\Pi_0=\mathbf1_{\{0\}}(H),\qquad P_0=1-\Pi_0.
\tag{1}
$$

The actual fixed penalty is

$$
C=(\sqrt\gamma I,B),\qquad
V=CC^*=\gamma II^*+BB^*,\qquad h=H+V.
\tag{2}
$$

Here $I$ is the original cut physical opening embedding for a complete positive $H_2$ point space of energy $e>0$. A finite direct sum of such openings is allowed; take $e_*>0$ to be their least energy. The finite physical column $B=B_3$ is the original probe column. Its vectors have every prescribed finite physical spatial moment. It is not replaced by an eigenprojection.

On the opening coordinate put

$$
k=e+T_x,\qquad T_x=-\frac12\Delta_x,\qquad
r=\langle x\rangle,\qquad \Lambda=(k+1)^{1/2}.
\tag{3}
$$

For several openings these are the corresponding direct sums. Let $\vartheta\in C_c^\infty(\mathbb R)$ be real with

$$
\sup\operatorname{supp}\vartheta<e_*.
\tag{4}
$$

Its values on the negative axis do not affect $\vartheta(H)$. The principal conclusion is the actual column bound

$$
\boxed{
\rho^s\vartheta(H)I\Lambda\in\mathcal B,
\qquad 0\le s<\frac32.
}
\tag{5}
$$

The product on the left starts on the opening graph core and extends to a bounded map from unweighted opening $L^2$. In particular $\rho^s\vartheta(H)I$ is bounded for every $1<s<3/2$, as needed for the low penalty column. The right factor $\Lambda$ in (5) is useful for the actual extraction graph later.

The bound concerns a fixed smooth filter separated from the positive opening energy. No uniform positive-weight constant as the filter shrinks to zero is asserted in (5).

## Original Hamiltonian source

Fix one admitted real parameter $z_*$ in the already constructed fast dressing chart, and retain the actual dressed column

$$
J_*=I+V_*.
\tag{6}
$$

The symbol $V_*$ denotes the fast correction, not the penalty $V$ in (2). With the same original inner cutoff, its physical form identity is

$$
\boxed{
(H-z_*)J_*=I(k-z_*)+E_*.
}
\tag{7}
$$

The accepted estimates, including their weighted separated-annulus bounds, are

$$
\begin{aligned}
V_* &: H^1_a(\mathscr H_{\rm o})\longrightarrow \mathcal H_{a+3/2},\\
E_* &: H^1_a(\mathscr H_{\rm o})\longrightarrow \mathcal Y_{a+5/2}.
\end{aligned}
\tag{8}
$$

Here $\mathcal H_a=\{u:\rho^au\in L^2_{\rm phys}\}$,
$\mathcal D_a=\{u:\rho^au\in D(S_3)\}$,
$\mathcal Y_a=(\mathcal D_{-a})^*$, and $S_3^2=H$ is an admitted physical child charge. The opening graph $H^1_a$ uses the weight $r^a$. All weights used below lie in a fixed finite admitted interval.

The physical output cutoff makes $\rho\asymp r$ on the retained source tube. A fixed inner collar contributes bounded maps at every fixed weight, with no smallness assertion. Thus (8) is an actual global weighted map, not a pointwise assignment of a weight to a formal differential expression.

If one starts from the regular-reference form

$$
(h-z_*)J_*=I(k+\gamma-z_*)+E_{\rm r},
\qquad G_0=I^*J_*,
\tag{9}
$$

then the original-Hamiltonian source used in (7) is exactly

$$
E_*=E_{\rm r}-\gamma I(G_0-1)-BB^*J_*.
\tag{10}
$$

The original cut Gram $G_0$ and the finite column in (10) are retained. The source estimate (8) is available directly from the original-Hamiltonian dressing construction. No commutation of the low-energy filter with the penalty has been assumed to obtain (7).

## Positive gap resolvent identity

For nonreal $z$ write

$$
R(z)=(H-z)^{-1},\qquad R_k(z)=(k-z)^{-1}.
\tag{11}
$$

Expanding (7) gives, in the physical form dual,

$$
HI-Ik=E_*-(H-z_*)V_*.
\tag{12}
$$

The ordinary two-space resolvent identity, interpreted first on the opening core, therefore gives

$$
\boxed{
R(z)I-IR_k(z)
=V_*R_k(z)
+R(z)\bigl((z-z_*)V_*-E_*\bigr)R_k(z).
}
\tag{13}
$$

In deriving (13), use $R(z)(H-z_*)=1+(z-z_*)R(z)$ in the form realization. This is why no independent estimate for $HV_*$ is needed. The asymmetric source placement in (7) is essential.

Let $\mathfrak A_\vartheta$ denote the almost-analytic functional-calculus integral, normalized so that
$\mathfrak A_\vartheta[R_A]=\vartheta(A)$ for a self-adjoint $A$. Choose its extension supported in a bounded strip whose real part remains strictly below $e_*$. Since $\vartheta(k)=0$, integrating (13) yields

$$
\boxed{
\vartheta(H)I
=\mathfrak A_\vartheta\!\left[
R(z)\bigl((z-z_*)V_*-E_*\bigr)R_k(z)
\right].
}
\tag{14}
$$

Both terms containing $\vartheta(k)$ vanish exactly, including $V_*\vartheta(k)$. No finite upper cutoff on $T_x$ has been inserted.

On the support of this integral, $k-\operatorname{Re}z$ has a fixed positive lower bound. Massive free functional calculus therefore gives

$$
R_k(z)\Lambda:L^2_a\longrightarrow H^1_a
\tag{15}
$$

uniformly on that support. The high opening momentum is included: the multiplier in the graph norm is bounded because $\Lambda^2R_k(z)=(k+1)(k-z)^{-1}$ is bounded. Its spatially weighted form follows from the massive free kernel or its weighted resolvent identity.

The physical scalar-charge resolvent calculus gives, on a fixed bounded $z$ set and for each fixed weight $b$,

$$
R(z):\mathcal H_b\longrightarrow\mathcal D_b,
\qquad
R(z):\mathcal Y_b\longrightarrow\mathcal D_b,
\tag{16}
$$

with polynomial losses in $|\operatorname{Im}z|^{-1}$. These are off-real estimates, not a weighted boundary assertion. They follow from $H=S_3^2$, the bounded scalar commutator $[S_3,\rho]$, and iterated weighted resolvent identities; noninteger weights follow by weighted interpolation. The same physical spatial calculus is used in the original penalty construction.

Apply (8), (15), and (16) in (14), and choose the almost-analytic order above the finitely many resolvent losses. The term with $V_*$ lies in $\mathcal D_{a+3/2}$; the term with $E_*$ lies in the stronger space $\mathcal D_{a+5/2}$. Thus, in particular,

$$
\boxed{
\vartheta(H)I\Lambda:
L^2\longrightarrow\mathcal D_s,
\qquad 0\le s<\frac32.
}
\tag{17}
$$

This proves (5) with its actual first-charge graph. The proof has not treated $V_*$ as an order-zero map before supplying its right graph factor.

## Finite probe and ground subtraction

For the original finite probe, every column of $B$ belongs to each prescribed $\mathcal H_s$. Smooth compact functions of $H=S_3^2$ preserve every fixed polynomial weight and map that weighted Hilbert space into the corresponding charge graph. Hence

$$
\boxed{
\vartheta(H)B:\mathbb C^{m_3}\longrightarrow\mathcal D_s
\quad\hbox{for every fixed finite }s.
}
\tag{18}
$$

This concerns the smooth filter $\vartheta(H)$, including its value at zero. The separate continuous filter has a different qualification. The actual ground moment theorem gives

$$
\rho^s\Pi_0\in\mathcal B,\qquad
0\le s<\frac52.
\tag{19}
$$

Its weighted charge graph follows from $S_3\Pi_0=0$ and the scalar weight product rule. Thus subtraction of the ground projection preserves (17) for $s<3/2$ and (18) for $s<5/2$:

$$
\vartheta(H)P_0=\vartheta(H)-\vartheta(0)\Pi_0.
\tag{20}
$$

Without a separate stronger ground decay statement or ground orthogonality of $B$, (18) is not asserted at arbitrary weights after this subtraction.

Combining (17)--(18), let

$$
\Lambda_C=\operatorname{diag}(\Lambda,1).
\tag{21}
$$

Then for any fixed $1<s<3/2$,

$$
\boxed{
\rho^s\vartheta(H)C\Lambda_C\in\mathcal B.
}
\tag{22}
$$

In particular the low penalty block is genuinely weighted on both sides:

$$
\rho^s\vartheta(H)V\vartheta(H)\rho^s
=\bigl(\rho^s\vartheta(H)C\bigr)
\bigl(\rho^s\vartheta(H)C\bigr)^*
\in\mathcal B.
\tag{23}
$$

This is a statement about the low-low penalty. A general commutator with one low filter is not assigned this two-sided spatial weight.

## Quantitative continuous overlap

Take a fixed real $f$ supported in $[0,c]$ on the nonnegative spectral axis, and set

$$
F_\delta=f(H/\delta)P_0,\qquad 0<\delta\le\delta_0.
\tag{24}
$$

Choose $\delta_0$ small enough that the accepted zero-energy critical resolvent bound holds on the resulting window. Positivity of the imaginary resolvent at $ic\delta$ gives

$$
P_0\mathbf1_{[0,c\delta]}(H)P_0
\le 2c\delta\,P_0\operatorname{Im}(H-ic\delta)^{-1}P_0.
\tag{25}
$$

The child critical estimate therefore implies

$$
\boxed{\|F_\delta\rho^{-1}\|\le C_f\sqrt\delta.}
\tag{26}
$$

The complete continuous spectrum remains in this estimate. Its ground subtraction is essential.

Now choose one fixed filter $\vartheta_*$ satisfying (4) and equal to one on $[0,c\delta_0]$. Equation (22) gives $\rho\,\vartheta_*(H)C\Lambda_C\in\mathcal B$. In its original order,

$$
F_\delta C\Lambda_C
=F_\delta\rho^{-1}
\bigl(\rho\,\vartheta_*(H)C\Lambda_C\bigr).
\tag{27}
$$

Consequently

$$
\boxed{
\|F_\delta C\Lambda_C\|\le C\sqrt\delta,
\qquad
\|S_3F_\delta C\Lambda_C\|\le C\delta.
}
\tag{28}
$$

The second bound uses the actual spectral support of $F_\delta$. No derivative of the shrinking filter is used in (27), and no physical weight is commuted through it. This is uniform quantitative smallness on the unweighted physical output graph. It does not assert a uniform positive-weight estimate for the shrinking filters themselves.

For real $F_\delta$, put $D_\delta=F_\delta C$. The actual penalty commutator and its low-low block are exactly

$$
\boxed{
[F_\delta,V]=D_\delta C^*-CD_\delta^*,
\qquad
F_\delta VF_\delta=D_\delta D_\delta^*.
}
\tag{29}
$$

In the original columns, the first identity is

$$
[F_\delta,V]
=\gamma\bigl((F_\delta I)I^*-I(F_\delta I)^*\bigr)
+(F_\delta B)B^*-B(F_\delta B)^*.
\tag{30}
$$

Thus

$$
\boxed{
\|[F_\delta,V]\|\le C\sqrt\delta,
\qquad
\|F_\delta VF_\delta\|\le C\delta.
}
\tag{31}
$$

The first estimate also holds as a map into the unweighted physical charge graph. Indeed $C\Lambda_C^{-1}$ maps boundedly into that graph, while
$\Lambda_CD_\delta^*=(D_\delta\Lambda_C)^*$ is $O(\sqrt\delta)$ by (28). The other term in (29) uses the low-energy charge bound in (28). This is a source estimate for the original bounded penalty, including the persistent finite probe.

## Actual lifted-ground column

The second column needed for a ground Schur decomposition is

$$
\mathcal B_0=P_0V\Pi_0=P_0CC^*\Pi_0.
\tag{32}
$$

Its physical weighted bound does not require a spectral expansion of the continuous child. On the actual cut opening tube, $\rho\asymp r$. Exact normalization, density, and the retained finite child profile give for every fixed signed weight $a$

$$
\rho^a I r^{-a}\in\mathcal B,\qquad
r^a I^*\rho^{-a}\in\mathcal B.
\tag{33}
$$

These are weighted reconstruction and extraction bounds with the cutoffs still present. They are not a commutation identity. The fixed inner collar has bounded weights, and the finite positive $H_2$ profile has all the required moments.

For the complete source column, put $W_a=\operatorname{diag}(r^a,1)$. The finite probe moments and (33) imply

$$
\rho^a C W_a^{-1}\in\mathcal B,\qquad
W_aC^*\rho^{-a}\in\mathcal B.
\tag{34}
$$

Using (19),

$$
\rho^sCC^*\Pi_0
=\bigl(\rho^sCW_s^{-1}\bigr)
\bigl(W_sC^*\rho^{-s}\bigr)
\bigl(\rho^s\Pi_0\bigr)
\in\mathcal B,\qquad 0\le s<\frac52.
\tag{35}
$$

The finite ground projection is bounded on $\mathcal H_s$ in this range. Applying $P_0=1-\Pi_0$ after (35) gives

$$
\boxed{
\rho^s\mathcal B_0\in\mathcal B,
\qquad 0\le s<\frac52.
}
\tag{36}
$$

In particular the entire interval $1<s<3/2$ required together with (22) is available. The column in (32) is finite dimensional only in its child source slot. After tensoring with an outer spectator it remains a persistent product column.

## Oblique graph placement

On an admitted positive-leaf plateau write the actual normalized section and dressing as

$$
U_d=U+V_d,\qquad U^*U_d=1,\qquad Q_d=1-U_dU^*.
\tag{37}
$$

The actual maps are

$$
U^*:\mathcal D_0\longrightarrow H^1_x,\qquad
U_d:H^1_x\longrightarrow\mathcal D_0.
\tag{38}
$$

Thus $Q_d$ is bounded on this first-charge graph. The estimate
$V_d:H^1_x\to L^2_{\rm phys}$ alone does not prove that $Q_d$ is bounded on unrestricted physical $L^2$.

The same graph placement is available for shifted weights

$$
w_L=(\rho+L)^{-1},\qquad \ell_L=(r+L)^{-1},
\qquad L\ge1.
\tag{39}
$$

On the actual tube the ratio $(\rho+L)/(r+L)$ is bounded above and below independently of $L$. Moreover $|d\log w_L|\le C/\rho$ and the corresponding higher derivatives have uniform bounds. The scalar conjugation estimates for the one exterior fast inverse and the normalized extraction therefore give, with the original supported realization,

$$
\boxed{
w_LQ_dw_L^{-1}:\mathcal D_0\longrightarrow\mathcal D_0
\quad\hbox{bounded uniformly for }L\ge1.
}
\tag{40}
$$

Equivalently $Q_d$ is bounded on the graph with norm $\|w_Lu\|+\|S_3(w_Lu)\|$. Its reflected operator acts on the corresponding form dual. A product with $Q_d$ on both sides of a regular resolvent must use these graph and dual placements unless a separate Hilbert bound is proved. The actual inner collar and any difference between a cut penalty section and the plateau section remain explicit.

For the same actual exterior section and fast inverse as above, with their fixed recut difference retained as described below, the same proof as (28) gives

$$
\boxed{
\|F_\delta U_d\Lambda^{-1}\|\le C\sqrt\delta,
\qquad
\|\Lambda U^*F_\delta\|\le C\sqrt\delta.
}
\tag{41}
$$

For the first estimate, the bare term uses (28), while the correction uses $\rho V_d\Lambda^{-1}\in\mathcal B$, which follows from its three-half-power Hilbert gain. The second estimate is the adjoint of the stronger bare-column bound with the right factor $\Lambda$.

Consequently

$$
F_\delta Q_dF_\delta
=F_\delta^2-F_\delta U_dU^*F_\delta,
\qquad
\|F_\delta U_dU^*F_\delta\|\le C\delta.
\tag{42}
$$

The oblique complement is therefore not small on the low-child sector; its correction to the identity is small in this particular two-sided filtered placement.

Finally, nonnegativity of $h=H+CC^*$ implies

$$
\mathscr N:=\ker h=\ker H\cap\ker C^*.
\tag{43}
$$

For $n\in\mathscr N$, the actual cut penalty extraction satisfies $I^*n=0$. If $U=I$ in (37), then $Q_dn=n$ and $F_\delta Q_dn=0$. For a distinct plateau section, retain the exact term

$$
F_\delta Q_dn
=-F_\delta U_d\Lambda^{-1}(\Lambda U^*n).
\tag{44}
$$

Whenever that actual section has the graph placements in (38) and (41), this is an $O(\sqrt\delta)$ finite child column. A spatial cutoff before $F_\delta$ does not commute with it; such an ordered ground leakage must be kept separately. Equality of section names does not remove a cut or collar difference.

The relation between a normalized plateau section and the actual penalty cutoff must be stated explicitly. If $I=\chi_0U$, their difference is

$$
K_0=U-I=(1-\chi_0)U.
\tag{45}
$$

On the original exterior realization this is a fixed inner collar column. Its adjoint is a compactly supported extraction, so $\Lambda K_0^*:\mathcal D_{-s}\to L^2$ is bounded for every fixed $s$. Consequently $K_0\Lambda:L^2\to\mathcal Y_s$ is bounded. Smooth physical functional calculus gives

$$
\vartheta_*(H)K_0\Lambda:L^2\to\mathcal D_s,
\qquad
\|F_\delta K_0\Lambda\|\le C\sqrt\delta.
\tag{46}
$$

The last bound follows exactly as in (27). A corresponding fixed recut of the same fast inverse retains its compact source and the inverse's separated radial tails; after the factor $\Lambda^{-1}$ its difference has every required fixed physical moment. Those terms are included in (41). This argument does not identify unrelated section normalizations or unrelated inverse realizations. It also does not turn the collar leakage in (44) into an exact zero.

## Outer spectator conjugation

The previous child bounds tensor with the outer spectator identity. An actual lifted dressing instead depends on the spectator through its fast spectral parameter. This dependence can be controlled without differentiating the complete regular child inverse.

Use the same exterior fast inverse and write, with its fixed output recut,

$$
U_d(\lambda)=U-\theta_{\rm out}R_f(\lambda)b,
\qquad
R_f(\lambda)=(D_f-\lambda)^{-1}.
\tag{47}
$$

The form source $b=Q_fHU$ is independent of $\lambda$, because $Q_fU=0$. Fix a compact parameter set and a slightly larger complex neighborhood on which this actual fast inverse is coercive. Its already established weighted maps are holomorphic there. For every fixed integer $m$,

$$
\partial_\lambda^m R_f(\lambda)=m!R_f(\lambda)^{m+1},
\qquad
\sup_\lambda\|\rho\,\partial_\lambda^m
(U_d(\lambda)-U)\Lambda^{-1}\|<\infty.
\tag{48}
$$

The second statement also follows directly by Cauchy estimates in the actual weighted source-to-response map. It uses only the gapped fast inverse. The fixed collar terms of (45)--(46) have the same holomorphic weighted bounds when they occur in (47).

Equations (26), (41), and (48) imply

$$
\begin{aligned}
\|F_\delta\partial_\lambda^mU_d(\lambda)\Lambda^{-1}\|
&\le C_m\sqrt\delta,\\
\|S_3F_\delta\partial_\lambda^mU_d(\lambda)\Lambda^{-1}\|
&\le C_m\delta,
\end{aligned}
\tag{49}
$$

where the $m=0$ term includes the bare section estimate. These bounds are uniform on the fixed parameter set.

Let $T_y=-\Delta_y/2$ be the full outer spectator and let $\kappa\in C_c^\infty$ be a fixed kinetic cap for which all parameters $z-|p_y|^2/2$ lie in that set. Define the actual operator-valued Fourier multiplier

$$
\mathsf M_\delta(z)
=F_\delta U_d(z-T_y)\Lambda^{-1}\kappa(T_y).
\tag{50}
$$

On the compact momentum support, every required finite $p_y$ derivative of its symbol is a finite sum of the derivatives in (49), with bounded polynomial coefficients and derivatives of $\kappa$. Its operator-valued convolution kernel therefore has every required fixed weighted $L^1$ moment of size $O(\sqrt\delta)$; the kernel with $S_3$ on the output has size $O(\delta)$. Fourier integration by parts proves these statements directly.

Writing $r_y=\langle y\rangle$, weighted Schur integration gives, for every fixed real $a$,

$$
\boxed{
\begin{aligned}
\|r_y^{-a}\mathsf M_\delta(z)r_y^a\|
&\le C_a\sqrt\delta,\\
\|r_y^{-a}S_3\mathsf M_\delta(z)r_y^a\|
&\le C_a\delta.
\end{aligned}
}
\tag{51}
$$

This includes the requested $a=1$ placement uniformly in the admitted $z$ set. No derivative of $(h+T_y-z)^{-1}$ is taken. The smooth cap and actual outer relative-cone cutoffs remain in their original order; a domain depending on the outer position is not substituted for the spectator tensor realization in (47).

Equations (40)--(51) supply the actual weighted first-graph placement and the capped outer conjugation of the low dressed overlap. They do not assert unrestricted Hilbert boundedness of $Q_d$, commute it through a regular inverse, or prove the complete propagated-current estimate without that inverse's graph bounds.
