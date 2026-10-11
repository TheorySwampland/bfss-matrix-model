# Window exclusion through a corrected channel charge

## Status

This batch produces an exact local dilation identity, an algebraic cancellation in the leading channel Hamiltonian, and a conditional dynamical theorem that would exclude the massive window. The theorem is not yet proved to apply globally to BFSS. Its unproved hypothesis is an exact channel reduction with quantitative control of the charge remainder and its dilation derivative, uniformly through cluster collisions and in rank.

The main useful reduction is the following. After an exact reduction to a free center charge plus a remainder, a positive eigenvalue can only satisfy

$$
\varepsilon\le\frac{b_N^2}{(1-2a_N)^2},
\tag{1}
$$

provided the remainder and its commutator obey the relative bound specified below, with $a_N<1/2$. Consequently, $\sup_N a_N<1/2$ and $Nb_N^2\to0$ force every such branch to have $2N\varepsilon\to0$. This conclusion addresses the strictly positive finite-mass accumulation question directly; it does not require exclusion of mass-zero accumulation.

The accepted source throughout is the September 24, 2026 threshold manuscript at commit `adc7f1241b42e322a6451854ab7e4b4c146bf78a`. The source's fixed-rank assertions are adopted at the authority specified in [input/README.md](../input/README.md); no audit is undertaken. The previously established [interior escape](interior-escape.md) is used without re-derivation.

## Conditional dynamical theorem

Let $D_{0,N}$ be a self-adjoint free center Dirac operator, including the finite-dimensional center fermion fiber and the required permutation symmetry. Let $A_N$ be its dilation generator, with

$$
i[D_{0,N},A_N]=D_{0,N}.
$$

Suppose a normalized nonzero vector $u$ solves an exact reduced equation

$$
F_N(\lambda)u=\lambda u,
\qquad
F_N(\lambda)=D_{0,N}+R_N(\lambda),
\tag{2}
$$

where the parameter $\lambda\ne0$ is fixed while taking the dilation commutator. Assume:

* The self-adjoint reduced operator and $A_N$ satisfy a virial theorem on $u$, so $\langle u,i[F_N(\lambda),A_N]u\rangle=0$.
* The vector belongs to the domains needed for the following bound, which holds with nonnegative constants $a_N,b_N$:

$$
\|R_N(\lambda)u\|+
\|i[R_N(\lambda),A_N]u\|
\le a_N\|D_{0,N}u\|+b_N\|u\|.
\tag{3}
$$

If $a_N<1/2$, then

$$
|\lambda|\le\frac{b_N}{1-2a_N}.
\tag{4}
$$

To prove this, put $s=\|D_{0,N}u\|$. Equation (2) and (3) give

$$
s\le|\lambda|+a_Ns+b_N.
$$

The virial identity can be written as

$$
0=\lambda+
\left\langle u,
\bigl(i[R_N(\lambda),A_N]-R_N(\lambda)\bigr)u
\right\rangle,
$$

so $|\lambda|\le a_Ns+b_N$. Combining the two inequalities gives $(1-2a_N)|\lambda|\le b_N$.

For BFSS, any eigenvalue $h_N\psi=\varepsilon\psi$ with $\varepsilon>0$ yields an eigenvector of any fixed undeformed unit-spinor charge $D_{N,u}$ with eigenvalue $\lambda=\sqrt\varepsilon$ or $-\sqrt\varepsilon$. This follows from $D_{N,u}^2=h_N$ and the two spectral projections of $D_{N,u}$ on the corresponding $h_N$ eigenspace. Thus (4) yields (1) whenever an exact reduction of this eigenvector satisfies the hypotheses.

The exactness requirement has a concrete formulation. In a decomposition $P+Q=1$, if $QDQ-\lambda$ has a bounded inverse and the Schur reduction is valid on the operator domains, the projected vector $u=P\psi$ is nonzero and satisfies

$$
\left[PDP-PDQ(QDQ-\lambda)^{-1}QDP\right]u
=\lambda u.
\tag{5}
$$

Equation (5), rather than a small quasimode residual, is the required effective equation. If $P\psi=0$, invertibility of the closed block would force $\psi=0$. A small residual in norm alone cannot replace (5): the virial calculation would also need control of its pairing with the generally unbounded conjugate operator.

The virial premise is substantive. A formal differential commutator does not by itself justify its expectation on an eigenvector outside $D(A_N)$. This distinction is treated explicitly by [Georgescu and Gérard, *On the Virial Theorem in Quantum Mechanics*](https://doi.org/10.1007/s002200050758). A scale-dependent strict positive-commutator estimate is a viable mechanism near a gapless threshold in other models; for example, [Fröhlich, Griesemer and Sigal, Theorem 1](https://arxiv.org/pdf/math-ph/0611013) prove an estimate proportional to the energy-window scale for nonrelativistic QED. Those QED hypotheses are not asserted for BFSS.

## Exact scalar-channel identity

Work on an all-scalar, separated-center slice of the accepted source, in its flat slice measure. Write $c$ for the traceless scalar centers and $z$ for the off-diagonal slice coordinates. The slice is defined using a fixed spatial direction $e$ in which the scalar center projections are distinct. The identities below hold on compactly supported test sections in a conical subchart; cutoffs and gluing are not yet included.

Set the coupling to one and the mass to zero in the source's [exact slice formula](../input/openai/threshold-bound-state/sections/04-fast-analysis.tex), `fast:E-coordinate`, `fast:R-coordinate`, and `fast:density-term`. Denote its charge by $D$. It decomposes exactly as

$$
D=E+B+C.
\tag{6}
$$

Here $E$ is the source's fast oscillator charge. The operator $B=D_s+G$ contains the free slow charge $D_s$ and the quadratic $zz$ multiplier, the $zp_z$ gauge term, the orbit-spin term, and the slice-density term. The remaining mixed derivative is

$$
C=-\sum_{A,r}\theta_f^A(A_e)
\left\langle\Pi_0[w_A(c),z_r],p_{c_r}\right\rangle,
\qquad w_A(c)=-K_e(c)^{-1}n_A.
\tag{7}
$$

The index $r$ here runs over the spatial directions perpendicular to $e$, as in the source; it is not the full matrix radius. The source's density $j(c)=|\det K_e(c)|$ depends only on $c_e$, so the density conjugation adds its stated slow multiplication term to $G$ and adds no further term to (7).

Consider the dilation

$$
c\mapsto sc,\qquad z\mapsto s^{-1/2}z,
\qquad
A=A_c-\tfrac12A_z,
\tag{8}
$$

where $A_c$ and $A_z$ are the symmetric Euclidean dilation generators in flat measure. The slow centers expand while the fast oscillator width contracts. Because $w_A(sc)=s^{-1}w_A(c)$, the terms have the following homogeneity weights:

| Operator | Weight under (8) |
| --- | --- |
| $E$ | $1/2$ |
| $B=D_s+G$ | $-1$ |
| $C$ | $-5/2$ |

For the density term, $j(sc)=s^{\dim\mathfrak n}j(c)$ makes $\nabla\log j$ homogeneous of degree $-1$. Thus it has the same weight as the other terms of $G$.

With the convention that a homogeneous operator of weight $w$ obeys $i[T,A]=-wT$, (6) gives

$$
i[D,A]=-\tfrac12E+B+\tfrac52C.
\tag{9}
$$

Since the physical Hamiltonian is $H=D^2$, one obtains the exact local identity

$$
\boxed{\quad
i[H,A]=2H-\tfrac32\{D,E\}+\tfrac32\{D,C\}.
\quad}
\tag{10}
$$

Equation (10) includes the gauge and density terms. It is not yet a positive estimate: the fast anticommutator has no useful sign. Ordinary total-coordinate dilation would instead give $2K-4V-F$, which also lacks the required sign.

## Leading cancellation

Let $P$ project onto the neutral fast vacuum of $E$, and put $Q=1-P$. The source's fast-line lemma supplies this line and the inverse of $E$ on its complement on each fixed compact separated-center chart. Its [diagonal-compression lemma](../input/openai/threshold-bound-state/sections/04-fast-analysis.tex), `lem:diagonal-compression`, identifies $PBP$ with $D_s$ in the normalized vacuum section.

The leading fast Hamiltonian and its first coupling to the vacuum are

$$
H_f=E^2,\qquad W=\{E,B\}.
$$

The direct Hamiltonian compression at weight $-2$ is $PB^2P$: the other term at this weight, $P\{E,C\}P$, vanishes. Keeping $PB^2P$ alone would retain an unwanted contribution from excursions outside the vacuum line.

Second-order elimination cancels it algebraically. Since $WP=EBP$, one has

$$
\begin{aligned}
PW(QE^{-2}Q)WP
&=PBE(QE^{-2}Q)EBP\\
&=PBQBP.
\end{aligned}
$$

Therefore the corrected leading compression is

$$
\boxed{\quad
PB^2P-PBQBP=(PBP)^2=D_s^2.
\quad}
\tag{11}
$$

This is an exact algebraic identity for the indicated leading terms on channel test sections. It explains why the leading effective Hamiltonian is free even though direct compression alone need not look free. It is not an estimate on the omitted terms, and it does not establish a full Schur reduction at the energy of an embedded eigenvalue.

At charge level, put

$$
R_f=QE^{-1}Q,\qquad S=PBR_f-R_fBP,
\qquad U=e^S.
\tag{12}
$$

The operator $S$ is anti-Hermitian and has weight $-3/2$. Its slow derivative symbol vanishes: slow Clifford multiplication preserves the fast vacuum projection, so the slow derivative in $QBP$ differentiates that projection rather than the test function. Consequently, on a fixed chart, $S$ is a bounded finite-rank operator on the fast fiber. Algebraically,

$$
[E,S]=-PBQ-QBP,
$$

which cancels the leading off-diagonal part of $B$ in $U^*DU$. The corrected conjugate is $A_{\mathrm{dr}}=UAU^*$. Remaining charge terms begin at weight $-5/2$. The source's [corrected test lift](../input/openai/threshold-bound-state/sections/05-lifts.tex), `lift:correction`, uses the same reduced-fast-inverse mechanism. Its result is convergence for each fixed finite family of tests at fixed rank, not the uniform operator estimate (3).

## Quantitative target

The charge calculation identifies a concrete sufficient estimate to seek. Let $\rho$ denote the minimum relevant center separation in the chosen chart. It is not the full matrix radius. A useful bound on the exact reduced remainder would have the form

$$
\|R_N(\lambda)u\|+
\|i[R_N(\lambda),A_s]u\|
\le
\alpha_N\rho^{-3/2}\|D_su\|
+\beta_N\rho^{-5/2}\|u\|,
\tag{13}
$$

with suitable control of the eliminated block and with the same bound after localization and chart matching. The two powers follow from the first correction's weight $-3/2$ and the charge remainder's weight $-5/2$; their appearance in (13) is a quantitative hypothesis, not a proved BFSS norm bound.

If a globally valid reduction places the relevant state in a region with $\rho\ge\rho_N$, then the conditional theorem applies with

$$
a_N=\alpha_N\rho_N^{-3/2},\qquad
b_N=\beta_N\rho_N^{-5/2}.
$$

In particular, sufficient conditions for massive-window exclusion are

$$
\limsup_N\alpha_N\rho_N^{-3/2}<\tfrac12,
\qquad
N\beta_N^2\rho_N^{-5}\longrightarrow0.
\tag{14}
$$

For example, if one could use $\rho_N=N^\gamma$ and had $\alpha_N=O(N^p)$, $\beta_N=O(N^q)$, the stronger convenient conditions would be

$$
\tfrac32\gamma>p,
\qquad
5\gamma>2q+1.
\tag{15}
$$

No such rank bound for $\alpha_N$ or $\beta_N$ has been established. The accepted chart estimates allow constants depending on rank, on inverse spectral gaps of the slice, and on oscillator moments. Their convergence on fixed test families does not bound the remainder or its dilation derivative on an entire shrinking spectral window.

## Globalization and the core

The moment-free interior theorem can remove certain localization defects from a future positive-commutator construction. It cannot by itself provide the construction.

To make this precise, fix a sufficiently small constant $c>0$, set $R_N=cs_N$ with $s_N=\sqrt{N^2-1}\,N^{-1/6}$, and take a cutoff $\eta_N$ equal to one on $r\le2R_N$, supported in $r\le4R_N$. Choose $4c<3/8$. For an exact eigenvector in a fixed massive window, the interior theorem gives probability $O(N^{-4})$ in the support. Local IMS and $|F(x)|\le24\sqrt{Nd}\,r$ then give

$$
\langle\eta_N\psi,(K+V)\eta_N\psi\rangle
\le C\bigl(\varepsilon+R_N^{-2}+\sqrt{Nd}R_N\bigr)
\int_{r\le4R_N}|\psi|^2
=O(N^{-5/3}).
\tag{16}
$$

Thus a core commutator defect bounded, with a rank-independent coefficient, by the localized kinetic and quartic terms and by

$$
\left(1+\frac{d^2}{R_N^2}+\sqrt{Nd}R_N\right)
\int_{r\le2R_N}|\psi|^2
$$

has expectation $O(N^{-5/3})=o(N^{-1})$. A virial-regular global conjugate satisfying

$$
\langle\psi,i[h_N,A_N]\psi\rangle
\ge c_0\varepsilon-o(N^{-1}),\qquad c_0>0,
\tag{17}
$$

after accounting for defects of this kind would exclude the window. This is a usable globalization criterion: ordinary local differential errors of the stated size are harmless on exact candidate eigenvectors. At the smaller radius $N^\gamma$, $\gamma<5/6$, the dyadic estimate suppresses polynomial-rank core defects even more strongly.

However, the existing exterior charge estimate cannot simply be joined to that smaller-radius argument. [Necessary growth of the exterior radius](exterior-radius.md) proves, using the accepted zero state, that any fixed positive exterior charge coefficient requires

$$
\liminf_N R_{N,\mathrm{ext}}/s_N\ge3/8.
$$

There is therefore an uncontrolled transition region at the natural radius scale. A global conjugate satisfying (17) must treat that region by a new argument, or incorporate the zero-state sector in a way the existing weighted exterior inequality does not. Shrinking its starting radius to $o(s_N)$ is impossible with a fixed positive coefficient.

## Collision and threshold obstruction

Three issues prevent the present local calculation from deciding #70.

* **Separation is not radius.** A configuration can have arbitrarily large total radius while several centers coincide or while a nonabelian block remains internally extended. Interior escape gives no lower bound on the $\rho$ in (13). Cutoffs excluding such collisions have support extending to infinity; their errors are not core errors covered by (16).
* **Proper blocks retain internal energy.** On a proper-cluster chart the leading Hamiltonian is $T_{\mathrm{center}}+\sum_\alpha h_{n_\alpha}$. A dilation of only the centers has commutator $2T_{\mathrm{center}}$, not twice the full energy. On an internal eigenchannel with threshold $\tau$, the coefficient is $2(\varepsilon-\tau)$. The accepted uniqueness of the zero state does not exclude positive internal thresholds or establish a gap above zero in the full positive point spectrum. Growing block ranks create an additional uniformity problem. Projecting every block onto its zero state without an estimate would assume part of the desired conclusion.
* **The reduction must act on actual eigenvectors.** The accepted profile theorem and corrected test lifts supply fixed-rank asymptotic identifications. They do not establish an exact, norm-exhausting channel Schur map for arbitrary positive eigenvectors at changing rank, nor a virial-regular global corrected dilation. Proving only the formal free leading charge would leave this issue untouched.

Classical positive-energy Rellich or many-body absence results cannot be imported without these steps. For example, [Froese and Herbst](https://doi.org/10.1007/BF01206033) treat many-body potentials subject to relative compactness conditions; the unreduced BFSS transverse polynomial potential is not a decaying many-body potential of that class. In addition, a free open component alone does not remove closed transverse components coupled to it.

The next decisive analytic task is therefore explicit: construct an exact low-energy reduction through the natural-radius region and every proper-cluster overlap, then prove (13), including its differentiated estimate, or an equivalent full-operator estimate (17). The local algebra shows the leading cancellation needed for that program and isolates the scale $N\beta_N^2\rho_N^{-5}$. It supplies no justification for asserting that this quantity is small in the full BFSS window.
