# Adjoint Gibbs spectral localization

The actual unrestricted adjoint-multiplicity Gibbs state has kinetic mean \(O(N^2)\) at fixed positive scalar mass and compact positive inverse-temperature interval. Combining that fact with the [global collective-inertia Hardy bound](full-inertia-logdet-hardy27.md) gives an actual spectral localization of its full heat trace. A fixed positive fraction of Gibbs mass in the retained region is sufficient: the complementary Dirichlet free entropy is bounded by the same original partition function and cancels from the entropy localization inequality.

In particular, for any \(1\le k<N^2-1\), one may retain the actual region \(\lambda_{k+1}(\mathcal I_X)>a_{m,I}(k+1)/N^2\) at logarithmic heat cost \(O_{m,I}(1+N/(k+1))\). This removes an assumed charged-Gibbs moment or tail-entropy input from the proposed unrestricted charge comparison. A growing-\(k\) charged-to-singlet comparison on that region remains a separate task; none is assumed here.

The [entry](../ENTRY.md) and [problem](../input/problem.md) fix the physical conventions. Lacia reused the established ambient oscillator coercivity and the exact entropy-localization mechanism of [radial core reduction, (5)--(11), (18a)--(18b)](../work/radial-core-reduction.md), without redoing their matrix heat-kernel proof. The new inputs here are the explicit adjoint trial, its uniform Gibbs kinetic consequence, and the actual inertia cutoff with growing spectral index. The root requested this application after the full-inertia Hardy calculation; this is not a singlet-Gibbs typicality assumption applied to another sector.

## Actual adjoint trace

Put \(d=N^2-1\), \(D=9d\), and let

\[
\mathcal H_{\rm adj}
=\left[L^2(\mathbb R^{9d})\otimes\mathcal F_N
\otimes\mathcal M_N^0\right]^{SU(N)},
\qquad
H_{\rm adj}=\left.(T+V+F+M)\otimes I_d\right|_{\mathcal H_{\rm adj}},
\tag{1}
\]

with the original Friedrichs form and every original fermion mode. This is the adjoint multiplicity realization, with no factor \(d\) in its physical trace. Its scalar mass is the original \(m>0\). Set
\(Z_{\rm adj}(\beta)=\operatorname{Tr}_{\mathcal H_{\rm adj}}e^{-\beta H_{\rm adj}}\)
and \(\rho_{\rm adj}=e^{-\beta H_{\rm adj}}/Z_{\rm adj}\).

The ambient Yukawa estimate supplies the same form lower bound in this space:

\[
H_{\rm adj}+B_N\ge T+\frac{Nm^2}{4}R^2,
\qquad
B_N=\frac{32d}{m^2},
\qquad R^2=\sum_I\operatorname{Tr}X_I^2.
\tag{2}
\]

No massless positivity of the charged Hamiltonian is needed. With \(\Omega=m/\sqrt2\), the ambient oscillator trace and restriction to the invariant subspace give

\[
Z_{\rm adj}(\beta)
\le d\,2^{8d}e^{\beta B_N}
\left[2\sinh(\beta\Omega/2)\right]^{-9d}.
\tag{3}
\]

The external dimension \(d\) in this upper bound comes only from temporarily enlarging to the whole ambient external tensor product. It is not part of the multiplicity trace definition. Compact resolvent and heat-trace finiteness follow from the same form comparison.

## One-quantum physical trial

Let \(\phi_\omega\) be the normalized bosonic Gaussian proportional to \(e^{-N\omega R^2/2}\), with \(\omega>0\), and let \(\Omega_F\) be the invariant vacuum obtained by pairing the original Majorana species. Identify the external adjoint space with traceless matrices carrying conjugation. Then

\[
\Psi_\omega(X)
=\sqrt{\frac{2N\omega}{d}}\,
\phi_\omega(X)\,\Omega_F\otimes X_1
\tag{4}
\]

is a normalized vector in \(\mathcal H_{\rm adj}\). Its norm follows from
\(\mathbb E_{|\phi_\omega|^2}\operatorname{Tr}X_1^2=d/(2N\omega)\).
Conjugation covariance of \(X_1\), Gaussian invariance, and invariance of \(\Omega_F\) prove the exact physical support. The Gaussian times a linear polynomial is in the original form domain; invariant compact cutoffs provide the usual form approximation.

Every nonzero external component is a one-quantum eigenfunction of the \(D\)-dimensional oscillator of frequency \(\omega\). Consequently its kinetic and scalar-mass means are

\[
\langle T\rangle_{\Psi_\omega}
=\frac{9d+2}{4}\omega,
\qquad
\langle M\rangle_{\Psi_\omega}
=\frac{9d+2}{4}\frac{m^2}{\omega}.
\tag{5}
\]

The original quartic Gaussian mean is \(9d/\omega^2\). The probability density of (4) weights it by \(\operatorname{Tr}X_1^2\) divided by its Gaussian mean. Of the 72 ordered nonzero commutator pairs, 16 contain the first spatial matrix and have degree two in its \(d\) real coordinates; all others have degree zero there. Gaussian integration by parts gives
\(\mathbb E[|x|^2P]=v(d+p)\mathbb E P\)
for a homogeneous degree-\(p\) polynomial \(P\) in a centered variance-\(v\) Gaussian. Thus the first 16 terms increase by the factor \((d+2)/d\), and

\[
\langle V\rangle_{\Psi_\omega}
=\frac{9d+4}{\omega^2},
\qquad
\langle F\rangle_{\Psi_\omega}=0,
\qquad
\langle H_{\rm adj}\rangle_{\Psi_\omega}
=\frac{9d+2}{4}\left(\omega+\frac{m^2}{\omega}\right)
+\frac{9d+4}{\omega^2}.
\tag{6}
\]

The Yukawa mean vanishes pointwise after taking the original fermion-vacuum expectation: its color covariance is proportional to \(\delta_{ab}\), which contracts to zero with the structure constants. The external matrix factor does not alter that fact.

At \(\omega=2\), write \(e_0(m)=27/4+9m^2/8\). Spectral Jensen in the normalized trial gives

\[
Z_{\rm adj}(\beta)
\ge\exp\left[-\beta\left(de_0(m)+2+\frac{m^2}{4}\right)\right].
\tag{7}
\]

## Uniform kinetic mean

Equations (3), (7) bound \(|\log Z_{\rm adj}|\) by \(C_{m,I}N^2\) on every compact interval \(I\Subset(0,\infty)\), and also on a slightly larger interval containing all its half-inverse-temperature arguments. For the finite-rank convex function \(f(\beta)=\log Z_{\rm adj}(\beta)\),

\[
-f'(\beta)=\langle H_{\rm adj}\rangle_{\rho_{\rm adj}}
\le\frac2\beta\bigl[f(\beta/2)-f(\beta)\bigr]
\le C_{m,I}N^2.
\tag{8}
\]

Differentiation is justified by nearby-temperature trace finiteness after shifting by \(B_N\). Using (2) now proves the actual charged-Gibbs estimate

\[
\boxed{
\sup_{\beta\in I}\langle T\rangle_{\rho_{\rm adj}}
\le C_T(m,I)N^2.
}
\tag{9}
\]

The mass and temperature dependence remains explicit in the notation. No uniform statement as \(m\downarrow0\) is asserted.

## Spectral probability

Order the collective inertia eigenvalues on traceless Hermitian matrices as
\(0\le\lambda_1\le\cdots\le\lambda_d\).
The [full-inertia Hardy theorem, (1), (17)](full-inertia-logdet-hardy27.md) is an ambient kinetic-form inequality, so it applies to (1) with its complete coefficient space. Put \(c_H=11-6\sqrt2>0\). For any integer \(1\le k<d\) and \(g>0\),

\[
\begin{aligned}
\Pr_{\rho_{\rm adj}}\{\lambda_{k+1}<2g\}
&\le\frac{2g}{k+1}
\left\langle\operatorname{Tr}_{\rm ad}\mathcal I_X^{-1}\right\rangle_{\rho_{\rm adj}}\\
&\le\frac{2g}{c_H(k+1)}\langle T\rangle_{\rho_{\rm adj}}
\le t_{N,k,g}:=\frac{2C_T(m,I)N^2g}{c_H(k+1)}.
\end{aligned}
\tag{10}
\]

The pointwise first inequality counts at least \(k+1\) eigenvalues at most \(2g\) on that event. The singular set has zero Lebesgue measure and hence zero position probability. This bound is for the unrestricted adjoint Gibbs state itself.

## Actual entropy localization

Let \(\vartheta(s)=0\) for \(s\le1\), \(\vartheta(s)=\pi(s-1)/2\) for \(1<s<2\), and \(\vartheta(s)=\pi/2\) for \(s\ge2\). Define invariant Lipschitz multiplication cutoffs

\[
\chi_{\rm good}=\sin\vartheta(\lambda_{k+1}/g),\qquad
\chi_{\rm bad}=\cos\vartheta(\lambda_{k+1}/g),\qquad
\chi_{\rm good}^2+\chi_{\rm bad}^2=1.
\tag{11}
\]

The good cutoff maps into the actual Dirichlet form on
\(\mathcal D_{k,g}=\{\lambda_{k+1}>g\}\),
and the bad cutoff maps into the actual Dirichlet form on
\(\mathcal B_{k,g}=\{\lambda_{k+1}<2g\}\).
Both retain all original interactions and fermions, the external adjoint, and the same mass and kinetic coefficient. To justify the form-domain assertion without a regularity assumption on these boundaries, start from compact smooth physical vectors and replace a cutoff \(\chi\) by \((\chi-\eta)_+\). Its support is a compact subset of the relevant open set. Convergence in the kinetic form follows from the Lipschitz bound and \(\nabla\chi=0\) almost everywhere on \(\{\chi=0\}\); multiplication terms follow by domination. Approximation and gauge averaging then extend the map to the original regulated form domain.

The singular values of \(L_Xt=(i[t,X_I])_I\) are two-Lipschitz in the original Euclidean norm because \(\|L_{\Delta X}\|\le2\|\Delta X\|\). Therefore, including across spectral crossings in the almost-everywhere weak-gradient sense,
\(|\nabla\lambda_{k+1}|\le4\sqrt{\lambda_{k+1}}\).
The original IMS allowance consequently satisfies

\[
\begin{aligned}
W_{\rm IMS}
&:=\frac1{2N}\left(|\nabla\chi_{\rm good}|^2+|\nabla\chi_{\rm bad}|^2\right)
\le\frac{4\pi^2}{Ng}\mathbf1_{\{g<\lambda_{k+1}<2g\}},\\
\langle W_{\rm IMS}\rangle_{\rho_{\rm adj}}
&\le\frac{4\pi^2}{Ng}\,t_{N,k,g}.
\end{aligned}
\tag{12}
\]

No simplicity of \(\lambda_{k+1}\) is required. Set
\(p=\operatorname{Tr}(\chi_{\rm bad}\rho_{\rm adj}\chi_{\rm bad})\le t_{N,k,g}\),
and normalize the two nonzero localized states. The cutoff map is an isometry into the direct sum of the two actual Dirichlet spaces. Binary pinching increases entropy, and IMS preserves the full energy up to (12), so the same entropy argument as in the cited radial source gives

\[
\log Z_{\rm adj}-\beta\langle W_{\rm IMS}\rangle
\le h(p)+(1-p)\log Z_{\rm good}+p\log Z_{\rm bad},
\qquad
h(p)=-p\log p-(1-p)\log(1-p).
\tag{13}
\]

Here \(Z_{\rm good},Z_{\rm bad}\) are Dirichlet adjoint multiplicity traces at this same \(\beta\), and \(h(0)=h(1)=0\). All conditional entropies and form energies are finite: the original Gibbs entropy is finite, binary pinching adds at most \(\log2\), and (2), IMS, and the finite original form energy control each positive shifted branch energy. Zero-weight branches are omitted. Finite spectral truncation followed by the standard entropy semicontinuity argument supplies an equivalent direct justification.

Dirichlet min--max gives \(Z_{\rm bad}\le Z_{\rm adj}\) and \(Z_{\rm good}\le Z_{\rm adj}\). Using the first in (13) is the normalization step; it does not bound a separate tail entropy or replace the numerator by an ambient trace. If \(t=t_{N,k,g}\le1/2\), then

\[
\boxed{
0\le\log\frac{Z_{\rm adj}(\beta)}{Z_{\rm good}(\beta)}
\le\frac{h(t)+4\pi^2\beta t/(Ng)}{1-t}.
}
\tag{14}
\]

This follows first with the actual \(p\) and IMS mean; then use \(p\le t\), monotonicity of \(h\) on \([0,1/2]\), and (12). In particular, approaching probability one is not necessary.

## Growing spectral index

Choose any fixed
\(0<a_{m,I}\le c_H/(4C_T(m,I))\),
and put

\[
g_{N,k}=a_{m,I}\frac{k+1}{N^2}.
\tag{15}
\]

Then \(t_{N,k,g_{N,k}}\le1/2\) for every allowed \(N,k\). Equations (12), (14) give the actual full-trace localization

\[
\boxed{
\sup_{\beta\in I}
\log\frac{Z_{\rm adj}^{\rm full}(\beta)}
{Z_{\rm adj}^{\mathcal D_{k,g_{N,k}}}(\beta)}
\le C_{m,I}\left(1+\frac N{k+1}\right).
}
\tag{16}
\]

For example \(k=\lfloor N^{3/4}\rfloor\) gives \(g_{N,k}\asymp N^{-5/4}\) and logarithmic cost \(O(N^{1/4})\). The smaller gap \(g=N^{-3/2}\) also works eventually with this index; its tail bound tends to zero like \(N^{-1/4}\), but yields no need for that stronger probability conclusion.

This theorem compares the unrestricted adjoint trace to its own actual good-region Dirichlet trace. Thus any separately established bound on the latter against the original full singlet trace can be added directly to (16), with no change of denominator or ensemble. The outstanding task is a good-region physical frame and heat estimate whose constants tolerate growing \(k\) and the scale (15). In particular, an additional scalar allowance proportional to \(k/g_{N,k}\) is generally of order \(N^2\) and is not made subextensive by this localization. No such allowance is discarded here, and no unrestricted adjoint-to-singlet heat comparison or prescribed thermal limit is claimed.
