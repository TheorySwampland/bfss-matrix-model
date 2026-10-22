# Entropy and geometry of a moving fast reset

A fast Hamiltonian depending on quantum slow coordinates does not require a change to a fixed-frequency Fock frame merely to estimate the entropy lost by a vacuum reset. Its fiber partition function can be averaged against the actual slow position marginal. This removes one artificial connection cost from the variational setup, while leaving the actual kinetic compression and physical charge constraint intact.

The second result is the exact intrinsic quantum metric of the full-vector frozen BFSS vacuum line. It gives a rank-subleading Cartan Born–Huang cost, but does not include the original gauge-orbit metric. The [spectral-slice compression](abelian-vacuum-compression.md) treats that separate cost. The [entry](../ENTRY.md) was reread in full.

## Coordinate-dependent conditional entropy

Let the Hilbert space be \(\mathcal H_{\rm s}\otimes\mathcal F\), with slow coordinates \(x\), and let \(\rho\) be a normalized density with the finite entropy and energy quantities below. Its slow marginal is \(\rho_{\rm s}=\operatorname{Tr}_{\mathcal F}\rho\). Suppose \(K(x)\ge0\) is a measurable family of fast excitation operators and

\[
Z_K(t,x)=\operatorname{Tr}_{\mathcal F}e^{-tK(x)}<\infty,
\qquad t>0.
\tag{1}
\]

Treat \(K\) and \(\log Z_K(t,x)\) as decomposable multiplication operators. Then

\[
\boxed{
S(\rho)-S(\rho_{\rm s})
\le t\operatorname{Tr}(\rho K)
+\operatorname{Tr}\bigl(\rho_{\rm s}\log Z_K(t,x)\bigr).
}
\tag{2}
\]

There is no commutation hypothesis between \(\rho_{\rm s}\) and \(K(x)\). In particular, off-diagonal quantum coherence in the slow position variable is retained.

One proof uses entropy data processing on the conditioning system. Measure the slow position and discard any other slow information. If \(p(x)\rho_{{\rm f}|x}\) is the resulting unnormalized fast density, conditional entropy can only increase:

\[
S(\rho)-S(\rho_{\rm s})
\le\int p(x)S(\rho_{{\rm f}|x})\,dx.
\]

The fast Gibbs variational inequality at each \(x\) bounds its integrand by \(t\operatorname{Tr}(\rho_{{\rm f}|x}K(x))+\log Z_K(t,x)\), proving (2). Continuous position measurements can be obtained from finite measurable partitions; the statement assumes the finite conditional entropies or a justified truncation limit. This argument measures position only for the entropy bound. It does not replace the original state or reset its slow density to a diagonal one.

For finite truncations there is also a direct operator proof. Put

\[
B=-tK-\log Z_K(t,x),\qquad
\widetilde Z=\operatorname{Tr}\exp(\log\rho_{\rm s}\otimes1+B).
\]

Golden–Thompson and \(\operatorname{Tr}_{\mathcal F}e^B=1\) give \(\widetilde Z\le1\). Relative entropy against the normalized exponential then gives (2), with the additional nonpositive term \(\log\widetilde Z\). This makes the role of the noncommuting slow marginal explicit.

## Moving vacuum isometry

Suppose a normalized fast vector \(u(x)\) defines an admissible isometry

\[
(I\phi)(x)=\phi(x)\otimes u(x),\qquad
\mathcal R\eta=I\eta_{\rm s}I^*,\qquad
\eta_{\rm s}=\operatorname{Tr}_{\mathcal F}\eta.
\tag{3}
\]

This reset preserves the entire slow density kernel. Since \(I^*I=1\), it has entropy \(S(\mathcal R\bar\eta)=S(\bar\eta_{\rm s})\) for a normalized branch \(\bar\eta\). Physical charge compatibility, a common fiber identification, and finite reset energy remain requirements of (3). They are not supplied by (2).

For the actual Gibbs branch \(\eta=f\rho f\) in [local thermal reset](local-thermal-reset.md), let \(p=\operatorname{Tr}\eta\) and \(E=\operatorname{Tr}(\eta K)\). Assume the complete energy comparison

\[
\operatorname{Tr}H\mathcal R\eta-\operatorname{Tr}H\eta
\le-(1-\varepsilon)E+2\operatorname{Tr}(\eta D_{\rm s}),
\qquad0\le\varepsilon<1,
\tag{4}
\]

where the finite expectation of the slow error \(D_{\rm s}\ge0\) is preserved. The same global binary trial state, now using (2), proves

\[
\boxed{
E\le\frac{2\mathcal I_\vartheta+4\operatorname{Tr}(\eta D_{\rm s})}{1-\varepsilon}
+\frac2{\beta(1-\varepsilon)}
\left[h_2(p)+\operatorname{Tr}\left(\eta_{\rm s}\log Z_K(t,x)\right)\right],
\quad t=\frac{\beta(1-\varepsilon)}2.
}
\tag{5}
\]

Here \(\mathcal I_\vartheta\) is the original kinetic localization cost. The last expectation is subnormalized; no extra factor \(p\) should multiply it.

If the fiber contains at most \(M\) bosonic and \(M\) complex fermionic excitation modes with frequencies at least \(R(x)>0\), then

\[
\log Z_K(t,x)\le M\log\coth\!\left(\frac{tR(x)}2\right).
\tag{6}
\]

A restriction to a physical neutral fast sector only decreases this excitation trace. Its vacuum must be present. For charged sectors the matching floor and any degeneracy remain, as in the earlier charge-compatible theorem.

When the original fast Hamiltonian is \(E_0(x)+K(x)\), its positive vacuum energy \(E_0(x)\) is included in the full Hamiltonian and retained in the Gibbs state. Its expectation cancels in the reset difference only because (3) preserves the slow marginal. No change of energy zero is made.

## Intrinsic full-vector vacuum line

For one complex root, let \(\mathbf r\in\mathbb R^9\setminus\{0\}\), set \(r=|\mathbf r|\), \(n=\mathbf r/r\), and \(\Omega=\sqrt{r^2+s}\). The frozen normal bosons consist of two real copies of the eight-dimensional plane \(n^\perp\). Their normalized Gaussian is

\[
u_{\rm b}(z;r)=\left(\frac{N\Omega}{\pi}\right)^4
e^{-N\Omega|z|^2/2},\qquad z\in\mathbb R^{16}.
\tag{7}
\]

Use the orthogonal normal-bundle connection to compare neighboring fibers. Its rotations annihilate this isotropic Gaussian. Differentiating its frequency gives

\[
\langle u_{\rm b},du_{\rm b}\rangle=0,
\qquad
\|du_{\rm b}\|^2=2(d\log\Omega)^2
=\frac{2r^2}{(r^2+s)^2}\,dr^2.
\tag{8}
\]

The sixteen complex root fermions have one-particle matrix proportional to \(\Gamma\cdot n\). Choose the sign convention in which the negative eight-dimensional band is filled. Its projector is

\[
P_-(n)=\frac{1-\Gamma\cdot n}{2}.
\tag{9}
\]

The normalized Slater determinant spans a real vacuum line. Its quantum metric and Berry curvature follow directly from the projector:

\[
\begin{aligned}
g_{\rm f}(dn,dn)
&=\operatorname{Tr}\bigl(P_-(dP_-)^2\bigr)=2|dn|^2,\\
\mathcal F_{\rm Berry}(u,v)
&=i\operatorname{Tr}\bigl(P_-[\partial_uP_-,\partial_vP_-]\bigr)=0.
\end{aligned}
\tag{10}
\]

For the first identity, \((\Gamma\cdot dn)^2=|dn|^2\) and \(\operatorname{Tr}P_-=8\). For the second, the traces of the antisymmetric two-gamma term and the three-gamma term vanish. The occupied rank-eight bundle need not have a global basis; its determinant line is enough. Since \(S^8\) is simply connected, this flat line admits a parallel real unit section. No assertion about permutation holonomy on an unordered many-center quotient is needed here.

The tensor product of the boson and fermion vacua therefore has exact intrinsic metric

\[
\boxed{
g_{\rm vac}
=\frac{2r^2}{(r^2+s)^2}\,dr^2+2|dn|^2
\le\frac{2}{r^2}|d\mathbf r|^2.
}
\tag{11}
\]

The frozen vacuum is neutral under the root charge: filling eight of sixteen fermions cancels the charge offset, and the bosonic Gaussian is invariant. Its physical scalar vacuum energy is \(8(\Omega-r)\), which remains positive for \(s>0\).

For labelled Cartan centers \(x_a\in\mathbb R^9\), \(\sum_ax_a=0\), take the product over roots \(r_{ab}=|x_a-x_b|\). In the trace-normalized Cartan metric the squared norm of each root covector is two. Hence the Born–Huang potential for the intrinsic Cartan kinetic operator \(-\Delta_x/(2N)\) is

\[
\boxed{
V_{\rm BH}
=\frac1N\sum_{a<b}\left[
\frac{2r_{ab}^2}{(r_{ab}^2+s)^2}+\frac{16}{r_{ab}^2}\right]
\le\frac{18}{N}\sum_{a<b}\frac1{r_{ab}^2}.
}
\tag{12}
\]

If all gaps exceed \(R\), this is at most \(9(N-1)/R^2\), and its normalized value is at most \(9/(NR^2)\).

## Physical boundary

Equation (12) is the intrinsic vacuum-line cost along commuting Cartan directions. It is not the entire kinetic compression in a BFSS slice. Gauge-orbit derivatives, off-block coordinate dependence of the metric, and connections acting on arbitrary input states require separate estimates. In particular, rescaling input oscillators to a moving frame can create an additional connection term even though the vacuum's Berry curvature vanishes.

A fixed \(X_1\)-diagonal slice also has a different massive quadratic form from the intrinsic normal fiber: its fast inverse metric is nontrivial, while the scalar mass is measured in its original coordinate norm. One cannot insert the isotropic frequency in (7) into that slice without transforming the base coordinates and the complete scalar potential. The [exact slice calculation](abelian-vacuum-compression.md) retains this distinction.

Finally, [radius packing control](radius-packing-control.md) shows that the complete singleton-separated region and its localized current vanish in the prescribed rank-first order at positive mass. The moving-vacuum formulas are a controlled geometric prototype. The remaining thermodynamic task requires comparable estimates for populated internal blocks, whose slow gauge charge may prevent the neutral reset (3). Neither the entropy theorem nor the vacuum metric bypasses that charge constraint.
