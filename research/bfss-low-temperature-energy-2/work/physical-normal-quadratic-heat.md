# Physical normal quadratic heat

The physical frozen normal quadratic Hamiltonian at a block-diagonal noncommuting background has an ordinary full-charge heat bound. Its bosonic and fermionic vacuum energies need not cancel exactly, but their mismatch is quadratic in the internal commutator and is suppressed by three inverse powers of the normal gap. The estimate uses the actual projected bosonic Hessian, including the internal-curvature term, and the original fermion mass matrix.

No gauge ghost trace or separately neutral fast sector is introduced. The finite-dimensional comparison is [normal Hodge vacuum debt](normal-hodge-vacuum-debt.md). The [entry](../ENTRY.md) was read in full, and the Markdown style skill was applied. This new deduction has not undergone independent review. Its remaining transfer boundary is the moving physical normal metric and the nonlinear normal interaction.

## Physical quadratic expansion

Let a rank-\(n\) block at ambient coupling \(N\ge n\) split into children of ranks \(n_p\). Write

\[
b_I=\bigoplus_p(c_{p,I}I_{n_p}+B_{p,I}),
\qquad \operatorname{Tr}B_{p,I}=0,
\qquad
\Delta=n^2-\sum_p n_p^2.
\tag{1}
\]

Let \(\mathfrak m\) be the real offblock Hermitian color space. Its complexification has complex dimension \(\Delta\). The ordinary commutator operators

\[
D_I=\operatorname{ad}(b_I)|_{\mathfrak m_{\mathbb C}}
\tag{2}
\]

are Hermitian in the Hilbert–Schmidt scalar product. In a real Hermitian color basis they are purely imaginary matrices. Define

\[
D:\mathfrak m_{\mathbb C}\longrightarrow\mathfrak m_{\mathbb C}^9,
\quad Dw=(D_Iw)_I,
\quad M=D^*D=\sum_I D_I^2,
\quad
C_{IJ}=[D_I,D_J].
\tag{3}
\]

Assume \(M\succ0\). The real infinitesimal gauge-orbit map differs from \(D\) only by the common factor \(i\). Thus its intrinsic normal space is the real form of

\[
\mathcal H=\ker D^*,
\qquad P=I-DM^{-1}D^*,
\qquad \dim_{\mathbb C}\mathcal H=8\Delta.
\tag{4}
\]

On this fixed normal plane the offblock variation is \(X=b+Y\). The original potential is

\[
V_N(X)=\frac N2\sum_{I<J}\|[X_I,X_J]\|_{\rm HS}^2.
\tag{5}
\]

Its linear term vanishes: the background commutators are block diagonal, whereas \([b_I,Y_J]+[Y_I,b_J]\) is offblock. The complete quadratic term is

\[
\frac N2\sum_{I<J}\|D_IY_J-D_JY_I\|^2
+N\operatorname{Re}\sum_{I<J}
\langle[b_I,b_J],[Y_I,Y_J]\rangle_{\rm HS}.
\tag{6}
\]

Let \(\mathsf C\) be the Hermitian spatial-color matrix with entries \(\mathsf C_{IJ}=C_{IJ}\). A direct expansion gives

\[
\mathcal L_b^*\mathcal L_b
=M\otimes I_9-DD^*+\mathsf C,
\tag{7}
\]

where \((\mathcal L_bY)_{IJ}=D_IY_J-D_JY_I\). The second term in (6), which is the leading internal-curvature term, contributes one more copy of \(\mathsf C\). Consequently the physical normal Hessian is

\[
\boxed{
A_{\mathcal H}
=P(M\otimes I_9+2\mathsf C)P\big|_{\mathcal H}.
}
\tag{8}
\]

The factor two in (8) retains both the noncommuting term in (7) and the explicit curvature cross term in (6). The term \(DD^*\) disappears only after restricting the quadratic form to \(\ker D^*\).

## Original fermion mass and mode count

At a block-diagonal background the original Yukawa operator splits into internal and offblock fermion terms. Its offblock one-particle mass matrix is, up to the immaterial common sign,

\[
h_b=\sum_I\Gamma^I\otimes D_I,
\qquad
h_b^2=M\otimes I_{16}+C_F,
\quad
C_F=\sum_{I<J}\Gamma^{IJ}\otimes C_{IJ}.
\tag{9}
\]

The real symmetric gamma matrices and purely imaginary \(D_I\) make \(h_b\) a purely imaginary Hermitian matrix. Its eigenvalues occur in opposite pairs. The original offblock Clifford module has \(16\Delta\) real Majoranas, hence \(8\Delta\) complex fermionic occupation modes.

The frozen physical normal quadratic Hamiltonian is

\[
\boxed{
H_f(b)
=-\frac1{2N}\Delta_{\mathcal H_{\mathbb R}}
+\frac N2\langle Y,A_{\mathcal H}Y\rangle
+F_{\rm fast}(b).
}
\tag{10}
\]

There are \(8\Delta\) real bosonic normal coordinates and \(8\Delta\) fermionic occupation modes. Its vacuum energy is therefore

\[
\boxed{
E_{\rm vac}(b)
=\frac12\operatorname{Tr}_{\mathcal H}\sqrt{A_{\mathcal H}}
-\frac14\operatorname{Tr}|h_b|.
}
\tag{11}
\]

These traces use the complexifications of the real coefficient spaces, so their dimensions are the real mode dimensions just stated. Equivalently, on one complex block-pair space of dimension \(n_pn_q\), the two coefficients in (11) become \(1\) and \(1/2\). At scalar commuting centers, (11) is zero and the pair frequencies are \(|c_p-c_q|\), reproducing the original normalization with no additional factor of \(N\).

## Curvature stability and vacuum bound

For the moment let \(g>0\) satisfy \(M\succeq g^2I\), and assume, for some fixed \(0<\vartheta<1\),

\[
\boxed{
\|2\mathsf C\|\le\vartheta g^2,
\qquad \|C_F\|\le\vartheta g^2.
}
\tag{12}
\]

Both the physical bosonic normal frequencies and the positive fermion frequencies are then at least \(\sqrt{1-\vartheta}\,g\). In particular (10) has compact resolvent on the full normal space.

The finite-dimensional Hodge estimate proves

\[
\boxed{
|E_{\rm vac}(b)|
\le\frac{C_\vartheta}{g^3}
\sum_{I,J}\|[D_I,D_J]\|_{\rm HS}^2.
}
\tag{13}
\]

The right side is quadratic in the internal curvature. The proof does not assert that the linear trace of the horizontally projected curvature vanishes. That trace has a longitudinal correction and is itself controlled at the quadratic scale. Only the full spatial and spin traces have the immediate linear cancellation.

The auxiliary longitudinal spaces used to prove (13) are finite-dimensional coefficient spaces. They are not additional bosonic oscillators included in (10), and no ghost determinant is used to change its physical mode count.

## Pairwise form and internal potential

All coefficient maps preserve the complex pair space \(\operatorname{Hom}(\mathbb C^{n_q},\mathbb C^{n_p})\). Let \(g_{pq}^2\) be the lowest eigenvalue of its \(M_{pq}\), and assume (12) pairwise with the same \(\vartheta\). On that pair,

\[
D_{I,pq}
=(c_{p,I}-c_{q,I})I
+L_{B_{p,I}}-R_{B_{q,I}},
\tag{14}
\]

and

\[
[D_{I,pq},D_{J,pq}]
=L_{[B_{p,I},B_{p,J}]}
-R_{[B_{q,I},B_{q,J}]}.
\tag{15}
\]

Commutators have zero trace, so the cross term in the operator Hilbert–Schmidt norm vanishes exactly:

\[
\boxed{
\|[D_{I,pq},D_{J,pq}]\|_{\rm HS}^2
=n_q\|[B_{p,I},B_{p,J}]\|_{\rm HS}^2
+n_p\|[B_{q,I},B_{q,J}]\|_{\rm HS}^2.
}
\tag{16}
\]

Define the unchanged inherited internal potentials

\[
V_p(B)=\frac N2\sum_{I<J}
\|[B_{p,I},B_{p,J}]\|_{\rm HS}^2.
\tag{17}
\]

Applying (13) pairwise and absorbing fixed real/complex and ordered/unordered factors into the universal constant gives

\[
\boxed{
|E_{\rm vac}(b)|\le\sum_p a_pV_p(B),
\qquad
a_p=\frac{C_\vartheta}{N}
\sum_{q\ne p}\frac{n_q}{g_{pq}^3}.
}
\tag{18}
\]

Thus a large commuting internal displacement contributes no vacuum loss in this bound; only its internal commutators enter.

## Full ordinary heat trace

Let \(\omega_l>0\) be the bosonic frequencies and \(\nu_l>0\) the fermionic excitation frequencies, both listed with \(8\Delta\) real-mode multiplicity. Oscillator and Clifford diagonalization give the exact full-charge trace

\[
\operatorname{Tr}_{\rm full}e^{-\beta H_f(b)}
=e^{-\beta E_{\rm vac}(b)}
\prod_{l=1}^{8\Delta}
\frac{1+e^{-\beta\nu_l}}{1-e^{-\beta\omega_l}}.
\tag{19}
\]

No matching of individual bosonic and fermionic frequencies is assumed in (19). Their lower bounds and (18) prove

\[
\boxed{
\operatorname{Tr}_{\rm full}e^{-\beta H_f(b)}
\le\exp\!\left(\beta\sum_p a_pV_p(B)\right)
\prod_{p<q}
\coth\!\left(
\frac{\beta\sqrt{1-\vartheta}\,g_{pq}}2
\right)^{16n_pn_q}.
}
\tag{20}
\]

If \(\beta\min_{p<q}g_{pq}\ge b_0>0\), then

\[
\boxed{
\operatorname{Tr}_{\rm full}e^{-\beta H_f(b)}
\le\exp\!\left[
C_{\vartheta,b_0}\Delta+\beta\sum_p a_pV_p(B)
\right].
}
\tag{21}
\]

This includes all normal charges and all excitation levels. A Dirichlet restriction to any invariant normal domain can only decrease its heat trace by min-max. The same estimate may therefore be used before imposing any additional joint residual constraint, provided the surrounding physical comparison retains that constraint correctly.

## Sufficient center-relative condition

A simple uniform sufficient condition for (12) is

\[
\|B_{p,I}\|_{\rm op}+\|B_{q,I}\|_{\rm op}
\le\varepsilon |c_p-c_q|
\quad\text{for all }I,p\ne q,
\qquad 0<\varepsilon\le1/100.
\tag{22}
\]

Writing \(r_{pq}=|c_p-c_q|\), (14) gives

\[
g_{pq}\ge(1-3\varepsilon)r_{pq},
\qquad
\|C_{IJ,pq}\|\le2\varepsilon^2r_{pq}^2.
\tag{23}
\]

The spatial row sum bounds \(\|2\mathsf C_{pq}\|\le32\varepsilon^2r_{pq}^2\), and the finite gamma sum bounds \(\|C_{F,pq}\|\le72\varepsilon^2r_{pq}^2\). These satisfy (12) with \(\vartheta=1/2\) under (22). No common separating axis or bound on the ratio of different pair gaps is needed.

Condition (12) is more general than (22): it is stated directly in terms of the intrinsic normal inertia and internal curvature. The heat theorem does not require the internal blocks to commute or to be independently singlet.

## Transfer boundary

Equation (10) is the actual quadratic Taylor operator on the frozen intrinsic perpendicular normal plane. It includes the physical curvature cross term and the complete original fast Yukawa mass. The estimate (21) therefore removes the previous need to identify that operator with a chosen single-supercharge oscillator or with its Berry connection.

The full local Hamiltonian also contains slow derivatives, the moving normal-coordinate metric, nonlinear normal interactions, and shared residual gauge charge. Transferring its physical kinetic form to the intrinsic normal metric in (10), and controlling the higher normal terms, remain necessary. A family of pointwise frozen heat estimates does not supply those operator comparisons by itself.

Finally, the factor \(\sum_p a_pV_p\) in (21) is an internal potential cost. Its conversion to a complete slow-Hamiltonian comparison requires the separately stated relative-radius control or a compatible slow kinetic/Yukawa estimate. The quadratic theorem does not authorize subtracting a fraction of the slow potential in an unbounded chart and then calling that subtraction a temperature change.
