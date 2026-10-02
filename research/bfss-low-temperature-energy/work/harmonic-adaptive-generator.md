# Harmonic adaptive generator

The original clipped screen obeys a pair-annihilation identity that removes the mean-Hermitian color hypothesis from the adaptive quadratic-generator bound. Only the mean anti-Hermitian color family needs a directional bound. The exact vacuum term remains explicit. The result applies before the squeeze, after the common flavor average, and permits arbitrary correlations with the retained corner and the physical fermions.

The complete [entry](../ENTRY.md), [adaptive quadratic generator](adaptive-quadratic-generator.md), [normal screen moment](normal-screen.md), and [adaptive partial screen](radial-screen-control.md) were read. This note sharpens the first source on the particular harmonic carrier of the last source. It does not establish the coefficient bounds for a globally chosen adaptive frame or a complete physical recovery map.

All twenty-two equations pass the complete [independent review](harmonic-adaptive-generator-review.md), including the mixed-Casimir refinement and the local gauge convention.

## Hypothesis

Let \(\mathcal H=\mathbb C^n\otimes\mathbb C^r\), \(2\le r\le n\), and use two independent boson families \(a_{if},b_{if}\). The common flavor action and its average are
\[
\mathcal U(g)=\Gamma_{\mathrm s}(1_n\otimes g)_a
\otimes\Gamma_{\mathrm s}(1_n\otimes\overline g)_b,
\qquad
\mathcal T_r(\rho)=\int_{U(r)}\mathcal U(g)\rho\mathcal U(g)^*\,dg.
\tag{1}
\]
Work in fixed color Schur sectors \(\alpha,\beta\), and put
\[
\ell=|\alpha|+|\beta|,\qquad
C=c_\alpha+c_\beta,\qquad
c_\alpha=\sum_i\alpha_i(\alpha_i+n+1-2i).
\tag{2}
\]
Let \(\mathcal E\) be any subspace of those sectors satisfying
\[
Q_{ij}\psi=0,\qquad Q_{ij}=\sum_{f=1}^r a_{if}b_{jf},
\qquad 1\le i,j\le n,\quad \psi\in\mathcal E.
\tag{3}
\]
The external Hilbert space is arbitrary and all operators below act identically on it. The inequality means a quadratic-form bound on \(\mathcal E\) after averaging, even if \(\mathcal E\) itself was chosen by coupling its bosonic factor to that external space.

For complex matrices \(J_j\) indexed by real parameter directions, assume only
\[
\sum_jJ_j^*J_j\le a1,\qquad
\sum_jJ_jJ_j^*\le a1.
\tag{4}
\]
Define
\[
S_j=\frac{J_j+J_j^*}{2},\qquad
K_j=\frac{J_j-J_j^*}{2},\qquad
A_j=\frac1r\operatorname{Tr}_{\mathrm F}(iK_j),\qquad
D=\sum_j\operatorname{Tr}S_j^2.
\tag{5}
\]
The only mean-color hypothesis is
\[
\left\|\sum_jx_jA_j\right\|_{\mathrm{HS}}^2
\le b_K\sum_jx_j^2
\quad\text{for every real family }(x_j).
\tag{6}
\]
There is no corresponding assumption on \(r^{-1}\operatorname{Tr}_{\mathrm F}S_j\), and no directional Hilbert–Schmidt bound on the full matrices \(J_j\) is required.

Use the anti-self-adjoint coordinate generator from the quadratic-generator source,
\[
\begin{aligned}
\mathsf D(J)
&=\operatorname{Re}\operatorname{Tr}J
+(Jz)\cdot\partial_z+(\overline J\,\overline z)\cdot\partial_{\overline z}\\
&=-d\Gamma_a(K)+d\Gamma_b(K^{\mathsf T})
+\mathsf P(S^{\mathsf T})-\mathsf P(S^{\mathsf T})^*,
\qquad
\mathsf P(H)=a^{\mathsf T}Hb.
\end{aligned}
\tag{7}
\]

## Bound

Under (1)–(6), the following compressed quadratic-form inequality holds:
\[
\boxed{
\mathcal T_r^*\left(\sum_j\mathsf D(J_j)^*\mathsf D(J_j)\right)
\le D+3a\ell+2b_KC
+\frac{3raC+2ran\ell+2a\ell}{r^2-1}
\quad\text{on }\mathcal E.
}
\tag{8}
\]
If in addition the mixed color Casimir is scalar \(c_\mu\) on \(\mathcal E\), the term \(2b_KC\) in (8) can be replaced by \(b_Kc_\mu\). Here the mixed color generator is
\[
\mathsf T(H)=d\Gamma_a(H\otimes1_r)
-d\Gamma_b(H^{\mathsf T}\otimes1_r),\qquad
\sum_{u=1}^{n^2}\mathsf T(t_u)^2=c_\mu1,
\tag{9}
\]
for any trace-orthonormal Hermitian color basis \((t_u)\).

If both partitions have at most \(r\) rows and \(r\le n/4\), then
\[
\boxed{
\begin{aligned}
\mathcal T_r^*\left(\sum_j\mathsf D(J_j)^*\mathsf D(J_j)\right)
&\le D+2b_KC+12\frac arC,\\
\mathcal T_r^*\left(\sum_j\mathsf D(J_j)^*\mathsf D(J_j)\right)
&\le D+b_Kc_\mu+12\frac arC
\quad\text{under (9)}.
\end{aligned}
}
\tag{10}
\]
For the actual clipped bosonic Cartan component, \(c_\mu=C\le C_\lambda\), so its second bound is \(D+(b_K+12a/r)C_\lambda\). This remains valid after coupling to the fixed fermionic carrier and the retained corner. No average over color is made.

## Pair proof

The common flavor action fixes \(Q_{ij}\): the coefficient in its transformed flavor sum is \(\sum_f g_{hf}\overline g_{kf}=\delta_{hk}\), with the same conclusion under the alternative convention for annihilator conjugation. Thus (3) holds on every \(\mathcal U(g)\mathcal E\). In particular
\[
\mathsf P(B\otimes1_r)\psi
=\sum_{i,j}B_{ij}Q_{ij}\psi=0
\quad\text{for every complex color matrix }B.
\tag{11}
\]
This includes the transpose of any mean Hermitian color coefficient. The first identity in equation (7) of the partial-screen source proves (3) for its carrier: the two orientations start on disjoint flavor sets, and their subsequent common flavor rotation preserves (3).

Let \(H_j=H_j^*\) satisfy \(\sum_jH_j^2\le a1\), and expand
\[
H_j=B_j\otimes1_r+\sum_{v>0}C_{jv}\otimes f_v,\qquad
B_j=\frac1r\operatorname{Tr}_{\mathrm F}H_j,\qquad
\sum_{j,v>0}C_{jv}^2\le ra1_n,
\tag{12}
\]
where the \(f_v\) form a trace-orthonormal traceless Hermitian flavor basis. Equation (11) kills the mean pair annihilator before averaging. The conjugate Haar covariance gives, on \(\mathcal E\),
\[
\begin{aligned}
\mathcal T_r^*\left(\sum_j\mathsf P(H_j)^*\mathsf P(H_j)\right)
&=\frac1{r^2-1}
\left[
\mathcal A-\frac1r\sum_{j,v>0}
\mathsf P(C_{jv}\otimes1_r)^*
\mathsf P(C_{jv}\otimes1_r)
\right]\\
&=\frac{\mathcal A}{r^2-1}
\le\frac{ra}{2(r^2-1)}C.
\end{aligned}
\tag{13}
\]
The equalities are compressed form equalities on \(\mathcal E\). The last estimate does not depend on (6). To see it directly, the color contraction \(\mathcal A\) has the coefficient matrix
\[
F_{uv}=\operatorname{Tr}\bigl(t_u^{\mathsf T}\Psi(t_v)\bigr),
\qquad
\Psi(X)=\sum_{j,v>0}C_{jv}XC_{jv}.
\]
The completely positive self-adjoint map \(\Psi\) has Schatten-one and Schatten-infinity norms at most \(ra\), by (12), hence Hilbert–Schmidt norm at most \(ra\). Transposition preserves that norm. Cauchy applied to the two commuting color-generator families therefore gives
\(\mathcal A\le ra\sqrt{c_\alpha c_\beta}\le raC/2\), as a form bound on the original fixed sectors. This argument allows arbitrary correlations between them.

Normal ordering gives
\[
[\mathsf P(H),\mathsf P(H)^*]
=\operatorname{Tr}(HH^*)
+d\Gamma_a((HH^*)^{\mathsf T})
+d\Gamma_b(H^*H).
\tag{14}
\]
For a Hermitian family with square sum at most \(a1\), the summed one-body contribution is at most \(a\ell\). Pair creation and pair annihilation land in different bidegrees. Applying (13)–(14) to \(H_j=S_j^{\mathsf T}\) thus yields
\[
\mathcal T_r^*\left(
\sum_j(\mathsf P(S_j^{\mathsf T})-\mathsf P(S_j^{\mathsf T})^*)^*
(\mathsf P(S_j^{\mathsf T})-\mathsf P(S_j^{\mathsf T})^*)
\right)
\le D+a\ell+\frac{ra}{r^2-1}C.
\tag{15}
\]
The trace term \(D\) is exact. Although the mean-Hermitian directional hypothesis has disappeared, the Hermitian coefficients still contribute to \(D\) and to the row/column bound (4).

## Number proof

The square identity
\[
\sum_j\bigl(S_j^2+(iK_j)^2\bigr)
=\frac12\sum_j(J_jJ_j^*+J_j^*J_j)\le a1
\tag{16}
\]
allows the preceding pair estimate and the number estimate of the normal-screen source. Applying the latter to the two orientations, with the squared triangle inequality between them, gives
\[
\mathcal T_r^*\left(
\sum_j[-d\Gamma_a(K_j)+d\Gamma_b(K_j^{\mathsf T})]^*
[-d\Gamma_a(K_j)+d\Gamma_b(K_j^{\mathsf T})]\right)
\le 2b_KC+2a\ell
+\frac{2ra(C+n\ell)+2a\ell}{r^2-1}.
\tag{17}
\]
Its mean term can also be treated jointly. Since \(iK_j\) is Hermitian, the mean part of the number generator in (7) is \(i\mathsf T(A_j)\). Condition (6) bounds its square sum by \(b_K\sum_u\mathsf T(t_u)^2\). The flavor mean of the remaining number generator is zero, so its cross term with this mean part vanishes after averaging. The traceless contribution has exactly the non-\(b_K\) terms in (17). Thus (9) replaces \(2b_KC\) by \(b_Kc_\mu\) without changing those other terms.

The number term and the two pair terms have mutually orthogonal output bidegrees. Adding (15) and (17) proves (8) and its mixed-Casimir refinement. For the row range of (10), the Schur formula gives \(C\ge n\ell/2\), and
\[
\begin{aligned}
3a\ell+\frac{3raC+2ran\ell+2a\ell}{r^2-1}
&\le \frac{6a}{n}C
+aC\frac{7r+4/n}{r^2-1}\\
&\le\left(\frac32+\frac{28}3+\frac13\right)\frac arC
\le12\frac arC.
\end{aligned}
\tag{18}
\]
Here \(n\ge4r\) and \(r\ge2\) were used separately. The clipped carrier has positive and negative partitions on disjoint ends of its signed highest weight \(\mu\), so the signed Casimir formula gives \(c_\mu=c_\alpha+c_\beta=C\). Their row counts are at most \(4q\); in the eight-direction realization \(r=8q\). The stronger sufficient rank restriction \(8q\le n/4\) used in the normal-screen source therefore supplies (10).

## Local gauge

The improvement isolates the coefficient that a passive color gauge would need to control. For a smooth unitary \(O(x)=u(x)\otimes1_r\), define the coordinate pullback \(U_O\phi(z)=\phi(Oz)\). It preserves (3), each of the fixed Schur sectors, and their mixed color Casimir, and commutes with the common flavor action. If an isometry has pulled-back derivative \(\mathsf D(J_j)\), composing it on the input with \(U_O\) gives
\[
J_j'=O J_jO^{-1}+(\partial_jO)O^{-1}.
\tag{19}
\]
This sign and order follow by conjugating the coordinate vector field in (7); coordinate pullbacks act in the reverse order of their matrices.

At one parameter point \(x_0\), put
\[
\overline K_j=\frac1r\operatorname{Tr}_{\mathrm F}K_j,\qquad
u(x_0)=1_n,\qquad
\partial_ju(x_0)=-\overline K_j.
\tag{20}
\]
Any finite collection of these anti-Hermitian first derivatives is realized by a smooth unitary map, for example the exponential of their linear coordinate polynomial. At \(x_0\), the new mean skew family vanishes and \(S_j'=S_j\), so \(D'=D\). The normalized partial trace is a unital completely positive map; its Schwarz inequality and (16) imply \(\sum_j\overline K_j^*\overline K_j\le a1_n\), and the analogous reversed square sum. The two square sums of \(J_j'=J_j-\overline K_j\otimes1_r\) are consequently at most \(4a1\). Under the row range of (10), that formula gives the pointwise corollary
\[
\mathcal T_r^*\left(\sum_j\mathsf D(J_j')^*\mathsf D(J_j')\right)
\le D+48\frac arC
\quad\text{at }x_0.
\tag{21}
\]
The constant does not involve a mean-Hermitian directional bound. If this gauge is inserted before a squeeze, it preserves its vacuum and hence its Gaussian covariance.

This is a bound for the corrected generator, not a reduction of the derivative energy of a fixed physical section by a change of basis. A simultaneous inverse change of its input section leaves that physical section unchanged and transfers the connection term to the input derivative. Components of the isometry derivative outside its image also require their own estimate.

Simultaneously eliminating the mean skew family on an open set would require
\[
\partial_ju=-u\overline K_j,\qquad
\partial_j\overline K_k-\partial_k\overline K_j
-[\overline K_j,\overline K_k]=0.
\tag{22}
\]
The second condition follows by commuting the derivatives in the first, with the pullback convention of (19). It need not hold. A globally useful gauge instead needs a quantitative remainder bound when this curvature is nonzero, as well as the required color equivariance and control of its other derivatives. None is supplied by a choice of first derivatives at one point.

The [expander derivative obstruction](adaptive-expander-derivative-obstruction.md) obtains its divergent lower bound from the passive mean \(K\), on precisely a flavor-averaged clipped harmonic carrier. Thus (8) does not invalidate that obstruction for its prescribed frame. It establishes that a modified carrier connection aimed at its passive term does not also need an independent mean-\(S\) estimate. The row/column and exact vacuum terms, and a global connection argument, remain necessary.

## Domain

All identities hold first on the finite oscillator core. The fixed bidegree sectors are finite dimensional in their bosonic factors, and (3) is a closed kernel condition there. The inequalities therefore extend by tensoring with any external Hilbert space, to mixed states, and to the relevant sector closures. They apply pointwise to measurable parameter-dependent coefficient families with their stated bounds; integration requires the usual finite-form hypotheses. For a varying input section, its own derivative remains in the product rule and must be estimated separately.

The result concerns the original carrier on which the pullback acts. It never applies a fixed-degree or harmonic condition to the squeezed output. It proves no tube support, physical singlet recovery, full Hamiltonian comparison, rank limit, or low-temperature coefficient.
