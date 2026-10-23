# Thermal energy frame

Every normalized real Majorana has a rank-linear commutator with the full nine-direction effective operator:

\[
\boxed{
\|[C,\gamma(v)]\|\le b_n,\qquad
b_n=630\sqrt2\,n,\qquad \|v\|=1.
}
\tag{1}
\]

Consequently an arbitrarily selected word of \(q\) such Majoranas changes \(C\) by at most \(q b_n\). This controls nonuniform choices without averaging their labels. A separate energy-bin construction below converts adjoint-to-singlet contractions into an exact same-source trace bound using their actual Gibbs capture probability and energy leakage. It never requires a lower bound on the smallest nonzero frame eigenvalue.

The construction is positive but conditional: a sufficient Gibbs capture estimate remains to be proved. The [CAR recovery construction](thermal-car-recovery.md) gives a complementary complete channel whose only remaining term is the actual Gibbs-weighted energy outside the CAR image.

The [entry](../ENTRY.md) was reread in full. The proof uses the actual half-Casimir decomposition in [effective charge bound](effective-charge-edge.md), the finite-source fusion band in [half-Casimir charge comparison](half-casimir-charge.md), and the full current bounds in [fermion–carrier coupling](fermion-carrier-coupling.md). The new operator and frame deductions await independent review.

## Spectral band lemma

Let \(A\) be Hermitian on a finite-dimensional Hilbert space. Suppose an operator \(T\) has matrix elements only across spectral differences of size at most \(D\):

\[
1_{\{E\}}(A)T1_{\{F\}}(A)=0
\quad\text{if }|E-F|>D.
\]

Then

\[
\boxed{\|[A,T]\|\le D\|T\|.}
\tag{2}
\]

This is an operator-norm statement; estimating entries separately is unnecessary. For \(D=0\) it is immediate. For \(D>0\), use the absolutely convergent triangular-wave Fourier series

\[
x=\frac4\pi\sum_{k=0}^{\infty}
\frac{(-1)^k\sin((2k+1)x)}{(2k+1)^2},
\qquad |x|\le\frac\pi2.
\tag{3}
\]

For example, the coefficients in (3) follow by integrating the odd, piecewise linear, \(2\pi\)-periodic extension twice. Apply (3) to each spectral difference of \(A\). With \(\operatorname{ad}_A(T)=[A,T]\), it gives

\[
[A,T]=\frac{8D}{\pi^2}
\sum_{k=0}^{\infty}\frac{(-1)^k}{(2k+1)^2}
\sin\!\left(\frac{(2k+1)\pi}{2D}\operatorname{ad}_A\right)T.
\tag{4}
\]

Each sine in (4) is a difference of two unitary conjugations divided by \(2i\), and therefore has norm at most \(\|T\|\). The absolute coefficient sum is
\((8D/\pi^2)\sum_{k\ge0}(2k+1)^{-2}=D\). This proves (2), including its constant.

## Casimir transition band

Put \(d=n^2-1\), and normalize the real Majoranas by
\(\{\gamma_j,\gamma_k\}=2\delta_{jk}\). A linear Majorana transforms in the gauge adjoint. If it maps a constituent \(V_\mu\) into \(V_\nu\), then

\[
V_\nu\subset V_\mu\otimes V_{\mathrm{ad}},
\qquad
V_\mu\subset V_\nu\otimes V_{\mathrm{ad}}.
\tag{5}
\]

The second inclusion follows from Frobenius reciprocity and the self-duality of the adjoint. Both constituents belong to the relevant fermion module.

For an eight-real-species half module, the carrier-current lower bound is
\(J\cdot R_{\mathrm{ad}}\ge-10(n-1)\). Since the adjoint Casimir is \(2n\), applying this bound to both inclusions in (5) gives

\[
|c_\mu-c_\nu|\le D_{\mathrm h},
\qquad D_{\mathrm h}=18n-20.
\tag{6}
\]

For the complete sixteen-species module, the corresponding current lower bound is
\(G\cdot R_{\mathrm{ad}}\ge-18(n-1)\). The same argument gives

\[
|c_\mu-c_\nu|\le D_{\mathrm g},
\qquad D_{\mathrm g}=34n-36.
\tag{7}
\]

These are bounds on all nonzero Majorana matrix elements, not bounds only on a chosen state or on the average Casimir.

Fix a gamma direction \(I\). Its two eigenspaces split the real flavor space into two groups of eight, with commuting gauge Casimirs \(C_+\) and \(C_-\), and

\[
C_I=2(C_++C_-)-G^2.
\tag{8}
\]

Decompose an arbitrary real coefficient vector as \(v=v_++v_-\) under this split. The operator \(\gamma(v_+)\) commutes with \(C_-\), and \(\gamma(v_-)\) commutes with \(C_+\). Equations (2), (6), and (7) therefore give

\[
\begin{aligned}
\|[C_I,\gamma(v)]\|
&\le(2D_{\mathrm h}+D_{\mathrm g})
  \bigl(\|v_+\|+\|v_-\|\bigr)\\
&\le\sqrt2(70n-76)\|v\|.
\end{aligned}
\tag{9}
\]

Here \(\|\gamma(w)\|=\|w\|\) for real \(w\). Summing the nine directions proves (1).

## Controlled Majorana word

Let \(U=\gamma(v_q)\cdots\gamma(v_1)\), with each \(v_j\) real and normalized. Every factor is unitary. The commutator product rule and (1) give

\[
\boxed{
\|[C,U]\|\le q b_n,
\qquad
C-qb_n I\le U^*CU\le C+qb_n I.
}
\tag{10}
\]

The vectors may be selected nonuniformly, or selected from the previously recorded history of a protocol: (10) holds separately on every resulting word. At the physical source \(a=u/n\), its deterministic energy allowance is at most \(630\sqrt2\,u q\). Thus a subquadratic number of such unitary operations has a subplanar energy allowance. Capture, entropy, and conditioning must still be analyzed for the particular recovery protocol.

## Actual Gibbs frame criterion

Let \(C_{\mathrm{ad}}\) and \(C_0\) be the full effective operator on the adjoint and singlet multiplicity spaces. Write

\[
z_{\mathrm{ad}}(a)=\operatorname{Tr}e^{aC_{\mathrm{ad}}},
\qquad z_0(a)=\operatorname{Tr}e^{aC_0},
\qquad
\rho_a=\frac{e^{aC_{\mathrm{ad}}}}{z_{\mathrm{ad}}(a)}.
\tag{11}
\]

Choose any finite family \(T_j:A_{\mathrm{ad}}\to A_0\), \(1\le j\le r\), with

\[
A:=\sum_jT_j^*T_j\le I.
\]

No covariance, commutation with \(C\), or lower frame bound is assumed in the following finite-dimensional statement. Define two quantities in the actual Gibbs state:

\[
\begin{aligned}
p(a)&=\operatorname{Tr}(\rho_a A),\\
\mathcal E(a)^2
&=\operatorname{Tr}\rho_a
\sum_j\bigl(T_jC_{\mathrm{ad}}-C_0T_j\bigr)^*
\bigl(T_jC_{\mathrm{ad}}-C_0T_j\bigr).
\end{aligned}
\tag{12}
\]

The first is the unnormalized capture probability. The second measures the mean squared energy mismatch of those contractions.

Both spectra lie in \([0,\Lambda]\), where \(\Lambda=240nd\). Partition this interval into \(B\) bins of width at most \(w>0\), with lower endpoints \(E_b\), and denote the adjoint spectral projectors by \(P_b\). One may take \(B\le1+\Lambda/w\), with an endpoint singleton when necessary. For \(\Delta>0\), retain singlet output energies above \(E_b-\Delta\):

\[
Q_b=1_{[E_b-\Delta,\infty)}(C_0),\qquad
T_{jb}=Q_bT_jP_b,\qquad
F_b=\sum_jT_{jb}^*T_{jb}.
\tag{13}
\]

Let \(R_b\) be the support projection of \(F_b\), and put \(R=\sum_bR_b\). In particular \(R_b\le P_b\), but \(R_b\) need not commute with \(C_{\mathrm{ad}}\) within its bin.

The total energy-filtered capture is bounded from below by

\[
\boxed{
\operatorname{Tr}(\rho_a R)
\ge\sum_b\operatorname{Tr}(\rho_a F_b)
\ge p(a)-\frac{\mathcal E(a)^2}{\Delta^2}.
}
\tag{14}
\]

For the first inequality use \(0\le F_b\le P_b\), hence \(F_b\le R_b\). For the second, diagonalize \(C_{\mathrm{ad}}\) and \(C_0\). Every discarded matrix element has input energy at least \(E_b\) and output energy below \(E_b-\Delta\); its energy difference therefore has magnitude at least \(\Delta\). Multiplying its squared amplitude by the Gibbs input weight and summing proves (14). This uses only that \(\rho_a\) commutes with \(C_{\mathrm{ad}}\), not that it commutes with the frame or its support.

For each bin, polar normalization of the stacked map \((T_{1b},\ldots,T_{rb})\) is an isometry

\[
W_b:R_bA_{\mathrm{ad}}\longrightarrow Q_bA_0\otimes\mathbb C^r.
\]

The polar inverse is taken only on the support. Its size is irrelevant to the following energy statement: every output is already in \(C_0\ge E_b-\Delta\). Including the bin label yields an isometry into \(A_0\otimes\mathbb C^{rB}\).

Eigenvalue min–max for this isometry, followed by trace-exponential monotonicity, gives

\[
\sum_b \operatorname{rank}(R_b)e^{a(E_b-\Delta)}
\le rB\,z_0(a),
\qquad a\ge0.
\tag{15}
\]

On the other hand, \(R_b\le P_b\) gives

\[
\operatorname{Tr}(R_b e^{aC_{\mathrm{ad}}})
\le \operatorname{rank}(R_b)e^{a(E_b+w)}.
\tag{16}
\]

Thus no identification of a compressed exponential with a projected exponential is needed. Combining (14)–(16) proves the same-source estimate

\[
\boxed{
\log\frac{z_{\mathrm{ad}}(a)}{z_0(a)}
\le
\log(rB)+a(w+\Delta)
-\log\!\left[p(a)-\frac{\mathcal E(a)^2}{\Delta^2}\right]
}
\tag{17}
\]

whenever the bracket is positive. In particular, only a subexponentially small retained Gibbs weight is needed. The retained subspace need not exhaust the adjoint space.

## Linear CAR specialization

Use the sixteen exact CAR isometries \(S_\alpha:A_0\to A_{\mathrm{ad}}\), and choose

\[
T_\alpha=\frac14S_\alpha^*,
\qquad
A=\frac1{16}\sum_{\alpha=1}^{16}S_\alpha S_\alpha^*
\le I.
\tag{18}
\]

Let \(E_\alpha=C_{\mathrm{ad}}S_\alpha-S_\alpha C_0\). The normalized full-isotypic embedding is
\(e_a\otimes v\mapsto\gamma_{\alpha a}v\). Gauge equivariance and Schur's lemma therefore give

\[
E_\alpha^*E_\alpha
=\frac1d\sum_{a=1}^d
P_0[C,\gamma_{\alpha a}]^*[C,\gamma_{\alpha a}]P_0
\le b_n^2 I.
\tag{19}
\]

Since the reverse mismatch is the stacked family \(E_\alpha^*/4\), (19) proves the state-uniform bound

\[
\boxed{\mathcal E(a)^2\le b_n^2
=793800\,n^2,\qquad a\ge0.}
\tag{20}
\]

This estimate is valid at every finite source; it is not inferred from free cumulants. Substituting (20) and \(r=16\) in (17) gives a concrete positive criterion entirely in terms of the actual CAR capture \(p(a)\).

For example, suppose on a fixed compact source interval there are constants \(c>0\) and \(\kappa<4\) such that

\[
p(u/n)\ge c n^{-\kappa}.
\tag{21}
\]

Choose any \(0<\eta<2-\kappa/2\), and set
\(\Delta=w=n^{1+\kappa/2+\eta}\). Then the leakage in (20) is \(o(n^{-\kappa})\), the bin count is polynomial, and (17) gives

\[
\log\frac{z_{\mathrm{ad}}(u/n)}{z_0(u/n)}
\le O(\log n)+O\!\left(u n^{\kappa/2+\eta}\right)
=o(n^2),
\tag{22}
\]

uniformly on that interval. Equation (21) is a sufficient hypothesis, not a proved finite-source estimate. At zero source, \(\operatorname{Tr}A=m_0\), so \(p(0)=m_0/m_{\mathrm{ad}}=\Theta(n^{-2})\); that free identity alone does not establish (21) at positive source.

## Scope

The new unconditional result is rank-linear energy control for every real Majorana, and hence for nonuniform words, together with the exact filtered-frame inequality (17). The latter allows a frame kernel, arbitrarily small positive Gram eigenvalues, and a good-range projection that does not commute with \(C\) inside an energy bin.

For the actual linear CAR family, the energy mismatch is uniformly \(O(n)\) by (20). What remains is a finite-source lower bound on its Gibbs capture, or a different nonuniform family with a sufficient capture estimate. Neither the free capture fraction nor the free variance comparison supplies that estimate. The full same-source adjoint upper comparison remains open.
