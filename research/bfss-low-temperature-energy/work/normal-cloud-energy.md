# Normal cloud energy

A Gaussian on the Euclidean normal fiber of a fixed commuting block orbit has an explicit vertical-energy bound governed by inverse full distances between the block centers. All sixteen real cross oscillators per color pair have the full-distance frequency, and their zero-point energy cancels the full-direction fermion sea exactly. The remaining internal and quartic terms satisfy the desired cloud estimate with constants independent of the number of blocks.

The [entry](../ENTRY.md), [complete problem](../input/problem.md), [block quadratic calculation](block-normal-quadratic.md), and [weighted normal quartic formula](weighted-normal-quartic.md) fix the conventions. This note computes the flat normal-fiber kinetic energy and every multiplication term of the original Hamiltonian. A physical orbit-tube upper bound additionally requires the horizontal kinetic and Jacobian estimates and injectivity of the normal chart. Those geometric steps are not inferred from the calculation below. The complete calculation passed an [independent review](normal-cloud-energy-review.md).

## Fixed orbit and Gaussian

Fix \(K\ge2\), positive block ranks \(n_i\) with \(\sum_i n_i=N\), and distinct centers \(q_i\in\mathbb R^9\), with

\[
\sum_i n_iq_i=0,\qquad
f_i=\frac{n_i}{N},\qquad
r_{ij}=|q_i-q_j|>0,\qquad
P_{ij}=1_9-\frac{(q_i-q_j)(q_i-q_j)^{\mathsf T}}{r_{ij}^2}.
\tag{1}
\]

Let \(q_I=\operatorname{diag}(q_{i,I}1_{n_i})\). The Euclidean normal fiber at this point of its \(SU(N)\) orbit consists of

\[
Y=A+Z,
\qquad
A_I\ {\rm block\ diagonal},\quad \operatorname{Tr}A_I=0,
\qquad
\sum_I(q_{i,I}-q_{j,I})Z_{ij,I}=0.
\tag{2}
\]

The block-diagonal factor includes all internal block variables and all relative-center directions in all nine spatial components. Its dimension in each spatial component is

\[
d_B=\sum_i n_i^2-1.
\]

Use one centered real Gaussian of precision \(Nw\), \(w>0\), on this entire block-diagonal space, independently for each \(I\). On each cross block \(ij\), use the centered Gaussian of precision \(Nr_{ij}\) on its eight complex normal directions, independently between distinct color entries and block pairs. Thus

\[
\mathbb E\,Z_{ij,I}^{a\alpha}
\overline{Z_{ij,J}^{b\beta}}
=\frac{\delta_{ab}\delta_{\alpha\beta}}{2Nr_{ij}}
(P_{ij})_{IJ},
\qquad
\mathbb E\,Z_{ij,I}^{a\alpha}Z_{ij,J}^{b\beta}=0.
\tag{3}
\]

The real and imaginary normalized Hermitian coordinates are orthonormal; a raw complex entry is their sum divided by \(\sqrt2\). Equations (2)–(3) describe the actual normal fiber, not an axial slice with \(Z_1=0\).

For later use set

\[
R_i=\sum_{j\ne i}\frac{f_j}{r_{ij}},
\qquad
R_*=\max_iR_i,
\qquad
Q_2=\sum_i f_i|q_i|^2.
\tag{4}
\]

## Fermion sea and stabilizer

On the cross fermions for a block pair \(ij\), choose the ground state of the fixed one-particle matrix

\[
h_{ij}=\Gamma\cdot(q_i-q_j)\otimes1_{\operatorname{Hom}},
\qquad h_{ij}^2=r_{ij}^2.
\tag{5}
\]

Its spin eigenvalues are \(+r_{ij}\) and \(-r_{ij}\), each with multiplicity eight. Filling the negative eigenspace gives

\[
E_{F,ij}=-8n_in_jr_{ij}.
\tag{6}
\]

These choices can be made independently for every pair, since their Majorana color spaces are orthogonal. On the internal and relative-center real color spaces, pair the sixteen real spin components into eight complex modes and use their empty vacua. The stabilizer acts only on color and preserves this polarization; its action is real orthogonal, so the second-quantized vacuum is invariant.

The product sea has trivial character under the stabilizer
\[
\mathcal K_N=S\!\left(\prod_iU(n_i)\right).
\]
To see the relative-center charge directly, combine the two real color directions of a root into sixteen oriented complex fermion modes. Their phase generator is the occupation number minus eight. The sea in (5) occupies precisely eight spin modes per color pair, hence has zero phase charge. On \(U(n_i)\times U(n_j)\), the normal-ordering character is the inverse eighth power of the determinant character of the color \(\operatorname{Hom}\) representation; filling eight complete spin copies cancels it. Equivalently, the unique cross ground line is trivial under the semisimple block groups and has zero charge under every relative \(U(1)\). Since \(\mathcal K_N\) is connected, the trivial infinitesimal character gives a trivial group character. This argument does not require a common spin complex structure commuting with all the different matrices \(\Gamma\cdot(q_i-q_j)\).

The internal vacua and relative-center vacuum are also stabilizer fixed. Thus the chosen constant fermion vector and the Gaussian together define a stabilizer-equivariant normal-fiber vector suitable for the associated orbit bundle. No position-dependent choice of fermion sea is made within the fiber.

## Exact fast cancellation

For one complex cross color entry \(z\), normality gives

\[
\sum_{I<J}|(q_i-q_j)_Iz_J-(q_i-q_j)_Jz_I|^2
=r_{ij}^2|z|^2.
\tag{7}
\]

There are sixteen real oscillators with kinetic mass \(N\) and frequency \(r_{ij}\). Their kinetic energy is \(4r_{ij}\), and the quadratic potential in (7) also has expectation \(4r_{ij}\). Consequently the sum over cross colors satisfies the exact identity

\[
\langle T_Z+V_{q,Z}+F(q)\rangle=0.
\tag{8}
\]

In contrast, an axial slice has an anisotropic kinetic metric after the gauge angular term is retained. Its covariance cannot be substituted for (3).

## Quartic decomposition

Expand the commutator as

\[
[q_I+A_I+Z_I,q_J+A_J+Z_J]
=L_qZ_{IJ}+[A_I,A_J]+L_AZ_{IJ}+[Z_I,Z_J],
\tag{9}
\]

where \(L_AZ_{IJ}=[A_I,Z_J]-[A_J,Z_I]\). Every interference term has zero expectation. Terms linear in \(A\) vanish by centering; terms cubic in \(Z\) vanish by Gaussian parity; and \(\mathbb E[A_I,A_J]=0\) for \(I\ne J\), since the spatial block-diagonal matrices are independent. Block support also separates some terms. Therefore

\[
\mathbb EV(q+A+Z)
=\mathbb EV_{q,Z}
+\mathbb EV_A+\mathbb EV_{A,Z}+\mathbb EV_Z.
\tag{10}
\]

Every term on the right is nonnegative. All additional Yukawa expectations vanish, because they are linear in the centered bosonic fiber variable and the fermion vector is independent of that variable. This includes the internal Yukawa term and all cross-root fermion couplings.

### Internal term

The exact block-diagonal kinetic and internal quartic expectations are

\[
\langle T_A\rangle=\frac{9w}{4}\left(\sum_i n_i^2-1\right),
\qquad
\mathbb EV_A=\frac9{Nw^2}\sum_i n_i(n_i^2-1).
\tag{11}
\]

Relative centers contribute to the kinetic count in (11), but commute with internal matrices and hence do not contribute to \(V_A\).

### Mixed term

Put \(v=(2Nw)^{-1}\). For one spatial component, the covariance of the block-diagonal Gaussian, including its relative centers, gives

\[
\mathbb EA_i^2=v(n_i-N^{-1})1_{n_i},
\qquad
\mathbb E(A_iZA_j)=-vN^{-1}Z
\quad(i\ne j).
\tag{12}
\]

One way to obtain (12) is to start with independent full Hermitian block Gaussians and subtract the common scalar trace divided by \(N\). Thus for every fixed \(n_i\times n_j\) matrix \(Z\),

\[
\mathbb E_A\|A_iZ-ZA_j\|_{\rm HS}^2
=v(n_i+n_j)\|Z\|_{\rm HS}^2.
\tag{13}
\]

For \(I\ne J\), the two terms in \(L_AZ_{IJ}\) have zero cross expectation by spatial independence of \(A\). Summing over the nine spatial indices uses \(\operatorname{Tr}P_{ij}=8\). With the potential coefficient \(N/2\) on unordered spatial pairs, the exact result is

\[
\boxed{
\mathbb EV_{A,Z}
=\frac{16}{Nw}\sum_{i<j}
\frac{n_in_j(n_i+n_j)}{r_{ij}}.
}
\tag{14}
\]

The relative-center covariance in (12) is needed for this exact coefficient; it is not dropped as an unweighted variance.

### Pure cross term

Use full color labels \(a,b,c\), and set \(\varrho_{ab}=r_{ij}^{-1}\) when \(a,b\) lie in different blocks \(i,j\), and zero when they lie in the same block. When \(\varrho_{ab}\ne0\), write \(P_{ab}=P_{ij}\). Gaussian contraction, retaining both two-root paths and diagonal backtracking paths, gives

\[
\begin{aligned}
\mathbb EV_Z=\frac1{8N}\Bigg[
&\sum_c\sum_{\substack{a,b\ne c\\a\ne b}}
\bigl(64-\operatorname{Tr}(P_{ca}P_{cb})\bigr)
\varrho_{ca}\varrho_{cb}\\
&+56\sum_c\sum_{a\ne c}\varrho_{ca}^2
\Bigg].
\end{aligned}
\tag{15}
\]

Zero weights omit their projectors. To verify (15), the \(ab\) commutator entry is the sum over paths \(a\to c\to b\) of \(Z_{ac,I}Z_{cb,J}-Z_{ac,J}Z_{cb,I}\). For independent circular complex vectors with real covariance matrices \(C,D\), the sum over \(I<J\) of the squared wedge expectation is \(\operatorname{Tr}C\operatorname{Tr}D-\operatorname{Tr}(CD)\). For a diagonal backtracking path, the corresponding expression is \((\operatorname{Tr}C)^2-\operatorname{Tr}C^2\). Distinct nonmatching paths have zero cross expectation, including distinct diagonal paths, whose commutator means vanish because their covariance matrices are real. Substituting (3), summing ordered output color entries, and multiplying by the potential coefficient \(N/2\) gives the common factor \(1/(8N)\) and the coefficients in (15). This also recovers the weighted normal quartic formula with zero covariance on within-block edges.

Since \(\operatorname{Tr}(P_{ca}P_{cb})=7+(n_{ca}\cdot n_{cb})^2\), every coefficient in the first sum lies between 56 and 57. Consequently

\[
\boxed{
\frac{\mathbb EV_Z}{N^2}
\le\frac{57}{8}\sum_i f_iR_i^2
\le\frac{57}{8}R_*^2.
}
\tag{16}
\]

In deriving (16), \(\sum_b\varrho_{ab}=NR_i\) for a color in block \(i\). No minimum-distance replacement is made, and three-block paths are retained.

## Mass and finite-rank energy

The block-diagonal and cross variables are orthogonal in the ambient Hilbert metric. The center is block diagonal, and its cross term with the block-diagonal fluctuation has zero expectation by centering. Their regulator expectation is exactly

\[
\langle M_m\rangle
=\frac{N^2m^2}{2}Q_2
+\frac{9m^2}{4w}\left(\sum_i n_i^2-1\right)
+4m^2\sum_{i<j}\frac{n_in_j}{r_{ij}}.
\tag{17}
\]

Let \(\mathcal E_{\rm vert}\) be the expectation of the flat Euclidean normal kinetic term plus the complete potential, Yukawa term, and regulator at \(q+Y\). Combining (8), (10)–(11), (14), and (17) yields the exact finite-rank expression

\[
\boxed{\begin{aligned}
\mathcal E_{\rm vert}={}&
\frac94\left(w+\frac{m^2}{w}\right)
\left(\sum_i n_i^2-1\right)
+\frac9{Nw^2}\sum_i n_i(n_i^2-1)\\
&+\frac{16}{Nw}\sum_{i<j}
\frac{n_in_j(n_i+n_j)}{r_{ij}}
+\mathbb EV_Z\\
&+\frac{N^2m^2}{2}Q_2
+4m^2\sum_{i<j}\frac{n_in_j}{r_{ij}}.
\end{aligned}}
\tag{18}
\]

Equation (15) makes the remaining symbol \(\mathbb EV_Z\) explicit. In particular,

\[
\begin{aligned}
\frac{\mathcal E_{\rm vert}}{N^2}\le{}&
\frac94\left(w+\frac{m^2}{w}\right)
\left(\sum_i f_i^2-N^{-2}\right)
+\frac9{w^2}\left(\sum_i f_i^3-N^{-2}\right)\\
&+\frac{16}{w}\sum_i f_i^2R_i
+\frac{57}{8}\sum_i f_iR_i^2
+\frac{m^2}{2}Q_2+2m^2\sum_i f_iR_i.
\end{aligned}
\tag{19}
\]

The identity in the mixed term is
\(\sum_{i<j}f_if_j(f_i+f_j)/r_{ij}=\sum_i f_i^2R_i\).

Fix \(K\) and the centers before taking \(N\to\infty\), choose ranks with \(n_i/N\to1/K\), and set \(w=2K^{-1/3}\). Centering the \(q_i\) with their actual finite-rank weights changes no pair distance. Equation (19) gives

\[
\boxed{\begin{aligned}
\limsup_{N\to\infty}\frac{\mathcal E_{\rm vert}}{N^2}
\le{}&
\frac{27}{4}K^{-4/3}
+8K^{-2/3}R_*
+\frac{57}{8}R_*^2\\
&+\frac{m^2}{2}Q_2
+\frac98m^2K^{-2/3}
+2m^2R_*,
\end{aligned}}
\tag{20}
\]

where \(R_i,Q_2\) on the right use the limiting equal fractions. If a chosen cloud has \(K\asymp L^{3/2}\), \(R_*\le C/L\), and \(Q_2\le CL^2\), its vertical energy is therefore \(O(L^{-2}+m^2L^2)\), with smaller displayed mass terms. This conclusion remains a vertical estimate until the orbit-tube geometry has been included.

## Operator-norm localization

The elementary Euclidean covariance bound suffices for a cutoff at the tube scale. Set

\[
\nu=\min\{w,\min_{i<j}r_{ij}\}>0,
\qquad
F(Y)=\max_{1\le I\le9}\|Y_I\|_{\rm op}.
\tag{21}
\]

The covariance in orthonormal real normal coordinates is at most \((2N\nu)^{-1}1\). For each complex unit vector \(v\), the real Gaussian \(v^\dagger Y_Iv\) therefore has variance at most \((2N\nu)^{-1}\): the linear functional is represented by the orthogonal projection of \(vv^\dagger\), of Hilbert–Schmidt norm at most one. A \(1/4\)-net of the unit sphere in \(\mathbb C^N\) has at most \(9^{2N}\) points, and the Hermitian operator norm is at most twice the largest absolute quadratic form on that net. Gaussian tails and a union bound give the finite-rank estimate

\[
\boxed{
\mathbb P(F(Y)>a)
\le18\exp\!\left(2N\log9-\frac{N\nu a^2}{4}\right).
}
\tag{22}
\]

In particular, let \(\rho=\min_{i<j}r_{ij}\), suppose \(w\le\rho\), and choose a stabilizer-invariant Lipschitz cutoff equal to one for \(F(Y)\le\rho/128\) and zero for \(F(Y)\ge\rho/64\). If

\[
c=\frac{w\rho^2}{65536}-2\log9>0,
\tag{23}
\]

its discarded Gaussian mass is at most \(18e^{-cN}\). The cutoff can have gradient norm at most \(128/\rho\), since \(F\) is one-Lipschitz on the normal fiber. The cutoff is invariant because conjugation by the stabilizer preserves the operator norm and the fiber.

At fixed block parameters, Gaussian polynomial moments show by Cauchy–Schwarz that the cutoff changes every multiplication expectation in (18), as well as the flat kinetic expectation, by at most a polynomial in \(N\) times \(e^{-cN/2}\). The derivative of the Gaussian is linear in its coordinates; the cutoff-gradient and kinetic cross terms have the same bound. Normalization changes by at most \(18e^{-cN}\). Thus normalized cutoff vertical energy differs from (18) by \(o(N^2)\). Smooth invariant approximations give the same conclusion with a slightly enlarged support. These assertions concern the flat fiber form; horizontal and Jacobian terms still require their own estimates.

For a separated nine-dimensional grid with \(K=M^9\), spacing \(\rho=M^5\), and \(w=2K^{-1/3}=2M^{-3}\), one has \(w\rho^2=2M^7\). Condition (23) holds for all sufficiently large fixed \(M\), before taking the rank limit. A sharp matrix variance-profile estimate is therefore unnecessary for localization in this tube.
