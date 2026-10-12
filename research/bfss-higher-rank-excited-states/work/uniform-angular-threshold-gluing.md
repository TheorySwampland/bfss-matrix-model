# Uniform angular threshold gluing

Date: 2026-10-12. Status: new global SU(3) deduction, pending independent review. The root [ENTRY.md](../ENTRY.md) was read in full. The proof combines the new adaptive Gram core, the uniform internal Gaussian upper, and an internal-energy/angular trade with the previously established actual complementary-gap and Schur estimates. No independent recheck of that unchanged exterior package is added.


Subsequent result: [fixed third-row threshold gluing](fixed-third-row-threshold-gluing.md) removes the compact-cone restriction. A finite cutoff $K_0$ suffices for every label with $\lambda_3\ge K_0$, at each ordinary or exact superspin sector’s own threshold. Energies above threshold remain open.

## Result

Fix $0<a<M<\infty$. For either Spin(9) weight lattice, either conjugation sign, and every sufficiently large $k$, consider any dominant label with

$$
\boxed{ak\le\lambda_3\le\lambda_1\le Mk.}
\tag{1}
$$

Let $H$ be either the ordinary signed restriction $H^J_{3,\lambda,\chi}$ or the exact positive-superspin signed restriction $H^{W,+}_{3,\lambda,\chi}$, and let $\tau$ be that restriction's own exact essential threshold. Then

$$
\boxed{
\inf\sigma(H)=\tau,\qquad
\sigma(H)\cap(-\infty,\tau)=\varnothing,\qquad
\ker(H-\tau)=\{0\}.
}
\tag{2}
$$

All adjacent-row ties are allowed. The fourth row may be zero, bounded, sublinear, or proportional to $k$. Constants and the onset of the theorem are uniform on (1). Ordinary and exact superspin thresholds are not identified with each other.

The quantitative threshold input is

$$
\tau=F(\lambda_2,\lambda_3,\lambda_4)
+O_{a,M}\!\left(k^{1/3}\log(2+k)\right).
\tag{3}
$$

The [source-based spherical-function refinement](su2-uniform-gaussian-upper.md#sharp-improvement-from-the-spherical-function-estimate) additionally proves the sharper uniform remainder $\tau=F(\lambda_2,\lambda_3,\lambda_4)+O(k^{1/3})$ on the same complete cone. The proof below already closes with the elementary logarithmic bound (3), so its full nonbinding conclusion is independent of that refinement.

The conclusion excludes only energies at or below the corresponding threshold. It does not exclude embedded point eigenvalues above it, angular families with $\lambda_3/\lambda_1\to0$, or any part of the original higher-rank assertion by itself.

## Internal input

The [uniform Gaussian upper](su2-uniform-gaussian-upper.md) supplies a physical exact-type trial with energy

$$
e_2(m+\sigma)\le F(m_1,m_2,m_3)
+C k^{1/3}\log(2+k)
\tag{4}
$$

uniformly for $ak\le m_2\le m_1\le Mk$, $0\le m_3\le m_2$, and the fixed gauge-singlet fermionic seeds used by the existing parity construction. Common-parity rounding and these fixed seeds change the three polynomial labels by only bounded amounts. The separate zero-fourth-row seed prescription supplies either sign when the last target row is zero. Thus (4) applies to every label in (1), on both lattices and with either prescribed sign.

The [all-color lower comparison](anisotropic-su2-husimi-remainder.md) gives $e_2(\mu,j)\ge F(\mu_1,\mu_2,\mu_3)-Ck^{1/3}$ on the corresponding compact first-two-row cone, including $\mu_3=0$. As in the existing [anisotropic occupation proof](anisotropic-threshold-gluing.md#controlling-the-internal-first-row), color-uniform Casimir confinement first removes internal labels with an excessively large first row: they already cost more than a fixed large multiple of $k^{4/3}$. This makes the lower comparison uniform on all admitted internal labels, with no high-energy spectral cutoff in the coefficient form.

The exact signed superspin channel support and ordinary/superspin threshold relation now give (3). In particular,

$$
\tau\asymp k^{4/3}
\tag{5}
$$

uniformly on (1). The lower threshold error remains $O(k^{1/3})$; the logarithm is introduced only by the new uniform upper.

## Occupation comparison

Write $v=(\lambda_2,\lambda_3,\lambda_4)$ for ordinary labels, or the corresponding dropped superspin rows. An occupied neutral fast level $n\ge2$ has internal row support

$$
\mu_i\ge(v_i-n-s)_+,
\qquad i=1,2,3,
\tag{6}
$$

where the fixed shift is $s=2$ in the ordinary case and $s=4$ for raw coefficients of a superspin multiplet. This is the same exact branching statement as in the previous occupation proof. Neutrality makes nonzero $n$ even; the internal lower estimate allows every color type.

For $n\le\epsilon k$, the first two lower bounds in (6) stay proportional to $k$. The third may be zero, which is allowed by the lower theorem. On the compact first-two-row region, $F$ is uniformly $Ck^{1/3}$-Lipschitz in all three nonnegative rows. At the zero-third-row boundary this follows from its finite one-sided envelope derivative; there is no inverse-third-row loss. Therefore

$$
e^{\rm enl}_{v,n}\ge F(v)-Ck^{1/3}(n+1).
\tag{7}
$$

The internal first-row reduction just described justifies using the compact-cone lower bound even for arbitrarily large admitted first labels. For $n>\epsilon k$, exact ungauged nonnegativity and $F(v)=O(k^{4/3})$ prove (7) after increasing $C$.

Replacing $F(v)$ by the exact threshold using (3), and using $n\ge2$, gives

$$
\boxed{
e^{\rm enl}_{v,n}\ge\tau-Ck^{1/3}\log(2+k)\,n,
\qquad n\ge2.
}
\tag{8}
$$

At ordinary occupation zero the physical scalar-vacuum coefficient still has the exact lossless threshold. Orthogonal summation consequently proves

$$
q_2[u]\ge\tau^J_{\lambda,\chi}\|u\|^2
-Ck^{1/3}\log(2+k)\langle u,Nu\rangle.
\tag{9}
$$

The logarithm must be retained here. No claim is made that the new uniform trial proves the earlier log-free error through every angular wall.

## Actual exterior

The existing [actual complementary compression](actual-threshold-complement-gap.md) depends on the label through the exact ordinary threshold, (9), and (5). Its oscillator occupation is absorbed once

$$
R\ge Ck^{1/3}\log(2+k),\qquad
R^5\ge C(\tau+R)^2.
\tag{10}
$$

It therefore gives the actual Dirichlet gap $QHQ\ge\tau+cR$ on the same intrinsic separated annuli. The projection, geometry, density, and full internal energy domain are unchanged.

The [low-orbit energy barrier](low-orbit-energy-barrier.md) supplies, on this larger angular cone,

$$
q_s[f]\ge\left(\tau^J_{\lambda,\chi}+b\frac{k^2}{R^2}\right)\|f\|^2.
\tag{11}
$$

This is the replacement for the earlier fourth-row harmonic bound. Small relative degrees pay an internal gap of order $k^{4/3}$; near-minimal internal channels have relative degree proportional to $k$. It applies to the full unprojected ordinary coefficient form and does not assert that interacting channels decouple.

Set

$$
R_k=k^{9/16},\qquad \frac8{15}<\frac9{16}<\frac7{12}.
\tag{12}
$$

For all $R\ge c_0R_k$, both conditions in (10) hold. The unchanged retained diagonal and restricted-input Schur estimate, with $h_R=1+\tau/(cR)$, reads

$$
\mathfrak f_\tau[f]
\ge(1-Ch_RR^{-3})q_s[f]-\tau\|f\|^2
-Ch_RR^{-2}\|f\|^2.
\tag{13}
$$

The same complementary-minimizer bound recovers the full norm. Its scale ratios are exactly those in [anisotropic gluing](anisotropic-threshold-gluing.md#ordinary-exterior-and-core):

$$
h_RR^{-3}=O(k^{-11/12}),\qquad
\frac{1+\tau/R+\tau^2/R^2}{k^2}=O(k^{-11/24}),\qquad
\frac{\tau^2}{R^5}=O(k^{-7/48}).
\tag{14}
$$

The logarithm in (8) enters only the already satisfied occupation condition in (10). Thus (11)–(14) give the actual ordinary full-norm exterior estimate

$$
q_H[u]-\tau^J_{\lambda,\chi}\|u\|^2
\ge c\min\{R,k^2/R^2\}\|u\|^2.
\tag{15}
$$

## Core and ordinary gluing

The new [adaptive Gram core](adaptive-gram-angular-core.md#actual-form-and-total-type) proves, on the whole cone (1),

$$
q_H[u]\ge\left[F(\lambda_2,\lambda_3,\lambda_4)
+\frac{(\lambda_1-D)^2}{88\mathcal R^2}\right]\|u\|^2
\tag{16}
$$

whenever $u$ is supported in $|X|\le\mathcal R\le\epsilon k^{7/12}$. The bounded fermion shift $D$ and constants are uniform. This supported form does not require a positive fourth row or any row separation.

At $\mathcal R=2R_k$, the positive term in (16) is of order $k^{7/8}$. It dominates the $O(k^{1/3}\log(2+k))$ difference between $F$ and the exact threshold. Hence the core is strictly above that threshold. The existing regular-singleton estimate costs $ckR$ because the third total row is proportional to $k$; on $R\ge c_0R_k$ this exceeds $\tau=O(k^{4/3})$. The noncommuting region likewise costs $cR^4-CR$.

The invariant radial and shape partition therefore has the same covering and error budget as in the completed rectangular and anisotropic proof. Its $O(R^{-2})$ exterior errors are absorbed since

$$
\frac{\min\{R,k^2/R^2\}}{R^{-2}}
=\min\{R^3,k^2\}\longrightarrow\infty.
\tag{17}
$$

The core-transition error is absorbed by (16). Summing gives a strictly positive bounded-weight comparison above the exact ordinary threshold. It excludes subthreshold spectrum and an eigenvector at threshold. The known essential threshold then identifies the spectral bottom. This proves the ordinary part of (2).

## Exact superspin gluing

Let $\mathcal B_\kappa$ be the ordinary support of $F_{256}\otimes V_\kappa$ and define

$$
\tau_0=\min_{\lambda\in\mathcal B_\kappa}\tau^J_{\lambda,\chi},\qquad
B=\max_{\lambda\in\mathcal B_\kappa}\tau^J_{\lambda,\chi},\qquad
\Delta=\tau^W_{\kappa,\chi}-\tau_0.
$$

The exact threshold relation and (3) imply

$$
\tau_0\le B\le\tau^W_{\kappa,\chi},\qquad
\Delta=O(k^{1/3}\log(2+k)).
\tag{18}
$$

Every ordinary constituent lies in a fixed enlarged version of (1). The ordinary conclusion and exact Clifford decomposition already exclude a superspin eigenvalue $E\le B$. Suppose, then, that a remaining eigenvalue obeys $B<E\le\tau^W_{\kappa,\chi}$. It satisfies

$$
E\asymp k^{4/3},\qquad
\delta:=\Delta/E=O(k^{-1}\log(2+k)),\qquad
\Delta=o(R_k).
\tag{19}
$$

The ordinary complementary gap therefore remains a gap of order $R$ above $E$ on all exterior annuli. Let $f$ be the raw covariant coefficient of a localized member of the finite normalized eigencharge orbit, and $\Pi$ the exact slow-superspin projector. The energy/angular trade proved in [low-orbit-energy-barrier.md](low-orbit-energy-barrier.md#exact-superspin-restoration) is

$$
q_s[f]\ge\left[\tau^W_{\kappa,\chi}+B_R-\theta_R\Delta\right]\|f\|^2
-(1-\theta_R)\Delta\|(1-\Pi)f\|^2,
\tag{20}
$$

where $B_R=bk^2/R^2$ and $\theta_R=O(k^{2/3}/R^2)$. The additional scalar loss obeys

$$
\theta_R\Delta=O(k\log(2+k)/R^2)=o(B_R).
\tag{21}
$$

Thus (20) gives the same positive barrier and no larger leakage coefficient than the existing exact-superspin proof. It is crucial that the trade is applied to the spatially localized raw coefficient. No angular barrier or annular support is assigned to the nonlocally projected coefficient.

The finite Clifford average bounds the orbit-averaged leakage by the squared actual charge defect divided by $E$. With $h_R=1+E/(cR)$, the old absorption coefficients retain the forms

$$
a_R=Ch_RR^{-3},\quad
\beta_R=C\delta h_R^2R^{-6},\quad
c_R^1=C\delta h_R^2R^{-5},\quad
d_R=C\delta h_RR^{-3}.
\tag{22}
$$

Compared with the completed strict-cone calculation, only an extra factor $\log(2+k)$ occurs in the terms containing $\delta$. Every corresponding ratio already decays as a strictly negative power of $k$, uniformly on $R\ge c_0R_k$, so the absorptions remain valid. Equation (21) removes the only new loss. Exact square completion and full-norm recovery consequently give

$$
D_R\ge c\min\{R,k^2/R^2\}\,
\mathbb E_I\|\eta_R\zeta_I\|^2
-C\delta J_R^{\rm loc}.
\tag{23}
$$

The final term is bounded by the ordinary IMS density. The same ordinary constituent support permits (16) on the core, and its margin dominates $E-F$. Singleton and noncommuting margins are unchanged. The finite eigencharge-orbit IMS identity and (17) absorb every ordinary localization cost and the extra $O(\delta)$ cost in (23). A nonzero eigenvector would then have a positive weighted norm bounded above by zero. This excludes $B<E\le\tau^W_{\kappa,\chi}$, including its upper endpoint.

The exact essential spectrum is already $[\tau^W_{\kappa,\chi},\infty)$. Any spectrum below it in the positive restriction is discrete, while the ordinary bounds exclude the zero edge. Therefore excluding those eigenvalues proves the superspin part of (2).

## Remaining region

The earlier strict-chamber and near-rectangular nonbinding results are contained in (2). The source-based internal refinement now extends their log-free threshold remainder to the complete cone, while the argument above needs only the elementary logarithmic bound. The new theorem removes every angular-wall and small-fourth-row restriction on a fixed compact cone with positive third scaled row.

The quantitative estimates are not uniform as $\lambda_3/\lambda_1\to0$. More importantly, none of the inequalities excludes point spectrum at energy strictly above the sector threshold. These two issues, and ranks beyond SU(3), remain outside the theorem. No rank in the original assertion has been resolved.
