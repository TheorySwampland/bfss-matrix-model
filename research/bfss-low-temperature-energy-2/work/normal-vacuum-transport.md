# Equivariant transport of the physical normal vacuum

The unique frozen physical fast vacuum over a sufficiently small noncommuting block tube has a residual-gauge-equivariant trivialization. Both its intrinsic quantum metric and the derivative of a concrete radial Kato section have a rank-uniform bound. The latter includes the phase of the fermion determinant line: its Berry curvature need not be declared zero. A partial-trace estimate controls that phase without squaring the number of fast modes.

For a local rank \(n\) split at ambient coupling \(N\), the summed internal-coordinate derivative cost is at most \(Cn\Delta/(Ng^2)\), where \(\Delta=n^2-\sum_pn_p^2\) and \(g\) is the minimum scalar center separation. This is a vacuum-only result. It does not estimate a connection on arbitrary oscillator levels, identify the exact moving-slice kinetic operator, or factor a full heat trace.

The [entry](../ENTRY.md) and [input authority](../input/README.md) were read in full. The physical frozen operator is the one derived in [physical normal quadratic heat](physical-normal-quadratic-heat.md). The Markdown style skill was applied. This new deduction has not undergone independent review.

## Setup

Fix labelled scalar centers \(c_p\in\mathbb R^9\), child ranks \(n_p\), and

\[
n=\sum_pn_p\le N,\qquad
r_{pq}=|c_p-c_q|>0,\qquad
g=\min_{p<q}r_{pq},\qquad
\Delta=2\sum_{p<q}n_pn_q.
\tag{1}
\]

The real slow coordinate space is

\[
\mathcal B=\bigoplus_p\bigl(\operatorname{Herm}_0(n_p)\bigr)^9,
\qquad
|dB|^2=\sum_{p,I}\operatorname{Tr}(dB_{p,I})^2.
\tag{2}
\]

Work on the star-shaped tube

\[
\|B_{p,I}\|_{\rm op}+\|B_{q,I}\|_{\rm op}
\le\varepsilon r_{pq},
\qquad 0<\varepsilon\le10^{-2},
\tag{3}
\]

with fixed centers. Derivatives below are taken in an open neighborhood satisfying a slightly relaxed version of (3), or at interior points. Boundary values follow by continuity.

For one oriented pair \(p<q\), write \(E_{pq}=\operatorname{Hom}(\mathbb C^{n_q},\mathbb C^{n_p})\), \(d_{pq}=n_pn_q\), and

\[
D_I=(c_{p,I}-c_{q,I})I+L_{B_{p,I}}-R_{B_{q,I}},
\quad
Gv=(D_Iv)_I,
\quad M=G^*G,
\quad P=I-GM^{-1}G^*.
\tag{4}
\]

Let \(\mathcal H_{pq}=\operatorname{ran}P\subset E_{pq}^9\). Its complex dimension is \(8d_{pq}\); its realification has dimension \(16d_{pq}\). Define

\[
\mathsf C_{IJ}=[D_I,D_J],\qquad
T=I_9\otimes M+2\mathsf C,
\qquad
A=P T P\big|_{\mathcal H_{pq}},
\qquad h=\sum_I\Gamma^I\otimes D_I.
\tag{5}
\]

The bosonic frequency matrix is \(\Omega=(A+m^2I)^{1/2}\), where any fixed \(m\ge0\) is allowed. The scalar regulator remains the original positive quadratic term; no energy subtraction is made. The fermion vacuum is the Slater determinant of the negative band of \(h\), in the pair representation with \(16d_{pq}\) complex fermion modes.

Condition (3) implies, with universal constants,

\[
\frac r2\le s_{\min}(G)\le\|G\|\le2r,
\qquad
\frac{r^2}{4}I\preceq A\preceq4r^2I,
\qquad
\operatorname{spec}h\cap(-ar,ar)=\varnothing,
\quad a=1-9\varepsilon\ge0.91,
\tag{6}
\]

where \(r=r_{pq}\). The sharper estimates in the physical quadratic note imply the bosonic bounds. The fermionic bound also follows directly from \(h=h_0+V\), \(h_0=\Gamma\cdot(c_p-c_q)\otimes I\), and \(\|V\|\le9\varepsilon r\). The negative band has rank \(8d_{pq}\) throughout the tube. Consequently the full frozen fast ground is unique.

Let \(K=S(\prod_pU(n_p))\), with its original action on the offblock Clifford module and its conjugation action on \(B\). At \(B=0\), choose the usual normalized \(K\)-invariant fast vacuum \(u_0\). Its invariance includes the fermion normal-ordering character. Filling eight of the sixteen spin modes for every pair color cancels that character; the bosonic Gaussian is invariant.

## Result

There is a smooth normalized section \(u(B)\) of the frozen vacuum line such that

\[
u(kBk^{-1})=\mathcal U(k)u(B),\qquad k\in K.
\tag{7}
\]

Its bosonic normal planes are identified by radial Kato transport from \(B=0\). Its fermion phase is fixed by radial Kato transport of the negative spectral projector. In this fixed bosonic reference space, let \(\partial_j\) be the ordinary derivatives along a trace-orthonormal real basis of (2). There is a universal constant \(C\), independent of all ranks, center-gap ratios, \(N\), and \(m\ge0\), such that

\[
\boxed{
\begin{aligned}
\sum_j\|\partial_j u(B)\|^2
&\le C\sum_{p<q}\frac{n_pn_q(n_p+n_q)}{r_{pq}^2}
 +C\varepsilon^2\sum_p n_p
 \left(\sum_{q\ne p}\frac{n_q}{r_{pq}}\right)^2\\
&\le C\frac{n\Delta}{g^2}.
\end{aligned}
}
\tag{8}
\]

The same bound holds if derivatives are taken using the natural orthogonal normal-bundle connection. The intrinsic quantum metric has the stronger first term alone:

\[
\boxed{
\sum_j\left(\|\nabla_j u\|^2-|\langle u,\nabla_j u\rangle|^2\right)
\le C\sum_{p<q}\frac{n_pn_q(n_p+n_q)}{r_{pq}^2}.
}
\tag{9}
\]

The left side of (8), multiplied by \(1/(2N)\), is therefore at most \(Cn\Delta/(Ng^2)\). This coefficient uses the inherited ambient kinetic normalization, not \(1/(2n)\).

## Normal-plane transport

Consider one pair and a slow variation \(\delta B\). Set

\[
x^2=\sum_I\|\delta D_I\|_{\rm HS}^2
=\|\delta G\|_{\rm HS}^2.
\tag{10}
\]

Here and below pair Hilbert–Schmidt norms are complex norms; realification changes only a fixed factor two. Differentiating \(P=I-G(G^*G)^{-1}G^*\), or using the pseudoinverse of \(G\), gives

\[
\delta P=-P\,\delta G\,G^\dagger
 -(G^\dagger)^*\delta G^*P,
\qquad
\|\delta P\|_{\rm HS}\le C\frac{x}{r}.
\tag{11}
\]

Along the path \(tB\), let \(P_t=P(tB)\) and solve

\[
\dot W_t=[\dot P_t,P_t]W_t,\qquad W_0=I.
\tag{12}
\]

Then \(W_tP_0W_t^*=P_t\). On the realified normal coordinates this is orthogonal transport. The endpoint \(W=W_1\) gives the promised normal-plane identification.

The derivative of this particular endpoint map also satisfies

\[
\|\delta W\|_{\rm HS}\le C\frac{x}{r}.
\tag{13}
\]

For completeness, write \(G_t=G_0+tZ\). The tube gives \(\|Z\|\le3\varepsilon r\). Product differentiation of (4), using \(\delta(M^{-1})=-M^{-1}(\delta M)M^{-1}\), gives the two uniform bounds

\[
\|dP_G[E]\|_{\rm HS}\le C\frac{\|E\|_{\rm HS}}r,
\qquad
\|d^2P_G[E,Z]\|_{\rm HS}
\le C\frac{\|E\|_{\rm HS}\|Z\|}{r^2}.
\tag{14}
\]

Each differentiated product has one Hilbert–Schmidt factor and all other factors bounded in operator norm; (6) supplies every inverse bound. Thus \(\delta P_t=dP_{G_t}[t\delta G]\) and

\[
\delta\dot P_t
=dP_{G_t}[\delta G]
+d^2P_{G_t}[t\delta G,Z]
\tag{15}
\]

are bounded in Hilbert–Schmidt norm by \(Cx/r\). Differentiating (12) and using the unitarity of \(W_t\) now proves (13). This argument uses the pair gap alone and requires no bound on ratios between different \(r_{pq}\).

## Bosonic Gaussian derivative

Use the orthogonal normal connection \(\nabla=P\,d\) on \(\mathcal H_{pq}\). The covariant derivative of the compressed Hessian is

\[
\nabla A
=P(\delta T)P+P(\delta P)TP+PT(\delta P)P.
\tag{16}
\]

The two terms containing \(\delta P\) are retained: \(T\) need not preserve the normal plane. Direct differentiation of (5), followed by (6) and (11), gives

\[
\|\delta M\|_{\rm HS}\le Crx,
\qquad
\|\delta\mathsf C\|_{\rm HS}\le Crx,
\qquad
\|\nabla A\|_{\rm HS}\le Crx.
\tag{17}
\]

For example, if \(a_I=\|D_I\|\), the commutator derivative obeys

\[
\|\delta\mathsf C\|_{\rm HS}
\le4\left(\sum_Ia_I^2\right)^{1/2}x,
\qquad
\left(\sum_Ia_I^2\right)^{1/2}\le(1+3\varepsilon)r.
\tag{18}
\]

The Sylvester equation

\[
\Omega\nabla\Omega+(\nabla\Omega)\Omega=\nabla A
\tag{19}
\]

implies \(\|\nabla\Omega\|_{\rm HS}\le Crx/\sqrt{r^2+m^2}\). The normalized real Gaussian is

\[
u_{\rm b}(Y)
=\det\left(\frac{N\Omega}{\pi}\right)^{1/4}
 \exp\left(-\frac N2\langle Y,\Omega Y\rangle\right).
\tag{20}
\]

Gaussian integration gives the exact formulas

\[
\langle u_{\rm b},\nabla u_{\rm b}\rangle=0,
\qquad
\|\nabla u_{\rm b}\|^2
=\frac18\operatorname{Tr}_{\mathbb R}
\left(\Omega^{-1/2}(\nabla\Omega)\Omega^{-1/2}\right)^2
\le C\frac{x^2}{r^2}.
\tag{21}
\]

The factor \(N\) cancels in this normalized derivative. Increasing \(m\) only improves the bound.

In the fixed reference plane, the Hessian is \(\widetilde A=W^*AW|_{\mathcal H_0}\). Equations (13) and (17) yield \(\|\delta\widetilde A\|_{\rm HS}\le Crx\), so (21) holds for the ordinary derivative of the pulled-back Gaussian as well. Equivalently, the connection in this frame is a real skew matrix \(J\) satisfying \(\|J\|_{\rm HS}\le Cx/r\). Its induced rotation generator on the Gaussian has squared norm

\[
\frac18\operatorname{Tr}_{\mathbb R}
\left(\Omega^{-1/2}[\Omega,J]\Omega^{-1/2}\right)^2
\le C\|J\|_{\rm HS}^2
\le C\frac{x^2}{r^2}.
\tag{22}
\]

The frequency condition number is uniformly bounded by (6), also for arbitrary \(m\ge0\). Thus the rotation associated with this normal-plane trivialization is included at the vacuum level. The bosonic Berry connection vanishes in either convention because the Gaussian and its orthogonal transport are real and normalized.

## Fermion quantum metric

Let \(\Pi=1_{(-\infty,0)}(h)\). On a pair, the fermion vacuum has

\[
g_{\rm f}(\delta B,\delta B)
=\operatorname{Tr}\bigl(\Pi(\delta\Pi)^2\bigr)
=\frac12\|\delta\Pi\|_{\rm HS}^2.
\tag{23}
\]

This follows by differentiating a normalized wedge of occupied vectors: only replacements of one occupied vector by one unoccupied vector survive after projecting off the vacuum line. In the negative-positive decomposition of \(h\), the offdiagonal block of \(\delta\Pi\) solves a Sylvester equation with spectral denominator at least \(2ar\). Therefore

\[
\|\delta\Pi\|_{\rm HS}^2
\le\frac{\|\delta h\|_{\rm HS}^2}{4a^2r^2},
\qquad
\|\delta h\|_{\rm HS}^2
=16\sum_I\|\delta D_I\|_{\rm HS}^2=16x^2,
\tag{24}
\]

where the last equality uses \(\operatorname{Tr}(\Gamma^I\Gamma^J)=16\delta_{IJ}\). Hence \(g_{\rm f}\le Cx^2/r^2\). This is the ordinary pair Slater metric; no additional Majorana doubling is applied.

## Radial fermion phase

Choose the one-particle unitary \(V_t\) solving

\[
\dot V_t=[\dot\Pi_t,\Pi_t]V_t,
\qquad V_0=I,
\qquad \Pi_t=1_{(-\infty,0)}(h(tB)).
\tag{25}
\]

Its exterior-power implementation applied to the scalar-center vacuum defines a smooth normalized fermion section. It is parallel along every radial path, since the occupied trace of \([\dot\Pi_t,\Pi_t]\) vanishes. The resulting Berry one-form \(\mathcal A=i\langle u_{\rm f},du_{\rm f}\rangle\) is in radial gauge.

Let \(L_t=d\Pi_{h(tB)}\) be the Fréchet derivative of the spectral projector. It is self-adjoint as a linear map for the Hilbert–Schmidt pairing; this follows either from its real symmetric divided-difference kernel or from its offdiagonal Sylvester formula. For every Hermitian \(E\), that formula also gives

\[
\|L_t(E)\|_{\rm op}\le\frac{\|E\|_{\rm op}}{2ar}.
\tag{26}
\]

Set \(V=h(B)-h(0)\), so \(\|V\|\le9\varepsilon r\). The fermion Berry curvature is

\[
\begin{aligned}
\mathcal F_{tB}(B,\delta B)
&=i\operatorname{Tr}\bigl(\Pi_t[L_t(V),L_t(\delta h)]\bigr)\\
&=\operatorname{Tr}(T_t\delta h),
\qquad
T_t=L_t\bigl(i[\Pi_t,L_t(V)]\bigr).
\end{aligned}
\tag{27}
\]

The derivative \(L_t(V)\) is off diagonal relative to \(\Pi_t\), and consequently \(\|[\Pi_t,L_t(V)]\|=\|L_t(V)\|\). Equation (26) gives

\[
\|T_t\|\le\frac{9\varepsilon}{4a^2r}.
\tag{28}
\]

The radial-gauge identity is

\[
\mathcal A_B(\delta B)
=\int_0^1t\,\mathcal F_{tB}(B,\delta B)\,dt
=\operatorname{Tr}(R_{pq}\delta h_{pq}),
\qquad
\|R_{pq}\|\le\frac{9\varepsilon}{8a^2r_{pq}}.
\tag{29}
\]

The factor \(t\) is the homotopy factor for a two-form. Both arguments \(B,\delta B\) in the integrand are fixed tangent vectors at \(tB\); thus the radial mass variation in (27) is \(V\), not \(tV\). Changing the Berry sign convention changes the signs of (27)–(29), with no effect on the bounds.

The useful estimate is obtained by summing pair phases before taking coordinate squares. For a fixed block \(p\), spatial index \(I\), and a trace-orthonormal traceless Hermitian generator \(T^a_p\), the contribution from a pair \(pq\) to \(\mathcal A_{p,I,a}\) is the trace pairing of \(T^a_p\) with a partial trace of \(R_{pq}\Gamma^I\). The spin and partner-color trace has dimension \(16n_q\), so its operator norm is at most \(C\varepsilon n_q/r_{pq}\). A right-action variation has an irrelevant sign and transpose. Parseval in the traceless Hermitian block basis gives

\[
\boxed{
\sum_j|\mathcal A_j|^2
\le C\varepsilon^2\sum_pn_p
\left(\sum_{q\ne p}\frac{n_q}{r_{pq}}\right)^2
\le C\varepsilon^2 n\sum_{p\ne q}\frac{n_pn_q}{r_{pq}^2}.
}
\tag{30}
\]

Indeed, \(\sum_a|\operatorname{Tr}(T_p^a S)|^2\le\|S\|_{\rm HS}^2\le n_p\|S\|^2\), and weighted Cauchy–Schwarz gives \((\sum_qn_q/r_{pq})^2\le(n-n_p)\sum_qn_q/r_{pq}^2\). This is the step that avoids a spurious \(\Delta^2\) phase cost. No vanishing-curvature assertion is needed.

## Internal coordinate sum and equivariance

For a trace-orthonormal generator in block \(p\), the pair variation \(\delta D_I=L_{T_p^a}\) has Hilbert–Schmidt norm squared \(n_q\). For a generator in block \(q\), \(\delta D_I=-R_{T_q^a}\) has squared norm \(n_p\). Thus the exact pair coordinate sum is

\[
\sum_jx_{pq,j}^2
=9\bigl[n_q(n_p^2-1)+n_p(n_q^2-1)\bigr]
\le9n_pn_q(n_p+n_q).
\tag{31}
\]

The quantum metric of a normalized tensor product is the sum of its factor metrics, while its Berry one-form is the sum of its factor one-forms. Combining (21), (23)–(24), (30), and (31) proves (8) and (9). For the coarse estimate, use \(n_p+n_q\le n\), \(r_{pq}\ge g\), and (1).

All projectors and Hessians transform covariantly under \(K\). The radial path \(tB\) is also equivariant because the scalar center is fixed by \(K\). Uniqueness of the initial-value problems (12) and (25) makes their endpoint transports equivariant. Positive normalization makes the transported bosonic Gaussian equivariant, and the original Clifford action, including its constant normal-ordering character, commutes with the fermion transport in the required covariant sense. Applying the combined transport to the \(K\)-invariant \(u_0\) proves (7).

In particular the stabilizer of any \(B\) fixes the chosen vector \(u(B)\). More generally multiplication by \(u(B)\) intertwines the residual \(K\)-action on slow states with the joint action on slow and fast states. The assertion is an equivariance statement over the base; it does not assert that every fixed noncentral fiber carries a separate full-\(K\) action.

## Kinetic meaning and boundary

For a scalar slow amplitude \(f\) in the chosen reference bundle, the exact product rule is

\[
\sum_j\|\partial_j(fu)\|^2
=\sum_j|\partial_jf-i\mathcal A_jf|^2
 +|f|^2\sum_jg_{{\rm vac},jj}.
\tag{32}
\]

The same formula holds for the natural normal connection. Consequently the vacuum-compressed model kinetic form has a Born–Huang scalar bounded by the first term of (8) divided by \(2N\), and its concrete radial gauge also has the bounded Berry potential (30). For example, elementary quadratic-form comparison with an ordinary slow derivative costs at most a fixed multiple of \(n\Delta/(Ng^2)\), together with any explicitly chosen kinetic relative factor. The original scalar vacuum energy remains in the compressed Hamiltonian; the transport does not alter it.

This establishes the vacuum part of a moving frozen-normal construction. The exact BFSS slice has additional coordinate metric, orbit, and Jacobian terms, and normal derivatives interact with those terms. They are not identified with (32) here. Likewise a fast Fock-space connection can grow with excitation level even though its action on this single vacuum obeys (8). Neither a bound on all levels nor a joint slow-fast heat comparison follows from this lemma.
