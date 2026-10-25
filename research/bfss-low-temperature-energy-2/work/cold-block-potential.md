# Cold block potential

The actual quartic potential on a complete separated-block chart dominates a scalar-center normal oscillator whose pair frequencies have only an additive width loss. Internal and normal matrices of operator norms \(K_B,K_Y\) incur a frequency loss \(C(K_B+K_Y)\), independently of the largest center gap or the ratio of different gaps. If the internal quartic potential is discarded with the other nonnegative remainder square, no scalar quartic debt is needed.

The estimate is pointwise and retains arbitrary noncommuting internal blocks. It also applies in the fixed scalar-center coordinates of the actual moving intrinsic normal graph. Its proof uses a fractional commutator product inequality, rather than a Gaussian-vacuum expectation or a fractional loss of every squared frequency.

The [entry](../ENTRY.md), [input authority](../input/README.md), and [question](../input/21-bfss-low-temperature-energy.md) were read in full. The Markdown style skill was applied. The exact block expansion is the one in [macroblock vacuum interaction](macroblock-vacuum-interaction.md), and the moving graph is the one in [moving core Coulomb chart](moving-core-coulomb-chart.md), specialized to the complete offblock color space with no buffer. The frozen normal comparison in [macroblock normal completion](macroblock-normal-completion.md) is compatible with, but not needed to prove, the new pointwise bound below. This deduction has not undergone independent review.

## Block and weighted energy

Partition \(N=\sum_p n_p\), and write

\[
C_I=\bigoplus_p c_{p,I}I_{n_p},
\qquad X_I=C_I+B_I+Y_I,
\qquad
r_{pq}=|c_p-c_q|\ge g>0.
\tag{1}
\]

The matrices \(B_I\) are block diagonal and \(Y_I\) are offblock. They are Hermitian, with

\[
\max_I\|B_I\|_{\rm op}\le K_B,
\qquad
\max_I\|Y_I\|_{\rm op}\le K_Y,
\qquad K_\Sigma=K_B+K_Y.
\tag{2}
\]

No commutativity of the \(B_I\) is assumed. Define the nonnegative Schur operator \(\Omega\) on complex matrices by multiplication by \(r_{pq}\) on the \(pq\) rectangle and by zero within a diagonal block. Its quadratic form is

\[
\mathcal E_C(A)=\|\Omega^{1/2}A\|_{\rm HS}^2
=\sum_{p\ne q}r_{pq}\|A_{pq}\|_{\rm HS}^2,
\qquad
\mathcal E_C(Y)=\sum_{I=1}^9\mathcal E_C(Y_I).
\tag{3}
\]

All sums over \(p\ne q\) retain both conjugate rectangles. Thus the norm is exactly the ordinary matrix Hilbert–Schmidt norm with its displayed weight. In particular \(\mathcal E_C(B_I)=0\).

## Fractional product estimate

For arbitrary matrices \(A,Z\), the following dimension-independent inequality holds:

\[
\boxed{
\mathcal E_C(AZ)^{1/2}
\le\|A\|_{\rm op}\mathcal E_C(Z)^{1/2}
+\|Z\|_{\rm op}\mathcal E_C(A)^{1/2}.
}
\tag{4}
\]

Here is a direct proof. Let \(\xi\) be a standard real Gaussian vector in \(\mathbb R^9\), and put
\(U_t(\xi)=\exp(i\sqrt{2t}\,\xi\cdot C)\). The scalar integral

\[
r=\frac1{2\sqrt\pi}\int_0^\infty
(1-e^{-tr^2})t^{-3/2}\,dt
\]

and the Gaussian characteristic function give

\[
\boxed{
\mathcal E_C(A)
=\frac1{4\sqrt\pi}\int_0^\infty t^{-3/2}
\mathbb E_\xi\|U_tAU_t^*-A\|_{\rm HS}^2\,dt.
}
\tag{5}
\]

This identity follows entry by entry and remains valid on the zero-gap blocks. The integral converges at both endpoints for finite matrices. With \(\delta_t(A)=U_tAU_t^*-A\), the exact product identity is

\[
\delta_t(AZ)=\delta_t(A)U_tZU_t^*+A\delta_t(Z).
\]

Apply the triangle inequality in the Hilbert space of Hilbert–Schmidt matrices integrated against the positive measure in (5), and use unitary invariance of the operator norm. This proves (4), with constant one. In particular,

\[
\mathcal E_C([A,Z])^{1/2}
\le2\bigl(\|A\|_{\rm op}\mathcal E_C(Z)^{1/2}
+\|Z\|_{\rm op}\mathcal E_C(A)^{1/2}\bigr).
\tag{6}
\]

There is also a useful dual estimate. Since the commuting Schur multiplier
\(\operatorname{ad}_{C_I}\Omega^{-1}\), set to zero on zero-gap blocks, has norm at most one on Hilbert–Schmidt matrices,

\[
\boxed{
|\langle[C_I,A],Z\rangle_{\rm HS}|
\le\mathcal E_C(A)^{1/2}\mathcal E_C(Z)^{1/2}.
}
\tag{7}
\]

The estimate is unchanged by a common factor of \(i\) in the compact-bracket convention. Equations (4) and (7) are the only fractional commutator facts needed below.

## Cubic term with one gap weight

For \(I<J\), set

\[
\begin{aligned}
L^C_{IJ}&=[C_I,Y_J]+[Y_I,C_J],\\
L^B_{IJ}&=[B_I,Y_J]+[Y_I,B_J],\\
P_{IJ}&=[B_I,B_J],
\qquad Q_{IJ}=[Y_I,Y_J].
\end{aligned}
\tag{8}
\]

Put \(e_I=\mathcal E_C(Y_I)\). Since every \(B_I\) commutes with all centers, (6) gives

\[
\mathcal E_C(L^B_{IJ}+Q_{IJ})^{1/2}
\le2K_\Sigma(\sqrt{e_I}+\sqrt{e_J}).
\tag{9}
\]

Using (7), then \((\sqrt{e_I}+\sqrt{e_J})^2\le2(e_I+e_J)\), proves

\[
\boxed{
\begin{aligned}
|\langle L^C_{IJ},L^B_{IJ}+Q_{IJ}\rangle_{\rm HS}|
&\le4K_\Sigma(e_I+e_J),\\
\left|\sum_{I<J}\langle L^C_{IJ},L^B_{IJ}+Q_{IJ}\rangle_{\rm HS}\right|
&\le32K_\Sigma\mathcal E_C(Y).
\end{aligned}
}
\tag{10}
\]

Each spatial index occurs in eight pairs, which explains the last constant. Only one power of the pair gap appears on the right. Replacing it by \(g^{-1}\|\Omega Y\|^2\) would lose the additive-frequency conclusion and is unnecessary.

## Pointwise quartic lower bound

The full commutator is \(L^C_{IJ}+P_{IJ}+L^B_{IJ}+Q_{IJ}\). Because \(P_{IJ}\) is block diagonal and \(L^C_{IJ}\) is offblock, their Hilbert–Schmidt pairing vanishes exactly. Expanding only the cross term with \(L^C\), while retaining the remaining complete square as nonnegative, gives

\[
\boxed{
V_N(C+B+Y)
\ge\frac N2\sum_{I<J}\|L^C_{IJ}\|_{\rm HS}^2
-32NK_\Sigma\mathcal E_C(Y).
}
\tag{11}
\]

This bound has no scalar quartic remainder. It discards the internal quartic potential together with the entire nonnegative remainder square, which is suitable when the bounded internal coordinates will be treated as ordinary free coordinates in a local heat majorant.

If retaining the internal potential \(V_N(B)\) is useful, there is also

\[
\boxed{
V_N(C+B+Y)
\ge V_N(B)+\frac N2\sum_{I<J}\|L^C_{IJ}\|_{\rm HS}^2
-32NK_\Sigma\mathcal E_C(Y)
-144N^2K_B^2K_Y^2.
}
\tag{12}
\]

Indeed, \(\langle P,L^B\rangle=0\), so

\[
\frac N2\|P+L^B+Q\|^2
\ge V_N(B)+N\operatorname{Re}\sum_{I<J}\langle P_{IJ},Q_{IJ}\rangle.
\]

For each of the 36 pairs,
\(\|P_{IJ}\|_{\rm HS}\le2\sqrt N K_B^2\) and
\(\|Q_{IJ}\|_{\rm HS}\le2\sqrt N K_Y^2\), yielding (12). This optional debt is independent of the center radius.

On the scalar-center normal plane \(G_C^*Y=0\), one has
\(\sum_{I<J}\|L^C_{IJ}\|^2=\|\Omega Y\|^2\).
If \(g\ge64K_\Sigma\), equation (11) therefore implies

\[
\boxed{
V_N(C+B+Y)
\ge\frac N2\sum_{I,p\ne q}
(r_{pq}-64K_\Sigma)^2\|(Y_I)_{pq}\|_{\rm HS}^2.
}
\tag{13}
\]

The scalar inequality used here is
\(r^2-64K_\Sigma r\ge(r-64K_\Sigma)^2\) for \(r\ge64K_\Sigma\). Equation (12) has the same oscillator lower bound with its retained \(V_N(B)\) and stated scalar debt.

## Actual moving normal graph

The same conclusion transfers to the moving intrinsic normal condition without bounding the operator norm of an orthogonal projection of \(Y\). Set \(b=C+B\) and assume \(G_b^*Y=0\). Let \(z=P_CY\) be its fixed scalar-center normal component. The graph decomposition is

\[
Y=z+U_C\sigma,
\qquad
U_C=G_C\Omega^{-1},
\qquad
\sigma=\Omega^{-1}G_C^*Y=-\Omega^{-1}G_B^*Y.
\tag{14}
\]

Every map preserves the complete block-pair decomposition. On pair \(pq\),
\(\|G_B\|\le6K_B\), so orthogonality of \(z\) and \(U_C\sigma\) gives

\[
\|\sigma_{pq}\|\le\frac{6K_B}{r_{pq}}\|Y_{pq}\|,
\qquad
\|Y_{pq}\|^2\le
\frac{\|z_{pq}\|^2}{1-(6K_B/r_{pq})^2}.
\tag{15}
\]

Here each pair norm includes its full spatial tuple and real color multiplicity. If \(6K_B<g\), define

\[
\kappa_B=\frac1{1-(6K_B/g)^2},
\qquad b_* =64K_\Sigma\kappa_B.
\tag{16}
\]

Equation (15) implies \(\mathcal E_C(Y)\le\kappa_B\mathcal E_C(z)\). Also \(L^C(U_C\sigma)=0\), since the center tuple commutes, and hence
\(\sum_{I<J}\|L^C_{IJ}(Y)\|^2=\|\Omega z\|^2\) exactly. Substitution into (11) proves

\[
\boxed{
V_N(C+B+Y)
\ge\frac N2\sum_{I,p\ne q}
(r_{pq}^2-b_*r_{pq})\|(z_I)_{pq}\|_{\rm HS}^2.
}
\tag{17}
\]

If \(g\ge b_*\), this yields the oscillator comparison

\[
\boxed{
V_N(C+B+Y)
\ge\frac N2\sum_{I,p\ne q}
(r_{pq}-b_*)^2\|(z_I)_{pq}\|_{\rm HS}^2.
}
\tag{18}
\]

The lower bound retaining \(V_N(B)\) follows from (12) with exactly the same frequency shift and scalar debt \(144N^2K_B^2K_Y^2\). A convenient sufficient regime is \(g\ge256K_\Sigma\), which gives \(b_*<g/3\); no optimization of constants is intended.

The operator-width hypotheses throughout remain those of the actual matrices \(B,Y\). The proof never asserts that the fixed projection \(P_CY\) has a rank-independent operator norm. No maximum gap occurs in (11)–(18). The change in each reference normal frequency is bounded by \(b_*\), so summing this potential-induced frequency debt costs only the number of normal modes times \(b_*\), independently of the center radius. Any additional kinetic-metric loss has its own weighted gap sum and is not included here.

These are pointwise multiplication inequalities, valid on arbitrary correlated states and compatible Dirichlet chart cores. The moving kinetic metric, orbit density, chart localization, and complete heat estimate are separate steps. No Gaussian vacuum compression or separate slow/fast neutrality is used in this potential comparison.
