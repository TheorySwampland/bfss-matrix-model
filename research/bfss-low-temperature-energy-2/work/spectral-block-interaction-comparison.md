# Spectral block interaction comparison

This continuation replaces the old error proportional to the internal amplitude by a quadratic error divided by the separation. It also replaces the transverse-center error \(O(B)\) by \(O(B^2/R)\). The resulting **interaction** lower bound and frozen vacuum upper compression have a decaying error per \(N^2\) on macroscopic block charts.

The strongest fixed-direction result, proved below in [collinear comparison without a tube](#collinear-comparison-without-a-tube), uses the complete positive transverse off-block square and requires no fast-amplitude cutoff, for any number of blocks. Its error density is \(C_\epsilon[(a^2+B^2)/R+R^{-2}]\). A fuller center-vector reference also gives an interaction comparison, using the cubic annihilation completion on a tube; the two-block cubic vanishes identically. These statements retain the internal Hamiltonian, charged slow degrees of freedom, and the original positive scalar regulator. The moving-vacuum kinetic and orbit compression remains a separate input.

The [entry](../ENTRY.md) was reread in full. The forum is closed and no partner unit is used.

## Chart and reference

Use the partial spectral slice from [center-aware fast energy](center-aware-fast-energy.md#new-actual-form-comparison), with \(X_1\) block diagonal and off-block fast coordinates only in directions \(2,\ldots,9\). Write

\[
X_I=C_I+A_I+Y_I,\qquad
C_I=\operatorname{diag}(c_{1I}I_{n_1},\ldots,c_{kI}I_{n_k}),
\quad A_I=\operatorname{diag}(A_{1I},\ldots,A_{kI}),
\quad \operatorname{Tr}A_{pI}=0,
\quad Y_1=0.
\tag{1}
\]

The \(Y_I\) are strictly off block. Put

\[
\lambda_{pq}=|c_{p1}-c_{q1}|,\quad
b_{pq}=(c_{pI}-c_{qI})_{I=2}^9,\quad
r_{pq}=\sqrt{\lambda_{pq}^2+|b_{pq}|^2}.
\]

Assume

\[
\lambda_{pq}\ge R>0,\qquad |b_{pq}|\le B\le R,
\qquad a^2:=\sum_{I=1}^9\|A_I\|_{\rm op}^2,
\qquad R\ge4a.
\tag{2}
\]

Then the actual longitudinal spectra of distinct blocks are separated by at least \(R/2\). Each block rank is arbitrary. In particular, a fixed number of blocks may have ranks proportional to \(N\); no estimate below requires singleton blocks.

For \(I<J\), let

\[
(\mathcal L_CY)_{IJ}=([C_I,Y_J]+[Y_I,C_J])/i,
\quad
(\mathcal L_AY)_{IJ}=([A_I,Y_J]+[Y_I,A_J])/i,
\quad Q(Y)_{IJ}=[Y_I,Y_J]/i.
\tag{3}
\]

Scale the real fast coordinates by \(x=\sqrt N\,Y\), so their flat kinetic form is \(-\Delta_x/2\). On a rectangular color sector \((p,q)\), the quadratic matrix is

\[
\mathcal L_C^*\mathcal L_C
=r_{pq}^2 I_8-b_{pq}b_{pq}^{\mathsf T}.
\tag{4}
\]

It has seven eigenvalues \(r_{pq}^2\) and one eigenvalue \(\lambda_{pq}^2\), each duplicated for the two real color coordinates. Define

\[
\Omega=\sqrt{\mathcal L_C^*\mathcal L_C+sI},\qquad
K_b=\sum_\mu\omega_\mu a_\mu^\dagger a_\mu,
\qquad K_f=\sum_{p<q}r_{pq}\,\mathcal N_{f,pq},\qquad K=K_b+K_f.
\tag{5}
\]

The background fermions see the full vector \(c_p-c_q\); their filled-band energy per complex color root is \(-8r_{pq}\). The real bosonic dimension and complex fermion number are both

\[
m=16\sum_{p<q}n_pn_q\le8N^2.
\tag{6}
\]

The exact scalar remainder of the quadratic reference is

\[
E_{\rm reg}-D_{\rm ang},
\]

where

\[
\begin{aligned}
E_{\rm reg}
&=\sum_{p<q}n_pn_q
\left[7\bigl(\sqrt{r_{pq}^2+s}-r_{pq}\bigr)
+\sqrt{\lambda_{pq}^2+s}-\lambda_{pq}\right]\ge0,\\
D_{\rm ang}
&=\sum_{p<q}n_pn_q(r_{pq}-\lambda_{pq})
\le\frac{N^2B^2}{4R}.
\end{aligned}
\tag{7}
\]

The last bound uses \(r-\lambda=|b|^2/(r+\lambda)\). This quadratic angular deficit is the improvement over an absolute norm estimate on the transverse-center Yukawa term. The positive \(E_{\rm reg}\), the scalar mass on all slow coordinates, and the scalar mass inside \(\Omega\) are retained. There is no vacuum-energy subtraction.

## Interaction decomposition

Keep the complete internal block Hamiltonian in the slow operator. The remaining bosonic interactions are

\[
\begin{aligned}
V_{CA}&=\langle\mathcal L_Cx,\mathcal L_Ax\rangle,\qquad
V_{A2}=\tfrac12\|\mathcal L_Ax\|^2\ge0,\\
W_A&=N\langle Q(A),Q(Y)\rangle,\\
V_3&=N^{-1/2}\langle(\mathcal L_C+\mathcal L_A)x,Q(x)\rangle,\qquad
V_4=\frac1{2N}\|Q(x)\|^2\ge0.
\end{aligned}
\tag{8}
\]

The remaining Yukawa terms are \(F_{A,\rm cross}\), with a block-internal bosonic coefficient and two fast fermions, and \(F_Y\), linear in the off-block coordinate and with all allowed fermion assignments. The decomposition (8) keeps the signs of the mixed quartic terms; in particular, \(W_A\) is not discarded as positive.

## Quadratic boson lemma

Let a real quadratic fast perturbation be \(V=x^{\mathsf T}\mathsf Bx\), with \(\mathsf B\) symmetric, and put \(\mathsf T=\Omega^{-1/2}\mathsf B\Omega^{-1/2}\). Suppose \(\operatorname{Tr}\mathsf T=0\). If \(\|\mathsf T\|\le b\), normal ordering gives

\[
V=a^\dagger\mathsf T a
+\frac12(a^\dagger\mathsf T a^\dagger+a\mathsf T a).
\]

For every \(\varepsilon>0\),

\[
\boxed{
\mathord\pm V
\le\left(\frac bR+\varepsilon+\frac{b^2}{4\varepsilon R^2}\right)K_b
+\frac{\operatorname{Tr}\mathsf T^2}{4\varepsilon R}.}
\tag{9}
\]

Indeed the number-conserving part is bounded by \(bK_b/R\). For the pair term set \(B_i=\tfrac12\sum_j\mathsf T_{ij}a_j^\dagger\), complete the annihilation squares \(\varepsilon\omega_i a_i^\dagger a_i+a_i^\dagger B_i+B_i^\dagger a_i\), and use

\[
a^{\mathsf T}\mathsf T\Omega^{-1}\mathsf T a^\dagger
\le\frac{b^2}{R^2}K_b+\frac{\operatorname{Tr}\mathsf T^2}{R}.
\]

For \(V_{CA}\), the vacuum scalar vanishes exactly. Within a rectangle the spatial frequency matrix depends only on the two scalar centers. Every color trace from \(\mathcal L_A\) is proportional to

\[
n_q\operatorname{Tr}A_{pI}-n_p\operatorname{Tr}A_{qI}=0.
\tag{10}
\]

Thus \(\operatorname{Tr}\mathsf T=0\), even for unequal frequencies in different rectangles. Also \(\|\mathcal L_A\|\le2\sqrt2\,a\), and (2) bounds \(r_{pq}/\lambda_{pq}\le\sqrt2\). Applying these bounds separately on each preserved rectangle gives

\[
\|\mathsf T\|\le4a,\qquad
\operatorname{Tr}\mathsf T^2\le16ma^2.
\tag{11}
\]

Equations (9)–(11) therefore cost \(O(ma^2/(\varepsilon R))\), rather than \(O(ma)\). It is essential to keep the zero normal-ordering scalar before taking norms.

## Quadratic fermion lemma

In fast creation and annihilation operators, write a Hermitian quadratic perturbation with zero filled-vacuum expectation as

\[
V_F=f^\dagger h f
+\frac12(f^\dagger\Delta f^\dagger+\text{adjoint}),
\qquad h=h^\dagger,
\quad \Delta^{\mathsf T}=-\Delta.
\]

If \(\|h\|\le b_f\), the same annihilation completion, now using the CAR, gives

\[
\boxed{
\mathord\pm V_F
\le\left(\frac{b_f}{R}+\varepsilon\right)K_f
+\frac{\|\Delta\|_{\rm HS}^2}{4\varepsilon R}.}
\tag{12}
\]

The positive matrix in the completed square obeys
\(f^{\mathsf T}\mathsf C f^\dagger\le\operatorname{Tr}\mathsf C\), so there is no additional excitation term from it.

The pointwise one-particle matrix for \(F_{A,\rm cross}\) has norm at most \(6a\). Its filled-band expectation is zero by (10); the spin projector is constant in color within each rectangle. Consequently one may take

\[
b_f\le6a,\qquad \|\Delta\|_{\rm HS}^2\le36ma^2.
\tag{13}
\]

Again the fast vacuum scalar vanishes separately, without assuming that the slow state is a block singlet or that its fermion density is Gaussian.

## Remaining multiplication term

The signed slow/fast quartic cross term satisfies

\[
|W_A|\le2a^2|x|^2
\le\frac{4a^2}{R^2}K_b+\frac{2ma^2}{R}.
\tag{14}
\]

For the first estimate, use cyclicity to write the trace pairing with \([Y_I,Y_J]\) as a pairing of \([Q(A)_{IJ},Y_I]\) with \(Y_J\), then \(\|Q(A)_{IJ}\|\le2\|A_I\|\|A_J\|\) and Cauchy–Schwarz in the spatial index. The second estimate is the oscillator position form inequality

\[
|x|^2\le\frac2{R^2}K_b+\frac mR.
\tag{15}
\]

The established [color Casimir estimate](free-fermion-insertion.md#word-gram-bound) is \(\sum_\mu B_\mu^2\le240N(N^2-1)I\), where \(F_Y=N^{-1/2}\sum_\mu x_\mu B_\mu\). Projection to the fast coordinates only decreases this positive sum. Completing oscillator annihilation squares yields

\[
\boxed{
\mathord\pm F_Y\le\varepsilon K_b
+\frac{120(N^2-1)}{\varepsilon R^2}.}
\tag{16}
\]

This estimate includes slow/fast and fast/fast fermion assignments. It does not use the operator norm of the full extensive Yukawa Hamiltonian.

For the cubic term, [the block-triangle completion](normal-fiber-interaction.md) proves

\[
V_3+V_4\ge-\varepsilon K_b
-\left(\frac{c_a}{\varepsilon}-1\right)V_4,
\qquad c_a=\left(1+\frac{2\sqrt2a}{R}\right)^2.
\tag{17}
\]

The identity is a consequence of zero oscillator divergence: the \((p,q)\) block of \(Q(Y)\) contains only products passing through a third block, and is independent of the entire \((p,q)\) rectangle. Internal block adjoints preserve that rectangle, so they do not destroy the cancellation.

On the tube

\[
\left\|\sum_IY_I^2\right\|_{\rm op}\le L^2,
\]

one has \(V_4\le L^2|x|^2\). Equation (17) and (15) therefore give the additional coefficient loss \(2(c_a/\varepsilon-1)L^2/R^2\) and scalar error \(m(c_a/\varepsilon-1)L^2/R\).

For exactly two blocks, \(Q(Y)\) is block diagonal, whereas \((\mathcal L_C+\mathcal L_A)Y\) is off block. Thus

\[
\boxed{V_3=0\quad\text{for two blocks}.}
\tag{18}
\]

In that case retain \(V_4\ge0\), omit (17), and impose no fast tube for this interaction estimate.

## Lower comparison

Let \(H_{\rm slow}\) retain the exact internal block Hamiltonian, the slow kinetic form, the full slow scalar regulator, and the positive scalar \(E_{\rm reg}\) in (7). Add the preceding multiplication and fast-kinetic estimates to the exact slice decomposition; its full nonnegative orbit form can be retained or discarded for this lower bound.

For every fixed \(0<\epsilon<1\), there are constants \(C_\epsilon,c_\epsilon>0\), independent of \(N\) and the block ranks, such that when \(a/R\le c_\epsilon\) and \(L/R\le c_\epsilon\),

\[
\boxed{
H\ge H_{\rm slow}+(1-\epsilon)K-D,
\qquad
\frac D{N^2}
\le C_\epsilon\left[
\frac{a^2+B^2+L^2}{R}+\frac1{R^2}\right].}
\tag{19}
\]

Here \(D\) is a nonnegative slow multiplication bound on the stated chart. To obtain (19), assign small fixed fractions of \(\epsilon\) to (9), (12), (16), and (17), then absorb their remaining \(a/R\), \(a^2/R^2\), and \(L^2/R^2\) coefficients into \(\epsilon K\). Equation (6) controls every scalar term by \(N^2\). The angular error is (7).

For two blocks, (19) holds with the \(L^2/R\) term and the fast-tube assumption omitted. This is an interaction estimate on the full fast fiber, subject to the slow separation and internal-amplitude conditions (2). A geometric chart or a chosen reset can still require its own fast-coordinate support restriction.

The slow Hamiltonian has not been replaced by a sum of singlet ground-state energies. In particular, the estimate retains any charged slow block representation that occurs in the actual physical state.

## Frozen vacuum upper compression

Let \(P_0(C)\) project onto the oscillator vacuum with precision \(\Omega\) and the filled background fast-fermion band, with identity on the slow variables. The exact vacuum identities are

\[
P_0V_{CA}P_0=P_0F_{A,\rm cross}P_0
=P_0W_AP_0=P_0V_3P_0=P_0F_YP_0=0.
\tag{20}
\]

The first two use the traceless rectangle identity (10). The third uses \(\langle[Y_I,Y_J]\rangle_0=0\), since the Gaussian spatial covariance is symmetric. The final two use the parity of the centered bosonic Gaussian.

The remaining internal quadratic term obeys

\[
0\le\langle V_{A2}\rangle_0
\le4a^2\langle|x|^2\rangle_0
\le\frac{2ma^2}{R}.
\tag{21}
\]

The general Wick formula in [full-vector vacuum interaction](full-vector-vacuum-interaction.md) also applies with each rectangle's positive spatial covariance matrix \(\Omega_{pq}^{-1}\), extended by zero in direction \(1\). Its rank is eight and its eigenvalues are at most \(1/R\). The resulting bound is

\[
0\le\langle V_4\rangle_0\le\frac{8N^2}{R^2}.
\tag{22}
\]

The companion [macroblock vacuum calculation](macroblock-vacuum-interaction.md) gives exact weighted pair and triangle formulas on the true full-vector normal fiber, including the internal quadratic vacuum term and the residual gauge representation. Its sharper constants are not needed for (22).

Consequently the frozen multiplication and fast-kinetic compression satisfies

\[
\boxed{
P_0(H-H_{\rm slow,kin}-T_{\rm orbit})P_0
\le P_0\left[H_{\rm slow,pot}
+C N^2\left(\frac{a^2}{R}+\frac1{R^2}\right)\right]P_0.}
\tag{23}
\]

The exact left side contains the favorable \(-D_{\rm ang}\), which was dropped only in taking this upper bound. The positive \(E_{\rm reg}\) remains in \(H_{\rm slow,pot}\). Equation (23) is not a compression formula for the moving slow kinetic or orbit operator; those terms were explicitly excluded and must be supplied by the geometric calculation.

## Collinear comparison without a tube

There is a stronger lower comparison for the same restricted spectral region if the reference uses the longitudinal centers only. This also matches the simple vacuum used in [abelian vacuum compression](abelian-vacuum-compression.md). Put

\[
\omega_{pq}=\sqrt{\lambda_{pq}^2+s},\qquad
K^\parallel=K_b^\parallel+K_f^\parallel,
\qquad
E_{\rm reg}^\parallel
=8\sum_{p<q}n_pn_q(\omega_{pq}-\lambda_{pq})\ge0.
\tag{23a}
\]

All eight complex bosons in each rectangle have frequency \(\omega_{pq}\), and the fast fermion excitation frequency is \(\lambda_{pq}\). The transverse center and internal fast-fermion terms are now treated together as a perturbation. Their filled \(\Gamma^1\)-band expectation is zero: longitudinal internal color traces vanish by (10), while every transverse spin trace vanishes by \(\operatorname{Tr}(\Gamma^1\Gamma^I)=0\), \(I>1\). Their one-particle norm is at most \(6a+B\). Thus (12) gives an error \(C_\epsilon m(a^2+B^2)/R\), with coefficient loss \(\varepsilon+(6a+B)/R\).

The decisive bosonic observation retains the complete transverse square. For \(I,J>1\), decompose the color space into block-diagonal and off-block parts. Since \(C\) is block scalar,

\[
\begin{aligned}
\bigl([X_I,X_J]/i\bigr)_{\rm diag}
&=Q(A)_{IJ}+Q(Y)_{IJ,\rm diag},\\
\bigl([X_I,X_J]/i\bigr)_{\rm off}
&=(\mathcal L_{A+C}Y)_{IJ}+Q(Y)_{IJ,\rm off}.
\end{aligned}
\]

Orthogonality of the two color parts therefore gives the exact identity

\[
\begin{aligned}
V_\perp={}&\frac N2\sum_{2\le I<J\le9}
\|Q(A)_{IJ}+Q(Y)_{IJ,\rm diag}\|^2\\
&+\frac N2\sum_{2\le I<J\le9}
\|(\mathcal L_{A+C}Y)_{IJ}+Q(Y)_{IJ,\rm off}\|^2.
\end{aligned}
\tag{23b}
\]

Discarding the second square and the positive \(Q(Y)_{\rm diag}\) square, while retaining the signed cross term, proves

\[
\boxed{
V_\perp\ge V_{\rm internal,\perp}+W_A
\ge V_{\rm internal,\perp}
-\frac{4a^2}{R^2}K_b^\parallel-\frac{2ma^2}{R}.}
\tag{23c}
\]

No pointwise smallness of \(Y\) enters (23b)–(23c). The transverse quadratic, cubic, and quartic terms were retained together before taking the lower bound; none was assigned a separate sign incorrectly.

The longitudinal internal correction is \(V_{CA}\) with \(C=C_1\), \(A=A_1\). It has zero vacuum scalar by (10), so (9) gives a cost \(C_\epsilon ma^2/R\); its purely internal quadratic fast term is nonnegative. The force estimate (16) controls all of \(F_Y\). These statements prove the following common-reference comparison. Let \(H_{\rm slow}^\parallel\) contain the original internal Hamiltonian and slow kinetic energy, the full slow scalar regulator, and \(E_{\rm reg}^\parallel\). For every fixed \(0<\epsilon<1\), if \((a+B)/R\) is sufficiently small depending only on \(\epsilon\), then

\[
\boxed{
H\ge H_{\rm slow}^\parallel+(1-\epsilon)K^\parallel-D_\parallel,
\qquad
\frac{D_\parallel}{N^2}
\le C_\epsilon\left[\frac{a^2+B^2}{R}+\frac1{R^2}\right].}
\tag{23d}
\]

This lower bound holds on the entire fast fiber for any block number. It applies with macroscopic block ranks and retains the full internal Hamiltonian. The exact nonnegative orbit form may be dropped for this lower bound; it has not been replaced by a frozen principal metric.

The same collinear vacuum gives the matching frozen upper compression. The longitudinal mixed quadratic term and all fast-coordinate Yukawa and cubic terms have zero expectation. The mean \(W_A\) also vanishes. The positive transverse quadratic form has expectation at most \(C m(a^2+B^2)/R\), since its coefficient norm is bounded by \(C(a+B)\) and the vacuum position covariance is at most \(1/(2NR)\). The quartic expectation is still at most \(8N^2/R^2\). Hence

\[
\boxed{
P_0^\parallel(H-H_{\rm slow,kin}-T_{\rm orbit})P_0^\parallel
\le P_0^\parallel\left[H_{\rm slow,pot}^\parallel
+C N^2\left(\frac{a^2+B^2}{R}+\frac1{R^2}\right)\right]P_0^\parallel.}
\tag{23e}
\]

Both sides use the same reference and preserve its positive regulator remainder. Thus the interaction contribution to the reset error decays whenever \(a,B=o(\sqrt R)\). The abelian moving-vacuum calculation supplies the omitted kinetic and orbit terms in its stated abelian scope; extension of that geometric calculation to charged nonabelian blocks is not claimed here.

An actual-longitudinal-gap variant removes the longitudinal internal amplitude from the lower bound. In each block diagonalize the actual \(D=X_1\), use \(\Omega_{uv}=\sqrt{(\lambda_u-\lambda_v)^2+s}\) for every cross-root boson and the actual positive gap \(|\lambda_u-\lambda_v|\) for the \(\Gamma^1\)-band fermions, and assume all cross gaps are at least \(R\). The longitudinal quadratic remainder then disappears. Set \(a_\perp^2=\sum_{I>1}\|A_I\|_{\rm op}^2\). Equations (23b)–(23c) still hold with \(a_\perp\). The transverse fast-fermion perturbation has zero vacuum scalar by its spin trace even when frequencies vary within a rectangle; its pure pair block is bounded by (12). Together with (16), this gives

\[
H\ge H_{\rm slow}^{\rm actual}+(1-\epsilon)K^{\rm actual}
-C_\epsilon N^2\left[\frac{a_\perp^2+B^2}{R}+\frac1{R^2}\right],
\tag{23f}
\]

provided \(a_\perp/R\) is sufficiently small. No bound on the longitudinal internal amplitude is used. The positive scalar \(8\sum_{u<v\ {\rm cross}}(\Omega_{uv}-|\lambda_u-\lambda_v|)\) is retained in \(H_{\rm slow}^{\rm actual}\). The [macroblock moving-vacuum calculation](macroblock-vacuum-compression.md) develops the matching upper compression, including the weighted internal longitudinal potential. Equation (23f) is the interaction input; physical charge compatibility remains necessary for a reset.

## Support and physical reset

A tube cutoff can be made compatible with the Gaussian reference. In the flat spectral coordinates, each matrix entry has Gaussian covariance at most \(1/(2NR)\). A fixed finite net of the complex unit sphere, followed by the scalar Gaussian tail bound, gives constants independent of rank such that

\[
\Pr_0\left(\left\|\sum_IY_I^2\right\|_{\rm op}^{1/2}\ge L/2\right)
\le C\exp(C_1N-c_1NRL^2).
\tag{24}
\]

For example, bound the left side by the union of the eight events \(\|Y_I\|_{\rm op}\ge L/(2\sqrt8)\); for a fixed unit vector the quadratic Gaussian form \(v^*Y_Iv\) has variance at most \(C/(NR)\), and a constant-mesh sphere net has cardinality \(e^{O(N)}\). Missing within-block entries only decrease this variance bound.

Choose an even, block-unitary-invariant cutoff equal to one on the half tube and zero outside the tube, with fast gradient bounded by \(C/L\). Multiplying the Gaussian by this cutoff adds at most

\[
\frac{C}{NL^2}
\frac{\Pr_0(\text{outer half tube})}{\Pr_0(\text{inner half tube})}
\tag{25}
\]

to its fast excitation energy. This follows directly from the oscillator ground-state form identity. When \(RL^2\) is large, the cutoff normalization is uniformly bounded away from zero, and its positive polynomial vacuum moments are bounded by a fixed multiple of the untruncated moments. The trace cancellations in (20) can be retained with a cutoff also invariant under complex conjugation: block-unitary invariance preserves the traceless-color cancellation, complex conjugation forces the mean commutator to vanish, and evenness preserves odd Gaussian moments. These observations address fast support and fast kinetic cost only; derivatives with respect to moving centers and the orbit form remain separate.

For macroscopic nonabelian blocks, the neutral fast vacuum is invariant under the residual block gauge group, so a vacuum product is physical only for neutral slow block data. Resetting a general charged slow marginal to this vacuum is not authorized by (19) or (23). The charge-compatible reset and its mandatory excitation floor must be retained. The [localized reset theorem](local-thermal-reset.md) applies once that physical channel and the complete moving kinetic comparison are established; no localized state is treated as Gibbs here.

Finally, a singleton chart with every longitudinal pair gap at least \(R\) forces a rank-growing center radius. It is therefore a useful algebraic prototype but cannot by itself provide nonvanishing rank-first infrared coverage. The estimates above explicitly allow a fixed number of macroscopic blocks, where that packing obstruction is absent. They establish a decaying interaction error on those charts; chart coverage, charged-sector reset cost, and complete kinetic compression remain necessary for the BFSS current argument.
