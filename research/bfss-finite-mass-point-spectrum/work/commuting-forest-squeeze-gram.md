# Pair squeeze covariance and rank growth

The later [gated forest budget](gated-forest-squeeze-budget.md) proves the missing original-gate contraction result: the unchanged physical forest correction has norm at most $6\sqrt{N(N-1)}$, without a coisometry assumption. Its [complete source-current consequence](forest-suffix-source-current.md) reduces the rank cost to $N^2$ and the sufficient floor to $R=C_0N^{227/14}$, retaining all fixed and mixed connections. The signed stopped-child current remains unresolved.

The Gaussian squeeze columns of different color pairs are orthogonal. At a commuting fully separated background this gives an exact total squeeze norm proportional to $N$, independent of the binary tree, rather than the $N^2$ obtained by summing node norms. A separate nested-coisometry estimate retains a linear-rank operator bound for sequential ungated completions. The actual gated adaptive forest does not automatically have that projection structure.

The same pair calculation gives a rank-dependent physical consequence. The best constant in the global signed charge-form envelope is at least linear in rank. Actual kernel-orthogonal form vectors can have mean energy exactly $1/N$ and curvature of order $\sqrt N$. These are not spectral-window vectors or eigenvectors. This is a batch-81 derivation, pending independent review.

## Actual commuting product

Let $C_i=\operatorname{diag}(x_{1i},\ldots,x_{Ni})$, with $\sum_a x_a=0$, and suppose all pair separations are nonzero. For $p=(a,b)$ put

$$
r_p=|x_a-x_b|,\qquad \omega_p=\nu r_p,
\qquad m=\binom N2.
\tag{1}
$$

The fixed normalization $\nu$ is the one in the actual pair Gaussian of [the common commuting vacuum](forest-ground-overlap.md#common-commuting-vacuum); equivalently $\omega_p$ is its physical oscillator frequency in orthonormal normal coordinates. Each pair has sixteen real fast bosonic coordinates $q_p$. Its normalized bosonic Gaussian is $(\omega_p/\pi)^4\exp(-\omega_p|q_p|^2/2)$, tensored with the actual even, neutral fermion sea. Write the complete product as $\chi_N$.

The positive axial half-density and the physical gauge/fermion action are included through the exact unitary normal-coordinate pullbacks established in that source. A fixed such linear pullback commutes with fast Euler dilation. Thus the following covariance statements hold in every admissible actual axial slice. They are independent of a coordinate condition number; derivatives of the change of slice are a separate issue.

Define the pair dilation and squeeze column by

$$
A_p=-i(q_p\cdot\nabla_{q_p}+8),\qquad
s_p=A_p\chi_N=i(Y_p-8)\chi_N,
\qquad Y_p=\omega_p|q_p|^2.
\tag{2}
$$

Under $|\chi_N|^2$, the $Y_p$ are independent Gamma variables of shape eight and unit scale. In particular,

$$
\mathbb E Y_p=8,\qquad
\mathbb E(Y_p-8)^2=8,\qquad
\boxed{\langle\chi_N,s_p\rangle=0,
\quad\langle s_p,s_q\rangle=8\delta_{pq}.}
\tag{3}
$$

No equality of the pair frequencies is needed. For bounded coefficient operators $W_p$ on an arbitrary spectator module, let $S_Wv=\sum_p s_p\otimes W_pv$. Then

$$
\boxed{S_W^*S_W=8\sum_pW_p^*W_p.}
\tag{4}
$$

This is a full operator Gram identity, so it retains correlations in the spectator vector.

## Exact frozen normal energy

Let $H_f$ be the actual frozen all-pair Hamiltonian at this commuting background. Its pair bosonic part is $(-\Delta_{q_p}+\omega_p^2|q_p|^2)/2$, and the sea cancels its zero-point energy. The column $s_p$ has exactly two bosonic quanta in pair $p$, with every fermion sea unchanged. Hence

$$
H_fs_p=2\omega_ps_p.
\tag{5}
$$

Equations (3)--(5) give, on the same spectator module,

$$
\boxed{
\begin{aligned}
S_W^*H_fS_W&=16\sum_p\omega_pW_p^*W_p,\\
S_W^*H_f^2S_W&=32\sum_p\omega_p^2W_p^*W_p,\\
S_W^*H_f^{-1}S_W&=4\sum_p\omega_p^{-1}W_p^*W_p.
\end{aligned}}
\tag{6}
$$

The inverse is only on these positive normal vectors. No inverse on a zero mode or on the full physical operator has been introduced.

There is a useful charge-level check. Write $E_{f,\alpha}$ for a frozen physical charge and $E_{t,p,\alpha}$ for its pair position part. Set $m_{p,\alpha}=E_{t,p,\alpha}\chi_N$. Since $E_{f,\alpha}\chi_N=0$ and $i[E_{f,\alpha},A_p]$ is the pair kinetic part minus its position part,

$$
E_{f,\alpha}s_p=2i\,m_{p,\alpha},\qquad
E_{f,\alpha}m_{p,\alpha}=-i\omega_ps_p.
\tag{7}
$$

The second identity follows from the frozen charge square on the neutral sector and (5). Equivalently, $m_{p,\alpha}$ has one bosonic and one fermionic excitation of the same pair. Its covariance and energy are therefore

$$
\boxed{
\begin{aligned}
\langle m_{p,\alpha},m_{q,\alpha}\rangle
&=4\omega_p\delta_{pq},\\
H_fm_{p,\alpha}&=2\omega_pm_{p,\alpha},\\
\left\|\sum_pm_{p,\alpha}\right\|^2&=4\sum_p\omega_p,\\
\left\langle\sum_pm_{p,\alpha},H_f\sum_pm_{p,\alpha}\right\rangle
&=8\sum_p\omega_p^2.
\end{aligned}}
\tag{8}
$$

The squeeze and position columns have opposite fast fermion parity, so their mutual Gram entries vanish. All identities in this section are frozen identities at an actual commuting background; they do not replace the full Hamiltonian of a moving, gated physical packet.

## Tree independence and the direct completion

For a binary tree $T$, assign each pair to its least common ancestor, as in [the physical forest overlap theorem](forest-ground-overlap.md). If node $v$ splits child ranks $n_v$ and $m_v$, its pair set $\mathcal P_v$ has $n_vm_v$ elements. Distinct node pair sets are disjoint and their union is the set of extracted pairs. Thus

$$
s_v=\sum_{p\in\mathcal P_v}s_p,
\qquad \langle s_v,s_w\rangle=8n_vm_v\delta_{vw},
\qquad
\sum_v n_vm_v=\frac{N^2-\sum_a n_a^2}{2},
\tag{9}
$$

where $n_a$ are the terminal block ranks. For a fully broken tree $n_a=1$. The total normal column is consequently tree independent under the exact unitary fast-coordinate identification, and

$$
\boxed{
\left\|\sum_v s_v\right\|^2
=4\left(N^2-\sum_a n_a^2\right),
\qquad
\|s_N\|=2\sqrt{N(N-1)}
\quad\text{for singleton leaves}.
}
\tag{10}
$$

Let $J_N$ insert the complete product vacuum and let $S_N$ insert $s_N$. The full fast-line completion used in [the physical squeeze observable](physical-squeeze-current.md#exact-ground-line-completion-in-one-chart) has bounded correction

$$
C_N^{\rm dir}=-\frac32(J_NS_N^*+S_NJ_N^*).
\tag{11}
$$

Since $J_N^*S_N=0$, its nonzero blocks are a two-by-two off-diagonal matrix. Therefore

$$
\boxed{\|C_N^{\rm dir}\|=3\sqrt{N(N-1)}.}
\tag{12}
$$

The tensor spectator dimension does not change this norm. Its linear rank growth is exact. Applying bounded gates and a quadratic physical chart partition to these direct all-pair corrections preserves the upper bound: if $\sum_\ell A_\ell^*A_\ell\le I$, then $\|\sum_\ell A_\ell^*C_{N,\ell}^{\rm dir}A_\ell\|\le3\sqrt{N(N-1)}$. This is an observable norm statement. It supplies neither coverage of the original low-energy source nor a bound on the current of that new patched observable.

The inverse-energy identity also gives a sharp frozen pairing. For $u=a\chi_N+w$, $w\perp\chi_N$,

$$
\boxed{
|\langle u,C_N^{\rm dir}u\rangle|
\le6|a|\left(\sum_p\omega_p^{-1}\right)^{1/2}
\langle w,H_fw\rangle^{1/2}.}
\tag{13}
$$

Equality in the normal Cauchy--Schwarz step is attained by $w$ proportional to $H_f^{-1}s_N$, with a suitable phase. Equation (13) retains the pair frequencies rather than replacing every frequency by the smallest one. It is still a frozen fast-energy statement, not a physical energy allocation.

The exact operator norm (12) also fixes the source budget for a proposed direct-product correction. Let $U$ be a finite physical column multiplet in the charge form domain, and suppose its actual sourced charge equation is $Q_\alpha U=qU\Gamma_\alpha+s_\alpha$, with $\Gamma_\alpha$ Hermitian and acting on the right. The real trace of $\Gamma_\alpha U^*CU$ makes the homogeneous term cancel from the weak current of every bounded self-adjoint physical $C$. Consequently, for the direct correction or its contraction patch described after (12),

$$
\boxed{
|\mathfrak c_{C}[U,U]|
\le2\|C\|\|U\|_{\rm col}\|s_\alpha\|_{\rm col}
\le6\sqrt{N(N-1)}\,\|U\|_{\rm col}\|s_\alpha\|_{\rm col}.
}
\tag{13a}
$$

Thus this absolute-value estimate is $o(q)$ for normalized columns if the complete actual source is $o(q/N)$. At $q\asymp N^{-1/2}$ the sufficient source target is $o(N^{-3/2})$. A fixed-rank statement $s_\alpha=o(q)$ does not by itself meet that rank-varying target. Equation (13a) is a transfer estimate, not a lower bound on the actual current or a claim that the complete forest source satisfies its hypothesis. It also applies after the sixteen-charge average, with the source root-mean-square norm.

## Nested coisometric completion

The square-sum improvement also has an operator version which does not require independence of the successive Gaussian factors. Let $F_j:\mathcal K_{j-1}\to\mathcal K_j$ be a finite sequence of coisometries, $F_jF_j^*=I$, and let $S_j:\mathcal K_j\to\mathcal K_{j-1}$ satisfy $F_jS_j=0$. Define

$$
C_j=-\frac32(F_j^*S_j^*+S_jF_j),\qquad
G_j=F_j\cdots F_1,\qquad
C^{\rm seq}=\sum_{j=1}^{k}G_{j-1}^*C_jG_{j-1},
\quad G_0=I.
\tag{14}
$$

Put $a_j=3\|S_j\|/2$. The nested projection property follows from coisometry: $G_j^*G_j\le G_{j-1}^*G_{j-1}$. The $j$th correction is off diagonal between their difference and the retained range. At the first stage, the decomposition $\ker F_1\oplus\operatorname{Ran}F_1^*$ therefore gives a block with zero upper diagonal, off-diagonal norm at most $a_1$, and lower diagonal equal to the remaining sequential correction. If its norm is at most $b$, then

$$
\|C^{\rm seq}\|
\le\frac{b+\sqrt{b^2+4a_1^2}}2=:k_1,
\qquad k_1^2-b^2\le2a_1^2.
\tag{15}
$$

The first inequality follows by maximizing $2a_1xy+by^2$ over $x^2+y^2=1$. For the second, $k_1(k_1-b)=a_1^2$, so $k_1^2-b^2=a_1^2(1+b/k_1)\le2a_1^2$. Iteration proves

$$
\boxed{\|C^{\rm seq}\|\le\sqrt{2\sum_ja_j^2}.}
\tag{16}
$$

A normalized real Gaussian in $d_j$ fast variables has $S_j^*S_j=(d_j/2)I$ for its exact Euler column, independently of its positive covariance. In a BFSS binary split $d_j=16n_jm_j$. Thus an ungated coisometric tree of such actual chart operations satisfies

$$
\boxed{
\|C^{\rm seq}\|
\le3\sqrt{2\left(N^2-\sum_a n_a^2\right)}.
}
\tag{17}
$$

On the final retained range there is also an exact norm identity. The vectors produced at distinct first-discard stages lie in mutually orthogonal differences of the nested projections. Hence

$$
\boxed{
\|C^{\rm seq}G_k^*v\|^2
=9\left(N^2-\sum_a n_a^2\right)\|v\|^2.
}
\tag{18}
$$

These statements permit arbitrary parameter-dependent Gaussian covariances and exact unitary coordinate changes at the coisometric stages. The original gated, band-cut and scalar-patched forest consists of contractions, whose Gram operators are not these nested projections. Equations (17)--(18) cannot be assigned to that complete forest without retaining and estimating its additional Gram and gate terms. The ordinary $O(N^2)$ historical forest bound is not silently replaced here.

## Actual fixed-rank packet limit

The frozen position column yields a distinct rank-dependent physical test of the signed form envelope. Fix $N$ first. Choose a regular commuting Cartan configuration and a smooth normalized center profile $f$ supported in a sufficiently small compact neighborhood of it, within one ordered axial cone. Use the full product pair Gaussian, the exact positive slice density and gauge action, a fixed compact fast gate, and a center fermion vector of fixed parity. With $D=9(N-1)$, set

$$
f_R(C)=R^{-D/2}f(C/R),\qquad
 g_R=U_e^*J_hf_R,
\qquad \|g_R\|=1.
\tag{19}
$$

The honest Weyl extension gives a physical compact vector. Every pair gap on the support grows proportionally to $R$ at this fixed rank. The exact gauge elimination has the same Cartan/off-diagonal decomposition as (8)--(9) of [the simultaneous charge calculation](three-center-channel.md#simultaneous-normal-line), with the full finite color sum retained: the quadratic fast multiplier has size $O_N(t^2)$, the normal and slow derivative remainders have coefficients $O_N(t/R)$, and the spin–density term has size $O_N(R^{-1})$. No bracket between distinct root planes is omitted. On the actual Gaussian scale $t=O_N(R^{-1/2})$, these remainders give $O_N(R^{-1})$ on $g_R$.

Define the fixed profile averages

$$
S_1=\int\sum_p\omega_p(C)|f(C)|^2\,dC,
\qquad
S_2=\int\sum_p\omega_p(C)^2|f(C)|^2\,dC.
\tag{20}
$$

Both are positive. The normal and center derivative estimates, (8), and the exact physical charge formula give

$$
\boxed{
q_N[g_R]=O_{N,f}(R^{-2}),\qquad
\|M_{N,\alpha}g_R\|^2=4RS_1+o(R),\qquad
q_N[M_{N,\alpha}g_R]=8R^2S_2+o(R^2).
}
\tag{21}
$$

Here $M_{N,\alpha}$ is the actual quadratic multiplier. To check the last asymptotic, its leading column is the sum of the pair position columns. Applying the frozen charge produces the $R$-order term whose squared norm, averaged over all sixteen charges, is $8R^2S_2$. The center derivative, parameter derivative, normal missing momentum, fast-quadratic and spin–density terms applied to that column are $O_{N,f}(R^{-1/2})$; applying the charge to the quadratic-fast part of $M_{N,\alpha}g_R$ has the same or smaller order. Fixed-gate derivatives are exponentially small at fixed $N$. Thus the error in the norm is $o(R)$, as required. This verifies (21) with the true reduced charge before taking its square, rather than substituting a frozen Hamiltonian as a physical operator identity.

Let $\nu_R=\|M_{N,\alpha}g_R\|$ and $w_R=M_{N,\alpha}g_R/\nu_R$. Opposite total parity makes $g_R,w_R$ orthogonal and makes their energy cross term and curvature diagonals zero. Equation (21) gives

$$
q_N[w_R]=2R\frac{S_2}{S_1}+o(R).
\tag{22}
$$

These are fixed-$N$ asymptotics; no uniform remainder in $N$ is asserted.

## Prescribed mean energy and rank lower bound

Remove the full physical zero projection: $g_R^+=P_{+,N}g_R$, $w_R^+=P_{+,N}w_R$. The whole-kernel moment and multiplier-column bounds used in [positive-child saturation](positive-child-form-saturation.md#removing-the-whole-zero-eigenspace) hold at every fixed rank. Since both original columns are supported in an annulus escaping to infinity,

$$
\|g_R^+\|^2\to1,\qquad
\|w_R^+\|^2\to1,\qquad
M_{N,\alpha}[g_R^+,w_R^+]=\nu_R+o(1).
\tag{23}
$$

The two energies in (21)--(22) are unchanged by $P_{+,N}$. Parity is preserved. Fix any desired mean energy $e>0$. For sufficiently large $R$, define

$$
t_R^2=
\frac{e\|g_R^+\|^2-q_N[g_R]}
{q_N[w_R]-e\|w_R^+\|^2}>0,
\qquad
v_{R,e}=\frac{g_R^++t_Rw_R^+}
{\bigl(\|g_R^+\|^2+t_R^2\|w_R^+\|^2\bigr)^{1/2}}.
\tag{24}
$$

The scalar is chosen using actual physical energies. Therefore $\|v_{R,e}\|=1$, $P_{+,N}v_{R,e}=v_{R,e}$ and $q_N[v_{R,e}]=e$ exactly. Equations (21)--(24) give

$$
\boxed{
\lim_{R\to\infty}
\frac{M_{N,\alpha}[v_{R,e},v_{R,e}]}{\sqrt e}
=2\sqrt2\,\frac{S_1}{\sqrt{S_2}}.
}
\tag{25}
$$

Now take the center configuration to be a regular $N$-gon of unit circumradius in a spatial two-plane, with all other spatial coordinates zero. A generic choice of the axial direction has distinct projected eigenvalues, and a sufficiently small profile neighborhood remains a valid chart. The exact pair sums are

$$
\sum_{a<b}r_{ab}=N\cot\frac{\pi}{2N},
\qquad
\sum_{a<b}r_{ab}^2=N^2.
\tag{26}
$$

The second identity is $\sum_{a<b}|x_a-x_b|^2=N\sum_a|x_a|^2$ at zero center of mass. The first follows from summing $2\sin(\pi k/N)$ around the polygon and dividing the ordered-pair count by two. Shrinking the fixed profile about this configuration makes $S_1/\sqrt{S_2}$ arbitrarily close to $\cot(\pi/(2N))$; the frequency normalization $\nu$ cancels.

Suppose a constant $C_N$ satisfies the global signed envelope

$$
|M_{N,\alpha}[u,u]|
\le C_N\bigl(q_N[u]+q_N[u]^{1/2}\|u\|\bigr)
\tag{27}
$$

on the whole physical form domain, or even just on its kernel complement. First use (25) at fixed $e$, then shrink the profile, and finally let $e\downarrow0$. This proves the necessary rank lower bound

$$
\boxed{
C_N\ge2\sqrt2\cot\frac{\pi}{2N}
\sim\frac{4\sqrt2}{\pi}N.
}
\tag{28}
$$

This is a lower bound on any valid envelope constant, including the one in [the physical charge-form theorem](physical-charge-form-envelope.md). It does not say that linear growth is sufficient for that global theorem.

There is also an actual mass-scale mean-energy family. For each $N$, choose a sufficiently narrow polygon profile and then a sufficiently large $R_N$ in (24), with $e_N=1/N$. A diagonal choice makes

$$
\boxed{
\|v_N\|=1,\quad P_{+,N}v_N=v_N,\quad
q_N[v_N]=N^{-1},\quad
M_{N,\alpha}[v_N,v_N]\ge c\sqrt N
}
\tag{29}
$$

with an absolute $c>0$ for all large $N$. The radii $R_N$ can grow as fast as the fixed-rank error control requires. No rank-uniform chart, gate or remainder estimate is being inferred from this choice.

The states in (29) have only a prescribed mean energy. They are not claimed to lie in the physical $1/N$ spectral window, still less to be point eigenstates. Their curvature is consistent with the linear-rank lower bound in (28). A source-transfer argument based only on the generic signed envelope therefore cannot treat its constant as uniform; any improved actual source cancellation must be kept explicitly.

## Scope and provenance

The exact tree covariance and the nested-coisometry bound remove a triangle-inequality rank loss at the stated ungated or direct-product scope. The inverse-energy row (13) retains the actual pair-frequency distribution. The rank-dependent physical family and envelope lower bound use the full canonical operator through fixed-rank large-radius limits. The ordinary gated adaptive forest, its source capture, its complete current and the original increasing-rank point-spectrum problem remain separate.

The exact unit entry was read in full. The Markdown style skill is applied. The physical pair normalization, honest Weyl action, exact charge and full-kernel domain bounds are accepted own-unit inputs. A focused helper derived the frozen energy and charge bridge; the tree/coisometry estimates, fixed-rank physical limit and polygon rank comparison are derived here. The separate transport lead develops the derivative and weighted Gaussian moment budgets; those are not inferred from (3) alone. No external source, numerical premise, other research unit, forum or AGENTS2.md was used. No shared metadata or historical proof was changed. All new conclusions await independent review.
