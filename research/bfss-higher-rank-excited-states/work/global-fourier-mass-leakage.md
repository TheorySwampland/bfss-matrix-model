# Global Fourier mass leakage

Date: 2026-10-12. Status: new exact fiber calculations and a charge-level obstruction for the actual BFSS operator on a regular gauge chart. These calculations have not been independently reviewed. They prove compulsory dressing of the bare Gaussian band, not absence of positive point spectrum.

## Result

The polynomial mass in [global Fourier charge](global-fourier-charge.md) has a nonzero component that cannot cancel against the full central-parameter derivative on a bare physical Gaussian. The distinction between the eight unused positive-chirality fermions is decisive: one is the fixed charge spinor \(v\), denoted \(B\), and seven are orthogonal to \(v\), denoted \(C\).

Project the exact charge applied to a bare Gaussian section onto the fast fermion sector with exactly one \(C\)-root hole, no \(B\)-root hole, and no active negative-chirality root excitation. The resulting map is pointwise injective for every \(N\ge3\) and every regular diagonal central parameter. Its squared norm is

\[
\left[
\frac72\sum_{\alpha>0}\frac{|\alpha(h)|^2}{\omega_\alpha}
+28\sum_{a<b<c}\frac1{\omega_{ab}\omega_{bc}}
\right]\|u\|^2.
\tag{1}
\]

Here \(\zeta=\operatorname{diag}(\zeta_1,\ldots,\zeta_N)\), with \(\zeta_1>\cdots>\zeta_N\), \(\omega_{ab}=\zeta_a-\zeta_b\), and \(h=(h_1,\ldots,h_8)\) is the tuple of transverse Cartan matrices. The slow amplitude \(u(h,\zeta)\) is arbitrary and can take values in the entire Cartan Clifford module.

The second term is the actual root-triangle interaction. It is strictly positive for \(N\ge3\), including at \(h=0\). Thus no nonzero exact charge eigenfunction can remain wholly in this bare Gaussian band on an open regular chart. The conclusion includes color-orbit derivatives fixed by the Gauss constraint.

The same interaction is removable to first order by an inverse-fast-charge correction. At \(h=0\), \(\zeta=R\zeta_0\), its norm is \(O(R^{-3/2})\). Consequently compulsory dressing is compatible with scattering and with possible bound states; it is not a radiation-injectivity theorem.

## Exact chart and polarization

Use \(\operatorname{Tr}(t_at_b)=\delta_{ab}\), real bracket \([X,Y]_{\mathfrak g}=(XY-YX)/i\), and a unit real \(v\) satisfying \(\Gamma^9v=v\). In the notation of the preceding note,

\[
A_i^a=\psi^a(\Gamma^iv),\qquad B^a=\psi^a(v),
\qquad C_A^a=\psi^a(w_A),\quad 1\le A\le7,
\]

where \(w_A\) is an orthonormal basis of \(v^\perp\cap\ker(\Gamma^9-1)\). The global Fourier charge was

\[
\widehat Q_v=\mathscr D+B\cdot k-\mathcal M,\qquad
\mathcal M=\sum_A C_A\cdot\mu_A,
\quad
\mu_A=\sum_{i<j}(w_A^T\Gamma^{ij}v)[x_i,x_j]_{\mathfrak g}.
\tag{2}
\]

Inverting the Fourier transform in the central variable gives \(k\mapsto-i\partial_\zeta\). We work on the regular chart where \(\zeta=x_9\) is diagonal and decompose \(x_i=h_i+q_i\), with \(h_i\) Cartan and \(q_i\) off diagonal. The derivative \(-iB\cdot\partial_\zeta\) includes derivatives tangent to the color orbit; it is not replaced by its Cartan part.

For a positive root \(\alpha=(a,b)\), use the real root plane

\[
t_{\alpha,x}=(E_{ab}+E_{ba})/\sqrt2,\qquad
t_{\alpha,y}=(E_{ab}-E_{ba})/(i\sqrt2).
\]

Then \([t_{\alpha,x},t_{\alpha,y}]_{\mathfrak g}=H_\alpha=E_{aa}-E_{bb}\), with \(|H_\alpha|^2=2\). The normalized bosonic Gaussian has covariance

\[
\mathbb E(q_{i,\alpha,x}^2)
=\mathbb E(q_{i,\alpha,y}^2)=\frac1{2\omega_\alpha}.
\tag{3}
\]

It is tensored with the fast fermion vector in which the eight active negative-\(\Gamma^9\)-chirality root modes are empty and the eight unused positive-chirality root modes are filled. Of the latter, one is the \(B\) mode and seven are the \(C_A\) modes. Write this full normalized fast vector as \(\Omega_\zeta\), and let \(P_\zeta\) project onto \(\Omega_\zeta\) tensored with the slow Cartan Clifford module.

This is the scalar physical fast line from the supplied [fast analysis](../input/openai/threshold-bound-state/sections/04-fast-analysis.tex). Its interpretation in the horizontal magnetic kernel is useful: the latter allows holomorphic guiding-center factors before Gauss reduction, but the physical constraint removes them. For a root plane,

\[
p\cdot\operatorname{ad}(\zeta)q
=-\frac i2\psi^T\operatorname{ad}(\zeta)\psi
\]

says that the nonnegative holomorphic orbital degree equals \(n_{\rm unused}-8\le0\). Thus the degree is zero and all unused modes are filled. For several roots, pair the full torus weight equation with a strictly positive coroot; every summand has the same sign, giving the same conclusion. This explains why the much larger unconstrained horizontal kernel reduces to the stated physical line.

## Mass norm

The Clifford identity proved in the preceding note is

\[
\mathcal M^2=\frac12\sum_{i<j\le8}|[x_i,x_j]_{\mathfrak g}|^2\,\mathbf1.
\tag{4}
\]

Consequently its norm on \(\Omega_\zeta u\) is independent of the slow fermion polarization. Also

\[
P_\zeta\mathcal M P_\zeta=0.
\tag{5}
\]

Indeed, root Clifford coefficients change a filled unused root mode into a hole, while Cartan Clifford coefficients multiply centered antisymmetric quadratic fast polynomials. Both have zero compression.

For completeness, define the covariance \(S\) on color space by \(S=(2\omega_\alpha)^{-1}\mathbf1\) on each real root plane and \(S=0\) on the Cartan. The independent spatial Gaussians give

\[
K(\zeta)=\sum_{a,b,c}(f^{abc})^2S_aS_b,
\qquad
\|\mathcal M\Omega_\zeta u\|^2
=\left[
\frac72\sum_{\alpha>0}\frac{|\alpha(h)|^2}{\omega_\alpha}
+14K(\zeta)
\right]\|u\|^2.
\tag{6}
\]

The linear-in-\(q\) commutators \([h_i,q_j]+[q_i,h_j]\) yield the first term: each spatial index occurs in seven pairs, and the root-plane covariance has trace \(1/\omega_\alpha\). Their cross term with the quadratic commutator has odd Gaussian degree and vanishes. The factor \(14\) in the second term is \(\frac12\binom82\), from (4).

In the matrix-unit normalization above, the root contractions are

\[
K(\zeta)=
\sum_{a<b}\frac1{\omega_{ab}^2}
+\sum_{a<b<c}\left[
\frac1{\omega_{ab}\omega_{ac}}
+\frac1{\omega_{ab}\omega_{bc}}
+\frac1{\omega_{ac}\omega_{bc}}
\right].
\tag{7}
\]

For the first term, the two ordered real root-plane brackets each have squared norm \(2\); their covariance factor is \(1/(4\omega_{ab}^2)\). Brackets between distinct roots are nonzero only when they form a root triangle. For each unordered pair of planes in such a triangle, the sum of squared structure constants over its four real-coordinate pairs is \(2\); including both orders and the covariance gives \(1/(\omega_\alpha\omega_\beta)\). This proves (7). Since \(\omega_{ac}=\omega_{ab}+\omega_{bc}\), each triangle bracket in (7) equals

\[
K_{abc}=\frac2{\omega_{ab}\omega_{bc}}.
\tag{8}
\]

These are exact polynomial Gaussian contractions, not a statistical estimate.

## Uncancellable one-hole component

Let \(R_{1C}\) project onto the fast fermion sector with exactly one unused \(C_A\)-root hole, no \(B\)-root hole, and no active-root excitation. It leaves the bosonic fast variables unrestricted. The mass terms reaching this sector are precisely the linear Cartan-root commutators and the root-triangle commutators. The same-root Cartan commutator leaves the fast fermion vector unchanged and does not belong to this sector.

For an arbitrary bare section \(\Phi=\Omega_\zeta u(h,\zeta)\),

\[
R_{1C}\mathscr D\Phi=0,
\qquad
R_{1C}(B\cdot\partial_\zeta)\Phi=0.
\tag{9}
\]

The first identity follows because the fast horizontal charge annihilates \(\Omega_\zeta\), while its slow Cartan derivative stays in the fast fermion vacuum.

For the second identity, derivatives within the diagonal Cartan vary the Gaussian and the amplitude but create no \(C\)-root hole. Color-orbit derivatives are an orbital derivative plus the fermionic color generator. The latter is a sum of bilinears of the same spinor component. Multiplication by \(B\) therefore cannot produce exactly one \(C\)-root hole with no \(B\)-root hole: a \(C\)-bilinear leaves the additional \(B\) action uncontracted; a \(B\)-bilinear can contract a \(B\) action but creates no \(C\) hole. A bilinear joining a slow and a fast mode obeys the same rule. Orbital derivatives do not alter fermion occupation. This argument also includes the change of the slow Clifford frame under color transport. Absorbing the gauge-chart density into \(u\) adds only scalar derivative terms and does not change (9).

Thus the exact full charge obeys

\[
R_{1C}Q_v(\Omega_\zeta u)
=-R_{1C}\mathcal M(\Omega_\zeta u).
\tag{10}
\]

The linear terms have odd bosonic degree, the triangle terms have degree two, and distinct root outputs or distinct triangles are orthogonal under their independent centered Gaussians. Removing the same-root Cartan contribution from (6)–(7) proves (1).

For \(N\ge3\), the coefficient in (1) is strictly positive throughout the regular chamber. Since \(R_{1C}\Phi=0\), equation \(Q_v\Phi=\lambda\Phi\) would force \(u=0\). This is an exact obstruction to a bare-band solution, even locally. It differs from the existing [common-fast-kernel obstruction](common-fast-kernel.md), which concerns noncommuting internal blocks: here the background is completely commuting, and the full polynomial interaction forces an excited fast component.

For a general coupled solution \(\Psi=P\Psi+(1-P)\Psi\), the same identity becomes a reconstruction requirement

\[
R_{1C}\mathcal M P\Psi
=R_{1C}(Q_v-\lambda)(1-P)\Psi.
\tag{11}
\]

The left map has a pointwise bounded left inverse on any compact regular parameter set, by (1). Equation (11) does not imply that either side vanishes. It controls the vacuum amplitude through a differential expression in the closed component, not through its outgoing radiation amplitude.

## Exact first dressing

Let \(D_\zeta\) denote the frozen fast charge on residual-torus-neutral vectors, and invert it on the orthogonal complement of its fast vacuum. The mass source in (5) lies in this complement. Its oscillator decomposition gives

\[
\begin{aligned}
\|D_{\zeta,\perp}^{-1}\mathcal M\Omega_\zeta u\|^2
={}&\left[
\frac74\sum_{\alpha>0}\frac{|\alpha(h)|^2}{\omega_\alpha^2}
+7\sum_{\alpha>0}\omega_\alpha^{-3}\right.\\
&\left.\hspace{12mm}
+14\sum_{a<b<c}
\frac1{\omega_{ab}\omega_{bc}\omega_{ac}}
\right]\|u\|^2.
\end{aligned}
\tag{12}
\]

The energy denominators can be identified without truncating the full operator. A linear Cartan-root term creates one bosonic quantum and one root hole, hence has \(D_\zeta^2\)-energy \(2\omega_\alpha\). The same-root Cartan term creates two bosonic quanta, also with energy \(2\omega_\alpha\). For a triangle \(\alpha+\beta=\gamma\), its three one-hole outputs have energies

\[
\omega_\gamma+\omega_\alpha+\omega_\beta
=\omega_\alpha+\omega_\beta+\omega_\gamma
=2\omega_\gamma.
\]

The three norms in that triangle are \(14/(\omega_\alpha\omega_\beta)\), \(14/(\omega_\alpha\omega_\gamma)\), and \(14/(\omega_\beta\omega_\gamma)\). Dividing their sum by \(2\omega_\gamma\) yields \(14/(\omega_\alpha\omega_\beta\omega_\gamma)\). These observations prove (12).

In particular, at \(h=0\) on a regular ray \(\zeta=R\zeta_0\), the mass leakage is of order \(R^{-1}\), while its inverse-fast-charge dressing is of order \(R^{-3/2}\). It is therefore consistent to cancel the bare leakage with a small but nonzero closed-channel component. No finite exact closure is asserted.

There is a further exact cancellation of a specific proposed feedback term:

\[
P\mathcal M D_{\zeta,\perp}^{-1}\mathcal M P=0.
\tag{13}
\]

The mass preserves parity of the active negative-chirality root fermions. The fast charge and its inverse flip that parity. The fast vacuum has fixed active parity, so the matrix element in (13) vanishes. This is not a calculation of the complete effective charge: derivatives of the projection, the \(B\)-term, energy dependence, and higher responses remain.

## Wall and remaining premise

Equations (7) and (12) also expose a nonuniformity at a degenerate central covector. If an adjacent gap \(\omega_{ab}\) tends to zero, the same-root dressing term grows as \(\omega_{ab}^{-3}\); triangles containing that root can grow as \(\omega_{ab}^{-1}\) when the other gaps stay bounded away from zero. The Gaussian itself spreads in the collapsing root direction. Thus these formulas cannot be extended through the wall by taking a bounded limit of the same rank-one projection.

At the wall those variables belong to a nonabelian internal block and must remain dynamical. The singular coefficients do not by themselves force an eigenfunction to vanish there: the closed component and projection derivatives can have compensating singular behavior in this changing decomposition. A uniform wall estimate would need the internal block Hamiltonian and its coupling to the remaining roots.

The completed result is the exact full-charge injectivity (1), (9)–(11) on the bare physical band, together with the quantitative dressing (12) and the limited feedback cancellation (13). The missing premise for a spectral conclusion is control of the fully dressed coupled solution and its global channel matching. Compulsory local leakage into fast excitations is not proof of nonzero on-shell radiation, and the higher-rank positive-point-spectrum assertion remains unresolved.
