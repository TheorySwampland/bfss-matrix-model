# Point penalty leading crossover

Date: 2026-10-20. Batch: 061. Status: the complete physical rank-three second-moment penalty has the free leading coefficient in the joint small-detuning, large-crossover regime. Both the reduced levels and every fixed bottom index of the full penalty have this limit. New deductions await independent review. No positive parent eigenstate is constructed.

The unit [ENTRY](../ENTRY.md) was read fully. The forum is closed and there is no partner unit. The frozen [uniform physical crossover](point-penalty-uniform-crossover.md) supplies opening concentration, the global weighted finite-column slots, and the free-current domain argument. The [finite dressed column](opening-threshold-fast-dressing.md), the [exact parent block](point-penalty-detuning-crossover.md), and the [bounded-detuning spectral limit](point-penalty-threshold-limit.md) are the other inputs. No previous jet, check, or proof is rerun.

## Result

Fix an actual positive SU(2) child point energy \(\tau\), and retain the notation

$$
H=H_3,\qquad \rho=\langle X\rangle,\qquad
P=\mathbf1_{\{\tau\}}(H),\qquad Q=1-P.
\tag{1}
$$

Choose the same isolated neighborhood with no other child point energy and no other parent eigenvalue. Both the full penalty and its restriction to \(Q\mathcal H\) use the form

$$
\mathfrak a_{\delta,\tau+\kappa}[u]
=\|(H-\tau-\kappa)u\|^2+\delta\|\rho u\|^2.
\tag{2}
$$

Write their ordered levels as \(\lambda_j(\delta,\tau+\kappa)\) and \(\lambda_j^Q(\delta,\tau+\kappa)\), respectively. For every fixed \(j\),

$$
\boxed{
\frac{\lambda_j^Q(\delta,\tau+\kappa)}
{\sqrt{2\kappa\delta}}\longrightarrow1,
\qquad
\frac{\lambda_j(\delta,\tau+\kappa)}
{\sqrt{2\kappa\delta}}\longrightarrow1,
\quad
\kappa\downarrow0,\quad \delta/\kappa^3\longrightarrow0.
}
\tag{3}
$$

The limits hold along every sequence in the displayed joint regime. Equivalently, the crossover parameter \(a=\kappa\delta^{-1/3}\) tends to infinity while the actual energy approaches the fixed opening. The result concerns the complete physical Hilbert space, including all ordinary angular types and both fermion parities. It gives no conclusion about a prescribed single angular or superspin sector.

The trace metric fixes the center kinetic coefficient to \(T=-\Delta_y/2\), and its center radius has coefficient one in the physical second moment. Those two normalizations determine the coefficient in (3). The physical fast correction and return do not change this leading coefficient in the stated regime. Subleading scattering, angular, and geometric corrections are not determined here.

## Parameter and variational scale

Set

$$
k=\sqrt{2\kappa},\qquad
R=(k^2/\delta)^{1/4},\qquad
\Lambda=kR,\qquad
S=k\sqrt\delta=\frac{k^2}{R^2}.
\tag{4}
$$

Then \(\Lambda\to\infty\), \(R=\Lambda/k\to\infty\), and \(S=\sqrt{2\kappa\delta}\). The expected residual scale is \(k/R\), while the expected position scale is \(R\).

For a normalized \(u\in Q\mathcal H\) with \(\mathfrak a_{\delta,\tau+\kappa}[u]\le CS\), write

$$
\eta=\|(H-\tau-\kappa)u\|,\qquad M=\|\rho u\|.
$$

The form bound gives

$$
\eta\le C\sqrt S,\qquad
M\le CR,\qquad
\eta M\le Ck,\qquad
\eta/\kappa\longrightarrow0.
\tag{5}
$$

In particular \(\eta\to0\) and \(\eta M\to0\). The fixed-current opening-concentration argument from the preceding note therefore applies, even though the last product need not be \(o(k)\). This distinction is needed to identify a leading coefficient.

## Extraction with coefficient one

Use a fixed physical energy factor \(F(H)\), with \(0\le F\le1\) and equal to one near \(\tau\), and the same fixed complete opening column

$$
v=F(H)u,\qquad
W=I+X,\qquad
B=HW-W(\tau+T),\qquad
f=\chi(T)W^*v,
\tag{6}
$$

where \(I\) includes the normalized leading opening and the fixed inner cutoff, \(X\) is its finite fast correction, and \(0\le\chi\le1\) is smooth, fixed, and equal to one near zero. The true inner commutator is retained in \(B\). No physical or center momentum cutoff is shrunk with \(\kappa\).

The frozen weighted-slot and concentration results give, along every bounded-form family in (5),

$$
\begin{gathered}
\|f\|\longrightarrow1,\qquad
\|r_y^{-1}f\|\le C\sqrt\eta,\qquad r_y=\langle y\rangle,\\
(T-\kappa)f=g-b,\qquad
g=\chi(T)W^*(H-\tau-\kappa)v,\qquad
b=\chi(T)B^*v,\\
\|g\|\le C\eta,\qquad
\|r_y^2b\|\le C\sqrt\eta,\qquad
\langle f,Tf\rangle=\kappa\|f\|^2+O(\eta).
\end{gathered}
\tag{7}
$$

These are the actual full-angular source identities, with the fixed physical projection \(Q\). Their proof uses the proper output support of the finite column before taking its adjoint; arbitrary physical input is not assigned a child-coordinate cutoff.

For the leading constant, the rough position comparison can be sharpened to

$$
\boxed{\ \||y|f\|\le M+C.\ }
\tag{8}
$$

Indeed \(I\) is a contraction and is pointwise in the center variable. The exact trace-radius splitting gives

$$
\||y|I^*v\|\le\|\rho v\|.
$$

Move \(y\) past the fixed factor \(\chi(T)\). Its first commutator is bounded, and \(\chi(T)\) is a contraction on each vector component. Also \(y\chi(T)X^*\) is bounded: its adjoint is \(X\chi(T)y\), and the accepted \(r_y^{-3/2}\) finite-column gain absorbs the one position factor after the fixed smooth kernel. The actual inner block is bounded separately. Thus

$$
\||y|f\|\le\|\rho v\|+C\|v\|\le M+C,
$$

where the last coefficient is one because \(F(H)\) is a contraction and \([\rho,F(H)]\) is bounded.

A second finite-column consequence used below is

$$
X\chi(T)r_y\in\mathcal B.
\tag{9}
$$

It follows from the same finite differential structure and fixed-kernel weight comparison as the global source slot. The \(r_y^{-3/2}\) gain leaves a decaying half power after the right position weight. The fixed inner cutoff is included throughout.

## Relative kinetic concentration

The shell argument in the uniform-crossover proof has a stronger consequence when its spatial parameter is allowed to tend to infinity after the sequence. For every fixed \(0<\theta<1\),

$$
\boxed{
\left\|
\mathbf1_{\{|T/\kappa-1|>\theta\}}f
\right\|\longrightarrow0.
}
\tag{10}
$$

Here is the order of the two limits. For a fixed large \(b_0\), set \(L=b_0\kappa^{-1/2}\) and \(h=\vartheta(y/L)f\), where \(\vartheta=0\) in the unit ball and \(\vartheta=1\) outside the ball of radius two. Equation (7) gives

$$
\|h-f\|\le Cb_0\sqrt{\eta/\kappa}\longrightarrow0.
$$

Its kinetic identity also gives \(\|\nabla f\|=O(\sqrt\kappa)\). The exact cutoff commutator and the weighted source slot yield

$$
\limsup\kappa^{-1}\|(T-\kappa)h\|
\le C/b_0+C/b_0^2.
\tag{11}
$$

Thus the limsup of the norm outside the relative interval in (10) is at most \(C/(\theta b_0)\). Taking \(b_0\to\infty\) proves (10). Only the cutoff in the free extracted variable depends on this spatial scale. There is no \(\kappa\)-dependent physical spectral factor.

## Sharp source-current inequality

Fix a number \(\epsilon>0\), independently of \(\kappa,\delta\), and use the regularized unit velocity

$$
v_{\epsilon,\kappa}(p)
=\frac{p}{\sqrt{\epsilon\kappa+|p|^2}},
\qquad
a_{\epsilon,\kappa}
=\tfrac12(y\cdot v_{\epsilon,\kappa}
+v_{\epsilon,\kappa}\cdot y).
\tag{12}
$$

Its multiplier norm is at most one. Its current is

$$
i[T,a_{\epsilon,\kappa}]
=\frac{2T}{\sqrt{\epsilon\kappa+2T}}.
\tag{13}
$$

The coefficient-one bound for the generator is

$$
\|a_{\epsilon,\kappa}f\|
\le\||y|f\|+C_\epsilon\kappa^{-1/2}\|f\|
\le M+C_\epsilon\kappa^{-1/2}.
\tag{14}
$$

To see its leading coefficient, write the symmetric product as
\(v_{\epsilon,\kappa}\cdot y\) plus half its divergence commutator. The Fourier multiplier row \(v_{\epsilon,\kappa}\) has norm at most one from the nine-component \(L^2\) space to the scalar fiber space. Hence its action on the vector \((y_jf)_{j=1}^9\) costs exactly \(\||y|f\|\). The divergence is bounded by \(C_\epsilon\kappa^{-1/2}\).

The Hardy--Rellich argument from the uniform proof also gives

$$
\|r_y^{-2}a_{\epsilon,\kappa}f\|
\le C\|T^{1/2}f\|
\le C\sqrt\kappa.
\tag{15}
$$

The constant in this estimate can be chosen independently of \(\epsilon\). Indeed the velocity norm is at most one, and, with \(t=|p|^2/2\), its divergence \(d_{\epsilon,\kappa}\) satisfies
\(|t\,d_{\epsilon,\kappa}(t)|\le C\sqrt t\).
Apply Hardy to the velocity term and the nine-dimensional Rellich inequality to the divergence term, componentwise over the finite complete opening fiber.

The finite correction in the residual slot is now lower order with the required coefficient. Equations (9), (14)--(15) imply

$$
\begin{aligned}
\|X\chi(T)a_{\epsilon,\kappa}f\|
&\le C\|r_y^{-1}a_{\epsilon,\kappa}f\|\\
&\le C\|a_{\epsilon,\kappa}f\|^{1/2}
\|r_y^{-2}a_{\epsilon,\kappa}f\|^{1/2}\\
&\le C\bigl((M+C_\epsilon\kappa^{-1/2})\sqrt\kappa\bigr)^{1/2}.
\end{aligned}
\tag{16}
$$

Since \(\eta M/k\) is bounded and \(\eta/\kappa\to0\), this proves

$$
\eta\|X\chi(T)a_{\epsilon,\kappa}f\|=o(k)
\tag{17}
$$

for every fixed \(\epsilon>0\).

Apply the free current identity to the exact equation in (7). Its domain is justified by the same additional fixed kinetic cutoff used in the uniform proof: take \(\chi_1=1\) near the Fourier support of \(f\), and use the self-adjoint symmetric transport operator \(\chi_1(T)a_{\epsilon,\kappa}\chi_1(T)\). Its commutator with \(T\) is bounded. On \(f\) it agrees with (12)--(13).

For the first source slot, retain the exact leading contraction:

$$
\begin{aligned}
|\langle g,a_{\epsilon,\kappa}f\rangle|
&=|\langle(H-\tau-\kappa)v,\,
W\chi(T)a_{\epsilon,\kappa}f\rangle|\\
&\le\eta\bigl(\|a_{\epsilon,\kappa}f\|
+\|X\chi(T)a_{\epsilon,\kappa}f\|\bigr)\\
&\le\eta M+o(k).
\end{aligned}
\tag{18}
$$

Here \(\|I\|\le1\) and \(\|\chi(T)\|\le1\). The term
\(\eta C_\epsilon\kappa^{-1/2}\) is \(o(k)\) by (5). No generic norm bound for the whole column is used in place of its leading isometry.

For the second slot, (7), (15) give

$$
|\langle b,a_{\epsilon,\kappa}f\rangle|
\le C\sqrt{\eta\kappa}=o(k).
\tag{19}
$$

Consequently the actual extracted current obeys

$$
\left\langle f,\frac{2T}{\sqrt{\epsilon\kappa+2T}}f\right\rangle
\le2\eta M+o(k).
\tag{20}
$$

By (10), nonnegativity of the multiplier, and \(\|f\|\to1\),

$$
\liminf
\frac1k\left\langle f,
\frac{2T}{\sqrt{\epsilon\kappa+2T}}f\right\rangle
\ge\frac1{\sqrt{1+\epsilon/2}}.
\tag{21}
$$

First take the joint limit for fixed \(\epsilon\), then let \(\epsilon\downarrow0\). Equations (20)--(21) prove the sharp asymptotic uncertainty bound

$$
\boxed{\ \liminf\frac{2\eta M}{k}\ge1.\ }
\tag{22}
$$

Therefore every normalized reduced family with bounded quotient in (5) satisfies

$$
\boxed{
\liminf
\frac{\mathfrak a_{\delta,\tau+\kappa}[u]}{S}
\ge
\liminf\frac{2\sqrt\delta\,\eta M}{k\sqrt\delta}
\ge1.
}
\tag{23}
$$

This is the sharp physical lower statement. It includes unrestricted other channels because their disappearance from a bounded-form family was established by the complete fixed physical current before extraction.

## Displaced physical recovery packet

A recovery family with the same coefficient can avoid the interaction region while retaining the one-dimensional normal oscillator constant. Write \(y=(y_1,y_\perp)\in\mathbb R\times\mathbb R^8\). Fix normalized real functions

$$
\phi\in C_c^\infty(\mathbb R),\qquad
\zeta\in C_c^\infty(\mathbb R^8),
$$

with \(\zeta\) even, and choose \(\phi\) so that

$$
\|\phi'\|^2+\|s\phi\|^2\le1+\varepsilon.
\tag{24}
$$

Such a compact smooth approximation exists for the normalized Gaussian ground state of \(-\partial_s^2+s^2\), whose energy is one. The tolerance \(\varepsilon>0\) is fixed until the final min-max limit.

Use the scales in (4) and put

$$
w=R\Lambda^{-1/4},\qquad
b=R\Lambda^{-1/8}.
\tag{25}
$$

Then \(w/b\to0\), \(b/R\to0\), and \(b,w\to\infty\). Choose a unit vector \(e_\perp\in\mathbb R^8\) and one fixed unit child/center-Clifford vector \(\xi\) in the actual opening fiber. For \(1\le l\le j\), set

$$
f_l(y)
=R^{-1/2}w^{-4}
e^{iky_1}\phi(y_1/R)
\zeta\bigl((y_\perp-lb e_\perp)/w\bigr)\otimes\xi.
\tag{26}
$$

For each fixed \(j\), these are exactly orthonormal for large \(\Lambda\), because their transverse supports are disjoint. Their support has

$$
|y|\ge cb,\qquad |y|\le C_{\phi,\zeta,j}R.
\tag{27}
$$

Thus it lies in the actual exterior where the fixed inner cutoff is one, while its transverse contribution to the leading second moment tends to zero.

The free residual is explicitly

$$
(T-\kappa)f_l
=-\frac{ik}{R}\,[\phi'\zeta]_l
-\frac1{2R^2}\,[\phi''\zeta]_l
-\frac1{2w^2}\,[\phi\,\Delta\zeta]_l,
\tag{28}
$$

where the brackets retain the normalization, phase, translation, and fixed fiber of (26). Since

$$
\frac{R^{-2}}{k/R}=\Lambda^{-1},
\qquad
\frac{w^{-2}}{k/R}=\Lambda^{-1/2},
$$

equation (28) gives

$$
\frac{\|(T-\kappa)f_l\|^2}{S}\longrightarrow\|\phi'\|^2.
\tag{29}
$$

The same residual bounds hold in every fixed finite center Sobolev norm needed by the column: \(k\) is bounded, and \(R,w\to\infty\). Evenness of \(\zeta\) also gives

$$
\begin{aligned}
\||y|f_l\|^2
&=R^2\|s\phi\|^2+l^2b^2+w^2\||z|\zeta\|^2,\\
R^{-2}\||y|f_l\|^2
&\longrightarrow\|s\phi\|^2.
\end{aligned}
\tag{30}
$$

Lift the complete functions (26) with the actual local column \(W\). Its finite-source estimates, summed over bounded-overlap exterior annuli, give

$$
\|Xf_l\|=O(b^{-3/2}),\qquad
\|Bf_l\|=O(b^{-3}).
\tag{31}
$$

The small source estimate is uniform over the changing aspect ratio of the support: the column is a finite differential operator with the accepted coefficient bounds, and the input's fixed Sobolev norms are uniformly bounded. No angular label is truncated.

Crucially,

$$
\frac{b^{-3}}{k/R}
=k\,\Lambda^{-13/8}\longrightarrow0.
\tag{32}
$$

Thus this recovery construction remains valid even when \(\delta\) is arbitrarily small relative to a high power of \(\kappa\). It does not require comparison of a fixed-core source with the tiny residual scale.

The exact column equation, (28), and (31)--(32) imply

$$
\frac{\|(H-\tau-\kappa)Wf_l\|^2}{S}
\longrightarrow\|\phi'\|^2,\qquad
\|Wf_l\|\longrightarrow1.
\tag{33}
$$

The leading map \(I\) is exactly isometric on this exterior support, and its finite correction is orthogonal to it. Applying \(X\) to the slow residual changes (33) by a relative \(O(b^{-3/2})\).

For the moment, the trace-metric splitting and the fixed finite child moments give

$$
\|\rho If_l\|^2=\||y|f_l\|^2+O(1).
$$

The child's cut Gram tends to the identity uniformly for \(|y|\ge cb\), and the normalized fast radius has a smaller moment there. The actual proper output support in (27) also gives
\(\|\rho Xf_l\|\le CR\,b^{-3/2}=o(R)\).
Consequently

$$
\frac{\delta\|\rho Wf_l\|^2}{S}
\longrightarrow\|s\phi\|^2.
\tag{34}
$$

The global covariant embedding and its local differential correction preserve the disjoint center supports of this finite family. Thus the Gram and form estimates (33)--(34) hold uniformly on its unit sphere. Gauge identifications are already part of that one normalized opening; the unequal \(2+1\) blocks impose no outer exchange parity. Spatial rotations are not averaged, so the transverse displacement is allowed on the full physical space.

Projecting this trial family by the same \(Q\) preserves the leading estimates. Its overlap with the finite parent space tends uniformly to zero because the physical support satisfies \(\rho\ge cb\to\infty\). The residual norm cannot increase since \(Q\) reduces \(H\). Also \(\rho P\) is bounded, so the moment changes by at most \(O(R)+O(1)\) in its square. After multiplying by \(\delta\) and dividing by \(S=\delta R^2\), this is \(o(1)\). The projected Gram tends to the identity.

Equations (24), (33)--(34), followed by min-max and \(\varepsilon\downarrow0\), prove

$$
\limsup\frac{\lambda_j^Q(\delta,\tau+\kappa)}S\le1.
\tag{35}
$$

For the lower bound, apply (23) to a normalized first reduced penalty eigenvector, whose scaled form is bounded by (35). It gives \(\liminf\lambda_1^Q/S\ge1\), and hence the same lower bound for every fixed \(j\). This proves the reduced limit in (3).

## Full ordering and balance

The exact parent block uses the bounded operators

$$
M_P=P\rho^2P,\qquad B_P=Q\rho^2P.
$$

Their boundedness is the actual rank-three parent moment theorem. The full form is the bounded off-diagonal perturbation of

$$
\begin{pmatrix}
\kappa^2 I+\delta M_P&0\\
0&A_{\delta,\tau+\kappa}^Q
\end{pmatrix},
\qquad
\left\|\begin{pmatrix}0&\delta B_P^*\\
\delta B_P&0\end{pmatrix}\right\|
\le C\delta.
\tag{36}
$$

In the joint regime,

$$
\frac{\kappa^2}{S}
=\frac1{\sqrt2}\sqrt{\kappa^3/\delta}\longrightarrow\infty,
\qquad
\frac{\delta}{S}\longrightarrow0.
\tag{37}
$$

For every fixed \(j\), the first \(j\) diagonal levels in (36) therefore come from the reduced block. Bounded-perturbation min-max and (37) transfer their limit to the first \(j\) full levels. This proves the second limit in (3), with no assumption that \(P\) is nonzero.

There is also a direct balance consequence. For any normalized reduced family with
\(\mathfrak a_{\delta,\tau+\kappa}[u]/S\to1\), equations (22)--(23) force

$$
\frac{\|(H-\tau-\kappa)u\|^2}{S}\longrightarrow\tfrac12,
\qquad
\frac{\delta\|\rho u\|^2}{S}\longrightarrow\tfrac12.
\tag{38}
$$

Indeed the sum tends to one and its arithmetic-geometric mean has the same limit, so the squared difference of the two square roots tends to zero. In particular this applies to normalized vectors in any fixed finite group of bottom reduced penalty levels. These are auxiliary confinement states; their nonzero residual scale is retained.

## Scope

The leading coefficient in (3) uses the full physical angular space. The recovery family can move its transverse center and angular content as the parameters vary; it is not a recovery family in one fixed rotation representation. A restricted-type leading theorem would require its own recovery argument.

The lower proof keeps the complete opening and the unrestricted physical return. The upper proof uses real physical columns supported progressively farther from that return region. Together they show that Berry transport, scattering, and the finite fast correction cannot change this first coefficient in the stated joint regime. They can still affect subleading levels and their splitting.

The bounded-\(a\) physical spectral limit remains the appropriate finer statement when \(\kappa\) is of order \(\delta^{1/3}\). No claim is made here about a leading coefficient at a fixed nonzero detuning, an increasing level index, a growing-energy window, or a zero-energy child. The actual parent point spectrum remains unknown, and the original higher-rank assertion is unresolved.
