# Contact core source control

Date: 2026-10-16. Batch: 045. Status: an actual compact-source right inverse for every finite matching source row, an explicitly evaluated finite control matrix, and the exact rank of the complete compact-cutoff source image. The derivation awaits independent review. It does not establish reachability of the previously prepared homogeneous family or a positive radiation minor. The unit [ENTRY](../ENTRY.md) was reread in full.

The input is the actual [forced matching construction](stationary-contact-global-transmission.md), with its interior poles and complete high response. This note constructs source columns from its actual adjoint interior fields. No Runge approximation, inverse through a possible global matching kernel, or new prepared wavepacket is used.

## Actual source row

Fix one physical energy and the fixed reducing ordinary sector and conjugation sign. Work in physical coordinates, or carry the exact dilation and conormal factors throughout. Write $P=H-E$, let $\Omega_i$ be the bounded interior, and retain

$$
Z=\ker(H_{i,D}-E),\qquad
\mathcal U_i(b,a)=P_i^{\rm reg}b+a,
\qquad
P\mathcal U_i(b,a)=Cb\in Z.
\tag{1}
$$

The augmented matching operator, finite coordinate space and high block are

$$
\widehat M=\widehat H-iR^*R,\qquad
\mathscr V=\operatorname{Ran}\Pi,\qquad
Q=1-\Pi,\qquad D=Q\widehat M Q.
\tag{2}
$$

Every pole coordinate lies in $\Pi$. The established coercivity makes both $D$ and $D^*$ invertible on the high boundary form spaces. For a compact source $f$ strictly inside $\Omega_i$, the exact augmented forcing and its finite reduction are

$$
\eta_f=\mathcal U_i^*f,\qquad
e_f=\mathcal E\eta_f,\qquad
\mathcal E=\Pi-\Pi\widehat M QD^{-1}Q.
\tag{3}
$$

Define the adjoint high lift and its actual interior field columns by

$$
\mathcal L_-:=\mathcal E^*
=\Pi-Q(D^*)^{-1}Q\widehat M^*\Pi,
\qquad
V_-:=\mathcal U_i\mathcal L_-.
\tag{4}
$$

Thus $\Pi\mathcal L_-=I_{\mathscr V}$ and the new source-row identity is

$$
\boxed{e_f=V_-^*f.}
\tag{5}
$$

All boundary adjoints in (3)--(5) use the established Sobolev dualities. After restriction to a compact interior set the columns of $V_-$ are smooth actual physical fields, so (5) is an ordinary volume pairing there. The lift is the adjoint high lift, not the outgoing homogeneous lift $\mathcal L$ and not the Hermitian lift $\mathcal L_H$.

## Positive contact Gram

Let $O\Subset\Omega_i$ be any nonempty regular contact volume. Choose an invariant $\chi\in C_c^\infty(O)$ with $\chi\ge0$ and $\chi>0$ on a nonempty open subset. If necessary, take the compact gauge, rotation and conjugation saturation of the chosen support, still strictly inside the core. Multiplication by $\chi$ then preserves the physical sector.

Define the actual finite matrix

$$
G_\chi:=V_-^*\chi V_-.
\tag{6}
$$

For an orthonormal coordinate basis $e_j$ of $\mathscr V$, write

$$
(b_j,a_j)=\mathcal L_-e_j,\qquad
u_j=P_i^{\rm reg}b_j+a_j.
$$

Its entries are the actual interior integrals

$$
(G_\chi)_{ij}
=\int_{\Omega_i}\chi(x)\langle u_i(x),u_j(x)\rangle\,dx.
\tag{7}
$$

In particular every pole term and its boundary high-lift correction appears inside $u_j$.

There is no unevaluated positivity hypothesis:

$$
\boxed{G_\chi>0\quad\text{on all of }\mathscr V.}
\tag{8}
$$

To prove (8), suppose $u=V_-c$ vanishes on the open set where $\chi>0$. Its inhomogeneity is $Pu=Cb\in Z$ by (1), so $Cb$ also vanishes there. Since $P(Cb)=0$, interior unique continuation first gives $Cb=0$ throughout the connected core. Now $Pu=0$, and unique continuation applied a second time gives $u=0$ throughout the core. Its boundary value is $b=0$, and then $u=P_i^{\rm reg}0+a=0$ gives $a=0$. Finally $c=\Pi\mathcal L_-c=0$. This two-step argument is necessary at an interior pole; treating every $u_j$ as homogeneous would be incorrect.

Thus (7) is a strictly positive actual source-control Gram on the entire finite coordinate space, not only on $\ker S$ or a presumed matching kernel. The proof uses the same physical matrix Schrödinger unique continuation as the earlier full contact Cauchy Gram. Its smallest eigenvalue is not asserted uniform in energy, interface radius or $h$.

## Evaluated control column

The positive matrix (6) gives the explicit compact-source map

$$
\mathcal F_\chi:=\chi V_-G_\chi^{-1}:
\mathscr V\longrightarrow C_c^\infty(O;\mathscr F_{\rm phys}).
\tag{9}
$$

Substituting (9) in the actual matching source row (5) yields

$$
\boxed{e_{\mathcal F_\chi c}=c.}
\tag{10}
$$

In particular the source columns $f_j=\mathcal F_\chi e_j$ have the exactly evaluated finite matrix

$$
\boxed{\langle e_i,e_{f_j}\rangle=\delta_{ij}.}
\tag{11}
$$

These are control-normalized columns; they are not being declared unit vectors in the physical source norm. Their exact weighted source Gram is

$$
\mathcal F_\chi^*\chi^{-1}\mathcal F_\chi=G_\chi^{-1},
\tag{12}
$$

where the weighted norm is taken on $\{\chi>0\}$ and extended by zero. Formula (9) minimizes that norm among sources with the specified finite row: after writing $f=\chi^{1/2}g$, the row map is $V_-^*\chi^{1/2}$ and its Gram is (6). Thus the source cost, possibly large, remains explicit.

No inverse of $M$ or projection away from an unknown kernel enters (9)--(11). The required operations are the actual regular interior Poisson map, the coercive adjoint high solve, finitely many compact volume integrals, and the positive finite inverse in (9).

## Full compatibility

Let $\mathcal K=\ker M=\ker M^*$. The established optical identity gives the exact global compatibility condition $P_{\mathcal K}e_f=0$. For the constructed columns it becomes

$$
\boxed{\mathcal F_\chi c\text{ is outgoing-solvable}
\iff c\perp\mathcal K.}
\tag{13}
$$

For a genuine matching eigenfield $\psi_k=\Psi_Ek$, the same source has the computed overlap

$$
\langle\psi_k,\mathcal F_\chi c\rangle
=\langle k,c\rangle,\qquad k\in\mathcal K.
\tag{14}
$$

Consequently, if $k\in\mathcal K$ is a unit finite coordinate, $f=\mathcal F_\chi k$ has a nonzero solvability-defect entry exactly equal to one. This is an obstruction to an outgoing forced solution, not evidence of a nonzero outgoing amplitude.

There is also a constructive compatible source for any specified finite coordinate $x$, with no inverse of $M$:

$$
f_x:=\mathcal F_\chi Mx,\qquad e_{f_x}=Mx.
\tag{15}
$$

The actual matched field is obtained with

$$
q_{f_x}=D^{-1}Q\mathcal U_i^*f_x,\qquad
\binom b a=\mathcal Lx+q_{f_x}.
\tag{16}
$$

It solves the complete forced equation and the complete conormal matching equation. Its radiation is

$$
\operatorname{Rad}u_x=Rq_{f_x}+Tx.
\tag{17}
$$

The first term in (17) cannot be deleted. The finite coordinate is specified only modulo $\mathcal K$, as expected. If $Mx=0$, the manufactured source in (15) is zero and the corresponding homogeneous eigenfield is not selected uniquely by forcing. No positive radiation assertion follows from (10) or (15).

## Conservative row

The same construction applies directly to the Hermitian high lift:

$$
V_H=\mathcal U_i\mathcal L_H,\qquad
G_{H,\chi}=V_H^*\chi V_H>0,\qquad
\mathcal F_{H,\chi}=\chi V_HG_{H,\chi}^{-1}.
\tag{18}
$$

The proof of strict positivity is the same two-step pole argument. Define the actual Hermitian source row $e_H(f)=V_H^*f$. Then

$$
\boxed{e_H(\mathcal F_{H,\chi}c)=c.}
\tag{19}
$$

In particular the conservative compression onto $\mathcal K_0=\ker S$ is exactly onto $\mathcal K_0$. This is controllability of a compact forcing row; it is not surjectivity of homogeneous conservative fields onto prescribed local Cauchy data.

There is an explicitly evaluable interference matrix. Choose two disjoint contact volumes $O_+$ and $O_-$ and form (18) on each. For an orthonormal basis of $\mathcal K_0$, use the columns of

$$
\mathcal F_+=\mathcal F_{H,\chi_+}|_{\mathcal K_0},\qquad
\mathcal F_-=-\mathcal F_{H,\chi_-}|_{\mathcal K_0}.
\tag{20}
$$

Their projected actual source row is $(I,-I)$, so its coefficient Gram is

$$
\boxed{
\begin{pmatrix}I&-I\\-I&I\end{pmatrix}
\quad\text{on }\mathcal K_0\oplus\mathcal K_0.
}
\tag{21}
$$

It has rank $\dim\mathcal K_0$ and the exact diagonal kernel $\{(c,c)\}$. The two sources have disjoint physical supports; their finite core forcing nevertheless cancels exactly. The ordinary source norm and its conditioning are given by (12) with the corresponding Hermitian Gram. Thus (21) is an actual interference example constructed from core fields, not from arbitrary model matrices.

The diagonal cancellation is also compatible with the full outgoing matching problem. For $k\in\mathcal K=\ker M$, the outgoing and Hermitian lifts coincide, and the actual interior eigenfield is $V_Hk$. Consequently every compact source satisfies

$$
\langle k,e_f\rangle=\langle V_Hk,f\rangle
=\langle k,e_H(f)\rangle,\qquad
P_{\mathcal K}e_f=P_{\mathcal K}e_H(f).
\tag{21a}
$$

For the paired source $f=\mathcal F_+c+\mathcal F_-c$, the whole Hermitian finite row is zero by (19), so (21a) proves exact outgoing solvability. Its high particular field must still be included, and its radiation is not determined by the vanishing finite row alone. Each separate cap source can have a nonzero obstruction when $c$ has a component in $\mathcal K$.

## Complete-cutoff rank

The controlled source class (9) must be distinguished from a complete compact cutoff source $f=Pw$, with $w\in C_c^\infty(O)$. The exact pole-sensitive calculation in [global transmission](stationary-contact-global-transmission.md#exact-cutoff-cancellation) gives

$$
\eta_{Pw}=\widehat M\binom0{P_Zw},\qquad
\boxed{e_{Pw}=M\binom0{P_Zw}.}
\tag{22}
$$

The local projection $P_Z:C_c^\infty(O)\to Z$ is onto. Indeed the finite pole Gram $P_Z\chi P_Z|_Z$ is strictly positive by unique continuation, and $w=\chi(P_Z\chi P_Z|_Z)^{-1}a$ realizes any prescribed $P_Zw=a\in Z$.

The restriction $a\mapsto M(0,a)$ is injective. If $M(0,a)=0$, its actual lift $(b,a)=\mathcal L(0,a)$ has $P_Lb=0$, satisfies $Cb=0$, and obeys the full matching equation. Pairing its boundary equation with the high vector $b$ and taking real parts gives the coercive high form, because $\langle b,C^*a\rangle=\langle Cb,a\rangle=0$. Hence $b=0$. The remaining equation is $C^*a=d_i a=0$, while $a$ has zero Dirichlet trace. Interior Cauchy uniqueness gives $a=0$.

It follows that the complete-cutoff source image has the exact rank

$$
\boxed{
\operatorname{Ran}\{e_{Pw}:w\in C_c^\infty(O)\}
=M(0\oplus Z),\qquad
\operatorname{rank}=\dim Z.
}
\tag{23}
$$

At a nonpole this rank is zero, despite the full rank control matrix (11) for arbitrary compact sources in the same volume.

For the Hermitian source row the stronger conservative cancellation is

$$
e_H(Pw)=S\binom0{P_Zw},\qquad
\boxed{P_{\ker S}e_H(Pw)=0.}
\tag{24}
$$

Thus the complete compact-cutoff source has exactly zero conservative forcing Gram at every pole and nonpole. A partition $Pw=\sum_\alpha f_\alpha$ satisfies $\sum_\alpha P_{\ker S}e_H(f_\alpha)=0$; deleting other caps or lateral collars changes this equation. Formula (24) is compatible with (19) because a general controlled compact source is not a complete cutoff of a compact field.

## Scope

The new computed objects are the identity finite source matrix (11), the disjoint-support interference Gram (21), and the exact cutoff ranks (23)--(24). Their proofs retain the actual interior pole and both high lifts. They are stronger than a conditional assertion that an unspecified Gram might be positive.

They do not evaluate the old prepared-family compression $\iota^*B_0$ or its omitted-input interference. The controlled columns depend on actual core Poisson fields and generally have different local Cauchy content from that prepared family. They also provide no uniform high-energy bound on $G_\chi^{-1}$. The global spectral question and a positive radiation minor remain open.

## Record

No script, generated data, numerical computation or executable test was added or run. The new calculation is the adjoint-high-lift factorization, the two-step pole unique-continuation proof, exact finite right-inverse algebra, and the cutoff-image rank argument. A request to delegate a distinct subtask was rejected by the agent thread limit; no descendant produced an artifact for this batch.
