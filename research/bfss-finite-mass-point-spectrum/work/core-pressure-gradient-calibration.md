# Scalar-pressure gradient and actual force moments

## Result and scope

The gradient of the scalar thermal pressure supplies a spatial kinetic calibration for an arbitrary actual full-Fock source. Centering the constant force operators in the actual conditional density separates the scalar Fisher energy from the conditional density energy. The resulting inequality pays only the actual force mean mismatch and the actual summed force variance. It requires neither trace-distance closeness to a thermal state nor an identification of spatial derivatives with force-orbit tangents.

The pressure Laplacian has two explicit rank-uniform native lower bounds. One is useful at small thermal time; the other has no exponential deterioration at large time. Their combination, with the available universal force-variance upper bound, still cannot close the scalar-reference well: even with exact force-mean matching, the best coefficient certified by these bounds remains negative there. The actual moment denominator and pressure Laplacian remain available for sharper estimates.

These are batch-85 derivations, pending independent review. They preserve the original spatial law, conditional covariance, both fermion parities and arbitrary auxiliary columns. No source capture, physical heat lower bound or finite-mass exclusion is asserted.

## Actual density and constant force

Use the native physical form and complete quadratic-Majorana convention

$$
\begin{gathered}
d=N^2-1,\qquad h=d^{-1},\qquad \beta=td,\qquad
L=-h^2\Delta+2\Phi+2U,\\
\Phi(y)=\mathcal Q(J_y),\qquad
J_y=\delta\sum_i\gamma_i\otimes\operatorname{ad}_{y_i},
\qquad \delta=(Nd)^{-1/2},\\
\mathcal Q(A)=\frac14\sum_{a,b}c_aA_{ab}c_b,\qquad
\mathcal J_\mu=\partial_\mu(2\Phi)=2\delta\mathcal Q(B_\mu),
\qquad B_{ia}=\gamma_i\otimes\operatorname{ad}_{t_a}.
\end{gathered}
\tag{1}
$$

The force operators $\mathcal J_\mu$ are constant in $y$. Let $\Psi$ be a normalized finite or Hilbert–Schmidt column of actual $H^1_0(D)$ sections, with the original bounded domain or a compact native buffer. Define

$$
\begin{gathered}
p=\operatorname{Tr}\Psi\Psi^*,\qquad
\rho=p^{-1}\Psi\Psi^*,\qquad
\mu_\rho(y)=\operatorname{Tr}\rho_y\Phi(y),\\
v_\mu(y)=\operatorname{Tr}\rho_y\mathcal J_\mu,\qquad
\mathcal V_\rho(y)=\sum_\mu\operatorname{Var}_{\rho_y}\mathcal J_\mu,
\qquad
I_p=\int_D|\nabla\sqrt p|^2.
\end{gathered}
\tag{2}
$$

Values on $p=0$ are immaterial. The same definitions apply after tracing any unchanged environment. The [actual density kinetic bound](core-thermal-bures-calibration.md#actual-matrix-density-and-kinetic-energy) gives

$$
h^2\int_D\|\nabla\Psi\|_{\rm HS}^2
\ge h^2 I_p+h^2\int_Dp\sum_\mu
\mathfrak g_{\rho_y}(\partial_\mu\rho_y),
\qquad
\mathfrak g_\rho(X)=\frac12
\sum_{a,b}\frac{|X_{ab}|^2}{p_a+p_b}.
\tag{3}
$$

The supported limiting convention applies to zero eigenvalues of $\rho$. This inequality does not require each auxiliary column separately to be a gauge singlet. Applications of physical charge identities require their own physical-input premise; no such identity is used below.

## Exact scalar pressure derivative

Freeze the thermal parameter $\beta>0$ and set

$$
\begin{gathered}
F_\beta(y)=\log\operatorname{Tr}_{\mathcal F}e^{-2\beta\Phi(y)},
\qquad
g_\beta=F_\beta/\beta,\qquad
\sigma_\beta=\frac{e^{-2\beta\Phi}}{\operatorname{Tr}e^{-2\beta\Phi}},\\
K_\beta=\tanh(\beta J_y),\qquad
\nu_\beta=\frac{\operatorname{Tr}K_\beta^2}{16d}.
\end{gathered}
\tag{4}
$$

The complete Fock character gives $F_\beta=\frac12\operatorname{Tr}\log(2\cosh(\beta J_y))$. Hence the actual thermal force mean is

$$
v_\mu^{\rm th}
=\operatorname{Tr}\sigma_\beta\mathcal J_\mu
=-\partial_\mu g_\beta,
\qquad
\partial_\mu g_\beta
=\frac12\operatorname{Tr}(K_\beta\,\partial_\mu J_y).
\tag{5}
$$

In an eigenbasis of $J_y$, with eigenvalues $j_a$ and $k_a=\tanh(\beta j_a)$, the pressure Laplacian is exactly

$$
\boxed{
\Delta g_\beta
=\frac12\sum_{\mu,a,b}
\frac{k_a-k_b}{j_a-j_b}
|(\partial_\mu J_y)_{ab}|^2.
}
\tag{6}
$$

At repeated eigenvalues the quotient is $\beta\operatorname{sech}^2(\beta j_a)$. Thus (6) includes diagonal variations and all zero frequencies, without a gap assumption.

On the aggregate native cap $\sum_i y_i^2\le M_0^2I_N/N$, one has $r^2=|y|^2\le M_0^2$ and $\|J_y\|_{\rm op}\le6hM_0$. Also $\sum_\mu\operatorname{Tr}(\partial_\mu J_y)^2=288$. The smallest derivative of $\tanh(\beta x)$ on this interval and (6) therefore give

$$
\boxed{
h\Delta g_\beta
\ge144t\,\operatorname{sech}^2(6tM_0).
}
\tag{7}
$$

A different estimate avoids exponential deterioration. The [sharp force Casimir](core-sharp-force-casimir.md) implies

$$
\sum_\mu\|[K_\beta,\partial_\mu J_y]\|_{\rm HS}^2
\ge\frac{16}{d}\operatorname{Tr}K_\beta^2.
\tag{8}
$$

For every summand, monotonicity and $|k_a-k_b|\le2$ give $(k_a-k_b)^2\le4\|J_y\|_{\rm op}(k_a-k_b)/(j_a-j_b)$. Comparing (8) with (6), and then using the actual second moment $\operatorname{Tr}J_y^2=32hr^2$, proves

$$
\boxed{
h\Delta g_\beta
\ge\frac{32\nu_\beta}{d\|J_y\|_{\rm op}}
\ge\frac{16\nu_\beta}{3M_0}
\ge\frac{8r^2}{27M_0^3}\tanh^2(6tM_0).
}
\tag{9}
$$

The first fraction is used only for $J_y\ne0$; the final bound has its continuous zero value at the origin. The last step uses $\nu_\beta\ge r^2\tanh^2(6tM_0)/(18M_0^2)$, which follows by applying the decreasing ratio $\tanh x/x$ to every one-particle eigenvalue. These bounds concern the actual pressure function; they do not presume that the source density equals $\sigma_\beta$.

## Full operator moment

Set $W_\beta=2\Phi+g_\beta I$ and retain the complete positive operator sum

$$
\begin{aligned}
\mathcal R_\beta(y)
&=\sum_\mu(\partial_\mu W_\beta)^2\\
&=\sum_\mu\mathcal J_\mu^2
+2\sum_\mu(\partial_\mu g_\beta)\mathcal J_\mu
+|\nabla g_\beta|^2I.
\end{aligned}
\tag{10}
$$

Its terms have Clifford degrees zero, two and four. No Gaussian fourth-moment substitution is made. Its actual conditional expectation has the exact centered decomposition

$$
\boxed{
\operatorname{Tr}\rho_y\mathcal R_\beta(y)
=\mathcal V_\rho(y)+|\delta v(y)|^2,
\qquad
\delta v=v-v^{\rm th}=v+\nabla g_\beta.
}
\tag{11}
$$

For comparison, the accepted full-force row bound is $\sum_\mu\mathcal J_\mu^2\le960I$. The one-particle force matrices are orthogonal with $\operatorname{Tr}(B_\mu B_\lambda)=32N\delta_{\mu\lambda}$. Equation (5) and orthogonal projection onto their span give

$$
|\nabla g_\beta|^2\le128\nu_\beta,
\qquad
\mathcal R_\beta
\le(\sqrt{960}+\sqrt{128\nu_\beta})^2I,
\qquad
0\le\mathcal V_\rho\le960.
\tag{12}
$$

The actual moment in (11) can be substantially smaller than the operator cap in (12). Conversely, the [nonthermal force Fisher bound](core-nonthermal-force-fisher.md#native-cap-and-force-variance) supplies an actual lower bound for its variance part whenever the Yukawa mean is nonzero. Neither fact controls the mean mismatch by itself.

For a constant $a\ge0$ and $0<\theta\le1$, an ordinary square completion on the fraction $\theta$ of the full kinetic energy already yields the operator-form comparison

$$
\boxed{
\begin{aligned}
q_L[\Psi]\ge{}&(1-\theta)h^2I_p\\
&+\int_Dp\left[
2\mu_\rho+2U+a h\Delta g_\beta
-\frac{a^2}{\theta}
\operatorname{Tr}\rho\mathcal R_\beta
\right].
\end{aligned}
}
\tag{13}
$$

Indeed complete the square in $\sqrt\theta\,h\partial_\mu\Psi+ (a/\sqrt\theta)(\partial_\mu W_\beta)\Psi$, and integrate its cross term by parts. Since $\Phi$ is linear, $\Delta W_\beta=(\Delta g_\beta)I$. The Dirichlet trace or compact buffer removes the boundary term. The unused fraction of kinetic energy supplies the displayed scalar Fisher term; it is not counted twice.

## Centered actual-density improvement

The exact Bures dual is $\mathfrak g_\rho(X)=\sup_{A=A^*} [\operatorname{Tr}AX-\operatorname{Tr}\rho A^2]$. Use the actual centered observable $A_\mu=-(a/h)(\mathcal J_\mu-v_\mu I)$. The trace of a density tangent vanishes, and the force is constant, so

$$
h^2\sum_\mu\mathfrak g_\rho(\partial_\mu\rho)
\ge-a h\,\operatorname{div}v-a^2\mathcal V_\rho.
\tag{14}
$$

This argument differentiates the actual force mean only in weak form. It does not differentiate the source-dependent choice of $A_\mu$ in the Bures dual. Integrating (14) against the actual density and using $v=\delta v-\nabla g_\beta$ gives the stronger exact comparison

$$
\boxed{
\begin{aligned}
q_L[\Psi]\ge{}&
h^2I_p+
\int_Dp\left[
2\mu_\rho+2U+a h\Delta g_\beta-a^2\mathcal V_\rho
\right]\\
&+a h\int_D\nabla p\cdot\delta v.
\end{aligned}
}
\tag{15}
$$

For ordinary Sobolev columns this follows first where $p>0$, then by a positive density regularization and finite-column approximation. Alternatively, the last pairing is written directly in terms of $\Psi$ and the bounded constant forces. Cauchy gives $|\int\nabla p\cdot\delta v| \le2\sqrt{I_p}\,(\int p|\delta v|^2)^{1/2}$, so it is finite under the stated form assumptions. Smooth finite-rank approximation proves (15) without an independent conditional-density regularity premise.

Young's inequality now pays only the mismatch:

$$
\boxed{
\begin{aligned}
q_L[\Psi]\ge{}&(1-\theta)h^2I_p\\
&+\int_Dp\left[
2\mu_\rho+2U+a h\Delta g_\beta
-a^2\mathcal V_\rho-\frac{a^2}{\theta}|\delta v|^2
\right],
\qquad 0<\theta\le1.
\end{aligned}
}
\tag{16}
$$

The variance coefficient in (16) is $a^2$, not $a^2/\theta$. If $\delta v=0$ almost everywhere, (15) retains the full scalar Fisher term with no loss. More generally the signed score pairing in (15) can be kept if the actual source supplies information about it.

This is the spatial bridge provided here. Its right side involves actual second and fourth force moments, together with a specified scalar pressure. It does not replace $\partial_\mu\rho$ by $-i[\mathcal J_\mu,\rho]$. Nor does agreement of one scalar Yukawa mean imply the vector condition $\delta v=0$.

## Size of the currently certified gain

The available uniform pressure coefficient is

$$
b_t(r,M_0)=\max\left\{
144t\,\operatorname{sech}^2(6tM_0),
\frac{8r^2}{27M_0^3}\tanh^2(6tM_0)
\right\}.
\tag{17}
$$

Since $x\operatorname{sech}^2x\le1/2$ for $x\ge0$ and $r\le M_0$, it obeys $b_t\le12/M_0$. The scalar inequality follows from $\cosh^2x\ge1+x^2\ge2x$. Even granting exact force-mean matching and retaining all scalar Fisher energy, the coefficient certified by replacing $h\Delta g_\beta$ with (17) and $\mathcal V_\rho$ with its universal upper bound is at best

$$
\sup_{a\ge0}\bigl(a\,b_t-960a^2\bigr)
=\frac{b_t^2}{3840}
\le\frac{3}{80M_0^2}.
\tag{18}
$$

In the shrinking well $r^2\to3$, $U\to4$, with actual local balance mean-square $O(h)$, one has $\int p\mu_\rho\to-8$. The usual scalar radial estimate supplies $h^2I_p\ge27/4+o(1)$ there. For example this follows directly by expanding the square with radial vector field $(n-2)y/(2r^2)$, $n=9d$, giving $h^2I_p\ge(9-2h)^2\int p/r^2\,/4$. The resulting scalar coefficient is $27/4-8=-5/4$.

Because $M_0^2\ge3+o(1)$, the most favorable gain allowed by (18) is at most $1/80+o(1)$. Thus this particular uniform certificate, even in the exact mean-matching case, has optimized coefficient no larger than

$$
-\frac54+\frac1{80}+o(1)
=-\frac{99}{80}+o(1).
\tag{19}
$$

This is a limitation of the displayed sufficient bounds. It does not upper-bound the exact pressure Laplacian or the improvement obtainable from the actual moment in (15), and it does not exhibit a negative-energy physical state. A smaller actual variance, a sharper pressure estimate or control of the signed mismatch score could improve the comparison.

## Provenance

The own-unit entry was reread in full. The native density metric, complete Fock character, sharp force Casimir, full force-row upper bound and nonthermal force variance theorem are accepted own-unit inputs at their stated scope. The pressure Laplacian estimate, full operator calibration, actual-centered improvement and explicit coefficient comparison are derived above. No external theorem, numerical truncation, other research unit, forum, AGENTS2.md, old-proof change, shared metadata edit or commit was used. The original increasing-rank finite-mass existence question remains unresolved.
