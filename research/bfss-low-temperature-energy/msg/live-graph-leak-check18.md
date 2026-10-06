# Independent graph leakage check

This analytic review checks all ten claims in [the graph leakage note](live-graph-leak18.md) directly. It does not use a moving-frame or gauge-localization argument.

## Convention

Let \(E\) be a fixed undirected graph on \(N\) color indices, without loops, and let \(\mathcal F\) be the set of ordered distinct pairs outside \(E\). The Hermitian tuple \(S=(S_I)\) is supported on \(E\) and the diagonal; the Hermitian tuple \(F=(F_I)\) is supported on \(\mathcal F\). Write \(S=S^{\mathrm{diag}}+T\), with \(S^{\mathrm{diag}}\) diagonal and \(T\) off diagonal. The reference commuting background in the source is denoted \(D^0\) below; thus the actual matrix tuple is \(X=D^0+S+F\). Set

\[
 b_{ik}^2=\sum_I|T_{I,ik}|^2,
 \qquad a_k^2=\sum_i b_{ki}^2,
 \qquad a_*^2=\max_k a_k^2,
 \qquad \Delta=\max_k\deg(k).
\]

For a fast pair, let \(C_{ij}=\mathcal N(i)\cap\mathcal N(j)\), \(c_{ij}=|C_{ij}|\), and \(\mu=\max_{(i,j)\in\mathcal F}c_{ij}\), with \(\mu=0\) when there is no fast pair. Tuple norms are \(\|F\|^2=\sum_I\|F_I\|_{\mathrm{HS}}^2\); commutator norms are \(\|B\|_\Lambda^2=\sum_{I<J}\|B_{IJ}\|_{\mathrm{HS}}^2\). The HS norm sums over ordered color pairs. In particular, opposite off-diagonal orientations are both included.

## Slow commutator

**Verified.** For \(\mathcal L=P_{\mathcal F}[S,S]\),

\[
 \boxed{
 \|\mathcal L\|_\Lambda^2
 \le \sum_{(i,j)\in\mathcal F}c_{ij}
       \sum_{k\in C_{ij}}b_{ik}^2b_{kj}^2
 \le \mu\sum_k a_k^4
 \le \mu a_*^2\|T\|^2.}
\]

There is no extra factor of two. Indeed, with \(t_{ik}=(T_{I,ik})_I\), the fast entry is

\[
 \mathcal L_{ij}=\sum_{k\in C_{ij}}t_{ik}\wedge t_{kj}.
\]

The diagonal part of \(S\) contributes zero to this fast entry. For complex flavor vectors,

\[
 \|u\wedge v\|^2
 =\|u\|^2\|v\|^2-|\langle u,v\rangle|^2
 \le\|u\|^2\|v\|^2.
\]

Cauchy–Schwarz over the common neighbor gives the first inequality. For the second, remove the fast-pair restriction after replacing \(c_{ij}\) by \(\mu\), and use

\[
 \sum_{i,j}b_{ik}^2b_{kj}^2=a_k^4.
\]

The last inequality follows from \(\sum_k a_k^2=\|T\|^2\). Also \(\mu\le\Delta\). If \(\mu=0\), the slow commutator has no fast leakage.

## Geometric example

Take the actual geometric graph with a slow pair when \(|d_i-d_j|\le R\), where \(d_i\in\mathbb R^9\) and \(R>0\). Choose \(R/2<h<R\). Put one endpoint at \(-h e_9\), another at \(+h e_9\), and \(m\) intermediates at zero. Only the endpoint pair is fast. The intermediates form a slow clique, so the geometric graph is not literally \(K_{2,m}\); its allowed matrix support contains the selected \(K_{2,m}\) edges.

Set \(T_{1,pk}=t\) and \(T_{2,kq}=t\) for every intermediate \(k\), include the Hermitian transpose entries, and set all other entries to zero. Every intermediate contributes the same wedge to the endpoint pair. Hence

\[
 \|\mathcal L\|_\Lambda^2=2m^2t^4
 =\sum_{(i,j)\in\mathcal F}c_{ij}
       \sum_{k\in C_{ij}}b_{ik}^2b_{kj}^2.
\]

Thus the common-neighbor Cauchy–Schwarz coefficient is attained by actual geometric matrices.

To test the final row-amplitude bound, instead take three clusters \(A,C,B\), each of size \(m\), at \(-h e_9,0,+h e_9\). All \(A\)-\(B\) pairs are fast, and all other distinct pairs are slow. Set every \(A\)-\(C\) entry of \(T_1\) and every \(C\)-\(B\) entry of \(T_2\) equal to \(t/\sqrt m\), together with their Hermitian transpose entries. Then

\[
 \mu=m,\qquad \Delta=3m-1,\qquad
 a_A^2=a_B^2=t^2,\qquad a_C^2=2t^2,
 \qquad \|T\|^2=4mt^2.
\]

Every fast \(A\)-\(B\) commutator entry equals \(t^2\), and the reverse entry equals \(-t^2\). Consequently,

\[
 \|\mathcal L\|_\Lambda^2=2m^2t^4,
 \qquad
 \frac{\|\mathcal L\|_\Lambda^2}{a_*^2\|T\|^2}=\frac m4.
\]

The first bound is again saturated. Growth with \(\mu\), or a comparable graph quantity, cannot be removed from the final estimate merely by imposing a uniform row-amplitude cap. This example already lies in one spatial dimension. Small distinct perturbations preserve every slow/fast decision because both distance inequalities are strict.

## Mixed commutator

**Verified.** Define

\[
 B_{IJ}=[S_I,F_J]+[F_I,S_J],\qquad
 W_{ik}=b_{ik},\qquad
 X_{ij}=\Bigl(\sum_I|F_{I,ij}|^2\Bigr)^{1/2},
 \qquad f_k^2=\sum_j X_{kj}^2.
\]

Both scalar matrices \(W\) and \(X\) are symmetric and nonnegative. For the contribution \(B^T\) involving \(T\), the wedge triangle inequality gives

\[
 |B^T_{ij}|_{\Lambda^2}\le(WX+XW)_{ij}.
\]

Therefore,

\[
 \boxed{
 \|B^T\|_\Lambda
 \le2\|W\|_{\mathrm{op}}\|F\|
 \le2\sqrt\Delta\,a_*\|F\|.}
\]

The last step uses \(\|W\|_{\mathrm{op}}\le\max_i\sum_k W_{ik}\le\sqrt\Delta\,a_*\). This is the full, unprojected mixed bound asserted in the source. A localized refinement is

\[
 \boxed{
 \|B^T\|_\Lambda^2
 \le4\sum_k f_k^2\sum_i\deg(i)b_{ik}^2
 \le4\Delta\sum_k a_k^2f_k^2.}
\]

Indeed, rowwise Cauchy–Schwarz yields

\[
 \|WX\|_{\mathrm{HS}}^2
 \le\sum_k f_k^2\sum_i\deg(i)b_{ik}^2,
\]

and symmetry gives \(\|WX+XW\|_{\mathrm{HS}}\le2\|WX\|_{\mathrm{HS}}\). Both displayed bounds therefore hold after either \(P_{\mathrm s}\) or \(P_{\mathcal F}\), by contraction of the corresponding orthogonal support projection.

For the diagonal contribution, write \(s_i=(S^{\mathrm{diag}}_{I,ii})_I\) and \(v_{ij}=(F_{I,ij})_I\). There is the exact identity

\[
 B^D_{ij}=(s_i-s_j)\wedge v_{ij},
\]

so

\[
 \|P_{\mathcal F}B^D\|_\Lambda^2
 =\sum_{(i,j)\in\mathcal F}
   \left(|s_i-s_j|^2|v_{ij}|^2
   -|\langle s_i-s_j,v_{ij}\rangle|^2\right).
\]

With \(\rho=\max_{(i,j)\in\mathcal F}|s_i-s_j|\), the full estimate is

\[
 \boxed{
 \|P_{\mathcal F}B\|_\Lambda
 \le(\rho+2\|W\|_{\mathrm{op}})\|F\|.}
\]

## Mixed sharpness

The constants \(2\) and \(4\) in the mixed bounds are attained by an actual geometric graph. Put

\[
 d_1=0,\quad d_2=(R/10)e_9,\quad
 d_3=3Re_9,\quad d_4=(31R/10)e_9.
\]

The slow graph consists of the two pairs \(12\) and \(34\). Let

\[
 \sigma_x=\begin{pmatrix}0&1\\1&0\end{pmatrix},
 \qquad \sigma_z=\begin{pmatrix}1&0\\0&-1\end{pmatrix},
\]

\[
 T_1=t(\sigma_z\otimes\sigma_x)
 =t\begin{pmatrix}
 0&1&0&0\\1&0&0&0\\0&0&0&-1\\0&0&-1&0
 \end{pmatrix},
 \qquad
 F_2=f(\sigma_x\otimes I_2)
 =f\begin{pmatrix}
 0&0&1&0\\0&0&0&1\\1&0&0&0\\0&1&0&0
 \end{pmatrix},
\]

with every other flavor component zero. These matrices anticommute. Their commutator is supported on the fast pairs \(14\) and \(23\), and

\[
 \|P_{\mathcal F}B\|_\Lambda^2=16t^2f^2,
 \qquad \|F\|^2=4f^2,
 \qquad \|W\|_{\mathrm{op}}=|t|,
 \qquad \Delta=1.
\]

Every row has \(a_i^2=t^2\) and \(f_i^2=f^2\). Both the spectral mixed bound and the localized mixed bound are equalities. Subtracting the mean from the four geometric centers leaves the graph unchanged if a traceless center convention is desired.

## Quartic comparison

**Verified with unchanged kinetic and fermionic terms.** Let \(X=D^0+S+F\), \(\mathcal C=[X,X]\), \(\mathcal L=P_{\mathcal F}[S,S]\), and \(\mathcal C_{\mathrm{cut}}=\mathcal C-\mathcal L\). The fixed diagonal background does not alter \(\mathcal L\), since its commutator with \(S\) has only slow support. Define

\[
 V=\frac N2\|\mathcal C\|_\Lambda^2,
 \qquad V_{\mathrm{cut}}=\frac N2\|\mathcal C_{\mathrm{cut}}\|_\Lambda^2.
\]

For \(0<\theta<1\), Young's inequality applied to \(\mathcal C=\mathcal C_{\mathrm{cut}}+\mathcal L\) gives

\[
 \boxed{
 V\ge(1-\theta)V_{\mathrm{cut}}
 -\frac N2(\theta^{-1}-1)\|\mathcal L\|_\Lambda^2.}
\]

If \(a_i\le A\) for every row on the configuration region under consideration, then

\[
 \frac N2(\theta^{-1}-1)\|\mathcal L\|_\Lambda^2
 \le\frac{N^2}{2}(\theta^{-1}-1)\mu A^4
 =:E_\theta.
\]

These are pointwise multiplication inequalities in the fixed frame. On a common quadratic-form core supported in that region, adding the same kinetic term \(K\) and fermionic term \(H_{\mathrm{fer}}\) to both sides yields the all-state statement

\[
 H=K+H_{\mathrm{fer}}+V
 \ge K+H_{\mathrm{fer}}+(1-\theta)V_{\mathrm{cut}}-E_\theta.
\]

It does not in general yield \(H\ge(1-\theta)H_{\mathrm{cut}}-E_\theta\), because the latter also requires control of \(\theta(K+H_{\mathrm{fer}})\). Without a uniform row cap, the same comparison holds with the displayed configuration-dependent leakage bound as a multiplication error. No cutoff differentiation, moving-frame extension, gauge localization, or final energy estimate follows from this pointwise calculation alone.

## Final disposition

All ten numbered claims pass. Claims 1–2, 4–5, 7, and 9–10 are verified by the calculations above. The remaining checks are as follows.

* **Claim 3: pass.** A graph has no common neighbor at any fast pair exactly when every connected component is a clique. If a component is not complete, an induced length-two path exists; putting its two edges in separate Hermitian spatial matrices gives a nonzero fast commutator entry. Thus universal closure and \(\mu=0\) are equivalent.
* **Claim 6: pass.** Expanding \([D^0+S+F,D^0+S+F]\) produces exactly the two linear terms, \([S,S]\), \(B\), and \([F,F]\). The first linear term has slow support and the second has fast support. Orthogonal support projection gives the displayed potential decomposition. Since \(d_i-d_j\) is real, the stated exterior-product identity for the fast linear term is exact. Its threshold gap applies only to the flavor component perpendicular to \(d_i-d_j\).
* **Claim 8: pass.** On the geometric path, adjacent edges alternate between \(T_1\) and \(T_2\). Each unordered distance-two endpoint pair has exactly one common neighbor and one commutator entry of magnitude \(t^2\), together with its negative reverse entry. There are \(N-2\) such pairs and no other nonzero entries. Hence \(\|L\|_\wedge^2=2(N-2)t^4\), giving leakage potential \(N(N-2)t^4\). For \(N\ge3\), \(\Delta=2\) and \(\mu=1\).

## Consolidated comparison check

The conventions, decomposition, leakage bound, and mixed bound in equations (1)–(6) of [the consolidated note](live-graph-bound18.md) agree with the checked formulas above. In that notation, \(s_i^A=a_i^2\), \(s_i^Y=f_i^2\), and multiplication by \(-i\) preserves every Hilbert–Schmidt norm. In particular, the variable diagonal part of \(B=D+A\) contributes no slow output to the mixed commutator. The original Gauss constraint is unchanged; no algebra of independent graph Gauss generators is being asserted.

The additional Gram cap \(G_Y:=\sum_IY_I^2\le\tau^2I\) implies both \(s_i^Y=(G_Y)_{ii}\le\tau^2\) and \(\operatorname{Tr}G_Y^2\le N\tau^4\). For Hermitian \(Y_I\),

\[
 \sum_{I<J}\|[Y_I,Y_J]\|_{\mathrm{HS}}^2
 =\operatorname{Tr}G_Y^2-\sum_{I,J}\operatorname{Tr}(Y_IY_JY_IY_J)
 \le2\operatorname{Tr}G_Y^2
 \le2N\tau^4.
\]

The middle inequality follows from \(|\operatorname{Tr}(Y_IY_JY_IY_J)|\le\operatorname{Tr}(Y_I^2Y_J^2)\), summed over \(I,J\). Orthogonality of slow and fast output, followed by Young's inequality only within the fast output, therefore verifies the consolidated equation (15):

\[
 V_{\mathrm o}\le N^2\left[
 \frac{1+a}{2}\mu\sigma^4
 +2\Delta\sigma^2\tau^2
 +(1+a^{-1})\tau^4
 \right],\qquad a>0.
\]

There is a stronger comparison error if the slow–slow leakage is retained in the reference. Define

\[
 C_{\mathrm{err}}
 =P_{\mathrm s}\bigl(-i([A,Y]+[Y,A])\bigr)
 +P_{\mathrm f}\bigl(-i[Y,Y]\bigr).
\]

Its two displayed arrays have orthogonal color output. Thus, on the simultaneous caps \(s_i^A\le\sigma^2\) and \(G_Y\le\tau^2I\),

\[
 \begin{aligned}
 \|C_{\mathrm{err}}\|_\wedge^2
 &\le4\Delta\sum_i s_i^A s_i^Y+2N\tau^4\\
 &\le4N\Delta\sigma^2\tau^2+2N\tau^4,
 \end{aligned}
\]

and hence

\[
 \boxed{
 V_{\mathrm{err}}:=\frac N2\|C_{\mathrm{err}}\|_\wedge^2
 \le N^2\bigl(2\Delta\sigma^2\tau^2+\tau^4\bigr).
 }
\]

There is no common-neighbor term in this bound because \(P_{\mathrm f}(-i[A,A])\) has not been deleted. Explicitly, the retained commutator array is

\[
 C_{\mathrm{ret}}
 =-i[B,B]
 +P_{\mathrm f}\bigl(-i([B,Y]+[Y,B])\bigr)
 +P_{\mathrm s}\bigl(-i[Y,Y]\bigr).
\]

For the same cubic Clifford map \(W(\cdot)\) used in the consolidated note, let \(Q_{\mathrm{ret}}=Q-W(C_{\mathrm{err}})\) and define the reference by its positive averaged-square form. Since \(16^{-1}\sum_\alpha W_\alpha(C_{\mathrm{err}})^2=V_{\mathrm{err}}\), vector-valued Young's inequality gives

\[
 H_{N,m}\ge(1-\theta)H_{\mathrm{ret}}+M_m
 -(\theta^{-1}-1)N^2\bigl(2\Delta\sigma^2\tau^2+\tau^4\bigr),
 \qquad 0<\theta<1.
\]

This assertion uses the full supercharge column; it is not obtained by rescaling the bare kinetic and fermionic terms separately. All original bosonic coordinates and fermion generators remain in that column. The reference retains interacting terms and has no asserted tensor-product trace or decoupled spectrum.

For the domain statement, take a fixed open cap region and start with the ambient compactly supported smooth core in that region. The cap makes the error column a bounded multiplication map from the state Hilbert space to the sixteen-component column Hilbert space. Therefore the core graph norms of \(Q\) and \(Q_{\mathrm{ret}}\) are equivalent, and the inequality extends to their common Dirichlet form closure. The same argument applies to the leakage-only comparison using its slow row cap. A positive mass term can be added by its closed form sum. Restricting expectations to physical singlets is valid when such vectors belong to the common domain; this does not prove that the fixed cap defines a nonempty invariant localization or an invariant reference operator. The consolidated note makes exactly this distinction, so no algebraic or domain correction is needed.

The final retained-leakage appendix, equations (16)–(18), also passes. Its parameter is \(\vartheta=1-\theta\), so the error coefficient \(\vartheta/(1-\vartheta)\) agrees with the preceding formula. For \(\tau^2=L_0^2/r\) and \(\vartheta=1-r^{-1/2}\), the factor \(\vartheta/(1-\vartheta)=\sqrt r-1\le\sqrt r\) gives exactly the stated allowance \(2\Delta\sigma^2L_0^2r^{-1/2}+L_0^4r^{-3/2}\) after division by \(N^2\). No correction is needed to the endpoint or its stated scope.

No correction to the source formulas or their stated fixed-frame scope is necessary.
