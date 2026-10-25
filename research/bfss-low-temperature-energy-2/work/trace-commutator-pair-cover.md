# Trace commutator pair cover

A Hermitian pair with trace-norm commutator \(S\) admits a commuting approximation whose discarded part has a dyadic singular-value profile controlled by \(n\log(1+\sqrt{S/(nh\sigma)})\). The estimate averages the spectral-bin offset before selecting one offset. It does not assert a simultaneous pointwise weak-Schatten bound for that selected offset.

The [entry](../ENTRY.md) was read in full, and the Markdown style skill was applied. The argument below is a new direct deduction. It uses the original trace norm of the commutator, not the logarithmic curvature quantity excluded by [logarithmic curvature pinching obstruction](log-curvature-pinching-obstruction.md).

## Profile and partition

For a matrix \(T\), let \(\nu_a(T)\) count its singular values at least \(a>0\), and put

\[
J_\sigma(T)=\sum_{s\ge0}\nu_{2^s\sigma}(T).
\tag{1}
\]

Let \(A,B\) be Hermitian \(n\times n\) matrices, and set

\[
S=\|[A,B]\|_1.
\tag{2}
\]

Fix a bin width \(h>0\). For \(t\in[0,h)\), let \(P_{t,k}\) be the spectral projections of \(A\) associated with the half-open intervals \([t+kh,t+(k+1)h)\). Define

\[
\mathcal P_t(T)=\sum_kP_{t,k}TP_{t,k},
\qquad
E_t=B-\mathcal P_t(B).
\tag{3}
\]

Expectation below is over uniform \(t\in[0,h)\). All constants are numerical.

## Reciprocal multiplier

Choose a real smooth odd function \(f\) which equals \(1/x\) for \(|x|\ge2\) and is smooth at zero. It can be chosen with \(f,f'\in L^2(\mathbb R)\). Cauchy–Schwarz and Plancherel give

\[
\|\widehat f\|_1
\le
\left(\int_{\mathbb R}(1+\xi^2)^{-1}\,d\xi\right)^{1/2}
\left(\int_{\mathbb R}(1+\xi^2)|\widehat f(\xi)|^2\,d\xi\right)^{1/2}
<\infty.
\tag{4}
\]

For \(0<\delta\le h/4\), set \(f_\delta(x)=\delta^{-1}f(x/\delta)\). Then

\[
f_\delta(x)=1/x\quad(|x|\ge2\delta),
\qquad
\|\widehat f_\delta\|_1=\delta^{-1}\|\widehat f\|_1.
\tag{5}
\]

The Fourier representation of the spectral multiplier is an integral of unitary conjugations:

\[
f_\delta(\operatorname{ad}A)(T)
=\frac1{2\pi}\int_{\mathbb R}
\widehat f_\delta(u)e^{iuA}Te^{-iuA}\,du.
\tag{6}
\]

It follows directly that

\[
\|f_\delta(\operatorname{ad}A)(T)\|_1
\le C\delta^{-1}\|T\|_1.
\tag{7}
\]

Pinching is contractive in trace norm: with finitely many nonzero spectral blocks, it is the average of conjugations by independent block phases. Hence \(\|I-\mathcal P_t\|_{1\to1}\le2\).

## Interior and collar

Let \(Q_t\) be the spectral projection onto eigenvalues of \(A\) at distance at least \(\delta\) from every bin boundary, and put \(b_t=\operatorname{rank}(1-Q_t)\). Each eigenvalue lies in the collar for a set of offsets of measure \(2\delta\). Therefore

\[
\mathbb E b_t=\frac{2n\delta}{h}.
\tag{8}
\]

Two interior eigenvalues in different bins differ by at least \(2\delta\). Entrywise in an eigenbasis of \(A\), this proves the exact identity

\[
Q_tE_tQ_t
=Q_t(I-\mathcal P_t)
f_\delta(\operatorname{ad}A)([A,B])Q_t.
\tag{9}
\]

Consequently,

\[
\|Q_tE_tQ_t\|_1\le CS/\delta,
\qquad
\operatorname{rank}(E_t-Q_tE_tQ_t)\le2b_t.
\tag{10}
\]

The second inequality follows by writing the difference as \((1-Q_t)E_t+Q_tE_t(1-Q_t)\). The singular-value min–max principle and the trace-norm counting bound now give

\[
\nu_a(E_t)\le2b_t+\nu_a(Q_tE_tQ_t)
\le2b_t+\frac{CS}{\delta a}.
\tag{11}
\]

Taking expectations first is essential:

\[
\boxed{
\mathbb E\nu_a(E_t)
\le\min\left\{n,\frac{4n\delta}{h}+\frac{CS}{\delta a}\right\},
\qquad0<\delta\le h/4.
}
\tag{12}
\]

Optimize \(\delta\) when the unconstrained optimizer is at most \(h/4\), and use the trivial bound \(n\) otherwise. With a changed numerical constant,

\[
\boxed{
\mathbb E\nu_a(E_t)
\le n\min\left\{1,C\sqrt{\frac{S}{nha}}\right\}.
}
\tag{13}
\]

If \(S=0\), \(A\) and \(B\) commute, so \(E_t=0\) for every offset; this also follows by letting \(\delta\downarrow0\) in (12).

## One offset for the whole profile

Tonelli and (13), using a separately optimized collar width at each dyadic threshold, yield

\[
\mathbb E J_\sigma(E_t)
\le n\sum_{s\ge0}
\min\{1,Cq\,2^{-s/2}\},
\qquad q=\sqrt{\frac{S}{nh\sigma}}.
\tag{14}
\]

For \(q\le1\), the geometric sum is at most \(Cq\). For \(q>1\), split at \(s=\lceil2\log_2(Cq)\rceil\); the initial part has \(O(1+\log q)\) terms and the tail is bounded. Thus

\[
\boxed{
\mathbb E J_\sigma(E_t)
\le Cn\log(1+q).
}
\tag{15}
\]

There exists a single offset \(t\) such that

\[
\boxed{
J_\sigma(B-\mathcal P_tB)
\le Cn\log\left(1+\sqrt{\frac{S}{nh\sigma}}\right).
}
\tag{16}
\]

The same offset controls the entire sum in (1). No union bound over scales is used. Equation (13) is an averaged tail bound; (16) alone is the claimed property of the selected offset.

## Simultaneous first pinch

Let \(B_1,\ldots,B_q\) be Hermitian, where \(q\ge1\), and define the tuple profile additively:

\[
S_*=\sum_{j=1}^q\|[A,B_j]\|_1,
\qquad
J_\sigma(E_1,\ldots,E_q)=\sum_{j=1}^qJ_\sigma(E_j).
\tag{16a}
\]

The pinching projections in (3) depend only on \(A\). Apply (15) to each \(B_j\), sum before choosing an offset, and use the concavity on \([0,\infty)\) of \(x\mapsto\log(1+\sqrt{x})\). This gives

\[
\boxed{
\mathbb E_tJ_\sigma(B_1-\mathcal P_tB_1,\ldots,B_q-\mathcal P_tB_q)
\le
Cqn\log\left(1+\sqrt{\frac{S_*}{qnh\sigma}}\right).
}
\tag{16b}
\]

There is therefore one offset satisfying the same bound without expectation. In particular, if \(S_*\le sn\), this offset satisfies

\[
\boxed{
J_\sigma(B_1-\mathcal P_tB_1,\ldots,B_q-\mathcal P_tB_q)
\le C_qn\log\left(1+\sqrt{\frac{s}{h\sigma}}\right).
}
\tag{16c}
\]

Take \(C_A\) to be the bin-mean matrix in (17) and \(C_j=\mathcal P_t(B_j)\). Then \([C_A,C_j]=0\) for every \(j\), \(\|A-C_A\|_{\rm op}\le h\), every individual trace is preserved, every individual operator norm contracts, and

\[
|C_A|_{\rm HS}^2+\sum_{j=1}^q|C_j|_{\rm HS}^2
\le |A|_{\rm HS}^2+\sum_{j=1}^q|B_j|_{\rm HS}^2.
\tag{16d}
\]

No commutation relation among the \(C_j\) is asserted. Formula (16c) is the simultaneous first-pinch estimate; an extension argument must separately control or restore those relations.

## Commuting center

For this offset, replace \(A\) on each nonempty bin by its eigenvalue mean:

\[
C_A=\sum_k
\frac{\operatorname{Tr}(P_{t,k}A)}{\operatorname{rank}P_{t,k}}P_{t,k},
\qquad
C_B=\mathcal P_t(B).
\tag{17}
\]

Then

\[
\boxed{
[C_A,C_B]=0,\quad
\|A-C_A\|_{\rm op}\le h,\quad
\operatorname{Tr}C_A=\operatorname{Tr}A,\quad
\operatorname{Tr}C_B=\operatorname{Tr}B.
}
\tag{18}
\]

Both maps are orthogonal projections for the Hilbert–Schmidt inner product, so

\[
|C_A|_{\rm HS}^2+|C_B|_{\rm HS}^2
\le |A|_{\rm HS}^2+|B|_{\rm HS}^2.
\tag{19}
\]

They also contract the respective operator norms. In particular a traceless source pair produces a traceless commuting center in the same operator-norm ball. The first residual has

\[
J_\sigma(A-C_A)
\le n\bigl(1+\lfloor\log_2(h/\sigma)\rfloor\bigr)_+,
\tag{20}
\]

where the right side is understood as zero for \(h<\sigma\). Combining (16) and (20) gives an explicit profile for both errors. Choosing \(h<\sigma\) makes the first error invisible to \(J_\sigma\).

## Operator cover from a profile

For completeness, the following elementary estimate converts (16) into an actual pair cover. The Hermitian matrices satisfying \(J_\tau(T)\le P\) admit an ordinary operator-norm \(2\tau\)-net with

\[
\log\mathcal N\le Cn(P+1).
\tag{21}
\]

To see this, discard the spectral part of operator norm below \(\tau\), and decompose the rest into dyadic spectral pieces \(T_s\). If \(r_s=\operatorname{rank}T_s\), then

\[
\|T_s\|_{\rm op}<2^{s+1}\tau,\qquad
\sum_s(s+1)r_s\le P.
\tag{22}
\]

A rank-at-most-\(r\) Hermitian operator ball of radius \(L\) has a \(\eta\)-net of cardinality at most \((CL/\eta)^{(2n+1)r}\), for \(\eta\le L\). Indeed write \(T=V\Lambda V^*\), cover the orthonormal \(n\times r\) frames in the rectangular operator norm by a volumetric net of size \((C/\zeta)^{2nr}\), and cover the real diagonal entries of \(\Lambda\) in the maximum norm. Choosing \(\zeta\) proportional to \(\eta/L\) proves the assertion.

Approximate \(T_s\) to accuracy \(c\tau/(s+1)^2\), with \(c\) chosen so that the errors sum to at most \(\tau\). The logarithm of the product of the covering numbers is at most \(Cn\sum_s(s+1)r_s\). The possible integer profiles in (22) number at most \(\exp(C(P+1))\): they are bounded by the number of integer partitions of integers at most \(\lfloor P\rfloor\), which in turn is bounded by the number of ordered compositions, at most \(2^{\lfloor P\rfloor+1}\). This proves (21), with no dependence on the largest allowed operator norm.

## Pair orbit entropy

Let \(\mathcal S(D,S_0)\) consist of traceless Hermitian pairs satisfying \(\max\{\|A\|_{\rm op},\|B\|_{\rm op}\}\le D\) and \(\|[A,B]\|_1\le S_0\). Use the maximum operator norm on pairs, modulo simultaneous \(SU(n)\) conjugation. For every \(\varepsilon>0\), take \(h=\tau=\varepsilon/16\). Equations (16)–(18) give a commuting center, an \(A\)-error at most \(h\), and a \(B\)-error with

\[
J_\tau(B-C_B)\le
Cn\log\left(1+C\sqrt{\frac{S_0}{n\varepsilon^2}}\right).
\tag{23}
\]

Simultaneously diagonalize the commuting center. Its two real diagonal vectors have entries in \([-D,D]\) and can be covered in the maximum norm with logarithmic cost at most \(2n\log(1+CD/\varepsilon)\). Conjugating the residual does not change its profile. Apply (21) to it in this same basis. The rounding error \(h\), diagonal-center mesh, and residual mesh can all be kept below total pair error \(\varepsilon\).

Therefore

\[
\boxed{
\log\mathcal N\bigl(\mathcal S(D,S_0)/SU(n),\varepsilon\bigr)
\le
Cn^2\left[1+\log\left(1+\frac{S_0}{n\varepsilon^2}\right)\right]
+Cn\log\left(1+\frac D\varepsilon\right).
}
\tag{24}
\]

One may retain the sharper square-root logarithm from (23); the additional \(Cn^2\) in (24) makes the displayed form convenient at small \(S_0\). If covering centers are required to belong to the source class, replace each nonempty covering ball's center by one source point and halve the construction's mesh; this changes only numerical constants.

In particular,

\[
\boxed{
\log\mathcal N
\le Cn^2+\frac{CnS_0}{\varepsilon^2}
+Cn\log\left(1+\frac D\varepsilon\right).
}
\tag{25}
\]

Thus \(S_0\le C_0n\), at a fixed positive mesh, gives the desired pair entropy \(C_{C_0}n^2+Cn\log(1+D)\). If a previous construction yields \(S_0\le C_\eta n+\eta P\), (25) retains a coefficient \(C\eta nP\), which can be made small by tuning \(\eta\).

These are pair statements. Repeated pinching of a larger tuple still requires control of its actual inherited curvature; (16) does not justify substituting a logarithmic curvature profile for the trace-norm input.
