# SU(4) inherited return Gram

Date: 2026-10-20. Batch: 059. Status: exact flattening of the recursive positive reference into source columns, an exact redundant-coordinate return, and the principal Gram and return on the inherited refinement and two-leaf model. The principal operator retains a complete child return on a deep $31$ region. No global weighted Fredholm theorem or source-division theorem is asserted here. These deductions await independent review. The unit [entry](../ENTRY.md) was read in full.

## Exact source column

Let $\mathscr E=\operatorname{Ran}P_2^+$, let $\iota:\mathscr E\to\mathcal H_2$ be its isometric inclusion, and write

$$
V_2=\gamma\iota\iota^*,\qquad
W_3=B_3B_3^*,\qquad W_4=B_4B_4^*.
\tag{1}
$$

The finite positive coefficients of the actual probes are absorbed in $B_3$ and $B_4$. The first probe acts in the complete SU(3) child and the last acts in the parent. Put $I_a=L_a^*$ and $I_{32,b}=L_{32,b}^*$. Every $I$ retains its actual scalar partition weight, physical output cutoff, fast cutoff, density, and frame identification.

The exact child column map is

$$
\mathcal J_3=
\left(\{\sqrt\gamma I_{32,b}(\iota\otimes1_y)\}_b,\ B_3\right),
\qquad
V_3=\mathcal J_3\mathcal J_3^*.
\tag{2}
$$

The flattened parent map $\mathcal J:\mathscr X\to\mathcal H_4$ consists of the following columns, with the finite physical chart label understood:

$$
\begin{array}{c|c|c}
\text{column}&\text{map}&\text{source space}\\ \hline
31,b&
\sqrt\gamma I_{31}(I_{32,b}(\iota\otimes1_y)\otimes1_z)&
\mathscr E\otimes L^2_y\otimes L^2_z\\
31,W&
I_{31}(B_3\otimes1_z)&
\mathbb C^{r_3}\otimes L^2_z\\
22,1&
\sqrt\gamma I_{22}(\iota\otimes1_{\mathcal H_2}\otimes1_y)&
\mathscr E\otimes\mathcal H_2\otimes L^2_y\\
22,2&
\sqrt\gamma I_{22}(1_{\mathcal H_2}\otimes\iota\otimes1_y)&
\mathcal H_2\otimes\mathscr E\otimes L^2_y\\
211&
\sqrt\gamma I_{211}(\iota\otimes1_{18})&
\mathscr E\otimes L^2(\mathbb R^{18})\\
4,W&B_4&\mathbb C^{r_4}.
\end{array}
\tag{3}
$$

Each nine-dimensional center includes its prescribed Clifford factor. Tensor products, equal-block exchange, and finite permutation restrictions have their physical graded meaning. They can be implemented by first defining the displayed equivariant map and then restricting to its invariant source space. Ordered copies of a physical chart are not additional terms in (3).

With the orthogonal direct sum of the displayed source spaces,

$$
\boxed{V_4+W_4=\mathcal J\mathcal J^*,\qquad
h_{\rm r}=H_4+\mathcal J\mathcal J^*.}
\tag{4}
$$

This is exact and uses no orthogonality between columns. In particular the $31,W$ column is not finite rank in the parent: its complete outer center remains. Both $22$ columns retain the other complete SU(2) Hilbert space.

## Exact redundant-coordinate return

For nonreal $z$, let $R_{\rm r}(z)=(h_{\rm r}-z)^{-1}$ and define

$$
\mathcal M(z)=1_{\mathscr X}-\mathcal J^*R_{\rm r}(z)\mathcal J.
\tag{5}
$$

The usual resolvent identity gives

$$
(H_4-z)^{-1}
=R_{\rm r}(z)+R_{\rm r}(z)\mathcal J
\mathcal M(z)^{-1}\mathcal J^*R_{\rm r}(z).
\tag{6}
$$

In particular, the correct return starts with the full matrix in (5), including every cross block. Its nonreal inverse exists because both self-adjoint resolvents exist; explicitly it is $1+\mathcal J^*(H_4-z)^{-1}\mathcal J$.

Write $\Gamma=\mathcal J^*\mathcal J$ and
$\mathscr X_0=(\ker\mathcal J)^\perp$.
Then (5) reduces exactly as

$$
\mathcal M(z)=1_{\ker\mathcal J}\oplus
\mathcal M(z)|_{\mathscr X_0}.
\tag{7}
$$

Thus an exact redundant coordinate is an identity block, not an artificial return kernel. For example $\mathcal Jc=0$ and $\mathcal M(z)c=0$ imply $c=0$. Exact redundancy can safely be retained.

For an abstract minimal representation let $V=\mathcal J\mathcal J^*$ and let $U:\mathscr X_0\to\overline{\operatorname{Ran}\mathcal J}$ be the polar unitary. Then

$$
\mathcal J=V^{1/2}U,\qquad
U\mathcal M(z)|_{\mathscr X_0}U^*
=1-V^{1/2}R_{\rm r}(z)V^{1/2}.
\tag{8}
$$

No inverse of $\Gamma$ is needed. Its range need not be closed: physical cutoffs can create arbitrarily small Gram eigenvalues. Consequently (8) alone gives no weighted or local control of the polar unitary. It is an exact Hilbert-space quotient, not a justification for applying $\Gamma^{-1/2}$ to the physical source.

## Same-leaf incidence

Consider a fixed fine exterior with one retained compact pair $\ell$. On a $31\to211$ collar its nested column and direct column have the same leading fine Gaussian section. The actual comparison in [inherited penalty comparison](su4-inherited-penalty-comparison.md), equations (11)--(13), is a form-graph-to-Hilbert estimate. It becomes a small Hilbert-operator estimate after a fixed model-energy factor; an unfiltered small norm is not asserted.

In common fine coordinates, let $\chi_a$ denote the outer scalar partition and let $\eta_{a,b}$ denote the inner scalar partition when the path descends through $31$. For a path $p$ leading to the same pair set

$$
w_p=
\begin{cases}
\chi_a\eta_{a,b},&p=(31,a,b),\\
\chi_a,&p=(211,a)\text{ or a common refined }22\text{ path}.
\end{cases}
\tag{9}
$$

Frame weights are included in these quantities. If several inner frame charts represent the same physical leaf, all their squared weights are summed once.

The precise incidence identity for a retained pair is

$$
\mu_\ell
=\sum_a\chi_a^2
\left(\sum_{\substack{p\text{ below }a\\p\text{ represents }\ell}}
|\eta_{a,p}|^2\right)
=\sum_a\chi_a^2=1.
\tag{10}
$$

For a direct path the parenthesized sum is one. For a nested path it is the inner squared partition on that fine sector. Every active description in this sector contains the same surviving pair. A breaking pair, an incompatible pair, and $W_3$ contribute only their already established internal tails on this comparable-scale refinement.

Equation (10) is exact for the common scalar representatives. Returning to the original physical cutoffs retains the actual coordinate and density errors: the coarse-radius replacement costs $O(R^{-2})$ on the positive leaf columns and the section comparison costs $O(R^{-3/2})$ in the stated graph norm. The exact physical equality remains (4), not an assertion that all original cutoffs commute with $P_2^+$.

After identifying copies of the same common fine source by their physical unitary identifications, define the row operator

$$
C(f_p)_p=\sum_p w_p f_p.
\qquad CC^*=1.
\tag{11}
$$

The leading column and its Gram on these copies are

$$
\mathcal J_{\ell,0}=\sqrt\gamma\,I_\ell C,\qquad
\Gamma_{\ell,0}=\gamma C^*C,\qquad
(\Gamma_{\ell,0})_{pq}=\gamma w_p w_q\,1.
\tag{12}
$$

Here the common normalized fine embedding is isometric in the ideal exterior model. The nonzero eigenvalue in the path index is $\gamma$, and every direction orthogonal to the weight vector is redundant. The coefficient is not $\gamma$ times the number of active charts.

The cross block in (12) is generally noncompact. Take normalized center packets escaping along a ray where two weights have nonzero limits, with the fixed positive child column retained. Their images under $w_pw_q$ have norm bounded below. The same mechanism survives a fixed smooth energy localization. Hence a nested/direct cross Gram cannot be put into a compact collar error.

## The continuous spectator at a refinement

A $22,1$ source and a $211$ source do not have the same entire Hilbert space. When the second pair breaks, their common fine sector is related by

$$
U_{22}=1_{\mathscr E}\otimes I_{2\to11}\otimes1_y:
\mathscr E\otimes L^2_x\otimes L^2_y
\longrightarrow
\mathscr E\otimes\mathcal H_2\otimes L^2_y,
\tag{13}
$$

followed by the fixed mass-normalized Jacobi and physical Clifford identification. Thus the leading cross block is of the form

$$
\mathcal J_{22,1}^*\mathcal J_{211}
\ \sim\ \gamma w_{22}w_{211}\,U_{22},
\tag{14}
$$

not a scalar identity on the full SU(2) spectator. The reverse block is its adjoint. The approximation has the graph-norm qualification stated above.

For an ideal uncut normalized fine section, $U_{22}$ is isometric. Its range is the shared fine sector, where (11)--(12) eliminate duplicate descriptions. Its orthogonal complement is still part of the full $22$ spectator source. It is not deleted by that quotient.

For the actual cut $I_{2\to11}=\chi J_{2\to11}$,

$$
U_{22}^*U_{22}
=1_{\mathscr E}\otimes
(J_{2\to11}^*\chi^2J_{2\to11})\otimes1_y.
\tag{15}
$$

Thus $1-U_{22}U_{22}^*$ is not generally an orthogonal projection. One must either keep (15) in the exact Gram, work on a fine plateau where the cut is one, or use its genuine polar partial isometry with its support recorded. The complete Gram (5) requires none of these replacements.

## Two genuine leaves in \(22\)

The two physical penalties in a deep $22$ region are different. Suppress the common outer center in the notation and put

$$
P_1=P_2^+\otimes1,\quad
P_2=1\otimes P_2^+,\quad
N=P_1+P_2,\quad
K_{22}=H_2\otimes1+1\otimes H_2+T_y.
\tag{16}
$$

They commute with one another and with $K_{22}$. Let
$U_1=\iota\otimes1$ and $U_2=1\otimes\iota$.
The ideal source map is

$$
\mathcal J_{22,0}=\sqrt\gamma[U_1,U_2],\qquad
\mathcal J_{22,0}\mathcal J_{22,0}^*=\gamma N,
\tag{17}
$$

and its source Gram is

$$
\Gamma_{22,0}
=\gamma
\begin{pmatrix}
1&U_1^*U_2\\
U_2^*U_1&1
\end{pmatrix}.
\tag{18}
$$

The off-diagonal map is nonzero exactly on the duplicated
$\mathscr E\otimes\mathscr E$ sector. The decomposition is explicit:

* On $\mathscr E\otimes(1-P_2^+)\mathcal H_2$ in the first source, the eigenvalue is $\gamma$.
* On $(1-P_2^+)\mathcal H_2\otimes\mathscr E$ in the second source, the eigenvalue is $\gamma$.
* On two copies of $\mathscr E\otimes\mathscr E$, the normalized diagonal $(v,v)/\sqrt2$ has eigenvalue $2\gamma$, and the normalized difference $(v,-v)/\sqrt2$ has eigenvalue zero.

Removing the last difference does not remove the double-point physical state. Its remaining column has amplitude $\sqrt{2\gamma}$, because that state receives both genuine penalties.

For a shared actual outer cut, replace (18) by

$$
\gamma
\begin{pmatrix}
U_1^*I_{22}^*I_{22}U_1&
U_1^*I_{22}^*I_{22}U_2\\
U_2^*I_{22}^*I_{22}U_1&
U_2^*I_{22}^*I_{22}U_2
\end{pmatrix}.
\tag{19}
$$

The difference coordinate is still in the exact kernel because its two physical columns cancel before applying $I_{22}$. The exact nonzero values $\gamma$ and $2\gamma$, however, belong to the ideal model (18), not to an arbitrary cut Gram.

The cross block on the double-point sector retains the outer center identity and is therefore noncompact. It cannot be removed by saying that both internal point spaces are finite dimensional.

## Principal return with the correct count

For one common retained pair, let
$K_\ell=H_2|_{\mathscr E}+T_{18}$.
The ideal reference on that source is $K_\ell+\gamma$. Equations (11)--(12) give

$$
\mathcal M_{\ell,0}(z)
=1-\gamma C^*(K_\ell+\gamma-z)^{-1}C.
\tag{20}
$$

Under the orthogonal decomposition $\ker C\oplus\operatorname{Ran}C^*$ this is

$$
1_{\ker C}\ \oplus\
C^*(K_\ell-z)(K_\ell+\gamma-z)^{-1}C.
\tag{21}
$$

The common source coordinate therefore has one mass $\gamma$. The unused path coordinates have return identity. If the weights vary spatially, (21) remains valid as an operator identity: $C$ is the actual multiplication row and $CC^*=1$. The corresponding kinetic operator in the redundant coordinates is $C^*K_\ell C$ on $\operatorname{Ran}C^*$, not a diagonal list of independent copies of $K_\ell$. Differentiating $C$ produces the associated partition derivatives; these terms must be retained if one writes a differential source equation.

For the two-leaf $22$ model, quotienting the zero direction in (18) identifies the active source with
$\operatorname{Ran}(P_1\vee P_2)$.
Its column is $\sqrt\gamma N^{1/2}$ and

$$
\boxed{
\mathcal M_{22,0}^{\rm red}(z)
=1-\gamma N(K_{22}+\gamma N-z)^{-1}
=(K_{22}-z)(K_{22}+\gamma N-z)^{-1}.
}
\tag{22}
$$

Thus the one-leaf sectors have denominator $K_{22}+\gamma-z$ and the two-leaf sector has denominator $K_{22}+2\gamma-z$. Equivalently, before quotienting, the first column sees the full reference model

$$
e+\gamma+h_2^{\rm spectator}+T_y-z,
\qquad h_2^{\rm spectator}=H_2^{\rm spectator}+\gamma P_2^+.
\tag{23}
$$

Its spectator is not replaced by a point projection. In particular the original numerator still contains $e+H_2^{\rm spectator}+T_y-z$ and its continuous threshold at $e+0$.

On an admitted neighborhood with $\gamma>M$, the active massive factors
$D_\ell=K_\ell+\gamma-z$ and
$D_{22}=K_{22}+\gamma N-z$ have positive real part bounded away from zero. Their exact normalization gives

$$
D_\ell^{1/2}\mathcal M_{\ell,0}^{\rm red}(z)D_\ell^{1/2}
=K_\ell-z,\qquad
D_{22}^{1/2}\mathcal M_{22,0}^{\rm red}(z)D_{22}^{1/2}
=K_{22}-z.
\tag{24}
$$

The kernel coordinate is removed before this massive normalization, or kept as its identity block. Assigning it the same unshifted kinetic denominator would introduce a needless threshold singularity.

## Deep \(31\) retains a child return

There is no corresponding global replacement of the entire $31$ child by the common fine coordinates. On a deep $31$ model the actual flattened column is
$\mathcal J_3\otimes1_z$,
the reference is $h_3+T_z$, and the exact retained source return is

$$
\boxed{
\mathcal M_{31,0}(z)
=1-(\mathcal J_3^*\otimes1)
(h_3+T_z-z)^{-1}
(\mathcal J_3\otimes1).
}
\tag{25}
$$

After Fourier transformation in $z$, it is the direct integral of

$$
\mathcal M_3(z-|k|^2/2)
=1-\mathcal J_3^*
(h_3-(z-|k|^2/2))^{-1}\mathcal J_3.
\tag{26}
$$

The child map in (2), including $B_3$, remains exact. Its nontrivial inner Gram and its cross block between a leaf column and $B_3$ cannot be put into a compact parent remainder. Even a compact nonzero child block becomes noncompact after tensoring with the unrestricted outer center. Likewise $V_3$ need not commute with $H_3$, so its complete return is not obtained by substituting a scalar $\gamma$ into a free denominator.

On the comparable-scale $31\to211$ collar, (25) must match the common fine model (20). In the deep child region it remains (25). This is a recursive principal return, with full child spectral dependence, rather than one finite-fiber Newton operator.

## Complete-product inverse family

There is nevertheless a direct inverse identity for every complete product. Let $K_0$ be its original complete product Hamiltonian, let $C$ be its actual column map, and set

$$
K_1=K_0+CC^*,\qquad
R_j(z)=(K_j-z)^{-1},\qquad
M_C(z)=1-C^*R_1(z)C.
\tag{27}
$$

Use $C=\mathcal J_3\otimes1$ for the complete $31$ product, $C=\sqrt\gamma[U_1,U_2]$ for $22$, and the single positive leaf column for $211$. The nonreal resolvent identity gives exactly

$$
\boxed{M_C(z)^{-1}=1+C^*R_0(z)C.}
\tag{28}
$$

This formula retains every child threshold, full spectator, Gram cross block, and child probe. It does not require diagonalizing the child return in (25).

Choose a fixed positive elliptic source operator $D\ge1$. On the corresponding form spaces the normalization
$L_C(z)=D^{1/2}M_C(z)D^{1/2}$
has the exact inverse

$$
L_C(z)^{-1}
=D^{-1}+D^{-1/2}C^*R_0(z)CD^{-1/2}.
\tag{29}
$$

The [inherited threshold return](su4-inherited-threshold-return.md) constructs the weighted, compact, norm-continuous extension of this normalized inverse family from the complete-product free-center estimate for total weights $s>1$ and the actual weighted column bounds. At the real boundary the right side of (29), using the original complete-product resolvent boundary value, defines the inverse family. No raw boundary action of $M_C(z)$ on an arbitrary negatively weighted coordinate space is inferred.

Equations (27)--(29) are complete-product statements. They do not by themselves identify the asymptotic operator of the full physical return (5) in those weighted spaces. The noncompact source transitions described above still have to be included in that physical comparison.

## Consequence for a complete return construction

Equations (3)--(8) already give the exact algebraic return for the positive physical reference. Equations (20)--(26) identify which parts of its exterior principal operator must be kept:

* Same-leaf path incidence collapses to one penalty through the squared partition.
* Two genuine positive leaves retain the count $N=2$ on their common physical state.
* The $22$ continuous spectator remains present, with the actual partial-isometry transition to a fine $211$ source.
* A deep $31$ region retains the full child return and the persistent child probe.

The finite parent probe $B_4$ gives a genuine finite coordinate and its exact cross blocks in (5). It can be treated as a finite border only after it has been retained in this complete return.

These conclusions do not yet prove that the exact matrix (5) differs compactly from an invertible weighted principal operator. Beyond the complete-product inverse families (29), that step requires a compatible weighted physical comparison across the partial source transitions, with their actual conormal and cutoff terms retained. The five-half-power binary dressed column alone does not establish that comparison for the full source spaces in (3). In particular neither a global Gram equal to one nor a compact-error deletion of the off-diagonal blocks is available.
