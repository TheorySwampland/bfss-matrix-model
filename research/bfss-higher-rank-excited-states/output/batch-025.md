# Twenty-fifth exploration batch

Date: 2026-10-14. The root [ENTRY](../ENTRY.md) was read in full on continuing the active exploration. The task remains to determine whether positive point spectrum is unbounded at every fixed rank $N\ge3$. **The assertion remains unresolved.** This batch resolves local prepared-packet conversion on the decorated central-ray kernel and identifies a stronger obstruction to turning that conversion into escape. The new deductions await independent review.

## Transverse packet conversion

The [refined matrix PDE theorem](../work/transverse-crossing-wavepacket.md) establishes the first packet-width contribution when every outgoing ray derivative annihilates the source polarization. With $h=L^{-3/2}$, the same crossing interval $[-h^{3/10},h^{3/10}]$, and exact diagonal-block reference propagation, the new amplitude is

$$
-ic_0|\kappa_{jk}|^{-1/3}h^{5/6}
R_h\bigl[dC_{jk}(z_*)\cdot(y,D_y)F\bigr]
+O_{L^2}(h^{9/10}),
\qquad c_0=3^{-1/6}\Gamma(1/3).
$$

Here $F$ is a fixed Schwartz envelope taking values in the common ray-derivative kernel. It may entangle its slow position with fast and Cartan polarization. The derivative of the symbol acts on the full envelope; both position and momentum derivatives are present in the general theorem. A nonzero symbol derivative alone therefore does not guarantee a positive coefficient for an arbitrary matrix PDE.

The proof uses the improved center estimate $C(z_k(t))U_k(t)F=O(t^2)$, since the $tb$ term annihilates scalar principal propagation and internal rotation changes it only by $O(t^2)$. A direct commutator identity transports the centered linear fluctuation operator, controlling the relative phase and packet displacement before integration. Cubic-phase tails and the coupled Dyson remainder yield the explicit $O(h^{9/10})$ error. The [exact quadratic model](../work/transverse-quadratic-model.md) exhibits the same term using exact relative metaplectic propagation and shows why recentering removes only the already vanishing longitudinal contribution.

For the actual SU(3) coefficient, every momentum derivative and every derivative tangent to the collinearity manifold vanishes at contact. The remaining eight derivatives are physical transverse bends. The previously established actual compression, dressing, gapped-block reduction and interior propagation errors are $O(h)$ or smaller. They preserve the refined law for the prepared full-space BFSS packets.

## Complete bend observation

The [transverse crossing algebra](../work/transverse-crossing-observation.md) proves in one common physical frame that

$$
K_{\pm,\eta}^*K_{\pm,\nu}
=\lambda\langle\eta,\nu\rangle I,
\qquad \lambda=\frac{(a+b)^3}{2a^3b^3}.
$$

The shared Clifford Ward identity makes the cross Gram scalar; reality of the actual vertices makes that scalar real, and polarization fixes it. Thus the eight splitting images are mutually orthogonal. No new large matrix calculation is needed.

On the complete decorated kernel of a unit central bend $\eta_0$, the derivative to another bend satisfies

$$
\langle L_{D,\eta}\psi,L_{D,\nu}\psi'\rangle
=\lambda\bigl(\langle\eta,\nu\rangle
-\langle\eta,\eta_0\rangle\langle\nu,\eta_0\rangle\bigr)
\langle\psi,\psi'\rangle.
$$

The long-pair component is zero for every bend on that kernel. Two nonparallel bend derivatives have no common kernel on the entire decorated triangle space. More precisely, the [aggregate tensor reduction](../work/aggregate-bend-gram.md) gives the sharp weighted lower bound $\lambda(\operatorname{Tr}M-\|M\|)$ for a positive bend covariance $M$. For eight orthonormal bends, the double-pair aggregate eigenvalues are $7\lambda,8\lambda,9\lambda$, with fast multiplicities $2048,4096,2048$. Adding the long-pair output changes only the last eigenvalue to $11\lambda$.

The physical unit normal coordinate is $q=z/\sqrt\chi$, where $z$ is the middle-displacement bend and $\chi=1+(a^2+b^2)/(a+b)^2$. The derivative Gram in unit normal coordinates gains a factor $\chi$. Combining it with the packet theorem gives, for every unit constant central-ray-dark polarization,

$$
\mathsf P_{T\to D}(h)
=c_0^2|\kappa_{DT}|^{-2/3}\chi\lambda
\bigl[\operatorname{Tr}M-\eta_0^tM\eta_0\bigr]h^{5/3}
+O(h^{26/15}).
$$

Here $M$ is the envelope's position second moment in the eight unit normal directions. Every nonzero fixed Schwartz envelope has positive spread perpendicular to $\eta_0$. The corresponding pointwise Gram also proves positivity for envelopes taking values in the kernel with position-dependent polarization. At $a=b=1$, a standard isotropic Gaussian gives the geometric factor $21$. The long-pair amplitude has no term of order $h^{5/6}$; the theorem only bounds it by $O(h^{9/10})$.

## Uniform prepared family

The [combined triangle packet observation](../work/triangle-packet-observation.md) joins the previous $h^{2/3}$ ray law on the complementary polarization space with the new $h^{5/6}$ law on its kernel. For a fixed even envelope, the leading complementary term is even and the transverse term is odd. They are orthogonal after the same exact outgoing block propagation is undone.

Writing $a=a_{\rm b}+a_{\rm d}$ for the orthogonal complementary and kernel components, the outgoing double-pair probability is

$$
\bigl(1+O(h^{1/30})\bigr)
\left[h^{4/3}\|B_Da_{\rm b}\|^2
+h^{5/3}\gamma_\varphi\|a_{\rm d}\|^2\right],
\qquad \gamma_\varphi>0.
$$

The separate errors are $O(h^{7/10})\|a_{\rm b}\|$ and $O(h^{9/10})\|a_{\rm d}\|$. Retaining these component weights proves a uniform lower bound $ch^{5/3}\|a\|^2$, even for constant polarizations depending on $h$. This is order $E^{-5/2}$ when $L$ is proportional to energy. It covers the full decorated and Cartan fiber of this prepared family, not every localized state, a prescribed fixed parent angular sector, or arbitrarily squeezed envelopes.

## Actual internal generator

The [collinear internal transport calculation](../work/collinear-internal-transport.md) identifies the full resonant within-occupation order-$h$ generator as $G_j=Y_j-i\mathcal A_j[\xi]$. A common rootwise parallel oscillator and spin frame removes the projected Berry connection at the event, leaving the actual Cartan–root Yukawa operator $Y_j$. The eliminated longitudinal momentum has zero principal part at exact collinearity, so Gauss-spin and slow-momentum cross terms start at $h^2$ there. Cubic potential and density terms supply no additional order-$h$ internal multiplier.

The earlier positive identity for $L_DY_T$ therefore applies to the actual parallel-frame internal generator at the event. Its invariant second jet is

$$
\frac12\widehat C''(0)\psi
=\frac12\nabla^2C(0)\psi-iLY_T\psi,
\qquad L\psi=0.
$$

The geometric jet remains present. The centered cubic-phase integral of the corresponding $t^2$ amplitude is still zero. This scalar-ray cancellation is consistent with the larger transverse packet effect just proved.

## Destination obstruction

The [factorized channel calculation](../work/factorized-crossing-channel.md) shows why double-pair conversion does not yet give escape. The complete main resonant fast cluster is

$$
P\oplus T_+\oplus T_-\oplus D
=(U_+\oplus W_+)\widehat\otimes(U_-\oplus W_-),
\qquad \dim(U_\pm\oplus W_\pm)=272.
$$

The principal double-pair potential $2r_{12}+2r_{23}$ confines every relative center coordinate, whereas $2r_{13}$ leaves a free spectator. Thus the two output occupations have different spectral roles already at principal order.

If the internal Yukawa term is omitted at a frozen base, the all-bend cross Gram identifies each active orientation with an identical nine-dimensional auxiliary system. The central-ray-dark triangle is an antisymmetric auxiliary vector. The sum of the two identical generators preserves that antisymmetry, including a common slow differential operator and arbitrary common time-dependent bend coefficients. The long-pair vector is symmetric. Therefore **all repeated first-bend couplings in this model have exactly zero long-pair output**, despite nonzero conversion into the double pair.

The actual Yukawa coefficient gives additional long-pair moments, but with further cancellations. For the same initial and final bend, $L_PY_T^n\psi=0$ for $n=0,1,2$ on the derivative kernel. At unequal spacing the third moment is an explicit nonzero difference of relative-Cartan bilinears, with a large kernel. At equal spacing the third moment vanishes, and the fourth is a difference of relative Clifford four-form operators. Observation in a different bend can already have a nonzero second internal moment. These are operator moments, not surviving oscillatory passage coefficients or injective radiation estimates.

At equal spacing and one fixed bend, the full frozen model including Yukawa still has nonzero invariant subspaces with zero long-pair output. A rank-one Clifford expansion gives relative four-form eigenvalues $14,-2,0$. Their compressed spectral measures reduce each orientation to identical scalar chains of dimensions $4,4,5$. Antisymmetry between matched chain sectors is preserved and annihilates the long-pair projection. This proof uses scalar-chain antisymmetry, not an invalid inference from exchanging the entire fast–Cartan factors. Varying geometry, changes of bend and higher coefficient jets are outside that protected-model statement.

## Record and continuation

This batch uses exact finite tensor identities and direct packet estimates. The previously verified decorated vertex certificate was unchanged and was not rerun. Twelve changed Markdown artifacts passed publication checks for local links and heading anchors, equation tags, display delimiters, whitespace and control characters, after one trailing blank-line repair. A targeted symbolic check of the new scalar cyclic characteristic functions and their fourth moments accompanies the source checks. These checks do not constitute an independent mathematical review. Research writes remain within this unit and temporary locations, excluding concurrent partner work.

The local prepared-packet conversion problem is now resolved on the full constant-polarization triangle family at its stated scale. The remaining radiation problem is sharper: determine a surviving long-pair passage on the protected coefficient spaces after actual geometric variation and higher interactions, then prove its connection to an open physical channel. Prepared-packet positivity cannot be substituted for injectivity of $T_E$ on $\ker A_E$. The original point-spectrum assertion remains unresolved, and the exploration goal remains active.
