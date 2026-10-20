# Fixed-rank primitive product orbit

Date: 2026-10-20. Batch: 065. Status: a relative Lipschitz estimate for an internally localized primitive current in an exact product with arbitrary complete spectators, and a relative Hölder consequence from a power-tail approximation. The generator filter must have a plateau containing the current filter. No physical channel intertwiner or parent current decomposition is proved here. The [ENTRY](../ENTRY.md) was read in full. This deduction awaits independent review.

The input is the unfiltered recursive child generator and its weighted estimates from [recursive homogeneous generator](fixed-rank-recursive-homogeneous-generator.md), together with the exact charge first current from [homogeneous first current](fixed-rank-homogeneous-first-current.md). The argument extends the product-orbit part of [relative child-current tail](relative-child-current-tail.md) from a free spectator to any finite collection of complete physical children and free center factors. It applies to an odd charge remainder as well as to an even Hamiltonian-current remainder.

## Product

Let \(h=q^2\) be the active physical child Hamiltonian, let \(p=1-\Pi_0(h)\), and write

$$
a=p\mathcal A_{\mathrm{raw}}p,\qquad \rho=\langle X\rangle .
\tag{1}
$$

Here \(a\) is the unfiltered symmetric closed child generator. It is not the self-adjoint filtered child operator \(F_c(h)aF_c(h)\).

Let the spectator Hilbert space contain any finite collection of complete children and free centers, with the usual graded tensor convention. Put

$$
H_s=\sum_{\nu=1}^N h_\nu+T_y,\qquad
b=\sum_{\nu=1}^N a_\nu+a_y,\qquad
K=h+H_s,\quad \Sigma=K^{1/2},\quad D=a+b .
\tag{2}
$$

All child ground spaces and all positive child spectral subspaces remain in (2). A spectator with zero internal Hamiltonian contributes zero internal generator. Free center factors can be combined into \(y\). The generators are even, so their commutators with operators in a different tensor factor vanish without an additional parity sign.

Choose real \(f,F\in C_c^\infty(\mathbb R)\) with

$$
F=1\quad\hbox{on a neighborhood of }\operatorname{supp}f\cap[0,\infty).
\tag{3}
$$

Use the self-adjoint filtered product realization

$$
A=\overline{F(K)DF(K)} .
\tag{4}
$$

It follows by the same comparison-operator construction as for one physical child: the finite geometric terms are tensored with spectator identities, the ground corrections remain bounded, and the comparison weight is the square root of one plus the sum of all squared coordinates. The original weighted generator estimate, the scalar charge product rule, and the identity
\(\sum_j\|q_j u\|^2+\|q_yu\|^2=\|\Sigma u\|^2\)
give the required graph bound. Functional calculus of the total first-order product charge gives the weighted bounds for \(F(K)\). The weighted compact smooth product core and the full product radius domain are cores for (4). No self-adjointness or group for the unfiltered \(D\) is required.

The relative norm below is

$$
\|C\|_{\mathrm{rel}}
=\|\Sigma^{-1}C\Sigma^{-1}\|.
\tag{5}
$$

Inverse powers are first applied with positive spectral regularization and then extended. Every current considered below annihilates the active child ground space. It therefore also annihilates \(\ker K\).

## Primitive kernel

Let \(r_L\), \(L\ge1\), be an active-child kernel with both endpoints in \(\{\rho\le cL\}\), before ground compression. Its differential order is bounded independently of \(L\), and its local coefficient and kernel bounds grow at most polynomially in \(L\). Concretely, it is enough that, for a fixed integer \(m\), a fixed enlarged support cutoff \(\eta_L\), and some fixed \(M_0\),

$$
\|r_Lu\|+\|r_L^*u\|
\le C(1+L)^{M_0}\|\eta_Lu\|_{H^m}.
\tag{6}
$$

The support and Sobolev norm refer only to active child variables. This includes a finite sum of compact-input and compact-output differential or known-fast-kernel terms obtained by truncating original current pairings. There is no support restriction on any spectator. Put

$$
\kappa_L=pr_Lp,\qquad
C_L=f(K)(\kappa_L\otimes1)f(K).
\tag{7}
$$

Ground compression is kept outside the compact kernel. In particular, \(\kappa_L\) itself need not have compact output.

There are constants \(M,C\), depending on the fixed finite collection of factors and fixed filters, such that

$$
\boxed{
\|C_L\|_{\mathrm{rel}}
+\|\Sigma^{-1}[A,C_L]\Sigma^{-1}\|
+\|\Sigma^{-1}[A,C_L^*]\Sigma^{-1}\|
\le C(1+L)^M .
}
\tag{8}
$$

The commutators in (8) are bounded extensions of their common-core forms. Consequently, for \(|t|\le1\),

$$
\boxed{
\|e^{itA}C_Le^{-itA}-C_L\|_{\mathrm{rel}}
\le C|t|(1+L)^M .
}
\tag{9}
$$

The constants are uniform over the entire spectator spectrum, including every zero and positive spectator threshold. The statement does not assert a constant uniform in the number or ranks of spectator factors.

## Active local estimate

Write \(s_\lambda=(h+\lambda)^{1/2}\), where \(\lambda\ge0\) is the spectral parameter of the complete \(H_s\). If \(\varphi,\psi\) range over any fixed finite collection of smooth compact energy functions, local ellipticity and child Hardy imply

$$
\begin{aligned}
&\sup_{\lambda\ge0}
\|\rho\,\varphi(h+\lambda)\kappa_L\psi(h+\lambda)
p s_\lambda^{-1}\|\\
&\quad+
\sup_{\lambda\ge0}
\|\rho q\,\varphi(h+\lambda)\kappa_L\psi(h+\lambda)
p s_\lambda^{-1}\|
\le C(1+L)^{M_1},
\end{aligned}
\tag{10}
$$

and the same estimate holds for the adjoint kernel. The extra \(p\) in (10) only records the active ground-complement domain; it commutes with the filters and \(s_\lambda\).

Here is the uniformity argument. For
\(u=\psi(h+\lambda)p s_\lambda^{-1}v\),

$$
\|qu\|\le C\|v\|,\qquad
\|h^ju\|\le C_j\|v\|\quad(j\ge1),\qquad
\|\eta_Lu\|\le C(1+L)\|v\|.
\tag{11}
$$

The first two estimates use \(h\le h+\lambda\) and the fixed upper energy support; the last uses \(\rho^{-1}p h^{-1/2}\in\mathcal B\). Elliptic estimates on the active ball, whose coefficients have polynomial growth, control the fixed local Sobolev order in (6) by a polynomial in \(L\). Thus \(r_Lu\) is an \(L^2\) vector with compact active support and polynomial norm.

Smooth charge functional calculus preserves each required finite spatial weight uniformly for the family \(t\mapsto\varphi(t^2+\lambda)\). This is a bounded family of Schwartz functions for \(0\le\lambda\le\Lambda\), and it vanishes for larger \(\lambda\). Left ground subtraction costs only the established first ground moment \(\|\rho\Pi_0(h)\|<\infty\). This proves (10), including the term with \(q\) on the left. No filtered vector is declared spatially compact, and no unlocalized ordinary kinetic estimate is used.

The same argument before the left filter, followed by Hardy duality, also gives the separate estimate

$$
\boxed{
\sup_{\lambda\ge0}
\|h^{-1/2}p\kappa_L f(h+\lambda)p s_\lambda^{-1}\|
\le C(1+L)^{M_2}.
}
\tag{12}
$$

Indeed \(h^{-1/2}p\rho^{-1}\) is bounded and
\(\|\rho\kappa_L f(h+\lambda)p s_\lambda^{-1}\|\)
is polynomial. Equation (12), rather than a derivative in \(\lambda\), will handle interacting spectators.

## Unfiltered mixed estimate

The recursive generator input proves, before inserting its final energy filter,

$$
\|\rho^{-1}av\|\le C\|qv\|,
\qquad v\in pD(q),
\tag{13}
$$

in its completed weighted-output sense. To see the ground correction explicitly, the raw estimate is
\(\|\rho^{-1}\mathcal A_{\mathrm{raw}}v\|
\le C(\|qv\|+\|\rho^{-1}v\|)\).
Hardy handles the second term. For a ground vector \(\phi\), the left ground subtraction is bounded using

$$
|\langle\mathcal A_{\mathrm{raw}}\phi,v\rangle|
\le\|\rho\mathcal A_{\mathrm{raw}}\phi\|
\|\rho^{-1}v\|
\le C_\phi\|qv\|.
\tag{14}
$$

Finite ground multiplicity gives (13). Symmetry and adjunction therefore give the unfiltered homogeneous extensions

$$
\boxed{
\rho^{-1}ah^{-1/2}p\in\mathcal B,\qquad
h^{-1/2}pa\rho^{-1}\in\mathcal B .
}
\tag{15}
$$

These are stronger for the present purpose than simply quoting the corresponding estimate for the filtered self-adjoint child generator.

For \(J_{L,\lambda}=f(h+\lambda)\kappa_Lf(h+\lambda)\), (10), (15), and
\(\|s_\lambda^{-1}h^{1/2}p\|\le1\)
show that

$$
\sup_{\lambda\ge0}
\|s_\lambda^{-1}aJ_{L,\lambda}s_\lambda^{-1}\|
\le C(1+L)^M.
\tag{16}
$$

The adjoint estimate controls \(J_{L,\lambda}a\). The ranges in this calculation belong to \(D(a)\): (10) gives the weighted charge graph bound needed by the original unfiltered generator estimate. Thus

$$
\|\Sigma^{-1}[a,C_L]\Sigma^{-1}\|
\le C(1+L)^M .
\tag{17}
$$

## Complete spectator commutator

Let \(Q_s\) be a self-adjoint graded spectator charge with \(Q_s^2=H_s\). The exact child first-current identities and the free center identity sum to

$$
i[Q_s,b]=Q_s+Q_sR_sQ_s,\qquad R_s=R_s^*\in\mathcal B .
\tag{18}
$$

The bounded remainder follows directly from
\(\sum_\nu\|q_\nu u\|^2+\|q_yu\|^2=\|Q_su\|^2\).
Its representation is taken on the spectator ground complement and extended by zero. Equation (18) retains complete spectator children; it does not replace them with their ground channels.

For every fixed \(x\ge0\), set \(g_x(t)=f(x+t^2)\). The charge-resolvent commutator derived from (18) is bounded, with polynomial resolvent growth:

$$
[b,(Q_s-z)^{-1}]
=-i(Q_s-z)^{-1}
(Q_s+Q_sR_sQ_s)
(Q_s-z)^{-1}.
\tag{19}
$$

The identity is first a common-core identity. Charge resolvents preserve the weighted product core because their commutators with scalar radii are bounded; the weighted generator domain then justifies the extension. Almost-analytic integration gives

$$
\sup_{x\ge0}\|[b,f(x+H_s)]\|<\infty .
\tag{20}
$$

Only \(0\le x\le\Lambda\) contributes, and \(g_x\) is a bounded Schwartz family there. This argument requires the unfiltered first-current identity; an upper-energy-filtered child first commutator alone would not justify (19) at arbitrary intermediate spectator energies.

Direct integration in the active spectral variable gives a bounded operator

$$
E_f=[b,f(K)],\qquad
[E_f,h]=[E_f,p]=0 .
\tag{21}
$$

It may change spectator energy and need not preserve a fixed upper spectator band. This causes no problem, since

$$
\|\Sigma^{-1}E_fh^{1/2}p\|
=\|\Sigma^{-1}h^{1/2}pE_f\|
\le\|E_f\|.
\tag{22}
$$

Because \([b,\kappa_L\otimes1]=0\),

$$
[b,C_L]
=E_f(\kappa_L\otimes1)f(K)
+f(K)(\kappa_L\otimes1)E_f .
\tag{23}
$$

The first term factors in the relative norm as

$$
\Sigma^{-1}E_fh^{1/2}p\,
\bigl(h^{-1/2}p(\kappa_L\otimes1)f(K)\Sigma^{-1}\bigr).
\tag{24}
$$

Equations (12) and (22) bound it polynomially in \(L\). Adjunction controls the second term, using the adjoint-kernel version of (12). Therefore

$$
\boxed{
\|\Sigma^{-1}[b,C_L]\Sigma^{-1}\|
\le C(1+L)^M .
}
\tag{25}
$$

The spectator factor in this proof is an arbitrary complete interacting product, with all coordinates unrestricted. There is no spectator spatial cutoff and no derivative or ordinary kinetic bound for an unknown spectator vector.

## Filtered orbit

Combining (17) and (25) bounds \([D,C_L]\). The plateau condition (3) gives the exact identity

$$
[A,C_L]=F(K)[D,C_L]F(K).
\tag{26}
$$

Indeed \(F(K)C_L=C_L=C_LF(K)\). This proves the commutator estimate in (8).

The exact product Hamiltonian first current is

$$
i[K,A]
=F(K)\left(
2K+\sum_j(h_jR_jq_j+q_jR_jh_j)
\right)F(K),
\tag{27}
$$

where \(j\) includes the active child and all interacting spectator children, with the appropriate graded embeddings of each charge-current remainder. The free factor contributes \(2T_y\) and no error. The fixed upper filter and \(\sum_jh_j\le K\) imply

$$
|i[K,A][u,v]|
\le C\|\Sigma u\|\|\Sigma v\|.
\tag{28}
$$

The weighted core makes \(K\in C^1(A)\), and bounded spectral regularization plus Gronwall gives locally bounded strongly continuous groups on the homogeneous energy space and its dual. Integrating (26) between these groups proves (9). The argument integrates a bounded relative form on the actual filtered group; it does not invoke an unfiltered product group.

Suppose now that a ground-annihilating primitive \(r=prp\) admits the localized kernels above and a power tail

$$
\sup_{\lambda\ge0}
\|s_\lambda^{-1}f(h+\lambda)
(r-\kappa_L)f(h+\lambda)s_\lambda^{-1}\|
\le CL^{-\sigma},\qquad \sigma>0.
\tag{29}
$$

For a charge primitive, the stronger input
\(|(r-\kappa_L)[u,v]|
\le CL^{-\sigma}\|qu\|\|qv\|\)
immediately supplies (29). A bound containing finitely many higher powers of \(h\) also supplies (29) after the fixed upper filter, if every term has sufficient homogeneous energy on each slot.

Spectral decomposition of the entire \(H_s\) transfers (29) to
\(\|C-C_L\|_{\mathrm{rel}}\le CL^{-\sigma}\),
where \(C=f(K)(r\otimes1)f(K)\). Homogeneous group boundedness and (9) give

$$
\begin{aligned}
\|e^{itA}Ce^{-itA}-C\|_{\mathrm{rel}}
&\le C\bigl(L^{-\sigma}+|t|L^M\bigr)\\
&\le C|t|^{\sigma/(M+\sigma)} .
\end{aligned}
\tag{30}
$$

Thus the exact product primitive is relatively Hölder, hence relatively Dini, without removing or truncating any spectator.

## Filter distinction

Using the same nonconstant filter for both operators is a materially different statement. For
\(\widetilde A=f(K)Df(K)\) and \(C_L=f(K)\kappa_Lf(K)\),
the direct algebra gives

$$
[\widetilde A,C_L]
=f(K)\bigl(
[D,f(K)^2]\kappa_L
+f(K)^2[D,\kappa_L]
+[f(K)^2,\kappa_L]D
\bigr)f(K).
\tag{31}
$$

The last term includes \([f(K)^2,\kappa_L]b\), with an unbounded spectator position factor. The local active estimates do not bound it. The plateau identity (26) is consequently a necessary stated hypothesis of the present proof.

There is also an elementary abstract obstruction to a general same-filter theorem. Take a two-dimensional active space, \(h=\operatorname{diag}(e_1,e_2)\) with \(e_j>0\), \(a=0\), and an off-diagonal self-adjoint \(r\). All active local and mixed bounds are automatic; the charge identity has the bounded choice \(R=-q^{-1}\). For a one-dimensional free spectator, restrict Fourier momentum to \(p_y>0\) and put \(x=\log p_y\). Up to the usual unitary density factor, \(a_y=i\partial_x\). The two diagonal blocks of \(\widetilde A\) transport at velocities

$$
v_j(x)=f(e_j+e^{2x}/2)^2,
\tag{32}
$$

while \(C\) has an off-diagonal multiplication coefficient proportional to
\(f(e_1+e^{2x}/2)f(e_2+e^{2x}/2)\).
Choose a compact interval where this coefficient is nonzero and \(v_1\ne v_2\). For every sufficiently small nonzero time, the two transported intervals differ. Test functions supported in an interval narrower than their displacement make the transported off-diagonal operator and its original multiplier have disjoint outputs. Their difference has a norm bounded below independently of time. The factors \(K^{-1/2}\) are bounded above and below on this fixed compact energy region, so the same lower bound holds in the relative norm. Thus same-filter relative norm continuity can fail even in this finite active model. This is a functional-calculus obstruction, not a BFSS counterexample.

## Boundary

Equations (8)--(30) require no new physical lifting estimate. They apply to each primitive node after its active variables and complete spectator factors have been identified in an exact tensor model. Establishing a power tail for that primitive, comparing its model orbit with the actual parent orbit, and proving the parent spectral insertion remain distinct inputs. In particular, this note does not assert that a whole higher-rank child current has a decaying total-radius tail or that its noncompact physical lift is already relatively Dini.
