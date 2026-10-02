# Cayley adaptive gauge review

The complete thirty-two-equation [source](cayley-adaptive-gauge.md) passes this independent audit. The full [entry](../ENTRY.md), [problem](../input/problem.md), [normal frame](normal-screen-frame.md), [normal screen moment](normal-screen.md), [adaptive vacuum](adaptive-normal-vacuum.md), [quadratic generator](adaptive-quadratic-generator.md), [harmonic generator](harmonic-adaptive-generator.md), [charged derivative obstruction](adaptive-charged-derivative-obstruction.md), and [expander derivative obstruction](adaptive-expander-derivative-obstruction.md) were read.

The established improvement is a bound for the one actual corner direction that produced the charged obstruction, both with zero spectator and with the specified bounded expander spectator. The globally defined unitary removes that direction's growing passive mean-color coefficient when its scalar anchor matches the low frequency. It preserves the vacuum and oscillator expectation exactly and preserves the existing quartic bound. The source also proves that any one fixed scalar anchor fails on an appropriately rescaled expander family. No summed derivative estimate on the whole base follows.

## Spectral map

For positive \(B\) and fixed \(y>0\), the denominator \(B+iy1\) is invertible. Its rational functional calculus is smooth on the positive cone. Since \(B-iy1\) and \(B+iy1\) commute and are adjoints, direct multiplication proves
\[
O_y(B)^*O_y(B)=1,\qquad
O_y(B)B=BO_y(B).
\tag{1}
\]
Functional calculus commutes with unitary conjugation. Thus the source's (1)–(2) define a globally smooth residual-equivariant factor \(\widetilde B=O_y(B)B\) with \(\widetilde B^*\widetilde B=B^2\).

For the coordinate convention \(U_C\phi(z)=|\det C|\phi(Cz)\), composition reverses the matrix order: \(U_AU_C=U_{CA}\). Consequently \(U_{\widetilde B}=U_BU_{O_y(B)}\), as stated. The normalized isotropic input Gaussian is invariant under \(U_{O_y(B)}\); therefore the squeezed vacuum is exactly unchanged.

After conjugation by \(U_B\), the complete normal oscillator is the vacuum constant plus the two number operators with one-body frequencies \(B^2\) and its conjugate. The passive unitary commutes with those matrices, proving equality of the oscillator expectation for every input vector, before flavor averaging.

For the quartic, the transformed physical coordinate is \(VB^{-1}O_y(B)^*z\). Its operator norm equals that of \(VB^{-1}\). The contraction estimate in normal-screen equations (26)–(28) permits every linear contraction after the original flavor average, so the same upper bound applies. This argument preserves the bound, not the quartic expectation itself.

## Covariant generator

The normal connection is \(\alpha=V^*dV\), and horizontal scalar fiber differentiation is \(d-\mathsf D(\alpha)\). Differentiating \(U_C\), then substituting \(z\mapsto C^{-1}z\), gives
\[
U_C^*\nabla U_C
=d+\mathsf D\bigl((dC)C^{-1}-C\alpha C^{-1}\bigr).
\tag{2}
\]
Expanding \(\nabla C=dC+[\alpha,C]\) proves the source's (3) and (5), with the connection appearing as the unamplified term \(-\alpha\). Substituting \(C=OB\) proves its (4). In particular the derivative of the unitary is included.

At a spectral point, write \(\nabla F=[H,F]\) on the indicated off-diagonal entries, so \(H^*=-H\) and \(H_{ij}=(\nabla F)_{ij}/(b_j^4-b_i^4)\). Covariant functional calculus then gives \(\nabla\widetilde B=[H,\widetilde B]\) on those entries. If \(o_i=O_y(b_i)\), direct multiplication yields
\[
\begin{aligned}
(J_{\widetilde B})_{ij}
&=H_{ij}\left(1-\frac{b_i}{b_j}o_i\overline{o_j}\right),\\
(\operatorname{skew}J_{\widetilde B})_{ij}
&=H_{ij}\left(1-c_{ij}o_i\overline{o_j}\right),\\
(\operatorname{Herm}J_{\widetilde B})_{ij}
&=-H_{ij}s_{ij}o_i\overline{o_j}.
\end{aligned}
\tag{3}
\]
Here \(c_{ij}=(b_i/b_j+b_j/b_i)/2\) and \(s_{ij}=(b_i/b_j-b_j/b_i)/2\). In taking the adjoint, use \(H_{ji}=-\overline{H_{ij}}\). This verifies all three signs and ratios in source (6).

## Growing plane

The matrices in source (7)–(8) are traceless, the corner direction has unit Hilbert–Schmidt norm, and \(\partial p=\{A_9,H_0\}=0\) at \(A_9=0\). Direct squaring gives the displayed cross gap and radial norm. The auxiliary imaginary-coordinate path remains gapped and its exact endpoint frame is
\[
V=\begin{pmatrix}1-UU^*\\-iU^*\end{pmatrix},
\qquad U=L_8G^{-1/2}.
\tag{4}
\]
The sign agrees with the specified path \(L+itJ_9\). On the second orbit column, \(Ue_2=(e_{2,1}+e_{3,3})/\sqrt2=u\), giving \(Vu=-ie_{9,2}\) and \(Vv=v\). The compressed eigenvalues are consequently \(3\) and \(f=(5R^2+4)/2\).

There is also a direct check of the covariant off-diagonal derivative. The extrinsic derivative is \(\nabla V=-LG^{-1}D^*V\), where \(D=J_9H_0\). It gives \(\nabla Vv=0\) and \(\nabla Vu=-iLe_2/(2\sqrt2)\). Since \(p_1=R^2+2\) and \(p_3=4R^2+2\),
\[
\left\langle v,P\nabla Vu\right\rangle
=-\frac i{4}(p_1-p_3)
=\frac{3iR^2}{4}.
\tag{5}
\]
This verifies source (10)–(11) without replacing the normal bundle by a fixed subspace.

With \(x=f^{1/4}\) and fixed \(y=3^{1/4}\), elementary complex division gives
\[
O_y(y)=1,\qquad
O_y(x)=\frac{2xy}{x^2+y^2}
+i\frac{x^2-y^2}{x^2+y^2}
=\frac1c+i\frac sc.
\tag{6}
\]
Hence \(1-cO_y(x)=-is\). The orbit coefficient is \(H_{vu}=ih_R\), with
\[
h_R=-\frac{3R^2}{2(5R^2-2)},\qquad |h_R|\le\frac13
\quad(R\ge2).
\tag{7}
\]
Substitution into (3) gives a real antisymmetric passive matrix with entries \(h_Rs,-h_Rs\), as in source (13).

The change from \((v,u)\) to \((e_{2,1},e_{3,3})\) is real orthogonal. It preserves real antisymmetry and therefore produces no diagonal entry. Its off-diagonal entries join spatial flavor \(2\) to flavor \(3\), so they also disappear under flavor partial trace. Repetition over the spectator index does not change this conclusion. The complete mean-color contribution of the growing plane is exactly zero, not merely bounded.

## Remaining plane

Only orbit columns \(1,2\) enter \(D=J_9H_0\). For each, the diagonal \(p\) maps its two-coordinate support to the same two-coordinate space. The extrinsic formula therefore yields precisely the two planes displayed in the source and no additional matrix elements of \(\nabla F\).

On the first orbit column the eigenvalues and covariant derivative are the stated \(f_1,p_1,id_1\). The relevant spectral-orbit coefficient has the exact simplification
\[
\frac{d_1}{p_1-f_1}
=\frac1{\sqrt2 R\sqrt{R^2+1}}.
\tag{8}
\]
Indeed \(p_1-f_1=R^2(R^2-1)/(R^2+1)\). Thus it is \(O(R^{-2})\), uniformly for \(R\ge2\). The fourth roots of \(f_1\) are bounded above and away from zero, while those of \(p_1\) are \(O(\sqrt R)\); equation (3) makes the entire logarithmic coefficient on this plane \(O(R^{-3/2})\).

For an additional check of the partial trace, let \(z_1=O_y(f_1^{1/4})O_y(p_1^{1/4})^*\), \(c_1=(f_1^{1/4}/p_1^{1/4}+p_1^{1/4}/f_1^{1/4})/2\), and \(h_1=d_1/(p_1-f_1)\). The imaginary symmetric part of the passive off-diagonal entry is \(ih_1(1-c_1\operatorname{Re}z_1)\). After the real basis change in source (14), its two diagonal entries are \(i\epsilon,-i\epsilon\), where
\[
\epsilon
=\frac{2R}{R^2+1}\,
h_1(1-c_1\operatorname{Re}z_1),
\qquad |\epsilon|\le CR^{-5/2}.
\tag{9}
\]
The real antisymmetric part gives no diagonal, and both remaining off-diagonal entries have distinct spatial flavors. Consequently the exact normalized flavor trace from this plane is
\[
\frac1{8q}\operatorname{Tr}_{\rm flavor}
\operatorname{skew}J_{\widetilde B}
=\frac{i\epsilon}{8}
\operatorname{diag}(1,-1,0,\ldots,0).
\tag{10}
\]
The \(q\) identical copies cancel against the normalization. This proves source (15).

## Connection and coefficient size

For the unit direction \(H_0\), the global frame estimate gives \(\|dV[H_0]\|\le12\pi\) and \(\|dV[H_0]\|_{\rm HS}\le12\pi\sqrt q\), since the cross gap is at least one. Multiplication by \(V^*\) cannot enlarge either norm. Normalized flavor partial trace has Hilbert–Schmidt norm \(r^{-1/2}\), with \(r=8q\), so
\[
\left\|\frac1r\operatorname{Tr}_{\rm flavor}\alpha(H_0)\right\|_{\rm HS}
\le \frac{12\pi}{\sqrt8}.
\tag{11}
\]
Combining (10)–(11) with \(M_{\widetilde B}=J_{\widetilde B}-\alpha\) proves the uniform passive mean bound in source (17). There is no hidden amplification by \(B\) in this step.

On the growing plane, \(|h_R|\le1/3\) and \(x/y=O(\sqrt R)\); equation (3) bounds the full logarithmic coefficient by \(C\sqrt R\). On the other plane its norm is \(CR^{-3/2}\). These are orthogonal planes and spectator copies. Adding the bounded connection proves \(\|M_{\widetilde B}\|^2\le CR\).

The anti-Hermitian connection does not contribute to \(S=\operatorname{Herm}M_{\widetilde B}\). Moreover the unitary transformation law in source (4) gives \(S_{\rm new}=O_y(B)S_{\rm old}O_y(B)^*\) exactly. On either plane its off-diagonal magnitude is \(|s_{ij}H_{ij}|\) by (3), independently of the phase. Summing its squared Hilbert–Schmidt norm over the two planes and \(q\) copies gives
\[
D=\operatorname{Tr}S^2\le CqR.
\tag{12}
\]
This proves both parts of source (18), retaining the exact vacuum term.

## Harmonic input estimate

The original clipped carrier has positive and negative bosons on disjoint input flavor sets. Thus every \(Q_{ij}=\sum_fa_{if}b_{jf}\) annihilates it. A common flavor transformation \(g,\overline g\) preserves \(Q_{ij}\), because its two flavor coefficients contract to the identity. The property is preserved under the indicated color coupling and external tensor factors, proving source (19). No harmonic condition on the squeezed state is used.

The harmonic-generator source was full-read. Its estimate also follows directly from the already established quadratic-generator calculation: the mean-Hermitian pair annihilator is a linear combination of the \(Q_{ij}\), so it vanishes. The traceless pair annihilator after flavor averaging costs at most \(raC_{\rm b}/[2(r^2-1)]\); its creator is handled by the exact commutator. The number-preserving mean needs only \(b_K\). Adding the orthogonal output bidegrees gives
\[
D+3aL+2b_KC_{\rm b}
+\frac{3raC_{\rm b}+2ranL+2aL}{r^2-1}.
\tag{13}
\]
For partitions with at most \(r\) rows and \(r\le n/4\), \(C_{\rm b}\ge nL/2\). Formula (13) is at most \(D+2b_KC_{\rm b}+12(a/r)C_{\rm b}\). The stronger mixed-Casimir statement in the harmonic source is unnecessary for the present application.

There is only one derivative coefficient here, so the operator bound \(\|M_{\widetilde B}\|^2\le CR\) supplies both row and column hypotheses with \(a=CR\). Equations (11)–(12) supply \(b_K=C\) and \(D\le CqR\). With \(r=8q\), (13) proves source (20):
\[
\mathbb E_{\rm flavor}
\|\nabla_{H_0}(U_{\widetilde B}\psi)\|^2
\le C\left[qR+\left(1+\frac Rq\right)C_{\rm b}\right]\|\psi\|^2.
\tag{14}
\]
The input is fixed when differentiating. For a varying section its own derivative remains in the product rule. Coupling to the physical fermions introduces no derivative of those factors in this construction, and \(C_{\rm b}\le C_\lambda\) permits the stated substitution.

## Expander extension

The expander source supplies an exact spectator square sum \(d1_q\), \(d>0\), in spatial coordinates \(4,\ldots,7\), and the physically trace-compensated corner and spectator blocks. Their cross operator equals the raw \(A_IZ-ZB_I\), so the already computed normal bundle and compressed precision apply unchanged. The extension uses those algebraic identities and the stated positive spectator gap; it does not require the spectator entries to commute or to be real.

In the main invariant block, the source's exact matrix is \(F=\operatorname{diag}(F_h,3)\otimes1_q\), and
\[
(\nabla F)_{hu}
=-\frac{i}{\sqrt d\,s_0}(F_h-3)e_2\otimes1_q,
\qquad s_0=\sqrt{d+2}.
\tag{15}
\]
Its spectral-orbit coefficient can therefore be chosen as \(H_{hu}=ie_2/(\sqrt d\,s_0)\), including when a high eigenvalue happens to equal \(3\): the corresponding derivative entry vanishes and functional calculus is continuous. Because \(F_h\) is real symmetric, its diagonalization can be chosen real. Applying (6) to its eigenvalues, then transforming back, gives
\[
(\operatorname{skew}J_{\widetilde B})_{hu}
=\frac1{2\sqrt d\,s_0}
\left(\frac Qy-yQ^{-1}\right)e_2\otimes1_q,
\qquad Q=F_h^{1/4}.
\tag{16}
\]
The vector is real, and the \(hh,uu\) derivative blocks vanish. This verifies source (23)–(24) without dividing by a potentially vanishing eigenvalue difference.

The actual main block is therefore a real linear combination of \(vu^*-uv^*\) and \(wu^*-uw^*\). Although the scalar coefficient is real, the isometries can contain complex spectator matrices. Their flavor traces must be checked using their actual supports, not by assuming they are real matrices.

Using the exact definitions of \(a,b,u,v,w\) in source (25), expansion gives
\[
\begin{aligned}
vu^*-uv^*
&=\frac{\sqrt2}{s_0}(va^*-av^*)
+\frac{\sqrt d}{s_0}(vb^*-bv^*),\\
wu^*-uw^*&=ab^*-ba^*.
\end{aligned}
\tag{17}
\]
The \(a,v\) ranges have only spatial coordinates \(2,3\); the \(b\) range has only coordinates \(4,\ldots,7\). Every term involving \(b\) in (17) therefore has zero flavor partial trace. The remaining term \(va^*-av^*\) is the difference of the two cross maps between \(e_{2,1}\otimes1_q\) and \(e_{3,3}\otimes1_q\); it also has zero partial trace. Hence the entire main-block passive mean vanishes exactly.

For the first orbit column, use the expander source's \(t=\sqrt{R^2+d}\), \(g=R^2+d+1\), \(p_1=R^2+2\), \(f_1=(4R^2+3d+2)/g\), and derivative entry \(ia_1\). Direct simplification gives
\[
p_1-f_1=\frac{(R^2-1)(R^2+d)}g,
\qquad
\frac{a_1}{p_1-f_1}=\frac1{\sqrt2\,t\sqrt g}.
\tag{18}
\]
Thus its spectral-orbit coefficient is \(O_d(R^{-2})\). The ratio of its fourth roots is \(O_d(\sqrt R)\), so its logarithmic coefficient is \(O_d(R^{-3/2})\). Its real antisymmetric part again joins disjoint spatial supports. Its imaginary symmetric part contributes to the diagonal flavor trace with factor \(2t/g=O_d(R^{-1})\), proving the remainder \(O_d(R^{-5/2})\).

The high matrix is exactly \(F_h=R^2C_d+\operatorname{diag}(2,(2d+6)/(d+2))\), where the positive \(C_d\) is displayed in the expander source. Hence \(\|Q\|\le C_d\sqrt R\) and \(\|Q^{-1}\|\le C_dR^{-1/2}\) for \(R\ge2\), where \(C_d\) here denotes a scalar bound. The main coefficient has norm \(O_d(\sqrt R)\) and at most \(3q\) dimensions. The remaining coefficient is smaller. Thus \(a\le C_dR\), \(D\le C_dqR\). The normal connection still has the uniform bounds (11), in fact improved by its larger cross gap. Its passive mean is bounded, yielding \(b_K\le C_d\).

Applying the same harmonic input estimate (13) proves source (26). This is the stated fixed-direction estimate for the actual expander family, with both gaps positive. No perturbative approximation in the spectator matrices is used.

## Rank and scope

Use the admissible integer sequence of the charged-obstruction source, with fixed rational \(0<\zeta\le1/64\), \(q=\zeta n\), and even \(n\). Alternatively, integer \(q/n\to\zeta\) gives the same conclusion. Then \(R=\sqrt n\), \(M=n+q\), \(8q\le n/4\), the radial core is \(7n\), and
\[
\frac{C_\lambda}{n^3}\longrightarrow2\zeta^4,
\qquad
\frac Rq\longrightarrow0,
\qquad
\frac{qR}{Mn^2}\longrightarrow0.
\tag{19}
\]
Dividing (14) by \(2Mn^2\), using the actual kinetic coefficient \(1/(2M)\), proves source (22) with an absolute constant times \(\zeta^4\). The estimate is uniform over unit vectors in the stated clipped carrier.

The same limits, applied to source (26), prove the matched expander-family version with a constant depending on fixed \(d>0\). The smooth global map is a valid new covariance-preserving isometry; it does not merely rename an unchanged section while ignoring a derivative. The source correctly distinguishes the global definition of that map from the single-direction family estimate. No control of all corner variations, general expander backgrounds, normal-tube support, tube measure, interacting energy, full Gibbs trace, or the prescribed low-temperature limit is proved by this calculation.

## Finite check

The maintained [full matrix check](check-cayley-adaptive-gauge.py) was written and run independently of the reduced-block calculation. It constructs the complete rectangular orbit column, the exact Kato frame, the compressed \(F\), and the complete covariant derivative \(\nabla F\). It then computes the Fréchet derivative of the complex scalar function
\[
h(b)=ib\,\frac{b-iy}{b+iy}
=ib+\frac{2yb}{b+iy},
\qquad
h^{[1]}(b_i,b_j)
=i\left(1+\frac{2y^2}{(b_i+iy)(b_j+iy)}\right),
\tag{20}
\]
multiplied by the stable quarter-root divided difference. Formula (20) is continuous on the diagonal and includes the derivative of the Cayley phase.

The independent exact target for the mean uses the transformed imaginary symmetric coefficient. For \(c=(x/y_1+y_1/x)/2\) and \(\eta(b)=(b^2-y^2)/(b^2+y^2)\), elementary complex division gives
\[
1-c\operatorname{Re}\bigl(O_y(x)O_y(y_1)^*\bigr)
=(1-c)\eta(x)\eta(y_1).
\tag{21}
\]
Thus the new diagonal remainder is the old positive-squeeze remainder times \(\eta(x)\eta(y_1)\). For the original scale \(1\), the main block has exactly zero mean and the remainder is the whole target. For the rescaled family below, the target also includes its transformed main coefficient. The check compares the entire color matrix with that target, rather than only one difference of diagonal entries. It separately projects out the full main block and verifies its predicted flavor mean.

Running \(\texttt{uv run research/bfss-low-temperature-energy/work/check-cayley-adaptive-gauge.py}\) passed all thirty cases: corner rank \(6\), zero spectator at \(q=1\), noncommuting spectators at \(q=2,3\) with \(\varepsilon=0.3,1\), amplitudes \(R=2,7,31\), and off-diagonal corner scales \(\sigma=1,2\). The Cayley anchor remains \(3^{1/4}\) in every case. The maximum full-mean error was \(3.959\cdot10^{-15}\); the maximum main-block mean error was \(3.877\cdot10^{-15}\); the maximum vacuum-trace difference was \(3.553\cdot10^{-15}\). The sampled nonzero adjoint gaps were positive. Scale \(1\) has zero main mean; the scale-\(2\) cases retain the predicted nonzero mean.

The script also verifies physical scalar trace compensation, frame isometry and normality, covariance preservation, and \(S_{\rm new}=O_y(B)S_{\rm old}O_y(B)^*\). These finite tests concern the covariant coordinate coefficient \(J\). They do not compute the Kato connection \(\alpha\), prove uniform expander existence, or test a Fock or full tube derivative; those portions of the stated theorem use the analytic estimates above.

## Fixed anchor audit

Rescale both off-diagonal corner matrices by fixed \(\sigma>0\), keeping the actual derivative \(H_0\). The corner square has diagonal entries \(R^2+\sigma^2,2\sigma^2,4R^2+\sigma^2,R^2,1,\ldots,1\). Thus its low precision eigenvalue is \(m_\sigma=1+2\sigma^2\), while \(s_\sigma^2=d+2\sigma^2\). The second orbit column becomes \(\sqrt2\sigma a+\sqrt d\,b\). Taking its orthogonal complement gives the \(u,w\) displayed after source (27). Direct compression then yields exactly the matrix \(F_{h,\sigma}\) in that equation.

The extrinsic normal derivative still equals \(-iu/(\sqrt2s_\sigma)\) on \(u\). Its \(v,w\) contractions therefore give
\[
(\nabla F)_{hu}
=-\frac{i\sigma}{\sqrt d\,s_\sigma}
(F_{h,\sigma}-m_\sigma)e_2\otimes1_q.
\tag{22}
\]
In particular the spectral-orbit coefficient is \(i\sigma e_2/(\sqrt d\,s_\sigma)\), including its factor \(\sigma\). The leading matrix \(C_{d,\sigma}\) has determinant \(4d/s_\sigma^2>0\). These computations prove source (27)–(28).

Write \(z_\sigma=m_\sigma^{1/4}\) and \(Q_\sigma=F_{h,\sigma}^{1/4}\). Let \(k_\sigma^{(y)}\) denote the real vector giving the imaginary symmetric part of the new high-low passive block. Identity (21), now with low endpoint \(z_\sigma\), proves the exact matrix formula
\[
k_\sigma^{(y)}
=-\frac{\sigma}{2\sqrt d\,s_\sigma}
\left(\frac{Q_\sigma}{z_\sigma}
+z_\sigma Q_\sigma^{-1}-2\right)
\eta_y(Q_\sigma)\eta_y(z_\sigma)e_2.
\tag{23}
\]
All matrix functions commute. Since \(R^{-2}F_{h,\sigma}\to C_{d,\sigma}>0\), one has \(R^{-1/2}Q_\sigma\to C_{d,\sigma}^{1/4}\), \(Q_\sigma^{-1}=O(R^{-1/2})\), and \(\eta_y(Q_\sigma)\to1\). This independently verifies source (29) and its claimed surviving factor.

To audit the flavor coefficient, put \(a_0=\sqrt2\sigma/s_\sigma\), \(b_0=\sqrt d/s_\sigma\). The flavor traces of the two imaginary symmetric wedges are
\[
\begin{aligned}
\frac1q\operatorname{Tr}_{\rm flavor}(vu^*+uv^*)
&=a_0\operatorname{diag}(1,0,-1,0,\ldots),\\
\frac1q\operatorname{Tr}_{\rm flavor}(wu^*+uw^*)
&=a_0b_0\operatorname{diag}(1,-2,1,0,\ldots).
\end{aligned}
\tag{24}
\]
The real antisymmetric wedges have zero trace by their disjoint spatial supports, exactly as before. The second line of (24) cancels in the difference of colors \(1\) and \(3\). The first contributes \(2a_0\) per spectator copy; the final normalized trace divides by \(8q\). Combining (23)–(24) yields precisely \(\gamma_{d,\sigma}\eta_y(z_\sigma)\) in source (30). Its stated \(\kappa_{d,\sigma}\) is positive because the positive fourth root of \(C_{d,\sigma}\) has a negative off-diagonal entry.

For the remaining first orbit column, use \(t^2=R^2+d\), \(g=t^2+\sigma^2\), \(p_1=R^2+\sigma^2+1\), and
\[
f_1=\frac{\sigma^2p_1+t^2m_\sigma}{g},
\qquad
(\nabla F)_{v_1u_1}
=\frac{i\sigma t(R^2-\sigma^2)}{\sqrt2\,g^{3/2}},
\qquad
\frac{(\nabla F)_{v_1u_1}/i}{p_1-f_1}
=\frac{\sigma}{\sqrt2\,t\sqrt g}.
\tag{25}
\]
The last identity extends by continuity when \(R=\sigma\). Its diagonal flavor factor is \(2\sigma t/g\), with both \(\sigma\) factors retained. Consequently the remainder is \(O_{d,\sigma}(R^{-5/2})\) for every fixed anchor. This is smaller than the main asymptotic in (30).

The exact cross gap is bounded below by \(\min(1+d,2\sigma^2+d)\); the unchanged spectator commutator gap is \(2d(1-\rho)\). Squaring the corner tuple gives \(6R^2+n-4+4\sigma^2\). This verifies source (31), including the fixed-core property at \(R=\sqrt n\).

On the original condensate carrier, all pair terms have zero expectation by bidegree. Its averaged passive expectation is \(-i\ell\mu_{d,\sigma,y}(R)\). The connection changes this expectation by at most \(2\ell\|\alpha\|\), with the latter norm bounded at the fixed cross gap. Hence the direct Cauchy and Jensen lower bound is
\[
\mathbb E_{\rm flavor}
\|\nabla_{H_0}(U_{\widetilde B}\psi_{\ell,g})\|^2
\ge
\ell^2\bigl(|\mu_{d,\sigma,y}(R)|-2\|\alpha\|\bigr)_+^2.
\tag{26}
\]
The absolute value is needed because \(\eta_y(z_\sigma)\) can be negative. Inserting \(R=\sqrt n\), \(\ell/n^{3/2}\to\zeta^2\), and \(M/n\to1+\zeta\) proves exactly source (32), including the factor \(1/[2(1+\zeta)]\) and the square of \(\eta_y(z_\sigma)\).

Every fixed anchor \(y\) misses some fixed \(\sigma\), so the resulting strictly positive constant disproves a uniform derivative estimate for that fixed-anchor family. In fact \(\sigma\in\{1,2\}\) suffices: the two low roots differ, both cross gaps are at least \(1+d\), and both corner radii are at most \(9n\) for \(n\ge6\). Thus the failed uniform estimate can be tested with common core and gap constants.

All source equations (1)–(32) pass. The positive matched-anchor statement and the negative fixed-anchor statement concern the same actual isometries and kinetic normalization. They neither contradict each other nor settle an adaptive anchor, a different spectral phase, a flavor-mixing unitary, or the full BFSS recovery problem.
