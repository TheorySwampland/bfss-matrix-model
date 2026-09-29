# Directional cluster cover

This note tests whether recursive spectral localization in different matrix directions can complete the bounded-amplitude [local cluster trace theorem](cluster-local-trace.md). It proves a geometric obstruction to a particular class of covers: every nontrivial split is required to have a fixed positive spectral gap, while every terminal block must have a rank-independent internal operator-norm bound. Allowing all directions in the nine-dimensional matrix index, rather than only a finite direction net, does not remove the obstruction. A separate estimate quantifies the rank that spectral buffers would have to discard.

The complete [entry](../ENTRY.md) and [problem](../input/problem.md) were read. These are statements about configuration space and the prescribed scalar regulator. They do not prove a lower bound for a quantum heat trace or rule out a different global trace estimate. The constructions are commuting, so excluding strongly noncommuting configurations does not resolve these particular examples.

## Admissible split

For a tuple of traceless Hermitian matrices \(X=(X_1,\ldots,X_9)\) and a unit vector \(v\in\mathbb R^9\), put

\[
X(v)=\sum_{I=1}^9v_I X_I.
\]

Fix \(r,M>0\). Consider a recursive procedure that starts with the full color space and is allowed to split its current block only across an adjacent eigenvalue gap at least \(r\) of an internal matrix \(X(v)\). It may choose \(v\) adaptively from all of \(S^8\), use several simultaneous gaps, and change directions at subsequent nodes. A leaf is admissible only when the traceless compression of each of the nine matrices to that leaf has operator norm at most \(M\).

If no direction has a gap at least \(r\) at the root, this procedure cannot make its first nontrivial split. The same observation applies to IMS partitions whose nontrivial channels are supported where such a split exists. Branching, overlap, label count, and later derivative estimates cannot remedy absence of an initial admissible channel.

This formulation fixes the physical size of the gap. Allowing an arbitrary scalar multiple of \(v\) would merely rescale a gap without rescaling the actual bosonic and fermionic frequencies, and hence would not meet the fast-frequency hypothesis of the local trace theorem.

## Sparse-ramp obstruction

Choose \(0<\delta<r\), an integer \(1\le L<N\), and define

\[
D_{N,L}=\delta\,\operatorname{diag}(1,2,\ldots,L,0,\ldots,0)
-\frac{\delta L(L+1)}{2N}1_N,
\qquad
X_1=D_{N,L},\quad X_2=\cdots=X_9=0.
\tag{1}
\]

Every adjacent eigenvalue gap of \(D_{N,L}\) is either zero or \(\delta\). Since \(X(v)=v_1D_{N,L}\), every gap of every unit projection is at most \(\delta<r\). Thus no admissible first split exists.

If \(L=o(N)\), the positive extremal eigenvalue gives

\[
\|D_{N,L}\|_{\rm op}
=\delta L-\frac{\delta L(L+1)}{2N}
\sim\delta L.
\tag{2}
\]

The equality in (2) holds whenever \(L+1\le N\), because the positive extremum is then at least the absolute value of the negative extremum. The exact squared Hilbert–Schmidt norm is

\[
\operatorname{Tr}D_{N,L}^2
=\delta^2\left[
\frac{L(L+1)(2L+1)}6
-\frac{L^2(L+1)^2}{4N}
\right].
\tag{3}
\]

All commutators vanish. At fixed positive mass, the regulator energy density of this configuration is

\[
\frac{M_m(X)}{N^2}
=\frac{m^2}{2N}\operatorname{Tr}D_{N,L}^2
\sim\frac{m^2\delta^2L^3}{6N}.
\tag{4}
\]

Taking \(L=\lfloor N^\alpha\rfloor\), with \(0<\alpha<1/3\), gives simultaneously

\[
\|X_1\|_{\rm op}\longrightarrow\infty,
\qquad V(X)=0,
\qquad \frac{M_m(X)}{N^2}\longrightarrow0,
\tag{5}
\]

and no allowable spectral split. Consequently a fixed operator-norm cutoff plus fixed-gap directional recursion is not a complete cover, even after restricting to bounded regulator density. There is no deterministic argument assigning a positive planar regulator penalty to every point in its high-amplitude complement.

The obstruction is stable under perturbations. If all \(E_I\) are traceless Hermitian and

\[
\rho:=\left(\sum_I\|E_I\|_{\rm op}^2\right)^{1/2}
<\frac{r-\delta}{2},
\tag{6}
\]

then \(\|\sum_Iv_IE_I\|_{\rm op}\le\rho\) for every unit \(v\). The min–max principle places each perturbed ordered eigenvalue within \(\rho\) of its unperturbed value. Hence every projected adjacent gap is at most \(\delta+2\rho<r\). This gives an open set of unsplittable configurations, rather than only the exactly commuting locus.

One can also keep their classical bosonic energy density small. For example impose \(\|E_I\|_{\rm op}<L^{-2}\). Then \(\rho<3L^{-2}\), the perturbed amplitude still diverges, and elementary commutator bounds give

\[
\frac{V(X+E)}{N^2}
\le16(\delta L+L^{-2})^2L^{-4}+56L^{-8}
\longrightarrow0.
\tag{7}
\]

Indeed there are eight pairs involving \(D_{N,L}\), each with commutator norm at most \(2\sqrt N(\delta L+L^{-2})L^{-2}\), and twenty-eight remaining pairs with norm at most \(2\sqrt N L^{-4}\); the quartic is \(N/2\) times the sum over unordered pairs. Moreover \(\sum_I\operatorname{Tr}E_I^2\le9NL^{-4}\), so the regulator density still tends to zero by the Hilbert–Schmidt triangle inequality and (4).

These shrinking neighborhoods are not variational quantum states. Localizing a wavefunction inside them has a kinetic cost, and their volume may be very small on the planar logarithmic scale. Equations (5)–(7) therefore establish the geometric and pointwise-potential obstruction only; they do not establish a nonnegligible contribution to the Gibbs trace.

## Sharp amplitude cost without a gap

There is an optimal rank-dependent deterministic replacement. Let \(D\) be traceless Hermitian, let every adjacent gap be at most \(r\), and put \(A=\|D\|_{\rm op}\). Then

\[
\boxed{\operatorname{Tr}D^2\ge\frac{A^3}{3r}.}
\tag{8}
\]

To prove this, reflect \(D\) if necessary so its largest eigenvalue is \(A\). Starting from the top of the ordered list, its next eigenvalues satisfy \(\lambda_{N-k}\ge A-kr\). Tracelessness guarantees enough eigenvalues to reach a nonpositive value. Summing their positive squared lower bounds and comparing the decreasing staircase with an integral yields

\[
\operatorname{Tr}D^2
\ge\sum_{k\ge0}(A-kr)_+^2
\ge\int_0^{A/r}(A-rx)^2\,dx
=\frac{A^3}{3r}.
\]

Only the nonzero terms of the sum are used; they all correspond to existing eigenvalues. For the sparse ramp with \(L\to\infty\), \(L/N\to0\), and \(\delta\uparrow r\), the ratio of the two sides tends to one. Thus neither the cubic power nor the leading constant can be improved uniformly in rank under these assumptions.

In particular, a regulator-density bound \(M_m(D)/N^2\le C\) gives only

\[
A\le\left(\frac{6rCN}{m^2}\right)^{1/3}.
\tag{9}
\]

This permits \(N^{1/3}\) operator norms. It does not supply the rank-independent \(M\) required by the compact internal trace estimate.

## Cost of a spectral buffer

The sparse ramp has only \(o(N)\) exceptional colors, so it does not exclude a construction that removes a small color buffer and then treats that buffer by a separate quantum estimate. A dense example shows a different limitation of that proposal.

Let

\[
D_N=h\,\operatorname{diag}\left(1-\frac{N+1}{2},\ldots,N-\frac{N+1}{2}\right),
\qquad h>0.
\tag{10}
\]

Suppose \(b\) eigenvectors are designated as a buffer. Group the remaining \(q=N-b\) eigenvectors into \(K\) ordered clusters. Suppose each cluster has spectral diameter at most \(2M\), and every two consecutive clusters have gap at least \(r\). Define

\[
a=\left\lfloor\frac{2M}{h}\right\rfloor+1,
\qquad c=\left\lceil\frac rh\right\rceil-1.
\]

Each cluster contains at most \(a\) grid points. Every gap between consecutive clusters omits at least \(c\) grid points; these omitted intervals are disjoint. Thus \(q\le Ka\) and \(b\ge c(K-1)\). Eliminating \(K\) proves

\[
\boxed{\quad b\ge\max\left\{0,\frac{c(N-a)}{a+c}\right\}.\quad}
\tag{11}
\]

The diameter condition is necessary for a traceless cluster compression to have operator norm at most \(M\). It is weaker than that norm condition, so (11) applies to the desired terminal blocks as well. Since every matrix direction is a scalar multiple of \(D_N\), choosing different unit directions does not increase any separation. The estimate applies to spectral buffers made of eigenvectors and separated retained spectral clusters; it does not address a different decomposition using non-spectral compressed subspaces.

If \(h\to0\) and \(Nh\to\infty\), (11) gives

\[
\liminf\frac bN\ge\frac r{2M+r}.
\tag{12}
\]

There is a version that respects the prescribed rank-first limit and keeps bounded regulator density. Fix \(c_0>0\), and at each fixed \(m>0\) set \(L=c_0/m\) and \(h=2L/N\). Direct calculation gives

\[
\frac{M_m(D_N)}{N^2}
=\frac{m^2h^2(N^2-1)}{24}
\longrightarrow\frac{c_0^2}{6}.
\tag{13}
\]

Use the separation required by the current local trace theorem,

\[
r(m)=\frac{16}{\varepsilon m^2},
\qquad 0<\varepsilon<1.
\]

For sufficiently small \(m\), \(r(m)>2L\), so no two retained clusters can be separated by the required gap at all: \(K\le1\). Consequently

\[
\liminf_{N\to\infty}\frac bN
\ge\max\left\{0,1-\frac{Mm}{c_0}\right\},
\qquad
\liminf_{m\downarrow0}\liminf_{N\to\infty}\frac bN\ge1.
\tag{14}
\]

Thus, with the present separation scale and fixed internal bound, a spectral-buffer repair would have to treat almost the entire color space as its buffer on this family. An \(o(N)\)-rank exceptional sector cannot complete such a cover. The regulator density in (13) can be made any prescribed positive constant by choosing \(c_0\); these are still configuration-space statements, not a lower estimate on thermal weight.

The regulator cost can even vanish in the prescribed order. Instead set \(L=m^{-\alpha}\), with \(0<\alpha<1\), and again take \(h=2L/N\). Then \(r(m)>2L\) for sufficiently small mass, while

\[
\liminf_{N\to\infty}\frac bN\ge1-Mm^\alpha,
\qquad
\lim_{N\to\infty}\frac{M_m(D_N)}{N^2}
=\frac{m^{2-2\alpha}}6\longrightarrow0.
\tag{15}
\]

Thus the need to remove asymptotically all colors persists even on these configurations whose regulator density vanishes under mass removal. Their quartic is exactly zero, and every direction remains a scalar projection of the same dense grid.

## Consequence for the trace route

The local trace theorem remains valid on its stated regions. The present result identifies why repeated selection of a different matrix direction does not by itself supply the missing cover. The failure already occurs before any nested gauge geometry, IMS derivative, or channel-count issue. The sparse example defeats a fixed positive planar mass penalty based only on large amplitude; the dense example defeats a repair that discards only a subplanar number of spectral colors at the current separation scale.

A complete thermal estimate must therefore handle at least one additional regime: dense spectra with small individual gaps, a buffer of potentially macroscopic rank, or a comparison whose required fast separation is substantially weaker and adapted to the surrounding configuration. None of these alternatives is ruled out here. In particular, the note proves no failure of a BFSS thermal limit or of the target \(14/5\) law.

The sparse construction, cubic norm inequality, buffer counting inequality, and rank-first mass scaling were independently checked by a separate collaborator from their formulas. All are finite-dimensional deterministic statements; no heat-trace conclusion is inferred from those checks.

The later [commuting approximation](valley-commuting-approximation.md) and [metric cover](valley-commuting-cover.md) give a complete relative Hilbert–Schmidt cover of the normalized global valley, with no discarded color sector or operator-norm hypothesis. That different cover is compatible with all counterexamples here: it requires neither fixed spectral gaps nor bounded absolute internal amplitudes. It still lacks the smooth localization and local Hamiltonian estimates needed to turn its metric entropy into a thermal bound.
