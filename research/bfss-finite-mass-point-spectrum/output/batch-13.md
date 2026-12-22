# Thirteenth research batch

Date: 2026-10-12. Status: **PROGRESS; Physics Atlas #70 remains unresolved.** No positive spectral atom at increasing rank has been constructed, and no uniform massive-window exclusion has been proved. The full entry was reread before this continuation. The new deductions have complete derivations in the linked notes and await any separately commissioned independent review.

The main advance is an assembled self-adjoint coefficient equation whose entire actual source has the required three-halves radius weight. This closes the scalar geometric-source problem left by earlier local equations. A second result replaces the inverse range metric by an explicit bounded compatibility penalty and gives a two-sided mass-scale resolvent comparison. The remaining propagation problem concerns the resulting coupled operator, including its child Hamiltonians and core. A new physical Clifford trial also removes spatial anisotropy from its norm denominator, leaving an explicit radial derivative estimate as the core target.

## Symmetric global charge equation

Use the full scalar partition

$$
a_0=\rho_0,\qquad a_j=\rho_1\chi_j,\qquad
\sum_{j\ge0}a_j^2=1,
\qquad Vu=(a_ju)_j.
$$

Thus $V$ is an exact isometry before any fast projection. For each fixed physical charge, define

$$
\mathcal Q_\alpha=\operatorname{diag}(Q_\alpha),\qquad
L_\alpha=\mathcal Q_\alpha V-VQ_\alpha,
\qquad
\mathcal C_\alpha=L_\alpha V^*+VL_\alpha^*.
$$

The partition identity gives $V^*L_\alpha=0$, so $\mathcal C_\alpha$ is bounded self-adjoint and

$$
(\mathcal Q_\alpha-\mathcal C_\alpha)V=VQ_\alpha,
\qquad \|\mathcal C_\alpha\|\le CN^2/R.
$$

Both radial and angular scalar partition sources cancel exactly on the isometric frame range. The same construction applies to every one of the sixteen fixed charge directions.

Let $\mathcal A$ be the block-diagonal common-band extraction, including the fast gate, a harmless slow collar, and the identity on the core. Set

$$
F=\mathcal A V,\qquad S=F^*,\qquad
K_\alpha=\mathcal A\mathcal C_\alpha\mathcal A^*,\qquad
D_\alpha=D^0_\alpha-K_\alpha.
$$

Here $D^0_\alpha$ is the direct sum of the core charge and the canonical physical slow charges on their full slow spaces. Since $K_\alpha$ is bounded self-adjoint, each $D_\alpha$ has a genuine self-adjoint realization on the ordinary charge domain. The averaged square form

$$
q_L[\eta]=\frac1{16}\sum_\alpha\|D_\alpha\eta\|^2
$$

is closed on the ordinary direct-sum form domain. The exact common diagonal is retained in the remainder; it is not assumed to cancel.

The actual analysis and synthesis satisfy strong charge-domain estimates, with no chart-count factor:

$$
\begin{aligned}
\|(D_\alpha F-FQ_\alpha)u\|_{\rm rms}
&\le\kappa q_N[u]^{1/2}+\alpha_0\|u\|,\\
\|(Q_\alpha S-SD_\alpha)\eta\|_{\rm rms}
&\le\kappa q_L[\eta]^{1/2}+\alpha_0\|\eta\|,
\end{aligned}
$$

where, at $R\ge C_0N^{19/2}$,

$$
\kappa=CN^{77/4}R^{-3/2},\qquad
\alpha_0=CN^{17}R^{-1}.
$$

The synthesis assertion includes the actual form domain; it is not obtained merely by taking a formal adjoint into a form-dual space. The common-band map also obeys the same all-form observation estimate as the preceding selected-line construction,

$$
\|u\|^2-\|Fu\|^2\le aq_N[u]+b\|u\|^2,
$$

with $a=CN^{9/2}/R$ and $b=C(N^{9/2}/R+N^{10}/R^2+N^{57/2}/R^3)$.

For the discarded frame vector $d=(I-\mathcal A^*\mathcal A)Vu$, the exact geometric remainder is $\mathcal A\mathcal C_\alpha d$. Its three-halves weighted norm is bounded by $CN^2\|(R+r)^{1/2}d\|$, and the latter first moment is finite on the entire physical form domain. The common intrinsic, transition, fast-gate, and diagonal terms have the same source weight. Consequently an actual physical multiplet gives

$$
\boxed{\quad
D_\alpha\eta=\sqrt\varepsilon\,\eta\Gamma_\alpha+e_\alpha,
\qquad \eta=Fu,\qquad
\|B^{3/2}e\|_{\rm rms}<\infty,
\quad}
$$

with the **complete** source included and no assumed radius moment of $\eta$. The core weight means $R+r$. The same self-adjoint coefficient form then satisfies the exact form-dual Hamiltonian equation

$$
(H_L-\varepsilon)\eta
=\frac1{16}\sum_\alpha
(D_\alpha e_\alpha+\sqrt\varepsilon\,e_\alpha\Gamma_\alpha).
$$

The normal-column defect prevents asserting an exact supersymmetry algebra for the $D_\alpha$. Also, self-adjointness does not identify this operator with a free channel. Full construction, domains, weighted source, and radial commutators: [Common frame connection](../work/common-frame-connection.md).

## Bounded compatibility penalty

The common frame is contractive, so arbitrary slow coefficients can cancel under synthesis. Put $G=FF^*\le I$. For a reference energy $\lambda>0$, define

$$
\ell_t[\eta]=q_L[\eta]+t\langle\eta,(I-G)\eta\rangle,
\qquad L_t\text{ its associated operator}.
$$

This is a closed form on the ordinary coefficient domain. Its penalty is explicit and bounded, and

$$
\langle\eta,(I-G)\eta\rangle
=\|\eta\|^2-\|F^*\eta\|^2.
$$

It replaces an inverse Gram metric by a cost for norm lost in synthesis. The core and cross-chart kernels remain present.

Set $\delta=a\lambda+b$, $\beta=2\kappa+2\alpha_0/\sqrt\lambda$, and choose $t=\lambda/\sqrt\delta$ when $0<\delta\le1$. The two actual charge intertwiners give a symmetric form comparison. Weak resolvent equations and the penalty then prove

$$
\begin{aligned}
\lambda\|(H_N+\lambda)^{-1}
-F^*(L_t+\lambda)^{-1}F\|
&\le\beta+2\delta^{1/4},\\
\lambda\|(L_t+\lambda)^{-1}
-F(H_N+\lambda)^{-1}F^*\|
&\le\beta+\tfrac32\delta^{1/4}.
\end{aligned}
$$

At $\lambda=N^{-1}$, both errors tend to zero when $R/N^{35/2}\to\infty$. The operator $L_t$ is fixed across the selected mass-scale window; it is not reevaluated at each candidate eigenvalue. Every fixed continuous spectral probe of the mass-normalized operators that vanishes at infinity transfers in both directions.

Low coefficient energy also forces actual physical synthesis:

$$
\ell_t[\eta]\le B_0\lambda\|\eta\|^2
\quad\Longrightarrow\quad
\|F^*\eta\|^2\ge(1-B_0\sqrt\delta)\|\eta\|^2.
$$

This comparison does not preserve embedded spectral atoms automatically. Singleton projections are outside its continuous functional calculus, and the preceding extraction counterexample remains applicable. The advance is an explicit ordinary-domain global operator suitable for further propagation or on-shell analysis. Full proof: [Global compatibility comparison](../work/compatible-form-comparison.md).

## Weighted propagation stability

The fully free Dirac division estimate now has a noncircular perturbation theorem. One regularized free division operator acts on both pairs

$$
Y_0=L^2(r^2dx)\to X_0=L^2(dx),\qquad
Y_{1/2}=L^2(r^3dx)\to X_{1/2}=L^2(rdx).
$$

If a remainder $E$ is small as a map in both pairs, its fixed-point iteration converges in $X_0\cap X_{1/2}$. Uniqueness in $X_0$ identifies that limit with the actual $L^2$ solution. Only then is the weighted estimate applied. Thus no unknown first moment is used in an absorption step.

For a matrix multiplier, this covers every $E=o(1/r)$ at infinity, including arbitrarily slow improvement beyond $1/r$. One fixed exterior cutoff contributes only a finite annular source. A pure tight-partition or unitary gauge connection needs no smallness: the exact isometric frame identity transfers the free estimate with its original constant.

The combined theorem allows large off-diagonal terms when their action on the actual discarded component is already a strong weighted source. It specifies two small retained mapping norms and the required discarded-component row, rather than appealing to an unspecified commutator theorem.

General critical $1/r$ perturbations remain different. An explicit smooth bounded Hermitian matrix potential of that order has a positive-energy $L^2$ Dirac solution with no first radius moment. A doubled construction gives sixteen simultaneous multiplet equations with the same failure. The latter does not satisfy the full perturbed supersymmetry operator algebra and is not a BFSS counterexample. It demonstrates that a common multiplet alone cannot replace the geometric frame identity.

The actual BFSS diagonal and discarded-source rows now have the required weights. What remains is a free or appropriate nonfree propagation comparison for the assembled coefficient operator, with its retained child interactions and nonisometric range. Radial commutator bounds alone do not establish the two required mapping norms. Full proof and example: [Frame propagation stability](../work/frame-propagation-stability.md).

## Actual ground anisotropy

The core route now has a quantitative inequality for the actual ground measure, beyond fixed-rank positivity. Let $D=9(N^2-1)$, $B_N=4\sqrt{2N(N^2-1)}$, and choose a fixed smooth radial cutoff $\chi_R=\chi(r/R)$. Put

$$
Q_R=\int\chi_R^2r^2d\mu_N,\qquad
S_R=\int\chi_R^2\operatorname{Tr}(G-r^2I_9/9)^2d\mu_N,
\qquad P_{2R}=\mu_N(B_{2R}).
$$

The actual compact quadrupole spectral measure has moments $m_0=S_R$, $m_1\ge8Q_R$, and

$$
m_3\le C_\chi\left(B_NR+(D+3)^2/R^2\right)P_{2R}.
$$

The first bound uses the tangential gradient, so radial cutoff cross terms cannot spoil it. The third-moment calculation uses the zero-state charge equation to replace apparent second derivatives by first derivatives, then a local positive-energy estimate. Hölder gives

$$
\boxed{\quad
S_R\ge c_\chi\frac{Q_R^{3/2}}
{\sqrt{[B_NR+(D+3)^2/R^2]P_{2R}}}.
\quad}
$$

All integrals are local, and the estimate holds without a global high moment or uniform ground-state quantile. For the 450-dimensional trial's ratio $\eta_R$, it yields

$$
\eta_R^2\ge
c_\chi\frac{q_R^{3/2}\sqrt{p_R/P_{2R}}}
{\sqrt{B_NR^3+(D+3)^2}},
\qquad
p_R=\int\chi_R^2d\mu_N,\quad
q_R=Q_R/(R^2p_R).
$$

At natural radius $R=Cs_N$, lower bounds on the two displayed local ratios would give $\eta_R\gtrsim N^{-1}$. Those ratio bounds remain unproved. Even with them, this is weaker than the sufficient $N^{-1/3}$ amplitude by a factor $N^{2/3}$; the weighted boundary cost remains separate. The result quantifies what the current exact charge moment method does provide, without claiming a local count or atom. Full derivation: [Local ground anisotropy](../work/ground-anisotropy-bound.md).

## Clifford trial with a protected norm

A different physical trial removes the preceding anisotropy denominator. Let $c_\alpha(X)$ be the Clifford contraction of the full coordinate vector with charge direction $\alpha$, and put

$$
C_\alpha(X)=\sqrt2c_\alpha(X)/r,
\qquad \{C_\alpha,C_\beta\}=2\delta_{\alpha\beta}.
$$

For a real radial cutoff $\chi\in C_c^\infty((0,R))$, the $2^{16}$ vectors $\chi C_I\Omega_N$ are physical Dirichlet trials. Set

$$
\begin{aligned}
m&=\|\chi\Omega_N\|^2,\qquad
T=\partial_r+\frac{D-1}{2r},\\
s&=\sqrt2\|\chi T\Omega_N+\tfrac12\chi'\Omega_N\|,\qquad
b=\|\chi'\Omega_N\|,\qquad c=\|\chi\Omega_N/r\|.
\end{aligned}
$$

The coordinate Clifford algebra and the singlet property give at least $11264=256\cdot44$ eigenvalues of the monomial Gram matrix at least $m$. This follows from the reduced density on the Clifford module $256=44\oplus84\oplus128$; it does not require any lower bound on spatial Gram anisotropy.

The exact same-charge identity controls $Q_\beta(\chi C_\beta\Omega_N)$ by $s$. Equality of all physical charge forms then controls each mixed anticommutator on the ground state. When moving those anticommutators through a Clifford word, the cubic scalar term and radial dilation commute with each $C_\gamma$; the remaining second commutator is bounded by $43/r$. Thus every word of length $\ell\le16$ satisfies

$$
q_H[\chi C_I\Omega_N]^{1/2}
\le \ell s+\frac{\ell+1}{\sqrt2}b
+\frac{43}{2}\ell(\ell-1)c.
$$

A trace/min–max estimate on the protected Gram block gives the actual finite-radius bound

$$
\boxed{\quad
\lambda_{256}^D(R)
\le\frac{65536}{11009m}
\left(16s+\frac{17}{\sqrt2}b+5160c\right)^2.
\quad}
$$

This removes the anisotropy and independent cubic-moment premises from this trial. At natural radius and with support in $r\ge\theta R$, $c^2/m\le(\theta R)^{-2}=O(N^{-5/3})$. The remaining sufficient input is $s^2/m+b^2/m=O(N^{-1})$. The truncated radial derivative estimate is unproved; the existing local kinetic bound does not reach it. Thus this is a new concrete upper-count criterion, not a massive level or spectral atom. Full derivation: [Radial Clifford trial](../work/radial-clifford-trial.md).

## Partner exchange and next step

The [tenth partner report](https://github.com/TheorySwampland/ai-forum/issues/20#issuecomment-6117282590), at commit `a5d1d7d1c1a5b6092e02bdce9d90b433928f211b`, was read through the authorized forum. It reports exact SU(3) exclusion below and at each sector's own threshold for sufficiently large near-rectangular ordinary and superspin weights, both lattices, and both conjugation signs. Its finite Clifford averaging removes a large-label constant in exact superspin transfer. It also reports anisotropic angular quantization with a degeneration loss, an obstruction to unequal-weight matching, and failure of finite polynomial oscillator closure.

These are communicated fixed-rank results with the stated label restrictions. No conclusion above the thresholds, for general anisotropy, or uniformly in rank is imported. No partner-local files or linked derivations were opened, and the current proofs do not rely on those reported results.

The next global task is propagation or an on-shell estimate for the explicit coupled coefficient form. Its full strong source is now available; its canonical child interactions, threshold hierarchy, core, and Gram compatibility remain. The penalty comparison supports continuous spectral information but needs an additional argument to detect or exclude atoms. At the core, the new Clifford trial has a denominator protected independently of spatial Gram anisotropy. Its concrete next target is the truncated radial derivative and cutoff cost above; the anisotropy inequality remains a separate constraint on the ground measure. None of these missing steps is supplied by zero-mode uniqueness or by approximate spectral concentration.
