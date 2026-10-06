# Rank-one Yukawa covariance check

Lacia independently read the [rank-one task](joint-yukawa-rank-one-task18.md), [entry](../ENTRY.md), prescribed [problem](../input/problem.md), and complete [twirl](joint-yukawa-twirl18.md) and [separation check](joint-yukawa-separation-check18.md). This note owns only this file. It verifies the three-leg deletion identity, computes the full rank-one covariance, and bounds its degree-two harmonic Yukawa contribution by a rank-independent multiple of the radius square. The remaining adjoint response is explicit and positive; this note does not bound it by a rank-independent radius square.

## Deletion identity

Use \(d=N^2-1\), \(\operatorname{Tr}(t^at^b)=\delta_{ab}\), and
\[
[t^a,t^b]=if^{abc}t^c,
\qquad
\{t^a,t^b\}=\frac{2\delta_{ab}}N I+d_{abc}t^c.
\tag{1}
\]
The symbol \(d\) without indices denotes dimension, whereas \(d_{abc}\) denotes the symmetric tensor. Let \(p=|v\rangle\langle v|\), \(A_a=\operatorname{Tr}(pt^a)\), and
\[
K_{ab}=\frac{\delta_{ab}}N+\frac12d_{abc}A_c-A_aA_b.
\tag{2}
\]
For traceless Hermitian \(Y,Z\), direct trace pairing gives
\[
\langle Y,KZ\rangle
=\operatorname{Tr}Y\left[\frac12(pZ+Zp)-pZp\right].
\qquad
K=\frac12P_{\mathrm{off}},
\quad
P_{\mathrm{off}}Z=pZ+Zp-2pZp.
\tag{3}
\]
Thus \(K\) is one half the orthogonal projection onto the real \(2(N-1)\)-dimensional off-diagonal tangent space.

For a real symmetric color matrix \(S\), define
\[
(LS)_{abc}=S_{ae}f^{ebc}+S_{be}f^{aec}+S_{ce}f^{abe}.
\tag{4}
\]
At a coordinate projector, decompose the Lie algebra into the complete \(\mathfrak{su}(N-1)\) corner, the commuting diagonal line, and the off-diagonal space. A nonzero structure constant either has all three legs in the corner or has exactly two off-diagonal legs. This follows directly from the block commutator: a bracket of two off-diagonal matrices is block diagonal; a bracket of a block-diagonal and an off-diagonal matrix is off diagonal; the extra diagonal line commutes with the corner. Therefore
\[
\boxed{f-T_{I-p}=LK.}
\tag{5}
\]
The two off-diagonal legs each receive weight \(1/2\). Equivariance proves (5) for every rank-one projector. This argument fixes the index signs without expanding a cubic corner trace.

For adjacent deletion the coefficient simplifies exactly to
\[
a=\frac{N-2}{N+1},
\qquad
\mathbb EK=\frac1{N+1}I_d,
\qquad
\mathbb E LK=\frac3{N+1}f=(1-a)f.
\tag{6}
\]

## Projector moment

Put \(D_4=N(N+1)(N+2)(N+3)\). Unitary invariance and trace normalization on the symmetric tensor power give the elementary pure-projector moment
\(\mathbb Ep^{\otimes r}=\sum_{\pi\in S_r}V_\pi/[N(N+1)\cdots(N+r-1)]\). Contracting with traceless generators yields
\[
\begin{aligned}
\mathbb EA_a&=0,
&\mathbb EA_aA_b&=\frac{\delta_{ab}}{N(N+1)},\\
\mathbb EA_aA_bA_c
&=\frac{d_{abc}}{N(N+1)(N+2)},\\
\mathbb EA_aA_bA_cA_e
&=\frac1{D_4}\left[
\frac{N+2}{N}
(\delta_{ab}\delta_{ce}+\delta_{ac}\delta_{be}+\delta_{ae}\delta_{bc})
\right.\\[-2mm]
&\hspace{23mm}\left.
+\frac12(d_{abq}d_{ceq}+d_{acq}d_{beq}+d_{aeq}d_{bcq})\right].
\end{aligned}
\tag{7}
\]
For the fourth moment, the three permutations with cycle type \((2,2)\) give the Kronecker terms. The six four-cycles give an additional \(2/N\) times their sum and one half the displayed symmetric-tensor sum. Permutations with a singleton give zero.

Define the degree-two harmonic coefficient
\[
H_{ab}=A_aA_b-\frac{\delta_{ab}}{N(N+1)}
-\frac{d_{abe}A_e}{N+2}.
\tag{8}
\]
Then \(\mathbb EH=0\), \(\mathbb E(H_{ab}A_c)=0\), and
\[
K-\mathbb EK=\frac{N}{2(N+2)}d_{abe}A_e-H_{ab}.
\tag{9}
\]
The degree-one coefficient in (9) is not \(dA/2\); the degree-one component of \(AA\) must be removed first.

## Covariance projector

All matrix inner products in this note sum over every ordered pair of color indices. On real symmetric color matrices set
\[
\begin{aligned}
(P_2)_{ab,ce}
={}&\frac{N+2}{4N}(\delta_{ac}\delta_{be}+\delta_{ae}\delta_{bc})
-\frac{N+2}{2N(N+1)}\delta_{ab}\delta_{ce}\\
&+\frac18(d_{acq}d_{beq}+d_{aeq}d_{bcq})
-\frac{N+4}{8(N+2)}d_{abq}d_{ceq}.
\end{aligned}
\tag{10}
\]
The generator completeness identity
\[
\sum_a(t^a)_{ij}(t^a)_{kl}
=\delta_{il}\delta_{jk}-\frac1N\delta_{ij}\delta_{kl}
\tag{11}
\]
gives, by contraction, \(P_2^*=P_2\), \(P_2^2=P_2\), \(P_2I_d=0\), and \(P_2(d_{abq})=0\). Its trace is
\[
\operatorname{rank}P_2=\frac{N^2(N-1)(N+3)}4.
\tag{12}
\]
One can avoid any representation label: (10) defines the orthogonal projector needed below. Its range is the usual degree-two projective harmonic representation, with highest weight twice the highest root. For \(N=2\), (10) is precisely the projection onto symmetric traceless \(3\times3\) matrices.

Equations (7)–(8) give directly
\[
\begin{aligned}
\mathbb E(H_{ab}H_{ce})
&=\mathbb E(A_aA_bA_cA_e)
-\frac{\delta_{ab}\delta_{ce}}{N^2(N+1)^2}
-\frac{d_{abq}d_{ceq}}{N(N+1)(N+2)^2}\\
&=\frac4{D_4}(P_2)_{ab,ce}.
\end{aligned}
\tag{13}
\]
For \(N>2\), the symmetric adjoint projector and the exact centered covariance are
\[
\begin{gathered}
(P_1)_{ab,ce}=\frac{N}{2(N^2-4)}d_{abq}d_{ceq},\\
\boxed{
\mathbb E[(K-\mathbb EK)\otimes(K-\mathbb EK)]
=\lambda_1P_1+\lambda_2P_2,
\quad
\lambda_1=\frac{N-2}{2(N+1)(N+2)},
\quad
\lambda_2=\frac4{D_4}.
}
\end{gathered}
\tag{14}
\]
For \(N=2\), use \(P_1=0\). Here \(d_{abq}d_{abr}=2(N^2-4)\delta_{qr}/N\), another immediate consequence of (11). The scalar component and every component orthogonal to these two ranges have zero covariance. The two nonzero covariance scales are therefore \(N^{-1}\) and \(N^{-4}\), respectively. As an independent trace check,
\[
\mathbb E\|H\|^2=\frac{N(N-1)}{(N+1)(N+2)}
=\lambda_2\operatorname{rank}P_2.
\tag{15}
\]

## Three-leg contraction check

Let \(D^q_{ab}=f^{qab}\), so \(D^q\) is real skew. The color Casimir acting on symmetric matrices is
\(\mathscr C S=-\sum_q[D^q,[D^q,S]]\). Expanding (4), using \(\sum_q(D^q)^2=-2NI_d\), gives
\[
\|LS\|^2=18N\|S\|^2-3\langle S,\mathscr CS\rangle.
\tag{16}
\]
For example, each of the three square terms contributes \(2N\|S\|^2\). The common cross contraction is \(-\sum_q\operatorname{Tr}(SD^qSD^q)\), while \(\langle S,\mathscr CS\rangle=4N\|S\|^2+2\sum_q\operatorname{Tr}(SD^qSD^q)\). These formulas fix both the factor three and the sign in (16).

Contraction with (10)–(11) gives \(\mathscr CP_1=2NP_1\) and \(\mathscr CP_2=4(N+1)P_2\). Hence
\[
L^*L\big|_{\operatorname{Ran}P_1}=12NI,
\qquad
L^*L\big|_{\operatorname{Ran}P_2}=6(N-2)I.
\tag{17}
\]
The two image spaces are orthogonal. The total trace of the deleted-tensor covariance is consequently
\[
12N\lambda_1d+6(N-2)\lambda_2\operatorname{rank}P_2
=\frac{6N(N-1)(N-2)}{N+1}
=2Nd\,a(1-a),
\tag{18}
\]
in agreement with the completed full-corner twirl. At \(N=2\), the harmonic covariance in \(K\) is annihilated by \(L\), consistently with deletion to the zero Lie algebra.

## Positive response decomposition

Use the CAR and gamma normalization in the [current proof](pinned-yukawa-current18.md). Write
\[
\begin{gathered}
M=\sum_I\Gamma^I\otimes D_{X_I},
\qquad
\mathcal L(B)=\frac i2\psi^{\mathsf T}B\psi,
\qquad
\widehat S=I_{16}\otimes S,\\
\mathcal R_X(S)
=\mathcal L\!\left(\sum_I\Gamma^I\otimes D_{SX_I}
+\widehat SM+M\widehat S\right).
\end{gathered}
\tag{19}
\]
This is exactly the Yukawa contraction of \(LS\). No fermion leg is discarded. Let \(S_\mu\) be an orthonormal basis of \(\operatorname{Ran}P_2\), and define the Hermitian adjoint response
\(B_q(X)=\mathcal R_X(d_q)\), where \((d_q)_{ab}=d_{abq}\). Equations (9), (13), and (14) then prove the exact positive decomposition
\[
\boxed{
\begin{aligned}
\mathcal V_A
&=\frac{N}{4(N+1)(N+2)^2}\sum_q B_q(X)^2+\mathcal V_2(X),\\
\mathcal V_2(X)
&=\frac4{D_4}\sum_\mu\mathcal R_X(S_\mu)^2\ge0.
\end{aligned}}
\tag{20}
\]
The coefficient in the first line uses \(\lambda_1/[2(N^2-4)/N]\). Equation (20) already uses the centered covariance; it retains the subtraction \(-(1-a)^2F^2\) from \(\mathbb EF_R^2\). There is no omission of that favorable term.

## Harmonic bound

Split \(\mathcal R_X=\mathcal R_b+\mathcal R_f\) according to the first term and the two anticommutator terms in (19). Summing over a complete orthonormal basis of real symmetric matrices and using the contraction of an orthogonal projection gives
\[
\sum_\mu\mathcal R_b(S_\mu)^2
\le R^2\sum_{I,a}(J_I^a)^2.
\tag{21}
\]
Indeed before symmetric projection the response coefficients are \(\sum_Ix_I^bJ_I^a\); vector Cauchy–Schwarz, first in \(I\) and then summed in \(a,b\), proves (21). Restricting to the harmonic subspace only decreases the sum of squares.

Let \(m_F=16d\) be the Majorana one-particle dimension. The real Hilbert–Schmidt norm of \(\widehat S\) is \(4\|S\|_{\rm HS}\), so the linear map
\(S\mapsto\widehat SM+M\widehat S\) has Hilbert–Schmidt operator norm at most \(8\|M\|_{\rm op}\). For a full orthonormal basis \(E_\nu\) of real skew \(m_F\times m_F\) matrices, the CAR imply
\[
\sum_\nu\mathcal L(E_\nu)^2
=\frac{m_F(m_F-1)}{16}I.
\tag{22}
\]
To check the factor, take \(E_{uv}=(e_ue_v^{\mathsf T}-e_ve_u^{\mathsf T})/\sqrt2\), with \(u<v\). Its lift has square \(I/8\), and there are \(m_F(m_F-1)/2\) such matrices. Applying the positive Gram-matrix inequality for the response map before taking its Clifford lift gives
\[
\sum_\mu\mathcal R_f(S_\mu)^2
\le4m_F(m_F-1)\|M\|_{\rm op}^2I.
\tag{23}
\]
This avoids a separate many-body norm for every response.

Use \((A+B)^2\le2A^2+2B^2\), the established current bound \(\sum_{I,a}(J_I^a)^2\le240NdI\), and \(\|M\|_{\rm op}^2\le18R^2\). Equations (20)–(23) imply
\[
\boxed{
0\le\mathcal V_2(X)
\le C_N R^2I,
\qquad
C_N=\frac{4[480Nd+144m_F(m_F-1)]}{D_4}
<149376.
}
\tag{24}
\]
The deliberately loose numerical constant is uniform in \(N\). The improvement is the scale \(R^2\), obtained because \(\lambda_2=O(N^{-4})\) compensates the full summed Clifford bound \(O(N^4R^2)\). This argument uses no Gibbs property and is valid on the complete ambient fermion factor.

Thus the harmonic contribution gives an \(O(1)\) adjacent separation cost whenever the established thermal radius moment \(\langle R^2\rangle=O(N)\) holds. The remaining task is to bound the first positive sum in (20), whose coefficient is asymptotic to \(1/(4N^2)\). A bound \(\sum_qB_q(X)^2\le C N^2R^2I\) would prove the all-state target; it is not proved in this note.

## Adjoint matrix identity

There is a concrete matrix form for that remaining response. On traceless Hermitian matrices define \(P_0Y=Y-\operatorname{Tr}(Y)I/N\), \(L_ZY=ZY\), and \(R_ZY=YZ\). The conventions in (19) give \(D_X=i\operatorname{ad}_X\) and \(d_Z=P_0(L_Z+R_Z)P_0\). Direct multiplication proves
\[
\boxed{
D_{d_ZX}+\{d_Z,D_X\}
=2iP_0\left[\operatorname{ad}_{XZ+ZX}+L_XR_Z-L_ZR_X\right]P_0.
}
\tag{25}
\]
In particular multiplying the left side by \(i\) introduces a minus sign on the displayed bracket. The identity follows from
\(\{L_Z+R_Z,L_X-R_X\}=\operatorname{ad}_{XZ+ZX}+2L_XR_Z-2L_ZR_X\), with the extra \(\operatorname{ad}_{XZ+ZX}\) supplied by the first term. Trace projections commute through the commutator terms as required. This reduces the adjoint response to explicit left and right matrix actions and is suitable for a separate complex-fermion estimate.

## Numerical check and scope

An independent NumPy calculation using trace-orthonormal generalized Gell-Mann generators checked (5), (10), (16), harmonic support, and (25) for \(N=2,3,4,5\). The projector ranks were \(5,27,84,200\). The largest entrywise projector-idempotence error was below \(5.6\times10^{-16}\), the deletion-identity error below \(1.2\times10^{-15}\), and the adjoint matrix-identity error below \(8.2\times10^{-15}\). The absolute quadratic-form error in (16) was below \(1.1\times10^{-11}\); its larger absolute size reflects unnormalized random test matrices. These numerical checks corroborate the derivations and do not replace them.

The exact covariance and harmonic bound are established here. A uniform bound for the adjoint response, an original-Gibbs improvement if that bound fails, the separate Gram separation cost, and the full low-temperature problem remain outside this note. No frozen proof, status, journal, or commit was changed.

## Complete assembly review

Lacia subsequently read every equation and supporting paragraph of the completed [adjacent Yukawa variance assembly](joint-yukawa-rank-one-bound18.md), equations (1)–(29), and the complete [weighted fermion current proof](weighted-fermion-car-bound18.md). The assembly with constant \(C_*=213888\) passes this independent review. The adjoint response left open above is now bounded by that assembly; the separate Gram and transport problems remain open.

### Covariance and harmonic part

Assembly equations (1)–(10) agree with the independently derived conventions, tangent projection, pure-projector covariance, and centered response decomposition in this note. In particular the covariance coefficient is \(N/[4(N+1)(N+2)^2]\), and the deleted mean square \(9F^2/(N+1)^2\) is subtracted before the covariance is contracted. Assembly equations (11)–(15) reproduce the proved harmonic sum bound with the same factors \(240\), \(18\), and \(m_F(m_F-1)/16\). All these equations pass.

### Weighted current

For assembly equation (18), direct CAR expansion independently gives
\[
\sum_{j,k}c_{ij}^{\dagger}c_{ik}c_{lk}^{\dagger}c_{lj}
=(N\delta_{il}+1)n_i-E_{il}E_{li}.
\]
Multiplication by \(x_ix_l\) and summation give exactly the displayed row–column identity, including its middle trace term and negative last term. For nonnegative \(x_i\), every \(x_ix_lE_{il}E_{li}\) is positive. The claimed \(2N^2\operatorname{Tr}X^2\) estimate on the positive cone and the \(4N^2\operatorname{Tr}X^2\) bound for general Hermitian \(X\) follow without an absolute bound on the cross contraction.

For assembly equations (19)–(22), the trace-normalized \(U(k)\) Casimir is \(\sum_i\nu_i(\nu_i+k+1-2i)\), as follows by applying the diagonal and raising–lowering terms on a highest-weight vector. The last-row sum contains two copies of its occupation square; the Casimir difference contains one. This proves the sign and the extra \(+r^2\) in (21). Independently expanding the Casimir difference gives
\[
\sum_{i<N}(\lambda_i-\mu_i)(\lambda_i+\mu_i+N-2i)
+\sum_{i<N}\lambda_i+\lambda_N^2-(N-1)\lambda_N.
\]
The occupation rectangle \(0\le\lambda_i\le N\), interlacing \(\mu_i\le\lambda_i\), and \(\sum_{i<N}(\lambda_i-\mu_i)=r-\lambda_N\le N\) give its stated upper bound \(4N^2\). Thus \(S_i\le5N^2I\) and the completeness calculation in (23) give the claimed constant \(10\). The species reduction costs \(q\) from operator Cauchy–Schwarz and another \(q\) from summing the one-species bound, so \(q^2\) is correct. Signs of the species do not alter this argument. The bounds after interchanging left and right follow by the unitary transpose map on the full matrix one-particle space. Assembly equations (16)–(23) all pass.

The linked weighted-current note supplies a separate proof avoiding branching. Its creation matrix \(C_{ja}=c_{ja}^{\dagger}\) has positive square \(M=CC^{\dagger}=[E_{jk}]\). The generators \(G_{ab}=I\otimes E_{ab}-e_{ba}\otimes I\) commute with \(M\). On each \(M\)-eigenspace a maximal weight vector for a strictly decreasing diagonal combination is killed by every \(G_{ab}\), \(a<b\). If \(r\) is its first nonzero row component, the eigenvector equation gives \(\lambda\psi_r=(E_{rr}+n-r)\psi_r\), proving \(\|C\|^2\le n+m-1\). The index transpose in \(e_{ba}\), the positive sign of \(n-r\), and the component equation all check directly.

Applying this creation-matrix inequality to a row annihilation column gives \(\sum_jE_{ij}E_{ji}\le(n+m-1)E_{ii}\). Applying it again to hole modes gives \(\sum_jE_{ji}E_{ij}-2mE_{ii}+m^2I\le(n+m-1)(mI-E_{ii})\). Their sum proves the stronger \(S_i\le m(n+2m-1)I\), hence \(S_i\le(3N^2-N)I\) in the matrix case. The row-filled state attains this last constant. This independent route confirms the assembly's weaker constant \(5N^2\) and does not require changing it.

### Compression and normalization

Assembly equation (24) is exactly the matrix identity (25) independently derived above. For one spatial direction, the real gamma matrix has eight eigenvalues of each sign. Pairing within the two sectors gives four complex species per sign and eight in total. With \(c=(\chi_1+i\chi_2)/\sqrt2\) and real skew \(B\), CAR expansion gives
\[
ic^{\dagger}Bc
=\frac i2\left(\chi_1^{\mathsf T}B\chi_1+
\chi_2^{\mathsf T}B\chi_2\right).
\]
The cross terms cancel; there is no scalar normal-ordering correction. Consequently the factor \(q=8\) and the coefficient minus two multiplying the Hermitian bracket in (24) are both correct.

The complexification of the trace-orthonormal real adjoint color basis is the complex traceless matrix space. Adjoining one empty trace mode per complex species embeds its entire exterior Fock space isometrically into the full matrix Fock space. Compressing \(\mathrm d\Gamma(H)\) to that subspace gives exactly \(\mathrm d\Gamma(P_0HP_0)\). For any Hermitian full-space operator \(T\),
\[
J^*T^2J-(J^*TJ)^2
=J^*T(I-JJ^*)TJ\ge0.
\]
This proves the needed direction of the square-compression inequality. It applies equally to the signed species sum and does not impose a fermionic singlet constraint or discard any adjoint mode.

Each of the four one-particle terms in the bracket in (24) is Hermitian for Hermitian \(X,Z\). The coefficient minus two contributes a factor four on squaring, and the four-term operator square inequality contributes another factor four. The constants in (25)–(27) are therefore
\[
16\cdot8^2(10+10+4+4)=28672,
\qquad
9\cdot28672=258048,
\qquad
258048/4=64512.
\]
The separate gamma diagonalization for each spatial direction is legitimate because each resulting operator inequality holds on the entire same fermion factor. The nine-term square inequality then combines them. Extending the traceless \(Z\)-sum to the full Hermitian basis adds positive squares, in the required upper-bound direction. All compression steps and assembly equations (24)–(27) pass.

### Actual ensemble

The harmonic and adjoint constants add to \(149376+64512=213888\), proving (28) as an ambient pointwise multiplication inequality. No thermal premise or gauge constraint enters that bound. Integrating it in the actual forgotten joint ensemble is legitimate; the established instrument preserves \(\langle R^2\rangle\), which is finite. The adjacent coefficient gives \(a(1-a)=3(N-2)/(N+1)^2\), so the first upper coefficient in (29) is exact. Its final bound is equivalent to
\[
16N(N-2)-3(N+1)^2=(N-3)(13N+1)\ge0,
\qquad N\ge3.
\]
Thus (29) holds at the endpoint \(N=3\) and every higher rank. The established Gibbs scaling \(\langle R^2\rangle=O(N)\) gives an actual \(O(1)\) adjacent Yukawa separation allowance and an \(O(N^{-2})\) normalized allowance. No equality between the input and actual variances is used. The concluding one-sided \(O(N)\) original-Gibbs grade-four estimate follows by subtracting the nonnegative scalar part of the exact variance. The assembly's explicit exclusion of the separate Gram and full transport conclusions is correct.

All twenty-nine assembly equations, their finite-dimensional domain uses, and the final scope statement pass this full independent read. No counterexample or unresolved step was found within the proved adjacent Yukawa claim.

## Nested flag check

The assembly author subsequently proposed a fixed-deletion extension, which also passes independently. Let \(N>n\ge2\), let \(F_r\) be the undilated Yukawa operator of the rank-\(r\) complete corner along a Haar nested flag, and put \(b_r=r(r^2-1)\). Conditional on the flag down to rank \(r\), the next subcorner is Haar within that corner. The already verified adjacent twirl gives
\[
\mathbb E(F_{r-1}\mid\mathscr F_r)
=a_rF_r,
\qquad
a_r=\frac{r-2}{r+1}=\frac{b_{r-1}}{b_r}.
\]
Here the filtration increases as rank decreases. Thus \(F_r/b_r\) is a self-adjoint matrix-valued martingale in increasing flag depth. Its increments
\[
D_r=\frac{F_{r-1}-a_rF_r}{b_{r-1}}
\]
have conditional mean zero. For distinct increments, conditioning the later increment on the earlier flag makes both ordered cross expectations vanish, even though the operators need not commute. Telescoping and matrix-valued martingale orthogonality therefore give
\[
\mathcal V_{N,n}
=b_n^2\sum_{r=n+1}^{N}\mathbb ED_r^2
\le C_*\sum_{r=n+1}^{N}
\left(\frac{b_n}{b_{r-1}}\right)^2\mathbb E R_r^2 I
\le C_*(N-n)R^2I.
\]
The conditional adjacent bound applies to the entire corner fermion factor and acts as the identity on its complement. There are \(16(r^2-1)\) corner Majoranas, an even number, so the even quadratic operators have the standard tensor-factor realization without a residual fermion-parity issue. The bosonic argument is its orthogonal color projection, with radius \(R_r^2\le R^2\); all color generators retain the trace-one normalization. No singlet compression, rank dilation, or thermal property is needed in this argument.

The final rank-\(n\) corner is Haar distributed in the ambient rank-\(N\) space. Its mean coefficient is \(b_n/b_N\), so the final covariance is precisely the original \(\mathcal V_{N,n}\). One may additionally use the exact intermediate expectation \(\mathbb ER_r^2=(r^2-1)R^2/(N^2-1)\), although the stated bound does not require it. At every fixed deletion \(k=N-n\), \(N^2a(1-a)\sim3kN\), so radius preservation gives an actual \(O_k(1)\) Yukawa separation cost at the established Gibbs radius scale. The endpoint \(n=1\), where \(b_n=0\), is excluded and is not needed for this conclusion.

### Uniform rank coefficient

The complete eight-equation [root flag extension](joint-yukawa-flag-root18.md) was subsequently read and independently checked. All eight equations pass. It strengthens the preceding fixed-deletion bound by retaining the intermediate projection expectation. Set \(d_r=r^2-1\), \(b_r=rd_r\), and \(a=b_n/b_N\). The exact coefficient ratio in its equation (6) reduces, with \(b_r-b_{r-1}=3r(r-1)\), to
\[
\frac{(b_n/b_{r-1})^2d_r/d_N}
{Na(b_n/b_{r-1}-b_n/b_r)}
=\frac{d_rb_r}{b_{r-1}(b_r-b_{r-1})}
=\frac{(r+1)^2}{3r(r-2)}
\le\frac{16}{9}.
\]
The last inequality is exactly \((r-3)(13r+1)\ge0\), valid for every step \(r\ge3\). The positive differences telescope to \(1-a\). Consequently the stronger fully uniform conclusions are
\[
0\le\mathcal V_{N,n}(X)
\le\frac{16C_*}{9}Na(1-a)R^2I,
\qquad
0\le\mathcal B_F(N,n)
\le\frac{16C_*\kappa_F}{9N}\langle R^2\rangle_\rho,
\qquad N>n\ge2.
\]
The latter bound holds in the actual complete joint ensemble because the separation identity is exact and the mean radius square is preserved. At the established Gibbs radius scale its constant is uniform in both ranks. Normalization by \(d_n\) gives \(O(n^{-2})\) uniformly in the parent rank. The previous fixed-deletion statement is therefore valid but weaker; no additional Gibbs moment or variance-preservation assertion was needed for this improvement.

The final integrated [assembly](joint-yukawa-rank-one-bound18.md) was then fully reread through equation (34), including its revised opening and independent-check text. Equations (30)–(34) faithfully incorporate the verified flag derivation: martingale orientation, conditional corner CAR dimension, both cross-product orders, marginal radius twirl, exact ratio, telescope, and actual-ensemble normalization all pass. Together with the earlier complete review of (1)–(29), this completes the independent read of all thirty-four equations. The final claimed uniform rank-pair Yukawa estimate is proved within the stated scope; no mathematical qualification remains for that estimate.
