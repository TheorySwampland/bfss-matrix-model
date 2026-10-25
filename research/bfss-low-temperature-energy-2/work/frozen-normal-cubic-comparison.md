# Frozen normal cubic comparison

The cubic normal interaction admits a frequency-weighted bound that does not use the largest center gap. On a tube of bounded normal matrix operator norm, it lowers every frozen bosonic frequency by at most a constant times that tube width. The resulting zero-point loss is proportional to the rank defect and the width, rather than to the rank defect times a large center gap. The positive normal quartic term is retained throughout the estimate.

This gives an ordinary Dirichlet heat bound for the full polynomial Hamiltonian on a fixed scalar-center normal plane. It does not transfer that operator to the actual moving angular chart. For a magnetic single-supercharge comparison, an explicit angular detuning condition is needed. The [entry](../ENTRY.md) was read in full, and the Markdown style skill was applied. The rank-sensitive Yukawa estimate is taken from [cross-block nonlinear rank budget](cross-block-nonlinear-rank-budget.md). The deduction has not undergone independent review.

## Fractional commutator product rule

Let \(C=C^*\) be any finite Hermitian matrix. On the complex Hilbert space of matrices with the Hilbert–Schmidt inner product, \(D_C=\operatorname{ad}_C\) is self-adjoint. Define

\[
\mathcal E_C(A)=\langle A,|D_C|A\rangle_{\mathrm{HS}}.
\tag{1}
\]

The automorphisms \(\alpha_t(A)=e^{itC}Ae^{-itC}\) give the exact representation

\[
\mathcal E_C(A)
=\frac1{2\pi}\int_{\mathbb R}
\frac{\|\alpha_t(A)-A\|_{\mathrm{HS}}^2}{t^2}\,dt.
\tag{2}
\]

Indeed, in a diagonal basis for \(C\), the integral for each matrix entry is \(2\pi|c_a-c_b||A_{ab}|^2\). All terms are nonnegative, so the finite sum can be interchanged with the integral.

The identity

\[
\alpha_t(AB)-AB
=\alpha_t(A)[\alpha_t(B)-B]+[\alpha_t(A)-A]B
\]

and the triangle inequality in the weighted \(L^2(dt/t^2;\mathrm{HS})\) space imply

\[
\boxed{
\mathcal E_C(AB)^{1/2}
\le\|A\|_{\mathrm{op}}\mathcal E_C(B)^{1/2}
+\|B\|_{\mathrm{op}}\mathcal E_C(A)^{1/2}.
}
\tag{3}
\]

This has no dimension factor. In particular, if \(\|A\|_{\mathrm{op}},\|B\|_{\mathrm{op}}\le K\), then

\[
\mathcal E_C([A,B])^{1/2}
\le2K[\mathcal E_C(A)^{1/2}+\mathcal E_C(B)^{1/2}].
\tag{4}
\]

Factor \(D_C=\operatorname{sgn}(D_C)|D_C|\). Cauchy–Schwarz therefore gives

\[
|\langle[C,A],B\rangle_{\mathrm{HS}}|
\le\mathcal E_C(A)^{1/2}\mathcal E_C(B)^{1/2}.
\tag{5}
\]

Equations (3)–(5) concern scalar matrix coefficients only; no gauge or fermion projection is involved.

## Frequency-weighted cubic potential

Let \(c_I=\sum_p c_{p,I}P_p\), \(1\le I\le9\), be scalar block centers with block ranks \(n_p\) summing to \(n\le N\). The kinetic and potential coefficients retain the ambient rank \(N\). Put

\[
\lambda_{pq}=c_p-c_q\in\mathbb R^9,
\quad r_{pq}=|\lambda_{pq}|,
\quad \Delta=n^2-\sum_pn_p^2.
\tag{6}
\]

Take Hermitian off-block normal matrices \(Y_I\), subject to

\[
P_pY_IP_p=0,
\qquad \sum_I\lambda_{pq,I}(Y_I)_{pq}=0,
\qquad \max_I\|Y_I\|_{\mathrm{op}}\le K.
\tag{7}
\]

The second condition specifies the perpendicular linear normal plane at these fixed centers. Use the original potential

\[
V_N(X)=\frac N2\sum_{I<J}\|[X_I,X_J]\|_{\mathrm{HS}}^2.
\]

Since the centers commute, write

\[
D_{IJ}=[c_I,Y_J]-[c_J,Y_I],
\qquad R_{IJ}=[Y_I,Y_J].
\]

Then

\[
V_N(c+Y)=V_2(c;Y)+V_3(c;Y)+V_N(Y),
\quad
V_3=N\operatorname{Re}\sum_{I<J}\langle D_{IJ},R_{IJ}\rangle_{\mathrm{HS}}.
\tag{8}
\]

For one summand, (4)–(5) give

\[
\begin{aligned}
|\langle[c_I,Y_J],[Y_I,Y_J]\rangle|
&\le2K\mathcal E_{c_I}(Y_J)^{1/2}
[\mathcal E_{c_I}(Y_I)^{1/2}+\mathcal E_{c_I}(Y_J)^{1/2}]\\
&\le K\mathcal E_{c_I}(Y_I)+3K\mathcal E_{c_I}(Y_J).
\end{aligned}
\tag{9}
\]

Summing the two terms in \(D_{IJ}\), each diagonal energy \(\mathcal E_{c_I}(Y_I)\) appears eight times and each off-diagonal spatial energy appears once with coefficient three. Hence

\[
|V_3|
\le8NK\sum_{I,J}\mathcal E_{c_I}(Y_J).
\tag{10}
\]

In the block basis, \(\mathcal E_{c_I}(Y_J)=\sum_{p\ne q}|\lambda_{pq,I}|\|(Y_J)_{pq}\|_{\mathrm{HS}}^2\). The elementary bound \(\sum_I|\lambda_{pq,I}|\le3r_{pq}\) proves

\[
\boxed{
|V_3(c;Y)|
\le24NK\sum_{p\ne q,J}r_{pq}\|(Y_J)_{pq}\|_{\mathrm{HS}}^2.
}
\tag{11}
\]

The ordered pair sum in this formula is intentional; it agrees with the full real Hilbert–Schmidt norm. On the normal plane (7), the elementary exterior-product identity gives

\[
V_2(c;Y)=\frac N2\sum_{p\ne q,J}r_{pq}^2\|(Y_J)_{pq}\|_{\mathrm{HS}}^2.
\tag{12}
\]

Dropping only the nonnegative \(V_N(Y)\) now yields

\[
\boxed{
V_N(c+Y)
\ge\frac N2\sum_{p\ne q,J}
(r_{pq}^2-48Kr_{pq})\|(Y_J)_{pq}\|_{\mathrm{HS}}^2.
}
\tag{13}
\]

Unlike a relative estimate using the smallest gap in every coefficient, (13) treats arbitrarily different pair gaps with their own weights. It does not divide by a center gap during the cubic estimate.

## Frozen polynomial heat bound

Let \(\mathcal Y_c\) be the real linear normal space in (7), with its induced Euclidean metric, and let

\[
\Omega_K=\{Y\in\mathcal Y_c:\max_I\|Y_I\|_{\mathrm{op}}<K\}.
\]

Each pair has \(d_{pq}=16n_pn_q\) real bosonic normal coordinates and the same number of complex fast fermion occupation modes. At the fixed scalar centers, the ordinary balanced oscillator

\[
H_{\mathrm{osc}}(c)=T_{\mathrm{normal}}+V_2(c;Y)+F(c)
\]

has zero ground energy and pair excitation frequency \(r_{pq}\). Here \(T_{\mathrm{normal}}=-\Delta_{\mathcal Y_c}/(2N)\), and \(F(c)\) acts on the fast fermions. Any slow fermion factor on which it vanishes is left explicit below.

Consider the actual frozen polynomial expression

\[
H_{\mathrm{poly}}(c)
=T_{\mathrm{normal}}+V_N(c+Y)+F(c)+F(Y).
\tag{14}
\]

It contains all quartic and Yukawa powers in the normal variables. Its fermion space is the inherited rank-\(n\) block fermion space, including the fermions internal to its children; fermions connecting this block to colors outside it are not part of this frozen model. It is a defined normal-plane operator; it is not asserted to equal the full angular restriction after a moving coordinate change. The rank estimate gives, at ambient coefficient conventions,

\[
\|F(Y)\|\le144\Delta K.
\tag{15}
\]

The coefficient in (15) is independent of the ambient \(N\), since the inherited Yukawa term acts on the rank-\(n\) adjoint space and has no prefactor \(N\). It applies even if \(F(Y)\) mixes slow and fast fermions of that block in an explicitly retained finite slow factor. If instead all ambient fermions connecting to external colors are included, the same argument gives only \(144(N/n)\Delta K\); that is a different comparison and is not silently included in (18).

Assume

\[
g:=\min_{p<q}r_{pq}\ge96K>0,
\qquad r'_{pq}:=\sqrt{r_{pq}^2-48Kr_{pq}}.
\tag{16}
\]

Then \(r'_{pq}\ge r_{pq}-48K\ge r_{pq}/2\). Equations (13) and (15) give a form lower bound on the Dirichlet realization of (14) by the oscillator with bosonic frequencies \(r'_{pq}\), the original fermionic frequencies \(r_{pq}\), and the scalar subtraction \(144\Delta K\). The zero-point decrease is bounded by

\[
\frac12\sum_{p<q}d_{pq}(r_{pq}-r'_{pq})
\le24K\sum_{p<q}d_{pq}=192\Delta K.
\tag{17}
\]

Dirichlet restriction only raises the comparison oscillator's eigenvalues. Min-max, followed by its ordinary full oscillator trace, therefore proves

\[
\boxed{
\operatorname{Tr}e^{-\beta H_{\mathrm{poly}}^D(c)}
\le D_{\mathrm{slow}}\,
e^{336\beta\Delta K}
\prod_{p<q}
\coth(\beta r'_{pq}/2)^{16n_pn_q}.
}
\tag{18}
\]

Here \(D_{\mathrm{slow}}\) is the dimension of any untouched finite slow fermion factor; it equals one if only fast fermions are included. The trace may also be restricted to any invariant joint gauge subspace, since its eigenvalue counting is no larger than that of the full comparison space. This observation does not replace a coupled slow Hilbert space by a separately singlet block trace.

At fixed \(K\) and \(\beta g\ge b_0>0\), the fast factor in (18) is \(\exp(C_{\beta,b_0,K}\Delta)\). There is no inverse-temperature loss and no term proportional to \(\Delta g\).

## Magnetic variant

At scalar centers, the frozen single-supercharge square can contain the central generator \(G(z_c)\), with \(z_c=\sum_Iu_Ic_I\) for a unit spatial vector \(u\). Put \(a_{pq}=u\cdot\lambda_{pq}\). The orbital part gives opposite magnetic shifts \(\pm a_{pq}\) on the two circular oscillator occupations; the balanced fermion part gives the same shifts on the corresponding fermion excitations. Suppose

\[
\delta:=\min_{p<q}(r_{pq}-|a_{pq}|)\ge96K.
\tag{19}
\]

The same form bound can retain the whole fixed generator. The modified bosonic frequencies are now \(r'_{pq}\pm a_{pq}\), while the fermionic excitation frequencies remain \(r_{pq}\pm a_{pq}\). All are positive by (19), and the original balanced ground has zero central charge. Thus the zero-point estimate (17) is unchanged. The analogue of (18) is

\[
\boxed{
\operatorname{Tr}e^{-\beta(H_{\mathrm{poly}}+G(z_c))^D}
\le D_{\mathrm{slow}}\,e^{336\beta\Delta K}
\prod_{p<q}\prod_{\pm}
\coth\!\left(\frac{\beta(r'_{pq}\pm a_{pq})}{2}\right)^{8n_pn_q}.
}
\tag{20}
\]

This variant keeps every fast charge sector. Its detuning premise is substantive: a choice of spinor that controls only an integrated logarithmic determinant does not automatically provide (19). If \(\beta\delta\) stays bounded below and \(K\) stays bounded, the fast factor again has an extensive rank-defect exponent.

## Remaining transfer

The frequency-weighted cubic estimate is a pointwise algebraic inequality for actual matrix entries, and its constants are independent of rank and the ratio of largest to smallest pair gaps. The frozen heat estimate is an ordinary operator comparison, retaining the full nonlinear potential and Yukawa multiplication on a fixed normal plane.

For the requested angular trace, one must still control the moving normal metric, slow derivatives, induced connections, spherical radius condition, and shared Gauss constraint. The present tube has a bounded operator-norm width; the existing commuting-distance compression does not supply such a cover uniformly. The [frozen oscillator tail](fast-oscillator-matrix-tail.md) gives natural-width concentration only for its quadratic reference. Its transfer to the interacting trace is not a consequence of (18): summing a scalar bound proportional to \(\Delta K\) against a matrix-operator-norm tail can still overcharge rare rank-one outliers. No global angular heat theorem or regulator-removal conclusion follows from this note alone.
