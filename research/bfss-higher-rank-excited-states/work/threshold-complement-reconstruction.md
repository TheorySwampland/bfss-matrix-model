# Threshold complement reconstruction

Date: 2026-10-12. Status: new actual-eigenfunction reconstruction and weighted charge-defect derivation, using the previously established local projection, raw charge, and retained diagonal estimates. Not independently reviewed. The argument uses the localized eigenvalue equation to identify the actual fast complement with its Schur minimizer plus an explicitly estimated cutoff source.

Final angular scope: the new [internal valley coercivity](internal-valley-coercivity.md) extends the result to $\kappa_3>6$. The uniform form below applies to the entire sum of these superspin sectors, both color signs, and every energy interval $0<E\le E_{\max}$; its positive point spectrum below each finite ceiling is finite counting total multiplicity.

## Result

Let $H_3\psi=E\psi$, $E>0$, in an exact superspin/color sector $(\kappa,\chi)$ with $\kappa_3\ge13$. Let $\zeta_I=c_I\psi$ be its finite normalized-charge orbit. Use the intrinsic $2+1$ tube, one global invariant cutoff $\tau$, and a globally consistent covariant fast section, as in [the first-moment construction](high-superspin-first-moment.md). Include the compact fast cutoff and normalization of [the retained diagonal estimate](covariant-channel-diagonal-form.md), so that the fast embedding is an actual physical form-domain map. Write

$$
u_I=\tau\zeta_I=Jf_I+g_I,
\qquad f_I=L\zeta_I=J^*\tau\zeta_I,
\qquad g_I=(1-JJ^*)\tau\zeta_I,
\qquad r=\langle y\rangle.
\tag{1}
$$

The exact density and coordinate pullback are included in $J$ and $L$. The full physical radius is comparable with $r$ on the support of both terms in (1).

If, for some $a\ge0$,

$$
\mathcal M_a^2=\sum_I\|\langle X\rangle^a\zeta_I\|^2<\infty,
\tag{2}
$$

then

$$
\boxed{
r^{a+3/2}g_I\in L^2,
\qquad r^{a+1}g_I\in D(H_3^{1/2}).
}
\tag{3}
$$

The source weight in the second expression is the smooth intrinsic center weight on the tube, extended across its fixed cutoff as below. Most importantly, the actual global charge defect satisfies

$$
\boxed{
r^{a+5/2}F_\alpha\zeta_I\in L^2,
\qquad
F_\alpha=S_\alpha L-LQ_\alpha,
}
\tag{4}
$$

for every charge and every orbit vector. At $a=0$ the hypothesis is automatic. The estimates have constants depending on the sector, tube, and finite weight. They are uniform for $E$ in any fixed compact interval $\mathcal I=[e_-,e_+]\subset(0,\infty)$: the sum of the squared norms in (3)–(4), including the graph norm in (3), is at most $C_{a,\mathcal I,\kappa}\mathcal M_a^2$. The same is true for (5) below. No uniformity as $E\to\infty$ is asserted.

Let $P^W=P^{W_s}_{\kappa,\chi}$ be the exact channel projector and $K=H_2-\Delta_y/2$. The existing all-weight regularizer then gives

$$
\boxed{
r^{a+5/2}(1+K)^{-1}(K-E)P^WL\zeta_I\in L^2.
}
\tag{5}
$$

No exclusion of internal threshold energies is used in (3)–(5). Thus (5) supplies the new source weight required by [threshold channel division](threshold-channel-decay.md). The derivation below does not assign an angular sector to an individual charge output or invert a Hamiltonian in a neighboring ordinary sector.

## Compatible projection and input space

The dilation covariance of the covariant section makes it one physical section on the whole exterior tube. Multiply it by a smooth invariant fast cutoff $\beta_f(Y/r)$, equal to one on a smaller fast tube and zero in a collar of its outer boundary, and normalize fiberwise. The discarded oscillator tail and each required derivative are smaller than any prescribed inverse power of $r$, by the accepted finite-order oscillator bounds. The same one section is used on every annulus.

Put $P_f=JJ^*$ and $Q_f=1-P_f$. They are exactly gauge, ordinary-rotation, and color equivariant. They commute with scalar functions of the slow base and preserve the annular minimal charge domain on a slow-center Dirichlet annulus. This is the fixed-radius domain statement proved in [intrinsic tube kinetic comparison](intrinsic-tube-kinetic-comparison.md#fixed-radius-domain-preservation) and used in [the actual complementary gap](actual-threshold-complement-gap.md#domain-and-support).

Let $\mathscr M_\kappa$ be the finite ordinary reducing sum containing $\kappa\otimes F_{16}$. Every $\zeta_I$ lies in it, and all invariant scalar cutoffs preserve it. Its constituents have third coordinate at least $\kappa_3-2>4$. The ordinary support of each retained coefficient is consequently the established original physical internal support $\Pi_9$. In particular the retained coercivity bounds apply without a nonlocal superspin projection.

For a fixed physical charge, the annular charge map has input space $\mathscr M_\kappa$ and unrestricted physical output. Its square in the form sense is the annular physical Hamiltonian. The four charge blocks and the complementary inverse are precisely the rectangular-input construction in [the Schur identity](supersymmetric-schur-identity.md#restricted-input-and-unrestricted-output).

## Fixed-energy complementary gap

Only a fixed-energy gap is needed here. It follows directly from the existing projection estimate, without a near-rectangular occupation bound.

On a slow-center annulus $r\asymp R$, [positive-energy projection](positive-energy-projection.md), equation (7), gives, for every localized form vector $v$,

$$
\|(1-P_\alpha)v\|^2
\le CR^{-1}\bigl(q_3[v]+\|v\|^2\bigr),
\tag{6}
$$

where $P_\alpha$ is its one-charge frozen kernel projection. The covariant-line comparison gives

$$
\|(P_{\mathrm{cov}}-P_\alpha)v\|^2
\le CR^{-4}\|\mathcal C(B)v\|^2
\le CR^{-4}q_3[v]+CR^{-3}\|v\|^2.
\tag{7}
$$

The last inequality uses the exact internal-quartic comparison on the tube and $V_4\le q_3+CR\|\cdot\|^2$, since the full Yukawa matrix has norm at most $CR$ there. The compact fast cutoff changes the projection by $O(R^{-M})$ in operator norm for any prescribed $M$. Applying (6)–(7) to $P_fv=0$, and increasing the fixed inner radius, proves

$$
\boxed{q_3[v]\ge cR\|v\|^2\quad(P_fv=0).}
\tag{8}
$$

This is an estimate for the actual complementary closed form. It is valid on the whole physical annular input space, so also on $\mathscr M_\kappa$. For fixed $E$, enlarge the inner radius once more to obtain

$$
L_{0,R}-E\ge c_gR,
\qquad R_{E,R}=(L_{0,R}-E)^{-1},
\qquad 1+E/(c_gR)\le C_E.
\tag{9}
$$

Here $L_{0,R}$ is the form compression to $Q_f$ in the original annular input space. Its domain is not replaced by a frozen oscillator domain.

## Actual eigenfunction versus minimizer

Choose real smooth slow-center functions $\beta_R$ with $\sum_R\beta_R^2=1$ outside the fixed inner region, bounded overlap, and $|\nabla\beta_R|\le C/R$. Choose their supports strictly inside enlarged compatible annuli. Set

$$
\chi_R=\beta_R\tau,
\qquad u_R=\chi_R\zeta_I,
\qquad f_R=\beta_Rf_I,
\qquad g_R=\beta_Rg_I.
\tag{10}
$$

The last two equalities are exact, because the radial partition commutes with the same global fiber projection. Each $u_R=Jf_R+g_R$ is in the annular split minimal charge domain. All derivatives of $\chi_R$ have size at most $C/R$ and support in an enlarged annular set with bounded overlap. Let

$$
n_R^+=\|\mathbf1_{\Omega_R^+}\zeta_I\|,
\qquad d_R^+=\|\mathbf1_{\Omega_R^+}Q_\alpha\zeta_I\|,
\tag{11}
$$

where $\Omega_R^+$ contains these derivative supports. Unweighted sums of their squares are finite. Under (2), their $R^{2a}$-weighted sums are finite as well: $Q_\alpha\zeta_I$ is $\sqrt E$ times another member of the same finite orbit.

For every annular form vector $z$, the localized eigenvalue equation gives the exact weak commutator identity

$$
q_3(u_R,z)-E\langle u_R,z\rangle
=\langle[Q_\alpha,\chi_R]\zeta_I,Q_\alpha z\rangle
-\langle Q_\alpha\zeta_I,[Q_\alpha,\chi_R]z\rangle.
\tag{12}
$$

It follows by testing the full eigenvalue equation against $\chi_Rz$ and applying the charge Leibniz rule. In particular it does not require a separate weighted kinetic expectation of $\zeta_I$.

Restrict $z$ to the complementary annular domain. Write the charge blocks as

$$
D_R=\begin{pmatrix}A_R&U_R\\B_R&C_R\end{pmatrix}.
$$

Let $g_{*,R}$ be the exact Schur minimizer at retained input $f_R$, as in equation (53) of the Schur note. By definition its complementary weak equation has zero right side. Subtracting that equation from (12) gives

$$
(L_{0,R}-E)(g_R-g_{*,R})=\mathcal R_R
\quad\text{in the complementary form dual},
\tag{13}
$$

with $\mathcal R_R$ the actual right side of (12). For $z=R_{E,R}^{1/2}v$, (9) gives

$$
\|z\|\le CR^{-1/2}\|v\|,
\qquad q_3[z]^{1/2}\le C_E\|v\|.
$$

The bounded principal-symbol commutator and (12) therefore imply

$$
|\mathcal R_R(R_{E,R}^{1/2}v)|
\le C_E\bigl(R^{-1}n_R^++R^{-3/2}d_R^+\bigr)\|v\|.
\tag{14}
$$

Riesz representation supplies $b_R$ with this norm bound and the exact identity

$$
g_R-g_{*,R}=R_{E,R}^{1/2}b_R.
\tag{15}
$$

Consequently

$$
\begin{aligned}
\|g_R-g_{*,R}\|^2
&\le C_E\bigl(R^{-3}(n_R^+)^2+R^{-4}(d_R^+)^2\bigr),\\
q_3[g_R-g_{*,R}]
&\le C_E\bigl(R^{-2}(n_R^+)^2+R^{-3}(d_R^+)^2\bigr).
\end{aligned}
\tag{16}
$$

This is the step missing from a minimizer-only argument. The actual complement is not assumed to minimize an annular form; its deviation is exactly the localized eigenfunction source. No uncontrolled boundary condition for the eigenfunction is imposed at an annular edge.

## Minimized complementary component

The raw complementary charge estimate and retained estimate, now on the compatible domains above, are

$$
\begin{aligned}
\|U_Rw\|&\le C\bigl(R^{-3/2}q_3[w]^{1/2}+R^{-1}\|w\|\bigr),\\
\|B_Rf\|^2&\le C\bigl(R^{-3}q_K[f]+R^{-2}\|f\|^2\bigr),\\
\|A_Rf\|^2&\le C\bigl(q_K[f]+\|f\|^2\bigr).
\end{aligned}
\tag{17}
$$

The first line follows from the signed extraction defect on a complementary vector and the tube quartic estimate; it is equation (55) of the restricted-input Schur construction. The other two are the existing covariant charge-block and diagonal estimates on $\Pi_9$. These bounds include the slow center derivatives.

Define the bounded adjoints exactly as in the restricted-input Schur identity:

$$
T_{E,R}=(U_RR_{E,R}^{1/2})^*,
\qquad V_{E,R}=(C_RR_{E,R}^{1/2})^*.
$$

They map their respective unrestricted charge-output spaces into the complementary input space. By (9) and the first line of (17),

$$
\|T_{E,R}\|=\|U_RR_{E,R}^{1/2}\|\le C_ER^{-3/2},
\qquad
\|V_{E,R}\|=\|C_RR_{E,R}^{1/2}\|\le C_E.
$$

The exact minimizer formula

$$
g_{*,R}=-R_{E,R}^{1/2}
\bigl(T_{E,R}A_Rf_R+V_{E,R}B_Rf_R\bigr)
$$

therefore gives

$$
\begin{aligned}
\|g_{*,R}\|^2
&\le C_E\bigl(R^{-4}q_K[f_R]+R^{-3}\|f_R\|^2\bigr),\\
q_3[g_{*,R}]
&\le C_E\bigl(R^{-3}q_K[f_R]+R^{-2}\|f_R\|^2\bigr).
\end{aligned}
\tag{18}
$$

Combine (16) and (18):

$$
\boxed{
R^3\|g_R\|^2+R^2q_3[g_R]
\le C_E\left(
R^{-1}q_K[f_R]+\|f_R\|^2
+(n_R^+)^2+R^{-1}(d_R^+)^2
\right).
}
\tag{19}
$$

The unweighted retained slow form is already finite by the global extraction theorem. Under (2), the [all-weight slow-form estimate](all-weight-channel-regularizer.md#weighted-slow-form) supplies the required $R^{2a}$-weighted sum of $q_K[f_R]+\|f_R\|^2$. Multiplying (19) by $R^{2a}$ and summing proves

$$
\sum_R\left(R^{2a+3}\|g_R\|^2+R^{2a+2}q_3[g_R]\right)<\infty.
\tag{20}
$$

This proves (3). For the graph assertion, first multiply $g_I$ by bounded smooth center weights and an outer radial cutoff. The charge Leibniz rule, bounded overlap, and (20) give a uniform graph bound for $r^{a+1}g_I$; the extra derivative costs only $Cr^a g_I$. Closedness then removes the cutoff. Thus the assertion is for the reconstructed global component, not for a collection of unrelated annular minimizers.

## Rapid decay on the tube boundary

The internal tube cutoff has a derivative on a fixed shell

$$
\delta_1\le |B|/|y|\le\delta_2,
\qquad 0<\delta_1<\delta_2\ll1.
\tag{21}
$$

Its retained charge source would not be controlled at weight $5/2$ by the earlier internal first moment alone. The following separate local argument supplies all needed moments.

On the normalized commuting locus in (21), the nonzero internal SU(2) tuple is rank one. Its two eigenvalue centers are separated by at least $c\delta_1|y|$, and both remain separated from the singleton center by at least $c|y|$. Thus this compact part of the normalized shell is contained in a fixed regular three-singleton region. The rest of the normalized shell can be partitioned into a regular neighborhood and a compact region with $V_4(X)\ge c|X|^4$. The latter has every radial moment by the existing transverse exponential eigenfunction estimate. All partitions can be chosen gauge-, Spin(9)-, and color invariant.

On the fixed regular region, the scalar fast-vacuum coefficient of any vector with ordinary third coordinate greater than $4$ is zero. This is the established two-Cartan-vector angular restriction. The scalar extraction and invariant localizations preserve the original ordinary support. The regular version of (6), with that coefficient zero, gives

$$
q_3[v]\ge c\int\langle X\rangle|v|^2
\tag{22}
$$

for all such vectors supported in the regular region outside a fixed ball. One obtains (22) by a compatible radial partition from its annular version; the $O(r^{-2})$ IMS error is absorbed by increasing the inner radius. Neither a charge output nor a frame-localized vector is assigned a new ordinary label: the projection vanishes globally before the chart estimates are summed.

Let $\eta_0,\eta_1$ be nested invariant conic cutoffs, with $\eta_1=1$ on the support of $\eta_0$ and its derivatives, still inside this fixed regular region. Include an inner radial cutoff and $|\nabla\eta_0|\le C\langle X\rangle^{-1}$ outside the inner compact set. For $b\ge0$, use the bounded smooth weights

$$
w_M(t)=t^{b+1}(1+t/M)^{-(b+1)},
\qquad |w_M'(t)|\le C_b t^b.
$$

Apply the eigenfunction IMS identity and (22) to $w_M(\langle X\rangle)\eta_0\zeta_I$. Outside a larger fixed ball the $E$ term is absorbed by the growing gap. The cutoff and weight derivatives then give, uniformly in $M$,

$$
\int \langle X\rangle w_M(\langle X\rangle)^2
\eta_0^2|\zeta_I|^2
\le C_{b,E}\left(
\int_{\operatorname{supp}\eta_1}\langle X\rangle^{2b}|\zeta_I|^2
+\|\zeta_I\|^2\right).
\tag{23}
$$

Fatou gives a gain from local $L^2$ weight $b$ to $b+3/2$. Any prescribed finite sequence of nested conic cutoffs fits between a compact subcone and the larger regular neighborhood. Starting with $b=0$, iteration proves every finite radial moment on the smaller subcone. This applies to each eigenvector in the finite charge orbit, since all retain the same high ordinary support.

Together with the transverse region, this proves that the actual eigenfunction has all radial moments on (21), without assuming any global positive moment. The fast boundary of $\tau$ has $|Y|\asymp r$ and hence $V_4\ge cr^4$, so it has all moments directly. The inner radial boundary is compact. Therefore

$$
\boxed{
r^bJ^*[Q_\alpha,\tau]\zeta_I\in L^2
\quad\text{for every finite }b\ge0.
}
\tag{24}
$$

Only the bounded charge commutator, of size $C/r$ on the conic boundaries, is used here. No weighted derivative of the eigenfunction is needed for (24).

## Charge defect at five-half power

On the globally reconstructed split (1), the exact charge identity is

$$
F_\alpha\zeta_I
=(S_\alpha-A_\alpha)f_I-U_\alpha g_I
+J^*[Q_\alpha,\tau]\zeta_I.
\tag{25}
$$

The retained diagonal theorem gives, on each annulus,

$$
\|(S_\alpha-A_\alpha)f_R\|
\le CR^{-3}q_K[f_R]^{1/2}+CR^{-5/2}\|f_R\|.
\tag{26}
$$

This is the newer commuting-locus cancellation, not the earlier bound $|B|r^{-2}$. When passing between $\beta_R(S_\alpha-A_\alpha)f_I$ and $(S_\alpha-A_\alpha)(\beta_Rf_I)$, the commutator is $O(R^{-4})f_I$: the first-order coefficient of $A_\alpha-S_\alpha$ is $O(R^{-3})$, and $|\nabla\beta_R|=O(R^{-1})$. Hence the weighted slow-form estimate proves

$$
\|r^{a+5/2}(S_\alpha-A_\alpha)f_I\|<\infty.
\tag{27}
$$

For the complementary term, the first line of (17) and (20) give

$$
\sum_R R^{2a+5}\|U_\alpha g_R\|^2
\le C\sum_R\left(R^{2a+2}q_3[g_R]
+R^{2a+3}\|g_R\|^2\right)<\infty.
\tag{28}
$$

The difference between $U_\alpha g_R$ and $\beta_RU_\alpha g_I$ is $J^*[Q_\alpha,\beta_R]g_I$, bounded by $CR^{-1}\|g_I\|$ on the same annulus. It has exactly the second summable bound in (28). Thus

$$
\|r^{a+5/2}U_\alpha g_I\|<\infty.
\tag{29}
$$

Equations (24), (25), (27), and (29) prove (4) as an actual $L^2$ charge-defect estimate. The fast commutator and slow-derivative terms are already included in the raw complementary graph bound; they are not separately discarded or estimated by a moment of the retained coefficient.

## Regularized residual and threshold use

The exact two-charge identity on the finite eigenfunction orbit is, distributionally,

$$
(K-E)L\zeta_I
=S_\alpha F_\alpha\zeta_I+F_\alpha Q_\alpha\zeta_I.
\tag{30}
$$

It follows by applying $S_\alpha$ to $S_\alpha L=LQ_\alpha+F_\alpha$ in the weak charge form; no derivative of an arbitrary $L^2$ error is asserted to be $L^2$. The second term is another orbit defect times $\sqrt E$.

The original retained support is in $\Pi_9$, with internal energy at least $4$. The same internal energy support holds for every $F_\alpha\zeta_I$, because $S_\alpha$ commutes with $H_2$ and both extracted charge partners have that support. The all-weight normalized-charge argument therefore gives

$$
r^{a+5/2}(P^W-1)L\zeta_I\in L^2.
\tag{31}
$$

The operators $(1+K)^{-1}P^W$ and $S_\alpha(1+K)^{-1}P^W$ preserve every finite center-weight space by [all-weight channel regularization](all-weight-channel-regularizer.md). Apply them to the two terms of (30), using (4), to prove (5). The normalized charges commute with superspin, so the placement of $S_\alpha$ and $P^W$ is legitimate. The residual is understood through the bounded regularization throughout.

Every internal spectral projection, including $\mathbf1_{\{E\}}(H_2)$, commutes with the center weight and the channel Hamiltonian. Thus (5) also holds for the admitted threshold component alone. At $a=0$, the threshold-division result at $s=1/2$ supplies its first center moment. The nonthreshold components use the previously established nonzero-shell division, and (3), (31), the rapid regular-region decay, and the compact fast reconstruction give the corresponding full first spatial moment.

For later iteration, (2) must hold for the entire finite charge orbit at each step. The new analytic input is the improvement $a\mapsto a+5/2$ in the residual. Threshold multipole endpoints remain governed by the separate division theorem; this note does not infer arbitrary polynomial moments merely from that improvement.

## Uniform high-superspin sum

The first-moment argument has a stronger uniform version if the exact channel superspin projection is omitted. Define the closed positive-energy reducing subspace

$$
\mathscr H_{\mathrm{hi}}
=\operatorname{Ran}P_{\mathrm{hi}},
\qquad
P_{\mathrm{hi}}=\mathop{\mathrm{s\!-!lim}}_{\mathcal F\uparrow}
\sum_{\substack{\kappa\in\mathcal F\\\kappa_3\ge13}}P_\kappa^W,
\tag{32}
$$

where the net runs over finite sets of superspin labels and both color signs are included. The commuting orthogonal projectors make this strong sum well defined. It commutes with the Hamiltonian, every normalized charge, and ordinary rotations. Hence it also preserves the common physical charge domain and commutes there with every $Q_\alpha=H_3^{1/2}c_\alpha$.

For any eigenvector $\psi\in\mathscr H_{\mathrm{hi}}$, its entire finite charge orbit remains in that subspace. The representation inequality $\rho_3\ge\kappa_3-2$ implies that all these vectors have ordinary support in the closed reducing sum

$$
\mathscr M_{11}=\bigoplus_{\rho_3\ge11}\mathscr H_\rho^U.
\tag{33}
$$

This support assertion survives an infinite superspin sum by orthogonal decomposition; no upper bound on a label or multiplicity is used. Ordinary covariance of $L$, together with $\mu_2\ge\rho_3-2$, gives $f_I=L\zeta_I\in\operatorname{Ran}\Pi_9$ with the same original physical internal cutoff as before.

Replace the finite ordinary input sum in the proof by $\mathscr M_{11}$. The charge restriction

$$
D_R:D(D_{\min,R})\cap\mathscr M_{11}\longrightarrow
\mathscr H_{\mathrm{physical,out}}
$$

on the invariant Dirichlet tube is densely defined and closed: the ordinary reducing projection preserves the form domain of $D_{\min,R}^*D_{\min,R}$, and closedness is inherited from the full minimal charge into the unrestricted output. The covariant fast projection preserves this domain and this infinite ordinary sum. Thus the same complementary form and resolvent construction applies directly, without summing sector-dependent constants or assuming the charge output belongs to $\mathscr M_{11}$.

Every estimate through (29) is uniform on this larger input space. The constants use only the fixed geometry, the energy upper bound, the internal coercivity constant $33$ on $\Pi_9$, and the regular-region fact that all ordinary third coordinates exceed $4$. In particular the regular shell proof uses a scalar coefficient that is identically zero on the whole sum (33); it does not estimate angular derivatives by a highest weight. The local domain-preservation argument uses the fixed finite physical fermion fiber and has no label dependence. At $a=0$, $\mathcal M_0^2=2^{16}\|\psi\|^2$, independently of the dimension of the eigenspace or the number of superspin labels present. Therefore, for every finite energy ceiling $E_{\max}>0$,

$$
\sup_{\substack{H_3\psi=E\psi,\ 0<E\le E_{\max}\\
\psi\in\mathscr H_{\mathrm{hi}},\ \|\psi\|=1}}
\sum_{I',\alpha}\|r^{5/2}F_\alpha c_{I'}\psi\|^2
<\infty.
\tag{34}
$$

Use the full unprojected channel regularizers

$$
B_0=(1+K)^{-1},\qquad
B_1=S_\alpha(1+K)^{-1}.
$$

Their center-momentum symbols and every prescribed finite derivative are bounded uniformly over the entire nonnegative internal spectrum, by the calculation in [all-weight channel regularization](all-weight-channel-regularizer.md#all-weight-regularization-and-coercivity). The Hilbert-valued product rule and interpolation therefore give

$$
\|r^{5/2}B_\nu h\|\le C\|r^{5/2}h\|,
\qquad \nu=0,1,
\tag{35}
$$

with no superspin-label constant. The shift by one in $1+K$ means that (35) needs no internal gap. The retained coefficients do have the uniform internal gap $4$, but neither invariance of $\Pi_9$ under one slow charge nor a weighted bound for any exact superspin projector is used.

Put $f=L\psi$ and

$$
G=(1+K)^{-1}(K-E)f
=\bigl[1-(1+E)(1+K)^{-1}\bigr]f.
$$

The two-charge identity (30), (34), and (35) give the genuinely unprojected estimate

$$
\boxed{
\|r^{5/2}G\|\le C_{E_{\max}}\|\psi\|,
\qquad H_3\psi=E\psi,\quad 0<E\le E_{\max},\quad
\psi\in\mathscr H_{\mathrm{hi}}.
}
\tag{36}
$$

The threshold-uniform division estimate (U1) in [threshold channel decay](threshold-channel-decay.md#division-uniform-through-every-threshold) applies to this unprojected coefficient and any nonnegative internal operator. It gives $\|r^{1/2}f\|\le C_{E_{\max}}\|\psi\|$, independently of all internal gaps and all angular labels. The compactly cut isometry has $\rho(X)\asymp r$ on its support; the complementary component has the stronger bound (20), and the regular, noncommuting, and inner pieces have the uniform bounds proved above. A fixed finite invariant geometric partition consequently yields

$$
\boxed{
\|\langle X\rangle^{1/2}\psi\|
\le C_{E_{\max}}\|\psi\|,
\qquad H_3\psi=E\psi,\quad 0<E\le E_{\max},\quad
\psi\in\mathscr H_{\mathrm{hi}}.
}
\tag{37}
$$

The constant is uniform across the entire infinite high-superspin reducing sum and both color signs, also as $E\downarrow0$ through positive eigenvalues. In particular, the notation $c_\alpha=E^{-1/2}Q_\alpha$ introduces no inverse-energy constant: on an exact positive eigenspace $c_\alpha$ is unitary, every $\|c_I\psi\|=\|\psi\|$, and $Q_\alpha c_I\psi$ is $\sqrt E$ times another orbit vector. The reconstruction uses the physical, unnormalized defects and does not apply a sign-mismatch estimate containing $E^{-1/2}$. Its complementary inverse uses only $R\ge C E_{\max}$, the regularizers in (35) use the shift by one, and (U1) uses only $1+E$. There is consequently no hidden lower-energy bound in (34)–(37).

This is an estimate on actual eigenvectors, including vectors with infinitely many superspin components at one energy. It does not assert a moment bound on arbitrary vectors in a full continuous spectral projection. Uniform spatial tightness from (37), together with the usual ambient local elliptic estimate and Rellich compactness, gives

$$
\boxed{
\sum_{0<E\le E_{\max}}
\dim\ker\bigl(H_3|_{\mathscr H_{\mathrm{hi}}}-E\bigr)<\infty.
}
\tag{38}
$$

Indeed, an infinite sum would provide an orthonormal sequence of normalized eigenvectors. Their first-moment bound is uniform; their ambient $H^2$ norm on each fixed ball is bounded using only $E_{\max}$ and the fixed polynomial potential. Rellich compactness on balls plus uniform tails would make a subsequence converge in full $L^2$, a contradiction. No finite-label truncation or positive lower energy cutoff is needed. This excludes accumulation of positive point eigenvalues at zero inside the stated high-superspin sum, but asserts neither their existence nor a bound on their possible energies above $E_{\max}$.

## Lower cutoff

The subsequent [internal valley coercivity](internal-valley-coercivity.md) proves, on the entire original physical internal reducing sum $\Pi_{>2}=\{\mu_2>2\}$,

$$
T_B[u]+V_{4,\mathrm{int}}[u]+\|\rho_B^{1/2}u\|^2
\le C\bigl(q_2[u]+\|u\|^2\bigr)
$$

as forms, with one constant for the full sum. It also proves compactness and a positive spectral gap $g_*>0$ there, which permits removal of the additive constant when useful. The qualitative estimate with $+1$ already suffices for the unprojected uniform first-moment proof.

Define

$$
\mathscr H_{>6}
=\operatorname{Ran}\sum_{\kappa_3>6}P_\kappa^W,
$$

again as a strong orthogonal sum on the positive-energy space, including both color signs. Every eigenfunction charge partner in this sum has ordinary support in $\mathscr M_{>4}=\bigoplus_{\rho_3>4}\mathscr H_\rho^U$, and its unprojected internal coefficient obeys $\mu_2\ge\rho_3-2>2$. Thus $\mathscr M_{>4}$ and $\Pi_{>2}$ replace $\mathscr M_{11}$ and $\Pi_9$ throughout the uniform argument.

The retained estimate changes initially to

$$
\|(A_\alpha-S_\alpha)f_R\|
\le CR^{-3}\bigl(q_K[f_R]+\|f_R\|^2\bigr)^{1/2}
+CR^{-5/2}\|f_R\|.
$$

For $R\ge1$, its extra $R^{-3}\|f_R\|$ is absorbed by the displayed $R^{-5/2}\|f_R\|$. Likewise the off-diagonal charge estimate absorbs $R^{-3}\|f_R\|^2$ into $R^{-2}\|f_R\|^2$. Therefore (17)–(29) retain exactly the same powers and uniformity, with different constants. The regular-region scalar coefficient is still identically zero because the strict ordinary cutoff is $\rho_3>4$. All closed-domain and complementary-gap arguments are unchanged.

Consequently the final uniform statement is

$$
\boxed{
\begin{gathered}
H_3\psi=E\psi,\quad
0<E\le E_{\max},\quad \psi\in\mathscr H_{>6}
\quad\Longrightarrow\quad
\|\langle X\rangle^{1/2}\psi\|
\le C_{E_{\max}}\|\psi\|,\\
\sum_{0<E\le E_{\max}}
\dim\ker\bigl(H_3|_{\mathscr H_{>6}}-E\bigr)<\infty.
\end{gathered}
}
\tag{39}
$$

All fixed-sector weighted reconstruction and residual statements (3)–(5) extend to $\kappa_3>6$ as well. For those statements involving an exact channel superspin projector, use the newly proved gap $g_*$ in place of the earlier explicit gap $4$ in the all-weight normalized-charge argument. The original internal type projection is never commuted through an individual slow charge; only the full internal Hamiltonian and its energy projection are used for that purpose. The constants in (39) need neither a weighted exact-superspin projector nor the gap $g_*$.

## Scope

The new mechanism is the actual eigenfunction's complementary resolvent equation with its commutator source. A fast gap or a bound for the formal minimizer alone would not give (3). The radius gain uses the small charge block together with the extra $R^{-1/2}$ from the complementary inverse, while the localized source has the same decay after that inverse.

The result applies at positive energy on the stated high-superspin support. It does not require energy to lie below a threshold, excludes no individual positive eigenvalue, and makes no claim about $\kappa_3\le6$ or other ranks. All conclusions use the unit's accepted source formulas and previously derived estimates with their existing authority.

For the fixed-sector compact-energy uniformity stated above, choose all exterior inner radii using $e_+$ in (9), (22), and (23). The orbit identities then bound localized charge energy by $e_+$ times the corresponding orbit mass. The transverse exponential proof has a fixed exponent and a norm bound depending only on an upper bound for $E$. Every boundary-shell iteration consequently has constants uniform on $\mathcal I$. The existing normalized-charge and regularizer constants are bounded with $E\in\mathcal I$ and the applicable fixed internal gap, $4$ or $g_*$. These observations bound the displayed weighted norms by the stated multiple of $\mathcal M_a$, without a distance from an internal threshold. The unprojected argument (34)–(39) has the stronger uniformity down to zero explained separately.
