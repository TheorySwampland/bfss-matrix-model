# Quantized nearest-source current

The quantized Moreau source can be replaced by the sharp nearest-lattice source in the complete actual Ward current, with an error independent of the Moreau parameter. This statement needs only the existing normalized Hilbert–Schmidt approximation and permits operator-norm outliers. The sharp source retains its decision-surface current; it is not the current obtained by differentiating only its smooth orbit pieces.

The [entry](../ENTRY.md) was reread in full. This note uses the closed-set inequality in [quantized commuting probe](quantized-commuting-probe.md), the complete weak functional in [commuting probe reduction](commuting-probe-reduction.md), and the [equivariant Majorana estimate](equivariant-majorana-current.md). It does not replace the actual Gibbs state.

## Sharp source

Let \(\Lambda_L\) be the centered commuting lattice and put

\[
\Phi_L(X)=\sup_{D\in\Lambda_L}
\left\{X\cdot D-\frac12|D|^2\right\}
=\frac12\bigl(|X|^2-d_{\Lambda_L}(X)^2\bigr).
\tag{1}
\]

The finite convex function \(\Phi_L\) is differentiable Lebesgue-almost everywhere. At a differentiability point, its maximizing point is unique, and

\[
D_L(X)=\nabla\Phi_L(X)
\tag{2}
\]

is the nearest point of \(\Lambda_L\). On the null set where the derivative does not exist, define \(D_L\) to be the minimum-norm element of \(\partial\Phi_L\). This is a canonical Borel, gauge-equivariant completion. Its exceptional values need not belong to \(\Lambda_L\), but lie in the convex hull of nearest points. The actual positive-mass position marginal is absolutely continuous, so this completion does not change any source expectation.

Because \(0\in\Lambda_L\), every nearest point satisfies \(|X-D|\le|X|\). Consequently

\[
|D_L(X)|\le2|X|,\qquad
|X-D_L(X)|\le d_{\Lambda_L}(X).
\tag{3}
\]

The last inequality also holds at the exceptional points by convexity of the norm.

Let \(B_{\lambda,L}\) be the scaled Moreau field built from \(\Lambda_L/(1+\lambda)\). The closed-set inequality gives, for every nearest \(D\in\Lambda_L\),

\[
\boxed{
|B_{\lambda,L}(X)-D|^2
+|X-B_{\lambda,L}(X)|^2
\le d_{\Lambda_L}(X)^2.
}
\tag{4}
\]

The same inequality holds with the exceptional completion in (2), by taking convex combinations and using convexity of squared norm. In particular, the constant in

\[
|B_{\lambda,L}-D_L|\le d_{\Lambda_L}
\tag{5}
\]

is one and does not grow as \(\lambda\downarrow0\).

For completeness, \(B_{\lambda,L}(X)\to D_L(X)\) at every differentiability point of \(\Phi_L\). Writing the proximal equation in terms of (1) gives

\[
B_{\lambda,L}\in\partial\Phi_L(Z_\lambda),
\qquad Z_\lambda=(1+\lambda)X-\lambda B_{\lambda,L}.
\tag{6}
\]

The source bound implies \(|B_{\lambda,L}|\le2|X|\), hence \(Z_\lambda\to X\). Closedness of the subgradient graph and uniqueness at a differentiability point prove the convergence. Dominated convergence gives convergence in the actual source norm at each fixed rank and positive mass.

## Gaussian complete-current comparison

Use the same Gaussian smoothing for both fields:

\[
\overline B_{\lambda,L,\delta}(X)
=\mathbb E B_{\lambda,L}(X+\sigma_NG),\qquad
\overline D_{L,\delta}(X)
=\mathbb E D_L(X+\sigma_NG),
\qquad \sigma_N=\frac\delta{\sqrt N},
\tag{7}
\]

where \(G\) is standard Gaussian in dimension \(D=9(N^2-1)\). Both fields are smooth, equivariant, and of at most linear growth. Gaussian derivatives have fixed-rank polynomial growth. The established cutoff argument therefore places their complete currents in the positive-mass Ward domain; uniform derivative bounds for \(\overline D\) are unnecessary here.

Choose any nearest lattice point to the original \(X\). Jensen's inequality, (5), and comparison with that fixed point give

\[
\begin{aligned}
|\overline B_{\lambda,L,\delta}-\overline D_{L,\delta}|^2
&\le\mathbb E d_{\Lambda_L}(X+\sigma_NG)^2\\
&\le d_{\Lambda_L}(X)^2+D\sigma_N^2.
\end{aligned}
\tag{8}
\]

Let \(\|b\|_{\mathrm W}^2=\langle|b|^2/(2N)\rangle\), and let \(\mathcal K(b)\) be the complete weak Ward functional. Then

\[
\begin{aligned}
\|\overline B_{\lambda,L,\delta}-\overline D_{L,\delta}\|_{\mathrm W}
&\le
\left\langle\frac{d_{\mathcal M}(X)^2}{2N}\right\rangle^{1/2}
+\frac{3L}{2\sqrt2}+\frac{3\delta}{\sqrt2},\\
\frac{|\mathcal K(b)-\mathcal K(c)|}{s}
&\le\beta\sqrt{\langle w\rangle}\,\|b-c\|_{\mathrm W}.
\end{aligned}
\tag{9}
\]

With \(\ell(s)=\log(e/s)\) and \(\varepsilon=1/17496\), the existing actual moments yield

\[
\boxed{
\frac{|k_N(\overline B_{\lambda,L,\delta})
-k_N(\overline D_{L,\delta})|}{s}
\le C_I s^{-1+\varepsilon}\ell(s)^{1-\varepsilon}
+C_I(L+\delta)s^{-1/2}\ell(s)^{1/2}.
}
\tag{10}
\]

This is uniform in rank, in \(\lambda>0\), and on compact positive inverse-temperature intervals. The same bound compares either source to \(X\), and the unsmoothed weak current \(\mathcal K(D_L)\) satisfies the version with \(\delta=0\). In particular, \(L=s^{-\gamma}\), \(\gamma<1/2\), and fixed \(\delta\) give an integrable error. Applying (10) at both temperatures also preserves a signed-current comparison.

At fixed rank and positive mass,

\[
\lim_{\lambda\downarrow0}k_N(\overline B_{\lambda,L,\delta})
=k_N(\overline D_{L,\delta}),
\qquad
\lim_{\delta\downarrow0}k_N(\overline D_{L,\delta})
=\mathcal K(D_L).
\tag{11}
\]

These limits retain every contact, angular, and potential term through the complete Ward functional. The almost-everywhere smooth-orbit derivative of \(D_L\) alone does not define their right-hand side: jumps between selected lattice orbits contribute to its distributional derivative and to the smoothed current.

## Actual horizontal consequence

For a smooth field \(b\), use the exact full-inertia decomposition

\[
h_{N,R}(b)=k_N(b)-g_{N,R}(b),\qquad
g_{N,R}(b)=N^{-2}\langle\mathcal E_g(b)\rangle.
\tag{12}
\]

Thus \(h\) includes the complementary contact, complementary spin current, and the complete potential current. It is not the horizontal contact alone. The gauge estimate gives

\[
|g_{N,R}(\overline B_{\lambda,L,\delta})|
\le \frac{C_I(1+\lambda^{-1})}{R}
\bigl(1+\sqrt{t_N}+\sqrt{v_N}\bigr).
\tag{13}
\]

Choose, for example,

\[
\lambda(s)=s^\eta,\qquad R(s)=s^{-\alpha},\qquad
L(s)=s^{-\gamma},\qquad
0<\eta,\qquad \frac14+\eta<\alpha<\gamma<\frac12,
\tag{14}
\]

and fixed positive \(\delta\). Equations (10), (13), and the established energy moments imply

\[
k_N(\overline B_{\lambda,L,\delta})-j_N\longrightarrow0,
\qquad
g_{N,R}(\overline B_{\lambda,L,\delta})\longrightarrow0
\quad(s\downarrow0).
\tag{15}
\]

The carried-forward [actual rank-two infrared calculation](weak-commuting-infrared-current.md) gives \(j_2(\beta,s)\to9/8\). Therefore the complete horizontal remainder satisfies

\[
\boxed{
h_{2,R(s)}(\overline B_{\lambda(s),L(s),\delta})
\longrightarrow\frac98.
}
\tag{16}
\]

In this same choice the scalar Moreau transition fraction \(\lambda/(1+\lambda)\) tends to zero. Thus shrinking that geometric fraction, while preserving the source and controlling the gauge component, cannot justify an absolutely integrable bound on the full horizontal current. Equation (16) is a statement about the actual BFSS Gibbs trace, not an arbitrary-state or contact-only example. It does not assert the corresponding transition probability in the BFSS state.

The surviving fixed-rank coefficient is temperature independent. A rank-first estimate retaining an explicit rank-linear slow current, or a signed two-temperature estimate, remains compatible with (16). Equations (8)–(11) provide the source comparison in those formulations; they do not evaluate the sharp decision-surface current. A comparison of horizontal currents also needs the additional gauge-source term proved in [horizontal source comparison](horizontal-source-comparison.md).

## Active-face variance

There is an additional pointwise inequality for the Moreau transition, valid for every nonempty closed target set. Use the original source set \(S\), write \(c=1+\lambda\), and suppose

\[
q=\sum_i p_iD_i\in\partial\Phi_S(Z),\qquad
X=Z+\lambda q,\qquad B=cq,
\tag{17}
\]

where the \(D_i\) are nearest points of \(S\) to \(Z\), \(p_i\ge0\), and \(\sum_i p_i=1\). A finite representation exists by finite-dimensional convexity. Set

\[
r=Z-q=X-B,\qquad
V_{\mathrm{face}}=\sum_i p_i|D_i-q|^2.
\tag{18}
\]

Choose \(D_0\in S\) nearest to \(W=X/c\), and set \(u=q-D_0\) and \(d=d_{cS}(X)\). Comparing every active nearest point with \(D_0\) gives

\[
|r|^2+V_{\mathrm{face}}
=\sum_i p_i|Z-D_i|^2
\le|Z-D_0|^2=|r+u|^2.
\tag{19}
\]

Since \(d^2=|X-cD_0|^2=|r+cu|^2\), equation (19) proves

\[
\boxed{
|X-B|^2+(1+\lambda)V_{\mathrm{face}}
+\lambda(1+\lambda)|q-D_0|^2
\le d_{(1+\lambda)S}(X)^2.
}
\tag{20}
\]

No homogeneity or conic structure is used. For the quantized source \(S=\Lambda_L/(1+\lambda)\), in particular,

\[
\boxed{
V_{\mathrm{face}}\le\frac{d_{\Lambda_L}(X)^2}{1+\lambda}.
}
\tag{21}
\]

The \(D_i\) and \(q\) in this variance have the source-set scale \(L/(1+\lambda)\), not the scale of the output \(B\). Equation (21) controls the active mixture amplitude. It does not bound the number or dimension of active face directions, or the total distributional Hessian mass.

## Horizontal jump measure

At a regular interface \(\Sigma\) between two smooth maximizing branches of (1), write their gradients as \(D_+(X)\) and \(D_-(X)\), with nonzero jump \(\Delta D=D_+-D_-\). Gauge invariance, or direct stationarity of each maximizing orbit, gives

\[
A_X^*D_+=A_X^*D_-=0,
\qquad A_X^*\Delta D=0.
\tag{22}
\]

The unit normal from the minus branch to the plus branch is \(n=\Delta D/|\Delta D|\). The singular Hessian on this regular interface is consequently

\[
\boxed{
(D^2\Phi_L)_{\mathrm{jump}}
=|\Delta D|\,n\otimes n\,
\mathcal H^{D-1}\!\restriction\Sigma.
}
\tag{23}
\]

It is a positive measure. For every soft gauge scale \(R>0\), (22) implies \(P_{g,R}(X)n=0\), so

\[
\operatorname{Tr}\bigl[(I-P_{g,R})
(D^2\Phi_L)_{\mathrm{jump}}\bigr]
=|\Delta D|\,\mathcal H^{D-1}\!\restriction\Sigma.
\tag{24}
\]

Thus regular branch-jump measure is exactly horizontal and receives no gauge attenuation factor. This is a local interface identity, not a global bounded-variation decomposition or an estimate of the complete current. The \(9N\) lattice labels alone do not bound the total weighted interface measure: the maximizing orientations may also change. An \(O(N)\) coarea or entropy estimate for that measure remains unproved. The active-face variance in (20) is available for a different approach that retains the signed Moreau Hessian defect.
