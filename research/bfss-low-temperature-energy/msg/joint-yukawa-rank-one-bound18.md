# Yukawa corner variance bound

Lacia read the complete [rank-one assignment](joint-yukawa-rank-one-task18.md), [entry](../ENTRY.md), prescribed [problem](../input/problem.md), and completed [twirl](joint-yukawa-twirl18.md) and [separation check](joint-yukawa-separation-check18.md). This note owns only this new message. The rank-one covariance has two orthogonal positive components. Summing the fermion response before taking a norm bounds both components by a universal multiple of the radius square. A nested-flag martingale then extends the normalized estimate to every rank pair. Consequently the actual Yukawa separation cost is bounded at the established Gibbs radius scale, uniformly in the corner rank. The scalar Gram separation and the remaining corner transport are separate questions.

The tensor covariance and matrix-response identity were independently rederived in the [covariance check](joint-yukawa-rank-one-covariance-check18.md). The [weighted-current proof](weighted-fermion-car-bound18.md) independently verifies the finite CAR lemma and its application. The covariance checker and the root fully checked the assembled adjacent argument; the weighted-current author separately checked its lemma application. The [root's flag contribution](joint-yukawa-flag-root18.md) supplies the stronger final rank-pair coefficient, which is independently verified and integrated below.

## Centered covariance

Let \(N\ge3\), \(n=N-1\), \(d=N^2-1\), and use the prescribed trace-orthonormal generators and CAR. Write

\[
\begin{gathered}
[t^a,t^b]=if^{abc}t^c,
\qquad
\{t^a,t^b\}=\frac{2\delta_{ab}}N I+d_{abc}t^c,
\\
F=\frac i2x_I^af^{abc}\Gamma^I_{\alpha\beta}\psi_\alpha^b\psi_\beta^c,
\qquad
R^2=\sum_I\operatorname{Tr}X_I^2,
\qquad
a=\frac{N-2}{N+1}.
\end{gathered}
\tag{1}
\]

Here \(a\) is the undilated adjacent corner coefficient. For a uniformly random pure projector \(p=|v\rangle\langle v|\), set

\[
\begin{gathered}
A_a=\operatorname{Tr}(pt^a),
\qquad
K_{ab}=\frac{\delta_{ab}}N+\frac12d_{abc}A_c-A_aA_b,
\\
(LS)_{abc}=S_{ae}f^{ebc}+S_{be}f^{aec}+S_{ce}f^{abe}.
\end{gathered}
\tag{2}
\]

The operator \(K\) on traceless Hermitian matrices is one half the off-diagonal projection for the split \(\mathbb C^{N-1}\oplus\mathbb C\):

\[
KZ=\frac12(pZ+Zp)-pZp.
\tag{3}
\]

At a coordinate projector, a nonzero deleted structure constant has exactly two off-diagonal legs; the surviving constants have three legs in the complete corner. The extra diagonal line commutes with the corner. Each off-diagonal leg acquires weight \(1/2\) under \(K\), proving, with the displayed indices and signs,

\[
f-T_{I-p}=LK,
\qquad
\mathbb EK=\frac1{N+1}I_d.
\tag{4}
\]

Equivariance extends this block calculation to every pure projector.

Put \(D_4=N(N+1)(N+2)(N+3)\). Define

\[
H_{ab}=A_aA_b-\frac{\delta_{ab}}{N(N+1)}
-\frac{d_{abe}A_e}{N+2}.
\tag{5}
\]

The pure-projector moments through order four, obtained from
\(\mathbb Ep^{\otimes r}=\sum_{\pi\in S_r}V_\pi/[N(N+1)\cdots(N+r-1)]\), give

\[
\begin{gathered}
K-\mathbb EK=\frac{N}{2(N+2)}d_{abe}A_e-H_{ab},
\qquad
\mathbb E(A_aA_b)=\frac{\delta_{ab}}{N(N+1)},
\\
\mathbb EH=0,
\qquad
\mathbb E(A_eH_{ab})=0,
\qquad
\mathbb E(H_{ab}H_{ce})=\frac4{D_4}(P_2)_{ab,ce}.
\end{gathered}
\tag{6}
\]

Here \(P_2\) is an orthogonal projector on real symmetric color matrices. A completely explicit formula, using the ordered-pair Hilbert–Schmidt inner product, is

\[
\begin{aligned}
(P_2)_{ab,ce}
={}&\frac{N+2}{4N}(\delta_{ac}\delta_{be}+\delta_{ae}\delta_{bc})
-\frac{N+2}{2N(N+1)}\delta_{ab}\delta_{ce}
\\
&+\frac18(d_{acq}d_{beq}+d_{aeq}d_{bcq})
-\frac{N+4}{8(N+2)}d_{abq}d_{ceq}.
\end{aligned}
\tag{7}
\]

The generator completeness relation verifies \(P_2^2=P_2=P_2^*\), \(P_2I_d=0\), and \(P_2d_q=0\). Its rank is \(N^2(N-1)(N+3)/4\). The [independent covariance derivation](joint-yukawa-rank-one-covariance-check18.md) gives all fourth-moment contractions, the orthogonal adjoint projector, and a separate trace check against the previously completed tensor covariance. In particular the two nonzero covariance eigenvalues of \(K\) are

\[
\lambda_1=\frac{N-2}{2(N+1)(N+2)},
\qquad
\lambda_2=\frac4{D_4}.
\tag{8}
\]

## Response decomposition

Set

\[
\begin{gathered}
(D_X)_{bc}=x^af^{abc},
\qquad
M=\sum_I\Gamma^I\otimes D_{X_I},
\qquad
\mathcal L(B)=\frac i2\psi^{\mathsf T}B\psi,
\\
\widehat S=I_{16}\otimes S,
\qquad
\mathcal R_X(S)=\mathcal L\!\left(
\sum_I\Gamma^I\otimes D_{SX_I}+\widehat SM+M\widehat S
\right).
\end{gathered}
\tag{9}
\]

This is the Yukawa contraction of \(LS\), including the boson leg and both fermion legs. Let \(d_q\) denote the real symmetric color matrix \((d_q)_{ab}=d_{abq}\), and let \(S_\mu\) be an orthonormal basis of \(\operatorname{Ran}P_2\). Define \(B_q=\mathcal R_X(d_q)\). The exact invariant variance is

\[
\boxed{
\begin{aligned}
\mathcal V_A
&=\mathbb E(F_A-aF)^2
=\mathbb EF_R^2-\frac9{(N+1)^2}F^2
\\
&=\frac{N}{4(N+1)(N+2)^2}\sum_qB_q^2
+\frac4{D_4}\sum_\mu\mathcal R_X(S_\mu)^2.
\end{aligned}}
\tag{10}
\]

Both terms in the last line are positive. The negative \(F^2\) term was retained exactly: the mean response is \(3F/(N+1)\), and centering removes its square before (6) is contracted. No upper bound on the uncentered variance substitutes for this step.

## Harmonic estimate

Write \(\mathcal R_X=\mathcal R_b+\mathcal R_f\) for the first and remaining terms in (9). The established [current bound](pinned-yukawa-current18.md), with \(J_I^a=\partial_{x_I^a}F\), and the one-particle norm give

\[
\sum_{I,a}(J_I^a)^2\le240NdI,
\qquad
\|M\|_{\mathrm{op}}^2\le18R^2.
\tag{11}
\]

Summing the boson response over a complete orthonormal symmetric color basis and then applying vector Cauchy–Schwarz gives

\[
\sum_\mu\mathcal R_b(S_\mu)^2
\le R^2\sum_{I,a}(J_I^a)^2.
\tag{12}
\]

For \(m_F=16d\), the Hilbert–Schmidt operator norm of
\(S\mapsto\widehat SM+M\widehat S\) is at most \(8\|M\|_{\mathrm{op}}\). If \(E_\nu\) is a full Hilbert–Schmidt orthonormal basis of real skew \(m_F\times m_F\) matrices, the CAR imply

\[
\sum_\nu\mathcal L(E_\nu)^2=\frac{m_F(m_F-1)}{16}I.
\tag{13}
\]

Indeed each normalized elementary skew matrix has lift square \(I/8\). Applying the response Gram-matrix inequality before taking any individual lift norm yields

\[
\sum_\mu\mathcal R_f(S_\mu)^2
\le4m_F(m_F-1)\|M\|_{\mathrm{op}}^2I.
\tag{14}
\]

Therefore the second term of (10), denoted \(\mathcal V_2\), satisfies

\[
0\le\mathcal V_2
\le C_{2,N}R^2I,
\qquad
C_{2,N}=\frac{1920Nd+576m_F(m_F-1)}{D_4}
<149376.
\tag{15}
\]

This estimate uses \((A+B)^2\le2A^2+2B^2\). The covariance coefficient \(O(N^{-4})\) compensates the summed Clifford response \(O(N^4R^2)\).

## Weighted fermion current

The adjoint response has a sharper bound than the general Clifford sum. The finite-dimensional lemma needed here concerns canonical complex matrix fermions \(c_{ij,s}\), \(1\le i,j\le N\), \(1\le s\le q\), where \(q\) is fixed and \(\sigma_s\in\{1,-1\}\). Let \(L_XY=XY\), \(R_ZY=YZ\), and \(\mathrm d\Gamma_s\) denote number-preserving second quantization for species \(s\). For a full trace-orthonormal Hermitian basis \(Z\) of \(\mathfrak u(N)\), define

\[
\begin{aligned}
A_Z(X)&=\sum_s\sigma_s\mathrm d\Gamma_s(L_{XZ+ZX}),
\\
B_Z(X)&=\sum_s\sigma_s\mathrm d\Gamma_s(L_XR_Z).
\end{aligned}
\tag{16}
\]

For every Hermitian \(X\), with no trace restriction, the operator inequalities are

\[
\boxed{
\sum_ZA_Z(X)^2\le10q^2N^2\operatorname{Tr}X^2 I,
\qquad
\sum_ZB_Z(X)^2\le4q^2N^2\operatorname{Tr}X^2 I.
}
\tag{17}
\]

The same constants hold after interchanging left and right multiplication. Operator Cauchy–Schwarz over the species reduces (17) to \(q=1\), costing \(q^2\). Unitary changes in the row or column modes permit \(X=\operatorname{diag}(x_1,\ldots,x_N)\).

For one species, put \(E_{il}=\sum_jc_{ij}^\dagger c_{lj}\) and \(n_i=E_{ii}\). The CAR and the full Hermitian-basis completeness relation give the exact row–column identity

\[
\sum_ZB_Z(X)^2
=N\sum_ix_i^2n_i
+\left(\sum_ix_i\right)\left(\sum_ix_in_i\right)
-\sum_{i,l}x_ix_lE_{il}E_{li}.
\tag{18}
\]

For example the cross contraction between rows \(i\) and \(l\) is
\(\sum_{j,k}c_{ij}^\dagger c_{ik}c_{lk}^\dagger c_{lj}=(N\delta_{il}+1)n_i-E_{il}E_{li}\), which verifies every term in (18). If \(x_i\ge0\), the last sum is positive and may be subtracted. Since \(0\le n_i\le N\), the first term is at most \(N^2\sum_ix_i^2\), and the middle term is at most \(N(\sum_ix_i)^2\le N^2\sum_ix_i^2\). For general \(X=X_+-X_-\), the square inequality applied to each current gives
\(\sum_ZB_Z(X)^2\le2\sum_ZB_Z(X_+)^2+2\sum_ZB_Z(X_-)^2\le4N^2\operatorname{Tr}X^2I\).

For the first inequality in (17), introduce the positive row sum

\[
S_i=\sum_j(E_{ij}E_{ji}+E_{ji}E_{ij}).
\tag{19}
\]

The elementary representation bound \(S_i\le5N^2I\) follows as follows. The row \(U(N)\) acts on \(\Lambda^\bullet(\mathbb C^N\otimes\mathbb C^N)\). Every irreducible polynomial highest weight \(\lambda\) satisfies
\(N\ge\lambda_1\ge\cdots\ge\lambda_N\ge0\), because each row occupation lies between zero and \(N\). On restriction to the first \(N-1\) rows, a highest weight \(\mu\) interlaces \(\lambda\). This branching rule also follows by removing the entries \(N\) from a semistandard tableau: the removed boxes form a horizontal strip. On this component the last-row occupation is \(r=|\lambda|-|\mu|\in[0,N]\). The trace-normalized \(U(k)\) Casimir is

\[
C_k(\nu)=\sum_{j=1}^k\nu_j(\nu_j+k+1-2j).
\tag{20}
\]

This normalization can be checked directly on a highest-weight vector: the diagonal squares contribute \(\sum\nu_j^2\), and every upper–lower generator pair contributes \(\nu_i-\nu_j\). The difference of the two Casimirs gives

\[
S_N=C_N(\lambda)-C_{N-1}(\mu)+r^2.
\tag{21}
\]

Indeed the Casimir difference contains the two off-diagonal row products and one copy of \(r^2\), whereas \(S_N\) contains two copies. With \(\delta_i=\lambda_i-\mu_i\ge0\) and \(\sum_{i<N}\delta_i=r-\lambda_N\le N\), one obtains

\[
\begin{aligned}
C_N(\lambda)-C_{N-1}(\mu)
={}&\sum_{i<N}\delta_i(\lambda_i+\mu_i+N-2i)
+\sum_{i<N}\lambda_i
+\lambda_N^2-(N-1)\lambda_N
\\
&\le3N\sum_{i<N}\delta_i+N^2
\le4N^2.
\end{aligned}
\tag{22}
\]

The first inequality uses \(\lambda_N^2-(N-1)\lambda_N\le\lambda_N\). Equation (21) proves the claimed bound for the last row, and unitary conjugation proves it for every row. Finally completeness gives

\[
\begin{aligned}
\sum_ZA_Z(X)^2
&=\sum_{i,j}(x_i+x_j)^2E_{ij}E_{ji}
\\
&\le2\sum_ix_i^2S_i
\le10N^2\operatorname{Tr}X^2I.
\end{aligned}
\tag{23}
\]

This proves (17) before any application to the BFSS fermions. No thermal or color-singlet hypothesis enters the lemma.

## Adjoint response estimate

On complex matrices put \(P_0Y=Y-\operatorname{Tr}(Y)I/N\). In the real Hermitian color basis, \(D_X=i\operatorname{ad}_X\) and \(d_Z=P_0(L_Z+R_Z)P_0\). Direct multiplication gives the independently checked identity

\[
D_{d_ZX}+\{d_Z,D_X\}
=2iP_0\left[
\operatorname{ad}_{XZ+ZX}+L_XR_Z-L_ZR_X
\right]P_0.
\tag{24}
\]

Fix one spatial direction. Its real symmetric gamma matrix has eight eigenvalues of each sign. Pairing the real species within each sign sector produces four complex adjoint species of each sign, so \(q=8\). For a real skew color matrix \(B\), two real species have the exact lift
\((i/2)(\chi_1^{\mathsf T}B\chi_1+\chi_2^{\mathsf T}B\chi_2)=\mathrm d\Gamma(iB)\).
Thus the one-direction response in (24) is minus twice the signed second quantization of its displayed Hermitian bracket.

To apply (17), embed each adjoint fermion Fock space into the full matrix Fock space with the extra trace mode empty. If \(J\) is this isometry, then
\(\mathrm d\Gamma(P_0HP_0)=J^*\mathrm d\Gamma(H)J\). For every Hermitian \(T\), \((J^*TJ)^2\le J^*T^2J\). Consequently summing response squares after compression cannot increase the full matrix upper bound. This step retains the complete adjoint fermion space; it is unrelated to compression to gauge singlets.

The bracket in (24) is the sum of four Hermitian one-particle actions: \(L_{XZ+ZX}\), \(-R_{XZ+ZX}\), \(L_XR_Z\), and \(-L_ZR_X\). The square of a sum of four Hermitian operators is bounded by four times the sum of their squares. Equations (17) and (24), including the factor two in (24), therefore give for the response \(B_{I,q}\) of one spatial direction

\[
\sum_qB_{I,q}^2
\le16q^2(10+10+4+4)N^2\operatorname{Tr}X_I^2I
=28672N^2\operatorname{Tr}X_I^2I,
\qquad q=8.
\tag{25}
\]

The sum on the left uses only traceless basis elements; extending it to the full Hermitian basis adds positive squares, which is permitted in applying (17). For the last action \(L_ZR_X\), interchanging left and right gives the second estimate in (17). The spinor basis can be chosen separately for each spatial direction. Applying the nine-term square inequality after these separate estimates yields

\[
\sum_qB_q(X)^2
\le9\sum_{I,q}B_{I,q}^2
\le258048N^2R^2I.
\tag{26}
\]

Combining this with the first term of (10) proves

\[
0\le\mathcal V_1
\le C_{1,N}R^2I,
\qquad
C_{1,N}=\frac{64512N^3}{(N+1)(N+2)^2}
<64512.
\tag{27}
\]

## Adjacent consequence

Equations (10), (15), and (27) prove the ambient multiplication-operator bound

\[
\boxed{
0\le\mathcal V_A(X)\le C_*R^2I,
\qquad
C_*=213888,
\qquad N\ge3,
\quad n=N-1.
}
\tag{28}
\]

The numerical constant is deliberately loose. Its independence of rank is the useful conclusion. The result bounds the centered variance on every fermion state at every bosonic configuration; a nongibbs or nonsinglet state cannot violate (28).

For the prescribed physical input \(\rho\), let \(\bar\rho\) be the forgotten actual joint Gram–Yukawa ensemble. The completed instrument preserves the mean radius square. The exact actual separation identity therefore gives directly

\[
\begin{aligned}
0\le\Delta_{\mathrm{act}}
&=\frac{\kappa_F}{N^2a(1-a)}\langle\mathcal V_A\rangle_{\bar\rho}
\\
&\le\frac{C_*\kappa_F(N+1)^2}{3N^2(N-2)}\langle R^2\rangle_\rho
\le\frac{16C_*\kappa_F}{9N}\langle R^2\rangle_\rho.
\end{aligned}
\tag{29}
\]

The last inequality holds for all \(N\ge3\). At the established fixed-mass Gibbs radius scale \(\langle R^2\rangle=O_{m,I}(N)\), this is an \(O_{m,I,\kappa_F}(1)\) adjacent Yukawa separation cost. Dividing by \((N-1)^2-1\) gives a summable adjacent normalization. This conclusion uses the actual ensemble and does not assert that its variance equals the input variance. The finite-channel comparison from the earlier twirl remains valid but is unnecessary for this particular upper bound.

Equivalently, the original-Gibbs grade-four term in the previous decomposition obeys the one-sided estimate \(\langle\mathcal Q_A\rangle_\rho\le C_*\langle R^2\rangle_\rho=O_{m,I}(N)\). The favorable scalar subtraction in that decomposition can be retained to improve this numerical inequality, but is not needed for its rank scale. The separate scalar Gram pin, the mixed reference heat logarithm, and a complete canonical corner transport still require their own estimates. No full thermal-limit or low-temperature coefficient claim follows from (28).

## Haar flag extension

The [root's flag calculation](joint-yukawa-flag-root18.md) strengthens the adjacent consequence to every \(N>n\ge2\). Put \(d_r=r^2-1\), \(b_r=rd_r\), and \(a=b_n/b_N\). Choose a uniform nested fundamental flag \(V_N\supset V_{N-1}\supset\cdots\supset V_n\), each step conditionally Haar in its parent. Let \(F_r\) be the ambient undilated Yukawa polynomial of the complete corner \(\mathfrak{su}(V_r)\), and \(R_r^2\) its projected bosonic radius. These all act on the same full fermion space. Conditional on the parent flag through rank \(r\),

\[
\begin{gathered}
\mathbb E(F_{r-1}\mid V_N,\ldots,V_r)
=\frac{b_{r-1}}{b_r}F_r,
\qquad
M_r=\frac{b_n}{b_r}F_r,
\\
\delta_r=M_{r-1}-M_r
=\frac{b_n}{b_{r-1}}\left(F_{r-1}-\frac{b_{r-1}}{b_r}F_r\right).
\end{gathered}
\tag{30}
\]

Thus \(M_r\), read in decreasing rank, is a self-adjoint matrix-valued martingale. Each increment has conditional mean zero, so both orders of every distinct cross term vanish after expectation. The adjacent ambient bound applies inside the parent corner, tensored with the complementary fermions. The endpoint corner is Haar distributed, and \(\mathbb ER_r^2=d_rR^2/d_N\). Consequently

\[
\begin{aligned}
\mathcal V_{N,n}
&=\mathbb E(F_n-aF_N)^2
=\sum_{r=n+1}^N\mathbb E\delta_r^2
\\
&\le C_*\sum_{r=n+1}^N
\left(\frac{b_n}{b_{r-1}}\right)^2\mathbb ER_r^2I
=C_*\frac{b_n^2}{d_N}
\sum_{r=n+1}^N\frac{d_r}{b_{r-1}^2}R^2I.
\end{aligned}
\tag{31}
\]

No state invariance enters this finite-dimensional conditional expectation. The radius identity is the ordinary adjoint projection twirl. The ambient rank-\(r\) estimate uses precisely its trace-normalized generators and \(16(r^2-1)\) real corner fermions, so no rank-dependent coupling or dilation factor is inserted.

The positive coefficient in (31) has an exact telescoping comparison. Since \(b_r-b_{r-1}=3r(r-1)\),

\[
\frac{(b_n/b_{r-1})^2d_r/d_N}
{Na\left(b_n/b_{r-1}-b_n/b_r\right)}
=\frac{(r+1)^2}{3r(r-2)}
\le\frac{16}{9},
\qquad r\ge3.
\tag{32}
\]

Summing the differences in the denominator gives \(1-a\). The exact variance therefore satisfies the stronger all-rank bound

\[
\boxed{
0\le\mathcal V_{N,n}(X)
\le\frac{16C_*}{9}\,Na(1-a)R^2I,
\qquad
a=\frac{n(n^2-1)}{N(N^2-1)},
\quad N>n\ge2.
}
\tag{33}
\]

For the actual joint ensemble, the preserved radius mean now gives

\[
\boxed{
0\le\mathcal B_F(N,n)
=\frac{\kappa_F\langle\mathcal V_{N,n}\rangle_{\bar\rho}}
{N^2a(1-a)}
\le\frac{16C_*\kappa_F}{9N}\langle R^2\rangle_\rho.
}
\tag{34}
\]

At fixed positive mass and on a compact positive inverse-temperature band, this is \(O_{m,I,\kappa_F}(1)\) uniformly for all \(N>n\ge2\). Its division by \(d_n\) is \(O(n^{-2})\) uniformly in the parent rank. The scalar Gram and remaining transport questions stated above remain separate.

## Independent check

The tensor covariance, harmonic sum, three-leg identity, and adjoint matrix reduction were independently rederived in the linked covariance check. That checker and the root then fully read and passed the assembled twenty-nine-equation adjacent argument. The weighted-current author separately passed equations (17)–(29), the harmonic constants, the species normalization, and the trace-mode compression. Its own companion proof gives the sharper row bound \(3N^2-N\) through an elementary creation-matrix argument, and therefore independently supports the weaker \(5N^2\) row bound used here. Full-Fock numerical CAR checks at \(N=2,3\) corroborate the exact current identities.

The author independently rederived all eight equations of the root's flag note, including the telescoping ratio, and passed its martingale ordering and conditional corner embedding. The covariance checker then fully reread and passed the integrated thirty-four-equation note, including the all-rank conclusion. The author's final scoped checks passed for all thirty-four equation tags, mathematical delimiters, environments, local links, control characters, and whitespace. No frozen proof, status, journal, or commit was changed.
