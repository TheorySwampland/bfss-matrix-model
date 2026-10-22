# Spectator coisotropic leaf logarithm

Date: 2026-10-22. Batch: 077. Status: an explicit three-leaf uncertainty estimate and a bounded logarithmic current for the planar quadratic coisotropic normal form, with its complete auxiliary Hilbert space retained. The current has a positive inverse-logarithmic lower bound on a fixed spatial aperture with a padded momentum cutoff. The literal nonlinear conjugation and its side-current product rule remain separate inputs. The unit [entry](../ENTRY.md) was read in full. These deductions await independent review.

The actual [coisotropic escape geometry](spectator-planar-nonlinear-coisotropic.md) has three unstable normal directions. Their logarithmic-radius rates are \(2,1,1\), while the rescaled section symplectic form has degree three. The paired leaf contraction rates in a canonical coisotropic section chart are therefore \(5,4,4\) at the planar ray. This note proves the analytic estimate for that linear leaf generator. It does not replace the actual nonlinear operator by its quadratic part.

## Complete leaf space

Let

$$
\mathscr H=L^2(\mathbb R^3_x;\mathscr K),\qquad
D_x=-i\nabla_x,
\tag{1}
$$

where \(\mathscr K\) is any Hilbert space. It can retain every other transverse coordinate and the full Clifford fiber. No finite-rank cutoff in \(\mathscr K\) is used.

Write \(\tau=\log(T/t)\ge0\) for the logarithmic radial clock. Let

$$
\epsilon(\tau)=\epsilon_0e^{-3\tau}.
\tag{2}
$$

In a section with symplectic weight proportional to the third power of the radius, the leaf momentum is \(\xi=\epsilon D_x\). An aperture in \(\xi\) is consequently a growing frequency aperture in \(D_x\).

The self-adjoint linear leaf generator is

$$
\Lambda=-\frac12\sum_{j=1}^3\gamma_j
(x_jD_{x_j}+D_{x_j}x_j),
\qquad (\gamma_1,\gamma_2,\gamma_3)=(5,4,4).
\tag{3}
$$

With the evolution convention \(i\partial_\tau u=\Lambda u\), its position contracts and its frequency expands. The calculation below only uses \(\min_j\gamma_j\ge4\).

## Spatial uncertainty

For a fixed \(\delta>0\), put

$$
A_\delta=\delta^2(\delta^2+|D_x|^2)^{-1},
\qquad F_\delta=1-A_\delta.
\tag{4}
$$

The scalar convolution kernel of \(A_\delta\) in dimension three is

$$
K_\delta(x-y)=
\frac{\delta^2e^{-\delta|x-y|}}{4\pi|x-y|}.
\tag{5}
$$

For \(x\) and \(y\) in the ball \(B_b\), their distance is at most \(2b\). Integrating the positive kernel over that larger centered ball gives

$$
\sup_{x\in B_b}\int_{B_b}K_\delta(x-y)\,dy
\le\delta^2\int_0^{2b}r\,dr
=2\delta^2b^2.
\tag{6}
$$

The Schur bound and positivity therefore prove, for every \(f\in\mathscr H\) supported in \(B_b\),

$$
\boxed{
\langle f,F_\delta f\rangle
\ge(1-2\delta^2b^2)\|f\|^2.
}
\tag{7}
$$

The proof applies unchanged to the complete \(\mathscr K\)-valued field, by the scalar positive-kernel bound. In particular, \(\delta b\le1/4\) gives the lower bound \(7\|f\|^2/8\). The parameter \(\delta\) can be large and fixed: the leaf aperture is chosen small afterward.

## Bounded logarithm

Fix a momentum aperture \(p_0>0\), a padding factor \(M\ge16\), and define

$$
R(\tau)=\frac{Mp_0}{\epsilon(\tau)},
\qquad
L(\tau)=\log\frac{R(\tau)^2}{\delta^2}
=6\tau+L(0).
\tag{8}
$$

Choose the onset so that \(R(0)\ge e^{1/2}\delta\). Thus \(L\ge1\). The following real Fourier multiplier is bounded for every \(\tau\):

$$
\begin{aligned}
g_\tau(p)
&=\log\left(1+\frac{|p|^2}{\delta^2}\right)
-\log\left(1+\frac{|p|^2}{R(\tau)^2}\right),\\
G_\tau&=L(\tau)^{-1}g_\tau(D_x),
\qquad 0\le G_\tau\le1.
\end{aligned}
\tag{9}
$$

The subtraction in (9) caps the observable globally. No simultaneous exact compact position and Fourier support is assumed.

Write \(F_R(p)=|p|^2/(R^2+|p|^2)\). Direct differentiation gives

$$
\begin{aligned}
\partial_\tau g_\tau(p)&=6F_R(p),\\
i[\Lambda,g_\tau(D_x)]
&=2\sum_j\gamma_jD_{x_j}^2
\left((\delta^2+|D_x|^2)^{-1}
-(R^2+|D_x|^2)^{-1}\right).
\end{aligned}
\tag{10}
$$

Since the multiplier in parentheses is nonnegative, \(\gamma_j\ge4\) implies

$$
\partial_\tau g_\tau(D_x)+i[\Lambda,g_\tau(D_x)]
\ge8F_\delta(D_x)-2F_R(D_x).
\tag{11}
$$

Also \(\partial_\tau L=6\). Combining (9)–(11) proves the global bounded-operator inequality

$$
\boxed{
\partial_\tau G_\tau+i[\Lambda,G_\tau]
\ge\frac{8F_\delta-2F_R-6}{L(\tau)}.
}
\tag{12}
$$

On a spatially supported vector as in (7), this becomes

$$
\left\langle f,
(\partial_\tau G_\tau+i[\Lambda,G_\tau])f
\right\rangle
\ge\frac{\|f\|^2-2\|F_R^{1/2}f\|^2}{L(\tau)},
\qquad \delta b\le\frac14.
\tag{13}
$$

The margin in (13) comes from \(8\cdot(7/8)-6=1\). It uses both the leaf contraction and the exact cubic change of the effective parameter.

## Padded momentum placement

Here is a sufficient placement for the last term in (13). Suppose an actual operator family \(C_\epsilon\) has range supported in \(B_b\) and has a wider Fourier cutoff \(\vartheta_\epsilon\), equal to one on its momentum support and supported in \(|\epsilon p|\le2p_0\), such that

$$
\|(1-\vartheta_\epsilon(D_x))C_\epsilon\|
\le C_N\epsilon^N
\quad\text{for every fixed }N.
\tag{14}
$$

A properly supported smooth semiclassical cutoff with these separated compact momentum supports has (14), by integration by parts in its kernel. Equation (14) must still be checked for the original transformed cutoff when this lemma is applied to it.

For \(f=C_\epsilon u\), the supported multiplier in (14) obeys
\(\|F_R^{1/2}\vartheta_\epsilon\|\le2/M\).
Using the exact decomposition of \(f\) into its wider frequency cut and its complement gives

$$
\begin{aligned}
\|F_R^{1/2}f\|
&\le\frac2M\|f\|+C_N\epsilon^N\|u\|,\\
\|F_R^{1/2}f\|^2
&\le\frac8{M^2}\|f\|^2+C_N'\epsilon^{2N}\|u\|^2.
\end{aligned}
\tag{15}
$$

For \(M\ge16\), equations (13)–(15) therefore yield

$$
\boxed{
\left\langle f,
(\partial_\tau G_\tau+i[\Lambda,G_\tau])f
\right\rangle
\ge\frac{15}{16L(\tau)}\|f\|^2
-\frac{C_N\epsilon^{2N}}{L(\tau)}\|u\|^2.
}
\tag{16}
$$

The remainder is retained on the original input, rather than divided by a potentially small aperture norm.

## Matrix multiplication

Let \(B_\tau(x)\) be a bounded self-adjoint \(\mathcal B(\mathscr K)\)-valued multiplier. A leaf-independent part commutes with \(G_\tau\) and may be removed. For its remaining part use the unitary Fourier convention and assume the uniform finite constant

$$
K_1=(2\pi)^{-3/2}
\sup_\tau\int_{\mathbb R^3}|k|
\|\widehat B_\tau(k)\|_{\mathcal B(\mathscr K)}\,dk.
\tag{17}
$$

The gradient of \(g_\tau\) satisfies
\(\|\nabla g_\tau\|_\infty\le\delta^{-1}+R^{-1}\le2/\delta\).
Fourier translation, followed by the operator-valued triangle inequality, then gives

$$
\boxed{
\|[B_\tau,g_\tau(D_x)]\|\le\frac{2K_1}{\delta},
\qquad
\|[B_\tau,G_\tau]\|\le\frac{2K_1}{\delta L(\tau)}.
}
\tag{18}
$$

This proof retains the complete matrix and auxiliary fiber. It does not diagonalize a varying Clifford term. Taking \(\delta\ge32K_1\), then choosing \(b\le1/(4\delta)\), makes (18) cost at most \(1/(16L)\). The lower bound (16) for \(\Lambda+B_\tau\) is consequently at least

$$
\frac{7}{8L(\tau)}\|f\|^2
-\frac{C_N\epsilon^{2N}}{L(\tau)}\|u\|^2.
\tag{19}
$$

An operator-valued remainder that also differentiates the other coordinates requires its own placement. A bound for multiplication alone does not cover such a term.

## Clock and endpoint use

The rapid error in (16) is integrable in the actual finite-clock mass norm. Under \(t=Te^{-\tau}\), for \(N\ge1\),

$$
\begin{aligned}
\int_0^\infty
\frac{\epsilon(\tau)^{2N}}{L(\tau)}
\|u(\tau)\|^2\,d\tau
&\le\frac{\epsilon_0^{2N}}T
\int_0^T\|u(t)\|^2\,dt.
\end{aligned}
\tag{20}
$$

This uses \(L\ge1\) and \((t/T)^{6N}/t\le1/T\), not a separate inverse-clock mass assumption.

The [incoming-flux exhaustion](spectator-planar-incoming-flux-exhaustion.md) already gives a nonnegative limit of the tested mass when the actual ordinary incoming flux is finite. If the original conjugated evolution and cutoff product rule supply the integrable errors needed to use (19), an estimate of the form

$$
\int_0^\infty\frac{\|C_{\epsilon(\tau)}u(\tau)\|^2}
{6\tau+L(0)}\,d\tau<\infty
\tag{21}
$$

would force that limit to be zero. Indeed a positive limit makes the integral diverge logarithmically. The observable itself is bounded by one, so its finite-section endpoint terms do not grow with \(\tau\).

Equation (21) is not asserted here for the actual nonlinear normal operator. In particular, applying the product rule to \(C_\epsilon^*G_\tau C_\epsilon\) introduces its true incoming and outgoing side terms. They must be bounded using the already finite ordinary face currents or an equally admissible source placement; a bound by an uncontrolled weighted face moment would not close this argument. The nonlinear canonical conjugation, its subprincipal terms and the transformed cutoff in (14) also remain to be qualified. Equations (7), (12), (16), (18), and (20) provide explicit inputs for those steps without assuming a strong endpoint limit of the transverse unitary propagator.

## Separated leaf support

The bounded cap also supplies a uniform off-diagonal estimate for the logarithm. For \(r=|x-y|>0\), its convolution kernel follows by integrating the resolvent kernel (5) in its mass parameter:

$$
\begin{aligned}
k_{\delta,R}(x-y)
&=-\frac1{2\pi r}\int_\delta^R s e^{-sr}\,ds\\
&=-\frac{(1+\delta r)e^{-\delta r}
-(1+Rr)e^{-Rr}}{2\pi r^3}.
\end{aligned}
\tag{22}
$$

The constant multiplier \(2\log(R/\delta)\) contributes only on the diagonal and does not enter (22). In particular, for \(R\ge\delta\),
\[
|k_{\delta,R}(x-y)|
\le\frac{(1+\delta r)e^{-\delta r}}{2\pi r^3}.
\]

Let \(E,F\subset\mathbb R^3\) have distance at least \(d>0\). Integrating this bound over \(r\ge d\) gives the row and column Schur bound

$$
\begin{aligned}
\int_{|z|\ge d}|k_{\delta,R}(z)|\,dz
&\le2\int_{\delta d}^\infty\frac{(1+s)e^{-s}}s\,ds\\
&\le2e^{-\delta d}\left(1+\frac1{\delta d}\right).
\end{aligned}
\tag{23}
$$

Thus, uniformly in \(\tau\) and in the complete auxiliary Hilbert space,

$$
\boxed{
\|\mathbf1_EG_\tau\mathbf1_F\|
\le\frac{2e^{-\delta d}}{L(\tau)}
\left(1+\frac1{\delta d}\right).
}
\tag{24}
$$

The same bound holds with bounded multiplication cutoffs supported in \(E,F\), multiplied by their supremum norms. It permits a narrow uncertainty aperture \(b\ll\delta^{-1}\) inside a much wider leaf collar with \(\delta d\gg1\). The intervening annulus is not discarded: its mass or face current needs its actual propagation bound. Formula (24) applies to separation in the canonical leaf position; separation only in an unspecified physical or phase variable does not establish its hypothesis.
