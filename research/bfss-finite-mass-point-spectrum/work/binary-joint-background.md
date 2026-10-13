# Moving selected charge on a binary background

## Result

The thirty-fifth-batch [retained-charge continuation](binary-retained-charge.md) supplies a weighted excitation hierarchy for the nonpolynomial inverse responses. With residual-gauge-equivariant data supported with a fixed margin inside the singleton tube and in a natural-radius child ball, three localized physical corrections reduce $\|\mathcal Q\Psi_3-S_2u\|$ to $O(N^{-7/12})$ for $\|r_0\|=O(N^{1/6})$, retaining the complete slow selected charge throughout. The retained estimate $\|S_2u\|=O(N^{-1/2})$ and suitable compact child data remain unresolved; neither a completed physical lift nor a spectral atom follows.

The thirty-fourth-batch [mixed-graph extension](binary-joint-regularity.md) now places the actual polynomial-Gaussian source response in the required localized physical graph. At singleton natural separation it proves $\|R(\chi B^{-1}r)\|\le CN^{-1/4}\|r\|$, including an improved reconstructed derivative and the independent fast-cutoff estimate. The retained charge and moving normal connection still require combined cancellation at the mass scale; the extension is not a completed physical lift.

The moving selected fast oscillator has an exact one-dimensional kernel and a gap of order $d$ on a fixed absolute operator-norm tube, including noncommuting children. This statement concerns one selected charge on the entire fast fiber. It does not assert a common kernel of sixteen charges. More substantially, its compression together with the complete slow selected charge has a self-adjoint inverse after an explicit completion outside the tube:

$$
\boxed{
d^3\ge C N M
\quad\Longrightarrow\quad
\|B^{-1}\|\le C d^{-1/2},\qquad
\|E B^{-1}\|+\|Q s B^{-1}\|\le C,
\quad B=Q(E+s)Q,
}
\tag{1}
$$

Here $N=n+m$, $M=nm$, $P$ is the moving selected fast kernel, $Q=1-P$, and $s$ is the complete slow selected charge before restriction to separate child singlets. In particular, all child Gauss contributions remain inside $s^2$. For the singleton split and $d\asymp N^{5/6}$, the sufficient parameter is $NM/d^3=O(N^{-1/2})$.

The inverse also has exponential off-diagonal decay in the slow coordinates. This controls the slow localization commutator of its output inside the actual physical chart. The remaining physical charge contains the quadratic normal multiplier, reconstructed slow derivative, and density–orbit multiplier; their joint action on the correction and their retained compression are not bounded at the target energy here. Thus this supplies the moving inverse missing from [Singleton lift through a joint charge inverse](binary-singleton-charge.md), not a complete physical lift or a positive spectral atom.

This is a new thirty-third-batch derivation, pending independent review. [ENTRY.md](../ENTRY.md) was reread in full. The moving-inverse helper derived the compressed coercivity, coefficient contraction, and completion argument; the linear-oscillator construction, localization estimate, and full residual are developed here. Only this research unit and temporary storage were used.

## Moving linear oscillator

Fix a scalar binary axis with separation $d>0$. Choose a real unit spinor $v$ with $v^{\mathsf T}\Gamma^e v=0$, as in the preceding note. Let the slow background $b$ lie in

$$
\left(\sum_{I=1}^9\|b_I-b_I^{\rm ax}\|_{\rm op}^2\right)^{1/2}\le a d,
\tag{2}
$$

where $a$ is an absolute sufficiently small constant. The axis separation is fixed while defining this chart; center displacements, including its angle and longitudinal change, are included in (2). The actual separation therefore remains comparable to $d$.

In trace coordinates, there are $k=16M$ real fast positions and $2k$ real fast Clifford generators. The accepted [exact slice source](../input/openai/threshold-bound-state/sections/04-fast-analysis.tex), equation labelled \(\texttt{fast:E-coordinate}\), writes the selected fast operator as

$$
E(b)=\theta_f\cdot\bigl(A(b)p_z+F(b)z\bigr)
=\sqrt d\,\theta_f\cdot L(b)y,
\qquad y=(p_z/\sqrt d,\sqrt d\,z).
\tag{3}
$$

The coefficient $A$ includes the reconstructed missing momentum $-K_e^{-1}\sum_{r\ne e}K_rp_{z_r}$; $Fz$ includes every linearized curvature $[b_i,z_j]+[z_i,b_j]$. Neither is replaced by a commuting approximation. All matrices in (3) are real in the Hermitian-bracket convention.

At the scalar axis, the selected-spinor identity makes $L(b^{\rm ax})$ orthogonal. The resolvent identity for $K_e^{-1}$ and the bound $\|\operatorname{ad}(u)\|\le2\|u\|_{\rm op}$ give

$$
\|L(b)-L(b^{\rm ax})\|\le Ca,
\qquad cI\le L(b)^{\mathsf T}L(b)\le CI.
\tag{4}
$$

These are operator bounds, independent of $k$. They permit arbitrary internal degeneracy and nonzero child commutators.

For completeness, any real invertible matrix $L$ in (3) gives an exactly solvable Clifford oscillator. Write $[y_\alpha,y_\beta]=iJ_{\alpha\beta}$, where $J$ is the standard real symplectic matrix, and put $G=L^{\mathsf T}L$. Direct Clifford multiplication gives

$$
E^2=\frac d2 y^{\mathsf T}Gy
+\frac{id}{2}\sum_{\alpha,\beta}
 \theta_{f,\alpha}\theta_{f,\beta}(LJL^{\mathsf T})_{\alpha\beta}.
\tag{5}
$$

The positive symplectic frequencies $\nu_j$ of $G$ are the positive singular frequencies of $LJL^{\mathsf T}$. Indeed $JG$ and $LJL^{\mathsf T}$ are similar. A symplectic change of bosonic coordinates diagonalizes the first term in (5), and an orthogonal change of fast Clifford coordinates diagonalizes the second. Their frequencies coincide, so their zero-point energies cancel exactly:

$$
\boxed{
E^2=d\sum_{j=1}^{k}\nu_j
 (\mathcal N_{B,j}+\mathcal N_{F,j}),
\qquad c\le\nu_j\le C.
}
\tag{6}
$$

The bounds on $\nu_j$ follow directly from the smallest and largest singular values in (4). Each factor has a unique vacuum. Consequently $E$ has a unique kernel on the full fast fiber and

$$
E^2\ge cdQ,
\qquad H_F^{\rm exc}:=d\sum_j\nu_j\mathcal N_{F,j}
\ge cd\mathcal N_F.
\tag{7}
$$

The kernel is a bosonic Gaussian, possibly with a quadratic phase, times a pure fast fermion vacuum. Its projection $P(b)$ is smooth. Its even parity and neutral central gauge character persist from the scalar axis along the homotopy in (2). Residual gauge equivariance follows from the equivariance of (3), so the construction acts on physical slice sections. There is no identification with the physical quadratic Hamiltonian ground band used in [Binary background band](binary-background-band.md): the present projection depends on the selected $v$ on noncommuting backgrounds.

The scalar oscillator in (5) and its bounded fermion zero-point energy also give the all-occupation form bound

$$
|z|^2+d^{-2}|p_z|^2
\le C d^{-2}E^2+CM/d.
\tag{8}
$$

## Joint anticommutator

Keep the complete selected slow charge

$$
s=\sum_h a_hp_h+V_s(b),
\qquad a_h=\theta_s(\Gamma^I v\otimes t_q),\quad h=(I,q).
\tag{9}
$$

The relative-center charge may be included; all internal child kinetic and curvature terms are included. The $a_h$ are a canonical Clifford family because $v^{\mathsf T}\Gamma^I\Gamma^Jv=\delta_{IJ}$. Every slow odd Clifford multiplier anticommutes with the fast odd charge. Therefore, on the common core,

$$
\boxed{\ C_b:=\{E,s\}=-i\sum_h a_h\partial_h E.\ }
\tag{10}
$$

No slow momentum or slow curvature was bounded separately in obtaining this identity. In particular, its use on an intermediate vector does not replace $s^2$ by a singlet Hamiltonian.

The coefficients in (3) obey

$$
\sum_h| (\partial_h A)p|^2\le CN d^{-2}|p|^2,
\qquad
\sum_h| (\partial_h F)z|^2\le CN|z|^2.
\tag{11}
$$

To see the first inequality, differentiate $K_e^{-1}K_r$. Transverse derivatives insert $K_e^{-1}T_q$; longitudinal derivatives insert $K_e^{-1}T_qK_e^{-1}K_r$. Use $\|K_e^{-1}\|\le C/d$, $\|K_r\|\le Cad$ for $r\ne e$, and the exact restricted Casimir $\sum_qT_q^*T_q=NI$ from [Collective binary dressing](binary-collective-band.md#scalar-axis-and-exact-operator). For the second inequality, differentiating the linearized curvature inserts one $T_q$. There are only a fixed number of spatial and spin indices. Thus no fast dimension factor occurs in (11).

Here is an explicit contraction that keeps arbitrary slow Clifford states. Split (10) into its $z$ and $p_z$ parts. For either part, write

$$
C_\xi=i\sum_\alpha\theta_{f,\alpha}m_\alpha(\xi),
\qquad m_\alpha(\xi)=\sum_h a_h M_{\alpha h}(\xi).
\tag{12}
$$

The coefficients $M_{\alpha h}$ are real and linear in the components of $z$, or separately in the components of $p_z/d$. Those components commute within each part. Hence

$$
\sum_\alpha m_\alpha(\xi)^2
=\frac12\sum_{\alpha,h}M_{\alpha h}(\xi)^2
\le CN|\xi|^2.
\tag{13}
$$

An instantaneous real orthogonal rotation to the fermion polarization in (6) preserves this sum. Projection onto its complex annihilation coordinates is contractive. Thus $C_b$ has the form $c^*\ell+\ell^*c$, up to fixed harmless phases, and its quadratic form is bounded using $\sum_j\|c_j\psi\|^2=\langle\mathcal N_F\rangle$. Applying this separately to the two parts and using (8) proves

$$
\boxed{
\begin{aligned}
\pm C_b
&\le\epsilon H_F^{\rm exc}
 +\frac{CN}{\epsilon d}\bigl(|z|^2+d^{-2}|p_z|^2\bigr)\\
&\le\left(\epsilon+\frac{CN}{\epsilon d^3}\right)E^2
 +\frac{CNM}{\epsilon d^2}.
\end{aligned}
}
\tag{14}
$$

This is a full-Fock-space form estimate. The factors may be entangled with arbitrary child spin states, and no fast occupation or slow momentum restriction is imposed.

## Compressed gap

Put $D=E+s$. For a regular section $\psi=Q\psi$, direct expansion gives the exact identity

$$
\boxed{
\|QDQ\psi\|^2
=\|E\psi\|^2+\|Qs\psi\|^2
 +\langle\psi,C_b\psi\rangle.
}
\tag{15}
$$

In detail, subtracting $\|PD\psi\|^2=\|Ps\psi\|^2$ from $\|D\psi\|^2$ changes $\|s\psi\|^2$ to $\|Qs\psi\|^2$. Thus there is no extra negative estimate of a differentiated projection. Choose $\epsilon$ as a fixed small constant in (14). Equations (7), (14), and (15) imply

$$
d^3\ge CNM
\quad\Longrightarrow\quad
\|QDQ\psi\|^2
\ge c\|E\psi\|^2+\|Qs\psi\|^2
\ge c'd\|\psi\|^2.
\tag{16}
$$

The moving band does have a normal slow connection. Its bounded size will be needed for the realization. Since $EP=0$,

$$
E\,QsP=C_bP,
\qquad
\|C_bP\|^2\le CNM/d,
\qquad
\boxed{\ \|QsP\|\le C\sqrt{NM}/d.\ }
\tag{17}
$$

For the middle estimate, (12) on the fast vacuum contains only a single created fermion. Orthogonality of those one-fermion vectors and (13), followed by the vacuum form of (8), gives the stated bound as an operator on the entire slow Clifford module. The last inequality follows from (7).

## Complete-space realization

A local form gap alone is not an inverse theorem for a Dirac operator on an open tube. The following completion supplies a self-adjoint realization while leaving $s$ unchanged.

Choose a smooth real spectral saturation $f_R$ equal to the identity on $[-R,R]$, bounded by $CR$, with bounded derivatives, where $R$ is a sufficiently small fixed multiple of $d$. Apply it separately to the internal Hermitian matrices, subtract their traces, and smoothly saturate the relative-center displacements. The resulting background $\widetilde b(b)$ equals $b$ on a smaller version of (2) and lies in (2) globally after fixing the constants. Use $E(\widetilde b(b))$ only in place of $E(b)$; the full slow charge (9) is not saturated.

The differentiated coefficients still obey (11). One explicit justification uses a saturation with smooth compactly supported derivative. The divided difference of $f_R$ has the Fourier–Duhamel representation

$$
Df_R(U)[H]
=\int_{\mathbb R}\widehat{f_R'}(t)
 \int_0^1 e^{i(1-u)tU}H e^{iutU}\,du\,dt,
\tag{18}
$$

with the chosen Fourier normalization included in the measure. The $L^1$ norm of $\widehat{f_R'}$ is independent of $R$. Minkowski's inequality and the restricted Casimir preserve the square-sum bound under these unitary left and right multipliers. Trace subtraction has the same bound by orthogonal projection onto traceless matrices. All constants remain independent of rank. This also makes the completion gauge equivariant.

The complete-space operator $D=E(\widetilde b)+s$ has a smooth Hermitian multiplier and uniformly bounded principal symbol. Its standard complete-space cutoff deficiency argument gives essential self-adjointness on the smooth compact core: local elliptic regularity permits the cutoff test, and the commutator norm tends to zero with the cutoff gradient. Equation (17) makes the off-diagonal operator

$$
T+T^*,\qquad T=QsP,
\tag{19}
$$

bounded. Subtracting it from $D$ gives a self-adjoint operator $PDP+QDQ$ that reduces the moving projection. Its $Q$ restriction $B$ is therefore self-adjoint. The core coercivity (16) extends to its graph closure, proving the inverse and graph estimates (1). The same arguments restrict to the residual gauge-equivariant Hilbert space.

The completion is auxiliary and is not claimed to coincide with the original physical charge outside the chosen tube. Its inverse is nonlocal. Localization back into the common region is addressed next.

## Slow localization

Let a source $r=Qr$ be supported in a closed slow-coordinate set $S$ contained in the region where the completion agrees with the actual background, and put $\eta=B^{-1}r$. For a bounded scalar Lipschitz function $f(b)$,

$$
e^fBe^{-f}=B+iQ\left(\sum_h a_h\partial_h f\right)Q,
\qquad
\|e^fBe^{-f}-B\|\le C\|\nabla f\|_\infty.
\tag{20}
$$

Both $P$ and $E$ commute with this slow scalar weight. Taking $\|\nabla f\|_\infty\le c\sqrt d$ with sufficiently small absolute $c$, the inverse bound (1) and a Neumann series give

$$
\|e^f\eta\|\le Cd^{-1/2}\|r\|,
\qquad
\|Ee^f\eta\|\le C\|r\|,
\tag{21}
$$

provided $f=0$ on $S$. Bounded smooth approximations of $c\sqrt d\,\operatorname{dist}(b,S)$ give the corresponding exponential off-diagonal bounds. Combining (8) and (21) also yields

$$
\|z e^f\eta\|\le C\frac{\sqrt M}{d}\|r\|.
\tag{22}
$$

For a slow cutoff $\rho$, let $\|\nabla\rho\|_\infty\le C/L$, and suppose its transition set has slow distance at least $\ell$ from $S$. The actual physical selected charge $\mathcal Q$ has both the direct slow symbol and the reconstructed slow symbol. The latter is $-\theta_f(\Gamma^ev)K_e^{-1}\sum_r[z_r,p_{b_r}]$. The Clifford relation and the trace bracket bound consequently give

$$
\|[\mathcal Q,\rho]u\|
\le\frac C L\left(\|u\|_{\operatorname{supp}\nabla\rho}
+d^{-1}\|z u\|_{\operatorname{supp}\nabla\rho}\right).
\tag{23}
$$

Thus (21)–(23) prove the physical commutator estimate

$$
\boxed{
\|[\mathcal Q,\rho]\eta\|
\le\frac C L e^{-c\sqrt d\,\ell}
 \left(d^{-1/2}+\frac{\sqrt M}{d^2}\right)\|r\|.
}
\tag{24}
$$

This controls a slow cutoff, including its actual reconstructed orbit metric. It is not a bound for an independent fast cutoff. Nested operator-norm tubes with a fixed margin of order $d$ have a slow Euclidean separation of order $d$, so the exponent can be $-c d^{3/2}$. Smooth equivariant cutoffs with the stated gradient bound follow by smoothing distance cutoffs and averaging over the compact residual gauge group.

## Physical residual

Inside the region where the completion agrees with the physical background, write the exact charge as

$$
\mathcal Q=D+R,
\qquad R=\mathcal B_2+R_\partial+\mathcal C_3.
\tag{25}
$$

Here $\mathcal B_2$ is the complete quadratic normal slow-Clifford multiplier; $R_\partial$ is the reconstructed $z p_b$ term; and $\mathcal C_3$ contains the orbit-spin and half-density terms. This is the exact binary slice formula: the $z p_z$ remainder vanishes by the symmetric-pair bracket identity, while the fast-background dependence is already included in $E(b)$. The center kinetic charge is included in $s$.

For a regular compact slow section $Pu$, set

$$
r=Q\mathcal QPu=T Pu+QRPu,
\qquad \eta=-B^{-1}r.
\tag{26}
$$

On the common graph domain, and with $\rho=1$ on the source support, direct substitution gives the full localized output

$$
\boxed{
\mathcal Q(Pu+\rho\eta)
=P\mathcal QPu
 +\rho(T^*+R)\eta
 +[\mathcal Q,\rho]\eta.
}
\tag{27}
$$

The $T^*$ term is essential: $P$ now moves with the background. Equation (24) controls the last term. Equations (1) and (17) give

$$
\|\eta\|\le Cd^{-1/2}\|r\|,
\qquad
\|T^*\eta\|\le C\frac{\sqrt{NM}}{d^{3/2}}\|r\|.
\tag{28}
$$

They do not bound $R\eta$ or the complete retained term $P\mathcal QP$. In particular, the inverse graph estimates control $E\eta$ and $Qs\eta$, not the separate mixed moment $z p_b\eta$ or the quadratic fast moment needed by $R$. All formulas involving $R\eta$ therefore retain the stated graph-domain qualification; no regularity conclusion is inferred from $\eta\in\operatorname{Dom}B$ alone.

At singleton mass scale, the moving connection itself satisfies $\|T\|=O(N^{1/6})$, while its ratio to the charge gap is $O(N^{-1/4})$. If the source in (26) has the connection-size upper bound $O(\sqrt{NM}/d)$, then the direct estimate of $T^*\eta$ is only $O(NM/d^{5/2})=O(N^{-1/12})$ in charge norm. Its squared size is $O(N^{-1/6})$, still larger than the desired $N^{-1}$ energy. This is an upper-bound limitation, not a lower bound on the corrected energy: cancellation with the retained compression and the other terms in (27) remains possible and is required.

The completed new estimate is the moving, full-slow-charge inverse with its physical slow-localization bound. The surviving problem is the combined physical residual in (27), including static and derivative cancellation and any fast localization needed for its domain. No common-sixteen compatibility, child-singlet simplification on intermediate vectors, or exact positive spectral atom has been assumed.
