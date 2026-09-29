# Adaptive partial screen

This derivation constructs a screen that is a singlet under the corner \(SU(n)\) and the relative block \(U(1)\), using the actual cross bosons and cross fermions of rank \(M=n+q\). It proves the representation, entropy, adaptive oscillator, derivative, and cross-coordinate quartic estimates below. It does **not** impose the added-color \(SU(q)\) Gauss constraint or the full \(SU(M)\) Gauss constraint. The complete BFSS Yukawa and spectator-block comparison is outside this source. Thus this is not yet a variational state for the prescribed physical trace.

The [entry](../ENTRY.md) was read in full. The input charge estimates are those of [screening-control.md](screening-control.md); the position support comes from [radial-core-reduction.md](radial-core-reduction.md). No canonical result is modified.

## Representation

Use integral, decreasing, zero-sum coordinates \(\lambda_i\) for a center-neutral \(SU(n)\) highest weight. Write
\[
C_\lambda=\sum_i\lambda_i^2+\sum_i(n+1-2i)\lambda_i,
\qquad
\ell_\lambda=\frac12\sum_i|\lambda_i|.
\tag{1}
\]
The normalization has \(C_{\rm ad}=2n\). Since
\[
\sum_i(n+1-2i)\lambda_i=\sum_{i<j}(\lambda_i-\lambda_j),
\]
the cross-pair sum at any cut \(h\) is
\[
\sum_{i\le h<j}(\lambda_i-\lambda_j)
=n\sum_{i\le h}\lambda_i.
\tag{2}
\]
All omitted pair differences are nonnegative. Consequently \(C_\lambda\ge n\ell_\lambda\), and, whenever \(\lambda_h>0\),
\[
C_\lambda\ge nh\lambda_h.
\tag{3}
\]
There is the analogous negative-tail estimate.

Fix \(R>0\), assume \(9q\le n\), and choose
\[
q\ge\left\lceil\sqrt{\frac{R}{32n}}\right\rceil,\qquad
r=9q,\qquad s=8q.
\tag{4}
\]
For \(C_\lambda\le R\), (3) implies \(\lambda_{4q+1}\le s\) and \(-\lambda_{n-4q}\le s\). Indeed a violation would give
\(C_\lambda\ge n(4q+1)(8q+1)>32nq^2\ge R\).

Split the signed weight into
\[
\mu_i=\operatorname{sgn}(\lambda_i)(|\lambda_i|-s)_+,
\qquad
\nu_i=\operatorname{sgn}(\lambda_i)\min\{|\lambda_i|,s\}.
\tag{5}
\]
Both are decreasing integral \(U(n)\) weights, and \(\lambda=\mu+\nu\). The positive and negative partitions of \(\mu\) have at most \(4q\) rows; those of \(\nu\) have width at most \(8q\).

Realize the positive bosonic partition in the fundamental creation modes of spatial species \(1,\ldots,4\), and the negative partition in the antifundamental modes of species \(5,\ldots,8\). Each set has \(4q\) flavors. Species \(9\) stays in its vacuum. The Cartan component has highest weight \(\mu\). The exterior Cauchy decomposition realizes the positive and negative parts of \(\nu\) in the actual \(8q\) fundamental and \(8q\) antifundamental fermionic flavors. Their Cartan component has highest weight \(\nu\). The Cartan component of these two representations is \(V_\lambda\).

This construction uses precisely the existing nine cross bosons and eight complex cross fermions. Replacing \(\lambda\) by its conjugate gives the desired conjugate carrier. If \(L_\lambda\) is its bosonic degree and \(f_\lambda\) its fermionic degree, then
\[
L_\lambda+f_\lambda=2\ell_\lambda,\qquad
L_\lambda\le2\ell_\lambda\le2C_\lambda/n.
\tag{6}
\]
The total fundamental and antifundamental degrees are both \(\ell_\lambda\), so the screen has zero relative \(U(1)\) charge.

The chosen bosonic carrier has two annihilation properties. Writing its fundamental and antifundamental annihilation operators as \(a_{if},b_{if}\), with \(1\le i\le n\), \(1\le f\le r\), they are
\[
\sum_fa_{if}b_{jf}\,\psi=0\quad\text{for all }i,j,
\qquad
\sum_i a_{if}b_{ig}\,\psi=0\quad\text{for all }f,g.
\tag{7}
\]
The first follows from disjoint flavor sets. The second holds on the Cartan component of the mixed tensor representation: all invariant contractions annihilate its highest vector, and their common kernel is \(U(n)\)-invariant.

For an integral decreasing \(U(n)\) weight \(\xi\), put
\[
c_n(\xi)=\sum_i\xi_i^2+\sum_i(n+1-2i)\xi_i.
\]
The bosonic color Casimir satisfies
\[
0\le c_n(\mu)\le C_\lambda,
\tag{8}
\]
because \(C_\lambda-c_n(\mu)=c_n(\nu)+2\sum_i\mu_i\nu_i\ge0\).

## Adaptive dilation

Let \(A=(A_1,\ldots,A_9)\) be the corner matrices, and use a fixed positive auxiliary frequency \(\omega_0\) and a fixed \(c>0\):
\[
K(A)=\omega_0^2 1+c\sum_I A_I^2,\qquad
W(A)=K(A)^{1/2},\qquad B(A)=K(A)^{1/4}.
\tag{9}
\]
On the \(n\times r\) complex cross-coordinate matrix \(Z\), define
\[
(U_A f)(Z)=(\det B(A))^r f(B(A)Z).
\tag{10}
\]
This is unitary for complex Lebesgue measure. It is gauge covariant, so the controlled unitary on corner plus screen preserves the embedded \(SU(n)\) and relative \(U(1)\) singlet conditions. The cross kinetic operator is \(-\Delta_Z/(4M)\).

For any matrix variation \(\delta A\), the rank-independent estimate is
\[
\left\|D B(A)[\delta A]B(A)^{-1}\right\|_{\rm HS}
\le C_{\omega_0,c}\left(\sum_I\|\delta A_I\|_{\rm HS}^2\right)^{1/2}.
\tag{11}
\]
Here and below the domain of the derivative consists of Hermitian variations; restricting to traceless variations only improves the bound.

For proof, put \(\alpha=1/4\), \(E=DK[\delta A]=c\sum_I(A_I\delta A_I+\delta A_IA_I)\). The fractional-power integral gives
\[
D K^\alpha[E]K^{-\alpha}
=\frac{\sin(\pi\alpha)}{\pi}
\int_0^\infty t^\alpha(K+t)^{-1}E(K+t)^{-1}K^{-\alpha}\,dt.
\tag{12}
\]
The inequalities \(K\ge\omega_0^2\) and \(A_I^2\le K/c\) imply
\[
\|(K+t)^{-1}A_I\|_{\rm op}
\le\frac{c^{-1/2}}{\sqrt{\omega_0^2+t}},
\quad
\|A_I(K+t)^{-1}K^{-\alpha}\|_{\rm op}
\le\frac{c^{-1/2}\omega_0^{-2\alpha}}{\sqrt{\omega_0^2+t}}.
\]
The two terms in \(E\), and Cauchy--Schwarz over nine matrices, bound (12) by
\[
\frac{6\sqrt c\,\sin(\pi\alpha)}{\pi}\,
\omega_0^{-2\alpha}
\int_0^\infty\frac{t^\alpha}{(\omega_0^2+t)^{3/2}}\,dt\,
\|\delta A\|_{\rm HS}.
\]
The integral is finite since \(0<\alpha<1/2\), and the entire coefficient is a constant times \(\sqrt c/\omega_0\). This proves (11) without an operator-norm bound on \(A\).

## Derivative energy

Let \(x_j\) be orthonormal real corner coordinates and
\[
L_j=(\partial_jB)B^{-1},\qquad
H_j=(L_j+L_j^*)/2,\quad J_j=(L_j-L_j^*)/2.
\]
The Jacobian bound implies the frame bounds
\[
\sum_j|H_j\rangle\langle H_j|\le C_{\omega_0,c}^2 1_{\rm Herm},
\qquad
\sum_j|J_j\rangle\langle J_j|\le C_{\omega_0,c}^2 1_{\rm antiHerm}.
\tag{13}
\]
Inner products here are real Hilbert--Schmidt inner products.

The pulled-back generator \(U_A^*\partial_jU_A\) is the infinitesimal linear-coordinate action of \(L_j\). Its Hermitian part is, up to an irrelevant overall sign,
\[
E^\dagger(H_j)-E(H_j),\qquad
E(H)=\sum_{i,l,f}H_{il}a_{if}b_{lf},
\]
with the harmless transpose/conjugation fixed by the complex-coordinate convention. Its anti-Hermitian part is the unitary \(U(n)\) color generator on the bosonic carrier.

For an orthonormal Hermitian basis \(\{t_a\}_{a=1}^{n^2}\), the first identity in (7) gives \(E(t_a)\psi=0\). The canonical commutators then yield
\[
\sum_a\|(E^\dagger(t_a)-E(t_a))\psi\|^2
=\sum_a\langle[E(t_a),E^\dagger(t_a)]\rangle_\psi
=rn^2+nL_\lambda.
\tag{14}
\]
This uses \(\sum_a t_a^2=n1\) and \(\sum_a\operatorname{Tr}t_a^2=n^2\). For the anti-Hermitian generators, the corresponding sum of squares is \(c_n(\mu)\le C_\lambda\). Equations (13)--(14), followed by the two-term Cauchy--Schwarz inequality, therefore give the operator estimate on the entire chosen carrier, including its fermionic tensor factors,
\[
\boxed{\;
\sum_j\|(U_A^*\partial_jU_A)\psi\|^2
\le 2C_{\omega_0,c}^2
\bigl(rn^2+nL_\lambda+C_\lambda\bigr)\|\psi\|^2.
\;}
\tag{15}
\]

For a corner-plus-screen wavefunction in that carrier, write \(\widetilde\Psi(A,Z)=U_A\Psi(A,Z)\). For every \(\eta>0\),
\[
\boxed{\;
\langle T_A^{(M)}\rangle_{\widetilde\Psi}
\le(1+\eta)\langle T_A^{(M)}\rangle_\Psi
+\frac{C_{\omega_0,c}^2(1+\eta^{-1})}{M}
\bigl(rn^2+nL_\lambda+C_\lambda\bigr).
\;}
\tag{16}
\]
The same bound holds after summing over charge weights. Since \(M\ge n\), its added term is bounded by
\(C_{\omega_0,c}(1+\eta^{-1})(rn+L_\lambda+C_\lambda/n)\).

## Oscillator and quartic energy

Suppose the corner position support obeys \(\sum_I\operatorname{Tr}A_I^2\le K_0n\). Then
\[
\operatorname{Tr}W^2\le(\omega_0^2+cK_0)n,\qquad
\operatorname{Tr}W\le\sqrt{n\operatorname{Tr}W^2}=O(n).
\]
For the actual cross oscillator
\[
h_{\rm sc}(A)=-\frac{\Delta_Z}{4M}
+M\operatorname{Tr}(Z^*K(A)Z),
\]
conjugation by (10) gives the frequency-one number operators with one-body frequency \(W\), plus \(r\operatorname{Tr}W\). If \(\alpha_b,\beta_b\) are the positive and negative partitions of \(\mu\), its excitation energy on the selected Schur carriers is at most
\[
(\|\alpha_b\|_2+\|\beta_b\|_2)\sqrt{\operatorname{Tr}W^2}
\le\sqrt{2C_\lambda\operatorname{Tr}W^2}.
\]
Consequently
\[
\boxed{\quad
\langle h_{\rm sc}(A)\rangle
\le C_{\omega_0,c,K_0}\bigl(rn+\sqrt{nC_\lambda}\bigr).
\quad}
\tag{17}
\]
This is pointwise in the corner variable and uniform over the entire carrier.

With \(Z=(a+b^\dagger)/\sqrt{2M}\) in the frequency-one reference, normal ordering gives
\[
\begin{aligned}
4M^2\left\langle\operatorname{Tr}(ZZ^*)^2\right\rangle
={}&nr(n+r)+(n+2r)L_\lambda+c_n(\alpha_b)+c_n(\beta_b)\\
&+2\sum_{f,g}\left\|\sum_i a_{if}b_{ig}\psi\right\|^2
+2\sum_{i,j}\left\|\sum_f a_{if}b_{jf}\psi\right\|^2.
\end{aligned}
\tag{18}
\]
Here \(c_n(\alpha_b),c_n(\beta_b)\) denote the positive-partition Casimirs. Their sum is \(c_n(\mu)\): the positive and negative supports are disjoint. Both contraction sums vanish by (7).

Under the dilation \(Z\mapsto W^{-1/2}Z\), the pointwise Schatten-four bound supplies a factor at most \(\omega_0^{-2}\). Thus
\[
\boxed{\quad
\left\langle\operatorname{Tr}(ZZ^*)^2\right\rangle_{\rm adaptive}
\le
\frac{nr(n+r)+(n+2r)L_\lambda+C_\lambda}
{4M^2\omega_0^2}.
\quad}
\tag{19}
\]
The self-quartic of the nine off-diagonal cross matrices is bounded pointwise by a numerical constant times \(M\operatorname{Tr}(ZZ^*)^2\), with \(Z\) the concatenation of their columns. For \(r\le n\), (19) bounds its energy by
\[
C_{\omega_0}\bigl(rn+L_\lambda+C_\lambda/n\bigr).
\tag{20}
\]
The coordinate second moment also obeys
\[
\langle\operatorname{Tr}ZZ^*\rangle_{\rm adaptive}
\le\frac{nr+L_\lambda}{2M\omega_0}.
\tag{21}
\]
The physical Hilbert--Schmidt radius of the off-diagonal Hermitian matrices is twice this trace.

## Entropy and domain

For an invariant corner state
\[
\rho_A=\bigoplus_\lambda p_\lambda\,1_{V_\lambda}/d_\lambda
\otimes\sigma_\lambda,
\]
choose one screen carrier \(V_{\bar\lambda}\) above and replace the maximally mixed carrier by its normalized singlet pair. No right rotor index is needed. The resulting state \(\eta_0\) has corner marginal exactly \(\rho_A\), and
\[
S(\eta_0)=S(\rho_A)-\sum_\lambda p_\lambda\log d_\lambda.
\tag{22}
\]
Apply the same controlled unitary (10) to the whole state. Its entropy is unchanged. The diagonal corner position/fermion density is unchanged after tracing the screen, so corner multiplication energies, including the corner Yukawa term, retain exactly their original expectations. The corner kinetic energy is controlled by (16), rather than asserted to remain unchanged.

At fixed \(n,q,R\), there are finitely many charge labels with \(C_\lambda\le R\), and each screen carrier lies in a finite bosonic oscillator eigenspace tensored with a finite fermion space. Prove (15)--(22) first for smooth compactly supported corner vectors inside the radial core. The matrix \(K\) stays strictly positive, so \(U_A\) is smooth. The uniform derivative bound and the displayed polynomial moment bounds permit completion in the corner kinetic form norm. Zero boundary values are preserved by this pointwise unitary. Finite mixtures, then spectral approximation and the assumed finite input entropy, give the density-matrix statements. These arguments do not require a uniform operator-norm bound on the corner matrices.

For the actual charge distribution, the preceding source gives
\(\mathbb E C_\lambda=O(kn^2)\),
\(\mathbb E L_\lambda=O(kn)\), and
\(\mathbb E\log d_\lambda=O(kn)\), when the original and corner ranks are comparable. Thus (17) averages to \(O(qn+n^{3/2}\sqrt{k})\), and (16) adds at most
\[
\eta\,O(n^2)+C(1+\eta^{-1})(qn+kn).
\tag{23}
\]
If \(q/n\to0\) and \(k/n\to0\), choosing \(\eta\) of order
\(\sqrt{(q+k)/n}\) makes (23) \(o(n^2)\).

The added-color index in every cross flavor is still acted on by \(SU(q)\). Equal fundamental and antifundamental degree only settles the relative \(U(1)\). Neither (22) nor the controlled unitary supplies the missing \(SU(q)\) or full \(SU(M)\) projection, and their energy and entropy costs remain unproved here.

## Added-color charge

There is nevertheless a quantitative bound on the residual charge of the selected screen:
\[
C_2^{SU(q)}\le144C_\lambda
\quad\text{as a quadratic-form bound on that carrier.}
\tag{24}
\]
For the bosons, the diagonal embedding of \(SU(q)\) in \(U(4q)\) has Hilbert--Schmidt index four. Applying the two-term generator inequality to the positive and negative factors gives
\[
C_{q,\mathrm b}\le
8\{c_{4q}(\alpha_b)+c_{4q}(\beta_b)\}
\le8C_\lambda.
\]
The last inequality uses
\(c_{4q}(\alpha)=c_n(\alpha)+(4q-n)|\alpha|\) and \(4q\le n\).

For a fermionic positive partition \(\gamma\), skew Cauchy gives flavor representation \(S_{\gamma^{\mathsf T}}\mathbb C^{8q}\), and the content identity yields
\[
c_{8q}(\gamma^{\mathsf T})
=(n+8q)|\gamma|-c_n(\gamma)
\le(n+8q)|\gamma|.
\]
The embedding index is now eight. Coupling positive and negative fermions therefore gives
\[
C_{q,\mathrm f}\le16(n+8q)f_\lambda
\le32nf_\lambda\le64C_\lambda.
\]
Finally \(C_{q,\mathrm{total}}\le2C_{q,\mathrm b}+2C_{q,\mathrm f}\), proving (24). These estimates hold on the entire relevant flavor representations; no assertion that a selected multiplicity vector is \(SU(q)\)-invariant is used. The adaptive dilation acts on the left index of \(Z\) and commutes with the right \(SU(q)\) action, so (24) remains valid afterward. It provides charge control, not a singlet recovery operation.

## Charge conditioning

Here is the actual-input conditioning statement used to pass from charge moments to the finite support in (4). Let \(\rho_A\) be an \(SU(n)\)-invariant corner state, with all corner fermions retained, and assume
\[
\operatorname{Tr}\rho_AH_{n,m}\le A_Hn^2,\qquad
\overline Q:=\operatorname{Tr}\rho_AQ_n\le A_Qn^2,\qquad
\overline C:=\operatorname{Tr}\rho_A C_2^{SU(n)}<\infty.
\]
Here \(Q_n=T_n+nR_A^2/2-9(n^2-1)/2\) is the ordinary rank-\(n\), frequency-one occupation. The ambient \(H_{n,m}\) is nonnegative by the spin-traced supersymmetry identity in [operator-audit.md](operator-audit.md#positivity), before imposing Gauss law. No charged-sector positivity is inferred merely from singlet positivity.

For \(P=\mathbf1_{\{C_2\le R\}}\), put
\[
\delta=\operatorname{Tr}\rho_A(1-P),\qquad s=1-\delta,\qquad
\rho_{\le R}=P\rho_AP/s.
\]
Assume \(s>0\); the case \(\delta=0\) is the identity. Invariance implies \([P,\rho_A]=0\). Both \(H_{n,m}\) and \(Q_n\) commute with \(P\), including their spectral and form domains. Hence
\[
\boxed{\quad
\delta\le\overline C/R,\qquad
\operatorname{Tr}\rho_{\le R}H_{n,m}
\le\frac{\operatorname{Tr}\rho_AH_{n,m}}s,\qquad
\operatorname{Tr}\rho_{\le R}Q_n\le\frac{\overline Q}s,
\qquad
\operatorname{Tr}\rho_{\le R}C_2\le
\min\{R,\overline C/s\}.
\quad}
\tag{25}
\]
The energy estimate is one-sided; no second energy moment or small absolute energy change is asserted.

For the entropy bound write \(d_n=n^2-1\), \(D_n=9d_n\), and
\(g(u)=(u+1)\log(u+1)-u\log u\).
The product oscillator Gibbs variational inequality, together with the full corner fermion dimension \(2^{8d_n}\), gives
\[
S(\tau)\le D_n g\!\left(\frac{\operatorname{Tr}\tau Q_n}{D_n}\right)
+8d_n\log2
\tag{26}
\]
for every normalized corner state of finite mean occupation. In particular all entropies below are finite. The normalized discarded state \(\rho_{>R}\) has occupation at most \(\overline Q/\delta\). Orthogonality of the two charge supports gives the exact entropy identity
\[
S(\rho_A)=h(\delta)+sS(\rho_{\le R})+\delta S(\rho_{>R}).
\]
Define
\[
A(\delta)=h(\delta)+
\delta\left[
D_ng\!\left(\frac{\overline Q}{D_n\delta}\right)+8d_n\log2
\right].
\]
Then
\[
S(\rho_A)-\frac{A(\delta)}s
\le S(\rho_{\le R})\le\frac{S(\rho_A)}s.
\tag{27}
\]
The lower bound follows by solving the entropy identity and discarding the nonnegative term \(\delta S(\rho_A)\).

At every fixed \(\beta>0\), (25) and (27) imply the normalized retained variational estimate
\[
\boxed{\quad
S(\rho_{\le R})-\beta\operatorname{Tr}\rho_{\le R}H_{n,m}
\ge
S(\rho_A)-\beta\operatorname{Tr}\rho_AH_{n,m}
-\frac{A(\delta)+\beta\delta\operatorname{Tr}\rho_AH_{n,m}}s.
\quad}
\tag{28}
\]
For \(\delta\le1/2\), \(g(u)\le1+\log(1+u)\) makes this loss
\(O_{A_H,A_Q,\beta}(n^2\delta\log(e/\delta))\).
The same order bounds the absolute entropy change by (26)--(27).
For every nonnegative charge function \(b(\lambda)\), its retained average is at most \(\mathbb E b(\lambda)/s\). This applies to \(C_\lambda\), \(\ell_\lambda\), and \(\log d_\lambda\).

The projector \(P\) also commutes with every function of \(R_A^2\): the corner gauge generators preserve that radius. Thus conditioning preserves an existing corner radial support \(\{R_A^2\le K_0n\}\). It imposes no new position boundary and costs no spatial derivative energy.

### Actual radial input

An input satisfying these hypotheses and the needed charge moments can be obtained directly from the full Gibbs state, without assuming an unproved charge moment for the Dirichlet Gibbs state. Let \(\chi_{\mathrm c}\) be the invariant radial IMS cutoff in [radial-core-reduction.md](radial-core-reduction.md#radial-ims-comparison), and set
\[
\rho_N^\chi=
\frac{\chi_{\mathrm c}\rho_N\chi_{\mathrm c}}{p_{\mathrm c}},
\qquad p_{\mathrm c}=\operatorname{Tr}\rho_N\chi_{\mathrm c}^2
=1-O(e^{-\gamma N^2}),
\qquad
\rho_A^\chi=\operatorname{Tr}_B\rho_N^\chi.
\tag{29}
\]
This is still a full rank-\(N\) singlet state. Its corner support obeys \(R_A^2<2KN\), hence \(R_A^2<4Kn\) when \(n\ge N/2\). The corner Casimir commutes with the full radial cutoff, so its expectation in (29) is at most its actual Gibbs expectation divided by \(p_{\mathrm c}\).

The elementary form estimate
\(\|\nabla(\chi_{\mathrm c}\psi)\|^2\le
2\|\chi_{\mathrm c}\nabla\psi\|^2+
2\||\nabla\chi_{\mathrm c}|\psi\|^2\),
the established Gibbs kinetic and radial bounds, and the bounded cutoff gradient give \(\langle Q_N\rangle_{\rho_N^\chi}=O(N^2)\). Color isotropy then gives the boundary occupation \(O(kN)\), so its entropy and the corner averages of \(\ell_\lambda\) and \(\log d_\lambda\) retain their \(O(kN)\) bounds. Partial tracing, and the fixed ratio \(N/n\le2\), also give \(\langle Q_n\rangle_{\rho_A^\chi}=O(n^2)\).

The corner kinetic energy after this cutoff is \(O(N^2)\) by the same gradient estimate. Its positive quartic and mass expectations are at most their uncut expectations divided by \(p_{\mathrm c}\), since they are multiplication operators commuting with the cutoff. The established Haar corner comparison bounds those uncut expectations by \(O(N^2)\). Finally the linear fermion norm bound and the radial moment bound control the corner Yukawa expectation by \(O(N^2)\). Thus \(\operatorname{Tr}\rho_A^\chi H_{n,m}=O(n^2)\).

The entropy localization argument in the radial-core source also bounds the full-state variational loss of (29) by \(O(N^2e^{-\gamma N^2})\): solve its binary entropy/IMS inequality for the interior conditional variational value, bound the exterior value by \(\log Z_{\mathrm o}\le\log Z\), and use the exponentially small exterior weight. This identifies (29) as a usable actual Gibbs input, rather than an arbitrary state sharing its moment scales.

For this input \(\overline C=O(kn^2)\). If \(\varepsilon=k/n\to0\), the choice
\[
R=n^3\sqrt{\varepsilon},
\qquad
q=\left\lceil\sqrt{R/(32n)}\right\rceil
\tag{30}
\]
gives \(\delta=O(\sqrt\varepsilon)\), \(q/n=O(\varepsilon^{1/4}+n^{-1})\), and conditioning loss \(O(n^2\sqrt\varepsilon\log(e/\varepsilon))\). The retained charge, occupation, and carrier-entropy averages remain of the stated orders. For sufficiently small \(\varepsilon\) the condition \(9q\le n\) also holds. The case \(k=0\) uses the identity construction.

## Review

The [independent audit](radial-screen-review.md) rederives the representation, dilation generator, exact quartic, residual-charge, entropy, and conditioning statements and passes equations (1)–(30). A separate complete root review also passes the closed formulas and their stated scope.
