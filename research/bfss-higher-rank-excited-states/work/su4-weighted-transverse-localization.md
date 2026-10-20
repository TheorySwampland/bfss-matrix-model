# SU(4) weighted transverse localization

Date: 2026-10-20. Batch: 066. Status: a transverse Agmon estimate for an actual physical distributional solution starting in any fixed polynomially weighted Hilbert space. In particular it applies at weight \(s=-1+\varepsilon\), without assuming the solution is an \(L^2\) eigenvector. It proves rapid decay on the coercive cutoff collars, but no improvement of the longitudinal valley weight. The unit [entry](../ENTRY.md) was reread in full. This deduction awaits independent review.

The operator and polynomial estimates are those of [transverse eigenfunction localization](transverse-eigenfunction-localization.md). The proof below changes its initial integrability premise and checks the resulting global cutoff limits. It does not invoke the positive-eigenvector first-moment theorem.

## Statement

Write the actual physical SU(4) Hamiltonian as

$$
H_4=-\frac12\Delta+V_4(X)I+V_F(X),\qquad
\rho=\langle X\rangle,\qquad
U=\frac{V_4}{\rho}.
\tag{1}
$$

Let \(E>0\), let \(s\in\mathbb R\), and suppose that

$$
(H_4-E)u=0
\quad\text{distributionally},\qquad
M_s^2:=\int \rho^{2s}|u|^2<\infty.
\tag{2}
$$

The physical weak equation is understood against compact physical tests. Gauge averaging gives the corresponding local differential equation, and local elliptic regularity gives \(u\in H^2_{\mathrm{loc}}\). In the application, the given weighted charge-graph hypothesis \(u\in\mathcal D_s\) already supplies the required local regularity. All multipliers below are invariant scalars and preserve the physical constraints.

There exists \(a>0\), depending only on the fixed Hamiltonian normalization, such that

$$
\boxed{
\begin{aligned}
&\int \rho^{2s}(1+U)e^{2aU}|u|^2
\\
&\quad+\int \rho^{2s-1}e^{2aU}
\bigl(|\nabla u|^2+V_4|u|^2\bigr)
\\
&\le C_{s,E}M_s^2.
\end{aligned}
}
\tag{3}
$$

For fixed \(s\), the constant can be chosen uniformly for \(0<E\le M\). The exponent \(a\) is independent of \(s\) and \(E\). In particular (3) holds for the selected physical states in the present threshold problem with \(s=-1+\varepsilon\). Selection and radiation conditions are not needed for this transverse conclusion.

## Initial weighted domain

The actual polynomial coefficients obey

$$
V_4\ge0,\qquad
\|V_F(X)\|\le c\rho,\qquad
|\nabla U|^2\le K V_4.
\tag{4}
$$

The last inequality follows from \(V_4\le C|X|^4\) and \(|\nabla V_4|\le C|X|\sqrt{V_4}\), including where \(V_4=0\).

For a real compactly supported Lipschitz multiplier \(g\), the local equation gives the exact identity

$$
\frac12\|\nabla(gu)\|^2
+\int g^2
\langle u,(V_4I+V_F-EI)u\rangle
=\frac12\int|\nabla g|^2|u|^2.
\tag{5}
$$

No global integrability of \(u\) is used in (5). Approximation on its compact support justifies Lipschitz multipliers.

Put

$$
b=\rho^{s-1/2}.
\tag{6}
$$

Let \(\chi_R\) be a smooth radial cutoff equal to one on \(|X|\le R\), supported in \(|X|\le2R\), with \(|\nabla\chi_R|\le C/R\). The relevant estimates are

$$
\begin{aligned}
b^2\|V_F-E\|
&\le (c+|E|)\rho^{2s},\\
|\nabla b|^2
&\le C_s\rho^{2s-3},\\
b^2|\nabla\chi_R|^2
&\le C\rho^{2s-3}
\mathbf1_{\{R\le |X|\le2R\}}.
\end{aligned}
\tag{7}
$$

Thus (5), with \(g=b\chi_R\), gives

$$
\frac12\|\nabla(b\chi_Ru)\|^2
+\int V_4b^2\chi_R^2|u|^2
\le C_{s,E}M_s^2,
\tag{8}
$$

uniformly in \(R\). Also \(bu\in L^2\), since \(b^2\le\rho^{2s}\). Weak compactness, local convergence, and the product rule now imply

$$
\boxed{
\int \rho^{2s-1}
\bigl(|\nabla u|^2+V_4|u|^2\bigr)
\le C_{s,E}M_s^2.
}
\tag{9}
$$

The absolute Yukawa integral with weight \(b^2\) is finite by (7). Consequently \(bu\) belongs to the separate kinetic/quartic form domain, and all three terms needed for the following fixed-exponential cutoff limit are integrable. This domain fact is established before any exponential weight is removed.

## Fixed exponential truncation

Choose \(a>0\) such that \(a^2K\le1/2\), and define

$$
F_L=\min(aU,L),\qquad
g_L=b e^{F_L}.
\tag{10}
$$

For each fixed \(L\),

$$
|\nabla F_L|^2\le a^2K V_4,\qquad
e^{F_L}\le e^L.
\tag{11}
$$

Equations (7), (9), and (11) give

$$
g_Lu,\quad
\nabla(g_Lu),\quad
\sqrt{V_4}\,g_Lu,\quad
|\nabla g_L|u\in L^2,
\qquad
\int g_L^2|\langle u,V_Fu\rangle|<\infty.
\tag{12}
$$

For example, the additional term created by differentiating \(e^{F_L}\) satisfies

$$
\int b^2e^{2F_L}|\nabla F_L|^2|u|^2
\le a^2K e^{2L}\int b^2V_4|u|^2<\infty.
\tag{13}
$$

This explicitly verifies the exponential premise; it is not inferred merely from \(g_Lu\in L^2\).

Apply (5) to \(g_L\chi_R\). At fixed \(L\), (12) makes its kinetic and potential terms converge as \(R\to\infty\). The additional cutoff derivative has norm tending to zero, since

$$
\int |\nabla\chi_R|^2g_L^2|u|^2
\le C e^{2L}R^{-3}
\int_{\{R\le|X|\le2R\}}\rho^{2s}|u|^2
\longrightarrow0.
\tag{14}
$$

The cross term tends to zero by Cauchy–Schwarz and \(|\nabla g_L|u\in L^2\). Therefore (5) holds with \(g=g_L\), with no remaining spatial cutoff. Constants in this step may depend on fixed \(L\); the next estimate is uniform in \(L\).

## Uniform Agmon estimate

The elementary inequality

$$
\frac12|\nabla g_L|^2
\le e^{2F_L}
\bigl(|\nabla b|^2+b^2|\nabla F_L|^2\bigr)
\tag{15}
$$

and (4), (7), (11) imply, after dropping the nonnegative kinetic term from (5),

$$
\int \rho^{2s}
\left(\frac12U-C_{s,E}^{\,0}\right)
e^{2F_L}|u|^2\le0,
\tag{16}
$$

where \(C_{s,E}^{\,0}\ge1\) is independent of \(L\). Indeed \(b^2V_4=\rho^{2s}U\), the differentiated exponential consumes at most half this term, and the remaining terms are bounded by a constant times \(\rho^{2s}e^{2F_L}|u|^2\).

Let \(U_0=4C_{s,E}^{\,0}\). On \(U>U_0\), the coefficient in (16) is at least \(U/4\). On \(U\le U_0\), the exponential is at most \(e^{2aU_0}\), uniformly in \(L\). Hence

$$
\int_{\{U>U_0\}}
\rho^{2s}Ue^{2F_L}|u|^2
\le4C_{s,E}^{\,0}e^{2aU_0}M_s^2.
\tag{17}
$$

The complementary region has bounded \(U\) and bounded exponential weight. Since \(U_0\ge4\), (17) also controls the unaccompanied mass on \(U>U_0\). Thus

$$
\int \rho^{2s}(1+U)e^{2F_L}|u|^2
\le C_{s,E}M_s^2
\tag{18}
$$

uniformly in \(L\). Monotone convergence proves the first term of (3).

Return to (5) with \(g=g_L\). Equations (15), (18), and the absolute Yukawa bound give a uniform estimate on \(\|\nabla(g_Lu)\|\). The product rule and the same bounds then give

$$
\int \rho^{2s-1}e^{2F_L}|\nabla u|^2
\le C_{s,E}M_s^2.
\tag{19}
$$

The corresponding \(V_4\) term is already the \(U\) term of (18). Taking \(L\to\infty\) proves the second term of (3).

## Coercive collar consequence

Let \(\mathcal C\) be one of the actual physical cutoff collars on which, outside a fixed ball,

$$
V_4(X)\ge c_0\rho^2.
\tag{20}
$$

Then \(U\ge c_0\rho\) on that collar. For every finite \(t\in\mathbb R\), (3) therefore implies

$$
\boxed{
\int_{\mathcal C}\rho^{2t}
\bigl(|u|^2+|\nabla u|^2+V_4|u|^2\bigr)
\le C_{s,E,t,\mathcal C}M_s^2.
}
\tag{21}
$$

For the mass term, compare \(\rho^{2t}\) with \(\rho^{2s}e^{2ac_0\rho}\). For the derivative and quartic terms, compare it with \(\rho^{2s-1}e^{2ac_0\rho}\). Every required ratio is bounded. The bounded inner part follows from local regularity and the estimates above.

In particular, multiplication or first-order differentiation with polynomially bounded coefficients supported on such a collar has every fixed polynomial output weight. This supplies the coercive fast-boundary and potential-gate terms before extraction, even when the starting physical state is only in \(\mathcal D_{-1+\varepsilon}\).

The assertion concerns the support of the original physical collar terms. A fast projection or complementary inverse need not preserve that support, and (21) assigns no such support to its output.

On the retained valley, \(U\) can remain bounded as \(\rho\to\infty\). Equation (3) then retains the starting power \(\rho^{2s}\); it provides no longitudinal weight improvement. In particular it neither proves \(u\in L^2\) from \(u\in\mathcal D_{-1+\varepsilon}\) nor justifies the unweighted outer-current cutoff limit needed for a first-moment argument.

## Bounded-current cutoff obstruction

The remaining domain issue can be stated quantitatively using the already constructed current in [global current and first moment](su4-global-current-first-moment.md). Fix its regularization parameter \(N\). On a complete product row, write

$$
K=h-\frac12\Delta_y,\qquad
A_N=-i\left(v_N\cdot\nabla_y+\frac12\operatorname{div}v_N\right).
\tag{22}
$$

The current acts only in the active center variables, and its fixed-\(N\) coefficients satisfy \(|v_N|\le C_N\) and \(|\operatorname{div}v_N|\le C_N/r\) in the exterior. Let \(\chi_R(y)=\chi(r/R)\), where \(\chi\) is one on \([0,1]\) and zero on \([2,\infty)\). The commutator identity retains the outer shell term

$$
\mathcal B_{N,R}
=-2\operatorname{Im}
\left\langle [K,\chi_R]f,A_N(\chi_Rf)\right\rangle,
\qquad
[K,\chi_R]
=-\nabla\chi_R\cdot\nabla_y-\frac12\Delta\chi_R.
\tag{23}
$$

On the shell \(\mathcal S_R=\{R\le r\le2R\}\), the first factor has norm at most \(C(R^{-1}\|\nabla_yf\|_{\mathcal S_R}+R^{-2}\|f\|_{\mathcal S_R})\), while the relevant part of the second has norm at most \(C_N(\|\nabla_yf\|_{\mathcal S_R}+R^{-1}\|f\|_{\mathcal S_R})\). Cauchy–Schwarz and the elementary quadratic inequality therefore give

$$
\boxed{
|\mathcal B_{N,R}|
\le C_N\left(
R^{-1}\|\nabla_yf\|_{\mathcal S_R}^2
+R^{-3}\|f\|_{\mathcal S_R}^2
\right).
}
\tag{24}
$$

This term is separate from the coercive collars controlled by (21). It is also separate from the signed cancellation of the ordinary finite channel partition.

For dyadic \(R\), let \(n_R^2\) include the center gradient and mass on a fixed enlargement of this shell. Even granting the natural inherited estimate

$$
\sum_R R^{-2+2\varepsilon}n_R^2<\infty,
\qquad
a_R:=R^{-2+2\varepsilon}n_R^2,
\tag{25}
$$

equation (24) only bounds its leading term by

$$
C_N R^{-1}n_R^2
=C_N R^{1-2\varepsilon}a_R.
\tag{26}
$$

When \(0<\varepsilon<1/2\), summability of \(a_R\) does not force (26) to tend to zero. The fact that \(N\) is fixed does not remove this power of \(R\). At the stronger endpoint \(\varepsilon\ge1/2\), this particular bound does vanish, but the starting hypothesis under consideration need not reach that endpoint.

The familiar positive-speed product channel exhibits the issue directly. For the exterior scalar product \(K=\lambda-\Delta_y/2\), with \(E>\lambda\), an outgoing solution has leading term

$$
f(r,\omega)
=r^{-(d-1)/2}e^{ikr}
\bigl(a(\omega)+O(r^{-1})\bigr),
\qquad
k=\sqrt{2(E-\lambda)}>0.
\tag{27}
$$

Take a nonzero smooth outgoing amplitude, for example a radial spherical wave. Its shell mass is comparable to \(R\), and its shell gradient mass is comparable to \(k^2R\). Thus it belongs to the weighted first graph at \(s=-1+\varepsilon\) for \(0<\varepsilon<1/2\), while the leading bound in (24) stays of order one. More explicitly, for an exterior radial current with \(v_N(r)\to v_\infty>0\), substitution in (23) gives

$$
|\mathcal B_{N,R}|
\longrightarrow v_\infty k^2\|a\|_{L^2(\mathbb S^{d-1})}^2>0.
\tag{28}
$$

Here \(\int\chi_R\chi_R'\,dr=-1/2\); the lower-order terms in (27) and the differentiated cutoff inside \(A_N(\chi_Rf)\) contribute \(o(1)\).

This exterior product example illustrates the missing radiation input. It is not a counterexample consisting of an actual globally selected homogeneous \(H_4\) state, and it assumes no particular child eigenvalue exists. At an inherited threshold the possible zero-speed branch does not, by itself, remove every other positive-speed branch. To apply the eigenmoment current proof to the state in (2), one must first justify vanishing of its actual open-channel shell flux, or obtain a stronger longitudinal weighted graph estimate. Neither conclusion follows from (3), (25), or the outgoing designation alone.
