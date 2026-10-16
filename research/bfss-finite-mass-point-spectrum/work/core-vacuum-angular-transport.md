# The actual vacuum angular transport identity

## Result

The surviving strong angular source has a positive quadratic identity on the actual observed packet. In the notation below, put $F=q^0+\omega+h/2$, $r_h=(\mathscr D+F)\psi$, and let $\theta$ be an inner scalar observation. Then

$$
\boxed{
j_h[\theta r_h]+\|\theta F r_h\|^2
=\frac12\operatorname{Re}\langle\psi,
\theta^2[F,[J_h,F]]\psi\rangle+o(h^2).
}
\tag{1}
$$

Here and below $j_h$ is integrated over the logarithmic radial variable. The left side is nonnegative. The right side retains a matrix transport term: its scalar-gradient part alone is not the complete double commutator. The finite CAR calculation proves that the Born double commutator contributes only $O(h^3)$ to (1), while the transport coefficient divided by $h$ remains uniformly bounded on the entire inactive Fock space.

There is also an exact completion of the force square and transport in the gauge-orbit direction. If $\Lambda$ is the orbit inertia and $C_{\rm orb}=\sum_{a,b}G_a(\Lambda^\dagger)_{ab}G_b$, that contribution is

$$
\boxed{
\frac12\langle\psi,
[q_{\rm full},[C_{\rm orb},q_{\rm full}]]\psi\rangle.
}
\tag{2}
$$

The parallel [inertia-source result](core-vacuum-inertia-source.md) controls the horizontal current on its actual defect boundary. It does not give a sign or a bound by a vanishing quantity for (2). Consequently (1) has not yet proved $\theta F r_h=o(h)$ or $\theta J_h\psi=o(h)$, and it does not close the original raw commutator or excess. The sixty-ninth-batch derivations below are pending independent review.

## Actual input and convention

We use the actual packet, vacuum, and inner support arrangement of [the strong vacuum source and angular gap](core-vacuum-angular-gap.md), and the positive angular form of [vacuum commutator coercivity](core-vacuum-commutator-coercivity.md). In particular

$$
\begin{gathered}
d=N^2-1,\quad h=d^{-1},\quad
\delta=(Nd)^{-1/2}=hs,\quad s=\sqrt{d/N},\\
\nu=\sqrt{2U},\quad \eta=\nu/x^2,\quad
\omega=\eta x^3,\quad
q^0=P_0(\Phi/x)P_0/\eta,\quad F=q^0+\omega+h/2.
\end{gathered}
\tag{3}
$$

All norms and pairings in this note use the unitary logarithmic radial half-density. We keep the symbol $\psi$ for that transformed actual vacuum representative. Thus $r=\log x$, $\mathscr D=h\partial_r$ is skew-adjoint on the compact radial core, $P_0$ and $q^0$ are independent of $r$, and $[\mathscr D,F]=3h\omega$. The angular variable is $n=y/|y|$. Angular derivatives are tangent derivatives on the unit sphere.

The balanced patch has fixed positive lower bounds for $x$, $\eta$, and the CAR matrix $H=I+iM$. Its coefficients and the normalized potential derivatives used below are uniformly bounded. The normalized color matrix has $\|A_n\|\le C/s$. The scalar cutoff $\chi$ enclosing $\psi=P_0\chi u$ equals one on a neighborhood of $\operatorname{supp}\theta$. A fixed gap extension surrounds both supports. The real gauge-invariant $\theta$ has $\|\nabla_S\theta\|\le Cs$ and $\|\mathscr D\theta\|\le Ch$; its angular and radial support stay in the fixed enlargement. No assertion below replaces an inner source by the source of $\theta\psi$.

The accepted actual estimates needed here are

$$
\begin{gathered}
\|\psi\|+\|h\nabla_S\psi\|=O(1),\quad
\|\mathscr D\psi\|+\|F\psi\|=O(\sqrt h),\quad
\|r_h\|=o(\sqrt h),\\
\|F^2\psi\|+\|F\mathscr D\psi\|+\|F r_h\|=O(h),\quad
\mathscr D r_h=o(h),\\
j_h[\psi]=o(h),\quad j_h[\omega\psi]=o(h),\quad
j_h[\mathscr D\psi]=o(h^2),\quad j_h[r_h]=O(h^2),\\
\theta J_h\psi=-\theta F r_h+o(h),\qquad
\|\theta J_h\psi\|=O(h).
\end{gathered}
\tag{4}
$$

The last line is valid with any fixed inner observation in the chosen buffer. It therefore applies with $\theta^2$ and with scalar factors supported in the same interior. These are estimates for the original global packet or its native full Dirichlet realization. They retain the full physical Gauss constraint, the $H^{-1}$ angular completion, and the unselected Fock factor.

The angular form is nonnegative and has

$$
J_h=h^2P_0(-\Delta_S)P_0+c_h^2P_0-(q^0+3h/2)^2,
\qquad c_h=9/2-h.
\tag{5}
$$

Its positive first-order row representation gives the usual scalar form estimate with row commutator bounded by $Ch\|\nabla_S\theta\|$. In particular,

$$
j_h[\theta\mathscr D\psi]=o(h^2),\qquad
j_h[\theta r_h]=O(h^2),\qquad
j_h[\theta F\psi]=j_h[\theta r_h]+o(h^2).
\tag{6}
$$

For example the new scalar error in the first estimate is at most $Ch^2s^2\|\mathscr D\psi\|^2=O(h^3s^2)=o(h^2)$. The third estimate follows from $F\psi=r_h-\mathscr D\psi$ and Cauchy–Schwarz in the positive angular form.

## Positive weighted identity

Write $a=\theta^2$. First use $[\mathscr D,J_h]=0$ and radial integration by parts:

$$
-\operatorname{Re}\langle a\mathscr D^2\psi,J_h\psi\rangle
=\operatorname{Re}j_h[\mathscr D\psi,a\mathscr D\psi]
+\operatorname{Re}\langle(\mathscr D a)\mathscr D\psi,J_h\psi\rangle
=o(h^2).
\tag{7}
$$

The final radial boundary contribution is $O(h^{5/2})$ by the inner $J_h\psi$ bound. The angular form term is $o(h^2)$ by (6) and scalar polarization. Since

$$
\mathscr D^2\psi=-F\mathscr D\psi-3h\omega\psi+o(h),
\tag{8}
$$

and $j_h[\psi]=j_h[\omega\psi]=o(h)$, the $3h\omega\psi$ pairing in (7) is $o(h^2)$. Here a scalar localization of $\omega\psi$ has the same form bound, because its added error is $O(h^2s^2)=o(h)$. Substitution of the local source from (4) therefore yields

$$
\operatorname{Re}\langle\theta F r_h,
\theta F\mathscr D\psi\rangle=o(h^2).
\tag{9}
$$

This is the mixed term needed in the completion. All occurrences of $J_h\psi$ in (7)--(9) remain inside the original inner support.

There is an exact weighted algebraic identity

$$
\begin{aligned}
\frac12\operatorname{Re}\langle\psi,a[F,[J_h,F]]\psi\rangle
={}&\operatorname{Re}\langle aF\psi,J_hF\psi\rangle
-\operatorname{Re}\langle aF^2\psi,J_h\psi\rangle\\
&-\frac12\operatorname{Re}\langle[J_h,a]\psi,F^2\psi\rangle.
\end{aligned}
\tag{10}
$$

The first term is $j_h[\theta r_h]+o(h^2)$ by scalar IMS and (6); its scalar IMS error is $O(h^2s^2\|F\psi\|^2)=o(h^2)$. The second term, with its displayed minus sign, is $\|\theta Fr_h\|^2+o(h^2)$: use $F^2\psi=Fr_h-F\mathscr D\psi$, the local source, and (9).

To control the last term without estimating a Hessian of $a$, put $A_a=[J_h,a]$. It is skew-adjoint, and $F$ is self-adjoint, so

$$
\operatorname{Re}\langle A_a\psi,F^2\psi\rangle
=-\operatorname{Re}\langle[A_a,F]\psi,F\psi\rangle.
\tag{11}
$$

The double commutator in (11) is multiplication:

$$
[[J_h,a],F]=-2h^2\,\nabla_Sa\cdot\nabla^0F,
\qquad \nabla^0=P_0\nabla_S.
\tag{12}
$$

The operator column $\nabla^0F$ is uniformly bounded, as proved below. Thus (11) is $O(h^{5/2}s)=o(h^2)$. Equations (6)--(12) prove (1). The proof neither invokes an angular spectral second moment of $\theta\psi$ nor treats $F$ as a scalar multiplier.

## Matrix angular IMS

Let $\nabla^0$ be the metric connection of the moving vacuum bundle. Its Born endomorphism is

$$
K=\sum_j\bigl((\partial_jP_0)P_0\bigr)^*
\bigl((\partial_jP_0)P_0\bigr),
\qquad P_0(-\Delta_S)P_0=(\nabla^0)^*\nabla^0+K.
\tag{13}
$$

Set $G_j^F=\nabla^0_jF$ and $C_j=[F,G_j^F]=[q^0,\nabla^0_jq^0]$. Then on the compact bundle core,

$$
\begin{aligned}
[F,[J_h,F]]={}&2h^2\sum_j(G_j^F)^2
-h^2\operatorname{div}_{\nabla^0}C
-2h^2C\cdot\nabla^0\\
&+h^2[q^0,[K,q^0]].
\end{aligned}
\tag{14}
$$

In particular the transport coefficient and Born double commutator are independent of the radial scalar $\omega$. The radial dependence occurs in $G^F=\nabla^0q^0+x^3\nabla_S\eta$. The sphere divergence in (14) is retained.

Taking the weighted real quadratic form of (14) gives

$$
\begin{aligned}
\frac{\operatorname{Re}\langle\psi,a[F,[J_h,F]]\psi\rangle}{2h^2}
={}&\int a\sum_j\|G_j^F\psi\|^2
+\operatorname{Re}\int a\sum_j
\langle\nabla^0_j\psi,C_j\psi\rangle\\
&+\frac12\operatorname{Re}\langle\psi,a[q^0,[K,q^0]]\psi\rangle.
\end{aligned}
\tag{15}
$$

There is no omitted real scalar boundary term here: $C_j$ is skew-adjoint, so the term containing $(\partial_ja)\langle\psi,C_j\psi\rangle$ has zero real part. This also explains why one should estimate the current as a form rather than separately differentiating its coefficient.

## Finite CAR bound

The bounds in this section hold as operator-column bounds on every inactive Fock state. They impose no occupation restriction on that factor. Write the inactive one-particle projection as $\Pi$, and use the fixed Clifford convention

$$
\mathcal J(A)=-\frac i4c^{\mathsf T}Ac,\qquad
[\mathcal J(A),c(z)]=-ic(Az),\qquad
[\mathcal J(A),\mathcal J(B)]=-i\mathcal J([A,B]).
\tag{16}
$$

The compressed Yukawa multiplier has the form

$$
q^0=\lambda I+\mathcal J(Z),\qquad
Z=\frac\delta\eta\Pi A_n\Pi,\qquad
\|Z\|\le Ch.
\tag{17}
$$

The last bound uses $\|A_n\|\le C/s$ and $\delta=hs$. Although the many-body norm of $q^0$ need not be $O(h)$, its commutator with a Clifford expression of fixed degree has one-particle frequencies of order $h$.

For the Born term, differentiating the finite active vacuum product gives an active one-occupation part with inactive Clifford coefficients $c(w_{ij})$, and an active two-occupation scalar part. The active words are orthogonal, and hence

$$
K=\sum_{i,j}c(w_{ij})^*c(w_{ij})+k_{\rm sc}I,
\qquad \sum_{i,j}\|w_{ij}\|^2\le Cd.
\tag{18}
$$

Here the number of active modes is fixed, and the accepted derivative bound for each normalized active vector supplies the final estimate. Commuting (18) twice with (17) introduces two factors bounded by $Ch$ on its linear Clifford coefficients. The scalar term commutes. Thus

$$
\boxed{
\|[q^0,[K,q^0]]\|\le Ch^2d=Ch,
\qquad
\|h^2[q^0,[K,q^0]]\|\le Ch^3.
}
\tag{19}
$$

This is a bound for the double commutator, not a claim that the full curvature or Born endomorphism is small.

The accepted force-column Casimir estimate in [the Yukawa mass-image calculation](core-yukawa-mass-image.md) supplies

$$
\left\|\bigl(\delta\mathcal J(A_j)\bigr)_j\right\|\le C,
\qquad \sum_j A_j^*A_j\le CN I,
\tag{20}
$$

where $A_j$ is the derivative of the linear one-particle Yukawa matrix before tangent projection. Tangential projection does not increase these bounds. Compression preserves the first bound. The two moving-$P_0$ terms in $\nabla^0q^0$ are bounded by $Ch\sqrt d=C\sqrt h$, because the off-vacuum Yukawa block is $O(h)$ and the derivative column of the finite vacuum projection is $O(\sqrt d)$. Normalization derivatives are bounded on the balanced enlargement. Therefore

$$
\left\|\bigl(\nabla^0_jq^0\bigr)_j\right\|
+\left\|\bigl(G_j^F\bigr)_j\right\|\le C.
\tag{21}
$$

Each entry of $\nabla^0q^0$ has inactive Clifford degree at most two. The adjoint action of (17) on this space has frequencies in $[-Ch,Ch]$. Choose a fixed smooth Fourier multiplier equal to the identity function on the corresponding fixed frequency interval, and rescale it by $h$. Its Fourier kernel has $L^1$ norm $O(h)$; unitary conjugation by $e^{itq^0}$ preserves the norm of the entire operator column. This proves the dimension-independent estimate

$$
\boxed{\left\|\bigl(C_j\bigr)_j\right\|\le Ch.}
\tag{22}
$$

This argument controls the complete column. Applying a separate bound to each of its growing number of entries would not suffice.

Combining (1), (15), and (19), define the actual nonnegative defect

$$
\mathfrak D_h(\theta)
=\frac{j_h[\theta r_h]+\|\theta Fr_h\|^2}{h^2}.
\tag{23}
$$

It obeys

$$
\boxed{
\mathfrak D_h(\theta)
=\int\theta^2\sum_j\|G_j^F\psi\|^2
+\operatorname{Re}\int\theta^2\sum_j
\langle h\nabla^0_j\psi,(C_j/h)\psi\rangle+o(1).
}
\tag{24}
$$

Both terms on the right are bounded. Their separate signs are not fixed by (24).

## Explicit transport coefficient

Formula (16) gives $C_j=-i\mathcal J([Z,\nabla^\Pi_jZ])$. The normalization derivative parallel to $Z$ commutes with $Z$. The derivative of the inactive projection contributes $O(h^{3/2})$ to the complete $C$ column. Indeed its contribution to $\nabla Z$ is $O(\delta\|A_n\|\sqrt d)=O(\sqrt h)$, and its commutator with $Z$ adds a factor $Ch$.

To extend the remaining inactive commutator to the full Clifford space, let $P_W=1-\Pi$, whose rank is at most $32$, and put $A=A_n$. The cross term $B_j=\Pi AP_WA_j\Pi$ satisfies

$$
\sum_j\|B_j\|_{\rm HS}^2
\le C\|A\|^2N.
\tag{25}
$$

The skew difference $B_j-B_j^*$ has uniformly bounded rank, so its Clifford quadratic norm is bounded by a fixed constant times its Hilbert–Schmidt norm. The active scalar contraction in the compression has the same column bound, by the fixed-rank trace estimate and (20). After multiplication by $\delta^2/\eta^2$, both errors are $O(\delta^2\|A\|\sqrt N)=O(h^{3/2})$. Consequently

$$
\boxed{
\frac{C_j}{h}
=-\frac{i}{N\eta^2}P_0\mathcal J([A_n,A_j])P_0+E_j,
\qquad \|(E_j)_j\|\le C\sqrt h.
}
\tag{26}
$$

Replacing $A_j$ by its tangent derivative $A_j-n_jA_n$ leaves the commutator unchanged. The full column on the right of (26), before compression, is uniformly bounded by the same fixed-degree Fourier argument as in (22).

The moving vacuum has

$$
\|h(1-P_0)\nabla_S\psi\|
=\|h(\nabla_SP_0)\psi\|=O(\sqrt h).
\tag{27}
$$

Thus (26) may be used in the actual current with the full derivative $\nabla_S\psi$, at error $O(\sqrt h)$. This step uses (27); it does not identify $P_0\nabla_S$ with $\nabla_S$.

For $A_n=\sum_i\operatorname{ad}_{n_i}\otimes\gamma_i$ and $A_{ka}=\operatorname{ad}_{t_a}\otimes\gamma_k$, there is an exact spin-grade decomposition

$$
[A_n,A_{ka}]
=\operatorname{ad}_{[n_k,t_a]}\otimes I
+\sum_i\{\operatorname{ad}_{n_i},\operatorname{ad}_{t_a}\}\otimes\gamma_{ik}.
\tag{28}
$$

With the physical convention $D_b\psi=iG_b\psi$, the grade-zero part of the current in (24) is $-\delta^2\|\theta\eta^{-1}G\psi\|^2$. Its remaining spin-two part is

$$
E_{\rm spin,2}
=\operatorname{Re}\,i\delta^2
\sum_{i,k,a}\int\theta^2
\left\langle\psi,
\eta^{-2}\mathcal J\!\left(
\{\operatorname{ad}_{n_i},\operatorname{ad}_{t_a}\}\otimes\gamma_{ik}
\right)\partial_{ka}\psi\right\rangle.
\tag{29}
$$

Accordingly the full current equals the stated negative grade-zero term plus (29) and $O(\sqrt h)$. Neither the grade-zero contribution alone nor a scalar radial localization determines the sign of (29).

## Full force and orbit completion

The comparison with the gauge-orbit splitting can be made without losing a moving-projection term. Put

$$
q_{\rm full}=\delta\mathcal J(A_n)/\eta,
\qquad F_{\rm full}=q_{\rm full}+\omega+h/2.
\tag{30}
$$

There are operator-column estimates

$$
\left\|\bigl((\nabla^0_jF)P_0-(\partial_jF_{\rm full})P_0\bigr)_j\right\|
\le C\sqrt h,
\qquad
\left\|\bigl([F_{\rm full},\partial_jF_{\rm full}]/h\bigr)_j\right\|\le C.
\tag{31}
$$

For the first estimate, the off-active block of $\delta\mathcal J(A_j)P_0$ is a finite sum of active words. Its squared column norm is bounded by $C\delta^2N=Ch$, by (20) applied to the finitely many active vectors. The normalization derivative of the off-vacuum block is also bounded by $C\sqrt h$. The two derivatives of $P_0$ cost $O(\sqrt h)$, as in (21). These estimates prove the first inequality on the entire inactive factor. The second follows either from (16), (20), and the fixed-degree Fourier bound, or directly from

$$
[F_{\rm full},\partial_jF_{\rm full}]
=-i\frac{\delta^2}{\eta^2}\mathcal J([A_n,A_j]).
\tag{32}
$$

Equations (26)--(27) and (31) therefore convert (24) into the full-space form

$$
\begin{aligned}
\mathfrak D_h(\theta)
={}&\int\theta^2\|\nabla_SF_{\rm full}\,\psi\|^2\\
&+\operatorname{Re}\int\theta^2
\langle\nabla_S\psi,
[F_{\rm full},\nabla_SF_{\rm full}]\psi\rangle+o(1).
\end{aligned}
\tag{33}
$$

All terms in (33) are uniformly bounded in their column form interpretation.

Let $R$ be the gauge-orbit tangent map, $\Lambda=R^*R$, $W=\Lambda^\dagger$, and

$$
P_{\rm vert}=RW R^*,\qquad
P_{\rm tr}=I-P_{\rm rad}-P_{\rm vert},\qquad
C_{\rm orb}=\sum_{a,b}G_aW_{ab}G_b.
\tag{34}
$$

The pseudoinverse and these projections are interpreted almost everywhere; the polar partial isometry $R\Lambda^{\dagger/2}$ is bounded even when the orbit rank varies. No derivative of $W$ or inverse spectral gap is required below. Gauge covariance and the physical constraint give

$$
R_a\cdot\nabla_SF_{\rm full}=i[G_a,F_{\rm full}],
\qquad R_a\cdot\nabla_S\psi=iG_a\psi.
\tag{35}
$$

The exact pointwise completion is

$$
\begin{aligned}
&\|P_{\rm vert}(\nabla_SF_{\rm full}\,\psi)\|^2
+\operatorname{Re}\langle P_{\rm vert}\nabla_S\psi,
P_{\rm vert}[F_{\rm full},\nabla_SF_{\rm full}]\psi\rangle\\
&\hspace{2em}=\frac12\langle\psi,
[F_{\rm full},[C_{\rm orb},F_{\rm full}]]\psi\rangle
=\frac12\langle\psi,
[q_{\rm full},[C_{\rm orb},q_{\rm full}]]\psi\rangle.
\end{aligned}
\tag{36}
$$

To check the factor and sign, put $D_a=[G_a,F_{\rm full}]$. The left side is

$$
\sum_{a,b}\langle D_a\psi,W_{ab}D_b\psi\rangle
+\operatorname{Re}\sum_{a,b}
\langle G_a\psi,W_{ab}[F_{\rm full},D_b]\psi\rangle,
\tag{37}
$$

which is the expansion of the first right side in (36). All entries of $W$ are scalar in the fermionic fiber. Equation (36) is best defined by its bounded-column left side where individual pseudoinverse coefficients become large. Multiplication by $\theta^2$ and integration preserve the identity.

The transverse part of (33) has a nonnegative force square and current

$$
E_{\rm tr}
=\operatorname{Re}\int\theta^2
\left\langle hP_{\rm tr}\nabla_S\psi,
P_{\rm tr}\frac{[F_{\rm full},\nabla_SF_{\rm full}]}h\psi\right\rangle,
\qquad
|E_{\rm tr}|\le C\|\theta\psi\|\,
\|\theta hP_{\rm tr}\nabla_S\psi\|.
\tag{38}
$$

This is a direct consequence of (31), and does not differentiate an orbit projection.

## Inertia-source interface and remaining obstruction

The parallel actual [inertia-source calculation](core-vacuum-inertia-source.md) uses $a=s^2\|\Lambda\|$, $t=2Ux^2=\omega^2$, and the horizontal kinetic quantity $H_\perp$. On a fixed balanced cap it produces the refined necessary defect

$$
\begin{gathered}
d_{68}=t-\frac{81}{4}-\frac{t^2}{240x^6a^2},\\
d_{69}=d_{68}
-\frac{t^4}{1536000x^{12}a^3}
-\frac{t^4}{57600x^{12}a^2},
\qquad
\frac{t^2}{x^6}+\frac{6t}{x^3\sqrt a}\le240.
\end{gathered}
\tag{39}
$$

Its positive remainder controls $H_\perp$ and a weighted inertia remainder $I_{\rm rem}$, with $I_{\rm rem}\ge x^2a^2\delta^2\mathcal F_{\rm Yuk}^*P_{\rm tr}\mathcal F_{\rm Yuk}$. Here $\mathcal F_{\rm Yuk}$ denotes that note's unscaled Yukawa force column, not the multiplier $F$ of this note. In particular, on its actual defect boundary where the positive remainder tends to zero, $H_\perp\to0$. Equation (38) then gives $E_{\rm tr}\to0$, and the lower limit of the transverse square plus current is nonnegative. This statement uses the boundary hypothesis; it is not a claim that $H_\perp$ vanishes throughout the surviving region.

The unresolved part of the completion is precisely the weighted expectation in (36). The positivity of $C_{\rm orb}$ does not determine the sign of its double commutator with $q_{\rm full}$. Moreover, the parallel remainder controls a $\Lambda$-weighted first commutator. Equation (36) contains a $\Lambda^\dagger$-weighted second commutator. The former does not supply the latter bound without an additional identity.

It is also invalid to infer that the current acting on $\psi$ is small merely because $P_{\rm tr}\mathcal F_{\rm Yuk}\psi$ is small. The current contains a commutator with $q_{\rm full}$, which introduces the force applied to $q_{\rm full}\psi$. The actual relation $(q_{\rm full}+\omega)\psi=O(\sqrt h)$ does not pay the factor $h^{-1}$ in that commutator. The uniform operator-column estimate (22) is not a vectorwise estimate by the corresponding force image.

Thus this batch closes the actual positive identity (1), the finite-CAR Born estimate (19), the full current coefficient (26), and the orbit completion (36). The required further input is a sign or sufficiently sharp actual bound for the vertical double commutator, or another source identity controlling its interaction with the positive transverse force square. No disappearance of the original raw commutator, no compactness conclusion, and no resolution of the finite-mass point-spectrum question follows from the present identities alone.

## Seventieth-batch continuation

The seventieth batch compares the full vertical term to its vacuum-bundle version, gives a complete radial correlation identity with boundary source, and identifies the remaining O(h)-to-o(h) gap. The exact finite-rank full-fiber sign example does not refute a possible asymptotic bundle estimate. See the [vertical Casimir derivation](core-vacuum-vertical-casimir.md).
