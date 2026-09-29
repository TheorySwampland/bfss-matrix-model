# Pressure limit

Status: direct estimates and conditional reduction for the exact Hamiltonian in [the problem](../input/problem.md). These statements do not establish a planar limit or the black-D0 equation of state. The fermion norm and Gaussian expectation were independently checked in the operator route; a separate review of this note is recorded in [pressure-review.md](pressure-review.md). The subsequent [thermal scaling analysis](thermal-scaling.md#logarithmic-bound) improves the small-mass upper bound to logarithmic growth, while [the vacuum floor](vacuum-floor.md) supplies a rank-uniform positive lower bound at nonzero mass.

## Definition

Write \(d=N^2-1\), \(r^2=\sum_{I,a}(x_I^a)^2\), \(\beta=1/t\), and

\[
p_{N,m}(\beta)=N^{-2}\log Z_{N,m}(\beta),\qquad
Z_{N,m}(\beta)=\operatorname{Tr}_{\mathrm{singlet}}e^{-\beta H_{N,m}}.
\]

The mass is held fixed in the identity

\[
E_{N,m}(1/\beta)=-\partial_\beta p_{N,m}(\beta),\qquad
\partial_\beta^2p_{N,m}=N^{-2}\operatorname{Var}_{\beta,m}(H_{N,m})\geq0.
\]

This pressure uses the ordinary full singlet trace, with no subtraction. In particular it is not a supertrace, nor a partition function restricted to a localized state.

## Bound at fixed mass

### Fermion estimate

Define real structure constants by \([t^a,t^b]=if^{abc}t^c\). The orthonormal fundamental trace convention gives

\[
\sum_{b,c}f^{abc}f^{a'bc}=2N\delta_{aa'}.
\]

The Yukawa term is \((i/2)\psi^{\mathsf T}A(x)\psi\) for a real antisymmetric \(16d\times16d\) matrix whose color blocks are the adjoint actions and whose spin blocks are \(\Gamma^I\). Since \(\operatorname{tr}_{16}(\Gamma^I\Gamma^J)=16\delta_{IJ}\),

\[
\|A(x)\|_{\mathrm{HS}}^2=32Nr^2.
\]

Bring \(A\) to two-dimensional skew blocks with singular values \(|a_j|\), each repeated twice. With \(\{\psi_j,\psi_k\}=\delta_{jk}\), each block contributes \(ia_j\psi_{2j-1}\psi_{2j}\), with eigenvalues \(\pm a_j/2\). Thus

\[
\|V_F(x)\|=\frac14\operatorname{tr}|iA(x)|
\leq\frac14\sqrt{16d}\,\|A(x)\|_{\mathrm{HS}}
=\sqrt{32Nd}\,r.
\]

The bosonic quartic potential is nonnegative. Completing a scalar square gives the form inequality

\[
H_{N,m}\geq \frac{P^2}{2N}+\frac{Nm^2}{4}r^2-\frac{32d}{m^2}.
\tag{1}
\]

The oscillator on the right has frequency \(m/\sqrt2\). The bound holds on the full space and hence on its invariant subspace. Compactness of the oscillator form embedding implies compact resolvent for the regulated operator. Min-max comparison of ordered eigenvalues, followed by enlarging the oscillator trace from singlets to the full space, yields

\[
Z_{N,m}(\beta)
\leq e^{32\beta d/m^2}\,2^{8d}
\left[2\sinh\left(\frac{\beta m}{2\sqrt2}\right)\right]^{-9d}.
\tag{2}
\]

No operator-monotonicity claim about the exponential is used here. The same comparison at \(\beta/2\), together with the lower spectral bound, proves finiteness of all energy moments at positive \(\beta\).

### Singlet trial state

Pair the sixteen real adjoint fermion species into eight complex species. The exterior vacuum is invariant under the adjoint gauge action. Its product with

\[
\phi_\omega(x)=\left(\frac{N\omega}{\pi}\right)^{9d/4}
\exp\left(-\frac{N\omega}{2}r^2\right),\qquad \omega>0,
\]

is therefore a normalized singlet form-domain vector. Gauge-invariant smooth radial cutoffs approximate it in the form norm. The kinetic and regulator expectations are respectively \(9d\omega/4\) and \(9dm^2/(4\omega)\). Oddness in \(x\) makes the Yukawa expectation zero. For \(I\ne J\), Wick contraction gives

\[
\left\langle-\operatorname{Tr}[X_I,X_J]^2\right\rangle
=\frac{2Nd}{(2N\omega)^2}=\frac{d}{2N\omega^2}.
\]

There are 72 ordered unequal pairs in the Hamiltonian, so

\[
\langle H_{N,m}\rangle=d\,c_m(\omega),\qquad
c_m(\omega)=\frac94\left(\omega+\frac{m^2}{\omega}\right)+\frac9{\omega^2}.
\tag{3}
\]

Spectral Jensen inequality gives \(Z\geq\langle\phi_\omega,e^{-\beta H}\phi_\omega\rangle\geq e^{-\beta dc_m(\omega)}\). Fixing \(\omega=2\) is sufficient; then \(c_m=27/4+9m^2/8\). Combining with (2),

\[
-\beta\frac{d}{N^2}c_m
\leq p_{N,m}(\beta)
\leq\frac{d}{N^2}B_m(\beta),
\quad
B_m(\beta)=\frac{32\beta}{m^2}+8\log2
-9\log\left[2\sinh\left(\frac{\beta m}{2\sqrt2}\right)\right].
\tag{4}
\]

These bounds are uniform in \(N\) at fixed positive \(m,\beta\). They are deliberately crude as \(m\downarrow0\).

### Consequence for compactness

On every compact interval \([a,b]\subset(0,\infty)\), (4) bounds the convex functions \(p_{N,m}\) on the larger interval \([a/2,2b]\). Their secant slopes then give a uniform derivative bound on \([a,b]\). Explicitly, if \(L_m(\beta)=-\beta c_m\) and \(U_m(\beta)=\max\{0,B_m(\beta)\}\), then

\[
\frac{L_m(\beta)-U_m(\beta+h)}h
\leq E_{N,m}(1/\beta)
\leq\frac{U_m(\beta-h)-L_m(\beta)}h,
\qquad 0<h<\beta.
\tag{5}
\]

Arzelà–Ascoli and a diagonal extraction give a subsequence of \(N\) along which \(p_{N,m}\) converges locally uniformly on \((0,\infty)\) to a finite convex pressure. At every differentiability point of this subsequential pressure, the energy converges along that same subsequence. A convex function of one variable has at most countably many nondifferentiability points.

This is genuine fixed-mass subsequential control for the Hamiltonian in the question. It does not identify a unique pressure, a unique energy limit, or any mass-removal limit. In particular, compactness must not be relabeled as full-sequence convergence.

## Uniform finite compression

The subsequent [Galerkin theorem](planar-variational-route.md), with [independent review](galerkin-review.md), proves a stronger approximation statement for this same pressure. Let \(Q_N=T+Nr^2/2-9d/2\) be the frequency-one bosonic occupation operator, and compress the exact Hamiltonian to its full-singlet subspace with \(Q_N\le KN^2\), retaining every compatible fermion state. If \(p_{N,m}^{(K)}\) is the resulting normalized pressure, then for fixed \(m>0\) and compact \(I\subset(0,\infty)\),

\[
0\le p_{N,m}(\beta)-p_{N,m}^{(K)}(\beta)
\le C_{m,I}\frac{1+\log K}{K},
\qquad N\ge2,\quad\beta\in I,
\]

for all sufficiently large \(K\), with constants independent of rank. The proof localizes in occupation space, using the Hamiltonian's bandwidth four and the Gibbs state's first oscillator moment, then controls the discarded branch's entropy. It uses neither a time discretization nor a fermion phase replacement.

Consequently the rank limsup and liminf of \(p_{N,m}\) are the respective \(K\to\infty\) limits of those of \(p_{N,m}^{(K)}\). A unique rank limit at every fixed cutoff, or a vanishing gap between those two cutoff envelopes as \(K\to\infty\), would prove full pressure convergence. That rank comparison remains unproved; constants need not remain bounded as \(m\downarrow0\), and pressure approximation does not establish differentiability at every temperature.

## Derivative criterion

Here is an elementary useful replacement for an unjustified exchange of a thermodynamic limit and a derivative.

**Lemma.** Let differentiable convex functions \(f_j\) on an open interval converge pointwise to a finite function \(f\). At every point \(\beta\) where \(f\) is differentiable, \(f_j'(\beta)\to f'(\beta)\).

**Proof.** For each \(h>0\) with \(\beta\pm h\) in the interval,

\[
\frac{f_j(\beta)-f_j(\beta-h)}h
\leq f_j'(\beta)
\leq\frac{f_j(\beta+h)-f_j(\beta)}h.
\]

First take liminf and limsup in \(j\), then let \(h\downarrow0\). The two bounds tend to \(f'(\beta)\). The same argument applies to any subgradient if the approximating functions are only convex. ∎

Consequently, a sufficient route to the two energy limits in the problem is:

1. Prove finite pointwise full-sequence convergence \(p_{N,m}\to p_m\) on an open \(\beta\)-interval, for every sufficiently small fixed positive \(m\).
2. Prove differentiability of \(p_m\) at every temperature where the energy limit is claimed.
3. Prove finite pointwise convergence \(p_m\to p_0\) as \(m\downarrow0\) on that interval, and differentiability of \(p_0\) at every claimed temperature.

Then \(E_m(1/\beta)=-p_m'(\beta)\) and \(e(1/\beta)=-p_0'(\beta)\), along the full sequences requested. Pointwise convergence by itself proves energy convergence only at differentiability points. These are sufficient conditions, not claimed necessary conditions; the target concerns energies and may hold without this particular pressure construction.

## Mass derivative

Let \(s=m^2>0\) and \(R_{N,s}(\beta)=N^{-1}\langle r^2\rangle_{\beta,\sqrt{s}}\). The [operator audit](operator-audit.md#positivity) establishes \(H_N\geq0\), so the perturbing form \(W=Nr^2/2\) obeys \(0\leq W\leq H_{N,\sqrt{s}}/s\) as forms. On compact positive-mass intervals the forms have a common domain and equivalent form norms. Local analytic form perturbation and the finite trace of \(H_{N,\sqrt{s}}e^{-\beta H_{N,\sqrt{s}}}\) therefore justify the finite first-moment trace derivative

\[
\partial_s p_{N,\sqrt{s}}(\beta)=-\frac\beta2 R_{N,s}(\beta)\leq0.
\tag{6}
\]

Alternatively, monotonicity follows from min-max without differentiation. If \(p_m\) exists for all small masses, it is monotone as mass decreases, so its zero-mass limit exists as an extended real number. Establishing its finiteness is still a separate requirement.

A concrete sufficient estimate worth seeking is

\[
R_{N,s}(\beta)\leq C(\beta)s^{-\alpha}+\frac{a_N(\beta)}s,
\qquad 0<s\leq M^2,\quad \alpha<1,\quad a_N(\beta)\longrightarrow0,
\tag{7}
\]

uniformly over this mass interval. Integrating (6) gives, for fixed \(0<m<M\),

\[
0\leq p_{N,m}-p_{N,M}
\leq\frac{\beta C}{2(1-\alpha)}
\left(M^{2(1-\alpha)}-m^{2(1-\alpha)}\right)
+\beta a_N\log(M/m).
\tag{8}
\]

Taking \(N\to\infty\) at fixed masses eliminates the last term. If the fixed-mass pressures exist, (8) proves finite mass removal and a modulus of continuity. The term \(a_N/s\) deliberately permits a subplanar infrared divergence at every finite \(N\); demanding an integrable radius bound uniform in all \(N\) would exclude the very mechanism the prescription intends to handle. Neither (7) nor an adequate replacement has been established for BFSS here.

Mass monotonicity of pressure does not imply mass monotonicity of energy. For example, the positive perturbation \(H_s=\operatorname{diag}(0,1+s)\) has energy \((1+s)/(1+e^{\beta(1+s)})\), whose derivative at \(s=0,\beta=2\) is negative. The energy can decrease when a positive operator is added.

### Regulator energy

There is a useful additional conclusion if finite pressure removal can be established. The map \(s\mapsto p_{N,\sqrt{s}}(\beta)\) is convex. Indeed, the Gibbs variational formula expresses

\[
\log Z_{N,\sqrt{s}}(\beta)
=\sup_\rho\left\{S(\rho)-\beta\operatorname{Tr}\rho(H_N+sW)\right\}
\]

as a supremum of affine functions of \(s\). It is enough to take finite-rank density matrices with finite form energy on the common positive-mass form domain. This avoids any assumption about unbounded second derivatives. Convexity and the backward secant at \(s/2,s\) imply

\[
0\leq\frac{\langle sW\rangle}{N^2}
=-\frac{s}{\beta}\partial_s p_{N,\sqrt{s}}(\beta)
\leq\frac2\beta\left[p_{N,\sqrt{s/2}}(\beta)-p_{N,\sqrt{s}}(\beta)\right].
\tag{9}
\]

If the full-sequence pressures exist at positive mass and their mass-removal limit is finite, (9) proves

\[
\lim_{s\downarrow0}\limsup_{N\to\infty}\frac{\langle sW\rangle}{N^2}=0.
\]

This needs no differentiability of the limiting pressure with respect to mass. It also resolves the convention difference identified in the [source audit](source-audit.md#regulator-and-ensemble-audit): \(-d\log Z/d\beta\) while holding \(\beta m\) fixed gives \(\langle H_{N,m}-2sW\rangle\), whereas the problem uses \(-\partial_\beta\log Z\) at fixed \(m\) and obtains \(\langle H_{N,m}\rangle\). Their normalized difference vanishes under the stated pressure hypotheses. Those hypotheses remain unproved; the result licenses no subtraction at finite mass.

## Low-temperature reduction

Let \(A\) denote the exact target coefficient, and set \(\alpha=9/5\). If the preceding pressure route is justified and one can show

\[
p_0(\beta)=s_*+K\beta^{-\alpha}+o(\beta^{-\alpha}),
\qquad K=\frac{5A}{9},\quad \beta\to\infty,
\tag{10}
\]

then convexity already controls the derivative of the remainder; a separate formal differentiation of the little-o term is unnecessary. For \(0<h<1\), let \(g(\beta)\) be any subgradient of \(p_0\). Secants at \((1-h)\beta,\beta,(1+h)\beta\) give

\[
\frac{1-(1+h)^{-\alpha}}h
\leq \liminf_{\beta\to\infty}\frac{-g(\beta)}{K\beta^{-\alpha-1}}
\leq \limsup_{\beta\to\infty}\frac{-g(\beta)}{K\beta^{-\alpha-1}}
\leq\frac{(1-h)^{-\alpha}-1}h.
\]

Letting \(h\downarrow0\) proves \(-g(\beta)\sim\alpha K\beta^{-\alpha-1}\), hence \(e(t)\sim A t^{14/5}\) when \(e\) is identified with \(-p_0'\). A constant residual entropy density \(s_*\) cancels from this argument. The absent linear term in (10) is substantive: a planar vacuum-energy density would change the conclusion. No vacuum energy has been subtracted in this note.

Conversely, if the pressure identification holds and \(e(1/\beta)\sim A\beta^{-14/5}\), integration implies (10) for some finite \(s_*\). Thus the hard coefficient problem can be expressed as the pressure asymptotic (10), with the same unresolved physics and the required differentiability checks made explicit.

## Remaining obstacle

The estimates above establish boundedness and compactness, not uniqueness. Three concrete missing statements remain: a unique full-sequence pressure (or a direct energy argument), sufficient control of the scalar radius after the planar limit, and the \(\beta^{-9/5}\) pressure coefficient for the full singlet ensemble. None follows from finite-N confinement, perturbative planar counting, or the black-hole prediction alone.

The subsequent [cutoff rank analysis](cutoff-rank-comparison.md) proves the full-sequence fermion-singlet entropy limit \(s_F=\lim_NN^{-2}\log M_N\), with \(13149642707/3273098400\le s_F\le8\log2-1\). For the actual BFSS compression to \(Q_N\le L_N=o(\sqrt N)\), its pressure tends locally uniformly to \(s_F-\beta(45+9m^2)/4\). Its gap below the full pressure has liminf at least \(\beta(9/2+9m^2/8)>0\). Thus these small windows have a unique limit but do not approximate the required pressure. Reference entropy also converges for every \(L_N=o(N^2)\); the displayed pressure-gap result is proved only in the smaller range. The extensive interacting cutoff in the uniform Galerkin route remains unresolved.

The calculations in this note are direct deductions from the supplied Hamiltonian. They do not rely on an external assertion of a BFSS thermodynamic-limit theorem.
