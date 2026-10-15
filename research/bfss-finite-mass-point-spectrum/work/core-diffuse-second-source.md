# Second-source cancellation and the lower raw energy scale

## Result

The complete actual raw response has a lower physical energy scale than the one obtained in the [physical-gradient transfer](core-diffuse-physical-gradient-transfer.md). There is an explicitly specified physical form vector $k_\alpha^0$ such that

$$
\boxed{
\|k_\alpha-k_\alpha^0\|\le Ch^{3/4},
\qquad
\|k_\alpha^0\|\le C,
\qquad
q_{\mathsf A}[k_\alpha^0]\le Ch^{-1/4}.
}
\tag{1}
$$

Consequently the complete response, with its Gauss and force terms retained, satisfies

$$
\boxed{
\left\|\mathbf1_{(T/h^{1/4},\infty)}(\mathsf A)k_\alpha\right\|^2
\le C/T^2+Ch^{3/4}/T+Ch^{3/2},\qquad T\ge1.
}
\tag{2}
$$

This is unconditional with respect to $\ell$. The original mass packet, every Clifford mode and the original physical realization are retained. No covariant spectral projection is exchanged with a physical projection.

The gain comes from the actual second derivatives in the physical source. Their commuting Fourier variables turn the Hessian contraction into the quadratic BFSS potential of the momentum variable. A variable-Clifford integration identity controls the complete zero-order partner in that source and improves the force estimate to the same scale. The physical cutoff error is localized as a whole, preserving the already small norm of the contracted response.

Thus the former $\sqrt h\,\mathsf A$ measure concentrates at zero. A possible raw defect is now asymptotically tight in $h^{1/4}\mathsf A$, and any weak limit at that scale has a bounded second moment. On $\ell\to0$ it still escapes every fixed finite $\mathsf A$ band. This sixty-fourth-batch derivation does not prove that the remaining mass vanishes. The new mathematical derivations are pending independent review.

## Actual interface

Use all notation and domains of the physical-gradient transfer, with

$$
\begin{gathered}
d=N^2-1,\quad h=d^{-1},\quad s=\sqrt{d/N},\quad\delta=hs,\qquad
L=-h^2\Delta+V,\quad V=2\Phi+2U,\quad\mathsf A=L/h,\\
\Pi=\mathbf1_{[0,\varepsilon]}(L),\quad u\in\operatorname{Ran}\Pi,
\quad\|u\|=1,\quad\varepsilon\le C_0h^{5/3},\quad w=gu,\\
P_\alpha=c(sb e_\alpha),\quad P_j=\partial_jP_\alpha,\quad
W_\alpha=c(E(\nabla U)e_\alpha),\quad
R_\alpha=c(E(y)e_\alpha),\quad a=6U/x^2,\\
F_j=g h\partial_j u,\quad
(J_\alpha\psi)_j=\sqrt h P_j\psi,\quad
H_\alpha=J_\alpha^*\mathbf F,\quad r_\alpha=H_\alpha/\sqrt h.
\end{gathered}
\tag{3}
$$

Every actual observation and buffer is a real gauge-invariant scalar on a fixed compact interior balanced annulus. On its support $0<x_-\le x\le\rho$, $s\|\mathcal A(y)\|\le M$ and $|\nabla g|\le Cs$. The actual observation itself needs only first weak derivatives. Constants depend on the fixed buffers, not on rank.

The accepted covariant form is positive by the full sixteen-charge trace. The actual gradient satisfies
$\|\mathbf F\|_{\mathcal H_{\rm cov}}\le C$ and
$\mathsf A_{\rm cov}\mathbf F=\mathbf b+\mathbf e$, where
$b_j=-g(\partial_jV)u+g\partial_jLu$ and the cutoff error is supported where the derivatives of $g$ are supported.
The preceding physical transfer gives, uniformly for every such observation,

$$
\begin{gathered}
J_\alpha^*J_\alpha=16x^2I,\qquad
\|H_\alpha\|\le C\sqrt h,\qquad
q_{\mathsf A}[H_\alpha]\le C\sqrt h,\\
\mathsf A H_\alpha=J_\alpha^*\mathbf b-C_\alpha^*\mathbf F
+J_\alpha^*\mathbf e,\\
C_\alpha^*\mathbf F
=2\sqrt h\sum_{j,l}(\partial_l\partial_jP_\alpha)h\partial_lF_j
-\frac1{\sqrt h}\sum_j[V,P_j]F_j,\\
k_\alpha=-r_\alpha-iW_\alpha w+iaR_\alpha w
-h\sum_jP_j(\partial_jg)u.
\end{gathered}
\tag{4}
$$

Localized versions of $J_\alpha$ and its adjoint are uniformly bounded between the respective form spaces. The last term in (4) is $O_{L^2}(h^{3/4})$. We improve the two actual source terms in its middle line before estimating the physical spectrum.

## Commuting actual Hessian

An auxiliary enclosing observation can have enough ordinary second-derivative control without imposing that control on $g$. Begin with a larger gauge-invariant Lipschitz plateau $\zeta_0$, with Lipschitz constant $Cs$, and average it over the Euclidean ball of radius $r=c/s$. Buffers are chosen so that the resulting $\zeta$ is still one on a neighborhood of the support under consideration. Orthogonal invariance of the ball preserves gauge invariance. The boundary-integral formula for this average gives

$$
\|\nabla\zeta\|_\infty\le Cs,
\qquad
\|\Delta\zeta\|_\infty\le Cds^2,
\qquad
h^2\|\Delta\zeta\|_\infty\le C/N.
\tag{5}
$$

These bounds can also be obtained by smooth radial approximations of the ball average. Only the stated weak derivative bounds are needed. The ordinary local kinetic estimate and the original spectral equation imply

$$
\|h\nabla(\zeta u)\|\le C,
\qquad
\|h^2\Delta(\zeta u)\|\le C,
\qquad
\|h^2\operatorname{Hess}(\zeta u)\|_{L^2({\rm HS})}\le C.
\tag{6}
$$

Indeed $h^2\Delta u=Vu-Lu$ in the interior, $V$ is bounded on the enlarged support, and the two cutoff terms are bounded by (5) and the local kinetic estimate. The final equality of Hessian and Laplacian norms is Plancherel on the compactly supported vector $\zeta u$. This argument uses the original spectral vector, not a charge image in an asserted Dirichlet spectral subspace.

The Hessian of $P_\alpha$ is constant, and its quadratic symbol is

$$
\sum_{j,l}(\partial_j\partial_lP_\alpha)\xi_j\xi_l
=2s\,c(b(\xi)e_\alpha),
\qquad
\|c(b(\xi)e_\alpha)\|\le C|\xi|^2.
\tag{7}
$$

The last bound is the dimension-independent Hilbert–Schmidt commutator inequality for the nine matrices $\xi_i$ in the quadratic potential. It holds for each spin label and all fermion modes. In particular, (7) uses two derivatives of the same vector. It is sharper than the norm of the Hessian acting on an arbitrary coordinate tensor.

Insert $F_j=g h\partial_j u$ in the derivative part of $C_\alpha^*\mathbf F$. The term in which both derivatives reach $u$ is bounded by (6)–(7), and the term in which one derivative reaches $g$ uses the preceding full Hessian-matrix bound $\|\operatorname{Hess}P_\alpha\|\le C\sqrt d$. Hence

$$
\left\|2\sqrt h\sum_{j,l}(\partial_l\partial_jP_\alpha)h\partial_lF_j\right\|
\le C\sqrt h\,s+Chs
\le Ch^{1/4}.
\tag{8}
$$

No second derivative of the actual observation occurs in (8).

## Variable Clifford contraction

A useful integration identity controls the other source term. Let $L_j(y)$ be real one-particle vectors, define $D_j=h\partial_j$ and
$T_L=\sum_jc(L_j)D_j$.
Write $L:\mathbb R^{9d}\to\mathbb R^{16d}$ for the coefficient map and use its ordinary operator and Hilbert–Schmidt norms. For a compact input $\psi$,

$$
\begin{aligned}
\|T_L\psi\|^2
={}&\sum_{j,k}\langle D_j\psi,(L_j\cdot L_k)D_k\psi\rangle\\
&-h\sum_{j,k}\left\langle\psi,
\partial_j\!\left(\frac{[c(L_j),c(L_k)]}{2}\right)D_k\psi\right\rangle.
\end{aligned}
\tag{9}
$$

To obtain (9), split the Clifford product into its scalar Gram part and antisymmetric part. Integrate the left derivative in the latter once. Its two-derivative term vanishes because $D_jD_k=D_kD_j$ while the coefficient is antisymmetric in $j,k$.
The coefficient row in the second line is bounded by
$C\|L\|_{\rm HS}(|\operatorname{div}L|+\|\partial L\|_{\rm F})$.
The first term comes from $c(\operatorname{div}L)c(L_k)$; the second is the product of the Clifford row $(c(L_j))_j$ with the differentiated coefficient matrix, plus its reversed product. Thus

$$
\|T_L\psi\|^2
\le\|L\|_{\rm op}^2\|h\nabla\psi\|^2
+Ch\|L\|_{\rm HS}
(|\operatorname{div}L|+\|\partial L\|_{\rm F})
\|\psi\|\|h\nabla\psi\|.
\tag{10}
$$

Coefficient norms in (10) are suprema on the support. Approximation extends the inequality to compact ordinary $H^1$ inputs with the displayed finite bounds.

For the zero-order part of $C_\alpha^*\mathbf F$, take
$B_j=(\partial_jb)e_\alpha$ and $L_j=\mathcal A B_j$.
The BFSS coefficient identities give

$$
\begin{gathered}
\|Db\|_{\rm op}\le2\|\mathcal A\|,
\quad \sum_j|B_j|^2=16Nx^2,
\quad \sum_j\mathcal A_jB_j=16N E(y)e_\alpha,\\
\sum_l\mathcal A_l^*\mathcal A_l=18NI,
\qquad
\sum_{l,j}|\partial_lB_j|^2=144Nd,
\qquad \mathcal A_l=\partial_l\mathcal A.
\end{gathered}
\tag{11}
$$

The operator bound on $Db$ follows by differentiating $b=-\mathcal A E/2$; the two differentiated terms are bounded by $3\|\mathcal A\||\xi|$ and $\|\mathcal A\||\xi|$.
The remaining identities are the color contraction $\sum_{a,b}f_{abc}f_{abd}=2N\delta_{cd}$ and the fixed nine-dimensional gamma contractions. In particular, on the balanced support,

$$
\begin{gathered}
\|L\|_{\rm op}\le C\|\mathcal A\|^2\le C\sqrt h,
\qquad \|L\|_{\rm HS}\le4\|\mathcal A\|\sqrt N\,x\le C,\\
|\operatorname{div}L|\le CN,
\qquad
\|\partial L\|_{\rm F}^2
\le576N^2x^2+288\|\mathcal A\|^2Nd\le CN^2.
\end{gathered}
\tag{12}
$$

Equations (10) and (12), applied to the actual compact observation, yield
$\|T_Lw\|\le Ch^{1/4}$ because $hN\le C\sqrt h$ and $\|h\nabla w\|\le C$.
The Clifford commutator in (4) is exactly

$$
-\frac1{\sqrt h}\sum_j[V,P_j]F_j
=2i\sqrt h\,s^2 g\,T_Lu
=O_{L^2}(h^{1/4}).
\tag{13}
$$

Here $\sqrt h\,s^2=\sqrt d/N\le1$.
Replacing $gT_Lu$ by $T_Lw$ costs
$h\,c(L\nabla g)u=O(h/s)$, using the operator norm in (12). This is smaller than the displayed error. Combining (8) and (13) proves the complete actual source cancellation

$$
\boxed{\|C_\alpha^*\mathbf F\|\le Ch^{1/4}.}
\tag{14}
$$

## Potential derivative source

The other source term satisfies the stronger bound

$$
\|J_\alpha^*\mathbf b\|\le C\sqrt h.
\tag{15}
$$

Here is a Clifford argument retaining the whole potential derivative. Put $\Gamma_j=\mathcal J(\mathcal A_j)$,
$v_j=(\partial_jb)e_\alpha$ and
$T=\sum_jc(v_j)\Gamma_j$.
By (11), $T^*-T=-16iNR_\alpha$, so
$T_3=T-8iNR_\alpha$ is a pure Hermitian Clifford element of degree three.
For a one-particle orthonormal basis $(e_p)_p$, its Clifford gradient is

$$
\begin{aligned}
\Gamma_p^{(3)}:=\{T_3,c(e_p)\}
={}&2\sum_j\langle v_j,e_p\rangle\Gamma_j
-i\sum_jc(v_j)c(\mathcal A_je_p)\\
&-16iN\langle E(y)e_\alpha,e_p\rangle I.
\end{aligned}
\tag{16}
$$

The first row has norm at most $C\|\mathcal A\|\sqrt{Nd}$ by the full derivative-column bound $\|(\Gamma_j)_j\|_{\rm col}\le C\sqrt{Nd}$.
The middle row factors into the Clifford row $(c(v_j))_j$, of norm $4\sqrt N x$, and a rectangular Lie–Clifford matrix. Each of its $9\times16$ color blocks has norm at most $\sqrt{38N}$ by the one-adjoint-copy Casimir estimate used in the preceding physical transfer. The rectangular matrix therefore has norm at most $12\sqrt{38N}$.
The final scalar row has norm $16Nx$.
All $\Gamma_p^{(3)}$ are Hermitian, so their row and column norms agree. The pure-degree-three CAR identity gives

$$
\sum_p\left(\frac{\Gamma_p^{(3)}}2\right)^2
=T_3^2+2\tau(T_3^2)I,
\qquad
\|T\|\le C\bigl(\|\mathcal A\|\sqrt{Nd}+Nx\bigr)\le CN,
\tag{17}
$$

where $\tau$ is the normalized Clifford trace. The positive scalar term in (17) can be dropped for the operator-norm bound.
Consequently

$$
\sum_jP_j\partial_jV
=2s\delta T+2s\,c(Db(\nabla U)e_\alpha)
=O_{L^2\to L^2}(1),
\tag{18}
$$

since $s\delta=1/N$, $s\|Db\|_{\rm op}\le C$ and $|\nabla U|\le C$.
Its contribution to $J_\alpha^*\mathbf b$ is $O(\sqrt h)$.
The remaining original spectral term is bounded by
$C\|g h\nabla Lu\|/h\le C\varepsilon/h\le Ch^{2/3}$.
This proves (15) without replacing the source by an entrywise bound.

## Whole physical localization

It is essential to improve the cutoff error at the same time. Choose an outer observation $\zeta=1$ near $\operatorname{supp}g$ and define
$H_\alpha^{\rm out}=J_\alpha^*(\zeta h\nabla u)$.
Then $H_\alpha=gH_\alpha^{\rm out}$.
The outer source equation has the form (4); after multiplication by $g$, its outer cutoff error vanishes because the supports of the cutoff derivatives are disjoint. Its remaining $L^2$ source is $O(h^{1/4})$ by (14)–(15).

Use any one physical charge $S_\beta$, for which $\mathsf A=S_\beta^2$ on the compact core and in the common native form. With $M_g=[S_\beta,g]$, one has

$$
[\mathsf A,g]H_\alpha^{\rm out}
=S_\beta M_gH_\alpha^{\rm out}
+M_gS_\beta H_\alpha^{\rm out},
\qquad
\|M_g\|\le Ch^{1/4}.
\tag{19}
$$

The first term in (19) has native form-dual norm at most $Ch^{3/4}$, using $\|H_\alpha^{\rm out}\|\le C\sqrt h$.
The second is an $L^2$ vector of norm at most $Ch^{1/2}$, using the already established outer form bound $q_{\mathsf A}[H_\alpha^{\rm out}]\le C\sqrt h$.
The expression $S_\beta$ acting on an $L^2$ vector in the first term denotes its bounded action into the form dual; no new charge operator domain is imposed.
Thus the improved actual physical source is

$$
\boxed{
\mathsf A H_\alpha=\beta_\alpha+\epsilon_\alpha,
\qquad
\|\beta_\alpha\|\le Ch^{1/4},
\qquad
\|\epsilon_\alpha\|_{\mathcal H_{\mathsf A}'}\le Ch^{3/4}.
}
\tag{20}
$$

Pair with $H_\alpha$, whose norm is $O(\sqrt h)$, and absorb the dual term. The result and its immediate spectral consequence are

$$
\boxed{
q_{\mathsf A}[H_\alpha]\le Ch^{3/4},
\qquad
q_{\mathsf A}[r_\alpha]\le Ch^{-1/4},
\qquad
\|\mathbf1_{(R,\infty)}(\mathsf A)r_\alpha\|^2
\le\frac C{\sqrt h R^2}+\frac{C\sqrt h}{R},\quad R\ge1.
}
\tag{21}
$$

The last estimate follows from the nonnegative-operator source lemma applied to (20), then division by $h$. This is a physical source estimate throughout. The covariant form was used to justify the original transfer, not to interchange two spectral calculi.

## Force at the lower scale

For the force term, apply (10) with
$L_j=E(\operatorname{Hess}U\,e_j)e_\alpha$.
Its coefficient bounds on the balanced support are

$$
\|L\|_{\rm op}\le C,
\quad\|L\|_{\rm HS}\le C\sqrt d,
\quad\operatorname{div}L=32d E(y)e_\alpha,
\quad\|\partial L\|_{\rm F}=\|D^3U\|_{\rm F}\le Cd.
\tag{22}
$$

The first two bounds were established in the preceding transfer. For the last one, every color block of $D^3U$ is a fixed finite linear combination of
$s^2\sum_e f_{abe}(\operatorname{ad}_{y_\ell})_{ec}$ and permutations of its indices. The squared Frobenius norm of such a color block is
$2Ns^4\|\operatorname{ad}_{y_\ell}\|_{\rm HS}^2
=4s^4N^2\|y_\ell\|^2$.
There are only fixed combinations of the nine spatial labels, giving $\|D^3U\|_{\rm F}\le Cs^2Nx=Cdx$.

For a compact physical input $\psi$, (10) and (22) give
$\|T_L\psi\|^2\le C\|h\nabla\psi\|^2
+Ch^{-1/2}\|\psi\|\|h\nabla\psi\|$.
In particular $\|T_Lw\|\le Ch^{-1/4}$.
The exact physical commutator is

$$
[\mathsf A,W_\alpha]
=-2T_L-32R_\alpha
-2is\,c(\mathcal A E(\nabla U)e_\alpha),
\qquad
\|[\mathsf A,W_\alpha]w\|\le Ch^{-1/4}.
\tag{23}
$$

The square $W_\alpha^2=|\nabla U|^2I$ remains a bounded scalar form multiplier with bounded first derivative. Pairing (23) with $W_\alpha w$ and using the scalar form product identity therefore yields

$$
\boxed{
q_{\mathsf A}[W_\alpha\psi]
\le Cq_{\mathsf A}[\psi]+Ch^{-1/4}\|\psi\|^2,
\qquad q_{\mathsf A}[W_\alpha w]\le Ch^{-1/4}.
}
\tag{24}
$$

For the first inequality, write $n=\|\psi\|$, $E=q_{\mathsf A}[\psi]$ and use $\|h\nabla\psi\|\le C(n+\sqrt h\sqrt E)$ in (10). The commutator contribution to the form pairing is bounded by $C h^{-1/4}n^2+C\sqrt h\,n\sqrt E+C n^{3/2}E^{1/4}$; Young's inequality gives (24). The identity can first be applied on the compact smooth core and then passed to the actual observation through the local kinetic and form estimates above. The proof does not require second derivatives of $g$.

## Complete scaled source

Put $\mathsf B_h=h^{1/4}\mathsf A$ and define the promised actual form vector by

$$
k_\alpha^0=-r_\alpha-iW_\alpha w+iaR_\alpha w,
\qquad
k_\alpha-k_\alpha^0=-h\sum_jP_j(\partial_jg)u.
\tag{25}
$$

Equations (21), (24), the accepted form bound for $aR_\alpha w$ and the cutoff estimate in (4) prove (1). The stronger norm tail in (2) follows from a common scaled source for all three terms in (25).

Write $\mathcal H_{\mathsf B_h}$ for the form norm of $\mathsf B_h$. For a form-dual vector one has

$$
\|f\|_{\mathcal H_{\mathsf B_h}'}
\le h^{-1/8}\|f\|_{\mathcal H_{\mathsf A}'},
\qquad
\|\mathsf B_h w\|_{\mathcal H_{\mathsf B_h}'}\le Ch^{3/8}.
\tag{26}
$$

The first inequality is spectral. The second uses the original actual estimate
$\|\mathsf Aw\|_{\mathcal H_{\mathsf A}'}\le Ch^{1/4}$ and multiplication by $h^{1/4}$.
Equation (24) makes a localized $W_\alpha$ uniformly bounded on $\mathcal H_{\mathsf B_h}$ and its dual. Therefore
$\mathsf B_h(W_\alpha w)=W_\alpha\mathsf B_h w+[\mathsf B_h,W_\alpha]w$
is a bounded $L^2$ source plus an $O_{\mathcal H_{\mathsf B_h}'}(h^{3/8})$ error, by (23) and (26).

For $r_\alpha$, multiply (20) by $h^{-1/4}$ and use (26). Its $L^2$ source is bounded, and its scaled form-dual error is again $O(h^{3/8})$.
For the remaining term, the accepted actual position source is
$\mathsf A(R_\alpha w)=6iP_\alpha w+O_{\mathcal H_{\mathsf A}'}(h^{1/4})$.
The scalar form commutator $[\mathsf A,a]$ has norm $O(h^{1/4})$ from $\mathcal H_{\mathsf A}$ to its dual. Thus
$\mathsf B_h(aR_\alpha w)$ has an $O(h^{1/4})$ $L^2$ source and an $O_{\mathcal H_{\mathsf B_h}'}(h^{3/8})$ error. Each scalar or Clifford multiplier is extended with a buffer equal to one near the actual source; its extension contributes no derivative on that source.
Combining these three actual equations gives

$$
\boxed{
\mathsf B_h k_\alpha^0=b_{h,\alpha}+e_{h,\alpha},
\qquad
\|b_{h,\alpha}\|\le C,
\qquad
\|e_{h,\alpha}\|_{\mathcal H_{\mathsf B_h}'}\le Ch^{3/8}.
}
\tag{27}
$$

The nonnegative-operator source estimate now proves

$$
\begin{aligned}
\|\mathsf B_h^{1/2}\mathbf1_{(T,\infty)}(\mathsf B_h)k_\alpha^0\|^2
&\le C/T+Ch^{3/4},\\
\|\mathbf1_{(T,\infty)}(\mathsf B_h)k_\alpha^0\|^2
&\le C/T^2+Ch^{3/4}/T,\qquad T\ge1.
\end{aligned}
\tag{28}
$$

Adding the $O(h^{3/4})$ norm difference in (25) proves (2). That difference is used only in norm; no native form or operator domain for the original $k_\alpha$ is asserted.

## Scaled physical measure

The new scaled finite measure is

$$
\tau_{h,\alpha}(E)
=\left\|\mathbf1_E(h^{1/4}\mathsf A)k_\alpha\right\|^2.
\qquad
\lim_{T\to\infty}\limsup_{h\to0}\tau_{h,\alpha}((T,\infty))=0.
\tag{29}
$$

Any subsequential weak limit has a bounded second moment. For a fixed finite $T$, (27) implies

$$
\|\mathsf B_h\mathbf1_{[0,T]}(\mathsf B_h)k_\alpha^0\|
\le C+C\sqrt{1+T}\,h^{3/8}.
\tag{30}
$$

One may equivalently test (27) against a continuous bounded spectral truncation of $t^2$. At fixed truncation the difference between $k_\alpha$ and $k_\alpha^0$ vanishes in norm, so its bounded quadratic pairing vanishes as well. Pass to the weak limit first and then increase the truncation. This proves the second-moment bound without asserting an operator or form domain for $k_\alpha$.

The old scale now has an actual concentration conclusion. For each fixed $\delta>0$,

$$
\left\|\mathbf1_{(\delta,\infty)}(\sqrt h\,\mathsf A)k_\alpha\right\|^2
\le C\delta^{-2}h^{1/2}+C\delta^{-1}h+Ch^{3/2}\longrightarrow0.
\tag{31}
$$

Thus every bounded continuous spectral test $f$ obeys
$\langle k_\alpha,f(\sqrt h\,\mathsf A)k_\alpha\rangle
=f(0)\|k_\alpha\|^2+o(1)$.
This concentration does not imply that the total raw mass vanishes.

On the conditional branch $\ell\to0$, the accepted [raw-energy theorem](core-diffuse-raw-energy-defect.md) gives escape from each fixed finite $\mathsf A$ band and a common real-polarization mass $\mu_h(1)$.
If that mass tends to $m$, the limits in (29) have mass $m$ and bounded second moment; they can still have an atom at zero, corresponding to physical energies that diverge more slowly than $h^{-1/4}$.
The common-observation identity from the preceding transfer,
$\mathcal E_h=\widehat\mu_h(\nu^{-2})+o(1)$ on a fixed positive-potential patch, is unchanged.
Uniformly bounded physical form multipliers transfer the new scale to its actual scalar and $135$ quadratic responses by the same elementary spectral split used there.

## Remaining boundary

The actual second-derivative structure removes one further power of the dimension from the source estimate. The complete physical raw mass is now confined, in the asymptotic norm-tail sense, below $\mathsf A$ of order $h^{-1/4}$ rather than $h^{-1/2}$. The old scaled distribution is determined by (31).

The two leading mechanisms remaining in (8) and (10) are the momentum-space quadratic potential and the differentiated Clifford coefficient. Their present estimates are $O(h^{1/4})$ and need not be smaller. No argument here cancels them on the actual mass packet or places the remaining raw response in a fixed physical energy band. The finite-mass point-spectrum question and the original observation lower bound remain open; neither a nonzero actual defect nor its impossibility has been established.

## Provenance

The new derivation is the actual commuting-Hessian estimate (5)–(8), the variable-Clifford identity and complete source gain (9)–(18), the whole physical localization (19)–(21), the matching force gain (22)–(24), and the complete scaled source and lower measure (25)–(31). One existing helper derived the coefficient contractions, the cubic source estimate and the stronger scaled-source consequence while the physical localization and lower-scale argument were developed in parallel, then read this new note once for necessary gaps. Coordination with the negative branch used messages about the evolving physical spectral scale; no partner local or linked derivation was read. No external source, numerical research calculation, additional helper, other research unit or excluded batch material was used. Earlier accepted proofs were not re-audited.

## Sixty-fifth-batch continuation

The sixty-fifth-batch continuation proves one further physical source derivative, reaching the actual $h^{1/6}\mathsf A$ scale and a limiting third-moment bound. It does not supply arbitrary-order iteration or fixed-energy tightness. See the [new derivation](core-diffuse-source-bootstrap.md).
