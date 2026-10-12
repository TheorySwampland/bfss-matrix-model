# High-energy first-row cutoff

Date: 2026-10-12. Status: new quantitative continuation of the fixed-ceiling high-row construction, not independently reviewed. The exponent below is deliberately coarse. This is an angular exclusion region for the actual SU(3) Hamiltonian; it does not exclude point spectrum when energy and first row grow outside that region.

## Result

Fix an ordinary lower tail $(b,m,r_4)$ with $m>4$, on either weight lattice, and write $\lambda_n=(n,b,m,r_4)$. There are constants $C,D$, independent of the energy ceiling and of magnetic multiplicity, such that

$$
\boxed{\quad
\sigma_{\rm p}(H_{3,\lambda_n,\chi})\cap[0,E_*]=\varnothing
\quad\text{if}\quad
n-D\ge C(1+E_*)^9.
\quad}
\tag{1}
$$

Both color signs are included by increasing $C$ once. Equivalently, any point eigenpair in this tail must satisfy

$$
n\le D+C(1+E)^9.
\tag{2}
$$

The constants are not numerically evaluated. The explicit information is the energy power. No optimality is claimed.

The proof uses the actual finite-window projection, exact complementary inverse, Schur cancellation, and physical compact-core gluing from [fixed-tail high-row resolvent](fixed-tail-high-row-resolvent.md). It supplies the previously untracked energy dependence of those operations. It does not need a differentiated Feshbach current or a lower bound on an individual radiation coefficient.

Put

$$
L=1+E_*,\qquad \Lambda=8L,\qquad R=A L^6,
\tag{3}
$$

where $A$ is a fixed sufficiently large constant. For example, use $s=9/8$. In the range (1), the actual incoming and outgoing weighted inverses also satisfy

$$
\sup_{\substack{0\le\operatorname{Re}z\le E_*\\0<|\operatorname{Im}z|\le1}}
\|\rho^{-s}(H_{3,\lambda_n,\chi}-z)^{-1}\rho^{-s}\|
\le C\left(LR^{2-2s}+\frac{R^2}{(n-D)^2}\right),
\qquad \rho=\langle X\rangle.
\tag{4}
$$

The strong weighted boundary inverses exist at every real energy in the interval, including admitted internal thresholds. The same construction works with any fixed $1<s<5/4$, with the constant in (1) allowed to depend on that choice; larger weights follow by multiplication. The single choice $s=9/8$ suffices for the point-spectrum assertion (1).

## Polynomial internal window

Write $A_2=H_2|_{\Pi_{>2}}$, $h=\langle B\rangle$, and $P_\Lambda=\mathbf1_{[0,\Lambda]}(A_2)$. The actual internal coercivity gives

$$
\|h^{1/2}u\|^2+\|\nabla_Bu\|^2+\|V_4^{1/2}u\|^2
\le C\bigl(q_2[u]+\|u\|^2\bigr)
\quad(u\in\operatorname{Ran}\Pi_{>2}).
\tag{5}
$$

This is [internal valley coercivity](internal-valley-coercivity.md), and its constant is uniform over the entire reducing sum. Radial multiplication preserves that sum. Consequently the weighted spectral-window induction of [internal window graph bound](internal-window-graph-bound.md) applies with its explicit angular constants replaced by the fixed constant in (5). For every fixed $q\ge0$,

$$
\begin{aligned}
\|h^qP_\Lambda\|&\le C_q(1+\Lambda)^q,\\
\|h^q\nabla_BP_\Lambda\|+\|h^qV_4^{1/2}P_\Lambda\|
&\le C_q(1+\Lambda)^{q+1/2},\\
\|h^q\nabla_B^2P_\Lambda\|+\|h^qV_4P_\Lambda\|
&\le C_q(1+\Lambda)^{q+1}.
\end{aligned}
\tag{6}
$$

These are operator norms, not sums of eigenvector estimates. They therefore do not contain the rank of $P_\Lambda$.

For clarity, let $M_p=\|h^{p/2}P_\Lambda\|$. The exact scalar IMS identity for bounded radial approximations to $h^{p/2}$ and the fact that $A_2P_\Lambda=P_\Lambda A_2$ give

$$
M_{p+1}^2\le C_p\bigl((1+\Lambda)M_p^2+M_{p-2}^2\bigr).
\tag{7}
$$

Starting with $M_0=1$ gives the first line of (6); interpolation gives real powers. The same weighted identity and (5) give the first-derivative and quartic-form bounds. The second graph bound uses the actual polynomial identity $\Delta_BV_4=32|B|^2$:

$$
\|Tv\|^2+\|V_4v\|^2
\le\|(T+V_4)v\|^2+16\||B|v\|^2,
\qquad T=-\Delta_B/2.
\tag{8}
$$

Apply (8) to radial cutoffs of $h^qu$, use $T+V_4=A_2-V_F$, $\|V_F(B)\|\le C|B|$, and the already established first graph bound. Removing the cutoffs proves the final line of (6). This argument uses only finitely many fixed orders and remains valid when the window crosses an internal eigenvalue.

Take a fixed tube cutoff $\theta(B/r)$ and the actual Gram normalization. Eight internal moments, with derivatives through order two, give on an annulus $r\asymp t$ the coarse error bound

$$
\boxed{\quad \varepsilon_{\rm cut}(L,t)\le C L^9t^{-8}.\quad}
\tag{9}
$$

Here the error is measured in the internal operator/form graphs and center $H^1$ graphs used in the two-stage Schur comparison. More explicitly, the discarded internal vector, first derivative, and second derivative have bounds $C L^8t^{-8}$, $C L^{17/2}t^{-8}$, and $C L^9t^{-8}$. Derivatives of the cutoff add inverse powers of $t$. The Gram error is $O(L^{16}t^{-16})$; its first two center derivatives have the corresponding extra inverse powers. Once $t\ge CL$, the Gram inverse is uniformly bounded, and multiplying its error by the internal window operator costs at most one further factor of $L$. That contribution is also bounded by (9).

The fast section and its finitely many derivatives have uniform normalized-tube oscillator bounds; their constants do not depend on $\Lambda$. Thus (9) covers the required cutoff column comparison, without an estimate of individual internal eigenfunctions in a chosen basis. Only the slow cutoff is compared with the uncut internal spectral embedding; no fast section is continued outside its valid tube.

## Complementary gap

Use the same global physical projection as in [global exterior Feshbach reduction](global-exterior-feshbach.md), now with $\Lambda=8L$. Exact orthogonality to its cut columns implies exact spectral orthogonality of the extracted coefficient to $P_\Lambda$. Therefore its internal energy is at least $8L$.

The actual local charge estimates have constants independent of the window. In the near-isometry proof the only new energy-dependent factor is

$$
Z_t=(UG^{1/2})^*(UG^{1/2})-zG,
\qquad
\|Z_t\|\le C(t^{-3}+L/t),
\tag{10}
$$

where $G=(C^*C)^{-1}$ and $\|G\|\le C/t$. Thus for $t\ge C L$ the inverse of $I+Z_t$ is uniformly bounded. Applying the one-sided Schur estimate at the auxiliary real energy $6L$, the high internal piece has a fixed relative margin below its internal lower bound $8L$. The regular singleton scalar channel is absent when $m>4$ and has gap $ct$; the noncommuting piece has its growing gap. The invariant IMS errors are $O(t^{-2})$.

Increasing the constant in the onset $R\ge CL$ consequently gives

$$
q_H[g]\ge4L\|g\|^2\qquad(Pg=0).
\tag{11}
$$

For $\operatorname{Re}z\le E_*\le L$, the complementary form norm

$$
\|g\|_{\mathcal D_c}^2=q_H[g]-\operatorname{Re}z\,\|g\|^2
\tag{12}
$$

is uniformly equivalent to $q_H[g]$, and controls $L\|g\|^2$. Its inverse has norm bounded independently of $L$ from $\mathcal D_c^*$ to $\mathcal D_c$. The polynomially weighted inverse has the same property for any prescribed finite weight interval, after increasing the fixed onset. The distance-weight proof can use a fixed positive exponential rate, because (11) has a gap at least a fixed constant. No internal level-spacing lower bound enters this argument.

## Energy dependence of the Schur form

Let $m(f)^2=q_K[f]$ and $n(f)=\|f\|$. Keeping the energy factor in (10), the proof of [threshold local Schur comparison](threshold-local-schur-comparison.md) gives, on an interior annular input,

$$
\begin{aligned}
|\mathfrak f_{z,t}[f]-(q_K[f]-z\|f\|^2)|
\le C\bigl[&t^{-3}m(f)^2+t^{-5/2}m(f)n(f)+t^{-3}n(f)^2\\
&+L t^{-4}m(f)^2+L t^{-3}n(f)^2\bigr].
\end{aligned}
\tag{13}
$$

Indeed, the $T_z$ and $V_z$ norms are bounded uniformly once (10) is smaller than $1/2$. The energy-dependent near-isometry error is $O(L/t)$ times

$$
\|Bf\|^2\le C\bigl(t^{-3}m(f)^2+t^{-2}n(f)^2\bigr).
\tag{14}
$$

This gives the second line of (13). All remaining terms are the original retained diagonal and cross terms. In particular, the coarser bound

$$
|\mathfrak f_{z,t}-(K-z)|\le C L t^{-5/2}(q_K+\|\cdot\|^2)
\tag{15}
$$

is available with no hidden window constant. On the low window, $q_K[f]+\|f\|^2\le C L\|f\|_{H_y^1}^2$, so the resulting low diagonal error is at most

$$
C L^2 t^{-5/2}\|f\|_{H_y^1}^2.
\tag{16}
$$

The subsequent elimination of the high internal slow space does not add a larger coefficient. Its form inverse is uniformly bounded in the $q_K+\|\cdot\|^2$ graph, by the relative gap. The interior low-to-high mixed error is bounded by $C L^{3/2}t^{-5/2}$ from the low $H_y^1$ graph to that graph's dual. Its squared Schur contribution is $C L^3t^{-5}$, which is smaller than (16) once $t\ge CL$. The cutoff error (9) is smaller than (16) throughout $t\ge CL^2$.

The first exterior Dirichlet annulus retains the separate boundary-cokernel argument. Choose its thin collar width $d=t^{-1/4}$. For the near-boundary part, zero trace gives $\|f_{\rm n}\|\le Cd\|\partial_rf\|$ and an $H^1$-bounded splitting. Equation (14), before squaring, gives

$$
\|Bf_{\rm n}\|
\le C\left(t^{-3/2}+\sqrt L\,t^{-7/4}+t^{-5/4}\right)\|f\|_{H_y^1}
\le C t^{-5/4}\|f\|_{H_y^1}
\tag{17}
$$

when $t\ge CL^2$. For the away part, each fixed nested collar step costs $Ct^{-1/2}d^{-1}=Ct^{-1/4}$, with constants independent of $L$. A fixed number of steps therefore proves the same $Ct^{-5/4}$ bound for its boundary-cokernel overlap. Its diagonal square is $Ct^{-5/2}$. Its pairing with a high slow test is $Ct^{-9/4}$ in the two graphs, and the second Schur elimination squares that to $Ct^{-9/2}$. These are both covered by (16).

Finally, the retained upper form is

$$
q_H[\mathcal I f]\le C\bigl(L\|f\|^2+\|\nabla_yf\|^2\bigr).
\tag{18}
$$

Hence the actual complementary source has $\mathcal D_c^*$ norm at most $C\sqrt L\|f\|_{H_y^1}$. The comparison of the annular product inverse with the global complementary inverse has error $CL e^{-ct}$, with $c>0$ independent of $L$. The same bound controls separated radial blocks. Fixed-weight Schur summation of (16) and these separated blocks proves

$$
\boxed{\quad
\|V_{n,z}\|_{X_{-s}\to Y_s}
\le C_s L^2R^{2s-5/2},
\qquad 1<s<5/4,\quad R\ge CL^2.
\quad}
\tag{19}
$$

The constants are independent of $n$ and of magnetic dimension. The estimate concerns the complete center $H^1$ graph. The nonreal strip uses the same bounded relative complementary form inverse in (10)--(12); no self-adjointness of $V_{n,z}$ is required for the subsequent contraction.

## Free and physical exterior inverse

The free nine-dimensional critical weighted $L^2$ bound is independent of the spectral parameter. Its form-space lift in [SU(2) zero free resolvent](su2-zero-free-resolvent.md) has the explicit dependence

$$
\|G_0(z)\|_{Y_s\to X_{-s}}
\le C_s(1+|z|)R^{2-2s}.
\tag{20}
$$

To see the power, the $L_s^2\to X_{-s}$ energy estimate costs $\sqrt{1+|z|}$; its adjoint has the same cost from $Y_s$ to $L_{-s}^2$; one final energy estimate gives $1+|z|$. This derivation remains uniform over angular degree and Hilbert-space fiber dimension.

Every retained shift obeys $|z-e_a|\le C L$ because $0\le e_a\le8L$. Therefore the full retained free inverse is bounded by $C_s L R^{2-2s}$. Equations (19)--(20) give the actual contraction factor

$$
\|G_{0,n}V_{n,z}\|\le C_s L^3R^{-1/2}.
\tag{21}
$$

The radius $R=A L^6$ in (3), with fixed large $A$, makes this less than $1/2$. The exact retained inverse consequently has norm at most $C_s L R^{2-2s}$.

There is no additional energy power when reconstructing the full physical exterior $L^2$ inverse. In fact, (11)--(12) imply

$$
\|\mathcal R_zs\|_{\mathcal D_c}\le C L^{-1/2}\|s\|_2,
\qquad
\|\mathcal R_zb_f\|_2\le C\|f\|_{H_y^1}.
\tag{22}
$$

The first factor $L^{-1/2}$ cancels the $\sqrt L$ bound for $b^*$ from (18); the second estimate similarly cancels the source's $\sqrt L$ against the $L^2$ embedding of $\mathcal D_c$. Weighted versions follow because radial weights commute with the physical projection. The exact Feshbach inverse thus obeys

$$
\boxed{\quad
\|\mathscr R_{{\rm ext},n}^{\pm}(z)\|_{L_s^2\to L_{-s}^2}
\le C_s L R^{2-2s}.
\quad}
\tag{23}
$$

Its independent complementary term is only $O(L^{-1}R^{-2s})$ in these spaces. The constants in (23) remain uniform for every admitted threshold and every first-row value; no stable-channel enumeration is needed because the free bound is already uniform over all angular degrees.

## Scaled compact-core gluing

Use invariant gluing cutoffs at fixed multiples of $R$. Their $j$th derivatives have size $O(R^{-j})$. The enclosing core has ambient radius at most $C_0R$. The finite fermionic angular shift gives a constant $D$ and the physical core estimate

$$
\operatorname{Re}q_z[u]
\ge\frac14\|\nabla u\|^2+
\left(c\frac{(n-D)^2}{R^2}-C_FR-E_*\right)\|u\|^2.
\tag{24}
$$

Thus, once

$$
n-D\ge B R^{3/2},
\tag{25}
$$

with fixed sufficiently large $B$, the last coefficient is at least $c'(n-D)^2/R^2$. Here $R\ge AL^6\ge L$ was used. The actual interior Dirichlet inverse satisfies

$$
\|R_{{\rm int},n}f\|_2\le C\frac{R^2}{(n-D)^2}\|f\|_2,
\qquad
\|\nabla R_{{\rm int},n}f\|_2\le C\frac R{n-D}\|f\|_2.
\tag{26}
$$

The resulting compact commutator error has $L_s^2$ operator norm at most $C R^s/(n-D)$. This intentionally crude weight bound uses $\|f\|_2\le\|f\|_{L_s^2}$ and the output collar's radius $O(R)$; no weighted core resolvent theorem is needed.

For the exterior commutator, the solution is homogeneous throughout the intervening collar. The exact localized energy identity and two nested scaled cutoffs give

$$
\|u\|_{L^2(U_{\rm inner})}\le\frac C{(n-D)^2}\|u\|_{L^2(U_{\rm outer})},
\qquad
\|\nabla u\|_{L^2(U_{\rm inner})}\le\frac C{R(n-D)}\|u\|_{L^2(U_{\rm outer})}.
\tag{27}
$$

All collar radii are comparable with $R$. Multiplying by the $O(R^{-1})$ and $O(R^{-2})$ commutator coefficients and converting the two collar weights yields

$$
\begin{aligned}
\|[H,\widetilde\chi_1]\mathscr R_{{\rm ext},n}\chi_1 f\|_{L_s^2}
&\le \frac{C R^{2s-2}}{n-D}
\|\mathscr R_{{\rm ext},n}\chi_1 f\|_{L_{-s}^2}\\
&\le\frac{C L}{n-D}\|f\|_{L_s^2}.
\end{aligned}
\tag{28}
$$

This scaled calculation is necessary: treating the collar as fixed would hide an uncontrolled energy dependence in the gluing constant. The exact approximate-inverse error obeys

$$
\boxed{\quad
\|K_{n,z}\|_{L_s^2\to L_s^2}
\le C_s\frac{R^s+L}{n-D}.
\quad}
\tag{29}
$$

For $s=9/8<3/2$, condition (25), after increasing $B$, makes (29) less than $1/2$. The same source-free collar estimate and (23) give an outgoing or incoming uniqueness contraction $CL/(n-D)<1$. This is the uniqueness step for the actual full solution, so the constructed right inverse cannot conceal a homogeneous outgoing kernel. The compactly supported remainder is zero by (24).

Consequently the true global resolvent and its boundary inverses exist with (4). Finally $R^{3/2}=A^{3/2}L^9$ converts (25) into (1).

## Scope

The new information is a polynomial first-row exclusion curve at growing energy. It improves the earlier unevaluated cutoff $N(E_*)$ by tracking the complete finite-window, exterior, and compact-core construction. It does not prove a high-energy absence theorem at fixed ordinary type, and therefore does not resolve the original assertion about unbounded positive point spectrum. A possible sequence with bounded first row, or with $n\lesssim(1+E)^9$, remains untouched.

The weakest quantitative choices here are the standard $H^1$ free form lift, the coarse $L^2$ coefficient in (19), and the ambient core Yukawa bound in (24). Refining any of them may improve the exponent. Such refinement is unnecessary for the polynomial conclusion above.
