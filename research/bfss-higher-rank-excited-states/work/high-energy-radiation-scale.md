# High-energy radiation scale

Date: 2026-10-13. Status: new channel-growth theorem, exact free transmission asymptotic, and an actual obstruction to moving the vacuum exterior inverse inward at high energy. These are deductions from the unit's established channel and SU(2) results, not an independent review of those results. The root [ENTRY.md](../ENTRY.md) has been read in full. No positive SU(3) eigenvalue, radiation injectivity theorem, or high-energy absence theorem is obtained.

## Result

Fix an exact SU(3) superspin label $\kappa$ with $\kappa_3>2$ and a canonical conjugation sign $\chi$. There is a physical internal SU(2) family

$$
\mu_a=(a,u,v,d),\qquad a\in a_0+2\mathbb Z_{\ge0},
\tag{1}
$$

with fixed lower tail, and an admitted relative harmonic degree $\ell_a=a+O(1)$, such that its actual lowest internal eigenvalue satisfies

$$
\boxed{e_a=c\,a^{2/3}+o(a^{2/3}),\qquad c>0.}
\tag{2}
$$

Every member is an actual positive child point energy and an allowed breakup threshold in the fixed parent signed sector. The child eigenfunctions and their scalar relative waves define distinct channels even if energies of different child types happen to coincide. In particular, the number of open radial channels, with the fixed parent magnetic factor removed, obeys

$$
\boxed{\liminf_{E\to\infty}\frac{n_{\rm open}(E)}{E^{3/2}}
\ge\frac1{2c^{3/2}}>0.}
\tag{3}
$$

The same conclusion holds in every fixed ordinary signed sector with $\lambda_3>4$: select one of its finitely many exact superspin constituents and use the same family. This is a lower bound from one child state per first-row value; radial child excitation and other tails can only increase the count.

For any fixed $0<\theta<1$, choose members with $e_{a(E)}/E\to\theta$. Their open wave numbers and centrifugal turning radii satisfy

$$
\begin{aligned}
\ell_{a(E)}&=C_\theta E^{3/2}(1+o(1)),
&C_\theta&=(\theta/c)^{3/2},\\
k_{a(E)}&=\sqrt{2(1-\theta)}\,E^{1/2}(1+o(1)),\\
r_{{\rm turn},a(E)}
&=\frac{C_\theta}{\sqrt{2(1-\theta)}}E(1+o(1)).
\end{aligned}
\tag{4}
$$

Thus fixed total parent angular type does not imply bounded relative angular momentum at high energy. The large internal and outer angular momenta can combine into a fixed total type. A family of open channels has turning radius of order $E$, even though the quartic core scaling is $E^{1/4}$.

This scale also has an actual exterior meaning. A physical exterior projection retaining only the scalar fast vacuum and its covariant rank-one continuation, with any internal spectral window, cannot have its complementary form bounded below by $E$ on an exterior beginning at $R(E)=o(E)$. A neutral fast scalar excitation supplies a complementary test of energy $o(E)$. The proof below concerns precisely the vacuum projection used in the existing exterior construction; it does not assume that every possible energy-dependent multilevel projection has the same limitation.

## Fixed-parent channel tower

In the exact channel trivialization, the parent multiplicity Hamiltonian is $H_2-\Delta_y/2$ and the representation is the ordinary internal SU(2) representation tensored with scalar harmonics. The relative harmonic sign is $(-1)^\ell$. These statements are established in [low-rank superspin channel](low-rank-superspin-channel.md). The [physical parity seed](superspin-parity-seed.md) supplies at least one physical internal label

$$
\mu^{(0)}=(a^{(0)},u,v,d)
$$

and a degree of sign $\chi$ occurring in $V_{\kappa}\subset V_{\mu^{(0)}}\otimes\mathcal H_\ell$. The exact harmonic rule implies $u\ge\kappa_3>2$.

Increase only the first child row, in steps of two. The [harmonic multiplicity polynomial](minimal-channel-orbit.md) is symmetric in its two representation labels. Once $a\ge\kappa_1$, all its factors except its leading monomial are independent of $a$:

$$
P_{\kappa,\mu_a}(t)=t^{a-\kappa_1+\sum_{i=2}^4|\kappa_i-\mu_i|}
\prod_{i=1}^3(1+t^2+\cdots+t^{2d_i})
(1+t+\cdots+t^{2\min(\kappa_4,d)}).
\tag{5}
$$

In particular,

$$
\boxed{P_{\kappa,\mu_{a+2}}(t)=t^2P_{\kappa,\mu_a}(t).}
\tag{6}
$$

Here $d_1=\kappa_1-\max(\kappa_2,u)$, $d_2=\min(\kappa_2,u)-\max(\kappa_3,v)$, and $d_3=\min(\kappa_3,v)-\max(\kappa_4,d)$. Feasibility is preserved while $a$ increases toward $\kappa_1$, because its only varying interlacing bound improves. The parity of the leading exponent is preserved by an even first-row increment. Hence the original sign survives, and a fixed admitted monomial gives $\ell_a=a+\delta$ with one fixed integer or half-integer offset $\delta$ such that $\ell_a$ is always an integer.

It remains to keep the internal labels physical and to identify their energy scale. Use the physical principal-axis oscillator decomposition of [SU(2) fixed-tail channel branch](su2-fixed-tail-channel-branch.md). At each fixed occupation it is a finite Spin(8) module. Its interlacing conditions with $(a,u,v,d)$ become independent of $a$ for large $a$; the disconnected normalizer extension depends only on the parity of $a$ and is therefore fixed on the sequence (1).

The physical starting type has a nonzero coefficient in some finite oscillator level. One way to see this is to restrict a nonzero smooth equivariant vector to a principal-axis chart and use the complete Hermite expansion in the transverse coordinates. A nonzero coefficient occurs at a finite level, and every coefficient keeps the physical normalizer condition. A polynomial physical representative may be used to ensure nonzero restriction to the open principal cone. Once this witness level is fixed, only finitely many smaller levels can compete. Above the largest first Spin(8) weight in those finitely many fibers, their occurrence conditions all stabilize. Consequently

$$
N_{\min}(a,u,v,d)=N_0
\tag{7}
$$

for all sufficiently large $a$ in the chosen step-two sequence. Since $u>2$, the scalar vacuum is absent and $N_0>0$. Neutrality makes $N_0$ even.

The actual [fixed-tail oscillator asymptotic](su2-fixed-tail-oscillator-asymptotic.md) now gives (2), with

$$
\boxed{c=\frac32(\sqrt2N_0)^{2/3}.}
\tag{8}
$$

The entire physical SU(2) sum with second row greater than two has compact resolvent and no zero mode, by [internal valley coercivity](internal-valley-coercivity.md). Thus its sector bottom $e_a$ is an actual positive eigenvalue, rather than just a variational channel energy. The family does not need a claim that $e_a$ is monotone.

For every $\epsilon>0$, sufficiently large $a$ satisfy $e_a\le(c+\epsilon)a^{2/3}$. All sequence members with $a<(E/(c+\epsilon))^{3/2}$ therefore provide open channels. Counting their step-two first rows and then letting $\epsilon\downarrow0$ proves (3). Given $\theta$, take the nearest allowed first row to $(\theta E/c)^{3/2}$; (2) and $\ell_a=a+\delta$ prove (4), where the transformed radial centrifugal coefficient is $(\ell+3)(\ell+4)/2r^2$.

For an ordinary label $\lambda_3>4$, every exact superspin constituent in $F_{256}\otimes V_\kappa$ obeys $\kappa_3>2$. The [ordinary/superspin operator relation](ordinary-superspin-threshold-relation.md) preserves the same conjugation sign and copies the constituent channel into the ordinary sector. Choosing any one constituent proves the asserted ordinary consequence. No local boundary projector for exact superspin is used.

## Uniform free tunnelling calculation

The free radial outgoing function with $L=\ell+3$ is

$$
h_L(x)=e^{ix}\sum_{j=0}^{L}\frac{i^j(L+j)!}{j!(L-j)!(2x)^j},
\qquad x=kr.
\tag{9}
$$

The [fixed-tail radiation calculation](fixed-tail-radiation-tunnelling.md) gives

$$
|h_L(x)|^2=\sum_{j=0}^Lc_{L,j}x^{-2j},\qquad
c_{L,j}=\frac{(L+j)!}{(L-j)!}\frac{\binom{2j}{j}}{4^j}.
\tag{10}
$$

Here $x$ also grows with the energy, so its earlier fixed-$x$ asymptotic cannot simply be substituted. The positive coefficient formula yields a uniform substitute. Since

$$
\frac{c_{L,j}}{c_{L,j-1}}
=(L+j)(L-j+1)\frac{2j-1}{2j},
$$

iteration backward from $c_{L,L}=[(2L-1)!!]^2$ gives

$$
\frac{c_{L,L-q}}{c_{L,L}}\le\frac{(2/L)^q}{q!}.
$$

Thus, for every $L\ge1$ and $x>0$,

$$
1\le
\frac{|h_L(x)|^2}{[(2L-1)!!]^2x^{-2L}}
\le\exp(2x^2/L).
\tag{11}
$$

For the unit radial boundary value, the outgoing flux coefficient is

$$
d_L(k,R)=\sqrt{k/2}\,|h_L(kR)|^{-1}.
$$

Stirling's formula and (11) give the explicit two-sided logarithmic estimate

$$
\boxed{
\log d_L(k,R)=\tfrac12\log k-\log2
-L\log\frac{2L}{e kR}+\varepsilon_L(kR),
\quad
-\frac{(kR)^2}{L}-\frac C L
\le\varepsilon_L(kR)\le\frac C L.
}
\tag{12}
$$

Apply (12) to the actual admitted channel family (4), but to its **free radial channel equation**. If $R(E)=A E^\beta$ with fixed $A>0$ and $\beta<1$, then

$$
\boxed{
\lim_{E\to\infty}
\frac{\log d_{L_{a(E)}}(k_{a(E)},AE^\beta)}{E^{3/2}\log E}
=-(1-\beta)C_\theta.
}
\tag{13}
$$

Indeed $\log(2L/(e kR))=(1-\beta)\log E+O(1)+o(1)$, and the error in (12) is $O(E^{2\beta-1/2})=o(E^{3/2}\log E)$. The possible $o(1)$ in $L/E^{3/2}$ prevents replacing the remainder in (13) by $O(E^{3/2})$ without a rate in (2); the limit formulation retains exactly the proved precision.

At the quartic core radius $R=AE^{1/4}$, this gives

$$
\log d=-\tfrac34 C_\theta E^{3/2}\log E
+o(E^{3/2}\log E).
\tag{14}
$$

This is a transmission coefficient for the mathematically exact free channel equation, continued to the chosen radius. It is **not** an actual BFSS conormal estimate at that radius. A child of growing energy is not uniformly confined inside that small interface, and the existing vacuum Feshbach theorem does not apply there uniformly. Equations (13)–(14) diagnose the scale lost by a proposed free extrapolation; they are not bounds on the actual width of a BFSS resonance or eigenstate.

The relevant child radius agrees with (4). The upper construction underlying (2) places the physical SU(2) trial near

$$
r_a=\left(\frac{a^2}{\sqrt2N_0}\right)^{1/3}\asymp a^{2/3}\asymp E.
\tag{15}
$$

Equation (15) is a proved location of the asymptotically sharp child trial. Without an additional concentration argument it is not asserted as a uniform localization theorem for the exact child eigenfunction. It already shows why a small fixed quartic-core ball does not contain the available sharp internal construction. For that construction the child size and the outer turning radius have a nonzero fixed ratio at $e_a/E\to\theta$: the turning region is a collision-overlap scale, not automatically a deep $2+1$ tube with $|B|/r\to0$. A uniform actual pair-tube argument has to control this ratio or move the interface farther out.

## Actual vacuum-complement obstruction

The scalar-center SU(3) fast oscillator has $32$ real bosonic coordinates and frequency $\rho(r)=\gamma r$, where $\gamma>0$ is fixed by the normalized center coordinate. Its filled fermion ground cancels the bosonic zero-point energy. The exact neutral oscillator statement is recorded in [occupied fast fiber](occupied-fast-fiber.md).

In orthonormal real bosonic creation coordinates define

$$
A^\dagger=\tfrac12\sum_{j=1}^{32}(a_j^\dagger)^2,
\qquad
\chi_q=\frac{(A^\dagger)^q\chi_0}{\sqrt{q!(16)_q}}.
\tag{16}
$$

The $\chi_q$ are orthonormal, and $H_f\chi_q=2q\rho\chi_q$. The creator is invariant under the real orthogonal transformations induced by Spin(8), residual SU(2), and residual U(1). It also respects the conjugation covariance of the vacuum. Hence replacing $\chi_0$ by $\chi_q$ preserves any ordinary angular/sign coefficient already admitted by the scalar fast-vacuum channel. In particular, every fixed ordinary sector under consideration contains this scalar excitation tower; a claim for a sector absent from the vacuum coefficient space would require a different argument.

For clarity, the frozen fiber already yields the exact necessary count

$$
\dim\mathbf1_{[0,E]}(H_f)\big|_{\operatorname{span}\{\chi_q\}}
=1+\left\lfloor\frac{E}{2\gamma r}\right\rfloor.
\tag{17}
$$

Thus the symmetry restrictions do not keep the low fast fiber finite uniformly when $E/r\to\infty$. Moreover, a rank-$m$ frozen fiber projection has a nonzero orthogonal vector in $\operatorname{span}\{\chi_0,\ldots,\chi_m\}$, so its complementary fast-form bottom is at most $2\gamma rm$. A gap above $E$ requires rank at least the count in (17). This is an exact frozen-fiber statement, not a min–max assertion for an arbitrary slowly varying physical projection.

There is also an actual consequence for the existing vacuum projection. Fix one nonzero smooth compact internal/angular coefficient in the desired ordinary signed channel. Place its outer radial part on $r\in[s,2s]$ with a normalized smooth profile varying on scale $s$, and replace the fast vacuum by $\chi_1$. Cut the oscillator off smoothly inside a fixed scalar tube and pull back through the exact slice density. Use a deep pair chart containing the fixed compact internal support: at sufficiently large $s$, other global chart columns either represent the same intrinsic vacuum image or vanish there.

Orthogonalize its fast factor against the actual cut covariant section at every slow point. Smoothness and fixed-order oscillator bounds of [the covariant fast line](covariant-fast-moment.md) make that section differ from the scalar reference by $O(s^{-1})$ in every prescribed oscillator graph, since $B$ is fixed and the dimensionless internal coordinate is $B/s$. The scalar factors $\chi_0,\chi_1$ are orthogonal, so the subtraction is $O(s^{-1})$, in addition to the superpolynomially small fast-cutoff error. The result stays nonzero; its parameter derivative and charge bounds remain of the same order. Exact covariance of the section makes the orthogonalization preserve the ordinary label and sign.

The resulting normalized actual physical vector $u_s$ is orthogonal to the entire cut fast-vacuum image. It is therefore orthogonal to the smaller image of **any** finite internal window used in [global exterior Feshbach reduction](global-exterior-feshbach.md). Its actual form obeys

$$
\boxed{q_{H_3}[u_s]\le C s+C.}
\tag{18}
$$

Only a fixed oscillator level is needed for (18). In the exact charge expression, the fast term has norm $O(s^{1/2})$, the fixed internal term has norm $O(1)$, and radial, angular, density, and gauge-remainder terms have norm $O(1)$ or smaller. Squaring the sum gives (18) without needing cancellation of the fast/slow cross term. More concretely, physical fast coordinates have size $s^{-1/2}$, their derivatives have size $s^{1/2}$, the center-fast quartic potential has expectation $O(s)$, and the full Yukawa multiplier is $O(s+1)$ on the supported trial. The exact orbit–slice metric and density are uniformly controlled on its compact angular atlas and fixed internal support. A polynomial in the oscillator variables times the Gaussian makes all cutoff errors smaller than every power of $s^{-1}$. This is the same physical pullback used in [channel analysis](channel-analysis.md), with one fixed nonvacuum oscillator factor instead of the vacuum.

Suppose now that the exterior begins at $R(E)=o(E)$ and its vacuum complementary compression satisfies $L_c(E)\ge E$ for all sufficiently large $E$. Choose

$$
s(E)=\max\{C_0R(E),E^{1/2}\},
$$

where the fixed $C_0$ places the entire supported trial outside the interface. Then $s(E)\to\infty$ and $s(E)/E\to0$. The vector $u_{s(E)}$ belongs to the complementary exterior form domain and satisfies

$$
\frac{q_{H_3}[u_{s(E)}]}E\longrightarrow0,
\tag{19}
$$

contradicting the asserted lower bound. More generally the same contradiction applies along any sequence with $R(E)/E\to0$. Consequently, for this vacuum projection, a complementary gap at the target energy requires

$$
\boxed{\liminf_{E\to\infty}R(E)/E>0.}
\tag{20}
$$

The constants in (18) need not be evaluated for this necessary scale. The actual growing-window construction uses the larger sufficient radius $R\asymp(1+E)^6$ in [high-energy first-row cutoff](high-energy-first-row-cutoff.md). Equation (20) gives a lower obstruction to radius optimization, not a proof that the sufficient exponent can be reduced to one.

The same fixed-level argument defeats every fixed occupation truncation on an $o(E)$ exterior by choosing the first scalar tower member above its retained occupation. It does not defeat an occupation cutoff growing with $E/r$, and it does not justify a rank bound for an arbitrary base-dependent projection: a pointwise low-dimensional projector can have infinite-dimensional global range, so that additional claim would need control of its dependence on the slow variables.

## Actual collar occupation count

There is a useful growing-level version that does not invoke a complementary projection. Fix the same ordinary signed slow coefficient, compactly supported in $|B|\le B_0$, and a radial collar $R<r<2R$. Freeze the fast oscillator frequency at $\gamma R$ throughout the collar. Let $\mathscr T_{R,M}$ be the span of its first $M+1$ scalar levels (16), multiplied by that coefficient and by one normalized smooth radial profile. Freezing the frequency avoids differentiating a growing occupation projection in $r$.

On this whole finite span, oscillator creation/annihilation bounds give

$$
\begin{aligned}
\|\nabla_Zu\|^2&\le C R(M+1)\|u\|^2,\\
\|Zu\|^2&\le C(M+1)R^{-1}\|u\|^2,\\
\||Z|^2u\|^2&\le C(M+1)^2R^{-2}\|u\|^2.
\end{aligned}
\tag{21}
$$

Here $Z$ is the physical fast coordinate. Cut off at $|Z|<\delta R$ with a fixed small $\delta$. Higher oscillator moments bound the squared operator norm of the discarded part by $C_s[(M+1)/R^3]^s$ for each fixed integer $s$. Thus, if $(M+1)/R^3\to0$, the cutoff Gram matrix tends to the identity. Normalize by its inverse square root before pulling back to the actual physical slice.

The actual upper form estimate is

$$
\boxed{q_{H_3}[u]\le C\left[R(M+1)+1+\frac{(M+1)^2}{R^2}\right]\|u\|^2,
\qquad u\in\mathscr T_{R,M}.}
\tag{22}
$$

The constants depend on the chosen fixed coefficient and tube width, and are independent of $R,M$ in the stated regime. To obtain (22), use the exact orbit–slice differential on $|B|\le B_0$, $|Z|<\delta R$. After rescaling the orbit tangent variable by $R$, its off-diagonal blocks are $O(\delta)+O(B_0/R)$, so its inverse is uniformly bounded. Gauge derivatives act by fixed finite fermion matrices, with an additional factor $R^{-1}$. The exact density correction has logarithmic derivatives $O(R^{-1})$ on this tube. The physical kinetic form is consequently bounded above by a constant times the slow and fast coordinate derivative forms plus $R^{-2}\|u\|^2$. The fixed slow profile and the fast vacuum spinor have bounded slow/angular derivatives; scalar radial oscillator excitations introduce no additional angular derivative. Finally

$$
V_4\le C(1+R^2|Z|^2+|Z|^4),
\qquad \|V_F\|\le C(R+1+|Z|)
$$

on the supported coefficient. Combining these bounds with (21), and using the higher-moment estimate for cutoff derivatives, proves (22). No boson/fermion cancellation is used in this upper bound.

If

$$
E^{1/4}\ll R(E)\ll E,
\qquad M(E)=\lfloor\epsilon E/R(E)\rfloor,
$$

then $M/R^3=O(E/R^4)\to0$ and $M^2/(R^2E)=O(E/R^4)\to0$. Choose one fixed sufficiently small $\epsilon>0$. Equation (22) places the entire trial space strictly below $E$ for all sufficiently large $E$, and its dimension is at least $cE/R$. By the min–max principle the actual Dirichlet Hamiltonian on a bounded invariant collar containing its support has

$$
\boxed{N_{{\rm collar},\lambda,\chi}(E)\ge c_{\lambda,\chi}\,E/R(E).}
\tag{23}
$$

This is an actual bounded-domain counting statement in the fixed parent ordinary signed sector. It neither supplies global bound states nor proves that an arbitrary slow-variable-dependent fiber projection misses one of these states. That latter inference would mistake the fiber rank for the dimension of its global range.

## Consequence for high-energy matching

Under the exact rescaling $X=E^{1/4}Y$,

$$
E^{-1}H_3=-\frac{h^2}{2}\Delta_Y+V_4(Y)+hV_F(Y),
\qquad h=E^{-3/4}.
\tag{24}
$$

The physical scale $r\asymp E$ becomes $|Y|\asymp h^{-1}$. Equations (4) and (20) identify two separate reasons for this same remote scale: large internal/relative angular momenta in actual admitted channels, and the failure of vacuum-complement coercivity inside that radius. The channel-count lower bound (3) is of order $h^{-2}$, while the frozen scalar tower count at a fixed scaled radius is of order $h^{-1}$. The former counts distinct internal angular channels; the latter counts fast neutral occupations. They are not interchangeable multiplicities.

The [exact finite matching theorem](finite-core-radiation-matrix.md) remains valid at each fixed energy. Its finite dimension and exterior radius cannot be held fixed by simply fixing the parent angular label. In particular, any chosen finite reduction whose radiation matrix is onto all open amplitudes must have at least $n_{\rm open}(E)\gtrsim E^{3/2}$ coordinates. The [existing boundary-surjectivity statement](bfss-boundary-radiation-rank.md) permits sufficiently large reductions to retain all rows; it supplies no uniform fixed-dimensional chart as $E\to\infty$.

A possible high-energy absence proof must therefore control propagation to this growing channel region, or replace the scalar-vacuum elimination by an occupation-resolved construction before taking a semiclassical limit. The ordinary compact-$Y$ principal symbol and fixed-radius free boundary estimates do not accomplish that propagation. The new results make the scale and channel proliferation precise; they leave the actual injectivity of $T_E$ on $\ker A_E$ undecided.
