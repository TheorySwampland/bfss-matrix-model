# Operator-norm block geometry

Small tuple operator norm gives a valid dimension-independent local shape bound. It does not give the global nearest-point conclusion of the existing Hilbert–Schmidt tube theorem. A family with uniformly bounded matrix operator norms, a fixed base gap, and two slow inertia eigenvalues exhibits this failure: its displayed normal displacement tends to zero in operator norm, but a different-rank three-block competitor is much closer in Hilbert–Schmidt distance.

This result does not disprove injectivity of the entire operator-norm normal map. The competing base is used only to defeat global nearestness; no small operator-norm bound is asserted for its own normal displacement.

The complete [entry](../ENTRY.md) and [three-block rounding and general tube proof](three-block-inertia-rounding26.md) were reread. The root requested a bounded test of wider actual geometry. The author and the same existing focused reviewer developed and independently checked the counterexample and the local shape estimate. The external quantum-expander input below was verified directly in its primary source. The same reviewer then read the complete source and passed all 11 numbered displays, every untagged formula, the external input, and every proof and scope paragraph. The opening was clarified to distinguish the uniform operator-norm cap from a physical Hilbert–Schmidt radius bound. This is a full-source audit of shared development.

## Local shape

Let \(B\) have commutant \(\mathbb C^k\), and suppose its collective inertia on the commutant complement is at least \(G>0\). Write a true normal vector \(Y\) and its tuple operator norm as

\[
Y\text{ is cross-block},\qquad L_B^*Y=0,\qquad
y=\left(\sum_{I=1}^9\|Y_I\|_{\rm op}^2\right)^{1/2}.
\tag{1}
\]

The branch tangent decomposes orthogonally into a block-diagonal tuple \(H\) and an orbit tangent \(v=L_BK\), with \(K\) chosen cross-block. Then \(\|K\|_{\rm HS}\le\|v\|/\sqrt G\). The second fundamental form from the [anchored block proof](anchored-block-charge-heat26.md) gives \(\mathrm{II}(H,H)=0\), \(\mathrm{II}(H,v)=Q_Bi[K,H]\), and \(\mathrm{II}(v,v)=Q_Bi[K,v]\). Since \(\|[Y,K]\|\le2y\|K\|_{\rm HS}\), its normal pairing obeys

\[
\begin{aligned}
|\langle Y,\mathrm{II}(H+v,H+v)\rangle|
&\le\frac{y}{\sqrt G}
\left(4\|H\|\|v\|+2\|v\|^2\right)\\
&\le(1+\sqrt5)\frac{y}{\sqrt G}
\left(\|H\|^2+\|v\|^2\right).
\end{aligned}
\tag{2}
\]

The last coefficient is the top eigenvalue of the real matrix with rows \((0,2)\) and \((2,2)\). Thus, uniformly in \(k,N\),

\[
\boxed{\|S_Y\|\le(1+\sqrt5)y/\sqrt G.}
\tag{3}
\]

Consequently the normal map is locally a diffeomorphism wherever \(y<\sqrt G/(1+\sqrt5)\). This is a differential assertion. It provides no global nearest-point or injectivity statement.

## Expander input

For all sufficiently large \(n\), choose four unitaries \(U_1,\ldots,U_4\) on \(\mathbb C^n\) such that the self-adjoint channel

\[
\Phi(M)=\frac18\sum_{j=1}^4
(U_jMU_j^*+U_j^*MU_j)
\quad\text{satisfies}\quad
\|\Phi|_{\mathcal M_n^0}\|_{2\to2}\le\frac34.
\tag{4}
\]

Existence follows from Hastings' Hermitian random-unitary theorem: for \(D=8\), the largest nontrivial eigenvalue in absolute value tends in probability to \(2\sqrt7/8<3/4\). The definition and theorem are on pages 1–2 of the primary paper [Random Unitaries Give Quantum Expanders](https://arxiv.org/pdf/0706.0556). Positive probability for every sufficiently large \(n\) suffices here; no numerical sample or unproved deterministic family is used.

Take the eight Hermitian real and imaginary parts of these unitaries, \(A_{2j-1}=(U_j+U_j^*)/2\) and \(A_{2j}=(U_j-U_j^*)/(2i)\), and remove their scalar centers, \(C_r=A_r-\operatorname{Tr}(A_r)I_n/n\). Direct expansion gives

\[
\sum_{r=1}^8 A_r^2=4I_n,\qquad
\|A_r\|_{\rm op}\le1,\quad \|C_r\|_{\rm op}\le2,\qquad
\mathcal I_C=\sum_{r=1}^8\operatorname{ad}_{C_r}^2
=8(I-\Phi)\ge2I\quad\text{on }\mathcal M_n^0.
\tag{5}
\]

In particular the child commutant is precisely the scalars. Subtracting the centers changes neither the commutators nor any vector-state variance.

## Actual three-block family

Set \(N=3n\), and work on \(\mathbb C^3\otimes\mathbb C^n\). Let \(D=\operatorname{diag}(-1,0,1)\) and \(S=E_{12}+E_{21}\). Define the nine-component traceless Hermitian tuples

\[
\begin{aligned}
B_r&=I_3\otimes C_r\quad(1\le r\le8),
& B_9&=D\otimes I_n,\\
Y_1&=yS\otimes I_n,
&Y_r&=0\quad(2\le r\le9),\qquad X=B+Y.
\end{aligned}
\tag{6}
\]

The child gap in (5) and the three distinct center values imply

\[
\operatorname{Comm}(B)=\mathbb C^3,\qquad
\lambda_3(\mathcal I_B)=1,\qquad
L_B^*Y=0,\qquad
\|Y\|_{\rm op,tuple}=y,\qquad
\|Y\|_{\rm HS,tuple}^2=2ny^2.
\tag{7}
\]

Indeed \(Y\) is cross-block and \([B_1,Y_1]=0\), so its orbit normality is exact. The base operator norms are at most two, and those of \(X\) are at most \(2+y\).

The inertia spectrum of \(X\) can also be checked explicitly at its low end. The orthogonal color decomposition \(\mathcal M_3\otimes\mathbb CI_n\oplus\mathcal M_3\otimes\mathcal M_n^0\) is invariant. On the second summand the base inertia is at least two. Since \(\|L_Y\|\le2y\), its inertia after perturbation is at least \((\sqrt2-2y)^2>1\) when \(0<y\le1/10\).

On the first summand the inertia is exactly \(\operatorname{ad}_D^2+y^2\operatorname{ad}_S^2\). After removing the total scalar, its eight eigenvalues, with real Hermitian multiplicities, are

\[
0,\quad 4y^2,\quad 1,\quad 1+4y^2,\quad
1+y^2\ \text{(twice)},\quad
4+y^2\ \text{(twice)}.
\tag{8}
\]

The zero direction is \(\operatorname{diag}(1,1,-2)\). The first two-by-two Pauli directions give \(4y^2,1,1+4y^2\); the remaining two oriented pairs give the last four values. Therefore, exactly,

\[
\lambda_1(X)=0,\qquad
\lambda_2(X)=4y^2,\qquad
\lambda_3(X)=1
\quad(0<y\le1/10).
\tag{9}
\]

Thus the example controls the actual third-inertia gap, not only the gap at a frozen base.

## Competing rank

Choose any unit vector \(v\in\mathbb C^n\), let \(R\) be the rank-one projector onto \(e_1\otimes v\), and let \(Q=E_{33}\otimes I_n\). The three projectors \(R,I-R-Q,Q\) have ranks \(1,2n-1,n\). Their block projection of \(X\),

\[
\widetilde B=RXR+(I-R-Q)X(I-R-Q)+QXQ,
\]

belongs to the complete three-block locus \(\mathcal R_3\). Since \(Q\) commutes with every \(X_I\), only the rank-one cut contributes to its distance.

For a rank-one projector onto a unit vector \(w\), the identity \(\|[R,T]\|_{\rm HS}^2=2(\langle w,T^2w\rangle-\langle w,Tw\rangle^2)\) holds for every Hermitian \(T\). Apply it with \(w=e_1\otimes v\). The ninth coordinate has zero variance. In the first coordinate the added \(yS\) contributes exactly \(y^2\) to the variance; its mixed term vanishes. Equation (5) therefore gives

\[
\begin{aligned}
\|X-\widetilde B\|^2
&=2\sum_{r=1}^8
\left(\langle v,A_r^2v\rangle-\langle v,A_rv\rangle^2\right)+2y^2\\
&\le8+2y^2.
\end{aligned}
\tag{10}
\]

If \((n-1)y^2>4\), this is strictly smaller than \(\|X-B\|^2=2ny^2\). Thus the displayed regular normal base \(B\) is not a nearest point to \(X\) in \(\mathcal R_3\).

In particular, choose \(y=n^{-1/4}\) and let \(n\) tend to infinity through the sufficiently large ranks for which (4) exists. Then

\[
\boxed{
y\longrightarrow0,\quad
\lambda_3(B)=\lambda_3(X)=1,\quad
\lambda_2(X)=4n^{-1/2}\longrightarrow0,\quad
N\lambda_2(X)=12\sqrt n\longrightarrow\infty,\quad
B\notin\operatorname*{argmin}_{C\in\mathcal R_3}\|X-C\|.
}
\tag{11}
\]

For example, the fixed choice \(g=1/2\) places these tuples in \(\lambda_3(X)>g\) with \(g/(2^{20}N)<\lambda_2(X)\ll g\) eventually. Every tuple remains in a fixed operator-norm cap. Equation (3) also gives \(\|S_Y\|\to0\), so the normal map is locally nonsingular at these representations despite the failure of global nearestness.

## Scope

There is no positive dimension-independent constant \(c\) such that every regular three-block base with \(\lambda_3(B)\ge G\) and every true normal displacement of tuple operator norm below \(c\sqrt G\) retain the global nearest-\(\mathcal R_3\) conclusion of the Hilbert–Schmidt theorem. The counterexample already has \(G=1\), bounded base radius in operator norm, and the actual intermediate spectral regime.

The competitor changes the unordered rank triple. This argument neither disproves nearestness within the original balanced rank component nor constructs two different normal representations with small operator-norm displacements. Accordingly, global injectivity of the operator-norm normal map is unresolved here. No stronger spectral-rounding theorem or heat comparison is claimed.
