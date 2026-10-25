# Binary ground derivative envelope

Date: 2026-10-25. Batch: 102. The [entry](../ENTRY.md) was reread fully. This note derives the ordinary derivative weights needed to apply the actual binary fast-graph sources to ground vectors. It uses the completed ground moment and force-power theorems, without extending a Schwartz remainder by density or recomputing a physical coefficient.

Let $G$ be the finite SU(2) ground projection, including any finite neutral center spectator, and write
$$
H_2=-\frac12\Delta+U+V_F,\qquad
\rho=\langle B\rangle,\qquad F=\nabla U,\qquad f=\langle F\rangle.
\tag{1}
$$
The accepted [singlet ground decay](su2-singlet-ground-decay.md) and [force domain](binary-ground-force-domain.md) give $\rho^aG\in L^2$ for $a<9/2$ and
$$
\rho^s f^qG\in L^2,\qquad 2s+3q<9,
\tag{2}
$$
initially for $q\ge1$, $s\ge0$. By interpolation between $q=0$ and $q=1$, (2) holds also for $0\le q<1$. Every norm below is uniform from the finite ground space to the full child Hilbert space. There is no projection on the output.

## Weighted derivative

The new weighted IMS consequence is
$$
\boxed{
\rho^s f^q\nabla G,\quad
\rho^s\sqrt U\,f^qG\in L^2,
\qquad q\ge0,\quad s\ge0,\quad 2s+3q+1<9.
}
\tag{3}
$$
For $q=0$ this is the accepted ordinary first-derivative range; for $q=1$ it includes the accepted vector-force estimate. Intermediate and larger powers are needed for the higher derivatives below.

To prove (3), test the actual ground equation with $a^2\psi$, where $a$ is a smooth compact cutoff of $\rho^s f^q$. The ordinary physical identity is
$$
\frac12\|\nabla(a\psi)\|^2+\|\sqrt U\,a\psi\|^2
=-\langle a\psi,V_Fa\psi\rangle
+\frac12\||\nabla a|\psi\|^2.
\tag{4}
$$
The finite Clifford norm gives $\|V_F\|\le C\rho$, while $|\nabla F|\le C\rho^2$. For $q\ge1$, the right side is bounded uniformly in the cutoff by
$$
C_{s,q}\left(
\|\rho^{s+1/2}f^q\psi\|^2
+\|\rho^{s-1}f^q\psi\|^2
+\|\rho^{s+2}f^{q-1}\psi\|^2
\right).
\tag{5}
$$
Both the first and third terms satisfy (2) under the condition in (3); the latter uses the interpolation extension when $q<2$. Cutoff derivatives have the same or smaller bound. Letting the cutoff escape and subtracting $\nabla(\rho^sf^q)\psi$ proves (3) for $q\ge1$. The range $0<q<1$ follows by Hölder interpolation between the resulting $q=1$ estimate and the ordinary $q=0$ estimate, with the spatial weights chosen on the two sides of the same strict affine condition. This avoids using an unnecessarily large estimate on $f^{q-1}$ for small $q$.

The force inequality $U\le Cf^{4/3}$ therefore gives
$$
\boxed{\rho^s U\nabla G\in L^2\quad(s<2).}
\tag{6}
$$

## Higher ordinary derivative

For a multi-index $\gamma$, use $\partial^\gamma$ for an ordinary Cartesian derivative, not a charge derivative. The new finite derivative table is
$$
\boxed{
\begin{array}{c|ccccc}
|\gamma|&0&1&2&3&4\\ \hline
\rho^s\partial^\gamma G\in L^2
&s<9/2&s<4&s<5/2&s<2&s<1/2.
\end{array}}
\tag{7}
$$
The first two columns are accepted inputs. Here are the actual equations giving the remaining columns.

The ground equation yields $\Delta G=2(U+V_F)G$. Its right side has weight $s<5/2$, by (2) with $q=4/3$ and the linear Clifford bound. Applying the ordinary elliptic estimate to $\rho^s\psi$, first with bounded weights, gives every second derivative. The commutators with the weight use only the already controlled lower derivatives.

Differentiate the same equation once:
$$
\Delta\partial_A G
=2(U+V_F)\partial_A G+2(F_A+\partial_AV_F)G.
\tag{8}
$$
The first term has weight $s<2$ by (6), and the force term allows an even larger weight. Weighted elliptic regularity therefore supplies every third derivative in (7).

For the fourth derivative it suffices to retain the full iterated scalar Laplacian:
$$
\Delta^2G
=4(U+V_F)^2G
+4(F+\nabla V_F)\cdot\nabla G
+2(\Delta U)G.
\tag{9}
$$
This identity is ordered as written; $U$ is scalar, and the square retains all neutral components. The first term has weight $s<1/2$: $U^2\le Cf^{8/3}$ uses (2), while $UV_F$ and $V_F^2$ require weaker weights. The second term follows from (3) at $q=1$, and $\Delta U=32|B|^2$. The weighted fourth-order elliptic estimate then supplies all fourth derivatives in (7). No scalar equation is used to delete the uncontracted derivative components from the physical source.

There is also a useful tame continuation for any prescribed finite derivative order:
$$
\boxed{
\rho^{s-2(j-4)}\partial^\gamma G\in L^2,
\qquad |\gamma|=j\ge4,\qquad 0\le s<\frac12.
}
\tag{10}
$$
For even $j$, apply $\partial^\gamma$ to the ground equation and use weighted elliptic regularity inductively. The leading product is $U\partial^\gamma G$, with $|U|\le C\rho^4$; the weight in (10) loses exactly four units when two derivatives are added. Every differentiated potential term is better, since $|\partial^\beta U|\le C_\beta\rho^{4-|\beta|}$ for $|\beta|\le4$, and $V_F$ is linear. The starting cases with fewer than four derivatives use the stronger columns of (7). Odd orders follow by weighted interpolation between the adjacent even estimates. All steps use local smoothness, truncated weights and finite lower-order estimates, so no unproved global smooth-vector domain is assumed.

## Growing cutoff

Let $\chi_K(B)=\chi(\rho/K)$, with a fixed smooth invariant $\chi$ equal to one below one and zero above two. For any fixed derivative order $j$ and polynomial weight $d\ge0$, (7)--(10) imply
$$
\|\rho^d\partial^\gamma(\chi_KG)\|
\le C_{\epsilon,d,j}
\begin{cases}
1+K^{(d-\sigma_j+\epsilon)_+},&0\le j\le4,\\
1+K^{(d+2(j-4)-1/2+\epsilon)_+},&j>4,
\end{cases}
\quad
(\sigma_0,\ldots,\sigma_4)=\left(\frac92,4,\frac52,2,\frac12\right).
\tag{11}
$$
The notation $(x)_+=\max(x,0)$ is used. The Leibniz terms contain derivatives of $\chi_K$ supported on the proper annulus and are bounded by the corresponding lower columns. Negative powers of $K$ only improve the displayed upper envelope.

The vacuum scalar tail needs a different multiplier than a generic eighth-degree polynomial. In particular (2) gives
$$
\boxed{
\|\rho^4U\chi_KG\|
\le C_\epsilon(1+K^{3/2+\epsilon}),\qquad
\|\rho^4\partial_A\partial_B(\chi_KG)\|
\le C_\epsilon(1+K^{3/2+\epsilon}).
}
\tag{12}
$$
The first bound uses $\rho^{5/2-\epsilon}UG\in L^2$, and the second uses the second-derivative column of (7). Also $\rho^4G$, $\rho^3\nabla G$, $\rho^2\nabla G$ and every fourth derivative of $G$ have finite full-output norms. These are the weights that enter the next binary source classes; replacing them by an unspecified Schwartz seminorm would miss the quantitative content.

Equation (11) controls the derivative growth of a truncated state. It does not estimate its Hamiltonian cutoff source sharply. That source uses the additional proper radial derivative and is supplied separately by the actual radial cutoff argument. Nor does (12) prove that the fast scalar tail has the stated force factor; that is a property of the physical quadratic fast source and must be established before applying this bound.

All conclusions here concern actual ground-supported ordinary derivatives and polynomial or force multipliers. They supply no child spectral inverse, no Schwartz regularity of a ground vector, and no propagation theorem.
