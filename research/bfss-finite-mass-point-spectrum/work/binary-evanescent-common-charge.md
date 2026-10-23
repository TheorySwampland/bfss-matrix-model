# An evanescent normal branch of all sixteen charges

Batch 81 continuation: the [formal completion](binary-evanescent-formal-completion.md) extends this branch through every order without logarithms and realizes it by an actual physical section with a flat charge residual. Its radial-cutoff energy cost is asymptotic to $2\sqrt2\,R_0$; exact exterior existence and global matching remain open.

## Result

The complete rank-two charge system has an even, gauge-compatible and Spin(9)-invariant evanescent formal branch through its first physical transport equation. An actual exterior test section realizes this first jet with the explicit residual below. Its leading fast level is the actual lowest positive residual-neutral oscillator level. All sixteen leading equations have one common solution, the complete first transport obstruction is canceled by a definite radial power, and the first correction has a nonzero open-fast component.

Use the canonical relative center $C\in\mathbb R^9$, put $R=|C|$, and choose the trace-normalized color basis $t^a=\sigma^a/\sqrt2$. Then the fast frequency, lowest positive neutral energy and decaying phase are

$$
\omega=\sqrt2R,\qquad
\lambda=2\sqrt2,\qquad
k=\sqrt{2\lambda}=2\cdot2^{1/4},\qquad
S(R)=\frac{2k}{3}R^{3/2}.
\tag{1}
$$

In the actual intrinsic slice, after its positive density unitary and normalized fast scaling, there are explicit finite oscillator sections $v_0(e)$ and $v_1(e)$, $e=C/R$, such that the physical section associated with

$$
\boxed{
\Phi(R,e)=e^{-S(R)}R^{-1/4}
\left[v_0(e)+R^{-3/2}v_1(e)\right]
}
\tag{2}
$$

has, for every original charge,

$$
\boxed{
\|Q_{2,\alpha}\Phi(R,e)\|_{\rm fast}
\le C R^{-11/4}e^{-S(R)},
\qquad\alpha=1,\ldots,16.
}
\tag{3}
$$

A fixed physical fast gate is included when the section is realized on the actual tube; its error is smaller than every displayed power. The estimate is uniform in $e$ and concerns the exterior charge residual. An inner radial cutoff has its own retained commutator.

Let $P_{\rm f0}$ be the actual fast-vacuum projection, and normalize the slow Spin(8) singlet $y_e$ in the $44$ and the fast Gaussian/sea $\chi_e$. The first correction obeys

$$
\boxed{
P_{\rm f0}v_1(e)
=-\frac7{8\sqrt\lambda}\,\chi_e\otimes y_e\ne0.
}
\tag{4}
$$

Thus actual normal-to-open feedback does occur, while its radial behavior is $R^{-7/4}e^{-S(R)}$ and has no $R^{-9}$ binary amplitude. The nonzero feedback is not an argument for a nonzero algebraic amplitude.

This construction does not give an exact exterior or global common zero mode, and it does not give a low-energy trial vector after an inner cutoff. It shows concretely that the sixteen-charge compatibility, honest Weyl action and first complete physical transport do not eliminate the normal decay mechanism left by [the invisible-kernel theorem](binary-invisible-logarithmic-decay.md). The unresolved exact boundary matching cannot be replaced by the absence of such a branch.

## Actual positive neutral level

At the commuting rank-two background, there are sixteen real transverse bosonic coordinates, thirty-two fast Majorana generators and sixteen slow Majorana generators. All Clifford tensor products below are graded. The accepted scalar-center calculation in [the fast analysis](../input/openai/threshold-bound-state/sections/04-fast-analysis.tex), `fast:neutral-square`, gives, on the residual-neutral fast space,

$$
\{E_\alpha,E_\beta\}=2\delta_{\alpha\beta}H_{\rm f},
\qquad E_\alpha^2=H_{\rm f}.
\tag{5}
$$

The full central Gauss cancellation precedes (5); a residual charge term is not discarded on charged vectors. Every $E_\alpha$ preserves the neutral space and its fast energy levels.

In a color-complex polarization the fast vacuum fills eight fermion modes and leaves eight empty. Its energy and central charge are zero. Every elementary positive excitation has energy $\omega$ and charge $+1$ or $-1$. There are eight bosonic and eight fermionic choices of each sign. Consequently the lowest positive neutral level has one excitation of each sign:

$$
\mathcal V_\omega=\ker(H_{\rm f}-2\omega),
\qquad\dim\mathcal V_\omega=16\cdot16=256.
\tag{6}
$$

This is an eigenspace of the actual neutral oscillator. It is not an independently inserted supersymmetric spectator module.

At fixed $e$, define on $\mathcal V_\omega$ and the full relative Clifford module

$$
a_\alpha=\frac{E_\alpha}{\sqrt{2\omega}},
\qquad
b_\alpha=\sqrt2(\Gamma^e\theta_{\rm slow})_\alpha,
\qquad
d_\alpha=\frac{a_\alpha+i b_\alpha}{2}.
\tag{7}
$$

The actual graded realization makes the two Clifford systems anticommute. Thus

$$
\{d_\alpha,d_\beta\}=0,
\qquad\{d_\alpha,d_\beta^*\}=\delta_{\alpha\beta}.
\tag{8}
$$

The actual tensor space has dimension $256^2=2^{16}$, so it is one irreducible module for these sixteen annihilators. Their common kernel is one dimensional, with projector

$$
\boxed{
P_{\rm ev}=2^{-16}\prod_{\alpha=1}^{16}
(1-i a_\alpha b_\alpha).
}
\tag{9}
$$

The factors commute. If $H_{\rm f}=\lambda R$ on this level, the leading charge after multiplying by $e^{-S}$ is $E_\alpha+iS'(R)b_\alpha/\sqrt2$. Equations (1) and (7) make it $2\sqrt{\lambda R}\,d_\alpha$, so (9) cancels all sixteen leading rows simultaneously.

## Symmetry and honest Weyl sign

The stabilizer Spin(8) rotates the span of the annihilators in (8), hence preserves their common line. Spin(8) has no nontrivial continuous one-dimensional character, so that line is invariant under the stabilizer. Its parity and disconnected Weyl sign can be fixed without guessing a phase.

Let $a_{i,+}^*,a_{i,-}^*$ be the charged bosonic creators, $i\perp e$, and put

$$
\beta_e=\frac1{\sqrt8}\sum_{i\perp e}
 a_{i,+}^*a_{i,-}^*\chi_e.
\tag{10}
$$

It is the normalized bosonic trace excitation, equivalent to a multiple of the trace of the squares of all sixteen real creators. It is neutral, Spin(8)-invariant and even. The honest permutation law of the fast vacuum in the accepted fast-line construction applies to it as well: root exchange interchanges the two charged creators, and the trace introduces no additional sign.

The relative $256$-dimensional module decomposes under Spin(9) as $44\oplus84\oplus128$. Its Spin(8)-fixed subspace is one dimensional, in the even $44$, spanned by the normalized tensor

$$
y_e\ \propto\ (e_i e_j-\delta_{ij}/9)|s_{ij}\rangle.
\tag{11}
$$

It satisfies $y_{-e}=y_e$. The slow sign change $\theta_{\rm slow}\mapsto-\theta_{\rm slow}$ acts by the even slow grading on this vector. Therefore $\beta_e\otimes y_e$ has the correct physical Weyl sign.

Its projection under (9) is nonzero. To see this with the actual grading, write $b_\alpha=\Gamma_{\rm f}\otimes b_{0,\alpha}$. The common equations imply

$$
(i\Gamma_{\rm f}a_\alpha\otimes1)v
=(1\otimes b_{0,\alpha})v.
\tag{12}
$$

The operators $i\Gamma_{\rm f}a_\alpha$ form an irreducible Clifford system on the fast $256$-dimensional space. For a unit common vector, its reduced fast density therefore commutes with this system and equals $I/256$. Contracting with the unit vector $\beta_e$ has norm $1/16$. Spin(8) invariance makes that contraction a multiple of $y_e$. Choose the common phase so

$$
\langle\beta_e\otimes y_e,v_0(e)\rangle=\frac1{16}.
\tag{13}
$$

This proves that the line is even and has the physical Weyl sign. Equivalently one can normalize $P_{\rm ev}(\beta_e\otimes y_e)$. The construction is intrinsic on the transverse bundle, Spin(9)-equivariant and compatible across the antipodal identification. No global tangent frame on $S^8$ is chosen.

## Complete first coefficient

Use the exact intrinsic physical coordinate and density unitary from [intrinsic gluing](binary-intrinsic-channel-gluing.md), specialized to the scalar rank-one child. Rescale transverse coordinates by $x=\sqrt\omega\,z$, with the normalized sixteen-dimensional oscillator unitary. Write $\widehat H_{\rm f}=H_{\rm f}/R$ and $\widehat E_\alpha=E_\alpha/\sqrt R$ in this fixed scaled space. Define

$$
\Delta=\widehat H_{\rm f}-\lambda,
\quad c_\alpha=(\Gamma^e\theta_{\rm slow})_\alpha,
\quad L_\alpha=\widehat E_\alpha+i k c_\alpha,
\quad \Pi=\mathbf1_{\{\lambda\}}(\widehat H_{\rm f}).
\tag{14}
$$

Then $L_\alpha^2=\Delta$, $\{L_\alpha,L_\beta\}=2\delta_{\alpha\beta}\Delta$, and $L_\alpha|_{\Pi}=2\sqrt\lambda\,d_\alpha$.

On each fixed finite oscillator section, the original physical charge, conjugated by $e^{-S(R)}R^b$, has the expansion

$$
Q_{2,\alpha}\bigl(e^{-S}R^b v\bigr)
=e^{-S}R^b\left[
R^{1/2}L_\alpha v+R^{-1}\mathcal R_\alpha(b)v
+O(R^{-5/2})\right].
\tag{15}
$$

This equation defines $\mathcal R_\alpha(b)$ as the first coefficient of the original operator, rather than a selected subset of its terms. It includes the angular derivative, normalized fast-scaling derivative, reconstructed gauge momentum, fermion connection, half-density and quadratic-fast potential row. Its dependence on the radial power is exactly

$$
\mathcal R_\alpha(b)=\mathcal R_\alpha(0)-i b c_\alpha.
\tag{16}
$$

The expansion and its remainder follow directly from the actual coefficient class: the intrinsic metric and gauge map are analytic in $z/R$, which becomes $R^{-3/2}x$ after scaling; the original potential has degree two in a charge. The first coefficient is a finite oscillator-polynomial differential operator, and its action on $v_0$ has finite oscillator bandwidth. Taylor remainders are bounded by Gaussian moments. A physical fast cutoff inside a fixed larger tube is inserted after taking these coefficients; its Gaussian tail gives a smaller error than every fixed inverse power. Every retained half-density and gauge factor is differentiated before this expansion.

For calculating the diagonal transport coefficient, it is convenient to use the complete Hamiltonian. The radial kinetic term in this density normalization is $-\tfrac12(\partial_R^2+8R^{-1}\partial_R)$, up to the fast-scaling connection and terms of order $R^{-2}$. Define its anti-Hermitian scaling generator by

$$
\mathcal A=\frac{x\cdot\partial_x+8}{2}.
\tag{17}
$$

The normalized scaling sends $\partial_R$ to $\partial_R+\mathcal A/R$. Consequently the full coefficient of $R^{-1/2}$ in $H_2(e^{-S}R^b v_0)$ is

$$
\boxed{
K_bv_0=
\left[k(b+17/4)I+k\mathcal A+Y_1\right]v_0,
\qquad Y_1=R^{1/2}Y_{\rm mix}.
}
\tag{18}
$$

The $17/4$ is $4+1/4$: the nine-dimensional radial measure contributes four and $S''/2$ contributes one quarter. The normal-coordinate metric corrections, orbit and density scalar potentials, angular kinetic terms and fast quartic potential start at $R^{-2}$ in this Hamiltonian calculation. The exact reconstructed momentum has no radial-eikonal correction at the axial ray because its fast transverse coordinate is perpendicular to $e$. The $k\mathcal A$ column does have order $R^{-1/2}$ and remains in (18); it is not omitted because its diagonal is zero.

## Actual Yukawa mean

Take $J(z_1,z_2)=(-z_2,z_1)$. In the canonical color normalization the mixed Yukawa term and scalar fast charges are

$$
\begin{aligned}
Y_{\rm mix}&=i\sqrt2\sum_{i\perp e,a}
(Jz_i)_a\,\theta_{\rm f}^{a\mathsf T}\Gamma^i\theta_{\rm slow},\\
E_\alpha&=K_\alpha-\omega T_\alpha,\qquad
T_\alpha=\sum_{i\perp e,a}(Jz_i)_a
(\Gamma^i\Gamma^e\theta_{\rm f}^a)_\alpha.
\end{aligned}
\tag{19}
$$

The minus sign in the second line is the transpose sign of $\Gamma^i\Gamma^e$. The common equation $b_\alpha v_0=i a_\alpha v_0$ gives

$$
\theta_{{\rm slow},\beta}v_0
=\frac{i}{\sqrt{2\lambda R}}
\Gamma^e_{\beta\alpha}E_\alpha v_0,
\qquad
Y_{\rm mix}v_0
=\frac1{\sqrt{\lambda R}}
\sum_\alpha T_\alpha E_\alpha v_0.
\tag{20}
$$

The second identity also retains the skew-transpose sign when the fast spinor index is contracted. Maximal entanglement from (12) converts its expectation into the normalized trace on the actual level $H_{\rm f}=2\omega$.

Differentiate the exact neutral identity $E_\alpha^2=H_{\rm f}$ at fixed physical fast coordinates. Since $\partial_\omega E_\alpha=-T_\alpha$, and since the derivative of the energy $2\omega$ is two, the finite-level Hellmann identity gives

$$
\frac1{256}\operatorname{Tr}_{\mathcal V_\omega}
(T_\alpha E_\alpha)=-1.
\tag{21}
$$

In taking this trace, $E_\alpha$ preserves the level, so the two terms in the differentiated square have equal traces. Therefore

$$
\boxed{
\langle v_0,Y_1v_0\rangle
=-\frac{16}{\sqrt\lambda}=-4k.
}
\tag{22}
$$

The scaling generator $\mathcal A$ changes boson occupation by $\pm2$, so $\Pi\mathcal A\Pi=0$. These are exact finite-level identities, with no numerical spectral sign test.

## Simultaneous transport solution

The exact physical superalgebra controls the complete coefficient (15). On $v_0$, it gives

$$
L_\alpha\mathcal R_\beta(b)v_0
+L_\beta\mathcal R_\alpha(b)v_0
=2\delta_{\alpha\beta}K_bv_0.
\tag{23}
$$

Derivatives of the leading radial factor cause no extra term on this vector because $L_\alpha v_0=0$. Equation (23) comes from the actual gauge-physical algebra before coefficient extraction.

On the resonant level, apply a second $L_\gamma$ to (23), using an index different from $\gamma$ and the off-diagonal equation. It follows that $\Pi K_bv_0$ is killed by every $L_\gamma$. The common kernel is the line spanned by $v_0$. Thus the whole resonant obstruction is its scalar expectation, not an unexamined vector in the $65536$-dimensional resonant space. Equations (18) and (22) give

$$
\Pi K_bv_0=k(b+1/4)v_0.
\tag{24}
$$

Consequently the unique first transport power is $b=-1/4$.

Put $K=K_{-1/4}$ and $\mathcal R_\alpha=\mathcal R_\alpha(-1/4)$. The off-resonant part is solved by the actual frozen fast inverse

$$
v_{1,\perp}=-\Delta^{-1}(1-\Pi)Kv_0.
\tag{25}
$$

This inverse is only the finite-level inverse of $\widehat H_{\rm f}-\lambda$, on the finite oscillator bands actually generated by (18). It is not the full physical normal Schur inverse. The diagonal equation in (23) shows $L_\alpha v_{1,\perp}=-(1-\Pi)\mathcal R_\alpha v_0$ for every $\alpha$: after applying $L_\alpha$ to the difference, use invertibility of $L_\alpha^2=\Delta$ on this complement.

For the resonant part set

$$
f_\alpha=-\frac{\Pi\mathcal R_\alpha v_0}{2\sqrt\lambda},
\qquad\mathcal N_d=\sum_\alpha d_\alpha^*d_\alpha,
\qquad
v_{1,\parallel}=\sum_\alpha
 d_\alpha^*(\mathcal N_d+1)^{-1}f_\alpha.
\tag{26}
$$

Equation (23) and (24) imply $d_\alpha f_\beta+d_\beta f_\alpha=0$, including the diagonal. The elementary CAR identity

$$
d_\beta\sum_\alpha d_\alpha^*f_\alpha
=(1+\mathcal N_d)f_\beta
\tag{27}
$$

on each number degree proves $d_\beta v_{1,\parallel}=f_\beta$. There is no inverse at a vanishing number eigenvalue in (26). This choice is orthogonal to the common vacuum. Combining (25) and (26) defines the finite section $v_1$ and gives

$$
L_\alpha v_1+\mathcal R_\alpha v_0=0
\quad\text{for all }\alpha.
\tag{28}
$$

Every construction is covariant, so $v_1$ retains even parity, residual neutrality, Spin(9) equivariance and the physical Weyl law. Substitution in (15) proves (3). The derivative of $R^{-3/2}v_1$ and all next physical coefficient terms are part of its $O(R^{-5/2})$ residual.

## Nonzero open-fast feedback

The complete first correction in (25) contains the fast ground level. This component can be calculated without expanding the entire finite vector. Let $P_{\rm f0}$ denote that level, tensored with the full slow module. The oscillator identities give

$$
\mathcal A\chi_e=-\sqrt2\,\beta_e,
\qquad
P_{\rm f0}\mathcal A\beta_e=\sqrt2\,\chi_e.
\tag{29}
$$

Differentiate the actual equation $E_\alpha\chi_e=0$ in $R$. Since $\partial_R\chi_e=\mathcal A\chi_e/R$ and $\partial_RE_\alpha=-\omega T_\alpha/R$,

$$
E_\alpha\mathcal A\chi_e=\omega T_\alpha\chi_e,
\qquad
P_{\rm f0}T_\alpha E_\alpha\Pi
=-2P_{\rm f0}\mathcal A\Pi.
\tag{30}
$$

The second identity is its adjoint, using $\mathcal A^*=-\mathcal A$ and $E_\alpha^2=2\omega$ on $\Pi$. Equation (20) therefore gives

$$
P_{\rm f0}Y_1v_0
=-\frac{32}{\sqrt\lambda}P_{\rm f0}\mathcal Av_0
=-8kP_{\rm f0}\mathcal Av_0.
\tag{31}
$$

The radial scaling column in (18) supplies the companion $+k\mathcal A$. Thus

$$
P_{\rm f0}Kv_0=-7kP_{\rm f0}\mathcal Av_0,
\qquad
P_{\rm f0}v_1=-\frac{7k}{\lambda}P_{\rm f0}\mathcal Av_0.
\tag{32}
$$

Only the bosonic trace excitation can contribute to $P_{\rm f0}\mathcal Av_0$. Using the phase and normalized overlap (13),

$$
P_{\rm f0}\mathcal Av_0
=\frac{\sqrt2}{16}\chi_e\otimes y_e.
\tag{33}
$$

Equations (32)–(33) prove (4). This is a concrete coupled correction: discarding the radial fast-scaling derivative would replace seven by eight and give the wrong coefficient.

The intrinsic fast-ground coefficient of (2) consequently begins as

$$
-\frac7{8\sqrt\lambda}
R^{-7/4}e^{-S(R)}y_e.
\tag{34}
$$

It is nonzero, obeys the required quadrupole angular symmetry, and has every finite position moment. Its algebraic $R^{-9}$ coefficient vanishes. Actual normal-to-open mixing, even after the first complete common-charge transport, need not be algebraic mixing.

## Boundary consequence and limit

The section (2) is an actual physical exterior test section with the residual (3). Multiplication by a fixed inner radial cutoff $\eta$ gives

$$
Q_{2,\alpha}(\eta\Phi)
=\eta Q_{2,\alpha}\Phi+[Q_{2,\alpha},\eta]\Phi.
\tag{35}
$$

The second term is retained. Its ratio to the rapidly decaying exterior norm is not asserted small. In particular this construction does not bypass the physical exterior Hardy inequality or produce an additional zero vector.

For an actual zero mode the complete normal reconstruction still contains the term $\mathsf D^{-1}\mathsf Q[H_2,\chi]\Omega$, as displayed in [the rank-two boundary equation](binary-rank-two-collar-transfer.md), equation (27). Equations (2)–(34) identify a symmetry-compatible asymptotic mechanism in which that normal behavior can couple to an exponentially decaying open coefficient. They do not identify the full nonlocal inverse with the finite inverse in (25), remove its inner source, or solve the matching problem at finite radius.

The exact question for injectivity remains whether a global common zero mode can occupy this rapidly decaying branch with the actual inner data. The present result does not decide that question. It does remove a proposed shortcut: the mere presence of all sixteen common equations, Weyl symmetry and a nonzero first open-fast feedback does not force a nonzero power-law amplitude. The increasing-rank positive point-spectrum question remains unresolved.

## Provenance

The own-unit entry was reread in full for batch 80. A focused helper derived the actual lowest positive neutral fast module, its common CAR vacuum, honest Weyl sign and maximal-entanglement identity. The route lead derived the complete first transport reduction and open-fast feedback; the helper checked the actual canonical signs, radial normalization and retained scaling column. The fixed neutral square and intrinsic analytic coefficient class are used from the accepted source and earlier notes, without a new broad audit. All finite traces above are analytic; no numerical certificate is a premise. Only this research unit and temporary resources were used. No forum, partner, other unit or AGENTS2.md was consulted. The Markdown style skill is applied. This is new exploration, pending independent review; no shared metadata or commit is changed by this route.
