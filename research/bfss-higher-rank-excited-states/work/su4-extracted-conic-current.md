# SU(4) extracted conic current

Date: 2026-10-20. Batch: 068. Status: an exact massive extraction of the actual selected child opening, its weighted child-space estimate, and substitution into the actual outer return. The resulting formula isolates one propagated complementary Gram term without differentiating the complementary map or the child inverse. It does not establish the required global spectator-weighted bound. The unit [entry](../ENTRY.md) was reread in full.

The inputs are the actual child pencil and reconstruction in [complete child Schur lift](su4-complete-child-schur-lift.md), the outer identity in [deep child return source](su4-deep-child-return-source.md), and the support distinction in [supported coherent row](su4-supported-coherent-row.md). Every formula below first holds at nonreal parameter on its natural graph core. Boundary statements require the displayed source and target spaces.

## Actual child extraction

Keep

$$
B=h_3+T_y,\qquad
G(z)=(B-z)^{-1},\qquad
C_3=(\sqrt\gamma I_3,B_3)\otimes1_y.
\tag{1}
$$

All opening multiplicities are included in $I_3$. The finite child column $B_3$ retains its unrestricted spectator coordinate. Put

$$
D_m(z)=e+T_x+T_y+\gamma-z,
\qquad
P(z)=J_{3,d}(z)D_m(z)^{-1/2},
\qquad
F(z)=E_3(z)D_m(z)^{-1/2}.
\tag{2}
$$

The actual child source identity is

$$
(B-z)J_{3,d}=I_3D_m+E_3,
\qquad
(B-z)P=I_3D_m^{1/2}+F.
\tag{3}
$$

For several openings, $e$ is the complete finite diagonal energy matrix. The massive power uses the original holomorphic branch and the actual positive gap. Write $X^\sharp(z)=X(\bar z)^*$.

Reflection of (3), followed by the complete inverse $G$, gives

$$
\boxed{
D_m^{1/2}I_3^*G=P^\sharp-F^\sharp G.
}
\tag{4}
$$

In particular the actual opening extraction is

$$
\boxed{
I_3^*G=D_m^{-1/2}\mathcal E,\qquad
\mathcal E:=P^\sharp-F^\sharp G.
}
\tag{5}
$$

This is a massive extraction of the regular reference response. It contains no inverse of an unshifted free opening and no derivative in the spectral parameter. It retains the full $G$ in its second term.

For comparison with the whole-fine dressing, first suppose the actual maps have been identified on the padded active plateau:

$$
U=I_3,\qquad U_d=J_{3,d},\qquad U^*U_d=1.
\tag{6}
$$

Then

$$
\boxed{
U_dU^*G=P\mathcal E.
}
\tag{7}
$$

The exact cut version $1-J_{3,d}I_3^*$ is also meaningful globally without declaring it a projection. Its action on $J_{3,d}$ retains the actual cut overlap $I_3^*J_{3,d}$ rather than replacing that overlap by one.

## Weighted child estimate

On a fixed solved child-energy chart, suppress the spectator and use the actual inner weighted spaces. The accepted maps are

$$
G_3(\lambda):\mathcal Y_{3,a}\longrightarrow\mathcal D_{3,-a},
\qquad
P_3:L^2_b\longrightarrow\mathcal D_{3,b},
\qquad
F_3:L^2_b\longrightarrow\mathcal Y_{3,b+5/2}.
\tag{8}
$$

Consequently

$$
P_3^\sharp:\mathcal Y_{3,a}\longrightarrow L^2_a,\qquad
F_3^\sharp G_3:
\mathcal Y_{3,a}\longrightarrow L^2_{5/2-a}.
\tag{9}
$$

The second map follows by taking $b=5/2-a$ in the reflected adjoint bound; no spatial localization is assigned to $G_3$.

For every admitted $a>1/2$ with $a<5/2$, let
$\beta=\min(a,5/2-a)$. Equation (4) therefore proves

$$
\boxed{
D_m(\lambda)^{1/2}I_3^*G_3(\lambda):
\mathcal Y_{3,a}\longrightarrow L^2_\beta
\quad\text{bounded and norm continuous on the fixed chart}.
}
\tag{10}
$$

The massive inverse preserves these fixed spatial weights, so the same statement holds for $I_3^*G_3$, with its additional massive graph smoothing. In particular, when $1<a<5/4$, the output has the **positive** weight $a$. The whole physical response is only controlled in $\mathcal D_{3,-a}$; its selected massive opening extraction is better.

Taking the direct integral in $T_y$ preserves (10) with the **inner child weight** and uniform constants on fibers whose shifted child parameter remains in that solved chart. A fixed child theorem does not give a uniform estimate on every shifted parameter. Nor does this direct integral create a spatial $y$ weight.

The finite child extraction $B_3^*G_3$ is also bounded on the same physical source class, using the retained moments of $B_3$ and (8). After lifting, its target is $\mathbb C^{m_3}\otimes L^2_y$. It remains an infinite-dimensional parent coordinate.

## Actual outer return

Let $A$ be the original active parent source after the already justified eliminations, and retain

$$
K_A=H_4+AA^*,\qquad
R_A=(K_A-z)^{-1},\qquad
M_A=1-A^*R_AA.
\tag{11}
$$

Choose the actual coarse source inclusion $q$ and outer embedding $I_o$ so that $Aq=I_oC_3$. Let the actual outer dressed column satisfy

$$
(H_4-z)D=I_o(L_c-z)+F_o+C_\chi,
\qquad
L_c=H_3+T_y,\qquad
C_\chi=J_0[L_c,\chi].
\tag{12}
$$

Here $F_o$ is the genuine fast source, while $C_\chi$ is the original conic current. Define the complete Gram discrepancy

$$
\Gamma=A^*D-qC_3^*.
\tag{13}
$$

The exact outer identity gives

$$
(K_A-z)D=I_o(B-z)+F_o+C_\chi+A\Gamma.
\tag{14}
$$

Multiplying by $A^*R_A$ and then by $G$ proves

$$
\boxed{
A^*R_AC_\chi G
=qC_3^*G-A^*R_AI_o-A^*R_AF_oG+M_A\Gamma G.
}
\tag{15}
$$

This is an identity for the actual extracted current. It does not first estimate the unextracted physical current as a positive-weight source.

## Subtracting the matched opening

On the plateau in (6), put

$$
Q_d=1-U_dU^*.
\tag{16}
$$

Use $Q_dG=G-P\mathcal E$ from (7), and define

$$
\mathcal T_P=M_A\Gamma P-A^*R_AC_\chi P.
\tag{17}
$$

Splitting $\Gamma G=\Gamma Q_dG+\Gamma P\mathcal E$ in (15) gives

$$
\boxed{
\begin{aligned}
A^*R_AC_\chi Q_dG
={}&qC_3^*G-A^*R_AI_o-A^*R_AF_oG\\
&+M_A\Gamma Q_dG+\mathcal T_P\mathcal E.
\end{aligned}
}
\tag{18}
$$

There is no $[B,Q_d]$ term. The full current was absorbed first, and the actual matched component was subtracted afterwards.

The coefficient in (17) also has an expression with no raw conic current. Apply (14) to $P$ and use (3):

$$
\boxed{
\mathcal T_P
=A^*R_AI_oI_3D_m^{1/2}
-qC_3^*P
+A^*R_A\bigl(I_oF+F_oP\bigr).
}
\tag{19}
$$

Thus (18) retains the actual fine-base comparison, the actual fast sources, and one explicit propagated complementary Gram term. The first two terms of (19) are a principal matching expression, not automatically a compact error.

Equations (18)–(19) apply to the actual regular forcing

$$
S(f,c)=B_3c-\sqrt\gamma Ff
\tag{20}
$$

by composition on the right, with its original graph and weight placements. In particular $qC_3^*GS$ includes the complete $B_3^*GS$ row. Neither this row nor $c\in\mathbb C^{m_3}\otimes L^2_y$ is replaced by a finite parent border.

## Cut and dressing discrepancy

If the comparison section $U$ differs from the actual source section $I_3$, put
$\Delta I=I_3-U$, while keeping $U_d=J_{3,d}$. Then

$$
D_m^{1/2}U^*G
=\mathcal E-D_m^{1/2}\Delta I^*G.
\tag{21}
$$

Equation (18) remains exact for $Q_d=1-U_dU^*$ when its last factor $\mathcal E$ is replaced by the right side of (21). The factor $D_m^{1/2}\Delta I^*G$ must retain its actual graph meaning; the identity supplies no estimate for it.

If the chosen comparison dressing is instead $U_d=J_{3,d}+\Delta D$, the corresponding additional term is

$$
\bigl(M_A\Gamma-A^*R_AC_\chi\bigr)
\Delta D\,U^*G
\tag{22}
$$

in the representation with $M_A\Gamma Q_dG$ isolated. The earlier dressing difference $\Delta P_3$ is therefore not erased by choosing identical notation. All radial recut and normalization corrections remain in (21)–(22).

## Transfer limit

The new estimate (10) controls the actual selected opening extraction; it does not control the complete regular field $Q_dGS$. The remaining term in the exact extracted identity is

$$
\boxed{\Gamma Q_dG\,S(f,c).}
\tag{23}
$$

For the parent Fredholm argument, the required statement is a bounded, or compact with a specified margin, realization of (23) on the actual parent coordinate space, with **every** active extraction row included. An estimate only for the shared finite leaf does not cover a complete $22$ defect row or the persistent finite child coordinate. The existing arbitrary-form matching estimate gives certain localized extraction differences; its composition with the propagated complete child still requires proof.

The child return formula itself cannot replace $G$ in (23) by finitely many free channels plus an already controlled remainder. Its physical reconstruction is precisely

$$
(H_3+T_y-z)^{-1}C_3q
=\sqrt\gamma Pf
+G\bigl(B_3c-\sqrt\gamma Ff\bigr).
\tag{24}
$$

The unresolved regular reference appears on the right side. Applying the same return identity again is not an independent expansion of that reference. Any finite open-channel expansion of $G$ would need actual extraction and synthesis maps for all its open components, a source identity for their remainder, and a uniform weighted estimate for the resulting feedback. Finite point-spectrum count alone does not provide those maps for the continuous child.

There is also a definite weight obstruction to treating (20) as an ordinary total-radius short-range source. The $5/2$ gain of $F$ is initially an inner child gain. In a deep region $|x|\ll|y|$, neither $Ff$ nor $B_3c$ acquires the corresponding positive power of $|y|$. A cutoff at the output of $G$ cannot be moved to its source to create that power. This is why an estimate for a conic current acting on a free resolvent with total-positive forcing does not settle (23).

The translated free-product packet construction in [conic radiation weight barrier](su4-conic-radiation-weight-barrier.md) makes this source-placement obstruction explicit, including a finite child source tensored with the complete outer $L^2$ coordinate. That construction tests a generic raw-current implication; the actual extracted identity remains (18).

Finally, transporting a positive outer moment through $G_3(z-T_y)$ would require an actual spectator-weight estimate, or sufficient regularity of the operator-valued multiplier in its shifted parameter. The local Dini reference theorem provides neither an energy derivative nor nearly one outer spatial moment. No such transport is used in (4), (10), or (18).

The concrete advance is therefore the massive extraction (10) and the actual current reduction (18)–(19). They remove the need to estimate a raw current on the selected opening separately and leave the precise complete-row propagated Gram estimate (23), together with the stated identification corrections, as the remaining analytic input.
