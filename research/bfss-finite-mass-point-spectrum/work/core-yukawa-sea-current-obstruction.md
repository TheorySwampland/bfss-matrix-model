# A Yukawa sea with small directional current variance

## Result

The selected vacuum, negative order-one Yukawa energy, and the new directional variance cap are compatible at the level of an admissible physical fermion fiber. In particular they cannot by themselves imply a uniform positive lower bound for the directional variance.

For every sufficiently large even $N=2k$, there is an explicit noncommuting two-direction configuration $y^{(N)}$ and a pure fermion vector $\Omega_N$ such that

$$
\boxed{
\begin{gathered}
x=2,\qquad U=\frac{4N}{\sqrt{N^2-1}},\qquad
P_0\Omega_N=\Omega_N,\qquad \|\Omega_N\|=1,\\
\|(\Phi+2U)\Omega_N\|\le Ch,\qquad
\langle\Omega_N,G_a\Omega_N\rangle=0\quad\text{for every }a,\\
\left\langle\Omega_N,\sum_i(\delta G_{y_i})^2\Omega_N\right\rangle
\le32h.
\end{gathered}
}
\tag{1}
$$

The vector is fixed by the stabilizer of the configuration, so it is an admissible gauge-equivariant fiber value. It is a ground state of the actual compressed Yukawa operator $P_0\Phi P_0$, retaining the complete inactive Fock factor.

At this configuration, the upper bound from [directional gauge current](core-directional-gauge-current.md) has the strictly positive limit

$$
4U^2-\frac{81U}{2x^2}\longrightarrow\frac{47}{2}.
\tag{2}
$$

Thus the sea passes that pointwise necessary bound with a large margin. The selected projection does not force the missing order-one lower variance.

The construction supplies no neighborhood section with small native energy, no control of its spatial derivative or full returned kinetic current, and no eigenstate. It is an obstruction to a specified pointwise lower-bound strategy, not a counterexample to the original spectral problem. These seventy-fifth-batch derivations are pending independent review.

## Exact Pauli configuration and balance

Use $d=N^2-1$, $h=d^{-1}$, $s=\sqrt{d/N}$, and $\delta=(Nd)^{-1/2}$. The accepted two-direction Pauli coefficient family is

$$
y_1=\frac a{\sqrt N}\sigma_3\otimes I_k,\qquad
y_2=\frac b{\sqrt N}\sigma_1\otimes I_k,\qquad
y_i=0\quad(i\ge3).
\tag{3}
$$

Choose positive $a,b$ by

$$
a^2+b^2=4,\qquad
a^2b^2=\frac{2N^3}{d^{3/2}}.
\tag{4}
$$

The product tends to two and is less than four for sufficiently large $N$, so the choice exists with both matrices nonzero.

The exact coefficient spectrum from [the Pauli phase calculation](core-interacting-phase-coercivity.md) gives

$$
x=2,\qquad
U=\frac{2d}{N^2}a^2b^2=\frac{4N}{\sqrt d},\qquad
E_{\min}(\Phi)=-\frac{4xN}{\sqrt d}
=-\frac{8N}{\sqrt d}=-2U.
\tag{5}
$$

The nonzero one-particle frequencies are $\nu_0=2x/\sqrt N=4/\sqrt N$. Consequently

$$
s\|\mathcal A_y\|=\frac{4\sqrt d}{N}\le4.
\tag{6}
$$

This is a fixed balanced positive-potential cap. The radial scalar quantity is $2Ux^2=32N/\sqrt d\to32>81/4$. Equation (2) follows directly from (5).

These facts concern the coefficient hypotheses used by the directional-current theorem. They do not assert membership in every additional observation mask used elsewhere in the research unit.

## Pure quasifree charge variance

Let $K$ be a real skew orthogonal covariance on the complete real one-particle space,

$$
K^{\mathsf T}=-K,\qquad K^2=-I,\qquad
\langle c_rc_s\rangle=\delta_{rs}-iK_{rs}.
\tag{7}
$$

It determines a pure quasifree fermion vector up to phase. For a real skew matrix $A$ and $\mathcal J(A)=-\frac i4\sum A_{rs}c_rc_s$, the four-point CAR expansion gives

$$
\langle\mathcal J(A)\rangle
=-\frac14\operatorname{Tr}(A^{\mathsf T}K),\qquad
\operatorname{Var}\mathcal J(A)
=\frac1{16}\|[A,K]\|_{\rm HS}^2.
\tag{8}
$$

For example, the variance also equals $\frac18(\|A\|_{\rm HS}^2-\operatorname{Tr}(AKAK))$; $K^2=-I$ converts it to (8). In particular,

$$
\operatorname{Var}\mathcal J(A)\le\frac14\|A\|_{\rm HS}^2.
\tag{9}
$$

For a color matrix $X$, put $A_X=\operatorname{ad}_X\otimes I_{16}$. The complete adjoint trace is

$$
\|A_X\|_{\rm HS}^2=32N|X|^2.
\tag{10}
$$

Thus whenever the total color mean vanishes,

$$
\boxed{
\|\delta G_X\Omega\|^2
\le8h|X|^2.
}
\tag{11}
$$

No restriction of the remaining Fock factor is made in this estimate.

## An unused gamma enforces zero color mean

For the two-direction configuration, choose two unused real gamma matrices $\Gamma_\ell=I_{\mathfrak g}\otimes\gamma_\ell$ and $\Gamma_m=I_{\mathfrak g}\otimes\gamma_m$, with distinct $\ell,m\in\{3,\ldots,9\}$.

Let $E_y$ and $b_y$ be the actual position and potential coefficient maps used to define the selected sixteen-mode vacuum. Since the position coefficient uses gamma-one terms in directions one and two while the potential coefficient uses $\gamma_{12}$,

$$
\Gamma_\ell E_y=-E_y\gamma_\ell,\qquad
\Gamma_\ell b_y=b_y\gamma_\ell,
\tag{12}
$$

and similarly for $\Gamma_m$. The color vector $[y_1,y_2]$ is orthogonal to $y_1,y_2$, so the active position and potential frames are orthogonal. In the notation of the actual vacuum equation,

$$
H_F=I,\qquad
\beta_\alpha=\frac12
\left(c(U_\alpha^{\rm act})-ic(V_\alpha^{\rm act})\right).
\tag{13}
$$

The selected real subspace $W$ is invariant under the unused gamma matrices. Therefore its inactive projection $\Pi$ commutes with them. The selected-vacuum covariance $K_{\rm sel}$ on $W$ anticommutes with $\Gamma_\ell$: the two frames in (13) have opposite signs under (12).

The real skew one-particle Yukawa matrix $\mathcal A_y$ anticommutes with each unused gamma. Hence its inactive compression

$$
\mathcal A_\Pi=\Pi\mathcal A_y\Pi
\tag{14}
$$

does as well. On the inactive space choose the pure sea covariance

$$
K_{\rm in}
=\varepsilon\,\mathcal A_\Pi|\mathcal A_\Pi|^\dagger
+P_{\ker\mathcal A_\Pi}\Gamma_\ell\Gamma_m.
\tag{15}
$$

Here $|\mathcal A_\Pi|=\sqrt{-\mathcal A_\Pi^2}$, and the sign $\varepsilon=\pm1$ is chosen to minimize the quadratic Yukawa energy in the fixed convention. With the covariance and spin-lift convention (7)--(8), it is the sign furnishing the negative filled sea. The conclusions below are independent of a simultaneous sign convention change.

The kernel is preserved by both unused gammas. Their product is real skew, has square $-I$, and anticommutes with $\Gamma_\ell$. Therefore (15) is a real skew orthogonal complex structure on the entire inactive space, including its zero modes. Both of its summands anticommute with $\Gamma_\ell$.

The full covariance

$$
K_{\rm tot}=K_{\rm sel}\oplus K_{\rm in}
\tag{16}
$$

is pure and realizes the selected vacuum exactly. Its vector $\Omega_N$ is a ground state of $P_0\Phi P_0$, and

$$
\Gamma_\ell K_{\rm tot}\Gamma_\ell=-K_{\rm tot}.
\tag{17}
$$

Every total color matrix $A_X$ commutes with $\Gamma_\ell$. Trace invariance and (17) imply $\operatorname{Tr}(A_X^{\mathsf T}K_{\rm tot})=0$. Thus every color mean vanishes exactly. Equation (11), summed over $X=y_i$, proves

$$
\langle\Omega_N,J\Omega_N\rangle
\le8h\sum_i|y_i|^2=32h.
\tag{18}
$$

The zero modes were given an explicit pure covariance; an inactive singlet or a maximally mixed replacement was not assumed.

## Selected compression costs only order h in Yukawa energy

The selected real subspace has dimension $32$. The finite-rank argument from [vacuum compression](core-gauge-current-vacuum-compression.md) applies equally to the Yukawa coefficient:

$$
\operatorname{rank}(\mathcal A_y-\Pi\mathcal A_y\Pi)\le64,\qquad
\delta\|\mathcal A_y\|\le Ch.
\tag{19}
$$

The Clifford trace-norm estimate gives

$$
\left\|\Phi-\delta\mathcal J(\Pi\mathcal A_y\Pi)\right\|\le Ch.
\tag{20}
$$

The inactive pure covariance in (15) minimizes the latter quadratic operator. Its ground energy therefore differs from $E_{\min}(\Phi)$ by at most $Ch$. Since $\Omega_N$ lies in its ground space, (5) and (20) give

$$
\boxed{\|B\Omega_N\|\le Ch.}
\tag{21}
$$

Equivalently, the exact selected compression has a scalar energy shift $O(h)$ and an off-vacuum block of norm $O(h)$. Both are retained in (20)--(21). No derivative of the moving selected projection is used in this pointwise estimate.

## Stabilizer and physical fiber

The common stabilizer of (3) in $SU(2k)$ is

$$
\mathcal S
=\{I_2\otimes g:\ g\in U(k),\ (\det g)^2=1\}.
\tag{22}
$$

Its identity component is $I_2\otimes SU(k)$. The other component is its product with

$$
z=e^{\pi i/k}I_{2k}\in Z(SU(2k)).
\tag{23}
$$

The active position and potential vectors are fixed by this stabilizer. The inactive projection, compressed Yukawa matrix, its kernel projection, and the unused gamma construction all commute with it. Thus the pure covariance (16) is stabilizer invariant, and its one-dimensional vacuum line is preserved.

The continuous character of $SU(k)$ on that line is trivial. The full gauge Fock module can be realized as the exterior algebra of eight complex adjoint copies, so the center of $SU(N)$ acts identically on the full module. The element (23) therefore fixes the line pointwise as well. This includes $k=1$, where the identity component is trivial.

Consequently $\Omega_N$ is fixed by the entire stabilizer. The orbit prescription

$$
\Omega_N(gy)=\mathcal U(g)\Omega_N(y)
\tag{24}
$$

is well-defined as a gauge-equivariant fiber assignment along that orbit. This establishes admissibility of the fiber value, not a neighborhood section or its native energy.

## What a finite charge family misses

The same vector obeys (11) for every real color direction $X$, not only the nine matrices in the configuration. Its real symmetric charge covariance matrix

$$
\mathcal C_{ab}
=\delta^2\operatorname{Re}
\langle G_a\Omega_N,G_b\Omega_N\rangle
\tag{25}
$$

therefore satisfies

$$
0\le\mathcal C\le8hI_d.
\tag{26}
$$

For any finite family $X_1,\ldots,X_r$,

$$
\boxed{
\sum_{\mu=1}^r
\|\delta G_{X_\mu}\Omega_N\|^2
\le8h\sum_{\mu=1}^r|X_\mu|^2.
}
\tag{27}
$$

In particular a bounded positive color observation of rank $r$ captures at most $8hr$ of this variance. The complete color Casimir can nevertheless remain order one: the exact color Ward identity $\operatorname{Re}\langle C\Omega_N,K\Omega_N\rangle =\langle\Omega_N,\Phi\Omega_N\rangle$ and the bounded full force column give a positive uniform lower bound for $\langle\Omega_N,\delta^2C_G\Omega_N\rangle$, since the Yukawa expectation tends to $-8$. This is consistent with (26), because the complete color space has dimension $d=h^{-1}$.

The exact normalized Lie commutator is

$$
[\delta G_X,\delta G_Y]
=-ih\,\delta G_{s[X,Y]}
\tag{28}
$$

with the fixed bracket convention. Starting from the $y_i$, define normalized nested directions by inserting $s[X,Y]$ at each bracket. On the capped Pauli family, every fixed-length nested direction has uniformly bounded Hilbert--Schmidt norm: at each step $s|[y_i,X]|\le s\|\operatorname{ad}_{y_i}\||X|\le C|X|$. Equation (27) then shows that every fixed finite family of such directions still has total variance $O(h)$.

Thus a finite Lie-generated family does not supply an order-one lower variance on this fiber. An observation capturing a fixed amount of its complete color variance needs a family with growing total squared coefficient norm, or a rank comparable to $d$ when the color weight is bounded. No native multiplier or source estimate uniform in such a growing family is proved here. The fixed-order commutator estimates cannot be silently used at growing Lie depth.

## Precise obstruction and next mechanism

The configuration and vector satisfy the actual selected-vacuum condition and a stronger pointwise Yukawa balance than the original $O(\sqrt h)$ requirement. Their directional current variance tends to zero, while the cap in (2) stays strictly positive. Therefore an order-one lower bound for $J$ cannot follow solely from these fiber conditions, even when stabilizer admissibility and the complete inactive ground sea are retained.

The construction does not satisfy the remaining hypotheses of an actual low-energy packet merely by being a compatible fiber. Such a packet must also pay the spatial variation of this polarization, the physical Gauss derivative, radial transport, and the complete force/kinetic source. None of those derivative costs is computed here. In particular (24) is not a claim that its orbit extension, or a neighborhood extension, has small native form energy.

A useful next estimate must exploit that spatial or source information, or control a color family of growing effective rank with its full domain and commutator costs. Repeating the selected-mode lower-bound argument or adding only a fixed collection of normalized Lie directions cannot eliminate the explicit fiber family above.

## Provenance

The exact Pauli one-particle spectrum and ground energy are the accepted formulas in [the interacting phase calculation](core-interacting-phase-coercivity.md). The full quasifree Wick identities are consistent with [the thermal Casimir calculation](core-thermal-casimir-band.md) and are stated here in the present spin-lift convention. The actual selected frame and its complete inactive factor come from [the actual vacuum equation](core-negative-vacuum-equation.md); the finite-rank compression estimate is from [vacuum compression](core-gauge-current-vacuum-compression.md).

The new derivation constructs a pure selected-vacuum sea using unused gamma matrices, proves exact vanishing of every color mean, matches the negative Yukawa floor to the actual $B$ balance, verifies stabilizer admissibility, and identifies the finite-rank charge-probe obstruction. One targeted helper derived the pure covariance and stabilizer argument. No spatial packet, native energy estimate, or exact eigenstate was inferred. No external source, forum, partner, other research unit, shared metadata edit, or git action was used.
