# Gaussian pinned Gibbs comparison

The complete Gaussian branch ensemble of the actual physical Gibbs state has relative entropy per \(N^2\) of order \(n^{-2}\) to a countable family of genuine Gibbs states with quadratic Gram pins. Its label divergence is retained, and the bin entropy cancels from the useful upper bound. The same pins stabilize a backward coupling comparison for the original corner interaction. The weighted backward heat differences and their relation to charged lower-rank Gibbs states remain unestimated.

The complete [entry](../ENTRY.md) and [problem](../input/problem.md) were read. The established [Gaussian Gram conditioning](gaussian-gram-conditioning.md) supplies the actual instrument and its finite moment, entropy, and IMS identities; those proofs are inputs. The original interaction is the one in [corner coupling flow](corner-coupling-flow.md). This note proves the pinned comparison and the backward reference identities. Its [independent review](gaussian-pinned-gibbs-review.md) checks the complete argument.

## Pinning family

Fix \(m>0\), a compact interval \(I\subset(0,\infty)\), \(\beta\in I\), and \(N>n\ge2\). Put \(d=N^2-1\), \(H=H_{N,m}=T+V+M+F\), and \(\rho=e^{-\beta H}/Z_N^s\) on the original full-singlet space, with every fermion retained. Here \(M\) is the positive mass term and \(F\) retains its original sign. Let \(E=\langle H\rangle_\rho\), \(Q_{IJ}=\operatorname{Tr}(X_IX_J)/N\), and \(R^2=\sum_I\operatorname{Tr}X_I^2\). Use the actual Gaussian branches \(p_j,\rho_j\) at resolution \(0<\epsilon\le1\), and set \(e_\epsilon=5\langle R^2\rangle_\rho/(2N^3\epsilon^2)\). Their averaged energy is \(E+e_\epsilon\), and all multiplication moments needed below are preserved in mean.

In this note use the unprojected bin center \(C_j=\epsilon j\in\operatorname{Sym}_9(\mathbb R)\), expressed in the same Frobenius orthonormal coordinates as the construction. It need not be positive semidefinite. For a fixed \(\kappa>0\), define on the original full-singlet space

\[
U_j=\kappa N^2\|Q-C_j\|_{\mathrm F}^2,\qquad
H_j^{\rm pin}=H_{N,m}+U_j,\qquad
Z_j^{\rm pin}=\operatorname{Tr}_{\rm phys}e^{-\beta H_j^{\rm pin}},\qquad
\Gamma_j^{\rm pin}=e^{-\beta H_j^{\rm pin}}/Z_j^{\rm pin}.
\tag{1}
\]

Use the positive closed form sum for \(H_j^{\rm pin}\). Every \(U_j\) is nonnegative and gauge invariant, and the common invariant smooth core makes the form sum densely defined. Min–max bounds its heat trace by the finite physical trace of \(H_{N,m}\); injectivity of its positive heat operator makes that trace nonzero. Thus \(0<Z_j^{\rm pin}<\infty\), without any assertion about entrywise positivity of a fermionic heat kernel. All original conditional branch moments needed for \(U_j\) are finite. The same elementary bin estimate as in the construction holds before positive-cone projection, so

\[
\overline U:=\sum_jp_j\langle U_j\rangle_j
\le\frac{225}{2}\kappa N^2\epsilon^2.
\tag{2}
\]

For \(a>0\), the layer-cake formula and the fact that an interval of length \(\ell\) contains at most \(\ell+1\) integers bound a shifted Gaussian lattice sum by
\(\sup_z\sum_{k\in\mathbb Z}e^{-a^2(z-k)^2}\le1+\sqrt\pi/a\).
The extended Golden–Thompson inequality on the physical Hilbert space therefore gives

\[
\begin{aligned}
\mathcal Z_{\rm pin}:=\sum_jZ_j^{\rm pin}
&\le\operatorname{Tr}_{\rm phys}\left(e^{-\beta H_{N,m}}\sum_je^{-\beta U_j}\right)\\
&\le C_{\rm lat}Z_N^s,\qquad
C_{\rm lat}:=
\left(1+\frac{\sqrt\pi}{\epsilon N\sqrt{\beta\kappa}}\right)^{45}.
\end{aligned}
\tag{3}
\]

The middle trace means the equivalent positive trace with \(e^{-\beta H/2}\) on both sides. Nonnegative trace sums justify the interchange. For the domain passage, first replace \(U_j\) by the bounded nonnegative \(\min(U_j,L)\). Finite spectral compressions of the fixed \(H\) give the finite-dimensional [Golden–Thompson inequality](https://journals.aps.org/pr/abstract/10.1103/PhysRev.137.B1127). Their semigroups converge strongly for this bounded perturbation, while the right side converges by trace-class continuity against bounded strongly convergent operators; lower semicontinuity of the positive trace gives the bounded-perturbation inequality. Finally let \(L\uparrow\infty\). Monotone convergence of positive closed forms gives strong convergence on the left, and dominated trace convergence gives the claimed right side. Lower semicontinuity of the left trace completes (3). The positive quartic pin introduces no artificial domain boundary.

## Exact recorded relative entropy

Define the normalized pinned label law and the two classical–quantum states

\[
r_j=Z_j^{\rm pin}/\mathcal Z_{\rm pin},\qquad
\Omega=\bigoplus_jp_j\rho_j,\qquad
\Xi=\bigoplus_jr_j\Gamma_j^{\rm pin}.
\tag{4}
\]

All signed sums below are finite before subtraction. In fact each branch has finite pinned energy, finite entropy, and
\(-\beta\langle H_j^{\rm pin}\rangle_j\le\log Z_j^{\rm pin}\le\log Z_N^s\).
Equation (2) and the IMS identity make the pinned energies summable. These inequalities give absolute summability of \(p_j\log Z_j^{\rm pin}\), while the countable label entropy and averaged branch entropy were already proved finite. Consequently the classical–quantum chain rule gives the exact finite identity

\[
\begin{aligned}
\mathfrak D_{\rm pin}
&:=D(\Omega\Vert\Xi)\\
&=D(p\Vert r)+\sum_jp_jD(\rho_j\Vert\Gamma_j^{\rm pin})\\
&=\log\frac{\mathcal Z_{\rm pin}}{Z_N^s}
+\beta(e_\epsilon+\overline U)-\delta S_N-H_J.
\end{aligned}
\tag{5}
\]

Here \(\delta S_N=\sum_jp_jS(\rho_j)-S(\rho)\) is the already established branch entropy change, and \(H_J\) is the bin Shannon entropy. Writing \(\delta S_N=\Delta_N-\chi_N\), where \(\Delta_N\ge0\) is the forgotten entropy gain and \(0\le\chi_N\le H_J\), gives the nonnegative remainder decomposition

\[
\mathfrak D_{\rm pin}
=\log\frac{\mathcal Z_{\rm pin}}{Z_N^s}
+\beta(e_\epsilon+\overline U)
-\Delta_N-(H_J-\chi_N).
\tag{6}
\]

In particular, the logarithmic record entropy cancels from the useful upper bound:

\[
\boxed{
0\le D(p\Vert r)+\sum_jp_jD(\rho_j\Vert\Gamma_j^{\rm pin})
\le\log C_{\rm lat}+\beta e_\epsilon
+\frac{225}{2}\beta\kappa N^2\epsilon^2.
}
\tag{7}
\]

The actual radius bound \(\langle R^2\rangle_\rho\le C_RN\) gives \(e_\epsilon\le5C_Rn^2/(2N^2)\) at \(\epsilon=1/n\), while \(\log C_{\rm lat}\) is bounded uniformly for \(N>n\). Thus, at fixed \(\kappa,m,I\), (7) implies the uniform all-rank estimate

\[
\boxed{
\frac{\mathfrak D_{\rm pin}}{N^2}
\le\frac{C_{m,I,\kappa}}{n^2},\qquad N>n\ge2.
}
\tag{8}
\]

For comparable ranks the unnormalized bound is \(O(1)\). It is an averaged relative-entropy comparison to actual physical Gibbs states with quadratic Gram pins. It does not replace any original branch by a Gibbs state exactly, discard the classical label divergence, or assert a trace-distance estimate uniform in a small corner rank. Data processing can transfer the left side to any fixed corner-plus-boundary channel, but the resulting reference remains the true marginal of the pinned full-rank Gibbs state.

Nonnegativity in (6) also yields the immediate pressure comparison
\[
-\beta(e_\epsilon+\overline U)
\le\log\frac{\mathcal Z_{\rm pin}}{Z_N^s}
\le\log C_{\rm lat}.
\]
Thus the complete softly pinned partition sum reproduces the original normalized pressure within \(O(n^{-2})\), uniformly over \(N>n\), at the stated resolution. This compares two rank-\(N\) quantities; it is not yet a comparison between different ranks.

## Stable backward comparison

For a fixed rank ratio \(x=n/N\), put
\(K=(1-x)(W-V)-(1-\sqrt x)F\), the original corner energy defect per \(\alpha=(n^2-1)/(N^2-1)\). Let \(0<h\le1\) and choose the fixed pin coefficient so that \(\kappa>8h a_N\), where \(a_N=N^2/(N^2-4)\le9/5\). A rank-independent strict margin is supplied by \(\kappa>72h/5\); the choice \(\kappa=16,h=1\) works at every allowed rank. Define

\[
H_{j,-h}^{\rm pin}=H-hK+U_j,\qquad
f_j(-h)=\log\operatorname{Tr}_{\rm phys}e^{-\beta H_{j,-h}^{\rm pin}},\qquad
f_j(0)=\log Z_j^{\rm pin},\qquad
\Gamma_{j,-h}^{\rm pin}=e^{-\beta H_{j,-h}^{\rm pin}-f_j(-h)}.
\tag{9}
\]

Here \(w(Q)=\tfrac12[(\operatorname{tr}Q)^2-\operatorname{tr}Q^2]\) and \(W=a_NN^2w(Q)-b_NV\), \(b_N=2/(N^2-4)\), have the original ordered-sum normalization. The backward Hamiltonian is stable at every bin center, despite the instability of the unpinned backward flow. To verify it directly, its quartic and Yukawa coefficients become
\(v_h=1+h(1-x)(1+b_N)>0\) and \(\xi_h=1+h(1-\sqrt x)\le2\). The fixed-mass bound \(|F|\le M/2+32d/m^2\), the inequalities \(w(Q)\le4\|Q\|^2\), \(\|Q-C_j\|^2\ge\tfrac12\|Q\|^2-\|C_j\|^2\), and \(\|Q\|^2\ge R^4/(9N^2)\) give

\[
\begin{aligned}
H_{j,-h}^{\rm pin}
&\ge T+\left(\frac\kappa2-4ha_N\right)N^2\|Q\|^2
-\kappa N^2\|C_j\|^2-\frac{64d}{m^2}\\
&\ge T+c_\kappa R^4
-\kappa N^2\|C_j\|^2-\frac{64d}{m^2},\qquad
c_\kappa:=\frac19\left(\frac\kappa2-4ha_N\right)>0.
\end{aligned}
\tag{10}
\]

The leading scalar quartic is strictly positive in all directions. Lower-degree terms are infinitesimally form bounded relative to the positive kinetic-plus-quartic form; the remaining positive commutator term can be retained in the form domain. This gives the closed lower-bounded form realization. The second line dominates a confining oscillator after using \(R^4\ge N R^2-N^2/4\), hence its ambient and physical heat traces are finite. It also yields
\(f_j(-h)\le C_{m,I,\kappa,h}N^2+\beta\kappa N^2\|C_j\|^2\).
The original mean bound on \(Q\) and the Gaussian label estimate make this upper bound summable against \(p_j\). The branch Gibbs variational lower bound and finite mean energy show that the weighted negative parts are summable as well.

Write \(k_j=\langle K\rangle_j\) and \(k=\langle K\rangle_\rho=\sum_jp_jk_j\), using preservation of the multiplication moments. Every original branch has finite energy and entropy for both Hamiltonians in (9), so subtraction of their exact relative-entropy identities gives

\[
D(\rho_j\Vert\Gamma_{j,-h}^{\rm pin})
=D(\rho_j\Vert\Gamma_j^{\rm pin})
-\beta h k_j+f_j(-h)-f_j(0).
\tag{11}
\]

All these identities have finite countable averages by the preceding bounds. Set
\(\mathfrak D_{-h}=\sum_jp_jD(\rho_j\Vert\Gamma_{j,-h}^{\rm pin})\ge0\).
The exact averaged identity, followed by its upper secant, is

\[
\boxed{
\begin{aligned}
\beta k
&=\frac1h\sum_jp_j[f_j(-h)-f_j(0)]
+\frac{\mathfrak D_{\rm pin}-D(p\Vert r)-\mathfrak D_{-h}}h\\
&\le\frac1h\sum_jp_j[f_j(-h)-f_j(0)]
+\frac{\mathfrak D_{\rm pin}-D(p\Vert r)}h,
\qquad k=\sum_jp_jk_j.
\end{aligned}
}
\tag{12}
\]

The nonnegative input-reference allowance in the upper bound, divided by \(N^2\), is \(O_{m,I,\kappa,h}(n^{-2})\) at \(\epsilon=1/n\). The exact equality also retains the favorable negative backward-reference divergence; no small absolute bound on that term is claimed. This gives a backward upper comparison for the interaction in every original Gaussian branch. The actual center law remains present. One must not replace its weighted sum of backward free energies by an unrestricted sum over all backward pins: the unpinned negative-\(W\) instability prevents inferring finiteness of such a sum.

## Current boundary

The new recorded divergence in (5) bounds variational departures of the actual branches from genuine softly pinned Gibbs states. The stable comparison (12) controls the original interaction by a weighted family of backward heat differences and an explicit subplanar error. Neither construction identifies the pinned corner marginal with a rank-\(n\) pinned Gibbs state. No vanishing upper bound on the combined charged heat, carrier, output relative entropy, overlap, and interaction expression follows without a further estimate on that retained weighted family. The original full-sequence thermal statement remains open.
