# SU(3) local physical spectral observation

Date: 2026-10-23. Batch: 080. This note replaces the complete seventy-two-dimensional Hermite observation by a fixed low-energy spectral projection of the actual physical Dirichlet Hamiltonian. A Gaussian wave filter proves capture without differentiating a position indicator or an unknown eigenvector. An independent min--max construction then proves that explicit enumeration of this new observation still requires an enormous number of modes.

The research [entry](../ENTRY.md) was read in full. The numerical input is the accepted [physical capture](su3-numerical-physical-capture.md), equations (22)--(27):
\[
H_3\psi=E\psi,\quad \tfrac12\le E\le1
\quad\Longrightarrow\quad
\|\mathbf1_{\{|X|\le R\}}\psi\|^2\ge\kappa\|\psi\|^2,
\qquad
R=2^{6019},\quad \kappa=2^{-18034}.
\tag{1}
\]
The input was stated with an inhomogeneous radius, which implies (1) for the displayed Euclidean ball. The actual regular lift used for the rank lower bound is [numerical regular charge graph](su3-numerical-regular-charge-graph.md). Neither input is rerun or modified.

## Fixed observation

Let
\[
L=2^{14},\qquad S=R+L,\qquad
\Omega=B_S\subset\mathbb R^{72}.
\]
Let \(H_\Omega^{\rm phys}\) be the Friedrichs Dirichlet realization of the actual physical Hamiltonian on \(\Omega\), retaining the complete fermion space and the gauge-invariant physical subspace. Write \(r_\Omega\) for restriction and \(e_\Omega=r_\Omega^*\) for extension by zero. Define
\[
\Pi_\Omega=\mathbf1_{[0,4]}(H_\Omega^{\rm phys}),
\qquad
\mathcal P_\Omega=e_\Omega\Pi_\Omega r_\Omega.
\tag{2}
\]
The operator \(\mathcal P_\Omega\) is a finite-rank orthogonal projection on the global physical Hilbert space. Its range consists of the low-energy physical Dirichlet eigenfunctions, extended by zero. The ball, Hamiltonian, and spectral interval preserve all ordinary Spin(9) sectors. No fermionic component or child channel is deleted.

The main capture statement is
\[
\boxed{\displaystyle
\|\mathcal P_\Omega\psi\|^2
\ge\frac{49}{81}\kappa\|\psi\|^2
>\frac{\kappa}{2}\|\psi\|^2
=2^{-18035}\|\psi\|^2,
\qquad \tfrac12\le E\le1.}
\tag{3}
\]
This is uniform over every eigenspace in the band, including all its multiplicities. The observation in (2) is independent of the unknown eigenvalue. A filter depending on \(E\) appears only in the proof.

The same observation necessarily has
\[
\boxed{\displaystyle \operatorname{rank}\mathcal P_\Omega\ge2^{108162}.}
\tag{4}
\]
Thus (3) is a substantially smaller spectral construction than the preceding Hermite cutoff, but it is not an explicitly enumerable certificate on the available hardware. Equation (4) is an actual physical min--max lower bound, not a heuristic phase-space volume.

## Physical Dirichlet operator and wave locality

On compactly supported physical functions in \(\Omega\), use the form of
\[
H=-\tfrac12\Delta+V+V_F.
\]
The potential is a finite matrix with smooth polynomial entries. Its coefficients are bounded on \(\overline\Omega\). The form closure therefore has the physical subspace of \(H_0^1(\Omega)\) as its domain, with an equivalent shifted form norm. It is nonnegative because zero extension of its core belongs to the actual nonnegative global physical form. The compact embedding of \(H_0^1(\Omega)\) into \(L^2(\Omega)\) proves compact resolvent. This establishes finite rank in (2) without allocating any basis.

No self-adjointness of a minimal Dirichlet supercharge is assumed. The operator in (2) is defined by the closed Hamiltonian form. Equivalently, where one uses a fixed physical charge, the Dirichlet form is the square form \(Q_{\min}^*Q_{\min}\), rather than an unproved self-adjoint realization of \(Q_{\min}\).

The wave equation for \(H\) has principal part
\[
\partial_s^2u-\tfrac12\Delta u.
\]
Its propagation speed is \(1/\sqrt2\). The same statement holds for the Dirichlet wave equation. In particular, for \(|s|<\sqrt2L\),
\[
\boxed{\displaystyle
\mathbf1_{B_R}\cos(s\sqrt{H_\Omega^{\rm phys}})\,r_\Omega
=\mathbf1_{B_R}\cos(s\sqrt H).}
\tag{5}
\]
The local operator on the left is extended to the interior ball when writing this identity.

Here is the domain justification. For smooth data, compare the two matrix-valued wave solutions on a backward cone contained in \(\Omega\). Their initial data agree there. Local hyperbolic uniqueness gives equality, since the matrix potential is bounded on that cone; its zero-order part changes the energy inequality but cannot move the propagation boundary. Gauge averaging preserves the ball and the local differential expression, so the argument applies to physical data. Compact physical data and interior cutoffs give the initial core argument. The two physical cosine propagators are contractions, and restriction and multiplication by \(\mathbf1_{B_R}\) are contractions. Density therefore extends (5) to every physical \(L^2\) datum. No boundary trace or derivative of \(r_\Omega\psi\) is required.

## Gaussian wave filter

For \(E>0\) and \(t>0\), put
\[
f_{E,t}(\lambda)=
\frac{e^{-t(\sqrt\lambda-\sqrt E)^2}
+e^{-t(\sqrt\lambda+\sqrt E)^2}}
{1+e^{-4tE}},
\qquad \lambda\ge0.
\tag{6}
\]
This is an even Gaussian function of the wave frequency. It satisfies \(f_{E,t}(E)=1\). Its cosine representation is
\[
f_{E,t}(H)
=\frac{2}{(1+e^{-4tE})\sqrt{\pi t}}
\int_0^\infty e^{-s^2/(4t)}
\cos(s\sqrt E)\cos(s\sqrt H)\,ds.
\tag{7}
\]
The integral converges in operator norm. The integral of the absolute scalar weight is at most two.

If \(tE\ge8\), then
\[
\|f_{E,t}\|_\infty\le9/8.
\tag{8}
\]
For example, write \(x=\sqrt{\lambda/E}\) and \(\tau=tE\). If \(x\le1/2\), the two numerator terms are bounded by \(e^{-\tau/4}\) and \(e^{-\tau}\). If \(x\ge1/2\), they are bounded by one and \(e^{-9\tau/4}\). Both estimates imply (8). Also, when \(E\le M\),
\[
\sup_{\lambda\ge4M}f_{E,t}(\lambda)\le2e^{-tM}.
\tag{9}
\]

Apply (5) in (7). Only propagation times \(s\ge\sqrt2L\) remain in the local/global difference. The norm of a difference of two physical cosine propagators is at most two, so
\[
\begin{aligned}
&\left\|\mathbf1_{B_R}
\left(f_{E,t}(H_\Omega^{\rm phys})r_\Omega-f_{E,t}(H)\right)\right\|\\
&\hspace{25mm}\le
\frac4{\sqrt{\pi t}}\int_{\sqrt2L}^\infty e^{-s^2/(4t)}\,ds
\le4e^{-L^2/(2t)}.
\end{aligned}
\tag{10}
\]
The last inequality is the elementary Gaussian tail estimate
\(\operatorname{erfc}(x)\le e^{-x^2}\), \(x\ge0\). Equation (10) is an operator-norm boundary estimate. It uses the actual local and global Hamiltonians, not a frozen oscillator or a compressed channel Hamiltonian.

## Capture proof and general band

More generally, suppose \(0<a\le E\le M\), \(\|\psi\|=1\), and
\[
\|\mathbf1_{B_R}\psi\|^2\ge\kappa,\qquad 0<\kappa\le1.
\]
Choose
\[
t=\max\left\{\frac8a,\frac{\log(32/\sqrt\kappa)}M\right\},
\qquad
L\ge\sqrt{2t\log(64/\sqrt\kappa)},\qquad S=R+L.
\tag{11}
\]
Then \(tE\ge8\). Equations (9)--(10) bound both the discarded local spectral part above \(4M\) and the local/global boundary error by \(\sqrt\kappa/16\).

Let \(\Pi_{\Omega,M}=\mathbf1_{[0,4M]}(H_\Omega^{\rm phys})\). Since \(f_{E,t}(H)\psi=\psi\),
\[
\begin{aligned}
\sqrt\kappa
&\le
\|\mathbf1_{B_R}f_{E,t}(H_\Omega^{\rm phys})r_\Omega\psi\|
+\sqrt\kappa/16\\
&\le
\tfrac98\|\Pi_{\Omega,M}r_\Omega\psi\|
+\sqrt\kappa/16+\sqrt\kappa/16.
\end{aligned}
\]
Consequently
\[
\boxed{\displaystyle
\|\Pi_{\Omega,M}r_\Omega\psi\|^2
\ge\frac{49}{81}\kappa>\frac{\kappa}{2}.}
\tag{12}
\]
The projection, its support ball, and its spectral interval are fixed using only \(a,M,R,\kappa\). They do not depend on \(E\).

For (1), take \(t=2^{13}\) and \(L=2^{14}\). These larger convenient values satisfy
\[
ta\ge8,\qquad
tM>\log(32/\sqrt\kappa)=9022\log2,
\]
\[
\frac{L^2}{2t}=2^{14}>
\log(64/\sqrt\kappa)=9023\log2.
\]
Thus (12) proves (3). No kinetic expectation of the global eigenvector and no moment of its position are used.

## Actual regular-channel rank lower bound

Let \(N_{\rm phys}(S,\Lambda)\) count the eigenvalues of \(H_{B_S}^{\rm phys}\) at most \(\Lambda\), with full physical multiplicity. For
\[
S\ge2^{68},\qquad \Lambda\ge1,
\]
the following explicit lower bound holds:
\[
\boxed{\displaystyle
N_{\rm phys}(S,\Lambda)
\ge\left\lfloor\frac{S\sqrt\Lambda}{2^{11}}\right\rfloor^{18}.}
\tag{13}
\]

To prove it, choose a commuting diagonal tuple
\[
A_*=\operatorname{diag}(v,-v,0),\qquad |A_*|=S/2,
\]
with \(v\) in one fixed spatial direction. In the trace-orthonormal Cartan space \(\mathbb R^{18}\), take a cube \(\mathcal Q\) of side \(\ell=S/64\) centered at \(A_*\). Every \(A\in\mathcal Q\) satisfies
\[
|A-A_*|\le\frac{3\sqrt2}{128}S,\qquad
S/4<r=|A|<3S/4,
\]
\[
\min_{\alpha<\beta}|a^\alpha-a^\beta|
\ge\left(\frac1{2\sqrt2}-\frac3{64}\right)S>r/4.
\tag{14}
\]
Thus the actual regular lift is available with \(\delta=1/4\), on an annulus with \(R_0=S/4\), and its constant is
\[
C_{1/4}=2^{64}.
\]
Its fast support \(|Y|\le3/4\) lies strictly inside \(B_S\), because the true-normal radial identity is \(|X|^2=|A|^2+|Y|^2\).

The cube and its nonidentity Weyl translates are disjoint. Use the injective associated-bundle chart over this one cube, with the actual gauge-equivariant fast section and normalized orbit measure. This gives an exact physical isometry from \(L^2(\mathcal Q)\), with any one fixed unit slow Clifford vector, into the physical Dirichlet form space in \(B_S\). Equivalently, extend to the six ordered Weyl copies using the genuine gauge action and its quotient measure. No averaging projection loses a trial dimension. In particular no ordinary Spin(9) type has been imposed on these trials.

For the actual individual charge, the accepted lift estimate gives
\[
\|S_oJf\|\le\|S_ff\|+\beta\|f\|_{\mathcal V_f},
\qquad
\beta=\frac{4C_{1/4}}S\le\frac14.
\tag{15}
\]
Take the product Dirichlet sine modes on \(\mathcal Q\) with each index between one and
\[
K=\left\lfloor S\sqrt\Lambda/2^{11}\right\rfloor.
\]
Their entire \(K^{18}\)-dimensional span obeys
\[
q_{T_{18}}[f]
\le\frac{9\pi^2K^2}{\ell^2}\|f\|^2
\le\frac{9\pi^2}{2^{10}}\Lambda\|f\|^2
<\frac\Lambda4\|f\|^2.
\tag{16}
\]
For \(\|f\|=1\), \(\Lambda\ge1\), equations (15)--(16) imply
\[
\|S_oJf\|
\le\left(\frac12+\frac{\sqrt5}{8}\right)\sqrt\Lambda
<\sqrt\Lambda.
\]
The physical min--max principle proves (13). These are actual full-Hamiltonian trial states; the estimate does not replace \(H_3\) by a free operator. It also uses no child bound state or child spectral truncation.

For the observation (2), \(\Lambda=4\) and \(S>2^{6019}\), so
\[
K\ge2^{6009},\qquad N_{\rm phys}(S,4)\ge2^{18\cdot6009}=2^{108162}.
\]
This proves (4). Even recording one scalar per basis vector would require more than \(10^{32500}\) entries. The obstruction already occurs after all forty-eight fast bosonic directions have been placed in their exact retained vacuum. Merely removing those directions or choosing channel coordinates cannot remove the eighteen slow dimensions used in the construction.

## Comparison with the IMS recipe

The stronger boundary estimate (10) matters quantitatively. If one instead uses only an IMS first moment, choose a Lipschitz cutoff equal to one on \(B_R\), vanishing at radius \(S=R+L\), with \(|d\chi|\le1/L\). The exact localized eigenvalue identity gives
\[
q_{H_{B_S}^{\rm phys}}[\chi\psi]
=E\|\chi\psi\|^2+\tfrac12\||d\chi|\psi\|^2.
\]
The sufficient spectral cutoff for capture of \(\kappa/2\) is then
\[
\Lambda_{\rm IMS}=2M+\frac1{\kappa L^2}.
\tag{17}
\]
For \(M=1\), the initial choice \(L=R=2^{6019}\) gives
\[
\Lambda_{\rm IMS}=2+2^{5996},\qquad
N_{\rm phys}(2R,\Lambda_{\rm IMS})\ge2^{162126}.
\tag{18}
\]
These are finite observations of the actual physical operator, but their explicit enumeration is still much larger than (2).

Varying the transition width cannot fix this particular recipe. Direct differentiation gives
\[
\min_{L>0}(R+L)\sqrt{2M+\frac1{\kappa L^2}}
=\left((2MR^2)^{1/3}+\kappa^{-1/3}\right)^{3/2}
\ge\kappa^{-1/2}.
\tag{19}
\]
For the representative band, every such choice has \(S\ge R\), \(\Lambda_{\rm IMS}\ge2\), and (13) applies. Since \(\lfloor x\rfloor\ge x/2\) for \(x\ge2\),
\[
N_{\rm phys}(S,\Lambda_{\rm IMS})
\ge2^{-216}\kappa^{-9}
=2^{162090}.
\tag{20}
\]
This lower bound concerns the IMS-certified local spectral-projection recipe. It is not an impossibility theorem for all physically adapted observations: the wave argument above explicitly improves it.

Filtering the modulus of a minimal Dirichlet charge does not change the IMS count, since \(Q_{\min}^*Q_{\min}=H_\Omega^{\rm phys}\) makes its singular-value cutoff the same Hamiltonian spectral cutoff. A different charge boundary realization would require its own comparison theorem.

## Remaining computational requirement

The construction (2)--(3) is a new compact observation using the actual Hamiltonian and the fixed energy ceiling \(4\). It eliminates the enormous oscillator degree and the artificial high-energy part of the IMS filter. It still retains the box discretization of physical scattering channels inside that energy interval. The lower bound (4) proves that this retained space cannot be explicitly enumerated on the stated resources.

The lower bound is not a lower bound on the number of global point eigenstates, and it does not rule out an implicit analytic or compressed certificate. To obtain a realistically sized observation from the current capture radius, additional information must distinguish point-state core data from the low-energy continuum modes exhibited by the min--max trials. A quantitative radiation or local-decay estimate covering the complete channel system, or a substantially stronger point-state concentration estimate at a much smaller radius, could supply such information. Any channel reduction must retain the complete child sector and all ordinary types until it has a proved error bound on every point state. Neither a fast-vacuum truncation nor the finite rank of a local spectral filter supplies that missing estimate.
