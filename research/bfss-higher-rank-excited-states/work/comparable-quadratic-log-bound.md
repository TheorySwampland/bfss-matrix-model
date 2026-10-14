# Comparable quadratic logarithmic bound

Date: 2026-10-14. Batch: 043. Status: a full-fiber logarithmic residual estimate, polynomial and smooth-coefficient commutator bounds, and a conditional nonlinear transfer estimate; pending independent review. The unit [ENTRY](../ENTRY.md) was reread fully. The [comparable critical profile](perpendicular-varying-profile.md) supplies the actual loxodromic quadratic block, including its exact complex-point certificate at $\gamma^2/t=1/10$. No old certificate is rerun. The argument below uses exact operator identities and elementary uncertainty bounds; no new numerical computation is needed.

The companion [comparable phase-space gap](comparable-phase-space-gap.md) supplies the physical transfer application. This note proves the logarithmic multiplier and the remainder estimates it uses.

## Result

Suppose a real quadratic operator has a two-dimensional hyperbolic configuration factor which, after a fixed metaplectic transformation, is

$$
Q_h=\beta\mathcal D+\omega\mathcal L,
\quad \beta>0,\qquad
\mathcal D=\frac12(x\cdot D+D\cdot x),\qquad
\mathcal L=x_1D_2-x_2D_1,
\quad D=-i\partial_x.
\tag{1}
$$

Allow all other coordinates and the complete Clifford module to remain in a Hilbert space $\mathscr H$. Let

$$
Q=Q_h\otimes I+I\otimes Q_{\mathrm{rest}}
\quad\hbox{on }L^2(\mathbb R^2;\mathscr H),
\tag{2}
$$

where the rest has its unitary quadratic evolution and may be indefinite. No eigenstate, energy level, product state, or fermion sector is selected. For a normalized test vector define

$$
W_2(v)=1+\||x|v\|^2+\||D|v\|^2.
$$

Then, uniformly for every real $\nu$,

$$
\boxed{\quad
\|(Q-\nu)v\|\ge
\frac{7\beta}{80\log(e+W_2(v))}.
\quad}
\tag{3}
$$

The estimate is valid for arbitrary entanglement with $\mathscr H$. A fixed metaplectic transformation replaces $W_2$ by at most a constant times the total second phase-space moment in the original coordinates.

The proof uses a logarithmic commutator whose commutator with a degree-$m$ polynomial has phase-space order at most $m-1$. Consequently the estimate can survive cubic and quartic perturbations for growing profiles. The precise nonlinear hypothesis and bound are given below; checking the actual curved physical transfer remains separate from this quadratic lemma.

## Exact logarithmic multiplier

Define on the Schwartz test space

$$
A=\log(1+|x|^2)-\log(1+|D|^2),
\qquad f(r)=\frac{r^2}{1+r^2}.
\tag{4}
$$

The second term is the Fourier multiplier with the displayed real symbol. Both terms preserve the Schwartz space. Rotation commutes with both radial logarithms, while the two dilation commutators have opposite signs. Thus

$$
\boxed{\quad i[Q,A]=2\beta\bigl(f(|x|)+f(|D|)\bigr).\quad}
\tag{5}
$$

The rest in (2), including the full constant Clifford matrix, commutes with $A$. Equation (5) is an exact bounded commutator identity on the common test core, not a scalar expectation in a chosen fiber state.

To obtain a strict lower bound, let $P$ be multiplication by the indicator of $|x|\le1/2$, and let $P'$ be the corresponding Fourier projection onto $|\xi|\le1/2$. With the unitary Fourier convention $(2\pi)^{-1}$ in two dimensions, the scalar-factor Hilbert–Schmidt bound is

$$
\|PP'\|\le\|PP'\|_{\mathrm{HS}}
=\frac{|B_{1/2}|}{2\pi}=\frac18.
\tag{6}
$$

Tensoring these projections with $I_{\mathscr H}$ preserves their operator norm. No Hilbert–Schmidt assertion is made on the infinite-dimensional full tensor product.

For any two orthogonal projections, $P+P'\le(1+\|PP'\|)I$. One direct proof writes the squared norm of $v\mapsto(Pv,P'v)$ as the norm of the block operator with identity diagonal and off-diagonal entries $PP'$ and $P'P$ on the two projection ranges. Hence

$$
(I-P)+(I-P')\ge\frac78I.
$$

Since $f(r)\ge1/5$ for $r\ge1/2$, equations (5)–(6) give the explicit operator inequality

$$
\boxed{\quad i[Q,A]\ge\frac{7\beta}{20}I.\quad}
\tag{7}
$$

## Multiplier norm and residual

The function $s\mapsto\log^2(e+s)$ is increasing and concave on $s\ge0$, because its second derivative is $2(1-\log(e+s))/(e+s)^2\le0$. Jensen's inequality for the position and momentum spectral measures of a normalized vector gives

$$
\begin{aligned}
\|Av\|
&\le\log(e+\||x|v\|^2)+\log(e+\||D|v\|^2)\\
&\le2\log(e+W_2(v)).
\end{aligned}
\tag{8}
$$

For every real $\nu$, symmetry and the commutator pairing imply

$$
\frac{7\beta}{20}
\le\langle v,i[Q,A]v\rangle
\le2\|(Q-\nu)v\|\,\|Av\|.
\tag{9}
$$

This proves (3). The energy center cancels exactly, so the constant is independent of $\nu$, including arbitrarily large positive or negative centers.

The pairing is used on the test core. It does not choose a self-adjoint extension of the nonlinear quartic operator. Compact smooth vectors in the original coordinates become Schwartz vectors under a metaplectic transformation, and the estimate applies to them. It also passes to limits for which the quadratic graph norm and the required moments converge.

## Hyperbolic factor and full fiber

The certified nonreal eigenvalues of the comparable configuration's dynamical matrix give a Hamiltonian quartet $\pm\beta\pm i\omega$, with $\beta>0$. Its four-dimensional real invariant symplectic space splits into two-dimensional expanding and contracting Lagrangian planes. The symplectic pairing between them is nondegenerate. Choose a real basis in the expanding plane with generator $\beta I+\omega J$, and the dual basis in the contracting plane. The latter generator is $-(\beta I+\omega J)^{\mathsf T}$. In these Darboux coordinates the real quadratic form is

$$
p\cdot(\beta I+\omega J)x,
$$

whose Weyl quantization is (1), after choosing the rotation sign. Its symplectic orthogonal complement contains every other mode and gives the rest in (2). This construction applies directly to one of the three separated, identical coupled blocks in the aligned comparable calculation. At the certified ratio the nonreal pair is distinct, so no Jordan collision enters this splitting.

The remaining orbital quadratic and the full frozen Clifford matrix act in $\mathscr H$. Their signs and spectra are unrestricted in the proof. In particular, possible cancellations between signed oscillator energies and fermion eigenvalues do not change (7). The metaplectic map acts on orbital variables and leaves the finite Clifford module intact.

The constants are uniform over a compact family for which $\beta$ stays positive and the chosen symplectic coordinate maps and their inverses stay bounded. No uniform normal-form claim across a collision or a changing-rank degeneracy is needed here.

## Polynomial commutator

For the following estimates, let $Z=(z_1,\ldots,z_n,D_1,\ldots,D_n)$ denote **all** canonical coordinates and momenta after the fixed symplectic change. For a normalized vector set

$$
\mathfrak M_k(v)=
\left(\sum_{j=0}^k\ \sum_{i_1,\ldots,i_j}
\|Z_{i_1}\cdots Z_{i_j}v\|^2\right)^{1/2},
\qquad \mathfrak M_0(v)=1.
\tag{10}
$$

These moments retain every coordinate; $n$ can be 45 before orbit treatment or the full normal dimension in a justified equivariant transfer. Different fixed linear canonical coordinates give equivalent seminorms at each finite order.

Every nonzero derivative of $\log(1+|x|^2)$ is bounded. Thus the basic commutators $[Z_j,A]$ are bounded position or Fourier multipliers. Commuting a canonical coordinate through one of these multipliers differentiates it again and remains bounded. For a word of length $m$, the exact Leibniz formula for its commutator with $A$ replaces at least one factor by such a bounded multiplier. Move that multiplier to the left using these further commutators. Every resulting term has a bounded multiplier followed by at most $m-1$ canonical factors.

Consequently every matrix-valued Weyl polynomial $P$ of degree at most $m$, with bounded finite-fiber coefficients, obeys

$$
\boxed{\quad
\|[P,A]v\|\le C_P\mathfrak M_{m-1}(v),\qquad m\ge1.
\quad}
\tag{11}
$$

The estimate is an operator-norm bound on the vector, not only a symbolic leading-order assertion. Constant matrix terms commute with $A$. A linear Clifford perturbation is therefore covered by the $m=1$ case. Weyl ordering may add lower-degree words but does not increase the degree in (11).

## Compact symmetry average

Suppose a compact group $H$ acts by unitary operators $U(h)$ implementing linear symplectic transformations on orbital variables and unitary transformations on the complete fiber, and $U(h)Q=QU(h)$. Include any unitary finite stabilizer components in $H$. Define, on the test space,

$$
A_H=\int_H U(h)AU(h)^*\,dh
\tag{12}
$$

with normalized Haar measure. Then $A_H$ commutes with $H$ and preserves its equivariant test space. Moreover

$$
i[Q,A_H]=\int_HU(h)i[Q,A]U(h)^*\,dh
\ge\frac{7\beta}{20}I.
\tag{13}
$$

Compactness bounds the symplectic matrices and their inverses. Applying (8) after each transformation, and then integrating the vector norm, gives

$$
\|A_Hv\|\le2\log(e+C_H\mathfrak M_1(v)^2).
\tag{14}
$$

Conjugating a degree-$m$ Weyl polynomial by these transformations preserves its degree and keeps its coefficients in a bounded set. The moment seminorms of $U(h)^*v$ are uniformly bounded by the corresponding seminorm of $v$. Therefore

$$
\|[P,A_H]v\|\le C_{P,H}\mathfrak M_{m-1}(v).
\tag{15}
$$

This supplies an isotropy-preserving multiplier without compressing to an oscillator or fermion state. The hypothesis here is a unitary compact action; antiunitary symmetry would require its separate sign convention in the commutator and is not silently included in this averaging formula.

## Smooth scaled coefficient

A useful extension covers a quartic polynomial multiplied by a slowly varying coefficient. Let $X$ denote any fixed commuting linear canonical position system, and put

$$
b_L=b(X/L),\qquad L\ge1.
$$

It is enough that a smooth extension of $b$ has the uniform Fourier bound

$$
\int(1+|\eta|)^5\|\widehat b(\eta)\|\,d\eta\le C_b.
\tag{16}
$$

The coefficient may be matrix valued. A bounded family of smooth compact extensions with sufficiently many uniform derivatives satisfies this condition. It is a concrete coefficient hypothesis to check in a curved transfer, not a conclusion about an unspecified remainder.

The Fourier representation of $b(X/L)$ uses Heisenberg translations $e^{i\eta\cdot X/L}$. Conjugation by each such translation shifts both hyperbolic position and momentum by constants of size at most $C|\eta|/L$. Since the gradients of the two logarithms are bounded, their difference under this shift is a bounded multiplier of norm at most $C|\eta|/L$. All finitely many derivatives of that difference obey the same bound. Thus

$$
\|[b_L,A]v\|\le C_bL^{-1}\|v\|.
\tag{17}
$$

For a polynomial $P$ of degree at most four, expand $[Pb_L,A]=P[b_L,A]+[P,A]b_L$. Moving the at most four canonical factors through the Heisenberg translation and the differentiated logarithm uses at most the fifth Fourier moment in (16). Commuting factors through $b_L$ itself similarly gives uniform moment bounds. Equations (11) and (17) therefore yield

$$
\boxed{\quad
\|[Pb_L,A]v\|\le C\bigl(\mathfrak M_3(v)+L^{-1}\mathfrak M_4(v)\bigr).
\quad}
\tag{18}
$$

The same statement holds for the reverse or symmetric ordering of these factors and for finite sums of them. Compact symmetry averaging preserves the bound, since the transformed coefficients and linear canonical systems satisfy uniform versions of the same hypotheses.

## Nonlinear residual bound

Suppose an **actual** unitary transfer gives, on its full test space,

$$
K_R=RQ+R^{-1/2}E_3+R^{-2}E_{4,R},
\tag{19}
$$

where $E_3$ is a polynomial of degree at most three and $E_{4,R}$ is either a degree-four polynomial or a finite sum of the factors covered by (18), with $L=R^{3/2}$ and uniform constants. Linear Clifford perturbations are included in $E_3$. In the symmetry-restricted case use $A_H$ and suppose the stated transfer and its remainder preserve that test domain.

The full $K_R$ is assumed symmetric on this test core, as it is for a unitary transfer of the actual formally symmetric expression. Individual ordered coefficient factors may be combined with their adjoints to express that symmetry.

Combining (7), (11), and (18) gives the exact lower estimate

$$
\begin{aligned}
\langle v,i[K_R,A_H]v\rangle
\ge{}&\frac{7\beta}{20}R
-C R^{-1/2}\mathfrak M_2(v)\\
&-C R^{-2}\mathfrak M_3(v)
-C R^{-7/2}\mathfrak M_4(v).
\end{aligned}
\tag{20}
$$

Omit the last term for a purely polynomial quartic remainder. The actual residual therefore satisfies, uniformly for every real $\lambda$,

$$
\boxed{\displaystyle
\|(K_R-\lambda)v\|\ge
\frac{\left[\frac{7\beta}{20}R
-C R^{-1/2}\mathfrak M_2(v)
-C R^{-2}\mathfrak M_3(v)
-C R^{-7/2}\mathfrak M_4(v)\right]_+}
{4\log(e+C_H\mathfrak M_1(v)^2)}.}
\tag{21}
$$

Here $[a]_+=\max(a,0)$. No estimate of the perturbation norm itself is substituted for its commutator; the one-order improvement in (11) is what permits growing widths.

For example, fix $C_0$ and suppose a normalized varying family obeys

$$
\mathfrak M_k(v_R)\le C_0 M_R^k\quad(1\le k\le4),
\qquad 1\le M_R\le\epsilon R^{3/4}.
\tag{22}
$$

Choose $\epsilon>0$ sufficiently small in terms of the fixed coefficients and $C_0$. The cubic error in (20) is at most $CC_0\epsilon^2R$; the quartic and smooth-coefficient errors are at most $CC_0\epsilon^3R^{1/4}$ and $CC_0\epsilon^4R^{-1/2}$. Hence, for large $R$,

$$
\boxed{\quad
\|(K_R-\lambda)v_R\|\ge c\frac{R}{\log R}.
\quad}
\tag{23}
$$

The Cartesian scaling $y=R\omega+R^{-1/2}z$ turns a balanced phase-space moment scale $M_R$ into configuration width $O(M_R/\sqrt R)$ and momentum width $O(\sqrt R M_R)$. Thus (22) permits configuration width of order $R^{1/4}$. These are phase-space moment assumptions; a configuration support bound alone does not imply them.

For the exact Cartesian polynomial expansion in the [previous note](perpendicular-varying-profile.md#varying-profile-transfer-boundary), hypothesis (19) holds on the ambient full 45-coordinate space, with no last term in (20). A fixed-center compact profile is not automatically an inherited equivariant section: its translated covariance contains the affine shift $R^{3/2}(k\omega-\omega)$. A physical normal-bundle transfer must treat those orbit directions before applying (21), and must verify its actual remainder against (16)–(19). The present lemma supplies the full-fiber estimate and checkable remainder conditions. It does not, by itself, assert a global approximate-spectrum exclusion or construct a physical quasimode.
