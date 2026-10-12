# Boundary obstruction to a core count

Status: an exact statement about the physical BFSS ball domain and its supersymmetric partner, including a proof that gauge projection leaves infinitely many boundary zero modes. A radius-average estimate and a resolvent trace bound also control the norm of the superpartner's ultraviolet leakage. No bound on the 256th Dirichlet level beyond the radial turning region is obtained. Written 2026-10-12. The derivation has not received a separate independent review.

## Result

The local-count criterion in [core-separation.md](core-separation.md) concerns the ordinary physical Dirichlet Hamiltonian on a ball, with both fermion parities and all rotation types. Its supercharge factorization has a precise boundary defect. At every fixed $N\geq2$ and $R>0$, for any real unit BFSS charge, let

$$
A=Q_{\min},\qquad D(A)=H^1_0(B_R;\mathcal F_N)^{SU(N)}.
$$

Then

$$
\boxed{
H_D=A^*A>0,\qquad
\dim\ker A^*=\infty,\qquad
AA^*\big|_{(\ker A^*)^\perp}\simeq H_D.
}
\tag{1}
$$

The first inequality means strict positivity at fixed $N,R$, with no uniform lower bound asserted. The middle statement concerns the **gauge-invariant maximal-domain charge kernel on the ball**, not an unrestricted fermion space, and not the common kernel of all sixteen maximal charges. It is compatible with the accepted unique global zero state.

Thus the canonical supersymmetric doubling which retains this exact $H_D$ has infinitely many zero modes in its partner block. Its heat operator is not trace class. Removing finitely many directions, including the restriction of the global zero state, cannot repair that defect. Removing the full boundary kernel restores exactly the original unknown positive count. This is a domain obstruction to replacing the local count by a supersymmetric index; it does not show that the desired local count is false.

There is also an exact boundary coefficient for a normalized Dirichlet eigenvector $u$ of energy $E>0$:

$$
\boxed{
\gamma(Q_\alpha u)=-i\,c_\alpha(\nu)\partial_\nu u,
\qquad
\|\gamma(Q_\alpha u)\|_{L^2(\partial B_R)}^2
=\frac12\|\partial_\nu u\|_{L^2(\partial B_R)}^2.
}
\tag{2}
$$

Here $\nu$ is the outward unit normal and $c_\alpha$ is the actual BFSS principal symbol. No nonzero Dirichlet eigenvector has even one superpartner in the Dirichlet form domain. The ordinary Dirichlet normal derivative, rather than a finite ground-state multiplicity, is the missing datum in a local multiplet argument.

The continuation below gives a quantitative use of that datum. If the first fixed $J$ Dirichlet levels at $R_0=C_0s_N$ lie below $b/(2N)$, there is a single radius $R\in[R_0,C_1s_N]$ at which their massive-window superpartners have total normalized leakage above $N^{1/3+\delta}$ bounded by $O(N^{-\delta}+N^{-2\delta})$, for $0<\delta\leq2$. This includes the entire ultraviolet tail and holds for each of the sixteen charges at that same radius. It does not control leakage into neighboring levels of order $1/N$. In fact every nonzero Dirichlet superpartner has an infinite first Dirichlet-energy moment, so an estimate of its full Dirichlet form energy is impossible.

## Actual charge and domain

Use the canonical normalization and accepted algebra in [the supplied threshold manuscript, §2](../input/openai/threshold-bound-state/sections/02-algebra.tex), especially `prop:square`, `alg:symbol`, and `lem:domains`; the input authority is fixed in [the input register](../input/README.md). Set $d=N^2-1$, $D=9d$, and let $\mathcal F_N$ be the $2^{8d}$-dimensional Clifford module. For a real unit spinor $v$,

$$
Q_v=-i\sum_{I,a}\theta^a(\Gamma^Iv)\partial_{x_I^a}+B_v(X),
\qquad
c_v(\xi)=\sum_{I,a}\theta^a(\Gamma^Iv)\xi_I^a.
\tag{3}
$$

The commutator multiplier $B_v$ is a smooth self-adjoint quadratic polynomial, bounded on the closed ball. The Clifford relations give

$$
c_v(\xi)^2=\frac{|\xi|^2}{2}I,
\qquad
\{c_v(\xi),c_v(\eta)\}=\langle\xi,\eta\rangle I.
\tag{4}
$$

In particular $Q_v$ is an elliptic first-order system on the ambient ball, independently of the gauge constraint. It commutes with the unitary gauge action, which includes the fermion action. The source's polarization identifies that action with the exterior action on eight copies of the complexified adjoint representation; the center acts trivially.

On compactly supported physical vectors, the accepted gauge cancellation gives $Q_v^2=H_N$ and

$$
\|Q_vu\|^2=q_N[u].
\tag{5}
$$

The constant-symbol identity and boundedness of $B_v$ make the graph norm of $Q_v$ equivalent to the $H^1$ norm on compactly supported vectors in $B_R$. Compact gauge averaging preserves their approximation. Therefore the minimal physical domain is exactly $H^1_0(B_R)^{SU(N)}$, and closure of (5) gives $A^*A=H_D$.

The adjoint is the distributional maximal realization on physical $L^2(B_R)$:

$$
D(A^*)=\{u\in L^2(B_R)^{SU(N)}:Q_vu\in L^2(B_R)
\text{ distributionally}\}.
\tag{6}
$$

Testing only against physical functions gives the same distributional equation for a physical $u$: average an arbitrary test over the compact gauge group and use the covariance of $Q_v$.

The ball Hamiltonian has compact resolvent. Its zero kernel is trivial without using global zero-state uniqueness. Indeed, $Au=0$ with $u\in H^1_0$ would make its zero extension a global distributional solution of $Q_v\widetilde u=0$. Applying the elliptic operator $Q_v$ again gives a system with analytic coefficients and scalar Laplacian principal part, so $\widetilde u$ is analytic. It vanishes outside the ball and hence identically. Compactness now gives $\lambda_1(H_D)>0$ at fixed rank and radius.

## Gauge-invariant boundary mode

The analytic input in this subsection is the Calderón projection for an elliptic first-order system on a smooth compact manifold with boundary: an order-zero projection onto the boundary traces of its interior solutions, with principal symbol the decaying normal subspace. An orthogonal version exists, and smooth boundary data in its range have interior solutions. See [Booß-Bavnbek, Lesch and Zhu, arXiv:0803.4160v3](https://arxiv.org/html/0803.4160v3), §5.3, particularly Proposition 5.12 and Remark 5.11. We apply this ambient theorem and give the gauge argument explicitly; no theorem on a globally smooth gauge quotient is assumed.

For the ambient $Q_v$, denote this orthogonal projection by $\mathcal C_v$. Its Cauchy-data subspace is gauge invariant, so its orthogonal projection commutes with the gauge group. The ball has a smooth compact boundary; (3) has smooth coefficients there; and (4) is elliptic. These are the required hypotheses. The normal-symbol computation is especially simple. With $n=-\nu$ the inward normal and $\eta\ne0$ a tangential covector, put

$$
b_v(n,\eta)=2i\,c_v(n)c_v(\eta),
\qquad
p_v(n,\eta)=\frac12\left(I+\frac{b_v(n,\eta)}{|\eta|}\right).
\tag{7}
$$

The sign selects decay in the inward normal coordinate; reversing the normal convention exchanges the two projections. Equation (4) gives

$$
b_v^*=b_v,\qquad b_v^2=|\eta|^2I,\qquad
c_v(n)b_v=-b_vc_v(n).
\tag{8}
$$

Consequently $p_v$ has rank $\frac12\dim\mathcal F_N$ and is the principal symbol of $\mathcal C_v$. The quadratic BFSS multiplier affects lower orders, not this rank.

To retain physical vectors, choose a regular tuple on $\partial B_R$, with common centralizer equal to the center of $SU(N)$. Such tuples exist for every $N\geq2$: two traceless Hermitian matrices generating the full matrix algebra already suffice, and scaling puts them on any prescribed sphere. A small saturated regular neighborhood has a slice for the free effective group $PSU(N)$. The slice in the sphere has dimension

$$
(9d-1)-d=8d-1>0.
\tag{9}
$$

Because the center acts trivially on $\mathcal F_N$, an arbitrary smooth local section over that slice extends to a gauge-equivariant spinor on its saturation. Choose a gauge-invariant real phase $\phi$ with nonzero slice differential, and a nonzero smooth equivariant amplitude $a$, compactly supported in this neighborhood, satisfying

$$
p_v(n,d\phi)a=a.
\tag{10}
$$

This is possible because $d\phi$ is horizontal and tangential, (7) is gauge covariant, and its positive-symbol range has constant positive rank. The radial normal is horizontal since $\sum_I\operatorname{Tr}(X_I[w,X_I])=0$. Localizing inside one slice chart avoids any bundle-trivialization issue.

Now $g_k=e^{ik\phi}a$ are physical boundary spinors. Their $L^2$ norms are constant, they converge weakly to zero by nonstationary phase on the slice, and the order-zero pseudodifferential symbol formula gives

$$
\|\mathcal C_vg_k-g_k\|_{L^2(\partial B_R)}=O(k^{-1}).
\tag{11}
$$

For clarity, this formula uses the ambient pseudodifferential operator with a phase constant along gauge orbits; its nonzero horizontal differential is still a nonzero ambient tangential covector. There is no unrestricted-state count hidden in (11).

If the physical range of $\mathcal C_v$ were finite dimensional, its orthogonal projection would send the weakly null sequence $g_k$ to zero in norm, contradicting (11). Thus that physical Cauchy-data range is infinite dimensional. Each of its smooth elements is the trace of a solution of $Q_vu=0$ in the ball. Averaging such a solution over the gauge group preserves its already physical trace and produces a physical solution. Linearly independent traces give linearly independent interior solutions. This proves

$$
\boxed{\dim\ker Q_{v,\max}^{\mathrm{phys}}=\infty.}
\tag{12}
$$

This proof takes the high tangential-frequency limit at each fixed $N,R$. It makes no rank-uniform boundary regularity assertion. These local solutions generally have nonzero boundary values; extension by zero is not in the global charge domain. Equation (12) neither contradicts nor weakens the accepted global common-kernel theorem.

## Exact partner and count

Since $H_D=A^*A$ has a positive lowest eigenvalue, $A$ is injective with closed range. Its polar factor

$$
V_v=A H_D^{-1/2}
\tag{13}
$$

is an isometry from the physical ball Hilbert space onto $(\ker A^*)^\perp$. The exact defect projection is

$$
\Pi_v=I-V_vV_v^*,\qquad
\operatorname{ran}\Pi_v=\ker A^*,\qquad
\operatorname{rank}\Pi_v=\infty.
\tag{14}
$$

Equivalently, $\Pi_v=I-AH_D^{-1}A^*$ on $D(A^*)$, with the product understood through its bounded extension. The self-adjoint doubled charge

$$
\mathscr Q_v=
\begin{pmatrix}0&A^*\\ A&0\end{pmatrix},
\qquad
D(\mathscr Q_v)=D(A)\oplus D(A^*),
\tag{15}
$$

has square

$$
\mathscr Q_v^2=H_D\oplus AA^*,\qquad
AA^* =0_{\ker A^*}\oplus V_vH_DV_v^*.
\tag{16}
$$

These are identities of closed operators and domains. For every $E>0$,

$$
\operatorname{rank}\mathbf1_{(0,E]}(AA^*)
=\operatorname{rank}\mathbf1_{(0,E]}(H_D),
\qquad
\operatorname{rank}\mathbf1_{[0,E]}(AA^*)=\infty.
\tag{17}
$$

In particular $e^{-tAA^*}$ is not trace class for any $t>0$. Every finite-codimension form restriction of the partner still contains an infinite-dimensional zero subspace. After the full projection $I-\Pi_v$, its positive count is exactly the unknown Dirichlet count, with every multiplicity unchanged. A regularized boundary index might encode other information; it cannot be substituted for the finite ordinary count in [the core criterion](core-separation.md) without an additional estimate.

There is no self-adjoint realization of this same differential charge whose square is exactly $H_D$: its domain would necessarily be $D(H_D^{1/2})=H^1_0$, while $Q_{v,\min}$ is not self-adjoint by (12). The spectral square root $H_D^{1/2}$ is of course self-adjoint, but is not the local BFSS differential charge.

For all sixteen charges, $V_\alpha=Q_{\alpha,\min}H_D^{-1/2}$ obey the genuine bounded identities

$$
V_\alpha^*V_\beta+V_\beta^*V_\alpha
=2\delta_{\alpha\beta}I.
\tag{18}
$$

They follow by polarizing the common physical form norm. They are **isometries with boundary defects**, not sixteen self-adjoint Clifford generators on each Dirichlet eigenspace. Each individual partner in (16) has its own maximal-domain realization. No common sixteen-charge boundary Hamiltonian is asserted.

## Dirichlet partner trace

The Dirichlet operator domain is $H^2\cap H^1_0$ in the physical subspace, and its eigenvectors are smooth up to the sphere. On the boundary, both the multiplication term $B_vu$ and every tangential derivative of $u$ vanish. Equation (3) therefore proves (2). More generally, with $c_\alpha=c_{e_\alpha}$,

$$
\{c_\alpha(\nu),c_\beta(\nu)\}
=\delta_{\alpha\beta}I.
\tag{19}
$$

This is the actual normal $\mathrm{Cl}_{16}$ algebra. Its invertibility shows that $Q_\alpha u\in H^1_0$ would force both $u$ and $\partial_\nu u$ to vanish on the boundary. Zero extension and unique continuation for the elliptic eigenvalue equation then force $u=0$. Thus even the first partner of a nonzero Dirichlet eigenvector leaves the Dirichlet form domain.

One can also express the failure to commute with the Dirichlet spectral resolution. If $H_Du_i=E_i u_i$ and $H_Du_j=E_j u_j$, Green's identity, the interior charge algebra, and (2) give, for the convention that the inner product is antilinear in its first slot,

$$
(E_i-E_j)\langle u_i,Q_\alpha u_j\rangle
=\frac i2\int_{\partial B_R}
(\partial_\nu u_i)^*c_\alpha(\nu)\partial_\nu u_j\,dS.
\tag{20}
$$

This boundary matrix element is exactly what a local charge spectral-comparison argument must control. At equal energies the corresponding boundary pairing vanishes; this does not imply that the superpartner satisfies the Dirichlet condition.

## Coefficient scale

The actual matrix coefficients give a simple bound on the normal trace, but it is not small in the massive window. For a normalized Dirichlet eigenvector write

$$
K=\frac12\|\nabla u\|^2,\qquad
\mathsf V=\langle u,Vu\rangle,\qquad
\mathsf F=\langle u,Fu\rangle,\qquad
E=K+\mathsf V+\mathsf F.
$$

Rellich's identity for the dilation field $X$ on the ball, using quartic homogeneity of $V$ and linear homogeneity of $F$, is

$$
\frac R2\|\partial_\nu u\|_{L^2(\partial B_R)}^2
=2K-4\mathsf V-\mathsf F
=2E-6\mathsf V-3\mathsf F.
\tag{21}
$$

The sharper Yukawa estimate in [core-separation.md](core-separation.md), $\|F(X)\|\leq B_N|X|$ with $B_N=4\sqrt{2N(N^2-1)}$, and $\mathsf V\geq0$ yield

$$
\|\partial_\nu u\|^2\leq\frac{4E}{R}+6B_N,
\qquad
\left\|\gamma\left(\frac{Q_\alpha u}{\sqrt E}\right)\right\|^2
\leq\frac2R+\frac{3B_N}{E}.
\tag{22}
$$

At $R=Cs_N$, $s_N=\sqrt{N^2-1}N^{-1/6}$, and $E\in[a/(2N),b/(2N)]$, the second available bound is $O(N^{5/2})$, rather than a vanishing boundary estimate. This growing upper bound does not prove that the trace is large; it identifies the loss in the coefficient estimate. Neither the small interior charge norm $\|Q_\alpha u\|^2=E$ nor the positive global multiplet algebra supplies the missing boundary suppression.

## Boundary pressure

There is a substantially smaller bound at a shared radius if finitely many local levels are already low. Let $\lambda_j(R)$ be the ordered physical Dirichlet levels, with multiplicity, and fix $0<R_0<R_1$. Dilation to the unit ball gives an analytic family with fixed domain and coefficients $R^{-2}$, $R^4$, and $R$ in its kinetic, quartic, and Yukawa terms. Thus the ordered levels are locally absolutely continuous. At almost every radius one can choose an orthonormal eigenbasis diagonalizing the derivative within each degenerate eigenspace, and Hadamard's boundary formula gives

$$
-\lambda_j'(R)=\frac12\|\partial_\nu u_j(R)\|_{L^2(\partial B_R)}^2,
\qquad
\int_{R_0}^{R_1}\frac12\sum_{j=1}^J\|\partial_\nu u_j(R)\|^2\,dR
=\sum_{j=1}^J\bigl(\lambda_j(R_0)-\lambda_j(R_1)\bigr)
\leq J\lambda_J(R_0).
\tag{23}
$$

The same formula follows by differentiating the fixed-domain family and using (21); its boundary speed is one. Gauge invariance is preserved by the dilation. Positivity of $H_D$ supplies the last inequality. In particular there is a regular radius $R\in(R_0,R_1)$, with such a basis, for which

$$
\boxed{
\sum_{j=1}^J\|\partial_\nu u_j(R)\|^2
\leq\frac{2J\lambda_J(R_0)}{R_1-R_0}.
}
\tag{24}
$$

This radius is independent of the charge index. Formula (2) makes its pressure bound simultaneously applicable to all sixteen superpartners. Eigenvalue crossings do not require selecting a different radius for each branch.

## Ultraviolet leakage

Fix a radius, write $L_R=B_NR$, and choose $0<E<\Lambda$. Define

$$
\mathcal T_N(\Lambda,E;R)
=\frac{4\Lambda+6L_R}{R(\Lambda-E)^2}
+\frac{4\sqrt{2(\Lambda+L_R)}}{\Lambda-E}
+\frac{2D}{R(\Lambda-E)}.
\tag{25}
$$

There is a concrete physical resolvent trace estimate

$$
\boxed{
\left\|\partial_\nu(H_D-E)^{-1}\mathbf1_{[\Lambda,\infty)}(H_D)
\right\|_{L^2(B_R)\to L^2(\partial B_R)}^2
\leq\mathcal T_N(\Lambda,E;R).
}
\tag{26}
$$

The inverse in (26) is only on the displayed high spectral subspace, so it is well defined even when $E$ is a Dirichlet eigenvalue. For a normalized eigenvector $u_j$ of energy $E$, set

$$
\mathcal B_{\alpha,kj}
=\int_{\partial B_R}(\partial_\nu u_k)^*
c_\alpha(\nu)\partial_\nu u_j\,dS.
$$

Equation (20), Parseval, and trace duality give the exact sum and its bound:

$$
\boxed{
\begin{aligned}
\|\mathbf1_{[\Lambda,\infty)}(H_D)Q_\alpha u_j\|^2
&=\frac14\sum_{\lambda_k\geq\Lambda}
\frac{|\mathcal B_{\alpha,kj}|^2}{(\lambda_k-E)^2}\\
&\leq\frac{\mathcal T_N(\Lambda,E;R)}8
\|\partial_\nu u_j\|^2.
\end{aligned}}
\tag{27}
$$

In particular the ultraviolet sum converges and is controlled by the unweighted boundary pressure; no cutoff on the number of high levels is imposed.

Here is a direct proof of (26), retaining the actual matrix coefficients. For $\|f\|=1$, let $f_>=\mathbf1_{[\Lambda,\infty)}(H_D)f$ and $z=(H_D-E)^{-1}f_>$. The spectral theorem and $F\geq-L_R$ imply

$$
\|z\|\leq\frac1{\Lambda-E},\qquad
q[z]\leq\frac{\Lambda}{(\Lambda-E)^2},\qquad
\|\nabla z\|\leq\frac{\sqrt{2(\Lambda+L_R)}}{\Lambda-E}.
\tag{28}
$$

The estimate for $q[z]$ uses monotonicity of $\lambda/(\lambda-E)^2$ on $[\Lambda,\infty)$. Put $\mathscr D=X\cdot\nabla+D/2$. The inhomogeneous Rellich identity is

$$
\frac R2\|\partial_\nu z\|^2
=2q[z]-6\langle z,Vz\rangle-3\langle z,Fz\rangle
-2\operatorname{Re}\langle f_>,\mathscr Dz\rangle.
\tag{29}
$$

The $E$ term vanishes because $\operatorname{Re}\langle z,\mathscr Dz\rangle=0$ on $H^1_0$. Bound the last term by $2(R\|\nabla z\|+(D/2)\|z\|)$ and use (28), $V\geq0$, and $F\geq-L_R$. The result is exactly (25)–(26). The calculation is first valid for smooth data and extends to all $L^2$ data through the Dirichlet $H^2$ resolvent domain. For (27), Green's identity expresses the high spectral component as minus one half of the adjoint trace operator in (26) applied to $\gamma(Q_\alpha u_j)$; equation (2) supplies the further factor $1/2$ in its squared norm.

Combining this with the common radius in (24) gives an estimate for a whole selected massive subspace. Suppose $\lambda_J(R_0)\leq E_+$, choose $E_->0$, and at the selected radius retain the indices

$$
\mathcal I_R=\{1\leq j\leq J:\lambda_j(R)\geq E_-\}.
$$

Domain monotonicity puts their energies in $[E_-,E_+]$. Since $\mathcal T_N$ is increasing in its second argument, for every $\Lambda>E_+$ and every charge $\alpha$,

$$
\boxed{
\sum_{j\in\mathcal I_R}
\left\|\mathbf1_{[\Lambda,\infty)}(H_D)
\frac{Q_\alpha u_j}{\sqrt{\lambda_j(R)}}\right\|^2
\leq
\frac{J\lambda_J(R_0)}{4E_-(R_1-R_0)}
\mathcal T_N(\Lambda,E_+;R).
}
\tag{30}
$$

This is also a squared operator-norm bound for the normalized charge from the span of those $u_j$ to the high spectral subspace, by the Hilbert–Schmidt bound. The positive lower endpoint is essential; nothing here divides by an uncontrolled near-zero Dirichlet eigenvalue.

For the scale of interest, fix $0<C_0<C_1$, $0<a\leq b$, and $J$, and assume $\lambda_J(C_0s_N)\leq b/(2N)$. Take $R_0=C_0s_N$, $R_1=C_1s_N$, $E_-=a/(2N)$, and $E_+=b/(2N)$. Since $L_R=O(N^{7/3})$, $D=O(N^2)$, and $R,R_1-R_0\asymp N^{5/6}$, (30) proves, for every fixed $0<\delta\leq2$,

$$
\boxed{
\sum_{j\in\mathcal I_R}
\left\|\mathbf1_{[N^{1/3+\delta},\infty)}(H_D)
\frac{Q_\alpha u_j}{\sqrt{\lambda_j(R)}}\right\|^2
\leq C_{a,b,C_0,C_1,J,\delta}
\bigl(N^{-\delta}+N^{-2\delta}\bigr).
}
\tag{31}
$$

All sixteen inequalities hold at the same radius. Thus the very high Dirichlet levels do not by themselves defeat an $L^2$ leakage estimate. The coefficient bound reaches the intrinsic energy scale $N^{1/3}$, however, not the desired neighboring-level scale $1/N$. Substituting a cutoff and gap both of order $1/N$ into (30) gives no small bound. Controlling that intermediate and near-resonant part remains a separate problem.

## First energy moment

The ultraviolet norm control must not be upgraded to a Dirichlet form estimate. Equation (2) and unique continuation showed that $Q_\alpha u_j\notin D(H_D^{1/2})$ for every nonzero Dirichlet eigenvector. Therefore the spectral characterization of the form domain gives the sharp statement

$$
\boxed{
\sum_k\lambda_k|\langle u_k,Q_\alpha u_j\rangle|^2=\infty,
\qquad
\frac14\sum_{\lambda_k\ne\lambda_j}
\frac{\lambda_k|\mathcal B_{\alpha,kj}|^2}
{(\lambda_k-\lambda_j)^2}=\infty.
}
\tag{32}
$$

The omitted equal-energy eigenspace is finite dimensional and has finite contribution. Removing any finite set of levels likewise leaves the divergence. Thus every radius has a genuine ultraviolet form-domain defect, even when its boundary pressure is very small. What (27)–(31) control is the partner norm, not its first Dirichlet-energy moment. A proof using finite local charge matrices must either work with such bounded spectral weights or explicitly repair the boundary before estimating an energy form.

## Remaining count

The desired statement is still the ordinary physical estimate

$$
\lambda_{256}(H_D;Cs_N)\geq\frac{b/2+\gamma}{N}
\tag{33}
$$

for a suitable fixed $C$ beyond the known turning region. The present result gives an exact obstruction to obtaining (33) merely by completing the Dirichlet supercharges into a supersymmetric boundary problem and subtracting a finite number of zero modes.

A different elliptic self-adjoint charge boundary realization can have compact resolvent, but changes the boundary form domain in infinitely many directions. If such a realization has square form $\|Q_vu\|^2$ on a domain containing $H^1_0$, min–max gives its eigenvalues below the corresponding Dirichlet eigenvalues. An actual upper bound on its low count would therefore imply the desired Dirichlet bound. Establishing that count, including its nonlocal boundary condition and uniform rank dependence, remains necessary; a boundary index alone still does not give it.

The definite new output is the gauge-invariant infinite defect (12), the exact positive-count equivalence (17), the BFSS boundary matrix formula (20), the shared-radius ultraviolet norm estimate (31), and the unavoidable energy-moment divergence (32). They isolate the boundary information needed by this route while leaving both the local 256th-level question and Physics Atlas #70 unresolved.

The ninth-batch continuation proves [complete normalized leakage for a nonmultiplet finite compression](core-clifford-compression.md), then uses (20) and (31) to force [almost unit transfer to intermediate levels](core-boundary-transfer.md) under explicit finite-cluster endpoint hypotheses. It also rules out a common regular elliptic boundary realization preserving the full real sixteen-charge family. The possibility mentioned above of a single-charge compact boundary realization is distinct from that stronger simultaneous requirement.
