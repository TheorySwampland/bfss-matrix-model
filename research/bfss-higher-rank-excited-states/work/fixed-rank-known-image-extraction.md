# Fixed-rank known-image extraction

Date: 2026-10-20. Batch: 066. Status: the geometric known-image factor left open in equation (16) of [primitive image transport](fixed-rank-primitive-image-transport.md) is bounded polynomially in the primitive cutoff. The proof uses actual differentiated Gaussian extraction kernels, with their true internal scales. It also bounds the additional untouched-terminal complementary block in the actual weak pairing. The retained connection and grouped nonlocal ground corrections remain separate inputs to the full current assembly. The unit [ENTRY](../ENTRY.md) was read in full. The new deduction awaits independent review.

The inputs are the actual parameter estimates in [fixed-partition fast vacuum](fixed-partition-fast-vacuum.md), the finite geometric expansion and original-support component estimate in [recursive homogeneous generator](fixed-rank-recursive-homogeneous-generator.md), and the fixed-upper-band ordinary derivative estimate in [primitive image transport](fixed-rank-primitive-image-transport.md). The complete-spectator model graph images come from [primitive current tree](fixed-rank-primitive-current-tree.md), after the explicit model energy insertion of [charge regularity reduction](fixed-rank-charge-regularity-reduction.md).

## Actual extraction derivative

Let \(E=J^*\tau\) be one actual cut extraction. Its external radius is \(\ell\ge\ell_0>0\), where the onset \(\ell_0\) is fixed in the channel construction. The retained variables include all unresolved physical children. Derivatives below are Cartesian derivatives in those children and ordinary derivatives in the center variables, with a finite compatible scalar-normal trivialization for the extracted coordinates.

On a padded chart, the extraction has the form

$$
(Ew)(b)
=\int
\chi_b(y)^*\tau(b,y)j(b,y)^{1/2}
\Gamma(g)^{-1}
w\!\left(\operatorname{Ad}_g(b+T_by)\right)\,dy .
\tag{1}
$$

The compact flag integration, or the equivalent physical slice norm, is understood. In particular (1) is not an assertion that restriction of an arbitrary ambient \(L^2\) vector to one gauge slice is bounded. The exact density and the physical invariant norm supply the unitary chart identification.

Here \(T_b\) is the actual normal frame, \(j\) is the positive slice density in this identification, and \(\Gamma(g)\) is the finite Clifford gauge action. On the padded cone and fixed fast tube, homogeneity and the fixed chart margins give

$$
\begin{aligned}
|D_b\Phi|&\le C,
&
|D_b^2\Phi|&\le C\ell^{-1},\\
|D_b^q\log j|&\le C_q\ell^{-q},
&
\|D_b^q\chi_b\|_{\mathrm{fiber}}&\le C_q\ell^{-q},
\qquad q=1,2 ,
\end{aligned}
\qquad
\Phi(b,y,g)=\operatorname{Ad}_g(b+T_by).
\tag{2}
$$

The last estimate is the normalized section estimate of the fast-vacuum note, equations (24)--(25), including the actual positive-overlap fermion phase. Its normalization denominator stays uniformly away from zero. The finite Clifford frame satisfies the same scale estimates. Fixed fast-cutoff derivatives are bounded; they are not being assigned an extra inverse outer radius.

For a moving normal frame, differentiation can also be expressed by an operator of the form \(\ell^{-1}y\cdot\partial_y\). Its action on the normalized Gaussian has uniformly bounded oscillator moments before the displayed \(\ell^{-1}\). Thus it introduces no positive power of \(\sqrt\ell\). The same statement holds for its second derivative. These are moments of the known bra in (1), not assumptions on an unknown complementary input.

Differentiate (1) up to twice. The terms consist of a differentiated known amplitude multiplying \(w\), a known amplitude multiplying \(D\Phi\,\nabla w\), and, at order two, the analogous terms with \(D^2\Phi\,\nabla w\) and two first derivatives of \(\Phi\) multiplying \(\nabla^2w\). Fiberwise Cauchy--Schwarz and the exact density change of variables therefore give

$$
\boxed{
\|\nabla_{\mathrm{ret}}^{\,k}Ew\|
\le C_k\sum_{q=0}^k
\|\nabla_{\mathrm{phys}}^{\,q}w\|,
\qquad k=0,1,2 .
}
\tag{3}
$$

Constants depend on the fixed onset, rank and padded margins, and are independent of a larger ancestor radius. The proof first holds on the physical smooth core and then extends by closure in the ordinary local Sobolev norm.

## Finite nested extraction

Let \(V_j^*=E_d\cdots E_1\) be one finite geometric extraction chain, with its actual cutoffs and exact Clifford reassociations. Every true internal radius satisfies \(\ell_\nu\ge\ell_{\nu,0}>0\). Applying (3) successively, with Fubini in the known fast fibers, gives

$$
\boxed{
\|\nabla_{\mathrm{ret}}^{\,k}V_j^*w\|
\le C_j\sum_{q=0}^k
\|\nabla_{\mathrm{phys}}^{\,q}w\|,
\qquad k=0,1,2 .
}
\tag{4}
$$

A derivative in an unaffected tensor factor commutes exactly with the extraction acting in another factor. When a normal frame inside one child varies, its gauge generator has size \(O(\ell_\nu^{-1})\), and its action on that child is applied to coordinates of size \(O(\ell_\nu)\). Ancestor scalar centers commute with that block rotation. Its action on ancestor fast variables has only the fixed fast-tube width. This verifies that no coefficient of size \(R/\ell_\nu\) enters (4) when an ancestor radius is \(R\). Replacing every internal radius by \(R\) before differentiating would not justify this conclusion.

Equation (4) concerns the finite geometric chain. A nonlocal ground projection is not a scalar cutoff and is not inserted into this Sobolev calculation. If a path has an explicit upper total-energy filter at an intermediate node, its commuting ground projection preserves that graph band; the calculation can instead start anew from that known filtered node image. No support property of the ground projection is required in doing so.

## Filtered known image

Let \(K\) be the complete product Hamiltonian at the node under consideration and put \(\Sigma=K^{1/2}\). For the internally compact, ground-annihilating primitive kernel \(c_L\), use the explicitly filtered image

$$
W_L=f_1(K)(c_L\otimes1)f_2(K)\Sigma^{-1}.
\tag{5}
$$

All spectator factors remain complete. The primitive graph estimate supplies, for every fixed finite collection of powers used below,

$$
\|K^qW_L\|\le C_q(1+L)^M .
\tag{6}
$$

One may equivalently use any known intermediate image with the same fixed upper total-energy support and polynomial graph bounds. This includes a commuting ground projection applied after an explicitly inserted total-energy filter. Equation (6) is not inferred from boundedness of an unfiltered distributional primitive kernel.

On an ancestor annulus \(r\asymp R\), let \(\Theta_{j,R}\) contain the actual padded scalar input supports needed for the leaf comparison. On these original supports all coordinates being extracted have size at most \(CR\). Its first two derivatives have uniform bounds because the true internal onsets are fixed; scale-\(R\) factors have the stronger usual inverse-radius bounds. Define

$$
w_{j,R}=\Theta_{j,R}W_Lv,
\qquad
h_{j,R}=V_j^*w_{j,R}.
\tag{7}
$$

The upper-band ordinary derivative estimate, followed by (4), gives

$$
\|h_{j,R}\|
\le C(1+L)^M\|v\|,
\qquad
\|\nabla h_{j,R}\|
\le C(1+L)^MR^{1/2}\|v\|,
\qquad
\|\nabla^2h_{j,R}\|
\le C(1+L)^MR\|v\|.
\tag{8}
$$

The same bounds hold if a common scalar comparison weight is placed after \(V_j^*\): its derivatives are uniformly bounded on the padded true-scale supports. A fixed finite enlargement is used whenever a derivative reaches a support boundary.

Let \(d_j\) be the center dilation for this geometric leaf. Its center variable \(c_j\) obeys \(|c_j|\le CR\) on the retained support. The original-support component estimate from the generator construction, applied to the complete product charge, proves

$$
\boxed{
\|d_jh_{j,R}\|
\le C(1+L)^MR\|v\|.
}
\tag{9}
$$

Indeed that estimate bounds the leaf component by the original supported charge norm times \(R\), plus the supported mass. The charge derivative of \(\Theta_{j,R}\) is bounded, and (6) bounds the charge of \(W_L\). This use of the charge estimate is necessary: multiplying the ordinary first derivative estimate in (8) by \(R\) would only give \(R^{3/2}\).

For the derivative of the known image, ordinary differentiation is sufficient:

$$
\begin{aligned}
\|\nabla(d_jh_{j,R})\|
&\le C\bigl(
R\|\nabla^2h_{j,R}\|+\|\nabla h_{j,R}\|
\bigr)\\
&\le C(1+L)^MR^2\|v\|.
\end{aligned}
\tag{10}
$$

No assertion that \(d_jh_{j,R}\) belongs to a global Hamiltonian graph domain occurs here. Both derivatives in (10) were taken through its explicit known extraction kernel.

## Different internal scale

The rough ancestor-ball estimate (10) is enough when all compared scales are comparable. A further refinement of a terminal child can have a much smaller internal radius \(\ell\), with
\(1\le\ell\le CR\).
The displaced inner fast amplitude then has size \(R^{-1}\ell^{-1/2}\), rather than \(R^{-3/2}\). The following anisotropic version keeps this term.

Write \(K=h_x+K_y\) for the selected complete child and all other complete factors. On child and spectator balls of radii \(C\ell\) and \(CR\), respectively, the localized energy identities give

$$
\begin{aligned}
\|\nabla_x\chi_\ell(h_x+1)^{-1/2}\|&\le C\sqrt\ell,&
\|\nabla_x^2\chi_\ell(h_x+1)^{-1}\|&\le C\ell,\\
\|\nabla_y\chi_R(K_y+1)^{-1/2}\|&\le C\sqrt R .
\end{aligned}
\tag{11}
$$

The second estimate is the nonnegative quartic-potential identity used in the preceding upper-band proof, applied only in \(x\). The mixed derivative factors through the first and third operators in (11). They act in independent tensor factors, and
\(\sqrt{(e_x+1)(e_y+1)}\le1+e_x+e_y\)
on the joint nonnegative spectrum. Therefore, for a known upper-band vector \(w\),

$$
\begin{aligned}
\|\nabla_x(\chi_\ell\chi_Rw)\|&\le C\sqrt\ell\,b(w),\\
\|\nabla_x^2(\chi_\ell\chi_Rw)\|&\le C\ell\,b(w),\\
\|\nabla_y\nabla_x(\chi_\ell\chi_Rw)\|
&\le C\sqrt{\ell R}\,b(w),
\qquad b(w)=\|(1+K)w\|.
\end{aligned}
\tag{12}
$$

Uniformly bounded derivatives of the actual geometric cutoffs preserve these powers. The purely internal extraction obeys (3) in \(x\) and commutes with derivatives in \(y\). Combining (12) with its component charge estimate proves

$$
\begin{aligned}
\|d_\ell J_\ell^*\Theta W_Lv\|
&\le C(1+L)^M\ell\|v\|,\\
\|\nabla_{\mathrm{child}}d_\ell J_\ell^*\Theta W_Lv\|
&\le C(1+L)^M\ell^2\|v\|,\\
\|\nabla_{\mathrm{other}}d_\ell J_\ell^*\Theta W_Lv\|
&\le C(1+L)^M\ell^{3/2}\sqrt R\,\|v\|.
\end{aligned}
\tag{13}
$$

The actual composed row \(Z=T_{\mathrm{leaf}}^*J_F\) satisfies the same bounds with \(J_\ell^*\) replaced by \(Z\). This is the composed-row calculation in [coordinate connection](fixed-rank-coordinate-connection.md), equations (20)--(22). Its proof differentiates the actual outer kernels and the real coordinate pullback on the known image. It uses the true child scale in (12), including the finite third derivative version when a pullback derivative reaches the image. Thus it does not follow merely by differentiating an already estimated operator error.

For the sums below these estimates have a localized form. There are enlarged joint annular controls \(b_{R,\ell}(W_Lv)\) with

$$
\sum_{R,\ell}b_{R,\ell}(W_Lv)^2
\le C(1+L)^{2M}\|v\|^2 ,
\tag{14}
$$

such that the three right sides in (13), and their composed-row versions, can instead use
\(\ell b_{R,\ell}\), \(\ell^2b_{R,\ell}\), and
\(\ell^{3/2}\sqrt R\,b_{R,\ell}\).
To obtain this higher-derivative version of the localization in the coordinate-connection note, retain the enlarged cutoffs in each local energy calculation. Include the finitely many localized norms of \(h_x^aK_y^bW_Lv\) needed by that calculation, together with its scaled first derivative terms, in \(b_{R,\ell}\). Charge localization and bounded overlap sum the latter terms; the former sum by bounded overlap and the joint spectral bound \(h_x^aK_y^b\le(1+K)^{a+b}\). Fixed inner onsets bound every cutoff derivative. This proves (14) from the already available finite graph norms (6). No spectator radius is truncated.

## Quadratic mismatch factor

After the exact untouched-terminal extraction has been factored, let \(J_j,J_j'\) be the matched normalized exterior embeddings from the same retained space. Put

$$
U_j=J_j'^*J_j,\qquad
D_j=(1-J_j'J_j'^*)J_j.
\tag{15}
$$

The scalar relative phase at the common base is separated in this comparison. It does not change the rank-one projection in \(D_j\). The actual exterior comparison, now including the displaced inner fast amplitude, has the ordinary graph estimate

$$
\|D_jh\|
\le C\left[
\left(R^{-1}\ell^{-1/2}+R^{-3/2}\right)\|h\|
+R^{-2}\|\nabla h\|
\right].
\tag{16}
$$

The first term is the inner oscillator moment of the linear amplitude variation \(O(Z_\ell/R)\). The remaining two terms are the exterior fast-coordinate, frame, density, and slow-coordinate errors. Keeping only those two terms is valid at comparable scales but is insufficient uniformly as \(\ell/R\) tends to zero.

Apply (16) to the known dilation image \(h=d_\ell J_\ell^*\Theta W_Lv\), or to \(h=d_\ell Z\Theta W_Lv\), using (13)--(14). Define

$$
\begin{aligned}
F(R,\ell)
={}&R^{-1}\ell^{1/2}
+R^{-3/2}\ell
+R^{-2}\ell^2
+R^{-3/2}\ell^{3/2}.
\end{aligned}
\tag{17}
$$

Since \(\ell\le CR\), \(F(R,\ell)\le C\). Thus the concrete known-image factor has the bound

$$
\boxed{
\|D_jh\|
\le C F(R,\ell)b_{R,\ell}(W_Lv)
\le C b_{R,\ell}(W_Lv).
}
\tag{18}
$$

The arbitrary homogeneous row has mass \(O(R)a_{R,\ell}(u)\) and ordinary first derivative \(O(R^{3/2})a_{R,\ell}(u)\). Hence (16) gives
\[
\|D_j\theta_jf_{u,R,\ell}\|
\le C\left(\ell^{-1/2}+R^{-1/2}\right)a_{R,\ell}(u).
\]
The exact normalized identity still makes the retained principal error quadratic. Its known-image pairing satisfies

$$
\left|
\langle f_{u,R,\ell},
\theta_jD_j^*D_jh\rangle
\right|
\le C R^{-1/2}
a_{R,\ell}(u)b_{R,\ell}(W_Lv).
\tag{19}
$$

Indeed
\((\ell^{-1/2}+R^{-1/2})F(R,\ell)\le CR^{-1/2}\).
The original annular extraction gives
\(\sum_{R,\ell}a_{R,\ell}(u)^2\le C\|\Sigma_{\mathrm{parent}}u\|^2\).
Together with (14), Cauchy--Schwarz sums (19). This closes the normalized quadratic term in equation (16) of the preceding transport note also at arbitrarily smaller true internal scales.

## Untouched-terminal block

The matched same-domain identity must not absorb a terminal complement. Suppose \(J_F\) is the coarse exterior embedding and \(J_\ell\) is the exact remaining terminal extraction adjoint. For a fine leaf embedding \(T_j\), set

$$
\begin{aligned}
Z_j&=T_j^*J_F,
&
U_j&=T_j^*(J_FJ_\ell),\\
P_\ell&=J_\ell J_\ell^*,
&
E_j&=T_j^*J_F(1-P_\ell).
\end{aligned}
\qquad
Z_j=U_jJ_\ell^*+E_j .
\tag{20}
$$

Consequently the complete compressed leaf generator is

$$
\begin{aligned}
Z_j^*d_jZ_j
={}&J_\ell U_j^*d_jU_jJ_\ell^*
+J_\ell U_j^*d_jE_j\\
&+E_j^*d_jU_jJ_\ell^*
+E_j^*d_jE_j .
\end{aligned}
\tag{21}
$$

Equations (15)--(19) apply to the matched normalized part in the first term after the legitimate finite-tree regrouping. The other three terms can be retained in the physical weak pairing, instead of differentiating the complementary row \(E_j\).

Let \(T=T_j\), \(L=J_FJ_\ell\), and \(\Delta=T-L\), with the matched scalar cutoffs kept in their original physical positions. On the common smooth core the exact two-term identity is

$$
\begin{aligned}
\langle u,(TdT^*-LdL^*)J_FW_Lv\rangle
={}&\langle u,\Delta dZW_Lv\rangle\\
&+\langle dL^*u,\Delta^*J_FW_Lv\rangle .
\end{aligned}
\tag{22}
$$

It includes the terms quadratic in \(E_j\). The second term differentiates only the actual nested extraction of the arbitrary physical input. Its original-support bound is
\(\|dL^*u\|\le CRa_{R,\ell}(u)\).
The actual bra comparison on the known image gives
\[
\|\Delta^*J_FW_Lv\|
\le C(R^{-1}\ell^{-1/2}+R^{-3/2})
b_{R,\ell}(W_Lv).
\]
Thus this term is bounded by
\(C(\ell^{-1/2}+R^{-1/2})a_{R,\ell}b_{R,\ell}\),
which sums by (14) and the fixed positive onset. No derivative of \(E_j\), and no dilation of an artificially projected unknown input, has been introduced.

In the first term of (22), keep the matched normalized retained part for the connection and quadratic identities. An actual outer fast complement costs \(R^{-1/2}\) in its homogeneous endpoint and is bounded by (17)--(18). The extra internal complement is exactly the \(E_j^*\) output in (20). Split its untouched complete child into its actual physical ground complement \(p_m\) and ground projection \(\Pi_m\), before assigning an energy bound.

For the \(p_m\) part, the actual inner complementary extraction estimate costs \(\ell^{-1/2}\). Original scalar cutoffs are handled by the pre-Hardy charge estimate and child ground-shift Hardy. Consequently its pairing is bounded by
\[
C\ell^{-1/2}F(R,\ell)a_{R,\ell}b_{R,\ell}
\le CR^{-1/2}a_{R,\ell}b_{R,\ell}.
\]
This does not assign the same gap to a ground vector.

For the ground part retain its original inner annular cutoff \(\beta_\ell\). The padded coordinate pullback shifts that child radius only within its fixed enlargement, so the actual output endpoint still has this support. The available second ground moment gives
\(\|\Pi_m\beta_\ell\|\le C\ell^{-2}\).
The ancestor center is a real free spectator coordinate \(y\) of dimension at least nine. Its Hardy inequality gives
\(\|\Sigma^{-1}\Pi_m |y|^{-1}\|\le C\);
on the annulus \(|y|\asymp R\) this pays the factor \(R\) in the ground mass. Therefore the ground endpoint has the bound

$$
\begin{aligned}
R\ell^{-2}F(R,\ell)
&=\ell^{-3/2}
+R^{-1/2}\ell^{-1}
+R^{-1}
+R^{-1/2}\ell^{-1/2}\\
&\le C .
\end{aligned}
\tag{23}
$$

Its pairing sums by the joint annular Cauchy--Schwarz estimate, just as the reverse cross in (22). The leading term in (23) has no outer-radius decay. The conclusion is a polynomial relative bound, not an exterior power tail for this ground block. Replacing the actual spectator radius by a frozen scalar before using Hardy would lose this compensation.

Combining (18)--(23) proves the known-image and complementary estimates required for these geometric leaf terms, with complete spectators and all original scalar support factors retained. The connection \(U_j^*[d_j,U_j]\) and the separately grouped nonlocal ground corrections are still inputs to a full current assembly. No standalone zero-uniform limiting absorption estimate follows from this note.
