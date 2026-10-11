# Zero threshold in every rotation type for N ≥ 5

Date: 2026-10-12. Status: research derivation using the authorized fast-slice estimates; not independently reviewed. This is an obstruction to one proof method, not a resolution of the positive point-spectrum question.

## Statement

Let $h_{N,\lambda}$ denote the restriction of the specified physical BFSS operator to a Spin(9) isotypic subspace. For every fixed $N\ge5$ and every dominant Spin(9) weight $\lambda$, the following construction gives normalized physical form-domain vectors $\Psi_{R,\lambda}$ such that

\[
\Psi_{R,\lambda}\rightharpoonup0,
\qquad q_N(\Psi_{R,\lambda})\le C_{N,\lambda}R^{-2}.
\]

Consequently,

\[
0=\inf\sigma_{\mathrm{ess}}(h_{N,\lambda}),
\]

and no such isotypic restriction has compact resolvent. The constant is allowed to depend on the fixed representation. The construction does not give an estimate uniform in $\lambda$ or $N$.

This result does not exclude embedded positive eigenvalues. It also does not, by itself, establish that the essential spectrum of each sector is all of $[0,\infty)$: that stronger assertion would require positive-energy Weyl sequences or an equivalent argument.

The subsequent [superspin calculation](superspin-route.md) supplies a radial oscillatory form Weyl construction at every fixed positive energy, including exact projection through the nonlocal normalized-charge symmetry. The present note retains the simpler zero-energy argument as its own scope.

## Source and convention

The exact operator and the goal are those of [the authoritative problem](../input/69-bfss-higher-rank-excited-states.md). Use the supplied threshold paper at OpenAI/math commit `adc7f1241b42e322a6451854ab7e4b4c146bf78a`, dated 2026-09-24:

* [Section 2](../input/openai/threshold-bound-state/sections/02-algebra.tex), equation `eq:deformed-charge`, for $D_v(h,0)$ and its relation to the undeformed charges.
* [Section 4](../input/openai/threshold-bound-state/sections/04-fast-analysis.tex), Lemma `lem:slice`, equations `eq:slice-charge`, `fast:R-coordinate`, and `fast:density-term`, for the exact slice charge and its remainder.
* The same section, Lemma `lem:fast-line`, for the common scalar-center fast vacuum, neutrality, smoothness, and bounded oscillator moments. Its proof under “A compatible phase” supplies the Spin(9)-equivariant pair ground line.

Only those local facts are needed; the all-rank ground-state existence theorem is not used in this construction. In particular, there are no nontrivial internal bound-state factors in the singleton partition.

The one-color Clifford representation is $F^{(1)}=44\oplus84\oplus128$, with the tensor representations even and the vector-spinor representation odd. This standard identification is recalled in [Taylor, hep-th/0101126v2](https://arxiv.org/abs/hep-th/0101126v2), around equation (130). The orthogonal branching rule used below is the usual interlacing rule, also used in Lemma `lem:branching` of the supplied [SU(2) paper](../input/openai/positive-eigenvalues/positive-eigenvalues-relative-su2-bfss.tex); see [Bisi–Zygouras, arXiv:1905.09756v5](https://arxiv.org/abs/1905.09756v5) for a primary representation-theory source.

## Slow configuration and stabilizer

For the fully split partition, the diagonal variables are

\[
\mathcal Z_N=\{(c_1,\ldots,c_N)\in(\mathbb R^9)^N:\sum_a c_a=0\},
\qquad c_a\ne c_b.
\]

Their metric is the trace metric $\sum_a|dc_a|^2$. There are $r=N-1$ independent relative vectors and $16r$ slow real fermions. Thus the slow fiber is, as a Spin(9) representation, the graded tensor product

\[
F_{\mathrm s}\cong(F^{(1)})^{\widehat\otimes r}.
\]

Choose a generic configuration whose span has dimension $m=\min(r,9)$ and whose $N$ lengths $|c_a|$ are pairwise distinct. Centering does not prevent these conditions. Its pointwise rotational stabilizer in Spin(9) is the lift of SO$(9-m)$; for $m\ge8$ it is just the central kernel $\{1,-1\}$ of Spin(9)$\to$SO(9). For $m=4$ it is $K_4=\operatorname{Spin}(5)$, and for all $m\ge4$ the actual stabilizer $K_m$ is a subgroup of a fixed conjugate of $K_4$.

Distinct lengths ensure that a spatial rotation cannot realize a nonidentity permutation of the particles at this configuration. On a sufficiently small rotation-invariant neighborhood of its shape, the $N!$ labeled permutation patches are disjoint. This permits finite Weyl averaging without canceling a nonzero section.

## Every Spin(9) type is available

Write

\[
\lambda=(a,b,c,d),\qquad a\ge b\ge c\ge d\ge0.
\]

All coordinates are integral or all are half-integral. Put $s=0$ in the integral case and $s=1/2$ in the half-integral case. The following explicit chain satisfies every orthogonal interlacing inequality:

\[
\begin{array}{c|c}
\text{group}&\text{highest weight}\\\hline
\operatorname{Spin}(9)&(a,b,c,d)\\
\operatorname{Spin}(8)&(b,c,d,s)\\
\operatorname{Spin}(7)&(c,d,s)\\
\operatorname{Spin}(6)&(d,s,s)\\
\operatorname{Spin}(5)&(s,s).
\end{array}
\]

Thus every integral type contains a Spin(5) scalar on restriction, and every half-integral type contains its fundamental spinor $4$.

Both requisite types occur in the slow fiber. Under the subgroup fixing four vectors,

\[
9\downarrow_{\operatorname{Spin}(5)}=5\oplus4\cdot1,
\qquad16\downarrow_{\operatorname{Spin}(5)}=4\cdot4.
\]

Since $44=\operatorname{Sym}^2_0(9)$, its restriction contains a scalar. More explicitly, it is $14\oplus4\cdot5\oplus10\cdot1$. Since $128=9\otimes16-16$ and $5\otimes4=16\oplus4$ for Spin(5), its restriction is $4\cdot16\oplus16\cdot4$. Here $16$ in the latter expression denotes the Spin(5) vector-spinor irreducible representation, not the Spin(9) spinor. Hence $F^{(1)}$ contains a Spin(5) scalar in even parity and a Spin(5) spinor in odd parity. Select scalars in the remaining tensor factors to obtain both in $F_{\mathrm s}$.

The common Spin(5) constituent gives a common constituent after restriction to any $K_m\subseteq\operatorname{Spin}(5)$. Therefore

\[
\operatorname{Hom}_{K_m}(V_\lambda,F_{\mathrm s})\ne0.
\]

Frobenius reciprocity identifies this space with the multiplicity of $V_\lambda$ in the fiber-valued sections over the generic orbit Spin(9)$/K_m$. Extend a smooth orbit section through a tubular neighborhood and multiply by a smooth invariant shape cutoff and radial cutoff. Project onto its $\lambda$ type if necessary. This produces a nonzero smooth compactly supported slow function $f_\lambda$ supported in a regular singleton cone, with exactly type $\lambda$. Weyl average over the disjoint labeled patches with the induced fiber action. The result remains nonzero and of type $\lambda$.

This proves occurrence in the physical slow channel, including the half-integral case. Counting only bosonic polynomial rows would not suffice for that case.

## Charge estimate under dilation

Let $D=9(N^2-1)$ and use the unitary full-coordinate dilation

\[
(U_Ru)(X)=R^{-D/2}u(X/R).
\]

Homogeneity of the derivative and quadratic terms gives the exact identity

\[
U_R^{-1}Q_vU_R=R^{-1}D_v(R^3,0).
\]

Write $h=R^3$. In a fixed singleton spectral chart, the source slice coordinates are $x=b+t/\sqrt h$, where $b$ is diagonal and $t$ is fast. After the exact density normalization, the charge is

\[
D_v(h,0)=\sqrt h\,E_v(b)+D_v^{\mathrm s}(h,0)+R_v(h,0).
\]

Because every block is scalar, the bracket term in $D_v^{\mathrm s}$ vanishes, and this is the free slow charge. Let $\chi(b,t)$ be the normalized fast vacuum. The source proves

\[
E_v(b)\chi(b,\cdot)=0
\]

for every $v$, with a common section at scalar centers. On the fixed compact slow support, $\chi$, its needed parameter derivatives, and its oscillator moments are uniformly bounded. Apply the charge to the uncorrected product

\[
u_h(b,t)=f_\lambda(b)\chi(b,t).
\]

The fast term vanishes. The slow derivative term has uniformly bounded norm. The exact remainder has only the following forms, with coefficients bounded on the chart:

\[
[t,t],\quad t p_t,\quad\text{bounded Clifford matrices},\quad
\nabla_b\log j(b),\quad h^{-1/2}t p_b.
\]

Every term applied to $u_h$ is uniformly bounded in norm by the smoothness and oscillator-moment estimates. Consequently

\[
\|D_v(h,0)u_h\|\le C_{f_\lambda,v}
\]

uniformly for $h\ge1$. No corrected lift is necessary for this bound: the order-one perpendicular output of the uncorrected lift is harmless after multiplication by $R^{-1}$. This is weaker than the norm convergence proved for corrected lifts in source Section 5, and avoids requiring one correction to work for all sixteen charges.

Insert a fixed smooth fast cutoff in $z=t/\sqrt h$ to stay inside the slice. The cutoff is one near zero. Its error, including the $\sqrt h$ fast derivative, is exponentially small on the Gaussian at the scalar center; bounded polynomial oscillator moments suffice for a power-decaying alternative cutoff. Patching finitely many charts over the compact slow support adds only bounded slow derivative terms. Use rotation-equivariant normal slices to define the common leading product; in spectral slices the coordinate/density conversion is its unitary expression. The pair vacuum is Spin(9)-equivariant because its Spin(8) stabilizer has no nontrivial continuous character. Thus the leading lift is equivariant. Equivalently, applying $P_\lambda$ to the patched lift preserves the bound and has norm tending to $\|f_\lambda\|>0$: the leading identification is Spin(9)-equivariant, while the fixed fast cutoff errors tend to zero.

Undo the slice normalization and apply $U_R$. Normalize the resulting state. For the sixteen basis spinors,

\[
q_N(\Psi_{R,\lambda})
=\frac1{16R^2}\sum_{\alpha=1}^{16}
  \|D_{v_\alpha}(R^3,0)u_{R^3}\|^2
\le\frac{C_{N,\lambda}}{R^2}.
\]

The compactly supported smooth cutoffs give states in the physical smooth core; alternatively the same construction lies directly in the closed form domain. The bosonic radius is comparable to $R$ on its support, since the slow support lies in a fixed annulus and fast displacement is small there. Choose successively disjoint radial annuli. The resulting normalized vectors are orthogonal, converge weakly to zero, and have form energy tending to zero.

## Spectral consequence and limit

For a nonnegative self-adjoint operator, a weakly null normalized sequence with form energy tending to zero implies $0\in\sigma_{\mathrm{ess}}$. To see this directly, a finite-rank spectral projection onto $[0,\delta)$ would have norm tending to zero on the sequence, forcing its form energy to be at least $\delta(1-o(1))$. This contradicts the estimate. Nonnegativity then identifies the bottom of essential spectrum as zero.

The rank boundary has a precise origin: four independent slow spatial vectors suffice for every tensor highest weight, while the slow Clifford fiber supplies the required spinor in the other parity. The statement makes no claim that $N=5$ is the lowest rank at which every type has zero threshold. At $N=3,4$, finitely many slow fermionic weights cannot compensate arbitrarily many missing bosonic rows, so the singleton argument alone does not prove the same conclusion.

For the original assertion, this removes the strategy of finding a rotation type with positive sector threshold and using a nonnegative trial below that threshold at $N\ge5$. It leaves open symmetry-protected subspaces finer than Spin(9) types, other exact decoupling mechanisms, embedded eigenvalues without symmetry protection, and the possibility that the assertion is false at some rank.
