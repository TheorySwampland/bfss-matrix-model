# SU(4) inner-momentum selected return

Date: 2026-10-23. Batch: 080. Status: an actual proper-inner-momentum observation of the original SU(3) resolvent has a selected two-sided weight-\(\sigma\) bound through a positive child threshold, for \(1/2<\sigma<1\). The critical opening is treated elliptically only in its high inner momentum; the full retained SU(2) continuum remains in the strict reference contribution. A literal comparable-neck sandwich lifts this bound to the SU(4) product with total weights, including its original-child point branches. This extends a source-conditioned selected range; it does not make the ambient coarse critical graph map to the stronger fine graph or remove the exact global connection. The unit [entry](../ENTRY.md) was reread in full. These deductions await independent review.

## Fixed child threshold and observation

Let \(H=H_3\), and fix \(\tau\in\sigma_{\mathrm p}(H_2)\cap(0,\infty)\). Use the already solved SU(3) threshold chart around \(\tau\), with its entire opening eigenspace and all compatible physical frames. Let
\[
P_\tau=\mathbf1_{\{\tau\}}(H),\qquad Q_\tau=1-P_\tau.
\]
Shrink the fixed chart so that it contains no other original \(H_3\) point eigenvalue. The true point projection is retained; it is not a projection onto a modified-reference atom.

On one original proper \(2+1\) tube, let \(\mathcal L_{\mathrm p}\) be the actual complete fast-vacuum extraction with its physical padding and original scalar/frame factors. Its retained space is
\[
\mathscr H_{\mathrm{ret}}=\mathscr H_2\widehat\otimes L^2_x,
\qquad K_{\mathrm{ret}}=H_2+T_x.
\]
The whole \(\mathscr H_2\) is present. Use its full retained form graph \(\mathcal V_{\mathrm{ret},a}\), with inner total radius \(r=\langle B,x\rangle\), and its dual \(\mathcal Y_{\mathrm{ret},a}\). On the proper kernel this radius is comparable to the physical child radius.

Choose one fixed smooth real \(\eta(T_x)\), vanishing for \(T_x\le\delta\) and equal to one for sufficiently large \(T_x\), where the threshold chart is small enough that
\[
|\lambda-\tau|<\delta/2.
\]
Define the literal observation

$$
\mathcal T=\eta(T_x)\mathcal L_{\mathrm p}.
\tag{1}
$$

The actual extraction and reconstruction graph bounds give, at every fixed weight used below,
\[
\mathcal T:\mathcal D_a(H)\longrightarrow\mathcal V_{\mathrm{ret},a},
\qquad
\mathcal T^\sharp:\mathcal Y_{\mathrm{ret},a}\longrightarrow\mathcal Y_a(H).
\]
These are full retained graph maps. The inner momentum multiplier commutes with \(H_2\); it is bounded on the corresponding weighted graph by its smooth multiplier kernel. It is not commuted through a physical conic cutoff.

The resulting claim is

$$
\boxed{
\mathcal T Q_\tau(H-\lambda)^{-1}_\pm Q_\tau\mathcal T^\sharp:
\mathcal Y_{\mathrm{ret},\sigma}
\longrightarrow
\mathcal V_{\mathrm{ret},-\sigma},
\qquad \frac12<\sigma<1,
}
\tag{2}
$$

uniformly on a smaller fixed threshold chart, with separate norm-continuous selected boundaries. The source and observation in (2) are essential. There is no assertion of a symmetric subcritical physical inverse on the entire child space.

## Exact solved return

Use the auxiliary strict reference of the solved SU(3) threshold theorem, with all its original finite correction columns:
\[
H_{\mathrm r}=H+C_\tau C_\tau^*,\qquad
C_\tau=(\sqrt\gamma I_\tau,B_\tau),\qquad
G(\lambda)=(H_{\mathrm r}-\lambda)^{-1}.
\]
This is the fixed reference of that already proved local theorem. Its use to analyze the original \(H_3\) resolvent does not replace the unchanged whole-band \(h_3\) or any source column in the SU(4) construction.

Write \(\zeta=\lambda-\tau\) and
\[
D(\lambda)=T_x+\gamma-\zeta,\qquad
A(\lambda)=\operatorname{diag}(D(\lambda)^{1/2},1),
\]
\[
P(\lambda)=J_d(\lambda)D(\lambda)^{-1/2},
\qquad F(\lambda)=E(\lambda)D(\lambda)^{-1/2}.
\]
The exact complete return and physical reconstruction are
\[
\mathbb L(\lambda)
=A(1-C_\tau^*GC_\tau)A
=
\begin{pmatrix}
T_x-\zeta+V(\lambda)&b(\lambda)\\
b^\sharp(\lambda)&a(\lambda)
\end{pmatrix},
\]
\[
\mathcal J(\lambda)=GC_\tau A
=\bigl(\sqrt\gamma(P-GF),\,GB_\tau\bigr),
\qquad
\mathcal K(\lambda)=C_\tau A^{-1}.
\]
In particular,

$$
(H-\lambda)\mathcal J=\mathcal K\mathbb L,
\qquad
(H-\lambda)G=1-C_\tau C_\tau^*G.
\tag{3}
$$

The actual [opening elimination](smooth-opening-return-elimination.md) and [critical endpoint return](su3-positive-threshold-endpoint.md) provide
\[
P:L^2_a\to\mathcal D_a,\qquad
F:L^2_a\to\mathcal Y_{a+5/2},
\]
\[
G:\mathcal Y_t\to\mathcal D_{-t},\qquad t>1/2,
\]
and
\[
V:L^2_{-1}\to L^2_{3/2},\qquad
b:\mathbb C^m\to L^2_{5/2-t}.
\]
All the stated coefficient families have their actual reflected placements and norm-continuous boundary values. The finite coordinate stays inside \(\mathbb L\).

The true pole-subtracted critical response extends to
\[
Q_\tau(H-\lambda)^{-1}Q_\tau:
\mathcal Y_1\longrightarrow\mathcal D_{-1}.
\]
The form-dual version follows from the physical Hilbert endpoint and the twice-iterated massive identity. With \(A_H=(H+1)^{-1}\) and \(R_H^Q=Q_\tau(H-\lambda)^{-1}Q_\tau\),
\[
R_H^Q
=Q_\tau A_HQ_\tau+(\lambda+1)Q_\tau A_H^2Q_\tau
+(\lambda+1)^2A_HR_H^QA_H.
\]
The actual weighted massive form inverse supplies the source and target graph placements on the final term. The point projection preserves these fixed graph weights.

For a source weight \(b_0>1\), the same reduced response is norm continuous as a map \(\mathcal Y_{b_0}\to\mathcal D_{-1}\) on the chart. Indeed the direct opening forcing then has weight greater than one, and its reference-feedback forcing has weight \(5/2-t>1\). The source-improved free endpoint is norm continuous. The compact critical return and the physical orthogonality row are norm continuous, so the augmented equation used in the proved pole subtraction gives this stronger-source statement without differentiating a resolvent. The established original \(H_3\)-atom moments below \(5/2\) suffice for these point pairings.

## Literal high endpoint

The new endpoint calculation retains the original frame and cutoff multiplier. Let \(M_\tau(x)\) denote the complete scalar/frame column from the critical opening fiber into this retained proper row. Then

$$
\boxed{
\mathcal T P(\lambda)
=M_\tau\,\eta(T_x)D(\lambda)^{-1/2}
+E_1(\lambda),
\qquad
E_1:L^2_a\longrightarrow\mathcal V_{\mathrm{ret},a+1}.
}
\tag{4}
$$

The bound holds on every fixed finite weight interval needed here, including \(a=-1\) and \(a=-1-\sigma\). It is not merely an unweighted estimate.

Here are its actual contributions.

* The full-fast correction in \(J_d-I_\tau\) has Hilbert gain \(3/2\) and physical first-charge graph gain one by [opening threshold fast dressing](opening-threshold-fast-dressing.md), equations (11)–(12), with weighted summation and separated radial tails. After \(D^{-1/2}\), it is a map \(L^2_a\to\mathcal D_{a+1}\). The literal extraction \(\mathcal T\) preserves that graph placement.
* On the finite critical child profile, the internal relative cutoff and joint profile normalization have their established rapidly decreasing tails. Fixed inner collars retain bounded support and their actual smoothing tails. Incompatible proper supports meet this profile only on those retained tails.
* The original homogeneous scalar/frame factor is \(M_\tau\), not an identity. Moving the fixed inner momentum factor past it produces \([\eta(T_x),M_\tau]D^{-1/2}\). Its kernel is the difference \(M_\tau(x')-M_\tau(x)\) times the Schwartz kernel of the nonconstant part of \(\eta\). The derivative bound \(|\nabla_xM_\tau|\le Cr^{-1}\), together with the fixed collar, gives one spatial power. The same calculation after one source derivative, with \(D^{-1/2}:L^2_a\to H^1_a\), proves the full retained graph estimate.

Finite child matrix coefficients and their required charge derivatives are bounded because the entire critical eigenspace is finite and Schwartz. No such finite-dimensional assumption is made for the opposite retained input. These estimates have summable separated-annulus tails, so they give the shifted-weight family in (4), not only its annular scale.

Reflection gives the crucial source improvement

$$
\boxed{
E_1^\sharp:
\mathcal Y_{\mathrm{ret},\sigma}\longrightarrow L^2_{\sigma+1}.
}
\tag{5}
$$

For example, the single shifted endpoint \(L^2_{-5/4}\to\mathcal V_{\mathrm{ret},-1/4}\) already supplies an improved opening source of weight \(5/4\) for \(\sigma>1/2\). The full family (4) gives the sharper exponent in (5).

## Observed critical response

First take an ordinary critical source \(g\in\mathcal Y_1\), and put
\[
u=Q_\tau(H-\lambda)^{-1}Q_\tau g.
\]
Its exact return coordinates \((f,c)\) are bounded in \(L^2_{-1}\oplus\mathbb C^m\). Their opening equation is
\[
(T_x-\zeta)f=g_{\mathrm o}-Vf-bc,
\]
where \(g_{\mathrm o}\in L^2_1\), \(Vf\in L^2_{3/2}\), and \(bc\) has weight greater than one.

The fixed multiplier
\[
e_{\mathrm{hi}}(\lambda)
=\frac{\eta(T_x)}{T_x-\zeta}
\]
is elliptic and bounded \(L^2_a\to H^2_a\) for every fixed \(a\), uniformly on the chart. Therefore
\[
\eta(T_x)f
=e_{\mathrm{hi}}(\lambda)(g_{\mathrm o}-Vf-bc)
\in H^2_1.
\]
Use (4) in the actual reconstruction
\[
u=GQ_\tau g+\sqrt\gamma\,Pf+G(B_\tau c-\sqrt\gamma Ff).
\]
The leading high term has positive weight one, \(E_1f\) has retained weight zero, and the remaining reference terms have retained weight \(-\sigma\). Thus

$$
\boxed{
\mathcal T Q_\tau(H-\lambda)^{-1}Q_\tau:
\mathcal Y_1\longrightarrow
\mathcal V_{\mathrm{ret},-\sigma}
\quad\text{is bounded}.
}
\tag{6}
$$

For sources of weight \(b_0>1\), this observed map is norm continuous: the source-improved critical coordinate inverse just described is norm continuous into \(L^2_{-1}\oplus\mathbb C^m\), and the displayed high reconstruction gives the improved target directly.

The ellipticity argument concerns only the critical \(\tau\)-opening. On the complete retained child,
\[
\eta(T_x)(H_2+T_x-\tau-\zeta)^{-1}\eta(T_x)
\]
can still have open fibers with lower \(H_2\) energy. They are included in \(G\) and its full graph estimate, not assigned a gap.

## Source-conditioned high sandwich

Let \(v\in\mathcal Y_{\mathrm{ret},\sigma}\), and use the actual physical source
\[
g=Q_\tau\mathcal T^\sharp v.
\]
The exact return forcing \(h=\mathcal J^\sharp g\) splits as
\[
h=h_{\mathrm{hi}}+h_{\mathrm{good}},
\]
where the first term has only an opening component,
\[
h_{\mathrm{hi}}
=\sqrt\gamma\,D^{-1/2}\eta(T_x)M_\tau^\sharp v,
\]
and

$$
h_{\mathrm{good}}\in L^2_\beta\oplus\mathbb C^m,
\qquad
\beta=\min\{1+\sigma,\,5/2-\sigma\}>1.
\tag{7}
$$

Indeed (5) pays the direct endpoint error. The feedback term \(F^\sharp G\mathcal T^\sharp v\) has weight \(5/2-\sigma\). The finite reference row is bounded in its original finite space. The subtraction by the true \(P_\tau\) adds finite columns with the already proved physical moments below \(5/2\), which are enough for the exponent in (7).

Set
\[
f_0=e_{\mathrm{hi}}(\lambda)
\sqrt\gamma\,D^{-1/2}M_\tau^\sharp v,\qquad
x_0=(f_0,0).
\]
Then \(f_0\in H^2_\sigma\), and
\[
k=h-\mathbb Lx_0
=h_{\mathrm{good}}-
\begin{pmatrix}V&b\\b^\sharp&a-1\end{pmatrix}x_0
\in L^2_\beta\oplus\mathbb C^m.
\]
Every term is bounded and norm continuous in its displayed source norm. Here the established return estimate is used at its shifted input weight:
\[
V:L^2_\sigma\longrightarrow L^2_{5/2-\sigma}.
\]
This follows from the local five-half-power term and the reflected feedback \(F^\sharp GF\), with the strict-reference weight chosen to be \(\sigma\); the weaker displayed bound from \(L^2_{-1}\) alone would not give (7) for this residual. Define
\[
u_0=Gg+\mathcal Jx_0.
\]
Equation (3) gives
\[
(H-\lambda)u_0=g-\mathcal Kk.
\]
Consequently the actual nonreal identity is

$$
\boxed{
Q_\tau(H-\lambda)^{-1}Q_\tau\mathcal T^\sharp v
=
Q_\tau u_0+
Q_\tau(H-\lambda)^{-1}Q_\tau\mathcal Kk.
}
\tag{8}
$$

The residual \(\mathcal Kk\) has physical source weight \(\beta>1\). The first term is bounded in the physical weight-\(-\sigma\) graph. Applying \(\mathcal T\) to the second term uses (6), with its source-improved norm-continuous version. This proves (2).

The proof uses an explicit high parametrix followed by the already selected critical inverse on a strictly improved source. It does not apply that inverse to the original merely weight-\(\sigma\) source, nor declare the entire retained child elliptic. The actual nonreal identity (8) fixes the selected boundary.

## Literal spectator and neck placement

Now keep the independent outer kinetic \(T_y\), and choose one smooth compact low-outer-momentum cap \(\kappa(T_y)\). Its support and the parent interval are small enough that
\[
\lambda=z-T_y
\]
stays inside the fixed child chart. The same cap acts on the complete physical/source fiber. It is not commuted through the outer neck.

The direct-integral use of (2) yields the child-weighted bound for
\[
\kappa(T_y)\mathcal T
Q_\tau(H_3+T_y-z)^{-1}Q_\tau
\mathcal T^\sharp\kappa(T_y).
\]
The inner radius commutes with the outer Fourier transform. The cap bounds the outer kinetic graph as well. Uniform child norm continuity gives selected operator-norm continuity of this family in the child-weighted product spaces.

Let \(\nu\) be the literal original source-side comparable-neck multiplier, supported where
\[
r=\langle B,x\rangle\ge c\langle y\rangle.
\]
Its retained derivative bounds are kept. Then the inner radius and the full retained total radius \(\rho_{\mathrm{ret}}=\langle B,x,y\rangle\) are comparable on this support. The two actual endpoint maps therefore give

$$
\boxed{
\nu\kappa(T_y)\mathcal T
Q_\tau(H_3+T_y-z)^{-1}Q_\tau
\mathcal T^\sharp\kappa(T_y)\nu^*:
\mathcal Y_{\mathrm{ret},\sigma}^{\mathrm{total}}
\longrightarrow
\mathcal V_{\mathrm{ret},-\sigma}^{\mathrm{total}}.
}
\tag{9}
$$

The family is bounded and separately norm continuous. Both neck factors are outside the Fourier multiplier exactly as displayed. The argument assigns no conic support to a propagated response and requires no outer-momentum derivative of a child boundary resolvent.

The physical continuous response in this construction naturally has an inner negative graph integrated in \(y\). It need not have the stronger outer negative graph used for the entire old deep-product triple. Equation (9) is a statement about this observed selected range and its literal source pullback.

## Original-child point term

The actual \(H_3\) point term is still present:
\[
(H_3+T_y-z)^{-1}
=
Q_\tau(H_3+T_y-z)^{-1}Q_\tau
+J_\tau^H(\tau+T_y-z)^{-1}(J_\tau^H)^*.
\]
Here \(J_\tau^H\) is the original physical point inclusion. Its proved physical charge moments below \(5/2\), followed by the actual extraction, give
\[
\mathcal TJ_\tau^H:
\mathbb C^{d_\tau}\longrightarrow\mathcal V_{\mathrm{ret},m},
\qquad m<5/2.
\]
Choose \(m=1\). The literal neck therefore satisfies
\[
\nu\mathcal TJ_\tau^H:
H^1_{-(1+\sigma)}(y)
\longrightarrow
\mathcal V_{\mathrm{ret},-\sigma}^{\mathrm{total}},
\]
and its adjoint maps the corresponding positive total dual to \(H^{-1}_{1+\sigma}(y)\). This follows from \(r\gtrsim\langle y\rangle\) on \(\nu\), the one inner profile moment, and the charge product rule for \(\nu\).

The free point resolvent is consequently used only on the positively weighted forcing supplied by that actual adjoint neck. Since \(1+\sigma>1\), its two-sided free estimate is uniformly bounded and norm continuous through its zero-energy threshold. Thus the point contribution to (9) is also bounded and norm continuous. Adding it proves the full observed product estimate

$$
\boxed{
\nu\kappa(T_y)\mathcal T
(H_3+T_y-z)^{-1}_\pm
\mathcal T^\sharp\kappa(T_y)\nu^*:
\mathcal Y_{\mathrm{ret},\sigma}^{\mathrm{total}}
\longrightarrow
\mathcal V_{\mathrm{ret},-\sigma}^{\mathrm{total}}.
}
\tag{10}
$$

The point coordinate has not been deleted from the complete coarse system. Equation (10) uses its special neck forcing; it gives no inverse for its generic deep negative-weight forcing.

The modified \(h_3\) point coordinates are different objects. If a separate reconstruction uses them, their actual fixed point clearance and source moment must be retained. The original-child moments used here are not transferred to those modified atoms.

## Domain consequence

The actual observation (1), followed by the literal neck, gives a positive source pullback on which the strong fine weight \(\sigma\) is available even when the coarse outer cap is low. It supplies a new selected-domain ingredient for a common fine momentum frame. It does not claim a bounded ambient map from the old coarse critical graph to that stronger fine graph; packets in the ambient graph can still violate such a map.

Original finite positive-band source observations can be composed with this full retained observation in their already established graph slots. The full retained SU(2) continuum has remained in the proof. No independent inverse is assigned to an unpenalized complement, and no source Gram is changed.

In the actual source-coupled variables, the homogeneous retained equation has the complete global coherence condition
\[
(1-P_\chi)
\bigl(\mathcal D_A(z)f+Q R_Q^A(z)d\xi\bigr)=0.
\]
Its inhomogeneous fast-source companion and differentiated incidence remain principal, exactly as in [global incidence residual](su4-global-incidence-residual.md). On the unpenalized homogeneous Schur kernel this can instead be written using its full homogeneous dressed column. The noncompact kinetic connection is not one of the errors in (4) or (7). Establishing that the complete global coupled source reaches the specific positive pullback in (9)–(10), and transporting its caps through the literal refinement maps, remains necessary for the global Fredholm construction. The result above is the concrete source-conditioned microlocal return, not that global inverse.
