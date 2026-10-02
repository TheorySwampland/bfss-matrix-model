# Macroscopic frame obstruction

The finite endpoint obstruction can also satisfy the full macroscopic projection-irreducibility condition used in [Gibbs block irreducibility](gibbs-block-irreducibility.md). Replacing the scalar corner padding by a small matrix expander preserves the rectangular gap, radial bound, and every finite witness in the low-row space. It therefore rules out a pointwise endpoint estimate for the specified Kato frame and adaptive coordinate map even on this more restrictive deterministic class.

The complete [entry](../ENTRY.md) and [problem](../input/problem.md) were read. This is an addendum to [Expander free approximation](expander-free-approximation.md), whose complete [independent review](expander-free-review.md) has been read. The infinite witness is the explicit finite-rank tuple in [Tree normal frame obstruction](tree-normal-frame-obstruction.md). The claim concerns those linear coordinate maps, not the BFSS thermal conclusion or every possible normal frame.

All fifteen numbered equations, the exact witness preservation, and the Gibbs-event comparison passed the complete [independent review](macroscopic-frame-review.md).

## Statement

Fix \(K_0>0\), \(0<\zeta\le1\), \(0<\eta<1/2\), and \(\omega,\kappa>0\). The finite approximating sequence can be chosen with traceless Hermitian tuples \(A^{(\ell)}\in M_{n_\ell}(\mathbb C)^9\), \(B^{(\ell)}\in M_{q_\ell}(\mathbb C)^9\), \(n_\ell\ge q_\ell\to\infty\), \(q_\ell/n_\ell\to\zeta\), and

\[
\begin{gathered}
\sum_I\operatorname{Tr}[(A_I^{(\ell)})^2]\le K_0n_\ell,\qquad
\max_I\|B_I^{(\ell)}\|_{\rm op}\le2,\qquad
\sum_I\operatorname{Tr}[(B_I^{(\ell)})^2]\le3q_\ell,\\
\sum_I\|[B_I^{(\ell)},H]\|_2^2
\ge\frac65
\left\|H-\frac{\operatorname{Tr}H}{q_\ell}1\right\|_2^2,\qquad
G_\ell\ge c1,\quad
c=\min\left\{\frac3{10},\frac{K_0}{4}\right\},\\
\sum_I\|[A_I^{(\ell)},P]\|_2^2
\ge\frac{K_0\eta}{30}\,n_\ell
\quad\text{for every orthogonal }P\text{ with }
\eta n_\ell\le\operatorname{rank}P\le(1-\eta)n_\ell.
\end{gathered}
\tag{1}
\]

Here \(G_\ell X=\sum_I(A_I^{(\ell)}\,\cdot-\cdot\,B_I^{(\ell)})^2X\), and the spectator inequality is stated for Hermitian \(H\). All coefficient operator norms are uniformly bounded in rank. Exact rational ratios are available as in the approximation source. On this fixed-parameter class neither the Kato frame \(V_\ell\) nor the adaptive coordinate map

\[
T_\ell=V_\ell
\left[
V_\ell^*
\left(1_9\otimes\left(\omega^2+\kappa\sum_I A_I^2\right)\right)
V_\ell
\right]^{-1/4}
\tag{2}
\]

has a rank-uniform bound in the matrix column operator norm. The same failure holds for the matrix row operator norm. The fractional power in (2) uses the Hilbert–Schmidt one-particle operator, with a fixed positive lower bound \(\omega^2\).

## Bulk modification

Use the notation of the approximation source: the low word block has rank \(k=d_\ell=o(q_\ell)\), the padding has dimension \(m=n_\ell-k\), and \(C_{I,\ell}\), \(I\le6\), are the low compressions of the spectator. Let \(D_1,\ldots,D_6\in M_m(\mathbb C)\) be a traceless Hermitian expander with

\[
\max_{I\le6}\|D_I\|_{\rm op}\le2,\qquad
\sum_{I=1}^6\operatorname{Tr}D_I^2\le3m,\qquad
\sum_{I=1}^6\|[D_I,H]\|_2^2
\ge g_D\left\|H-\frac{\operatorname{Tr}H}{m}1_m\right\|_2^2,
\quad g_D=\frac65.
\tag{3}
\]

Such a tuple exists for every sufficiently large \(m\), by the same three-generator Haar construction as in [the approximation source](expander-free-approximation.md#expander-choice). No word-orbit property is required of this additional bulk tuple.

Set \(a^2=K_0/12\), and replace the first six corner matrices by

\[
\widehat A_I
=C_{I,\ell}\oplus(aD_I+\alpha_I1_m),
\qquad
\alpha_I=-\frac{\operatorname{Tr}C_{I,\ell}}m,
\quad I\le6.
\tag{4}
\]

Keep \(\widehat A_7=A_7\), \(\widehat A_8=\widehat A_9=0\) exactly as in the original construction. Thus the seventh-coordinate padding has trace zero, least squared eigenvalue at least \(r_0^2/2\), and total squared trace \(r_0^2m\), with \(r_0^2=K_0/2\). The spectator tuple \(B\) is unchanged.

Every \(\widehat A_I\) is traceless. Since each \(D_I\) is traceless, the scalar cross term in the squared radius vanishes exactly:

\[
\begin{aligned}
\sum_I\operatorname{Tr}\widehat A_I^2
&=\sum_{I=1}^6\operatorname{Tr}C_{I,\ell}^2
+a^2\sum_{I=1}^6\operatorname{Tr}D_I^2
+\frac1m\sum_{I=1}^6(\operatorname{Tr}C_{I,\ell})^2
+r_0^2m\\
&\le24k+\frac{24k^2}{m}+(3a^2+r_0^2)m\\
&=24k+\frac{24k^2}{m}+\frac{3K_0}{4}m
\le K_0n_\ell
\end{aligned}
\tag{5}
\]

for all sufficiently large \(\ell\). Indeed \(k/n_\ell\to0\), leaving a fixed positive margin in the last inequality. Discard finitely many terms if necessary. The operator norm of each new bulk block is at most \(2a+2k/m\), so all corner operator norms remain uniformly bounded.

All corner matrices still preserve the low-row and padding decomposition. On the low-row rectangular space the orbit form is identical to the original one, and has gap at least \(g_D/4=3/10\) by the spectator absolute-value argument. On the padding row space the seventh-coordinate summand alone obeys

\[
\|\widehat A_7X-XB_7\|_2^2
=\|\widehat A_7X\|_2^2
\ge\frac{r_0^2}{2}\|X\|_2^2.
\tag{6}
\]

The other summands are nonnegative. Noncommutation of \(\widehat A_7\) with the new \(D_I\)'s does not affect this lower bound. Hence the full rectangular gap in (1) is unchanged.

## Projection variance

Let \(P\) be any orthogonal projection on the corner, written in the low-block/padding decomposition as

\[
P=
\begin{pmatrix}
P_{00}&P_{01}\\
P_{10}&Q
\end{pmatrix},
\qquad
s=\operatorname{rank}P.
\tag{7}
\]

Since \(P^2=P\), both diagonal compressions lie between zero and one, and

\[
\begin{gathered}
\operatorname{Tr}Q=s-\operatorname{Tr}P_{00}\ge s-k,\qquad
Q-Q^2=P_{10}P_{01},\\
\|P_{01}\|_2^2
=\operatorname{Tr}(P_{00}-P_{00}^2)\le k,\qquad
\operatorname{Tr}Q^2\ge s-2k,\qquad
\operatorname{Tr}Q\le s.
\end{gathered}
\tag{8}
\]

Thus the squared traceless Hilbert–Schmidt norm of the bulk compression has the deterministic lower bound

\[
\operatorname{Var}_m(Q)
:=\operatorname{Tr}Q^2-\frac{(\operatorname{Tr}Q)^2}{m}
\ge s-2k-\frac{s^2}{m}.
\tag{9}
\]

Replacing \(P\) by \(1-P\) preserves every commutator norm. For projections in the macroscopic interval of (1), it therefore suffices to consider \(\eta n\le s\le n/2\). With \(m=n-k\), (9) gives

\[
\frac{\operatorname{Var}_m(Q)}s
\ge1-\frac{2k}{\eta n}-\frac{n}{2(n-k)}
\longrightarrow\frac12.
\tag{10}
\]

The bound is uniform over all projections in that rank interval. In particular it is at least \(1/3\) for all sufficiently large \(\ell\).

The padding-padding block of \([\widehat A_I,P]\), \(I\le6\), is exactly \(a[D_I,Q]\). The squared Hilbert–Schmidt norm of a block matrix is the sum of its block squares, so the bulk expander inequality (3) yields

\[
\begin{aligned}
\sum_I\|[\widehat A_I,P]\|_2^2
&\ge a^2\sum_{I=1}^6\|[D_I,Q]\|_2^2\\
&\ge a^2g_D\operatorname{Var}_m(Q)
\ge\frac{a^2g_D}{3}s
\ge\frac{K_0\eta}{30}\,n.
\end{aligned}
\tag{11}
\]

Complementing back proves (11) for the entire macroscopic interval. This establishes the last assertion of (1), simultaneously for every color subspace.

For the particular rank interval used in expander separation, one can obtain an explicit ratio-dependent constant. If \(n\ge2q\), \(q/2\le s\le q\), and \(k/q\le1/32\), then \(2k/s\le1/8\) and \(s/m\le q/(2q-k)\le32/63\). Therefore

\[
\operatorname{Var}_m(Q)\ge\frac{185}{504}s>\frac{s}{3},
\qquad
\sum_I\|[\widehat A_I,P]\|_2^2\ge\frac{K_0q}{60}.
\tag{12}
\]

The full macroscopic interval (11) does not require \(q/n\le1/2\). Even at \(q=n\), the surviving exactly invariant low block and its complementary padding have ranks \(k=o(n)\) and \(n-k\), eventually outside that interval. In contrast, the separate interval \([q/2,q]\) would include the invariant padding projection when \(q=n\), so (12) is not claimed there.

## Exact witness preservation

Let \(\mathcal W_0\subset M_{n,q}\) be the subspace of rectangular matrices whose rows lie in the low word block. Each \(A_I\) and \(\widehat A_I\) preserves that block, and their restrictions to it agree. Consequently \(\mathcal W_0\) is a reducing subspace for every self-adjoint rectangular component \(L_I\) and \(\widehat L_I\), and

\[
\widehat L_I|_{\mathcal W_0}=L_I|_{\mathcal W_0},
\qquad
\widehat G|_{\mathcal W_0}=G|_{\mathcal W_0}.
\tag{13}
\]

The component inclusions \(J_8,J_9\) respect the same row decomposition. Every projection along the imaginary-coordinate path, its Kato generator, and its propagator therefore splits into low-row and padding-row parts. Their low parts are identical before and after the modification. Taking the infinite path endpoint gives
\(\widehat V|_{\mathcal W_0^{\oplus8}}=V|_{\mathcal W_0^{\oplus8}}\).

The adaptive left multiplication operator also preserves this decomposition, and its restriction is identical, because \(\widehat A_I^2|_{\mathcal H_\ell}=A_I^2|_{\mathcal H_\ell}=C_{I,\ell}^2\) for \(I\le6\), while coordinate seven vanishes there. Thus the full compressed operator \(\widehat V^*\widehat{\mathcal P}\widehat V\) reduces \(\mathcal W_0^{\oplus8}\) and agrees there with \(V^*\mathcal P V\). Functional calculus on this reducing subspace proves

\[
\widehat VY=VY,\qquad
\widehat TY=TY
\quad\text{for every }Y\in\mathcal W_0^{\oplus8}.
\tag{14}
\]

This is exact at each finite rank. It controls the full compressed quarter-power in (2); no scalar approximation of that finite operator is made.

## Endpoint consequence

The tree source constructs a tuple \(Y_R\) supported in both indices in a word ball of radius \(R\), with both matrix row and column norms at most \(\sqrt3\), and a ninth-component frame entry at least
\(\frac{2}{\sqrt{3\pi}}\sqrt R-\frac9{4\sqrt\pi}\).
Normalize this input by \(\sqrt3\). Its embeddings into the finite approximation lie in \(\mathcal W_0^{\oplus8}\), preserve both input norms exactly, and satisfy the frame and adaptive transfer theorem in the approximation source.

For each fixed \(R\), take \(\ell\) sufficiently large for that transfer and all inequalities above. By (14), the modified maps have exactly the same finite output. Choosing the transfer errors below one gives finite inputs of row and column norm at most one with

\[
\begin{gathered}
\|\widehat V_\ell Y_{R,\ell}\|_\infty^{\rm col},
\ \|\widehat V_\ell Y_{R,\ell}\|_\infty^{\rm row}
\ge b_R-1,\\
\|\widehat T_\ell Y_{R,\ell}\|_\infty^{\rm col},
\ \|\widehat T_\ell Y_{R,\ell}\|_\infty^{\rm row}
\ge(\omega^2+3\kappa)^{-1/4}b_R-1,\qquad
b_R=\frac{2}{3\sqrt\pi}\sqrt R-\frac9{4\sqrt{3\pi}}.
\end{gathered}
\tag{15}
\]

The diverging ninth component bounds both output norms from below. Letting \(R\to\infty\) and choosing successively larger finite approximations proves the endpoint assertion in the statement under all constraints in (1).

## Relation to the Gibbs event

For fixed \(\eta\), the deterministic irreducibility threshold here is \(K_0\eta/30\) in squared leakage divided by rank. This is a definite positive constant. The construction does not establish an arbitrary larger prescribed threshold.

The actual Gibbs theorem supplies some radial constant \(K_{\rm G}\) and leakage threshold \(\varepsilon_{\rm G}>0\). Replacing them by any \(K_{\rm G}'\ge\max\{K_{\rm G},K_0\}\) and any smaller positive \(\varepsilon_{\rm G}'\) with
\((\varepsilon_{\rm G}')^2<K_0\eta/30\)
preserves that theorem's probability upper bound: the bad event only decreases. The tuples constructed here lie in the resulting deterministic good event for all sufficiently large rank. This is compatible membership in a legitimate version of that event, not an assertion that a previously fixed larger threshold is met.

Membership does not give a lower bound on the actual Gibbs probability of these tuples or their neighborhoods. The sequence could carry negligible probability. This result therefore obstructs a uniform pointwise endpoint estimate on the displayed good class; it does not obstruct an estimate averaged against the actual Gibbs state. It also leaves finite-\(p\) Schatten bounds, flavor averaging, another normal frame, another carrier, and every full BFSS thermal limit unresolved.
