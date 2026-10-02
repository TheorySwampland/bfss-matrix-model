# Ordered oblique divergence diagnostic review

The complete [ordered oblique divergence diagnostic](ordered-oblique-divergence-diagnostic.md), including all twenty equations, passes this independent review. The full contracted moving divergence has the stated amplitude-dependent negative coefficient. The physical Hilbert–Schmidt cap supplies the stated compensation, and the resulting ordinary scalar Dirichlet heat bound is uniform in the amplitude \(R\). These conclusions have different domains and are consistent with each other.

The complete [entry](../ENTRY.md), [problem](../input/problem.md), source, and [ordered oblique kinetic form](ordered-oblique-block-kinetic.md) were read. The axial quadratic matrix was independently checked against the full matrix commutator expansion. Both the analytic off-locus derivative and a numerical derivative in all internal Hermitian directions were checked. No derivative of the commuting-only simplification in the kinetic source was substituted for the complete divergence.

## Physical normalization

Source (1) has two distinguished cross gaps equal to \(r\). Choosing an ordered chart with a smaller prescribed separation puts the background strictly inside that chart. Removing the total trace changes none of the cross operators.

The factor \(1/\sqrt2\) in source (2) makes \(\operatorname{Re}y_{ja}\) and \(\operatorname{Im}y_{ja}\) real Hilbert–Schmidt orthonormal coordinates. There are eight spatial slots, two colors, and two real orientations, for a total of \(32\) real directions. The orbit generator can be written with upper block \(k/\sqrt2\) and lower block \(-k^*/\sqrt2\). Its commutator with \(B_I\) has upper block \(-D_Ik/\sqrt2\). This verifies the minus sign in source (4).

For a block Hermitian direction \(H^{(j)}\), direct contraction of \([k,Y_j]\) gives \(\operatorname{Re}(y_j^*E k)\), where \(E=H^+-H^-I_2\). Thus \(C_Y^*H^{(j)}=E y_j\), as in source (6). The relative-trace basis direction contributes \(E=\sqrt{3/2}I_2\); it must not be omitted.

## Actual quadratic matrix

Write \(C_{ij}=[B_i,B_j]\). The complete part of the unordered commutator sum that is quadratic in \(Y\) is

\[
Q_2(B;Y)=\sum_{i<j}
\left(\|[B_i,Y_j]+[Y_i,B_j]\|_{\rm HS}^2
+2\operatorname{Re}\langle C_{ij},[Y_i,Y_j]\rangle_{\rm HS}\right).
\tag{1}
\]

The first term in (1) gives the off-diagonal axial block \(-D_jD_i\). The background pairing gives \([D_i,D_j]\), so their sum is \(D_iD_j-2D_jD_i\). The diagonal blocks are \(S-D_i^2\). This independently verifies the complete matrix in source (3), including its curvature contribution and ordering of factors.

At the stated background, the spatial \(2,2\) block is \(r^2I_2\), and the other seven diagonal blocks are \(\operatorname{diag}(w^2,r^2)\). The minimum eigenvalue is \(r^2>0\). The actual matrix therefore remains positive on an open neighborhood for every finite \(R\), permitting all of the derivatives used below.

## Complete derivative

The matrix \(F=G^{1/2}\Omega G^{-1/2}\) satisfies \(F^2=GK\) on that positive neighborhood. At the background it is diagonal with entries \(\omega_a\) in every spatial slot. Differentiating this identity gives source (7), with denominator \(\omega_a+\omega_b\). This is the derivative of the actual off-locus coefficient.

For variations of \(B_2\), the other nonzero cross operator is \(D_1=rI_2\), so the family remains commuting even for an arbitrary Hermitian variation of \(D_2\). The coefficient is exactly \(-D_2(r^2I_2+D_2^2)^{-1/2}\). Its matrix divided difference proves source (8), including the continuous diagonal value and the endpoint \(R=0\).

For a variation \(E\) of \(B_j\), \(j\ge3\), \(dS=0\). The only nonzero spatial blocks of \(dG\) and \(dK\) connect slots \(2\) and \(j\). In particular,

\[
(dG\,K+G\,dK)_{2a,jb}
=\frac{t_a(\omega_a^2+\omega_b^2)-2\omega_a^2t_b}{r^2}E_{ab}.
\tag{2}
\]

Inserting (2) in the Sylvester derivative and differentiating \(-S^{-1}D_\perp^*F\) gives

\[
(d\mathcal T_j)_{ab}
=-\left(\frac1{\omega_a}
+\frac{(t_a-t_b)^2}{r^2(\omega_a+\omega_b)}\right)E_{ab}.
\tag{3}
\]

This proves source (9) independently. In particular the term growing with the difference of the transverse eigenvalues remains after differentiating and combining all factors.

The four induced basis matrices obey \(\sum_EEXE=\operatorname{Tr}(X)I_2+X\). Their squared entry contractions have weight two on a diagonal entry and weight one on an off-diagonal entry. The factor \(1/2\) in the moving divergence then gives source (10). Spatially mixed coefficients vanish because the derivative in (3) contributes only to slot \(j\); the Hermitian basis contraction removes color-mixed entries.

Substitution of \((t_1,t_2)=(R,0)\) yields exactly source (11). For example \(J_{21}=w/r^2\) and \(J_{12}=1/w+(w-r)/r^2\). At \(R=0\), every coefficient is \(-3/(2r)\). The only nontrivial entry of \(G^{1/2}\) is \(w/r\) on the two real orientations of \(y_{21}\), so the normalized coefficients and real multiplicities \(16,2,14\) in source (12) are correct.

## Uncapped test

The ordinary frozen oscillator has sixteen real frequencies equal to \(w\) and sixteen equal to \(r\). Its full zero point is therefore \(E_0=8(w+r)\), as in source (13). In the normalized coordinates, each complex pair has variance \(1/(N\omega_a)\). Summing the coefficients of source (12) gives

\[
\begin{aligned}
\langle\mathcal V_{\rm move}\rangle_0
&=-\frac4{Nw}\left(\frac2w+\frac w{r^2}\right)
-\frac1{2Nr}\left(\frac9r+\frac8w+\frac{7w}{r^2}\right)\\
&=-\frac8{Nw^2}-\frac{17}{2Nr^2}
-\frac4{Nrw}-\frac{7w}{2Nr^3}.
\end{aligned}
\tag{4}
\]

This verifies source (14). Since the frozen excitation energy vanishes on this Gaussian, the stated unrestricted-fiber lower allowance cannot hold uniformly in \(R\). Gaussian approximation by compact cutoffs also gives the same test if an inequality is initially stated only on a compact core.

The source correctly treats this as a zero-shift bosonic reference state, without asserting a full physical singlet. Its physical longitudinal variance is \(w/(Nr^2)\), so the test does not remain inside a fixed cap in \(Y\). It also supplies no negative bound for the sum of all live kinetic terms.

## Cap uncertainty

For a compactly supported state in \(\{|Y|<\rho\}\), integration of the divergence of \(\sqrt GY\,|\psi|^2\) gives

\[
\operatorname{Tr}_{\mathbb R}\sqrt G\,\|\psi\|^2
=-2\operatorname{Re}\langle G^{1/2}\nabla_Y\psi,Y\psi\rangle.
\tag{5}
\]

Cauchy–Schwarz and \(\|Y\psi\|\le\rho\|\psi\|\) prove the constant \(1/(8N\rho^2)\) in source (15). The trace is exactly \(30+2w/r\). Thus its weaker lower bound \(w^2/(2Nr^2\rho^2)\) has the correct factor. The proof works for Hilbert-space-valued functions.

For a constant Hermitian momentum shift, the corresponding term in the integration-by-parts pairing is purely imaginary before taking the real part in (5), and hence vanishes. The same uncertainty estimate holds with the shifted covariant derivative. Independently, the position commutators in the frozen annihilation identity imply \(H_{\rm exc}\ge0\), including noncommuting constant finite matrix shifts. No commutator between two shifted momenta or external Casimir bound is needed.

Every absolute raw-coordinate coefficient in source (11) is at most \(w/(2r^2)+1/r\). This proves source (16) on the original physical cap. This bound is deliberately taken in \(Y\), where the cap hypothesis is given.

## Compensation

Set \(x=\rho^2\) and \(\delta=x/(16r^2)\). For \(0<x\le8r^2\), one has \(0<\delta\le1/2\). The potential of the frozen oscillator is nonnegative, so \(H_{\rm exc}\ge T_G-8(w+r)\). Applying this estimate only to \(\delta H_{\rm exc}\), and then the cap uncertainty, gives

\[
\delta H_{\rm exc}+\mathcal V_{\rm move}
\ge\frac{w^2}{32Nr^4}-\frac{xw}{r^2}-\frac{3x}{2r}
\ge-8Nx^2-\frac{3x}{2r}.
\tag{6}
\]

The second inequality is the exact unrestricted minimum of the displayed scalar quadratic. This proves source (17)–(18), uniformly in \(R\), while retaining \((1-\delta)H_{\rm exc}\). The constant-shift extension uses the same two inputs and is therefore valid as a form statement.

For \(N=3\), \(pq=2\), and \(x=2C/(3r)\), direct substitution gives

\[
\delta=\frac{C}{24r^3},
\qquad
8Nx^2+\frac{3x}{2r}
=\frac{32C^2/3+C}{r^2},
\qquad
x\le8r^2\ \Longleftrightarrow\ r^3\ge C/12.
\tag{7}
\]

All constants and the cap condition in source (19) follow. The parameterization has the coarea radius scale; it does not assert that the present distinguished coordinate is the largest-coordinate choice of a coarea construction.

## Dirichlet heat bound

At any fixed background, \(G\) is positive and constant. On an arbitrary bounded open subset \(\mathcal O\) of the physical cap, the quadratic potentials are bounded and the Dirichlet form domain is \(H_0^1(\mathcal O)\). Zero extension is the relevant form-domain inclusion. It extends the nonnegative oscillator and cap inequalities from compact cores without any boundary regularity assumption.

Apply min–max to source (18), then enlarge the Dirichlet oscillator domain to its complete space. With \(s=\beta(1-\delta)>0\), the complete zero-point-subtracted oscillator trace is

\[
\operatorname{Tr}e^{-sH_{\rm exc}}
=(1-e^{-sw})^{-16}(1-e^{-sr})^{-16}.
\tag{8}
\]

This proves the first line of source (20), including its scalar exponential. Since \(w\ge r\), the second line follows in the stated direction. The finite oscillator majorant proves trace class as well. A finite constant multiplicity contributes its dimension. The explicit trace formula is confined to the ordinary zero-shift scalar oscillator, as the source states; it is not inferred for arbitrary noncommuting finite shifts from the form extension alone.

## Numerical check

The complete preserved [numerical script](ordered-oblique-divergence-check.py) was read. Its mathematical body agrees with the independently run calculation; its inline dependency declaration pins NumPy and its random seed is \(4317\). The calculation formed the actual off-locus matrices \(K\), \(G^{1/2}\), and \(\Omega\), then used central differences of \(\mathcal T\) in all \(32\) real block directions. It accumulated the complete Hermitian quadratic divergence matrix before normalizing by \(G^{1/2}\). Relative trace and imaginary internal off-diagonal directions were included.

At a noncommuting perturbed background, ten random cross tuples were also checked directly with (1), giving maximum absolute discrepancy \(1.14\times10^{-12}\) from the axial matrix expression. For \(r=1\), the complete divergence was tested at \(R=0,1,10,100,1000\), using steps \(\{10^{-2},3\times10^{-3},10^{-3},3\times10^{-4}\}/\max(1,R)\). Every tested perturbed quadratic matrix was positive, with smallest eigenvalue at least \(0.9929\).

The numerical error and convergence figures reported in the final source agree with this calculation. The largest raw-coordinate discrepancy at the smallest steps is approximately \(7.025\times10^{-8}\), below the stated \(7.1\times10^{-8}\) ceiling. In particular the normalized low-frequency transverse coefficient approaches \(-5.574690\), \(-50.507500\), and \(-500.500750\) at the last three amplitudes. The smaller physical longitudinal coefficient at \(R=1000\) suffers amplified cancellation error after normalization, below the separately reported \(7.3\times10^{-5}\) ceiling. These checks support the complete derivative; the formulas and cap proof above supply the analytic result.

## Scope

All twenty equations pass. The uncapped test excludes the stated scalar allowance for the moving term alone. The cap compensation establishes an all-state frozen form bound and its ordinary scalar heat consequence for this three-color family.

Neither calculation supplies the uncertainty estimate for the actual live shifted derivative containing \(P_B\): its adjoint has additional block-divergence terms. The source explicitly preserves this distinction. Also, \(\|B_1\|_{\rm HS}^2=2r^2/3\) and \(\|B_2\|_{\rm HS}^2=2R^2/3\), so the large-amplitude diagnostic does not use the largest coordinate. No statement for every selected chart, general-rank tree, complete live heat factorization, or thermal limit follows.
