# Cayley adaptive gauge

A fixed smooth spectral unitary removes the growing passive mean-color coefficient in the actual family of [adaptive charged derivative obstruction](adaptive-charged-derivative-obstruction.md) and its [irreducible expander extension](adaptive-expander-derivative-obstruction.md). The unitary is defined on every positive compressed precision, preserves the Gaussian vacuum exactly, and preserves the established static oscillator and quartic estimates. The derivative estimate proved here is for the single direction used in those obstructions. It does not bound all corner directions on the entire radial core.

The final section gives a necessary limitation: any fixed scalar Cayley anchor fails on a rescaled expander family with a different low frequency. Thus this construction resolves the specified counterexample direction but does not supply a uniform gauge on the radial core.

**Review status:** all thirty-two equations passed [independent review](cayley-adaptive-gauge-review.md). The [full matrix check](check-cayley-adaptive-gauge.py) passed thirty matched- and mismatched-anchor cases. The [entry](../ENTRY.md), [problem](../input/problem.md), [normal frame](normal-screen-frame.md), [adaptive vacuum](adaptive-normal-vacuum.md), [quadratic generator](adaptive-quadratic-generator.md), and the complete charged obstruction were read.

## Global unitary

Let \(V\) be the actual normal-frame isometry, let \(\alpha=V^*dV\), and let \(F>0\) be the compressed quadratic operator. Write \(B=F^{1/4}\), so the Gaussian precision is \(B^2\). Fix \(y>0\), and define

\[
O_y(B)=i(B-iy1)(B+iy1)^{-1},
\qquad
\widetilde B=O_y(B)B.
\tag{1}
\]

The map (1) is smooth on the entire positive cone. It is unitary in its first factor, commutes with \(B\), and obeys

\[
\widetilde B^*\widetilde B=B^2,\qquad
O_y(UBU^*)=UO_y(B)U^*.
\tag{2}
\]

In particular it is equivariant for the actual residual corner group. The coordinate dilation \(U_C\psi(z)=|\det_{\mathbb C}C|\psi(Cz)\) gives the same normalized vacuum for \(C=B\) and \(C=\widetilde B\). Both maps are exact unitary isometries on the normal coordinate space.

The static oscillator estimate is unchanged even before flavor averaging. Indeed \(U_{\widetilde B}=U_BU_{O_y(B)}\), and the passive unitary \(U_{O_y(B)}\) commutes with the oscillator with one-particle frequency \(B^2\). The static quartic bound in [normal-screen.md](normal-screen.md#contraction-and-static-squeeze) also applies: the physical coordinate map becomes \(VB^{-1}O_y(B)^*\), whose operator norm is the same as that of \(VB^{-1}\). That proof allows any such contraction after the original common flavor average.

## Actual connection

In the \(V\)-frame, the normal covariant derivative on wavefunctions is \(d-\mathsf D(\alpha)\). For an arbitrary invertible \(C\), its exact pulled-back coefficient is

\[
U_C^*\nabla U_C
=d+\mathsf D(M_C),\qquad
M_C=(dC)C^{-1}-C\alpha C^{-1}
=(\nabla C)C^{-1}-\alpha,
\quad
\nabla C=dC+[\alpha,C].
\tag{3}
\]

The coordinate generator \(\mathsf D\) has the convention in the quadratic-generator source. For \(C=OB\), with \(O\) unitary,

\[
M_{OB}=(dO)O^*+OM_BO^*.
\tag{4}
\]

Thus its Hermitian part is conjugated by \(O\); its skew part also contains the derivative of \(O\). The latter cannot be discarded when changing the input unitary. In covariant notation, the corresponding statement is

\[
M_{\widetilde B}=J_{\widetilde B}-\alpha,
\qquad
J_{\widetilde B}=(\nabla\widetilde B)\widetilde B^{-1}.
\tag{5}
\]

The normal connection remains the unamplified term \(-\alpha\) in (5).

For later use, suppose \(F\) is diagonal at a point, with eigenvalues \(b_i^4\), and an off-diagonal variation has the form \((\nabla F)_{ij}=(b_j^4-b_i^4)H_{ij}\), with \(H^*=-H\). Write \(O_y(b_i)=e^{i\theta_i}\), and set

\[
c_{ij}=\frac12\left(\frac{b_i}{b_j}+\frac{b_j}{b_i}\right),
\qquad
s_{ij}=\frac12\left(\frac{b_i}{b_j}-\frac{b_j}{b_i}\right).
\]

Functional calculus and the product rule give

\[
\begin{aligned}
(J_{\widetilde B})_{ij}
&=\left(1-\frac{b_i}{b_j}e^{i(\theta_i-\theta_j)}\right)H_{ij},\\
(\operatorname{skew}J_{\widetilde B})_{ij}
&=\left(1-c_{ij}e^{i(\theta_i-\theta_j)}\right)H_{ij},\\
(\operatorname{Herm}J_{\widetilde B})_{ij}
&=-s_{ij}e^{i(\theta_i-\theta_j)}H_{ij}.
\end{aligned}
\tag{6}
\]

For a general smooth unitary-equivariant spectral map, the same identities hold on any pure off-diagonal spectral variation, with its corresponding phases. Equation (6) includes the differentiated unitary in (4).

## Actual radial family

Use the charged-obstruction family with \(B_{\rm spectator}=0\), even \(n\ge6\), arbitrary \(q\ge1\), and \(R\ge2\). The first four colors are

\[
A_1=\operatorname{diag}(R,0,-2R,R),\qquad
A_2=E_{12}+E_{21},\qquad
A_3=E_{23}+E_{32};
\tag{7}
\]

append balanced \(+1,-1\) entries to \(A_1\), and set the other spatial matrices to zero. Take \(\omega=\kappa=1\) in \(p=1+\sum_I A_I^2\), use the actual compression \(F=V^*(1_9\otimes p\otimes1_q)V\), and differentiate only in the unit direction

\[
\partial A_9=H_0=\frac1{\sqrt2}\operatorname{diag}(1,-1,0,\ldots,0).
\tag{8}
\]

Then \(G=L^*L\ge1\), \(\sum_I\operatorname{Tr}A_I^2=6R^2+n\), and \(\partial p=0\). Fix once and for all

\[
y=3^{1/4}
\tag{9}
\]

in the globally defined map (1). No value or derivative of the unitary is chosen separately at the point.

The exact Kato frame at \(A_9=0\) is \(V=[1-UU^*;-iU^*]\), where \(U=L_8G^{-1/2}\). For each spectator color, put

\[
u=\frac{e_{2,1}+e_{3,3}}{\sqrt2},
\qquad
v=\frac{e_{2,1}-e_{3,3}}{\sqrt2},
\qquad
f=\frac{5R^2+4}{2},
\qquad x=f^{1/4}.
\tag{10}
\]

The actual compression and covariant derivative satisfy

\[
Fu=3u,\qquad Fv=fv,\qquad
(\nabla F)_{vu}=\frac{3iR^2}{4}.
\tag{11}
\]

The associated spectral-orbit coefficient is \(H_{vu}=ih_R\), with \(h_R=3R^2/[4(3-f)]\), a bounded real number. Put \(c=(x/y+y/x)/2\) and \(s=(x/y-y/x)/2\). The fixed Cayley function has the exact values

\[
O_y(y)=1,\qquad
O_y(x)=\frac1c+i\frac sc,\qquad
1-cO_y(x)=-is.
\tag{12}
\]

By (6), the passive coefficient on the \((v,u)\) plane is consequently real antisymmetric:

\[
(\operatorname{skew}J_{\widetilde B})_{vu}
=h_Rs,\qquad
(\operatorname{skew}J_{\widetilde B})_{uv}
=-h_Rs.
\tag{13}
\]

The real orthogonal change from \((v,u)\) to \((e_{2,1},e_{3,3})\) preserves real antisymmetry. Its diagonal entries therefore vanish, and its two off-diagonal entries have distinct spatial flavors. The entire normalized flavor partial trace of (13) is zero, for every \(R\) and every \(q\). This removes the growing passive color phase of the positive-quarter-power choice exactly.

## Remaining coefficient

The complete derivative \(\nabla F\) in (8) has only one additional two-plane contribution for each spectator color. With

\[
\begin{gathered}
u_1=\frac{R e_{1,1}+e_{2,2}}{\sqrt{R^2+1}},
\qquad
v_1=\frac{e_{1,1}-R e_{2,2}}{\sqrt{R^2+1}},\\
f_1=\frac{4R^2+2}{R^2+1},
\qquad p_1=R^2+2,\qquad
d_1=\frac{R(R^2-1)}{\sqrt2(R^2+1)^{3/2}},
\end{gathered}
\tag{14}
\]

its eigenvalues are \(f_1,p_1\), and \((\nabla F)_{v_1u_1}=id_1\). The two planes are orthogonal, and all other matrix elements of \(\nabla F\) vanish. This follows directly from the exact extrinsic formula and the support of \(H_0\) on the first two orbit columns.

For this plane, \(d_1/(p_1-f_1)=1/[\sqrt2R\sqrt{R^2+1}]\), so its absolute value is at most \(CR^{-2}\), and its \(c_{ij},|s_{ij}|\) are at most \(C\sqrt R\). Equation (6) bounds its complete covariant logarithmic coefficient by \(CR^{-3/2}\). Only its imaginary symmetric off-diagonal part can contribute to a diagonal after the real change of basis in (14); that contribution has the additional factor \(2R/(R^2+1)\). Thus

\[
\left\|\frac1{8q}\operatorname{Tr}_{\rm flavor}
\operatorname{skew}J_{\widetilde B}\right\|_{\rm HS}
\le CR^{-5/2}.
\tag{15}
\]

There are \(q\) identical spectator copies, canceled by the normalization \(8q\).

The actual Kato connection satisfies both directional bounds

\[
\|\alpha(H_0)\|\le12\pi,\qquad
\|\alpha(H_0)\|_{\rm HS}\le12\pi\sqrt q.
\tag{16}
\]

Normalized partial trace from flavor dimension \(r=8q\) has Hilbert–Schmidt norm \(r^{-1/2}\). Therefore, with

\[
S=\operatorname{Herm}M_{\widetilde B}(H_0),\qquad
K=\operatorname{skew}M_{\widetilde B}(H_0),\qquad
\overline K=\frac1r\operatorname{Tr}_{\rm flavor}K,
\]

equations (5), (15), and (16) give

\[
\boxed{\ \|\overline K\|_{\rm HS}^2\le C.\ }
\tag{17}
\]

The constant is independent of \(n,q,R\). The complete coefficient still has large off-flavor entries, but the estimates needed for those entries are weaker:

\[
\boxed{\quad
\|M_{\widetilde B}(H_0)\|^2\le CR,
\qquad
D:=\operatorname{Tr}S^2\le CqR.
\quad}
\tag{18}
\]

For the first bound, (6) gives \(C\sqrt R\) on the first plane and \(CR^{-3/2}\) on the second; use (16) for the unamplified connection. For the second, the Hermitian part in (4) is unitarily conjugate to that for the original positive squeeze. Its first-plane entries have size \(C\sqrt R\), its second-plane entries have size \(CR^{-3/2}\), and there are \(q\) identical copies. In particular the vacuum trace is exactly unchanged by the unitary, not merely bounded anew.

## Original harmonic carrier

Let the original positive and negative Schur sectors have total bosonic degree \(L\) and Casimir sum \(C_{\rm b}=c_\alpha+c_\beta\). Use the clipped carrier before dilation. Its disjoint input flavor sets give

\[
\sum_{f=1}^r a_{if}b_{jf}\psi=0
\qquad\text{for every }i,j,
\tag{19}
\]

also after a common coordinate flavor rotation, for mixtures, and with external entanglement. Thus every mean-color pair annihilator vanishes on the original carrier. No such claim is made for the squeezed output.

The [harmonic generator estimate](harmonic-adaptive-generator.md), applied to (17)–(18), gives, for \(r=8q\le n/4\),

\[
\boxed{\quad
\mathbb E_{\rm flavor}
\left\|\nabla_{H_0}\big(U_{\widetilde B}\psi\big)\right\|^2
\le C\left[qR+
\left(1+\frac Rq\right)C_{\rm b}\right]\|\psi\|^2.
\quad}
\tag{20}
\]

Here the input vector is held fixed in the original Kato-frame coordinates when taking the displayed derivative. The full clipped carrier has \(C_{\rm b}\le C_\lambda\), so \(C_\lambda\) may replace it. The proof uses the row and column coefficient bound \(a=CR\), passive mean bound \(b_K=C\), and exact vacuum trace \(D\le CqR\). It needs no bound on the Hermitian mean-color matrix. The latter can indeed become large under (1); its pair annihilator vanishes by (19), and its creation commutator costs only the vacuum trace and a term linear in occupation.

The inequality is uniform on the complete stated input carrier, including arbitrary correlations with a corner state. For a varying input section, the ordinary product rule and the squared triangle inequality add its own derivative form. No cancellation with that input derivative is assumed in (20).

## Rank consequence and scope

Fix rational \(0<\zeta\le1/64\), and take admissible even ranks for which \(q=\zeta n\) is an integer, exactly as in the charged obstruction:

\[
q=\zeta n,\qquad R=\sqrt n,\qquad
\ell=\lfloor\zeta^2n^{3/2}\rfloor,\qquad
C_\lambda=2(\ell+8q)^2+2(n-1)(\ell+8q),
\quad 0<\zeta\le1/64.
\tag{21}
\]

Here \(M=n+q\), \(8q\le n/4\), the radial core is \(7n\), and \(C_\lambda/n^3\to2\zeta^4\). Equation (20) and the actual corner kinetic coefficient imply

\[
\boxed{\quad
\limsup_{n\to\infty}
\frac1{2Mn^2}\,
\mathbb E_{\rm flavor}
\left\|\nabla_{H_0}\big(U_{\widetilde B}\psi\big)\right\|^2
\le C\zeta^4
\quad}
\tag{22}
\]

for every unit vector in that original clipped carrier. Thus the rank divergence established for the positive-quarter-power squeeze in this direction does not survive the globally defined covariance-preserving unitary (1).

## Expander spectator

The same fixed Cayley map also removes the growing passive mean in the [expander obstruction](adaptive-expander-derivative-obstruction.md). Fix its spectator parameter \(d=2\varepsilon^2>0\), use its bounded Hermitian tuple in spatial directions \(4,\ldots,7\), and retain its exact scalar-center trace compensation. That source proves \(G\ge1+d\), a spectator adjoint gap bounded below independently of rank, and the same retained radial core. Only the derivative in (8) is considered here.

Use the source's mutually orthogonal isometries \(u,v,w:\mathbb C^q\to W^{\oplus8}\), and put \(s_0=\sqrt{d+2}\). In these coordinates the complete main invariant block is

\[
F\big|_{(v,w,u)}=
\operatorname{diag}(F_h,3)\otimes1_q,\qquad
(\nabla F)_{hu}
=-\frac i{\sqrt d\,s_0}(F_h-3)e_2\otimes1_q,
\qquad
F_h=F_h^{\mathsf T}>0,\quad e_2=(0,1)^{\mathsf T}.
\tag{23}
\]

The exact real matrix \(F_h\) is given in that source's equation (9); \(R^{-2}F_h\) tends to a positive matrix depending only on \(d\). Diagonalize it by a real orthogonal matrix, and put \(Q=F_h^{1/4}\). Its spectral-orbit coefficient in (6) is \(i e_2/(\sqrt d\,s_0)\), transformed by that same real orthogonal matrix. Apply (12) to each eigenvalue of \(Q\), using the unchanged low fourth root \(y=3^{1/4}\). Recombining gives

\[
(\operatorname{skew}J_{\widetilde B})_{hu}
=\frac1{\sqrt d\,s_0}\,
\frac12\left(\frac Qy-yQ^{-1}\right)e_2\otimes1_q.
\tag{24}
\]

This is a real two-vector tensored with the identity. The \(hh\) and \(uu\) derivative blocks vanish, so the whole main passive coefficient is a real linear combination of \(vu^*-uv^*\) and \(wu^*-uw^*\).

Their full normalized flavor traces vanish, not only the difference of two color diagonals. To verify this with the actual noncommuting spectator entries, write the source's isometries as

\[
a=\frac{e_{2,1}+e_{3,3}}{\sqrt2}\otimes1_q,\quad
v=\frac{e_{2,1}-e_{3,3}}{\sqrt2}\otimes1_q,\quad
b=\beta/\sqrt d,\quad
u=\frac{\sqrt2a+\sqrt d\,b}{s_0},\quad
w=\frac{\sqrt d\,a-\sqrt2b}{s_0}.
\tag{25}
\]

The isometry \(b\) has retained color \(2\) and only spatial flavors \(4,\ldots,7\), while \(a,v\) have only spatial flavors \(2,3\). Thus the partial traces of \(vb^*,bv^*,ab^*,ba^*\) are zero. The partial trace of \(va^*\) is real diagonal, so it equals that of its adjoint. These facts prove \(\operatorname{Tr}_{\rm flavor}(vu^*-uv^*)=0\). Also \(wu^*-uw^*=ab^*-ba^*\), proving its vanishing trace. No commutativity or reality assumption on the spectator matrices is used.

The first orbit column is the remaining two-plane contribution described in the expander source's equation (15). Its large and bounded fourth roots have ratio \(O_d(\sqrt R)\), while its spectral-orbit coefficient is \(O_d(R^{-2})\). The additional factor in its diagonal flavor trace is \(2\sqrt{R^2+d}/(R^2+d+1)=O_d(R^{-1})\). The argument for (15) therefore gives the same \(O_d(R^{-5/2})\) passive mean remainder. The full derivative has no other support. Consequently

\[
\boxed{\quad
b_K\le C_d,\qquad a\le C_dR,\qquad D\le C_dqR,
\qquad
\mathbb E_{\rm flavor}
\|\nabla_{H_0}(U_{\widetilde B}\psi)\|^2
\le C_d\left[qR+\left(1+\frac Rq\right)C_\lambda\right]\|\psi\|^2.
\quad}
\tag{26}
\]

The normal connection bounds improve when \(G\ge1+d\), so no new dependence on rank enters through \(\alpha\). Equations (21)–(22) now hold for this expander family with \(C\) replaced by \(C_d\). In particular the covariance-preserving gauge removes the specified direction's rank divergence even with both gaps fixed and positive.

## Fixed anchor limitation

Fix any scalar anchor \(y>0\). Keep the expander spectator above, and replace the two off-diagonal corner matrices in (7) by \(\sigma(E_{12}+E_{21})\) and \(\sigma(E_{23}+E_{32})\), with fixed \(\sigma>0\). Keep the same derivative (8). Put

\[
m_\sigma=1+2\sigma^2,\qquad z_\sigma=m_\sigma^{1/4},\qquad
s_\sigma=\sqrt{d+2\sigma^2},\qquad
f_\sigma=\frac{5R^2+2\sigma^2+2}{2},\qquad
F_{h,\sigma}=
\begin{pmatrix}
f_\sigma&-3R^2\sqrt d/(2s_\sigma)\\
-3R^2\sqrt d/(2s_\sigma)&
(d f_\sigma+2\sigma^2m_\sigma)/s_\sigma^2
\end{pmatrix}.
\tag{27}
\]

To derive the actual block, replace \(u,w\) in (25) by
\(u=(\sqrt2\sigma a+\sqrt d\,b)/s_\sigma\) and
\(w=(\sqrt d\,a-\sqrt2\sigma b)/s_\sigma\).
The second orbit column is \(s_\sigma u\). The compression is exactly
\(\operatorname{diag}(F_{h,\sigma},m_\sigma)\otimes1_q\), and the same extrinsic differentiation gives

\[
(\nabla F)_{hu}
=-\frac{i\sigma}{\sqrt d\,s_\sigma}
(F_{h,\sigma}-m_\sigma)e_2\otimes1_q,\qquad
R^{-2}F_{h,\sigma}\longrightarrow
C_{d,\sigma}=
\begin{pmatrix}
5/2&-3\sqrt d/(2s_\sigma)\\
-3\sqrt d/(2s_\sigma)&5d/(2s_\sigma^2)
\end{pmatrix},
\qquad
\det C_{d,\sigma}=\frac{4d}{s_\sigma^2}>0.
\tag{28}
\]

In particular its spectral-orbit coefficient is \(i\sigma e_2/(\sqrt d\,s_\sigma)\), and its two high fourth roots grow as \(\sqrt R\). The Cayley function has the exact scalar identity

\[
1-\frac12\left(\frac{x}{z}+\frac z x\right)
\operatorname{Re}\bigl(O_y(x)\overline{O_y(z)}\bigr)
=
\left[1-\frac12\left(\frac{x}{z}+\frac z x\right)\right]
\eta_y(x)\eta_y(z),
\qquad
\eta_y(x)=\frac{x^2-y^2}{x^2+y^2}.
\tag{29}
\]

This follows by inserting \(O_y(x)=2xy/(x^2+y^2)+i(x^2-y^2)/(x^2+y^2)\) and simplifying. Equation (29), applied to the real spectral decomposition of \(Q_\sigma=F_{h,\sigma}^{1/4}\), shows that the imaginary symmetric high-low passive coefficient is its original positive-squeeze coefficient multiplied by \(\eta_y(Q_\sigma)\eta_y(z_\sigma)\). Since \(\eta_y(Q_\sigma)\to1_2\), its growing coefficient survives whenever \(y\ne z_\sigma\).

Here is the precise flavor-mean asymptotic. Write \(\mu_{d,\sigma,y}(R)\) for \(1/i\) times the difference of color \(1\) and color \(3\) in the normalized flavor trace of \(\operatorname{skew}J_{\widetilde B}\). Real antisymmetric terms have zero flavor trace by the support calculation above. The imaginary symmetric high-low coefficient has the additional color-difference factor \(2\sqrt2\sigma/s_\sigma\). Hence

\[
\frac{\mu_{d,\sigma,y}(R)}{\sqrt R}
\longrightarrow
\gamma_{d,\sigma}\eta_y(z_\sigma),\qquad
\gamma_{d,\sigma}
=\frac{\sqrt2\sigma}{4s_\sigma}\kappa_{d,\sigma}>0,\qquad
\kappa_{d,\sigma}
=-\frac{\sigma(C_{d,\sigma}^{1/4})_{12}}
{2z_\sigma\sqrt d\,s_\sigma}>0.
\tag{30}
\]

Strict positivity follows from the negative off-diagonal entry of the positive matrix \(C_{d,\sigma}\) and the positive divided difference of \(x^{1/4}\). The first orbit column again contributes only \(O_{d,\sigma}(R^{-5/2})\). Explicitly, put \(t=\sqrt{R^2+d}\), \(g=R^2+d+\sigma^2\), and \(p_1=R^2+\sigma^2+1\). Its bounded compression eigenvalue is \((\sigma^2p_1+t^2m_\sigma)/g\), and its spectral-orbit coefficient is \(\sigma/(\sqrt2t\sqrt g)=O_{d,\sigma}(R^{-2})\). Its diagonal flavor factor is \(2\sigma t/g=O_{d,\sigma}(R^{-1})\). Formula (6) proves the stated remainder, including by continuity at an incidental eigenvalue coincidence. The derivative has no other support.

All hypotheses relevant to the obstruction remain uniformly controlled:

\[
G\ge \min(1+d,2\sigma^2+d)1,\qquad
\Gamma_{B^0}\ge2d(1-\rho),\qquad
\sum_I\operatorname{Tr}A_I^2=6R^2+n-4+4\sigma^2.
\tag{31}
\]

The physical trace compensation is unchanged. In particular \(R=\sqrt n\) remains a fixed radial core, up to the displayed constant independent of rank.

Take the same original condensate carrier and ranks as in (21). Pair terms have zero expectation on its fixed bidegree. Its averaged passive expectation is \(-i\ell\mu_{d,\sigma,y}(R)\); the unamplified connection changes its absolute value by at most \(2\ell\|\alpha\|\), with \(\|\alpha\|\) bounded at the gap (31). Cauchy and Jensen, followed by (30), therefore prove

\[
\boxed{\quad
\liminf_{n\to\infty}
\frac1{\sqrt n}\frac1{2Mn^2}
\mathbb E_{\rm flavor}
\left\|\nabla_{H_0}\big(U_{\widetilde B}\psi_{\ell,g}\big)\right\|^2
\ge
\frac{\gamma_{d,\sigma}^2\eta_y(z_\sigma)^2\zeta^4}
{2(1+\zeta)}.
\quad}
\tag{32}
\]

The expectation here denotes the same common flavor average as in the obstruction source. The right side is strictly positive if \(y\ne z_\sigma\). For every fixed scalar anchor \(y\), one can choose \(\sigma\in\{1,2\}\) with that inequality. Both choices have cross gap at least \(1+d\), the same spectator adjoint gap, and corner radius squared at most \(9n\) for \(R=\sqrt n\), \(n\ge6\). Thus no single fixed-anchor member of (1) supplies a rank-uniform derivative estimate even with these common core and gap constants. This is an actual derivative obstruction for this gauge class, not merely a curvature or coefficient nonvanishing argument.

## Scope

Equation (1) is a global construction, but (20) and (26) are derivative estimates only on the explicit families and direction above. Equation (32) rules out promoting a fixed scalar anchor to a uniform solution. It does not rule out a different spectral phase, an adaptive anchor, a unitary mixing additional flavors, or an input connection with controlled nonzero remainder. No summed estimate for all corner variations follows here. A successful recovery theorem still needs one gauge with adequate summed derivative, support, and full physical form bounds on the whole required base region.
