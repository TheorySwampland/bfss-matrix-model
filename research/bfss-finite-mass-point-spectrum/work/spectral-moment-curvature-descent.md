# Curvature descent from a canonical spectral moment

**Batch 80 update.** The rank-three forced-child step is now closed by [an actual paired squeeze current](rank-three-curvature-threshold.md), without assuming the higher graph premise below. Genuine [positive-child form packets](positive-child-form-saturation.md) show that a uniform strict mean-energy form bound is false even after removing the whole zero kernel. The conditional higher-moment theorem here remains useful at larger rank.

## Result

A canonical graph moment stronger than the ordinary form moment transfers a strict low-energy child curvature bound to the complete forced coefficient. It need not improve the unweighted canonical residual to little-oh of the charge. A dyadic use of the entire compressed child operator preserves its exponent when the supplied graph power is sufficiently strong.

Let $\mathscr H\ge0$ be the complete canonical product Hamiltonian, including every child and free center. Let $M_s$ be the complete graded child curvature sum, as a Hermitian form. At fixed total rank assume the signed form envelope

$$
|M_s[z,z]|
\le C\left(\|\mathscr H^{1/2}z\|^2
+\|\mathscr H^{1/2}z\|\,\|z\|\right)
\tag{1}
$$

and a compressed bound for some $1/2<\gamma<1$ and $t_0>0$:

$$
\|P_{[0,t]}(\mathscr H)M_sP_{[0,t]}(\mathscr H)\|
\le Kt^\gamma,
\qquad 0<t\le t_0.
\tag{2}
$$

The [physical form envelope](physical-charge-form-envelope.md) supplies (1) for the actual complete child sum. A bound of the form (2) for every proper child supplies (2) for the product by nonnegativity of the factor Hamiltonians, spectator amplification and the shared row norm. No product-state assumption or count of source labels is needed.

Suppose $\|\eta_\epsilon\|\le1$, and for some $a>1/2$ and fixed $L$,

$$
\|\mathscr H^a\eta_\epsilon\|\le L\epsilon^a,
\qquad 0<\epsilon<t_0/4.
\tag{3}
$$

Then

$$
\boxed{
|M_s[\eta_\epsilon,\eta_\epsilon]|
\le C_{a,\gamma,L,t_0}
\begin{cases}
\epsilon^\gamma,&a>\gamma,\\
\epsilon^\gamma(1+|\log\epsilon|),&a=\gamma,\\
\epsilon^a,&1/2<a<\gamma.
\end{cases}
}
\tag{4}
$$

In every case the right side is $o(\sqrt\epsilon)$. The constants include the actual child envelope and compression constants. They are not asserted uniform in rank.

This is a batch-78 forward transfer lemma, pending independent review. Its graph-moment premise is explicit. The original canonical map is not declared to satisfy (3) merely because its physical input lies in a low spectral window. The [source-compatible insertion theorem](source-compatible-curvature-transfer.md) instead uses an actual small residual and is a separate route.

## Dyadic compressed form

Choose the integer $J\ge0$ so that

$$
t_0/2<2^J\epsilon\le t_0.
\tag{5}
$$

Set

$$
\eta_0=P_{[0,\epsilon]}\eta_\epsilon,
\qquad
\eta_j=P_{(2^{j-1}\epsilon,2^j\epsilon]}\eta_\epsilon
\quad(1\le j\le J),
\qquad
\eta_>=P_{(2^J\epsilon,\infty)}\eta_\epsilon.
\tag{6}
$$

All projections in this note are spectral projections of $\mathscr H$. The moment bound gives

$$
m_0:=\|\eta_0\|\le1,
\qquad m_j:=\|\eta_j\|\le L2^{-(j-1)a}.
\tag{7}
$$

For $i,j\le J$, both vectors lie in the same actual low interval with upper endpoint $2^{\max(i,j)}\epsilon$. The compressed operator bound (2), including its off-diagonal matrix elements, therefore gives

$$
|M_s[\eta_i,\eta_j]|
\le K\epsilon^\gamma
2^{\gamma\max(i,j)}m_im_j.
\tag{8}
$$

It is essential to use the whole compressed operator here. A bound only on point eigenvectors or only on diagonal expectations of individual spectral components would not justify (8).

Let $\eta_<=\sum_{j=0}^J\eta_j$. Since $\sum_{i=0}^jm_i\le C_a(1+L)$ uniformly in $j$, summing (8) over the two triangular parts gives

$$
\begin{aligned}
|M_s[\eta_<,\eta_<]|
&\le2K\epsilon^\gamma
\sum_{j=0}^J2^{j\gamma}m_j\sum_{i=0}^jm_i\\
&\le C_{a,L}K\epsilon^\gamma
\left(1+\sum_{j=1}^J2^{j(\gamma-a)}\right).
\end{aligned}
\tag{9}
$$

The geometric sum is bounded when $a>\gamma$, is $O(1+|\log\epsilon|)$ when $a=\gamma$, and is $O(\epsilon^{a-\gamma})$ when $a<\gamma$, with fixed $t_0$. This proves the three claimed rates for the low part. It avoids the exponent loss from one coarse spectral cutoff and an energy-form bound on all its cross terms.

## Fixed high-energy part

The same moment bound and (5) imply

$$
\|\eta_>\|\le C_{a,t_0}L\epsilon^a,
\qquad
\|\mathscr H^{1/2}\eta_>\|
\le C_{a,t_0}L\epsilon^a.
\tag{10}
$$

The second inequality uses $a>1/2$ and the fixed lower energy on this part. Spectral interpolation for the whole vector gives

$$
\|\mathscr H^{1/2}\eta_\epsilon\|
\le L^{1/(2a)}\epsilon^{1/2}.
\tag{11}
$$

The signed envelope (1), via its positive common sandwich and polarization, supplies

$$
|M_s[v,w]|
\le C'\left(
\|\mathscr H^{1/2}v\|\,\|\mathscr H^{1/2}w\|
+\|\mathscr H^{1/2}v\|\,\|w\|
+\|v\|\,\|\mathscr H^{1/2}w\|
\right).
\tag{12}
$$

Thus the cross term containing $\eta_>$ is $O(\epsilon^a)$, and its diagonal term is $O(\epsilon^{2a})$. These are no larger than the rates in (4). All products are legitimate on the product form domain because $a>1/2$; no absolute multiplication-operator estimate has been used. Together with (9), this proves (4).

The same argument applies to $M_s[\eta_\epsilon\Gamma,\eta_\epsilon]$ for a fixed right Clifford unitary $\Gamma$. It commutes with the left spectral projections and preserves every norm. More generally, it gives a uniform mixed bound for two columns satisfying the same moment budget.

## An actual low-window operator interface

Let $F$ be the original bounded physical analysis map, with $\|F\|\le1$, and let $H$ be the physical input Hamiltonian. Suppose the actual ordered map satisfies

$$
\|\mathscr H^a F P_{[0,E]}(H)\|\le LE^b
\tag{13}
$$

for fixed $a>1/2$ and $b>0$. Applying (4) with effective energy $\epsilon=E^{b/a}$ gives

$$
\boxed{
\|P_{[0,E]}(H)F^*M_sF P_{[0,E]}(H)\|
\le C
\begin{cases}
E^{b\gamma/a},&a>\gamma,\\
E^b(1+|\log E|),&a=\gamma,\\
E^b,&a<\gamma.
\end{cases}
}
\tag{14}
$$

The formula represents the compressed Hermitian form. It is an operator-norm statement because (13) is uniform on the original input interval. The actual source correlations and geometry have not been replaced by an independent product vector.

For example, a second canonical moment $\|\mathscr HF P_{[0,E]}\|\le CE$ preserves any child exponent $\gamma<1$. With the established rank-two $\gamma=3/4$, it preserves $E^{3/4}$. The weaker second-moment estimate $CE^{3/4}$ would give $E^{9/16}$, still below the charge scale. More generally, the sufficient strict condition in the first case is $b\gamma/a>1/2$. These examples are conditional calculations, not statements that the physical map already has the stated moments.

## Source condition sufficient for the graph moment

There is an exact source interface for (13). Let $T$ and $Q$ be self-adjoint charges with $T^2=\mathscr H$ and $Q^2=H$. Let

$$
R_E=(TF-FQ)P_{[0,E]}(H),
\tag{15}
$$

formed with the complete canonical correction removed and every inherited term retained. Fix $c>1$. If the closed ordered source obeys

$$
\|\mathscr H^{a-1/2}R_E\|\le CE^b,
\qquad a>1/2,
\tag{16}
$$

then

$$
\boxed{
\|\mathscr H^aF P_{[0,E]}(H)\|
\le c^{2a}E^a+C_{a,c}E^b.
}
\tag{17}
$$

To prove this, split the output into $T>c\sqrt E$, $T<-c\sqrt E$ and the intervening interval. On the positive part put $A=T|_{(c\sqrt E,\infty)}$, $B=Q|_{P_{[0,E]}}$, and $X=P_{(c\sqrt E,\infty)}(T)F P_{[0,E]}$. Then $AX-XB=R_+$, $A\ge c\sqrt E$ and $\|B\|\le\sqrt E$. The separated Sylvester formula yields

$$
A^{2a-1}X
=\int_0^\infty e^{-tA}
A^{2a-1}R_+e^{tB}\,dt,
\qquad
\|A^{2a-1}X\|
\le\frac{CE^b}{(c-1)\sqrt E}.
\tag{18}
$$

Use bounded output spectral cutoffs first. The formula and bound pass to the closed graph limit by (16). The weighted Sylvester equation then gives

$$
\|A^{2a}X\|
\le\frac{c}{c-1}CE^b.
\tag{19}
$$

The negative part follows with $-T,-Q$. Their orthogonal ranges give only a fixed factor. On the intervening interval, $\mathscr H^a\le c^{2a}E^a$ and $F$ is a contraction. This proves (17). For $b\le a$ and small $E$, it supplies (13) at exponent $b$.

Equation (16) is a fractional source graph bound. It cannot be inferred from an unweighted $O(\sqrt E)$ residual. Nor can it be checked by differentiating only one selected connection term and dropping its complementary normal or inherited source. The actual source and domain must be established as a whole.

## Physical consequence and limit

The [complete physical current error](normal-curvature-threshold-error.md) already has rate $E^{3/4}$, and the [squeeze correction current](low-energy-squeeze-compression.md) has rate $E^{5/6}$. Thus any actual canonical moment satisfying the strict condition in (14), together with the existing compact-core estimate, would transfer a strict child curvature rate to the next full physical low-energy interval. The resulting point gap would follow from the same Ward identity used in [the rank-three theorem](point-rank-three-gap.md).

The new point is the exact moment threshold and its quantitative transfer, including every spectral cross term. A first form moment alone has $a=1/2$ and reaches no strict rate in this argument. The physical graph estimate, its iteration over rank and useful rank-uniform constants remain separate tasks. No new positive point gap, universal massive-window exclusion or positive atom is asserted by this conditional note.

The exact unit entry was reread in full. The forum is closed and there is no partner unit. The new dyadic and Sylvester calculations use the accepted signed form and low-window compression interfaces without re-auditing their proofs. No external source, numerical premise, other research unit or AGENTS2.md was used. The original existence question remains open.
