# Actual common refinement of stopped cuts

## Result

The original different-axis source admits an actual auxiliary common-color refinement with the required discard weights. The construction uses the complete **fixed-radius** child frame already defined in [Common frame connection](common-frame-connection.md), including its original root partition, collars, fast gates, common-band cutoff and phase. It does not change the primary adaptive forest or its fixed aperture $\delta=(8\sqrt N)^{-1}$.

On every retained auxiliary branch, a child that crosses the other original root gap has radius at least that gap divided by $\sqrt2$. Its complete original root partition therefore selects an admissible macroscopic gap, even when the prescribed inherited cut itself fails the smaller-rank angular collar. At most $N-1$ such splits produce a common color refinement. The target gap loses only a fixed amount at each original fast gate.

A new bounded right spectral-module argument transports an arbitrary bounded stopped spectral band through this finite auxiliary forest. It proves a three-halves weighted reconstruction defect without requiring intermediate $H_{\rm child}^{3/2}$ graph regularity. Adjointness gives the five-halves output source bound. On the actual input coefficient, the accepted forced reconstruction estimate gives the complementary three-halves input discard. Thus both auxiliary extractions can be inserted into the original cross-cut source, with all removed terms satisfying the required stopped-band source weights.

This closes the admissible-cover and missing-internal-variable obstacles identified in [Stopped cross-cut kernel](stopped-cross-cut-kernel.md). The two retained endpoint Gaussian kernels are not thereby identified. Their remaining orbital, phase and diagonal comparison, including scalar transition terms, is still required for the full stopped-band criterion.

## Original overlap and proof neck

Retain the finite first-cut block

$$
K_{cd,\alpha}=P_cC_{cd,\alpha}P_d^*,
\qquad C_{cd,\alpha}=-i\,c_\alpha(r_d\,dr_c-r_c\,dr_d),
\qquad P_c=H_c\Gamma_c,
\tag{1}
$$

with $c=(e,h)$ and $d=(f,k)$, $e\ne f$. Its physical support has both original root gaps at least $a_N\Omega$, where $a_N^{-1}$ is polynomial. This is the actual support result in [Stopped cross-cut kernel](stopped-cross-cut-kernel.md#different-axis-finite-color-alignment), not a scalar-neck inference about a child collar.

Every original suffix has at most $N-1$ split operations. Its original gates delete a fast tuple of norm at most $2$ at each step. After the corresponding unitary color identifications, the original physical ancestor and the final embedded ancestor therefore differ by at most $2N$ in Hilbert--Schmidt norm. Weyl's inequality then preserves the other root gap outside a fixed polynomial radius. On the $c$ endpoint write this final embedded ancestor as $b_0$, and choose $\gamma_N>0$ with polynomial inverse so that

$$
g_0:=g_k(b_{0,f})\ge4\gamma_N\Omega_0.
\tag{2}
$$

The projection $Q_0=\mathbf1_{\mathrm{lower}\ k}(b_{0,f})$ commutes with every original $c$ terminal color block, because $b_0$ is block diagonal in those blocks. Original free centers are scalar multiples of their block identities and cause no exception.

Choose a real proof multiplier $\kappa_c$ equal to one on the original kernel support with $\Omega_0\ge2L$, and supported where

$$
\Omega_0\ge L,\qquad g_0\ge3\gamma_N\Omega_0,
\qquad |\Omega_0\,d\kappa_c|\le P_N.
\tag{3}
$$

A fixed flat cutoff of the Lipschitz gap ratio and radius supplies (3). Take $L$ to be a sufficiently large polynomial in the original radius $R_0$, the rank budgets and the bounded spectral endpoint used below. This is a proof neck. The radius parameter in every original fixed-radius map remains $R_0$.

Construct $\kappa_d$ in the opposite direction. Kernel support and the finite fast-radius losses give

$$
K_{cd}=\kappa_c^2K_{cd}\kappa_d^2+E_{\rm inner},
\qquad
\|\Omega_c^{5/2}E_{\rm inner}\|
+\|E_{\rm inner}\Omega_d^{5/2}\|\le P_{N,L}.
\tag{4}
$$

Indeed, on the original large-radius source support the gap factors in both necks are already one. The remaining difference in (4) has bounded radius at both endpoints. No stopped spectral projection is commuted with either neck.

## Original frame on a crossing child

At an auxiliary stage let $b_j$ be the current embedded ancestor, and let

$$
Q_j=\mathbf1_{\mathrm{lower}\ k}(b_{j,f}).
\tag{5}
$$

The current tuple is block diagonal in its current color partition, so $Q_j$ commutes with every current block. Call a block crossing if the restriction of $Q_j$ to it has rank strictly between zero and the block rank. Choose the first crossing block in a fixed ordering.

If its rank is $m$ and its traceless physical radius is $r_j$, its $f$ coordinate has eigenvalues on both sides of the global target gap $g_j$. The variance inequality for two numbers gives

$$
\boxed{r_j\ge g_j/\sqrt2.}
\tag{6}
$$

Subtracting the block center does not change the gap. More explicitly, if $x,y$ are two such eigenvalues and $\bar x$ is the block mean, then $(x-\bar x)^2+(y-\bar x)^2\ge(x-y)^2/2$.

Apply to this child the full original fixed-radius map from [Common frame connection, equations (6)--(8)](common-frame-connection.md#physical-map). Its radial pair, complete angular root partition, shared section, band cutoff and fast gate are unchanged. On each exterior row selected by that partition,

$$
g_{\rm new}\ge\frac{r_j}{16m^{3/2}},
\qquad B_j^2=r_j^2-|t_j|^2,
\qquad |t_j|\le2.
\tag{7}
$$

In particular $g_{\rm new}\ge B_j/(16m^{3/2})$. When $g_j\ge\gamma_N\Omega_j$ and $\Omega_j\ge L/2$, (6) and the choice of $L$ give $r_j>2R_0$ and $B_j>R_0/2$. The original radial core is exactly zero, and the original radial and angular collars are on their plateaus. The selected gap is the one chosen by the original complete partition, rather than the possibly inadmissible inherited target cut. Both its background radius and its frozen fast gap obey

$$
B_j\ge a_N'\Omega_j,
\qquad \operatorname{gap}_{\rm fast,j}\ge a_N'\Omega_j,
\qquad (a_N')^{-1}\le P_N.
\tag{8}
$$

The common-band cutoff is retained. Its bad band, compact-line complement and fast tail remain part of the original local reconstruction defect.

On a retained row, the next tuple is the actual block pinching $b_{j+1}$ after deleting $t_j$. Thus

$$
g_{j+1}\ge g_j-4,
\qquad
\Omega_{j+1}^2=\Omega_j^2-|t_j|^2.
\tag{9}
$$

Every step splits a nontrivial block. There are at most $N-1$ steps, and hence $g_j\ge g_0-4j$. Enlarging only $L$ in (3), the complete retained kernel support satisfies

$$
\Omega_j\ge L/2,
\qquad g_j\ge2\gamma_N\Omega_j
\tag{10}
$$

throughout the construction. Auxiliary stage cutoffs may be chosen equal to one on (10), supported in its buffered gapped neighborhood, and with $|\Omega_jd\kappa_j|\le P_N$. The ranks of $Q_j$ in the current blocks are locally constant on this neighborhood. Splitting by these ranks introduces no derivative of a discontinuous indicator on an active component. Outside the buffered region one may extend the auxiliary operator by a bounded cutoff; its derivative vanishes on the actual retained prefix, and its defect is kept in the reconstruction identity.

Let $G_j$ be the direct sum of these original one-child maps, with the identity on components that have no crossing block. Write

$$
F^{(0)}=I,\qquad
F^{(j+1)}=G_jF^{(j)},\qquad
F_c=F^{(m)},\quad m\le N-1.
\tag{11}
$$

All maps are contractions. Infinite decoration sums use the unchanged summed root-partition budget; no count of forest charts is introduced. At termination,

$$
Q_{\rm fin}=\sum_{a\in A}\Pi_a^{\rm fin}
\tag{12}
$$

for a subset of the final color leaves. Thus the construction covers every crossing block on the original large-radius kernel support using actual admissible local maps. It does not assert an isometric fast extraction.

## Common color flag and the integrated variable

At one step, $Q_j$ and $Q_{j+1}$ commute with the old partition and agree outside the chosen block. Their Kato direct rotation $V_j$ is the identity there and has

$$
V_jQ_jV_j^*=Q_{j+1},
\qquad
\|V_j-I\|\le P_N|t_j|/\Omega_j.
\tag{13}
$$

Every such rotation preserves the original $c$ terminal flag. Consequently $V=V_{m-1}\cdots V_0$ obeys $VQ_0V^*=Q_{\rm fin}$, and

$$
\widehat\Pi_a=V^*\Pi_a^{\rm fin}V
\tag{14}
$$

is an exact color flag refining both that original terminal flag and $Q_0$. The finite-fermion estimate already proved in the forty-eighth batch applies at these new macroscopic steps. The full orbital pullback, half-density, scalar amplitudes and shared phases remain in the actual kernel.

Repeat the construction from the $d$ endpoint with $c$ as target. The linear internal variable identified in [Stopped cross-cut kernel, equation (36)](stopped-cross-cut-kernel.md#remaining-orbital-displacement) consists of pairs cut by $c$ but still retained inside a $d$ block. Once the $d$ auxiliary flag refines the target $c$ projection, each such pair lies between two auxiliary leaves. It is therefore a fast coordinate at its first separating auxiliary vertex, and is integrated by an actual original Gaussian row. This is a genuine extraction of the missing variable. No value of an arbitrary $L^2$ coefficient on an internal zero section is taken.

The endpoint auxiliary flags may subdivide the common color sectors differently. Equation (14) does not identify their complete Gaussian kernels or their retained canonical products.

## Bounded right spectral module

Fix an original stopped endpoint and a bounded Borel spectral interval $I\subset[0,b]$. Set

$$
\mathcal B=\operatorname{Ran}P_I(H_s),\qquad
R_\alpha=S_\alpha|_{\mathcal B},\qquad
E=H_s|_{\mathcal B}.
\tag{15}
$$

The $R_\alpha$ are bounded self-adjoint operators on the input space $\mathcal B$, with $\|R_\alpha\|\le\sqrt b$ and $R_\alpha^2=E\le b$ for all sixteen charges. Continuous spectrum and the value $E=q^2$ are included.

Keep the **original free centers** as parameters in this part of the argument. The output canonical charge $Q_{j,\alpha}$ is the sum of all descendants of the original stopped physical factors and all new relative centers produced inside them. Its square is their canonical Hamiltonian. No original free-center derivative is needed to define this graph.

Suppose $U:\mathcal B\to D(Q_j)$ is bounded in this ordinary graph and satisfies

$$
Q_{j,\alpha}U=UR_\alpha+g_\alpha,
\qquad
G=\|(\Omega_jg_\alpha)_\alpha\|_{\mathrm{op,rms}}<\infty.
\tag{16}
$$

For an ordinary form test $\phi$ and $v\in\mathcal B$, applying (16) also to $R_\alpha v$ gives the exact weak identity

$$
\begin{aligned}
q_j(\phi,Uv)
={}&\langle\phi,UEv\rangle\\
&+\frac1{16}\sum_\alpha\left[
\langle Q_{j,\alpha}\phi,g_\alpha v\rangle
+\langle\phi,g_\alpha R_\alpha v\rangle\right].
\end{aligned}
\tag{17}
$$

There is no derivative of $g$ in (17), and no assertion that $U$ preserves a power of a new Hamiltonian.

Use the accepted forced-child multiplier proof on the actual admissible rows from (8). The only new energy term is the one containing $E$. For the compact complement, let $V_\ell$ denote the projected localized rows of $U$, and let $w_T$ be the original truncated multiplier in the slow radius, commuting with the compact fast projection. Put

$$
A_T=\sum_\ell V_\ell^*w_T^2V_\ell\ge0,
\qquad
X_T=\|(Q_{\rm loc}w_TV_\ell)_\ell\|_{\mathrm{op,rms}}.
\tag{18}
$$

The macroscopic complement gap gives $\|A_T\|\le C_{N,a}L^{-1}X_T^2$. Therefore the right-energy contribution is bounded in operator norm by

$$
\|\operatorname{Re}(A_TE)\|
\le b\|A_T\|
\le C_{N,a}bL^{-1}X_T^2.
\tag{19}
$$

Choose $L$ large enough to absorb (19). This is an operator-norm argument after the summed truncated test. The generally false vectorwise inequality $\operatorname{Re}\langle v,A_TE v\rangle\le b\langle v,A_Tv\rangle$ is not used.

Each forcing term in (17) is a product of two operators, bounded by $\|A^*B\|\le\|A\|\|B\|$. The unchanged summed localization budget gives a term bounded by $C_{N,a}(1+\sqrt{b/L})G X_T$. The accepted normal-column, curvature and localization terms have the same estimates with $\|U\|+\|Q_jU\|$ in place of a vector graph norm. Tail IMS uses the analogous $A_TE$ estimate and its stronger gap; the bad common band uses (19) on its full fast space. All constants are independent of the dimension of $\mathcal B$ and of chart counts. Uniform truncation and closedness give

$$
\begin{aligned}
\|\Omega_j^{3/2}(I-G_j^*G_j)U\|
&\le A_{N,a}\bigl(\|U\|+\|Q_jU\|+G\bigr),\\
\|\Omega_{j+1}^{5/2}\mathcal E_{j,\alpha}U\|_{\mathrm{op,rms}}
&\le A_{N,a}\bigl(\|U\|+\|Q_jU\|+G\bigr).
\end{aligned}
\tag{20}
$$

Here $\mathcal E_j$ is the accepted local intrinsic error with the complete critical local correction retained. In the convention used below,

$$
\mathcal E_{j,\alpha}
=(Q_{j+1,\alpha}+B_{j,\alpha}^{\rm loc})G_j-G_jQ_{j,\alpha}.
\tag{21}
$$

The diagonal and scalar connection are both retained in $B_j^{\rm loc}$. The physical map $G_j$ is unchanged. Equations (17)--(20) extend the accepted forced-child proof; they do not replace its local geometric or Gaussian estimates by a spectral assumption.

## Finite module recurrence

Take $U_0=\kappa_c|_{\mathcal B}$. Then

$$
Q_{0,\alpha}U_0=U_0R_\alpha+[Q_{0,\alpha},\kappa_c]|_{\mathcal B},
\qquad G_0\le P_N.
\tag{22}
$$

Let $U_j=F^{(j)}U_0$. Equations (16) and (21) give the exact source recurrence

$$
g_{j+1,\alpha}
=G_jg_{j,\alpha}
+\mathcal E_{j,\alpha}U_j
-B_{j,\alpha}^{\rm loc}U_{j+1}.
\tag{23}
$$

Positive-weight analysis has norm at most one. The local retained correction has its original critical bound on the active macroscopic collar. Also $\|U_j\|\le1$ and $\|Q_jU_j\|\le\sqrt b+C L^{-1}G_j$. Converting the five-halves intrinsic error in (20) to a one-power source costs $(L/2)^{-3/2}$. Thus, with polynomial constants,

$$
G_{j+1}
\le(1+A_{N,a}L^{-3/2})G_j
+B_{N,a}+A_{N,a}L^{-3/2}(1+\sqrt b).
\tag{24}
$$

Choose $N A_{N,a}L^{-3/2}\le1$. The amplification through at most $N-1$ steps is then at most $e$, so the source bounds remain polynomial. Replacing (24) by a coarse $C_N(1+G_j)$ at each step would lose this property.

Every source is supported in an active neck or its initial buffered transition. The lower bound in (10) therefore justifies all uses of $L$ in (19) and (24). It is not a change of the fixed-radius map. The same support identity (9) gives the original weighted synthesis factors, bounded by $1+O(N/L^2)$ for this finite auxiliary composition.

Telescoping now gives

$$
I-F_c^*F_c
=\sum_{j=0}^{m-1}F^{(j)*}(I-G_j^*G_j)F^{(j)}.
\tag{25}
$$

Apply (20) to $U_j$ in each summand and transport its three-halves weight through the preceding original synthesis maps. With

$$
D_c:=\kappa_c(I-F_c^*F_c)\kappa_c,
\qquad
M_c:=\kappa_cF_c^*F_c\kappa_c,
\qquad \kappa_c^2=D_c+M_c,
\tag{26}
$$

the result is

$$
\boxed{\|\Omega_c^{3/2}D_cP_I(H_{s,c})\|\le P_{N,a,b}.}
\tag{27}
$$

No intermediate Hamiltonian power, point projection or positive distance from an internal threshold was required.

## Actual source insertion at both ends

Every auxiliary operation is fiberwise in the original free centers. Hence $D_c$ and $M_c$ commute with their original weight $\zeta_c$, as does $P_I(H_{s,c})$. Since $D_c$ is self-adjoint, (27) implies

$$
\|\zeta_c^{3/2}P_I(H_{s,c})D_c\|\le P_{N,a,b}.
\tag{28}
$$

For any original critical source block, including an arbitrary different-cut input,

$$
\boxed{
\|\zeta_c^{5/2}P_I(H_{s,c})D_cK_{cd}\chi_d\|
\le P_{N,a,b}\|\zeta_cK_{cd}\chi_d\|
\le P_{N,a,b}\|\chi_d\|.
}
\tag{29}
$$

This proves the required output-side discard bound without moving the filter across the kernel.

For the input side use a different, already available premise: the actual cut coefficient obeys its canonical sixteen-charge equation with one-power source. The scalar polar contraction and the accepted small coefficient correction in [Stopped first-cut source](stopped-first-cut-source.md) preserve that premise. Apply the original forced-child and finite-suffix reconstruction argument to $\kappa_d\chi_d$ and the same admissible auxiliary maps. This uses the full canonical charge, including the original free centers; the neck derivatives have the first-power budget in (3). It gives

$$
\|\Omega_d^{3/2}D_d\chi_d\|<\infty.
\tag{30}
$$

Equation (30) is asserted for the actual forced coefficient, not as a bound for an arbitrary unfiltered $L^2$ input. Combining (4) and (26), the original source has the exact decomposition

$$
\begin{aligned}
K_{cd}\chi_d
={}&M_cK_{cd}M_d\chi_d
+D_cK_{cd}\kappa_d^2\chi_d\\
&+M_cK_{cd}D_d\chi_d
+E_{\rm inner}\chi_d.
\end{aligned}
\tag{31}
$$

The second term has the output-band five-halves bound (29). The third term is a strong five-halves source before filtering: the original critical weighted kernel maps a three-halves input to a five-halves output, and $M_c$ preserves fixed positive weights. The last term is covered by (4). Thus the retained term really contains both actual auxiliary Gaussian extractions:

$$
M_cK_{cd}M_d
=\kappa_cF_c^*\,
\bigl(F_c\kappa_cK_{cd}\kappa_dF_d^*\bigr)
\,F_d\kappa_d.
\tag{32}
$$

This resolves the earlier arbitrary-internal-trace obstruction. The middle operator in (32) is kept exactly, with all original phases, amplitudes, gates and orbital variables.

For each removed term, the bounded stopped charges on $I$ turn the five-halves output bound into the $F_{5/2}$ numerator; its weaker three-halves bound gives the $G_{3/2}$ numerator, exactly as in [Stopped first-cut source, equation (29)](stopped-first-cut-source.md#stopped-band-scope). These statements retain the continuous stopped spectrum and all internal thresholds.

## An internal divergence estimate after filtering

There is a further usable estimate for the orbital comparison. It treats a genuine internal divergence without misidentifying it as a free-center current.

On an original stopped product, write $y$ for its internal bosonic coordinates and $z$ for its original free centers. Up to the fixed kinetic normalization,

$$
H_s=-c_0\Delta_y+V_4(y)+V_F(y),
\qquad V_4\ge0,
\qquad \|V_F(y)\|\le P_N|y|.
\tag{33}
$$

The last bound is the finite-dimensional linear BFSS fermion potential. Set $\Omega=(R_0^2+|y|^2+|z|^2)^{1/2}$. Testing the Hamiltonian with the multiplier $\Omega^{-1}$, or equivalently using the weighted kinetic identity for $w=\Omega^{-1/2}$, gives for $u=P_I(H_s)v$

$$
\begin{aligned}
c_0\|\Omega^{-1/2}\nabla_yu\|^2
&\le C\left|\langle\Omega^{-1}u,H_su\rangle\right|
+P_N\|u\|^2+C R_0^{-3}\|u\|^2\\
&\le C_{N,b,R_0}\|v\|^2.
\end{aligned}
\tag{34}
$$

The quartic potential has favorable sign. The linear fermion term is bounded after multiplication by $\Omega^{-1}$, and the derivative of $w$ supplies the displayed bounded remainder. A core approximation and closedness prove

$$
\boxed{\|\Omega^{-1/2}\nabla_yP_I(H_s)\|\le C_{N,b,R_0}.}
\tag{35}
$$

Because the original $\zeta=(R_0^2+|z|^2)^{1/2}$ commutes with $P_I$ and $\nabla_y$, duality gives

$$
\boxed{
\|\zeta^{5/2}P_I(H_s)\operatorname{div}_y A\|
\le C_{N,b,R_0}\|\Omega^3A\|.
}
\tag{36}
$$

Indeed, the adjoint of $\zeta^{5/2}P_I\operatorname{div}_y\Omega^{-3}$ is $-\Omega^{-3}\zeta^{5/2}\nabla_yP_I$, bounded by (35) since $\zeta\le\Omega$. Formula (36) is a distributional statement and differentiates no coefficient of $A$.

The same estimate is available at the actual refined endpoint. The module recurrence already bounds the ordinary charge graph of $U_m=F_c\kappa_cP_I$. Apply the weighted kinetic form identity to $\Omega_m^{-1/2}U_mv$; its charge is bounded by the graph of $U_m$ and the derivative of the weight. The nonnegative quartic potential and the linear fermion bound give $\|\Omega_m^{-1/2}\nabla_{y_m}U_m\|\le P_{N,a,b}$, where $y_m$ includes all descendants of the original stopped factors and their new internal centers. Duality therefore gives

$$
\boxed{
\|\zeta_c^{5/2}P_I\kappa_cF_c^*\operatorname{div}_{y_m}A\|
\le P_{N,a,b}\|\Omega_m^3A\|.
}
\tag{37}
$$

The original free centers are excluded from $y_m$. Neither (36) nor (37) estimates a derivative in those uncontrolled coordinates.

After an actual common extraction, a quadratic coordinate displacement can produce a current of order $\Omega^{-3}$ when multiplied by a critical connection. The next section derives this current on matching-leaf blocks of the actual kernel. The coverage argument alone does not establish a matching retained product for every block.

## Orbital transport on a matching leaf

Consider a block of the middle kernel in (32) whose two actual endpoint charts have a common complete terminal color flag and the same retained variable space after their original gauge identification and a fixed Jacobi relabeling. Equality of rank lists alone is insufficient. Retain a buffered part of the original admissible charts.

The slice constraints and their cross-gap Sylvester inverse give a near-identity gauge implementation $e^Z$, with $Z$ off diagonal relative to this full terminal flag and $|Z|\le P_N|t|/\Omega$. For a block-diagonal retained background $b$, one has $\operatorname{diag}[Z,b]=0$ even when the matrices within a retained block do not commute. Expanding the exact gauge transformation and differentiating its slice constraints therefore give the actual retained-coordinate change

$$
x'=\Phi_t(x)=x+\Delta(x,t),\qquad
|\Delta|\le P_N|t|^2/\Omega,
\qquad \|D_x\Delta\|\le P_N|t|^2/\Omega^2.
\tag{38}
$$

Here $t$ collects the original fast variables in the two auxiliary descriptions. The derivative in (38) uses the gapped slice equations, not a derivative of the original angular weights. The original fast gates and large proof neck make the resulting maps uniformly invertible. A buffered extension by the identity outside the active chart can be used without changing its actual kernel.

Write this block of the genuine cross-connection kernel as

$$
(\mathcal K_\alpha\xi)(x)
=\int a_\alpha(x,t)\xi(\Phi_t(x))\,dt.
\tag{39}
$$

The amplitude $a_\alpha$ includes the original one-form $\beta$, all collars and gates, the nested common sections, the finite fermion implementation and the half-density. Freeze none of them. Set

$$
\begin{aligned}
\Psi_t&=\Phi_t^{-1},\qquad v_t(y)=\Psi_t(y)-y,\\
b_\alpha(y,t)&=a_\alpha(\Psi_t(y),t)|\det D\Psi_t(y)|,\\
\Psi_{s,t}(y)&=y+s\,v_t(y),\qquad 0\le s\le1.
\end{aligned}
\tag{40}
$$

These definitions keep the exact transported amplitude. Define the retained multiplier and vector-valued current by

$$
\begin{aligned}
(\mathcal L_\alpha\xi)(x)
&=\left[\int b_\alpha(x,t)\,dt\right]\xi(x),\\
\mathcal J_\alpha\xi
&=\int_0^1\!\int
(\Psi_{s,t})_*\bigl[v_t(y)b_\alpha(y,t)\xi(y)\,dy\bigr]\,dt\,ds.
\end{aligned}
\tag{41}
$$

The pushforward acts on densities. Changing variables in the pairing with a compact test and integrating its derivative along $\Psi_{s,t}$ proves the exact distributional identity

$$
\boxed{
\mathcal K_\alpha-\mathcal L_\alpha
=-\operatorname{div}_x\mathcal J_\alpha,
\qquad
\|\Omega^3\mathcal J_\alpha\xi\|\le P_N\|\xi\|.
}
\tag{42}
$$

For the norm estimate, (38) contributes $P_N|t|^2/\Omega$, the original critical connection contributes $P_N/\Omega$, and the original macroscopic Gaussian second moment contributes $P_N/\Omega$. The unchanged weighted analysis and synthesis fiber bounds, together with the uniformly bounded Jacobians in (40), give (42). All derivatives in the distribution identity fall on the test function; no $d\beta$ or internal trace of $\xi$ is required.

Split the current into the refined internal coordinates $y_m$ and the **original** output free centers. Equations (37) and (42) close the internal part as a five-halves stopped-band source after the original outer synthesis. The original free-center part is retained. The stopped band does not control its gradient, and inserting a charge-source divergence into the squared charge equation can create a second divergence. Thus (42) alone does not establish the final $G_{3/2}$ condition for that part. The multiplier $\mathcal L_\alpha$ also retains the exact transported Gaussian and scalar amplitude; it has not been identified with a common scalar connection or canceled against the full diagonal.

There is a concrete reason the matching premise is not automatic. In a crossing three-color block with target sectors $\{1,2\}\mid\{3\}$, one allowed original axis ordering can first split $1\mid\{3,2\}$ and then split $3\mid2$, while another original branch splits directly along the target axis. The former has three rank-one leaves, whereas the latter can terminate with a rank-two leaf and a rank-one leaf. Both are possible branches of the unchanged complete root partition. The resulting retained products have different dimensions. A common coarse color refinement therefore cannot by itself justify the same-dimensional pushforward in (39).

## Remaining comparison

The new completed step is the actual admissible two-ended refinement (31)--(32), with the discarded terms already in the required source class. Every formerly missing linear internal variable is integrated by an original auxiliary fast row. The fixed aperture, original forest maps and their phase conventions are unchanged.

The remaining middle kernel in (32) can still connect different subrefinements inside a common color sector. On matching-leaf blocks, (42) now transports the actual orbital coordinates while retaining the exact amplitude, and its internal current is controlled by (37). The unmatched retained products, the original free-center current, the transported Gaussian phase and the full scalar/diagonal comparison remain open. Full continuous positive-band propagation and the spectral-existence conclusion are not asserted.

## Refined source continuation

The fiftieth-batch [refined transport theorem](stopped-refined-transport.md) closes the original free-center double-divergence and unequal-product orbital obstacles described above. It uses the actual full canonical graph, a universal auxiliary output refinement and exact relative-density cancellation to obtain a global strong five-halves orbital source. The complete original diagonal is also a strong five-halves source by a linear-curvature estimate and collective prefix control. The leading partial integral retains the original scalar transition, Gaussian phase and gates; its cancellation and the full positive-band propagation remain open.
