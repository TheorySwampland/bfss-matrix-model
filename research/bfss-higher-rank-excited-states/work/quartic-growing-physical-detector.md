# Quartic growing physical detector

Date: 2026-10-16. Batch: 047. Status: the actual compact BFSS-to-normal transfer now controls the forced outgoing probes at an explicit growing radius. The choice $L(h)=h^{-1/30}$ gives vanishing operator-transfer errors and a strictly nonzero actual physical shell-probe response; its normalized projection is bounded below by $c h^{1/60}$. This includes the actual finite occupation/superspin/carrier selection. The estimate remains inside a shrinking unit-energy phase-space neighborhood and does not determine reflection at a fixed physical normal radius. The deduction awaits independent review.

The unit [ENTRY](../ENTRY.md) was read in full. Inputs are the accepted [forced physical response](quartic-forced-physical-response.md) and [boundary detector](quartic-physical-boundary-detector.md). New quantitative ingredients are the [growing-probe seminorm](quartic-growing-probe-seminorm.md) and the [actual growing-profile transfer](growing-tube-profile-transfer.md). All constructions retain the complete 45-dimensional normal expression, its linear Clifford matrix, the required forced transport, and the inherited symmetry and half-return conditions.

## Radius and actual error

Put

$$
\epsilon=h^{1/3},\qquad E=h^{-4/3},\qquad
T_h=E(P_h-1),\qquad R_h(z)=(T_h-z)^{-1},
\quad z=x+i\eta,\quad\eta>0.
\tag{1}
$$

The operator $EP_h$ is unitarily equivalent to the original physical BFSS Hamiltonian, so $\|R_h(z)\|\le\eta^{-1}$. Keep the original-energy offset $z$ fixed throughout this note.

Let $u$ be the outgoing maximal-domain packet with
$\mathcal B(u,u)=-i\mathfrak f$, $\mathfrak f>0$, and tails of $u$ and $Ku$ bounded by $C R^{-1/2}$. For the fixed-ratio invariant radial cutoff $\chi_L=\zeta(r/L)$ define

$$
a_L=\chi_Lu,\qquad
b_L=\chi_L(K-\overline z)u,\qquad
j_L=[K,\chi_L]u.
\tag{2}
$$

These are compact smooth inherited profiles. The first two have bounded $L^2$ norms, whereas $\|j_L\|\asymp\sqrt L$. The latter cost is retained explicitly.

Let $I_h$ be the unnormalized linear corrected physical transfer. Its growing-profile construction is common to every profile, with the first periodic correction written as

$$
I_h\psi=J_h(\psi+\epsilon B\psi),
\tag{3}
$$

up to the prescribed physical cutoff terms. Here $J_h$ is the leading microlocally norm-preserving graph transfer and $B$ has normal weighted degree at most four. The weight convention is one for $y$ and two for $D_y$; fixed base derivatives after the exact cubic phase are included with their proved weight-three cost.

The two companion calculations give the following uniform estimates, including the fixed physical phase cutoffs:

$$
\begin{aligned}
\|T_hI_ha_L-I_hKa_L\|
+\|T_hI_hb_L-I_hKb_L\|
&\le C_z\epsilon(1+L^{15/2})+O(h^N),\\
\|T_hI_hj_L-I_hKj_L\|
&\le C_z\epsilon(1+L^{17/2})+O(h^N),
\end{aligned}
\tag{4}
$$

where $N$ can be chosen arbitrarily large for the power-law radii used below. The constants do not depend on $L$ in the stated regime. The correction and norm bounds are

$$
\begin{aligned}
\|I_ha_L-J_ha_L\|+\|I_hb_L-J_hb_L\|
&\le C_z\epsilon(1+L^{7/2})+O(h^N),\\
\|I_hj_L\|&\le C\sqrt L(1+\epsilon L^4)+O(h^N).
\end{aligned}
\tag{5}
$$

The degree-eight loss in the first line of (4) is the conservative cost of applying the weight-four normal operator to the weight-four periodic correction. It is not hidden in a profile-dependent constant. The first omitted weighted symbol contributes degrees five and six; after the correction all its terms are bounded by the same displayed powers when $\epsilon L$ is small. The operator-norm graph-FIO error and all physical cutoff tails are included as explained in the transfer companion.

For example, every exponent

$$
\boxed{L(h)=h^{-\alpha},\qquad 0<\alpha<\frac{2}{51}}
\tag{6}
$$

makes all three operator errors in (4) tend to zero. Only the first line of (4) is needed for the response argument below; it permits the slightly wider range $\alpha<2/45$. We keep (6) so the shell probe itself also satisfies a vanishing intertwining error.

The concrete choice

$$
\boxed{L(h)=h^{-1/30}}
\tag{7}
$$

gives

$$
\begin{array}{c|c}
\text{Quantity}&\text{Bound}\\ \hline
\text{Operator error for }a_L,b_L&O(h^{1/12})\\
\text{Operator error for }j_L&O(h^{1/20})\\
\text{First correction on }a_L,b_L&O(h^{13/60})\\
\|I_hj_L\|&O(h^{-1/60})\\
L^{-1/2}&h^{1/60}.
\end{array}
\tag{8}
$$

These are absolute norm estimates. In particular the first two lines remain small while $\|Ka_L\|$ grows like $\sqrt L$ because of its cutoff commutator.

## Fixed compact forcing source

Use the already constructed source

$$
f_*=\chi_{R_0}(K-z)u
\tag{9}
$$

with one fixed sufficiently large $R_0$. Its source norm is nonzero and finite, and $I_hf_*$ has norm bounded above and below for small $h$. The preceding forced-response theorem proves that, for every sufficiently large fixed detector radius $M$,

$$
\limsup_{h\downarrow0}
\operatorname{Im}\left[
\langle I_ha_M,I_hf_*\rangle-
\langle I_hb_M,R_h(z)I_hf_*\rangle
\right]\le-\mathfrak f/4.
\tag{10}
$$

This is a statement about the full physical high-energy family, established by considering every actual subsequential generalized-resolvent limit. It provides no rate of convergence to a particular normal resolvent. None is needed below.

For $L\ge M$, the exact normal tail estimates give

$$
\|a_L-a_M\|+\|b_L-b_M\|\le C_zM^{-1/2}.
$$

The common linear transfer (3), its microlocal norm bound, and (5) therefore yield

$$
\boxed{
\|I_h(a_L-a_M)\|+\|I_h(b_L-b_M)\|
\le C_zM^{-1/2}+C_z\epsilon(1+L^{7/2})+o(1).
}
\tag{11}
$$

The final term includes the uniform physical cutoff tails and leading graph-transfer norm error. The bound applies to the two differences directly; it does not assume uniform convergence of physical resolvent matrix elements for growing profiles.

Define the moving physical detector

$$
\beta_{h,L}(z)=
\langle I_ha_L,I_hf_*\rangle-
\langle I_hb_L,R_h(z)I_hf_*\rangle.
\tag{12}
$$

The resolvent norm and (11) imply

$$
|\beta_{h,L}(z)-\beta_{h,M}(z)|
\le C_{z,f_*}M^{-1/2}
+C_{z,f_*}\epsilon(1+L^{7/2})+o(1).
\tag{13}
$$

First choose one fixed $M$ large enough that the first term is at most $\mathfrak f/16$ and that (10) applies. Then let $h\to0$ with (6). The second term tends to zero. Hence

$$
\boxed{
\limsup_{h\downarrow0}
\operatorname{Im}\beta_{h,L(h)}(z)
\le-3\mathfrak f/16.
}
\tag{14}
$$

This transfers the fixed-radius forced response to an explicit growing radius. It uses a quantitative norm comparison with one fixed detector, rather than exchanging an uncontrolled pair of limits.

## Moving physical shell probe

Since $Ka_L=b_L+\overline z a_L+j_L$, physical self-adjointness gives

$$
\begin{aligned}
\beta_{h,L}(z)
&=\langle I_hj_L,R_h(z)I_hf_*\rangle+\mathcal E_{h,L},\\
|\mathcal E_{h,L}|
&\le\eta^{-1}\|I_hf_*\|
\|T_hI_ha_L-I_hKa_L\|.
\end{aligned}
\tag{15}
$$

Equations (4), (6), and (14) imply that, for all sufficiently small allowed $h$,

$$
\boxed{
\left|\left\langle I_hj_{L(h)},R_h(z)I_hf_*\right\rangle\right|
\ge\mathfrak f/8.
}
\tag{16}
$$

The quantity in (12) is the stable expression using bounded probe norms. Equation (16) identifies its nonzero limit as a response to a specific compact physical shell probe, whose norm grows like at most $\sqrt L$.

Let $\Pi_{h,L}$ be the physical orthogonal projection onto the one-dimensional span of $I_hj_L$. The nonzero pairing in (16) ensures that this vector is nonzero. From (5),

$$
\boxed{
\|\Pi_{h,L(h)}R_h(z)I_hf_*\|
\ge c_{z,u}L(h)^{-1/2}.
}
\tag{17}
$$

Normalizing the fixed physical source $I_hf_*$ changes only the positive constant. For (7), this is the actual high-energy lower bound

$$
\boxed{
\|\Pi_{h,L(h)}R_h(z)\widehat f_h\|
\ge c h^{1/60},\qquad
\widehat f_h=I_hf_*/\|I_hf_*\|.
}
\tag{18}
$$

The probe is the transferred normal-annulus profile; no claim is made that a graph-FIO transfer has sharp support in a simple physical configuration-space annulus. The lower bound is a physical resolvent projection at the original energy $E+z$.

## Actual selected frame

The same result holds after the actual occupation/superspin/carrier selection. Let $A_h$ be any of the finitely many denominator-cleared frame maps. They commute exactly with $T_h$. On a fixed compact phase neighborhood enlarged to include its compact group translates, their finite polynomial and charge factors are uniformly bounded microlocally. The growing-profile errors remain in that neighborhood, with arbitrarily small tails in every fixed graph norm required by those finite factors.

Consequently the companion transfer proves (4)–(5) after left multiplication by $A_h$, with uniform constants over the actual finite choice. In (11), use the same $A_h$ on both $a_L$ and $a_M$. This avoids requiring an approximation of $A_h$ by $A_0$ on a growing profile. The fixed-$M$ selected forced-response theorem supplies (10), and the rest of the argument is unchanged.

The [selected flux construction](selected-quartic-escape-flux.md) permits one common fourth-jet packet before making that finite selection. Its selected flux is
$c_J\|A_0\phi\|^2/\sqrt{21}$, with $c_J>0$ and the accepted uniform normalization floor for $\|A_0\phi\|$. Thus a common positive constant in (16)–(18) is available even when the actual selected index varies with $h$. These remain the new forced compact sources from (9); the old completed-core column's deficiency pairing is not identified by this argument.

## Matching radius

The outgoing phase has normal momentum of size $|D_y|\asymp L^2$. In the unit-energy physical canonical chart, the slow position and momentum therefore have scales

$$
Q=O(\epsilon L),\qquad P_s=O(\epsilon^2L^2).
\tag{19}
$$

For (7), these are $O(h^{3/10})$ and $O(h^{3/5})$. The probe reaches a growing normal radius while remaining in a shrinking physical phase-space neighborhood of the orbit. In terms of the original energy, $L=E^{1/40}$; the bound (18) is $cE^{-1/80}$.

Reaching a fixed nonzero radius in the unit-energy physical chart requires $L\asymp\epsilon^{-1}=h^{-1/3}$. The estimate (4) is not small there: its conservative majorant is $\epsilon L^{15/2}\asymp\epsilon^{-13/2}$. This is a failure of the available estimate, not a lower bound for the actual error. The first periodic correction is itself no longer perturbatively controlled by (5).

There is a broader finite-order limitation. A normal Taylor term of weighted degree $m>4$ contributes, after multiplication by the original energy, a bound of the form

$$
\epsilon^{m-4}L^{m-1/2}
\tag{20}
$$

on the unit-flux outgoing tail. At $L\asymp\epsilon^{-1}$ the expression has size $\epsilon^{-7/2}$ independently of $m$. Thus increasing a fixed truncation order alone does not give an absolute norm-small remainder at that matching radius. At a shrinking radius $L=\epsilon^{-\kappa}$, an isolated degree-$m$ remainder instead decreases when
$\kappa<(m-4)/(m-1/2)$; this explains how higher controlled normal forms could enlarge the power-law range without establishing the fixed-radius passage. These are bounds on a Taylor-remainder method, not claims that every actual coefficient or its action is nonzero.

A fixed-radius continuation would need control of the actual nonlinear outgoing propagation, a justified resummation, or a physical matching construction beyond the finite weighted expansion. The present theorem supplies a quantitative starting region for that work. It does not determine the selected reflection contraction, prove positive norm loss from the normal sector, approach the real boundary height uniformly, or establish an on-shell width, eigenvalue, or resonance.
