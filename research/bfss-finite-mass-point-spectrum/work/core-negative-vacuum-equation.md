# The actual vacuum equation for the mean response

## Result

The moving-vacuum connection retained in the [angular-amplitude theorem](core-negative-angular-amplitude.md) has the stronger bound $O(h)$. A finite CAR contraction proves this on the entire unselected Fock factor; no coordinate-dimension sum is discarded.

There is also a genuine equation for the complete actual response. Let $\psi=t_0$ be the accepted actual vacuum representative and put

$$
Q_\alpha^0=P_0Q_\alpha P_0,
\qquad B^0=P_0(\Phi+2U)P_0.
$$

Then

$$
\boxed{
k_\alpha=\frac1h[Q_\alpha^0,B^0]\psi+o_{L^2}(1),
\qquad
\mathfrak E_h
=\frac1{16h^2}\sum_\alpha
\|\kappa[Q_\alpha^0,B^0]\psi\|^2+o(1).
}
\tag{1}
$$

The terms leaving the vacuum in this compression tend to zero in norm, with their force coefficients explicitly retained. Equation (1) is an identity for the original observed packet in its native realization, not a frozen principal-symbol comparison.

The full one-occupation charge equation reduces exactly to a radial trace and a $120$-component antisymmetric angular equation. Its $135$ symmetric trace-free entries vanish by the physical superalgebra and gauge invariance. A positive form with its complete $H_F^{-1}$ weight controls these equations on the actual vacuum vector. It also supplies a radial profile that lies exactly in the moving vacuum.

These results give new actual equations and norm bounds, but do not prove that the commutator norm in (1) tends to zero. That remaining estimate is equivalent to disappearance of the mean angular response and of the whole excess. The sixty-sixth-batch derivations below are pending independent review.

## Actual interface

Use the notation and accepted actual input of the angular-amplitude theorem. In particular

$$
\begin{gathered}
d=N^2-1,\quad h=d^{-1},\quad s=\sqrt{d/N},\quad
\delta=hs,\quad \mathsf A=L/h,\quad S_\alpha=Q_\alpha/\sqrt h,\\
t=gu,\quad u\in\operatorname{Ran}\mathbf1_{[0,\varepsilon]}(L),
\quad\|u\|=1,\quad\varepsilon\le C_0h^{5/3},\\
\psi=t_0=P_0\varphi t,\quad
\|t-\psi\|_{\mathcal H_{\mathsf A}}=o(1),\quad
q_{\mathsf A}[t]+q_{\mathsf A}[\psi]=o(1),\\
\|k_\alpha\|\le C,\quad
\|k_\alpha\|_{\mathcal H_{\mathsf A}'}\to0,\quad
k_\alpha-P_0\zeta k_\alpha=o_{L^2}(1),\\
\nu=\nu_o=\sqrt{2U},\quad \nu_d=\nu/x,\quad\kappa=\nu_d^{-1},\quad
U_i=E_y e_i^{\rm ext}/x,\quad V_i=B_y e_i^{\rm ext}/\nu,\\
e_i=c(U_i),\quad P_i=\nu c(V_i),\quad R_i=xe_i,\quad
W_i=c(E(\nabla U)e_i^{\rm ext}),\\
a_i=e_i-iP_i/\nu,\quad
M_{ij}=\langle U_i,V_j\rangle,\quad H=H_F=I+iM,\quad
\beta_i=\tfrac12\sum_l(H^{-1/2})_{il}a_l.
\end{gathered}
\tag{2}
$$

The original global physical Hamiltonian or its native full Dirichlet realization is retained. The compact observations and buffers lie in a fixed balanced positive-potential annulus, with $s\|\mathcal A_y\|\le C$, $x,\nu$ bounded above and below and $H\ge cI$ for fixed $0<c\le1$. The scalar cutoffs have first derivatives bounded by $Cs$; $\varphi$ and the vacuum are angular. All localized vacuum and canonical multipliers are uniformly bounded on the native form space and its dual. The fixed-frame bounds used below are

$$
\|DB_i\|_{\rm op}+\|Dz_i\|_{\rm op}\le C,
\qquad \beta_i=c(z_i),
\qquad \|\nabla U\|+\|\operatorname{Hess}U\|_{\rm op}\le C.
\tag{3}
$$

The complete physical operator is

$$
K_\alpha^\perp=K_\alpha+iaR_\alpha
=-h\sum_j C_{\alpha j}\partial_j-iW_\alpha+iaR_\alpha,
\quad C_{\alpha j}=c(DB_\alpha e_j),\quad a=3\nu_d^2,
\quad K_\alpha=[Q_\alpha,\Phi+2U]/h.
\tag{4}
$$

Here $j$ is a coordinate index and $e_j$ in a derivative denotes a coordinate basis vector. The physical Gauss cancellation used to obtain (4) is part of the accepted full identity.

## A finite contraction of the connection

Let $\pi_\perp$ be the unselected one-particle projection. For a Clifford-linear coefficient row $C_j=c(L e_j)$ with $\|L\|_{\rm op}\le C$, put

$$
v_{ij}^*=\{C_j,\beta_i^*\},\qquad |v_i^*|\le C.
$$

Its exact left-vacuum decomposition is

$$
P_0C_j=P_0c(\pi_\perp L e_j)
+\sum_i v_{ij}^*P_0\beta_i.
\tag{5}
$$

Differentiate $\beta_iP_0=0$. Since an unselected Clifford multiplier commutes with the even projection $P_0$, and $P_0(\partial_jP_0)P_0=0$, equation (5) gives

$$
\begin{aligned}
P_0\beta_i(\partial_jP_0)P_0
&=-P_0(\partial_j\beta_i)P_0
=-c(\pi_\perp Dz_i e_j)P_0,\\
-h\sum_jP_0C_j(\partial_jP_0)P_0
&=h\sum_{i=1}^{16}c(\pi_\perp Dz_i[v_i^*])P_0.
\end{aligned}
\tag{6}
$$

There are only sixteen contractions in the last line, and every contracted vector is bounded by (3). Applying it first to $L=DB_\alpha$ and then to the constant charge coefficient $E_\alpha$ proves

$$
\boxed{
\|\Gamma_\alpha\|+\|\Gamma_\alpha^Q\|\le Ch,
\quad
\Gamma_\alpha=-h\sum_jP_0C_{\alpha j}(\partial_jP_0)P_0,
\quad
\Gamma_\alpha^Q=-ih\sum_jP_0c(E_j e_\alpha^{\rm ext})(\partial_jP_0)P_0.
}
\tag{7}
$$

Thus, with $\nabla_j^0=P_0\partial_jP_0$ on vacuum sections,

$$
\begin{aligned}
Q_\alpha^0\psi
&=-ih\sum_jc(\pi_\perp E_j e_\alpha^{\rm ext})\nabla_j^0\psi
+\Gamma_\alpha^Q\psi,\\
P_0K_\alpha^\perp\psi
&=-h\sum_jc(\pi_\perp DB_\alpha e_j)\nabla_j^0\psi
-i c(\pi_\perp E(\nabla U)e_\alpha^{\rm ext})\psi
+\Gamma_\alpha\psi.
\end{aligned}
\tag{8}
$$

The force remains in (8). The improvement over the previously retained connection is the complete finite contraction (6), not the deletion of a moving-frame term.

## The off-vacuum constraint block

Define

$$
\mathcal R=\frac{(1-P_0)\Phi P_0}{h}.
\tag{9}
$$

Its force dependence can be reconstructed exactly. The accepted coefficient identities $\mathcal A_yE_y=-2b_y$ and $\mathcal A_yb_y=E(\nabla v)$, with $B_y=sb_y$ and $U=s^2v$, give

$$
s\mathcal A_yU_l=-2\nu_dV_l,
\qquad
s\mathcal A_yV_l=E(\nabla U)e_l^{\rm ext}/\nu.
\tag{10}
$$

The second identity is also the one used in the complete force source of the [source-bootstrap theorem](core-diffuse-source-bootstrap.md). The Clifford commutator with $\Phi=\delta\mathcal J(\mathcal A_y)$ now gives

$$
\begin{aligned}
F_i:=is\,c(\mathcal A_yz_i)
&=\sum_l(H^{-1/2})_{il}
\left(\frac{W_l}{2\nu}-i\nu_dc(V_l)\right),\\
\beta_i\Phi P_0/h&=F_iP_0,
\qquad f_{ji}:=\{\beta_j,F_i\}.
\end{aligned}
\tag{11}
$$

The $f_{ji}$ are scalars with bounded full first derivatives, by (3) and the fixed-gap canonicalization bounds. Since $\Phi$ is Clifford quadratic, it creates at most two selected occupations from the vacuum. Reconstruction of those two occupations yields

$$
\boxed{
\mathcal R
=\sum_i\beta_i^*P_0F_iP_0
+\sum_{i<j}\beta_i^*\beta_j^*f_{ji}P_0.
}
\tag{12}
$$

For example, applying $\beta_j\beta_i$ to the second term gives $f_{ji}P_0$, while applying $P_0\beta_i$ to the first gives $P_0F_iP_0$. This fixes the ordering and sign. The remaining fermion factor is unrestricted.

The accepted force multiplier estimate, already obtained in the [second-source theorem](core-diffuse-second-source.md), is
$\|W_l f\|_{\mathcal H_{\mathsf A}}\le Ch^{-1/8}\|f\|_{\mathcal H_{\mathsf A}}$.
Together with (12), it gives

$$
\boxed{
\|\mathcal R\|+\|\mathcal R^*\|\le C,
\qquad
\|\mathcal R\|_{\mathcal H_{\mathsf A}\to\mathcal H_{\mathsf A}}
+\|\mathcal R^*\|_{\mathcal H_{\mathsf A}\to\mathcal H_{\mathsf A}}
\le Ch^{-1/8}.
}
\tag{13}
$$

The adjoint form estimate follows from the explicit adjoint of (12), which has factors $F_i^*$, $P_0$, $\beta_i$ and $\overline{f_{ji}}$. It is not inferred from an $L^2$ adjoint bound. Buffered extensions use the scalar charge product rule; no second derivative of the actual observation is needed.

## The actual compressed commutator

On compact physical vacuum form vectors, the exact block decomposition of $K_\alpha=[Q_\alpha,B]/h$ is

$$
P_0K_\alpha\psi
=\frac1h[Q_\alpha^0,B^0]\psi
+P_0Q_\alpha\mathcal R\psi-\mathcal R^*Q_\alpha\psi,
\qquad B=\Phi+2U.
\tag{14}
$$

Both terms leaving the vacuum are now controlled on the actual vector:

$$
\|Q_\alpha\mathcal R\psi\|\le Ch^{3/8},
\qquad
\|\mathcal R^*Q_\alpha\psi\|=o(\sqrt h).
\tag{15}
$$

The first estimate is (13) and $Q_\alpha=\sqrt h S_\alpha$; the second uses the bounded $L^2$ multiplier and $q_{\mathsf A}[\psi]=o(1)$. Since $P_0R_\alpha P_0=0$, the added position term in $K_\alpha^\perp$ has zero vacuum compression. The accepted $K_\alpha^\perp:\mathcal H_{\mathsf A}\to L^2$ bound and actual vacuum concentration then prove the first identity in (1).

In particular the complete mean equation is

$$
\boxed{
\overline X
=-\frac{i\kappa}{16h}\sum_\alpha
e_\alpha[Q_\alpha^0,B^0]\psi+o_{L^2}(1).
}
\tag{16}
$$

The second identity in (1) follows from the accepted weighted real raw Gram. The force, Gauss condition and moving projection are retained in $Q^0$ and $B^0$; their cross blocks have been estimated, not set to zero. These are native form expressions. No new self-adjoint Dirichlet supercharge or preservation of the original spectral window is asserted.

## The full one-occupation equation

Define the matrix of actual vacuum operators

$$
u_{i\alpha}=P_0\{a_i,Q_\alpha\}P_0
=P_0a_iQ_\alpha P_0.
\tag{17}
$$

This last equality uses the exact vacuum condition. With $\kappa_{j\alpha}=c(E_j e_\alpha^{\rm ext})$, $p_i=P_i/\nu$ and $g_\nu=\nabla\log\nu$, the product rule before compression is

$$
\{Q_\alpha,a_i\}
=x^{-1}\{Q_\alpha,R_i\}
-i\nu^{-1}\{Q_\alpha,P_i\}
+\frac{ih}{x}e_\alpha e_i
+h\,c(E(g_\nu)e_\alpha^{\rm ext})p_i.
\tag{18}
$$

The physical symmetric superalgebra is

$$
\{Q_{(\alpha},R_{i)}\}=-2i\delta_{i\alpha}\mathscr D,
\qquad
\{Q_{(\alpha},P_{i)}\}=2\delta_{i\alpha}B,
\qquad
\mathscr D=h(y\cdot\nabla+9d/2).
\tag{19}
$$

Here parentheses denote the average over the two external labels. The identities hold on the compact physical core with the full Gauss relation, then as the corresponding local form expressions. They are not imposed on unconstrained coordinate components.

Inside the vacuum, $p_iP_0=-ie_iP_0$ and
$P_0c(E(g_\nu)e_\alpha^{\rm ext})e_iP_0
=(U_i+iV_i)\cdot E(g_\nu)e_\alpha^{\rm ext}\,P_0$.
Homogeneity gives $n\cdot g_\nu=2/x$. The symmetric part of $U^{\mathsf T}E(g_\nu)$ is therefore $2I/x$. The symmetric part of $V^{\mathsf T}E(g_\nu)$ vanishes: the relevant gamma-vector term is proportional to the gauge derivative $\sum_j[y_j,(g_\nu)_j]=0$, while its gamma-three part is antisymmetric. Substituting these complete terms into (18) proves

$$
\boxed{
u_{(i\alpha)}
=-\frac{2i}{x}\delta_{i\alpha}
P_0\left(\mathscr D+\frac B{\nu_d}+\frac h2\right)P_0.
}
\tag{20}
$$

The $h/2$ sign includes both derivatives of $x^{-1}$ and $\nu^{-1}$. In particular all $135$ symmetric trace-free entries are exactly zero. These are entries of the one-occupation equation $u$, distinct from the $135$ angular commutator responses $X$.

For completeness, the surviving antisymmetric matrix can be written explicitly. Define

$$
\begin{gathered}
r_{i\alpha,j}
=\tfrac12\bigl(E_y e_i^{\rm ext}\cdot E_j e_\alpha^{\rm ext}
-E_y e_\alpha^{\rm ext}\cdot E_j e_i^{\rm ext}\bigr),\\
b_{i\alpha,j}
=\tfrac12\bigl(B_i\cdot E_j e_\alpha^{\rm ext}
-B_\alpha\cdot E_j e_i^{\rm ext}\bigr),\\
C^R_{i\alpha}=\sum_j\kappa_{j\alpha}\kappa_{ji},
\qquad
C^B_{i\alpha}=\sum_j\kappa_{j\alpha}c(DB_i e_j),
\qquad \mathcal A_{i\alpha}^{0}=u_{[i\alpha]}.
\end{gathered}
$$

Square brackets average the difference of the external labels. The complete expression is

$$
\begin{aligned}
\mathcal A_{i\alpha}^{0}
={}&-\frac{2ih}{x}\sum_jr_{i\alpha,j}\nabla_j^0
-\frac{2h}{\nu}\sum_jb_{i\alpha,j}\nabla_j^0
-\frac{ih}{x}P_0C^R_{[i\alpha]}P_0
-\frac h\nu P_0C^B_{[i\alpha]}P_0\\
&+\left[
\left(2\nu+\frac h x\right)M_{i\alpha}
-ih\bigl(U^{\mathsf T}E(g_\nu)\bigr)_{[i\alpha]}
+h\bigl(V^{\mathsf T}E(g_\nu)\bigr)_{i\alpha}
\right]P_0.
\end{aligned}
\tag{21}
$$

This matrix has $120$ independent entries. Its gamma-two and gamma-three sectors have dimensions $36$ and $84$. In particular its Berry terms in the first line are retained as operators on the complete remaining Fock factor. The smallness of the projected connections in (7) does not permit deleting these different, even connection terms.

## A positive actual vacuum form

The canonical one-occupation reconstruction gives the exact identity

$$
\|\Pi_1Q_\alpha\psi\|^2
=\frac14\langle u_{\cdot\alpha}\psi,
H^{-1}u_{\cdot\alpha}\psi\rangle.
$$

The accepted uniform estimate $\|\Pi_{\ge2}Q_\alpha\psi\|\le Ch\|\psi\|$ therefore yields the actual positive form

$$
\boxed{
q_L[\psi]
=\frac1{16}\sum_\alpha\|Q_\alpha^0\psi\|^2
+\frac1{64}\sum_\alpha
\langle u_{\cdot\alpha}\psi,H^{-1}u_{\cdot\alpha}\psi\rangle
+\mathcal R_h[\psi],
\qquad
0\le\mathcal R_h[\psi]\le Ch^2\|\psi\|^2.
}
\tag{22}
$$

It holds for every compact physical vacuum form vector on the fixed patch, not only the actual packet. At fixed rank it follows on the smooth core and passes by closure through the local ordinary first-derivative bounds. Thus the positive form defined by its first two terms has the same vacuum form domain as the compression of $L$, with bounded nonnegative difference at most $Ch^2$. Dividing by $h$ makes that difference at most $Ch$ at the native scale.

Write $\mathcal T=P_0(\mathscr D+B/\nu_d+h/2)P_0$. The unweighted matrix identity from (20)--(21) is

$$
\sum_{i,\alpha}\|u_{i\alpha}\psi\|^2
=64\|x^{-1}\mathcal T\psi\|^2
+\sum_{i,\alpha}\|\mathcal A_{i\alpha}^{0}\psi\|^2.
\tag{23}
$$

Since $cI\le H\le(2-c)I$, equations (22)--(23) give, in particular,

$$
q_L[\psi]\ge
\frac1{16}\sum_\alpha\|Q_\alpha^0\psi\|^2
+\frac1{2-c}\|x^{-1}\mathcal T\psi\|^2
+\frac1{64(2-c)}\sum_{i,\alpha}
\|\mathcal A_{i\alpha}^{0}\psi\|^2.
\tag{24}
$$

There is a corresponding upper comparison with $c^{-1}$ and the remainder in (22). The full weighted form (22) still contains trace/antisymmetric cross terms when $H^{-1}$ is not scalar; (24) bounds them through positivity and does not discard them.

Applied to the actual $\psi=t_0$, this gives the simultaneous actual constraints

$$
\|Q_\alpha^0\psi\|=o(\sqrt h),
\qquad
\|\mathcal T\psi\|=o(\sqrt h),
\qquad
\|\mathcal A_{i\alpha}^{0}\psi\|=o(\sqrt h).
\tag{25}
$$

Thus the complete radial and $120$ angular equations hold in norm. Their lower-order terms, including the even Berry operators and the physical Gauss condition, are part of these equations.

## An exact-vacuum radial profile

The vacuum is angular: $U_i,V_i,H,P_0$ have degree zero in $y$. Since $P_0e_\alpha P_0=P_0P_\alpha P_0=0$, the compressed charge has no radial derivative or potential term. In logarithmic radial half-density coordinates $r=\log x$, it has the exact form

$$
Q_\alpha^0=\frac h x\mathcal D_\alpha^0,
\qquad
B^0=x f^0+x^4\eta^2,
\qquad
f^0=P_0(\Phi/x)P_0,
\quad \eta=\nu/x^2.
\tag{26}
$$

Here $\mathcal D_\alpha^0$ is an angular first-order covariant operator on the vacuum bundle; (26) includes its connection. It is not assigned a new self-adjoint realization. Define the angular self-adjoint multiplier $q^0=f^0/\eta$ on that bundle and $\rho=e^{3r}$. The trace equation in (25) becomes

$$
\left\|\left(h\partial_r+q^0+\eta\rho+\frac h2\right)\widehat\psi\right\|
=o(\sqrt h).
\tag{27}
$$

The radial argument of the scaled-defect theorem applies directly on this vacuum bundle. Choose a fixed compact negative interval covering the balanced radial support with a fixed buffer, and clamp $q^0+h/2$ to a negative multiplier $p_h\in[-M,-m]$. The bad angular spectral mass is $o(\sqrt h)$ by the radial factorization. The normalized kernel at a spectral value $\lambda$ is

$$
g_{\lambda,\eta}(r)
=\left(\frac{3b^{a_\lambda}}{\Gamma(a_\lambda)}\right)^{1/2}
\rho^{a_\lambda/2}e^{-b\rho/2},
\qquad a_\lambda=-\frac{2\lambda}{3h},\quad b=\frac{2\eta}{3h}.
\tag{28}
$$

Let $T_0$ denote this functional-calculus isometry and $P_{\rm rad}^0=T_0T_0^*$. Both preserve the exact vacuum. The gap
$A_{p_h}A_{p_h}^*\ge3mh$, where $A_{p_h}=h\partial_r+p_h+\eta\rho$, gives

$$
\widehat\psi=T_0\xi+\epsilon_h,
\qquad \|\epsilon_h\|=o(1),
\qquad
\|h\partial_r\epsilon_h\|
+\|(p_h+\eta\rho)\epsilon_h\|=o(\sqrt h).
\tag{29}
$$

A fixed outer radial cutoff gives a representative inside the original native annulus. This comparison gives no angular form bound for $T_0\xi$ and no native form-small error. In particular it cannot be inserted into the unbounded commutator in (1) using only norm closeness.

Equations (26) also make the actual angular content of that commutator explicit:

$$
\frac1h[Q_\alpha^0,B^0]
=[\mathcal D_\alpha^0,f^0]
+\rho[\mathcal D_\alpha^0,\eta^2].
\tag{30}
$$

This equation keeps the full angular matrix commutator and the force-dependent scalar derivative. It is an identity on actual compact vacuum sections, with the norm interpretation supplied by (14)--(15).

## Mean reconstruction and the remaining estimate

The mean equation also recovers the complete vacuum raw tuple. Put $b_\alpha=\kappa P_0\zeta k_\alpha$. The accepted coupling gives
$\overline X=-i\sum_\alpha e_\alpha b_\alpha/16+o(1)$.
Using $a_i e_\alpha P_0=2H_{i\alpha}P_0$ gives

$$
\boxed{
a_i\overline X=-\frac i8\sum_\alpha H_{i\alpha}b_\alpha+o(1),
\qquad
b_i=8i\sum_j(H^{-1})_{ij}a_j\overline X+o(1).
}
\tag{31}
$$

The reconstruction multipliers are uniformly bounded on the native form space and its dual. Thus fixed-$\mathsf A$ norm tightness of the mean is equivalent to that of the actual raw tuple. To justify the tightness transfer, split a tight input at a fixed finite energy and use the multiplier's native form bound on its lower part; its high part is small in norm. The reverse transfer follows from the forward mean formula. Since both mean and raw tuple already tend to zero in the native form dual, either such tightness statement would force their norms to vanish. No division by a potentially vanishing observation norm is used.

After (1), (20)--(25) and (29), the unresolved estimate is precisely

$$
\boxed{
\frac1{h^2}\sum_\alpha
\|\kappa[Q_\alpha^0,B^0]\psi\|^2\longrightarrow0,
}
\tag{32}
$$

or equivalently fixed-$\mathsf A$ tightness of the mean or the raw tuple. The small charge equations in (25) and the radial comparison in (29) do not by themselves control this derivative of the constraint. A frozen-symbol bound omits the covariant curvature; a substitution of $T_0\xi$ into (30) requires angular control not supplied by (29).

There is also a specific source-domain pitfall. The projected vector $d_0=P_0\varphi d_h$ is norm-small and native-form bounded, but projecting the accepted identity $k_\alpha=S_\alpha d_h+o(1)$ leaves the current $P_0S_\alpha(1-P_0)\varphi d_h$. It has not been proved small. The commutator equation (14) avoids deleting that current, and no equation $k_\alpha=S_\alpha^0d_0+o(1)$ is asserted.

The new finite connection bound, controlled off-vacuum block, positive radial/antisymmetric system and exact-vacuum profile narrow the actual equation. They do not establish (32), a strict spectral gap, or disappearance of the original finite-mass point spectrum.

## Provenance

The new derivations are the finite connection contraction (5)--(8), force-dependent finite CAR block and actual compressed commutator (9)--(16), complete one-occupation equation and positive form (17)--(25), its vacuum radial realization (26)--(30), and mean reconstruction (31). The two existing helpers supplied the finite CAR and spin-matrix calculations, then froze. The original observations, all fermion modes, full physical Gauss relation and native realization were retained. Accepted prior proofs were used as inputs without independent re-audit. No external source, search snippet, download, numerical research calculation, other research unit, local or linked partner derivation, additional helper, old-note edit, index edit, git action or forum action was used.

## Sixty-seventh-batch continuation

The [sixty-seventh-batch vacuum coercivity calculation](core-vacuum-commutator-coercivity.md) resolves the full CAR cross term by exact square completion, producing a positive angular operator. It also proves native form concentration of the actual radial derivative. Strong decay of the remaining compressed commutator is still open.
