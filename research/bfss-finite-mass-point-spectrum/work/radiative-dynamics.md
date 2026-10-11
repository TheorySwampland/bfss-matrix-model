# Long-distance dynamics in the mass window

Status: exact algebra and packing estimates for the known one-loop effective symbol, with its perturbative and analytic scope kept explicit. Written 2026-10-12. No positive point-spectrum exclusion or exact decay amplitude is established.

## Result

The spin-independent BFSS interaction proportional to \(v^4/r^7\) is attractive in the Hamiltonian and contributes with a negative sign to the dilation commutator. Its scalar-channel symbol is nevertheless uniformly small relative to kinetic energy \(O(N^{-1})\) at large pair separation. The full known supersymmetric order-four symbol has additional spin terms through \(r^{-11}\). An elementary nine-dimensional packing estimate controls their rank dependence: on a kinetic phase-space cutoff \(T\le b/(2N)\), their mass-scale symbol is \(o(1)\) if the minimum separation satisfies \(\rho_N/N^{2/11}\to\infty\).

These are statements about the finite-order effective symbol. They are not bounds on the exact BFSS Feshbach remainder. In particular, neither a kinetic cutoff nor a minimum-separation bound is known for all eigenstates in #70. Ordering, field redefinition, operator domains, and higher derivative terms cannot be omitted when promoting the calculation to an operator estimate.

A separate physical limitation is decisive for the proposed decay calculation: the cited one-loop interaction is an instantaneous exchange with zero longitudinal momentum. It does not compute the energy-carrying block-emission amplitude needed to decide whether an embedded BFSS state has nonzero width.

## Source and normalization

For separated diagonal scalar centers \(c_a\in\mathbb R^9\), with \(\sum_a c_a=0\), the canonical kinetic term is

\[
 L_2=\frac12\sum_a|\dot c_a|^2.
\]

The spin-independent one-loop term, in the corresponding root-separation convention, is

\[
 L_4=\frac{15}{16}\sum_{a<b}
 \frac{|\dot c_a-\dot c_b|^4}{|c_a-c_b|^7}.
 \tag{1}
\]

The coefficient follows by putting commuting scalar blocks into the one-loop \(F^4\) expression of [Kabat–Taylor, hep-th/9712185v3, §2, equations (1)–(2)](https://arxiv.org/html/hep-th/9712185#S2): only the \(24F_{0i}F_{0i}F_{0j}F_{0j}\) term remains, giving interaction potential \(-15v^4/(16r^7)\). At one loop each off-diagonal root pair contributes independently.

The full two-body supersymmetric completion has terms with \(4-j\) powers of velocity, \(2j\) fermions, and \(j\) spatial derivatives of \(r^{-7}\), for \(j=0,\ldots,4\). [Nicolai–Plefka, hep-th/0001106v2, equations (6)–(8)](https://arxiv.org/html/hep-th/0001106v2#S0.E6) exhibits this completion for constant velocity and fermions, modulo total derivatives and field redefinitions. The source explicitly discusses the absence of a complete off-shell formulation. The finite-rank nonrenormalization result of [Sethi–Stern, hep-th/9903049v2](https://arxiv.org/abs/hep-th/9903049v2) constrains the eight-fermion completion of the order-four term; it is not an exact spectral or remainder theorem.

The estimates below use (1) and the displayed degree structure. They do not assume convergence of the effective-action expansion.

## Scalar symbol and rank cancellation

Set

\[
 r_{ab}=|c_a-c_b|,\qquad
 T=\frac12\sum_a|p_a|^2,\qquad
 \sum_a p_a=0.
\]

To first order in the derivative correction, the Legendre transform changes the sign of the interaction:

\[
 h_{4,0}(c,p)=-\frac{15}{16}
 \sum_{a<b}\frac{|p_a-p_b|^4}{r_{ab}^7}.
 \tag{2}
\]

Indeed, write \(L(v)=\tfrac12|v|^2+\lambda L_4(v)\). Then \(v=p-\lambda\partial L_4(p)+O(\lambda^2)\), and \(p\cdot v-L(v)=\tfrac12|p|^2-\lambda L_4(p)+O(\lambda^2)\). This derivation is for the commuting classical momentum symbol; no ordering prescription has yet been selected.

There is a useful exact identity. With

\[
 S=\sum_a|p_a|^2=2T,\qquad
 M=\sum_a p_ap_a^T,
\]

one has

\[
 \boxed{\displaystyle
 \sum_{a<b}|p_a-p_b|^4
 =N\sum_a|p_a|^4+S^2+2\operatorname{Tr}M^2
 \le(N+3)S^2.
 }
 \tag{3}
\]

Expanding each fourth power gives the equality; the terms linear in \(p_a\cdot p_b\) reduce using \(\sum_a p_a=0\). The inequality uses \(\sum_a|p_a|^4\le S^2\) and \(\operatorname{Tr}M^2\le(\operatorname{Tr}M)^2=S^2\).

If every pair separation is at least \(\rho\), equations (2)–(3) imply

\[
 |h_{4,0}|\le\frac{15}{4}(N+3)\rho^{-7}T^2.
\]

Thus on \(T\le b/(2N)\),

\[
 \boxed{\displaystyle
 \frac{|h_{4,0}|}{T}
 \le\frac{15b}{8}\left(1+\frac3N\right)\rho^{-7}.
 }
 \tag{4}
\]

The zero-kinetic point is interpreted by continuity. The \(N^2\) pair count does not produce a rank loss in this scalar symbol estimate at the specified energy scale.

For two scalar blocks of sizes \(n\) and \(m\), put \(N=n+m\), \(\nu=nm/N\), and let \(r\) be their physical separation. The relative Lagrangian is \(\nu v^2/2+(15/16)nmv^4/r^7\). The same Legendre calculation gives

\[
 H_0=\frac{p^2}{2\nu},\qquad
 H_4=-\frac{15nm}{16\nu^4}\frac{p^4}{r^7},\qquad
 \frac{|H_4|}{H_0}
 =\frac{15N^2}{4nm}\frac{H_0}{r^7}.
 \tag{5}
\]

At \(H_0\le b/(2N)\), this is at most \((15b/8)N/(nm r^7)\). Balanced blocks give an additional factor \(N^{-1}\); emission of a fixed-size block need not. These are still elastic-channel symbols.

## Spin completion and geometric pair count

Let \(h_{4,j}(c,p)\) denote a matrix-symbol representative of the known term with \(2j\) slow fermions. The relative fermions for a scalar pair have rank-independent CAR normalization. Their finite Clifford algebra gives constants \(C_j\), independent of \(N\), such that

\[
 \|h_{4,j}(c,p)\|_{\rm op}
 \le C_j\sum_{a<b}
 \frac{|p_a-p_b|^{4-j}}{r_{ab}^{7+j}},
 \qquad j=0,\ldots,4.
 \tag{6}
\]

This is a pointwise finite-dimensional matrix bound for the effective symbol. The constants absorb the fixed nine-dimensional gamma contractions, derivatives of \(r^{-7}\), and relative-fermion normalization. Shared fermions between pairs do not invalidate the triangle inequality used in (6).

A geometric estimate improves the naive count of \(N(N-1)/2\) terms. Suppose \(N\) points in \(\mathbb R^9\) have minimum separation \(\rho\). For each fixed point, order the other distances as \(r_1\le\cdots\le r_{N-1}\). The disjoint balls of radius \(\rho/2\) centered at the points within distance \(r_k\) fit in a ball of radius \(r_k+\rho/2\). Since \(r_k\ge\rho\),

\[
 k+1\le(1+2r_k/\rho)^9\le(3r_k/\rho)^9.
\]

Therefore, for every \(s>0\),

\[
 \sup_a\sum_{b\ne a}r_{ab}^{-s}
 \le3^s\rho^{-s}\sum_{k=1}^{N-1}k^{-s/9}
 \le C_s\rho^{-s}
 \begin{cases}
 N^{1-s/9},&s<9,\\
 1+\log N,&s=9,\\
 1,&s>9.
 \end{cases}
 \tag{7}
\]

In particular the static eight-fermion term has pair sum \(O(N\rho^{-11})\), not merely \(O(N^2\rho^{-11})\). This improvement uses separation and spatial dimension, not a cancellation between different fermion terms.

For completeness, set \(R_s=\sup_a\sum_{b\ne a}r_{ab}^{-s}\). The weighted momentum sums obey

\[
 \sum_{a<b}|p_a-p_b|^2r_{ab}^{-s}\le4TR_s,
 \qquad \max_{a<b}|p_a-p_b|\le2\sqrt T.
\]

For degrees \(d\ge2\), these give

\[
 \sum_{a<b}|p_a-p_b|^d r_{ab}^{-s}
 \le4T(2\sqrt T)^{d-2}R_s.
 \tag{8}
\]

For degree one, weighted Cauchy–Schwarz gives

\[
 \sum_{a<b}|p_a-p_b|r_{ab}^{-s}
 \le\sqrt{2NT}\,R_s,
 \tag{9}
\]

and degree zero gives \(\sum_{a<b}r_{ab}^{-s}\le NR_s/2\).

Combining (6)–(9) on \(T\le b/(2N)\) proves the explicit mass-scale bound

\[
 \boxed{\displaystyle
 N\left\|\sum_{j=0}^4h_{4,j}(c,p)\right\|_{\rm op}
 \le C_b\left[
 N^{-7/9}\rho^{-7}
 +N^{-7/18}\rho^{-8}
 +(1+\log N)\rho^{-9}
 +N\rho^{-10}
 +N^2\rho^{-11}
 \right].
 }
 \tag{10}
\]

In particular, if \(\rho_N/N^{2/11}\to\infty\), the right side tends to zero. The static eight-fermion term is the largest term in this sufficient estimate. No uniform sign or cancellation of that term has been assumed.

Equation (10) is stronger than the crude minimum-separation bound \(N^3\rho^{-11}\) for the mass-scaled static term. It does not show that a BFSS eigenstate satisfies the separation premise. Large total matrix radius does not imply a large minimum pair separation.

## Dilation sign and ordering limitation

For the scalar dilation symbol \(a(c,p)=c\cdot p\), the kinetic term has dilation weight \(-2\). Every displayed order-four term has weight \(-11\): its momentum degree is \(4-j\), while its inverse-distance degree is \(7+j\). In a chosen homogeneous effective-Hamiltonian representation,

\[
 \{a,h_{\mathrm{eff}}\}=2T+11h_4+\text{higher terms}.
 \tag{11}
\]

For the spin-independent term, \(h_{4,0}\le0\), so this is a negative correction to the free positive commutator. Equation (4) can make that correction small on its specified phase-space region; it cannot turn it into a positive term.

The analogous commutator for the Weyl quantization of a fixed homogeneous symbol has exactly the same factor eleven, because the dilation symbol is quadratic and the higher Moyal brackets vanish. This fact does not establish that the exact BFSS reduced Hamiltonian is that Weyl operator. Local momentum cutoffs, collision cutoffs, the quantization of the spin completion, acceleration terms removed by field redefinitions, and the exact Feshbach transformation all require their own control. A bound for a finite-order matrix symbol is not automatically an operator-norm bound in a dimension growing with rank.

The full spin completion also supplies no positive sign for the correction. In fermionic Weyl quantization, positive-degree Grassmann monomials become antisymmetrized Clifford monomials and have zero finite-dimensional Clifford trace. The spin-dependent contribution is therefore traceless in that representation. In particular it cannot compensate the strictly negative spin-independent trace to make the complete order-four symbol positive semidefinite wherever the latter is nonzero.

A small adiabatic velocity parameter does not settle the omitted terms. On the kinetic cutoff, \(\max|p_a-p_b|/\rho^2=O(N^{-1/2}\rho^{-2})\), but the standard loop-counting combination can involve \(N/\rho^3\). The sufficient symbol scale \(\rho\gg N^{2/11}\) does not force the latter to be small. Nonrenormalization of the order-four invariant leaves higher derivative interactions and uniform remainder estimates unresolved.

## Radiation is a different matrix element

The one-loop interaction above preserves the chosen asymptotic block partition. Its supergravity comparison uses exchange with zero longitudinal momentum. [Kabat–Taylor, hep-th/9712185v3, §3](https://arxiv.org/html/hep-th/9712185#S3) explicitly separates this instantaneous field from energy loss: outgoing energy requires quanta with nonzero longitudinal momentum. Thus neither a time-dependent membrane stress tensor in that potential nor a nonzero \(v^4/r^7\) coefficient computes the decay of an \(N\)-block state into smaller outgoing blocks.

This prevents extracting an exact radiation width for a principal-embedding positive level from the known coefficient. The formal collective level is not an exact full BFSS eigenstate, and its breakup overlap with products of proper-block zero modes is not among the elastic one-loop data. The missing quantity is an exact on-shell transition form factor, including its possible zeros.

The [supersymmetry radiation calculation](radiative-susy.md) identifies that quantity more precisely. For a supersymmetry-covariant two-block map from a compatible core multiplicity type, sixteen charges reduce the width to

\[
 \Gamma_{\mathrm{two}}(E)
 =\pi(2E)^{7/2}
 \mathbf1_{256}\otimes\mathbf1_{V_\ell}
 \otimes g_\ell(E)^*g_\ell(E).
\]

The positive phase-space factor does not prove injectivity of \(g_\ell(E)\). Multiple fragmentation channels leave the joint kernel of their reduced maps. A bare geometric Feshbach projection does not automatically satisfy these Ward identities; that note records the exact block-charge defect.

The useful next analytic target remains an actual channel reduction with a controlled commutator and a nonzero on-shell form factor. Equations (4) and (10) give explicit tests that such a reduction should satisfy in the separated, low-momentum regime. They neither provide the reduction nor remove the collision and core regions from the original question.
