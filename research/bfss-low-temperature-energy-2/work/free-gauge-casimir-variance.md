# Free gauge Casimir variance

The actual free physical BFSS trace has the uniform variance bound

\[
\boxed{
\operatorname{Var}_{\rho_q}(C_{\mathrm F})
=\operatorname{Var}_{\rho_q}(C_{\mathrm B})
\le CqN^4,
\qquad N\ge2,\quad 0\le q\le\frac1{32}.
}
\tag{1}
\]

Here \(C_{\mathrm F}\) and \(C_{\mathrm B}\) are the fermionic and bosonic gauge Casimirs, and the constant is independent of rank and occupation parameter. The proof uses an exact character identity, global smooth bounds for the bosonic Casimir insertion, and the variance inequality for the actual clustered holonomy law. In particular, no factorization of the gauge-correlated bosons and fermions is assumed.

The [entry](../ENTRY.md) was read in full. The free density and charge convention are those of [free fermion Casimir](free-fermion-casimir.md). The exact positive holonomy law is established in [free holonomy antipodal moment](free-holonomy-antipodal-moment.md), and [free angular clustering](free-angular-clustering.md) supplies the uniform cluster probability and conditional Brascamp–Lieb inequality. The deductions below have not undergone independent review.

## Character transfer

Put \(d=N^2-1\), let \(Q\) be total bosonic occupation, and write

\[
\rho_q=
\frac{P_{\mathrm{phys}}q^Q}
{\operatorname{Tr}(P_{\mathrm{phys}}q^Q)},
\qquad
C_{\mathrm B}=\sum_aL_a^2,\qquad
C_{\mathrm F}=\sum_aG_a^2.
\tag{2}
\]

At \(q=0\), \(q^Q\) means the bosonic vacuum projection. Gauss' law is \((L_a+G_a)P_{\mathrm{phys}}=0\). Since the two charge families act on separate factors, \(C_{\mathrm B}=C_{\mathrm F}\) on the physical space. Both preserve that space, so their squares and variances agree there as well.

Let \(\Delta_G\) be the nonpositive group Laplacian normalized so that the adjoint character has eigenvalue \(-2N\). Define

\[
\chi_{\mathrm B}(U)=\det(1-q\operatorname{Ad}U)^{-9},
\qquad
\chi_{\mathrm F}(U)=\det(1+\operatorname{Ad}U)^8,
\qquad
b=\log\chi_{\mathrm B},
\qquad
c_{\mathrm B}=-\frac{\Delta_G\chi_{\mathrm B}}{\chi_{\mathrm B}}.
\tag{3}
\]

For \(q<1\), \(\chi_{\mathrm B}\) is strictly positive and smooth on the group. Inserting the bosonic Casimir into its character gives \(-\Delta_G\chi_{\mathrm B}\); inserting its square gives \(\Delta_G^2\chi_{\mathrm B}\). Thus, under the positive probability measure

\[
d\mu_{N,q}(U)=
\frac{\chi_{\mathrm F}(U)\chi_{\mathrm B}(U)}
{\int\chi_{\mathrm F}\chi_{\mathrm B}\,dU}\,dU,
\tag{4}
\]

one has the exact identities

\[
\langle C_{\mathrm B}\rangle_{\rho_q}
=\mathbb E_{\mu_{N,q}}c_{\mathrm B},
\qquad
\langle C_{\mathrm B}^2\rangle_{\rho_q}
=\mathbb E_{\mu_{N,q}}
\frac{\Delta_G^2\chi_{\mathrm B}}{\chi_{\mathrm B}}.
\tag{5}
\]

Applying the Laplacian product rule to \(\Delta_G\chi_{\mathrm B}=-c_{\mathrm B}\chi_{\mathrm B}\) gives

\[
\frac{\Delta_G^2\chi_{\mathrm B}}{\chi_{\mathrm B}}
=c_{\mathrm B}^2-\Delta_Gc_{\mathrm B}
-2\nabla b\cdot\nabla c_{\mathrm B}.
\]

Consequently,

\[
\boxed{
\operatorname{Var}_{\rho_q}(C_{\mathrm F})
=\operatorname{Var}_{\mu_{N,q}}(c_{\mathrm B})
-\mathbb E_{\mu_{N,q}}
\left[\Delta_Gc_{\mathrm B}
+2\nabla b\cdot\nabla c_{\mathrm B}\right].
}
\tag{6}
\]

The function \(c_{\mathrm B}\) is a normalized twisted insertion and need not be positive pointwise. Equation (6) retains its full correction term.

At fixed rank and \(q<1\), all identities follow either by differentiating the convergent bosonic character or by occupation cutoffs. The charge Casimir and its square have polynomial growth on the finite-occupation sectors, whose dimensions grow polynomially at fixed rank. Their \(q\)-weighted traces and group derivatives therefore converge. At \(q=0\) the identities hold directly, with \(c_{\mathrm B}=0\).

## Radial expression

For a smooth symmetric function of eigenangles that is invariant under common shifts, the chosen normalization is

\[
\Delta_G
=\sum_i\partial_i^2
+\sum_{i<j}\cot\frac{\theta_i-\theta_j}{2}
(\partial_i-\partial_j),
\qquad
|\nabla f|^2=\sum_i|\partial_i f|^2.
\tag{7}
\]

The \(U(N)\) center subtraction is zero by common-shift invariance, so these are also the \(SU(N)\) expressions. The cotangent terms in (7) are understood by smooth continuation at eigenvalue collisions.

Set

\[
D_q(t)=1-2q\cos t+q^2,\qquad
h_q(t)=-9\log D_q(t),\qquad
p_q(t)=h_q'(t)=-\frac{18q\sin t}{D_q(t)}.
\tag{8}
\]

The Cartan contribution to \(b\) is constant in the angles. Hence

\[
b=-9(N-1)\log(1-q)+\sum_{i<j}h_q(\theta_i-\theta_j),
\qquad
\partial_i b=\sum_{j\ne i}p_q(\theta_i-\theta_j).
\tag{9}
\]

Introduce the two collision-canceled functions

\[
A_q(t)=\cot(t/2)p_q(t)
=-\frac{18q(1+\cos t)}{D_q(t)}
\tag{10}
\]

and

\[
\begin{aligned}
L_q(x,y;z)
&=\cot\frac{x-y}{2}
\left[p_q(x-z)-p_q(y-z)\right]\\
&=-18q\,
\frac{
(1+q^2)[\cos(x-z)+\cos(y-z)]
-2q[1+\cos(x-y)]
}
{D_q(x-z)D_q(y-z)}.
\end{aligned}
\tag{11}
\]

The second line of (11) follows by putting the two fractions over a common denominator and using
\(\sin u-\sin v=2\cos((u+v)/2)\sin((u-v)/2)\) and
\(\sin(u-v)=2\sin((u-v)/2)\cos((u-v)/2)\).
It proves that \(L_q\), including every collision value, is a smooth periodic function of its three arguments.

Since \(c_{\mathrm B}=-\Delta_Gb-|\nabla b|^2\), expansion of (7) and (9) gives an exact decomposition into two-angle and three-angle kernels:

\[
c_{\mathrm B}(\theta)
=\sum_{i<j}c_2(\theta_i,\theta_j)
+\sum_{i<j<k}c_3(\theta_i,\theta_j,\theta_k),
\tag{12}
\]

where

\[
c_2(x,y)
=-2\left[
h_q''(x-y)+A_q(x-y)+p_q(x-y)^2
\right]
\tag{13}
\]

and

\[
\begin{aligned}
c_3(x,y,z)={}&
-L_q(x,y;z)-L_q(x,z;y)-L_q(y,z;x)\\
&-2\left[
p_q(x-y)p_q(x-z)
+p_q(y-x)p_q(y-z)
+p_q(z-x)p_q(z-y)
\right].
\end{aligned}
\tag{14}
\]

Both kernels are symmetric in their arguments and invariant under a common shift. The three \(L_q\) terms are the contribution from the three cotangent edges of one triple. The last three products come from the cross terms in \(\sum_i(\partial_i b)^2\). Equations (10)–(14) exhibit all collision cancellations before taking bounds.

As a normalization check, their first-order sum is \(18Nq\,\chi_{\mathrm{adj}}(U)\). This agrees with \(\chi_{\mathrm B}=1+9q\chi_{\mathrm{adj}}+O_N(q^2)\) and \(\Delta_G\chi_{\mathrm{adj}}=-2N\chi_{\mathrm{adj}}\).

## Uniform smooth bound

For \(0\le q\le1/4\), \(D_q(t)\ge(1-q)^2\ge9/16\). The explicit rational formulas imply that every partial derivative of \(c_2\) or \(c_3\) of total order at most two has absolute value at most \(Kq\), where one may take

\[
K=20000.
\tag{15}
\]

Here is an elementary bound for this deliberately generous constant. The Fourier series

\[
h_q(t)=18\sum_{n\ge1}\frac{q^n}{n}\cos(nt)
\]

gives

\[
\|p_q\|_\infty\le24q,\quad
\|p_q'\|_\infty\le32q,\quad
\|p_q''\|_\infty\le54q,\quad
\|h_q^{(4)}\|_\infty\le118q.
\]

For \(D_q^{-1}\), its derivative bounds through order two are \(2,2,6\). Formula (10) therefore has derivative bounds \(72q,108q,324q\). In (11), the numerator in braces and each of its derivatives through order two have absolute value at most \(4\); the reciprocal denominator product has bounds \(4,8,32\). Thus every derivative of \(L_q\) of total order at most two is bounded by \(3744q\). The corresponding derivatives of a product of two \(p_q\) factors are bounded by \(4640q^2\le1160q\). Equations (13)–(14) consequently give bounds \(3204q\) and \(18192q\), respectively, both below (15).

There are \(\binom N2+\binom N3\le N^3\) kernels in (12). A specified index belongs to \(N-1+\binom{N-1}{2}=N(N-1)/2\) kernels, and a specified pair belongs to \(N-1\). Hence, everywhere on the eigenangle torus,

\[
\boxed{
\begin{aligned}
|c_{\mathrm B}|&\le KqN^3,\\
|\partial_i c_{\mathrm B}|,\quad
|\partial_i^2c_{\mathrm B}|&\le\frac K2qN^2,\\
|\partial_i\partial_jc_{\mathrm B}|&\le KqN
\quad(i\ne j),\\
|\nabla c_{\mathrm B}|^2&\le\frac{K^2}{4}q^2N^5.
\end{aligned}
}
\tag{16}
\]

The bounds include configurations outside the clustered event.

## Second radial application

To control the cotangent term when (7) is applied to \(c_{\mathrm B}\), fix a pair \(i,j\). Choose angle lifts with

\[
\theta_i=s+t,\qquad \theta_j=s-t,\qquad |t|\le\frac\pi2,
\]

and keep all other angles fixed. Let \(\varphi(u)\) be \(c_{\mathrm B}\) with this pair replaced by \(s+u,s-u\). Permutation symmetry makes \(\varphi\) even, so \(\varphi'(0)=0\). Moreover,

\[
\varphi'(t)=(\partial_i-\partial_j)c_{\mathrm B},
\qquad
\varphi''(u)
=(\partial_i^2+\partial_j^2-2\partial_i\partial_j)c_{\mathrm B}.
\]

The bounds (16) imply \(|\varphi''|\le2KqN^2\). Since \(|t\cot t|\le1\) for \(|t|\le\pi/2\),

\[
\left|
\cot\frac{\theta_i-\theta_j}{2}
(\partial_i-\partial_j)c_{\mathrm B}
\right|
\le2KqN^2.
\tag{17}
\]

Periodicity justifies the chosen lifts, including collisions modulo \(2\pi\). Summing (17) over pairs and adding the flat Laplacian term gives

\[
|\Delta_Gc_{\mathrm B}|\le2KqN^4.
\]

Equation (9) also gives \(|\partial_i b|\le24qN\). Combining this with (16) yields

\[
|2\nabla b\cdot\nabla c_{\mathrm B}|
\le24Kq^2N^4.
\]

Thus, throughout \(0\le q\le1/4\),

\[
\boxed{
\left|
\Delta_Gc_{\mathrm B}+2\nabla b\cdot\nabla c_{\mathrm B}
\right|
\le8KqN^4.
}
\tag{18}
\]

No singular inverse-spacing moment is required for this estimate.

## Actual-law fluctuation

For the remaining variance in (6), restrict now to \(0\le q\le1/32\). Let \(\mathcal G_N\) be the event that all angles fit in an open semicircle, and put \(\kappa=420/121\). The [free clustering theorem](free-angular-clustering.md#uniform-cluster-convexity) gives

\[
\operatorname{Var}_{\mu_{N,q}(\,\cdot\,\mid\mathcal G_N)}(f)
\le\frac1{\kappa N}
\mathbb E_{\mu_{N,q}(\,\cdot\,\mid\mathcal G_N)}
|\nabla f|^2
\tag{19}
\]

for the centered lift of any symmetric, common-shift-invariant smooth observable. The exact centered lift of \(c_{\mathrm B}\) meets these conditions. Its full gradient already has zero common-shift component, so (16) gives

\[
\operatorname{Var}_{\mu_{N,q}(\,\cdot\,\mid\mathcal G_N)}
(c_{\mathrm B})
\le\frac{K^2}{4\kappa}q^2N^4.
\tag{20}
\]

The same clustering theorem proves a uniform exceptional probability \(O(N^{12}\rho^N)\) for some fixed \(\rho<1\). In particular,

\[
T:=\sup_{\substack{N\ge2\\0\le q\le1/32}}
N^2\mu_{N,q}(\mathcal G_N^c)<\infty.
\tag{21}
\]

This constant can be bounded explicitly by the polynomial-times-geometric expression in that theorem; the finitely many small ranks contribute a finite constant.

Take the conditional mean on \(\mathcal G_N\) as a trial centering constant for the full variance. Using the global bound \(|c_{\mathrm B}|\le KqN^3\) from (16), the exceptional contribution is at most \(4K^2q^2N^6\mu_{N,q}(\mathcal G_N^c)\). Therefore,

\[
\boxed{
\operatorname{Var}_{\mu_{N,q}}(c_{\mathrm B})
\le K^2\left(\frac1{4\kappa}+4T\right)q^2N^4.
}
\tag{22}
\]

This transfer uses the actual full law. It does not replace that law by its clustered conditioning.

Finally combine (6), (18), and (22), and use \(q^2\le q/32\). One explicit constant in (1) is

\[
\boxed{
C=8K+\frac{K^2}{32}
\left(\frac1{4\kappa}+4T\right).
}
\tag{23}
\]

Nonnegativity of the left side of (1) is the ordinary physical variance. At \(q=0\), the bosonic vacuum has zero gauge charge, and Gauss' law restricts the fermions to singlets; the variance is exactly zero, as the bound states.

The result supplies a connected gauge-Casimir fluctuation bound at fixed positive occupation. Together with the separately bounded [bosonic-flavor remainder](free-yukawa-flavor-remainder.md), it is an input to the [fourth Yukawa coefficient](free-yukawa-fourth-coefficient.md). It does not by itself establish that entire coefficient, a uniform interacting remainder, or a fixed-mass pressure limit.
