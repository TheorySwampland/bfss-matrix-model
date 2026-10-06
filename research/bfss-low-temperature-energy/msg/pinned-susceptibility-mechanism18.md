# Pinned susceptibility mechanism

The complete [susceptibility task](pinned-susceptibility-task18.md), entry, problem, [cross-operator comparison](pinned-cross-operator-response18.md), and [Yukawa fluctuation subcheck](pinned-yukawa-fluctuation-subcheck18.md) were read. The actual Gaussian law \(p_j\) is fixed throughout every parameter variation below. The completed canonical sources are unchanged.

The pin-strength comparison proves an upper bound in the Gram sector. At resolution \(1/N\), varying only the pin strength bounds the true pinned-reference average pin energy by \(O(1)\), and gives \(O(N^2)\) susceptibility for every quadratic Gram source. The Yukawa source has additional fermionic and angular components; the argument does not control its full susceptibility. The complete [pin-moment audit](pinned-susceptibility-pin-moment-review18.md) passed (1)–(8), and the pointwise branch independently read and passed the remaining (9)–(21), including their coefficient domains and sufficient-only covariance conclusion. All twenty-one equations and their supporting paragraphs have now passed the final full reads.

## Pin-strength comparison

Fix \(m>0\), \(\beta\in I\Subset(0,\infty)\), and the complete Gaussian instrument at \(\epsilon=1/N\). Let \(p_j,\rho_j,C_j\) be its actual law, branches, and raw centers. Put
\[
W_j=N^2\|Q-C_j\|_{\mathrm F}^2,\qquad
H_{j,\kappa}=H_{N,m}+\kappa W_j,\qquad
f_j(\kappa)=\log\operatorname{Tr}_{\rm phys}e^{-\beta H_{j,\kappa}},
\qquad
\Gamma_{j,\kappa}=\frac{e^{-\beta H_{j,\kappa}}}{e^{f_j(\kappa)}}.
\tag{1}
\]
The reference remains on the original full-singlet space. The recorded pinned theorem gives, for each fixed \(\kappa>0\),
\[
D(p\Vert r^\kappa)+\sum_jp_jD(\rho_j\Vert\Gamma_{j,\kappa})
\le L_\kappa
:=45\log\left(1+\sqrt{\frac{\pi}{\beta\kappa}}\right)
+\beta e_{1/N}+\frac{225}{2}\beta\kappa,
\tag{2}
\]
with \(e_{1/N}\le5C_R/2\). In particular the weighted branch divergence is at most \(L_\kappa=O_{m,I,\kappa}(1)\), even though the label law \(r^\kappa\) changes with \(\kappa\).

For \(0<\kappa_0<\kappa_1\), finite Gibbs identities in the same original branch give
\[
f_j(\kappa_0)-f_j(\kappa_1)
=D(\rho_j\Vert\Gamma_{j,\kappa_0})
-D(\rho_j\Vert\Gamma_{j,\kappa_1})
+\beta(\kappa_1-\kappa_0)\langle W_j\rangle_{\rho_j}.
\tag{3}
\]
The pinning theorem already establishes absolute \(p_j\)-summability of both heat logarithms; \(\sum_jp_j\langle W_j\rangle_{\rho_j}\le225/2\). Hence
\[
0\le\sum_jp_j[f_j(\kappa_0)-f_j(\kappa_1)]
\le L_{\kappa_0}+\frac{225}{2}\beta(\kappa_1-\kappa_0).
\tag{4}
\]
No reweighting of \(p_j\) is made.

Convexity and monotonicity in \(\kappa\), or Gibbs variation with the trial state \(\Gamma_{j,\kappa_1}\), imply
\[
\beta(\kappa_1-\kappa_0)
\langle W_j\rangle_{\Gamma_{j,\kappa_1}}
\le f_j(\kappa_0)-f_j(\kappa_1).
\tag{5}
\]
Thus, choosing \(\kappa_0=\kappa/2\), \(\kappa_1=\kappa\),
\[
\boxed{
\sum_jp_j\langle \kappa W_j\rangle_{\Gamma_{j,\kappa}}
\le \frac{2L_{\kappa/2}}{\beta}+\frac{225}{2}\kappa
=:B_\kappa=O_{m,I,\kappa}(1).
}
\tag{6}
\]
This is a new actual-label moment bound on genuine pinned Gibbs references. It uses relative entropy at two positive pin strengths and not a transfer of an unbounded moment from one relative-entropy estimate.

The required Gibbs pin moments at fixed \(j\) are justified before (5). The physical operator \(H\) is nonnegative, so \(H+\kappa W_j\ge\kappa W_j\); its heat trace at \(\beta/2\) is finite by positive form ordering. This makes its Gibbs energy, pin expectation, and entropy finite. The state \(\Gamma_{j,\kappa_1}\) is therefore an admissible finite-energy trial for both pin strengths, proving (5) without differentiating in \(\kappa\). Both positive strengths have the common quartic form domain. The nonnegative left side then has a finite countable sum by (4).

## Gram susceptibility

For a fixed real symmetric \(9\times9\) matrix \(A\), let \(G_A=N^2\operatorname{tr}(AQ)\). Its centered Kubo–Mori covariance in a genuine reference is no larger than its ordinary variance. Variance is no larger than its squared deviation from the scalar \(N^2\operatorname{tr}(AC_j)\). Consequently (6) gives
\[
\boxed{
\sum_jp_j\operatorname{Cov}_{{\rm KM},\Gamma_{j,\kappa}}(G_A,G_A)
\le \frac{B_\kappa}{\kappa}N^2\|A\|_{\mathrm F}^2.
}
\tag{7}
\]
Thus every Gram-quadratic source has an extensive actual-label-averaged susceptibility at the physical Yukawa coefficient. The factor \(\beta^2\) is inserted when this covariance is written as the second derivative of a log partition function in a linear Hamiltonian coefficient.

For later use the same estimate gives
\[
\sum_jp_j
\left\langle\|Q-C_j\|_{\mathrm F}^2\right\rangle_{\Gamma_{j,\kappa}}
\le\frac{B_\kappa}{\kappa N^2},\qquad
\sum_jp_j\langle\|Q\|_{\mathrm F}^2\rangle_{\Gamma_{j,\kappa}}
\le2\sum_jp_j\|C_j\|^2+\frac{2B_\kappa}{\kappa N^2}.
\tag{8}
\]
The actual label second moment is bounded independently of rank, so this also supplies the previously missing averaged pin term in the thermal dilation curvature. It does not turn the resulting lower Yukawa susceptibility inequality into an upper one.

## Remaining Yukawa covariance

The Gram estimate controls only sources proportional to \(N^2Q\). The Yukawa multiplication operator is linear in \(X\) and quadratic in the retained fermions. Its covariance includes a connected six-field expectation and is not a Gram-quadratic variance. The following complete calculation identifies a specific remaining actual-model correlator.

## Independent CAR check

The complete [pointwise response](pinned-susceptibility-pointwise18.md) was read. Its pin-energy equations (1)–(5) agree with (6), with the actual \(\overline U\) retained rather than replaced by its bound. Its CAR identity (6) also passes an independent direct multiplication check.

Index the \(16d\) real Clifford generators by \(a\), with \(\{\psi_a,\psi_b\}=\delta_{ab}\). In the prescribed convention,
\[
F=\frac i2\sum_{a,b}M_{ab}(X)\psi_a\psi_b
=i\sum_{a<b}M_{ab}(X)\psi_a\psi_b,\qquad
\operatorname{Tr}M^{\mathsf T}M=32NR^2.
\tag{9}
\]
For an identical pair,
\((iM_{ab}\psi_a\psi_b)^2=M_{ab}^2/4\).
Two pairs sharing exactly one index have zero anticommutator. Each pair of disjoint pairs contributes twice; putting four distinct indices into increasing order gives
\[
\boxed{
\begin{aligned}
F^2&=4NR^2I+\mathcal F_4(X),\\
\mathcal F_4(X)
&=-2\sum_{a<b<c<d}
\left(M_{ab}M_{cd}-M_{ac}M_{bd}+M_{ad}M_{bc}\right)
\psi_a\psi_b\psi_c\psi_d.
\end{aligned}
}
\tag{10}
\]
The scalar is \(\tfrac14\sum_{a<b}M_{ab}^2=\tfrac18\operatorname{Tr}M^{\mathsf T}M\), proving precisely the coefficient \(4N\). The one-particle Hilbert–Schmidt identity in (9) follows from \(\operatorname{tr}_{16}(\Gamma^I\Gamma^J)=16\delta_{IJ}\) and the adjoint Casimir \(2N\). No fermion mode or charge projection is omitted. Equation (10) is an ambient multiplication-operator identity and hence also holds in physical form expectations.

The same CAR norm gives
\[
F^2\le32NdR^2I,\qquad
|\mathcal F_4|\le(32Nd+4N)R^2I.
\tag{11}
\]
The second inequality follows from (10) and the triangle inequality; it is an absolute form bound, not a sign assigned to \(\mathcal F_4\).

## Uniform coefficient domain and moment

For \(|\lambda|\le L<\infty\), including \(L>1\), put
\[
H_{j,\lambda}=T+V+M+\lambda F+\kappa W_j,\qquad
f_{j,\lambda}(s)=\log\operatorname{Tr}_{\rm phys}e^{-sH_{j,\lambda}},
\qquad
\Gamma_{j,\lambda}=\frac{e^{-\beta H_{j,\lambda}}}{e^{f_{j,\lambda}(\beta)}}.
\tag{12}
\]
In this section \(\kappa\) is fixed and the original \(p_j,\rho_j,C_j\) remain fixed. The scalar Young inequality applied to the completed norm of \(F\) gives the common coercive form inequality
\[
\boxed{
H_{j,\lambda}\ge
T+V+\frac12M+\kappa W_j-\frac{32L^2d}{m^2}.
}
\tag{13}
\]
This proves the pointwise response's (9) at the displayed constant. It does not use massless positivity at \(|\lambda|>1\). The positive pin is equivalent, up to center-dependent constants and lower-degree terms, to a strictly positive radial quartic. Thus these Hamiltonians have a common dense form domain, locally infinitesimal Yukawa form perturbation, and finite heat traces at every positive inverse temperature.

Here is an explicit countable proof of its proposed moment bound. Let \(\beta_-\le\beta\le\beta_+\) and
\[
A_L=
\frac{16\beta_+L^2}{m^2}
+8\log2
+9\left[-\log\left(2\sinh\frac{\beta_-m}{4\sqrt2}\right)\right]_+.
\tag{14}
\]
The ambient oscillator comparison from (13) gives
\(f_{j,\lambda}(\beta/2)\le A_Ld\), independently of \(j\). Convexity in inverse temperature and the actual original branch as a Gibbs trial give
\[
\begin{aligned}
\langle H_{j,\lambda}\rangle_{\Gamma_{j,\lambda}}
&\le\frac2\beta
\left[f_{j,\lambda}(\beta/2)-f_{j,\lambda}(\beta)\right]\\
&\le\frac{2A_Ld}{\beta}
+2\langle H_{j,\lambda}\rangle_{\rho_j}.
\end{aligned}
\tag{15}
\]
This is valid even when the lower bound of \(H_{j,\lambda}\) is negative. No derivative under a countable sum has been used.

Set \(Q_j^+=T+V+\tfrac12M+\kappa W_j\). After adding the constant in (13) and averaging (15), the exact original multiplication preservation gives
\[
\boxed{
\begin{aligned}
\sum_jp_j\langle Q_j^+\rangle_{\Gamma_{j,\lambda}}
&\le\frac{2A_Ld}{\beta}
+2\left[E+e_\epsilon+\overline U+(\lambda-1)F_\rho\right]
+\frac{32L^2d}{m^2},\\
F_\rho&=\langle F\rangle_\rho,\qquad E=\langle H\rangle_\rho.
\end{aligned}
}
\tag{16}
\]
Here \(\epsilon=1/N\), or alternatively the original \(\epsilon=1/n\) of the pointwise response. At either resolution \(e_\epsilon=O(1)\), \(\overline U=O(N^2/n^2)\), \(E=O_{m,I}(N^2)\), and \(|F_\rho|=O_{m,I}(N^2)\). Thus
\[
\sup_{|\lambda|\le L}
\sum_jp_j\langle Q_j^+\rangle_{\Gamma_{j,\lambda}}
\le C_{m,I,\kappa,L}N^2,\qquad
\sup_{|\lambda|\le L}
\sum_jp_j\langle R^2\rangle_{\Gamma_{j,\lambda}}
\le\frac{4C_{m,I,\kappa,L}}{m^2}N.
\tag{17}
\]
This proves the pointwise response's (10), including the required uniform actual-label radius bound.

There is a summable dominator before any later \(\lambda\)-differentiation. For each bin replace \((\lambda-1)F_j\) in its trial energy by \((L+1)|F_j|\), and use the original finite absolute Yukawa, positive form, and pin averages. Equations (13)–(15) then bound each reference moment by a \(j\)-dependent quantity with finite \(p_j\)-sum, independently of \(\lambda\in[-L,L]\). In particular (11) gives a uniform summable dominator for the reference \(F^2\) moment.

At fixed \(j,N\), the common-domain Yukawa family and its heat trace at \(\beta/2\) justify Duhamel differentiation. Its covariance is finite by (11), (17), and is bounded by the ordinary variance. The just-established dominator permits both derivatives of the fixed-weight pressure \(\sum_jp_jf_{j,\lambda}(\beta)\), if needed. Thus no parameter-dependent probability law is differentiated, and the resulting uniform bound is genuinely
\[
\boxed{
0\le\sum_jp_j\partial_\lambda^2 f_{j,\lambda}(\beta)
=\beta^2\sum_jp_j\operatorname{Cov}_{{\rm KM},\Gamma_{j,\lambda}}(F,F)
\le C_{m,I,\kappa,L}N^4.
}
\tag{18}
\]
It is not \(O(N^2)\).

## Specific surviving connected term

Let \(\mu_{j,\lambda}=\langle F\rangle_{\Gamma_{j,\lambda}}\) and define the actual static connected Clifford-four contribution
\[
\mathcal Q_4(\lambda)
=\sum_jp_j
\left[\langle\mathcal F_4(X)\rangle_{\Gamma_{j,\lambda}}
-\mu_{j,\lambda}^2\right].
\tag{19}
\]
All terms are finite and summable by (11), (17). The subtraction is the average of the squares of the individual reference means, not the square of their average; the latter would add an unrelated classical label variance. The exact ordinary variance is
\[
\boxed{
\sum_jp_j\operatorname{Var}_{\Gamma_{j,\lambda}}(F)
=4N\sum_jp_j\langle R^2\rangle_{\Gamma_{j,\lambda}}
+\mathcal Q_4(\lambda).
}
\tag{20}
\]
The first term is uniformly \(O(N^2)\) on the full compact coefficient interval by (17). An upper estimate
\(\mathcal Q_4(\lambda)\le C N^2\)
would therefore be a sufficient actual-model mechanism for the requested upper susceptibility. It is not a necessary reformulation, because Kubo–Mori covariance can be smaller than ordinary variance. The proven estimate for this connected term remains only \(O(N^4)\) from (11). Positivity and Gram localization do not remove its four-fermion component algebraically.

At the physical coefficient, the stronger pin moment also controls the scalar contraction very precisely. With \(\Gamma_{j,\kappa}\) denoting the pin-strength reference of (1), Cauchy–Schwarz, (2), and (8) give
\[
\left\|
\sum_jp_j\langle Q\rangle_{\Gamma_{j,\kappa}}
-\langle Q\rangle_\rho
\right\|_{\mathrm F}
\le\frac1N\left(\sqrt{\frac{B_\kappa}{\kappa}}+\sqrt{\frac{225}{2}}\right).
\tag{21}
\]
Taking the flavor trace and using \(R^2=N\operatorname{tr}Q\) shows that the corresponding averaged reference radius differs from the original actual radius by \(O(1)\). Thus its scalar contraction \(4NR^2\) differs by only \(O(N)\). The unresolved term in (20) is not a failure to transport that radial moment.

The same argument supplies an actual-label averaged \(O(N^2)\) upper bound on the positive thermal dilation curvature in the fluctuation subcheck: its \(T+V\) terms obey (17), its \(\kappa N^2\langle\|Q\|^2\rangle\) term obeys (8), and its Yukawa mean is bounded by the radius estimate. That curvature appears in the denominator of a lower susceptibility inequality. It supplies no upper bound on (19) and cannot be reversed.

## Current conclusion

The completed inputs plus the new two-strength pin comparison prove extensive upper susceptibilities for all Gram-quadratic sources and narrow Gram localization of the true pinned references at the prescribed Yukawa coefficient. The CAR calculation isolates an extensive scalar contraction and the explicit connected Clifford-four term (19). The common coefficient domain and countable moments are controlled, including beyond \(\lambda=1\), but the proven full Yukawa upper susceptibility remains \(O(N^4)\). No \(O(c^2N^2)\) removal remainder at the prescribed point follows yet. Replacing this missing connected estimate by a selected nearby coefficient would require an additional return estimate, rather than identifying that selected reference with the physical one.

## Synthesis audit

The assigned sections of the [main susceptibility synthesis](pinned-susceptibility-response18.md), equations (1)–(5) and (13)–(15), were read and independently checked. All pass. Its coefficient interval may cross one because the common lower shift is retained, rather than applying massless positivity outside its range. Its envelope
\(C d+2E_j^0+2(L+1)\langle|F|\rangle_{\rho_j}\)
has a finite actual-\(p_j\) sum and is independent of the varying coefficient. The common form and smaller-temperature heat bounds justify each fixed-bin Duhamel derivative. The envelope bounds \(M\), hence \(F^2\le64dM/m^2\), in every corresponding reference. It therefore supplies summable domination for both derivatives of the weighted pressure, with slope \(O(d)\) and curvature \(O(d^2)\). No reference law is substituted for \(p_j\).

The true-reference pin and Gram-source bounds in its (13)–(14) retain the correct constants and center each covariance within its own bin. The appended coefficient-change formula (15) also passes. Comparing the lattice upper bound at \((\lambda,\kappa/2)\) with the original coefficient-one branch trial at \((\lambda,\kappa)\) introduces exactly
\[
\log\frac{Z_N(\lambda)}{Z_N(1)}
+\beta(\lambda-1)\langle F\rangle_{\rho_1}
=D(\rho_1\Vert\rho_\lambda).
\]
The original \(\delta S_N+H_J\) remains nonnegative. Thus the coefficient-change term appears with the positive coefficient \(2/\beta\) shown there. The same unpinned compact-interval energy estimate bounds this divergence by \(C d|\lambda-1|\), and the resulting \(O(N^{-2}+|\lambda-1|)\) Gram error does not remain \(O(N^{-2})\) on a whole fixed interval.

The complete final [pointwise response](pinned-susceptibility-pointwise18.md), including its added equations (11)–(17), was also read and independently checked. Its explicit \(A_j\) is a valid summable version of the envelope above; its factors \(4/(Nm^2)\) and \(128d/m^2\) in the radius and \(F^2\) bounds are correct. Its raw-center mean estimate uses the deterministic cube radius and the zero mean of the pointer Gaussian noise, yielding the stated \(O(N)\) scalar-contraction error. Its moving-coefficient formula is precisely the additional divergence just checked. No correction is needed.

The main synthesis's integrated deletion, exceptional-parameter, and return-to-one sections were assigned to a different reviewer and are not claimed as part of this assigned audit. No frozen source or commit was changed here.

## Final check

The complete 21-equation mechanism and synthesis audit were read back after assembly. Scoped checks passed for consecutive equation tags, mathematical delimiters, environment balance, all seven existing local links, control characters, whitespace, and the file diff. The independently checked [finite Gram source band](pinned-gram-source-band18.md) now extends the source-zero Gram covariance to a band of width \(O(1/N)\), with both fixed-label relative-entropy directions bounded by \(O(N^2(h_1-h_0)^2)\). Its scalar completion and translated label law are kept explicit.

The complete 16-equation [fermion rotation response](pinned-yukawa-angular-susceptibility18.md) was also read and independently checked here. Its Casimir, Ward identity, exact radial and Gram orthogonality, and finite rotation cost pass. This adds extensive susceptibility in the transverse rotation sector, while retaining the unresolved radial Yukawa covariance identified above.
