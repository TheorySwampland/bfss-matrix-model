# Complete-block axial interaction estimate

## Result

On an axially ordered complete block slice, transverse operator caps give a uniform scalar allowance while preserving coefficient one on the entire slow BFSS Hamiltonian. The bosonic constant is optimal. The complete cross fermion gap is at least the axial separation even when the transverse blocks do not commute, and its vacuum mismatch is quadratic in the transverse amplitude.

The complete [entry](../ENTRY.md), [problem](../input/problem.md), and [axial extension instruction](live-axial-subfamily-root18.md) were read. The exact physical coordinate construction and its closed domain are separate inputs. The [cross fermion derivation](live-block-cross-fermion18.md) supplies the finite-matrix and frozen heat proof; the [fixed-fiber trace proof](live-block-axial-gt-check18.md) supplies the interacting slow trace step. The final section distinguishes these ingredients from prior work.

Fix a partition \(N=\sum_{a=1}^k n_a\), \(k\ge2\), and the orthogonal real color decomposition into complete block-diagonal traceless and cross-block Hermitian matrices,

\[
\mathfrak{su}(N)_{\rm Herm}=S\oplus F,
\qquad d_S=\sum_a n_a^2-1,
\qquad d_F=N^2-\sum_a n_a^2.
\tag{1}
\]

Let \(B_I\in S\), \(Y_1=0\), and \(Y_\mu\in F\) for \(2\le\mu\le9\). Assume the block spectra of \(B_1\) are ordered and separated by at least \(r>0\). There is no upper bound on the axial diameter. Impose

\[
\sum_{\mu=2}^9 B_\mu^2\le L^2I_N,
\qquad
\sum_{\mu=2}^9 Y_\mu^2\le\tau^2I_N.
\tag{2}
\]

Write \(V_N(X)=\frac N2\sum_{I<J}\|[X_I,X_J]\|_{\rm HS}^2\), and define

\[
V_{\rm ax}(B_1,Y)=\frac N2\sum_{\mu=2}^9\|[B_1,Y_\mu]\|_{\rm HS}^2.
\tag{3}
\]

Then

\[
\boxed{V_N(B+Y)\ge V_N(B)+V_{\rm ax}(B_1,Y)-N^2L^2\tau^2.}
\tag{4}
\]

Set \(d=N^2-1\). The complete axial boson–fermion comparator has scalar allowance

\[
\boxed{
\mathcal E_N(r,L,\tau)
=N^2L^2\tau^2
+\min\{8d_F,4N^2\}\frac{L^2}{r}
+16\sqrt2d\tau.
}
\tag{5}
\]

For \(\tau=c/\sqrt r\), uniformly over the partition and rank,

\[
\frac{\mathcal E_N}{N^2}
\le\frac{L^2c^2+4L^2}{r}+\frac{16\sqrt2c}{\sqrt r}
\longrightarrow0
\quad(r\longrightarrow\infty)
\tag{6}
\]

at fixed \(L,c\). This is an interaction allowance on the stated local family, not a global configuration cover or a regulator limit.

## Exact quartic decomposition

For transverse \(\mu<\nu\), set

\[
C_{\mu\nu}=[B_\mu,B_\nu],\qquad
R_{\mu\nu}=[B_\mu,Y_\nu]+[Y_\mu,B_\nu],\qquad
Q_{\mu\nu}=[Y_\mu,Y_\nu].
\tag{7}
\]

Let \(P_S,P_F\) denote the corresponding orthogonal projections on anti-Hermitian matrices. Complete-block algebra closure gives \(C\in S\), \(R\in F\), and \([B_1,Y_\mu]\in F\). Therefore, with \(\langle U,V\rangle=\operatorname{ReTr}(U^*V)\),

\[
\begin{aligned}
V_N(B+Y)={}&V_N(B)+V_{\rm ax}(B_1,Y)
+N\sum_{2\le\mu<\nu\le9}\langle C_{\mu\nu},Q_{\mu\nu}\rangle\\
&+\frac N2\sum_{2\le\mu<\nu\le9}
\left(\|P_SQ_{\mu\nu}\|_{\rm HS}^2
+\|R_{\mu\nu}+P_FQ_{\mu\nu}\|_{\rm HS}^2\right).
\end{aligned}
\tag{8}
\]

For \(k\ge3\), a product of two different cross pairs may contribute to \(P_FQ\). Every such triangle term stays in the last complete nonnegative square. It need not be estimated separately and is not discarded from that square.

Put \(A=\sum_{\mu=2}^9B_\mu Y_\mu\). Expanding the commutators and using cyclicity gives

\[
\begin{aligned}
\mathcal S
&:=\sum_{\mu<\nu}\operatorname{ReTr}
\bigl([B_\mu,B_\nu]^*[Y_\mu,Y_\nu]\bigr)\\
&=\|A\|_{\rm HS}^2
-\sum_{\mu,\nu}\operatorname{ReTr}
\bigl((B_\mu Y_\nu)^*(B_\nu Y_\mu)\bigr)\\
&\ge-\sum_{\mu,\nu}\|B_\mu Y_\nu\|_{\rm HS}^2\\
&=-\sum_\nu\operatorname{Tr}
\left(Y_\nu\left(\sum_\mu B_\mu^2\right)Y_\nu\right)\\
&\ge-L^2\sum_\nu\operatorname{Tr}Y_\nu^2
\ge-NL^2\tau^2.
\end{aligned}
\tag{9}
\]

The first inequality applies \(\operatorname{Re}\langle U,V\rangle\le(\|U\|^2+\|V\|^2)/2\) and sums the two symmetric index families. Substitution into (8) proves (4). There is no fractional loss of \(V_N(B)\).

## Optimal constant

The coefficient one in (4) is sharp already for \(N=4\) and two blocks of rank two. With Pauli matrices \(a=p=\sigma_x\), \(q=\sigma_z\), use

\[
\begin{gathered}
B_1=\operatorname{diag}(-rI_2/2,rI_2/2),\\
B_2=\frac L{\sqrt2}I_2\otimes p,
\qquad B_3=\frac L{\sqrt2}I_2\otimes q,\\
Y_2=\frac\tau{\sqrt2}a\otimes p,
\qquad Y_3=-\frac\tau{\sqrt2}a\otimes q,
\end{gathered}
\tag{10}
\]

and set the remaining transverse matrices to zero. Both caps in (2) are saturated, \(R_{23}=0\), \(P_FQ_{23}=0\), and direct substitution gives

\[
V_N(B+Y)-V_N(B)-V_{\rm ax}(B_1,Y)
=-N^2L^2\tau^2+\frac{N^2}{2}\tau^4.
\tag{11}
\]

Sending \(\tau/L\) to zero rules out a smaller uniform constant. The axial separation can be arbitrary in this example.

## Complete cross fermion

The block-diagonal background preserves \(S\) and \(F\) under the adjoint action. The full Clifford module therefore has a fixed graded tensor factorization \(\mathcal F_S\widehat\otimes\mathcal F_F\), and the even background Yukawa operator splits exactly as

\[
F_N(B)=F_S(B)\otimes I+I\otimes F_F(B).
\tag{12}
\]

The relative scalar fermions belong to \(\mathcal F_S\). There is no scalar replacement or vacuum restriction of \(F_S(B)\).

On \(\mathbb C^{16}\otimes F_{\mathbb C}\), put

\[
D_I=\operatorname{ad}_F B_I,\quad e=|D_1|\ge rI,\quad
M_0=\Gamma^1\otimes D_1,\quad
W=\sum_{\mu=2}^9\Gamma^\mu\otimes D_\mu,\quad M=M_0+W.
\tag{13}
\]

Ordering makes \(\operatorname{sign}D_1\) scalar on each oriented rectangular block. Hence it commutes with every \(D_\mu\). The self-adjoint involution \(J=\Gamma^1\otimes\operatorname{sign}D_1\) obeys

\[
\{J,M\}=2I_{16}\otimes e\ge2rI.
\tag{14}
\]

Testing on a normalized \(M\)-eigenvector yields \(|\lambda|\ge r\). This gives the exact full cross excitation gap without a condition relating \(L\) to \(r\).

The actual fermion vacuum is \(-\frac14\operatorname{Tr}|M|\). The axial oscillator zero point is \(E_0=\frac14\operatorname{Tr}|M_0|=4\operatorname{Tr}_F e\). Define

\[
\Delta_F=\frac14\bigl(\operatorname{Tr}|M|-\operatorname{Tr}|M_0|\bigr).
\tag{15}
\]

The trace first variation vanishes, \(\operatorname{Tr}(JW)=0\), by the transverse gamma trace. The global weighted trace inequality from the linked cross fermion proof gives

\[
0\le\Delta_F
\le\frac18\operatorname{Tr}\bigl(W(I_{16}\otimes e^{-1})W\bigr)
=2\sum_\mu\operatorname{Tr}_F(D_\mu e^{-1}D_\mu)
\le E_F:=\min\{8d_F,4N^2\}\frac{L^2}{r}.
\tag{16}
\]

For completeness, the two trace constants follow from

\[
\sum_\mu D_\mu^2\le4L^2I_F,
\qquad
\sum_\mu\operatorname{Tr}_F D_\mu^2
\le\sum_\mu\operatorname{Tr}_{\operatorname{Mat}_N}(\operatorname{ad}B_\mu)^2
\le2N^2L^2.
\tag{17}
\]

The first uses the left/right commutator column estimate. The second uses \(\operatorname{Tr}_{\operatorname{Mat}_N}(\operatorname{ad}A)^2=2N\operatorname{Tr}A^2-2(\operatorname{Tr}A)^2\). There is no dependence on the largest axial eigenvalue.

The fixed fast Hamiltonian is

\[
h_{\rm ax}(B)=-\frac1{2N}\Delta_Y+V_{\rm ax}(B_1,Y)+F_F(B).
\tag{18}
\]

It has \(8d_F\) real bosonic modes and \(8d_F\) complex fermion modes. The axial zero point cancels the background vacuum up to the actual defect \(\Delta_F\), and all excitation frequencies are at least \(r\). Therefore, on the full fast space or any fixed open Dirichlet cap,

\[
h_{\rm ax}(B)\ge-E_F,
\qquad
\operatorname{Tr}_{\rm fast}e^{-\beta h_{\rm ax}(B)}
\le e^{\beta E_F}\coth(\beta r/2)^{8d_F}.
\tag{19}
\]

Dirichlet restriction only increases the eigenvalues. Equation (19) includes every fermion occupation and every bosonic level.

## Complete fast-coordinate Yukawa

The remaining Yukawa term is the full operator \(F_N(Y)\). For \(k\ge3\), it includes fast-fast triangle coefficients as well as slow-fast coefficients. It is not part of an operator acting only on \(\mathcal F_F\).

On the full traceless adjoint color space, the second cap in (2) implies

\[
\sum_{\mu=2}^9(\operatorname{ad}Y_\mu)^2\le4\tau^2I,
\qquad
\left\|\sum_{\mu=2}^9\Gamma^\mu\otimes\operatorname{ad}Y_\mu\right\|
\le4\sqrt2\tau.
\tag{20}
\]

The one-particle dimension is \(16d\), so the physical Clifford normalization yields

\[
\boxed{\|F_N(Y)\|\le\frac14\operatorname{Tr}|M_Y|
\le16\sqrt2d\tau.}
\tag{21}
\]

No slow fermion multiplicity has been omitted. This scalar estimate handles the whole remaining Yukawa operator.

## Form and heat interface

For \(m>0\) and \(\beta>0\), use the flat product domain consisting of an open ordered slow region satisfying the first cap and a fixed open fast Gram cap satisfying the second. Let

\[
H_{S,m}=-\frac1{2N}\Delta_B+V_N(B)+F_S(B)+\frac{Nm^2}{2}|B|^2
\tag{22}
\]

be the actual full slow Dirichlet operator. It uses the inherited metric and the ambient normalization \(N\), includes all relative scalar coordinates and their fermions, and is not a product of separately singlet child operators.

Let \(\mathscr K_{\rm flat}\) denote the full flat kinetic form in \((B,Y)\), the potential \(V_N(B+Y)\), every physical fermion, and the full positive mass. Equations (4), (12), and (21), together with \(|B+Y|^2=|B|^2+|Y|^2\), give on its compact smooth core

\[
\boxed{
\mathscr K_{\rm flat}
\ge H_{S,m}\otimes I+I_S\otimes h_{\rm ax}(B)
-\bigl(N^2L^2\tau^2+16\sqrt2d\tau\bigr).
}
\tag{23}
\]

The notation \(I_S\otimes h_{\rm ax}(B)\) means the decomposable fast operator over the slow base. Every coefficient of \(H_{S,m}\) is one. Combining (19) and (23) gives \(\mathscr K_{\rm flat}\ge H_{S,m}-\mathcal E_N\).

For a physical axial slice, suppose its Haar half-density isometry identifies the actual physical compact core with residual-block-equivariant sections and gives the exact flat kinetic form plus a nonnegative orbital square. Then (23) applies on that image. A physical theorem must additionally pass this comparison to the closed physical Dirichlet domain before enlarging to the full product coefficient space. At \(m>0\), the [independent domain proof](live-block-axial-domain-check18.md), equations (6)–(13), performs this step using a common scalar shift and the lower bound in (19).

After that domain inclusion, the fixed-fiber Golden–Thompson theorem gives the actual interacting slow trace bound

\[
\boxed{
\operatorname{Tr}_{\rm phys}e^{-\beta H^D_{N,m}}
\le e^{\beta\mathcal E_N(r,L,\tau)}
\coth(\beta r/2)^{8d_F}
\operatorname{Tr}_{L^2(U_S)\otimes\mathcal F_S}e^{-\beta H_{S,m}}.
}
\tag{24}
\]

Here (24) is conditional on the stated physical isometry and closed-domain input; it is not an independent proof of that input. The slow factor remains its ordinary full matrix trace. The pointwise fast diagonalization used to prove (19) is never differentiated. There is no fast-vacuum projection, replacement of the slow Yukawa term, or additional factor for relative scalar fermions outside the slow trace.

## Provenance and scope

The earlier [exact spectral geometry](../work/dilute-geometry-review.md), equations (1)–(7) and its multiple-block extension (12)–(14), already proves the ordered associated-bundle chart, cross determinant density, harmonic half-density for the inherited block metric, and the flat kinetic term with coefficient one plus a positive orbital square. Its spectral-projector argument already allows eigenvalue collisions inside a block. The [physical multiblock dressing](../work/physical-multiblock-dressing.md), equations (5)–(7), uses this geometry for a specified slow Gaussian and fast trial family. Those geometric mechanisms are prior results.

The [coherent block stability](../work/coherent-block-stability.md), equations (15)–(17), already uses a fixed fast fiber and a matrix-valued slow Golden–Thompson trace. Its slow coefficient is \(1-2(1+2\sqrt2)/g^3\), and its joint kinetic model is explicitly not identified with the physical horizontal geometry. The [two-block canonical heat theorem](../work/two-block-canonical-heat.md), equations (14)–(18), also preserves an interacting slow trace after its physical coefficient loss. The present interface does not claim the trace mechanism as new.

The earlier [local cluster trace](../work/cluster-local-trace.md), equations (14)–(16), already recovers full internal coefficients at the form level by reserving a fast fraction and estimating a signed oscillator-curvature defect. Its actual heat theorem replaces the bounded internal Yukawa term by a scalar and has a mass-dependent separation condition. Its domain caps all nine internal traceless matrices but leaves relative centers and fast coordinates unrestricted. The present transverse total-Gram and fast-Gram caps are different hypotheses, so the new statement is not a uniform strengthening of that theorem.

The substantive interaction improvement is (4), with optimal constant one and no slow quartic loss, together with (16), (19), and (21) on the full capped state space. The ordered fermion gap is a complete-block direct sum of the earlier two-block anticommutator mechanism. The broader all-state physical heat result additionally needs the domain and geometry assembly specified above.

These estimates are local in an axially separated complete-block family. They do not apply to an arbitrary sparse slow graph, provide a collision cover or IMS overlap budget, interchange the regulator and rank limits, or prove the requested low-temperature coefficient.

All twenty-four equations passed the [complete independent review](live-block-axial-interaction-review18.md). The quartic identity, its constant, and the sharp example were independently rederived by a separate algebraic checker. The cross fermion trace inequality and normalization have their own independent check recorded in the linked cross fermion source; a second checker also reviewed equations (12)–(24). No old committed source is modified by this note.
