# Integrated spin-map obstruction

This note proves a scoped obstruction for the **actual BFSS Hamiltonian after integrating all bosonic variables**. In the natural identification of its fermion Hilbert space with a matrix algebra obtained by splitting the \(+1\) and \(-1\) eigenspaces of \(\Gamma^9\), the normalized bosonic partial heat trace is not a completely positive map at **fixed \(N\ge2\), fixed \(\beta>0\), and sufficiently large scalar mass \(m\)**. No uniform threshold in \(N\) is asserted. The result neither addresses the small-mass regime of the research target nor disproves positivity of the scalar gauge-twisted heat character. It supplies no rank-limit theorem and does not exclude a different identification with a matrix algebra.

The [entry](../ENTRY.md) and [complete problem](../input/problem.md) fix the conventions. The independent checks are recorded in [integrated-spin-map-review.md](integrated-spin-map-review.md).

## Statement

Write \(d=N^2-1\) and use the ambient, center-of-mass-removed Hamiltonian \(H_{N,m}=T+V+F+M\), before singlet projection. This is the same operator used to form the gauge-twisted trace in [euclidean-sign.md](euclidean-sign.md). Put
\[
H_{\mathrm{osc}}=T+M,\qquad
Z_{\mathrm{osc}}=\operatorname{Tr}_{B}e^{-\beta H_{\mathrm{osc}}}
=[2\sinh(\beta m/2)]^{-9d},
\]
and define the fermion operator
\[
K_m(g)=Z_{\mathrm{osc}}^{-1}
\operatorname{Tr}_{B}\!\left[(U_B(g)\otimes1)e^{-\beta H_{N,m}}\right].
\tag{1}
\]
The partial trace is finite at positive \(m,\beta\). Under the identification constructed below, \(\mathcal F=\operatorname{End}(S)\), with \(D:=\dim S=2^{4d}\), and the fermionic gauge representation is \(U_F(g)=\operatorname{Ad}U_S(g)\). Consequently the scalar heat character is
\[
\Phi_m(g):=\operatorname{Tr}(U(g)e^{-\beta H_{N,m}})
=Z_{\mathrm{osc}}\operatorname{Tr}_{\operatorname{End}(S)}
\!\left[\operatorname{Ad}U_S(g)\,K_m(g)\right].
\tag{2}
\]
If every \(K_m(g)\) were completely positive, a Kraus expression \(K_m(g)(A)=\sum_rA_rAA_r^*\) would give
\[
\Phi_m(g)=Z_{\mathrm{osc}}\sum_r
|\operatorname{Tr}_S(U_S(g)A_r)|^2\ge0.
\tag{3}
\]
The proposed premise fails already at \(g=e\).

**Theorem.** In the specified \(\Gamma^9\) splitting, there is a unit vector \(w\), independent of \(m,\beta\), such that the normalized Choi matrix satisfies
\[
\boxed{\quad
\langle w,J(K_m(e))w\rangle
=-\frac{2\beta}{m^2}+O_{N,\beta}(m^{-3}).
\quad}
\tag{4}
\]
Thus \(K_m(e)\) is not completely positive for sufficiently large \(m\), at every fixed \(N\ge2,\beta>0\).

As an operator on the fermion Hilbert space, \(K_m(e)\) is positive: it is the partial trace of a positive heat operator. Complete positivity in (4) refers instead to its interpretation as a linear map on the matrix algebra \(\operatorname{End}(S)\). These are different properties. In particular, \(\Phi_m(e)>0\) throughout this example.

## Clifford identification

Set \(\gamma_{a\alpha}=\sqrt2\,\psi_\alpha^a\), so the Majoranas satisfy CAR2. With \([t^a,t^b]=if^{abc}t^c\), let \(f_a\) denote the real skew matrix \((f_a)_{bc}=f^{abc}\). The actual Yukawa sign from the problem is
\[
F(X)=\sum_{I,a}x_I^aB_{I,a},\qquad
B_{I,a}=\frac{i}{4}
\sum_{b,c,\alpha,\beta}f^{abc}\Gamma^I_{\alpha\beta}
\gamma_{b\alpha}\gamma_{c\beta}.
\tag{5}
\]
The adjoint normalization is
\[
\sum_af_af_a^{\mathsf T}=2N\,1_d.
\tag{6}
\]

Choose a real spin basis in which
\[
\Gamma^9=\begin{pmatrix}1_8&0\\0&-1_8\end{pmatrix},
\qquad
\Gamma^I=\begin{pmatrix}0&S_I\\S_I^{\mathsf T}&0\end{pmatrix}
\quad(1\le I\le8),
\]
\[
(S_1,\ldots,S_8)=(E_1,\ldots,E_7,1_8),\qquad
E_j^{\mathsf T}=-E_j,\qquad
E_iE_j+E_jE_i=-2\delta_{ij}.
\tag{7}
\]
Here the \(E_j\) form a real eight-dimensional representation of \(\mathrm{Cl}(0,7)\).

Take \(8d\) Hermitian CAR2 matrices \(c_i\) on \(S\), with \(i=(b,\alpha)\), \(1\le\alpha\le8\), and put
\[
\chi=i^{4d}c_1\cdots c_{8d},\qquad
\chi^*=\chi,\quad\chi^2=1,\quad\chi c_i=-c_i\chi.
\]
On \(\operatorname{End}(S)\), define \(L_A(X)=AX\), \(R_A(X)=XA\), and
\[
\gamma_{L,i}=L_{c_i},\qquad
\gamma_{R,i}=L_\chi R_{c_i}.
\tag{8}
\]
These \(16d\) Hermitian operators satisfy CAR2. The left Clifford matrices generate all left multiplication operators, and \(L_\chi\gamma_{R,i}=R_{c_i}\) supplies all right multiplication operators. The representation is therefore irreducible; its dimension \(D^2=2^{8d}\) makes it unitarily equivalent to the prescribed physical fermion representation. Notice the composition convention
\[
R_A R_B=R_{BA}.
\tag{9}
\]
The gauge generator becomes \(L_{Q_a}-R_{Q_a}\), where
\[
Q_a=-\frac{i}{4}\sum_{i,k}(f_a\otimes1_8)_{ik}c_ic_k.
\tag{10}
\]
The connected gauge action is therefore \(\operatorname{Ad}U_S(g)\), with \(U_S\) the corresponding spin lift.

For later use, set \(A_i=ic_i\chi\), which is Hermitian. Direct substitution in the actual sign convention (5) gives
\[
B_{9,a}=-(L_{Q_a}+R_{Q_a}),\qquad
B_{I,a}=\sum_{i,j}(C_{aI})_{ij}L_{A_i}R_{c_j},
\quad C_{aI}=\frac12f_a\otimes S_I
\quad(1\le I\le8).
\tag{11}
\]
For example, the off-diagonal spin blocks in (5) combine into
\(+(i/2)\sum(f_a\otimes S_I)_{ij}\gamma_{L,i}\gamma_{R,j}\), which is the second expression in (11). The right-multiplication reversal in (9) is responsible for the anticommutator, rather than commutator, in \(B_{9,a}\).

## Partial heat expansion

All estimates in this section are at fixed \(N,\beta\). The normalized oscillator trace has a periodic centered Gaussian path representation, with independent coordinate labels and covariance
\[
\mathbb E[X_A(s)X_B(t)]=\delta_{AB}C_m(s-t),\qquad
C_m(u)=\frac{\cosh(m(\beta/2-u))}
{2Nm\sinh(\beta m/2)}
\quad(0\le u\le\beta),
\tag{12}
\]
extended periodically. In particular,
\[
C_m(u)\ge0,\qquad
\int_0^\beta C_m(u)\,du=\frac1{Nm^2},\qquad
C_m(0)=\frac{\coth(\beta m/2)}{2Nm}.
\tag{13}
\]
The matrix-valued oscillator Feynman–Kac formula gives
\[
K_m(e)=\mathbb E[e^{-\mathcal V}\mathcal T_F],\qquad
\mathcal V=\int_0^\beta V(X_s)\,ds\ge0,\qquad
\mathcal T_F=\mathcal T\exp\!\left(-\int_0^\beta F(X_s)\,ds\right).
\tag{14}
\]
At fixed rank, the quartic is nonnegative and the fermion potential is linear with finite-dimensional coefficients. Completing the scalar quadratic bound for \(\|F(X)\|\) supplies the usual integrable domination for (14).

Let \(b_N=\sum_{I,a}\|B_{I,a}\|^2<\infty\). Odd Dyson terms vanish after Gaussian expectation. Wick contraction, positivity of \(C_m\), and operator norm submultiplicativity bound the averaged term of order \(2q\) by
\[
\frac1{q!}\left(\frac{b_N\beta}{2Nm^2}\right)^q.
\tag{15}
\]
Indeed, after bounding the matrix products, the sum over pairings is symmetric in the \(2q\) time variables. The ordered simplex integral is its full-cube integral divided by \((2q)!\); each pairing gives \((\beta/(Nm^2))^q\), and there are \((2q-1)!!\) pairings. This also justifies summing the averaged Dyson series in norm. The second-order term is exact, so
\[
\mathbb E\mathcal T_F
=1+\frac{\beta}{2Nm^2}\sum_{I,a}B_{I,a}^2+O(m^{-4}).
\tag{16}
\]

The one-time Gaussian quartic expectation is
\[
\mathbb E\mathcal V
=\frac{9\beta d}{m^2}\coth^2(\beta m/2).
\tag{17}
\]
For verification, each ordered \(I\ne J\) has
\(\mathbb E\|[X_I,X_J]\|_{\mathrm{HS}}^2=2Nd\,C_m(0)^2\); multiplication by \(N/4\) and summation over the \(72\) ordered pairs gives (17).

Put \(\mathcal J=\int_0^\beta\|F(X_s)\|\,ds\). Gaussian scaling, Jensen's inequality in time, and fixed-rank Gaussian exponential moments give
\[
\mathbb E\mathcal V^r=O(m^{-2r}),\qquad
\mathbb Ee^{2\mathcal J}=O(1),\qquad
\mathbb E[\mathcal J^4e^{2\mathcal J}]=O(m^{-2}).
\tag{18}
\]
Here \(V\) is homogeneous of degree four, \(\|F(X)\|\le C_N|X|\), and \(C_m(0)=O(m^{-1})\). These facts give the displayed bounds directly, without an assumption on independence at different times; for the last bound, use \(\mathbb E\mathcal J^8=O(m^{-4})\), \(\mathbb Ee^{4\mathcal J}=O(1)\), and Cauchy–Schwarz. The exact mixed-remainder identity is
\[
\begin{aligned}
K_m(e)-\mathbb E\mathcal T_F+\mathbb E\mathcal V\,1
={}&\mathbb E(e^{-\mathcal V}-1+\mathcal V)\,1\\
&+\mathbb E[(e^{-\mathcal V}-1)(\mathcal T_F-1)].
\end{aligned}
\tag{19}
\]
The first term has norm at most \(\mathbb E\mathcal V^2/2=O(m^{-4})\). The scalar factor in the second term is even under \(X\mapsto-X\), so all odd Dyson terms cancel after expectation. Bounding the remaining terms by their ordered exponential series gives
\[
\begin{aligned}
\left\|\mathbb E[(e^{-\mathcal V}-1)(\mathcal T_F-1)]\right\|
&\le\mathbb E[\mathcal V(\cosh\mathcal J-1)]\\
&\le\frac12(\mathbb E\mathcal V^2)^{1/2}
\left(\mathbb E[\mathcal J^4e^{2\mathcal J}]\right)^{1/2}
=O(m^{-3}).
\end{aligned}
\]
Combining (16)–(19), including the exponentially small difference \(\coth^2(\beta m/2)-1\), proves the operator-norm expansion
\[
\boxed{\quad
K_m(e)=1+\frac1{m^2}
\left[\frac{\beta}{2N}\sum_{I,a}B_{I,a}^2-9\beta d\,1\right]
+O_{N,\beta}(m^{-3}).
\quad}
\tag{20}
\]
No uniformity in rank or passage toward \(m=0\) follows from this expansion.

## Choi calculation

Use the normalized Choi convention
\[
|\Omega\rangle=D^{-1/2}\sum_{r=1}^D|r\,r\rangle,\qquad
J(\Phi)=(\operatorname{id}\otimes\Phi)(|\Omega\rangle\langle\Omega|),
\qquad |A\rangle=(1\otimes A)|\Omega\rangle.
\tag{21}
\]
Thus \(J(L_A R_B)=|A\rangle\langle B^*|\) and \(J(1)=|\Omega\rangle\langle\Omega|\). Let
\[
O_{ik}=ic_ic_k\quad(i<k).
\]
These are traceless Hermitian matrices with
\(D^{-1}\operatorname{Tr}(O_{ik}O_{jl})=\delta_{(ik),(jl)}\). Their Choi vectors are therefore orthonormal and perpendicular to \(\Omega\). Let \(P_2\) project onto their span.

For a skew matrix \(A\), let \(\operatorname{upper}(A)\) be the vector of entries \(A_{ik}\), \(i<k\). For an arbitrary matrix \(C\), write
\[
(\Lambda^2C)_{(ik),(jl)}
=C_{ij}C_{kl}-C_{il}C_{kj}.
\tag{22}
\]
Define \(q_a=\operatorname{upper}(f_a\otimes1_8)\). Equation (10) reads
\(Q_a=-\frac12\sum_{i<k}(q_a)_{ik}O_{ik}\).
Squaring the first expression in (11) gives one-sided terms \(L_{Q_a^2}+R_{Q_a^2}\), whose Choi matrices vanish after compression by \(P_2\), and \(2L_{Q_a}R_{Q_a}\). Hence its compressed Choi matrix is \(\frac12q_aq_a^{\mathsf T}\).

For \(B=\sum C_{ij}L_{A_i}R_{c_j}\), one has \(A_iA_k=c_ic_k\) when \(i\ne k\), and (9) reverses the order of the two right Clifford factors. Terms with exactly one repeated index cancel by symmetry. Grouping the four terms for \(i<k,j<l\) gives the exact formula
\[
B^2=\|C\|_{\mathrm{HS}}^2\,1+
2\sum_{i<k,j<l}
(C_{ij}C_{kl}-C_{il}C_{kj})L_{O_{ik}}R_{O_{jl}}.
\tag{23}
\]
Consequently \(P_2J(\sum B_{I,a}^2)P_2\), in this orthonormal basis, is
\[
\mathcal M=\frac12\sum_a
\left[q_aq_a^{\mathsf T}
+\sum_{I=1}^8\Lambda^2(f_a\otimes S_I)\right].
\tag{24}
\]
Both the factor \(1/2\) and the positive sign of the exterior-square term follow from (11), (22), and the reversed right multiplication in (23).

Fix \(j\in\{1,\ldots,7\}\), and put
\[
W=1_d\otimes E_j,\qquad
v=\operatorname{upper}(W),\qquad
\|v\|^2=4d.
\]
The tensor trace gives \(q_a^{\mathsf T}v=0\). Also \(\Lambda^2C\) acts on the upper entries of a skew matrix \(W\) as \(W\mapsto CWC^{\mathsf T}\). The Clifford relations imply
\[
\sum_{I=1}^8 S_I E_jS_I^{\mathsf T}
=E_j+E_j-6E_j=-4E_j.
\tag{25}
\]
Together with (6), equations (24)–(25) give the exact eigenvector identity
\[
\mathcal Mv=-4Nv.
\tag{26}
\]
Therefore the unit Choi vector
\[
w=(4d)^{-1/2}\sum_{i<k}v_{ik}|O_{ik}\rangle
\]
obeys \(w\perp\Omega\) and
\[
\left\langle w,J\!\left(\sum_{I,a}B_{I,a}^2\right)w\right\rangle=-4N.
\tag{27}
\]

Finally, normalized Choi reshuffling gives, for any linear map \(R\) on \(\operatorname{End}(S)\),
\[
\|J(R)\|_{\mathrm{HS}}=\frac1D\|R\|_{\mathrm{HS}}
\le\|R\|_{\mathrm{op}}.
\tag{28}
\]
The last operator norm uses the Hilbert–Schmidt Hilbert space \(\operatorname{End}(S)\), whose dimension is \(D^2\). Thus the operator-norm remainder in (20) controls its Choi witness with the same order. The witness expectation is real without an assumption that \(K_m(e)\) preserves Hermitian matrices: write \(w=|W_w\rangle\), with \(W_w=(4d)^{-1/2}\sum_{i<k}v_{ik}O_{ik}\) Hermitian, and expand in matrix units to obtain
\[
\langle w,J(K_m(e))w\rangle
=D^{-2}\operatorname{Tr}_{\operatorname{End}(S)}
\left[(L_{W_w}R_{W_w})K_m(e)\right]\in\mathbb R.
\tag{29}
\]
Both factors in this finite-dimensional operator trace are self-adjoint. The scalar superoperator terms in (20) have Choi support on \(\Omega\) and contribute zero against \(w\). Equation (27) then proves (4), with a strictly negative real witness for sufficiently large \(m\).

## Scope

The obstruction concerns the actual integrated operator \(K_m(e)\), so it is stronger than showing that an individual Euclidean path or a pointwise Yukawa exponential fails the same positivity test. It excludes the proposed completely positive family \(K_m(g)\) in the natural splitting, in the specified large-mass regime. It does not establish a negative value of \(\Phi_m(g)\), a sign penalty for the singlet partition function, failure of any target limit, or an obstruction for every alternative matrix-algebra identification. The total-charge comparison needed for the prescribed small-mass planar limit remains unresolved.
