# Cross operator cap

A simultaneous operator-norm cap on the row and column Gram matrices of the cross coordinates gives an extensive pointwise bound on their quartic potential. The cap is invariant under residual block conjugation and transverse spatial rotation. Its bound is independent of the oblique kinetic metric and does not require a Gaussian expectation. It is an additional localization hypothesis: the previously constructed Hilbert--Schmidt cap does not imply it with a rank-independent constant.

The [problem](../input/problem.md) fixes the Hamiltonian normalization. The [ordered scalar block source](ordered-scalar-block-energy.md#exact-quartic) supplies the exact potential decomposition and scalar fermion comparison. The argument below is finite-dimensional matrix algebra; its eventual use in a global partition requires further geometric and kinetic estimates.

All seventeen equations and the frozen-vacuum diagnostic passed the [independent review](cross-operator-cap-review.md).

## Cap

Let \(N=p+q\), with \(p\ge q\ge1\), and let \(1\le s\le8\). The nonzero transverse cross matrices are

\[
Y_i=\begin{pmatrix}0&Z_i\\Z_i^*&0\end{pmatrix},
\qquad Z_i\in\operatorname{Mat}_{p\times q}(\mathbb C),
\qquad 1\le i\le s.
\tag{1}
\]

The transverse indices in (1) can be relabeled as physical indices \(2,\ldots,s+1\); the distinguished ordered coordinate has \(Y_1^{\rm physical}=0\). Put

\[
R_+=\sum_iZ_iZ_i^*,\qquad R_-=\sum_iZ_i^*Z_i,
\qquad Q=\sum_iY_i^2=\operatorname{diag}(R_+,R_-),
\]
\[
\|R_+\|_{\rm op}\le\kappa,
\qquad \|R_-\|_{\rm op}\le\kappa,
\qquad \kappa=\frac{L^2}{r},\quad L,r>0.
\tag{2}
\]

The two cap inequalities are both imposed. Neither follows from the other for a general tuple. Since \(\operatorname{Tr}R_+=\operatorname{Tr}R_-\), they imply

\[
\operatorname{Tr}R_-\le q\kappa,
\qquad
y^2:=\sum_i\|Y_i\|_{\rm HS}^2
=2\operatorname{Tr}R_-\le2q\kappa,
\qquad
\operatorname{Tr}Q^2\le2q\kappa^2.
\tag{3}
\]

For the last bound use \(R_\pm^2\le\kappa R_\pm\), followed by the trace equality. The assumption \(p\ge q\) only selects the smaller block; all conclusions have the symmetric version with \(q\) replaced by \(\min(p,q)\).

## Quartic estimate

For any \(s\) Hermitian matrices of a common size, write

\[
A=\sum_{i,j}\operatorname{Tr}(Y_iY_jY_iY_j).
\]
\[
\sum_{i,j}\|\{Y_i,Y_j\}\|_{\rm HS}^2
=2\operatorname{Tr}Q^2+2A
\ge4\sum_i\operatorname{Tr}Y_i^4
\ge\frac4s\operatorname{Tr}Q^2.
\tag{4}
\]

The first inequality retains the diagonal terms of a sum of squared norms. The second is Hilbert--Schmidt Cauchy--Schwarz applied to \(Q=\sum_iY_i^2\). Each summand in \(A\) is real by adjunction and trace cyclicity. The corresponding commutator identity gives

\[
\boxed{
\sum_{i<j}\|[Y_i,Y_j]\|_{\rm HS}^2
=\operatorname{Tr}Q^2-A
\le2\left(1-\frac1s\right)\operatorname{Tr}Q^2.
}
\tag{5}
\]

In the normalization of the prescribed Hamiltonian,

\[
V_Y=\frac N2\sum_{i<j}\|[Y_i,Y_j]\|_{\rm HS}^2.
\tag{6}
\]

Equations (2)–(6), and \(N=p+q\le2p\), prove the pointwise estimate

\[
\boxed{
0\le V_Y
\le N\left(1-\frac1s\right)\operatorname{Tr}Q^2
\le2Nq\left(1-\frac1s\right)\frac{L^4}{r^2}
\le4pq\left(1-\frac1s\right)\frac{L^4}{r^2}.
}
\tag{7}
\]

For all eight transverse matrices, the last coefficient is \(7pq/2\). For one transverse matrix the potential vanishes, as does the bound. The estimate holds for every cross coordinate obeying (2), independently of the block background, the kinetic metric, any external representation, and any correlations in a state. If a larger ambient kinetic and potential normalization is used at a nested split, retain that ambient coefficient in place of \(N\) in (6)–(7); the final replacement by \(4pq\) uses \(N=p+q\).

The factor in (5), and the middle cap bound in (7), are sharp for each \(s\le8\) when the block dimensions admit the following representation. Let \(c_1,\ldots,c_s\) be the first \(s\) real chiral Clifford matrices of size eight from the [central-gap source](central-gap-curl-heat.md#clifford-average), and take

\[
p=q=8,\qquad
Z_i=\sqrt{\frac\kappa s}\,c_i,
\qquad
Y_i^2=\frac\kappa s I_{16},
\qquad
\{Y_i,Y_j\}=0\quad(i\ne j).
\tag{8}
\]

Then \(R_+=R_-=\kappa I_8\), and every inequality through the middle expression of (7) is an equality. Direct sums give the same equality for block sizes that are multiples of eight. An isometric embedding into a larger upper block preserves it. This assertion of sharpness concerns a valid family of dimensions, rather than every fixed pair \((p,q)\). With \(p=q\), the final replacement in (7) is also an equality.

## Symmetry and other cap

Residual block conjugation sends \(Z_i\) to \(U_+Z_iU_-^*\), conjugating \(R_+\) and \(R_-\) in their respective blocks. A real orthogonal transformation of the \(s\) transverse coordinates leaves both Gram matrices unchanged. Thus (2) is invariant under these two actions. Full gauge covariance requires transporting the chosen block split with the matrices. A fixed ordered chart singles out the first spatial direction, so the stated spatial invariance is transverse; rotating that direction requires transporting the chart as well.

The alternative cap \(\sum_i\|Z_i\|_{\rm op}^2\le\kappa\) implies (2), but is more restrictive and need not be invariant under real spatial rotation. For example, \(Z_1=\operatorname{diag}(1,0)\) and \(Z_2=\operatorname{diag}(0,1)\) have sum of squared operator norms two, whereas a rotation by \(\pi/4\) makes that sum one. Both Gram matrices remain the identity.

The present cap implies a Hilbert--Schmidt cap at the usual cross scale:

\[
y^2\le\frac{2qL^2}{r}
\le\frac{4pqL^2}{Nr}.
\tag{9}
\]

The converse with fixed \(L\) fails. For \(p=q=k\), \(N=2k\), choose a unit rank-one rectangular matrix \(Z\), and let

\[
Z_1=aZ,\quad Z_2=iaZ,
\qquad a^2=\frac{Ck}{8r}.
\]
\[
y^2=4a^2=\frac{Cpq}{Nr},
\qquad
\|R_+\|_{\rm op}=\|R_-\|_{\rm op}=2a^2
=\frac{Ck}{4r},
\qquad V_Y=\frac N4y^4=\frac{C^2k^3}{8r^2}.
\tag{10}
\]

This exact example obeys the old Hilbert--Schmidt cap but violates (2) for fixed \(L\) and sufficiently large \(k\). It explains why the stronger pointwise estimate cannot be substituted into the existing coarea covering without new work. It is not a heat-trace obstruction.

## Scalar fermion consequence

For an ordered first block gap at least \(r\), the exact [scalar fermion splitting](ordered-scalar-block-energy.md#scalar-fermion-splitting) holds without this cap. Applying (3) to that theorem gives

\[
\boxed{
0\le\epsilon_{\rm f}(B)+\epsilon_{\rm s}(B)-\epsilon_F(B+Y)
\le\frac{8N}{r}y^2
\le\frac{16NqL^2}{r^2}
\le\frac{32pqL^2}{r^2}.
}
\tag{11}
\]

This is a scalar one-particle trace estimate, not an operator inequality splitting the full fermion Fock Hamiltonian.

The signed internal curvature pairing obeys the separate exact pointwise inequality

\[
|\mathcal R_{\rm curv}|\le2\sqrt{V_{\rm int}V_Y}.
\tag{12}
\]

Inserting (7) into (12) supplies an extensive scalar allowance after a Young inequality, but a fractional loss of \(V_{\rm int}\) alone does not preserve the canonical child Hamiltonian. A comparison retaining that complete Hamiltonian needs its own argument. Equations (7) and (11) do not discard or freeze any live block derivative; they are multiplication estimates that can be inserted while keeping the actual kinetic form intact.

## Angular coefficient

The same cap controls the coefficient of the live block derivative. Let \(K\) be a cross-block anti-Hermitian infinitesimal rotation, and define \(C_YK=([K,Y_i])_i\), as in the [oblique kinetic source](ordered-oblique-block-kinetic.md#physical-kinetic-form). All spaces carry the physical real Hilbert--Schmidt norm. For any matrix \(K\), the cap \(Q\le\kappa I\) gives

\[
\begin{aligned}
\sum_i\|[K,Y_i]\|_{\rm HS}^2
&\le2\sum_i\bigl(\|KY_i\|_{\rm HS}^2+\|Y_iK\|_{\rm HS}^2\bigr)\\
&=2\operatorname{Tr}(K^*KQ)+2\operatorname{Tr}(KK^*Q)
\le4\kappa\|K\|_{\rm HS}^2.
\end{aligned}
\tag{13}
\]

For the ordered first-coordinate metric \(A=L_1^*L_1\ge r^2I\), this proves

\[
\boxed{
C_Y^*C_Y\le4\kappa I,
\qquad
\|C_YA^{-1/2}\|_{\rm op}^2
=\|A^{-1/2}C_Y^*\|_{\rm op}^2
\le\frac{4L^2}{r^3}.
}
\tag{14}
\]

This is a rank-independent bound on a principal coefficient, not a license to remove \(C_Y^*P_B\) from the actual kinetic square. A Schur or Young estimate making that removal spends part of the bare block kinetic energy. The complete supersymmetric child Hamiltonian does not provide the needed mass-independent control of that bare term by itself. Equation (14) keeps that remaining issue explicit.

## Frozen vacuum and coverage

The cap is not uniformly typical for the raw axial fast vacuum, even when the distinguished coordinate has strictly maximal Hilbert--Schmidt norm. This can be checked on a commuting background, where the frozen oscillator calculation is exact. Set \(p=q=k\), \(N=2k\), fix \(0<a<1\), and choose

\[
B_1=\operatorname{diag}\left(\frac r2I_k,-\frac r2I_k\right),
\qquad
B_2=R\left(P_1-\frac1NI_N\right),
\qquad
R=\frac{a r\sqrt N}{2\sqrt{1-1/N}},
\]
\[
B_j=0\quad(j\ge3),\qquad
\|B_1\|_{\rm HS}^2=\frac{Nr^2}{4},
\qquad
\|B_2\|_{\rm HS}^2=a^2\frac{Nr^2}{4}.
\tag{15}
\]

Here \(P_1\) is the rank-one projection onto the first upper color. Both matrices are traceless, their internal commutators vanish, and the ordered gap is exactly \(r\). In the charge-free frozen oscillator, the \(k\) complex entries in the first upper row of the physical coordinate \(Z_2\) have root differences \((r,R)\). They are independent centered complex Gaussians. The longitudinal oblique metric is \(1+R^2/r^2\), its potential coefficient is \(r^2\), and its frequency is \(\omega=\sqrt{r^2+R^2}\). The exact ground-state covariance is therefore

\[
\mathbb E|Z_{2,1j}|^2=v=\frac{\omega}{2Nr^2},
\qquad
\mathbb E\sum_{j=1}^k|Z_{2,1j}|^2
=\frac{\omega}{4r^2}
\sim\frac{a\sqrt N}{8r}.
\tag{16}
\]

The real coordinates for each complex entry are \(\sqrt2\operatorname{Re}Z\) and \(\sqrt2\operatorname{Im}Z\); their variance is the same \(v\). This verifies the physical factor of two in (16). The covariance is that of the raw axial coordinate, whose longitudinal kinetic coefficient is oblique, rather than a Euclidean physical normal coordinate.

The event (2) implies \(\sum_j|Z_{2,1j}|^2\le L^2/r\), because this row sum is one positive contribution to \((R_+)_{11}\). The row sum divided by \(v\) has the gamma distribution of a sum of \(k\) independent mean-one exponentials. Its density immediately gives

\[
\begin{aligned}
\Pr_{\rm vac}\{\text{cap (2)}\}
&\le\Pr\left\{\sum_{j=1}^k|Z_{2,1j}|^2\le\frac{L^2}{r}\right\}\\
&\le\frac{(L^2/(rv))^k}{k!}
\le\left(\frac{4eL^2r}{\omega}\right)^k
\longrightarrow0\qquad(N=2k\to\infty).
\end{aligned}
\tag{17}
\]

The middle estimate uses \(e^{-x}\le1\) in the gamma density, and the last uses \(k!\ge(k/e)^k\). The constants \(L,r,a\) are fixed. Equation (17) identifies a genuine problem with a proposed uniform raw-vacuum typicality argument for this cap. It does not concern the interacting Gibbs probability, a physical normal-coordinate cap, or a global covering using other charts. The local pointwise and angular estimates (7), (11), and (14) remain valid on their stated domain.

## Scope

The new ingredient is an extensive deterministic cross-quartic bound on an explicitly specified, symmetry-compatible domain. No probability estimate is needed for that bound. It neither shows that typical Gibbs coordinates satisfy the cap nor bounds the contribution of its complement. It supplies no physical IMS estimate for a cutoff depending on the moving ordered block projection. The latter can involve the live block variables and large transverse amplitudes. A global covering, its complete localization cost, the full coupled fermion comparison, and the remaining live heat estimate are separate requirements. The original rank-first thermal limits and low-temperature coefficient remain unproved.
