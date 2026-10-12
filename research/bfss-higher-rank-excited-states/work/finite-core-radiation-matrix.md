# Finite core radiation matrix

Date: 2026-10-12. Status: an exact finite-dimensional reduction of the remaining fixed-energy SU(3) matching problem, using the actual global exterior inverse developed in this batch. It supplies a criterion, not a determination of its kernel. The new deduction awaits independent review.

## Result

Fix a finite ordinary Spin(9) reducing sum $\mathscr M$ whose labels have third row greater than four, with a prescribed conjugation sign if desired. For every fixed $E>0$, there is a finite matrix $M_E$ and a finite outgoing-amplitude matrix $T_E$ such that

$$
\boxed{
\ker(H_3|_{\mathscr M}-E)\ \cong\ \ker M_E
=\ker A_E\cap\ker T_E,\qquad
M_E=A_E-iT_E^*T_E,\quad A_E=A_E^*.
}
\tag{1}
$$

The isomorphism is actual interior and exterior reconstruction. Every open channel, virtual complementary response and interior Dirichlet pole is included. Threshold channels enter $A_E$ and the reconstructed state but contribute no positive radiation flux. The matrix dimension and all constants may depend on $E$, the angular sum and the chosen sufficiently distant interface.

This is an exact characterization of possible embedded eigenstates by a finite matrix at each fixed energy. No entries of the resulting core matrix have been evaluated here. In particular (1) proves neither existence nor absence. A complete exclusion still requires $T_E$ to be injective on $\ker A_E$; a nonzero vector in that joint kernel instead gives an actual eigenfunction.

Finiteness does not follow merely from a finite scattering-channel count. The separate compact-boundary elliptic argument below eliminates the infinitely many interface modes. It also avoids extending the exterior fiber projection by zero across the inner interface, an operation that need not preserve the global physical form domain.

## Exterior input

Use [global exterior Feshbach reduction](global-exterior-feshbach.md) and [distorted exterior matching](distorted-exterior-matching.md). For this fixed ordinary sum and energy, choose a smooth positive invariant homogeneous radius $\widetilde r\asymp |X|$ and a sufficiently large $R_0$. The exterior

$$
\Omega_{\rm ext}=\{\widetilde r>R_0\},\qquad
\Sigma=\{\widetilde r=R_0\}
\tag{2}
$$

has smooth compact boundary: Euler's identity gives $X\cdot\nabla\widetilde r=\widetilde r>0$ on $\Sigma$. Let $\Omega_{\rm int}$ be the bounded interior. The radius agrees with the slow center radius on the complete support of the finite-window channel columns.

The cited construction supplies a unique actual outgoing exterior Dirichlet inverse for compact form-dual sources, including the finite threshold channels. In the notation of that construction its full-source formula is

$$
\mathscr R_{\rm ext}^+(E)s
=\mathcal R_EQ_{\rm c}s
+\mathcal T_EG_E^+
\left(\mathcal I^*s-b^*\mathcal R_EQ_{\rm c}s\right).
\tag{3}
$$

Here $\mathcal R_E$ is the uniformly gapped complementary inverse, $\mathcal T_E$ is the exact complementary reconstruction, and $G_E^+$ is the convergent finite-channel outgoing inverse. These symbols in (3) are distinct from the final finite radiation matrix $T_E$ in (1). Formula (3) is locally bounded into the physical $H^1$ domain and solves the original differential equation. For smooth compact forcing, local elliptic regularity supplies all needed local derivatives.

There is no nonzero homogeneous outgoing Dirichlet solution on this sufficiently distant exterior. The complementary inverse preserves $L^2$, and the radiation-free retained solution is $L^2$ by the threshold/open-channel bootstrap in the matching note. This last statement is essential: an outgoing weighted solution is not automatically an eigenvector.

## Physical boundary map

For $b\in H^{1/2}(\Sigma;\mathscr F_3)$ in the gauge-invariant reducing sum, choose a compact collar extension $e_b\in H^1(\Omega_{\rm ext})$ with trace $b$. Define

$$
P_{\rm ext}^+(E)b
=e_b-\mathscr R_{\rm ext}^+(E)(H_3-E)e_b.
\tag{4}
$$

The forcing is understood against zero-trace exterior tests. Outgoing Dirichlet uniqueness shows that (4) is independent of the extension. It is an actual solution with boundary value $b$, not only a retained coefficient. Its complete exterior outward conormal defines

$$
\Lambda_{\rm ext}^+(E):
H^{1/2}(\Sigma)\longrightarrow H^{-1/2}(\Sigma).
\tag{5}
$$

The conormal normalization for $-\Delta/2$ is one half the outward normal derivative. At the inner boundary of the exterior, the outward normal points toward the core.

Let $\mathcal A(E)b$ denote the finite collection of open outgoing amplitudes of (4), normalized in the radial variable after the unitary nine-dimensional transformation. Set

$$
T_{\partial,E}b
=\left(\sqrt{k_a/2}\,\mathcal A_a(E)b\right)_{a\ {\rm open}}.
\tag{6}
$$

The exact optical identity is

$$
-\operatorname{Im}\langle b,\Lambda_{\rm ext}^+(E)b\rangle
=\|T_{\partial,E}b\|^2.
\tag{7}
$$

It follows either from the reconstructed physical Green identity or from the full-source Feshbach identity in (3): the complementary resolvent term is real at real $E$, leaving precisely the distorted-channel optical form. Polynomially decaying threshold modes have zero flux. All boundary and source pairings in (4)–(7) are defined at the stated Sobolev orders.

## Elliptic high-frequency estimate

On a collar of $\Sigma$, the BFSS operator is a finite matrix Schrödinger operator with smooth bounded coefficients and scalar principal part $-\Delta/2$. Both outward Dirichlet-to-Neumann maps therefore have principal symbol $|\xi|_\Sigma I/2$. The corresponding Laplace fact is recorded in [Taylor, Section 2.2 and equation (2.0.5)](https://mtaylor.web.unc.edu/wp-content/uploads/sites/16915/2018/04/dton.pdf): the smooth-boundary map differs from the square root of the boundary Laplacian by an operator of order zero. The same local factorization applies componentwise here; the smooth matrix potential is order zero and does not alter the principal symbol.

The outgoing condition at infinity also does not alter that principal symbol. To see this without treating the whole exterior as compact, construct a local Dirichlet Poisson parametrix in a collar and cut it off before the outer edge. Its residual is supported a positive distance from $\Sigma$ and is smoothing as a map from boundary data. Apply (3) to that residual. The correction is locally smooth up to the zero-trace inner boundary by elliptic regularity, so its conormal changes the local boundary operator only by a smoothing term. Thus the exterior dependence on infinity does not introduce an uncontrolled principal boundary operator.

If $E$ is outside the interior Dirichlet spectrum, let $\Lambda_{\rm int}(E)$ be the usual interior map. It is Hermitian at real $E$. Put

$$
\mathcal M_E=\Lambda_{\rm int}(E)+\Lambda_{\rm ext}^+(E),
\qquad
B=(1-\Delta_\Sigma)^{1/2}\otimes I_{\mathscr F_3}.
\tag{8}
$$

Then

$$
\mathcal M_E=B+C_E,\qquad C_E:L^2(\Sigma)\longrightarrow L^2(\Sigma)
\ \hbox{bounded}.
\tag{9}
$$

In particular,

$$
\operatorname{Re}\langle b,\mathcal M_Eb\rangle
\ge \|B^{1/2}b\|^2-C_E'\|b\|^2.
\tag{10}
$$

This estimate is on the full compact boundary before restriction. The gauge action, the ordinary rotation projector and conjugation sign commute with $B$ and the boundary maps, because the radius and metric are invariant. Restricting (9)–(10) to the specified physical sum is therefore legitimate. No smooth quotient by the gauge group is required.

## Interior pole

An interior Dirichlet eigenvalue is retained through a finite augmentation, not omitted from the criterion. Let

$$
\mathscr Z_E=\ker(H_{{\rm int},D}-E)
\tag{11}
$$

in the physical reducing sum. It is finite-dimensional by elliptic compactness on the bounded interior. As in the matching note, use the inverse on its orthogonal complement to construct a regular interior Poisson map and a compatibility map

$$
C_E^{\rm pole}:H^{1/2}(\Sigma)\longrightarrow\mathscr Z_E.
\tag{12}
$$

The regular interior conormal is Hermitian. The complete matching operator on $H^{1/2}(\Sigma)\oplus\mathscr Z_E$ is

$$
\widehat{\mathcal M}_E=
\begin{pmatrix}
\Lambda_{\rm int}^{\rm reg}(E)+\Lambda_{\rm ext}^+(E)
&(C_E^{\rm pole})^*\\
C_E^{\rm pole}&0
\end{pmatrix}.
\tag{13}
$$

The lower equation imposes interior solvability; the additional coordinate specifies the interior eigenvector component. Green's identity fixes the mutually adjoint off-diagonal maps. The regularization changes the boundary map only by finite-rank smooth terms, so (9)–(10) still hold on its boundary block. If $E$ is not a pole, take $\mathscr Z_E=0$ and (13) reduces to (8).

Extend the radiation map by zero on $\mathscr Z_E$. Equations (7) and (13) give

$$
-\operatorname{Im}\langle z,\widehat{\mathcal M}_Ez\rangle
=\|T_{\partial,E}z\|^2.
\tag{14}
$$

## Exact finite Schur reduction

Choose $L$ so large that $L>2(C_E'+1)$ in (10), and let

$$
P_L=\mathbf1_{[0,L]}(B)
\tag{15}
$$

on the physical boundary space. It has finite rank, including all fermionic multiplicities. Retain the finite space

$$
\mathscr V_E=\operatorname{Ran}P_L\oplus\mathscr Z_E,
\qquad
\Pi=P_L\oplus I_{\mathscr Z_E},
\qquad Q=1-\Pi.
\tag{16}
$$

The high boundary block

$$
D_E=Q\widehat{\mathcal M}_EQ
\tag{17}
$$

is coercive from $QH^{1/2}$ to its dual:

$$
\operatorname{Re}\langle q,D_Eq\rangle
\ge\tfrac12\|B^{1/2}q\|^2.
\tag{18}
$$

Its bounded sesquilinear form is therefore invertible by the complex Lax–Milgram argument. This eliminates the entire infinite high boundary space, rather than discarding it. Define the lifting map and finite matrix

$$
\begin{aligned}
\mathcal L_E x
&=x-D_E^{-1}Q\widehat{\mathcal M}_E\Pi x,\\
M_E
&=\Pi\widehat{\mathcal M}_E\Pi
-\Pi\widehat{\mathcal M}_EQD_E^{-1}
Q\widehat{\mathcal M}_E\Pi .
\end{aligned}
\tag{19}
$$

Here $x\in\mathscr V_E$, and $\Pi\mathcal L_Ex=x$. Direct substitution proves

$$
Q\widehat{\mathcal M}_E\mathcal L_Ex=0,\qquad
\ker\widehat{\mathcal M}_E=\mathcal L_E\ker M_E.
\tag{20}
$$

No positivity of the entire real matching operator is asserted. Its possible low-frequency kernel is precisely what (19) retains.

Since the eliminated high row vanishes,

$$
\langle x,M_Ex\rangle
=\langle\mathcal L_Ex,\widehat{\mathcal M}_E\mathcal L_Ex\rangle.
\tag{21}
$$

Combining (14) and (21), and then polarizing, gives the finite identity

$$
\boxed{
M_E=A_E-iT_E^*T_E,\qquad
A_E=\tfrac12(M_E+M_E^*),\qquad
T_E=T_{\partial,E}\mathcal L_E.
}
\tag{22}
$$

For any finite vector $x$, $M_Ex=0$ first implies $\|T_Ex\|^2=0$ by its imaginary part, then $A_Ex=0$. The converse is immediate. This proves the kernel identity in (1) without assuming that the non-Hermitian high-boundary inverse is self-adjoint.

## Reconstruction and scope

Given $x\in\ker M_E$, lift it by (19). Its boundary value and possible interior-pole coordinate reconstruct a regular interior solution and the outgoing exterior solution (4). Equations (13) and (20) match their conormal traces. They therefore give a global distributional solution of $(H_3-E)\psi=0$ with no interface delta source.

Equation (22) makes its open amplitudes zero. The exact exterior weighted bootstrap then puts the retained coefficient in $L^2$, and the complementary reconstruction in (3) preserves $L^2$. The interior is bounded. Local elliptic regularity and the maximal-domain characterization for the specified self-adjoint closure put the resulting vector in $D(H_3)$. Conversely, any actual eigenvector has zero open radiation, is the unique outgoing exterior solution for its trace, and satisfies the augmented interior matching equation; (20) recovers its unique finite coordinate.

A zero reconstructed vector has zero boundary and interior-pole coordinates and hence $x=0$. Thus the correspondence is an isomorphism, including multiplicity, as stated in (1).

For a fixed exact superspin with $\kappa_3>6$, its ordinary support is a finite sum covered by this construction. The matrix here acts on that ordinary support. Selecting the exact superspin further requires the normalized-charge projector on the reconstructed eigenvectors; superspin is not silently treated as a local boundary projector.

The criterion is energy dependent and gives no bound on the possible energies, no nonzero kernel and no radiation injectivity. A numerical truncation of the interior potential would not compute (19) exactly; certified conclusions would require controlled errors for the actual elliptic and exterior inverses. The new advance is that the whole fixed-energy matching question can be reduced to a well-defined finite matrix, including interior exceptional energies, without assuming that a finite number of asymptotic channels already makes the boundary data finite.
