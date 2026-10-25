# SU(3) coercive observation return

Date: 2026-10-25. Batch: 101. The growing physical observation is reduced to its full core and a shrinking low-commutator valley at the original active height. A single physical Dirichlet problem on the complementary unbounded coercive region gives a local inverse and an exponentially small source. Reinjection of that source uses the unrestricted full resolvent, so every unknown point and continuous branch remains. Deleting that entire observation region, including its mixed terms, changes the complete positive Lorentzian observation by less than one quarter of the capture margin. The remaining exterior commutator ratio is \(O(\sqrt{\log(2p)/p})\), with \(p=1+M\).

The research [entry](../ENTRY.md) was read fully, together with the current [status](../STATUS.md) and its first next step. The physical potential, commutator derivative and exceptional-set normalization are accepted from [numerical physical cover](su3-numerical-physical-cover.md). The capture radius, margin and active height are those used after [linear energy capture](su3-linear-energy-capture.md). This note does not repeat the fixed-core angular shield, radial escape law, old eigenfield exceptional-tail estimate or direct global fast-return estimate. Its new object is the actual full physical resolvent on arbitrary sources in a growing observation region, followed by its positive mixed-block estimate. The companion [regular shape current](su3-regular-shape-current.md) addresses a different remaining valley transition. These deductions await independent review.

## Physical potential coordinate

Use the full gauge-singlet SU(3) Hamiltonian, with every ordinary type, Clifford component and child branch,

\[
H=-\frac12\Delta+V+F,\qquad
V\ge0,\qquad \|F(X)\|\le28\rho,\qquad
\rho=|X|,\quad X\in\mathbb R^{72}.
\tag{1}
\]

For the commutator tuple \(\mathcal F(X)=([X_i,X_j]_{\mathbb R})_{i<j}\), put

\[
\kappa=|\mathcal F|,\qquad
\kappa^2=2V,\qquad
q(X)=\frac{\kappa(X)}{\rho},\quad q(0)=0.
\tag{2}
\]

Thus \(q^2\) is the original scalar potential gate. The accepted finite-dimensional bounds are
\(\|D\mathcal F\|\le2\rho\), \(\|D^2\mathcal F\|\le2\), and \(\kappa\le\sqrt2\rho^2\). Consequently

\[
\boxed{
|Dq|\le4,\qquad
\|D^2q\|_{\rm op}\le16\left(\frac1q+\frac1\rho\right)
\quad(q>0,\ \rho>0).
}
\tag{3}
\]

For the second bound, differentiation of the norm gives
\(\|D^2\kappa\|\le4\rho^2/\kappa+2\), and the quotient contributes at most \(4/\rho+2\kappa/\rho^3\). The larger constants in (3) cover their sum. The first bound extends across \(\kappa=0\) in the Lipschitz sense and across the origin by continuity. Hence \(q\) is globally \(4\)-Lipschitz. All these functions are gauge and spatial-rotation invariant.

Fix parameters

\[
0<a\le1,\qquad p=1+M,\quad M\ge1,\qquad R\ge1,
\qquad a^2R\ge2^{12},\qquad a^2R^2\ge2^8p,
\tag{4}
\]

and define the literal physical sets

\[
\Omega_{R,a}=\{\rho>R/2,\ q>a/2\},
\qquad
\mathcal E_{R,a}=\{\rho\ge R,\ q\ge a\}.
\tag{5}
\]

The second set is the observation region. No upper radial bound is imposed; the theorem therefore applies directly after intersection with the growing capture ball, without a dyadic sum.

## One physical Dirichlet gap

Let \(H_D\) be the Friedrichs Dirichlet operator of the original physical differential expression on \(\Omega_{R,a}\). Its domain is defined by the closed physical form; no smoothness of the boundary level set is required. For \(E\le M\), let \(k_E=q_{H_D}-E\|\cdot\|^2\).

On this domain \(V=q^2\rho^2/2\ge a^2\rho^2/8\). The onset (4) gives \(28\rho+M\le a^2\rho^2/16\). Hence

\[
\boxed{
k_E[u]\ge\frac12\|\nabla u\|^2
+\frac{a^2}{16}\|\rho u\|^2
\ge\frac12\|\nabla u\|^2+\mu^2\|u\|^2,
\qquad \mu=\frac{aR}{8}.
}
\tag{6}
\]

For the linear term, \(a^2\rho^2/32\ge(a^2R/64)\rho\ge64\rho\ge28\rho\). A second copy obeys \(a^2\rho^2/32\ge a^2R^2/128\ge2p\ge M\). These two bounds pay the stated half of the potential. The complete Yukawa term is included before the coercive bound.

Let \(\chi\) be any real physical multiplication contraction supported in \(\mathcal E_{R,a}\); characteristic functions are allowed. For

\[
z=E+i\zeta,\qquad E\in[M/2,M],\quad0<\zeta\le1,
\qquad
R_D(z)=(H_D-z)^{-1},\qquad g=R_D(z)\chi f,
\tag{7}
\]

the gap gives

\[
\|g\|\le\mu^{-2}\|f\|,
\qquad
\|\nabla g\|\le\sqrt2\,\mu^{-1}\|f\|.
\tag{8}
\]

Only the artificial Dirichlet response uses the restriction (5). The final response below is the full physical one.

## Distance from the actual source

Set \(d(X)=\operatorname{dist}(X,\mathcal E_{R,a})\). This is an invariant \(1\)-Lipschitz function. For \(s\ge0\), let \(t(s)=\|\mathbf1_{\{d\ge s\}}g\|^2\). Choose a Lipschitz cutoff \(\eta\) which is zero for \(d\le s\), one for \(d\ge s+\ell\), and satisfies \(|D\eta|\le\ell^{-1}\).

Its source pairing vanishes. The actual weak equation, with its imaginary part removed by taking the real part, gives

\[
k_E[\eta g]=\frac12\|D\eta\,g\|^2.
\tag{9}
\]

The multiplier preserves the full Dirichlet form domain on the unbounded region. In particular no condition at infinity is introduced in this calculation.

Take \(\ell=2/\mu\). Equations (6) and (9) imply

\[
\mu^2t(s+\ell)
\le\frac{\mu^2}{8}\bigl(t(s)-t(s+\ell)\bigr),
\qquad
t(s+\ell)\le\frac19t(s).
\tag{10}
\]

Iteration and monotonicity therefore give, for every \(D>0\),

\[
\boxed{
\|\mathbf1_{\{d\ge D\}}g\|
\le3e^{-\mu D/2}\|g\|.
}
\tag{11}
\]

Indeed there are \(\lfloor\mu D/2\rfloor\) full collars and \(3^{-\lfloor\mu D/2\rfloor}\le3e^{-\mu D/2}\). This is an estimate for the actual physical source in (7), with no angular or child resolution.

## Literal cutoff source

Choose a fixed smooth switch \(h\), zero below zero and one above one, with \(|h'|\le3\), \(|h''|\le12\), and set

\[
\theta(X)
=h(8\rho/R-5)\,h(8q/a-5).
\tag{12}
\]

It is one on \(\mathcal E_{R,a}\), and vanishes on a neighborhood of the boundary of \(\Omega_{R,a}\). Its extension by zero is smooth: the radial factor removes the origin, and the potential factor is constant zero near \(\kappa=0\). Equation (3), with the actual dimension \(72\), gives the sufficient bounds

\[
|D\theta|\le2^8a^{-1},
\qquad
|\Delta\theta|\le2^{20}a^{-2}.
\tag{13}
\]

On the potential transition, \(q\ge5a/8\) and \(\rho\ge5R/8\), so \(|\Delta q|\le2^{13}/a\). Together with the two switch derivatives, this bounds that contribution to \(\Delta\theta\) by \(2^{18}/a^2\). The radial Laplacian and the product cross term fit (13).

Every point in the derivative support of \(\theta\) has either \(\rho\le3R/4\) or \(q\le3a/4\). Since \(q\) is \(4\)-Lipschitz, its distance from \(\mathcal E_{R,a}\) is at least

\[
\min\{R/4,a/16\}=a/16.
\tag{14}
\]

For a derivative estimate, take an invariant Lipschitz multiplier equal to zero for \(d\le a/32\), one for \(d\ge a/16\), with gradient at most \(32/a\). Equations (6) and (9) then imply

\[
\|\nabla g\|_{\operatorname{supp}D\theta}
\le\frac{32}{a}\|\mathbf1_{\{d\ge a/32\}}g\|.
\tag{15}
\]

The same estimate covers the support of \(\Delta\theta\). Extend \(v=\theta g\) by zero to the full physical space. Its exact source is

\[
(H-z)v=\chi f+r(z)f,
\qquad
r(z)f=[H,\theta]g
=-D\theta\cdot\nabla g-\frac12(\Delta\theta)g.
\tag{16}
\]

The cutoff field lies in the full physical form domain, and its displayed source is in \(L^2\). Thus it lies in \(D(H)\) by the associated-operator definition. No boundary conormal is dropped: \(\theta\) vanishes before the artificial boundary.

Using (8), (11), (13)--(15) yields the full-source bound

\[
\boxed{
\|r(z)\|\le\epsilon_{R,a},
\qquad
\epsilon_{R,a}
=2^{28}a^{-4}R^{-2}
\exp\!\left(-\frac{a^2R}{512}\right).
}
\tag{17}
\]

Before substituting \(\mu^{-2}=64a^{-2}R^{-2}\), the bound is \(2^{22}a^{-2}\mu^{-2}e^{-\mu a/64}\). Both ordered terms in the commutator (16) are included. There is no derivative assumption on the observed source \(f\).

## Full physical positive observation

Let \(R_H(z)=(H-z)^{-1}\). The literal unrestricted reinjection is

\[
\chi R_H(z)\chi
=\chi(H_D-z)^{-1}\chi-\chi R_H(z)r(z).
\tag{18}
\]

Every exterior return, unknown physical point state and child continuum remains in the last term. The full selfadjoint bound \(\|R_H(z)\|\le\zeta^{-1}\) gives

\[
\|\chi R_H(z)\chi\|
\le\mu^{-2}+\frac{\epsilon_{R,a}}{\zeta}.
\tag{19}
\]

For the point-exclusion observation, it is better to keep the imaginary part. Define the actual positive contraction

\[
B_\zeta(E)
=\zeta\,\operatorname{Im}R_H(E+i\zeta)
=\zeta^2\bigl((H-E)^2+\zeta^2\bigr)^{-1},
\qquad 0\le B_\zeta(E)\le1.
\tag{20}
\]

The direct Dirichlet term in (18) has positive imaginary part
\(\zeta\chi R_D(z)^*R_D(z)\chi\). The error in (18), after multiplication by \(\zeta\), has norm at most \(\epsilon_{R,a}\). Consequently

\[
\boxed{
0\le\chi B_\zeta(E)\chi\le\delta_{R,a,\zeta}\,1,
\qquad
\delta_{R,a,\zeta}=\zeta^2\mu^{-4}+\epsilon_{R,a}.
}
\tag{21}
\]

This is a bound for arbitrary physical inputs in the actual growing high-potential observation. It includes the complete retained feedback into that observation; it is not merely the direct fast summand of a Feshbach formula.

## Both mixed observation terms

Let \(X\) be any real physical multiplication contraction, including \(X=\mathbf1_{B_{\widehat R_M}}\). Define the orthogonal multiplication projections

\[
P_{\rm e}=\mathbf1_{\mathcal E_{R,a}},
\qquad
P_{\rm v}=1-P_{\rm e}.
\tag{22}
\]

The label \({\rm v}\) retains both the full interior core and the low-commutator exterior; it is not a channel or point-spectral projection. Apply (21) to \(XP_{\rm e}\). Positivity of (20) bounds each mixed block by the product of its two positive square-root norms, and \(\|XP_{\rm v}B_\zeta P_{\rm v}X\|\le1\). Hence

\[
\boxed{
\bigl\|XB_\zeta(E)X-XP_{\rm v}B_\zeta(E)P_{\rm v}X\bigr\|
\le\delta_{R,a,\zeta}+2\sqrt{\delta_{R,a,\zeta}}.
}
\tag{23}
\]

Both coherent cross terms are present. No orthogonality of propagated responses is assumed.

## Original numerical scale

Keep the original exterior onset and active height, and choose the energy-dependent potential threshold

\[
R=2^{800}p,\qquad
\sigma_M=2^{24}\log(2p),\qquad
a_M=\sqrt{\frac{\sigma_M}{R}}
=2^{-388}\sqrt{\frac{\log(2p)}p},\qquad
\zeta_M=2^{-19500}\sqrt M\,p^{-5},
\qquad p=1+M.
\tag{24}
\]

Since \(p\ge2\), one has \(2^{24}\le\sigma_M\le2^{24}p\), and hence \(a_M\le2^{-388}<1\). Both conditions in (4) are satisfied. The removed region now contains the whole original exceptional set \(q\ge2^{-51}\), including its fast-gate derivative collars and potential-gate support, and extends much farther into its low-potential complement.

At (24), the direct local term and literal full reinjection obey

\[
\mu^2=\frac{\sigma_MR}{64},
\qquad
\zeta_M\mu^{-2}
=2^{-20294}\sigma_M^{-1}\sqrt M\,p^{-6}
\le2^{-20318}\sqrt M\,p^{-6},
\qquad
\epsilon_{R,a_M}
=2^{28}\sigma_M^{-2}e^{-\sigma_M/512}
\le2^{-32788}p^{-32768}.
\tag{25}
\]

The last inequality uses \(\sigma_M\ge2^{24}\) and \(e^{-\sigma_M/512}=(2p)^{-32768}\). Therefore
\(\sqrt{\delta_{R,a_M,\zeta_M}}\le\zeta_M\mu^{-2}+\sqrt{\epsilon_{R,a_M}}\le2^{-16393}p^{-11/2}\).

Keep exactly the accepted full observation radius and point margin,

\[
\widehat R_M=2^{4835}p,\qquad
\widehat\kappa_M=2^{-14672}p^{-4},
\qquad
X=\mathbf1_{B_{\widehat R_M}}.
\tag{26}
\]

Equations (23)--(26) prove the new complete observation reduction

\[
\boxed{
\bigl\|XB_{\zeta_M}(E)X
-XP_{\rm v}B_{\zeta_M}(E)P_{\rm v}X\bigr\|
\le2^{-16391}p^{-11/2}
<\frac{\widehat\kappa_M}{4},
\qquad E\in[M/2,M],\ M\ge1.
}
\tag{27}
\]

Here \(P_{\rm v}\) uses \(a=a_M\). No parameter in the original observation or active height was enlarged to obtain this bound; only the auxiliary removed-region threshold was made smaller.

## Remaining valley

The remaining observation in (27) is explicitly supported in

\[
B_{\widehat R_M}\cap
\bigl(\{\rho<R\}\cup
\{q<2^{-388}\sqrt{\log(2p)/p}\}\bigr).
\tag{28}
\]

It retains the entire growing physical core, the complete binary and regular valleys, every ordinary angular label, all unknown child point branches and all continuous branches. In particular a small commutator ratio does not mean that the retained child is in its ground state.

The new estimate pays the full high-potential observation and its mixed terms at the required margin. It does not bound (28), construct a radiation map on that remaining source, or prove point exclusion. The elementary radial quartic-force argument cannot treat (28) at this radius. A genuine valley propagation or radiation-complement estimate must now retain the low-commutator geometry and the regular/binary transition currents; the companion note records a concrete obstruction to discarding one such current.
