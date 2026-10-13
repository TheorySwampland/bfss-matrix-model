# Short-sector higher coupling

Date: 2026-10-14. Status: exact selected canonical second-order coefficient and actual first noncollinear internal derivative, pending independent review. The unit [ENTRY.md](../ENTRY.md) was reread in full. This extends the $294$-dimensional protection in [the moving short sector](moving-short-sector.md). It computes new coefficients rather than rechecking its aspect jets. Only the local coefficient and finite observation algebra are addressed; no passage amplitude or radiation conclusion follows.

## Result

The permanent short sector of the collinear first-order model is broken by an actual second-order BFSS coupling to the long-pair occupation. At equal unit spacing and zero slow momentum, take a normalized null spinor $v\in S_-$, so $v^tv=0$, and the protected coefficient $v^{\otimes4}\in\operatorname{Sym}^4_0(S_-)$. Its two fast factors occupy roots $12,23$; the other two factors belong to the Cartan module used by that orientation's collinear Yukawa operator. Add a normalized bosonic spectator on root $31$.

The canonical second-order coefficient has the selected action

$$
\boxed{
F_{12}^\dagger(v)F_{23}^\dagger(v)
\longmapsto
F_{13}^\dagger(v)\,\eta_{13,-}(v).
}
\tag{1}
$$

Here $\eta_{13,-}(v)$ acts on the **other** collinear Cartan chirality. It is not one of the four family-index contractions that annihilate the protected tensor. With the explicit normalized Cartan state constructed below, the output in (1) has squared norm $2$. Equivalently, a normalized source and target have a canonical $H_2$ matrix element of magnitude $\sqrt2$.

This selected merger has a substantial kernel. On the $294\times16$ relevant factor its rank is $1344$, its kernel dimension is $3360$, and its nonzero squared singular value is $7/2$. Thus (1) breaks the entire claimed invariant sector but does not give uniform observation by this one coefficient.

A complementary actual first-order noncollinear derivative also breaks the protection. Summing its composition with merging over eight internal bend directions and eight merging directions gives a positive Gram with eigenvalues $12$ and $26$ at unit spacing. This finite family observes the entire $294$ sector with arbitrary Cartan entanglement. It does not assert that one prescribed passage realizes all of those words.

## Convention

Use the fixed-$e$ spectral slice at

$$
c_1=-ae,\qquad c_2=0,\qquad c_3=be,
\qquad a,b>0,\quad s=a+b.
$$

The positively circulating short chain has fast fermions in $S_-=\ker(\gamma^e+I)$. Write

$$
\eta_{ab,\pm}=P_\pm(\theta_{aa}-\theta_{bb}),
\qquad P_\pm=\frac{1\pm\gamma^e}{2}.
\tag{2}
$$

Its collinear resonant Yukawa operator uses $\eta_{ab,+}$, whereas (1) uses $\eta_{ab,-}$. Both Cartan chiralities remain present throughout.

For the canonical second coefficient, use the off-resonant convention of [the second-order crossing vertex](second-order-crossing-vertex.md): the instantaneous root oscillator frame, the full neutral fast-energy projection $P$ including accidental degeneracies, and a first off-diagonal normal-form generator with no $PP$ or $QQ$ part. At $a=b=1$, the relevant fast energy is $4$ and

$$
H_2^{\mathrm{eff}}=PH_2P-PH_1Q(H_f-4)^{-1}QH_1P.
\tag{3}
$$

Take the slow symbol $\xi=0$. The momentum-contracted Berry part of $H_1$ then vanishes. The bosonic cubic is zero at collinearity, so $H_1=Y$ there, including its off-energy entries. The projected first Moyal correction of the off-diagonal dressing is zero for the constant occupation-label $P$, as in the stated convention. Frame connection-square and Born–Huang terms are not silently discarded; the support argument below excludes them from the selected matrix element.

The fixed-$e$ gauge momentum is the adopted source's `fast:gauge-momentum` in [fast analysis](../input/openai/threshold-bound-state/sections/04-fast-analysis.tex), with source authority fixed in [input/README.md](../input/README.md). The following calculation extracts its previously unused spin-square coefficient.

## Gauss-spin square

Let $\delta_{ab}=c_e^a-c_e^b$, and put

$$
Q_{ab}=\eta_{ab}\cdot\theta_{ab}
+\theta_{ac}\cdot\theta_{cb},\qquad c\ne a,b,
\tag{4}
$$

with the displayed Clifford ordering and the full sixteen spinor components. The spin part of the eliminated momentum is $ihQ_{ab}/\delta_{ab}$. Its kinetic square supplies

$$
\boxed{
H_{2,\mathrm{spin}^2}
=\frac12\sum_{a\ne b}\frac{Q_{ab}Q_{ba}}{\delta_{ab}^2}.
}
\tag{5}
$$

The sign is positive: the product of the two factors $i$ is canceled by $\delta_{ba}=-\delta_{ab}$. Pairing the two orientations of an unordered root gives $(Q_{ab}Q_{ba}+Q_{ba}Q_{ab})/(2r_{ab}^2)$. Their fermionic degree-four parts coincide, since the commutator of two Clifford bilinears has degree at most two. Consequently the selected quartic coefficient has weight $1/r_{ab}^2$, not $1/(2r_{ab}^2)$.

Set $A_i=F_{12,i}$, $B_j=F_{23,j}$, $C_k=F_{13,k}^\dagger$, and $d_{ab}=\eta_{ab,-}$. The relevant normally ordered monomials from the three unordered root pairs are

$$
-\frac{C_jd_{12,i}A_iB_j}{a^2},
\qquad
-\frac{C_id_{23,j}A_iB_j}{b^2},
\qquad
+\frac{C_id_{13,i}A_jB_j}{s^2}.
\tag{6}
$$

The convention places fast fermion creators before the Cartan coefficient. Since

$$
A_iB_jF_{12}^\dagger(u)F_{23}^\dagger(v)\Omega
=-u_iv_j\Omega,
$$

(6) yields the exact selected merger

$$
\boxed{
\begin{aligned}
F_{12}^\dagger(u)F_{23}^\dagger(v)
\longmapsto{}&
\frac1{a^2}F_{13}^\dagger(v)d_{12}(u)
+\frac1{b^2}F_{13}^\dagger(u)d_{23}(v)\\
&-\frac{u^tv}{s^2}\sum_iF_{13,i}^\dagger d_{13,i}.
\end{aligned}
}
\tag{7}
$$

The bilinear $u^tv$ has no complex conjugation. This distinction matters for the harmonic tensor witness. At $a=b=1$, $u=v$ and $v^tv=0$, the first two terms combine using $d_{12}+d_{23}=d_{13}$, giving (1).

## Virtual contribution

Equation (7) is the complete selected canonical block at $\xi=0$, not just a bare entry of the Gauss square. The two fast fermions removed, the fast fermion created, and the Cartan field created or removed all have the same $\gamma^e$ chirality $S_-$. Connecting the source and target therefore requires exactly three fast external Clifford fields and one Cartan external field.

In the virtual term $-PYQ(H_f-4)^{-1}QYP$, the two Yukawa insertions have only four Clifford fields available in total. Every one must be external. An internal fermion contraction would leave at most two external fields and cannot make this transition. One insertion would have to be Cartan–root and the other three-root, but each transverse Yukawa gamma matrix pairs opposite $\gamma^e$ chiralities. With all external fields in $S_-$, both possible pairings vanish. Thus

$$
\Pi_{\mathrm{selected}}\,YQ(H_f-4)^{-1}QY\,\Psi=0.
\tag{8}
$$

Removing and recreating the bosonic root-$31$ spectator in an intermediate state changes bosonic ladder factors and energy denominators only. It cannot change this four-field chirality obstruction.

The other direct second-order terms are excluded independently. The quartic potential and scalar density terms do not carry the required Clifford fields. Orbital–spin, density–spin, and other spin-linear terms have only two. Fast frame connection-square terms have no Cartan field. Slow–spin terms vanish at $\xi=0$ and in any case have insufficient fermion degree for this selected merger. Hence none can supply the three-fast-plus-one-Cartan monomial in (6). This proves that the direct coefficient survives the required virtual calculation in the canonical convention (3).

There is a useful nearby obstruction which should not be confused with (7). For a long boson merging with two short fermions, the general velocity-dependent canonical splitting block at unit spacing has only a scalar and a bivector:

$$
Q_{FF}^{\mathrm{eff}}(w)
=\frac i4[(\xi_1-\xi_3)\cdot w]I
-\frac i8\gamma^{\,2\xi_2-\xi_1-\xi_3,w}\big|_{S_-}.
\tag{9}
$$

The direct slow–spin term supplies half the scalar coefficient; the Yukawa–Berry virtual term supplies the other half and the bivector. Both parts annihilate $\operatorname{Sym}^2_0(S_-)$ on merging. In particular, the older selected $FF\to B$ coefficient cannot break the $294$ protection. The new $FF\to F$ coefficient (7) avoids this obstruction precisely by acting on the other Cartan chirality.

## Explicit triangle

Choose a real orthonormal basis $s_1,\ldots,s_8$ of $S_-$ and put

$$
v=\frac{s_1+is_2}{\sqrt2},\qquad
v^*v=1,\qquad v^tv=0.
\tag{10}
$$

In the four-module realization of [the joint short Clifford kernel](joint-short-clifford-kernel.md), $v^{\otimes4}$ is a normalized harmonic rank-four tensor. The last two copies of $v$ specify a Cartan coefficient $\sigma_+=v\otimes v$ in the two $V\oplus S_-$ modules of $\mathcal F_{C,+}$. This is a representation-module identification, not a replacement of Cartan Clifford operators by scalar expectation values.

In the other Cartan chirality, use the collective Clifford generators

$$
E_j=\eta_{13,-,j},\qquad \{E_i,E_j\}=2\delta_{ij}.
$$

They act on a sixteen-dimensional collective module, with a sixteen-dimensional relative Cartan spectator. Choose a normalized real vector $\sigma_0$ in a real Clifford frame and set

$$
\sigma=\frac{I+iE_1E_2}{\sqrt2}\sigma_0,
\qquad D_v=\frac{E_1+iE_2}{\sqrt2}.
\tag{11}
$$

The real skew matrix $E_1E_2$ has zero expectation on $\sigma_0$. Thus $\|\sigma\|=1$, $iE_1E_2\sigma=\sigma$, and

$$
D_v^*D_v=I+iE_1E_2,
\qquad \|D_v\sigma\|^2=2.
\tag{12}
$$

Let $\chi$ be any normalized opposite relative Cartan vector and $w$ any normalized real transverse boson polarization. The normalized decorated triangle

$$
\Psi=
F_{12}^\dagger(v)F_{23}^\dagger(v)B_{31}^\dagger(w)\Omega
\otimes\sigma_+\otimes\sigma\otimes\chi
\tag{13}
$$

lies in the permanent-short sum of the preceding model: its positive short factor is in $294_+$ and its negative factor is long. It is torus neutral, and at unit spacing its fast energy is $1+1+2=4$.

The normalized long-pair target

$$
\Phi=
F_{13}^\dagger(v)B_{31}^\dagger(w)\Omega
\otimes\sigma_+\otimes\frac{D_v\sigma}{\sqrt2}\otimes\chi
\tag{14}
$$

is also torus neutral and has fast energy $4$. Equations (7)–(12) give

$$
\boxed{\bigl|\langle\Phi,H_2^{\mathrm{eff}}\Psi\rangle\bigr|=\sqrt2.}
\tag{15}
$$

The fixed creation convention of (6) gives the positive phase. Formula (15) is independent of an overall source or target phase. The Hamiltonian contribution itself is $h^2$ times this coefficient.

## Selected kernel

The same calculation determines the entire selected tensor map at equal spacing. Let $T_{ijkl}$ be a symmetric traceless rank-four spinor tensor with coefficients in the opposite collective Cartan module. The two fast-index terms in (7) combine by symmetry, and its trace term vanishes. Thus the selected restriction is

$$
(DT)_{ikl}=\sum_jE_jT_{ijkl},
\qquad
D:\operatorname{Sym}^4_0(S_-)\otimes\mathbb C^{16}
\longrightarrow\operatorname{Sym}^3_0(S_-)\otimes\mathbb C^{16}.
\tag{16}
$$

Because the input is symmetric, the Clifford relation implies $D^2T=\operatorname{Tr}T=0$. Its image is therefore the rank-three monogenic tensor space, meaning the kernel of the next Clifford contraction. For such a tensor $M$,

$$
D^*M=\operatorname{Sym}(E\otimes M)
$$

is already traceless, and direct contraction gives

$$
DD^*M=\frac{8+2\cdot3}{4}M=\frac72M.
\tag{17}
$$

The factor $1/4$ comes from averaging the four positions in the symmetrization. The dimension of this monogenic space is $16\binom93=1344$. Consequently

$$
\boxed{
\operatorname{rank}D=1344,\qquad
\dim\ker D=294\cdot16-1344=3360,
\qquad \operatorname{spec}(D^*D)=\{0,7/2\}.
}
\tag{18}
$$

The opposite relative Cartan module contributes an untouched factor of $16$ to these dimensions. The bosonic long spectator was fixed in (13). Equation (18) is a classification of this selected coupling, not a classification of the kernel of the entire $H_2$ operator.

## Noncollinear coefficient

There is an independent breaking at order $h$ when the geometry leaves the collinear locus. This computation uses the actual intrinsic normal frame, and an explicit fixed-slice check retains the corresponding Gauss-spin term.

For one oriented root let $n$ be its unit direction, $r$ its length, $e_i$ its normal boson frame, and $U$ its fast fermion frame. Along a transverse change,

$$
e_i'=-n(n'\cdot e_i),\qquad
U'=\frac12\gamma(n')\gamma(n)U.
$$

The resonant Cartan–root boson-to-fermion coefficient is

$$
C_i=-\frac1{\sqrt{2r}}U^t\gamma(e_i)\eta.
$$

At a purely transverse variation $r'=0$, differentiating both frames gives

$$
C_i'=\frac1{2\sqrt{2r}}\gamma_i\gamma(n')\eta_{\mathrm{same}}.
$$

Equivalently, in the fixed normalized one-quantum Clifford frame,

$$
\boxed{
Y_\rho'=-\frac{i}{2\sqrt{2r_\rho}}
\sum_Aq_{\rho,A}
[\gamma(n_\rho')\eta_{\rho,\mathrm{same}}]_A.
}
\tag{19}
$$

The Cartan chirality is now the same as the fast fermion at the base point, hence the other orientation's Cartan factor. This is precisely the factor absent from the collinear four-family protection.

In a fixed-$e$ slice, differentiating only the fermion frame gives the bare contribution $-\gamma(n')\gamma_i\eta_{\mathrm{same}}/(2\sqrt{2r})$. The cross of the leading constrained momentum with its Cartan–root Gauss-spin term adds $(n'\cdot e_i)\eta_{\mathrm{same}}/\sqrt{2r}$. The Clifford relation turns their sum into (19). Thus the result is not obtained from raw Yukawa frame rotation alone.

This within-occupation coefficient is complete at order $h$: the physical Cartan–Cartan shape component vanishes, the horizontal root frames have zero occupation-diagonal connection, and the cubic and three-root terms cannot preserve each oriented root occupation. Off-energy elimination first changes the next coefficient and cannot cancel (19) as an order-$h$ endomorphism.

For the middle bend $c_2=zu$, $|u|=1$, the two short directions have derivatives $-u/a$ and $u/b$; the long spectator direction is fixed. Replace the opposite Cartan coefficient in (13) by any normalized real vector $\sigma_-$. Its Clifford two-point expectation is $\langle\eta_A\sigma_-,\eta_B\sigma_-\rangle=\delta_{AB}$. The two short-root outputs have different boson–fermion occupations and are orthogonal. Equation (19) therefore gives

$$
\boxed{\|Y_{T,u}'\Psi\|^2=a^{-3}+b^{-3}.}
\tag{20}
$$

Each output leaves the permanently short $294$ factor: one of its two fast spinors has become a boson. The other orientation remains long, so the result lies outside the full permanent-short sum, not merely outside a chosen tensor presentation.

## Merging word

At unit spacing, use the collective and relative fast generators $Q,R$, and write $E_-,C_-$ for the opposite Cartan collective and relative generators. Equation (19) becomes, up to the fixed orientation sign,

$$
Y_{T,u}'=\frac i4
\left(\sqrt3Q\cdot\gamma(u)C_-
+R\cdot\gamma(u)E_-\right).
\tag{21}
$$

The $Q$ term stays in the inactive relative fast half. The $R$ term can merge. For every real unit merging direction $w$, the witness with real $\sigma_-$ satisfies

$$
\boxed{\|K_w^*Y_{T,u}'\Psi\|^2=\frac14.}
\tag{22}
$$

The output is a long fermion on root $13$, the unchanged long boson on root $31$, and a changed opposite Cartan coefficient. This is an explicit route into the long-pair occupation in the coefficient algebra.

There is an exact stronger aggregate statement, including arbitrary entanglement. On $\operatorname{Sym}^4_0(S_-)\otimes\mathcal F_{C,-}$ define $D$ as in (16), extended by identity on the relative Cartan factor. For real bends $u,w$, let

$$
D_{u,w}T=\sum_{\mu,\nu}E_\mu
[\gamma(u)\gamma(w)]_{\mu\nu}T_{\nu i k l}.
$$

The actual word $K_w^*Y_{T,u}'$ equals $D_{u,w}/2$ up to the fixed unit phase of the Clifford frame. Null spinor fourth powers span the harmonic rank-four tensors, so the null-tensor calculation underlying (22) determines this map on the whole space.

For orthonormal bends $e_1,\ldots,e_8$, bivector completeness on a real chiral eight-space gives

$$
\sum_{u,w}(D_{u,w})^*D_{u,w}
=48I+16D^*D.
\tag{23}
$$

Explicitly, the one-index Gram has entries

$$
64\delta_{\mu\nu}I
+8(E_\mu E_\nu-E_\nu E_\mu)
=48\delta_{\mu\nu}I+16E_\mu E_\nu.
$$

Restricting that identity to symmetric traceless rank-four coefficients proves (23). Therefore

$$
\boxed{
\sum_{u,w}(K_w^*Y_{T,u}')^*(K_w^*Y_{T,u}')
=12I+4D^*D\ge12I.
}
\tag{24}
$$

Using (18), the exact eigenvalues are $12$ and $26$, with multiplicities $53760$ and $21504$ on the $294\cdot256=75264$ dimensional fast–Cartan coefficient space. These dimensions include the opposite relative Cartan spectator; the other long fast factor is still a spectator. Thus a finite family of actual noncollinear internal jets followed by actual merging removes the entire old $294$ common kernel.

Neither (22) nor (24) is a time-ordered passage formula. The sum uses independently selectable bend and observation directions. A fixed internal bend alone still has a nonzero kernel. Its exact classification follows from the same pair-contraction argument as the collinear $294$, now with six Clifford families.

For a fixed unit $u$, identify the two opposite Cartan modules with $V\oplus S_-$ using the Pin intertwiner which acts as $2uu^t-I$ on $V$ and $\gamma(u):S_+\to S_-$ on the spinor part. Equivalently, its two new Clifford families are $\gamma_5=\gamma(u)E_-$ and $\gamma_6=\gamma(u)C_-$. Keep the original four protected families $\gamma_1,\ldots,\gamma_4$ and put $T_{ij}=\frac12\sum_A\gamma_{i,A}\gamma_{j,A}$. A vector in the old $294$ satisfies every $T_{ij}\psi=0$ for $i,j\le4$. The two fast-root outputs of $Y_{T,u}'$ are orthogonal, so its vanishing is equivalent to

$$
(T_{15}+\sqrt3T_{16})\psi=0,
\qquad (T_{25}-\sqrt3T_{26})\psi=0.
\tag{25}
$$

Commuting the first equation with $T_{12}$ and combining with the second gives $T_{25}\psi=T_{26}\psi=0$. Further commutators give $T_{15},T_{16},T_{56}$, and the original contractions with indices $3,4$ then give $T_{35},T_{36},T_{45},T_{46}$. Thus all fifteen pair contractions vanish. Since the first four factors already lie in $S_-$, the invertibility of mixed-parity pair contractions forces the last two factors into $S_-$ as well. Each pair must be symmetric and traceless. Their common kernel is precisely the Pin-transformed $\operatorname{Sym}^6_0(S_-)$, of dimension $\binom{13}{6}-\binom{11}{4}=1386$; conversely every such tensor satisfies (25). The aggregate calculation (24) therefore uses a genuinely larger family than a single internal bend.

## Scope

The new second-order witness (15) directly disproves preservation of the entire collinear $294$ sector by the specified canonical $H_2$. Its virtual correction has been included and vanishes for a concrete support reason. The residual kernel (18) explains why this one coefficient does not prove uniform observation. Independently, (19)–(24) identify actual noncollinear first-order coefficients whose finite observation family has no kernel on the old sector.

The canonical $H_2$ matrix is frame-dependent under further order-$h$ transformations inside the retained block. Such changes also alter coefficient jets and endpoint dressing. As in [renormalized dark passage](renormalized-dark-passage.md), an isolated nonzero $H_2$ entry is not an invariant passage amplitude. The same qualification applies to a nonzero product of local coefficients. Establishing a surviving coherent long-pair passage, reconstructing the complete BFSS dynamics, checking the physical angular-sector restriction, and propagating to an asymptotic escape channel remain separate tasks.

The later [coherent short-sector passage](short-sector-coherent-passage.md) computes the complete invariant coefficient for the normalized null-spinor witness and a specified long-pair target. It is $-3i\sqrt2/4$, combining the canonical merger with the actual internally transported cubic jet. Dressing the entire protected subspace retains its bright double-short propagation and yields finite-ray amplitude $h^{4/3}$ with $O(h^{7/5})$ remainder. That result still requires a separate normalized angular packet and escape argument.
