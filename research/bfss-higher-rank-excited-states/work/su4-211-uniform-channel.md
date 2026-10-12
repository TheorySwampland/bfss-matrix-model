# SU(4) two-singleton uniform channel

Date: 2026-10-12. Status: new actual ordinary-sector $2+1+1$ exterior form estimate and regular four-singleton barrier, pending independent review. The unit [ENTRY.md](../ENTRY.md) was reread in full and the current status was consulted. The conclusion is uniform in every angular ratio once the fourth row is sufficiently large. It supplies two of the local estimates needed for SU(4) global threshold gluing; estimates in the $3+1$ and $2+2$ regions remain separate inputs.

## Result

Subsequent result: [uniform exterior gluing](su4-uniform-exterior-gluing.md) now supplies the full global combination and exact superspin restoration. Above a fixed sufficiently large fourth-row cutoff, each ordinary or exact positive-superspin sector has its own threshold as bottom and no threshold eigenvector, for either sign.

Write

$$
\lambda=(\lambda_1,\lambda_2,a,b),
\qquad s=\lambda_1+\lambda_2,
\qquad a\ge b\ge0,
$$

and let $\tau=\tau^J_{4,\lambda,\chi}$ be the actual ordinary essential threshold, with either canonical color-conjugation sign. The [two-sided threshold comparison](su4-qualitative-channel-extraction.md#sharp-essential-asymptotic) gives

$$
\tau=F_4(\lambda)+O(\Omega),
\qquad
F_4(\lambda)=3(ab/2)^{2/3},
\qquad
\Omega=\frac{(1+a)^{2/3}}{(1+b)^{1/3}}.
\tag{1}
$$

Fix an intrinsic $2+1+1$ tube whose normalized three-center distances are bounded below by $g>0$, and choose its internal and transverse widths sufficiently small depending on $g$. Let $\rho$ be the trace-metric center radius and localize on a compatible slow-base annulus $\rho\asymp R$. For each fixed $\varepsilon_0>0$, there are $b_0,c>0$ such that

$$
\boxed{
q_4[u]-\tau\|u\|^2
\ge c\min\{R,b^2/R^2\}\|u\|^2
}
\tag{2}
$$

for every physical Dirichlet form vector of ordinary type $\lambda$ and sign $\chi$ in that tube, whenever

$$
b\ge b_0,
\qquad R\ge\varepsilon_0s^{2/3}.
\tag{3}
$$

Constants depend on the fixed tube and $\varepsilon_0$, but not on $\lambda_1/a$, $\lambda_2/a$, or $a/b$. They also work on any prescribed bounded ordinary neighborhood after increasing $b_0$. Thus rectangles and compact positive-fourth-row cones are included, but are not required.

On a regular $1+1+1+1$ tube with fixed normalized pair gaps, the corresponding actual estimate is

$$
\boxed{
q_4[u]-\tau\|u\|^2\ge c_g bR\|u\|^2
}
\tag{4}
$$

in the same regime, after enlarging $b_0$. Neither statement follows from fixed-energy qualitative extraction. The proof below supplies a threshold-relative complementary gap, a covariant retained charge comparison, and the resulting actual Schur form.

## Proper-channel upper comparison

The previous [qualitative extraction](su4-qualitative-channel-extraction.md) records the lower bound by the minimum of physical proper-channel thresholds. The converse ordinary-sector comparison needed here has the following direct variational proof:

$$
\tau^J_{4,\lambda,\chi}
\le\tau_{\mathcal P,\lambda,\chi}
\quad\text{for every physical proper partition }\mathcal P.
\tag{5}
$$

Take a normalized coefficient in the full physical channel form domain with Rayleigh quotient within $\epsilon$ of its bottom. Approximate it in that form norm by coefficients with bounded internal support and compact center support away from center coincidences and the center origin. The latter excluded sets have codimension at least nine, so smooth avoidance is dense in the free $H^1$ center form. All cutoffs can be invariant under spatial rotation, internal gauge, the relevant permutations, and canonical conjugation; subsequent ordinary Haar projection preserves the approximation. Thus the exact sector and physical exchange condition are retained.

Dilate every center Jacobi vector by $L\to\infty$, leaving the internal coordinates fixed. The internal form is unchanged and the center kinetic form is divided by $L^2$. On the fixed compact internal support, the equivariant scalar fast lift has charge defect tending to zero, by the accepted [slice formula](../input/openai/threshold-bound-state/sections/04-fast-analysis.tex). Its fixed compact center shape has positive normalized gaps. The lift is exactly ordinary-equivariant and permutation-compatible and preserves the chosen sign. Its Rayleigh quotient tends to the coefficient's internal form, which is no larger than the initial full channel form. A sufficiently separated sequence of center dilations has disjoint physical supports. The variational characterization of the essential bottom proves (5), followed by $\epsilon\downarrow0$.

This proof uses arbitrary full-domain internal coefficients, approximated only while constructing each trial. It does not require an internal eigenvector or kernel. Together with the established lower extraction, it gives

$$
\tau^J_{4,\lambda,\chi}
=\min_{\mathcal P}\tau_{\mathcal P,\lambda,\chi}.
\tag{6}
$$

Only $\tau\le\tau_{211,\lambda,\chi}$ is used below. No equality with an exact superspin channel minimum is asserted.

## Two-vector orbital barrier

Before the singleton exchange restriction, the scalar-vacuum ordinary coefficient space is

$$
\mathscr H_2^{\rm phys}\otimes F_{16}^{\otimes2}
\otimes L^2(\mathbb R^9\times\mathbb R^9).
\tag{7}
$$

The scalar orbital types of two vectors are $\eta=(\ell_1,\ell_2,0,0)$, with integers $\ell_1\ge\ell_2\ge0$. One way to see the row bound is to write a generic pair as its Gram-shape variables and a point of $\operatorname{Spin}(9)/\operatorname{Spin}(7)$; the two interlacing restrictions show that a Spin(7)-fixed vector requires exactly those last two rows to vanish. Multiplicities and radial variables do not affect this condition.

Suppose a target type $\lambda$ occurs with internal ordinary type $\mu$ and orbital type $\eta$. Every constituent of $F_{16}^{\otimes2}$ has first orthogonal weight at most four. The occurrence-to-coadjoint implication already used in [the internal lower comparison](su4-quantum-internal-lower.md#representation-to-orbit-implication) supplies real skew matrices $A,B,C$ with spectra $\mu,\eta,$ and a constituent of the fixed fermion module, such that $A+B+C$ has spectrum $\lambda$. Hence $L'=A+B$ has

$$
l_j(L')\ge\lambda_j-4.
$$

The dropped-row inequality and the Hermitian Weyl inequalities give

$$
\mu_1\ge a-4,
\qquad \mu_2\ge b-4,
\qquad \mu_3+\ell_2\ge b-4,
\qquad \mu_4+\ell_1\ge b-4.
\tag{8}
$$

For example the last two bounds are $l_4(A+B)\le\mu_3+\ell_2$ and $l_4(A+B)\le\mu_4+\ell_1$. The three-vector internal SU(2) bosons and fixed fermion module imply $0\le\mu_4\le6$, uniformly in internal color. Therefore

$$
\boxed{
\ell_1\ge(b-10)_+,
\qquad
\mathcal C_9(\eta)
=\ell_1(\ell_1+7)+\ell_2(\ell_2+5)
\ge(b-10)_+\bigl((b-10)_++7\bigr).
}
\tag{9}
$$

The low-total-orbit subspace excluded by (9) is exactly absent, without an energy hypothesis. Both exchange and sign restrictions only reduce this coefficient space.

For mass-normalized Jacobi coordinates $y,z$, let $\rho^2=|y|^2+|z|^2$. The linear map from their momenta to the simultaneous angular two-form has squared operator norm at most $\rho^2$: its nonzero inertia eigenvalues are sums of two Gram eigenvalues, each bounded by their total trace. The corresponding vector-field quadratic-form inequality is

$$
\sum_{i<j}\|L_{ij}^{\rm center}f\|^2
\le\int \rho^2\bigl(|\nabla_yf|^2+|\nabla_zf|^2\bigr).
$$

Thus on $\rho\asymp R$, equation (9) gives $T_{\rm center}\ge c b^2R^{-2}$ for sufficiently large $b$.

Also $q_2[f]\ge\tau_{211,\lambda,\chi}\|f\|^2$ on the entire admitted scalar coefficient space: dilating both center coordinates sends its center kinetic energy to zero without changing its internal form or angular label. Using (5), the exact slow form consequently satisfies

$$
\boxed{
q_s[f]=q_2[f]+T_{\rm center}[f]
\ge\tau\|f\|^2+c b^2R^{-2}\|f\|^2.
}
\tag{10}
$$

The estimate retains the full internal form domain. In particular, it does not confine the internal energy to a finite band.

## Small second-row surplus

Although (9) already suffices for (10), the second inequality involving $\ell_2$ in (8) gives a useful additional internal surplus. Let $M$ be the fixed downward shift in the [all-color SU(2) comparison](su4-quantum-internal-lower.md#downward-shift-of-the-internal-label). Then every such channel satisfies

$$
\boxed{
e_2(\mu;\text{any color})\ge
F\bigl((a-4)_+,(b-4-M)_+,(b-4-M-\ell_2)_+\bigr).
}
\tag{11}
$$

For $\ell_2\le b/2$, sufficiently large $b$ gives

$$
e_2(\mu)\ge\tau+c(ab)^{2/3},
\tag{12}
$$

with an absolute $c>0$ and no restriction on $a/b$. To check this without an internal first-row cutoff, compare the right side of (11) with $F(a,b,b/4)$, incurring only $C\Omega$ from the fixed shifts. Along $0\le t\le b/4$, the SU(2) frequency estimate gives

$$
\partial_3F(a,b,t)\ge\partial_2F(a,b,t)
\ge2^{1/3}a^{2/3}(b+t)^{-1/3}
\ge c a^{2/3}b^{-1/3}.
$$

Integrating supplies a positive multiple of $(ab)^{2/3}$, whereas the quantum and threshold remainder is $O(\Omega)$ and $\Omega/(ab)^{2/3}=O(b^{-1})$.

For a rectangle and $\ell_2\le\theta k$, $0\le\theta<1$, the sharper leading surplus is $[F(1,1,1-\theta)-3\,2^{-2/3}]k^{4/3}$. It is strictly positive. This second-row surplus is supplementary; the first-row barrier (9) already handles every admitted vacuum channel.

## Intrinsic product tube

Use the globally covariant unordered-flag slice constructed in [qualitative channel extraction](su4-qualitative-channel-extraction.md#covariant-scalar-stratum). In physical coordinates write

$$
X=c+Z+Y,
\qquad Z_i\in\mathfrak{su}(2),
\qquad Y_i\in\mathfrak n,
$$

where $c$ is scalar on blocks of sizes $(2,1,1)$ and

$$
\sum_i(c_{\alpha i}-c_{\beta i})Y_i^{\alpha\beta}=0.
\tag{13}
$$

On the fixed product tube assume

$$
\rho\asymp R,
\qquad |c_\alpha-c_\beta|\ge gR,
\qquad |Z|\le\delta R,
\qquad |Y|\le\delta R.
\tag{14}
$$

The base includes the center annulus, its fixed shape restriction, and the internal boundary. The fast fiber has its own boundary over that base. This support convention ensures that a fiber projection preserves the local Dirichlet domain; a sharp ambient-radius annulus alone would not have that property.

The normal frame in (13) depends only on centers. Consequently the transpose orbit–slice differential gives $p_Zf=\xi_{s,Z}$ exactly, just as in the [intrinsic kinetic calculation](intrinsic-tube-kinetic-comparison.md). Cauchy completion in the center, transverse, and longitudinal ambient gradient components gives, on $|Y|\le2L$,

$$
T_X[v]\ge T_Z[v]+(1-\epsilon)T_c[v]
+\left(1-C_g\frac{L^2}{\epsilon R^2}\right)T_f[v]
-C_gR^{-2}\|v\|^2.
\tag{15}
$$

The longitudinal square is retained in this completion, including the exact gauge-spin contribution. No internal kinetic loss of order $\delta$ occurs. The exact positive tubular density has first derivatives $O_g(R^{-1})$ and second derivatives $O_g(R^{-2})$; integration by parts after the kinetic completion therefore costs only $C_gR^{-2}$. Even a possible linear transverse term in that density obeys these bounds. Local transverse frames are summed before imposing an angular label, so no noninvariant frame cutoff is assigned the original type.

## Occupied internal comparison

At scalar centers the five complex cross-block color planes give eighty real fast bosons and one hundred sixty real fast fermions. The direct scalar fast Hamiltonian is a sum of supersymmetric oscillators,

$$
H_f^0=\sum_{\alpha<\beta}\omega_{\alpha\beta}N_{\alpha\beta},
\qquad
g_0R\le\omega_{\alpha\beta}\le C_gR,
\qquad
N=\sum_{\alpha<\beta}N_{\alpha\beta}.
\tag{16}
$$

It has the unique even neutral vacuum $P_0$, with $N\ge1-P_0$, and

$$
T_f+V_0\le C_gR(N+1).
\tag{17}
$$

Central neutrality is retained. Unlike the two-block case, it does not force every occupation to be even: three root charges can sum to zero. Nothing below uses an even-occupation assertion.

At fixed total occupation $N=j$, bosonic creation operators transform inside a vector representation and fermionic creation operators inside a spinor representation. Their equivariant creation map embeds the occupation bundle into the scalar vacuum bundle tensored with a fixed representation whose first orthogonal coordinate is at most $Cj$. The center-dependent positive-frequency projectors are equivariant; they select subbundles and do not enlarge this bound. The two center Clifford modules add only a fixed shift. The two-vector orbital representation then gives the necessary internal inequalities

$$
\mu_1\ge(a-C(j+1))_+,
\qquad
\mu_2\ge(b-C(j+1))_+.
\tag{18}
$$

Equivalently these inequalities follow by restricting at a generic two-center-vector point to Spin(7), using the two interlacing steps, and bounding the finite occupation fiber there. Degenerate center Gram shapes impose additional stabilizer conditions and do not weaken (18). The occupation operator commutes with the internal form and with the global ordinary action.

Apply the color-uniform shifted SU(2) lower bound. If $j+1$ is smaller than a fixed fraction of $b$, integrate the derivatives of $F(a,b,0)$ along the downward shifts in (18). Their magnitude is at most $C\Omega$ per shifted coordinate. If $j+1$ is larger, use ungauged internal nonnegativity and $F_4\le Cb\Omega$. This proves, for all internal color representations and all occupations,

$$
q_2\big|_{N=j}\ge F_4-C\Omega(j+1).
$$

At $j=0$ the coefficient is a physical scalar-vacuum channel, so the stronger exact bound is $q_2\ge\tau_{211}\ge\tau$. For $j\ge1$, use (1) and $j+1\le2j$. Therefore the full occupied comparison is

$$
\boxed{q_2[v]\ge\tau\|v\|^2-C\Omega\langle N\rangle_v.}
\tag{19}
$$

No bound on the admitted internal first row or color Casimir is required. Auxiliary oscillator projections are applied after zero extension in the fast variable; they are used for comparison and need not preserve the tube's fast boundary.

## Actual complementary gap

The multiblock cubic term must be included. Set

$$
A=[Z,Z],\qquad L_{c+Z}Y=[c+Z,Y]+[Y,c+Z],
\qquad Q_0=\Pi_0[Y,Y],\quad Q_n=\Pi_{\mathfrak n}[Y,Y].
$$

The exact orthogonal color decomposition is

$$
V_4(X)=\tfrac12\|A+Q_0\|^2
+\tfrac12\|L_{c+Z}Y+Q_n\|^2.
\tag{20}
$$

Young's inequality in the first square costs $C\epsilon^{-1}|Y|^4$. The scalar linear part of the second square has size comparable with $R|Y|$, and its internal correction is at most $C|Z||Y|$. Its extra cubic contraction with $Q_n$ has magnitude at most $C_gR|Y|^3$. On $|Y|\le2L$ this yields

$$
V_4\ge(1-\epsilon)V_Z+
\left(1-C_g\delta-C_g\frac LR-C_g\frac{L^2}{\epsilon R^2}\right)V_0.
\tag{21}
$$

The $L/R$ loss is the additional three-block contribution. Setting it to zero by a symmetric-pair identity would be incorrect.

The Yukawa splitting is

$$
V_F=F_Z+F_0+F_{Z,f}+F_Y,
\qquad \|F_{Z,f}\|+\|F_Z\|\le C|Z|,
\qquad \|F_Y\|\le C|Y|.
$$

Combining (15), (17), and (21), with $\eta=C_gL^2/(\epsilon R^2)$, gives the actual unprojected form inequality

$$
\begin{aligned}
q_4[v]\ge{}&(1-\epsilon)q_2[v]+(1-\epsilon)T_c[v]
+g_0R\langle N\rangle_v\\
&-C_g(\delta+\eta+L/R)R
\bigl(\langle N\rangle_v+\|v\|^2\bigr)
-C_g(\epsilon\delta R+L+R^{-2})\|v\|^2.
\end{aligned}
\tag{22}
$$

Let $P$ be the compactly cut covariant rank-one projection constructed below, and $Q=1-P$. It satisfies $\|P-P_0\|\le C_g\delta+C_{g,M'}R^{-M'}$ for any prescribed finite $M'$. For $u\in Q$, use invariant fast cutoffs $\theta_0^2+\theta_1^2=1$ at radius $L$. The scalar vacuum has a Gaussian tail at that radius, so

$$
\|P_0\theta_0u\|
\le\left(C_g\delta+C_{g,M'}R^{-M'}+C_ge^{-c_gRL^2}\right)\|u\|.
\tag{23}
$$

Thus the inner vector has $\langle N\rangle\ge\|\theta_0u\|^2-\sigma^2\|u\|^2$, where $\sigma$ is the coefficient in (23) and can be made a sufficiently small fixed number. The cut vector need not itself be orthogonal to $P$.

Choose

$$
\epsilon=\frac{\alpha R}{\tau+R},
\qquad L=\frac{M\sqrt{\tau+R}}R.
\tag{24}
$$

Then $\epsilon\tau\le\alpha R$, $L^{-2}\le R/M^2$, $RL^2\ge M^2$, and

$$
\eta\le\frac{C_gM^2}{\alpha}\frac{(\tau+R)^2}{R^5}.
$$

First fix small $\delta,\alpha$, then large $M$, and finally the constants in

$$
R\ge K_g\Omega,
\qquad R^5\ge K_g(\tau+R)^2,
\qquad R\ge R_{0,g}.
\tag{25}
$$

These conditions also make $L/R$ small; the cubic correction imposes no stronger scale. Inserting (19) in (22) and using (23) gives an inner lower bound $\tau+c_gR$, with a small leakage cost proportional to $R\|u\|^2$.

For the outer fast piece, the normal condition gives

$$
\|L_cY\|\ge c_gR|Y|,
\qquad
\|L_{c+Z}Y+Q_n\|\ge c'_gR|Y|
$$

after fixing the small tube widths. Thus $V_4\ge c_gR^2|Y|^2$ throughout the tube, including the cubic term. Since $V_F\ge-C_gR$, the support $|Y|\ge L$ has lower bound $c_gM^2(\tau+R)-C_gR\ge\tau+c_gR$. The fast IMS cost is $C_gL^{-2}\le C_gR/M^2$. The same order of constants absorbs this cost and the leakage in (23). Consequently

$$
\boxed{QH_4Q\ge\tau+c_gR}
\tag{26}
$$

as an actual closed Dirichlet form compression in the original ordinary sector, whenever (25) holds.

## Covariant retained charge

For completeness, the multiple-center retained estimate is derived here rather than importing the symmetric-pair statement without its cancellation argument. Write normalized slow coordinates as $\beta=\gamma+W$, where $W=Z/R$ is the internal $9$-by-$3$ SU(2) matrix. Let $P_v(\beta)$ be the exact neutral kernel of the frozen charge on the intrinsic normal fiber, whose construction is in [the qualitative note](su4-qualitative-channel-extraction.md#finite-fast-oscillator). Define

$$
A(\beta)=\int_{S^{15}}P_v(\beta)\,d\sigma(v),
\qquad
P_{\rm cov}(\beta)=\mathbf1_{(1/2,\infty)}(A(\beta)).
\tag{27}
$$

On the fixed small tube this is a smooth even rank-one projection. Averaging over the spinor sphere makes it exactly Spin(9)-equivariant, and its construction also preserves residual gauge, singleton exchange, and canonical conjugation. Its unit section is obtained by projecting the scalar reference vacuum and taking positive normalization. This is one common covariant line, not a claim that a fixed $P_v$ is itself Spin(9)-equivariant or that all fast charges have a common kernel off the commuting locus.

When $W$ commutes, diagonalize it inside SU(2). Each of the five cross-block root planes has an actual separation vector $\lambda_\ell$. The intrinsic normal plane for that root is perpendicular to its corresponding scalar block separation $e_{\alpha\beta}$. The linear map from this plane to $\lambda_\ell^\perp$, including its positive constant half-density, gives the ordinary root oscillator. The product of its even vacua is annihilated by every frozen charge. Hence all $P_v$ coincide there.

For a $C^2$ Banach-valued map vanishing on rank-one $9$-by-$3$ matrices, the singular-value argument in [covariant fast moment](covariant-fast-moment.md#elementary-commutator-estimate) bounds the map by the norm of the two-by-two minors. Applied uniformly in the two normalized center vectors and in $v$, it gives

$$
\|P_{\rm cov}-P_v\|_{L^2_f\to\mathcal W^j_f}
\le C_{g,j}\left(\sum_{i<l}|[W_i,W_l]|^2\right)^{1/2}
\tag{28}
$$

for every prescribed finite oscillator order. All required center and internal derivatives are uniformly bounded on the fixed normalized shape set. This uses only the SU(2) internal minors; the number of external roots changes constants, not the argument.

Let $\mathcal A_v(\gamma,W)$ be the complete order-one dimensionless diagonal charge coefficient: it includes the quadratic-fast potential, orbit-spin term, leading half-density term, moving-normal-frame vector field, and Berry coefficient. The frozen charge has zero diagonal by fast fermion parity. The additional three-block term $\theta_f\Pi_{\mathfrak n}[t,t]$ and the extra orbit term $\theta_f\Pi_{\mathfrak n}[u,t]p_t$ also have odd fast fermion degree and zero diagonal. They therefore create no new retained order-one term.

We verify $\mathcal A_v=0$ at every commuting $W$.

* Rootwise Gaussian covariance is a symmetric spatial matrix times the color identity. Different roots have no cross covariance. Consequently $\langle[t_i,t_j]\rangle_f=0$ in every color.
* The real mixed slow-fast orbit-spin contraction cancels the fixed-frame logarithmic density derivative root by root. For a diagonal slow color, the imaginary contraction is proportional to $\operatorname{Tr}_{\ell}J_\ell=0$. An off-diagonal internal color mixes distinct roots and has zero diagonal-root trace. Purely fast orbit-spin terms are odd in fast fermions.
* The product root section has zero Berry form as the root separation vectors vary. Its overlap with the scalar reference is positive on the chosen tube. Internal diagonalization adds zero Berry expectation because root vacua have zero color charge. At a nonzero commuting $W=u\otimes h$, the normal space to the rank-one locus is $u^\perp\otimes h^\perp$; the internal U(1) stabilizer has no fixed covector there. Equivariance therefore makes the Berry form vanish also in normal internal directions. The scalar point is covered by the accepted vacuum phase calculation.
* For each root let $e=e_{\alpha\beta}$ be the moving scalar normal and decompose its actual separation as $\lambda_{\ell,e}e+\lambda_{\ell,T}$. A center derivative with index $a_0$ contributes the fast linear vector field

    $$
    V_{a_0,\ell}(t)=-\omega_{a_0,\ell}t
    -\frac{\lambda_{\ell,T}}{\lambda_{\ell,e}}
    \bigl((\partial_{a_0}e)\cdot t\bigr).
    $$

    Its divergence on the two real color components is $-2\lambda_{\ell,T}\cdot\partial_{a_0}e/\lambda_{\ell,e}$. Its Gaussian matrix element is $i/2$ times that divergence. The moving-frame derivative of the root density factor $|\lambda_{\ell,e}|^2$ is the opposite $2\lambda_{\ell,T}\cdot\partial_{a_0}e/\lambda_{\ell,e}$. Thus the vector-field and half-density terms cancel. This computation is made independently for each outer block pair; the three scalar normal directions need not coincide.

These statements include every leading diagonal term of the exact normal-coordinate charge. Thus $\mathcal A_v$ is a smooth finite slow-Clifford-valued map vanishing on rank-one $W$. The same minors estimate as (28) gives $\|\mathcal A_v\|\le C_g\|[W,W]\|$.

Let $Jf$ be the isometric embedding through the covariant section, with an invariant fast cutoff supported in the fixed tube and fiberwise normalization. Its remote cutoff errors are smaller than any prescribed power of $R^{-1}$ by finite-order oscillator moment estimates. Put

$$
\mathcal C(Z)^*\mathcal C(Z)=\sum_{i<j}|[Z_i,Z_j]|^2,
$$

and let $S_v$ be the full physical internal SU(2)-plus-two-center charge. Scaling the preceding coefficient bounds gives

$$
\begin{aligned}
\|J^*Q_vJf-S_vf\|
&\le C_gR^{-3}\bigl(\|\mathcal C(Z)f\|+\|\nabla_{Z,c}f\|\bigr)
+C_gR^{-5/2}\|f\|,\\
\|(1-P)Q_vJf\|^2
&\le C_gR^{-3}\bigl(\|\mathcal C(Z)f\|^2+\|\nabla_{Z,c}f\|^2\bigr)
+C_gR^{-2}\|f\|^2.
\end{aligned}
\tag{29}
$$

In particular, the physical leading fast defect in (28) is $R^{-3/2}\mathcal C(Z)$, not $|Z|R^{-1/2}$. The diagonal is smaller by another factor $R^{-3/2}$ because its leading odd part vanishes. The first surviving slow derivative correction has coefficient $O_g(R^{-3})$: the inverse normal differential changes the slow-to-slow block first at quadratic order in $Y/R$. All other smaller fast matrix elements have size at most $C_gR^{-5/2}$ after fast derivatives are moved onto the section.

The vacuum angular support in (8) has $\mu_2\ge b-4$. The established SU(2) confinement and Yukawa absorption therefore give, for sufficiently large $b$,

$$
\|\mathcal C(Z)f\|^2+\|\nabla_{Z,c}f\|^2\le Cq_s[f]
\tag{30}
$$

with one constant independent of every other row. Consequently

$$
q_4[Jf]\ge(1-C_gR^{-3})q_s[f]-C_gR^{-2}\|f\|^2,
\qquad
\|(1-P)Q_vJf\|^2\le C_gR^{-3}q_s[f]+C_gR^{-2}\|f\|^2.
\tag{31}
$$

The complementary raw output estimate also extends directly. The transverse lower bound used after (24) implies $|Y|^4\le C_gV_4$, and

$$
[Z,Z]=\Pi_0[X,X]-\Pi_0[Y,Y]
$$

then gives $\|[Z,Z]\|^2\le C_gV_4(X)$. The global raw gradient bound on this fixed tube controls $\|\nabla u\|^2+\|\mathcal C(Z)u\|^2$ by $C_g(q_4[u]+R\|u\|^2)$. Applying (28) and integrating fast derivatives onto the covariant bra yields

$$
\boxed{
\|P Q_v u\|\le C_g\bigl(R^{-3/2}q_4[u]^{1/2}+R^{-1}\|u\|\bigr),
\qquad u\in\ker P.
}
\tag{32}
$$

No complementary output angular sector is prescribed. At each fixed $R$, the cut rank-one projection has a smooth compact fast kernel with bounded first base derivatives and preserves the slow support. It therefore preserves the local minimal charge domain by the same $H^1_0$ approximation argument as [the intrinsic domain proof](intrinsic-tube-kinetic-comparison.md#fixed-radius-domain-preservation). These are actual charge-form statements on the product tube.

## Actual Schur form

Use one physical charge with input restricted to the original ordinary sector and unrestricted physical output. The [rectangular charge-map identity](supersymmetric-schur-identity.md#restricted-input-and-unrestricted-output) applies to (26), (31), and (32). Set

$$
h=1+\frac{\tau}{c_gR}.
$$

It gives, for the retained coefficient,

$$
\mathfrak f_{\lambda,\tau}[f]
\ge(1-C_gR^{-3}h)q_s[f]
-\tau\|f\|^2-C_ghR^{-2}\|f\|^2.
\tag{33}
$$

Let $d[f]=q_s[f]-\tau\|f\|^2$. By (10), $d[f]\ge c b^2R^{-2}\|f\|^2$. The scalar loss in (33) is bounded by

$$
C_g\bigl(R^{-2}+\tau R^{-3}+\tau^2R^{-4}\bigr)\|f\|^2.
\tag{34}
$$

For $b$ above a fixed cutoff, $\Omega\asymp a^{2/3}b^{-1/3}$ and $\tau\le Cb\Omega$. If $R\ge\varepsilon_0s^{2/3}$, then, uniformly in all row ratios,

$$
\begin{aligned}
\frac\Omega R&\le C_{\varepsilon_0}b^{-1/3},\\
\frac{(\tau+R)^2}{R^5}&\le C_{\varepsilon_0}(b^{-2/3}+b^{-2}),\\
\frac{1+\tau/R+\tau^2/R^2}{b^2}
&\le C_{\varepsilon_0}(b^{-2}+b^{-4/3}+b^{-2/3}),\\
R^{-3}h&\longrightarrow0\quad\text{uniformly as }b\to\infty.
\end{aligned}
\tag{35}
$$

Thus (25) holds and (33) implies $\mathfrak f_{\lambda,\tau}[f]\ge\tfrac12d[f]$ after one fixed enlargement of $b_0$.

To recover the full norm, write $u=Jf+g$ and let $g_*(f)$ be the minimizing complementary vector. Exact square completion gives

$$
q_4[u]-\tau\|u\|^2
=\mathfrak f_{\lambda,\tau}[f]
+\|(QH_4Q-\tau)^{1/2}(g-g_*)\|^2,
$$

and the same charge-map bounds give

$$
\|g_*(f)\|^2
\le C_gh\bigl(R^{-4}q_s[f]+R^{-3}\|f\|^2\bigr).
\tag{36}
$$

Put $\omega_b(R)=\min\{R,b^2/R^2\}$. Since $\omega_b\le R$ and $\omega_b\|f\|^2\le Cd[f]$, equation (36) implies

$$
\omega_b(R)\|g_*(f)\|^2
\le C_gh(R^{-3}+\tau R^{-4})d[f]=o_b(1)d[f].
\tag{37}
$$

The largest extra quantity is $\tau^2/R^5$, already controlled in (35). Equations (26), (33), and (37), together with $\|g\|^2\le2\|g-g_*\|^2+2\|g_*\|^2$, prove the actual full-norm inequality (2).

## Four-singleton region

In a regular $1+1+1+1$ tube, all six root distances satisfy $gR\le r_{\alpha\beta}\le C_gR$. Define the bosonic oscillator number

$$
N_b=\sum_{\alpha<\beta}
\left[\frac{-\Delta_{Y_{\alpha\beta}}+r_{\alpha\beta}^2|Y_{\alpha\beta}|^2}
{2r_{\alpha\beta}}-8\right].
\tag{38}
$$

This is a comparison operator on the full fast plane after zero extension, not a replacement Hamiltonian. The three relative center vectors span at most a three-plane. Its pointwise fixer contains Spin(6); every root-normal spatial factor restricts as $6\oplus1\oplus1$. Degree $j$ bosonic creation space therefore has first Spin(6) coordinate at most $j$. The full fifteen-color Clifford module contributes at most thirty.

On the other hand successive interlacing through Spin(9), Spin(8), Spin(7), Spin(6) gives, for every restricted component,

$$
\zeta_1\ge\nu_2\ge\mu_3\ge\lambda_4=b.
$$

Frobenius reciprocity at the center orbit consequently gives the exact occupation restriction

$$
\boxed{N_b\ge(b-30)_+.}
\tag{39}
$$

Collinear and coplanar centers cause no loss: choose any containing three-plane, whose Spin(6) is contained in their larger stabilizer. Thus no lower bound on center Gram rank or extra angular cutoff is required.

The actual normal geometry gives $T_f\le T_X+C_gR^{-2}$ after exact density flattening. The full commutator is $L_cY+[Y,Y]$, with $\|L_cY\|\ge c_gR|Y|$ on the normal plane; the quadratic term is absorbed on the fixed small tube. Hence $V_4\ge c_gR^2|Y|^2$. Since $V_F\ge-C_gR$, equations (38)–(39) imply

$$
\langle N_b\rangle_u\le C_g\bigl(R^{-1}q_4[u]+\|u\|^2\bigr),
\qquad
q_4[u]\ge R\left[\frac{(b-30)_+}{C_g}-1\right]\|u\|^2.
\tag{40}
$$

For large $b$ the last bound is $c_gbR$. Equations (1) and (35) give $\tau/(bR)\le C_{\varepsilon_0}b^{-1/3}$. Increasing $b_0$ proves (4), uniformly over all fast occupations and all angular ratios.

## Hierarchical cover and scope

Choose the normalized shape partition once, before increasing the angular label. Small invariant neighborhoods of the compact $3+1$ and $2+2$ scalar strata are selected first. Removing smaller versions leaves a compact $2+1+1$ scalar subset with positive center gap $g_3$. A sufficiently thin fixed tube around it supports all estimates above. Removing a smaller such tube leaves a compact four-singleton subset with another positive gap $g_4$. All cutoffs may be invariant under physical rotations, gauge, equal-block permutations, and canonical conjugation.

Every center collision of $2+1+1$ lies in a coarser region: merging its two singletons gives $2+2$, while merging one singleton with the double block gives $3+1$. Constants may depend on the fixed widths, but no estimate with $g_3\downarrow0$ or $g_4\downarrow0$ is required. Nested internal configurations remain in the full internal coefficient domain of the coarser region. Center annuli in the $2+1+1$ part are chosen over the slow base so that the retained projection preserves their enlarged product domain.

The physical IMS cost of this bounded-overlap localization is $C/R^2$. Equations (2) and (4) absorb it once $b_0$ is large, because $\min\{R,b^2/R^2\}/R^{-2}=\min\{R^3,b^2\}$ is uniformly large in (3). The noncommuting residue has $V_4\ge cR^4$ and $V_F\ge-CR$, which exceeds $\tau\le Cs^{4/3}$ at this joining scale for large $b$.

Thus these pieces cause no remaining obstruction to uniform SU(4) ordinary threshold gluing at $R\ge\varepsilon_0(\lambda_1+\lambda_2)^{2/3}$ and fixed sufficiently large $\lambda_4$. Completing a global theorem still requires the actual $3+1$ and $2+2$ retained and complementary estimates, plus the supported core. Exact superspin restoration is also a separate step; ordinary covariance alone is not asserted to preserve a nonlocal normalized-charge projector. No claim about spectrum above threshold or positive eigenvalue existence follows from this note.
