# SU(4) finite angular interface

Date: 2026-10-20. Batch: 066. Status: a selected exterior inverse for a finite common-leaf angular matrix, with every coupling between its coherent and massive subspaces retained. Its positive mass may have arbitrary constant rank and nonconstant positive eigenvalues. The construction needs neither a global frame for the kernel bundle nor a pairwise decomposition. Applying it to the original global return still requires its actual common-source identification and the complete matrix comparison. The unit [entry](../ENTRY.md) was reread in full. These deductions await independent review.

The input is the angular radial estimate proved in [covariant interface resolvent](su4-covariant-interface-resolvent.md). The point of this extension is to solve one finite matrix containing all angular cross terms. The [two-channel actual comparison](su4-coupled-interface-fredholm.md) is not iterated through a new operator whose product structure has been lost.

## Common angular model

Let \(\Omega_R=\{X\in\mathbb R^{18}:r=|X|>R\}\), with Dirichlet boundary, and let \(\mathbb C^N\) include the complete finite eigenspace and all retained path and Clifford coordinates of one common energy \(e\). Suppose

$$
\Gamma\in C^\infty(\mathbb S^{17};\operatorname{Herm}(N)),
\qquad \Gamma\ge0,
\qquad \operatorname{spec}\Gamma(\omega)
\subset\{0\}\cup[\gamma_*,\gamma^*],
\quad \gamma_*>0.
\tag{1}
$$

Assume the rank is constant. The spectral projections
\[
P(\omega)=1_{[\gamma_*,\infty)}(\Gamma(\omega)),
\qquad Q=1-P
\]
are smooth. Define the exact full operator

$$
\boxed{
\mathcal H=e+T\otimes I_N+\Gamma(\omega),
\qquad T=-\tfrac12\Delta_D.
}
\tag{2}
$$

The main coherent case is

$$
W(\omega)^*W(\omega)=I_k,
\qquad
\Gamma(\omega)=\gamma\bigl(I_N-W(\omega)W(\omega)^*\bigr).
\tag{3}
$$

Then \(Q=WW^*\), the mass rank is \(N-k\), and \(\gamma_*=\gamma\). An actual global source coisometry can produce this model. Independent pair incidence columns on reused rows do not in general produce (3). No independent reweighting of the original source is permitted by this statement.

Fix \(M<\gamma_*\), \(\delta=\gamma_*-M>0\), and use the relative spectral parameter \(\zeta=z-e\) with \(\operatorname{Re}\zeta\le M\). The claims below are uniform on each bounded such real window and on its admitted selected nonreal approach.

## Bundle form decomposition

The orthogonal decomposition into sections of \(Q\) and \(P\) is global even if these bundles admit no chosen global frame. Let \(A_Q\) and \(A_P\) be the Friedrichs operators associated with
\[
\tfrac12\int_{\Omega_R}|\nabla u|^2,
\qquad u=Qu\quad\text{or}\quad u=Pu,
\]
on their respective Dirichlet form domains. These forms include every derivative of the varying projection. In particular they retain the positive diagonal Born terms.

The cross form is represented on smooth bundle sections by

$$
K=QTP=r^{-2}K_{\mathbb S},
\qquad K_{\mathbb S}=Q(-\tfrac12\Delta_{\mathbb S})P.
\tag{4}
$$

As an operator from \(P\)-sections to \(Q\)-sections, \(K_{\mathbb S}\) is first order: its second derivative term is killed by \(QP=0\). It has no radial derivative because the projections are angular. Thus (2) is exactly the closed block form

$$
\mathcal H-e=
\begin{pmatrix}
A_Q&K\\K^*&A_P+\Gamma|_P
\end{pmatrix}.
\tag{5}
$$

This identity requires no claim that a varying projection preserves the free second-order operator domain. Its first form domain is preserved by the smooth angular projections on \(r>R\).

Put
\[
R_m(\zeta)=(A_P+\Gamma|_P-\zeta)^{-1}.
\]
The massive form is at least \(A_P+\gamma_*\). Therefore

$$
\|R_m\|\le\delta^{-1},\qquad
\|A_P^{1/2}R_m\|\le(2\sqrt\delta)^{-1}.
\tag{6}
$$

For the second estimate, use \(A_P\le A_P+\Gamma|_P-\gamma_*\) and spectral calculus for the full massive operator. Commutation of \(A_P\) with \(\Gamma\) is unnecessary. The family \(R_m\) is norm holomorphic throughout the massive gap.

## Explicit angular estimate

Write \(A_{Q,\mathbb S}\) for the angular Friedrichs operator with form \(\tfrac12\int|\nabla_{\mathbb S}u|^2\) on \(Q\)-sections, and put

$$
B_Q=(2A_{Q,\mathbb S}+64)^{1/2}\ge8.
\tag{7}
$$

It has a discrete spectral resolution on the compact sphere. For an angular eigenvalue \(\nu^2\) of \(B_Q^2\), the radial unitary transform turns \(2A_Q\) into
\[
-\partial_r^2+\frac{\nu^2-1/4}{r^2}.
\]
This is the same scalar radial problem as in the two-channel angular estimate; the eigenvector may be a bundle section without altering that problem.

Let
\[
R_Q(\zeta)=(A_Q-\zeta)^{-1},
\qquad \mathcal Q_\zeta=r^{-1}R_Q(\zeta)r^{-1}.
\]
The outgoing-conjugated radial multiplier gives, mode by mode,
\[
X^2+(\nu^2-1/4)Y^2\le4FX,
\]
where \(Y=\|u/r\|\), \(F=\|rf\|\), and \(X\) is the outgoing-conjugated radial derivative norm. The Dirichlet inner-boundary term has the favorable sign. Optimizing in \(X\), then summing angular modes, proves

$$
\boxed{
\|\mathcal Q_\zeta\|\le C_0=\frac4{\sqrt{255}},
\qquad
\|B_Q\mathcal Q_\zeta\|
=\|\mathcal Q_\zeta B_Q\|
\le C_1=\frac{32}{\sqrt{255}}.
}
\tag{8}
$$

These are the admitted selected estimates, including the zero Green limit. The same radial kernels give strong continuity first on compact radial data with finitely many angular modes; (8) then extends it to all data. The reflected adjoints have the same continuity.

The second bound in (8) is essential. A generic critical first-graph estimate alone does not supply the small feedback below. Here the complete angular graph is bounded uniformly and the cross operator has no radial derivative.

Choose finite constants \(d_Q,b,c\) such that

$$
\begin{aligned}
\|K_{\mathbb S}^*B_Q^{-1}\|&\le d_Q,\\
\|K_{\mathbb S}v\|
&\le b\|\nabla_{\mathbb S}v\|+c\|v\|,
\qquad v=Pv.
\end{aligned}
\tag{9}
$$

Smoothness on the compact sphere supplies these constants. Equations (6), (8), and (9) give

$$
\begin{aligned}
\|K^*R_Qr^{-1}\|,
\ \|r^{-1}R_QK\|
&\le\alpha_R:=\frac{C_1d_Q}{R},\\
\|r^{-1}K_{\mathbb S}R_m\|,
\ \|R_mr^{-1}K_{\mathbb S}^*\|
&\le\beta_R:=\frac b{\sqrt{2\delta}}+\frac c{R\delta}.
\end{aligned}
\tag{10}
$$

For example \(K^*R_Qr^{-1}=r^{-1}K_{\mathbb S}^*\mathcal Q_\zeta\); the factor \(R^{-1}\) follows from (8) and the actual angular structure. For the massive estimate, \(\|r^{-1}\nabla_{\mathbb S}v\|\le\sqrt2\|A_P^{1/2}v\|\). These are bounds for the exact bundle operators, with all connection coefficients retained.

## Selected inverse

The massive feedback has the bounded factorization

$$
\begin{aligned}
T_m&=R_mK^*R_QK\\
&=(R_mr^{-1}K_{\mathbb S}^*)
\mathcal Q_\zeta K_{\mathbb S}r^{-1},\\
\|T_m\|&\le\kappa_R:=\alpha_R\beta_R.
\end{aligned}
\tag{11}
$$

Choose the fixed exterior radius so that \(\kappa_R<1\). This can be done for every fixed angular matrix and positive gap. Alternatively one may increase the originally authorized mass while keeping a positive window gap. This choice applies to the common angular comparator only.

Then

$$
\mathcal B_m=(1-T_m)^{-1}R_m,
\qquad
\|\mathcal B_m\|\le\frac1{\delta(1-\kappa_R)}.
\tag{12}
$$

Exact block elimination at nonreal energy identifies

$$
\begin{aligned}
\mathcal R_{QQ}&=R_Q+R_QK\mathcal B_mK^*R_Q,\\
\mathcal R_{QP}&=-R_QK\mathcal B_m,\\
\mathcal R_{PQ}&=-\mathcal B_mK^*R_Q,\\
\mathcal R_{PP}&=\mathcal B_m
\end{aligned}
\tag{13}
$$

with the actual resolvent of (2). The uniformly convergent Neumann series and (8)–(10) provide its selected limits. In particular,

$$
\boxed{
\|r^{-1}\mathcal R(\zeta)r^{-1}\|\le C,
\qquad
\|P\mathcal R(\zeta)P\|
\le\frac1{\delta(1-\kappa_R)}.
}
\tag{14}
$$

The constants depend on the full angular matrix; the number of rows does not require separate inverses. The selected family and its reflected adjoint are strongly continuous, including through \(\zeta=0\). The same weighted energy argument as in the two-channel construction gives the critical form-dual-to-form map. These statements do not assert uniqueness among arbitrary weighted distributional homogeneous solutions without the selected boundary convention.

At zero, the exact original form supplies the independent stronger statement

$$
\mathcal H-e\ge32r^{-2}I_N.
\tag{15}
$$

Since scalar radial weights commute with every angular projection and with \(\Gamma\), conjugation loses only \(a^2\|r^{-1}u\|^2/2\) in the real part. Bounded-weight testing yields

$$
\boxed{
\|r^{a-1}(\mathcal H-e)^{-1}r^{-a-1}\|
\le\left(32-\frac{a^2}{2}\right)^{-1},
\qquad |a|<8.
}
\tag{16}
$$

This is the form-selected zero inverse. It does not require a global frame or a bound on the angular derivatives.

The unweighted massive compression is norm continuous at zero. Indeed, for \(u_\zeta=\mathcal R(\zeta)(0,g)\), (10)–(14) bound \(r^{-1}u_\zeta\) and \(Pu_\zeta\) by \(C\|g\|\). Testing the original positive form with a radial weight supported beyond \(L\) gives
\[
\|1_{r>2L}K^*Qu_\zeta\|
\le C\bigl(\sqrt{|\operatorname{Re}\zeta|}+L^{-1}\bigr)\|g\|.
\]
All coefficients of \(K^*\) are angular first-order coefficients divided by \(r^2\). Local elliptic compactness and the difference equation give operator-norm convergence of its remaining bounded-region part. The massive equation
\[
Pu_\zeta=R_m(\zeta)(g-K^*Qu_\zeta)
\]
then gives the stated unweighted norm continuity. This is a finite-leaf local elliptic argument, not compactness from a cutoff in an unrestricted child variable.

## Exact global application requirement

For an original coherent isometry \(W\), the mass matrix in (3) solves the entire finite common-leaf angular comparator. In particular all cross terms in \(I-WW^*\) are already present in (2). A source rotation such as the existing global Householder construction is one way to write this same operator in a frame; its derivatives must remain in the kinetic form.

To transfer this result to a global actual operator, collect the actual critical source maps into one row \(J\), and form the full matrix
\[
B(z)=J^*R_{\rm product}(z)J.
\]
The comparison needed by the source Fredholm argument is the full matrix statement

$$
B(z)-B_f(z)\quad\text{is compact and norm continuous},
\tag{17}
$$

with every critical cross entry and every full child retained. The same source algebra as in the two-channel case then gives
\[
F_f^{-1}F=1+F_f^{-1}(B-B_f)C
\]
and the reflected compact-test border. A finite number of entries makes their already proved compactness summable; it does not prove those entries compact.

When two actual maps enter the same complete product row, (17) includes the cross sandwich
\[
w_iU_i^*R_L(z)U_jw_j.
\]
Diagonal pair comparisons alone do not determine it. A common coherent fine atlas can prove it by an actual aligned cross comparison, or by polarization when the admitted comparison theorem applies to every corresponding linear combination of columns. An abstract polarization of only separately established diagonal statements is insufficient.

Likewise, after one exact pair compression, the intermediate principal is a coupled operator, so its complete-product spectral representation is generally unavailable. Applying the old pair theorem to that new principal would require a new hypothesis. Exact staged Schur elimination is allowed, but it must carry every intermediate cross block.

There is a further distinction between the compressed source candidate and the physical return. In the flat matched test, take a common physical isometry \(I_0\), two scalar angular weights \(c^2+s^2=1\), and
\[
D=I_0[c,s],\qquad
J=\sqrt\gamma(c,s)^{\mathsf T},\qquad
K=\sqrt\gamma(-s,c)^{\mathsf T}.
\]
The geometric matching defect and Gram discrepancy vanish. If
\[
M=1-\gamma(T+\gamma-z)^{-1},
\]
then the compressed candidate is
\[
M_J=cMc+sMs,
\]
while the physical return is \(M\). Their exact difference is
\[
M_J-M=c[M,c]+s[M,s].
\]
The synthesis current still contains \(I_0([T,c],[T,s])\), which has only one spatial gain. Its original resolvent term restores the difference above. The coherent physical column instead satisfies \(D_{\rm coh}=I_0(c^2+s^2)=I_0\), where that current cancels before assigning a remainder class. Thus even exact geometric matching does not identify the compressed interface inverse with the physical return. Solving (2) does not remove this separate coherent-current step.

Consequently (2)–(16) close the finite angular free-model requirement for an actual constant-rank coherent source network. They do not construct its physical matching in deep regions, assign the common model to a rank-changing arbitrary source contraction, or replace (17) with a finite-cover assertion. Those are separate concrete inputs to the global reflected return.
