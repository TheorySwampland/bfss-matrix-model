# Fast current from excitation energy

A separated quadratic fast sector admits a current estimate for every density matrix, including entangled states and residual-gauge singlets. It uses the complete combined supercharge current, so no comparison with an additive-current exponential moment or small conditional entropy is needed. If its excitation energy per \(N^2\) is logarithmic and every assigned fast frequency has background gap at least \(R=s^{-\alpha}\), any \(\alpha>0\) gives an integrable current divided by \(s=m^2\).

The older unit's actual localized Hamiltonian comparison supplies the required excitation-energy bound on a specific region: bounded internal block amplitudes and cross gaps at least \(c/s\). A distance cutoff turns this into a new estimate for the actual Gibbs state localized to a deep subset of that region. This controls the assigned fast current, not the full physical current or the entire exterior region.

The [entry](../ENTRY.md) was reread in full. The [projected-current note](projected-frozen-current.md) fixes the balanced spinor convention; the [exterior-current note](exterior-supercharge-current.md) explains why a suitable exterior comparison would suffice for the mass response. The old [local cluster form comparison, equation (6)](../../bfss-low-temperature-energy/work/cluster-local-trace.md#proof-mechanism) is used with its recorded scope; no independent audit of that unchanged result is undertaken.

## Arbitrary-state fast bound

Take \(M\) real oscillator modes, with background frequencies \(r_j\ge R>0\), regulated frequencies \(\Omega_j=(r_j^2+s)^{1/2}\), and one complex fermion mode for each real oscillator. The physical root sectors consist of complete charged groups. In a balanced supercharge basis, the combined fast operators satisfy

\[
Q_f^2=H_{f,0}\ge0,\qquad
C_f^2=W_f=\frac12\sum_{j=1}^M x_j^2,\qquad
H_{f,s}=H_{f,0}+sW_f.
\tag{1}
\]

The coordinates in (1) have kinetic mass one; they are obtained from physical fast coordinates by \(x=\sqrt N\,Y\). This is a unitary coordinate rescaling, with no change of energy. Define the full current

\[
J_f=i[Q_f,C_f].
\tag{2}
\]

Cross terms between modes remain in (2). No product-state assumption is made.

Let \(n_{b,j}\) and \(n_{f,j}\in\{0,1\}\) be the oscillator and fermion excitation numbers in the diagonal quadratic Hamiltonian. Define

\[
\begin{aligned}
E_0&=\frac12\sum_j(\Omega_j-r_j),\\
K&=H_{f,s}-E_0
=\sum_j\left(\Omega_j n_{b,j}+r_j n_{f,j}\right)\ge0.
\end{aligned}
\tag{3}
\]

The auxiliary excitation operator \(K\) is bookkeeping inside the estimate. The original positive zero-point contribution \(E_0\) is retained throughout; the prescribed BFSS observable is not redefined or vacuum-subtracted. Rationalization gives

\[
0\le E_0
=\frac s2\sum_j\frac1{\Omega_j+r_j}
\le\frac{Ms}{4R}.
\tag{4}
\]

For each real oscillator, dropping its positive kinetic energy gives the form inequality

\[
\frac{x_j^2}{2}
\le\frac{H_{b,j}}{\Omega_j^2}
=\frac{n_{b,j}+1/2}{\Omega_j}.
\]

Summing and using \(\Omega_j\ge R\) proves

\[
W_f\le\frac K{R^2}+\sum_j\frac1{2\Omega_j}
\le\frac K{R^2}+\frac M{2R},
\qquad
0\le H_{f,0}=K+E_0-sW_f\le K+E_0.
\tag{5}
\]

Let \(\tau\) be any density matrix with \(\operatorname{Tr}\tau K<\infty\). Hilbert–Schmidt Cauchy–Schwarz applied to \(Q_f\tau^{1/2}\) and \(C_f\tau^{1/2}\) gives

\[
\begin{aligned}
|\operatorname{Tr}\tau J_f|
&\le2
\sqrt{\operatorname{Tr}(\tau Q_f^2)\,
\operatorname{Tr}(\tau C_f^2)}\\
&\le
\boxed{
2\sqrt{\left(\langle K\rangle_\tau+\frac{Ms}{4R}\right)
\left(\frac{\langle K\rangle_\tau}{R^2}+\frac M{2R}\right)}.
}
\end{aligned}
\tag{6}
\]

Finite \(K\) expectation supplies the domains needed for this quadratic-form current. Equation (6) is independent of temperature and of the entropy of \(\tau\). It remains true when \(\tau\) is entangled across roots, across fermions and bosons, or with an untraced auxiliary system. It also remains true after exact residual-torus projection: the balanced \(Q_f,C_f\) preserve that subspace, and restriction cannot invalidate a form inequality. In fact (6) does not require singlet support at all, which is useful when a fast marginal carries charge compensated by a slow sector.

## Subnormalized and varying-background form

The same estimate applies to a positive trace-class operator \(\eta\) of trace \(p\le1\), with every constant term multiplied by \(p\). More generally let \(\eta_z\) be a measurable family of positive fast density operators, where \(z\) labels slow backgrounds and possibly cluster charts. Assume every assigned gap is at least the common \(R\), and put

\[
\mathcal E=\int\operatorname{Tr}(\eta_zK_z)\,d\nu(z),
\qquad
\mathcal M=\int M_z\operatorname{Tr}\eta_z\,d\nu(z).
\tag{7}
\]

Applying Cauchy–Schwarz once more over \(z\) gives

\[
\boxed{
\left|\int\operatorname{Tr}(\eta_zJ_{f,z})\,d\nu(z)\right|
\le2\sqrt{
\left(\mathcal E+\frac{\mathcal M s}{4R}\right)
\left(\frac{\mathcal E}{R^2}+\frac{\mathcal M}{2R}\right)}.
}
\tag{8}
\]

There is no division by the probability of the localized region. A decomposition with many charts is usable if their total localized mass and energy budget are controlled; the formula does not itself provide such a cover.

Set \(k=\mathcal E/N^2\) and \(\nu_f=\mathcal M/N^2\). For physical charged fast modes, \(\nu_f\le8\) if the total localized mass is at most one. Dividing (8) by \(sN^2\) and expanding the square root yields

\[
\frac{|\langle J_f\rangle_\eta|}{sN^2}
\le
\frac{2k}{sR}
+\frac{\sqrt{2\nu_fk}}{s\sqrt R}
+\frac{\sqrt{\nu_fk}}{\sqrt s\,R^{3/2}}
+\frac{\nu_f}{\sqrt{2s}\,R}.
\tag{9}
\]

If \(k\le C_I\log(e/s)\), \(R=s^{-\alpha}\), and \(\alpha>0\), the four powers in (9) are respectively

\[
s^{-1+\alpha}\log(e/s),\quad
s^{-1+\alpha/2}\sqrt{\log(e/s)},\quad
s^{-1/2+3\alpha/2}\sqrt{\log(e/s)},\quad
s^{-1/2+\alpha}.
\tag{10}
\]

All are integrable at zero. The slowest decay is bounded by \(C_{\alpha,I}s^{-1+\alpha/2}\sqrt{\log(e/s)}\) for sufficiently small \(s\). More generally, an excitation budget \(k\le C_I s^{-\gamma}\log(e/s)^b\), with \(0\le\gamma<\alpha\), still suffices. This identifies a quantitative energy target rather than an entropy-closeness target.

## Restricted actual Gibbs application

Fix an ordered block partition \(\boldsymbol n=(n_1,\ldots,n_K)\), an internal amplitude bound \(A>0\), and \(0<\varepsilon<1\). Let \(\Omega_{\boldsymbol n,A,R}\) be the old unit's open gauge-invariant region in which every internal traceless block matrix in all nine spatial directions has operator norm below \(A\), and every cross-block eigenvalue gap of \(X_1\) exceeds \(R\). Relative centers and cross-boson excitations are unrestricted.

For \(R\ge16/(\varepsilon s)\), the recorded [actual local form comparison](../../bfss-low-temperature-energy/work/cluster-local-trace.md#proof-mechanism), after dropping only its displayed nonnegative slow terms, gives

\[
H_{N,\sqrt s}^{D,\Omega}
\ge(1-\varepsilon)H_f
-12\sqrt2\,A\sum_i n_i^2
-\frac{320(N^2-1)}{3\varepsilon R^2}.
\tag{11}
\]

This is a comparison for the original localized singlet Hamiltonian, with its connecting Yukawa contributions already controlled by that prior result. It is stronger than a frozen-trace comparison and is valid for arbitrary vectors in the Dirichlet form domain. Its amplitude and separation assumptions are essential.

Choose a fixed \(\ell>0\), and a Lipschitz function \(h:[0,\infty)\to[0,1]\) equal to zero on \([0,1]\) and one on \([2,\infty)\). Define

\[
f_\Omega(X)
=h\!\left(\frac{\operatorname{dist}(X,\Omega^c)}{\ell}\right).
\tag{12}
\]

The distance is in the original Euclidean matrix-coordinate metric. It is gauge invariant and \(1\)-Lipschitz, so
\(|\nabla f_\Omega|\le\|h'\|_\infty/\ell\) almost everywhere. The multiplier vanishes in a full neighborhood of \(\Omega^c\); multiplication by it places a physical form-domain vector in the Dirichlet form domain of \(\Omega\). Compact radial cutoff and ordinary local smoothing justify the same statement for the unbounded region. This construction uses a deep subset of \(\Omega\), without asserting that it covers the whole region or the full exterior.

Let \(\rho=\rho_{N,\beta,s}\) be the actual full-singlet Gibbs state and \(\eta=f_\Omega\rho f_\Omega\). The eigenstate IMS identity gives

\[
\operatorname{Tr}(H\eta)
=\operatorname{Tr}(\rho f_\Omega^2H)
+\frac1{2N}\langle|\nabla f_\Omega|^2\rangle_\rho
\le N^2u_N+\frac{\|h'\|_\infty^2}{2N\ell^2},
\tag{13}
\]

because \(H\ge0\) and \(0\le f_\Omega^2\le1\); the first term is understood by its energy-eigenstate sum. No commutation of \(H\) and \(f_\Omega\) is asserted. Apply (11) to this subnormalized state and use \(K_f\le H_f\). Since \(\sum_i n_i^2\le N^2\),

\[
\boxed{
\frac{\operatorname{Tr}(\eta K_f)}{N^2}
\le\frac1{1-\varepsilon}
\left[
u_N+12\sqrt2\,A
+\frac{320}{3\varepsilon R^2}
+\frac{\|h'\|_\infty^2}{2N^3\ell^2}
\right].
}
\tag{14}
\]

Here \(H_f,K_f,J_f\) are interpreted in the exact reduced coordinates used by (11), and the expectation is pulled back by that isometry. The arbitrary-state/direct-integral estimate (8) is valid in those coordinates even when the actual fast state is correlated with the slow variables or constrained by the residual block group.

The established actual energy bound \(u_N\le C_I\log(e/s)\) now makes (14) a logarithmic fast excitation budget, uniformly in rank and partition, for fixed \(A,\ell,\varepsilon\). Taking \(R=c/s\), \(c\ge16/\varepsilon\), in (9) proves

\[
\boxed{
\frac{|\operatorname{Tr}(\eta J_f)|}{sN^2}
\le C_{I,A,\ell,\varepsilon,c}\,
s^{-1/2}\sqrt{\log(e/s)}
}
\tag{15}
\]

for sufficiently small \(s\). The right side is integrable. Thus the assigned combined fast current is controlled in an actual Gibbs localization, without a frozen-Gibbs or conditional-entropy assumption.

## Coverage and full-current defect

Equation (15) leaves two separate requirements.

* The exterior localization from the new current route does not imply the strong cross-gap and bounded internal-amplitude assumptions of \(\Omega_{\boldsymbol n,A,c/s}\). Large radius can coexist with a large interacting block, colliding eigenvalues, or only a small number of separated colors.
* The full current contains internal-block, relative-center, slow-momentum, cross-current, and cubic interaction contributions. Equation (15) controls the complete combined current of the assigned quadratic fast sector, including its internal cross-mode terms. It does not identify that operator with the full current.

For a proposed full exterior decomposition, the missing statement can be expressed as an actual weighted fast-energy estimate together with an upper bound on the signed expectation of

\[
\chi_{\rm ext}\,\overline J
-\sum_a f_aJ_{f,a}f_a,
\tag{16}
\]

including any uncovered region and localization/current mismatch. The exterior theorem only needs a suitable one-sided upper bound; no absolute Yukawa replacement is necessary. A complete decomposition would also need a controlled total IMS budget and total multiplicity. No such global construction is proved here.

The mass exponents explain why the excitation-energy formulation matters. Replacing the signed fast Hamiltonian by existing absolute positive-energy estimates yields, at best, a budget of the order \(k\lesssim s^{-1/2}\log(e/s)^{1/2}\). In (9), integrability then requires a gap threshold \(R=s^{-\alpha}\) with \(\alpha>1/2\). By contrast, the current exterior cutoff with \(W/N^2\) of order \(s^{-\delta}\), \(0<\delta<1\), only sets an extent scale \(s^{-\delta/2}\), whose exponent is below \(1/2\); even that extent is not a lower bound on every cross gap. The logarithmic signed excitation budget removes this particular exponent loss, but obtaining it on a sufficiently broad set remains the main comparison problem.
