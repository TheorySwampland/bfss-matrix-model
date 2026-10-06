# Joint Yukawa reference accounting

The actual joint Gram–Yukawa ensemble admits genuine separated physical references with a finite recorded comparison. The completed estimates give a full separation cost of \(O_k(N)\), which does not give a summable adjacent normalized allowance. There is nevertheless a stronger retained-corner statement: the canonical corner pin has mean cost \(O_k(1)\), so replacing the complete charged heat and relative-entropy expression by its canonically pinned version costs only \(O_k(N^{-2})\). This statement keeps the charged heat logarithm and does not identify a true full-reference marginal with a canonical corner Gibbs state.

The complete [task](joint-pin-corner-transport-task18.md), [entry](../ENTRY.md), and [problem](../input/problem.md) govern this note. Its inputs are the frozen [joint theorem](../work/joint-pinned-rank-comparison.md), the fully read [scalar corner transport](../work/corner-gram-pin-transport.md), and the fully read companion [Yukawa twirl and variance calculation](joint-yukawa-twirl18.md). The latter gives an actual-ensemble bound and explicitly controls the spectral channel's change of the variance. No input-state variance preservation or old charge law is assumed.

## Normalization and separation

Fix \(m>0\), \(\beta\in I\Subset(0,\infty)\), positive \(\kappa_G,\kappa_F\), and \(N>n\ge2\). Use the complete actual branches \(p_\xi,\sigma_\xi\), \(\xi=(j,r)\), of the joint theorem, with every fermion and every bin retained. Write
\[
\begin{gathered}
d=N^2-1,\quad d_n=n^2-1,\quad k=N-n,\quad b=d-d_n=k(N+n),\\
x=n/N,\quad \alpha=d_n/d,\quad a=x\alpha=\frac{nd_n}{Nd},\quad
c_G=\alpha/x^2\in[3/4,1],\\
C_j=j/N,\quad c_r=r/N,\quad f_\xi=N^2c_r=Nr,\quad
\bar\rho=\sum_\xi p_\xi\sigma_\xi.
\end{gathered}
\tag{1}
\]
Here \(f_\xi\) is a raw Yukawa center. With \(A=\mathfrak{su}(n)\), set \(Q_A=N^{-1}(\operatorname{Tr}X_{I,A}X_{J,A})_{IJ}\) and \(Q_B=Q-Q_A\). The ambient undilated \(F_A\) contains only corner variables and fermions, while \(F_R=F-F_A\) contains all mixed and deleted terms. The actual operator conventions give
\[
\mathbb E_U Q_{A,U}=\alpha Q,\qquad
\mathbb E_U F_{A,U}=aF.
\tag{2}
\]
For the second identity, \(F_A=(i/2)(P_A^{\otimes3}f)_{abc}\Gamma^I_{\eta\zeta}x_I^a\psi_\eta^b\psi_\zeta^c\), and the unique invariant alternating three-tensor is proportional to \(f\). Subalgebra closure gives \(\|P_A^{\otimes3}f\|^2=\langle P_A^{\otimes3}f,f\rangle=2nd_n\), whereas \(\|f\|^2=2Nd\). This proves \(a=\alpha x\), before any dilation.

Define the original and separated positive pins in full-rank coordinates:
\[
\begin{gathered}
U_{G,\xi}=\kappa_GN^2\|Q-C_j\|_{\rm F}^2,\qquad
U_{F,\xi}=\frac{\kappa_F}{N^2}(F-f_\xi)^2,\qquad U_\xi=U_{G,\xi}+U_{F,\xi},\\
U_{A,G,\xi}=\frac{\kappa_GN^2}{\alpha}\|Q_A-\alpha C_j\|_{\rm F}^2,\qquad
U_{B,G,\xi}=\frac{\kappa_GN^2}{1-\alpha}\|Q_B-(1-\alpha)C_j\|_{\rm F}^2,\\
U_{A,F,\xi}=\frac{\kappa_F}{N^2a}(F_A-af_\xi)^2,\qquad
U_{R,F,\xi}=\frac{\kappa_F}{N^2(1-a)}(F_R-(1-a)f_\xi)^2.
\end{gathered}
\tag{3}
\]
The noncommutative square identity, with the anticommutators retained, gives the exact ambient form equality
\[
\begin{gathered}
U_\xi^{\rm sep}:=U_{A,G,\xi}+U_{B,G,\xi}+U_{A,F,\xi}+U_{R,F,\xi}
=U_\xi+V_G+V_F,\\
V_G=\frac{\kappa_GN^2}{\alpha(1-\alpha)}\|Q_A-\alpha Q\|_{\rm F}^2\ge0,\qquad
V_F=\frac{\kappa_F}{N^2a(1-a)}(F_A-aF)^2\ge0.
\end{gathered}
\tag{4}
\]
Both added forms are independent of the label. The equality uses neither commutation of \(F_A,F_R\) nor independence across the cut.

## Common physical domain

The full singlet projection \(P\) must be imposed on the forms in (4), after the ambient squares have been taken. Indeed (2) and invariance of \(F\) imply the exact physical form identity
\[
PF_AP=aFP,\qquad
\langle v,(F_A-aF)^2v\rangle
=\|(1-P)F_Av\|^2,\qquad Pv=v.
\tag{5}
\]
The right side need not vanish. Squaring \(PF_AP-aFP=0\) would erase the positive contribution from intermediate vectors outside the singlet space.

At each fixed rank and label the original and separated Hamiltonian form sums have the common domain
\[
\mathcal D=\mathcal Q_{\rm phys}(H)\cap\mathcal Q(R^4),\qquad
H\ge\frac{Nm^2}{2}R^2\ge0\quad\hbox{on the full singlet space}.
\tag{6}
\]
To verify this assertion, \(\|Q\|_{\rm F}^2\ge R^4/(9N^2)\), and a fixed shift of \(Q\) changes its squared norm only by comparable quartic forms and a finite scalar. Also \(0\le Q_A,Q_B\le Q\) as flavor Gram matrices, so their shifted squared norms are bounded by a constant times \(R^4+1\). The ambient Clifford estimates give
\[
F^2\le32NdR^2I,\qquad F_A^2\le32nd_nR_A^2I\le32nd_nR^2I,\qquad
(F_A-aF)^2\le2F_A^2+2a^2F^2.
\tag{7}
\]
Thus all Yukawa squares are \(H\)-form bounded at fixed rank on the physical space, including the mixed remainder square. The original and separated form norms are equivalent to the closed sum norm of \(H+R^4+1\): use (4) for the lower comparison and the preceding estimates for the upper comparison. Gauge averages of compactly supported smooth vectors give a dense physical core. Hence the form sums are closed and densely defined on (6).

Let the associated physical operators and heat traces be
\[
\begin{gathered}
H_\xi^{\rm pin}=H+U_\xi,\qquad H_\xi^{\rm sep}=H+U_\xi^{\rm sep},\qquad
H_\xi^{\rm sep}\ge H_\xi^{\rm pin}\ge H,\\
Z_\xi^\bullet=\operatorname{Tr}_{\rm phys}e^{-\beta H_\xi^\bullet},\qquad
\Gamma_\xi^\bullet=e^{-\beta H_\xi^\bullet}/Z_\xi^\bullet,\qquad
0<Z_\xi^{\rm sep}\le Z_\xi^{\rm pin}\le Z,\\
\mathcal Z_\bullet=\sum_\xi Z_\xi^\bullet,\qquad
r_\xi^\bullet=Z_\xi^\bullet/\mathcal Z_\bullet,\qquad
0<\mathcal Z_{\rm sep}\le\mathcal Z_{\rm pin}\le e^{\ell_1}Z.
\end{gathered}
\tag{8}
\]
The heat inequalities follow from min–max and compact form embedding, not operator monotonicity of the exponential. The same bounds at \(\beta/2\) give finite Gibbs energy and positive pin moments before any trial identity is used. The normalized heat states are faithful on the full physical space. In particular \(\Gamma_\xi^{\rm sep}\) is the Gibbs state of the restricted form operator; it is not defined by projecting an ambient Gibbs operator.

## Actual cost and record

Write \(\overline U_G=\sum_\xi p_\xi\langle U_{G,\xi}\rangle_\xi\), and similarly for other branch-dependent quantities. The joint construction and the two variance proofs give
\[
\begin{gathered}
\overline U_G\le\frac{225}{2}\kappa_G,\qquad
\overline U_F\le\frac52\kappa_F,\qquad
\overline{\langle H\rangle}=\langle H\rangle_\rho+W,\quad W=O_{m,I}(\sqrt N),\\
B_G:=\operatorname{Tr}\bar\rho V_G
\le32\kappa_G\frac{n-n^{-1}}{1+x}\langle(\operatorname{tr}Q)^2\rangle_\rho,\\
B_F:=\operatorname{Tr}\bar\rho V_F
\le\frac{64\kappa_F b}{Na}\langle R^2\rangle_\rho,
\qquad B:=B_G+B_F=O_{m,I,k,\kappa_G,\kappa_F}(N).
\end{gathered}
\tag{9}
\]
The Gram multiplier \(V_G\) is scalar and both channels preserve its mean. The corresponding assertion for \(V_F\) is false in general. Instead, full physical support permits its simultaneous gauge average \(\mathcal V_A=\mathbb E_U(F_{A,U}-aF)^2\); the companion proves \(0\le\mathcal V_A\le64Nb(1-a)R^2I\) and uses the actual preserved radius moment to obtain (9). Its finer finite-channel estimate is
\[
\left|B_F-\frac{\kappa_F\langle\mathcal V_A\rangle_\rho}{N^2a(1-a)}\right|
\le\frac{2304\kappa_Fb}{N^3a}\langle R^4\rangle_\rho
=O_{m,I,k,\kappa_F}(1).
\tag{10}
\]
This explicitly keeps the change under the spectral Yukawa channel. The fixed-\(k\) estimates are large-rank estimates; the finite prefix \(k+2\le N<2k\) is harmless for summability statements.

All record manipulations below involve finite quantities before subtraction. The actual separated energy mean is
\[
\sum_\xi p_\xi\langle H_\xi^{\rm sep}\rangle_\xi
=\langle H\rangle_\rho+W+\overline U_G+\overline U_F+B<\infty,
\qquad
-\beta\langle H_\xi^{\rm sep}\rangle_\xi
\le\log Z_\xi^{\rm sep}\le\log Z.
\tag{11}
\]
The second inequality uses the actual branch as a Gibbs trial and drops its nonnegative entropy. Thus \(\sum p_\xi|\log Z_\xi^{\rm sep}|<\infty\). The original pin logarithms already have this property. The finite actual label entropy and branch entropy means in the joint theorem then give finite classical and quantum relative entropies for both reference laws.

With \(\mathfrak D_{\rm pin}=D(p\Vert r^{\rm pin})+\sum p_\xi D(\sigma_\xi\Vert\Gamma_\xi^{\rm pin})\le C_{\rm joint}\), the exact new record and the exact old-law record are
\[
\begin{aligned}
\mathfrak D_{\rm sep}
&:=D(p\Vert r^{\rm sep})+\sum_\xi p_\xi D(\sigma_\xi\Vert\Gamma_\xi^{\rm sep})\\
&=\mathfrak D_{\rm pin}+\beta B+\log\frac{\mathcal Z_{\rm sep}}{\mathcal Z_{\rm pin}}
\le C_{\rm joint}+\beta B,\\
D(p\Vert r^{\rm pin})+\sum_\xi p_\xi D(\sigma_\xi\Vert\Gamma_\xi^{\rm sep})
&=\mathfrak D_{\rm pin}+\beta B+\sum_\xi p_\xi\log\frac{Z_\xi^{\rm sep}}{Z_\xi^{\rm pin}}
\le C_{\rm joint}+\beta B.
\end{aligned}
\tag{12}
\]
These are distinct reference records. Data processing applies to either record through any common physical channel, including natural dilation and taking a corner marginal, but its reference output remains the actual processed full-reference state.

The same-rank heat correction obeys an explicit sandwich. Set \(H_L=H(p)\) and \(\delta S=\sum p_\xi S(\sigma_\xi)-S(\rho)\), for which \(H_L+\delta S\ge0\). The direct Gibbs identities give
\[
\begin{gathered}
\mathfrak D_{\rm sep}
=\log\frac{\mathcal Z_{\rm sep}}Z
+\beta(W+\overline U_G+\overline U_F+B)-H_L-\delta S,\\
-\beta(W+\overline U_G+\overline U_F+B)
\le\log\frac{\mathcal Z_{\rm sep}}Z\le\ell_1.
\end{gathered}
\tag{13}
\]
Consequently the proved separated-record budget divided by \(d_n\) is only \(O_k(N^{-1})\). No summable full separation estimate follows from (9).

## Retained corner pin

The corner part is cheaper than the full added separation form. Put \(D_F=F_A-aF\). Haar averaging gives \(\mathbb E_U D_{F,U}=0\), with \(F-f_\xi\) invariant. The average anticommutator of these two operators therefore vanishes, even though they do not commute. Expanding each corner square in (3), and applying the analogous scalar calculation to the Gram square, yields for every physical branch and then in actual mean
\[
\boxed{
\overline U_{A,G}=\alpha\overline U_G+(1-\alpha)B_G,\qquad
\overline U_{A,F}=a\overline U_F+(1-a)B_F.
}
\tag{14}
\]
The label is fixed during each Haar average. No corner charge preservation is used.

Let \(\overline U_A=\overline U_{A,G}+\overline U_{A,F}\). Combining (9) and (14) gives a concrete bound
\[
\boxed{
\begin{aligned}
\overline U_A\le{}&\frac{225}{2}\alpha\kappa_G+\frac52a\kappa_F
+\frac{32\kappa_Gk\alpha}{x}\langle(\operatorname{tr}Q)^2\rangle_\rho\\
&+\frac{64\kappa_Fb(1-a)}{Na}\langle R^2\rangle_\rho
=O_{m,I,k,\kappa_G,\kappa_F}(1).
\end{aligned}}
\tag{15}
\]
The exact Gram simplification is \((1-\alpha)(n-n^{-1})/(1+x)=k\alpha/x\). For fixed \(k\), \(1-a=O_k(N^{-1})\), \(b=O_k(N)\), and the established input moments are \(\langle R^2\rangle_\rho=O(N)\), \(\langle(\operatorname{tr}Q)^2\rangle_\rho=O(1)\). These facts prove the last equality.

Under the natural corner dilation \(Y_I=x^{-1/2}X_{I,A}\), write \(Q^{(n)}=n^{-1}(\operatorname{Tr}Y_IY_J)_{IJ}\) and \(Y^{(n)}=F_n/n^2\). The exact normalization is
\[
\begin{gathered}
Q^{(n)}=x^{-2}Q_A,\qquad F_n=x^{-1/2}F_A,\\
U^A_\xi:=U_{A,G,\xi}+U_{A,F,\xi}
=\frac{\kappa_G}{c_G}n^2\|Q^{(n)}-c_GC_j\|_{\rm F}^2
+\frac{\kappa_F}{c_G}n^2\bigl(Y^{(n)}-c_G\sqrt x\,c_r\bigr)^2,\\
\kappa_G\le\kappa_G/c_G\le4\kappa_G/3,\qquad
\kappa_F\le\kappa_F/c_G\le4\kappa_F/3.
\end{gathered}
\tag{16}
\]
Here \(U^A_\xi\) denotes the naturally conjugated operator in the second line. Its expectation on the dilated actual corner marginal is exactly the expectation used in (15). In particular the Yukawa center scales as \(c_G\sqrt x\,c_r\); using the undilated coefficient \(a\) as its normalized center would be incorrect.

## Canonical charged reference

Set \(\mu_\xi=U_x\sigma_\xi U_x^*\), using the natural dilation. Keep its actual corner charge law \(s_{\xi\lambda}\), carrier pair \(|\Omega_\lambda\rangle\), actual corner multiplicity states \(\sigma_{\xi\lambda}\), and actual boundary multiplicity states \(\tau_{\xi\lambda}\). Its full state may retain charge coherence. The canonical pinned comparison changes only the corner Gibbs factor:
\[
\begin{gathered}
H^A_{\lambda,\xi}=H_{n,m,\lambda}+U^A_\xi,\qquad
Z^A_{\lambda,\xi}=\operatorname{Tr}e^{-\beta H^A_{\lambda,\xi}},\qquad
\Gamma^A_{\lambda,\xi}=e^{-\beta H^A_{\lambda,\xi}}/Z^A_{\lambda,\xi},\\
Z^A_{s,\xi}=\operatorname{Tr}_{n\text{-singlet}}e^{-\beta(H_{n,m}+U^A_\xi)},\qquad
0<Z^A_{\lambda,\xi}\le Z_\lambda,\qquad 0<Z^A_{s,\xi}\le Z_n^s,\\
\mathcal T^A_\xi=\bigoplus_\lambda s_{\xi\lambda}
|\Omega_\lambda\rangle\langle\Omega_\lambda|
\otimes\Gamma^A_{\lambda,\xi}\otimes\tau_{\xi\lambda}.
\end{gathered}
\tag{17}
\]
All nonzero ambient charge multiplicity spaces have these faithful finite heat states. The corner pin commutes with \(SU(n)\). Its closed form domain in each sector is the restriction of \(\mathcal Q(H_{n,m})\cap\mathcal Q(R_n^4)\). This follows as in (6)–(7), now using the ambient lower bound \(H_{n,m}\ge T_n+V_n+M_n/2-C_n\), \(C_n=32d_n/m^2\). In particular \(F_n^2\le(128d_n/m^2)(H_{n,m}+C_n)\), so the Yukawa pin does not add another form-domain condition. Min–max and the smaller-temperature heat trace justify (17).

Fresh finiteness under the actual new law is needed for the charged comparison. Let \(E^A_{\xi\lambda}=\operatorname{Tr}\sigma_{\xi\lambda}H^A_{\lambda,\xi}\). The joint theorem supplies \(\overline E_A=\sum p_\xi\operatorname{Tr}\mu_{A,\xi}H_{n,m}=O(d_n)\) and finite actual cut entropies. Together with (15), the actual sector trials prove
\[
\begin{gathered}
E^A_{\xi\lambda}\ge-C_n,\qquad
\sum_{\xi,\lambda}p_\xi s_{\xi\lambda}(E^A_{\xi\lambda}+C_n)
=\overline E_A+\overline U_A+C_n<\infty,\\
-\beta E^A_{\xi\lambda}\le\log Z^A_{\lambda,\xi}\le\log Z_{n,m}^{\rm ambient},\qquad
\sum_{\xi,\lambda}p_\xi s_{\xi\lambda}|\log Z^A_{\lambda,\xi}|<\infty.
\end{gathered}
\tag{18}
\]
The singlet heat logarithms also have a finite actual average. A gauge-invariant bosonic Gaussian of mass \(n\) and fixed positive frequency \(\omega\), tensored with the invariant vacuum of eight complex adjoint fermions, is an admissible singlet trial. Wick contraction gives \(\langle T_n+M_n\rangle=9d_n(\omega+m^2/\omega)/4\), \(\langle V_n\rangle=9d_n/\omega^2\), and \(\langle F_n\rangle=0\). Thus its energy is \(O_m(n^2)\), \(\langle R_n^2\rangle=O(n)\), and \(\langle R_n^4\rangle=O(n^2)\). The Clifford estimate \(F_n^2\le32nd_nR_n^2I\), the bounded coefficients in (16), and the elementary shifted-square inequality give
\[
-\log Z^A_{s,\xi}\le C_{m,I,\kappa_G,\kappa_F}n^2
\bigl(1+\|C_j\|_{\rm F}^2+c_r^2\bigr),\qquad
\log Z^A_{s,\xi}\le\log Z_n^s,\qquad
\sum_\xi p_\xi|\log Z^A_{s,\xi}|<\infty.
\tag{19}
\]
The last assertion uses the actual center second-moment bound from the joint instrument. The Gaussian trial can be cut off in the common form norm. This establishes heat-log finiteness without a charge-uniform estimate or an assumption about rare branches.

Let \(R_{{\rm sec},\xi}\), \(R_{{\rm joint},\xi}=D(\mu_\xi\Vert\mathcal T_\xi)\), \(L_\xi=\sum s_{\xi\lambda}\log d_\lambda\), and \(H_\xi^{\rm ch}=H(s_{\xi\cdot})\) be exactly the unpinned-corner quantities of the joint theorem. Define
\[
\begin{gathered}
R^A_{{\rm sec},\xi}=\sum_\lambda s_{\xi\lambda}D(\sigma_{\xi\lambda}\Vert\Gamma^A_{\lambda,\xi}),\qquad
R^A_{{\rm joint},\xi}=D(\mu_\xi\Vert\mathcal T^A_\xi),\\
R_{\theta,\xi}=(1-\theta)R_{{\rm sec},\xi}+\theta R_{{\rm joint},\xi},\qquad
R^A_{\theta,\xi}=(1-\theta)R^A_{{\rm sec},\xi}+\theta R^A_{{\rm joint},\xi},\quad 0\le\theta\le1.
\end{gathered}
\tag{20}
\]
Actual boundary support and faithful corner factors give the required support inclusion, including charge coherence. The actual charge, carrier, and multiplicity entropy decompositions, (18), and (19) make the relevant cross entropies and all averages finite. Subtracting finite Gibbs identities therefore gives both changes, with the same sign and coefficient:
\[
R^A_{\bullet,\xi}-R_{\bullet,\xi}
=\beta\operatorname{Tr}\mu_{A,\xi}U^A_\xi
+\sum_\lambda s_{\xi\lambda}\log\frac{Z^A_{\lambda,\xi}}{Z_\lambda},
\qquad \bullet\in\{\mathrm{sec},\mathrm{joint}\}.
\tag{21}
\]
The actual boundary state is fixed during this change; its modular term cancels between the two joint references. It is not replaced by a boundary state of the full separated Gibbs operator.

Define the complete charged heat combinations by
\[
\begin{gathered}
a_\lambda=\log Z_\lambda-\log d_\lambda-\log Z_n^s,\qquad
a^A_{\lambda,\xi}=\log Z^A_{\lambda,\xi}-\log d_\lambda-\log Z^A_{s,\xi},\\
\mathcal C_{\theta,\xi}=\sum_\lambda s_{\xi\lambda}a_\lambda
+2(1-\theta)L_\xi-R_{\theta,\xi}-\theta H_\xi^{\rm ch},\\
\mathcal C^A_{\theta,\xi}=\sum_\lambda s_{\xi\lambda}a^A_{\lambda,\xi}
+2(1-\theta)L_\xi-R^A_{\theta,\xi}-\theta H_\xi^{\rm ch}.
\end{gathered}
\tag{22}
\]
The two weights in (20) sum to one. Substituting (21) and changing the heat coefficients in the same expression cancels every charged-sector heat logarithm:
\[
\boxed{
\mathcal C_{\theta,\xi}
=\mathcal C^A_{\theta,\xi}
+\beta\operatorname{Tr}\mu_{A,\xi}U^A_\xi
+\log\frac{Z^A_{s,\xi}}{Z_n^s}
\le\mathcal C^A_{\theta,\xi}
+\beta\operatorname{Tr}\mu_{A,\xi}U^A_\xi.
}
\tag{23}
\]
Consequently, for every fixed deletion \(k\),
\[
\frac{\overline{\mathcal C}_\theta}{d_n}
\le\frac{\overline{\mathcal C}^A_\theta}{d_n}
+\frac{\beta\overline U_A}{d_n},\qquad
\frac{\beta\overline U_A}{d_n}=O_{m,I,k,\kappa_G,\kappa_F}(N^{-2}),\qquad
\sum_{N\ge k+2}\frac{\beta\overline U_A}{d_n}<\infty.
\tag{24}
\]
This is a proved summable replacement for a retained part of the leading comparison. It is a one-sided statement about the complete expression: the omitted singlet heat correction in (23) is nonpositive, and no equally small absolute bound on it is asserted.

For the original true-pin modular decomposition in the joint theorem, changing only the canonical corner factor gives the same shift in \(\mathfrak M_{\rm sec}\) and \(\mathfrak M_{\rm joint}\):
\[
\mathfrak M^A_\theta-\mathfrak M_\theta
=\beta\overline U_A
+\sum_{\xi,\lambda}p_\xi s_{\xi\lambda}\log\frac{Z^A_{\lambda,\xi}}{Z_\lambda},\qquad
\overline R^A_\theta=\mathfrak M^A_\theta+\mathfrak E_\theta.
\tag{25}
\]
The recorded divergence remainder \(\mathfrak E_\theta\), its actual label and charge terms, and the true pinned boundary logarithm are unchanged. Thus (23)–(24) can be inserted directly into the complete rank upper comparison while preserving its existing single recorded budget.

## Remaining comparison

The full separated reference is still coupled. In particular \(F_R=F_B+F_{\rm mix}\) acts on corner variables and fermions, and its square contains \(F_{\rm mix}^2\) and \(\{F_B-(1-a)f_\xi,F_{\rm mix}\}\). The full gauge constraint and the coupled original Hamiltonian remain. Equations (4), (8), and (16) therefore do not factor its physical heat operator, and data processing of (12) does not identify its true corner marginal with (17). Formula (5) is an exact additional obstruction to removing the projection before squaring.

For a summable full separation allowance, both costs in (9) still need improvement. The companion explicitly isolates
\[
\mathcal V_A=4Na(1-a)R^2I+\mathcal Q_A,\qquad
\langle\mathcal Q_A\rangle_\rho\le C_kN^{2-\delta_F}
\ \Longrightarrow\ B_F=O_k(1+N^{1-\delta_F}),\quad 0<\delta_F\le1.
\tag{26}
\]
Its \(\mathcal Q_A\) is the specified boson-quadratic four-fermion contraction, not an unnamed variance; (10) makes this an original-Gibbs sufficient premise. It is not proved by the current moment inputs.

The second premise is also explicit. Equation (12) of the fully read frozen [physical scalar separation](../work/physical-separated-pin.md), including the exceptional pair \((N,n)=(3,2)\), gives \(B_G\le\kappa_G[15\langle R^4\rangle_\rho/N^2+13n\langle\operatorname{Tr}(\sum_I X_I^2)^2\rangle_\rho/N^2]\). Both joint channels preserve this scalar multiplier. Hence the distinct original-Gibbs estimate \(\langle\operatorname{Tr}(\sum_I X_I^2)^2\rangle_\rho\le C_{m,I}N^{2-\delta_G}\), \(0<\delta_G\le1\), would imply \(B_G=O_k(1+N^{1-\delta_G})\). More generally it suffices that \(\sum_N B_G/d_n<\infty\). The scalar transport's present \(O(N)\) bound cannot be discarded. A non-Gibbs physical example would only rule out a proposed all-state shortcut, not the required Gibbs estimate.

All separated and canonical formulas also apply at the translated centers \(C_j-S/(2\kappa_G)\), \(c_r-u/(2\kappa_F)\). The additions in (4) are independent of these centers. On the frozen theorem's source band \(\|S\|\le b_G/N\), \(|u|\le b_F/N\), its actual pin bound replaces the two zero-source bounds in (9) by another uniform constant. The proof of (14) and hence the \(O_k(1)\) corner estimate still apply, and translated center second moments still justify (19).

Finally, use the original linear-source Hamiltonian \(K_\xi(z)=H+U_\xi+N^2\operatorname{tr}(SQ)+uF\), its Gibbs state \(\Gamma_{\xi,z}\), and \(\Psi(z)=\sum_\xi p_\xi\log\operatorname{Tr}_{\rm phys}e^{-\beta K_\xi(z)}\), with the fixed actual law. The original joint source accounting remains exact:
\[
\begin{gathered}
s_\xi(S,u)=N^2\left[\operatorname{tr}(SC_j)+uc_r
-\frac{\|S\|^2}{4\kappa_G}-\frac{u^2}{4\kappa_F}\right],\\
\sum_\xi p_\xi D(\Gamma_{\xi,z_0}\Vert\Gamma_{\xi,z_1})
=\Psi(z_1)-\Psi(z_0)-D\Psi(z_0)[z_1-z_0],\qquad z=(S,u).
\end{gathered}
\tag{27}
\]
The binwise scalar and first-order heat derivative are retained. Neither the summable canonical replacement (24) nor the second-order source divergence removes the true boundary modular expectation, interaction defect, charged carrier contribution, or overlap term from the leading rank comparison. No full thermal-limit or low-temperature coefficient claim follows from this partial transport result.
