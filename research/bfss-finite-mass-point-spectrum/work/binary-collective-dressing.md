# Collective binary dressing and its kinetic symbol

## Result

An approximate band controlled relative to the slow kinetic form remains possible. An exactly invariant coordinate-local finite-rank fast band is impossible, even with arbitrary Clifford matrix dressing: the reconstructed orbit kinetic term has a nonconstant quadratic fast-coordinate multiplier as its slow principal symbol. No nonzero finite-dimensional fast space can reduce that multiplier.

The useful quantitative result is an exact covariance formula for this symbol at a scalar binary axis. It controls its normal column by $N/d^3$ times the slow kinetic symbol, without a fast occupation restriction. For a singleton split, the child coefficient improves to $d^{-3}$, and the relative-center normal column is smaller than its diagonal metric correction by $1/\sqrt{N-1}$. An explicit momentum-dependent Gaussian resums the bosonic quadratic symbol; it is not a band of the complete interacting operator.

At singleton separation $d\asymp N^{5/6}$, the existing static-column Schur size is $O(N^{-7/6})$, below the target energy $N^{-1}$. However, the presently available separate child kinetic and curvature bounds give only $O(N^{-1/6})$. A joint cancellation using the child charge equations is still needed. None of the results below supplies that cancellation, an actual small interacting retained band, or an exact positive spectral atom.

This is a new thirty-first-batch calculation, pending independent review. The unit's [ENTRY.md](../ENTRY.md) was read in full. The matrix-obstruction helper derived the kinetic-symbol obstruction and covariance. The argument uses only the actual reconstructed kinetic identity from [Binary background band](binary-background-band.md), the existing [normal-column calculation](binary-vacuum-correction.md), and the [compact child form estimate](core-trial.md#internal-zero-state-cutoff-for-a-proper-block).

## Exact local-band obstruction

Write $N=n+m$, $M=nm$, and work in the ordered binary chart $z_e=0$. The exact density-flattened kinetic form is

$$
q_K[u]=\frac12\|p_bu\|^2+\frac12\|p_zu\|^2
+\frac12\|Ap_zu+Bp_{b_\perp}u-\mathcal J_bu\|^2.
\tag{1}
$$

Let $P(b)$ be a smooth finite-rank orthogonal projection on the fast Hilbert space, including its fermions and any retained central Clifford multiplicity. Assume the regularity needed to apply the physical differential expression to compact smooth band sections. The rank may depend arbitrarily on $N$; it is only required to be finite at each fixed rank. Put $Q=1-P$.

For a transverse mass-normalized relative-center coordinate $c_r$, $r\ne e$, multiplication by $e^{itc_r}$ preserves physical equivariance. Expanding (1), including its orbit term, gives exactly

$$
e^{-itc_r}He^{itc_r}=H+tL_r+\frac{t^2}{2}A_r,
\qquad
A_r(b,z)=1+\bigl|K_e^{-1}[z_r,T_{n,m}]\bigr|^2.
\tag{2}
$$

Here $L_r$ includes all lower-order derivative and orbit contributions. The interactions do not change the displayed $t^2$ coefficient. Since $P$ commutes with the scalar phase, invariance $QHP=0$ on every such section forces

$$
QA_rP=0.
\tag{3}
$$

Both $K_e$ and $\operatorname{ad}(T_{n,m})$ are invertible on the off-block color space. Thus $A_r-1$ is a positive definite quadratic form in $z_r$, independent of the other fast coordinates. Every level set of this polynomial has Lebesgue measure zero in the fast space. The same conclusion holds with the physical fiber measure and finite Clifford multiplicity.

If a nonzero finite-dimensional space were invariant under this real multiplier, its finite-dimensional Hermitian restriction would have an eigenvector. That vector would be supported on one of the measure-zero level sets, and hence would vanish in $L^2$. This contradicts (3). Therefore no nonzero finite-rank coordinate-local fast band is exactly invariant on an open physical binary patch for arbitrary slow sections.

More quantitatively, for each such nontrivial band there is a regular compact band section $u$ with $QA_rPu\ne0$, and

$$
\lim_{|t|\to\infty}t^{-2}
\bigl\|QH(e^{itc_r}Pu)\bigr\|
=\frac12\|QA_rPu\|>0.
\tag{4}
$$

Thus an absolute normal-residual bound with only zeroth- or first-order slow derivative norms cannot hold for all momenta. A bound relative to the second-order slow kinetic form is not excluded. In particular this does not contradict the [exact sea velocity estimate](binary-sea-connection.md): its sea projection leaves the entire bosonic fast space unrestricted and therefore commutes with the multiplier in (2).

## Exact principal-symbol covariance

At the scalar axis, $K_e=dJ_{\rm col}$ and $d=\sqrt{N/M}\,c_e$. Let $p=(p_r)_{r\ne e}$ be a transverse slow cotangent tuple, with each $p_r$ in the slow color algebra. On the complex cross space $\mathbb C^M$, let $\Delta_{p_r}$ denote its Hermitian cross action, including its relative-center component. Define

$$
S_p=\sum_{r\ne e}\Delta_{p_r}^{\,2},
\qquad
L_pz=\sum_{r\ne e}T_{p_r}z_r,
\qquad
a_p(z)=|p|^2+d^{-2}|L_pz|^2.
\tag{5}
$$

The harmless orthogonal $J_{\rm col}^{-1}$ has disappeared from the norm. The nonzero squared singular values of $L_p$ are the eigenvalues of the realification of $S_p$. In the scalar Gaussian, each real coordinate has covariance $(2d)^{-1}$. The standard real Gaussian quadratic-form contraction therefore gives the exact identities

$$
\boxed{
\mathbb E a_p=|p|^2+d^{-3}\operatorname{Tr}_{\mathbb C^M}S_p,
\qquad
\operatorname{Var}(a_p)=d^{-6}\operatorname{Tr}_{\mathbb C^M}S_p^2.
}
\tag{6}
$$

Explicitly, the real covariance formulas are $\mathbb E(z^TAz)=\operatorname{Tr}_{\mathbb R}A/(2d)$ and $\operatorname{Var}(z^TAz)=\operatorname{Tr}_{\mathbb R}A^2/(2d^2)$; realification doubles each complex trace. No central Clifford trace is taken.

Let $P_0$ be the full scalar principal vacuum projection, tensored with the identity on every central state, and $Q_0=1-P_0$. Then

$$
\boxed{
\|Q_0a_pP_0\|=d^{-3}\sqrt{\operatorname{Tr}S_p^2},
\qquad
\left\|H_0^{-1}Q_0\frac{a_p}{2}P_0\right\|
=\frac{\sqrt{\operatorname{Tr}S_p^2}}{4d^4}.
}
\tag{7}
$$

The second equality uses the Hamiltonian factor $1/2$ and the fact that the centered quadratic column has exactly two bosons, of energy $2d$. It is an inverse of $H_0$ on that column, not an inverse of the full physical complement.

Color orthogonality gives

$$
\operatorname{Tr}S_p
=m|p_n|^2+n|p_m|^2+N|p_c|^2.
\tag{8}
$$

Since $S_p\ge0$, its Hilbert--Schmidt norm is at most its trace. The off-diagonal principal block therefore obeys, on the entire fast Hilbert space,

$$
\left\|\frac12(Q_0a_pP_0+P_0a_pQ_0)\right\|
\le\frac{N}{2d^3}|p|^2.
\tag{9}
$$

Equation (9) is an all-momentum bound on this exact principal symbol, with arbitrary fast occupation in its input. Variable slow coefficients, derivatives of the band, the orbit spin, and the nonlinear interaction remain in lower symbol orders; (9) does not estimate them.

For $n=1$, $m=N-1$, the sharper formulas are

| Momentum | Diagonal correction $\mathbb E a_p-|p|^2$ | Normal norm $\|Q_0a_pP_0\|$ |
| --- | ---: | ---: |
| Pure relative center | $N|p_c|^2/d^3$ | $N|p_c|^2/(\sqrt{N-1}\,d^3)$ |
| Pure child | $|p_m|^2/d^3$ | $d^{-3}\sqrt{\operatorname{Tr}(\sum_rp_{m,r}^2)^2}\le |p_m|^2/d^3$ |

Thus the diagonal metric and its normal column have distinct rank dependences even on the simplest singleton channel.

## Momentum-dependent quadratic resummation

For comparison, retain the bosonic scalar-axis oscillator and the entire quadratic term $d^{-2}|L_pz|^2/2$. Its exact Gaussian precision is

$$
R_p=d\left(I+d^{-4}L_p^*L_p\right)^{1/2}.
\tag{10}
$$

All its bosonic frequencies are at least $d$. This is an exact nonperturbative resummation of the quadratic principal model. The omitted orbit spin, Yukawa mixing, slow differentiation, and quartic potential prevent identifying it with the physical interacting band.

For pure center momentum, put

$$
\sigma=\sqrt{1+\frac{N|p_c|^2}{Md^4}}.
\tag{11}
$$

Exactly $2M$ real modes acquire precision $d\sigma$; the other modes retain precision $d$. The normalized Gaussian $\Omega_p$ consequently satisfies

$$
|\langle\Omega_0,\Omega_p\rangle|^2
=\left(\frac{2\sqrt\sigma}{1+\sigma}\right)^{2M},
\qquad
\Delta E_B=Md(\sigma-1)\le\frac{N|p_c|^2}{2d^3}.
\tag{12}
$$

At fixed $N,d$, the small-$p_c$ normal distance is $N|p_c|^2/(4\sqrt M\,d^4)+o(|p_c|^2)$, agreeing with (7). Along any fixed nonzero center momentum direction, $\Omega_p\rightharpoonup0$ as $|p_c|\to\infty$: its $2M$ squeezed coordinates concentrate on a measure-zero linear subspace, and testing against bounded compact functions proves weak convergence. Hence every fixed finite-rank fast projection $P$ obeys

$$
\sup_{p_c}\|(1-P)\Omega_p\|=1.
\tag{13}
$$

This is an obstruction to uniform norm approximation of these quadratic-model vacua by a momentum-independent finite-rank space. It is not an obstruction to relative-form coercivity or to a momentum-dependent band of the full model.

## Singleton mass-scale comparison

For $M=N-1$ and $d\asymp N^{5/6}$,

$$
\frac N{d^3}\asymp N^{-3/2},
\qquad
\frac{NM}{d^3}\asymp N^{-1/2},
\qquad
\frac{N^2M}{d^5}\asymp N^{-7/6}.
\tag{14}
$$

The first two numbers place this channel inside the existing [absolute-width complement regime](binary-background-band.md#absolute-width-complement). The third is the bound for the already computed static normal-column Schur contribution. Its smallness does not bound the uncomputed remainder of the physical slow differential operator.

In particular, the established principal ground-energy defect is bounded by $C\delta_{N-1}^2/d^3$ on this split. The leading child velocity Gram has the same coefficient $d^{-3}$ multiplying child momentum squared. The compact child construction at radius $O(N^{5/6})$ only supplies

$$
K_{N-1}[u]+V_{N-1}[u]
\le q_{N-1}[u]+CN^{7/3}.
\tag{15}
$$

Even if its additional cutoff condition gives $q_{N-1}[u]=O(N^{-1})$, applying the separate estimates costs

$$
\frac{K_{N-1}[u]+V_{N-1}[u]}{d^3}
=O(N^{-1/6}),
\tag{16}
$$

which is too large for the target mass window. This is the size of the available upper bound, not a lower bound on the actual lift energy. It identifies the necessary improvement: retain and cancel the child kinetic, curvature, and Clifford terms jointly using the actual child charge equations, with all cutoff and orbit terms present. A radius bound or the favorable static exponent alone does not supply that joint estimate.

The new result controls the reconstructed quadratic normal symbol and specifies why a local exact band is the wrong target. The desired actual approximate band or singleton ground-compatible lift remains unresolved, as does Physics Atlas #70.
