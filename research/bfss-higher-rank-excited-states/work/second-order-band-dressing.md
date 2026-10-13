# Second-order band dressing

Date: 2026-10-14. Status: a second-order energy-filtered dynamical reduction of the actual fixed-occupation regular BFSS tube. The effective operator contains an exact, bounded, noncommutative virtual-complement correction. Its reconstruction has an actual operator-domain defect $O(h^3)$, hence propagation error $O(h^2)$ on fixed semiclassical times. The second-order compression coefficient is also derived below. The subsequent [local virtual coefficient](local-virtual-band-coefficient.md) supplies its previously missing local-symbol comparison on fixed interior cutoffs. Neither note identifies a particular long-pair transition coefficient. The research [entry](../ENTRY.md) was reread in full.

## Result

Use the actual tube, exact finite-band isometry, and form restrictions of [the first dressing theorem](regular-band-dressed-dynamics.md):

$$
H=H_h\ge0,\qquad I=J_{h,M},\qquad P=II^*,\qquad Q=1-P,
\qquad H_0=A\oplus D.
\tag{1}
$$

Here $M$ and the regular tube are fixed. The retained and complementary operators are the actual Dirichlet form restrictions, with

$$
A\ge0,\qquad D\ge d>0.
\tag{2}
$$

Write $C:\mathcal V_A\to\mathcal V_D^*$ for the actual mixed form, where $\mathcal V_A=D((A+1)^{1/2})$ and $\mathcal V_D=D(D^{1/2})$. The established bound is

$$
\|D^{-1/2}C f\|\le Ch\|(A+1)^{1/2}f\|.
\tag{3}
$$

All products involving $C$ below are interpreted in this form pairing unless a bounded Hilbert-space extension is explicitly proved. In particular, the full unfiltered mixed differential operator is not assumed bounded.

Choose fixed margins $0<\Lambda_0<\Lambda_1<\Lambda_2<d$. Let $\phi,\chi,\rho\in C_c^\infty(\mathbb R)$ be real cutoffs, with $0\le\chi\le1$, such that $\phi$ is supported below $\Lambda_0$, $\chi=1$ on a neighborhood of $[0,\Lambda_0]$ and is supported below $\Lambda_1$, while $\rho=1$ on $[0,\Lambda_1]$ and is supported below $\Lambda_2$. The cutoffs $\chi$ and $\rho$ also equal one on a fixed small negative interval. This accommodates the $O(h^2)$ lower-bound shift of the effective operator.

Define $X$ by the energy-filtered Sylvester equation

$$
DX-XA=C\rho(A).
\tag{4}
$$

It has a unique solution in the bounded weighted class with right spectral support below $\Lambda_2$, and $\|D^{1/2}X\|\le Ch$. Put

$$
\begin{aligned}
G&=X^*X,\qquad N=(1+G)^{-1/2},\qquad
W=\binom{1}{-X}N,\\
K&=-\frac12\left[(C\rho(A))^*X+X^*C\rho(A)\right],\\
A_{\rm eff}&=A+K.
\end{aligned}
\tag{5}
$$

Under the orthogonal identification $f\oplus v\mapsto If+v$, $W$ maps the retained Hilbert space into the actual tube. It is an exact isometry. The correction $K$ is a bounded self-adjoint operator of size $O(h^2)$, so $A_{\rm eff}$ is self-adjoint on $D(A)$.

The actual reconstruction is

$$
\mathcal J=\chi(H)W\phi(A_{\rm eff}).
\tag{6}
$$

It maps into $D(H)$ and satisfies

$$
\boxed{
\|H\mathcal J-\mathcal JA_{\rm eff}\|\le Ch^3,
\qquad
\|e^{-i\tau H/h}\mathcal J-
\mathcal J e^{-i\tau A_{\rm eff}/h}\|
\le Ch^2|\tau|.
}
\tag{7}
$$

The endpoint information is

$$
\boxed{
W=\binom{1-G/2}{-X}+O(h^3),\qquad
\mathcal J=W\phi(A_{\rm eff})+O(h^2),\qquad
\mathcal J^*\mathcal J=\phi(A_{\rm eff})^2+O(h^4).
}
\tag{8}
$$

The $O(h)$ complementary component $-X$ must remain in the initial and final references. Replacing the dressed initial state by $I\phi(A_{\rm eff})f$ only has an $O(h)$ full-state comparison from these estimates.

The complete second-order compressed Taylor operator $B_2$, derived below, satisfies $A-B_2=O(h^3)$ on fixed filtered semiclassical graphs. Thus

$$
B_{\rm eff}=B_2+K,\qquad
\mathcal J_2=\chi(H)W\phi(B_{\rm eff})
\tag{9}
$$

obey the same genuine-domain conclusions:

$$
\boxed{
\|H\mathcal J_2-\mathcal J_2B_{\rm eff}\|\le Ch^3,
\qquad
\|e^{-i\tau H/h}\mathcal J_2-
\mathcal J_2e^{-i\tau B_{\rm eff}/h}\|
\le Ch^2|\tau|.
}
\tag{10}
$$

This is a dynamical effective Hamiltonian, not a stationary Feshbach expression with its spectral parameter replaced by a chosen energy. The exact $h$-dependent $K$ retains the slow momentum and the noncommutation between retained and complementary dynamics.

## Sylvester equation

Let $E_2=\mathbf1_{[0,\Lambda_2]}(A)$ and
$F=D^{-1/2}C\rho(A)$. Equation (3) gives $\|F\|\le Ch$, and $F=FE_2$. The norm-convergent series

$$
D^{1/2}X=\sum_{n=0}^{\infty}D^{-n}FA^n
\tag{11}
$$

has ratio bounded by $\Lambda_2/d<1$. Every $A^n$ in this expression acts only on $E_2$, where it is bounded. It yields

$$
X=XE_2,\qquad
\|D^{1/2}X\|\le\frac{Ch}{1-\Lambda_2/d}.
\tag{12}
$$

The series solves (4) in $\mathcal V_D^*$, without asserting $Xf\in D(D)$. The same contraction proves uniqueness in the stated weighted, right-supported class.

The boundedness of $K$ follows directly from (3), (12), and the retained cutoff on $C\rho$. Equivalently, the Sylvester equation gives the useful bounded identity

$$
\boxed{K=-X^*DX+\frac12(AG+GA).}
\tag{13}
$$

The expression $X^*DX$ means $(D^{1/2}X)^*D^{1/2}X$. Both $AG$ and $GA$ are bounded because $G=E_2GE_2$. All terms have norm $O(h^2)$. In particular, Kato–Rellich for a bounded perturbation gives $D(A_{\rm eff})=D(A)$; no choice of an unproved Schur-complement operator domain is involved.

For comparison, if $A$ and $D$ admit energy eigenvectors with values $a_m$ and $d_\ell$, the matrix elements in the region where $\rho=1$ read

$$
K_{mn}=-\frac12\sum_\ell
\overline{C_{\ell m}}C_{\ell n}
\left[\frac1{d_\ell-a_m}+\frac1{d_\ell-a_n}\right].
\tag{14}
$$

This illustrates the two retained energies in the self-adjoint correction. Only when the retained energy is a common scalar does it reduce to the familiar $-C^*(D-a)^{-1}C$. Formula (11), rather than an eigenvector decomposition, defines the construction for the actual operators.

## Filtered defect

The common form domain and comparison already established for the actual tube are

$$
\mathcal V_H=\mathcal V_A\oplus\mathcal V_D,
\qquad
(1-Ch)(H_0+1)\le H+1\le(1+Ch)(H_0+1).
\tag{15}
$$

The weighted smooth functional calculus needed below is

$$
\|(H_0+1)^{1/2}[f(H)-f(H_0)]\|\le C_fh.
\tag{16}
$$

It follows from the form resolvent identity: writing the form difference as $(H_0+1)^{1/2}S(H_0+1)^{1/2}$ with $\|S\|=O(h)$, the weighted resolvent difference is a product of two uniformly weighted resolvents and $S$. Each resolvent costs at most a fixed power of $|\operatorname{Im}z|^{-1}$ on the compact support of an almost-analytic extension. Integration proves (16). This is also the [weighted comparison used for the tube collar](regular-tube-interior-propagation.md#form-graph-refinement).

Since $\rho=1$ on the retained spectral support of $\chi(H_0)$, (16) implies

$$
\|(A+1)^{1/2}(1-\rho(A))I^*\chi(H)\|\le Ch.
\tag{17}
$$

Since $K=O(h^2)$ is bounded, its analogous weighted comparison on the retained space gives

$$
\|(A+1)^{1/2}[\phi(A_{\rm eff})-\phi(A)]\|\le Ch^2.
\tag{18}
$$

Also $N-1=O(h^2)$ with right and left support in $E_2$. Consequently

$$
\|(A+1)^{1/2}(1-\rho(A))N\phi(A_{\rm eff})\|\le Ch^2.
\tag{19}
$$

The existing complementary leakage estimate remains available:

$$
\|D^{1/2}Q\chi(H)\|+
\|\chi(H)QD^{1/2}\|\le Ch.
\tag{20}
$$

The second operator denotes the bounded adjoint extension. Its proof uses the actual low-energy spectral equation and the strict complementary gap, as in [the first dressing theorem](regular-band-dressed-dynamics.md#weighted-leakage).

### Algebra

Compute the intertwining difference first as a map into the form dual. Exact multiplication gives

$$
HW-WA_{\rm eff}
=\binom{
-C^*XN+[A,N]-NK
}{
C(1-\rho(A))N-X[A,N]+XNK
}.
\tag{21}
$$

The upper component simplifies because

$$
[A,G]=X^*C\rho(A)-(C\rho(A))^*X.
\tag{22}
$$

Expanding $N=1-G/2+O(h^4)$ in the bounded low-energy range of $G$ gives

$$
-C^*XN+[A,N]-NK
=-(1-\rho(A))C^*XN+R_A,
\qquad \|R_A\|\le Ch^4.
\tag{23}
$$

Only $R_A$ is asserted bounded before filtering. The displayed $C^*X$ term still belongs to $\mathcal V_A^*$, with norm $O(h^2)$. Pairing it against the left filter and using (17) gains a further $h$, so its filtered Hilbert-space norm is $O(h^3)$.

For the lower component, (19) and (3) make the first term $O(h^3)$ in $\mathcal V_D^*$. The commutator $[A,N]$ is bounded $O(h^2)$ by the low-energy support of $G$, so the other terms have the same or smaller weighted size. Equation (20) makes their left-filtered contribution $O(h^4)$. Thus (21)–(23) prove the first bound in (7).

### Domain

The filter in (6) settles the domain issue before Duhamel is used. Both $H\mathcal J$ and $\mathcal JA_{\rm eff}$ are individually bounded, since $H\chi(H)$ and $A_{\rm eff}\phi(A_{\rm eff})$ are bounded. Moreover $\mathcal J$ maps into $D(H)$. The preceding form calculation therefore identifies a genuine bounded difference of these two operators.

Differentiating on $D(A_{\rm eff})$ and extending by density gives

$$
e^{-i\tau H/h}\mathcal J-
\mathcal Je^{-i\tau A_{\rm eff}/h}
=-\frac ih\int_0^\tau
e^{-i(\tau-s)H/h}
(H\mathcal J-\mathcal JA_{\rm eff})
e^{-isA_{\rm eff}/h}\,ds.
\tag{24}
$$

Unitarity proves (7), including negative times. The proof never applies the unfiltered $H$ to $Wf$ as a Hilbert-space vector without establishing its domain.

### Endpoint

For completeness, the stronger endpoint estimate in (8) also follows from the form algebra. Before the left filter, $(HW-WA_{\rm eff})\phi(A_{\rm eff})$ has size $O(h^2)$ in the full form dual, by (19) and (23). Choose $\chi=1$ on $[0,\Lambda_0+\epsilon]$ for a fixed $\epsilon>0$. The output of $1-\chi(H)$ lies above $\Lambda_0+\epsilon$, while the retained source has energy below $\Lambda_0$.

Applying the same convergent Sylvester argument across this separated pair of spectral supports gives

$$
\|(H+1)^{1/2}(1-\chi(H))W\phi(A_{\rm eff})\|\le Ch^2.
\tag{25}
$$

Explicitly, if $Z=(1-\chi(H))W\phi(A_{\rm eff})$ and $T=(H+1)^{1/2}Z$, its weak equation has the form
$T=F+(H+1)^{-1}T(A_{\rm eff}+1)$, with $\|F\|=O(h^2)$ and contraction ratio at most $(\Lambda_0+1)/(\Lambda_0+\epsilon+1)$. The same estimate holds with the separated sharp high-energy projection. Since $W^*W=1$ and $0\le\chi\le1$, the squared norm of that leakage bounds $\phi(A_{\rm eff})^2-\mathcal J^*\mathcal J$ by $O(h^4)$. This proves the last two statements in (8).

## Compressed coefficient

The exact metric and density in [the tubular form](regular-occupation-chart-gluing.md#exact-tubular-form) permit one more Taylor order at fixed $M$. Let $P_0$ be the uncut finite-occupation projection, $i:\mathcal E_M\hookrightarrow\mathcal F$ its inclusion, and define

$$
\mathscr P f=i\,h\nabla^Mf,
\qquad
\mathscr R f=(1-P_0)\nabla^{\mathcal F}(if).
\tag{26}
$$

The second expression is a zeroth-order bundle map because its derivative on $f$ is annihilated by $1-P_0$. Both expressions carry a tangent index. Let $S=S_t$ be the shape operator, let $\mathrm{II}$ be the second fundamental form, and let $\mathcal H_{\rm mean}=\operatorname{tr}\mathrm{II}$. Put

$$
V_{\rm geom}=\frac18|\mathcal H_{\rm mean}|^2
-\frac14|\mathrm{II}|^2.
\tag{27}
$$

Using the existing complete covariant forms $q_{{\rm BO},h}$ and $k_h$ from [the subprincipal calculation](regular-band-subprincipal.md#coefficient), define

$$
\begin{aligned}
k_{2,h}[f,g]={}&
\frac32\langle\mathscr P f,S^2\mathscr P g\rangle
+\langle\mathscr P f,S\mathscr R g\rangle
+\langle\mathscr R f,S\mathscr P g\rangle\\
&+\frac12\langle\mathscr R f,\mathscr R g\rangle
+\langle if,(V_4(t)+V_{\rm geom})ig\rangle.
\end{aligned}
\tag{28}
$$

Tangent indices and the oscillator fiber are contracted in these pairings. The composition $S^2$ is formed before compression. The form includes the metric-square coefficient, the shape/connection cross term, Born–Huang contribution, quartic potential, and vertical density curvature. Berry connection squares, the connection insertions already present in $k_h$, and the constrained gauge kinetic contribution remain inside the earlier covariant expressions; they must not be added a second time.

Let $B_2$ be the self-adjoint operator of

$$
q_{{\rm BO},h}+hk_h+h^2k_{2,h}.
\tag{29}
$$

This is a covariant second-order Taylor realization. A strictly truncated local-frame symbol requires expanding its covariant derivatives with the chosen measure and symmetric differential ordering.

### Metric and density

The metric expansion is

$$
(1-hS_t)^{-2}=1+2hS_t+3h^2S_t^2+O(h^3|t|^3).
\tag{30}
$$

In the horizontal kinetic form, $h\nabla^{\mathcal F}(if)=\mathscr P f+h\mathscr R f$. Its identity-metric cross term vanishes by $P_0/(1-P_0)$ orthogonality. Expanding (30) then gives the first four terms in (28).

For $\ell_h=\log\det(1-hS_t)$, integration by parts in the exact vertical density-shifted kinetic form gives

$$
\frac14\Delta_t\ell_h+\frac18|\partial_t\ell_h|^2
=h^2V_{\rm geom}+O(h^3\langle t\rangle),
\tag{31}
$$

using $\ell_h=-h\operatorname{tr}S_t-(h^2/2)\operatorname{tr}S_t^2+O(h^3|t|^3)$. The fast cutoff removes boundary terms. The horizontal density contribution similarly becomes

$$
\frac{h^2}{4}\operatorname{div}^H
\bigl((1-hS_t)^{-2}\nabla^H\ell_h\bigr)
+\frac{h^2}{8}
\langle\nabla^H\ell_h,(1-hS_t)^{-2}\nabla^H\ell_h\rangle.
\tag{32}
$$

It starts at $h^3$. The apparent derivative cross term of order $h^2$ in an unintegrated graph estimate cancels after integration by parts. The exact potential has the already known quartic coefficient $h^2V_4(t)$ and no omitted higher-degree polynomial term at this order.

### Remainder

All fixed occupation moments, and every prescribed finite collection of base derivatives of the corresponding frames, are uniformly bounded. The exact cutoff/Gram-normalized embedding differs from the uncut one by an arbitrarily high power of $h$ in those norms. Therefore the fiber integrals of the remainder in (30), of the density remainder, and of their required derivatives are uniformly $O(h^3)$.

After taking the differential realization, this gives the coefficient-level statement

$$
\boxed{
\|(A-B_2)f\|\le C_Mh^3\|f\|_{H_h^2}.
}
\tag{33}
$$

The actual compression and $B_2$ share the physical Dirichlet domain

$$
D(A)=D(B_2)=H^2(B;\mathcal E_M)\cap H_0^1(B;\mathcal E_M).
\tag{34}
$$

The leading coefficient is uniformly positive; its first and second corrections are respectively $O(h)$ and $O(h^2)$ with bounded fixed-$M$ coefficients. The same elliptic graph argument as in the first-order comparison consequently gives

$$
\|f\|_{H_h^2}\le C(\|B_2f\|+\|f\|).
\tag{35}
$$

It also holds for $B_{\rm eff}=B_2+K$, since $K$ is bounded $O(h^2)$. Thus

$$
\|(A-B_2)\phi(B_{\rm eff})\|\le Ch^3.
\tag{36}
$$

The retained smooth spectral comparison between $A$ and $B_{\rm eff}$ is still $O(h^2)$ in the weighted graph: the compression discrepancy is $O(h^3)$ relatively as forms and $K=O(h^2)$. Repeating (19)–(23) on $\phi(B_{\rm eff})$, and adding
$\chi(H)W(A-B_2)\phi(B_{\rm eff})$, proves (10). All products have the actual domains stated in (34), together with the left filter $\chi(H)$.

## Locality of dressing

The abstract mixed bound (3) alone does not imply spatial locality of $X$. The actual local tube coefficients supply the additional commutator gain needed for physical interior seeds.

Let $\zeta=\zeta(b)$ be a smooth slow multiplier, acting in both blocks. It commutes with the exact band projection and embedding. The actual differential expression gives

$$
\begin{aligned}
\|[A,\zeta]f\|&\le Ch\|(A+1)^{1/2}f\|,\\
\|[D,\zeta]v\|&\le Ch\|D^{1/2}v\|,\\
\|[\zeta,C]f\|&\le Ch^2\|(A+1)^{1/2}f\|.
\end{aligned}
\tag{37}
$$

The extra power in the last line is important. Its exact expression is
$[\zeta,C]=Q[\zeta,H]I$. In tubular coordinates the nominal $h$-order horizontal commutator with the identity tangential metric maps the differentiated retained section back into the retained fiber, so $Q$ annihilates it. The derivative of the moving band brings another $h$; the inverse-metric error is $O(h|t|)$; all remaining commutator multipliers have an explicit $h^2$. Fixed-$M$ oscillator moments give the asserted Hilbert-space bound. This argument uses the exact metric and exact projection, with cutoff tails absorbed to arbitrary order.

Choose a smooth bounded clamp $a(A)$, equal to $A$ on the support of $\rho(A)$, constant outside a compact interval, and satisfying $0\le a(A)\le a_*<d$. Equation (4) is equivalently
$DX-Xa(A)=C\rho(A)$. Smooth functional calculus and the first line of (37) give

$$
\|(A+1)^{1/2}[\zeta,\rho(A)]\|
+\|[\zeta,a(A)]\|\le Ch.
\tag{38}
$$

For $Y=\zeta_QX-X\zeta_P$, taking the commutator of the Sylvester equation yields

$$
\begin{aligned}
DY-Ya(A)={}&[\zeta,C]\rho(A)+C[\zeta,\rho(A)]\\
&+[D,\zeta]X+X[\zeta,a(A)].
\end{aligned}
\tag{39}
$$

Every source term has $D^{-1/2}$-weighted norm $O(h^2)$ by (3), (12), and (37)–(38). The same series as (11), now with contraction ratio $a_*/d$, gives

$$
\boxed{\|D^{1/2}[\zeta,X]\|\le Ch^2,
\qquad \|[\zeta,W]\|\le Ch^2.}
\tag{40}
$$

There is also a sufficient fast-tail estimate requiring no higher complementary moment. The actual complementary form controls $\|tv\|$, and hence for every fixed $\epsilon>0$,

$$
\|\mathbf1_{\{|ht|\ge\epsilon\}}X\|
\le\frac h\epsilon\|tX\|
\le Ch\|D^{1/2}X\|
\le Ch^2.
\tag{41}
$$

This is a norm tail, not a claim about the fast derivative on the collar.

Let $g_h$ be any uniformly bounded retained seed supported a fixed positive slow distance from the boundary. The local uniformly elliptic finite-band operator $A$ has
$\|(1-\zeta)\phi(A)g_h\|=O(h^m)$ for every fixed $m$, when $\zeta=1$ on a slightly larger interior support. One proof is the same wave functional calculus as in the tube note: the local second-order principal coefficients have propagation speed $O(h)$ and the fixed smooth spectral multiplier has rapidly decreasing wave Fourier tails. A constant positive shift, if needed for a comparison operator, changes neither locality nor the conclusion.

Since $\phi(B_{\rm eff})-\phi(A)=O(h^2)$, (40) and (41) show that the complete prefilter seed

$$
w_h=W\phi(B_{\rm eff})g_h
\tag{42}
$$

has $O(h^2)$ norm outside a fixed smaller interior product tube. The retained part has the fixed-band fast tail of arbitrarily high order; the complementary part uses (41). Thus the nonlocal exact Sylvester dressing has the locality needed below, with its error explicitly quantified.

## Full-space realization

Write $\mathbb H_h$ for the actual scaled full-space BFSS operator and $\mathcal E$ for zero extension. The [filtered interior wave theorem](regular-tube-interior-propagation.md#result) compares $\mathbb H_h$ and $H$ to arbitrary powers of $h$ on energy-filtered interior seeds. For the seed (42), its $O(h^2)$ exterior tail can first be removed with an $O(h^2)$ norm error. Keep the actual filter $\chi(H)$, and choose $T$ below the fixed wave-cone threshold for its upper energy support and this interior collar. Then that theorem and (10) give

$$
\boxed{
\sup_{|\tau|\le T}
\|e^{-i\tau\mathbb H_h/h}\mathcal E\mathcal J_2g_h
-\mathcal E\mathcal J_2e^{-i\tau B_{\rm eff}/h}g_h\|
\le C_T h^2.
}
\tag{43}
$$

In particular, the shrinking crossing duration $2h^{3/10}$ satisfies the fixed collar condition for sufficiently small $h$. No extension of the complementary resolvent, the Sylvester coefficient, or the effective generator beyond the tube is required.

For longer fixed times, a sufficient alternative is a collar estimate on the reconstructed model trajectory itself. If
$v_h(\tau)=\mathcal J_2e^{-i\tau B_{\rm eff}/h}g_h$ satisfies

$$
\sup_{|\tau|\le T}
\left(\|(1-\eta)v_h(\tau)\|
+\|\mathbf1_{\operatorname{supp}d\eta}h\nabla v_h(\tau)\|\right)
\le\epsilon_h,
\tag{44}
$$

then cutoff and full-space Duhamel give the right side $C_T(h^2+\epsilon_h)$ in (43). The source is the sum of the bounded intertwining defect $O(h^3)$ and the actual commutator
$[H,\eta]=-h\nabla\eta\cdot(h\nabla)-(h^2/2)\Delta\eta$.
Multiplication by the interior cutoff maps the actual tube operator domain to the full-space domain before zero extension. For a filtered reconstruction, an $O(h^2)$ prefilter norm tail throughout the time interval also supplies (44): separated-support wave functional calculus controls both $\chi(H)$ and $H\chi(H)$, and the local kinetic form estimate then controls the derivative collar.

Equation (43) is a theorem for prepared dressed and energy-filtered states. The previous $O(h)$ estimates for removing filters or changing to a bare intrinsic-band initialization cannot be reused at this precision. Nor does (43) by itself identify a bare-occupation transition amplitude for an arbitrary incoming physical state.

## Local virtual coefficient

The construction includes the genuine second-order virtual complement in (5), but it deliberately keeps the actual $D$, $A$, and $C$. Obtaining an explicit local semiclassical matrix $K_2(b,\xi)$ with

$$
K=h^2\operatorname{Op}_h(K_2)+O(h^3)
\tag{45}
$$

on the relevant energy and interior window is a further step.

That step is now proved in [the local virtual coefficient theorem](local-virtual-band-coefficient.md#result): a finite-occupation, interior-supported approximate Sylvester solution has an actual weighted residual $O(h^2)$, and the strict gap gives the corresponding $D^{1/2}$-weighted solution error. In particular, $\psi K\psi=h^2\operatorname{Op}_h(\psi^2\kappa_2)+O(h^3)$ for every fixed interior cutoff $\psi$. The exact global operator (5) remains the definition outside this interior comparison, including near the artificial boundary.

Fixed-band Taylor expansion does supply the leading mixed coefficient. In uncut compatible frames, use the block-diagonal connection
$\nabla^{\rm d}=P_0\nabla^{\mathcal F}P_0+(1-P_0)\nabla^{\mathcal F}(1-P_0)$,
write $\mathcal B=-i(\nabla^{\mathcal F}-\nabla^{\rm d})$, and set $\Pi_\alpha=-ih\nabla^\alpha$. The first mixed differential coefficient contains

$$
\frac12\left[\Pi_Q^*\mathcal B_{QP}
+(\mathcal B_{PQ})^*\Pi_P\right]
+\Pi_Q^*(QS_tP)\Pi_P
+Q[V_3+V_F(t)]P.
\tag{46}
$$

Here $P,Q$ in (46) denote the uncut occupation splitting, with the exact cutoff/Gram identification made before comparison with $C$. These coefficients send the retained band into a fixed finite enlargement. Their source-filtered Taylor error has size $O(h^2)$ on the semiclassical $H_h^2$ graph. Thus slow momentum dependence is already present in the input to the Sylvester equation; deleting it would generally change the virtual correction.

The finite-source expansion alone does not supply a weighted, domain-compatible comparison of the **solution** of (4) with a reference complementary solution. The entire actual complement is unbounded in occupation, and near $|t|\asymp h^{-1}$ the quartic and metric corrections are not globally $O(h)$ relative perturbations of the uncut harmonic complement. The tube and uncut resolvents also have different domains. The continuation proves the interior comparison by applying the actual operator only to a finite-occupation approximate solution, rather than assuming such a global perturbation estimate.

The sufficient comparison input for (45), now supplied on fixed interior cutoffs, is a $D^{1/2}$-weighted Sylvester error $O(h^2)$ together with a matched $O(h^2)$ mixed-coefficient error on its range, including the cutoff and frame identifications. Pairing either error with the other $O(h)$ factor in (5) gives $O(h^3)$. No boundary-uniform or growing-cutoff extension is inferred from this local calculation.

## Frame and precision

An order-$h^2$ interoccupation matrix element is not separately invariant under the order-$h$ frame changes previously harmless for the first contact derivative. A change $F_h=e^{hS_h}$ can add order-$h^2$ terms involving the derivative of $S_h$ along the principal flow and its commutator with first-order transport, even where the principal gap and its full differential vanish. The generator and endpoint reconstruction must transform together:

$$
B_{\rm eff}'=F_h^*B_{\rm eff}F_h,
\qquad \mathcal J_2'=\mathcal J_2F_h.
\tag{47}
$$

Their actual evolution comparison is unchanged. Consequently a candidate long-pair $h^2$ coefficient must be computed with the direct compression term, the virtual term, the selected frame, and the matched initial and final dressing. A single second-order vertex in an unmatched frame is insufficient.

A constant order-$h^2$ coupling through a quadratic crossing would have a candidate passage amplitude $h\cdot h^{1/3}=h^{4/3}$. The $O(h^2)$ prepared-state comparison above is smaller than that scale, whereas discarding the $O(h)$ endpoint dressing is not. The comparison therefore removes that precision obstruction for the complete effective model; it does not prove that the candidate coefficient is nonzero or that the effective passage has already been evaluated to that accuracy.

All constants are for a fixed regular tube, fixed occupation cutoff, and fixed strict energy margin below the actual complementary gap. The construction retains the complete neutral and Clifford fiber and is covariant whenever the tube and cutoffs preserve the relevant symmetries. It does not establish a growing-cutoff limit, collision matching, radiation injectivity, or the higher-rank positive point-spectrum assertion.
