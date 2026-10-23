# Spectator planar infinite physical aperture

Date: 2026-10-23. Batch: 081. Status: one nonzero full physical trace class survives infinitely many actual four-port transfers, and its proper reconstruction is a maximal-domain field with a nonzero endpoint Green form. It therefore does not belong to the original minimal domain. The unit [ENTRY](../ENTRY.md) was read fully. The new [nonlinear attracting tube](spectator-planar-nonlinear-attracting-tube.md), accepted [finite quantum map](spectator-planar-finite-quantum-map.md), [Cartesian source operator](spectator-planar-cartesian-matching-source.md), and [nonzero physical initial class](spectator-planar-logarithmic-quantum-itinerary.md#nonzero-physical-initial-class) are the inputs. No interval certificate or earlier coefficient calculation is repeated.

The nonlinear tube closes the uniform support condition that was missing from the earlier [conditional aperture criterion](spectator-planar-oscillatory-quantum-aperture.md). The argument below propagates the actual nonlinear finite Fourier integral operators. It never compares the complete infinite evolution with a Gaussian or a bounded balanced metaplectic evolution. The thirty-six balanced hyperbolic pairs remain present.

The conclusion is an infinite channel for the homogeneous quartic normal operator, with its full inherited coefficient and all forty-four trace pairs. Its endpoint has positive outward Green form. Thus this channel supplies neither a vector in the original minimal domain nor a BFSS quasimode. In particular, removing the finite terminal cut does not repair the domain of the logarithmic itinerary from batch 080.

## Operator and deterministic chart

Use the same real spectral window and complete operator as the finite construction:

$$
P_{h,z}
=-\frac{h^2}{2}\operatorname{div}(G\nabla)
+V_4(q)+hF(q)-z h^{4/3},
\qquad |z|\le Z,
\qquad F(q)=\mathcal F_1(s)+\mathcal F_r(b).
\tag{1}
$$

The matrix \(G\) is the actual indefinite kinetic matrix. The Clifford coefficient is Hermitian and retains its complete inherited fiber. All constructions below are equivariant for the physical compact action and its finite identifications.

After a fixed finite prefix, the actual distinguished axial itinerary lies in the new attracting tube. Start the indexing there. Write its deterministic central scales as

$$
R_{j+1}=B_jR_j,
\qquad 9<B_j<16,
\qquad \epsilon_j=\frac h{R_j^3}.
\tag{2}
$$

The fixed prefix can be appended by the accepted finite transfer and contributes finitely many source terms. It does not affect the endpoint argument.

Let \(b=A(\eta_*)^2\), and write \(D_j=R_j/(R_0b^j)\). The nonlinear tube supplies smooth support coordinates consisting of an asymptotic orientation \(\pi\), a stable variable \(v\), and a corrected amplitude. If a point in the native \(R_j\)-chart has amplitude \(r=R_j\lambda\) and shape \(\vartheta\), the corrected amplitude is

$$
\Lambda=D_j\lambda\ell(\vartheta,e),
\qquad e=H/r^4.
\tag{3}
$$

The exact four-port map preserves \(\Lambda\) and \(\pi\). Its stable coordinate contracts by a fixed number less than one. The factors \(D_j\), their inverses, and every fixed-order derivative of the coordinate charts are uniformly bounded. These are support coordinates only; quantization uses the original canonical form.

The small-energy extension of the tube is essential here. The normalized scalar energy of (1) is exactly

$$
E_j=z\epsilon_j^{4/3}.
\tag{4}
$$

The correction \(\ell(\vartheta,e)\) is constructed on the union of nearby scalar energy sections before restriction to the physical energy \(z h^{4/3}\). Consequently (3) is invariant for the actual energy-dependent canonical maps, not just for their zero-energy limit. The full matrix subprincipal term remains in the finite transport.

## Nested full aperture

Choose a compact corrected-amplitude interval around the central value, with a fixed unused margin. Retain the whole compact orientation orbit. Choose two stable radii inside the attracting tube so that the image of the larger stable radius lies strictly inside the smaller one. This gives a fixed positive gap in all stable directions, including the three moment-dual directions and the scalar shape direction.

Only the neutral amplitude requires changing padding. Fix

$$
\alpha=\frac18,
\qquad \sigma_j=c_\sigma\epsilon_j^\alpha.
\tag{5}
$$

The sum of \(\sigma_j\) is finite. Increasing the amplitude support interval by a fixed multiple of \(\sigma_j\) at step \(j\) therefore stays in the original compact interval for small \(\epsilon_0\). Invariance of (3) permits three nested cutoffs at each step: a retained cutoff \(A_j\), a wider input cutoff \(Q_j\) equal to one around the support of \(A_j\), and an outer realization cutoff. They can be chosen so that

$$
\operatorname{supp} A_j\Subset\{Q_j=1\},
\qquad
\kappa_j(\operatorname{supp}Q_j)
\Subset\{A_{j+1}=1\},
\tag{6}
$$

where \(\kappa_j\) is the complete actual four-port canonical map at (4). Every gap in (6) is bounded below by a constant times \(\sigma_j\); the stable gaps are larger and fixed. All phase supports are compact in their native normalized charts.

The symbols are invariant under the physical compact action. Positive contraction quantizations may be used for \(A_j,Q_j\). For example, local positive coherent-state quantization, patched by a finite invariant frame and averaged over the compact action, has norm at most one and equals the identity microlocally on each plateau. The separation in (6), which is much greater than \(\sqrt{\epsilon_j}\), makes its plateau errors smaller than every prescribed power in the calculus below. Equivalently one may use positive functional calculus of a selfadjoint scalar cutoff realization. The wider realization cutoffs retain proper configuration support. None of these operations projects the Clifford coefficient or removes a trace coordinate.

The residual \(SO(6)\) moment is preserved by equivariance. Its singular zero set is not divided out. Likewise, the three compact orbit variables remain genuine trace variables, with their actual covariant momenta. The construction works in the ambient canonical section and then restricts to the inherited physical trace image.

## Uniform finite operator estimate

On one compact normalized flight the accepted finite construction gives a full nonlinear canonical transfer, its complete matrix transport, and a Poisson operator with a finite-order differential remainder. The common nonlinear tube makes all fixed-order phase, amplitude, root, and chart bounds uniform in \(j\). Its finite duration and transverse events are uniformly separated from zero. The only new growing seminorms are the displayed cutoff derivatives

$$
|\partial^\beta A_j|+|\partial^\beta Q_j|
\le C_\beta\sigma_j^{-|\beta|}.
\tag{7}
$$

The relevant small parameter for separated-support composition is consequently

$$
\frac{\epsilon_j}{\sigma_j^2}
=c_\sigma^{-2}\epsilon_j^{3/4}.
\tag{8}
$$

Indeed, away from the canonical relation by the gap in (6), an integration by parts in the oscillatory kernel gains one power of \(\epsilon_j\) and loses at most two powers of the gap. The finite derivative loss needed to turn the kernel estimate into an operator-norm estimate is absorbed by choosing finitely many more integrations. Since the exponent in (8) is positive, any prescribed final power of \(\epsilon_j\) is available. The same argument applies to the finite source symbols and to every complementary output patch. No derivative bound on the iterated input vector is used.

Fix a target exponent \(k>1/3\). Choose the finite factorization, transport, and separated-support orders large enough that all errors below are \(O(\epsilon_j^k)\), including the square-root loss operators. For the latter, first obtain a quadratic-form bound of order \(\epsilon_j^{2k}\). One fixed finite order suffices for every \(j\). Constants may depend on that order, the compact parameter box, and the chosen tube, but not on the number of cycles.

Let \(\mathcal U_j\) be the resulting actual finite transfer into the complete outgoing space. Its selected next port is only one summand of that space. The remaining summands include every side and rest output. On the input plateau it has the physical positive-flux identity

$$
\mathcal U_j^*\mathcal U_j=I+E_j^{\rm op},
\qquad
\|E_j^{\rm op}\|\le C\epsilon_j^k.
\tag{9}
$$

The notation \(E_j^{\rm op}\) distinguishes this operator error from the scalar energy (4). The normalized finite Poisson remainder and every genuine retained-germ correction have physical source bounds

$$
C h\sqrt{R_j}\,\epsilon_j^k\|a\|.
\tag{10}
$$

Equation (10) uses the actual differential operator and its proper Poisson reconstruction. It follows from the exact dilation \(P_{h,z}=R_j^4P_{\epsilon_j,z}\), the unit-flux bulk factor \(R_j^{-1/2}\), and the normalized remainder of order \(\epsilon_j^{k+1}\). Enlarging the finite symbolic order accommodates the cutoff losses in (7).

The leading Clifford equation is the full Hermitian matrix equation on each actual ray. Its finite-time derivatives are uniformly bounded on the tube. The argument therefore does not require a scalar polarization, convergence of an infinite matrix product, or a quantum counterpart of the scalar two-port reflection. It also does not require bounded powers of the balanced symplectic map. Hyperbolic spreading of a Gaussian comparison is immaterial to the separated-support estimate for the actual nonlinear transfer.

## One nonzero indefinitely retained class

The accepted physical seed supplies a nonzero finite-dimensional class \(\mathscr C\) and a normalized inclusion \(\iota_h\) in the incoming trace image. It uses the actual nonzero Clifford intertwiner, the induced compact-orbit section, and the residual-moment-invariant normal profile. Choose its initial microlocal support in the plateau of \(A_0\), and normalize its positive Gram once. This gives

$$
a_0(v)=\iota_hv,
\qquad \|a_0(v)\|=\|v\|,
\qquad v\in\mathscr C.
\tag{11}
$$

A one-dimensional class already suffices. No new state is prepared at later ports.

Define recursively

$$
a_{j+1}(v)=A_{j+1}\mathcal U_jQ_ja_j(v).
\tag{12}
$$

The wider cutoff in (6) is useful: it avoids assuming that every vector in the range of a smooth retained cutoff lies in that same cutoff's plateau. At step \(j\ge1\), the vector \(a_j\) is in the range of \(A_j\). Therefore \((I-Q_j)A_j\) is a separated-support error. Also the complete image of \(Q_j\) lies in the plateau of \(A_{j+1}\). With the order chosen above, the full input and output losses are bounded by

$$
\begin{aligned}
\|(I-Q_j^2)^{1/2}a_j\|
&\le C\epsilon_j^k\|a_{j-1}\|,\\
\|(I-A_{j+1}^2)^{1/2}\mathcal U_jQ_ja_j\|
&\le C\epsilon_j^k\|a_j\|.
\end{aligned}
\tag{13}
$$

For the first inequality at \(j=0\), use the prepared seed instead. Consecutive Planck parameters have a bounded ratio, so the preceding-step realization error can be written with \(\epsilon_j^k\) after changing a uniform constant. The second operator is extended by the identity on every complementary outgoing summand; hence (13) bounds the complete rest output, not merely a selected transverse leakage.

The exact compression identity gives

$$
\begin{aligned}
\|a_{j+1}\|^2-\|a_j\|^2
={}&-\|(I-Q_j^2)^{1/2}a_j\|^2\\
&-\|(I-A_{j+1}^2)^{1/2}\mathcal U_jQ_ja_j\|^2
+\langle Q_ja_j,E_j^{\rm op}Q_ja_j\rangle.
\end{aligned}
\tag{14}
$$

Since \(\epsilon_j\le\epsilon_0 9^{-3j}\), its right side is absolutely summable after a discrete Gronwall estimate. For sufficiently small \(\epsilon_0\), uniformly in \(j\),

$$
\boxed{
(1-C\epsilon_0^k)\|v\|^2
\le\|a_j(v)\|^2
\le(1+C\epsilon_0^k)\|v\|^2.
}
\tag{15}
$$

Polarization of (14) shows that the complete retained Gram has a limit:

$$
\boxed{
\langle a_j(v),a_j(w)\rangle
\longrightarrow\langle v,G_\infty w\rangle,
\qquad
\|G_\infty-I\|\le C\epsilon_0^k.
}
\tag{16}
$$

Thus \(G_\infty\) is positive definite. This is an infinite retained flux class. It is not a strong endpoint limit of \(a_j\), whose spaces, canonical scales, scalar phases, and metaplectic geometry change with \(j\).

## Proper differential reconstruction

Continue each retained datum through its actual finite Poisson piece and match it to the next retained datum on the common physical collar. Put each discarded output, input correction, and finite-order mismatch into its actual collar source. Their complete amplitudes satisfy (13), so the Cartesian current estimate gives their original \(h\sqrt{R_j}\) weight. Use proper configuration realizations throughout.

Every full finite tube has \(|q|\asymp R_j\). The scales in (2) consequently give local finiteness and a fixed overlap bound for this realization. The same bounds hold for its complete source collars. Its infinite sum defines a smooth local distribution \(u(v)\). The accepted physical Poisson scaling gives

$$
\|u(v)\|^2
\le C\sum_{j\ge0}R_j^{-1}\|a_j(v)\|^2
\le C R_0^{-1}\|v\|^2.
\tag{17}
$$

A fixed interior entrance subcollar has the nonzero flux (11). Its proper phase extractor is separated from every later nonadjacent piece. On the finitely many adjacent pieces use the common matched germ. The usual finite Poisson lower bound therefore gives

$$
cR_0^{-1/2}\|v\|
\le\|u(v)\|
\le CR_0^{-1/2}\|v\|.
\tag{18}
$$

Cut off only the finite incoming end. The actual source is

$$
P_{h,z}u(v)=S_{\rm in}a_0(v)+f_{\rm int}(v).
\tag{19}
$$

There is no terminal cutoff in (19). Every complete rest output is included in \(f_{\rm int}\) with its source current; it has not been declared absorbed. From (10), (13), and the bounded source overlap,

$$
\begin{aligned}
\|f_{\rm int}(v)\|
&\le Ch\sum_{j\ge0}\sqrt{R_j}\,\epsilon_j^k\|v\|\\
&\le Ch\sqrt{R_0}\,\epsilon_0^k\|v\|,
\qquad k>\frac16.
\end{aligned}
\tag{20}
$$

The corresponding squared source budget \(h^2\sum_jR_j\|d_j\|^2\) is finite as well. The entrance current has size \(O(h\sqrt{R_0}\|v\|)\). Thus (17) and (19) give

$$
\boxed{u(v)\in D(P_{\max}).}
\tag{21}
$$

This conclusion is distributional and does not use convergence of compact truncations in the graph norm. Such truncations retain the large terminal current of batch 080. Local finiteness makes that current disappear on every fixed compact set when the truncation is moved outward, while (20) controls the remaining actual source globally. This is precisely the distinction between a maximal-domain field and a minimal-domain approximation.

After unit bulk normalization, (20) gives

$$
\frac{\|f_{\rm int}\|}{h^{4/3}\|u\|}
\le C\epsilon_0^{k-1/3},
\qquad
\frac{\|S_{\rm in}a_0\|}{h^{4/3}\|u\|}
\asymp\epsilon_0^{-1/3}
\tag{22}
$$

for the fixed nontrivial entrance cutoff. Taking, for example, \(k=2\) makes the internal term small. It does not remove the entrance current.

## Endpoint Green form

The reconstruction has a stronger endpoint obstruction than the separated scalar cutoff test. Its outward Green form is nonzero, so it cannot be in the minimal domain even if a different sequence of compact graph approximants is allowed.

Use the smooth remaining physical clock \(\tau\) from the nonlinear tube. It is positive, homogeneous of degree \(-1\), comparable to \(R^{-1}\), and satisfies \(H_H\tau=-1\). On a finite normalized collar it therefore gives the usual oriented real-principal-type coordinate, with Hamilton time increasing toward the endpoint. This is used only to place a compact test cutoff; no global bounded clock operator or strong endpoint propagator is assumed.

For every sufficiently late index \(n\), choose a selfadjoint proper phase cutoff \(C_n\) equal to one on the part of the realized chain before its \(n\)-th terminal collar and zero after that collar. Its transition is placed using \(\tau\). On the wavefront support it has one decreasing transition along the Hamilton flow. Extend it to an ordinary compact configuration cutoff away from a slightly wider tube. The proper realization has support \(|q|\le C R_n\), is uniformly bounded on \(L^2\), and converges strongly to the identity on \(u(v)\) and on its actual source. The nested phase support gaps make the auxiliary extension terms at the late collar \(O(\epsilon_n^k)\) in flux units. Fixed earlier source and side collars lie in its plateau.

On the transition collar the accepted symmetric factorization is

$$
P_{h,z}=B^*(hD_s-K_s)B+\text{finite-order remainder},
\qquad K_s=K_s^*,
\tag{23}
$$

with the physical flux normalization already restored. For a scalar decreasing cutoff \(\chi\), the leading commutator is \(-ih\chi'\). Its integral between matched positive-flux germs is \(ih\) times their common positive trace Gram. The elliptic factor in (23) is exactly the factor used to define that trace Gram. The full Clifford generator cancels from the commutator. The finite-order differential error and every rest term in this late collar contribute \(O(h\epsilon_n^k)\); (20) controls their pairing with the local bulk norm. Consequently

$$
\langle u(v),[P_{h,z},C_n]u(w)\rangle
=ih\langle a_n(v),a_n(w)\rangle
+o_n(1).
\tag{24}
$$

The inner product is conjugate linear in its first entry. If the opposite positive-flux orientation is used, both displayed signs reverse; the definiteness is unchanged. The clock cutoff can span finitely many adjacent flow boxes instead of one. Their internal Green terms cancel on the actual common germs, leaving the same one outer trace in (24).

Because \(C_nu(w)\) is proper and compact, formal integration by parts is valid before taking the limit. With the stated inner-product convention it gives

$$
\langle u(v),[P_{h,z},C_n]u(w)\rangle
=\langle P_{\max}u(v),C_nu(w)\rangle
-\langle C_nu(v),P_{\max}u(w)\rangle.
\tag{25}
$$

The strong convergence and (16) prove the actual endpoint identity

$$
\boxed{
\langle P_{\max}u(v),u(w)\rangle
-\langle u(v),P_{\max}u(w)\rangle
=ih\langle v,G_\infty w\rangle.
}
\tag{26}
$$

In particular, every nonzero vector in this finite class has a nonzero self Green form. Every vector in the minimal graph closure has zero Green pairing with the entire maximal domain. Hence

$$
\boxed{
u(v)\notin D(P_{\min})
\quad\text{whenever }v\ne0.
}
\tag{27}
$$

Adding a compactly supported physical correction cannot change (26), since all its Green pairings with maximal-domain vectors vanish. An entrance continuation confined to finite radius therefore cannot repair this endpoint defect. A new noncompact continuation has to supply its own actual boundary form. Cancellation of net signed flux is only a necessary condition for such an enlarged minimal-domain construction; no selfadjoint endpoint condition is imposed here.

The relation to the accepted planar endpoint theorem is geometric. The present normalized oscillatory cycle has a fixed positive phase distance from the pure planar invariant manifold: \(s=p_s=0\) on the scalar cycle would force \(x=\dot x=0\), and uniqueness would contradict its incoming value \(x=1\). A sufficiently small planar aperture therefore misses the eventual oscillatory tube and has zero planar endpoint defect. On a larger planar cover, recurrent passages may contribute repeated ordinary incoming current; no finiteness of that observation is asserted. Equation (26) is the Green form of the complete oscillatory end, not a counterexample to the zero-planar-endpoint theorem under its finite-incoming hypothesis.

## Consequence for the research route

The full physical aperture is now supplied by one fixed nonzero initial class and actual nonlinear propagation, with complete losses summable in both flux and original differential source units. The required operator constants come from a compact family of finite flow boxes and the explicit shrinking-gap parameter (8). The construction avoids an infinite Gaussian fidelity claim and retains all thirty-six balanced hyperbolic pairs, all forty-four trace pairs, the full Clifford coefficient, and the residual moment equation.

Its endpoint is nevertheless outside the original minimal domain. Thus extending the logarithmic itinerary to infinitely many cycles does not turn its small internal source into an admissible approximate eigenstate. The remaining global matching problem must include the endpoint form as well as the finite entrance and every other continuation. No global matching coercivity, minimal-domain channel, uniform BFSS normal approximation at unbounded normal scale, or higher-rank positive eigenvalue follows.

The new deductions await independent review. The original fixed-rank positive-point-spectrum assertion remains unresolved.
