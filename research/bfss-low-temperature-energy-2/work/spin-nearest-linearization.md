# Spin nearest linearization obstruction

There is no positive rank-independent constant \(c\) such that the full commutator energy obeys

\[
\sum_{i<k}\|[X_i,X_k]\|_{\mathrm{HS}}^2
\ge c\sum_{i<k}\|[C_i,Y_k]-[C_k,Y_i]\|_{\mathrm{HS}}^2,
\qquad X=C+Y,
\tag{1}
\]

whenever \(C\) is a globally nearest commuting Hermitian tuple. Irreducible spin matrices give a counterexample sequence. The ratio in (1) is \(O(N^{-2/3})\) for **every** globally nearest commuting approximation of that sequence; identifying a maximizing basis is unnecessary.

The proof combines an explicit commuting approximation with a trace identity that forces large linearized energy when the approximation error is small. The statement concerns a pointwise matrix inequality. It does not by itself disprove a heat estimate, an averaged inequality, or the BFSS energy proposition.

The [entry](../ENTRY.md) was read in full. This note uses the nearest-basis characterization from [nearest commuting projection](nearest-commuting-projection.md), and gives the required characterization and all subsequent estimates explicitly below.

## Convention

Let \(j\in\{\tfrac12,1,\tfrac32,\ldots\}\), \(N=2j+1\), and let \(J_1,J_2,J_3\) be the Hermitian irreducible spin-\(j\) matrices:

\[
[J_i,J_k]=i\sum_{\ell=1}^{3}\epsilon_{ik\ell}J_\ell,
\qquad
\sum_{i=1}^{3}J_i^2=j(j+1)I_N,
\qquad
\operatorname{Tr}J_i=0.
\tag{2}
\]

Set \(X_i=J_i\) for \(1\le i\le3\) and set the other six BFSS coordinates to zero. For tuples and antisymmetric pair arrays use the squared norms

\[
|T|^2=\sum_i\operatorname{Tr}(T_i^*T_i),
\qquad
\|G\|^2=\sum_{i<k}\operatorname{Tr}(G_{ik}^*G_{ik}).
\tag{3}
\]

Thus pairs are counted once, while matrix entries in each Hilbert–Schmidt norm include both ordered off-diagonal entries. Put

\[
F_{ik}=[J_i,J_k],
\qquad
S:=\|F\|^2=|J|^2=Nj(j+1)=\frac{N(N^2-1)}4.
\tag{4}
\]

Let \(C\) be any globally nearest commuting Hermitian traceless tuple, and put

\[
Y=J-C,
\qquad
A=|C|^2,
\qquad
D=|Y|^2,
\qquad
L_{ik}=[C_i,Y_k]-[C_k,Y_i],
\qquad
E=\|L\|^2.
\tag{5}
\]

The six extra components of \(C\) vanish: in any joint diagonalizing basis, their best diagonal approximation to zero is zero. All sums from now on have indices in \(\{1,2,3\}\).

## Nearest basis identity

For any orthonormal basis \((u_a)_{a=1}^{N}\), minimization over diagonal Hermitian tuples gives diagonal entries

\[
c_{ai}=\langle u_a,J_i u_a\rangle,
\qquad
C_i=\sum_a c_{ai}|u_a\rangle\langle u_a|.
\tag{6}
\]

They are automatically traceless. Consequently the globally nearest problem is exactly the compact variational problem

\[
A_{\max}=\max_{(u_a)}\sum_{a=1}^{N}\sum_{i=1}^{3}c_{ai}^2,
\qquad
D=S-A_{\max}.
\tag{7}
\]

Every globally nearest \(C\) has the same \(A=A_{\max}\) and \(D\). In a corresponding maximizing basis,

\[
\operatorname{Tr}(C_iJ_i)=\|C_i\|_{\mathrm{HS}}^2,
\qquad
\operatorname{diag}Y_i=0,
\qquad
\sum_i[C_i,J_i]=0.
\tag{8}
\]

The last identity follows by differentiating the squared distance under simultaneous unitary conjugation of \(C\). It remains valid when the joint spectrum of \(C\) is degenerate; no regularity or uniqueness of the nearest point is used.

For later use, the flat Hodge identity for commuting \(C_i\) is

\[
\sum_{i,k}\|[C_i,J_k]\|_{\mathrm{HS}}^2
=\sum_{i<k}\|[C_i,J_k]-[C_k,J_i]\|_{\mathrm{HS}}^2
+\left\|\sum_i[C_i,J_i]\right\|_{\mathrm{HS}}^2.
\tag{9}
\]

Indeed, expansion reduces it to equality of the cross terms, obtained by Hilbert–Schmidt integration by parts and \([\operatorname{ad}C_i,\operatorname{ad}C_k]=0\). Since \([C_i,C_k]=0\), the pair array in (9) is \(L\). Thus (8) gives

\[
\boxed{E=\sum_{i,k}\|[J_k,C_i]\|_{\mathrm{HS}}^2.}
\tag{10}
\]

## Trace obstruction

For distinct indices \(i,k\), let \(r\) be the remaining index. Cyclicity of trace, commutativity of \(C\), and (2), (8) give

\[
\begin{aligned}
\operatorname{Tr}([J_k,C_i]Y_r)
&=\operatorname{Tr}(C_i[J_r,J_k])
-\operatorname{Tr}(J_k[C_i,C_r])\\
&=i\epsilon_{rki}\|C_i\|_{\mathrm{HS}}^2.
\end{aligned}
\tag{11}
\]

Taking absolute values and summing over the six ordered pairs \(i\ne k\) therefore gives

\[
\begin{aligned}
2A
&\le\sum_{i\ne k}\|[J_k,C_i]\|_{\mathrm{HS}}\|Y_r\|_{\mathrm{HS}}\\
&\le\left(\sum_{i\ne k}\|[J_k,C_i]\|_{\mathrm{HS}}^2\right)^{1/2}
\left(2\sum_r\|Y_r\|_{\mathrm{HS}}^2\right)^{1/2}\\
&\le\sqrt{2ED}.
\end{aligned}
\tag{12}
\]

Each residual component occurs twice in the second factor. Since the spin tuple is noncommuting, \(D>0\). Hence

\[
\boxed{E\ge\frac{2A^2}{D},\qquad
\frac{\|F\|^2}{\|L\|^2}\le\frac{SD}{2A^2}.}
\tag{13}
\]

This is the mechanism behind the obstruction. A commuting tuple can approximate \(J\) well in relative Hilbert–Schmidt norm, but its commutator derivatives with respect to the spin generators must then become large. Nearest-point normality identifies the sum of those derivative energies with the required linearized energy.

## Cyclic block approximation

Here is a completely explicit approximation proving \(D=o(S)\). In the magnetic basis \(|m\rangle\), \(m=-j,-j+1,\ldots,j\), write

\[
J_3|m\rangle=m|m\rangle,
\qquad
J_+|m\rangle=a_m|m+1\rangle\quad(m<j),
\qquad
J_+=J_1+iJ_2,
\tag{14}
\]

and \(J_+|j\rangle=0\). With \(R=j+\tfrac12=N/2\), the weights are

\[
a_m=\sqrt{(j-m)(j+m+1)}
=\sqrt{R^2-(m+\tfrac12)^2}
\quad(m<j),
\qquad a_j=0.
\tag{15}
\]

Partition the magnetic labels into \(M\) nonempty consecutive blocks \(B\). Let \(\ell_B\) be the length of \(B\), let \(\mu_B\) be its mean magnetic label, and set \(b_B=a_{\min B}\). On a block of length at least two, let \(U_B\) be the cyclic shift following the increasing magnetic labels and wrapping the last label back to the first. Define

\[
T_B=b_BU_B\quad(\ell_B\ge2),
\qquad
T_B=0\quad(\ell_B=1),
\qquad
T=\bigoplus_B T_B,
\tag{16}
\]

\[
\widetilde C_3=\bigoplus_B\mu_B I_B,
\qquad
\widetilde C_1=\frac{T+T^*}{2},
\qquad
\widetilde C_2=\frac{T-T^*}{2i}.
\tag{17}
\]

The matrix \(T\) is normal, so its real and imaginary parts commute. Both commute with \(\widetilde C_3\), which is scalar on each block. The tuple is traceless: block averaging preserves \(\operatorname{Tr}J_3=0\), and every cyclic shift of length at least two has zero trace. The singleton convention prevents an unwanted diagonal entry.

For Hermitian matrices \(H,K\), \(\|H+iK\|_{\mathrm{HS}}^2=\|H\|_{\mathrm{HS}}^2+\|K\|_{\mathrm{HS}}^2\). Therefore

\[
|J-\widetilde C|^2
=\|J_3-\widetilde C_3\|_{\mathrm{HS}}^2
+\|J_+-T\|_{\mathrm{HS}}^2.
\tag{18}
\]

There are three disjoint kinds of matrix entries in the second norm: original internal edges with weight error \(a_m-b_B\), the \(M-1\) removed edges between adjacent blocks, and one added wrapping edge in each block of size at least two. Thus

\[
\begin{aligned}
|J-\widetilde C|^2
={}&\sum_B\sum_{m\in B}(m-\mu_B)^2
+\sum_{B:\ell_B\ge2}\sum_{m,m+1\in B}(a_m-b_B)^2\\
&+\sum_{\text{interblock }m}a_m^2
+\sum_{B:\ell_B\ge2}b_B^2.
\end{aligned}
\tag{19}
\]

This identity includes a possible final short block and every singleton, with no additional remainder term.

### Equal-size block

For a simple first bound, take blocks of length at most an integer \(L\), all but the last having length \(L\). Then \(M\le N/L+1\), and

\[
|a_m-a_n|^2\le|a_m^2-a_n^2|
=|(m-n)(m+n+1)|\le N|m-n|\le NL
\tag{20}
\]

within a block. This bound remains valid at the endpoints where a derivative of the square root would be singular. The exact variance of consecutive labels is \(\ell_B(\ell_B^2-1)/12\). Since \(a_m,b_B\le R\), (19) yields

\[
D\le|J-\widetilde C|^2
\le\frac{N(L^2-1)}{12}+N^2L+2\left(\frac NL+1\right)R^2.
\tag{21}
\]

Choosing \(L=\lceil\sqrt N\rceil\) proves \(D/S=O(N^{-1/2})\), which already forces the ratio in (13) to vanish.

### Angular block

A mild refinement gives the stated exponent. Define an angle for every magnetic label, including the final label \(j\):

\[
\theta_m=\arccos\frac{m+\tfrac12}{R},
\qquad
m+\tfrac12=R\cos\theta_m,
\qquad
a_m=R\sin\theta_m.
\tag{22}
\]

In particular \(\theta_j=0\) and \(a_j=0\). Partition \([0,\pi]\) into intervals of width at most \(\delta\), using a consistent endpoint convention, and group the magnetic labels by their angle interval. Every occupied interval gives a consecutive magnetic block, and

\[
M\le\frac\pi\delta+1,
\qquad
|m-n|\le R\delta,
\qquad
|a_m-a_n|\le R\delta
\quad(m,n\text{ in one block}).
\tag{23}
\]

The two Lipschitz estimates follow directly from the sine and cosine expressions; they are uniform at both endpoints. Equation (19) now gives

\[
D\le 2NR^2\delta^2+2R^2\left(\frac\pi\delta+1\right).
\tag{24}
\]

The first term bounds the diagonal variance and the internal weight error. The second bounds all removed and added edges. Empty angular intervals contribute nothing, and singleton blocks retain the convention in (16).

Taking \(\delta=N^{-1/3}\) and \(R=N/2\) proves the explicit estimate

\[
\boxed{
D\le B_N:=\frac{1+\pi}{2}N^{7/3}+\frac12N^2,
\qquad
\frac DS=O(N^{-2/3}).
}
\tag{25}
\]

For completeness, diagonalizing the cyclic shifts uses the discrete Fourier basis on each block. If

\[
s_B=\frac1{\ell_B}\sum_{m,m+1\in B}a_m,
\tag{26}
\]

then every such Fourier vector has spin expectation norm squared \(\mu_B^2+s_B^2\). The exact diagonal energy of this candidate basis is therefore

\[
A_{\mathrm{Fourier}}
=\sum_B\left[\ell_B\mu_B^2
+\frac1{\ell_B}\left(\sum_{m,m+1\in B}a_m\right)^2\right].
\tag{27}
\]

Replacing \(b_B\) by \(s_B\) is the optimal cyclic weight in this fixed basis and only improves its approximation error. Neither (25) nor the obstruction requires that this basis maximize \(A\) globally.

## Rank-independent comparison fails

Write \(\varepsilon_N=B_N/S=O(N^{-2/3})\). For all sufficiently large \(N\), \(\varepsilon_N<1\), and every globally nearest tuple satisfies \(A=S-D\ge(1-\varepsilon_N)S\). Combining (13) and (25) gives

\[
\boxed{
\frac{\sum_{i<k}\|[J_i,J_k]\|_{\mathrm{HS}}^2}
{\sum_{i<k}\|[C_i,Y_k]-[C_k,Y_i]\|_{\mathrm{HS}}^2}
\le\frac{\varepsilon_N}{2(1-\varepsilon_N)^2}
=O(N^{-2/3})\longrightarrow0.
}
\tag{28}
\]

Thus no positive constant in (1) can hold uniformly in rank, even for tuples with only three nonzero coordinates. Both numerator and denominator are homogeneous of degree four under \(J\mapsto tJ\), \(C\mapsto tC\). The same obstruction holds for the normalized fuzzy sphere \(X_i=J_i/\sqrt{j(j+1)}\), where \(\sum_iX_i^2=I_N\) and the full commutator energy is \(N/[j(j+1)]\). In this normalization each \(\|X_i\|_{\mathrm{op}}\le1\); diagonal expectations give \(\|C_i\|_{\mathrm{op}}\le1\) and hence \(\|Y_i\|_{\mathrm{op}}\le2\). Thus a fixed operator-width bound alone does not remove the obstruction.

## Exact energy identity

The maximizing-basis description also expresses \(E\) without knowing the maximizing basis explicitly. Set

\[
K_{ab}=\sum_k|(J_k)_{ab}|^2,
\qquad
c_a=(c_{a1},c_{a2},c_{a3}),
\qquad
\Delta_J(T)=\sum_k[J_k,[J_k,T]].
\tag{29}
\]

The Casimir relation gives \(\sum_bK_{ab}=j(j+1)\), and (10) yields

\[
\begin{aligned}
E
&=\sum_{a,b}|c_a-c_b|^2K_{ab}
=\sum_i\operatorname{Tr}(C_i\Delta_JC_i)\\
&=2j(j+1)A-2\sum_{a,b}(c_a\cdot c_b)K_{ab}.
\end{aligned}
\tag{30}
\]

Under the adjoint spin action, \(\operatorname{End}(\mathbb C^N)\) decomposes as one copy of each spin \(\ell=0,1,\ldots,2j\), and \(\Delta_J\) has eigenvalue \(\ell(\ell+1)\) on that summand. If \(P_\ell\) denotes its Hilbert–Schmidt projection, tracelessness removes the scalar summand and

\[
E=\sum_{\ell=1}^{2j}\ell(\ell+1)
\sum_i\|P_\ell C_i\|_{\mathrm{HS}}^2.
\tag{31}
\]

Equations (13) and (25) force this derivative energy divided by \(A\) to diverge at least as a constant times \(N^{2/3}\).

Finally, let \(Q_{ik}=[Y_i,Y_k]\), so \(F=L+Q\). At the spin tuple, the gradient of \(\sum_{i<k}\|[J_i,J_k]\|_{\mathrm{HS}}^2\) is \(4J\): its \(i\)th component is \(2\sum_k[J_k,[J_k,J_i]]=4J_i\). Differentiation in the direction \(C\) and (8) therefore give the exact identities

\[
\boxed{
\operatorname{Re}\langle F,L\rangle=2A,
\qquad
\|Q\|^2=S+E-4A,
\qquad
\operatorname{Re}\langle L,Q\rangle=2A-E.
}
\tag{32}
\]

Since \(A\le S\) while \(E/S\to\infty\), the quadratic residual curvature and its cross term cancel the large linearized energy. This records the cancellation that prevents (1); global nearestness alone cannot exclude it.
