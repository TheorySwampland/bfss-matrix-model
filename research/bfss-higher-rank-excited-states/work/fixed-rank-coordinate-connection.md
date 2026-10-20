# Fixed-rank coordinate connection

Date: 2026-10-20. Batch: 066. Status: the actual two-end coordinate, frame, and displaced-amplitude connection is bounded on the known upper-filtered primitive images, with the internal scale retained. A composed-row derivative estimate is also proved. The scalar relative-phase commutator is supplied separately by [refinement phase current](fixed-rank-refinement-phase-current.md); intermediate ground terms and the full ordered assembly remain separate. The unit [ENTRY](../ENTRY.md) was read in full. The new deductions await independent review.

The normalized comparison in [primitive image transport](fixed-rank-primitive-image-transport.md), equations (12)–(16), must first factor any further terminal extraction. If the leaf resolves a terminal child at scale \(\ell\), its leading overlap with the outer extraction is \(J_\ell^*\), rather than the identity. This note compares the normalized embeddings \(J_{\mathcal F}J_\ell\) and \(T_{\rm leaf}\) on their common retained space. Cutoffs in the slow variables are kept outside that isometry comparison.

The geometric input is the actual fixed-rank chart calculation in [hybrid current source](fixed-rank-hybrid-current-source.md), equations (22)–(24), including its finite parameter and oscillator derivatives. The compact primitive and its explicitly inserted model filters are those of [primitive current tree](fixed-rank-primitive-current-tree.md). No energy intertwining is inferred from an unfiltered geometric extraction.

## Scale and known image

Fix the rank, an outer overlap with radius \(R\), and one geometrically localized internal center dilation at radius \(\ell\), where

$$
R\ge R_0,\qquad \ell_0\le\ell\le CR,\qquad \ell_0\ge1.
\tag{1}
$$

The lower onset is fixed. Write \(Y_R\) for the outer fast variable and \(Z_\ell\) for the inner fast variable. All untouched child factors remain complete. An unrelated complete spectator Hamiltonian is allowed as a tensor factor throughout. The chart transformation fixes any such unrelated spectator exactly; every coordinate it moves is on the displayed relative cone.

Let \(K\) be the exact complete product Hamiltonian, \(\Sigma=K^{1/2}\), and write the known image as

$$
W_L=f(K)(c_L\otimes1)f(K)\Sigma^{-1}.
\tag{2}
$$

Here \(c_L\) is a compactly supported primitive in its own active internal variables, with the ground annihilation specified in the primitive-current construction. The inverse in (2) denotes that construction's bounded extension. For each fixed integer \(j\) needed below, its local graph estimate and the upper filter give

$$
\|K^jW_L\|\le C_j(1+L)^M.
\tag{3}
$$

The ordinary local derivative bound in primitive image transport consequently applies to this image. In the two distinct groups of child and outer coordinates, its useful more precise version is

$$
\|\zeta_{\ell,R}\nabla_{\rm child}^{\,k}\nabla_{\rm other}^{\,j}W_Lv\|
\le C_{k,j}(1+L)^M\ell^{k/2}R^{j/2}\|v\|,
\qquad k+j\le3.
\tag{4}
$$

The cutoff in (4) has a fixed finite set of enlargements, with the selected child contained in a ball of radius \(C\ell\) and the other differentiated model coordinates in a ball of radius \(CR\). To prove (4), apply the localized nonnegative quartic-potential argument separately in the selected child and in the other factors. Each complete child Hamiltonian is nonnegative, commutes with the other product Hamiltonians, and is bounded by \(K\). Thus every required product of powers of these child Hamiltonians has the bound (3). When a derivative is taken in the other factor it commutes with the selected child Hamiltonian; this permits the same localized argument to be repeated. The Yukawa bounds used at the two stages are \(C\ell\) and \(CR\), respectively. This proves the mixed estimate without replacing the child radius by \(R\). An undifferentiated spectator energy stays nonnegative on the left of the localized energy identity.

For the connection itself only the first derivative is needed. Choose padded cutoffs \(\zeta^+_{R,\ell}\) with bounded joint overlap, and define a local control \(b_{R,\ell}(w)\) by the mass and charge norms of \(\zeta^+_{R,\ell}w\), together with \(R^{-1/2}\) times its ordinary first derivative norm in the coordinates being used. The localized kinetic estimate, followed by the charge localization identity, gives

$$
\sum_{R,\ell}b_{R,\ell}(w)^2
\le C\bigl(\|w\|^2+\|\Sigma w\|^2\bigr),
\qquad
\sum_{R,\ell}b_{R,\ell}(W_Lv)^2
\le C(1+L)^{2M}\|v\|^2.
\tag{5}
$$

Inner cutoff derivatives cost at most \(C/\ell\), which is uniformly bounded because of (1). The joint \((R,\ell)\) localization is retained in (5); summing a uniform estimate separately over every \(\ell\le CR\) would introduce an avoidable logarithm.

## Exact pullback

Perform the exact linear quotient-coordinate identification and its positive half-density first. In the remaining common coordinates \(u\), let

$$
(B_\Phi h)(u)=W(u)j_\Phi(u)^{1/2}h(\Phi(u)),
\qquad
d_v=-i\left(v\cdot\nabla+\tfrac12\operatorname{div}v\right).
\tag{6}
$$

The finite-dimensional \(W\) is the gauge-frame transformation, and \(j_\Phi=|\det D\Phi|\). The dilation field satisfies \(|v|\le C\ell\), \(|Dv|\le C\), and \(|D^2v|\le C/\ell\). Its principal retained symbol is the common scalar center field after the legitimate stopped-tree regrouping.

For possibly different fields on the two coordinate descriptions, set

$$
w\circ\Phi=D\Phi\,v_- -v_+\circ\Phi.
\tag{7}
$$

With \(V_\Phi h=j_\Phi^{1/2}h\circ\Phi\), the exact two-end formula is

$$
d_{v_-}B_\Phi-B_\Phi d_{v_+}
=B_\Phi d_w-iM_{v_-\cdot\nabla W}V_\Phi.
\tag{8}
$$

Indeed the first-order coefficient is the chain rule (7); differentiation of the Jacobian supplies exactly the half-divergence in \(d_w\). There is no further independent Jacobian remainder. The same calculation applies on the padded chart core before taking any bounded extension.

For the common dilation \(v_-=v_+=v\), write \(\delta=\Phi-\operatorname{id}\). The actual outer slice calculation gives

$$
|\delta|+|v\cdot\nabla\delta|
\le C|Y_R|^2/R,
\qquad
|W-1|+|v\cdot\nabla W|
\le C\left(|Y_R|/R+|Y_R|^2/(R\ell)\right).
\tag{9}
$$

It also gives the corresponding first fast derivatives and the second coordinate derivatives needed for the density. The first outer inverse is \(O(R^{-1})\), since it solves only the cross-block gauge equation. Conversion through the inner chart adds derivatives of size \(O(\ell^{-1})\); the last term of (9) records that contribution. The normalized outer parameters lie in a fixed compact cone, so these are uniform finite-rank estimates even when \(\ell/R\) tends to zero. They hold along the interpolation \(\Phi_t=\operatorname{id}+t\delta\) on a smaller padded chart.

One may insert an auxiliary fast cutoff where \(|Y_R|^2/R\le c\ell\) to keep that interpolation in the enlarged inner chart. Its complement has \(|Y_R|\gtrsim\sqrt{R\ell}\). Every prescribed inverse power is then available from the outer oscillator moments, uniformly for (1), also after the finite derivatives used here. This is a fast-tail estimate; it does not cut off a spectator coordinate.

Equations (7) and (9) imply

$$
|w\circ\Phi|\le C|Y_R|^2/R,
\qquad
|(\operatorname{div}w)\circ\Phi|
\le C\left(|Y_R|/R+|Y_R|^2/(R\ell)\right).
\tag{10}
$$

For example, if \(v=(x,0)\) is an unlocalized inner-center dilation, its defect is exactly
\(w\circ\Phi=((x\cdot\partial_x)\delta x-\delta x,(x\cdot\partial_x)\delta z)\).
This exact formula is preferable to differentiating a pre-existing graph-norm error.

## Both normalized endpoints

Represent the two normalized two-stage embeddings in the common chart by \(J_0,J_1\). Temporarily omit the residual pullback, so their pointwise fiber overlap is \(J_0^*J_1\). Let \(D\) be the ambient realization of the common scalar center dilation and put

$$
C_\nu=DJ_\nu-J_\nu d,\qquad E=B_\Phi-1.
\tag{11}
$$

The \(C_\nu\) are zeroth order in the retained coefficient: the principal retained symbols agree exactly. Their coefficients are the differentiated normalized sections, including the frame and normalization derivatives. In every finite oscillator norm used below they are bounded. A physical derivative of one of these known coefficients costs at most
\(C(\sqrt R+\sqrt\ell+\ell^{-1})\).
The same statement holds with the outer moments inserted; in particular
\(\|Y_R^2\nabla C_\nu\|\le CR^{-1}(\sqrt R+\sqrt\ell+\ell^{-1})\).
These bounds persist along \(\Phi_t\).

On the common smooth core one has the exact identity

$$
\boxed{
[d,J_0^*EJ_1]
=J_0^*[D,E]J_1+J_0^*EC_1-C_0^*EJ_1.
}
\tag{12}
$$

The last two terms are required. In particular, treating the right endpoint alone does not compute the connection.

The fundamental theorem of calculus applied to \(E\), including \(j_\Phi^{1/2}-1\), uses one derivative of its known input. For the first term of (12), use (8) instead; it also uses only one derivative. The outer oscillator moments give \(\|Y_R^2\chi_R\|\le CR^{-1}\) and \(\|Y_R\chi_R\|\le CR^{-1/2}\). Thus the possible coefficients after differentiation of these known kernels have sizes

$$
R^{-3/2},\qquad
R^{-2}\sqrt\ell,\qquad
R^{-2}\ell^{-1},\qquad
R^{-2}\|\nabla_{\rm retained}w\|.
\tag{13}
$$

The first entry includes an outer-fast derivative and the frame or half-density term; the next two are the inner-fast and inner-coordinate costs. The last term is controlled by the \(R^{-1/2}\nabla w\) part of (5). Consequently

$$
\|\zeta_{R,\ell}[d,J_0^*EJ_1]W_Lv\|
\le CR^{-3/2}b_{R,\ell}(W_Lv).
\tag{14}
$$

All derivatives in this estimate fall on a known normalized kernel or on the known filtered image \(W_Lv\). It does not assign a derivative to an unrestricted homogeneous test vector, and it does not assert that a spectator generator applied to \(W_Lv\) has a Hamiltonian graph norm.

## Displaced amplitude

After separating the scalar phase at the common inner block-diagonal base, the remaining pointwise outer overlap has a Taylor expansion in the inner fast variable of the form

$$
A(B,Z_\ell)
=1+\sum_i A_i(B)Z_{\ell,i}+\mathcal R(B,Z_\ell),
\quad
\|A_i\|+\|dA_i\|\le C/R,
\quad
\|\mathcal R\|+\|d\mathcal R\|\le C|Z_\ell|^2/R^2.
\tag{15}
$$

These are oscillator-norm estimates in the outer fast variables. They follow from the finite normalized parameter derivatives of the actual sections. The scalar phase removed at \(Z_\ell=0\) is not estimated by (15).

In the common flat fast measure, the actual inner section is boson-even. The opening of [fixed-rank retained supercharge](fixed-rank-retained-supercharge.md) fixes the [fixed-partition fast vacuum](fixed-partition-fast-vacuum.md), equation (11): a centered real Gaussian times a fast fermion vector depending only on the slow base. Its even cutoff and positive normalization preserve reflection parity. This is the section used throughout the current recursion. Its frequency and fermion complex structure split on the orthogonal outer and newly resolved color summands at the common block-diagonal base, so the direct and nested uncut lines factor exactly, leaving only the scalar phase already separated in (15). No spectral-average replacement of this section is made.

The parameter derivative \(dJ_\ell\) is also even. Therefore the two-end differentiated first moment vanishes exactly:

$$
J_\ell^*Z_{\ell,i}J_\ell=0,
\qquad
d\bigl(J_\ell^*Z_{\ell,i}J_\ell\bigr)=0.
\tag{16}
$$

This is a pointwise inner-fiber identity, with any finite-dimensional coefficient \(A_i(B)\) inserted. It does not rely on a first moment of a retained child vector. Equations (15)–(16), including both differentiated sections and the normalization derivative, give

$$
\|J_\ell^*(A-1)J_\ell\|
+\|[d,J_\ell^*(A-1)J_\ell]\|
\le CR^{-2}\ell^{-1}.
\tag{17}
$$

Here \(\|Z_\ell^2J_\ell\|\le C\ell^{-1}\) is the actual inner oscillator moment. A parity defect caused by changing the inner chart has already been accounted for by the pullback term in (12); it must not be introduced a second time into (17).

## Summable connection

Let \(\mathcal C_{R,\ell}\) denote the sum of the coordinate, frame, half-density, and displaced-amplitude parts of the actual normalized connection. Equations (14), (17), and (1) prove

$$
\boxed{
\sum_{R,\ell}R^3
\|\mathcal C_{R,\ell}W_Lv\|^2
\le C(1+L)^{2M}\|v\|^2.
}
\tag{18}
$$

The scalar relative phase at the common base is excluded from \(\mathcal C_{R,\ell}\); its commutator requires the separate commuting-curvature derivative argument. The normalized section and overlap factors multiplying (18) are contractions with the same local controls. A fixed finite chain is handled by the exact product rule for the commutator and the same enlarged \((R,\ell)\) localization. Constants can depend on the fixed rank and the finite tree.

For the original homogeneous test vector, let its actual common-row control satisfy
\(\|f_{R,\ell}(u)\|\le CR\,a_{R,\ell}(u)\) and
\(\sum_{R,\ell}a_{R,\ell}(u)^2\le C\|Qu\|^2\).
Then (18) gives the one-sided form estimate, including an exterior tail,

$$
\left|
\sum_{\substack{R\ge R_*\\\ell}}
\langle f_{R,\ell}(u),\mathcal C_{R,\ell}W_Lv\rangle
\right|
\le C(1+L)^M R_*^{-1/2}\|Qu\|\,\|v\|.
\tag{19}
$$

Thus the retained coordinate connection is summable at its actual internal scale. No derivative of \(f_{R,\ell}(u)\) is used.

The [refinement phase current](fixed-rank-refinement-phase-current.md) proves \(|D\sigma|\le CR^{-3}\kappa_{\rm terminal}\). Its actual known-extraction curvature estimate gives \(\|\kappa_{\rm terminal}W_Lv\|\le C\sqrt R\,b_{R,\ell}\), including the finite leading extraction chain. Hence its remaining scalar leaf commutator has size \(C\ell R^{-5/2}b_{R,\ell}\le CR^{-3/2}b_{R,\ell}\). Together with that result, (18)–(19) apply to the complete normalized leaf connection. A separate recursive phase commutator with the entire child generator is not needed for this finite geometric expansion.

## Composed-row derivative

One further estimate is useful when the extra terminal complement is kept explicitly. Let
\(Z=T_{\rm leaf}^*J_{\mathcal F}\)
be the actual composed row from the complete coarse terminal model. Its leading term is \(\sigma_0J_\ell^*\), with the bounded scalar phase \(\sigma_0\) evaluated at the common inner base. For a known filtered image on this complete model, set

$$
h=d_\ell Z\Theta W_Lv,
\tag{20}
$$

where \(\Theta\) is an original geometric cutoff at the displayed scales. The actual kernel calculation gives, on the padded product region,

$$
\boxed{
\|h\|\le C(1+L)^M\ell\|v\|,
\quad
\|\nabla_{\rm child}h\|\le C(1+L)^M\ell^2\|v\|,
\quad
\|\nabla_{\rm other}h\|
\le C(1+L)^M\ell^{3/2}\sqrt R\,\|v\|.
}
\tag{21}
$$

For the leading extraction, the first bound uses its actual retained charge estimate:
\(\|S_\ell J_\ell^*\Theta W_Lv\|\le C(1+L)^M\|v\|\).
The center kinetic energy is a nonnegative summand of \(S_\ell^2\), so the center derivative is bounded before multiplication by the coefficient \(O(\ell)\) of \(d_\ell\). The other two bounds follow from (4) and the parameter derivatives of the inner kernel. In particular a child derivative of \(d_\ell J_\ell^*\Theta W_Lv\) costs at most \(\ell\cdot\ell=\ell^2\), while a derivative in another factor costs at most \(\ell\cdot\sqrt\ell\sqrt R\). Derivatives of the cutoff or of the kernel normalization obey the same, weaker bounds.

For the difference between the actual row and its leading extraction, differentiate the actual integral kernel before estimating. The inner displaced-amplitude term, the coordinate displacement acting on a differentiated input, and the outer-fast or frame term are bounded respectively by

$$
R^{-1}\ell^{-1/2}\cdot\ell\sqrt\ell
=\ell/R,
\qquad
R^{-2}\cdot\ell\cdot\ell
=\ell^2/R^2,
\qquad
R^{-3/2}\ell^{3/2}.
\tag{22}
$$

All are bounded under (1). One further child derivative uses one additional factor at most \(C(\sqrt\ell+\ell^{-1})\), and one other derivative uses at most \(C(\sqrt R+\ell^{-1})\). They fit the bounds (21). The finite second and third jets required here are the same actual chart and section jets used in (9) and (4), with the fast-tail cutoff keeping the interpolated child coordinate inside its scale-\(\ell\) enlargement. The scalar phase has bounded magnitude, first ordinary derivatives of size \(C/R\), and second derivatives bounded by \(C(R^{-2}+(R\ell)^{-1})\) after the inner chart conversion. These fit (21), and these ordinary image estimates do not require its homogeneous commutator estimate.

Equation (21) therefore applies to the real composed row, rather than only to its formal leading term. It can be combined with a separately controlled inner complementary charge estimate or a separately retained ground endpoint. It does not by itself control an intermediate ground correction whose image has lost the original geometric support.

## Scope

The conclusion is the known-image estimate (18), its homogeneous pairing (19), and the mixed-scale composed-row estimate (21). The proof includes the two normalized endpoints, the Jacobian half-density, the gauge frame, and the inner amplitude derivative. The geometric weights remain external, and further terminal extractions retain their complementary pieces.

The scalar phase connection is supplied by the cited refinement-phase calculation. Every lifted finite-rank ground term and each terminal complement must still be retained in the ordered physical transport assembly. Neither unrestricted operator-norm smallness of a coordinate translation nor a global generator intertwiner is claimed here. A relative Dini theorem or a zero-uniform limiting absorption principle requires the completed assembly.
