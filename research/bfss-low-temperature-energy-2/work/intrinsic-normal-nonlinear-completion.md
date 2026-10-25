# Intrinsic normal nonlinear completion

The complete higher normal potential and original linear normal Yukawa term admit an excitation comparison with the physical quadratic oscillator at a noncommuting block background. The cubic annihilation identity has exactly zero divergence. Noncommuting frequencies do not produce a divergence correction, because they preserve each block pair and the cubic triangle in that pair contains no variable from the same pair.

The resulting remainder is proportional to the rank defect divided by the squared normal gap, together with the already established physical vacuum debt. The slow Hamiltonian can be retained unchanged when this frozen normal form inequality is inserted into a compatible bundle kinetic comparison. The [entry](../ENTRY.md) was read in full, and the Markdown style skill was applied. This new deduction has not undergone independent review. Its moving-coordinate limitation is stated below.

## Physical frozen expansion

Use the notation and original normalization of [physical normal quadratic heat](physical-normal-quadratic-heat.md). A rank-\(n\) block, at ambient coupling \(N\ge n\), is split into children of ranks \(n_p\), and

\[
b_I=\bigoplus_p(c_{p,I}I+B_{p,I}),
\qquad
\Delta=n^2-\sum_p n_p^2.
\tag{1}
\]

Let \(\mathcal H_b=\ker\mathcal G_b^*\) be its real intrinsic offblock normal plane, of dimension \(8\Delta\). All coefficients in this section are frozen at \(b\). Its complete physical quadratic matrix is

\[
A_H=P_b(M\otimes I_9+2\mathsf C)P_b\big|_{\mathcal H_b},
\qquad
\Omega=\sqrt{A_H}\succeq sI>0,
\tag{2}
\]

where the real form of the spatial curvature matrix is understood. The linear bracket map \(L_b\) obeys

\[
L_b^*L_b\big|_{\mathcal H_b}
=A_H-C_H,
\qquad C_H=P_b\mathsf C P_b\big|_{\mathcal H_b}.
\tag{3}
\]

Set \(x=\sqrt N Y\). Write \(Q(x)_{IJ}=N^{-1/2}[x_I,x_J]_R\), with the Hermitian bracket \([u,v]_R=-i[u,v]\). The exact normal expansion is

\[
\begin{aligned}
V_N(b+Y)&=V_N(b)+V_2(b;Y)+V_3(b;Y)+V_4(Y),\\
V_2&=\frac12\langle x,A_Hx\rangle,\\
V_3&=\langle L_bx,Q(x)\rangle,\\
V_4&=\frac12|Q(x)|^2.
\end{aligned}
\tag{4}
\]

The linear term vanishes by block orthogonality. Equation (4) retains the background-curvature cross term inside \(A_H\). The original Yukawa operator splits exactly as

\[
F(b+Y)=F_{\rm slow}(b)+F_{\rm fast}(b)+F(Y).
\tag{5}
\]

Here \(F(Y)\) acts on the complete inherited rank-\(n\) fermion module, including fast-internal mixing.

Define

\[
\begin{aligned}
K_B&=-\tfrac12\Delta_x+\tfrac12\langle x,\Omega^2x\rangle
-\tfrac12\operatorname{Tr}\Omega\succeq0,\\
H_f(b)&=K_B+K_F+E_{\rm vac}(b),\qquad K_F\succeq0,\\
H_{\rm normal}(b)&=H_f(b)+V_3+V_4+F(Y).
\end{aligned}
\tag{6}
\]

The internal fermions may be retained throughout as part of the same module. They are not constrained to a separate singlet sector.

## Exact cubic annihilation identity

Let

\[
\mathcal A=\nabla_x+\Omega x,
\qquad
h(x)=\Omega^{-1}P_bL_b^*Q(x),
\qquad
\kappa=1+\frac{\|C_H\|}{s^2}.
\tag{7}
\]

Equations (2)–(3) imply

\[
\|L_bP_b\Omega^{-1}\|^2
=\|I-\Omega^{-1}C_H\Omega^{-1}\|
\le\kappa,
\qquad
|h(x)|^2\le2\kappa V_4(x).
\tag{8}
\]

Also \(\langle\Omega x,h(x)\rangle=V_3(x)\). The divergence is exactly zero:

\[
\boxed{\operatorname{div}_{\mathcal H_b}h=0.}
\tag{9}
\]

To prove (9), decompose the real offblock space into its unordered child pairs. For \(p\ne q\), the \((p,q)\) component of \([Y_I,Y_J]\) is a sum through third children \(r\ne p,q\), because \(Y_{pp}=Y_{qq}=0\). It is independent of every real variable in the entire \((p,q)\) pair. The operators \(L_b^*\), \(P_b\), and \(\Omega^{-1}\) preserve that pair, even when \(b\) is noncommuting inside its children. Diagonal-block outputs of \(Q\) are killed by the offblock projection. Thus each output pair of \(h\) is independent of every coordinate in that same pair. The trace of its derivative is zero in any orthonormal basis chosen pair by pair.

This argument requires no scalar spatial frequency within a pair. It also shows why differentiating \(\Omega\) with respect to the slow background is irrelevant to (9): the derivative in (9) is a normal derivative with \(b\) fixed.

On the compact smooth normal core, integration by parts now gives

\[
\boxed{
V_3=\tfrac12(\mathcal A^*h+h^*\mathcal A),
\qquad K_B=\tfrac12\mathcal A^*\mathcal A.
}
\tag{10}
\]

Consequently, for every \(\delta>0\),

\[
\boxed{
V_3+V_4\succeq
-\delta K_B-(\kappa/\delta-1)V_4.
}
\tag{11}
\]

There is no vacuum-energy remainder in this cubic step.

## Complete nonlinear form

On the convex Dirichlet tube

\[
\mathcal T_K(b)=
\{Y\in\mathcal H_b:\max_I\|Y_I\|_{\rm op}<K\},
\qquad K>0,
\tag{12}
\]

the [physical normal excitation bound](physical-normal-excitation-bound.md) proves

\[
\begin{aligned}
V_4&\preceq4096\frac{n\Delta}{Ns^2}
+192\frac{K^2}{s^2}K_B,\\
\pm F(Y)&\succeq-\eta K_B
-4032\frac{n\Delta}{N\eta s^2},\qquad\eta>0.
\end{aligned}
\tag{13}
\]

The second inequality uses the complete offblock current square. It introduces no absolute internal width cost and applies to every fast charge and excitation level.

Choose \(0<\delta<1\), \(\eta>0\), and put

\[
\begin{aligned}
\lambda&=\delta+\eta
+\frac{192\kappa K^2}{\delta s^2}<1,\\
E_{\rm int}&=
\left(\frac{4096\kappa}{\delta}+\frac{4032}{\eta}\right)
\frac{n\Delta}{Ns^2}.
\end{aligned}
\tag{14}
\]

Using the slightly larger coefficient \(\kappa/\delta\) for the negative quartic in (11), equations (6), (11), and (13) give

\[
H_{\rm normal}(b)\succeq H_f(b)-\lambda K_B-E_{\rm int}.
\]

The exact excitation identity in (6) then yields

\[
\boxed{
H_{\rm normal}(b)
\succeq(1-\lambda)H_f(b)
+\lambda E_{\rm vac}(b)-E_{\rm int}.
}
\tag{15}
\]

If \(D_b\ge|E_{\rm vac}(b)|\), the convenient consequence is

\[
\boxed{
H_{\rm normal}(b)
\succeq(1-\lambda)H_f(b)-\lambda D_b-E_{\rm int}.
}
\tag{16}
\]

All forms in (15)–(16) have the same frozen Dirichlet domain. The coefficient loss multiplies the complete physical fast quadratic Hamiltonian. Its curvature vacuum debt has been retained explicitly.

Under the quadratic stability assumptions
\(M\succeq g^2I\), \(\|2\mathsf C\|,\|C_F\|\le\vartheta g^2\), one may use

\[
s=\sqrt{1-\vartheta}\,g,
\qquad
\kappa\le1+\frac{\vartheta}{2(1-\vartheta)},
\qquad
D_b=\sum_p a_pV_p,
\quad
a_p=\frac{C_\vartheta}{N}
\sum_{q\ne p}\frac{n_q}{g_{pq}^3}.
\tag{17}
\]

No large-gap ratio is required. For example, writing \(\rho=K/s\) and choosing
\(\delta=\eta=14\sqrt\kappa\,\rho\), one obtains

\[
\lambda\le42\sqrt\kappa\,\rho,
\qquad
E_{\rm int}\le581\sqrt\kappa\,
\frac{n\Delta}{NKs}.
\tag{18}
\]

Thus \(0<K/s\le(84\sqrt\kappa)^{-1}\) leaves at least half of the physical quadratic operator. The normal width may grow proportionally to the gap.

## Frozen heat consequence

Let \(D_{\rm slow}\) be the dimension of the explicitly retained internal fermion factor. Min–max, enlargement of the Dirichlet oscillator to the full normal plane, and the exact quadratic heat formula imply

\[
\boxed{
\operatorname{Tr}e^{-\beta H_{\rm normal}^D(b)}
\le D_{\rm slow}\,
e^{\beta(D_b+E_{\rm int})}
\prod_{p<q}
\coth\left(
\frac{\beta(1-\lambda)\sqrt{1-\vartheta}\,g_{pq}}2
\right)^{16n_pn_q}.
}
\tag{19}
\]

The vacuum debt in (19) has coefficient one: the debt \(\lambda D_b\) in (16) and the quadratic heat debt \((1-\lambda)D_b\) add to \(D_b\). The same conclusion follows directly from (15) using the signed exact vacuum energy. All fast charges and excitation levels are included.

The factor \(D_{\rm slow}\) in this frozen trace is a finite spectator multiplicity. It is not an interacting slow partition function. In an actual slow-coordinate problem, (16) is the useful form statement: one adds the retained slow kinetic, potential, and Yukawa terms to both sides before making any justified physical heat comparison.

## Moving-coordinate boundary

The result closes every higher normal multiplication term at fixed \(b\), including the original Yukawa term. It does not compare a flat scalar-center plane \(\mathcal H_c\) with the moving intrinsic plane \(\mathcal H_b\). Simply dropping the eliminated Coulomb momentum square and treating those planes as isometric can change the quadratic bosonic zero point even at commuting internal backgrounds.

There is a geometric way to retain the exact intrinsic normal kinetic coefficient. On the bundle \(\mathcal G_b^*Y=0\), a tangent vector has the covariant form

\[
\delta Y=Z+S_Y\delta b,
\qquad
Z\in\mathcal H_b,
\qquad
S_Y\delta b=-\mathcal G_bM^{-1}(\delta\mathcal G_b)^*Y
\in\operatorname{ran}\mathcal G_b.
\tag{20}
\]

The slow block-diagonal vector \(\delta b\), horizontal offblock vector \(Z\), and vertical offblock vector \(S_Y\delta b\) are mutually orthogonal. Therefore the ambient induced tangent metric is exactly

\[
\boxed{
|\delta(b+Y)|^2
=|Z|^2+|\delta b|^2+|S_Y\delta b|^2,
\qquad
\|S_Y\|\le6K/g.
}
\tag{21}
\]

For the bound, use \(\|\mathcal G_bM^{-1}\|\le g^{-1}\) and
\(\|\sum_I[\delta b_I,Y_I]_R\|\le6K|\delta b|\). Thus the inverse induced metric has the normal coefficient exactly one and its slow covariant coefficient is at least \((1+36K^2/g^2)^{-1}\). Restricting an ambient gradient to this tangent space supplies that kinetic lower bound before the physical orbit density is conjugated; the remaining ambient gradient component is a nonnegative square containing the gauge constraint.

Equation (21) identifies a useful kinetic structure, not yet a complete operator transfer. The actual orbit-plus-bundle density, its scalar half-density term, and the slow covariant connection must still be controlled. The multiplication estimate (16) can be inserted once those terms have been retained. No factorization of the shared residual singlet condition follows from this note.
