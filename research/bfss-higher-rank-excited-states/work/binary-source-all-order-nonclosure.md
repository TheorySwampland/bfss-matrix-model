# Binary source all-order algebraic nonclosure

Date: 2026-10-23. Batch: 087. Status: every finite collection of the actual scalar-reference observation rows is independent in its first component. Consequently no finite algebraic combination of the complete Taylor hierarchy isolates a nonzero shape observation of the degree-five datum. This covers every finite truncation, not just the first few Hermite rows. It does not decide the closure of the infinite system or construct an invisible physical eigenstate.

The unit [ENTRY](../ENTRY.md) was read fully. Inputs are the exact recurrence in [source observation module](binary-source-observation-module.md), the original preparation in [source adjoint reduction](binary-source-adjoint-reduction.md), and the rational coefficient formulas in [source shape coordinate](binary-source-shape-coordinate.md). No old coefficient or numerical calculation is rerun.

## Exact row

Fix $h>0$, $t=h^2$, $\sigma=h^{2/3}$ and the energy $E$. Keep the original real odd shape profile

$$
g=n_g^{-1}\theta g^0,\qquad
g^0=c_\sigma C
\exp\!\left[-\frac{(R-R_0)^2+C^2}{2\sigma^2}\right],
\tag{1}
$$

where the original reflected cutoff $\theta$ equals one on an open neighborhood of $(R_0,0)$. The positive constant $c_\sigma$ is immaterial below. The shape differential expression and the actual scalar potential coefficients are

$$
A=-\frac{h^2}{2}(\partial_R^2+\partial_C^2)+2\sqrt2R-E,
\qquad
\alpha_j=\binom{1/2}{j}\left(\frac32\right)^j
\left(a_+^{1-2j}+a_-^{1-2j}\right),
$$
$$
a_\pm=R/\sqrt2\pm\sqrt{3/2}\,C.
\tag{2}
$$

Thus each $\alpha_j$ is rational in $(R,C)$ and is homogeneous of degree $1-2j$ on the regular chart.

Use the accepted ordered polynomials $P_{l,n}$, with

$$
P_{l,0}=1,\qquad
P_{l,n+1}=A P_{l,n}
+\sum_{j=1}^n
\frac{\Delta_{l,n}}{\Delta_{l,n-j}}\alpha_jP_{l,n-j},
\qquad
\Delta_{l,n}=(2h^2)^n n!(l+4)_n.
\tag{3}
$$

For $n\ge0$, define the actual compactly supported row functions

$$
q_n=P_{7,n}^*g,\qquad
r_n=W_{n+1}^*g,\qquad
W_{n+1}=P_{5,n+1}-P_{7,n}A.
\tag{4}
$$

The adjoints reverse every ordered word. Since $A$ and the real multipliers $\alpha_j$ preserve the original scalar parity, all $q_n,r_n$ are odd in $C$. All cutoff derivative terms remain in (4).

The full scalar-reference Taylor constraints are

$$
\langle q_n,d\rangle+\langle r_n,c_5\rangle
=\langle g,R_{n+1}\rangle,\qquad
d=Ac_5+180h^2c_7.
\tag{5}
$$

The right side retains the complete forcing combinations of the cited recurrence. No claim that this forcing vanishes for a physical eigenfield is made.

## Leading degree

For every fixed $n$, on the cutoff plateau the quotient

$$
Q_n(R,C)=\frac{P_{7,n}^*g^0}{g^0}
\tag{6}
$$

is rational on $C\ne0$, $a_+a_-\ne0$. This follows from

$$
\frac{\partial_Rg^0}{g^0}
=-\frac{R-R_0}{\sigma^2},
\qquad
\frac{\partial_Cg^0}{g^0}
=\frac1C-\frac C{\sigma^2},
\tag{7}
$$

and the rationality of every multiplier in (2). Rationality is used only to continue an identity obtained on the actual plateau; the source itself is never extended beyond its original support.

Fix $C=C_*\ne0$. As $R\to+\infty$ in the regular region,

$$
\boxed{
Q_n(R,C_*)=
\left(-\frac{h^2}{2\sigma^4}\right)^nR^{2n}
+O(R^{2n-1}).
}
\tag{8}
$$

Here is a direct induction that keeps every ordered term. Assign weight one to $A$ and weight $j+1$ to the letter $\alpha_j$. Recurrence (3) makes every word in $P_{l,n}$ have weight $n$. Its unique word without a multiplier is $A^n$, with coefficient one.

Conjugating $A$ by $g^0$ and applying it to a rational function with polynomial growth $O(R^d)$ can raise the growth degree by at most two. The degree-two multiplication term is exactly $-h^2R^2/(2\sigma^4)$; the linear potential and all derivative terms have lower degree. Multiplication by $\alpha_j$ changes the degree by at most $1-2j$. These statements hold with the finitely many $C$ derivatives involved, for $C$ in a compact interval avoiding zero.

A word containing multiplier indices $j_1,\ldots,j_k$ and $a$ copies of $A$ has

$$
a+\sum_{\nu=1}^k(j_\nu+1)=n.
$$

Its conjugated growth degree is at most

$$
2a+\sum_{\nu=1}^k(1-2j_\nu)
=2n-\sum_{\nu=1}^k(4j_\nu+1)
\le2n-5
\quad(k\ge1).
\tag{9}
$$

Reversing the word in the adjoint does not change this bound. The sole leading contribution therefore comes from $A^n$, proving (8). Neither commutation of $A$ through a coefficient nor a fixed finite Hermite expansion is used.

## All finite truncations

The functions

$$
\boxed{q_0,q_1,\ldots,q_N\ \text{are linearly independent for every }N.}
\tag{10}
$$

Indeed, suppose $\sum_{n=0}^N c_nq_n=0$ in the actual shape Hilbert space. The smooth equality holds on the cutoff plateau. Dividing by $g^0$ on a smaller plateau with $C\ne0$ gives the rational identity $\sum c_nQ_n=0$. Clearing its finite denominators makes a polynomial vanish on a nonempty open set, hence identically. It may therefore be evaluated along $C=C_*$ and large positive $R$. The highest nonzero index would have the nonzero leading coefficient in (8), a contradiction. This argument holds for every fixed energy and every $h>0$.

Let $\mathscr A$ be the algebraic span of the actual row pairs:

$$
\mathscr A=\operatorname{span}_{\rm finite}
\{(q_n,r_n):n\ge0\}.
$$

Then

$$
\boxed{\mathscr A\cap(\{0\}\oplus\mathcal H_{\rm sh})=\{(0,0)\}.}
\tag{11}
$$

Thus a finite scalar combination of (5) cannot eliminate $d$ and leave a nonzero observation of $c_5$. In particular it cannot isolate $\langle p(\alpha_1,\alpha_2)g,c_5\rangle$ for any nonzero row of that form. The coefficient algebra separates the shape coordinates, but those multiplier rows are not supplied by finite elimination of this exact hierarchy.

There is also an all-order finite-jet consequence. For any $N$, any smooth admissible $c_5$, and any prescribed first $N+1$ right sides in (5), independence supplies a $d$ in $\operatorname{span}\{q_0,\ldots,q_N\}$ satisfying them. Put

$$
c_7=\frac{d-Ac_5}{180h^2}.
\tag{12}
$$

The original recurrence then supplies the needed finite normal jets. The construction preserves the allowed odd shape parity. It includes the case of zero scalar-reference forcing with arbitrary $c_5$. Constants of the finite inverse Gram can grow with $N$ and $h^{-1}$; no uniform estimate or convergence of these finite constructions is asserted.

## Legal operation and infinite completion

Finite-order radial differentiation followed by a finite Taylor extraction only forms finite scalar combinations of the same constraints. Applying a tangential differential operator to an unaveraged identity would instead change the observation row: the measured output in (5) is already a scalar after the fixed $g$ pairing. Such left tangential operations are not operations on the original radial input. Likewise, multiplying a physical range vector by $\alpha_j$ introduces the actual Hamiltonian commutator and the ordered-preparation commutator recorded in the shape-coordinate note.

This identifies the specific failure of a finite-generation shortcut. Enlarging to a ring that permits arbitrary tangential differential coefficients changes the allowed observations. Finite generation in that enlarged ring would not establish generation under the actual radial operations. In the latter algebraic row space, (11) prevents the required elimination at every finite order.

Equation (11) does not persist automatically under an infinite Hilbert or graph closure. For these actual rows, independence defines an operator

$$
T_0q_n=r_n
\quad\text{on}\quad
\operatorname{span}_{\rm finite}\{q_n:n\ge0\}.
\tag{13}
$$

Put $\mathcal M=\overline{\operatorname{span}\{q_n:n\ge0\}}$ and view $T_0$ as a densely defined operator from $\mathcal M$ to $\mathcal H_{\rm sh}$. Its algebraic graph is $\mathscr A$. If a sequence of legal finite combinations has first component tending to zero while its second component tends to a nonzero limit, that limit is a vertical vector in the completed graph. Independence does not exclude this. Conversely, proving this particular operator closable would exclude such vertical limits, but would not by itself give completeness or physical source visibility.

For zero forcing, the full countable Hilbert pairings in (5) amount to membership of $c_5$ in the domain of $T_0^*$, with the component of $d$ in the closed span of the $q_n$ equal to $-T_0^*c_5$. Their relation to smooth normal Taylor data still requires the actual graph regularity and convergence. No estimate on $T_0$, no density statement for its adjoint domain, and no construction of a full solution are claimed here.

The new conclusion is therefore algebraic and all-order: every finite Taylor truncation remains underdetermined in exactly the same first-component direction, and finite legal elimination cannot turn the known shape-coordinate algebra into independently observed multipliers. The actual infinite graph completion, complete forcing, physical filter and collar terms, and global eigenfield equation remain necessary for a spectral conclusion.
