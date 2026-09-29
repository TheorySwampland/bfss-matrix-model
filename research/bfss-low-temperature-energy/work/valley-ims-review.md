# Orbit-cover IMS review

This note gives an independent construction of a smooth gauge-invariant partition subordinate to a finite orbit cover. Its squared-gradient sum grows quadratically in the logarithm of the number of labels, rather than in the number of labels itself. Applied to the complete [commuting cover](valley-commuting-cover.md), it gives an actual Dirichlet form and heat-trace localization on every fixed radial shell of the global valley. No local heat-trace upper bound inside an orbit tube is inferred.

The complete [entry](../ENTRY.md) and [problem](../input/problem.md) were read. The elementary power-normalization estimate and its invariant smoothing were independently checked by a separate collaborator. The form-domain argument and BFSS normalization are recorded below.

## Power normalization

Let \(f_1,\ldots,f_K\) be nonnegative smooth functions on a Euclidean space, each with gradient norm at most \(\ell\). Assume that on the region to be covered,

\[
\max_j f_j\ge a>0.
\]

Choose an integer \(p\ge1\), put \(g_j=f_j^p\), and define

\[
S=\sum_jg_j^2,\qquad \chi_j=\frac{g_j}{\sqrt S}
\quad\text{on }U=\{S>0\}.
\tag{1}
\]

These are smooth on \(U\) and satisfy \(\sum_j\chi_j^2=1\). Direct differentiation gives

\[
\begin{aligned}
\sum_j|\nabla\chi_j|^2
&=\frac{\sum_j|\nabla g_j|^2}{S}
-\frac{|\sum_jg_j\nabla g_j|^2}{S^2}\\
&\le p^2\ell^2\frac{\sum_jf_j^{2p-2}}{\sum_jf_j^{2p}}.
\end{aligned}
\tag{2}
\]

For \(p>1\), Hölder gives

\[
\sum_jf_j^{2p-2}\le K^{1/p}S^{1-1/p}.
\]

For \(p=1\), the same upper estimate follows by bounding the numerator in (2) by \(K\). Since \(S^{1/p}\ge(\max_jf_j)^2\), the common conclusion is

\[
\boxed{
\sum_j|\nabla\chi_j|^2
\le\frac{p^2\ell^2K^{1/p}}{a^2}.
}
\tag{3}
\]

Thus small individual denominators do not produce an exponential loss in \(K\). Taking

\[
p=\max\left\{1,\left\lceil\frac{\log K}{2}\right\rceil\right\}
\tag{4}
\]

ensures \(K^{1/p}\le e^2\) and \(p\le1+(\log K)/2\).

## Smooth invariant bump

Let a compact group act orthogonally on the Euclidean space. Let \(\mathcal O_j\) be its orbits through finitely many centers, and write

\[
d_j(x)=\operatorname{dist}(x,\mathcal O_j).
\]

Each distance is invariant and one-Lipschitz. Suppose the target region \(\Omega\) is covered by the closed orbit balls \(d_j\le r\), where \(r>0\). Start with the invariant Lipschitz functions

\[
b_j(x)=\left(1-\frac{2d_j(x)}{3r}\right)_+.
\]

Convolve each \(b_j\) with a nonnegative radial smooth probability kernel supported in the Euclidean ball of radius \(r/4\), obtaining \(f_j\). Orthogonality of the group action and radial symmetry of the kernel preserve invariance. Convolution preserves the Lipschitz constant, without a factor depending on the ambient dimension. In particular,

\[
0\le f_j\le1,\qquad
|\nabla f_j|\le\frac{2}{3r},\qquad
\operatorname{supp}f_j\subset\{d_j\le7r/4\}.
\tag{5}
\]

Whenever \(d_j(x)\le r\), the unsmoothed bump is at least \(1/3\), and its change under convolution is at most \((2/(3r))(r/4)=1/6\). Hence \(\max_j f_j\ge1/6\) on \(\Omega\). Applying (1)–(4) gives a smooth invariant square partition on a neighborhood of \(\overline\Omega\), with

\[
\boxed{
\operatorname{supp}\chi_j\cap\Omega\subset\{d_j\le7r/4\},
\qquad
\sum_j|\nabla\chi_j|^2
\le\frac{16e^2p^2}{r^2}
\quad\text{on }\Omega.
}
\tag{6}
\]

The support has a strict margin inside the open orbit tube \(d_j<2r\). The lower bound on \(S\) extends to \(\overline\Omega\) by continuity. The normalized functions are not asserted to extend smoothly by zero across the boundary of \(U=\{S>0\}\). Such an extension is unnecessary for the regional Dirichlet statement below. A partition on the entire ambient space would require an additional exterior channel.

## Dirichlet form and trace

Take the BFSS Euclidean coordinates with kinetic energy \(-\Delta/(2N)\), including the original finite-dimensional fermion factor and the singlet restriction. Let \(\Omega\) be an invariant open region, and let \(H_\Omega^D\) be the Dirichlet restriction of the prescribed positive-mass Hamiltonian. Define

\[
\Omega_j=\Omega\cap\{d_j<2r\}.
\]

For a compactly supported smooth singlet core vector in \(\Omega\), the product \(\chi_j\Psi\) is a compactly supported smooth singlet vector in \(\Omega_j\). The cutoff is invariant, and the support margin in (6) keeps it away from the new orbit-tube boundary. The original boundary of \(\Omega\) is already avoided by the core vector.

Every potential and fermionic term commutes with the scalar cutoffs. The exact kinetic IMS identity gives

\[
\sum_jq_{\Omega_j}^D[\chi_j\Psi]
=q_\Omega^D[\Psi]
+\frac1{2N}\int_\Omega\sum_j|\nabla\chi_j|^2|\Psi|^2.
\tag{7}
\]

Thus (6) bounds the scalar energy error by

\[
W\le\frac{8e^2p^2}{Nr^2},
\tag{8}
\]

when \(r\) is measured in the physical Hilbert–Schmidt Euclidean norm. The local forms are nonnegative restrictions of the original positive singlet form. Equation (7) therefore extends the isometry \(\Psi\mapsto(\chi_j\Psi)_j\) continuously to their closed form domains. Applying min–max to this isometry, and then integrating the eigenvalue-counting inequality, proves the actual heat-trace bound

\[
\boxed{
Z_\Omega^D(\beta)
\le e^{\beta W}\sum_{j=1}^K Z_{\Omega_j}^D(\beta).
}
\tag{9}
\]

The positive-mass heat traces are finite because these are Dirichlet restrictions of the original confining singlet operator. No positivity-preserving fermionic heat kernel, fast-vacuum restriction, or operator monotonicity of the exponential is used.

If distances instead use the joint normalized Hilbert–Schmidt norm

\[
\|X\|_{2,N}=N^{-1/2}\|X\|_{\rm HS},
\]

then the physical radius in (8) is \(\sqrt N\,r\). Equivalently, gradients measured in the physical coordinate metric gain a factor \(N^{-1/2}\). The correct bound in normalized radius units is consequently

\[
\boxed{W\le\frac{8e^2p^2}{N^2r^2}.}
\tag{10}
\]

Both factors of \(N\) are needed: one comes from the kinetic coefficient and the other from the distance normalization.

## Complete valley shell

Use the global valley \(\mathcal V_N=\{u_N<16\}\) from [global control](cluster-global-control.md). For fixed \(L\ge1\), take the open radial shell

\[
\Omega_{N,L}=\mathcal V_N\cap
\{L<\|X\|_{2,N}<2L\},
\qquad
h=h_L=\min\{1,65L^{-1/8748}\}.
\tag{11}
\]

For \(s=\|X\|_{2,N}\) in this shell, commuting approximation places \(X\) within distance \(s h_s\le2Lh_L\) of a commuting traceless tuple of normalized norm at most \(2L\).

Only a diagonal net is needed for an orbit cover. The real diagonal traceless tuple ball of radius \(2L\), in the joint normalized norm, has a net of resolution \(Lh\) and cardinality

\[
K\le(1+4/h)^{9N}\le(5/h)^{9N}.
\tag{12}
\]

Simultaneous diagonalization and the extra \(Lh\) net error show that the \(SU(N)\) orbits of these centers cover \(\Omega_{N,L}\) in radius

\[
r=3Lh.
\tag{13}
\]

Using \(SU(N)\) instead of \(U(N)\) changes no conjugation orbit, since a scalar phase can correct a unitary determinant. Thus the \(N^2\)-dimensional unitary net in a point cover does not contribute to the number of orbit labels.

The smooth partition constructed above is supported in the genuine invariant Dirichlet regions

\[
\Omega_{N,L,j}=\Omega_{N,L}\cap
\left\{\operatorname{dist}_{2,N}(X,SU(N)\cdot D_j)<6Lh\right\}.
\]

Equations (9)–(13) give

\[
\boxed{
Z_{\Omega_{N,L}}^D(\beta)
\le e^{\beta W_{N,L}}
\sum_{j=1}^K Z_{\Omega_{N,L,j}}^D(\beta),
\qquad
W_{N,L}=\frac{8e^2p^2}{9N^2L^2h^2}.
}
\tag{14}
\]

Since \(N\ge2\) and \(p\le1+(\log K)/2\), an explicit bound independent of rank is

\[
\boxed{
W_{N,L}\le
\frac{8e^2}{9L^2h^2}
\left[\frac12+\frac92\log(5/h)\right]^2.
}
\tag{15}
\]

For fixed \(\beta,L,m>0\), both costs vanish in normalized planar pressure:

\[
\frac{\beta W_{N,L}}{N^2}\longrightarrow0,
\qquad
\frac{\log K}{N^2}
\le\frac{9\log(5/h)}N\longrightarrow0.
\tag{16}
\]

The explicit rank-independent bound in (15) also tends to zero as \(L\to\infty\), since \(L^{-2}h_L^{-2}\log^2(5/h_L)=O(L^{-2+2/8748}\log^2L)\). This statement concerns the displayed localization error, not the size of the local traces.

## Scope

The finite orbit cover now yields a smooth gauge-invariant IMS localization with exact support, a controlled kinetic cost, and a variational comparison of actual singlet Dirichlet heat traces. Every point in the specified valley shell is covered, including large operator-norm spikes and spectral collisions. The original Yukawa and quartic terms remain intact inside each local operator.

The remaining problem is a useful upper bound for those orbit-tube traces. The tube radius is proportional to \(Lh_L\), which grows in absolute normalized units. The present construction supplies neither a small internal operator-norm bound nor a positive interblock gap, and it does not replace the coupled local Hamiltonian by independent oscillators. The global assembly below completes the localization over all radial scales, while the complete thermal upper bound and the prescribed limits remain open.

## Global assembly audit

The completed [quantum localization note](valley-quantum-localization.md) was read in full. Its radial partition, infinite direct sum, regulator weight, core trace, and final pressure-envelope equality pass the following independent audit.

Use \(R_s=2^s\), \(s\ge1\), and \(h_s=h_{\max\{1,R_s/2\}}\). The smooth sine/cosine partition in \(\log_2L\) has at most two active radial factors at each point. Its derivative sum in physical coordinates is

\[
\sum_s|\nabla\varphi_s|^2
\le\frac{C_\theta^2}{N L^2(\log2)^2}
\quad(L\ge1),
\]

and vanishes for \(L<1\). Its kinetic IMS cost is therefore at most \(C_\theta^2/(8(\log2)^2)\) for \(N\ge2\). The shell factor is supported in \([R_s/2,2R_s]\), where the orbit cover is valid. The supports have a strict radial margin inside \(R_s/3<L<3R_s\) and a strict orbit-distance margin inside \(d_{s,j}<2r_s\).

The product \(\varphi_s\chi_{s,j}\) is well defined and smooth throughout the valley after the stated zero extension. A point in the valley where its shell denominator vanishes cannot be in the closed radial support, because that support has the uniform positive-denominator bound. The radial factor consequently vanishes on a neighborhood of such a point. This justifies the extension without incorrectly extending the normalized orbit partition itself across a zero denominator.

Summing the product gradients gives the radial gradient sum plus
\(\sum_s\varphi_s^2\sum_j|\nabla\chi_{s,j}|^2\); the mixed terms cancel because \(\sum_j\chi_{s,j}\nabla\chi_{s,j}=0\). Thus the orbit contribution is bounded by the largest shell cost, rather than by a sum of all shell costs. With \(\alpha=1/8748\),

\[
\frac{p_s}{N}\le5\log(5/h_s),\qquad h_s\ge R_s^{-\alpha},
\]

and

\[
\frac{\log^2(5/h_s)}{R_s^2h_s^2}
\le (\log5+\alpha\log R_s)^2R_s^{-2+2\alpha}
\le(\log5)^2.
\]

For the last inequality, the logarithmic derivative with respect to \(z=\log R_s\) is
\(-2(1-\alpha)+2\alpha/(\log5+\alpha z)<0\).
Consequently the main note's total scalar IMS bound is correct:

\[
\mathfrak D=
\frac{C_\theta^2}{8(\log2)^2}
+\frac{200e^2}{9}(\log5)^2.
\tag{17}
\]

The countable form argument introduces no further error. Compactly supported valley core vectors meet only finitely many radial shells, each of which has finitely many labels. Their exact IMS identity therefore holds as a finite sum. Nonnegativity of all singlet Dirichlet forms extends the resulting isometry to the closed source form and the countable direct-sum form. The regulator floor on the \(s\)-th local region tends to infinity with \(s\), ensuring compact resolvent of the direct sum as well as of its individual components. The weighted bound below establishes finiteness of its heat trace.

## Regulator-weight audit

On the enlarged \(s\)-th local region, \(L>R_s/3\). Half of the mass potential is

\[
\frac{M_m}{2}=\frac{N^2m^2L^2}{4}
\ge\frac{N^2m^2R_s^2}{36}.
\]

The comparison with mass \(m/\sqrt2\), and hence the scalar heat factor \(e^{-\beta N^2m^2R_s^2/36}\), are correct. Let

\[
S_N=\sum_{s\ge1}K_s e^{-\beta N^2m^2R_s^2/36},
\qquad c=9\alpha=\frac1{972}.
\]

From \(K_s\le5^{9N}R_s^{cN}\), put \(q=cN\), \(a=\beta N^2m^2/36\), and bound

\[
R^qe^{-aR^2}
\le\max\{1,(q/(ae))^{q/2}\}e^{-aR^2/2}.
\]

This is obtained by maximizing \(R^qe^{-aR^2/2}\). Also \(\sum_{s\ge1}e^{-a4^s/2}\le2/a\). Since \(N\ge2\),

\[
\frac{q}{ae}\le\frac{18c}{e\beta m^2},\qquad
\frac2a\le\frac{18}{\beta m^2}.
\]

Thus the complete label bound is verified:

\[
\boxed{
S_N\le5^{9N}
\max\left\{1,\frac{18c}{e\beta m^2}\right\}^{cN/2}
\max\left\{1,\frac{18}{\beta m^2}\right\}.
}
\tag{18}
\]

At fixed positive mass this proves \(\limsup_NN^{-2}\log S_N\le0\). It does not assert that the normalized logarithm tends to zero: the retained regulator weight can give a strictly negative planar contribution. The correct conclusion is absence of a positive planar label cost.

## Core and envelope audit

On the core \(L<3\), the fermion estimate gives
\(\|F(X)\|\le\sqrt{32Nd}\,3\sqrt N\le12\sqrt2N^2\).
The physical Euclidean ball has radius \(3\sqrt N\) and dimension \(D=9d\). Multiplying its volume by the free diagonal heat kernel \((N/(2\pi\beta))^{D/2}\) yields exactly

\[
\frac{(9N^2/(2\beta))^{D/2}}{\Gamma(1+D/2)}.
\]

Using \(\Gamma(1+D/2)\ge(D/(2e))^{D/2}\), \(d\ge3N^2/4\), and the complete fermion factor \(2^{8d}\), one obtains the stated mass-independent bound \(Z_0\le e^{C_0(\beta)N^2}\), with

\[
C_0(\beta)=12\sqrt2\,\beta+8\log2
+\frac92\log_+\left(\frac{4e}{3\beta}\right).
\tag{19}
\]

Finally let \(\mathcal T_N\) be the supremum of the actual orbit-tube traces at fixed rank and mass. The main trace comparison is

\[
Z^{\rm v,D}_{N,m}
\le e^{\beta\mathfrak D}
\left[Z^D_{0,N,m}+S_N(\beta,m)\mathcal T_N(\beta,m/\sqrt2)\right].
\]

Taking the rank limsup, the upper bound (18) contributes no positive term. Taking the subsequent mass-removal upper envelope removes the fixed rescaling by \(\sqrt2\). The reverse comparison follows at the same mass because every core or tube operator is a Dirichlet restriction of the valley operator. Therefore, allowing extended-real values,

\[
\boxed{P_{\rm v}^+(\beta)
=\max\{P_0^+(\beta),P_{\mathcal T}^+(\beta)\}.}
\tag{20}
\]

There is no problematic subtraction or exchange of an infinite label supremum with a rank limit: \(\mathcal T_N\) is defined before either limit, and the same-mass Dirichlet bound holds for that supremum. All local domains are independent of mass, so their traces and the relevant envelopes are monotone as mass decreases. Equation (20), the core constant (19), and the strict-support and zero-denominator arguments all pass the final audit. The remaining required input is a mass-uniform planar bound on the actual orbit-tube traces; the localization theorem does not supply it.
