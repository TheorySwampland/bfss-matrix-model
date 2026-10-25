# SU(2) exact exterior stable singlet

Date: 2026-10-25. Batch: 106. The [entry](../ENTRY.md) and current next step 2 were read fully. Nonzero exact exponentially decreasing common-charge singlets exist on a sufficiently large whole physical SU(2) exterior. Their scalar algebraic tail vanishes. The construction leaves their inner boundary trace free and does not extend them through the compact core.

The proof combines the new [scalar inverse from infinity](su2-exponential-zero-channel.md), actual [global complementary realization](su2-zero-resolvent.md), full-tower [charge coupling estimate](su2-schur-resolvent-map.md), [principal-axis geometry](su2-principal-axis-geometry.md), and accepted [physical stable singlet](su2-physical-stable-tail-transport.md). It does not compute another formal transport coefficient. The new deductions await independent review.

## Exact exterior statement

Choose the invariant proper radius \(r_{\rm ext}\asymp\langle B\rangle\) equal to the principal radius \(r\) on a conic neighborhood of the whole compact fast-section support. It can be chosen homogeneous outside a fixed compact set, with bounded gradient, and equal to \(r\) on a slightly larger separated cone. Set

\[
\Omega_R=\{r_{\rm ext}>R\},\qquad
a_*=\frac23\sqrt{4\sqrt2}.
\tag{ES1}
\]

For every \(0<a'<a_*\), there is a sufficiently large \(R\) and a nonzero physical field \(\Psi_R\) such that

\[
\boxed{
\begin{gathered}
Q_\alpha\Psi_R=0\quad(\alpha=1,\ldots,16)
\quad\text{on the whole }\Omega_R,\\
\Psi_R\text{ is even and Spin(9)-invariant, with the physical gauge and Weyl rules},\\
e^{a'r_{\rm ext}^{3/2}}\Psi_R\in L^2(\Omega_R).
\end{gathered}
}
\tag{ES2}
\]

The equations hold distributionally and in the maximal exterior charge domains. Any fixed smooth inner cutoff makes the field an actual global charge-domain vector, with its compact collar source retained. There is no artificial conic side wall: the complementary field includes the entire region outside the scalar tube.

No boundary condition is imposed on the final \(\Psi_R\) at \(r_{\rm ext}=R\). In particular it is not a minimal-domain zero mode. Its inner trace generally differs from the boundary data used in the intermediate Hamiltonian construction. Nor is the precise critical asymptotic
\(r^{-1/4}e^{-a_*r^{3/2}}\Omega\) at infinity asserted by (ES2).

## Full complementary exponential inverse

Let \(P=JJ^*\), \(Q=1-P\), and let \(L_Q\) be the actual minimal complementary Hamiltonian on \(\Omega_R\). Its form is the complete physical charge form \(q_H[g]\), \(Qg=g\), with zero inner trace. First sharpen the coefficient in its accepted linear gap:

\[
q_H[g]\ge(2\sqrt2-\varepsilon)\|r_{\rm ext}^{1/2}g\|^2
\quad\text{for }R\ge R_\varepsilon.
\tag{ES3}
\]

Here is a full-tower argument. In the separated principal cone the exact normal oscillator is
\(H_{\mathrm f}=\sqrt2\,rN\), with all neutral occupations retained. Its first nonzero occupation is \(N=2\). Orthogonality to the actual compact section implies that the uncut-vacuum component is \(O(e^{-cr^3})\) in fiber norm. For a fixed small \(\delta>0\), the transverse Yukawa term has the pointwise bound
\[
B_\perp\ge-\delta r^2|Z|^2-C_\delta r^{-2}.
\]
The resulting oscillator form is bounded below by
\(\sqrt2\,r[(1-\delta)N_{\mathrm b}+N_{\mathrm f}-8\delta]\).
Thus its restriction to the complement has coefficient at least
\(\sqrt2(2-10\delta)\), up to the exponentially small vacuum leakage.

The exact angular and gauge kinetic squares are nonnegative; the half-density potential and conic IMS cost are \(O(r^{-2})\). Outside the smaller principal cone the quartic potential is at least \(c\langle B\rangle^4\), which absorbs the linear Yukawa term. Use a conic partition equal to one on the entire section support, so both pieces preserve \(Q\). Choosing \(\delta\) and then \(R\) proves (ES3). The same proof retains quartic coercivity off the cone. No oscillator occupation is truncated in this estimate.

Fix \(0<a<a_*\) and put \(S_a=a r_{\rm ext}^{3/2}\). On the inner cone,
\(\tfrac12|\nabla S_a|^2=(9a^2/8)r\), strictly below \(2\sqrt2\,r\). Off that cone its growth is only \(O(r_{\rm ext})\), absorbed by the retained quartic coercivity. Consequently, after enlarging \(R\),

\[
\frac12\||\nabla S_a|g\|^2\le\vartheta_a q_H[g],
\qquad \vartheta_a<1,
\tag{ES4}
\]

on the same complete minimal complementary domain. In the conjugated physical form,

\[
\operatorname{Re}q_H[e^{S_a}v,e^{-S_a}v]
=q_H[v]-\frac12\||\nabla S_a|v\|^2
\ge(1-\vartheta_a)q_H[v].
\tag{ES5}
\]

Weights commute with \(P\), so this is still a form on the full complement. Bounded logarithmic truncations of the phase justify the calculation, preserve the minimal domain, and have the same bound. Lax–Milgram and their limit give the actual weighted inverse

\[
R_Q=L_Q^{-1}:\mathcal E_a^*\longrightarrow\mathcal E_a,
\qquad \|R_Q\|\le C_a.
\tag{ES6}
\]

Here \(\mathcal E_a\) is the minimal complementary graph with norm
\(\|e^{S_a}g\|_{\mathcal E}\), and \(\mathcal E_a^*\) is the dual of the corresponding negative-phase graph. The constants are uniform for sufficiently large \(R\), at fixed \(a<a_*\). The inverse agrees with the already defined \(R_Q\) on common sources by uniqueness. At \(a=a_*\), (ES5) loses the first excited gap; no critical-phase inverse is being inferred.

For fields with nonzero inner trace use the augmented norm consisting of the weighted charge graph and \(\|e^{S_a}r_{\rm ext}^{1/2}g\|\). On the minimal domain it is equivalent to \(\mathcal E_a\). The extra mass term is necessary before imposing an inner trace: the minimal gap must not be assigned to arbitrary exterior stable fields.

## Scalar inverse and complete block contraction

Let \(X_a\) be the singlet slow space with unrestricted inner trace and norm

\[
\|f\|_{X_a}^2
=\|e^{S_a}\nabla f\|^2
+a^2\|e^{S_a}r^{1/2}f\|^2.
\tag{ES7}
\]

Let \(D_a\) be the dual of the negative-phase, zero-inner-trace test space. Equivalently its norm is the infimum over \(h=h_0+\operatorname{div}F\) of
\[
\left(a^{-2}\|e^{S_a}r^{-1/2}h_0\|^2+
\|e^{S_a}F\|^2\right)^{1/2}.
\]
The new scalar result gives one exact inverse with both algebraic amplitudes zero:

\[
T_\infty:D_a\longrightarrow X_a,\qquad
K T_\infty h=h,\qquad
\|T_\infty h\|_{X_a}\le C_a\|h\|_{D_a}.
\tag{ES8}
\]

Its output inner trace is selected by the forcing. It does not impose a scalar Dirichlet condition. This distinction is essential in the construction below.

Write the actual Hamiltonian blocks as

\[
J^*HJ=K+D,\qquad
\mathcal C=QHJ,\qquad
\mathcal C^\sharp=J^*HQ.
\tag{ES9}
\]

The superscript denotes the opposite block as an interior distribution; with nonzero boundary data it does not silently discard a boundary source. All weak source spaces test against zero-inner-trace functions.

The accepted full physical charge estimates imply the following exponential-weighted bounds:

\[
\begin{aligned}
\|\mathcal C f\|_{\mathcal E_a^*}
&\le C_aR^{-3/2}\|f\|_{X_a},\\
\|\mathcal C^\sharp g\|_{D_a}
&\le C_aR^{-3/2}\|g\|_{\mathcal E_a},\\
\|Df\|_{D_a}
&\le C_aR^{-3}\|f\|_{X_a}.
\end{aligned}
\tag{ES10}
\]

For nonzero-trace \(g\), use its augmented graph in the second line. The charge-row estimate is local in the slow radius, with fast derivatives transferred to the known section; its mass remainder is included in the augmented norm, so it does not require a radial boundary condition. These are full-tower estimates. To verify the new weight placement, use the accepted raw seminorm
\(\eta(f)=\|r^{-3/2}\nabla f\|+\|r^{-1}f\|\), the charge-row estimate
\(\|r^{3/2}Ug\|\le C\|g\|_{\mathcal E}\), and the exact charge product rule.
The weighted seminorm is at most \(C_aR^{-3/2}\|f\|_{X_a}\).
Every phase derivative has size \(O_a(r^{1/2})\), and enters the same seminorm as \(r^{-1}f\).

More explicitly, \([Q_\alpha,S_a]\) preserves \(P\): on its entire support the radius is \(r\), and its Clifford symbol is \(S_a'(r)(\Gamma\cdot e\,\xi)_\alpha\), acting only on the slow Clifford factor. Thus the off-diagonal charge blocks commute with the radial weight. The two Hamiltonian coupling terms are the small charge row paired with the slow charge, and the complementary charge paired with the small charge column. Their phase commutators cost at most the complementary graph norm by (ES3)–(ES4). The diagonal remainder has the accepted two-sided bound \(\eta(h)\eta(f)\), including its differentiated coefficient; inserting the opposite phases in its two arguments gives the last line of (ES10). This argument uses actual charge maps on arbitrary complementary fields, not finite-Gaussian estimates.

Prescribe any smooth physical singlet complementary boundary datum \(b\). Choose a smooth complementary extension \(g_b\) supported in a compact proper collar, and set

\[
g_0=g_b-R_QL_Qg_b.
\tag{ES11}
\]

The source \(L_Qg_b\) is the interior weak source, tested on the minimal complement. Then \(L_Qg_0=0\), \(g_0|_{\partial\Omega_R}=b\), and \(g_0\) belongs to the augmented exponential graph. The extension and its correction retain the full physical complement.

Seek \(u=Jf+g\) by

\[
\begin{aligned}
f&=-T_\infty\mathcal C^\sharp g_0
-T_\infty\bigl(D-\mathcal C^\sharp R_Q\mathcal C\bigr)f,\\
g&=g_0-R_Q\mathcal C f.
\end{aligned}
\tag{ES12}
\]

By (ES6), (ES8), and (ES10), the operator multiplying \(f\) on the right has norm \(O_a(R^{-3})\). It is a contraction for one sufficiently large fixed exterior. Consequently (ES12) constructs an exact solution

\[
\boxed{
Hu=0\text{ on the whole }\Omega_R,\qquad
u\in e^{-S_a}L^2,\qquad
Q u|_{\partial\Omega_R}=b.
}
\tag{ES13}
\]

The symbol \(Q\) in the boundary condition is the complementary projection, not a supercharge. The scalar trace is the one supplied by \(T_\infty\). Its algebraic \(r^2\) and \(r^{-9}\) coefficients are both zero. Neither a fixed scalar boundary trace nor a conic side-wall condition has been added. The exact block equations identify (ES13) against every compact physical test, and local ellipticity gives a smooth interior solution.

The estimates also give
\[
\|f\|_{X_a}\le C_aR^{-3/2}\|g_0\|_{\mathcal E_a^{\rm aug}},
\qquad
\|g-g_0\|_{\mathcal E_a}\le C_aR^{-3}\|g_0\|_{\mathcal E_a^{\rm aug}}.
\tag{ES14}
\]

This is already a convergent exact Hamiltonian construction. Hamiltonian harmonicity alone is not being identified with the sixteen charge equations.

## A nonzero collar limit

Use the accepted physical \(N=2\) common-charge vacuum \(\Omega_{\rm vac}\), and define its CAR top state

\[
\Omega_{\rm top}=d_1^*\cdots d_{16}^*\Omega_{\rm vac}.
\tag{ES15}
\]

It is nonzero, even and Spin(8)-invariant. Both the stabilizer and the combined normalizer act on the sixteen creators with determinant one. Since the vacuum has the physical positive Weyl sign, the top state has that sign as well and gives a physical Spin(9)-singlet section.

For each large \(R\), prescribe \(b_R\) as this \(N=2\) top state on \(r=R\), with the actual half-density, fast dilation and invariant conic cutoff, followed by the exact boundary complement projection. The last projection changes its frozen value by an exponentially small Gaussian tail. Choose \(g_{b_R}\) in (ES11) on the natural collar scale \(r-R=O(R^{-1/2})\).

Use the rescaled coordinates

\[
x=\sqrt R(r-R),\qquad t=\sqrt R\,Z,
\tag{ES16}
\]

with the physical half-density and fast normalization removed. The boundary amplitude is normalized to \(\Omega_{\rm top}\); no radial normalization is needed to compare local cylinder fields. After dividing energies by \(R\), the actual complementary form tends on compact \((x,t)\) sets to

\[
Q_0\left(-\tfrac12\partial_x^2+H_{\mathrm f}^0\right)Q_0,
\tag{ES17}
\]

where \(Q_0\) removes only the frozen fast vacuum. All fast occupations remain in this limit.

Here are the uniform bounds needed to justify the passage. The phase difference satisfies
\(S_a(r)-S_a(R)\ge(3a/2)x\). The chosen collar extensions have uniformly bounded rescaled augmented graph norms. Equations (ES5)–(ES6) give the same bound for their minimal corrections. For those zero-trace corrections, the physical form plus its controlled linear Yukawa loss controls the ordinary kinetic and quadratic normal terms. Adding the explicit collar extension therefore gives uniform local \(H^1\) bounds in \(x,t\) and a uniform normal oscillator moment. Spin(9) invariance controls the angular dependence on a fixed body-frame chart. The conic cutoff recedes to \(|t|\asymp R^{3/2}\), and the off-cone quartic estimate remains part of the global bound.

These bounds give local compactness. The exact coefficients converge smoothly on compact rescaled collars; the boundary trace converges to \(\Omega_{\rm top}\). Every limit is in the weighted cylinder graph with weight \(e^{(3a/2)x}\) and solves (ES17) with that trace. Since \(3a/2<\kappa_0=\sqrt{4\sqrt2}\), the unique such complementary cylinder solution is
\(e^{-\kappa_0x}\Omega_{\rm top}\).
The uniqueness follows by the ordinary positive oscillator resolution; a zero-trace weighted solution is zero in every occupation.

Finally (ES14) makes the scalar component \(O(R^{-3/2})\) and the additional complementary correction \(O(R^{-3})\) in these normalized collar graph norms. Thus the exact Hamiltonian solutions constructed in (ES12) satisfy

\[
u_R^{\rm sc}\longrightarrow
e^{-\kappa_0x}\Omega_{\rm top}
\quad\text{in }L^2_{\rm loc}
\text{ on interior rescaled collars}.
\tag{ES18}
\]

This convergence is a consequence of the full weighted inverse and compactness, not a truncation of the actual solution to a finite oscillator band.

## Exact common-charge extraction

Define the ordered product on these smooth physical Hamiltonian-harmonic fields:

\[
\mathcal P_Q=Q_1Q_2\cdots Q_{16},\qquad
\Psi_R=\mathcal P_Q u_R.
\tag{ES19}
\]

On the actual physical space,
\(\{Q_\alpha,Q_\beta\}=2\delta_{\alpha\beta}H\).
For any \(\beta\), move \(Q_\beta\) through the other factors until its square is \(H\), and commute \(H\) through the remaining factors. Since \(Hu_R=0\),

\[
Q_\beta\Psi_R=0\quad(\beta=1,\ldots,16).
\tag{ES20}
\]

All products are initially local differential products. Their global exterior domains follow from a strict exponential margin. For \(0<a'<a\), local elliptic estimates for the scalar principal part of \(H\), on a bounded-overlap unit-ball cover, give every fixed derivative of \(u_R\) in \(e^{-a'r_{\rm ext}^{3/2}}L^2\). The matrix coefficients cost only polynomial powers, and variation of the phase across a unit ball is \(O(\langle B\rangle^{1/2})\), absorbed by the strict margin. Thus all sixteen products, and the next charge derivative, have the required exterior \(L^2\) placement. Inner scalar cutoffs place them in the actual global physical charge domains with explicit compact commutator sources.

The product is even and gauge covariant. On \(H\)-harmonic fields the charges anticommute and square to zero, so their top product transforms by the determinant of the sixteen-dimensional real Spin(9) spinor representation, which is one. Hence \(\Psi_R\) remains a Spin(9) singlet. The actual Weyl identification is preserved as part of gauge covariance.

It remains to show that the product is not zero. On compact rescaled collars,
\[
R^{-1/2}Q_\alpha^{\rm sc}
\longrightarrow
\mathcal Q_\alpha^0=\mathsf E_\alpha^0-ia_\alpha\partial_x
\]
with smooth convergence of the differential coefficients. Move the sixteen derivatives onto compact smooth test functions in (ES18). This proves distributional convergence of the scaled product without needing \(C^{16}\) convergence of \(u_R^{\rm sc}\):

\[
\begin{aligned}
R^{-8}\Psi_R^{\rm sc}
&\longrightarrow
\mathcal Q_1^0\cdots\mathcal Q_{16}^0
\left(e^{-\kappa_0x}\Omega_{\rm top}\right)\\
&=(\sqrt2\kappa_0)^{16}
e^{-\kappa_0x}\Omega_{\rm vac}\ne0.
\end{aligned}
\tag{ES21}
\]

The ordering sign is \((-1)^{120}=1\). A compact test with nonzero pairing with the last expression proves \(\Psi_R\ne0\) for all sufficiently large \(R\).

Choose \(a\) between the desired \(a'\) and \(a_*\). Equations (ES19)–(ES21) prove (ES2). The product need not preserve either component of the intermediate inner trace in (ES13); no such boundary condition is part of (ES2).

## Consequence for exterior uniqueness

Every field in (ES2) has zero scalar algebraic amplitude and every polynomial spatial moment. Weighted local elliptic regularity also gives rapid decrease of every derivative on any smaller exterior. Thus the actual physical common-charge system has a nontrivial rapidly decreasing exterior solution, despite the singlet and Weyl constraints.

This rules out the sufficient fixed-onset estimate proposed in the [charge obstruction note](su2-ground-tail-charge-obstruction.md) with constants growing at most exponentially in its polynomial weight. More precisely, suppose for one fixed \(R_0\) and an unbounded sequence \(\tau_k\) an estimate

\[
\|\rho^{\tau_k-1}v\|
\le C_k
\left(\frac1{16}\sum_\alpha\|\rho^{\tau_k}Q_\alpha v\|^2\right)^{1/2}
\tag{ES22}
\]

held for all compact physical even singlet core fields supported in \(\{\rho>R_0\}\). Choose an exact solution (ES2) on a sufficiently large exterior, and a fixed inner cutoff \(\chi\) whose derivative collar ends at radius \(R_2\). Outer-cutoff removal is valid at every fixed weight. For every \(R_3>R_2\), it would give
\[
\|\mathbf1_{\{\rho>R_3\}}\Psi_R\|
\le C_\chi R_3 C_k(R_2/R_3)^{\tau_k}.
\]
The left side is positive: otherwise elliptic unique continuation from an open exterior set would contradict (ES21). Therefore

\[
\boxed{
\liminf_{k\to\infty}\frac{\log C_k}{\tau_k}
\ge\log(R_3/R_2)\text{ for every }R_3>R_2,
\quad\text{hence }\frac{\log C_k}{\tau_k}\longrightarrow\infty.
}
\tag{ES23}
\]

The obstruction now uses an exact whole-exterior physical singlet, rather than a frozen cylinder. It does not exclude a different estimate that includes compact-core Cauchy data or a condition on the inner boundary trace.

## Remaining core condition

The exact exterior fields have unrestricted nonzero inner trace. They are not global ground vectors, and the minimal exterior zero inverse is not contradicted. The compact-core extension must match those traces and their conormal data in the actual physical domain.

In particular, the global tail map \(\mathsf A\) and the compact incidence \(GT\) remain undetermined. The new result shows that rapid-decrease uniqueness cannot be established from the unrestricted actual exterior charge equation alone. Core matching, rather than another formal tail coefficient or a symmetry-only exclusion, is necessary for that route.

All constructions retain the full fast tower and tensor with the identity on a finite external center Clifford spectator.
