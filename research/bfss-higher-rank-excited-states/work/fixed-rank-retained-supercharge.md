# Fixed-rank retained supercharge

Date: 2026-10-16. Batch: 049. Status: an actual true-normal orbit-spin contraction, cancellation of the complete leading retained charge coefficient, and quantitative retained/complementary charge bounds for every fixed partition. The unit [ENTRY](../ENTRY.md) was read in full. The new deduction awaits independent review. The calculation is at the undeformed physical operator and leaves earlier deformation and Hamiltonian notes unchanged.

## Result

Fix a proper partition $N=\sum_a n_a$ in the separated narrow relative cone of [multi-child ungauged normal form](multi-child-ungauged-normal-form.md). Write $b=C+\bigoplus_aB_a$, $r=|C|\asymp R$, and

$$
\kappa_a^2=\sum_{i<j}\|[B_{a,i},B_{a,j}]\|^2,
\qquad \kappa=\sum_a\kappa_a.
$$

Use the fixed real covariant Gaussian/fermion embedding $Jf=\chi_bf$ from [fixed-partition fast vacuum](fixed-partition-fast-vacuum.md), with its positive-overlap fermion phase, exact density flattening, physical gauge reconstruction, and invariant even fast cutoff. Let $P=JJ^*$ and let $S_\alpha$ be the complete physical child-plus-center supercharge. Then

$$
\boxed{
\|(J^*Q_{N,\alpha}J-S_\alpha)f\|
\le C\left(
\|r^{-3}\kappa f\|+
\|r^{-3}\nabla_bf\|+
\|r^{-5/2}f\|\right).
}
\tag{1}
$$

All child positions in the cone, angular modes, and energies are retained. The derivative is the complete Cartesian child derivative together with the horizontal center derivative in the chosen orthonormal normal trivialization. Fixed-rank constants and the fixed geometric margins are permitted.

The full child charge estimate turns (1) into

$$
\boxed{
\|(J^*Q_{N,\alpha}J-S_\alpha)f\|
\le CR^{-3}k_0[f]^{1/2}+CR^{-5/2}\|f\|
\le CR^{-5/2}\|f\|_{\mathcal V_K},
}
\tag{2}
$$

where $k_0=\sum_aq_{n_a}^{\rm phys}+t_C$ and $\mathcal V_K$ is its full form domain. The separate complementary charge coefficient and its adjoint satisfy (22)–(24) below. These are individual-charge estimates; no claim about an interacting neck or an automatic Hamiltonian Schur improvement is included.

## Exact normal coordinate and orientation

Use the real bracket $[U,V]=(UV-VU)/i$, the fixed body color splitting $\mathfrak g=\mathfrak k\oplus\mathfrak n$, and fixed spatial gamma matrices. Set

$$
K_i=\operatorname{ad}(b_i)|_{\mathfrak n},
\quad Lw=(K_iw)_i,
\quad S=L^*L=-\sum_iK_i^2,
\quad V=LS^{-1/2}.
\tag{3}
$$

The $K_i$ are real skew matrices, $S\asymp r^2I$, and the true normal space is $N_b=\ker L^*$. Choose a local orthonormal frame $M(b)$ of $N_b$ and write $Y=M(b)y$. Its normal connection is $M^*dM$, which is skew. This change rotates the bosonic normal coordinates; the body Clifford frame remains fixed.

The actual inverse differential and density are

$$
\begin{aligned}
p_h&=p_b-C_t^*p_y,\\
\xi_\ell&=\mathsf H^{-*}
(\eta-\mathcal A_0^*p_h-\mathsf D_Y^*p_y),\\
\xi_s&=p_h-C_\ell^*\xi_\ell,
\qquad \xi_t=p_y,\\
\mathsf H&=S^{1/2}+\mathcal A_\ell-C_\ell\mathcal A_0,
\qquad j(b,Y)=|\det\mathsf H|.
\end{aligned}
\tag{4}
$$

Here $\mathcal A_0,\mathsf D_Y,\mathcal A_\ell$ are linear in $Y$ and $O(|Y|)$, while $C_t,C_\ell$ are linear in $Y$ and $O(|Y|/r)$. The ambient fast covector is $Mp_y+V\xi_\ell$. Formula (4) is the exact differential inversion, before any Gauss substitution. It retains the triangle term $\mathsf D_Y$ for three or more coarse blocks.

The orbit column in this convention is $[b+Y,w]$, so its zero-fast part is $Lw=[b,w]$. The [source slice identity](../input/openai/threshold-bound-state/sections/04-fast-analysis.tex), `fast:gauge-momentum`, uses the opposite tangent $[w,b+Y]$ and gives its physical momentum as $-i\theta^t\operatorname{ad}(w)\theta/2$. Thus the actual physical coarse momentum for (4) is

$$
\boxed{
\eta(w)=+\frac i2\theta^t\operatorname{ad}(w)\theta.
}
\tag{5}
$$

Both the sign and the orientation are fixed here; mixing the two orbit conventions would reverse the needed cancellation. Equation (5) is imposed only after (4). The residual physical child derivatives remain complete. At fixed rank the finite total Clifford generator in (5) is bounded.

With $p=-i\partial$, density flattening replaces every coordinate momentum by $p+(i/2)d\log j$, using its actual inverse-differential coefficient. At $Y=0$,

$$
j_0(b)=(\det S)^{1/2},
\qquad
\partial_{b_i^q}\log j_0
=-\operatorname{Tr}_{\mathfrak n}(S^{-1}K_iK_q),
\quad K_q=\operatorname{ad}(q)|_{\mathfrak n}.
\tag{6}
$$

Indeed $\partial S=-(K_qK_i+K_iK_q)$. The two terms have equal trace against the symmetric matrix $S^{-1}$, by transposition of the real skew matrices $K_i,K_q$. Thus (6) does not require the children to commute.

## Leading orbit-spin contraction

The leading longitudinal kinetic charge from (4) is

$$
Q^{\rm orb}_{\alpha,0}
=\sum_{i,A,C}(K_iS^{-1})_{CA}
\theta_{f,C}(\gamma^ie_\alpha)\,\eta(n_A),
\tag{7}
$$

where $(n_A)$ is an orthonormal real basis of $\mathfrak n$. For a slow orthonormal color $q\in\mathfrak k$, the mixed part of (5), with fast fermions ordered before slow fermions, is

$$
\eta(n_A)_{\rm mix}
=-i\sum_{q,B,\mu}(K_q)_{BA}
\theta_{f,B\mu}\theta_{s,q\mu}.
\tag{8}
$$

There is no slow-to-slow block of $\operatorname{ad}(n_A)$ because $[\mathfrak k,\mathfrak k]\subset\mathfrak k$. Its fast-to-fast block, including all triangle structure constants, gives three fast fermions after multiplication by the outer fast fermion in (7), and hence has zero vacuum expectation. Only (8) survives.

The CAR normalization is $\{\theta_u,\theta_v\}=\delta_{uv}$. The real scalar part of every fermionic Gaussian two-point matrix is therefore $\frac12I$. Inserting it in (7)–(8) gives

$$
\begin{aligned}
J^*Q^{\rm orb}_{\alpha,0}J\big|_{\rm scalar}
&=-\frac i2\sum_{i,q}
\operatorname{Tr}\bigl((K_iS^{-1})^tK_q\bigr)
\theta_s^q(\gamma^ie_\alpha)\\
&=+\frac i2\sum_{i,q}
\operatorname{Tr}(S^{-1}K_iK_q)
\theta_s^q(\gamma^ie_\alpha).
\end{aligned}
\tag{9}
$$

The leading slow density multiplier is $(i/2)\sum_{i,q}\theta_s^q(\gamma^ie_\alpha)\partial_{b_i^q}\log j_0$. Equations (6) and (9) cancel it exactly, even away from commuting children. This uses the actual physical Gauss term and actual normal determinant; it is not inferred from the superalgebra.

It remains to compute the imaginary two-point contraction at a commuting tuple. Simultaneously diagonalize all children by one constant block gauge transformation at the point. Every external real root plane $\ell$ has

$$
K_i|_\ell=\lambda_{\ell,i}J_\ell,
\qquad J_\ell^2=-I_2,
\qquad S|_\ell=r_\ell^2I_2,
\qquad r_\ell=|\lambda_\ell|\asymp r.
\tag{10}
$$

The fermion vacuum convention is $\theta_f\cdot(ia-J_Fa)\Omega=0$. Its covariance on that plane is

$$
\langle\theta_{f,C\nu}\theta_{f,B\mu}\rangle
=\frac12\delta_{CB}\delta_{\nu\mu}
-\frac i2(J_\ell)_{CB}
(\gamma\cdot\widehat\lambda_\ell)_{\nu\mu},
\tag{11}
$$

with zero covariance between different root planes. Before any spinor multiplication, the color coefficient of its imaginary part in (7)–(8) is

$$
\begin{aligned}
\sum_{C,A,B\in\ell}
(K_iS^{-1})_{CA}(K_q)_{BA}(J_\ell)_{CB}
&=\frac{\lambda_{\ell,i}}{r_\ell^2}
\operatorname{Tr}(P_\ell K_qP_\ell)\\
&=0.
\end{aligned}
\tag{12}
$$

The last trace vanishes because its real matrix is skew. Off-root blocks of $K_q$ cannot contract with either factor in (10)–(11). Therefore (12) covers internal off-diagonal colors as well as diagonal colors, without an assumption that the different root separation vectors coincide. The entire spin matrix $(\gamma\cdot\widehat\lambda_\ell)\gamma^i$ has zero coefficient. No scalar or traceless spinor remainder remains.

For a diagonal slow color with $K_q|_\ell=k_{q,\ell}J_\ell$, the cancellation can be read directly as

$$
-\frac{i k_{q,\ell}}{r_\ell^2}
\theta_s^q(\lambda_\ell\cdot\gamma e_\alpha)
+\frac{i k_{q,\ell}}{r_\ell^2}
\theta_s^q(\lambda_\ell\cdot\gamma e_\alpha)=0.
\tag{13}
$$

## Remaining leading coefficient

The leading frozen charge is fast-fermion odd and has zero diagonal exactly. The quadratic fast bracket in the actual charge is $-\sum_{i<j}\theta(\gamma^{ij}e_\alpha)\cdot[Y_i,Y_j]$. At a commuting tuple the normalized true-normal Gaussian has, on each real root plane,

$$
\langle Y_i^A Y_j^B\rangle
=\delta_{AB}\frac{(I-\widehat\lambda_\ell
\widehat\lambda_\ell^t)_{ij}}{2r_\ell},
\tag{14}
$$

and zero covariance between distinct root planes. Contraction with the antisymmetric color bracket gives $\langle[Y_i,Y_j]\rangle=0$. The fast-color part has an additional fast-fermion parity reason to vanish. The triangular term $\theta_f\mathsf D_Y^*p_y$ also remains fast-fermion odd and has zero diagonal, including its exact coefficient and slow parameter dependence.

The true-normal connection contributes $-\theta_s C_t^*p_y$. In an orthonormal normal frame it is a linear vector field $\Gamma_jy\cdot p_y$ with $\Gamma_j$ skew. For every normalized real Gaussian, and also after the invariant even radial cutoff,

$$
\langle\chi_B,\Gamma_jy\cdot p_y\chi_B\rangle
=\frac i2\operatorname{Tr}\Gamma_j=0.
\tag{15}
$$

Thus the nonorthogonal moving-axis shear term found in spectral-slice coordinates is absent in this orthonormal true-normal description. Its role is already accounted for by (4) and (6), rather than discarded.

The remaining Berry coefficient is the derivative of the fixed positive-overlap fermion section. Its vanishing in **all** slow directions at every commuting tuple is the direct calculation in [fixed-rank vacuum geometry](fixed-rank-vacuum-geometry.md#berry-coefficient-on-the-complete-child-space): diagonal child and center variations give a real root determinant section with positive reference overlap, and the stabilizing maximal child torus forces every off-diagonal component of its invariant scalar Berry covector to vanish. Degenerate child eigenvalues do not remove that torus. The normalized real bosonic factor has zero derivative expectation. This retains the complete phase convention and all child directions.

Let $\mathscr A_\alpha(b)$ denote the sum of the surviving leading order-zero coefficients: the Berry multiplier, the quadratic-fast-bracket expectation, and the imaginary covariance part of (7). The scalar covariance/density pair has already cancelled identically, and (15) is zero. Equations (12), (14), and the Berry calculation prove

$$
\boxed{
\mathscr A_\alpha(C,B)=0
\quad\text{whenever every child tuple commutes}.
}
\tag{16}
$$

This is the complete leading retained coefficient. No term involving three slow fermions exists, and no fast triangle term is omitted.

## Remainder and curvature improvement

The uncut leading coefficient is homogeneous of degree $-1$ under simultaneous scaling of $C,B$. On the fixed separated normalized cone write

$$
\mathscr A_\alpha(C,B)
=r^{-1}\mathfrak a_\alpha(C/r,B/r).
$$

Its first two normalized child derivatives are uniformly bounded. The normal projector, matrix square roots, fermion covariance, and positive-overlap line are smooth gapped finite-dimensional functions; the bosonic covariance and all required derivatives have the uniform finite oscillator moments supplied by the vacuum construction. The Berry coefficient uses finitely many additional section derivatives, which are available on the same fixed cone.

Apply [commuting curvature induction](commuting-curvature-induction.md) to the direct sum of child algebras and the finite slow-Clifford coefficient $\mathfrak a_\alpha$. Equation (16) supplies its actual vanishing premise. Hence

$$
\|\mathscr A_\alpha(C,B)\|
\le C\kappa(B)/r^3.
\tag{17}
$$

The following inventory gives the remaining powers directly from (4). All statements use coefficients to the left of derivatives, as in the exact source formula.

| Actual term | Retained estimate |
|---|---|
| $\theta_fV\mathsf H^{-*}\mathcal A_0^*p_h$ | Zero by fast-fermion parity, also when $p_h$ differentiates the even section. |
| $\theta_fV\mathsf H^{-*}\mathsf D_Y^*p_y$ | Zero by fast-fermion parity. |
| $\theta_sC_\ell^*\mathsf H^{-*}\mathcal A_0^*p_h$ | Coefficient $O(|Y|^2/r^2)$, hence $O(r^{-3})\nabla_b$; differentiation of the section adds $O(r^{-4})$. |
| $\theta_fV(\mathsf H^{-*}-S^{-1/2})\eta$ | $O(|Y|/r^2)$ times a bounded physical Clifford generator, hence $O(r^{-5/2})$. |
| $\theta_sC_\ell^*\mathsf H^{-*}\eta$ | $O(|Y|/r^2)$, hence $O(r^{-5/2})$. |
| $\theta_sC_\ell^*\mathsf H^{-*}\mathsf D_Y^*p_y$ | $O(|Y|^2/r^2)p_y$, hence $O(r^{-5/2})$ on the Gaussian. |
| Density beyond its leading slow $d\log j_0$ term | At most $O(r^{-5/2})$ after compression; the possible leading normal density term is fast-fermion odd. |

Here $\mathsf H^{-*}-S^{-1/2}=O(|Y|/r^2)$ and
$\|Y^m p_y^\ell\chi\|\le C_{m,\ell}r^{(\ell-m)/2}$ for the fixed finite orders used. Terms containing $C_t$ inside another correction have an additional factor $Y/r$ and obey smaller bounds. For the last row, write $j=j_0\det(I+O(Y/r))$: a slow derivative of the correction is $O(Y/r^2)$, while its normal derivative is $O(r^{-1})$ and can contribute to a slow Clifford coefficient only with an additional $Y/r$ factor from (4). These estimates also cover their finite Taylor remainders on the fixed fast tube.

The fixed cutoff changes the homogeneous Gaussian contractions and their required derivatives by $O_M(r^{-M})$ for any prescribed $M$. Such errors can be placed in the final remainder. Equations (17) and the table prove (1).

To pass to the complete child graph, the actual child Yukawa bound on the relative cone gives

$$
\int r^{-6}\bigl(|\nabla_Bf|^2+\kappa^2|f|^2\bigr)
\le CR^{-6}\sum_aq_{n_a}^{\rm phys}[f]
+C_\epsilon R^{-5}\|f\|^2.
\tag{18}
$$

The center derivative is controlled directly by $t_C$. Taking square roots in (18) proves (2). No independent unweighted physical kinetic bound, child spectral cutoff, or compact child support is assumed.

## Complementary charge coefficient

Write the exact charge output on slow coefficients as

$$
B_\alpha f=(1-P)Q_{N,\alpha}Jf
=\sum_j b_{\alpha j}(b,y)\,\partial_{b_j}f
+b_{\alpha0}(b,y)f.
\tag{19}
$$

The coefficients map the finite slow Clifford fiber into the fast Hilbert fiber and include the complementary projection. The only leading additional slow derivative symbol is the longitudinal term
$-\theta_fLS^{-1}\mathcal A_0^*p_b$, whose coefficient is $O(Y/r)$. The slow-row correction has coefficient $O(Y^2/r^2)$. Thus the actual normal coefficient bounds are

$$
\boxed{
\|b_{\alpha j}(b,\cdot)\|_{\rm fast}\le Cr^{-3/2},
\qquad
\|\nabla_b b_{\alpha j}(b,\cdot)\|_{\rm fast}\le Cr^{-5/2}.
}
\tag{20}
$$

The derivative is covariant in the orthonormal normal frame. Differentiating its finite oscillator coefficients costs $r^{-1}$, as does differentiating the normalized vacuum or projection. The same estimates hold with each fixed finite oscillator norm needed for the displayed operations.

For the multiplier, the frozen charge on the covariant vacuum has size $C\kappa r^{-3/2}$. The slow vacuum derivative, normal connection, physical orbit spin, density, and quadratic-fast bracket each have size at most $Cr^{-1}$. The complete slow child potential is exactly retained and produces no complementary term. Therefore

$$
\boxed{
\|b_{\alpha0}(b,\cdot)\|_{\rm fast}
\le C\bigl(\kappa r^{-3/2}+r^{-1}\bigr).
}
\tag{21}
$$

In particular

$$
\|B_\alpha f\|
\le C\left(
\|r^{-3/2}\nabla_bf\|+
\|r^{-3/2}\kappa f\|+
\|r^{-1}f\|\right)
\le CR^{-1}\|f\|_{\mathcal V_K}.
\tag{22}
$$

The last inequality uses the full child estimate with weight $r^{-3}$, retaining its $r^{-2}\|f\|^2$ Yukawa contribution. Combined with (2), it also gives the rough full lift estimate $\|Q_{N,\alpha}Jf-JS_\alpha f\|\le CR^{-1}\|f\|_{\mathcal V_K}$.

## Adjoint extraction and domain

On the physical smooth core, the adjoint of (19) is $U_\alpha=J^*Q_{N,\alpha}(1-P)$. Integration by parts differentiates $b_{\alpha j}$ once. Equations (20)–(21) imply

$$
\boxed{
\|U_\alpha w\|
\le C\left(
\|r^{-3/2}\nabla_bw\|+
\|r^{-3/2}\kappa w\|+
\|r^{-1}w\|\right),
\quad w=(1-P)w.
}
\tag{23}
$$

There is no slow derivative of $b_{\alpha0}$ in this adjoint. For $w$, the derivative in (23) is the actual horizontal derivative $p_h=p_b-C_t^*p_y$ in the orthonormal normal trivialization. Replacing the coordinate derivative produced by integration by parts with $p_h$ moves the connection onto the fast coefficient bra; its finite oscillator moments and its extra $r^{-1}$ factor are covered by (20). Thus no unbounded normal-frame generator on $w$ is silently discarded.

The actual complementary gap and the physical Yukawa estimate control separate slow kinetic and child curvature norms on the complementary form domain. Equivalently, recover them with a $Cr\|w\|^2$ term from the actual form and absorb that term using the fast gap. On an annulus this yields

$$
\boxed{
\|U_\alpha w\|
\le C\left(R^{-3/2}\|w\|_{\mathcal V_Q}
+R^{-1}\|w\|\right).
}
\tag{24}
$$

Here $\mathcal V_Q=(1-P)\mathcal V$ is the actual complementary physical form space from [fixed-rank vacuum reduction](fixed-rank-vacuum-reduction.md). In particular, complementary bounds $\|w\|_{\mathcal V_Q}=O(R^{-1})$ and $\|w\|=O(R^{-3/2})$ give an extraction error $O(R^{-5/2})$. This is a consequence for a family satisfying those bounds, not an assertion that every complementary family has those rates.

The fixed even fast cutoff places $Jf$ strictly inside the actual fast boundary. Projection-domain preservation, compact physical core density, and (18), (22), (24) extend the identities and estimates to their indicated complete form domains. The coefficients are equivariant under the residual block group, physical rotations, and the graded equal-block exchange action, so the same estimates hold after imposing those physical restrictions. No independent spectator energy, slow angular label, or child eigenspace has been truncated.

The new cancellation is the explicit normal trace calculation (8)–(13), completed by the actual bracket, connection, and Berry inventory. It supplies the retained $5/2$ form-to-Hilbert rate and the adjoint extraction estimate at the physical operator. Extending these rates through a nonzero global distortion or assembling a weighted interacting source requires separate work.
