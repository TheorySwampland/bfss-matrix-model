# Quantum stability under color trimming

A color subspace of rank $r=o(N)$ contributes only $O(\sqrt{r/N})$ to the norm of the full normalized Yukawa operator on a bounded matrix ball. This gives a comparison of actual native quantum heat traces when only that Yukawa contribution is removed. The kinetic form, the full quartic potential, the physical Gauss constraint, and all fermion components remain. No wavefunction is localized to the chosen color subspace, and no derivative of its possibly discontinuous spectral projection is taken.

The same estimate controls the complete frozen boson–fermion oscillator pressure. It is useful for distinguishing a small color outlier from a perturbation of all $N^2$ modes. It does not supply the missing global oscillator comparison, a useful coherent source capacity, or a mass-scale spectral conclusion. In particular the time scale of the resulting vanishing pressure error is explicit below.

This is a batch-69 derivation, pending independent review. The normalization and the local oscillator interface are those of [the quantum transverse heat calculation](core-quantum-transverse-heat.md). All finite-dimensional estimates needed here are derived below.

## Full coefficient and color support

Put

$$
d=N^2-1,\qquad h=d^{-1},\qquad
\delta=(Nd)^{-1/2},\qquad \beta=td,
$$

$$
\mathscr H=-h^2\Delta+2U(y)+2\Phi(y),\qquad
A_y=\sum_{i=1}^9\operatorname{ad}_{y_i}\otimes\gamma^i.
\tag{1}
$$

The full Clifford normalization is

$$
\operatorname{Tr}_{\mathcal F}e^{-2\beta\Phi(y)}
=\prod_{j=1}^{8d}2\cosh(\beta\delta\nu_j(y)),
\qquad
\|2\Phi(y)\|=\frac\delta2\operatorname{Tr}|A_y|.
\tag{2}
$$

The list $\nu_j$ contains one member of each signed pair, including zero pairs. Equality in the norm formula follows by occupying every negative one-particle slot, or every positive one. The trace identities for the adjoint representation and the sixteen gamma matrices give

$$
\|A_z\|_{\rm HS}^2=32N|z|_{\rm HS}^2
\tag{3}
$$

for every traceless Hermitian nine-tuple $z$.

Let $P$ be any orthogonal color projection of rank $r$, let $Q=I-P$, and set

$$
b_i=Qy_iQ-\frac{\operatorname{Tr}(Qy_iQ)}N I,
\qquad z_i=y_i-b_i.
\tag{4}
$$

Both $b_i$ and $z_i$ are traceless. Define $z_i^0=y_i-Qy_iQ$, before its scalar trace is removed. Its range lies in

$$
W=\operatorname{Ran}P+\sum_{i=1}^9\operatorname{Ran}(Qy_iP),
\qquad m=\dim W\le\min(N,10r).
\tag{5}
$$

Because $z_i^0$ is Hermitian, it is supported on $W$ on both sides. Removing its scalar trace leaves its adjoint action unchanged. Every traceless color matrix supported on $W^\perp$ therefore belongs to the common kernel of all $\operatorname{ad}_{z_i}$. Consequently

$$
\operatorname{rank}A_z\le32Nm,
\qquad
|z|_{\rm HS}\le|z^0|_{\rm HS}\le|y|_{\rm HS}.
\tag{6}
$$

The last inequality uses the orthogonal block decomposition into $Qy_iQ$ and its complement. The rank bound also holds when $W$ is the whole color space, by its trivial dimension bound.

Combining (2), (3), (6), and the singular-value Cauchy–Schwarz inequality proves

$$
\boxed{\quad
\|2\Phi(y)-2\Phi(b)\|
\le16\sqrt{\frac{Nm}{d}}\,|z|_{\rm HS}.
\quad}
\tag{7}
$$

Thus the perturbation is bounded by $C R\sqrt{r/N}$ on $|y|\le R$. The estimate is on the complete Clifford module; it is neither a normalized trace estimate nor an expectation in a selected fermion state.

## Actual native quantum comparison

Let $\Omega\subset\{|y|<R\}$ be a bounded invariant native domain. Suppose $P(y)$ is a measurable equivariant projection of rank at most $r_*$ almost everywhere. The trimmed potential $\Phi(b(y))$ is then a bounded measurable equivariant multiplication operator. It is sufficient that it have this regularity: it does not enter a kinetic coefficient or a wavefunction cutoff.

On the same physical Dirichlet form domain as $\mathscr H_\Omega$, define

$$
\widetilde{\mathscr H}_\Omega
=-h^2\Delta+2U(y)+2\Phi(b(y)),
\qquad
e_*=16R\sqrt{\frac{N\min(N,10r_*)}{d}}.
\tag{8}
$$

Only the Yukawa multiplication in (8) has changed. The full original quartic potential $U(y)$ is retained, including every term containing $P(y)$. In particular $U(b)$ is not substituted for $U(y)$.

The two native forms have the same domain, and (7) gives

$$
-e_*I\le\mathscr H_\Omega-
\widetilde{\mathscr H}_\Omega\le e_*I.
\tag{9}
$$

Their resolvents are compact. Applying min–max to (9), and then summing the resulting eigenvalue inequalities, gives the actual quantum estimate

$$
\boxed{\quad
e^{-\beta e_*}\operatorname{Tr}_{\rm phys}
e^{-\beta\widetilde{\mathscr H}_\Omega}
\le\operatorname{Tr}_{\rm phys}e^{-\beta\mathscr H_\Omega}
\le e^{\beta e_*}\operatorname{Tr}_{\rm phys}
e^{-\beta\widetilde{\mathscr H}_\Omega}.
\quad}
\tag{10}
$$

This uses eigenvalue monotonicity, not operator monotonicity of the exponential. It also holds after restricting both forms to the same fixed gauge-invariant fermionic spectral subspace, such as an actual Casimir band: restricting a bounded form perturbation preserves (9). The band need not reduce either Yukawa operator. On a nonzero such space,

$$
\left|\frac1d\log\operatorname{Tr}e^{-td\mathscr H_\Omega}
-\frac1d\log\operatorname{Tr}e^{-td\widetilde{\mathscr H}_\Omega}
\right|\le t e_*.
\tag{11}
$$

No positivity of the trimmed Hamiltonian is assumed. The original native Hamiltonian is nonnegative; (9) only implies that the trimmed one is bounded below by $-e_*$.

## An actual spectral trimming rule

An equivariant choice requiring no local frame is

$$
S(y)=\sum_i y_i^2,\qquad
P_a(y)=\mathbf1_{(a^2,\infty)}(S(y)).
\tag{12}
$$

Since $\operatorname{Tr}S=|y|^2$, its rank obeys $r(y)\le R^2/a^2$ on the native ball. Moreover

$$
\sum_i(Qy_iQ)^2\le QS(y)Q\le a^2Q.
\tag{13}
$$

The scalar trace removal in (4) costs at most

$$
\left(\sum_i\left|\frac{\operatorname{Tr}(Qy_iQ)}N\right|^2\right)^{1/2}
=\frac1N\left(\sum_i|\operatorname{Tr}(Py_iP)|^2\right)^{1/2}
\le\frac{R\sqrt r}{N}.
\tag{14}
$$

Write $\tau(b)=\|\sum_i b_i^2\|^{1/2}$. The triangle inequality for the stacked color operator, (13), and (14) give

$$
\tau(b)\le a+\frac{R^2}{aN},\qquad
\|2\Phi(y)-2\Phi(b)\|
\le16\sqrt{10}\,R^2\frac{\sqrt N}{a\sqrt d}.
\tag{15}
$$

In particular, take $a=M_N/\sqrt N$ with $M_N\to\infty$. Then

$$
\tau(b)\le\frac{M_N+R^2/M_N}{\sqrt N},\qquad
e_*\le16\sqrt{10}\,R^2\frac{N}{M_N\sqrt d}.
\tag{16}
$$

At fixed $R$ and bounded $t$, (10)–(11) therefore change the normalized logarithmic quantum heat trace by $O_R(t/M_N)=o(1)$. A slowly growing operator-norm cap can be imposed on the Yukawa argument at this scale without changing its leading $N^2$ pressure. This is a uniform comparison on the full physical native domain, including its actual bosonic interactions.

Discontinuities when an eigenvalue of $S$ crosses $a^2$ are harmless here. No derivative of $P_a$, a smooth replacement of its rank, or spectral-gap lower bound is needed for the bounded potential comparison. The same discontinuities would matter if (12) were instead used to localize a wavefunction or modify the kinetic form; neither operation is made here.

## Frozen full oscillator comparison

The corresponding bosonic linearization is the actual rectangular map

$$
(L_y v)_{ij}=[y_i,v_j]+[v_i,y_j],\qquad i<j.
\tag{17}
$$

As in the local quantum calculation,

$$
\|L_z\|_{\rm HS}^2=16N|z|^2.
\tag{18}
$$

The nine-tuples whose entries are supported on $W^\perp$ lie in its kernel. Thus $\operatorname{rank}L_z\le18Nm$, and

$$
\|L_z\|_1\le12\sqrt2\,N\sqrt m\,|z|.
\tag{19}
$$

For a Hermitian matrix $B$, differentiating $\operatorname{Tr}\log\cosh(cB)$ along an affine matrix path gives

$$
|\operatorname{Tr}\log\cosh(cB)
-\operatorname{Tr}\log\cosh(cC)|\le c\|B-C\|_1.
\tag{20}
$$

Indeed its derivative is $c\operatorname{Tr}(\tanh(cB_s)(B-C))$, whose absolute value is at most $c\|B-C\|_1$. The trace derivative is valid at degeneracy by smooth functional calculus. For rectangular maps apply (20) to the Hermitian dilation $\left[\begin{smallmatrix}0&L^*\\L&0\end{smallmatrix}\right]$. Its nonzero eigenvalues are the signed singular values and its trace norm is twice that of $L$. This proves the same bound for $\operatorname{Tr}\log\cosh(c|L|)$.

Define the complete oscillator cancellation term

$$
\mathcal P_c(y)
=\frac12\operatorname{Tr}\log\cosh(cA_y)
-\operatorname{Tr}\log\cosh(c|L_y|).
\tag{21}
$$

Every zero mode is included. From (3), (6), (19), and (20),

$$
\boxed{\quad
|\mathcal P_c(y)-\mathcal P_c(b)|
\le(16+12\sqrt2)cN\sqrt m\,|z|.
\quad}
\tag{22}
$$

At the quantum heat parameter $c=\beta\delta=t\sqrt{d/N}$ this gives

$$
\frac1d|\mathcal P_{\beta\delta}(y)
-\mathcal P_{\beta\delta}(b)|
\le(16+12\sqrt2)t\sqrt{\frac{Nm}{d}}\,|z|.
\tag{23}
$$

Thus the same low-color-rank perturbation changes the full frozen quantum pressure by $o(1)$ per $d$, at bounded $t$ and $r=o(N)$. This controls the fermionic and bosonic factors together without selecting a gamma channel, throwing away longitudinal zero modes, or using an average over fermion states. It concerns the factor (21); it does not compare the actual nonlinear bosonic potential with a frozen oscillator on the whole native domain.

## Time and source limitation

The quantitative condition in (11) is $tR\sqrt{r/N}\to0$, or the sufficient condition $tR^2/M_N\to0$ in (16). This matters for the original mass problem. Its normalized mass scale is $\mathfrak m=hN^{-4/3}$, so inverse mass time has $t=\beta/d\asymp N^{4/3}$. Merely having $r=o(N)$ does not give vanishing pressure error there. A nontrivial integer-rank outlier with bounded radius is not certified negligible by (7) at that time. Taking $M_N\gg N^{4/3}$ on a fixed ball eventually makes $P_a=0$; that tautological choice supplies no useful reduction to a small operator-norm cap.

Nor does (10) justify the analogous inequality with an arbitrary coherent covariance inserted inside the trace. A form ordering does not order the two heat operators. The original source operator and its covariance must therefore remain in the separate coherent-capacity argument unless an additional valid weighted comparison is proved.

Finally, the native comparison leaves $U(y)$ intact. It does not control Brownian path excursions in a proposed globally frozen oscillator formula. An attempt to average the positive quartic comparison remainder against an unrestricted Gaussian path would require another argument; a positive quartic exponential is not Gaussian-integrable. The new result removes the crude full-Fock Yukawa cost of a small color outlier, while retaining this bosonic and source obstruction explicitly.
