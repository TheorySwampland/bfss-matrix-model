# SU(2) charged infrared trace

This note proves a full-amplitude charged-to-singlet heat comparison for the actual regulated \(SU(2)\) BFSS differential operator. Each fixed integer-spin multiplicity trace has exactly the same leading infrared coefficient as the singlet trace. A separate estimate, uniform in the external representation, permits summation with an actual charge penalty. The argument retains the complete fermion space, the residual circle projection, and the unitary mechanical connection.

All twenty equations passed the [independent full-source review](su2-charged-infrared-review.md).

The [entry](../ENTRY.md) and [problem](../input/problem.md) fix the operator and limit convention. The proof extends the complete [SU(2) global upper bound](su2-global-heat-upper.md) and [SU(2) lower construction](su2-infrared-count.md). The existing [charged ball bound](fixed-rank-cartesian-infrared.md#charged-two-particle-ball-estimate) already establishes the representation-uniform connection argument on bounded coordinate balls. The new conclusions concern the entire coordinate space and its exact mass-removal coefficient.

No assertion uniform in the BFSS rank, or in an ambient kinetic coefficient tending to infinity, follows here.

## Trace convention and statement

Let \(\mathscr H_{\rm amb}=L^2(\mathbb R^{27})\otimes\mathcal F_2\), with the complete fermion space \(\dim\mathcal F_2=2^{24}\). Use the original differential expression and its scalar regulator on this ambient space before imposing the gauge constraint. Its regulated Friedrichs operator will be denoted \(H^{\rm amb}_{2,m}\).

The center of \(SU(2)\) acts trivially on both actual BFSS factors. Decompose

\[
\mathscr H_{\rm amb}
=\bigoplus_{\ell=0}^\infty V_\ell\otimes\mathcal M_\ell,
\qquad
H^{\rm amb}_{2,m}
=\bigoplus_{\ell=0}^\infty1_{V_\ell}\otimes h_{\ell,m},
\qquad
Z_\ell(\beta,m)=\operatorname{Tr}_{\mathcal M_\ell}e^{-\beta h_{\ell,m}},
\quad d_\ell=2\ell+1.
\tag{1}
\]

Here \(\ell\) is an integer, \(V_\ell\) is the spin-\(\ell\) representation, and \(Z_\ell\) is a multiplicity trace without the factor \(d_\ell\). The inherited trace-metric Casimir is \(2\ell(\ell+1)\). The actual singlet trace is \(Z_0\).

For a finite-dimensional unitary external representation \(\mathcal R\), define

\[
\mathscr H_{\mathcal R}
=(\mathscr H_{\rm amb}\otimes\mathcal R^*)^{SU(2)},
\qquad
Z_{\mathcal R}(\beta,m)
=\operatorname{Tr}_{\mathscr H_{\mathcal R}}
e^{-\beta(H^{\rm amb}_{2,m}\otimes1)}.
\tag{2}
\]

If \(\mathcal R=\bigoplus_\ell V_\ell\otimes\mathbb C^{a_\ell}\), with possible additional half-integer types, then \(Z_{\mathcal R}=\sum_{\ell\in\mathbb Z_{\ge0}}a_\ell Z_\ell\). Half-integer types contribute no invariants. Let \(T\) be a maximal circle and set

\[
d_{\mathcal R,+}=\dim\ker(\mathcal R(-1)-1),
\qquad
r_{\mathcal R,0}=\dim\mathcal R^T
=\sum_{\ell\in\mathbb Z_{\ge0}}a_\ell.
\]

For each fixed \(\beta>0\), there is \(C_\beta<\infty\), independent of \(m>0\) and of \(\mathcal R\), such that

\[
\boxed{
Z_{\mathcal R}(\beta,m)
\le d_{\mathcal R,+}C_\beta
\left\{1+[2\sinh(\beta m/2)]^{-9}\right\}.
}
\tag{3}
\]

For every fixed finite external representation,

\[
\boxed{
\lim_{m\downarrow0}m^9Z_{\mathcal R}(\beta,m)
=128\,r_{\mathcal R,0}\,\beta^{-9}.
}
\tag{4}
\]

In particular,

\[
\boxed{
\lim_{m\downarrow0}\frac{Z_\ell(\beta,m)}{Z_0(\beta,m)}=1
\quad\text{for each fixed integer }\ell\ge0,
\qquad
\sup_{\substack{0<m\le1\\\ell\ge0}}
\frac{Z_\ell(\beta,m)}{d_\ell Z_0(\beta,m)}<\infty.
}
\tag{5}
\]

The first limit in (5) does not assert convergence uniform in \(\ell\). The separate second bound is what justifies the infinite sums below.

## Exact residual projection

Use the principal coordinates and metric of the global upper proof:
\(z\in\mathbb R^9\), \(r=|z|\), \(A=(a,b)\in z^\perp\oplus z^\perp\), with sixteen real fast coordinates. On \(r>R\), \(|A|<\eta r\), the exact measure is

\[
J(r,A)\,dz\,dA\,d\Omega_2(n),
\qquad
J(r,A)=\frac{\det(r^2I_2-AA^{\mathsf T})}{r^2}.
\]

Tensoring by \(\mathcal R^*\) changes the vertical gauge generators to the sum of the fermionic and external generators. Their vertical kinetic square remains nonnegative. The metric Schur comparison, exact Jacobian correction, and full fast-fiber square completion are otherwise unchanged.

The mechanical connection on the reduced bundle is

\[
\mathcal A_{\rm mech}(dz)
=2\sum_{i=1}^2
\bigl[(r^2I_2+AA^{\mathsf T})^{-1}A\,dz\bigr]_i
\bigl(\mathcal T_i^F+\mathcal T_i^{\mathcal R^*}\bigr).
\tag{6}
\]

All generators are anti-Hermitian. The coefficient satisfies
\(\|(r^2I_2+AA^{\mathsf T})^{-1}A\|\le(2r)^{-1}\) on the enlarged complete fast fiber. Thus at every fixed representation the mechanical coefficients are bounded on \(r>R\). The final heat estimate uses only unitary transport, so it introduces no bound involving the representation's Casimir.

Let \(P_T\) project onto the simultaneous residual-circle invariants in fast coordinates, physical fermions, and \(\mathcal R^*\). In a local spatial frame this is a fixed fiber projection. It is preserved by all changes of spatial frame. More explicitly:

* The natural connection rotates the eight spatial fast directions equally in both transverse colors and commutes with the residual color circle.
* In (6), the coefficient's two color components and the transverse color generators transform contragrediently. Their contraction commutes with the combined residual action.
* The fast Hamiltonian commutes with that action, as do scalar radial multiplication and the Jacobian.

Therefore \(P_T\) commutes with the comparison form, including its full connection. Restricting to this subbundle does not add a derivative of \(P_T\).

## Projected fast heat

Put \(\omega=\sqrt2r\). The complete fast Hamiltonian is
\(H_{\rm fast}=N_b+F_{\rm exc}\). Its residual-circle-neutral ground space has dimension \(256\), from the Cartan fermions. Above it there are eight bosonic and eight fermionic one-particle modes of each circle charge \(+1\) and \(-1\).

Define nonnegative charge coefficients \(b_k(q)\) by

\[
\sum_{k\in\mathbb Z}b_k(q)e^{ik\theta}
=
\left(\frac{1+qe^{i\theta}}{1-qe^{i\theta}}\right)^8
\left(\frac{1+qe^{-i\theta}}{1-qe^{-i\theta}}\right)^8,
\qquad 0\le q<1.
\tag{7}
\]

Each \(b_k(q)\) is a power series in \(q\) with nonnegative coefficients. Moreover,
\(b_k(0)=\mathbf1_{k=0}\) and
\(\sum_kb_k(q)=((1+q)/(1-q))^{16}\).
Let \(r_{\mathcal R,k}\) be the multiplicity of circle weight \(k\) in the center-even part of \(\mathcal R\). Circle projection gives exactly

\[
\begin{aligned}
\operatorname{Tr}_{P_T}
e^{-\tau(H_{\rm fast}\otimes1)}
&=256\sum_{k\in\mathbb Z}r_{\mathcal R,k}b_k(e^{-\tau\sqrt2r}),\\
&\le256d_{\mathcal R,+}
\coth(\tau\sqrt2r/2)^{16}.
\end{aligned}
\tag{8}
\]

Dualizing the external representation does not change these weight multiplicities for \(SU(2)\). For \(\mathcal R=V_\ell\), the weights \(-\ell,-\ell+1,\ldots,\ell\) each occur once, so the first line of (8) is at most the same expression without \(d_{\mathcal R,+}\). For fixed \(\mathcal R\), it tends to \(256r_{\mathcal R,0}\) as \(r\to\infty\).

This is an exact positive trace on an invariant fiber. It assumes no positivity of the interacting BFSS heat character or of an internal fermion path weight.

## Weyl condition and exterior upper bound

Let \(w\in SU(2)\) lift the color rotation by \(\pi\) about the first color axis. The Weyl operator is

\[
(\mathcal W_{\mathcal R}f)(z,a,b)
=\bigl(U_F(w)\otimes\mathcal R^*(w)\bigr)f(-z,a,-b).
\tag{9}
\]

It normalizes the residual circle and hence preserves \(P_T\). Its square is the center action and equals one on the center-even sector. It commutes with the enlarged comparison form. The transformation of (6) is the same as for the physical fermion generators alone, because the external generators transform by the same adjoint rule.

On the zero-weight line of \(V_\ell\), the external factor in (9) is \((-1)^\ell\). One way to check the sign is the spin-\(\ell\) realization by degree-\(\ell\) spherical harmonics: the zero-weight vector is proportional to \(P_\ell(n_3)\), and the stated rotation replaces \(n_3\) by \(-n_3\). On the physical Cartan Clifford algebra, the color rotation sends all sixteen Cartan Majoranas to their negatives, implemented by Cartan fermion parity up to the phase of the accompanying fast vacuum. The combined physical ground-space map between \(z\) and \(-z\) is unitary and squares to one. Multiplication by \((-1)^\ell\) changes no local ground multiplicity.

For \(0<\delta<1\), set \(\gamma=1-\delta\). The actual exterior Dirichlet form, after the exact isometry, satisfies

\[
H^{\mathcal R,D}_{\eta,R,m}
\ge
-\frac14(\nabla^{\mathcal A})^2+m^2r^2
+\gamma H_{\rm fast}\otimes1
-\frac{C_{\eta,\delta}}{R^2}
\tag{10}
\]

on the joint \(P_T=1\), \(\mathcal W_{\mathcal R}=1\) subspace. The scalar \(C_{\eta,\delta}\) is exactly the representation-independent one in the global upper proof.

For completeness, its finite-bundle trace argument remains valid with both constraints retained. Project onto finitely many levels of a fixed-frequency isotropic fast oscillator, tensored with the complete physical fermion space and the external representation space. These projections commute with \(P_T\) and \(\mathcal W_{\mathcal R}\). Compressing the full kinetic form gives its compressed unitary-connection form plus the positive off-compression square; drop only that positive square on the constrained space. Fiber min–max bounds the compressed fiber heat by (8). Unitary Brownian parallel transport and Schatten Hölder then bound ordinary and Weyl-twisted traces, using their corresponding scalar endpoint kernels. The latter connects \(z\) to \(-z\), whose integral is at most \(2^{-9}\).

At each fixed external representation, boundedness of (6) on the exterior and fixed Hermite approximation give the same form core as in the upper source. The scalar and oscillator graph-norm convergence is unchanged. Lower semicontinuity of the positive trace on the joint constrained space passes the estimate to the complete fast fiber. No uniform-in-representation differentiation bound or convergence of signed twisted traces is required.

With

\[
\mathfrak c_{\mathcal R}(\beta,R,\gamma)
=256\sum_k r_{\mathcal R,k}
b_k(e^{-\gamma\beta\sqrt2R}),
\]

this proves

\[
\boxed{
Z^{\mathcal R,D}_{\eta,R,m}(\beta)
\le
\frac12e^{\beta C_{\eta,\delta}/R^2}
\mathfrak c_{\mathcal R}(\beta,R,\gamma)
\left\{[2\sinh(\beta m/2)]^{-9}+2^{-9}\right\}.
}
\tag{11}
\]

The slow scalar oscillator has the physical frequency \(m\). In particular the Weyl factor is exactly \(1/2\), independently of the sign on the external zero-weight line.

## Global upper estimate

Apply the gauge-invariant three-region IMS partition of the global upper source. It preserves every external sector. The valley piece obeys (11), with aperture and radius changed by the fixed constants there. The central and noncone pieces have the actual scalar lower bound
\(-\Delta/4+c|X|^4-C_R\). Dropping combined invariance costs exactly the finite factor \(2^{24}d_{\mathcal R,+}\). Their heat traces are bounded independently of \(m\), and the IMS scalar cost is independent of the representation.

Fixing the IMS radius proves (3). For the leading coefficient, keep the radius fixed while taking \(m\downarrow0\), then let it tend to infinity. The two bad-region contributions and the Weyl-twisted term vanish after multiplication by \(m^9\). The first line of (8) tends to \(256r_{\mathcal R,0}\). Consequently

\[
\limsup_{m\downarrow0}m^9Z_{\mathcal R}(\beta,m)
\le128\,r_{\mathcal R,0}\,\beta^{-9}.
\tag{12}
\]

This order uses a fixed finite external representation in (12). For the uniform coarse estimate (3), the second line of (8) instead supplies the dimension factor, with constants independent of the representation.

## Matching lower estimate

Use the physical lower trial in the half-space \(z_1>0\), with compact slow packets and the fixed fast cutoff \(|A|<1\). Tensor its full \(256\)-component fast ground frame with an orthonormal basis of \((\mathcal R^*)^T\). The seed is residual-circle invariant. Its gauge-equivariant extension uses \(U_F(g)\otimes\mathcal R^*(g)\) in place of \(U_F(g)\), and the same exact Jacobian and probability normalization.

This gives an exact isometry from \(256r_{\mathcal R,0}\)-component slow envelopes into \(\mathscr H_{\mathcal R}\). The only new form terms are color-orbit derivatives of the finite external representation. They have size \(C_{\mathcal R}/r\) after normalization by the orbit radius. The metric bound and the Cauchy parameter \(R^{-1/2}\) used in the lower source therefore give the same compressed estimate, with a constant depending on \(\mathcal R\):

\[
q[I_{\mathcal R,R}f]
\le\frac{1+C_{\mathcal R}R^{-1/2}}4\|\nabla f\|^2
+\int
\left[m^2|z|^2+C_{\mathcal R}R^{-3/2}
+C_{\mathcal R}m^2/R\right]|f(z)|^2\,dz.
\tag{13}
\]

The external factor changes no potential, fast oscillator, or Yukawa term. The estimate acts on the entire finite component space. Smooth compact packets avoid both the slow equator and the tube boundary, so the same exact singlet and form-domain arguments apply. There is no additional restriction to the \(+1\) eigenspace of the external Weyl sign on a fixed packet: the sign relates the packet to its antipodal representative. The half-space already selects one representative of each Weyl pair.

Rescale \(s=mz\) on each fixed compact half-space region and apply the Dirichlet-box phase-volume argument of the lower source. Its component factor \(256\) becomes \(256r_{\mathcal R,0}\), while the half-volume factor remains \(1/2\). Thus the cumulative count below \(u>0\) has lower coefficient \(128r_{\mathcal R,0}u^9/9!\), and

\[
\liminf_{m\downarrow0}m^9Z_{\mathcal R}(\beta,m)
\ge128\,r_{\mathcal R,0}\,\beta^{-9}.
\tag{14}
\]

One can pass from the count to (14) without any positivity assumption specific to a charged sector: integrate the count \(\#\{E\le u\}\) over \(u\ge0\) against \(\beta e^{-\beta u}\). Its contribution from a negative eigenvalue is one and is bounded by that eigenvalue's true Boltzmann weight. Combining (12) and (14) proves (4).

## Actual penalized trace

The known singlet asymptotic and (3) imply the second assertion of (5). For small mass the denominator is bounded below by a positive multiple of \(m^{-9}\); on the remaining compact mass interval use scalar-mass monotonicity and \(Z_0(\beta,1)>0\).

More generally, if nonnegative weights \(a_\ell\), independent of \(m\), satisfy \(\sum_\ell d_\ell a_\ell<\infty\), (3) and (5) justify dominated convergence:

\[
\boxed{
\lim_{m\downarrow0}
\frac{\sum_{\ell\ge0}a_\ell Z_\ell(\beta,m)}
{Z_0(\beta,m)}
=\sum_{\ell\ge0}a_\ell.
}
\tag{15}
\]

This applies to ordinary Casimir penalties, to highest-weight penalties, and to an actual fixed auxiliary fast pairing whenever its full weighted representation trace is finite.

For the inverse-dimension highest-weight penalty specifically, \(h(\ell)=\ell\), and the two-block degree lower bound is \(2h(\ell)\). Hence, for every \(s>0\),

\[
\boxed{
\lim_{m\downarrow0}
\frac{1}{Z_0(\beta,m)}
\sum_{\ell=0}^\infty
\frac{e^{-2s\ell}}{2\ell+1}Z_\ell(\beta,m)
=
\sum_{\ell=0}^\infty\frac{e^{-2s\ell}}{2\ell+1}
=e^s\operatorname{arctanh}(e^{-s}).
}
\tag{16}
\]

The quantity inside the limit is a normalized actual charged BFSS multiplicity sum on the full coordinate space. For every \(0<m\le1\), the unnormalized sum \(\sum_{\ell\ge0}e^{-2s\ell}Z_\ell(\beta,m)/(2\ell+1)\) is at most \(K_\beta Z_0(\beta,m)/(1-e^{-2s})\), with \(K_\beta\) independent of \(m\) and \(s\).

For example, if a fixed fast reference has weights \(w_\ell(s)\) in the dual integer-spin types and \(\sum_\ell d_\ell w_\ell(s)<\infty\), the exact Gauss pairing satisfies
\(\lim_{m\downarrow0}\sum_\ell Z_\ell(\beta,m)w_\ell(s)/Z_0(\beta,m)=\sum_\ell w_\ell(s)\).
The surviving factor is the sum of fast multiplicities, not merely its singlet multiplicity.

## Fixed ambient coefficient

For an isolated rank-two internal block whose kinetic and quartic coefficients use a fixed ambient \(N\ge2\), put \(a=(2/N)^{1/3}\). Scalar dilation commutes with all gauge projections and gives exactly

\[
H_{2\mid N,m}^{\rm amb}
\simeq a H_{2,m/a}^{\rm amb}.
\tag{17}
\]

Therefore (4) has the same coefficient \(128r_{\mathcal R,0}\beta^{-9}\) at every fixed ambient \(N\): the mass and inverse-temperature dilation factors cancel. The relative limits (5), (15), and (16) also remain valid at fixed \(N\). Their coarse constants may depend on \(\beta a\), so this observation supplies no estimate uniform as \(N\to\infty\).

## Two-plus-one reference pairing

There is an explicit consequence for the canonical rank-two internal block with ambient coefficient three, coupled to the exact \((2,1)\) reference fast representation of [the Gauss heat theorem](two-block-gauss-heat.md). This is a tensor-product model with residual projection; it is not an equality with the physical rank-three tube Hamiltonian.

Here \(H=S(U(2)\times U(1))\cong U(2)\). Let \(w_\ell(q)\) denote the reference fast multiplicity in the relative-central-neutral spin-\(\ell\) type, with \(q\in(0,1)\) the excitation fugacity. For \(u>0\), let \(Z_{\ell,2\mid3}(u,m)\) be the complete rank-two internal multiplicity trace. The exact projected tensor-product trace is

\[
\mathcal Z_{2+1}(u,q,m)
=\sum_{\ell\ge0}
Z_{\ell,2\mid3}(u,m)\,w_\ell(q).
\tag{18}
\]

Its full fast trace is finite and bounds \(\sum_\ell d_\ell w_\ell(q)\), so (15) applies. Every central-neutral integer-spin representation has a one-dimensional zero-weight subspace under the maximal torus \(T_H\). A relatively charged type has no vector fixed by \(T_H\). Hence

\[
\lim_{m\downarrow0}
\frac{\mathcal Z_{2+1}(u,q,m)}{Z_{0,2\mid3}(u,m)}
=\sum_{\ell\ge0}w_\ell(q)
=\operatorname{Tr}_{\mathcal F_{\rm fast}^{T_H}}q^{Q_{\rm ref}}.
\tag{19}
\]

The two weights of \(W=\operatorname{Hom}(\mathbb C,\mathbb C^2)\) are independent characters of this two-dimensional torus. Thus torus invariance separately balances positive and negative occupation in each weight. Define

\[
c_j=[x^j]\left(\frac{1+x}{1-x}\right)^8,
\qquad
A(q)=\sum_{j\ge0}c_j^2q^{2j}.
\]

The two weight factors are independent copies, and therefore

\[
\boxed{
\lim_{m\downarrow0}
\frac{\mathcal Z_{2+1}(u,q,m)}{Z_{0,2\mid3}(u,m)}
=A(q)^2
=1+512q^2+O(q^4).
}
\tag{20}
\]

The full fast singlet factor instead begins \(1+256q^2+O(q^4)\), as computed in [the balanced fast character](balanced-fast-character.md). The extra \(256q^2\) comes from the adjoint internal sector. More generally the difference between the limiting factor in (20) and the fast singlet factor is \(\sum_{\ell\ge1}w_\ell(q)\ge256q^2\). Thus at every fixed \(q>0\), replacing this exact reference-coupled Gauss trace by \(Z_{0,2\mid3}\) times only the fast singlet factor does not have relative error tending to zero with mass. Actual canonical charged internal sectors survive this fixed-rank infrared limit. This obstruction does not exclude an upper bound with an additional nonvanishing factor, nor does it assert a matching asymptotic for the physical interacting rank-three tube.

## Scope and verification

This is an actual full-amplitude, fixed-rank charged heat theorem. It is stronger than a bounded internal amplitude comparison or a charged finite-ball estimate. The exact charge-summed infrared limit uses both the fixed-representation leading coefficient and a separate dimension-uniform coarse bound. It does not discard charged sectors or assume interacting path positivity.

No intercluster interaction, higher-rank collision cover, rank-uniform recurrence, or prescribed rank-first thermal limit is controlled here. The [independent full-source review](su2-charged-infrared-review.md) checked all twenty equations, the two inherited global constructions, the exact residual projection, external Weyl sign, uniform coarse bound, lower isometry, charge summation, ambient dilation, and reference-pairing factor. A prose normalization after (16) was corrected during that audit. Direct series checks verified the first coefficients of \(A\) and \(A^2\) and the inverse-dimension sum. Equation order, local links, math delimiters, whitespace, and raw control bytes passed final validation.
