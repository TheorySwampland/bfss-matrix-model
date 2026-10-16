# Physical force tightness and vacuum source compatibility

## Result

Two new estimates strengthen the [actual fourth-moment source](core-diffuse-vacuum-source.md).

First, the complete force multiplier and its two differentiated-potential companions have uniform native form bounds. With the notation below, for
$M=W_\alpha,c(m),c(n)$,

$$
\boxed{
\|M f\|_{\mathcal H_{\mathsf A}}\le C\|f\|_{\mathcal H_{\mathsf A}},
\qquad
\|[\mathsf A,M]f\|\le C\bigl(\|f\|+\|h\nabla f\|\bigr)
}
\tag{1}
$$

locally on the fixed balanced support. The commutator estimate refers to the interior coefficient; the localized multiplier has its ordinary scalar cutoff treated in the form sense. For each actual response $Mw$,

$$
\boxed{
q_{\mathsf A}[\mathbf1_{(R,\infty)}(\mathsf A)Mw]
\le C/R+C\sqrt h,
\qquad
\|\mathbf1_{(R,\infty)}(\mathsf A)Mw\|^2
\le C/R^2+C\sqrt h/R.
}
\tag{2}
$$

Thus these force responses are tight at the physical $\mathsf A$ scale. The earlier loss in their form norm is removed by estimating the actual Clifford Hessian matrix and retaining a self-absorption term in the gradient-row identity.

Second, put $\mathsf D_h=h^{1/8}\mathsf A$ and let $\rho_{h,\alpha}=h^{1/4}b_{2,\alpha}$ be the complete actual source of the preceding theorem. A specified local second-order expression $\mathscr R_{h,\alpha}$ satisfies

$$
\boxed{
\|\mathscr R_{h,\alpha}\|_{\mathcal H_{\mathsf D_h}\to
\mathcal H_{\mathsf D_h}'}\le C,
\qquad
\|\rho_{h,\alpha}-\mathscr R_{h,\alpha}w\|_{
\mathcal H_{\mathsf D_h}'}\le Ch^{1/4}.
}
\tag{3}
$$

On the accepted negative endpoint branch, the actual vacuum representative $\psi$ obeys $\|w-\psi\|_{\mathcal H_{\mathsf A}}=o(1)$. Therefore (3) permits a genuine replacement of the input in the form dual, and then in every fixed finite $\mathsf D_h$ band. The resulting compatibility system has only five nonvacuum occupation components. Its zero-occupation component remains uncontrolled.

The complete source expression is formally skew-adjoint. The proof preserves the full force, cubic Gauss source and first form-dual error. It does not turn the source into a positive operator, obtain fixed-scale tightness of the complete raw response, or prove that its inactive amplitude vanishes. This sixty-seventh-batch derivation is pending independent review.

## Physical interface

Keep the original global physical Hamiltonian or its original native full Dirichlet realization, with the complete Clifford module. All observations and buffers are gauge-invariant scalars in a fixed compact interior balanced annulus. Use

$$
\begin{gathered}
d=N^2-1,\quad h=d^{-1},\quad s=\sqrt{d/N},\quad\delta=hs,\\
L=-h^2\Delta+2\Phi+2U,\quad
\Phi=\delta\mathcal J(\mathcal A(y)),\quad \mathsf A=L/h,\\
u\in\operatorname{Ran}\mathbf1_{[0,\varepsilon]}(L),\quad
\|u\|=1,\quad \varepsilon\le C_0h^{5/3},\quad w=gu,\\
0<x_-\le x\le\rho,\quad s\mu\le M_0,\quad
\mu=\|\mathcal A(y)\|,\quad |\nabla g|\le Cs,\\
W_\alpha=c(E(\nabla U)e_\alpha),\quad
m=sDb_y(\nabla U)e_\alpha,\quad
n=s\mathcal A E(\nabla U)e_\alpha.
\end{gathered}
\tag{4}
$$

The actual $g$ has only its first weak derivative. Auxiliary smooth buffers can be chosen as in the accepted local $H^2$ estimate. The ordinary kinetic bound on the support is

$$
\|h\nabla f\|^2\le C\bigl(\|f\|^2+hq_{\mathsf A}[f]\bigr).
\tag{5}
$$

All local form expressions are first defined on compact physical smooth vectors and then closed. No charge is assumed to preserve a native Dirichlet spectral interval.

## Clifford matrix contraction

The needed matrix estimate applies to Clifford-linear entries, including rectangular operator matrices. If $L:E\to F$ is a real one-particle contraction, then

$$
\left\|\sum_a M_a\otimes c_F(Le_a)\right\|
\le
\left\|\sum_a M_a\otimes c_E(e_a)\right\|.
\tag{6}
$$

Indeed, $e\mapsto Le\oplus(1-L^*L)^{1/2}e$ is an isometry into $F\oplus E$. The induced Clifford representation preserves the matrix norm. The tracial conditional expectation onto the Clifford algebra of $F$ removes the auxiliary component and is completely contractive. Scaling proves the corresponding bound with a factor $\|L\|$ for any real map. This argument also covers rectangular matrices by their usual block embedding.

Use the accepted finite-color Lie–Clifford bound
$\|(f_{abc}c(e_c\otimes\xi))_{ab}\|\le C\sqrt N$ for a fixed unit spin column $\xi$. There are only nine spatial indices and thirty-six antisymmetric spatial pairs. Equation (6) allows arbitrary bounded real maps on their Clifford coefficient vectors without replacing the matrix norm by a full Frobenius norm.

Let $X=\mathfrak{su}(N)^9$, let $Y$ have the thirty-six commutator components, and write

$$
\mathfrak c(y)=([y_i,y_j])_{i<j},\qquad
U=\frac{s^2}{2}\|\mathfrak c(y)\|^2,\qquad
B_y=D\mathfrak c(y),\qquad H=D^2\mathfrak c.
\tag{7}
$$

Here $H$ is a constant Lie tensor and $\|B_y\|\le C\mu$. For any real map $L:X\to F$ into the one-particle space, define the operator matrix
$\mathcal K_L=(c(LD^3U[e_j,e_k]))_{jk}$.
Differentiating the quartic potential gives three terms:

$$
\begin{aligned}
D^3U[\xi,\eta,\zeta]
=s^2\bigl(&\langle H[\xi,\eta],B_y\zeta\rangle
+\langle H[\xi,\zeta],B_y\eta\rangle\\
&+\langle H[\eta,\zeta],B_y\xi\rangle\bigr).
\end{aligned}
\tag{8}
$$

The first term in $\mathcal K_L$ has entries
$c(LB_y^*H[e_j,e_k])$ and norm at most $C\|L\|\mu\sqrt N$, by (6) and the Lie–Clifford bound. For the second, introduce the rectangular matrix
$\mathcal H_L(j,a)=\sum_l c(Le_l)H_{a,jl}$.
Its norm is at most $C\|L\|\sqrt N$, and the term is
$\mathcal H_L(B_y\otimes I)$. The third term is its adjoint. Consequently,

$$
\boxed{
\|\mathcal K_L\|\le Cs^2\|L\|\mu\sqrt N
\le C\|L\|\sqrt d.
}
\tag{9}
$$

Taking $L=E_\alpha$, the isometric charge column, bounds the actual Clifford Hessian of the vector defining $W_\alpha$. This estimate keeps the Lie contractions which were lost in the earlier $O(d)$ Frobenius estimate.

## Gradient row estimate

The next identity is useful for any real one-particle coefficient $v(y)$. Put

$$
v_j=\partial_jv,\quad C_j=c(v_j),\quad
\mathcal M_{jk}=c(\partial_j\partial_kv),\quad
D_j=h\partial_j,\quad T_v=\sum_j C_jD_j.
\tag{10}
$$

Write $L_v=\|Dv\|_{\rm op}$, $F_v=\|Dv\|_{\rm HS}$,
$M_v=\|\mathcal M\|$ and $\Delta_v=|\Delta v|$.
The exact adjoint is $T_v^*=-T_v-hc(\Delta v)$. Since the $D_j$ commute, its square separates into the scalar principal metric and the actual differentiated coefficients:

$$
\begin{aligned}
T_v^*T_v
={}&-\sum_{j,k}\langle v_j,v_k\rangle D_jD_k
-h\sum_{j,k}C_j\mathcal M_{jk}D_k
-hc(\Delta v)T_v.
\end{aligned}
\tag{11}
$$

After integration by parts in the first term, the additional scalar vector has components
$r_k=\langle\Delta v,v_k\rangle+\sum_j\langle v_j,\partial_j\partial_kv\rangle$.
Its norm is at most $\Delta_vL_v+F_vM_v$. To see the second bound, apply $\mathcal M$ to a coordinate vector tensored with a fixed unit spinor; the squared column norm is exactly the sum of the squared one-particle lengths. The Clifford row $(C_j)_j$ has norm $F_v$. Thus, with $n_f=\|f\|$ and $K_f=\|h\nabla f\|$,

$$
\|T_vf\|^2
\le L_v^2K_f^2
+h n_f(\Delta_vL_v+2F_vM_v)K_f
+h\Delta_v n_f\|T_vf\|.
\tag{12}
$$

The final term is retained as written and absorbed by Young's inequality. In particular,

$$
L_v\le C,\quad F_v\le C\sqrt d,\quad
M_v\le C\sqrt d,\quad \Delta_v\le Cd
\quad\Longrightarrow\quad
\|T_vf\|\le C(n_f+K_f).
\tag{13}
$$

There is no smallness assertion for $h\Delta v$; it is bounded and multiplies $T_vf$ itself. Replacing this term by an unrestricted Clifford row norm would reintroduce the discarded rank loss.

## Complete force multiplier

For $v=E(\nabla U)e_\alpha$, the derivative is $E_\alpha\operatorname{Hess}U$, with operator norm bounded and Hilbert–Schmidt norm at most $C\sqrt d$. Equation (9) gives its Clifford Hessian norm, and the exact Laplacian is $\Delta v=32dE(y)e_\alpha$. Thus (13) applies.

The same estimates hold for $v=m,n$ from (4). Here is the additional coefficient check. The matrix components of the force obey
$\|\nabla_iU\|_{\rm op}\le Cs^2\mu^3\le C/s$.
This follows from the explicit double commutator formula for $\nabla U$; each $\|\operatorname{ad}_{y_i}\|$ is bounded by $\mu$, by normalized spin partial trace of $\mathcal A$. Therefore

$$
\|Dm\|_{\rm op}+\|Dn\|_{\rm op}\le C,
\qquad
\|Dm\|_{\rm HS}+\|Dn\|_{\rm HS}\le C\sqrt d.
\tag{14}
$$

For example, $Dm=sD^2b[\cdot,\nabla U]+sDb\operatorname{Hess}U$. The first operator norm uses the matrix force bound just stated, and the second uses $s\|Db\|\le C$.
Its Clifford Hessian is the sum of the two transposed matrices formed from $sD^2b\operatorname{Hess}U$, and the matrix formed from $sDbD^3U$. The first two have norm at most $Cs\sqrt N=C\sqrt d$ by the Lie–Clifford matrix bound. The last uses (9) with $L=sDb$, whose norm is bounded. For $n$, replace these terms by $s\mathcal A_jE\operatorname{Hess}U$, its transpose, and $s\mathcal AE D^3U$. The same rectangular Lie–Clifford estimate applies. The complete Laplacian contractions already retained in the finite source give $|\Delta m|+|\Delta n|\le Cd$.

For all three vectors, the full interior multiplication commutator is

$$
[\mathsf A,c(v)]
=-2T_v-hc(\Delta v)+[2\Phi,c(v)]/h.
\tag{15}
$$

Its last term is bounded: the one-particle commutator frequency is at most $C\delta\mu/h=Cs\mu$. Equations (13)–(15) prove the second estimate in (1). Since $c(v)^2=|v|^2$ is a bounded scalar with bounded gradient, the scalar form product identity, (5) and (15) give

$$
q_{\mathsf A}[c(v)f]
=\operatorname{Re}q_{\mathsf A}(f,|v|^2f)
+\operatorname{Re}\langle c(v)f,[\mathsf A,c(v)]f\rangle
\le C\|f\|_{\mathcal H_{\mathsf A}}^2.
\tag{16}
$$

An enclosing scalar buffer contributes only its first-derivative form product term. This proves the first estimate in (1) and its dual counterpart.

For the actual $w=gu$, the complete weak source is

$$
\begin{aligned}
\mathsf A(c(v)w)
&=g[\mathsf A,c(v)]u+c(v)\mathsf Aw+E_{v,g},\\
E_{v,g}&=-2h\,c(Dv[\nabla g])u,\qquad
\|E_{v,g}\|\le Ch^{3/4}.
\end{aligned}
\tag{17}
$$

The first term is bounded in $L^2$ by (5), the second is $O(h^{1/4})$ in the form dual, and the last has the displayed ordinary bound. The standard spectral estimate for $Af=b+e$, with bounded $b$ and $\|e\|_{\mathcal H_A'}\le Ch^{1/4}$, proves (2).

The accepted position source
$\mathsf A(aR_\alpha w)=6iaP_\alpha w+O_{\mathcal H_{\mathsf A}'}(h^{1/4})$
has the same physical energy-tail bound. Therefore the full raw representative
$k_\alpha^0=-r_\alpha-iW_\alpha w+iaR_\alpha w$ satisfies

$$
\|\mathbf1_{(R,\infty)}(\mathsf A)(k_\alpha+r_\alpha)\|
\le C/R+Ch^{1/4}/\sqrt R+Ch^{3/4},\qquad R\ge1.
\tag{18}
$$

The last term is the actual $L^2$ difference between $k$ and $k^0$. Thus fixed-scale raw norm escape is entirely shared with the normalized Jacobian response; the force and position components are now physically tight. This does not bound the high-energy part of $r_\alpha$.

## Complete differential source

Retain the precise finite family and coefficients of the preceding source theorem:

$$
\begin{gathered}
T_0=\sqrt h\,s\,c(b(\pi)e_\alpha),\quad
T_1=\sum_jc(\mathcal A B_j)D_j,\quad
T_2=\sum_jc(\mathcal A_jb e_\alpha)D_j,\\
B_j=(\partial_jb)e_\alpha,\quad
M_1=N^{-1}\sum_jc(B_j)\mathcal J(\mathcal A_j),\\
\lambda_0=-4h^{-1/2},\quad\lambda_1=4is^2,\quad\lambda_2=2is^2,\\
C_\alpha=2M_1+2c(m)-2c(n)+32iR_\alpha,\\
\mathfrak B_\alpha=\sum_{i=0}^2\lambda_iT_i+C_\alpha,
\qquad \mathscr R_{h,\alpha}=h^{1/4}[\mathsf A,\mathfrak B_\alpha].
\end{gathered}
\tag{19}
$$

This is the complete differential expression. In operator norms it is given a real enclosing buffered extension, equal to this expression on a neighborhood of the supports of $w$ and $\psi$. In particular, the cubic $M_1$ and its Clifford-linear part are retained. On the compact physical core the exact adjoints are

$$
\begin{gathered}
T_0^*=T_0,\qquad T_i^*=-T_i-16hNR_\alpha\quad(i=1,2),\\
M_1^*=M_1-16iR_\alpha,\qquad C_\alpha^*-C_\alpha=-96iR_\alpha,\\
\mathfrak B_\alpha^*-\mathfrak B_\alpha
=\bigl(16hN(\lambda_1+\lambda_2)-96i\bigr)R_\alpha=0,\\
\boxed{\mathscr R_{h,\alpha}^*=-\mathscr R_{h,\alpha}.}
\end{gathered}
\tag{20}
$$

The cancellation uses $hNs^2=1$. Removing the imaginary $R_\alpha$ term or the linear component of the cubic source before this calculation would spoil the exact adjoint identity.

For arbitrary compact inputs, the already established finite coefficient estimates have the homogeneous form

$$
\begin{aligned}
\|[\mathsf A,T_i]f\|&\le Ch^{1/4}
\bigl(\|f\|+\|h\nabla f\|+\|h^2\operatorname{Hess}f\|\bigr),\\
\|[\mathsf A,C_\alpha]f\|&\le Ch^{-1/4}
\bigl(\|f\|+\|h\nabla f\|\bigr),\\
\|\mathscr R_{h,\alpha}f\|&\le C\|f\|_{H_h^2}.
\end{aligned}
\tag{21}
$$

The cubic part still accounts for the possible $h^{-1/4}$ in the second line; (1) improves the other terms. These estimates use the actual left quantization, full Yukawa and force coefficients, and all ordering corrections. They are not an assumed third-source derivative.

Apply (21) to a real outer buffered expression $\eta\mathscr R_{h,\alpha}\eta$. The auxiliary buffer has $h\nabla\eta$ and $h^2\Delta\eta$ bounded, so it is a uniform multiplier of $H_h^2$. The exact skew adjoint gives the dual $L^2\to H_h^{-2}$ bound. Hilbert Sobolev interpolation yields

$$
\|\eta\mathscr R_{h,\alpha}\eta\|_{H_h^1\to H_h^{-1}}\le C.
\tag{22}
$$

This interpolation is performed in the ambient finite Clifford Hilbert space and then restricted to the physical sector; the scalar Laplacian and the buffers respect the gauge action. It does not change the Hamiltonian realization. By (5), for $\mathsf D_h=h^{1/8}\mathsf A$,
$\|f\|_{H_h^1}^2\le C(\|f\|^2+h^{7/8}q_{\mathsf D_h}[f])$.
Its dual embedding and (22) prove the operator bound in (3).

## Actual cutoff replacement

It remains to pass from the specified $b_2$ to a differential expression on $w$, using only the first derivative of $g$. The second-order coefficients in (21) come from the two actual symbols
$F^{(1)}=\mathcal A(\xi)Db_y(\xi)e_\alpha$ and
$F^{(2)}=\mathcal A(y)b(\xi)e_\alpha$.
Their left quantizations have the exact divergence forms

$$
\begin{gathered}
S_i=\operatorname{Op}_{\rm left}(c(F^{(i)}))
=\sum_{j,k}\pi_j M_{jk}^{(i)}\pi_k
+8ihN c(E(\pi)e_\alpha),\\
M_{jk}^{(1)}=\tfrac12c(\mathcal A_jB_k+\mathcal A_kB_j),\qquad
M_{jk}^{(2)}=\tfrac12c(\mathcal A\,\partial_j\partial_kb\,e_\alpha),\\
\sum_j\partial_jM_{jk}^{(i)}=8N c(E_ke_\alpha),\qquad
\|M^{(i)}\|\le C\mu\sqrt N\le C.
\end{gathered}
\tag{23}
$$

The matrix bound for $M^{(1)}$ uses a rectangular Lie–Clifford matrix composed with $Db$. For $M^{(2)}$ it uses (6) on the constant Clifford Hessian of $b$. The divergence correction in (23) is retained.

Consequently, $\mathscr R_{h,\alpha}$ is in divergence form with second-order block norm at most $Ch^{-1/4}$. The remaining first-order symbol has norm at most $C|\xi|$, including the divergence correction. Its commutator with the actual scalar $g$ therefore obeys the weak estimate

$$
\|[\mathscr R_{h,\alpha},g]\|_{H_h^1\to H_h^{-1}}
\le C\bigl(hs h^{-1/4}+hs\bigr)\le Ch^{1/2}.
\tag{24}
$$

For the second-order part this follows by placing one derivative on $g$ in either factor of its quadratic form. No Hessian of $g$ occurs.

The explicit source $b_2$ from the preceding theorem consists of
$\sum_i\lambda_i(gf_i+[S_\beta,g]S_\beta v_i)$,
$gf_C+[S_\beta,g]S_\beta v_C$, and $-12aK_\alpha w$.
After multiplication by $h^{1/4}$, all its ordinary cutoff terms and the last term are $O(h^{1/4})$ or smaller. The $Lu$ terms are also smaller, by homogeneity on the original spectral vector $Lu/\varepsilon$. Thus

$$
\|\rho_{h,\alpha}-g\mathscr R_{h,\alpha}u\|\le Ch^{1/4},
\qquad
\|\rho_{h,\alpha}-\mathscr R_{h,\alpha}w\|_{
\mathcal H_{\mathsf D_h}'}\le Ch^{1/4}.
\tag{25}
$$

The second statement uses (24), the actual ordinary kinetic bound and the dual embedding. This completes (3). The first source error $e_1$, of size $h^{1/8}$ in $\mathcal H_{\mathsf A}'$, has not been differentiated. Its contribution remains in the preceding finite-band identity

$$
\|\mathbf1_{[0,T]}(\mathsf D_h)
(\mathsf D_h^2k_\alpha-\rho_{h,\alpha})\|
\le C(1+T)^{3/2}h^{3/16}+CT^2h^{3/4}.
\tag{26}
$$

For the actual input, (1) also permits the shorter source expression
$h^{1/4}g[\mathsf A,\sum_i\lambda_iT_i+2M_1]u$
in (25), with another $O(h^{1/4})$ ordinary error. This is an asymptotic statement about this input. The complete expression (19) is still used in the exact adjoint and domain argument.

## Actual vacuum compatibility

Now assume the common negative endpoint branch on a fixed positive-potential patch with the accepted frame gap. Let $P_j$ denote its active occupation projections, and let
$\psi=P_0\varphi w$ be the actual compact vacuum representative. The accepted full vacuum system gives

$$
\|w-\psi\|_{\mathcal H_{\mathsf A}}=o(1),\qquad
\|\psi\|_{\mathcal H_{\mathsf A}}\le C,\qquad
\|(1-\zeta P_0)k_\alpha\|=o(1).
\tag{27}
$$

The complete compressed operators $Q_{0,\alpha}=P_0Q_\alpha P_0$ and $B_0=P_0(\Phi+2U)P_0$ are local form expressions. They satisfy the accepted actual relation
$k_\alpha=h^{-1}[Q_{0,\alpha},B_0]\psi+o_{L^2}(1)$,
with the full even connection, weighted one-occupation system and Gauss terms retained. No self-adjoint Dirichlet realization of $Q_0$ is assumed here.

Combining (3) and (27), using $\|f\|_{\mathcal H_{\mathsf D_h}}\le\|f\|_{\mathcal H_{\mathsf A}}$, gives the new legal input replacement

$$
\boxed{
\|\rho_{h,\alpha}-\mathscr R_{h,\alpha}\psi\|_{
\mathcal H_{\mathsf D_h}'}=o(1),\qquad
F(\mathsf D_h)\rho_{h,\alpha}
=F(\mathsf D_h)\mathscr R_{h,\alpha}\psi+o_{L^2}(1)
}
\tag{28}
$$

for each $F\in C_c([0,\infty))$. The second equality follows because
$F(\mathsf D_h):\mathcal H_{\mathsf D_h}'\to L^2$ has bounded norm
$\sup_{\lambda\ge0}\sqrt{1+\lambda}|F(\lambda)|$.
No rate in $w-\psi$ is needed. In particular, the second-order expression is not applied to this error with an unjustified claim of ordinary norm smallness.

The actual source vacuum constraint from the preceding theorem now becomes

$$
\boxed{
\|(1-\zeta P_0)F(\mathsf D_h)
\mathscr R_{h,\alpha}\psi\|\longrightarrow0.
}
\tag{29}
$$

There are only five nonvacuum equations in (29). Indeed, the terms of $\mathscr R_h$ have either Clifford degree one and differential order at most two, or Clifford degree three and differential order at most one. A position derivative of a moving vacuum section raises active occupation by at most two; differentiating twice raises it by at most four. Multiplication by a Clifford polynomial of degree $p$ raises it by at most $p$. Consequently,

$$
P_{\ge6}\mathscr R_{h,\alpha}\psi=0
\quad\hbox{in the local form dual}.
\tag{30}
$$

For smooth sections this is the direct CAR identity obtained by differentiating $\beta_i\psi=0$. Compact vacuum approximation and (3) extend it to the actual section. The cubic source, and hence the complete Gauss contribution, is included in this occupation count.

The accepted buffered occupation multipliers obey
$[\mathsf D_h,P_j]:\mathcal H_{\mathsf D_h}\to\mathcal H_{\mathsf D_h}'=O(h^{3/32})$.
The resolvent identity therefore bounds its commutator with $P_j$ from the form dual to $L^2$ by the same order. Approximate a fixed compactly supported $F(\lambda)$ by polynomials of the form $(1+\lambda)^{-1}p((1+\lambda)^{-1})$ in the weighted norm $\sup\sqrt{1+\lambda}|\cdot|$. This proves that $[F(\mathsf D_h),P_j]:\mathcal H_{\mathsf D_h}'\to L^2$ tends to zero. Moving the projections through the fixed spectral filter in (29) is thus legitimate, and gives

$$
\boxed{
\|F(\mathsf D_h)P_j\mathscr R_{h,\alpha}\psi\|\longrightarrow0,
\qquad j=1,\ldots,5,\qquad F\in C_c([0,\infty)).
}
\tag{31}
$$

All projections in these localized statements have a common enclosing buffer equal to one on the differential source support. These are actual equations for the specified source acting on the actual vacuum representative, not equations for an arbitrary principal symbol or an independently chosen Fock vector.

## Remaining zero-occupation component

The equations (31) leave $P_0\mathscr R_{h,\alpha}P_0\psi$. Its formal compression is skew-adjoint by (20), and the compatibility equations supply no positive lower bound for its norm. The physical force tightness (2) and the $O(h)$ raw vacuum connection remove two previously uncontrolled pieces, but do not remove the inactive derivative or the cubic Gauss source.

Even vanishing of this next source on every positive finite $\mathsf D_h$ band would only force the current scaled raw measure toward its zero endpoint. It would not, by itself, exclude escape at a slower diverging physical energy. For example, at the level of spectral estimates alone, energies $\lambda_h=|\log h|$ escape every fixed $\mathsf A$ band while $h^{1/8}\lambda_h$ and $h^{1/4}\lambda_h^2$ both tend to zero. This observation is not a construction of a physical BFSS state.

A closure must therefore control the surviving inactive commutator at physical scale, or provide a coercive estimate uniform down to the zero endpoint of the scaled measure. Neither follows from a finite occupation count, skew adjointness, or the fourth-moment bound. No further source iteration is claimed here.

## Sixty-eighth-batch continuation

The [sixty-eighth-batch zero-source theorem](core-vacuum-zero-source.md) combines the actual angular balance with physical Gauss/Casimir coercivity. It excludes the region $t-81/4-t^2/(240x^6a^2)<0$ and makes the localized raw/Jacobian and full filtered zero-occupation source vanish there. The remaining region still lacks a complete fixed-physical-energy tightness or positive zero-source identity.
