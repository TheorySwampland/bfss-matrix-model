# SU(4) four-frame asymptote

This note gives an exact counterexample to the global bound \(V\ge q_3q_4\), proves its sharp uniform asymptotic replacement when \(q_2/q_3\to\infty\), and strengthens the latter to an exact bound beyond a finite but nonexplicit ratio. The derivation is finite-dimensional and does not use a numerical scan. The plateau argument was developed jointly with the parent analytic task.


Subsequent result: [the normalized SO(6) weighted-frame proof](su4-weighted-frame-bound.md) establishes the exact plateau onset $R_0=2$ and closes the global SU(4) classical comparison. The nonexplicit plateau argument below remains an independent earlier proof.

## Convention

Let \(A_1,\ldots,A_4\) be traceless Hermitian \(4\times4\) matrices with

\[
\operatorname{tr}(A_iA_j)=q_i\delta_{ij},\qquad
q_1\ge q_2\ge q_3\ge q_4>0.
\]

Use the Hilbert–Schmidt norm and the potential normalization

\[
V(A)=\frac12\sum_{i<j}\|[A_i,A_j]\|_{\rm HS}^{2}.
\]

Thus \(q_i\) is the squared norm, not the norm. Cases with \(q_4=0\) satisfy every asserted nonnegative lower bound trivially.

## Counterexample

On \(\mathbb C^3\), take the spin-one generators

\[
J_x=\frac1{\sqrt2}
\begin{pmatrix}0&1&0\\1&0&1\\0&1&0\end{pmatrix},\qquad
J_y=\frac1{\sqrt2}
\begin{pmatrix}0&-i&0\\i&0&-i\\0&i&0\end{pmatrix},\qquad
J_z=\begin{pmatrix}1&0&0\\0&0&0\\0&0&-1\end{pmatrix}.
\]

They obey \(\operatorname{tr}(J_aJ_b)=2\delta_{ab}\) and \([J_a,J_b]=i\epsilon_{abc}J_c\). Embed them in the upper \(3\times3\) block and put

\[
B_a=\frac{J_a\oplus0}{\sqrt2}\quad(a=x,y,z),\qquad
B_4=\frac{\operatorname{diag}(1,1,1,-3)}{\sqrt{12}}.
\]

These four matrices are HS-orthonormal. The last matrix commutes with the first three, and each of the three nonzero pairwise commutators has squared norm \(1/2\). Consequently

\[
q_1=q_2=q_3=q_4=1,\qquad V=\frac34<q_3q_4=1.
\]

The proposed global coefficient one is therefore false. This example does not contradict the weaker candidate

\[
V\ge\frac{q_4}{q_1^{-1}+q_2^{-1}+q_3^{-1}},
\]

which remains unproved here.

## Uniform asymptotic bound

Let \(\mathcal F\) be the compact Stiefel manifold of ordered HS-orthonormal four-frames in the real vector space of traceless Hermitian \(4\times4\) matrices. For \(B\in\mathcal F\), write

\[
c_{ij}(B)=\|[B_i,B_j]\|_{\rm HS}^{2}.
\]

For \(R\ge1\), define the exact finite-dimensional minimum

\[
m(R)=\min_{B\in\mathcal F}\frac12\left[
R^2c_{12}+R(c_{13}+c_{14}+c_{23}+c_{24})+c_{34}
\right].
\]

Then

\[
\boxed{\quad
V(A)\ge m\!\left(\frac{q_2}{q_3}\right)q_3q_4,
\qquad 0<m(1)\le m(R)\le1,
\qquad \lim_{R\to\infty}m(R)=1.
\quad}
\]

In particular, for every \(\varepsilon>0\) there is a finite \(R_\varepsilon\), independent of \(q_4/q_3\) and \(q_1/q_2\), such that

\[
q_2/q_3\ge R_\varepsilon
\quad\Longrightarrow\quad
V(A)\ge(1-\varepsilon)q_3q_4.
\]

### Weighted reduction

Set \(B_i=A_i/\sqrt{q_i}\) and \(R=q_2/q_3\). Directly,

\[
\frac{V(A)}{q_3q_4}
=\frac12\sum_{i<j}\frac{q_iq_j}{q_3q_4}c_{ij}(B).
\]

The ordering of the \(q_i\) gives

\[
\frac{q_1q_2}{q_3q_4}\ge R^2,
\qquad
\frac{q_iq_j}{q_3q_4}\ge R
\quad\bigl((i,j)=(1,3),(1,4),(2,3),(2,4)\bigr),
\qquad
\frac{q_3q_4}{q_3q_4}=1.
\]

All commutator terms are nonnegative, proving the asserted reduction. It is optimal as a bound that depends only on \(R\): the choice \((q_1,q_2,q_3,q_4)=(R,R,1,1)\) makes every displayed coefficient inequality an equality.

### Monotonicity and upper bound

The objective defining \(m(R)\) increases pointwise with \(R\), so its minimum is nondecreasing. Its minimum at \(R=1\) is positive: otherwise compactness would supply four HS-orthonormal commuting traceless Hermitian matrices, whereas simultaneous diagonalization places every commuting family in a three-dimensional real diagonal subspace.

An explicit equality configuration for the upper bound uses an upper \(2\times2\) block:

\[
B_1=\frac{\operatorname{diag}(1,1,-2,0)}{\sqrt6},\qquad
B_2=\frac{\operatorname{diag}(1,1,1,-3)}{\sqrt{12}},
\]

\[
B_3=\frac1{\sqrt2}
\begin{pmatrix}0&1&0&0\\1&0&0&0\\0&0&0&0\\0&0&0&0\end{pmatrix},\qquad
B_4=\frac1{\sqrt2}
\begin{pmatrix}0&-i&0&0\\i&0&0&0\\0&0&0&0\\0&0&0&0\end{pmatrix}.
\]

These are HS-orthonormal, the first two commute with all four, and \(c_{34}=2\). Therefore \(m(R)\le1\) for every \(R\).

### Compactness argument

Choose any sequence \(R_n\to\infty\) and a minimizing frame \(B^{(n)}\) for each \(m(R_n)\). Since \(m(R_n)\le1\), nonnegativity gives

\[
c_{12}(B^{(n)})\le2R_n^{-2},\qquad
c_{13}+c_{14}+c_{23}+c_{24}\le2R_n^{-1}.
\]

After passing to a subsequence, compactness gives a limiting orthonormal frame \(B^*\). In this frame,

\[
[B_1^*,B_2^*]=0,
\qquad
[B_a^*,B_b^*]=0\quad(a=1,2;\ b=3,4).
\]

Simultaneously diagonalize \(B_1^*,B_2^*\), and group their common eigenspaces by the distinct ordered eigenvalue pairs. Let their multiplicities be \(n_1,\ldots,n_k\), with \(\sum_\alpha n_\alpha=4\). Their common Hermitian traceless centralizer is the block algebra

\[
\mathfrak z=\mathfrak s\bigl(\mathfrak u(n_1)\oplus\cdots\oplus\mathfrak u(n_k)\bigr),
\]

interpreted as a real space of Hermitian matrices. Its center has dimension \(k-1\). Both \(B_1^*\) and \(B_2^*\) lie in that center, and are linearly independent. Hence \(k\ge3\).

If \(k=4\), the centralizer has dimension three and cannot contain an orthonormal four-frame. Thus \(k=3\), with multiplicity pattern \((2,1,1)\). The centralizer is the orthogonal direct sum of its two-dimensional center and one traceless Hermitian \(2\times2\) block. The first two frame vectors span the center. Orthogonality therefore forces \(B_3^*,B_4^*\) into the traceless \(2\times2\) block.

For HS-orthonormal traceless Hermitian \(2\times2\) matrices, the Pauli identity gives

\[
\|[B_3^*,B_4^*]\|_{\rm HS}^{2}=2.
\]

Consequently

\[
\liminf_{n\to\infty}m(R_n)
\ge\frac12\lim_{n\to\infty}c_{34}(B^{(n)})=1.
\]

Together with \(m(R)\le1\), this proves the limit. No assumption that \(q_4/q_3\) stays bounded away from zero occurs anywhere in the argument.

## Finite plateau

There is a finite constant \(R_0\ge1\) such that

\[
\boxed{\quad m(R)=1\quad(R\ge R_0).\quad}
\]

Consequently the exact bound \(V(A)\ge q_3q_4\) holds whenever \(q_2/q_3\ge R_0\). The proof does not determine \(R_0\).

### Zero set and transverse derivative

On \(\mathcal F\), put

\[
E_0=c_{12}+c_{13}+c_{14}+c_{23}+c_{24},\qquad
F(B)=([B_1,B_2],[B_1,B_3],[B_1,B_4],[B_2,B_3],[B_2,B_4]),
\]

so \(E_0=\|F\|^2\), and let \(Z=F^{-1}(0)\). The preceding centralizer argument classifies every point of \(Z\): after unitary conjugation,

\[
\mathfrak h=\mathfrak z_2\oplus\mathfrak{su}(2)
\]

is the \((2,1,1)\) block algebra, \((B_1,B_2)\) is an orthonormal basis of its center \(\mathfrak z_2\), and \((B_3,B_4)\) is an orthonormal two-frame in its traceless Hermitian \(2\times2\) block. Here and below \(\mathfrak{su}(2)\) denotes its Hermitian realization. This is a compact smooth embedded family, obtained from unitary conjugation and the center-frame rotation. Its tangent space has dimension \(10+1+3=14\): ten off-block conjugation directions, one center-frame rotation, and three two-frame directions inside \(\mathfrak{su}(2)\).

At every \(B\in Z\),

\[
\ker dF_B=T_BZ.
\]

To see this, split the traceless Hermitian matrix space orthogonally as \(\mathfrak h\oplus\mathfrak m\), with \(\mathfrak m\) the off-block space, and let \(\delta B\) be a Stiefel tangent vector annihilated by \(dF_B\). On a fixed off-block space, the adjoint actions of \(B_1,B_2\) are the same invertible complex structure multiplied by real joint gaps \(\alpha,\beta\), with \((\alpha,\beta)\ne(0,0)\). The linearized equation for \([B_1,B_2]\) is

\[
\beta\,\delta B_1-\alpha\,\delta B_2=0
\]

on that space, up to the common invertible complex structure. These are precisely the variations induced by one common infinitesimal unitary conjugation. Subtract such a conjugation tangent, simultaneously on every off-block space. The remaining \(\delta B_1,\delta B_2\) then lie in \(\mathfrak h\).

The off-block parts of the linearized equations for \([B_i,B_j]\), \(i=1,2\), \(j=3,4\), now force \(\delta B_3,\delta B_4\) to lie in \(\mathfrak h\) as well. Their within-block parts say that \(\delta B_1,\delta B_2\) commute with both \(B_3\) and \(B_4\). Two independent traceless Hermitian \(2\times2\) matrices have only the zero common commutant within \(\mathfrak{su}(2)\); hence \(\delta B_1,\delta B_2\in\mathfrak z_2\).

Finally the linearized cross-orthogonality conditions give

\[
0=\langle\delta B_i,B_j\rangle+\langle B_i,\delta B_j\rangle
=\langle B_i,\delta B_j\rangle
\quad(i=1,2;\ j=3,4),
\]

so \(\delta B_3,\delta B_4\) have no center component. The remaining tangent conditions are exactly those for an orthonormal center basis and an orthonormal \(\mathfrak{su}(2)\) two-frame. This proves the kernel identity.

The Hessian of \(E_0=\|F\|^2\) at a zero is \(2(dF)^*dF\). The kernel identity makes it positive definite on the normal space to \(Z\). Compactness of \(Z\) and Taylor expansion in a tubular neighborhood therefore give

\[
E_0(B)\ge a\,\operatorname{dist}(B,Z)^2
\]

in that neighborhood, for some uniform \(a>0\), using the induced Euclidean metric on \(\mathcal F\).

### Deficit estimate

Every pair of unit HS-norm Hermitian matrices obeys \(\|[B_3,B_4]\|_{\rm HS}^2\le2\). Indeed, diagonalize \(B_3\); each squared eigenvalue difference is at most \(2\|B_3\|_{\rm HS}^2=2\), and the squared norm of its commutator with \(B_4\) is the sum of these squared gaps times the corresponding squared entries of \(B_4\).

Thus

\[
D(B)=2-c_{34}(B)\ge0.
\]

The classification of \(Z\) gives \(D=0\) there. Since \(D\) is smooth and nonnegative on the Stiefel manifold, its first derivative also vanishes at every point of \(Z\). Taylor expansion and compactness consequently give \(D(B)\le b\operatorname{dist}(B,Z)^2\) in a tubular neighborhood. Combining the two estimates gives \(D\le(b/a)E_0\) there. Away from that neighborhood, \(E_0\) has a positive minimum and \(D\) is bounded. Therefore a finite global constant \(C\) exists such that

\[
\boxed{\quad 2-c_{34}\le C E_0\quad\text{on }\mathcal F.\quad}
\]

For \(R\ge1\), the objective in \(m(R)\) is at least \((RE_0+c_{34})/2\). If also \(R\ge C\), this is at least one. The explicit upper-bound frame proves \(m(R)=1\). One may take \(R_0=\max(1,C)\).

### Possible explicit strengthening

The much more precise inequality

\[
2-c_{34}\stackrel{?}{\le}2E_0
\]

is **unproved** here. If true, it would imply

\[
m(R)\ge\min(R/2,1)
\]

by minimizing \((RE_0+c_{34})/2\) subject to \(E_0\ge(2-c_{34})/2\) and \(0\le c_{34}\le2\). This in turn would imply the original harmonic-mean candidate, because

\[
\frac{1}{q_1^{-1}+q_2^{-1}+q_3^{-1}}
\le\frac{q_2q_3}{q_2+q_3}
\le\min(q_2/2,q_3).
\]

The constant two, if valid, would be optimal. To see this, retain the explicit center frame \(B_1,B_2\) above and write

\[
X_{ab}=\frac{E_{ab}+E_{ba}}{\sqrt2},\qquad
Y_{ab}=\frac{-i(E_{ab}-E_{ba})}{\sqrt2},
\]

\[
B_3=\cos\theta\,X_{12}+\sin\theta\,X_{13},\qquad
B_4=\cos\theta\,Y_{12}-\sin\theta\,Y_{13}.
\]

This remains an orthonormal four-frame. The sum of the two center squared gaps on the \((1,3)\) entry is \(3/2\), while both center gaps on the \((1,2)\) entry vanish. Therefore

\[
E_0=3\sin^2\theta.
\]

The \((2,3)\) entries cancel in \([B_3,B_4]\), leaving

\[
[B_3,B_4]
=i\operatorname{diag}(\cos^2\theta-\sin^2\theta,-\cos^2\theta,\sin^2\theta,0).
\]

Consequently

\[
c_{34}=2-6\sin^2\theta\cos^2\theta,
\qquad
\frac{2-c_{34}}{E_0}=2\cos^2\theta\longrightarrow2
\quad(\theta\to0,\ \theta\ne0).
\]

Thus every universal \(C\) in the deficit estimate must satisfy \(C\ge2\). This family obeys the conjecture, with

\[
2E_0+c_{34}=2+6\sin^4\theta.
\]

It also fixes a necessary lower bound on the plateau threshold. Writing \(t=\sin^2\theta\), the objective defining \(m(R)\), evaluated on this family, is

\[
1+\frac32(R-2)t+3t^2.
\]

For \(1\le R<2\), its minimum occurs at \(t=(2-R)/4\), giving

\[
m(R)\le1-\frac3{16}(2-R)^2<1.
\]

Thus any plateau onset \(R_0\) must be at least two. If the conjectured universal constant \(C=2\) is proved, the exact onset will be \(R_0=2\).

### Principal spin-three-halves family

A separate exact check rules out counterexamples from any four-plane spanned by a normalized principal spin-three-halves \(\mathfrak{su}(2)\) triple and one additional matrix. Let \(J_a\) denote the spin-three-halves generators, so \(\operatorname{tr}(J_aJ_b)=5\delta_{ab}\), and put \(T_a=J_a/\sqrt5\). Let \(Q\) be a unit traceless Hermitian matrix orthogonal to all three \(T_a\).

Under the adjoint action of this principal \(\mathfrak{su}(2)\), the traceless Hermitian matrix space decomposes into tensor ranks one, two, and three. Write \(Q=Q_2+Q_3\) with \(\|Q_2\|^2=p\), \(\|Q_3\|^2=1-p\). For the frame \((T_x,T_y,T_z,Q)\), its total unordered commutator sum is

\[
E=\sum_{i<j}c_{ij}
=\frac35+\frac{6p+12(1-p)}5
=3-\frac65p.
\]

Here the first term is the three internal \(\mathfrak{su}(2)\) commutators, and the second follows from the spin-\(\ell\) Casimir \(\ell(\ell+1)\) on tensor rank \(\ell\).

This \(E\) is unchanged by rotating the orthonormal frame within its four-plane. For any distinguished orthonormal pair in that plane, an orthogonal rotation of the pair puts it in the form

\[
A=aQ+\sqrt{1-a^2}\,T_u,\qquad B=T_v,
\qquad u\perp v,\quad |u|=|v|=1.
\]

The \([T_u,T_v]\) term has tensor rank one, while \([Q,T_v]\) has only ranks two and three; these terms are HS-orthogonal. The generator along any unit axis has squared adjoint norm at most \(\ell^2\) on rank \(\ell\). Hence

\[
\|[A,B]\|^2
=\frac{1-a^2}{5}+a^2\|[Q,T_v]\|^2
\le\frac{4p+9(1-p)}5
=\frac95-p.
\]

Since \(2E_0+c_{34}=2E-c_{34}\), this proves, for every choice of distinguished pair and every fourth matrix \(Q\) in the family,

\[
2E_0+c_{34}
\ge 2\left(3-\frac65p\right)-\left(\frac95-p\right)
=\frac{21}5-\frac75p
\ge\frac{14}5>2.
\]

This is a family-specific result, not a classification of possible minimizing four-planes.

## Scope

The result supplies the exact coefficient one beyond a finite but nonexplicit \(q_2/q_3\) threshold. It does not supply a numerical value of that threshold, an explicit formula for \(m(R)\), or a proof of the harmonic-mean candidate. It does not by itself prove a BFSS spectral binding inequality. An application requiring an explicit threshold needs additional input.
