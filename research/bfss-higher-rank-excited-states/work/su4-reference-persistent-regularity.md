# SU(4) reference persistent regularity

Date: 2026-10-20. Batch: 058. Status: shifted-reference versions of the physical embedding estimate, the persistent-current approximation, and the local Dini transfer. Every spectral factor below belongs to the actual reference Hamiltonian. The argument uses a separately realized common filtered generator; it does not construct that generator or assert global second-commutator regularity of the recursive penalty. These deductions await independent review. The unit [entry](../ENTRY.md) was read in full.

## Shifted form calculus

Use the positive operators of [inherited threshold reference](su4-inherited-threshold-reference.md):

$$
h_m=H_m+V_m,\qquad m=2,3,4,
\qquad V_m\ge0,\quad V_m\in\mathcal B.
\tag{1}
$$

At rank four, $h_4$ denotes the candidate before any final parent finite probe. The exact $V_3$ includes its already chosen finite probe. Put $\mathcal V_m=D((h_m+1)^{1/2})$ and, on a complete product, $\mathcal V_a=D((K_a^{\rm r}+1)^{1/2})$. These are precisely the original charge-form domains, with equivalent norms. In particular no modified supercharge is introduced.

The actual geometric flows preserve these spaces because they preserve the original charge graphs. The weak potential current proved in [inherited penalty comparison](su4-inherited-penalty-comparison.md), together with the original charge current, gives

$$
B_m=i[h_m,G_m]\in\mathcal B(\mathcal V_m,\mathcal V_m^*).
\tag{2}
$$

The core identity and flow invariance give form $C^1(G_m)$ regularity. The form resolvent identity, followed by almost-analytic functional calculus, therefore proves, for $u\in C_c^\infty(\mathbb R)$,

$$
u(h_m):\mathcal H_m\longrightarrow\mathcal V_m,\qquad
[G_m,u(h_m)]:\mathcal H_m\longrightarrow\mathcal V_m
\tag{3}
$$

boundedly. For the second assertion use
$[G_m,(h_m-z)^{-1}]=(h_m-z)^{-1}[h_m,G_m](h_m-z)^{-1}$, with the left resolvent acting from $\mathcal V_m^*$ into $\mathcal V_m$. Its nonreal-parameter bounds are polynomial. The same statement holds for every complete shifted product and its complete geometric generator. Neither $[V_m,H_m]=0$ nor $h_m\in C^2(G_m)$ is used.

## Physical embedding with shifted factors

Write $I_a=L_a^*$ for the actual cut Gaussian embedding, with its original output cutoff, and let $g_a$ be the complete geometric product generator. The proved estimates in [double-spectator regularity](su4-double-spectator-regularity.md), equations (8)--(9), become

$$
I_a:\mathcal V_a\longrightarrow\mathcal V_m,\qquad
I_a^*:\mathcal V_m\longrightarrow\mathcal V_a,\qquad
E_a=G_mI_a-I_ag_a:\mathcal V_a\longrightarrow\mathcal H_m.
\tag{4}
$$

Only equivalent form norms have changed. Thus their constants remain uniform in every untruncated center.

For $K_{211}^{\rm r}=h_2+T_y+T_z$ and $g_{211}=G_2+a_y+a_z$, define

$$
T_L=\eta(h_4)I_{31}
(F_3(h_3)\otimes1_z)(I_{32}\otimes1_z)
\kappa_L f(K_{211}^{\rm r}),
\qquad
\kappa_L=\kappa(\langle B_2\rangle/L).
\tag{5}
$$

Here $\eta$ is supported inside the plateau of the broad factor defining the parent filtered generator. The middle factor is a function of $h_3$, including its noncommuting inherited penalty.

For $\mathcal I=I_{31}(F_3(h_3)\otimes1)(I_{32}\otimes1)$, the exact telescoping identity is

$$
\begin{aligned}
G_4\mathcal I-\mathcal I g_{211}
={}&E_{31}(F_3(h_3)\otimes1)(I_{32}\otimes1)\\
&+I_{31}([G_3,F_3(h_3)]\otimes1)(I_{32}\otimes1)\\
&+I_{31}(F_3(h_3)\otimes1)(E_{32}\otimes1).
\end{aligned}
\tag{6}
$$

The first and last terms are bounded on the complete shifted product form graph by (4). The middle term uses (3). The cutoff $\kappa_L$ is uniformly bounded on that graph: its charge commutator is $O(L^{-1})$, and the bounded penalty changes only the norm equivalence. Also $[g_{211},\kappa_L]$ is uniformly bounded, because $G_2$ has field $B_2+O(1)$ and both center generators commute with $\kappa_L$. Finally $f(K_{211}^{\rm r})$ maps into the product form graph and has bounded geometric commutator by (3). Consequently

$$
\sup_{L\ge1}\|G_4T_L-T_Lg_{211}\|<\infty.
\tag{7}
$$

If the separately realized parent generator is
$A_{4,0}=\overline{F_4(h_4)G_4F_4(h_4)}$, then the plateau identity

$$
A_{4,0}\eta(h_4)-\eta(h_4)G_4
=F_4(h_4)[G_4,\eta(h_4)]
\tag{8}
$$

and a bounded correction $D_4$ give the same bound with $A_{4,0}+D_4$ on the left. Domain inclusion follows by the core identity and closedness, as in the original embedding proof. Equivalently, test the weak identity against the physical geometric core: its bounded right side identifies the distributional geometric derivative in $\mathcal H_4$, hence membership in $D(G_4)$, before applying (8). No cutoff in $y$ or $z$ is introduced.

## Quantitative class and cut lift

The approximation property needed here is

$$
\|c-c_L\|\le CL^{-\epsilon},\qquad
c_L\in C^1(G_m),\qquad
\|c_L\|+\|[G_m,c_L]\|\le C(1+L)^p,
\qquad \epsilon>0.
\tag{9}
$$

When $c$ is spectrally localized, take all $c_L$ in the same fixed, slightly enlarged $h_m$ band. The approximants need not have compact physical support after spectral filtering or finite-time propagation.

For a child operator $d$, the direct cut-lift argument only needs

$$
d\otimes1_C\in\mathcal B(\mathcal V_a),\qquad
[g_a,d\otimes1_C]\in\mathcal B.
\tag{10}
$$

Compact child energy support is one sufficient condition for the first assertion, but not a necessary one. With shifted smooth endpoint factors, the weak product rule of equations (26)--(28) of the double-spectator note gives

$$
\begin{split}
\mathcal L_{u,v}(d)&=u(h_m)I_a(d\otimes1_C)I_a^*v(h_m),\\
\|[G_m,\mathcal L_{u,v}(d)]\|
&\le C_{u,v}\bigl(\|d\otimes1_C\|_{\mathcal B(\mathcal V_a)}
+\|d\|+\|[G_{\rm ch},d]\|\bigr).
\end{split}
\tag{11}
$$

For example, the term $u(h_m)E_a(d\otimes1_C)I_a^*v(h_m)$ is bounded by (3)--(4) and (10). Its adjoint handles the opposite defect term. The remaining terms use (3) and the middle commutator in (10). This proves a bounded weak commutator on the geometric core and hence $C^1(G_m)$ regularity. It is a statement about the actual cut lift, uniform in the spectator.

If $d_L$ has a common compact child $h_{\rm ch}$ support, then

$$
\|d_L\otimes1_C\|_{\mathcal B(\mathcal V_a)}
\le C_\Lambda\|d_L\|.
\tag{12}
$$

Indeed the child output form energy is bounded by its fixed spectral band and the center kinetic energy commutes with the child operator. Applying (11) to (9) therefore transfers the same approximation property to the cut lift. Repeating it transfers the property through both spectators.

## Potential current at rank three

Set

$$
p_2=i[V_2,G_2].
\tag{13}
$$

This is a finite-rank operator with columns in the span of the positive point columns of $V_2$ and their $G_2$ images. Those columns are Schwartz. The balanced field and the finitely many coefficient derivatives used here have polynomial growth, so their $G_2$ and $G_2^2$ images belong to the required charge form graphs. It follows that $p_2$ maps $\mathcal H_2$ boundedly into $\mathcal V_2$, and that $[G_2,p_2]$ is bounded. Tensoring with a center preserves its form graph: the center kinetic form commutes with $p_2$. Thus (10) applies directly, without first asserting a compact $h_2$ support for $p_2$. Internal cutoffs also give arbitrarily fast norm approximation with polynomial geometric commutator bounds.

For one actual inner embedding the exact weak identity is

$$
[G_3,I_{32}V_2I_{32}^*]
=E_{32}V_2I_{32}^*
+I_{32}[G_2,V_2]I_{32}^*
-I_{32}V_2E_{32}^*.
\tag{14}
$$

The first and last terms have a decaying exterior bound after fixed shifted endpoint factors. This decay uses the following parts of the actual proof, rather than the uniform conclusion (4) alone.

* On a product plateau, common Euler scaling cancels exactly, and the defect is the multiplication term $-i\,b_2\cdot\partial_{B_2}\omega$, of size $O(R^{-1})$. Fixed fast-cutoff derivatives are rapidly decreasing.
* On the padded low-potential overlap, the difference field has size $O((|Y|+|Y|^2)/R)$ and first derivative $O(R^{-1})$. The weighted kinetic estimate gives $O(R^{-1/2})$ from the complete form graph to the Hilbert space, as in equations (14)--(15) of the double-spectator proof.
* Slow-ratio and frame-cutoff derivatives have zero common Euler part; the bounded child-field correction gives the inverse-radius remainder. Internal-ratio transitions acting on the positive point columns have Schwartz tails.
* Compact activation pieces are included in the finite-radius approximation. For the remaining coercive activation and fixed-fast collars, use the coercive energy-graph tail, equation (10) of [current compression](su4-resolvent-current-compression.md), together with the retained compact-fast Gaussian. With a shifted endpoint this tail still holds: $F(h_3)=(H_3+1)^{-1}(H_3+1)F(h_3)$ and $(H_3+1)F(h_3)$ is bounded because $V_3$ is bounded. No overlap estimate is extended into a coercive region.

The $V_2$ factor makes the retained internal coordinate compact up to rapid norm tails. Consequently the two defect terms in (14), sandwiched by $F_3(h_3)$, are compact with a positive power tail. Their finite-radius approximants have polynomial local derivative bounds. Truncate the original kernels in both physical slots, including a sufficiently large internal positive-column cutoff, before applying the endpoint spectral factors. Commuting $G_3$ through the endpoints uses (3); differentiating the truncated kernel costs only a polynomial in its radius. Local ellipticity supplies the finite derivatives needed here. For these penalties that elliptic step is valid because their local kernels, all required local derivatives, and finite-column tails have the recorded polynomial bounds; it is not being inferred for an arbitrary bounded nonlocal perturbation.

The finite probe term $i[W_3,G_3]$ has finite-rank smooth columns with the recorded moments and has the same approximation property. Thus

$$
\begin{aligned}
c_3&=F_3(h_3)i[V_3,G_3]F_3(h_3)\\
&=F_3(h_3)\sum_b I_{32,b}(p_2\otimes1_y)I_{32,b}^*F_3(h_3)
+K_3^V,
\end{aligned}
\tag{15}
$$

where $K_3^V$ is compact with the quantitative approximants just described. The displayed cut lift belongs to $C^1(G_3)$ by (11) and the full graph-preserving argument for $p_2$. Keeping that term exact and approximating $K_3^V$ proves (9) for $c_3$. Every approximant has the fixed $h_3$ endpoint support. The cut lift in (15) persists along $y$; no compactness assertion is made about it.

## Form-norm spectral insertion

Potential-current insertion needs more than Hilbert-space compactness. Write $X=L_aF(h_4):\mathcal H_4\to\mathcal V_a$, and choose $f=1$ near the support of $F$. The shifted extraction identity is

$$
(K_a^{\rm r}-z)L_a-L_a(h_4-z)
=S_a\mathcal F_a+\mathcal F_aQ_4+\mathcal G_a.
\tag{16}
$$

Here the charge defect has its established inverse-radius form-graph bound, and $\mathcal G_a$ has the additional $R^{-3/2}$ bound. The resolvent difference obtained from (16), with the smooth right factor $F(h_4)$ retained, takes values in $\mathcal V_a$. To see this explicitly, positivity gives

$$
(K_a^{\rm r}+1)^{1/2}R_a(z)S_a\in\mathcal B,\qquad
Q_4R_{h_4}(z):\mathcal H_4\longrightarrow D(Q_4),
\tag{17}
$$

where the first bound follows by writing the product as
$(K_a^{\rm r}+1)R_a(z)(K_a^{\rm r}+1)^{-1/2}S_a$.
The second uses $H_4R_{h_4}(z)\in\mathcal B$, a consequence of the bounded perturbation. Thus each of the three terms of (16), after the two resolvents, has the needed output form norm.

Apply the annular cutoff to the original defect, with fixed padding, before its resolvents. The same weighted resolvent commutator estimates used in the shifted insertion propagate the exterior power bound to this form norm. On a finite-radius truncation the right smooth reference factor supplies local elliptic regularity; in particular the term $\mathcal F_aQ_4R_{h_4}(z)F(h_4)$ is locally smoothing, although that conclusion would not follow from two bare resolvents alone. Rellich compactness then holds into the output form graph after the bounded maps (17). Integrating the polynomial nonreal bounds in almost-analytic calculus proves

$$
Z=(1-f(K_a^{\rm r}))X:
\mathcal H_4\longrightarrow\mathcal V_a
\quad\text{compact with a positive power approximation tail}.
\tag{18}
$$

All finite-radius approximants retain polynomial local graph bounds. The same argument works at child rank.

For a model current $B_a:\mathcal V_a\to\mathcal V_a^*$, insertion is now the genuine form identity

$$
X^*B_aX-(f(K_a^{\rm r})X)^*B_a(f(K_a^{\rm r})X)
=Z^*B_aX+X^*B_aZ-Z^*B_aZ.
\tag{19}
$$

Each term is compact because (18) is compact into $\mathcal V_a$. For the present potential current, its truncated form kernels have only the local finite-order coefficients and rapid finite-child tails appearing in (14) and its recursive counterpart. Keep both kernel slots, truncate those tails, and only then differentiate the compact approximant. Equations (3), (17), and the polynomial local derivative bounds give (9) for this compact insertion error. This is not an inference that an arbitrary compact operator, or an arbitrary bounded model form, has a Dini modulus.

After total model-energy insertion, the broad child factor is exact: $K_{31}^{\rm r}=h_3+T_z\ge h_3$, and these two product summands commute, so a child factor equal to one on the admitted total band can be inserted on each side of the model current. This uses the actual $h_3$; it never compares noncommuting spectral projections of $H_3$ and $h_3$.

## Potential current at rank four

Apply the first-current comparison of the inherited-penalty note, then (18)--(19). The $31$ retained potential current is a cut lift of $c_3$ in (15), with optional smooth total-product factors. The $22$ and $211$ retained currents are the corresponding lifts of $p_2$, with the symmetric sum in $22$. Total-product factors belong to $C^1(g_a)$ by (3) and preserve the product form graph.

Use the approximants for $c_3$ and $p_2$ in (11)--(12). Add the compact approximants for the physical first-current comparison and the form-norm insertion errors. This proves (9) under $G_4$ for

$$
P_4=\eta(h_4)i[V_4,G_4]\eta(h_4).
\tag{20}
$$

The two center variables are unrestricted throughout. In particular the inner persistent term is handled by the recursive graph estimate, not by cutting off the full SU(3) radius.

The original geometric current $i[H_4,G_4]$ has a bounded derivative on the original form graph by the established true-flow calculation. That graph is unchanged. Its sandwich by $\eta(h_4)$ is therefore $C^1(G_4)$ using the graph-valued commutator (3). Combining it with (20) proves a Dini orbit for the complete shifted base current $\eta(h_4)i[h_4,G_4]\eta(h_4)$.

## Rank-two filter change

The old complete SU(2) current must be reexpressed before using shifted factors. Write

$$
a_2=F_2(H_2)G_2F_2(H_2)+d_2^{\rm old},
\qquad
F_0=F_2(H_2),\quad F_1=F_2(h_2).
\tag{21a}
$$

The established $a_2$ annihilates the included positive point projection $\pi_2^+$, and hence commutes with $V_2$. Its shifted representation is the exact identity

$$
a_2=F_1G_2F_1+d_2^{\rm r},\qquad
d_2^{\rm r}=d_2^{\rm old}+F_0G_2F_0-F_1G_2F_1.
\tag{21b}
$$

Indeed $H_2$ and $h_2$ commute, and

$$
\Delta=F_1-F_0
=\sum_{e\in(0,M]\cap\sigma_{\rm p}(H_2)}
\bigl(F_2(e+\gamma)-F_2(e)\bigr)P_e
\tag{21c}
$$

has finite-rank Schwartz columns. The filter difference in (21b) is
$-F_0G_2\Delta-\Delta G_2F_0-\Delta G_2\Delta$.
Each term extends boundedly and has finite rank, because $G_2\Delta$ is bounded finite rank and the opposite product is its adjoint before the bounded endpoint factor. The positive-column moments, their geometric derivatives, and the original smooth functional calculus give the same polynomial-commutator approximation property for this finite-rank addition.

Both $F_0$ and $F_1$ have one fixed compact $h_2$ energy support after enlarging it once: the only change of energy is the finite shift on $\pi_2^+$. The old correction has fixed compact $H_2$ support and therefore also fixed compact $h_2$ support. Thus $d_2^{\rm r}$ has the common shifted support required by (12). The operator $a_2$ itself, and the identity $[h_2,a_2]=[H_2,a_2]$, have not changed. In the remaining formulas the symbol $d_2$ means $d_2^{\rm r}$, not $d_2^{\rm old}$.

## Actual finite-time child correction

The compact child source for the fixed reference $h_3$ has approximants $K_L$ satisfying (9), all in a fixed compact $h_3$ band. Choose a smooth $\eta_1=1$ on that band and put

$$
U_t=e^{ith_3}\eta_1(h_3).
\tag{21}
$$

For the actual fixed averaging time $T$, (3) gives
$\sup_{|t|\le T}\|[G_3,U_t]\|<\infty$.
There is also an explicit bounded-generator proof: choose $g\in C_c^\infty$ with $g(\lambda)=\lambda$ on the common band, set $W_t=e^{it g(h_3)}$ and $b_g=\|[G_3,g(h_3)]\|$, and use $\|[G_3,W_t]\|\le |t|b_g$. Then $U_tK_LU_t^*=W_tK_LW_t^*$ exactly. No unfiltered commutator with $e^{ith_3}$ is required.

Define

$$
d_{3,T,L}=\int_0^T(1-t/T)U_tK_LU_t^*\,dt.
\tag{22}
$$

Its norm error is at most $(T/2)\|K-K_L\|$, and its geometric commutator is bounded by

$$
\frac T2\|[G_3,K_L]\|
+\frac{T^2}{3}b_g\|K_L\|.
\tag{23}
$$

Thus it satisfies (9), retaining the same reference energy support. Its Hamiltonian-current approximants can be taken from the exact identity

$$
i[h_3,d_{3,T,L}]
=T^{-1}\int_0^T U_tK_LU_t^*\,dt-K_L.
\tag{24}
$$

The construction does not require a moment of an auxiliary eigenvector, an infinite-time regularity estimate, or a second $h_3$ commutator. Literal spatial support is not preserved by (21), and is not claimed.

Start with the established SU(2) correction approximants, using fixed smooth $h_2$ endpoints on the relevant band. The actual persistent correction

$$
D_{32}=F_3(h_3)\sum_b I_{32,b}d_2I_{32,b}^*F_3(h_3)
\tag{25}
$$

has (9) by (11). Add (22) and any already specified finite smooth correction. The resulting actual complete child correction $d_3$ has approximants $d_{3,L}$ satisfying (9), with one common compact $h_3$ support. It includes the finite-time compact average for $h_3$ itself.

## Parent correction and local transfer

The actual parent correction is

$$
D_4=F_4(h_4)\sum_a I_ad_aI_a^*F_4(h_4),
\tag{26}
$$

where $d_a=d_3$ in $31$, $d_a=d_2^{(1)}+d_2^{(2)}$ in $22$, and $d_a=d_2$ in $211$. Replace these operators by their approximants. Equations (11)--(12) give

$$
\|D_4-D_{4,L}\|\le CL^{-\epsilon},\qquad
\|[G_4,D_{4,L}]\|\le C(1+L)^p.
\tag{27}
$$

The full added Hamiltonian current is bounded by its exact expression

$$
i[h_4,D_4]
=i\sum_a\left[(h_4F_4)I_ad_aI_a^*F_4
-F_4I_ad_aI_a^*(h_4F_4)\right].
\tag{28}
$$

Here every factor is a function of $h_4$. Apply (11) separately with endpoint functions $F_4(\lambda)$ and $\lambda F_4(\lambda)$. The same replacement gives (27) for the current (28). This establishes regularity of the added current itself before changing conjugating groups.

For every operator $C$ with (9),

$$
\|e^{itG_4}Ce^{-itG_4}-C\|
\le C_0\bigl(L^{-\epsilon}+|t|(1+L)^p\bigr).
\tag{29}
$$

Optimizing the radius gives a positive Hölder exponent, and hence a Dini modulus. The shifted base current from (20), the added current (28), and their smooth shifted endpoint factors therefore give a Dini orbit under $G_4$ for

$$
M=\eta(h_4)i[h_4,A_{4,0}+D_4]\eta(h_4).
\tag{30}
$$

This identification uses the weak sandwich current of the separately realized $A_{4,0}$. Choose $\chi=1$ on the support of $\eta$ and supported inside $\{F_4=1\}$. Formula (8) with $\chi$ gives

$$
\|e^{itA_{4,0}}\chi(h_4)-\chi(h_4)e^{itG_4}\|
\le C|t|.
\tag{31}
$$

Since $M=\chi(h_4)M\chi(h_4)$, (31) transfers its Dini modulus to $A_{4,0}$. The bounded perturbation bound
$\|e^{it(A_{4,0}+D_4)}-e^{itA_{4,0}}\|\le|t|\|D_4\|$
then transfers it to the actual corrected generator.

This completes the persistent regularity input for the reference construction, conditional only on the separately supplied realization and weak current identity for the common shifted filtered generator. Strict physical current comparison, removal of a possible final parent reference atom, and reconstruction of the original Hamiltonian are distinct steps.
