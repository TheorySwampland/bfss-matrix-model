# Ordered live reference heat review

**Verdict: passed.** All 35 numbered displays, the complete-child repair, the charge-uniform bosonic comparison, the sequential dressing coefficients, the actual Dirichlet closure, the projected heat statement, and the near-unit parameter choice in [ordered live reference heat](ordered-live-reference-heat.md) passed independent review and the final transcription check. The theorem is an actual local comparison on its stated domain. It does not establish a global covering estimate or the thermal limits in the [problem](../input/problem.md).

Lacia read the full [entry](../ENTRY.md) and problem. The new freezing and assembly arguments were reviewed independently before their promotion, with the detailed check preserved in [the review record](../msg/live-frozen-family-review18.md). A separate delegated check verified the projected heat and containing-domain argument. The [ordered fermion dressing review](ordered-fermion-dressing-review.md) and [ordered bosonic squeeze review](ordered-bosonic-squeeze-review.md) supply the already completed audits of those inputs; their settled proofs were not repeated during the final transcription check.

## Parameter and input

The source retains every relevant domain hypothesis: the ordered spectral box, both physical cross-coordinate Gram caps, the optional curvature-column restriction, `0<δ<1`, `0<η,θ_F,θ_B<1`, and the final positive coefficient `γ_B>0`. The theorem is conditional on the indicated invariant open domain. At endpoint choices that leave no nonempty interior, it does not assert otherwise.

The two choices of bosonic error constant agree with the reviewed squeeze source. Its small-transverse constant satisfies

\[
\bigl[24\sqrt{2k}\,a(a+1/2)\bigr]^2
=1152k a^2(a+1/2)^2,
\]

so source (8) has the correct coefficient. On the general box, `β_q` depends affinely on the smaller block rank; under `b≤[32(a+1)]^{-1}`, `β_*` is independent of both ranks. These distinctions are preserved in the separation condition and final scope.

For `θ_F=θ_B=1/2`, source (9) becomes

\[
\gamma_B=\frac\kappa{\sqrt g}
-\frac{\kappa^2\beta_{\rm sq}}{2r^3}.
\]

Thus the stated sufficient condition `r³≥κβ_sq√g` gives `γ_B≥κ/(2√g)` exactly. The independent requirement `δ<1`, equivalent to `r>(2L)^{2/3}`, remains in force.

The full fermion dressing input uses the final reviewed constant `622080pq/r²`. The bosonic input applies on the entire fast Hilbert space with the exact transported physical support. Neither input is a vacuum projection.

## Angular freezing and child repair

Let `Q_Y=Σ_jY_j²`. Its two diagonal blocks are precisely the two Gram matrices in the physical cap, so `||Q_Y||≤L²/r`. For a cross anti-Hermitian matrix `K`,

\[
\sum_j\|[K,Y_j]\|_{\rm HS}^2
\le2\sum_j\bigl(\|KY_j\|_{\rm HS}^2+\|Y_jK\|_{\rm HS}^2\bigr)
\le4\|Q_Y\|\,\|K\|_{\rm HS}^2.
\]

The physical real inertia has `E≥r²I`. Consequently source (11) is the exact bound `||C_YE^{-1/2}||²≤4L²/r³=δ²`, with no missing realification factor.

Apply the elementary vector inequality to

\[
x=E^{-1/2}(\ell f-D^*P_Yf),\qquad
y=E^{-1/2}C_Y^*P_Bf.
\]

Since angular and block kinetic forms have the same physical coefficient `1/(2N)`, their comparison is exactly

\[
q_{\rm ang}\ge\kappa q_{{\rm ang},0}
-\frac{\kappa\delta^2}{\delta}q_{T_B}
=\kappa q_{{\rm ang},0}-\delta\kappa q_{T_B}.
\]

This compares the actual differentiated vector directly. It does not expand the live square, and therefore does not omit a coefficient derivative or moving divergence.

The coherent curvature and full mixed-fermion inputs retain `κH_ch` and `(1−η)F_ex`, while incurring exactly the two losses in source (13). The next identity is literal:

\[
\kappa H_{\rm ch}-\delta\kappa T_B
=\kappa^2H_{\rm ch}
+\delta\kappa(V_{\rm int}+F_s).
\]

The scalar bound on `F_s` is valid on the complete slow Fock space. Fixing one opposite-block eigenvalue shows that the distinguished internal diameter is at most `(a−1)r`, and hence at most the weaker `ar` used in the source. For a transverse direction, `||D_j||≤br` controls every cross-block eigenvalue difference, giving internal diameter at most `2br`. The slow one-particle Dirac norm is therefore at most `(a+16b)r`. Its nonzero color space has dimension `p²+q²−2`, with sixteen spin components, and the Majorana minimum is `−¼Tr|𝒜_s|`. This proves

\[
F_s\ge-4(p^2+q^2-2)(a+16b)r,I.
\]

The relative central color contributes zero. In particular, the calculation includes rank-one children. Since `V_int≥0`, source (14) follows without any assertion that complete child energy dominates bare kinetic energy.

## Frozen excitation and remainder

The frozen charged annihilation identity in source (16) is valid for positive axial curl matrix `K` and arbitrary finite Hermitian charge components. Its only derivatives are in `Y`; every coefficient depending on `B` remains multiplication. The calculation uses `[(Π_fr)_i,Y_j]=−iδ_ijI`, without using commutation between two charge components or between charge and fast fermion operators.

Its nonnegative remainder includes the complete `ℓ*S^{-1}ℓ/(2N)` term. In particular, arbitrary correlations among block variables, cross variables, slow fermions, fast fermions, and finite external factors are allowed.

The fast rearrangement is

\[
\begin{aligned}
&\kappa(T_Y+T_{{\rm ang},0})+V_{\rm lin}+\epsilon_f\\
&\quad=\kappa\mathcal N_b^\ell
+(E_B+\epsilon_f)-\delta E_B+\delta V_{\rm lin}.
\end{aligned}
\]

There are `16pq` real fast coordinates. From `G≤gI` and `K≤k²r²I`, one gets `E_B≤8pqk√g r`. This proves source (17) in its physical trace normalization. The only discarded fast terms at this stage are the positive `δT_Y` and `δV_lin`.

The four contributions to source (19) check independently:

\[
\begin{aligned}
\delta\kappa B_s
&=\frac{8L\kappa(p^2+q^2-2)(a+16b)}{\sqrt r},\\
\delta E_B
&\le\frac{16Lpqk\sqrt g}{\sqrt r},\\
\frac\kappa\delta V_Y
&\le\frac{7Nq\kappa L^3}{8\sqrt r},\\
\frac{8N}{\eta r}|Y|^2
&\le\frac{16NqL^2}{\eta r^2}.
\end{aligned}
\]

Thus source (18) has coefficient `κ²` on every term of the complete child Hamiltonian, `κ` on the complete charged bosonic excitation, `1−η` on the complete fast fermion excitation, and one on both scalar masses.

The allowance is `O(N²/√r)` for fixed geometric constants. Its slow fermion contribution is not uniformly `O(pq/√r)` for unbalanced splits. The separate curvature defect is controlled by `ρpq/r²` only under source (6). The alternative box bound `√2(a²+b²)pqr` is valid but need not decay with separation. The source preserves both distinctions.

## Charge-uniform reference number

Source (20) is the exact Woodbury square identity on Hilbert-space-valued covectors with

\[
u_f=(P_Y-iNAY)f.
\]

Using `ΩG^{-1/2}=G^{1/2}A`, its left side is the frozen annihilation square plus the retained orbital remainder. Its right side is

\[
\|u_f\|^2+\|E^{-1/2}(\ell f-D^*u_f)\|^2.
\]

This is an identity of vector norms and introduces no operator commutator. Dropping the second norm gives

\[
q_{\mathcal N_b^\ell}[f]
\ge\frac1{2N}\|(P_Y-iNAY)f\|^2
=\|A^{1/2}a_Af\|^2
\ge\frac r{\sqrt g}\|a_Af\|^2.
\]

The squeeze `Y=√r A^{-1/2}z` sends `P_Y` to `r^{-1/2}A^{1/2}P_z` and hence sends `a_A` exactly to `a_0`. The final coefficient in source (24) is therefore the strongest reviewed value `1/√g`.

The proof does not estimate the external charge itself and remains valid after any finite fermion conjugation depending only on `B`. Noncommuting charge components and mixing between slow and fast fermion factors cause no change.

## Sequential dressing

The two complete dressings commute as unitaries because they act on separate fast factors and do not differentiate `B`. Their child derivative errors are handled sequentially through the reviewed coherent supercharge inequalities.

After the fermion step, the child coefficient is `κ²θ_F` and its scalar loss is `622080κ²θ_Fpq/[(1−θ_F)r²]`. The bosonic step changes the child coefficient to `c=κ²θ_Fθ_B`, spends

\[
\frac{\kappa^2\theta_F\theta_B\beta_{\rm sq}}
{(1-\theta_B)r^3}N_0,
\]

and adds scalar loss `8κ²θ_Fθ_B C_sq pq/[(1−θ_B)r²]`. The previously incurred fermion scalar does not acquire an extra `θ_B`. Together with the charge-uniform bosonic bound and the unchanged reference fermion number, these are precisely source (9), (27), and (28).

Both dressings commute with the block mass. Keeping this positive multiplier separate preserves coefficient one rather than scaling it by `c`. The fast mass transforms exactly to `Nm²|𝒮(B)z|²/2`; it is also retained with coefficient one in the form theorem.

## Support and form closure

The transformed domain is exactly

\[
\widehat\Omega
=\{(B,z):(B,\mathsf S(B)z)\in\Omega\}.
\]

The fermion map leaves support unchanged, and the bosonic coordinate map is a smooth diffeomorphism with its positive half-density. The physical Gram caps therefore remain caps on `𝒮(B)z`, not caps on `z` with unchanged radius. Residual covariance preserves invariant sections.

For source (18), all retained forms are nonnegative and closable on the joint compact core; the child form uses its full supercharge column. The box gives a bounded curvature correction at fixed parameters and rank. Applying the inequality to differences of a physical-core approximating sequence controls each retained form norm and gives the stated closure.

For source (27), the same argument uses the strict positivity of `c`, `γ_B`, and `γ_F`, together with the already reviewed joint dressing closures. It extends the lower comparison to the actual transported physical Dirichlet form. It requires neither boundary regularity nor a product domain, and does not isolate a signed child multiplication form after discarding its stabilizing kinetic term.

## Projected heat trace

The final transcription explicitly makes both mass choices needed for tensor factorization. It first drops the positive transformed fast mass. It then uses

\[
cH_i+M_m^{(i)}
=cH_{i,m}+(1-c)M_m^{(i)}\ge cH_{i,m}
\]

on each child. Thus the child traces in source (30)–(34) have the original mass `m` and inverse temperature `βc`. The source also correctly identifies the alternative exact mass `m/√c` when the child mass surplus is retained. There is no hidden mass rescaling.

The center retains `cT_C+M_m(C)`. In the physical orthonormal relative-center coordinates this is

\[
-\frac c{2N}\Delta_C+\frac{Nm^2}{2}|C|^2,
\]

whose nine frequencies are `m√c`. Its sixteen real fermions give the residual-trivial factor 256, yielding exactly the center factor in source (32).

Invariant containing product child domains, with full center and reference fast spaces, suffice for zero extension and min–max. The full child spaces are always available. The reference comparator is canonical there, so neither the coordinate chart nor its squeeze needs extension outside the original box. Zero extension first acts on compactly supported core sections and then passes to their form closures. The direction of the heat inequality is the stated upper bound for the physical Dirichlet trace.

Source (31) preserves the actual external invariant multiplicity

\[
\dim\operatorname{Inv}_H
(V_R^*|_H\otimes V_\lambda\otimes\mathcal F_{n_b,n_f}).
\]

Its two occupation weights are distinct, as required when `γ_B≠γ_F`. Both reference vacua are residual trivial. For the physical singlet trace, the fast vacuum contribution is the product of the two child-singlet traces, while the complete sum still includes charged child multiplicity sectors. The source does not replace that sum by a singlet product.

There are `16pq` real bosonic modes and `16pq` complex fermion excitation modes. Their full trace is

\[
\left[\frac{1+e^{-\beta r\gamma_F}}
{1-e^{-\beta r\gamma_B}}\right]^{16pq}.
\]

Under source (33), the tensor product child multiplicity trace is bounded by `dim(V_λ)B_pB_q`. At each fast bidegree, the dimension identity for irreducible `H` representations bounds the sum of this dimension-weighted invariant multiplicity by `dim(R)dim(𝓕_{n_b,n_f})`; restricting to the internally occurring central-trivial types can only decrease it. Summing the two occupation weights proves source (34), with `dim R` appearing exactly once. The rank-one child convention is correct. These estimates apply to arbitrary finite external representations, and no derivative or scalar constant depends on their highest weight.

## Near-unit choice

The additional source (35) also passes. Set `s=r^{-1/2}`, so `θ_F=θ_B=1−s`, with `r>1`. For `0≤δ,s≤1`,

\[
(1-\delta)^2(1-s)^2\ge1-2\delta-2s.
\]

Using `2δ=4L/r^{3/2}` proves the stated lower bound on `c`. The bosonic subtraction is at most `β_*/r^{5/2}`, since `κ²θ_Fθ_B≤1` and `1−θ_B=r^{-1/2}`. Under `δ≤1/2` and `r^{5/2}≥4β_*√g`, this gives

\[
\gamma_B\ge\frac1{2\sqrt g}-\frac1{4\sqrt g}
=\frac1{4\sqrt g},\qquad \gamma_F=\frac12.
\]

Each coherent dressing loss has at most one factor `(1−θ)^{-1}=√r`, so their scalar contributions are `O(pq/r^{3/2})`. The bounds `pq≤N²/4`, `Nq≤N²/2`, and `p²+q²−2≤N²` prove the uniform normalized remainder in source (35). For example, with `r>1`, a valid explicit constant is

\[
C(a,b,L,\rho)
=8L(a+16b)+4Lk\sqrt g+\frac7{16}L^3
+16L^2+\frac\rho4+155520+2C_{\rm sq}.
\]

The near-unit conclusion requires the rank-independent choice `β_*` and all the associated geometric restrictions. On that domain it retains a complete child coefficient tending to one, scalar error per `N²` tending to zero, and positive reference gaps proportional to `r`. It introduces no new global covering or thermal conclusion.

## Final scope and transcription

The final source has exactly the consecutive tags (1)–(35), and every relative source-file link resolves. All displayed coefficients and mass choices agree with the independently reviewed derivation. The projected heat section received a separate final check against its earlier audit.

The bosonic input is now a completed theorem with its own independent review, so the integrated result is no longer conditional on an unaudited squeeze estimate. Its geometric and separation hypotheses remain essential. The general-box separation condition depends on `q`; the stated small-transverse condition removes that rank dependence. The row/column cap, spectral box, curvature restriction when used, and complete child envelopes have not been derived from a global cover or recurrence.

Accordingly, source (18) and (27)–(35) establish the claimed actual local form and heat comparison and its near-unit parameter choice. They leave the prescribed full-sequence large-rank, regulator-removal, and low-temperature limits open.
