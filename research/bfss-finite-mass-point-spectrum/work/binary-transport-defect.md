# Binary vacuum transport defect

## Result

The Hilbert-column estimate left open in the [connected response calculation](binary-connected-response.md#moving-derivative-intertwiner) holds for the actual moving selected vacuum:

$$
\boxed{
\left\|\sum_h\mathcal L_hg_h\right\|_{X_k}
\le C_k\frac{\sqrt{NM}}{d^2}\|g\|_{\ell^2_*}
=C_k\frac td\|g\|_{\ell^2_*}.
}
\tag{1}
$$

Here $M=N-1$, $t=\sqrt{NM}/d$, $D_h=Q\partial_hJ$, and $\mathcal L_h=SD_h-D_h\widehat s$. The coefficients $g_h$ may be arbitrary vectors in the slow Hilbert space. The estimate holds throughout the fixed sufficiently small operator tube, including noncommuting child backgrounds, and for the spectral-saturation completion described below. Its four-excitation part has size $t/d$ even at the scalar axis, so a better uniform rank power is impossible for unrestricted coefficient columns.

Consequently the three transport defects $S\mathcal L_h$, $\mathcal L_h\widehat s$, and $KD_h$ in the exact moving intertwiner have contracted allowance $O(N^{-7/12})$ under the natural first kinetic premise. The off-axis two-excitation energy defect $(E^2-2d)D_h$ and the leading slow denominator remain. No slow Clifford generator is commuted through that denominator in this argument.

This is forty-first-batch exploration, pending independent review. [ENTRY.md](../ENTRY.md) was read in full. The [moving vacuum Gram](binary-connected-response.md#uniform-vacuum-gram), [finite response graph](binary-response-form.md), [actual covariance formula](binary-effective-charge.md#actual-compression-coefficient), and [color-Dirac bound](binary-collective-band.md#color-dirac-estimate) are inputs. A focused helper supplied the pair-creation factorization and sharp axial example. Closed metric and static response estimates are not reaudited. The original growing-rank positive point-spectrum existence question remains open.

## Coefficient structure

Use the complete selected slow charge and its compression,

$$
\begin{gathered}
s=\sum_h a_h^sp_h+V_s(b),\qquad S=QsQ,\qquad
\widehat s=J^*sJ,\\
\mathcal A_h=J^*\partial_hJ,\qquad
\mathcal L_h=-i\sum_k a_k^s
\bigl(Q\partial_kD_h-D_h\mathcal A_k\bigr),\\
\|g\|_{\ell^2_*}^2=\sum_h\omega_h\|g_h\|^2,
\qquad \omega_h=1\text{ on child coordinates},\quad
\omega_h=N\text{ on normalized center coordinates}.
\end{gathered}
\tag{2}
$$

The identity in the second line is the exact intertwiner from the preceding note. The child curvature $V_s$ cancels because $D_h$ is fast-even and scalar on slow Clifford space; it is not discarded from either slow operator.

Let $\mathfrak h_B$ and $\mathfrak h_F$ be instantaneous boson and fermion one-particle spaces, each of dimension $O(M)$. The bosonic annihilators can be chosen by the explicit precision/phase formula of the [moving graph](binary-joint-regularity.md#excitation-graph). For fermions use the canonical orthogonal rotation from the reference polarization to the actual polarization. On the sufficiently small tube, that rotation is an analytic matrix function of the two complex structures, with uniform bounds. It avoids diagonalizing oscillator frequencies. Fixed reference projections and rotations act only on a fixed spin/spatial factor and the color identity.

In these frames there are scalar symmetric and antisymmetric matrices $F_h^B$ and $F_h^F$ such that

$$
\begin{aligned}
D_h&=B_h^+J,\\
B_h^+&=\frac12\sum_{ij}(F_h^B)_{ij}b_i^*b_j^*
       +\frac12\sum_{ij}(F_h^F)_{ij}c_i^*c_j^*.
\end{aligned}
\tag{3}
$$

There is no zero-excitation term because $D_h$ is horizontal. Each pair coefficient is linear in the first derivatives of the covariance or polarization. The inverse matrices, square roots, canonical frame rotation, and their derivatives have convergent noncommuting matrix series on the tube. Their scalar majorants are uniform in rank, as in the actual compression calculation.

Consequently each first derivative coefficient is an absolutely convergent sum of words with one differentiated color insertion,

$$
d^{-1}A T_h B,
\tag{4}
$$

where the fixed spin/spatial multiplicities are implicit, and the undifferentiated matrix factors have a summable product-norm majorant. Transposes or conjugates of the color insertion are allowed. Differentiating once more gives words with two insertions,

$$
d^{-2}A T_k B T_h C,
\qquad
d^{-2}A T_h B T_k C.
\tag{5}
$$

This also describes products of one first derivative coefficient with another. The differentiation of the instantaneous creators has the same one-insertion structure. Every differentiation is performed before imposing a special background, so mixed derivatives of noncommuting colors are retained.

Two uniform matrix facts will be used in different ways. The singleton trace Gram gives, for scalar coefficient arrays $\xi_h$,

$$
\left\|\sum_h A T_h B\,\xi_h\right\|_{\mathrm{HS}}
\le C\|A\|\|B\|
\left(\sum_h\omega_h|\xi_h|^2\right)^{1/2}.
\tag{6}
$$

Because this is a scalar Gram inequality, vectorization makes it a bounded map on arbitrary Hilbert-valued arrays with the same constant. Independently, for each fixed spatial and spin slot the actual kinetic Clifford coefficients obey

$$
\left\|\sum_q T_q\otimes a_{i,q}^s\right\|
+\left\|\sum_q T_q^{\mathsf T}\otimes a_{i,q}^s\right\|
\le C\sqrt N.
\tag{7}
$$

The second norm follows from the conjugate defining representation version of the color-Dirac estimate. Fixed realification, spin rotations, and spatial slots only change $C$. In particular, a partial transpose of an arbitrary operator-valued matrix is never assumed to preserve its norm; the needed transposed matrix is the specific color-Dirac matrix in (7).

## Covariant Hessian

Differentiate (3) and use $\partial_kJ=J\mathcal A_k+B_k^+J$. Since all pure pair creators are even and commute with each other,

$$
\begin{aligned}
Q\partial_kD_h-D_h\mathcal A_k
&=Q(\partial_kB_h^+)J+B_h^+B_k^+J,\\
\Pi_4\bigl(Q\partial_kD_h-D_h\mathcal A_k\bigr)
&=B_k^+B_h^+J.
\end{aligned}
\tag{8}
$$

The first term in the first line has total occupation two after $Q$ is applied. Indeed differentiating a creator replaces it by a linear combination of creators and annihilators. Normal ordering a differentiated pair therefore produces only pair and scalar terms; $Q$ removes the scalar. Differentiating its coefficient creates another pair coefficient. Thus (8) exhausts the Hessian: there are only two- and four-excitation sectors. The Berry phase has canceled exactly.

For the four-excitation part define

$$
T^+=\sum_k a_k^sB_k^+.
\tag{9}
$$

Equations (4) and (7) give operator-matrix bounds

$$
\left\|\sum_k a_k^sF_k^B\right\|
+\left\|\sum_k a_k^sF_k^F\right\|
\le C\sqrt N/d.
\tag{10}
$$

For clarity, an operator-valued pair coefficient $A$ obeys the following fixed-occupation bound. Factor $\sum_{ij}b_i^*A_{ij}b_j^*$ as a creation row, the matrix $A$, and a creation column. On occupation $n$, the two outer norms are at most $\sqrt{n+2}$ and $\sqrt{n+m_B}$. For fermions they are at most $\sqrt{n+2}$ and $\sqrt{m_F}$. The same bounds apply when the other fast species is present, using total occupation as an upper bound. An odd slow coefficient can introduce a grading sign when moved past a fermion creator; this does not change either norm. Consequently

$$
\|T^+\|_{\mathscr N=2\to\mathscr N=4}
\le C\sqrt M\frac{\sqrt N}d=Ct.
\tag{11}
$$

The accepted moving Gram estimate gives $\|\sum_hD_hg_h\|\le Cd^{-1}\|g\|_{\ell^2_*}$. Therefore (8) factors the complete four-excitation row as

$$
\Pi_4\sum_h\mathcal L_hg_h
=-iT^+\sum_hD_hg_h,
\qquad
\left\|\Pi_4\sum_h\mathcal L_hg_h\right\|
\le C\frac td\|g\|_{\ell^2_*}.
\tag{12}
$$

The two-excitation row has a stronger bound:

$$
\boxed{
\left\|\Pi_2\sum_h\mathcal L_hg_h\right\|
\le C\frac{\sqrt N}{d^2}\|g\|_{\ell^2_*}.
}
\tag{13}
$$

Here is the Hilbert-column step. The coefficient of $Q(\partial_kB_h^+)J$ is a sum of the two word types (5), including the terms obtained by differentiating the creators. Contracting $k$ with $a_k^s$ replaces its color insertion by the color-Dirac matrix (7). Vectorize the remaining matrix in its two fast indices. If the contracted insertion is to the left of $T_h$, its color-Dirac matrix acts on the first vectorized index and the slow Hilbert factor. If it is to the right, its color transpose acts on the second vectorized index and the slow factor. In both cases this action has norm $C\sqrt N$ by (7). All other left and right factors are scalar on slow Clifford space and bounded. Apply the scalar Hilbert-valued Gram map (6) to the sole remaining $h$ insertion, and then the color-Dirac action. This gives $C\sqrt N d^{-2}$ for each word, and the majorant sums them.

Finally, the map from a two-index coefficient tensor to its bosonic or fermionic pair acting on the vacuum has norm at most $\sqrt2$ before the harmless convention-dependent factor $1/2$ in (3). No $\sqrt M$ factor is needed at this step: the estimate already concerns the vectorized coefficient tensor, rather than its one-particle operator norm. This proves (13) on arbitrary slow-Hilbert-valued arrays, not merely on scalar covectors. Equations (12) and (13), and $M\ge1$, prove (1). Every fixed $X_k$ weight changes the result only by a constant because the output has occupation at most four.

## Completion

The inverse is nonlocal, so a tube-only coefficient bound would not suffice after applying the slow denominator. The same proof works for the actual [complete-space construction](binary-joint-background.md#complete-space-realization). Choose its allowed spectral saturation in the form

$$
f_R(x)=R f(x/R),\qquad R\asymp d,
\qquad f'\in C_c^\infty(\mathbb R),
\tag{14}
$$

with $f$ equal to the identity near zero and the saturation constants chosen to stay in the small tube. The construction applies $f_R$ to each internal Hermitian matrix, subtracts its trace, and smoothly saturates the finitely many relative-center displacements. It leaves the complete slow charge $s$ unchanged.

The first derivative has the Fourier–Duhamel formula already used in that construction,

$$
Df_R(U)[H]=\int\widehat{f_R'}(\tau)
\int_0^1e^{i(1-v)\tau U}H e^{iv\tau U}\,dv\,d\tau.
\tag{15}
$$

Differentiating either unitary factor once gives an integral of two-insertion words in both orders. The total multiplier-norm bounds are

$$
\int|\widehat{f_R'}(\tau)|\,d\tau\le C,
\qquad
\int|\tau|\,|\widehat{f_R'}(\tau)|\,d\tau\le C/d.
\tag{16}
$$

Thus composition with the analytic oscillator coefficients preserves (4) and (5), now as absolutely convergent sums and integrals. Trace subtraction is the orthogonal projection $X\mapsto X-M^{-1}\operatorname{Tr}(X)I$ on the scalar Hilbert–Schmidt space. It preserves (6), also after tensoring with the slow Hilbert space. For contracted one-insertion operator matrices its normalized trace part is bounded by the operator norm, by the normalized partial-trace contraction. For a two-insertion coefficient, regard each trace subtraction as the same Hilbert–Schmidt projection in the vectorization argument; apply it before or after the color-Dirac action in its actual order. This preserves (13). Products with a trace-produced scalar factor are covered by the same rank-one projection factorization; they are not bounded by counting matrix entries.

The finitely many center saturation derivatives have sizes $O(1)$ and $O(d^{-1})$. Their center input weight remains $N$, and their color insertion remains a bounded scalar. They satisfy the same estimates. This proves both the first-vacuum Gram and (1) globally for this specified completion. The completed covariances remain in the analytic oscillator tube even when the original unsaturated child coordinates are large.

All subsequent occurrences of $E$, $J$, $R$, and $\widehat s$ refer to this one completed construction. No coefficient is replaced inside a pre-existing inverse. The completion agrees exactly with the physical coefficients near the compact source support. Since the estimate is global, no auxiliary cutoff is inserted between the intertwiner and its slow denominator, and no omitted $[B^2,\eta]D_h$ term is generated.

## Sharp axial example

The four-excitation estimate cannot improve its rank power on arbitrary coefficient columns. At the scalar axis let

$$
m_B=16M,\qquad Q_q=I_8\otimes\Delta_q,\qquad
\mathsf C(A)=\sum_{ij}b_i^*A_{ij}b_j^*,
\qquad D_{e,q}=-\frac1{4d}\mathsf C(Q_q)J.
\tag{17}
$$

Use $\operatorname{Tr}_{\mathbb R}(\Delta_q\Delta_{q'})=2\omega_q\delta_{qq'}$ and $\Delta_c=\sqrt{N/M}\,I$. For a unit slow vector $\psi$, take only the normalized center component

$$
g_{e,c}=\psi/\sqrt N,\qquad g_h=0\ (h\ne(e,c)).
\tag{18}
$$

Then $\|g\|_{\ell^2_*}=1$, and the pure four-boson projection is exactly

$$
\Pi_{4B}\sum_h\mathcal L_hg_h
=-\frac{i}{16d^2\sqrt M}
\sum_q a_{e,q}^s\mathsf C(Q_q)\mathsf C(I)J\psi.
\tag{19}
$$

For real symmetric matrices the vacuum contraction is

$$
\langle\mathsf C(A)\mathsf C(I)\Omega,
\mathsf C(B)\mathsf C(I)\Omega\rangle
=4(m_B+4)\operatorname{Tr}(A^*B)
 +4\overline{\operatorname{Tr}A}\operatorname{Tr}B.
\tag{20}
$$

The first trace Gram is diagonal in $q$. The second has only its center entry. Since $(a_{e,q}^s)^2=1/2$, $\sum_q\omega_q=NM$, and $\operatorname{Tr}Q_c=16\sqrt{NM}$, equations (19)–(20) give

$$
\boxed{
\left\|\Pi_{4B}\sum_h\mathcal L_hg_h\right\|^2
=\frac{N(4M+5)}{2d^4}.
}
\tag{21}
$$

The ratio of (21) to $(t/d)^2$ tends to $2$. No two-excitation coefficient can cancel this orthogonal projection. This is a local coefficient-row example, so it does not assert a lower bound for the restricted gradients of a chosen compact child state.

## Intertwiner consequence

Retain the exact ordered identity from the preceding note,

$$
\begin{gathered}
B=E+S,\quad R=B^{-1},\quad K=\{E,S\},
\quad\Lambda=\widehat s^2+2d,\\
R^2D_h=D_h\Lambda^{-1}-R^2\mathcal F_h\Lambda^{-1},\\
\mathcal F_h=(E^2-2d)D_h
 +S\mathcal L_h+\mathcal L_h\widehat s+KD_h.
\end{gathered}
\tag{22}
$$

Let $u$ satisfy the natural compact premise $\|p_*u\|\le CN^{7/6}$. For the leading even retained row, the established graph bounds are

$$
\|G_0\chi_1R^2S\|\le C\delta,
\qquad \|G_0\chi_1R^2\|\le Ct/d,
\qquad \delta=t/\sqrt d.
\tag{23}
$$

The second bound is used with the required fixed excitation weight; the first has its corresponding graph extension. Also $\|K\psi\|_{X_k}\le C_k t\sqrt d\|\psi\|_{X_{k+1}}$. The spectral theorem for the full $\widehat s$ gives

$$
\|\Lambda^{-1}\|\le(2d)^{-1},\qquad
\|\widehat s\Lambda^{-1}\|\le Cd^{-1/2}.
\tag{24}
$$

Apply (1) to the arrays $g_h=\Lambda^{-1}p_hu$ and $g_h=\widehat s\Lambda^{-1}p_hu$. These are legitimate Hilbert-valued arrays even though $\Lambda^{-1}$ is nonlocal and does not commute with $a_h^s$. Equations (1), (23), and (24) give

$$
\begin{aligned}
\left\|G_0\chi_1R^2S\sum_h\mathcal L_h\Lambda^{-1}p_hu\right\|
&\le C\delta\frac td\frac1d\|p_*u\|,\\
\left\|G_0\chi_1R^2\sum_h\mathcal L_h\widehat s\Lambda^{-1}p_hu\right\|
&\le C\frac td\frac td\frac1{\sqrt d}\|p_*u\|,\\
\left\|G_0\chi_1R^2K\sum_hD_h\Lambda^{-1}p_hu\right\|
&\le C\frac td\,t\sqrt d\,\frac1d\frac1d\|p_*u\|.
\end{aligned}
\tag{25}
$$

All three right sides equal $Ct^2d^{-5/2}\|p_*u\|$, hence

$$
\boxed{
\text{each transport-defect response in (25)}
\le C\frac{t^2}{d^{5/2}}\|p_*u\|
=O(N^{-7/12})
\quad(d\asymp N^{5/6}).
}
\tag{26}
$$

These are common-core identities extended by the displayed graph bounds. In particular the first line is interpreted through the bounded extension of $G_0\chi_1R^2S$; it does not demand a second slow derivative of $u$. The cutoff stays in the order shown in (23)–(25). No cutoff is passed through either inverse.

The remaining leading pieces are still

$$
G_0\chi_1\sum_hD_h\Lambda^{-1}p_hu,
\qquad
-G_0\chi_1R^2\sum_h(E^2-2d)D_h\Lambda^{-1}p_hu,
\tag{27}
$$

up to the common factor $-i$ from the physical derivative column. The first term retains the full $\widehat s^2+2d$ denominator. The second retains the actual off-axis oscillator energy. The two-excitation energy is not scalar on a general noncommuting background, and tube smallness alone supplies no new rank power. Equation (26) therefore closes the transport portion of this route, while leaving the energy defect, the connected slow-denominator contraction, and the other remaining physical nonmetric terms to be treated together. It is not a completed target lift or a positive spectral atom theorem.

## Forty-second-batch continuation

The [forty-second-batch slow-denominator calculation](binary-slow-contraction.md) now closes the leading noncommuting contraction, the genuine off-axis energy defect and the full vacuum Laplacian. It preserves the same actual moving inverse and both finite Schur corrections. The complete derivative response is $O(N^{-7/12})$ and the Laplacian response is $O(N^{-5/6})$ on the stated compact singleton data. The remaining physical geometric and interaction columns are listed there.
