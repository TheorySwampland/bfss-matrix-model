# Angular localization with the corrected dilation

## Result

A complete homogeneous slow partition inside one scalar chart has an exactly summable corrected-dilation source. Its only additional term is the commutator of the bounded vacuum correction with the angular IMS multiplier. That commutator is bounded on the entire neutral fast Hilbert space, although the IMS multiplier itself is unbounded there. The bound uses first cutoff derivatives and finite Gaussian moments, with no fast truncation or additional state tail moment.

Write $A_d=A_{\rm tot}-L$ for the corrected dilation of [schur-dilation.md](schur-dilation.md). Let $\chi_j(c)$ be real homogeneous degree-zero slow cutoffs with $\sum_j\chi_j^2=1$, and use the same $L$ on every piece. For $\phi_j=\chi_j\phi$ and $f_j=(H-\varepsilon)\phi_j$, define

$$
S_d(\phi,f)=2\operatorname{Im}f(A_d\phi)-2\operatorname{Re}f(\phi).
$$

Then the exact identity is

$$
\boxed{
\sum_jS_d(\phi_j,f_j)
=S_d(\phi,f)+\langle\phi,i[L,W_\chi]\phi\rangle,
\qquad
W_\chi=\frac12\sum_j|\nabla_{\rm phys}\chi_j|^2.
}
\tag{1}
$$

On a chart with adjacent projected gaps at least $\rho$ and $r_{ab}\le\kappa\rho$, put $G_\perp^2=\sum_j|\partial_{c_\perp}\chi_j|^2$. The additional term obeys

$$
\boxed{
\|[L,W_\chi](c)\|
\le C N\kappa\rho^{-3}G_\perp(c)^2.
}
\tag{2}
$$

For normalized states it is therefore $o(N^{-1})$ whenever $N^2\kappa\rho^{-3}\sup_cG_\perp(c)^2\to0$. Purely longitudinal partitions, including partitions by projected-collision ratios, have $G_\perp=0$ and cancel exactly.

The vacuum compression of the extra term is positive, but the full fast operator has both signs. Consequently this identity supplies no positive collision penalty without an independent dynamical control of the complement. It also does not identify chart-dependent Schur tests with the physical tests in (1). The existence question in Physics Atlas #70 remains unresolved.

## Setting

Use one exact density-flattened scalar chart, with ordered longitudinal centers $c_{a,e}$, transverse centers $c_{a,\perp}$, and all neutral fast variables retained. Set

$$
\begin{gathered}
\delta_{ab}=c_{b,e}-c_{a,e}>0,
\qquad v_{ab}=c_{b,\perp}-c_{a,\perp},\\
r_{ab}=(\delta_{ab}^2+|v_{ab}|^2)^{1/2},
\qquad m=N(N-1),\\
\delta_{a,a+1}\ge\rho>0,
\qquad r_{ab}\le\kappa\rho.
\end{gathered}
\tag{3}
$$

The normalized fast vacuum column is $J_0a=\omega(c,z)a(c)$, with $P=J_0J_0^*$ and $Q=1-P$. Its Gaussian precision and covariance are those in [channel-remainder.md](channel-remainder.md):

$$
M_{ab}=\left(r_{ab}I_8-\frac{v_{ab}v_{ab}^{t}}{r_{ab}}\right)\otimes I_2,
\qquad
\operatorname{Cov}(z)=\frac12M^{-1}.
\tag{4}
$$

The two real-color copies are denoted by $S,T$. There are $d_f=8m$ real fast bosonic coordinates. The finite vacuum correction is

$$
B=\frac32QA_zJ_0,
\qquad L=J_0B^*+BJ_0^*,
\qquad \|L\|=3\sqrt m.
\tag{5}
$$

It acts fiberwise in $c$, so it commutes with every scalar slow multiplier.

Begin with a finite smooth slow partition, homogeneous of degree zero, and a smooth physical vector with compact slow support away from the chart boundary. Fast compact approximation justifies the initial integrations. A locally finite partition is also permitted when the sums and the stated bounds converge. The extension to the charge form domain is described below. No change of Dirichlet domain is used in this calculation.

## Exact source sum

Write $A=A_{\rm tot}$, $f=(H-\varepsilon)\phi$, and use conjugate-linear first arguments, so $f(v)=\langle v,f\rangle$. The [ordinary angular cancellation](annulus-exhaustion.md) gives

$$
\sum_j\left[2\operatorname{Im}f_j(A\phi_j)
-2\operatorname{Re}f_j(\phi_j)\right]
=2\operatorname{Im}f(A\phi)-2\operatorname{Re}f(\phi).
\tag{6}
$$

Its inputs are $[A,\chi_j]=0$, $\sum_j\chi_j[H,\chi_j]=W_\chi$, and the physical homogeneity $X\cdot\nabla W_\chi=-2W_\chi$.

Because $L\chi_j=\chi_jL$, the correction sums separately:

$$
\begin{aligned}
\sum_jf_j(L\phi_j)
&=\sum_j\langle\chi_jL\phi,\chi_jf+[H,\chi_j]\phi\rangle\\
&=f(L\phi)+\langle L\phi,W_\chi\phi\rangle.
\end{aligned}
\tag{7}
$$

Finally,

$$
-2\operatorname{Im}\langle L\phi,W_\chi\phi\rangle
=\langle\phi,i[L,W_\chi]\phi\rangle,
\tag{8}
$$

which proves (1). The homogeneity of $L$ under ordinary dilation is not assumed.

## Quadratic metric term

The exact physical cutoff metric from [channel-localization.md](channel-localization.md) gives

$$
\begin{aligned}
W_\chi&=W_0(c)+W_2(c,z),\\
W_0&=\frac12\sum_j|\partial_c\chi_j|^2,\\
W_2&=\frac12\sum_{j,a<b}
\frac{((g_{ja}-g_{jb})\cdot z_{ab}^{S})^2
+((g_{ja}-g_{jb})\cdot z_{ab}^{T})^2}{\delta_{ab}^2},\\
g_{ja}&=\partial_{c_{a,\perp}}\chi_j.
\end{aligned}
\tag{9}
$$

The slow scalar $W_0$ commutes with $L$. The remaining $W_2$ is a positive quadratic multiplier in $z$ at each fixed $c$. Let

$$
w(c)=\langle\omega(c),W_2(c)\omega(c)\rangle.
\tag{10}
$$

The inverse of the unduplicated precision in (4) is

$$
\left(rI_8-\frac{vv^t}{r}\right)^{-1}
=\frac1r\left(I_8+\frac{vv^t}{\delta^2}\right).
$$

The covariance factor $1/2$ and the two real-color copies therefore give the exact expression

$$
\boxed{
w=\frac12\sum_{j,a<b}\left[
\frac{|g_{ja}-g_{jb}|^2}{r_{ab}\delta_{ab}^2}
+\frac{((g_{ja}-g_{jb})\cdot v_{ab})^2}
{r_{ab}\delta_{ab}^4}\right].
}
\tag{11}
$$

In particular, the smallest precision eigenvalue is $\delta_{ab}^2/r_{ab}$, so

$$
w\le\frac12\sum_{j,a<b}
\frac{r_{ab}}{\delta_{ab}^4}|g_{ja}-g_{jb}|^2.
$$

Use $\delta_{ab}\ge(b-a)\rho$, $r_{ab}\le\kappa\rho$, and the elementary weighted path bound

$$
\sum_{a<b}\frac{|u_a-u_b|^2}{(b-a)^s}
\le4\zeta(s)\sum_a|u_a|^2,
\qquad s>1.
\tag{12}
$$

This proves

$$
\boxed{w\le2\kappa\zeta(4)\rho^{-3}G_\perp^2.}
\tag{13}
$$

If the chart additionally obeys $r_{ab}^2\le\beta\delta_{ab}^2$, the precision inverse is at most $\beta/r_{ab}$. Since $r_{ab}\ge\delta_{ab}$, the same argument gives the sharper bound

$$
\boxed{w\le2\beta\zeta(3)\rho^{-3}G_\perp^2.}
\tag{14}
$$

Both bounds retain the actual sum of squared cutoff gradients. They do not silently discard the number or overlap of partition pieces.

## Bounded full-space commutator

Fix $c$, change variables to $y=M^{1/2}z$, and put

$$
k=\frac{d_f}{2}=4m,
\qquad S=|y|^2-k.
$$

The vacuum probability density in $y$ is proportional to $e^{-|y|^2}$. Since $A_z\omega=iS\omega$ and $\mathbb ES=0$,

$$
B=\frac{3i}{2}S\omega,
\qquad
\mathbb ES^2=k.
\tag{15}
$$

Let $W=W_2$ for this calculation. It is a positive quadratic form in $y$, with mean $w$. Gaussian quadratic moments give

$$
\mathbb EW^2\le3w^2.
\tag{16}
$$

For completeness, $R^2=|y|^2$ has the gamma distribution with shape $k$, independently of the spherical direction. The homogeneity of $W^2$ gives

$$
\frac{\mathbb E(S^2W^2)}{\mathbb EW^2}
=\frac{\mathbb E((R^2-k)^2R^4)}{\mathbb ER^4}
=k+6.
\tag{17}
$$

On the orthonormal pair $\omega,S\omega/\sqrt k$, the operator $L$ is $3\sqrt k/2$ times a unitary off-diagonal matrix. It vanishes on their orthogonal complement. The two-column Hilbert--Schmidt bound therefore yields

$$
\begin{aligned}
\|WL\|^2
&\le\frac94\left(k\mathbb EW^2+\mathbb E(S^2W^2)\right)\\
&=\frac94(2k+6)\mathbb EW^2.
\end{aligned}
\tag{18}
$$

This estimate acts identically on the slow spin module and introduces no multiplicity factor from it. The adjoint of the bounded extension of $WL$ extends $LW$. Consequently

$$
\boxed{
\|[L,W_\chi]\|=\|[L,W_2]\|
\le3\sqrt3\sqrt{8m+6}\,w.
}
\tag{19}
$$

Equations (13) and (19) prove (2). All vectors appearing in these finite columns are neutral: $W_2$ is invariant under residual Cartan rotations. The estimate thus applies on the physical neutral fast fiber, with every oscillator level retained in its domain.

There is no state-tail assumption hidden in (19). The Gaussian moments estimate the finite columns of $L$, not the fast moments of the state being tested. Although $W_2u$ need not lie in $L^2$, its form pairing is defined by

$$
\langle L u,W_2u\rangle
=\langle W_2^{1/2}Lu,W_2^{1/2}u\rangle
=\langle W_2Lu,u\rangle
\tag{20}
$$

whenever the first form expression is defined, and the last expression extends continuously to all $L^2$ vectors. On a bounded separated chart, the already established potential estimate controls $\|zu\|$ by the charge form norm and the norm of $u$. Smooth slow multipliers and $L$ preserve that form domain. Thus approximation extends (7)--(8), and hence the additional term in (1), without assuming $z^2u\in L^2$. Only the first cutoff derivatives in (9) occur in its bound; second derivatives used to write an initial strong commutator are unnecessary in the form formulation.

This observation concerns the correction term. The total-dilation source itself still requires the admissibility or regularization used for the ordinary angular identity.

## Vacuum compression and sign

The same gamma calculation gives $\mathbb E(SW_2)=w$. Equations (5) and (15) imply

$$
\boxed{P\,i[L,W_\chi]P=3wP.}
\tag{21}
$$

Let $K=i[L,W_\chi]$, write $u=J_0a+v$ with $v\in QD(q)$, and suppose the closed block has the actual gap $q[v]\ge\Delta\|v\|^2$. With $w_*=\sup_cw(c)$, (19) gives

$$
\boxed{
\left|\langle u,Ku\rangle-3\int w(c)|a(c)|^2\,dc\right|
\le CNw_*\left[
2\|a\|\sqrt{\frac{q[v]}\Delta}
+\frac{q[v]}\Delta\right].
}
\tag{22}
$$

For an actual localized state, the elementary form inequality

$$
q[v]\le2q[u]+2\|DJ_0a\|^2
\tag{23}
$$

allows substitution of the existing vacuum-column and low-energy bounds. For example, if both terms on the right of (23) are $O(N^{-1})$ and $\Delta\asymp\rho$, the error in (22) is at most $Cw_*[\sqrt{N/\rho}+\rho^{-1}]$ when $\|a\|\le1$. Thus the leading vacuum contribution is identified without discarding the complement.

At each fixed $c$, however, $K$ is a finite-rank self-adjoint commutator with trace zero. If $w(c)>0$, (21) gives a strictly positive vacuum expectation, so $K$ must also have a negative direction in the neutral fast fiber. There is no full-space inequality $K\ge0$. Turning (21) into a useful sign statement requires the dynamical complement control in (22).

## Rank scale and collision

For normalized vectors, (2) gives the sufficient absolute source condition

$$
N^2\kappa\rho^{-3}\sup_cG_\perp(c)^2\longrightarrow0.
\tag{24}
$$

In particular, if $\kappa=O(N^k)$, $\rho=N^p$, and $G_\perp=O(N^a/\rho)$, it is enough that

$$
5p>k+2a+2.
\tag{25}
$$

The analogous near-collinear criterion replaces $\kappa$ by $\beta$. The far-field exponents already used in the local Schur argument leave a substantial margin for partitions whose transverse derivative budget is polynomial in rank.

A partition depending only on $c_e$ has $W_2=0$. This includes homogeneous partitions built from ratios of projected eigenvalue gaps. Its correction to ordinary angular cancellation is therefore exactly zero, even when its longitudinal gradients are large. This does not permit the inverse-gap estimates to be continued uniformly to a collision. It shows that a positive collision penalty cannot be inferred from this angular source algebra alone.

## Remaining interface

The result applies to a complete partition using one common scalar chart and its common $L$. It supplies the bounded correction that was left unevaluated in the angular partition discussion of [annulus-exhaustion.md](annulus-exhaustion.md).

Three distinct ingredients remain necessary for a global BFSS conclusion:

* A partition assembled from different scalar charts generally uses different $L_j$. The additional terms involving $L_j-L$ are not bounded by (19).
* The actual Schur source tests are $Z_{\varepsilon,j}A_{s,j}a_j$. Their difference from $A_{d,j}\phi_j$ must still be retained. No fixed-domain commutator is identified here with a moving-domain derivative, and no boundary functional is removed.
* Collision pieces, proper-block channels, and the natural-scale core still require dynamical defect estimates and norm accounting. Exact cancellation of their artificial angular boundaries does not make their physical mass small.

Accordingly, (1)--(25) close one concrete angular-source estimate while leaving the existence problem of #70 open.
