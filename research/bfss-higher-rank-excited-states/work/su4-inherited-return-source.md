# SU(4) inherited return source

Date: 2026-10-20. Batch: 059. Status: an exact local source decomposition for a positive SU(2) edge with its other child space complete, a form-level refinement mechanism, and a bottom-energy product bootstrap. These results identify the operator and Gram conditions needed for a complete recursive return. They do not assert that the complete matched return has been assembled. The unit [entry](../ENTRY.md) was read in full. The deductions await independent review.

The regular physical reference constructed in batch 058 is taken as an input here. Its limiting absorption and radiation-free source division are not re-audited. The issue addressed here is different: the penalty defining that reference has infinite-dimensional inherited columns. The finite internal point-column construction in [positive threshold resolvent](su4-positive-threshold-resolvent.md) cannot be applied to those columns by replacing a finite eigenspace with a complete child Hilbert space.

## Coordinate and graph

Let $\lambda>0$ be a positive point energy of the physical $H_2$, and let

$$
\mathscr E_\lambda=\ker(H_2-\lambda),\qquad
\iota_\lambda:\mathscr E_\lambda\longrightarrow\mathscr H_2
\tag{1}
$$

be its complete finite-dimensional inclusion. All its columns and every required finite child differential word are Schwartz by [positive SU(2) decay](su2-positive-eigenfunction-decay.md). The physical Clifford and exchange identifications are understood throughout.

There are two different inherited coordinates:

$$
\begin{aligned}
\mathscr C_{22,\lambda}
&=\mathscr E_\lambda\widehat\otimes
\mathscr H_2\widehat\otimes L^2(\mathbb R^9_y),
&
L_{22,\lambda}
&=\lambda+H_2+T_y,
\\
\mathscr C_{211,\lambda}
&=\mathscr E_\lambda\widehat\otimes L^2(\mathbb R^{18}_C),
&
L_{211,\lambda}
&=\lambda+T_C .
\end{aligned}
\tag{2}
$$

The $H_2$ in the first line is the entire other child, including its point and continuous spectrum. Its slow radius is

$$
\varrho_e=(1+|B|^2+|y|^2)^{1/2}.
\tag{3}
$$

For the second line use $\varrho_f=\langle C\rangle$. Write

$$
X_b=L^2_b,\qquad
\mathcal V_b
=\{f:\varrho^bf\in D((L-\lambda+1)^{1/2})\}.
\tag{4}
$$

The physical output spaces are

$$
\mathcal D_b=\{u:\rho^bu\in D(Q_4)\},\qquad
\mathcal Y_b=(\mathcal D_{-b})^* .
\tag{5}
$$

A displayed small source is a map into (5), tested against an arbitrary physical charge-form vector. It is not just a retained-to-retained matrix element.

## Exact cut edge

In a binary $22$ chart let $r=\langle y\rangle$. First cut and normalize only the finite left child:

$$
\begin{aligned}
G_\lambda^{\rm left}(y)
&=\iota_\lambda^*\vartheta(B_{\rm left}/r)^2\iota_\lambda,
\\
T_\lambda(y)
&=\vartheta(B_{\rm left}/r)
\iota_\lambda G_\lambda^{\rm left}(y)^{-1/2}.
\end{aligned}
\tag{6}
$$

The first Gram matrix is uniformly invertible outside a fixed radius, and its difference from one, with the necessary derivatives, is smaller than every fixed inverse power of $r$. Thus $T_\lambda^*T_\lambda=1$ exactly. This normalization is legitimate because only its finite positive point space is being normalized.

The complete right child still needs a relative-cone cutoff. Choose a real smooth $\chi(B/r)$ with strict support margins in the binary cone. With $J_{22}$ the actual isometric fast embedding, set

$$
I_e=J_{22}T_\lambda\chi.
\tag{7}
$$

Then the exact Gram is

$$
\boxed{I_e^*I_e=\chi^2.}
\tag{8}
$$

In particular (8) is not $1+$ a decaying error on $\mathscr C_{22,\lambda}$. At every fixed exterior $y$, functions supported where $\chi(B/r)=0$ belong to its kernel. States supported on the transition $|B|\asymp r$ also show that its norm defect does not tend to zero.

Let $R_f(z)$ be the physical fast-complement form inverse on a larger binary tube and let $b_e$ be the actual off-diagonal Hamiltonian form source. The same fast-only dressing as in the finite binary construction gives

$$
J_e^{\rm d}(z)
=I_e-\theta_{\rm out}R_f(z)b_e,
\qquad
I_e^*J_e^{\rm d}(z)
=J_e^{\rm d}(\bar z)^*I_e=\chi^2.
\tag{9}
$$

The last equality follows from fast orthogonality; it does not require that $\chi^2$ be invertible.

The mixed fast Schur estimate is already a complete slow-graph estimate. Consequently the exact column equation has the decomposition

$$
\boxed{
(H_4-z)J_e^{\rm d}(z)
=I_e(L_{22,\lambda}-z)
+\mathcal E_{e,\rm fast}(z)
+J_{22}T_\lambda[L_{22,\lambda},\chi].
}
\tag{10}
$$

Here $\mathcal E_{e,\rm fast}$ includes the fast Schur remainder, the Schwartz left-child cutoff source, and the retained physical inner and transverse sources. On the padded exterior,

$$
\mathcal E_{e,\rm fast}(z):
\mathcal V_b\longrightarrow\mathcal Y_{b+5/2}.
\tag{11}
$$

The last term of (10) is different. The scalar charge product rule gives

$$
[S,\chi]=O(R^{-1}),\qquad
[L_{22,\lambda},\chi]:
\mathcal V\longrightarrow\mathcal V^*
\quad\hbox{with norm }O(R^{-1})
\tag{12}
$$

on its $r\asymp R$ transition. There is no small right-child tail in (12). That child is unrestricted. Thus the individual cut edge supplies an order-one geometric interface source in addition to its order-five-halves fast source.

The physical and model radii are comparable on the cut support. A massive normalization

$$
D_e(z)=L_{22,\lambda}+\gamma-z,\qquad
\operatorname{Re}(\gamma+\lambda-z)>c>0
\tag{13}
$$

maps $X_b$ into $\mathcal V_b$ after taking $D_e(z)^{-1/2}$. It removes the graph order in (10), but it does not improve the one inverse power in (12). In particular, the full normalized source from this single cut column has only the sum of a $5/2$-gain term and a $1$-gain term.

The same distinction applies to a fine $211$ patch. Its finite leaf cutoff can be normalized using (6), with $\varrho_f$ in place of $r$. Any independent cutoff separating its center-collision faces still contributes $[T_C,\chi_f]$. Such a cutoff source must be matched to the adjacent coarse row.

## Exact overlap Gram

The distinction between an analysis frame and a synthesis map is important even in the ideal case where two refinement sections agree exactly.

Identify a nested and a direct fine coefficient by their exact physical Jacobi and Clifford transport. Let $a,b$ be real weights with $a^2+b^2=1$. On their common vacuum define

$$
\mathcal Bf=(af,bf),\qquad
\mathcal B^*\mathcal B=1,\qquad
P=\mathcal B\mathcal B^*
=
\begin{pmatrix}
a^2&ab\\ab&b^2
\end{pmatrix}.
\tag{14}
$$

If $J$ is the common physical section, the synthesis of independent rows is

$$
\mathcal I(f_1,f_2)=J(af_1+bf_2),\qquad
\mathcal I^*\mathcal I=P.
\tag{15}
$$

Its Gram has eigenvalues one and zero, and

$$
\mathcal I(bf,-af)=0.
\tag{16}
$$

Adding an independent $211$ row therefore cannot make the raw Gram of a cut $22$ row invertible on the independent direct sum. In particular it cannot repair the vectors $(f,0)$ killed by the cutoff in (8).

There are two consistent descriptions:

* Use the matched range $\operatorname{Ran}\mathcal B$, with its induced connection and the actual coordinate transport.
* Keep the independent rows, the exact Gram, and its overlap kernel as part of the principal matrix return.

Discarding (16), or replacing (15) by the identity, changes the return operator. Distinct compact positive pairs in a deep $22$ chart are a different matter: the two summands of the physical penalty intentionally count those two pairs. The matching above concerns repeated descriptions of the same surviving leaf on a refinement.

The connection

$$
\Gamma_k=[P,\partial_kP],\qquad
\nabla_k^\Gamma=\partial_k+\Gamma_k
\tag{17}
$$

has the exact matched identity

$$
\nabla_k^\Gamma\mathcal B=\mathcal B\partial_k.
\tag{18}
$$

It acts on the finite row index and commutes with the complete terminal child. This is the connection already used in [common refinement matrix current](su4-common-refinement-matrix-current.md) and [lateral refinement assembly](su4-lateral-refinement-assembly.md).

Using an ordinary diagonal free kinetic operator on the independent rows instead leaves the scalar IMS term
$\frac12\sum_j|\nabla\theta_j|^2$, of order $R^{-2}$. A first-order cancellation alone does not remove that Hamiltonian term. The matched kinetic operator is the covariant operator defined by (17)–(18), not an unmodified direct sum followed by deletion of its IMS term.

## Comparable-scale seam

There is a useful operator-form consequence of the existing arbitrary-vector extraction comparison. On a padded common $211$ collar, let $I_j$ be actual nested or direct sections, with the positive leaf included, and let $I_*$ be one fixed representative. The [inherited penalty comparison](su4-inherited-penalty-comparison.md) gives

$$
\|(I_j^*-I_*^*)v\|
\le C R^{-3/2}\|v\|_{\mathcal D},
\qquad v\in\mathcal D .
\tag{19}
$$

Suppose the corresponding local dressed columns have been realized with the same fine operator $L=\lambda+T_C$:

$$
(H_4-z)J_j^{\rm d}(z)
=I_j(L-z)+E_j(z),
\qquad
E_j:\mathcal V_b\longrightarrow\mathcal Y_{b+5/2}.
\tag{20}
$$

Choose real $w_j=\theta_j^2$, depending only on the common fine centers, with
$\sum_jw_j=1$ and $|d^mw_j|\le C_mR^{-m}$. Keep every representative on a strictly larger support. Define the column blend

$$
I_{\rm bl}=\sum_j I_jw_j,\qquad
J_{\rm bl}^{\rm d}=\sum_jJ_j^{\rm d}w_j .
\tag{21}
$$

There is an exact identity

$$
\begin{aligned}
(H_4-z)J_{\rm bl}^{\rm d}
-I_{\rm bl}(L-z)
&=\sum_jE_jw_j
+\sum_j(I_j-I_*)[L,w_j].
\end{aligned}
\tag{22}
$$

The common leading term has cancelled because $\sum_j[L,w_j]=0$. For the remaining seam,

$$
\begin{aligned}
|\langle v,(I_j-I_*)[L,w_j]f\rangle|
&=
|\langle(I_j^*-I_*^*)v,[L,w_j]f\rangle|
\\
&\le CR^{-5/2}
\|v\|_{\mathcal D}\|f\|_{\mathcal V}.
\end{aligned}
\tag{23}
$$

The last step uses (19) and
$[L,w_j]:H^1_C\to L^2_C=O(R^{-1})$.
It does not differentiate a small coordinate pullback on an arbitrary $H^1$ vector. Thus a common Hamiltonian column identity, together with the already proved extraction comparison, makes the lateral source a genuine $5/2$-gain form source.

Equation (22) is a source identity. It does not say that $I_{\rm bl}$ has unit Gram, that its Gram is invertible on unfiltered $L^2$, or that its square reproduces the original squared-cover penalty exactly. Those are separate algebraic choices in the complete return.

## Normal shear on an active leaf

The local nested-column premise in (20) has a coefficient-level route that is sharper than the raw norm comparison (19). The following calculation records its scope and the part that must remain in an operator implementation.

At a common fine base $b=C+B$, the actual normal-coordinate comparison has

$$
b'=b+\delta b(b,Z),\qquad
\delta b=O(|Z|^2/R),\qquad
Z'=Z+O(|Z|^2/R),
\tag{24}
$$

with smooth homogeneous derivative bounds. The vacuum width is
$\||Z|^m\Omega_b\|\le C_mR^{-m/2}$. The first coordinate correction is off block, so there is no term linear in $Z$ in $\delta b$. These are the actual geometric statements in [refinement neck current](su4-refinement-neck-current.md), not a new choice of normal coordinates.

Write the quadratic part as

$$
\delta b=R^{-1}A_{\widehat b}(Z,Z)
+O(|Z|^3/R^2).
\tag{25}
$$

Its Gaussian mean $m_b=\langle\Omega_b,\delta b\,\Omega_b\rangle$ is $O(R^{-2})$. The retained SU(2) covariance improves the leaf component. At $B=0$ a traceless adjoint vector invariant under all of SU(2) is zero. A scalar center component has no invariant linear covector in $B$. Smooth dependence on the normalized variable $B/R$ therefore gives

$$
\boxed{
m_B=O(R^{-3}|B|),\qquad
m_C(C,B)=m_C(C,0)+O(R^{-4}|B|^2).
}
\tag{26}
$$

All factors involving $B$ and its derivatives in (26) are bounded on the Schwartz space (1). Thus the only possible retained transport at order $R^{-2}$ is a free-center transport.

There are also several apparently larger changes of the fast section:

* The leading quadratic change of $Z$ is applied to an odd Gaussian derivative.
* The leading density and Clifford changes are linear in $Z$.
* The leading dependence of the outer section on the newly resolved inner fast coordinate is linear in that coordinate.

Each resulting first correction is odd under simultaneous $Z\mapsto-Z$. Its projection on the even common bosonic vacuum vanishes. The remaining projected terms have size $O(R^{-3})$, apart from the free-center transport in (26) and the base phase.

The recorded base phase satisfies

$$
|\sigma-1|\le C\kappa(B)/R^2,\qquad
|d_b\sigma|\le C\kappa(B)/R^3 .
\tag{27}
$$

Its value cannot simply be replaced by one. Its commutator with the fine product Hamiltonian, after applying (1), is nevertheless an $O(R^{-3})$ form source: use (27), the scalar charge product rule, and the finite Schwartz charge orbit. Equivalently its retained finite matrix phase can be included in the coordinate transport.

The mean center vector field $m_C(C,0)$, with a fixed smooth inner recut, generates a genuine unitary half-density transport. Its derivative is $O(R^{-3})$, and hence

$$
[T_C,U_{\rm mean}]:
H^1_C\longrightarrow H^{-1}_C
\quad\hbox{has annular size }O(R^{-3}).
\tag{28}
$$

The unaveraged shear in (24) must still be treated exactly. It is not legitimate to expand an arbitrary coefficient $f(C+\delta C)$ in two derivatives while assuming only $f\in H^1$.

One can factor the coordinate change into the exact triangular base shear
$(b,Z)\mapsto(b+\delta b(b,Z),Z)$ and a fast-fiber diffeomorphism, both with their actual half densities. Pulling a first-order charge through the triangular shear differentiates $f$ only once. Its coefficients have the following Gaussian sizes:

$$
\begin{array}{c|c|c}
\text{coefficient}&\text{full fast size}&
\text{retained leading size}\\ \hline
\partial_b\delta b& R^{-3}&R^{-3}\\
\partial_Z\delta b& R^{-3/2}&0\text{ at its odd order}\\
\delta b\,\partial_bQ_{\rm fast}&R^{-5/2}&R^{-5/2}\\
\text{leaf charge shifted by }\delta B&R^{-2}
&R^{-3}.
\end{array}
\tag{29}
$$

The second row multiplies a slow first derivative. Its next retained term is $O(R^{-3})$. The fourth row uses (26) in its retained part; its zero-mean part is fast complementary. Finite leaf differential and polynomial factors are controlled by (1).

For clarity, the fast projection in this calculation is always the projection of the complete fine slow space. Write $\mathcal J_f,\mathcal J_n$ for the direct and nested fast sections before the finite leaf inclusion, and put $P_n=\mathcal J_n\mathcal J_n^*$. The complement $1-P_n$ removes only the fast vacuum; it does not remove $\mathscr E_\lambda$ from the internal child. The latter complement would contain gapless child states and would not have the required gap.

The remaining fiberwise odd correction $W$ has Hilbert size $R^{-3/2}$ and fast charge size $R^{-1}$. Once its retained part has been separated as above,

$$
\mathcal J_f^*W=0,\qquad
W^*Q_4\mathcal J_f=W^*B_f=O(R^{-5/2}),\qquad
W^*Q_4W=O(R^{-5/2}).
\tag{30}
$$

Its Gram defect is quadratic, of order $R^{-3}$. Consequently (29)–(30) preserve the fixed-rank retained charge bound and the complementary charge bound on a positive-leaf input:

$$
\begin{aligned}
\|(\mathcal J_n^*Q_4\mathcal J_n-S_f)\iota_\lambda f\|
&\le CR^{-5/2}\|f\|_{H^1_C},
\\
\|(1-P_n)Q_4\mathcal J_n\iota_\lambda f\|
&\le C\bigl(R^{-3/2}\|\nabla_Cf\|
+R^{-1}\|f\|\bigr).
\end{aligned}
\tag{31}
$$

Here $S_f$ is the complete fine product charge before restriction to the finite leaf. The construction is local to the padded comparable-scale collar. Its exact coordinate maps preserve the physical form domain; it does not identify independent coordinate copies.

The opposite slot in a Hamiltonian source is arbitrary, so (31) is not by itself the complete mixed-Schur hypothesis. The required adjoint estimate is

$$
\|U_nw\|
\le C\bigl(R^{-3/2}\|Q_4w\|+R^{-1}\|w\|\bigr),
\qquad
U_n=\mathcal J_n^*Q_4(1-P_n).
\tag{31a}
$$

It follows locally by retaining the same exact coefficient pullback. Every new derivative-on-test bra coefficient has Gaussian norm at most $O(R^{-3/2})$; the largest is $\partial_Z\delta b=O(Z/R)$. Transferring a fast derivative to that bra costs at most $O(R^{-1})$. The annular physical graph bound
$\|\nabla w\|+\|\kappa w\|\le C(\|Q_4w\|+R^{1/2}\|w\|)$
then gives (31a). The leaf-potential shear multiplier has bra size $|B|R^{-2}\le CR^{-1}$ on the cone. The fiberwise change is treated by the same integration by parts with $W=O(R^{-3/2})$ and $D_ZW=O(R^{-1})$. The complete leading product-charge term cancels against the new fast-complement condition. None of these estimates asserts a small full-graph norm for a coordinate translation.

To apply (20), one uses (31), (31a), the complete retained graph estimate on the other slow slot, and the closed full-fast complement with gap $cR$ on the padded comparable-scale tube. The latter domain and gap are essential hypotheses of the fixed-rank Schur construction, not a gap on the leaf point complement. With the same interior support and fast collar construction, these coefficient laws supply the local nested Hamiltonian column in (20). In an implementation, (24) must remain an exact pullback when checking the laws. The seam estimate (23) is conditional on precisely that local column realization; it does not obtain a global mixed-scale column from the local laws.

There is an important limitation to the Gram consequence. Averaging the center shift gives an operator of the form

$$
f(C)\longmapsto
\int |\Omega_b(Z)|^2 f(C+\delta C(b,Z))\,dZ .
\tag{32}
$$

Even after its mean drift is removed, frequencies $|p_C|\asymp R^2$ can see an order-one change. Thus (26) and positive-overlap normalization do not prove an unfiltered $L^2$ Gram estimate $1+O(R^{-3})$. The centered shift is small as $H^1\to H^{-1}$, with its quadratic part of order $R^{-4}$, or after a fixed model-energy localization. Exact shear, matched graph coordinates, or an explicit complementary high-energy elimination must be retained in a full return.

## Complete product at its bottom

There is no additional continuum obstruction in the free-product inverse at the energy $E=\lambda$ itself. Put

$$
L_0=H_2+T_y\ge0
\tag{33}
$$

on the complete other-child space. The nine-dimensional free critical estimate, applied by the spectral theorem in $H_2$, gives

$$
\sup_{\operatorname{Im}z\ne0}
\|r^{-1}(L_0-z)^{-1}r^{-1}\|<\infty.
\tag{34}
$$

Replacing the two center weights by $\varrho_e^{-1}$ preserves this bound because $\varrho_e^{-1}r$ is a contraction. For $s>1$ the complete weighted product inverse is norm continuous at zero from each half-plane. Its two zero limits agree.

The asymmetric estimate needed for an opening bootstrap also survives the full child direct integral. For the finite range of weights used below, let

$$
f=L_0^{-1}k,\qquad k\in X_b,\qquad b>0 .
\tag{35}
$$

The free massive kernels $(T_y+\mu)^{-1}$, $\mu\ge0$, are dominated in absolute value by the Newton kernel. Hence their center-weight estimates are uniform in $\mu$. It follows that

$$
\boxed{
f\in\mathcal V_q
\quad\text{if}\quad
-\frac92<q\le0,\qquad q<b-2.
}
\tag{36}
$$

For $q<0$, the center-weight output controls the total-weight output because $\varrho_e^q\le r^q$. For $q=0$ no transfer of weight is required. A weighted form identity for $L_0$ supplies the charge graph in (36). Thus a source with any fixed $b>2$ gives $f\in D(L_0^{1/2})\subset L^2$, without any moment assumption on a general right-child continuum vector.

This argument does not prove a positive total-radius output moment. A positive center weight alone does not control a positive internal weight.

The compactness needed for a threshold Fredholm realization uses the total radius. Choose $1<s_0<s$. The bound with $s_0$ makes either total-radius truncation error $O(R^{-(s-s_0)})$. On the doubly truncated block, the actual local elliptic product equation and Rellich compactness apply. A center-weighted direct integral with an untruncated child is not being declared compact.

For a fine leaf, the same statement is the ordinary eighteen-dimensional Newton estimate. Its upper decay ceiling is seven; the small exponents in (36) do not approach that ceiling.

## Bottom optical bootstrap

Suppose a complete matched return at $E=\lambda$ has supplied the exact reflected Gram identity and the actual source bounds required in [optical-first kernel](threshold-optical-first-kernel.md), with its scalar threshold kinetic operator replaced by $L_0$ in (33). Explicitly, the required source behavior is

$$
\begin{aligned}
F:X_b&\longrightarrow
\mathcal Y_{\min\{b+5/2,A_0\}},
\\
F^*:\mathcal D_b&\longrightarrow
X_{\min\{b+5/2,A_0\}},
\qquad A_0=\frac{17}{8},
\end{aligned}
\tag{37}
$$

and the normalized local Gram term must have the corresponding weighted form bounds. All unmatched geometric sources in (10) must already have been resolved or included in that principal matched operator.

Take the same exponents

$$
s=\frac98,\qquad t=\frac34,\qquad
a=\frac38 .
\tag{38}
$$

The regular physical inverse is assumed to map
$\mathcal Y_t\to\mathcal D_{-t}$ and to have radiation-free division for the actual source in $\mathcal Y_{A_0}$. The initial coordinate belongs to $\mathcal V_{-s}$, or is placed there by the exact weighted return equation.

The product estimate (36) gives exactly the preliminary improvements

$$
f\in\mathcal V_{-9/8}
\ \Longrightarrow\
f\in\mathcal V_{-3/4}
\ \Longrightarrow\
f\in\mathcal V_{-3/8},
\qquad
L_0f\in X_{7/4}.
\tag{39}
$$

The kinetic pairing remains valid with the complete child. If

$$
f\in\mathcal V_{-a},\qquad
L_0f=k\in X_b,\qquad
0<a<1,\quad b\ge a,
\tag{40}
$$

take a total-radius scalar cutoff $\xi_R$. Positivity of $L_0$ and the exact scalar IMS identity give

$$
q_{L_0}[\xi_Rf]
=\operatorname{Re}\langle\xi_R^2f,k\rangle
+O(R^{2a-2})\|f\|_{X_{-a}}^2 .
\tag{41}
$$

The right side is bounded. Thus the complete product charge is in $L^2$. The imaginary boundary pairing is bounded by

$$
CR^{a-1}\|f\|_{X_{-a}}\|L_0^{1/2}f\|
\longrightarrow0.
\tag{42}
$$

Consequently the extended pairing $\langle f,L_0f\rangle$ exists and is real even before $f\in L^2$ has been proved.

Equations (37)–(39) put the actual regular source in $\mathcal Y_{17/8}$. The exact reflected local Gram identity then gives its zero optical pairing, using (41)–(42) for the kinetic part. Physical radiation-free division makes the regular response unweighted. Returning to the reflected coordinate equation improves its source to $X_{17/8}$. Equation (36), now with $b>2$, gives

$$
\boxed{f\in L^2,\qquad
\text{the physical reconstruction belongs to }D(Q_4).}
\tag{43}
$$

The exact form equation then identifies an actual $H_4$ eigenvector, just as in the finite opening theorem. The converse still uses the vertical spectral-theorem limit of the atom-free regular reference and does not require a preliminary positive parent moment.

This is a conditional kernel theorem for a fully assembled inherited return. The new point is that its bottom-energy coordinate proof works with the whole $H_2$ continuum. Neither a right-child eigenfunction expansion nor a right-child spectral gap is required.

## Coordinate threshold above its bottom

At a target energy $E>\lambda$, set $\varepsilon=E-\lambda$. The edge thresholds include

$$
\varepsilon=0,\qquad
\varepsilon\in\sigma_{\rm p}(H_2),
\tag{44}
$$

with the zero child level and continuum edge included at the bottom. On a fixed admitted positive energy interval only finitely many child point energies occur.

At $\varepsilon=\mu>0$, the coordinate has the exact invariant decomposition

$$
H_2+T_y-\mu
=
\bigl(T_y\text{ on }\mathscr E_\mu\otimes L^2_y\bigr)
\oplus
\bigl(H_2+T_y-\mu\text{ on }(1-\pi_\mu)\mathscr H_2\otimes L^2_y\bigr).
\tag{45}
$$

The first term is another complete finite free threshold opening. The second retains the full continuous child, every other accessible point channel, and closed high-energy channels. A smooth finite energy ceiling may separate the last part; it must not replace the continuous child by finitely many energies.

To recurse at (45), the following are the relevant operator requirements:

* The exact coupling and Gram matrix must be transported through this finite point decomposition, including all finite border coordinates and any noninvertible finite block.
* The complementary coordinate block needs its actual regular boundary inverse with a weight $t<1$, together with source-specific radiation-free division at a weight above two. A bare product threshold bound with $t>1$ does not substitute for those properties.
* The induced threshold source must retain the $5/2$ graph gain, or another bound that supplies the preliminary improvement and the source weight above two after the optical identity.
* If a regular coordinate Schur block has a kernel, its complete finite kernel must be bordered rather than inverted away.

Under these conditions the finite opening in (45) uses the same optical-first argument as the original binary case. At $\varepsilon=0$, the complete positive product argument (33)–(43) treats the ground and continuous zero edge together.

For $\varepsilon>0$, the positivity argument (41) cannot be copied with $L_0-\varepsilon$ in place of $L_0$: its real cutoff identity contains $-\varepsilon\|\xi_Rf\|^2$, which may diverge before square integrability. One must use the regular/open-channel radiation identities and isolate the actual zero-speed finite block. Positive total coordinate energy alone does not justify the bottom-energy kinetic argument.

For $E<\lambda$ the edge is closed and has an unweighted spectral gap. This is the simple case and is distinct from either line of (44).

## Remaining assembly

The local fast mechanism is compatible with a $5/2$ inherited source. Equations (19)–(31) explain how comparable-scale refinement sources can have that rate on arbitrary coordinate graphs, while retaining the true shear and physical domains.

The complete return still needs a concrete choice of matched coordinate space and principal operator with its exact Gram. The raw independent cut columns (7) and (15) do not provide an invertible near-identity Gram, even when all finite leaf columns are Schwartz. An unfiltered Hilbert-space normalization cannot be inferred from a low-energy or graph-form overlap estimate.

A further scale distinction must be maintained in a complete hierarchy. On a deep $31$ region with inner distance $L\ll R$, an inner $L^{-5/2}$ source is not an outer $R^{-5/2}$ source. The exact child dynamics and its recursive return must remain in that row until a comparable-scale refinement is made. This note does not assign a total-radius weight to a deep child remainder.

The established advance is therefore precise: a cut inherited edge has the exact source split (10), the seam mechanism has the form estimate (23), the positive-leaf normal shear has the coefficient treatment (26)–(31), and a completed return at the bottom of the full edge would have the optical bootstrap (39)–(43). These conclusions identify the missing global operator construction without discarding a child continuum, inverting a singular Gram, or assuming stronger parent eigenvector moments.
