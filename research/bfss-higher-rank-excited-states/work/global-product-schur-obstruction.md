# Global product Schur obstruction

Date: 2026-10-16. Batch: 045, forward operator step. Status: an explicit obstruction to transferring the direct-product retained and mixed-block estimates to the entire cone of the newly constructed global map. The deduction awaits independent review. The unit [entry](../ENTRY.md) was read in full. The [global deformation theorem](fixed-rank-balanced-deformation-induction.md) is unaffected.

## Scope of the obstruction

The global map has an ordinary-dilation weight on the coercive complement. Its exact product restriction and quantitative normal comparison hold on the separated **low-potential** test collars. They do not assert product restriction on every point satisfying only a relative child-size bound and an external fast-width bound.

This distinction is substantive when two nonabelian children survive. One child can activate the parent's coercive weight, while another child has a nontrivial balanced differential. Arbitrarily large momentum in the second child prevents a decaying principal-form comparison with its complete independently distorted child Hamiltonian.

The example below proves failure of the whole-cone retained-block estimate

$$
\|J^*H_N(s)J-K_{\mathcal P}(s)\|_{
\mathcal V_K\to\mathcal V_K^*}=o(1),
\qquad
K_{\mathcal P}(s)=\sum_aH_{n_a}(s)+e^{-2s}T_C.
\tag{1}
$$

Here $J$ is the fixed real external-vacuum embedding and the norm is the complete child-plus-center form norm on the entire relative cone. Failure of (1) invalidates the proposed simultaneous small $PP$, $PQ$, and $QP$ block comparison. A retained-block counterexample alone is not a proof that every possible exact Schur cancellation is impossible. No such additional claim is needed: the affirmative reduction is localized to the low-potential collar, and the coercive region has its own inverse.

## Explicit rank-five configuration

Use the actual new rank-five map of [simultaneous cluster support](simultaneous-cluster-support.md#actual-ambient-blend), and the partition $\mathcal P=3+2$. Fix a scalar two-center shape $C_0$ with $|C_0|=1$ and positive external separation. Let $A\in\mathfrak{su}(3)^9$ be a fixed noncommuting tuple a positive normalized distance from the commuting set. Choose its size so that the coercive cutoff below is on its constant-one plateau. Set

$$
C_R=RC_0,
\qquad
B_{1,R}=R^{1/2}A,
\qquad
B_{2,R}=B_0,
\qquad
Y_{
m ext}=0.
\tag{2}
$$

The SU(2) tuple $B_0=C_2+Y_2$ lies in the fixed map's inner balanced chart, with $|C_2|>2R_2^0$ and $0<|Y_2|<K_2$. Choose a smooth gauge-regular quotient patch there. The gauge-invariant fast-radius direction $d|Y_2|$ is a nonzero physical cotangent direction. This avoids using an unphysical gauge momentum.

The tuple (2) lies in every sufficiently narrow fixed relative $3+2$ cone once $R$ is large:

$$
\frac{|B_{1,R}|+|B_{2,R}|}{R}\longrightarrow0,
\qquad
V_5(C_R+B_{1,R}+B_0)
=R^2V_3(A)+V_2(B_0).
\tag{3}
$$

The normalized tuple tends to the interior of the scalar $3+2$ stratum. Consequently only the $3+2$ construction pieces can be active there for large $R$; all those pieces use the same intrinsic block flag and the same direct product map. Finer target supports stay outside the chosen inner scalar-stratum neighborhood.

The fixed SU(3) child map is ordinary dilation in a neighborhood of $B_{1,R}$ for large $R$. Indeed its normalized direction stays away from the commuting set, so every child fixed-fast-width channel cutoff is zero. The SU(2) child map remains exactly

$$
\Phi_s^{(2)}(B)=\lambda C_2(B)+\mu Y_2(B),
\qquad
\lambda=e^s,\quad\mu=e^{-s/2},
\tag{4}
$$

on the chosen fixed neighborhood of $B_0$.

## Coercive weight and slow differential

Let $\eta_j$ be the finitely many target shape weights present near the scalar $3+2$ shape. At $Y_{
m ext}=0$ all their external fast cutoffs are one. The ordinary-dilation numerator is one because $V_5/|X|^2$ is on the constant plateau of $h$. Thus the total product weight is

$$
w_R(X)=\frac{\sum_j\eta_j(X/|X|)^2}
{1+\sum_j\eta_j(X/|X|)^2},
\qquad
w_R\longrightarrow w_0\in(0,1).
\tag{5}
$$

The shape cover gives a positive finite numerator at the limiting scalar shape. Derivatives in the bounded $B_2$ variables are $O(R^{-1})$. The exact base value of the actual global map in this region is therefore

$$
\Phi_s^{(5)}(X)
=\lambda X+w_R(X)\delta_{2,s}(B_2),
\qquad
\delta_{2,s}(B_2)=(\mu-\lambda)Y_2(B_2).
\tag{6}
$$

The $3+2$ direct product would use the coefficient one in front of $\delta_{2,s}$. This is exactly the contribution excluded by the low-potential hypothesis in the strong restriction invariant.

Along the physical radial fast direction of the second child, differentiating (6) gives the limiting dilation factor

$$
a_s=\lambda+w_0(\mu-\lambda).
\tag{7}
$$

The derivative of $w_R$ contributes $O(R^{-1})$, and the child coordinate geometry is fixed. In radial fast coordinates the product model has principal kinetic coefficient $\mu^{-2}=e^s$; the actual global pullback has limiting coefficient $a_s^{-2}$. Their difference obeys

$$
a_s^{-2}-\mu^{-2}
=-3(1-w_0)s+O(s^2).
\tag{8}
$$

It is nonzero for every sufficiently small nonzero $s=i\theta$. The same conclusion holds for small nonzero real $s$.

## Vacuum compression and high child momentum

The fixed real external vacuum has Gaussian width $R^{-1/2}$ and uniformly bounded scaled moments. The principal coefficient in (8) is already present at the external zero section. On its concentrating vacuum support the coefficient converges to the same limit; the finite number of scaled derivatives needed to compress it are bounded. The dependence of $P$ on the child variables contributes only lower-order terms through $\partial_BP=O(R^{-1})$.

Take smooth physical child packets supported in the above quotient patch and with oscillatory phase $e^{iM\varphi}$, where $\varphi=|Y_2|$ on a smaller patch. Compact gauge averaging, or the equivalent associated-bundle description, produces actual gauge-invariant vectors. Localize the centers near $C_R$ and the first child near $B_{1,R}$; use the normalized external vacuum. No restriction of the operator to a finite child energy or angular range is involved.

First choose $R$ large enough that the compressed principal coefficient differs little from (8), and then choose $M$ much larger than $R$ and all localization derivative scales. The full product form has leading size $M^2/2$ in this direction. All fixed potential, fast-oscillator, density, and first-order terms are lower order in $M$. Consequently, for normalized packets $f_{R,M}$,

$$
\lim_{R\to\infty}\lim_{M\to\infty}
\frac{\bigl(J^*H_5(s)J-K_{3+2}(s)\bigr)[f_{R,M}]}
{\|f_{R,M}\|_{\mathcal V_K}^2}
=a_s^{-2}-\mu^{-2},
\tag{9}
$$

up to the common harmless normalization of the kinetic metric. The packet patch can be narrowed before the high-frequency limit to remove fixed coefficient variation. Equation (9) proves the failure of (1). The large value $V_3(B_{1,R})\asymp R^2$ does not help: the second child's momentum can be arbitrarily larger.

This is a principal differential-coefficient obstruction, rather than a claim that a scalar energy remainder is too large. A bound of the form $O(R)$ could be absorbed into the high-potential region with a small relative error; an order-one change of the second child's kinetic coefficient cannot.

## Positive statement that remains available

The [fixed real external projection](fixed-rank-vacuum-reduction.md) preserves the full cone's actual form domain. Its complement has an $O(R)$ [real reference gap](fixed-partition-fast-vacuum.md). The global anchored common-form estimate therefore gives the [direct complex complementary inverse](fixed-rank-complement-schur.md) on that full cone, without requiring product restriction there.

The local **direct product map** also has the product Schur reduction on the entire narrow cone, by the full multi-child charge estimates. Transfer from that local map to the same global $\Phi_N$ is justified on a padded low-potential **slow base** domain

$$
R<\rho<2R,
\qquad \sum_a|B_a|<\epsilon\rho,
\qquad V_N(b)<\nu\rho^2,
\qquad |Y|<K,
\tag{10}
$$

where $\nu$ and $K$ lie inside the strong-invariant margins. The whole fast fiber support then remains in a larger permitted tube. Defining the restriction over the slow base keeps $P$ fiberwise and preserves the slow Dirichlet boundary. The resulting error is small in the restriction of the **full** child-plus-center graph; all momenta, occupation numbers, and angular modes in that domain remain available.

For a global parametrix one extends the local Schur error by nested slow cutoffs into the full product form space. The coercive pieces use their own actual inverse. A full tensor-model inverse is not identified with the inverse of the Dirichlet domain (10), and the nonlocal Schur remainder is not commuted through a cutoff.

## Exact earlier scope

The [SU(4) two-child binary reduction](su4-two-child-binary-reduction.md) explicitly defines its local product map in equation (2), states the reduction for that map in equation (5), and leaves global assembly separate. Its unrestricted-child result is not a claim about the coercive blend of the later global map.

The [SU(4) global construction](su4-cluster-compatible-deformation.md#fixed-projection-on-the-blend) transfers the local Schur theorem through low-potential overlaps and explicitly concludes, after its equation (22), that the formula holds on every low-potential cover piece. Its global parametrix uses a separate actual coercive inverse. The short introductory reference to an exterior cover must be read with that distinction. No substantive earlier full-cone global-product theorem has been identified that needs retraction.

The present obstruction therefore narrows the new forward target rather than invalidating the accepted low-rank local reductions or the all-rank global common-form construction.
