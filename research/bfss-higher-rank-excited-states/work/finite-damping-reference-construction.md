# Finite damping reference construction

Date: 2026-10-20. Batch: 065. Status: a constructive replacement for the unspecified finite-rank atom-lifting choice in a threshold reference. An explicitly selected finite family of compact physical modes and an explicitly chosen imaginary coefficient give a numerical reference inverse bound from an exterior estimate with a compact core term. The local constants below come directly from BFSS coefficients. A numerical exterior constant for the unrestricted child continuum is still missing, so this does not evaluate the threshold-return certificate or produce a physical eigenstate.

The unit [entry](../ENTRY.md) was read in full. This is a new construction, not a repetition of an earlier verification. Its purpose is to isolate and reduce the independent inputs left by [threshold return finite certificate](threshold-return-finite-certificate.md). The reference in this note is dissipative. The original physical Hamiltonian remains selfadjoint, and the imaginary perturbation must be removed by the exact return identity.

## Exterior datum

Fix the actual complete opening embedding $I$ at a child threshold $\tau$, a positive opening shift $\gamma$, and

$$
H_\gamma=H_3+\gamma II^*.
\tag{1}
$$

The shift and the real energy interval $J$ are chosen so that the opening under consideration is shifted out of $J$ and no other shifted or unshifted child threshold lies in $J$. Actual child eigenvalue and gap enclosures are needed to implement that choice.

Fix $s>1/2$, write

$$
U=\|\rho^{-s}u\|_2,\qquad
F_0=\|\rho^s(H_\gamma-z)u\|_2,\qquad
\rho=\langle X\rangle,
\tag{2}
$$

and let $\chi$ be a real physical invariant cutoff, $0\le\chi\le1$, supported in $|X|<R$. The independent exterior input is a number $C_{\rm ext}$ such that

$$
\boxed{
U\le C_{\rm ext}\bigl(F_0+\|\chi u\|_2\bigr),
\qquad
\operatorname{Re}z\in J,\quad0<\operatorname{Im}z\le1.
}
\tag{3}
$$

This estimate retains the compact core and does not exclude an atom of $H_\gamma$. It is therefore a weaker input than a reference limiting absorption bound with that term removed. An exterior inverse with certified reconstruction and collar constants, or a quantitative current estimate retaining its compact remainder, can supply (3). Its numerical value is not supplied merely by the qualitative existence of such an estimate.

The following construction removes the core term in (3) without locating any atom of $H_\gamma$ and without choosing a generic real perturbation parameter.

## Local coefficient bound

On the full physical coordinate space,

$$
H_3=-\frac12\Delta_X+V_4(X)+V_F(X),
\qquad
V_4\ge0,\qquad
\|V_F(X)\|\le v_F|X|.
\tag{4}
$$

One explicit choice is

$$
v_F=\left(\sum_{\mu=1}^{72}\|Y_\mu\|^2\right)^{1/2},
\qquad V_F(X)=\sum_{\mu=1}^{72}X_\mu Y_\mu.
\tag{5}
$$

The fixed fermion matrices can be bounded by sums of their Clifford coefficients, as in [BFSS entry residual certificate](bfss-entry-residual-certificate.md). No numerical spectral data enter this local estimate.

Put

$$
r_R=\sqrt{1+R^2},\qquad
a_\chi=\|\nabla\chi\|_\infty,\qquad
E_*=\max\{0,\sup J\}.
\tag{6}
$$

Also supply a geometric weighted embedding bound

$$
\|II^*\|_{\mathcal H_{-s}\to\mathcal H_{-s}}\le C_{I,s}.
\tag{7}
$$

For an actual cut channel embedding, this follows from its bounded Gram operator and comparability of physical and center weights on its support. It concerns a fixed complete embedding, not a finite approximation to an unrecognized child eigenspace.

For $g_0=(H_\gamma-z)u$, the localized form identity gives

$$
\begin{aligned}
\frac12\|\nabla(\chi u)\|_2^2
&\le
(\operatorname{Re}z+v_FR)\|\chi u\|_2^2
+|\langle\chi^2u,g_0\rangle|\\
&\quad+
\gamma|\langle\chi^2u,II^*u\rangle|
+\frac12\|(\nabla\chi)u\|_2^2.
\end{aligned}
\tag{8}
$$

The nonnegative quartic term has been discarded. Weighted duality and (7) imply

$$
\|\nabla(\chi u)\|_2^2\le D\,U^2+2UF_0,
\qquad
D=r_R^{2s}\left(2E_*+2v_FR+2\gamma C_{I,s}+a_\chi^2\right).
\tag{9}
$$

In particular,

$$
\boxed{
\|\nabla(\chi u)\|_2\le L\,U+F_0,
\qquad L=\sqrt{D+1}.
}
\tag{10}
$$

This estimate uses the BFSS differential form and bounded embedding geometry. It does not involve a near-spectrum inverse.

## Explicit finite observation

On an invariant ball $\Omega$ containing the support of $\chi$ in its interior, let $\Pi_\Lambda$ be the spectral projection of the physical Dirichlet operator $-\Delta_\Omega$ onto eigenvalues at most $\Lambda$. Retain the full Gauss-physical fermion fiber. The projection has finite rank $m$. A fixed ordinary rotational sector may also be imposed, since it commutes with the invariant cutoff and kinetic operator.

Let $j_\Lambda:\mathbb C^m\to L^2(\Omega)$ be an orthonormal parametrization of its range, extended by zero, and set

$$
B=\chi j_\Lambda,\qquad
\|B\|_{\mathbb C^m\to\mathcal H_s}\le C_B:=r_R^s.
\tag{11}
$$

These are explicit compact physical columns; they need not approximate eigenvectors of $H_3$. Since $\chi u\in H^1_0(\Omega)$,

$$
\|\chi u\|_2
\le\|B^*u\|+\Lambda^{-1/2}\|\nabla(\chi u)\|_2.
\tag{12}
$$

Choose a finite cutoff with

$$
\theta:=\frac{C_{\rm ext}L}{\sqrt\Lambda}<1.
\tag{13}
$$

Substituting (10) and (12) into (3) yields the full-space observation estimate

$$
\boxed{
U\le a F_0+b\|B^*u\|,
\qquad
a=\frac{C_{\rm ext}(1+\Lambda^{-1/2})}{1-\theta},
\quad
b=\frac{C_{\rm ext}}{1-\theta}.
}
\tag{14}
$$

The bound is on every physical input, not only the computed finite columns. There is no unknown spectral projection in $B$ or in the kinetic cutoff (13).

## Damping parameter and inverse

For the upper physical half-plane, define the bounded finite-rank perturbation

$$
H_{\rm d}=H_\gamma-i\kappa BB^*,
\qquad\kappa>0.
\tag{15}
$$

It is maximal dissipative, so its resolvent exists for $\operatorname{Im}z>0$. Let $g=(H_{\rm d}-z)u$ and $F=\|\rho^sg\|_2$. The imaginary-part identity is

$$
\kappa\|B^*u\|^2+\operatorname{Im}z\,\|u\|_2^2
=-\operatorname{Im}\langle u,g\rangle
\le UF.
\tag{16}
$$

Also $F_0\le F+\kappa C_B\|B^*u\|$. Equation (14) therefore gives

$$
U\le aF+(b+a\kappa C_B)\sqrt{\frac{UF}{\kappa}}.
\tag{17}
$$

Solving the scalar quadratic inequality proves the explicit estimate

$$
\boxed{
\|\rho^{-s}(H_{\rm d}-z)^{-1}\rho^{-s}\|
\le
\left[
\frac{q+\sqrt{q^2+4a}}2
\right]^2,
\qquad
q=\frac{b+a\kappa C_B}{\sqrt\kappa}.
}
\tag{18}
$$

The right side is minimized within this estimate by the specified value

$$
\boxed{
\kappa=\frac{b}{aC_B},\qquad
C_{\rm d}:=
\left(\sqrt{abC_B}+\sqrt{abC_B+a}\right)^2.
}
\tag{19}
$$

Thus the reference family, its finite columns, its perturbation coefficient and its weighted inverse constant have all been selected constructively from (3) and local coefficient data. No exceptional real parameter has to be found or avoided.

For the lower half-plane use $H_{\rm d}^*=H_\gamma+i\kappa BB^*$ and the adjoint estimate. Existence and continuity of real boundary maps can then be obtained in the actual outgoing reference class using its existing exterior construction and (14)–(16); the present calculation already supplies the uniform nonreal weighted norm needed for that passage. It does not claim norm continuity at a critical free endpoint.

The threshold source formulas use form-source inverses as well as $L^2$ weighted inverses. Their upgrade can use a fixed negative resolvent rather than another near-spectrum estimate. If $R_\mu=(H_{\rm d}+\mu)^{-1}$, the exact identity

$$
(H_{\rm d}-z)^{-1}
=R_\mu+(z+\mu)R_\mu^2
+(z+\mu)^2R_\mu(H_{\rm d}-z)^{-1}R_\mu
\tag{20}
$$

transfers (18) to those spaces once weighted form bounds for $R_\mu$ have been certified. These negative-energy bounds use coercivity, the charge product rule, the known weighted embedding and the finite columns. They remain part of the coefficient calculation; (18) alone is not being relabeled a form-source estimate.

## Exact return use

The damping must be removed exactly before drawing a conclusion about the original physical Hamiltonian. Define

$$
\mathcal T=(\sqrt\gamma I,\sqrt\kappa B),
\qquad
\mathcal J=\operatorname{diag}(1,-i).
\tag{21}
$$

Then $H_{\rm d}=H_3+\mathcal T\mathcal J\mathcal T^*$ and, wherever the indicated inverses exist,

$$
(H_3-z)^{-1}
=G_{\rm d}
+G_{\rm d}\mathcal T
\bigl(1-\mathcal J\mathcal T^*G_{\rm d}\mathcal T\bigr)^{-1}
\mathcal J\mathcal T^*G_{\rm d},
\qquad
G_{\rm d}=(H_{\rm d}-z)^{-1}.
\tag{22}
$$

This is the exact bounded perturbation identity. The finite coordinate is retained. The opening shift is still $\gamma$, so its massive normalization remains available.

The selfadjoint reference formulas in [smooth opening return elimination](smooth-opening-return-elimination.md) cannot be copied with an unchanged reflected adjoint. The left identities now use the paired reference $H_{\rm d}^*$, while the right identities use $H_{\rm d}$. Their source defects include $-i\kappa BB^*J_d$ and its adjoint. The columns are compact and have all finite spatial moments, so this change does not lose the weighted source gain. Completing this paired algebra would give a new exact bordered return, with coefficient bounds obtained from (18), (20), and the explicit dressing and column norms. No claim that the older return matrix is numerically certified by (18) is made.

In particular, the former freely chosen reference inverse constant is not independent once (3) is known. The remaining difficult numerical quantity has been moved to an exterior estimate that does not require parent atom removal.

## Unrestricted exterior obstacle

For all ordinary angular types, the current construction of (3) encounters the continuous SU(2) child. Its averaged compact current defect is controlled by actual source spectral concentrations. In the notation of [SU(2) current window certificate](su2-current-window-certificate.md), the finite estimate contains

$$
\epsilon_{\rm core}
+\sum_\ell|\kappa_\ell|
\sqrt{U_\ell(\delta)+\frac4{T^2\delta^2}}.
\tag{23}
$$

The spatial and kinetic approximation errors in $\epsilon_{\rm core}$ can be obtained from coefficient bounds. The numbers $U_\ell(\delta)$ require finite-domain source-weighted spectral sums and any actual atom weights that must be subtracted. A child point gap tells where atoms are absent; it does not upper bound concentration of the continuous source measure in such a gap. A bound on finitely many polynomial moments likewise has not supplied that concentration estimate.

This identifies the independent missing computation for the unrestricted route: a certified bound for the finite family of actual child source measures at a resolution making (23) smaller than the positive current margin. The [compact source window construction](compact-source-spectral-window-certificate.md) makes those measurements accessible through bounded-domain spectral data with an explicit propagation error. It does not prove their smallness from their existence. No such measurements are evaluated in this note.

There is also an earlier threshold input: the complete actual child eigenspace at $\tau$ and the neighboring child gaps must be specified before $I$ in (1) is a numerical operator. The finite damping construction removes unknown parent reference atoms, not unknown child threshold data.

## Symmetry option

A fixed ordinary SU(3) type with $\lambda_3>4$ removes the continuous-child part of this particular obstacle. Every retained binary channel then has internal ordinary third row $\mu_3\ge\lambda_3-2>2$, where the SU(2) sector is compact. The [global exterior Feshbach construction](global-exterior-feshbach.md) consequently uses finitely many retained discrete child states below a fixed energy, an exact gapped complement, and a small exterior return. Certified child eigenvalue, eigenfunction and moment enclosures are still required, but a continuous-child averaging rate is no longer an input.

A concrete boundary-of-range candidate is

$$
\lambda=(9/2,9/2,9/2,9/2),
\qquad \lambda_3-2=5/2>2.
\tag{24}
$$

The Weyl dimension formula gives $\dim V_\lambda=416416$. This is a representation dimension, not the number of numerical unknowns: one can work on its exact multiplicity space. The dimension was evaluated by the finite rational product

$$
\dim V_\lambda
=\prod_{i=1}^4\frac{\lambda_i+\varrho_i}{\varrho_i}
\prod_{i<j}
\frac{(\lambda_i+\varrho_i)^2-(\lambda_j+\varrho_j)^2}
{\varrho_i^2-\varrho_j^2},
\qquad
\varrho=(7/2,5/2,3/2,1/2).
\tag{25}
$$

This specifies an ordinary sector for a future calculation; no claim of nonemptiness at a selected trial energy, optimal computational size, or completed spectral calculation is made. At this label the bounded-core problem still has 72 bosonic coordinates before gauge and rotational reduction. The full SU(3) fermion fiber has dimension $2^{64}$ before symmetry reduction. The child problem has 27 bosonic coordinates and fermion dimension $2^{24}$ before reduction. Finite moment evaluation can avoid expanding those fibers, but by itself does not enclose the omitted spectrum or the exterior channel data.

An ordinary sector is not closed under every normalized supercharge. The factor-256 nullity improvement for the complete physical return must therefore not be imposed on this isolated ordinary block. It requires the complete Clifford-invariant physical space, or separately justified multiplicities in an exactly restricted superspin return.

The concrete progress is the explicit finite damping reference (11), (13), (15), (19), together with the local BFSS constant (9). The remaining unrestricted input is the actual child source concentration in (23), plus complete threshold data. The high ordinary sector (24) offers a route through discrete child spectral computation, but no numerical witness or evaluated absence inequality has been obtained.
