# Spin spectral gauge entropy

Fixing a maximal-spectrum matrix does not by itself remove the ordinary operator entropy of a repeated spin representation. For \(n=2m\), there is an exact spin-\(\tfrac12\) multiplicity family with a fixed diagonal maximal-spectrum matrix and with

\[
\boxed{
\log\mathcal N(\epsilon)
\ge\frac{n^2}{4}\log\!\left(\frac{D}{2\epsilon}\right),
\qquad 0<\epsilon<D/2.
}
\tag{1}
\]

The bound allows covering centers outside the family. The family is a single simultaneous \(SU(n)\)-orbit, so this is an obstruction to an ordinary cover before removing the residual gauge freedom, not an obstruction to a quotient or a canonical representative cover.

The [entry](../ENTRY.md) was read in full, and the Markdown style skill was applied. This is a new elementary construction and volume argument. No estimate for arbitrary almost-commuting tuples is used.

## Exact multiplicity family

Let \(m\ge1\), \(n=2m\), and \(D>0\). For \(U\in U(m)\), set

\[
\begin{aligned}
B_1(U)&=
D\begin{pmatrix}0&U\\U^\dagger&0\end{pmatrix},\\
B_2(U)&=
D\begin{pmatrix}0&-iU\\iU^\dagger&0\end{pmatrix},\\
B_3(U)&=
D\begin{pmatrix}I_m&0\\0&-I_m\end{pmatrix},
\qquad
B_I(U)=0\quad(4\le I\le9).
\end{aligned}
\tag{2}
\]

These matrices are traceless Hermitian, have operator norm \(D\), and satisfy

\[
[B_i(U),B_j(U)]_R
=2D\,\varepsilon_{ijk}B_k(U),
\qquad 1\le i,j\le3.
\tag{3}
\]

Thus the complete spin commutator relations hold throughout the family.
Writing \(G_U=\operatorname{diag}(U,I_m)\), one has

\[
B_i(U)=G_UB_i(I_m)G_U^\dagger.
\tag{4}
\]

Multiplication of \(G_U\) by a scalar phase changes its determinant but not its conjugation action. Choosing that phase appropriately makes \(G_U\) special unitary. Hence all tuples in (2) lie in one \(SU(n)\)-orbit.

The Pauli anticommutation relations also hold, so for every real \(t\in\mathbb R^3\),

\[
\left(\sum_{i=1}^3t_iB_i(U)\right)^2
=D^2|t|^2I_n.
\tag{5}
\]

For \(t\ne0\), the linear combination has precisely the two eigenvalues
\(\pm D|t|\), each of multiplicity \(m\). Therefore the fixed diagonal matrix

\[
A=B_3(U)=D\operatorname{diag}(I_m,-I_m)
\tag{6}
\]

is already a maximal-spectrum choice in the real span of the tuple.

Relative to its two spectral blocks, \(B_1\) and \(B_2\) have zero diagonal blocks, and their entire contents are off-diagonal remainder data. In particular, the ordinary entropy below survives after fixing this maximal-spectrum direction, its eigenvalues, and its spectral projections.

## Exact remainder metric

For any complex matrix \(M\),

\[
\left\|\begin{pmatrix}0&M\\M^\dagger&0\end{pmatrix}\right\|_{\rm op}
=\|M\|_{\rm op},
\tag{7}
\]

because the square is \(\operatorname{diag}(MM^\dagger,M^\dagger M)\).
Applying this identity to (2) gives

\[
\boxed{
\max_I\|B_I(U)-B_I(V)\|_{\rm op}
=D\|U-V\|_{\rm op}.
}
\tag{8}
\]

The same equality holds if the metric retains only the selected off-diagonal remainder pair \((B_1,B_2)\).

Thus it suffices to lower-bound the operator covering number of \(U(m)\).

## Cayley ball

Let \(\operatorname{Herm}(m)\) have its real dimension \(m^2\), its operator norm, and its Lebesgue measure. On its unit ball define

\[
\mathcal C(H)=(I+iH)(I-iH)^{-1},
\qquad H=H^\dagger,\quad\|H\|_{\rm op}\le1.
\tag{9}
\]

The inverse in (9) exists because the eigenvalues of \(I-iH\) have nonzero modulus. Direct multiplication shows that \(\mathcal C(H)\) is unitary. Also,

\[
\mathcal C(H)=2(I-iH)^{-1}-I.
\tag{10}
\]

Consequently

\[
\mathcal C(H)-\mathcal C(K)
=2i(I-iH)^{-1}(H-K)(I-iK)^{-1}.
\tag{11}
\]

Since \(\|I-iH\|_{\rm op}\le\sqrt2\) and likewise for \(K\), rearranging (11) yields

\[
\boxed{
\|H-K\|_{\rm op}
\le\|\mathcal C(H)-\mathcal C(K)\|_{\rm op}.
}
\tag{12}
\]

This elementary lower Lipschitz bound is sufficient; no volume formula for the unitary group is needed.

## Covering lower bound

Consider any ordinary operator \(\epsilon\)-cover of the tuple family (2), with \(M\) centers. The centers may be arbitrary tuples in the ambient matrix space.
Restrict this cover to the subfamily

\[
B(\mathcal C(H)),
\qquad H\in\operatorname{Herm}(m),\quad\|H\|_{\rm op}\le1.
\tag{13}
\]

For each covering ball meeting the subfamily, choose one witness \(H_j\) from that intersection. If another \(H\) maps into the same ball, the triangle inequality, (8), and (12) give

\[
D\|H-H_j\|_{\rm op}
\le
\|B(\mathcal C(H))-B(\mathcal C(H_j))\|_{\max}
\le2\epsilon.
\tag{14}
\]

Thus the operator unit ball in the \(m^2\)-dimensional real space \(\operatorname{Herm}(m)\) is covered by at most \(M\) translates of its radius-\(2\epsilon/D\) ball. Volume comparison gives

\[
\operatorname{vol}B_{\rm op}(1)
\le
M\left(\frac{2\epsilon}{D}\right)^{m^2}
\operatorname{vol}B_{\rm op}(1).
\tag{15}
\]

Cancelling its positive finite volume proves

\[
\boxed{
M\ge\left(\frac D{2\epsilon}\right)^{m^2}.
}
\tag{16}
\]

Since \(m^2=n^2/4\), this is (1).

For fixed \(\epsilon\), taking \(D\) polynomially large in \(n\) already gives ordinary entropy of order \(n^2\log n\). Therefore a bound
\(Cn^2+Cn\log(\mathrm e+D)\), uniform in \(n,D\), cannot cover all representatives in (2) without further gauge selection.

## Residual gauge and scope

The centralizer of \(A\) contains independent unitary changes of basis in its two \(m\)-dimensional eigenspaces. Such changes send

\[
U\longmapsto V_+UV_-^\dagger.
\tag{17}
\]

This action is transitive on \(U(m)\). A canonical ladder identification can set \(U=I_m\), and the quotient family then has only one point. Thus the lower bound does not apply to a construction that explicitly chooses one representative for this residual gauge freedom.

The example also has large curvature when \(D\) is large. From (3) and
\(\operatorname{Tr}B_i^2=nD^2\),

\[
\boxed{
\kappa(B)^2
=\sum_{i<j}\|[B_i,B_j]_R\|_{\rm HS}^2
=12nD^4.
}
\tag{18}
\]

An absolute bound \(\kappa(B)\le A\sqrt n\) would therefore force
\(D^2\le A/\sqrt{12}\). Under that extra constraint, this particular family has only extensive ordinary entropy at fixed mesh.

Accordingly, the proved obstruction is specific and limited: exact spin relations and a fixed maximal-spectrum matrix still leave a large ordinary remainder family when multiplicity gauges are not selected. The example does not disprove a fixed-curvature-cap cover, a small-penalty weighted cover, or a cover of canonical spin representatives.
