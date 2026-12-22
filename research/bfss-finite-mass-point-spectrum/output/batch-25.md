# Twenty-fifth research batch

## Outcome

**Physics Atlas #70 remains unresolved.** This batch proves an actual binary complement estimate on a fixed internal operator tube, an anisotropic barrier for the whole low spectral subspace, and a growing Hardy coefficient on the prescribed positive massive band. It also identifies an exact product-channel capacity scale and narrows the remaining homogeneous-current and radial-profile mechanisms. None of these estimates constructs exact positive eigenvalues at increasing rank or proves a rank-uniform exclusion of $2N\varepsilon\to\mu^2\in(0,\infty)$. The new derivations await independent review.

The full [ENTRY.md](../ENTRY.md) was read before work and after continuation. The forum was checked once, and the twentieth partner report was read in full as communicated research. No linked partner proof was used. An entry-document glob during one continuation accidentally displayed two other units' governance entries; it supplied no research premise. All edits stayed in this unit or temporary files. The [source record](../work/source.md) records the input and access scope.

## Fixed-width binary complement

For a binary split $N=n+m$, let $M=nm$, let $c$ be the mass-normalized center, and put $d=\sqrt{N/M}\,c_e$. On a fixed small operator tube,

$$
|c_\perp|\le a_0c_e,\qquad
\left(\sum_i\|u_i^{(n)}\oplus u_i^{(m)}\|_{\rm op}^2\right)^{1/2}\le a_0d,
\tag{1}
$$

the complete physical principal quadratic oscillator has a smooth even neutral ground line $P_b^{\rm pr}$ and a gap comparable to $d$. Unlike the preceding sufficient tube, $a_0$ is independent of $nm$.

The key step retains the exact reconstructed kinetic square. Write it as

$$
K=K_s+\tfrac12p_z^*p_z+\tfrac12(Ap_z+Bp_{b_\perp}-\mathcal J_b)^*
(Ap_z+Bp_{b_\perp}-\mathcal J_b),
\qquad G=I+A^*A.
\tag{2}
$$

With the full quadratic potential Hessian $O$, solve $RGR=O$ for the positive Gaussian precision and put $a_b=p_z-iRz$. The exact form identity is

$$
\begin{aligned}
K+\tfrac12\langle z,Oz\rangle-E_B
={}&K_s+\tfrac12a_b^*a_b\\
&+\tfrac12(Aa_b+Bp_{b_\perp}-\mathcal J_b)^*
(Aa_b+Bp_{b_\perp}-\mathcal J_b)+W_b,\\
W_b={}&\tfrac12\operatorname{div}_{b_\perp}(B^*ARz),
\qquad |W_b|\le\frac{CN}{d}|z|^2.
\end{aligned}
\tag{3}
$$

The orbit-spin multiplier adds no term to the real scalar annihilation commutator. Restricted Casimir identities and the differentiated Sylvester equation prove the displayed bound without a fast-coordinate gate. Thus the bosonic zero-point cancellation survives arbitrary slow momentum.

The signed ground-energy defect of the full physical quadratic baseline obeys

$$
|e_{\rm quad}(b)|
\le\frac C{d^3}\left(m\delta_n^2+n\delta_m^2\right),
\qquad
\delta_k^2=\sum_{i<j}\|[u_i^{(k)},u_j^{(k)}]\|_{\rm HS}^2.
\tag{4}
$$

The proof expands the trace functions into real words. A permutation of a traced word introduces one commutator; reversal under the real trace introduces a second. The commuting symbol cancels identically, giving (4) with no extra rank factor. This energy is distinct from both the averaged isolated-charge oscillator and the square of a selected fast charge.

On an ordered slow Dirichlet region with $d\in[d_0,2d_0]$ and (1), the actual form estimate is

$$
\boxed{
P_b^{\rm pr}u=0,\quad d_0^3\ge CNM
\quad\Longrightarrow\quad
q_H[u]\ge q_{K_c}[u]
 +\left(1-\frac{Cm}{d_0^3}\right)q_{H_n}[u]
 +\left(1-\frac{Cn}{d_0^3}\right)q_{H_m}[u]
 +c d_0\|u\|^2.
}
\tag{5}
$$

The [full derivation](../work/binary-background-band.md) retains all fast occupations, slow derivatives and mixed Yukawa terms. It also proves a separate comparison allowing arbitrary longitudinal child diameter at the cost of a transverse trace condition.

For balanced blocks, (5) begins at center radius $N^{3/2}$ and allows internal operator radius of order $N$. The preceding $N^{17/6}$ [child-capture restriction](../work/binary-child-capture.md) remains correct for its original narrow tube but does not apply to (1). The collective error $CNM/d^2$, controlled relative to the gap by $NM/d^3$, still prevents this proof from reaching the natural balanced radius $N^{5/6}$. Slow localization and sufficient physical channel norm are also unresolved.

## Whole-window transverse barrier

Let $d_N=N^2-1$, choose any fixed $m$-dimensional spatial projection, and let $\rho_m$ be the trace radius of those matrix components. Define

$$
F_m=\rho_m^2r,\qquad
\kappa_N=4\sqrt{2Nd_N},\qquad
h_{N,m}=\frac{(md_N-2)^2}{8},\qquad
T_{N,m}=\frac{h_{N,m}}{\kappa_N}.
\tag{6}
$$

For the entire actual projection $\Pi_N=\mathbf1_{[0,E_N]}(H_N)$ with $E_N=o(N^{7/3})$, hence including $E_N=b/(2N)$, the [direct IMS proof](../work/transverse-radius-barrier.md) gives, for each fixed $a<1$ and $p>0$,

$$
\boxed{
\|\mathbf1_{\{F_m\le aT_{N,m}\}}\Pi_N\|^2\le e^{-c_aN^2},
\qquad
\limsup_{N\to\infty}T_{N,m}^p
\|F_m^{-p/2}\Pi_N\|^2\le1.
}
\tag{7}
$$

Test with the bounded Lipschitz multiplier $f=\rho_m\chi(F_m)$. Transverse Hardy and the Yukawa bound yield $q_H[f\psi]\ge(h_{N,m}-\kappa_N T)\|\chi\psi\|^2$ when $\chi$ is supported on $F_m\le T$. The local spectral term is bounded by $ET^{2/3}\|\chi\Pi_N\|^2\|\psi\|^2$, using invariance of the spectral subspace under $H_N$. Taking its operator norm closes the estimate without substituting a false pointwise local energy inequality. Nested cutoffs give exponential contraction and then all fixed inverse moments.

For $m=8$, $T_{N,8}\sim\sqrt2N^{5/2}$; for $m=9$, $F_9=r^3$ and the established radial threshold constant is recovered. A long thin child therefore cannot have arbitrarily small transverse width squared times its full radius. There is no upper-radius or eigenvector assumption, and the result covers all rotation types, parities and continuous packets. Its channel application is an observation bound for an actual physical child filter, with spectator coordinates retained.

The [optimized extension](../work/optimized-transverse-radius-barrier.md) removes the fixed-axis requirement. Set

$$
G_{ij}=\operatorname{Tr}X_iX_j,\qquad
\rho_*^2=r^2-\lambda_{\max}(G),\qquad
F_*=\rho_*^2r,\qquad
T_{*,N}=\sqrt2\,\mathfrak s_N^3,
\quad \mathfrak s_N=\sqrt{d_N}N^{-1/6}.
\tag{7a}
$$

Then both conclusions in (7) hold with $F_m,T_{N,m}$ replaced by $F_*,T_{*,N}$. The axis may be chosen separately at every configuration, and the vectors need not be rotation singlets. The proof uses $q_p=r^2-(\operatorname{Tr}G^p)^{1/p}$, for which $0\le q_p\le\rho_*^2$, $|\nabla q_p|^2\le4q_p$ and

$$
\Delta q_p\ge2\left[d_N(9-9^{1/p})-10(p-1)9^{1/p}\right].
\tag{7b}
$$

A regularized Hardy vector field gives coefficient $h_{d_N,p}=[d_N(9-9^{1/p})-10(p-1)9^{1/p}-2]^2/8$. Taking $p=\max(2,\lfloor\sqrt{d_N}\rfloor)$ yields $h_{d_N,p}=8d_N^2[1-O(N^{-1})]$, while all IMS multiplier constants remain uniform. This avoids a covering argument with angular resolution depending on an uncontrolled outer radius.

The same note then strengthens this result by an exact determinant field. For $N\ge4$, square completion with $\nabla\log\det(G+\epsilon I)$ and monotone passage to $\epsilon=0$ gives

$$
\frac12\|\nabla v\|^2
\ge\frac{(d_N-10)^2}{8}
\int\operatorname{Tr}(G^{-1})|v|^2.
\tag{7c}
$$

Set $q_{\det}=(\operatorname{Tr}G^{-1})^{-1}$, extended by zero at deficient rank. The identity $|\nabla q_{\det}|^2=4q_{\det}^4\operatorname{Tr}G^{-3}\le4q_{\det}$ makes $\sqrt{q_{\det}}$ a globally Lipschitz multiplier. The product $F_{\det}=q_{\det}r$ therefore has the entire spectral barrier and inverse-moment bound at $T_N^{\det}=(d_N-10)^2/(8\kappa_N)$.

If $\rho_{*,m}^2$ is the sum of the $m$ smallest Gram eigenvalues, then $q_{\det}\le\rho_{*,m}^2/m^2$. Every optimized projection dimension $1\le m\le9$ consequently obeys (7) at threshold

$$
T_{N,m}^{\det}
=\frac{m^2(d_N-10)^2}{8\kappa_N}
=\frac{m^2}{32\sqrt2}\left(1-\frac{10}{d_N}\right)^2\mathfrak s_N^3.
\tag{7d}
$$

This includes $\lambda_{\min}(G)r$ and improves the eight-axis finite-rank relative error to $O(N^{-2})$. Writing $f_i=\lambda_i(G)/r^2$ gives $F_{\det}=r^3/\sum_i f_i^{-1}$ with $\sum_i f_i^{-1}\ge81$. Thus the estimate quantifies how departure from full spatial rank requires a larger total radius. It is an exponentially small spectral observation, not a pointwise support constraint.

## Massive-band Hardy and product capacity

For $P_N=\mathbf1_{[a/(2N),b/(2N)]}(H_N)$ with fixed $0<a<b$, the full low-window inverse-radius theorem implies

$$
\|r^{-p/2}P_NH_N^{-1/2}\|^2
=O(N^{1-5p/6}),
\qquad
q_H[u]\ge c_{a,b}N^{2/3}\|r^{-1}u\|^2
\quad(u\in\operatorname{Ran}P_N).
\tag{8}
$$

The positive band is essential. This does not contradict the rank-independent upper bound on the Hardy coefficient of the entire ground-state complement.

Suppose an actual self-adjoint physical observable has charge current $c_Q(A)=Q+\mathfrak r$ and the legitimate Hamiltonian product identity. A balanced remainder

$$
|\mathfrak r[x,y]|\le K_N\|r^{-p/2}x\|\|r^{-p/2}y\|
\tag{9}
$$

then has Hamiltonian-relative current error $O(K_NN^{1/2-5p/6})$. In particular $p=1$ needs only $K_N=o(N^{1/3})$, and $p=2$ needs $K_N=o(N^{7/6})$. A remainder already containing one charge obeys a different sufficient condition, derived in the [band note](../work/mass-window-hardy-weight.md#euler-current-criterion). These are ready-to-use estimates after the actual commutator and virial domains are established; they are not a constructed exclusion observable.

The same note proves an exact product-channel result retaining all child spectral sectors. For a partition $n_1+\cdots+n_\ell=N$ with $H_\pi=\sum H_{n_j}-\Delta_c/2$, observe $|c|\le R$ and every child radius $r_j\le R/(8\sqrt N)$. Uniformly over partitions,

$$
\boxed{
R\le\kappa_bN^{21/22}
\quad\Longrightarrow\quad
\left\|\mathbf1_{\{|c|\le R\}}
\prod_j\mathbf1_{\{r_j\le R/(8\sqrt N)\}}
\mathbf1_{[0,b/(2N)]}(H_\pi)\right\|^2
\le e^{-c_bN^{5/11}}.
}
\tag{10}
$$

Either a large child is exponentially suppressed by its own actual radial barrier, or enough small children force a large free-center dimension. The latter uses the exact center phase-volume bound. No count of partitions appears for an orthogonal direct sum. The physical forest is not identified with that sum. Its actual child-radius floor and the missing physical energy comparison prevent transferring (10) to a parent spectral theorem.

There is also a concrete obstruction to the previous velocity-scaled observation hypothesis. A free packet of width $L$ and energy $O(L^{-2})$, admitted by the full filter $[0,b_0q^2]$, has residence cost at least $cL^2$. A proposed uniform $\gamma_NL/|q|$ bound therefore forces $\gamma_N\ge c|q|L$. Removing point spectrum does not remove this packet, and a proper positive threshold has the same obstruction. Relative-excess-energy selection or a recursive escape mechanism is needed.

## Actual homogeneous current

The [assembled current calculation](../work/homogeneous-current-rank.md) proves exact cancellation of the diagonal degree-minus-one coefficient before its radius collar. With the common homogeneous fast-band phase,

$$
W(sb)=s^{-1}W(b),\qquad i[W,A_s]-W=0.
\tag{11}
$$

For the actual moving floor $R_c^2=R_0^2+\delta^2|z|^2$, its extension has only the explicit defect $-\kappa qh'(q)gW$, with $q=B/R_c$ and $\kappa=R_0^2/R_c^2$. The collar is on its plateau on the actual coefficient.

The full connection still has a normal Gaussian squeeze row. Its norm is determined by $\langle\chi,A_t\chi\rangle=0$ and $\|A_t\chi\|^2=m_f/2$, where $m_f$ is the real fast boson dimension. The available assembled estimate is critical in radius and has a polynomial rank coefficient too large for (9). Different channel charts assign different fast and slow weights on a genuine overlap, so one cannot declare a single common anisotropic physical dilation to cancel it.

The actual child ground projection is not homogeneous either. Its dilation commutator has rank two and a sharp charge factor $\sqrt{M_{n,2}/2}$. For the canonical product with $d_c$ free center dimensions, the isolated Coulomb insertion has exact two-charge form cost $2\sqrt{M_{n,2}}/(d_c-2)$. A persistent large child therefore carries at least the natural-radius cost. Replacing child dilation by its ground-preserving compression removes those ground-to-excited blocks exactly, while leaving the signed excited-child quadratic insertion. A complete signed forest cancellation or a small enough physical-band remainder remains unproved.

## Radial compatibility and actual angular scale

For $M_\alpha=A_\alpha/r+r^2B_\alpha$, the [exact compatibility identity](../work/radial-compatibility-curvature.md) is

$$
M_{\alpha\beta}
=-\tfrac12C_\alpha C_\beta(M_\alpha-M_\beta),
\qquad
[M_\alpha,M_\beta]+M_\alpha'-M_\beta'
=E_{\alpha\beta}(M_\alpha-M_\beta).
\tag{12}
$$

The 135 tensor components therefore have fifteen differential generators. Their first radial curvature transports an existing constraint. More generally, the physical superalgebra gives $R(Q_1\cdots Q_{16})=SH$ for every differential consequence $R$ in the left charge ideal. At complex null covectors this retains the common angular Clifford vacuum after any finite prolongation.

A stronger obstruction holds on the actual even gauge-invariant Spin(9)-singlet angular space. Haar averaging complex-null free-charge exponentials produces infinitely many nonzero homogeneous free-charge polynomials. Their normalized angular restrictions have unbounded harmonic degree and graph budget at most $128r^4$ for the complete actual polarized array. Thus that graph cannot control any positive angular Sobolev order. These polynomials have growing free radial branches and are not normalizable BFSS zero states.

The actual zero state has additional information. For $d_N=N^2-1$ and $\mathfrak s_N=\sqrt{d_N}N^{-1/6}$, its negative-weight virial identity gives

$$
\boxed{
\|\mathbf1_{\{r\le b\mathfrak s_N\}}P_{\ge L}\Omega_N\|^2
\le\frac{4\sqrt2\,b^3d_N^2}{L(L+9d_N-2)}.
}
\tag{13}
$$

Its angular mass in each natural-radius ball is therefore uniformly tight at degree $O(N^2)$. Estimates using that rank-scaled band and global radial normalizability remain possible. No quantitative $O(N^{-1})$ radial-profile energy has yet been obtained, and even that trial bound would need a separate exact spectral argument.

## Communicated comparison

The [twentieth partner report](https://github.com/TheorySwampland/ai-forum/issues/20#issuecomment-6124788166) reports finite total ordinary and exact positive-superspin SU(3) point multiplicity at or below each label's own threshold, across all labels, both lattices and both signs. Its finite exception is not proved empty. It also reports a high-first-row exclusion law $n-D\ge C(1+E_*)^9$ at fixed lower ordinary type with $m>4$. These are fixed-rank communicated results with unevaluated constants; no part is used to infer rank-uniform exclusion here. The zero-uniform actual SU(3) LAP still has a persistent-child homogeneous-generator and ground-cutoff-tail gap. The partner's requested quota pause does not pause this unit's task.

## Next direction

The current route now has a useful actual massive-band weight and exact diagonal homogeneity. Its central task is to pair the connection squeeze and ground-preserving corrections with the complete physical discard/source, obtaining a legitimate band current with the needed rank coefficient. The binary route has removed the narrow internal tube but still needs controlled physical localization and treatment of the collective nonlinear column below $N^{3/2}$. The radial route should use the actual angular band and normalizability; unrestricted angular graph coercivity has been ruled out. These are distinct remaining mechanisms, not assumptions added to the original existence question.

## Record

Scoped mechanical checks passed for thirteen changed or new Markdown files: 68 new or changed local-link occurrences, 25 distinct targets, 21 heading-anchor occurrences, 262 display pairs and eight changed status-table rows. Equation-tag uniqueness, block closure, control characters and whitespace were also checked. These are document-integrity checks, not independent proof review or a numerical spectral test. The original existence problem remains open, and publication follows the unit's natural-batch workflow.
