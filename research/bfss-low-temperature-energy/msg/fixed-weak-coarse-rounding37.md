# Coarse rounding for a fixed weak inertia dimension

## Statement

Use the original trace-orthonormal coordinates on traceless Hermitian \(N\times N\) matrices. For a nine-matrix tuple \(X\), put \(\mathcal E_X(u)=\sum_J\|[X_J,u]\|_{\rm HS}^2\), \(L_Xu=(i[u,X_J])_J\), and \(\mathcal I_X=L_X^*L_X\). Inertia eigenvalues are ordered increasingly on the real traceless Hermitian color space, and \(\|X\|^2=\sum_J\operatorname{Tr}X_J^2\).

For each integer \(\ell\ge1\), define

\[
\begin{gathered}
A_0=B_0=0,\qquad
A_\ell=64+8A_{\ell-1}=\frac{64(8^\ell-1)}7,\qquad
B_\ell=4+4B_{\ell-1}=\frac{4(4^\ell-1)}3,\\
\delta_\ell=2^{-100-4(\ell-1)} .
\end{gathered}
\tag{1}
\]

Let \(K\ge1\), \(g>0\), and \(\varepsilon\ge0\), and assume

\[
\begin{gathered}
N\ge4B_\ell K,\qquad
\eta:=K\varepsilon/g\le\delta_\ell,\qquad
\lambda_\ell(\mathcal I_X)\le\varepsilon,\qquad
\lambda_{\ell+1}(\mathcal I_X)\ge g,\\
S_X=\operatorname{Ran}1_{[0,g)}(\mathcal I_X),\qquad
\|v\|_{\rm op}\ge K^{-1/2}
\quad(v\in S_X,\ \|v\|_{\rm HS}=1).
\end{gathered}
\tag{2}
\]

Then there is an integer \(k\) and a tuple \(B=\operatorname{diag}(D,A)\), after a unitary change of coordinates, satisfying

\[
\boxed{\begin{gathered}
\lceil\sqrt\ell\rceil\le k\le B_\ell K\le N/4,\qquad
\dim D=k,\quad \dim A=N-k,\\
\|X-B\|^2\le
\min\!\left\{A_\ell K\varepsilon,\frac{2k(N-k)}N\varepsilon\right\},\\
\lambda_\ell(\mathcal I_B)\le2\varepsilon,\qquad
\lambda_{\ell+1}(\mathcal I_B)>g/2,\\
\mathcal I_A|_{\operatorname{Herm}_0(N-k)}
\ge\lambda_{\ell+1}(\mathcal I_B)I,\\
\sum_J\|D_JT-TA_J\|_{\rm HS}^2
\ge\lambda_{\ell+1}(\mathcal I_B)\|T\|_{\rm HS}^2
\quad(T:\mathbb C^{N-k}\to\mathbb C^k),\\
Y=X-B\text{ is cross-block},\qquad
\sum_J[B_J,Y_J]=0 .
\end{gathered}}
\tag{3}
\]

The child tuples retain their scalar centers; these centers do not affect their internal inertia. In particular \(A\) is irreducible, its rank is at least \(3N/4\), and all \(\ell\) weak directions lie in the small sector and the relative scalar:

\[
\begin{gathered}
S_B\subset
\{\operatorname{diag}(d,aI_{N-k}):d=d^*,\
\operatorname{Tr}d+(N-k)a=0\},\\
\operatorname{Comm}(B)=\operatorname{Comm}(D)\oplus\mathbb C,\qquad
\dim_{\mathbb C}\operatorname{Comm}(D)\le\ell .
\end{gathered}
\tag{4}
\]

Here \(S_B\) is the \(\ell\)-dimensional low spectral space of \(B\). No exact classification of the small commutant is required or asserted.

## Uniform numerical bound

The recurrences in (1) imply

\[
\begin{gathered}
B_\ell\ge4\ell,\qquad A_\ell\ge64,\qquad
A_\ell\delta_\ell\le2^{-94},\\
16\delta_\ell=\delta_{\ell-1}\quad(\ell\ge2),\qquad
9A_\ell\eta<1/16,\qquad
64A_\ell\eta<1/4 .
\end{gathered}
\tag{5}
\]

For the product bound, the case \(\ell=1\) gives \(64\cdot2^{-100}=2^{-94}\). Thereafter \(A_\ell\delta_\ell=64\delta_\ell+\frac12A_{\ell-1}\delta_{\ell-1}\), with \(64\delta_\ell\le4\cdot2^{-100}\), so the same bound is preserved. These estimates pay for all later perturbations. They include \(\varepsilon=0\).

The first few constants are

| Weak dimension \(\ell\) | Squared-displacement constant \(A_\ell\) | Small-rank constant \(B_\ell\) | Size coefficient \(4B_\ell\) |
| --- | --- | --- | --- |
| \(1\) | \(64\) | \(4\) | \(16\) |
| \(2\) | \(576\) | \(20\) | \(80\) |
| \(3\) | \(4672\) | \(84\) | \(336\) |
| \(4\) | \(37440\) | \(340\) | \(1360\) |

## First split

The structural arguments in [the four-weak geometry source, (4)--(15)](four-weak-small-sector-rounding36.md#initial-two-block-cut) apply to every weak dimension. The ingredients needed here are recorded explicitly.

Choose a unit \(t\in S_X\) maximizing \(\operatorname{Tr}t^3\). If \(a=\operatorname{Tr}t^3\), \(M=\|t\|_{\rm op}\), and \(q=t^2-at-I/N\), cubic stationarity and spectral invariance give \(q\perp(I,S_X)\) and

\[
\begin{gathered}
\mathcal E_X(q)=\mathcal E_X(t^2)-a^2\mathcal E_X(t)
\le4M^2\varepsilon,\qquad
\|q\|_{\rm HS}^2\le4M^2\varepsilon/g,\\
\text{total squared two-root assignment error}\le64\varepsilon/g,\qquad
\operatorname{dist}(X,\mathcal R_2)^2\le64K\varepsilon .
\end{gathered}
\tag{6}
\]

Here \(\mathcal R_2\) is the full locus commuting with a nonzero proper projector. The two-root estimate follows from the scalar polynomial \(z^2-az-1/N\). If its root gap is \(\Delta=(a^2+4/N)^{1/2}\), the alternative \(M\ge2\Delta\) gives \(\|q\|_{\rm HS}\ge7M^2/16\), contradicting \(M^2\ge1/K\) at the stated smallness. Thus \(M<2\Delta\), and the total nearest-root error is at most \(4\|q\|^2/\Delta^2\). Both root clusters are occupied. Their block means and concentration give a unit relative-scalar gap at least \(1/(4\sqrt K)\), with opposite eigenvalues separated by at least half that gap. Summing the cross commutator energy gives the last bound in (6). This is the rank-adapted calculation from [the one-weak source, (9)--(12)](high-charge-one-weak-heat30.md#rank-adapted-rounding).

Minimize over the finite union of proper Grassmannians and take orthogonal block projection to obtain a nearest tuple \(B_1=\operatorname{diag}(F,C)\), with ranks \(p\le q=N-p\). Put \(Y_1=X-B_1\), \(\rho=\|Y_1\|\), and \(G=\lambda_{\ell+1}(\mathcal I_{B_1})\). Then

\[
\begin{gathered}
\rho^2\le64K\varepsilon,\qquad
Y_1\text{ cross-block},\qquad
\sum_J[B_{1,J},Y_{1,J}]=0,\\
G\ge(\sqrt g-2\rho)^2>g/2,\qquad
\lambda_\ell(\mathcal I_{B_1})
\le(\sqrt\varepsilon+2\rho)^2<G,\qquad
a_0:=1-\frac{32\rho^2}{G}\ge\frac34 .
\end{gathered}
\tag{7}
\]

The perturbation estimates use \(\|L_{Y_1}\|\le2\rho\), with positive differences before squaring. In particular exactly \(\ell\) eigenvalues of \(B_1\) lie below \(G\).

## Structural transfer

Let \(\mathcal D_{\rm low}\) and \(\mathcal C_{\rm low}\) be the low block-diagonal and low cross spaces of \(B_1\), of real dimensions \(a\ge1\) and \(b\), so \(a+b=\ell\). Let \(z_0\) be its unit relative scalar. The strong complements have inertia at least \(G\).

Normality and Jacobi identify the two real mixed sums in the exact energy expansion. For block-diagonal \(d\) and cross \(c\),

\[
\begin{aligned}
\mathcal E_X(d+c)
={}&\mathcal E_{B_1}(d)+\mathcal E_{B_1}(c)
+\mathcal E_{Y_1}(d)+\mathcal E_{Y_1}(c)+4\mathfrak m(d,c),\\
\mathfrak m(d,c)
={}&\operatorname{Re}\sum_J
\langle[B_{1,J},d],[Y_{1,J},c]\rangle\\
={}&\operatorname{Re}\sum_J
\langle[B_{1,J},c],[Y_{1,J},d]\rangle,\qquad
\mathfrak m(z_0,c)=0 .
\end{aligned}
\tag{8}
\]

Restrict first to \(\mathcal C_{\rm low}^{\perp}\), so the cross part is strongly gapped. The first mixed expression and Young's inequality give \(\mathcal E_X\ge a_0\mathcal E_{B_1}(d)+\frac12\mathcal E_{B_1}(c)\). Its intersection with \(S_X\) has dimension at least \(a\). Every strong eigenvalue of the lower form is at least \(G/2>\varepsilon\); hence min--max bounds all \(a\) diagonal low eigenvalues by \(\varepsilon/a_0\).

Restrict next to \((\mathcal D_{\rm low}\cap z_0^\perp)^\perp\). The only remaining weak diagonal component is the central scalar, which contributes no mixed term. The second mixed expression gives \(\mathcal E_X\ge\frac12\mathcal E_{B_1}(d_{\rm strong})+a_0\mathcal E_{B_1}(c)\). This intersection with \(S_X\) has dimension at least \(b+1\). The lower form has one central zero and \(b\) cross low eigenvalues; all other eigenvalues are at least \(G/2\). Thus every cross low eigenvalue is also at most \(\varepsilon/a_0\). The empty case \(b=0\) and the case \(a=1\) are included. Consequently

\[
\lambda_\ell(\mathcal I_{B_1})\le2\varepsilon .
\tag{9}
\]

For a unit \(w\) in this full low space, set \(t=\|w\|_{\rm op}\), \(e=\sqrt{2\varepsilon/g}\), and \(a_{\rm n}=2\rho/\sqrt g\). The vector-specific bound \(\|L_{Y_1}w\|\le2\rho t\), the strong gap of \(X\), and its homogeneous concentration imply

\[
\begin{gathered}
\|(1-P_{S_X})w\|\le e+a_{\rm n}t,\qquad
\|P_{S_X}w\|\le\sqrt K\,[(1+a_{\rm n})t+e],\\
t\ge\frac{1-2\sqrt{2\eta}}{\sqrt K(1+32\sqrt\eta)}
>\frac1{2\sqrt K},\qquad
p\le4K .
\end{gathered}
\tag{10}
\]

The last assertion follows by applying the lower bound to \(z_0\), whose squared operator norm is \(q/(Np)\le1/p\). The argument transfers concentration at the scale \(K\varepsilon/g\), irrespective of the numbers of weak cross and diagonal directions.

## Inductive child

We prove (3)–(4) by strong induction on \(\ell\). The relative zero occupies one of the \(\ell\) low slots of \(B_1\). If \(r\) is the number of traceless eigenvalues of its large child \(C\) below \(G\), then

\[
\begin{gathered}
0\le r\le\ell-1,\qquad
\lambda_r(\mathcal I_C)\le2\varepsilon\quad(r>0),\qquad
\lambda_{r+1}(\mathcal I_C)\ge G,\\
\|w\|_{\rm op}\ge(4K)^{-1/2}
\quad\text{for every unit vector in the child low space}.
\end{gathered}
\tag{11}
\]

The next child eigenvalue exists. Indeed (5) and the size assumption give \(q\ge N-4K\ge16\ell-4\), so \(q^2-1>r\). When \(r=0\), (11) simply means that the entire large-child traceless space has gap at least \(G\), and no child refinement is made.

For \(r\ge1\), apply the inductive coarse theorem to \(C\), after subtracting and subsequently restoring its scalar centers. Its parameters are \(K'=4K\), \(\varepsilon'=2\varepsilon\), and \(g'=G\). Since \(r\le\ell-1\), every required hypothesis follows from

\[
\begin{gathered}
q\ge N-4K
\ge(4B_\ell-4)K
=(12+16B_{\ell-1})K
\ge4B_rK',\\
\frac{K'\varepsilon'}{g'}
=\frac{8K\varepsilon}{G}
\le16\eta
\le16\delta_\ell
=\delta_{\ell-1}\le\delta_r .
\end{gathered}
\tag{12}
\]

This case has \(\ell\ge2\), so no \(\delta_0\) is used. The child concentration in (11) is exactly the required condition for \(K'\).

The induction returns a child tuple \(C'=\operatorname{diag}(D',A)\), with small rank \(k'\), such that

\[
\begin{gathered}
k'\le4B_rK,\qquad
\|C-C'\|^2\le8A_rK\varepsilon,\\
\text{traceless gap of }A>G/2,\qquad
\text{cross gap between }D'\text{ and }A>G/2 .
\end{gathered}
\tag{13}
\]

For \(r=0\), interpret this as \(k'=0\), \(C'=A=C\), and zero displacement, with no \(D'\)-to-\(A\) summand; \(A_0=B_0=0\) makes its cost bounds valid. Its large gap is then at least \(G\). For \(\ell=1\), necessarily \(r=0\), which starts the induction without any lower-dimensional theorem.

Only the inductive coarse conclusion is used. The tuple \(D'\) may have any internal weak spectrum or noncommutative commutant compatible with that conclusion.

## Grouped competitor

Inside the original two-block flag, put \(C_*=\operatorname{diag}(F,D',A)\), with the empty middle block omitted when \(r=0\). Group \(F\) and \(D'\) as the new small sector. Their total rank is \(k=p+k'\), and the large rank is \(Q=N-k\).

The correction from \(B_1\) to \(C_*\) lies entirely in its original large diagonal block. It is orthogonal to \(Y_1\), so

\[
\begin{gathered}
\|X-C_*\|^2
=\|Y_1\|^2+\|C-C'\|^2
\le(64+8A_{\ell-1})K\varepsilon
=A_\ell K\varepsilon,\\
k\le(4+4B_{\ell-1})K=B_\ell K,\qquad
Q\ge N-B_\ell K\ge3B_\ell K,\qquad
\frac pQ\le\frac4{3B_\ell}\le\frac13 .
\end{gathered}
\tag{14}
\]

Singular-value perturbation and (5) give

\[
\begin{gathered}
\lambda_\ell(\mathcal I_{C_*})
\le(\sqrt\varepsilon+2\sqrt{A_\ell K\varepsilon})^2
\le9A_\ell K\varepsilon<g/16,\\
\lambda_{\ell+1}(\mathcal I_{C_*})
\ge(\sqrt g-2\sqrt{A_\ell K\varepsilon})^2>g/2 .
\end{gathered}
\tag{15}
\]

The coefficient \(9A_\ell\) uses \(K\ge1\) and \(A_\ell\ge1\). Its weak inequality remains valid when \(\varepsilon=0\).

The large child \(A\) has traceless gap \(H>G/2>g/4\). Its cross gap to \(D'\), when that summand is present, already exceeds \(g/4\). The only new issue is the original \(p\)-child's cross space to \(A\). Apply the [rectangular square-root estimate](four-weak-small-sector-rounding36.md#rectangular-square-root-estimate): if \(T:\mathbb C^Q\to\mathbb C^p\) has Hilbert--Schmidt norm one, then

\[
\begin{gathered}
\nu_T:=\sum_J\|F_JT-TA_J\|_{\rm HS}^2,\qquad
2\nu_T\ge
H\left[1-\frac{(\operatorname{Tr}\sqrt{T^*T})^2}{Q}\right]
\ge H\left(1-\frac pQ\right),\\
\nu_T\ge H/3>g/12>g/16 .
\end{gathered}
\tag{16}
\]

For completeness, the estimate follows by applying the scalar absolute-value contraction to the Hilbert--Schmidt commutator of \(\left(\begin{smallmatrix}0&T\\T^*&0\end{smallmatrix}\right)\) with \(\operatorname{diag}(F_J,A_J)\). It gives \(\mathcal E_A(\sqrt{T^*T})\le2\nu_T\). The centered square root has squared norm \(1-(\operatorname{Tr}\sqrt{T^*T})^2/Q\), and its trace squared is at most \(\operatorname{rank}T\le p\).

Every \(F\)-to-\(A\) cross eigenvalue therefore exceeds \(\lambda_\ell(\mathcal I_{C_*})\). Since this is an invariant summand of the full inertia, each of its eigenvalues is at least \(\lambda_{\ell+1}(\mathcal I_{C_*})>g/2\). The already established \(D'\)-to-\(A\) and \(A\)-traceless gaps exceed \(g/4\), so their eigenvalues obey the same conclusion. Thus

\[
\begin{gathered}
\text{large traceless gap of }C_*
\ge\lambda_{\ell+1}(\mathcal I_{C_*})>g/2,\\
\text{entire coarse cross gap of }C_*
\ge\lambda_{\ell+1}(\mathcal I_{C_*})>g/2 .
\end{gathered}
\tag{17}
\]

This argument excludes every weak attachment to the large block, independently of its original multiplicity. Weak directions involving \(F\) and \(D'\) are retained inside the grouped small sector.

## Constrained nearest endpoint

The grouped competitor need not have a residual normal to its final coarse flag. Fix its rank \(k\), put \(h=g/16\), and minimize distance to \(X\) over pairs \((B,P)\) with

\[
\begin{gathered}
P=P^*=P^2,\qquad \operatorname{rank}P=k,\qquad
B_J=B_J^*,\quad\operatorname{Tr}B_J=0,\quad[B_J,P]=0,\\
\text{large-child traceless inertia}\ge hI,\qquad
\text{coarse cross inertia}\ge hI .
\end{gathered}
\tag{18}
\]

The set is nonempty by (17) and closed. Its projector lies in a compact Grassmannian, and a minimizing sequence of tuples lies in a bounded ball about \(X\). Convergence preserves both spectral constraints, so a minimizer exists and has squared distance at most \(A_\ell K\varepsilon\).

The same perturbation estimate as (15) now gives

\[
\lambda_\ell(\mathcal I_B)<h,\qquad
\lambda_{\ell+1}(\mathcal I_B)>g/2 .
\tag{19}
\]

Every eigenvalue of each constrained summand is already at least \(h\). Since the full inertia has no eigenvalue between its \(\ell\)-th and \((\ell+1)\)-st eigenvalues, each constrained eigenvalue is in fact at least \(\lambda_{\ell+1}(\mathcal I_B)>g/2\). Both constraints in (18) are strictly inactive.

Arbitrary small block-diagonal coefficient variations and flag conjugations are therefore admissible. Their first variations give

\[
Y=X-B\text{ is cross-block},\qquad
\sum_J[B_J,Y_J]=0 .
\tag{20}
\]

The global trace constraint leaves no scalar residual because \(X\) and \(B\) are both traceless. No uniqueness or smooth endpoint selection is used in this minimization.

## Final weak spectrum

At this endpoint the entire cross summand has inertia greater than \(g/2\). The ordinary mixed estimate (8), retaining half of the full cross energy, therefore gives

\[
\begin{gathered}
\mathcal E_X(d+c)\ge
\left(1-\frac{32\|Y\|^2}{g/2}\right)\mathcal E_B(d)
+\frac12\mathcal E_B(c)
\ge\frac34\mathcal E_B(d)+\frac12\mathcal E_B(c),\\
\mathcal I_B\le2\mathcal I_X,\qquad
\lambda_\ell(\mathcal I_B)\le2\varepsilon .
\end{gathered}
\tag{21}
\]

Indeed \(64\|Y\|^2/g\le64A_\ell\eta\le2^{-88}<1/4\). This is a global form comparison at the final endpoint, where its whole cross space is strongly gapped. The earlier restricted argument did not assume such a comparison at the first two-block tuple.

The large traceless and cross summands contain no weak eigenvalue. The remaining real block-diagonal subspace, with the large block scalar, has dimension \(k^2\), so \(k^2\ge\ell\). The weak spectrum and commutant satisfy

\[
\begin{gathered}
S_B\subset
\{\operatorname{diag}(d,aI_{N-k}):
d=d^*,\ \operatorname{Tr}d+(N-k)a=0\},\\
\#\{\text{traceless eigenvalues of }\mathcal I_D\text{ below }g/2\}
=\ell-1,\\
\operatorname{Comm}(B)=\operatorname{Comm}(D)\oplus\mathbb C,\qquad
\dim_{\mathbb C}\operatorname{Comm}(D)
=\dim_{\mathbb R}\ker\mathcal I_B\le\ell .
\end{gathered}
\tag{22}
\]

The count includes multiplicity and zero eigenvalues. At \(\ell=1\), it is zero, including the possible rank-one small child with an empty traceless space. No next small-child eigenvalue is asserted when that child's color space is exhausted. The large block is irreducible, and the cross gap excludes all intertwiners with it, proving the commutant equality. Equations (14), (17)–(22) close the induction with its stated \(A_\ell K\varepsilon\) displacement. The sharper displacement in (3) follows next.

## Radius in terms of the actual small rank

The following observation applies to any true coarse normal representation \(X=B+Y\), with \(B\) block diagonal in ranks \(k,Q=N-k\), \(Y\) entirely cross-block, and \(\sum_J[B_J,Y_J]=0\). Assume the original \(X\) has the separated spectrum in (2), and put \(\rho=\|Y\|\). No classification of the small block or additional low-space concentration is used in this observation.

Let \(P\) be the rank-\(k\) projector and choose its unit relative scalar

\[
\begin{gathered}
t_0=\sqrt{\frac Q{Nk}}\,P-\sqrt{\frac k{NQ}}\,(1-P),\qquad
\|t_0\|_{\rm HS}=1,\qquad [B_J,t_0]=0,\\
\mathcal I_Xt_0=\mathcal I_Yt_0,\qquad
E_0:=\langle t_0,\mathcal I_Xt_0\rangle
=\frac N{kQ}\rho^2 .
\end{gathered}
\tag{23}
\]

For the operator identity, expand \(\mathcal I_{B+Y}t_0\). The only possible mixed term is \(\sum_J[B_J,[Y_J,t_0]]\). Jacobi writes it as \([\sum_J[B_J,Y_J],t_0]+\sum_J[Y_J,[B_J,t_0]]=0\). The last equality in (23) uses the squared relative-scalar gap \(N/(kQ)\) and the fact that every component of \(Y\) is cross-block.

On the original low spectral space, \(\mathcal I_X\le\varepsilon\); on its complement, \(\mathcal I_X\le\mathcal I_X^2/g\). Since \(t_0\) is a unit vector, positivity and \(\|\mathcal I_Y\|\le4\rho^2\) imply

\[
\begin{gathered}
E_0\le\varepsilon+\frac1g\|\mathcal I_Xt_0\|_{\rm HS}^2
=\varepsilon+\frac1g\|\mathcal I_Yt_0\|_{\rm HS}^2
\le\varepsilon+\frac{4\rho^2}{g}E_0,\\
E_0\le\frac{\varepsilon}{1-4\rho^2/g}
\quad\text{if }\rho^2<g/4 .
\end{gathered}
\tag{24}
\]

In particular

\[
\boxed{\displaystyle
\rho^2\le g/8
\quad\Longrightarrow\quad
\rho^2\le\frac{2k(N-k)}N\,\varepsilon\le2k\varepsilon .
}
\tag{25}
\]

The endpoint constructed above obeys \(\rho^2/g\le A_\ell\eta\le2^{-94}<1/8\), so this proves the second displacement bound in (3). It also shows that the actual normal radius is controlled by the actual small rank with a constant independent of \(\ell\). The identity and estimate require true coarse normality and the original spectral gap of \(X\); they are not being applied to an intermediate grouped competitor.

Concentration also bounds the actual small rank independently of \(\ell\). Put \(\zeta=\|(1-P_{S_X})t_0\|_{\rm HS}\). The original strong gap and \(E_0\le2\varepsilon\), followed by homogeneous concentration and the operator-norm triangle inequality, give

\[
\begin{gathered}
\zeta^2\le2\varepsilon/g,\qquad
\frac{\sqrt{1-\zeta^2}}{\sqrt K}
\le\|P_{S_X}t_0\|_{\rm op}
\le\|t_0\|_{\rm op}+\zeta,\\
\|t_0\|_{\rm op}
\ge\frac{\sqrt{1-2\varepsilon/g}-\sqrt{2K\varepsilon/g}}{\sqrt K}
>\frac1{\sqrt{2K}},\\
\boxed{\displaystyle k<2K,\qquad \ell\le k^2<4K^2.}
\end{gathered}
\tag{26}
\]

Indeed \(\varepsilon/g\le\eta\le2^{-100}\), so the numerator in the second line exceeds \(1/\sqrt2\). Since \(k\le N/4\), the relative scalar obeys \(\|t_0\|_{\rm op}^2=(N-k)/(Nk)\le1/k\), proving the last line. This corollary includes \(\varepsilon=0\) and retains all original size and smallness assumptions (2).

## Relation to the four-weak result

The proof uses the structural estimates from continuation 36 and recurses only on the large child's weak count. It uses no exact commutant classification at an earlier weak dimension. At \(\ell=4\), the present theorem gives the coarse constants \(A_4=37440\) and \(B_4=340\), with the present size and smallness conditions. The earlier [four-weak result](four-weak-small-sector-rounding36.md#statement) has its own hypotheses and also proves an exact \(\mathbb C^5\) or \(\mathbb C\oplus M_2\) refinement; that additional classification is not part of this general theorem.

## Scope

For every fixed \(\ell\), the result gives an explicit small-sector reduction, a strong large block and cross gap, and true normality at an attained endpoint. It retains all internal small-sector weak directions, crossings, zero eigenvalues, and possible noncommutative multiplicities.

The proof supplies no exact classification of \(\operatorname{Comm}(D)\), unique endpoint, smooth selection, or global canonical tube for arbitrary \(\ell\). It does not construct a charge-transfer isometry or a heat comparison, control actual Gibbs-region weights or the remaining weak-dimension complement, or settle the leading rank defect and the prescribed planar, mass-removal, and low-temperature limits.

## Provenance

The complete entry and problem were reread for continuation 37. Root proposed testing an induction that refines only the large child. The author and the same existing focused reviewer checked the complete induction, the rectangular exclusion without cross-multiplicity restrictions, the child-index and parameter conditions, and the constrained endpoint. The reviewer supplied the explicit recurrences, which the author checked against every step. Root then proposed the relative-scalar operator identity and sharper actual-radius estimate; the author and reviewer independently checked both with their exact constants. The same focused reviewer freshly read and verified all 26 numbered displays, every unnumbered formula, all proof and scope prose, and the operative geometric inputs in the sole [fixed-weak-coarse-rounding-review37.md](fixed-weak-coarse-rounding-review37.md). The author also freshly read the complete source and the complete sole review. This records shared development followed by complete verification, without claiming blind independent discovery.
