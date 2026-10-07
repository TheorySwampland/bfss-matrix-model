# Unitary word normal derivative

The symmetric word frame has a normal derivative cost linear in word length. Removing the best mean gauge rotation from each letter produces centered innovations. Their contributions at different word positions have zero cross terms after averaging. A single Choi mixing estimate for each half of a word then gives an operator bound on the frame derivative, including for entangled fermion-valued inputs.

Together with a sharper Casimir estimate for the Berry connection, the resulting tensor-frame derivative bound is
\(Q_{\lambda,s}\le C[sN\log P/g+C_\lambda/g+1]\), with an explicit parameter \(P\) below. The primary result is the complete preasymptotic bound (17). This remains a frame and Dirichlet heat comparison on the stated operator-norm cap and strong-inertia region. The construction does not remove that cap or the small-inertia complement, and it does not reduce the number of word coefficients.

The complete [entry](../ENTRY.md) and [problem](../input/problem.md) govern this continuation. The proof reuses the finalized [adjoint frame](unitary-word-adjoint-heat23.md) and [higher-representation frame](unitary-word-charge-heat24.md), with their [adjoint review](unitary-word-adjoint-heat-review23.md) and [charge review](unitary-word-charge-heat-review24.md). The root proposed the innovation projection, half-word mixing mechanism, and sharper Lie coefficient bound. Lacia derived the operator partial traces, complete constants, normal-frame identity, and parameter estimates below. The same existing collaborator independently checked the new projection, partial traces, word cancellation, and normal derivative constants before the subsequent complete-source review. No further review tree was opened.

## Domain and parameter

Let \(N\ge2\), \(d=N^2-1\), and \(\mathcal M_N=M_N(\mathbb C)\), with unnormalized Hilbert–Schmidt inner product. Fix \(R,g>0\) and use

\[
\Omega=\left\{X:\max_I\|X_I\|_{\rm op}<R,\quad
\mathcal I_X|_{\mathcal M_N^0}>gI\right\},
\qquad
\mathcal I_X=\sum_{I=1}^9\operatorname{ad}_{X_I}^2.
\tag{1}
\]

The inertia has no kinetic factor \(1/N\). An empty region makes all heat comparisons immediate. Otherwise \(g<36R^2\), since \(\mathcal I_X\le36R^2I\). Fix a degree \(s\ge1\), and let \(V_\lambda\) be one fixed isometric intertwining copy of an irreducible representation in \(\mathcal M_N^{\otimes s}\). The Casimir convention is
\(\sum_a d\rho_\lambda(it^a)^*d\rho_\lambda(it^a)=C_\lambda I\), so \(C_{\rm adj}=2N\).

Choose

\[
\begin{gathered}
P=100(2+N+s+R+R^{-1}+g+g^{-1}),\\
\delta=\frac{\sin^2(1)g}{36R^2},\qquad r=1-\delta,\qquad
M=\left\lceil20\delta^{-1}\log P\right\rceil,\qquad
L=2M,\qquad K=19^L.
\end{gathered}
\tag{2}
\]

All these parameters remain fixed under coordinate differentiation. We have \(P\ge900\), \(0<\delta<1\), \(r^M\le P^{-20}\), \(r^{L-1}\le(4N^4)^{-1}\), and \(N^2r^L\le1/2\). Thus this even word length satisfies the thresholds in both preceding frame proofs.

Use the nineteen letters \(0,(I,+),(I,-)\), with matrices \(I,U_I,U_I^*\), probabilities \(1/2,1/36,1/36\), and \(U_I=e^{iX_I/R}\). The letter channel, scalar projection, and traceless contraction are

\[
\Phi=\frac12\operatorname{Id}
+\frac1{36}\sum_I
(\operatorname{Ad}_{U_I}+\operatorname{Ad}_{U_I^*}),
\qquad
P_0(A)=\frac{\operatorname{Tr}A}{N}I,
\qquad
\|\Phi-P_0\|_{2\to2}\le r.
\tag{3}
\]

For words of length \(h\), let \(S_h=\mathbb E|U_w\rangle\!\rangle\langle\!\langle U_w|\). The original Choi estimate is \(\|S_h-I/N\|\le Nr^h\). At length \(L\), write \(Be_w=\sqrt{p_w}U_w\), \(S=BB^*=S_L\), and \(W=B^*S^{-1/2}\). The frame satisfies \(W^*W=I\), \(I/(2N)\le S\le3I/(2N)\), and \(\operatorname{Ran}W=\operatorname{Ran}B^*\). No vectorization is normalized by \(N^{-1/2}\).

## Innovation projection

At a fixed \(X\), let a coordinate tangent be \(H=(H_1,\ldots,H_9)\) with real traceless Hermitian components and squared norm \(\sum_I\|H_I\|_{\rm HS}^2\). For each letter define
\(k_u(H)=(d_Hu)u^*\), which is traceless anti-Hermitian. On the real Hilbert space of traceless anti-Hermitian matrices, define the weighted letter map

\[
\mathcal B(C)_u=C-\operatorname{Ad}_u C,
\qquad
\mu(H)=\mathbb E_u k_u(H),
\qquad
\nu(H)=\mathbb E_u\operatorname{Ad}_{u^*}k_u(H)=-\mu(H).
\tag{4}
\]

The letter-space inner product includes the probabilities \(p_u\). The identity for \(\nu\) follows from inverse pairing. The adjoint map is
\(\mathcal B^*y=\mathbb E_u(y_u-\operatorname{Ad}_{u^*}y_u)\). Therefore

\[
\mathcal B^*\mathcal B=2(I-\Phi),
\qquad
\mathcal B^*k=2\mu,
\qquad
C_\infty=(I-\Phi)^{-1}\mu,
\qquad
\ell=k-\mathcal B(C_\infty).
\tag{5}
\]

The inverse is only on the traceless space, where the gap is at least \(\delta\). Thus \(\mathcal B(C_\infty)\) is the orthogonal projection of \(k\) onto the range of \(\mathcal B\), and \(\ell\) is its orthogonal complement. For each coordinate \(\alpha=(I,a)\), put
\(D_{u,\alpha}=\ell_u(\partial_\alpha)u=\partial_\alpha u-[C_{\infty,\alpha},u]\). The two means vanish separately:

\[
\mathbb E_u D_{u,\alpha}u^*=0,
\qquad
\mathbb E_u u^*D_{u,\alpha}=0.
\tag{6}
\]

Indeed \(\mathbb E\ell=\mu-(I-\Phi)C_\infty=0\), while
\(\mathbb E\operatorname{Ad}_{u^*}\ell=\nu+(I-\Phi)C_\infty=0\). Their adjoints give \(\mathbb E uD_{u,\alpha}^*=0\) and \(\mathbb E D_{u,\alpha}^*u=0\).

Duhamel's formula and the two letters for each spatial index give
\(\mathbb E\|k_u(H)\|_{\rm HS}^2\le(18R^2)^{-1}\sum_I\|H_I\|_{\rm HS}^2\). Orthogonal projection and right multiplication by \(u\) do not increase this norm. Thus the innovation map
\(\mathcal D:H\mapsto(\sqrt{p_u}D_u(H))_u\) satisfies

\[
\|\mathcal D\|\le\frac1{\sqrt{18}R},
\qquad
\mathcal D\mathcal D^*\le\frac1{18R^2}I_{\mathbb C^{19}\otimes\mathcal M_N}.
\tag{7}
\]

For the complex operator inequality, first express \(\ell\) in the real orthonormal anti-Hermitian basis \(it^a\). Its coefficients are real, so complexification preserves the norm of the tangent map. Right multiplication by each \(u\) is a complex Hilbert–Schmidt isometry. This gives exactly the complex map in (7); no dimension factor enters at complexification.

Taking the partial trace of (7) over the letter index and either matrix index yields

\[
\begin{aligned}
\sum_\alpha\mathbb E_u D_{u,\alpha}D_{u,\alpha}^*
&\le a I_N,
&
\sum_\alpha\mathbb E_u D_{u,\alpha}^*D_{u,\alpha}
&\le a I_N,
&
a&=\frac{19N}{18R^2},\\
\sum_\alpha\mathbb E_u\|D_{u,\alpha}\|_{\rm HS}^2
&\le\frac{d}{2R^2}.
\end{aligned}
\tag{8}
\]

One matrix partial trace may produce the transpose of the second displayed moment; transposition preserves its order bound by the identity. The coefficient \(19N\) is the dimension of the traced letter and matrix indices. The last line instead traces \(\mathcal D^*\mathcal D\) over its \(9d\)-dimensional tangent domain, giving \(9d/(18R^2)\). These are distinct operator and scalar estimates. The identity-letter innovation is zero, but no improvement from replacing nineteen by eighteen is needed.

## Centered word derivative

For a word of any length \(h\), define

\[
F_{w,\alpha}
=\sum_{j=1}^h u_1\cdots u_{j-1}D_{u_j,\alpha}u_{j+1}\cdots u_h
=\partial_\alpha U_w-[C_{\infty,\alpha},U_w].
\tag{9}
\]

The second identity is a telescoping sum. It is pointwise in \(X\) and \(\alpha\); it does not differentiate \(C_{\infty,\alpha}\). This field may depend on \(X\), but no derivative of it enters any identity below.

For two positions \(i<j\), the cross product of their terms in \(F_{w,\alpha}F_{w,\alpha}^*\) vanishes after averaging the \(j\)-th letter, using \(\mathbb E uD_{u,\alpha}^*=0\). The cross product in \(F_{w,\alpha}^*F_{w,\alpha}\) vanishes after averaging the \(i\)-th letter, using \(\mathbb E D_{u,\alpha}^*u=0\). This is true for each coordinate separately. The diagonal terms are unitarily transported copies of the moments in (8). Consequently

\[
\begin{aligned}
\sum_\alpha\mathbb E_w F_{w,\alpha}F_{w,\alpha}^*
&\le h a I_N,
&
\sum_\alpha\mathbb E_w F_{w,\alpha}^*F_{w,\alpha}
&\le h a I_N,\\
\sum_\alpha\mathbb E_w\|F_{w,\alpha}\|_{\rm op}^2
&\le\sum_\alpha\mathbb E_w\|F_{w,\alpha}\|_{\rm HS}^2
\le\frac{h^2d}{2R^2}.
\end{aligned}
\tag{10}
\]

The last inequality deliberately uses the simpler Cauchy–Schwarz bound over the \(h\) insertions, followed by the last line of (8). The sharper cancellation in the first line is used where its operator content matters. The bounds hold for a word sampled independently of any second word at the same fixed \(X\).

## Normal frame bound

For the length-\(L\) word family, let \(B_{F,\alpha}e_w=\sqrt{p_w}F_{w,\alpha}\). The derivative identity (9) gives
\(\partial_\alpha B^*=B_{F,\alpha}^*-B^*\operatorname{ad}_{C_{\infty,\alpha}}\). Therefore the normal derivative of the normalized frame obeys the exact identity

\[
\mathcal N_\alpha:=(I-WW^*)\partial_\alpha W
=(I-WW^*)B_{F,\alpha}^*S^{-1/2}.
\tag{11}
\]

The commutator term and the derivative of \(S^{-1/2}\) both lie in \(\operatorname{Ran}B^*\), which is killed by \(I-WW^*\). Thus no estimate of a derivative of \(C_\infty\), nor of the polar derivative, is needed for this normal component.

Split a length-\(2M\) word as \(UV\), where \(U,V\) are independent length-\(M\) words. Then \(F_{UV,\alpha}=F_{U,\alpha}V+UF_{V,\alpha}\). Conditional averaging over the untouched half and using the Choi bound gives

\[
\begin{aligned}
\left\|\sum_\alpha\mathbb E_{U,V}
|F_{U,\alpha}V\rangle\!\rangle
\langle\!\langle F_{U,\alpha}V|\right\|
&\le\frac{Ma}{N}
+\frac{Nr^MM^2d}{2R^2},\\
\left\|\sum_\alpha\mathbb E_{U,V}
|UF_{V,\alpha}\rangle\!\rangle
\langle\!\langle UF_{V,\alpha}|\right\|
&\le\frac{Ma}{N}
+\frac{Nr^MM^2d}{2R^2}.
\end{aligned}
\tag{12}
\]

For the first line, write the conditional covariance as
\(\sum_\alpha\mathbb E_U\mathsf L_{F_{U,\alpha}}S_M\mathsf L_{F_{U,\alpha}}^*\). Replacing \(S_M\) by \(I/N\) produces left multiplication by
\(N^{-1}\sum_\alpha\mathbb E_UF_{U,\alpha}F_{U,\alpha}^*\), bounded by \(Ma/N\) using (10). The remainder has norm at most \(Nr^M\sum_\alpha\mathbb E_U\|F_{U,\alpha}\|_{\rm op}^2\). The second line uses right multiplication and the other moment in (10); right multiplications compose in reverse order. Thus both lines are bounds on operators on all of \(\mathcal M_N\), not merely bounds on their traces.

The rank-one operator inequality \(|x+y\rangle\langle x+y|\le2|x\rangle\langle x|+2|y\rangle\langle y|\) bounds the full word covariance by four times either right-hand side in (12). Combining (11), \(\|S^{-1/2}\|^2\le2N\), \(a=19N/(18R^2)\), and \(L=2M\) proves

\[
\boxed{
\sum_\alpha\mathcal N_\alpha^*\mathcal N_\alpha
\le q_{\rm nor}I,
\qquad
q_{\rm nor}
=\frac{38}{9}\frac{NL}{R^2}
+\frac{N^2dL^2}{R^2}r^M.
}
\tag{13}
\]

Every step is a positive-operator or operator-row inequality. In particular, (13) remains valid after tensoring with an arbitrary finite auxiliary fiber and for entangled inputs. The full physical fermion space can be retained without modification.

## Sharper Lie coefficient

Write \(\mathcal A_I=\operatorname{ad}_{X_I}\) and let \(f(a)=(1-\cos(a/R))/a\), with \(f(0)=0\). The Duhamel formula for the mean letter derivative gives the coordinate-block map \(\mu_I=-f(\mathcal A_I)/18\). Since \((1-\cos x)/x^2\le1/2\), functional calculus yields

\[
\begin{aligned}
\mu\mu^*
&=\frac1{324}\sum_I f(\mathcal A_I)^2
\le\frac1{648R^2}\sum_I(1-\cos(\mathcal A_I/R))
=\frac{I-\Phi}{36R^2},\\
C_M&=\sum_{k=0}^{M-1}\Phi^k\mu,
&
C_MC_M^*
&\le\frac{(I-\Phi^M)^2}{36R^2(I-\Phi)}
\le\frac1{36R^2\delta}I.
\end{aligned}
\tag{14}
\]

The inverses and quotients act only on the fixed traceless space. The geometric sum commutes with \(I-\Phi\), which justifies the middle expression. The same argument gives \(C_\infty C_\infty^*\le(I-\Phi)^{-1}/(36R^2)\). In particular the finite coefficient family satisfies
\(\sum_\alpha\|d\rho_\lambda(C_{M,\alpha})v\|^2\le C_\lambda\|v\|^2/(36R^2\delta)\). The bound replaces one inverse power of \(\delta\) in the earlier charge proof; since \(36R^2\delta=\sin^2(1)g\), this Lie cost is independent of the operator-norm cap.

The finite boundary-word reduction and full polar estimate from the [charge source, equations (5)–(13)](unitary-word-charge-heat24.md#boundary-word-reduction) apply at the present even length. They give

\[
A_\alpha:=W^*\partial_\alpha W
=-\operatorname{ad}_{C_{M,\alpha}}+E_\alpha,
\qquad
\sum_\alpha E_\alpha^*E_\alpha\le e^2I,
\qquad
e=\frac{2LN^3}{R\delta}r^M.
\tag{15}
\]

For precision, that argument replaces the long suffix Choi matrix for the first \(M\) insertion positions and the long prefix Choi matrix for the last \(M\) positions. The leading left and right multiplications combine into \(-\operatorname{ad}_{C_M}/N\) before polar normalization, and their complete derivative-row error is bounded by \(LN\sqrt d\,r^M/(6R)\). The old polar estimate used the weaker coefficient bound \(1/(6R\delta)\), which still follows from (14) because \(\delta<1\). Thus its residual \(e\) remains valid unchanged. The normal calculation uses \(C_\infty\) in (11), while the Berry estimate uses \(C_M\); these are compatible estimates of the two distinct components of the same derivative.

## Tensor and parameter bound

For \(W_s=W^{\otimes s}\), the exact derivative decomposition is

\[
\partial_\alpha W_s
=W_s\sum_{j=1}^s A_\alpha^{(j)}
+\sum_{j=1}^s
W^{\otimes(j-1)}\otimes\mathcal N_\alpha
\otimes W^{\otimes(s-j)}.
\tag{16}
\]

The normal insertions are mutually orthogonal and orthogonal to the range of \(W_s\), since \(W^*\mathcal N_\alpha=0\). Their total derivative-row cost is at most \(s q_{\rm nor}\). On the chosen irreducible copy, the Lie part is \(-d\rho_\lambda(C_{M,\alpha})\); the residual row norm is at most \(s e\). The Lie and residual parts need not be orthogonal, so twice their squared bounds gives the primary preasymptotic estimate

\[
\boxed{
\begin{aligned}
\sum_\alpha\|(\partial_\alpha W_s)v\|^2
&\le Q_{\lambda,s}\|v\|^2,\qquad v\in V_\lambda,\\
Q_{\lambda,s}
&=\frac{38}{9}\frac{sNL}{R^2}
+\frac{sN^2dL^2}{R^2}r^M
+\frac{C_\lambda}{18R^2\delta}
+2s^2e^2.
\end{aligned}
}
\tag{17}
\]

The residual may leave \(V_\lambda\), but its estimate holds on the full ambient tensor space. All bounds remain valid for arbitrary entanglement with the fermion fiber.

The explicit parameter choice (2) simplifies this estimate uniformly when \(R,g,N,s\) vary subject to a nonempty region. Each of \(N,s,R,R^{-1},g,g^{-1}\) is at most \(P\), and \(d\le N^2\). Also \(\delta^{-1}\le P^4\) and \(L\le P^6\). For example, \(\sin1\ge5/6\) gives \(\delta^{-1}\le52R^2/g\); the factor one hundred in \(P\) and \(P\ge900\) make both polynomial bounds immediate from (2). Thus

\[
\begin{gathered}
\frac{sN^2dL^2}{R^2}r^M\le P^{-1},
\qquad
2s^2e^2\le8P^{-10},
\qquad
P^{-1}+8P^{-10}<1,\\
\frac L{R^2}
\le\left(\frac{1440}{\sin^2(1)}+72\right)\frac{\log P}{g},
\qquad
\frac{C_\lambda}{18R^2\delta}
=\frac{2C_\lambda}{\sin^2(1)g}.
\end{gathered}
\tag{18}
\]

For the word-length bound in the second line, use
\(L\le40\delta^{-1}\log P+2\), \(g<36R^2\), and \(\log P\ge1\). The first line follows directly by counting powers: the normal remainder is at most \(P^{1+2+2+12+2-20}=P^{-1}\), while \(e\le2P^{6+3+1+4-20}=2P^{-6}\). Consequently a universal constant suffices:

\[
\boxed{
Q_{\lambda,s}
\le C\left[\frac{sN\log P}{g}
+\frac{C_\lambda}{g}+1\right].
}
\tag{19}
\]

For instance \(C=10^4\) is valid: using \(\sin^2(1)\ge25/36\), the coefficient of \(sN\log P/g\) obtained from (17)–(18) is less than \(9060\), while the Casimir coefficient is less than three.

## Physical heat consequence

Let \(H_\lambda^\Omega\) be the original Dirichlet Hamiltonian on
\([L^2(\Omega)\otimes\mathcal F_N\otimes V_\lambda]^{SU(N)}\), and write \(Z_\lambda^\Omega(\beta)=\operatorname{Tr}e^{-\beta H_\lambda^\Omega}\). This is the physical \(V_\lambda^*\) multiplicity trace, with no factor \(\dim V_\lambda\). Dualizing preserves the available tensor degree and Casimir because \(\mathcal M_N\) is self-dual. Let \(Z_{\rm sing}(\beta)\) denote the original full-singlet partition function.

Covariance of \(W_s\) supplies an exact isometry into \(K^s\) original singlet copies. All scalar and full fermionic multiplication expectations are preserved. At each fixed rank, degree, and cap, the region is bounded and the potentials are bounded. Smoothness and (17) extend the isometry from the compact equivariant core to the invariant \(H_0^1(\Omega)\) form domain. Haar averaging gives equivariant approximants; neither boundary regularity nor extension of the frame across the boundary is required. The argument includes all Cartesian derivatives and their angular connection contributions.

The original kinetic coefficient \(1/(2N)\) and ambient bound \(T\le H_{N,m}+32d/m^2\) give, for \(\varepsilon>0\), a scalar form allowance
\(a_{\lambda,s}=32\varepsilon d/m^2+(1+\varepsilon^{-1})Q_{\lambda,s}/(2N)\). With \(\vartheta=\beta/(1+\varepsilon)\), form min–max and Dirichlet monotonicity therefore yield
\[
Z_\lambda^\Omega(\beta)
\le K^s e^{\vartheta a_{\lambda,s}}Z_{\rm sing}(\vartheta).
\]
These are the same domain and spectral steps established in [the charge proof](unitary-word-charge-heat24.md#physical-form-comparison), now with the improved derivative constant.

Fix \(I=[\beta_-,\beta_+]\Subset(0,\infty)\) and the established original-singlet energy constant \(\mathcal E_{m,I}\) on \([\beta_-/2,\beta_+]\). Returning to the original inverse temperature gives

\[
\boxed{
\log\frac{Z_\lambda^\Omega(\beta)}{Z_{\rm sing}(\beta)}
\le sL\log19+
\frac{\beta}{1+\varepsilon}
\left[
\left(\frac{32d}{m^2}+\mathcal E_{m,I}N^2\right)\varepsilon
+\frac{1+\varepsilon^{-1}}{2N}Q_{\lambda,s}
\right],
\quad \beta\in I,\quad0<\varepsilon\le1.
}
\tag{20}
\]

The denominator retains the prescribed mass, coupling, full fermion space, rank, and inverse temperature. The convention \(\log0=-\infty\) handles a zero source trace.

As one fixed-cap consequence, if \(R,g>0\) and \(B<\infty\) are fixed, \(1\le s\le BN\), and \(C_\lambda\le BN^2\), then \(L=O(\log N)\) and \(Q_{\lambda,s}=O(N^2\log N)\). Choosing \(\varepsilon=\sqrt{L/N}\le1\) eventually gives
\[
\sup_{\beta\in I}
\log\frac{Z_\lambda^{\Omega_{N,R,g}}(\beta)}{Z_{\rm sing}(\beta)}
\le C_{m,I,R,g,B}N^{3/2}\sqrt{\log N}=o(N^2).
\]
The word-copy term is still \(sL\log19=O(N\log N)\) in this fixed-cap regime. No compression or reduction of that copy term has been proved here.

## Scope

The innovation projection proves an actual operator improvement for the normal frame derivative, and the Lie coefficient estimate proves the stated inverse-inertia Casimir bound. Equation (19) tracks the derivative cost when cap and gap parameters vary; equation (20) still contains the full word-copy term \(sL\log19\).

These estimates alone do not remove the operator-norm cap, localize the Gibbs heat in the strong-inertia region, control its complement, or sum over arbitrary representation mixtures. In particular, a favorable derivative estimate does not by itself control the remaining word-copy entropy at growing cap. No unrestricted charged-to-singlet comparison, mass-uniform theorem, full-sequence pressure or energy limit, regulator-removal limit, or low-temperature coefficient is claimed.
