# Canonical cluster entry and the actual label trace

## Result

The finite peeled cluster can be formed directly on the ordinary physical canonical coefficient of the original observation. At the critical radius it retains mass-order canonical energy, exact cluster support and a positive original Gram comparison. The external fast fermion representation has already been removed by the accepted outer canonical map. Thus the new internal canonical problem need not be entered through the reconstructed outer physical packet.

The actual continuous labels also admit a finite-rank trace estimate. Their pointwise coefficient maps are bounded, with a square-integrable operator-norm bound at fixed observation threshold. Consequently finite native output projections give a Hilbert--Schmidt observation of the original space. This uses the actual maps, rather than assigning finite dimension to a direct integral of finite-dimensional fibers.

These are sixty-first-batch direct derivations, pending independent review. They do not supply original annular probability, the internal differential reduction, a useful bulk count or an exact spectral atom.

## Actual canonical input

Fix the observation threshold $a>0$, its safe buffers and peeled-rank bound $K=K_a$. Use the inherited parameters and original mass scale

$$
h=(N^2-1)^{-1},\qquad s^2=(N^2-1)/N,\qquad
m=hN^{-4/3}\asymp h^{5/3},\qquad e\le\Lambda m.
\tag{1}
$$

Let $\Pi=\mathbf1_{[0,e]}(H)$ for the original global or full native physical Hamiltonian. The real scalar row $R$ includes the quadratic-radius observation and the selected-spinor refinement. Put

$$
A=R^*R,\qquad M=\|R\psi\|^2,\qquad
Q=q[R\psi],\qquad U=\|\psi\|^2,
\qquad \psi\in\operatorname{Ran}\Pi.
\tag{2}
$$

The accepted [actual canonical coefficient theorem](core-quadratic-pair-metric.md#common-physical-window) gives the bounded map

$$
(C_a\psi)_{t,g,k}=\xi_{t,g,k}
=\chi_{t,g,k}E_{k,N}J_{t,g,k}^*
\mathcal U_{t,g,k}(R\psi)_{t,g,k}.
\tag{3}
$$

Here $t$ is the quadratic spectral threshold, $g$ has normalized Spin$(9)$ Haar measure, and $1\le k\le K$. Rank is constant on each active gap component. The unitary coordinate, density and graph transformation $\mathcal U$, normalized fast column $J$, canonical projection $E$ and safe cutoff $\chi$ are the actual accepted factors. No new fast projection is substituted.

The output is in the direct integral of the ordinary physical canonical spaces for the peeled rank $k$, bulk rank $N-k$ and their relative center. The complete slow Clifford factor remains. The accepted leading charge estimate and norm capture imply

$$
\begin{gathered}
0\le C_a^*C_a\le A\le I,\qquad
\mathcal E:=q_s[C_a\psi]\le Q+C_a h^{41/24}U,\\
0\le M-\|C_a\psi\|^2
\le C_a(h^{-1}Q+s^{-1}M)+e_a(N)U,\\
Q\le C_{a,\Lambda}mU.
\end{gathered}
\tag{4}
$$

The first operator inequality holds before compression to $\Pi$, since every factor after the scalar row is a contraction. The last line is the whole-row spectral-input estimate. It does not replace $Q$ by $eM$ for an individual input. The error $e_a(N)$ is superpolynomially small at fixed $a$.

Each coefficient has safe compact support in a fixed slow radius ball. The full canonical form is

$$
q_s[\xi]=q_k^{h,s}[\xi]+q_{N-k}^{h,s}[\xi]
+q_{{\rm center}}^{h}[\xi],\qquad
q_k^{h,s},q_{N-k}^{h,s},q_{{\rm center}}^{h}\ge0.
\tag{5}
$$

This is already an ordinary physical decomposition, including for entangled coefficients. In particular no original $k(N-k)$ fast fermions act in its peeled Gauss equation. Such fermions would still act on the separately reconstructed outer physical packet; that packet is not the input in (3).

## Canonical peeled curvature moment

Write the peeled tuple as $A_i^{\rm peel}$, to distinguish it from the positive observation $A$. Set

$$
\kappa_k^2=\sum_{i<j}
\|[A_i^{\rm peel},A_j^{\rm peel}]\|_{\rm HS}^2.
\tag{6}
$$

For $k\le K$ the complete peeled Yukawa matrix has norm at most $C_K|A^{\rm peel}|$. The safe radius bound therefore gives, in the inherited canonical normalization,

$$
\frac{s^2}{2}\|\kappa_k\xi\|^2
\le q_k^{h,s}[\xi]+C_{a,K}hs\|\xi\|^2.
\tag{7}
$$

The nonnegative kinetic term was dropped in (7); all other factors are spectators. Combining (5) and (7), and integrating the original labels, proves

$$
\boxed{
\mathcal W_k:=\sum_k\int\|\kappa_k\xi_{t,g,k}\|^2\,dt\,dg
\le C_{a,K}\bigl(s^{-2}\mathcal E+(h/s)M\bigr).
}
\tag{8}
$$

At mass input this is $C_{a,K,\Lambda}(h/s)U$. The proof uses the positivity of the already established outer canonical children. It does not assume ordinary physical positivity for the smaller terminal children that have not yet been dynamically separated. For $k=1$, the internal curvature vanishes.

## Exact canonical cluster row

Use the actual finite-rank scalar construction of [the cluster geometry theorem](core-quadratic-cluster-geometry.md#finite-peeled-interface), now in the ordinary peeled canonical coordinates. For $0<r\le r_0$, take real curvature factors $c_r,b_r$ and scalar cluster functions $f_\tau$ such that

$$
\begin{gathered}
c_r^2+b_r^2=1,\qquad
\operatorname{supp}c_r\subset\{\kappa_k\le c_Kr^2\},\qquad
b_r^2\le C_Kr^{-4}\kappa_k^2,\\
|\nabla c_r|^2+|\nabla b_r|^2\le C_{a,K}r^{-8}\kappa_k^2,\\
\sum_\tau f_\tau^2=1,\qquad
\sum_\tau|\nabla f_\tau|^2\le C_Kr^{-2}
\quad\text{on the good collar}.
\end{gathered}
\tag{9}
$$

The fixed collar constant may be decreased to the one needed for the actual internal modified symbol; only the fixed constants change. The number of discrete cluster labels is bounded in terms of $K$. A normalized spatial Haar label may be included to preserve covariance. No matrix eigenvector is chosen inside a retained leaf.

Define

$$
\mathcal F_r\xi=(f_\tau c_r\xi)_\tau,
\qquad C_{a,r}=\mathcal F_r C_a,
\qquad \xi_{r,\tau}=f_\tau c_r\xi.
\tag{10}
$$

Every coefficient retains the outer safe compact support and ordinary rank-$k$ physical Gauss condition. On its active terminal split the exact geometry gives

$$
|X_j|\le C_Kr,\qquad |a_i-a_j|>r,
\qquad |Z_{\rm off}|\le C_K\kappa_k/r.
\tag{11}
$$

Equation (11) is a support statement in the actual canonical coefficient, with all leaf internal coordinates, centers and off-block variables retained. It is not yet an ordinary physical tensor product of terminal children.

Since the full scalar row $(b_r,(c_rf_\tau)_\tau)$ has square sum one, canonical scalar IMS is exact. Its kinetic coefficient is $h^2/2$. The mixed derivatives cancel by $\sum f_\tau\nabla f_\tau=0$. Thus

$$
\begin{aligned}
q_s[\mathcal F_r\xi]+q_s[b_r\xi]
=q_s[\xi]+\frac{h^2}{2}\int
\left(|\nabla c_r|^2+|\nabla b_r|^2
+c_r^2\sum_\tau|\nabla f_\tau|^2\right)|\xi|^2.
\end{aligned}
\tag{12}
$$

All terms are complete canonical forms, not selected kinetic pieces. The row is gauge invariant, so compact physical core approximation and the scalar product rule extend (12) to the actual form inputs (3). No boundary condition is imposed at internal eigenvalue crossings.

Equations (8)--(12), summed over the original labels, prove

$$
\boxed{
\begin{aligned}
0\le\|C_a\psi\|^2-\|C_{a,r}\psi\|^2
&\le C_{a,K}r^{-4}\bigl(s^{-2}\mathcal E+(h/s)M\bigr),\\
q_s[C_{a,r}\psi]
&\le\left(1+C_{a,K}\frac{h^2}{s^2r^8}\right)\mathcal E
+C_{a,K}\left(\frac{h^3}{sr^8}+\frac{h^2}{r^2}\right)M.
\end{aligned}
}
\tag{13}
$$

Nonnegativity allows the discarded form in (12) to be dropped. Its vanishing relative to mass is not asserted: the coefficient is form-low, and need not belong to an exact canonical mass spectral window. This is different from the original spectral-input argument used for the discarded physical branch in batch 60.

## Critical scale and original positive Gram

For $r=\delta h^{1/6}$ with fixed $\delta>0$, the additional curvature norm loss in (13) is $O_\delta(h^{7/12})U$. The curvature IMS term is $O_\delta(h^{23/12})U$, the relative coefficient in front of $\mathcal E$ is $O_\delta(h^{7/6})$, and the ordinary cluster IMS term is $O_\delta(m)$. Consequently

$$
\boxed{
\begin{gathered}
q_s[C_{a,r}\psi]\le Q+C_{a,K}\delta^{-2}mU
+C_{a,K,\delta}h^{41/24}U,\\
0\le\Pi(A-C_{a,r}^*C_{a,r})\Pi
\le C_{a,K,\delta,\Lambda}h^{1/4}\Pi.
\end{gathered}
}
\tag{14}
$$

Fixed exact normalization factors between $m$ and $h^{5/3}$ are absorbed in the constants. The original Gram defect follows by adding the two nonnegative contraction defects from (4) and (13). It is an operator inequality on the entire original mass window, not merely one normalized vector.

At $r=h^{7/48}$ the ordinary cluster IMS is $h^{41/24}$ and the curvature norm loss is $h^{2/3}$. Hence

$$
q_s[C_{a,r}\psi]\le Q+C_{a,K}h^{41/24}U,
\qquad
0\le\Pi(A-C_{a,r}^*C_{a,r})\Pi\le C_{a,K,\Lambda}h^{1/4}\Pi.
\tag{15}
$$

The exact child dilation and the critical radius conversion are those of [the child scaling theorem](core-quadratic-cluster-scaling.md). The present construction makes its outer canonical entry explicit. It still does not supply the internal native inverse, the terminal-child physical domains or their energy comparison.

If an original subspace $\mathcal V\subset\operatorname{Ran}\Pi$ satisfies $\langle\psi,A\psi\rangle\ge\eta\|\psi\|^2$, then (14) makes $C_{a,r}$ injective on it for sufficiently large $N$. The target Rayleigh quotient is bounded by $C_{a,K,\delta,\Lambda}m/(\eta-O(h^{1/4}))$. The observation hypothesis remains explicit.

## The actual pointwise label bound

The continuous-label issue has additional information here. The original [quadratic scalar frame](core-quadratic-block.md#quadratic-spectral-frame) uses

$$
t\in I_a=[a^2/1296,a^2/648],\qquad
|I_a|=a^2/1296,\qquad
f_t^2\le C a^{-2}.
\tag{16}
$$

Its other scalar factors are contractions. The [selected-spinor frame](core-quadratic-spinor-frame.md#uniform-frame-and-derivative-cost) has normalized Haar measure and a pointwise bound $f_g^2\le C_a$. Safe cutoffs, the physical canonical spectral projection, the normalized vacuum adjoint and the coordinate unitary in (3) have operator norm at most one. Restriction to one rank component is also a contraction. Thus the actual individual coefficient operator satisfies

$$
\|C_{t,g,k}\|_{\rm op}^2\le C_a a^{-2},
\qquad
\sum_{k=1}^{K}\int_{I_a}\int_{\operatorname{Spin}(9)}
\|C_{t,g,k}\|_{\rm op}^2\,dg\,dt\le C_a K.
\tag{17}
$$

The constant is independent of $N$ at fixed $a$. This statement is about the bounded physical coefficient operators already constructed in (3), including their coarea density. It is not point evaluation of an $L^2$ wavefunction on a configuration slice. The latter would not have the operator bound in (17).

For the finite cluster extension, each multiplier $f_\tau c_r$ has norm at most one. Its number of discrete labels is bounded by a constant $J_K$. The optional spatial Haar measure is normalized. Consequently

$$
\sum_k\int\sum_\tau
\|C_{a,r;t,g,k,\tau}\|_{\rm op}^2\,dt\,dg
\le C_a KJ_K.
\tag{18}
$$

No derivative in a label and no label sampling is used. The finite factor $J_K$ is retained; the pointwise scalar square sum is not substituted for a sum of operator norms.

## Finite output and original trace

Here is the precise trace statement. Let $C_\lambda:\mathcal H\to\mathcal K_\lambda$ be strongly measurable bounded operators and let $P_\lambda$ be measurable finite-rank orthogonal projections. If

$$
\mathfrak C=\int
\operatorname{rank}P_\lambda\,\|C_\lambda\|_{\rm op}^2\,d\mu(\lambda)<\infty,
\tag{19}
$$

then the actual projected analysis $\mathcal B\psi=(P_\lambda C_\lambda\psi)_\lambda$ is Hilbert--Schmidt and

$$
\boxed{
\operatorname{Tr}(\mathcal B^*\mathcal B)
=\int\|P_\lambda C_\lambda\|_{\rm HS}^2\,d\mu(\lambda)
\le\mathfrak C.
}
\tag{20}
$$

To prove it, sum $\|\mathcal B e_j\|^2$ over an orthonormal basis of the original space and use Tonelli's theorem. In each fiber, an orthonormal basis of $\operatorname{Ran}P_\lambda$ gives $\|P_\lambda C_\lambda\|_{\rm HS}^2\le\operatorname{rank}P_\lambda\|C_\lambda\|^2$. Monotone convergence proves both the Hilbert--Schmidt assertion and the identity. No assertion about the dimension of the direct integral is needed.

For a concrete application, enclose every safe canonical support by one fixed slow ball $B_B$. In the rank-$k$ canonical physical space let $H_{s,k}^D(B_B)$ be its full-Gauss nonnegative Dirichlet operator, and set

$$
P_{k,N}(T)=\mathbf1_{[0,Tm]}(H_{s,k}^D(B_B)),
\qquad n_{k,N}(T)=\operatorname{rank}P_{k,N}(T)<\infty.
\tag{21}
$$

The finite rank follows from the finite-dimensional fermion fiber, bounded polynomial matrix potential on the ball and compact embedding of the Dirichlet form domain. These are the actual inherited canonical parameters. The same ball contains every clustered coefficient, and zero extension gives its global physical form.

Apply (20) to $C_{a,r}$ and (21), with one copy of the native projection for each retained finite cluster label. Equations (17)--(18) imply

$$
\operatorname{Tr}(\mathcal B_{N,T}^*\mathcal B_{N,T})
\le C_a J_K\sum_{k=1}^{K}n_{k,N}(T).
\tag{22}
$$

The output spectral theorem, used on the compact canonical coefficients, gives

$$
\|(1-P)C_{a,r}\psi\|^2
\le\frac{q_s[C_{a,r}\psi]}{Tm}
\le\frac{E_{a,K,\delta,\Lambda}}T\|\psi\|^2,
\qquad \psi\in\operatorname{Ran}\Pi,
\tag{23}
$$

where $E_{a,K,\delta,\Lambda}$ is independent of sufficiently large $N$. Therefore, on any original subspace $\mathcal V$ with $A\ge\eta I$ in quadratic form,

$$
\|\mathcal B_{N,T}\psi\|^2
\ge\left(\eta-\epsilon_N-E_{a,K,\delta,\Lambda}/T\right)\|\psi\|^2,
\qquad \epsilon_N=C_{a,K,\delta,\Lambda}h^{1/4}.
\tag{24}
$$

Whenever the bracket is positive, (22) and an arbitrary finite orthonormal family in $\mathcal V$ prove

$$
\boxed{
\dim\mathcal V
\le\frac{C_aJ_K\sum_{k=1}^{K}n_{k,N}(T)}
{\eta-\epsilon_N-E_{a,K,\delta,\Lambda}/T}.
}
\tag{25}
$$

This bound applies to the original independent input directions. It does not count the related output labels as independent original states. The native canonical count still contains the interacting bulk and the full center motion; no useful increasing-rank bound is inferred from its finiteness.

The same proof applies after an actual internal coefficient map $D_\lambda$ if its pointwise operator bound, integrated form budget and original norm capture have been established. Its factor $\|D_\lambda\|^2$ must then be included in (19). Thus a genuine finite-child/bulk count can later be inserted without a separate regularity theorem in the continuous labels. Fiberwise count alone, without this bounded-analysis information, would still be insufficient.

## Remaining physical step

The canonical cluster entry is now an actual ordinary physical family with exact geometry, mass-order form energy and positive original Gram control. It supplies the input for the internal modified-charge construction. The same-batch [complete native response](core-quadratic-cluster-native.md) now proves the full differential complementary estimate, graph source and original physical reconstruction. Its compressed vacuum-bundle operator still needs an ordinary terminal-child connection and domain comparison. The present scalar entry does not supply that comparison.

The label trace closes one specific counting interface for the actual bounded coefficient maps. It gives no original observation lower bound and no independent estimate of the interacting bulk count. It also gives no original radial coverage or point-spectrum retention. All original spin types and both parities remain in the maps and their target counts.

## Source record

The exact own-unit ENTRY was read in full at the start of this batch. The accepted canonical coefficient map, its leading charge estimate and norm capture, the physical canonical block-form identity, the finite cluster scalar identities and the two actual scalar-label bounds were read at their stated interfaces. Their unchanged proofs were not independently re-audited. The new work is the direct canonical peeled moment, exact pre-reconstruction cluster assembly, original positive Gram comparison and actual bounded-label trace argument. No external source, numerical research calculation, other research unit, partner-local or partner-linked derivation, or excluded batch material was used.

## Finite bulk continuation

The [actual finite bulk-radius descent](core-bulk-radius-descent.md) now repeats this canonical entry through a genuine global smooth refresh. At fixed parameters it observes the original compact packet by low-quadratic-radius bulks, genuine finite kernels and free centers, retaining the original Gram. The remaining low-domain capacity and global spatial capture are not established.
