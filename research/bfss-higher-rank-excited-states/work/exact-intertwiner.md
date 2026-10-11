# Exact intertwiner

Research date: 2026-10-12. The original all-rank positive point-spectrum assertion remains unresolved. This note derives an obstruction to an exact finite-order local lift of an SU(2) rotation sector. It allows arbitrary fast profiles and Clifford coefficients and does not require annihilation by any separate fast charge. The new deductions remain subject to review.

## Result

In a separated-block gauge chart containing a regular SU(2) block, there is no nonzero finite-order differential lift of the form

$$
(Jf)(B,u,z)=\sum_{|\alpha|\le m}
A_\alpha(B,u,z)\,\partial_B^\alpha f(B)
$$

that intertwines the actual higher-rank Hamiltonian with $h_2+\varepsilon$ on an entire smooth SU(2) gauge-singlet core. Here $B$ denotes the internal SU(2) coordinates, $u$ the other block and center coordinates, and $z$ the off-block coordinates. The coefficients may be arbitrary smooth maps between the finite slow and full Clifford fibers, with arbitrary normalizable dependence on the added coordinates. The same conclusion holds on any fixed Spin(9) isotypic core, when differential order is measured in the remaining shape variables. The constant shift $\varepsilon$ is arbitrary.

The conclusion concerns an operator identity on the sector core. It does not exclude an energy-dependent construction defined only on selected eigenvectors, an integral or infinite-order lift, or a construction that changes the internal coordinate map. It also does not exclude an individual higher-rank eigenstate.

The mechanism is a mismatch of kinetic principal symbols after exact gauge reduction. Lower-order slow-fast cancellations, including all fermion and potential terms, cannot remove that mismatch for a finite-order local operator.

## Exact kinetic symbol

Use the slice and notation of [the supplied fast analysis](../input/openai/threshold-bound-state/sections/04-fast-analysis.tex), Lemma `lem:slice` and formula `fast:gauge-momentum`, at OpenAI/math commit `adc7f1241b42e322a6451854ab7e4b4c146bf78a`. Work at the original scale, before any fast dilation. Thus

$$
X=b+z,\qquad b\in\mathfrak k_0^9,
\qquad z\in e^\perp\otimes\mathfrak n,
\qquad z_e=0,
$$

and $K_e=\operatorname{ad}(b_e)|_{\mathfrak n}$ is invertible. For an orthonormal fast color basis $n_A$, set

$$
w_A=-K_e^{-1}n_A,\qquad [w_A,b_e]=n_A.
$$

The missing off-block momentum in direction $e$ is exactly

$$
p_e^{A,\mathrm{off}}
=-\sum_{r\ne e}\langle[w_A,b_r+z_r],p_r\rangle
\quad\text{modulo an order-zero fermion term}.
$$

Write $(\xi,\zeta)$ for the slow and fast cotangent variables. Define

$$
\begin{aligned}
(C(b,z)\xi)_A
&=\sum_{r\ne e}
\langle\Pi_0[w_A,z_r],\xi_r\rangle,\\
(D(b,z)\zeta)_A
&=\sum_{r\ne e}
\langle\Pi_\perp[w_A,b_r+z_r],\zeta_r\rangle.
\end{aligned}
$$

The complete scalar principal symbol of the gauge-reduced kinetic operator is therefore

$$
\sigma_2(h_N)(b,z;\xi,\zeta)
=\frac12\left(
|\xi|^2+|\zeta|^2+|C(b,z)\xi+D(b,z)\zeta|^2
\right).
$$

This follows by retaining the squares of all ambient momentum components. Coefficient ordering, the orbit-spin term, density conjugation, and the fermionic potential affect only lower differential orders. In particular, on a lifted function whose rapidly varying part depends only on slow coordinates,

$$
\sigma_2(h_N)(\xi,0)
=\frac12|\xi|^2+\frac12|C(b,z)\xi|^2.
$$

The undeformed direct-sum cluster Hamiltonian has slow symbol $\frac12|\xi|^2$. Thus the difference is the nonnegative scalar quadratic polynomial

$$
q(b,z;\xi)=\frac12|C(b,z)\xi|^2.
$$

The term responsible for this difference is already visible in the supplied exact charge remainder `fast:R-coordinate`: it is the term containing $\Pi_0[w_A,t_r]p_{b_r}$. Its smallness under a cluster dilation does not make it vanish at finite separation.

## Principal intertwining equation

More generally, let $L$ be any slow Schrödinger operator with the direct-sum cluster kinetic metric and arbitrary smooth lower-order matrix coefficients. Consider a finite-order fiber-local differential operator

$$
Jf(b,z)=\sum_{|\alpha|\le m}A_\alpha(b,z)\partial_b^\alpha f(b),
$$

and suppose $h_NJ=JL$ on smooth slow test sections. If $a_m(b,z;\xi)$ is its degree-$m$ principal symbol, the terms with $m+2$ derivatives of $f$ give

$$
\boxed{\qquad q(b,z;\xi)\,a_m(b,z;\xi)=0.\qquad}
$$

Differentiating the coefficients $A_\alpha$ gives at most $m+1$ slow derivatives. Fast derivatives acting on them also have lower order in $f$. Matrix potentials and Clifford signs cannot change the scalar order-$m+2$ identity.

For every $z\ne0$, the polynomial $q$ is nonzero on the physical slow cotangent space. To see this, choose a nonzero component $z_r$ and a block-central color $Q$ with $[Q,z_r]\ne0$. Such a $Q$ exists because every off-block color has a nonzero character under some block center. Use the slow covector $\xi_r=Q$, with all other components zero. It is a physical covector: block centers are unaffected by residual block gauge transformations. Then

$$
(C\xi)_A
=\langle[w_A,z_r],Q\rangle
=\langle w_A,[z_r,Q]\rangle,
$$

which cannot vanish for every $A$, because the $w_A$ form a basis of $\mathfrak n$. Hence $q(b,z;\cdot)$ is a nonzero scalar polynomial. The polynomial identity $q a_m=0$ forces every matrix entry of $a_m$ to vanish. An $L^2$ coefficient cannot be supported solely at $z=0$; for smooth coefficients continuity gives the same conclusion. Descending the finite differential order proves $J=0$.

Residual gauge reduction causes no loophole in this comparison. Work on the regular stratum of the slow block quotient, where arbitrary smooth local sections have arbitrary quotient jets. Orbit derivatives are represented by order-zero Clifford actions. The central cotangent directions used above remain available after this reduction. Singular strata have measure zero and cannot support a nonzero normalizable lift.

## Direct SU(2) lift

The argument also applies when the input depends only on the internal SU(2) variable $B$, and all center and remaining block variables are absorbed into the coefficients $A_\alpha$. Choose the partition $2+(N-2)$, with $1$ replacing the second summand at $N=3$. Write

$$
b_i=c_i+B_i+B_i^{\mathrm{other}}.
$$

The symbol of $h_2$ is the internal part of $\frac12|\xi|^2$. Thus the same highest-order equation holds with $\xi$ supported only in the SU(2) block. It remains to verify that $q$ is not identically zero on the physical internal cotangent space for almost every $(B,u,z)$.

Use the SU(2)-gauge-invariant and Spin(9)-invariant function

$$
\rho(B)=\frac12\sum_i\|B_i\|^2.
$$

Its internal gradient has $\xi_i=B_i$. The extra symbol becomes

$$
q(b,z;d\rho)
=\frac12\sum_A\left|
\left\langle w_A,\sum_{r\ne e}[z_r,B_r]\right\rangle
\right|^2.
$$

For almost every $B$, at least one transverse $B_r$ is nonzero. A nonzero traceless Hermitian two-by-two matrix acts nontrivially on the rectangular off-block space joining that SU(2) block to the other block. Therefore the linear map

$$
z\longmapsto\sum_{r\ne e}[z_r,B_r]
$$

is not identically zero. Its kernel is a proper linear subspace of the fast coordinate space and has measure zero. Outside this kernel, $q(b,z;d\rho)>0$, so $q$ is a nonzero polynomial on the physical internal cotangent space. The highest-order coefficient of a proposed lift must vanish almost everywhere. Repeating the argument proves the stated direct SU(2) result.

This also explains why replacing the center motion by an arbitrary bound profile does not evade the calculation: center dependence enters $A_\alpha$, while the fatal highest-order term is already detected by an internal radial derivative. Adding any constant energy shift to $h_2$ changes only order zero.

## Fixed rotation sector

On the generic internal SU(2) configuration stratum, regard $B$ as a real $9$-by-$3$ matrix. Its three positive, distinct singular values give local shape coordinates after spatial and color rotation. For any fixed Spin(9) type, the remaining angular and Clifford data form a finite-dimensional fiber over this shape space. The isotypic core consists locally of arbitrary smooth compactly supported sections of that finite-dimensional bundle. Color and spatial orbit derivatives act on its finite angular fiber and do not raise shape differential order.

Consequently the preceding principal-symbol argument applies to a finite-order local lift defined on the entire isotypic core. The covector $d\rho$ is a shape covector and is unchanged by both groups, so it still proves that the scalar polynomial $q$ is nonzero for almost every target point. The polynomial no-zero-divisor argument forces the leading shape symbol to vanish, and induction again gives a zero operator.

Thus an exact lift of one of the accepted compact SU(2) sectors cannot consist of a finite number of internal derivatives with local coefficients in a separated-block chart. This includes finite products of polynomial or Clifford differential operators acting on any chosen transverse profile: after applying the product rule, such an expression has the displayed form.

The assumption that the identity holds on the sector core matters. An equation imposed only on particular eigenfunctions supplies fewer independent jets and is outside the theorem. A nonlocal integral transform or an infinite derivative expansion also escapes the finite-order leading-symbol argument. No assertion about its existence is made.

## Constant fermion alternative

A related algebraic alternative is a coordinate-independent projector in the full fermion module that would select an additional invariant sector. Its only possibilities are the two parity projections and their sums.

Here is the commutant calculation. Put $d=N^2-1$ and let $A_a$ be real skew adjoint matrices for $\mathfrak{su}(N)$, rescaled for this calculation so that $-\sum_aA_a^2=NI_d$. The rescaling does not change the generated Lie algebra. The linear Yukawa coefficients are the spin representatives of

$$
A_a\otimes\gamma^i\in\mathfrak{so}(16d).
$$

First, their color anticommutators span all $\operatorname{Sym}(d)$. Under $\operatorname{Sym}(d)\cong\operatorname{Sym}^2\mathfrak{su}(N)$, the map

$$
\Phi(S)=\sum_{a,b}S_{ab}A_aA_b
$$

is minus the split adjoint Casimir. Its characteristic identity is

$$
(\Phi+N)(\Phi+N/2)(\Phi-1)(\Phi+1)=0.
$$

This is equation (25) and the type-$A$ parameters in Table 1 of [Isaev–Krivonos, arXiv:2106.04470v2](https://arxiv.org/pdf/2106.04470v2), after the displayed normalization; unused low-rank factors cause no problem. The nonzero constant term makes $\Phi$ invertible, proving the spanning claim.

For completeness, the remaining Lie generation is explicit. With distinct spatial indices, commutators give

$$
[A\otimes\gamma^i,B\otimes\gamma^j]
=\{A,B\}\otimes\gamma^{ij}.
$$

Hence all $\operatorname{Sym}(d)\otimes\gamma^{ij}$ occur. Commuting two such elements with the same bivector gives $\mathfrak{so}(d)\otimes1$; with disjoint bivectors it gives $\mathfrak{so}(d)\otimes\gamma^{ijkl}$. Commuting elements with two disjoint four-indices gives $\mathfrak{so}(d)\otimes\gamma^{i_1\cdots i_8}$, which is the degree-one spin space by nine-dimensional Clifford volume duality. Finally, commuting a four-form and a vector sharing one index gives $\operatorname{Sym}(d)\otimes\gamma^{ijk}$. Here anticommutators of all real skew $d$-by-$d$ matrices span $\operatorname{Sym}(d)$ for $d\ge3$.

Clifford degrees $0,1,4$ span $\operatorname{Sym}(16)$ and degrees $2,3$ span $\mathfrak{so}(16)$. Thus

$$
\operatorname{Lie}\langle A_a\otimes\gamma^i\rangle
=\mathfrak{so}(d)\otimes\operatorname{Sym}(16)
\oplus\operatorname{Sym}(d)\otimes\mathfrak{so}(16)
=\mathfrak{so}(16d).
$$

The complex Clifford module is the sum of the two inequivalent half-spin representations of this Lie algebra. Its commutant is therefore

$$
\mathbb C\mathbf1\oplus\mathbb C(-1)^F.
$$

The constant-matrix conclusion also holds if commutation is required only on the physical core and the matrix preserves that core. A generic nine-matrix configuration has gauge stabilizer equal to the center, which acts trivially on the fermion module: one can realize that module as the exterior algebra on eight copies of the complexified adjoint representation. A physical core section can therefore take an arbitrary fermion value at a generic configuration. Since $[h_N,P]=[V_F(X),P]$ is an order-zero polynomial matrix for constant $P$, its vanishing on every such section forces it to vanish on the open regular configuration set, and hence identically. Every individual Yukawa coefficient must then commute with $P$.

A coordinate-dependent multiplication matrix $P(X)$ commuting with $h_N$ on the full Cartesian core is also constant: the first-order coefficient of $[h_N,P]$ is $-\nabla P\cdot\nabla$, so $\nabla P=0$. Thus it reduces to the same parity algebra. This last coordinate-dependent statement requires the full Cartesian core; it does not classify all multiplication operators commuting only after imposing the Gauss law. Neither statement addresses differential or nonlocal symmetries such as superspin.

## Remaining requirement

The finite-order lift theorem removes an exact construction that survives the earlier common-fast-kernel test in principle: arbitrary fast components are allowed, but their dependence on the internal eigenfunction cannot terminate at finite differential order while retaining the same block-coordinate pullback. Any successful construction of this kind must introduce nonlocal internal dependence, infinite-order response, or a different coordinate correspondence, or exploit identities valid only on the chosen on-shell states.

None of these alternatives has been constructed here. The actual all-rank question still requires exact eigenvectors or a valid counterexample, with all open-channel couplings treated at finite separation.
