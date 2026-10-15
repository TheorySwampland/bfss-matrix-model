# Positive point spectrum and the threshold hierarchy

Date: 2026-10-16. Batch: 047. Status: consequences of the actual fixed-rank spectral theorem for the positive point-spectrum question. The new deduction awaits independent review. The unit [entry](../ENTRY.md) was read in full. The [specified problem](../input/69-bfss-higher-rank-excited-states.md) asks for unbounded positive point spectrum at each fixed rank $N\ge3$; an unbounded channel threshold set does not satisfy that assertion.

## Actual spectral statement

Write

$$
\mathcal P_m=\sigma_{\rm p}(H_m)\cap(0,\infty),
\qquad \mathcal P_1=\varnothing,
\qquad a_\theta=e^{-2i\theta}.
\tag{1}
$$

The [actual physical-wedge induction](fixed-rank-physical-wedge.md) supplies a sufficiently small common positive angle for every rank at most a fixed $N$. It preserves each already constructed coordinate family and proves the full, unshifted spectral inclusion

$$
\sigma(H_m(i\theta))
\subset\{re^{-it}:r\ge0,\ 0\le t\le2\theta\},
\qquad 1\le m\le N.
\tag{2}
$$

This is a consequence of proper-child wedges, the full Fredholm theorem, and the actual Gaussian-tested resolvent identity. It is not inferred from the shifted numerical range of the complex form. The same argument fixes the angle consistency needed in every channel.

Let $\Sigma_{N,\theta}$ be the actual Fredholm essential spectrum in the [fixed-rank theorem](fixed-rank-distorted-essential-spectrum.md), and set

$$
\mathcal T_N=\Sigma_{N,\theta}\cap[0,\infty),
\qquad
\mathcal R_N=\sigma(H_N(i\theta))\cap[0,\infty).
\tag{3}
$$

Then the [positive-threshold theorem](fixed-rank-positive-threshold.md) gives

$$
\boxed{
\begin{aligned}
\mathcal T_N
&=\{0\}\cup
\bigcup_{\substack{\ell\ge1,\ 2\le r_j<N\\
                         \sum_{j=1}^{\ell}r_j\le N}}
(\mathcal P_{r_1}+\cdots+\mathcal P_{r_\ell}),\\
\mathcal R_N&=\mathcal T_N\cup\mathcal P_N.
\end{aligned}
}
\tag{4}
$$

There are finitely many rank multisets in the union. The energy sets inside them may be infinite. No closure is added, and no normalizable zero mode is assumed. Unused rank is filled by singleton zero continuum thresholds. Every nonzero summand in (4) is a genuine physical positive eigenvalue of a proper child.

Both sets in (3) are independent of the admissible nonzero angle. They are closed and countable. In particular, neither has a positive interval. Countability uses separability of the physical Hilbert spaces and the finite union of finite sums in (4); closedness uses the actual spectrum and the recursive theorem.

## First threshold rank

Formula (4) answers exactly when a collection of already known physical atoms forces a positive channel threshold. A single atom $E\in\mathcal P_r$ first supplies a proper breakup channel at rank $r+1$. A sum of at least two atoms $E=\sum_{j=1}^{\ell}E_j$, $E_j\in\mathcal P_{r_j}$, supplies a channel as soon as $N\ge\sum_jr_j$. Thus the first rank at which $E$ is forced into the unrestricted channel set is

$$
\min\left(
\{r+1:E\in\mathcal P_r\}
\cup
\left\{\sum_{j=1}^{\ell}r_j:
\ell\ge2,\ E=\sum_jE_j,\ E_j\in\mathcal P_{r_j}\right\}
\right),
\tag{5}
$$

when this set is nonempty. Different decompositions can give the same energy. Formula (5) describes channel appearance, not the rank at which a parent eigenvector exists.

For the first few ranks, with zero understood separately,

$$
\begin{aligned}
\mathcal T_2&=\{0\},\\
\mathcal T_3&=\{0\}\cup\mathcal P_2,\\
\mathcal T_4&=\{0\}\cup\mathcal P_2\cup\mathcal P_3
                     \cup(\mathcal P_2+\mathcal P_2),\\
\mathcal T_5&=\{0\}\cup\mathcal P_2\cup\mathcal P_3\cup\mathcal P_4
                     \cup(\mathcal P_2+\mathcal P_2)
                     \cup(\mathcal P_2+\mathcal P_3).
\end{aligned}
\tag{6}
$$

The possible contribution of a child eigenvalue that is itself an inherited threshold is already covered. The recursive real spectral identity is substituted until each positive contribution is a physical eigenvalue. Every substitution reduces the relevant child rank, so the process terminates after finitely many steps.

## Finite accumulation depth

The unit already has stronger low-rank input than meromorphy alone. The [SU(2) eigenfunction theorem](su2-positive-eigenfunction-decay.md) and [SU(3) zero-accumulation theorem](su3-zero-accumulation.md) prove that the full positive point spectrum at ranks two and three is finite below every finite ceiling, counting all multiplicities. Neither set accumulates at zero or at a positive energy.

Accordingly the useful complexity is $d(r)=\max(r-3,0)$. Define the closed set

$$
\mathcal D_{N,c}
=\{0\}\cup
\bigcup_{\substack{\ell\ge1,\ r_j\ge2\\
                    \sum_jr_j\le N,\ \sum_jd(r_j)\le c}}
(\mathcal P_{r_1}+\cdots+\mathcal P_{r_\ell}).
\tag{7}
$$

For finite accumulation in $\mathbb R$, the threshold theorem proves, for $N\ge4$,

$$
\mathcal D_{N,c}'\subset\mathcal D_{N,c-1}\quad(c\ge1),
\qquad
\mathcal D_{N,0}'=\varnothing,
\qquad
\mathcal T_N=\mathcal D_{N,N-4},
\quad
\mathcal R_N=\mathcal D_{N,N-3}.
\tag{8}
$$

Indeed, a convergent sequence of distinct nonnegative sums has a fixed rank multiset after passage to a subsequence. Each summand is bounded. At least one coordinate takes infinitely many distinct values. Its rank must be at least four by the two established low-rank finiteness theorems. The real-pole theorem places its limit in $\mathcal T_r$. Replacing it by its proper-child decomposition, or deleting it if it is zero, decreases the complexity by at least one. Other limiting coordinates do not increase it. The set $\mathcal D_{N,0}$ contains only rank-two and rank-three atoms, and is finite below each ceiling. This gives a strictly stronger hierarchy than the general excess $\sum_j(r_j-1)$ argument.

With $A^{(j)}$ denoting the $j$th derived set,

$$
\boxed{
\mathcal T_N^{(N-3)}=\varnothing,
\qquad
\mathcal R_N^{(N-2)}=\varnothing
\qquad(N\ge4).
}
\tag{9}
$$

These are finite-energy statements. An unbounded sequence can still escape to infinity. In particular, $\mathcal T_4$ is finite below every finite ceiling, including near zero. At larger ranks local finiteness is not supplied in general. A possible first unresolved accumulation would be rank-four eigenvalues approaching an energy in $\mathcal T_4$; those eigenvalues would then be rank-five thresholds approaching the same energy. This describes an allowed pattern, not an existence claim.

At every positive energy outside $\mathcal T_N$, the actual resolvent is meromorphic in a neighborhood. A physical eigenvalue there has finite multiplicity, corresponds to a semisimple real distorted pole, and has full multiplicity $256m$ with equal parity halves. Every compact positive interval disjoint from $\mathcal T_N$ contains only finitely many physical eigenvalues.

## What rank induction supplies

Because $\mathcal P_m\subset\mathcal T_N$ for every $2\le m<N$, and only finitely many rank multisets occur, one has the exact boundedness criterion

$$
\boxed{
\mathcal T_N\text{ is bounded}
\quad\Longleftrightarrow\quad
\mathcal P_m\text{ is bounded for every }2\le m<N.
}
\tag{10}
$$

For the forward implication use the single-atom channel $m+(N-m)$. For the reverse implication bound every atom by its rank-dependent upper bound and take the maximum over the finite rank multisets. Likewise $\mathcal R_N$ is bounded if and only if all $\mathcal P_m$, $2\le m\le N$, are bounded.

Using the SU(2) positive-eigenvalue input accepted by the unit's [authority convention](../input/README.md), (10) makes $\mathcal T_N$ and $\mathcal R_N$ unbounded for every $N\ge3$. This conclusion alone gives no vector in $\ker(H_N-E)$. A child eigenstate with a free relative center supplies a breakup channel and its escaping spectral packets. The center factor is not an $L^2$ eigenfunction of the parent.

As a statement about the recursion alone, if every proper child had empty positive point spectrum, then $\mathcal T_N=\{0\}$. Every positive parent eigenvalue would then be a finite-multiplicity real pole, with no finite positive accumulation. The theorem would neither remove those poles nor force any of them to exist. This hypothetical illustrates the missing nonbinding implication; it is not the actual higher-rank situation under the accepted SU(2) existence input.

The framework consequently supplies no binding induction and no nonbinding induction. It constrains where thresholds and finite accumulations can occur. To prove a new rank's positive point spectrum, one still needs an actual parent eigenvalue mechanism.

## Ordinary and superspin admission

The unrestricted set formula (4) does not assert that every sum appears in every ordinary Spin(9) type. The [threshold-admission analysis](fixed-rank-threshold-admission.md) retains the full child representation, center Clifford module, orbital angular representation, and graded equal-block exchange.

For a specified partition, let $R$ be a finite-dimensional irreducible representation of $\mathrm{Spin}(9)\times\Gamma_{\mathcal P}$ occurring in a genuine physical internal product eigenspace at energy $E$, with the center Clifford factor included. A sufficient ordinary-type condition for a target $V_\tau$ is

$$
\operatorname{Hom}_{\mathrm{Spin}(9)}
\left(
V_\tau,\,
[R\otimes L^2(S^{9(k-1)-1})]^{\Gamma_{\mathcal P}}
\right)\ne0.
\tag{11}
$$

The internal product's actual Gaussian identity preserves its compact symmetry types. A physical spectral atom in $R$ forces $E$ to remain in the distorted internal spectrum in that type: a regular restricted resolvent at $E$ would contradict that atom. This works even if a child energy is itself a threshold; it does not assert a distorted eigenvector or finite Riesz projection there. Fixed angular amplitudes satisfying (11), radial center packets, and the actual vacuum lift then admit the ray $E+a_\theta[0,\infty)$ in the parent ordinary sector.

A zero block in (4) is a spectral contribution, not an automatic trivial representation. To impose a symmetry condition, either use its actual zero-energy channel data or refine it to singleton channels and retain the resulting angular and Clifford representation. Likewise, the vanishing of (11) for one chosen decomposition excludes that construction only. It is not a general exclusion of every other decomposition, angular component, or limiting internal spectral channel.

Exact superspin is a separate representation condition involving the normalized sixteen-charge algebra at positive energy. For a complete finite internal product charge module $D$ at energy $E>0$, write $D=F_{256}\otimes M_D$ using the active Clifford algebra of the total internal charges. The physical criterion is

$$
\operatorname{Hom}_{\mathrm{Spin}(9)}
\left(
V_\kappa,\,
[M_D\widehat\otimes\mathcal F_C
\otimes L^2(S^{9(k-1)-1})]^{\Gamma_{\mathcal P}}
\right)\ne0.
\tag{12}
$$

It admits $E+[0,\infty)$ in the actual physical exact-superspin sector. The proof combines the child and center charge frames by an equivariant finite Clifford rotation, then transfers the normalized charges through the actual channel lift. The module $M_D$ retains the spectator Clifford factors left by combining multiple positive children. Ordinary type alone does not determine (12). A distorted exact-superspin assertion additionally needs a compatible continued reducing projector; the unrestricted theorem and (11) do not supply that continuation automatically.

## Remaining point-spectrum question

The parent point spectrum splits into two different obligations:

$$
\mathcal P_N
=(\mathcal P_N\setminus\mathcal T_N)
\ \dot\cup\
(\mathcal P_N\cap\mathcal T_N).
\tag{13}
$$

The first part is exactly the set of positive real distorted poles off the channel set. The second consists of possible physical eigenvalues at inherited thresholds, where the distorted operator is already non-Fredholm. The finite Laurent argument neither removes nor detects all such threshold eigenvectors.

Thus the assertion that $\mathcal P_N$ is unbounded is equivalent to unboundedness of at least one part in (12). To refute the original assertion at one rank, an argument must bound both parts at that rank. Excluding all nonthreshold real poles alone is insufficient when $\mathcal T_N$ is unbounded.

At rank three, in particular, the remaining alternatives are unbounded genuine parent poles away from $\mathcal P_2$, or unbounded genuine parent eigenvalues at energies that also belong to $\mathcal P_2$. An unbounded SU(2) threshold sequence establishes neither alternative. The present results make this distinction exact and restrict all finite accumulation, while leaving the higher-rank existence or nonexistence problem unresolved.

The accepted rank-three finite-ceiling theorem does make infinitude of its full positive point spectrum equivalent to unboundedness. The present hierarchy does not make that replacement at every higher rank: infinitely many rank-four eigenvalues could still accumulate at one member of $\mathcal T_4$. Proving a higher-rank finite-ceiling theorem would therefore be an additional point-spectrum advance, beyond the channel characterization proved here.
