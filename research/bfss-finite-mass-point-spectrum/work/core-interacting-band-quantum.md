# Actual band quantum heat and source transfer

This batch gives a genuine quantum estimate for the original interacting native Hamiltonian localized to a thin gauge-orbit tube. The estimate includes all paths that leave the tube and return. At tube width $\eta=b/x$ and heat time $\beta=ad/x$, its normalized logarithm has coefficient $-5/2+2/d$ in $\log x$, even with the full Clifford dimension. An actual constant Casimir band enters through its actual rank. This is a localized occupation bound, not a global spectral gap.

The nonlocal source filter also has a valid interface: finite propagation of the actual global canonical slow supercharge permits Fourier truncation, and the resulting operator-norm error moves the source-counting threshold before a trace is taken. The remaining outgoing support has not been shown to admit a sufficiently small orbit-tube cover. Thus the original source is preserved, but its full occupation is not yet controlled by the present tube estimate.

The same file records the exact Pauli oscillator cancellation, the full quartic Hessian including its negative horizontal directions, and a separate native Dirichlet tube gap. The last gap includes boundary confinement and is not used to replace the original heat operator.

Accepted inputs are the normalization and Pauli fermion spectrum in [the interacting phase calculation](core-interacting-phase-coercivity.md), the local affine comparison in [the transverse quantum calculation](core-quantum-transverse-heat.md), the actual band-rank estimate in [the kinetic capacity calculation](core-band-kinetic-capacity.md), and the actual source-domain interface in [the pair-metric calculation](core-quadratic-pair-metric.md). The current batch's exact source-row truncation is recorded in [the coherent kernel capacity calculation](core-coherent-kernel-capacity.md), equations (33a)–(33g). These accepted proofs are not independently re-audited here.

The root's new [triality and oscillator majorization calculation](core-triality-oscillator-majorization.md) proves a broader favorable frozen comparison for configurations with at most eight active spatial directions, and a genuine nine-direction small-parameter comparison under its stated condition. The Pauli section below is an explicit specialization with additional Hessian information; it is not presented as the most general frozen comparison now available.

## Original heat localized to an orbit tube

This note derives an upper bound for a cutoff of the heat semigroup of the original native operator. The operator is never replaced by the Dirichlet operator of the tube. The conclusion is a bound on localized spectral occupation; a global eigenvalue count additionally requires a capture estimate.

### Native operator and convention

Put
\[
 d=N^2-1,\qquad n=9d,\qquad h=d^{-1},\qquad \beta=td,
 \qquad C=8\sqrt2.
\tag{L1}
\]
Let $J$ be a constant orthogonal projection on the fermion space, with rank $r_J$, and let the native band operator on an ambient domain $\mathcal O\subseteq\mathbb R^n$ be
\[
 H_J=-h^2\Delta+V_J(y),\qquad
 V_J(y)\geq-C|y|I_J.
\tag{L2}
\]
Here $V_J=JVJ|_{\operatorname{Ran}J}$, and $H_J$ has the native ambient Dirichlet form domain. The ambient domain can be the whole configuration space. Assume the actual form is closed and bounded below, and that the potential is locally bounded and Hermitian. The lower bound in (L2) alone is not asserted to imply global semiboundedness on an unbounded domain; semiboundedness is a property of the actual realization being used.

For BFSS, (L2) is inherited from the nonnegative quartic term and the accepted bound on the Yukawa term. A constant band compression retains that lower bound. No commutation of $J$ with the full interacting potential is assumed. Accordingly, $e^{-\beta H_J}$ denotes the heat semigroup of the compressed native operator and is not identified with $Je^{-\beta H}J$.

For a nonnegative scalar multiplier $f$, the notation
\[
 \operatorname{Tr}(f e^{-\beta H_J})
 :=\operatorname{Tr}
 \bigl(f^{1/2}e^{-\beta H_J}f^{1/2}\bigr)
\tag{L3}
\]
denotes a positive localized trace. In particular, it does not require $f$ to commute with $H_J$.

### Bridge estimate with explicit constant

Let $B_s$, $0\leq s\leq\beta$, be a standard $n$-dimensional Brownian bridge from zero to zero. Its coordinate covariance is
\[
 q_s=\frac{s(\beta-s)}\beta\leq\frac\beta4.
\tag{L4}
\]
The free bridge for $-h^2\Delta$, based at $y$, is
\[
 X_s=y+\sqrt2hB_s.
\tag{L5}
\]
The matrix Feynman--Kac expression for the diagonal kernel is the free diagonal density
$(4\pi\beta h^2)^{-n/2}$ times the expectation of the time ordered matrix exponential, with the event that the path stays in $\mathcal O$. For any fixed path, the logarithmic norm estimate for the evolution equation gives
\[
 \left\|\mathcal T
  \exp\left(-\int_0^\beta V_J(X_s)\,ds\right)\right\|
 \leq\exp\left(C\int_0^\beta|X_s|\,ds\right).
\tag{L6}
\]
Indeed, for a solution $u'=-V_J(X_s)u$,
$\frac d{ds}\|u\|^2\leq2C|X_s|\|u\|^2$. This argument handles the noncommuting matrix factors directly. After taking norms, deleting the survival event only enlarges the bound.

The triangle inequality reduces the random part to
\[
 \mathbb E\exp\left(C\sqrt2h\int_0^\beta|B_s|\,ds\right).
\tag{L7}
\]
Time Jensen, followed by the one-time Gaussian law and (L4), yields
\[
\begin{aligned}
 (L7)
 &\leq\frac1\beta\int_0^\beta
  \mathbb E\exp\bigl(\beta C\sqrt2h|B_s|\bigr)\,ds\\
 &\leq\mathbb E\exp(a|G|),
 \qquad a=\frac{Ch\beta^{3/2}}{\sqrt2},
 \quad G\sim N(0,I_n).
\end{aligned}
\tag{L8}
\]
The elementary Gaussian norm estimate needed here is
\[
 \log\mathbb E e^{a|G|}\leq a\sqrt n+\frac{a^2}{2},
 \qquad a\geq0.
\tag{L9}
\]
For completeness, write $R=|G|$ and use its radial density proportional to $r^{n-1}e^{-r^2/2}$. Under exponential tilt by $e^{ar}$, integration of the derivative of $r^ne^{-r^2/2+ar}$ gives
\[
 \mathbb E_a R^2=n+a\mathbb E_a R.
\tag{L10}
\]
If $m_a=\mathbb E_aR$, nonnegative variance implies
\[
 m_a^2\leq n+am_a,
 \qquad m_a\leq\frac{a+\sqrt{a^2+4n}}2\leq\sqrt n+a.
\tag{L11}
\]
Integrating $(\log\mathbb Ee^{aR})'=m_a$ from zero proves (L9). Thus (L8) is bounded by
\[
 \exp\left(
 C\beta h\sqrt{\frac{n\beta}{2}}
 +\frac{C^2h^2\beta^3}{4}\right).
\tag{L12}
\]

Consequently the actual ambient heat kernel obeys
\[
 \|K^J_\beta(y,y)\|
 \leq(4\pi\beta h^2)^{-n/2}
 \exp\left[
  \beta C|y|
  +C\beta h\sqrt{\frac{n\beta}{2}}
  +\frac{C^2h^2\beta^3}{4}
 \right].
\tag{L13}
\]
Initially the formula and proof apply on bounded ambient exhaustion domains, where the potential is bounded below. The same right hand side is independent of the exhaustion. For the native closed semibounded realization, form exhaustion and the local kernel bound give (L13) in the limit. Equivalently, one can obtain the matrix bridge expression by bounded potential approximation and Trotter products. No new wall is introduced along the support boundary of $f$.

The diagonal matrix is positive semidefinite: the semigroup composition identity expresses it as
\[
 K^J_\beta(y,y)
 =\int_{\mathcal O}
 K^J_{\beta/2}(y,z)
 K^J_{\beta/2}(y,z)^*\,dz.
\tag{L14}
\]
Thus (L13) is also a Loewner bound by its scalar right hand side times $I_J$.

Substitution of (L1) into (L13) gives the explicit form requested:
\[
 0\leq K^J_{td}(y,y)
 \leq\left(\frac d{4\pi t}\right)^{9d/2}
 \exp\left\{
 d\left[8\sqrt2\,t|y|+24t^{3/2}+32t^3\right]
 \right\} I_J.
\tag{L15}
\]
The $24t^{3/2}+32t^3$ correction accounts for paths that leave the cutoff region and return. The path is allowed to explore the whole original ambient domain.

### Cutoff trace and gauge restriction

Suppose $f\geq0$ is integrable and supported in $\{|y|\leq R\}$. Integrating (L15) gives
\[
 \operatorname{Tr}(f e^{-tdH_J})
 \leq r_J\left(\frac d{4\pi t}\right)^{9d/2}
 \exp\left\{
 d\left[8\sqrt2\,tR+24t^{3/2}+32t^3\right]
 \right\}\int f(y)\,dy.
\tag{L16}
\]
If $H_J$ and its domain preserve the physical Gauss subspace, restriction to that subspace can only decrease this positive localized trace. To see this without a commutator assumption on $f$, use the positive operator
$e^{-tdH_J/2}fe^{-tdH_J/2}$ and compress it by the orthogonal Gauss projection. When $f$ is invariant, this is the usual localized trace of the physical operator.

There is also a different, useful statement for the uncompressed original operator $H$. If $P$ is any constant internal orthogonal projection, the full kernel version of (L15) implies
\[
 \operatorname{Tr}\bigl(e^{-tdH/2}fP e^{-tdH/2}\bigr)
 \leq \operatorname{rank}(P)
 \left(\frac d{4\pi t}\right)^{9d/2}
 e^{d[8\sqrt2tR+24t^{3/2}+32t^3]}\int f.
\tag{L17}
\]
This uses $\operatorname{tr}(P K_{td}(y,y))$, and remains true when $P$ does not commute with $H$. It is a weighted occupation bound for the full heat semigroup, distinct from (L16) for the native band Hamiltonian.

### Orbit tube volume

Let $y_0$ be a nine-tuple with Hilbert--Schmidt norm $x=|y_0|$, and let
\[
 T_\eta(y_0)=
 \{y:\operatorname{dist}(y,\operatorname{Ad}(SU(N))y_0)<\eta\}.
\tag{L18}
\]
Every point in this tube has norm at most $x+\eta$. The conjugation orbit can be covered by at most
\[
 M_N(x,\eta)=\left(1+\frac{4\pi x}{\eta}\right)^{N^2}
\tag{L19}
\]
balls of radius $\eta$. One direct construction is to write a unitary as $e^{iA}$ with $A$ Hermitian and $\|A\|\leq\pi$, cover this real $N^2$-dimensional norm ball at mesh $\eta/(2x)$, and use
\[
 \|e^{iA}-e^{iB}\|\leq\|A-B\|,
 \qquad
 |Uy_0U^*-Vy_0V^*|\leq2x\|U-V\|.
\tag{L20}
\]
The conjugation orbits for $U(N)$ and $SU(N)$ agree. If $x=0$, one ball suffices. The tube is therefore covered by $M_N(x,\eta)$ Euclidean balls of radius $2\eta$, so
\[
 |T_\eta(y_0)|
 \leq M_N(x,\eta)
 \frac{\pi^{9d/2}(2\eta)^{9d}}
      {\Gamma(9d/2+1)}.
\tag{L21}
\]
For $0\leq f\leq1$ supported in the tube, (L16) and (L21) give the finite-$N$ original heat bound
\[
 \boxed{
 \operatorname{Tr}(f e^{-tdH_J})
 \leq
 \frac{r_J}{\Gamma(9d/2+1)}
 \left(1+\frac{4\pi x}{\eta}\right)^{N^2}
 \left(\frac{d\eta^2}{t}\right)^{9d/2}
 \exp\left\{
 d\left[8\sqrt2\,t(x+\eta)+24t^{3/2}+32t^3\right]
 \right\}.
 }
\tag{L22}
\]
The same formula bounds (L17) after replacing $r_J$ by $\operatorname{rank}P$. In both cases the heat operator is the original ambient heat operator; only the trace is localized to the tube.

For example, choose $\eta=c/x$ and $t=A/x$, with $c,A>0$ fixed. Stirling's formula rewrites the logarithm of the right hand side of (L22), divided by $d$, as
\[
\begin{aligned}
 &\left(-\frac52+\frac2d\right)\log x
 +\frac{\log r_J}{d}
 +\frac{N^2}{d}\log\frac{4\pi}{c}
 +\frac92\log\frac{2ec^2}{9A}
 +8\sqrt2A\\
 &\quad
 +\frac{N^2}{d}\log\left(1+\frac{c}{4\pi x^2}\right)
 +\frac{8\sqrt2Ac}{x^2}
 +24\left(\frac Ax\right)^{3/2}
 +32\left(\frac Ax\right)^3
 +O\left(\frac{\log d}{d}\right).
\end{aligned}
\tag{L23}
\]
The exact finite-dimensional statement remains (L22). Since $r_J\leq2^{8d}$, its rank term is at most $8\log2$. The coefficient of $\log x$ is at most $-11/6$ for every $N\geq2$, and tends to $-5/2$. In particular, the original heat localized to these thin tubes is suppressed at large $x$, despite allowing excursions outside the tube.

### Spectral occupation and the remaining capture requirement

For any real $E$, functional calculus gives
\[
 \mathbf1_{(-\infty,E]}(H_J)
 \leq e^{tdE}e^{-tdH_J}.
\tag{L24}
\]
Hence (L22), multiplied by $e^{tdE}$, bounds
\[
 \operatorname{Tr}\left(
 f^{1/2}\mathbf1_{(-\infty,E]}(H_J)f^{1/2}
 \right).
\tag{L25}
\]
For a nonnegative physical Hamiltonian, the interval can be written $[0,E]$. This is the sum of the masses of the actual low-energy states inside the cutoff; it is not an integer eigenvalue count. Likewise, (L17) bounds the occupation with internal band weight $P$ for the full operator.

If an actual low-energy subspace $\mathcal L$ satisfies the separate capture estimate
\[
 \langle u,fu\rangle\geq a_0\|u\|^2
 \quad\text{for every }u\in\mathcal L,
 \qquad a_0>0,
\tag{L26}
\]
then its dimension is at most $a_0^{-1}$ times the right hand side of (L22) multiplied by $e^{tdE}$. Without such capture, a small localized heat trace does not imply a global spectral gap or a global count bound. There is no IMS cost in (L22); the unresolved issue is where the low-energy states place their mass.



## Endpoint refinement and finite tube union

### Frozen endpoint Yukawa value

The original-kernel argument can use the exact Yukawa ground energy at the endpoint rather than the generic radial bound. Put

\[
Y(y)=-\lambda_{\min}(2\Phi(y)).
\tag{A1}
\]

The accepted global Lipschitz estimate is $\|2\Phi(y+z)-2\Phi(y)\|\le8\sqrt2|z|$. Since $U\ge0$, every actual constant-band potential obeys

\[
V_J(y+z)\ge-[Y(y)+8\sqrt2|z|]I_J.
\tag{A2}
\]

Repeating only the pathwise logarithmic-norm step in the proof of (L15), with the endpoint held fixed, gives

\[
0\le K^J_{td}(y,y)
\le\left(\frac d{4\pi t}\right)^{9d/2}
\exp\{d[tY(y)+24t^{3/2}+32t^3]\}I_J.
\tag{A3}
\]

If $y$ lies in the radius-$\eta$ tube around the gauge orbit of $y_0$, covariance and Lipschitz continuity imply $Y(y)\le Y(y_0)+8\sqrt2\eta$. Therefore the actual original-Hamiltonian tube trace is bounded by

\[
\boxed{
\operatorname{Tr}(f e^{-tdH_J})
\le\frac{r_J}{\Gamma(9d/2+1)}
\left(1+\frac{4\pi x}{\eta}\right)^{N^2}
\left(\frac{d\eta^2}{t}\right)^{9d/2}
e^{d[t\{Y(y_0)+8\sqrt2\eta\}+24t^{3/2}+32t^3]}.
}
\tag{A4}
\]

Here $0\le f\le1$, $\operatorname{supp}f\subset T_\eta(y_0)$, and $x=|y_0|$. The actual native ambient domain is unchanged. For the Pauli center in (P2), the exact value is $Y(y_0)=8Nx/\sqrt d$. This improves the generic coefficient $8\sqrt2x$ without discarding any fermion modes or altering the constant band.

For $\eta=b/x$ and $t=a/x$, the leading constant depending on $a$ is $-\frac92\log a+\kappa a$, with $\kappa=8\sqrt2$ in the generic bound and $\kappa=8N/\sqrt d$ at the Pauli center. It is minimized at $a=9/(2\kappa)$. The bridge error is only $24(a/x)^{3/2}+32(a/x)^3$, and the endpoint tube error is $8\sqrt2ab/x^2$. The coefficient of $\log x$ remains exactly $-5/2+2/d$ before taking any large-$N$ limit.

More generally, let $\eta=bx^{-p}$ and $t=a/x$. The large-$N$ coefficient of $\log x$ in this bound is

\[
\frac{11}{2}-8p.
\tag{A5}
\]

Thus $p>11/16$ suffices for large-rank suppression, with fixed $a,b$ and subsequent large $x$. This is a width criterion for endpoint localization; it is not a claim that the actual source is confined to a tube of that width.

### Actual band rank and temperature

The rank $r_J$ in these bounds is the actual rank of the constant fermionic Casimir band. It may be bounded simply by $2^{8d}$ or by the accepted finite-band Chernoff estimate in [the kinetic capacity calculation](core-band-kinetic-capacity.md). In particular, if $J=J_{s,N}$ is a vanishing-width band about $C_F=sN^3$ with $3\le s\le4$, that estimate gives

\[
\limsup_{N\to\infty}\frac1d\log r_{J_{s,N}}
\le8\log2-I(s),
\]

\[
I(s)=\frac{120}{169}\bigl[-z-\log(1-z)\bigr],
\qquad z=\frac{13(4-s)}{60}.
\tag{A6}
\]

This enters a genuine interacting heat-kernel bound here. It is not obtained by adding a Casimir penalty to a frozen interacting phase trace.

If the actual physical native Hamiltonian is nonnegative, then for every fixed positive trace-localization weight $A$ and every $\beta\ge\beta_0$,

\[
\operatorname{Tr}(A^{1/2}e^{-\beta H_J}A^{1/2})
\le\operatorname{Tr}(A^{1/2}e^{-\beta_0H_J}A^{1/2}).
\tag{A7}
\]

This follows from functional calculus for the same Hamiltonian: $e^{-\beta H_J}\le e^{-\beta_0H_J}$. Consequently a thin-tube occupation bound obtained at $\beta_0=ad/x$ persists at the larger inverse-mass heat time, for the same positive weight. No small-error extrapolation of the bridge correction to that longer time is used. When a spectral occupation is estimated, the factor $e^{\beta_0E}$ in (L24) is evaluated at $\beta_0$; using the larger time would require its own energy budget.

### Finite union and covering entropy

Suppose the actual support set is contained in a finite union

\[
D\subset\bigcup_{\alpha=1}^{L_N}T_{\eta_\alpha}(y_\alpha).
\tag{A8}
\]

Positive localized traces are additive in their multiplier, so the bound for $\operatorname{Tr}(P_De^{-tdH_J})$ is at most the sum of the corresponding tube bounds. There is no IMS loss in this step. For centers in a fixed relative shell $x\le|y_\alpha|\le Kx$, widths $\eta_\alpha\le b/x$, and $t=a/x$, the normalized logarithmic upper bound has the form

\[
\frac{\log r_J}{d}
+\frac{\log L_N}{d}
+\left(-\frac52+\frac2d\right)\log x
+C_{a,b,K,N}+O_{a,b}(x^{-3/2}),
\tag{A9}
\]

where the finite constants are obtained directly from (L22), and $C_{a,b,K,N}$ stays bounded as $N\to\infty$. Thus the covering entropy $d^{-1}\log L_N$ is the precise additional quantity that must be controlled. A subexponential number of such tubes does not change the leading result. An arbitrary cover of the entire core has not been shown to meet this requirement.

The same statement applies after the finite-propagation source transfer in (S12)–(S15), using the enlarged tube widths. It would give a genuine source-count estimate if the actual outgoing support admitted a cover of this size and the accepted source-retention threshold remained positive. The presently known support is a complement of a critical region, and no such covering estimate is asserted for it.


## Source transfer through a finite propagation filter

This section gives a quantitative interface for the original source covariance. The actual global canonical slow supercharge has the needed finite propagation interface. The construction below records the precise hypothesis and its accepted realization, then moves the filter error into the source-counting threshold before taking a trace.

### Source range

Let $H_J\ge0$ be the actual physical Hamiltonian in a constant fermionic band on its original native domain. Let $D$ be an invariant measurable set in that domain, and write $P_D=M_{\mathbf1_D}$. If a bounded positive source covariance $C$ satisfies

\[
C=P_DCP_D,
\tag{S1}
\]

then the exact operator inequality is

\[
0\le C\le\|C\|P_D.
\tag{S2}
\]

Indeed, $\langle v,Cv\rangle=\langle P_Dv,CP_Dv\rangle\le\|C\|\|P_Dv\|^2$. Therefore, without assuming that $C$ commutes with the Hamiltonian,

\[
\operatorname{Tr}\left(e^{-\beta H_J/2}Ce^{-\beta H_J/2}\right)
\le\|C\|\operatorname{Tr}(P_De^{-\beta H_J}).
\tag{S3}
\]

The localized original-Hamiltonian heat estimate applies directly to the right side. The spatial support of a multiplier $q$ before a nonlocal filter $L$ does not imply (S1) for $C=LM_qL^*$.

### Actual finite propagation interface

Suppose the actual source filter is $F=f(S/\sigma)$, where $S$ is a self-adjoint first-order operator on the relevant native slow space, $f\in C_c^\infty(\mathbb R)$, and $\sigma>0$. The needed geometric property is

\[
P_{D_r^c}e^{iuS}P_D=0
\qquad\text{whenever }r>v h|u|,
\tag{S4}
\]

where $D_r=\{y:\operatorname{dist}(y,D)<r\}$ and $v$ is the actual principal-symbol speed. An adequate sufficient condition is a local self-adjoint domain stable under the relevant bounded Lipschitz scalar multipliers, together with

\[
[S,M_\chi]=-ih\,c(d\chi),
\qquad \|c(d\chi)(y)\|\le v|d\chi(y)|.
\tag{S5}
\]

The usual energy proof of (S4) then uses a moving spatial cutoff and bounds its commutator by $v h|\nabla\chi|$; the cutoff moves outward at that same speed. Multiplication-valued zeroth-order terms do not enter this commutator. The domain condition matters: a nonlocal boundary realization may fail it. In particular, the existence of a Dirichlet operator $-h^2\Delta+W$ does not justify (S4) for an arbitrarily chosen square root or supercharge extension.

Normalize the Fourier transform by $f(\lambda)=\int_{\mathbb R}\widehat f(u)e^{iu\lambda}\,du$. For a chosen geometric buffer $r>0$, define

\[
\tau_r=\frac{r\sigma}{vh},\qquad
F_r=\int_{|u|\le\tau_r}\widehat f(u)e^{iuS/\sigma}\,du,
\]

\[
\epsilon_f(\tau_r)=\int_{|u|>\tau_r}|\widehat f(u)|\,du.
\tag{S6}
\]

The exact consequences are

\[
\|F-F_r\|\le\epsilon_f(\tau_r),
\qquad P_{D_r^c}F_rP_D=0,
\qquad \|F_r\|\le\|f\|_\infty+\epsilon_f(\tau_r).
\tag{S7}
\]

No positivity of $F_r$ is needed. For every integer $m\ge1$, smooth compact support gives

\[
\epsilon_f(T)\le C_{f,m}(1+T)^{-m}.
\tag{S8}
\]

This is simply repeated integration by parts in the Fourier transform, followed by integration of the resulting tail.

### Covariance error before the heat trace

Suppose the actual branch source factor has the form

\[
T=A F B M_{\sqrt q},\qquad q\ge0,\qquad \operatorname{supp}q\subset D,
\tag{S9}
\]

where $A$ and $B$ are bounded support-preserving operators for these scalar regions. Scalar cutoffs and constant spin projections have this property. Any further coordinate map or integral contraction in an actual source must be checked separately; (S9) is not a replacement for its geometry.

Set $T_r=A F_r B M_{\sqrt q}$ and $C_r=T_rT_r^*$. Then

\[
\operatorname{ran}T_r\subset\operatorname{ran}P_{D_r},
\qquad C_r\le\|T_r\|^2P_{D_r}.
\tag{S10}
\]

With $K=\|A\|\|B\|\|q\|_\infty^{1/2}$, the actual errors obey

\[
\|T-T_r\|\le K\epsilon_f(\tau_r),
\]

\[
\|TT^*-T_rT_r^*\|
\le K^2\epsilon_f(\tau_r)\bigl(2\|f\|_\infty+\epsilon_f(\tau_r)\bigr)
=:e_r.
\tag{S11}
\]

For a single heat operator, put $B_\beta=T^*e^{-\beta H_J}T$ and $B_{\beta,r}=T_r^*e^{-\beta H_J}T_r$. Nonnegativity of the actual physical $H_J$ gives $\|e^{-\beta H_J}\|\le1$, hence

\[
\|B_\beta-B_{\beta,r}\|\le e_r,
\]

\[
n_\lambda(B_\beta)
\le n_{\lambda-e_r}(B_{\beta,r})
\le\frac{\|T_r\|^2}{\lambda-e_r}
\operatorname{Tr}(P_{D_r}e^{-\beta H_J}),
\qquad \lambda>e_r.
\tag{S12}
\]

The first step is the min-max inequality for a bounded self-adjoint perturbation. The last step is positivity and (S10). Crucially, the Fourier remainder moves the counting threshold before any trace is taken. It is not multiplied by the full fermionic dimension.

The same argument keeps an actual Casimir frame and its band Hamiltonians. Let

\[
\mathcal A_{\boldsymbol\beta}
=\int F_s e^{-\beta_sH_{J_s}}F_s\,ds,
\qquad\int F_s^2\,ds\le I,
\tag{S13}
\]

where each $H_{J_s}\ge0$ acts on its actual band, each $F_s$ maps into that band, and $F_s$ is a constant spin operator. Then $0\le\mathcal A_{\boldsymbol\beta}\le I$, regardless of the chosen positive numbers $\beta_s$. With $B=T^*\mathcal A_{\boldsymbol\beta}T$ and $B_r=T_r^*\mathcal A_{\boldsymbol\beta}T_r$, one still has $\|B-B_r\|\le e_r$. Since $F_s$ commutes with $P_{D_r}$,

\[
\operatorname{Tr}B_r
\le\|T_r\|^2\int
\operatorname{Tr}\left(P_{D_r}F_s^2e^{-\beta_sH_{J_s}}\right)ds.
\tag{S14}
\]

The diagonal kernel estimate bounds the integrand using the actual spin weight $\operatorname{Tr}_{\mathcal F_{J_s}}F_s^2$. Thus the original frame and source order can be retained in this conditional transfer. This algebra does not supply a lower source-retention bound on the target spectral space for arbitrary independent $\beta_s$; that separate transport condition must still be satisfied by the chosen parameters.

### Size at the critical filter scale

At $h=d^{-1}$ and $\sigma\asymp\sqrt h$, a fixed geometric buffer $r$ has $\tau_r\asymp r\sqrt d$. If the original source lies in an orbit tube of radius $b_0/x$ and the buffer is $r=b_1/x$, the enlarged range lies in the tube of radius $(b_0+b_1)/x$, while

\[
\epsilon_f(\tau_r)=O_{f,m,b_1}\bigl((x/\sqrt d)^m\bigr)
\quad\text{for every fixed }m.
\tag{S15}
\]

For fixed $x$, this error is arbitrarily polynomially small in $N$, whereas the localized heat bound is exponentially small in $d$. These scales are compatible because the error enters only the counting threshold. More generally, if $x_N\le N^\xi$ for some $\xi<1$, source norms grow at most polynomially, and the required threshold has a polynomial lower bound, a sufficiently large fixed $m$ makes $e_r$ smaller than a prescribed fraction of that threshold.

The current accepted source transport has a fixed positive threshold of the form $\widetilde r_\beta\asymp g_0e^{-\beta E_m/g_0}$ at its specified inverse-mass scale. It therefore has no entropy obstruction to the operator-norm step above. However, the current support information is that an outgoing scalar source vanishes on a buffered critical region: its remaining support is a complement of that region. Such a complement has not been shown to fit in one orbit tube, or in a union with sufficiently small covering entropy. The actual source uses the global self-adjoint ordinary physical canonical slow charge on the complete canonical Cartesian product, as specified in [the pair-metric interface](core-quadratic-pair-metric.md). Its invariant Lipschitz scalar multipliers preserve the graph closure and satisfy (S5), so the finite propagation input applies to this implementation; this accepted domain information is not re-proved here. The current source construction and its finite propagation proof are recorded in [the coherent kernel capacity calculation](core-coherent-kernel-capacity.md), equations (33a)–(33g). The current batch source calculation further supplies a simultaneous row-operator bound: replacing every label filter by its finite-propagation truncation gives row-norm error at most $\epsilon_r$, hence covariance and heat-sandwich errors at most $(2+\epsilon_r)\epsilon_r$. Thus the nonlocal filter itself has a valid source-preserving treatment. What remains is the geometric covering or mass-capture input for the actual outgoing support, so (S12)–(S15) do not yet give a completed bound on the full current source occupation.


## Pauli oscillator and the full quartic Hessian

At the actual two-component Pauli background, the positive linearized-commutator oscillator exactly compensates the full frozen Yukawa ground energy, with a strictly positive surplus whenever both Pauli amplitudes are nonzero. Its complete finite-temperature determinant also has the favorable sign: the curvature loss appearing in the earlier general frozen comparison is unnecessary at this center.

The full quartic Taylor Hessian has a different conclusion. It has $N^2/2$ negative directions, and that negative index survives orthogonal removal of the infinitesimal gauge directions. Thus the positive linearized oscillator is useful through the accepted affine lower comparison; it is not the actual Taylor Hessian. The horizontal negative Taylor coefficients are only of size $U/x^2$, which is smaller than the ambient off-axis scale when $x$ is large at fixed $U$.

The accepted inputs are the BFSS normalization, exact Pauli fermion spectrum, and the local affine/Mehler interface linked at the beginning of this file. The complete new Hessian matrices are included below. No external source, representation truncation, or new Gauss-space identification is used.

### Normalization and Pauli decomposition

Let

\[
N=2k,\qquad d=N^2-1,\qquad h=d^{-1},\qquad
\delta=(Nd)^{-1/2},\qquad\beta=td,
\]

\[
H=-h^2\Delta+2U+2\Phi,
\qquad U(y)=\frac d{2N}\sum_{i<j}\|[y_i,y_j]\|_{\mathrm{HS}}^2.
\tag{P1}
\]

Take $a,b\ge0$, with $x^2=a^2+b^2>0$, and

\[
y_1=\frac a{\sqrt N}\sigma_3\otimes I_k,
\qquad y_2=\frac b{\sqrt N}\sigma_1\otimes I_k,
\qquad y_i=0\quad(i\ge3).
\tag{P2}
\]

Then

\[
|y|=x,\qquad U(y)=\frac{2d}{N^2}a^2b^2.
\tag{P3}
\]

Choose an orthonormal real Hermitian basis $K_A$ in the $k$-dimensional spectator factor. The matrices
$\sigma_\alpha\otimes K_A/\sqrt2$, $\alpha=1,2,3$, form an orthonormal Pauli triplet for each of $k^2$ values of $A$. The scalar Pauli sector $I_2\otimes K_A/\sqrt2$ has $k^2-1$ traceless color directions and commutes with the background.

The exact full-Clifford frequency list has nonzero frequency

\[
\nu_0=2x/\sqrt N
\quad\text{with positive multiplicity }4N^2,
\]

and $4N^2-8$ zero slots. Therefore

\[
\operatorname{Tr}_{\mathcal F}e^{-2\beta\Phi(y)}
=2^{4N^2-8}
\left[2\cosh\left(2tx\frac{\sqrt d}{N}\right)\right]^{4N^2},
\qquad
\inf\sigma(2\Phi(y))=-\frac{8Nx}{\sqrt d}.
\tag{P4}
\]

All Clifford multiplicities, both parities, and all Spin(9) types are present.

### Exact linearized spectrum

Write

\[
B(y)=([y_i,y_j])_{i<j},\qquad
(L_yz)_{ij}=[y_i,z_j]+[z_i,y_j].
\tag{P5}
\]

After identifying skew-Hermitian commutators with real Hermitian coordinates, let $D_1,D_2$ denote the real skew actions of the two background matrices. On one Pauli triplet they are rotations of magnitudes $2a/\sqrt N$ and $2b/\sqrt N$ about the third and first axes. Hence

\[
\Lambda:=D_1^*D_1+D_2^*D_2
=\frac4N\operatorname{diag}(a^2,x^2,b^2).
\tag{P6}
\]

For each of the seven spectator spatial matrices $z_j$, $3\le j\le9$, the squared linearization is $\langle z_j,\Lambda z_j\rangle$. On the active pair $(z_1,z_2)$, the map is

\[
M=(-D_2,D_1),\qquad MM^*=\Lambda.
\tag{P7}
\]

Thus the complete nonzero singular-value table of $L_y$ is

| Singular value | Multiplicity |
| --- | ---: |
| $2a/\sqrt N$ | $8k^2=2N^2$ |
| $2b/\sqrt N$ | $8k^2=2N^2$ |
| $2x/\sqrt N$ | $8k^2=2N^2$ |

For $ab>0$, there are $3N^2-9$ additional zero singular values. If an amplitude vanishes, merge the corresponding displayed entries into the zero list. Every zero direction is retained in the determinant below.

The positive frozen quadratic model is

\[
H_{\mathrm{lin}}=-h^2\Delta+\frac dN\|L_yz\|^2+2\Phi(y).
\tag{P8}
\]

For a singular value $\sigma$, the scalar oscillator frequency is
$\omega=\sqrt{d/N}\,\sigma$, and its zero-point energy is $h\omega=\delta\sigma$. Consequently its total bosonic zero-point energy is exactly

\[
E_{B,0}=\delta\sum_\ell\sigma_\ell
=\frac{4N}{\sqrt d}(a+b+x).
\tag{P9}
\]

Combining (P4) and (P9),

\[
\boxed{\qquad
\inf\sigma(H_{\mathrm{lin}})
=\frac{4N}{\sqrt d}(a+b-x)\ge0.
\qquad}
\tag{P10}
\]

It is zero at the commuting endpoint $ab=0$ and strictly positive at $ab>0$. Because the zero-frequency directions are free, this is a spectral infimum; the whole-space frozen operator need not have a normalizable ground state or a finite heat trace.

At fixed $U>0$ and large $x$,
$a+b-x=2ab/(a+b+x)$ is of order $\sqrt U/x$. Formula (P10) cancels the order-$x$ frozen Yukawa attraction exactly before leaving this smaller noncommuting surplus.

### Exact finite-temperature determinant

Put

\[
T=2t\sqrt d/N,\qquad f(z)=\log\cosh(Tz),
\]

\[
\mathcal D_N(t;a,b)
=2N^2\bigl[f(a)+f(b)-f(x)\bigr].
\tag{P11}
\]

The accepted Gaussian-weighted Mehler factor at full oscillator strength gives the exact ratio

\[
\boxed{\quad
\frac{\operatorname{Tr}_{\mathcal F}e^{-2\beta\Phi(y)}}
{\prod_{\ell=1}^{9d}2\cosh(\beta\delta\sigma_\ell)}
=2^{-d}e^{-\mathcal D_N(t;a,b)}.
\quad}
\tag{P12}
\]

This follows directly from the two multiplicity lists: the numerator has $4N^2$ copies of $f(x)$, while the denominator has $2N^2$ copies each of $f(a),f(b),f(x)$. The powers of two are $2^{8d}$ and $2^{9d}$, respectively, including all zero modes.

To see the sign without an external trace inequality, let
$\psi(s)=\log\cosh\sqrt s$. Its derivative is decreasing on $[0,\infty)$, so

\[
\psi(A+B)-\psi(A)
=\int_A^{A+B}\psi'(z)\,dz
\le\int_0^B\psi'(z)\,dz=\psi(B).
\]

Apply this with $A=T^2a^2$, $B=T^2b^2$. Therefore

\[
\boxed{\qquad \mathcal D_N(t;a,b)\ge0,\qquad}
\tag{P13}
\]

strictly for $t>0$ and $ab>0$. The corresponding normalized logarithmic difference is

\[
-\frac{\mathcal D_N}{d}
\longrightarrow
2\left[\log\cosh(2tx)-\log\cosh(2ta)-\log\cosh(2tb)\right]\le0.
\tag{P14}
\]

There is also an explicit positive floor in terms of the actual quartic interaction. On a fixed interval $[0,S]$, put
$m(S)=\min_{0\le z\le S}[-\psi''(z)]>0$, with $-\psi''(0)=1/6$. The double-integral identity gives

\[
\psi(A)+\psi(B)-\psi(A+B)
=-\int_0^A\int_0^B\psi''(u+v)\,du\,dv
\ge m(A+B)AB.
\]

Using (P3),

\[
\frac{\mathcal D_N}{d}
\ge16m(T^2x^2)t^4U(y).
\tag{P15}
\]

In particular, for small fixed $t$,

\[
\frac{\mathcal D_N}{d}
=\frac83t^4U(y)+O(t^6x^2U(y)).
\tag{P16}
\]

The sign in (P13) is exact at every temperature; the expansion is only a supplementary small-$t$ description.

### Actual local affine comparison

This is an application of the accepted local interface, not an identification of the full nonlinear Hessian with $L_y^*L_y$. The exact quadratic identity is

\[
B(y+z)=L_y(z+y/2)+B(z).
\tag{P17}
\]

For the displacement tube

\[
\Omega_{y,\eta,M}
=y+\left\{z:|z|<\eta,\quad
\left\|\sum_i z_i^2\right\|^{1/2}<M\eta/\sqrt N\right\},
\tag{P18}
\]

the accepted full-Fock Dirichlet comparison is

\[
H_{\Omega}\ge
-h^2\Delta+(1-\varepsilon)\frac dN
\|L_y(z+y/2)\|^2+2\Phi(y)-E_{\eta,\varepsilon},
\]

\[
E_{\eta,\varepsilon}=2M^2\eta^4/\varepsilon+8\sqrt2\eta,
\qquad0<\varepsilon<1.
\tag{P19}
\]

The accepted Gaussian-weighted Mehler estimate keeps every zero frequency and bounds the oscillator heat trace by
$e^{d\eta^2/t}$ times the ratio in (P12), with all bosonic arguments reduced by $r_\varepsilon=\sqrt{1-\varepsilon}$. Its exact Pauli logarithm is

\[
-d\log2+2N^2\left[2f(x)-f(r_\varepsilon a)
-f(r_\varepsilon b)-f(r_\varepsilon x)\right].
\tag{P20}
\]

Since $0\le(\log\cosh)'\le1$ on the nonnegative axis, the loss relative to (P12) is at most

\[
\beta\,\frac{4N}{\sqrt d}(1-r_\varepsilon)(a+b+x).
\tag{P21}
\]

Combining the actual form comparison with trace/eigenvalue monotonicity gives the explicit local heat estimate

\[
\boxed{\begin{aligned}
\log\operatorname{Tr}_{L^2(\Omega_{y,\eta,M})\otimes\mathcal F}
e^{-tdH_{\Omega_{y,\eta,M}}}
\le{}&d\left(\frac{\eta^2}{t}-\log2\right)
-\mathcal D_N(t;a,b)\\
&+td\left[
\frac{2M^2\eta^4}{\varepsilon}+8\sqrt2\eta
+\frac{4N}{\sqrt d}(1-\sqrt{1-\varepsilon})(a+b+x)
\right].
\end{aligned}}
\tag{P22}
\]

The general positive curvature error of order $U(y)^{1/4}$ has disappeared. There is instead the nonpositive explicit term $-\mathcal D_N$. This is a genuine estimate for the actual nonlinear full-Fock Dirichlet operator on (P18), with the stated local comparison errors. A tube translated to one nonzero center is generally not gauge invariant; (P22) is not an actual Gauss-band heat estimate or a global heat bound.

### Full quartic Taylor Hessian

The exact second-order expansion is

\[
2U(y+z)=2U(y)+\langle\nabla(2U)(y),z\rangle
+\frac dN Q_y(z)+O(|z|^3),
\]

\[
Q_y(z)=\|L_yz\|^2
+2\operatorname{Re}\langle[y_1,y_2],[z_1,z_2]\rangle.
\tag{P23}
\]

If $M_y$ represents $Q_y$, then
$\nabla^2(2U)(y)=2(d/N)M_y$.
The eigenvalues below are those of $M_y$; multiplying by $d/N$ gives the Taylor quadratic coefficients, and multiplying by $2d/N$ gives the actual Hessian eigenvalues.

On one Pauli triplet write the active variations as $u$ in $z_1$ and $v$ in $z_2$. Direct Pauli multiplication gives

\[
Q_{12}(u,v)=\frac4N\left[
b^2u_2^2+a^2v_2^2+b^2u_3^2+a^2v_1^2
+4ab\,u_3v_1-2ab\,u_1v_3\right].
\tag{P24}
\]

The term missing from the positive linearization is exactly

\[
\frac{8ab}{N}(u_3v_1-u_1v_3).
\tag{P25}
\]

The seven spectator spatial directions have the same positive form (P6). The complete ambient spectrum at $ab>0$ is therefore

| Eigenvalue of $M_y$ | Multiplicity |
| --- | ---: |
| $4a^2/N$ | $8k^2$ |
| $4b^2/N$ | $8k^2$ |
| $4x^2/N$ | $7k^2$ |
| $\frac2N[x^2+\sqrt{x^4+12a^2b^2}]$ | $k^2$ |
| $\frac2N[x^2-\sqrt{x^4+12a^2b^2}]$ | $k^2$ |
| $4ab/N$ | $k^2$ |
| $-4ab/N$ | $k^2$ |
| $0$ | $9(k^2-1)$ |

The radial pair comes from
$\frac4N\begin{pmatrix}b^2&2ab\\2ab&a^2\end{pmatrix}$
on $(u_3,v_1)$; the signed pair comes from
$\frac4N\begin{pmatrix}0&-ab\\-ab&0\end{pmatrix}$
on $(u_1,v_3)$. The table counts $9d$ directions. Thus

\[
\boxed{\qquad\text{ambient negative index of the full Hessian}=2k^2=N^2/2.\qquad}
\tag{P26}
\]

The curvature correction $M_y-L_y^*L_y$ has eigenvalues $\pm4ab/N$, each with multiplicity $2k^2$. It is of the same quadratic order as the linearized potential and cannot be omitted from a literal Taylor oscillator. On the whole linear tangent space the full quadratic Taylor model is unbounded below.

### Gauge direction and horizontal Hessian

For $ab>0$, the gauge map

\[
G_y\xi=(i[\xi,y_i])_{i=1}^9
\tag{P27}
\]

has kernel of dimension $k^2-1$, the scalar Pauli centralizer, and image of dimension $3k^2$. On each active six-dimensional block, its image is spanned by $u_2$, $v_2$, and

\[
g=(-a,b)/x\quad\text{in the }(u_1,v_3)\text{ plane}.
\]

The perpendicular unit vector in that plane is $p=(b,a)/x$. In the ordered basis $(g,p)$, the full quadratic matrix is

\[
\frac1{Nx^2}
\begin{pmatrix}
8a^2b^2&4ab(a^2-b^2)\\
4ab(a^2-b^2)&-8a^2b^2
\end{pmatrix}.
\tag{P28}
\]

Thus the gauge tangent space is not generally an invariant subspace of the ambient Hessian. Its restricted quadratic form is positive, with coefficients $4b^2/N$, $4a^2/N$, and $8a^2b^2/(Nx^2)$.

On the horizontal slice $\ker G_y^*$, the full compressed spectrum consists of the seven spectator copies of $4a^2/N,4b^2/N,4x^2/N$, the same two radial eigenvalues in the preceding table, the coefficient

\[
-\frac{8a^2b^2}{Nx^2}
\tag{P29}
\]

on $p$, and the $9(k^2-1)$ scalar zero modes. Every listed non-scalar entry has multiplicity $k^2$. In particular the horizontal negative index is again $2k^2$.

In the actual Taylor quadratic coefficient $(d/N)M_y$, its two negative branches become exactly

\[
\boxed{\qquad
-\frac{12U(y)}{x^2+\sqrt{x^4+12a^2b^2}},
\qquad -\frac{4U(y)}{x^2},
\qquad}
\tag{P30}
\]

each repeated $k^2$ times. Since
$x^2\le\sqrt{x^4+12a^2b^2}\le2x^2$, the first magnitude lies between $4U/x^2$ and $6U/x^2$. Both horizontal instabilities are therefore of order $U/x^2$, while the ambient off-axis branch is of order $\sqrt U$.

Gauge invariance does not require an ambient Hessian kernel at this noncritical background. With $F=2U$,

\[
(\nabla F)_1=\frac{8db^2}{N^2}y_1,\qquad
(\nabla F)_2=\frac{8da^2}{N^2}y_2,
\tag{P31}
\]

and gauge covariance gives
$\nabla^2F(y)G_y\xi=(i[\xi,(\nabla F)_i])_i$.
Along the curved orbit $y(s)=e^{is\xi}ye^{-is\xi}$, the correct invariance identity is

\[
\langle\nabla^2F(y)y'(0),y'(0)\rangle
+\langle\nabla F(y),y''(0)\rangle=0.
\tag{P32}
\]

The orbit acceleration pairs with the nonzero gradient and cancels the ambient tangent contribution. The matrices in (P28)–(P30) are consequently statements about a linear orthogonal compression, not a derived nonlinear quotient Hamiltonian.

### What can and cannot be removed as gauge

The gauge distinction is visible already in the positive Gram model. Its active singular-value directions of magnitudes $2b/\sqrt N$ and $2a/\sqrt N$ are precisely the gauge directions $u_2$ and $v_2$. Only the active singular value $2x/\sqrt N$ is horizontal; the horizontal active block has two additional zero directions.

If one formally removed the $3k^2$ gauge tangent coordinates from that Euclidean Gram oscillator, its positive singular values would have multiplicities $7k^2$ for $2a/\sqrt N$, $7k^2$ for $2b/\sqrt N$, and $8k^2$ for $2x/\sqrt N$. Its bosonic zero-point sum would then be

\[
\frac{N}{2\sqrt d}\bigl[7(a+b)+8x\bigr].
\tag{P33}
\]

Keeping the entire unchanged fermion ground energy beside this formal deletion would give
$N[\tfrac72(a+b)-4x]/\sqrt d$, which can be negative. That computation is not a physical Gauss reduction: the Gauss constraint also couples the fermion generators to the orbit derivatives, and the quotient metric and orbit geometry have not been included. It explains why deleting apparently gauge bosonic modes while keeping the full frozen fermion trace would lose a needed part of (P10)–(P12).

At the commuting endpoint the stabilizer enlarges, so the dimension of the gauge orbit changes; taking a naive fixed-rank gauge deletion through that endpoint is also invalid.

### Result and remaining interface

The established mechanism is the exact Pauli compensation (P10), the favorable full determinant (P12)–(P15), and the improved actual local full-Fock heat bound (P22). This removes the previous general $U^{1/4}$ curvature cost at the Pauli center while keeping every bosonic zero mode and every fermion multiplicity.

The full Hessian calculation supplies the complementary limitation: the true quadratic Taylor potential has an extensive negative index even on a linear horizontal slice. Its negative horizontal size is explicitly only $O(U/x^2)$, but neither that smallness nor the frozen cancellation is a proof of an actual invariant Gauss-band oscillator reduction. An invariant orbit-tube estimate, source occupancy, or a valid global quantum comparison is a separate interface. No such interface is inferred here from the translated local tube.


## Native orbit-tube gap

This section concerns an additional operator with a Dirichlet boundary on the orbit tube itself. Unlike the original-Hamiltonian localized trace in (L22), its gap genuinely includes boundary confinement.

Let $\Omega\subset T_\eta(y_0)$ be invariant, with $|y_0|=x$, and let $K_\Omega=-h^2\Delta_\Omega^D$. The orbit cover in (L19)–(L21) gives

\[
|\Omega|\le M_N(x,\eta)\frac{\pi^{n/2}(2\eta)^n}{\Gamma(n/2+1)},
\qquad n=9d.
\tag{O1}
\]

The scalar Dirichlet heat-kernel bound implies, for every $\beta>0$,

\[
e^{-\beta\lambda_1(K_\Omega)}
\le\operatorname{Tr}e^{-\beta K_\Omega}
\le|\Omega|(4\pi\beta h^2)^{-n/2}.
\tag{O2}
\]

Optimizing the resulting lower bound on $\lambda_1$ at $\beta=e|\Omega|^{2/n}/(4\pi h^2)$ yields

\[
\lambda_1(K_\Omega)\ge\frac{2\pi n h^2}{e|\Omega|^{2/n}}.
\tag{O3}
\]

Using (O1), $h=d^{-1}$, and $\Gamma(n/2+1)^{2/n}\ge n/(2e)$ gives the completely explicit estimate

\[
\lambda_1(K_\Omega)
\ge\frac{9\Gamma(9d/2+1)^{2/(9d)}}{2ed\eta^2}
\left(1+\frac{4\pi x}{\eta}\right)^{-2N^2/(9d)}
\ge\frac{81}{4e^2\eta^2}
\left(1+\frac{4\pi x}{\eta}\right)^{-2N^2/(9d)}.
\tag{O4}
\]

On this native tube, the actual potential is bounded below by $-V$, where $V=8\sqrt2(x+\eta)$ generally, or $V=8Nx/\sqrt d+8\sqrt2\eta$ at the Pauli center. The actual full operator, its physical restriction, and every nonempty genuine constant-band form restriction therefore satisfy

\[
\boxed{
\inf\sigma(H_{\Omega,J})\ge
\frac{81}{4e^2\eta^2}
\left(1+\frac{4\pi x}{\eta}\right)^{-2N^2/(9d)}-V.
}
\tag{O5}
\]

There is no fermionic dimension penalty in this spectral-gap estimate. If $\eta=b/x$, the positive term grows as $x^{2-4N^2/(9d)}$, approaching $x^{14/9}$ at large rank, while the Yukawa loss grows linearly. For every $N\ge2$, the positive exponent is at least $38/27>1$. One uniform version, for $x\ge1$, is

\[
\inf\sigma(H_{\Omega,J})\ge A_bx^{38/27}-B_bx,
\]

\[
A_b=\frac{81}{4e^2b^2}(1+4\pi/b)^{-8/27},
\qquad B_b=8\sqrt2(1+b).
\tag{O6}
\]

The native tube also has the finite heat bound

\[
\operatorname{Tr}_{\rm phys}e^{-tdH_{\Omega,J}}
\le\frac{r_J M_N(x,\eta)}{\Gamma(9d/2+1)}
\left(\frac{d\eta^2}{t}\right)^{9d/2}e^{tdV}.
\tag{O7}
\]

This follows from $H_{\Omega,J}\ge K_\Omega-V$ and eigenvalue monotonicity, or from matrix kernel domination on the bounded native tube. Multiplication by $e^{tdE}$ gives an actual integer spectral-count bound for this compressed Dirichlet operator. For a constant band weight inserted into the uncompressed tube heat, the same rank factor follows from the diagonal matrix kernel, but the resulting weighted spectral occupation need not be an integer.

Neither (O5) nor (O7) transfers to the original operator merely because a cutoff is supported in the tube. A global IMS cover must pay the actual localization error, which can be of the same order as the confinement gap. The separate original-kernel argument (L22) avoids a new boundary and gives localized occupation directly, but a global count still requires support or capture information.


## Current conclusion

The established interacting result is the original-kernel estimate (L15), its actual band and weighted-band cutoff trace (L22), the endpoint refinement (A4), and the source-preserving finite-propagation transfer (S12)–(S15). The source-filter error is handled before the trace and does not acquire a fermionic entropy factor. The Pauli result (P22) is a genuine translated local full-Fock Dirichlet comparison; (O5) is a distinct native invariant-tube gap.

The current whole-core source problem remains open at the geometric interface: the actual surviving outgoing support is a complement of a buffered critical region, and neither a tube cover satisfying (A9) nor an equivalent mass-capture estimate has been established for it. The present estimates supply the precise quantum capacity of such a cover if it can be produced. No global gap, arbitrary independent-temperature source-retention theorem, or resolution of finite-mass point-spectrum accumulation is claimed.

## Seventy-first-batch continuation

The seventy-first batch makes the macro residual entropy obligation explicit and develops actual all-rank macro quantum forms and original-to-native source transfer. Normalized heat pinching retains the full coherent covariance and pays its error before counting. The full outgoing complement and fallback remain open. See [source quantum geometry](core-source-quantum-geometry.md).
