# SU(3) low-current domain

The separate [localized child intertwiner](su3-local-child-intertwiner.md) completes the needed local Dini estimate and derives a low-positive-energy physical weighted LAP from the domain result below. Its constants are not uniform through zero, and it makes no arbitrary-positive-energy claim.

Date: 2026-10-12. Status: an actual self-adjoint realization of the parent-filtered assembled current, obtained from the existing first-order extraction estimates and a physical-radius kernel calculation. The separately proved [homogeneous positive-current estimate](su3-homogeneous-positive-current.md) supplies the assembled weak form, so the argument here gives genuine bounded commutators and resolvent $C^1$ regularity. This note does not reproduce its angular cancellation or assert a limiting absorption theorem. These deductions await independent review.

The geometric and domain inputs are [SU(2) adapted Mourre](su2-adapted-mourre.md), [aggregate weak virial](su3-aggregate-weak-virial.md), [homogeneous extraction](su3-homogeneous-extraction.md), and the exact compact fast embeddings of [overlap transition](su3-overlap-transition.md). Only arbitrary-vector form bounds are used below. Eigenstate complementary reconstruction is not used.

## Operator

Write $H=H_3=Q^2$, $\rho=\langle X\rangle$, $\Pi=\Pi_0(H)$, and $P=1-\Pi$. Fix a real $F\in C_c^\infty(\mathbb R)$ with spectral support contained in $[0,\Lambda]$ on the nonnegative spectrum. On the physical smooth core take

$$
\mathcal A_{\rm raw}=\sum_a\chi_aL_a^*a_aL_a\chi_a,
\qquad
a_a=A_2^0+a_y\quad\hbox{in a proper chart},
\qquad
A_2^0=(1-\Pi_{02})A_2(1-\Pi_{02}),
\tag{1}
$$

and let $a_a$ be total Cartan dilation in a regular scalar chart. Cutoffs already included in $L_a$ need not be repeated. Every fast embedding includes the exact physical half-density and its smooth compact fast cutoff. The finite cover and all its inner radii are fixed.

The operator constructed here is the closure of

$$
\boxed{\quad A=F(H)P\mathcal A_{\rm raw}PF(H).\quad}
\tag{2}
$$

It is essentially self-adjoint on the physical compact smooth core, its domain contains $D(\rho)$, and that core and $D(\rho)$ are operator cores. In particular, the construction does not require a self-adjoint sum of the unfiltered overlapping channel generators.

## Weighted norm

The actual raw extraction argument works with

$$
\mathcal W=\{u\in D(Q):\rho Qu\in\mathcal H\}.
\tag{3}
$$

On an annulus $r_a\asymp R$, the absorbed block estimate before homogeneous Hardy is inserted gives

$$
\|S_aL_au\|\le C\bigl(\|Q\tau_{a,+}u\|+R^{-1}\|\tau_{a,+}u\|\bigr).
\tag{4}
$$

The cutoff on the right is slightly enlarged. This is the arbitrary-vector estimate proved by the charge-block absorption in homogeneous extraction. It includes the retained angular cutoff source with its inhomogeneous $R^{-1}\|u\|$ cost.

The free outer kinetic form is a positive summand of $S_a^2=H_2-\Delta_y/2$. The child estimate $\|A_2f\|\le C(\|\langle B\rangle Q_2f\|+\|f\|)$ applies before its extraction-supported input leaves $\langle B\rangle\le CR$. The child ground correction is bounded. Consequently the generator estimate on this annulus is

$$
\|a_aL_au\|\le C\bigl(R\|S_aL_au\|+\|\tau_{a,+}u\|\bigr).
\tag{5}
$$

The same statement holds in a regular chart. Slow radial localization adds only a bounded zeroth-order term when commuted with dilation. Square summation of (4)--(5), with bounded overlap, therefore proves

$$
\boxed{\quad
\|\mathcal A_{\rm raw}u\|\le C\bigl(\|\rho Qu\|+\|u\|\bigr),\qquad u\in\mathcal W.
\quad}
\tag{6}
$$

This includes the domain assertion: the extracted coefficient belongs to the domain of the indicated scalar dilation. Apply compact radial cutoffs first; the weighted charge error satisfies $\rho[Q,\zeta(\rho/R)]u=O(1)\mathbf1_{\rho\asymp R}u$ and tends to zero. Local physical smooth-core approximation then proves convergence in (3), and closedness of the scalar dilation proves (6). No spatial support preservation by a ground or energy projection is required.

## Radius defect of an embedding

For the Nelson calculation first replace $A_2^0$ in (1) by $A_2$, and denote the resulting operator by $\mathcal A_b$. Expanding the existing identity $A_2=I_2a_2I_2^*$ expresses it as a finite sum

$$
\mathcal A_b=\sum_jT_jd_jT_j^*.
\tag{7}
$$

For the outer proper term, $T_j$ is the outer embedding and $d_j=a_y$ acts on the retained variables $(B,y)$. For its internal term, $T_j$ is the actual nested embedding, including the child scalar cutoff, and $d_j=a_x$ acts on $(x,y)$. The regular term has its three-root embedding and total Cartan dilation. Physical cutoffs are absorbed into $T_j$. Isometry of these cutoff embeddings is not asserted or needed.

Let $m_j^2$ be one plus the squared norm of all retained slow coordinates, using the mass-normalized Jacobi convention. In each individual exact slice, gauge reconstruction is unitary in the ambient matrix norm and different color blocks are orthogonal. Thus

$$
\rho^2=m_j^2+|Y_j|^2
\tag{8}
$$

for a single embedding, with the sum of the inner and outer fast squared norms in the nested case. Fixed normalization constants can equivalently be included in these positive quadratic forms. The half-density changes the $L^2$ measure, not the multiplier identity (8). Coordinate changes between distinct charts are not used in this calculation.

Define the radius defect

$$
E_j=\rho^2T_j-T_jm_j^2.
\tag{9}
$$

It is the known fast section multiplied by its fast squared norm. Its $L^2$ norm is controlled by the fourth fast moment. The covariant outer section gives $O(r_a^{-1})$; the inner scalar section gives $O(r_2^{-1})$. Their inner radii are fixed away from zero. For the nested section, integrate the normalized outer fiber first and then use the inner scalar moment. Hence

$$
\|E_j\|\le C,
\qquad
\|m_jT_j^*u\|\le C\|\rho u\|.
\tag{10}
$$

The second bound follows from $m_j\le\rho$ on the kernel support and its bounded fiber norm. Remote fast cutoffs preserve these moment bounds. This is an estimate on a known embedding kernel, not a moment estimate for an unknown complementary vector.

The proof of (5) before multiplication by the final embedding also gives, for each component of (7),

$$
\|d_jT_j^*u\|\le C\bigl(\|\rho Qu\|+\|u\|\bigr).
\tag{11}
$$

In the nested case this is precisely weighted free ellipticity for the child scalar extraction, followed by the product-charge bound. It estimates the extracted dilation itself and does not obtain it by cancelling a nonisometric cutoff embedding.

For a compact smooth $u$, put $f_j=T_j^*u$. Using $T_j^*\rho^2u=m_j^2f_j+E_j^*u$ in the radial commutator gives a scalar principal term and two terms pairing $d_jf_j$ with $E_j^*u$. The scalar coefficient satisfies $|i[d_j,m_j^2]|\le Cm_j^2$. Therefore

$$
\boxed{\quad
\big|\langle\mathcal A_bu,\rho^2u\rangle-\langle\rho^2u,\mathcal A_bu\rangle\big|
\le C\|\rho u\|^2+C\|u\|\bigl(\|\rho Qu\|+\|u\|\bigr).
\quad}
\tag{12}
$$

In particular there is no derivative of $E_j^*u$ in the estimate. Differentiating that extracted error and then demanding an improved graph norm would impose an unnecessary additional hypothesis. Approximation extends (12) whenever its displayed norms and the radial commutator pairings are defined.

## Parent filter and Nelson comparison

The physical charge is first order and $[Q,\rho]$ is bounded multiplication. It commutes with $\rho$. For every Schwartz function $g$, the charge Fourier formula and its iterated Duhamel identity give bounded operators

$$
[\rho,g(Q)],\qquad [\rho,[\rho,g(Q)]].
\tag{13}
$$

Indeed the first and second commutators of $e^{itQ}$ are bounded by $C|t|$ and $C|t|^2$, respectively. Bounded smooth truncations of $\rho$ justify the identity and its limit. Apply this to $g(q)=F(q^2)$ and $g(q)=qF(q^2)$. It follows that

$$
\begin{aligned}
\|\rho F(H)u\|+\|\rho QF(H)u\|&\le C_F\|\rho u\|,\\
\|[F(H),\rho^2]u\|&\le C_F\|\rho u\|.
\end{aligned}
\tag{14}
$$

Higher finite spatial commutators follow in the same way, so a filtered compact smooth vector has every finite spatial moment required in a cutoff justification. This is regularity with respect to multiplication by $\rho$; it does not assert regularity with respect to $A$.

Put $A_{b,F}=F(H)\mathcal A_bF(H)$ initially on $D(\rho)$. It is symmetric and (6) gives $\|A_{b,F}u\|\le C_F\|\rho u\|$. In its radial commutator, commute the filter through $\rho^2$. The extra two terms are bounded by

$$
2\|\mathcal A_bF(H)u\|\,\|[F(H),\rho^2]u\|
\le C_F\|\rho u\|^2.
\tag{15}
$$

Apply (12) to $F(H)u$ and use (14). On the physical compact smooth core $\mathcal D$ this gives

$$
\boxed{\quad
\|A_{b,F}u\|\le C_F\|\rho^2u\|,
\qquad
\big|\langle A_{b,F}u,\rho^2u\rangle-\langle\rho^2u,A_{b,F}u\rangle\big|
\le C_F\langle u,\rho^2u\rangle.
\quad}
\tag{16}
$$

The physical core is a core for the self-adjoint multiplication operator $N=\rho^2\ge1$. These are the hypotheses of the Nelson commutator theorem, so $A_{b,F}|_{\mathcal D}$ is essentially self-adjoint. A precise statement of the criterion used is Theorem A(i) in [Takaesu, arXiv:1007.0544](https://arxiv.org/pdf/1007.0544). The stronger bound by $\|\rho u\|$ and density of $\mathcal D$ in $D(\rho)$ show that its closure contains the stated operator on $D(\rho)$, and that $D(\rho)$ is also an operator core.

## Ground correction

The child correction $D_2=A_2^0-A_2$ is bounded and self-adjoint by the existing ground-domain calculation. Its insertion into the finite proper-channel sum produces a bounded self-adjoint physical operator

$$
\mathcal B=\mathcal A_{\rm raw}-\mathcal A_b.
\tag{17}
$$

It is not finite rank on the parent space, because the outer factor is retained, but boundedness is all that is needed here. Thus $A_F=A_{b,F}+F(H)\mathcal BF(H)$ is self-adjoint on the same domain, with the same cores.

Every parent ground vector belongs to $D(\rho)$ by the established moments $\rho^s\phi\in L^2$ for $s<5/2$. Finite dimensionality then implies that $A_F\Pi$ is bounded finite rank. Hence

$$
A=PA_FP
=A_F-\Pi A_F-A_F\Pi+\Pi A_F\Pi
\tag{18}
$$

is a bounded self-adjoint perturbation of $A_F$, with domain $D(A_F)$, and $A\Pi=\Pi A=0$. Equation (18) agrees with (2) on $D(\rho)$. Neither $\Pi$ nor $F(H)$ is assumed to preserve a channel cone. The parent finite-rank correction has energy support in the fixed support of $F$; therefore its charge and Hamiltonian commutators are bounded as well.

## Weak commutator and regularity

The separate [assembled-current calculation](su3-homogeneous-positive-current.md) establishes, in particular on the fixed parent window and its ground-orthogonal weighted core,

$$
\mathfrak c_Q(\mathcal A_{\rm raw})[x,y]
=\langle x,Qy\rangle+\mathfrak r[x,y],
\qquad
|\mathfrak r[x,y]|\le C_\Lambda\|Qx\|\,\|Qy\|.
\tag{19}
$$

The weaker fixed-window estimate $|\mathfrak c_Q(\mathcal A_{\rm raw})[x,y]|\le C_\Lambda\|x\|\|y\|$ is already sufficient for the following regularity assertion. Set $G=PF(H)$. Since $GQ=QG$, the actual current of (2) is

$$
\mathfrak c_Q(A)[u,v]
=\mathfrak c_Q(\mathcal A_{\rm raw})[Gu,Gv]
=\langle u,B_Qv\rangle,
\qquad B_Q=B_Q^*\in\mathcal B(\mathcal H).
\tag{20}
$$

This is Riesz representation of a bounded form, with $B_Q=E_\Lambda B_QE_\Lambda$ and $E_\Lambda=\mathbf1_{[0,\Lambda]}(H)$. To identify it as an operator commutator one also uses the domain already proved; a bounded weak form alone would not supply that step.

For $z\notin\mathbb R$, the charge resolvent $R_Q(z)$ preserves $D(\rho)$, because

$$
[\rho,R_Q(z)]=R_Q(z)[Q,\rho]R_Q(z)
\tag{21}
$$

is bounded. It maps that core into $D(Q)\cap D(\rho)$ and $QR_Q(z)D(\rho)\subset D(\rho)$. The weak resolvent identity derived from (20) therefore holds on an $A$-core, with bounded right-hand side

$$
i[R_Q(z),A]=-R_Q(z)B_QR_Q(z).
\tag{22}
$$

Core approximation extends this identity to $D(A)$: the bounded right-hand side shows $R_Q(z)D(A)\subset D(A)$ and identifies the commutator there. Thus $Q\in C^1(A)$ in the usual resolvent sense. This argument does not presume global $A$-invariance of $D(Q)$ before proving the resolvent criterion.

The Hamiltonian weak identity and the fixed energy support now give

$$
\boxed{\quad
B_H:=i[H,A]=QB_Q+B_QQ\in\mathcal B(\mathcal H),
\qquad \|B_H\|\le2\sqrt\Lambda\,\|B_Q\|.
\quad}
\tag{23}
$$

The Hamiltonian resolvent preserves $D(\rho)$ as well, by factorization into charge resolvents. The same core argument proves $H\in C^1(A)$ and

$$
i[(H-z)^{-1},A]=-(H-z)^{-1}B_H(H-z)^{-1}.
\tag{24}
$$

These are genuine bounded-operator commutators. Norm differentiability under $A$-conjugation is a stronger assertion and does not follow merely from their boundedness.

If $F=1$ on $[0,\delta]$ and (19) holds, its Hamiltonian version on $E_{(0,\delta]}(H)\mathcal H$ is

$$
\big|\langle u,(B_H-2H)u\rangle\big|
\le2C_\Lambda\|Hu\|\,\|Qu\|
\le2C_\Lambda\sqrt\delta\,q_H[u].
\tag{25}
$$

The construction of $A$ and the domain argument thus permit an actual low-energy positive commutator once the assembled estimate (19) has been established. They do not establish (19) by themselves.

## Propagation boundary

The domain estimate already gives the spatial comparison that a future $A$-weighted resolvent estimate would need:

$$
\boxed{\quad \langle A\rangle^s\rho^{-s}\in\mathcal B(\mathcal H),\qquad 0\le s\le1.\quad}
\tag{26}
$$

Indeed (6), (14), and the bounded ground corrections give $A\rho^{-1}$ bounded, which proves the endpoint $s=1$; complex interpolation proves the intermediate exponents. No additional spectral multiplier is needed, since $A$ already contains the fixed parent filter.

A limiting absorption theorem still needs adequate regularity of the first resolvent commutator under $A$-conjugation. A sufficient next estimate is the Dini condition

$$
\int_0^1
\frac{\|e^{itA}Ce^{-itA}-C\|}{t}\,dt<\infty,
\qquad C=i[(H+1)^{-1},A].
\tag{27}
$$

One way to prove it is a decomposition $C=C_{\rm main}+T$, with a controlled commutator for $C_{\rm main}$ and actual truncations satisfying $\|T-T_R\|\le CR^{-\epsilon}$ and $\|AT_R\|+\|AT_R^*\|\le CR^M$. The SU(2) resolvent argument supplies this pattern, but the SU(3) domain calculation above does not yet supply those truncations for its assembled angular residual. A fixed-energy homogeneous bound on the residual, or its bounded representation in (20), is not a substitute for (27).

The result established here is self-adjointness of the concrete current (2). The now completed weak-current input also establishes $C^1$ regularity and the bounded first commutator, with the exact low-energy implication (25). The [regularity companion](su3-low-current-dini.md) proves Dini estimates for globally decaying errors and records the remaining lifted child input. No SU(3) limiting absorption or absence-of-singular-continuous-spectrum conclusion is drawn.
