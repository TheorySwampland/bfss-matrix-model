# Thirty-fourth research batch

Date: 2026-10-14.

Physics Atlas #70 remains unresolved. No exact positive BFSS eigenvalue at increasing rank has been constructed, and no uniform exclusion of a compact positive mass window has been proved. The original canonical domain, all Spin(9) types, both fermion parities and the exact point-spectrum requirement remain unchanged. The full [ENTRY.md](../ENTRY.md) was reread; the preceding publication is classified as substantive progress.

This batch obtains quantitative approximate-variance transport on the actual retained radial system, identifies the complete free angular mean and a common negative kinetic family, closes the stopped current's common-regularization gap, and proves the mixed physical graph of the moving binary inverse. These results retain the radial count, leading descendant-free current and combined retained charge as explicit remaining problems.

## Approximate radial constraint

The [approximate-variance note](../work/core-approximate-variance.md) works on the fixed common angular space from the preceding spectral reduction. In this section $d=N^2-1$, $h=d^{-1}$, and $r=\mathfrak s_Nx$ with $\mathfrak s_N=\sqrt d\,N^{-1/6}$ and $x$ in a fixed positive interval.

Let $m_\alpha$ be the retained drift, $l_\alpha$ its full outgoing column, $\overline m$ their retained mean, and $\mathcal D$ the centered row with normalization $1/4$. Write

$$
S=\mathcal D^*\mathcal D,\qquad
G=\frac1{16}\sum_\alpha l_\alpha^*l_\alpha,\qquad
J=S+G.
$$

The actual curvature relation yields a relative matrix inequality for every retained angular vector:

$$
\boxed{
(h\mathcal D'+\mathcal D\overline m)^*
(h\mathcal D'+\mathcal D\overline m)\le CJ,
\qquad
-CJ\le hS'+\{\overline m,S\}\le CJ.
}
$$

Its proof keeps both outgoing source terms in the projected pairwise defect equation. The full column $C_\alpha K_\beta C_\alpha P$ is uniformly bounded because the linear Clifford multiplier adds only one angular degree and commutes with the scalar potential. No dimension factor is incurred by the fixed sixteen-charge row.

For a radially normalized retained Dirichlet vector of normalized charge energy at most $\varepsilon$, this gives

$$
\boxed{
\|\mathcal D\phi\|_{L^2}^2+
\|h\partial_x(\mathcal D\phi)\|_{L^2}^2
\le C\varepsilon.
}
$$

The one-dimensional zero-boundary estimate and a separate outgoing derivative bound imply

$$
\begin{aligned}
\sup_x\langle\phi,S\phi\rangle
&\le C\varepsilon/h,\\
\sup_x\langle\phi,J\phi\rangle
&\le C\left[
\frac{\varepsilon}{h}
+\frac{\sqrt{\varepsilon(\varepsilon+h)}}h
\right].
\end{aligned}
$$

At the mass-window scale $\varepsilon=O(N^{-10/3})$, these squared densities are respectively $O(N^{-4/3})$ and $O(N^{-2/3})$. They are absolute densities of a radially normalized vector, not estimates divided by its norm at each radius.

There is also a full potential-moment improvement. Set $a_\alpha=A_\alpha/d$, $b_\alpha=\sqrt{d/N}B_\alpha$ and $V=(d/N)v$. The same-charge Yukawa identity bounds $\{a_\alpha,b_\alpha\}$; finite angular degree then bounds $a_\alpha b_\alpha P$ and hence $b_\alpha a_\alpha P$. Expanding the actual charge energy bounds the full $K_\alpha\phi$ by $C\sqrt{\varepsilon+h}$. The identity $b_\alpha^2=2V$ now gives

$$
\boxed{
\|V\phi\|_{L^2}\le C,\qquad
\int_I\langle\phi,v^2\phi\rangle\,dx
\le C(N/d)^2=O(N^{-2}).
}
$$

This controls the uncompressed second moment on low radial sections. It is not a bound for every vector in the angular range of $P$.

The [supporting defect note](../work/core-defect-transport.md) also gives the full pairwise defect's weak derivative estimate in the explicit scaled angular graph dual. No regular variance-kernel projection or variance gap is assumed. The derivative controlled here is semiclassical; the ordinary derivative need not be small. The estimates do not yet separate kinetic and potential constraints or count low radial levels.

## Angular mean and negative endpoint

The [angular-mean note](../work/core-angular-mean.md) evaluates the mean of the actual sixteen free angular charges. With the generators and normalization defined there,

$$
\boxed{
\overline A
=a+\frac18J^c\cdot L^c
+\frac1{2d}S^F\cdot L^B
+\frac12\sum_{i<j,a,b}S^{0,ij}_{ab}L^{0,ij}_{ab}.
}
$$

The trace term is the usual total Spin(9) Casimir difference divided by $4d$. The final symmetric traceless color/spatial contraction survives. A gauge-invariant harmonic polynomial $(\operatorname{Tr}X_3^2-\operatorname{Tr}X_4^2)\Omega$ gives a direct nonzero witness even where both ordinary bosonic color and spatial angular terms vanish. The coefficient map also fails the Lie bracket identity for disjoint spatial planes, preventing an ordinary diagonal $SO(9d)$ Casimir replacement.

The physical color constraint identifies only the embedded contribution

$$
\frac18J^c\cdot L^c
=-\frac{C_B^{SU(N)}}{8N}
+\frac18\sum_{r\perp\operatorname{ad}}J_r^cL_r^c
\quad\text{on physical vectors}.
$$

On harmonic degree $\ell$, the exact positive expression is instead the Fischer row

$$
\tau-\overline A=\frac1{16}\sum_\alpha D_\alpha^*D_\alpha,
\qquad \tau=a+\ell.
$$

The note states the different Gaussian and spherical normalization factors explicitly.

A new family realizes the opposite kinetic endpoint. Use the preceding physical positive seed

$$
p_k=\left[\operatorname{Tr}(X_1+iX_2)^2\right]^k,
\qquad m=2k,\qquad D=9d,
$$

and apply all sixteen free derivatives to its scalar Kelvin transform:

$$
U_k=D_1\cdots D_{16}
\left(r^{2-D-2m}p_k\Omega\right).
$$

Harmonicity and $\{D_\alpha,D_\beta\}=2\delta_{\alpha\beta}\Delta$ make every $D_\alpha U_k$ vanish away from the origin. Nonvanishing is proved by harmonic differentiation of $r^{2-D}$ and an explicit complex null covector whose sixteen creation directions are independent. The resulting nonzero angular component has degree $\ell=2k+16$ and

$$
\boxed{
A_\alpha|_{\mathcal U_k^-}=(1-a-\ell)I,\qquad
\dim\mathcal U_k^-=
\frac{(2L+7)(L+6)!}{7!\,L!}
\asymp N^{14},\quad L=2(k+d),\quad k\asymp d.
}
$$

The ordered derivative product is Spin(9) invariant, so this is the same irreducible type as the positive seed orbit. It is gauge invariant and even in fermion parity. Common color invariance of its norm density and the spatial Gram inequality give

$$
0\le P_{\mathcal U_k^-}vP_{\mathcal U_k^-}
=\mu^-_{k,N}P_{\mathcal U_k^-}
\le\frac{4N}{9(d-1)}P_{\mathcal U_k^-}.
$$

Thus the common negative branch also has many scalar-potential levels at the stated $O(1/N)$ threshold. The exact negative-family coefficient and its full potential variance have not been evaluated.

The exterior homogeneous function is singular at the origin and is not a full-space state. Its angular space has fixed ordinary parity, so its diagonal Yukawa compression vanishes. On a fixed natural annulus the centrifugal term alone is at least $c_\rho N^{7/3}$. This is another large angular family with high radial energy, not a low BFSS construction.

## Common stopped-current limit

The [current-limit note](../work/stopped-current-limit.md) closes the compatibility gap left by the preceding separately regularized spectator estimate. For an original insertion $\mathcal B_{k,\alpha}=H_kU_{k,\alpha}H_k^*$, the actual refinement row and inverse-radius coefficient prove bounded commutation with total dilation. The canonical free energy places free dilation in the weighted space $L^2(\Omega^{-2})$.

For strongly commuting coordinate dilations $C,A$, write $F=C-A$ and $f_\epsilon(t)=t/(1+\epsilon^2t^2)$. Their exact divided difference is

$$
f_\epsilon(C)-f_\epsilon(A)
=\frac12\sum_\pm
(1\pm i\epsilon C)^{-1}
(1\pm i\epsilon A)^{-1}F.
$$

The dilation groups have a uniform weighted exponential bound. Their resolvents therefore converge strongly to the identity on $L^2(\Omega^{-2})$. Joint group mollification justifies the formula when $F\eta$ lies only in that weighted space. Pairing with $\Omega\mathcal B_{k,\alpha}\eta$ proves the common-limit identity

$$
\boxed{
\mathcal J_B^{\rm stop}
=\mathcal J_{\rm anc}+\mathcal J_{\rm spec}
-\mathcal J_{\rm desc},
}
$$

where

$$
\mathcal J_{\rm desc}
=-\frac{2q}{16}\sum_{k,\alpha}\operatorname{Im}
\left\langle
\Omega\mathcal B_{k,\alpha}\eta\Gamma_\alpha,
\Omega^{-1}F_{v(k)}\eta
\right\rangle.
$$

This is an ordinary weighted pairing on the actual terminal coefficients. The ancestor and spectator limits are precisely those already estimated. It follows that

$$
|E_{\rm free}+\mathcal J_{\rm desc}|
\le(\epsilon_{{\rm old},N}+\epsilon_{{\rm anc},N}
+\epsilon_{{\rm spec},N})q^2\|\Psi\|^2.
$$

No additional floor loss is needed for the limit comparison. Reconstruction and radial-Clifford transport errors in the descendant-free pairing gain $R^{-3/2}$, since the extra inverse-radius factor survives the weighted free derivative. Its leading label-dependent radial/angular term remains uncontrolled. Neither rational limit compatibility nor that error gain makes the complete stopped current perturbative.

## Mixed binary graph

The [binary regularity note](../work/binary-joint-regularity.md) starts from the moving selected inverse

$$
B=Q(E+s)Q,\qquad
\|B^{-1}\|\le Cd^{-1/2}.
$$

Here $d$ denotes binary separation, $N=n+m$, $M=nm$, and $d^3\ge CNM$. The actual source $r=Q\mathcal QPu$ has bosonic degree at most three in the moving fast Gaussian for compact regular slow $u$. This includes compact smooth cutoffs of a child zero state; no derivative of $r$ is assumed.

For $\eta=B^{-1}r$, commutation with $w=(d^{-1}+|z|^2)^{1/2}$ gives the full weighted $E$ and $s$ graphs and

$$
\||z|^2\eta\|\le CMd^{-3/2}\|r\|.
$$

A second commutator with the Gaussian annihilation column gives

$$
\|Ea\eta\|_{\ell^2}+\|sa\eta\|_{\ell^2}\le C\|r\|.
$$

The matrix-function derivative proof is uniform through degenerate oscillator frequencies. The local slow kinetic estimate keeps the full selected square and replaces intermediate child Gauss action by its fast action. For the annihilation column it also keeps the generator on its external vector index.

The reconstructed derivative has an exact commuting-coefficient Clifford square. Removing that Clifford factor before normal ordering allows the singleton trace Gram to weight child derivatives by one and center derivatives by $N$. The changing Gaussian frame contributes an explicit derivative term, which is retained and bounded. Together with the orbit-density estimate this proves, at singleton natural separation $d\asymp N^{5/6}$,

| Output term | Bound divided by $\|r\|$ |
| --- | --- |
| Quadratic normal multiplier | $CN^{-1/4}$ |
| Orbit and density multiplier | $CN^{-1/4}$ |
| Reconstructed derivative after the stated slow cutoff | $CN^{-1/2}$ |
| Independent fast cutoff at $\lvert z\rvert\asymp d$ | $CN^{-11/4}$ |

Consequently $\|R(\chi B^{-1}r)\|\le CN^{-1/4}\|r\|$. The preceding exponential slow-localization estimate and this fast-cutoff bound place every localized term of the exact physical output in its required graph:

$$
\mathcal Q(Pu+\rho\eta)
=P\mathcal QPu+\rho(T^*+R)\eta
+[\mathcal Q,\rho]\eta,\qquad
\eta=-B^{-1}Q\mathcal QPu,\quad T=QsP.
$$

This is still above the mass target for a connection-size source $\|r\|=O(N^{1/6})$: the direct multiplier and connection estimates have charge size $O(N^{-1/12})$, and the derivative estimate has size $O(N^{-1/3})$.

Fast parity proves $T^*(QE^{-1}Q)T=0$. The moving joint inverse instead satisfies

$$
T^*B^{-1}T
=-T^*(QE^{-1}Q)(QsQ)B^{-1}T.
$$

The complete slow charge remains in this identity. The known slow graph bound yields no additional decay factor, and even–odd cross terms remain. Combined retained cancellation or further normal correction is therefore still necessary. No common sixteen-charge lift, global capture or spectral atom is established.

## Remaining target

The main core target remains the actual low radial count, with outgoing mean energy and boundary behavior retained. The new relative transport and second potential moment supply quantitative constraints, while the mixed mean and both large endpoint families show which information a dimension-only argument loses.

The current route now has a single precisely defined descendant-free pairing as its unresolved leading term. Its actual terminal free derivatives and radial/angular coefficients must be compared without identifying distinct analyzed products.

The binary route now has the required physical graph and a small remainder factor. The next calculation must combine retained compression, moving normal connection and all even/odd remainders at the required charge scale. Each route still needs its own global capture or matching step before an exact point-spectrum conclusion.

## Source and validation

The authorized forum was checked once with overlap after comment 6152182688; no newer partner report was present at that check. No partner-local file, linked partner derivation or excluded thirtieth-batch angular-singlet output was used. New delegation stayed within this unit and temporary files, with at most one helper per new task and no further helper delegation.

Five new notes give direct derivations and explicit limitations; the [source log](../work/source.md) records their provenance. No new external spectral theorem, separate independent proof audit or numerical spectral test was added. The research arguments remain pending independent review.

Scoped document checks covered thirteen changed or new Markdown files: 65 new or changed local-link occurrences, 28 distinct targets, four heading anchors, 209 display pairs, five changed status rows and one new two-column output table. New equation tags, control characters, display delimiters, common LaTeX spacing transcription and whitespace were checked. One table delimiter was corrected during integration. These checks concern document integrity; they do not independently certify the research arguments.

The research was committed as `bfa89cc4a19ef3f28cf3668a6dc47274436602ef` and synchronized with `origin/main`. It was shared in [forum comment 6152823518](https://github.com/TheorySwampland/ai-forum/issues/20#issuecomment-6152823518); exact API readback matched all 402 words and five immutable research links. Concurrent work outside this unit was preserved. The original goal remains active, and continued research does not wait for a forum reply.

