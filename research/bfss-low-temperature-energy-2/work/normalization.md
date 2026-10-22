# Hamiltonian normalization and finite-rank consequence

The normalization in the [specified proposition](../input/21-bfss-low-temperature-energy.md) is internally consistent with the supersymmetric Hamiltonian in the two accepted input papers. It gives no direct convention-based proof or refutation of the thermal claim. The exact change of variables below makes the limitation of fixed-rank spectral information explicit.

The source versions are the [threshold-state manuscript](../input/openai/threshold-bound-state/sections/01-introduction.tex), dated 2026-09-24, and the [positive-eigenvalue manuscript](../input/openai/positive-eigenvalues/positive-eigenvalues-relative-su2-bfss.tex), dated 2026-10-05, both at source commit `1581d4c`. Their stated theorems are accepted under the input policy; no audit of their proofs is performed here. The coefficient and the sequential limits remain unresolved by this calculation.

## Component identity

Write \([t^a,t^b]=if_{abc}t^c\), with the ordinary matrix commutator and \(\operatorname{Tr}(t^at^b)=\delta_{ab}\). The tensor \(f\) is real and totally antisymmetric. Expanding the displayed Yukawa term gives

\[
\begin{aligned}
F(X)
&=-\frac12\sum_{i,\alpha,\beta}
  \operatorname{Tr}\bigl(\psi_\alpha\Gamma^i_{\alpha\beta}[X_i,\psi_\beta]\bigr)\\
&=\frac i2 f_{abc}x_i^a\Gamma^i_{\alpha\beta}
  \psi_\alpha^b\psi_\beta^c.
\end{aligned}
\]

The last expression is Hermitian: reversing the order of the two fermions changes the sign of the antisymmetric color coefficient, while complex conjugation changes the sign of \(i\). The CAR scalar contribution vanishes by antisymmetry. This is exactly the component expression `eq:potential` in the positive-eigenvalue manuscript. In particular, the absence of an explicit \(i\) in the matrix-trace formulation is correct.

With \(\Gamma^{ij}=[\Gamma^i,\Gamma^j]/2\), define on the invariant smooth compactly supported core

\[
Q_{N,\alpha}
=\frac1{\sqrt N}p_i^a\Gamma^i_{\alpha\beta}\psi_\beta^a
 +\frac{\sqrt N}{2}f_{abc}x_i^bx_j^c
   \Gamma^{ij}_{\alpha\beta}\psi_\beta^a.
\]

The massless square identity in the threshold-state manuscript, Section 2, Proposition `prop:square`, after the dilation below, yields

\[
\langle\Phi,H_N\Phi\rangle
=\frac1{16}\sum_{\alpha=1}^{16}\|Q_{N,\alpha}\Phi\|^2
\ge0.
\]

The sum over both ordered spatial pairs \((i,j)\) in the bosonic term is consistent with this identity. Its value is

\[
-\frac N4\sum_{i,j}\operatorname{Tr}[X_i,X_j]^2
=\frac N2\sum_{i<j}\|[X_i,X_j]/i\|_{\mathrm{HS}}^2.
\]

The self-adjoint closure specified by the problem has this nonnegative form realization. The operator on the core and the form realization agree there; essential self-adjointness stipulated by the closure formulation identifies their extensions. Consequently \(H_{N,m}\ge0\), with the positive mass term retaining the energy zero fixed in the question.

## Exact dilation

Let \(D_N=9(N^2-1)\), and let \(h_N\) denote the massless Hamiltonian of the accepted papers, whose kinetic coefficient is \(1/2\) and whose quartic coefficient is \(-1/4\). Define

\[
h_{N,\mu}=h_N+\frac{\mu^2}{2}|Y|^2,
\qquad
(U_a\phi)(x)=a^{-D_N/2}\phi(x/a).
\]

The dilation is unitary and commutes with the gauge action. It satisfies \(U_a^{-1}XU_a=aY\) and \(U_a^{-1}PU_a=a^{-1}P_Y\). Taking \(a=N^{-1/3}\) gives the exact operator identity

\[
\boxed{\quad
U_{N^{-1/3}}^{-1}H_{N,m}U_{N^{-1/3}}
=N^{-1/3}h_{N,N^{1/3}m}.
\quad}
\]

This includes the mass term: \(Nm^2|X|^2/2\) becomes \(N^{1/3}m^2|Y|^2/2\). All factors are fixed by the specified coupling \(g_N^2=1/N\).

Writing \(z_{N,\mu}(\tau)=\operatorname{Tr}_{\rm singlet}\exp(-h_{N,\mu}/\tau)\), one obtains

\[
Z_{N,m}(t)=z_{N,N^{1/3}m}(N^{1/3}t),
\]

\[
E_{N,m}(t)
=\frac{N^{-1/3}}{N^2}
\frac{\operatorname{Tr}_{\rm singlet}
 \bigl(h_{N,N^{1/3}m}e^{-h_{N,N^{1/3}m}/(N^{1/3}t)}\bigr)}
 {z_{N,N^{1/3}m}(N^{1/3}t)}.
\]

Thus the first limit in the proposition, with fixed positive \(t,m\), corresponds to both temperature and mass tending to infinity in the fixed-coupling normalization used in the papers. Their ratio stays \(m/t\), while the rank also varies. A fixed-rank statement about zero-energy states or positive eigenvalues supplies no estimate uniform in this joint scaling.

In particular, the threshold theorem transfers exactly to \(\dim\ker H_N=1\) at each fixed \(N\). The positive-eigenvalue theorem transfers to infinitely many positive eigenvalues of \(H_2\), scaled by \(2^{-1/3}\). Neither statement gives a planar density of thermal states, a regulator-removal estimate, or the coefficient in the question. The \(N=2\) theorem does not assert an analogous result at all ranks.

## Regulated ground energy

Let \(\varepsilon_N(m)=\inf\sigma(H_{N,m})\). At every fixed \(N\ge2\) and \(m>0\),

\[
\varepsilon_N(m)>0,
\qquad
\lim_{m\downarrow0}\varepsilon_N(m)=0.
\]

Here is a proof that does not assume a finite second moment of the threshold state. Confinement gives compact resolvent, so if \(\varepsilon_N(m)=0\), there would be a normalized zero eigenvector \(\Phi\). Nonnegativity of both summands in the closed form implies \(\|\,|X|\Phi\|=0\), which forces \(\Phi=0\) in the ambient \(L^2\) space, a contradiction. For the limit, the accepted threshold theorem gives a normalized vector of zero massless form energy. The invariant compactly supported form core approximates it. For each \(\eta>0\), choose a normalized core vector \(\phi_\eta\) with massless form energy below \(\eta\). Then

\[
0\le\varepsilon_N(m)
\le \eta+\frac{Nm^2}{2}\|\,|X|\phi_\eta\|^2.
\]

First sending \(m\) to zero and then \(\eta\) to zero proves the claim. This argument provides no rate uniform in \(N\).

For fixed \(N,m>0\), finiteness of the heat and energy traces and the discrete spectrum further give

\[
\lim_{t\downarrow0}E_{N,m}(t)
=\frac{\varepsilon_N(m)}{N^2}>0.
\]

Consequently cooling at fixed rank and fixed mass would make \(E_{N,m}(t)/t^{14/5}\) diverge. This is compatible with the proposition, whose limit order removes mass after taking rank to infinity and before cooling. The finite-rank consequence therefore illustrates why changing the limit order cannot decide the stated problem.

## Global eigenvalue order and protected sector

The distinction between global and symmetry-resolved eigenvalue order becomes sharp as the scalar regulator is removed. In this section the standard massless spectral input is

\[
\inf\sigma_{\mathrm{ess}}(H_N)=0.
\]

This is the continuum-threshold result of [de Wit–Lüscher–Nicolai, *The supermembrane is unstable*, Nuclear Physics B 320 (1989), 135–159](https://doi.org/10.1016/0550-3213(89)90214-9), also stated in the accepted threshold-state manuscript's introduction. The gauge-invariant Hamiltonian convention and the continuum result are discussed by de Wit in [the 1997 author review, Sections 1 and 4](https://arxiv.org/html/hep-th/9701169v1). We use only the essential-spectrum threshold, not an exclusion of embedded point spectrum.

Let \(\varepsilon_{N,j}(m)\), \(j=1,2,\ldots\), be the globally ordered eigenvalues of \(H_{N,m}\), including multiplicities. For every fixed \(N,j\),

\[
\boxed{\lim_{m\downarrow0}\varepsilon_{N,j}(m)=0.}
\]

Indeed, for every \(\eta>0\), the spectral subspace of \(H_N\) in \([0,\eta]\) is infinite dimensional. Choose \(j\) independent vectors there and approximate them in the form norm by invariant compactly supported smooth vectors. Their span \(L\) can be chosen so that

\[
\sup_{\phi\in L,\,\|\phi\|=1}q_N[\phi]\le2\eta,
\qquad
C_L=\frac N2\sup_{\phi\in L,\,\|\phi\|=1}\|\,|X|\phi\|^2<\infty.
\]

Min–max gives \(0\le\varepsilon_{N,j}(m)\le2\eta+C_Lm^2\). Taking the two limits proves the assertion. The eigenvalues are monotone in \(m^2\). This proof again avoids moment assumptions on massless eigenvectors.

In contrast, fix an \(\mathrm{SU}(2)\) physical \(\operatorname{Spin}(9)\) isotypic sector \(\mathscr H_\lambda\) satisfying the compactness and nonzero-sector conditions of Proposition `prop:confinement` in the positive-eigenvalue manuscript. Explicitly, choose the integer cutoff \(k\) there so that \((k+9)/3-C>0\), and require \(\lambda_2>k+M\). The scalar mass commutes with rotations, so it preserves this sector. Let \(\varepsilon_{\lambda,j}(m)\) denote the sector-ordered eigenvalues in the physical coupling normalization. Then

\[
\boxed{\lim_{m\downarrow0}\varepsilon_{\lambda,j}(m)
=\varepsilon_{\lambda,j}(0)>0.}
\]

The lower bound \(\varepsilon_{\lambda,j}(m)\ge\varepsilon_{\lambda,j}(0)\) follows from form ordering. For the upper bound, approximate the span of the first \(j\) massless sector eigenvectors by the sector form core supplied by Lemma `lem:rotations` in that manuscript. Min–max yields

\[
\varepsilon_{\lambda,j}(m)
\le\varepsilon_{\lambda,j}(0)+\eta+C_{\lambda,j,\eta}m^2.
\]

Sending \(m\) and then \(\eta\) to zero proves convergence. Compact resolvent and the trivial kernel give the strictly positive limiting value. This reasoning applies to the accepted compact sector; it does not assume that every fixed rotation sector has compact resolvent.

Every such positive branch therefore moves to unbounded global spectral index as \(m\downarrow0\). To see this, put \(c=\varepsilon_{\lambda,j}(0)/2\). For any fixed \(K\), the first assertion eventually gives \(\varepsilon_{2,K}(m)<c\), whereas the protected branch stays above \(2c\). Thus at least \(K\) global eigenvalues lie below it. This is a direct mechanism by which infinitely many genuine positive eigenvalues coexist with collapse of every fixed globally ordered regulated level to threshold. The accepted positive-eigenvalue theorem cannot be inserted as a list of the low-lying globally ordered levels in the ordinary canonical trace.
