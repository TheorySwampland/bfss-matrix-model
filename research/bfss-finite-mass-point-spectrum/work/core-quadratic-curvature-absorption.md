# Physical absorption of the complete projected connection

The full leading diagonal coefficient in the [actual projected connection](core-quadratic-projected-connection.md) admits a direct bound by the internal commutators, with different rank factors for the peeled and bulk blocks. Applying their ordinary physical potentials then puts this entire zeroth-order contribution below the original mass scale. This closes the coefficient estimate left open in the preceding batch; the actual differential and complementary returns remain separate.

This is a fifty-third-batch direct analytic derivation from the accepted coefficient ledger, pending independent review. No external reference or numerical computation is used. The auxiliary bulk example at the end is an analytic exploration of the new bound, not an independent audit of an unchanged proof.

## Result and hypothesis

Write the actual slow background as $b_i=\operatorname{diag}(A_i,B_i)$, with $k+\ell=N$ and $k\le K$. Fix the peeled-rank bound, radius, quadratic gap, selected-symbol gap, and the buffered Slater-graph overlap used in the accepted global equivariant phase. Retain the accepted sufficiently small internal operator curvature. Constants below depend on these fixed bounds, but not on the bulk rank. The scalar spinor label and its real reference projector remain fixed during every slow derivative. Define

\[
\kappa_A^2=\sum_{i<j}\|[A_i,A_j]\|_{\rm HS}^2,\qquad
\kappa_B^2=\sum_{i<j}\|[B_i,B_j]\|_{\rm HS}^2.
\]

The following direct finite-matrix argument gives the curvature-weighted estimate

\[
\boxed{|c_v|\le C\sqrt N\bigl(\sqrt\ell\,\kappa_A+\sqrt k\,\kappa_B\bigr)
\le C_K(N\kappa_A+\sqrt N\,\kappa_B).}
\tag{1}
\]

It does not use an internal spectral gap, commuting approximation, or a distance to the commuting locus. The substantive mechanism is that four parts of the accepted coefficient ledger are imaginary traces of real-coefficient color expressions, while its graph part has an explicit curvature insertion. The argument below records the requisite closure and the exact factors of \(i\).

## Color-expression lemma

Identify the rectangular complex color space with
\(\mathcal W=\mathbb C^k\otimes\overline{\mathbb C^\ell}\).
Use the eighteen Hermitian generators
\(X_i=A_i\otimes I\), \(Y_i=I\otimes B_i^t\).
The two families commute with each other exactly. Their commutator Hilbert–Schmidt row satisfies

\[
\delta_{\rm HS}
=\left(\ell\kappa_A^2+k\kappa_B^2\right)^{1/2}
\le\sqrt\ell\,\kappa_A+\sqrt k\,\kappa_B.
\tag{2}
\]

All auxiliary indices below are spatial, phase, or spin indices of bounded dimension; color dimension is never included in that count.

Call an expression real if it is constructed from these Hermitian color generators and real auxiliary matrices by sums, products, adjoints, uniformly bounded inverses, and real gapped functional calculus. The functional calculus needed here consists only of positive square roots and inverse square roots, and the sign of a gapped Hermitian matrix. Each has an absolutely convergent real-resolvent representation. For example,

\[
F^{-1/2}=\pi^{-1}\int_0^\infty t^{-1/2}(F+t)^{-1}\,dt,\qquad
\operatorname{sign}D=\frac2\pi\int_0^\infty D(D^2+t^2)^{-1}\,dt.
\tag{3}
\]

The specified gaps give uniform integrated bounds, including their first derivatives.

For a matrix of color operators \(M=(M_{\alpha\beta})\), define
\(M^\sharp=(M_{\alpha\beta}^*)\): take the adjoint of each color entry without transposing the auxiliary indices. This operation fixes the base Hermitian generators and real auxiliary constants. It is an isometry in Hilbert–Schmidt norm, and its operator norm is bounded by the fixed auxiliary dimension.

Every fixed real expression \(F\) has

\[
\boxed{\|F-F^\sharp\|_{\rm HS}\le C_F\delta_{\rm HS}.}
\tag{4}
\]

Here is the closure proof, which is essential to (1).

First, entries of any two such expressions commute modulo \(C\delta_{\rm HS}\). Start by commuting one base generator through an expression. The product rule and

\[
[F^{-1},X]=-F^{-1}[F,X]F^{-1}
\tag{5}
\]

prove the assertion for inverses; (3) proves it for the required functional calculus. Select a color entry of this first expression and commute it through a second expression. The same argument proves the entry-to-entry assertion. All bounds are products of operator norms and one Hilbert–Schmidt commutator norm.

Second, the multiplicative defect of \(\sharp\) is explicitly

\[
((FG)^\sharp-F^\sharp G^\sharp)_{\alpha\beta}
=\sum_\nu[G_{\nu\beta}^*,F_{\alpha\nu}^*].
\tag{6}
\]

This is controlled by the preceding entry-commutator assertion. Induction gives (4) for products and adjoints. For inverses, let $G=F^{-1}$ and $E=F^\sharp G^\sharp-I$. The multiplicative defect gives $\|E\|_{\rm HS}\le C\delta_{\rm HS}$, and the exact identities are

\[
FG^\sharp=I+E+(F-F^\sharp)G^\sharp,
\qquad
G^\sharp-G=GE+G(F-F^\sharp)G^\sharp.
\tag{6a}
\]

The bound $\|G^\sharp\|_{\rm op}\le d_{\rm aux}\|G\|_{\rm op}$ proves (4) for the inverse. No inverse of $F^\sharp$ is assumed. Finally integrate the real-resolvent representations (3). This proves (4) without an internal eigenvalue separation.

If a trace expression contains exactly one directional insertion \(\beta\), differentiate its inverse and real-resolvent formulas and use trace cyclicity to place that insertion first. This produces a finite sum, or an absolutely convergent integral, of

\[
\operatorname{Tr}_{\rm aux,\mathcal W}
[(I_{\rm aux}\otimes\beta_j)F_j].
\tag{7}
\]

The \(F_j\) are real expressions independent of \(\beta\), with the same uniform estimates. It is crucial to perform this cyclic move before using (4): commutators of \(\beta\) with the background are not small.

For a Hermitian color insertion \(Z\),

\[
2i\,\operatorname{Im}\operatorname{Tr}(ZF)
=\operatorname{Tr}_{\mathcal W}
\left[Z\,\operatorname{Tr}_{\rm aux}(F-F^\sharp)\right].
\tag{8}
\]

Indeed auxiliary partial trace turns entry-adjoint into ordinary adjoint. Equations (4) and (8) bound (7)'s imaginary part by
\(C\|Z\|_{\rm HS}\delta_{\rm HS}\).
The lifted slow insertion obeys

\[
\|\beta_A\otimes I\|_{\rm HS}=\sqrt\ell\,|\beta_A|,\qquad
\|I\otimes\beta_B^t\|_{\rm HS}=\sqrt k\,|\beta_B|.
\tag{9}
\]

Taking the supremum over one unit slow vector gives the factor \(\sqrt N\) in (1). No slow-coordinate count is added.

## Frame-free real expression for the selected oscillator

An arbitrary orthonormal boson frame must not be treated as a real expression. Work instead on the ambient nine-tuple color space with

\[
P=P_{\ker L}=I-L^*(LL^*)^{-1}L,\qquad Q=I-P.
\tag{10}
\]

This is a real expression. In complex rectangular notation the actual frozen canonical coefficient has the form \((A,iB)\), with \(A,B\) real expressions. The factors \(i\) in \(H=iL^*T^{-1}\) and \(V^*=-iD\) cancel in the kinetic coefficient. The curvature coefficient has one common \(i\). Its correction \(-T_vB_{s0}\) has the same property: the internal Hermitian bracket is \(-i\) times the associative commutator, so after extracting the common \(i\) the remaining expression has real coefficients.

Use the ambient maps \(A P\), \(iBP\), and add \(Q\oplus Q\) to their positive phase square. This gives a positive gapped \(G_{\rm ext}\) on the full doubled ambient space. It commutes with \(P\oplus P\); the canonical phase matrix does too. The extra normal modes are identity oscillators, and can be subtracted at the end. Thus no choice of \(E_b\) enters any expression.

In momentum/position order, the diagonal blocks of \(G_{\rm ext}\) are real expressions and its cross blocks are \(i\) times real expressions. With the constant unitary \(\mathcal D=\operatorname{diag}(I,iI)\),

\[
G_0=\mathcal D^*G_{\rm ext}\mathcal D
\quad\hbox{is a real expression},\qquad
\mathcal D^*J_{\rm can}\mathcal D=iK_0,
\tag{11}
\]

where \(K_0\) is a real symmetric involution, up to the harmless canonical sign convention. Therefore

\[
\Sigma_0=\frac12G_0^{-1/2}
\left|G_0^{1/2}K_0G_0^{1/2}\right|G_0^{-1/2}
\tag{12}
\]

is a real expression. The physical phase covariance is obtained from
\(\mathcal D\Sigma_0\mathcal D^*\) by subtracting the normal covariance
\(\frac12(Q\oplus Q)\). Consequently its position block is real, and its mixed position/momentum block is \(i\) times a real expression.

The Gaussian matrices, extended by \(R=I\), \(I=0\) on \(Q\), thus satisfy

\[
R\ \hbox{is a real expression},\qquad
I=iI_0\ \hbox{with }I_0\hbox{ a real expression}.
\tag{13}
\]

Here the \(i\) in (13) is the ordinary rectangular-color complex structure, whereas \(I\) is the real symmetric quadratic-phase matrix in the Gaussian notation of the accepted note. Complex-linear real symmetric maps correspond to Hermitian matrices in this color representation; (13) is compatible with that symmetry.

This also gives an explicit frame-free fermionic matrix. In the canonical convention $J_{\rm can}=\left(\begin{smallmatrix}0&-1\\1&0\end{smallmatrix}\right)$, put $\mathscr L=(AP,iBP)$. Then

\[
\mathscr L J_{\rm can}\mathscr L^*
=i(BPA^*+APB^*)=:iD_{\rm ferm},
\qquad
K_{\rm ferm}=\pm iD_{\rm ferm}(D_{\rm ferm}^2)^{-1/2}.
\tag{13a}
\]

The other canonical sign convention changes only the common sign. The matrix $D_{\rm ferm}$ is Hermitian and is a real expression. Its actual selected gap therefore makes its sign projector a real expression. The reference projector onto the chosen eigenspace of the real matrix $\gamma^n$ is real, so the accepted Slater graph and its buffered graph inverse are real expressions as well. This uses the actual modified coefficient $B$, including the graph curvature correction, throughout.

## Complete trace ledger

The accepted coefficient is

\[
c_v=-iC_sA^{\rm intr}+a_G+C_sa_Y+a_V+a_{\rm gr}.
\tag{14}
\]

The following reductions are exact. Bounds are applied only after the reductions.

For fermionic Berry phase, the Slater formula gives

\[
-iA_F(\beta)
=\operatorname{Im}\operatorname{Tr}
[(I+X^*X)^{-1}X^*d_\beta X].
\tag{15}
\]

The graph \(X\) is real by the preceding construction. Differentiation inserts \(\beta\) exactly once. Cyclicity reduces (15) to (7), and (4)–(9) apply.

For bosonic Berry phase, use the intrinsic formula
\(A_B=-\frac i4\operatorname{Tr}_{\mathbb R}(R^{-1}\nabla I)\).
On the ambient bundle the derivative can be written with \(P(dI)P\); at a point this agrees with a parallel orthonormal frame. All operators in the trace act on \(P\), so derivatives of a freely chosen frame do not occur. By (13), this is, up to fixed real factors, the imaginary complex trace of a real expression with one \(\beta\) insertion:

\[
\operatorname{Tr}_{\mathbb R}(iF)
=2\operatorname{Re}\operatorname{Tr}_{\mathbb C}(iF)
=-2\operatorname{Im}\operatorname{Tr}_{\mathbb C}F.
\tag{16}
\]

For the pre-graph shear, the intrinsic ambient matrix is

\[
J_{{\rm old},\beta}=-P D^*T^{-1}L_\beta P
\tag{17}
\]

with fixed signs determined by the accepted convention. It is a real expression with one directional insertion. The accepted shear trace
\(-\frac12\operatorname{Tr}_{\mathbb R}(J_{{\rm old},\beta}^*IR^{-1})\)
therefore has exactly the form (16), and again (7)–(9) apply.

For Gauss/density, use the already-combined symmetric trace in the accepted formula (11), adding no separate density term. In rectangular complex notation,

\[
H=i\widetilde H,\qquad
R_c^{\rm tot}=-iF_c,\qquad
K_{\rm ferm}=\pm i\,\operatorname{sign}D_{\rm ferm},
\tag{18}
\]

where all tilded, \(F_c\), and sign factors are real expressions, and \(F_c\) has one Hermitian slow-color insertion. Thus
\((B_\sigma R_c+R_cB_\sigma^*)K_{\rm ferm}\)
is \(i\) times a real expression. Its real trace is an imaginary complex trace as in (16). Equation (8) gives the required actual-curvature bound.

For quadratic curvature, the Hermitian bracket is
\(-i(z_i z_j^*-z_j z_i^*)\) in the peeled block, with the corresponding reversed product in the bulk block. Gaussian expectation replaces the quadratic products by the embedded position covariance, which is real by (11)–(12). Pairing with a slow Hermitian test matrix therefore gives, up to fixed signs and normalization factors, an imaginary complex trace with one insertion and a real coefficient. This proves the same bound for \(a_V\).

Finally \(a_{\rm gr}\) is controlled directly, without an imaginary-trace argument. Pair it with a slow fermion test vector \(\beta\), and write \(F_\beta x=Z(E x)^*C_s^*\beta\). Then

\[
\langle\beta,a_{\rm gr}\rangle
=\frac12\operatorname{Tr}
[F_\beta^*H^*H F_{B_0}\Sigma].
\tag{19}
\]

All non-insertion factors have bounded operator norm. Rectangular multiplication and the fact that \(B_0\) is a fixed sum of internal commutators give

\[
\|F_\beta\|_{\rm HS}
\le C(\sqrt\ell|\beta_A|+\sqrt k|\beta_B|),\qquad
\|F_{B_0}\|_{\rm HS}\le C\delta_{\rm HS}.
\tag{20}
\]

Hilbert–Schmidt duality proves (1) for this last term. Combining the five parts proves the full coefficient bound. The Gauss and quadratic-curvature tests here range over the entire slow fermion coefficient space, including components outside $\operatorname{ran}C_s$. Projection from ambient \(\mathfrak u(k)\oplus\mathfrak u(\ell)\) to the actual trace-free slow space is orthogonal and cannot increase it.

## Physical potential absorption

Use the inherited parent normalization, without rescaling either child by its own rank:

\[
h=(N^2-1)^{-1},\qquad
s=\sqrt{(N^2-1)/N},\qquad
\lambda=hs,\qquad
q_{\rm slow}=q_A^{h,s}+q_B^{h,s}+q_{\rm center}^{h}.
\tag{21}
\]

Let $\eta$ be an ordinary physical slow form vector supported in the fixed buffered region above, and write $M=\|\eta\|^2$. This is the actual residual block-Gauss space inherited by the equivariant vacuum coefficient, as in [canonical slow transfer](core-quadratic-slow-transfer.md). Every estimate is first valid on its physical smooth core and then extends by form closure. The radius bound is retained on the support.

For a rank-$n$ child with bounded Hilbert--Schmidt radius, the unscaled fermion Yukawa coefficient has operator norm at most $C_\rho n^{3/2}$. Indeed its one-particle coefficient is a fixed spin matrix times the adjoint color action, with Hilbert--Schmidt norm at most $C\sqrt n\,|b|$. Its dimension is $O(n^2)$, so its trace norm is at most $Cn^{3/2}|b|$; the Clifford bilinear has norm bounded by a fixed multiple of that trace norm. The kinetic term is nonnegative. Separating the quartic potential from the physical child Hamiltonian therefore gives

\[
\begin{aligned}
s^2\|\kappa_A\eta\|^2
&\le C_K\bigl(q_A^{h,s}[\eta]+hsM\bigr),\\
s^2\|\kappa_B\eta\|^2
&\le C_\rho\bigl(q_B^{h,s}[\eta]+hs\ell^{3/2}M\bigr).
\end{aligned}
\tag{22}
\]

All fixed Hamiltonian normalization factors are included in $C_K,C_\rho$. These are physical form bounds, so the ordinary Gauss derivative is retained even when the tested connection component points along a color orbit. The rank-one child case has zero internal commutator and causes no exception.

By the exact CAR normalization $\|\theta_s(c)\|^2=|c|^2/2$, equations (1) and (22) give

\[
\begin{aligned}
\|h\theta_s(c_v)\eta\|^2
&\le C_K h^2\left(N^2\|\kappa_A\eta\|^2
                        +N\|\kappa_B\eta\|^2\right)\\
&\le C_K\left[
\frac{h^2N^2}{s^2}q_A^{h,s}[\eta]
+\frac{h^2N}{s^2}q_B^{h,s}[\eta]
+\frac{h^3N^2}{s}M
+\frac{h^3N\ell^{3/2}}sM\right].
\end{aligned}
\tag{23}
\]

In particular the separated and combined estimates are

\[
\begin{gathered}
h^2N^2\|\kappa_A\eta\|^2
\le C_KN^{-3}q_A^{h,s}[\eta]+C_KN^{-9/2}M,\\
h^2N\|\kappa_B\eta\|^2
\le C_KN^{-4}q_B^{h,s}[\eta]+C_KN^{-4}M,\\
\boxed{\quad
\|h\theta_s(c_v)\eta\|^2
\le C_KN^{-3}q_{\rm slow}[\eta]+C_KN^{-4}M.
\quad}
\end{gathered}
\tag{24}
\]

The norm remainder $N^{-4}\asymp h^2$ is smaller than the target $h^{5/3}\asymp N^{-10/3}$. This conclusion is uniform at fixed external gap and graph buffer; no shrinking-threshold uniformity is asserted.

For example, set $Z_v=h\theta_s(c_v)$ and $S_v=D_{s,v}$. The physical child superalgebra gives $\|S_v\eta\|^2=q_{\rm slow}[\eta]$ in the accepted normalization. For any fixed $0<\sigma<2/3$, Cauchy--Young with parameter $N^{-\sigma}$ gives

\[
\left|\|(S_v+Z_v)\eta\|^2-q_{\rm slow}[\eta]\right|
\le C_KN^{-\sigma}q_{\rm slow}[\eta]
  +C_KN^{-4+\sigma}M.
\tag{25}
\]

Here $N^{-3+\sigma}\le N^{-\sigma}$ and the remaining squared coefficient term is smaller. Thus this leading diagonal connection is a vanishing relative form perturbation with a remainder below mass order, even after its cross term with the canonical charge is included. Equation (25) concerns exactly $S_v+Z_v$, not the complete compressed or physical charge.

The linear Pauli coefficient in the preceding batch is consistent with (24): its curvature lies in the fixed peeled block, where the larger $N$ coefficient is paid by the finite-rank physical potential. The improvement comes from this physical estimate and the asymmetric color trace, not from discarding that nonzero coefficient.

## Bulk replication check and limitation

The existing helper independently explored a distinct bulk-only Pauli family:
\(A_8=R\sigma_z,A_9=0\),
\(B_8=\delta\sigma_z\otimes I_M,B_9=e\sigma_y\otimes I_M\).
Its radius is \(2R^2+2M(\delta^2+e^2)\), and its quadratic gap is
\(R^2-\delta^2-e^2\). Exact color symmetries and commuting cancellation give
\(c_A=O(M\delta^2e^2)\), \(c_B=O(\sqrt M\,|\delta e|)\).
Since \(\kappa_B=2\sqrt{2M}|\delta e|\) and bounded radius forces
\(|\delta e|\le C/M\), this family even has \(|c_v|\le C\kappa_B\).
It gives no counterexample to (1).

This note bounds the complete leading diagonal coefficient at fixed external gaps and graph buffer. It does not estimate the actual differential return, higher normal terms, or complementary fast response, and therefore does not by itself prove mass-order physical transfer. The color-expression argument is a new derivation whose use in the root theorem should retain its explicit fixed-gap and real-structure hypotheses.

## Fifty-fourth-batch continuation

The fifty-fourth-batch [bulk derivative theorem](core-quadratic-bulk-derivative.md) separately closes the complete actual metric differential row below mass order. The [native covariant-return theorem](core-quadratic-covariant-return.md) controls its complementary range defect. The diagonal coefficient result here is retained unchanged; the even vacuum/excited zeroth-order return still requires its own estimate.
