# Rotation geometry and the large-rank obstruction

This note studies whether a Spin(9) representation can prevent every zero-energy breakup channel and thereby give the confinement mechanism used in the accepted SU(2) positive-eigenvalue input. The main result is that this representation-theoretic mechanism stops by rank five. More precisely, the scalar-block channel contains every Spin(9) type when $N\geq5$; the accepted corrected-lift estimates then give escaping form-domain sequences of energy tending to zero in each such type. Thus every Spin(9) restriction has zero in its essential spectrum at these ranks. This does not exclude embedded positive eigenvalues and does not decide #70.

The input is the source package at commit `adc7f12`, accepted according to [the input register](../input/README.md). The extension from the stated subgroup equivariance of the test-lift proposition to the full Spin(9) group at zero mass is explained below rather than silently attributed to that proposition. The result is a new deduction from the accepted input and has not been independently reviewed.

## Scalar-block channel

Write $m=N-1$ and choose orthonormal Jacobi coordinates on the center space

\[
Z_N=\left\{(c_1,\ldots,c_N)\in(\mathbb R^9)^N:
                   \sum_a c_a=0\right\}
       \simeq (\mathbb R^9)^m.
\]

For the partition $1+\cdots+1$, every internal kernel factor is the scalar space. The channel Clifford module is

\[
F_m\simeq F_1^{\widehat\otimes m},\qquad
F_1\simeq \mathbf{44}\oplus\mathbf{84}\oplus\mathbf{128}.
\]

The first two summands are tensorial Spin(9) representations; the last is spinorial. Their highest weights in orthonormal $B_4$ coordinates are $(2,0,0,0)$, $(1,1,1,0)$, and $(3/2,1/2,1/2,1/2)$. The underlying 256 polarizations are described in the [original BFSS paper, §3](https://arxiv.org/html/hep-th/9610043v3). The precise profile module and simultaneous coordinate/fiber permutation action are fixed by Definition `def:profile-space` in [the accepted lift source](../input/openai/threshold-bound-state/sections/05-lifts.tex).

In particular, $F_m$ has nonzero subspaces of both central characters for every $m\geq1$. The scalar-block profile Hilbert space is

\[
\mathcal P_{1^N}=\left[L^2(Z_N^\circ)\otimes F_m\right]^{S_N},
\]

where collisions are removed and the permutation action includes the Clifford action. No ground-state existence theorem at nontrivial block rank is needed for this channel.

## Representation availability

**Claim.** If $m\geq4$, the labeled orbital polynomial space on $(\mathbb R^9)^m$ contains every tensorial Spin(9) irreducible representation.

To see this explicitly, choose four complex isotropic coordinate directions of the complexified vector representation. If $z_i^{(a)}$ is coordinate $i$ of vector $a$, form the leading minors

\[
\Delta_k=\det(z_i^{(a)})_{1\leq i,a\leq k},\qquad 1\leq k\leq4.
\]

With the highest-weight convention chosen for these coordinates, $\Delta_k$ is a nonzero highest vector of weight $e_1+\cdots+e_k$. For any integral dominant $B_4$ weight $\mu_1\geq\cdots\geq\mu_4\geq0$, the nonzero polynomial

\[
P_\mu=
\Delta_1^{\mu_1-\mu_2}
\Delta_2^{\mu_2-\mu_3}
\Delta_3^{\mu_3-\mu_4}
\Delta_4^{\mu_4}
\]

is a highest vector of weight $\mu$. Its degree is $\sum_i\mu_i$. This is a direct construction; it does not require a stable-range assumption beyond the availability of four vector variables.

Now let $V_\lambda$ be any Spin(9) irreducible representation, including a spinorial one. Choose an irreducible constituent $V_\sigma\subset F_m$ with the same central character. Every constituent $V_\mu\subset V_\lambda\otimes V_\sigma^*$ is tensorial, so the preceding construction supplies an orbital copy of $V_\mu$. Tensor reciprocity gives

\[
\operatorname{Hom}_{\mathrm{Spin}(9)}
 (V_\mu,V_\lambda\otimes V_\sigma^*)
\simeq
\operatorname{Hom}_{\mathrm{Spin}(9)}
 (V_\mu\otimes V_\sigma,V_\lambda).
\]

Consequently the labeled Clifford-valued polynomial space contains $V_\lambda$. The argument uses only the central characters of $F_m$, not a large decomposition of its tensor powers.

### Permutation projection

Permutation symmetry does not destroy this conclusion. For $N\geq3$, there are centered configurations with pairwise distinct lengths $|c_a|$. Choose a nonempty open patch on which, for one fixed ordering,

\[
|c_1|^2<|c_2|^2<\cdots<|c_N|^2,
\]

and choose a Spin(9)-invariant smooth cutoff $\chi$ supported in a compact subset of this patch, away from collisions and inside a radial annulus. Such a cutoff may depend on the Gram matrix and on the total radius. Its distinct $S_N$ translates have disjoint support.

Start with a nonzero polynomial $F_m$-valued vector in the $\lambda$-isotypic component. It cannot vanish on the whole open patch. Multiplication by $\chi$ preserves its Spin(9) type. Averaging the resulting function over the simultaneous coordinate/fiber action of $S_N$ cannot annihilate it, because the translated supports are disjoint. This average remains of type $\lambda$, is smooth, and has compact support away from collisions.

We have therefore proved the channel statement

\[
\boxed{\quad
N\geq5\quad\Longrightarrow\quad
\mathcal T_{1^N}\cap(\mathcal P_{1^N})_\lambda\ne\{0\}
\quad\text{for every Spin(9) type }\lambda.
\quad}
\]

This is stronger than the generic-frame argument using eight independent center vectors, which would only give the less useful threshold $N\geq9$. Four vectors suffice because Spin(9) has four highest-weight coordinates and the Clifford fiber supplies both central characters.

## Escaping sequence in a fixed rotation sector

Let $H_N(h,0)$ denote the accepted paper's Hamiltonian with commutator coupling $h$, and let $D_v(h,0)$ be a charge for a unit real spinor $v$. At zero mass, Proposition `prop:square` and the domain argument in [the accepted algebra source](../input/openai/threshold-bound-state/sections/02-algebra.tex) imply

\[
q_{N,h}(\Phi)=\|D_v(h,0)\Phi\|^2
\]

on the common charge/form domain. One bounded charge is therefore enough; simultaneous corrected lifts for sixteen different charges are unnecessary.

Fix $N\geq5$, a Spin(9) type $\lambda$, and a normalized test $f\in\mathcal T_{1^N}\cap(\mathcal P_{1^N})_\lambda$ constructed above. Its Spin(9) orbit spans a finite-dimensional test space. Proposition `prop:test-lifts` gives gauge-singlet states $I_{h,v,0}f$ for which

\[
\|I_{h,v,0}f-\mathcal J_h f\|\longrightarrow0,
\qquad
\|D_v(h,0)I_{h,v,0}f-
                \mathcal J_hD_v^{1^N}(0)f\|\longrightarrow0.
\]

In particular,

\[
\|I_{h,v,0}f\|\longrightarrow1,
\qquad q_{N,h}(I_{h,v,0}f)=O_{N,f}(1).
\]

### Full rotation projection

The test-lift proposition states leading equivariance under Spin(3) × Spin(6). The following additional observation supplies what is needed here at zero mass.

In the proof of Lemma `lem:fast-line`, under “A compatible phase,” [the accepted fast-analysis source](../input/openai/threshold-bound-state/sections/04-fast-analysis.tex) explicitly constructs a Spin(9)-equivariant unit section for a single oriented color pair. The stabilizer Spin(8) fixes its one-dimensional ground line. The normalized Gaussian transforms naturally as well. For scalar blocks, the leading identification is the product of these pair sections and the slow Clifford vector. Each pair vacuum is even, so reordering pair factors contributes no sign. The same source establishes compatibility with block permutation.

Spatial rotations carry a spectral slice to the corresponding rotated slice, with the same positive unitary density factor. The chart-compatibility argument in Lemma `lem:chart-compatibility` applies unchanged to a fixed element of Spin(9) when the mass term is zero: the coordinate change and pair section do not use the distinguished 3 + 6 split. Thus, for each fixed $g\in\mathrm{Spin}(9)$,

\[
U_g\mathcal J_h f-\mathcal J_h(U_g f)\longrightarrow0
\quad\text{in norm}.
\]

This is a geometric extension of the stated leading-equivariance assertion; it makes no claim that the corrected lift with a fixed spinor $v$ is exactly equivariant. Because the orbit of $f$ is finite-dimensional, the lift construction is linear on its span, and all its norms are bounded there. Dominated convergence in the compact-group character integral therefore gives

\[
P_\lambda I_{h,v,0}f-\mathcal J_h f\longrightarrow0.
\]

The exact spectral projection $P_\lambda$ commutes with $H_N(h,0)$. Hence

\[
\|P_\lambda I_{h,v,0}f\|\longrightarrow1,
\qquad
q_{N,h}(P_\lambda I_{h,v,0}f)
\leq q_{N,h}(I_{h,v,0}f)=O_{N,f}(1).
\]

### Dilation

Set $D_N=9(N^2-1)$, and define the unitary ambient dilation

\[
(U_R\Phi)(x)=R^{-D_N/2}\Phi(x/R).
\]

The kinetic term of a charge scales as $R^{-1}$, while its quadratic multiplication term scales as $R^2$. The exact charge identity is therefore

\[
D_v(1,0)U_R=R^{-1}U_R D_v(R^3,0),
\qquad
q_{N,1}(U_R\Phi)=R^{-2}q_{N,R^3}(\Phi).
\]

Normalize

\[
\Psi_R=
\frac{U_RP_\lambda I_{R^3,v,0}f}
     {\|P_\lambda I_{R^3,v,0}f\|}.
\]

Then $\Psi_R$ belongs exactly to the $\lambda$-isotypic form domain of the canonical operator, and

\[
\|\Psi_R\|=1,
\qquad q_N(\Psi_R)=O_{N,f}(R^{-2}).
\]

The lift is concentrated over the fixed center support of $f$, whose radius has a positive lower bound. Physical transverse cutoffs can be used as in the lift proof. The rotation projection preserves ambient radius. After dilation these supports escape to infinity, so $\Psi_R\rightharpoonup0$.

The conclusion is

\[
\boxed{\qquad
0\in\sigma_{\mathrm{ess}}(h_N|_{\mathcal H_{N,\lambda}})
\quad(N\geq5,\ \text{every }\lambda).
\qquad}
\]

For completeness, the form criterion here is elementary. If the spectral projection of a nonnegative operator onto some interval $[0,\delta]$ had finite rank, weak convergence would make its norm on $\Psi_R$ tend to zero. The complementary spectral measure would then give $q_N(\Psi_R)\geq\delta(1-o(1))$, contradicting the displayed energy bound. Thus every sufficiently small interval at zero has infinite-dimensional spectral projection. No assertion that $\Psi_R\in D(h_N)$, or that $(h_N-E)\Psi_R\to0$ for positive $E$, is needed for this conclusion.

## Low-rank comparison

For $m<4$, orbital polynomial types have highest weights $\mu$ with $\mu_{m+1}=\cdots=\mu_4=0$. This follows, for example, by first decomposing polynomials on $\mathbb C^9\otimes\mathbb C^m$: only Young diagrams with at most $m$ rows occur, and orthogonal trace removal cannot increase their number of rows in this range.

The Kostant necessary condition for tensor occurrence gives

\[
V_\lambda\subset V_\mu\otimes F_m
\quad\Longrightarrow\quad
\lambda-\mu\in\operatorname{wt}(F_m).
\]

An explicit primary reference is [Khare, arXiv:1208.0416, §3.1 immediately before Theorem 3.1](https://arxiv.org/html/1208.0416#S3.SS1). Every weight $\nu$ of $F_1$ obeys $|\nu_i|\leq2$ and $|\nu_i|+|\nu_j|\leq2$ for $i\ne j$; these inequalities follow directly from the Weyl weight polytopes of the three displayed highest weights. Tensor powers multiply their right-hand sides by $m$. Necessary scalar-block channel bounds are consequently

| Rank | Necessary channel condition |
| --- | --- |
| $N=2$ | $\lambda_2\leq2$ |
| $N=3$ | $\lambda_3+\lambda_4\leq4$, in particular $\lambda_3\leq4$ |
| $N=4$ | $\lambda_4\leq6$ |
| $N\geq5$ | Every Spin(9) type occurs |

These are necessary low-rank conditions, not an asserted complete classification. Permutation projection can only remove types. The individual upper bounds $2m$ on $\lambda_{m+1}$ are sharp before that projection: $F_m$ contains highest weight $2me_1$, and the generalized PRV component of its tensor product with orbital weight $(L,\ldots,L,0,\ldots)$, with $m$ entries $L\geq2m$, has weight $(L,\ldots,L,2m,0,\ldots)$.

Using the accepted singlet property of internal zero modes, the large-tail conditions $\lambda_3>4$ at rank three and $\lambda_4>6$ at rank four exclude all channels built solely from internal zero modes. They do not exclude channels containing positive-energy bound states of a proper block. Thus even these conditions are not a compact-resolvent theorem at rank three or four.

## Energy implication

There is no angular-momentum threshold, however rapidly it grows with $N$, that removes all scalar-block channels for $N\geq5$. For any prescribed sequence of types $\lambda_N$, the construction supplies normalized escaping test states in those exact types with arbitrarily small energy expectation. The constants and the radius needed may depend arbitrarily on $N$ and $\lambda_N$. Choosing the radius after each rank even gives $q_N(\Psi_N)=o(1/N)$, but these are form test states, not positive eigenstates.

For comparison, the accepted SU(2) argument gives a genuine large-angular-momentum lower energy scale inside its confined sectors. In that argument,

\[
q_2(\Psi)\geq\tfrac14\|\nabla\Psi\|^2+b_\lambda\langle r\rangle,
\qquad b_\lambda\sim\lambda_2/3
\]

as $\lambda_2\to\infty$, by taking the excluded oscillator level $m$ just below $\lambda_2-M$ in Proposition `prop:confinement` of [the positive-eigenvalue source](../input/openai/positive-eigenvalues/positive-eigenvalues-relative-su2-bfss.tex). Here $r=|x|$, and the fermionic constants are fixed because the rank is two.

Let

\[
C_2(\lambda)=\sum_{i=1}^4\lambda_i(\lambda_i+9-2i),
\qquad
s_F=\left\|\sum_{I<J}S_{IJ}^2\right\|^{1/2},
\qquad
A_\lambda=(\sqrt{C_2(\lambda)}-s_F)_+^2.
\]

The simultaneous orbital angular momentum satisfies $\sum_{I<J}|L_{IJ}\Psi|^2\leq r^2|\nabla\Psi|^2$. The triangle inequality for $J=L+S$, applied on each radial shell, therefore gives

\[
\|\nabla\Psi\|^2\geq A_\lambda\langle r^{-2}\rangle.
\]

Minimizing the resulting pointwise radial bound yields

\[
\varepsilon\geq
\min_{r>0}\left(\frac{A_\lambda}{4r^2}+b_\lambda r\right)
=\frac{3}{2^{4/3}}A_\lambda^{1/3}b_\lambda^{2/3}.
\]

Along a dominant ray with $\lambda=L\widehat\lambda$ and $\widehat\lambda_2>0$, this grows as $L^{4/3}$. Thus the known SU(2) confinement mechanism produces high energies when its protecting angular momentum is increased. It provides no shrinking energy scale across rank.

The principal SU(2) embedding does have a formal collective energy scaling $\kappa_N^{-1/3}\sim6^{1/3}/N$, where $\kappa_N=N(N^2-1)/6$; this is analyzed separately in [the channel scaling note](channel-scaling.md). Its transverse quantum modes are the unresolved dynamical issue. The all-sector result above shows why the original SU(2) rotation protection cannot simply be transported along that embedding.

## Consequence for #70

The useful conclusion is a restriction on method: an affirmative large-rank construction cannot rely on compact resolvent of an entire Spin(9) isotypic restriction. A zero essential threshold and escaping low-energy form states occur in every such sector. A proof based only on making the total rotation label inaccessible to breakup therefore cannot work at arbitrarily large rank. The form argument proves only the essential threshold at zero, not that every positive energy belongs to the essential spectrum of each restricted operator. Conversely, the existence of these channels does not exclude exact embedded eigenvalues; it supplies no negative answer to #70.

The remaining promising task is dynamical control of the principal-embedding or membrane-scale sector together with its coupling to these open channels. An eigenstate-extraction argument needs more than the low-energy expectations or asymptotic channel representation derived here.

The separate [positive-energy channel deduction](positive-channel.md) adds an ambient radial phase and a single-charge resolvent construction to strengthen the zero-threshold result here to the full nonnegative essential spectrum in every Spin(9) sector for rank at least five. Its additional estimate is not part of the form argument above.
