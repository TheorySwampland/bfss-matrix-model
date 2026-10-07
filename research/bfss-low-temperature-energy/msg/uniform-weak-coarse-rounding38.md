# Uniform coarse rounding of the weak inertia space

## Statement

Use the original trace-orthonormal coordinates on traceless Hermitian \(N\times N\) matrices. For a nine-matrix tuple \(X\), put \(\|X\|^2=\sum_J\operatorname{Tr}X_J^2\), \(L_Xu=(i[u,X_J])_J\), \(\mathcal I_X=L_X^*L_X\), and \(\mathcal E_X(u)=\sum_J\|[X_J,u]\|_{\rm HS}^2\). Order inertia eigenvalues increasingly on the real traceless Hermitian color space.

Let \(K\ge1\), \(g>0\), \(\varepsilon\ge0\), and \(1\le\ell<N^2-1\). Assume

\[
\begin{gathered}
N\ge128K,\qquad
\eta:=\frac{K\varepsilon}{g}\le2^{-120},\\
\lambda_\ell(\mathcal I_X)\le\varepsilon,\qquad
\lambda_{\ell+1}(\mathcal I_X)\ge g,\\
S_X=\operatorname{Ran}1_{[0,g)}(\mathcal I_X),\qquad
\|u\|_{\rm op}\ge K^{-1/2}
\quad(u\in S_X,\ \|u\|_{\rm HS}=1).
\end{gathered}
\tag{1}
\]

Then, after a unitary change of coordinates, there is a tuple \(B=\operatorname{diag}(D,A)\), with small rank \(k\) and large rank \(Q=N-k\), such that

\[
\boxed{\begin{gathered}
\lceil\sqrt\ell\rceil\le k<2K,\qquad
Q=N-k,\qquad \ell<4K^2,\\
\|X-B\|^2\le\frac{2kQ}{N}\,\varepsilon\le4K\varepsilon,\\
\lambda_\ell(\mathcal I_B)\le2\varepsilon,\qquad
\lambda_{\ell+1}(\mathcal I_B)>g/2,\\
\mathcal I_A|_{\operatorname{Herm}_0(Q)}
\ge\lambda_{\ell+1}(\mathcal I_B)I,\\
\sum_J\|D_JT-TA_J\|_{\rm HS}^2
\ge\lambda_{\ell+1}(\mathcal I_B)\|T\|_{\rm HS}^2
\quad(T:\mathbb C^Q\to\mathbb C^k),\\
Y=X-B\text{ is cross-block},\qquad
\sum_J[B_J,Y_J]=0 .
\end{gathered}}
\tag{2}
\]

All \(\ell\) weak directions lie in the small sector and its relative scalar. More precisely, with \(S_B\) the \(\ell\)-dimensional low spectral space of \(B\),

\[
\begin{gathered}
S_B\subset
\{\operatorname{diag}(d,aI_Q):
d=d^*,\ \operatorname{Tr}d+Qa=0\},\\
\#\{\text{traceless eigenvalues of }\mathcal I_D
\text{ below }g/2\}=\ell-1,\\
\operatorname{Comm}(B)=\operatorname{Comm}(D)\oplus\mathbb C,\qquad
\dim_{\mathbb C}\operatorname{Comm}(D)\le\ell .
\end{gathered}
\tag{3}
\]

The child tuples retain their scalar centers, which do not affect their internal inertia. The assumptions and constants are independent of \(\ell\). This extends the coarse conclusion of [the fixed-dimension result](fixed-weak-coarse-rounding37.md#statement), with a different sufficient smallness condition and without its exponentially growing size requirement.

## Closest tuple for a fixed flag type

Fix positive block ranks \(p_1,\ldots,p_s,Q\) summing to \(N\), where \(s\) counts the designated small blocks. Write \(k=\sum_{i=1}^s p_i=N-Q\). The initial case \(s=0\), \(k=0\), has one block of rank \(N\).

Minimize the distance from the original \(X\) over all tuples preserving an orthogonal flag of these ranks. For each flag with projectors \(P_i\), the closest coefficient tuple is its orthogonal block projection. The space of flags is compact, so a global minimizer exists. In a minimizing flag write

\[
\begin{gathered}
B=\operatorname{diag}(F_1,\ldots,F_s,C),\qquad
B_J=\sum_iP_iX_JP_i,\qquad
Y=X-B,\qquad \rho=\|Y\|,\\
P_iY_JP_i=0,\qquad
\sum_J[B_J,Y_J]=0 .
\end{gathered}
\tag{4}
\]

The sum in the block projection includes the large block. The trace of \(B_J\) equals that of \(X_J\). The last identity follows by differentiating the squared distance along arbitrary simultaneous flag conjugations. Thus the residual is off-diagonal in the complete flag and normal to its unitary orbit.

Each later minimization will again be against the original \(X\), over its new fixed rank list. Its orientation and coefficients may change. This restores exactly the normality in (4) after every refinement.

## Perturbation and rank bound

For any tuple \(B\), the commutator perturbation satisfies \(\|L_X-L_B\|\le2\|X-B\|\). In particular, whenever \(\rho^2\le516K\varepsilon\), the positive-difference singular-value estimate gives

\[
\begin{gathered}
G:=\lambda_{\ell+1}(\mathcal I_B)
\ge(\sqrt g-2\rho)^2>g/2,\\
\lambda_\ell(\mathcal I_B)
\le(\sqrt\varepsilon+2\rho)^2
\le2209K\varepsilon<g/16 .
\end{gathered}
\tag{5}
\]

Indeed \(2\sqrt{516}<46\), \(K\ge1\), and (1) imply these inequalities, including positivity before squaring. Thus precisely \(\ell\) eigenvalues of \(B\) lie below \(G\).

There is also a rank estimate that needs no normality of the residual and no spectral gap of \(B\). Suppose \(z\in\ker\mathcal I_B\) is a unit traceless Hermitian matrix, put \(t=\|z\|_{\rm op}\), and set \(a=2\rho/\sqrt g\). The original strong gap, the bound \(\|L_Yz\|\le2\rho t\), and concentration on \(S_X\) give

\[
\begin{gathered}
\|(1-P_{S_X})z\|\le at,\qquad
\|P_{S_X}z\|_{\rm op}\le(1+a)t,\\
\|P_{S_X}z\|\le\sqrt K(1+a)t,\qquad
1\le\bigl[K(1+a)^2+a^2\bigr]t^2 .
\end{gathered}
\tag{6}
\]

If \(B\) preserves a rank-\(k\) projector \(P\), where \(0<k\le N/2\), apply this to its unit relative scalar. Its squared operator norm is \((N-k)/(Nk)\le1/k\). Consequently

\[
\begin{gathered}
\rho^2\le516K\varepsilon
\quad\Longrightarrow\quad
a\le2\sqrt{516\eta}\le\frac14,\\
k\le K(1+a)^2+a^2
\le\frac{13}{8}K<2K .
\end{gathered}
\tag{7}
\]

This bound will apply to the union of all designated small blocks, before the sharper normal-radius estimate is used.

## Radius reset at a normal flag

Let \(B\) and \(Y\) satisfy (4). For any unit traceless Hermitian \(z\) commuting with all \(B_J\), Jacobi and orbit normality give

\[
\begin{gathered}
\mathcal I_Xz=\mathcal I_Yz,\qquad
\mathcal E_X(z)=\mathcal E_Y(z),\\
\sum_J[B_J,[Y_J,z]]
=[\sum_J[B_J,Y_J],z]
+\sum_J[Y_J,[B_J,z]]=0 .
\end{gathered}
\tag{8}
\]

The original spectrum in (1) implies \(\mathcal I_X\le\varepsilon I+\mathcal I_X^2/g\). Since \(\|\mathcal I_Y\|\le4\rho^2\), putting \(E_z=\mathcal E_X(z)\) yields

\[
\begin{gathered}
E_z\le\varepsilon+\frac1g\|\mathcal I_Xz\|^2
=\varepsilon+\frac1g\|\mathcal I_Yz\|^2
\le\varepsilon+\frac{4\rho^2}{g}E_z,\\
\rho^2\le g/8\quad\Longrightarrow\quad E_z\le2\varepsilon .
\end{gathered}
\tag{9}
\]

For a designated small block of rank \(p_i\), use

\[
\begin{gathered}
z_i=\sqrt{\frac{N-p_i}{Np_i}}\,P_i
-\sqrt{\frac{p_i}{N(N-p_i)}}\,(1-P_i),\\
w_i:=\sum_J
\|P_iY_J(1-P_i)+(1-P_i)Y_JP_i\|_{\rm HS}^2,\qquad
\mathcal E_X(z_i)=\frac{N}{p_i(N-p_i)}\,w_i .
\end{gathered}
\tag{10}
\]

Here \(w_i\) is the full Hilbert--Schmidt squared norm of the residual entries incident to that block. Summing over the small blocks counts every small-to-large pair once and every small-to-small pair twice. The residual has no entries internal to a flag block. Therefore

\[
\boxed{\begin{gathered}
\rho^2\le g/8
\quad\Longrightarrow\quad
w_i\le\frac{2p_i(N-p_i)}N\,\varepsilon\le2p_i\varepsilon,\\
\rho^2\le\sum_{i=1}^s w_i\le2k\varepsilon .
\end{gathered}}
\tag{11}
\]

If \(s=0\), (4) has \(B=X\), so the last inequality holds with both sides zero. For a new flag whose crude squared distance is at most \(516K\varepsilon\) and whose union rank is at most \(N/2\), (7) and (11) reset the bounds to \(k<2K\) and \(\rho^2\le4K\varepsilon\). The radius inequalities are non-strict, including when \(\varepsilon=0\).

## Transfer to the diagonal low space

Assume a closest flag tuple satisfies \(k<2K\) and \(\rho^2\le4K\varepsilon\). Its sharper perturbation bounds are

\[
\begin{gathered}
G=\lambda_{\ell+1}(\mathcal I_B)
\ge(\sqrt g-4\sqrt{K\varepsilon})^2>g/2,\\
\lambda_\ell(\mathcal I_B)\le25K\varepsilon<g/16 .
\end{gathered}
\tag{12}
\]

Decompose the real traceless color space into the block-diagonal summand \(\mathcal D\) and the off-diagonal summand \(\mathcal C\) for the complete flag. Both are invariant under \(\mathcal I_B\). Denote their spectral subspaces below \(G\) by \(\mathcal D_{\rm low}\) and \(\mathcal C_{\rm low}\), with dimensions \(a\) and \(b\), respectively, so \(a+b=\ell\). Write \(\mathcal C_{\rm strong}\) for the complement of \(\mathcal C_{\rm low}\) in \(\mathcal C\).

For \(d\in\mathcal D\) and \(c\in\mathcal C\), orbit normality gives equality of the two mixed sums

\[
\begin{gathered}
\mathfrak m(d,c)
=\operatorname{Re}\langle L_Bd,L_Yc\rangle
=\operatorname{Re}\langle L_Bc,L_Yd\rangle,\qquad
\mathfrak n(c)=\operatorname{Re}\langle L_Bc,L_Yc\rangle,\\
\mathcal E_X(d+c)
=\mathcal E_B(d)+\mathcal E_B(c)
+\mathcal E_Y(d+c)+4\mathfrak m(d,c)+2\mathfrak n(c).
\end{gathered}
\tag{13}
\]

The equality of the mixed sums follows from Jacobi and \(\sum_J[B_J,Y_J]=0\). The other diagonal mixed term vanishes because \(L_Bd\) is block diagonal and \(L_Yd\) is off-diagonal. For more than two blocks, the term \(\mathfrak n(c)\) can be nonzero, and the two parts of \(L_Y(d+c)\) need not be orthogonal; both features are retained in (13).

For \(c\in\mathcal C_{\rm strong}\), its inertia is at least \(G\), and

\[
\begin{gathered}
|\mathfrak m(d,c)|\le2\rho\sqrt{\mathcal E_B(d)}\,\|c\|,\qquad
|\mathfrak n(c)|\le2\rho\sqrt{\mathcal E_B(c)}\,\|c\|,\\
4|\mathfrak m(d,c)|
\le\frac{64\rho^2}{G}\mathcal E_B(d)
+\frac14\mathcal E_B(c),\qquad
2|\mathfrak n(c)|
\le\frac{4\rho}{\sqrt G}\mathcal E_B(c),\\
\mathcal E_X(d+c)
\ge\left(1-\frac{64\rho^2}{G}\right)\mathcal E_B(d)
+\left(\frac34-\frac{4\rho}{\sqrt G}\right)\mathcal E_B(c)
\ge\frac34\mathcal E_B(d)+\frac12\mathcal E_B(c).
\end{gathered}
\tag{14}
\]

The last inequality uses \(\rho^2/G\le8\eta\). The positive term \(\mathcal E_Y(d+c)\) was retained until it could be discarded as a whole.

The intersection \(S_X\cap(\mathcal D\oplus\mathcal C_{\rm strong})\) has dimension at least \(\ell-b=a\). Every strong eigenvalue of the lower form in (14) is at least \(G/2>\varepsilon\). Restricted min--max therefore bounds all \(a\) diagonal low eigenvalues by

\[
\lambda_{\max}
\bigl(\mathcal I_B|_{\mathcal D_{\rm low}}\bigr)
\le\frac43\varepsilon\le2\varepsilon .
\tag{15}
\]

When \(a=0\), this is an empty assertion. No sharpened estimate on the off-diagonal low eigenvalues is needed.

For a unit \(v\in\mathcal D_{\rm low}\), set \(t=\|v\|_{\rm op}\), \(e=\sqrt{2\varepsilon/g}\), and \(a_{\rm n}=2\rho/\sqrt g\le4\sqrt\eta\). The vector-dependent perturbation bound and the original concentration imply

\[
\begin{gathered}
\|(1-P_{S_X})v\|\le e+a_{\rm n}t,\qquad
\|P_{S_X}v\|\le
\sqrt K\bigl[(1+a_{\rm n})t+e\bigr],\\
1\le[\sqrt K(1+a_{\rm n})+a_{\rm n}]t
+(\sqrt K+1)e,\\
t\ge
\frac{1-2\sqrt{2\eta}}{\sqrt K(1+8\sqrt\eta)}
>\frac1{2\sqrt K}.
\end{gathered}
\tag{16}
\]

In particular the low traceless space of the large child inherits concentration with parameter \(4K\), directly from the original \(X\).

## Two-block primitive

We use the dimension-independent first-cut result in [the four-weak source, (4)--(15)](four-weak-small-sector-rounding36.md#initial-two-block-cut). If a tuple \(Z\) of size \(n\) has \(r\ge1\) low inertia eigenvalues at most \(\varepsilon_0\), a next eigenvalue at least \(g_0>0\), and operator-norm concentration \(K_0^{-1/2}\) on its entire low space, then

\[
\begin{gathered}
K_0\ge1,\qquad K_0\varepsilon_0/g_0\le2^{-100}\\
\Longrightarrow\quad
Z_1=\operatorname{diag}(F,C_1),\qquad
1\le p:=\dim F\le n-p,\qquad
p\le4K_0,\qquad
\|Z-Z_1\|^2\le64K_0\varepsilon_0 .
\end{gathered}
\tag{17}
\]

The proof chooses a unit maximizer \(t\) of \(\operatorname{Tr}t^3\) on the low sphere. Cubic stationarity makes \(t^2-at-I/n\), where \(a=\operatorname{Tr}t^3\), orthogonal to the identity and the entire low space. Its squared norm is at most \(4\|t\|_{\rm op}^2\varepsilon_0/g_0\). The two-root assignment of \(z^2-az-1/n\), followed by the rank-adapted block-mean estimate, gives distance squared at most \(64K_0\varepsilon_0\) to a proper two-block tuple. A nearest such tuple exists; its relative scalar and the kernel estimate (6) give the stated rank allowance. These steps require no bound on \(r\) apart from the existence of its next eigenvalue. Scalar centers can be subtracted before applying the statement and restored afterward.

## Refinement and reset

Start with \(s=0\), \(B=X\), \(k=0\), and \(\rho=0\). Inductively maintain a closest tuple for a fixed rank list satisfying

\[
\begin{gathered}
B=\operatorname{diag}(F_1,\ldots,F_s,C),\qquad
k=\sum_{i=1}^s p_i<2K,\qquad
q:=\dim C=N-k\ge N-2K\ge126K,\\
\|X-B\|^2\le4K\varepsilon,\qquad
G=\lambda_{\ell+1}(\mathcal I_B)>g/2 .
\end{gathered}
\tag{18}
\]

Let \(r\) be the number of traceless eigenvalues of \(C\) below \(G\). If \(r=0\), stop. If \(r>0\), (15)–(16) give

\[
\lambda_r(\mathcal I_C)\le2\varepsilon,\qquad
\|v\|_{\rm op}>(4K)^{-1/2}
\quad(v\text{ unit in the child low space}).
\tag{19}
\]

The next child eigenvalue exists. Otherwise the entire traceless Hermitian \(q\times q\) space would be low. It contains a diagonal unit vector with operator norm at most \(1/\sqrt{q-1}\): use equally many positive and negative entries and, for odd \(q\), one zero entry. Since \(q\ge126K\), one has \(q-1>4K\), contradicting (19). Thus

\[
\begin{gathered}
1\le r<q^2-1,\qquad
\lambda_{r+1}(\mathcal I_C)\ge G,\\
K_0=4K,\qquad \varepsilon_0=2\varepsilon,\qquad g_0=G,\qquad
\frac{K_0\varepsilon_0}{g_0}\le16\eta
\le2^{-116}<2^{-100}.
\end{gathered}
\tag{20}
\]

Apply (17) to \(C\), giving a child cut \(C_1=\operatorname{diag}(F_{s+1},C')\) of small rank \(p\le16K\) and squared displacement at most \(512K\varepsilon\). The old residual is off-diagonal in the old flag; the child correction lies entirely in its large diagonal block. They are orthogonal, so the refined competitor \(\widetilde B=\operatorname{diag}(F_1,\ldots,F_s,F_{s+1},C')\) satisfies

\[
\begin{gathered}
\|X-\widetilde B\|^2
=\|X-B\|^2+\|C-C_1\|^2
\le516K\varepsilon,\\
k':=k+p<18K<N/4 .
\end{gathered}
\tag{21}
\]

Now minimize globally against the original \(X\) over all flags with the new rank list \((p_1,\ldots,p_s,p,q-p)\). Let \(B'\) be a minimizer and \(\rho'=\|X-B'\|\). Its distance is no larger than that of \(\widetilde B\), and it has the full normality (4).

The relative scalar for the union of its designated small blocks is an exact kernel vector. Its rank is the fixed integer \(k'<N/4\), so the crude kernel bound (7) applies. Moreover \(516\eta<1/8\), allowing the normal radius reset (11). Hence

\[
\boxed{\begin{gathered}
k'\le\frac{13}{8}K<2K,\qquad
(\rho')^2\le2k'\varepsilon\le4K\varepsilon,\\
\lambda_{\ell+1}(\mathcal I_{B'})>g/2 .
\end{gathered}}
\tag{22}
\]

This is the same invariant (18) with one more designated small block. The constants have not changed. The small-rank estimate precedes the radius reset, so neither estimate assumes the other. The child cut only supplies a competitor; normality used in (22) comes from the subsequent minimization against \(X\).

## Termination

A tuple preserving \(s+1\) nonempty flag blocks has at least \(s\) independent traceless block-scalar zero modes. The large child's \(r\) low traceless directions are orthogonal to these central directions. Since (12) gives exactly \(\ell\) full eigenvalues below \(G\),

\[
s+r\le\ell .
\tag{23}
\]

Each refinement increases \(s\) by one and preserves (12), so the process must stop after at most \(\ell\) refinements with \(r=0\). In particular a flag with more than \(\ell\) central zero modes cannot be produced within the invariant distance bound, since it would contradict \(\lambda_{\ell+1}(\mathcal I_B)>g/2\). When \(r>0\), (23) already gives \(s<\ell\), so the permitted next refinement never exceeds that central count.

Because \(\ell\ge1\), the initial one-block tuple has \(r=\ell>0\). The final tuple therefore has at least one designated small block, and its total small rank is positive.

## Strong large block and cross space

At termination, write the final closest flag tuple as \(B_{\rm f}=\operatorname{diag}(F_1,\ldots,F_s,A)\), with total small rank \(k<2K\) and large rank \(Q=N-k\). Its large child has traceless gap \(H\ge G>g/2\).

For a Hilbert--Schmidt unit rectangular matrix \(T:\mathbb C^Q\to\mathbb C^{p_i}\), the [rectangular square-root estimate](four-weak-small-sector-rounding36.md#rectangular-square-root-estimate) gives

\[
\begin{gathered}
\nu_T:=\sum_J\|F_{i,J}T-TA_J\|_{\rm HS}^2,\\
2\nu_T\ge
H\left[1-\frac{(\operatorname{Tr}\sqrt{T^*T})^2}{Q}\right]
\ge H\left(1-\frac{p_i}{Q}\right),\\
\frac{p_i}{Q}\le\frac{k}{Q}
<\frac{2K}{N-2K}\le\frac1{63}<\frac13,\qquad
\nu_T>H/3>g/6 .
\end{gathered}
\tag{24}
\]

For completeness, apply \(\bigl||x|-|y|\bigr|\le|x-y|\) to the Hilbert--Schmidt commutator of \(\left(\begin{smallmatrix}0&T\\T^*&0\end{smallmatrix}\right)\) with \(\operatorname{diag}(F_{i,J},A_J)\). It bounds \(\mathcal E_A(\sqrt{T^*T})\) by \(2\nu_T\). The centered square root has squared norm \(1-(\operatorname{Tr}\sqrt{T^*T})^2/Q\), and its trace squared is at most \(\operatorname{rank}T\le p_i\).

By (12), \(g/6>\lambda_\ell(\mathcal I_{B_{\rm f}})\). Every small-to-large cross pair is an invariant summand of the full inertia. Each eigenvalue of that summand is therefore at least \(G\). Grouping \(D=\operatorname{diag}(F_1,\ldots,F_s)\) yields a coarse two-block competitor satisfying

\[
\begin{gathered}
\|X-B_{\rm f}\|^2\le4K\varepsilon,\qquad k<2K,\\
\text{large traceless gap}\ge
\lambda_{\ell+1}(\mathcal I_{B_{\rm f}})>g/2,\\
\text{entire coarse cross gap}\ge
\lambda_{\ell+1}(\mathcal I_{B_{\rm f}})>g/2 .
\end{gathered}
\tag{25}
\]

At this grouped tuple, the residual can still contain entries between its small flag blocks. The final minimization below supplies a residual that is entirely cross-block for the coarse split.

## Coarse normal endpoint

Fix the actual rank \(k\) obtained above and put \(h=g/16\). Minimize distance to \(X\) over pairs \((B,P)\) satisfying

\[
\begin{gathered}
P=P^*=P^2,\qquad \operatorname{rank}P=k,\qquad
B_J=B_J^*,\quad\operatorname{Tr}B_J=0,\quad[B_J,P]=0,\\
\text{large-child traceless inertia}\ge hI,\qquad
\text{coarse cross inertia}\ge hI .
\end{gathered}
\tag{26}
\]

The set is nonempty by (25). It is closed, its projector lies in a compact Grassmannian, and a minimizing sequence of tuples lies in a bounded ball about \(X\). A minimizer therefore exists and has squared distance at most \(4K\varepsilon\). At this minimizer, (12) gives

\[
\lambda_\ell(\mathcal I_B)<h,\qquad
\lambda_{\ell+1}(\mathcal I_B)>g/2 .
\tag{27}
\]

Every constrained eigenvalue is already at least \(h\). The full spectral gap in (27) forces each of them to be at least \(\lambda_{\ell+1}(\mathcal I_B)>g/2\). Both constraints in (26) are strictly inactive. Arbitrary small block-diagonal coefficient variations and flag conjugations are therefore admissible, giving

\[
Y=X-B\text{ is coarse cross-block},\qquad
\sum_J[B_J,Y_J]=0 .
\tag{28}
\]

For this two-block endpoint, write a color vector as \(d+c\), with diagonal and cross parts. The ordinary normality estimate from [the fixed-dimension proof, (21)](fixed-weak-coarse-rounding37.md#final-weak-spectrum), retaining half of the now fully strong cross energy, gives

\[
\begin{gathered}
\mathcal E_X(d+c)\ge
\left(1-\frac{32\|Y\|^2}{g/2}\right)\mathcal E_B(d)
+\frac12\mathcal E_B(c)
\ge\frac12\mathcal E_B(d+c),\\
\mathcal I_B\le2\mathcal I_X,\qquad
\lambda_\ell(\mathcal I_B)\le2\varepsilon .
\end{gathered}
\tag{29}
\]

Here \(64\|Y\|^2/g\le256\eta<1/2\). The mixed self-term that appeared in (13) vanishes for two blocks, and the remaining two mixed sums agree by (28).

The unit relative scalar for this coarse split has energy \(N\|Y\|^2/(kQ)\). Equations (8)–(9), with \(\|Y\|^2\le4K\varepsilon<g/8\), give

\[
\|X-B\|^2\le\frac{2kQ}{N}\,\varepsilon\le4K\varepsilon .
\tag{30}
\]

The coarse large and cross spaces have no low eigenvalue, so the entire weak space lies in the \(k^2\)-dimensional space where the large child is scalar. Hence \(\ell\le k^2<4K^2\). The relative scalar accounts for one weak zero eigenvalue; the other \(\ell-1\) low directions are exactly the small child's traceless eigenvalues below \(g/2\). The large child is irreducible, and the cross gap excludes every intertwiner with it, giving the commutant identity in (3). Its complex small-commutant dimension equals the real traceless kernel dimension of the full inertia and is at most \(\ell\). This proves (2)–(3).

## Scope

The construction has at most \(\ell\) refinements, but every refinement returns to the same size, radius, gap, and concentration bounds. Its hypotheses and final constants are uniform in the weak dimension. The small sector can contain arbitrary crossings, zero modes, and noncommutative multiplicities consistent with (3).

The result supplies no exact classification of the small commutant, unique endpoint, smooth flag selection, or global canonical tube. It does not establish charge transfer, a heat comparison, actual Gibbs-region weights, or the prescribed planar, mass-removal, and low-temperature limits.

## Provenance

The complete entry and problem were reread for continuation 38. Root proposed replacing the exponential losses of the fixed-dimension induction by quantitative transfer with controlled accumulated errors. The author instead proposed minimizing a successively refined multiblock flag against the original tuple and resetting its radius through all small-block relative scalars. The same existing focused reviewer checked the complete mechanism before this source was written, including the extra multiblock mixed term, the rank-before-radius order, the child next-eigenvalue test, finite termination, the rectangular exclusion, and the final coarse minimization. The reviewer then freshly read and verified all 30 numbered displays, every unnumbered formula, all proof and scope prose, and the operative geometric inputs in the sole [uniform-weak-coarse-rounding-review38.md](uniform-weak-coarse-rounding-review38.md). The author freshly read the complete source and the complete sole review, and Root also freshly read the complete source. This records shared development followed by complete verification, without claiming blind independent discovery.
