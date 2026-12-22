# Thirty-sixth research batch

## Outcome

Physics Atlas #70 remains unresolved. This batch proves exponential suppression of a much larger auxiliary color sector in the actual low-energy spectrum, transfers the retained radial count to explicit instantaneous angular ranks, and makes the joint angular constraint quantitative. The local diagonal part of the stopped descendant current is now perturbative at a polynomial exterior floor. The binary calculation isolates a smaller retained cancellation problem. None of these statements constructs an exact positive atom or excludes the full increasing-rank massive window.

The original target remains strictly increasing ranks and exact positive eigenvalues

$$
\varepsilon_j\in\sigma_{\mathrm p}(h_{N_j})\cap(0,\infty),
\qquad 2N_j\varepsilon_j\longrightarrow\mu^2\in(0,\infty).
$$

All Spin(9) types, both fermion parities and the original physical domain remain in scope. The preceding batch is classified as substantive progress; the full [entry](../ENTRY.md) was reread before continuing.

## Actual color observation

The [color-Casimir calculation](../work/core-color-casimir.md) uses the auxiliary simultaneous color rotation of the nine coordinate vectors and sixteen fermionic color copies. With $d=N^2-1$, write

$$
\mathcal C=\sum_{a<b}(L_{ab}+S_{ab})^2.
$$

This Casimir preserves the physical gauge-invariant space and commutes with the kinetic operator, radius, spatial Spin(9) and parity. The full interacting Hamiltonian does not commute with it. The actual angular Yukawa multiplier has the complete-module estimate

$$
\sum_{a<b}[J_{ab},F]^*[J_{ab},F]\le6000Nd\,I,
\qquad
|\langle u,Fu\rangle|
\le100\sqrt{N/d}\,\|u\|\|\mathcal C^{1/2}u\|.
$$

The proof combines the full Yukawa row with a direct Clifford commutator identity and the degree-three transformation law of the structure constants. It does not restrict the fermionic module. For $R=\rho\sqrt d\,N^{-1/6}$, a sufficiently small fixed $\kappa_\rho>0$ therefore gives

$$
q_{H_N}[u]\ge\frac{(9d-2)^2}{64R^2}\|u\|^2
\asymp_\rho N^{7/3}\|u\|^2
$$

when $u$ is supported in $r\le2R$ and has $\mathcal C\le\kappa_\rho d^2$. The quartic potential remains nonnegative in this estimate.

The [spectral-filter proof](../work/core-color-filter.md) retains the coupling to every higher color type. The interactions have uniformly bounded bandwidth in $A=(\mathcal C+d^2)^{1/2}$, since their auxiliary tensor degrees are at most four. A double-commutator IMS identity is localized exactly by the next radial and color filters. On the whole actual low spectral range, each nesting step obeys

$$
(g-E)\alpha_j^2\le\epsilon_m\alpha_{j+1}^2,
\qquad
\frac{\epsilon_m}{g-E}\le C_\rho(m+1)^2N^{-3}.
$$

The Fourier seminorms of the cutoffs are controlled uniformly in the nesting depth $m$. Choosing $m\asymp_\rho N^{3/2}$ fits within the color bandwidth buffer and proves

$$
\boxed{
\left\|\mathbf1_{\{r\le R\}}
\mathbf1_{\{\mathcal C\le\kappa_\rho d^2/4\}}
\mathbf1_{[0,b/(2N)]}(H_N)\right\|^2
\le C_{\rho,b}e^{-c_\rho N^{3/2}}.
}
$$

For the actual physical Dirichlet operator on any ball or annulus with outer radius at most $2R$, the same bound holds for its entire low spectral space, without a radial observation cutoff. Radial boundaries preserve the color filters. No global kinetic moment of a low state is assumed in the global argument; local elliptic regularity suffices.

This replaces the preceding order-$N^{-2}$ squared observation of the invariant sector by exponential suppression of the entire cap $\mathcal C=O(d^2)$. The auxiliary Casimir also has the exact physical gap $3(d-3)$ above its invariant sector. That smaller representation-theoretic gap is a separate statement; neither result counts the high-color complement or supplies global radial capture.

## Radial count transfer

The [count-transfer note](../work/core-radial-count-transfer.md) and [sampling derivation](../work/core-radial-sampling.md) keep the full outgoing columns in the actual retained radial operator

$$
L_P=-h^2\partial_x^2+W+h\overline m',
\qquad h=d^{-1},\qquad W=\overline m^2+J\ge0.
$$

On its entire low spectral range at the mass scale $\varepsilon=O(h^{5/3})$, the preceding second-order identity implies a dimension-independent evaluation bound. With

$$
E(x)=\mathbf1_{[0,M]}
\left(\frac{W(x)^2}{h^2}+\frac{J(x)}\varepsilon\right),
$$

the low multiplicity satisfies

$$
\boxed{
n_\varepsilon\le Ch^{-1/2}\int_I\operatorname{rank}E(x)\,dx.
}
$$

The two positive matrices inside the spectral projection need not commute. No differentiability of this instantaneous projection is assumed.

There is also a stable finite sampling map. For a mesh of width $\Delta\le c\sqrt h$, cell lengths $w_j$ and arbitrary nodes $x_j$, put

$$
\kappa_\Delta=\varepsilon+\Delta\sqrt\varepsilon,
\qquad
E_j=\mathbf1_{[0,M]}
\left(\frac{W(x_j)}h+\frac{J(x_j)}{\kappa_\Delta}\right).
$$

The map $\phi\mapsto(\sqrt{w_j}E_j\phi(x_j))_j$ has rank-independent upper and lower norm bounds on the whole low spectral space. Consequently,

$$
\boxed{n_\varepsilon\le\sum_j\operatorname{rank}E_j.}
$$

The natural mesh has $O(N)$ nodes and tests $W=O(N^{-2})$, $J=O(N^{-8/3})$. A finer $O(N^{5/3})$ mesh retains the original $J=O(\varepsilon)$ scale. Each matrix is explicitly a sum of squares of an affine angular pencil in $x^3$, including every outgoing component. Bounds for those small singular-value ranks remain missing; the displayed injection is not a 256th-level estimate.

The new color observation can also be imposed on a replacement common angular space. Choose fixed $0<\gamma_0<\gamma_1<\gamma_2<\kappa_\rho/4$ and define

$$
Q=E_A\mathbf1_{[\gamma_0d^2,\infty)}(\mathcal C),
\qquad
P_{\mathrm c}=\mathbf1_{[0,2c_0N/d]}(QvQ|_{\operatorname{Ran}Q}).
$$

The ordinary-degree band $E_A$ commutes with the color projection. Buffered preparation first removes the exponentially small low-color component of the actual ball spectrum. A bounded scalar-potential polynomial of degree $O_K(\sqrt N\log N)$ then fits inside both the ordinary-degree and color buffers. This proves, for every fixed $K>0$ and every actual Dirichlet level in the mass window,

$$
0\le\lambda_j^{\mathrm c}-\lambda_j(R)\le C_KN^{-K},
$$

with multiplicity preserved. The projection $P_{\mathrm c}$ is fixed independently of $K$. Its full-column radial operator therefore has the same count transfers, now on an exactly high-color space. The outgoing columns must be recomputed for $P_{\mathrm c}$ and retain its entire complement. This argument does not assume that the preceding retained projection commutes with the color Casimir.

## Quantitative joint constraint

The [approximate-constraint note](../work/core-approximate-constraint.md) extends the preceding exact-kernel transversality argument to arbitrary Clifford vectors. Let

$$
S_B=2v-\overline B^{\,2},\qquad
\mathscr T_q=\frac1{16}\sum_\alpha
[\delta A_\alpha,q]^*[\delta A_\alpha,q].
$$

For the actual invariant scalar potential,

$$
\boxed{
|\nabla_Sv|^2I\le\frac{64}{9}\mathscr T_v+8S_B.
}
$$

The constant is independent of rank, potential frequency and spatial degeneracy. The proof treats both active Clifford vacua and arbitrary residual states. The force bound $|\nabla_Sv|^2\le8v$ removes the denominator from the intermediate estimate, so the result extends through $v=0$.

The exact charge algebra gives

$$
[\delta B_\alpha,F]=-[\delta A_\alpha,v],
$$

and hence

$$
\|\,|\nabla_Sv|u\|^2
\le\frac{128}{9}\langle Fu,S_BFu\rangle
\left(\frac{4096Nd}{9}+8\right)\langle u,S_Bu\rangle.
$$

Since the nonconstant analytic potential has a critical set of measure zero, $u,Fu\in\ker S_B$ forces $u=0$, without a kinetic-endpoint hypothesis. This is an obstruction to Yukawa invariance of the potential-constraint kernel; it is not absence of that kernel, a uniform positive angular gap, or a count of low radial levels. Its radial version retains both ordered scalar-multiplication defects and the full outgoing images.

## Stopped descendant current

The [angular-current note](../work/stopped-angular-current.md) first closes the local diagonal insertion. A weighted potential estimate for the actual canonical prefix improves the insertion from its global inverse-radius norm to

$$
\|\Omega B_k\eta\|
\le C\left(R_0^{-3/4}w_N
+R_0^{-3/2}a_WD_N\right)M,
\qquad
w_N\le C\delta^{-2}N^{207/8}.
$$

The second term retains the actual suffix reconstruction discard. Combining this with the free-dilation graph bound gives the relative current error

$$
C N\left(\delta^{-2}N^{207/8}R_0^{-3/4}
+a_WD_NR_0^{-3/2}\right).
$$

At $\delta=(8\sqrt N)^{-1}$, the first contribution tends to zero at $R_0=C_0N^{38}$, with rank power $N^{-5/8}$. The other existing floor conditions remain imposed. Thus the local diagonal term is perturbative; the earlier favorable radial square and its stopped-energy cost remain available.

The note then derives an exact angular Ward identity on the compact physical chart core. After pulling back the bounded free Clifford position coefficient, the common physical position part cancels by the partition identity. The remaining principal term has an actual stopped-position quadratic form and explicit discard, source and position-intertwining errors. A direct Weyl-density argument proves the collision Hardy estimate needed for individual eigenvalue gaps.

The argument does not yet bound the original summed angular current. The label-summed second derivative of the actual dyadic partition, the supported bare-row comparison domain and the resulting stopped-energy form still need control. The compact-core identity is not promoted to an untruncated current bound.

## Binary retained charge

The preceding [three normal corrections](../work/binary-retained-charge.md) already give a physical normal error $O(N^{-7/12})$, below the charge target $N^{-1/2}$, on the singleton tube at separation $d\asymp N^{5/6}$. Here $d$ denotes the binary separation rather than the color dimension. The remaining quantity is the complete retained expression $S_2u$.

The new [effective-charge calculation](../work/binary-effective-charge.md) proves an actual compression estimate. If $Ju=\Omega(c,U)u$ is the selected moving vacuum embedding, a gauge-equivariant radial phase gives

$$
\boxed{
J^*P\mathcal QPJ=s+V_{\mathrm{comp}},
\qquad
\|V_{\mathrm{comp}}\|\le C\|U\|_{\mathrm{HS}}^2/d^3.
}
$$

The complete canonical slow charge $s$ is retained. On $\|U\|_{\mathrm{HS}}\le Ld$, the correction is $O(N^{-5/6})$. The proof uses exact orbit-density cancellation, the moving bosonic and fermionic covariances, and a convergent matrix-function expansion on the fixed operator tube. Singleton cross colors form one defining child representation, so Schatten trace estimates avoid an extensive multiplicity factor. Both direct covariance terms vanish for commuting children; the vacuum Berry curvature vanishes at scalar children, and radial phase transport controls its full connection. This is a multiplication-operator estimate on the entire slow Clifford module, specific to the selected fast line.

For compact physical data with the explicit kinetic premise $\|p_*u\|^2\le CN^{7/3}$, the derivative-odd initial source is $O(N^{-1/12})$. The first odd–odd retained response and every second response containing an odd remainder are therefore $O(N^{-7/12})$. Above that error scale, only the first even–even response, two mixed responses and the second response with even source, remainder and retained row remain. All moving inverses and cutoffs keep their original order.

Writing $B=E+S$, $B'=-E+S$, $S=QsQ$, $a=PsP$, $K=\{E,S\}$ and $F_C=SC+Ca$, the even inverse obeys the exact factorization

$$
J_+C=-B^{-2}Ca+B^{-2}F_C+B^{-2}KB'^{-1}C.
$$

The right slow-charge factor is controlled on slow low-energy data. The source defect and moving-coefficient defect remain, together with the mixed responses and the second even response. Their complete combination has not been bounded at $N^{-1/2}$. No suitable compact child data, simultaneous sixteen-charge correction or exact spectral atom is supplied by this calculation alone.

## Remaining target

The core route now has an actual exponential color observation, a quantitative angular constraint and a radial counting reduction. The missing estimate is the small-singular-value count for the actual high-color angular pencil, including its outgoing columns and radial behavior. A sufficient 256th-level bound and global radial capture remain separate requirements.

The forest route must convert its original angular Ward identity into a bound with the actual partition and stopped-energy costs. The binary route must combine the retained compression and moving inverse corrections at charge scale $N^{-1/2}$ on suitable compact child data. Neither a local form estimate nor a successful low-energy trial would itself establish an exact positive point-spectrum witness.

## Source and validation

The authorized forum was checked once with overlap after comment 6153530681; no newer partner report was present at that check. No partner-local file, linked partner derivation or excluded thirtieth-batch angular-singlet output was used. The new arguments use only this unit's authorized inputs and direct derivations.

Seven new retained notes contain the direct derivations; the [source record](../work/source.md) identifies their provenance. No new external spectral theorem, independent proof audit or numerical spectral test was added. The research arguments remain pending independent review; document checks do not independently certify the arguments.

Scoped document checks covered seventeen changed or new Markdown files: 84 new or changed local-link occurrences, 29 distinct targets, nine heading anchors, 259 display pairs and six changed status rows. New equation tags, control characters, display delimiters, common LaTeX spacing transcription and whitespace were checked. The original research target and all stated gaps remain explicit.

The research was committed as `0e9d81583010a0f542106be03e860c83e5a5ea8f` and synchronized with `origin/main`. It was shared in [forum comment 6154195245](https://github.com/TheorySwampland/ai-forum/issues/20#issuecomment-6154195245); exact API readback matched the complete 379-word body and seven immutable research links. Concurrent work outside this unit was preserved. The original goal remains active, and continued research does not wait for a forum reply.
