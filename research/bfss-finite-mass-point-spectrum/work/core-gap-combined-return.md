# Core-gap combined return

An interior canonical spectral filter gives a new physical coefficient with mass-order canonical energy. Precisely, the coefficient in (65) satisfies (66), with additive energy $h/s^3\asymp h^{7/4}$ and norm loss $O(q[u]/h+s^{-2}\|u\|^2)$. The original unfiltered coefficient $J_R^*u$ is not asserted to satisfy this improved estimate.

The proof combines the three additive returns left in the [preceding note](core-gap-returned-transport.md). A finite actual four-term reduction has a remainder below mass order. Two variational comparisons then reduce its double low-window compression to a finite fiber trial, whose anisotropic Clifford coefficient is explicitly controlled. A separate reciprocity argument proves the filtered coefficient's energy estimate. The full normal inverse, old odd derivative source, density, Gauss law, and range defect are retained.

The results below concern the fifty-fourth batch. The original positive point-spectrum question remains open. Every estimate imported from the preceding batch is used at its accepted scope; its proof is not independently re-audited here.

## Setting

Keep the accepted scales and physical operators

$$
h=(N^2-1)^{-1},\qquad s^2=(N^2-1)/N,\qquad
\lambda=hs,\qquad d_c=k\ell,\quad k\le K,
\tag{1}
$$

and

$$
D=F+G,\quad F=E+R_{\rm der},\quad G=S+Z,
\qquad J=J_R,\quad P=JJ^*,\quad Q=1-P.
\tag{2}
$$

Here $S$ is the canonical physical slow charge, with its global self-adjoint realization used only where spectral calculus is stated. All actual complementary operators retain the inherited physical minimal domain $\mathcal F_Q$. Their blocks are

$$
A_0=S+W,\quad B=B_{\rm e}+B_{\rm o},\quad
R=R_{\rm e}+R_{\rm o},\quad C=QD|_{\mathcal F_Q},
\qquad H_C=C^*C.
\tag{3}
$$

The actual Schur charge is $S_0=A_0-RC^\dagger B$, and its compatibility column is $d=(1-\Pi)B$, where $\Pi$ is the projection onto the range of $C$. For $\eta=J^*u$ the accepted reconstruction gives

$$
\|S_0\eta\|^2+\|d\eta\|^2\le(1+C/s)q[u].
\tag{4}
$$

Write $d_\eta=\|S\eta\|$ and $m_\eta=\|\eta\|$. The preceding batch supplies

$$
\begin{aligned}
\|B_{\rm e}\eta\|&\le C\sqrt h\,m_\eta,
&\|B_{\rm o}\eta\|&\le C\sqrt{h/s}\,(\sqrt N d_\eta+m_\eta),\\
\|R_{\rm e}w\|&\le Cs^{-1/2}\|Cw\|,
&\|R_{\rm o}w\|&\le Cs^{-1}\|Cw\|.
\end{aligned}
\tag{5}
$$

In particular $B_{\rm o}$ is still a graph-bounded differential column. It is not declared bounded on the entire slow Hilbert space.

Set $F_Q=QFQ$, $G_Q=QGQ$. The closed parity-diagonal form and its restrictions are

$$
H_{\rm d}=H_{\rm e}\oplus H_{\rm o},\qquad
\mathfrak h_{\rm d}[w]=\|F_Qw\|^2+\|G_Qw\|^2.
\tag{6}
$$

The accepted complete mixed-square estimate, including $R_{\rm der}$ and $Z$, gives

$$
H_C=H_{\rm d}^{1/2}(I+\mathcal V)H_{\rm d}^{1/2},
\quad \mathcal V^*=\mathcal V,\quad
\Gamma\mathcal V\Gamma=-\mathcal V,\quad
\|\mathcal V\|\le\kappa\le Cs^{-1/2}.
\tag{7}
$$

This is an equality of closed forms. Also $H_{\rm d}\ge\gamma^2I$, with $\gamma\asymp\sqrt\lambda$. Thus its form domain is the original $C$ graph domain, with equivalent norms. No boundary realization is changed by (7).

## Finite actual reduction

Introduce the bounded maps

$$
U_{\rm e}=R_{\rm e}H_{\rm e}^{-1/2},\qquad
U_{\rm o}=R_{\rm o}H_{\rm o}^{-1/2},\qquad
\mathsf F_\epsilon=F_QH_\epsilon^{-1/2},\qquad
\mathsf G_\epsilon=G_QH_\epsilon^{-1/2}.
\tag{8}
$$

Their domains are the indicated parity spaces. The two maps $\mathsf F_\epsilon,\mathsf G_\epsilon$ have norm at most one, whereas

$$
\|U_{\rm e}\|\le Cs^{-1/2},\qquad
\|U_{\rm o}\|\le Cs^{-1}.
\tag{9}
$$

For instance (5) applies to $H_\epsilon^{-1/2}v$ by form approximation, and $\|CH_\epsilon^{-1/2}\|\le\sqrt{1+\kappa}$. Every expression below is first written with these bounded form factors. A displayed differential expression is only an equivalent compact-core notation.

The exact full return is

$$
K=RH_{\rm d}^{-1/2}(I+\mathcal V)^{-1}
(CH_{\rm d}^{-1/2})^*B.
\tag{10}
$$

Use the finite identity

$$
(I+\mathcal V)^{-1}=I-\mathcal V+
\mathcal V^2(I+\mathcal V)^{-1}.
\tag{11}
$$

Its returned remainder has norm at most
$C s^{-1/2}\kappa^2(\|B_{\rm e}\eta\|+\|B_{\rm o}\eta\|)$.
Parity leaves four terms which need be retained at the preceding batch's additive scale:

$$
\begin{aligned}
K_{00}&=U_{\rm e}\mathsf G_{\rm e}^*B_{\rm e},\\
K_{10}&=U_{\rm e}\mathsf F_{\rm e}^*B_{\rm o},\\
K_{01}&=U_{\rm o}\mathsf F_{\rm o}^*B_{\rm e},\\
K_{11}&=-U_{\rm e}\mathcal V_{\rm eo}
\mathsf F_{\rm o}^*B_{\rm e}.
\end{aligned}
\tag{12}
$$

The parity subscripts on $\mathcal V$ indicate target and source. In particular $\mathsf F_{\rm e}^*$ maps odd input to the even normalized form space, and $\mathsf F_{\rm o}^*$ maps even input to the odd one.

All omitted terms obey

$$
\boxed{
\|\mathcal E_K\eta\|
\le C\sqrt{h/s}\,d_\eta
+C\frac{\sqrt h}{s^{3/2}}m_\eta,
\qquad K=K_{00}+K_{10}+K_{01}+K_{11}+\mathcal E_K.
}
\tag{13}
$$

Here is the complete accounting. Put $\beta_0=C\sqrt h\,m_\eta$ and $\beta_1=C\sqrt{h/s}(\sqrt N d_\eta+m_\eta)$. The omitted zero-insertion term costs $\|U_{\rm o}\|\beta_1$. The three omitted one-insertion terms cost, respectively,

$$
\|U_{\rm e}\|\kappa\beta_1,\qquad
\|U_{\rm o}\|\kappa\beta_0,\qquad
\|U_{\rm o}\|\kappa\beta_1.
$$

The remainder of (11) costs
$C s^{-1/2}\kappa^2(\beta_0+\beta_1)/(1-\kappa)$.
Substitute (5), (9), and $\sqrt N\asymp s$. Every additive term is bounded by $C\sqrt h/s^{3/2}$, and every derivative coefficient by $C\sqrt{h/s}$. This proves (13) without truncating fast occupation or changing the normal inverse.

The accepted directional source identity is

$$
G_QB_{\rm e}=\mathcal P-B_{\rm e}A_0+\mathcal R_0,
\qquad
\mathcal P=h\sum_a n_a d_a,\qquad
\|\mathcal R_0\|\le C\sqrt h\,\lambda+Ce^{-cN}.
\tag{14}
$$

The covariant momenta $d_a$ include the original slow potential and Gauss transport. This is the complete source, not the result of setting a separate slow Gauss generator to zero on a fast-valued vector. Therefore, with

$$
L_{\rm d}=B_{\rm e}^*H_{\rm e}^{-1}B_{\rm e},\qquad
0\le L_{\rm d}\le C/s,
\tag{15}
$$

the finite four-term combined operator is

$$
\boxed{
\mathcal J=
B_{\rm e}^*H_{\rm e}^{-1}\mathcal P
+U_{\rm e}\mathsf F_{\rm e}^*B_{\rm o}
+U_{\rm o}\mathsf F_{\rm o}^*B_{\rm e}
-U_{\rm e}\mathcal V_{\rm eo}\mathsf F_{\rm o}^*B_{\rm e}.
}
\tag{16}
$$

Equations (13)--(15) give the actual reduction

$$
\boxed{
S_0=(I+L_{\rm d})A_0-\mathcal J+\mathcal E,\qquad
\|\mathcal E\eta\|
\le C\sqrt{h/s}\,d_\eta
+C\left(h+\frac{\sqrt h}{s^{3/2}}\right)m_\eta.
}
\tag{17}
$$

The centered source contributes $Ch$ because
$\|B_{\rm e}^*H_{\rm e}^{-1}\|\le C\sqrt h/\lambda$.
The square of the other additive error is $h/s^3\asymp h\lambda$, below $h^{5/3}$. The four terms in (16) are thus the only part requiring new structure at this precision. Merely applying their separate norms reproduces the old $h/s^2$ floor.

## Common Hamiltonian inverse

There is another actual reduction at the same error scale. Let $\mathcal H_Q$ be the complementary form of the complete physical Hamiltonian. On the original domain,

$$
\mathcal H_Q=H_C+R^*R.
\tag{18}
$$

The row estimate implies
$0\le H_C^{-1/2}R^*RH_C^{-1/2}\le C/s$.
The resolvent identity, followed by the polar isometry
$CH_C^{-1/2}$, consequently gives

$$
\boxed{
\|[RC^\dagger B-R\mathcal H_Q^{-1}C^*B]\eta\|
\le Cs^{-3/2}\|B\eta\|
\le C\frac{\sqrt h}{s}\,d_\eta
+C\frac{\sqrt h}{s^{3/2}}m_\eta.
}
\tag{19}
$$

The unbounded $C^*B$ in this notation has its form-adjoint meaning, exactly as in (10). Formula (19) is a quantitative consequence of the already accepted Hamiltonian Schur relation, not a new identification of $C$ with a self-adjoint charge.

For any collection of physical supercharges on the same fixed $J,Q$ for which the exact physical Hamiltonian identity applies, $\mathcal H_Q$ is independent of the selected charge. This observation alone does not prove a sixteen-charge cancellation: source and row estimates must be established for those charges on that same $Q$. Replacing $J$ separately for each charge would also replace $Q$ and would not give a common inverse.

## Exact variational interface

The odd response occurring in (16) is

$$
Y=H_{\rm o}^{-1/2}\mathsf F_{\rm o}^*B_{\rm e}
=H_{\rm o}^{-1}F_QB_{\rm e},
\tag{20}
$$

where the second expression denotes the same weak form solution. For every slow coefficient $\eta$, it is the unique minimizer on the original odd form domain of

$$
\|F_Qy-B_{\rm e}\eta\|^2+\|G_Qy\|^2.
\tag{21}
$$

Thus any genuine trial column $Y_0\eta$ in that form domain satisfies the exact estimate

$$
\boxed{
\|H_{\rm o}^{1/2}(Y-Y_0)\eta\|
\le\bigl(\|(F_QY_0-B_{\rm e})\eta\|^2
+\|G_QY_0\eta\|^2\bigr)^{1/2}.
}
\tag{22}
$$

Indeed subtract the variational equation for $Y$ from the form pairing with $Y_0$, and test against $(Y-Y_0)\eta$. Cauchy--Schwarz in the two form components proves (22). No estimate of a second slow derivative is involved.

The natural trial is the original fast-fiber column $E^\dagger B_{\rm e}$, with an interior fast cutoff and its exponentially small correction. It is a bounded coefficient column, in contrast to a momentum-dependent corrected vacuum. To use it quantitatively one must control its actual $R_{\rm der}$ and $G$ defects, including background derivatives of $E^\dagger$ and the cutoff.

There is also an exact algebraic identity explaining the combined source. Let any such odd column $Y_0$ be fixed and define

$$
I_1=J-Y_0,\quad
A_1=A_0-RY_0-Y_0^*B+Y_0^*CY_0,\qquad
B_1=B-CY_0,\quad R_1=R-Y_0^*C.
\tag{23}
$$

On the compact physical core, parity gives

$$
A_1=A_0-B_{\rm o}^*Y_0-Y_0^*B_{\rm o}+Y_0^*G_QY_0.
\tag{24}
$$

Since $C^\dagger CY_0=Y_0$ and $CC^\dagger B=\Pi B$, direct expansion gives

$$
\boxed{
A_1-R_1C^\dagger B_1=S_0-Y_0^*d.
}
\tag{25}
$$

Thus the original cokernel term remains explicitly present after the triangular change. It is not set to zero. Equation (25) alone does not bound $R_1C^\dagger B_1$; the subtraction $R-Y_0^*C$ must be estimated if this identity is used for an actual comparison.

## Filtered canonical-energy theorem

A two-sided low-window estimate suffices to transfer canonical mass control to a new coefficient. It is not necessary to prove that the Schur energy itself is preserved by the spectral projection. The following theorem isolates the precise remaining hypothesis.

Fix the accepted real invariant cutoff $0\le\chi\le1$, with its strict output buffer, and suppose $\chi\eta=\eta$. Set

$$
a=c_a\sqrt h,\quad E_a=1_{[-a,a]}(S),\quad
\Omega=\chi E_a,\quad
\delta=\frac{\sqrt h}{s},\quad
\rho=\frac{\sqrt h}{s^{3/2}}.
\tag{26}
$$

The fixed cutoff satisfies $\|[S,\chi]\|\le C_\chi h$. The accepted intermediate comparison and (4) give

$$
\|S_0\eta\|\le C\sqrt{\mathcal Q},\qquad
\|S\eta\|\le C(\sqrt{\mathcal Q}+\delta\sqrt{\mathcal M}),\qquad
\|\eta\|\le\sqrt{\mathcal M}.
\tag{27}
$$

Here $\mathcal Q=q[u]$ and $\mathcal M=\|u\|^2$ are allowed. Define $V=S_0-S$. The preceding batch's actual comparison of charges, including its bounded metric and diagonal term, implies the full-core graph bound

$$
\|Vf\|\le\frac Cs\|Sf\|+C\delta\|f\|,\qquad
\|V\Omega\|\le C\delta.
\tag{28}
$$

The second estimate uses $S\chi E_a=\chi SE_a+[S,\chi]E_a$ and is a full output norm. It does not follow merely from a two-sided compression.

Suppose that for a bounded operator $L$, one has

$$
\boxed{
\|L\|\le C/s,\qquad
\|\Omega^*[S_0-(I+L)S]\Omega\|\le C\rho.
}
\tag{29}
$$

Then the new compactly supported canonical coefficient $\eta_{\rm new}=\chi E_a\eta$ satisfies

$$
\boxed{
\begin{aligned}
q_{\rm slow}^{\rm phys}[\eta_{\rm new}]
&\le C\left(\mathcal Q+\frac h{s^3}\mathcal M\right),\\
\|\eta-\eta_{\rm new}\|^2
&\le C\left(\frac{\mathcal Q}{h}+\frac{\mathcal M}{s^2}\right).
\end{aligned}
}
\tag{30}
$$

No positivity of $L$, inverse of $\Omega$, or commutation of $L$ with $S,\chi,E_a$ is assumed. Applied to (17), hypothesis (29) follows if the complete joint operator $\mathcal J$ has $\|\Omega^*\mathcal J\Omega\|\le C\rho$, with $L=L_{\rm d}$. The right-window error in (17) and the accepted $W$ both have size $O(\rho)$ there. More general relative canonical contributions from $\mathcal J$ can instead be retained in $L$ if they have the form in (29).

For the proof, put $r=\eta-\Omega\eta$. The exact cutoff identity and (27) give

$$
r=\chi(1-E_a)\eta,\qquad
\|r\|\le\frac C a(\sqrt{\mathcal Q}+\delta\sqrt{\mathcal M}).
\tag{31}
$$

In particular $(1-\chi)E_a\eta=-(1-\chi)(1-E_a)\eta$; the spatial leakage is already controlled by this spectral norm tail.

Only the small operator $V$ must be transferred across that tail. The local operator $A_0-S$ is symmetric. The weak row-column adjoint identity therefore expresses
$\Omega^*Vr-(V\Omega)^*r$, up to sign, as

$$
(B\Omega)^*\bigl(C^\dagger-(C^\dagger)^*\bigr)Br.
$$

The bounded difference in the middle is skew-adjoint. Move it to the low source $B\Omega$ and apply the accepted interior-source reciprocity, obtaining

$$
\|\Omega^*Vr-(V\Omega)^*r\|
\le Ce^{-cs}s^{-1/2}\|Br\|.
\tag{32}
$$

This needs reciprocity only on the already accepted low source, not on an independently localized high-frequency source. Equation (5) gives

$$
\|Br\|\le C\sqrt h\sqrt{\mathcal M}
+C\sqrt{hN/s}\sqrt{\mathcal Q}.
\tag{33}
$$

Indeed use $Br=B\eta-B\Omega\eta$, (27), and $\|B\Omega\|\le C\sqrt h$. Combining (28), (31)--(33) yields

$$
\|\Omega^*Vr\|
\le C\frac\delta a\sqrt{\mathcal Q}
+C\frac{\delta^2}{a}\sqrt{\mathcal M}
+Ce^{-cs}(\sqrt{\mathcal Q}+\sqrt h\sqrt{\mathcal M}).
\tag{34}
$$

Now apply $\Omega^*$ to the known actual vector $S_0\eta$ and split only $V$:

$$
\Omega^*S_0\eta
=SE_a\eta-E_a[S,\chi]\eta
+\Omega^*V\Omega\eta+\Omega^*Vr.
\tag{35}
$$

Under (29), the middle correction is $\Omega^*LS\Omega\eta+O(\rho\sqrt{\mathcal M})$. Its norm is at most

$$
\frac Cs\|S\chi E_a\eta\|
\le\frac Cs\left(\|SE_a\eta\|+C_\chi h\sqrt{\mathcal M}\right).
$$

Thus this term is absorbed on the left, without moving $L$ across any factor. Equations (27), (34), and (35) prove

$$
\|SE_a\eta\|+\|S\chi E_a\eta\|
\le C\left[\sqrt{\mathcal Q}
+\left(\rho+h+\frac{\delta^2}{a}\right)\sqrt{\mathcal M}\right].
\tag{36}
$$

Finally

$$
\delta/a=O(s^{-1}),\qquad
\delta^2/a\asymp\sqrt h/s^2\asymp h,\qquad
\rho^2=h/s^3\asymp h\lambda.
\tag{37}
$$

Equation (30) follows from (31) and (36). All coefficients used in the proof are in the inherited canonical graph domain: spectral calculus gives $E_a\eta\in\operatorname{Dom}S$, and $\chi$ restores the required compact interior support. Equation (5) then controls their actual old odd columns. The displayed pairings extend from the compact physical core by these graph bounds.

At $\mathcal Q=O(h^{5/3}\mathcal M)$, the norm loss in (30) is $o(\mathcal M)$. An accepted positive norm capture for $\eta$ therefore remains positive for $\eta_{\rm new}$. The conclusion concerns its canonical energy. No bound of $\|S_0\chi E_a\eta\|$ by $\|S_0\eta\|$ is used or asserted. Until (29) is proved for the actual complete return, (30) is a conditional result.

## Finite fiber trial

We now prove the compressed hypothesis (29). The first step compares the complete actual responses with two finite fiber columns. These columns are trials in the original variational problem; neither is substituted for the full normal inverse.

Temporarily use the uncut normalized fast section. Its centered even source $B_{\rm e}^{0}$ is a degree-two creation column. The fast charge $E$ preserves total occupation. In particular

$$
Y_0=E^\dagger B_{\rm e}^{0},\qquad
Z_0=(E^\dagger)^2B_{\rm e}^{0}
\tag{38}
$$

have fixed finite occupation; $Y_0$ is a boson--fast-fermion pair column and is fast odd. Before cutoff,

$$
EY_0=B_{\rm e}^{0},\quad EZ_0=Y_0,\qquad
\|Y_0\|\le Cs^{-1/2},\qquad
\|Z_0\|\le C\sqrt h/\lambda.
\tag{39}
$$

The coefficients are fixed sums or uniformly absolutely integrable combinations of words $UT_aV$, with bounded one-particle background matrices. The same statement holds after applying the finite-occupation inverse: the pair inverse is represented by

$$
\mathscr L^{-1}A=\int_0^\infty
e^{-t\Omega_1}A e^{-t\Omega_2}\,dt,\qquad \Omega_j\ge cI.
\tag{40}
$$

A background derivative inserts one additional color matrix. The differentiated integrals remain uniformly integrable. This representation handles frequency coincidences without differentiating eigenvectors.

Reinstate the buffered fast cutoff in (38), and apply the original $Q$ to $Z_0$. The odd column $Y_0$ is already orthogonal to the even section. The extra vacuum component of $Z_0$, the difference between $B_{\rm e}^{0}$ and the true cut source, all cut commutators, and their finitely many derivatives have polynomial factors times the accepted exponential Gaussian tail. They are absorbed in every bound below. From this point $Y_0,Z_0$ denote these adjusted columns. They are equivariant and map the compact physical coefficient core into the original minimal complementary domain. Thus their full contractions retain the combined Gauss law. The fiber pseudoinverse is used only to define these columns.

For the following trial estimates it suffices to keep a coarse summed derivative budget:

$$
\sum_\mu\|\partial_\mu Y_0\|^2\le C\frac{Nd_c}{s},\qquad
\sum_\mu\|\partial_\mu Z_0\|^2
\le C\frac{hNd_c}{\lambda^2}.
\tag{41}
$$

Indeed $B_{\rm e}^{0}/h$ has norm $O(\sqrt{Nd_c})$. Differentiating its coefficient or its finite moving basis costs at most another $O(\sqrt{Nd_c})$ in the summed norm. Consequently
$\sum_\mu\|\partial_\mu B_{\rm e}^{0}\|^2
\le Ch^2(Nd_c)^2\le ChNd_c$.
On a fixed enlarged occupation window,
$\sum_\mu\|\partial_\mu E\|^2\le C\lambda Nd_c$.
The fiber Moore--Penrose derivative consists of
$-E^\dagger(\partial E)E^\dagger$ and the two kernel terms
$(E^\dagger)^2(\partial E)P_0$ and
$P_0(\partial E)(E^\dagger)^2$.
Together with the gap these give (41). All these operations stay in a fixed enlarged occupation window. This argument uses $hNd_c=O_K(1)$ and does not assert a dimension-free Hessian bound.

Let $\mathcal K_{\rm an}$ be the accepted weighted slow kinetic form, with weights $\ell,k,N$. Its canonical estimate is
$\mathcal K_{\rm an}[\eta]\le C(Nd_\eta^2+m_\eta^2)$.
Product differentiation and (41) imply

$$
\begin{aligned}
\mathcal K_{\rm an}[Y_0\eta]
&\le C(N/s)d_\eta^2+C s^{-1}m_\eta^2,\\
\mathcal K_{\rm an}[Z_0\eta]
&\le C(hN/\lambda^2)d_\eta^2
+C(h/\lambda^2)m_\eta^2.
\end{aligned}
\tag{42}
$$

For example the new derivative term in the first line is at most
$Ch^2N(Nd_c/s)m_\eta^2=O(\lambda)m_\eta^2$, below $Cs^{-1}m_\eta^2$. The analogous term for $Z_0$ is bounded and is below $Ch/\lambda^2$.

The accepted moving finite-window estimate is applicable to these finite-occupation columns, including their slow-spin coefficients:
$\|R_{\rm der}w\|^2\le C(h/s)(\mathcal K_{\rm an}[w]+hkN^2\|w\|^2)$.
It retains the integrability relation among derivatives. Inserting (42) gives

$$
\begin{aligned}
\|R_{\rm der}Y_0\eta\|
&\le C\sqrt h\,d_\eta+C(\sqrt h/s)m_\eta,\\
\|R_{\rm der}Z_0\eta\|
&\le Cs^{-1/2}d_\eta+C\sqrt\lambda\,m_\eta.
\end{aligned}
\tag{43}
$$

The other trial graph bounds are

$$
\begin{aligned}
\|G_QY_0\eta\|&\le Cs^{-1/2}d_\eta+C\sqrt{h/s}\,m_\eta,\\
\|G_QZ_0\eta\|&\le C(\sqrt h/\lambda)d_\eta+Cs^{-1}m_\eta.
\end{aligned}
\tag{44}
$$

To verify the ordering in this estimate, use the accepted fixed-band bound
$\|\{S,E\}A_M\|\le Ch\sqrt\lambda\sqrt{Nd_c}$.
The nonkernel part of $\{S,E^\dagger\}B_{\rm e}^{0}$ is
$E^\dagger\{S,E\}Y_0$; the possible kernel row is bounded by the Gaussian derivative row. Both are $O(\sqrt{h/s})$. Order $SB_{\rm e}^{0}+B_{\rm e}^{0}S$ using the actual identity (14), including its $ZB_{\rm e}^{0}$ and $W$ terms. Its directional contribution obeys
$\|E^\dagger\mathcal P\eta\|
\le Ch\lambda^{-1/2}(\sqrt N d_\eta+m_\eta)$.
The remaining bounded terms before $E^\dagger$ have norm $O(h)$. The tube estimate $\|Z\|\le C\sqrt h$ also gives
$\|ZY_0\|\le C\sqrt{h/s}$.
This proves the first line of (44). For the second use
$[S,(E^\dagger)^2]=\{S,E^\dagger\}E^\dagger-E^\dagger\{S,E^\dagger\}$
with the same finite-band and kernel-row bounds. No slow Clifford generator has been commuted through an actual normal inverse.

## Actual Hodge comparison

Keep $Y$ from (20) and put $Z_1=H_{\rm e}^{-1}B_{\rm e}$, $e=Y-Y_0$, and $f=Z_1-Z_0$. On the right-window column $\Omega$ in (26), the trial defects satisfy

$$
\begin{array}{c|c}
\text{defect} & \text{norm after }\Omega\\ \hline
r_Y=F_QY_0-B_{\rm e} & C\sqrt h/s\\
d_Y=G_QY_0 & C\sqrt{h/s}\\
r_Z=F_QZ_0-Y_0 & C\sqrt\lambda\\
d_Z=G_QZ_0 & C/s.
\end{array}
\tag{45}
$$

The bounded cutoff commutator is included, since $\|S\Omega\|\le Ca$. The variational identity (22) therefore proves

$$
\|H_{\rm o}^{1/2}e\Omega\|\le C\sqrt{h/s},\qquad
\|e\Omega\|\le C/s.
\tag{46}
$$

For the second trial the weak residual is, up to its exponential cut error,

$$
\mathfrak h_{\rm e}(v,Z_0\eta)-\langle v,B_{\rm e}\eta\rangle
=\langle F_Qv,r_Z\eta\rangle
+\langle v,R_{\rm der}Y_0\eta\rangle
+\langle G_Qv,d_Z\eta\rangle.
\tag{47}
$$

This follows by $F_QZ_0=Y_0+r_Z$ and $F_QY_0=B_{\rm e}+r_Y$. The differential integration by parts is on the inherited core; the missing-momentum coefficients are independent of the perpendicular variables they differentiate. The gap and (43), (45) give

$$
\|H_{\rm e}^{1/2}f\Omega\|\le C/s,\qquad
\|G_QZ_1\Omega\|\le C/s.
\tag{48}
$$

These are graph estimates for the complete actual $H_{\rm e},H_{\rm o}$, without restricting their output occupations.

In weak form the four terms (16) are exactly

$$
\mathcal J=Z_1^*\mathcal P+(F_QZ_1)^*B_{\rm o}
+B_{\rm o}^*Y-Z_1^*V_{\rm eo}Y,
\tag{49}
$$

where $V_{\rm eo}$ is the unnormalized off-diagonal form; its pairing is
$\langle F_Qv,G_Qw\rangle+\langle G_Qv,F_Qw\rangle$.
Replace $Z_1,Y$ by $Z_0,Y_0$ and call the result $\mathcal J_0$.
The replacement error is the sum

$$
f^*(\mathcal P-V_{\rm eo}Y_0)
+(F_Qf)^*B_{\rm o}+B_{\rm o}^*e
-Z_0^*V_{\rm eo}e-f^*V_{\rm eo}e.
\tag{50}
$$

Each term is $O(\rho)$ after multiplication by $\Omega^*$ and $\Omega$. To check the potentially large ones, (14) gives
$\mathcal P-V_{\rm eo}Y_0
=B_{\rm e}A_0-\mathcal R_0-G_Qr_Y-F_Qd_Y$.
Its pairing with $f$ is controlled by (48), the gap, and (45), with costs
$s^{-1}s^{-1/2}a$ and $s^{-1}\sqrt{h/s}$, both $O(\rho)$.
The next two terms use (5), (46), (48) and also cost $O(\rho)$.
For the fourth term, write
$Z_0^*V_{\rm eo}e=(G_QZ_0)^*F_Qe+(F_QZ_0)^*G_Qe$.
The first summand costs $s^{-1}\sqrt{h/s}$.
In the second use $F_QZ_0=Y_0+r_Z$ and move $G_Q$ in the weak pairing:
$Y_0^*G_Qe=(G_QY_0)^*e$.
Its cost is $\sqrt{h/s}\,s^{-1}$; the $r_Z$ part is only
$\sqrt\lambda\sqrt{h/s}=h$.
Finally (7) bounds the last term of (50) by
$Cs^{-1/2}s^{-1}\sqrt{h/s}=O(h)$.
Thus

$$
\|\Omega^*(\mathcal J-\mathcal J_0)\Omega\|\le C\rho.
\tag{51}
$$

This bilinear step is essential. A separate norm bound on the unreturned term $G_Qe$ would not give the stated precision.

Define $L_0=Y_0^*Y_0$. Before its exponential cut adjustment,
$L_0=B_{\rm e}^*Z_0$. Direct ordering gives

$$
\begin{aligned}
\mathcal J_0={}&L_0A_0+Y_0^*B_{\rm o}+B_{\rm o}^*Y_0-Y_0^*G_QY_0\\
&-Z_0^*\mathcal R_0+r_Z^*B_{\rm o}-d_Z^*r_Y-r_Z^*d_Y.
\end{aligned}
\tag{52}
$$

The second line is $O(h)$ after compression by (45). Further,
$\|\Omega^*(L_{\rm d}-L_0)A_0\Omega\|\le C\rho$.
For the latter assertion split $A_0\Omega=\Omega S+O(h)$ using the cutoff commutator and the accepted $W$ bound. The first term uses (48) and
$\|B_{\rm e}^*H_{\rm e}^{-1/2}\|\le Cs^{-1/2}$,
so its cost is $Cs^{-1/2}s^{-1}a=C\rho$.
For the $O(h)$ term use the global bounds $\|L_{\rm d}\|+\|L_0\|\le C/s$.
Equations (17), (24), and (51)--(52) now prove

$$
\boxed{
\|\Omega^*(S_0-A_1)\Omega\|\le C\rho,\qquad
A_1=(J-Y_0)^*D(J-Y_0).
}
\tag{53}
$$

The local corrected column is used only after its comparison to the true normal responses. Formula (53) retains every odd and mixed term of the original charge.

## Variable color contraction

The remaining estimate is local, but its principal Clifford coefficient is generally anisotropic. We retain that coefficient explicitly. Let $\mathsf T x=\sum_a x_aT_a$ on the rectangular one-particle color space. The accepted trace identity and the fixed peeled-rank bound give

$$
\mathsf T^*\mathsf T\asymp\operatorname{diag}(w_a),\qquad
w_a=\ell,k,N,\qquad \|\mathsf T\|^2\le CN.
\tag{54}
$$

Both color contraction maps have completely bounded norm at most $CN$:

$$
\mathscr C(A)=\sum_aT_aAT_a,\qquad
\mathscr P(A)=\sum_a\operatorname{Tr}(T_aA)T_a.
\tag{55}
$$

For $\mathscr C$ this is the Casimir identity. For $\mathscr P$, realize the rectangular space as
$\mathbb C^k\otimes(\mathbb C^\ell)^*$.
Its small-block part is a traceless partial trace over the large factor, its large-block part is a traceless partial trace over the small factor, and its center part is a multiple of the full trace. Their amplified norms are bounded by $C\ell,Ck,CN$, respectively. This proves (55) also for coefficients acting on the slow spin space. We also use the accepted bound
$\|\sum_a\theta_a\otimes T_a\|\le C\sqrt N$.

Consider coefficients which are fixed sums or uniformly integrable families of

$$
g_{ab}(b)=\operatorname{Tr}(T_aU(b)T_bV(b)),\qquad
g^*g\le CN\operatorname{diag}(w_b).
\tag{56}
$$

The inequality follows by factoring $g=\mathsf T^*\mathcal R\mathsf T$, where $\mathcal R(A)=UAV$ has bounded Hilbert--Schmidt operator norm. A derivative of $U,V$ is a sum or integral of bounded words with one extra $T_\mu$. The finite spatial and spin multiplicities change only the fixed constant.

The variable-coefficient derivative terms must be bounded as well as the principal symbol. Let $p_b=-ih\partial_b$ and consider first real $g$. In the square of the symmetrized operator
$\sum_{a,b}\theta_ag_{ab}p_b$, the Clifford Lie coefficient is formed from

$$
\mathsf B_\nu=\sum_{a,b,\mu}
\theta_a\theta_b g_{a\mu}\partial_\mu g_{b\nu}
\quad\text{and its antisymmetrization}.
$$

The following deliberately coarse budgets suffice:

$$
\| (\mathsf B_\nu)_\nu\|\le CN^3,\qquad
\left\|\sum_{a,b}\theta_a\partial_b g_{ab}\right\|
\le CN^{3/2}d_c\le CN^{5/2}.
\tag{57}
$$

Here the first norm is the row or column operator norm appropriate to its derivative pairing; both obey the bound. For detail, contraction over the derivative color $\mu$ in the product of two traces in (56) is exactly $\mathscr P$ from (55). The two remaining Clifford-color sums then cost at most
$\|\sum\theta_aT_a\|\,\|\mathscr P(\sum\theta_aT_a)\|\le CN^2$.
Changing Clifford order only adds a Casimir contraction of that same order. The final trace/color-dual vector costs at most $C\sqrt{Nd_c}\le CN$, proving the first estimate. This last bound follows from the amplified trace dual of (54), so it holds on an arbitrary slow spin vector. For the divergence, the repeated color $b$ collapses by one Casimir channel; the remaining Clifford-color sum and one-particle trace give $CN^{3/2}d_c$.

For clarity, write $X_a=\tfrac12\sum_b\{g_{ab},p_b\}$. The kinetic Dirac square consists of $\tfrac12\sum_aX_a^2$ plus the Clifford contraction of $[X_a,X_c]$. Its second-order scalar form is bounded by $CN\mathcal K_{\rm an}$. The first-order commutator form, using (57), is bounded by
$ChN^3\mathcal K_{\rm an}^{1/2}m$.
Its divergence remains inside the symmetric first-order pairing, so no independent second derivative estimate is needed. The symmetrization term has norm at most $ChN^{5/2}$. Young's inequality therefore proves

$$
\left\|\sum_{a,b}\theta_ag_{ab}p_b\eta\right\|^2
\le CN\mathcal K_{\rm an}[\eta]+Ch^2N^5m_\eta^2.
\tag{58}
$$

Apply this argument separately to the real and imaginary parts when $g$ is complex. The same color budgets apply to the conjugate words. In particular we have not treated a complex Gram matrix as a real Clifford metric.

For the potential part of $d_b$, the coefficients form a scalar covector at each point. Its Clifford norm is bounded by a fixed multiple of its Euclidean norm, and (56) reduces it to the accepted weighted physical potential estimate. Combining this with (58),
$\mathcal K_{\rm an}[\eta]\le C(Nd_\eta^2+m_\eta^2)$,
and $hN^2\asymp1$, gives

$$
\boxed{
D_g=\sum_{a,b}\theta_ag_{ab}d_b,\qquad
\|D_g\eta\|\le CNd_\eta+C\sqrt N\,m_\eta,\qquad
\|(h/s)D_g\eta\|\le C(hN/s)d_\eta+Chm_\eta.
}
\tag{59}
$$

Thus the additive term in the weighted canonical estimate is retained; after its actual coefficient $h/s$ it costs only $O(h)$. No estimate of the unweighted bulk kinetic energy by a small selected charge has been used.

## Local Clifford metric

In a fixed graded tensor trivialization,
$B_{\rm e}^{0}=h\sum_a\theta_an_a$, with $n_a$ fast even and slow-spin scalar. The fiber inverse $E^\dagger$ is fast odd and anticommutes with every $\theta_a$. Therefore, before the controlled cut correction,

$$
[\theta_b,Y_0]=-hE^\dagger n_b,\qquad
\boxed{
Y_0^*\theta_bY_0-L_0\theta_b
=-\frac hs\sum_a\theta_ag_{ab},\qquad
g_{ab}=\lambda\langle n_a,(E^\dagger)^2n_b\rangle.
}
\tag{60}
$$

This is the actual anisotropic Clifford coefficient. It is generally nonzero and is not inferred from $L_0=Y_0^*Y_0$ alone. The inner product in (60) is in the fast fiber. Its one-particle normal ordering and the heat representation (40) express $g$ as the trace-word family (56). Consequently its contraction with the complete $d_b$ is controlled by (59), including the selected Gauss/potential transport.

More explicitly the finite odd column has the ordered form

$$
Y_0=\frac h{\sqrt\lambda}\sum_a\theta_a
\mathsf{BF}(L_a)J,\qquad L_a=\int UT_aV,
\tag{61}
$$

with harmless signs fixed by the graded order. Here $\mathsf{BF}$ creates one boson and one fast fermion; the finite sum and heat-word integral include all original curvature, density, and vacuum-transport coefficients. The actual missing momentum has a boson--fast-fermion pair coefficient times its physical perpendicular momentum. Its contraction with (61) gives
$B_{\rm o}^*Y_0$ and its adjoint principal terms of the form $(h/s)D_g$, because
$\sqrt{h/s}\,h/\sqrt\lambda=h/s$.
Their coefficient derivatives carry $h^2/s$. Adjunction adds the divergence in (57). The resulting bound for each of these two terms is the right side of (59), plus $Chm_\eta$.

For $Y_0^*G_QY_0$, first retain the original moving-frame vacuum diagonal $A_0=S+W$. Formula (60) gives its complete principal difference from $L_0A_0$. The remaining ordered coefficients arise from the derivative of the pair matrix in (61), the fast number-preserving part of $Z/h$, and the phase/connection contractions. Each has at most three Clifford-color insertions. Their norm is bounded by

$$
\frac{h^2}{s}\,CN^{3/2}d_c\le Ch.
\tag{62}
$$

Indeed each one-particle Clifford-color sum costs $C\sqrt N$, and the final fast trace costs $Cd_c$. The pair-raising and pair-lowering parts have no degree-two-to-degree-two matrix element. Scalar phase traces are either in the retained $A_0$ or are contracted through $\mathscr P$ in (55); they obey the same bound (62). Thus the phase and density contributions are combined rather than suppressed. All momentum-potential cross terms are retained in $d_b$ in (59), and no separate slow Gauss law is imposed on the fast-valued trial.

It follows, using (24), that the local corrected charge has the genuine positive-metric comparison

$$
\boxed{
\|[A_1-(I+L_0)A_0]\eta\|
\le C(hN/s)d_\eta+Chm_\eta,\qquad
L_0=Y_0^*Y_0\ge0,\quad \|L_0\|\le C/s.
}
\tag{63}
$$

The same metric is the norm metric of the corrected column,
$(J-Y_0)^*(J-Y_0)=I+L_0$.
No scalarity or commutation property of $L_0$ is asserted. The anisotropic correction was estimated by (60) and (59), not discarded.

## Improved coefficient

Combining the actual double-window comparison (53), the local estimate (63), and the accepted $W$ bound proves

$$
\boxed{
\|\Omega^*[S_0-(I+L_0)S]\Omega\|\le C\rho,\qquad
\rho=\sqrt h/s^{3/2}.
}
\tag{64}
$$

In fact $(hN/s)\|S\Omega\|+h=O(h)$ on this window and $h=O(\rho)$. Thus (64) establishes the previously conditional hypothesis (29) for the actual complete operator.

The filtered theorem now yields the new conclusion. For the fixed true gap, bounded slow background, force-width buffer, and peeled rank $k\le K$ of the accepted construction, define

$$
\boxed{
\eta_{\rm new}
=\chi\,1_{[-c_a\sqrt h,c_a\sqrt h]}(S)\,J_R^*u.
}
\tag{65}
$$

It is a physical canonical coefficient with compact support inside the allowed buffer, and

$$
\boxed{
\begin{aligned}
q_{\rm slow}^{\rm phys}[\eta_{\rm new}]
&\le C\left(q[u]+\frac h{s^3}\|u\|^2\right),\\
\|J_R^*u-\eta_{\rm new}\|^2
&\le C\left(q[u]/h+s^{-2}\|u\|^2\right).
\end{aligned}
}
\tag{66}
$$

The error $h/s^3\asymp h\lambda\asymp h^{7/4}$ is below the target $h^{5/3}$ scale. If $q[u]\le C_0h^{5/3}\|u\|^2$ and the accepted capture estimate supplies
$\|J_R^*u\|^2\ge c_0\|u\|^2$,
then (66) gives $\|\eta_{\rm new}\|\ge(\sqrt{c_0}-o(1))\|u\|$. Thus the new coefficient is nonzero and retains a fixed norm fraction for sufficiently large $N$.

The theorem concerns precisely $\eta_{\rm new}$. The unfiltered coefficient $J_R^*u$ still has only the preceding $h/s^2$ canonical estimate. No positive observed mass, child spectral atom, or conclusion about the original positive point spectrum follows solely from (66). Those require the other parts of the research problem. The new mass-order coefficient result is stated with its complete derivation and remains subject to subsequent independent review.

## Source record

The unit ENTRY was read completely for this batch. The accepted inputs are the actual capture and weighted canonical estimates, the original Gaussian and physical domain construction, the fifty-second-batch centered source bounds and buffered reciprocity, and the fifty-third-batch complete parity form and intermediate canonical comparison. Their unchanged proofs were not independently re-audited.

Two existing helpers supplied complementary new calculations in `/tmp/bfss-batch54-combined-transport.md` and `/tmp/bfss-batch54-combined-odd.md`; both were read in full before synthesis. The first supplied the trial, Hodge and finite color calculations. The second supplied the low-source reciprocity argument for the filtered theorem. Its additional observation that mixed reciprocity gives a Hermitian sum, rather than a cancellation, motivated retaining the full four-term combination. A finite matrix model considered during that exploration did not realize the actual color Gram or missing-momentum coefficients and was not used as an input to the result.

No external literature, numerical research computation, forum exchange, other research unit, partner-local or partner-linked derivation, or excluded batch-30 material was used. No additional helper was spawned. Only this new note was edited by this task; no old note, STATUS, commit, or forum entry was changed. All actual inverses and all range equations retain the original minimal physical realization throughout.

## Fifty-fifth-batch continuation

The fifty-fifth-batch [mass-frame assembly](core-gap-mass-frame.md) applies this filtered theorem to the actual continuous force-width frame, keeps a universal leading energy constant, and proves strict total canonical mass-window capture and a slowly shrinking-frequency range. Useful original observation and point-spectrum retention remain separate.
