# Supercharge transfer diagnostic

The zeroth, second, and fourth supercharge transfer moments, ordinary odd KMS, and the exact mass-breaking commutator identities do not by themselves bound the sixth transfer moment. A one-dimensional supersymmetric quartic oscillator realizes this failure in an actual ordinary Gibbs state. This is a diagnostic of the abstract inference, not a BFSS counterexample: it has two fermion states, an adjustable quartic coupling, and no BFSS color structure or sixteen-supercharge algebra.

The complete [entry](../ENTRY.md) and [problem](../input/problem.md) were read. The [physical supercharge reduction](gibbs-stress19.md) remains valid and its sufficient sixth-moment hypothesis remains unproved. This short calculation is separate from that reviewed package.

## Operator

On \(L^2(\mathbb R)\otimes\mathbb C^2\), fix \(m,\beta>0\) and let

\[
\begin{aligned}
Q_g&=K+W_g,
&K&=\frac{\sigma_1p}{\sqrt2},
&W_g&=\frac{g\sigma_2x^2}{\sqrt2},\\
H_{0,g}&=Q_g^2
=\frac{p^2}{2}+\frac{g^2x^4}{2}+gx\sigma_3,
&H_g&=H_{0,g}+\frac{m^2x^2}{2},
&S&=\frac{x\sigma_1}{\sqrt2}.
\end{aligned}
\tag{1}
\]

Use the usual self-adjoint Schrödinger realization; the quartic term dominates the linear matrix potential, so its form is confining and all positive-temperature heat traces are finite. Fermion parity is \(\sigma_3\). The Hamiltonian is even and \(Q_g,K,W_g,S\) are odd. Expectations below are the ordinary Gibbs trace over the entire two-component Hilbert space.

Direct Pauli algebra gives exactly

\[
[H_g,Q_g]=im^2S,
\qquad
[H_g,S]=i(-K+2W_g),
\qquad
\operatorname{ad}_{H_g}^2Q_g=m^2(3K-2Q_g).
\tag{2}
\]

Also \(Q_g^2=H_g-M\), \(K^2=T\), \(W_g^2=V\), \(\{K,W_g\}=F\), and \(S^2=x^2/2\), with \(M=m^2x^2/2\). Thus the source identity and the quadratic relation that produce the physical transfer formulas are retained, with the kinetic mass convention corresponding to \(N=1\). The large parameter below labels this toy family; it is not a matrix rank.

Define the positive even ordinary transfer measure

\[
\nu_g=\sum_{a,b}(p_a+p_b)|(Q_g)_{ab}|^2\delta_{E_b-E_a},
\qquad
\mu_j(g)=\int\omega^j\,d\nu_g,
\qquad
P_6(g)=\int\omega^2(\omega^2-m^2)^2\,d\nu_g.
\tag{3}
\]

Equations (1)–(2) give the same moment relations

\[
\mu_0=2\langle H_{0,g}\rangle,
\qquad
\mu_2=m^4\langle x^2\rangle,
\qquad
\mu_4=2m^4\langle T+4V-2F\rangle.
\tag{4}
\]

In the Gibbs eigenbasis,
\((W_g)_{ab}=(m^2-\omega_{ab}^2)(Q_g)_{ab}/(3m^2)\). Hence

\[
P_6(g)=18m^4\langle[H_g,W_g]^*[H_g,W_g]\rangle.
\tag{5}
\]

The coefficient 18 includes the factor two in the total mass of the symmetric spectral measure.

## Scaling

Make the unitary change \(x=g^{-1/3}y\). Put

\[
h_0=\frac{p_y^2}{2}+\frac{y^4}{2}+y\sigma_3,
\qquad
h_s=h_0+\frac s2y^2,
\qquad
s=m^2g^{-4/3},
\qquad b=\beta g^{2/3}.
\tag{6}
\]

Then \(H_g\) is unitarily equivalent to \(g^{2/3}h_s\), and its Gibbs expectation is that of \(h_s\) at inverse temperature \(b\). For \(b\ge1\) and \(0\le s\le m^2\),

\[
\langle h_s\rangle_{b,s}\le C_m,
\qquad
\langle p_y^2+y^4+y^2+|y|\rangle_{b,s}\le C_m.
\tag{7}
\]

Here is an elementary uniform justification. The form inequality \(h_s\ge p_y^2/2+y^4/4-C\) controls the positive terms by \(h_s+C\). A fixed compact trial function gives a uniform lower bound for \(Z_s(1)\). Since \(h_s\ge h_0\ge0\), the scalar estimate \(xe^{-x}\le(2/e)e^{-x/2}\), followed by eigenvalue comparison, bounds the energy numerator at inverse temperature one by a fixed multiple of \(\operatorname{Tr}e^{-h_0/2}\). Canonical energy decreases as inverse temperature increases, proving the first part of (7). The form comparison and \(y^2+|y|\le C(1+y^4)\) give the rest.

Substitution into (4) proves

\[
\mu_0(g)=O(g^{2/3}),
\qquad
\mu_2(g)=O(g^{-2/3}),
\qquad
\mu_4(g)=O(g^{2/3}).
\tag{8}
\]

Now set \(W_1=\sigma_2y^2/\sqrt2\), and define the nonzero first-order operator

\[
D=[h_0,W_1]
=-\frac i{\sqrt2}\bigl(\sigma_2(p_yy+yp_y)+2\sigma_1y^3\bigr).
\tag{9}
\]

The scalar mass commutes with \(W_1\), so the unitary scaling gives \([H_g,W_g]=gD\) exactly. Equation (5) becomes

\[
P_6(g)=18m^4g^2\langle D^*D\rangle_{b,s}.
\tag{10}
\]

## Nonzero limiting square

Let \(e_0\) be the lowest eigenvalue of \(h_0\), and \(P_0\) its finite-rank spectral projection. It is strictly positive. Indeed, \(h_0=Q_1^2\); a zero vector would solve \(Q_1u=0\), whose two components are constants times \(e^{\pm y^3/3}\), neither square integrable on both ends. Compact resolvent then gives \(e_0>0\).

The operator \(D\) does not annihilate the whole ground space. Otherwise \([h_0,W_1]P_0=0\) would make the finite-dimensional nonzero space \(\operatorname{Ran}P_0\) invariant under Hermitian multiplication by \(W_1\). Its restriction would have an eigenvector \(u\ne0\), and then \(W_1^2u=(y^4/2)u=c^2u\) would force \(u\) to be supported on a finite set. That is impossible in \(L^2\). The weighted polynomial norms used here are finite: applying the scalar eigenvalue equation to a cutoff \(y^2u\) controls \(y\partial_yu\) and \(y^3u\), while the quartic form first controls \(y^2u\).

As \(g\to\infty\), the Gibbs states in (6) converge in trace norm to \(P_0/\operatorname{rank}P_0\). For completeness, \(y^2\) is infinitesimally form bounded relative to the quartic form, so the isolated lowest spectral cluster of \(h_s\) converges to that of \(h_0\), with its eigenvalues displaced by \(O(s)\). Here \(bs=\beta m^2g^{-2/3}\to0\), so all eigenvectors in that cluster retain equal limiting Gibbs weights. The remaining spectral gap is uniformly positive for small \(s\). Eigenvalue comparison with \(h_0\) bounds the heat tail uniformly and makes its normalized weight tend to zero.

A bounded positive finite-rank form below \(D^*D\) already detects its nonzero ground-space expectation. For example choose a compact smooth vector \(v\) with \(\langle v,Du\rangle\ne0\) for some ground vector \(u\), and use \(|D^*v\rangle\langle D^*v|/\|v\|^2\le D^*D\) as forms. Trace-norm convergence therefore proves

\[
\liminf_{g\to\infty}\langle D^*D\rangle_{b,s}>0,
\qquad
P_6(g)\ge c_{m,\beta}g^2
\quad\text{for all sufficiently large }g.
\tag{11}
\]

This argument does not require convergence of an unbounded expectation.

Taking \(g=n^3\) now gives an actual ordinary Gibbs family with

\[
\boxed{
\mu_0,\mu_2,\mu_4=O(n^2),
\qquad
P_6\ge c_{m,\beta}n^6.
}
\tag{12}
\]

Each model satisfies the exact odd mass commutators and \(Q_g^2=H_g-M\), and all ordinary KMS identities hold by its Gibbs spectral representation. Thus those abstract constraints and the three low transfer-moment bounds cannot supply a universal order-\(n^2\) bound for \(P_6\). A BFSS estimate can still exploit its fixed coupling, color algebra, additional supercharges, or other structure absent here.

This closes only the proposed inference test. The actual BFSS lower bound for \(\langle\mathcal C_G\rangle\) in the reviewed package is unchanged, and its sixth-transfer upper bound remains open. The present toy is not needed for the potential-transport or rank-comparison route.

## Check record

The research lead independently read all twelve equations and the complete argument. The Pauli and mass-commutator signs, factor eighteen in the transfer identity, coupling powers, uniform scaled heat bound, nonzero ground-cluster current, and bounded-form lower-semicontinuity argument pass. This separate check does not extend the frozen BFSS package's review to the diagnostic or identify the toy parameter with matrix rank.
