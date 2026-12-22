# Thirty-seventh research batch

## Outcome

Physics Atlas #70 remains unresolved. The new core result proves exponential suppression of regions with too little bosonic potential in the actual low spectrum and places the retained angular problem in a two-sided potential band. The mean drift also separates centered kinetic and potential matrix elements between low radial states. An explicit exponential family shows that high color and the common free branch still leave a large scalar upper-potential count, while its full interacting variance prevents it from being a low-state family.

The forest calculation resolves the original angular current's second-derivative and domain obligations, leaving a signed stopped-position form. The binary calculation combines the remaining responses into the complete physical square column with a controlled finite remainder. Its required square-column estimate is still missing.

The full [entry](../ENTRY.md) was reread, and the preceding batch is classified as substantive progress. The original question remains the existence of strictly increasing ranks and exact positive eigenvalues

$$
\varepsilon_j\in\sigma_{\mathrm p}(h_{N_j})\cap(0,\infty),
\qquad 2N_j\varepsilon_j\longrightarrow\mu^2\in(0,\infty).
$$

All physical Spin(9) types, both fermion parities and the original operator domain remain in scope. No local level, trial state or approximate state is substituted for an exact atom.

## Lower potential observation

The [constraint-propagation note](../work/core-constraint-propagation.md) uses $d=N^2-1$, natural radius $\mathfrak s_N=\sqrt d\,N^{-1/6}$ and

$$
\mathcal V(X)=r^4v(\omega),
\qquad z(X)=\frac{r^2\mathcal V(X)}{d^2}.
$$

For any fixed $0<\theta_0<\theta_1<81/8$ and $\rho,b>0$, it proves the actual whole-spectral estimate

$$
\boxed{
\left\|\mathbf1_{\{r\le\rho\mathfrak s_N\}}
\mathbf1_{\{z\le\theta_0\}}
\mathbf1_{[0,b/(2N)]}(H_N)\right\|
\le C e^{-c\sqrt{Nd}}.
}
$$

The constants may depend on the fixed parameters. The same bound holds for the entire low spectral space of the actual Dirichlet operator on a ball or annulus of outer radius at most $\rho\mathfrak s_N$, without the radial indicator.

The mechanism keeps the complete supercharge. On the support $z\le\theta_1$, its potential part has norm at most $d\sqrt{\theta_1}\|r^{-1}u\|$, while its free part has norm at least $(9d-2)\|r^{-1}u\|/\sqrt8$. The reverse triangle inequality therefore gives an order-$N^{7/3}$ form gap in the natural ball. The exact scalar force bound controls nested cutoff derivatives by

$$
|\nabla z|\le C_{\theta_1}(d^{-1/3}+R^2/d).
$$

Their ratio to the charge gap is $O((Nd)^{-1/2})$. Scalar IMS on the whole low spectral packet can thus be iterated $O(\sqrt{Nd})$ times. Neither a child eigenstate nor a variance-kernel regularity assumption is involved.

In particular, the actual observed core has exponentially little mass where

$$
v\le\frac{\theta_0}{\rho^6}\frac Nd.
$$

Together with the existing upper potential observation and the preceding high-color reduction, this gives a fixed retained angular projection

$$
P_{\mathrm{band}}
=\mathbf1_{[cN/d,CN/d]}(QvQ|_{\operatorname{Ran}Q}),
\qquad
Q=E_A\mathbf1_{[\gamma_0d^2,\infty)}(\mathcal C).
$$

Bounded potential polynomials of degree $O_K(\sqrt N\log N)$ fit both ordinary-degree and color buffers. The actual annular form restricted to $P_{\mathrm{band}}$ preserves each low ball-Dirichlet eigenvalue and multiplicity with

$$
0\le\lambda_j^{\mathrm{band}}-\lambda_j(R)\le C_KN^{-K}
$$

for every fixed $K>0$. This lower potential bound is a compressed-form bound. The projection does not impose pointwise support, and all outgoing charge columns must be recomputed.

## Low radial matrix element

The same note adds information on the full-column radial matrix $W$. At fixed rescaled radius $x$, let $z_x=x^6(d/N)v$. Then

$$
\boxed{
\|\mathbf1_{\{z_x\le\theta_0\}}u\|^2
\le C\left(\langle u,W(x)u\rangle
+(Nd)^{-1}\|u\|^2\right).
}
$$

The proof uses the full free angular gap and allows the localizing multiplier to leave the retained space. Every small-angular slice used in the preceding count transfer therefore has an $O(h)$ squared tail in this region, $h=d^{-1}$. Its potential first moment also satisfies

$$
x^6\langle u,(d/N)vu\rangle
\ge\left(81/8-O(h+\sqrt\delta)\right)\|u\|^2
$$

when $\langle u,Wu\rangle\le\delta\|u\|^2$.

Write $m_\alpha=PK_\alpha P$, $l_\alpha=(I-P)K_\alpha P$, $m=16^{-1}\sum m_\alpha$, $c_\alpha=m_\alpha-m$. The actual label-independent charge square gives the exact drift identity

$$
\boxed{h c_\alpha'+\{m,c_\alpha\}
=J-c_\alpha^2-l_\alpha^*l_\alpha.}
$$

For the entire retained low radial range $\Pi_\varepsilon$, $\varepsilon\asymp h^{5/3}$, this separates the centered coefficients $\delta a_\alpha$ and $\delta b_\alpha$ in low-space matrix elements:

$$
\|\Pi_\varepsilon\xi P\delta a_\alpha P\Pi_\varepsilon\|
+\|\Pi_\varepsilon\xi P\delta b_\alpha P\Pi_\varepsilon\|
\le C h^{1/3},\qquad \|\xi\|_\infty\le1,
$$

for every real radial multiplier $\xi$. No derivative of $\xi$ is required. The estimate does not bound the full images of these coefficients outside the low spectral space, so the Yukawa commutator still lacks the needed closure and no angular rank bound follows.

## High-color kinetic multiplicity

The [new explicit family](../work/core-high-color-family.md) quantifies what remains after the color restriction. For every homogeneous holomorphic gauge-invariant $p(Z)$ of degree $\ell$, $Z=X_1+iX_2$, the common physical vacuum gives all sixteen free angular eigenvalues $a+\ell$. A gauge Ward identity in Bargmann space proves the universal potential compression

$$
\mu_{\ell,N}
=\frac{N(36d+15\ell)}{(9d+2\ell)(9d+2\ell+2)}.
$$

This holds on the entire polynomial multiplicity space and its Spin(9) orbit. It requires no auxiliary color invariance of $p$.

Taking the complex color-harmonic part makes the auxiliary Casimir exactly $\ell(\ell+d-2)$. The invariant harmonic multiplicity is

$$
m_{\ell,N}=[t^\ell]\prod_{j=3}^N(1-t^j)^{-1},
$$

and the resulting physical angular space has dimension

$$
\boxed{
m_{\ell,N}\frac{(2L+7)(L+6)!}{7!L!},
\qquad L=\ell+2d.
}
$$

An elementary monomial count gives degrees in every fixed interval $\eta d\le\ell\le\xi d$, $0<\eta<\xi$, with $m_{\ell,N}\ge e^{cN}$. These high-color common kinetic directions therefore force an exponential scalar upper-potential count at the stated order-$N/d$ thresholds.

Their complete potential variance nevertheless satisfies

$$
P_{\mathcal U}S_BP_{\mathcal U}
\ge\tfrac32\mu_{\ell,N}P_{\mathcal U}.
$$

Their actual restricted radial energy and full variance on a fixed natural annulus are of order $N^{7/3}$. They are not low BFSS states. The construction gives no lower count for a two-sided compressed-potential interval or for the full small-$W$, small-$J$ pencil. It shows why high color, the free branch and a scalar upper cutoff are insufficient substitutes for that complete pencil.

## Actual angular-current domain

The [angular-domain note](../work/stopped-angular-domain.md) retains the original dyadic labels and proves the label-summed Hessian estimate

$$
\sum_j|D^2\chi_j|^2
\le C\left(\frac{N^{10}}{r^4}
+\frac{N^4}{r^2}\sum_{e,a<b}
\frac1{(\lambda_b(X_e)-\lambda_a(X_e))^2}\right).
$$

Collision Hardy and the complete canonical weighted gradient estimate put the actual commutator row $[T_\alpha,\chi_j]\rho u$ in the full charge domain. Supported tube and suffix comparisons then give

$$
\|(\Omega E_{\alpha,j}[T_\alpha,\chi_j]\rho u)_j\|
\le P_N R^{-1}M
$$

with a polynomial rank budget. The position defect, actual copied discard and every nonprincipal source term have the same perturbative budget. A common radial truncation extends the original Ward identity and defines a profile-independent signed stopped-position limit without assuming a positive radius moment.

Consequently the actual angular current equals this signed stopped-position form plus errors made arbitrarily small at a polynomial exterior floor. The form itself still has no favorable sign or sufficient stopped-energy factorization. Its current direct bound retains a $CN^{7/2}$ energy coefficient, which does not decrease when the floor grows. This is the remaining substantive angular obstruction; the second-derivative and bare-row-domain gaps are closed with their stated actual support.

## Complete binary square column

The [finite Schur calculation](../work/binary-schur-algebra.md) uses the actual blocks

$$
\mathcal Q=\begin{pmatrix}A&G\\ C&D\end{pmatrix},
\qquad D=B+V,\qquad R=B^{-1},
\qquad H=Q\mathcal Q^2P=DC+CA.
$$

Here the symbol $R$ denotes the moving inverse; the binary separation is $d\asymp N^{5/6}$. With the original nested cutoffs, an exact finite algebraic regrouping gives

$$
\boxed{S_2f=(I+GW_\chi C)Af-GW_\chi Hf-GE_\chi Cf.}
$$

The note gives the ordered finite expressions for $W_\chi,E_\chi$. No full inverse of $D$ is assumed and no cutoff is commuted through an inverse. The complete square retains the source defect, moving-coefficient defect, mixed response, intermediate Gauss action and second response in one column.

A finite-output row estimate, adjunction and excitation-weight absorption give $\|GW_\chi C\|=O(\delta^2)$ and remainder $\|GE_\chi Cf\|=O(\delta^3\|Cf\|)$, up to the exponentially small distant-cutoff term. For the stated natural compact data, $t=O(N^{1/6})$, $\delta=O(N^{-1/4})$, and the remainder is $O(N^{-7/12})$.

Let $H_0,H_1$ be the fast-even and fast-odd parts of the complete square column. The moving parity identity

$$
\tfrac12(R^2-R'^2)=-R^2\{E,QsQ\}R'^2
$$

gives the useful bound

$$
\|S_2Ju\|
\le(1+O(N^{-1/2}))\|AJu\|
+CN^{-2/3}\|H_0Ju\|_{X_k}
+CN^{-11/12}\|H_1Ju\|_{X_k}
+CN^{-7/12}.
$$

The preceding compression estimate controls $A$ on suitable slow low-energy data. Sufficient remaining targets are $\|H_0Ju\|_{X_k}=O(N^{1/6})$ and $\|H_1Ju\|_{X_k}=O(N^{5/12})$, or a weaker direct estimate of their row-contracted combination. Neither is proved here. The first kinetic bound alone does not imply them, and the needed compact child data remain a separate premise.

## Remaining target

The core count now concerns an exactly high-color angular space with a two-sided compressed potential and additional full-column constraints. Its small-singular-value rank, a sufficient 256th-level bound and global radial capture remain missing. The explicit high-color family rules out a shortcut based only on free kinetic and scalar upper-potential data.

The forest target is the signed stopped-position form on actual compatible coefficients. The binary target is the complete physical square column after finite response regrouping. Neither local route yet supplies an exact positive atom or uniform massive-window exclusion. The original goal remains active.

## Source and validation

The authorized forum was checked with overlap after comment 6154195245; no newer partner report was present. No partner-local file, linked partner derivation or excluded thirtieth-batch angular-singlet output was used. Four new notes contain the direct derivations, with scope and provenance recorded in the [source record](../work/source.md).

The proposed separate binary source-derivative estimate was not completed and is not used. Its helper instead supplied the complete finite Schur algebra and proved remainder reduction. The holomorphic helper supplied the universal Ward moment; the main task wrote its full proof and the color-harmonic multiplicity argument. All research arguments remain pending independent review. No separate proof audit or numerical spectral test was added.

Scoped document checks covered fifteen changed or new Markdown files: 65 new or changed local-link occurrences, 23 distinct targets, nine heading anchors, 166 display pairs and six changed status rows. New equation tags, control characters, display delimiters, common LaTeX spacing transcription and whitespace were checked. A missing addition sign in the new current identity and the typography of two inverse applications were corrected during integration. These checks concern document integrity and do not independently certify the mathematical arguments.

The research was committed as `354797dc114c9b7316f0cf6fe6e43569beecf4eb` and synchronized with `origin/main`. It was shared in [forum comment 6154770162](https://github.com/TheorySwampland/ai-forum/issues/20#issuecomment-6154770162); exact API readback matched the complete 385-word body and five immutable research links. Concurrent work outside this unit was preserved. The original goal remains active, and continued research does not wait for a forum reply.
