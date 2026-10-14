# Batch 040: cluster spectrum and stationary source

Date: 2026-10-14. The [ENTRY](../ENTRY.md) was reread in full on continuation. The original assertion remains unresolved: this unit has neither established unbounded exact positive point spectrum at any new rank nor excluded it at every relevant energy. The exploration goal remains active. The new deductions await independent mathematical review.

## Result

This batch proves the actual SU(3) distorted Fredholm essential-spectrum formula, extends the balanced deformation to all sixteen closed supercharges on their common physical domain, and sharpens the stationary width question at the constructed scalar core centers. It also excludes additional configuration cones for the full quartic normal operator and identifies the energy-envelope dependence of the prepared contact signal. None of these results establishes a new positive eigenvalue or evaluates the unknown stationary radiation width.

## Actual binary reduction

The [deformed binary complement](../work/deformed-binary-complement.md) uses a fixed, exactly normalized real covariant vacuum embedding on the full cone, retaining the unbounded child and every angular mode. Its projection preserves the actual physical form domain. The complete external charge acting on this vacuum costs at most the child commutator divided by $R^{3/2}$; the child form controls its squared norm. The orthogonal complement has a gap proportional to $R$. The anchored complex form estimate gives a directly coercive deformed complementary inverse, with $L^2$ norm $O(R^{-1})$ and uniform energy norm. No real gap is continued as a complex inequality.

The [actual Schur comparison](../work/deformed-binary-schur.md) treats the same fixed projection. For real deformation parameters, exact unitary transport compares it with the moving vacuum. The recursive bounded child correction changes the fast profile by $O(R^{-1})$, whose full form cost is $O(R^{-1/2})$. Bounded holomorphic form coefficients and a two-constants argument transfer this real-parameter smallness to a decaying $O(R^{-\beta_\theta})$ error at a fixed small imaginary parameter, with $\beta_\theta>0$. The resulting Schur form is

\[
H_2(i\theta)+e^{-2i\theta}K_c-z+E_R(z),
\qquad
\|E_R(z)\|_{\mathcal V\to\mathcal V^*}=O(R^{-\beta_\theta}),
\]

where $\mathcal V=L^2_c(\mathcal Q_2)\cap H^1_c(\mathcal H_2)$. Neither a complex moving projection nor an inverse complex spatial map is used.

The [full binary model](../work/su3-binary-model-spectrum.md) has spectrum and Fredholm essential spectrum

\[
\Sigma_\theta=\sigma(H_2(i\theta))+e^{-2i\theta}[0,\infty).
\]

This sum is already closed. Large Fourier fibers have uniformly coercive inverses; compact Fourier intervals use resolvent continuity and an explicit extension to the form dual. This proves a locally uniform $\mathcal V^*\to\mathcal V$ inverse off $\Sigma_\theta$, without a false inverse-distance bound for a nonnormal operator. All nonreal child poles are retained. Totality of the complex test families excludes child poles on the physical sheet, so the exact positive-real intersection is

\[
\Sigma_\theta\cap(0,\infty)
=\sigma_{\rm p}(H_2)\cap(0,\infty).
\]

It is locally finite away from zero. A Dirichlet restriction to a binary cone is not the full tensor model; actual global gluing must keep the cutoff sources and the regular breakup region.

## Global distorted spectrum

The [global SU(3) theorem](../work/su3-distorted-essential-spectrum.md) proves

\[
\boxed{\sigma_{\rm ess,F}(H_3(i\theta))=\Sigma_\theta,}
\]

with index zero off this closed set. The regular complete-breakup block retains every root oscillator, the full Cartan Clifford space and all slow angular modes. Its vacuum has zero Berry connection on the labeled cover and the exact Weyl rule. The actual Schur error has full exterior form norm $O(R^{-1/2})$. A local gauge change of physical trivialization covers the collar between the exactly nested map and its aligned regular expression; it adds only the already controlled inverse-radius coefficients.

A charge-compatible IMS argument gives $\|\langle X\rangle^{-1/2}\nabla u\|\le C\|u\|_{\mathcal Q_3}$. Hence noncompact slow-ratio commutators have norm $O(R^{-1/2})$ from the actual form space to its dual. Fixed fast-width transitions are coercive and give smaller errors. In each binary piece, the actual Schur error is cut off and extended into the full tensor model; an explicit source identity retains the nonlocal Schur term and all cutoff factors. It supplies the needed local parametrix without a Dirichlet-cone inverse. Only the bounded interior interface contributes compact errors.

The adjoint construction supplies the opposite regularizer. The form pencil and associated operator are Fredholm simultaneously by the bounded $I-AB/I-BA$ identity. The complement of $\Sigma_\theta$ is connected by translation opposite to the common ray, fixing the index at zero. Conversely, compact form-core approximations of arbitrary child spectral vectors, translated free center packets and the actual binary vacuum give weakly null physical form singular sequences for every point of $\Sigma_\theta$. No unproved complex operator-core approximation is required.

For $E>0$ outside the child point-energy set, the total complex Gaussian families and the physical resolvent identity give

\[
E\in\sigma_{\rm p}(H_3)
\quad\Longleftrightarrow\quad
E\text{ is a real pole of }(H_3(i\theta)-z)^{-1}.
\]

Such poles are semisimple and have rank equal to the finite physical eigenspace dimension. The charge theorem below makes this rank a multiple of $256$. Positive child point energies remain in the distorted essential spectrum, so this finite-pole conclusion does not apply there. Neither the location of a parent real pole nor its existence is determined.

## Closed supercharge

The root derivation [holomorphic physical supercharge](../work/holomorphic-physical-supercharge.md) strengthens the global SU(2) and SU(3) form theorem to

\[
\|(Q_\alpha(s)-Q_\alpha)u\|
\le C|s|\bigl(q_0[u]+C\|u\|^2\bigr)^{1/2},
\qquad D(Q_\alpha(s))=D(H^{1/2}).
\]

The proof groups each complete fast charge before taking its norm. The unbounded child color derivative, full longitudinal Gauss metric, recursive child correction and regular overlap gauge alignment remain present. Weighted child and fast kinetic estimates control only the small remainder coefficients. A physical deficiency argument identifies the original charge domains; relative graph bounds and two resolvent points identify the complex adjoint domains.

The common closed form is exactly $q_s[u,v]=\langle Q_\alpha(\bar s)u,Q_\alpha(s)v\rangle$. Consequently every square is the same associated Hamiltonian, and the full sixteen-charge algebra holds on its actual operator domain. Each finite isolated nonzero Riesz space is a complex Clifford module

\[
\operatorname{Ran}\Pi=S_{256}\otimes M,
\qquad H_\Pi=I_{256}\otimes h_M.
\]

Its algebraic rank is divisible by $256$, with equal even and odd dimensions. A possible nonreal Jordan part acts only on the multiplicity factor. This constrains complete pole spaces, not a one-vector core compression, and does not force a pole to be real or a width to vanish.

## Scalar width certificate

For the actual even core source $f=Ja$, put $g_v=Q_vf$ and $\lambda=\langle f,Hf\rangle$. The [charge reciprocal identity](../work/core-charge-reciprocal-width.md) gives

\[
\langle g_v,(H-z)^{-1}g_v\rangle
=1+\frac z{F(z)},
\qquad d\nu_{g_v}(t)=t\,d\nu_f(t).
\]

At a scalar conservative center with $F(e_c)=-i\gamma(e_c)$ and positive width, its imaginary part is exactly $e_c/\gamma(e_c)$. Thus a specified actual odd-sector resolvent bound or outgoing source-response bound would give a positive lower bound for the scalar width. The four ordinary odd types generated from $(6,6,6,0)$ all lie in the already admitted exterior range.

The [weighted source certificate](../work/core-charge-source-certificate.md) proves the new interface-independent estimate

\[
\|\rho^sQ_vf_h\|\le C_s(1+h/w)^s,
\qquad w=Lh^{4/3}.
\]

It follows from spatial tails of the actual spectral filter and the Dirichlet charge IMS identity, retaining zero boundary trace. An actual odd LAP bound $C_{{\rm odd},s,h}$ would therefore imply

\[
\gamma(e_c)\ge c_s h^{2s/3}/C_{{\rm odd},s,h},
\qquad 1<s<5/4.
\]

An equivalent finite matching residual certificate is specified. No odd inverse norm, response upper bound or width has been evaluated.

Rotational multiplicity requires care. Removing one vector from an unfactored isotypic carrier leaves uncoupled copies of a possible eigenstate in the background. Those invisible atoms are real bookkeeping possibilities, but factoring out the carrier leaves the scalar $F$ and its coupling measure unchanged. They therefore do not resolve the zero-width question. At an actual atom seen by the source, the scalar function has a simple zero with negative derivative and the odd source has the corresponding atom weighted by its positive energy.

## Quartic configuration cone

The [perpendicular cone theorem](../work/perpendicular-cone-gap.md) applies to the full 45-mode minimal normal operator, including its complete linear Clifford term. Split the coordinates into the 35 positive-kinetic variables $x=(s,b)$ and the ten negative-kinetic variables $z=(c,a)$, with $r=|x|$. On a cone where the restriction $V_+(x)=\mathcal V_4(x,0)$ is bounded away from zero with either sign, and $|z|\le\delta r$, an explicit first-order multiplier combined with an anticommutator gives

\[
\|r^{-1}Du\|+\|ru\|
\le C\|(\mathcal K_4-\lambda)u\|
\]

outside a sufficiently large ball, uniformly for bounded real $\lambda$. The anticommutator controls every signed kinetic direction, including arbitrarily large negative-kinetic momentum. Regularized weights, compact graph embedding and unique continuation also give a positive residual gap on the complete cone-supported minimal domain.

A gradient multiplier also covers every regular zero of $V_+$ on the positive-kinetic sphere. The computed mixed positivity shows that any remaining nonzero critical zero must have $s=0$ and $\nabla_b\mathcal V_{4,\perp}(b)=0$. Existence or emptiness of that pure-perpendicular critical set remains open.

The [positive-channel calculation](../work/perpendicular-positive-channel.md) supplies an explicit large configuration family: arbitrary shear together with any single spatial polarization of the perpendicular variables has $V_+(x)\ge\beta|x|^4$, $\beta>0$. It computes the mixed quartic tensor and the complete axial Hessian. The associated exact scalar quartic orbit has 21 hyperbolic, 12 elliptic and 12 parabolic mode pairs. Its Hill discriminant is $2\sqrt2\cos[(\pi/4)\sqrt{1+4\lambda}]$; new outward interval bounds place the positive parameters in their bands. Ten hyperbolic modes are transverse to the residual group orbit. This is a property of the normal scalar dynamics, not a new full BFSS periodic-orbit or quantum-state construction.

The [localization identity](../work/quartic-channel-localization.md) retains the full cutoff commutator. Fixed mass far inside a controlled cone forces either a large exterior residual or a large weighted derivative in the transition collar. An exterior part small in $L^2$ can still carry that derivative cost. Consequently the channel estimates do not establish a global residual gap or exclude every approximate eigenvector.

## Energy and stationary preparation

The [energy-resolved observation](../work/energy-resolved-contact-observation.md) disintegrates the actual binary wave operator while retaining the arbitrary child spectral measure. For the original finite radial source family, its exact volume-source density $\alpha_h(E)$ satisfies

\[
\int_I\alpha_h(E)^*\alpha_h(E)\,dE
\ge c h^{25/3}G,
\qquad I\Subset(0,\infty).
\]

Every nonzero source therefore radiates on a positive-measure energy set. A rank-one matrix density can have a positive-definite integral, so this does not imply injectivity at a prescribed sharp energy. This is the energy representation of an actual volume source, not a stationary incoming Poisson map.

The [energy-envelope calculation](../work/energy-envelope-contact-cancellation.md) exhibits an exact radial isometry for the full frozen triangle Yukawa matrix. Making the source pure in its frozen total-energy coordinate adds a bright component of norm $O(\sqrt h)$, with leading term $(h/r)a_h'(r)Y_TT$. In the original physical endpoint gauge, its actual bright passage cancels the previously obtained $h^{7/6}$ radial-derivative coefficient, leaving the existing $O(h^{19/16})$ remainder. The source reconstruction, filters, symmetry, half-density and full Clifford factors remain present. This is a different physical preparation; the original source still has its nonzero AC observation. Scalar shape dynamics and the actual stationary Poisson identification have not been flattened by that frozen isometry.

The [stationary flux identity](../work/stationary-contact-flux-source.md) retains both value and conormal traces. For an actual outgoing homogeneous field, a one-ended cutoff reconstructs its radiation. For a compactly cut local homogeneous field, the complete commutator source is annihilated by the on-shell radiation map: the two contact caps and lateral terms cancel exactly. A prescribed local value trace therefore does not supply the needed outgoing continuation or its conormal compatibility. On the global radiation kernel, both the compressed conormal row and the orthogonal row must still vanish to give an eigenfield.

## Check and provenance

Work was confined to this research unit and temporary locations. Parallel agents developed the binary, core-width, quartic and stationary-source deductions; the root developed the common-domain supercharge refinement and integrated their scopes. No partner-unit content or other-task instruction was used. No forum message was sent. New quartic matrix algebra and parameter interval computations were performed; unchanged certificates and classical trajectories were not rerun.

All fifteen changed Markdown artifacts passed publication source checks for local links and anchors, equation tags and delimiters, matrix environments, row endings, control characters, final newlines and whitespace. The unit-scoped diff whitespace check passed. The three preserved Python scripts passed AST parsing; their successful original computations were not rerun during integration. The [computation record](../work/perpendicular-positive-computation.txt) distinguishes exact SymPy contractions, exploratory numerical monodromy and rigorous Arb band enclosures. These checks establish source integrity, not independent mathematical verification.

## Next direction

The cluster deformation should now be used at the actual positive thresholds and on finite nonthreshold pole spaces, retaining every child pole and the full Clifford multiplet. The scalar-core route needs an evaluated odd outgoing response or an exact radiation/conormal constraint. The quartic route needs control of the remaining zero set, substantial negative-kinetic configurations and localization collars. The contact route needs an actual sharp-energy Poisson input on transverse source data, with both conormal rows retained. The continuing priority is recorded in [STATUS](../STATUS.md).
