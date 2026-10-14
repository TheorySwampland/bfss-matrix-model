# SU(4) real distorted pole

Date: 2026-10-14. Batch: 043. Status: an actual physical-sheet exclusion, nonthreshold real-pole correspondence, finite eigenspace transfer, and complete sixteen-charge multiplicity theorem for the global SU(4) deformation. The new deduction awaits independent review. Positive child thresholds remain excluded from the finite-pole statement.

The unit [ENTRY](../ENTRY.md) was read in full in this batch and remains the governing task. Inputs are the actual [SU(4) global deformation and Fredholm assembly](su4-cluster-compatible-deformation.md), the [SU(4) channel spectrum](su4-channel-spectrum.md), its newly established [global charge graph](su4-cluster-compatible-deformation.md#global-charge-graph), and the dimension-independent Gaussian and charge-domain arguments in [SU(2) real distorted pole](su2-real-distorted-pole.md) and [holomorphic physical supercharge](holomorphic-physical-supercharge.md). The lower-rank local proofs are not rerun.

## Result

Let $H=H_4\ge0$ be the full physical SU(4) Hamiltonian, including every angular mode and the complete fermion module, and let

$$
H_\theta=H_4(i\theta),\qquad
a_\theta=e^{-2i\theta},\qquad 0<\theta<\theta_*.
$$

Here $\theta_*$ is small enough for the actual global common forms, analytic tests and charge graph. Define the closed wedge

$$
\mathcal W_\theta
=\{re^{-it}:r\ge0,\ 0\le t\le2\theta\}.
\tag{1}
$$

The **entire** distorted spectrum satisfies

$$
\boxed{\sigma(H_\theta)\subset\mathcal W_\theta.}
\tag{2}
$$

This includes exclusion of discrete distorted poles outside the wedge, beyond the prior essential-spectrum calculation.

Put

$$
\mathcal P_j=\sigma_{\rm p}(H_j)\cap(0,\infty),\qquad
\Lambda_2=\{0\}\cup\mathcal P_2,
$$

and retain the full positive SU(4) child threshold set

$$
\boxed{
\mathcal T_4
=\mathcal P_3\cup
\bigl[(\Lambda_2+\Lambda_2)\cap(0,\infty)\bigr].
}
\tag{3}
$$

For every $E>0$ with $E\notin\mathcal T_4$,

$$
\boxed{
E\in\sigma_{\rm p}(H)
\quad\Longleftrightarrow\quad
E\text{ is a pole of }(H_\theta-z)^{-1}.
}
\tag{4}
$$

Each such pole is of order one, its eigenvalue is semisimple, and

$$
\boxed{
\dim\ker(H-E)
=\operatorname{rank}\Pi_\theta(E)
=\dim\ker(H_\theta-E)
=256m_E<\infty,
}
\tag{5}
$$

for an integer $m_E\ge1$. Its even and odd dimensions are both $128m_E$. There is an explicit finite-dimensional transfer between the physical and distorted eigenspaces, intertwining their actual sixteen supercharges and compact symmetries. This does not assume that a physical eigenfunction can itself be evaluated at complex coordinates.

The statements at negative angle follow by adjoint reflection. No finite Riesz-space conclusion is asserted at zero or at any $E\in\mathcal T_4$.

## Actual Fredholm and analytic input

The proved global channel set is

$$
\Sigma_{4,\theta}
=\bigl[\sigma(H_3(i\theta))+a_\theta[0,\infty)\bigr]
\cup
\bigl[\sigma(H_2(i\theta))+\sigma(H_2(i\theta))
+a_\theta[0,\infty)\bigr].
\tag{6}
$$

The actual assembly gives

$$
\sigma_{\mathrm{ess,F}}(H_\theta)=\Sigma_{4,\theta},
\qquad
\operatorname{ind}(H_\theta-z)=0
\quad(z\notin\Sigma_{4,\theta}).
\tag{7}
$$

The set is closed, lies in $\mathcal W_\theta$, and has positive-real intersection exactly (3). It is invariant under addition of $a_\theta[0,\infty)$. Consequently its complement

$$
\Omega_\theta=\mathbb C\setminus\Sigma_{4,\theta}
$$

is connected: from any point of the complement the path $z-ta_\theta$ stays in it and eventually enters the opposite open half-plane. The initial negative coercive resolvent region therefore fixes the index and supplies a meromorphic resolvent on all of $\Omega_\theta$, with finite-rank principal parts. All nonreal child poles and two-child sums in (6) remain included.

The ambient configuration dimension at SU(4) is $9(4^2-1)=135$. Fix $b_0>0$ and let

$$
\mathscr D=\Pi_{\rm phys}
\{p(X)e^{-b_0|X|^2}:p\text{ is a finite fermion-valued polynomial}}.
\tag{8}
$$

This linear space is dense in the physical Hilbert space. For the actual direct global map $\Phi_s^{(4)}$, set

$$
T_s\psi(X)=\det D\Phi_s^{(4)}(X)^{1/2}
\psi(\Phi_s^{(4)}(X)),
\tag{9}
$$

with the branch continued from the identity and bilinear polynomial continuation in the Gaussian. This notation is used on the specified entire test space; no bounded complex pullback on all of $L^2$ is assumed.

The actual map fixes the origin and, on a sufficiently small parameter disk, obeys $\|D\Phi_s^{(4)}-I\|_\infty<\varepsilon<1/4$. Thus

$$
\operatorname{Re}\bigl[(\Phi_s(x)-\Phi_s(y))\cdot
(\Phi_s(x)-\Phi_s(y))\bigr]
\ge(1-2\varepsilon-\varepsilon^2)|x-y|^2.
\tag{10}
$$

The [complex Gaussian approximate-identity proof](su2-real-distorted-pole.md#complex-gaussian-totality) uses only (10), the near-one Jacobian branch and finite ambient dimension. It therefore gives for this actual map

$$
\overline{\operatorname{span}T_{i\theta}\mathscr D}
=\overline{\operatorname{span}T_{-i\theta}\mathscr D}
=\mathcal H_{\rm phys}.
\tag{11}
$$

Physical averaging commutes with (9) by gauge equivariance, so the ambient totality passes to the physical space. In particular, the smooth spatial cutoffs in $\Phi_s$ do not require an analytic spatial inverse for this conclusion.

The exact real unitary pullback and the holomorphic common form give, initially near a sufficiently negative real spectral parameter,

$$
\boxed{
\langle T_{-i\theta}\psi,
(H_\theta-z)^{-1}T_{i\theta}\phi\rangle
=\langle\psi,(H-z)^{-1}\phi\rangle,
\quad \psi,\phi\in\mathscr D.
}
\tag{12}
$$

These are the actual global test vectors and the actual global associated operator, not a tensor sum substituted for either side.

## Physical-sheet exclusion

The open set $\mathbb C\setminus\mathcal W_\theta$ is connected, contains a negative real neighborhood and the upper half-plane, and lies in $\Omega_\theta$. The physical resolvent on the right of (12) is holomorphic throughout that set because $H\ge0$. The left side is meromorphic there by (7). Uniqueness of continuation therefore extends (12) through that entire physical-sheet domain.

At any putative distorted pole $z_0$ outside $\mathcal W_\theta$, every tested Laurent coefficient must vanish. If $B_{-k}$ is an operator Laurent coefficient, then

$$
\langle T_{-i\theta}\psi,B_{-k}T_{i\theta}\phi\rangle=0
\quad(\psi,\phi\in\mathscr D).
$$

Both test families are total by (11), so $B_{-k}=0$. This removes the putative pole. There are no non-Fredholm spectral points outside the wedge by (7), and an index-zero Fredholm spectral point in this meromorphic region would be a pole. This proves (2).

The argument is a tested physical-sheet identity, not a numerical-range estimate and not a resolvent bound by spectral distance. It does not identify lower-sheet poles inside the wedge with physical eigenvalues.

## Nonthreshold real residue

Fix $E>0$ outside (3). Since the set (6) is closed and does not contain $E$, a complex neighborhood of $E$ lies in $\Omega_\theta$. Its distorted resolvent is either regular at $E$ or has a finite Laurent principal part. Approach through the physical upper half-plane,

$$
z_\eta=E+i\eta,\qquad \eta\downarrow0.
$$

Self-adjointness gives

$$
\|(H-z_\eta)^{-1}\|\le\eta^{-1},
\qquad
-(z_\eta-E)(H-z_\eta)^{-1}
\longrightarrow P_E:=\mathbf1_{\{E\}}(H)
\quad\text{strongly}.
\tag{13}
$$

The strong limit follows from the bounded spectral multiplier of modulus at most one. No isolation of the physical eigenvalue from its continuous spectrum is assumed.

Write

$$
(H_\theta-z)^{-1}
=\sum_{k=1}^r\frac{B_{-k}}{(z-E)^k}+R_{\rm reg}(z),
\tag{14}
$$

or take every principal coefficient to be zero at a regular point. The largest nonzero Laurent order in any pairing in (12) cannot exceed one by the first estimate in (13). Repeating for the remaining higher coefficients and using (11) gives

$$
B_{-k}=0\quad(k\ge2).
\tag{15}
$$

Thus the isolated real eigenvalue of $H_\theta$, if present, is semisimple. With the convention $(H_\theta-z)^{-1}$ its first coefficient is $B_{-1}=-\Pi_\theta(E)$, where $\Pi_\theta(E)$ is the finite-rank Riesz projection. The limit in (13) applied to (12) yields

$$
\boxed{
\langle T_{-i\theta}\psi,
\Pi_\theta(E)T_{i\theta}\phi\rangle
=\langle\psi,P_E\phi\rangle,
\qquad \psi,\phi\in\mathscr D.
}
\tag{16}
$$

Density of the original tests makes a nonzero physical atom visible on the right, so it forces a distorted pole. Conversely, (11) makes every nonzero distorted projection visible on the left. This proves (4).

The sesquilinear form on the right has rank $\dim\operatorname{Ran}P_E$, allowing infinite rank before this argument. The left form has rank exactly $\operatorname{rank}\Pi_\theta(E)$ because both transformed families are total. Hence

$$
\dim\ker(H-E)=\operatorname{rank}\Pi_\theta(E)
=\dim\ker(H_\theta-E)<\infty.
\tag{17}
$$

The last equality uses (15). This proves the finite-rank and semisimplicity portion of (5) without any statement about the analyticity of physical eigenfunctions.

## Finite eigenspace transfer

Equation (16) supplies more than equality of dimensions. Define

$$
\boxed{
\mathcal A_\theta(E)P_E\phi
=\Pi_\theta(E)T_{i\theta}\phi,
\qquad \phi\in\mathscr D.
}
\tag{18}
$$

If $P_E\phi=0$, (16) and totality of the negative-angle tests make the right side zero. Thus this is well defined. After (17), the linear space $P_E\mathscr D$ is the whole physical eigenspace: it is dense in a finite-dimensional space, hence equal to it. Similarly, $\Pi_\theta(E)T_{i\theta}\mathscr D$ is the whole distorted eigenspace. The pairing also makes (18) injective. It is therefore a finite-dimensional bijection

$$
\mathcal A_\theta(E):\ker(H-E)\longrightarrow\ker(H_\theta-E).
\tag{19}
$$

The opposite-angle construction gives its dual. The actual adjoint relation $H_\theta^*=H_{-\theta}$ yields $\Pi_\theta(E)^*=\Pi_{-\theta}(E)$. Consequently (16) implies

$$
\boxed{
\mathcal A_{-\theta}(E)^*\mathcal A_\theta(E)=I
\quad\text{on }\ker(H-E).
}
\tag{20}
$$

In particular the inverse in (19) is the restriction of $\mathcal A_{-\theta}(E)^*$. The individual transfer need not be unitary in the ambient distorted $L^2$ norm. Compact physical symmetries commute with $T_s$ and the projections, so (18) intertwines Spin(9), fermion parity and canonical conjugation on these finite spaces.

Formula (18) defines a transfer through entire **test vectors**, modulo the physical spectral projection. It is not the unproved formula $\mathcal A_\theta(E)u=T_{i\theta}u$ for an arbitrary eigenfunction $u$.

## Actual common charge domain

The charge assertion uses the separately established [global anchored charge estimate](su4-cluster-compatible-deformation.md#global-charge-graph), not only the quadratic form estimate. With $\mathcal Q_4=D(H^{1/2})$, it gives coefficient-holomorphic maps and

$$
\boxed{
\sum_{\alpha=1}^{16}
\|(Q_\alpha(s)-Q_\alpha(0))u\|^2
\le C|s|^2\bigl(q_4[u]+C\|u\|^2\bigr),
\qquad u\in\mathcal Q_4.
}
\tag{21}
$$

That estimate retains unrestricted child charge graphs, center derivatives, complete cancelling external fast charges and every spectator. Its complex local bounds are globalized by the first-order product rule and the finite invariant IMS cover, then anchored by the Banach-valued Cauchy estimate. Thus it applies to the same full global SU(4) map and half-density as (9). A square root of a scalar sectorial-form bound is not being substituted for (21).

The original physical charge closure has domain exactly $\mathcal Q_4$, is self-adjoint, and squares to $H$. The original-core proof in [holomorphic physical supercharge](holomorphic-physical-supercharge.md#original-charge-domain) is dimension-independent: its constant Clifford principal symbol is elliptic, invariant cutoffs have first-order commutator $O(R^{-1})$, and the deficiency pairing removes the polynomial symmetric multiplier. The identity $\|Q_\alpha u\|^2=q_4[u]$ on the physical compact core then identifies the charge graph with the physical form graph. No cluster-face boundary condition is introduced at rank four.

For clarity, the rest of the continuation is as follows. Put $Q=Q_\alpha(0)$ and $B_s=Q_\alpha(s)-Q$. Equation (21) gives a small $Q$-relative bound

$$
\|B_su\|\le a_s\|Qu\|+b_s\|u\|,
\qquad a_s+b_s\le C|s|.
\tag{22}
$$

For small $s$, the operators are closed on the common domain $\mathcal Q_4$. The real unitary identity and coefficient continuation give the formal adjoint inclusion with $Q_\alpha(\bar s)$. For sufficiently large $L$,

$$
\|B_s(Q\pm iL)^{-1}\|\le a_s+b_s/L<1.
$$

Both signs are surjective resolvent parameters, so the inclusion is equality, including adjoint domains. The continued physical form identity is

$$
q_{4,s}[u,v]
=\langle Q_\alpha(\bar s)u,Q_\alpha(s)v\rangle,
\qquad u,v\in\mathcal Q_4.
\tag{23}
$$

The associated-operator criterion in (23) says precisely that $Q_\alpha(s)v\in\mathcal Q_4$. Thus

$$
\boxed{
Q_\alpha(s)^*=Q_\alpha(\bar s),\qquad
Q_\alpha(s)^2=H_4(s),\qquad
D(Q_\alpha(s)^2)=D(H_4(s)).
}
\tag{24}
$$

Continuing the mixed-charge form identity and using this common square domain gives

$$
\boxed{
Q_\alpha(s)Q_\beta(s)+Q_\beta(s)Q_\alpha(s)
=2\delta_{\alpha\beta}H_4(s)
\quad\text{on }D(H_4(s)).
}
\tag{25}
$$

This justifies the sixteen actual continued charges on one physical domain. In particular, it does not define sixteen unrelated square extensions.

## Charge transfer and multiplicity

Each charge in (24) commutes with the Hamiltonian resolvent on its domain and hence preserves every finite isolated Riesz space. One can see the domain statement directly from $Q_\alpha(s)^2=H_4(s)$: for $w^2=z$ in the Hamiltonian resolvent set, $(Q_\alpha(s)\pm w)(H_4(s)-z)^{-1}$ supplies the inverse of $Q_\alpha(s)\mp w$. Contour integration then gives charge invariance of the Riesz range.

The original Gaussian test space in (8) is preserved by every physical $Q_\alpha(0)$, since its coefficients are polynomial and its derivative has constant Clifford coefficients; gauge projection commutes with it. On that space the actual coefficient chain rule gives

$$
Q_\alpha(s)T_s\phi=T_sQ_\alpha(0)\phi.
\tag{26}
$$

The transformed tests lie in the common charge domain: the near-identity complex Gaussian has strict quadratic decay, and the finitely many actual charge and half-density derivatives have the controlled polynomial coefficients of the global construction. Equation (26) is therefore an operator identity on these tests, not a formal calculation outside the domain.

Apply (18) to $P_EQ_\alpha(0)\phi=Q_\alpha(0)P_E\phi$, use (26), and commute the continued charge with its Riesz projection. This proves the explicit finite intertwining

$$
\boxed{
\mathcal A_\theta(E)Q_\alpha(0)|_{\ker(H-E)}
=Q_\alpha(i\theta)|_{\ker(H_\theta-E)}\mathcal A_\theta(E),
\quad\alpha=1,\ldots,16.
}
\tag{27}
$$

On the semisimple real pole space $H_\theta=E I$. Thus the finite operators

$$
\Gamma_\alpha=E^{-1/2}Q_\alpha(i\theta)
\big|_{\ker(H_\theta-E)}
$$

satisfy $\{\Gamma_\alpha,\Gamma_\beta\}=2\delta_{\alpha\beta}I$. The complex Clifford algebra on sixteen generators is $\operatorname{Mat}_{256}(\mathbb C)$, so this entire space is

$$
S_{256}\otimes\mathbb C^{m_E}.
\tag{28}
$$

Fermion parity anticommutes with every generator, and any one generator is an invertible parity-exchanging map. The two parity dimensions are therefore equal, giving (5). The transfer (27) identifies this with the physical positive-energy Clifford module. No individual ordinary Spin(9) component may be discarded when applying the factor $256$.

The same common-domain algebra gives a $256$ divisibility statement for any other finite isolated nonzero distorted pole, even a nonreal one, by taking the holomorphic square root of its finite invertible Hamiltonian restriction. Such a pole may have a multiplicity-factor nilpotent part; its identification with a physical eigenvalue is asserted only in (4).

## Threshold and spectral scope

For any compact positive interval disjoint from $\mathcal T_4$, (7) and (4) give finitely many physical eigenvalues, each of finite multiplicity. Accumulation of positive parent eigenvalues is not excluded at the inherited set (3). At those energies $H_\theta-E$ is non-Fredholm, so neither the Laurent expansion (14) nor the finite eigenspace conclusion is supplied by this argument.

Combining the full real essential intersection with (4) also gives the set identity

$$
\boxed{
\sigma(H_\theta)\cap[0,\infty)
=\{0\}\cup\mathcal T_4\cup\mathcal P_4.
}
\tag{29}
$$

At a member of $\mathcal T_4$, (29) is an essential-spectrum statement, not a finite-pole correspondence. The zero in the two-child threshold sum does not assume a normalizable child zero mode. Nonreal child poles still contribute their translated channel rays to (6).

The result promotes the SU(4) cluster deformation to a tested physical-sheet theorem and a precise nonthreshold real-pole theorem with the actual full charge domain. It neither proves absence of positive SU(4) eigenvalues nor constructs one; those questions are equivalent here to the corresponding nonthreshold real-pole question only on the stated complement of the child thresholds.
