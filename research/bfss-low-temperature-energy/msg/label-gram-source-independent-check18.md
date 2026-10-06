# Independent label-dependent Gram source check

This note checks the affine source proposed in the [task](label-gram-source-task18.md), using the fixed instrument and moment inputs of the [weak-Gram response](weak-gram-joint-response18.md). The [entry](../ENTRY.md) and [problem](../input/problem.md) were read. It is an independent calculation for incorporation into the parent derivation; the original instrument, all labels, actual probabilities, and actual branch states remain fixed. The derivation below treats either the original physical reference or the full separated physical reference. It requires no fourth moment of the Gram label.

## Definition and exact scalar

Fix \(m>0\), \(\beta\in[\beta_-,\beta_+]\Subset(0,\infty)\), \(\kappa_0,\kappa_F>0\), and \(N>n\ge2\). Set \(g=\kappa_0/\sqrt N\). All symmetric matrices use the trace inner product in the same orthonormal \(45\)-coordinate basis as the actual lattice \(C_j=j/N\). Put

\[
w(C)=\tfrac12[(\operatorname{tr}C)^2-\operatorname{tr}(C^2)],\qquad
\mathsf LC=(\operatorname{tr}C)I-C,\qquad D_j=\|\mathsf LC_j\|^2.
\tag{1}
\]

The self-adjoint map \(\mathsf L\) has eigenvalues \(8\) and \(-1\); hence \(\|\mathsf L\|=8\), \(\langle\mathsf LC,C\rangle=2w(C)\), and \(|w(C)|\le4\|C\|^2\). For real \(h\), define

\[
\begin{gathered}
C_j(h)=T_hC_j,\qquad T_h=I-\frac{h}{2gN}\mathsf L,\\
U_\xi(h)=gN^2\|Q-C_j(h)\|^2+\kappa_FN^2(Y-c_r)^2,\\
G_j=N[\langle\mathsf LC_j,Q\rangle-w(C_j)],\qquad
K_\xi^\diamond(h)=H+U_\xi(0)+V^\diamond+hG_j.
\end{gathered}
\tag{2}
\]

Here \(V^{\rm pin}=0\) and \(V^{\rm sep}=V_G+V_F\) are the full positive separation forms from the response. Every square is an ambient square restricted as a form to the physical singlet space. Completing the square gives the exact identity

\[
\begin{gathered}
K_\xi^\diamond(h)=H+U_\xi(h)+V^\diamond+s_j(h)I,\\
s_j(h)=hNw(C_j)-\frac{h^2}{4g}D_j.
\end{gathered}
\tag{3}
\]

In particular, the linear scalar is \(hNw(C_j)\), not \(2hNw(C_j)\). It is potentially of order \(N\) in the actual law and is retained throughout. The affine family and the positive-pin family have identical normalized Gibbs states.

## Deformed lattice

Fix \(|h|\le b\). On the explicit tail

\[
N\ge \max\{3,(8b/\kappa_0)^2\},
\qquad
\|T_h-I\|\le\tfrac12,
\qquad
\tfrac12\le s_{\min}(T_h)\le\|T_h\|\le\tfrac32.
\tag{4}
\]

For every spectral value \(q\in\mathbb R^{45}\), invertibility yields

\[
\begin{aligned}
\sum_{j\in\mathbb Z^{45}}
e^{-\beta\eta gN^2\|q-T_hj/N\|^2}
&\le\sum_j e^{-\beta\eta g\|NT_h^{-1}q-j\|^2/4}\\
&\le\left(1+\sqrt{\frac{4\pi}{\beta\eta g}}\right)^{45}.
\end{aligned}
\tag{5}
\]

The first inequality is pointwise, so there is no Jacobian or label multiplicity factor. The second is the ordinary product Gaussian lattice bound. This proof applies to the particular invertible linear image of the lattice, rather than to arbitrary independent label shifts. The unchanged Yukawa lattice supplies its usual one-dimensional factor. Since \(Q\) and \(F\) commute, physical Golden–Thompson and positive form ordering give, for \(\eta>0\),

\[
\begin{gathered}
\widehat Z_{\xi,\eta}^\diamond(h)
=\operatorname{Tr}_{\rm phys}e^{-\beta[H+\eta(U_\xi(h)+V^\diamond)]},\\
0<\sum_\xi\widehat Z_{\xi,\eta}^\diamond(h)
\le e^{\ell_{\eta,N}^{\rm def}}Z,\\
\ell_{\eta,N}^{\rm def}
=45\log\left(1+\sqrt{\frac{4\pi}{\beta\eta\kappa_0}}N^{1/4}\right)
+\log\left(1+\sqrt{\frac{\pi}{\beta\eta\kappa_F}}\right)
\le L_\eta^{\rm def}+\frac{45}{4}\log N,\\
L_\eta^{\rm def}
=45\log\left(1+\sqrt{\frac{4\pi}{\beta_-\eta\kappa_0}}\right)
+\log\left(1+\sqrt{\frac{\pi}{\beta_-\eta\kappa_F}}\right).
\end{gathered}
\tag{6}
\]

The translated center remains fixed as \(\eta\) varies. No lattice bound is claimed at a singular \(T_h\) outside the stated tail.

## Actual center and pin moment

Write \(\mathbb E\) for the complete actual law together with the actual branch expectation where an observable is present. The established inputs are

\[
\begin{gathered}
\mathbb E\|Q-C_j\|^2\le\frac{225}{2N^2},\qquad
\mathbb E(Y-c_r)^2\le\frac{5}{2N^2},\\
\mathbb E\|Q\|^2=\langle\|Q\|^2\rangle_\rho\le C_4,
\qquad
\mathbb EY^2\le32C_R.
\end{gathered}
\tag{7}
\]

The first equality uses preservation of all functions of the commuting Gram observable. The Yukawa estimate follows from \(F^2\le32N(N^2-1)R^2I\) and \(\langle R^2\rangle_\rho\le C_RN\). Consequently, the complete center second moments obey

\[
\begin{gathered}
\mathbb E\|C_j\|^2\le J_N:=2C_4+225/N^2,
\qquad
\mathbb E c_r^2\le J_{F,N}:=64C_R+5/N^2,\\
\overline D:=\sum_\xi p_\xi D_j\le D_N:=64J_N,
\qquad
\mathbb E\|C_j(h)\|^2\le\tfrac94J_N.
\end{gathered}
\tag{8}
\]

The last inequality uses the stated tail. In particular all actual centers, including the translated Gram centers and fixed Yukawa centers, have the needed second moments. Expanding the Gram square, followed by Cauchy–Schwarz in the actual joint law, gives

\[
\begin{gathered}
\overline U(h)=\overline U(0)
+hN\mathbb E\langle\mathsf LC_j,Q-C_j\rangle
+\frac{h^2}{4g}\overline D,\\
\left|hN\mathbb E\langle\mathsf LC_j,Q-C_j\rangle\right|
\le |h|\sqrt{225\overline D/2},\\
\overline U(h)\le U_{b,N}^{\rm lab}
:=\frac{225}{2}g+\frac52\kappa_F
+b\sqrt{225D_N/2}+\frac{b^2D_N}{4g}=O(\sqrt N).
\end{gathered}
\tag{9}
\]

The cross term is only \(O(1)\); the translated square scalar costs \(O(\sqrt N)\). No independence of the two labels or of a label and its branch observable is used.

## Complete record and chosen-family reference moment

Let \(\widehat Z_\xi^\diamond(h)=\widehat Z_{\xi,1}^\diamond(h)\), let \(\Gamma_\xi^\diamond(h)\) be its genuine normalized physical Gibbs state, and put

\[
\begin{gathered}
\mathcal Z^\diamond(h)=\sum_\xi\widehat Z_\xi^\diamond(h),
\qquad r_\xi^\diamond(h)=\widehat Z_\xi^\diamond(h)/\mathcal Z^\diamond(h),\\
B^{\rm pin}=0,\qquad
B^{\rm sep}=\mathbb EV
\le16\kappa_0C_4\sqrt N+C_Y\kappa_FC_R,
\qquad C_Y=16\cdot213888/9.
\end{gathered}
\tag{10}
\]

With the unchanged \(W_N\le w_0+w_1\sqrt N\), \(H(p)\), and \(\delta S=\sum p_\xi S(\sigma_\xi)-S(\rho)\), the exact complete record is

\[
\begin{aligned}
\mathfrak D^\diamond(h)
&=D(p\Vert r^\diamond(h))+
\sum_\xi p_\xi D(\sigma_\xi\Vert\Gamma_\xi^\diamond(h))\\
&=\log\frac{\mathcal Z^\diamond(h)}Z
+\beta[W_N+\overline U(h)+B^\diamond]-H(p)-\delta S\\
&\le C_{b,N}^\diamond
:=\ell_{1,N}^{\rm def}
+\beta[W_N+U_{b,N}^{\rm lab}+B^\diamond]
=O(\sqrt N).
\end{aligned}
\tag{11}
\]

For the complete instrument \(H(p)+\delta S\ge0\). The exact identity involves only positive-pin heat traces in the normalized label law. Actual branch trials, (7)–(9), and the unchanged entropy bounds show that every countable logarithm and relative entropy in (11) is finite before subtraction.

At the same translated centers, compare the chosen family at factors \(1\) and \(1/2\) multiplying its entire positive addition \(U_\xi(h)+V^\diamond\). Gibbs variation, the actual branch trial, the log-sum inequality, and \(H(p)+\delta S\ge0\) give

\[
\begin{gathered}
\sum_\xi p_\xi
\langle U_\xi(h)+V^\diamond\rangle_{\Gamma_\xi^\diamond(h)}
\le P_{b,N}^\diamond,\\
P_{b,N}^\diamond
:=\frac{2\ell_{1/2,N}^{\rm def}}\beta
+2W_N+2U_{b,N}^{\rm lab}+2B^\diamond
=O(\sqrt N).
\end{gathered}
\tag{12}
\]

For clarity, before using the entropy sign the right side of half the bound multiplied by \(\beta\) is \(\ell_{1/2,N}^{\rm def}+\beta(W_N+\overline U+B^\diamond)-H(p)-\delta S\). Thus no uncancelled label entropy is inserted into (12). This proves the pin moment in the family actually selected, including the separated family.

All constants implicit in (9), (11), and (12) depend only on the fixed parameters and the already established \(C_R,C_4,C_T\). For example \(D_N\le D_*:=64(2C_4+225)\) and

\[
\begin{gathered}
U_{b,N}^{\rm lab}\le C_U\sqrt N,\qquad
C_U=225\kappa_0/2+5\kappa_F/2+b\sqrt{225D_*/2}+b^2D_*/(4\kappa_0),\\
B^\diamond\le C_B^\diamond\sqrt N,
\quad C_B^{\rm pin}=0,
\quad C_B^{\rm sep}=16\kappa_0C_4+C_Y\kappa_FC_R,\\
P_{b,N}^\diamond\le C_P^\diamond\sqrt N,\qquad
C_P^\diamond=2L_{1/2}^{\rm def}/\beta_-+45/(2\beta_-)
+2w_0+2w_1+2C_U+2C_B^\diamond.
\end{gathered}
\tag{13}
\]

Here \(\log N\le\sqrt N\) was used.

## Countable first derivative

The source-inclusive fixed-law pressure is

\[
\Psi^\diamond(h)=\sum_\xi p_\xi
[\log\widehat Z_\xi^\diamond(h)-\beta s_j(h)].
\tag{14}
\]

At each fixed \(N\), every label has the common quartic form domain from the weak-Gram theorem. Per-label heat differentiation can be justified more explicitly. Put \(A_\xi^\diamond(0)=H+U_\xi(0)+V^\diamond\). The multiplication-operator inequality

\[
G_j^2\le2N^2w(C_j)^2I+\frac{2D_j}{g}U_{G,\xi}(0)
\le c_\xi[A_\xi^\diamond(0)+1]
\tag{14a}
\]

shows that \(G_j[A_\xi^\diamond(0)+1]^{-1/2}\) is bounded for every fixed label. Thus the affine Hamiltonians form an analytic operator family on \(D(A_\xi^\diamond(0))\); heat finiteness at \(\beta/2\) supplies trace control for the per-label Duhamel derivative. These label-dependent \(c_\xi\), which may contain \(\|C_j\|^4\), are never averaged. To justify differentiation of the countable average, choose any \(b'>b\) and define

\[
\begin{gathered}
E_\xi=\langle H\rangle_{\sigma_\xi},\quad
U_\xi^0=\langle U_\xi(0)\rangle_{\sigma_\xi},\quad
v_\xi^\diamond=\langle V^\diamond\rangle_{\sigma_\xi},\\
M_\xi^\diamond=
\frac2\beta[\log Z(\beta/2)]_+
+2E_\xi+4U_\xi^0+2v_\xi^\diamond+\frac{(b')^2D_j}{g}.
\end{gathered}
\tag{15}
\]

For \(|h|\le b'\), the square inequality gives \(U_\xi(h)\le2U_\xi(0)+(b')^2D_j/(2g)\). Smaller-temperature convexity and the actual branch trial then imply

\[
\langle H+U_\xi(h)+V^\diamond\rangle_{\Gamma_\xi^\diamond(h)}
\le M_\xi^\diamond,\qquad
\sum_\xi p_\xi M_\xi^\diamond<\infty.
\tag{16}
\]

The positive physical \(H\) and all positive additions can each be bounded by this total. Since \(\langle\mathsf LC_j,C_j(h)\rangle-w(C_j)=w(C_j)-hD_j/(2gN)\), a direct first-moment bound yields

\[
\begin{aligned}
\langle|G_j|\rangle_{\Gamma_\xi^\diamond(h)}
&\le4N\|C_j\|^2+\frac{b'D_j}{2g}
+\sqrt{\frac{D_jM_\xi^\diamond}{g}}
=:J_\xi^\diamond,\\
\sum_\xi p_\xi\sqrt{D_jM_\xi^\diamond/g}
&\le\sqrt{\frac{\overline D}{g}
\sum_\xi p_\xi M_\xi^\diamond}<\infty.
\end{aligned}
\tag{17}
\]

Thus \(\beta J_\xi^\diamond\) is an explicit summable per-label dominator for the first derivative on a larger interval. The heat functions themselves are dominated by their branch trial lower bound, heat upper bound \(\log Z\), and \(|s_j(h)|\le4b'N\|C_j\|^2+(b')^2D_j/(4g)\). Dominated differentiation and the labelwise continuity give

\[
\frac{d}{dh}\Psi^\diamond(h)
=-\beta\sum_\xi p_\xi\langle G_j\rangle_{\Gamma_\xi^\diamond(h)},
\qquad \Psi^\diamond\in C^1([-b,b]).
\tag{18}
\]

The dominator uses \(\sum pD_j\) and \(\sum pM_\xi^\diamond\), not \(\sum pD_jM_\xi^\diamond\). Squaring (17) and averaging would generally demand information not available here. No second derivative is claimed or used.

## Finite source segment

For \(h_t=h_0+t\Delta h\) inside the band, set \(\mathcal P_h^\diamond=\bigoplus_\xi p_\xi\Gamma_\xi^\diamond(h)\) and

\[
\begin{gathered}
e(t)=\Delta h\,N\sum_\xi p_\xi
\langle\mathsf LC_j,Q-C_j(h_t)\rangle_{\Gamma_\xi^\diamond(h_t)},\\
|e(t)|\le |\Delta h|
\sqrt{\overline D P_{b,N}^\diamond/g}.
\end{gathered}
\tag{19}
\]

Indeed apply the branch pin square bound, then weighted Cauchy–Schwarz across labels. Equivalently the varying label coefficient is \(A_\xi=(\Delta h)^2D_j/(gN^2)\), and the required step is \(\sum p\sqrt{A_\xi P_\xi}\le\sqrt{(\sum pA_\xi)(\sum pP_\xi)}\). The centered scalar has the exact drift

\[
\Delta h\,N[\langle\mathsf LC_j,C_j(h_0)\rangle-w(C_j)]
-\Delta h\,N[\langle\mathsf LC_j,C_j(h_t)\rangle-w(C_j)]
=\frac{t(\Delta h)^2D_j}{2g}.
\tag{20}
\]

The finite Gibbs identity and (18) now prove

\[
\begin{aligned}
D(\mathcal P_{h_0}^\diamond\Vert\mathcal P_{h_1}^\diamond)
&=\Psi^\diamond(h_1)-\Psi^\diamond(h_0)-\Delta h\,(\Psi^\diamond)'(h_0)\\
&=\beta\int_0^1[e(0)-e(t)]\,dt
+\frac{\beta(\Delta h)^2\overline D}{4g}\\
&\le2\beta|\Delta h|\sqrt{\overline D P_{b,N}^\diamond/g}
+\frac{\beta(\Delta h)^2\overline D}{4g}\\
&\le\beta_+\left[2|\Delta h|\sqrt{D_*C_P^\diamond/\kappa_0}
+\frac{(\Delta h)^2D_*}{4\kappa_0}\right]\sqrt N.
\end{aligned}
\tag{21}
\]

The reversed segment satisfies the same estimate. Absolute integrability needed in the fixed-law Gibbs identity follows from (17), the finite heat logarithms, and the exact scalar (3). Thus neither direction uses a relative-entropy triangle or a second derivative.

## Actual-input pressure and scope

The quadratic identity and the complete pointer moment give

\[
\begin{gathered}
G_j=N[w(Q)-w(Q-C_j)],\\
\left|\overline G-N\langle w(Q)\rangle_\rho\right|
\le4N\mathbb E\|Q-C_j\|^2\le\frac{450}{N},\qquad
\overline G=\sum_\xi p_\xi\langle G_j\rangle_{\sigma_\xi}.
\end{gathered}
\tag{22}
\]

The equality between forgotten-state and input expectations of \(w(Q)\) follows because both instrument channels commute with every Gram component. Put \(A^\diamond(h)=\sum p_\xi D(\sigma_\xi\Vert\Gamma_\xi^\diamond(h))\). Subtracting the two actual branch Gibbs identities, including their scalars, gives

\[
\begin{gathered}
\Psi^\diamond(h_1)-\Psi^\diamond(h_0)
=-\beta\Delta h\,\overline G+A^\diamond(h_1)-A^\diamond(h_0),\\
0\le A^\diamond(h)\le C_{b,N}^\diamond,\\
\left|\Psi^\diamond(h_1)-\Psi^\diamond(h_0)
+\beta\Delta h\,N\langle w(Q)\rangle_\rho\right|
\le C_{b,N}^\diamond+\frac{450\beta|\Delta h|}{N}.
\end{gathered}
\tag{23}
\]

An endpoint-specific bound replaces the common \(C_{b,N}^\diamond\) by the larger of the two endpoint budgets. The scalar \(hNw(C_j)\), the scalar square, and the first-order pressure term have all been kept. For fixed deletion \(k=N-n\), division by \(n^2-1\) makes (11), (12), and (21) summable \(O_k(N^{-3/2})\) allowances; the pointer replacement error in (22) is still smaller. This identifies the bracket-Gram first-order contribution. It does not estimate the other commutator-potential term in the physical defect or the complete leading rank expression containing interaction, boundary modular, charged heat/carrier, and overlap contributions. Neither physical support nor the mixed Yukawa remainder has been removed.
