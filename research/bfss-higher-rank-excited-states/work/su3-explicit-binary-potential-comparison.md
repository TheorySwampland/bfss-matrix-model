# SU(3) explicit binary potential comparison

Date: 2026-10-22. Batch: 075. This note evaluates the actual potential and Yukawa difference from the binary comparison oscillator, while retaining the complete nonnegative SU(2) child form. It gives a numerical assembly formula for the full physical SU(3) form once the separately specified actual kinetic and density estimate is supplied. The comparison-oscillator gap alone is not substituted for that kinetic input.

The research [entry](../ENTRY.md) was read fully. The fixed geometric and oscillator input is [explicit binary normal geometry](su3-explicit-binary-normal-geometry.md). The exact potential decomposition and complete child form are those of [multi-child ungauged normal form](multi-child-ungauged-normal-form.md); the trace conventions for the fast oscillator are those of [fixed-partition fast vacuum](fixed-partition-fast-vacuum.md). The child Yukawa constant is supplied by [SU(2) fermion constant](su2-fermion-constant.md).

## Cone and convention

Use the trace metric, the real bracket \([A,B]=(AB-BA)/i\), and

\[
b_i=C_i+\operatorname{diag}(B_i,0),\qquad
C_i=\operatorname{diag}(c_iI_2,-2c_i),
\qquad r=|C|=\sqrt6|c|,
\]
\[
d_i=3c_i,
\qquad |d|=\sqrt{3/2}\,r,
\qquad \mathfrak b=|B|\le\varepsilon r,
\qquad 0<\varepsilon\le1/32,
\qquad s=|Y|\le1.
\tag{1}
\]

Assume \(r\ge32\), so the fixed fast tube belongs to the geometric cone already established. The off-block real color space has dimension four. In its complex two-component realization,

\[
D_i=d_iI_2+B_i,
\qquad K_i=-iD_i,
\qquad S=\sum_iD_i^2,
\qquad N_b=\ker L^*,\quad Lw=(K_iw)_i.
\tag{2}
\]

The real normal space has dimension 32. True normality is \(\sum_iD_i y_i=0\). Define

\[
\Omega=\left.\Pi_b(I_9\otimes S^{1/2})\Pi_b\right|_{N_b},
\qquad
\mathcal D=\sum_iK_i\otimes\Gamma^i.
\tag{3}
\]

The latter acts on 64 real fast fermion generators. The normalization is \(\{\theta_A,\theta_B\}=\delta_{AB}\). Put

\[
A_f=T_Y+W_\Omega,
\qquad W_\Omega=\tfrac12Y^T\Omega^2Y,
\qquad E_b=\tfrac12\operatorname{Tr}_{32}\Omega,
\qquad E_f=\tfrac14\operatorname{Tr}_{64}|\mathcal D|,
\]
\[
H_{\rm app}=A_f-E_b+F_f(b)+E_f,
\qquad \tau=E_b-E_f.
\tag{4}
\]

Thus \(A_f+F_f=H_{\rm app}+\tau\). The shifted bosonic and fermionic summands of \(H_{\rm app}\) are separately nonnegative. The geometric input gives

\[
\frac65r\le\Omega\le\frac54r,
\qquad E_b\le20r,
\qquad
r^2s^2\le\frac{25}{18}W_\Omega
\le\frac{25}{18}(H_{\rm app}+20r).
\tag{5}
\]

The last inequality is a form inequality in the fast variable at fixed base: \(F_f+E_f\ge0\) implies \(A_f\le H_{\rm app}+E_b\).

## Actual normal quadratic term

Let \((J_bY)_{ij}=[b_i,Y_j]-[b_j,Y_i]\). Split \(J_b=J_C+J_B\). The scalar exterior identity and true normality give

\[
\|J_CY\|^2=|d|^2s^2-\left|\sum_i d_iY_i\right|^2,
\qquad
\left|\sum_i d_iY_i\right|\le\frac{\mathfrak b}{\sqrt2}s,
\qquad
\|J_BY\|\le\mathfrak b s.
\tag{6}
\]

Here \(\sum_iB_i^2=(\mathfrak b^2/2)I_2\). Complex off-block norms and real trace norms differ by the same factor two in both sides of (6).

The singular-value bound for \(L=L_C+L_B\) also gives
\(\|\Omega-|d|I_{N_b}\|\le\mathfrak b/\sqrt2\).
Comparing both quadratic terms to \(|d|^2s^2\), one obtains

\[
\left|\|J_bY\|^2-Y^T\Omega^2Y\right|
\le\left[(\sqrt6+\sqrt3)r\mathfrak b+2\mathfrak b^2\right]s^2
\le5\varepsilon r^2s^2.
\tag{7}
\]

For the final numerical bound use \(\sqrt6<5/2\), \(\sqrt3<7/4\), and \(2\varepsilon\le1/16\). Consequently

\[
\boxed{\quad
\left|\tfrac12\|J_bY\|^2-W_\Omega\right|
\le\tfrac52\varepsilon r^2s^2.
\quad}
\tag{8}
\]

No commuting-child hypothesis enters this estimate, and the normal space in (6)–(8) is the actual \(N_b\).

## Child curvature and quartic term

For this two-block decomposition, \([\mathfrak n,\mathfrak n]\subset\mathfrak k\). The actual potential therefore has the exact expansion

\[
V_3(b+Y)=V_2(B)+\tfrac12\|J_bY\|^2
+\langle\mathcal F(B),\mathcal F(Y)\rangle
+\tfrac12\|\mathcal F(Y)\|^2.
\tag{9}
\]

In particular there is no off-block cubic triangle term. The Hilbert–Schmidt commutator inequality \(\|[A,B]\|\le\sqrt2\|A\|\|B\|\) gives

\[
\|\mathcal F(B)\|\le\mathfrak b^2,
\qquad \|\mathcal F(Y)\|\le s^2.
\tag{10}
\]

Hence the child-curvature cross term has absolute value at most \(\varepsilon^2r^2s^2\), while the fast quartic term lies between zero and \(s^4/2\). Combining (8)–(10) yields the actual potential lower bound

\[
\boxed{\quad
V_3(b+Y)\ge V_2(B)+W_\Omega-3\varepsilon r^2s^2.
\quad}
\tag{11}
\]

The complete child potential appears with coefficient one. In particular the cross term has not been paid by an unknown child-energy estimate.

## Zero-point shift

The 32 bosonic trace and 64 real-fermion trace cancel exactly at scalar centers. The bosonic change is bounded by

\[
\left|E_b-16|d|\right|
\le\tfrac12\cdot32\cdot\frac{\mathfrak b}{\sqrt2}
=8\sqrt2\,\mathfrak b.
\tag{12}
\]

For the fermionic change, write \(\mathcal D_B=\mathcal D-\mathcal D_C\). Realification of the complex two-dimensional color action gives
\(\|K_{B_i}\|_{\rm HS}^2=2\|B_i\|_{\rm HS}^2\), and the real gamma trace is \(\operatorname{Tr}\Gamma^i\Gamma^j=16\delta_{ij}\). Thus

\[
\|\mathcal D_B\|_{\rm HS}^2=32\mathfrak b^2,
\qquad
\left|\operatorname{Tr}|\mathcal D|-\operatorname{Tr}|\mathcal D_C|\right|
\le\sqrt{64}\,\|\mathcal D_B\|_{\rm HS}
=32\sqrt2\,\mathfrak b.
\tag{13}
\]

The trace-norm triangle inequality used here is valid for the full real 64-dimensional matrix. Equations (12)–(13) prove

\[
\boxed{\quad
|\tau|\le16\sqrt2\,\mathfrak b<23\varepsilon r.
\quad}
\tag{14}
\]

This is a direct numerical bound. A sharper curvature-order cancellation is not needed for the stated cone.

## Yukawa term and complete child

The actual Yukawa splitting is

\[
F_3(b+Y)=F_2(B)+F_f(b)+F_3(Y).
\tag{15}
\]

To bound the last term without constructing the full Clifford matrix, let
\(\mathsf A_Y=\sum_i\operatorname{ad}(Y_i)\otimes\Gamma^i\)
be its real skew matrix on 128 Majorana generators. The trace-orthonormal SU(3) adjoint Casimir is six, so

\[
\|\mathsf A_Y\|_{\rm HS}^2=16\cdot6s^2=96s^2.
\]

Canonical form of a Majorana quadratic Hamiltonian gives its norm as one quarter of the one-particle trace norm. Therefore

\[
\boxed{\quad
\|F_3(Y)\|=\tfrac14\operatorname{Tr}|\mathsf A_Y|
\le\tfrac14\sqrt{128}\sqrt{96}\,s
=16\sqrt3\,s<28\qquad(s\le1).
\quad}
\tag{16}
\]

The complete child Yukawa norm is bounded by
\(16\sqrt{2/3}\,\mathfrak b<14\mathfrak b\).
The child form

\[
q_2^{\rm ung}=T_B+V_2+F_2
=\frac1{16}\sum_{\alpha=1}^{16}\|Q_{2,\alpha}\,\cdot\,\|^2
\ge0
\tag{17}
\]

is used before a child-singlet restriction. It remains nonnegative with the fast and coarse factors as spectators, including every residual child representation present in the physical SU(3) chart. For any scalar \(0\le\alpha\le1\) depending only on the center radius,

\[
(1-\alpha)T_B+V_2+F_2
\ge(1-\alpha)q_2^{\rm ung}-14\alpha\varepsilon r.
\tag{18}
\]

This is the only child scalar loss needed when the actual kinetic comparison reduces the child kinetic coefficient. No positive child spectral gap or child eigenspace projection is used.

## Actual-form assembly formula

Let \(T_C\) and \(T_{\rm orb}\) denote the complete nonnegative center and coarse-orbit reference forms in the scalar-normal identification. Suppose the separately derived actual half-density kinetic estimate is

\[
T_X^{\rm phys}\ge
(1-\alpha)(T_B+T_C+T_{\rm orb})
+(1-\eta)T_Y-\mathcal D(r),
\qquad 0\le\alpha,\eta\le1.
\tag{19}
\]

All scalar losses in this display mean multiplication inside the form integral. Set
\(q_{\rm slow}=q_2^{\rm ung}+T_C+T_{\rm orb}\ge0\).
Equations (5), (11), (14), (16), and (18) imply for the actual full SU(3) form

\[
\boxed{
\begin{aligned}
q_{H_3}\ge{}&(1-\alpha)q_{\rm slow}
+\left(1-\eta-\frac{25}{6}\varepsilon\right)H_{\rm app}\\
&-\left[20\eta+
\left(\frac{319}{3}+14\alpha\right)\varepsilon\right]r
-28-\mathcal D(r).
\end{aligned}}
\tag{20}
\]

To see the fast accounting directly, (11) costs at most \((25\varepsilon/6)A_f\), and the kinetic loss costs at most \(\eta A_f\). Use \(A_f+F_f=H_{\rm app}+\tau\) and \(A_f\le H_{\rm app}+20r\). The scalar coefficient is \(20(25/6)+23=319/3\). Thus the two zero-point shifts, the child curvature cross term and the full Yukawa remainder are all included in (20).

## Concrete cone and onset transfer

Fix now

\[
\varepsilon=1/4096.
\tag{21}
\]

The cut comparison-vacuum projection is exactly the one in the binary geometry note. On its actual fiber complement and for \(r\ge112\), that note gives

\[
H_{\rm app}\ge g r,
\qquad g=\frac{255}{256}\frac98=\frac{2295}{2048}.
\tag{22}
\]

This projection is used only after the full actual-form comparison (20). For example, if \(\alpha\le1/2\) and \(\eta\le1/64\), (20)–(22) already imply
\(q_{H_3}\ge\tfrac12q_{\rm slow}+\tfrac34r-28-\mathcal D(r)\).

A more useful full-graph version retains half of \(H_{\rm app}\). Suppose the actual kinetic module supplies numerical constants \(C_{\rm kin},D_0\ge0\) and an onset \(R_{\rm geom}\) such that (19) holds with

\[
\alpha=\eta=C_{\rm kin}/r,
\qquad \mathcal D(r)\le D_0/r^2.
\tag{23}
\]

The purely numerical inequalities

\[
\left(\frac12-\frac{25}{24576}\right)g
-\frac{319}{12288}>\frac12,
\qquad
g+20+\frac{14}{4096}<22
\tag{24}
\]

then give on the complementary form domain, whenever the half-oscillator split has a nonnegative remaining coefficient,

\[
q_{H_3}\ge(1-\alpha)q_{\rm slow}
+\tfrac12H_{\rm app}+\tfrac12r
-22C_{\rm kin}-28-D_0/r^2.
\tag{25}
\]

In particular the explicit sufficient onset

\[
\boxed{\quad
R_*:=\max\left\{
R_{\rm geom},\ 112,\ 176C_{\rm kin}+224,\ (8D_0)^{1/3}
\right\}
\quad}
\tag{26}
\]

ensures all these conditions and proves

\[
\boxed{\quad
q_{H_3}[w]\ge
\tfrac12q_{\rm slow}[w]+\tfrac12\langle w,H_{\rm app}w\rangle
+\tfrac14\int r|w|^2,
\qquad P_\kappa w=0,\quad r\ge R_*.
\quad}
\tag{27}
\]

Indeed one eighth of \(r\) pays \(22C_{\rm kin}+28\), another eighth pays \(D_0/r^2\), and \(1-C_{\rm kin}/r\ge1/2\). Equation (27) is an actual full-Hamiltonian consequence conditional on the concrete actual kinetic estimate (23). This note evaluates every potential and fermion coefficient in that implication; the numerical values of \(C_{\rm kin},D_0,R_{\rm geom}\) are supplied by the separate kinetic/density construction, rather than inferred from the frozen oscillator.
