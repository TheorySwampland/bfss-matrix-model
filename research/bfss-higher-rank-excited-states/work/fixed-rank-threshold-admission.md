# Fixed-rank threshold admission

Date: 2026-10-16. Batch: 047. Status: an exact ordinary-sector model criterion, a symmetry-preserving distorted lower construction, and a physical positive-energy superspin admission theorem. The unit [ENTRY](../ENTRY.md) was read in full. The new deduction awaits independent review. The full fixed-rank Fredholm theorem and the child spectral wedge are inputs; equality for every restricted global sector is not assumed.

## Result

Fix a proper partition $\mathcal P=(n_1,\ldots,n_k)$ of $N$, with $k\ge2$, a permitted positive distortion angle $\theta$, and $a=e^{-2i\theta}$. Let $G=\operatorname{Spin}(9)$, let $\Gamma_{\mathcal P}$ be the finite group permuting equal-size blocks, and put $d=9(k-1)$. The actual action of $\Gamma_{\mathcal P}$ includes the graded permutation of child factors and the induced Jacobi-center and center-Clifford actions. The fast line contributes no additional character.

The ordinary restricted channel has an exact description in terms of its complete internal operator and its center angular representation. It is given in (5)–(9) below and includes continua and nonnormal spectral components. Its spectrum supplies a lower inclusion in the actual distorted global ordinary sector. The available global upper inclusion remains the unrestricted channel set.

There is also a concrete sufficient representation test using genuine physical child eigenstates. Let $e_j\ge0$ be child eigenvalues, with the rank-one convention $e_j=0$ and a scalar child. Form the full physical product eigenspace and close it under equal-block exchange. Write $\mathscr E_{\mathcal P,\mathbf e}$ for this space and set $E=\sum_j e_j$. If

$$
\operatorname{Hom}_{G}\!\left(
V_\lambda,
\left[\mathscr E_{\mathcal P,\mathbf e}
\widehat\otimes\mathcal F_C
\otimes L^2(S^{d-1})\right]^{\Gamma_{\mathcal P}}
\right)\ne0,
\tag{1}
$$

then

$$
\boxed{
E+a[0,\infty)
\subset\sigma_{\mathrm{ess,F}}(H_N(i\theta)|_\lambda).
}
\tag{2}
$$

This remains valid when a child eigenvalue lies in its own channel set. The proof transfers its physical spectral atom to membership in the spectrum of the corresponding distorted internal representation type. It does **not** assert a distorted child eigenvector, an isolated pole, or a finite Riesz space at that threshold.

For exact physical superspin, remove the active Clifford factor of the **total internal charges**, as specified in (20). For positive $E$, the resulting multiplicity module gives the distinct criterion (21). It supplies $E+[0,\infty)$ in the actual physical superspin essential spectrum. A distorted superspin conclusion additionally needs an actual continued reducing projector and its charge transfer. The existing selected SU(3) theorem supplies those inputs in its stated range, but not for every rank and sector.

Here an admitted channel threshold is a zero-center-kinetic energy of a specified channel. It need not be the bottom of the physical sector's essential spectrum, and its admission does not assert a positive parent eigenvalue.

## Complete channel representation

Use the physical coefficient space and the trace-metric Jacobi coordinates of [fixed-rank vacuum reduction](fixed-rank-vacuum-reduction.md). Before imposing equal-block exchange, define

$$
\mathscr D_{\mathcal P}
=\left(\widehat\bigotimes_{j=1}^k
\mathscr H_{n_j}^{\rm phys}\right)
\widehat\otimes\mathcal F_C,
\qquad
B_{\mathcal P,\theta}
=\sum_{j=1}^kH_{n_j}^{\rm phys}(i\theta)\otimes I_{\mathcal F_C}.
\tag{3}
$$

The sum is the actual full child form sum. The center module $\mathcal F_C$ has $16(k-1)$ real fermions and is retained in full. There is no selected internal energy window. The commuting unitary $G\times\Gamma_{\mathcal P}$ action reduces this closed form and its associated operator.

Let $\mathscr A_{\mathcal P}=L^2(S^{d-1})$, with the diagonal spatial rotation and induced center-exchange actions. Define the angular multiplicity space and its full internal operator by

$$
\begin{aligned}
\mathscr M_{\mathcal P,\lambda}
&=\operatorname{Hom}_{G}\!\left(
V_\lambda,
[\mathscr D_{\mathcal P}\otimes\mathscr A_{\mathcal P}]^{\Gamma_{\mathcal P}}
\right),\\
B^{\mathrm{ang},\lambda}_{\mathcal P,\theta}
&=(B_{\mathcal P,\theta}\otimes I_{\mathscr A_{\mathcal P}})
\big|_{\mathscr M_{\mathcal P,\lambda}}.
\end{aligned}
\tag{4}
$$

An empty multiplicity space contributes no spectrum. This definition retains the entire physical child representation, the full center Clifford module, all center angular functions, and the physical graded exchange rule.

Fourier transformation in the center and polar disintegration give

$$
K_{\mathcal P}(i\theta)|_\lambda
\simeq
I_{V_\lambda}\otimes
\int_{0}^{\infty}{}^\oplus
\bigl(B^{\mathrm{ang},\lambda}_{\mathcal P,\theta}+at\bigr)
\,t^{d/2-1}\,dt.
\tag{5}
$$

The harmless positive constant in the radial measure depends on the convention $t=|\xi|^2/2$. The angular space in (4) can therefore be viewed in momentum space when proving (5), and in configuration space when constructing the zero-center-energy packets below; these are the same compact-group representation.

The argument of [fixed-rank channel spectrum](fixed-rank-channel-spectrum.md) applies to (5) after the reducing symmetry restriction. On a compact $t$ interval it uses the actual resolvent of $B^{\mathrm{ang},\lambda}_{\mathcal P,\theta}$. At large $t$, the common shifted-sector form estimate and $\operatorname{Re}a>0$ give the required inverse. Thus

$$
\boxed{
\sigma(K_{\mathcal P}(i\theta)|_\lambda)
=\sigma(B^{\mathrm{ang},\lambda}_{\mathcal P,\theta})
+a[0,\infty).
}
\tag{6}
$$

This sum is closed: the real part of the internal spectrum has a uniform finite lower bound, so a convergent sum bounds $t$, and hence bounds the internal spectral parameter. No inverse-spectral-distance estimate for a nonnormal operator is used.

Assume the child spectra lie in the closed wedge between $[0,\infty)$ and $a[0,\infty)$, as in the fixed-rank wedge induction. The tensor-sum theorem and reducing restriction put the internal spectrum in the same wedge. Therefore a real positive point in (6) forces $t=0$ and a real internal spectral point:

$$
\boxed{
\sigma(K_{\mathcal P}(i\theta)|_\lambda)\cap(0,\infty)
=\sigma(B^{\mathrm{ang},\lambda}_{\mathcal P,\theta})\cap(0,\infty).
}
\tag{7}
$$

Equation (7) is an exact positive-real **model** threshold criterion. It does not replace the internal spectrum by eigenvalues.

## Representation and resolvent criterion

Decompose the complete internal Hilbert representation into irreducibles of the compact group $G\times\Gamma_{\mathcal P}$:

$$
\mathscr D_{\mathcal P}
=\widehat\bigoplus_R R\otimes\mathscr N_R,
\qquad
B_{\mathcal P,\theta}
=\widehat\bigoplus_R I_R\otimes b_{R,\theta}.
$$

Put

$$
\mathscr L_{\lambda,R}
=\operatorname{Hom}_{G\times\Gamma_{\mathcal P}}
\bigl(V_\lambda\boxtimes\mathbf1,
R\otimes\mathscr A_{\mathcal P}\bigr),
\qquad
\mathcal R_{\mathcal P,\lambda}
=\{R:\mathscr L_{\lambda,R}\ne0\}.
\tag{8}
$$

Then $B^{\mathrm{ang},\lambda}_{\mathcal P,\theta}$ is the Hilbert direct sum of $b_{R,\theta}$ with multiplicity $\mathscr L_{\lambda,R}$. Consequently $z$ is outside its spectrum exactly when

$$
\boxed{
z\in\rho(b_{R,\theta})\quad\text{for every }R\in\mathcal R_{\mathcal P,\lambda},
\qquad
\sup_{R\in\mathcal R_{\mathcal P,\lambda}}
\|(b_{R,\theta}-z)^{-1}\|<\infty.
}
\tag{9}
$$

The supremum is essential for the nonnormal distorted operator. Replacing (9) by a bare union of constituent spectra would omit possible failure of a uniform inverse. This formulation is an explicit necessary and sufficient admission test using the actual full child operators and the compact representation rule (8).

At zero distortion the internal sum is self-adjoint and nonnegative, so (9) simplifies to

$$
\sigma(B^{\mathrm{ang},\lambda}_{\mathcal P,0})
=\overline{\bigcup_{R\in\mathcal R_{\mathcal P,\lambda}}
\sigma(b_{R,0})}.
\tag{10}
$$

Equivalently, a physical internal energy $E$ is admitted exactly when, for every $\varepsilon>0$,

$$
\operatorname{Hom}_{G}\!\left(
V_\lambda,
\left[
\mathbf1_{(E-\varepsilon,E+\varepsilon)}(B_{\mathcal P,0})
\mathscr D_{\mathcal P}
\otimes\mathscr A_{\mathcal P}
\right]^{\Gamma_{\mathcal P}}
\right)\ne0.
\tag{11}
$$

The spectral projection in (11) is the full joint child spectral integral over the indicated sum-energy interval. It includes internal continua. A physical continuous spectral component alone does not imply a real distorted spectral point; (11) is not substituted for (9) at nonzero angle.

## Ordinary distorted lower construction

For every partition and ordinary type,

$$
\boxed{
\sigma(K_{\mathcal P}(i\theta)|_\lambda)
\subset\sigma_{\mathrm{ess,F}}(H_N(i\theta)|_\lambda).
}
\tag{12}
$$

Here is the symmetry-preserving modification of the lower construction in [fixed-rank distorted essential spectrum](fixed-rank-distorted-essential-spectrum.md). Fix $\zeta\in\sigma(B^{\mathrm{ang},\lambda}_{\mathcal P,\theta})$. Either this operator has unit approximate eigenvectors at $\zeta$, or its adjoint has unit approximate eigenvectors at $\bar\zeta$. Indeed, failure to be bounded below gives the first alternative; if bounded below but noninvertible, its closed proper range gives a nonzero adjoint kernel. Shifted coercivity bounds the corresponding internal form norms.

Approximate these vectors in the internal form norm by finite sums of compact child form-core vectors times smooth center angular functions. Apply the exact $\lambda$ projector and finite exchange projector during this approximation. They are bounded on the physical internal form space, commute with its operator, and preserve compact child support. Thus the approximation retains the vanishing form-antidual residual, bounded form norm, and prescribed ordinary type.

Let $\mathscr C\subset S^{d-1}$ be the center-collision set. It is a finite union of codimension-nine linear sections and has measure zero. Smooth cutoffs supported away from $\mathscr C$, chosen invariant under $G\times\Gamma_{\mathcal P}$, tend strongly to the identity on the angular space. They commute with the internal operator. Insert such a cutoff and normalize, taking its width after the internal approximation has been fixed. The resulting angular amplitude $A_n(\omega)$ is nonzero, smooth, exactly of type $\lambda$, and supported where every center gap is at least $\delta_n|C|$, with $\delta_n>0$. No projection of a sharply localized generic point packet is used, so there is no vanishing angular-projection normalization to pay.

For $t\ge0$, use a normalized shell

$$
F_n(C,B)
=r^{-(d-1)/2}L_n^{-1/2}
h\!\left(\frac{r-R_n}{L_n}\right)
e^{i\sqrt{2t}\,r}A_n(\omega,B),
\qquad r=|C|,
\tag{13}
$$

where $h$ is smooth and supported in a fixed bounded interval. Choose $L_n\to\infty$ and $L_n/R_n\to0$. The radial kinetic error is $O_t(L_n^{-1}+L_n^{-2})$. For each fixed amplitude the angular error is bounded by $C_dR_n^{-2}\|A_n\|_{H^2_\omega}$. The same estimate applies to the conjugate operator in the adjoint alternative.

The order of choices removes every uniform angular or child-support requirement. First fix the compact internal/angular approximation and its collision margin; then choose $L_n$ and finally $R_n$ so large that the angular error, all chart errors with that fixed margin, all child-support ratios, and the maximum child potential divided by $R_n^2$ tend to zero. A further subsequence makes all residuals smaller than $1/n$. Thus the complete support lies in a padded low-potential channel tube. This is exactly the domain on which the actual global map has the retained and mixed comparison; the full relative-cone obstruction is not invoked outside its valid scope.

The fixed covariant vacuum embedding $J$ and gauge reconstruction intertwine rotations and exchange. Hence $u_n=JF_n$ lies exactly in the ordinary $\lambda$ sector. The retained and mixed form estimates give a vanishing global form-antidual residual at $\zeta+at$, or at its conjugate for the adjoint. A padded tube cutoff passes from local to global test vectors by locality. The supports escape, the physical form norms remain bounded, and the norms tend to one. Weak convergence to zero follows from compact-core density. A Fredholm form map, or its adjoint, cannot possess this sequence. The actual form/operator Fredholm equivalence from the fixed-rank theorem proves (12).

Together with the already established unrestricted upper inclusion, this gives only the warranted sandwich

$$
\bigcup_{\mathcal P\ {\rm proper}}
\sigma(K_{\mathcal P}(i\theta)|_\lambda)
\subset\sigma_{\mathrm{ess,F}}(H_N(i\theta)|_\lambda)
\subset\Sigma_{N,\theta}.
\tag{14}
$$

In particular (7) and (12) identify admitted positive-real model thresholds and prove their actual ordinary-sector occurrence. A sector-specific upper parametrix would be needed to replace the final unrestricted set in (14) by the first set; this note does not infer that replacement from the full-space theorem.

## Physical atom in a distorted internal type

There is a useful strengthening of the child-eigenvector route. For every compact internal type $R$,

$$
\boxed{
E\in\sigma_{\rm p}(b_{R,0})
\quad\Longrightarrow\quad
E\in\sigma(b_{R,\theta}).
}
\tag{15}
$$

The implication concerns spectral membership only. It holds whether or not $E$ belongs to a child channel set.

To prove it, take the product of the actual child Gaussian test maps from the [fixed-rank real-pole argument](fixed-rank-distorted-essential-spectrum.md#positive-real-pole-away-from-the-channel-set), tensored with the identity on $\mathcal F_C$. The maps commute with $G\times\Gamma_{\mathcal P}$, because equal-size children use the same deformation. Projected polynomial Gaussian tests are dense in each internal isotypic space. The real unitary identity and common-form holomorphy give on this space

$$
\langle T_{-i\theta}\psi,
(B_{\mathcal P,\theta}-z)^{-1}T_{i\theta}\phi\rangle
=\langle\psi,(B_{\mathcal P,0}-z)^{-1}\phi\rangle.
\tag{16}
$$

Initially (16) holds in a common left half-plane. The child wedge, tensor-sum theorem, and reducing restriction put the entire upper half-plane in the distorted resolvent set. Analytic continuation therefore proves (16) there. Suppose $E$ were a resolvent point of the restriction to $R$. Its left side would be bounded near $E$. Multiply by $-(z-E)$ and take $z=E+i\eta$, $\eta\downarrow0$. The left side tends to zero, while the physical spectral theorem gives on the right

$$
\langle\psi,\mathbf1_{\{E\}}(B_{\mathcal P,0})\phi\rangle.
$$

Choose a projected Gaussian test $\phi$ with nonzero eigenprojection and set $\psi=\phi$. This is a contradiction. Factoring off the finite-dimensional $R$ proves (15). No meromorphic neighborhood at $E$, residue identity, or analytic evaluation of an eigenfunction is required.

Now form $\mathscr E_{\mathcal P,\mathbf e}$ as in (1). More explicitly, start with $\widehat\otimes_j\ker(H_{n_j}-e_j)$ and take the finite sum of its translates under equal-block exchange. Distinct exchanged energy assignments are kept; one must not demand invariance of a single assignment when its equal-size children have different energies. Its product Hamiltonian is the scalar $E$.

Condition (1) means that some compact internal type $R$ occurring at this physical spectral atom belongs to $\mathcal R_{\mathcal P,\lambda}$. Such a type exists because compact-group decomposition is an orthogonal Hilbert sum. Formula (15), then (9), (6), and (12), proves (2).

For this **eigenvalue-labelled model summand**, (1) is also necessary for ordinary occurrence: if its Hom space is zero, that summand has no vector of type $\lambda$. It does not prove absence of $E$ from the full channel or parent sector, because other child spectral components and other partitions can admit the same number.

Since

$$
L^2(S^{d-1})
=\widehat\bigoplus_{\ell\ge0}\mathcal H_\ell(\mathbb R^d)
\tag{17}
$$

under the commuting $G\times\Gamma_{\mathcal P}$ action, (1) is equivalent to a nonzero Hom for at least one finite-dimensional center harmonic degree $\ell$. This is a finite representation test once the chosen child modules and a candidate degree are supplied. Angular momentum of that fixed degree costs $O(R^{-2})$ on the escaping shell, so it does not shift the threshold energy.

## Zero factor and recursive refinement

A rank-one child is scalar and has energy zero. Consequently a positive physical eigenstate of rank $m<N$ can be combined with $N-m$ singleton children. Its ordinary distorted admission is exactly the sufficient test (1) for the partition

$$
(m,\underbrace{1,\ldots,1}_{N-m}),
\tag{18}
$$

with the physical singleton-exchange action imposed. No normalizable zero mode of a rank-$N-m$ child, or of any other higher-rank child, is needed.

More generally, if positive eigenvalue leaves of ranks $m_1,\ldots,m_s$ use fewer than $N$ colors, fill the unused rank with singleton leaves and evaluate (1) with all their center coordinates and fermions. This realizes the energy sum whenever its representation test is nonzero. If a proposed higher-rank child energy is recursively essential, refine that node to its actual admitted channel and repeat until its terminal ingredients have been specified. The center Jacobi spaces and their Clifford factors add under refinement; none may be discarded.

The unrestricted real-threshold recursion determines energy values. It does not by itself assign a representation to a recursively essential value. A sector claim must either use the actual spectral criterion (8)–(9), propagate an already proved representation-admitted channel, or recalculate the Hom condition for the refined leaves. In particular, inserting a scalar zero into a rank-$m>1$ child without an actual zero eigenstate or a representation-admitted zero approximate family is unjustified.

For the complete singleton partition there is a precise ordinary regular-escape criterion:

$$
\operatorname{Hom}_{G}
\left(V_\lambda,
[\mathcal F_C\otimes L^2(S^{9(N-1)-1})]^{S_N}\right)\ne0.
\tag{19}
$$

Whenever (19) holds, the zero-energy shell construction gives the entire ray $a[0,\infty)$ in the actual ordinary distorted essential spectrum. This needs no child zero mode. Equation (19), rather than an assumption that every type occurs, states exactly what regular escape supplies.

## Positive-energy superspin module

The exact superspin representation is different from the ordinary representation in (1). Work first at the physical operator and assume $E=\sum_j e_j>0$. Choose a finite-dimensional $G\times\Gamma_{\mathcal P}$ invariant submodule $D$ of the physical internal product eigenspace, complete under all internal charges. Such a completion exists for every chosen finite ordinary eigenmodule: on each positive child eigenspace the normalized charges generate a finite Clifford algebra, so their finite word span is finite dimensional; covariance closes its rotation orbit. Zero-energy child charges vanish. Include all exchanged energy assignments before taking this completion.

Let $Q^{\rm int}_\alpha$ be the graded sum of the child charges on $D$. Then

$$
A_\alpha=E^{-1/2}Q^{\rm int}_\alpha,
\qquad
\{A_\alpha,A_\beta\}=2\delta_{\alpha\beta},
\qquad
D\simeq F\otimes M_D,
\quad F=44\oplus84\oplus128.
\tag{20}
$$

Here $M_D=\operatorname{Hom}_{\mathrm{Cl}_{16}}(F,D)$ carries the total **internal superspin** action. It is not obtained by deleting an arbitrarily chosen $44$, $84$, or $128$. Equal-block exchange commutes with the total internal charges and therefore acts on $M_D$, while the active $F$ carries the standard spinor-induced rotation action. Keep the inherited center Clifford action of exchange.

The exact positive-energy channel superspin criterion is

$$
\boxed{
\operatorname{Hom}_{G}\!\left(
V_\kappa,
[M_D\widehat\otimes\mathcal F_C
\otimes L^2(S^{d-1})]^{\Gamma_{\mathcal P}}
\right)\ne0.
}
\tag{21}
$$

Any additional finite symmetry commuting with every physical charge can be imposed in (21) with its actual inherited action. This includes a specified color-conjugation sign when present. No sign is assigned separately to an active $44$, $84$, or $128$ constituent.

To verify (21), let $t>0$ and let $B_\alpha(\omega)$ be the normalized free-center charges at momentum $\sqrt{2t}\,\omega$, including the internal parity factor. They satisfy their own Clifford relations and anticommute with every $A_\alpha$. The total normalized channel charges are

$$
c_\alpha(t,\omega)
=\sqrt{\frac E{E+t}}\,A_\alpha
+\sqrt{\frac t{E+t}}\,B_\alpha(\omega).
\tag{22}
$$

The simultaneous orthogonal rotation of these two sixteen-generator families is implemented by a unitary exponential of a real multiple of $\sum_\alpha A_\alpha B_\alpha(\omega)$. Choose its angle with cosine $\sqrt{E/(E+t)}$ and sine $\sqrt{t/(E+t)}$. It conjugates the active family $A$ to (22). This multiplier is smooth on the center sphere, commutes with physical rotations and equal-block exchange, and extends to the identity at $t=0$. Its covariance follows because both generator families transform by the same spatial spinor matrix; their contracted sum is invariant.

After this conjugation, removing the total active Clifford factor is exactly the decomposition in (20). The remaining angular representation is therefore the one in (21), independent of $t\ge0$. This proves that (21) is necessary and sufficient for superspin occurrence in this finite internal channel module. It also explains why an ordinary occurrence in $F\otimes V_\kappa$ is insufficient: different internal multiplicity modules can produce the same ordinary constituent. The [ordinary/superspin countermodel](ordinary-superspin-threshold-relation.md#complete-internal-multiplet-countermodel) exhibits that obstruction with complete Clifford multiplets.

For several positive children, $M_D$ automatically retains the spectator Clifford factors left after combining their normalized charges. A calculation that replaces it by the product of the individual child superspins and omits those spectators would be incorrect.

## Physical superspin transfer

Condition (21) gives the actual physical lower inclusion

$$
\boxed{
E+[0,\infty)
\subset\sigma_{\rm ess}(H_N|^{W,+}_\kappa).
}
\tag{23}
$$

Fix $t\ge0$ and $\mathcal E=E+t>0$. Select a nonzero smooth angular amplitude in (21), undo the finite Clifford rotation above, and retain its full finite Clifford orbit. Smooth invariant collision cutoffs preserve the model superspin type: they commute with ordinary rotations and with every fiber Clifford matrix. They can therefore be inserted before normalization exactly as in the ordinary construction.

Approximate the finite internal charge orbit simultaneously in the physical charge norm by compact form-core vectors. An exact child eigenfunction needs no spatial moment assumption. For each fixed approximation, the actual multi-child charge expression and the [fixed-partition vacuum estimate](fixed-rank-vacuum-reduction.md#setting-and-fixed-section) give, on a separated large shell,

$$
Q_{N,\alpha}Jf-J(Q^{\rm int}_\alpha+Q^C_\alpha)f\longrightarrow0
\quad\text{in Hilbert norm}.
\tag{24}
$$

For clarity, this assertion only needs compact child support at each step. The external charge on the Gaussian is $O(\kappa R^{-3/2})$; a slow derivative of its section is $O(R^{-1})$ in each fixed oscillator norm; connection and metric coefficients contain inverse-radius factors; and the remaining quadratic fast charge terms have Gaussian norm $O(R^{-1})$. The compact child's derivatives and polynomial coefficients are finite constants. The first-order cutoff errors are $O(L^{-1}+R^{-1})$ for a fixed angular amplitude. Hence all terms in (24) vanish after the outer radius is chosen sufficiently large. This is a diagonal compact-core argument, not a claimed uniform first-order estimate over the whole unbounded child cone.

Apply (24) to every vector in the finite prepared orbit. On the outgoing radial shell, the free-center charge has principal matrix $\sqrt t\,B_\alpha(\omega)$ and a vanishing derivative remainder. Thus the prepared physical vectors satisfy the matrix relations of $\sqrt{\mathcal E}\,c_\alpha(t,\omega)$ with vanishing errors, including their twice-applied relations. Their Hamiltonian form residual at $\mathcal E$ tends to zero, and their form norms are bounded.

The exact positive-energy normalized physical charges are $c_{N,\alpha}=Q_{N,\alpha}H_N^{-1/2}$, extended by zero on the kernel. A vanishing form residual gives

$$
\int_0^\infty
\frac{(x-\mathcal E)^2}{x+\mathcal E}\,d\mu_n(x)
\longrightarrow0.
\tag{25}
$$

Indeed this is the square of the residual norm with weight $(H_N+\mathcal E)^{-1/2}$; that norm is equivalent to the physical form-antidual norm for fixed $\mathcal E>0$. The kernel mass tends to zero, and the elementary inequality

$$
\frac{(\sqrt x-\sqrt{\mathcal E})^2}{\mathcal E}
\le\frac{(x-\mathcal E)^2}{\mathcal E(x+\mathcal E)}
$$

shows that replacing $Q_{N,\alpha}/\sqrt{\mathcal E}$ by $c_{N,\alpha}$ costs $o(1)$ on every prepared orbit vector. Telescoping transfers every Clifford word. The active Spin(9) lift is a finite polynomial in even Clifford words, so its character-weighted Haar projector transfers as well. Exact ordinary covariance of the embedding then gives

$$
\|P^W_\kappa P_+\psi_n-\psi_n\|\longrightarrow0.
\tag{26}
$$

Additional commuting finite-symmetry projections can be included in (26). These are the exact full physical reducing projections. They preserve the form residual and weak convergence to zero, and (26) preserves the norm. The normalized projected vectors are therefore a form Weyl family in the exact superspin sector at $\mathcal E$. This proves (23), including $t=0$ directly because $E>0$. No uniform estimate as the internal eigenvalue or label varies is asserted.

When every internal energy is zero, (20) is unavailable. Complete singleton escape still avoids any child zero-mode assumption: at $t>0$ use the free-center normalized-charge multiplicity bundle over $S^{d-1}$ and test its exact superspin representation, with the actual exchange action. A nonzero occurrence transfers by the same finite-charge argument, and closedness gives the zero endpoint. This statement does not identify that free multiplicity bundle with a scalar bundle in arbitrary center dimension or claim that every superspin occurs there.

## Distorted superspin scope

The physical normalized-charge argument does not by itself define a reducing superspin projector for $H_N(i\theta)$. The ordinary spectral-atom argument (15) also does not create such a projector. For a distorted superspin theorem one needs an actual bounded projector on the common form domain, its reducing identity, and asymptotic intertwining with the corresponding channel projector.

The [even-charge holomorphic projector](even-charge-holomorphic-projector.md) and [distorted superspin threshold ray](distorted-superspin-threshold-ray.md) provide these inputs on the stated gapped finite ordinary envelopes. Their mechanism uses actual charge resolvents and even normalized words, with inverse powers only on a positive ordinary envelope. At fixed rank the same mechanism is applicable if the full and channel envelope gaps and the relevant first-order lift estimate have been supplied. Those are substantive hypotheses; the unrestricted Fredholm theorem does not imply them.

Under these inputs, an actual deformed channel superspin occurrence with a prepared first-order charge orbit transfers exactly as in that ray theorem. Off child channel sets, the finite equivariant residue identity supplies the actual deformed child Clifford module and hence permits the complex version of (22). At child thresholds, (15) supplies only spectral membership in an ordinary type and is insufficient to replace this Clifford-module or projector input. Therefore (2) is unconditional under the stated fixed-rank wedge/Fredholm inputs, while the all-rank distorted analogue of (23) remains conditional on the actual superspin realization and transfer.

The results separate three statements: the exact restricted model criterion (7)–(9), the proved ordinary global lower inclusion (12) and eigenstate sufficient test (1)–(2), and the physical exact-superspin admission (21)–(23). None identifies a positive normalizable excited state of the parent Hamiltonian.
