# Binary prepared point frame

Date: 2026-10-22. Batch: 075. Status: a constructive finite-frame reconstruction of the actual point projection and the point Gram of any specified physical source column, conditional on the existing exhaustive capture constant. It separates the complete physical observation frame from the original prepared family, keeps the source mass metric, and preserves the exact on-shell nonradiating kernel. For the original binary preparation the result gives a matrix atomic upper budget, without an unproved lower coupling bound. The deduction awaits independent review.

The unit [ENTRY](../ENTRY.md) was read in full. Inputs are the [physical Gaussian moment certificate](physical-gaussian-moment-certificate.md), the [physical core capture conversion](physical-core-hermite-capture.md), the [original error accuracy](binary-original-error-accuracy.md), and the [full-port spectral criterion](binary-feedback-spectral-criterion.md). No old certificate was rerun. No source, physical Hamiltonian or matching coordinate is replaced.

## Specified physical source

Fix the actual physical Hamiltonian $H\ge0$ in one consistent energy normalization. Let

$$
S:\mathbb C^r\longrightarrow\mathscr H
\tag{1}
$$

be a specified finite physical column: for example a finite part of the original captured binary preparation, or one of the separately specified static compact physical frames. The conclusions below do not identify these different preparations with each other.

Its exact physical mass matrix is

$$
M_S=S^*S.
\tag{2}
$$

Remove only redundant coefficient directions, so that $M_S>0$ on the remaining coefficient space. The coordinate-independent point Gram is

$$
\mathsf G_{S,E}
=M_S^{-1/2}S^*P_ESM_S^{-1/2},
\qquad P_E=\mathbf1_{\{E\}}(H),
\qquad 0\le\mathsf G_{S,E}\le I.
\tag{3}
$$

This is an analysis normalization of the same physical column, not a new prepared state. For an exactly isometric frame, $M_S=I$. No uniform lower bound for an arbitrary source mass matrix is assumed.

The complete physical feedback model supplies a second exact expression. Define the atomic coefficient by

$$
\mathsf r_E(S)
=\lim_{\eta\downarrow0}i\eta
\bigl[\mathcal M(E+i\eta)^{-1}d_S(E+i\eta)\bigr]
=-B_EP_ES,
\tag{4}
$$

Here $B_E=a_-|_{\operatorname{Ran}P_E}$ and $\mathcal M=I-R_eR_i$. The physical resolvent satisfies $i\eta(H-E-i\eta)^{-1}S\to-P_ES$ strongly in the actual operator graph. Boundedness of the physical trace on that graph justifies the limit in (4). No meromorphic neighborhood of an embedded point eigenvalue is assumed. The [full-port result](binary-feedback-spectral-criterion.md#every-physical-point-eigenspace-is-visible) proves that $B_E$ is injective and that its positive Herglotz atom is $\Sigma_E=2hB_EB_E^*$. Hence

$$
\boxed{
S^*P_ES
=2h\,\mathsf r_E(S)^*\Sigma_E^\dagger\mathsf r_E(S).
}
\tag{5}
$$

The pseudoinverse is taken on the finite range of the actual positive atom. Formula (5) uses the complete physical port. The radiating product annihilates a nonradiating atomic coefficient and cannot replace this atom metric.

## Exhaustive capture frame

Let $A:\mathbb C^D\to\mathscr H$ be an orthonormal basis of the complete physical Hermite space through a fixed degree and width, including every physical Clifford component and all ordinary types in that cutoff. Suppose the actual eigenvector capture bound is

$$
A^*A=I,\qquad
P_EAA^*P_E\ge\kappa P_E,\qquad
0<\kappa\le1,
\qquad E\in I.
\tag{6}
$$

This is the genuine hypothesis supplied by the physical moment or core-mass conversion. It is an inequality on each whole eigenspace, including its degenerate superpositions. It is not an assertion about arbitrary continuum vectors.

The [core conversion](physical-core-hermite-capture.md) supplies (6) with $\kappa=\kappa_0/8$ once its physical core-mass lower bound and cutoff constants are certified. The [first-moment conversion](first-moment-hermite-capture.md) supplies another explicit choice once its moment constant is certified. Those constants and the required frame size remain unevaluated here. When the binary normalization $H=\mathbb H_h$ is used, the frame is transported by the same unitary dilation and energy rescaling; an unscaled capture constant is not silently reused at a different energy ceiling.

Put

$$
T_E=P_EA,\qquad
G_E=A^*P_EA=T_E^*T_E,\qquad
C_{E,S}=A^*P_ES.
\tag{7}
$$

Equation (6) implies that $T_E$ maps onto the whole eigenspace. Its rank is $\dim\operatorname{Ran}P_E\le D$, and every nonzero eigenvalue of $G_E$ lies in $[\kappa,1]$.

The actual point projection and source Gram are therefore

$$
\boxed{
\begin{aligned}
P_E&=T_EG_E^\dagger T_E^*,\\
P_ES&=T_EG_E^\dagger C_{E,S},\\
S^*P_ES&=C_{E,S}^*G_E^\dagger C_{E,S}.
\end{aligned}}
\tag{8}
$$

These identities follow from the singular-value decomposition of the surjective map $T_E$. They retain every point vector, including a nonradiating one. In particular,

$$
\boxed{
C_{E,S}^*C_{E,S}
\le S^*P_ES
\le\kappa^{-1}C_{E,S}^*C_{E,S},
\qquad
P_ES=0\ \Longleftrightarrow\ C_{E,S}=0.
}
\tag{9}
$$

Thus a complete capture frame reduces the actual source-conditioned point question to a finite mixed Gram. It does not supply a nonzero value of that Gram.

## Full polynomial images

There is a constructive approximation of (7)–(8) using the full physical images of $A$, rather than a Galerkin Hamiltonian. Write

$$
\mu_A(B)=\operatorname{Tr}(A^*\mathbf1_B(H)A),
\qquad
m_j=\operatorname{Tr}(A^*H^jA).
\tag{10}
$$

The physical Hermite construction gives, at every fixed physical normalization,

$$
m_j\le D B^j(j!)^2
\tag{11}
$$

for a finite $B$. Its proof applies the complete BFSS polynomial differential expression to the Gaussian columns, keeping all intermediate oscillator and Clifford components. The constant may depend on $h$ when $H=\mathbb H_h$.

For a fixed target $E>0$, let $\gamma_m>0$ decrease to zero and minimize

$$
\begin{aligned}
\ell_m(E)
&=\min_{\substack{p\in\mathbb C[\lambda]\\
\deg p\le m,\ p(E)=1}}
\left(\int|p(\lambda)|^2\,d\mu_A(\lambda)
+\gamma_m\|\operatorname{coef}p\|^2\right).
\end{aligned}
\tag{12}
$$

The minimizing polynomial $p_{m,E}$ is determined by a finite positive matrix. With

$$
\mathbf H_m=(m_{j+k})_{j,k=0}^m,\qquad
v_m(E)=(1,E,\ldots,E^m)^T,
\tag{13}
$$

its coefficient vector and minimum are

$$
\boxed{
c_{m,E}
=\frac{(\mathbf H_m+\gamma_m I)^{-1}v_m(E)}
{v_m(E)^*(\mathbf H_m+\gamma_m I)^{-1}v_m(E)},
\qquad
\ell_m(E)
=\frac1{v_m(E)^*(\mathbf H_m+\gamma_m I)^{-1}v_m(E)}.
}
\tag{14}
$$

Since $E$ and the moments are real, the displayed minimizer may be taken real. Regularization handles a singular unregularized Hankel matrix.

The same square-root exponential argument as in the Gaussian moment certificate proves

$$
\ell_m(E)\downarrow\mu_A(\{E\}).
\tag{15}
$$

For clarity, only polynomials in the physical energy are needed here. Symmetrize $\mu_A$ under $\lambda=t^2$. Bound (11) gives an exponential moment in $|t|$, so polynomials are dense also in the space weighted by $1+t^4$. Symmetrizing those polynomials gives density of energy polynomials in $L^2((1+\lambda^2)d\mu_A)$. Given a compact bump $\varphi_\delta=1$ near $E$, approximate

$$
\frac{1-\varphi_\delta(\lambda)}{\lambda-E}
$$

in that weighted space by a polynomial $q$. Then $p(\lambda)=1-(\lambda-E)q(\lambda)$ satisfies $p(E)=1$ and approximates $\varphi_\delta$ in $L^2(\mu_A)$. First fix this polynomial, then send the regularization to zero, and finally shrink the bump. Its squared norm tends to $\mu_A(\{E\})$, proving (15). This density argument concerns the spectral measure of the established complete frame $A$; it asserts no density or cyclicity for the prepared family $S$.

Define the finite physical columns

$$
X_m=p_{m,E}(H)A,\qquad
Y_m=(I-P_E)X_m,\qquad
\varepsilon_m=\|Y_m\|.
\tag{16}
$$

Since $p_{m,E}(E)=1$,

$$
X_m=T_E+Y_m,\qquad
\operatorname{Ran}Y_m\perp\operatorname{Ran}P_E,
\tag{17}
$$

and, exactly,

$$
\boxed{
\|X_m-T_E\|_{\rm HS}^2
=\|X_m\|_{\rm HS}^2-\mu_A(\{E\})
\le\ell_m(E)-\mu_A(\{E\})
\longrightarrow0.
}
\tag{18}
$$

Thus $\varepsilon_m\to0$. Every column of $X_m$ is an actual polynomial Gaussian with finite known degree at that order. In particular, $X_m$ is computed from $H^jA$, not from $(A^*HA)^j$.

## Finite projection reconstruction

Let

$$
G_m=X_m^*X_m.
\tag{19}
$$

The orthogonality in (17) gives the stronger exact decomposition

$$
G_m=G_E+Y_m^*Y_m.
\tag{20}
$$

If $r_E=\operatorname{rank}P_E$, its top $r_E$ eigenvalues are at least $\kappa$, by positivity and (6). All its remaining eigenvalues are at most $\varepsilon_m^2$, by the min–max principle on $\ker G_E$. Consequently, once $\varepsilon_m^2<\kappa/2$, the spectral cutoff at $\kappa/2$ separates exactly these two groups.

Define the finite matrix and its physical lift by

$$
\begin{aligned}
F_\kappa(G_m)
&=\mathbf1_{[\kappa/2,\infty)}(G_m)G_m^\dagger,\\
Q_{m,E}
&=X_mF_\kappa(G_m)X_m^*.
\end{aligned}
\tag{21}
$$

This is an orthogonal projection onto the left singular vectors of $X_m$ whose squared singular values are at least $\kappa/2$. It is built from actual finite physical columns.

When $\varepsilon_m^2<\kappa/2$, its rank is $r_E$. A unit vector in its range has the form $X_ma$ with $a$ in the selected coefficient subspace and $\|a\|\le\kappa^{-1/2}$. Therefore its component perpendicular to the point eigenspace has norm at most $\varepsilon_m/\sqrt\kappa$. Equal finite rank gives

$$
\boxed{
\operatorname{rank}Q_{m,E}=r_E,\qquad
\|Q_{m,E}-P_E\|
\le\frac{\varepsilon_m}{\sqrt\kappa}
\longrightarrow0.
}
\tag{22}
$$

This includes the case $P_E=0$: then every eigenvalue of $G_m$ eventually lies below the cutoff and $Q_{m,E}=0$.

For the unchanged source column $S$, set

$$
C_{m,S}=X_m^*S.
\tag{23}
$$

These are finitely many actual physical pairings with the complete polynomial images of $A$. The source itself need only belong to the physical Hilbert space; it need not have a Gaussian representation or lie in every Hamiltonian power domain. Equations (18) and (22) give

$$
\boxed{
\begin{aligned}
C_{m,S}&\longrightarrow C_{E,S},\\
C_{m,S}^*F_\kappa(G_m)C_{m,S}
&=S^*Q_{m,E}S\longrightarrow S^*P_ES,\\
\|S^*Q_{m,E}S-S^*P_ES\|
&\le\|S\|^2\frac{\varepsilon_m}{\sqrt\kappa}.
\end{aligned}}
\tag{24}
$$

After using the original mass matrix, the last bound improves to the coordinate-independent form

$$
\boxed{
\left\|
M_S^{-1/2}S^*Q_{m,E}SM_S^{-1/2}
-\mathsf G_{S,E}
\right\|
\le\frac{\varepsilon_m}{\sqrt\kappa}.
}
\tag{25}
$$

The convergence rate, the capture constant and the point mass in (18) are not numerically evaluated. In particular, (22) does not supply a certified finite stopping index merely because its finite matrix can be formed. Equations (18)–(25) are a constructive reconstruction and error formula, not an evaluated point-spectrum exclusion.

## Original binary preparation

The fifth-order preparation has a uniform operator comparison on its actual captured seed class,

$$
E_h=J_0^{(5)}(0)C_h,\qquad
E_h-W_hA_{5,h}^{\rm out}=\Delta_{5,h},
\qquad
\|\Delta_{5,h}\|\le Ch^5,
\tag{26}
$$

as recorded in [prepared point energy graph](prepared-point-energy-graph.md). The entire four-history coefficient is retained and $P_{\rm pp}W_h=0$. Therefore

$$
E_h^*P_{\rm pp}E_h
=\Delta_{5,h}^*P_{\rm pp}\Delta_{5,h}
\le Ch^{10}I.
\tag{27}
$$

For a finite original seed column with a common bounded regular-interface graph and the same phase support as the [physical filter bridge](binary-physical-filter-bridge.md), the stronger local result applies uniformly to its finite coefficient space. Write its actual fifth-order physical column as $S_h$, its same-seed complete ninth-order coefficient as $A_{9,h}$, and retain the shared old normalization. On the fixed observation interval $I_0$ the bridge gives

$$
R_h=\zeta(H)(W_hA_{9,h}-S_h),\qquad
\|R_h\|\le Ch^8,\qquad
\zeta=1\ \hbox{on }I_0.
\tag{28}
$$

This is an operator bound from the specified finite seed norm. For a growing column family the corresponding common graph operator norm must be supplied; an individual-column estimate is not silently made dimension independent.

Let $P_{{\rm pp},I_0}=P_{\rm pp}\mathbf1_{I_0}(H)$. Applying it to (28) gives the exact sign

$$
P_{{\rm pp},I_0}S_h=-P_{{\rm pp},I_0}R_h.
\tag{29}
$$

Consequently

$$
\boxed{
\sum_{E\in I_0}S_h^*P_ES_h
=S_h^*P_{{\rm pp},I_0}S_h
=R_h^*P_{{\rm pp},I_0}R_h
\le Ch^{16}I.
}
\tag{30}
$$

The sum is the actual point spectral projection. It includes every multiplicity and threshold eigenvalue, without an eigenvalue-spacing or point-count factor. From (5),

$$
\sum_{E\in I_0}
\mathsf r_E(S_h)^*\Sigma_E^\dagger\mathsf r_E(S_h)
\le Ch^{15}I.
\tag{31}
$$

For the original mass matrix $M_{S_h}$, (30) becomes

$$
\sum_{E\in I_0}\mathsf G_{S_h,E}
\le Ch^{16}M_{S_h}^{-1}.
\tag{32}
$$

If its verified lower mass bound is $M_{S_h}\ge m_hI$, the right side is at most $Ch^{16}/m_h$. No uniform source Gram gap is added to the hypotheses.

The complete Hermite capture in (6) is a lower bound on the observation of each eigenspace. Equations (27) and (30) are upper bounds on the coupling of a different, prepared family. Neither reverses the other.

For example, if an actual finite coefficient matrix $L_h$ were to satisfy

$$
\|A-S_hM_{S_h}^{-1/2}L_h\|\le\delta_h,
\tag{33}
$$

then every normalized point eigenvector in the window would obey

$$
\sqrt\kappa
\le\delta_h
+\|L_h\|\sqrt{C h^{16}/m_h}.
\tag{34}
$$

A violation would exclude that eigenspace. This specifies the missing quantitative transfer between the two actual frames. No bound of the form (33) is currently supplied. In particular, a prepared column confined to fixed ordinary sectors cannot approximate complete Hermite columns in orthogonal sectors; those columns have unit distance from its range. Restricting a test to a common exact sector must be stated explicitly and does not establish a full-space conclusion.

## On-shell source kernel

The reconstruction keeps an exact kernel that is relevant to the actual static source definitions. For any fixed physical domain column $V$, put

$$
Q_E=(H-E)V.
\tag{35}
$$

Then, at that same physical energy,

$$
\boxed{
P_EQ_E=0,\qquad
C_{E,Q_E}=0,\qquad
Q_E^*P_EQ_E=0,\qquad
\mathsf r_E(Q_E)=0.
}
\tag{36}
$$

In particular, if $u_E$ is an exact local stationary field and $\chi u_E$ is its compact physical domain realization, its complete cut source $(H-E)(\chi u_E)$ has this property. All incoming, outgoing, lateral, fast and interface contributions are part of that single source. Their sum cannot be replaced by its incoming cap when applying (36). The corresponding full on-shell outgoing response is the compact field and has no exterior radiation.

For a static source with an additional original input column,

$$
\mathcal G_E=(H-E)V-J_{\rm in},
\tag{37}
$$

the exact identities instead are

$$
\boxed{
P_E\mathcal G_E=-P_EJ_{\rm in},\qquad
C_{E,\mathcal G_E}=-C_{E,J_{\rm in}},\qquad
\mathcal G_E^*P_E\mathcal G_E=J_{\rm in}^*P_EJ_{\rm in}.
}
\tag{38}
$$

This is the source structure used by the target-height compact construction, after making its energy shift explicit. Its point component is not zero unless the original input's point component is zero. The source mass matrix in (3) is still the actual mass of $\mathcal G_E$; equal unnormalized atomic Grams in (38) do not equate the two normalized preparations.

The cancellation in (36) is on shell. Freezing the source at $E_0$ gives, at another point energy $\lambda$,

$$
P_\lambda(H-E_0)V=(\lambda-E_0)P_\lambda V.
\tag{39}
$$

Thus an energy-dependent coboundary family can be blind at its own energy while coupling at other energies. The companion [contact point divisibility](binary-contact-point-divisibility.md) records the complete contact-source mixed Gram and frozen matching compatibility, retaining the same physical source.

Finally, taking more Hamiltonian images of an unchanged source does not create new directions in a fixed point eigenspace. Whenever the indicated columns exist,

$$
P_E[\,S,HS,\ldots,H^mS\,]
=P_ES[\,I,EI,\ldots,E^mI\,].
\tag{40}
$$

The point Gram of this enlarged list has the same rank as $S^*P_ES$. Full moments can diagnose the source's existing atomic measure; they do not prove prepared-family cyclicity or remove its on-shell kernel.

The new finite reconstruction (21)–(25) succeeds because its starting frame is the separately justified complete capture frame (6). It supplies the actual point Gram of the original source, with its physical mass metric and all point directions retained. A numerical capture constant, a finite convergence bound, and any positive lower coupling for the prepared family remain separate inputs.
