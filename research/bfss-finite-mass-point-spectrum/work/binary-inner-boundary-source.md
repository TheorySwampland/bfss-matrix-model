# Binary inner-boundary source

Batch 77 continuation: the [physical weighted child inverse](binary-weighted-child-inverse.md) gives every center moment below ten for the complete compact positive-child boundary response. The [forced moment equation](binary-forced-boundary-moment.md) retains every auxiliary cutoff and the complete Schur terms. [Actual collar packets](binary-collar-scale-saturation.md) show why the moving-source radius cost remains.

## Result

The improved eleventh/thirteenth center moments of [the quadratic-primitive response](binary-quadratic-threshold-primitive.md) do not yet close the actual full-child Hamiltonian equation. The remaining issue can be stated in terms of explicit physical boundary quantities, without replacing the parent equation by a free channel.

There are three results in this note.

* The exact normal Hamiltonian reduction preserves the boundary current: $[F,\eta]=\Gamma^*[H_N,\eta]\Gamma$. The parent common-zero equations factor this source through a complete effective charge, which still contains its center derivative.
* A compact inner-boundary source has a sharp child spectral criterion for the eleventh or thirteenth center response moment. The required quantities are finitely many regular massive-harmonic trace moments with inverse child-energy weights. They are not supplied by positive graph regularity of the boundary data.
* The moving child-tube cutoff has an exact physical charge-commutator norm of order $R^{-1}$ times its collar mass. The extra child-tail factor used on the selected zero-mode test column is absent for the full parent state. This gives a separate, noncompact source requirement before a full-child exterior closure can use the compact-boundary transfer.

These statements identify a genuine remaining estimate. They do not prove that the actual BFSS boundary spectral data are arbitrary, or that the sixteen common equations cannot constrain them further. The published one-derivative channel equation and strong asymptotic are used unchanged. No nonvanishing amplitude or positive point-spectrum conclusion follows here.

## Exact physical boundary current

Use the actual Hamiltonian normal inverse and domain of [the full-child transport construction](binary-effective-channel-transport.md). Write

$$
\begin{aligned}
P&=JJ^*,\qquad Q=1-P,\qquad
D=QH_NQ,\qquad B=QH_NJ,\qquad A=J^*H_NJ,\\
F&=A-B^*D^{-1}B,\qquad
\Gamma=J-D^{-1}B.
\end{aligned}
\tag{1}
$$

The normal inverse is the positive physical Dirichlet/form realization on the actual tube. It retains the ordinary child Hamiltonian, complete fermion module, residual Gauss constraint and physical metric. On an interior common core, $QH_N\Gamma=0$, $J^*\Gamma=I$, and $H_N\Gamma=JF$.

Let $\eta$ be a real scalar slow cutoff, in particular a center cutoff. It commutes with $J,P,Q$. Then

$$
\boxed{[F,\eta]=\Gamma^*[H_N,\eta]\Gamma.}
\tag{2}
$$

To prove it, expand $F=\Gamma^*H_N\Gamma$. Every term containing $[\Gamma,\eta]$ drops because this commutator is normal and $\Gamma^*H_N=FJ^*$. Equivalently, the right side of (2) is exactly

$$
[A,\eta]-[B^*,\eta]D^{-1}B
-B^*D^{-1}[B,\eta]
+B^*D^{-1}[D,\eta]D^{-1}B.
\tag{3}
$$

The last term is the differentiated normal inverse; it has not been omitted. Equation (2) is an identity of forms when the displayed products are interpreted by the closed graph. For localized graphs on nested tubes, the same known slow-collar functional accompanies it. The Agmon estimate controls that functional when the source is separated from the normal Dirichlet boundary; it does not delete a retained inner-boundary source.

There is a second exact identity using the parent common-zero equations. For an actual physical charge $\mathcal Q_\alpha$, put

$$
M_\alpha=[\mathcal Q_\alpha,\eta],\qquad
a_\alpha=J^*\mathcal Q_\alpha\Gamma,
\qquad C_\alpha=Q\mathcal Q_\alpha J.
\tag{4}
$$

The physical graph intertwiner from [the intrinsic comparison](binary-intrinsic-channel-gluing.md#hamiltonian-graph-identity) gives

$$
\Gamma^*\mathcal Q_\alpha
=a_\alpha^*\Gamma^*+F C_\alpha^*D^{-1}.
\tag{5}
$$

If $\mathcal Q_\alpha\Psi_N=0$, then $[H_N,\eta]\Psi_N=\mathcal Q_\alpha M_\alpha\Psi_N$. Therefore

$$
\boxed{
\Gamma^*[H_N,\eta]\Psi_N
=a_\alpha^*t_\alpha+F u_\alpha,
\quad
t_\alpha=\Gamma^*M_\alpha\Psi_N,
\quad
u_\alpha=C_\alpha^*D^{-1}Q M_\alpha\Psi_N.
}
\tag{6}
$$

On a realization without a boundary contribution this reads $F(\eta h-u_\alpha)=a_\alpha^*t_\alpha$, where $h=J^*\Psi_N$. In the actual localized tube equation the established collar functional must be added. All sixteen identities are available. Their factor is the full effective charge $a_\alpha^*$, not $H_{\rm child}^{3/2}$ or $H_{\rm child}^2$. Its leading center charge has no positive child-energy factor.

## Retained zero-energy boundary component

Let $H$ be the physical child Hamiltonian, $P_0=\mathbf1_{\{0\}}(H)$, and $\Omega$ an actual normalized common child zero mode. On the full relative Clifford module,

$$
s_\alpha=Q_{M,\alpha}\otimes1+\Gamma_M\otimes D_\alpha.
\tag{7}
$$

For a scalar center cutoff and any center coefficient $a$,

$$
\boxed{
[s_\alpha,\eta](\Omega\otimes a)
=\Gamma_M\Omega\otimes[D_\alpha,\eta]a,
\qquad
\|[s_\alpha,\eta](\Omega\otimes a)\|
=2^{-1/2}\||\nabla\eta|a\|.
}
\tag{8}
$$

This vector lies entirely in $P_0$ in the child factor. Since $\overline{\operatorname{Ran}H^\sigma}=P_+\mathcal H$, where $P_+=1-P_0$ and $\sigma>0$, its distance to that closed range is exactly the norm in (8). No positive child power can represent this source unless it vanishes.

This is also an actual compressed physical charge-cutoff identity in the axial selected frame. The exact compression is $J^*\mathcal Q_\alpha J=s_\alpha+V_{\rm comp}$, with a multiplication correction, so

$$
J^*[\mathcal Q_\alpha,\eta]J=[s_\alpha,\eta].
\tag{9}
$$

Equivalently the reconstructed principal term has zero fast-vacuum compression by parity. Thus (8) is not a boundary term introduced solely by replacing the parent operator with a model.

The actual normalized child cutoff does not supply a missing positive child-energy factor. If $v_L=\chi(U/L)\Omega/\|\chi(U/L)\Omega\|$, with $0\le\chi\le1$, then

$$
\langle\Omega,v_L\rangle=1-o(L^{-2s}),
\qquad \|P_0v_L\|\ge\langle\Omega,v_L\rangle
\quad(2<s<5/2).
\tag{10}
$$

This follows from $\|v_L-\Omega\|=o(L^{-s})$ and normalization. After the actual child dilation $\mathcal U(c)$, use the conjugated child Hamiltonian $H_c=\mathcal U(c)H\mathcal U(c)^*$ and its kernel projection. The exact conjugated slow charge, including its center connection, obeys the same scalar-cutoff commutator. Hence the distance of its cutoff source to the direct-integral positive-child range is bounded below by

$$
\frac{1-o(L_{min}^{-2s})}{\sqrt2}
\||\nabla\eta|a\|,
\tag{11}
$$

on a fixed center collar. The full Schur boundary source may combine this term with other actual terms; (8)--(11) do not rule out a particular cancellation. They show that membership of the complete boundary source in the stronger positive-child-power class must be established, rather than inferred from the cubic bulk primitive.

If the child kernel has more than the chosen line, $P_\Omega^\perp$ is not the same projection as $P_+$. Other child zero modes also require their own retained channel data.

## Actual full-child cutoff equation

Write

$$
L=H+K_C,\qquad K_C=-\Delta_C/2,\qquad V=F-L,
\qquad Fh=\ell,
\tag{12}
$$

where $\ell$ denotes the actual localization/collar functional. The full retained $h$, not merely its chosen child-zero projection, remains in $Vh$. For a center cutoff,

$$
\boxed{
L(\eta P_+h)
=-\eta P_+Vh+\eta P_+\ell
-\nabla\eta\cdot\nabla_CP_+h
-\frac12(\Delta_C\eta)P_+h.
}
\tag{13}
$$

The equivalent expression is $-P_+V(\eta h)+\eta P_+\ell+P_+[F,\eta]h$. Equation (2) identifies the latter boundary term with the actual physical current. Extending $h$ from the physical child tube to the entire child Hilbert space requires a child cutoff as well; its separate commutator is discussed below and is not absorbed into an unnamed remainder.

The direct compact center-collar source is

$$
g_\partial=[K_C,\eta]P_+h.
\tag{14}
$$

One sufficient estimate for applying the eleventh/thirteenth moment theorem to this source is

$$
\|H^{-3/2}g_\partial\|_{L^2_C}<\infty
\quad\text{or}\quad
\|H^{-2}g_\partial\|_{L^2_C}<\infty,
\tag{15}
$$

respectively. Its dependence on the actual boundary data is explicit:

$$
\begin{aligned}
\|H^{-a}g_\partial\|
\le{}&\|\nabla\eta\|_\infty
\|\mathbf1_{\rm collar}H^{-a}\nabla_CP_+h\|\\
&+\frac12\|\Delta\eta\|_\infty
\|\mathbf1_{\rm collar}H^{-a}P_+h\|,
\qquad a=3/2,2.
\end{aligned}
\tag{16}
$$

Local positive graph norms make (14) a well-defined compact-collar source after the physical cutoffs. They do not control the negative spectral norms in (15). The factorization (6) does not replace them with the quadratic primitive because it contains the center part of the charge.

## Sharp compact-source criterion

The sufficient condition (15) can be sharpened to finitely many trace moments. This section applies the actual spectral theorem of $H$ to the specified compact source; it is not a replacement of $F$ by $L$ in the parent equation.

Let $g\in L^2(\mathbb R^9_C;\mathcal H)$ be supported in $|C|\le a$, and consider its response $b=(H+K_C)^{-1}g$. Restrict first to $P_*=\mathbf1_{(0,\lambda_*]}(H)$ for any fixed $\lambda_*>0$. The uniformly massive complement has every exterior center moment, so only this low-energy restriction matters. The zero-child component is kept separate as in (8).

For a normalized scalar spherical harmonic $Y_{\ell m}$, define the regular massive harmonic by its convergent series

$$
p_{\ell m,\lambda}(C)
=r^\ell Y_{\ell m}(\omega)
\sum_{j=0}^\infty
\frac{\lambda^jr^{2j}}
{2^jj!(\ell+9/2)_j}.
\tag{17}
$$

It solves $(\lambda-\Delta_C/2)p_{\ell m,\lambda}=0$. The corresponding bounded low-energy moment vector is

$$
\begin{aligned}
m_{\ell m,j}&=\int r^{\ell+2j}\overline{Y_{\ell m}(\omega)}\,P_*g(C)\,dC,\\
M_{\ell m}&=\sum_{j=0}^\infty
\frac{H^jm_{\ell m,j}}{2^jj!(\ell+9/2)_j}.
\end{aligned}
\tag{18}
$$

The series converges in the child Hilbert space because $H$ is bounded on $P_*$ and the source is compact in $C$. For a vector $v$, write $\mu_v(E)=\|\mathbf1_E(H)v\|^2$.

For any center moment exponent $q>5$, the exact exterior criterion is

$$
\boxed{
\begin{array}{ll}
\displaystyle\int_{(0,\lambda_*]}
\lambda^{(5+2\ell-q)/2}\,d\mu_{M_{\ell m}}(\lambda)<\infty,
&5+2\ell<q,\\[2mm]
\displaystyle\int_{(0,\lambda_*]}
\log(2+\lambda^{-1})\,d\mu_{M_{\ell m}}(\lambda)<\infty,
&5+2\ell=q.
\end{array}
}
\tag{19}
$$

These finitely many conditions are equivalent to $\int_{|C|>2a}|C|^q\|P_*b(C)\|^2dC<\infty$. Higher angular degrees impose no additional condition. If a zero-energy component is included, its listed moments must vanish as well.

For completeness, the radial derivation fixes the criterion. Outside the source, the $\ell m$ spectral component is

$$
b_{\ell m,\lambda}(r)
=\frac{2}{2\ell+7}
r^{-\ell-7}k_\ell(\sqrt{2\lambda}\,r)
M_{\ell m}(\lambda),
\tag{20}
$$

where $k_\ell(0)=1$ and the decaying modified-Bessel solution $k_\ell$ has exponential large-argument decay. The Wronskian of the regular radial factor in (17) and the unnormalized decaying radial factor $r^{-\ell-7}k_\ell(\sqrt{2\lambda}\,r)$, before multiplication by $2/(2\ell+7)$ or $M_{\ell m}$, is $-(2\ell+7)r^{-8}$. The weighted radial integral is, up to a fixed constant,

$$
\int_{2a}^\infty
r^{q-2\ell-6}|k_\ell(\sqrt{2\lambda}\,r)|^2\,dr.
\tag{21}
$$

Changing variables to $t=\sqrt{2\lambda}\,r$ gives the power in (19) when $q>5+2\ell$, a logarithm at equality, and a bounded limit below it. The spectral theorem proves the stated equivalence. For the higher angular degrees, the positive radial Green kernel with $\lambda\ge0$ is bounded by its massless one; Cauchy--Schwarz in the compact source region gives an additional $(a/r)^\ell$ factor. On $r>2a$ this is geometrically summable over degrees, with the source's angular $L^2$ norm. Thus the criterion is genuinely finite, rather than a hidden uniform condition on infinitely many harmonics.

At the two endpoints relevant here, (19) reduces to the following table. Every vector is restricted to $P_*$.

| Moment vector | Spectral weight for $q=11$ | Spectral weight for $q=13$ |
| --- | --- | --- |
| $m_{00,0}+\frac H9m_{00,1}$ | $\lambda^{-3}$ | $\lambda^{-4}$ |
| $m_{1m,0}$ for $q=11$; $m_{1m,0}+\frac H{11}m_{1m,1}$ for $q=13$ | $\lambda^{-2}$ | $\lambda^{-3}$ |
| $m_{2m,0}$ | $\lambda^{-1}$ | $\lambda^{-2}$ |
| $m_{3m,0}$ | $\log(2+\lambda^{-1})$ | $\lambda^{-1}$ |
| $m_{4m,0}$ | No condition | $\log(2+\lambda^{-1})$ |

The omitted Taylor terms in (18) carry enough additional powers of the bounded low-energy $H$ to have the required inverse-weight norm automatically. For example the monopole remainder is $H^2$ times a bounded vector, which is harmless for both inverse third and inverse fourth moments. This explains why the corrected monopole, rather than the ordinary monopole alone, appears in the table.

## Actual boundary trace moment

For a sharp inner cutoff $\mathbf1_{\{r>R_0\}}$, the compact distributional source $[K_C,\mathbf1_{\{r>R_0\}}]h$ has the moment

$$
\boxed{
M_{\ell m}(\lambda)
=\frac12\int_{r=R_0}
\left(h\,\partial_r p_{\ell m,\lambda}^*
-p_{\ell m,\lambda}^*\partial_rh\right)dS.
}
\tag{22}
$$

This is an actual child-spectral boundary Wronskian. For a smooth radial transition $\eta$, the exact expression is the weighted collar integral $\int\eta'(r)W_{\ell m,\lambda}(r)\,dr$, where $W$ is the right side of (22) on the radius-$r$ sphere. It equals one fixed boundary trace only when the corresponding equation is homogeneous through the collar. In general $W'(r)=\int_{|C|=r}p_{\ell m,\lambda}^*(H+K_C)h\,dS$, so the actual bulk correction must be retained.

Equations (19) and (22) specify the missing physical trace estimate for the compact contribution in (14). They do not assert that its response is the entire child-orthogonal part of the parent. Equation (13) still has the full $Vh$, the actual collar functional and the moving child-tube source.

Testing only an ordinary boundary monopole would give a false necessity claim. If $g=(H+K_C)f$ with compact smooth $f$, then its response is compact and all adjusted moments (18) vanish by integration by parts, although an ordinary monopole can fail the proposed inverse spectral bound. Cancellations must therefore be tested on the complete adjusted source, not inferred from one coefficient in isolation.

## Moving child-tube source

There is an additional source before a full-child spectral argument can be applied globally. On a physical binary chart set

$$
\chi_R(c,U)=\chi\!\left(\frac{|U|}{\delta_N|c|}\right)
\tag{23}
$$

and localize the center to $|c|\asymp R$ with a larger physical tube available. Write $\Psi_{N,R}=\zeta_R(c)\Psi_N$ for this center localization; its own center-cutoff commutator is separate from the child-tube commutator below. The scalar child cutoff is gauge invariant. Let $\nabla_{\rm nat}$ denote its native parent gradient, including the reconstructed slice metric. The accepted physical charge symbol gives the exact identity

$$
\boxed{
\|[\mathcal Q_\alpha,\chi_R]\Psi_{N,R}\|^2
=\frac12\int |\nabla_{\rm nat}\chi_R|^2|\Psi_{N,R}|^2.
}
\tag{24}
$$

On the transition collar, $|\nabla_{\rm nat}\chi_R|\le C_N/R$; on any subcollar where $|\chi'|$ is bounded below, it is at least $c_N/R$. The lower bound follows already from the direct child-gradient component of the exact kinetic symbol. The reconstructed part is an additional nonnegative square, and the fixed tube bounds the upper comparison.

Define the weighted actual collar mass

$$
m_R^\chi=\int R^2|\nabla_{\rm nat}\chi_R|^2|\Psi_{N,R}|^2.
\tag{25}
$$

Then the norm in (24) is exactly $(2R^2)^{-1}m_R^\chi$. Before any additional projection cancellation, obtaining a full-source norm $o(R^{-1-s})\sqrt{M_R}$ by this route would require

$$
\boxed{m_R^\chi=o(R^{-2s}M_R).}
\tag{26}
$$

The selected child-zero tests in the finite parametrix had precisely an extra child-tail estimate. The actual parent cutoff in (24) has no such factor merely from $H_N\Psi_N=0$ and the parent position moments below five. Those moments only give $\sum_RR^{p_0}m_R^\chi<\infty$ for $p_0<5$, up to fixed shell enlargement.

For example, pairing the raw charge source against a quadratic-amplitude test derivative has the norm budget $C R^{9/2}\sqrt{m_R^\chi}$. A sufficient dyadic summability input for this budget is a collar position moment strictly greater than nine, or a comparably strong proved cancellation after the relevant projections. The existing parent moment range does not supply it. This is a requirement of the displayed norm method, not a proof that an actual projected boundary functional cannot cancel.

The collar $|U|\asymp\delta_N|c|$ is also where other child/cluster decompositions become relevant. Its source is noncompact in the center variable. The compact inner-boundary theorem cannot be applied to it without an additional noncompact-source budget, and the eleventh/thirteenth response estimates for the identified quadratic bulk column do not provide that budget.

## Remaining closure

The actual equation now separates three tasks: the already identified quadratic-primitive bulk response, the compact inner-boundary trace quantities (19)--(22), and the noncompact child-tube source (24). The full effective-charge factorization (6) preserves all sixteen parent equations, but its center derivative prevents replacing it by a positive child-energy power without further work.

A useful next interface is to derive uniform low-energy relations among the first few adjusted boundary moments from those sixteen equations, with the actual Schur and moving-tube defects on the right. The injective free raising maps at angular degrees zero and one suggest controlling the monopole through $H$ and the dipole through $H^{1/2}$; establishing such a bound for the actual defect is distinct from proving it for a homogeneous slow model. No homogeneous-model estimate is substituted for (13) here.

The new spectral powers of the quadratic primitive remain useful, but they do not erase these boundary terms. Neither an arbitrary boundary-spectrum claim nor a nonvanishing theorem is warranted by the present result. Rank-uniform observation and the original finite-mass positive point-spectrum question remain open.

## Provenance

The unit entry was reread in full for this batch. The forum is closed, there is no partner, and no other unit or `AGENTS2.md` was read. The Markdown style skill remains in use. The boundary helper derived the exact Schur current and full-charge factorization, and the sharp compact-source spectral criterion. This note combines them with the actual retained zero-child cutoff identity and the native moving-tube norm identity. The previously published one-derivative interface, strong channel asymptotic and quadratic-primitive theorem are used unchanged.

The equation-tag, display-delimiter, local-link/anchor, whitespace and control-character checks passed. The regular massive-harmonic series recurrence, including the $1/9$ and $1/11$ coefficients, was checked with exact rational arithmetic through `uv`. These are reproduction and documentation checks, not an independent proof audit. This is new exploration, pending independent review. Only this new note belongs to this route; no old note, shared metadata or commit was changed.
