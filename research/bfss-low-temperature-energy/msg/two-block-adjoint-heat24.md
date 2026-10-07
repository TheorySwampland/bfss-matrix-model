# Two-block adjoint heat comparison

A covariant frame on a regular two-block normal tube gives a Dirichlet adjoint-multiplicity heat upper bound normalized by the original same-rank full-singlet partition function. The tube includes the reducible branch: its normal radius may tend to zero, and no positive lower bound on the full inertia at the displaced configuration is imposed. At fixed positive child and cross gaps, fixed operator-norm cap, and fixed positive mass, the logarithmic ratio is \(O(N^2/\sqrt{pq}+N\log N)=o(N^2)\), uniformly over \(p+q=N\).

The construction retains every fermion mode, both cross-block charge orientations, the relative scalar direction, the true moving base and normal vector, and the complete original kinetic form. This is a local theorem on one labeled injective tube. It supplies no global cover, further-degeneracy estimate, or unrestricted charged heat comparison.

The complete [entry](../ENTRY.md), [problem](../input/problem.md), [two-block Hardy proof](two-block-charge-hardy23.md), [unitary-word heat proof](unitary-word-adjoint-heat23.md), and [block normal geometry](../work/block-normal-geometry.md) were read. The root proposed combining child channels with the cross normal vector. The author derived the complete frame and form estimate with the same existing focused collaborator checking the rectangular derivative and normalization calculation. The [complete scoped review](two-block-adjoint-heat-review24.md) passes all 33 displays and the domain, heat, and scope arguments. The root also read the entire source and independently recomputed those estimates, prompting the basis precision after (19). Shared development is not described as independent discovery.

## Domain

Put \(N=p+q\ge2\), \(s=pq\), \(d=N^2-1\), and \(c=16s\). Use the trace-orthonormal Hermitian convention and kinetic coefficient \(1/(2N)\) from the problem. The complete physical fermion fiber is \(\mathcal F_N\), with dimension \(2^{8d}\).

Select a conjugation-compatible labeled embedded two-block branch \(\mathcal B\), with smooth equivariant block projectors \(P,Q=1-P\) of ranks \(p,q\). In a block representative,

\[
B_I=\operatorname{diag}(B_I^p,B_I^q),\qquad
t=\sqrt{\frac q{pN}}P-\sqrt{\frac p{qN}}Q,
\qquad \|t\|_{\rm HS}=1.
\tag{1}
\]

Assume uniformly on the selected base that

\[
\max_I\|B_I\|_{\rm op}<R,\qquad
\mathcal I_B|_{t^\perp}\ge gI,\qquad
L_B^*L_B|_{\mathfrak m}\ge r^2I,
\qquad R,g,r>0,
\tag{2}
\]

where \(L_BK=(i[K,B_I])_I\), \(\mathcal I_B=L_B^*L_B\), and \(\mathfrak m\) is the real cross-block Lie space. The first gap includes the child traceless adjoint directions. It is stronger than the cross gap alone. In particular the stabilizer Lie algebra is precisely \(\mathbb Rt\).

Let \(\Omega\) be an invariant open injective normal tube over this selected branch. Its actual Euclidean coordinates are

\[
X=B(X)+Y(X),\qquad
Y\in N_B\mathcal B
=\{Y\text{ cross-block}:L_B^*Y=0\},
\qquad \rho^2=\sum_I\operatorname{Tr}Y_I^2.
\tag{3}
\]

The normal fibers have real dimension \(c\). Require throughout the tube

\[
\rho^2<g/64,\qquad \|S_Y\|_{\rm op}\le\theta<1,
\qquad J=\det(1-S_Y)>0.
\tag{4}
\]

The normal parametrization and its inverse, including the labeled projectors, are assumed smooth and equivariant on the entire selected tube. This is an explicit labeling assumption also when \(p=q\); no global labeling of the reducible locus is inferred. The tube is allowed to contain \(Y=0\); it has no positive lower cutoff on \(\rho\). No global injectivity follows from (2)–(4), and none is asserted. At each fixed rank the tube is bounded, since \(\sum_I\operatorname{Tr}X_I^2<9NR^2+g/64\).

Write \(H_s^\Omega\) and \(H_{\rm adj}^\Omega\) for the original componentwise Dirichlet Hamiltonians on

\[
[L^2(\Omega)\otimes\mathcal F_N]^{SU(N)},\qquad
[L^2(\Omega)\otimes\mathcal F_N\otimes\mathcal M_N^0]^{SU(N)},
\tag{5}
\]

respectively, where \(\mathcal M_N^0\) is the complex traceless matrix space. The second heat trace is the adjoint multiplicity trace, with no extra factor \(d\). Denote these traces by \(Z_s^\Omega,Z_{\rm adj}^\Omega\), and denote the original full-singlet trace by \(Z_s\), at the same \(N,m\).

The original Euclidean measure and wavefunction are used throughout. In orthonormal fiber coordinates \(z\), \(dX=J\,d\mathrm{vol}_{\mathcal B}\,dz\), and

\[
T_\perp[\Psi]=\frac1{2N}\int J\|\nabla_z\Psi\|^2,
\qquad T_\perp\le T.
\tag{6}
\]

## Child channel

An empty tube is immediate. Otherwise \(g<36R^2\). Set

\[
\delta=\frac{\sin^2(1)}{36}\frac g{R^2},\quad
\gamma=1-\delta,\quad
L=1+\left\lceil\delta^{-1}\log(4N^4)\right\rceil,
\quad \tau=\frac1{4N^4}.
\tag{7}
\]

For a child of size \(n\ge2\), use the nineteen-letter channel and words of the unitary-word heat proof, evaluated at the actual \(B^n\):

\[
\Phi_n=\frac12\operatorname{Id}
+\frac1{36}\sum_{I=1}^9
\left(\operatorname{Ad}_{e^{iB_I^n/R}}+
\operatorname{Ad}_{e^{-iB_I^n/R}}\right),
\qquad L_n=L.
\tag{8}
\]

Write \(\Pi_n(A)=\operatorname{Tr}(A)I_n/n\). Its fixed scalar and traceless decomposition does not depend on \(B\), and

\[
\|\Phi_n^{L_n}-\Pi_n\|_{2\to2}\le\gamma^{L_n}\le\tau,
\qquad
\gamma^{L_n-1}\le\tau.
\tag{9}
\]

For \(n=1\), take \(L_n=0\), the identity word with probability one, and \(\Phi_1^{L_1}=\Pi_1=\operatorname{Id}\). There is then no child traceless channel or derivative. Denote the word matrices and probabilities by \(U_w,a_w\) on the \(p\) block and \(V_v,b_v\) on the \(q\) block.

For \(n\ge2\), let \(W_n\) be the polar-normalized child word analysis map of that proof, defined on all \(\mathcal M_n\) and restricted here to \(\mathcal M_n^0\). Its exact isometry and derivative estimate, including arbitrary auxiliary fibers, are

\[
W_n^*W_n=I,\qquad
\sum_{\alpha}\|(\partial_\alpha W_n)\zeta\|^2
\le\frac{8nL_n^2}{R^2}\|\zeta\|^2.
\tag{10}
\]

The words use the full child matrices \(B_I^n\), including their centers, and do not subtract the child traces. The coordinates in (10) include the scalar Hermitian coordinate: completeness remains valid for the full Hermitian basis, while the conjugation channel has zero derivative in that scalar direction. The raw word phase derivative in that direction remains included in (10). Choosing the global-rank length (7) is at least as strong as the child-rank mixing required in the cited proof.

## Cross frame

For \(\rho>0\), put \(Z_I=\sqrt2Y_I^{pq}/\rho\), so \(\sum_I\|Z_I\|_{\rm HS}^2=1\). On the rectangular Hilbert space \(\mathcal C=\operatorname{Hom}(\mathbb C^q,\mathbb C^p)\), define raw columns and their Gram operator by

\[
\begin{aligned}
C e_{w,v,I}&=\sqrt{a_wb_v}\,U_w Z_I V_v^*,\\
S=CC^*&=\mathcal T(Q_Z),\\
Q_Z&=\sum_I|Z_I\rangle\!\rangle\langle\!\langle Z_I|,
\qquad \operatorname{Tr}Q_Z=1,\\
\mathcal T&=\Phi_p^{L_p}\otimes\overline{\Phi_q^{L_q}}.
\end{aligned}
\tag{11}
\]

Here vectorization identifies \(\mathcal C=\mathbb C^p\otimes\overline{\mathbb C^q}\); the bar on the channel refers to that conjugate factor. The four scalar/traceless tensor sectors show that

\[
\|\mathcal T-\Pi_p\otimes\overline{\Pi_q}\|_{2\to2}
\le\tau,
\qquad
\left\|S-\frac1sI_{\mathcal C}\right\|_{\rm op}\le\tau,
\qquad
\frac1{2s}I\le S\le\frac3{2s}I.
\tag{12}
\]

Indeed \(Q_Z\ge0\) has Hilbert–Schmidt norm at most one. This is a direct tensor-channel estimate on \(Q_Z\); it involves no Choi reshuffling. Define \(W_+=C^*S^{-1/2}\), an exact isometry on \(\mathcal C\). Swapping the children and using \(Z_I^*\) gives another exact isometry \(W_-\) on the opposite rectangular space. Both orientations are retained.

Decompose the external adjoint orthogonally as

\[
\mathcal M_N^0
=\mathcal M_p^0\oplus\mathcal M_q^0\oplus\mathbb Ct
\oplus\mathcal C\oplus\mathcal C^*.
\tag{13}
\]

Assemble \(W\) from \(W_p,W_q\), the scalar contraction \(\operatorname{Tr}(t\zeta)\), and \(W_+,W_-\) on these summands. The child summands are absent at size one. Thus

\[
W^*W=I_{\mathcal M_N^0},\qquad
K=1+k_p+k_q+18\,19^{L_p+L_q}
\le21\,19^{L_p+L_q},
\quad
k_n=\begin{cases}19^{L_n},&n\ge2,\\0,&n=1.\end{cases}
\tag{14}
\]

The decomposition is made with the actual moving projectors \(P(B(X)),Q(B(X))\). In particular the scalar channel is the actual \(t(B(X))\). The relative \(U(1)\) acts on the two rectangular summands with charges \(\pm\sqrt{N/(pq)}\), and the frame includes both. All columns and polar factors are equivariant, so every component of \(W\Psi\) is an original full singlet.

## Rectangular derivative

All derivative bounds below are operator row bounds, so they hold after tensoring with the complete \(\mathcal F_N\). First consider fixed block projectors. For variations of the left child matrix alone, differentiating a word into at most \(L_p\) Duhamel insertions and applying Hermitian Hilbert–Schmidt completeness gives

\[
\sum_{\alpha\text{ left}}
\|(\partial_\alpha C^*)_{\rm word}\zeta\|^2
\le\frac{L_p^2}{R^2}\left(\frac1q+\tau\right)\|\zeta\|^2.
\tag{15}
\]

The rank gain in (15) comes from the opposite child. At any insertion, completeness changes the sum of squared contractions into

\[
\operatorname{Tr}\left[
\zeta^*\zeta\,
\Phi_q^{L_q}\left(\sum_I Z_I^*Z_I\right)\right]
\le\left(\frac1q+\tau\right)\|\zeta\|^2.
\tag{16}
\]

The unitaries surrounding the inserted Hermitian generator cancel from this expression. The positive input has trace one and Hilbert–Schmidt norm at most one. Jensen's inequality handles the Duhamel integral, and Cauchy–Schwarz over insertion positions contributes \(L_p^2\). Each insertion has one spatial index, so summing all nine coordinate sets introduces no additional factor nine. The corresponding right derivative is bounded by \(L_q^2R^{-2}(1/p+\tau)\). An absent size-one word derivative is zero.

For seed variations \(\dot Z\), with channels fixed, put \(h=\sum_I\|\dot Z_I\|^2\). The same tensor twirl gives

\[
\|(\dot C^*)_{\rm seed}\zeta\|^2
\le\left(\frac1s+\tau\right)h\|\zeta\|^2.
\tag{17}
\]

When \(Z\) remains normalized, \(\operatorname{Tr}\dot Q_Z=0\), and

\[
\|\dot Q_Z\|_{\rm HS}\le2\sqrt h,
\qquad
\|\dot S_{\rm seed}\|_{\rm op}
=\|[\mathcal T-\Pi_p\otimes\overline{\Pi_q}](\dot Q_Z)\|_{\rm op}
\le2\tau\sqrt h.
\tag{18}
\]

Thus differentiating the polar normalization does not restore a large unsuppressed seed term.

For channel derivatives along all block-diagonal Hermitian coordinates, the child proof gives \(\|\partial_\alpha\Phi_n\|_{2\to2}\le1/(9R)\). The differentiated power annihilates scalar matrices and has traceless output, so all its undifferentiated factors contract on the fixed traceless subspace. Consequently, with

\[
A_0=\frac{pL_p^2+qL_q^2}{R^2},\qquad
C_0=\frac{\tau^2}{9R^2}(p^2L_p^2+q^2L_q^2),
\tag{19}
\]

the sum of squared operator norms of the channel contributions to \(DS\) is at most \(2C_0\). For this estimate use child traceless Hermitian bases together with the relative center direction. Both child scalar directions have zero channel derivative, so replacing them by the globally traceless relative center changes no channel contribution. The raw \(C^*\) bounds are genuine Hilbert-space operator row estimates, for which orthogonal restriction to the globally traceless tangent space is contractive.

For completeness, if a family of derivative directions obeys

\[
\sum_a\|(D_aC^*)\zeta\|^2\le A\|\zeta\|^2,
\qquad \sum_a\|D_aS\|_{\rm op}^2\le D,
\]

then (12) and the inverse-square-root resolvent derivative imply

\[
\sum_a\|(D_aW_+)\zeta\|^2
\le(4sA+6s^2D)\|\zeta\|^2.
\tag{20}
\]

Indeed \(\|S^{-1/2}\|^2\le2s\), \(\|C^*\|^2\le3/(2s)\), and \(\|D(S^{-1/2})[A]\|\le\sqrt2s^{3/2}\|A\|\). Applying the two-term squared-norm inequality to \(D(C^*S^{-1/2})\) gives exactly (20).

## Moving tube

The branch tangent splits orthogonally into all block-diagonal globally traceless tuples \(H\), and cross orbit tangents \(v_K=L_BK\). For two blocks, the second fundamental form vanishes on each of these two subspaces separately. The shape operator has only mixed entries. The established directional bound is

\[
\operatorname{Tr}S_Y^2\le\frac{4N\rho^2}{r^2},
\qquad
\sum_H\|S_YH\|^2
=\frac12\operatorname{Tr}S_Y^2
\le\frac{2N\rho^2}{r^2}.
\tag{21}
\]

Along a diagonal base direction, take the true normal-parallel lift. The Weingarten equation is \(Y'=-S_YH\), a cross-block orbit tangent; \(\rho'=0\). Therefore the seed derivative obeys

\[
h_H:=\sum_H\sum_I\|D_H Z_I\|^2
\le\frac{2N}{r^2}.
\tag{22}
\]

This derivative is present even though the block projectors do not move in the chosen diagonal direction. It is not replaced by a frozen seed.

For these horizontal diagonal derivatives, (15), (17), and a three-term inequality give

\[
A\le3\left[
\frac{L_p^2}{R^2}\left(\frac1q+\tau\right)
+\frac{L_q^2}{R^2}\left(\frac1p+\tau\right)
+\left(\frac1s+\tau\right)h_H\right],
\qquad D\le4C_0+8\tau^2h_H.
\tag{23}
\]

Using \(s\tau\le1\), \(24s^2C_0\le2A_0\), and \(48s^2\tau^2\le2\), equation (20) gives \(26A_0+26h_H\le26A_0+52N/r^2\). We use the looser bound \(32A_0+64N/r^2\). It also bounds the child diagonal maps in (10). The scalar \(t\) channel has zero derivative along these diagonal lifts. The external summands are fixed and orthogonal in these directions, so their bounds combine by taking the maximum, without an extra count of summands.

For normal derivatives, the normalized seed is a point on the unit sphere in the real \(c\)-dimensional normal space. Hence

\[
h_\perp:=\sum_{a=1}^c\sum_I\|\partial_{z_a}Z_I\|^2
=\frac{c-1}{\rho^2}.
\tag{24}
\]

Equations (17)–(20) give a row bound \(10h_\perp\le160s/\rho^2\) for either rectangular map. The child and scalar channels have zero normal derivative.

Finally choose an orthonormal cross orbit basis \(v_{K_j}\). Its generators satisfy \(\sum_j|K_j\rangle\langle K_j|\le r^{-2}I_{\mathfrak m}\). Conjugating both \(B\) and \(Y\) gives \(Y'=i[K_j,Y]\), which is block diagonal and has zero normal projection. This conjugation path is therefore precisely a normal-parallel lift. Covariance of the complete assembled isometry gives \(D_{v_K}W=-W\mathsf a_K\), where \(\mathsf a_K\zeta=i[K,\zeta]\). In particular this identity includes all moving block projectors and the moving relative scalar. The full color Casimir yields

\[
\sum_j\|(D_{v_{K_j}}W)\zeta\|^2
=\sum_j\|[K_j,\zeta]\|^2
\le\frac{2N}{r^2}\|\zeta\|^2.
\tag{25}
\]

The exact normal metric is

\[
ds^2=|(1-S_Y)\,dB|^2+|dz+\omega(dB)z|^2.
\]

Here \(\omega\) is the moving normal connection. Equations (22) and (25) were computed on its actual parallel lifts. Converting their complete horizontal differential to the ambient gradient costs at most \(\|(1-S_Y)^{-1}\|^2\le(1-\theta)^{-2}\). Thus, for the original Euclidean derivative and every external adjoint vector with arbitrary auxiliary coefficients,

\[
\boxed{
\sum_{\alpha=1}^{9d}\|(\partial_{x_\alpha}W)\zeta\|^2
\le\left[
\frac{160s}{\rho^2}
+\frac1{(1-\theta)^2}
\left(32A_0+\frac{80N}{r^2}\right)
\right]\|\zeta\|^2.
}
\tag{26}
\]

No angular or horizontal connection is discarded in (26).

## Complete form

The weighted Hardy inequality on this same tube is

\[
\int_\Omega\frac{\|\Psi\|^2}{\rho^2}\,dX
\le\frac{8N}{(c-2)^2}T_\perp[\Psi]
+\frac{8N}{(c-2)r^2(1-\theta^2)}\|\Psi\|^2.
\tag{27}
\]

It follows by completing the normal radial square in the original measure \(J\,d\mathrm{vol}_{\mathcal B}\,dz\), using the mixed shape spectrum and \((\partial_\rho\log J)/\rho\ge-4N/[r^2(1-\theta^2)]\). Thus it includes the actual Jacobian. Only the weighted Hardy and shape portions of the cited two-block proof are needed here; no separate vertical-charge comparison is substituted for the full kinetic form.

For \(\varepsilon>0\), define

\[
\begin{aligned}
h_s&=\frac{640s}{(16s-2)^2}\le\frac{160}{49s},\\
\alpha&=\varepsilon+h_s(1+\varepsilon^{-1}),\\
D_{N,p,q}&=\frac1{(1-\theta)^2}
\left(\frac{16A_0}{N}+\frac{40}{r^2}\right)
+\frac{640s}{(16s-2)r^2(1-\theta^2)}.
\end{aligned}
\tag{28}
\]

The original product rule, (14), (26), and (27) now prove

\[
\boxed{
T[W\Psi]\le(1+\alpha)T[\Psi]
+(1+\varepsilon^{-1})D_{N,p,q}\|\Psi\|^2.
}
\tag{29}
\]

Initially use smooth compactly supported equivariant tests away from \(\rho=0\). The product inequality contributes \(\varepsilon T\); the radial term contributes \(h_s(1+\varepsilon^{-1})T_\perp\le h_s(1+\varepsilon^{-1})T\). All remaining coefficients are exactly those in (28).

The omitted branch has \(H^1\) capacity zero. To see this without assuming it as a boundary condition, multiply any compact smooth test by a gauge-invariant radial cutoff which vanishes for \(\rho<\eta\) and is one for \(\rho>2\eta\). On its compact support the tube measure is smooth and uniformly comparable to the product measure. The squared derivative error is \(O(\eta^{c-2})\to0\), while the \(L^2\) and undifferentiated-gradient errors also vanish. Since \(c=16pq\ge16\), the away-from-branch equivariant core is dense in the full equivariant \(H_0^1(\Omega)\). Haar averaging supplies equivariant approximants. Equation (29) extends \(W\) continuously from that core to the entire Dirichlet form domain, although its pointwise formula need not be assigned a value on \(\rho=0\).

At fixed rank the original multiplication potentials are bounded on the bounded tube. The frame acts solely on the external matrix factor, so it commutes pointwise with the full Yukawa operator and with both scalar bosonic potentials. Their expectations are preserved exactly. In particular no fermionic occupation or off-diagonal external source is removed. Using the established ambient bound \(H_{N,m}\ge T-32d/m^2\) gives the complete original Hamiltonian comparison

\[
\boxed{
q_{H_s^{\Omega,\oplus K}}[W\Psi]
\le(1+\alpha)q_{H_{\rm adj}^\Omega}[\Psi]
+a\|\Psi\|^2,
\qquad
a=\frac{32\alpha d}{m^2}
+(1+\varepsilon^{-1})D_{N,p,q}.
}
\tag{30}
\]

## Heat comparison

The bounded tube has compact Dirichlet resolvent by zero extension and Rellich compactness; no regularity of its boundary is required. The form isometry (30), min–max, and Dirichlet domain monotonicity yield, with \(u=\beta/(1+\alpha)\),

\[
\boxed{
Z_{\rm adj}^\Omega(\beta)
\le K e^{ua}Z_s^\Omega(u)
\le K e^{ua}Z_s(u).
}
\tag{31}
\]

This is an eigenvalue comparison through an isometry, rather than exponentiation of operator order. It uses no conditional or local Gibbs kinetic bound.

Fix \(I=[\beta_-,\beta_+]\Subset(0,\infty)\). Reuse the original full-singlet energy constant from the unitary-word heat proof,

\[
\mathcal E_{m,I}
=\sup_{N\ge2}\sup_{v\in[\beta_-/2,\beta_+]}
\frac{\operatorname{Tr}_s(H_{N,m}e^{-vH_{N,m}})}
{N^2 Z_s(v)}<\infty.
\]

Whenever \(0<\alpha\le1\), integration of this full-singlet energy in (31) gives the same-temperature normalization

\[
\boxed{
\log\frac{Z_{\rm adj}^\Omega(\beta)}{Z_s(\beta)}
\le\log K+\frac{\beta}{1+\alpha}
\left[
\left(\frac{32d}{m^2}+\mathcal E_{m,I}N^2\right)\alpha
+(1+\varepsilon^{-1})D_{N,p,q}
\right],\qquad \beta\in I.
}
\tag{32}
\]

An empty source uses the convention \(\log0=-\infty\). The denominator is the original full-singlet partition function at the same mass and inverse temperature.

For fixed \(R,g,r>0\) and \(\theta<1\), \(L=O(\log N)\) and \(D_{N,p,q}=O(1+L^2)\), uniformly in the split. Choose

\[
\varepsilon=s^{-1/2}+\frac{L+1}{N}.
\]

Then \(\alpha=O(s^{-1/2}+(L+1)/N)\to0\), uniformly since \(s=pq\ge N-1\). Also \((1+\varepsilon^{-1})D_{N,p,q}=O(N(L+1)+L^2)\), while \(\log K=O(L)\). Therefore (32) proves

\[
\boxed{
\sup_{\beta\in I}
\log\frac{Z_{\rm adj}^\Omega(\beta)}{Z_s(\beta)}
\le C_{m,I,R,g,r,\theta}
\left(\frac{N^2}{\sqrt{pq}}+N\log N\right)
=o(N^2).
}
\tag{33}
\]

The constant is independent of the split and selected tube satisfying the stated uniform assumptions. The worst split has the \(O(N^{3/2})\) rate; if both block ranks are a fixed positive fraction of \(N\), the bound is \(O(N\log N)\).

## Scope

Unlike a region with a fixed positive lower bound on the entire inertia at \(X\), this tube contains configurations with arbitrarily small relative \(U(1)\) inertia and includes the reducible branch in its Dirichlet form domain. The normal frame cost is controlled by the high-dimensional weighted Hardy inequality, while opposite-child mixing controls the word derivative and the moving-normal seed derivative. The result is a complete local Hamiltonian and normalized heat comparison.

The assumptions still require positive child and cross gaps at the base, a bounded operator norm, a labeled injective tube, and a uniform shape bound. No cover of the full small-inertia region, overlap or cutoff estimate, treatment of further block splitting, or control of the complement is supplied. No claim is made about an unrestricted adjoint ratio, a mass-uniform estimate, the full-sequence thermodynamic limits, or the low-temperature coefficient in the problem.
