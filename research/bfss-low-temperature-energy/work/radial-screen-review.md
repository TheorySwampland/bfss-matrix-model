# Adaptive screen review

This independent audit checks equations (1)–(30) of [radial-screen-control.md](radial-screen-control.md). The representation, adaptive derivative, oscillator, quartic, entropy, residual-charge, and conditioning estimates pass. The construction retains the actual cross bosons and fermions and imposes the corner \(SU(n)\) and relative \(U(1)\) constraints. It does not yet impose \(SU(q)\) or full \(SU(n+q)\) Gauss law, and the complete Yukawa and spectator-block energies remain outside the result.

The [entry](../ENTRY.md), [screening input](screening-control.md), and [radial core theorem](radial-core-reduction.md) were read. All Lie algebra metrics below are the fundamental-trace metrics used in the source. Put \(M=n+q\), \(r=9q\), and let \(L_\lambda\) be the selected bosonic occupation.

## Representation

For a decreasing integral zero-sum weight \(\lambda\), every difference \(\lambda_i-\lambda_j\), \(i<j\), is nonnegative. At a cut \(h\), its cross-pair sum is

\[
\sum_{i\le h<j}(\lambda_i-\lambda_j)
=n\sum_{i\le h}\lambda_i.
\]

Choosing the cut after the positive entries proves \(C_\lambda\ge n\ell_\lambda\). If \(\lambda_h>0\), the same formula gives \(C_\lambda\ge nh\lambda_h\). Thus \(C_\lambda\le R\le32nq^2\) forces at most \(4q\) entries above \(8q\), and at most \(4q\) below \(-8q\). This verifies the clipping threshold and its ceiling in source (4).

The clipped weights \(\mu\) and \(\nu\) are decreasing integral \(U(n)\) weights. Their positive and negative parts have disjoint color supports. Ordinary Cauchy decomposition realizes the bosonic partitions of \(\mu\) with \(4q\) flavors of each orientation, using disjoint sets of four spatial species. Skew Cauchy decomposition realizes the partitions of \(\nu\), whose widths are at most \(8q\), with the existing \(8q\) fermionic flavors of each orientation. The Cartan products give first \(V_\mu\), then \(V_\nu\), then \(V_\lambda\). Replacing \(\lambda\) by its conjugate supplies the screening carrier.

The total numbers of fundamental and antifundamental quanta both equal \(\ell_\lambda\); no determinant shift of a \(U(n)\) weight was made. Therefore the relative block \(U(1)\) charge vanishes, and

\[
L_\lambda+f_\lambda=2\ell_\lambda,
\qquad L_\lambda\le2C_\lambda/n.
\]

Two different contraction kernels are needed. The operators \(P_{ij}=\sum_fa_{if}b_{jf}\) annihilate the whole carrier because the occupied fundamental and antifundamental flavor sets are disjoint. The operators \(C_{fg}=\sum_i a_{if}b_{ig}\) annihilate the bosonic Cartan component: its highest vector has fundamental and antifundamental color indices on disjoint supports, and these contractions intertwine \(U(n)\). Their common kernel is consequently invariant. Tensoring with the fermionic factor and then taking the final Cartan component preserves both annihilation properties.

The full bosonic factor remains of color type \(\mu\), even when a bosonic generator takes a vector out of the final \(\lambda\) Cartan component. Hence its quadratic Casimir is still \(c_n(\mu)\). The source bound follows from

\[
C_\lambda-c_n(\mu)
=c_n(\nu)+2\sum_i\mu_i\nu_i\ge0.
\]

Here \(c_n(\nu)\ge0\) is the ordinary \(U(n)\) Casimir and \(\mu_i\nu_i\ge0\) termwise. These are representation statements on actual cross-mode Fock spaces, rather than a distinguishable-tensor replacement.

## Dilation and derivative

For \(B=K^{1/4}>0\), the real Jacobian of \(Z\mapsto BZ\) on \(n\times r\) complex matrices is \((\det B)^{2r}\). The prefactor \((\det B)^r\) in source (10) is therefore exactly the unitary normalization.

The fractional-power derivative in source (12) has the correct order of its noncommuting factors. To verify its uniform estimate, use \(A_I^2\le K/c\) to obtain

\[
\|(K+t)^{-1}A_I\|
\le c^{-1/2}(\omega_0^2+t)^{-1/2},
\]

\[
\|A_I(K+t)^{-1}K^{-\alpha}\|
\le c^{-1/2}\omega_0^{-2\alpha}
(\omega_0^2+t)^{-1/2}.
\]

Combining these with the remaining resolvent gives an integrable majorant proportional to

\[
\omega_0^{-2\alpha}
\int_0^\infty
\frac{t^\alpha\,dt}{(\omega_0^2+t)^{3/2}},
\qquad \alpha=\tfrac14.
\]

It is a constant times \(\omega_0^{-1}\). The nine spatial directions give only a fixed factor. Thus source (11) is a Jacobian operator-norm bound from the real corner Hilbert–Schmidt space to the real matrix Hilbert–Schmidt space, independent of rank. Applying the real orthogonal projections onto Hermitian and anti-Hermitian matrices gives both frame inequalities in (13).

Direct differentiation fixes the generator order:

\[
U_A^*(\partial_jU_A)
=r\operatorname{Tr}L_j+\mathcal D_{L_j},
\qquad L_j=(\partial_jB)B^{-1},
\]

where \(\mathcal D_L\) is the real directional derivative along \(Z\mapsto LZ\). This includes the half-divergence term from the Jacobian. Its Hermitian part becomes the pair generator \(E^\dagger(H)-E(H)\), up to sign and the harmless transpose convention. Its coefficient is one: already for one complex oscillator the generator \(1+x\partial_x+y\partial_y\) is, up to sign, \(ab-a^\dagger b^\dagger\). The anti-Hermitian part is the usual bosonic color generator.

For an orthonormal Hermitian \(U(n)\) basis \(t_a\), the contraction kernel and \(\sum_a t_a^2=n1\) give

\[
\sum_a\|[E^\dagger(t_a)-E(t_a)]\psi\|^2
=rn^2+nL_\lambda.
\]

The anti-Hermitian generator sum is \(c_n(\mu)\le C_\lambda\). Applying the frame bounds to these linear maps, then the two-term norm inequality, proves source (15). Applying \(\|v+w\|^2\le(1+\eta)\|v\|^2+(1+\eta^{-1})\|w\|^2\) and the kinetic coefficient \(1/(2M)\) gives exactly (16). No missing factor of two occurs in this passage.

## Oscillator and quartic

The complex cross-coordinate metric gives kinetic operator \(-\Delta_Z/(4M)\), and the frequency-one coordinate is \(Z=(a+b^\dagger)/\sqrt{2M}\). Conjugating the adaptive oscillator by \(U_A\) gives vacuum energy \(r\operatorname{Tr}W\) and fundamental/antifundamental one-body operators with eigenvalues those of \(W\).

Every weight of the Schur module \(S_\alpha\mathbb C^n\) lies in the convex hull of the Weyl orbit of \(\alpha\). Therefore its one-body energy is at most \(\|\alpha\|_2\sqrt{\operatorname{Tr}W^2}\). On the core, \(\operatorname{Tr}W^2=O(n)\) and \(\operatorname{Tr}W=O(n)\). Also \(\|\alpha_b\|_2^2+\|\beta_b\|_2^2\le c_n(\mu)\le C_\lambda\). These facts prove source (17) uniformly over the selected carrier, including states entangled with the corner.

Here is a separate normal-ordering check of (18). Define

\[
A_{ij}=\sum_fa_{if}^\dagger a_{jf},\qquad
B_{ij}=\sum_fb_{if}^\dagger b_{jf},\qquad
P_{ij}=\sum_fa_{if}b_{jf}.
\]

Then \(G=2MZZ^*=r1+A^{\mathsf T}+B+P+P^\dagger\), where the dagger on \(P\) includes matrix transposition. On fixed fundamental and antifundamental degrees, every term changing either degree has zero expectation. The remaining terms satisfy

\[
\operatorname{Tr}(A^{\mathsf T})^2=c_n(\alpha_b),
\qquad \operatorname{Tr}B^2=c_n(\beta_b),
\]

\[
\operatorname{Tr}(A^{\mathsf T}B)
=\sum_{f,g}C_{fg}^\dagger C_{fg},
\qquad
\sum_{i,j}[P_{ij},P_{ij}^\dagger]
=rn^2+nL_\lambda.
\]

Thus the expectation of \(\operatorname{Tr}G^2\) is precisely

\[
nr(n+r)+(n+2r)L_\lambda
+c_n(\alpha_b)+c_n(\beta_b)
+2\sum_{f,g}\|C_{fg}\psi\|^2
+2\sum_{i,j}\|P_{ij}\psi\|^2.
\]

The two contraction sums vanish by the distinct arguments above. The partition Casimirs sum to \(c_n(\mu)\), since the positive and negative supports in the signed highest weight do not overlap.

The adaptive expectation substitutes \(W^{-1/2}Z\). Since \(\|W^{-1/2}\|\le\omega_0^{-1/2}\), the Schatten-four inequality gives exactly the factor \(\omega_0^{-2}\) in (19). The corresponding quadratic inequality gives (21).

For completeness, if \(Y_I=\left(\begin{smallmatrix}0&Z_I\\Z_I^*&0\end{smallmatrix}\right)\), the actual pure-cross BFSS quartic obeys

\[
V(Y)\le M\left[
\operatorname{Tr}\left(\sum_I Z_I^*Z_I\right)^2
+\operatorname{Tr}\left(\sum_I Z_IZ_I^*\right)^2
\right]
\le10M\operatorname{Tr}(ZZ^*)^2.
\]

The first inequality follows by expanding the two block commutators and using \(\|A-B\|_2^2\le2\|A\|_2^2+2\|B\|_2^2\). The second uses Cauchy–Schwarz over nine diagonal flavor blocks and \(\operatorname{Tr}(Z^*Z)^2=\operatorname{Tr}(ZZ^*)^2\). Therefore the numerical-constant statement and the scale in source (20) are valid for the actual cross self-quartic.

## Entropy and residual charge

Replacing the maximally mixed corner carrier by its normalized singlet pair with one conjugate screen carrier preserves the entire corner marginal before dilation. Distinct charge blocks are orthogonal, so the entropy is exactly

\[
S(\eta_0)=S(\rho_A)-\sum_\lambda p_\lambda\log d_\lambda.
\]

The controlled dilation preserves total entropy. At a fixed diagonal corner position its action on the screen is unitary, so tracing the screen preserves the corner position/fermion density there. This justifies the claim for corner multiplication energies, including the corner Yukawa term. It makes no claim that the full corner density matrix or its kinetic energy is unchanged.

For residual \(SU(q)\), the diagonal embedding into \(U(4q)\) has Hilbert–Schmidt index four. Extending an orthonormal embedded generator set to a full \(U(4q)\) basis and using positivity of the omitted squares gives a factor four per bosonic orientation. Combining two orientations gives

\[
C_{q,\mathrm b}\le8[c_{4q}(\alpha_b)+c_{4q}(\beta_b)]
\le8C_\lambda.
\]

Skew Cauchy transposes each fermionic partition. The content formula independently gives

\[
c_{8q}(\gamma^{\mathsf T})
=(n+8q)|\gamma|-c_n(\gamma).
\]

The corresponding embedding index is eight. With \(9q\le n\) and \(f_\lambda\le2C_\lambda/n\), this yields \(C_{q,\mathrm f}\le64C_\lambda\). One final two-term generator inequality gives \(C_{q,\mathrm{total}}\le144C_\lambda\). These bounds hold on the full relevant flavor modules, so a chosen multiplicity vector need not be invariant. Left multiplication by \(B(A)\) commutes with the right added-color action; the bound survives the dilation. It does not imply that the residual charge is zero.

## Conditioning and actual input

The charge cutoff commutes with an invariant \(\rho_A\), the ambient nonnegative \(H_{n,m}\), and the nonnegative oscillator occupation \(Q_n\). Markov's inequality and positivity prove all four estimates in source (25). Nonnegativity of the ambient Hamiltonian is supplied by the stated spin-traced supercharge identity, rather than inferred from its singlet restriction.

The oscillator Gibbs variational bound with \(9(n^2-1)\) bosonic modes and the full fermion dimension gives (26). Applying it to the discarded state at mean occupation at most \(\overline Q/\delta\), and solving the orthogonal two-block entropy identity, proves (27). Combining the lower entropy bound with the one-sided energy bound proves (28). For \(\delta\le1/2\), the elementary bound \(g(u)\le1+\log(1+u)\) gives the stated \(O(n^2\delta\log(e/\delta))\) loss. This uses only mean occupation; no unsupported entropy-tail or second-energy-moment assumption enters.

The actual input \(\rho_N^\chi\) retains full rank-\(N\) singlet symmetry. The full radial cutoff commutes with the embedded corner Casimir, so its expectation is bounded by the original charge moment divided by \(p_{\mathrm c}\). The cutoff kinetic estimate gives \(\langle Q_N\rangle=O(N^2)\); full color isotropy then gives boundary mean occupation \(O(kN)\). The existing screening and boundary-entropy inequalities consequently give the claimed \(\ell_\lambda\) and \(\log d_\lambda\) means. Corner oscillator and Hamiltonian expectations follow from the bounded rank ratio, the cutoff gradient estimate, the positive multiplication terms, and the stated Haar corner estimates. In particular, no charge moment for the Dirichlet Gibbs state is being assumed.

To check the variational loss in (29), let \(u\) be the exterior IMS weight and \(F_j=S(\rho_j)-\beta\langle H_j\rangle\). The radial entropy argument gives

\[
\log Z-\beta\langle W_{\mathrm{IMS}}\rangle
\le h(u)+(1-u)F_{\mathrm c}+uF_{\mathrm o},
\qquad F_{\mathrm o}\le\log Z.
\]

Hence \(F_{\mathrm c}\ge\log Z-[h(u)+\beta\langle W_{\mathrm{IMS}}\rangle]/(1-u)\). The established exponential tail and supported IMS error give precisely \(O(N^2e^{-\gamma N^2})\). This proves that the input has the claimed variational value, as well as the required support and moments.

Finally, \(R=n^3\sqrt{k/n}\) gives \(\delta=O(\sqrt{k/n})\), and the source choice of \(q\) gives \(q/n=O((k/n)^{1/4}+n^{-1})\). Thus \(9q\le n\) eventually, and the retained means lose at most the factor \((1-\delta)^{-1}\). Source (23) is subplanar with \(\eta\) of order \(\sqrt{(q+k)/n}\); (17) and (20) also have the stated subplanar averages.

At fixed rank and charge cutoff, the carrier spaces are finite dimensional. Smooth corner form-core approximation, the strictly positive matrix \(K\), the uniform derivative bound, and the displayed moments justify the domain and density-matrix passages. Zero boundary values are preserved. These checks establish the stated partial screening theorem. They do not settle the missing Gauss constraints, full interaction comparison, or a rank-limit relation.
