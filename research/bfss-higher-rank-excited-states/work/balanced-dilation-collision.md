# Balanced dilation at a collision

Date: 2026-10-12. Status: a geometric obstruction to one global distortion prescription, not a BFSS absence theorem. The derivation is new and has not been independently reviewed.

Batch 034 continuation: [frozen child distortion](frozen-child-distortion.md) rules out one simple repair for clearing the unrestricted positive continuum. Leaving an entire child undeformed throughout an exhausting binary cone retains its real spectrum in the Fredholm essential spectrum of any closed distorted realization with the specified local expression. A recursive deformation outside a fixed bounded child core is not excluded.

Batch 035 continuation: [softened balanced dilation](softened-balanced-dilation.md) constructs a globally complete smooth real field whose normal rate tends to one at a collision and to $-1/2$ at large pair distance. It avoids the fixed-weight hypothesis below, but its unbounded Jacobian leaves the actual global complex operator unconstructed.

## Result

The locally balanced singleton deformation scales commuting center coordinates by $e^{i\theta}$ and transverse root coordinates by $e^{-i\theta/2}$. This preserves the fast Gaussian and its supersymmetric cancellation, as shown in [complex-dilation-obstruction.md](complex-dilation-obstruction.md). For every $N\ge3$, however, its fixed weights cannot extend to a $C^1$ ambient distortion through every exterior cluster collision.

The obstruction occurs arbitrarily far from the origin. It is absent at this particular geometric level for SU(2), whose only collision of its two singleton centers is the origin. A prospective higher-rank deformation must therefore change its prescription near a collision, usually by treating the nearby particles as an internal cluster. This note does not exclude such a hierarchical construction.

## Precise statement

Let $\mathcal X=\mathfrak{su}(N)_{\mathrm{Herm}}^9$ be the real space of traceless Hermitian nine-tuples with its trace inner product. Let $\mathcal C$ be the set of commuting tuples, and $\mathcal C_{\mathrm{reg}}$ the stratum whose joint centralizer is a maximal torus. For any fixed exterior radius $R_0$ and $N\ge3$, there is no $C^1$ vector field $Z$ on all of $\{|X|>R_0\}$ with both properties

\[
Z(c)=\alpha c
\qquad(c\in\mathcal C_{\mathrm{reg}},\ |c|>R_0),
\tag{1}
\]

and

\[
\Pi_{N_c\mathcal C}\,DZ(c)q=\beta q
\qquad(q\in N_c\mathcal C),
\tag{2}
\]

for two distinct constants $\alpha\ne\beta$. Here $N_c\mathcal C$ is the Euclidean normal space to the smooth commuting stratum, and (2) specifies only the normal component; arbitrary tangential connection terms are allowed. The balanced prescription has $\alpha=1$, $\beta=-1/2$.

The same contradiction applies if the field is defined on a neighborhood of one particular nonzero two-particle collision. Neither gauge equivariance nor analyticity is needed for the obstruction.

## Proof

Choose a diagonal traceless matrix

\[
M=\operatorname{diag}(a,a,b_3,\ldots,b_N),
\]

with the $b_j$ mutually distinct and different from $a$. Multiply all its entries by a sufficiently large constant that the tuple $c_0$ with $(c_0)_9=M$ and all other components zero lies well outside the prescribed ball. Such a choice exists for $N\ge3$; at $N=3$ one can use $M=\operatorname{diag}(a,a,-2a)$ with $a\ne0$.

For small nonzero $\varepsilon$, let $c_\varepsilon$ replace the first two entries of $M$ by $a+\varepsilon,a-\varepsilon$. It belongs to $\mathcal C_{\mathrm{reg}}$. At a tuple with only a simple-spectrum ninth matrix, the tangent space to the commuting stratum has arbitrary ninth component, while all its other components are diagonal in that eigenbasis. This follows either by simultaneous diagonalization or by differentiating $[X_9,X_i]=0$ for $i\ne9$.

Let $q$ have only first spatial component, equal to the real off-diagonal Hermitian color matrix $(E_{12}+E_{21})/\sqrt2$. It is therefore a unit normal vector at every $c_\varepsilon$. Condition (2) gives

\[
\langle q,DZ(c_\varepsilon)q\rangle=\beta.
\tag{3}
\]

At the collision, the same direction has a different role: the whole curve $c_0+tq$ consists of commuting tuples. The ninth matrix is scalar on its first two-dimensional block and commutes with the first matrix $tq_1$. When $t\ne0$, diagonalizing that block yields two distinct joint eigenvalue vectors, so $c_0+tq\in\mathcal C_{\mathrm{reg}}$. All points of a sufficiently short segment remain in the exterior.

Equation (1), followed by continuity at $t=0$ and differentiation along this curve, now implies

\[
DZ(c_0)q=\alpha q.
\tag{4}
\]

But $DZ(c_\varepsilon)\to DZ(c_0)$ by $C^1$ regularity. Taking the limit in (3) and using (4) forces $\alpha=\beta$, a contradiction.

## Consequence for complex scaling

For a deformation $\Phi_\theta(X)=X+i\theta Z(X)+O(\theta^2)$, global uniform expansion of every commuting center configuration gives (1) with $\alpha=1$. Fast normal contraction by $e^{-i\theta/2}$ gives (2) with $\beta=-1/2$. The proof therefore rules out precisely this global fixed-weight prescription.

In particular, retaining the same center expansion while replacing the normal rate by a gap-dependent scalar $\beta(c)$ requires $\beta(c_\varepsilon)\to1$ in the collision just constructed. The fixed fast weight $-1/2$ must disappear. Alternatively, a cluster-adapted vector field can cease to expand the small internal separation and use a different internal deformation. This changes the hypothesis (1) and is not excluded.

The practical missing step is a compatible hierarchy of center and fast-coordinate distortions on the cluster decomposition. The balanced leading form is locally sectorial, but a global argument must also control the exact mixed gauge-slice derivative term and the transition where a former fast root becomes an internal degree of freedom. The obstruction here identifies a necessary structural change before an analytic-family or resonance argument can begin; it makes no assertion that such a revised construction excludes embedded eigenvalues.
