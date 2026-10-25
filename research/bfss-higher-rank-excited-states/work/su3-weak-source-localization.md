# SU(3) weak source localization

Date: 2026-10-25. Batch: 106. The actual weak-Gram source retains quantitative local energy localization and a small conormal source, despite its noncommuting projection. Its local energy residual is bounded by \(10w_M/\sqrt s\), and an explicit farther-energy tail has norm at most \(2^{-23628}p^{-4}\). Its complete conormal reinjection is also small at the unchanged height. These are estimates on the original source column after the weak projection, with the full band multiplicity and exact central levels retained. They do not bound the remaining central response.

The research [entry](../ENTRY.md) was read fully, together with the latest first next step in [status](../STATUS.md). The band, filter and physical operators are accepted from [transmission spectral window](su3-transmission-spectral-window.md); the weak projection and its conditioned complementary image are those of [narrow-band offset response](su3-narrow-band-offset-response.md). The actual collar-to-conormal estimate and global trace norm are accepted from [window conormal source](su3-window-conormal-source.md). The new calculation controls the projection's effect on the source energy tail and on its conormal. No new Gaussian filter, independent exterior inverse or ordinary-sector cutoff is introduced. These deductions await independent review.

## Actual weak column

Keep all the existing parameters and maps:

\[
\begin{gathered}
p=1+M,\quad M\ge1,\quad E\in[M/2,M],\qquad
z=E+i\zeta,\quad \zeta=2^{-19500}\sqrt M\,p^{-5},\\
L=2^{4835}p,\quad S=2L,\quad \Omega=B_S,
\quad s=2^{40}+8\log(2p),\quad t=L^2/(2s),\\
\kappa_*=2^{-14672}p^{-4},\qquad
w_M=4s\sqrt M/L,\qquad
\Pi_E=\mathbf1_{[(\sqrt E-\omega)^2,(\sqrt E+\omega)^2]}(H_\Omega^D),
\quad \omega=\sqrt2s/L.
\end{gathered}
\tag{1}
\]

On the complete physical band \(\mathcal E_E=\operatorname{Ran}\Pi_E\), use

\[
\begin{gathered}
\Lambda=H_\Omega^D|_{\mathcal E_E},\quad
J=e_\Omega|_{\mathcal E_E},\quad
F=f_{E,t}(\Lambda),\quad K=(\Lambda-E)/w_M,\quad
\mathcal R=\Pi_Er_\Omega A,\\
\mathcal C=JF\mathcal R,\quad
\mathcal D=JKF\mathcal R,\quad
G_A=\mathcal R\mathcal R^*,\quad W=KFG_AFK,\\
d_s=(16\sqrt s)^{-1},\qquad
\pi_{\rm vis}=\mathbf1_{[d_s^2,\infty)}(W),\quad
\pi_{\rm weak}=1-\pi_{\rm vis},\quad
P_{\rm vis}=J\pi_{\rm vis}J^*,\\
c_{\rm weak}=\pi_{\rm weak}F\mathcal R,\qquad
\mathcal C_{\rm weak}=Jc_{\rm weak}=(1-P_{\rm vis})\mathcal C.
\end{gathered}
\tag{2}
\]

The physical observation \(A\) is unchanged. In particular \(\|\mathcal R\|\le1\), \(\|F\|\le9/8\), and \(\|\mathcal C_{\rm weak}\|\le9/8\). The accepted source-image factorization is

\[
P_{\rm vis}=\mathcal D Z_s,\qquad
\|Z_s\|\le16\sqrt s,
\qquad
c_{\rm weak}=F\mathcal R-KF\mathcal R Z_s\mathcal C.
\tag{3}
\]

Equation (3) is used in its actual order. Neither \(G_A\) nor either projection is commuted through \(K\) or \(F\). It is the existing conditioned complementary image, not an assumption of compatibility with the local energy operator.

## Energy envelope after the noncommuting projection

For a band eigenvalue \(\lambda\), write \(k=(\lambda-E)/w_M\). The already fixed geometry of the window gives \(|k|<3/4\). Also \(\sqrt\lambda+\sqrt E\le(9/4)\sqrt M\), so

\[
t(\sqrt\lambda-\sqrt E)^2
\ge\frac{128}{81}s k^2\ge\frac32s k^2.
\]

The reflected Gaussian obeys the same upper envelope because \(tE\ge s\) and \((3/2)k^2<1\). Thus the literal fixed filter satisfies

\[
\boxed{
0\le f_{E,t}(\lambda)\le2e^{-3sk^2/2},\qquad
\|KF\|\le s^{-1/2},\qquad
\|K^2F\|\le(2s)^{-1}.
}
\tag{4}
\]

The last constants follow by maximizing \(2|k|e^{-3sk^2/2}\) and \(2k^2e^{-3sk^2/2}\). They concern the complete band functional calculus, without a count of its levels.

Applying \(K\) to (3) now controls the actual projected source:

\[
\boxed{
\|Kc_{\rm weak}\|
\le\|KF\|+
\|K^2F\|\,\|Z_s\|\,\|\mathcal C\|
\le\frac{10}{\sqrt s},
\qquad
\|(H_\Omega^D-E)c_{\rm weak}\|
\le\frac{10w_M}{\sqrt s}.
}
\tag{5}
\]

This proves that the noncommuting weak projection does not turn the actual filtered source into a vector with order-one normalized local energy spread. A bound on all unit vectors in \(\pi_{\rm weak}\mathcal E_E\) is not asserted.

The column-specific scope matters. In a finite algebra example take \(K=\operatorname{diag}(1,2,3)/4\), an admitted column \(v=(1,1,1)/\sqrt3\), and \(h=(3,-3,1)/\sqrt{19}\). Then \(\langle h,Kv\rangle=\langle h,K^2v\rangle=0\), while \(\langle h,v\rangle=1/\sqrt{57}\), with no zero energy offset. Thus even two weak moment constraints can retain a nonzero source far from the central offset. This is an algebraic limitation, not a claimed physical BFSS band. The actual estimate (5) uses the Gaussian envelope and the admitted source-image factorization in addition to the weak Gram.

There is also an exponentially decreasing source-tail estimate. Let
\(Q_\delta=\mathbf1_{\{|K|>\delta\}}\), with
\(r=(3/2)s\delta^2\ge1/2\). Since \(x e^{-3sx^2/2}\) decreases for \(x\ge\delta\), (3)--(4) give

\[
\boxed{
\begin{aligned}
\|Q_\delta c_{\rm weak}\|
&\le\|Q_\delta F\|
+\|Q_\delta KF\|\,\|Z_s\|\,\|\mathcal C\|\\
&\le\left(2+36\sqrt{2r/3}\right)e^{-r}
\le(2+36\sqrt r)e^{-r}.
\end{aligned}
}
\tag{6}
\]

The output projector \(Q_\delta\) has not been commuted through \(\pi_{\rm weak}\). Its action is bounded through the actual source-image formula (3), which is the point missing from a moment-only interpretation of the weak Gram.

For a concrete physical relation choose

\[
r_M=2^{14}+5\log(2p),\qquad
\delta_M=\sqrt{\frac{2r_M}{3s}},\qquad
\Delta_M=\delta_Mw_M
=4\sqrt{\frac{2sr_M}{3}}\,\frac{\sqrt M}{L}.
\tag{7}
\]

Here \(\delta_M^2<5/12\), so this is a strictly smaller central interval than the preceding halfwidth \(w_M\), uniformly in \(M\). At the constant-dominated scale its halfwidth is smaller by approximately \(2^{-13}\). The elementary inequalities \(r_M\le2^{14}p\) and \(e^{-2^{14}}<2^{-23637}\) turn (6) into

\[
\boxed{
\left\|\mathbf1_{\{|H_\Omega^D-E|>\Delta_M\}}c_{\rm weak}\right\|
\le\epsilon_{\rm en},\qquad
\epsilon_{\rm en}=2^{-23628}p^{-4}.
}
\tag{8}
\]

All exact central levels are retained. This is a norm bound on the literal source column, not a claim about absence of local levels outside this interval.

## New boundary estimate for the offset source

To control the conormal after the projection, one more actual source estimate is needed: the conormal of \(KF\mathcal R\). The old conormal bound for \(F\mathcal R\) cannot simply be commuted through \(\pi_{\rm weak}\).

Write \(D=H_\Omega^D\), \(a_E=\sqrt E\), and let the accepted filter kernel be

\[
k_t(\tau)=\frac{2}{1+e^{-4tE}}g_t(\tau)\cos(a_E\tau),
\qquad
g_t(\tau)=(4\pi t)^{-1/2}e^{-\tau^2/(4t)}.
\]

The full-space function \(h_{E,t}(\lambda)=(\lambda-E)f_{E,t}(\lambda)/w_M\) agrees with \(KF\) on the band. Its cosine kernel is

\[
\boxed{
\ell_t(\tau)
=-\frac{k_t''(\tau)+E k_t(\tau)}{w_M}
=\frac{2}{(1+e^{-4tE})w_M}
\left[-g_t''\cos(a_E\tau)+2a_Eg_t'\sin(a_E\tau)\right].
}
\tag{9}
\]

The leading \(E g_t\) term cancels exactly. This is the new cancellation that prevents an unnecessary factor \(p/w_M\) in the boundary estimate. Both \(\ell_t\) and \(\ell_t''\) are integrable, so the corresponding formulas for \(h_{E,t}(D)\) and \(Dh_{E,t}(D)\) require no derivative of the original input.

Use the same physical outer collar \(\mathcal O=\{\rho>15L/8\}\cap\Omega\), wave time \(T=7\sqrt2L/8\), and \(\epsilon_{\rm loc}=e^{-49s/64}\). Put \(x=T/\sqrt t<2\sqrt s\). Direct Gaussian moments give

\[
\begin{aligned}
\int_{|\tau|\ge T}|g_t'|&\le t^{-1/2}\epsilon_{\rm loc},\\
\int_{|\tau|\ge T}|g_t''|&\le(\tfrac12x+2)t^{-1}\epsilon_{\rm loc},\\
\int_{|\tau|\ge T}|g_t'''|&\le(\tfrac14x^2+\tfrac52)t^{-3/2}\epsilon_{\rm loc},\\
\int_{|\tau|\ge T}|g_t''''|&\le(\tfrac18x^3+\tfrac94x+6)t^{-2}\epsilon_{\rm loc}.
\end{aligned}
\tag{10}
\]

These follow from the Gaussian derivative polynomials and the tail recurrence
\(I_j\le2\sqrt t\,T^{j-1}\epsilon_{\rm loc}+2t(j-1)I_{j-2}\), with \(I_0\le2\epsilon_{\rm loc}\). For the differentiated source kernel,

\[
-\ell_t''=\frac{2}{(1+e^{-4tE})w_M}
\left[g_t''''\cos(a_E\tau)-4a_Eg_t'''\sin(a_E\tau)
-5Eg_t''\cos(a_E\tau)+2Ea_Eg_t'\sin(a_E\tau)\right].
\tag{11}
\]

The exact relations \(w_Mt=2L\sqrt M\), \(a_E\le\sqrt M\), and \(s\le2^{40}p\), together with the original value of \(L\), show from (9)--(11) that

\[
\int_{|\tau|\ge T}|\ell_t(\tau)|\,d\tau
\le\frac8{\sqrt s}\epsilon_{\rm loc},
\qquad
\int_{|\tau|\ge T}|\ell_t''(\tau)|\,d\tau
\le\frac{32p}{\sqrt s}\epsilon_{\rm loc}.
\tag{12}
\]

For example, the leading term in the second integral is at most
\(4Ea_E/(w_M\sqrt t)\le\sqrt2p/\sqrt s\). The other terms are bounded by
\(24s^{3/2}/(w_Mt^2)+32a_Es/(w_Mt^{3/2})+30E\sqrt s/(w_Mt)\), whose sum is less than \(3p/\sqrt s\) at (1). Thus (12) has ample numerical margin.

Physical wave locality makes the same bounds valid for the mass and \(D\)-graph of \(h_{E,t}(D)r_\Omega A\) on \(\mathcal O\). The accepted collar-to-conormal estimate therefore applies with its error parameter multiplied by \(2/\sqrt s\).

The off-window contribution is also retained. Direct monotonicity of a Gaussian times its polynomial prefactor gives

\[
\|(1-\Pi_E)h_{E,t}(D)\|\le4e^{-s},\qquad
\|D(1-\Pi_E)h_{E,t}(D)\|\le8p e^{-s}.
\tag{13}
\]

For the first Gaussian, use \(|\sqrt\lambda-\sqrt E|\ge\omega\), where its polynomial of degree at most four decreases after the endpoint because \(t\omega^2=s\). At that endpoint \(|\lambda-E|/w_M<3/4\) and \(\lambda<3E\). For the reflected Gaussian, \(E/w_M\le tE\) and \(tE\ge2s\) absorb the polynomial into its exponential. The actual full-ball upper Rellich estimate then pays this off-window conormal in both mass and graph norms. Since \(e^{-s}\le s^{-1/2}\epsilon_{\rm loc}\), the resulting new bound is

\[
\boxed{
\|B_\Omega KF\mathcal R\|
\le\frac{2^{10}}{\sqrt s}
\sqrt p\,S^{1/4}e^{-49s/64}.
}
\tag{14}
\]

No conormal bound on arbitrary vectors in \(\Pi_E\) is used in this deduction.

## Conormal and physical residual of the weak source

Apply the conormal to the source identity (3), retaining the original order. The accepted estimate for \(F\mathcal R\), the new (14), and \(\|Z_s\|\le16\sqrt s\) give

\[
\boxed{
\begin{aligned}
\|B_\Omega c_{\rm weak}\|
&\le2^{16}\sqrt p\,S^{1/4}e^{-49s/64}
\le2^{-29900}p^{-43/8},\\
\|\tau_\Sigma^*B_\Omega c_{\rm weak}\|_{\mathcal H\to\mathcal V_{H,p}^*}
&\le2^{-26900}p^{-43/8},\\
\|\zeta(H-z)^{-1}\tau_\Sigma^*B_\Omega c_{\rm weak}\|
&\le2^{-26899}p^{-39/8}\le2^{-7398}\zeta.
\end{aligned}
}
\tag{15}
\]

The trace norm \(\|\tau_\Sigma\|_{\mathcal V_{H,p}\to L^2(\Sigma)}\le2^{2423}\) and the complete spectral bound \(\|\zeta(H-z)^{-1}\|_{\mathcal V_{H,p}^*\to\mathcal H}\le\sqrt{2p}\) are the accepted physical estimates. They retain every point and continuous branch. The numerical constants in (15) are weakened from the explicit exponential envelope.

Thus the actual weak source, including the effects of its noncommuting projection, has the global form-dual identity

\[
\boxed{
(H-E)\mathcal C_{\rm weak}
=J(\Lambda-E)c_{\rm weak}
+\tau_\Sigma^*B_\Omega c_{\rm weak},
\qquad
\|J(\Lambda-E)c_{\rm weak}\|\le10w_M/\sqrt s.
}
\tag{16}
\]

The volume residual and the boundary residual are distinct and both retained. Equation (16) is an operator estimate on the original source inputs; it is not a relative residual assertion for every normalized vector in the range, whose source admission may be arbitrarily small.

## Observation consequence and remaining central part

The farther-energy portion of the same weak source is
\(\mathcal C_{\rm tail}=J\mathbf1_{\{|\Lambda-E|>\Delta_M\}}c_{\rm weak}\). Equation (8), followed only by the complete contraction \(\|\zeta(H-z)^{-1}\|\le1\), gives

\[
\|\zeta(H-z)^{-1}\mathcal C_{\rm tail}\|
\le\epsilon_{\rm en},\qquad
\|\mathcal C_{\rm weak}^*B_\zeta\mathcal C_{\rm weak}
-(\mathcal C_{\rm weak}-\mathcal C_{\rm tail})^*
B_\zeta(\mathcal C_{\rm weak}-\mathcal C_{\rm tail})\|
\le\tfrac94\epsilon_{\rm en}<\kappa_*/4096.
\tag{17}
\]

The central source in this decomposition is obtained by applying the local energy projector after the weak projection; those two projectors are not identified or commuted. Equation (15) is asserted for the whole original weak source, not separately for its sharply split central and tail pieces.

The original coherent valley source remains
\(r_{\rm v}(b\mathcal C_{\rm weak}+N(z)\mathcal C_{\rm weak})\), with its complete transmission response. For the tail in (17), the same literal source placement retains \(b\mathcal C_{\rm tail}+N(z)\mathcal C_{\rm tail}\). The full response bound transfers through the bounded output multiplier \(b\), preserving the cancellation between the temporary-wall and boundary terms. Neither is estimated independently.

The actual weak source is therefore localized in energy at the operator-column level, has the volume residual (5), and retains a paid conormal response after projection. Its remaining central physical observation is still uncontrolled. In particular, exact local levels at \(E\) are retained, and a weak source Gram is not converted into a lower admission bound. The positive-point-spectrum problem remains open.
