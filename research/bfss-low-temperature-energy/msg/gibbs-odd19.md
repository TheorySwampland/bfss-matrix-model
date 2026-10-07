# Physical odd force probe

This calculation concerns the original ordinary Gibbs state on the complete physical singlet space at fixed positive mass. It gives a new exact supercharge transfer measure and a positive sixth-moment reduction of the force problem. A physical double-commutator argument controls the signed cubic-current remainder, so an order-\(N^2\) sixth transfer moment alone is sufficient. That sixth-moment bound remains unproved. No ordinary trace is replaced by a supertrace.

The complete [entry](../ENTRY.md), [problem](../input/problem.md), [operator audit](../work/operator-audit.md), and [previous force reduction](quartic-response-force18.md) were read. The latter identifies the target

\[
U=\langle|\nabla V|^2\rangle=O_{m,I}(N^3),
\qquad I\Subset(0,\infty)
\tag{1}
\]

for inverse temperature in a fixed compact interval. All conclusions below keep the original scalar mass, all fermions, and the actual singlet trace. A delegated calculation independently checked the basic odd-multiplier identity, the ordinary spectral and Duhamel identities, and the two commutators used to obtain the force current.

## Convention

Write

\[
H=H_0+M,\quad H_0=T+V+F,\quad
M=\frac{Nm^2}{2}R^2,\quad
Q_\alpha=K_\alpha+W_\alpha,
\tag{2}
\]

with the normalization of the operator audit. In particular, on the physical core,

\[
Q_\alpha^2=H_0,\qquad
K_\alpha^2=T,\qquad W_\alpha^2=V,
\qquad \{K_\alpha,W_\alpha\}=F.
\tag{3}
\]

The first and last equalities use the Gauss constraint. The potential square uses Jacobi to remove the four-gamma term. Spin-summed versions of these identities suffice for every averaged formula below.

For a real gauge-equivariant vector field \(f_I^a(X)\), define the Hermitian physical odd multiplication operator

\[
B_\alpha(f)=\Gamma^I_{\alpha\beta}\psi_\beta^a f_I^a,
\qquad S_\alpha=B_\alpha(X).
\tag{4}
\]

For fixed \(\alpha\), the nine row vectors \(\Gamma^I_{\alpha\bullet}\) are orthonormal. The Clifford relation consequently gives the pointwise identity

\[
B_\alpha(f)^2=\frac12|f|^2\mathbf1.
\tag{5}
\]

This identity includes no fermion dimension factor and remains valid on singlets because \(B_\alpha(f)\) preserves singlets.

## Gradient identity

If \(\phi\) is a real gauge-invariant scalar multiplier, then

\[
B_\alpha(\nabla\phi)=i\sqrt N[Q_\alpha,\phi],
\qquad
\{Q_\alpha,B_\alpha(\nabla\phi)\}
=i\sqrt N[H,\phi]
=\frac1{\sqrt N}D_{\nabla\phi},
\tag{6}
\]

where \(D_f=\tfrac12(f\cdot p+p\cdot f)\). The second equality follows from \(\{Q,[Q,\phi]\}=[Q^2,\phi]\) and \([M,\phi]=0\). Equivalently, the Hessian symmetry removes the kinetic curl and the Noether identity \(\sum_J[X_J,\nabla_J\phi]=0\) removes the potential contribution.

Thus this particular ordinary Gibbs anticommutator does vanish:

\[
\langle\{Q_\alpha,B_\alpha(\nabla\phi)\}\rangle=0.
\tag{7}
\]

Its justification is stationarity of a physical scalar multiplier. It is not a generic supersymmetric thermal Ward cancellation. For example, the ordinary expectation of \(\{Q_\alpha,Q_\alpha\}\) is \(2\langle H_0\rangle\), not zero.

## Mass commutator

The original positive scalar regulator gives the exact physical identities

\[
[H,Q_\alpha]=i\sqrt N m^2S_\alpha,
\qquad
[H,S_\alpha]=\frac i{\sqrt N}(-K_\alpha+2W_\alpha).
\tag{8}
\]

The second identity uses \([T,S]=-iK/\sqrt N\) and \([F,S]=2iW/\sqrt N\). Therefore

\[
\operatorname{ad}_H^2 Q_\alpha
=m^2(K_\alpha-2W_\alpha)
=m^2(3K_\alpha-2Q_\alpha).
\tag{9}
\]

For an orthonormal physical eigenbasis \(H u_i=E_i u_i\), put \(\omega_{ij}=E_j-E_i\). Every pair of eigenvectors then satisfies

\[
(K_\alpha)_{ij}
=\frac{\omega_{ij}^2+2m^2}{3m^2}(Q_\alpha)_{ij},
\qquad
(W_\alpha)_{ij}
=\frac{m^2-\omega_{ij}^2}{3m^2}(Q_\alpha)_{ij}.
\tag{10}
\]

This is an exact relation between physical matrix elements, including zero transfer frequency. In particular, no charged intermediate state is inserted.

## Ordinary spectral measure

With \(p_i=e^{-\beta E_i}/Z_s\), define for Hermitian physical \(A\)

\[
\nu_A=\sum_{i,j}(p_i+p_j)|A_{ij}|^2\delta_{\omega_{ij}},
\qquad
\nu_A(\mathbb R)=2\langle A^2\rangle.
\tag{11}
\]

This is a positive even measure. Set

\[
\overline\nu_Q=\frac1{16}\sum_\alpha\nu_{Q_\alpha},
\qquad \mathfrak m_j=\int\omega^j\,d\overline\nu_Q(\omega).
\tag{12}
\]

Equations (3), (5), (8), and (9) give

\[
\begin{aligned}
\mathfrak m_0&=2\langle H_0\rangle,\\
\mathfrak m_2&=Nm^4\langle R^2\rangle,\\
\mathfrak m_4&=2m^4\langle T+4V-2F\rangle.
\end{aligned}
\tag{13}
\]

All three moments are \(O_{m,I}(N^2)\) under the established fixed-mass energy, radial, potential, and Yukawa estimates. Moreover,

\[
\mathfrak m_2\le2m^2\langle H\rangle
\tag{14}
\]

because \(H\ge M\) as forms. Substitution of (13) into the \(K^2=T\) consequence of (10) reproduces exactly the massive virial identity

\[
2\langle T\rangle
=4\langle V\rangle+\langle F\rangle+Nm^2\langle R^2\rangle.
\tag{15}
\]

This is a useful normalization check rather than a new moment estimate.

For each \(\alpha\), let \(c=\sqrt N m^2\). Equation (8) yields

\[
\nu_{S_\alpha}(d\omega)=\frac{\omega^2}{c^2}\nu_{Q_\alpha}(d\omega).
\tag{16}
\]

Consequently the resolvent transforms \(\mathcal R_A(s)=\int(\omega^2+s^2)^{-1}d\nu_A\) obey

\[
s^2\mathcal R_{Q_\alpha}(s)+c^2\mathcal R_{S_\alpha}(s)
=2\langle H_0\rangle,
\qquad s>0.
\tag{17}
\]

The raw imaginary-time Fourier correlator at fermionic frequencies \(\omega_n=(2n+1)\pi/\beta\) is \(i\omega_n\mathcal R_A(|\omega_n|)\). Thus the nonzero Matsubara frequency supplies a resolvent parameter, not a lower bound on physical transfer frequency. At zero mass a conserved supercharge can have its entire measure at \(\omega=0\), with a nonzero contact term \(2\langle H_0\rangle\). No thermal gap follows from anti-periodicity.

For completeness, define the normalized Duhamel form for Hermitian \(A,B\) by

\[
(A;B)_D=\frac1\beta\int_0^\beta
\langle e^{\tau H}Ae^{-\tau H}B\rangle\,d\tau.
\tag{18}
\]

The actual ordinary spectral sum gives

\[
\langle[Q_\alpha,A]\rangle
=-i\beta c(S_\alpha;A)_D,
\qquad
|\langle[Q_\alpha,B_\alpha(f)]\rangle|
\le\frac{\beta c}{2}
\sqrt{\langle R^2\rangle\langle|f|^2\rangle}.
\tag{19}
\]

Combined with (7), this controls the mixed expectation \(\langle Q_\alpha B_\alpha(\nabla\phi)\rangle\). Its right side still contains the unknown multiplier norm; it is not an upper bound on that norm.

## Force current

Use the mixed coordinate-momentum array and its antisymmetric part

\[
\mathsf U_{IJ}^a=f^{abc}x_I^bp_J^c,
\qquad
\mathsf A_{IJ}^a=\frac12(\mathsf U_{IJ}^a-\mathsf U_{JI}^a),
\qquad
\mathcal R_\alpha
=\sum_{I,J,a,\beta}\Gamma^{IJ}_{\alpha\beta}\psi_\beta^a
\mathsf A_{IJ}^a.
\tag{20}
\]

The spatial pair sum is ordered. These \(\mathcal R_\alpha\) are Hermitian physical odd first-order operators. Put \(G=\nabla V\). The particularly short derivation uses

\[
[T,W_\alpha]=-\frac i{\sqrt N}\mathcal R_\alpha,
\qquad
[F,W_\alpha]=-\frac i{\sqrt N}B_\alpha(G).
\tag{21}
\]

Here \(\Delta W=0\), and Jacobi removes the three-gamma term in the second commutator. Since scalar multiplication by \(V+M\) commutes with \(W\),

\[
[H,W_\alpha]
=-\frac i{\sqrt N}\bigl(B_\alpha(G)+\mathcal R_\alpha\bigr),
\qquad
-i\sqrt N[H,K_\alpha]
=B_\alpha(G)+Nm^2S_\alpha+\mathcal R_\alpha.
\tag{22}
\]

An independent derivation expands \([F,K]\). Its cubic Clifford term equals minus the fermionic Gauss charge contracted with \(\psi_\alpha\); the remaining color-trace term is minus the bosonic Gauss charge. Both disappear together on singlets, leaving precisely \(\mathcal R_\alpha\). This explains why the same antisymmetric mixed array appears in the earlier kinetic-stress reduction.

## Sixth transfer moment

Define the positive spectral quantity

\[
\mathcal P_6
=\int\omega^2(\omega^2-m^2)^2\,d\overline\nu_Q
=\mathfrak m_6-2m^2\mathfrak m_4+m^4\mathfrak m_2.
\tag{23}
\]

Taking the second transfer moment of \(W\) using (10) and then (22) proves

\[
\boxed{
\frac18\sum_\alpha
\left\langle\bigl(B_\alpha(G)+\mathcal R_\alpha\bigr)^2\right\rangle
=\frac{N}{9m^4}\mathcal P_6.}
\tag{24}
\]

As a separate check, the third commutator itself is

\[
\operatorname{ad}_H^3Q_\alpha
=\frac{im^2}{\sqrt N}
\bigl(3B_\alpha(G)+3\mathcal R_\alpha+Nm^2S_\alpha\bigr).
\]

Equivalently, with

\[
\mathcal C_G=\sum_\alpha\{B_\alpha(G),\mathcal R_\alpha\},
\tag{25}
\]

one has the exact identity

\[
\boxed{
U+\frac18\sum_\alpha\langle\mathcal R_\alpha^2\rangle
+\frac18\langle\mathcal C_G\rangle
=\frac{N}{9m^4}\mathcal P_6.}
\tag{26}
\]

At fixed mass, the already controlled second and fourth moments imply that \(\mathcal P_6=O(N^2)\) is equivalent to \(\mathfrak m_6=O(N^2)\). Equation (26) gives a precise sufficient condition for the force target:

\[
\mathfrak m_6=O(N^2),\qquad
\langle\mathcal C_G\rangle\ge-8\varepsilon U-CN^3,
\qquad 0\le\varepsilon<1
\quad\Longrightarrow\quad U=O(N^3).
\tag{27}
\]

The positivity of the \(\mathcal R^2\) term is retained. A lower bound on the cubic cross term can therefore suffice without separately bounding every positive antisymmetric mixed moment. The physical cubic-sign argument below establishes the second hypothesis of (27). The first remains unproved: known zeroth, second, and fourth positive moments do not bound a sixth positive moment from above.

## Cubic cross term

The cross term in (25) has no first-order principal part. CAR and \(\operatorname{tr}(\Gamma^I\Gamma^{JK})=0\) cancel that part exactly. More generally, for real scalar coefficient functions \(f\),

\[
\mathcal C_f
=i\sum_{I,J,K,a,b,c,d,\beta,\gamma}
\psi_\beta^a\psi_\gamma^b
(\Gamma^I\Gamma^{JK})_{\beta\gamma}
f^{bcd}x_J^c\,\partial_{x_K^d}f_I^a.
\tag{28}
\]

Thus \(\mathcal C_G\) is a cubic Clifford multiplication operator. It is not in general a multiple of \(F(G)\), and it cannot be bounded pointwise by \(\sqrt{N(N^2-1)}|G|\).

Here is a sharp check. Let \(L_I\) be the real antisymmetric adjoint matrix

\[
(L_I)_{ab}=f^{acb}x_I^c.
\tag{29}
\]

On a configuration with \(X_1\ne0\) and every other spatial matrix zero, \(G=0\), but the transverse Hessian is \(\partial G_I/\partial X_I=-NL_1^2\), for \(I=2,\ldots,9\). Substitution into (28) gives

\[
\boxed{
\mathcal C_G
=-8iN\sum_{a,b,\beta,\gamma}
\psi_\beta^a\psi_\gamma^b\Gamma^1_{\beta\gamma}
(L_1^3)_{ab}.}
\tag{30}
\]

For nonzero \(L_1\), this is generally nonzero even though the bosonic force vanishes. Scaling \(X_1\) makes its magnitude arbitrarily large. Consequently an absolute pointwise estimate of the form \(|\mathcal C_G|\le\varepsilon|G|^2+CN^3\), uniformly in configuration, is false.

This observation does not rule out the thermal sign bound. On a skew-eigenvalue sector with \(L_1^2=-\lambda^2\), (30) equals \(-16N\lambda^2\) times the corresponding Yukawa energy. It is favorable on negative-Yukawa sectors. The physical cubic-sign argument below proves a suitable expectation lower bound under the actual interacting Gibbs state.

For the linear check \(f=X\), the same calculation gives

\[
\mathcal C_X=-16F.
\tag{31}
\]

This checks the ordered-pair factor in \(\mathcal R\) and the sign in (28).

The independently derived [cubic cross calculation](gibbs-odd-cross19.md) expands (28) further. It separates an absorbable \(-F(G)\) term and a three-gamma term whose absolute Gibbs expectation is already \(O(N^3)\). The remaining one-gamma cubic current survives on the commuting configuration in (30). Its available absolute estimate uses a single-trace quartic moment at the improved order that is not presently established. For (27), only a lower expectation bound is necessary; the following physical thermal argument supplies it.

## Physical cubic sign

This argument was proposed by the parent investigation and the algebra below was independently checked here. Define the constant Hermitian quadratic Clifford currents and the 81 physical linear multipliers

\[
J_{Ia}=\partial_{x_I^a}F,
\qquad Y_{IJ}=\sum_a x_J^aJ_{Ia}.
\tag{32}
\]

All color slots are contracted in each \(Y_{IJ}\), so each operator preserves the physical singlet space. Set \(\mathcal S=\sum_JL_J^2\), with \(L_J\) as in (29). The explicit cross decomposition is

\[
\begin{aligned}
\mathcal C_G&=-F(G)+\mathcal J_G+\mathcal T_G,\\
\mathcal J_G&=-4Ni\,\psi^{\mathsf T}
\left(\sum_K\Gamma^K\otimes\{\mathcal S,L_K\}\right)\psi,\\
\mathcal T_G&=-\frac{3Ni}{2}\,\psi^{\mathsf T}
\left(\sum_{I,J,K}\Gamma^{IJK}\otimes L_I[L_J,L_K]\right)\psi.
\end{aligned}
\tag{33}
\]

The spin and color slot convention in this compact notation is the component convention of (28). For a real antisymmetric coefficient matrix \(A\), put \(\mathcal Q(A)=(i/2)\psi^{\mathsf T}A\psi\). Then

\[
[\mathcal Q(A),\mathcal Q(B)]=i\mathcal Q([A,B]),
\qquad
[\mathcal Q(B),[\mathcal Q(A),\mathcal Q(B)]]
=\mathcal Q([B,[B,A]]).
\tag{34}
\]

Here \(F=\mathcal Q(-\sum_K\Gamma^K\otimes L_K)\) and \(Y_{IJ}=\mathcal Q(-\Gamma^I\otimes L_J)\). Using \(\sum_I\Gamma^I\Gamma^K\Gamma^I=-7\Gamma^K\) and

\[
\sum_JL_JL_KL_J
=\frac12\left(\{\mathcal S,L_K\}+\frac1N L_{G_K}\right)
\]

gives

\[
\frac N2\sum_{I,J}[Y_{IJ},[F,Y_{IJ}]]
=\mathcal J_G+\frac72 F(G).
\]

Consequently,

\[
\boxed{
\mathcal C_G
=\frac N2\sum_{I,J}[Y_{IJ},[F,Y_{IJ}]]
-\frac92 F(G)+\mathcal T_G.}
\tag{35}
\]

The sign needed in (27) now follows from ordinary physical spectral positivity, with a kinetic cost that is only order \(N^2\). Indeed, \(V+M\) commutes with each \(Y_{IJ}\), and

\[
\langle[Y_{IJ},[H,Y_{IJ}]]\rangle
=\sum_{i,j}(p_i-p_j)(E_j-E_i)|(Y_{IJ})_{ij}|^2
\ge0.
\tag{36}
\]

Direct differentiation gives the exact kinetic sum

\[
\begin{aligned}
\sum_{I,J}[Y_{IJ},[T,Y_{IJ}]]
&=\frac9N\left(\sum_{I,a}J_{Ia}^2+Q_B\cdot Q_F\right)\\
&=\frac9N\left(\sum_{I,a}J_{Ia}^2-C_F\right)
\quad\text{on singlets}.
\end{aligned}
\tag{37}
\]

For the sign check, \([J_{Ib},J_{Ia}]=-if^{abc}Q_F^c\), and the coefficient commutator in the kinetic double commutator produces \(+Q_B\cdot Q_F\). Thus Gauss makes that term favorable.

There is an elementary operator bound on the current square. After orthogonally diagonalizing \(\Gamma^I\), each \(J_{Ia}\) is a signed sum of the sixteen single-species Majorana color charges

\[
q_\beta^a=-\frac i2f^{abc}\psi_\beta^b\psi_\beta^c.
\]

For each species, Jacobi kills the Clifford degree-four term and the scalar contraction gives

\[
\sum_a(q_\beta^a)^2=\frac{N(N^2-1)}4\mathbf1.
\]

The Hilbert-space Cauchy inequality applied to the signed sixteen-term sum therefore gives

\[
\sum_aJ_{Ia}^2\le64N(N^2-1)\mathbf1,
\qquad
\sum_{I,J}[Y_{IJ},[T,Y_{IJ}]]
\le5184(N^2-1)\mathbf1
\quad\text{on singlets}.
\tag{38}
\]

Equations (35)–(38) imply

\[
\langle\mathcal C_G\rangle
\ge-2592N(N^2-1)-\frac92|\langle F(G)\rangle|
-\langle\|\mathcal T_G\|\rangle.
\tag{39}
\]

The Yukawa norm estimate gives, for every \(\eta>0\),

\[
\frac92|\langle F(G)\rangle|
\le\eta U+\frac{162N(N^2-1)}\eta.
\tag{40}
\]

For the three-gamma term, \([L_J,L_K]=L_{B_{JK}}\) and Schatten Cauchy give
\(\|L_I L_{B_{JK}}\|_1\le2N|X_I||B_{JK}|\).
The finite spatial and spin sums in (33) consequently give

\[
\|\mathcal T_G\|\le C N^{3/2}R\sqrt V,
\qquad
\langle\|\mathcal T_G\|\rangle=O_{m,I}(N^3),
\tag{41}
\]

using the established \(\langle R^2\rangle=O(N)\), \(\langle V\rangle=O(N^2)\) and scalar Cauchy. Combining (39)–(41) proves the new actual-Gibbs bound

\[
\boxed{
\langle\mathcal C_G\rangle
\ge-\eta U-C_{\eta,m,I}N^3
\quad\text{for every }\eta>0.}
\tag{42}
\]

This proves the required lower bound despite the failed absolute pointwise estimate on the commuting valley. Substitution in (26), for example with \(\eta=4\), gives the unconditional reduction

\[
\boxed{
U\le\frac{2N}{9m^4}\mathcal P_6+C_{m,I}N^3,
\qquad
\mathfrak m_6=O_{m,I}(N^2)
\Longrightarrow U=O_{m,I}(N^3).}
\tag{43}
\]

## Domain and scope

The algebraic identities are first identities on the invariant compact smooth core. At fixed positive mass the earlier radial and weighted-gradient moment bounds make all polynomial multiplication and first-order norms displayed here finite in the Gibbs eigenbasis, including the sixth transfer quantity in (24). Cutoffs of the physical scalar multipliers and the polynomial coefficient forms justify passage to that eigenbasis. Equations (10)–(19) can then be derived directly from convergent physical spectral sums; no cyclic manipulation of an unbounded trace is required.

For the thermal sign argument, there is a more explicit cutoff proof requiring no new weighted-gradient estimate. Let \(h_L(R)=h(R/L)\), with \(h=1\) on \([0,1]\) and \(h=0\) on \([2,\infty)\). The bounded physical multipliers \(h_LY_{IJ}\) preserve the form domain and satisfy the ordinary spectral positivity in (36). The [independent cross calculation](gibbs-odd-cross19.md#thermal-sign-and-cutoff) proves the exact identity

\[
\begin{aligned}
\sum_{I,J}[h_LY_{IJ},[T,h_LY_{IJ}]]
={}&\frac{9h_L^2}{N}\left(\sum_{I,a}J_{Ia}^2+Q_B\cdot Q_F\right)\\
&+\frac1N\left((h_L')^2+\frac{2h_Lh_L'}R\right)
\sum_{I,J}Y_{IJ}^2.
\end{aligned}
\tag{44}
\]

Homogeneity gives \(X\cdot\nabla Y=Y\), so the possible Laplacian commutator is proportional to \([Y,Y]=0\). Also \(\sum_{I,J}Y_{IJ}^2\le576N(N^2-1)R^2\mathbf1\), by coordinate Cauchy and (38). Thus the second line of (44) is bounded by \(C(N^2-1)\) on \(L\le R\le2L\) and vanishes in Gibbs expectation as \(L\to\infty\). The first line converges using the bounded Clifford currents and the physical Gauss identity. The Yukawa double commutator is multiplied exactly by \(h_L^2\); finite radial moments dominate its cubic coefficients. This proves (39) directly from bounded physical spectral sums and establishes the cutoff passage behind (42).

No unconditional rank order for \(\mathcal P_6\) or \(\mathfrak m_6\) is asserted here. In particular, \(\sum_\alpha\mathcal R_\alpha^2\) cannot be replaced by a scalar multiple of \(\sum_{I,J,a}(\mathsf A_{IJ}^a)^2\): the latter coefficients are differential operators and their commutators give additional first-order terms.

This note identifies an additional sufficient dynamical target: an order-\(N^2\) sixth transfer moment of the original physical supercharge. The cubic-current lower bound needed to exploit that target is proved above in the actual ordinary Gibbs state. The exact mass source controls transfer moments through order four and does not by itself control order six. The multiplier anticommutator identity and the Matsubara relation do not eliminate the remaining sixth-moment gap. No mass-uniform conclusion, rank comparison, or large-\(N\) limit is asserted.
