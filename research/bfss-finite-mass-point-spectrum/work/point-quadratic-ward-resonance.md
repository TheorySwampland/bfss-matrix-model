# Quadratic Ward primitive and the physical resonant source

Batch 78 continuation: the [normalized quadratic probe](point-quadratic-probe-transfer.md) has quantitative physical mass-window resonance and a fixed-rank actual canonical transfer without an upper moment bound. The Ward factor still kills the physical energy atom, whose primitive contribution remains uncontrolled.

## Result

The exact physical Ward leakage of a primitive positive point multiplet has a quadratic-position primitive. Its simultaneous sixteen-charge resonant part vanishes to second order at the physical energy shell. This improves the single spectral factor in the linear coordinate Ward identity, and gives explicit shrinking-window bounds in terms of actual second and fourth position moments. It does not identify that physical source with the complete canonical forest connection source.

Fix a positive physical point energy $E=q^2$, $q>0$, and a finite-dimensional invariant charge multiplet $\mathcal V$ contained in its primitive eigenspace. Let $\Psi:\mathcal V\to\mathcal H_N$ be the inclusion and

$$
Q_\alpha\Psi=q\Psi\Gamma_\alpha,
\qquad \{\Gamma_\alpha,\Gamma_\beta\}=2\delta_{\alpha\beta}I.
\tag{1}
$$

Use the Hilbert space of columns with normalized Hilbert–Schmidt norm $\|T\|_{\rm col}^2=(\dim\mathcal V)^{-1}\operatorname{Tr}_{\mathcal V}(T^*T)$, so $\|\Psi\|_{\rm col}=1$. Define

$$
f=\frac{|X|^2}{2},\qquad F=f\Psi,\qquad
R_\alpha=M_\alpha\Psi-\frac q3\Psi\Gamma_\alpha,
\qquad m_j=\||X|^{j/2}\Psi\|_{\rm col}^2.
\tag{2}
$$

Then the actual closed operators obey

$$
\boxed{
R_\alpha=\frac13(h_N-E)
\bigl(Q_\alpha F-qF\Gamma_\alpha\bigr).
}
\tag{3}
$$

On the positive physical spectral subspace, let $\mathscr P$ be the orthogonal projection onto the simultaneous left/right intertwiner space, defined precisely below. The physical resonant source

$$
W=\mathscr P\operatorname{av}_\alpha(R_\alpha\Gamma_\alpha)
\tag{4}
$$

has the stronger exact factorization

$$
\boxed{
W=\frac{(h_N-E)^2}{3(\sqrt{h_N}+q)}\,\mathscr P F.
}
\tag{5}
$$

In particular, for $0<\delta<1$ and $I_{E,\delta}=[(1-\delta)E,(1+\delta)E]$,

$$
\boxed{
\|\mathbf1_{I_{E,\delta}}(h_N)W\|_{\rm col}^2
\le\frac{\delta^4 E^3m_4}
{36(1+\sqrt{1-\delta})^2}.
}
\tag{6}
$$

The full leakage instead has the always available second-moment bound

$$
\boxed{
\|\mathbf1_{I_{E,\delta}}(h_N)R\|_{\rm rms,col}^2
\le\frac{\delta^2E^2m_2}{18}.
}
\tag{7}
$$

The different moment costs in (6) and (7) are retained. The fourth-moment estimate need not be smaller at the natural large-rank radius. Neither moment has a proved uniform upper bound for the point states in the original question.

This is a batch-76 derivation, pending independent review. Its actual point-state domain comes from the [primitive Schwartz theorem](stopped-primitive-moment-bootstrap.md). The zero-state version of the quadratic primitive was obtained in [the binary threshold calculation](binary-quadratic-threshold-primitive.md); the present result concerns positive point multiplets and the full physical sixteen-charge resonance.

## Closed physical identity

Write $H=h_N$, $Q_\alpha=D_\alpha+M_\alpha$, and let

$$
A=\frac12\sum_j(X_jp_j+p_jX_j)
=-i\left(X\cdot\nabla+\frac{9(N^2-1)}2\right).
\tag{8}
$$

The canonical kinetic normalization and exact homogeneity give

$$
[H,f]=-iA,
\qquad i[Q_\alpha,A]=Q_\alpha-3M_\alpha,
\qquad [H,Q_\alpha]=0.
\tag{9}
$$

All vectors obtained here by the displayed polynomial differential operators lie in their closed domains: every column of $\Psi$ is Schwartz, and the physical differential coefficients are polynomial. Gauge invariance is preserved by $f$ and $A$. Thus

$$
(H-E)F=-iA\Psi,
\qquad A\Psi=i(H-E)F.
\tag{10}
$$

Apply the second identity in (9) to $\Psi$ and use (1). It gives

$$
\begin{aligned}
3R_\alpha
&=-i\bigl(Q_\alpha A\Psi-qA\Psi\Gamma_\alpha\bigr)\\
&=(H-E)\bigl(Q_\alpha F-qF\Gamma_\alpha\bigr).
\end{aligned}
\tag{11}
$$

This proves (3), including the order of its unbounded factors. It also proves $\mathbf1_{\{E\}}(H)R_\alpha=0$ for the full physical eigenspace, not only for the chosen multiplet.

The intermediate source is exactly linear in position:

$$
S_\alpha:=Q_\alpha F-qF\Gamma_\alpha
=[Q_\alpha,f]\Psi=-iC_\alpha\Psi,
\qquad C_\alpha^2=\frac{|X|^2}{2}I.
\tag{12}
$$

Here $C_\alpha=\sum_{I,a,\beta}x_I^a\Gamma^I_{\alpha\beta}\psi_\beta^a$. The Clifford relations prove the square in (12). Consequently

$$
\|S_\alpha\|_{\rm col}^2=\frac{m_2}{2},\qquad
\|F\|_{\rm col}^2=\frac{m_4}{4}.
\tag{13}
$$

Equation (3) recovers the earlier linear coordinate Ward identity with the canonical normalization. The new step is to keep $S_\alpha=(Q_\alpha-q\mathsf R_\alpha)F$ before resolving the joint charge polarization.

## Physical joint polarization

On $P_+=\mathbf1_{(0,\infty)}(H)$ define the commuting left/right actions on column space by

$$
L_\alpha=Q_\alpha H^{-1/2},\qquad
\mathsf R_\alpha T=T\Gamma_\alpha,\qquad
K_\alpha=L_\alpha\mathsf R_\alpha.
\tag{14}
$$

The $L_\alpha$ are bounded self-adjoint Clifford involutions by physical supersymmetry. The right involutions also anticommute at distinct labels, and commute with every left action. Hence the $K_\alpha$ are mutually commuting self-adjoint involutions. Put

$$
\mathscr P=P_+\prod_{\alpha=1}^{16}\frac{I+K_\alpha}{2}.
\tag{15}
$$

It commutes with the left spectral calculus of $H$ and satisfies $\mathscr P K_\alpha=\mathscr P$. It acts on complete physical spectral fibers, with every multiplicity retained. It is not the canonical product projection from [the stopped resonant source map](stopped-resonant-source-map.md), and it is not the geometric compatible contraction of a forest.

Multiplying (3) on the right by $\Gamma_\alpha$, then applying (15), gives

$$
\mathscr P(R_\alpha\Gamma_\alpha)
=\frac13(H-E)(\sqrt H-q)\mathscr PF.
\tag{16}
$$

The result is independent of $\alpha$. Since $(H-E)(\sqrt H-q)=(H-E)^2/(\sqrt H+q)$ on $P_+$, averaging proves (5). No pointwise generalized eigenfunction or absolutely continuous spectral representation is assumed.

For completeness let $\Pi_j$ project onto the joint sign sectors with exactly $j$ negative $K_\alpha$, $j=0,\ldots,16$, so $\Pi_0=\mathscr P$. Equation (3) also gives the exact fiberwise squared-row factor

$$
\boxed{
\operatorname{av}_\alpha
\|\Pi_j(R_\alpha\Gamma_\alpha)(\lambda)\|^2
=\frac{(\lambda-E)^2}{9}
\left[(\sqrt\lambda-q)^2+\frac{q\sqrt\lambda}{4}j\right]
\|\Pi_jF(\lambda)\|^2.
}
\tag{17}
$$

This denotes a spectral-measure identity and can equivalently be integrated over any Borel set. Only $j=0$ has the additional shell zero. The other sectors still have the exact Hamiltonian factor $\lambda-E$; they are not set to zero or discarded.

At the separate zero-energy atom, where (14) is undefined, (3) directly gives

$$
P_0R_\alpha=\frac{Eq}{3}P_0F\Gamma_\alpha,
\qquad
\|P_0R\|_{\rm rms,col}^2
=\frac{E^3}{9}\|P_0F\|_{\rm col}^2
\le\frac{E^3m_4}{36}.
\tag{18}
$$

Thus the zero atom is treated explicitly, without assigning an artificial polarization to it.

## Inverse spectral moment

Let $\mu_T(B)=\|\mathbf1_B(H)T\|_{\rm col}^2$. The reduced inverse moments supplied by (3) and (5) are

$$
\begin{aligned}
\int_{\lambda\ne E}\frac{d\mu_{R_\alpha}(\lambda)}{|\lambda-E|^2}
&=\frac19\|(I-P_E)S_\alpha\|_{\rm col}^2
\le\frac{m_2}{18},\\
\int_{\substack{\lambda>0\\\lambda\ne E}}
\frac{(\sqrt\lambda+q)^2}{|\lambda-E|^4}\,d\mu_W(\lambda)
&=\frac19\|\mathscr P(I-P_E)F\|_{\rm col}^2
\le\frac{m_4}{36}.
\end{aligned}
\tag{19}
$$

These are identities for actual embedded-energy sources. They do not assert boundedness of a reduced resolvent on arbitrary data. In particular the second integral proves a fourth inverse centered spectral moment for the joint resonant component, with its exact square-root weight retained.

For any $\Lambda\ge0$, the first line gives the sharper elementary low-window bound

$$
\boxed{
\|\mathbf1_{[0,\Lambda]}(H)R\|_{\rm rms,col}^2
\le\frac{\max\{E^2,(\Lambda-E)^2\}}{18}\,m_2.
}
\tag{20}
$$

The quadratic primitive independently yields

$$
\|\mathbf1_{[0,\Lambda]}(H)R\|_{\rm rms,col}^2
\le\frac{\max\{E^2,(\Lambda-E)^2\}
(\sqrt\Lambda+\sqrt E)^2}{36}\,m_4.
\tag{21}
$$

This follows by the spectral norm of $Q_\alpha-q\mathsf R_\alpha$, without selecting a joint sector. Both bounds are legitimate, and their minimum may be used.

Restricting (19) to $I_{E,\delta}$ proves (6)–(7). In particular the $\delta^4$ source suppression in (6) is an exact simultaneous-charge effect. The integral in (19), not a pointwise trace of a generalized eigenfunction, is the meaning of its shell cancellation.

## Centered quadratic response sum rule

There is a related exact identity for the positive measure $\mu_F$. Its centered moments are

$$
\boxed{
\begin{aligned}
\int(\lambda-E)\,d\mu_F(\lambda)&=\frac{m_2}{2},\\
\int(\lambda-E)^2\,d\mu_F(\lambda)&=\|A\Psi\|_{\rm col}^2,\\
\int(\lambda-E)^3\,d\mu_F(\lambda)&=9\langle V_B\rangle+E.
\end{aligned}
}
\tag{22}
$$

The first line is the exact real-multiplier energy identity: $q_H[f\psi]-E\|f\psi\|^2=\tfrac12\|\nabla f\,\psi\|^2$. The second is (10). To prove the third, use the actual physical dilation $U_t=e^{itA}$ and the finite ordinary expectations of the primitive multiplet:

$$
\langle U_t\Psi,H U_t\Psi\rangle_{
\rm col}
=e^{2t}\langle K\rangle
+e^{-4t}\langle V_B\rangle
+e^{-t}\langle Y\rangle.
\tag{23}
$$

Stationarity at an eigenstate gives the separated virial identities

$$
\langle K\rangle=\langle V_B\rangle+\frac E3,
\qquad
\langle Y\rangle=-2\langle V_B\rangle+\frac{2E}{3}.
\tag{24}
$$

The second derivative of (23) is $18\langle V_B\rangle+2E$. On the closed graph it is also $2\langle A\Psi,(H-E)A\Psi\rangle_{\rm col}$. Equations (10) and (24) prove the last line of (22). No singlet or parity assumption is required for this isotropic identity.

The centered measure is supported in $[-E,\infty)$ after translation. Its odd centered moments must not be treated as moments of a positive measure on $[0,\infty)$ without retaining that negative part. If $\ell=\|R\|_{\rm rms,col}^2=\langle V_B\rangle-E/9$, the third moment is exactly $9\ell+2E$. A large positive centered response still need not contain a point atom.

## Rank implication and limitation

For actual primitive mass-window multiplets with $E_N\le b/(2N)$, the [bosonic filling bound](point-bosonic-filling-bound.md) gives $\ell_N\ge cN^{7/3}$ at sufficiently large rank. For fixed $c_0>0$, (20) therefore implies

$$
\boxed{
\frac{\|\mathbf1_{[0,c_0E_N]}(H_N)R\|_{\rm rms,col}^2}{\ell_N}
\le C_{b,c_0}\frac{m_2(N)}{N^{13/3}}.
}
\tag{25}
$$

Likewise the physical joint resonant leakage in a relative-width $\delta$ shell satisfies

$$
\boxed{
\frac{\|\mathbf1_{I_{E_N,\delta}}(H_N)W\|_{\rm col}^2}{\ell_N}
\le C_b\delta^4\frac{m_4(N)}{N^{16/3}},
\qquad 0<\delta\le\delta_0<1.
}
\tag{26}
$$

Consequently a nonvanishing fraction of low-window physical leakage forces $m_2(N)\gtrsim N^{13/3}$. A nonvanishing fraction in the joint resonant shell forces $m_4(N)\gtrsim\delta^{-4}N^{16/3}$. Conversely the corresponding little-oh moment bounds would make these fractions vanish. A separately proved natural-radius scale $m_2=O(N^{5/3})$, $m_4=O(N^{10/3})$ would yield $O(N^{-8/3})$ and $O(\delta^4N^{-2})$ respectively, but no such point-state moment upper bound is assumed or proved here.

These polynomial moment criteria are much more specific than a large general weak-form constant. They also concern a different object from the stopped resonant source. The actual forest equation has source $g=e-B\eta$, with the complete inherited connection and critical compatible contraction. Moving (3) through the physical extraction introduces its charge and Hamiltonian intertwining errors on $F$ and $S_\alpha$. Neither their weighted norms nor their resonant projections have been shown to obey (19). There is therefore no inference here that the necessary canonical source in the stopped theorem is small.

## Ground-to-continuum compression

There is a useful quantitative endpoint statement on the whole zero kernel. The [uniform zero-mode moment argument](binary-full-kernel-observation.md#uniform-zero-mode-moment) gives $\|fP_0\|<\infty$ at each fixed rank, without assuming uniqueness. The accepted zero-mode graph hierarchy and quadratic primitive give, on this entire kernel,

$$
\boxed{
M_\alpha P_0=\frac13Q_\alpha HfP_0,
\qquad
\|\mathbf1_{(0,\epsilon]}(H)M_\alpha P_0\|
\le\frac{\epsilon^{3/2}}3\|fP_0\|.
}
\tag{27}
$$

The first identity follows from (9) with $Q_\alpha P_0=0$ and $A P_0=iHfP_0$. Its products are actual closed-domain products by the zero-state quadratic primitive. The uniform fourth moment supplies the bounded operator on the right of the second inequality. No spectral gap above zero is used.

Write $P_\epsilon=\mathbf1_{[0,\epsilon]}(H)$ and $P_\epsilon^+=\mathbf1_{(0,\epsilon]}(H)$. Self-adjointness of the compressed weak form, the zero ground compression and (27) imply

$$
\boxed{
\|P_\epsilon M_\alpha P_\epsilon
-P_\epsilon^+M_\alpha P_\epsilon^+\|
\le\frac{2\epsilon^{3/2}}3\|fP_0\|.
}
\tag{28}
$$

Thus the unknown rate in [the full low-energy compression theorem](low-energy-curvature-compression.md) lies in the positive-energy to positive-energy block. The zero-kernel cross block is already smaller than the charge scale $\sqrt\epsilon$. This remains a fixed-rank estimate: the exterior moment constant controlling $fP_0$ has no proved useful rank dependence.

## Provenance

The exact unit entry was reread in full for this continuation. The forum is closed and no partner or other research unit is used. The Markdown style skill remains applied. The primitive Schwartz domain, canonical charge algebra, separated virial identity and filling bound are accepted own-unit inputs. The quadratic positive-energy factorization, complete physical joint-sector calculation, centered response sum rule and shrinking-window consequences are derived above. No external source, numerical computation, independent audit of unchanged results, shared metadata edit or commit is part of this derivation. The original finite-mass existence question remains unresolved.
