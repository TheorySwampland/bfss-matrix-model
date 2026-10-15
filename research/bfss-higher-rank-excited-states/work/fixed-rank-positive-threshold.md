# Fixed-rank positive threshold

Date: 2026-10-16. Batch: 047. Status: exact flattening of the positive-real channel set into genuine physical eigenvalue sums, and a finite-depth accumulation theorem sharpened by the accepted full rank-two and rank-three point-finiteness results. The [ENTRY](../ENTRY.md) was read in full. The deduction uses the actual rank-dependent Fredholm, wedge and real-pole inputs stated below. It does not prove existence or absence of positive BFSS eigenvalues. The new deduction awaits independent review.

## Spectral input and notation

Fix a finite rank $N$ and a nonzero angle small enough for all actual deformations through rank $N$. Write

$$
\begin{aligned}
A_n&=H_n(i\theta),\qquad a=e^{-2i\theta},\\
P_n&=\sigma_{\rm p}(H_n)\cap(0,\infty),\\
R_n&=\sigma(A_n)\cap[0,\infty),\qquad
T_n=\sigma_{\rm ess,F}(A_n)\cap[0,\infty).
\end{aligned}
\tag{1}
$$

Set $P_1=\varnothing$ and $R_1=\{0\}$. The symbols $P_n$ denote genuine eigenvalues of the original self-adjoint physical Hamiltonians, including any eigenvalues lying at inherited channel thresholds. They do not denote candidate poles, selected discrete windows, or eigenvalues of a truncated child.

The input is the actual proper-channel formula, the full spectral wedge between $[0,\infty)$ and $a[0,\infty)$, and the real-pole correspondence off the channel set. The [fixed-rank channel spectrum](fixed-rank-channel-spectrum.md) supplies the complete tensor models, and [fixed-rank physical wedge](fixed-rank-physical-wedge.md) supplies the actual wedge and real intersection. Explicitly, for $2\le n\le N$,

$$
\begin{aligned}
\sigma_{\rm ess,F}(A_n)
&=\bigcup_{\substack{n_1+\cdots+n_r=n\\r\ge2}}
\left(\sum_{j=1}^r\sigma(A_{n_j})+a[0,\infty)\right),\\
T_n
&=\bigcup_{\substack{n_1+\cdots+n_r=n\\r\ge2}}
\left(R_{n_1}+\cdots+R_{n_r}\right),\\
R_n&=T_n\cup P_n .
\end{aligned}
\tag{2}
$$

Each union is over finitely many partition types; repetitions of equal blocks use the actual physical exchange reduction. In the real intersection all spectral summands have imaginary parts of the same sign, so each is real and the free-center parameter must be zero. The complete-breakup partition puts $0$ in $T_n$.

The last equality in (2) uses the real-pole theorem only outside $T_n$. If a physical eigenvalue already lies in $T_n$, its membership in $R_n$ is automatic; no pole correspondence at an essential threshold is needed. Conversely, a real spectral point outside $T_n$ is a finite Fredholm pole and hence a genuine physical eigenvalue.

The actual meromorphic Fredholm theorem also gives the crucial accumulation implication

$$
P_n'\subset T_n .
\tag{3}
$$

The prime denotes finite accumulation points in $\mathbb R$. A positive point outside $T_n$ has a neighborhood on which the distorted spectrum is discrete, so it cannot be an accumulation point of distinct $P_n$ values. Any remaining finite limit is nonnegative, and zero belongs to $T_n$. Equation (3) is a consequence of the spectral input, not an assumption of local finiteness at thresholds.

## Exact finite flattening

A rank multiset means a finite list $k_1,\ldots,k_\ell\ge2$, with repetition allowed. Empty sums equal zero. Then

$$
\boxed{\quad
T_N=\{0\}\ \cup\
\bigcup_{\substack{\ell\ge1,\ 2\le k_j\le N-1\\
                   \sum_jk_j\le N}}
(P_{k_1}+\cdots+P_{k_\ell}) .
\quad}
\tag{4}
$$

There are only finitely many admissible rank multisets, and $\ell\le\lfloor N/2\rfloor$. Likewise,

$$
\boxed{\quad
R_N=\{0\}\ \cup\
\bigcup_{\substack{\ell\ge1,\ k_j\ge2\\
                   \sum_jk_j\le N}}
(P_{k_1}+\cdots+P_{k_\ell}) .
\quad}
\tag{5}
$$

The union in (5) allows the single atom $P_N$; all other terms are already in (4). These are exact set identities. Neither right-hand side requires an additional closure.

To prove (4), start with a proper partition in (2). For each child real spectral point, either choose its physical eigenvalue representation or expand its proper threshold partition again. Along every expansion the child rank strictly decreases, so the procedure ends after finitely many steps. Its positive terminal atoms lie in genuine $P_{k_j}$ sets and spend total rank at most $N$. Every such rank is at most $N-1$ because the top partition was proper. Delete zero terminal terms.

Conversely, an admissible list in (4) together with $N-\sum_jk_j$ singleton blocks is a proper partition of $N$. When there is one positive atom, the strict rank bound leaves at least one singleton; when there are two or more, the partition is already proper. Each atom lies in the corresponding $R_{k_j}$, and each singleton contributes zero. This proves the reverse inclusion. Equation (5) follows from $R_N=T_N\cup P_N$.

A zero term uses a spectral threshold, with unused rank filled by singletons. No normalizable SU($m$) zero-energy bound state is assumed. At a physical channel threshold the relative-center factor is at the bottom of its continuous spectrum, not a normalizable zero-momentum state.

For the first few ranks,

$$
\begin{aligned}
T_2&=\{0\},\\
T_3&=\{0\}\cup P_2,\\
T_4&=\{0\}\cup P_2\cup P_3\cup(P_2+P_2),\\
T_5&=\{0\}\cup P_2\cup P_3\cup P_4
          \cup(P_2+P_2)\cup(P_2+P_3).
\end{aligned}
\tag{6}
$$

In particular $R_n\subset T_{n+1}\subset R_{n+1}$. Every proper-rank real distorted spectral value is inherited as a threshold at the next rank.

The right-hand sides of (4)–(5) refer only to the original physical spectra. Hence the real channel and real distorted spectral sets are independent of the allowed nonzero angle, even though their nonreal spectral sets can depend on that angle.

## Accepted finite base

The [SU(2) positive-eigenfunction theorem](su2-positive-eigenfunction-decay.md), equation (4), proves finiteness of the **full** positive point multiplicity below each finite ceiling. The [SU(2) zero-resolvent theorem](su2-zero-resolvent.md) also records the resulting positive point-energy gap above zero. For SU(3), the [coupled escape theorem](su3-coupled-escape.md) gives the unrestricted compact-positive point count, and [exclusion of zero accumulation](su3-zero-accumulation.md), equation (2), extends that count down to zero. The [all-label polynomial decay theorem](su3-all-label-polynomial-decay.md) specifies the corresponding eigenfunction scope. These are full physical results, with no angular or superspin restriction.

Consequently, for every finite $M$,

$$
\sum_{\substack{E\in P_k\\0<E\le M}}
\dim\ker(H_k-E)<\infty
\quad(k=2,3),
\qquad P_2'=P_3'=\varnothing .
\tag{7}
$$

In particular neither $P_2$ nor $P_3$ accumulates at zero or at a positive threshold. Their continuous spectra still reach zero; (7) concerns point spectrum only. These accepted results are used as inputs here, without repeating their proofs.

## Rank budget and remaining depth

For $k\ge2$ assign the cost

$$
d(k)=\max(k-3,0),
\qquad
D_{N,c}=\{0\}\ \cup\
\bigcup_{\substack{\ell\ge1,\ k_j\ge2\\
                   \sum_jk_j\le N\\
                   \sum_jd(k_j)\le c}}
(P_{k_1}+\cdots+P_{k_\ell}),
\quad c\ge0.
\tag{8}
$$

The rank budget $\sum_jk_j\le N$ remains essential. The new cost measures possible further accumulation after the full rank-two and rank-three point-finiteness results have been used.

The zero-cost set consists exactly of the rank-budget sums of $P_2$ and $P_3$, together with zero. For each ceiling $M$, every contributing positive atom is at most $M$. Equation (7), the fixed rank budget, and the finite number of rank multisets therefore give

$$
\#(D_{N,0}\cap[0,M])<\infty,
\qquad
D_{N,0}'=\varnothing .
\tag{9}
$$

This includes zero: zero-cost sums cannot accumulate there.

For $N\ge4$ the exact endpoint identities are

$$
\boxed{\qquad
T_N=D_{N,N-4},
\qquad
R_N=D_{N,N-3}.
\qquad}
\tag{10}
$$

A single atom in $T_N$ has rank at most $N-1$, hence cost at most $N-4$. With at least two atoms, any atom of rank at least four spends at least two fewer colors than the total rank budget; if there are two such atoms their combined subtraction is six. Thus the total cost is again at most $N-4$. Conversely the bound $N-4$ excludes the only real-spectrum term absent from $T_N$, namely a single rank-$N$ atom, whose cost is $N-3$. This proves the first equality. The same argument without excluding that atom proves the second.

A proper threshold replacement of an atom of rank $k\ge4$ lowers cost by at least one. If the replacement has positive ranks $h_1,\ldots,h_q$, with total rank at most $k$, then

$$
\sum_{j=1}^q d(h_j)\le k-4=d(k)-1.
\tag{11}
$$

For one positive atom use $h_1\le k-1$. With at least two positive atoms, two ranks of at least four cost at most $k-6$, while one such rank plus a rank-two or rank-three atom costs at most $k-5$. If there is no rank of at least four, the cost is zero. Deleting a zero limit also gives zero cost. These cases prove (11) and retain the total rank budget.

## Sharpened accumulation theorem

Every $D_{N,c}$ is closed, and for $c\ge1$,

$$
\boxed{\qquad
D_{N,c}'\subset D_{N,c-1}.
\qquad}
\tag{12}
$$

Consider a convergent sequence of sums from $D_{N,c}$. There are finitely many admissible rank multisets, so choose one fixed list $k_1,\ldots,k_\ell$ along a subsequence. Nonnegativity and boundedness of the total sum bound every atom. Pass to coordinatewise limits $p_{j,\nu}\to x_j\ge0$, with $p_{j,\nu}\in P_{k_j}$.

Each limit lies in the closed set $R_{k_j}=P_{k_j}\cup T_{k_j}$. It can be retained as an atom of the same rank when it lies in $P_{k_j}$, or expanded into proper lower-rank atoms using (4); zero is deleted. These operations never increase rank cost or the cost in (8). For a rank-two or rank-three coordinate, (7) makes the convergent sequence eventually constant, so its limit remains an atom of that same zero cost. This proves that the limiting sum belongs to $D_{N,c}$, and hence proves closedness.

Now suppose the original sums were pairwise distinct. At least one coordinate has infinitely many distinct values. Its rank is at least four, since a bounded rank-two or rank-three coordinate takes only finitely many values. The corresponding limit lies in $P_{k_j}'\subset T_{k_j}$. Use its proper threshold representation, even if that value is also a genuine physical eigenvalue at rank $k_j$. Equation (11) decreases its cost by at least one. All other coordinate replacements do not increase cost. The limit belongs to $D_{N,c-1}$, proving (12).

This also explains the closure in (4): every finite limit of true eigenvalue sums already has a true eigenvalue-sum representation. No topological closure has to be appended to the threshold formula.

Define $X^{(0)}=X$ and $X^{(j+1)}=(X^{(j)})'$, with derived sets taken in $\mathbb R$. Equations (9)–(12) give, for $N\ge4$,

$$
\begin{aligned}
T_N^{(j)}&\subset D_{N,N-4-j},
&&0\le j\le N-4,\\
R_N^{(j)}&\subset D_{N,N-3-j},
&&0\le j\le N-3.
\end{aligned}
\tag{13}
$$

Consequently the actual BFSS hierarchy is

$$
\boxed{
\begin{aligned}
T_N^{(N-4)}&\subset D_{N,0},&
T_N^{(N-3)}&=\varnothing,\\
R_N^{(N-3)}&\subset D_{N,0},&
R_N^{(N-2)}&=\varnothing .
\end{aligned}}
\tag{14}
$$

Also $P_N'\subset T_N$, so $P_N^{(N-2)}=\varnothing$. For the low endpoints, $T_2=\{0\}$, $T_3=\{0\}\cup P_2$, and both have empty first derived set; $R_2$ and $R_3$ likewise have empty first derived set by (7).

The original physical Hilbert spaces are separable, so every $P_n$ is at most countable. Finite sums and finite unions preserve countability. Thus each $D_{N,c}$, $T_N$ and $R_N$ is a closed countable set with the finite accumulation depth above. This is a statement about energy values, and does not assert finite eigenspace multiplicity at a higher-rank essential threshold.

All derived points here are finite real limits. Escape to $+\infty$ is separate. In contrast to a hierarchy based only on the Fredholm theorem, the final set $D_{N,0}$ has no accumulation at zero.

## Low-rank consequence and remaining possibility

Equation (6) and the accepted base immediately imply

$$
\boxed{\qquad
\#(T_4\cap[0,M])<\infty
\quad\text{for every finite }M .
\qquad}
\tag{15}
$$

Thus the full rank-four real channel set is locally finite including at zero. A rank-four eigenvalue sequence can still, on the currently used inputs, approach one of these isolated threshold values. Such a sequence in $P_4$ is inherited by $T_5$ and could give a positive accumulation point there. The rank-two and rank-three accumulation patterns are already excluded by (7).

There is also a remaining way for zero accumulation to produce a positive accumulation at a larger rank: if an as-yet-unexcluded sequence $e_j\in P_4$ tends to zero and $E\in P_2$, then

$$
E+e_j\in T_6,\qquad E+e_j\longrightarrow E\in T_6 .
\tag{16}
$$

Equation (16) is conditional on that higher-rank sequence; it does not assert that it exists. The corresponding rank-two sequence would contradict the accepted base and is not an admissible BFSS example.

The rank budget cannot be replaced by a rule that every accumulation lowers total rank. For instance a possible sequence in $P_4$ can converge to an energy in $P_2+P_2$, which still spends total rank four. Its accumulation cost drops from one to zero.

The improved depth is sharp under the stated spectral and base-finiteness inputs alone. As an abstract set example choose $P_2=\{1,2,\ldots\}$ and $P_3=\varnothing$. For each $n\ge4$, after constructing its closed countable $T_n$, choose $P_n$ in the positive complement with $P_n'=T_n$. To construct it, take finite increasingly fine nets of $T_n\cap[0,j]$ and choose distinct complement points within distance $1/j$ of them. The points can be kept positive; every finite accumulation lies in $T_n$, and every point of $T_n$ is approached.

Then $R_n'=T_n$, while $R_{n-1}\subset T_n$. The zero-cost set is $\{0,1,2,\ldots\}$ at every relevant rank, and induction gives

$$
T_n^{(n-4)}=R_n^{(n-3)}=\{0,1,2,\ldots\},
\qquad n\ge4.
\tag{17}
$$

The next derived sets are empty. This construction respects the full finite-below-ceiling base for ranks two and three and attains (14). It is a set-theoretic sharpness example, not a construction of BFSS eigenstates or operators.

## Weaker abstract excess lemma

Without the stronger rank-two and rank-three inputs, one can instead assign excess $k-1$ to every atom. Define $C_{N,c}$ by the same rank budget as (8), replacing $d(k)$ by $k-1$. Every proper threshold replacement then lowers excess by at least one. The same coordinate-limit proof gives

$$
\begin{gathered}
C_{N,c}'\subset C_{N,c-1},\qquad C_{N,0}=\{0\},\\
T_N=C_{N,N-2},\qquad R_N=C_{N,N-1},\\
T_N^{(N-2)}\subset\{0\},\quad T_N^{(N-1)}=\varnothing,\qquad
R_N^{(N-1)}\subset\{0\},\quad R_N^{(N)}=\varnothing.
\tag{18}
\end{gathered}
$$

This remains a valid general set lemma, but (14) is the stronger conclusion for the actual accepted BFSS base. No rank-two or rank-three zero accumulation is allowed in the BFSS application.

More generally, finiteness below each ceiling for every physical point set through rank $b$ permits the cost $\max(k-b,0)$. For $N\ge b+1$ it yields $T_N^{(N-b)}=\varnothing$ and $R_N^{(N-b+1)}=\varnothing$. Applying that further improvement requires an actual full point-finiteness theorem at each additional base rank.

## Point-spectrum implication

The known rank-two and rank-three point counts make $T_4$ finite below each ceiling. They do not make $P_4$ finite below that ceiling: the off-threshold Fredholm theorem still permits rank-four eigenvalues to accumulate at one of its channel thresholds, including zero. Proving a full rank-four point count would require eliminating these accumulations and controlling threshold eigenspace multiplicity. The finite-depth set theorem does not supply those estimates.

At any rank, a child eigenvalue or a sum in (4) produces a parent channel threshold. Its free relative-center factor prevents this product construction from supplying a normalizable parent eigenstate. Threshold inclusion therefore proves neither existence nor absence of parent positive point spectrum.

Off $T_N$, real physical eigenvalues are finite-multiplicity real poles, locally discrete there. At $T_N$, the distorted operator is not Fredholm and the stated real-pole theorem gives no classification of eigenvectors. A proposed point-spectrum induction must address both regions; knowledge of all proper-child point sets alone does not eliminate new current-rank eigenvalues.


