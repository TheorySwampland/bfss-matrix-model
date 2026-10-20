# Fixed-rank inherited-threshold moment

Date: 2026-10-20. Batch: 061. Status: a weighted bootstrap for actual physical eigenvectors, including zero and every inherited threshold, from the new adaptive Mellin current and weighted physical source transfer. The earlier fixed-rank first moment is an accepted input. These new deductions await independent review. The unit [ENTRY](../ENTRY.md) was read in full.

## Theorem

For every fixed integer \(n\ge2\), finite \(M>0\), and exponent \(0\le s<5/2\), there is a finite constant \(C_{n,M,s}\) such that

$$
\boxed{
H_n\psi=E\psi,\qquad 0\le E\le M
\quad\Longrightarrow\quad
\|\rho^s\psi\|^2\le C_{n,M,s}\|\psi\|^2,
\qquad \rho=\langle X\rangle.
}
\tag{1}
$$

Here \(H_n\) is the complete physical SU(\(n\)) BFSS Hamiltonian. The norm includes all matrix coordinates and fermionic components, with the physical gauge restriction. There is no angular-sector restriction and no removal of inherited thresholds or child continua. Constants are uniform as a positive eigenvalue approaches zero, but are not quantified as \(n\) or \(M\) increases.

The exponent convention is literal: (1) concerns the norm \(\|\rho^s\psi\|\), or equivalently the quadratic mass \(\int\rho^{2s}|\psi|^2\). The accepted first-moment theorem has \(s=1/2\). The present result gives every \(s<5/2\); it does not include \(s=5/2\).

Two new inputs close the bootstrap:

* The [fixed-rank Mellin plateau current](fixed-rank-mellin-plateau-current.md) constructs a positive bounded-current family at every homogeneous degree \(5\le p<9\), with a necessary adaptive auxiliary weight.
* The [fixed-rank weighted current source](fixed-rank-weighted-current-source.md) transfers the physical source, refinement, and projection estimates with input weight \(\rho^a\). Its estimates hold for every fixed \(a\ge0\); the restriction \(a<2\) comes from the current.

The result is a direct eigenstate statement. It does not use a threshold limiting absorption estimate.

## Matched exponent

Fix

$$
0\le a<2,\qquad p=5+2a,\qquad
s_{\mathrm{out}}=a+\tfrac12=\frac{p-4}{2}.
\tag{2}
$$

For \(E>0\), form the finite normalized-charge orbit \((\zeta_I)_I\) of \(\psi\). It consists of the ordered products of \(Q_\alpha/\sqrt E\), with irrelevant fixed signs absorbed into the index. Every member is an eigenvector at the same energy and has norm \(\|\psi\|\). The normalized charges satisfy their exact Clifford relations on that eigenspace.

Write

$$
M_a^2=\sum_I\|\rho^a\zeta_I\|^2.
\tag{3}
$$

At \(E=0\), every physical charge annihilates \(\psi\). Use the singleton family and \(M_a=\|\rho^a\psi\|\); no zero-energy normalization is introduced.

The common geometric field has degree \(p\). Its Hessian has degree \(p-2=2a+3\), its positive mass has degree \(p-4=2a+1\), and its dual source weight is

$$
\rho^{p/2}=\rho^{a+5/2}.
\tag{4}
$$

This is exactly the source exponent proved by the weighted physical theorem. No extra half-power is lost in the refinement or projection step.

## Bounded current and adaptive weight

Fix the rank before choosing the finite family of cluster profiles. The Mellin note constructs a common convex homogeneous potential \(\Phi_p\) with exact protected plateaus for every proper partition. Put

$$
\begin{aligned}
q&=(p\Phi_p)^{1/p},&
h_L&=(1+q/L)^{-(p-1)},\\
\Psi_L'(v)&=v^{p-1}(1+v/L)^{-(p-1)},&
U_L&=\Psi_L(q).
\end{aligned}
\tag{5}
$$

On a center space, the natural homogeneous tree weight and its adaptive version are

$$
\begin{aligned}
w_p&=\sum_T\rho^{-(p+5)/2}
\prod_{C\text{ proper internal in }T}\rho_C^{-9/2},\\
W_{p,L}&=w_p h_L^{-1/2}.
\end{aligned}
\tag{6}
$$

The center radius in (6) is the homogeneous radius of that center space. On the exterior physical channel support it is comparable with \(\langle X\rangle\). A fixed inner modification handles the origin.

The factor \(h_L^{-1/2}\) is material. With the fixed weight \(w_p\), the usual bounded cutoff already gives a negative radial remainder at \(p=8\), \(r=L\). The Mellin note also gives an integral obstruction to repairing that range by merely slowing an ordinary fixed-weight cutoff. Thus positivity of the unbounded degree-\(p\) field would not suffice.

With (6), the exact nine-dimensional radial remainder is instead

$$
\begin{aligned}
\mathcal R_{W_{p,L}}[U_L]
&=r^{p-4}h_L Q_m(u),\\
Q_m(u)
&=12+\frac m2u-\frac{m(m-1)}2u^2
+\frac{m(m-2)}4u^3,\\
m&=p-1,\qquad u=\frac{L}{L+r},\qquad
Q_m(u)\ge\frac52(8-m)>0.
\end{aligned}
\tag{7}
$$

Here \(\mathcal R_w[U]=-w^{-1}\operatorname{div}(\operatorname{Hess}U\nabla w)-\Delta^2U/4\). The full isotropic identity adds the favorable internal-tree Laplacian term. At a normal-radius floor, criticality of each internal block cancels the anisotropic quadratic weight terms; the additional adaptive factor has controlled normal and macro derivatives. This establishes, throughout the complete finite partition construction,

$$
\operatorname{Hess}U_L\ge0,\qquad
\mathcal R_{W_{p,L}}[U_L]\ge c_{n,p}h_L\rho^{p-4},
\qquad c_{n,p}>0,
\tag{8}
$$

uniformly in \(L\). In particular, (8) is proved for the bounded family, including every transition.

On a retained partition \(\mathcal P\), the current is the actual plateau field extended independently of every complete child variable. Thus the product

$$
K_{\mathcal P}=
\sum_{C\in\mathcal P}H_{|C|}^{\mathrm{phys}}
-\tfrac12\Delta_y,
\qquad S_{\mathcal P}^2=K_{\mathcal P},
\tag{9}
$$

keeps all child operators. The macro current commutes with each of them. On a refinement collar the currents agree in the common fine coordinates and are inactive in the newly resolved directions.

For the symmetric first-order current \(A_{\mathcal P,L}\), its positive form \(\mathcal E_{\mathcal P,L}\) obeys

$$
\begin{aligned}
\mathcal E_{\mathcal P,L}[f]
&\ge c_{n,p}
\|h_{\mathcal P,L}^{1/2}R_{\mathcal P}^{a+1/2}f\|^2,\\
\|R_{\mathcal P}^{-(a+5/2)}A_{\mathcal P,L}f\|^2
+\|R_{\mathcal P}^{-(a+5/2)}
i[S_{\mathcal P},A_{\mathcal P,L}]f\|^2
&\le C_{n,p}\mathcal E_{\mathcal P,L}[f].
\end{aligned}
\tag{10}
$$

The first-order coefficients are bounded for each finite \(L\). The dependence of \(W_{p,L}\) on \(L\) changes the positive-form decomposition, but not the underlying current identity.

## Physical weighted source

Assume \(M_a<\infty\). The weighted source theorem proves, on the original physical annuli and comparable refinement collars,

$$
\sum_RR^{2a+5}
\bigl(\|B_R\|^2+\|B'_R\|^2+
\|F_{\Gamma,R}\|^2+\|G_{\Gamma,R}\|^2+
\|\kappa_R\|^2+\|\kappa'_R\|^2\bigr)
\le C_{n,M,a}M_a^2.
\tag{11}
$$

All finite channel and orbit indices are implicit. The corresponding retained-row graph errors have weight \(R^{2a+3}\); the physical complementary currents have weights \(R^{2a+3}\) on the free macro derivative and \(R^{2a+1}\) on mass.

There is a distinct estimate for an abstract corrected extension. Its active input scale is \(L_{\mathrm{act}}\), while its macro output satisfies only \(r\le C L_{\mathrm{act}}\). The complete spectator inverse can be nonlocal in child position. The proof multiplies the already constructed output by the macro weight and uses

$$
\begin{aligned}
\|r^{a+5/2}\mathcal D_{q,L_{\mathrm{act}}}v\|
&\le C L_{\mathrm{act}}^a\|v\|_{\mathcal V_f},\\
\|r^a Z_{q,L_{\mathrm{act}}}v\|_{\mathcal V_o}
+\|r^{a+1/2}Z_{q,L_{\mathrm{act}}}v\|
&\le C L_{\mathrm{act}}^{a-1}\|v\|_{\mathcal V_f}.
\end{aligned}
\tag{12}
$$

The right side is summed using the weight of the original physical fine input. No full child-position weight is commuted through the inverse. The extension's current is controlled even when \(r\ll L_{\mathrm{act}}\), using its improved free macro derivative of order \(L_{\mathrm{act}}^{-3/2}\).

The finite-row connection cancels the signed ordinary partition terms before estimates. On a projection switch the full two-column identity is retained. Consequently the complete bulk, ordinary, and interface contribution satisfies

$$
|\mathfrak R_{L,a}|
\le\epsilon\mathcal E_{L,a}
+C_{\epsilon,n,M,a}M_a^2.
\tag{13}
$$

At \(E>0\), splitting one charge into \(q=\pm\sqrt E\) components does not assert weighted contractivity of its spectral projections. Instead,

$$
\Pi_\pm(E)\zeta_I
=\tfrac12(\zeta_I\pm E^{-1/2}Q\zeta_I)
=\tfrac12(\zeta_I\pm\zeta_{I'}),
\tag{14}
$$

up to a fixed sign. The finite orbit therefore pays the weighted split uniformly as \(E\downarrow0\). The \(q\)-dependent corrected lift is applied separately to each component. At zero the singleton convention applies directly.

## Half-step gain

At fixed \(L\), the complete product graph and bounded-current regularization justify the exact weak matched-source identity. The cutoff approximation is removed at that fixed \(L\); the desired output moment is not assumed in this domain step. Applying (10) to the bulk source and (13) to the assembled ordinary contribution, then absorbing a sufficiently small \(\epsilon\), gives

$$
\mathcal E_{L,a}\le C_{n,M,a}M_a^2
\qquad(L>0).
\tag{15}
$$

Physical reconstruction has the same target weight. The fast and projection complements, and the retained-row differences, have squared mass \(O(R^{-3}n_R^2)\); multiplying by \(R^{2a+1}\) costs only \(R^{2a-2}n_R^2\), below the available \(R^{2a}n_R^2\) budget. In a completed abstract extension its retained part is exactly the direct-fine coefficient. In a deep coarse region the complete coarse child is retained. Estimate (12) pays the complementary correction between them.

Thus (15) bounds a regularized physical mass

$$
\sum_I\int \rho^{2a+1}
\left(1+\frac{C_{n,p}\rho}{L}\right)^{-(p-1)}
|\zeta_I(X)|^2\,dX
\le C_{n,M,a}M_a^2.
\tag{16}
$$

Only this scalar mass lower bound is used in the limit. Its weight increases to \(\rho^{2a+1}\), so monotone convergence proves the actual physical half-step

$$
\boxed{
M_a<\infty,\quad 0\le a<2
\quad\Longrightarrow\quad
M_{a+1/2}^2\le C_{n,M,a}M_a^2.
}
\tag{17}
$$

The constants depend on the upper bound \(M\), not a positive lower endpoint for \(E\). All inverses used in the source transfer act on growing fast complements. Neither a child energy gap nor a threshold distance occurs.

## Bootstrap

The accepted [fixed-rank first moment](fixed-rank-global-current-first-moment.md) supplies \(s=1/2\) uniformly for every eigenvector in \(0\le E\le M\). It applies to every normalized-charge partner, so it supplies (3) at \(a=1/2\). Applying (17) successively at \(a=1/2,1,3/2\) gives

$$
\frac12\longrightarrow1\longrightarrow\frac32
\longrightarrow2,
\qquad p=6,7,8.
\tag{18}
$$

The singleton zero-energy family follows the same steps. For \(0\le s\le2\), the result now follows from \(\rho\ge1\). If \(2<s<5/2\), choose

$$
a=s-\tfrac12\in(3/2,2),\qquad p=4+2s<9.
\tag{19}
$$

The established exponent-two bound supplies \(M_a\), again for every orbit member. One further application of (17) gives the chosen \(s\). This proves (1).

This last step matters: iteration only at half-integers would stop at \(s=2\), while applying the forbidden input \(a=2\) would require the unproved endpoint field \(p=9\).

## Threshold projection

Let \(\tau\in[0,M]\) be any actual eigenvalue, including an inherited threshold, and let \(\Pi_\tau\) be its complete eigenspace projection. That eigenspace is finite dimensional by the accepted first-moment compactness argument. Define \(\mathcal H_s=\{u:\rho^su\in\mathcal H\}\) with its indicated norm and use the usual dual completion for negative \(s\).

Since (1) holds for every vector in the eigenspace, it gives

$$
\|\rho^s\Pi_\tau\|_{\mathcal H\to\mathcal H}
\le C_{n,M,s}^{1/2},
\qquad
\boxed{\Pi_\tau:\mathcal H_{-s}\longrightarrow\mathcal H_s
\text{ is bounded},\quad 0\le s<5/2.}
\tag{20}
$$

Indeed the sandwiched extension is
\(\rho^s\Pi_\tau\rho^s=(\rho^s\Pi_\tau)(\rho^s\Pi_\tau)^*\).
In particular, for \(1<s<5/2\), orthogonality to the complete threshold eigenspace passes to weak limits in \(\mathcal H_{-s}\). This is a projection statement, not a threshold resolvent estimate.

The moments also give a concrete domain consequence for the accepted [complete true-flow generator](su5-refinement-flow-compatibility.md). It has
\(G_n=-i(V_n\cdot\nabla+\operatorname{div}V_n/2)\),
\(|V_n|\le C_n\rho\), and bounded divergence. With a bounded truncation \(w_R\) of \(\rho\), the physical eigenvector IMS identity and the Yukawa bound \(\mathcal Y_n\ge-C_n\rho\) imply

$$
\tfrac12\|\nabla(w_R\psi)\|^2
\le E\|w_R\psi\|^2
+\tfrac12\||\nabla w_R|\psi\|^2
+C_n\|\rho^{1/2}w_R\psi\|^2.
\tag{21}
$$

The exponent \(s=3/2\) makes the right side uniformly bounded. Letting \(R\to\infty\) gives \(\rho\nabla\psi\in L^2\). Compact cutoff and local smooth approximation in the true-flow core then yield

$$
\psi\in D(G_n),\qquad
\|G_n\psi\|\le C_{n,M}\|\psi\|,
\tag{22}
$$

for all these eigenvectors, including threshold atoms. No second generator derivative or threshold LAP is inferred.

## Endpoint channel coefficient

The restriction \(s<5/2\) has a concrete nine-dimensional channel interpretation. In an outer binary center \(y\in\mathbb R^9\), let

$$
u(y)=\chi(|y|)|y|^{-7},
\qquad
T=-\tfrac12\Delta_y,
\tag{23}
$$

where \(\chi\) vanishes near zero and equals one outside a fixed ball. Then \(Tu\) is smooth and compactly supported, but

$$
\int_{|y|>R}|y|^{2s}|u(y)|^2\,dy
=|\mathbb S^8|\int_R^\infty r^{2s-6}\,dr
<\infty
\quad\Longleftrightarrow\quad s<5/2.
\tag{24}
$$

This example can retain the matched first-order structure. If the complete child product has a positive atom \(\phi\) with charge eigenvalue \(q>0\), take the complete channel charge \(S\) with
\(S^2=H_{\mathrm{child}}+T\), \(H_{\mathrm{child}}\phi=q^2\phi\), and put

$$
f=\frac{S+q}{2q}(\phi u),\qquad
F=\frac{\phi Tu}{2q}.
\tag{25}
$$

Then

$$
(S-q)f=F,\qquad
Sf=qf+F,\qquad S(qf)=q^2f+qF.
\tag{26}
$$

The source is compact in the outer center, and \(f=\phi u+O(r^{-8})\). Thus even compact matched channel sources do not force the endpoint moment. This is a conditional complete-channel example; it neither assumes that a positive BFSS child atom exists nor constructs a parent eigenstate.

For the scalar opening equation \(Tu=g_{\mathrm{eff}}\) with compact source, the \(r^{-7}\) coefficient is the monopole

$$
c_{\mathrm{tail}}
=\frac{2}{7|\mathbb S^8|}
\int_{\mathbb R^9}g_{\mathrm{eff}}(y)\,dy.
\tag{27}
$$

For (23) it equals one, since
\(\int Tu=(7/2)|\mathbb S^8|\).
In an actual threshold channel, \(g_{\mathrm{eff}}\) is the complete projected second-order source, including the interaction and ordinary localization terms; formally the matched charge equation contributes \((S+q)F\). The present weighted source theorem does not prove an integrable effective source with vanishing monopole, or an asymptotic expansion assigning (27) to every parent state. Establishing that cancellation is additional information needed to cross this endpoint by the channel argument.

The new theorem therefore stops at (1). It gives neither all polynomial moments, increasing-energy rates, nor existence or absence of positive eigenstates.
