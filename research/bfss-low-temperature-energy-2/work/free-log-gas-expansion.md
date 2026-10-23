# Free log-gas expansion

The full second physical interaction coefficient has a full-sequence planar limit at every fixed oscillator inverse temperature in the proved low-occupation range:

\[
\boxed{
\mathfrak b_2(\tau)
:=\lim_{N\to\infty}\frac{b_{2,N}(\tau)}{N^2}
\quad\text{exists and is finite},
\qquad \log32\le\tau<\infty.
}
\tag{1}
\]

The argument verifies the hypotheses of the analytic mean-field log-gas expansion after resolving the center constraint and the moving semicircle boundary. It then applies the normalized correlator expansion to the finitely many raw Wick terms of this coefficient. The existing connected \(O(N^2)\) bound removes their possible larger Laurent powers. No interacting expansion to all orders, common coupling domain, or nonzero-coupling remainder is inferred.

The [entry](../ENTRY.md) was read in full. The primary theorem used is [Borot–Guionnet–Kozlowski, *Large-N asymptotic expansion for mean field models with Coulomb gas interaction*, arXiv:1312.6664v2](https://arxiv.org/abs/1312.6664), abbreviated BGK below. The decisive expansion is their Lemma 6.3, together with the moment–cumulant relation for normalized resolvents. The local arguments below check their energy, analyticity, edge, and signed-measure stability conditions for this model. These deductions have not undergone independent review.

## Actual centered law

Let \(q_*=1/32\), \(0\le q\le q_*\), and define

\[
\begin{aligned}
D_q(u)&=1-2q\cos u+q^2,\\
J_q(u)&=
-2\log\frac{\sin(u/2)}{u/2}
-16\log\cos(u/2)+9\log D_q(u),
\qquad |u|<\pi.
\end{aligned}
\tag{2}
\]

The removable value at zero is understood. This \(J_q\) includes the full smooth part of the pair interaction; no quadratic part has been subtracted. The [free clustering calculation](free-angular-clustering.md#uniform-cluster-convexity) proves

\[
J_q''(u)\ge\kappa,\qquad
\kappa=\frac{420}{121},\qquad |u|<\pi.
\tag{3}
\]

Condition the actual free holonomy law \(\mu_{N,q}\) on the event \(\mathcal G_N\) that all angles fit in an open semicircle. Cut at the unique gap larger than \(\pi\), center the lifts, and forget their order. The resulting law on \(\sum_i x_i=0\), \(\max x_i-\min x_i<\pi\), is proportional to

\[
\prod_{i<j}|x_i-x_j|^2
\exp\left[-\sum_{i<j}J_q(x_i-x_j)\right].
\]

The omitted factor \(4^{-\binom N2}\) is constant. All physical raw observables transferred below depend only on differences, so the original common rotation is irrelevant.

The [first-coefficient limit](free-first-coefficient-limit.md#free-equilibrium-family) establishes the unique centered equilibrium measure \(\mu_q\), its evenness, and convergence of the conditional empirical measure to it. The same source establishes these facts uniformly over \(q\in[0,q_*]\). The [clustering theorem](free-angular-clustering.md) separately gives \(\mu_{N,q}(\mathcal G_N^c)\le Ce^{-cN}\), after absorbing its polynomial prefactor.

## Gaussian center and fixed box

There is a uniform support margin before applying any log-gas expansion. The conditional centered matrix law is \(\kappa N\)-strongly log-concave. For a unit vector \(v\), its evenness and Brascamp–Lieb therefore imply

\[
\mathbb E\exp(sN v^*Xv)
\le\exp\left(\frac{s^2N}{2\kappa}\right).
\tag{4}
\]

To turn this into an extreme-eigenvalue bound, average over a uniform complex unit vector. If \(p\) is its squared overlap with a top eigenvector, then \(\mathbb P(p\ge2/3)=3^{-(N-1)}\). Conditional Jensen and \(\operatorname{Tr}X=0\) give, for \(s,L>0\),

\[
\mathbb P(\lambda_{\max}\ge L)
\le\exp\left[
\frac{s^2N}{2\kappa}
+(N-1)\log3
-sNL\,\frac{2N-3}{3(N-1)}
\right].
\]

Take \(s=3\), \(L=4/3\), and use reflection symmetry. Since
\(c_0=8/3-\log3-9/(2\kappa)>0\), this proves

\[
\mathbb P\left(\max_i|x_i|>\frac43\mid\mathcal G_N\right)
\le Ce^{-c_0N}.
\tag{5}
\]

Together with empirical convergence, (5) implies
\(\operatorname{supp}\mu_q\subset[-4/3,4/3]\).

Now add an independent real center \(m\) with Gaussian density proportional to
\(\exp(-\varepsilon N^2m^2/2)\), where \(\varepsilon=\kappa\), and set \(\lambda_i=x_i+m\). Every difference observable is unchanged exactly. Up to a constant Jacobian, the augmented law on \(\mathbb R^N\) is

\[
\boxed{
\mathbf1_{\{\max\lambda_i-\min\lambda_i<\pi\}}
\prod_{i<j}|\lambda_i-\lambda_j|^2
\exp\left[
-\sum_{i<j}J_q(\lambda_i-\lambda_j)
-\frac{\varepsilon}{2}\left(\sum_i\lambda_i\right)^2
\right]\prod_i d\lambda_i.
}
\tag{6}
\]

The center factorizes before imposing an individual-coordinate box. Restrict (6) to \(B^N\), where \(B=[-3/2,3/2]\). Equations (5) and
\(\mathbb P(|m|>1/6)\le2e^{-\varepsilon N^2/72}\) show that this restriction removes probability \(O(e^{-cN})\). On \(B^N\), the span condition is automatic because \(3<\pi\). Thus the restricted measure has exactly BGK's product-domain form with \(\beta=2\), \(r=2\), and

\[
T_q(x,y)=-J_q(x-y)-\varepsilon xy.
\tag{7}
\]

Indeed, \(\frac12\sum_{i,j}T_q(\lambda_i,\lambda_j)\) differs from the exponent in (6) only by the scalar \(-NJ_q(0)/2\). The potential is holomorphic in a complex neighborhood of \(B^2\): the sine quotient, cosine, and \(D_q\) have no zeros near the real difference interval \([-3,3]\). The neighborhood can be chosen uniformly in \(q\le q_*\).

## Equilibrium and soft edge

The product-box energy is, up to a scalar independent of the measure,

\[
\mathcal E_{q,\varepsilon}(\nu)
=-\iint\log|x-y|\,d\nu(x)d\nu(y)
+\frac12\iint J_q(x-y)\,d\nu(x)d\nu(y)
+\frac{\varepsilon}{2}\left(\int x\,d\nu\right)^2.
\tag{8}
\]

For a probability measure on \(B\), centering preserves its span, puts it in the compact centered class used by the first-coefficient theorem, and removes the last term in (8). The centered energy has the unique minimizer \(\mu_q\), which lies in the interior of \(B\) by (5). Therefore \(\mu_q\) is also the unique minimizer of (8) over all probabilities on \(B\). This verifies the uniqueness condition without assuming that the added center is negligible.

Define the effective one-body potential
\[
V_{\mathrm{eff},q}(x)=\int J_q(x-y)\,d\mu_q(y).
\]
The center term has zero first variation at this even, mean-zero equilibrium. Thus \(\mu_q\) satisfies the ordinary logarithmic equilibrium equation with external potential \(V_{\mathrm{eff},q}\). This potential is analytic near \(B\), and \(V_{\mathrm{eff},q}''\ge\kappa\).

BGK Lemma 2.5 first gives a finite union of intervals with an analytic density factor. There are no hard edges because the support lies in the interior of \(B\). The support cannot have a gap: on a gap the effective variational potential
\[
\Phi_q(x)=V_{\mathrm{eff},q}(x)
-2\int\log|x-y|\,d\mu_q(y)
\]
has strictly positive second derivative, while its values at both gap endpoints equal the equilibrium constant. Strict convexity would put its interior values below that constant, contradicting the equilibrium inequality. Evenness therefore gives a single interval \(S_q=[-a_q,a_q]\).

Solving the one-cut Cauchy-transform equation, with the soft-edge condition and mass one, gives

\[
\boxed{
\rho_q(x)=\frac{\sqrt{a_q^2-x^2}}{2\pi^2}
\int_{-a_q}^{a_q}
\frac{V_{\mathrm{eff},q}'(x)-V_{\mathrm{eff},q}'(t)}
{x-t}\,
\frac{dt}{\sqrt{a_q^2-t^2}},
\qquad |x|<a_q.
}
\tag{9}
\]

The divided difference has its derivative value at \(t=x\). The factor \(1/(2\pi^2)\) corresponds to the equilibrium equation
\(2\,\mathrm{p.v.}\int\rho_q(t)/(x-t)\,dt=V_{\mathrm{eff},q}'(x)\); no extra factor comes from the original two-body energy.

Let \(L=\sup_{q\le q_*,\,|u|\le8/3}J_q''(u)<\infty\). Equations (3) and (9) show

\[
\boxed{
\frac{\kappa}{2\pi}\sqrt{a_q^2-x^2}
\le\rho_q(x)
\le\frac L{2\pi}\sqrt{a_q^2-x^2},
\qquad
\frac2{\sqrt L}\le a_q\le
\min\left\{\frac43,\frac2{\sqrt\kappa}\right\}.
}
\tag{10}
\]

The density's analytic factor is strictly positive, including at both endpoints. This is the required off-critical, one-cut soft-edge regime. The bounds are uniform in \(q\).

The divided-difference integral in (9), without the square-root factor, extends holomorphically past \(S_q\). For every real \(x\in B\), its integrand is still at least \(\kappa\), since the segment joining \(x\) to \(t\in S_q\) lies in \(B\). The analytic density factor is therefore positive throughout the real neighborhood \(A_q\) chosen below, and compactness gives a complex neighborhood of \(A_q\) on which it has no zero. This also verifies the nonvanishing factor used in BGK's inversion step.

Outside \(S_q\), \(\Phi_q''>0\), and its derivative tends to zero at a soft edge from the exterior. Hence \(\Phi_q\) is strictly above the equilibrium constant on \(B\setminus S_q\). BGK Lemma 3.1 now permits restriction from \(B\) to any fixed neighborhood of \(S_q\), with an error exponentially small in \(N\). This localization uses their outlier estimate before their correlator expansion; it does not assume the stability condition proved next.

## Signed-measure stability

Coordinate convexity alone is not BGK's Hypothesis 3.2. The required quadratic form, for a finite signed measure \(\nu\) of mass zero, is

\[
Q_{q,\varepsilon}[\nu]
=\iint K_q(x-y)\,d\nu(x)d\nu(y)
+\varepsilon\left(\int x\,d\nu\right)^2,
\qquad
K_q(u)=-2\log|u|+J_q(u).
\tag{11}
\]

It is strictly positive for every nonzero such measure on a sufficiently small fixed neighborhood of \(S_q\).

First suppose \(\nu\) is smooth with compact support in the interior of \(S_q\). Let \(F_\nu(x)=\nu((-\infty,x])\) and write
\(\nu=-(\rho_q v)'\), with \(v=-F_\nu/\rho_q\). This \(v\) is smooth and compactly supported. Differentiate the energy along the transport \(x\mapsto x+tv(x)\). Since the equilibrium variational potential is constant on \(S_q\), its acceleration contribution vanishes. Therefore

\[
\begin{aligned}
Q_{q,0}[\nu]
&=\frac12\iint
K_q''(x-y)[v(x)-v(y)]^2
\rho_q(x)\rho_q(y)\,dx\,dy\\
&\ge\kappa\,\operatorname{Var}_{\mu_q}(v).
\end{aligned}
\tag{12}
\]

The Coulomb term is integrable in this expression because the squared difference cancels its second-order diagonal pole. Also \(\int x\,d\nu=\int v\,d\mu_q\). Thus, with \(c=\min\{\kappa,\varepsilon\}\),

\[
\boxed{
Q_{q,\varepsilon}[\nu]
\ge c\int_{S_q}\frac{F_\nu(x)^2}{\rho_q(x)}\,dx
\ge\frac c{\|\rho_q\|_\infty}\|F_\nu\|_{L^2}^2.
}
\tag{13}
\]

This explains the center correction: translation gives the zero direction \(v=1\) before pinning, while the last term in (11) controls its mean.

Equation (13) extends to every finite-logarithmic-energy signed measure supported on \(S_q\). Compress its support slightly toward zero and mollify inside the interval. The Coulomb form converges: its mass-zero Fourier norm is proportional to \(\int|\widehat\nu(k)|^2/|k|\,dk\), and dilation and mollification are strongly continuous in this norm. The smooth-kernel form converges as well. The cumulative functions converge almost everywhere and remain uniformly bounded by total variation; \(1/\rho_q\) is integrable by (10), so dominated convergence applies to the right side of (13). Infinite Coulomb energy already gives \(Q_{q,\varepsilon}=+\infty\).

It remains to enlarge the domain, since the theorem uses a neighborhood of the support. Put
\[
A_q=[-a_q-\delta,a_q+\delta],\qquad
r=\frac{a_q}{a_q+\delta},
\]
and push \(\nu\) on \(A_q\) to \(\nu_r\) by \(x\mapsto rx\). Zero mass makes the Coulomb form invariant under this scaling, while
\(\|F_{\nu_r}\|_2^2=r\|F_\nu\|_2^2\).
The center correction in \(Q[\nu]-Q[\nu_r]\) is nonnegative. For the remaining smooth kernel, integration by parts twice gives
\[
\iint k(x-y)\,d\nu(x)d\nu(y)
=-\iint k''(x-y)F_\nu(x)F_\nu(y)\,dx\,dy.
\]

Writing \(L_A=|A_q|\), one obtains

\[
\boxed{
Q_{q,\varepsilon}[\nu]\ge
\left[
\frac{cr}{\|\rho_q\|_\infty}
-L_A(1-r)\left(
2\|J_q''\|_\infty+L_A\|J_q'''\|_\infty
\right)
\right]\|F_\nu\|_2^2.
}
\tag{14}
\]

The derivative norms are taken on \([-L_A,L_A]\). Indeed,
\(\|J_q''(u)-r^2J_q''(ru)\|_\infty
\le(1-r)(2\|J_q''\|_\infty+L_A\|J_q'''\|_\infty)\).

The bracket in (14) is positive for all sufficiently small \(\delta>0\). It can be made positive uniformly in \(q\): (10) bounds \(a_q\) away from zero and bounds \(\|\rho_q\|_\infty\) above, while \(J_q\) has uniformly bounded third derivatives on \([-3,3]\). Choose also \(\delta<1/6\), so \(A_q\subset B\). Any nonzero mass-zero signed measure has a nonzero cumulative function in \(L^2\). This proves the full strict-positivity hypothesis on \(A_q\), not only on tangent vectors generated by smooth transport.

## Applicable expansion

All inputs have now been checked: the fixed product interval \(A_q\), a unique equilibrium, analyticity, a single regular soft cut, strict outlier cost, and the positive quadratic form (14). In the one-cut case the fixed-filling model has no nontrivial filling fraction, so no subsequence-dependent theta factor occurs.

The precise primary result used here is [BGK, Lemma 6.3](https://arxiv.org/pdf/1312.6664#page=34): the connected resolvents have contour-uniform expansions

\[
W_n(z_1,\ldots,z_n)
=\sum_{k=n-2}^{K}N^{-k}W_n^{[k]}(z_1,\ldots,z_n)
+O(N^{-K-1})
\tag{15}
\]

at every fixed order, on suitable contours outside \(A_q\). Their Proposition 8.2 gives the corresponding one-cut Gaussian limit for analytic linear statistics. The subsequent application uses (15), including its moment control, rather than weak convergence alone.

For an analytic kernel \(f\) of a fixed number \(m\) of variables, Cauchy's formula gives

\[
\mathbb E\sum_{i_1,\ldots,i_m=1}^N
f(\lambda_{i_1},\ldots,\lambda_{i_m})
=
\oint
f(z_1,\ldots,z_m)\,
\widetilde W_m(z_1,\ldots,z_m)
\prod_{\ell=1}^m\frac{dz_\ell}{2\pi i}.
\tag{16}
\]

Here \(\widetilde W_m\) is the disconnected resolvent moment, obtained by summing products of connected resolvents over set partitions. Equations (15)–(16) therefore give a Laurent expansion for every such fixed multilinear statistic. Repeated indices are included; distinct-index sums follow by finite inclusion–exclusion. The conclusion is used at each fixed \(q\). Uniform structural hypotheses above do not, by themselves, constitute a proof of a uniform BGK remainder in \(q\), and none is claimed here.

## Transfer of each physical raw term

For the physical second coefficient, use normalized matrix coordinates
\(y_I=\sqrt N\,Y_I\). A Yukawa vertex is a cubic single trace with factor \(N^{-1/2}\), and a quartic vertex is a quartic single trace with factor \(N^{-1}\), as in the [connected vertex source](free-physical-connected-vertex-bound.md#vertex-and-conditional-trace). At fixed holonomy, Wick contraction has

\[
\delta_{il}\delta_{jk}f(\theta_i-\theta_j)
-\frac{f(0)}N\delta_{ij}\delta_{kl}
\tag{17}
\]

on each traceless color edge. Its bosonic scalar is analytic and uniformly bounded on the ordered time interval; its fermionic scalar is \(1/(1+e^{\pm i u})\). Both are holomorphic near \(A_q-A_q\).

The raw terms are exactly the four-Yukawa integral, the two-quartic integral, and the three placements of the two-Yukawa–one-quartic integral. Their finite color counts are:

| Raw word | Vertex factor | Edges \(E\) | Vertices \(v\) | Maximum components | Fermion edges | Maximum kernel arity after traceless terms |
| --- | --- | ---: | ---: | ---: | ---: | ---: |
| \(FFFF\) | \(N^{-2}\) | \(6\) | \(4\) | \(2\) | \(4\) | \(12\) |
| \(VV\) | \(N^{-2}\) | \(4\) | \(2\) | \(2\) | \(0\) | \(10\) |
| \(FFV,FVF,VFF\) | \(N^{-2}\) | \(5\) | \(3\) | \(2\) | \(2\) | \(11\) |
| \(FF\), entering the first coefficient | \(N^{-1}\) | \(3\) | \(2\) | \(1\) | \(2\) | \(6\) |
| \(V\), entering the first coefficient | \(N^{-1}\) | \(2\) | \(1\) | \(1\) | \(0\) | \(5\) |

A component cannot contain a lone Yukawa vertex, because it has one boson leg. This gives the component bounds in the table. For \(c\) components, the crossed-edge ribbon graph has at most \(E-v+2c\) faces. Each of the \(s\) scalar terms in (17) contributes \(N^{-1}\) and increases the possible face count by at most one. Thus every raw second-order summand has the exact form

\[
N^{-2-s}
\sum_{i_1,\ldots,i_m=1}^N
f(\theta_{i_1},\ldots,\theta_{i_m};t),
\qquad m\le6+s,\quad s\le E.
\tag{18}
\]

The table lists the resulting maximal arity \(6+E\). Every such summand has at most \(N^4\) growth before any connected subtraction. The first-order summands have the same form with \(N^{-1-s}\), \(m\le3+s\), and at most \(N^2\) growth. All remaining flavor choices, Wick signs, cyclic words, and numerical factors form finite lists independent of rank.

The transfer through exceptional sets is valid separately for these raw terms. Let
\[
M_8=\sup_{N\ge2,\,0\le q\le1/4}
\mathbb E_{\mu_{N,q}}
\left|\sec\frac{\theta_1-\theta_2}{2}\right|^8<\infty.
\]
Every kernel in the table contains at most four fermion propagators. For any fixed assignment of its color labels, Hölder therefore bounds its \(L^2\) norm by a constant depending only on \(M_8\), including repeated labels. The bosonic factors have bounded time envelopes. Consequently each complete raw second-order summand has \(L^2\) norm at most \(CN^4\), and each first-order summand at most \(CN^2\).

If an exceptional event has probability \(Ce^{-cN}\), then, before any cancellation,

\[
\left|\mathbb E\bigl[\mathcal O_N\mathbf1_{\mathrm{exception}}\bigr]\right|
\le\|\mathcal O_N\|_2\,\mathbb P(\mathrm{exception})^{1/2}
\le C N^4e^{-cN/2}
\tag{19}
\]

for the second-order terms. This handles removal of \(\mathcal G_N^c\) and the Gaussian-center box restriction. Conditioning on \(\mathcal G_N\) only changes the bound by a fixed factor for all sufficiently large \(N\). Inside \(B\), all kernels are bounded, so the further BGK outlier restriction from \(B\) to \(A_q\) also changes each raw moment by less than any inverse power of \(N\). Products of first-order moments have the same property.

On \(A_q\), each kernel in (18) is analytic in its at most twelve variables. Its analytic norm is bounded uniformly over the compact ordered time simplex at fixed \(\tau\). Equations (15)–(16) therefore apply term by term, and the time integrals preserve their remainders. This proves a Laurent expansion for every raw term and for all disconnected products in the exact logarithmic subtraction. It does not rely on a cancellation to control a singular tail.

## Second-coefficient limit

The exact formula from [second physical interaction coefficient](free-physical-second-coefficient.md#ordered-connected-decomposition) is

\[
b_{2,N}
=Y_4+V_2^{\mathrm{raw}}-M_3^{\mathrm{raw}}
-\frac12(Y_2-\tau v)^2.
\tag{20}
\]

All three relative time positions are included in \(M_3^{\mathrm{raw}}\). The preceding argument gives, at every fixed finite \(\tau\ge\log32\),

\[
b_{2,N}(\tau)
=N^4\beta_4(\tau)+N^3\beta_3(\tau)
+N^2\beta_2(\tau)+O_\tau(N).
\tag{21}
\]

No \(N\log N\) term appears in these normalized moments: (15) is a pure inverse-power expansion, even though an unnormalized partition function has additional normalization factors.

The proved physical connected estimate is
\[
|b_{2,N}(\tau)|\le C(\tau^2+\tau)(N^2-1).
\]
It forces \(\beta_4(\tau)=\beta_3(\tau)=0\) in (21). Thus
\[
\mathfrak b_2(\tau)=\beta_2(\tau),
\]
proving (1). This cancellation is a consequence of the already established actual connected bound; it is not an assumed planar factorization. At \(q=0\), the angular expansion still applies to static observables. The physical statement (1) uses \(q=e^{-\tau}>0\) with finite \(\tau\), so it does not identify \(q=0\) with a finite-temperature coefficient.

## Gauge-insertion fluctuation

For clarity, the same theorem also resolves the concrete holonomy variance that motivated this route. The exact smooth decomposition in [free gauge Casimir variance](free-gauge-casimir-variance.md#radial-expression) can be written

\[
c_{\mathrm B,N}
=N^3F_3(L_N)+N^2F_2(L_N)+NF_1(L_N),
\qquad
F_3(\mu)=\frac16\iiint c_{3,q}\,d\mu^{\otimes3},
\tag{22}
\]

where \(F_2,F_1\) are fixed analytic kernel functionals obtained by removing repeated indices. The linearization of \(F_3\) at \(\mu_q\) is the analytic test function

\[
\varphi_q(x)=\frac12\iint c_{3,q}(x,y,z)\,d\mu_q(y)d\mu_q(z).
\tag{23}
\]

The centered resolvent moments from (15) control the quadratic and cubic remainders in this linearization. Explicitly, each integral of an analytic kernel against \(r\) factors of \(L_N-\mu_q\) is \(O_{L^2}(N^{-r})\), by (16) applied to the required centered products. Therefore

\[
\frac{c_{\mathrm B,N}-\mathbb E c_{\mathrm B,N}}{N^2}
=
\sum_{i=1}^N\varphi_q(\lambda_i)
-\mathbb E\sum_{i=1}^N\varphi_q(\lambda_i)
+O_{L^2}(N^{-1}).
\tag{24}
\]

Let \(\Sigma_q(\varphi,\psi)\) denote the contour pairing of \(\varphi,\psi\) with the limiting connected two-resolvent coefficient \(W_2^{[0]}\). The one-cut CLT and its second-moment expansion then give

\[
\boxed{
\lim_{N\to\infty}
\frac{\operatorname{Var}_{\mu_{N,q}}(c_{\mathrm B,N})}{N^4}
=\Sigma_q(\varphi_q,\varphi_q).
}
\tag{25}
\]

The auxiliary Gaussian center does not alter this physical limit: \(c_{\mathrm B,N}\) is exactly invariant under a common translation, and the preceding restrictions have exponentially small errors. At \(q=0\), the insertion and \(\varphi_q\) vanish, so (25) is the degenerate zero-variance case.

## Vacuum consequence and scope

The [fermion variance limit](fermion-variance-limit.md) defines
\(\kappa_\infty=\lim_N\operatorname{Var}_s(A_N)/N^2\) by an equilibrium integral. Passing to the limit in the already proved uniform vacuum comparison gives the concrete bound

\[
\boxed{
\left|
\mathfrak b_2(\tau)
-\frac{\kappa_\infty}{2}\tau^2
+\frac{21177}{80}\tau
\right|
\le C e^{-\tau}(\tau^2+\tau),
\qquad \tau\ge\log32.
}
\tag{26}
\]

This note supersedes the absence-of-limit statements for this particular coefficient in the earlier bound-only source. It proves fixed-\(\tau\) convergence of the full physical \(g^2\) coefficient, with the center constraint, semicircle barrier, signed stability, raw singular kernels, and connected subtraction all accounted for. It does not make the BGK expansion an interacting BFSS expansion. At higher perturbative order, the number of fermion propagators and the required tail moments increase, and a uniform connected bound and an interacting remainder remain separate problems.
