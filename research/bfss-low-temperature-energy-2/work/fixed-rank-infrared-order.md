# Fixed-rank infrared order

At every fixed rank, the original physical BFSS heat trace and every positive-energy counting window have infrared order \(m^{-9(n-1)}\). This follows by combining the new full-space upper bound with the existing full Cartan lower construction. The same comparison bounds relative heat and count ratios, controls the Gibbs energy uniformly as mass is removed, and fixes a logarithmic average of the regulator energy.

The [entry](../ENTRY.md) was read in full, and the Markdown style skill was applied. The accepted lower source [fixed-rank Cartesian infrared bound](../../bfss-low-temperature-energy/work/fixed-rank-cartesian-infrared.md) was read in full and is used without a new audit. The upper input is [global massive heat](global-massive-heat.md). These new consequences have not undergone independent review.

## Matching infrared order

Fix \(n\ge2\), and use the original full physical singlet trace with no auxiliary factor. Write

\[
q=9(n-1),\qquad
a_n=\frac{256^{n-1}}{n!},
\qquad
Z_m(\beta)=\operatorname{Tr}_{\rm phys}e^{-\beta H_{n,m}},
\qquad
\mathscr N_m(u)=\operatorname{Tr}_{\rm phys}\mathbf1_{[0,u]}(H_{n,m}).
\tag{1}
\]

The accepted lower construction gives

\[
\liminf_{m\downarrow0}m^qZ_m(\beta)\ge a_n\beta^{-q},
\qquad
\liminf_{m\downarrow0}m^q\mathscr N_m(u)
\ge\frac{a_n}{q!}u^q,
\quad \beta,u>0.
\tag{2}
\]

For each \(b>0\), the full-space upper theorem gives a constant
\[
U_n(b)=\exp[C_b n^2\log(\mathrm e+n)]
\]
such that \(Z_m(\beta)\le U_n(b)m^{-q}\) for \(0<m\le1\) and \(\beta\ge b\). The elementary inequality
\(\mathscr N_m(u)\le e^{bu}Z_m(b)\) then proves

\[
\boxed{
\begin{aligned}
a_n\beta^{-q}
&\le\liminf_{m\downarrow0}m^qZ_m(\beta)
\le\limsup_{m\downarrow0}m^qZ_m(\beta)
\le U_n(\beta),\\
\frac{a_n}{q!}u^q
&\le\liminf_{m\downarrow0}m^q\mathscr N_m(u)
\le\limsup_{m\downarrow0}m^q\mathscr N_m(u)
\le e^{bu}U_n(b).
\end{aligned}
}
\tag{3}
\]

Here \(b>0\) in the second line is arbitrary. In particular,

\[
\boxed{
\log Z_m(\beta)=q\log(1/m)+O_{n,\beta}(1),
\qquad
\log\mathscr N_m(u)=q\log(1/m)+O_{n,u}(1).
}
\tag{4}
\]

Thus the logarithmic mass exponent is exactly \(9(n-1)\). Neither the limit of \(m^qZ_m(\beta)\) nor equality with the lower coefficient \(a_n\beta^{-q}\) is proved.

## Relative heat and count

For any fixed positive \(\beta_1,\beta_2\), (3) gives

\[
\boxed{
\frac{a_n\beta_1^{-q}}{U_n(\beta_2)}
\le\liminf_{m\downarrow0}\frac{Z_m(\beta_1)}{Z_m(\beta_2)}
\le\limsup_{m\downarrow0}\frac{Z_m(\beta_1)}{Z_m(\beta_2)}
\le\frac{U_n(\beta_1)\beta_2^q}{a_n}.
}
\tag{5}
\]

The same argument bounds every ratio
\(\mathscr N_m(u_2)/\mathscr N_m(u_1)\), with fixed \(u_1,u_2>0\), above and away from zero for all sufficiently small \(m\). For instance,

\[
\limsup_{m\downarrow0}
\frac{\mathscr N_m(u_2)}{\mathscr N_m(u_1)}
\le
\frac{q!\,e^{bu_2}U_n(b)}{a_nu_1^q}.
\tag{6}
\]

These are bounded relative comparisons at fixed rank, not relative limits.

## Gibbs energy and tail

Let
\[
\rho_{\beta,m}=Z_m(\beta)^{-1}e^{-\beta H_{n,m}},
\qquad
E_m(\beta)=\operatorname{Tr}(\rho_{\beta,m}H_{n,m}).
\]
The original Hamiltonian is nonnegative. For every \(R\ge0\), spectral calculus gives

\[
\Pr_{\rho_{\beta,m}}\{H_{n,m}>R\}
\le e^{-\beta R/2}\frac{Z_m(\beta/2)}{Z_m(\beta)}.
\tag{7}
\]

By (5), the ratio on the right is bounded independently of sufficiently small \(m\), at each fixed \(n,\beta\). Thus the thermal energy laws have a uniform exponential tail and uniformly bounded moments of every fixed order as \(m\downarrow0\).

Convexity in inverse temperature gives the more precise mean-energy estimate

\[
0\le E_m(\beta)
\le\frac2\beta
\left[\log Z_m(\beta/2)-\log Z_m(\beta)\right].
\tag{8}
\]

Consequently,

\[
\boxed{
\limsup_{m\downarrow0}E_m(\beta)
\le\frac2\beta
\log\left(\frac{U_n(\beta/2)\beta^q}{a_n}\right)
\le C_\beta n^2\log(\mathrm e+n).
}
\tag{9}
\]

The last inequality uses \(|\log a_n|\le Cn\log(\mathrm e+n)\), \(q=9(n-1)\), and the upper constant defining \(U_n\). The logarithm in the first upper bound is nonnegative because \(Z_m(\beta/2)\ge Z_m(\beta)\).

The estimates can be made uniform for \(\beta\) in any compact interval \([b,B]\subset(0,\infty)\): use the upper bound at \(b/2\), and the lower bound at \(B\), together with monotonicity of the heat trace. They also extend to \(0<m\le1\) at fixed \(n,\beta\), by bounding the remaining positive-mass compact interval using \(Z_m(\beta/2)\le Z_{m_*}(\beta/2)\) and \(Z_m(\beta)\ge Z_1(\beta)>0\).

## Regulator response

Write \(s=m^2\), \(W=n|X|^2/2\), and \(V_s=sW\), so that
\[
H(s)=H_{n,0}+sW,\qquad
f(s)=\log Z_{\sqrt s}(\beta).
\]
At positive \(s\), the actual thermal response identity and convexity are

\[
f'(s)=-\beta\langle W\rangle_{\beta,s},
\qquad f''(s)\ge0.
\tag{10}
\]

The derivative identity follows from the trace Duhamel formula; convexity is the positive Kubo–Mori variance. These are also the scalar-mass identities recorded in [scalar mass Laplace](scalar-mass-laplace.md).

The secant from \(s/2\) to \(s\) gives

\[
\beta\langle V_s\rangle_{\beta,s}
=-sf'(s)
\le2[f(s/2)-f(s)].
\tag{11}
\]

Using (3) at masses \(m/\sqrt2\) and \(m\), respectively, yields

\[
\boxed{
\limsup_{s\downarrow0}\beta\langle V_s\rangle_{\beta,s}
\le
2\log\left(\frac{2^{q/2}U_n(\beta)\beta^q}{a_n}\right)
\le C_\beta n^2\log(\mathrm e+n).
}
\tag{12}
\]

In particular, the scaled coordinate radius obeys
\[
\limsup_{m\downarrow0}
\frac{m^2}{n}\langle |X|^2\rangle_{\beta,m}
\le C_\beta\log(\mathrm e+n).
\]
This is an actual Gibbs-state bound at fixed rank.

There is also an exact averaged response. Equation (4) is
\[
f(s)=-\frac q2\log s+O_{n,\beta}(1)
\quad(s\downarrow0).
\]
For any fixed \(s_0>0\), integrate (10) to obtain

\[
\begin{aligned}
\frac1T\int_{s_0e^{-T}}^{s_0}
\beta\langle V_s\rangle_{\beta,s}\,\frac{ds}{s}
&=\frac{f(s_0e^{-T})-f(s_0)}{T}.
\end{aligned}
\tag{13}
\]

It follows that

\[
\boxed{
\lim_{T\to\infty}\frac1T
\int_{s_0e^{-T}}^{s_0}
\beta\langle V_s\rangle_{\beta,s}\,\frac{ds}{s}
=\frac q2=\frac{9(n-1)}2.
}
\tag{14}
\]

This logarithmic Cesàro identity does not imply pointwise convergence of the regulator response.

## Limit of the conclusion

The new upper theorem closes the fixed-rank infrared power and the bounded relative heat/count comparisons at every rank. It also gives mass-uniform fixed-rank energy control and the averaged response (14). The actual leading heat coefficient, a limiting thermal energy, and a pointwise regulator-energy limit remain undetermined by these estimates.

The upper constants contain \(n^2\log n\). None of these conclusions supplies an extensive rank-uniform estimate or interchanges mass removal with the prescribed rank-first limit.
