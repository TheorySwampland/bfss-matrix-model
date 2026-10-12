# SU(4) quantum channel upper bound

Date: 2026-10-12. Status: new exact representation construction and positive-energy channel upper bound, pending independent review. The unit [ENTRY.md](../ENTRY.md) was read in full. This note uses the completed classical result only to identify the leading comparison function. It does not prove a quantum threshold lower bound, a complete SU(4) exterior theorem, or eigenvalue absence.

## Result

Subsequent result: [qualitative channel extraction](su4-qualitative-channel-extraction.md) now supplies the actual ordinary-sector essential lower bound. Together with [the internal comparison](su4-quantum-internal-lower.md), it proves $|\tau^A_{4,\lambda,\chi}-F_4(\lambda)|\le C\Omega_4(\lambda)$ for both $A=J,W$. The upper construction below remains independent of that exterior proof.

Let $\lambda=(\lambda_1,\lambda_2,\lambda_3,\lambda_4)$ be any dominant Spin(9) weight, integral or half-integral, and let $\chi=\pm1$ be either canonical color-conjugation sign. Write $A=J$ for ordinary spin and $A=W$ for exact normalized-charge superspin. On positive spectral support set

$$
\tau^A_{4,\lambda,\chi}
=\inf\sigma_{\mathrm{ess}}\left(H_4|_{\mathscr H^{A,+}_{4,\lambda,\chi}}\right),
\qquad
F_4(\lambda)=3\left(\frac{\lambda_3\lambda_4}{2}\right)^{2/3},
\qquad
\Omega_4(\lambda)=\frac{(1+\lambda_3)^{2/3}}{(1+\lambda_4)^{1/3}}.
\tag{1}
$$

There is an absolute constant $C$ such that

$$
\boxed{
\tau^A_{4,\lambda,\chi}
\le F_4(\lambda)+C\Omega_4(\lambda),
\qquad A\in\{J,W\},\quad\chi\in\{+1,-1\}.
}
\tag{2}
$$

The domain is the full dominant Spin(9) lattice. In particular, (2) imposes no positive lower bound on $\lambda_4$, no bound on $\lambda_1/\lambda_3$ or $\lambda_2/\lambda_3$, and no restriction on equal rows. The sign and label are exact. The constant does not depend on any of the four rows.

More precisely, the constructions below specify a physical ordinary SU(2) type $\mu=\mu(\lambda,\chi)$ for which

$$
\boxed{
[e_2(\mu),\infty)
\subset\sigma_{\mathrm{ess}}\left(H_4|_{\mathscr H^{A,+}_{4,\lambda,\chi}}\right),
\qquad
\tau^{2+1+1,A}_{\lambda,\chi}\le e_2(\mu)
\le F_4(\lambda)+C\Omega_4(\lambda).
}
\tag{3}
$$

Here $e_2(\mu)=\inf\sigma(H_2|_\mu)$ is an actual internal quantum energy, and $\tau^{2+1+1,A}$ is the exact signed threshold of the physical $2+1+1$ channel model. The same $\mu$ works in (3) for both $J$ and $W$. The minimum over all proper-channel thresholds is therefore also at most the right side of (2). No equality between that proper-channel minimum and the full SU(4) essential threshold is asserted.

For $\lambda_4\ge1$, $\Omega_4/F_4=O(\lambda_4^{-1})$ with an absolute constant. Consequently this is a relative upper asymptotic whenever $\lambda_4\to\infty$, even if the first three row ratios diverge. If $\lambda^{(k)}/k\to\Lambda$ and $\Lambda_4>0$, then

$$
\limsup_{k\to\infty}\frac{\tau^A_{4,\lambda^{(k)},\chi}}{k^{4/3}}
\le3\left(\frac{\Lambda_3\Lambda_4}{2}\right)^{2/3}.
\tag{4}
$$

For bounded $\lambda_4$, (2) remains an additive upper bound; it is not a matching quantum asymptotic.

## Exact channel representation

Use mass-normalized Jacobi coordinates for cluster masses $(2,1,1)$. Let $p$ describe the SU(2) block relative to the first singleton, and $q$ describe their combined center relative to the second singleton. The channel Hamiltonian is

$$
H_{211}=H_2+\frac{|p|^2+|q|^2}{2}.
\tag{5}
$$

Write $F=44\oplus84\oplus128$ for the active Clifford module. Apply the exact recoupling from [low-rank superspin channel](low-rank-superspin-channel.md#exact-recoupling-of-an-excited-cluster) first to $(H_2,p)$ and then to its product with the $q$ factor. After removing the final active Clifford module, the multiplicity Hamiltonian and Spin(9) representation are

$$
\boxed{
\mathscr M_{211}
\simeq\mathscr H_2^{\mathrm{ordinary}}\otimes F
\otimes L^2(\mathbb R^9_p\times\mathbb R^9_q),
\qquad
H_{\mathscr M}=H_2+\frac{|p|^2+|q|^2}{2}.
}
\tag{6}
$$

This is an energy-preserving, rotation-equivariant representation equivalence. Each recoupling is a finite Clifford rotation whose angle is a bounded Borel function of the positive internal and relative energies. It applies to spectral packets as well as eigenvectors. The sets $p=0$ or $q=0$ have measure zero; all constructions can be supported away from them. On an internal kernel, the first free factor supplies the active charges directly, giving the same formula.

In the natural exterior convention of [superspin exterior threshold](superspin-exterior-threshold.md#color-conjugation-convention), the scalar fast vacuum contributes sign $+1$. Physical internal SU(2) conjugation is an inner gauge transformation. The Clifford factor $F$ remaining in (6) is the previous active module, on which conjugation is trivial. Thus conjugation in (6) is exactly

$$
(Cf)(p,q)=f(-p,-q).
\tag{7}
$$

Let $\mathcal H_\ell=V_{(\ell,0,0,0)}$ and define

$$
\mathcal A^W_{\lambda,\chi}
=\left\{\mu:\mathscr H_{2,\mu}\ne0,\quad
V_\lambda\subset F\otimes V_\mu\otimes\mathcal H_\ell\otimes\mathcal H_L
\text{ for some }\ell,L\ge0,\quad(-1)^{\ell+L}=\chi\right\}.
\tag{8}
$$

The exact model threshold is

$$
\boxed{\tau^{2+1+1,W}_{\lambda,\chi}
=\inf_{\mu\in\mathcal A^W_{\lambda,\chi}}e_2(\mu).}
\tag{9}
$$

For ordinary spin, replace the single $F$ in (8) by $F\otimes F$. Formula (9) then holds with $W$ replaced by $J$. A finite harmonic degree costs no positive threshold because both relative momenta can tend to zero. The physical singleton-exchange projection does not raise the infimum in (9), as shown next.

## Singleton exchange

The equal singleton exchange is not omitted. In the chosen Jacobi momentum convention, its action on the base is

$$
S:(p,q)\longmapsto
\left(\frac13p+\frac{2\sqrt2}{3}q,\;
\frac{2\sqrt2}{3}p-\frac13q\right),
\tag{10}
$$

along with a unitary action on the fermion and internal fiber. It commutes with the physical rotations, exact superspin, conjugation, and channel Hamiltonian. Its exact fiber matrix is not needed to prove nonvanishing.

Multiply any nonzero finite-harmonic section occurring in (8) by a smooth scalar shape cutoff supported in

$$
\mathcal U=\{(p,q):0<|p|<|q|/4\},
\tag{11}
$$

and by compact radial cutoffs. The shape cutoff is rotation and conjugation invariant and hence preserves the exact joint type. It can be chosen so that the result is nonzero: the harmonic section does not vanish identically on the open angular and radial region. For $(p',q')=S(p,q)$ with $(p,q)\in\mathcal U$,

$$
\frac{|p'|}{|q'|}
\ge\frac{2\sqrt2-1/4}{1+2\sqrt2/4}>1.
\tag{12}
$$

Thus $S\mathcal U$ and $\mathcal U$ are disjoint. The physical exchange average $(1+S)f$ is nonzero and stays in the same joint type; changing a fixed lift convention merely replaces this average by $(1-S)f$, which is equally nonzero. The exchange matrix is orthogonal, so the total kinetic energy is unchanged. Simultaneously scaling $p$ and $q$ toward zero preserves the disjointness and makes their kinetic energy arbitrarily small. This proves that imposing the physical equal-cluster exchange leaves (9) unchanged.

## Universal bounded-shift construction

Set

$$
\delta=\begin{cases}0,&\lambda\text{ integral},\\[2pt]\tfrac12,&\lambda\text{ half-integral},\end{cases}
\qquad
\rho=(\lambda_2,\lambda_3,\lambda_4,\delta),
\qquad
\nu=\rho+(1,1,1,0).
\tag{13}
$$

All three weights are dominant. The [exact scalar-harmonic formula](minimal-channel-orbit.md) gives

$$
\sum_L\dim\operatorname{Hom}_{\operatorname{Spin}(9)}
(V_\lambda,V_\rho\otimes\mathcal H_L)t^L
=\begin{cases}
t^{\lambda_1},&\delta=0,\\
t^{\lambda_1-1/2}(1+t),&\delta=\tfrac12.
\end{cases}
\tag{14}
$$

Fix $L=\lambda_1$ in the integral case and $L=\lambda_1-\tfrac12$ in the half-integral case. The fixed constituent $84=V_{(1,1,1,0)}\subset F$ has the Cartan occurrence $V_\nu\subset84\otimes V_\rho$. Self-duality and tensor reciprocity give

$$
V_\rho\subset84\otimes V_\nu\subset F\otimes V_\nu.
\tag{15}
$$

The decisive point is $\nu_3=\lambda_4+1\ge1$. Therefore the [constant parity-seed construction](superspin-parity-seed.md) applies for every target $\lambda$, including integral $\lambda_3=\lambda_4=0$. It supplies a physical internal SU(2) type $\mu$ with

$$
V_\nu\subset V_\mu\otimes\mathcal H_\ell,
\qquad (-1)^\ell=\chi(-1)^L,
\qquad \mu=(\lambda_3,\lambda_4,0,0)+O(1).
\tag{16}
$$

Combining (14)–(16) gives exactly the occurrence in (8), with its prescribed sign. The $84$ shift is fixed. In particular, the two free Jacobi vectors carry the first two large rows while the SU(2) block pays only for the last two, up to bounded shifts.

## Explicit internal type

Write $\lceil x\rceil_b$ for the smallest integer at least $x$ congruent to the integer $b$ modulo two. Let $s$ be the constant physical fermion singlet, and let $t_B,t_C$ be the constant gauge-singlet fermion highest vectors of weights $(3,1,0,0)$ and $(\tfrac32,\tfrac12,\tfrac12,\tfrac12)$ constructed in the parity-seed note. The scalar harmonic highest polynomial $P_{(a,b,c)}$ exists for dominant nonnegative integers $a,b,c$ of common parity.

For integral $\lambda$, put

$$
\begin{aligned}
b_0&=\lambda_4+1,&
c_0&=b_0\bmod2,&
a_0&=\lceil\lambda_3+1\rceil_{b_0},&
\mu^{(0)}&=(a_0,b_0,c_0,0),\\
b_1&=\lambda_4,&
c_1&=b_1\bmod2,&
a_1&=\lceil\max\{\lambda_4,\lambda_3-2\}\rceil_{b_1},&
\mu^{(1)}&=(a_1+3,\lambda_4+1,c_1,0).
\end{aligned}
\tag{17}
$$

Use $P_{(a_0,b_0,c_0)}s$ and $P_{(a_1,b_1,c_1)}t_B$, respectively. The inner harmonic parities are $(-1)^{\lambda_2+\lambda_3}$ and its negative. By (14), their total signs are

$$
\chi_0=(-1)^{\lambda_1+\lambda_2+\lambda_3},
\qquad \chi_1=-\chi_0.
\tag{18}
$$

Choose $\mu^{(0)}$ if $\chi=\chi_0$ and $\mu^{(1)}$ otherwise. Both have second row exactly $\lambda_4+1$ and third row zero or one. Their first rows differ from $\lambda_3$ by at most three.

For half-integral $\lambda$, put

$$
b=\lambda_4+\tfrac12,
\qquad c=b\bmod2,
\qquad a=\left\lceil\max\{b,\lambda_3-\tfrac12\}\right\rceil_b,
\qquad
\mu=(a+\tfrac32,\lambda_4+1,c+\tfrac12,\tfrac12).
\tag{19}
$$

Use $P_{(a,b,c)}t_C$. Its restriction and that of $\nu$ share the distinct Spin(8) types

$$
(\lambda_3+1,\lambda_4+1,\tfrac12,\tfrac12),
\qquad
(\lambda_3+1,\lambda_4+1,\tfrac12,-\tfrac12).
\tag{20}
$$

Antipodal pullback exchanges their multiplicity lines, so both inner parities occur with this same $\mu$. Hence it works for both signs in (3). Every scalar triple $m$ in (17) or (19) satisfies the uniform bound

$$
\boxed{\|m-(\lambda_3,\lambda_4,0)\|_\infty\le2.}
\tag{21}
$$

These are exact nonzero physical highest vectors, not merely branching candidates. The constant seeds are gauge singlets, so the Gaussian trial has zero pointwise Yukawa expectation.

## Quantitative energy

The [fully anisotropic SU(2) Gaussian theorem](full-anisotropic-su2-remainder.md) supplies, for any such scalar triple and its fixed constant seed,

$$
e_2(\mu)
\le F(m_1,m_2,m_3)
+C\frac{(1+m_1)^{2/3}}{(1+m_2+m_3)^{1/3}}.
\tag{22}
$$

The fixed-displacement estimate from the same note applies uniformly through $\lambda_4=0$. Equation (21) therefore gives

$$
\left|F(m_1,m_2,m_3)-F(\lambda_3,\lambda_4,0)\right|
\le C\Omega_4(\lambda),
\qquad
\frac{(1+m_1)^{2/3}}{(1+m_2+m_3)^{1/3}}
\le C\Omega_4(\lambda).
\tag{23}
$$

The exact two-charge classical SU(2) formula is

$$
F(a,b,0)=3(ab/2)^{2/3}.
\tag{24}
$$

Combining (22)–(24) proves the last inequality in (3). The Gaussian estimate is an inequality for the actual $e_2(\mu)$; equation (24) does not identify a quantum energy with its classical comparison.

## Positive-energy lift

For completeness, the channel upper transfer does not require the unproved SU(4) exterior lower comparison, nor the restriction $\nu_3>2$ from the SU(3) threshold equality. It uses only positive-energy channel lifts.

Fix a contributing internal spectral value $e\ge0$ and a total energy $E>e$. Choose two positive relative energies with sum $E-e$, with their momentum ratio in the cone (11). Internal approximate spectral vectors may be chosen in a shrinking interval about $e$, carrying the desired ordinary type $\mu$. Their finite rotation orbit and finite normalized-Clifford orbit stay in that spectral interval. At $e=0$, one may instead use positive intervals tending to zero; if an actual internal kernel is used, its charges vanish and the direct recoupling described after (6) applies.

The Clifford rotations in (6) and the intertwiners (14)–(16) prepare angular amplitudes of exact channel superspin $\lambda$ and conjugation sign $\chi$. Complete the singleton exchange average before lifting. For every fixed internal approximation, cut it off in the common charge graph norm, and then send the cluster separation to infinity. The following SU(4) construction supplies the required vanishing charge defect; it does not presume an SU(4) exterior estimate.

Write the physical block configuration as

$$
X=R c+B+R^{-1/2}t,
\qquad
c=\operatorname{diag}(c_0,c_0,c_1,c_2),
\qquad 2c_0+c_1+c_2=0,
\tag{24a}
$$

where the traceless internal $B$ occupies the upper $2\times2$ block and stays in a fixed compact set $K$. Restrict the normalized center shape $c$ to a compact regular cone with every distinct center distance at least $c_*>0$. Its physical center separations are therefore at least $c_*R$. The five unordered connecting color pairs are $(1,3),(2,3),(1,4),(2,4),(3,4)$. For each pair the transverse oscillator has sixteen real bosonic coordinates and thirty-two real fermions. At physical frequency $R|c_a-c_b|$, its bosonic ground energy $8R|c_a-c_b|$ cancels its fermionic ground energy $-8R|c_a-c_b|$ exactly. The fermionic ground fills eight of the sixteen complex modes, so its central color charge is zero. The product of the five positive Gaussian and fermionic ground sections is thus even, neutral under the residual $U(1)^2$, and annihilated by all sixteen scalar-center fast charges. Residual SU(2) covariance combines the two pairs in each doublet; the product line is equivariant under the full block stabilizer.

These statements follow directly from the single-color-plane computation in the supplied [exact slice and neutral-fast-line lemma](../input/openai/threshold-bound-state/sections/04-fast-analysis.tex), now with $\dim\mathfrak n=10$ and eighty real transverse bosonic variables. On a chart choose a spatial axis separating the projected centers. The gauge slice Jacobian is exactly $j(b)=|\det_{\mathfrak n}\operatorname{ad}(b_e)|$, and unitary conjugation by its positive square root includes the density correction. For $b=c+B/R$, the inverse gauge matrix, the normalized density, their needed derivatives, and the fast-vacuum oscillator moments are uniformly bounded. Compactness of the center shape allows finitely many such charts. Their equivariant patching, the finite gauge-orbit average, and the already enforced singleton exchange do not change these estimates.

Here is an explicit scaling bound. Put $h=R^3$ and use the exact source formula

$$
Q_\alpha
=R^{-1}\bigl[\sqrt h\,E_\alpha(b)
+D^s_\alpha(h,0)+\mathcal R_\alpha(h,0)\bigr].
\tag{24b}
$$

Lift a fixed smooth internal graph-core amplitude and a center wave packet by the common vacuum $\chi(c,t)$. The leading term $E_\alpha(c)\chi$ vanishes. Since $b-c=B/R$ and the fast charge is smooth with first-order oscillator coefficients, its remaining contribution has norm $O_K(R^{1/2}R^{-1})=O_K(R^{-1/2})$. After the factor $R^{-1}$, the slow term is exactly the internal SU(2) charge plus the two free center charges; differentiating $\chi(c,t)$ costs $O(R^{-1})$. The source remainder contains only quadratic oscillator terms, $tp_t$, bounded Clifford and density terms, and $h^{-1/2}tp_b$. The first four cost $O(R^{-1})$. On a fixed physical graph core the scaled internal derivatives and the outgoing center phase have $p_b=O(R)$, so the last term costs $O(R^{-3/2})$. All constants involve only finitely many fixed internal derivatives and uniformly bounded Gaussian moments. A fast cutoff inside the slice has a vanishing Gaussian tail, including its charge commutator.

Consequently the resulting approximately isometric lift $\mathcal L_R$ obeys, on each such fixed slow packet and its finitely many required Clifford descendants,

$$
\bigl\|(Q_\alpha\mathcal L_R-\mathcal L_RQ^{211}_\alpha)f_R\bigr\|
\le C_{K,f,E}R^{-1/2}+o(1),
\qquad \alpha=1,\ldots,16.
\tag{24c}
$$

The center annulus and angular amplitudes have bounded physical first derivatives at fixed outgoing energy. Their leading radial charge symbol has square $E$, so applying (24c) to the prepared packet and its Clifford descendants gives a form Weyl sequence at $E$. This proves precisely the fixed-compact-internal SU(4) upper lift used here. It makes no estimate on arbitrary exterior states or on internal supports growing with $R$.

The normalized-charge comparison on a fixed positive window around $E$, proved in [superspin exterior threshold](superspin-exterior-threshold.md#first-order-transfer-controls-normalized-charges), transfers the prepared Clifford matrices and hence the Haar superspin projector. The ordinary rotation and conjugation covariance are exact. Applying the actual reducing joint projector thus changes the lifted sequence by $o(1)$ and preserves its form Weyl residual and weak convergence to zero. A diagonal choice removes the internal spectral and graph-norm approximation errors after each separation limit.

This argument uses a fixed positive total energy while each lift is performed. The constants may depend on $E$, the target label, and the chosen internal packet. No normalized-charge bound uniform at $E=0$ is needed. Sending contributing internal energies down to $e_2(\mu)$ and using closedness of essential spectrum gives

$$
[e_2(\mu),\infty)
\subset\sigma_{\mathrm{ess}}\left(H_4|_{\mathscr H^{W,+}_{4,\lambda,\chi}}\right).
\tag{25}
$$

All internal types in (17) and (19) are nonzero. In particular, their nonzero Gaussian trials cannot consist solely of the internal zero mode, which is an ordinary rotational singlet. If an internal bottom is continuous or zero, shrinking positive spectral packets suffice; internal compact resolvent is not an assumption of (25).

## Ordinary label

The exact full-operator Clifford decomposition on positive spectral support is $\mathscr H_4^+\simeq F\otimes\mathscr K_4$, and conjugation acts trivially on the active $F$. For a prescribed ordinary label $\lambda$, set

$$
\xi=\lambda+(2,0,0,0).
\tag{26}
$$

The Cartan occurrence $V_\xi\subset44\otimes V_\lambda$ and tensor reciprocity imply $V_\lambda\subset44\otimes V_\xi$. Thus every spectral value in exact superspin $(\xi,\chi)$ appears in ordinary $(\lambda,\chi)$, including its essential spectrum. The last three rows of $\xi$ equal those of $\lambda$. Moreover, (17)–(19) select exactly the same internal type: increasing $\lambda_1$ by two leaves the integral sign (18) and either half-integral choice unchanged. Equation (25) for $\xi$ therefore proves (3) and (2) for ordinary labels as well.

## Scope

The new exact information is the full-domain signed channel construction, the explicit physical SU(2) type, the two-vector model threshold formula (9), and its transfer as an upper bound for the actual SU(4) operator. The sharp classical coefficient survives every bounded fermionic and parity shift, with the ratio-independent error in (2).

The companion [SU(4) quantum internal lower bound](su4-quantum-internal-lower.md) now supplies the quantitative lower comparison for every decoupled physical proper channel, including $3+1$ and $2+2$. That is additional quantum input beyond the completed classical inequality. A lower comparison for the actual SU(4) essential spectrum, and hence identification of its threshold with the proper-channel minimum, still requires an SU(4) exterior argument. No conclusion about positive point spectrum follows from this upper construction.
