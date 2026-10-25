# Binary Yukawa sign convention

Date: 2026-10-25. Batch: 097. A literal frame-label discrepancy became visible when fixing the physical color-current sign in the new connection calculation. This note states the globally consistent Yukawa convention used by the finite fast calculations and corrects the seven-map labels. The exact coefficient arrays are unchanged; no settled calculation is rerun.

## Color and Yukawa convention

For the trace-orthonormal Pauli colors and the matrix definition $\operatorname{ad}(q)_{bc}=\operatorname{Tr}(q_b[q,q_c])$, direct multiplication gives

$$
[q_3,q_1]=i\sqrt2\,q_2,
\qquad
\operatorname{ad}(q_a)=i\sqrt2\,E(e_a),
\qquad E(w)u=w\times u.
\tag{1}
$$

With $\mathfrak f(A)=i\eta^TA\eta/2$, the physical neutral color generator is

$$
J_a=\mathfrak f(E(e_a)\otimes I)=-iy_a,
\qquad
V_F=s\sqrt2\,\mathfrak f(D(B)),
\quad D(B)=\sum_iE(B_i)\otimes\Gamma_i.
\tag{2}
$$

The input Yukawa sign is $s=-1$. The finite fast scripts use $s=+1$ consistently: their fast Hamiltonian is $+\chi^T(\Gamma\otimes\operatorname{ad}b)\chi/2$, their slow-fast vertex is $+\chi^T(\Gamma\otimes A)\eta\,y$, and their neutral matrix is $N=+\Gamma\otimes\operatorname{ad}B$. Their fast ground covariance is therefore

$$
C=\frac12(I+\Gamma_e\otimes J_{\mathrm{fast}}).
\tag{3}
$$

This is a global sign convention, rather than a sign changed only in the neutral Sylvester insertion. Simultaneous inversion of all spatial matrices changes the global Yukawa sign while preserving the bosonic Hamiltonian; an equivalent presentation reverses all gamma matrices. The force-square and force-commutator comparisons are quadratic in $F=\partial_BV_F$ and remain unchanged under a consistent global reversal. The same-direction current $J\cdot(B\times p_B)$ likewise retains its sign under simultaneous spatial inversion.

## Literal seven-map label

The [published seven-coordinate contraction](binary-neutral-yukawa-square.md) used the plus convention of (2). Its actual child-frame function constructs minus the literal child-block matrices $A_0,A_1,A_2$ in the [frame basis](binary-fermion-frame-basis.md), whereas the four cross-block matrices are constructed with their displayed sign. Consequently the computed coordinate functions are

$$
\widehat Q_r=\epsilon_r\,\mathfrak f(A_r),
\qquad
(\epsilon_0,\ldots,\epsilon_6)=(-1,-1,-1,1,1,1,1).
\tag{4}
$$

The original note labeled these functions as $\mathfrak f(A_r)$ without the first three minus signs. Its map table, script metadata and recorded metadata now explicitly use (4). No numerical or exact coefficient value is changed.

For a fixed set of gamma and literal frame matrices, let $\widehat{\mathcal C}_r$ denote the recorded columns. The literal-frame maps in the two Yukawa signs are

$$
\begin{array}{c|cc}
& r=0,1,2&r=3,4,5,6\\ \hline
s=+1&-\widehat{\mathcal C}_r&+\widehat{\mathcal C}_r\\
s=-1&+\widehat{\mathcal C}_r&-\widehat{\mathcal C}_r.
\end{array}
\tag{5}
$$

The second row follows because the constant map is linear in $F$ when its coordinate function is held fixed. Thus the rank-seven image, the frozen coefficient's failure to belong to that image before Gauss, and every force-square identity are unchanged. A matching calculation that uses individual frame coefficients must use the literal signs in (5).

## Current calculation

The new longitudinal and transverse connection scripts use the plus convention throughout and define $E=\operatorname{ad}(q)/(i\sqrt2)$, so their current basis is exactly $J=\mathfrak f(E)$. The [connection-slice result](binary-first-child-connection-slice.md) is stated in that physical current basis. The initial opposite sign used while naming the new longitudinal test matrix was corrected before its final record; the physical source matrices and the static-versus-dynamical decomposition were not changed.

This is a narrow convention correction with explicit provenance. It does not alter the frozen quartic, the canonical constant quartic, the exact scalar metric, or the global order-five remainder claim. Those statements retain their stated graph and physical-completion limitations.
