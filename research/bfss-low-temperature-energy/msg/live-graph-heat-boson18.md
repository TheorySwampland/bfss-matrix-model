# Frozen graph boson heat bound

This note proves an occupation and heat comparison for the actual two-square fast bosonic potential of the retained graph reference. It answers the bosonic part of the [graph heat task](live-graph-heat-task18.md). The complete entry and problem were read; the frozen graph form and leakage transport are used as inputs, without re-auditing them.

The theorem keeps the signed slow-curvature term and the affine leakage source. It assumes the fast matrix Gram cap and retains a coefficient \(1-\varepsilon\) of the slow-output bosonic potential. No upper bound on fast gaps, total diagonal spread, or slow-edge gaps is needed for this capped theorem. The [spectral derivation](live-graph-heat-spectral18.md) and [curvature calculation](live-graph-heat-curvature18.md) independently check the decisive estimates.

## Actual frozen operator

Fix the graph and a Hermitian slow tuple \(B=D+A\), where \(D\) is diagonal, \(A\) is slow off diagonal, and

\[
\omega_{ij}=|d_i-d_j|\ge r>0\quad(ij\ {\rm fast}),\qquad
s_i^A=\sum_{I,j}|(A_I)_{ij}|^2\le\sigma^2.
\tag{1}
\]

Let \(\Delta\) be the maximum slow degree, \(\mu\) the maximum common-slow-neighbor count on a fast pair, and \(M\) the number of unordered fast roots. The real frozen normal space is

\[
\mathcal V_D
=\{Y:Y_I^*=Y_I,\ P_{\rm f}Y=Y,\ d_{ij}\cdot y_{ij}=0\},
\qquad n=\dim_{\mathbb R}\mathcal V_D=16M.
\tag{2}
\]

It uses the physical Hilbert–Schmidt metric. Each unordered fast root contributes eight complex, or sixteen real, transverse coordinates. The longitudinal variables and their physical Gauss reduction are outside this frozen theorem; no normal-space statement is identified with the original physical kinetic operator.

For \(I<J\), define Hermitian commutator arrays

\[
C_{BB,IJ}=-i[B_I,B_J],\qquad
C_{\rm s}=P_{\rm s}C_{BB},\qquad L=P_{\rm f}C_{BB},
\]
\[
(T_0Y)_{IJ}=-i([D_I,Y_J]+[Y_I,D_J]),\qquad
(T_AY)_{IJ}=P_{\rm f}\bigl(-i([A_I,Y_J]+[Y_I,A_J])\bigr),
\]
\[
T=T_0+T_A,\qquad
Q_{\rm s}(Y)=P_{\rm s}(-i[Y,Y]),\qquad
V_{\rm s}=\frac N2\|C_{\rm s}\|_\wedge^2.
\tag{3}
\]

All two-form norms sum over \(I<J\), and all matrix norms sum over ordered color entries. The operator under study is exactly

\[
\boxed{
\mathcal B_{D,A}
=\frac{p_Y^2}{2N}
+\frac N2\left(\|TY+L\|_\wedge^2
+\|C_{\rm s}+Q_{\rm s}(Y)\|_\wedge^2\right).
}
\tag{4}
\]

This is the retained graph reference's bosonic fast operator, including its constant slow potential. It is not asserted to equal the generic full \(V(B+Y)\) before the reviewed coherent graph reduction.

Let \(\mathcal O\) be any open subset of the normal Gram-cap region

\[
\{Y\in\mathcal V_D:\ \rho(Y)^2=\|\textstyle\sum_IY_I^2\|_{\rm op}<\tau^2\}.
\tag{5}
\]

Use the Dirichlet form closure of \(C_c^\infty(\mathcal O)\). All form inequalities below hold first on that core and then on the corresponding forms, also after tensoring arbitrary finite spectator spaces; no fermion is projected onto a vacuum. The displayed heat traces are bosonic traces. Including an uncoupled spectator factor multiplies them by its dimension.

## Curl trace

Let \(\Omega\) multiply the sixteen real components of root \(ij\) by \(\omega_{ij}\). Then

\[
T_0^*T_0=\Omega^2,\qquad U_0=T_0\Omega^{-1},\qquad U_0^*U_0=I.
\tag{6}
\]

The sparse mixed-commutator estimate gives

\[
\|T_A\|\le b:=2\sqrt\Delta\,\sigma,\qquad
T^*T\ge g^2I,\qquad g=r-b,
\tag{7}
\]

when \(g>0\). The more precise relative bound is
\(T^*T\ge(1-b/r)^2\Omega^2\).

The important zero-point estimate is stronger than a perturbation bound by the largest frequency:

\[
\boxed{\operatorname{Tr}_{\mathbb R}|T|
\ge\operatorname{Tr}_{\mathbb R}\Omega.}
\tag{8}
\]

Indeed, \(U_0\) is diagonal in unordered color roots. Since \(A\) has zero diagonal, the \(ij\) output of \(T_A\) uses only \(Y_{ik}\) and \(Y_{kj}\) with \(k\ne i,j\); it has no \(ij\)-root input block, including no conjugate block. The rootwise transverse restriction preserves this property. Hence
\(\operatorname{Tr}_{\mathbb R}(U_0^*T_A)=0\).
The trace-norm support inequality gives
\[
\operatorname{Tr}_{\mathbb R}|T|
\ge\operatorname{Tr}_{\mathbb R}(U_0^*T)
=\operatorname{Tr}_{\mathbb R}\Omega.
\]
This is finite-dimensional real Hilbert-space algebra and needs no upper-gap hypothesis.

## Signed curvature and affine source

Fix \(0<\varepsilon<1\) and set

\[
k^2=2(\varepsilon^{-1}-1)\tau^2,\qquad
K=T^*T-k^2I,\qquad
\nu_*=\sqrt{g^2-k^2}.
\tag{9}
\]

Assume \(g>0\) and \(k^2<g^2\). Then \(K\ge\nu_*^2I\).
The actual matrix Gram cap gives
\[
\|Q_{\rm s}(Y)\|_\wedge^2
\le\|[Y,Y]\|_\wedge^2
\le2\operatorname{Tr}\left(\sum_IY_I^2\right)^2
\le2\tau^2\|Y\|_{\rm phys}^2.
\]
Consequently Young's inequality controls the whole signed curvature square:

\[
\boxed{
\|C_{\rm s}+Q_{\rm s}(Y)\|_\wedge^2
\ge(1-\varepsilon)\|C_{\rm s}\|_\wedge^2
-k^2\|Y\|_{\rm phys}^2.
}
\tag{10}
\]

Thus neither its quadratic cross term nor its quartic term is silently dropped. Their combined lower bound is (10).

Let \(q=T^*L\in\mathcal V_D\) and \(c=K^{-1}q\). The exact affine completion is

\[
\|TY+L\|_\wedge^2-k^2\|Y\|_{\rm phys}^2
=\langle Y+c,K(Y+c)\rangle
+\|L\|_\wedge^2-\langle q,K^{-1}q\rangle.
\tag{11}
\]

The singular-value decomposition of \(T\) gives
\[
T(T^*T-k^2I)^{-1}T^*
\le\frac{g^2}{g^2-k^2}I
\]
on the output space; on the orthogonal complement of its range the left side is zero. Therefore the affine scalar satisfies

\[
\boxed{
\frac N2\left(\|L\|_\wedge^2-\langle q,K^{-1}q\rangle\right)
\ge-E_{\rm aff},\qquad
E_{\rm aff}:=\frac{k^2}{g^2-k^2}\frac N2\|L\|_\wedge^2
\le\frac{N^2\mu\sigma^4 k^2}{2\nu_*^2}.
}
\tag{12}
\]

The original positive \(\|L\|^2\) is retained in (11). Estimating only the negative completion term would incorrectly leave a nondecaying leakage cost. The perpendicular component of \(L\) contributes a nonnegative residual before the lower bound (12).

## Occupation comparison

Let \(\nu_1,\ldots,\nu_n\) be the eigenvalues of \(\sqrt K\), and define on the complete normal space

\[
H_{K,c}=\frac{p_Y^2}{2N}
+\frac N2\langle Y+c,K(Y+c)\rangle,\qquad
E_K=\frac12\operatorname{Tr}_{\mathbb R}\sqrt K,\qquad
\mathcal N_{K,c}=H_{K,c}-E_K.
\tag{13}
\]

After an orthogonal change of normal coordinates and a constant translation, this is an ordinary oscillator with
\(\mathcal N_{K,c}=\sum_{j=1}^n\nu_j a_j^\dagger a_j\ge0\)
and \(\nu_j\ge\nu_*\). This diagonalization is only at fixed \(D,A\). No slow-coordinate derivative connection is removed by introducing the notation.

For every singular value \(s_j(T)\ge g\),
\[
s_j(T)-\sqrt{s_j(T)^2-k^2}
=\frac{k^2}{s_j(T)+\sqrt{s_j(T)^2-k^2}}
\le\frac{k^2}{g+\nu_*}.
\]
Combining this with (8) proves

\[
\boxed{
E_K\ge E_D-E_{\rm freq},\qquad
E_D:=\frac12\operatorname{Tr}_{\mathbb R}\Omega
=8\sum_{ij\ {\rm fast,\ unordered}}\omega_{ij},\qquad
E_{\rm freq}:=\frac{n k^2}{2(g+\nu_*)}.
}
\tag{14}
\]

The result is the actual all-state bosonic comparison

\[
\boxed{
\mathcal B_{D,A}
\ge(1-\varepsilon)V_{\rm s}+E_D+\mathcal N_{K,c}
-E_{\rm freq}-E_{\rm aff}.
}
\tag{15}
\]

On \(\mathcal O\), the oscillator form in (15) is its Dirichlet restriction, evaluated by zero extension to the whole normal space. The center \(c\) need not lie in the cap, and the cap need not be invariant under this auxiliary translation. No such invariance is used in the inequality.

## Actual fast heat bound

The finite-dimensional Gram-cap region is bounded. Its Dirichlet operator has compact resolvent, and zero extension identifies its core with a subspace of the full-space oscillator form domain. Applying the min–max principle to (10)–(13), and then the exact full oscillator trace, gives for every \(\beta>0\)

\[
\boxed{
\operatorname{Tr}_{L^2(\mathcal O)}
\exp\!\left[-\beta\bigl(\mathcal B_{D,A}
-(1-\varepsilon)V_{\rm s}-E_D\bigr)\right]
\le e^{\beta(E_{\rm freq}+E_{\rm aff})}
\prod_{j=1}^n\frac1{1-e^{-\beta\nu_j}}
\le
\frac{e^{\beta(E_{\rm freq}+E_{\rm aff})}}
{(1-e^{-\beta\nu_*})^n}.
}
\tag{16}
\]

This is a heat bound for the actual capped two-square bosonic operator (4), rather than merely an unrelated oscillator estimate. It uses an eigenvalue comparison, not operator monotonicity of the exponential. Arbitrary Dirichlet subdomains of the cap are permitted.

For a concrete uniform regime let

\[
\tau^2=\frac{L_0^2}{r},\qquad
\varepsilon=r^{-1/2},\qquad
r>1,\qquad
r\ge4\sqrt\Delta\,\sigma,\qquad
r^{5/2}\ge16L_0^2.
\tag{17}
\]

Then \(g\ge r/2\), \(k^2\le2L_0^2/\sqrt r\le g^2/2\), and \(\nu_*\ge r/(2\sqrt2)\). Since \(n\le8N(N-1)\), the explicit errors obey

\[
\boxed{
\frac{E_{\rm freq}+E_{\rm aff}}{N^2}
\le\frac{16L_0^2}{r^{3/2}}
+\frac{8\mu\sigma^4L_0^2}{r^{5/2}}.
}
\tag{18}
\]

At fixed graph data and amplitudes, both the normalized scalar cost and the heat occupation factor's logarithm per \(N^2\) tend to zero as \(r\to\infty\), for fixed \(\beta>0\). The retained slow bosonic coefficient tends to one. These are uniform frozen-fiber consequences; no full physical thermal limit is inferred.

## Weighted kinetic penalty

The actual comparator also absorbs the inverse-frequency kinetic penalty left by the completed supercharge translation. Define

\[
G=\sqrt K,\qquad \gamma=1+\frac br,\qquad
T_{\Omega^{-1}}=\frac1{2N}\langle p_Y,\Omega^{-1}p_Y\rangle,\qquad
\mathbf n_{K,c}=\sum_{j=1}^n a_j^\dagger a_j.
\]

The triangle inequality gives \(T^*T\le\gamma^2\Omega^2\). Since \(K\le T^*T\), operator monotonicity of the square root followed by order reversal under inversion yields

\[
\boxed{
G\le\gamma\Omega,\qquad
\Omega^{-1}\le\gamma G^{-1},\qquad
T_{\Omega^{-1}}
\le\gamma\,\frac1{2N}\langle p_Y,G^{-1}p_Y\rangle
\le\gamma\left(\mathbf n_{K,c}+\frac n2\right).
}
\tag{19}
\]

The last inequality follows coordinate by coordinate from the actual centered \(K\) oscillator: in its diagonal basis,
\(p_j^2/(2N\nu_j)\le a_j^\dagger a_j+1/2\).
The center changes position but not momentum. Equation (19) does not require \(\Omega\) and \(G\) to commute or any upper bound on their frequencies.

For \(\lambda\ge0\) such that \(\lambda\gamma<\nu_*\), equations (15) and (19) prove

\[
\boxed{
\mathcal B_{D,A}-\lambda T_{\Omega^{-1}}
\ge(1-\varepsilon)V_{\rm s}+E_D
+\sum_{j=1}^n(\nu_j-\lambda\gamma)a_j^\dagger a_j
-E_{\rm freq}-E_{\rm aff}-\frac{\lambda\gamma n}{2}.
}
\tag{20}
\]

The same oscillators occur in both the bosonic lower bound and the kinetic estimate. This supplies a concrete occupation comparison for the surviving penalty. Since \(\lambda\gamma<\nu_*\le r-b\), it implies \(\lambda<r\); the left side retains a strictly positive elliptic kinetic form on the capped normal domain. Its Dirichlet closure and min–max comparison are therefore valid. The resulting actual heat bound is

\[
\boxed{
\begin{aligned}
&\operatorname{Tr}_{L^2(\mathcal O)}
\exp\!\left[-\beta\bigl(\mathcal B_{D,A}
-\lambda T_{\Omega^{-1}}-(1-\varepsilon)V_{\rm s}-E_D\bigr)\right]\\
&\qquad\le
e^{\beta(E_{\rm freq}+E_{\rm aff}+\lambda\gamma n/2)}
\prod_{j=1}^n\frac1{1-e^{-\beta(\nu_j-\lambda\gamma)}}
\le
\frac{e^{\beta(E_{\rm freq}+E_{\rm aff}+\lambda\gamma n/2)}}
{(1-e^{-\beta(\nu_*-\lambda\gamma)})^n}.
\end{aligned}
}
\tag{21}
\]

For the translation allowance
\[
c_\omega^2=4\mu\left(\frac{\sigma^2}{r}+\frac{\sigma^4}{r^3}\right),
\qquad
\lambda=\frac{c_\omega^2}{1-\theta_1},\qquad
\theta_1=1-r^{-1/2},
\]
one has

\[
\boxed{
\lambda=4\mu\left(\frac{\sigma^2}{\sqrt r}
+\frac{\sigma^4}{r^{5/2}}\right),\qquad
\frac{\lambda\gamma n}{2N^2}\le4\lambda\gamma.
}
\tag{22}
\]

At fixed \(\Delta,\mu,\sigma,L_0\), the positivity condition in (20) holds for all sufficiently large \(r\), and the additional scalar cost per \(N^2\) is \(O(r^{-1/2})\). This is an absorption into the actual normal-fiber bosonic comparator. It does not control the longitudinal connection components of the unreduced physical operator.

## Remaining coupling

The coefficient loss in (15) applies to \(V_{\rm s}\) alone. It does not by itself justify reducing a signed complete slow Hamiltonian. The full slow kinetic term, all slow and fast fermions, the paired half-Yukawa term, and the translation's chain-rule fermionic term must be handled in the complete comparison. They can be added unchanged to the form inequality, but their heat trace is not bounded by (16) without further estimates.

The fixed-\(B\) bosonic translation \(Z=Y+Y_0(B)\) from the frozen source merely rewrites (4) and the cap unitarily on this normal fiber, because \(Y_0(B)\) is transverse. Thus (15)–(16) also hold in that translated fiber with the actual transported domain. Allowing \(B\) or the transverse frame to vary again restores their derivative connections; no estimate of those connections is supplied by this fiberwise diagonalization.

The optional condition on slow-edge diagonal gaps is unnecessary for (15)–(22). The independently checked [direct signed-curvature theorem](live-graph-heat-curvature18.md#affine-source-and-heat-bound), equation (21), retains coefficient one on \(V_{\rm s}\), removes the fast cap assumption, and has normalized scalar cost \(O(r^{-1})\) under the additional bound \(|d_i-d_j|\le ar\) on slow edges. It uses a zero weighted trace of the signed curvature and an explicit second-order resolvent estimate, without an upper fast-gap bound. The capped theorem above and its actual weighted-kinetic absorption are complete independently of that refinement.
