# Vacuum compression of the directional gauge-current variance

## Result

The fixed sixteen selected vacuum modes do not provide an order-one lower bound for the new directional gauge-current variance. Their complete off-vacuum contribution is positive but only $O(h^2)$. The leading variance remains an operator on the unrestricted inactive fermion factor.

Let $P=P_0$ be the actual moving vacuum projection, let $\beta_p=c(z_p)$, $p=1,\ldots,16$, be its canonical annihilators, and let $\Pi$ be the real one-particle projection onto the inactive complement. Put

$$
A_i=\operatorname{ad}_{y_i}\otimes I_{16},\qquad
V_i=\delta\mathcal J(A_i),\qquad
J=\sum_iV_i^2,\qquad
V_i^\perp=\delta\mathcal J(\Pi A_i\Pi),\qquad
J_\perp=\sum_i(V_i^\perp)^2.
\tag{1}
$$

The inactive quadratic operator is understood on the full Fock space, acting trivially on the selected factor. The exact compression is

$$
\boxed{
PJP=\sum_i(\lambda_i+V_i^\perp)^2P+\sum_i\mathcal R_i^*\mathcal R_i,
\qquad
\mathcal R_i=(1-P)V_iP,
}
\tag{2}
$$

where

$$
|\lambda_i|\le Ch,\qquad
0\le\sum_i\mathcal R_i^*\mathcal R_i\le Ch^2P.
\tag{3}
$$

There is a stronger full-fiber estimate:

$$
\boxed{
\|V_i-V_i^\perp\|\le Ch,\qquad
\|J-J_\perp\|\le Ch
}
\tag{4}
$$

on the existing cap. It is a finite-rank one-particle estimate, not an assumption about the state of the inactive factor.

Consequently the actual variance exclusion in [directional gauge current](core-directional-gauge-current.md) transfers to the inactive operator:

$$
\boxed{
\left\|
\left(J_\perp-4U^2+\frac{81U}{2x^2}\right)_+\psi
\right\|=o(1).
}
\tag{5}
$$

The unavoidable pair-creation floor is exhibited below, but is at most $O(h^2)$. It cannot conflict with the order-one variance cap using the current $o(1)$ accuracy. No claim that the inactive factor admits a compatible singlet, or that its variance can attain zero in the actual Yukawa sector, is made.

## Actual frame and normalization

Use the canonical active frame from [the actual vacuum equation](core-negative-vacuum-equation.md). Its exact CAR relations are

$$
\{\beta_p,\beta_q^*\}=\delta_{pq},\qquad
\{\beta_p,\beta_q\}=0,\qquad
\beta_pP=0,\qquad
\beta_p=c(z_p).
\tag{6}
$$

The selected real one-particle subspace $W$ has dimension $32$, and $\Pi=I-P_W$. All formulas below are fiberwise and retain the remaining Fock factor. The full Clifford convention is $\{c(v),c(w)\}=2v^{\mathsf T}w$, with complex bilinear extension. The color generator convention is

$$
\mathcal J(A)=-\frac i4\sum_{a,b}A_{ab}c(e_a)c(e_b),
\qquad
[\mathcal J(A),c(v)]=-ic(Av).
\tag{7}
$$

On the existing buffered cap,

$$
\|A_i\|\le C/s,\qquad
\delta=hs,\qquad
\delta\|A_i\|\le Ch.
\tag{8}
$$

The frame, $P$, $\Pi$, and $A_i$ transform together under the original gauge action. Thus the scalar and compressed operators below preserve the complete covariance. No constant frame is substituted for the moving one.

## Exact finite CAR leakage

Define the odd coefficient and scalar pair coefficient

$$
F_{ip}=i\delta c(A_i z_p),\qquad
f_{iqp}=\{\beta_q,F_{ip}\}
=2i\delta z_q^{\mathsf T}A_i z_p.
\tag{9}
$$

Since $\beta_pV_iP=F_{ip}P$ and $V_i$ has Clifford degree two, it creates at most two selected occupations from the vacuum. Exact reconstruction gives

$$
\boxed{
\mathcal R_i
=\sum_p\beta_p^*\,i\delta c(\Pi A_i z_p)P
+\sum_{p<q}\beta_p^*\beta_q^*
\left(2i\delta z_q^{\mathsf T}A_i z_p\right)P.
}
\tag{10}
$$

For the one-occupation part, $PF_{ip}P=i\delta c(\Pi A_i z_p)P$. For the two-occupation part, applying $\beta_q\beta_p$ to the corresponding term gives exactly $f_{iqp}P$. This fixes the ordering and sign. The inactive Clifford coefficients are retained as operators.

The selected occupation words in (10) are orthogonal. Hence

$$
\boxed{
\begin{aligned}
\mathcal R_i^*\mathcal R_i
=P\bigg(
&\delta^2\sum_p
c(\Pi A_i\overline z_p)c(\Pi A_i z_p)\\
&+4\delta^2\sum_{p<q}
|z_q^{\mathsf T}A_i z_p|^2I
\bigg)P.
\end{aligned}
}
\tag{11}
$$

The first line is the positive sum of the adjoint products of the one-occupation coefficients. It is generally an inactive quadratic operator, not a scalar.

In particular there is an exact state-independent pair floor

$$
\sum_i\mathcal R_i^*\mathcal R_i
\ge b_{\rm pair}(y)P,\qquad
b_{\rm pair}(y)=
4\delta^2\sum_{i,p<q}|z_q^{\mathsf T}A_i z_p|^2.
\tag{12}
$$

Both this floor and the whole leakage satisfy

$$
0\le b_{\rm pair}(y)\le Ch^2,\qquad
0\le\sum_i\mathcal R_i^*\mathcal R_i\le Ch^2P.
\tag{13}
$$

Indeed every coefficient in (10) has norm at most $C\delta\|A_i\|\le Ch$, and the numbers of selected modes and spatial directions are fixed. No sum over the growing inactive dimension enters this estimate.

There is also a covariant geometric form of the same leakage. If $D^{\rm orb}_{y_i}$ denotes the gauge-orbit vector field with parameter $y_i$, equivariance gives

$$
D^{\rm orb}_{y_i}P=i[G_{y_i},P],\qquad
\mathcal R_i=-i\delta(1-P)(D^{\rm orb}_{y_i}P)P.
\tag{14}
$$

Therefore

$$
\mathcal R_i^*\mathcal R_i
=\delta^2P(D^{\rm orb}_{y_i}P)^2P.
\tag{15}
$$

This is the complete moving-vacuum orbit cost. Equations (10)--(13) evaluate its scale rather than deleting a projection derivative.

## Compression and selected scalar

The block-diagonal inactive part survives the vacuum compression, while the active quadratic part contributes its vacuum scalar:

$$
PV_iP=(\lambda_i+V_i^\perp)P,\qquad
\lambda_i=-i\delta\sum_p\overline z_p^{\mathsf T}A_i z_p.
\tag{16}
$$

The number $\lambda_i$ is real because $A_i$ is real skew. Its size is at most $Ch$ by (8). One can also characterize it as the expectation of $\delta\mathcal J(P_WA_iP_W)$ in the one-dimensional selected vacuum, tensored with the identity on the inactive factor.

For every Hermitian $V_i$,

$$
PV_i^2P=(PV_iP)^2+PV_i(1-P)V_iP.
\tag{17}
$$

Equations (11), (16), and (17) prove (2) exactly, with no discarded cross term.

The selected scalar can produce an order-$h$ cross term with the order-one inactive charge, but cannot produce an order-one change. In particular

$$
PJP=J_\perp P+O_{\rm op}(h)
\tag{18}
$$

on the vacuum fiber. The positive leakage in (13) is one order smaller.

## Full-fiber rank estimate

The same scale separation holds before compression. Since

$$
A_i-\Pi A_i\Pi
=P_WA_i+\Pi A_iP_W,
\tag{19}
$$

the difference has rank at most $64$ and norm at most $2\|A_i\|$. For a real skew one-particle matrix $A$, the Clifford quadratic obeys

$$
\|\mathcal J(A)\|\le\frac14\|A\|_1.
\tag{20}
$$

This follows by putting $A$ into two-dimensional skew blocks; each block of singular value $a$ contributes a commuting fermionic energy of magnitude $a/2$.

Thus

$$
\|V_i-V_i^\perp\|
\le\frac{\delta}{4}\|A_i-\Pi A_i\Pi\|_1
\le C\delta\|A_i\|\le Ch.
\tag{21}
$$

The already bounded $V_i$ and (21) also bound $V_i^\perp$. Summing

$$
V_i^2-(V_i^\perp)^2
=(V_i-V_i^\perp)V_i+V_i^\perp(V_i-V_i^\perp)
\tag{22}
$$

proves the second part of (4).

The projection $\Pi(y)$ moves, but (19)--(22) are pointwise bounded-multiplier identities. No derivative of $\Pi$ is taken. This argument does not establish a new native multiplier theorem for arbitrary functions of the compressed inactive operator; none is needed for the following transfer.

## Transfer of the actual variance cap

Let

$$
b(y)=4U^2-\frac{81U}{2x^2}.
\tag{23}
$$

It is a scalar and commutes with both $J$ and $J_\perp$. Equation (4) gives the uniform cap estimate

$$
\|(J-b)-(J_\perp-b)\|\le Ch.
\tag{24}
$$

Both self-adjoint multipliers have uniformly bounded spectra there. For any fixed continuous function on a common bounded interval, polynomial approximation and (24) show that their functional calculi differ by $o(1)$ in operator norm, uniformly in the fermion dimension. Applying this to the positive-part function, and using the actual theorem $\|(J-b)_+\psi\|=o(1)$, proves (5).

The analogous fixed-$\epsilon$ spectral exclusion follows using a smooth cutoff with a fixed buffer. No sharp spectral projection is differentiated, and the leading-order transfer does not require comparing source domains of the two operators.

## Consequence for the lower-bound search

The finite selected sector supplies the explicit positive floor (12), but its entire variance leakage is bounded above by $Ch^2$. It cannot produce the order-one lower bound needed to conflict with the interior variance cap $b(y)$ at the accuracy presently available.

Any order-one lower bound must therefore constrain

$$
J_\perp
=\delta^2\sum_i
\mathcal J(\Pi(\operatorname{ad}_{y_i}\otimes I)\Pi)^2
\tag{25}
$$

on the actual inactive Yukawa sector. The selected vacuum equations alone do not determine the spectrum of (25). The inactive factor remains subject to the actual compressed Yukawa and source equations; it has not been replaced by an arbitrary vacuum or by an assumed color singlet.

Even at a scalar boundary where $b(y)$ tends to zero, a contradiction from the positive floor (12) would require control at order $h^2$ and a lower bound for that floor. The current $o(1)$ support theorem does not supply that precision.

## Provenance

The canonical frame, full finite CAR reconstruction, and exact moving vacuum come from [the actual vacuum equation](core-negative-vacuum-equation.md). The new observable and actual upper bound come from [directional gauge current](core-directional-gauge-current.md). The derivations here are its exact leakage decomposition, positive floor, inactive compression, full-fiber finite-rank comparison, and transfer of the actual variance support.

One targeted helper derived the complete CAR coefficients and selected scalar. All inactive operators, projection-covariance terms, and fermions are retained. No external source, forum, partner, other research unit, shared status edit, or git action was used.
