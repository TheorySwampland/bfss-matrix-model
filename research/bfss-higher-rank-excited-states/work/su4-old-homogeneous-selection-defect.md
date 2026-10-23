# SU(4) old homogeneous selection defect

Date: 2026-10-23. Batch: 089. Status: conditional on a visible original positive child eigenvector, genuine nonreal Hilbert-source families approach a nonzero homogeneous complete old field while their full old residual tends to zero in the supplied negative mixed graph. A correction using the unchanged modified-child point block handles a coincident reference atom. The construction retains the original massive/probe reconstruction and the full global source constraints with zero global field. Strong convergence of the old residual in the positive selected-source norm instead forces the complete old field to vanish. No existence of a positive SU(3) eigenstate is asserted. The unit [entry](../ENTRY.md) was reread in full. These deductions await independent review.

## Fixed original point branch

Keep the unchanged original source and reference:
\[
H=H_3,\qquad C=C_3=(\sqrt\gamma I_3,B_3),\qquad
h=H+CC^*,\qquad L=H+T_y,\qquad K=h+T_y,
\qquad y\in\mathbb R^9.
\]
Assume, for this conditional result, that the actual original child has a visible positive eigenvector at an open spectator energy:
\[
0<\lambda<E,\qquad
\ker(H-\lambda)\not\subset\ker C^*.
\tag{1}
\]
The fixed reference is not changed. Its positive point eigenspace at \(\lambda\), if present, is finite dimensional by the established compact Mourre construction in [inherited threshold reference](su4-inherited-threshold-reference.md), equations (2)–(4). For the full normalized reconstruction below, \(\lambda\) also lies in an admitted shifted-energy region of the original massive and genuine-fast columns. No boundary bound for the complete child inverse is included in that condition.

Write
\[
P=\mathbf1_{\{\lambda\}}(h),\qquad
\mathscr D=\operatorname{Ran}P\cap\ker C^*.
\]
Every \(d\in\mathscr D\) also satisfies \(Hd=\lambda d\). Remove the orthogonal \(\mathscr D\)-component of a visible original eigenvector and normalize the result. Thus choose
\[
H\phi=\lambda\phi,\qquad \|\phi\|=1,\qquad
\phi\perp\mathscr D,\qquad
q=C^*\phi\ne0,\qquad p=P\phi.
\tag{2}
\]
Because \(P\) has finite rank,
\[
\operatorname{Ran}(PC)=
\operatorname{Ran}P\ominus\mathscr D.
\]
Consequently there is an actual source vector \(b\) with \(PCb=p\). One choice is
\[
b=C^*P
\left((PCC^*P)|_{\operatorname{Ran}P\ominus\mathscr D}\right)^{-1}p.
\tag{3}
\]
This is a finite-dimensional inverse only on the displayed bright point space. It is not an inverse of an old pencil block. If \(P\phi=0\), take \(b=0\), so no correction is required. In particular, absence of an \(h\)-atom at \(\lambda\) is sufficient for the simpler construction.

Put \(\zeta=\pm i\eta\), with one sign fixed. The bounded full penalty gives \(\phi\in D(h)\) and
\[
Cq=(h-\lambda)\phi.
\]
The exact identity and its limit are
\[
\begin{aligned}
(h-\lambda-\zeta)^{-1}C(q-\zeta b)
&=\phi+\zeta(h-\lambda-\zeta)^{-1}(\phi-Cb),\\
(h-\lambda-\zeta)^{-1}C(q-\zeta b)
&\longrightarrow\phi
\quad\text{in }D((h+1)^{1/2}).
\end{aligned}
\tag{4}
\]
Indeed \(P(\phi-Cb)=0\). For the \(\phi\) term, dominated convergence uses its form norm and the scalar bound
\(\lvert\zeta/(x-\lambda-\zeta)\rvert\le1\).
For the \(Cb\) term, \(Cb\in L^2\) suffices: the multiplier
\((x+1)^{1/2}\zeta/(x-\lambda-\zeta)\) is uniformly bounded for \(x\ge0\), \(0<\eta\le1\), and tends to zero off \(x=\lambda\). The two point contributions cancel exactly. No moment of a modified-child eigenvector is used.

If one omitted (3) when \(P\phi\ne0\), the uncorrected limit would be \(\phi-P\phi\), not \(\phi\). The correction is part of the actual source family, with the same original \(C\) and \(h\).

## Actual nonreal source family

Put \(t_0=E-\lambda>0\). Choose a nonzero smooth angular density \(a\) in an allowed spectator Clifford component and define
\[
A_t(y)=\int_{\mathbb S^8}
e^{i\sqrt{2t}\,\omega\cdot y}a(\omega)\,d\omega.
\tag{5}
\]
Then \((T_y-t)A_t=0\). Uniform stationary phase on a compact positive interval about \(t_0\) gives
\[
A_t,\nabla_yA_t=O(\langle y\rangle^{-4}),
\qquad A_t\in H^1_{-s}(y)\quad(s>1/2),
\tag{6}
\]
with continuity in \(t\) in each displayed norm. The nonzero \(A_{t_0}\) is not square integrable.

Let \(w_\delta\) be a nonnegative smooth approximate identity in \(t\), supported in \(\lvert t-t_0\rvert<\delta\), with integral one. Set
\[
A_\delta=\int w_\delta(t)A_t\,dt,\qquad
\delta=\eta^4,\qquad z_\eta=E+\zeta,\qquad
\beta_\eta=(q-\zeta b)A_\delta.
\tag{7}
\]
The Fourier transform of \(A_\delta\) is smooth on a compact annulus. Hence \(A_\delta\) is Schwartz, and \(\beta_\eta\) belongs to the actual unweighted source Hilbert space for every \(\eta>0\). Define the genuine nonreal Hilbert-space family
\[
U_\eta=(K-z_\eta)^{-1}C\beta_\eta
=\int w_\delta(t)
(h-(E-t)-\zeta)^{-1}C(q-\zeta b)\,A_t\,dt.
\tag{8}
\]
This fixes the reference side before taking any boundary limit.

On the compact child-energy interval in (8), the spectral calculus and resolvent identity give
\[
\sup_{|t-t_0|<\delta}
\left\|
(h-(E-t)-\zeta)^{-1}C(q-\zeta b)
-(h-\lambda-\zeta)^{-1}C(q-\zeta b)
\right\|_{D((h+1)^{1/2})}
\le C\delta\eta^{-2}.
\tag{9}
\]
The vectors \(C(q-\zeta b)\) are uniformly bounded. Equations (4), (6), (9), and Minkowski's inequality therefore prove
\[
\boxed{
U_\eta\longrightarrow U_*:=\phi A_{t_0}\ne0
\quad\text{in }\mathcal V^y_{-s}
\quad\text{for every }s>1/2.
}
\tag{10}
\]
Here \(\mathcal V^y_{-s}\) is the original complete child-plus-spectator form graph with outer weight \(\langle y\rangle^{-s}\). Since \(CC^*\) is bounded, the \(H\) and \(h\) form norms are equivalent. The spectator derivatives are included in (6). Both fixed original outer caps act on the same family, so (10) gives its supplied critical/regular mixed graph convergence. Each sign gives the same limit.

Define the whole old source-constraint residual by its literal formula:
\[
r_{\mathrm o,\eta}
=\beta_\eta-C^*U_\eta
=M_{3,y}(z_\eta)\beta_\eta.
\tag{11}
\]
The source extraction commutes with the spectator weight and caps. Negative total source weights are weaker than negative outer weights. Thus
\[
\boxed{
r_{\mathrm o,\eta}\longrightarrow0
\quad\text{in }X_-^{\mathrm{mix}},\qquad
\beta_\eta\longrightarrow qA_{t_0}
\quad\text{in }X_-^{\mathrm{mix}}.
}
\tag{12}
\]
This is the full proper–probe residual. No convergence in a positive source norm is asserted. In particular, no spatial moment of \(b\) is needed for (12).

## Original normalized reconstruction

Use the unchanged massive operator and columns of [complete child Schur lift](su4-complete-child-schur-lift.md):
\[
A_3(z)=\operatorname{diag}(\mathsf D(z)^{1/2},1),
\qquad
\mathsf D=E_{\mathscr E}+T_x+T_y+\gamma-z.
\]
In the original source coordinates set
\[
\begin{aligned}
t_\eta=(f_\eta,c_\eta)&=A_3(z_\eta)^{-1}\beta_\eta,\\
v_{\mathrm f,\eta}&=\sqrt\gamma P_{3,y}(z_\eta)f_\eta,\\
u_{0,\eta}&=U_\eta-v_{\mathrm f,\eta},\\
r_{0,\eta}&=B_3c_\eta-\sqrt\gamma F_{3,y}(z_\eta)f_\eta.
\end{aligned}
\tag{13}
\]
The exact original normalized source identity yields
\[
\boxed{
u_{0,\eta}=G_K(z_\eta)r_{0,\eta},\qquad
r_{\mathrm o,\eta}
=A_3(z_\eta)^{-1}\mathcal L_{3,y}(z_\eta)t_\eta.
}
\tag{14}
\]
Every proper multiplicity, probe, gate, collar Gram and source cross entry remains. The first expression is the original nonreal form-resolvent realization when \(Ff_\eta\) is a form source; it is not a newly assigned boundary inverse.

The original massive and genuine-fast factors are uniformly continuous on the admitted fixed shifted interval around \(\lambda\). Applying their actual graph bounds to the radial representation (7) proves convergence of \(t_\eta\), \(v_{\mathrm f,\eta}\), and \(u_{0,\eta}\) in their supplied mixed source and physical graphs. In particular \(u_{0,\eta}\) converges in the outer negative graph, not merely in the weaker total-radius graph. This uses only the original normalized column maps and their spectator realization, as in [old source graph completion](su4-old-source-graph-completion.md), equations (4)–(9). The same radial formula yields the normalized fine first graph. It does not use a uniform boundary inverse for an individual child pencil entry.

The limiting normalized coefficient is a homogeneous real old-pencil field with \(r_{\mathrm o,*}=0\), reached through one actual reference side. Its complete physical field \(U_*\) is nonzero. Its regular component is
\[
u_{0,*}=U_*-v_{\mathrm f,*}.
\]
That component is nonzero unless the particular eigenvector obeys the exact original dressed-opening identity \(U_*=v_{\mathrm f,*}\). No exclusion of this exceptional identity is claimed. The complete normalized old field remains nonzero in either case.

## Full global constraints

Take the actual global variables \(f=\xi=0\). Then
\[
u=\alpha=\eta_{\mathrm{inc}}=r_a=r_s=0
\]
in the unchanged global system, with its complete \(M_d\), Gram and fast blocks. The exact matching identity of [unpadded source constraint](su4-unpadded-source-constraint.md), equation (18), reduces to
\[
\beta_\eta=r_{\mathrm o,\eta}
+C^*(\Delta_{N,\eta}+v_{\mathrm f,\eta}),
\qquad \Delta_{N,\eta}=u_{0,\eta}.
\tag{15}
\]
It holds at every nonreal parameter by (11)–(14). The cut and source-inclusion mismatch terms multiplying global variables vanish exactly. No source metric has been diagonalized. The identity persists in the limit with \(r_{\mathrm o,*}=0\).

The residual \(r_{\mathrm o,\eta}\) is generally nonzero before that limit. Thus this is a constrained nonreal approximation to a homogeneous old field, with vanishing negative residual, rather than a nonreal homogeneous Hilbert-space kernel. It does not impose the additional equation \(\beta=q_{\mathrm{global}}^\sharp\xi\), which is not the actual matching relation (15).

## Positive residual uniqueness

For every genuine nonreal family in (8), the original source constraint gives
\[
(L-z_\eta)U_\eta=Cr_{\mathrm o,\eta},\qquad
U_\eta=(L-z_\eta)^{-1}Cr_{\mathrm o,\eta}.
\tag{16}
\]
The second identity holds in the original Hilbert/form realization. Whenever the residual belongs to the original positive mixed source domain, the established complete-product and source endpoint bounds give
\[
\boxed{
\|U_\eta\|_{\mathcal V^{y,\mathrm{mix}}_-}
\le C\|r_{\mathrm o,\eta}\|_{X_+^{\mathrm{mix}}}.
}
\tag{17}
\]
The complete critical product endpoint is \(\mathcal Y^y_1\to\mathcal V^y_{-1}\); the original momentum-separated regular cap has the corresponding \(+\sigma\to-\sigma\) bound for \(1/2<\sigma<1\). These are the maps in [asymmetric product source return](su4-asymmetric-product-source-return.md), equations (4) and (16), applied to the actual source \(C\) before the same caps. A proper positive total source weight controls its positive outer weight. The original column maps supply the remaining form-source placement.

Consequently strong convergence \(r_{\mathrm o,\eta}\to0\) in that positive norm forces \(U_\eta\to0\). The nonzero family (10) cannot have this positive residual convergence. This argument propagates the single complete unpenalized product and uses no separate optical zero.

The topology of the original nonreal sequence is decisive. A distributional limit with \(r_{\mathrm o,*}=0\), together with a boundary limit inherited from the penalized reference on negatively weighted data, does not establish the positive-source continuation of (16)–(17).

## Scope of the obstruction

The repository question does not assume a visible original positive \(H_3\) eigenstate. Assumption (1) is explicit and proves no BFSS point-spectrum existence. A source-invisible original point vector is outside this construction: it lies in the common dark point subspace and cannot be produced by \(C\beta\) through this resolvent family.

The surviving standing point field is not by itself an obstruction to the actual neck current source. The separate [old point difference source](su4-old-point-difference-source.md) estimate uses original \(H_3\) point and retained-charge moments of order \(q<5/2\), choosing \(q>2\), to put that finite original point contribution of \(\Delta_N\) into a positive neck-source space even from the critical graph. The present result only distinguishes negative homogeneous old-field selection from positive residual selection; it does not disprove that gain for the neck source or the corresponding placement of \(\Phi\).

A positive \(H_2\) eigenspace in the actual matching band gives free retained fine products \(e+T_{18}\) with regular Herglotz fields. It does not by itself furnish the same example for the complete old \(H_3\) pencil. The original dressed embedding has the exact source \(F\), including the fixed inner-cut companion. An exact full-child generalized eigenfield with vanishing complete old residual would require a further construction retaining that source. No unconditional fine-branch alternative is asserted here.
