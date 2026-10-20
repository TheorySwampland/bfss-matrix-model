# SU(4) conic radiation weight barrier

Date: 2026-10-20. Batch: 068. Status: an explicit free product calculation shows why child localization and an ordinary limiting absorption bound do not supply a positive total-weight estimate for the propagated one-leg cutoff current. The example includes a finite child source tensored with the complete spectator space. It is a limitation of that inference, not a counterexample for the actual BFSS source or the complete reflected return. The unit [entry](../ENTRY.md) was reread in full. These deductions await independent review.

The actual term motivating the calculation is the propagated complementary current in [complete child Schur lift](su4-complete-child-schur-lift.md), equation (17). Its exact possible cancellations are kept in [reflected current subtraction](su4-reflected-current-subtraction.md). The distinction between inner and total weights also occurs in [regular child two-sided current](su4-regular-child-two-sided-current.md).

## Product and source

Let

$$
x,y\in\mathbb R^9,\qquad
T=-\frac12(\Delta_x+\Delta_y),\qquad
E=\frac{k^2}{2}>0,
\qquad R^+(E)=(T-E-i0)^{-1}.
\tag{1}
$$

Write \(n=18\), \(q=(\xi,\eta)\), and \(\rho(x,y)=\langle x,y\rangle\). Choose a smooth real cutoff \(\chi\) that, outside a fixed ball on the region under consideration, is homogeneous of degree zero and has a nonconstant transition as a function of \(|x|/|y|\). Its current there is

$$
J_\chi=[T,\chi]
=-\nabla\chi\cdot\nabla-\frac12\Delta\chi.
\tag{2}
$$

Let \(b\in C_c^\infty(\mathbb R^9_x)\) and \(c\in C_c^\infty(\mathbb R^9_y)\). The child source

$$
(Ba)(x,y)=b(x)a(y)
\tag{3}
$$

has every prescribed child moment and is rank one in the child variable. The complete map \(B\) is not finite rank because its spectator coordinate is unrestricted.

Fix \(v\in\mathbb R^9_y\setminus\{0\}\), put \(v^\flat=(0,v)\), and set

$$
a_R(y)=R^s c(y-Rv),\qquad
g_R=Ba_R,\qquad
u_R=R^+(E)g_R.
\tag{4}
$$

For every fixed \(s\ge0\),

$$
\|a_R\|_{L^2_{-s}(y)}\asymp1,\qquad
\|g_R\|_{L^2_{-s}(x,y)}\asymp1.
\tag{5}
$$

The same normalization holds with a fixed finite free form graph on the source. Translation invariance gives the exact response

$$
u_R(x,y)=R^s u_0(x,y-Rv),\qquad
u_0=R^+(E)(b\otimes c).
\tag{6}
$$

## Radiation on the moving collar

There is a compact open set \(\mathcal O\) in a comparable-scale collar, away from both \(q=0\) and \(q=v^\flat\), on which

$$
\nabla_q\chi(q)\cdot
\frac{q-v^\flat}{|q-v^\flat|}
\ne0.
\tag{7}
$$

For example, choose a point \(q_0=(\xi_0,v)\) with \(|\xi_0|/|v|\) in the nonconstant cutoff transition. The relative outgoing direction at that point is \((\xi_0,0)/|\xi_0|\), so the \(x\) derivative of the cutoff gives (7). Shrinking \(\mathcal O\) makes its absolute value bounded below.

The compact functions \(b,c\) can be chosen so that the Fourier transform of \(b\otimes c\) is nonzero on the corresponding small set of on-shell directions. For instance, nonnegative compact bumps with sufficiently small support have this property on any fixed bounded set of frequencies.

The outgoing free kernel is a nonzero constant times
\[
|z|^{-(n-2)/2}H^{(1)}_{(n-2)/2}(k|z|).
\]
The Hankel expansion and its differentiated expansion give the following uniform formula on the compact direction set. See [DLMF 10.17.5 and 10.17(ii)](https://dlmf.nist.gov/10.17) for these special-function expansions:

$$
\begin{aligned}
u_0(Rw)
&=R^{-(n-1)/2}e^{ikR|w|}
\bigl(A(w)+O(R^{-1})\bigr),\\
\nabla u_0(Rw)
&=ik\frac{w}{|w|}
R^{-(n-1)/2}e^{ikR|w|}
\bigl(A(w)+O(R^{-1})\bigr).
\end{aligned}
\tag{8}
$$

Here
\[
A(w)=c_{n,k}|w|^{-(n-1)/2}
\widehat{b\otimes c}\!\left(k\frac{w}{|w|}\right),
\qquad c_{n,k}\ne0.
\]
One obtains (8) directly by convolving the outgoing kernel with the compact source and expanding \(|Rw-z'|\) for bounded \(z'\). Thus the error is uniform for \(w=q-v^\flat\), \(q\in\mathcal O\). A second differentiated expansion gives the corresponding first-graph bound for the current below.

Homogeneity supplies

$$
\nabla\chi(Rq)=R^{-1}\nabla_q\chi(q),
\qquad
\Delta\chi(Rq)=R^{-2}\Delta_q\chi(q).
\tag{9}
$$

Combining (2), (6), (8), and (9) yields

$$
J_\chi u_R(Rq)
=R^{s-(n+1)/2}e^{ikR|q-v^\flat|}
\bigl(A_\chi(q)+O(R^{-1})\bigr),
\tag{10}
$$

where

$$
A_\chi(q)
=-ik
\left(\nabla_q\chi(q)\cdot
\frac{q-v^\flat}{|q-v^\flat|}\right)
A(q-v^\flat).
\tag{11}
$$

By construction, \(A_\chi\) is bounded away from zero on a smaller compact patch of positive measure. Since \(\rho(Rq)\asymp R\) and the volume element is \(R^n\,dq\), equation (10) gives

$$
\boxed{
\|\mathbf1_{R\mathcal O}\rho^tJ_\chi u_R\|_{L^2}
\asymp R^{s+t-1/2}.
}
\tag{12}
$$

The constants may depend on the fixed patch, source, and energy. Only a lower bound is needed for the conclusion.

The same lower growth holds in the free weighted form-dual norm \(H^{-1}_t=(H^1_{-t})^*\), after replacing the characteristic function by a smooth patch cutoff. Indeed, use as a test vector the localized current multiplied by \(\rho^{2t}\). The fixed-energy differentiated expansion bounds its \(H^1_{-t}\) norm by a constant times the weighted \(L^2\) norm in (12), while its pairing with the current is the square of that norm. Thus the failure is not repaired by replacing a Hilbert-source norm with the free form-dual source norm.

## Consequence for the proposed estimate

At the critical input weight \(s=1\), equations (5) and (12) imply

$$
\boxed{
J_\chi R^+(E)B:
L^2_{-1}(y)\longrightarrow H^{-1}_t(x,y)
\quad\text{is unbounded whenever }t>-\frac12.
}
\tag{13}
$$

In particular the usual regular-reference source range \(t>1/2\) is unavailable. The source \(B\) already has arbitrarily strong child localization. Neither that localization nor the existence of the ordinary free LAP changes (13).

If the input has first improved to weight \(-1+\alpha\), use \(s=1-\alpha\). The lower bound becomes

$$
R^{t+1/2-\alpha}.
\tag{14}
$$

Thus a small positive critical-weight improvement does not, by itself, repair this one-leg argument. For every \(0<\alpha<1\), the growth remains positive for all \(t>1/2\).

The reason angular tangency does not remove the leading derivative is exact. Homogeneity gives \(q\cdot\nabla_q\chi(q)=0\), whereas the wave in (8) is radial about the translated source center. Therefore

$$
\nabla_q\chi(q)\cdot
\frac{q-v^\flat}{|q-v^\flat|}
=-\frac{v^\flat\cdot\nabla_q\chi(q)}
{|q-v^\flat|},
\tag{15}
$$

which is nonzero on the chosen collar. Tangency to spheres about the original origin does not imply tangency to the outgoing phase of a translated spectator packet.

There is a related warning for an isolated local double-commutator estimate. The same patch gives

$$
\||\nabla\chi|u_R\|_{L^2(R\mathcal O)}
\asymp R^{s-1/2}.
\tag{16}
$$

For \(s=1\), its ordinary positive square grows like \(R\). An inverse-square multiplier alone therefore does not make this propagated positive form bounded on the critical source space. This statement concerns an ordinary Hermitian square. It does not replace the analytically reflected form by that square, or rule out the exact cancellation among all terms of the reflected identity.

## Actual remaining input

The calculation makes no assertion that the actual
\[
B_3c-\sqrt\gamma F_{3,y}f
\]
has nonzero on-shell radiation in any prescribed BFSS channel. Establishing such a statement would require additional information about that actual source. It also does not obstruct the extracted composite \(A^*R_AJ_\chi Q_dG_{3,y}\), the complete two-sided return, or a coherent cancellation performed before estimating either one-leg factor.

The positive conclusion is a precise separation of obligations. A successful global argument must use an actual source-specific radiation cancellation, an admissible extracted or two-sided estimate, or a retained common physical principal. It cannot replace those inputs by child moments plus a raw one-leg conic-current power count.
