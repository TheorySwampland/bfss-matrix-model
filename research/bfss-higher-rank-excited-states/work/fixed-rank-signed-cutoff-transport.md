# Fixed-rank signed cutoff transport

Date: 2026-10-20. Batch: 064. Status: a charge-form transport argument for the actual ordinary cutoff source at each fixed finite rank. It uses arbitrary parent form vectors, the raw complementary mass bound, and the recursively defined unfiltered generator. The new deduction awaits independent review. The unit [ENTRY](../ENTRY.md) was read in full.

The accepted extraction input is [fixed-rank homogeneous extraction](fixed-rank-homogeneous-extraction.md). The geometric inputs are [fixed-rank cluster cover](fixed-rank-cluster-cover.md), especially its exact common fine base, and the actual direct/nested normal calculation in [refinement neck current](su4-refinement-neck-current.md). The dimension-independent extension of that calculation to arbitrary terminal direct sums is recorded in [fixed-rank hybrid current source](fixed-rank-hybrid-current-source.md), equations (22)–(24). Only its raw coordinate and section comparison is used here; its eigenvector graph improvement is not used. The model for the asymmetric form argument is [SU(3) homogeneous extraction](su3-homogeneous-extraction.md#homogeneous-neck-transport).

## Statement

Fix a finite maximum rank before choosing any cover parameter. At rank \(n\), write

$$
A_n^{\rm raw}
=\sum_{\mathcal P}L_{\mathcal P}^*a_{\mathcal P}L_{\mathcal P},
\qquad
a_{\mathcal P}
=\sum_{G\in\mathcal P}A_{|G|}^0+a_{C_{\mathcal P}},
\qquad
A_m^0=(1-\Pi_{0,m})A_m^{\rm raw}(1-\Pi_{0,m}).
\tag{1}
$$

Here \(L_{\mathcal P}=J_{\mathcal P}^*\tau_{\mathcal P}\) is an actual physical extraction, \(\tau_{\mathcal P}\) is real, and the entire physical child is retained. The scalar center dilation has its standard symmetric realization. The recursion terminates at rank one. A compact root cutoff, when present in \(L_{\mathcal P}\), is fixed before the exterior analysis.

The generator estimate needed below is the original-support bound

$$
\|a_{\mathcal P}w\|
\le C\bigl(R\|S_{\mathcal P}w\|+\|w\|\bigr)
\quad\text{on } |B|+|C|\le CR,
\tag{2}
$$

together with the corresponding bound for each finite-chain dilation term obtained by expanding (1). Its proof uses the compact fast kernels and complete child charge form, not separate coercivity of the ordinary child kinetic energy. For an intermediate child's ground correction \(D_m=A_m^0-A_m^{\rm raw}\), use

$$
\|\rho_m^sD_m\|+\|D_m\rho_m^s\|<\infty,
\qquad 1<s<\tfrac52.
\tag{3}
$$

These raw generator and ground-tail inputs are proved in [fixed-rank recursive homogeneous generator](fixed-rank-recursive-homogeneous-generator.md). A terminal child's whole \(A_m^0\), including its ground correction, will remain in the common model; (3) is needed only when an intermediate child is newly resolved at the neck scale.

Let \(u,v\in D(Q_n)\cap\ker(H_n)^\perp\). Choose enlarged annular controls \(\mathfrak a_R\) as in the accepted homogeneous extraction:

$$
\mathfrak a_R(v)
=C\bigl(\|\eta_RQ_nv\|+R^{-1}\|\eta_Rv\|\bigr),
\qquad
\sum_R\mathfrak a_R(v)^2\le C\|Q_nv\|^2.
\tag{4}
$$

There is a controlled physical squared partition for which the full signed ordinary-source transport on each common refinement neck satisfies

$$
\boxed{
|\mathfrak T_{{\rm new},R}[u,v]|
\le C_s\bigl(R^{-1/2}+R^{1-s}\bigr)
\mathfrak a_R(u)\mathfrak a_R(v).
}
\tag{5}
$$

The word “new” distinguishes the transport introduced by the present refinement from the whole child currents already retained in (1). It does not discard any ordinary physical cutoff column. Compact parent terms and complete inherited child terms have the homogeneous bound

$$
|\mathfrak r_n[u,v]|
\le C_n\|Q_nu\|\|Q_nv\|.
\tag{6}
$$

The new exterior contribution in (5) has norm at most \(C_sR_0^{-\sigma}\) relative to the two charge norms, where \(\sigma=\min(\tfrac12,s-1)>0\). No decay in the parent radius is asserted for a previously fixed compact operator acting in a terminal child.

## Controlled shape partition

A generic homogeneous physical partition is insufficient. On a fine base its restriction can depend on terminal matrix variables, in which case \([K_{\mathcal P},\theta]\) differentiates a complete terminal child. The \(R^{1/2}\) ordinary kinetic loss would then invalidate the known-section estimate below. We construct the partition with the stronger restriction property that is actually needed.

Start with a finite nonnegative smooth invariant vector \(b=(b_j,b_{\rm out})\) on the normalized configuration sphere, initially normalized by \(|b|=1\). Its channel supports have strict inner and outer margins. Its exterior component is supported away from the normalized commuting set. All choices are made simultaneously over the finitely many child ranks and incidence patterns that occur below the fixed maximum rank.

For a scalar stratum \(F\), let \(\mathcal R_F\) be the intrinsic scalar normal-foot retraction in its padded tube. It retains the scalar centers and sets all terminal traceless blocks and external fast coordinates to zero. It is equivariant and homogeneous of degree one. Process these strata in increasing order of their block count. With a nonnegative homogeneous cutoff \(\lambda_F\), equal to one on a protected inner tube and supported in a larger tube, replace the entire vector by

$$
b\longmapsto(1-\lambda_F)b+\lambda_F\,b\circ\mathcal R_F.
\tag{7}
$$

Use invariant profiles for equal-size permutations and spatial rotations. Choose each later width smaller than the fixed margins already protected, reserving finitely many subsequent half-width shrinkages. There are only finitely many stages. If the vector has \(D\) components, each convex replacement preserves \(\sum_jb_j\ge1\), which holds initially. Thus \(|b|\ge D^{-1/2}\) throughout.

The exact protection argument takes place on a coarse zero-fast base, which is all that is required. Suppose

$$
X=C_P+\bigoplus_{A\in P}B_A,
\qquad \operatorname{tr}B_A=0,
\tag{8}
$$

lies in an old protected \(P\) cone and a later \(F\) tube. The connected torus of scalar unitary phases on the \(P\) blocks fixes \(X\). Equivariance and uniqueness of the finer normal foot imply that the intrinsic \(F\) projectors are invariant under this torus. A connected group cannot permute the separated finite family of projectors. Each projector therefore commutes with the coarse block decomposition. A fine block meeting two distinct \(P\) blocks would have a residual at least a fixed multiple of the old \(P\)-center separation, contradicting the later tube width. Thus \(F\) refines \(P\), with precisely the prescribed grouping.

Taking traces now gives the exact identities

$$
\mathcal R_P\mathcal R_FX=\mathcal R_PX,
\qquad
|\mathcal R_FX-\mathcal R_PX|
\le |X-\mathcal R_PX|.
\tag{9}
$$

The inequality is the orthogonal trace decomposition in the common block flag. In particular \(\mathcal R_FX\) remains in the old protected \(P\) cone. Both endpoints in (7) consequently have the same old \(P\)-center value there. Later flattenings preserve the old center-only restriction exactly. For distinct same-stage patches the same argument applies after grouping their common coarsening; the finite width hierarchy and the protected earlier coarsening provide the margin. Disjoint nonzero modifications may also be obtained by the join construction in [fixed-rank cluster plateau current](fixed-rank-cluster-plateau-current.md#join-geometry).

Subordination is preserved as well. At the scalar point \(\mathcal R_FX\), a channel that splits an equal joint eigenvalue has no external gap and its component is zero. Every surviving channel coarsens \(F\). Its strict gap and support margin persist under the small displacement \(X-\mathcal R_FX\). The exterior component is zero at \(\mathcal R_FX\), so its support does not expand toward the commuting set. This verifies function support, rather than only compatibility of flags.

After the final stage normalize the entire vector:

$$
\eta_j=b_j/|b|,
\qquad
\eta_{\rm out}=b_{\rm out}/|b|,
\qquad
\sum_j\eta_j^2+\eta_{\rm out}^2=1.
\tag{10}
$$

Normalization preserves every established restriction identity. On a protected common finest base \(b_F=C_F+\bigoplus B_A\), all active \(\eta_j(b_F)\) depend only on \(C_F\), are homogeneous of degree zero, and commute with the complete terminal child operators and their Clifford actions. Their derivatives of order \(k\) are bounded by \(C_kR^{-k}\). The restriction of a common scalar value to a further contraction uses the associative weighted-mean map; no independently prescribed inconsistent quotient value is inserted.

There is also an exact first-differential statement. The terminal derivatives vanish by the established restriction identity. The off-block derivatives vanish because the connected central block torus fixes \(b_F\), while its representation on off-block normal directions has no invariant covector. The complete first differential at \(b_F\) therefore contains only fine-center directions. Taylor expansion with the homogeneous derivative bounds controls its departure from that value when \(Y_F\ne0\).

Exact retraction commutation away from these zero-fast bases has not been asserted. Smooth homogeneous normal estimates control the nonzero-fast discrepancy, which will appear explicitly in the physical symbol estimate.

## Fixed fast split

No potential gate is needed in the physical normalization. In channel \(j\), choose smooth invariant functions

$$
\beta_j=\cos\zeta_j(|Y_j|),
\qquad
\gamma_j=\sin\zeta_j(|Y_j|),
\qquad
\tau_j=\eta_j\beta_j,
\qquad
\psi_j=\eta_j\gamma_j.
\tag{11}
$$

The profile is zero on an inner fast tube and \(\pi/2\) outside a larger fixed tube. Put the transition strictly outside the entire compact fast support of \(J_j\). The physical squared partition consists of the \(\tau_j\), the \(\psi_j\), and \(\eta_{\rm out}\); (10)–(11) make its squared sum exactly one. A separate compact radial component is harmless.

The \(\psi_j\) have \(V\ge cR^2\) on their supports, by the actual transverse curvature bound. The exterior shape component has \(V\ge cR^4\). Derivatives of the fixed fast factors are bounded and are contained in nested coercive collars. Most importantly,

$$
J_j^*[Q_n,\beta_j]=0.
\tag{12}
$$

This follows from disjoint supports of the extracting bra and the multiplier derivative. It is an exact support identity. It avoids multiplying a merely bounded-gradient projected source by \(R^{3/2}\). The homogeneous construction in the accepted extraction already permits the split (11); the present placement of the compact extracting support makes (12) explicit.

## Actual ordinary source

For one padded channel input, write

$$
f_+=J^*v_+,\qquad
g_+=(1-JJ^*)v_+,\qquad
\theta(b)=\eta(b,0).
\tag{13}
$$

The exact equation for the actual weighted coefficient \(f=J^*\tau v\) is

$$
Sf=LQ_nv+F^{\rm b}+N,
\qquad
F^{\rm b}=-\Delta f-Ug,
\qquad
N=J^*[Q_n,\tau]v.
\tag{14}
$$

Thus \(N\) is the entire ordinary physical source, including the derivative of the physical chart partition. It is not defined by replacing the physical cutoff with \(\theta\).

Equation (12), the true normal symbol, and the Gaussian fast moment give

$$
J^*\sigma_{Q_n}(d\eta)J=[S,\theta]+E_\eta,
\qquad
\|E_\eta\|\le CR^{-5/2}.
\tag{15}
$$

For clarity, the slow symbol at \(Y=0\) is the complete retained symbol. The variation of a slow coefficient is \(O(|Y|/R)\), while \(d\eta=O(R^{-1})\); the variation of the derivative is \(O(|Y|/R^2)\). The leading fast Clifford compression is zero. The remaining terms are bounded by \(CR^{-2}\||Y|\chi\|\le CR^{-5/2}\). This argument needs no unproved parity improvement. Density and frame changes are included in the same true normal coefficients.

The homogeneous extraction gives

$$
\|Sf_+\|+R^{-1}\|f_+\|
\le C\mathfrak a_R(v),
\qquad
\|g_+\|\le CR^{-1/2}\mathfrak a_R(v).
\tag{16}
$$

Consequently (14) has the exact decomposition

$$
N=[S,\theta]f_++e_N,
\qquad
\|e_{N,R}\|\le CR^{-3/2}\mathfrak a_R(v),
\qquad
\sum_RR^3\|e_{N,R}\|^2\le C\|Q_nv\|^2.
\tag{17}
$$

The second term in \(e_N\) is \(J^*\sigma_{Q_n}(d\eta)g_+\), bounded by \(CR^{-1}\|g_+\|\). Thus the raw complementary gain suffices. Also

$$
\|J^*\tau v-\theta f_+\|
\le CR^{-3/2}\|v_+\|
\le CR^{-1/2}\mathfrak a_R(v).
\tag{18}
$$

These are Hilbert estimates. No small graph norm is assigned to either row difference.

## Common refinement and known section

Fix a common finest reference \(F\). Its terminal children remain complete and may be noncommuting. Every center gap on the selected patch is at least \(c_FR\), with \(c_F>0\) fixed. For an active coarsening \(P\), let \(T_P\) be the actual internal retained embedding from the fine model to the coarse product. The raw gap, the normal comparison, and (16) imply

$$
f_P=T_Pf_F+d_P,\qquad
\|d_P\|\le CR^{-1/2}\mathfrak a_R(u),
\qquad
k_R(f_F):=\|S_Ff_F\|+R^{-1}\|f_F\|
\le C\mathfrak a_R(u).
\tag{19}
$$

The companion row for \(v\) has the analogous bound. In the normal comparison one may use
\(\|\nabla f_F\|+\|\kappa_F f_F\|\le C(\|S_Ff_F\|+R^{1/2}\|f_F\|)\).
This retains the admitted ordinary kinetic loss and gives the order in (19). It does not use an eigenvector equation.

Set \(M_P=[S_P,\theta_P]\). The controlled partition makes its common restriction a fine-center symbol \(M_F=[S_F,\theta_F]\). There is a known-section bound

$$
\boxed{\|a_PM_PT_Pf\|\le Ck_R(f).}
\tag{20}
$$

Here is a charge-graph proof that does not require a multiplier to preserve an arbitrary cancelling charge graph. On the physical compact core,

$$
\{S_P,M_P\}=[K_P,\theta_P].
\tag{21}
$$

The actual normal Hamiltonian-symbol comparison, with only center derivatives in the common fine symbol, gives

$$
\|[K_P,\theta_P]T_Pf\|
\le C\bigl(R^{-1}\|S_Ff\|+R^{-2}\|f\|\bigr).
\tag{22}
$$

Indeed its direct/nested remainder is bounded by
\(C(R^{-2}\|f\|+R^{-5/2}\|\nabla f\|)\); the allowed \(R^{1/2}\) kinetic loss makes this no larger than the displayed bound. The raw lifted charge has \(\|S_PT_Pf\|\le Ck_R(f)\), and \(\|M_P\|\le C/R\). Equations (21)–(22) therefore give
\(\|S_PM_PT_Pf\|\le CR^{-1}k_R(f)\).
Applying (2) to this known section proves (20). Closure from the physical compact core supplies its graph-domain meaning.

In particular (20) says nothing about \(a_PM_Pd_P\). Such an estimate is neither used nor implied.

## Asymmetric row comparison

With the inner product conjugate-linear in its first entry, the model ordinary transport is

$$
\mathfrak T_P[f,h]
=-i\langle M_Pf,a_P\theta_Ph\rangle
+i\langle a_P\theta_Pf,M_Ph\rangle.
\tag{23}
$$

The original-support estimate gives
\(\|a_P\theta_Ph_P\|\le CR\mathfrak a_R(v)\).
For \(F=T_Pf_F\), \(G=T_Ph_F\), write one half as

$$
\begin{aligned}
\langle M_Pf_P,a_P\theta_Ph_P\rangle
-\langle M_PF,a_P\theta_PG\rangle
={}&\langle M_Pd_P,a_P\theta_Ph_P\rangle\\
&+\langle a_PM_PF,\theta_P(h_P-G)\rangle.
\end{aligned}
\tag{24}
$$

Symmetry of \(a_P\) justifies the second term initially on the core and then by the stated bounds. Equations (19)–(20) bound (24), and its adjoint half, by
\(CR^{-1/2}\mathfrak a_R(u)\mathfrak a_R(v)\).
The first term already includes the quadratic mismatch; no derivative of an unknown complementary row occurs. The actual coefficient error (18) and the source error (17) have the same pairing bound.

## Finite chain comparison

For completeness, leading transport of the raw generator does not require an identity \(a_PT_P=T_Pa_F\). Expand (1) a finite number of times. Apart from the ground corrections, every term has the form

$$
T_\ell d_\ell T_\ell^*,
\tag{25}
$$

where \(d_\ell\) is a center dilation at one node of a refinement chain and \(T_\ell\) is the actual product of the ancestral compact fast embeddings and scalar cutoff multipliers. Spectator factors are identities. There are finitely many terms at fixed rank.

Stop the expansion when a chain first reaches an \(F\)-terminal child. Its remaining complete \(A_{|A|}^0\) is retained. If a terminal extraction is used to represent a remaining term, factor it to the left of the exterior comparison and use its contraction bound there. The exterior embeddings being compared resolve only groups of at least two \(F\) blocks, whose radii are all comparable to \(R\). This order prevents a derivative \(1/L\) from an arbitrarily deep terminal scale \(L\ll R\) being silently replaced by \(1/R\).

Let \(Z_\ell^0\) denote the leading fine representation: the exterior scalar weights and Jacobi identification, followed by the exact untouched terminal extraction. The actual bra comparison at the comparable exterior scales gives

$$
\begin{aligned}
\|\delta V_\ell h\|
&:=\|T_\ell^*\theta_PT_Ph-Z_\ell^0\theta_Fh\|
\le CR^{-1/2}k_R(h),\\
\|\delta W_\ell f\|
&:=\|T_\ell^*M_PT_Pf-Z_\ell^0M_Ff\|
\le CR^{-3/2}k_R(f).
\end{aligned}
\tag{26}
$$

To check the powers, the first underlying normal bound is
\(C(R^{-3/2}\|f\|+R^{-2}\|\nabla f\|)\).
Insertion of an ordinary symbol of size \(R^{-1}\), whose derivative has size \(R^{-2}\), gives
\(C(R^{-5/2}\|f\|+R^{-3}\|\nabla f\|)\).
The complete fine kinetic bound after (19) gives (26). Exact terminal contractions do not enlarge either estimate. A finite telescoping expansion uses this comparison only before those terminal contractions.

The two dilation bounds needed for the pairing are

$$
\|d_\ell T_\ell^*\theta_PT_Ph\|\le CRk_R(h),
\qquad
\|d_\ell Z_\ell^0M_Ff\|\le Ck_R(f).
\tag{27}
$$

The first is the individual original-support bound in (2). For the second, \(M_F\) acts only on the fine centers and commutes with every untouched terminal extraction and terminal generator. Its coefficient and center derivative are \(O(R^{-1})\) and \(O(R^{-2})\). The exterior dilation and the weighted terminal generator bound therefore give the displayed estimate, with the complete terminal charge retained.

Expand the compressed pairing asymmetrically:

$$
\begin{aligned}
&\langle T_\ell^*M_PT_Pf,\,
d_\ell T_\ell^*\theta_PT_Ph\rangle
-\langle Z_\ell^0M_Ff,\,
d_\ell Z_\ell^0\theta_Fh\rangle\\
&\qquad=
\langle\delta W_\ell f,\,
d_\ell T_\ell^*\theta_PT_Ph\rangle
+\langle d_\ell Z_\ell^0M_Ff,\,
\delta V_\ell h\rangle .
\end{aligned}
\tag{28}
$$

Equations (26)–(27) give \(CR^{-1/2}k_R(f)k_R(h)\). This avoids differentiating an actual bra error. It also explains why a bounded-error operator intertwiner would not have been a sufficient substitute.

## Exact leading regrouping

It remains to identify the leading sum in (28), including its weights. Choose the terminal width \(\epsilon_F\) below every gap margin in the finite family of intermediate child covers. For an intermediate child \(G\) containing at least two \(F\) blocks, its radius is comparable to \(R\). On the fine base every active chart in \(G\) coarsens \(F|_G\): splitting an \(F\)-terminal block would require a gap bounded below by a fixed multiple of \(R\), while that block has diameter at most \(C\epsilon_FR\). The accepted exact common-base flag lemma then makes its external fast coordinate zero. Its fast factor is one, its coercive branch is zero, and its retained homogeneous weights have squared sum exactly one.

Induct on the number of \(F\) blocks in \(G\). The induction stops at a single \(F\)-terminal block, where it retains the entire already defined \(A_{|A|}^0\). At a higher node the leading generator is

$$
a_{F|_G}
=\sum_{A\subset G,\ A\in F}A_{|A|}^0
+a_{\text{relative }F\text{-centers in }G}.
\tag{29}
$$

All scalar weights at that node are degree-zero functions of those fine centers and independent of the terminal matrix variables. Hence they commute with (29), and
\(\sum_j\eta_j a_{F|_G}\eta_j=a_{F|_G}\)
exactly. Orthogonal mass-normalized Jacobi coordinates make the macro dilation plus the internal center dilations equal the total fine-center dilation. This proves that the complete leading sum, after regrouping rather than discarding terminal chains, is

$$
a_F=\sum_{A\in F}A_{|A|}^0+a_{C_F}.
\tag{30}
$$

For the common squared neck partition,
\([a_F,\theta_j]=0\) and \(\sum_j\theta_j[S_F,\theta_j]=0\).
The leading instances of (23) therefore sum to zero before absolute values. The statement is local to the chosen common finest coefficient space. It does not identify a full coarse row globally with a product over its finer children.

Restore each ground correction belonging to a newly resolved intermediate child. Its input and output are localized at child radius comparable to \(R\). Equation (3), \(\|M_P\|\le C/R\), and \(\|f_P\|\le CR\mathfrak a_R(u)\) bound its two adjoint pairings by

$$
C_sR^{-1-s}\|f_P\|\|h_P\|
\le C_sR^{1-s}\mathfrak a_R(u)\mathfrak a_R(v).
\tag{31}
$$

The output tail is used in one half and the input tail in the other. No support preservation by a ground projection is assumed. Ground corrections inside an \(F\)-terminal child are already in (30) and cancel with the common leading transport.

## Principal source cancellation

There is also a source term without a generator when the model principal charge is reassembled. It must be cancelled with its physical sign. Write \(P_j=J_jJ_j^*\) and \(g_j=(1-P_j)\tau_ju\). The exact identity is

$$
\begin{aligned}
\sum_j\langle L_ju,N_jv\rangle
&=\sum_j\langle P_j\tau_ju,[Q_n,\tau_j]v\rangle\\
&=\sum_j\langle\tau_ju,[Q_n,\tau_j]v\rangle
-\sum_j\langle g_j,[Q_n,\tau_j]v\rangle.
\end{aligned}
\tag{32}
$$

If \((\psi_\nu)_\nu\) denotes every omitted coercive component of the same physical squared partition, then

$$
\sum_j\tau_j[Q_n,\tau_j]
=-\sum_\nu\psi_\nu[Q_n,\psi_\nu].
\tag{33}
$$

The right-hand side is supported on the coercive collars. The accepted nested coercive estimate gives
\(\|\mathbf1_{\rm collar}w\|\le CR^{-1}\mathfrak a_R(w)\)
and controls the bounded-gradient symbols there. Their contribution to (32) is \(O(R^{-2})\mathfrak a_R(u)\mathfrak a_R(v)\). For the homogeneous derivative part of the last sum in (32), use
\(\|g_j\|\le CR^{-1/2}\mathfrak a_R(u)\),
\(\|d\tau_j\|\le C/R\), and
\(\|v_R\|\le CR\mathfrak a_R(v)\).
This gives \(CR^{-1/2}\mathfrak a_R(u)\mathfrak a_R(v)\). Fixed fast derivatives lie in the same coercive collars and obey the stronger collar bound. Thus every principal ordinary-source term is retained and paid; it is not assigned a nonexistent extra radius-weighted source estimate.

## Form conclusion

Equations (17)–(18), (24), (28), (30)–(33) prove (5). Finite overlap of the incidence patches and the annular Cauchy–Schwarz inequality with (4) prove its exterior norm bound. The compact parent pieces are controlled by the ground-shift Hardy estimate and the compact original-support generator bound. Complete child remainders are inserted through the exact product charge identity, so induction gives (6) without a child spectral projection or a child eigenvector assumption.

In combination with the bulk comparison of [fixed-rank homogeneous extraction](fixed-rank-homogeneous-extraction.md), this supplies the ordinary-source step in the recursive first-charge-current identity

$$
\mathfrak c_{Q_n}(u,v)
=\langle u,Q_nv\rangle+\mathfrak r_n(u,v),
\qquad
\mathfrak r_n(u,v)=\langle Q_nu,R_nQ_nv\rangle,
\qquad
\|R_n\|\le C_n,
\tag{34}
$$

whenever the symmetric raw generator has been given the common-domain realization of that recursive construction. The bounded \(R_n\) follows from (6) by the Riesz representation on the closure of the charge range. This is a first charge-form statement.

The argument does not assert an eigenvector complementary gain, a global exact generator intertwiner, or uniform constants in rank. It also does not imply relative Dini regularity of the full Hamiltonian current. A compact operator in one terminal child tensored with an unrestricted outer factor can persist at arbitrarily large parent radius; its treatment in a regularity argument is a separate obligation.
