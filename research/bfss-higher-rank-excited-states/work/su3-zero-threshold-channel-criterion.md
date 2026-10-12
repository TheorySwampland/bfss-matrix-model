# SU(3) zero-threshold channel criterion

Date: 2026-10-12. Status: new ordinary signed-sector deduction, pending independent review. The unit [ENTRY.md](../ENTRY.md) was read in full. This note supplies the operator bridge for a sharp finite-representation classification of zero versus positive essential threshold. It applies to either Spin(9) weight lattice, including the lowest rows, and does not compute the finite signed branching condition itself.

## Result

Let $\mathscr C_3$ be the physical fully split $1+1+1$ scalar channel: functions of two relative Cartan vectors, with the two complete relative Clifford factors, the actual $S_3$ Weyl identification, and canonical color conjugation. For an ordinary Spin(9) label $\lambda$ and sign $\chi$, write

$$
\mathscr C_{3,\lambda,\chi}
=P_{\lambda,\chi}\mathscr C_3,
\qquad
\tau_{\lambda,\chi}
=\inf\sigma_{\mathrm{ess}}(H_{3,\lambda,\chi}).
\tag{1}
$$

Then

$$
\boxed{
\tau_{\lambda,\chi}=0
\quad\Longleftrightarrow\quad
\mathscr C_{3,\lambda,\chi}\ne\{0\}.
}
\tag{2}
$$

If the free channel is absent, the threshold is a positive physical SU(2) point energy. In fact there is one constant $g_{\mathrm{miss}}>0$, independent of $\lambda,\chi$, such that

$$
\boxed{
\mathscr C_{3,\lambda,\chi}=0
\quad\Longrightarrow\quad
\tau_{\lambda,\chi}\ge g_{\mathrm{miss}}.
}
\tag{3}
$$

No uniqueness or existence assumption about the SU(2) zero mode is needed for this implication. The proved statement that every such zero mode is an ordinary rotational singlet suffices. Neither a child zero eigenstate nor a child continuum approaching zero can supply a missing fully split signed representation.

## Child scalar complement

Let

$$
\mathscr C_2
=\left(L^2(\mathbb R^9_x)\otimes F\right)^{\mathbb Z_2},
\qquad F=44\oplus84\oplus128,
\tag{4}
$$

be the actual SU(2) scalar channel. The Weyl reflection acts by $x\mapsto-x$ together with relative fermion parity: the first two summands of $F$ are even and $128$ is odd. The neutral fast line contributes no extra scalar character. Define the set of its ordinary types and the complementary physical reducing sum by

$$
\mathcal S_2
=\{\mu:\operatorname{Hom}_{\operatorname{Spin}(9)}(V_\mu,\mathscr C_2)\ne0\},
\qquad
\mathcal H_{\mathrm{miss}}
=\widehat{\bigoplus}_{\mu\notin\mathcal S_2}\mathcal H_{2,\mu}.
\tag{5}
$$

The equivariant compact-fast embedding $I:\mathscr C_2\to\mathcal H_2$ from [SU(2) adapted Mourre](su2-adapted-mourre.md) has the established compactness property, also recorded as equation (5) of [the continuous scattering transform](su2-continuous-scattering-transform.md),

$$
(1-II^*)(H_2+1)^{-1/2}\quad\text{is compact}.
\tag{6}
$$

Writing $P_{\mathrm{miss}}$ for the projection in (5), equivariance gives $I^*P_{\mathrm{miss}}=0$. Since $P_{\mathrm{miss}}$ reduces $H_2$,

$$
(H_2+1)^{-1/2}P_{\mathrm{miss}}
=(1-II^*)(H_2+1)^{-1/2}P_{\mathrm{miss}}
\tag{7}
$$

is compact. Thus $H_2|_{\mathcal H_{\mathrm{miss}}}$ has compact resolvent on this entire, potentially infinite, angular sum. This argument is uniform in angular labels; compactness separately in each type would not suffice.

The ordinary singlet belongs to $\mathcal S_2$. Explicitly, realize $44$ as traceless symmetric tensors and contract it with the degree-two harmonic tensor

$$
x_ix_j-\tfrac19|x|^2\delta_{ij}.
\tag{8}
$$

After multiplication by a nonzero radial compactly supported smooth function this is a nonzero Spin(9)-invariant vector in (4). Both its orbital and fermion Weyl parities are even. The accepted singlet theorem places every physical SU(2) zero mode in this ordinary type. Therefore the restriction in (7) has zero kernel. Nonnegativity and compact resolvent imply

$$
g_{\mathrm{miss}}
:=\inf\sigma(H_2|_{\mathcal H_{\mathrm{miss}}})>0.
\tag{9}
$$

The same compactness also shows that only finitely many physical child eigenstates, counted with their full angular multiplicity, occur in this complement below any fixed energy ceiling.

## Nested free channel

The scalar limit of the $2+1$ channel with its child also split has coefficient space

$$
\mathscr C_2\otimes L^2(\mathbb R^9_y)\otimes F_{\mathrm{out}}.
\tag{10}
$$

Any ordinary signed representation occurring in (10) occurs in $\mathscr C_3$. This assertion retains the physical disconnected identifications; it is stronger than a connected stabilizer character test.

To prove it, choose Jacobi coordinates in which $x$ separates the labeled pair and $y$ separates that pair from the third singleton. Radial cutoff factors can place a nonzero coefficient of any specified type in a regular open cone with

$$
0<c_1\varepsilon|y|<|x|<c_2\varepsilon|y|,
\qquad 0<\varepsilon\ll1.
\tag{11}
$$

The cutoff commutes with Spin(9), the pair Weyl reflection and conjugation. The labeled pair is uniquely the closest pair on this cone. Its three $S_3/S_2$ translates are disjoint. Extend the coefficient to these translates by the actual Weyl action and set it to zero elsewhere, using a smooth supported cutoff first. The pair $S_2$ action is already imposed in (4), so this extension is well-defined. Disjointness prevents cancellation. Dividing by $\sqrt3$ gives an isometry on the supported coefficient. Equivariance of the extension preserves its ordinary type and conjugation sign.

For clarity about the sign, total conjugation on the split Cartan variables sends $(x,y)$ to $(-x,-y)$ and applies parity to both Clifford factors. The $x$ inversion and inner parity together are exactly the pair Weyl action, hence act trivially in (4). What remains is

$$
C_{2+1}=(-1)^{F_{\mathrm{out}}}\mathcal P_y,
\tag{12}
$$

the established physical ordinary $2+1$ convention. Internal SU(2) color conjugation is inner gauge conjugation and acts trivially. No sign is selected or discarded by the extension.

Let $\mathcal A_{\lambda,\chi}$ be the exact admitted physical child type set. Equivalently, $\mu\in\mathcal A_{\lambda,\chi}$ when some $\sigma\in\{44,84,128\}$ and $\ell\ge0$ satisfy

$$
V_\lambda\subset V_\mu\otimes\sigma\otimes\mathcal H_\ell,
\qquad
\chi=p_\sigma(-1)^\ell,
\tag{13}
$$

with $p_{44}=p_{84}=1$, $p_{128}=-1$, and $\mathcal H_{2,\mu}\ne0$. If $\mu$ also belongs to $\mathcal S_2$, inserting its occurrence in (4) into (13) gives a nonzero signed coefficient in (10), hence in $\mathscr C_3$. Consequently

$$
\mathscr C_{3,\lambda,\chi}=0
\quad\Longrightarrow\quad
\mathcal A_{\lambda,\chi}\cap\mathcal S_2=\varnothing.
\tag{14}
$$

In particular the singlet child type is then inadmissible. A physical SU(2) zero eigenstate cannot evade this conclusion: its representation is already witnessed by (8). Equation (14) also excludes all admitted child continuum at once, by (7), without treating small positive child energies as ground states or assuming uniform gaps separately in infinitely many types.

## Actual exterior comparison

If $\mathscr C_{3,\lambda,\chi}\ne0$, choose a smooth nonzero coefficient of this exact type supported on a compact regular set of normalized Cartan configurations. Such coefficients are dense because collisions have measure zero, and all shape cutoffs and compact-group projections preserve the signed sector. Dilate the centers by $R$ and insert the actual neutral fast vacuum with its physical density normalization. The established scalar channel trial construction gives normalized, weakly null physical vectors with form energy tending to zero. Its free kinetic energy is $O(R^{-2})$, and the compact-shape fast-slice errors tend to zero. Nonnegativity therefore yields $\tau_{\lambda,\chi}=0$.

Suppose instead that the free signed coefficient is absent. Define

$$
\tau^{2+1}_{\lambda,\chi}
=\inf_{\mu\in\mathcal A_{\lambda,\chi}}
\inf\sigma(H_{2,\mu}).
\tag{15}
$$

The admitted set is nonempty and has a finite candidate energy by the established physical [two-sign channel coverage](low-rank-superspin-channel.md); multiplying by the complete relative Clifford module also gives ordinary coverage. Equations (9) and (14) give

$$
0<g_{\mathrm{miss}}\le\tau^{2+1}_{\lambda,\chi}<\infty.
\tag{16}
$$

The infimum is attained by a physical SU(2) point eigenstate: the admitted reducing sum lies in the one compact-resolvent space (7), so only finitely many eigenstates can compete below any fixed candidate energy.

The actual [ordinary exterior threshold proof](su3-exterior-threshold.md) now applies with free-channel absence replacing its sufficient hypothesis $\lambda_3>4$. Its local analytic estimates do not use that numerical inequality. On regular singleton tubes the equivariant scalar extraction vanishes exactly because $\mathscr C_{3,\lambda,\chi}=0$; the uniform fast-complement estimate removes their bounded-energy mass. On each pair tube the extraction preserves the exact ordinary signed sector and retains the complete internal SU(2) operator on all internal scales. Its slow form obeys

$$
q_s[f]\ge\tau^{2+1}_{\lambda,\chi}\|f\|^2.
\tag{17}
$$

The noncommuting region is excluded by the quartic bound. First taking the radius to infinity at fixed tube width, then letting the width tend to zero, gives the exterior lower bound $\tau^{2+1}_{\lambda,\chi}$. Dyadic IMS and local elliptic compactness convert it to the essential lower bound. The physical pair-channel upper construction gives the reverse inequality, hence

$$
\tau_{\lambda,\chi}=\tau^{2+1}_{\lambda,\chi}\ge g_{\mathrm{miss}}.
\tag{18}
$$

This proves (2) and (3). No positive-energy superspin projection or limiting normalized-charge argument is needed: all cutoffs and scalar extractions intertwine ordinary rotations and canonical conjugation directly.

## Source and scope

The supplied [threshold manuscript introduction](../input/openai/threshold-bound-state/sections/01-introduction.tex), Theorem `thm:main`, states that $\dim\ker H_N=1$ for every $N\ge2$, and that its state is an even Spin(9) singlet. This source is explicitly accepted in [the input authority record](../input/README.md). For the argument above, the weaker Proposition `prop:singlet-parity` in [its algebra section](../input/openai/threshold-bound-state/sections/02-algebra.tex) is sufficient: every gauge-invariant square-integrable zero vector is a rotational singlet and even, without assuming its existence, uniqueness, dimension, or moments.

Lemma `lem:fast-line` in [the fast-analysis section](../input/openai/threshold-bound-state/sections/04-fast-analysis.tex) supplies the even neutral line and compatibility with block permutations without an extra scalar character. The ordinary outer sign convention is also stated explicitly in [the half-integral physical branch](su3-half-integral-channel-branch.md). These fix the Weyl and conjugation identifications used in (4), (11), and (12).

The finite representation input to this operator criterion is the nonvanishing condition in (2), retaining the actual Weyl and canonical conjugation action for every label of interest. A connected Spin(7) branching condition alone is insufficient if it discards the disconnected sign action. This criterion concerns the essential bottom; it neither constructs a positive eigenvalue nor excludes embedded point spectrum above that bottom. Removing the finite-dimensional full zero eigenspace does not change this essential threshold.
