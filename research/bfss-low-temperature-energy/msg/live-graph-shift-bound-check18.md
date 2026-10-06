# Graph shift bound check

This note addresses the [graph leakage shift task](live-graph-shift-task18.md), after reading the full entry and problem. It proves the shift's orientation, square completion, matrix Gram bound, and physical Hilbert derivative bound directly on the actual nine Hermitian BFSS matrices. The graph is fixed throughout. No frozen canonical graph source is edited or re-audited here.

The main bounds, with the notation below, are

$$
\boxed{
\rho(Y_0)\le\frac{\Delta\sigma^2}{r},\qquad
\max_i\sum_j|L_{ij}|_{\wedge}^2\le\mu\sigma^4,\qquad
\|D_A Y_0\|_{\mathrm{phys}\to\mathrm{phys}}
\le\frac{2\sqrt\mu\,\sigma}{r}.
}
$$

Thus the proposed $\sqrt\Delta$ derivative bound is valid and can be sharpened to $\sqrt\mu$. An independent checker verified these constants, the physical metric, the Hermitian orientation, and the square-completion sign. The diagonal derivative and the combined slow derivative were independently checked as well.

## Convention

Fix an undirected slow graph on the color set, with open neighborhood $\mathcal N(i)$, maximum degree $\Delta$, and

$$
\mathcal C_{ij}=\mathcal N(i)\cap\mathcal N(j),\qquad
c_{ij}=|\mathcal C_{ij}|,\qquad
\mu=\max_{(i,j)\,\mathrm{fast}}c_{ij}.
$$

The fast support is the complement off the diagonal. An empty maximum is zero. Every spatial tuple has nine components. Let $A_I$ be Hermitian, supported on slow off-diagonal entries. Let $D_I=\operatorname{diag}(d_{1,I},\ldots,d_{N,I})$ be the actual diagonal tuple, not a frozen approximation, and put $d_{ij}=d_i-d_j\in\mathbb R^9$. On the configuration region under consideration, assume

$$
|d_{ij}|\ge r>0\quad\text{for every fast pair},\qquad
s_i^A:=\sum_{I,k}|(A_I)_{ik}|^2\le\sigma^2\quad\text{for every }i.
$$

Set $a_{ik}=((A_I)_{ik})_{I=1}^9\in\mathbb C^9$, $b_{ik}=|a_{ik}|$, and $W_{ik}=b_{ik}$. Hermiticity makes $W$ real, symmetric, and entrywise nonnegative. In particular,

$$
\sum_k W_{ik}^2=s_i^A,\qquad
\sum_k W_{ik}\le\sqrt{\deg(i)}\sqrt{s_i^A}\le\sqrt\Delta\,\sigma,
\qquad \|W\|_{\mathrm{op}}\le\sqrt\Delta\,\sigma.
$$

Define the Hermitian two-form array and the proposed shift by

$$
L_{IJ}=P_{\mathrm f}(-i[A_I,A_J]),\qquad
(Y_0)_{ij}=i\frac{\iota_{d_{ij}}L_{ij}}{|d_{ij}|^2}
\quad\text{on fast pairs},
$$

and set $Y_0=0$ on slow pairs and the diagonal. Here $L_{ij}$ is the spatial two-form with coefficients $(L_{IJ})_{ij}$ for $I<J$, extended by antisymmetry, and

$$
(\iota_d L)_J=\sum_I d_I L_{IJ},\qquad
(d\wedge y)_{IJ}=d_Iy_J-d_Jy_I.
$$

The two-form norm sums over $I<J$, whereas Hilbert–Schmidt norms sum over all ordered color pairs. For a Hermitian tuple $H$, the physical norm is

$$
\|H\|_{\mathrm{phys}}^2=\sum_I\operatorname{Tr}H_I^2
=\sum_{I,i,j}|(H_I)_{ij}|^2.
$$

For a normalized real root basis with $(H_I)_{ij}=(x_{I,ij}+iy_{I,ij})/\sqrt2$, the contribution of the unordered root is $\sum_I(x_{I,ij}^2+y_{I,ij}^2)=2\sum_I|(H_I)_{ij}|^2$. Thus the ordered-entry norm is exactly the orthonormal real-coordinate norm; no additional factor of two or $\sqrt2$ is required. All nine spatial directions remain present.

## Orientation and square completion

**Claim 1.** The shift is a Hermitian traceless fast tuple and is spatially transverse at every fast root.

Since $L_{ji}=\overline{L_{ij}}$ and $d_{ji}=-d_{ij}$,

$$
(Y_0)_{ji}
=-i\frac{\iota_{d_{ij}}\overline{L_{ij}}}{|d_{ij}|^2}
=\overline{(Y_0)_{ij}}.
$$

Its diagonal entries vanish. Antisymmetry gives $d\cdot\iota_d L=0$, so $d_{ij}\cdot(Y_0)_{ij}=0$.

**Claim 2.** Let $(C_DY)_{ij}=-i,d_{ij}\wedge Y_{ij}$, and set

$$
P_d=\frac{d\wedge\iota_d}{|d|^2},\qquad
L_{\parallel,ij}=P_{d_{ij}}L_{ij},\qquad
L_{\perp,ij}=(1-P_{d_{ij}})L_{ij}.
$$

Then $P_d$ is the orthogonal projection onto the range of $d\wedge$, $C_DY_0=L_\parallel$, and

$$
\boxed{
\|C_DY+L\|_{\wedge}^2
=\|C_D(Y+Y_0)\|_{\wedge}^2+\|L_\perp\|_{\wedge}^2.
}
$$

Indeed, $\iota_d=(d\wedge)^*$ in the stated spatial norm, and $\iota_d(d\wedge y)=|d|^2y-d(d\cdot y)$. Direct substitution gives $-i,d\wedge(i\iota_dL/|d|^2)=P_dL$, with a positive sign. Hence the translated coordinate is $Z=Y+Y_0$, or equivalently $Y=Z-Y_0$; the minimizing transverse coordinate of this isolated square is $Y=-Y_0$. The perpendicular residual is positive. This calculation does not remove a longitudinal coordinate or impose a Gauss reduction.

## Leakage row bound

**Claim 3.** At each fast pair,

$$
L_{ij}=-i\sum_{k\in\mathcal C_{ij}}a_{ik}\wedge a_{kj},
\qquad
|L_{ij}|_{\wedge}\le(W^2)_{ij}.
$$

Consequently,

$$
\boxed{
\sum_{j\,\mathrm{fast\ from}\ i}|L_{ij}|_{\wedge}
\le\sum_k b_{ik}\sum_j b_{kj}
\le\Delta\sigma^2.
}
$$

The exterior inequality $|u\wedge v|\le|u||v|$ proves the entry bound; the row estimate follows from the two row-sum bounds for $W$. The same estimate holds for column sums by Hermiticity.

**Claim 4.** The squared row estimate is stronger for derivatives in the diagonal variables:

$$
\boxed{
\sum_{j\,\mathrm{fast\ from}\ i}|L_{ij}|_{\wedge}^2
\le\mu\sum_k b_{ik}^2s_k^A
\le\mu\sigma^2s_i^A
\le\mu\sigma^4.
}
$$

For each fast pair, Cauchy–Schwarz over its common neighbors gives

$$
|L_{ij}|_{\wedge}^2
\le c_{ij}\sum_{k\in\mathcal C_{ij}}b_{ik}^2b_{kj}^2.
$$

Summing in $j$, replacing $c_{ij}$ by $\mu$, and enlarging the remaining endpoint sum proves the assertion. Summing in $i$ also gives

$$
\|L\|_{\wedge}^2\le\mu\sum_i(s_i^A)^2\le\mu N\sigma^4.
$$

## Matrix Gram bound

For a Hermitian tuple define

$$
\rho(Y_0)=\left\|\left(\sum_I(Y_{0,I})^2\right)^{1/2}\right\|_{\mathrm{op}}.
$$

This is both the column and row operator norm of the tuple, since each component is Hermitian.

**Claim 5.** The shift satisfies

$$
\boxed{
\rho(Y_0)\le\frac{\|W\|_{\mathrm{op}}^2}{r}
\le\frac{\Delta\sigma^2}{r}.
}
$$

To prove this, let $Q_{ij}=|(Y_0)_{ij}|$ and set $Q=0$ on the remaining entries. The contraction has norm $\|\iota_d\|=|d|$, so

$$
Q_{ij}\le\frac{|L_{ij}|_{\wedge}}{|d_{ij}|}
\le\frac{(W^2)_{ij}}r.
$$

For $v\in\mathbb C^N$, viewing the spatial components as a vector at each output color gives

$$
\begin{aligned}
\left(\sum_I\|Y_{0,I}v\|^2\right)^{1/2}
&\le\|Q|v|\|_{\ell^2}\\
&\le\frac1r\|W^2|v|\|_{\ell^2}
\le\frac{\|W\|_{\mathrm{op}}^2}{r}\|v\|.
\end{aligned}
$$

This proves the Gram bound directly. There is no general entrywise multiplier assertion here and no $\sqrt9$ factor. The entrywise row and column sums also obey $\sum_j|(Y_0)_{ij}|\le\Delta\sigma^2/r$. The physical Hilbert norm satisfies the separate bound

$$
\|Y_0\|_{\mathrm{phys}}^2
\le\frac{\mu}{r^2}\sum_i(s_i^A)^2
\le\frac{\mu N\sigma^4}{r^2}.
$$

## Slow off-diagonal derivative

**Claim 6.** Fix $D$ and vary $A$ in a Hermitian slow off-diagonal direction $H$. Put $h_{ik}=((H_I)_{ik})_I$ and $s_k^H=\sum_i|h_{ki}|^2$. Then

$$
\boxed{
\|D_A Y_0[H]\|_{\mathrm{phys}}^2
\le\frac{4\mu}{r^2}\sum_k s_k^A s_k^H
\le\frac{4\mu\sigma^2}{r^2}\|H\|_{\mathrm{phys}}^2.
}
$$

Differentiate the actual commutator:

$$
(D_A L[H])_{ij}
=-i\sum_{k\in\mathcal C_{ij}}
\bigl(h_{ik}\wedge a_{kj}+a_{ik}\wedge h_{kj}\bigr).
$$

First apply Cauchy–Schwarz over $k$, then the elementary two-term bound:

$$
|(D_A L[H])_{ij}|_{\wedge}^2
\le2c_{ij}\sum_{k\in\mathcal C_{ij}}
\bigl(|h_{ik}|^2|a_{kj}|^2+|a_{ik}|^2|h_{kj}|^2\bigr).
$$

On summing over ordered fast endpoints and enlarging the endpoint sums, Hermiticity makes the two contributions equal. Hence

$$
\|D_A L[H]\|_{\wedge}^2
\le4\mu\sum_k s_k^A s_k^H.
$$

The map $i\iota_{d_{ij}}/|d_{ij}|^2$ has norm at most $1/r$ on each root and is fixed in this derivative, which proves the stated bound in the physical metric.

There is also the alternative estimate

$$
\|D_A Y_0[H]\|_{\mathrm{phys}}
\le\frac{2\|W\|_{\mathrm{op}}}{r}\|H\|_{\mathrm{phys}}
\le\frac{2\sqrt\Delta\,\sigma}{r}\|H\|_{\mathrm{phys}}.
$$

Indeed, with $U_{ik}=|h_{ik}|$, the derivative entries are bounded by $(WU+UW)_{ij}$, and $\|WU+UW\|_{\mathrm{HS}}\le2\|W\|_{\mathrm{op}}\|U\|_{\mathrm{HS}}$. The common-neighbor estimate is at least as strong as its final degree-only consequence. If $\mu=0$, the leakage and both derivatives vanish identically.

## Diagonal derivative check

**Claim 7.** The complementary diagonal derivative has the bound

$$
\boxed{
\|D_DY_0[h]\|_{\mathrm{phys}}
\le\frac{2\sqrt\mu\,\sigma^2}{r^2}
\left(\sum_i|h_i|^2\right)^{1/2}.
}
$$

Here $h_i\in\mathbb R^9$ is the variation of the actual diagonal vector, with $\sum_i h_i=0$ in the traceless sector. For one root set $n=d/|d|$. Since the graph is fixed and $L$ is independent of $D$,

$$
D_d\left(i\frac{\iota_dL}{|d|^2}\right)[v]
=\frac{i}{|d|^2}\iota_{v-2n(n\cdot v)}L.
$$

The reflected vector $v-2n(n\cdot v)$ has norm $|v|$, so the derivative norm at the root is at most $|v||L|_{\wedge}/|d|^2$. Apply this with $v=h_i-h_j$. The symmetry of $|L_{ij}|_{\wedge}^2$ and Claim 4 give

$$
\begin{aligned}
\|D_DY_0[h]\|_{\mathrm{phys}}^2
&\le\frac1{r^4}\sum_{i,j\,\mathrm{fast}}
|h_i-h_j|^2|L_{ij}|_{\wedge}^2\\
&\le\frac4{r^4}\sum_i|h_i|^2\sum_j|L_{ij}|_{\wedge}^2
\le\frac{4\mu\sigma^4}{r^4}\sum_i|h_i|^2.
\end{aligned}
$$

Thus the two independent slow sectors, which are orthogonal in the physical metric, satisfy

$$
\boxed{
\|D_{(D,A)}Y_0\|_{\mathrm{phys}\to\mathrm{phys}}
\le\frac{2\sqrt\mu\,\sigma}{r}
\sqrt{1+\frac{\sigma^2}{r^2}}.
}
$$

This last estimate uses Cauchy–Schwarz on the two sector norms, not a sum of coordinatewise constants. It has no hidden factor from the number of diagonal or root coordinates.

## Frequency-weighted derivative

At a fixed configuration write $\omega_{ij}=|d_{ij}|$, $u_{ij}=d_{ij}/\omega_{ij}$, and let $\Omega$ act on all nine spatial components and both real colors of each fast root by multiplication by $\omega_{ij}$. The weights in this section are applied after differentiation; the derivative of $\Omega$ is not part of the defined map. Set $T_A=D_A Y_0$ and $T_D=D_DY_0$ as real linear maps in the physical metrics.

**Claim 8.** The weighted operator bounds are

$$
\|\Omega^{1/2}T_A\|\le\frac{2\sqrt\mu\,\sigma}{\sqrt r},\qquad
\|\Omega^{1/2}T_D\|\le\frac{2\sqrt\mu\,\sigma^2}{r^{3/2}}.
$$

These follow from the preceding proofs by replacing the root contraction factor $\omega_{ij}^{-1}$ by $\omega_{ij}^{-1/2}$ for $T_A$, and $\omega_{ij}^{-2}$ by $\omega_{ij}^{-3/2}$ for $T_D$. The combined operator norm is at most $2\sqrt\mu\,\sigma r^{-1/2}\sqrt{1+\sigma^2/r^2}$.

The exact real Hilbert–Schmidt trace for the slow off-diagonal derivative is

$$
\boxed{
\begin{aligned}
\operatorname{Tr}_{\mathbb R}(\Omega T_AT_A^*)
=\sum_{(i,j)\,\mathrm{fast}}\frac1{\omega_{ij}}
\sum_{k\in\mathcal C_{ij}}\bigl(&|a_{ik}|^2+7|u_{ij}\cdot a_{ik}|^2\\
&+|a_{kj}|^2+7|u_{ij}\cdot a_{kj}|^2\bigr).
\end{aligned}
}
$$

To verify the physical-coordinate coefficient, fix one ordered output root $ij$. The input roots $ik$ and $kj$, as $k$ runs over $\mathcal C_{ij}$, are all distinct. Each input root occurs in just one factor in this output, so there are no crossed input contributions when taking the trace. Its two normalized real input directions for spatial basis vector $e_\ell$ have the oriented entries $e_\ell/\sqrt2$ and $\pm i e_\ell/\sqrt2$. Their squared output norms sum to the complex squared norm for $e_\ell$. For a fixed coefficient $a$, the complex map is, up to a sign,

$$
J_a(h)=\iota_u(h\wedge a)=a(u\cdot h)-(u\cdot a)h,
$$

and its complex Hilbert–Schmidt norm in nine spatial dimensions is

$$
\|J_a\|_{\mathrm{HS},\mathbb C}^2
=|a|^2+9|u\cdot a|^2-2|u\cdot a|^2
=|a|^2+7|u\cdot a|^2.
$$

The ordered output sum already accounts for the two orientations of each physical fast root. These observations give the exact trace above without an additional factor of two.

For an unordered slow edge $e=\{p,q\}$ define

$$
m_e=\deg(p)+\deg(q)-2-2|\mathcal N(p)\cap\mathcal N(q)|,
\qquad b_e=|a_{pq}|.
$$

Each $b_e^2$ occurs $2m_e$ times in the ordered endpoint sum of $|a_{ik}|^2+|a_{kj}|^2$. Indeed, $m_e$ counts the choices of a second slow edge through one endpoint of $e$ whose other endpoint is fast from the opposite endpoint; the two terms in the displayed sum give the second factor of two. Since $|u\cdot a|^2\le|a|^2$,

$$
\boxed{
\operatorname{Tr}_{\mathbb R}(\Omega T_AT_A^*)
\le\frac{16}{r}\sum_{e\,\mathrm{slow}}m_e b_e^2
\le\frac{16(\Delta-1)}r\|A\|_{\mathrm{phys}}^2
\le\frac{16(\Delta-1)N\sigma^2}{r}.
}
$$

The last two bounds are stated for $\Delta\ge1$; if $\Delta=0$, $A=L=Y_0=T_A=0$. Here $m_e\le2(\Delta-1)$ and $\|A\|_{\mathrm{phys}}^2=2\sum_e b_e^2$. The exact edge count is preferable when available; for a graph that is a disjoint union of cliques, every $m_e$ vanishes.

**Claim 9.** The diagonal derivative has the exact weighted trace

$$
\boxed{
\operatorname{Tr}_{\mathbb R}(\Omega T_DT_D^*)
=4\sum_{(i,j)\,\mathrm{fast}}\frac{|L_{ij}|_{\wedge}^2}{\omega_{ij}^3}
\le\frac{4\mu N\sigma^4}{r^3}.
}
$$

For one root the derivative is the reflected contraction in Claim 7. The reflection preserves the real Euclidean input metric. The squared real Hilbert–Schmidt norm of $v\mapsto\iota_vL$, from $\mathbb R^9$ to $\mathbb C^9$ with its real norm, is $2|L|_{\wedge}^2$: each antisymmetric coefficient occurs twice in the sum over the nine real input basis vectors. For the actual diagonal input space, the difference map $h\mapsto h_i-h_j$ has covariance $2I_9$, including on the traceless subspace; the removed common diagonal direction lies in its kernel. This supplies the other factor of two. Finally, $\Omega^{1/2}$ changes the squared root factor from $\omega^{-4}$ to $\omega^{-3}$, proving the identity.

The full slow-input real Hilbert–Schmidt trace is the sum of the two traces, since the diagonal and off-diagonal input sectors are orthogonal. Thus it is bounded by

$$
\operatorname{Tr}_{\mathbb R}\bigl(\Omega T_{(D,A)}T_{(D,A)}^*\bigr)
\le\frac{16(\Delta-1)N\sigma^2}{r}
+\frac{4\mu N\sigma^4}{r^3}
$$

for $\Delta\ge1$, and is zero for $\Delta=0$. This is a finite-dimensional Jacobian trace identity, not an assumed oscillator expectation or a thermal estimate.

Both exact trace identities and their graph bounds were independently checked. As a metric check, the checker also enumerated every normalized physical input basis vector on the three-vertex path with $d=(-1,0,1)e_9$, $(A_9)_{12}=1+i$, $(A_1)_{23}=2-i$, their Hermitian conjugates, and every other entry zero. The fast frequency is $\omega_{13}=2$. The exact formulas give $\operatorname{Tr}_{\mathbb R}(\Omega T_AT_A^*)=21$ and $\operatorname{Tr}_{\mathbb R}(\Omega T_DT_D^*)=10$; the direct enumeration returned these values to floating-point precision.

## Transport scope

The shift is a smooth function of all slow real coordinates on any fixed open region where every actual fast diagonal difference stays nonzero. The displayed bounds are uniform on the stated gap and amplitude region. The fiber map $(D,A,Y)\mapsto(D,A,Y+Y_0(D,A))$ is triangular in the full orthonormal real coordinates and has determinant one. Its translation acts on all nine spatial components of every fast root; transversality of the shift does not remove the longitudinal variable.

The matrix Gram cap can be transported with the direct bound $\rho(Y\pm Y_0)\le\rho(Y)+\rho(Y_0)$. The derivative estimates quantify the off-diagonal block of the coordinate Jacobian. They do not permit dropping the derivative connection from the transformed kinetic or supercharge form. The remaining $A$-dependent fast curl, the slow-output $Y^2$ term, the paired Yukawa term, the Gauss constraint under the same coordinate transport, and the perpendicular leakage must all be retained in a complete reference. No heat comparator, moving gauge chart, or global cover follows from this finite-dimensional translation lemma alone.

## Consolidated source verdict

The complete [consolidated shift source](live-graph-shift-bound18.md), including equations (1)–(24), passes this independent check. The physical real-coordinate coefficients, Hermitian orientation, square completion, row and matrix Gram bounds, both derivatives, exact weighted traces, and graph incidence count agree with the direct derivations above. No algebraic correction is needed.

For the Cartesian transport in its equations (22)–(23), the inverse pullback is $(U^{-1}\phi)(B,Y)=\phi(B,Y+Y_0(B))$. Differentiating this expression gives $Up_{B_\nu}U^{-1}=p_{B_\nu}+\sum_\eta(\partial_{B_\nu}Y_{0,\eta})p_{Z_\eta}$, with the displayed positive sign. The triangular real Jacobian is one. The mixed coefficient is independent of $Z$, so no additional divergence in $Z$ occurs; its slow-coordinate derivative remains present when the operator is squared. The unitary carries compact smooth cores to compact smooth cores in the image domain.

The strict cap inclusions in equation (24) follow from $\rho(Y_0)\le\kappa$ and the triangle inequality. When $\tau\le\kappa$, the inner set is $\{\rho(Z)<0\}$ and is empty as stated. All nine fast spatial components remain in the map, norm, and weighted trace. The source correctly requires the full Gauss generators to be conjugated by the same unitary and makes no identification with an invariant gauge slice, an eight-direction physical Hessian, or an established heat comparator. Its scope statement therefore also passes.
