# Four weak inertia directions in a small sector

## Statement

For a tuple \(X=(X_1,\ldots,X_9)\) of traceless Hermitian \(N\times N\) matrices, use the original trace norm and inertia operator \(\mathcal I_X=\sum_J\operatorname{ad}_{X_J}^2\) on the real space of traceless Hermitian matrices. Write \(\mathcal E_X(u)=\sum_J\|[X_J,u]\|_{\rm HS}^2\), order inertia eigenvalues increasingly, and put \(\|X\|^2=\sum_J\operatorname{Tr}X_J^2\).

Let \(g>0\), \(\varepsilon\ge0\), and \(K\ge1\). Assume

\[
\begin{gathered}
N\ge32768K,\qquad
\eta:=\frac{K\varepsilon}{g}\le2^{-100},\qquad
\lambda_4(\mathcal I_X)\le\varepsilon,\qquad
\lambda_5(\mathcal I_X)\ge g,\\
S_X=\text{the four-dimensional low spectral space},\qquad
\|u\|_{\rm op}\ge K^{-1/2}
\quad(u\in S_X,\ \|u\|_{\rm HS}=1).
\end{gathered}
\tag{1}
\]

There exist an integer \(k\), a rank-\(k\) orthogonal projector, and a tuple \(B\), block diagonal in its flag, with

\[
\boxed{\begin{gathered}
2\le k\le2132K,\qquad
B_J=\operatorname{diag}(D_J,A_J),\qquad
\dim D_J=k,\quad \dim A_J=N-k,\\
\|X-B\|^2\le37440K\varepsilon,\qquad
\mathcal I_A|_{\operatorname{Herm}_0(N-k)}> \frac g2 I,\\
\sum_J\|D_JT-TA_J\|_{\rm HS}^2>
\frac g2\|T\|_{\rm HS}^2
\quad(0\ne T:\mathbb C^{N-k}\to\mathbb C^k),\\
Y=X-B\text{ is cross-block},\qquad
\sum_J[B_J,Y_J]=0 .
\end{gathered}}
\tag{2}
\]

Here and below child inertia ignores scalar centers, so the child tuples need not themselves be traceless. The large child is irreducible. Write \(S_B\) for the four-dimensional low spectral space of \(B\). The final endpoint also satisfies

\[
\begin{gathered}
\lambda_4(\mathcal I_B)\le2\varepsilon<g/16,\qquad
\lambda_5(\mathcal I_B)>g/2,\\
S_B\subset
\{\operatorname{diag}(d,aI_{N-k}):d=d^*,\ \operatorname{Tr}d+(N-k)a=0\},\\
\operatorname{Comm}(B)=\operatorname{Comm}(D)\oplus\mathbb C,\qquad
\dim_{\mathbb C}\operatorname{Comm}(D)\le4 .
\end{gathered}
\tag{3}
\]

Thus every weak direction is confined to the small sector and the relative scalar. The small commutant may be noncommutative; in particular \(M_2(\mathbb C)\) is permitted. The result does not assert five abelian blocks, uniqueness of \(B\), or a smooth choice of its flag.

There is also a complete small-sector refinement. At squared distance at most \(67288K\varepsilon\), one can find a tuple with exact commutant either \(\mathbb C^5\) or \(\mathbb C\oplus M_2(\mathbb C)\), strong fifth inertia gap greater than \(g/2\), and true normality within its fixed representation type. Its unique large irreducible block still has complementary total rank at most \(2132K\). This alternative, proved in (31)–(42), retains the possible noncommutative multiplicity.

Two structural ingredients hold for an arbitrary weak-space dimension. They are proved first, with \(\ell\) denoting that dimension and \(k\) reserved for the eventual small-sector rank.

## Initial two-block cut

Suppose \(1\le\ell<N^2-1\) and

\[
\begin{gathered}
\lambda_\ell(\mathcal I_X)\le\varepsilon,\qquad
\lambda_{\ell+1}(\mathcal I_X)\ge g,\qquad
S_X=\operatorname{Ran}1_{[0,g)}(\mathcal I_X),\quad \dim S_X=\ell,\\
\|u\|_{\rm op}\ge K^{-1/2}
\quad(u\in S_X,\ \|u\|_{\rm HS}=1),\qquad
K\ge1,\quad K\varepsilon/g\le2^{-100}.
\end{gathered}
\tag{4}
\]

The first two-root construction is independent of \(\ell\). Choose a unit \(t\in S_X\) maximizing \(\operatorname{Tr}t^3\) on its unit sphere. Put \(a=\operatorname{Tr}t^3\ge0\), \(M=\|t\|_{\rm op}\), and \(q=t^2-at-I/N\). Cubic stationarity gives \(P_{S_X}(t^2)=at\). Since \(\mathcal I_X\) preserves \(S_X\), the residual is orthogonal to the identity and the entire low space, and

\[
\begin{gathered}
\mathcal E_X(q)
=\mathcal E_X(t^2)-a^2\mathcal E_X(t)
\le4M^2\varepsilon,\qquad
\|q\|_{\rm HS}^2\le4M^2\varepsilon/g,\\
\Delta=(a^2+4/N)^{1/2},\qquad
M<2\Delta,\qquad
\text{total squared two-root assignment error}\le64\varepsilon/g,\\
B_0\in\mathcal R_2,\qquad
\|X-B_0\|^2\le64K\varepsilon .
\end{gathered}
\tag{5}
\]

Here \(\mathcal R_2\) is the full locus of tuples commuting with some nonzero proper projector. For completeness, if \(M\ge2\Delta\), evaluation of the scalar polynomial at an eigenvalue of absolute value \(M\) gives \(\|q\|_{\rm HS}\ge7M^2/16\). The first line then forces \(M^2\le1024\varepsilon/(49g)<1/K\), contradicting concentration. Thus \(M<2\Delta\), and assigning each eigenvalue to its nearer polynomial root has total squared error at most \(4\|q\|_{\rm HS}^2/\Delta^2\). Both roots are occupied, since assignment to a single scalar would have squared error at least one. The rank-adapted calculation in [the one-weak rounding source, (9)--(12)](high-charge-one-weak-heat30.md#rank-adapted-rounding) gives a unit block-scalar gap at least \(1/(4\sqrt K)\), and opposite clusters are separated by at least half that gap. Summing the commutator energy over the cross entries gives the last line of (5). This uses the total assignment error, without multiplying a pointwise error by \(N\).

Take a nearest \(B\in\mathcal R_2\). For each proper rank, minimization over its compact Grassmannian and orthogonal block projection attains the distance; there are finitely many ranks. In a minimizing flag write \(B=\operatorname{diag}(A,C)\), with child ranks \(p\le q=N-p\), and \(Y=X-B\). Then

\[
\begin{gathered}
\rho^2:=\|Y\|^2\le64K\varepsilon,\qquad
Y\text{ cross-block},\qquad
\sum_J[B_J,Y_J]=0,\\
G:=\lambda_{\ell+1}(\mathcal I_B)
\ge(\sqrt g-2\rho)^2>g/2,\qquad
\lambda_\ell(\mathcal I_B)\le(\sqrt\varepsilon+2\rho)^2<G,\\
a_0:=1-\frac{32\rho^2}{G}\ge\frac34 .
\end{gathered}
\tag{6}
\]

The eigenvalue bounds are singular-value perturbation for the commutator map \(L_X\), using \(\|L_Y\|\le2\rho\). In particular \(B\) has exactly \(\ell\) eigenvalues below \(G\). No comparison of the minimizing flag with the preliminary cubic cut is used.

## Restricted min--max

Decompose the real color space into block-diagonal and cross-block summands. Let \(z_0\) be the unit relative scalar of this flag. The block-diagonal summand includes \(z_0\), and \(\mathcal I_Bz_0=0\). Define

\[
\begin{gathered}
\mathcal D_{\rm low}
=1_{[0,G)}(\mathcal I_B)(\text{block-diagonal summand}),\qquad
\mathcal C_{\rm low}
=1_{[0,G)}(\mathcal I_B)(\text{cross summand}),\\
a=\dim_{\mathbb R}\mathcal D_{\rm low}\ge1,\qquad
b=\dim_{\mathbb R}\mathcal C_{\rm low},\qquad
a+b=\ell,\qquad z_0\in\mathcal D_{\rm low}.
\end{gathered}
\tag{7}
\]

The repeated letter \(a\) now denotes this dimension, not the cubic coefficient in (5). Write \(\mathcal D_{\rm strong}\) and \(\mathcal C_{\rm strong}\) for the orthogonal complements of these low spaces in their respective parity summands. Their inertia is at least \(G\).

For block-diagonal \(d\) and cross-block \(c\), normality and Jacobi give

\[
\begin{aligned}
\mathcal E_X(d+c)
={}&\mathcal E_B(d)+\mathcal E_B(c)
+\mathcal E_Y(d)+\mathcal E_Y(c)+4\mathfrak m(d,c),\\
\mathfrak m(d,c)
:={}&\operatorname{Re}\sum_J
\langle[B_J,d],[Y_J,c]\rangle_{\rm HS}\\
={}&\operatorname{Re}\sum_J
\langle[B_J,c],[Y_J,d]\rangle_{\rm HS},\qquad
\mathfrak m(z_0,c)=0 .
\end{aligned}
\tag{8}
\]

This is the exact [normality identity](three-block-inertia-rounding26.md#normality-transfer). The two expressions for the same mixed sum permit different restrictions.

First restrict to \(\mathcal C_{\rm low}^{\perp}\). Its cross part is strongly gapped, and the first expression in (8) has absolute value at most \(2\rho\sqrt{\mathcal E_B(d)}\|c\|\). Spending half the cross energy gives

\[
\begin{gathered}
\mathcal E_X(d+c)\ge
a_0\mathcal E_B(d)+\frac12\mathcal E_B(c),
\qquad c\in\mathcal C_{\rm strong},\\
\dim(S_X\cap\mathcal C_{\rm low}^{\perp})\ge\ell-b=a .
\end{gathered}
\tag{9}
\]

On this intersection the Rayleigh quotient of the left side is at most \(\varepsilon\). Variational min--max says that the \(a\)-th eigenvalue of the lower form on the restricted space is at most \(\varepsilon\). Every strong diagonal or cross eigenvalue of that lower form is at least \(G/2>\varepsilon\). Its only remaining possibilities are the \(a\) diagonal low eigenvalues, multiplied by \(a_0\). Therefore all those eigenvalues are at most \(\varepsilon/a_0\).

Next restrict to \((\mathcal D_{\rm low}\cap z_0^\perp)^\perp\). Write \(d=d_0+d_{\rm s}\), where \(d_0\) is a multiple of \(z_0\) and \(d_{\rm s}\in\mathcal D_{\rm strong}\). The mixed sum on \(d_0\) vanishes. The second expression in (8) is at most \(2\rho\sqrt{\mathcal E_B(c)}\|d_{\rm s}\|\). Spending half the strong diagonal energy gives

\[
\begin{gathered}
\mathcal E_X(d+c)\ge
\frac12\mathcal E_B(d_{\rm s})+a_0\mathcal E_B(c),\\
\dim\bigl(S_X\cap(\mathcal D_{\rm low}\cap z_0^\perp)^\perp\bigr)
\ge\ell-(a-1)=b+1 .
\end{gathered}
\tag{10}
\]

The lower form has one central zero and \(b\) cross low eigenvalues; every other eigenvalue is at least \(G/2\). Min--max on this intersection therefore bounds every cross low eigenvalue by \(\varepsilon/a_0\). If \(b=0\), there is no cross eigenvalue to bound. The reasoning also applies when \(a=1\), so the second restriction removes no direction.

Both restrictions together prove the structural conclusion

\[
\boxed{\displaystyle
\lambda_\ell(\mathcal I_B)\le\frac{\varepsilon}{a_0}\le2\varepsilon .
}
\tag{11}
\]

Its constants are independent of \(\ell\). The conclusion does not assert a global form inequality \(\mathcal I_B\le2\mathcal I_X\); the mixed term between the two low parity spaces need not obey that stronger assertion.

## Concentration transfer

Let \(S_B\) be the full \(\ell\)-dimensional low space of \(B\), and take a unit \(w\in S_B\). Set \(t=\|w\|_{\rm op}\), \(e=\sqrt{2\varepsilon/g}\), and \(a_{\rm n}=2\rho/\sqrt g\). The commutator perturbation on this particular vector satisfies \(\|L_Yw\|\le2\rho t\). With \(P_X=P_{S_X}\) and \(Q_X=1-P_X\), (11) gives

\[
\begin{gathered}
\|Q_Xw\|_{\rm HS}\le e+a_{\rm n}t,\qquad
\|P_Xw\|_{\rm op}\le(1+a_{\rm n})t+e,\\
\|P_Xw\|_{\rm HS}
\le\sqrt K\,[(1+a_{\rm n})t+e],\\
1\le[\sqrt K(1+a_{\rm n})+a_{\rm n}]t+(\sqrt K+1)e .
\end{gathered}
\tag{12}
\]

The middle inequality is precisely the homogeneous concentration hypothesis on \(S_X\). Since \(a_{\rm n}\le16\sqrt\eta\) and \(K\ge1\), it follows that

\[
\boxed{\displaystyle
\min_{\substack{w\in S_B\\\|w\|_{\rm HS}=1}}\|w\|_{\rm op}
\ge
\frac{1-2\sqrt{2\eta}}{\sqrt K(1+32\sqrt\eta)}
>\frac1{2\sqrt K}.
}
\tag{13}
\]

For example, \(\eta\le2^{-12}\) already suffices for the last strict inequality. The transfer uses only \(K\varepsilon/g\) small. A norm perturbation independent of \(\|w\|_{\rm op}\) would lose an unnecessary factor \(K\).

Applying (13) to the relative scalar, whose squared operator norm is \(q/(Np)\le1/p\), gives

\[
p\le4K,\qquad q=N-p\ge N-4K .
\tag{14}
\]

There is also a direct kernel estimate that does not require (11). For any unit \(z\in\ker\mathcal I_B\), put \(t=\|z\|_{\rm op}\). Then \(\|Q_Xz\|\le a_{\rm n}t\) and \(\|P_Xz\|\le\sqrt K(1+a_{\rm n})t\). Orthogonality of these two projections gives

\[
\begin{gathered}
1\le[K(1+a_{\rm n})^2+a_{\rm n}^2]t^2,\\
p\le K(1+a_{\rm n})^2+a_{\rm n}^2
\le\frac{13}{8}K<2K
\qquad(\eta\le2^{-12}).
\end{gathered}
\tag{15}
\]

The theorem retains the weaker \(4K\) allowance in (14) for uniform bookkeeping. The kernel estimate and the full low-space transfer both hold for every weak dimension \(\ell\).

## Rectangular square-root estimate

Let \(A_J\) be Hermitian \(p\times p\) matrices, \(C_J\) Hermitian \(q\times q\) matrices, and \(T:\mathbb C^q\to\mathbb C^p\) have Hilbert--Schmidt norm one. Put

\[
\lambda_T=\sum_J\|A_JT-TC_J\|_{\rm HS}^2,\qquad
\mathcal M=\begin{pmatrix}0&T\\T^*&0\end{pmatrix},\qquad
|\mathcal M|=
\operatorname{diag}\bigl(\sqrt{TT^*},\sqrt{T^*T}\bigr).
\tag{16}
\]

For Hermitian \(R\), the entrywise formula in an eigenbasis of \(\mathcal M\) and the scalar inequality \(\bigl||x|-|y|\bigr|\le|x-y|\) give \(\|[R,|\mathcal M|]\|_{\rm HS}\le\|[R,\mathcal M]\|_{\rm HS}\). Apply this to \(R=\operatorname{diag}(A_J,C_J)\), and sum over \(J\). The result is

\[
\boxed{\displaystyle
\mathcal E_A(\sqrt{TT^*})+
\mathcal E_C(\sqrt{T^*T})\le2\lambda_T .
}
\tag{17}
\]

If the traceless inertia of the \(q\)-child is at least \(h>0\), then \(\|\sqrt{T^*T}\|_{\rm HS}^2=1\) and \((\operatorname{Tr}\sqrt{T^*T})^2\le\operatorname{rank}T\le p\). Centering that square root yields

\[
\boxed{\displaystyle
2\lambda_T\ge
h\left[1-\frac{(\operatorname{Tr}\sqrt{T^*T})^2}{q}\right]
\ge h\left(1-\frac pq\right).
}
\tag{18}
\]

This estimate applies to every normalized rectangular matrix, including a cross eigenmatrix. It has no factor \(p\) multiplying the cross energy. Scalar centers of the child tuples cause no change to the commutator proof.

## Four-dimensional case

Return to (1), and use the nearest two-block tuple from (6). The cross operator is complex-linear on \(\operatorname{Hom}(\mathbb C^q,\mathbb C^p)\), so each cross eigenvalue has even real multiplicity. There are exactly four low eigenvalues and at least the one central zero. Thus

\[
\begin{gathered}
b\in\{0,2\},\qquad
\lambda_4(\mathcal I_B)\le2\varepsilon,\qquad
\min_{\substack{w\in S_B\\\|w\|=1}}\|w\|_{\rm op}>
\frac1{2\sqrt K},\\
b=0:\quad r_p+r_q=3,\qquad
b=2:\quad r_p+r_q=1 .
\end{gathered}
\tag{19}
\]

Here \(r_p,r_q\) count child traceless eigenvalues below \(G\), with multiplicity and including zeros. Every such eigenvalue is at most \(2\varepsilon\), and the next child eigenvalue is at least \(G\). A rank-one child has an empty traceless space. All statements about a child are unchanged by subtracting its scalar center in each matrix and restoring it after rounding.

First suppose \(b=0\). The entire first cross summand is gapped by \(G\). Leave the rank-\(p\) child unchanged, and refine only the large child according to \(r_q\in\{0,1,2,3\}\). Its parameters are

\[
K_{\rm child}=4K,\qquad
\varepsilon_{\rm child}=2\varepsilon,\qquad
g_{\rm child}=G,\qquad
\frac{K_{\rm child}\varepsilon_{\rm child}}{G}\le16\eta .
\tag{20}
\]

Use respectively no cut, the [one-weak two-root cut](high-charge-one-weak-heat30.md#rank-adapted-rounding), the [concentrated two-plane cut](two-weak-charge-heat33.md#concentrated-plane-rounding), or the [three-plane four-block cut](three-weak-charge-heat35.md#canonical-four-block-endpoint). The largest size requirement is \(q\ge4096K_{\rm child}=16384K\), which follows from \(q\ge N-4K\) and (1). The strictest smallness requirement is \(16\eta\le2^{-80}\), also supplied by (1).

| Number \(r_q\) of large-child weak directions | Added squared displacement | Sum of new smaller ranks |
| --- | --- | --- |
| \(0\) | \(0\) | \(0\) |
| \(1\) | \(512K\varepsilon\) | At most \(128K\) |
| \(2\) | \(4608K\varepsilon\) | At most \(528K\) |
| \(3\) | \(37376K\varepsilon\) | At most \(2128K\) |

For \(r_q=1\), the two-root flag alone has displacement \(64K_{\rm child}\varepsilon_{\rm child}\) and smaller rank at most \(32K_{\rm child}\). Perturbation of the strong second eigenvalue gives the needed positive child base gap. For \(r_q=2,3\), the cited complete geometric results give constants \(576,132\) and \(4672,532\), respectively. Each refined child tuple has commutant \(\mathbb C^{r_q+1}\) and its first positive inertia eigenvalue exceeds \(G/2\). The \(r_q=0\) child already has gap at least \(G\).

Let \(C\) be the resulting full tuple and \(Z=C-B\). The displacement \(Z\) lies in the original large block and is orthogonal to \(Y=X-B\). Consequently

\[
\begin{gathered}
\|Z\|^2\le37376K\varepsilon,\qquad
\|X-C\|^2=\|Y\|^2+\|Z\|^2\le37440K\varepsilon,\\
\text{total rank outside the unique largest child of }C
\le4K+2128K=2132K<N/2 .
\end{gathered}
\tag{21}
\]

The large surviving child has traceless gap greater than \(g/4\), and its cross gap to each other refined child inside the original \(q\)-block also exceeds \(g/4\). The original cross gap from the \(p\)-block persists because

\[
\text{every original }p\text{-to-}q\text{ cross eigenvalue of }C
\ge(\sqrt G-2\|Z\|)^2>g/4 .
\tag{22}
\]

The estimate follows by perturbing the rectangular commutator map; the factor \(2\) is conservative. The numerical smallness in (1) verifies the strict last inequality. Thus, after grouping all the smaller children, \(C\) is a coarse two-block competitor with one large irreducible block and with every large-to-small cross direction gapped by more than \(g/4\). The weak directions remaining in the original small child have not been removed or assumed abelian.

## Exceptional cross pair

Suppose \(b=2\), with cross eigenvalue \(\lambda_{\rm c}\le2\varepsilon\). There is exactly one child weak direction. If it lay in the small child, then the large \(q\)-child would have traceless gap at least \(G\). The square-root estimate (18), with \(p/q<1/2\), would give

\[
2\varepsilon\ge\lambda_{\rm c}
\ge\frac G2\left(1-\frac pq\right)
>\frac G4>\frac g8,
\tag{23}
\]

contradicting (1). Therefore the small \(p\)-child is strongly gapped and the large \(q\)-child has exactly one weak direction.

Apply the one-weak cut to that large child with (20). It splits into ranks \(r\le128K\) and \(Q=q-r\). Let \(C_3\) be the resulting three-block tuple, retaining the original \(p\)-child. Orthogonality of the two displacements gives

\[
\begin{gathered}
p+r\le132K,\qquad
\|X-C_3\|^2\le576K\varepsilon,\qquad
Q=N-p-r,\\
\lambda_4(\mathcal I_{C_3})
\le(\sqrt\varepsilon+48\sqrt{K\varepsilon})^2
\le2401K\varepsilon<g/16,\\
\lambda_5(\mathcal I_{C_3})
\ge(\sqrt g-48\sqrt{K\varepsilon})^2>g/2 .
\end{gathered}
\tag{24}
\]

All three child traceless inertias exceed \(g/4\): this is already true of the unchanged \(p\)-child, and follows from the positive second inertia eigenvalue of the rounded \(q\)-child for its two pieces.

Suppose a cross eigenvalue \(\nu\) joining the large \(Q\)-child to either smaller child were below \(\lambda_5(\mathcal I_{C_3})\). It would then be at most \(\lambda_4(\mathcal I_{C_3})\). If the smaller rank is \(n\in\{p,r\}\), (1) gives \(n/Q<1/2\). Apply (18) using the large-child gap \(h>g/4\):

\[
\nu\ge\frac h2\left(1-\frac nQ\right)>\frac g{16}
>\lambda_4(\mathcal I_{C_3}),
\tag{25}
\]

a contradiction. Hence every large-to-small cross eigenvalue is at least \(\lambda_5(\mathcal I_{C_3})>g/2\). The child traceless eigenvalues are also at least this fifth threshold, because their lower bound \(g/4\) already exceeds the fourth eigenvalue. The two central zeros and the remaining low cross pair therefore lie entirely in the combined small sector and relative scalar. The pair between the two smaller blocks may have eigenvalue zero; no assertion excluding an \(M_2\) multiplicity is made.

Combining the ordinary and exceptional cases, there is a coarse competitor \(C=\operatorname{diag}(D^{(0)},A^{(0)})\) with

\[
\begin{gathered}
k:=\dim D^{(0)}\le2132K,\qquad N-k>N/2,\qquad
\|X-C\|^2\le37440K\varepsilon,\\
\text{large-child traceless gap}>g/4,\qquad
\text{coarse cross gap}>g/4 .
\end{gathered}
\tag{26}
\]

This competitor need not have a residual normal to its final coarse flag. That is supplied by a separate minimization.

## True normal endpoint

Fix the rank \(k\) of the competitor (26), and put \(h=g/16\). Minimize distance to \(X\) over pairs \((B,P)\) satisfying

\[
\begin{gathered}
P=P^*=P^2,\qquad \operatorname{rank}P=k,\qquad
[B_J,P]=0,\qquad B_J=B_J^*,\quad\operatorname{Tr}B_J=0,\\
\text{traceless inertia on }(1-P)\mathbb C^N\ge hI,\qquad
\text{cross inertia between }P\text{ and }1-P\ge hI .
\end{gathered}
\tag{27}
\]

This is a nonempty closed constrained set, since (26) belongs to it. The projector lies in a compact Grassmannian. A minimizing sequence of tuples can be restricted to a bounded ball about \(X\); convergence of such pairs preserves the commutation and both spectral constraints. Thus a minimizer exists.

Write \(R^2=37440K\varepsilon\). Its distance is at most \(R\), so singular-value perturbation from \(X\) gives

\[
\begin{gathered}
\lambda_4(\mathcal I_B)
\le(\sqrt\varepsilon+2R)^2
\le(1+2\sqrt{37440})^2K\varepsilon
\le2^{18}K\varepsilon<h,\\
\lambda_5(\mathcal I_B)
\ge(\sqrt g-2R)^2>g/2 .
\end{gathered}
\tag{28}
\]

Every eigenvalue of each constrained summand in (27) is at least \(h\). The full inertia has no eigenvalue between its fourth and fifth eigenvalues, so those constrained eigenvalues must actually be at least \(\lambda_5(\mathcal I_B)>g/2\). Both inequalities in (27) are therefore strictly inactive at the minimizer.

Arbitrary sufficiently small block-diagonal tuple variations and flag conjugations are now admissible. The former are all orthogonal to the minimizing residual, and the latter have zero first variation. With \(Y=X-B\), these facts give

\[
Y\text{ is cross-block},\qquad
\sum_J[B_J,Y_J]=0 .
\tag{29}
\]

The total trace constraint causes no leftover scalar residual, because both \(X\) and \(B\) are traceless. This proves the distance, gap, and true normality claims in (2). No uniqueness theorem or regular choice of the minimizing pair has been used.

The large child has scalar commutant, and the positive cross gap excludes intertwiners between it and the small child. Therefore

\[
\operatorname{Comm}(B)=\operatorname{Comm}(D)\oplus\mathbb C,\qquad
\dim_{\mathbb C}\operatorname{Comm}(B)
=1+\dim_{\mathbb R}\ker\mathcal I_B\le5 .
\tag{30}
\]

The constrained summands have no weak eigenvalues, so all four low eigenvalues belong to the complementary block-diagonal subspace where the large block is scalar. That subspace has real dimension \(k^2\), forcing \(k\ge2\). The sharper weak-eigenvalue bound asserted in (3) follows next.

## Small-sector energy

The normal coarse endpoint has its entire cross inertia above \(g/2\). Apply the first mixed estimate in (8) to its actual residual \(Y=X-B\), retaining half of the cross energy. Under (1), its coefficient \(1-32\|Y\|^2/(g/2)\) is at least \(3/4\). Consequently

\[
\begin{gathered}
\mathcal E_X(d+c)\ge
\frac34\mathcal E_B(d)+\frac12\mathcal E_B(c)
\ge\frac12\mathcal E_B(d+c),\\
\lambda_4(\mathcal I_B)\le2\varepsilon,\qquad
\lambda_3(\mathcal I_D)\le2\varepsilon,\\
\lambda_4(\mathcal I_D)\ge\lambda_5(\mathcal I_B)>g/2
\quad\text{if }k\ge3 .
\end{gathered}
\tag{31}
\]

Indeed the large and cross summands have no low eigenvalue, and the remaining diagonal spectrum is the relative zero together with the small-child traceless spectrum. This proves (3). It also avoids using the weaker \(O(K\varepsilon)\) perturbation estimate as an input for the small-child refinement.

If \(k=2\), its traceless space has dimension three, so a fourth child eigenvalue is not defined. This case will be handled directly after the following lemma.

## Three weak directions without concentration

Let \(Z\) be a Hermitian tuple of size \(n\ge3\), with arbitrary scalar centers, and suppose

\[
\begin{gathered}
\lambda_3(\mathcal I_Z)\le u,\qquad
\lambda_4(\mathcal I_Z)\ge h>0,\qquad
\frac{nu}{h}\le2^{-40},\qquad u\ge0 .
\end{gathered}
\tag{32}
\]

There is a tuple \(Z'\) with squared displacement at most \(7nu\), positive fourth gap greater than \(h/2\), and exact commutant either \(\mathbb C^4\) or \(M_2(\mathbb C)\). No operator-norm concentration assumption is required.

Subtract the centers and choose a cubic maximizer on the full three-dimensional low space. Its quadratic residual is orthogonal to that whole space, as in (5), and the exact identity there gives \(\|q\|_{\rm HS}\le2M\sqrt{u/h}\). As in [the cubic stationary cut](three-block-inertia-rounding26.md#cubic-stationary-cut), the alternative \(M\ge2\Delta\ge4/\sqrt n\) would force \(nu/h\ge49/64\), a contradiction. Thus \(M<2\Delta\), and the pointwise root error is at most \(8\sqrt{u/h}\), while the root separation is at least \(2/\sqrt n\). The condition \(nu/h\le2^{-40}\) guarantees separated occupied root clusters. Their cross displacement is at most \(4u/\Delta^2\le nu\). No step in that first cut uses that the low space has dimension two.

Take a nearest two-block tuple \(B_2\) to \(Z\). Its residual is truly normal. Singular-value perturbation and the restricted min--max argument (8)–(11), which needs normality and a separated cluster but no concentration, give

\[
\begin{gathered}
\|Z-B_2\|^2\le nu,\qquad
G:=\lambda_4(\mathcal I_{B_2})>h/2,\qquad
\lambda_3(\mathcal I_{B_2})\le2u,\\
\text{cross low dimension }b\in\{0,2\}.
\end{gathered}
\tag{33}
\]

If \(b=0\), there are two child weak directions. If both lie in one child, the ordinary [three-block rounding theorem](three-block-inertia-rounding26.md#statement) applied with energy \(2u\) and gap \(G\) adds squared distance at most \(6nu\). If one lies in each child, the ordinary [one-weak two-block cut](one-weak-inertia-heat25.md#spectral-rounding) adds at most \(2nu\) in total. Their smallness conditions follow from \(n(2u)/G\le4nu/h\). Each correction is block diagonal in the first flag, hence orthogonal to the first residual. The resulting tuple admits four commuting nonzero orthogonal projectors and has total squared distance at most \(7nu\). Perturbation of the fourth eigenvalue gives a gap greater than \(h/2\), so its commutant is exactly \(\mathbb C^4\).

It remains to treat \(b=2\). The two cross directions and the central zero exhaust the low space, so both child traceless inertias are at least \(G\). Let their ranks be \(p\le q\), let \(T:\mathbb C^q\to\mathbb C^p\) be a cross eigenmatrix of norm one, and put \(\lambda_{\rm c}\le2u\), \(r=\lambda_{\rm c}/G\), and \(z=\|T\|_{\rm op}\). The elementary squared-density estimate gives

\[
\begin{gathered}
\left\|T^*T-\frac1qI_q\right\|_{\rm HS}
\le2z\sqrt r,\qquad
z\le q^{-1/2}+2\sqrt r,\qquad
qr\le4nu/h,\\
p<q\ \Longrightarrow\
1\le2\sqrt{qr}+4qr ,
\quad\text{a contradiction}.
\end{gathered}
\tag{34}
\]

To verify the first inequality, write \(F_J=A_JT-TC_J\), so \([C_J,T^*T]=T^*F_J-F_J^*T\), and apply the \(q\)-child gap to the centered density. Its maximal eigenvalue gives \(z^2-1/q\le2z\sqrt r\), proving the second inequality. If \(p<q\), the density has a zero eigenvalue, so its operator-norm deviation from \(I_q/q\) is at least \(1/q\); this gives the last line. The smallness in (32) makes its right side less than one.

Thus \(p=q=d\) and \(n=2d\). The same estimate now gives a lower bound for every singular value:

\[
\sigma_{\min}(T)^2
\ge\frac1d-2z\sqrt r
\ge\frac{1-2\sqrt{dr}-4dr}{d}
\ge\frac1{2d}.
\tag{35}
\]

Write \(T=UP\) with \(U\) unitary and \(P>0\). The Hermitian matrix \(\mathcal M\) from (16) is invertible, and \(\operatorname{sign}(\mathcal M)=\left(\begin{smallmatrix}0&U\\U^*&0\end{smallmatrix}\right)\). For eigenvalues of \(\mathcal M\), the divided differences of the sign function have absolute value at most \(\sigma_{\min}(T)^{-1}\). The same entrywise commutator calculation as in (17) therefore proves

\[
\sum_J\|A_JU-UC_J\|_{\rm HS}^2
\le\sigma_{\min}(T)^{-2}\lambda_{\rm c}
\le2d\lambda_{\rm c}.
\tag{36}
\]

Set \(\overline A_J=(A_J+UC_JU^*)/2\), and replace the two children by \(\overline A_J\) and \(U^*\overline A_JU\). The two children are now unitarily identical, their centers preserve the total trace, and

\[
\begin{gathered}
\text{squared matching displacement}
=\frac12\sum_J\|A_JU-UC_J\|_{\rm HS}^2
\le d\lambda_{\rm c}\le nu,\\
\|Z-Z'\|^2\le2nu,\qquad
\lambda_4(\mathcal I_{Z'})
\ge(\sqrt h-2\sqrt{7nu})^2>h/2,\qquad
\operatorname{Comm}(Z')=M_2(\mathbb C).
\end{gathered}
\tag{37}
\]

The matching displacement is block diagonal and hence orthogonal to the first residual. The identical children supply an \(M_2\) commutant, while the fourth positive gap bounds the full commutant dimension by four. This proves exact equality and completes the lemma. Neither branch asserts a normal residual at its final refined tuple.

## Complete small-sector refinement

Apply the lemma to the child \(D\) of the normal coarse endpoint, using \(n=k\), \(u=2\varepsilon\), and \(h=g/2\). For \(k\ge3\), (31) verifies its spectral assumptions, and

\[
\frac{k(2\varepsilon)}{g/2}
\le8528\eta<2^{-40},\qquad
\|D-D'\|^2\le14k\varepsilon\le29848K\varepsilon .
\tag{38}
\]

If \(k=2\), the color trace identity \(\operatorname{Tr}_{\rm ad}\mathcal I_D=2k\sum_J\|D_J-(\operatorname{Tr}D_J/k)I_k\|_{\rm HS}^2\), together with \(\lambda_3(\mathcal I_D)\le2\varepsilon\), gives squared distance at most \(3\varepsilon/2\) to the scalar tuple. That tuple has commutant \(M_2\), and the bound in (38) remains valid. Thus no undefined fourth child eigenvalue is used.

Leave the large child \(A\) unchanged and put \(C=\operatorname{diag}(D',A)\). The new small-child displacement is orthogonal to the earlier coarse cross residual. Therefore

\[
\begin{gathered}
\|X-C\|^2\le
37440K\varepsilon+29848K\varepsilon
=67288K\varepsilon,\\
\lambda_5(\mathcal I_C)
\ge(\sqrt g-2\sqrt{67288K\varepsilon})^2>g/2,\\
\operatorname{Comm}(C)\simeq
\mathbb C^5\quad\text{or}\quad
\mathbb C\oplus M_2(\mathbb C).
\end{gathered}
\tag{39}
\]

The indicated algebra of dimension five is contained in the full commutant. The positive fifth inertia eigenvalue bounds that full dimension by five, so equality follows. In the abelian case there are five inequivalent irreducible blocks, with total rank outside the large one equal to \(k\). In the noncommutative case \(k=2d\), the small tuple consists of two equivalent irreducible \(d\)-dimensional children, and the large child is inequivalent to them. This is an exact-commutant competitor; refinement alone has not preserved its full orbit normality.

## Nearest endpoint of the final type

Fix the actual representation type and block ranks of the competitor in (39). Up to a fixed unitary, its coefficient algebra is one of

\[
\begin{gathered}
\mathscr A_\sigma=
M_{n_0}(\mathbb C)\oplus M_{n_1}(\mathbb C)\oplus\cdots\oplus
M_{n_4}(\mathbb C),
\qquad n_0=N-k>N/2,\quad \sum_{j=1}^4n_j=k,\\
\text{or}\qquad
\mathscr A_\sigma=
M_{N-2d}(\mathbb C)\oplus
\bigl(I_2\otimes M_d(\mathbb C)\bigr),
\qquad 2d=k .
\end{gathered}
\tag{40}
\]

Minimize distance from \(X\) over all tuples in unitary conjugates of the Hermitian part of this algebra, retaining the original total trace constraint. For a fixed unitary the minimizer is the orthogonal conditional expectation of \(X\) onto that algebra. Compactness of \(U(N)\) and continuity of this expectation give a global minimizer \(\widehat B\) within the fixed type locus. Its distance is no larger than that of \(C\).

The commutant of \(\widehat B\) contains the chosen conjugate of \(\mathscr A_\sigma'\), which has dimension five. Singular-value perturbation gives \(\lambda_5(\mathcal I_{\widehat B})>g/2\), so the full commutant is exactly \(\mathscr A_\sigma'\). Thus the minimizer has the stated exact type, not a degeneration with additional commuting directions.

Let \(\widehat Y=X-\widehat B\), and let \(\mathbb E_{\mathscr A_\sigma^U}\) denote conditional expectation onto the minimizing coefficient algebra. Block-parameter and unitary-orbit variations respectively give

\[
\mathbb E_{\mathscr A_\sigma^U}(\widehat Y_J)=0
\quad\text{for every }J,\qquad
\sum_J[\widehat B_J,\widehat Y_J]=0 .
\tag{41}
\]

The identity component of the first equality vanishes because \(\widehat Y_J\) is traceless. These are true first-variation normality conditions for the fixed representation type. In the noncommutative case the small diagonal condition is zero partial trace over the multiplicity factor; it is not the stronger condition that every small diagonal block vanish separately.

The complete conclusion is

\[
\boxed{\begin{gathered}
\|X-\widehat B\|^2\le67288K\varepsilon,\qquad
\lambda_5(\mathcal I_{\widehat B})>g/2,\\
\operatorname{Comm}(\widehat B)\simeq
\mathbb C^5\ \text{or}\ \mathbb C\oplus M_2(\mathbb C),\\
\text{one irreducible block has rank }N-k>N/2,\qquad
2\le k\le2132K,\\
\widehat Y\text{ obeys both normality conditions in (41).}
\end{gathered}}
\tag{42}
\]

Existence and these identities do not assert uniqueness, a smooth dependence on \(X\), or a canonical tubular neighborhood.

## Scope

The restricted min--max, operator-norm-weighted concentration transfer, and direct kernel estimate hold for every separated weak dimension \(\ell\) under their stated hypotheses. The square-root rectangular estimate is valid without a smallness assumption. The three-weak lemma without concentration has its own \(nu/h\) hypothesis. The finite concentrated refinement and explicit constants \(37440\), \(67288\), and \(2132\) were proved here only for four weak directions.

The coarse small commutant has dimension at most four. The completed refinement gives the precise alternative \(\mathbb C^5\) or \(\mathbb C\oplus M_2\), retaining the possible noncommutative multiplicity. A universal five-abelian-block classification would be false. No canonical smooth tube or unique nearest endpoint is asserted. The statement is geometric. It supplies no charge-transfer isometry, heat comparison, actual Gibbs-region weight, or conclusion about the leading rank defect and the prescribed planar, mass-removal, and low-temperature limits.

## Provenance

The complete entry and problem were reread for continuation 36. The author and the same existing focused reviewer developed and checked the restricted min--max and weighted concentration arguments, the reviewer supplied the square-root rectangular estimate, and root recognized and independently checked the dimension-independent form of the restriction argument. All three checked the four-dimensional case division and numerical bookkeeping. The author proposed the constrained-nearest endpoint, which root and the reviewer separately checked including compactness and the strict inactivity of its gap constraints. Root then proposed the three-weak completion without concentration; the author and reviewer checked the rectangular rank, polar matching, low-rank exception, and all refinement constants. The same focused reviewer then freshly read and verified all 42 numbered displays, every unnumbered formula, all proof and scope prose, and the operative geometric inputs in the sole [four-weak-small-sector-rounding-review36.md](four-weak-small-sector-rounding-review36.md). The author and root separately read the complete proof, and the author also read the complete sole review. This records shared development followed by full-source review, without claiming blind independent discovery.
