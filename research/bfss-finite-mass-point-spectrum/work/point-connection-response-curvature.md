# Curvature of the complete connection response

**Batch 86 continuation.** The [compatible-image current](point-compatible-image-angular-current.md) cancels explicit connection terms in the returned angular form and controls the compatible curvature trace and bounded radial response at $R=N^{16}$; the original unbounded coordinate input and its Gram term remain uncontrolled. The [bounded-probe core comparison](point-bounded-probe-core-capture.md) preserves the whole atom and approximates compact-probe output in the untouched root core, without proving exterior capture.

## Result and scope

The complete regularized connection response has an exact covariant angular expression with an explicit defect of the corrected charge algebra. That defect can be decomposed into the corrected anticommutators and the differences of the corrected charge squares. The decomposition uses bounded spectral functions and form sandwiches; it does not differentiate the retained connection.

For growing rank, the symmetric coordinate-connection term must remain in the leading response. The actual corrected curvature, compressed to the analyzed physical energy band, also has an exact formula in the intertwining error and the analysis Gram defect. Its quantitative bound supplies rank-dependent parameters without asserting that the corrected charges obey a Clifford algebra globally.

The fixed-rank near-zero point gap is treated separately in [the curvature induction](fixed-rank-curvature-induction.md). The present calculation concerns the structure needed for an increasing-rank sequence. It proves no source capture and does not extend a range-compressed estimate to the coordinate response.

Let \(F\) be the original complete analysis at rank \(N\) and admissible root floor \(R\). Retain every diagonal, scalar, inherited and Gram-feedback term in the self-adjoint connection \(B_\alpha\). Write

$$
\begin{gathered}
D_\alpha=T_\alpha+B_\alpha,\qquad
E_\alpha=D_\alpha F-FQ_\alpha,\qquad
\eta=F\Psi,\qquad e_\alpha=E_\alpha\Psi,\\
Q_\alpha\Psi=q\Psi\Gamma_\alpha,\qquad
\|\Psi\|_{\rm col}=1,\qquad
\mathsf R_\alpha U=U\Gamma_\alpha.
\end{gathered}
\tag{1}
$$

The \(T_\alpha\) are the actual canonical charges, with common square \(H_{\rm can}\). Each \(D_\alpha\) is individually self-adjoint on the canonical charge domain because \(B_\alpha\) is bounded. No common corrected square is assumed.

Use the ordered filters \(\mathcal L_0=\mathcal L^{\rm can}\), \(S_0=S^{\rm can}\), \(S_D=\mathscr S_{q,\delta}(D)\), and the complete first variation \(\mathcal A=D\mathscr S_{q,\delta}(T)[B]\) from [the regularized source transport](point-regularized-source-transport.md#ordered-symbol-and-first-variation). Define the exact Taylor remainder and the coordinate input by

$$
\mathcal R=S_D-S_0-\mathcal A,\qquad
V=\operatorname{av}_\alpha C_\alpha\eta\Gamma_\alpha,
\qquad
C_e=\operatorname{av}_\alpha C_\alpha e_\alpha,
\qquad
\Sigma_B=\operatorname{av}_\alpha\{C_\alpha,B_\alpha\}\eta.
\tag{2}
$$

Here \(C_\alpha\) is the total canonical coordinate Clifford multiplier. Let

$$
\mathsf B_0=i\operatorname{av}_\alpha[C_\alpha,T_\alpha],
\qquad
\mathsf K_B=i\operatorname{av}_\alpha[C_\alpha,B_\alpha],
\qquad
\mathsf B_D=\mathsf B_0+\mathsf K_B
=i\operatorname{av}_\alpha[C_\alpha,D_\alpha].
\tag{3}
$$

The two leading combinations are

$$
\begin{aligned}
Y&=\mathcal L_0\mathsf B_0\eta
+\frac12\mathcal L_0\mathsf K_B\eta-i\mathcal A V,\\
\widetilde Y
&=\mathcal L_0\mathsf B_0\eta
+i\mathcal L_0\operatorname{av}_\alpha C_\alpha B_\alpha\eta
-i\mathcal A V
=Y+\frac i2\mathcal L_0\Sigma_B.
\end{aligned}
\tag{4}
$$

The fixed-rank argument made the last term small along its selected hypothetical sequence. No such rank-uniform assertion is used here.

## Exact covariant response

Define \(\mathcal L_D\) by replacing each canonical charge in the ordered smooth representation of \(\mathcal L_0\) by \(D_\alpha\), in the same order. Then

$$
S_D=(|D_1|-q)\mathcal L_D,\qquad
\mathcal F_\alpha
=\mathcal L_D(D_\alpha-q\mathsf R_\alpha)
-S_D\mathsf R_\alpha.
\tag{5}
$$

The product \(\mathcal L_D\) is a bounded ordered filter. It is not asserted to be a projection or a conditional expectation. The defect in (5) has a bounded extension described below.

On the actual column and its established angular domain,

$$
\boxed{
-iS_DV
=\mathcal L_D\mathsf B_D\eta
+i\operatorname{av}_\alpha\mathcal F_\alpha C_\alpha\eta
-i\mathcal L_D C_e.
}
\tag{6}
$$

Consequently the entire response in (4) satisfies the exact identity

$$
\boxed{
\widetilde Y
=\mathcal L_D\mathsf B_D\eta
+i\operatorname{av}_\alpha\mathcal F_\alpha C_\alpha\eta
-i(\mathcal L_D-\mathcal L_0)C_e
+i\mathcal R V.
}
\tag{7}
$$

For \(Y\), subtract \(i\mathcal L_0\Sigma_B/2\) from the right side. Thus the leading expression consists of the covariant angular source and its corrected-algebra defect, with the displayed source and Taylor remainders.

To prove (6), use the actual corrected equation \(D_\alpha\eta=q\eta\Gamma_\alpha+e_\alpha\):

$$
\mathsf B_D\eta
=-i\operatorname{av}_\alpha
(D_\alpha-q\mathsf R_\alpha)C_\alpha\eta+iC_e.
\tag{8}
$$

Apply \(\mathcal L_D\) and insert (5). On the canonical side the same calculation gives \(\mathcal L_0\mathsf B_0\eta=-iS_0V+i\mathcal L_0\operatorname{av}_\alpha C_\alpha(e_\alpha-B_\alpha\eta)\). Therefore \(\widetilde Y=-i(S_0+\mathcal A)V+i\mathcal L_0C_e\). Substituting \(S_0+\mathcal A=S_D-\mathcal R\) and then (6) proves (7).

All products in these identities have the point-domain meaning already used in the complete angular transport. In particular \(\mathcal F_\alpha C_\alpha\eta\) is an actual vector, but its norm is not estimated by pretending that the coordinate input has a uniform unweighted norm.

## The ordered algebra defect

It is useful to absorb the right Clifford action into a self-adjoint column operator:

$$
J_\alpha=D_\alpha\mathsf R_\alpha,\qquad
J_\alpha^2=D_\alpha^2,\qquad
[J_\alpha,J_\beta]
=\{D_\alpha,D_\beta\}\mathsf R_\alpha\mathsf R_\beta
\quad(\alpha\ne\beta).
\tag{9}
$$

These formulas use the actual right Clifford relations and left-right commutation. They do not impose relations between different \(D_\alpha\).

Fix the smooth positive-supported function \(k(t)=\vartheta(t^2)\mathbf1_{\{t>0\}}\), where the fixed cutoff \(\vartheta\) vanishes near zero and equals one on the source shell. Let its support be contained in \([c,C]\subset(0,\infty)\). Set

$$
K_\alpha=k(J_\alpha/q),\qquad
A_\delta=\frac{|D_1|+q}{3q}\chi_\delta(D_1^2/q^2),
\qquad
\mathcal L_D=A_\delta K_1K_2\cdots K_{16}.
\tag{10}
$$

Each \(K_\alpha\) is precisely the even-plus-odd right-Clifford factor of the regularized transport. Since \(K_1\) is first, positivity of its support gives \(|D_1|\mathcal L_D=J_1\mathcal L_D\). Hence

$$
\boxed{
\mathcal F_\alpha\mathsf R_\alpha
=\mathcal L_DJ_\alpha-J_1\mathcal L_D.
}
\tag{11}
$$

For \(\alpha>1\), keep the original order and put

$$
M_\alpha=A_\delta K_1\cdots K_{\alpha-1},
\qquad
V_\alpha=K_{\alpha+1}\cdots K_{16},
\qquad
X_\alpha=M_\alpha K_\alpha.
\tag{12}
$$

Then the exact decomposition is

$$
\begin{aligned}
\mathcal F_\alpha\mathsf R_\alpha
&=C_\alpha^0V_\alpha+M_\alpha K_\alpha[V_\alpha,J_\alpha],\\
C_\alpha^0&=X_\alpha J_\alpha-J_1X_\alpha.
\end{aligned}
\tag{13}
$$

The range and input of \(X_\alpha\) are restricted respectively to positive spectral intervals of \(J_1\) and \(J_\alpha\) contained in \([cq,Cq]\). Denote these projections by \(P_1,P_\alpha\). The Sylvester equation gives

$$
\boxed{
C_\alpha^0
=\int_0^\infty
e^{-tJ_1}P_1Y_\alpha P_\alpha e^{-tJ_\alpha}\,dt,
}
\tag{14}
$$

where

$$
\begin{aligned}
Y_\alpha
={}&M_\alpha(D_\alpha^2-D_1^2)K_\alpha\\
&+[M_\alpha,J_1]J_1K_\alpha
+J_1[M_\alpha,J_1]K_\alpha.
\end{aligned}
\tag{15}
$$

Indeed \(J_1C_\alpha^0+C_\alpha^0J_\alpha=X_\alpha J_\alpha^2-J_1^2X_\alpha=Y_\alpha\). The positive supports make the integral in (14) norm convergent once the form in (15) is represented by its bounded sandwich. The integral costs at most \(1/(2cq)\).

For \(\alpha=1\) no square comparison is needed:

$$
\mathcal F_1\mathsf R_1
=A_\delta K_1[K_2\cdots K_{16},J_1].
\tag{16}
$$

Every remaining product commutator in (13)--(16) expands in its original order into single-filter commutators. Their exact double-operator-integral formula is

$$
\boxed{
[J_\alpha,K_\beta]
=\frac1q
\operatorname{DOI}^{J_\beta/q,J_\beta/q}_{k^{[1]}}
\left(\{D_\alpha,D_\beta\}\mathsf R_\alpha\mathsf R_\beta\right),
\quad
k^{[1]}(x,y)=\frac{k(x)-k(y)}{x-y},
}
\tag{17}
$$

with the derivative value on the diagonal. This formula applies for \(\alpha\ne\beta\); the same-index commutator is zero. For curvature forms, (17) means the corresponding almost-analytic resolvent sandwich. Thus (14)--(17) express the ordered failure entirely through unequal squares and anticommutator curvature, without replacing the ordered filter by a simultaneous projection.

## Bounded form meaning and rank parameter

Let \(\sigma=\sqrt{H_{\rm can}}\) and \(b=\max_\alpha\|B_\alpha\|\). The canonical common charge domain is \(D(\sigma)\). Expanding \(D=T+B\), the off-diagonal curvature and the square differences are first-order forms with bounds of the type

$$
|\mathcal C[u,v]|
\le Cb\bigl(\|\sigma u\|\|v\|+\|u\|\|\sigma v\|\bigr)
+Cb^2\|u\|\|v\|.
\tag{18}
$$

No term \(T_\alpha B_\beta u\) is required as an \(L^2\) vector. The canonical Clifford terms cancel in this form expansion.

The resolvent of \(J_\beta/q\) maps into this common graph, since \(J_\beta=T_\beta\mathsf R_\beta+B_\beta\mathsf R_\beta\). Its graph bound is

$$
\left\|\sigma(J_\beta/q-z)^{-1}\right\|
\le q\left(1+\frac{|z|}{|\operatorname{Im}z|}\right)
+\frac b{|\operatorname{Im}z|}.
\tag{19}
$$

Insert (18)--(19) into the resolvent form of (17). The fixed smooth cutoff then gives the bounded extension

$$
\|[J_\alpha,K_\beta]\|
\le C_k(b+b^2/q).
\tag{20}
$$

Similarly, every fixed filtered charge has common graph norm \(O(q+b)\). Thus \(\|M_\alpha(D_\alpha^2-D_1^2)K_\alpha\|\le C(qb+b^2)\). The range of \([M_\alpha,J_1]\) lies in \(P_1\), while \(\|J_1K_\alpha\|\le C(q+b)\). Applying (14) proves

$$
\boxed{
\|\mathcal F_\alpha\|
\le Cb(1+b/q)^2.
}
\tag{21}
$$

There is no shrinking-width loss in this bound. The factor \(A_\delta\) enters only by its uniformly bounded supremum and commutes with \(J_1\); no derivative of \(\chi_\delta\) is taken. The constants depend on the sixteen fixed polarization filters, not on the column multiplicity.

More information is retained by (14)--(17) than by (21): a cancellation in the actual filtered square defect or anticommutator improves the corresponding term directly. In particular, if \(b\le C_B(N)/R\) and \(q\asymp N^{-1/2}\), then

$$
\frac{\|\mathcal F_\alpha\|}{q}
\le C\lambda_N(1+\lambda_N)^2,
\qquad
\lambda_N=\frac{C_B(N)}{qR}
\asymp\frac{C_B(N)\sqrt N}{R}.
\tag{22}
$$

This is a genuine dimensionless parameter for the global ordered algebra defect. It does not bound \(\mathcal F_\alpha C_\alpha\eta\) without the coordinate weight. In particular, small \(\lambda_N\) alone cannot remove the second term of (7).

## Curvature on the actual analysis range

There is a separate identity which uses the physical origin of \(F\). Let

$$
G=F^*F,\qquad
\mathcal C_{\alpha\beta}
=\{D_\alpha,D_\beta\}-2\delta_{\alpha\beta}D_1^2.
\tag{23}
$$

The contraction \(F\) has \(0\le G\le I\), but \(G\) is not replaced by the identity. For physical form-domain vectors \(u,v\), define

$$
\begin{aligned}
\mathfrak g_{\alpha\beta}[u,v]
&=\langle Q_\alpha u,(G-I)Q_\beta v\rangle,\\
\mathfrak e_{\alpha\beta}[u,v]
&=\langle FQ_\alpha u,E_\beta v\rangle
+\langle E_\alpha u,FQ_\beta v\rangle
+\langle E_\alpha u,E_\beta v\rangle.
\end{aligned}
\tag{24}
$$

Expanding \(D_\alpha F=FQ_\alpha+E_\alpha\) on both sides of the curvature form gives

$$
\boxed{
\begin{aligned}
\mathcal C_{\alpha\beta}[Fu,Fv]
={}&\mathfrak g_{\alpha\beta}[u,v]
+\mathfrak g_{\beta\alpha}[u,v]
-2\delta_{\alpha\beta}\mathfrak g_{11}[u,v]\\
&+\mathfrak e_{\alpha\beta}[u,v]
+\mathfrak e_{\beta\alpha}[u,v]
-2\delta_{\alpha\beta}\mathfrak e_{11}[u,v].
\end{aligned}
}
\tag{25}
$$

The terms without \(G-I\) or \(E\) cancel by the original physical Clifford form identity. Formula (25) contains neither a derivative \(D_\alpha E_\beta\) nor a charge derivative of \(B_\alpha\). It retains the actual analysis Gram defect.

Fix a numerical \(c_0>1\) and let \(\Pi_q=\mathbf1_{[0,c_0q^2]}(H)\). Introduce the actual quantities

$$
\varepsilon_{\rm obs}
=\|(I-G)^{1/2}\Pi_q\|^2,
\qquad
\varepsilon_E
=\max_\alpha\|E_\alpha\Pi_q\|.
\tag{26}
$$

The physical charges preserve \(\Pi_q\) and have norm at most \(\sqrt{c_0}q\) there. Cauchy--Schwarz in (25) therefore proves the bounded-form estimate

$$
\boxed{
\left\|
\Pi_qF^*\mathcal C_{\alpha\beta}F\Pi_q
\right\|_{\rm form}
\le C_{c_0}
\left(q^2\varepsilon_{\rm obs}
+q\varepsilon_E+\varepsilon_E^2\right).
}
\tag{27}
$$

The notation denotes the unique bounded operator representing this compressed form. It does not assert an uncompressed curvature operator with that norm.

For explicit parameters, retain the actual observation coefficients \(0\le\|u\|^2-\|Fu\|^2\le a_{N,R}\|H^{1/2}u\|^2+b_{N,R}\|u\|^2\). The accepted complete three-halves intertwiner estimate, with its rank coefficient denoted by \(C_E(N)\), gives

$$
\begin{aligned}
\varepsilon_{\rm obs}
&\le c_0q^2a_{N,R}+b_{N,R},\\
\varepsilon_E
&\le C_E(N)R^{-3/2}(1+\sqrt{c_0}q).
\end{aligned}
\tag{28}
$$

Thus, in a mass window \(q\asymp N^{-1/2}\), the curvature in (27), divided by \(q^2\), tends to zero under the explicit sufficient conditions

$$
c_0q_N^2a_{N,R_N}+b_{N,R_N}\longrightarrow0,
\qquad
\frac{C_E(N)\sqrt N}{R_N^{3/2}}\longrightarrow0,
\qquad R_N\ge R_*(N).
\tag{29}
$$

If a separately tracked estimate gives \(a_{N,R}+b_{N,R}\le C_{\rm obs}(N)/R\), its sufficient observation condition is \(C_{\rm obs}(N)/R_N\to0\). No polynomial degree for the complete forest constants is assigned here.

Equations (25)--(29) are actual growing-rank information about the analyzed physical band. They do not yet control (17) on all of its intermediate resolvent vectors, or control \(\mathcal F_\alpha C_\alpha\eta\). The vector \(C_{{\rm ph},\alpha}\Psi\) need not remain in the physical \(q^2\) band, and the normalized charge words need not preserve the analysis range. The range Gram factors and the required coordinate weights cannot be discarded when attempting that next step.

## The radius connection and covariance

A double-commutator interpretation of the covariant angular term has one additional exact contribution. For the total canonical \(f=r_{\rm can}^2/2\), the canonical scalar symbol gives \(C_\alpha=i[T_\alpha,f]\). Consequently

$$
\boxed{
\operatorname{av}_\alpha[D_\alpha,[D_\alpha,f]]
=\mathsf B_D
+\operatorname{av}_\alpha[D_\alpha,[B_\alpha,f]].
}
\tag{30}
$$

This is initially a common-core or form identity. The connection can contain nonlocal inherited kernels, so \([B_\alpha,f]\) is not set to zero. Its actual radial support nevertheless gives a quantitative estimate.

The full connection kernels have bounded displacement of squared total radius, with \(|f_{\rm out}-f_{\rm in}|\le\Delta_N\) and \(\Delta_N=O(N)\). This property includes the inherited mixed rows. Divide the spectrum of \(f\) into intervals of width \(\Delta_N\). The connection has only finitely many corresponding block diagonals, and each diagonal has norm at most \(\|B_\alpha\|\). The commutator with the integer-valued interval index is therefore bounded by a fixed multiple of \(\|B_\alpha\|\); the difference between \(f\) and that index times \(\Delta_N\) is a bounded multiplier of norm at most \(\Delta_N\). Hence, writing \(Z_\alpha=[B_\alpha,f]\),

$$
\boxed{
\|Z_\alpha\|\le C\Delta_N b,\qquad
\|Z_\alpha\Omega\|+\|\Omega Z_\alpha\|
\le C\Delta_N w_B,
\quad
w_B=\max_\beta\{\|B_\beta\Omega\|,\|\Omega B_\beta\|\}.
}
\tag{31}
$$

The same block argument applies to \(B_\alpha\Omega\) and \(\Omega B_\alpha\), which have the same radial propagation and commute with \(f\) through the scalar weight in the required product rule. This proves the weighted assertion, rather than inferring it from an unweighted commutator bound.

For either \(\mathcal L=\mathcal L_0\) or \(\mathcal L=\mathcal L_D\), one has \(\|\mathcal L D_\alpha\|\le C(q+b)\). For \(\mathcal L_0\) this is the canonical energy restriction plus bounded \(B_\alpha\). For \(\mathcal L_D\), its adjoint begins with \(K_{16}\), which maps into the common canonical charge graph with norm \(O(q+b)\). Thus the following commutator is a well-defined weak filtered vector even if \(Z_\alpha\eta\notin D(D_\alpha)\):

$$
\boxed{
\left\|
\mathcal L\operatorname{av}_\alpha[D_\alpha,Z_\alpha]\eta
\right\|
\le C\Delta_N b
\left((q+b)\|\eta\|+\|e\|_{\rm rms}\right).
}
\tag{32}
$$

Indeed the first term is the bounded extension \((\mathcal L D_\alpha)Z_\alpha\eta\), while the second uses \(D_\alpha\eta=q\eta\Gamma_\alpha+e_\alpha\). No charge derivative of \(Z_\alpha\) is estimated. In particular the radius-connection term in (30) can be small quantitatively.

If \(b\le C_B(N)/R\), \(\|\eta\|\le1\), and the actual point source satisfies \(\|e\|_{\rm rms}\le C_{\rm point}(N)R^{-5/2}\), then at \(q\asymp N^{-1/2}\) the bound is

$$
C\left(
\frac{C_B(N)\sqrt N}{R}
+\frac{N C_B(N)^2}{R^2}
+\frac{N C_B(N)C_{\rm point}(N)}{R^{7/2}}
\right).
\tag{33}
$$

A covariant conditional-mean description must still retain the corrected-algebra terms in (11)--(17). Nor does an approximate corrected point equation justify replacing the canonical angular pairing by the bounded free-center mean: the canonical polarization covariance remains in the actual input \(\eta\).

A simple covariance check shows why the first response itself should not be discarded. Let \(U_t=e^{itG_0}\), where \(G_0\) is a bounded self-adjoint admissible operator commuting with every \(C_\alpha\) and right Clifford action, and suppose the commutators \(i[G_0,T_\alpha]\) are bounded. For the actual unitary reexpression \(D_\alpha(t)=U_tT_\alpha U_t^*\), functional calculus and the fixed product order give

$$
\mathscr S_{q,\delta}(D(t))=U_tS_0U_t^*,
\qquad
D\mathscr S_{q,\delta}(T)[\,i[G_0,T]\,]
=i[G_0,S_0].
\tag{34}
$$

For any actual common-domain column \(\eta_0\), set \(\eta_t=U_t\eta_0\), \(V_t=U_tV_0\), and \(e_{t,\alpha}=U_t(T_\alpha\eta_0-q\eta_0\Gamma_\alpha)\). Then

$$
-i\mathscr S_{q,\delta}(D(t))V_t
=U_t(-iS_0V_0).
\tag{35}
$$

The corrected Clifford curvature vanishes for this unitary family, but the derivative in (34) need not vanish. This is covariance of the actual operators and their residual, with no assumed canonical eigenstate. Any reduction to curvature must therefore preserve this change-of-frame covariance and the complete first response.

## Actual source and whole atom

The nonperturbative transported source is \(-iS_DV\). To state its scope without a fixed-rank limit, let

$$
\tau_{N,R,q,\delta}
=\|(FS^{\rm ph}-S_DF)\Omega_{\rm ph}\|,
\qquad
Z_V=V-FV^{\rm ph}.
\tag{36}
$$

The actual coordinate defect is bounded by \(Z_N\), with the conservative estimate \(Z_N\le\sqrt2(N-1)\). Since \(\|\Omega_{\rm ph}^{-1}V^{\rm ph}\|\le1/\sqrt2\) and \(\|S_D\|\le C\delta q\), the exact physical identity \(X=q^{-1}\chi_\delta(H/q^2)W=-iS^{\rm ph}V^{\rm ph}\) implies

$$
\boxed{
\|FX+iS_DV\|
\le \tau_{N,R,q,\delta}/\sqrt2+C\delta qZ_N.
}
\tag{37}
$$

The accepted weighted corrected intertwiner bounds \(\tau\) by \(C_{N,\delta}R^{-1/2}(1+(qR)^{-1})^{18}\). At growing rank this is an explicit hypothesis to pay, together with the coordinate term; it is not absorbed into an unspecified fixed-rank limit.

Likewise, (2) and the canonical source equation give exactly \(\widetilde Y=-iS_DV+i\mathcal R V+i\mathcal L_0C_e\). With \(b=\max\|B_\alpha\|\), \(w_B=\max(\|B_\alpha\Omega\|,\|\Omega B_\alpha\|)\), and \(v_C=\max\|[T_\alpha,\Omega]\|\), the established ordered first-variation estimate retains the quantitative remainder

$$
\|\mathcal R V\|
\le C\left(\frac{w_Bb}{\delta q}
+\frac{v_Cb^2}{\delta^2q^2}\right)
\|\Omega^{-1}V\|,
\qquad
\|\Omega^{-1}V\|\le\|\eta\|/\sqrt2.
\tag{38}
$$

The point-source estimate separately controls \(\|C_e\|\le C_{\rm point}(N)R^{-3/2}\). Equations (37)--(38), rather than omission of the first variation or of \(\Sigma_B\), specify when the actual physical source is approximated by \(\widetilde Y\).

The whole physical energy atom remains absent from \(X\), because \(P_{q^2}S^{\rm ph}=0\). Put \(P_E=\mathbf1_{\{q^2\}}(H)\), and choose the fixed \(c_0\) in (26) to contain the source shell. Return through the actual analysis gives

$$
\begin{aligned}
P_EF^*(-iS_DV)
&=P_E(G-I)X+P_EF^*(-iS_DV-FX),\\
\|P_EF^*(-iS_DV)\|
&\le\sqrt{\varepsilon_{\rm obs}}\|X\|
+\tau_{N,R,q,\delta}/\sqrt2+C\delta qZ_N.
\end{aligned}
\tag{39}
$$

Here \((I-G)^2\le I-G\) and the physical energy support of \(X\) prove the first error bound. Thus the atom constraint is transported for the complete source with its actual Gram defect retained. Neither (37) nor (39) assigns separate atom cancellation to the terms of (7), claims that the canonical coefficient is exactly polarized, or uses a localized angular atom as positive capture.

## Provenance

The own-unit entry was reread in full for batch 85. This note uses the accepted primitive domains, complete corrected intertwiner, analysis observation, coordinate defect and ordered first-variation estimates at their stated scopes. The exact covariant response, signed-charge reduction, curvature DOI and Sylvester decomposition, and derivative-free range Gram/error identity are derived above. A focused helper derived the ordered DOI decomposition and its bounded form extension. The Markdown style skill is applied. Only this new note is written; no external source, other research unit, forum action, old-proof audit, shared metadata edit or commit is involved. The new conclusions await independent review, and the increasing-rank finite-mass question remains open.
