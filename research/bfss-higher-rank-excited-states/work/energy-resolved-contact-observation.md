# Energy-resolved contact observation

Date: 2026-10-14. Batch: 040. Status: an actual selected-channel spectral-density consequence of the finite-family observation, together with a precise obstruction to reading it as sharp-energy incoming transmission. The deduction awaits independent review. The unit [ENTRY](../ENTRY.md) was reread in full. The radial family and comparison precision are unchanged.

The [radial family theorem](radial-family-coercivity.md) implies nonzero actual binary radiation density on a positive-measure set of positive energies. It does not imply that the observation has full radial rank at any one energy, or that its source columns are a prescribed stationary incoming polarization. The latter distinction is substantive: [the energy-envelope calculation](energy-envelope-contact-cancellation.md) changes the leading contact coefficient when the input is made pure in frozen total-energy coordinates, while [the stationary flux-source identity](stationary-contact-flux-source.md) retains both Cauchy traces and both ends of a contact collar.

## Actual energy fiber

Retain the already fixed finite radial family $\mathcal E_N=\mathcal H_N\otimes V_\Lambda$, with $\Lambda=(6,6,6,0)$ and physical conjugation sign $-1$. No increase of $N$ is made. Write

$$
\varepsilon_h=h^{25/6},\qquad
\delta_h=h^{1/48},\qquad
G=G_N\otimes I_{V_\Lambda},\qquad
c=K\mu_\Theta|C_v|>0.
\tag{1}
$$

The exact isometric source and detector maps in the radial theorem obey

$$
M_h:=T_h^*e^{-it_{f,h}\mathbb H_h/h}S_h
=c\varepsilon_hG^{1/2}
+O_{\mathrm{op},N}(\varepsilon_h\delta_h).
\tag{2}
$$

All source endpoint factors, filters and full Clifford decorations remain in $S_h$.

Use the actual binary wave operator from [retained-source propagation](binary-effective-propagation.md#channel-wave-operator). Its reducing channel space and exact intertwining are

$$
\begin{aligned}
\mathcal C_h&=\operatorname{Ran}\left[
\mathbf1_{[0,\Lambda_c)}(A_h)
\mathbf1_{\{v_{\min}<|p_y|<v_{\max}\}}\right],\\
K_h&=A_h+\frac{|p_y|^2}{2},\qquad
W_h^*W_h=I_{\mathcal C_h},\\
W_he^{-itK_h/h}&=e^{-it\mathbb H_h/h}W_h
\quad(t\in\mathbb R).
\end{aligned}
\tag{3}
$$

The child Hamiltonian and its entire spectral measure are exact. The center Clifford factor and the residual gauge condition are retained. Put

$$
P_{\mathrm{bin},h}=W_hW_h^*,\qquad
I=\left[\frac{v_{\min}^2}{2},\,
\Lambda_c+\frac{v_{\max}^2}{2}\right]\Subset(0,\infty).
\tag{4}
$$

The range of $P_{\mathrm{bin},h}$ reduces $\mathbb H_h$, is contained in its absolutely continuous subspace, and has spectral support in $I$ exactly. It need not exhaust that subspace.

An explicit total-energy representation is obtained from the child spectral transform and the outer Fourier transform. If $\lambda$ is a child spectral value and $p_y=r\omega\in\mathbb R^9$, set

$$
r=\sqrt{2(E-\lambda)},\qquad
(\mathscr F_h a)(E;\lambda,\omega)
=r^{7/2}\widehat a(\lambda,r\omega).
\tag{5}
$$

The channel indicators in (3) are implicit. Since $dp_y=r^7\,dE\,d\omega$, this is an isometry onto a direct integral $\int_I^\oplus\mathfrak C_h(E)\,dE$. Each fiber includes the allowed child spectral fibers and every Clifford factor. Atomic or singular child spectral measure causes no difficulty: the outer coarea formula still gives Lebesgue total energy.

Define the finite-input energy fields

$$
\alpha_h(E)=(\mathscr F_hW_h^*S_h)(E),\qquad
\beta_h(E)=(\mathscr F_hW_h^*T_h)(E),\qquad
R_h(E)=\alpha_h(E)^*\alpha_h(E).
\tag{6}
$$

They are defined for almost every $E$; $R_h$ is a positive matrix-valued $L^1(I)$ function. It is the actual binary spectral density of the specified physical volume-source family. No evaluation of a general $L^2$ vector at a prescribed energy is being asserted. Changes of the channel spectral-fiber unitary do not change $R_h$.

## Integrated coercivity

The detector belongs to the range of $W_h$ by its construction. Hence $W_h^*T_h$ is an exact isometry, and

$$
\int_I\beta_h(E)^*\beta_h(E)\,dE=I,
\qquad
M_h=\int_I e^{-it_{f,h}E/h}
\beta_h(E)^*\alpha_h(E)\,dE.
\tag{7}
$$

These are exact identities. Cauchy--Schwarz in the direct integral, or the inequality $T_hT_h^*\le P_{\mathrm{bin},h}$, gives

$$
\boxed{
\begin{aligned}
\int_I R_h(E)\,dE
&=S_h^*P_{\mathrm{bin},h}S_h\\
&\ge M_h^*M_h\\
&\ge c^2h^{25/3}G
-C_Nh^{25/3+1/48}I.
\end{aligned}}
\tag{8}
$$

For sufficiently small $h$ this is at least $(c^2/2)h^{25/3}G$. This is a lower bound on the whole selected binary channel, not an asymptotic equality: other complete histories can contribute larger radiation to that channel.

Every fixed nonzero $F\in\mathcal E_N$ therefore has $\alpha_h(E)F\ne0$ on a set of positive Lebesgue measure in $I$. There is a quantitative nonvanishing statement without any density regularity assumption. Put $L=|I|$ and $m=\dim\mathcal E_N$. The set

$$
B_h=\left\{E\in I:
\operatorname{tr}R_h(E)\ge
\frac{c^2\operatorname{tr}G}{4L}h^{25/3}\right\}
\tag{9}
$$

has positive measure, since otherwise its integral would contradict (8). On this set,

$$
\boxed{
\|\alpha_h(E)\|_{\mathrm{op}}
\ge c\sqrt{\frac{\operatorname{tr}G}{4Lm}}\,h^{25/6}.
}
\tag{10}
$$

Here $\operatorname{tr}G/m=(N+1)/2$. Equation (10) controls the largest singular value; it does not control the smallest one. There is no quantitative lower bound for the measure of $B_h$ without a further upper bound or regularity estimate for the density.

## Resolvent and filter

The energy density has a representation involving the actual Hamiltonian alone:

$$
\Gamma_h(z)=S_h^*P_{\mathrm{bin},h}
(\mathbb H_h-z)^{-1}P_{\mathrm{bin},h}S_h
=\int_I\frac{R_h(\lambda)}{\lambda-z}\,d\lambda.
\tag{11}
$$

Consequently, at almost every energy,

$$
\boxed{
R_h(E)=\frac1\pi\lim_{\eta\downarrow0}
\operatorname{Im}\Gamma_h(E+i\eta).
}
\tag{12}
$$

The limit is in finite-matrix norm at Lebesgue points of $R_h$. It follows from the Poisson approximate identity. No full weighted limiting absorption theorem, real-part boundary limit, or continuity in $E$ is assumed.

Equivalently the sharp density is the derivative of the actual finite matrix measure:

$$
R_h(E)=\lim_{\ell\downarrow0}\frac1{2\ell}
S_h^*W_h\mathbf1_{[E-\ell,E+\ell]}(K_h)W_h^*S_h
\quad\text{for almost every }E.
\tag{13}
$$

For a bounded Borel filter $f$, exact intertwining gives

$$
\alpha_{h,f}(E)=f(E)\alpha_h(E),\qquad
\int_I|f(E)|^2R_h(E)\,dE
=S_h^*P_{\mathrm{bin},h}|f(\mathbb H_h)|^2
P_{\mathrm{bin},h}S_h.
\tag{14}
$$

A smooth compactly supported global energy filter equal to one on $I$ preserves (7)--(8) exactly. This assertion concerns the functional calculus of $\mathbb H_h$ and does not delete a different Dirichlet or local filter from the original preparation. A smaller energy window need not retain coercivity.

At every finite resolution $\eta>0$, the matrix $\pi^{-1}\operatorname{Im}\Gamma_h(E+i\eta)$ is positive definite on this finite source family. For example, with $d(E,I)=\max_{\lambda\in I}|E-\lambda|$, (8) yields

$$
\frac1\pi\operatorname{Im}\Gamma_h(E+i\eta)
\ge
\frac{\eta}{\pi(d(E,I)^2+\eta^2)}
\frac{c^2}{2}h^{25/3}G.
\tag{15}
$$

This lower bound tends to zero with $\eta$. It cannot be used as a nondegenerate sharp-energy lower bound.

## Rank barrier

Positive integrated Gram does not imply injectivity at any one energy, even with analytic energy dependence and the exact ordinary symmetry. The following abstract example isolates the failed inference; it is not a BFSS counterexample.

Choose $n=N+1\ge2$ orthonormal scalar profiles $g_1,\ldots,g_n\in L^2(I)$, let $g(E)$ be their row, and take a positive $n\times n$ matrix $B$. For small $\varepsilon>0$ put

$$
\alpha(E)=\varepsilon g(E)B,\qquad
\beta(E)=e^{-itE/h}g(E).
\tag{16}
$$

Then

$$
\int_I\beta^*\beta=I,
\qquad
\int_I e^{-itE/h}\beta^*\alpha=\varepsilon B,
\qquad
\int_I\alpha^*\alpha=\varepsilon^2B^2,
\tag{17}
$$

while $\alpha(E)$ has rank at most one at every energy. An orthogonal unobserved source summand with Gram $I-\varepsilon^2B^2$ makes the complete source synthesis isometric. Tensoring every map with $I_{V_\Lambda}$ retains the prescribed ordinary multiplet and leaves the radial multiplicity rank one. The profiles can be chosen analytic in the interval interior.

The radial modes in the packet theorem are independent energy profiles integrated over energy. They are not already a finite transverse Cauchy-data family at one energy. Its source synthesis $S_h$ is not an intertwiner from a prescribed incoming energy operator to $\mathbb H_h$. Equation (7) therefore cannot be replaced by a pointwise identity $\beta_h(E)^*\alpha_h(E)=c\varepsilon_hG^{1/2}$.

## Stationary boundary

The result proved here is an actual on-shell volume-source response, in the almost-everywhere spectral sense (11)--(13). Turning it into a map from prescribed incoming contact data requires an additional exact stationary Poisson identification. That map must retain the total-energy source coordinates, both Cauchy traces, and the original endpoint reconstruction.

Two exact checks identify why this step is not automatic. First, the frozen full-Clifford contact energy is $r^2/2+hY_T+V_0$. Its energy-coordinate unitary mixes the dark incoming coefficient with $Y_T$ by an order-$\sqrt h$ term on the original shell. The [energy-envelope calculation](energy-envelope-contact-cancellation.md) records how its bright contact contribution can cancel the leading derivative for a changed source pure in those total-energy coordinates. It does not cancel the radiation of the unchanged original packet by merely rewriting that packet.

Second, if $u_E$ is an exact local stationary Poisson field and $\chi u_E$ has compact support, then

$$
(\mathbb H_h-E)(\chi u_E)=[\mathbb H_h,\chi]u_E.
\tag{18}
$$

Every actual on-shell radiation row annihilates this complete range source. The two endcap commutators, and any lateral terms, cancel after applying the on-shell map. A one-ended outgoing cutoff has a different radiation identity and requires its actual outgoing continuation. The [full flux-source derivation](stationary-contact-flux-source.md) makes this distinction with the actual Poisson and exterior radiation operators, not a finite-ray inverse.

For a candidate global eigenfunction, radiation-free matching coordinates must also satisfy both conormal rows. Neither (8) nor (12) places those coordinates in the source space $\operatorname{Ran}S_h$, identifies their sharp-energy transverse coefficient, or excludes its cancelling complement. The unresolved input is the actual stationary Poisson pullback on a specified transverse class, together with its restriction by both conormal matching equations. The positive point-spectrum question therefore remains open.
