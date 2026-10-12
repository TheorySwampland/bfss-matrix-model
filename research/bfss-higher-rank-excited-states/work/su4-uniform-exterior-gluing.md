# SU(4) uniform exterior gluing

Date: 2026-10-12. Status: new complete ordinary and exact positive-superspin global deduction, pending independent review. The unit [ENTRY.md](../ENTRY.md) and current [STATUS.md](../STATUS.md) were read. The argument uses growing-energy estimates on every proper partition; fixed-energy qualitative extraction alone is not a uniform exterior theorem.

## Result

There is a finite constant $K_4$ such that every dominant Spin(9) label

$$
\lambda=(n,b,m,r),\qquad n\ge b\ge m\ge r\ge K_4,
\tag{1}
$$

on either weight lattice, and either canonical color-conjugation sign $\chi$, has the following property. Let $H$ be its ordinary signed restriction or its exact positive-superspin signed restriction, and let $\tau=\inf\sigma_{\rm ess}(H)$ be that restriction's own exact threshold. Then

$$
\boxed{
\inf\sigma(H)=\tau,\qquad
\sigma(H)\cap(-\infty,\tau)=\varnothing,\qquad
\ker(H-\tau)=\{0\}.
}
\tag{2}
$$

There is no assumption on a row ratio or gap. Rectangles and compact positive-fourth-row cones are included. The cutoff is finite but not numerically optimized. The result does not exclude point spectrum above $\tau$ and does not decide the original all-rank assertion.

The proof first treats ordinary sectors. The final section performs the separate finite Clifford-orbit restoration of each exact superspin threshold; an ordinary constituent bound alone would not supply that conclusion.

## Exact threshold and scale

Put

$$
N=n+b,\qquad
F_4=3\left(\frac{mr}{2}\right)^{2/3},\qquad
\Omega_4=\frac{(1+m)^{2/3}}{(1+r)^{1/3}}.
\tag{3}
$$

The established [essential-threshold comparison](su4-qualitative-channel-extraction.md) gives

$$
|\tau-F_4|\le C\Omega_4,\qquad
F_4\asymp m^{2/3}r^{2/3},\qquad
\frac{\Omega_4}{F_4}\le\frac Cr
\tag{4}
$$

when $r$ exceeds a fixed constant. In particular $\tau\asymp F_4$ and $\tau\le CN^{4/3}$.

Let $\tau_{\mathcal P}$ be the bottom of the full physical decoupled channel, in the same ordinary label and sign, for

$$
\mathcal P\in\{3+1,2+2,2+1+1,1+1+1+1\}.
$$

The [ordinary variational channel lift](su4-211-uniform-channel.md) supplies the converse to the qualitative lower extraction:

$$
\boxed{\tau=\min_{\mathcal P}\tau_{\mathcal P}.}
\tag{5}
$$

Only $\tau\le\tau_{\mathcal P}$ is needed in the local retained comparisons. To prove it, first approximate an arbitrary admitted internal channel coefficient by a compact graph-core vector, then dilate its free Jacobi radii. The compact scalar fast lift preserves the genuine ordinary action, sign, and equal-block permutation condition, while its errors vanish at fixed internal core. Taking the graph approximation after the dilation proves the inequality on the full internal domains. No internal bound-state expansion is required.

The [three-plus-one comparison](su4-31-uniform-channel.md) also proves

$$
\tau_{3+1}=\tau_{2+1+1}
\qquad\text{if }r\ge K_0+2,
\tag{6}
$$

where $K_0$ is the SU(3) fixed-third-row nonbinding cutoff. Every admitted internal SU(3) label $\nu$ has $\nu_3\ge r-2$. Thus the SU(3) theorem applies to every admitted internal type, including its continuous spectral subspace. Associative angular recoupling identifies the infimum of its breakup channels with the $2+1+1$ infimum. Equation (6) concerns bottoms; it does not identify the full channel dynamics or replace the internal continuous spectrum by eigenvectors.

## Invariant geometry

Fix the hierarchical invariant cover from [qualitative channel extraction](su4-qualitative-channel-extraction.md#finite-invariant-cover). First take small disjoint neighborhoods of the two-center $3+1$ and $2+2$ strata. After removing smaller versions, the remaining three-center stratum has a positive normalized minimum gap; choose its $2+1+1$ tube. The remaining four-center stratum then has a positive normalized minimum gap. Add a set separated from the commuting locus.

All widths and gaps are fixed before an angular label is chosen. Choose the widths small enough for the estimates below, decreasing each finer tube after its inherited gap is known. Compactness leaves finitely many constants. No estimate uniform as a prescribed center gap tends to zero is needed.

On each channel piece use an annulus in the slow center radius $R$, which is comparable with the physical radius $\rho=|X|$. The slow base includes the full internal region $|B|<\delta R$, and the fast fibers have a fixed small boundary. Cut off the covariant fast section inside that boundary and normalize it exactly. The resulting projection $P=JJ^*$ preserves the physical minimal charge domain, compatible base support, ordinary label, and sign. The complementary compression is taken in the same ordinary input space.

The scalar shape and radius multipliers are invariant under color, Spin(9), and canonical conjugation. Their bounded-overlap IMS cost is at most $C_{\rm geom}R^{-2}$. Coordinate trivializations enter coefficient estimates only; they do not provide extra angular localization multipliers.

## Retained angular barrier

For the three channels having an internal block, write $q_s=q_{\rm int}+T_{\rm Jacobi}$. Here $q_{\rm int}$ is the actual physical SU(3) form, the sum of two actual physical SU(2) forms, or one actual physical SU(2) form. By (5), its admitted reducing sum has $q_{\rm int}\ge\tau$. The companion channel arguments give a fixed $a>0$ such that

$$
\boxed{
q_s[f]\ge\tau\|f\|^2
+a\min\{F_4,r^2/R^2\}\|f\|^2.
}
\tag{7}
$$

The mechanisms are separate.

* In $3+1$, a relative harmonic degree $\ell>\epsilon r$ gives the centrifugal term $cr^2/R^2$. For $\ell\le\epsilon r$, bounded fermionic shifts give internal rows at least the target rows minus $\ell+O(1)$. The all-color SU(3) lower comparison and

    $$
    F(a,u,v)\ge\frac3{2^{2/3}}[a(u+v)]^{2/3}
    $$

    give an internal lower bound at least $(1+g)F_4$ for fixed small $\epsilon$ and large $r$, uniformly over all row ratios. The unshifted factor is at least $2^{2/3}$ because $b\ge m\ge r$. The $O(\Omega_4)$ threshold error is smaller than this surplus. This bound holds on the entire internal form.

* In $2+2$, the tensor coadjoint comparison gives an internal surplus when $\ell\le\epsilon r$. Its zero-relative-orbit comparator is at least $2^{2/3}F_4$; a small relative orbit and bounded downward label shifts preserve a factor greater than one. Larger $\ell$ gives the centrifugal term. The [tensor channel note](su4-22-uniform-channel.md) includes arbitrary block orientations and every admitted internal color in the occupied estimate.

* In $2+1+1$, the two-vector orbital type is $\eta=(a,b,0,0)$. Every physical internal SU(2) type has fourth row at most $6$, and the two free fermion factors add at most $4$. The tensor-product eigenvalue inequality gives $a\ge r-10$. Thus low total external orbital type is absent, and $T_{\rm Jacobi}\ge cr^2/R^2$ on an annulus.

For later threshold restoration one can retain most of the internal energy. On $3+1$ and $2+2$, take a small fixed $a$, put $B_R=a\min\{F_4,r^2/R^2\}$, and use the high/low-orbit decomposition to obtain

$$
q_s\ge(1-\theta_R)q_{\rm int}+\theta_R\tau+B_R,\qquad
0\le\theta_R=\frac{B_R}{gF_4}\le\frac12.
\tag{8}
$$

On $2+1+1$ one can take $\theta_R=0$ and $B_R=cr^2/R^2$. These are inequalities on raw localized coefficients, before any nonlocal superspin projection.

## Actual fast complement

Let $\mathcal N$ denote scalar total fast occupation. The occupied internal comparisons from the companion notes have the uniform form

$$
q_{\rm int}[v]\ge\tau\|v\|^2
-C\Omega_4\langle v,\mathcal N v\rangle.
\tag{9}
$$

The scalar vacuum retains its exact physical channel lower bound. Occupied levels use all-color internal lower estimates and angular shifts of size $C(\mathcal N+1)$; since $\mathcal N\ge1$ there, an additive $C\Omega_4$ is absorbed into $C\Omega_4\mathcal N$. In $2+2$ this is an estimate for the sum of both internal energies, rather than a sharp bound on one selected block.

The scalar fast Hamiltonian satisfies $H_f^0\ge cR\mathcal N$ and $\mathcal N\ge1-P_0$. A stronger even occupation gap is not presumed for a multiblock channel. The compactly cut averaged covariant line satisfies $\|P-P_0\|\le C\delta+O(R^{-M})$ for every fixed required $M$.

The exact normal-coordinate kinetic comparison retains coefficient one on the full internal kinetic form. Young's inequality is applied only to the internal potential and fast errors. In a three-block channel the extra off-block term $\Pi_{\mathfrak n}[Y,Y]$ gives another $C\varepsilon^{-1}|Y|^4$ loss. On $|Y|\le2L$, the resulting error scales are

$$
\varepsilon\tau,\qquad
\frac{L^2}{\varepsilon R^2}R(\mathcal N+1),\qquad
\delta R(\mathcal N+1),\qquad L+R^{-2}.
$$

Choose

$$
\varepsilon=\frac{aR}{\tau+R},\qquad
L=\frac{M\sqrt{\tau+R}}R.
\tag{10}
$$

First fix the small tube widths and small $a$, then large $M$, and then the constants in the scale conditions below. The scalar Gaussian controls the loss of $P$-orthogonality under this fast cutoff. Its outer part has $V_4\ge cR^2|Y|^2$, which dominates $\tau+R$ at the chosen $L$. The fast IMS error is at most $CL^{-2}\le CR/M^2$. Inserting (9) and summing both pieces proves the actual complementary form bound

$$
\boxed{QH_4Q\ge\tau+cR}
\tag{11}
$$

provided

$$
R\ge C\Omega_4,\qquad
R^5\ge C(\tau+R)^2,\qquad
R\ge R_{\rm geom}.
\tag{12}
$$

This is the physical compression on the compatible Dirichlet tube. The [three-plus-one](su4-31-uniform-channel.md), [two-plus-two](su4-22-uniform-channel.md), and [two-plus-one-plus-one](su4-211-uniform-channel.md) notes supply the exact potential, occupation, projection, and domain constructions.

## Retained charge and Schur form

Construct the equivariant covariant line as the spectral line near one of the averaged neutral one-charge projections. It need not be a common kernel away from commuting internal tuples. On that commuting locus it equals the root-product vacuum, and the full leading retained coefficient vanishes after Berry, orbit-spin, exact density, and moving-frame terms are combined.

The [smooth commuting-variety lemma](su4-commuting-variety-control.md) gives linear commutator control also for the SU(3) internal block. It avoids the square-root loss from using only the distance to the commuting locus. In physical variables the charge estimates are

$$
\begin{aligned}
\|(J^*Q_\alpha J-S_\alpha)f\|
&\le CR^{-3}\bigl(\|[B,B]f\|+\|\nabla f\|\bigr)
 +CR^{-5/2}\|f\|,\\
\|Q Q_\alpha Jf\|^2
&\le CR^{-3}\bigl(\|[B,B]f\|^2+\|\nabla f\|^2\bigr)
 +CR^{-2}\|f\|^2.
\end{aligned}
\tag{13}
$$

For two internal blocks, $[B,B]$ includes both blocks. Global internal radial confinement is unnecessary: on the actual tube, $\|V_{F,\rm int}\|\le CR$, so

$$
\|[B,B]f\|^2+\|\nabla f\|^2
\le Cq_s[f]+CR\|f\|^2.
\tag{14}
$$

The extra term gives exactly the allowed scalar powers in (13). The complementary raw extraction estimate is

$$
\|P Q_\alpha g\|
\le C\bigl(R^{-3/2}q_H[g]^{1/2}+R^{-1}\|g\|\bigr).
\tag{15}
$$

Its internal commutator multiplier is controlled by the full potential and $\|V_F\|\le CR$ on the tube. Constants in (13)–(15) depend on fixed geometry and rank, not on an internal spectral window or color Casimir.

Use the [restricted-input, unrestricted-output Schur identity](supersymmetric-schur-identity.md#restricted-input-and-unrestricted-output): the physical charge input is the original ordinary sector, its output is unrestricted, and the complementary inverse stays in the input sector. At $E=\tau$, put $h_R=1+\tau/(cR)$. Equations (11), (13)–(15) give

$$
\boxed{
\mathfrak f_\tau[f]\ge
(1-Ch_RR^{-3})q_s[f]-\tau\|f\|^2
-Ch_RR^{-2}\|f\|^2.
}
\tag{16}
$$

The scalar loss after subtracting the threshold is at most

$$
C\left(R^{-2}+\tau R^{-3}+\tau^2R^{-4}\right)\|f\|^2.
\tag{17}
$$

There is only one factor $1+\tau/R$ in (16). The complete slow graph, including center derivatives, is retained.

## Joining scale and absorption

The [root-weighted core](su4-root-weighted-core.md) supplies fixed $\delta_0,N_0>0$ such that

$$
q_H[u]-\tau\|u\|^2
\ge\frac{N^2}{16}\int\rho^{-2}|u|^2,\qquad
\operatorname{supp}u\subset\{\rho\le\delta_0N^{2/3}\},\quad N\ge N_0.
\tag{18}
$$

Choose fixed $\epsilon_0>0$ small enough that doubled core and annular comparability constants fit inside (18), and set

$$
R_N=\epsilon_0N^{2/3}.
\tag{19}
$$

For every exterior annulus $R\ge a_0R_N$, uniformly over all row ratios,

$$
\frac{\Omega_4}{R}\le C_{\epsilon_0}r^{-1/3},\qquad
\frac{(\tau+R)^2}{R^5}\le C_{\epsilon_0}N^{-2/3},\qquad
\frac{r^2}{F_4R^2}\le C_{\epsilon_0}r^{-2/3}.
\tag{20}
$$

The first uses $m\le N$, the second uses $\tau\le CN^{4/3}$, and the third uses $m\ge r$ and $N\ge r$. A sufficiently large fixed cutoff on $r$ therefore makes (12) valid and selects the inverse-square branch in (7), up to fixed constants:

$$
d[f]:=q_s[f]-\tau\|f\|^2
\ge c\frac{r^2}{R^2}\|f\|^2.
\tag{21}
$$

The crucial all-ratio Schur estimate is

$$
\begin{aligned}
\frac{1+\tau/R+\tau^2/R^2}{r^2}
&\le C_{\epsilon_0}\left(r^{-2}+r^{-4/3}+r^{-2/3}\right),\\
h_RR^{-3}&\le C_{\epsilon_0}N^{-4/3}.
\end{aligned}
\tag{22}
$$

Indeed $\tau/R\le C_{\epsilon_0}r^{2/3}(m/N)^{2/3}\le C_{\epsilon_0}r^{2/3}$. Choose the fourth-row cutoff after the geometric constants and $\epsilon_0$ are fixed. Equations (16)–(22) imply

$$
\mathfrak f_\tau[f]\ge\tfrac12d[f]
\tag{23}
$$

on every exterior annulus. Only $r\ge K_4$ is required; $r$ need not grow with $n$ along a family.

## Recovering the full norm

Write $u=Jf+g$ and let $g_*(f)$ be the complementary minimizer. Exact square completion gives

$$
q_H[u]-\tau\|u\|^2
=\mathfrak f_\tau[f]
+\|(QH_4Q-\tau)^{1/2}(g-g_*)\|^2.
\tag{24}
$$

The charge bounds used in (16) also give

$$
\|g_*(f)\|^2
\le Ch_R\left(R^{-4}q_s[f]+R^{-3}\|f\|^2\right).
\tag{25}
$$

Set $\omega_r(R)=\min\{R,r^2/R^2\}$. Since $\omega_r(R)\le R$ and $\omega_r(R)\|f\|^2\le Cd[f]$, (25) yields

$$
\omega_r(R)\|g_*(f)\|^2
\le C\left(R^{-3}+\tau R^{-4}+\tau^2R^{-5}\right)d[f].
\tag{26}
$$

The coefficient is at most $C_{\epsilon_0}N^{-2/3}$ by (19), hence is as small as required when the fixed fourth-row cutoff is large. Combining (11), (21), and (23)–(26), using $\|g\|^2\le2\|g-g_*\|^2+2\|g_*\|^2$, proves

$$
\boxed{
q_H[u]-\tau\|u\|^2
\ge c\min\{R,r^2/R^2\}\|u\|^2,\qquad R\ge a_0R_N.
}
\tag{27}
$$

This holds on each of the three internal-block channel pieces, on the actual form domain, without an energy cutoff on $u$ or $f$.

## Remaining exterior region

On the fixed-gap four-singleton tube, three center vectors leave a Spin(6) stabilizer. Restriction of the target Spin(9) type forces a stabilizer weight at least $r-O(1)$, while occupation $\mathcal N$ carries at most $C(\mathcal N+1)$. The actual scalar oscillator and exact tube comparison give

$$
q_H[u]\ge crR\|u\|^2
\tag{28}
$$

once $r$ exceeds a fixed geometric cutoff. This is a full-operator estimate. Since $\tau\le Cr\Omega_4$, (20) makes its excess at least $c'rR$ after enlarging $K_4$.

Away from the fixed commuting neighborhood, normalized compactness gives

$$
q_H[u]\ge(c_{\rm geom}R^4-CR)\|u\|^2.
\tag{29}
$$

At and beyond (19), this exceeds $\tau$ by a positive multiple of $R^4$ after enlarging the cutoff. Nested collisions are included: an unresolved internal cluster stays in the full internal domain of its coarser channel, while a separation comparable with the outer radius lies in the finer stratum.

## Global form and threshold absence

Use the invariant radial and shape partition, with the core transition at $R_N$. The core margin (18) absorbs the $O(R_N^{-2})$ transition cost. On every internal-block exterior piece, (27) absorbs the IMS cost because

$$
\omega_r(R)R^2=\min\{R^3,r^2\}\ge c_{\epsilon_0}r^2,\qquad R\ge a_0R_N.
\tag{30}
$$

Increasing the one fixed cutoff $K_4$ makes (30) larger than every partition constant. The margins (28)–(29) absorb their costs as well. Apply the locally finite partition first on the compact physical form core and then pass by form closure.

The surviving local margins define a strictly positive invariant weight $w_\lambda(X)$ at every finite configuration. Truncate it above by one if needed. The resulting estimate is

$$
q_H[u]-\tau\|u\|^2
\ge\int w_\lambda(X)|u(X)|^2\,dX,\qquad w_\lambda(X)>0,
\tag{31}
$$

for every form vector in the prescribed ordinary sector. It excludes spectrum below $\tau$ and every nonzero threshold eigenvector. The established essential bottom therefore proves (2).

Only a fourth-row-sized exterior barrier is needed. The larger core scale is set by $n+b$, which improves the error ratios when the first rows grow while the fourth row stays fixed above the cutoff. The proof retains full internal SU(3) and tensor SU(2) domains, including their continuous spectra.

## Exact superspin restoration

After enlarging the same fixed cutoff, conclusion (2) also holds for the exact positive-superspin restriction with label $\kappa$ satisfying $\kappa_4\ge K_4$, on either lattice and with either sign. In this statement $\tau$ is that restriction's own exact threshold $\tau^W_{4,\kappa,\chi}$. The proof below establishes eigenvector absence first and then the spectral-bottom conclusion. It does not assert that a spatial localization or fast projection preserves superspin.

Let $\mathcal B_\kappa$ be the finite ordinary support of $F_{256}\otimes V_\kappa$, and put

$$
\tau_0=\min_{\lambda\in\mathcal B_\kappa}\tau^J_{4,\lambda,\chi},
\qquad
B=\max_{\lambda\in\mathcal B_\kappa}\tau^J_{4,\lambda,\chi},
\qquad
\Delta=\tau^W_{4,\kappa,\chi}-\tau_0.
\tag{32}
$$

Each ordinary constituent differs from $\kappa$ by at most two in every orthogonal coordinate. The exact Clifford decomposition and the threshold comparison imply

$$
\tau_0\le B\le\tau:=\tau^W_{4,\kappa,\chi},\qquad
0\le\Delta\le C\Omega_4(\kappa),\qquad
\tau_0,B,\tau\asymp F_4(\kappa).
\tag{33}
$$

For $B\le\tau$, view the fixed superspin multiplicity space inside each ordinary constituent: its essential bottom cannot be below the bottom of the entire ordinary sector. An exact superspin eigenvector generates a complete Clifford multiplet at its same energy. The ordinary conclusion therefore already excludes every such eigenvector with $E\le B$, including equality. A remaining candidate has

$$
B<E\le\tau,\qquad
E\asymp F_4(\kappa),\qquad
\delta_E:=\Delta/E\le C/\kappa_4.
\tag{34}
$$

All subsequent reasoning is a contradiction under (34).

For every proper channel, let $\Pi$ be its exact slow superspin/sign projector onto $(\kappa,\chi)$. The internal sum $H_{\rm int}$ strongly commutes with the channel charges, their normalization by the full channel Hamiltonian, and ordinary rotations. Thus it commutes with $\Pi$. The [exact-superspin channel insertion](su4-22-uniform-channel.md#exact-superspin-insertion-for-every-partition) gives

$$
H_{\rm int}\ge\tau\quad\hbox{on }\operatorname{Ran}\Pi.
\tag{35}
$$

This uses the internal energy itself: arbitrary admitted internal spectral packets can be lifted at every total energy greater than their internal energy, with exact superspin restored through the finite Clifford average. A positive physical energy cutoff controls its graph norm. It therefore yields $\tau\le I$ for every internal spectral energy $I$ admitted by the exact slow sector, including continuous internal spectra. An ordinary-only upper bound would not justify (35).

On the original ordinary support, $H_{\rm int}\ge\tau_0$ by (5). Since $\Pi$ also preserves that ordinary support,

$$
q_{\rm int}[f]\ge\tau\|f\|^2-\Delta\|(1-\Pi)f\|^2.
\tag{36}
$$

Use the bounded-shift version of (8) with $\tau_0$, common $F_4(\kappa)$, and $r=\kappa_4$. It is uniform over $\mathcal B_\kappa$. Substituting (36) yields

$$
q_s[f]\ge
[\tau+B_R-\theta_R\Delta]\|f\|^2
-(1-\theta_R)\Delta\|(1-\Pi)f\|^2.
\tag{37}
$$

For $3+1$ and $2+2$,

$$
\theta_R\Delta/B_R=\Delta/(gF_4)\le C/r;
\tag{38}
$$

for $2+1+1$, $\theta_R=0$. The scalar loss in (37) is a small fixed fraction of the raw annular barrier when the fourth-row cutoff is large.

On the actual $E$ eigenspace set $c_\alpha=Q_\alpha/\sqrt E$, let $\zeta_I=c_I\psi$ be the complete finite Clifford orbit, and use the normalized average $\mathbb E_I=2^{-16}\sum_I$. Every $\zeta_I$ has the same exact superspin, sign, energy, and ordinary support. For each covariant localized channel extraction $L_R=J_R^*\eta_R$, write

$$
f_{R,I}=L_R\zeta_I,\qquad
F_{\alpha,R}=S_\alpha L_R-L_RQ_\alpha.
$$

The [uniform Clifford transfer](uniform-clifford-transfer.md) gives

$$
\mathbb E_I\|(1-\Pi)f_{R,I}\|^2
\le E^{-1}\sum_\alpha\mathbb E_I
\|F_{\alpha,R}\zeta_I\|^2.
\tag{39}
$$

This is an exact finite-algebra estimate independent of the angular label. The corresponding average is nonlocal, but (37) applies its angular barrier to $f_{R,I}$ before that average or projection. No postprojection radius support is used.

The ordinary complementary estimate over $\mathcal B_\kappa$ gives $L_0\ge\tau_0+cR$. Because

$$
\Delta/R\le C\Omega_4/R\le C_{\epsilon_0}r^{-1/3},
$$

the same fixed cutoff ensures $L_0-E\ge cR/2$ throughout the exterior. Put $h_R=1+E/(cR)$ with this adjusted gap constant. Use one physical charge, with ordinary support restricted only on its input, for exact square completion. The estimates (13)–(15) for all sixteen charges give precisely the [Schur and defect coefficients](superspin-threshold-gluing.md#actual-complement-and-charge-defect)

$$
\begin{aligned}
a_R&=Ch_RR^{-3},&
\beta_R&=C\delta_Eh_R^2R^{-6},\\
c_R^0&=Ch_RR^{-2},&
c_R^1&=C\delta_Eh_R^2R^{-5},&
d_R&=C\delta_Eh_RR^{-3}.
\end{aligned}
\tag{40}
$$

Here $a_R,c_R^0$ are the ordinary Schur losses. The remaining coefficients result from (39), after splitting the complementary vector into its minimizing part and the positive residual square. The raw graph bound (14) changes no powers: its extra $CR$ is already included in the $R^{-5}$ retained defect term and $R^{-2}$ complementary scalar term.

For clarity, the normalized charge defect has the actual decomposition

$$
F_{\alpha,R}\zeta_I
=(S_\alpha-J_R^*Q_\alpha J_R)f_{R,I}
-J_R^*Q_\alpha g_{R,I}
+J_R^*[Q_\alpha,\eta_R]\zeta_I.
\tag{41}
$$

If $M_R$ is the averaged positive complementary square, $t_R=\mathbb E_Iq_s[f_{R,I}]$, and $n_R=\mathbb E_I\|f_{R,I}\|^2$, the first two terms in (41) satisfy

$$
\delta_E\sum_\alpha\mathbb E_I\|F_{\alpha,R}\zeta_I\|^2
\le\beta_Rt_R+c_R^1n_R+d_RM_R
+C\delta_EJ_R^{\rm loc},
\tag{42}
$$

where

$$
J_R^{\rm loc}=\sum_\alpha\mathbb E_I
\|J_R^*[Q_\alpha,\eta_R]\zeta_I\|^2
\le C\mathbb E_I\int|\nabla\eta_R|^2|\zeta_I|^2.
\tag{43}
$$

All sources in (43) are commutators of the actual first-order charges with invariant scalar cutoffs.

Equations (20) and (22), with $E\asymp F_4$, imply

$$
a_R+\beta_R+d_R\ll1,\qquad
\frac{(a_R+\beta_R)E+c_R^0+c_R^1}{B_R}\ll1.
\tag{44}
$$

The small quantities here are uniform once $r$ exceeds a sufficiently large fixed cutoff. Indeed $\beta_R=O(\delta_Ea_R^2)$, $d_R=O(\delta_Ea_R)$, and $c_R^1=O(\delta_Ea_Rc_R^0)$, so the new terms are smaller than the ordinary ratios already bounded in (22). Equation (38) handles the additional scalar allocation loss.

Apply the exact absorption argument from [superspin Schur gluing](superspin-threshold-gluing.md#uniform-absorption), retaining a small positive fraction of $t_R$ rather than substituting a lower bound into a negative multiple of it. Together with full-norm recovery, it gives

$$
D_R\ge c\omega_r(R)\mathbb E_I\|\eta_R\zeta_I\|^2
-C\delta_EJ_R^{\rm loc},
\qquad
\omega_r(R)=\min\{R,r^2/R^2\},
\tag{45}
$$

where $D_R=\mathbb E_I(q_H[\eta_R\zeta_I]-E\|\eta_R\zeta_I\|^2)$. This is an estimate on the localized eigencharge orbit; it is not asserted as an arbitrary-vector local form inequality in an exact superspin sector.

The core estimate has already been proved against the exact superspin threshold on its finite ordinary support. The four-singleton and noncommuting bounds also exceed $E\le\tau$ with the same margins. Apply the invariant IMS identity to every actual eigenvector $\zeta_I$ and average. The extra loss in (45) is at most $C\delta_E$ times the usual IMS density by (43). Equation (30), after the fixed cutoff is enlarged, absorbs both this loss and the ordinary IMS cost. A strictly positive physical weighted norm of the complete orbit is then bounded above by zero, a contradiction.

This excludes (34), including the threshold. The ordinary support already has lower spectral bound $\tau_0>0$, and the exact superspin restriction has essential bottom $\tau$. Every remaining spectral point below $\tau$ would be a discrete eigenvalue, which has just been excluded. Its spectral bottom is therefore $\tau$, with no threshold eigenvector.

Combining the two arguments, one fixed sufficiently large fourth-row cutoff gives (2) for both ordinary and exact positive-superspin sectors, each compared to its own exact threshold. The conclusions above threshold remain unchanged.
