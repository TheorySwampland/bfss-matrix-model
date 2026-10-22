# SU(2) numerical local charge lift

Date: 2026-10-22. Batch: 073. Status: explicit constants for the actual rank-two active correction used inside a rank-three hybrid row. The construction includes the minimal compressed-charge cokernel and a finite support collar. It uses the complete physical \(H_2\), with the independent macro kinetic energy retained. The [ENTRY](../ENTRY.md) was read fully.

The numerical inputs are the [actual complementary gap](su2-explicit-active-complement-gap.md) and the [actual charge coefficient](su2-numerical-charge-coefficient.md). This note evaluates the local correction in [hybrid current source](fixed-rank-hybrid-current-source.md), equation (14), for its rank-two active factor. It does not yet sum the global incidence system or evaluate the remaining rank-three extraction and exceptional-collar budgets.

## Fixed domain

Use the exact principal-axis coordinate \(X=(re,Z)\), with \(s=|Z|\), and the normalized fast section

$$
Jf=\frac{\kappa(Z)g_r(Z)\Omega(e)}{\|\kappa g_r\|}f,
\qquad
\kappa(Z)=1-\theta(4s-1),
\qquad
P=JJ^*,\quad Q=1-P.
\tag{1}
$$

Here \(g_r\) is the sixteen-dimensional Gaussian of frequency \(\sqrt2r\), and the fixed smooth switch \(\theta\) is zero below one, one above two, and has derivative at most five. Thus \(\kappa=1\) for \(s\le1/2\) and vanishes for \(s\ge3/4\).

Let \(y\in\mathbb R^9\) be the independent unchanged macro center. Write

$$
S_o^2=H_2+T_y,\qquad
S_f^2=T_x+T_y,\qquad
T_x=-\tfrac12\Delta_x,\quad x=re,
\qquad
\|f\|_{\mathcal V_f}^2=\|f\|^2+\langle f,(T_x+T_y)f\rangle.
\tag{2}
$$

The fermion grading and physical gauge restriction are included. The map \(J\) acts as the identity on the macro factor. Fix any \(c\ge1\), an energy ceiling \(M\ge0\), and

$$
L\ge L_0(M):=\max\{32768,32M\},\qquad |q|\le\sqrt M.
\tag{3}
$$

The minimal output domain is the closure of the physical compact core in

$$
L<r<5L,\qquad s<1,\qquad |y|<(c+1)L.
\tag{4}
$$

The input \(f\) has support in \(2L\le r\le4L\), \(|y|\le cL\). Give the actual output graph its literal norm

$$
\|w\|_{\mathcal V_o}^2=\|w\|^2+\|S_ow\|^2.
\tag{5}
$$

The role of \(c\) is only the size of the macro support. None of the charge, inverse, or collar constants below depends on \(c\).

## Actual inverse

On the complementary core set

$$
B=QS_oJ,\quad U=J^*S_oQ,\quad C=QS_oQ,\quad D=C-q,
\qquad \Delta=J^*S_oJ-S_f.
\tag{6}
$$

The two numerical input notes give, on \(r\ge L\ge64\),

$$
\begin{aligned}
\|S_ow\|^2&\ge\tfrac L2\|w\|^2,\qquad w=Qw,\\
\|Uw\|&\le210L^{-3/2}\|S_ow\|,\\
\|Bf\|&\le145L^{-1}\|f\|_{\mathcal V_f},\\
\|\Delta f\|&\le3L^{-5/2}\|f\|_{\mathcal V_f}.
\end{aligned}
\tag{7}
$$

The first inequality is a full actual Hamiltonian inequality. The second is the separately evaluated retained leakage, so no frozen gap is being substituted for a compressed-charge gap. Orthogonality of the two output rows gives

$$
\begin{aligned}
\|Dw\|
&\ge\left(\sqrt{1-210^2L^{-3}}-\sqrt{2M/L}\right)\|S_ow\|\\
&\ge\tfrac12\|S_ow\|,
\qquad
\|Dw\|\ge\lambda_L\|w\|,
\qquad \lambda_L:=\sqrt{L/8},
\qquad
\|w\|_{\mathcal V_o}\le3\|Dw\|.
\end{aligned}
\tag{8}
$$

Indeed \(210^2/64^3<1/4\), and \(L\ge32M\) makes the shift at most \(1/4\) in the first line. The closed symmetric minimal \(C\) consequently has the same graph closure as the complementary physical core. No self-adjoint boundary realization or surjectivity is asserted.

Let \(\Pi\) be the orthogonal projection onto \(\ker D^*\), and let \(G\) be the inverse of \(D\) on its closed range, extended by zero on that cokernel. Equivalently, use the polar decomposition of \(D\). Then

$$
DG=1-\Pi,\qquad
\|G\|\le\lambda_L^{-1},\qquad
\|G\|_{L^2\to\mathcal V_o}\le3.
\tag{9}
$$

## Numerical collar

The actual principal-axis geometry gives

$$
|\nabla_Xr|=|\nabla_Xs|=1,\qquad
\nabla_Xr\cdot\nabla_Xs=0,
\qquad
\|[S_o,\xi]\|\le\frac1{\sqrt2}\|\nabla_{X,y}\xi\|_\infty.
\tag{10}
$$

Fast cutoffs are constant near \(s=0\), where its norm function need not be differentiated. Use the scalar switch \(a(t)=(1+\cos\pi t)/2\) on \(0\le t\le1\), extended by one and zero. Its derivative is at most \(\pi/2\). This \(C^1\cap W^{2,\infty}\) switch is sufficient for the first-order graph identities; smooth core approximation gives the same formulas.

For three nested interior cutoffs, advance the fast support from \(3/4\) to \(31/32\) in three steps of \(7/96\). Advance each slow boundary by \(L/6\) at each step, ending inside \(3L/2<r<9L/2\) and \(|y|<(c+1/2)L\). Each cutoff is one on the preceding support, and its fast factor is one on the complete support of \(P\). It therefore commutes with \(P\). Formula (10) gives the common charge-commutator bound

$$
\kappa_{\mathrm{in}}^2
\le\frac12\left[\left(\frac{48\pi}{7}\right)^2
+2\left(\frac{3\pi}{L}\right)^2\right]<16^2.
\tag{11}
$$

The interior graph identity from [local coarse charge lift](su4-local-coarse-charge-lift.md), equation (9), applies on this actual domain. For \(u\in\ker D^*\), it says \(D(\xi u)=Q[S_o,\xi]u\). Applying (8) three times and then duality gives, for every \(h\) supported in the input chart and \(s\le3/4\),

$$
\|\Pi h\|\le\epsilon_L\|h\|,
\qquad \epsilon_L=(16/\lambda_L)^3.
\tag{12}
$$

Set \(g_0=-Gh\). Choose the final fast cutoff \(\beta\) equal to one through \(s=7/8\) and zero at \(s=15/16\). Its charge commutator is at most \(4\sqrt2\pi<18\). Two outer fast cutoffs, with transitions \([13/16,7/8]\) and \([3/4,13/16]\), have the same bound, vanish on the support of \(P,h\), and preserve the minimal domain. The product rule, (8), and \(Dg_0=-h+\Pi h\) yield

$$
\|\mathbf1_{\operatorname{supp}d\beta}g_0\|
\le\frac{\|h\|}{\lambda_L}
\left[\epsilon_L\left(1+\frac{18}{\lambda_L}\right)
+\left(\frac{18}{\lambda_L}\right)^2\right].
\tag{13}
$$

Finally choose a slow product cutoff \(\alpha\), equal to one on the input, supported in \(3L/2<r<9L/2\), \(|y|<(c+1/2)L\), with transitions of width \(L/2\). Formula (10) gives \(\|[S_o,\alpha]\|\le\pi/L\). For \(g=\alpha\beta g_0\), all these scalar multipliers commute with \(P\), and

$$
\begin{aligned}
\|h+Dg\|&\le R_L\|h\|,\\
R_L&:=\frac\pi{L\lambda_L}
+\frac{9928}{\lambda_L^3}
+\frac{73728}{\lambda_L^4}
+\frac{1327104}{\lambda_L^5}
\le3\cdot10^5L^{-3/2}\le\frac1{16},\\
\|g\|&\le\lambda_L^{-1}\|h\|,
\qquad
\|g\|_{\mathcal V_o}\le3(1+R_L)\|h\|.
\end{aligned}
\tag{14}
$$

For the numerical simplification, multiplying the displayed \(R_L\) by \(L^{3/2}\) and using \(L\ge32768\) bounds it by \((182464+2\pi)\sqrt2<3\cdot10^5\). Thus the finite collar constants, rather than an unspecified arbitrarily rapid decay, supply the required order.

## Local result

Apply the construction to \(h=Bf\), and define \(Z_{q,L}f=g\). The exact retained/complementary identity is

$$
(S_o-q)(J+Z_{q,L})f-J(S_f-q)f
=J(\Delta f+UZ_{q,L}f)+(Bf+DZ_{q,L}f).
\tag{15}
$$

Equations (7)–(14) prove the numerical local lift

$$
\boxed{
\begin{aligned}
\|Z_{q,L}f\|&\le411L^{-3/2}\|f\|_{\mathcal V_f},\\
\|Z_{q,L}f\|_{\mathcal V_o}&\le500L^{-1}\|f\|_{\mathcal V_f},\\
\|(S_o-q)(J+Z_{q,L})f-J(S_f-q)f\|
&\le5\cdot10^7L^{-5/2}\|f\|_{\mathcal V_f},\\
J^*Z_{q,L}&=0.
\end{aligned}}
\tag{16}
$$

For the last bound, the complementary residual costs at most \(145\cdot3\cdot10^5L^{-5/2}\), the retained leakage at most \(210\cdot500L^{-5/2}\), and \(\Delta\) at most \(3L^{-5/2}\). Their sum is below the stated constant. The output has the explicit compact support of \(\alpha\beta\), including \(s<15/16\). No child eigenfunction, child spectral gap, or limiting absorption constant enters.

The macro weight can now be paid numerically. On this output, \(\langle y\rangle\le(c+1)L\) for \(c\ge1,L\ge1\). Hence the local extension defect \(\mathcal D_{q,L}:=(S_o-q)(J+Z_{q,L})-J(S_f-q)\) satisfies

$$
\|\langle y\rangle^2\mathcal D_{q,L}f\|^2
\le2.5\cdot10^{15}(c+1)^4L^{-1}\|f\|_{\mathcal V_f}^2.
\tag{17}
$$

For example \(c=1\) gives the coefficient \(4\cdot10^{16}\). A specified larger macro padding uses exactly the factor shown in (17). This is the actual local extension-residual contribution to the degree-four source budget. Summing the dyadic corrections adds their partition commutators and incidence multiplicities; the physical input graph and the global channel cutoff derivatives must also be quantified before (17) becomes a complete capture constant.
