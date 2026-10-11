# Superspin and the singleton continuum

Date: 2026-10-12. Status: research derivation using the authorized charge-domain and fast-slice results; not independently reviewed.

## Result

Positive-energy supersymmetry does define an additional exact compact-group action, obtained by subtracting the Clifford spin of the normalized supercharges from the physical Spin(9) action. Its isotypic subspaces reduce the actual BFSS Hamiltonian. Thus superspin is a legitimate refinement of the symmetry-sector strategy, rather than a formal manipulation of eigenvectors whose existence is assumed.

The refinement nevertheless does not supply a channel-free sector at $N\ge5$. The fully separated singleton channel carries every superspin type. It also carries both eigenvalues of the outer color-conjugation symmetry, in every superspin type. A radial oscillatory variant of the fast-vacuum construction gives the stronger conclusion

\[
\sigma_{\mathrm{ess}}\bigl(h_N\vert_{\mathcal H^+_{N,\lambda,\chi}}\bigr)=[0,\infty),
\qquad N\ge5,
\]

where $\lambda$ is any superspin representation and $\chi=\pm1$ is the color-conjugation eigenvalue. Here $\mathcal H_N^+=\mathbf1_{(0,\infty)}(h_N)\mathcal H_N$. The equality concerns a reducing symmetry restriction and does not exclude embedded eigenvalues within it.

At $N=3,4$, the singleton channel does have missing superspin types. This does not itself give compact resolvent: excited proper clusters are additional channels, and their superspins must be included. The construction below identifies this remaining low-rank issue without claiming an all-rank existence theorem.

## Source

Use the operator and authority convention in [the problem](../input/69-bfss-higher-rank-excited-states.md) and [the input guide](../input/README.md). The supplied threshold manuscript is the 2026-09-24 version at OpenAI/math commit `adc7f1241b42e322a6451854ab7e4b4c146bf78a`:

* [Section 2](../input/openai/threshold-bound-state/sections/02-algebra.tex), Proposition `prop:square` and Lemma `lem:domains`, supply the closed massless charges, their common form domain, and their square identity.
* [Section 4](../input/openai/threshold-bound-state/sections/04-fast-analysis.tex), Lemma `lem:slice`, formulas `eq:slice-charge`, `fast:R-coordinate`, and `fast:density-term`, and Lemma `lem:fast-line`, supply the exact slice expression and the common scalar-center fast vacuum.
* [The singleton calculation](singleton-threshold.md) records the coordinate dilation, generic stabilizer, physical Weyl averaging, and orthogonal branching chain used here.

The finite-dimensional Clifford module is $F^{(1)}=44\oplus84\oplus128$, with $44$ and $84$ even and $128$ odd. A primary source deriving this decomposition is Hoppe–Lundholm–Trzetrzelewski, [*Construction of the Zero-Energy State of SU(2)-Matrix Theory: Near the Origin*, Appendix A](https://arxiv.org/abs/0809.5270). The remaining representation and spectral arguments below are the present derivation, not an assertion attributed to that paper.

## Global superspin action

Write $H=h_N$ and $D_\alpha=D_{v_\alpha}(1,0)$ in the supplied manuscript's convention. On the physical Hilbert space,

\[
D_\alpha^2=H,
\qquad
\{D_\alpha,D_\beta\}=2\delta_{\alpha\beta}H.
\]

Let $P_+=\mathbf1_{(0,\infty)}(H)$. On $P_+\mathcal H_N$, define

\[
c_\alpha=D_\alpha H^{-1/2}.
\]

This notation denotes a bounded extension, equivalently $\operatorname{sgn}(D_\alpha)$ on the positive-energy space. It does not require vectors to belong to $D(H^{-1/2})$, and it remains well-defined if the positive spectrum accumulates at zero. Since $H=D_\alpha^2$, each charge strongly commutes with $H$. On compact spectral intervals contained in $(0,\infty)$ the charge algebra is an algebra of bounded operators; taking the strong limit gives

\[
c_\alpha^*=c_\alpha,
\qquad
\{c_\alpha,c_\beta\}=2\delta_{\alpha\beta}.
\]

Thus the $c_\alpha$ represent the full complex Clifford algebra $\mathrm{Cl}_{16}\cong M_{256}(\mathbb C)$ on $\mathcal H_N^+$. The convention with normalized generators $D_\alpha/\sqrt{2H}$ has anticommutator $\delta_{\alpha\beta}$ and is equivalent.

Let $U(g)$ be the physical Spin(9) action and $s(g)$ its real sixteen-dimensional spinor representation. Charge covariance gives

\[
U(g)c_\alpha U(g)^{-1}=s(g)_{\alpha\beta}c_\beta.
\]

The homomorphism $s:\operatorname{Spin}(9)\to SO(16)$ has a unique lift to $\operatorname{Spin}(16)$. Applying the Clifford representation gives a bounded unitary representation $V_c(g)$ implementing the same automorphism of the $c_\alpha$. Set

\[
W(g)=V_c(g)^{-1}U(g).
\]

Covariance verifies the group law for $W$, and $W$ commutes with every $c_\alpha$, with $V_c$, and with $H$. This is the exact superspin action. For the source's infinitesimal rotation convention, its generator is

\[
K(F)=J(F)-B(F),
\qquad
B(F)=\frac{i}{4}c^tS(F)c.
\]

$B(F)$ is bounded. Therefore $K(F)$ is self-adjoint on $D(J(F))$ and is the generator of the already constructed unitary group; no unproved commutator-domain manipulation is needed. Its isotypic projectors are the bounded Haar integrals

\[
P_\lambda^W=d_\lambda\int_{\operatorname{Spin}(9)}
\overline{\chi_\lambda(g)}W(g)\,dg.
\]

They preserve $D(H)$ and the form domain and reduce $H$.

Equivalently there is a Hilbert-space factorization

\[
\mathcal H_N^+\simeq\mathbb C^{256}\otimes\mathcal M_N,
\quad H=1\otimes H_{\mathcal M},
\quad U=V_{256}\otimes W_{\mathcal M}.
\]

This factorization does not imply that $H_{\mathcal M}$ has discrete spectrum. It only separates the universal supersymmetry multiplet from its multiplicity space.

The central element of the superspin group is also accounted for. If $P=(-1)^F$ is physical parity and $\Gamma_c$ is the normalized-charge chirality with the compatible orientation, then

\[
W(-1)=P\Gamma_c.
\]

Consequently the central superspin label already contains this apparent additional discrete refinement. Both integral and half-integral superspins must be retained.

## Rank of the free supercharge

For a breakup into $k$ ground-state clusters, there are $r=k-1$ independent relative vectors and $16r$ slow real fermions. For the singleton channel $k=N$. In orthonormal relative coordinates, let $p_a\in\mathbb R^9$, $a=1,\ldots,r$, and put

\[
H_0=\frac12\sum_a|p_a|^2,
\qquad
D_\alpha^0(p)=\sum_{a,\beta}
(\Gamma\cdot p_a)_{\alpha\beta}\theta^a_\beta.
\]

For $p\ne0$, the map from the sixteen-dimensional charge-index space into the slow fermion space is

\[
A_pv=|p|^{-1}\bigl((\Gamma\cdot p_1)v,\ldots,
(\Gamma\cdot p_r)v\bigr),
\qquad A_p^tA_p=1.
\]

Hence its rank is exactly sixteen for every nonzero $p$, regardless of how many of the spatial vectors $p_a$ are independent. The normalized charges consume precisely one Clifford factor. There remain $16(r-1)$ real spectator fermions, with multiplicity module of dimension $2^{8(r-1)}$.

For generic $p$, put $m=\min(r,9)$ and let $K_m$ be the subgroup fixing all $p_a$. For $m\le7$, it is the embedded $\operatorname{Spin}(9-m)$; for $m=8,9$, it is the central kernel of the vector representation. Because each $p_a$ is fixed, every $\Gamma\cdot p_a$ intertwines the restricted spinor representation. The active subspace is one copy of that representation, and its orthogonal complement is, as a $K_m$ representation, $r-1$ copies. The superspin multiplicity fiber is therefore

\[
F_{\mathrm{rem}}\downarrow_{K_m}
\cong(F^{(1)}\downarrow_{K_m})^{\widehat\otimes(r-1)}.
\]

This is a statement about the stabilizer fiber. No globally trivial choice of the complementary Clifford bundle over momentum space is required.

The superspin channel over a generic orbit has representation

\[
\operatorname{Ind}_{K_m}^{\operatorname{Spin}(9)}F_{\mathrm{rem}}.
\]

Invariant shape variables supply additional multiplicity. This formula also applies to the leading radial-symbol bundle used below. One must not replace $K_m$ by the smaller stabilizer of a generic pair of positions and momenta: that would incorrectly infer representation types absent from the actual free Hilbert space.

## Saturation at N ≥ 5

Now $r=N-1\ge4$, so $K_m\subseteq K_4=\operatorname{Spin}(5)$. For every Spin(9) highest weight $\lambda=(a,b,c,d)$, the branching chain in [the singleton calculation](singleton-threshold.md) gives a Spin(5) constituent

\[
\mu_\lambda=
\begin{cases}
1,&\lambda\text{ integral},\\
4,&\lambda\text{ half-integral}.
\end{cases}
\]

Both constituents occur already in one $F^{(1)}$: $44$ supplies a scalar, while $128\downarrow_{\operatorname{Spin}(5)}=4\cdot16\oplus16\cdot4$. The other spectator factors may be placed in scalar constituents. Thus

\[
\operatorname{Hom}_{K_m}(V_\lambda,F_{\mathrm{rem}})\ne0
\]

for every $\lambda$. Removing the active supersymmetry multiplet has reduced the fiber by a factor of $256$, but it has not removed the minimal scalar and spinor needed for this branching argument.

Frobenius reciprocity produces a smooth nonzero section of each superspin type over the orbit. Extend it over a small invariant neighborhood of a generic shape and multiply by a smooth invariant cutoff. Choose the particle lengths pairwise distinct. Then a spatial rotation cannot implement a nonidentity permutation, so the finitely many labeled Weyl patches can be chosen disjoint and physical Weyl averaging cannot annihilate the section.

## Color conjugation

For $N\ge3$, the real Lie-algebra automorphism

\[
C:X_I\mapsto-X_I^t,
\qquad\theta_\alpha\mapsto-\theta_\alpha^t
\]

induces an outer color symmetry. Its Clifford lift can be chosen with $C^2=1$; for example, use its exterior action in the polarization of source Section 2. It commutes with $H$, every $D_\alpha$, physical rotations, and superspin. On diagonal slow variables, $C$ changes the sign of all relative vectors and slow fermions.

Consider first a generic momentum configuration spanning a fixed four-plane. Let $R_4\in\operatorname{Spin}(9)$ lift inversion on that four-plane and identity on its orthogonal five-plane. Its lift squares to one. The combined operation $CR_4$ fixes the momentum configuration, commutes with $K_4$, and gives an extended stabilizer

\[
\widehat K_4=K_4\times\langle CR_4\rangle.
\]

On one original slow Clifford factor the extra involution is

\[
T=P_FU_F(R_4),
\]

because $C$ changes the signs of all sixteen Clifford generators. The remaining Clifford module has the same stabilizer representation, up to an overall sign character, in each of its $r-1$ factors. To see cancellation of the active factor including the involution, choose any nonzero $p_a$. Clifford multiplication by $p_a/|p_a|$ commutes with $K_4$ and conjugates $s(R_4)$ to $-s(R_4)$. It identifies the active charge-index representation with one original slow factor as a representation of the extended stabilizer. The same argument works for the higher-span stabilizers below.

The necessary $T$ eigenspaces can be read directly from tensor representations:

| Spin(5) constituent in $F^{(1)}$ | $T=+1$ multiplicity | $T=-1$ multiplicity |
| --- | ---: | ---: |
| $1$ | $10$ | $4$ |
| $4$ | $8$ | $8$ |

Indeed $44=\operatorname{Sym}^2_0(\mathbb R^4\oplus\mathbb R^5)$ has ten Spin(5) scalars, all even under $R_4$. In $84=\Lambda^3(\mathbb R^4\oplus\mathbb R^5)$, the four scalars are $\Lambda^3\mathbb R^4$ and are odd under $R_4$. Both representations have even Clifford parity. For the spinor constituent of $128$, let $S_4$ be the four-dimensional Dirac spinor of Spin(4). Its Spin(5)-spinor multiplicity is $\mathbb R^4\otimes S_4$, of dimension sixteen. The two chiral halves of $S_4$ give eight copies of each sign under $R_4$; odd Clifford parity reverses both signs and leaves the equal multiplicities unchanged.

Thus the spectator fiber contains both extended-stabilizer signs for the scalar and the spinor. An overall sign from the fast vacuum, or from a choice of the Clifford-factor lift, merely interchanges the two columns. For either desired global color-conjugation eigenvalue $\chi$, every $V_\lambda\otimes\chi$ has a constituent shared with the spectator fiber.

For $4<m\le8$, choose $R_m$ to invert the momentum span, inverting one additional perpendicular direction if $m$ is odd so that its determinant is positive. Then $R_mR_4^{-1}\in K_4$, and the actual extended stabilizer embeds in $\widehat K_4$. Restriction of the already shared constituent proves occurrence. This argument is at the level of the spin groups, so the possibility that $R_m^2=-1$ causes no extra assumption. For $m=9$, inversion of the span has negative determinant and $C$ exchanges two distinct rotational orbits; symmetric and antisymmetric combinations give both $C$ eigenvalues directly.

Consequently the discrete outer symmetry does not restore a missing channel at $N\ge5$.

## Transfer to the exact operator

The preceding fiber calculation can be transferred to an exact superspin restriction without treating $H^{-1/2}$ as a local differential operator. The following argument also upgrades a zero-threshold form construction to positive-energy essential spectrum.

Fix $E>0$, set $k=\sqrt{2E}$, and use the dilation and the scalar fast vacuum of [the singleton calculation](singleton-threshold.md). In the fixed scaled slow chart, write $b=|b|n$ and choose a smooth slow section $a(b)$ supported in a regular singleton cone and an annulus. Use the oscillatory amplitude

\[
a_R(b)=e^{ikR|b|}a(b).
\]

Let $J_R$ denote the normalized fast-vacuum lift, undoing the slice density and dilating back to physical coordinates. For $n=(n_1,\ldots,n_r)$ of unit total norm define slow Clifford matrices

\[
B_\alpha(n)=\sqrt2\sum_{a,\beta}
(\Gamma\cdot n_a)_{\alpha\beta}\theta^a_\beta,
\qquad \{B_\alpha(n),B_\beta(n)\}=2\delta_{\alpha\beta}.
\]

The exact first-order slice expression gives, for every fixed smooth amplitude $a$,

\[
D_\alpha J_R(a_R)
=\sqrt E\,J_R\bigl(e^{ikR|b|}B_\alpha(n)a(b)\bigr)+O(R^{-1})
\tag{1}
\]

in norm. The estimate holds as well after replacing $a$ by any fixed finite product of the $B_\alpha(n)$ acting on $a$.

Here is the scaling check. The source formula has $h=R^3$ and physical charge $R^{-1}D_\alpha(h,0)$. The leading fast charge kills the common vacuum. Differentiating the displayed phase in the slow charge contributes exactly the leading term of (1). Every other slow derivative is bounded before multiplication by $R^{-1}$. The remainder terms $[t,t]$, $tp_t$, orbit-spin, and density multipliers are bounded on the fast vacuum before that multiplication. The only remainder involving a slow derivative is $h^{-1/2}tp_b$; differentiation of the phase makes its physical size $R^{-1}R^{-3/2}R=R^{-3/2}$. Gaussian tails handle the fixed fast cutoff. Smooth Clifford multiplication and a finite chart cover preserve these bounds. Thus no estimate of a second derivative of the fast lift is being assumed.

Put $\psi_R=J_R(a_R)$ and $\eta_R=J_R(e^{ikR|b|}B_\alpha a)$. By applying (1) to both amplitudes,

\[
D_\alpha\psi_R=\sqrt E\eta_R+e_R,
\qquad
D_\alpha\eta_R=\sqrt E\psi_R+e'_R,
\qquad
\|e_R\|+\|e'_R\|=O(R^{-1}).
\]

Pairing against an arbitrary form-domain vector $v$ and using $D_\alpha^2=H$ in the closed-form sense gives

\[
\left|q(\psi_R,v)-E\langle\psi_R,v\rangle\right|
\le C R^{-1}\bigl(\|v\|+\|H^{1/2}v\|\bigr).
\tag{2}
\]

This is a form Weyl estimate. In terms of the spectral measure $\mu_R$ of $\psi_R$, it is

\[
\int_0^\infty\frac{(t-E)^2}{1+t}\,d\mu_R(t)=O(R^{-2}).
\tag{3}
\]

If the bound in (3) is $C_E R^{-2}$, then $\|\mathbf1_{\{0\}}(H)\psi_R\|\le\sqrt{C_E}\,E^{-1}R^{-1}$. This zero-mode component can be removed; every charge annihilates it, so the charge estimates are preserved. For the resulting positive-energy vectors, spectral calculus gives

\[
\left\|c_\alpha\psi_R-E^{-1/2}D_\alpha\psi_R\right\|^2
=\int_{(0,\infty)}\left(1-\sqrt{t/E}\right)^2d\mu_R(t)
=O(R^{-2}),
\tag{4}
\]

Indeed the ratio of the integrand to $(t-E)^2/(1+t)$ is $(1+t)/[E(\sqrt t+\sqrt E)^2]\le\max(E^{-1},E^{-2})$. Combining (1) and (4) transfers each bounded normalized charge to the leading matrix $B_\alpha(n)$ on the ansatz. Applying the same argument to the finitely many Clifford-multiplied amplitudes transfers every Clifford polynomial. All $V_c(g)$ are elements of the finite-dimensional Clifford algebra, with coefficients uniformly bounded for $g$ in the compact group.

There is a corresponding exact compact-group action $W^{\mathrm{lead}}$ on the angular-amplitude bundle, formed from physical rotations and the Clifford matrices $B_\alpha(n)$. Its orbit stabilizer fiber is exactly $F_{\mathrm{rem}}$ computed above. Choose $a$ in one of its superspin types and in the desired color-conjugation eigenspace, using the orbit-section construction. Equivariance of the leading fast lift and (4) then give

\[
\left\|P_\lambda^W P_\chi^C P_+\psi_R-\psi_R\right\|\longrightarrow0.
\tag{5}
\]

The projected sequence has norm tending to one. It remains weakly null because the unprojected sequence escapes to bosonic radius comparable to $R$ and all three projectors are fixed bounded operators. The projectors commute with $H$, so (2) remains valid after projection. A normalized weakly null form Weyl sequence proves $E$ belongs to essential spectrum in that exact joint reducing subspace. Since $E>0$ was arbitrary, closedness of essential spectrum and nonnegativity of $H$ give the equality stated at the start.

This proof controls the nonlocal normalized supercharges only at a fixed positive energy. It does not attempt a uniform approximation as $E\downarrow0$, and no such approximation is needed.

## Lower-rank boundary

At $N=3$, $r=2$, the generic stabilizer is Spin(7), and there is one spectator Clifford factor. Its Spin(7) decomposition is

\[
F^{(1)}\downarrow_{\operatorname{Spin}(7)}
=27\oplus35\oplus2\cdot21\oplus3\cdot7\oplus3\cdot1
\oplus2\cdot48\oplus4\cdot8.
\]

Every constituent has first orthogonal highest-weight coordinate at most $2$. Interlacing in Spin(9)$\downarrow$Spin(7) forces the first coordinate $\mu_1$ of a constituent to satisfy $\mu_1\ge\lambda_3$. Hence superspins with $\lambda_3>2$ are absent from this singleton channel.

At $N=4$, $r=3$, the generic stabilizer is Spin(6), and the spectator fiber is $(F^{(1)})^{\widehat\otimes2}$. Its first highest-weight coordinate is at most $4$. Interlacing forces $\mu_1\ge\lambda_4$, so superspins with $\lambda_4>4$ are absent from this singleton channel. These bounds are sufficient exclusions, not a complete list of allowed superspins.

There are also channels with fewer separated clusters. When all internal clusters are at threshold, their charges vanish and the preceding construction uses $r=k-1$; they introduce no arbitrary internal superspin. By contrast, if a proper cluster has a positive-energy state, its active Clifford factor participates in the total normalized charge, and its own superspin survives in the asymptotic multiplicity. For example, in a $2+1$ channel, an excited SU(2) multiplet and the free relative multiplet combine into one active and one spectator Clifford factor, tensored with the internal superspin. Thus the authorized SU(2) positive eigenvalues are also possible higher-rank threshold channels, not automatically higher-rank bound states.

The useful remaining low-rank question is quantitative: determine the lowest internal-cluster threshold in selected superspin sectors and compare it with an actual higher-rank trial energy. The mere existence of singleton holes proves neither a gap below all proper-cluster thresholds nor an eigenvalue below such a gap.

## Consequence for the research task

Superspin and color conjugation are genuine exact quantum numbers, but for every $N\ge5$ their joint sector labels leave a full singleton continuum. They therefore cannot supply the missing compact-resolvent sectors needed for a direct all-rank extension of the SU(2) method.

This is a concrete obstruction to that alternative mechanism, not evidence of absence of positive point spectrum. The assertion in the problem still requires either binding inside sectors that already contain a continuum, a further exact invariant not generated by these symmetry algebras, or a counterexample rank with a proved upper bound on positive point spectrum.
