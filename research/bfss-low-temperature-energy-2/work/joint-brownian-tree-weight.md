# Joint Brownian tree weight

The product of the actual positive Brownian endpoint weights, when the Brownian copies are assigned the standard BKAR min-edge covariance, cannot satisfy a bound \(\exp(Ck n^2u)\), uniformly in the number \(k\) of replicas, even after integration of the tree edge parameters. An actual BFSS coherent state gives quadratic growth in \(k\). This occurs at identity holonomy and therefore inside every clustered-holonomy region.

The exact coupled Itô equation also gives a matching upper estimate in terms of the total replica covariance
\[
S(w)=\sum_{v,r=1}^k w_{vr}.
\]
For tree covariances this quantity can be of order \(k^2\), and its large values are not sufficiently suppressed by the edge integration.

The [entry](../ENTRY.md) was reread in full. The Brownian normalization and endpoint weight are those of [clustered Brownian minor](clustered-brownian-minor.md). The [Appell estimate](free-current-appell-bound.md) bounds current tensors by these same weights. The result below addresses this candidate correlated positive majorant. An identity making it the weight of an actual logarithmic forest has not been derived. Fermionic replica weakening and a covariance assigned to Brownian copies are distinct constructions until such a matching is proved.

## Coupled Itô equation

Let \(w\) be a real positive semidefinite \(k\times k\) matrix with \(w_{vv}=1\), and let
\[
d[W_\ell^v,W_m^r]_t=w_{vr}\delta_{\ell m}\,dt.
\]
Each marginal is the original BFSS process
\[
d\mathcal U_t^v
=\sqrt{\frac2n}\sum_\ell B_\ell\mathcal U_t^v\,dW_\ell^v(t)
+\frac Cn\mathcal U_t^v\,dt,
\qquad C=\sum_\ell B_\ell^2.
\]
For \(\mathcal V_t=\bigotimes_{v=1}^k\mathcal U_t^v\), Itô's product rule gives
\[
\boxed{
\begin{aligned}
d\mathcal V_t
&=\sqrt{\frac2n}\sum_{v,\ell}B_\ell^{(v)}
\mathcal V_t\,dW_\ell^v(t)
+Q_k(w)\mathcal V_t\,dt,\\
Q_k(w)
&=\frac1n\sum_\ell\sum_{v,r=1}^k
w_{vr}B_\ell^{(v)}B_\ell^{(r)},\\
\mathbb E_w\mathcal V_u&=e^{uQ_k(w)}.
\end{aligned}}
\tag{1}
\]
The diagonal terms of \(Q_k\) are exactly the marginal drifts \(C^{(v)}/n\); the off-diagonal terms are the cross-variation contributions. If \(w=rr^{\mathsf T}\), then
\[
Q_k(w)=\frac1n\sum_{\alpha,\ell}
\left(\sum_v r_{v\alpha}B_\ell^{(v)}\right)^2\ge0.
\tag{2}
\]
Thus the mean tensor propagator is the exponential of an actual positive Hermitian BFSS operator.

## Positive upper estimate

For a holonomy in an arc of length \(L<\pi\), put
\[
s=\sec(L/2),\qquad d=n^2-1,\qquad
R_v=\|\widetilde{\mathcal U}_u^v\Omega\|.
\]
The doubled coefficients \(L_\ell=\sqrt{2/n}\,\jmath_T(B_\ell)\) obey
\[
\left\|\sum_\ell L_\ell^\dagger L_\ell\right\|,
\quad
\left\|\sum_\ell L_\ell L_\ell^\dagger\right\|
\le \rho_L,\qquad \rho_L=7680s^2d.
\]
On the tensor product, the coefficients for independent noises are
\[
\mathbb L_{\alpha\ell}
=\sum_v r_{v\alpha}L_\ell^{(v)},
\qquad
\mathbb Q=\frac12\sum_{\alpha,\ell}\mathbb L_{\alpha\ell}^2.
\]
Assume now \(w_{vr}\ge0\), as for a BKAR tree covariance. Row/column Cauchy–Schwarz gives
\[
\left\|\sum_\ell L_\ell^{(v)\dagger}L_\ell^{(r)}\right\|
\le\rho_L,
\]
and the analogous opposite-order bound. Summing with the nonnegative coefficients \(w_{vr}\) therefore yields
\[
\left\|\sum_{\alpha,\ell}\mathbb L_{\alpha\ell}^\dagger
\mathbb L_{\alpha\ell}\right\|,
\quad
\left\|\sum_{\alpha,\ell}\mathbb L_{\alpha\ell}
\mathbb L_{\alpha\ell}^\dagger\right\|
\le\rho_L S(w),\qquad
\|\mathbb Q\|\le\frac{\rho_LS(w)}2.
\]
The same Itô norm-square estimate as in the single-weight note, now applied to the tensor vacuum, proves
\[
\boxed{
\begin{aligned}
\mathbb E_w\prod_{v=1}^kR_v^2
&\le e^{2\rho_LuS(w)},\\
\mathbb E_w\prod_{v=1}^kR_v
&\le e^{\rho_LuS(w)}.
\end{aligned}}
\tag{3}
\]
This estimate is valid for the actual coupled process, with all Itô cross terms retained. The exponential-Euler approximation of the tensor equation gives the same bounds uniformly in the temporal mesh.

At identity holonomy the doubled embedding is a star homomorphism representing the normalized trace. Its exact row/column bound improves \(\rho_L\) to \(480d\), by \(C\le240nd\). In particular, at this holonomy,
\[
\mathbb E_w\prod_vR_v\le e^{480duS(w)}.
\tag{4}
\]

## Actual coherent lower estimate

Fix identity holonomy. Let \(\mathscr F\) be the full finite fermion Fock module, with dimension
\[
D=2^{8d}.
\]
The vacuum realization is tracial, so pointwise
\[
R_v^2=D^{-1}\operatorname{Tr}
\bigl(\mathcal U_u^{v\dagger}\mathcal U_u^v\bigr).
\]
For any unit vector \(\zeta\in\mathscr F\), this implies
\[
\prod_vR_v
\ge D^{-k/2}
\left\|
\mathcal V_u\,\zeta^{\otimes k}
\right\|.
\]
Convexity of the norm, (1), and the spectral Jensen inequality for the positive exponential give
\[
\mathbb E_w\prod_vR_v
\ge D^{-k/2}
\left\|e^{uQ_k(w)}\zeta^{\otimes k}\right\|
\ge D^{-k/2}
\exp\!\left[
u\langle\zeta^{\otimes k},Q_k(w)\zeta^{\otimes k}\rangle
\right].
\tag{5}
\]
Put
\[
b_\ell=\langle\zeta,B_\ell\zeta\rangle,\qquad
A=\sum_\ell\langle\zeta,B_\ell^2\zeta\rangle,\qquad
b^2=\sum_\ell b_\ell^2.
\]
Since \(A\ge b^2\), the product-state expectation is
\[
\langle Q_k(w)\rangle_{\zeta^{\otimes k}}
=\frac1n\bigl[k(A-b^2)+S(w)b^2\bigr]
\ge\frac{S(w)b^2}{n}.
\tag{6}
\]
Here \(S(w)\ge0\) follows from positive semidefiniteness. No sign assumption on the individual entries is needed for this lower estimate.

Choose \(p=\lfloor n/2\rfloor\), \(q=n-p\), and the trace-orthonormal color direction
\[
H=\operatorname{diag}
\left(
\sqrt{\frac{q}{np}}\,I_p,\,
-\sqrt{\frac{p}{nq}}\,I_q
\right).
\]
Then \(\operatorname{Tr}H=0\), \(\operatorname{Tr}H^2=1\), and its nonzero root gap is
\[
\delta=\sqrt{\frac n{pq}}.
\]
For \(B_{(1,H)}=\sum_a H_aB_{1a}\), the one-particle quadratic matrix is \(\Gamma^1\otimes\operatorname{ad}H\), up to the fixed sign convention. It has \(16pq\) positive eigenvalues equal to \(\delta\), and their negative partners. A quadratic Majorana generator with positive one-particle eigenvalues \(\epsilon_j\) has maximal Fock eigenvalue \(\frac12\sum_j\epsilon_j\). Therefore
\[
\boxed{\quad
\max\operatorname{spec}B_{(1,H)}
=8\sqrt{npq}.
\quad}
\tag{7}
\]
Take \(\zeta\) to be a normalized maximizing Fock eigenvector. Since \(\sum_aH_a^2=1\),
\[
\frac{b^2}{n}
\ge\frac{\langle B_{(1,H)}\rangle_\zeta^2}{n}
=64pq
\ge16d.
\]
Equations (5)–(7) prove, for every allowed replica covariance,
\[
\boxed{\quad
\mathbb E_w\prod_{v=1}^kR_v
\ge
\exp\!\left[64pq\,uS(w)-4dk\log2\right]
\ge
\exp\!\left[16duS(w)-4dk\log2\right].
\quad}
\tag{8}
\]
Thus the \(S(w)\) dependence in the positive upper estimate is real, rather than an artifact of its Cauchy–Schwarz step. For example \(n=2\) gives the explicit lower bound
\(\exp[64uS(w)-12k\log2]\).

## Tree edge integration

For a tree \(T\) on \(k\) vertices and edge parameters \(t_e\in[0,1]\), let
\[
w^T_{vv}=1,\qquad
w^T_{vr}=\min_{e\in\mathrm{path}_T(v,r)}t_e
\quad(v\ne r).
\]
This is the usual positive tree covariance. Define its positive integrated weight
\[
I_T(u,n)=
\int_{[0,1]^{k-1}}
\mathbb E_{w^T(t)}\prod_{v=1}^kR_v\,dt.
\]
On the positive-measure region \(t_e\ge a\) for every edge,
\[
S(w^T)\ge ak^2+(1-a)k.
\]
Equation (8) consequently gives, for every tree and every \(0<a<1\),
\[
\boxed{\quad
I_T(u,n)\ge
(1-a)^{k-1}
\exp\!\left[
16du\bigl(ak^2+(1-a)k\bigr)-4dk\log2
\right].
\quad}
\tag{9}
\]
For \(k\ge2\), take \(a=1-1/k\). Then
\[
\boxed{\quad
\log I_T(u,n)\ge
16du(k^2-k+1)
-4dk\log2-(k-1)\log k.
\quad}
\tag{10}
\]
At every fixed \(n\ge2\) and \(u>0\), the right side grows quadratically in \(k\). In particular no finite constant \(C\), even one depending on that fixed \(u\), can make
\(I_T(u,n)\le e^{Ckdu}\) hold for all \(k\).

The effect need not be confined to parameters close to one. For the star tree, the mean covariance sum is
\[
\int S(w^T(t))\,dt=\frac{k^2+3k-1}{3}.
\]
This follows from mean edge covariance \(1/2\) between the center and a leaf, and mean \(\min(t_e,t_f)=1/3\) between distinct leaves. Jensen's inequality in the edge parameters and (8) give the additional bulk lower estimate
\[
I_T(u,n)\ge
\exp\!\left[
\frac{16du}{3}(k^2+3k-1)-4dk\log2
\right].
\tag{11}
\]

## Consequence for placement

The standard tree covariance and its edge integration do not turn this correlated product of full-source positive Brownian endpoint weights into a bound linear in the number of vertices. Ordinary exponential combinatorial factors, or factorial normalizations with logarithm \(O(k\log k)\), cannot absorb the quadratic growth in (10).

For independent Brownian copies, \(w=I\) and \(S(w)=k\); (3) instead gives the valid linear estimate \(\mathbb E\prod_vR_v\le e^{\rho_Luk}\), also directly by independence. Whether an actual forest identity admits that placement is a separate algebraic question.

This is an obstruction to the specified correlated positive majorant. It does not establish growth of a signed connected coefficient or rule out another forest representation, a common Brownian residual, or a different source allocation justified by the original expansion. The Appell tensor bound remains valid. Its use in an actual logarithmic expansion still requires the exact forest matching and the corresponding joint-weight placement.
