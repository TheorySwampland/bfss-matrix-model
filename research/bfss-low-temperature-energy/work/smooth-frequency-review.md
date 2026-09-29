# Smooth-frequency review

Independent review of the random-matrix estimates and limiting consequence of the [smooth-frequency trial](smooth-frequency-trial.md), using the [inverse-gap bound](inverse-gap-bound.md). The final [vanishing regulated vacuum bound](smooth-frequency-bound.md) was read in full and passes the scope and constant checks below. The [entry](../ENTRY.md) and exploration instruction were read. A parallel reviewer independently checked the Gaussian convergence, finite-rank constants, and repeated-index subtraction. The trial state's algebra, singlet property, and form domain pass the separate [smooth-frequency algebra review](smooth-frequency-algebra-review.md), which was also read in full.

The asymptotic argument passes. It proves both an ordered upper bound of order \(m\log(1/m)\) and a weaker-rate bound uniform over every \(N\ge2\). In particular, the regulated ground-energy density vanishes uniformly in rank as \(m\downarrow0\). This conclusion does not establish a fixed-mass planar ground-energy limit or any positive-temperature thermal limit.

## Reviewed identity

Write \(d=N^2-1\) and

\[
g_N(m)=\frac1{N^2}\inf\sigma(H_{N,m}|_{\rm singlet}).
\]

The trial note establishes the exact energy identity

\[
\mathcal E_N(L,a,m)
=\frac d4(L^{-2}+m^2L^2)
+2(a^2+m^2)\mathbb E\operatorname{Tr}_{\rm ad}R_X
+\frac8N\mathbb E\mathcal B(X),
\]

where \(X\) has traceless Gaussian density proportional to \(e^{-N\operatorname{Tr}X^2/L^2}\), \(R_X=(D_X^2+a^2)^{-1/2}\), and

\[
\mathcal B(X)=\sum_i\left(\sum_j
\frac1{\sqrt{(\lambda_i-\lambda_j)^2+a^2}}\right)^2-\frac N{a^2}.
\]

For all \(a,L>0\), the variational principle and positivity give

\[
0\le g_N(m)\le\frac{\mathcal E_N(L,a,m)}{N^2}.
\]

The algebra review supplies an independent global fermion pairing vector with positive vacuum coefficient, verifies its zero Berry connection, and checks the exact identity between the combined boson–fermion derivative metric and \(\operatorname{Tr}(R_XD_YR_XD_Y)\). Its color contraction is \(2\mathcal B(X)\). Thus the coefficient 8 consists of the transverse quartic contribution 7 and the conditional derivative contribution 1. The form-domain argument is at fixed finite \(N,a,L\), which is exactly what the variational construction needs.

The analysis below uses the complete identity, including its negative subtractions. No neglect of a derivative or gauge contribution is introduced at this stage.

## Gaussian limit

Put \(k_a(u)=(u^2+a^2)^{-1/2}\), let \(\mu_N=N^{-1}\sum_i\delta_{\lambda_i}\), and set

\[
S_{1,N}=\iint k_a(x-y)\,d\mu_N(x)d\mu_N(y),
\qquad
S_{2,N}=\iiint k_a(x-y)k_a(x-z)\,d\mu_N(x)d\mu_N(y)d\mu_N(z).
\]

The exact conversion to the quantities in the trial energy is

\[
\frac1{N^2}\operatorname{Tr}_{\rm ad}R_X
=S_{1,N}-\frac1{aN^2},
\qquad
\frac1{N^3}\mathcal B(X)
=S_{2,N}-\frac1{a^2N^2}.
\]

The first subtraction removes the single identity mode from the full matrix space. The second subtraction is the crossed Wick contraction in the commutator energy and equals \(N/a^2\) before normalization; it is not a single-mode correction.

An ordinary GUE matrix decomposes orthogonally as \(G=X+(\operatorname{Tr}G/N)I\), with independent scalar and traceless Gaussian parts. Every eigenvalue difference is unchanged by this decomposition. Thus the gap observables have exactly the same law in ordinary and traceless GUE, and no assertion that the traceless eigenvalues form a determinantal process is needed.

The off-diagonal variance of ordinary GUE is \(L^2/(2N)\). Scaling the [semicircle theorem, Theorem 1](https://terrytao.wordpress.com/2010/02/02/254a-notes-4-the-semi-circular-law/) gives

\[
\rho_L(x)=\frac1{\pi L^2}\sqrt{2L^2-x^2}\,
\mathbf1_{\{|x|\le\sqrt2L\}}.
\]

For fixed \(a,L>0\), both tensor-product kernels above are bounded and continuous. Weak convergence of empirical measures therefore gives convergence of both integrals. The deterministic bounds \(0\le S_{1,N}\le1/a\) and \(0\le S_{2,N}\le1/a^2\) justify convergence of their expectations directly. No local eigenvalue-spacing theorem, operator-norm limit, or convergence rate is required.

Define \(q(x)=\int k_a(x-y)\rho_L(y)\,dy\). Since \(\|\rho_L\|_\infty=\sqrt2/(\pi L)\) and the integral of an even decreasing function over an interval of fixed length is maximized when the interval is centered at the origin,

\[
\sup_xq(x)\le b(a,L)
:=\frac{2\sqrt2}{\pi L}\operatorname{arsinh}\left(\frac{\sqrt2L}{a}\right).
\]

Consequently,

\[
\lim_{N\to\infty}\mathbb E S_{1,N}
=\int\rho_Lq\le b(a,L),
\qquad
\lim_{N\to\infty}\mathbb E S_{2,N}
=\int\rho_Lq^2\le b(a,L)^2.
\]

These are full-sequence limits of the trial expectations, not full-sequence limits of the BFSS ground energy.

## Ordered estimate

Let \(A(m)=\limsup_{N\to\infty}g_N(m)\). At every fixed \(m,a,L>0\), the preceding convergence proves

\[
0\le A(m)\le
\frac14(L^{-2}+m^2L^2)
+2(a^2+m^2)b(a,L)+8b(a,L)^2.
\tag{1}
\]

The choices \(a=a(m)\), \(L=L(m)\) are made only after this fixed-parameter statement. They remain independent of \(N\), so this step respects the required order of limits.

For an explicit elementary bound, take \(0<m\le e^{-1}\), \(\ell=\log(1/m)\ge1\), \(L^2=\ell/m\), and \(a=L^{-1}\). Set

\[
K=\frac{2\sqrt2}{\pi}
\left(1+\operatorname{arsinh}\sqrt2\right).
\]

For \(s\ge1\),

\[
\operatorname{arsinh}(\sqrt2s)
\le\log s+\operatorname{arsinh}\sqrt2.
\]

Using \(s=\ell/m\), \(\log\ell\le\ell-1\), and \(\operatorname{arsinh}\sqrt2>1\) yields \(b(a,L)\le K\sqrt{m\ell}\). Substitution in (1) gives

\[
A(m)\le C_0m\ell,
\qquad
C_0=\frac12+8K^2+2K(e^{-1/2}+e^{-3/2})
=33.575698\ldots<34.
\tag{2}
\]

For example, the mixed residual is controlled by

\[
\frac{2(a^2+m^2)b}{m\ell}
\le2K\left(\frac{\sqrt m}{\ell^{3/2}}
+\frac{m^{3/2}}{\sqrt\ell}\right)
\le2K(e^{-1/2}+e^{-3/2}).
\]

This verifies the asserted \(O(m\log(1/m))\) estimate with an explicit constant valid throughout the stated interval.

## Leading upper coefficient

A different parameter choice improves the leading coefficient of this upper bound. For fixed \(\kappa>0\), set

\[
L^2=\frac{\kappa\ell}{m},\qquad a=L^{-1/2}.
\]

Then \(\log L/\ell\to1/2\), and

\[
\frac{\operatorname{arsinh}(\sqrt2L/a)}\ell\longrightarrow\frac34.
\]

The terms \(2a^2b\) and \(2m^2b\) are \(o(m\ell)\); the former is \(O(m)\). Therefore (1) implies

\[
\limsup_{m\downarrow0}\frac{A(m)}{m\log(1/m)}
\le\frac\kappa4+\frac{36}{\pi^2\kappa}.
\]

The right side is minimized at \(\kappa=12/\pi\), giving

\[
\boxed{\quad
\limsup_{m\downarrow0}\frac{A(m)}{m\log(1/m)}
\le\frac6\pi.
\quad}
\tag{3}
\]

Equation (3) is a leading upper coefficient for the chosen variational estimate. It is not an asymptotic formula for the actual ground energy or a claimed optimal variational constant.

## Finite-rank estimate

The finite-rank bounds in the inverse-gap note also pass independent review. The scaled [Mehler formula](https://dlmf.nist.gov/18.18.E28), applied at \(t=1/(2N)\), gives the mean-density estimate \(p_N\le C/L\), where \(C=e/\sqrt{2\pi}\). The normalized Hermite kernel and its correlation determinant follow from the [GUE orthogonal-polynomial formula](https://terrytao.wordpress.com/2010/02/23/254a-notes-6-gaussian-ensembles/). Hadamard's inequality bounds each distinct-index correlation by the product of these one-point densities. Rearrangement against a density of height \(C/L\) gives

\[
\beta(a,L)=\frac{2C}{L}
\operatorname{arsinh}\left(\frac{L}{2Ca}\right),
\]

and the separate repeated-index contributions give exactly

\[
\mathbb E S_{1,N}\le\beta+\frac1{Na},
\]

\[
\mathbb E S_{2,N}
\le\beta^2+\frac{2\beta}{Na}
+\frac{\pi C}{NaL}+\frac1{N^2a^2}.
\]

The last term in the second inequality cancels the exact \(-1/(N^2a^2)\) in the trial energy. Retaining both exact subtractions yields

\[
\begin{aligned}
g_N(m)\le{}&\frac{d}{4N^2}(L^{-2}+m^2L^2)\\
&+2(a^2+m^2)\left(\beta+\frac{N-1}{N^2a}\right)\\
&+8\left(\beta^2+\frac{2\beta}{Na}
+\frac{\pi C}{NaL}\right).
\end{aligned}
\tag{4}
\]

For \(N\ge2\), one has \((N-1)/N^2\le1/4\) and \(1/N\le1/2\). Hence

\[
\begin{aligned}
\sup_{N\ge2}g_N(m)\le{}&
\frac14(L^{-2}+m^2L^2)
+2(a^2+m^2)\beta
+\frac{a^2+m^2}{2a}\\
&+8\beta^2+\frac{8\beta}{a}
+\frac{4\pi C}{aL}.
\end{aligned}
\tag{5}
\]

This stronger inequality uses no large-rank limit or semicircle theorem.

## Uniform mass removal

In (5), take \(L=m^{-4/5}\), \(a=L^{-1/2}=m^{2/5}\), still with \(0<m\le e^{-1}\). The elementary estimates \(1<C<1.1\), \(\pi C<3.5\), and \(\operatorname{arsinh}x\le\log(3x)\) for \(x\ge1\) give

\[
\beta(a,L)\le4m^{4/5}\ell.
\]

Also \(m^{6/5}\le1/3\) and \(\ell m^{6/5}\le1/3\) for \(\ell\ge1\). Divide the six terms of (5) by \(m^{2/5}\ell\). Their respective upper bounds are

\[
\frac12,\qquad
\frac{16}{3},\qquad
1,\qquad
\frac{128}{3},\qquad
32,\qquad
14.
\]

Their sum is \(95.5\). In particular,

\[
\boxed{\quad
0\le\sup_{N\ge2}g_N(m)
\le96\,m^{2/5}\log(1/m),
\qquad 0<m\le e^{-1}.
\quad}
\tag{6}
\]

All parameters in (6) are rank independent. Positivity and (6) prove the unconditional conclusion

\[
\boxed{\quad
\lim_{m\downarrow0}\sup_{N\ge2}
\frac{\inf\sigma(H_{N,m}|_{\rm singlet})}{N^2}=0.
\quad}
\tag{7}
\]

It follows that both ordered mass-removal limits using \(\limsup_N\) or \(\liminf_N\) equal zero. It also gives zero along every joint sequence \(m_j\downarrow0\), \(N_j\ge2\), although the sharper rate (3) is only asserted in its stated ordered form.

## Limit scope

The proof constructs one singlet vector per parameter choice and controls its full energy. It does not prove convergence of \(g_N(m)\) as \(N\to\infty\) at a fixed positive mass. It does not count exponentially many low-energy states, bound the positive-temperature thermal energy from above, establish a fixed-mass planar thermal limit, or identify the low-temperature exponent or coefficient.

The direct thermal consequence is a pressure lower bound. Since the ordinary singlet trace includes the ground state, \(N^{-2}\log Z_{N,m}(\beta)\ge-\beta g_N(m)\). Equation (7) makes this lower bound tend uniformly to zero as the mass is removed at fixed \(\beta\). No finite upper bound or convergence of the massless pressure follows from this argument alone.

In particular, taking the infimum over rank gives the precise synthesis statement

\[
\liminf_{m\downarrow0}\inf_{N\ge2}p_{N,m}(\beta)\ge0
\quad\text{for every fixed }\beta>0.
\]

The existing vacuum floor gives \(g_N(m)\ge c_*(1-N^{-2})m^2\) for \(0<m\le1\), where \(c_*=16\sqrt{30}-173/2>0\). It therefore implies \(c_*m^2\le\liminf_Ng_N(m)\) without assuming that the ground-energy sequence converges. This is compatible with (3), because \(m^2=o(m\log(1/m))\). The lower and upper bounds leave the fixed-positive-mass equality of the planar lower and upper envelopes unresolved, exactly as stated in the synthesis.
