# SU(3) binary Dirichlet return kernel

Date: 2026-10-23. Batch: 085. This note estimates an actual high-energy resolvent component: the fast-complement return in the physical binary annular Hamiltonian. Its cancellation against the retained diagonal remains small in the energy-normalized complete child graph, including the first radial block whose input has zero trace at the inner Dirichlet interface. An energy-dependent boundary strip controls the genuine minimal-charge cokernel term. No child spectral window, angular cutoff or point-branch removal is used.

The research [entry](../ENTRY.md) was read fully. The numerical inputs are the [binary retained graph](su3-numerical-retained-graph.md), [retained cancellation](su3-numerical-retained-cancellation.md), and [actual compact charge collar](su3-numerical-compact-charge-lift.md). Their uncollapsed coefficient combination was recorded in [eigenfield mass residual](su3-eigenfield-mass-residual.md), equation (6); here it is used for arbitrary retained graph inputs, without an eigenfield equation. The exact form reduction is the [local Schur identity](threshold-local-schur-comparison.md). The new deductions concern the complex-energy kernel and its first Dirichlet row, and await independent review.

## Actual component

Put \(p=1+M\ge1\), and take

\[
R\ge\max\{2^{17},64p\},\qquad |z|\le2p.
\tag{1}
\]

Use the actual physical binary chart with \(r=|C|\), child tuple \(B\), normal coordinate \(Y\), and \(\varepsilon=2^{-12}\):

\[
\Omega_R=\{R<r<5R,\ |B|<\varepsilon r,\ |Y|<1\}.
\tag{2}
\]

Let \(D\) be the minimal physical charge on this domain. The corresponding Hamiltonian is the actual Dirichlet form realization \(H_R=D^*D\). Its coefficients, physical Gauss action, density and Clifford space are those of the original Hamiltonian; the artificial annular boundary is stated explicitly. Let \(J\) be the normalized physical fast embedding, \(P=JJ^*\), \(Q=1-P\), and use the charge blocks

\[
D=\begin{pmatrix}A&U\\ B_1&C_1\end{pmatrix},\qquad
A=S+\Delta,\qquad
S^2=H_2^{\rm phys}+T_C
\quad\text{on the retained form core}.
\tag{3}
\]

The geometric child cone in (2) is not a child spectral projection. Every child state and every angular or Clifford component on this local physical domain remains in (3). The subscripts distinguish the charge blocks \(B_1,C_1\) from the child and center coordinates. An unrestricted independent macro kinetic factor may be included, as in the numerical input, with the same estimates.

The projection preserves the minimal charge form domain. The complementary Hamiltonian form is therefore closed and has the actual associated self-adjoint operator

\[
L_0=C_1^*C_1+U^*U,
\qquad
L_0\ge R/4.
\tag{4}
\]

The notation in (4) denotes a form sum. It does not require the individual products to have a common operator domain. Define \(R_Q(z)=(L_0-z)^{-1}\), which exists throughout (1).

For a retained form vector \(f\), the literal mixed Hamiltonian column is the form functional

\[
b f=U^*Af+C_1^*B_1f,
\qquad
\langle g,bf\rangle
=\langle Ug,Af\rangle+\langle C_1g,B_1f\rangle.
\tag{5}
\]

The exact fast-complement return kernel and Schur form are

\[
\mathcal K_R(z)=b^*R_Q(z)b,
\qquad
\mathcal F_R(z)=A^*A+B_1^*B_1-z-\mathcal K_R(z).
\tag{6}
\]

These are actual components of the resolvent block equation for \(H_R\), rather than a fitted channel potential. The companion [complementary source reinjection](su3-complement-source-reinjection.md) estimates the same \(b^*R_Q(z)\) and \(\mathcal K_R'(z)\) on the full local source space.

## Result on the first row

Let \(\mathcal D_{P,R}\) denote the retained form domain induced by \(J\). On it use the complete energy-normalized norm

\[
\|f\|_p^2=\|f\|^2+p^{-1}\|Sf\|^2.
\tag{7}
\]

Let \(\mathcal X_{p,R}\) be the closed subspace whose inputs have \(r\le4R\), \(|B|\le\varepsilon r/2\), and zero Dirichlet trace at \(r=R\). There is no additional separation from that radial interface. The stated outer and conic padding is the same as the actual numerical collar. Smooth compact approximation in the charge graph defines the traces and the closure.

The new estimate is

\[
\boxed{
\|\mathcal F_R(z)-(S^*S-z)\|_{\mathcal X_{p,R}\to\mathcal X_{p,R}^*}
\le2^{122}\sqrt{p/R}\,R^{-2},
\qquad |z|\le2p.
}
\tag{8}
\]

The dual norm uses the unweighted physical pairing and (7). In particular (8) holds for arbitrarily high child or center energy inputs, penalized by that full graph; it does not first project the input to energy at most \(M\).

At an active local scale from the current complete capture radius, one may take \(R\ge2^{-60}R_\sharp(M)=2^{4770}p\). Then

\[
\boxed{
R^2\|\mathcal F_R(z)-(S^*S-z)\|_{p\to p^*}
\le2^{-2263}.
}
\tag{9}
\]

This is a bound for a concrete return kernel at the required high-energy scale. It does not by itself invert the global retained channel system or the compact-core matching map.

## Raw graph coefficient

For \(t=\|Sf\|\), \(n=\|f\|\), the numerical coefficient formulas give

\[
\begin{aligned}
\|B_1f\|&\le2^{14}(R^{-3/2}t+R^{-1}n),\\
\|\Delta f\|&\le2^{35}(R^{-3}t+R^{-5/2}n),\\
\|Ug\|&\le18000R^{-3/2}\|Dg\|,\qquad Qg=g.
\end{aligned}
\tag{10}
\]

These inequalities retain the full child curvature term through \(\|p_bf\|^2,\|\kappa f\|^2\le2t^2+Rn^2\). Consequently, throughout (1),

\[
\|B_1f\|\le2^{15}R^{-1}\|f\|_p,
\quad
\|\Delta f\|\le2^{36}R^{-5/2}\|f\|_p,
\quad
\|Af\|\le2\sqrt p\,\|f\|_p.
\tag{11}
\]

The first inequality can be sharpened to \(2^{14}R^{-1}\sqrt{1+p/R}\); the displayed constants suffice here. Both derivative slots of the later Schur form use (7). No estimate of the complete return operator in a plain retained Hilbert norm is inferred from (11).

## Complex near-isometry

The minimal \(C_1\) is closed and symmetric. The gap and the last line of (10) give, on its actual domain,

\[
\|C_1g\|^2
=\|Dg\|^2-\|Ug\|^2
\ge\tfrac12\|Dg\|^2
\ge R\|g\|^2/8.
\tag{12}
\]

Let

\[
G=(C_1^*C_1)^{-1},\quad
V=C_1G^{1/2},\quad
\Pi=\mathbf1_{\ker C_1^*},\quad
Z(z)=(UG^{1/2})^*(UG^{1/2})-zG.
\tag{13}
\]

These are operators on the complete complementary Hilbert space, with \(V\) taking values in the complementary output. No self-adjoint extension or surjectivity of \(C_1\) is chosen. Equations (10)--(12) give

\[
\|G\|\le8/R,\qquad
\|UG^{1/2}\|\le2^{15}R^{-3/2},\qquad
V^*V=1,\quad VV^*=1-\Pi,
\tag{14}
\]

and

\[
\|Z(z)\|\le2^{30}R^{-3}+8|z|/R<1/2.
\tag{15}
\]

The exact complementary inverse factors as a form inverse:

\[
R_Q(z)=G^{1/2}(1+Z(z))^{-1}G^{1/2}.
\tag{16}
\]

This proves the bounded actual kernel estimates

\[
\begin{aligned}
\|C_1R_Q(z)C_1^*-(1-\Pi)\|
&\le2^{31}R^{-3}+16|z|/R,\\
\|UR_Q(z)C_1^*\|,\ \|C_1R_Q(z)U^*\|
&\le2^{16}R^{-3/2},\\
\|UR_Q(z)U^*\|&\le2^{31}R^{-3}.
\end{aligned}
\tag{17}
\]

Each composition is defined through (16) and bounded adjoints, not a formal application of \(C_1^*\) to an arbitrary Hilbert vector. The estimates are uniform on the complex disk in (1). The term \(\Pi\) in the first line is real and must still be controlled for the first radial row.

## Energy-dependent boundary strip

Define

\[
d=(pR)^{-1/4},\qquad
\theta=p/R\le1/64.
\tag{18}
\]

Choose a real radial multiplier \(\chi\), one on \(R<r<R+d\), zero on \(r>R+2d\), with \(|\chi'|\le2/d\), and put \(f_{\rm near}=\chi f\), \(f_{\rm away}=(1-\chi)f\). The away support is separated from the boundary by \(d\). The cut is only a proof decomposition; it does not alter the physical exterior operator or its source list.

Zero trace at \(r=R\), radial Poincaré on a strip of width \(2d\), and \(\|\partial_rf\|\le\sqrt2\|Sf\|\) give

\[
\|f_{\rm near}\|\le6d\,t,
\qquad
\|Sf_{\rm near}\|,\ \|Sf_{\rm away}\|\le16t.
\tag{19}
\]

For the Poincaré estimate, the radial Jacobian is \(r^8\); its ratio across this strip is less than two at (1). The product rule uses the exact scalar symbol norm \(|\chi'|/\sqrt2\). The complete positive child form remains in \(t^2\), and the center radial kinetic form is bounded by it. This proves (19) without any child spatial or spectral localization estimate.

Equations (10) and (19) yield

\[
\begin{aligned}
\|B_1f_{\rm near}\|
&\le2^{18}\sqrt p(R^{-3/2}+dR^{-1})\|f\|_p,\\
\|B_1f_{\rm away}\|&\le2^{19}R^{-1}\|f\|_p.
\end{aligned}
\tag{20}
\]

The first term includes the derivative of the strip multiplier. That term would be missed by assigning small mass to the strip alone.

For the away source, modify only the three inner radial factors in the accepted compact-charge collar. They now lie between the boundary and \(r=R+d\), with successive widths at least \(d/8\). The fixed outer radial, child-cone and fast cutoffs are unchanged. Their products commute exactly with \(P\). The known physical gradients \(|\nabla_Xr|\le2\), \(|\nabla_X(|B|/r)|\le2/r\), \(|\nabla_X|Y||=1\) and the same scalar profiles give the sufficient common commutator bound

\[
\|[D,\xi_j]\|\le2^{10}/d,
\qquad j=0,1,2.
\tag{21}
\]

For example the new inner radial contribution is below \(16\pi/d\); the fast contribution is below sixteen, and the old conic and outer radial contributions are below sixteen at \(R\ge2^{17}\). Since \(d\le1\), all fit (21). Each later cutoff equals one on the preceding support and derivative support. All remain strictly inside every boundary.

The actual interior-domain identity for \(v\in\ker C_1^*\) is

\[
C_1(\xi_jv)=Q[D,\xi_j]v.
\tag{22}
\]

Use the conservative gap \(\|C_1w\|\ge\sqrt R\|w\|/4\), iterate through the three collars, and then use duality against the interior source \(B_1f_{\rm away}\). The result is

\[
\|\Pi B_1f_{\rm away}\|
\le\left(\frac{2^{12}}{\sqrt R\,d}\right)^3
\|B_1f_{\rm away}\|
=2^{36}\theta^{3/4}\|B_1f_{\rm away}\|.
\tag{23}
\]

The possible cokernel vector itself has not been assigned zero boundary trace. Only the explicit multipliers in (22) put it in the minimal domain. The full fast and child-cone boundaries are included in those multipliers.

Combine (20)--(23) and use the norm-one property of \(\Pi\) on the near term. Since \(pd^2=\sqrt{p/R}=\sqrt\theta\),

\[
\begin{aligned}
\|\Pi B_1f\|^2
&\le2\|B_1f_{\rm near}\|^2
+2\|\Pi B_1f_{\rm away}\|^2\\
&\le R^{-2}\left[2^{38}(\theta+\sqrt\theta)
+2^{111}\theta^{3/2}\right]\|f\|_p^2\\
&\boxed{\le2^{112}\sqrt{p/R}\,R^{-2}\|f\|_p^2.}
\end{aligned}
\tag{24}
\]

This is the actual first-row boundary kernel estimate. A strip independent of \(p\) would have left a factor \(p\) in its near-boundary mass cost. The scale in (18) balances that cost against the complementary-gap collar suppression. It retains all zero-trace boundary inputs in the complete child graph.

## Exact cancellation

Expand the literal return kernel in (6) through its two mixed columns. Subtract the free retained form \(S^*S-z\). The resulting exact expression is

\[
\begin{aligned}
\mathcal F_R(z)-(S^*S-z)
={}&A^*A-S^*S-A^*UR_Q(z)U^*A\\
&-A^*UR_Q(z)C_1^*B_1
-B_1^*C_1R_Q(z)U^*A\\
&+B_1^*\bigl(1-C_1R_Q(z)C_1^*\bigr)B_1.
\end{aligned}
\tag{25}
\]

For a vector with \(\|f\|_p=1\), the first term is bounded by \(2t\|\Delta f\|+\|\Delta f\|^2\). The next three terms are estimated by (11) and (17). In the final term retain the exact positive contribution \(\|\Pi B_1f\|^2\), and estimate only its remaining near-isometry error by the first line of (17). A sufficient sum for the non-cokernel terms is

\[
2^{75}\sqrt{p/R}\,R^{-2}.
\tag{26}
\]

Here are explicit unsummed upper terms, showing the powers rather than concealing them in an energy-dependent constant:

\[
\begin{gathered}
2^{38}\sqrt p\,R^{-5/2}+2^{72}R^{-5},\qquad
2^{33}pR^{-3},\qquad
2^{33}\sqrt p\,R^{-5/2},\\
2^{61}R^{-5}+2^{34}|z|R^{-3}.
\end{gathered}
\tag{27}
\]

Use \(|z|\le2p\), \(p/R\le1\), \(p\ge1\) to obtain (26). Adding (24) gives the quadratic bound with coefficient below \(2^{114}\). Complex polarization bounds the associated sesquilinear operator norm by twice its diagonal numerical-radius bound. The larger coefficient \(2^{122}\) in (8) therefore includes this factor and all stated roundings. Every term is on the same annular form domain; no comparison of independent annular minimizers occurs inside (25).

For compact retained sources on this domain, the exact block equation is

\[
\mathcal F_R(z)f=s_P-b^*R_Q(z)s_Q,
\qquad
g=R_Q(z)(s_Q-bf).
\tag{28}
\]

This displays where the companion source-reinjection bound enters the actual physical response. Equations (8), (24) and (28) keep the complete source column; none is deleted by an outgoing normalization.

## Limit of the advance

The current capture radius corresponds to \(R\asymp M\), or scaled radius \(\asymp h^{-1}\). Equations (8)--(9) now control the actual binary fast Schur kernel at that scale, including its first zero-trace radial row and arbitrary high child-energy graph inputs. The companion source note controls direct reinjection and the kernel's complex-energy variation without a child threshold-spacing denominator. These are concrete components of a full upper estimate.

The complete exterior is still not the annular domain (2). A global outgoing inverse requires compatible nonlocal interactions between annuli and between binary and regular rows, together with their actual conic-interface source terms. The retained complete child cone is not identified with an unrestricted tensor-product resolvent by assertion. Finally the compact-core matching inverse must control point branches; its invertibility is not implied by small fast-complement return. None of these global inverses is claimed here.

The result thus estimates an actual return kernel and a previously exposed boundary contribution. It is neither another conditional exclusion criterion nor a proof of the full high-energy upper bound.
