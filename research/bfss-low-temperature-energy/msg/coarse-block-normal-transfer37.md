# Coarse-block normal transfer

A strong large block and a strong rectangular cross gap give a canonical coarse normal tube, regardless of the small block's internal spectrum or commutant. The normal radial transport on this tube retains its negative centrifugal contribution, the original kinetic normalization, every physical fermion, and the complete gauge action. The construction does not require an exact classification of the weak small sector.

The geometry below strengthens the endpoint of [fixed weak-dimension coarse rounding](fixed-weak-coarse-rounding37.md). Its nearest-point assertion is within the entire locus for a **fixed small rank**. Strong bases of different small ranks have disjoint uniform tubes, but no nearest-point assertion is made for the unrestricted union of all reducible loci.

## Geometric statement

Let \(\mathcal V_N\) be the real Euclidean space of nine-tuples of traceless Hermitian \(N\times N\) matrices. Use

\[
\begin{gathered}
\langle X,Z\rangle=\sum_{I=1}^9\operatorname{Tr}(X_IZ_I),\qquad
L_BK=(i[K,B_I])_I,\qquad
\mathcal I_B=L_B^*L_B=\sum_I\operatorname{ad}_{B_I}^2,\\
1\le k<n=N-k,\qquad
\mathcal R_k=\{B\in\mathcal V_N:[B_I,Q]=0\text{ for some rank-}k\text{ orthogonal projector }Q\}.
\end{gathered}
\tag{1}
\]

The locus \(\mathcal R_k\) is closed: its defining projector ranges over a compact Grassmannian. Fix \(G>0\). Let \(\Gamma_{k,G}\subset\mathcal R_k\) consist of tuples \(B=A\oplus D\) whose large rank-\(n\) block has traceless inertia greater than \(G\), and whose full rank-\(n\)-by-rank-\(k\) cross inertia is greater than \(G\). More explicitly, if \(P=I-Q\) projects onto the large block and \(\mathfrak m_Q\) is the real Hermitian cross space, the two inequalities are

\[
\begin{gathered}
\sum_I\|[A_I,h]\|_{\mathrm{HS}}^2>G\|h\|_{\mathrm{HS}}^2
\quad(0\ne h=h^*,\ \operatorname{Tr}h=0),\\
\sum_I\|[B_I,K]\|_{\mathrm{HS}}^2>G\|K\|_{\mathrm{HS}}^2
\quad(0\ne K\in\mathfrak m_Q),\qquad
\mathfrak m_Q=\{K=K^*:PKP=QKQ=0\}.
\end{gathered}
\tag{2}
\]

There is no gap assumption on the traceless inertia of \(D\). The large gap makes \(A\) irreducible; the cross gap excludes every intertwiner between \(A\) and \(D\). Therefore the full complex commutant is \(\mathbb CP\oplus\operatorname{Comm}(D)\). A rank-\(k\) projection in this commutant cannot contain the rank-\(n\) summand, so it is exactly \(Q\). Thus the coarse flag of every \(B\in\Gamma_{k,G}\) is unique.

Each \(\Gamma_{k,G}\) is a smooth embedded submanifold. Its tangent and normal spaces are

\[
\begin{gathered}
T_B\Gamma_{k,G}
=\{H\in\mathcal V_N:H\text{ block diagonal for }P,Q\}
\mathbin{\oplus}L_B\mathfrak m_Q,\\
N_B\Gamma_{k,G}
=\{Y\in\mathcal V_N:PY_IP=QY_IQ=0,\ \sum_I[B_I,Y_I]=0\},\qquad
\dim_{\mathbb R}N_B\Gamma_{k,G}=16nk.
\end{gathered}
\tag{3}
\]

The tangent sum is orthogonal. The full cross tuple space has real dimension \(18nk\), and \(L_B\) is injective on the \(2nk\)-dimensional cross color space, giving the normal dimension in (3).

Define the disjoint union of normal disk bundles over all allowed small ranks by

\[
\begin{gathered}
\mathcal N_G
=\bigsqcup_{1\le k<N/2}
\{(B,Y):B\in\Gamma_{k,G},\ Y\in N_B\Gamma_{k,G},\ \|Y\|<r_G\},
\qquad r_G=\frac{\sqrt G}{100},\\
\Phi_G(B,Y)=B+Y,\qquad \mathcal U_G=\Phi_G(\mathcal N_G).
\end{gathered}
\tag{4}
\]

Then \(\Phi_G\) is a smooth injective local diffeomorphism, hence a diffeomorphism onto the open set \(\mathcal U_G\). Its inverse, including the locally constant integer \(k(X)\), is gauge-equivariant. For a point \(X=B+Y\) in its rank-\(k\) component, \(B\) is the unique nearest point to \(X\) in **all** of \(\mathcal R_k\), with no gap condition on competing tuples. Moreover,

\[
\begin{gathered}
\operatorname{dist}(\Gamma_{k,G},\Gamma_{j,G})\ge\sqrt{G/2}
\quad(k\ne j),\\
\|S_Y\|\le\frac{84\|Y\|}{\sqrt G}<0.84
\quad\text{on }\mathcal N_G.
\end{gathered}
\tag{5}
\]

Here \(S_Y\) is the shape operator of the coarse base in the normal direction \(Y\). The physical calculation below gives a stronger shape bound using only the cross gap. The weaker bound in (5) already suffices for a self-contained proof of the tube assertion.

## Coarse projection rounding

Fix a base satisfying the non-strict versions of (2), and introduce the coarse algebra and its trace-preserving Hilbert–Schmidt orthogonal projection

\[
\begin{gathered}
\mathcal A_Q=\mathbb CP\oplus Q M_N(\mathbb C)Q,\qquad
\mathbb E_Q(T)=\frac{\operatorname{Tr}(PT)}nP+QTQ,\\
\mathcal A_Q^\perp
=\{\text{large traceless matrices}\}\mathbin{\oplus}\{\text{cross matrices}\},\qquad
\mathcal I_B|_{\mathcal A_Q^\perp}\ge G.
\end{gathered}
\tag{6}
\]

This algebra is deliberately larger than \(\operatorname{Comm}(B)\). Both \(\mathcal A_Q\) and its orthogonal complement are invariant under \(\mathcal I_B\), since commutators with block-diagonal \(B\) preserve the large, small, and cross summands. The inertia on the small summand may have arbitrarily many zero or small eigenvalues.

Let \(B'\) be another tuple, set \(D_1=B'-B\) and \(d_1=\|D_1\|\), and let \(R'\) be any projection commuting with every \(B'_I\). Write \(A_0=\mathbb E_Q(R')\) and \(e=\|R'-A_0\|_{\mathrm{HS}}\). Invariance and the projection commutator bound give

\[
\begin{aligned}
Ge^2
&\le\|L_B(R'-A_0)\|^2
\le\|L_BR'\|^2
=\sum_I\|[D_{1,I},R']\|_{\mathrm{HS}}^2
\le d_1^2,\\
0&\le A_0\le I,\qquad
e^2=\operatorname{Tr}(A_0-A_0^2).
\end{aligned}
\tag{7}
\]

The last energy inequality uses that \(\operatorname{ad}_{R'}\) has Hilbert–Schmidt operator norm one. In particular, it does not require \(\mathbb E_Q(R')\) to commute with \(B\).

Round \(A_0\) spectrally at \(1/2\), taking \(R=\mathbf1_{[1/2,1]}(A_0)\in\mathcal A_Q\). Conditional expectation, the fact that \(R\) is a spectral projection of \(A_0\), and the scalar inequality \(\min(t,1-t)\le2t(1-t)\) yield

\[
\begin{aligned}
\|R'-R\|_{\mathrm{HS}}^2
&=\operatorname{Tr}\bigl(A_0(I-R)+(I-A_0)R\bigr)\\
&=\operatorname{Tr}\min(A_0,I-A_0)
\le2e^2\le\frac{2d_1^2}{G}.
\end{aligned}
\tag{8}
\]

If the right side is less than one, \(R\) and \(R'\) have the same rank: the squared Hilbert–Schmidt distance of two projections is at least their rank difference in absolute value. In particular, if \(R'=Q'\) has rank \(k<n\), the rounded projection cannot include \(P\), and its rank forces it to be the entire small projector \(Q\). Hence

\[
\operatorname{rank}Q'=k,\quad[B'_I,Q']=0,\quad d_1<\sqrt{G/2}
\quad\Longrightarrow\quad
\|Q'-Q\|_{\mathrm{HS}}\le\frac{\sqrt2\,d_1}{\sqrt G}.
\tag{9}
\]

## Uniform conjugation estimate

Let \(Y\) be a true normal in (3), put \(\rho=\|Y\|<r_G\), and consider \(B'\in\mathcal R_k\), \(B'\ne B\). Choose any commuting rank-\(k\) projector \(Q'\) of \(B'\). First suppose \(d_1\le2\rho\), so (9) applies. Define

\[
\begin{gathered}
M=Q'Q+(I-Q')(I-Q),\qquad A_1=M^*M,\qquad U=MA_1^{-1/2},\\
M-I=(Q'-Q)(2Q-I),\qquad
[B_I,M]=[B_I,Q'](2Q-I),\\
\delta:=\|M-I\|_{\mathrm{op}}
\le\frac{\sqrt2\,d_1}{\sqrt G}<0.03,\qquad
\|[B,M]\|\le d_1.
\end{gathered}
\tag{10}
\]

Here \(\|[B,T]\|^2=\sum_I\|[B_I,T]\|_{\mathrm{HS}}^2\). The identities in the second line make both estimates independent of \(\|B\|\). Since \(M\) intertwines the two flags and is a contraction, its polar unitary obeys

\[
\begin{gathered}
UQU^*=Q',\qquad A_1\ge(1-\delta)^2I,\qquad
\|U-I\|_{\mathrm{op}}\le2\delta,\\
\|[B,U]\|
\le d_1\bigl((1-\delta)^{-1}+(1-\delta)^{-3}\bigr)<3.01d_1.
\end{gathered}
\tag{11}
\]

For the last line, apply the divided-difference inequality \(\|[B,A_1^{-1/2}]\|\le\tfrac12(1-\delta)^{-3}\|[B,A_1]\|\), together with \(\|[B,A_1]\|\le2\|[B,M]\|\), and the product rule. The numerical constant retains the more generous bound used in [the three-block conjugation estimate, (20)–(25)](three-block-inertia-rounding26.md#uniform-conjugation-remainder).

Let \(K=-i\log U\), with the small principal logarithm. The phase-angle estimate and norm-convergent logarithm series imply

\[
\begin{gathered}
U=e^{iK},\qquad
\|K\|_{\mathrm{op}}\le2\arcsin\delta\le\frac{3d_1}{\sqrt G},\\
\|[B,K]\|
\le\frac{\|[B,U]\|}{1-\|U-I\|_{\mathrm{op}}}<4d_1,\qquad
H:=U^*B'U-B\text{ is block diagonal},\qquad\|H\|<5d_1.
\end{gathered}
\tag{12}
\]

The logarithm need not be cross-block; normality in (3) kills every infinitesimal conjugation direction. No scalar subtraction is needed: \(U(N)\) and \(SU(N)\) have the same conjugation orbits, and all subsequent bounds use the original principal logarithm \(K\).

Set \(v=i[K,B]\). Expanding \(B'=e^{iK}(B+H)e^{-iK}\) to first order, and using the first commutator with \(B\) to estimate the integral remainder, gives

\[
\begin{gathered}
D_1=H+v+\mathcal E,\qquad
\|\mathcal E\|
\le\|K\|_{\mathrm{op}}\|v\|+2\|K\|_{\mathrm{op}}\|H\|
\le\frac{42d_1^2}{\sqrt G},\\
|\langle Y,D_1\rangle|\le\frac{42\rho}{\sqrt G}d_1^2,\qquad
\|B+Y-B'\|^2\ge\rho^2+
\left(1-\frac{84\rho}{\sqrt G}\right)d_1^2.
\end{gathered}
\tag{13}
\]

The first line uses \(\|v\|<4d_1\), and the second uses \(\langle Y,H\rangle=\langle Y,v\rangle=0\). The coefficient in parentheses is positive. If instead \(d_1>2\rho\), the triangle inequality gives \(\|B+Y-B'\|\ge d_1-\rho>\rho\). Thus \(B\) is uniquely nearest in all of \(\mathcal R_k\), including singular competitors and competitors whose large block is not strongly gapped.

## Smooth coarse branch

For a fixed flag, arbitrary traceless block-diagonal tuple variations are allowed; the strict gap conditions are open. Conjugating the flag gives the other tangent summand in (3). Equivalently, the local parametrization is the associated bundle over the rank-\(k\) Grassmannian with this open block-diagonal fiber. Its derivative is injective because of the cross gap, and uniqueness of the coarse flag makes its parametrization globally injective.

There are no additional nearby branches of \(\mathcal R_k\). Indeed, for every sufficiently close \(B'\in\mathcal R_k\), (9)–(12) align any commuting rank-\(k\) flag by a unitary near the identity, and \(U^*B'U=B+H\) with \(H\) small. Singular-value perturbation by \(H\) preserves positive large and cross gaps, and preserves the strict \(G\) inequalities when \(B'\) is sufficiently close to a fixed \(B\in\Gamma_{k,G}\). The local associated-bundle chart therefore represents the full nearby locus. This proves embeddedness, not just immersion. Internal eigenvalue crossings or a change in \(\operatorname{Comm}(D)\) introduce no singularity of this coarse manifold.

For a smooth curve \(B(t)\) in this branch with \(B(0)=B\), the chord bound in (13), divided by \(t^2\) and sent to zero, gives

\[
|\langle Y,B''(0)\rangle|
\le\frac{84\|Y\|}{\sqrt G}\|B'(0)\|^2,
\qquad
\|S_Y\|\le\frac{84\|Y\|}{\sqrt G}.
\tag{14}
\]

One may first take a sufficiently small multiple of a given normal direction to apply (13), then use homogeneity. In the normal-connection splitting, the differential of \((B,Y)\mapsto B+Y\) is \((v,z)\mapsto (I-S_Y)v+z\). Equation (14) makes it invertible throughout (4). Fixed-rank global injectivity follows from the nearest-point property: two representations of the same point would supply two nearest points in the same closed locus \(\mathcal R_k\).

## Separation of small ranks

Let \(B\in\Gamma_{k,G}\) and \(B'\in\Gamma_{j,G}\), with large ranks \(n=N-k>N/2\) and \(n'=N-j>N/2\). Suppose \(\|B'-B\|<\sqrt{G/2}\). Apply (7)–(8) to the **large** commuting projector \(P'\) of \(B'\), using the coarse algebra at \(B\). Its rounded projection \(R\in\mathcal A_Q\) has rank \(n'\). It cannot be supported entirely in the small rank-\(k\) block, so it must include \(P\). Therefore \(n'\ge n\). Reversing the roles gives \(n\ge n'\), hence

\[
\|B'-B\|<\sqrt{G/2}\quad\Longrightarrow\quad j=k.
\tag{15}
\]

This proves (5). Since \(2r_G<\sqrt{G/2}\), the images of all distinct-rank bundles in (4) are disjoint. Together with the preceding fixed-rank argument, this proves the claimed global diffeomorphism and canonical rank function. Gauge equivariance follows from uniqueness and invariance of the defining metric and gaps.

The union assertion has an essential qualification. If \(D\) itself splits, its base \(B\) belongs to reducible loci of smaller ranks too, whose complementary large block can be reducible and therefore fails (2). Such loci can be closer to \(B+Y\) than the coarse rank-\(k\) base. Equations (4)–(15) do not identify \(B\) as a nearest point in the unrestricted union \(\bigcup_j\mathcal R_j\). They give the fixed-rank nearest point and the disjoint union of **strong-base** tubes that the radial construction needs.

## Actual weak-region radius

Suppose the original tuple \(X=B+Y\) also satisfies a separated low spectral band

\[
\lambda_\ell(\mathcal I_X)\le\varepsilon,
\qquad\lambda_{\ell+1}(\mathcal I_X)\ge g>0,
\qquad\rho^2=\|Y\|^2\le g/8.
\tag{16}
\]

No classification of the \(\ell\)-dimensional low space is assumed. The unit relative scalar for the coarse flag is

\[
\begin{gathered}
t_0=\sqrt{\frac n{Nk}}\,Q-\sqrt{\frac k{Nn}}\,P,
\qquad\|t_0\|_{\mathrm{HS}}=1,
\qquad[B_I,t_0]=0,\\
\mathcal I_Xt_0=\mathcal I_Yt_0,
\qquad E_0:=\langle t_0,\mathcal I_Xt_0\rangle=\frac N{nk}\rho^2.
\end{gathered}
\tag{17}
\]

The operator identity follows by expanding \(\mathcal I_{B+Y}t_0\). The only possible mixed term is \(\sum_I[B_I,[Y_I,t_0]]\), which vanishes by Jacobi, \([B_I,t_0]=0\), and \(\sum_I[B_I,Y_I]=0\). The energy identity uses the squared scalar gap \(N/(nk)\).

On the actual low spectral space, \(\mathcal I_X\le\varepsilon\), while on its orthogonal complement \(\mathcal I_X\le\mathcal I_X^2/g\). Since \(\|\mathcal I_Y\|\le4\rho^2\),

\[
\begin{gathered}
E_0\le\varepsilon+\frac1g\|\mathcal I_Xt_0\|_{\mathrm{HS}}^2
=\varepsilon+\frac1g\|\mathcal I_Yt_0\|_{\mathrm{HS}}^2
\le\varepsilon+\frac{4\rho^2}{g}E_0,\\
\boxed{\displaystyle\rho^2\le\frac{2nk}{N}\varepsilon\le2k\varepsilon.}
\end{gathered}
\tag{18}
\]

This is the same radius improvement proved in [the rounding source, (23)–(25)](fixed-weak-coarse-rounding37.md#radius-in-terms-of-the-actual-small-rank), recorded here to specify the input to radial transfer.

For the endpoint of that source, \(n\ge3N/4\), the large and cross gaps exceed \(g/2\), and its preliminary radius obeys \(\rho^2/g\le A_\ell\delta_\ell\le2^{-94}\). Therefore it lies far inside the canonical tube with \(G=g/2\):

\[
\begin{gathered}
X=B+Y\in\mathcal U_{g/2},\qquad
\rho\le2^{-47}\sqrt g<\frac{\sqrt{g/2}}{100},\\
1\le k\le B_\ell K,\qquad
\rho^2\le2k\varepsilon.
\end{gathered}
\tag{19}
\]

The normal endpoint and its small rank are consequently unique among all strong coarse representations in this common cone, even though the rounding proof only needed existence. The rank label is locally constant on the containing open set \(\mathcal U_{g/2}\). Piecewise radial transport by that label needs no additional rank partition or IMS localization.

The last statement concerns states already in the ordinary Dirichlet form domain of a suitable source region inside this tube. It does not justify sharply conditioning an arbitrary ambient \(H^1\) state on a spectral event. The physical domain passage below uses the actual localization supplied by the intended application and introduces no extra discontinuous rank cutoff.


## Complete physical normal form

The remainder uses only the cross gap once the canonical coarse chart above has been established. In particular, the small tuple \(D\) may be reducible and may have arbitrarily small internal inertia eigenvalues. Write \(\mathcal B_k=\Gamma_{k,G}\) and \(d_\perp\) for its real normal dimension, to distinguish that dimension from the small tuple. In a fixed two-block frame let \(L\) be the full trace-constrained block-diagonal tuple space and let \(\mathfrak m\) be the real anti-Hermitian cross-generator space. With \(O_ZK=([K,Z_I])_I\),

\[
\begin{gathered}
T_B\mathcal B_k=L\oplus O_B\mathfrak m,\qquad
N_B\mathcal B_k=\{Y\text{ cross}:\ O_B^*Y=0\},\\
\Gamma=O_B^*O_B|_{\mathfrak m}\ge GI,\qquad
\mathcal R=\operatorname{Tr}_{\mathfrak m}\Gamma^{-1}
\le\frac{2nk}{G},\qquad d_\perp=16nk .
\end{gathered}
\tag{20}
\]

All block-diagonal variations are retained, including every variation of the small tuple. For cross \(Y\) and cross \(K\), the commutator \(O_YK\) is block-diagonal. It follows that \(O_B^*O_Y=0\). Thus the complete shape and normal Jacobian are exactly the two-block formulas

\[
\begin{gathered}
S_Y=
\begin{pmatrix}
0&-O_Y\Gamma^{-1/2}\\
-\Gamma^{-1/2}O_Y^*&0
\end{pmatrix},\qquad
\|S_Y\|\le\frac{2|Y|}{\sqrt G},\qquad
\operatorname{Tr}S_Z^2\le\frac{4N}{G}|Z|^2,\qquad
\operatorname{Tr}S_Z=0,\\
\mathsf A_Y=I-S_Y,\qquad
P_Y=\Gamma-O_Y^*O_Y,\qquad
J(Y)=\det\mathsf A_Y
=\frac{\det_{\mathbb R}P_Y}{\det_{\mathbb R}\Gamma},\qquad
\ell(Y)=\log J(Y).
\end{gathered}
\tag{21}
\]

The first tangent factor in (21) is the complete space \(L\); no internal directions of the small block are omitted. The shape follows by differentiating the mixed block and cross-orbit parametrization. Its two diagonal blocks vanish by block parity. The Hilbert--Schmidt estimate uses the full color completeness relation, \(\|O_Z\|_{\rm HS}^2\le2N|Z|^2\). The relative central circle gives a second verification of minimality: it fixes \(B\), acts nontrivially on every cross normal vector, and therefore fixes no possible mean-curvature vector.

For the following physical estimates restrict source and image to \(|Y|<\sqrt G/128\). This lies inside the established canonical tube. Put \(s_0=1/64\), so that \(\|S_Y\|<s_0\) and \(P_Y\ge\Gamma/2\). The [cap-free trace contraction](radial-charge-transfer29.md#normal-jacobian) gives the free and actual horizontal derivatives

\[
\begin{gathered}
d_B\ell[H]
=2\operatorname{Tr}\bigl((P_Y^{-1}-\Gamma^{-1})O_H^*O_B\bigr),
\qquad
d_Y\ell[Z]=-2\operatorname{Tr}(P_Y^{-1}O_Z^*O_Y),\\
\|d_B\ell\|\le36\sqrt{N\mathcal R},\qquad
\|d_Y\ell\|\le48\frac{|Y|}{\sqrt G}\sqrt{N\mathcal R},\\
\widehat Y'=O_B\Gamma^{-1}O_Y^*H,\qquad
|\widehat Y'|\le\frac{2|Y|}{\sqrt G}|H|,\\
|\nabla^h\ell|
\le\left(36+\frac{96|Y|^2}{G}\right)\sqrt{N\mathcal R}
\le37\sqrt{N\mathcal R},\qquad
|\nabla^h\ell|^2\le C\frac{Nnk}{G}.
\end{gathered}
\tag{22}
\]

Here the free derivatives hold the block splitting fixed and temporarily allow arbitrary cross \(Y\). To recall why their constants have no hidden internal gap or base norm, if \(\|V\Gamma^{-1/2}\|\le v\), the complete functional \(Z\mapsto2\operatorname{Tr}(P_Y^{-1}O_Z^*V)\) has norm at most \(24v\sqrt{N\mathcal R}\); the corresponding \(\Gamma^{-1}\) functional has constant twelve for \(V=O_B\). Indeed, with \(K_l=P_Y^{-1/2}e_l\) and \(V_l=VP_Y^{-1/2}e_l\), the two rows obey \(\sum_l\|K_l\|^2\le2\mathcal R\) and \(\sum_l|V_l\rangle\langle V_l|\le2v^2I\). Matrix completeness and row--column Cauchy--Schwarz bound the representing commutator sum. Applying this once with \(V=O_B\), and once with \(V=-O_Y\), gives the first two lines of (22).

For the moving-normal formula, differentiate \(O_B^*Y=0\) along a block variation and use normal parallel transport. In the moving two-block frame the orbit term is block-diagonal, and cancels the corresponding mixed shape term. The surviving cross derivative is exactly \(\widehat Y'\) in (22). This proves the bound for one complete horizontal functional; it is not a separate estimate summed over all block variations. These are the [gap-explicit physical bounds, (8)--(10)](shrinking-gap-charge-heat31.md#explicit-normal-geometry), now with their cross-gap hypothesis isolated.

Linearity and minimality of the shape give

\[
\begin{gathered}
\Delta_Y\ell=-\sum_{\alpha=1}^{d_\perp}
\operatorname{Tr}(\mathsf A_Y^{-1}S_\alpha
\mathsf A_Y^{-1}S_\alpha),\qquad
|\Delta_Y\ell|
\le\frac{4Nd_\perp}{G(1-s_0)^2},\\
|\nabla_Y\ell|^2
\le\frac{16N^2|Y|^2}{G^2(1-s_0)^2},\qquad
V_J=\frac{\Delta_Y\ell}{4N}
+\frac{|\nabla_Y\ell|^2}{8N},\\
|V_J|\le C\left(\frac{d_\perp}{G}
+\frac{N|Y|^2}{G^2}\right)
\le C\frac{nk}{G}.
\end{gathered}
\tag{23}
\]

The final inequality uses the displayed cone and \(nk\ge N-1\). Flatten only the normal density, \(u=J^{1/2}\psi\), and keep the induced base measure. In the fixed Cartesian full-Fock and external-carrier frame, the complete original kinetic form is

\[
\begin{gathered}
T[\psi]=T_v[u]+T_h[u]+\int V_J|u|^2,\qquad
T_v[u]=\frac1{2N}\int|\nabla_Yu|^2,\\
T_h[u]=\frac1{2N}\int
\left|\mathsf A_Y^{-1}
\left(\mathcal Hu-\tfrac12\nabla^h\ell\,u\right)\right|^2,
\qquad
T_v[u]+T_h[u]\le T[\psi]+C\frac{nk}{G}\|\psi\|^2.
\end{gathered}
\tag{24}
\]

All integrals use \(d\operatorname{vol}_{\mathcal B_k}\,dY\) and retain every coefficient vector. No base density is flattened, and no fermion or carrier component is discarded.

## Radial map and retained centrifugal decrease

Let \(a>0\), \(R>0\), and suppose \(R+a<\sqrt G/128\). Let \(\Omega\) be any invariant open source in \(|Y|<R\), with its ordinary Dirichlet domain \(H_0^1(\Omega;\mathscr F_N\otimes E)\) restricted to the required gauge invariants. No zero condition is imposed at the normal origin. Set \(r=|Y|\) and define

\[
\begin{gathered}
\Phi_a(Y)=(r+a)Y/r,\qquad
J_a^{\rm rad}(Y)=(1+a/r)^{d_\perp-1},\qquad
|\Phi_a(Y)-Y|=a,\\
(\mathcal U_au)(B,\Phi_a(Y))
=(J_a^{\rm rad}(Y))^{-1/2}u(B,Y),\\
(U_a\psi)(B+\Phi_a(Y))
=J(\Phi_a(Y))^{-1/2}
(J_a^{\rm rad}(Y))^{-1/2}
J(Y)^{1/2}\psi(B+Y).
\end{gathered}
\tag{25}
\]

The function is extended by zero outside the transported source. This is an exact physical half-density isometry. The map is intrinsic on the full cross normal fiber and preserves the base and its rank. It intertwines the gauge action and acts componentwise on the original full coefficient fiber.

For a compact test away from \(r=0\), put \(v=r^{(d_\perp-1)/2}u\), \(c_d=(d-1)(d-3)/4\), and \(f_a(r)=r^{-2}-(r+a)^{-2}\). With the base and sphere measures understood,

\[
\begin{gathered}
T_v[u]=\frac1{2N}\int
\left[|\partial_rv|^2+
r^{-2}\bigl(|\nabla_\omega v|^2+c_{d_\perp}|v|^2\bigr)\right],\\
T_v[\mathcal U_au]-T_v[u]
=-\frac1{2N}\int f_a(r)
\bigl(|\nabla_\omega v|^2+c_{d_\perp}|v|^2\bigr)
\le-\mathcal G_a[u],\\
\mathcal G_a[u]
:=\frac{c_{d_\perp}}{2N}
\int f_a(|Y|)|u(B,Y)|^2\,dY\,d\operatorname{vol}_{\mathcal B_k}.
\end{gathered}
\tag{26}
\]

This identity retains every angular derivative. Its scalar gain is nonnegative, without a radial-invariance assumption on the state. If additionally \(R\le a\), then

\[
\begin{gathered}
c_{d_\perp}\ge\frac{d_\perp^2}{8},\qquad
f_a(r)\ge\frac3{4r^2}\quad(0<r<R\le a),\qquad
d_\perp=16nk\ge8Nk,\\
\mathcal G_a[u]\ge\frac{3d_\perp^2}{64N}
\int\frac{|u|^2}{r^2}
\ge\frac{3Nk^2}{R^2}\|\psi\|^2 .
\end{gathered}
\tag{27}
\]

Every metric normal connection acts by orthogonal rotations of this one fiber. The radial map and its density commute with all such rotations, even when the small block's commutant changes. Hence

\[
\mathcal H\mathcal U_a=\mathcal U_a\mathcal H,\qquad
\left\|\mathsf A_{\Phi_a(Y)}^{-1}\mathsf A_Y-I\right\|
\le\frac{2a}{\sqrt G(1-s_0)}.
\tag{28}
\]

There is no additional connection commutator to estimate. The second assertion follows directly from the linearity of \(S_Y\), comparing the two inverse tangent metrics together.

Apply (26) only to the vertical term of (24). Compare the two horizontal terms using (22), (28), and Young's inequality with \(0<\eta\le1\). Finally use the two-sided bound (23). This gives

\[
\boxed{\begin{aligned}
T[U_a\psi]-T[\psi]
\le{}&-\mathcal G_a[u]
+C\left(\frac a{\sqrt G}+\eta\right)T[\psi]\\
&+C(1+\eta^{-1})\frac{nk}{G}\|\psi\|^2 .
\end{aligned}}
\tag{29}
\]

In detail, after conjugating by \(\mathcal U_a\), the target horizontal vector is \(\mathsf A_{\Phi_a}^{-1}\mathsf A_Y\) times the source horizontal vector plus the difference of its two logarithmic-density drifts. The latter has squared row norm at most \(CNnk/G\), and therefore physical Young cost \(C(1+\eta^{-1})nk/G\). The positive horizontal source error is bounded by \(C(a/\sqrt G+\eta)(T_v+T_h)\). Replacing this sum by (24) adds only the displayed scalar allowance, since \(a/\sqrt G\) is bounded on the cone. The vertical potential difference costs another \(Cnk/G\). The negative term \(-\mathcal G_a\) keeps coefficient one throughout these steps. In particular, no multiple of the target vertical energy is spent to control a horizontal error.

## Original Hamiltonian

Let \(H_E=T+V+M_m+\mathcal F\) be the original Hamiltonian on any original charged multiplicity space, with the complete fermion fiber and external carrier retained. Write \(R_X^2=\sum_I\operatorname{Tr}X_I^2\). For \(0<a\le1\), the actual displacement \(\Delta=\Phi_a(Y)-Y\) has norm \(a\). The original interaction bounds give

\[
\begin{gathered}
H_E+\frac{32(N^2-1)}{m^2}\ge T+V+\tfrac12M_m,\qquad
M_m=\frac{Nm^2}{2}R_X^2,\\
|V(X+\Delta)-V(X)|
\le3aV(X)+10aNR_X^2+3Na^3,\\
M_m(X+\Delta)-M_m(X)
\le\tfrac12m^2aNR_X^2+m^2Na,\qquad
\|\mathcal F(X+\Delta)-\mathcal F(X)\|
\le\sqrt{32N(N^2-1)}\,a .
\end{gathered}
\tag{30}
\]

These are the full signed multiplication estimates from [the physical Hamiltonian calculation, (13)](shrinking-gap-charge-heat31.md#actual-target-and-hamiltonian). They require no norm cap on either block and no internal gap of the small block. The physical half-density transports their expectations exactly. Combining (29)--(30),

\[
\boxed{\begin{aligned}
H_E[U_a\psi]-H_E[\psi]
\le{}&-\mathcal G_a[u]
+C\left(\frac a{\sqrt G}+\eta\right)T[\psi]
+C_m a(V+NR_X^2)[\psi]\\
&+C_m\left[(1+\eta^{-1})\frac{nk}{G}
+aN^{3/2}\right]\|\psi\|^2 .
\end{aligned}}
\tag{31}
\]

The mass and cubic scalar remainders are included in the last term. The \(a\) interaction allowance remains explicit for arbitrary \(G>0\); it has not been absorbed into \(a/\sqrt G\). Neither a sign assumption on \(H_E\) nor a replacement of its coefficient space is used.

## Uniform low-gap budget

Here is the specialization needed for actual-state applications. Let \(e,F>0\), let \(1\le k<N/2\), and use

\[
\begin{gathered}
G=\frac{F}{4N},\qquad
a_k=R_k=\sqrt{\frac{8ke}{N}},\qquad
\eta_k=\frac{a_k}{\sqrt G},\\
a_k\le1,\qquad 2a_k<\frac{\sqrt G}{128},\\
\lambda_\ell(\mathcal I_X)\le\frac{2e}{N},\qquad
\lambda_{\ell+1}(\mathcal I_X)\ge\frac{F}{2N}
\quad\Longrightarrow\quad
\rho^2\le\frac{4ke}{N}<R_k^2 .
\end{gathered}
\tag{32}
\]

The implication uses the preceding true-normal spectral radius bound within its stated cone; it holds for any allowed spectral index \(\ell\). The inequalities in the second line imply \(\eta_k<1\). For example, for fixed \(A,C_*>0\), the conditions \(k\le C_*Ae\), \(e,F=N^{o(1)}\), \(e\ge1\), and \(F/e^3\to\infty\) ensure all displayed size conditions eventually. No constant below depends on \(A,C_*,e,F,k,N\); these parameters may affect the threshold rank.

The gain in (27) is at least \(3N^2k/(8e)\), which we relax to \(3N^2k/(16e)\). Substitution into (29) yields the uniform form bound

\[
\boxed{\begin{aligned}
T[U_{a_k}\psi]-T[\psi]
\le{}&-\frac3{16}\frac{N^2k}{e}\|\psi\|^2
+C\sqrt{\frac{ke}{F}}\,T[\psi]\\
&+CN^2\left[\frac kF+\frac{\sqrt k}{\sqrt{eF}}\right]\|\psi\|^2 .
\end{aligned}}
\tag{33}
\]

Indeed \((1+\sqrt G/a_k)nk/G\le C N^2[k/F+\sqrt{k}/\sqrt{eF}]\). The additive errors, divided by \(N^2k/e\), are at most \(C[e/F+\sqrt{e/F}]\), uniformly in \(k\ge1\). They therefore consume at most half the displayed gain when this scalar expression is sufficiently small. The geometric scalar allowance retains the universal constant of (29); only the interaction remainder in (31) requires \(m\)-dependent constants. Under that condition, (31) gives

\[
\boxed{\begin{aligned}
H_E[U_{a_k}\psi]-H_E[\psi]
\le{}&-\frac3{32}\frac{N^2k}{e}\|\psi\|^2
+C\sqrt{\frac{ke}{F}}\,T[\psi]\\
&+C_m a_k\left[(V+NR_X^2)[\psi]
+N^{3/2}\|\psi\|^2\right].
\end{aligned}}
\tag{34}
\]

The kinetic and positive-interaction terms in (34) remain state-dependent. They cannot be absorbed into a scalar gain for arbitrary high-energy states. A later actual-Gibbs argument must pay them using actual positive energy moments; the present statement is the complete physical form input for that argument. In particular, \(F/e^3\to\infty\) alone does not control the separate \(N\)-scale interaction cost if the subpolynomial size condition on \(e\) is removed.

## Ordinary domain and canonical union

All preceding identities first hold for compact smooth coefficient-valued tests in an ordinary source open set, away from the normal origin. Since \(d_\perp=16nk>2\), that origin has zero local \(H^1\) capacity. The scalar Hardy inequality controls \(\int r^{-2}|u|^2\), so the nonnegative quantity \(\mathcal G_a[u]\) is finite on the ordinary Dirichlet source domain. Core approximation, the exact isometry, and (29) therefore retain the negative gain upon passage to the ordinary form domain. Equivalently, lower semicontinuity of the nonnegative inverse-square difference gives the same uniform decrease. No positive-radius restriction replaces the original source domain.

The translated radial half-density has zero trace on its inner image boundary \(r'=a\). Compact-base exhaustion preserves the original base boundary, and ambient zero extension gives the ordinary target domain. Gauge averaging respects the invariant source and image, while (30)--(31) extend the construction from kinetic tests to the complete original Hamiltonian form domain. These arguments take place at each fixed rank; no rank-uniform capacity constant or fixed small-block commutant type is required.

The geometry above makes \(k\) locally constant on the disjoint union of the allowed coarse tubes. The radial map preserves its canonical base and its value of \(k\). Its fiber map is injective, and all images remain in the larger canonical union. Consequently maps with different canonical bases or different allowed ranks have disjoint images and assemble into one isometry whenever the parameter \(a_k\) is chosen separately on each rank component. No internal decomposition of \(D\), flag, or matrix-unit frame is selected. Splitting a cutoff only by total rank \(k\) adds no gradient; if such a split is needed for a later entropy argument, it has at most \(\lfloor N/2\rfloor\) labels.

The result proves a physical centrifugal decrease on the established coarse tube, with explicit strong-gap dependence and the original Hamiltonian and coefficient space. It does not establish spectral coverage of that tube or an actual Gibbs probability bound by itself. The shift is not asserted to open a full adjoint inertia gap: internal small-sector weak modes may remain. It also gives no comparison independent of the cross gap: canonical injectivity, the permitted target radius, and the metric and Jacobian bounds still use \(G>0\).


## Verification

The complete [entry](../ENTRY.md) and [problem](../input/problem.md) were reread. The geometric author and the existing geometry reviewer checked the coarse projection rounding, unrestricted fixed-rank nearest-point argument, smooth chart, and separation of strong bases across ranks. A second collaborator independently checked the physical calculation against the complete relevant Jacobian and radial sections of the earlier sources, and derived the retained centrifugal gain. The same focused physical reviewer checked that mechanism, including the ordinary form closure and the explicit scale ratios. The physical author then read the complete geometry before appending the full form argument. Both authors, root, and the actual-state comparison author subsequently read the complete assembled source. The existing geometry reviewer completed the sole [full-source audit](coarse-block-normal-transfer-review37.md), covering all 34 displays, every proof and scope paragraph, the operative geometric and physical dependencies, and the ordinary form-domain passage. No mathematical correction remained. This records shared development and separate verification, without a claim of blind discovery.
