# Corner Yukawa twirl

The complete [transport task](joint-pin-corner-transport-task18.md), [entry](../ENTRY.md), and [problem](../input/problem.md) were read, together with the relevant normalization and instrument proofs. This note derives the undilated corner twirl, its exact scalar and four-fermion variance, and an actual-ensemble separation bound. The bound is \(O_k(N)\), which is insufficient for the requested summable adjacent allowance. A finite-channel estimate reduces the missing improvement to an explicit four-fermion contraction in the original Gibbs state, with only an \(O_k(1)\) change in separation cost. The complete [independent separation check](joint-yukawa-separation-check18.md) gives the same normalization, variance, and finite-channel conclusions. No original charge law, variance-preservation assertion, or relative-entropy triangle inequality is used.

## Undilated normalization

Fix \(N>n\ge2\), \(k=N-n\), and write
\[
d=N^2-1,\qquad d_n=n^2-1,\qquad
b=d-d_n=k(N+n),\qquad
\alpha=d_n/d,\qquad x=n/N,\qquad
a=x\alpha=\frac{nd_n}{Nd}.
\tag{1}
\]
Thus \(0<a<1\). The letter \(a\) without an index is the twirl coefficient; superscript color indices below are summed. The prescribed conventions are
\[
\begin{gathered}
\operatorname{Tr}(t^at^b)=\delta_{ab},\qquad
[t^a,t^b]=if^{abc}t^c,\qquad
\sum_{b,c}f^{abc}f^{a'bc}=2N\delta_{aa'},\\
\{\psi_\alpha^a,\psi_\beta^b\}=\delta_{ab}\delta_{\alpha\beta},\qquad
F=\frac i2 f^{abc}\Gamma^I_{\alpha\beta}
x_I^a\psi_\alpha^b\psi_\beta^c,\qquad
R^2=\sum_{I,a}(x_I^a)^2.
\end{gathered}
\tag{2}
\]
In particular the Yukawa polynomial has no extra rank-dependent prefactor. This is the normalization checked in [interacting rank control](../work/interacting-rank-control.md), equation (14), and the [physical Yukawa instrument](../work/pinned-yukawa-instrument.md).

Let \(A=\mathfrak{su}(n)\) be a complete corner and \(P_A\) its orthogonal color projection. For a simultaneously rotated corner \(A_U\), let
\[
T_U=P_{A_U}^{\otimes3}f,\qquad
F_{A,U}=\frac i2(T_U)_{abc}\Gamma^I_{\alpha\beta}
x_I^a\psi_\alpha^b\psi_\beta^c,\qquad
F_{R,U}=F-F_{A,U}.
\tag{3}
\]
This is the ambient undilated corner operator. The complement \(F_{R,U}\) contains every mixed and deleted term. It acts on corner modes as well as boundary modes.

The tensor \(T_U\) is fully alternating. The invariant alternating three-tensor of \(\mathfrak{su}(N)\) is proportional to \(f\); the coefficient can also be read from the unique invariant map \(\Lambda^2\mathfrak{su}(N)\to\mathfrak{su}(N)\). Subalgebra closure and the trace-normalized rank-\(n\) Casimir give
\[
\begin{gathered}
\|f\|^2=2Nd,\qquad
\|T_U\|^2=\langle T_U,f\rangle=2nd_n,\\
\mathbb E_U T_U=af,\qquad
\boxed{\mathbb E_U F_{A,U}=aF},\qquad
\mathbb E_U F_{R,U}=(1-a)F.
\end{gathered}
\tag{4}
\]
These are identities of multiplication operators on the ambient space. Natural corner dilation sends the rank-\(n\) bosonic argument to \(x^{-1/2}X_A\), so its Yukawa term is \(x^{-1/2}F_A\). Its twirled coefficient is consequently \(\alpha\sqrt x\), rather than the coefficient \(a=\alpha x\) of the undilated operator.

## Exact variance and physical compression

Define the positive invariant multiplication operator
\[
\begin{aligned}
\mathcal V_A
&=\mathbb E_U(F_{A,U}-aF)^2\\
&=\mathbb E_UF_{A,U}^2-a^2F^2
=\mathbb E_UF_{R,U}^2-(1-a)^2F^2.
\end{aligned}
\tag{5}
\]
The cross terms cancel using (4), without commuting \(F_A\) and \(F\). For every full physical state with finite radius moment, its fixed-corner deviation expectation equals its expectation of \(\mathcal V_A\).

There is a useful distinction between linear and quadratic compression. With \(P_{\rm phys}\) the full singlet projection, on physical vectors with finite radius moment one has the form identities
\[
\begin{gathered}
P_{\rm phys}F_AP_{\rm phys}=aFP_{\rm phys},\\
P_{\rm phys}(F_A-aF)^2P_{\rm phys}
=P_{\rm phys}F_A(1-P_{\rm phys})F_AP_{\rm phys}
=P_{\rm phys}\mathcal V_AP_{\rm phys}.
\end{gathered}
\tag{6}
\]
For example, the middle expression means \(\|(1-P_{\rm phys})F_Av\|^2\) on a physical vector \(v\). It need not vanish. Replacing a compressed square by the square of the compressed linear operator would incorrectly erase this term.

Set \(\delta T_U=T_U-af\), and define its exact covariance tensor
\[
\begin{gathered}
\mathcal C_{abc,a'b'c'}
=\mathbb E_U(\delta T_U)_{abc}(\delta T_U)_{a'b'c'},\\
\mathcal C\ge0,\qquad \mathcal C f=0,\qquad
\operatorname{Tr}\mathcal C=2Nd\,a(1-a),\qquad
\sum_{b,c}\mathcal C_{abc,a'bc}
=2Na(1-a)\delta_{aa'}.
\end{gathered}
\tag{7}
\]
The trace follows from \(\|T_U-af\|^2=2Nd\,a(1-a)\). The last contraction is invariant in the adjoint representation and has that trace, which fixes its scalar coefficient. All color-index norms here use the sum over every ordered index.

Combine color and spinor indices into \(u=(b,\alpha)\), and define real antisymmetric matrices
\[
(\delta\mathsf M_U)_{(b,\alpha),(c,\beta)}
=\sum_{I,a}x_I^a\Gamma^I_{\alpha\beta}(\delta T_U)_{abc},
\qquad
\mathcal K_{uv,rs}(X)=
\mathbb E_U(\delta\mathsf M_U)_{uv}(\delta\mathsf M_U)_{rs}.
\tag{8}
\]
Thus \(\mathcal K\) is explicitly the contraction of \(\mathcal C\) with two bosonic coordinates and two gamma matrices. More explicitly, for \(r=(b',\alpha')\), \(s=(c',\beta')\), it is
\(\sum_{I,J,a,a'}x_I^ax_J^{a'}\Gamma^I_{\alpha\beta}
\Gamma^J_{\alpha'\beta'}\mathcal C_{abc,a'b'c'}\).
The gamma trace identity \(\operatorname{Tr}(\Gamma^I\Gamma^J)=16\delta_{IJ}\) and (7) give
\[
\mathbb E_U\|\delta\mathsf M_U(X)\|_{\rm HS}^2
=32Na(1-a)R^2.
\tag{9}
\]

For any real antisymmetric matrix \(\mathsf B\) on the \(16d\) Majorana coordinates, the CAR normalization in (2) gives the exact square
\[
\begin{aligned}
\left(\frac i2\psi^{\mathsf T}\mathsf B\psi\right)^2
={}&\frac{\|\mathsf B\|_{\rm HS}^2}{8}I\\
&-2\sum_{u<v<w<z}
(\mathsf B_{uv}\mathsf B_{wz}
-\mathsf B_{uw}\mathsf B_{vz}
+\mathsf B_{uz}\mathsf B_{vw})
\psi_u\psi_v\psi_w\psi_z.
\end{aligned}
\tag{10}
\]
The equal-pair terms give the scalar, pairs sharing exactly one Majorana cancel, and the three disjoint pairings give the displayed signs. Therefore
\[
\boxed{
\begin{gathered}
\mathcal V_A=4Na(1-a)R^2I+\mathcal Q_A,\\
\mathcal Q_A
=-2\sum_{u<v<w<z}
(\mathcal K_{uv,wz}-\mathcal K_{uw,vz}+\mathcal K_{uz,vw})
\psi_u\psi_v\psi_w\psi_z.
\end{gathered}}
\tag{11}
\]
The remainder is exactly of Clifford degree four. It is a specified contraction, quadratic in the bosonic coordinates, rather than the original variance with a new name. It is self-adjoint but need not be positive.

## Finite invariant contraction

The coefficients in (7)–(11) can be computed without leaving a Haar integral in the answer. Let \(P=UP_0U^*\) be the fundamental rank-\(n\) orthogonal projector, whose corner Lie algebra is \(A_U\). Projection onto its traceless part has no effect on a commutator trace. Thus
\[
(T_P)_{abc}
=-i\left[
\operatorname{Tr}(Pt^aPt^bPt^c)
-\operatorname{Tr}(Pt^aPt^cPt^b)\right].
\tag{12}
\]
Choose the permutation convention on tensor powers so that a cycle \((1\,2\,3)\) contracts \((B_1,B_2,B_3)\) as \(\operatorname{Tr}(B_1B_2B_3)\). Put
\(\mathsf A_3=\mathsf V_{(123)}-\mathsf V_{(132)}\).
Let \(\Pi_\lambda\) be the central Schur–Weyl projection in \((\mathbb C^N)^{\otimes6}\), indexed by a partition of six with at most \(N\) rows, and let \(s_\lambda(1^r)\) be the dimension of the corresponding polynomial \(GL(r)\) representation, equal to zero when \(\lambda\) has more than \(r\) rows. The finite sixth projector moment is
\[
\mathsf H_6(N,n):=\mathbb E_U P^{\otimes6}
=\sum_{\substack{\lambda\vdash6\\\ell(\lambda)\le N}}
\frac{s_\lambda(1^n)}{s_\lambda(1^N)}\Pi_\lambda.
\tag{13}
\]
Indeed \(P_0^{\otimes6}\) commutes with every permutation. On the \(\lambda\) isotypic block it projects its \(GL(N)\) factor onto the \(GL(n)\) subspace, of rank \(s_\lambda(1^n)\), and acts identically on the symmetric-group factor. Twirling makes that first factor scalar and gives the displayed dimension ratio. For \(\ell(\lambda)\le n\), this ratio is \(\prod_{(i,j)\in\lambda}(n+j-i)/(N+j-i)\); for more than \(n\) rows it is zero. All denominators are positive on the displayed index set.

Consequently the completely explicit invariant tensor needed in (8) is
\[
\boxed{
\begin{aligned}
\mathcal C_{abc,a'b'c'}
={}&-\operatorname{Tr}_{(\mathbb C^N)^{\otimes6}}\!\left[
\mathsf H_6(N,n)
(t^a\otimes t^b\otimes t^c\otimes
t^{a'}\otimes t^{b'}\otimes t^{c'})
(\mathsf A_3\otimes\mathsf A_3)\right]\\
&-a^2f^{abc}f^{a'b'c'}.
\end{aligned}}
\tag{14}
\]
The minus sign is \((-i)^2\) from (12). If desired, the projections in (13) are the finite character sums
\(\Pi_\lambda=(\dim[\lambda]/6!)\sum_{\pi\in S_6}\chi_\lambda(\pi)\mathsf V_\pi\).
This formula, (8), and (11) specify the missing four-fermion moment using fixed finite tensor contractions for every \(N>n\ge2\). It does not introduce an asymptotic representation assumption.

## Low-rank remainder bound

Write \(F_R=(i/2)\psi^{\mathsf T}\mathsf M_R(X)\psi\), and split the one-particle fermion color space into \(A\) and \(B=A^\perp\), retaining all sixteen spinor directions. Subalgebra closure makes the \(AA\) block of \(\mathsf M_R\) zero. Therefore, with
\[
h=\min\{d,2b\},\qquad
\mathsf M_R=
\begin{pmatrix}0&\mathsf C\\-\mathsf C^{\mathsf T}&\mathsf D\end{pmatrix},
\qquad
\operatorname{rank}\mathsf M_R\le16h,
\tag{15}
\]
the possibly nonzero cross block is explicitly retained. The rank bound follows because the matrix has rank at most twice the \(16b\)-dimensional boundary space, as well as at most \(16d\).

If a real antisymmetric \(\mathsf B\) has rank \(2r\) and positive block frequencies \(\lambda_1,\ldots,\lambda_r\), the eigenvalues of its quadratic Clifford operator are sums of \(\pm\lambda_j/2\). Hence
\[
\left(\frac i2\psi^{\mathsf T}\mathsf B\psi\right)^2
\le\frac{\operatorname{rank}\mathsf B}{16}
\|\mathsf B\|_{\rm HS}^2 I.
\tag{16}
\]
This retains the number of active one-particle modes; using all \(16d\) modes for \(F_R\) would lose the useful deletion factor.

There is also an exact untwirled Hilbert–Schmidt contraction. With \(R_A^2=\sum_I\|P_AX_I\|^2\), \(R_B^2=R^2-R_A^2\), one has
\[
\begin{gathered}
\|\mathsf M_R(X)\|_{\rm HS}^2
=32\bigl(kR_A^2+NR_B^2\bigr),\\
\mathbb E_U\|\mathsf M_{R,U}(X)\|_{\rm HS}^2
=32N(1-a)R^2.
\end{gathered}
\tag{17}
\]
To check the first line, the color contraction of \(f-P_A^{\otimes3}f\) is \(2NI-2nP_A\). The two cross contractions with \(f\) each equal the restricted contraction \(2nP_A\), while the square of the restricted tensor gives the same \(2nP_A\). The gamma trace contributes the factor sixteen. The second line uses \(\mathbb E_UP_{A_U}=\alpha I\).

Combining (5), (15)–(17) proves the all-state multiplication bound
\[
\boxed{
0\le\mathcal V_A
\le32Nh(1-a)R^2I-(1-a)^2F^2
\le64Nb(1-a)R^2I.
}
\tag{18}
\]
The intermediate negative term is valid as an operator inequality. It can be kept in all actual expectation bounds. This proof uses the same quadratic-Clifford structure underlying the current Casimir estimate; the global current estimate alone does not erase its four-fermion contraction.

## Actual ensemble and finite-channel bridge

Let \(\rho\) be the prescribed physical Gibbs state at fixed \(m>0\), \(\beta\in I\Subset(0,\infty)\), and let \((p_\xi,\sigma_\xi)\) be the complete actual [joint Gram–Yukawa ensemble](../work/joint-pinned-rank-comparison.md), with forgotten state \(\bar\rho\). Fix \(\kappa_F>0\). For a raw center \(c\), the noncommutative square identity gives the exact added pin form
\[
\begin{gathered}
\frac{(F_A-ac)^2}{a}
+\frac{(F_R-(1-a)c)^2}{1-a}
-(F-c)^2
=\frac{(F_A-aF)^2}{a(1-a)},\\
\Delta_{\rm act}:=
\frac{\kappa_F}{N^2a(1-a)}
\sum_\xi p_\xi
\langle(F_A-aF)^2\rangle_{\sigma_\xi}
=\frac{\kappa_F\langle\mathcal V_A\rangle_{\bar\rho}}
{N^2a(1-a)}.
\end{gathered}
\tag{19}
\]
The first line is independent of the center, so it also applies when each branch has its own center. Full physical support justifies the twirl in the second line. The center in (19) is raw Yukawa energy, not the normalized center for \(Y=F/N^2\).

Both \(R^2\) and \(F^2\) are preserved in joint ensemble mean. Thus (18) gives the rigorous actual bound
\[
\begin{aligned}
0\le\Delta_{\rm act}
&\le\frac{32\kappa_F h}{Na}\langle R^2\rangle_\rho
-\frac{\kappa_F(1-a)}{N^2a}\langle F^2\rangle_\rho\\
&\le\frac{64\kappa_F b}{Na}\langle R^2\rangle_\rho
=O_{m,I,k,\kappa_F}(N).
\end{aligned}
\tag{20}
\]
The fixed-\(k\) statement is a large-rank statement; the finitely many ranks \(N\ge k+2\) before \(n\ge N/2\) have finite constants. In particular (20) does not supply a summable adjacent normalization.

The scalar Gram channel fixes every matrix-valued multiplication observable, including \(\mathcal V_A\). The spectral Yukawa channel generally does not. Its action here is nevertheless controlled. Write \(F=(i/2)\psi^{\mathsf T}\mathsf M(X)\psi\). At each \(X\), the exact decomposition (11) has Clifford degrees zero and four. Quadratic-Clifford conjugation acts orthogonally on the Majorana one-particle space and preserves these exterior degrees. Its frequencies on (11) are at most
\[
\Omega_4(X)=4\|\mathsf M(X)\|_{\rm op}
\le12\sqrt2R,\qquad
\Phi_F^*=\exp[-\tau\operatorname{ad}_F^2],
\qquad \tau=\frac1{8N^2}.
\tag{21}
\]
The original one-particle bound is \(\|\mathsf M(X)\|_{\rm op}\le3\sqrt2R\). The sharp finite-frequency derivative formula proved in the physical instrument theorem applies twice to \(t\mapsto e^{itF}\mathcal V_Ae^{-itF}\), so its second derivative has norm at most \(\Omega_4^2\|\mathcal V_A\|\). Taylor's formula with a symmetric Gaussian of variance \(2\tau\) then gives
\[
\begin{aligned}
\|\Phi_F^*(\mathcal V_A)-\mathcal V_A\|
&\le\tau\Omega_4^2\|\mathcal V_A\|\\
&\le\frac{1152h(1-a)}N R^4
\le\frac{2304b(1-a)}N R^4.
\end{aligned}
\tag{22}
\]
This is a pointwise operator-norm estimate. The original \(\langle R^4\rangle_\rho=O_{m,I}(N^2)\) makes its thermal integral finite; no product of kinetic and radial moments is needed.

Define the original-Gibbs separation cost
\(\Delta_{\rm in}=\kappa_F\langle\mathcal V_A\rangle_\rho/[N^2a(1-a)]\).
The two forgotten channels commute, and the Gram channel fixes this multiplier. Consequently
\[
\boxed{
|\Delta_{\rm act}-\Delta_{\rm in}|
\le\frac{1152\kappa_Fh}{N^3a}\langle R^4\rangle_\rho
\le\frac{2304\kappa_Fb}{N^3a}\langle R^4\rangle_\rho
=O_{m,I,k,\kappa_F}(1).
}
\tag{23}
\]
Thus the actual variance need not equal the input variance. Their added pin costs differ by a bounded amount at fixed deletion. The nonzero matrix connection in the kinetic instrument is not discarded in using its already proved channel and moment statements.

Combining the exact contraction (11) with (23) yields
\[
\boxed{
\Delta_{\rm act}
=\frac{4\kappa_F}{N}\langle R^2\rangle_\rho
+\frac{\kappa_F}{N^2a(1-a)}
\langle\mathcal Q_A\rangle_\rho
+\varepsilon_{\rm ch},\qquad
|\varepsilon_{\rm ch}|
\le\frac{1152\kappa_Fh}{N^3a}\langle R^4\rangle_\rho.
}
\tag{24}
\]
The scalar part and the channel change are \(O_{m,I,k,\kappa_F}(1)\). All remaining growth is isolated in the explicit original-Gibbs four-fermion contraction (8), (11), and (14).

## Remaining moment

For fixed \(k\), \(a\to1\), \(1-a=3k/N+O_k(N^{-2})\), and \(N^2a(1-a)\asymp_k N\). A sufficient additional actual-Gibbs estimate, not proved here, is the one-sided bound
\[
\langle\mathcal Q_A\rangle_\rho
\le C_{m,I,k}N^{2-\delta},
\qquad 0<\delta\le1.
\quad\Longrightarrow\quad
0\le\Delta_{\rm act}
\le C'_{m,I,k,\kappa_F}(1+N^{1-\delta}).
\tag{25}
\]
For \(\delta=1\), this gives an \(O_k(1)\) added Yukawa pin cost. For every displayed \(\delta>0\), dividing this cost by \(d_n\) gives a summable fixed-deletion allowance. No absolute bound on \(\langle\mathcal Q_A\rangle_\rho\) is required for this upper comparison. Its lower bound already follows from the positivity in (11).

Equations (18), (20), and (23) are proved using the actual moments already available. They do not prove (25). The original-state divergence budget \(D_0=O(\sqrt N+\log N)\) does not establish this improvement; using it to improve control of the unbounded four-fermion observable would require an additional exponential-moment or form estimate. No such estimate is inserted here.

At each fixed rank, (18) makes the added physical form finite on \(\mathcal Q(H)\), because \(H\ge Nm^2R^2/2\) on the full singlet space. The separate squares in (19) are also nonnegative \(H\)-form-bounded multiplication forms: the ambient Clifford bounds control \(F_A^2,F_R^2\) by rank-dependent constants times \(R^2I\). Adding these forms to \(H\) gives a closed physical form on the original form domain; in the presence of a positive Gram pin the common domain remains \(\mathcal Q(H)\cap\mathcal Q(R^4)\). This does not turn \(F_R\) into a boundary tensor operator or remove the physical projection.

The missing Yukawa estimate is now (25) for the specified original-Gibbs contraction. A canonical lower-rank comparison must still handle the mixed remainder and its heat logarithm. The separate scalar Gram separation cost remains \(O_k(N)\) under the completed inputs. No joint corner-transport theorem, vanishing leading rank comparison, or full thermal-limit claim follows from this note.

## Final check

The author and independent reviewers completed full reads of all twenty-five equations and their supporting arguments. The physical normalization, covariance contraction, finite Schur projector formula, Clifford signs, low-rank bound, finite-channel constants, and physical form statement all passed. The complete nineteen-equation companion check was also read and passed. The sufficient Gibbs premise (25) remains explicitly unproved.
