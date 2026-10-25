# SU(3) neighboring conormal band

Date: 2026-10-25. Batch: 096. The actual core conormal map is uniformly injective on a whole spectral band of halfwidth at most \(\sqrt E/8\), including coherent combinations of different core levels. Its collective high-degree tail is exponentially small without a multiplicity factor. Consequently every neighboring core level adds quantitatively independent directions to the previous low residue range. The completed physical matching inverse obeys a joint band-source bound, and any remaining small singular vector satisfies a weighted orthogonality estimate against all these neighboring ranges. At energy offsets of order the active height, the entire band retains the earlier polynomial inverse-column bound; larger offsets produce an explicit, unresolved loss.

The research [entry](../ENTRY.md) was read fully, together with the newest current section of [status](../STATUS.md). Inputs are the physical core normalization from [core residue](su3-retained-core-residue.md), the completed boundary operator from [completed pole column](su3-completed-pole-column.md), and the actual [high-frequency elimination](su3-exponential-boundary-return.md). The band estimate and its collective tail below are new deductions. They retain all physical exterior branches and await independent review. No core level-spacing bound or absence of physical point spectrum is assumed.

## A collective core conormal estimate

On the physical unit ball, write

\[
H_{\Omega,D}=H_0+W,\qquad
H_0=-\Delta/2,\qquad
W=V+F,\qquad
0\le V\le1,\quad \|F\|\le28.
\tag{1}
\]

All operators act on the complete physical gauge-singlet and Clifford space. Fix

\[
E\ge1024,\qquad
0\le a\le\frac{\sqrt E}{8},\qquad
I\subset[E-a,E+a],
\qquad
\mathcal E_I=\mathbf1_I(H_{\Omega,D})L^2(\Omega)_{\rm phys},
\quad
\Lambda_I=H_{\Omega,D}|_{\mathcal E_I}.
\tag{2}
\]

Here \(I\) may be clipped by a larger energy cutoff. It may also be empty. Its conormal map is \(B_Iu=\partial_nu/2\); no assumption that \(u\) belongs to a single eigenspace is made.

For \(u\in\mathcal E_I\), let \(f=(H_{\Omega,D}-E)u\), and let \(\mathcal A=X\cdot\nabla+36\). The Dirichlet Green identity with \([H,\mathcal A]=2H-6V-3F\) gives the exact quasimode Rellich formula

\[
\boxed{
\|B_Iu\|^2
=\langle u,H_{\Omega,D}u\rangle
-3\langle u,Vu\rangle-\frac32\langle u,Fu\rangle
-\operatorname{Re}\langle f,\mathcal Au\rangle.
}
\tag{3}
\]

The last term is essential when neighboring levels are combined. It is not replaced by a sum of separate eigenvector identities.

The actual spectral band and the bounded physical potential give

\[
\|f\|\le a\|u\|,\qquad
\|\mathcal Au\|
\le\left(\sqrt{2(E+a+28)}+36\right)\|u\|.
\tag{4}
\]

Thus the lower and upper bounds in (3) are respectively \(E-a-45-a(\sqrt{2(E+a+28)}+36)\) and \(E+a+42+a(\sqrt{2(E+a+28)}+36)\), times \(\|u\|^2\). For \(E\ge1024\) and \(a\le\sqrt E/8\), one has \(\sqrt{2(E+a+28)}\le3\sqrt E/2\). The displayed coefficients consequently imply

\[
\boxed{
\frac E2 I_{\mathcal E_I}
\le B_I^*B_I
\le\frac{3E}{2}I_{\mathcal E_I}.
}
\tag{5}
\]

This is a bound on the joint Gram matrix of all conormals in the band, including every cross term and every degeneracy. It excludes cancellation between sufficiently neighboring core conormals.

## A collective high-degree tail

Let \(P_{\le M}=\mathbf1_{[0,M]}(H_{\Omega,D})\), with \(M\ge1\), and put \(p=1+M\). Write \(B=\partial_n/2\) on the actual core Dirichlet domain. For integer \(K\), let \(Q_K\) select full spherical degrees at least \(K\), acting on the physical core. The scalar kinetic operator commutes with \(Q_K\), and \(W\) changes spherical degree by at most four.

The actual high compression \(A_K=Q_KH_{\Omega,D}Q_K\), on its Dirichlet domain, obeys

\[
A_K\ge\frac{K(K+70)}2-28.
\tag{6}
\]

Write \(H_M=H_{\Omega,D}|_{\operatorname{Ran}P_{\le M}}\) and \(X_K=Q_KP_{\le M}\). The exact spectral intertwining equation is

\[
A_KX_K-X_KH_M
=-Q_KW(1-Q_K)P_{\le M}.
\tag{7}
\]

When the lower bound in (6) exceeds \(M\), the separated self-adjoint spectra give the norm-convergent Sylvester integral for (7). The degree bandwidth of \(W\) then yields

\[
\boxed{
\|Q_KP_{\le M}\|
\le
\frac{29}{K(K+70)/2-28-M}\,
\|Q_{K-4}P_{\le M}\|.
}
\tag{8}
\]

For clarity, the inverse used here is \(\mathcal Y\mapsto\int_0^\infty e^{-tA_K}\mathcal Y e^{tH_M}\,dt\). Its norm is bounded by the reciprocal spectral separation. There is no sum over core eigenvectors and no factor equal to the band dimension.

Take an integer \(L\ge256\sqrt p\). For every iteration with \(K\ge L/2\), the factor in (8) is at most \(1/16\). Iterating downward from \(K=L-4\) for at least \(L/16\) steps, with the terminal norm at most one, proves

\[
\|Q_{L-4}P_{\le M}\|\le e^{-L/8}.
\tag{9}
\]

The same estimate holds with \(Q_L\). All radial degrees and all physical matrix coefficients remain in this estimate.

To pass to the conormal, a free Dirichlet estimate on the fixed ball suffices. The elementary divergence bound gives \(H_0\ge648\). Applying the free version of (3) to \(v\in D(H_0)\) gives

\[
\begin{aligned}
\|\partial_nv/2\|^2
&\le\|H_0v\|\bigl(37\|v\|+\|\nabla v\|\bigr),\\
\|v\|&\le648^{-1}\|H_0v\|,
\qquad
\|\nabla v\|\le18^{-1}\|H_0v\|.
\end{aligned}
\tag{10}
\]

In particular \(\|\partial_nv/2\|\le\|H_0v\|\). Since \(Q_L\) commutes with radial differentiation and \(H_0P_{\le M}=P_{\le M}H_M-WP_{\le M}\), equations (9)--(10) imply

\[
\boxed{
\|Q_LB P_{\le M}\|
\le(M+29)e^{-L/8}
\le t_L:=2^{12}e^{-L/512}.
}
\tag{11}
\]

The second inequality uses \(p\le L^2/2^{16}\) and \(L\ge256\). Equation (11) is an operator norm on the entire physical core spectral subspace, rather than an estimate separately on its eigenvectors. It is therefore suitable for coherent neighboring-level sources.

## An independent addition to the residue complement

Assume now that \(I\subset[0,M]\), \(E\in[M/2,M]\), and \(E\ge1024\). Use the same \(L\), and let

\[
P=P_L=1-Q_L,\qquad
A_\Sigma=(1-\Delta_\Sigma)^{1/2},\qquad
C_I=PA_\Sigma^{-1/2}B_I:
\mathcal E_I\longrightarrow\mathcal F_L:=PL^2(\Sigma)_{\rm phys}.
\tag{12}
\]

On degrees below \(L\), \(A_\Sigma\le2L\). Equations (5) and (11) give

\[
\boxed{
\|PB_Iu\|^2\ge\frac E4\|u\|^2,\qquad
C_I^*C_I\ge\frac{E}{8L}I_{\mathcal E_I}.
}
\tag{13}
\]

In particular, the dimensions of the conormal ranges add over the distinct levels in \(I\).

More precisely, split \(I=I_0\sqcup I_1\), let \(\Pi_0\) be the orthogonal projection onto \(\operatorname{Ran}C_{I_0}\), and keep the original maps \(C_{I_j}\). The joint bound (13) implies

\[
\boxed{
\|(1-\Pi_0)C_{I_1}u\|^2
\ge\frac{E}{8L}\|u\|^2,\qquad u\in\mathcal E_{I_1}.
}
\tag{14}
\]

Indeed, minimize \(\|C_{I_1}u-C_{I_0}v\|\) over \(v\). The orthogonality of the two core spectral subspaces and (13) bound this norm below by \(\sqrt{E/(8L)}(\|u\|^2+\|v\|^2)^{1/2}\). Thus a neighboring core level contributes a whole controlled range in the preceding residue complement. It cannot be lost through a nearly dependent conormal Gram matrix within this band.

## Exact completed band-source response

Let \(H\) now denote the full physical Hamiltonian, including the entire exterior, and let \(J_I\) be zero extension of \(\mathcal E_I\). It is an \(L^2\) isometry whose range lies in the physical form space \(\mathcal V=D((H+1)^{1/2})\), with

\[
q_H[J_Iu]=\langle u,\Lambda_Iu\rangle,\qquad
HJ_I-J_I\Lambda_I=\tau^*B_I\quad\text{in }\mathcal V^*.
\tag{15}
\]

Let \(T\ge1\) be the fixed physical trace constant \(\|\tau v\|_{H^{1/2}}\le T\|v\|_{\mathcal V}\). At \(z=E+i\zeta\), \(0<\zeta\le1\), let \(S_L(z)\) be the actual completed low matching operator of batch 094, including the full high-mediated return. Choose

\[
L\ge A\sqrt p+1024\log\!\left(\frac{C_1p}{\zeta}\right),
\qquad A\ge256,\quad C_1\ge2^{10}T,
\tag{16}
\]

with the other fixed collar requirements on \(A,C_1\) unchanged.

The full response to the collective core conormal source has the exact representation

\[
\begin{aligned}
U_I(z)
&=R_H(z)\tau^*B_I
=J_I+R_H(z)J_I(z-\Lambda_I)\\
&=\frac{H-E}{H-E-i\zeta}J_I
+R_H(z)J_I(E-\Lambda_I).
\end{aligned}
\tag{17}
\]

The first term is a contraction in bulk and physical form norms. The second is an actual compact core volume-source response. It is the new energy-mismatch term between the core levels; it vanishes on a level equal to \(E\), but is retained for the other levels. No exterior operator is replaced by a finite spectral model.

The exact completed low solution is

\[
\boxed{
S_L(z)^{-1}C_I
=PA_\Sigma^{1/2}\tau
\left[U_I(z)-R_H(z)\tau^*Q_LB_I\right].
}
\tag{18}
\]

The final term retains the literal full reinjection of the collective tail (11). The actual spectral bounds give \(\|R_H(z)\|_{L^2\to\mathcal V}\le2\sqrt p/\zeta\) and \(\|R_H(z)\|_{\mathcal V^*\to\mathcal V}\le2p/\zeta\). Using these in the new source decomposition, rather than estimating its whole source independently, proves

\[
\boxed{
\|S_L(z)^{-1}C_Iu\|
\le T\sqrt p\left(\|u\|+\frac2\zeta\|(E-\Lambda_I)u\|\right)
+\frac{2T^2p}{\zeta}t_L\|u\|.
}
\tag{19}
\]

The output here is the entire low boundary space, including its residue complement. Under (16), the last coefficient is at most \(\zeta/(128p)\).

Define the actual energy-offset weight on the band by

\[
Z_{E,\zeta}
=\left(1+\frac{(\Lambda_I-E)^2}{\zeta^2}\right)^{-1/2}.
\tag{20}
\]

Equations (19)--(20) give a joint, multiplicity-independent column estimate:

\[
\boxed{
\|S_L(E+i\zeta)^{-1}C_IZ_{E,\zeta}\|
\le4T\sqrt p.
}
\tag{21}
\]

The reflected estimate holds at \(E-i\zeta\). Consequently every low boundary vector \(x\) satisfies the actual neighboring-range observation estimate

\[
\boxed{
\sum_{\lambda\in I}
\frac{\zeta^2}{(\lambda-E)^2+\zeta^2}
\|C_\lambda^*x\|^2
\le16T^2p\,\|S_L(E+i\zeta)x\|^2.
}
\tag{22}
\]

Here \(C_\lambda=C_I|_{\mathcal E_\lambda}\), and each term uses the entire degenerate eigenspace at \(\lambda\). This is a single coherent operator estimate, not a sum of individual inverse-column bounds with a dimension loss. In particular it constrains small singular vectors at energies between core levels.

## A genuine band-range Schur inverse

The unprojected conormal sandwich has the exact finite-band expression

\[
N_I(z)=B_I^*\tau U_I(z)
=(z-\Lambda_I)
+(z-\Lambda_I)J_I^*R_H(z)J_I(z-\Lambda_I).
\tag{23}
\]

The two factors \(z-\Lambda_I\) are written in their actual order; neither is replaced by its adjoint. The identity follows in form pairings and does not require \(J_Iu\in D(H)\). The middle matrix retains the full physical spectral measure.

Put \(d=(a^2+\zeta^2)^{1/2}\). Then \(\|N_I(z)\|\le d+d^2/\zeta\). The exact difference between this sandwich and the completed low sandwich is

\[
C_I^*S_L(z)^{-1}C_I-N_I(z)
=-(Q_LB_I)^*\tau U_I(z)
-(PB_I)^*\tau R_H(z)\tau^*Q_LB_I.
\tag{24}
\]

Equations (5), (11), (17) and the physical trace estimate bound its norm by \(7T^2p^{3/2}t_L/\zeta\), which is at most \(\zeta/32\) under (16). It follows that \(\|C_I^*S_L(z)^{-1}C_I\|\le3d^2/\zeta\).

Let \(\Pi_I\) project onto \(\operatorname{Ran}C_I\). The compression of \(S_L(z)\) to \(1-\Pi_I\) is invertible at nonreal \(z\) by strict dissipation, with no quantitative inverse estimate assumed. Eliminate that entire low complement, in addition to the already eliminated high space, and call the resulting actual band-range operator \(\mathfrak S_I(z)\). The exact Schur inverse identity and (13) give

\[
\boxed{
\mathfrak S_I(z)^{-1}
=\Pi_I S_L(z)^{-1}\Pi_I\big|_{\operatorname{Ran}C_I},
\qquad
\|\mathfrak S_I(E+i\zeta)^{-1}\|
\le\frac{24L(a^2+\zeta^2)}{E\zeta}.
}
\tag{25}
\]

The complete column, including complementary output, obeys

\[
\boxed{
\|S_L(E+i\zeta)^{-1}\Pi_I\|
\le4T\sqrt{\frac{8pL}{E}}\,
\sqrt{1+\frac{a^2}{\zeta^2}}.
}
\tag{26}
\]

These are bounds for actual inverse components with every exterior branch and every off-diagonal return retained.

## Energy interval and remaining complement

At the unchanged active height \(\zeta_M=2^{-19500}\sqrt M\,p^{-5}\), take the cutoff (16), which is \(O(\sqrt M)\). For the collective band with \(a\le\zeta_M\), equations (25)--(26) give

\[
\|S_L(E+i\zeta_M)^{-1}\Pi_I\|=O(M^{1/4}),
\qquad
\|\mathfrak S_I(E+i\zeta_M)^{-1}\|=O(M^{-5}).
\tag{27}
\]

Unlike the single-level estimate, these hold at every center energy \(E\) in the stated range, including an energy strictly between core levels, on the entire actual core band within one active height. If this band is empty, its assertion is vacuous.

For a wider band, (14) still controls the additions to the old residue complement, and (22) retains every neighboring level with its actual energy weight. Equations (25)--(26) display the resulting loss through \(a/\zeta_M\). No claim puts all successive core gaps below the active height, and no bound makes the union of these residue ranges equal to the full low boundary space.

The new finite-band formulation separates two unresolved effects. Directions orthogonal to the entire captured conormal band remain genuine complementary boundary directions. Directions seen by more distant core levels carry the explicit mismatch source \(J_I(E-\Lambda_I)\) in (17), whose full physical response has not acquired a uniform radiation estimate. Neither effect is removed by the injective joint Gram or the artificial core pole count.
