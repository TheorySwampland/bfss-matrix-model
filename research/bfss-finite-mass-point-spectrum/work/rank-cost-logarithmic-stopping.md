# Rank cost of logarithmic cluster stopping

**Batch 86 update.** The [rank-two energy column](rank-two-curvature-energy-column.md#result) now closes the dimer spectral input. Its [original massive-band consequence](dimer-mass-current-column.md#original-massive-band) bounds all dimer-leaf currents by $O(N^{-1})$, including dimers alongside larger cores. The logarithmic source costs and signed high-rank capture gaps below remain unresolved.

## Result and scope

The qualitative fixed-rank induction has two quantitative costs that must be kept separate: the logarithmic source on an actual cluster product, and capture by the original child maps at the radii that this source estimate permits. This note improves the whole-product kernel constant, solves the source-length optimization exactly, and gives explicit original-gap configurations showing why a large parent radius does not by itself force small terminal ranks.

The positive improvement is an additive full-kernel moment bound. The source calculation then gives a concrete test, in terms of the actual Hardy and inverse-moment constants, for whether the existing majorant can certify a small current at $E\asymp1/N$. Failure of that test is a limitation of this estimate, not a lower bound on an actual BFSS current.

This is a batch-85 derivation, pending independent review. Its companion [bounded-child mass current](bounded-child-mass-current.md) gives the resulting quantitative spectral interface when a suitable small-child current is actually captured. Neither note assumes that capture or resolves the finite-mass point-spectrum question.

## Constants that remain physical

For a rank-$n$ physical child and its entire zero-kernel isometry $J_n$, retain

$$
\begin{gathered}
\|\langle y\rangle^{-1}P_{+,n}v\|
\le h_n\|H_n^{1/2}v\|,
\qquad A_{n,s}=\|\langle y\rangle^sJ_n\|,\\
\|B^{-s}\eta_{N,E}\|
\le D_{N,s}E^{s/2},
\qquad 1<s<7/2.
\end{gathered}
\tag{1}
$$

The last constant refers to the actual prefix under discussion and includes its established radius transfer. The [improved Hardy theorem](binary-improved-threshold-inverse.md) supplies these constants at fixed rank. Its exterior coefficient does not bound the compact part of the global reduced inverse uniformly in $n$. The [weighted Hardy statement](point-weighted-hardy-escape.md#result) explicitly gives no quantitative rank dependence. Likewise, finite whole-kernel moments do not give a rank bound on $A_{n,s}$. All three quantities in (1) remain visible below.

For a product $\pi$ with $p$ nontrivial children, put $X_a=\langle y_a\rangle$, $X_\pi^2=1+\sum_a|y_a|^2$, and $J_\pi=\bigotimes_aJ_{n_a}$. The ordered aggregate Hardy estimate remains $h_\pi\le(\sum_ah_{n_a}^2)^{1/2}$. Its whole-kernel moment has the stronger bound

$$
\boxed{
A_{\pi,s}:=\|X_\pi^sJ_\pi\|
\le\left[1+\sum_{a=1}^p
\left(A_{n_a,s}^{2/s}-1\right)\right]^{s/2},
\qquad s\ge1
}
\tag{2}
$$

whenever those moments are finite. If any child kernel is zero, $J_\pi=0$ and the joint-kernel contribution vanishes instead. Formula (2) replaces the product of all child moment constants in the earlier [aggregate source estimate](cluster-logarithmic-source.md).

To prove it, let $a_a=A_{n_a,s}^{2/s}$. For a normalized vector in that whole kernel and any scalar $c\ge0$, scalar $L^s$ Minkowski gives

$$
J_{n_a}^*(X_a^2+c)^sJ_{n_a}
\le(a_a+c)^sI
\tag{3}
$$

in quadratic-form order. Apply (3) pointwise in every other coordinate and compress one factor at a time. The first compression replaces $X_a^2$ by $a_a$, leaving a nonnegative shift $a_a-1$ in the remaining product radius. Iterating positive compressions proves (2), including entangled vectors in the tensor product of whole kernels. This argument does not use operator monotonicity of $t^s$.

At the frequently used exponent two this gives

$$
\boxed{
A_{\pi,1}A_{\pi,2}
\le\left(1+\sum_a(A_{n_a,1}^2-1)\right)^{1/2}
\left(1+\sum_a(A_{n_a,2}-1)\right).
}
\tag{4}
$$

For bounded child ranks, the kernel factor in (4) is at most a fixed constant times $p^{3/2}$, rather than exponential in $p$. The ordered spectator transfer $\|R^{-s}J_\pi^*B^s\|\le A_{\pi,s}$ is unchanged, so this improvement applies to the actual source with no projection-radius commutation.

## Rank-weighted source current

For a logarithmic operation $v$, let $\mathcal P_v=\sum_an_a(n_a-1)$ be the remaining rank potential, and let $e_v=\|H_{\pi_v}^{1/2}\eta_v\|^2$ be its actual internal product energy. The [exact suffix exchange](forest-suffix-source-current.md) gives the source-current contribution

$$
|I_{\log}|
\le12\sum_v\sqrt{\mathcal P_v}\,
\|\eta_{v+1}\|\,
\|r_{\log,v}\eta_v\|.
\tag{5}
$$

This retains the actual correlated source vector. It is not obtained by assigning an eigenvalue to a child. The aggregate source proof can keep $e_v$ rather than replacing it by the whole canonical energy:

$$
\|r_{\log,v}\eta_v\|
\le\frac{C_\varphi}{L_v}
\left[h_{\pi_v}\sqrt{e_v}
+K_{\pi_v,s}(\delta_ve^{-L_v})^{-s}
\|B^{-s}\eta_v\|\right],
\quad K_{\pi,s}=2A_{\pi,s-1}A_{\pi,s}.
\tag{6}
$$

The numerical profile constant absorbs the harmless factors in the exact cosine/sine symbol. The whole-kernel factor can use (2). The ordinary selector's exact connection and every other source in the current remain separate; (5)--(6) concern the new logarithmic source only.

Normalize by the parent charge $q=\sqrt E$. If justified actual budgets give $e_v\le M_vE$ and $\|\eta_{v+1}\|\le m_v\le1$, the positive-energy part of (5) is bounded by $q\sum_v a_v/L_v$, where

$$
a_v=12C_\varphi\sqrt{\mathcal P_v}\,m_vh_{\pi_v}\sqrt{M_v}.
\tag{7}
$$

For any fixed nonnegative $a_v$, Cauchy--Schwarz gives the exact unconstrained optimization

$$
\boxed{
\inf_{\sum_va_v/L_v\le\epsilon}\sum_vL_v
=\frac{(\sum_v\sqrt{a_v})^2}{\epsilon},
\qquad L_v>0.
}
\tag{8}
$$

Equality has $L_v$ proportional to $\sqrt{a_v}$. Requiring $L_v\ge1$ can only increase the optimum; entries $a_v=0$ need no source length. Thus a proof using a total available logarithmic range $D$ requires $(\sum_v\sqrt{a_v})^2\le\epsilon D$ even before the kernel terms are paid.

There is no available identity $\sum_ve_v\le E$ across successive ancestors. The same physical internal energy can remain in the continuing child at many stages. At a single simultaneous layer, disjoint-child energies can be summed by canonical positivity; transferring that fact to a sequence requires an actual energy-flow estimate with its source and scalar-localization defects. Formula (8) uses only budgets that have really been supplied.

As an illustrative benchmark, set $h_n=1$, $M_v=m_v=1$ and suppress the common numerical factor. In a comb of remaining ranks $n=N,N-1,\ldots,m+1$, $a_n=\sqrt{n(n-1)}$ and

$$
\frac{(\sum_{n=m+1}^N[n(n-1)]^{1/4})^2}{\epsilon}
\sim\frac{4N^3}{9\epsilon}
\qquad(m\text{ fixed}).
\tag{9}
$$

This is not a BFSS assertion that $h_n=1$. With the available aggregate bound, a balanced tree processed one child at a time has the same order in this benchmark: for $k$ comparable nontrivial leaves, $\mathcal P_k\asymp N^2/k$ and $h_{\pi_k}\asymp\sqrt k$, so $a_k\asymp N$ over a linear number of stages. Merely balancing the geometric tree does not turn the existing sequential source budget into a parallel-level estimate.

A specialization using only fixed-rank constants occurs on a row with $p$ dimers. The available aggregate estimate has

$$
\mathcal P=2p,
\qquad h_\pi\le\sqrt p\,h_2,
\qquad \sqrt{\mathcal P}\,h_\pi\le\sqrt2\,p\,h_2.
\tag{10}
$$

Thus the certified positive-source coefficient is linear in the dimer count when its actual normalized internal-energy budget remains of order one. A better internal-energy budget can be inserted directly in (7). Equation (10) is an upper-bound coefficient used by the proof, not a lower bound on the actual source.

## Kernel and logarithmic length compete

At one operation with fixed $\delta$, keep the entire kernel term in (6). Its normalized current majorant has the form

$$
f(L)=\frac{a+b e^{sL}}L,\qquad
b=12C_\varphi\sqrt{\mathcal P}\,m\,
K_{\pi,s}\delta^{-s}D_{N,s}E^{(s-1)/2}.
\tag{11}
$$

Assume $a,b>0$. Writing $W$ for the nonnegative Lambert function, differentiation gives the unconstrained optimum

$$
L_*^{\rm unc}=\frac{1+W(a/(e b))}{s},\qquad
f(L_*^{\rm unc})=\frac{sa}{W(a/(e b))}.
\tag{12}
$$

For the actual restriction $L\ge1$, the minimizing length is $\max\{1,L_*^{\rm unc}\}$. In the relevant small-target regime $0<\epsilon\le a$, feasibility of $f(L)\le\epsilon$ is exactly

$$
\boxed{
b\le\frac{\epsilon}{es}\exp(-sa/\epsilon).
}
\tag{13}
$$

Indeed the maximum of $(\epsilon L-a)e^{-sL}$ occurs at $L=a/\epsilon+1/s\ge1$. This criterion includes both the positive part and the whole-kernel tail in the same bound. Making $L$ large suppresses the first while enlarging the second.

Equivalently, this particular source estimate certifies the requested coefficient only at energies satisfying

$$
E\le
\left[
\frac{\epsilon\delta^s}
{12e s C_\varphi\sqrt{\mathcal P}\,mK_{\pi,s}D_{N,s}}
\right]^{2/(s-1)}
\exp\!\left[-\frac{2sa}{(s-1)\epsilon}\right].
\tag{14}
$$

This is an explicit certification condition with the actual constants, with all quantities other than the displayed energy factor held fixed or supplied as stated bounds on that energy window. It is not an upper bound on the spectrum or on a possible physical gap. At $E\asymp1/N$, it directly tests how the required $h_n$, whole-kernel moments, inverse-moment constants, internal energies and rank potential must combine. If $a$ is of order $N$ and $a/b$ grows at most polynomially, the best majorant is of order at least $N/\log N$, rather than tending to zero. That conditional conclusion must not be asserted without checking the constants in (11). If the joint kernel vanishes, $b=0$ and this particular competition disappears; the geometric length cost below remains.

## Geometric range

The actual coherent hierarchy has $\delta_{k+1}\le\gamma_N a_k$ and $a_k=\delta_ke^{-L_k}$. Therefore

$$
\log\frac1{a_\ell}
\ge\log\frac1{\delta_2}
+\sum_{k=2}^{\ell}L_k
+(\ell-2)\log\frac1{\gamma_N}.
\tag{15}
$$

The fixed-rank proof reaches the appropriate original exterior plateaux only above a radius proportional to an original floor divided by the smallest opening ratio. Thus a large value of the optimized sum in (8) becomes a large required radial range. The inequalities in (15) are independent of any kernel existence assumption. A new parallel or weighted hierarchy would need its own exact source and physical overlap construction; (15) describes the existing one.

There is also a direct obstruction to forcing bounded terminal ranks using total radius alone. Take a commuting block-scalar tuple

$$
X_1=\operatorname{diag}(pI_{N-1},q),\qquad
(N-1)p+q=0,\qquad X_2=\cdots=X_9=0.
\tag{16}
$$

Its parent radius can be arbitrarily large. Every nonzero original selected gap isolates the singleton, while the rank-$(N-1)$ child's internal radius is exactly zero. That child is in its original core. This is a statement about the actual cut geometry, not a physical eigenstate or a counterexample to spectral exclusion.

The same phenomenon persists without any repeated eigenvalue. Fix $Q\ge64N^{3/2}$ and $a>0$, set $y_0=0$ and $y_j=aQ^{j-1}$ for $1\le j<N$, and recenter the diagonal tuple. For the first $n$ values let $M_n=aQ^{n-2}$, mean $\mu_n$ and trace-metric radius $r_n$. Then

$$
r_n^2=r_{n-1}^2+\frac{n-1}{n}(M_n-\mu_{n-1})^2,
\qquad \frac{M_n}{2}\le r_n\le2M_n.
\tag{17}
$$

Every gap except the last is at most $M_n/Q$. With the original conservative selected-gap constant $\alpha_n=(16n^{3/2})^{-1}$,

$$
\text{inner gap}\le\frac{\alpha_n r_n}{2},
\qquad \text{last gap}\ge\frac{r_n}{4}.
\tag{18}
$$

Thus every active original cut isolates the last singleton. After recentering, its child is exactly the preceding prefix. All fast normals vanish and the original bands have their commuting values. Every actual nonzero scalar label follows the comb; a different scheduling rule cannot manufacture a balanced gap.

Let $R=r_N$ and let $\mathcal R_n$ be the original rank-$n$ radial floor, with exterior factor zero below $\mathcal R_n$ and core factor zero above $2\mathcal R_n$. Formula (17) gives

$$
\frac{R}{4Q^{N-n}}\le r_n\le\frac{4R}{Q^{N-n}}.
\tag{19}
$$

Consequently a necessary condition for a branch to reach ranks at most $m$ through nonzero original exterior factors, and a sufficient condition for all required operations to lie on their exterior plateaux, are respectively

$$
R>\frac14\max_{m<n\le N}\mathcal R_nQ^{N-n},
\qquad
R\ge8\max_{m<n\le N}\mathcal R_nQ^{N-n}.
\tag{20}
$$

For a common floor this is, within fixed factors, $\mathcal R Q^{N-m-1}$. At a polynomial ratio $R/\mathcal R$, only a bounded number of singleton removals occurs when $Q\ge64N^{3/2}$. Spectator-dependent original floors strengthen this stopping mechanism: a condition $\mathcal R(z)\ge\delta|z|$ stops a descendant once its radius-to-spectator ratio, of order $Q^{-d}$, is below $\delta$, independently of a common rescaling of the whole tuple.

## Actual core capture

Let $\mathfrak F_m$ be an original forest intended to retain only child ranks at most $m$, while keeping every actual high-rank core label. Let $P_{\rm good}$ select the final labels without a rank-$>m$ core and put $P_{\rm bad}=I-P_{\rm good}$. For a normalized actual input,

$$
\boxed{
1-\|P_{\rm good}\mathfrak F_m u\|^2
=\left(1-\|\mathfrak F_m u\|^2\right)
+\|P_{\rm bad}\mathfrak F_m u\|^2.
}
\tag{21}
$$

The first term is fast-extraction loss. The second is an independent high-rank core-capture defect. A union bound over actual opening events gives

$$
\|P_{\rm bad}\mathfrak F_m u\|^2
\le\sum_{v:\,n_v>m}\|C_{n_v}\eta_v\|^2,
\tag{22}
$$

where $C_{n_v}$ is the original core row on the actual incoming coefficient. Include the root term when $N>m$, even if the continuation forest is named only after the root. A rule that stops the whole history at its first high-rank core makes the corresponding first-hit sum exact. Normal-discard control alone gives no bound on (22).

For comparison, the best currently supplied full massive-band source/current floor is

$$
R=C_0N^{227/14},\qquad C_0\longrightarrow\infty:
\quad r_{
\rm canonical}=o(N^{-3/2}),\qquad
\mathcal E_{
\rm current}=o(N^{-1/2}).
\tag{23}
$$

This is [the actual suffix-source theorem](forest-suffix-source-current.md), which explicitly retains its high-rank cores. The [radial barrier](radial-barrier.md) controls the low-window mass only in a fixed fraction of $s_N=\sqrt{N^2-1}\,N^{-1/6}\asymp N^{5/6}$. It does not cover the much larger core radius in (23). Applying (1) directly gives only

$$
\|\mathbf1_{\{r\le R\}}P_N^+(E)\|
\le(1+R^2)^{s/2}D_{N,s}E^{s/2},
\tag{24}
$$

which supplies no useful capture at (23) without a new quantitative bound. The cascade (17)--(20) is a separate geometric reason that total exterior radius cannot replace all child-core estimates.

Even vanishing bad-label norm is only norm capture. To remove its signed curvature one must retain a quantitative form estimate. For an actual point coefficient with $q=\sqrt E$, bad norm $b_N$, bad canonical residual at most $r_N$, and a valid bad-product envelope constant $C_N^{\rm bad}$, the source and signed envelope give

$$
|M_{
\rm bad}[\eta\Gamma_\alpha,\eta]|
\le C_N^{\rm bad}
\left(qb_N^2+r_Nb_N+r_N^2+q^2b_N^2\right),
\tag{25}
$$

after a harmless fixed polarization constant. Thus $b_N\to0$ alone is not enough if the high-rank envelope constant is uncontrolled. An actual curvature-capture estimate, or sufficiently fast norm/energy capture with a controlled constant in (25), is needed by the companion mass-current criterion.

## Consequence

The new additive kernel bound removes an artificial product of whole-kernel moments. The exact length optimization identifies which rank-weighted internal-energy budget would make a short hierarchy possible, and the Lambert criterion includes the kernel price of that choice. The original-gap cascade and (21) separate high-rank core capture from fast-normal capture. These are quantitative interfaces for redesigning the mass-scale argument; they do not supply the missing BFSS energy/capture estimates.

The unit entry was reread in full for batch 85 and the Markdown style skill is applied. Focused derivations supplied the positive-compression moment bound, finite source optimization and exact trace-metric cascade. All examples are used only at their stated geometric or abstract-estimate scope. No other research unit, forum, AGENTS2.md, existing-file edit, shared metadata edit or commit is part of this note.
