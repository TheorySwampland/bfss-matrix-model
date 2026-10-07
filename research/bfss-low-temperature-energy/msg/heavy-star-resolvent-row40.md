# Nine-coordinate lower bound for the resolvent row constant

Any uniform bound \(C_a\le cN\) for the actual nine-coordinate adjoint inertia must have \(c\ge27/5\). An exact family at the fixed rank \(N=9\) proves this necessary condition. A finite member already violates \(C_a\le5N\) on an open physical neighborhood. This calculation does not prove an upper bound with \(c<6\), or force \(c\ge6\).

## Convention

Use traceless Hermitian matrices with \(\operatorname{Tr}(t_at_b)=\delta_{ab}\), and complexify when taking adjoint-operator traces. Put \(D_I=\operatorname{ad}_{X_I}\) and \(\mathcal I=\sum_{I=1}^9D_I^2\). For a Hermitian orthonormal inertia eigenbasis, \(\mathcal I t_b=\lambda_bt_b\), define

\[
b_{ab}=\sum_{I,c}\left|\left\langle t_b,
\{\operatorname{ad}_{t_c},D_I\}t_a\right\rangle\right|^2,
\qquad C_a=\sum_b\frac{b_{ab}}{\lambda_a+\lambda_b}.
\tag{1}
\]

For \(A=\operatorname{ad}_{t_a}\), cyclicity and Jacobi identify the coefficient of \(t_c\) with \([[X_I,t_a],t_b]-[t_a,[X_I,t_b]]=(D_IA-2AD_I)t_b\). Parseval therefore gives the direct original row

\[
b_{ab}=\sum_I\|(D_IA-2AD_I)t_b\|_{\mathrm{HS}}^2.
\tag{2}
\]

## Physical family

Fix \(N=9\), label indices \(0,1,\ldots,8\), and take

\[
a=t_a=\frac{\operatorname{diag}(8,-1,\ldots,-1)}{\sqrt{72}},
\qquad X_l=E_{0l}+E_{l0}\ (1\le l\le8),
\qquad X_9=Ma,
\]

\[
\delta^2=\frac98,\qquad t=M^2\delta^2,\qquad
\operatorname{Tr}a^2=1,\qquad \mathcal I a=18a.
\tag{3}
\]

All coordinates are actual traceless Hermitian \(9\times9\) matrices. The first eight coordinates are the physical star; the ninth is a large multiple of its radial eigenvector.

Let \(\mathcal I_0\) denote the inertia of the first eight coordinates. With \(Q=\operatorname{diag}(8,1,\ldots,1)\),

\[
\mathcal I_0(u)=Qu+uQ-2\sum_{l=1}^8X_luX_l,
\qquad \mathcal I=\mathcal I_0+M^2A^2.
\tag{4}
\]

The block diagonal sector consists of the radial line \(\mathbb Ra\) and the traceless Hermitian leaf block \(\mathfrak h_8\). The two center-to-leaf sectors have orthonormal bases \(S_l=(E_{0l}+E_{l0})/\sqrt2\) and \(T_l=i(E_{0l}-E_{l0})/\sqrt2\). The operator \(A\) annihilates the block diagonal sector, exchanges the \(S\) and \(T\) sectors, and has square \(\delta^2\) on both. Formula (4) gives the complete inertia and row table:

| Sector | Dimension | \(\lambda_b\) | \(b_{ab}\) |
| --- | ---: | ---: | ---: |
| \(\mathbb Ra\) | \(1\) | \(18\) | \(81\) |
| \(\mathfrak h_8\) | \(63\) | \(2\) | \(9\) |
| \(\operatorname{span}\{S_l\}\) | \(8\) | \(7+t\) | \(\tfrac98(11+t)\) |
| \(\operatorname{span}\{T_l\}\) | \(8\) | \(11+t\) | \(\tfrac98(7+t)\) |

For completeness, each original \(D_l\), \(l\le8\), exchanges the block diagonal and center-to-leaf sectors. Thus (2) gives \(4\delta^2\lambda_b\) on a block diagonal eigenvector. On a center-to-leaf eigenvector, \(AD_lt_b=0\), and the row from the first eight coordinates is \(\langle At_b,\mathcal I_0At_b\rangle\), which exchanges the unshifted eigenvalues seven and eleven. The new coordinate has \(D_9=MA\), so its row operator is \(D_9A-2AD_9=-MA^2\). It contributes zero on the block diagonal sector and \(M^2\delta^4=\delta^2t\) on the two remaining sectors. This proves the entire row column directly from (1).

All inertia eigenvalues in the table are positive for every real \(M\). The dimensions sum to \(80=N^2-1\); no scalar or additional coordinate is being counted.

## Necessary constant

The block diagonal row sum is \(81/36+63\cdot9/20=153/5\). Consequently,

\[
\begin{aligned}
\frac{C_a}{N}
&=\frac{17}{5}+\frac{11+t}{25+t}+\frac{7+t}{29+t}\\
&=\frac{27}{5}-\frac{14}{25+t}-\frac{22}{29+t}
\nearrow\frac{27}{5}\qquad(M\to+\infty).
\end{aligned}
\tag{5}
\]

Every finite parameter is a valid configuration at fixed rank with exactly nine available coordinates. Hence any constant uniform in all physical configurations must satisfy \(c\ge27/5\). No growing-rank or extra-flavor limit is used.

At the finite value \(M=8\), one has \(t=72\) and

\[
\frac{C_a}{N}=\frac{246779}{48985}
=5+\frac{1854}{48985},
\qquad
C_a=45+\frac{16686}{48985}>5N.
\tag{6}
\]

All nine coordinates are nonzero. The radial eigenvalue eighteen is simple, separated from the remaining eigenvalues two, seventy-nine, and eighty-three. Positivity and the simple eigenvalue persist under sufficiently small physical perturbations. The resolvent trace of the row in (2) depends continuously on that eigenvector and the tuple, so the strict violation of \(5N\) persists on an open neighborhood.

## Conditional exponent budget

This paragraph assumes an additional upper theorem \(C_a\le cN\), which has **not** been proved. It records the precise restriction on the earlier spectral-power calculation. For \(\varepsilon>0\), set

\[
S_q=\operatorname{Tr}_{\mathrm{ad}}(\mathcal I+\varepsilon)^{-q},
\qquad F=-\frac1q\log S_q,\qquad
U_q=\frac{S_{q+1}}{S_q},\qquad q>0.
\tag{7}
\]

The regularized row denominator \(\lambda_a+\lambda_b+2\varepsilon\) only decreases each positive row term. The Cartesian Laplacian is \(\Delta\mathcal I=36N\,1\). For \(x,y>0\) and \(r=q+1>1\), the divided difference obeys

\[
\frac{x^{-r}-y^{-r}}{y-x}
\le r\frac{x^{-r}+y^{-r}}{x+y},
\]

with the continuous value on the diagonal. For example, after writing \(y/x=e^{2z}\), this is \(\tanh(rz)\le r\tanh z\) for \(z\ge0\). Symmetry of the derivative rows then gives

\[
\Delta S_q\le-qN\bigl[36-2(q+1)c\bigr]S_{q+1},
\qquad
\Delta F\ge N\bigl[36-2(q+1)c\bigr]U_q+q|\nabla F|^2.
\tag{8}
\]

A positive displayed coefficient requires \(q<18/c-1\). The earlier gradient-power notation was \(p_{\rm old}=q+1\), so its condition is \(p_{\rm old}<18/c\). The necessary bound proved here therefore leaves only

\[
q<\frac{18}{c}-1\le\frac73,
\qquad p_{\rm old}<\frac{18}{c}\le\frac{10}{3}.
\tag{9}
\]

In particular, the previously intended branch \(p_{\rm old}>3\) could only lie in \(3<p_{\rm old}<10/3\), and still requires an actual upper constant \(c<6\). Neither such an upper bound nor an unconditional Hardy consequence follows from (8). A further charged-to-singlet comparison must also pay its existing \(s\sim N\) frame budget; this exponent calculation does not solve that comparison or the original BFSS limit problem.

## Verification

The author freshly read [ENTRY.md](../ENTRY.md), [input/problem.md](../input/problem.md), the complete [star39 proof](resolvent-row-star39.md), and the current [continuation39 journal section](../work/journal.md#general-commutant-tube-and-global-inertia-count). The family was derived analytically. The existing independent peer checked its exact inertia and row mechanism, the finite-parameter formula, and the conditional exponent calculation; root independently checked the physical \(N=9\) calculation and the finite value \(M=8\). The [sole full-source review](heavy-star-resolvent-row-review40.md) records the assembled-source audit.
