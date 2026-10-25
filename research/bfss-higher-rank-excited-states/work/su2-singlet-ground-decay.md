# SU(2) singlet ground decay

Date: 2026-10-25. Batch: 101. The [entry](../ENTRY.md) was read fully. Every actual SU(2) ground vector has spatial moments of order strictly below nine. The proof uses its accepted rotational singlet property, the exact physical scalar-channel reduction and its complete fast inverse. It does not infer physical decay from a formal radial ansatz.

Write \(H=H_2\), \(\rho=\langle X\rangle\), and \(\Pi_0=\mathbf1_{\{0\}}(H)\). Then

\[
\boxed{
\rho^s\Pi_0:L^2\longrightarrow L^2
\quad\text{is bounded for every }s<\frac92.
}
\tag{1}
\]

Equivalently, each ground vector has \(\int\rho^p|\psi|^2<\infty\) for \(0\le p<9\). Its charge graph has the same weight range. Tensoring with the finite binary center Clifford module preserves all these estimates; the singlet restriction below concerns the child rotation action. No endpoint \(p=9\), nonzero leading asymptotic coefficient, ground-state existence or uniqueness is asserted here. The new deduction awaits independent review.

## Accepted physical input

The [supplied threshold manuscript, Proposition prop:singlet-parity](../input/openai/threshold-bound-state/sections/02-algebra.tex) proves that every physical undeformed kernel vector is Spin(9)-invariant and even. Its cutoff proof assumes neither a spatial moment nor finite kernel dimension. This input has the authority fixed by [the input description](../input/README.md).

The actual exterior construction is [SU(2) zero resolvent](su2-zero-resolvent.md). Choose its single invariant proper radius \(r_{\rm ext}\asymp\rho\), equal to the slow radius \(r=|y|\) on the whole compact fast-section support, and one sufficiently large fixed exterior

\[
\Omega_R=\{r_{\rm ext}>R\},\qquad
P=JJ^*,\quad Q=1-P,\quad L_Q\ge c r_{\rm ext},\quad
R_Q=L_Q^{-1}.
\tag{2}
\]

Here \(J\) is the actual normalized scalar fast embedding, with physical density, Clifford frame, compact fast cutoff and Weyl equivariance. The projection and full complementary minimal-form compression are those of the cited construction. No independent inverse is chosen on each annulus. The geometry and cutoffs can be chosen Spin(9)-equivariantly.

Use the slow exterior spaces

\[
X_q=H^1_{q,0}(\{r>R\}),\qquad
Y_q=(X_{-q})^*.
\]

They retain the entire finite neutral Clifford fiber and physical Weyl restriction. For every prescribed fixed range of weights the same actual zero-energy Schur family and coupling satisfy

\[
\begin{aligned}
F(0)&=K_D+V(0),\qquad K_D=-\tfrac12\Delta_D,\\
V(0)&:X_q\longrightarrow Y_{q+5/2},\\
\|r^{q+1}R_QMf\|_{\mathcal E}
+\|r^{q+3/2}R_QMf\|
&\le C_q\|f\|_{X_q}.
\end{aligned}
\tag{3}
\]

The weighted complementary graph \(\mathcal E\) is the inherited physical charge-form graph. The zero-resolvent note proves (3), its global collar extension, and the full reconstruction. In particular a compact physical source gives an effective slow source with an exponentially decreasing nonlocal collar tail and hence every fixed source weight. These are properties of the actual off-diagonal Hamiltonian map \(M\) and full \(R_Q\).

## Singlet angular space

The accepted neutral fiber is

\[
\mathcal F_{16}=44\oplus84\oplus128
=V_{(2,0,0,0)}
\oplus V_{(1,1,1,0)}
\oplus V_{(3/2,1/2,1/2,1/2)}.
\tag{4}
\]

This decomposition is recorded in [the SU(2) fermion calculation](su2-fermion-constant.md#casimir-and-two-plane-support). The occurrence of the physical singlet through the even \(44\) and degree-two harmonic is already used in [the low-row threshold argument](su3-low-row-threshold.md#physical-representation-and-operator-bridge). No character calculation is repeated.

The scalar harmonics on \(S^8\) have types \(V_{(\ell,0,0,0)}\). Thus a total Spin(9) singlet in the complete slow space belongs exactly to the contraction of \(\ell=2\) with \(44\); neither \(84\) nor \(128\) contributes. On this subspace,

\[
-\Delta_{S^8}=2(2+7)=18.
\tag{5}
\]

The fast embedding is an exact equivariant map. Therefore it is the total physical singlet property, before any reduction, that puts its extracted coefficient in (5). The complementary field is not assigned this slow angular label or discarded.

## Stronger free zero map

Let \(X_q^{\rm s}\) and \(Y_q^{\rm s}\) denote the total singlet restrictions. Define the derivative-shifted spaces

\[
Z_q^{\rm s}
=\{f:r^qf,\ r^{q+1}\nabla f\in L^2,\ \operatorname{tr}_{r=R}f=0\}^{\rm s},
\qquad
W_{q+2}^{\rm s}=(Z_{-q-2}^{\rm s})^*.
\tag{6}
\]

The full radial kinetic term and (5) give the improved Hardy inequality

\[
\|\nabla v\|^2
\ge\left(\frac{49}{4}+18\right)\|r^{-1}v\|^2
=\frac{121}{4}\|r^{-1}v\|^2.
\tag{7}
\]

For example the radial term follows by completing \(\int|\partial_rv+(7/2)r^{-1}v|^2r^8\,dr\); the inner boundary vanishes by zero trace. The angular term is exactly \(18\|r^{-1}v\|^2\). This is the free singlet form constant \(121/8\) for \(K_D\).

The weighted construction in [the zero free resolvent](su2-zero-free-resolvent.md#zero-green-bound) now has a larger interval. Set \(a=q+1\), \(f=r^{-a}v\), and test against \(r^ah\). Its form is

\[
b_a(v,h)=\frac12\int
\left(\nabla v-a\frac{y}{r^2}v\right)\cdot
\left(\nabla\bar h+a\frac{y}{r^2}\bar h\right)\,dy,
\qquad
\Re b_a(v,v)
=\frac12\left(\|\nabla v\|^2-a^2\|v/r\|^2\right).
\tag{8}
\]

Radial weights preserve the singlet subspace. By (7), this form is coercive for \(|a|<11/2\). Lax–Milgram therefore gives

\[
\boxed{
K_D:Z_q^{\rm s}\xrightarrow{\sim}W_{q+2}^{\rm s},
\qquad
G_D^{\rm s}(0):Y_{q+2}^{\rm s}\longrightarrow Z_q^{\rm s}
\hookrightarrow X_q^{\rm s},
\quad -\frac{13}{2}<q<\frac92.
}
\tag{9}
\]

The constants are uniform in \(R\ge1\) at each fixed interior weight. To pass from \(Y\) to \(W\), write a source as \(f_0+\operatorname{div}f_1\). Its pairing with \(r^ah\) is bounded by a constant times
\[
\left(\|r^{q+2}f_0\|+R^{-1}\|r^{q+2}f_1\|\right)\|\nabla h\|,
\]
using \(\|h/r\|\le2\|\nabla h\|/11\). This proves the stated ordinary-source placement without declaring \(K_D\) bounded from all of \(X_q\) to \(Y_{q+2}\).

Uniqueness also holds if a homogeneous zero solution is initially only in \(X_q^{\rm s}\). Weighted Caccioppoli with truncated test weight \(r^{2q+2}\) places it in \(Z_q^{\rm s}\), after which (8) gives zero. Hence the inverses at different weights agree whenever their source and solution spaces overlap.

For orientation, the subordinate free branch is \(r^{-9}\), so its radial norm density is \(r^{-10}\). This explains the upper endpoint in (9), but is not used as an asymptotic assertion for an interacting ground state.

## Actual ground equation

Let \(\psi\in\ker H\). Choose a fixed smooth invariant \(\chi(r_{\rm ext})\), zero on a neighborhood of the boundary of \(\Omega_R\) and one outside a larger fixed radius. Then

\[
u=\chi\psi,\qquad
Hu=s=[H,\chi]\psi,\qquad
f=J^*u,\quad g=Qu.
\tag{10}
\]

Local elliptic regularity makes \(s\) a compactly supported physical \(L^2\) source. Properness of \(r_{\rm ext}\) is essential here: its fixed transition collar is a bounded set in the full physical coordinate space, not merely in a selected slow variable. The vector \(u\) has the actual zero trace near the auxiliary boundary.

The exact block equation and its complete reconstruction are

\[
\boxed{
(K_D+V(0))f=j,\qquad
j=J^*s-M^*R_QQs,\qquad
g=R_QQs-R_QMf.
}
\tag{11}
\]

All maps in (11) are those in (2)–(3). The effective source \(j\) has every fixed \(Y_t\) weight: its direct part has compact slow support, and the second part is the physical gapped collar response with its nonlocal tail retained. Moreover \(j\) and \(f\) are total slow singlets because every factor commutes with the total rotation action.

Initially \(f\in X_0^{\rm s}\). This follows either from the full exterior first-graph extraction or from the annular bound in [ground-smooth geometric correction](su2-ground-smooth-geometric-correction.md#annular-charge-estimate), equations (4)–(5), applied to the charge-domain vector \(u\). Its bounded-overlap sum controls \(\nabla f\) by the full charge and mass norm. This initial step needs no improved ground moment.

Equation (9) at \(q=0\) and uniqueness give the actual identity

\[
f=G_D^{\rm s}(0)j-G_D^{\rm s}(0)V(0)f.
\tag{12}
\]

Suppose now \(f\in X_q^{\rm s}\). Equation (3) places \(V(0)f\) in \(Y_{q+5/2}^{\rm s}\). For any \(q'\le q+1/2\) with \(q'<9/2\), equation (9) places the right side of (12) in \(Z_{q'}^{\rm s}\). When \(q'\ge q\), this solution also lies in \(X_q^{\rm s}\), so uniqueness identifies it with the same actual \(f\).

Starting at zero, finitely many half-weight steps therefore prove

\[
\boxed{
f\in Z_q^{\rm s}
\quad\text{for every }q<\frac92.
}
\tag{13}
\]

For the last step one may use an increment smaller than \(1/2\). A fixed target weight requires only finitely many instances of (3), so one fixed exterior radius suffices. The statement does not interchange an unbounded weight range with one uniform Schur constant.

## Complete physical reconstruction

The compact source part \(R_QQs\) has every fixed weighted complementary graph norm. The second part of (11) is controlled by (3) and (13). In particular,

\[
\boxed{
g\in L^2_t\quad(t<6),\qquad
g\in\mathcal E_t\quad(t<11/2).
}
\tag{14}
\]

Here the weights are \(r_{\rm ext}\), with the physical graph convention of the accepted complementary estimate. These stronger complementary placements are not assigned to the full vector. The compact fast support of \(J\), its graph estimates, and \(r_{\rm ext}=r\) on that support imply
\[
Jf\in L^2_q\cap\mathcal D_q\qquad(q<9/2),
\qquad \mathcal D_q=\{v:\rho^qv\in D(Q_\alpha)\}.
\]
Adding the complete \(g\) and the compact piece \((1-\chi)\psi\) proves the Hilbert claim (1).

The physical radius \(\rho\) and \(r_{\rm ext}\) have equivalent fixed polynomial weights. Their smooth quotient has bounded logarithmic derivative, so the scalar charge commutator also preserves the claimed graph placement. More directly, after the Hilbert moment is proved, use \(Q_\alpha\psi=0\) and the maximal physical charge domain:

\[
Q_\alpha(\rho^s\psi)
=[Q_\alpha,\rho^s]\psi,\qquad
\|[Q_\alpha,\rho^s]\psi\|
\le C_s\|\rho^{s-1}\psi\|.
\tag{15}
\]

Bounded weight cutoffs and the escaping \(L^2\) tails justify this identity for \(s<9/2\). Thus the entire ground space lies in \(\mathcal D_s\) for these weights. The accepted finite dimension of the ground space, or closed graph on that space, makes (1) and (15) uniform on its unit ball.

For clarity, a weighted physical charge graph is not the same as the ordinary unweighted kinetic graph with the same position weight. The actual linear Yukawa estimate \(\|V_F(X)\|\le C\rho\) and localized energy identity give the additional separate bounds

\[
\boxed{
\rho^t\nabla\Pi_0,\quad
\rho^t U^{1/2}\Pi_0:L^2\longrightarrow L^2,
\qquad t<4.
}
\tag{16}
\]

Indeed apply the physical form to \(\rho^t\psi\). The charge term is bounded by (15), while the negative Yukawa term costs \(\|\rho^{t+1/2}\psi\|^2\), finite precisely in the displayed sufficient range. Remove bounded weight cutoffs after these bounds. No identical-weight ordinary \(H^1\) estimate for all \(t<9/2\) is claimed.

## Scope

The strengthened moment follows from the actual zero equation, its compact physical source, the complete singlet Schur map and the full complementary reconstruction. It is stronger than the all-rank bound of [zero-mode spatial moment](zero-mode-moment.md), and is specific to the rank-two scalar channel together with the exact ground singlet restriction.

The constant \(121/8\) is a free singlet Hardy constant used in (8)–(9). This note does not assert that the full physical exterior quadratic form has that exact constant against the Cartesian radius; that sharper form comparison is unnecessary for the argument. Nor does it assert a nonzero \(r^{-9}\) coefficient, optimality of the physical moment range, or any endpoint behavior.

Positive-energy eigenspaces are not ground singlets in general, and their equation contains the nonzero spectral parameter. The proof therefore supplies no new positive-eigenvalue decay statement, spectral sign, or higher-rank point-spectrum conclusion. Its new use is the stronger actual ground-input domain for the completed binary residual and other channel source maps.
