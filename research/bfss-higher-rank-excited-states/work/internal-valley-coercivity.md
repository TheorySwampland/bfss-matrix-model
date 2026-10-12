# Internal valley coercivity

Date: 2026-10-12. Status: new uniform SU(2) form coercivity derived from the scalar fast projection and invariant valley geometry. It lowers the internal reducing-space cutoff needed by the actual SU(3) moment argument. No individual-sector compactness hypothesis is used. The derivation has not been independently reviewed.

## Result

Let $H_2$ be the physical SU(2) BFSS Hamiltonian, with closed nonnegative form $q_2$, and let

$$
\Pi_{>2}=\mathbf1_{\{\text{ordinary Spin(9) type }\mu_2>2\}}.
$$

Write the physical internal coordinate as $B\in\mathbb R^{9\times3}$, put $\rho_B=(1+|B|^2)^{1/2}$, and use the source normalization

$$
H_2=T+V_4+V_F,\qquad T=-\frac12\Delta_B.
$$

There are finite constants $c,C>0$, uniform on the entire reducing sum $\operatorname{Ran}\Pi_{>2}$, such that

$$
\boxed{
\int\rho_B|u|^2\le C\bigl(q_2[u]+\|u\|^2\bigr),
\qquad
T[u]+V_4[u]\le C\bigl(q_2[u]+\|u\|^2\bigr).
}
\tag{1}
$$

The form inclusion of that whole reducing sum is compact. Its kernel is zero by the accepted statement that every SU(2) zero mode is an ordinary rotation singlet. Consequently

$$
g_*:=\inf\sigma(H_2|_{\Pi_{>2}})>0,
$$

and (1) strengthens to

$$
\boxed{
\int\rho_B|u|^2+T[u]+V_4[u]\le C_*q_2[u],
\qquad u\in\operatorname{Ran}\Pi_{>2}\cap D(q_2).
}
\tag{2}
$$

The constants are not explicit. This result does not replace the sharper numerical bounds established on $\Pi_9$; it supplies the same qualitative analytic controls on the larger space $\Pi_{>2}$.

As a consequence, the actual SU(3) threshold moment and reconstruction arguments extend from $\kappa_3\ge13$ to

$$
\boxed{\qquad \kappa_3>6.\qquad}
\tag{3}
$$

The cutoff comes from the unprojected extraction, which is used before any nonlocal superspin projection. It is not asserted to be optimal among all possible extraction constructions.

## Source and geometry

The inputs are the accepted [fast-slice and scalar-line identities](../input/openai/threshold-bound-state/sections/04-fast-analysis.tex), particularly Lemmas `lem:raw-estimates`, `lem:slice`, and `lem:fast-line`; and the quantitative consequence derived in [positive-energy fast projection](positive-energy-projection.md), equation (7). The latter says, on a fixed normalized scalar fast chart at physical radius $R$,

$$
\|(1-P_v)w\|
\le C R^{-1/2}\bigl(q_2[w]^{1/2}+\|w\|\bigr),
\tag{4}
$$

with one constant for all localized physical form-domain inputs. The argument for (4) uses the exact charge identity and its finite oscillator bounds. In the SU(2) two-singleton channel there is no internal block perturbation, so its base is exactly scalar and $P_v=P_0$ for every unit spinor $v$.

Here is a global invariant realization of that channel near the commuting cone. Regard $B$ as a real $9$-by-$3$ matrix. Its nonzero commuting locus is precisely the rank-one locus. Near that locus on a fixed annulus, the largest eigenline of $B^tB$ is simple. Locally choose a unit vector $n$ on that line and set

$$
a=Bn,\qquad Z=B-a n^t.
$$

Then

$$
Zn=0,\qquad a^tZ=0,
$$

so $Z\in a^\perp\otimes n^\perp$ is exactly normal to the rank-one manifold. The equivalence $(a,n)\sim(-a,-n)$ accounts for the sign choice. The nearest-rank-one projection and the ratio $|Z|/|a|$ are gauge- and Spin(9)-equivariant. A fixed sufficiently small tube $|Z|<\varepsilon|a|$ has smooth uniform geometry on the normalized annulus. The scalar center separation is bounded above and below there, giving the uniform fast oscillator gap required in (4).

The intrinsic change of slice preserves the quantitative concentration rate. For clarity, with $r=|a|$, $e=a/r$, $v=\delta a-e\,\delta r$, $w=\delta n$, and the covariant normal differential $\nabla Z$, its exact metric is

$$
|\delta B|^2=(\delta r)^2+|v-Zw|^2
+|rw-Z^tv/r|^2+|\nabla Z|^2.
$$

The exact density relative to $da\,d\Omega_n\,dZ$ is, up to the constant gauge-orbit and double-cover factor,

$$
j(a,Z)=r^2\det(I_2-Z^tZ/r^2).
$$

This is also the principal-axis density used in [SU(2) global occupation](su2-global-occupation-bound.md#exact-measure). On the normalized tube the inverse metric is smooth and uniformly bounded. After $Z=t/\sqrt h$, $h=R^3$, its derivative corrections have only the classes $tp_t$, $h^{-1/2}tp_a$, $h^{-1/2}t^2p_t$, and $h^{-1}t^2p_a$. The exact identity

$$
\nabla_Z\log j=-2r^{-2}Z(I_2-Z^tZ/r^2)^{-1}
$$

gives only the smaller $O(t/\sqrt h)$ fast density term. These are precisely the classes controlled in the intrinsic version of the concentration proof. Gauge derivatives reduce to the fixed finite Clifford action and these frame terms, so they introduce no angular-Casimir factor into its constants. Thus (4) applies in the intrinsic global geometry used here.

Use the exact positive orbit-slice density and the global scalar vacuum section to define fast contraction $T_R$. Its target is a subspace of

$$
L^2(\mathbb R^9_a;F_{16}),\qquad
F_{16}=44\oplus84\oplus128,
$$

with the physical Weyl condition. The source's scalar-line lemma supplies ordinary equivariance and no extra scalar permutation character. The target contains only ordinary types with $\mu_2\le2$: its angular representation is $F_{16}\otimes L^2(S^8)$, and the Spin(8) interlacing bound gives this second-row cutoff. A Weyl condition can remove representations but cannot add any. Therefore

$$
T_Rw=0,\qquad P_0w=0
\quad\text{for every tube-supported }w\in\operatorname{Ran}\Pi_{>2}.
\tag{5}
$$

This is a statement about the full reducing sum, not about an angular weight selected after a local chart cutoff.

For use of local fast frames, take a finite slow-only even partition on the projective center directions. Such multipliers can break an ordinary isotypic label, but

$$
T_R(\sigma_jw)=\sigma_jT_Rw=0
$$

holds before applying a local estimate. Hence every chart piece remains orthogonal to its scalar fast line without being assigned an angular label. The extra gradients cost $C/R$ and the summed IMS error is $O(R^{-2})$. This establishes the same estimate globally on the fixed tube. Local frames are only trivializations of the normal bundle; no invariance of an individual frame is required.

## Uniform annular inequality

Fix a physical annulus $R<|B|<2R$. Choose an invariant squared partition

$$
\zeta_{\mathrm{near}}^2+\zeta_{\mathrm{far}}^2=1,
$$

using the rank-one distance ratio, with the near component supported in the fixed small tube and the far component separated from the commuting locus. All gradients have size $C/R$. These invariant multipliers preserve $\Pi_{>2}$.

For $w=\zeta_{\mathrm{near}}u$, combine (4) with (5):

$$
\|w\|\le CR^{-1/2}\bigl(q_2[w]^{1/2}+\|w\|\bigr).
$$

For sufficiently large $R$, absorption gives

$$
q_2[w]\ge cR\|w\|^2.
\tag{6}
$$

No small fixed tube error proportional to $\|w\|$ remains from comparing different fast kernels: at rank two the slow base is exactly scalar.

On the normalized far support, the quartic potential is strictly positive. Homogeneity and compactness give $V_4(B)\ge c_\varepsilon R^4$. The finite-dimensional Yukawa matrix is linear in $B$, so $\|V_F(B)\|\le C R$. Thus, for large $R$,

$$
q_2[\zeta_{\mathrm{far}}u]
\ge(c_\varepsilon R^4-CR)\|\zeta_{\mathrm{far}}u\|^2
\ge cR\|\zeta_{\mathrm{far}}u\|^2.
\tag{7}
$$

The exact scalar IMS identity subtracts only $CR^{-2}\|u\|^2$. Equations (6)–(7), including the finite frame partition where needed, prove

$$
\boxed{
q_2[u]\ge c_0R\|u\|^2,
\quad
\operatorname{supp}u\subset\{R<|B|<2R\},
\quad u\in\operatorname{Ran}\Pi_{>2},
\quad R\ge R_0.
}
\tag{8}
$$

All constants are independent of the ordinary angular label and of how many labels occur in $u$.

## Global form coercivity

Choose a radial squared partition into one fixed compact ball and dyadic annuli. Radial multiplication preserves the whole reducing sum. Its total squared gradient is bounded, while on the annulus at radius $R$ it is $O(R^{-2})$. Apply (8) to every exterior piece and use $q_2\ge0$ on the inner piece. Summed IMS yields

$$
q_2[u]\ge c\int\rho_B|u|^2-C\|u\|^2.
\tag{9}
$$

For a general charge-form vector, the partition identity follows from the charge Leibniz rule and bounded overlap. Each localized charge norm is summable, with total $q_2[u]$ plus the bounded IMS error. Finite partial lower bounds and monotone convergence then prove the radial integral in (9), without assuming that integral beforehand.

On the invariant smooth core,

$$
T[u]+V_4[u]
=q_2[u]-\langle u,V_Fu\rangle
\le q_2[u]+C\int\rho_B|u|^2.
$$

Combining with (9) proves the second inequality in (1). It extends to the full reducing form domain by closure and lower semicontinuity of the nonnegative kinetic and quartic forms.

There is an appropriate smooth core for this extension. The ordinary reducing projection commutes with the ambient scalar Laplacian and with radial cutoffs. Hence it is bounded on every ambient Sobolev space and preserves support in a fixed ball; applied to a smooth compact physical vector, its output is again smooth, compact, and physical. Rotational reduction of the charge form therefore permits approximation within $\Pi_{>2}$. No separate kinetic bound is assumed to establish (1).

For a form-bounded sequence in $\Pi_{>2}$, (1) gives a bounded ambient $H^1$ norm and uniform spatial tightness. Local Rellich compactness in $\mathbb R^{27}$, with finite fermion fiber, then gives compactness of the entire form inclusion. This proves compact resolvent on the entire direct sum before identifying any individual spectrum.

The accepted zero-mode theorem places every physical SU(2) zero mode in the ordinary singlet, outside $\Pi_{>2}$. A nonnegative compact-resolvent operator with zero kernel has a strictly positive lowest spectral value. Thus $g_*>0$, and $\|u\|^2\le g_*^{-1}q_2[u]$ absorbs the additive term in (1), proving (2).

## Lower superspin cutoff

Let a positive-energy SU(3) eigenvector have exact superspin $\kappa_3>6$, or belong to the entire reducing sum of such superspins. Every vector of its finite normalized-charge orbit has ordinary support

$$
\lambda_3\ge\kappa_3-2>4.
$$

The invariant global scalar extraction preserves this ordinary support. The unprojected $2+1$ branching inequality then gives

$$
\mu_2\ge\lambda_3-2\ge\kappa_3-4>2.
\tag{10}
$$

Thus the unprojected coefficient lies in $\Pi_{>2}$. The singleton scalar coefficient vanishes because every source ordinary type has $\lambda_3>4$. These are the only numerical angular restrictions needed in the actual complement reconstruction.

Equation (2) now replaces the earlier explicit $\Pi_9$ coercivity in all uses of the internal commutator, internal derivatives, and internal radius. Equation (1) alone is enough for the unprojected first-moment argument, since its retained bounds permit $q_s+\|\cdot\|^2$. The strictly positive gap $g_*$ additionally supplies the gapped normalized-charge estimates used for exact-superspin projection and angular-refined higher moments. The original physical type projection is not asserted to commute with the charges: energy support is transferred using the full operator $H_2$, which does commute with the slow charges.

Consequently [threshold complement reconstruction](threshold-complement-reconstruction.md) and [threshold channel decay](threshold-channel-decay.md) apply throughout (3), with $\Pi_{>2}$ and $g_*$ replacing $\Pi_9$ and its explicit gap $4$. In particular every such eigenfunction has all spatial moments $p<5$, including admitted internal thresholds, and the angular and multipole refinements remain valid.

The unprojected residual estimate is uniform over the entire high-superspin reducing sum: it uses the uniform constants in (1), the same regular-region gap, and the complementary inverse chosen by an upper energy bound. Applying the threshold-uniform division theorem directly to $L\psi$, without an exact channel superspin projector, gives a uniform first-moment estimate for $0<E\le E_{\max}$. The normalized source charge words have norm $\|\psi\|$, and their unnormalized charge images have norm $\sqrt E\|\psi\|$; no inverse energy factor occurs on this unprojected route. The same ambient Rellich argument therefore gives

$$
\boxed{
\sum_{0<E\le E_{\max}}
\dim\ker\bigl(H_3|_{\{W:\,\kappa_3>6\}}-E\bigr)<\infty
\quad\text{for every finite }E_{\max}>0.
}
\tag{11}
$$

Equation (11) counts the whole high-superspin reducing sum, including both color signs, and excludes accumulation of its point eigenvalues at zero as well. It is a statement about actual point eigenspaces; it makes no finite-rank claim for the full spectral projection onto $(0,E_{\max}]$, which may contain continuous spectrum.
