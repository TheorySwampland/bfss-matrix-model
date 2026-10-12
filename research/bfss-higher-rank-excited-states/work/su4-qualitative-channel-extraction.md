# SU(4) qualitative channel extraction

Date: 2026-10-12. Status: complete research derivation of the ordinary-sector proper-channel lower bound, pending independent review. The unit [ENTRY.md](../ENTRY.md) was read in full. The argument keeps the entire internal SU(3) or SU(2) form domain. Its order of limits is fixed angular label and bounded physical energy, followed by outer radius tending to infinity. It does not require a sharp nonsinglet SU(3) angular estimate.

## Result

Subsequent result: [uniform exterior gluing](su4-uniform-exterior-gluing.md) now supplies the separate growing-angular-energy argument. It proves that every ordinary or exact positive-superspin sector above a fixed sufficiently large fourth-row cutoff has its own exact threshold as spectral bottom, no subthreshold spectrum, and no threshold eigenvector. The fixed-energy extraction below remains independent of that stronger result.

Let $\mathcal P$ range over the proper unordered partitions

$$
3+1,\qquad 2+2,\qquad 2+1+1,\qquad 1+1+1+1.
$$

The physical decoupled channel space is the tensor product of the full physical internal block spaces, $r-1$ free Jacobi coordinates and their $F_{16}^{\otimes(r-1)}$ fermions, with the graded permutation condition for equal-sized blocks. Its Hamiltonian is

$$
H_{\mathcal P}=\sum_{\alpha:n_\alpha>1}H_{n_\alpha}^{\rm phys}
-\frac12\Delta_{\rm Jacobi}.
\tag{1}
$$

For an ordinary Spin(9) label $\lambda$ and canonical color-conjugation sign $\chi$, define

$$
\tau_{\mathcal P,\lambda,\chi}
=\inf\sigma\bigl(H_{\mathcal P}|_{\lambda,\chi}\bigr),
\qquad
\tau_{\rm prop}(\lambda,\chi)
=\min_{\mathcal P}\tau_{\mathcal P,\lambda,\chi},
\tag{2}
$$

where an absent sector has infimum $+\infty$. Then

$$
\boxed{
\inf\sigma_{\rm ess}\bigl(H_4|_{\lambda,\chi}\bigr)
\ge \tau_{\rm prop}(\lambda,\chi).
}
\tag{3}
$$

The same statement holds without fixing $\chi$. Together with the [physical internal lower comparison](su4-quantum-internal-lower.md), it gives

$$
\inf\sigma_{\rm ess}\bigl(H_4|_{\lambda,\chi}\bigr)
\ge F_4(\lambda)-C\Omega_4(\lambda),
\quad
F_4(\lambda)=3\left(\frac{\lambda_3\lambda_4}{2}\right)^{2/3},
\quad
\Omega_4(\lambda)=\frac{(1+\lambda_3)^{2/3}}{(1+\lambda_4)^{1/3}}.
\tag{4}
$$

The proof below establishes the actual exterior comparison needed in (3), rather than identifying the full operator with a formal channel model. It uses the arbitrary-rank exact charge and neutral fast-line calculations in the accepted [fast-analysis source](../input/openai/threshold-bound-state/sections/04-fast-analysis.tex). The positive-energy rescaling is that of [positive-energy projection](positive-energy-projection.md); the SU(4) geometry and covering argument are supplied here explicitly.

## Covariant scalar stratum

Use the trace metric on the nine trace-zero Hermitian matrices. For a partition $\mathcal P=(n_1,\ldots,n_r)$, let

$$
\mathcal S_{\mathcal P}
=\left\{c_i=\sum_{\alpha=1}^r a_{\alpha i}P_\alpha:
\operatorname{rank}P_\alpha=n_\alpha,
\quad a_\alpha\ne a_\beta,
\quad \sum_\alpha n_\alpha a_\alpha=0\right\}.
\tag{5}
$$

Equal-sized labels are quotiented. This is an embedded smooth manifold: its tangent directions are variations of the distinct centers and off-block gauge conjugations. Consider a compact subset of it, contained in the dimensionless annulus $1/2<|c|<3$, on which

$$
\min_{\alpha\ne\beta}|a_\alpha-a_\beta|\ge g>0.
\tag{6}
$$

On a sufficiently small tube the Euclidean nearest-point projection to the stratum is unique. It commutes with color conjugation, Spin(9), and the canonical color-conjugation involution, since those transformations are isometries preserving the stratum. Here and below a compact subset is enlarged slightly inside the same stratum before its tube is chosen, so its boundary never enters the projection construction.

One can construct this projection without appealing only to abstract tubular geometry. On the compact flag manifold of the prescribed ranks, maximize

$$
\mathcal F_{\mathcal P,x}(P_1,\ldots,P_r)
=\sum_\alpha\frac1{n_\alpha}\sum_i
\bigl(\operatorname{Tr}(P_\alpha x_i)\bigr)^2.
$$

For a scalar tuple $c$, this is at most $|c|^2$, with equality only at its joint eigenspace flag, modulo equal-sized permutations. For an off-block anti-Hermitian mixing generator $u$, its second variation at that flag is

$$
\left.\frac{d^2}{ds^2}\mathcal F_{\mathcal P,c}
\bigl(e^{su}P_\alpha e^{-su}\bigr)\right|_{s=0}
=-4\sum_{\alpha<\beta}|a_\alpha-a_\beta|^2
\|u_{\alpha\beta}\|_{\rm HS}^2.
$$

Compactness and this nondegenerate Hessian give a unique smooth maximizing unordered flag on a uniform neighborhood of the trimmed stratum. Its centers are $a_{\alpha i}=n_\alpha^{-1}\operatorname{Tr}(P_\alpha x_i)$. Stationarity is $\sum_i[c_i,x_i]=0$, which produces exactly the normal condition below. For $2+2$, the maximizing rank-two projector and its complement are retained as an unordered pair, so no discontinuous choice of one block occurs.

After a local color frame identifies the $P_\alpha$ with standard block projectors, the tubular coordinate is

$$
x=b+z=c+w+z,
\qquad
w_i\in\bigoplus_\alpha\mathfrak{su}(n_\alpha),
\qquad
z_i\in\mathfrak n.
\tag{7}
$$

The off-block normal condition is, for every unordered pair,

$$
\sum_i(a_{\alpha i}-a_{\beta i})z_i^{\alpha\beta}=0.
\tag{8}
$$

Indeed, normality to the orbit tangent $([u,c_i])_i$ is $\sum_i[c_i,z_i]=0$, which is exactly (8). Normality to the center tangent means that $w$ has zero trace in each block. Thus the nearest scalar configuration has precisely the scalar centers of $b$. No global spatial axis is selected. Local transverse frames only trivialize the vector bundle defined by (8); they do not multiply the state by angular chart cutoffs.

For $3+1$ the projector of rank one is intrinsically distinguished. For $2+2$ the unordered pair of rank-two projectors is distinguished, and changing its order is exactly the physical block exchange. For $2+1+1$ the rank-two projector is distinguished and the singletons are unordered. For $1+1+1+1$ the normal bundle is the usual regular commuting normal bundle modulo the Weyl permutations. Thus all four constructions have exactly the required physical permutation condition.

## Differential and charge

Let $\mathfrak k_0$ be the block color algebra and write the off-block tuple space as the orthogonal sum of the transverse space in (8) and

$$
\mathcal L_c=\{([u,c_i])_i:u\in\mathfrak n\}.
$$

Choose local orthonormal frames for these bundles. In slow, transverse, and longitudinal rows, and slow, transverse, and gauge columns, the orbit–slice differential has the form

$$
\begin{pmatrix}
I&0&B_z\\
C_t&I&D_b+D_z\\
C_\ell&0&K_b+K_z
\end{pmatrix},
\tag{9}
$$

where

$$
\begin{aligned}
B_z u&=\Pi_{\mathfrak k_0}[u,z],
&K_bu&=\Pi_{\mathcal L_c}([u,b_i])_i,\\
D_bu&=\Pi_{\mathcal L_c^\perp}([u,b_i])_i,
&C_t,C_\ell,B_z,D_z,K_z&=O_g(|z|).
\end{aligned}
$$

The $C$ terms arise from differentiating the moving transverse frame. At $z=0$, the slow tangent columns lie in $\mathfrak k_0^9$, while all gauge columns lie in $\mathfrak n^9$. Thus the slow derivative symbol is exactly the ordinary block derivative symbol. There is no fast Clifford contribution to its leading part. If $|w|$ is sufficiently small compared with the fixed $g$, then $K_b$ is uniformly invertible.

Up to the fixed homogeneous-space normalization and the division for equal-block labels, the exact density is

$$
j(b,z)=\left|\det\bigl(K_b+K_z-C_\ell B_z\bigr)\right|
=j_0(b)\,[1+O_g(|z|)].
\tag{10}
$$

This weaker linear remainder suffices; no cancellation of its linear coefficient is needed. It is a positive smooth density with uniformly bounded derivatives on the fixed tube. Include $j^{1/2}$ in the unitary pullback, rather than replacing the density by $j_0$.

Put $X=Rx$, $h=R^3$, and $z=t/\sqrt h$. Eliminating longitudinal derivatives using gauge equivariance in (9) gives

$$
D_v=\sqrt h\,E_v(b)+D_v^s(h,0)+\mathcal R_v.
\tag{11}
$$

Here $D_v^s$ is the exact charge for all internal blocks and free centers, including its full $h[b_i,b_j]$ multiplier. The frozen $E_v(b)$ is odd in fast fermions and linear in $(p_t,t)$, with coefficients smooth in $b$ and no slow Clifford generator. This follows directly from the differential at $z=0$: the normal kinetic symbol and $[b,t]$ potential are off-block, while the $[b,b]$ potential is block diagonal.

For clarity, the general normal slice need not be declared linearly identical to a fixed-axis slice at noncommuting $b$. Only its explicit scalar-center operator and its smooth oscillator perturbation are required. They give the same fast-line proof as the accepted source.

Inverting (9), every departure from the $z=0$ derivative symbol is $O_g(z)$. After the rescaling it has one of the types

$$
tp_t,\qquad h^{-1/2}tp_b,
\tag{12}
$$

with smooth bounded coefficients depending on $(b,t/\sqrt h)$. Higher powers of $z$ are incorporated in these coefficients. The potential remainder is quadratic in $t$. The gauge-spin term is bounded, and density conjugation adds bounded multipliers: its transverse logarithmic derivative is $O_g(1)$ before dilation and therefore remains order one after the leading $\sqrt h$ derivative acts. These are exactly the remainder classes needed below. This accounting also covers $2+1+1$ and $1+1+1+1$, where $[\mathfrak n,\mathfrak n]$ can have an off-block part and the $tp_t$ term does not vanish.

## Finite fast oscillator

The central torus $Z_0$ of the block group fixes the slow variables and their fermions. Gauge equivariance therefore puts the entire fast fiber in the $Z_0$-neutral subspace. At a scalar center, the accepted neutral-square calculation gives, independently of the chosen unit charge spinor $v$,

$$
E_v(c)^2
=H_{\rm osc}(c)
-\frac{i}{2}\theta_f^t\bigl(\operatorname{ad}(c_i)|_{\mathfrak n}\otimes\gamma^i\bigr)\theta_f.
\tag{13}
$$

Each complex cross-block color plane contributes sixteen real transverse bosons, thirty-two real fast fermions, bosonic ground energy $8|a_\alpha-a_\beta|$, and the unique fermionic ground energy $-8|a_\alpha-a_\beta|$. The product ground state is even and central-neutral. All other occupations cost at least the smallest center distance. The finite SU(4) list is

| Partition | Complex cross-block plane count | Real fast boson count | Real fast fermion count | Internal Hamiltonian |
| --- | ---: | ---: | ---: | --- |
| $3+1$ | $3$ | $48$ | $96$ | $H_3^{\rm phys}$ |
| $2+2$ | $4$ | $64$ | $128$ | $H_2^{\rm phys}\otimes1+1\otimes H_2^{\rm phys}$ |
| $2+1+1$ | $5$ | $80$ | $160$ | $H_2^{\rm phys}$ |
| $1+1+1+1$ | $6$ | $96$ | $192$ | $0$ |

Consequently, on the neutral fiber, the scalar kernel has rank one and

$$
E_v(c)^2\ge g(1-P_0(c)).
\tag{14}
$$

Let $\mathcal W^s$ be the usual oscillator Sobolev scale on that fiber. Direct smoothness of the coefficients in (11) gives

$$
\|E_v(b)-E_v(c)\|_{\mathcal W^{s+1}\to\mathcal W^s}
\le C_g|w|
\tag{15}
$$

for every fixed finite range of orders. A contour around zero and the oscillator resolvent give an isolated rank-one spectral projection for sufficiently small $|w|$. Its range remains even; since $E_v(b)$ is odd, its only eigenvalue on that line is exactly zero. Denote the projection by $P_v(b)$. Its complementary gap, finite oscillator moments, and finite parameter derivatives are uniformly bounded on the tube, and

$$
\|P_v(b)-P_0(c)\|\le C_g|w|,
\qquad
\|E_v(b)\chi_0(c)\|\le C_g|w|.
\tag{16}
$$

The normalized scalar section $\chi_0(c)$ is independent of $v$. Its Spin(9) covariance follows pairwise because the stabilizer Spin(8) has no character on the ground line. The accepted even-vacuum phase convention makes it block-invariant and permutation-compatible, without an extra scalar character. Its positive-overlap convention also gives canonical color-conjugation covariance. Taking the product over the finitely many cross-block planes preserves these properties.

For example, in $2+2$ the trace-normalized relative vector is $\rho=a_1-a_2$. Exchange sends $\rho\mapsto-\rho$ and acts on the slow fiber by $(-1)^{F_\rho}\otimes\tau_{\rm gr}$, where $\tau_{\rm gr}(u\otimes v)=(-1)^{|u||v|}v\otimes u$. In $2+1+1$, use $v=a_{\rm double}-(a_2+a_3)/2$ and $u=(a_2-a_3)/\sqrt2$; the trace metric is $|dv|^2+|du|^2$, and singleton exchange is $u\mapsto-u$ with slow fiber action $(-1)^{F_u}$. The fast section adds no sign to either relation.

## Fixed-energy projection

Let $\Psi$ be physical, localized in one of the fixed tubes in $R\le|X|\le2R$, and let $\psi$ be its unitary flat slice representation. Write

$$
n=\|\psi\|,
\qquad d=R^{-1}\|D_v\psi\|=q_4(\Psi)^{1/2},
\qquad A=n+R^{-1/2}d.
$$

The raw square estimate gives

$$
\|p\psi\|^2+h^2\|[x,x]\psi\|^2
\le C\bigl(\|D_v\psi\|^2+h n^2\bigr).
$$

It implies, on the normal slice,

$$
\|p_t\psi\|+\|t\psi\|+h^{-1/2}\|p_b\psi\|\le C_gA.
\tag{17}
$$

For the moment bound, the off-block commutator is $L_bz+\Pi_{\mathfrak n}[z,z]$, where $L_bz=([b_i,z_j]+[z_i,b_j])_{i<j}$. On (8), $L_c$ has a positive lower singular value controlled by $g$. Small $w$ preserves this bound, and small $z$ absorbs the quadratic term. Tangential derivatives and the exact positive density transfer the gradient part of the raw estimate to (17).

Take a radial fast cutoff $\rho_M$, with $M=R^{1/2}$. Equations (12) and (17) give

$$
\begin{aligned}
\|(1-\rho_M)\psi\|&\le C_gA/M,\\
\|\mathcal R_v\rho_M\psi\|&\le C_g(MA+n),\\
\|[D_v/\sqrt h,\rho_M]\psi\|&\le C_g(M^{-1}+h^{-1/2})n.
\end{aligned}
\tag{18}
$$

No second fast moment is assumed: $\|t^2\rho_M\psi\|\le2M\|t\psi\|$. The moving-coordinate coefficient derivatives are bounded and satisfy the same estimates.

The exact anticommutator with the slow charge is

$$
\{E_v,D_v^s\}
=-i\sum_{i,Q}\theta_s^Q(A_i)\partial_{b_i^Q}E_v.
\tag{19}
$$

In particular the full, possibly large, $h[b,b]$ multiplier anticommutes with $E_v$ and disappears from (19). The expectation of (19) on $\rho_M\psi$ is bounded by $C_gn(A+n/M)$, since $\partial_bE_v$ is linear in $(p_t,t)$. Expand

$$
\|(E_v+h^{-1/2}D_v^s)\rho_M\psi\|^2
$$

and discard the nonnegative term $h^{-1}\|D_v^s\rho_M\psi\|^2$. Equations (14)–(19), using the perturbed fast gap, yield

$$
\boxed{\|(1-P_v(b))\psi\|\le C_gR^{-1/2}(d+n).}
\tag{20}
$$

This is the step that removes occupied outer fast channels. Before scalar contraction a coefficient can carry nonsinglet internal color. The discarded expression is the squared norm of the slow charge on that full coefficient space, which is nonnegative without any spectral estimate or identification with a physical singlet Hamiltonian. In particular no assertion that a nonsinglet SU(3) state obeys the sharp angular bound is used. The outer fast excitation has physical energy scale $R$, while $d$ is fixed.

Define scalar extraction by $\eta_0(b)=\langle\chi_0(c(b)),\psi(b,\cdot)\rangle_f$ and return it to physical slow coordinates $B=Rb$. Call the resulting map $T_{\mathcal P,R}$. Suppose $|w|\le\rho$ on the tube. The potentially growing projected fast term satisfies

$$
\begin{aligned}
R^{1/2}\|\langle\chi_0,E_v(b)\psi\rangle_f\|
&\le C_gR^{1/2}\rho\|(1-P_v(b))\psi\|\\
&\le C_g\rho(d+n).
\end{aligned}
\tag{21}
$$

Here $E_vP_v=0$ is essential. Estimating $E_v\chi_0$ on the whole state would give an incorrect $R^{1/2}\rho$ loss.

In the projected remainder, transfer every fast polynomial and derivative onto the Schwartz vacuum bra and its smooth coefficient. Thus

$$
\|\langle\chi_0,\mathcal R_v\psi\rangle_f\|
\le C_g(n+h^{-1/2}\|p_b\psi\|).
$$

The scalar section derivative costs $C_gn$. It is even, so it commutes with all slow Clifford multipliers, including the entire internal potential. The projected charge identity therefore gives

$$
\begin{aligned}
q_{\mathcal P}(T_{\mathcal P,R}\Psi)^{1/2}
&\le(1+C_g\rho+C_gR^{-3/2})q_4(\Psi)^{1/2}
+C_g(\rho+R^{-1})\|\Psi\|,\\
\|T_{\mathcal P,R}\Psi\|^2
&\ge[1-C_g(\rho^2+R^{-1})]\|\Psi\|^2
-C_gR^{-1}q_4(\Psi).
\end{aligned}
\tag{22}
$$

All estimates first hold on a smooth localized equivariant core. At each fixed $R$, local regularity and smoothing justify separating the charges; the form estimates then pass by closure. Cutoffs have support strictly inside the chosen tube, so extending the extracted coefficient by zero gives an element of the full channel form domain.

Because the vacuum is block-invariant, contraction removes every residual fast color representation. The output has physical internal block equivariance. The intrinsic slice and vacuum make $T_{\mathcal P,R}$ exactly Spin(9)-equivariant, permutation-compatible, and color-conjugation-equivariant. Thus

$$
T_{\mathcal P,R}\mathscr H_{4,\lambda,\chi}
\subset\mathscr H_{\mathcal P,\lambda,\chi}.
\tag{23}
$$

The physical internal size in this output is only constrained by $|B|\le\rho R$. It is not bounded independently of $R$, projected to a kernel, or projected to a finite spectral window.

## Finite invariant cover

The normalized commuting set in $1\le|x|\le2$ is compact. Its nonzero trace-zero points have exactly the four proper multiplicity types above. For each target error $\varepsilon>0$, construct one finite invariant cover as follows.

1. The two-center subsets of types $3+1$ and $2+2$ are disjoint compact submanifolds in a slightly enlarged annulus. Their center distance has a fixed positive lower bound. Choose their tubular widths $\rho_2$ sufficiently small that the $C_g\rho_2$ and $C_g\rho_2^2$ errors in (22) are below $\varepsilon$. Retain smaller tubes as a covered neighborhood of these subsets.
2. Remove those smaller neighborhoods from the closure of the three-center stratum $2+1+1$. The remaining subset is compact, and its three pair distances have a positive minimum $g_3(\rho_2)$. This follows because every collision of its centers belongs to one of the two-center strata already removed. Choose a finer tube width $\rho_3$ so that $C_{g_3}\rho_3$ and $C_{g_3}\rho_3^2$ are below $\varepsilon$, while the tube lies inside the regular tubular neighborhood of this compact subset.
3. Remove smaller versions of all those tubes from the remaining commuting set. The residue is a compact subset of the four-singleton stratum, with minimum separation $g_4(\rho_2,\rho_3)>0$. Choose its regular normal tube. It has no internal perturbation $w$, so $\rho=0$ in (22); constants may depend on $g_4$.
4. Add one open set whose closure stays away from the commuting set. Choose a smooth squared partition subordinate to these invariant open sets, invariant under color, Spin(9), and canonical conjugation. Compact-group averaging of scalar cutoffs followed by normalization gives such a partition.

Compactness supplies finitely many coordinate trivializations for estimating coefficients. These trivializations never enter the localization partition, so their arbitrary frames introduce no auxiliary angular representation. The intrinsic tube and its contraction are single global bundle constructions on each support.

The physical cutoff derivatives are $O_\varepsilon(R^{-1})$, and the IMS error is $O_\varepsilon(R^{-2})$. The parameters $\rho_2,\rho_3,g_3,g_4$ are fixed before $R\to\infty$. In particular no uniform bound as $g_3$ or $g_4$ tends to zero is claimed. Choosing a single tube width for every stratum and then sending that width to zero would not justify the estimates.

This cover explicitly includes nested degenerations. A $3+1$ configuration with internal SU(3) size $o(R)$ remains in the $3+1$ tube and retains the exact internal SU(3) Hamiltonian. The same holds for both internal blocks of $2+2$. An internal split whose size is a definite fraction of the outer radius appears in the finer stratum after the coarse tubes are removed. Its subsequent collapse returns to a coarser tube. No internal collision boundary is removed from the coefficient domain, and no induction through an internal bound-state expansion is required.

## Exterior lower bound

Consider normalized $\Psi_R\in\mathscr H_{4,\lambda,\chi}$ supported in $R\le|X|\le2R$, with $q_4(\Psi_R)\le E$ for a fixed finite $E$. Let $u_R(x)$ be its unitary dilation to the full dimensionless matrix space. The raw estimate gives

$$
\int\sum_{i<j}|[x_i,x_j]|^2|u_R(x)|^2\,dx
=O_E(R^{-3}).
\tag{24}
$$

The component away from the commuting locus therefore loses its norm. Every localized component has bounded energy because the physical forms are nonnegative and the summed IMS cost tends to zero. Apply (22) to all remaining components and place their extracted coefficients in an orthogonal direct sum of physical channel copies. Denote this vector by $f_R$. For fixed $\varepsilon$, as $R\to\infty$,

$$
\begin{aligned}
\liminf_R\|f_R\|^2&\ge1-C\varepsilon,\\
\limsup_R q_{\rm chan}(f_R)
&\le(1+C\varepsilon)\limsup_Rq_4(\Psi_R)+C\varepsilon.
\end{aligned}
\tag{25}
$$

One can obtain the second line directly by squaring (22) and using Young's inequality before summing. All constants depending on the selected tube gaps multiply powers of $R^{-1}$ and disappear in this limit; the remaining errors were made smaller than $\varepsilon$ in the cover construction. Equation (23) places every summand in the exact sector, so

$$
q_{\rm chan}(f_R)\ge\tau_{\rm prop}(\lambda,\chi)\|f_R\|^2.
\tag{26}
$$

Apply (25) along a subsequence attaining the original liminf, and then send $\varepsilon\downarrow0$. This proves

$$
\liminf_Rq_4(\Psi_R)\ge\tau_{\rm prop}(\lambda,\chi).
\tag{27}
$$

Equivalently, every sufficiently distant annulus has lower form bound $\tau_{\rm prop}-\delta$ in the prescribed sector, for each $\delta>0$. If all target channels are absent, the same argument rules out every bounded-energy annular escape sequence and gives the corresponding infinite exterior lower bound.

A radial dyadic IMS partition extends the annular statement to all vectors supported outside $|X|\ge R_0$, with error $O(R_0^{-2})$. On bounded balls, the polynomial coefficients are bounded and ellipticity controls the local $H^1$ norm; Rellich compactness and finite Clifford dimension give local form compactness. The min–max characterization of the essential bottom then gives (3). Restriction to the reducing positive spectral subspace cannot lower this essential bottom, so the same lower bound holds there without an assumption on the dimension of the zero kernel.

## Sharp essential asymptotic

Equation (4) combines with the actual [channel upper bound](su4-quantum-channel-upper.md) to prove, for every ordinary label and both signs,

$$
\left|\tau^J_{4,\lambda,\chi}-F_4(\lambda)\right|
\le C\Omega_4(\lambda).
\tag{28}
$$

The same lower asymptotic holds for exact normalized-charge superspin without a new superspin extraction theorem. On positive spectral support, the exact Clifford decomposition is $\mathscr H_4^+\simeq F_{256}\otimes\mathscr K_4$. A fixed superspin $\kappa$ is contained in the finite sum of ordinary types occurring in $F_{256}\otimes V_\kappa$. Every such ordinary label satisfies $|\lambda_i-\kappa_i|\le2$. Color conjugation acts trivially on the active Clifford factor and hence preserves its sign in this decomposition.

The essential bottom on the superspin subspace is at least the minimum of the ordinary essential bottoms in that finite sum. The fixed-displacement comparison of $F_4$ and $\Omega_4$ therefore gives

$$
\tau^W_{4,\kappa,\chi}\ge F_4(\kappa)-C\Omega_4(\kappa).
$$

Together with the established exact-superspin upper construction,

$$
\boxed{
\left|\tau^A_{4,\lambda,\chi}-F_4(\lambda)\right|
\le C\Omega_4(\lambda),
\qquad A\in\{J,W\},\qquad\chi=\pm1.
}
\tag{29}
$$

The constants in (29) are independent of all row ratios. Thus the relative error is $O(\lambda_4^{-1})$ as $\lambda_4\to\infty$. The fixed-label extraction itself makes no radius estimate uniform in the angular label; none is required to obtain (29), since its limiting lower bound is the exact physical channel minimum and that minimum already has a uniform quantitative comparison.

Equation (3) is an ordinary-sector channel lower theorem. This note does not assert equality with the exact superspin proper-channel minimum, derive a sharp full-space spectral bottom, or settle positive eigenvalue existence or absence. In particular, a uniform occupied-channel Schur estimate at energies growing with the angular label remains a different problem from the fixed-energy extraction proved here.
