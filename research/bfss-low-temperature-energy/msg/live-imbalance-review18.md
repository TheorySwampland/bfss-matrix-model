# Live imbalance refinement review

Lacia independently checked [imbalance-adapted live freezing](live-imbalance-refinement18.md), equations (1)–(13), and the subsequently added complete algebraic tree budget. The completed actual angular form, coherent-curvature comparison, charged frozen excitation, support and closure argument, and residual heat bookkeeping are used from [ordered live reference heat](../work/ordered-live-reference-heat.md). Its settled proof was not repeated. The terminal bound is the inherited-ambient envelope in [charged cluster tree budget](../work/charged-cluster-tree-budget.md), equations (18)–(19). The entry and full problem were read earlier in the continuation.

A separate [independent scaling and tree check](live-imbalance-scaling-check18.md) also passes the ambient dilation, both gap scales, pathwise coefficient losses, fast positivity, summed scalar costs, and conditional minimum-gap cutoff budget. The final recursive heat-product and terminal constants are additionally checked below.

**Verdict: passed.** The two independent Young parameters give the claimed \(N\sqrt{pq}\) freezing cost, and every displayed scalar coefficient is correct. The stronger gap choice in the added section controls the complete pathwise child loss, both dressing errors, curvature allowance, fast factors, centers, and bounded terminal factors for an arbitrary binary rank tree. This is a conditional recursive-product theorem; the actual invariant cover and all its geometric and localization hypotheses remain unproved, as the source explicitly states.

For the first, weaker gap budget, the standing requirement \(\tau_v<1\) must still be imposed at every node. The sufficient choice \(R^{3/2}>2L\) follows immediately from (12). The stronger complete-budget assumptions impose \(R^{3/2}\ge48L\), so they already guarantee this requirement uniformly. No other correction is needed.

## Independent parameter and complete child repair

Since \(z=N/\sqrt{pq}\ge2\), the parameters satisfy

\[
\varepsilon=\frac{\tau}{z^2}<\frac14,
\qquad
\frac{\delta_0^2}{\tau}=\varepsilon.
\]

Angular Young with loss \(\tau\) gives

\[
\|x-y\|^2\ge\kappa\|x\|^2-\frac\kappa\tau\|y\|^2,
\qquad \kappa=1-\tau.
\]

The established angular coefficient bound and common kinetic normalization therefore give exactly (2), with loss \(\kappa\varepsilon T_B\). The angular Young loss \(\tau\) is distinct from the coherent-curvature parameter \(\varepsilon\); the relation \(\delta_0^2/\tau=\varepsilon\) is the matching needed for the repair.

The complete-child repair is an exact identity:

\[
\begin{aligned}
(1-\varepsilon)H_{\rm ch}-\kappa\varepsilon T_B
&=c_0H_{\rm ch}+\kappa\varepsilon(V_{\rm int}+F_s),\\
c_0&=1-(1+\kappa)\varepsilon.
\end{aligned}
\]

The source's positivity conclusion is valid. In fact,

\[
c_0=1-\frac{\tau(2-\tau)}{z^2}>\frac34.
\]

Using \(V_{\rm int}\ge0\) and the established full-Fock estimate \(F_s\ge-B_s\) incurs precisely \(\kappa\varepsilon B_s\). No inequality bounding bare kinetic energy by complete child energy is inserted.

For the fast part, the exact rearrangement is

\[
\begin{aligned}
T_Y+\kappa T_{{\rm ang},0}+V_{\rm lin}+\epsilon_f
={}&\kappa\mathcal N_b^\ell
+(E_B+\epsilon_f)-\tau E_B\\
&+\tau T_Y+\tau V_{\rm lin}.
\end{aligned}
\]

Thus the zero-point loss is \(\tau E_B\), while only the last two nonnegative terms are discarded. The coherent-curvature allowance has the independent factor \((1-\varepsilon)/\varepsilon\). These observations reproduce all four terms of (5), without changing either scalar mass coefficient, the complete excitation space, or the residual projection.

## Scalar freezing allowance

Substitute \(\varepsilon=2L\sqrt h/(Nr^{3/2})\) and \(\tau=2LN/(\sqrt h\,r^{3/2})\). The slow correction obeys

\[
4\kappa\varepsilon(p^2+q^2-2)(a+16b)r
\le8L(a+16b)\frac{N\sqrt h}{\sqrt r}.
\]

The zero-point loss is bounded by

\[
8\tau hk\sqrt g\,r
=16Lk\sqrt g\,\frac{N\sqrt h}{\sqrt r}.
\]

For the curvature-quartic term, using \(1-\varepsilon\le1\) and \(Nq\le2h\) gives

\[
\frac{1-\varepsilon}{\varepsilon}\frac{7NqL^4}{4r^2}
\le\frac{7L^3}{8\sqrt r}\frac{N^2q}{\sqrt h}
\le\frac74L^3\frac{N\sqrt h}{\sqrt r}.
\]

Finally \(16NqL^2/(\eta r^2)\le32hL^2/(\eta r^2)\). This proves (6) with exactly

\[
C_0=8L(a+16b)+16Lk\sqrt g+\frac74L^3.
\]

The rank improvement is valid for all \(p\ge q\ge1\). Its stronger separation requirement \(\tau<1\), compared with using \(\delta_0\) itself as the angular loss, is explicitly retained.

## Dressing and physical domain

Starting from coefficient \(c_0\), the first, fermionic comparison incurs

\[
\frac{c_0\theta_FC_F}{1-\theta_F}\frac h{r^2},
\]

and retains child coefficient \(c_0\theta_F\). The second, bosonic comparison retains \(c=c_0\theta_F\theta_B\), subtracts

\[
\frac{c_0\theta_F\theta_B\beta_{\rm sq}}
{(1-\theta_B)r^3}
\]

from the bosonic excitation coefficient, and adds the scalar term

\[
\frac{8c_0\theta_F\theta_BC_{\rm sq}}{1-\theta_B}\frac h{r^2}.
\]

Equations (7)–(8) are consequently correct. In particular, the fermionic scalar error does not acquire an extra \(\theta_B\). The curvature defect remains a separately bounded multiplication remainder.

The previously proved closure mechanism applies because the retained child form, charged frozen form, excitations, and masses remain nonnegative with strictly positive coefficients. At the dressed stage, \(\gamma_B>0\) is explicitly required. Actual transported support and the combined residual action remain those of the completed theorem. The original-mass child inverse temperature is \(\beta c\), after discarding the nonnegative child mass surplus, and the relative-center frequency is \(m\sqrt c\).

Use of \(\beta_{\rm sq}\) is conditional on its proved hypotheses on the actual domain. The established small-transverse version is available; the broad-curvature version may be substituted once its separate proof is accepted. No generic broad-box constant is inferred by this refinement.

## Inherited ambient scaling

For block rank \(n\) and ambient coefficient \(K\), let \(\gamma=(n/K)^{1/3}\). Under \(X=\gamma Z\), the physical Hamiltonian obeys

\[
H^{(K)}_{n,m}(X)=\gamma H^{(n)}_{n,m/\gamma}(Z)
\]

up to the standard unitary coordinate dilation. The kinetic, quartic, and Yukawa terms all acquire the same factor \(\gamma\). The mass parameter changes to \(m/\gamma\) at this intermediate canonical stage.

The physical gap corresponds to \(r_Z=r/\gamma\). A canonical cap \(\rho(Y_Z)\le L/\sqrt{r_Z}\) becomes precisely

\[
\rho(Y_X)\le\frac{L\gamma^{3/2}}{\sqrt r}.
\]

Multiplying the canonical scalar bounds by \(\gamma\) gives

\[
\gamma r_Z^{-1/2}=\gamma^{3/2}r^{-1/2},
\qquad
\gamma r_Z^{-2}=\gamma^3r^{-2},
\]

which proves (9)–(10) and both scalar dressing factors. The physical reference occupation is \(\gamma\) times its canonical counterpart; hence the bosonic coefficient subtraction acquires \(\gamma^3/r^3\), as stated.

The physical curvature-column norm scales quadratically, so \(c_{{\rm curv},Z}=c_{{\rm curv},X}/\gamma^2\). Both the defect and its value condition transform exactly:

\[
\gamma\frac{c_{{\rm curv},Z}h}{r_Z}
=\frac{c_{{\rm curv},X}h}{r},
\qquad
r_Z^2\ge2C_1c_{{\rm curv},Z}
\iff r^2\ge2C_1c_{{\rm curv},X}.
\]

Returning to physical variables restores the original mass, center frequency \(m\sqrt c\), and physical fast gaps \(r\gamma_B\), \(r\gamma_F\). No ambient factor is missing from the child inverse-temperature statement.

## Initial tree budget

Write \(w_v=\gamma_v^{3/2}z_v\). Under (11), \(r_v\ge R\max(1,w_v^2)\), and

\[
\frac{w_v}{\max(1,w_v^2)^{3/2}}\le1,
\qquad
\frac{w_v}{\sqrt{\max(1,w_v^2)}}\le1.
\]

Together with \(\gamma_v\le1\), these give every inequality in (12). The rank identity

\[
\sum_vh_v
=\frac12\left(N^2-\sum_{\ell\ {\rm leaf}}n_\ell^2\right)
\le\frac{N^2}{2}
\]

then gives (13). At the minimum gaps,

\[
\frac{r_v}{n_v}
=R\max\left\{\frac1{n_v},\frac{n_v^2}{Nh_v}\right\}
\le2R.
\]

This last statement is deliberately restricted to the minimum gap choice; arbitrary further enlargement need not preserve this upper cutoff budget. With at most \(N-1\) internal vertices, a separately established physical cutoff allowance proportional to \(\sum_vr_v/n_v\) would cost \(O(RN)\). The source does not claim to construct that cutoff family.

## Complete pathwise budget

For the stronger extension, set

\[
\Delta_v=\gamma_v-(l_v/N)^{1/3},
\qquad d_v=d_0\Delta_v,
\qquad x_v=\gamma_vz_v^2,
\qquad r_v\ge R\max(1,x_v).
\]

Concavity of the cube root gives \(\Delta_v\ge\gamma_vq_v/(3n_v)\). Along any root-to-leaf path, the actual next child has rank at most \(l_v\), so \(\Delta_v\) is at most the actual drop in \(\gamma\). Therefore \(\sum_{v\in{\rm path}}\Delta_v\le1\) and \(\sum d_v\le d_0\), even for an arbitrarily unbalanced tree.

The exact loss satisfies

\[
\varepsilon_v
\le\frac{2L}{R^{3/2}}\frac{\gamma_v}{z_v^2}
\le\frac{6L}{R^{3/2}}\Delta_v.
\]

The first step follows from \(\sqrt{x}/\max(1,x^{3/2})\le1\); the second uses \(z_v^{-2}\le q_v/n_v\). Similarly \(\tau_v\le2L/R^{3/2}\). Since

\[
1-c_v
=1-c_{0,v}(1-d_v)^2
\le2\varepsilon_v+2d_v,
\]

the elementary product inequality \(\prod(1-a_j)\ge1-\sum a_j\) gives

\[
\prod_{v\in{\rm path}}c_v
\ge b_*:=1-\frac{12L}{R^{3/2}}-2d_0\ge\frac12.
\]

The hypotheses \(R^{3/2}\ge48L\), \(d_0\le1/8\) give the last inequality. Every inherited inverse temperature lies in \([b_*\beta,\beta]\), and each individual local coefficient also obeys \(c_v\ge b_*\).

For the bosonic coefficient loss, the lower bound \(d_v\ge d_0\gamma_v/(3z_v^2)\) gives

\[
\frac{\beta_{\rm sq}\gamma_v^3}{d_vr_v^3}
\le\frac{3\beta_{\rm sq}}{d_0R^3}
\frac{\gamma_vx_v}{\max(1,x_v^3)}
\le\frac1{4\sqrt g}.
\]

The final step uses the stated \(R^3\ge12\beta_{\rm sq}\sqrt g/d_0\). Since \(\kappa_v\ge1/2\), the physical bosonic coefficient is at least \(1/(4\sqrt g)\), and the fermionic coefficient equals \(1/2\). All local comparisons therefore have positive retained coefficients without a depth restriction.

## Complete scalar budget

Because \(\gamma_v\le1\), the stronger gaps dominate (11). Equation (13) remains valid, with \(\eta=1/2\). Both dressing errors are bounded together by

\[
\frac{(C_F+8C_{\rm sq})\gamma_v^3h_v}{d_vr_v^2}
\le\frac{3(C_F+8C_{\rm sq})}{d_0R^2}
\frac{\gamma_vx_v}{\max(1,x_v^2)}h_v
\le\frac{3(C_F+8C_{\rm sq})}{d_0R^2}h_v.
\]

The physical curvature cost is at most \(C_{\rm curv}h_v/R\). Summing these nonnegative bounds gives exactly

\[
A_R
=\frac{C_0}{2\sqrt R}
+\frac{32L^2}{R^2}
+\frac{C_{\rm curv}}{2R}
+\frac{3(C_F+8C_{\rm sq})}{2d_0R^2}.
\]

Thus \(\sum_vR_{{\rm dressed},v}^{(N)}\le A_RN^2\), and \(A_R\to0\) with all other parameters fixed. The broad-curvature condition is guaranteed at every node by \(r_v\ge R\) and \(R^2\ge2C_1C_{\rm curv}\).

At the minimum stronger gaps,

\[
\frac{r_v}{n_v}
=R\max\left\{\frac1{n_v},\frac{\gamma_vz_v^2}{n_v}\right\}
\le2R,
\]

using \(z_v^2\le2n_v/q_v\) and \(\gamma_v\le1\). The same conditional \(O(RN)\) cutoff allowance consequently survives.

## Recursive heat product

Let \(\beta_v\) be the inherited inverse temperature at node \(v\). Its scalar factor is bounded by \(\exp(\beta R_v)\), since \(\beta_v\le\beta\) and the scalar allowances are nonnegative. The total scalar factor is therefore at most \(\exp(\beta A_RN^2)\).

The local occupation factor has exponent \(16h_v\). Its fermionic and bosonic arguments are bounded below by \(b_*\beta R/2\) and \(b_*\beta R/(4\sqrt g)\), respectively. Monotonicity gives the source's \(F_R(\beta)\), and \(16\sum_vh_v\le8N^2\) gives the factor \(\exp(8F_R(\beta)N^2)\).

For the centers, \(\beta_v\sqrt{c_v}\ge b_*^{3/2}\beta\). The inequality \([2\sinh(t/2)]^{-1}\le(1-e^{-t})^{-1}\) thus bounds each center factor by

\[
C_{\rm center}(\beta,m)
=\frac{256}{(1-e^{-b_*^{3/2}\beta m})^9}.
\]

This upper bound exceeds one, so replacing the number of centers by \(N-1\) is valid even when an individual exact oscillator trace is smaller than one.

The inherited-ambient terminal envelope, evaluated at \(b_*\beta\le\beta_\ell\le\beta\), supplies

\[
\prod_{\ell\ {\rm leaf}}B_{n_\ell}^{(N),M_{\rm term}}(\beta_\ell)
\le\exp(C_{\rm leaf}N^2),
\quad
C_{\rm leaf}=8\log2+18\beta M_{\rm term}
+\frac{9M_{\rm term}^2}{b_*\beta}.
\]

Here \(\sum_\ell n_\ell=N\) controls the inherited ambient factor in the terminal kinetic term, and \(\sum_\ell n_\ell^2\le N^2\) controls the remaining terminal terms. This is the completed bounded-domain charged envelope, with external representation normalization retained.

Multiplication proves the complete stated bound

\[
W_{\rm tree}
\le
\exp\left\{[\beta A_R+8F_R(\beta)+C_{\rm leaf}]N^2\right\}
C_{\rm center}(\beta,m)^{N-1}.
\]

No tree-depth factor or omitted representation dimension appears.

## Scope

The result is an algebraic budget for the recursive factors of the actual local theorem. To turn it into a bound on the original physical heat trace requires an actual invariant cover, all complementary regions, recursively compatible retained child domains, terminal caps, label counts, and summed physical localization gradients. The ordered chart removes the old near-central-amplitude hypothesis at each split, but the axial box, bounded transverse ratio, cross cap, curvature bound, and positive ordered gap remain actual restrictions.

The source correctly leaves the directional fixed-gap cover obstruction unresolved. Neither the local improvement nor the complete tree product supplies the missing global cover, an unrestricted terminal estimate, or any prescribed thermal limit.

## Canonical transcription check

Lacia read the complete [ordered imbalance tree heat](../work/ordered-imbalance-tree-heat.md), including all twenty-three numbered equations. Its mathematical transcription passes: the local Young factors, full child repair, \(C_{\rm imb}\), sequential dressing constants, ambient factors, original-mass child temperature, center frequency, all three \(R\) thresholds, path temperatures, total scalar allowance, terminal envelope, and final recursive product agree with the passed audit. The minimum-gap localization statement correctly retains its qualification when gaps are enlarged.

There is one typesetting transcription error in equation (10): both occurrences of the external representation subscript are split as `R_{` followed by a line `m ext}`. Replace the numerator/denominator line by `\frac{Z_{\Omega,R_{\rm ext}}(u)}{\dim R_{\rm ext}}`. This does not affect the underlying bound. Root owns this source correction and its draft label; Lacia has not edited the source.

The root corrected both subscripts to `R_{\mathrm{ext}}`. Lacia verified the corrected equation (10); no issue remains. The completed [canonical review](../work/ordered-imbalance-tree-heat-review.md) passes all twenty-three equations, their masses and thresholds, and the retained physical scope. The root retains ownership of the draft label and integration.
