# Research batch 084

Date: 2026-10-23. This batch continues [batch 083](batch-083.md), published at `7411509`. The unit [ENTRY](../ENTRY.md) was read fully on continuation. The preceding goal turn made concrete progress through that published batch. The forum remains closed and there is no partner unit. **The assertion of unbounded positive point spectrum at every fixed rank remains unresolved.** No new BFSS eigenvalue or spectral exclusion is established here.

This batch follows the actual operators beyond the preceding local results: structured charge sources in the observation bound, the first remaining scalar normal coefficient, and the original global rank-four source discrepancy. The separate survivor calculation strengthens its formal quadratic phase to an exact monodromy statement while retaining the resonance limitation.

## Linear physical capture

The [complete eigenfield mass residual](../work/su3-eigenfield-mass-residual.md) and [regular mass current](../work/su3-regular-eigenfield-mass-current.md) use the exact localized charge equation before estimating its derivative terms. Their raw coefficients carry different radius powers: off-diagonal derivatives have $R^{-3/2}$, while compressed derivatives have $R^{-3}$. At $R\gtrsim M$, the actual charge energy is absorbed by those powers. Every ordinary retained residual then has an $R^{-5/2}$ physical-mass bound, with its exceptional and core source legs explicit.

This covers the actual binary and regular bulk, inner SU(2) complement, compact and dyadic correction, shared physical source, and complete projection current. The fine-form mismatch retains its one genuine energy factor. The matched pair $(2qF,F)$ also retains its energy factor, so the preceding obstruction to a generic energy-independent source estimate is respected. The new gain removes the extra factor previously spent on a physical graph norm. A radius-conversion statement was clarified at its actual input scale during integration; the source and output operators are unchanged.

The [linear energy capture](../work/su3-linear-energy-capture.md) assembles these estimates with the original cover, full charge orbit, fixed exceptional budget and genuine compact-core coefficient. With $p=1+M$, its complete current inequality has ordinary error $2^{4820}p/R$ and core cost $2^{5010}p^2R^2$. The latter still has two energy factors. The result, for every normalized exact physical SU(3) eigenstate with $E\in[M/2,M]$, is

$$
\boxed{
\|\mathbf1_{B_{\widehat R_M}}\psi\|^2\ge\widehat\kappa_M,
\qquad
\widehat R_M=2^{4835}(1+M),
\quad
\widehat\kappa_M=2^{-14672}(1+M)^{-4}.
}
$$

This reaches the exterior energy scale $R\asymp M$, improving the preceding quadratic energy dependence. The absolute constants remain enormous; no practical finite matrix enumeration or numerical spectral certificate is claimed.

The existing actual regular packet forces any passing complete resolvent or residence test at this observation to satisfy

$$
\zeta_M<2^{-19474}\sqrt M(1+M)^{-5},
\qquad
T_M>2^{19473}(1+M)^5/\sqrt M.
$$

For the exact core dilation $h=M^{-3/4}$, the observation radius is $\asymp h^{-1}$, the captured fraction is $\asymp h^{16/3}$, the necessary relative height is $O(h^{22/3})$, and the necessary core residence time is $\Omega(h^{-19/3})$. These improve the preceding $h^{34/3}$ and $h^{-31/3}$ height/time powers. They remain necessary conditions for a successful full upper estimate, which has not been proved. Every growing child channel, unknown point branch and compact-core obstruction remains in that task.

## Static sixth configuration coefficient

Batch 086 scope correction: the following Green coefficients and their static fixed-action interpretation remain valid. Their identification with the canonical Hamiltonian coefficient is withdrawn. The [dynamical cubic reconstruction](../work/bfss-axial-port-dynamical-cubic-jet.md) contains a slow-acceleration response even at zero slow momentum; the full canonical sixth-order conversion remains open.

The [exact BFSS factor](../work/bfss-axial-cubic-factor.md) contains the principal breathing orbit, axial shear and a mass-one cubic profile. Its original matrix equations close on three amplitudes with positive mass metric $\operatorname{diag}(4,1,2)$ and

$$
V(a,b,c)=\left(a^2-\frac{b^2}{2}\right)^2+2c^2(a^2+b^2).
$$

The complete ambient force is tangent, and every bosonic Gauss and spatial charge vanishes identically. The full symmetry-fixed sector has one additional coordinate, identified exactly as a gauge phase; zero Gauss reduces it to the displayed factor. The new [symbolic source](../work/bfss-axial-cubic-factor.py) and [record](../work/bfss-axial-cubic-factor.json) verify these identities. Every finite-energy trajectory of this positive-kinetic subsystem exists globally. Its commuting affine escape lines are explicit, but no continuation from the selected normal source port to one of them is proved.

Using that exact factor, the [sixth periodic cell](../work/core-axial-sixth-cell.md) computes the static scalar reduced-action coefficient with frozen slow coordinates in a specified kernel-orthogonal cell coordinate. At breathing amplitude one,

$$
\mathcal V_6(x,y)=a_6x^6+b_6x^4y^2+c_6x^2y^4+d_6y^6,
$$

with exact Jacobi Green-pairing expressions for all four coefficients. The static cell's fixed-fast-action transform adds no sixth-order correction: the quadratic cell vanishes and the quartic coefficient is amplitude independent. This does not perform the dynamical canonical conversion. Exact vanishing of the classical group charges also retains the group-incidence condition. At general amplitude $A$, the coefficient scales as $A^{-2}$; the energy-one core has factor $\sqrt3$.

The pure cubic coefficient has the analytic formula

$$
\boxed{
 d_6=\frac{81}{2}\langle h,J_b^\dagger h\rangle>0,
\qquad h=q^3-\frac{q}{3\langle q^2\rangle},
\quad J_b=-\partial_t^2-2q^2.
}
$$

On the required even half-antiperiodic symmetry class, $q$ is the zero ground state and the Green operator is strictly positive on its orthogonal complement. The pure local sixth term cancels, so this response term fixes the sign.

The new [calculation](../work/core-axial-sixth-cell.py) and [record](../work/core-axial-sixth-cell.json) give

$$
(a_6,b_6,c_6,d_6)\simeq
(0.0917348881,-0.7474548064,20.5548826540,0.1037090954).
$$

The symbolic identities passed exactly. The 12-, 20- and 28-mode Fourier/Galerkin evaluations agree at the displayed precision, but have no interval error certificate. The exact coefficient formulas and pure-cubic sign do not depend on treating those decimals as certified bounds. The new Fourier input was checked against the primary DLMF formulas linked in the note.

The canonical conversion of this static coefficient, the momentum terms, Clifford terms and quantum charge square remain. Its positive $y^6$ coefficient gives no dynamical turning theorem. Even a hypothetical one-coordinate truncation with the negative cubic kinetic term and this positive addition would have no outer turning point from that addition. The established shrinking-window comparison already retains a complete sixth-weight remainder and is unaffected by this scope correction; a finite-amplitude continuation requires the original dynamics. Neither regularization nor a quantum reducing subspace follows from the exact scalar factor.

## Exact periodic fast phase

The [exact fast Floquet phase](../work/survivor-exact-fast-floquet-phase.md) uses the accepted physical Hill equations and full fermion multiplicities without repeating their coefficient calculation. A real periodic canonical WKB frame reduces each bosonic equation to a rotation plus an arbitrarily small inverse-power generator. Its construction divides only by the instantaneous large frequency. It has no Floquet-gap denominator. The corresponding fermion frame is periodic and unitary, with the same property.

Their exact one-period matrices are consequently within $O(m^{-N})$ of their finite normal-form rotations, for every prescribed $N$, uniformly at all sufficiently large real $m$. A two-dimensional spectral perturbation argument gives exact pointwise unwrapped exponents, including near coincident multipliers. The recorded complete coefficient becomes the actual spectral estimate

$$
\boxed{
\Delta_{\mathrm{sp}}(m)
=12\nu_0^{\mathrm{ex}}+2\nu_-^{\mathrm{ex}}+2\nu_+^{\mathrm{ex}}
-8m-8\mu^{\mathrm{ex}}
=-\frac{50a^8}{3m^7}+O(m^{-9}).
}
$$

Its imaginary part is smaller than every fixed inverse power, and its real part is eventually negative. On every large dyadic interval $[M,2M]$, all three actual bosonic systems are simultaneously stable outside a set of measure at most $C_pM^{1-p}$, for any fixed $p>1$. Away from those small neighborhoods the positive WKB orientation gives an actual periodic Gaussian covariance, so the expression has its local quadratic vacuum-phase meaning.

The exact spectral branch may change its eigenline near a resonance. Inside a bosonic unstable interval there is no corresponding normalizable Gaussian Floquet vacuum. The same proof controls the frozen finite-dimensional evolution for any prescribed polynomial time after a sufficiently high finite expansion, but it does not cover the survivor's exponentially long crossing windows. It also gives no operator-norm estimate on the whole bosonic Fock space. A pointwise negative phase cannot therefore be differentiated into an interacting force without further control of state transport, nonlinear dressing and slow recoil.

## Original neck penalty source

The [neck penalty commutator](../work/su4-neck-penalty-commutator.md) places a concrete term of the original global rank-four residual. For the original proper source column, evaluation of the same physical scalar neck on its scalar pair base defines $\pi_s$. Gauge invariance makes its first transverse derivative vanish. The actual child and fast moments then give

$$
E=\pi_NC_{\mathrm p}-C_{\mathrm p}\pi_s:
X_a\longrightarrow\mathcal H_{a+2}.
$$

The complete nonlocal current is exactly $C_{\mathrm p}E^*-EC_{\mathrm p}^*$. Both legs remain, including the one whose physical output can leave the apparent neck support. The [finite-probe calculation](../work/su4-probe-neck-penalty-commutator.md) handles the corresponding two probe legs with every prescribed positive weight, using the original probe's actual moments. Together,

$$
\boxed{[C_3C_3^*,\pi_N]:\mathcal H_a\longrightarrow\mathcal H_{a+2}.}
$$

The original physical left lift makes this source compact into $\mathcal Y_{4,t}$ for $t<a+2$. Thus critical input of weight $-1$ gives bounded source weight one, with compactness at strict smaller weights; regular input of weight $-\sigma$, $1/2<\sigma<1$, gives weight $2-\sigma>1$. The now physical local opening kernel can be inserted with unweighted input, yielding every compact target below two.

The actual neck-after-cap order also matters. With all caps and both neck rows retained, the analysis map has $\mathcal H^*\mathcal H=1$. The apparent first-order cap errors then cancel exactly in the whole penalty commutator, with all cross entries kept. A single neck row leaves an explicit additional commutator. The source Gram is not replaced by the identity.

An additional child-only padding has a different consequence. Its literal decomposition contains $[C_3C_3^*,p]\pi_N$, which can persist as the spectator goes to infinity. The probe calculation shows that such a nonzero original commutator cannot have the claimed outer gain. It must remain a principal companion, be cancelled in the complete residual, or receive an actual neck localization. The new two-power estimate does not cover it merely because $p$ is one near an extraction support.

This closes the homogeneous-neck penalty contribution with its positive source convergence. The kinetic incidence, child-only companion, other residual terms and selection of the global coupled field still require work. Whole-source optical zero and complete $\Phi=-\Omega f$ convergence are not inferred from this one source term.

## Record

This batch adds eight research notes, two new Python calculations and their JSON records, and two summary documents. The exact BFSS factor assertions and the exact symbolic sixth-cell identities passed. The new high-precision sixth-cell evaluation used three stated Fourier truncations; its values are explicitly uncertified. No old coefficient, trajectory, interval certificate or numerical computation was rerun.

Each new note retains its author's scoped source check. The new scripts received syntax checks and their JSON records were read. The root's exact Floquet note received its own format, equation and local-link checks; its later scope and exceptional-set additions were checked only where changed. The new report and changed status text receive scoped source checks. These are not an independent mathematical audit. All new deductions await independent review.

All delegated agents have finished, and no computational process remains. Research writes stayed within this unit and temporary locations. Concurrent work in other units is excluded from the commit. No forum or partner input was used; the new Jacobi Fourier formulas were checked against the primary DLMF source.

The main next requirement on the observation route is an actual complete high-energy upper estimate at the now linear capture scale. The other concrete gaps are the momentum and full matrix sixth jet or actual source-port continuation, interacting dynamical dressing across the survivor's long resonant windows, and the remaining global rank-four kinetic and persistent-padding source placement. The original assertion remains unresolved and the exploration goal remains active.
