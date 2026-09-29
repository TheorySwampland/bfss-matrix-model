# Independent review of the integrated spin map

This review checks [the integrated spin-map obstruction](integrated-spin-map-obstruction.md) against [the specified Hamiltonian](../input/problem.md). The result concerns the natural \(\Gamma^9\) splitting, fixed \(N\ge2\), fixed \(\beta>0\), and sufficiently large positive scalar mass. It proves failure of complete positivity of one precisely defined bosonic partial thermal map. It gives no small-mass conclusion, no scalar heat-character sign conclusion, and no rank-limit theorem.

The algebra below was rederived independently of the source calculation. Two additional independent checks examined the quadratic Choi block and the oscillator-loop expansion, respectively. The latter supplied the parity improvement from an \(O(m^{-5/2})\) error to \(O(m^{-3})\). Neither auxiliary check assumes positivity of a fermionic path weight.

## Hamiltonian convention

Write \(d=N^2-1\), \(\{\gamma,\gamma\}=2\), and \(\psi=\gamma/\sqrt2\). Expanding the problem's matrix trace, then relabeling the totally antisymmetric structure constants, gives

\[
F=\frac i4 x_I^a f^{abc}\Gamma^I_{\alpha\beta}
\gamma_{b\alpha}\gamma_{c\beta}.
\tag{R1}
\]

In particular, the overall sign in (R1) is positive. With the source's \(Q_a=-\frac i4(f_a\otimes I_8)_{ik}c_ic_k\), \(A_i=ic_i\chi\), \(R_B(M)=MB\), and \(C_{aI}=\frac12f_a\otimes S_I\), direct substitution into (R1) gives

\[
B_{9,a}=-(L_{Q_a}+R_{Q_a}),\qquad
B_{I,a}=\sum_{i,j}(C_{aI})_{ij}L_{A_i}R_{c_j}
\quad(1\le I\le8).
\tag{R2}
\]

The identity \(R_A R_B=R_{BA}\) is necessary for both signs. For example, the lower \(\Gamma^9\) block contributes \(-R_{c_kc_i}=R_{c_ic_k}\) after contraction with the skew coefficient matrix. The fermionic gauge generator is \(G_a^F=L_{Q_a}-R_{Q_a}\), so its integrated action is conjugation on \(\operatorname{End}(S)\). The CAR representation has the required dimension \(2^{8d}\) and is irreducible; it is an actual realization of the prescribed fermion space.

## Choi normalization

For \(D=\dim S=2^{4d}\), use \(\Omega=D^{-1/2}\sum_r e_r\otimes e_r\), \(|A\rangle=(I\otimes A)\Omega\), and

\[
J(\mathcal L)=(\operatorname{id}\otimes\mathcal L)
\bigl(|\Omega\rangle\langle\Omega|\bigr).
\]

Expanding the matrix units gives exactly

\[
J(L_A R_B)=|A\rangle\langle B^\dagger|.
\tag{R3}
\]

Thus \(J(I)=|\Omega\rangle\langle\Omega|\), where \(I\) denotes the identity map. Confusing this rank-one Choi matrix with the identity matrix would invalidate the proposed witness.

The Clifford monomials \(O_{ik}=ic_ic_k\), \(i<k\), are orthonormal under \(D^{-1}\operatorname{Tr}(A^\dagger B)\). Their vectors are orthogonal to \(\Omega\). If \(\Pi_2\) projects onto their span and \(q_a=\operatorname{upper}(f_a\otimes I_8)\), then

\[
\Pi_2J\!\left(\sum_aB_{9,a}^2\right)\Pi_2
=\frac12\sum_aq_aq_a^{\mathsf T}.
\tag{R4}
\]

Indeed, \(Q_a=-\frac12\sum_{i<k}(f_a\otimes I_8)_{ik}O_{ik}\); the terms \(L_{Q_a^2}\) and \(R_{Q_a^2}\) disappear under this compression, leaving \(2|Q_a\rangle\langle Q_a|\).

For the other eight directions, expanding (R2) and pairing the two orders of each distinct index gives

\[
B_{I,a}^2=\|C_{aI}\|_{\mathrm F}^2I
+2\sum_{\substack{i<k\\j<l}}
\left(C_{ij}C_{kl}-C_{il}C_{kj}\right)
L_{O_{ik}}R_{O_{jl}}.
\tag{R5}
\]

The \(A_iA_k=c_ic_k\) identity and reversed right multiplication yield the positive sign in (R5). Terms with exactly one repeated pair cancel by symmetry. Consequently the entire compressed quadratic Choi matrix is

\[
\mathcal M=\frac12\sum_a\left[
q_aq_a^{\mathsf T}
+\sum_{I=1}^8\Lambda^2(f_a\otimes S_I)
\right].
\tag{R6}
\]

Here \(\Lambda^2A\) acts on a skew matrix \(V\) as \(V\mapsto AVA^{\mathsf T}\), expressed in its \(i<k\) coordinates.

For \(v=\operatorname{upper}(I_d\otimes E_j)\), \(j\le7\), these coordinates have \(\|v\|^2=4d\). Direct tensor contraction gives \(q_a^{\mathsf T}v=0\). The seven real Clifford matrices satisfy

\[
\sum_{I=1}^8S_IE_jS_I^{\mathsf T}=-4E_j,\qquad
\sum_af_af_a^{\mathsf T}=2NI_d.
\]

The first identity contains two \(+E_j\) terms and six \(-E_j\) terms. Hence \(\mathcal Mv=-4Nv\). For the normalized vector \(w\) represented by \(v/\sqrt{4d}\),

\[
\langle w,J(\textstyle\sum_{I,a}B_{I,a}^2)w\rangle=-4N,
\qquad
\langle w,J(I)w\rangle=0.
\tag{R7}
\]

## Thermal remainder

The source's normalized map at the identity is exactly

\[
K_m=Z_{\mathrm{osc}}^{-1}
\operatorname{Tr}_B e^{-\beta H_{N,m}}
=\mathbb E\!\left[e^{-A}\mathcal U\right],
\quad
A=\int_0^\beta V(x_s)\,ds,\quad
\mathcal U=\mathcal T e^{-\int_0^\beta F(x_s)\,ds}.
\tag{R8}
\]

The expectation uses the positive periodic oscillator-loop measure, before taking any fermionic trace. Matrix Feynman–Kac and its Dyson expansion are legitimate here: \(V\ge0\), \(F\) is finite-dimensional and linear in \(x\), and \(\mathbb E e^{cJ_0}\) is uniformly bounded as \(m\to\infty\) for every fixed \(c\), with \(J_0=\int_0^\beta\|F(x_s)\|\,ds\). These are fixed-\(N,\beta\) bounds.

The covariance has period integral \(1/(Nm^2)\). Independence of the scalar coordinates therefore yields

\[
\mathbb E\mathcal U_2=\frac{\beta}{2Nm^2}\sum_{I,a}B_{I,a}^2.
\]

For \(b^2=\sum_{I,a}\|B_{I,a}\|^2\), Wick pairing and symmetrization of the ordered simplex give

\[
\|\mathbb E\mathcal U_{2k}\|
\le\frac1{k!}\left(\frac{b^2\beta}{2Nm^2}\right)^k.
\tag{R9}
\]

There are \((2k)!/(2^kk!)\) pairings; each integrated pair contributes \(\beta/(Nm^2)\), and the simplex contributes \(1/(2k)!\). This proves the \(O(m^{-4})\) remainder after the quadratic averaged Dyson term, rather than the weaker estimate one obtains by taking absolute values before Gaussian averaging. All odd terms vanish by \(x\mapsto-x\).

For the scalar potential, direct Wick contraction of its 72 ordered unequal spatial pairs gives

\[
\mathbb EA=\frac{9\beta d}{m^2}\coth^2(\beta m/2),\qquad
\mathbb EA^2=O(m^{-4}).
\tag{R10}
\]

The parity improvement in the mixed remainder follows without assuming that \(\mathcal U\) is positive:

\[
\begin{aligned}
K_m-\mathbb E\mathcal U+\mathbb EA\,I
={}&\mathbb E(e^{-A}-1+A)I\\
&+\mathbb E[(e^{-A}-1)(\mathcal U-I)].
\end{aligned}
\tag{R11}
\]

The first term has norm at most \(\mathbb EA^2/2=O(m^{-4})\). In the second term the scalar factor is even, so every odd Dyson term averages to zero. The even terms satisfy

\[
\begin{aligned}
\left\|\mathbb E[(e^{-A}-1)(\mathcal U-I)]\right\|
&\le\mathbb E[A(\cosh J_0-1)]\\
&\le\frac12(\mathbb EA^2)^{1/2}
\bigl(\mathbb E[J_0^4e^{2J_0}]\bigr)^{1/2}
=O(m^{-3}).
\end{aligned}
\tag{R12}
\]

Here \(\mathbb EJ_0^8=O(m^{-4})\) and \(\mathbb Ee^{4J_0}=O(1)\) imply \(\mathbb E[J_0^4e^{2J_0}]=O(m^{-2})\). Thus the verified expansion is

\[
K_m=I+\frac1{m^2}\left[
\frac{\beta}{2N}\sum_{I,a}B_{I,a}^2-9\beta d I
\right]+O_{N,\beta}(m^{-3}).
\tag{R13}
\]

The Choi remainder is controlled explicitly. Normalized reshuffling gives \(\|J(R)\|_{\mathrm{HS}}=D^{-1}\|R\|_{\mathrm{HS}}\le\|R\|_{\mathrm{op}}\), since the superoperator acts on a space of dimension \(D^2\). The witness expectation is real without assuming that the map preserves Hermitian matrices: write \(w=|W_w\rangle\), where \(W_w=(4d)^{-1/2}\sum_{i<k}v_{ik}O_{ik}\) is Hermitian. Direct expansion in matrix units gives

\[
\langle w,J(K_m)w\rangle
=D^{-2}\operatorname{Tr}_{\operatorname{End}(S)}
\bigl[(L_{W_w}R_{W_w})K_m\bigr]\in\mathbb R,
\]

because \(L_{W_w}R_{W_w}\) and \(K_m\) are self-adjoint operators on the finite-dimensional Hilbert space. Applying (R7) to (R13) therefore gives

\[
\langle w,J(K_m)w\rangle
=-\frac{2\beta}{m^2}+O_{N,\beta}(m^{-3})<0
\]

for all sufficiently large \(m\), with \(N,\beta\) fixed.

## Scope check

The operator \(K_m\) remains positive on the Hilbert space \(\operatorname{End}(S)\), because it is a partial trace of a positive heat operator. The failed property is complete positivity after identifying that Hilbert space with a matrix algebra. No failure of ordinary positivity preservation of the map is established.

The source keeps the actual bosonic gauge insertion in its definition of \(K_m(g)\). The physical scalar character equals \(Z_{\mathrm{osc}}\operatorname{Tr}_{\operatorname{End}(S)}(\operatorname{Ad}_{U_S(g)}K_m(g))\); replacing \(K_m(g)\) by \(K_m(e)\) for every \(g\) would change the quantity. A negative Choi eigenvalue does not determine this scalar character's sign. In fact, the exhibited vector is a residual \(\mathfrak{so}(8)\) flavor-current vector and is orthogonal to all gauge-rotation vectors \(|U_S(g)^\dagger\rangle\), by invariance of the trace functional and the absence of an invariant linear functional on \(\mathfrak{so}(8)\).

The large-mass threshold and error constants have not been bounded uniformly in \(N\) or \(\beta\). The calculation rules out this particular complete-positivity mechanism as a general argument across all positive masses. It neither settles nor obstructs the prescribed small-mass planar limit.
