# Vanishing BFSS second response and quadratic normal phase

## Result

The second response in the [constraint-return theorem](core-diffuse-constraint-return.md) vanishes on every fixed balanced compact physical form region. With
$\mathsf A=L/h$, $S_\alpha=Q_\alpha/\sqrt h$ and $Y=(\Phi+2U)/\sqrt h$, put
$\mathcal C_\alpha=[Y,[S_\alpha,Y]]$.
Then

$$
\boxed{
\|\mathcal C_\alpha f\|
\le C_{\rho,M}h^{1/4}
\bigl(\|f\|+\sqrt{q_L[f]}\bigr)
\le C_{\rho,M}h^{1/4}\|f\|_{\mathcal H_{\mathsf A}}.
}
\tag{1}
$$

The proof uses two BFSS coefficient improvements. CAR integration controls the curvature of the variable differential frame, and the complete Clifford gradient controls the remaining cubic multiplier through an adjoint-color Dirac matrix. Neither term is discarded on the basis of its principal symbol.

For the original actual packet $w=gu$, let $z=Yw$ and $r_\alpha=S_\alpha z$. Uniformly for bounded $t$,

$$
\boxed{
e^{-itY}S_\alpha e^{itY}w
=it\,r_\alpha+O_{L^2,T}(h^{1/4}),
\qquad
q_{\mathsf A}[e^{itY}w]
=t^2q_{\mathsf A}[z]+O_T(h^{1/4}).
}
\tag{2}
$$

Thus the quartic coefficient previously retained in the actual phase energy is $O(h^{1/2})$. The normal phase has a quadratic limiting energy response. The first two strong constraint images also satisfy a sharper actual charge relation recorded below.

These fifty-eighth-batch direct derivations are pending independent review. The conclusion does not give a form bound for the raw $r_\alpha$, identify a Gaussian constraint law, establish energy tightness of the phase family, or prove nonvanishing of the original observation.

## Convention and actual input

Keep the original global or full native Dirichlet realization and its original balanced observation:

$$
\begin{gathered}
d=N^2-1,\qquad h=d^{-1},\qquad s=\sqrt{d/N},\qquad \delta=hs,\\
L=-h^2\Delta+2\Phi+2U,\qquad B=\Phi+2U,\qquad
\mathsf A=L/h,\quad S_\alpha=Q_\alpha/\sqrt h,\quad Y=B/\sqrt h,\\
u\in\operatorname{Ran}\mathbf1_{[0,\varepsilon]}(L),\quad
\|u\|=1,\quad \varepsilon\le C_0h^{5/3},\qquad
w=gu,\quad g=G\chi,\quad z=Yw,\quad b_2=Y^2w.
\end{gathered}
\tag{3}
$$

All support regions lie in a fixed interior annulus, $x=|y|\le\rho$, with $s\mu(y)\le M$. The real scalar cutoffs have first weak derivatives bounded by $Cs$ and have fixed separated balanced buffers. The physical form norm is
$\|f\|_{\mathcal H_{\mathsf A}}^2=\|f\|^2+q_L[f]/h$.
All spin types and both fermion parities remain.

The [position-energy theorem](core-diffuse-position-energy.md) and the constraint-return theorem provide

$$
\begin{gathered}
\|S_\alpha w\|+\|YS_\alpha w\|\le Ch^{1/4},\\
\|z\|_{\mathcal H_{\mathsf A}}+\|b_2\|_{\mathcal H_{\mathsf A}}
+\sum_\alpha\|r_\alpha\|\le C,
\qquad r_\alpha=S_\alpha z,\qquad
\|Br_\alpha\|\le C\sqrt h.
\end{gathered}
\tag{4}
$$

The norm and energy lower bounds for these actual images remain conditional on $\|w\|\ge b_0>0$. Equation (1), in contrast, is a local physical form estimate and does not require an original mass packet.

## Exact second response

Write $\mathcal A(y)$ for the one-particle skew matrix, to distinguish it from the Hamiltonian $\mathsf A$. Set

$$
\begin{gathered}
\Phi=\delta\mathcal J(\mathcal A),\qquad
\mathcal A_j=\partial_j\mathcal A,\qquad F_j=\mathcal J(\mathcal A_j),\\
P_\alpha=c(sb e_\alpha),\qquad R_\alpha=c(E(y)e_\alpha),\qquad
\mathcal K_\alpha^{(3)}=\sum_jc(E_je_\alpha)F_j,\\
\mathscr P_{\mathcal A^2,\alpha}
=h\sum_jc(\mathcal A^2E_je_\alpha)\partial_j,
\qquad
\mathcal T_{\mathcal A,\alpha}
=\sum_jc(\mathcal A E_je_\alpha)F_j,\\
\kappa_N=\frac{\delta^2}{h^{3/2}}=\frac{\sqrt d}{N}.
\end{gathered}
\tag{5}
$$

The notation $\mathcal T_{\mathcal A,\alpha}$ denotes the differentiated-coefficient cubic before taking its Hermitian part. The complete second commutator from the [balanced kinetic calculation](core-balanced-kinetic.md#frequency-dependent-double-commutator), with the scalar part of $B$ retained, gives

$$
\boxed{
\mathcal C_\alpha
=\kappa_N\left[
-i\mathscr P_{\mathcal A^2,\alpha}
-h\mathcal T_{\mathcal A,\alpha}
-ih[\mathcal J(\mathcal A),\mathcal K_\alpha^{(3)}]
-3c(\mathcal A^2sb e_\alpha)
\right].
}
\tag{6}
$$

To check the force coefficient, use
$[B,[Q_\alpha,B]]=[\Phi,[Q_\alpha,\Phi]]+4[\Phi,[Q_\alpha,U]]$
and the exact identity
$\mathcal A E(\nabla U)=s^2\mathcal A^2b$.
The original potential term has coefficient $+1$, and the scalar cross term has coefficient $-4$, giving $-3$ in (6).

Let $a=\|\mathcal A(y)\|\le M/s$. The accepted cubic frequency estimate and bounded potential give

$$
h\|[\mathcal J(\mathcal A),\mathcal K_\alpha^{(3)}]\|
\le Cha\sqrt{Nd}\le C\sqrt h,
\qquad
\|c(\mathcal A^2sb e_\alpha)\|\le Ca^2\sqrt{2U}\le C\sqrt h.
\tag{7}
$$

The two other terms in (6) require the improvements proved next.

## Differential frame with curvature

Fix $\alpha$ and put $V_j=\mathcal A^2E_je_\alpha$. The vectors $\gamma_i e_\alpha$ are real and orthonormal, so the map with columns $E_je_\alpha$ is an isometry into the full one-particle space. The BFSS coefficients obey

$$
\begin{gathered}
\sum_j\mathcal A_jE_je_\alpha=0,\qquad
\sum_j\mathcal A_j^t\mathcal A_j
=\sum_j\mathcal A_j\mathcal A_j^t=18NI,\\
\|\mathcal A\|_{\rm HS}^2=32Nx^2,
\qquad
\boxed{\ \sum_j\partial_jV_j=-14N E(y)e_\alpha.\ }
\end{gathered}
\tag{8}
$$

For the last identity, the term $\mathcal A\sum_j\mathcal A_jE_je_\alpha$ vanishes. The other term uses
$\sum_a\operatorname{ad}_{T_a}\operatorname{ad}_{y_k}T_a=2Ny_k$
and $\sum_{i=1}^9\gamma_i\gamma_k\gamma_i=-7\gamma_k$.
Both color normalization and the nine spatial directions are retained.

The Casimir identities in (8), applied to the two terms in
$\partial_jV_k=(\mathcal A_j\mathcal A+\mathcal A\mathcal A_j)E_ke_\alpha$,
imply

$$
\left(\sum_{j,k}|\partial_jV_k|^2\right)^{1/2}\le CNx,
\qquad
\|(c(V_j))_j\|_{\rm row}
\le\|\mathcal A^2\|_{\rm HS}
\le a\sqrt{32N}\,x\le C_{\rho,M}.
\tag{9}
$$

Define the curvature row

$$
D_k=\sum_j\partial_j\frac{[c(V_j),c(V_k)]}{2}.
\tag{10}
$$

The part in which the derivative falls on $V_j$ uses the full divergence in (8). The other part factors through the row $(c(V_j))_j$ and the matrix $(c(\partial_jV_k))_{j,k}$, whose norm is bounded by the first quantity in (9). The scalar contractions in the commutators have the same bound. Therefore

$$
\|(D_k)_k\|_{\rm row}\le C_{\rho,M}N.
\tag{11}
$$

For a compact smooth physical vector $f$, CAR splits
$c(V_j)c(V_k)$ into its scalar metric and the antisymmetric commutator. One integration by parts removes the second derivative from the latter. Writing $K_f=\|h\nabla f\|$, this gives

$$
\begin{aligned}
\|\mathscr P_{\mathcal A^2,\alpha}f\|^2
&\le a^4K_f^2+h\|f\|\|(D_k)_k\|_{\rm row}K_f\\
&\le C_{\rho,M}\left(hK_f^2+\sqrt h\,\|f\|K_f\right).
\end{aligned}
\tag{12}
$$

The scalar metric has norm at most $a^4$. The antisymmetric second derivative cancels exactly; (11) pays for the derivative of its coefficient. Since physical positivity and bounded $\Phi$ imply
$K_f\le C(\|f\|+\sqrt{q_L[f]})$,

$$
\boxed{
\|\mathscr P_{\mathcal A^2,\alpha}f\|
\le Ch^{1/4}\bigl(\|f\|+\sqrt{q_L[f]}\bigr).
}
\tag{13}
$$

This is a variable-coefficient operator bound. It does not infer a row estimate from the principal symbol.

## Complete cubic Clifford gradient

The differentiated-coefficient term also improves by a full power of its color multiplicity. Put

$$
T_\alpha=\frac{\mathcal T_{\mathcal A,\alpha}
+\mathcal T_{\mathcal A,\alpha}^*}{2}
=\mathcal T_{\mathcal A,\alpha}+7iNR_\alpha.
\tag{14}
$$

Indeed $[F_j,c(\mathcal A E_je_\alpha)]=-ic(\mathcal A_j\mathcal A E_je_\alpha)$, and (8) gives
$\mathcal T_{\mathcal A,\alpha}^*-
\mathcal T_{\mathcal A,\alpha}=14iNR_\alpha$.
Taking the Hermitian part removes its linear Clifford component. Thus $T_\alpha$ is Hermitian and has pure Clifford grade three.

Let $e_p$, $1\le p\le16d$, be the complete real one-particle basis, and set $u_k=\mathcal A E_ke_\alpha$. Direct CAR gives its complete Clifford gradient:

$$
\begin{aligned}
\Gamma_p:=\{T_\alpha,c(e_p)\}
={}&2\sum_k\langle u_k,e_p\rangle F_k\\
&-i\sum_kc(u_k)c(\mathcal A_ke_p)
+i\sum_k\langle u_k,\mathcal A_ke_p\rangle I.
\end{aligned}
\tag{15}
$$

Every $\Gamma_p$ is Hermitian, so its full row and column norms agree. The first term has column norm at most
$2a\|(F_k)_k\|_{\rm col}\le Ca\sqrt{Nd}$.
For the other terms, keep the rectangular operator matrix

$$
\mathbb K_{k,p}=c(\mathcal A_ke_p).
\tag{16}
$$

Its $9\times16$ spin blocks have color entries, up to an irrelevant common sign,

$$
\mathbb K^{i\beta}_{ab}
=\sum_cf_{abc}\,c(e_c\otimes\gamma_i e_\beta).
\tag{17}
$$

For fixed $i,\beta$, these Clifford generators form one real adjoint copy. The square of this color Dirac matrix is $2NI$ plus or minus twice the adjoint–fermion Casimir coupling. The [accepted coupling bound](core-diffuse-equality.md#quantitative-gauss-obstruction) applies also to this one-copy spin representation: its highest weights satisfy the same upper bound used there. Hence

$$
\|\mathbb K^{i\beta}\|\le\sqrt{38N},
\qquad
\boxed{\ \|\mathbb K\|\le12\sqrt{38N}.\ }
\tag{18}
$$

This is the full rectangular operator norm, including all $16d$ Clifford-gradient directions. It is not a bound for one selected covector.

The second term of (15), viewed as a row over $p$, is the product of $(c(u_k))_k$ with $\mathbb K$. Its norm is at most $CNx$, because
$\|(c(u_k))_k\|_{\rm row}\le\sqrt{32N}\,x$.
The scalar row has norm

$$
\left|\sum_k\mathcal A_k^tu_k\right|=14Nx.
\tag{19}
$$

Together with the first term, and using Hermiticity to pass between row and column, this proves

$$
\| (\Gamma_p)_p\|_{\rm col}
\le C\left(a\sqrt{Nd}+Nx\right).
\tag{20}
$$

For a Hermitian pure cubic Clifford polynomial $T$, there is an exact CAR identity

$$
\boxed{
\sum_p\left(\frac{\{T,c(e_p)\}}2\right)^2
=T^2+2\tau(T^2)I,
}
\tag{21}
$$

where $\tau$ is normalized trace on the full fermion module. To verify it, expand in distinct Clifford triples. The square $T^2$ has only grades zero and four. The contraction sum on the left has the same grade-four part, while its scalar part is $3\tau(T^2)$. This gives (21), including its positive scalar correction.

Consequently $\|T\|\le\frac12\| (\{T,c(e_p)\})_p\|_{\rm col}$. Applying (20), using $a\le M/s$ and the exact identity $\kappa_NhN=\sqrt h$, yields

$$
\boxed{
\|\kappa_NhT_\alpha\|
\le C\kappa_Nh\left(a\sqrt{Nd}+Nx\right)
\le C\sqrt h\,(M+x),
\qquad
\|\kappa_Nh\mathcal T_{\mathcal A,\alpha}\|
\le C_{\rho,M}\sqrt h.
}
\tag{22}
$$

The last estimate also uses the linear correction in (14). Thus the surviving cubic in the previous coarse estimate is itself small as a full fermion multiplier.

Combining (6), (7), (13) and (22) proves (1). The only use of a physical state in the coefficient argument is the ordinary kinetic bound in (12)–(13). The cubic estimate is a pointwise full-fiber bound, before any spin compression.

## Affine charge conjugation

Put $K_\alpha=[S_\alpha,Y]$ and $V_t=e^{itY}$. The preceding theorem gives the local form bound
$\|V_tf\|_{\mathcal H_{\mathsf A}}\le e^{C|t|}\|f\|_{\mathcal H_{\mathsf A}}$.
One Duhamel remainder, now using (1), gives

$$
\begin{gathered}
V_t^*S_\alpha V_tf=S_\alpha f+itK_\alpha f+E_{\alpha,t}f,\\
E_{\alpha,t}f
=\int_0^t(t-s)V_s^*\mathcal C_\alpha V_sf\,ds,
\qquad
\|E_{\alpha,t}f\|
\le C_Tt^2h^{1/4}\|f\|_{\mathcal H_{\mathsf A}},\quad |t|\le T.
\end{gathered}
\tag{23}
$$

In particular, for arbitrary bounded physical $h$-form vectors on this support,

$$
q_{\mathsf A}[V_tf]
=\|S_\alpha f+itK_\alpha f\|^2
+O_T\left(h^{1/4}\|f\|_{\mathcal H_{\mathsf A}}^2\right).
\tag{24}
$$

For the actual packet, (4) says $K_\alpha w=r_\alpha-YS_\alpha w=r_\alpha+O(h^{1/4})$. This proves (2). If $c_\alpha=\mathcal C_\alpha w$, the old cubic and quartic energy coefficients satisfy

$$
\left|\operatorname{Re}\langle ir_\alpha,c_\alpha\rangle\right|
\le Ch^{1/4},
\qquad
\frac14\|c_\alpha\|^2\le Ch^{1/2}.
\tag{25}
$$

No form-smallness of $c_\alpha$ is inferred from its norm-smallness. The estimates concern the actual phase vectors and the native physical form throughout.

## Actual second-image charge

There is one useful improvement of the original charge bootstrap. Let $\zeta_\alpha=gQ_\alpha u$. The [transverse-control calculation](core-diffuse-transverse-control.md#retained-constraint-on-the-descendant) supplies
$\|B^2\zeta_\alpha\|\le Ch^{19/12}$.
The position-energy theorem supplies $\|B^2\widetilde g u\|\le Ch$ on a fixed enclosing observation $\widetilde g=1$ near the support and derivative support of $g$.

Write $Q_\alpha w=\zeta_\alpha+[Q_\alpha,g]u$ and move $B^2$ through the last Clifford multiplier. Its principal term is now $O(hs\,h)=O(h^{7/4})$. The first and second coefficient commutators cost respectively $O(h^2s\sqrt h)$ and $O(h^3s)$. Therefore

$$
\boxed{
\|B^2Q_\alpha w\|\le Ch^{19/12},
\qquad
\|Y^2S_\alpha w\|\le Ch^{1/12}.
}
\tag{26}
$$

Only the original $Q_\alpha u$ localized inside the native interior is used; it is not assigned a Dirichlet spectral interval. No derivative of its norm-small remainder is taken.

The exact second-response identity on the actual packet is
$\mathcal C_\alpha w=2Yr_\alpha-Y^2S_\alpha w-S_\alpha b_2$.
Equations (1), (4) and (26) hence identify the next charge and its energy:

$$
\boxed{
S_\alpha b_2=2Yr_\alpha+O_{L^2}(h^{1/12}),
\qquad
q_{\mathsf A}[b_2]=4\|Yr_\alpha\|^2+O(h^{1/12}).
}
\tag{27}
$$

The earlier $\|Br_\alpha\|\le C\sqrt h$ bounds the displayed $Yr_\alpha$. Equation (27) identifies its coefficient rather than postulating a higher form norm for $r_\alpha$.

The second response is also small after one multiplication by the normalized constraint. The accepted third commutator gives
$\|[Y,\mathcal C_\alpha]f\|\le C\sqrt h\|f\|_{\mathcal H_{\mathsf A}}$.
Applying it to $w$, and (1) to $z$, yields

$$
\|c_\alpha\|+\|Yc_\alpha\|\le Ch^{1/4}.
\tag{28}
$$

This is an $L^2$ constraint statement for the second response, not a new form estimate for it.

## Normal mixed relation

The [mixed position algebra](core-diffuse-resolvent-constraint.md) gives further exact physical identities. Put
$J=-i\sqrt h(y\cdot\nabla+9d/2)$ and $W_\alpha=c(E(\nabla U)e_\alpha)$.
Then

$$
\begin{gathered}
[J,Y]=-i(B+6U),\qquad
[J,K_\alpha]=-3\sqrt h\,W_\alpha,\qquad
[Y,K_\alpha]=\mathcal C_\alpha,\\
\{K_\alpha,R_\alpha\}=2i(\Phi-4U),\qquad
\{\mathcal C_\alpha,R_\alpha\}=-2h\{S_\alpha,W_\alpha\}.
\end{gathered}
\tag{29}
$$

These identities act on physical forms; the Gauss cancellation in the potential-charge anticommutator is retained. For example, $\{S_\alpha,P_\alpha\}=2Y$, $[Y,R_\alpha]=2i\sqrt hP_\alpha$ and $[Y,P_\alpha]=-i\sqrt hW_\alpha$ give the second line by Jacobi. The first line uses $[J,S_\alpha]=i\sqrt hS_\alpha-3iP_\alpha$ and $[S_\alpha,U]=-i\sqrt hW_\alpha$.

The force contraction is explicit:

$$
\{Q_\alpha,W_\alpha\}
=-ih\left(2\nabla U\cdot\nabla+\Delta U\right),
\qquad \Delta U=16d x^2.
\tag{30}
$$

The Hessian contracts to its trace by CAR. The potential anticommutator vanishes because $E(\nabla U)=s^2\mathcal A b$ and $b^t\mathcal A b$ is skew. In particular (29) has the exact expectation consequence

$$
\operatorname{Re}\langle R_\alpha w,c_\alpha\rangle
=-2h\operatorname{Re}\langle S_\alpha w,W_\alpha w\rangle
=O(h^{5/4}).
\tag{31}
$$

Thus the second response is radially transverse even before using its full norm improvement.

Because $[Y,B+6U]=0$, the normal dilation transforms exactly:

$$
V_t^*JV_t=J+t(B+6U).
\tag{32}
$$

Write $j_w=\langle w,Jw\rangle$, $\beta=\langle w,Bw\rangle$, $\upsilon=\langle w,Uw\rangle$ and $R_2=\langle w,x^2w\rangle$. From $\{S_\alpha,R_\alpha\}=2J$ and $R_\alpha^2=x^2$,

$$
\boxed{
q_{\mathsf A}[V_tw]
\ge\frac{\bigl(j_w+t(\beta+6\upsilon)\bigr)^2}{R_2},
\qquad
j_w=O(h^{1/4}),\quad \beta=O(\sqrt h).
}
\tag{33}
$$

The quotient is only used when $w\ne0$. It supplies a radial floor for every fixed $t$, consistent with the coefficient in (2). Together, (1), (29) and (32) identify the controlled normal commutators of the actual retained module. They do not identify the remaining transverse part of $K_\alpha$ with a scalar.

## Provenance and limit

The new proof consists of the BFSS divergence and CAR curvature estimate (8)–(13), the complete cubic Clifford-gradient estimate (14)–(22), and their actual phase and second-image consequences. Its inputs are the internal charge convention, balanced coefficient bounds, adjoint–fermion coupling estimate and previously proved native form interfaces cited above. One existing helper supplied the explicit coefficient reduction and collaborated on the row and column factorization. No external source, numerical computation or additional helper was used.

All differential identities start on compact smooth physical vectors and extend through the established compact physical form approximation. The original Lipschitz observation requires only its first weak derivative. No charge is assumed to preserve a native Dirichlet operator domain or spectral band.

The quadratic phase response removes the previously uncontrolled quartic coefficient. It does not show that the normal law is Gaussian: the first response $K_\alpha$ can still contain an unidentified transverse operator. The raw $r_\alpha$ and the norm-small $c_\alpha$ have no proved higher form bound here, and the phase energy has no proved uniform spectral-tail estimate. The original observation lower bound, a full transverse coercivity estimate, an actual coupled band count and the finite-mass point-spectrum question remain open.

## Fifty-ninth batch continuation

The fifty-ninth batch resolves the [actual transverse first-response Gram](core-diffuse-first-response.md), including its radial completion, full mixed current, fixed-resolvent Gram and common regularized charge source. A nonzero mixed current forces a common positive order-$h$ band. That current may vanish, and full raw or phase-energy tightness remains open.
