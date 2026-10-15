# Physical transfer of the actual gradient response

## Result

The complete actual raw response has a uniform physical spectral scale. With $\mathsf A=L/h$ and $k_\alpha=K_\alpha^\perp w$, for every fixed spin label,

$$
\boxed{
\left\|\mathbf1_{(T/\sqrt h,\infty)}(\mathsf A)k_\alpha\right\|^2
\le C(T^{-1}+T^{-2})+C\sqrt h/T+Ch^{3/2},
\qquad T\ge1.
}
\tag{1}
$$

This is a physical norm-tail estimate for the full response, including the Gauss and force cancellations. It is unconditional with respect to the common transverse source $\ell$. The actual covariant gradient is transferred through a dimension-independent normalized Jacobian and an exact physical weak source equation. No identification of the physical and covariant spectral projections is made.

On the conditional branch $\ell\to0$, the same response escapes every fixed finite $\mathsf A$ band. Thus a surviving raw mass can lie between diverging physical energies and the scale $h^{-1/2}$. Estimate (1) does not imply tightness at a fixed physical energy scale and does not force that mass to vanish.

On a common observation with positive potential, the negative radial energy is a weighted mass of precisely this raw response. The scalar and $135$ quadratic components there therefore describe the same unresolved physical energy defect. This sixty-third-batch note proves the transfer and its exact scope without adding a constraint-moment argument.

The new mathematical derivations are pending independent review.

## Actual interface

Use the original global physical Hamiltonian or its native full Dirichlet realization, retaining every spin type and both fermion parities. Set

$$
\begin{gathered}
d=N^2-1,\quad h=d^{-1},\quad s=\sqrt{d/N},\quad \delta=hs,\\
L=-h^2\Delta+V,\quad V=2\Phi+2U,\quad
\Phi=\delta\mathcal J(\mathcal A(y)),\quad
\mathsf A=L/h,\quad S_\alpha=Q_\alpha/\sqrt h,\\
\Pi=\mathbf1_{[0,\varepsilon]}(L),\quad u\in\operatorname{Ran}\Pi,
\quad \|u\|=1,\quad \varepsilon\le C_0h^{5/3},\\
w=gu,\quad g=G\chi,\quad
P_\alpha=c(sb e_\alpha),\quad R_\alpha=c(E(y)e_\alpha),\\
B=\Phi+2U,\quad Y=B/\sqrt h,\quad
K_\alpha=[S_\alpha,Y],\quad
a=6U/x^2,\quad k_\alpha=(K_\alpha+iaR_\alpha)w.
\end{gathered}
\tag{2}
$$

The real scalar observations and their enclosing cutoffs are gauge invariant, compactly supported in fixed interior balanced annuli, and satisfy $0<x_-\le x\le\rho$, $s\|\mathcal A(y)\|\le M$ and $|\nabla g|\le Cs$. All constants may depend on these fixed observations and buffers. They are independent of rank. An enclosing cutoff is always chosen to equal one on a neighborhood of the support of the smaller observation.

Write $\mathcal H_{\mathsf A}$ for the physical native form space. Let $\mathsf A_{\rm cov}$ and $\mathcal H_{\rm cov}$ be the covariant tensor operator and form space from the [Hamiltonian-defect theorem](core-diffuse-hamiltonian-defect.md). They use the same differential expression componentwise, with positivity supplied by the full sixteen-charge trace. Put

$$
\mathbf F=(g h\partial_j u)_j.
\qquad
\|\mathbf F\|_{\mathcal H_{\rm cov}}\le C,
\qquad
\mathsf A_{\rm cov}\mathbf F=\mathbf b+\mathbf e,
\qquad
\|\mathbf b\|\le C,\quad
\|\mathbf e\|_{\mathcal H_{\rm cov}'}\le Ch^{1/4}.
\tag{3}
$$

These are accepted actual differentiated-packet estimates. Explicitly, with a buffered gradient $F_j^{\rm out}=\zeta h\partial_j u$,
$b_j=-g(\partial_jV)u+g\partial_jLu$ and
$e_j=[\mathsf A_{\rm cov},g]F_j^{\rm out}$.
The original physical estimates also give
$\|w\|_{\mathcal H_{\mathsf A}}+\|R_\alpha w\|_{\mathcal H_{\mathsf A}}+\|k_\alpha\|\le C$.
None of these statements makes an individual native Dirichlet charge preserve the original spectral interval.

## Physical cancellation before contraction

On the physical compact core, the exact anticommutator and square identities are
$\{S_\alpha,P_\alpha\}=2Y$ and $S_\alpha^2=\mathsf A$.
Consequently

$$
K_\alpha=\frac12[\mathsf A,P_\alpha]
=-\sum_j(\partial_jP_\alpha)h\partial_j-iW_\alpha,
\qquad
W_\alpha=c(E(\nabla U)e_\alpha).
\tag{4}
$$

For the second equality, $\Delta P_\alpha=0$ and
$[\Phi,P_\alpha]=-ihW_\alpha$.
Equation (4) is the physical version of the preceding theorem's full expression
$sH_\alpha-iW_\alpha$. In particular its derivative coefficient includes the cancellation between the original $\mathcal A E$ row and the cubic Clifford Gauss term. It is not obtained by dropping that cubic term.

Abbreviate $P_j=\partial_jP_\alpha$ and define the normalized column multiplier

$$
(J_\alpha\psi)_j=\sqrt h\,P_j\psi,
\qquad
J_\alpha^*J_\alpha
=h\sum_jP_j^2=16x^2I.
\tag{5}
$$

The Jacobian identity behind (5) is
$\sum_j|\partial_j(sb)e_\alpha|^2=16d x^2$.
Thus $J_\alpha$ is a bounded physical-to-covariant tensor map on the fixed support, with no factor $\sqrt d$.

The relation to the actual gradient is also explicit:

$$
\begin{aligned}
S_\alpha^{\rm cov}\mathbf F
&=-J_\alpha w+O_{L^2_{\rm cov}}(h^{1/4}),\\
H_\alpha:=J_\alpha^*\mathbf F
&=-\sqrt h\,(K_\alpha+iW_\alpha)w
-h^{3/2}\sum_jP_j(\partial_jg)u,
\qquad \|H_\alpha\|\le C\sqrt h.
\end{aligned}
\tag{6}
$$

For the first line, differentiate $Q_\alpha u$ and use
$[h\partial_j,S_\alpha]=\sqrt h P_j$.
The buffered actual estimate $\|\zeta Q_\alpha\Pi\|_{L^2\to\mathcal H_{\mathsf A}}\le Ch^{5/6}$ bounds
$g h\partial_j(S_\alpha u)$ collectively by $Ch^{1/3}$, while $[S_\alpha,g]\mathbf F^{\rm out}$ is $O(h^{1/4})$. The enclosing gradient in this last term is necessary because the exact cutoff commutator contains $h\partial_j u$, without an extra factor $g$.
Only the traced covariant form, rather than a physical square identity on individual gradient components, is used.
The last term in the second line is $O(h^{5/4})$ because $s\|Db\|\le C$ on the support and $|\nabla g|\le Cs$.

## Dimension-independent intertwiner

There is a uniform bound for the entire constant Hessian matrix of $P_\alpha$, acting on the coordinate tensor index and the spinor space:

$$
\|\operatorname{Hess}P_\alpha\|
\le8\sqrt{38}\,\sqrt d.
\tag{7}
$$

Here is a direct bound that avoids summing entrywise estimates. For a unit real spinor $\xi$, put $\eta_c=c(e_c\otimes\xi)$,
$\Gamma_a=(i/4)\sum_{bc}f_{abc}\eta_b\eta_c$ and
$\mathcal K_{ab}=\sum_cf_{abc}\eta_c$.
The Clifford relations and Jacobi identity give
$(i\mathcal K)^2=2NI-2\Omega$, where $\Omega_{ab}=if_{abc}\Gamma_c$.
The spin module of one adjoint Clifford copy has highest weights bounded by $\varrho$, so the adjoint-coupling estimate proved for all highest weights below $16\varrho$ in the [equality theorem](core-diffuse-equality.md) applies: $\|\Omega\|\le18N$.
Therefore $\|\mathcal K\|\le\sqrt{38N}$.
Each off-diagonal spatial block of the Hessian is
$-s f_{abc}c(e_c\otimes\gamma^{ik}e_\alpha)$; its spinor $\gamma^{ik}e_\alpha$ is unit. The diagonal spatial blocks vanish. The scalar nine-by-nine matrix with unit off-diagonal entries has norm eight, proving (7).

On compact physical inputs, the exact differential intertwiner is

$$
\begin{aligned}
C_\alpha&=\mathsf A_{\rm cov}J_\alpha-J_\alpha\mathsf A,\\
(C_\alpha\psi)_j
&=-2\sqrt h\sum_l(\partial_l\partial_jP_\alpha)h\partial_l\psi
+\frac1{\sqrt h}[V,P_j]\psi.
\end{aligned}
\tag{8}
$$

There is no Laplacian of $J_\alpha$, since $P_j$ is linear. For its zero-order column $Z_j=[V,P_j]/\sqrt h$, the Clifford commutator gives

$$
Z_j=-\frac{2i\delta}{\sqrt h}
c(\mathcal A\partial_j(sb)e_\alpha),
\qquad
\|Z\|_{\rm col}
\le\frac{2\delta}{\sqrt h}\|\mathcal A\|\,4\sqrt d\,x
\le8Mx.
\tag{9}
$$

Equations (7)–(9) and the local ordinary kinetic estimate imply

$$
\begin{aligned}
\|C_\alpha\psi\|
&\le C\bigl(\|\psi\|+\sqrt h\sqrt{q_{\mathsf A}[\psi]}\bigr),\\
\|C_\alpha^*\mathbf f\|
&\le C\bigl(\|\mathbf f\|+\sqrt h\sqrt{q_{\rm cov}[\mathbf f]}\bigr)
\end{aligned}
\tag{10}
$$

for compact physical and covariant form inputs. The second line does not follow from a termwise tensor-index sum. The constant-coefficient derivative part of $C_\alpha$ has Fourier symbol
$-2i\sqrt h(\operatorname{Hess}P_\alpha)(h\xi\otimes I)$, whose norm is at most $Ch|\xi|$ by (7). Its adjoint symbol has the same norm. Plancherel therefore gives a bound by $C\|h\nabla\mathbf f\|$, and the local covariant kinetic estimate finishes (10). The adjoint of the zero-order column is a bounded row by (9).

Both $J_\alpha:\mathcal H_{\mathsf A}\to\mathcal H_{\rm cov}$ and
$J_\alpha^*:\mathcal H_{\rm cov}\to\mathcal H_{\mathsf A}$ are uniformly bounded after insertion of an enclosing cutoff. To see the first bound on compact inputs, use

$$
q_{\rm cov}[J_\alpha\psi]
=\operatorname{Re}q_{\mathsf A}(\psi,16x^2\psi)
+\operatorname{Re}\langle J_\alpha\psi,C_\alpha\psi\rangle
\le C\|\psi\|_{\mathcal H_{\mathsf A}}^2.
\tag{11}
$$

The scalar $x^2$ is a uniform local form multiplier. For the adjoint, initially take a compact smooth tensor and use (8), duality and (11) to obtain
$q_{\mathsf A}[J_\alpha^*\mathbf f]\le C\|\mathbf f\|_{\mathcal H_{\rm cov}}\|J_\alpha^*\mathbf f\|_{\mathcal H_{\mathsf A}}$.
Together with (5), this bounds the full form norm. Closure proves the claim. Scalar enclosing cutoffs use the accepted first-derivative form commutator bound; their second derivatives are unnecessary.

## Actual physical source

Choose $\eta=1$ near the support of $g$ and use the globally bounded localized map $\widetilde J_\alpha=\eta J_\alpha$. All derivatives of $\eta$ vanish on the support of $\mathbf F$, $\mathbf b$ and $\mathbf e$. The adjoint of (8), applied to the actual equation (3), gives the exact physical form-dual source

$$
\boxed{
\mathsf A H_\alpha=\beta_\alpha+\epsilon_\alpha,
\quad
\beta_\alpha=\widetilde J_\alpha^*\mathbf b-C_\alpha^*\mathbf F,
\quad
\epsilon_\alpha=\widetilde J_\alpha^*\mathbf e,
\quad
\|\beta_\alpha\|\le C,\quad
\|\epsilon_\alpha\|_{\mathcal H_{\mathsf A}'}\le Ch^{1/4}.
}
\tag{12}
$$

Thus the change of sector is performed before the physical spectral projection, through an actual weak equation. The error estimate uses the form boundedness of $\widetilde J_\alpha$ established above. It is not an interchange of the covariant and physical functional calculi.

Pair (12) with $H_\alpha$, using $\|H_\alpha\|\le C\sqrt h$ from (6), and absorb the term $Ch^{1/4}\sqrt{q_{\mathsf A}[H_\alpha]}$. This proves

$$
q_{\mathsf A}[H_\alpha]\le C\sqrt h.
\tag{13}
$$

The nonnegative-operator source lemma from the Hamiltonian-defect theorem also yields

$$
\begin{aligned}
\|\mathsf A^{1/2}\mathbf1_{(R,\infty)}(\mathsf A)H_\alpha\|^2
&\le C/R+C\sqrt h,\\
\|\mathbf1_{(R,\infty)}(\mathsf A)H_\alpha\|^2
&\le C/R^2+C\sqrt h/R,
\qquad R\ge1.
\end{aligned}
\tag{14}
$$

At the unnormalized contraction scale $r_\alpha=H_\alpha/\sqrt h=\sum_jP_jF_j$, the second line becomes

$$
\|\mathbf1_{(R,\infty)}(\mathsf A)r_\alpha\|^2
\le \frac C{hR^2}+\frac C{\sqrt h R}.
\tag{15}
$$

The exact source that remains in (12) is a contraction of the actual second derivative, not of an arbitrary test tensor. In local notation $D_l=h\partial_l$ it is

$$
C_\alpha^*\mathbf F
=2\sqrt h\sum_{j,l}(\partial_l\partial_jP_\alpha)D_lF_j
-\frac1{\sqrt h}\sum_j[V,P_j]F_j.
\tag{16}
$$

Both terms are retained in (12). Dividing that equation by $\sqrt h$ leaves a potentially $O(h^{-1/2})$ $L^2$ source and an $O(h^{-1/4})$ form-dual error. The bounds proved here do not cancel these actual sources or make them uniform at the raw scale. This is the precise limitation of the physical transfer.

## Force multiplier at the same scale

The force correction in (4) also has a physical spectral estimate. On the fixed balanced support,

$$
\|\operatorname{Hess}U\|\le C,
\qquad
\|\operatorname{Hess}U\|_{\rm HS}\le C\sqrt d,
\qquad
\Delta W_\alpha=32dR_\alpha,
\qquad
\frac1h[V,W_\alpha]=-2is\,c(\mathcal A E(\nabla U)e_\alpha).
\tag{17}
$$

For the Hessian operator bound, every spatial block is a fixed combination of
$s^2\operatorname{ad}_{y_i}\operatorname{ad}_{y_j}$ and
$s^2\operatorname{ad}_{[y_i,y_j]}$.
The latter equals $s^2[\operatorname{ad}_{y_i},\operatorname{ad}_{y_j}]$.
All blocks are bounded by $C(s\|\mathcal A\|)^2$, and there are only nine spatial slots. The Hilbert–Schmidt bound follows by the coordinate dimension $9d$. The last two identities in (17) follow from $\Delta U=16dx^2$ and the quadratic Clifford commutator.

The derivative row of $W_\alpha$ has norm $\|\operatorname{Hess}U\|_{\rm HS}$. Consequently, on compact physical inputs,

$$
\|[\mathsf A,W_\alpha]\psi\|
\le C\bigl(h^{-1/2}\|\psi\|+\sqrt{q_{\mathsf A}[\psi]}\bigr).
\tag{18}
$$

The square $W_\alpha^2=|\nabla U|^2I$ is scalar, bounded, and has bounded first derivative because
$|\nabla|\nabla U|^2|\le2\|\operatorname{Hess}U\||\nabla U|\le C$.
Apply the scalar form product rule to $q_{\mathsf A}(\psi,W_\alpha^2\psi)$ and pair the commutator (18) with $W_\alpha\psi$. This gives

$$
\boxed{
q_{\mathsf A}[W_\alpha\psi]
\le Cq_{\mathsf A}[\psi]+Ch^{-1/2}\|\psi\|^2,
\qquad
q_{\mathsf A}[W_\alpha w]\le Ch^{-1/2}.
}
\tag{19}
$$

As before, localization uses scalar form multipliers and closure. This argument requires only first derivatives of the observation and makes no operator-domain claim for $k_\alpha$.

## Complete raw spectral capture

Solving (6) for the complete response gives

$$
k_\alpha=-r_\alpha-iW_\alpha w+iaR_\alpha w+\epsilon_{g,\alpha},
\qquad
\epsilon_{g,\alpha}=-h\sum_jP_j(\partial_jg)u,
\qquad
\|\epsilon_{g,\alpha}\|\le Ch^{3/4}.
\tag{20}
$$

The scalar $a$ is a uniform form multiplier, and $R_\alpha w$ has its accepted actual form bound. Apply the physical projection $\mathbf1_{(T/\sqrt h,\infty)}(\mathsf A)$ to the whole equality. Equation (15) bounds the first term by $C(T^{-2}+T^{-1})$ in squared norm; (19) bounds the force term by $C/T$; the position term contributes $C\sqrt h/T$; the final error contributes $Ch^{3/2}$. This proves (1). The final error is used only in $L^2$, so the proof does not assign it a native form bound or require second derivatives of $g$.

A useful actual measurable object is the finite positive measure

$$
\sigma_{h,\alpha}(E)
=\left\|\mathbf1_E(\sqrt h\,\mathsf A)k_\alpha\right\|^2,
\qquad E\subset[0,\infty)\text{ Borel}.
\tag{21}
$$

It is uniformly bounded and asymptotically tight as $h\to0$ by (1). Along $\ell\to0$, the [raw-energy theorem](core-diffuse-raw-energy-defect.md) gives
$\|\mathbf1_{[0,R]}(\mathsf A)k_\alpha\|\to0$ for every fixed finite $R$ and
$\|k_\alpha\|^2=\mu_h(1)+o(1)$.
If $\mu_h(1)\to m$, subsequential limits of (21) therefore have total mass $m$. They can still have an atom at zero: an energy sequence tending to infinity more slowly than $h^{-1/2}$ escapes every fixed $\mathsf A$ band while tending to zero in the variable $\sqrt h\mathsf A$. No actual packet realizing such a sequence is asserted.

## Coupling to the negative radial defect

This comparison uses the same actual $w=G\chi u$ and a fixed positive-potential observation, so that
$\nu=\sqrt{2U}/x\ge\nu_0>0$.
Set $\kappa=\nu^{-1}$, $z=Yw$ and
$v=xG\chi Du/\sqrt h$, where $D=h\partial_x$ in radial half-density coordinates. On the branch $\ell\to0$, the accepted actual relation is
$q=z+\nu v\to0$ in norm, with bounded native form norm and
$k_\alpha=S_\alpha q+o_{L^2}(1)$.

The weighted real-polarization argument extends beyond functions of the variance parameter. Define

$$
\widehat\mu_h(b)=\langle k_1,b(y)k_1\rangle.
\qquad
\operatorname{Re}\langle k_\alpha,b(y)k_\beta\rangle
=\delta_{\alpha\beta}\widehat\mu_h(b)+o(1)
\tag{22}
$$

for each fixed real bounded gauge-invariant scalar weight whose localized first derivatives are bounded by $Cs$. For a smooth positive weight bounded away from zero, apply the physical charge form to $\sqrt b\,q$ and use
$S_\alpha(\sqrt b\,q)=\sqrt b\,k_\alpha+o(1)$; adding a positive constant and subtracting extends the result to real weights. In particular $\kappa^2$ is allowed on the fixed positive patch. The earlier $\mu_h$ on functions of the variance is the pushforward of this spatially weighted functional; $\kappa^2$ need not be a function of that variance alone.

Let $\mathcal D=h(y\cdot\nabla+9d/2)=xD+h/2$ and let $F_{\rm rad}=B/\nu$. The actual normalized radial annihilation defect and its energy satisfy

$$
\begin{aligned}
\mathfrak a_{\rm rad}
&=\frac{(\mathcal D+F_{\rm rad})w}{\sqrt h}
=\kappa q+\sqrt h\left[x\partial_x(G\chi)+\frac{G\chi}{2}\right]u
=\kappa q+O_{\mathcal H_{\mathsf A}}(\sqrt h),\\
\mathcal E_h
&=h^{-2}q_L[(\mathcal D+F_{\rm rad})w]
=q_{\mathsf A}[\mathfrak a_{\rm rad}]
=\widehat\mu_h(\nu^{-2})+o(1).
\end{aligned}
\tag{23}
$$

The cutoff error in the first line is another admissible fixed observation of the original packet, since $G$ is homogeneous of degree zero. The second line uses
$S_\alpha(\kappa q)=\kappa k_\alpha+o(1)$.
Thus on this common positive patch $\mathcal E_h\to0$ if and only if $\mu_h(1)\to0$. This equivalence does not divide by $\nu$ at zero potential.

For completeness, the negative branch's actual quadratic response, as coordinated through its derivation, has the same vector content. With $e_\alpha=R_\alpha/x$ and its symmetric response $X_{\alpha\beta}$,

$$
X_{\alpha\beta}
=-\frac{i\kappa}{2}(e_\alpha k_\beta+e_\beta k_\alpha)+o_{L^2}(1).
\tag{24}
$$

Its trace and $135$ traceless components therefore carry the same raw defect described by (23). The accepted $R_\alpha$ form multiplier estimate and scalar localization make $e_\alpha$ and $\kappa$ uniformly bounded on both the physical form space and its dual. Hence their fixed finite physical bands vanish when those of the raw row vanish.

The spectral scale (21) also passes through these multipliers without commuting them with a spectral projection. If $M$ is bounded on both $L^2$ and $\mathcal H_{\mathsf A}$, split any input $f$ at $\Lambda/D$, with $\Lambda>0$ and $D\ge1$. The form bound gives

$$
\|\mathbf1_{(\Lambda,\infty)}(\mathsf A)Mf\|
\le C\sqrt{D^{-1}+\Lambda^{-1}}\,\|f\|
+C\|\mathbf1_{(\Lambda/D,\infty)}(\mathsf A)f\|.
\tag{25}
$$

Take $\Lambda=T/\sqrt h$, then $h\to0$, then $T\to\infty$, and finally $D\to\infty$. Equations (1), (24) and (25) give the same scaled norm tightness for the actual scalar and traceless responses. They still do not place positive mass in a fixed physical band.

## Remaining boundary

The normalized Jacobian removes the growing row norm and provides a rigorous comparison of the actual covariant and physical responses through (12). The full raw response has the physical scale (1), including its force and Gauss contributions. The source (16) remains at the critical normalization after division by $\sqrt h$.

The unresolved question is whether the norm-small actual annihilation defect can retain nonzero form energy inside the diverging interval allowed by (1). The new measure (21) records that possibility, and (23) identifies its weighted mass with the negative radial energy. Neither a positive actual defect nor its impossibility has been proved. The original finite-mass point-spectrum question and the required observation lower bound remain open.

## Provenance

The new derivation is the physical Jacobian cancellation (4)–(6), the dimension-independent intertwiner and actual source (7)–(16), the full raw scaled spectral capture (17)–(21), and the common-observation coupling (22)–(25). One existing helper derived the Hessian and adjoint-source bounds, checked the force estimate and read this new note for necessary gaps. Coordination with the negative branch used messages about the actual common observation and response identities; no partner local or linked derivation was read. No external source, numerical research calculation, additional helper, other research unit or excluded batch material was used. Accepted earlier proofs were not re-audited.

## Sixty-fourth-batch continuation

The sixty-fourth-batch continuation contracts the actual second source before estimation and improves the upper raw spectral scale to $h^{1/4}\mathsf A$, without fixed-energy tightness or defect vanishing. See the [new derivation](core-diffuse-second-source.md).
