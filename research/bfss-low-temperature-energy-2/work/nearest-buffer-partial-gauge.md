# Nearest buffer partial gauge

The row buffer construction can be strengthened to produce an actual gauge representative whose far core field is intrinsically horizontal at its final diagonal background. The required smallness is a row operator norm that is an algebra norm and dominates the global operator norm. Trimming all offcell spatial rows supplies this norm at the same logarithmic rank cost as the previous far-row construction.

The conclusion is existence in a gauge-saturated slice. The proof does not claim an injective chart with a single generator in the far color plane. Nor does it compare the physical kinetic form, measure, or interactions with the retained weak and buffer field. The [entry](../ENTRY.md) was read in full, and the Markdown style skill was applied. This new deduction has not undergone independent review.

## Fixed core geometry

Let \(P=\sum_{p=1}^mP_p\) be an orthogonal decomposition of a core color space, and let \(Q=1-P\) be a retained buffer. Empty core cells may be omitted. Fix vectors \(c_p\in\mathbb R^9\), a scale \(\rho>0\), and a symmetric collection of far cell pairs

\[
\mathcal E=\{\{p,q\}:|c_p-c_q|\ge\rho\}.
\tag{1}
\]

The argument also works for any symmetric subcollection of this set. Its complement among distinct cell pairs is called near. All cell projections and the pair collection remain fixed in the argument.

Write the core compression of the actual Hermitian tuple as

\[
P X_I P=b_I+U_I,
\qquad
b_I=\bigoplus_p(c_{p,I}P_p+B_{p,I}),
\qquad
P_pU_IP_p=0.
\tag{2}
\]

The buffer compression and core-buffer rectangles of \(X\) are unrestricted. The initial internal width satisfies

\[
\max_{p,I}\|B_{p,I}\|_{\rm op}\le e_0\rho,
\qquad e_0\le1/96.
\tag{3}
\]

For an arbitrary core matrix \(A\), and for a spatial tuple \(T\), respectively define

\[
\begin{aligned}
\|A\|_*&=\sqrt m\,\max_p\|P_pA\|_{\rm op},\\
\|T\|_*&=\sqrt m\,\max_p
\|(P_pT_1,\ldots,P_pT_9)\|_{\rm op}.
\end{aligned}
\tag{4}
\]

Both dominate the corresponding global operator norm, including the global spatial stacked norm in the tuple case. Assume

\[
u_0:=\|U\|_*\le\rho/10000.
\tag{5}
\]

No upper bound on the distances between the scalar centers is imposed.

## Row algebra

For core matrices \(A,B\), equation (4) gives

\[
\|AB\|_*
\le\sqrt m\max_p\|P_pA\|_{\rm op}\|B\|_{\rm op}
\le\|A\|_*\|B\|_*.
\tag{6}
\]

The same proof, using the spatial stacked operator, gives

\[
\|AT\|_*\le\|A\|_*\|T\|_*,
\qquad
\|TA\|_*\le\|T\|_*\|A\|_*,
\qquad
\|[A,T]\|_*\le2\|A\|_*\|T\|_*.
\tag{7}
\]

For the first inequality, use
\(\|P_pA(T_1,\ldots,T_9)\|\le\|P_pA\|\|(T_1,\ldots,T_9)\|\).
For the second, right multiplication is the diagonal repetition of \(A\) on the spatial domain.

Taking the diagonal cell part, the offcell part, or the far part is contractive in this norm. At each row these operations restrict the domain to a fixed direct sum of cell spaces. The near restriction is contractive for the same reason. The norm of the identity in (4) is \(\sqrt m\); no normalized identity bound is used below.

## Horizontal projection and gauge inverse

For a current block-diagonal background \(b\), define the real Hermitian gauge map

\[
\mathcal G_b\xi=i[\xi,b],
\tag{8}
\]

with Hermitian generators \(\xi\) supported on \(\mathcal E\). This map preserves each far rectangle. Its Hilbert–Schmidt orthogonal horizontal projector is \(\Pi_b\), acting only on the far spatial tuple space. Write

\[
\mathcal V_b=1-\Pi_b,
\qquad
\mathcal R_b=(\mathcal G_b^*\mathcal G_b)^{-1}\mathcal G_b^*.
\tag{9}
\]

The row computation in [nearest buffer normal width](nearest-buffer-normal-width.md), equations (21)–(27), applies whenever

\[
\max_{p,I}\|B_{p,I}\|_{\rm op}\le e\rho,
\qquad e\le1/48.
\tag{10}
\]

It gives the following simultaneous row bounds, hence the same bounds in (4):

\[
\begin{aligned}
\|\Pi_bT\|_*&<3\|T\|_*,\\
\|\mathcal V_bT\|_*&<2\|T\|_*,\\
\|\mathcal R_bT\|_*&<2\rho^{-1}\|T\|_*.
\end{aligned}
\tag{11}
\]

The second bound is the norm of the correction term in the projector proof: its constant is at most \(90/47<2\), before adding the identity. For the third, normalize each pair operator by its scalar gap \(g_{pq}=|c_p-c_q|\). The normalized divergence has row norm at most \(1+12e\), the normalized inertia inverse has norm at most \((1-12e-36e^2)^{-1}\), and the remaining right multiplication by \(g_{pq}^{-1}\) costs at most \(\rho^{-1}\). Their product is at most \(80/(47\rho)<2/\rho\).

In particular, for a vertical tuple \(V=\mathcal V_bT\), the Hermitian far generator

\[
\xi=-\mathcal R_bV
\tag{12}
\]

satisfies

\[
\mathcal G_b\xi=-V,
\qquad
\|\xi\|_*\le2\|V\|_*/\rho.
\tag{13}
\]

The common factors of \(i\) in the gauge map cancel in the projector and do not affect these norm estimates.

## Moving-background leakage

Suppose \(b'=b+\delta b\) is another diagonal cell background satisfying (10), with the same fixed centers and gaps. Set

\[
h=\max_{p,I}\|\delta b_{p,I}\|_{\rm op}.
\tag{14}
\]

If a far tuple \(T\) is horizontal at \(b\), then

\[
\boxed{
\|\mathcal V_{b'}T\|_*
\le24\frac h\rho\|T\|_*.
}
\tag{15}
\]

To see this, use the normalized rectangular operators
\(\widehat D_{pq,I}=(b_{p,I}\,\cdot-\cdot\,b_{q,I})/g_{pq}\).
The old normalized divergence of \(T\) vanishes. Its new divergence is therefore

\[
\sum_I
\frac{\delta b_{p,I}T_{pq,I}-T_{pq,I}\delta b_{q,I}}{g_{pq}}.
\tag{16}
\]

In each stacked row, the left term costs at most \(9h/\rho\) and the right term at most \(3h/\rho\). Thus (16) has norm at most \(12h/\rho\) times the input row norm. Reconstructing a vertical tuple from normalized divergence costs at most

\[
\frac{1+6e}{1-12e-36e^2}
\le\frac{72}{47}<2.
\tag{17}
\]

This proves (15). Neither \(T\) nor \(\delta b\) is assumed to commute inside a cell. The old scalar center normalization is kept fixed even if the cell traces change.

## One gauge step

Let \(u=\|U\|_*\), let

\[
V=\mathcal V_b(U_{\mathcal E}),
\qquad v=\|V\|_*,
\qquad \xi=-\mathcal R_bV,
\qquad x=\|\xi\|_*.
\tag{18}
\]

The bounds \(v\le4u\) and \(x\le2v/\rho\) will be sufficient; the sharper second bound in (11) is not needed for the bootstrap.

Conjugate by \(e^{i\xi}\). Since its first commutator with \(b\) is \(-V\), write the exact result as

\[
e^{i\xi}(b+U)e^{-i\xi}
=b+U-V+E.
\tag{19}
\]

The algebra estimates (6)–(7) control the entire commutator series. All terms involving the possibly large \(b\) start with its already controlled first commutator \(-V\). Explicitly,

\[
\begin{aligned}
\|E\|_*
&\le(e^{2x}-1)u
+\frac{e^{2x}-1-2x}{2x}v\\
&\le x e^{2x}(2u+v).
\end{aligned}
\tag{20}
\]

At \(x=0\), the quotient is interpreted continuously as zero. If \(u\le\rho/100\), then \(v\le4u\) implies \(x\le8u/\rho\le0.08\), and consequently

\[
\boxed{\|E\|_*\le20uv/\rho.}
\tag{21}
\]

Split the new tuple using the fixed cell projections:

\[
b'=b+E_{\rm diag},
\qquad
U'=U-V+E_{\rm off}.
\tag{22}
\]

The far part of \(U-V\) is horizontal at \(b\). Assuming both \(b,b'\) satisfy (10), apply (15), then the elementary bound \(\|\mathcal V_{b'}\|<2<4\), to obtain

\[
\begin{aligned}
v':=\|\mathcal V_{b'}U'_{\mathcal E}\|_*
&\le24\frac{\|E\|_*}{\rho}(u+v)+4\|E\|_*\\
&\le6\|E\|_*,
\end{aligned}
\tag{23}
\]

where the last inequality uses \(v\le4u\) and \(u\le\rho/100\). Here \(h\le\|E_{\rm diag}\|_*\le\|E\|_*\), so no factor depending on the number of cells is introduced. Together, (21)–(23) give

\[
\boxed{
v'\le120uv/\rho,
\qquad
\|U'\|_*\le u+v+20uv/\rho.
}
\tag{24}
\]

## Convergent removal

Start with (2), and repeat (18)–(22), writing \(b_k,U_k,V_k,\xi_k,E_k\). Under (3), (5), the following bootstrap holds at every finite step:

\[
\begin{aligned}
u_k:=\|U_k\|_*&\le10u_0,\\
v_k:=\|V_k\|_*&\le2^{-k}v_0,\qquad v_0\le4u_0,\\
\max_{p,I}\|b_{k,p,I}-b_{0,p,I}\|_{\rm op}
&\le1600u_0^2/\rho.
\end{aligned}
\tag{25}
\]

Indeed, \(u_k\le10u_0\le\rho/1000\), so (24) gives
\(v_{k+1}\le0.12v_k\le v_k/2\).
The accumulated changes obey

\[
\begin{aligned}
\sum_kv_k&\le2v_0\le8u_0,\\
\sum_k\|E_k\|_*
&\le\frac{20}{\rho}(10u_0)(8u_0)
=1600u_0^2/\rho\le0.16u_0.
\end{aligned}
\tag{26}
\]

Consequently \(u_k\le u_0+8u_0+0.16u_0<10u_0\). Also

\[
e_0+\frac{1600u_0^2}{\rho^2}
\le\frac1{96}+0.000016<\frac1{48},
\tag{27}
\]

so the diagonal background remains within (10), including after each individual step. This closes the bootstrap.

The generators have summable row norm:

\[
\sum_k\|\xi_k\|_*
\le\frac2\rho\sum_kv_k
\le16u_0/\rho.
\tag{28}
\]

Their successive exponentials therefore converge to a core unitary \(S\). Expanding each exponential after subtracting its identity term and using (6) gives

\[
\|S-1_P\|_*
\le\exp\!\left(\sum_k\|\xi_k\|_*\right)-1
\le32u_0/\rho.
\tag{29}
\]

This argument uses only products of nonconstant exponential terms; it does not replace the identity norm in (4) by one. The same summability also proves convergence in the ordinary operator norm.

The limits \(b_\infty,U_\infty\) satisfy

\[
\boxed{
S(PXP)S^\dagger=b_\infty+U_\infty,\qquad
\mathcal G_{b_\infty}^*(U_{\infty,\mathcal E})=0,
\qquad
\|U_\infty\|_*\le10u_0.
}
\tag{30}
\]

The last relation implies
\(\max_I\|U_{\infty,I}\|_{\rm op}\le10u_0\).
Each far rectangle is horizontal relative to the **actual final** diagonal cell tuple \(b_\infty\), whose internal width still satisfies (10).

## Buffer covariance

Extend \(S\) to the full color space by \(S_{\rm full}=S+Q\). Since this unitary preserves \(P\) and \(Q\),

\[
\begin{aligned}
P S_{\rm full}X S_{\rm full}^\dagger P
&=S(PXP)S^\dagger,\\
P S_{\rm full}X S_{\rm full}^\dagger Q
&=S(PXQ),\\
Q S_{\rm full}X S_{\rm full}^\dagger Q
&=QXQ.
\end{aligned}
\tag{31}
\]

Thus the complete buffer-incident coordinate space is invariant under the gauge transformation. Arbitrarily large buffer fields do not enter the core slice equation. If a determinant-one representative is desired, multiply \(S_{\rm full}\) by a scalar phase; this does not change its conjugation action.

This is a kinematic covariance statement. The buffer rectangles can still contribute to the orbit metric, kinetic density, and fermionic charge in a physical change of coordinates.

## Nearest-point realization

Apply the exterior-buffer and cell construction of [nearest buffer normal width](nearest-buffer-normal-width.md), with cell diameter \(a\rho\), but strengthen its row map to include **all distinct cell pairs**:

\[
\mathcal R_p=(P_pY_IP_q)_{(q\ne p,I)}.
\tag{32}
\]

Trim its left singular values above \(\tau=u_0/\sqrt m\). The same Hilbert–Schmidt counting proof gives

\[
q_1\le\frac{m|Y|^2}{u_0^2}.
\tag{33}
\]

After bilateral core compression, every complete offcell spatial row has norm at most \(\tau\); hence the actual core \(U\) satisfies \(\|U\|_*\le u_0\). The internal width is at most \(147a\rho\). Take

\[
a\le1/14112,\qquad
u_0=K/10,\qquad
K=\eta\rho,\qquad 0<\eta\le1/1000.
\tag{34}
\]

Then (3), (5) hold, and (30) produces an actual gauge representative with total core offcell width at most \(K\). Its row-buffer rank satisfies

\[
q_1\le\frac{100m|Y|^2}{K^2}.
\tag{35}
\]

With the previous logarithmic choices

\[
L=\log(\mathrm e+D),\qquad
R=\sqrt L,\qquad
\rho=D/L^{1/\nu},\qquad
|Y|^2\le\varepsilon ND^2,
\tag{36}
\]

the retained color dimension is therefore bounded by

\[
\boxed{
\dim_{\mathbb R}E_{\rm ret}
\le N+\bigl[A(1+2a)^\nu+2\bigr]\frac{N^2}{L}
+C a^{-9}\eta^{-2}\varepsilon N^2L^{\,9/2+11/\nu}.
}
\tag{37}
\]

The numerical constant changes from the earlier linear-projection construction, while the logarithmic power is unchanged. A polynomially small residual again makes the final term \(o(N^2/L)\).

After conjugation, retain the near rectangles in the same fixed block mask and all buffer-incident rectangles. Only the buffer-incident space is invariant under the gauge action: near and far fields can mix during the iteration. The final retained dimension count remains valid because the cell ranks and coordinate mask are fixed. No claim is made that the far and retained physical Hamiltonians factor.

## Chart boundary

The proof gives an actual gauge representative satisfying the moving intrinsic far constraint. It removes the specific gap between a bounded linear horizontal projection and existence of a corresponding nonlinear gauge representative for these row-trimmed configurations.

The unitary \(S\) is a limit of products of exponentials of far generators. Its logarithm can contain near or diagonal directions produced by commutators. Thus this proof alone does not establish a one-to-one coordinate map parametrized by a single far generator, compute a Faddeev–Popov determinant, or control a chart multiplicity.

Furthermore, the retained near rectangles form a coordinate space that need not be a Lie subalgebra, and the full buffer-incident field need not be small. Their physical interactions and the shared gauge constraint remain present. The intrinsic normal projection used here is defined by the diagonal core tuple \(b_\infty\); it is not the normal projector at a background enlarged by every retained offblock field. These are the remaining distinctions between the gauge-saturation lemma and a complete interacting heat transfer.
