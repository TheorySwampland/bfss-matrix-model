# Normal bundle curvature

The natural orthogonal connection of the physical normal bundle has a slow-Clifford curvature contraction bounded linearly by the reference fast boson number. On a block pair of ranks \(n_p,n_q\), the coefficient is at most \(18(n_p+n_q)/(Ng_{pq}^2)\). There is no scalar vacuum term. The bound follows from a factorization through the offblock gauge map and the known Clifford-adjoint/fundamental coupling estimate; it does not bound the square of an all-level connection.

The [entry](../ENTRY.md), [input authority](../input/README.md), and [question](../input/21-bfss-low-temperature-energy.md) were read in full. The Markdown style skill was applied. Inputs are the natural normal connection in [moving normal slice density](moving-normal-slice-density.md), its fixed-frame construction in [normal vacuum transport](normal-vacuum-transport.md), and the one-flavor fundamental coupling in [offblock Yukawa square](offblock-yukawa-square.md#one-real-spin-flavor). This is a new deduction without independent review. It concerns the natural orthogonal normal connection; the additional normal-momentum and fermionic-charge terms in the complete modified slow momentum remain separate.

## Normal curvature

Fix a partition of a rank-\(n\) color space into blocks of ranks \(n_p\), with ambient kinetic normalization \(N\ge n\). Let \(\mathfrak k\) be the traceless block-diagonal Hermitian color space, including its block-scalar center, and let \(\mathfrak m\) be its offblock complement. Put

\[
\Delta=\dim_{\mathbb R}\mathfrak m
=2\sum_{p<q}n_pn_q.
\tag{1}
\]

Use the real compact bracket. For a block-diagonal background \(b\), define

\[
G=G_b:\mathfrak m\longrightarrow\mathfrak m^9,
\qquad M=G^*G\succ0,
\qquad
P=I-GM^{-1}G^*,
\qquad \mathcal H_b=\operatorname{ran}P.
\tag{2}
\]

The natural normal connection is \(\nabla^{\mathcal H}=P\,d\). Write \(\mu=(I,h)\) for a trace-orthonormal slow coordinate, where \(h\in\mathfrak k\), and set \(G_\mu=\partial_\mu G\). The map \(G_\mu\) has only spatial row \(I\), in which it acts by the skew-adjoint infinitesimal color representation of \(h\) on \(\mathfrak m\).

The curvature on the normal one-particle space is

\[
\boxed{
R_{\mu\nu}
=P[\partial_\mu P,\partial_\nu P]P
=P G_\mu M^{-1}G_\nu^*P
-P G_\nu M^{-1}G_\mu^*P.
}
\tag{3}
\]

To verify (3), differentiate the orthogonal projection:

\[
\partial_\mu P
=-P G_\mu M^{-1}G^*
-GM^{-1}G_\mu^*P.
\tag{4}
\]

Only the cross product between its two offdiagonal blocks survives in \(P(\partial_\mu P)(\partial_\nu P)P\), and \(M^{-1}G^*GM^{-1}=M^{-1}\). No derivatives of \(M^{-1}\) remain in the curvature formula.

All maps in (2)–(4) preserve the real block-pair subspaces. On the pair \(pq\), assume

\[
M_{pq}\succeq g_{pq}^2I,
\qquad g=\min_{p<q}g_{pq}>0.
\tag{5}
\]

For a chart theorem the \(g_{pq}\) may be any uniform lower bounds. At one fixed point they may be its actual pair inertia gaps.

## Slow Clifford contraction

For a fixed supercharge index \(\alpha\), let

\[
t_{\alpha,Ih}
=\sum_{\beta=1}^{16}\Gamma^I_{\alpha\beta}\psi_\beta^h.
\tag{6}
\]

The nine spin vectors \((\Gamma^I_{\alpha\beta})_\beta\) are orthonormal: for \(I\ne J\), \(\Gamma^I\Gamma^J\) is real antisymmetric and has zero diagonal. Hence

\[
\{t_{\alpha\mu},t_{\alpha\nu}\}=\delta_{\mu\nu}I.
\tag{7}
\]

The slow Clifford operators commute with all numerical maps on the normal coefficient space. Define, on the slow Clifford module tensored with the normal one-particle space,

\[
\begin{aligned}
S_\alpha
&=\sum_\mu t_{\alpha\mu}\otimes P G_\mu M^{-1/2},\\
\mathcal K_\alpha
&=\sum_{\mu,\nu}
 t_{\alpha\mu}t_{\alpha\nu}\otimes R_{\mu\nu},\\
\mathcal R
&=\sum_\mu P G_\mu M^{-1}G_\mu^*P.
\end{aligned}
\tag{8}
\]

Here \(S_\alpha\) maps the slow Clifford module tensored with \(\mathfrak m\) into its tensor product with \(\mathcal H_b\). Equations (3) and (7) give the exact factorization

\[
\boxed{
\mathcal K_\alpha=2S_\alpha S_\alpha^*-I\otimes\mathcal R.
}
\tag{9}
\]

Indeed, exchanging \(\mu,\nu\) in the second term of (3) changes \(t_\mu t_\nu\) to \(\delta_{\mu\nu}-t_\mu t_\nu\). In particular \(\mathcal K_\alpha\) is Hermitian, and

\[
-I\otimes\mathcal R\preceq\mathcal K_\alpha
\preceq2S_\alpha S_\alpha^*.
\tag{10}
\]

## Pairwise Dirac estimate

Complexifying a real offblock pair gives a fundamental-antifundamental module and its conjugate. It is enough to estimate one orientation,

\[
E_{pq}=\operatorname{Hom}(\mathbb C^{n_q},\mathbb C^{n_p}).
\tag{11}
\]

Replace its skew-adjoint color generators by the corresponding Hermitian generators \(\rho_{pq}(h)\); this changes no norm. For fixed \(I,\alpha\), define

\[
J_{\alpha I,pq}
=\sum_{h\in\mathfrak k}
 t_{\alpha,Ih}\otimes\rho_{pq}(h).
\tag{12}
\]

The restriction to each semisimple block is a one-flavor Clifford-adjoint/fundamental Dirac operator. For \(r\ge1\), with Majoranas \(\chi_a\), fundamental or antifundamental generators \(T_a\), and \(q_a=-(i/2)f^{abc}\chi_b\chi_c\), its square is

\[
\left(\sum_a\chi_a\otimes T_a\right)^2
=\frac12\left(r-\frac1r\right)I
-\sum_a q_a\otimes T_a.
\tag{13}
\]

The accepted one-flavor coupling bound is
\(\|\sum_aq_a\otimes T_a\|\le3(r-1)/2\). Thus the right side of (13) is at most
\(2r-3/2-1/(2r)\). At \(r=1\), both sides vanish.

The \(p\)-block, \(q\)-block, and central Clifford pieces in (12) anticommute, because their Majorana spaces are orthogonal and their color representations commute. The central charge of \(E_{pq}\) has squared norm
\(1/n_p+1/n_q\) in the trace metric. Combining these three squares gives

\[
\boxed{
\|J_{\alpha I,pq}\|^2
\le2(n_p+n_q)-3.
}
\tag{14}
\]

For the central norm, a block-scalar matrix has entries \(x_pI_{n_p}\), trace metric \(\sum_pn_px_p^2\), and charge \(x_p-x_q\) on \(E_{pq}\). The metric-dual vector has entries \(1/n_p,-1/n_q\); it is already traceless, proving the stated norm.

Before the factors \(P\) and \(M^{-1/2}\), the map in (8) is the column of nine operators (12), up to an immaterial factor \(i\). Projection decreases its norm. Therefore

\[
\|S_{\alpha,pq}\|^2
\le\frac{9[2(n_p+n_q)-3]}{g_{pq}^2}.
\tag{15}
\]

The scalar restricted color Casimir is exactly

\[
\sum_{h\in\mathfrak k}\rho_{pq}(h)^2
=(n_p+n_q)I.
\tag{16}
\]

Its two semisimple contributions are \(n_p-1/n_p\) and \(n_q-1/n_q\), and the center supplies their missing inverse-rank terms. Hence

\[
0\preceq\mathcal R_{pq}
\preceq\frac{n_p+n_q}{g_{pq}^2}I.
\tag{17}
\]

Since \(n_p+n_q\ge2\), equations (10), (15), and (17) prove

\[
\boxed{
\|\mathcal K_{\alpha,pq}\|
\le\frac{18[2(n_p+n_q)-3]}{g_{pq}^2}
\le\frac{36(n_p+n_q)}{g_{pq}^2}.
}
\tag{18}
\]

The same estimate holds on the conjugate orientation. It therefore bounds the actual complexified real normal one-particle space. No slow dimension factor and no additional rank-defect factor have been introduced.

## Bosonic lift and square identity

Identify the real normal planes with fixed reference planes by pairwise orthogonal frames. On each pair choose any fixed scalar reference oscillator frequency and the inherited mass \(N\). Let \(N_{0,{m b},pq}\) count its real bosonic oscillator excitations; there are \(16n_pn_q\) such modes in the pair. Orthogonal frame rotations preserve this number.

In a frame with connection matrix \(\omega_\mu\), the natural horizontal derivative on wavefunctions is

\[
D_\mu=\partial_\mu+d\Gamma(\omega_\mu),
\qquad
[D_\mu,D_\nu]=d\Gamma(R_{\mu\nu}),
\qquad
\pi_\mu=-iD_\mu.
\tag{19}
\]

The sign in (19) corresponds to horizontal coordinate motion \(dy=-\omega_\mu y\,db^\mu\):
\(d\Gamma(\omega_\mu)=-(\omega_\mu y)\cdot\partial_y\). The infinitesimal generator has no scalar term because \(\omega_\mu\) is real skew symmetric.

On compact smooth base functions with finite oscillator occupation, the covariant kinetic supercharge satisfies

\[
\boxed{
\left(N^{-1/2}\sum_\mu t_{\alpha\mu}\pi_\mu\right)^2
=\frac1{2N}\sum_\mu\pi_\mu^2+\mathcal C_\alpha,
\qquad
\mathcal C_\alpha
=-\frac1{2N}\sum_{\mu,\nu}
 t_{\alpha\mu}t_{\alpha\nu}\,d\Gamma(R_{\mu\nu}).
}
\tag{20}
\]

This is precisely \(-(2N)^{-1}d\Gamma(\mathcal K_\alpha)\), with its slow Clifford coefficients retained. The identity uses (7), \([\pi_\mu,\pi_\nu]=-d\Gamma(R_{\mu\nu})\), and commutation of the natural bosonic connection with the slow Clifford matrices.

Second quantization preserves the order estimate (18), even though its coefficients act on the slow Clifford module. To see this directly, for a positive operator-valued one-particle matrix \(A\), factor \(A=C^*C\). Then
\(\sum_{i,j}a_i^\dagger A_{ij}a_j=\sum_k(\sum_jC_{kj}a_j)^*(\sum_jC_{kj}a_j)\succeq0\).
The boson operators commute with the coefficient algebra. Consequently

\[
\boxed{
|\mathcal C_\alpha|\preceq\mathcal W,
\qquad
\mathcal W
=\frac{18}{N}\sum_{p<q}
\frac{n_p+n_q}{g_{pq}^2}N_{0,{\rm b},pq}.
}
\tag{21}
\]

The two-sided order bound obtained by lifting (18) implies the displayed absolute-value bound because \(\mathcal C_\alpha\) preserves each pair number and therefore commutes with \(\mathcal W\). The same bound holds for the average over the sixteen supercharge indices. It holds on the full slow fermion module and every fast bosonic occupation sector, before imposing the residual gauge constraint. All operators are equivariant, so it also holds on a compatible joint physical restriction. The reference bosonic vacuum is annihilated by \(\mathcal C_\alpha\).

For the fixed positive auxiliary energy

\[
R_{0,\rm b}=\sum_{p<q}g_{pq}N_{0,{\rm b},pq},
\]

(21) implies the simpler relative bound

\[
\boxed{
-\frac{18n}{Ng^3}R_{0,\rm b}
\preceq\mathcal C_\alpha
\preceq\frac{18n}{Ng^3}R_{0,\rm b}.
}
\tag{22}
\]

This is a curvature bound relative to occupation energy. It does not assert that the connection square is bounded linearly by that energy.

## Actual frozen excitation and thermal consequence

For comparison with the actual frozen quadratic operator, assume the small relative block tube of [normal quadratic heat envelope](normal-quadratic-heat-envelope.md), with \(\varepsilon\le1/320\). In its scalar-center reference frame, each bosonic squeeze satisfies \(\sinh|s_j|\le2\varepsilon\). Write \(N_{{\rm b},pq}^{\rm inst}\) for the actual bosonic excitation number and \(K_{{\rm b},pq}\) for its positive excitation energy, whose frequencies are at least \(\omega_{pq,*}>0\). The relation between the two annihilators and the vector inequality \(\|u+v\|^2\le2\|u\|^2+2\|v\|^2\) give the form bound

\[
\boxed{
N_{0,{\rm b},pq}
\preceq2(1+8\varepsilon^2)N_{{\rm b},pq}^{\rm inst}
+8\varepsilon^2(16n_pn_q)I,
\qquad
N_{{\rm b},pq}^{\rm inst}\preceq\omega_{pq,*}^{-1}K_{{\rm b},pq}.
}
\tag{23}
\]

Number-preserving orthogonal diagonalization does not change this estimate. Combining (21) and (23) yields a genuine pointwise form comparison with the actual positive bosonic excitation, without any assumption on a state. Since \(g_{pq}\) and \(\omega_{pq,*}\) are both comparable to the scalar pair separation in this tube, it has the coarse form

\[
\boxed{
-\left(C\frac{n}{Ng^3}K_{\rm b}
+C\varepsilon^2\frac{n\Delta}{Ng^2}I\right)
\preceq\mathcal C_\alpha
\preceq
C\frac{n}{Ng^3}K_{\rm b}
+C\varepsilon^2\frac{n\Delta}{Ng^2}I.
}
\tag{24}
\]

Here a harmless universal comparison factor is absorbed into \(C\). The scalar term comes only from comparing the fixed and actual oscillator vacua. It is absent in (21).

There is also a useful frozen auxiliary expectation. In the normalized bosonic reference state proportional to \(z^{-N_{0,\rm b}}\), with \(z>1\),

\[
\langle N_{0,{\rm b},pq}\rangle_0
=\frac{16n_pn_q}{z-1}.
\]

Applying the partial expectation to (21) gives the operator estimate on all slow fermions

\[
\boxed{
0\preceq\langle|\mathcal C_\alpha|\rangle_0
\preceq\mathcal E_0 I,
\qquad
\mathcal E_0
=\frac{288}{N(z-1)}
\sum_{p<q}\frac{n_pn_q(n_p+n_q)}{g_{pq}^2}
\le\frac{144n\Delta}{Ng^2(z-1)}.
}
\tag{25}
\]

The same scalar is the expectation of the positive majorant \(\mathcal W\). The signed expectation \(\langle\mathcal C_\alpha\rangle_0\) is actually zero, because every real skew curvature matrix has zero trace and the reference covariance is scalar within each pair. These are reference auxiliary expectations, not estimates in the actual coupled Gibbs state. The scalar factor multiplying \(z^{-N_0}\) in a common thermal envelope cancels on normalization.

## Transfer boundary

Equation (20) is the exact kinetic-supercharge square for the natural orthogonal normal connection, and (21) gives its all-level linear occupation control. Adding the original slow superpotential requires its own complete covariant-square identity. A connection-uniform weighted slow heat estimate still needs a suitable induction or operator comparison; no generic heat domination is inferred here.

The actual modified slow momentum in [moving normal slice density](moving-normal-slice-density.md), equation (11d), also contains \(\mathsf K C^*p_Y\) and \(\mathsf K M^{-1/2}G_F^{\mathfrak m}\). Its first additional term is a nonlinear normal vector field, and its second couples the full fermion charge. They need not preserve the reference number or commute with the slow Clifford coefficients. Equations (20)–(25) do not include these extra terms. The result supplies the natural-curvature component of that remaining calculation.
