# SU(3) coupled escape current

Date: 2026-10-12. Status: a new all-label SU(3) first-moment theorem on every compact positive energy interval, and finiteness of the total point multiplicity on that interval. The proof closes the weighted proper-child bulk and the full Hamiltonian partition current. The latter has a bounded summable error; the sharper $R^{-1/2}$ rate applies only to the charge-transport subexpression. No estimate uniform as the parent energy tends to zero is claimed. These deductions have not been independently reviewed.

## Result

Let $\rho_3=(1+\|X\|^2)^{1/2}$ be the full physical radius. For every $\mathcal I=[E_{\min},E_{\max}]\Subset(0,\infty)$ there is a constant $C_{\mathcal I}$ such that every actual physical eigenvector satisfies

$$
\boxed{
H_3\psi=E\psi,\quad E\in\mathcal I
\quad\Longrightarrow\quad
\|\rho_3^{1/2}\psi\|\le C_{\mathcal I}\|\psi\|.
}
$$

There is no angular or superspin restriction. The same constant, enlarged by a fixed factor, applies on the finite normalized-charge orbit. Consequently

$$
\boxed{
\sum_{E\in\sigma_{\mathrm p}(H_3)\cap\mathcal I}
\dim\ker(H_3-E)<\infty.
}
$$

This counts all angular labels together. The constants may diverge as $E_{\min}\downarrow0$; accumulation of positive point spectrum at zero is not excluded. The proof below uses weak currents of actual eigenstates and does not assert a global assembled Mourre theorem or its unbounded-generator domain.

## Charge-current estimate

Fix an actual physical eigenstate $H_3\psi=E\psi$, $E>0$, and its finite normalized-charge orbit. Use the actual covariant $2+1$ extraction, the regular three-singleton extraction, and the exact coordinate, half-density, and Clifford identification on their regular overlap. Let $R$ denote a dyadic physical radius on a fixed normalized overlap. The actual source and graph estimates imply

$$
\boxed{
|\mathfrak E_{\mathrm{bulk},R,N}|
+|\mathfrak T_{\mathrm{neck},R,N}|
\le C_E R^{-1/2}n_R^2,
\qquad
\sum_R n_R^2\le C_E\|\psi\|^2.
}
\tag{1}
$$

The sequence $n_R$ may be chosen as the square sum of the annular retained graph norm and the corresponding weighted bulk-source and complementary norms. Their separate square sums are bounded by the actual source theorem. Thus (1) does not assume a pointwise bound of a source annulus by only the physical mass in its immediate neighbors.

The estimate is uniform in the bounded weight truncation

$$
w_N(\rho)=\frac{N\rho}{N+\rho},\qquad
0\le w_N\le\rho,\qquad
|\nabla^k w_N|\le C_k\rho^{1-k}.
\tag{2}
$$

Here $\rho$ is the common total slow radius on the neck, comparable to the full physical radius. The generator there has vector field $w_N(\rho)z$ in the common eighteen-dimensional scalar coordinate $z$. Its size on an $R$ annulus is $O(R^2)$.

Thus the exterior bulk and charge-transport error is bounded by $C_E R_0^{-1/2}\|\psi\|^2$, uniformly in $N$, after summing $R\ge R_0$. This is a current estimate on actual physical data. The full Hamiltonian partition conversion has additional terms, proved below to have a bounded square-summable error. The two rates are not identified.

The [aggregate weak virial calculation](su3-aggregate-weak-virial.md) proves the physical block identity, the full inner complementary reconstruction, the Hamiltonian conversion, and the bounded time-average child correction. The [total-radius current calculation](su3-total-radius-current.md) gives the retained charge identity and its free weighted-current consequence. The [weighted orbit energy calculation](su3-weighted-orbit-energy.md) proves the proper bulk estimate. The [filtered neck calculation](su3-filtered-neck-current.md) controls the complete Hamiltonian product terms introduced by spectral filtering. Their assembly below supplies the stated theorem.

## Actual weak identity

Let $Q^2=H_3$, $S^2=K$, with $K=H_2-\Delta_y/2$ in a proper channel and $K=-\Delta_z/2$ in the regular scalar channel. For an extraction $L$ put

$$
f=L\psi,\qquad h=LQ\psi,\qquad
F=Sf-h,\qquad F_Q=Sh-Ef.
\tag{3}
$$

These are actual charge-intertwining residuals. For a symmetric retained first-order generator $a$, first with compact annular support, the inner product linear in the second argument gives

$$
\boxed{
2\operatorname{Re}\langle h,i[S,a]f\rangle
=2\operatorname{Re}\,i\bigl(
\langle F_Q,af\rangle-\langle ah,F\rangle
\bigr).
}
\tag{4}
$$

One verifies (4) by substituting $Sf=h+F$ and $Sh=Ef+F_Q$, using symmetry of $S$ and $a$. The terms $E\langle f,af\rangle$ and $\langle h,ah\rangle$ are real. In particular, $a$ acts on $f$ or $h$, not on a residual containing the unknown fast complement.

There is an equivalent physical block form. Write

$$
Q=\begin{pmatrix}S+\delta D&U\\ U^*&C\end{pmatrix},
\qquad \mathcal A=JaJ^*.
\tag{5}
$$

For $u=Jf+g$, $v=Jh+k$, the difference between the physical charge current of $\mathcal A$ and the retained charge current of $a$ is exactly

$$
i\langle\delta Df+Ug,ah\rangle
-i\langle af,\delta Dh+Uk\rangle.
\tag{6}
$$

Apply this to $(u,v)=(Q\psi,\psi)$ and $(\psi,Q\psi)$ and add. The result is the physical Hamiltonian virial identity; its left side vanishes for an eigenstate. Only retained first derivatives occur in (6). The existing local smooth core and fixed-radius elliptic regularity justify the compactly supported identities, after which the displayed first-order bounds permit the limits used below. No self-adjoint realization of an unbounded globally assembled generator is required for this local weak calculation.

## Bulk bound

The [actual continuous source map](su3-continuous-source-map.md) supplies, on enlarged annuli and on the charge orbit,

$$
\begin{aligned}
\|f_R\|_{D(K^{1/2})}+\|h_R\|_{D(K^{1/2})}
&\le C_E n_R,\\
\|g_R\|&\le C_E R^{-3/2}n_R,\\
\|g_R\|_{D(H_3^{1/2})}&\le C_E R^{-1}n_R,\\
\|\delta Df_R\|+\|Ug_R\|
&\le C_E R^{-5/2}n_R.
\end{aligned}
\tag{7}
$$

The last line is the bulk residual. The retained cutoff residual has the separate form $[S,\theta]f_+$, with $d\theta=O(R^{-1})$ on the neck; it is treated below, rather than included in the $5/2$ estimate.

For the weighted total scalar generator on the neck,

$$
\|a_N f_R\|+\|a_N h_R\|\le C_E R^2n_R.
\tag{8}
$$

The proper-channel generator uses the actual adapted SU(2) dilation plus the outer dilation. Its action on the internal scalar range is the same total Cartan dilation on this regular overlap. The SU(2) extraction graph estimate proves (8) there. It does not require a bound on the full internal kinetic energy by $H_2$.

Combining (6)--(8) gives $R^{-5/2}R^2n_R^2=R^{-1/2}n_R^2$. This explains why the extra linear radius weight is affordable even though a norm estimate for a differentiated complementary vector is unavailable.

## Neck transport

Let $f_0=L_{111}\psi$ be the regular scalar coefficient. In a singly extracted proper channel let $f_j=L_{21,j}\psi$, and let $T_j$ be the internal scalar embedding, with the exact common-coordinate identification. The actual regular complementary estimate and the [embedding comparison](su3-overlap-transition.md) give

$$
\begin{aligned}
f_j-T_jf_0
&=L_{21,j}g_0
+L_{21,j}(J_{111}-J_{21,j}T_j)f_0,\\
\|f_j-T_jf_0\|&\le C_E R^{-3/2}n_R.
\end{aligned}
\tag{9}
$$

The same estimate holds for the coefficient of $Q\psi$. In particular, (9) includes the internal fast complement of $f_j$. Its graph norm is bounded, but is not asserted to have the small factor $R^{-3/2}$.

For a common real conic squared partition $\sum_j\theta_j^2=1$, write $M_j=[S_j,\theta_j]$. The partition transport in the weak charge current is

$$
-i\langle M_j f,a_{j,N}\theta_j h\rangle
+i\langle a_{j,N}\theta_j f,M_jh\rangle.
\tag{10}
$$

It is a bilinear expression with one derivative. In the exact common scalar representation, the generator commutes with each degree-zero $\theta_j$, and

$$
\sum_j\theta_j[S_0,\theta_j]=0.
\tag{11}
$$

Consequently the common terms in (10) cancel before taking individual channel norms.

For the actual coefficients, subtract the common term and use (9). If the generator falls on the difference, move it by symmetry onto $M_jT_jf_0$. Known section derivatives and the scalar first-order graph estimate give

$$
\|M_j\|\le CR^{-1},\qquad
\|a_{j,N}M_jT_jf_0\|\le CR\|f_0\|_{H^1}.
\tag{12}
$$

Thus the cost is $R\cdot R^{-3/2}n_R^2=R^{-1/2}n_R^2$. A derivative-smallness estimate for the difference is not used. The physical Clifford multiplier need not preserve the internal vacuum: its action on the complement is included in (9), while its vacuum compression and bra remainder are controlled by the actual graph comparison. The coordinate, density, and symbol remainders have the same admissible power. This proves the neck part of (1).

The common radius may be extended through the fast tube so that it equals the retained slow radius on the support of each compact fast section. Such an extension has bounded gradient and is comparable to the physical radius. The exact leading coordinate identification and the controlled graph remainder, rather than literal equality of displayed slice coordinates, are what enter (9)--(12).

## Bounded child correction

A useful additional point is that a bounded nonlocal correction to the internal generator does not need to agree with a regular scalar generator on the neck.

Let $C$ be a bounded self-adjoint even operator on the physical SU(2) Hilbert space, and choose real $\eta\in C_c^\infty(\mathbb R)$ equal to one on the bounded internal energy band being considered. Set

$$
C_\eta=\eta(H_2)C\eta(H_2).
\tag{13}
$$

Every physical internal charge commutes with $\eta(H_2)$, and $Q_{2,\alpha}\eta(H_2)$ is bounded. Therefore

$$
\|C_\eta\|+\|Q_{2,\alpha}C_\eta\|
+\|C_\eta Q_{2,\alpha}\|<\infty
\quad\text{for every }\alpha.
\tag{14}
$$

Evenness makes $C_\eta$ commute with the outer Clifford factor. It follows that $[S_\alpha,C_\eta]$ is bounded. This argument requires no commutation of $C_\eta$ with a tube cutoff or an internal position weight.

In a proper chart insert the physical local current

$$
\mathcal A_{C,N}=L^*w_N(r)C_\eta L,
\qquad r=\langle y\rangle.
\tag{15}
$$

The extraction $L$ already includes its physical tube cutoff, and $L^*$ restores that cutoff before physical embedding. Thus a nonlocal output of $C_\eta$ is not presumed to retain its input's internal support. The center weight commutes with $C_\eta$.

On an annulus the retained operator in (15) has norm $O(R)$ and its charge commutator has norm $O(R)$. In (4), a bulk residual of size $R^{-5/2}$ consequently costs $R^{-3/2}n_R^2$. The actual cutoff residual of size $R^{-1}$ costs only $O(n_R^2)$. If $h=Sf-F$ is used in its bounded charge commutator, the additional cutoff term has the same bound. Hence

$$
\sup_N\sum_R |\mathfrak E_{C,R,N}|
\le C_{E,C,\eta}\|\psi\|^2.
\tag{16}
$$

Its model Hamiltonian current separates as

$$
i[K,w_N(r)C_\eta]
=w_N(r)i[H_2,C_\eta]
+i[-\Delta_y/2,w_N(r)]C_\eta.
\tag{17}
$$

The last term has bounded first-order coefficients, uniformly in $N$, so its form is controlled by the unweighted retained graph norm. The first term is the intended child-current correction.

One concrete source of bounded corrections is a smooth energy partition. If $A_2$ is the proved SU(2) adapted generator, $\chi_j=\chi_j(H_2)$ are finitely many smooth functions with bounded $[A_2,\chi_j]$, and $\sum_j\chi_j^2=1$, then the exact identity is

$$
\sum_j\chi_j A_2\chi_j-A_2
=-\frac12\sum_j[\chi_j,[\chi_j,A_2]].
\tag{18}
$$

The right side is bounded and self-adjoint. After (13), all charge bounds in (14) hold. This gives a concrete way to localize a spectral correction while retaining the explicit physical cutoff residual. Equation (18) by itself does not prove the positive weighted proper-child inequality below.

## Scalar consequence

For the common scalar free operator $K_0=-\Delta_z/2$ and $a_N=\tfrac12(v_N\cdot p+p\cdot v_N)$, $v_N=w_N(\rho)z$, the exact form identity is

$$
i[K_0,a_N]
=p\cdot Dv_N\,p-\frac14\Delta\operatorname{div}v_N.
\tag{19}
$$

The radial weight is increasing, so $Dv_N\ge w_N I$. The zero-order term is uniformly bounded. Therefore

$$
\langle f,i[K_0,a_N]f\rangle
\ge\int w_N|\nabla f|^2-C\|f\|^2.
\tag{20}
$$

When the weak identity has only the bulk errors and matched neck errors in (1), its right side is uniformly bounded. The weighted energy identity then gives

$$
E\int w_N|f|^2
\le\frac12\int w_N|\nabla f|^2+C_E\|\psi\|^2.
\tag{21}
$$

The squared-partition energy error is an IMS term of order $R^{-1}$ after inserting the linear weight; the matched extraction remainders are harmless by the same estimates. Equations (20)--(21) and monotone convergence give the scalar first moment in a problem with that complete source structure. They do not give a first moment for a regular coefficient whose uncancelled boundary is simply omitted. In the actual SU(3) problem that boundary is coupled to the proper-child bulk current.

## Full Hamiltonian neck

The first-order transport (10) is not the entire Hamiltonian product rule. For any symmetric local multiplier $a$ and real scalar cutoff $\theta$, that full remainder is

$$
\mathfrak N(a,\theta;u)
=\langle u,i[K,\theta a\theta]u\rangle
-\langle\theta u,i[K,a]\theta u\rangle
=2\operatorname{Re}i\langle a\theta u,[K,\theta]u\rangle.
\tag{22}
$$

The conversion is proved in equations (33)--(45) of the aggregate weak-virial note. The essential additional estimate is an inhomogeneous inner complementary bound. On a regular neck, the singly extracted coefficients satisfy $Sf-h=F$, $Sh-Ef=G$, with the full localized residuals bounded by $CR^{-1}n_R$. Testing their weak second-order equation against the complementary square-root inverse, whose gap is $cR$, and using the actual SU(2) Schur charge blocks gives

$$
\|g_{2,R}\|\le CR^{-3/2}n_R,\qquad
\|g_{2,R}\|_{D(K^{1/2})}
+\|\nabla_{B,y}g_{2,R}\|\le CR^{-1}n_R.
\tag{23}
$$

The physical derivative estimate follows from the local Yukawa bound $\|V_{F,2}\|\le CR$. It is derived from the charge equation, not from differentiating the geometric $L^2$ comparison. The inner charge leakage is consequently $O(R^{-5/2})n_R$. Comparing the fully scalar charge equations for $\psi$ and $Q\psi$ then upgrades their actual scalar matching to $H^1$ with error $O(R^{-3/2})n_R$.

For an intrinsic slow extension of the common cutoff, the known internal scalar embedding $T$ satisfies

$$
\|([K,\theta]T-T[K_0,\theta])f_s\|
\le C\left(R^{-2}\|f_s\|+R^{-5/2}\|\nabla f_s\|\right).
\tag{24}
$$

This uses only derivatives of known fast sections. A normal component of $d\theta$ has size $O(|Y|/R^2)$, and its pairing with a fast derivative of the Gaussian has size $O(R^{-2})$. Other compatible extensions have the already retained bra errors. Expanding (22) with $u=T f_s+g_2$, (23)--(24) give a bound $CR^{b-1}n_R^2$ for a radius weight of order $R^b$. The common scalar term leaves a quadratic IMS contribution of order $R^{b-2}n_R^2$. In particular,

$$
\boxed{
\sum_R|\mathfrak N_{\mathrm{matched},R,N}|
\le C_{\mathcal I,\delta}\|\psi\|^2
\quad (b=1),
}
\tag{25}
$$

uniformly in $N$. This includes the child complement and the charge-to-Hamiltonian conversion. It is the bounded summable rate used in the theorem.

## Positive child current

Choose $\Lambda>E_{\max}+1$ and fix $0\le\eta\le1$ smooth, equal to one on $[0,\Lambda]$, with compact energy support. Write $A_2$ for the actual SU(2) adapted generator. The SU(2) compact resolvent-commutator comparison, also valid for a smooth filter meeting zero, gives the globally bounded operator

$$
B_0=\eta(H_2)i[H_2,A_2]\eta(H_2)
=2H_2\eta(H_2)^2+K_\eta,\qquad K_\eta\text{ compact}.
\tag{26}
$$

For $T>0$ define bounded internal operators

$$
\begin{aligned}
C_T&=T^{-1}\int_0^T(T-s)e^{isH_2}B_0e^{-isH_2}\,ds,\\
B_T&=T^{-1}\int_0^Te^{isH_2}B_0e^{-isH_2}\,ds.
\end{aligned}
\tag{27}
$$

They have the same fixed energy support as $B_0$, and $i[H_2,C_T]=B_T-B_0$. On the continuous subspace, the norm of the time average of any compact operator tends to zero. For a rank-one operator this follows by dominated convergence of its Hilbert--Schmidt norm against two nonatomic spectral measures; compact approximation gives the general assertion. Therefore, for any fixed $\varepsilon>0$, one can choose a finite $T$ so that

$$
\begin{aligned}
A_{\mathrm{eff}}&=\eta(H_2)A_2\eta(H_2)+C_T,\\
B_{\mathrm{eff}}&=i[H_2,A_{\mathrm{eff}}]=B_T\in\mathcal B(\mathcal H_2),\\
P_cB_{\mathrm{eff}}P_c
&\ge 2H_2\eta(H_2)^2P_c-\varepsilon P_c.
\end{aligned}
\tag{28}
$$

This is norm control of the compact remainder on the entire continuous child, including its zero-energy end. No zero-uniform LAP is invoked. The bound $\|B_T\|\le\|B_0\|$ is independent of $\varepsilon$; the additive correction norm may grow with $T$.

The global extraction graph bound and charge functional calculus give, for the original physically supported coefficient $f$ with $|B|\le\delta r$,

$$
\begin{aligned}
\|A_{\mathrm{eff}}f\|
&\le C_\eta\delta\|rQ_2f\|+C_{\eta,T}\|f\|_{D(Q_2)},\\
\|[Q_{2,\alpha},A_{\mathrm{eff}}]f\|
&\le C_\eta\|\langle B\rangle f\|+C_{\eta,T}\|f\|.
\end{aligned}
\tag{29}
$$

The coefficient of $\delta$ is independent of $T$ and of the cone width. These estimates apply before any internal projection. They follow from $\|A_2u\|\le C(\|\langle B\rangle Q_2u\|+\|u\|)$ and bounded $[\langle B\rangle,g(Q_2)]$ for Schwartz $g$. All charge commutators of $C_T$ are bounded because of its fixed energy support.

## Orbit energy and proper bulk

Take the full finite normalized-charge orbit $\{\zeta_I\}$ of $\psi$. For a fixed charge, multiplication by $Q_\alpha/\sqrt E$ permutes this orbit up to signs. The same extraction and weight on every orbit member therefore give

$$
\sum_I\|m_NLQ_\alpha\zeta_I\|^2
=E\sum_I\|m_NL\zeta_I\|^2,
\qquad m_N=w_N(r)^{1/2}.
\tag{30}
$$

Use $S_\alpha f_I=h_I+F_I$ and $\|rF_I\|\le C\|\psi\|$, including the actual $r^{-1}$ cutoff source. Since $w_N\le r$, $|dw_N|\le C$, and $|dm_N|^2\le C/r$, the exact charge product rule yields

$$
G_N:=\sum_I q_K[m_Nf_I]
=E M_N+O_{\mathcal I}(\|\psi\|^2),
\qquad M_N:=\sum_I\|m_Nf_I\|^2,
\tag{31}
$$

uniformly in $N$. This identity uses bounded weights first and assumes no first moment. It holds separately in every actual chart, hence also after summing the compatible partition.

The [continuous reconstruction reduction](su3-continuous-reconstruction.md) already gives $r^{1/2}P_bf_I$ and $rP_hf_I$ in $L^2$, where $P_b=\mathbf1_{[0,\Lambda]}(H_2)P_{\rm pp}$ and $P_h=\mathbf1_{(\Lambda,\infty)}(H_2)$. Applying the same charge product rule gives the quantitative graph bounds

$$
\sum_I\left(
\|r^{1/2}P_bf_I\|_{D(K^{1/2})}^2
+\|rP_hf_I\|_{D(K^{1/2})}^2\right)
\le C_{\mathcal I}\|\psi\|^2.
\tag{32}
$$

This includes zero child modes. No support preservation by these projections is used.

In the proper channel use

$$
a_N^{21}=w_N(r)A_{\mathrm{eff}}
+\tfrac12\{w_N(r),a_y\}.
\tag{33}
$$

Its exact product current is

$$
i[K,a_N^{21}]
=w_N B_{\mathrm{eff}}
+i[T_y,w_N]A_{\mathrm{eff}}
+i[T_y,\tfrac12\{w_N,a_y\}].
\tag{34}
$$

The first term is bounded below by $2q_{H_2}[m_Nf]-(\varepsilon+\nu)\|m_Nf\|^2$ up to $C\|\psi\|^2$. Indeed, (28) treats the continuous part, boundedness of $B_{\mathrm{eff}}$ and Young's inequality treat its point--continuous cross terms, and (32) pays both the point part and $H_2(1-\eta^2)$. The free outer current is at least $2q_{T_y}[m_Nf]-C\|f\|^2$.

The mixed term is

$$
\operatorname{Re}\langle p_y f,(\nabla w_N)A_{\mathrm{eff}}f\rangle.
\tag{35}
$$

Because $|dw_N|\le w_N/r$ and $|dw_N|\le1$, (29) bounds its absolute value by $C_\eta\delta q_K[m_Nf]+C_{\eta,T}\|f\|_{D(K^{1/2})}^2$. Consequently the actual proper bulk satisfies

$$
\boxed{
\sum_I\mathfrak v_N^{21}[f_I]
\ge\bigl((2-C_\eta\delta)E-\varepsilon-\nu\bigr)M_N
-C_{\mathcal I,\delta,\varepsilon,\nu}\|\psi\|^2.
}
\tag{36}
$$

The weighted orbit identity (31), rather than an initial spatial moment, converts weighted kinetic energy to the weighted mass in this estimate.

## Filter and radius matching

Filtering changes the generator that had the exact leading scalar matching. This difference is retained explicitly. Set $q=1-\eta(H_2)^2$. Then

$$
\eta A_2\eta-A_2=-A_2q+[\eta,A_2]\eta.
\tag{37}
$$

The last term is bounded. The [filtered neck calculation](su3-filtered-neck-current.md) proves, for a physically supported annular input $u_R$,

$$
\|A_2q\theta u_R\|
\le CR\|Q_2q\theta u_R\|+C\|u_R\|.
\tag{38}
$$

Nested cutoff commutators with Schwartz charge functions control the tail in (38); no locality of $q$ is assumed. Since the actual scalar potential commutes with $\theta$, the physical local kinetic inequality gives $\|[K,\theta]u_R\|\le CR^{-1/2}n_R$, where here $n_R$ is just a local retained graph norm. Substituting (38) into the full product term (22) yields, for any $\mu>0$,

$$
|\mathfrak N(w_N(\eta A_2\eta-A_2),\theta;u_R)|
\le \mu w_N(R)n_R^2
+C_\mu R^2\|Q_2q\theta u_R\|^2
+C_\mu\|u_R\|^2.
\tag{39}
$$

The $R^2$ term is paid by (32). If $\theta$ is moved through $q$, both $[q,\theta]$ and $Q_2[q,\theta]$ are $O(R^{-1})$ by charge functional calculus. Thus the new terms have an unweighted square sum. A bounded correction such as $C_T$ obeys (39) with the high-energy term omitted. The first term has an arbitrarily small coefficient; the physical localized eigenstate energy identity bounds its sum by $C_{\mathcal I,\delta}M_N+C\|\psi\|^2$, so $\mu$ is chosen after fixing the cone.

There is also a simple radius difference. The proper product calculation uses the outer radius $r$, whereas the common scalar neck has $\rho=(r^2+|x|^2)^{1/2}$ and $|x|\le C\delta r$. Uniformly in $N$,

$$
|w_N(\rho)-w_N(r)|\le C\delta^2w_N(\rho).
\tag{40}
$$

The principal conic cutoff derivative is $O((\delta R)^{-1})$. In the common Cartan frame, the product current caused by (40) is therefore bounded by $C\delta$ times the weighted scalar graph and mass, plus an unweighted bounded error. The leading constant is independent of small $\delta$; it uses only the fixed Jacobi metric and this cutoff derivative. Chart-comparison and fast-section constants may depend on $\delta$, but multiply the summable errors in (25), not this leading coefficient. The eigenstate $H^1$ matching following (23) identifies the scalar graph with the corresponding sum of localized positive graphs up to an unweighted error. Thus (40) can be absorbed together with the mixed term in (36).

## Closure and domain

Use the finite exterior physical squared partition into proper channels, regular scalar charts, and the massive complement, with compact inner terms retained. Work first with compact outer cutoffs and the physical smooth core. The time-averaged internal operators have fixed bounded energy support; (29) controls their growing charge commutator. For enlarged uncut coefficients $f_+,h_+$, put the angular cutoff inside $\theta a_N\theta$. The relation $h_+=Sf_+-F^{\rm bulk}$ then pairs only the $5/2$ bulk residual with this commutator. Its $O(R^2)$ growth gives a summable $R^{-1/2}$ error. All angular product terms are exactly (22), and have been treated in (25), (39), and (40).

This proves the physical weak eigenstate identity with no slow $H^2$ assumption. For fixed $N$, remove outer cutoffs using outer-radius cutoffs in proper channels and total slow-radius cutoffs in regular charts. Their errors are a constant depending on $N$ times unweighted graph tails, which tend to zero. The bounds above are then uniform in $N$. This order of limits never assumes that the eigenstate is in the domain of the unbounded global generator.

Let $M_N^{\rm all}$ be the sum of the orbit weighted masses over the proper and scalar coefficients. The regular free current has the positive lower bound (20). Combine it with (36), the orbit identity (31), and the full neck estimates. Choose first $\varepsilon$ and the point--continuous Young parameter small compared with $E_{\min}$. Choose the cone width $\delta$ so that its leading losses, bounded by $C\delta(E_{\max}+1)$, are small compared with $E_{\min}$. Finally choose $\mu$ in (39) after the cone is fixed. The exact physical virial identity then gives

$$
0\ge c_{\mathcal I}M_N^{\rm all}
-C_{\mathcal I}\|\psi\|^2,
\qquad c_{\mathcal I}>0,
\tag{41}
$$

uniformly for $E\in\mathcal I$ and $N$. The physical squared partition, the exact isometric fast embeddings, and the actual $3/2$ complementary bound imply

$$
\|w_N(\rho_3)^{1/2}\psi\|^2
\le C M_N^{\rm all}+C\|\psi\|^2.
\tag{42}
$$

All radius comparisons are uniform for the fixed finite cover. The compact core and the massive off-tube region contribute a bounded error. Monotone convergence in (41)--(42) proves the stated physical first moment. Applying the same argument to each charge-orbit member gives its asserted uniformity.

## Point count and scope

Normalized eigenvectors with energies in $\mathcal I$ have uniformly bounded charge form norm and, by the theorem, uniformly small exterior $L^2$ tails: $\|\mathbf1_{\rho_3>R}\psi\|\le C_{\mathcal I}R^{-1/2}$. On each fixed physical ball the local kinetic inequality gives an ordinary $H^1$ bound, and Rellich compactness applies to the physical subspace. The family of all such normalized eigenvectors is therefore precompact in $L^2$. An infinite orthonormal family of them is impossible. This proves finite total point multiplicity on $\mathcal I$, including finite multiplicity at each energy and all angular sectors together.

The construction chooses $\varepsilon\ll E_{\min}$ and a time $T(\varepsilon)$ without a zero-uniform bound. It consequently gives neither a uniform first-moment constant as $E\downarrow0$ nor finite total point multiplicity in $(0,E_{\max}]$. It also does not prove absence of the remaining positive eigenvalues. A global assembled Mourre/LAP theorem would require additional operator-domain and commutator-regularity work; the weak eigenstate proof above does not invoke such a theorem.

This completes the bounded-energy continuous-child and regular-neck reconstruction needed for the all-label SU(3) first moment on compact positive energy intervals. It supersedes the open global-assembly conclusion in the earlier continuous reconstruction note, while retaining that note's actual source, point-band, and high-band estimates as inputs.
