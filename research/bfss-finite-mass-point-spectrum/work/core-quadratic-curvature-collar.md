# Curvature localization at canonical mass energy

The complete weighted-curvature estimate of the [corrected physical capture theorem](core-quadratic-vacuum-compatibility.md) can be transferred to a new canonical coefficient by paying for an explicit cutoff after spectral filtering. The result has both mass-order canonical form energy and shrinking weighted-curvature support. This does not assert that the preceding spectral filter preserves geometric support.

This is a fifty-eighth-batch direct derivation. The accepted [canonical coefficient theorem](core-quadratic-pair-metric.md) and corrected physical capture are used at their stated interfaces. The original observed norm remains an input; no spectral atom or global observation lower bound is obtained.

## Result

Fix the quadratic observation threshold and all its geometric buffers. Retain the parent parameters and the original mass scale

$$
h=(N^2-1)^{-1},\qquad s^2=(N^2-1)/N,\qquad
\lambda=hs,\qquad m_N=hN^{-4/3}\asymp h^{5/3}.
\tag{1}
$$

For a channel with ranks $k+\ell=N$, $k\le K_a$, put

$$
\mathfrak W(b)=\ell\sum_{i<j}\|[A_i,A_j]\|_{\rm HS}^2
+k\sum_{i<j}\|[B_i,B_j]\|_{\rm HS}^2.
\tag{2}
$$

All norms and forms below are summed over the original scalar observation label $\alpha$ and integrated over the selected-spinor label $g$. Let $M_a,Q_a$ be the original refined row norm and physical form energy. Let $\eta$ be its unfiltered vacuum coefficient and
$\xi=\chi_{\rm safe}E\eta$ its accepted physical canonical coefficient. Define budgets

$$
\mathcal E_a=C_a(Q_a/\lambda+s^{-2}M_a),\qquad
\mathcal R_a=C_a(Q_a/h+s^{-2}M_a),
\tag{3}
$$

with constants large enough for the accepted estimates used below. The notation $\mathcal R_a$ here is a scalar error budget, not the observation operator row of the preceding note.

Choose a fixed smooth $0\le\zeta\le1$ on $[0,\infty)$ with $\zeta=1$ on $[0,1]$ and $\zeta=0$ on $[2,\infty)$. For $0<t\le1$ set

$$
\xi_t=\zeta(\mathfrak W/t)\xi.
\tag{4}
$$

This is a bounded linear family in the same ordinary physical canonical spaces, with the same inherited parent parameters. It satisfies

$$
\boxed{
\begin{aligned}
\operatorname{supp}\xi_t&\subset\{\mathfrak W\le2t\},\\
0\le\|\xi\|^2-\|\xi_t\|^2
&\le C(\mathcal E_a/t+\mathcal R_a),\\
\sum_{\alpha}\int dg\int db\,
\mathfrak W(b)\|\xi_{t,\alpha,g}(b)\|^2
&\le2\mathcal E_a+4t\mathcal R_a.
\end{aligned}
}
\tag{5}
$$

For every $0<\delta\le1$, its full canonical physical form obeys

$$
\boxed{
q_s[\xi_t]
\le(1+\delta)\left(2Q_a+F(a)\frac h{s^3}M_a\right)
+C_a(1+\delta^{-1})\frac{h^2N}{t}
\left(\frac{\mathcal E_a}{t}+\mathcal R_a\right).
}
\tag{6}
$$

In particular, on an original low spectral input with $Q_a\le C_a m_N\|\psi\|^2$ and $M_a\le\|\psi\|^2$, choose

$$
t=\delta=h^{1/12}.
\tag{7}
$$

Then the same canonical family has

$$
\boxed{
\begin{aligned}
q_s[\xi_t]&\le Q_a+C_a h^{41/24}\|\psi\|^2
=Q_a+o(m_N)\|\psi\|^2,\\
\operatorname{supp}\xi_t&\subset\{\mathfrak W\le2h^{1/12}\},\\
\|\xi\|^2-\|\xi_t\|^2&\le C_a h^{5/12}\|\psi\|^2,\\
\sum_\alpha\int dg\int db\,
\mathfrak W\|\xi_{t,\alpha,g}\|^2
&\le C_a h^{1/2}\|\psi\|^2.
\end{aligned}
}
\tag{8}
$$

The leading constant one in (8) uses the sharper accepted charge estimate before its energy is bounded by twice the input form. The separate estimate $q_s[\xi_t]\le2Q_a+C_a h^{7/4}\|\psi\|^2$ follows directly from (6). The output has canonical form energy at mass order and actual geometric support. It is not asserted to have strict canonical spectral support at mass order: the final multiplication in (4) does not commute with the canonical Hamiltonian.

## Accepted coefficient interface

The preceding coefficient theorem supplies, on the same physical row,

$$
q_s[\xi]\le2Q_a+F(a)hs^{-3}M_a,
\qquad \|\xi-\eta\|^2\le\mathcal R_a.
\tag{9}
$$

The safe cutoff has a fixed radius bound and fixed gap buffers. It restores compact interior slow support after $E$. It need not restore the original potential collar or the sharper curvature support.

The original corrected capture theorem gives

$$
\sum_\alpha\int db\,
\mathfrak W(b)\|\Psi_\alpha(b)\|^2\le\mathcal E_a,
\tag{10}
$$

where $\Psi_\alpha$ is the original scalar physical output in common density-flat coordinates. Its coefficient is

$$
\eta_{\alpha,g}(b)
=J_{\alpha,g}(b)^*\mathsf U_{\alpha,g}(b)
f_{\alpha,g}(b)\Psi_\alpha(b).
\tag{11}
$$

At fixed $b$, this is a contraction from the fast and slow physical fiber to the full slow spinor space. Both $J^*$ and the graph Spin unitary act fiberwise in $b$. Thus (10), together with $\int f_{\alpha,g}^2dg=1$, proves

$$
\sum_\alpha\int dg\int db\,
\mathfrak W(b)\|\eta_{\alpha,g}(b)\|^2\le\mathcal E_a.
\tag{12}
$$

This is a legitimate transfer to the unfiltered coefficient. No spectral projection has occurred in (11). The full slow spinor, Gaussian phase, Slater section and graph transform stay in that contraction.

## Curvature derivative

The required derivative estimate uses the ordinary slow Hilbert–Schmidt coordinates. Let $\dot b=(\dot A,\dot B)$ be a tangent vector and write $C_{A,ij}=[A_i,A_j]$. At the fixed radius bound,

$$
\sum_{i<j}\|\dot C_{A,ij}\|_{\rm HS}^2
\le C_a\sum_i\|\dot A_i\|_{\rm HS}^2,
\qquad
\sum_{i<j}\|\dot C_{B,ij}\|_{\rm HS}^2
\le C_a\sum_i\|\dot B_i\|_{\rm HS}^2.
\tag{13}
$$

Indeed $\dot C_{A,ij}=[\dot A_i,A_j]+[A_i,\dot A_j]$ and $\|[X,Y]\|_{\rm HS}\le2\|X\|_{\rm HS}\|Y\|_{\rm op}$. Summing only the nine spatial directions and using the fixed radius proves (13), without a color dimension factor. Weighted Cauchy–Schwarz then gives

$$
\begin{aligned}
|\dot{\mathfrak W}|
&\le2\sqrt{\mathfrak W}
\left(\ell\sum_{i<j}\|\dot C_{A,ij}\|_{\rm HS}^2
+k\sum_{i<j}\|\dot C_{B,ij}\|_{\rm HS}^2\right)^{1/2}\\
&\le C_a\sqrt{N\mathfrak W}\,|\dot b|.
\end{aligned}
\tag{14}
$$

Consequently, on the safe radius buffer,

$$
\boxed{|\nabla_b\mathfrak W|^2\le C_aN\mathfrak W.}
\tag{15}
$$

Restriction to the traceless total slow space only decreases this gradient norm. Relative-center coordinates create no difficulty: adding a scalar matrix to either block leaves its internal commutators unchanged. The factor $N$ in (15) is retained.

For the cutoff in (4), (15) yields

$$
|\nabla_b\zeta(\mathfrak W/t)|^2
\le C_a\frac Nt\,mathbf1_{\{t\le\mathfrak W\le2t\}}.
\tag{16}
$$

Only the region intersecting the compact safe support of $\xi$ matters. For each fixed rank pair, $\mathfrak W$ is a polynomial on the whole canonical slow space, so $\zeta(\mathfrak W/t)$ is a globally defined bounded smooth multiplier. Multiplication is first applied on compact physical cores and extended using (16) on that safe support. No derivative of a selected-vacuum projector is used.

## Tail and form cost

Equations (9) and (12) imply the actual tail bound

$$
\|\mathbf1_{\{\mathfrak W\ge t\}}\xi\|^2
\le2\|\mathbf1_{\{\mathfrak W\ge t\}}\eta\|^2
+2\|\xi-\eta\|^2
\le2\mathcal E_a/t+2\mathcal R_a.
\tag{17}
$$

The second line of (5) follows because $1-\zeta^2$ is supported there. For the third line, use $\xi_t=\zeta\eta+\zeta(\xi-\eta)$ and $\mathfrak W\zeta^2\le2t$:

$$
\int\mathfrak W\|\xi_t\|^2
\le2\int\mathfrak W\|\eta\|^2
+4t\|\xi-\eta\|^2.
\tag{18}
$$

The integrals in this and subsequent estimates include all labels. This argument transfers a full weighted moment to the newly cut coefficient, even though it gives only a tail estimate for the uncut $\xi$.

Let $S_g$ be any of the ordinary physical canonical selected charges. Its potential part commutes with a scalar multiplier, and its kinetic part has the inherited parameter $h$. The CAR give

$$
\|[S_g,\zeta]\xi\|^2
\le C h^2\int|\nabla_b\zeta|^2\|\xi\|^2
\le C_a\frac{h^2N}{t}
\left(\frac{\mathcal E_a}{t}+\mathcal R_a\right).
\tag{19}
$$

The same scalar estimate is valid for all sixteen charges; no slow spinor component is discarded. Applying
$S_g(\zeta\xi)=\zeta S_g\xi+[S_g,\zeta]\xi$ and weighted Cauchy–Schwarz proves (6). The multiplier is residual-gauge invariant, so the physical Gauss condition is preserved. Charge closure and the product estimate establish canonical form-domain membership. The physical identity $\|S_g u\|^2=q_s[u]$ then identifies (6) with the complete canonical form.

The construction is covariant under rotations and relabeling of the original row, preserves parity and does not change any rank or parent parameter. Constants are uniform across the original continuous labels at fixed $a$.

## Mass scale and reconstruction

On the original mass-window input, the accepted whole-row estimate gives $Q_a\le C_a m_N\|\psi\|^2$; this uses the original whole observation row and its scalar IMS cost. It does not substitute $m_NM_a$ for $Q_a$. The parameter relations give

$$
N\asymp h^{-1/2},\qquad s^{-2}\asymp h^{1/2},\qquad
hs^{-3}\asymp h^{7/4},\qquad
\mathcal E_a+\mathcal R_a\le C_a h^{1/2}\|\psi\|^2.
\tag{20}
$$

For $t=h^\beta$ and $\delta=h^\upsilon$, the principal new additive form cost is

$$
C_a h^{2-2\beta-\upsilon}\|\psi\|^2.
\tag{21}
$$

Hence every fixed $\beta,\upsilon>0$ with $2\beta+\upsilon<1/3$ yields an $o(m_N)$ added cost and a shrinking curvature collar. The choice (7) matches the already accepted $h^{7/4}$ floor in the estimate with leading constant two. No claim of an optimal exponent is made.

One can retain the leading input energy more sharply. Equation (31) of the [canonical coefficient theorem](core-quadratic-pair-metric.md) is a charge estimate before squaring. Uniformity across the actual row and the triangle inequality in its direct integral give

$$
\sqrt{q_s[\xi]}
\le(1+C_a/s)\sqrt{Q_a}
+C_a\rho\sqrt{M_a},\qquad \rho=\sqrt h\,s^{-3/2}.
\tag{21a}
$$

Applying the charge product rule once more, instead of starting with the weaker energy bound in (9), yields

$$
\sqrt{q_s[\xi_t]}
\le(1+C_a/s)\sqrt{Q_a}
+C_a\rho\sqrt{M_a}
+C_a\left[\frac{h^2N}{t}
\left(\frac{\mathcal E_a}{t}+\mathcal R_a\right)\right]^{1/2}.
\tag{21b}
$$

At (7), the last term is $O_a(h^{11/12})\|\psi\|$, whereas $\rho\asymp h^{7/8}$. Since $\sqrt{Q_a}\le C_a h^{5/6}\|\psi\|$, the largest added cross term after squaring is $h^{5/6+7/8}=h^{41/24}$. The relative $s^{-1}$ term and the squares of the errors are smaller. This proves the sharper first line of (8) without any positive lower bound on $Q_a$ or on the observation norm. It also shows why the whole original $Q_a$ is retained, rather than being replaced by the mass cutoff times $M_a$.

The coefficient's original norm capture is retained. Specifically, combine (5) with the accepted
$0\le M_a-\|\xi\|^2\le C_a(Q_a/h+s^{-1}M_a)+e_a(N)\|\psi\|^2$ to obtain

$$
0\le M_a-\|\xi_t\|^2
\le C_a(Q_a/h+s^{-1}M_a)
+C(\mathcal E_a/t+\mathcal R_a)+e_a(N)\|\psi\|^2.
\tag{22}
$$

At (7), the total norm loss is $O_a(h^{1/4})\|\psi\|^2$, and the new loss alone is $O_a(h^{5/12})\|\psi\|^2$. A positive original observation lower bound therefore passes to the new family.

For the actual corrected physical column $W_g=\mathsf U_g^{-1}(J_g-Y_{0,g})$, the preceding reconstruction and $\|W_g\|\le1+C/s$ also give

$$
\sum_\alpha\int dg\,
\|f_{\alpha,g}\Psi_\alpha-W_{\alpha,g}\xi_{t,\alpha,g}\|^2
\le C_a\left(\mathcal R_a+\mathcal E_a/t\right).
\tag{23}
$$

This is a physical norm reconstruction. The canonical energy (6) is not promoted to the physical form energy of that particular lifted vector. The companion [native physical lift](core-quadratic-curvature-lift.md) now supplies a further correction with mass-order physical energy and a preserved leading energy coefficient. It can be applied to this compact canonical coefficient, but its new spectral operation and complementary inverse do not automatically preserve the shrinking curvature support in (5).

## Original physical collar

The same derivative mechanism also supplies an optional scalar localization before the canonical filter. This is separate from the construction (4).

On an original quadratic gap patch, choose a moving Kato color frame for its spectral projection. The accepted [scalar pullback calculation](core-quadratic-uniform-frame.md#scalar-pullback-without-a-pinching-loss) gives, at fixed $a$,

$$
\dot b=\operatorname{pinch}\bigl(U^*\dot yU+[z,U^*\dot U]\bigr),
\qquad |\dot b|\le C_a|\dot y|.
\tag{24}
$$

The diagonal commutator with the frame generator drops out under pinching. Block-diagonal changes of gauge leave $\mathfrak W$ unchanged. Thus (15) pulls back to $|\nabla_y\mathfrak W|^2\le C_aN\mathfrak W$ on the original support, with no additional rank factor.

Choose a fixed smooth angle $\vartheta$ equal to zero below one and $\pi/2$ above two. The exact scalar pair

$$
u_t=\cos\vartheta(\mathfrak W/t),\qquad
v_t=\sin\vartheta(\mathfrak W/t),\qquad u_t^2+v_t^2=1
\tag{25}
$$

has good output supported in $\{\mathfrak W\le2t\}$. Refine the actual physical row by this pair, retaining all its selected-spinor labels. Scalar IMS and (10) give

$$
\boxed{
\begin{aligned}
M_{a,\rm bad}&\le\mathcal E_a/t,\\
Q_{a,\rm good}+Q_{a,\rm bad}
&\le Q_a+C_a h^2Nt^{-2}\mathcal E_a.
\end{aligned}
}
\tag{26}
$$

The pointwise IMS density is bounded by $C_a h^2Nt^{-2}\mathfrak W$. The already established actual weighted moment pays it. All derivatives of the original observation and selected-spinor frame remain in $Q_a$; they are not counted a second time. The original gap cutoffs vanish before a rank change, so the locally constant ranks in (2) introduce no derivative term.

At mass energy and $t=h^\beta$, $0<\beta<1/6$, this physical refinement costs $O_a(h^{2-2\beta})=o(m_N)$ and discards $O_a(h^{1/2-\beta})$ norm. It can be used when geometric support is required on the actual physical input itself. Formula (4), however, still needs its own paid post-filter cutoff to guarantee such support on the canonical output.

## Scope and provenance

The new theorem closes a specific support-transfer issue: one can now construct canonical physical coefficients with both mass-order form energy and a shrinking complete weighted-curvature collar, while retaining the original observed norm up to a vanishing error. Their untruncated weighted moment also has the original $O_a(s^{-2})$ scale. This is achieved by an explicit cutoff and derivative budget, not by commutation of spatial and spectral localization.

The result gives neither a quantitative shrinking rate for the external observation threshold $a$, a positive original annular observation, an exact commuting block family, a mass-order energy theorem for the same corrected physical lift, nor a point-spectrum atom. Applying another sharp canonical mass projection would again require accounting for lost geometric support.

The unit ENTRY was reread in full. This derivation uses only the linked accepted interfaces and the displayed matrix derivative, tail and scalar charge estimates. No new external reference, numerical research computation, other research unit, partner-local or partner-linked source, or excluded batch-30 material was used. No independent re-audit of unchanged inputs was performed. The new direct derivation remains subject to independent review.

## Fifty-ninth batch continuation

The fifty-ninth batch adds [physical charge-graph reconstruction](core-quadratic-graph-reconstruction.md) for the same native lift and a [direct finite peeled-cluster application](core-quadratic-cluster-geometry.md) using its new weighted moment. The latter pays its own physical collar after the lift. The canonical support statement above retains its original scope.
