# Growing rank recovery review

The complete [Growing rank recovery](growing-rank-recovery.md), including equations (1)–(23), the uniform finite-rank statement, the common-state construction, and its form-domain and entropy assertions, passes independent whole-proof review. The constant in its kinetic allowance does not depend on an upper bound for \(q^2/n\). The resulting energy and entropy losses are \(o(n^2)\) for \(q=o(n^{3/5})\), under the stated input assumptions.

The complete [entry](../ENTRY.md), prescribed [problem](../input/problem.md), [mesoscopic recovery](mesoscopic-normal-recovery.md), and the four source–review pairs for the [cutoff](mesoscopic-screen-cutoff.md), [corner derivative](mesoscopic-corner-derivative.md), [orbit derivative](mesoscopic-orbit-kinetic.md), and [multiplication estimate](mesoscopic-screen-potential.md) were read. Their reviews are [cutoff review](mesoscopic-screen-cutoff-review.md), [corner review](mesoscopic-corner-derivative-review.md), [orbit review](mesoscopic-orbit-kinetic-review.md), and [multiplication review](mesoscopic-screen-potential-review.md). The dependence on occupation and rank was independently traced in the underlying estimates, rather than inferred by allowing the old parameter \(A_0\) to grow. The [normal frame](normal-screen-frame.md), [flavor moment](normal-screen.md), [tube](fixed-spectator-tube.md), [reach](fixed-spectator-reach.md), [volume control](spectator-volume-control.md), and [horizontal Jacobian](spectator-horizontal-jacobian.md) were also read; the representation, entropy pairing, and localization statements were checked in their cited sources.

## Equation audit

| Source equation | Result and independent check |
| --- | --- |
| (1)–(2) | Pass. The radial projection is gauge invariant and commutes with the charge projection. The ambient corner form and physical singlet output form are distinguished explicitly. The input retains the complete corner fermion space. |
| (3)–(5) | Pass. The geometric and Young multipliers have the stated placement; \(p<6\) and \(k<9\) throughout the parameter range. The radial Yukawa bound controls the expectation of all three positive corner terms. The energy and entropy bounds in (4) follow from the later assembly without a fixed \(A_0\). |
| (6) | Pass. Both the spectator adjoint gap and rectangular gap are imposed. The chosen conservative lower bounds give \(h=c\), a fixed radius on each branch, and the upper radius bound needed for the potential estimate. |
| (7)–(9) | Pass. The full normal dimension includes cross, spectator, and relative coordinates. The occupation bound and chosen frequency imply the whole-band tail and Gram bounds at every \(9q\le n\), with no dimension of the carrier in the estimate. Each flavor branch has its own exact Gram inverse. |
| (10) | Pass. The normal map acts as the identity on the original corner fermions. Its pointwise isometry gives the multiplication intertwining identity, including arbitrary corner–screen correlations and the original Yukawa operator. |
| (11) | Pass. The unspecialized cutoff estimate gives \(Cnq(1+q^2/n)/a^2\); substituting the radius yields the displayed \(Cn^2R/(\kappa^2\Lambda^2)\). |
| (12)–(13) | Pass. The leading flavor estimate is valid on the entire coherent charge direct sum when \(9q\le n\). The three error constants retain their unspecialized degree and gap dependence. |
| (14) | Pass. The noncommuting inverse-Gram derivative and the branch-dependent normalization give exactly the two exponential scales displayed. The remaining polynomial factors are uniformly absorbable for every \(q\le n\). |
| (15) | Pass. Retaining the full \(L(L+M-1)\) angular term gives \(C(n^2+nq+q^3+q^{-1})/\Lambda^2\). The final bound by \(Cn^2R/\Lambda^2\) uses only \(q\le n\). |
| (16)–(17) | Pass. The inverse-inertia and localization estimates are uniform in \(q\le n\). The scalar geometric factors and corner Young factor combine into \(\mathcal C\); the favorable \(n/M\) coefficient may be discarded. |
| (18) | Pass. The deterministic support estimate already applies for \(q\le n\). The localized positive corner expectations are averaged before the original input energy bound is used. |
| (19) | Pass. The mixed-tensor dimension bound gives \(\log d_\lambda\le64q^2\log n\). Pairing, exact branch isometries, and entropy concavity give the stated entropy loss. |
| (20)–(22) | Pass. All parameter restrictions hold for \(0<z\le1\). The coefficient loss, kinetic allowance, and potential allowance each have normalized size at most \(Cz^{1/7}\). |
| (23) | Pass. The expansion of \(z\) is exact, and the two implications are stated in their correct directions. The entropy loss is subquadratic throughout the resulting range. |

## Uniform cutoff and derivative

The only growth factor introduced into the vertical estimate is \(R=1+q^2/n\). Indeed, the full normal dimension gives

\[
\frac D2+64q^2=8nq+68q^2+\frac12\le16nq,
\]

because \(n\ge9q\) implies \(8nq-68q^2\ge4q^2\ge1/2\). The occupation-band tail proof is valid for every finite degree. Its hypercontractive factor \(3^{L_*}\) is compensated by the term \(L_*/n\) in the frequency before the Gram estimate is taken. Thus the same tail \(e^{-2n}\), and hence the same lower bound \(s_0\), hold when \(q^2/n\) grows. Dividing the resulting oscillator and cutoff-gradient bound by \(s_0\) gives source equation (11).

The frequency depends only on the fixed parameters of a branch, not on its corner position. Every metric-compatible normal rotation kills the common isotropic Gaussian at any such frequency. The corner connection therefore differentiates only the polynomial carrier, with no new frequency multiplier.

The flavor estimate is an operator inequality before restricting the positive and negative color Casimirs to scalar values. On the selected carriers, their sum is at most the charge operator \(C_E\). Each partition has at most \(4q\) rows, and

\[
c_n(\alpha)\ge(n+1-8q)|\alpha|\ge\frac n9|\alpha|,
\]

with the same inequality for the negative partition. These facts establish the bound on the entire direct sum, including coherent superpositions of charges and correlations with external factors. No \(q^2/n\) restriction enters the leading estimate (12).

For the Gram error, it is essential that the source writes \(G_u^{-1/2}=I+(G_u^{-1/2}-I)\), rather than passing this flavor-dependent matrix through the Haar average. The first term uses the sharp averaged charge estimate; the second uses the degree-squared estimate \(B_*\). The inverse-square-root derivative uses the noncommutative resolvent formula, so charge mixing and noncommuting Gram derivatives are allowed.

After the physical kinetic factor, the three scalar error scales are

\[
\frac{B_*}{M}\le\frac{Cnq^3}{\Lambda^2},
\qquad
\frac{B_0}{M}\le\frac{Cn}{\Lambda^2},
\qquad
\frac{B_h}{M}\le\frac{C}{\Lambda^2q}.
\]

The first two multiply \(e^{-4n}\), and the last multiplies \(e^{-2n}\). For \(q\le n\), the bracket in source (14) is at most

\[
(n^4+n)e^{-4n}+e^{-2n}\le Cn^2.
\]

This constant is uniform in both ranks. The later factor \(1+\eta^{-1}\) is retained in \(\mathcal C\), so arbitrarily small permitted Young parameters introduce no unrecorded dependence.

## Orbit and geometric assembly

The complete fermion estimate in the orbit source is an operator bound on the entire physical exterior algebra. It does not use a selected fermion occupation, boson–fermion independence, or a fixed bound on \(q^2/n\). Substitution of the gaps gives fermionic costs \(CMq/c\le Cn^2/\Lambda^2\) and \(CMq/g\le Cnq/\Lambda^2\).

For the bosonic normal angular term, the unspecialized degree bound gives

\[
\frac{L(L+M-1)}{Mh}
\le C\frac{q^4+Mq^2}{Mh}
\le C\frac{q^3+nq}{\Lambda^2}.
\]

This includes the larger-degree contribution which would be lost by reusing the mesoscopic specialization. Angular generators preserve total oscillator degree at the common precision, including their mixing of cross, spectator, and relative normal coordinates. The cutoff term is at most \(C/(Mh)\le C/(\Lambda^2q)\). These checks prove both lines of source (15). In particular \(q^3\le nq^2\), so its entire allowance is bounded by \(Cn^2R/\Lambda^2\).

The geometric trace obeys

\[
\mathcal R\le\frac{2nq}{c}+\frac{q^2-1}{g}
\le C\frac{n^2}{\Lambda^2}
\]

for every \(q\le n\). The vertical Jacobian contributes its allowance before any horizontal multiplier. The horizontal Jacobian multiplies the bare corner and orbit forms by \(p\), while its scalar allowance has factor \((1+\delta^{-1})(1-\kappa)^{-2}\). The base determinant contributes inside the same factor \(p\). This is precisely the placement used in (17).

The vertical term is controlled by \(R\kappa^{-2}\); the corner and orbit terms by \(Rp(2+\eta^{-1})\); and the two remaining scalar terms by the remaining summands in \(R\mathcal C\). The localization error multiplied by \(k\) is also absorbed because \(k\le9\), \(R\ge1\), and \(n/q^2\le n^2\). These are uniform inequalities, not constants implicitly chosen after fixing \(q^2/n\).

## Same state, singlet, and entropy

All estimates use the single full normal cutoff, one common physical Gaussian precision, and the actual Gram inverse for each flavor branch. The original corner fermion factor is external to the Gram matrix. Since the corner Yukawa operator is even in the Majoranas, it acts as \(F_n(A)\otimes1\) under the graded fermion factorization as well. Equation (10) therefore preserves its expectation exactly. It preserves the diagonal corner position and fermion marginal, which is the marginal needed for the multiplication estimate; the corner kinetic expectation is controlled separately.

The corner representation is center neutral. The screen has equal total fundamental and antifundamental degrees, so the conjugate charge pairing satisfies the required \(U(n)\times U(1)\) residual condition. Right \(U(8q)\) coordinate rotations commute with that action. Covariance of the whole Gram matrix and positive functional calculus preserve residual equivariance separately in each branch, even when the Gram mixes charge labels. The spectator and relative fermions can begin in their invariant vacuum, and the complete ambient fermion representation is retained in the orbit estimate.

The fixed-spectator associated bundle then provides an exact full \(SU(M)\)-singlet extension. Its base determinant and normal Jacobian half-densities are included in the isometry. Singlet support follows from each equivariant branch, rather than from covariance of the mixed density matrix alone. Distinct flavor or localization branches need not have orthogonal physical ranges for the entropy argument.

For the precise charge-dependent entropy loss, invariant localization multipliers commute with every charge isotypic projection, not only with the Casimir. Thus the localized charge probabilities average back to the original \(p_\lambda\). Pairing the maximally mixed charge factor with its conjugate carrier loses exactly \(\log d_\lambda\); each subsequent branch isometry preserves the nonzero spectrum. The localization instrument loses at most \(\log J\), and concavity applies to the two mixtures. This gives the first line of (4).

The representation lies in \(2\ell_\lambda\) fundamental or antifundamental tensor factors, hence \(d_\lambda\le n^{2\ell_\lambda}\). Using \(n\ell_\lambda\le C_\lambda\le32nq^2\) proves (19). There is no entropy cost proportional to the dimension of the full screen or to the number of retained charges.

The potential estimate uses deterministic support and the exact marginal, so the growing Gaussian frequency adds no factor to it. The complete spectator and translation contribution, every normal block, the quartic, scalar mass, and full Yukawa remainder are included. Averaging localized branches before using (5) is necessary and is explicitly done in the source; no individual branch energy bound is assumed.

## Domain and parameter

For each finite pair \(n,q\), the retained occupation band, coefficient space, and frequency are finite. The normal cutoff belongs to the required zero-trace Sobolev space. The reviewed weak derivative and half-density estimates give the required form closure on the localized positive-gap regions. Both gap assumptions make the regular normal bundle and its dimension valid, and the chosen radius places the closed cutoff support strictly inside the larger injective cone. Extension by zero therefore gives a genuine physical singlet form vector. Increasing the finite rank does not require an additional uniform Sobolev embedding or a new derivative estimate. The positive-mass oscillator comparison gives finite entropy for the finite-energy output.

For the source parameters, set \(t=z^{1/7}/4\). On \(0<z\le1\), one has \(0<t\le1/4\), \(\Lambda^2=Rz^{-3/7}\ge1\), and

\[
k-1=\frac{4t}{(1-t)^2}\le Cz^{1/7},
\qquad
\mathcal C\le Ct^{-2}.
\]

Consequently

\[
\frac{R\mathcal C}{\Lambda^2}
\le Cz^{3/7}z^{-2/7}=Cz^{1/7},
\qquad
\Lambda^4\frac qn=z^{-6/7}R^2\frac qn=z^{1/7}.
\]

The input kinetic expectation is bounded by (5), so these calculations verify every term of (22).

Finally, \(z\to0\) implies \(q^5/n^3\to0\) because the latter is one nonnegative summand of \(z\). Conversely, writing \(q=n^{3/5}\epsilon_n\) with \(\epsilon_n\to0\) makes the three summands equal to \(n^{-2/5}\epsilon_n\), \(2n^{-1/5}\epsilon_n^3\), and \(\epsilon_n^5\), respectively. This proves (23) in both directions. The same substitution gives \(q^2\log n/n^2=\epsilon_n^2n^{-4/5}\log n\to0\); the localization logarithm is also subquadratic.

The result is a uniform recovery theorem for the stated radially supported and charge-truncated inputs. The exponent \(3/5\) is a sufficient range supplied by these estimates, and no endpoint impossibility is claimed. The proof establishes no probability of those input conditions for an arbitrary Gibbs corner, no fixed-positive-ratio recovery, and no rank, mass-removal, or low-temperature limit.
