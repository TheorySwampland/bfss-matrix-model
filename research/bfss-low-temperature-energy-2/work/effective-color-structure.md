# Effective color structure

The effective fermion operator \(C=\sum_{I,a}B_{Ia}^2\) has an exact Casimir decomposition with a nonnegative color-complement remainder. For rank two the complement is absent, recovering the known formula in the gauge and \(\operatorname{Spin}(9)\) Casimirs. For every rank \(n\ge3\), an explicit degree-six Clifford coefficient proves that \(C\) mixes the orthogonal dual-pair sectors and cannot be a function of those two Casimirs alone. The remainder loses its definite sign after the natural flavor centering.

There is also a small-charge result: an actual adjoint eigenspace has \(C=16nd+10n\), where \(d=n^2-1\), and the complete adjoint sector has spectral diameter at least \(16n(2d-1)\). Its centered flavor residual takes both signs, including on states of zero Cartan weight. These are statewise and spectral statements; they do not prove or refute the desired comparison of full charged and singlet traces.

The [entry](../ENTRY.md) was reread in full. The [free fermion Casimir identity](free-fermion-casimir.md), [effective charge bound](effective-charge-edge.md), and [large-mass effective operator](large-mass-effective-fermion.md) fix the preceding results and the scope of \(C\). The calculation below is finite dimensional and exact; its new structural conclusions await independent review.

## Normalization

Use

\[
\{\psi_{\alpha b},\psi_{\beta c}\}=\delta_{\alpha\beta}\delta_{bc},
\qquad
\sum_{b,c}f_{abc}f_{ebc}=2n\delta_{ae},
\qquad
B_{Ia}=\frac i2 f_{abc}(\Gamma^I)_{\alpha\beta}
\psi_{\alpha b}\psi_{\beta c}.
\tag{1}
\]

The real symmetric matrices \(\Gamma^I\), \(I=1,\ldots,9\), obey the Euclidean Clifford relations. For a real skew color matrix \(u\), identify it with its entries \(u_{bc}\), \(b<c\), and put

\[
b_I(u)=i\sum_{b<c}u_{bc}\psi_b^{\mathsf T}\Gamma^I\psi_c,
\qquad
q(u)=i\sum_{b<c}u_{bc}\psi_b^{\mathsf T}\psi_c,
\qquad
\|u\|^2=\sum_{b<c}u_{bc}^2.
\tag{2}
\]

Thus \(B_{Ia}=b_I(f_a)\), \(G_a=q(f_a)\), and \(f_a/\sqrt n\) is an orthonormal basis of the embedded \(\operatorname{ad}\mathfrak{su}(n)\subset\mathfrak{so}(d)\). Write

\[
Q^2=\sum_{b<c}q_{bc}^2,\qquad
C_{\mathrm{full}}=\sum_{I,b<c}
\bigl(i\psi_b^{\mathsf T}\Gamma^I\psi_c\bigr)^2,
\qquad q_{bc}=i\psi_b^{\mathsf T}\psi_c.
\tag{3}
\]

Here \(Q^2\) is the full color \(\mathfrak{so}(d)\) Casimir, while \(G^2=\sum_aG_a^2\) is the physical gauge Casimir. Let \(C_{16}\) be the flavor \(\mathfrak{so}(16)\) Casimir with generators \(L^{\alpha\beta}=\sum_b i\psi_{\alpha b}\psi_{\beta b}\), \(\alpha<\beta\). Let \(K^2\) be the spatial \(\operatorname{Spin}(9)\) Casimir with generators

\[
K^{IJ}=\sum_b k_b^{IJ},
\qquad
k_b^{IJ}=\frac i4\psi_b^{\mathsf T}\Gamma^{IJ}\psi_b,
\qquad I<J.
\tag{4}
\]

These conventions give a single-color flavor Casimir \(30\) and spatial Casimir \(18\), and the physical adjoint gauge Casimir is \(2n\).

## Full-color identity

For \(b<c\), direct CAR expansion gives

\[
q_{bc}^2=4-2L_b\cdot L_c.
\tag{5}
\]

The skew flavor matrices split into the Clifford two-form and three-form subspaces. On these subspaces the conjugation map is

\[
\sum_I\Gamma^I M\Gamma^I=5P_2M-3P_3M,
\qquad
k_b\cdot k_c=2\langle L_b,P_2L_c\rangle.
\tag{6}
\]

Expanding the square for one color pair therefore gives

\[
\begin{aligned}
\sum_I(i\psi_b^{\mathsf T}\Gamma^I\psi_c)^2
&=36+6L_b\cdot L_c-8k_b\cdot k_c\\
&=48-3q_{bc}^2-8k_b\cdot k_c.
\end{aligned}
\tag{7}
\]

The scalar \(36\) is \(9\,\operatorname{tr}1_{16}/4\); the quartic coefficient in the first line is \(-2\langle L_b,(5P_2-3P_3)L_c\rangle\). Summing (7) and using \(k_b^2=18\) proves

\[
\boxed{C_{\mathrm{full}}=24d(d+2)-3Q^2-4K^2.}
\tag{8}
\]

The same computation displays the orthogonal dual-pair identity without invoking a decomposition theorem:

\[
C_{16}+Q^2=2d(d+14),
\qquad
C_{\mathrm{full}}=18d(d-2)+3C_{16}-4K^2.
\tag{9}
\]

Indeed \(C_{16}=30d+2\sum_{b<c}L_b\cdot L_c\), so its quartic terms cancel those of (5).

Choose an orthonormal basis \(\{u_\nu\}\) of the color complement \((\operatorname{ad}\mathfrak{su}(n))^\perp\) in \(\mathfrak{so}(d)\), and define

\[
R_V=\sum_{I,\nu}b_I(u_\nu)^2
=C_{\mathrm{full}}-\frac Cn\ge0,
\qquad
R_0=\sum_\nu q(u_\nu)^2
=Q^2-\frac{G^2}{n}\ge0.
\tag{10}
\]

The physical identity is consequently

\[
\boxed{
C=24nd(d+2)-3G^2-4nK^2-n(R_V+3R_0).
}
\tag{11}
\]

For \(n=2\), \(d=3\), the color embedding fills \(\mathfrak{so}(3)\), and the remainder vanishes. Equation (11) then becomes \(C=720-3G^2-8K^2\), exactly the earlier rank-two formula. For \(n\ge3\), simply dropping the remainder gives an upper bound with scalar \(24nd(d+2)=O(n^5)\), substantially larger than the existing \(O(n^3)\) bound. Its positive sign alone does not compare a low-charge spectrum with the singlet spectrum.

### Color twirl

There is an exact compression that retains the spatial Casimir. Haar averaging over the full color \(SO(d)\) rotates the rank-\(d\) adjoint-color projector inside its irreducible \(\mathfrak{so}(d)\) representation of dimension \(d(d-1)/2\). Hence

\[
\mathcal T_{\mathrm{col}}(C)=\frac{2n}{d-1}C_{\mathrm{full}}.
\tag{12}
\]

Let \(P_{\mathrm{col}}\) project onto the full \(SO(d)\)-invariant fermions, a subspace of the physical gauge singlets. Equations (8) and (12) give

\[
P_{\mathrm{col}}CP_{\mathrm{col}}
=\left[\frac{48nd(d+2)}{d-1}
-\frac{8n}{d-1}K^2\right]P_{\mathrm{col}}.
\tag{13}
\]

This is a compression, not an invariant-subspace assertion for \(C\). Scalar Jensen applied to eigenvectors of the compressed operator yields the valid finite-coupling lower bound

\[
\mathcal Z_0(a)\ge
\operatorname{Tr}_{P_{\mathrm{col}}\mathcal F}
\exp\left\{a\left[
\frac{48nd(d+2)}{d-1}-\frac{8n}{d-1}K^2
\right]\right\},
\qquad a\ge0.
\tag{14}
\]

The full color twirl does not preserve a general physical gauge isotypic sector, so (12) is not a charged-sector comparison.

## Flavor centering

The established flavor covariance result is equivalently the operator twirl

\[
\mathcal T_{16}(C)=\frac{192}{5}nd-\frac35G^2.
\tag{15}
\]

This follows from the shared [flavor covariance proof](free-fermion-casimir.md#flavor-covariance), applied to every flavor-invariant density. The \(\operatorname{Spin}(9)\) embedding has index two and dimension \(36\) inside the \(120\)-dimensional flavor algebra, so \(\mathcal T_{16}(K^2)=\frac35 C_{16}\). Equations (8), (10), and (15) imply

\[
\mathcal T_{16}(R_V)
=\frac{96}{5}d(d-3)-\frac35R_0.
\tag{16}
\]

Thus the centered complement

\[
D=R_V+\frac35R_0-\frac{96}{5}d(d-3)
\tag{17}
\]

has zero flavor twirl, and

\[
C=\frac{192}{5}nd-\frac35G^2
-4n\left(K^2-\frac35C_{16}\right)-nD.
\tag{18}
\]

The centering does not retain a definite sign. The flavor complex structures \(J_2=\Gamma^1\Gamma^2\) and \(J_3=\Gamma^1\Gamma^2\Gamma^3\) define Fock vacua invariant under the whole color \(SO(d)\). Their known Gaussian expectations are \(16nd\) and \(48nd\), respectively. Using (12) gives

\[
\begin{array}{c|cc}
&J_2&J_3\\ \hline
\langle R_V\rangle&8d(d-3)&24d(d-3)\\
\langle R_0\rangle&0&0\\
\langle D\rangle&-\frac{56}{5}d(d-3)&\frac{24}{5}d(d-3)
\end{array}
\tag{19}
\]

For every \(n\ge3\), \(D\) therefore takes both signs already on physical singlets. In particular, removing the large scalar in (11) by flavor averaging does not turn its remaining correction into a positive charge cost.

## Adjoint sector

Let \(J\) be a flavor complex structure and let \(\mathsf N_J\) count the \(D_{\mathrm c}=8d\) complex fermion modes in that polarization. The one-particle space is eight copies of the physical adjoint representation. Write \(v_J=\langle0_J,C0_J\rangle\). The normalized Gaussian density proportional to \(q^{\mathsf N_J}\) has two-point covariance equal to \((1-q)/(1+q)\) times the vacuum covariance. Wick expansion of the quadratic-bilinear square gives the exact generating identity

\[
\frac{\operatorname{Tr}(q^{\mathsf N_J}C)}{(1+q)^{8d}}
=36nd+\left(\frac{1-q}{1+q}\right)^2(v_J-36nd).
\tag{20}
\]

There is no term linear in that covariance: the bilinear mean vanishes because the color matrices are traceless, and the Clifford expansion of each square has only degree zero and four. Comparing the coefficient of \(q\) on both sides gives the normalized one-particle trace

\[
\frac1{8d}\operatorname{Tr}_{\mathsf N_J=1}C
=\left(1-\frac1{2d}\right)v_J+18n.
\tag{21}
\]

For the two polarizations above,

\[
r_2=16nd+10n,
\qquad
r_3=48nd-6n.
\tag{22}
\]

The first is an exact eigenvalue, not only an average. Choose the orientation of the \(J_2\) annihilators so that

\[
K^{12}=\frac12\mathsf N_{J_2}-2d.
\tag{23}
\]

Spatial invariance of \(C\) implies \([C,\mathsf N_{J_2}]=0\). Its vacuum is one dimensional and hence is an exact singlet eigenvector with \(C=16nd\). On the one-particle space, the stabilizer \(\operatorname{Spin}(7)\) acting on directions \(3,\ldots,9\) acts through its irreducible complex eight-dimensional spinor, and the gauge group acts through its irreducible adjoint. Schur's lemma and (21) therefore prove

\[
\boxed{
C\big|_{\mathsf N_{J_2}=1}=(16nd+10n)1.
}
\tag{24}
\]

In particular, the \(8(n-1)\)-dimensional subspace with the color wavefunction in a Cartan subalgebra consists of exact zero-Cartan-weight adjoint eigenvectors. Cartan neutrality does not turn them into gauge singlets.

For \(J_3\), (22) is used only as an expectation in an adjoint-supported density. The full adjoint flavor-twirled value, from (15) and \(c_{\mathrm{ad}}=2n\), is

\[
\mu_{\mathrm{ad}}=\frac{192}{5}nd-\frac65n.
\tag{25}
\]

The two witnesses lie strictly on opposite sides:

\[
\mu_{\mathrm{ad}}-r_2=\frac{56}{5}n(2d-1),
\qquad
r_3-\mu_{\mathrm{ad}}=\frac{24}{5}n(2d-1).
\tag{26}
\]

Since \(C\) is gauge invariant, its one-particle compression is the identity on the adjoint color factor. Averaging only over its Cartan zero-weight vectors gives the same value \(r_3\). Thus the sign-indefiniteness of \(C-\mu_{\mathrm{ad}}\) is visible even in the zero-weight part of the adjoint sector. The Rayleigh principle also gives the rank-uniform spectral lower bound

\[
\boxed{
\lambda_{\max}(C|_{\mathrm{ad}})
-\lambda_{\min}(C|_{\mathrm{ad}})
\ge r_3-r_2=16n(2d-1).
}
\tag{27}
\]

The width is \(O(n^3)\), while the singlet-to-adjoint flavor-mean penalty in (15) is only \(6n/5\). Neither this width nor the eigenvalue (24) compares the complete charged and singlet partition functions. In particular, the positive difference \(r_2-16nd=10n\) concerns one vacuum channel, not the largest singlet eigenvalue.

## Noncommuting color certificate

For every \(n\ge3\), \(C\) fails to commute with the full color Casimir:

\[
\boxed{[C,Q^2]\ne0.}
\tag{28}
\]

The following exact coefficient proves this without diagonalizing the Fock space. Define

\[
H_{bc}=\sum_a f_{abc}^2,\qquad
U_{rs}=\sum_I\left[(\Gamma^I_{rs})^2
-\Gamma^I_{rr}\Gamma^I_{ss}\right],
\qquad
R_{rs;bc}=\psi_{rb}\psi_{rc}\psi_{sb}\psi_{sc},
\tag{29}
\]

where \(r<s\), \(b<c\), and monomials are ordered first by flavor and then by color. Their respective coefficients in \(C\) and \(Q^2\) are

\[
[C]_{R_{rs;bc}}=2H_{bc}U_{rs},
\qquad
[Q^2]_{R_{rs;bc}}=-2.
\tag{30}
\]

These follow by expanding the two color-pair bilinears in (1) and (3). The full color Casimir has only a scalar and these rectangle monomials.

Choose \(\Gamma^1=\operatorname{diag}(1_8,-1_8)\), flavors \(1,2\) in the positive block, and flavor \(9\) in the negative block. The other eight gamma matrices are off diagonal. Their eight upper-right blocks take a fixed unit vector to an orthonormal basis, by the Clifford relations. Hence, independently of the gamma representation,

\[
U_{12}=-1,\qquad U_{19}=U_{29}=2.
\tag{31}
\]

Embed the standard \(SU(3)\) basis \(t_a=\lambda_a/\sqrt2\), \(\operatorname{tr}(t_at_b)=\delta_{ab}\), in \(SU(n)\). For colors \(1,2,8\), the diagonal \(t_8\) commutes with \(t_1,t_2\), whereas \([t_1,t_2]=i\sqrt2\,t_3\). Therefore

\[
H_{12}=2,\qquad H_{18}=H_{28}=0.
\tag{32}
\]

Consider the degree-six monomial

\[
M=\psi_{1,2}\psi_{1,8}\psi_{2,1}
\psi_{2,2}\psi_{9,1}\psi_{9,8}.
\tag{33}
\]

Only rectangles in \(Q^2\) containing three of these six indices can contribute. There are precisely six candidate pairs. In the table, the product sign is the sign of the product of the two ordered rectangle monomials after contracting their single common Majorana; the contraction itself is \(1/2\).

| Rectangle from \(C\) | Rectangle from \(Q^2\) | Coefficient in \(C\) | Product sign | Contribution to \([C,Q^2]_M\) |
| --- | --- | ---: | ---: | ---: |
| \(R_{19;18}\) | \(R_{12;12}\) | \(0\) | \(+\) | \(0\) |
| \(R_{29;18}\) | \(R_{12;28}\) | \(0\) | \(-\) | \(0\) |
| \(R_{12;12}\) | \(R_{19;18}\) | \(-4\) | \(-\) | \(-8\) |
| \(R_{29;12}\) | \(R_{19;28}\) | \(8\) | \(+\) | \(-16\) |
| \(R_{19;28}\) | \(R_{29;12}\) | \(0\) | \(-\) | \(0\) |
| \(R_{12;28}\) | \(R_{29;18}\) | \(0\) | \(+\) | \(0\) |

One-overlap degree-four monomials anticommute. The factor of two in their commutator cancels the contraction \(1/2\), so a row contributes \(-2\) times its \(C\) coefficient times its product sign. Thus

\[
\boxed{[C,Q^2]_M=-8-16=-24.}
\tag{34}
\]

No outside color index can enter the six candidate pairs, and the embedded \(\mathfrak{su}(3)\) is closed. The same coefficient therefore holds for every \(n\ge3\). The exact-arithmetic script [effective-color-structure.py](effective-color-structure.py) independently constructs the complete quartic part of \(C\) at \(n=3\) and extracts this coefficient. It uses \(\eta=\sqrt2\psi\), in which the coefficient is \(-3\), and converts back to (34). Run it from the repository root with:

    uv run python research/bfss-low-temperature-energy-2/work/effective-color-structure.py

Both \(G^2\) and \(K^2\), and indeed every gauge and spatial generator, commute with \(Q^2\). Equation (34) therefore rules out any representation of \(C\) as an operator generated solely by those symmetry generators. By (9), it also proves \([C,C_{16}]\ne0\). The nontrivial multiplicity operator in (11) cannot be eliminated by the orthogonal dual-pair Casimir identity. The coefficient does not identify which physical gauge sector carries this mixing; the adjoint result above is a separate argument.

## Remaining comparison

Equations (11), (18), and (27) locate the unresolved term precisely. A useful low-charge comparison would have to control the spectral distribution of the color-complement operator jointly with \(K^2\), or bound its change between charged and singlet multiplicity spaces. Its bare positivity gives only the \(O(n^5)\) Casimir upper bound. Its naturally centered form is indefinite, and the actual operator mixes the full-color Casimir sectors. No estimate of the form \(C|_\lambda\le\lambda_{\max}(C|_0)+O(nq_\lambda)\), and no full effective charged-trace comparison, follows here.

The one-axis positive trace and the large-charge bound in [effective charge bound](effective-charge-edge.md) remain valid. The new exact adjoint spectrum and the color compression supply more structured finite-dimensional references, but they do not control the missing low-charge trace ratio or transfer a conclusion to the full nine-direction BFSS heat trace.
