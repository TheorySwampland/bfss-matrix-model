# Mesoscopic orbit kinetic estimate

A common isotropic Gaussian on the entire fixed-spectator normal fiber gives an orbit-horizontal kinetic estimate for the actual compact, Gram-normalized state. The estimate includes the full ambient fermion representation and the complete normal-connection drift. Its fermionic part is an operator bound on the whole physical fermion space; neither a fermion projection nor independence from the corner state is required. Combining it with the established geometric half-density estimates retains a corner kinetic coefficient arbitrarily close to one.

The complete [entry](../ENTRY.md), [problem](../input/problem.md), [fixed spectator tube](fixed-spectator-tube.md), [spectator volume control](spectator-volume-control.md), [spectator horizontal Jacobian](spectator-horizontal-jacobian.md), and [normal screen](normal-screen.md) were read. This note supplies the orbit derivative estimate. The cutoff Gram estimate, its corner derivative, and the interacting potential estimate are separate inputs; the theorem below states precisely how they enter.

The complete equations (1)–(26), including the actual normalization in every branch, passed the [independent review](mesoscopic-orbit-kinetic-review.md).

## State and convention

Put \(M=n+q\), \(1\le q\le n\), and \(D=A\oplus B\). Use the real Hilbert–Schmidt metric on Hermitian tuples and anti-Hermitian gauge generators. Let

\[
\mathfrak m=\mathfrak m_{AB}\oplus\mathfrak{su}(q),\qquad
O_DK=([K,D_I])_I,\qquad \Gamma_D=O_D^*O_D.
\tag{1}
\]

Assume uniform bounds \(G_{AB}\ge cI\), \(\Gamma_B\ge gI\), and write \(h=\min(c,g)\). For \(q=1\), omit the spectator Lie algebra and its terms. The tangent space is the orthogonal sum of the flat traceless corner directions and \(O_D\mathfrak m\). The real normal dimension is

\[
d_N=16nq+8(q^2-1)+9.
\tag{2}
\]

All \(d_N\) normal coordinates use one isotropic Gaussian of physical precision \(M\omega\). In particular, the spectator-normal and relative-center coordinates are included with that same precision. Let \(E_0\) be a finite-dimensional source and let \(S_g(A):E_0\to L^2(N_D)\otimes\mathcal F_M\) be isometries, where \(g\) has probability measure. They may include arbitrary corner-fermion and cross-fermion correlations. Their image is contained in total normal oscillator degree at most \(L\); its additional spectator and center oscillators initially have degree zero. The normal frame and flavor rotation preserve this degree statement.

Choose a conjugation-invariant scalar cutoff \(\chi(Y)\), supported in

\[
\max_I\|Y_I\|_{\mathrm{op}}<a,\qquad
a=\frac{\kappa\sqrt h}{24},\qquad 0<\kappa<\frac12,
\tag{3}
\]

with \(0\le\chi\le1\), a fixed inner plateau, and ambient Hilbert–Schmidt Lipschitz constant at most \(C_\chi/a\). The improved reach estimate gives \(\|S_Y\|\le\kappa\) on this support. Smooth invariant cutoffs with slightly separated radii, or their Lipschitz form limits, suffice.

Suppose the actual cutoff Gram operator of every branch satisfies, uniformly in \(g\),

\[
\mathsf G_g(A)=S_g(A)^*\chi^2S_g(A),
\qquad s_0 I\le\mathsf G_g(A)\le I,
\qquad s_0>0.
\tag{4}
\]

For an arbitrary source vector \(v\), define

\[
w_g=\mathsf G_g(A)^{-1/2}v,\qquad
u_g(A,Y)=\chi(Y)S_g(A)w_g.
\tag{5}
\]

Thus \(\|u_g\|^2=\|v\|^2\) in every branch, and hence \(\int\|u_g\|^2dg=\|v\|^2\) exactly, while \(\|w_g\|^2\le s_0^{-1}\|v\|^2\) uniformly in \(g\). Every estimate below concerns these separately normalized isometries (5), with the same cutoff and their actual branch Gram inverses. It remains valid after tensoring the source with any external Hilbert space.

## Actual orbit derivative

Let \(\rho_F\) be the full gauge representation on

\[
\mathcal F_M\simeq
\Lambda\bigl(\mathbb C^8\otimes\mathfrak{sl}_M(\mathbb C)\bigr).
\tag{6}
\]

Pairing the sixteen real Majorana species into eight complex species gives (6) with its full dimension \(2^{8(M^2-1)}\). The infinitesimal gauge action is number conserving, and \(\operatorname{Tr}\operatorname{ad}K=0\), so this identification introduces no normal-ordering scalar charge.

At a block representative, the physical equivariant extension has value \(\rho_F(U)u(A,Y)\) at the simultaneously conjugated normal pair \((UDU^*,UYU^*)\). For an orbit tangent \(\xi=O_DK\), normal parallel transport has ambient derivative \(Y'=-S_Y\xi\). Conjugating back by \(e^{-tK}\) gives

\[
\widehat Y'=-S_Y\xi-[K,Y]=-P_N[K,Y].
\tag{7}
\]

The last equality is the Weingarten identity \(P_T[K,Y]=-S_Y\xi\). Therefore the orbit-horizontal covariant derivative in the fixed block frame is exactly

\[
\boxed{\quad
\mathcal D_{O_DK}u
=\rho_{F*}(K)u-d_Yu\bigl[P_N[K,Y]\bigr].
\quad}
\tag{8}
\]

The second term includes mixing of cross-normal coordinates with spectator-normal and relative-center coordinates. In particular it is not just the cross-fermion or residual spectator charge.

Write \(B_K=P_N\operatorname{ad}(K)|_{N_D}\). It is a real skew-adjoint linear operator. Its coordinate action kills the common isotropic Gaussian exactly, and on normal oscillator polynomials it is the number-preserving second quantization of \(B_K\), up to the irrelevant common sign convention for the coordinate action.

For the cutoff, conjugation invariance gives \(d\chi_Y([K,Y])=0\), so (7) yields

\[
\mathcal D_{O_DK}\chi=-d\chi_Y(S_Y O_DK).
\tag{9}
\]

For an orthonormal orbit tangent frame \(\xi_l=O_D\Gamma_D^{-1/2}e_l\), this is a single functional composed with the shape operator. Consequently

\[
\sum_l|\mathcal D_{\xi_l}\chi|^2
\le\kappa^2|\nabla\chi|^2
\le\frac{C_\chi^2\kappa^2}{a^2}.
\tag{10}
\]

There is no tangent-dimension factor in (10). The same bound holds for all horizontal directions together, since a normal-parallel vector has ambient derivative \(-S_Y\xi\).

## Bosonic angular estimate

For the same frame, the finite-degree normal angular action satisfies

\[
\boxed{\quad
\sum_l\|d\Gamma(B_{\Gamma_D^{-1/2}e_l})z\|^2
\le\frac{2L(L+M-1)}h\|z\|^2,
\qquad \deg z\le L.
\quad}
\tag{11}
\]

Here the Fock realization uses real normal coordinates with their physical Hilbert–Schmidt metric. To prove the bound, embed the normal oscillator Fock space into the oscillator Fock space over the full ambient tuple space \(\operatorname{Herm}_0(M)^9\), with complementary modes in their vacuum only as a comparison device. Second quantization of \(B_K\) is the compression of the full angular generator \(d\Gamma(\operatorname{ad}K)\). The squared norm of a compression cannot exceed the squared norm before projection. Since \(\Gamma_D\ge hI\), extend the generator sum from \(\mathfrak m\) to all of \(\mathfrak{su}(M)\), paying \(h^{-1}\).

In degree \(\ell\), the ambient oscillator representation is contained in \(\ell\) tensor powers of nine copies of the adjoint representation. Every highest weight \(\lambda\) occurring there is a sum of \(\ell\) adjoint weights \(e_i-e_j\) or zero. Hence

\[
\sum_i\lambda_i=0,\qquad
\sum_i|\lambda_i|\le2\ell,\qquad
\sum_i\lambda_i^2\le2\ell^2.
\]

In the trace normalization used here,

\[
C_M(\lambda)=\sum_i\lambda_i^2+
\sum_i(M+1-2i)\lambda_i
\le2\ell(\ell+M-1).
\tag{12}
\]

The degree sectors are orthogonal and invariant under angular generators. Taking their maximum proves (11). This argument does not require a flavor average or any assumption on the color correlations of \(z\).

## Complete fermion estimate

For real trace-orthonormal gauge bases, the following inequalities hold on the entire space (6):

\[
\boxed{\quad
\sum_{t\in AB}\rho_F(t)^2\le576qM^2 I,
\qquad
\sum_{t\in\mathfrak{su}(q)}\rho_F(t)^2\le288qM^2 I.
\quad}
\tag{13}
\]

Here \(\rho_F(t)\) denotes the self-adjoint generator for a Hermitian \(t\); the anti-Hermitian convention in (8) has the same squared norms. The constants are deliberately loose.

Embed (6) into \(\Lambda(\mathbb C^8\otimes M_M(\mathbb C))\) by tensoring the trace fermions with their vacuum. The adjoint gauge action is trivial on those trace modes, so this is an exact invariant embedding. On the enlarged exterior space the gauge generator splits as left minus right matrix action,

\[
\rho_F(t)=L(t)-R(t^{\mathsf T}).
\tag{14}
\]

Each left or right factor is the standard \(U(M)\) action on \(\Lambda(\mathbb C^M\otimes\mathbb C^r)\), with \(r=8M\). Its irreducible polynomial highest weights satisfy
\(r\ge\lambda_1\ge\cdots\ge\lambda_M\ge0\). Indeed every torus weight records color occupations between zero and \(r\), and an irreducible highest weight is itself such a torus weight.

Fix one color index, say \(M\). Under \(U(M-1)\times U(1)\), let \(\mu\) be an interlacing highest weight and \(k=|\lambda|-|\mu|\) the final color occupation. Then \(0\le k\le r\). The sum of squares of all generators connecting that color to the others is the commuting Casimir difference

\[
\mathcal C_{\mathrm{row}}
=C_M(\lambda)-C_{M-1}(\mu)-k^2.
\tag{15}
\]

Set \(\mu_M=0\) and \(\delta_i=\lambda_i-\mu_i\ge0\). Since \(\sum_i\delta_i=k\), direct expansion gives

\[
\begin{aligned}
C_M(\lambda)-C_{M-1}(\mu)
&=\sum_{i=1}^M\delta_i
\bigl(\lambda_i+\mu_i+M+1-2i\bigr)+|\mu|\\
&\le(2r+M)k+Mr
\le2r(r+M).
\end{aligned}
\tag{16}
\]

Thus (15) is bounded by \(2r(r+M)\), uniformly over the entire exterior Fock space. Conjugation proves the same bound for any selected color. Summing it over the \(q\) spectator colors bounds all cross-block generators; additional spectator–spectator generator squares are nonnegative. Apply \(\|(L-R)z\|^2\le2\|Lz\|^2+2\|Rz\|^2\), noting that transposition preserves the cross subspace and its metric. This proves the first bound in (13), because

\[
8qr(r+M)=576qM^2.
\]

For the spectator algebra, each left and right exterior factor is a representation of \(U(q)\) with polynomial highest weights in the rectangle \(0\le\nu_i\le r\). Directly from the Casimir formula,

\[
C_q(\nu)\le qr^2+q^2r=qr(r+q).
\tag{17}
\]

Removing the central generator decreases the Casimir. Applying the same two-term generator inequality to (14) proves the bound \(4qr(r+q)\le288qM^2\), since \(q\le M\). These arguments are inequalities on the enlarged full exterior space before restriction to the trace vacuum; left and right actions need not separately preserve that vacuum subspace.

The orbit inertia is block diagonal between cross and spectator generators. Therefore (13) gives the actual weighted estimate

\[
\boxed{\quad
\sum_l\|\rho_{F*}(\Gamma_D^{-1/2}e_l)z\|^2
\le F_{c,g}\|z\|^2,
\qquad
F_{c,g}=\frac{576qM^2}{c}+\frac{288qM^2}{g}.
\quad}
\tag{18}
\]

For \(q=1\), omit the second term. No selected fermion occupation or corner representation is used in (18).

## Normalized orbit form

Apply (8) to the actual state (5), and separate its fermion term, polynomial angular term, and cutoff derivative by \(\|x+y+z\|^2\le3(\|x\|^2+\|y\|^2+\|z\|^2)\). The scalar cutoff commutes with every fermion operator, so (18) is bounded using the exactly normalized output norm in each branch of (5). For the other two terms, first discard the cutoff using \(0\le\chi\le1\), then use (11), (10), and \(\|w_g\|^2\le s_0^{-1}\|v\|^2\). Integrating these uniform branch estimates proves

\[
\boxed{\quad
\int dg\sum_l\|\mathcal D_{\xi_l}u_g\|_{L^2(N_D)}^2
\le3\left[
F_{c,g}+\frac1{s_0}
\left(\frac{2L(L+M-1)}h+
\frac{C_\chi^2\kappa^2}{a^2}\right)
\right]\|v\|^2.
\quad}
\tag{19}
\]

The inverse Gram has not been differentiated here: the orbit curve keeps \(A\) fixed in the moving block representative. Its corner derivative remains an essential separate part of the corner covariant form. Equation (19) holds on arbitrary correlated source vectors; the direct integral over \(g\) is the Kraus mixture, not a new physical degree of freedom.

The physical orbit kinetic allowance is

\[
\mathcal E_{\mathrm{orb}}
=\frac{3}{2M}\left[
\frac{576qM^2}{c}+\frac{288qM^2}{g}
+\frac1{s_0}\left(
\frac{2L(L+M-1)}h+
\frac{C_\chi^2\kappa^2}{a^2}\right)
\right].
\tag{20}
\]

For the clipped carrier, \(L\le2C_\lambda/n\le64q^2\). In the mesoscopic regime \(q^2\le A_0 n\), one consequently has

\[
\mathcal E_{\mathrm{orb}}
\le C_{A_0,s_0,C_\chi}
\left(\frac{Mq}{c}+\frac{Mq}{g}
+\frac{q^2}{h}+\frac1{Mh}\right).
\tag{21}
\]

For \(c,h\gtrsim\Lambda^2q/n\) and \(g\gtrsim\Lambda^2\), this is at most \(C_{A_0,s_0,C_\chi}n^2/\Lambda^2\). It is therefore compatible with a normalized error tending to zero as \(\Lambda\to\infty\). The sharper bosonic contribution itself is \(O_{A_0}(nq/\Lambda^2)\).

## Geometric kinetic assembly

Let \(f(A)=\det_{\mathbb C}G(A)\) be the base-volume density and \(J(D,Y)=\det(I-S_Y)\). The physical singlet extension of the mixture uses the wavefunctions

\[
\Psi_g\bigl(U(D+Y)U^*\bigr)
=J(D,Y)^{-1/2}f(A)^{-1/2}\rho_F(U)u_g(A,Y),
\tag{22}
\]

with the fixed constant Haar normalization understood. Residual equivariance is the input condition ensuring that (22) is well defined on the associated bundle. Let \(q_A^{\mathrm{cov}}[u]\) be the flat corner covariant form of (5), including its moving normal frame, cutoff, and Gram inverse, with coefficient \(1/(2M)\). Let \(q_N[u]\) be its flat vertical form with the same physical coefficient. Put

\[
R_{AB}=\operatorname{Tr}_{\mathbb C}G^{-1},\qquad
\mathcal R=2R_{AB}+\operatorname{Tr}_{\mathfrak{su}(q)}\Gamma_B^{-1},\qquad
p_{\kappa,\delta}=\frac{1+\delta}{(1-\kappa)^2}.
\tag{23}
\]

The reviewed base-density identity is valid for the metric-compatible corner connection and bounds its scalar allowance by \(5R_{AB}\). The reviewed vertical Jacobian identity contributes at most \(72\mathcal R\). The reviewed horizontal Jacobian estimate, with its Young parameter \(\delta>0\), contributes at most \(288(1+\delta^{-1})(1-\kappa)^{-2}\mathcal R\). Hence the complete physical kinetic form satisfies

\[
\boxed{\quad
T_M[\Psi]
\le q_N[u]+p_{\kappa,\delta}
\left(q_A^{\mathrm{cov}}[u]+\int
(\mathcal E_{\mathrm{orb}}+5R_{AB})|v(A)|^2\,dA\right)
+\left(72+\frac{288(1+\delta^{-1})}{(1-\kappa)^2}\right)
\int\mathcal R(A)|v(A)|^2\,dA.
\quad}
\tag{24}
\]

All displayed forms include the same \(g\)-mixture and the same flat corner measure. If a separately proved corner estimate on (5) is

\[
q_A^{\mathrm{cov}}[u]\le(1+\eta)\,T_A^{(M)}[v]+E_A,
\tag{25}
\]

then its coefficient in the full physical kinetic form is exactly bounded by

\[
\frac{(1+\delta)(1+\eta)}{(1-\kappa)^2},
\tag{26}
\]

which tends to one with \(\kappa,\delta,\eta\to0\). Relative to the rank-\(n\) kinetic form, there is the additional favorable factor \(n/M\). The geometric scalar allowances have normalized size \(O((1+\delta+\delta^{-1})\Lambda^{-2})\) in the preceding expander regime. Thus one can send \(\delta\to0\) while keeping these scalar allowances small whenever \(\delta\Lambda^2\to\infty\); the cutoff localization and corner derivative errors must also be controlled on their own scales.

The identities first hold on compact smooth sections inside the injective tube. The finite-dimensional fiber bounds, cutoff Lipschitz estimates, and the reviewed half-density form bounds extend them by the corresponding Dirichlet closure. No boundary value is inferred solely from a positive Jacobian. Equation (24) settles the orbit, full fermion, and scalar geometric parts of this same-state kinetic comparison. A complete recovery theorem still requires (4), the actual corner estimate (25), the vertical localization estimate, and the potential estimate on this identical state.
