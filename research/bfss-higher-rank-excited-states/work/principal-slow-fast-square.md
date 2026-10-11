# Principal slow-fast square

Date: 2026-10-12. Status: new exact algebra and form estimate, pending independent review. The unit [ENTRY.md](../ENTRY.md) and [STATUS.md](../STATUS.md) were read in full. This note supplies the occupation-uniform principal estimate needed by [semiclassical channel gap](semiclassical-channel-gap.md). It does not estimate the remaining terms of the full physical slice charge.

## Result

On a scalar SU(3) $2+1$ center chart, let $E_\alpha(c)$ be the intrinsic fast oscillator charges and let $D^s_\alpha(g)$ be the bare slow charges on $\mathfrak{su}(2)\oplus\mathfrak u(1)$, before imposing internal SU(2) Gauss law. Put $g=L^3$ and

$$
D^0_\alpha=\sqrt L\,E_\alpha(c)+L^{-1}D^s_\alpha(L^3),
\qquad
q_0[\psi]=\frac1{16}\sum_{\alpha=1}^{16}\|D^0_\alpha\psi\|^2.
$$

On the physical residual-U(1)-neutral fiber, for every $0<\varepsilon<1$,

$$
\boxed{
q_0[\psi]\ge
L^{-2}\langle H_2^{\mathrm{ung}}(L^3)+T_a\rangle_\psi
+(1-\varepsilon)L\langle H_f(c)\rangle_\psi
-C\varepsilon^{-1}L^{-2}\|\psi\|^2.
}
\tag{1}
$$

The constant is uniform on a compact normalized center chart and independent of fast occupation, internal color type, and the size of the slow bracket multiplier. Both $H_2^{\mathrm{ung}}$ and $T_a$ are nonnegative quadratic forms. In physical internal coordinates $B_{\rm phys}=LB$, $L^{-2}H_2^{\mathrm{ung}}(L^3)$ is the ordinary coupling-one ungauged internal Hamiltonian.

The key averaged cross term is nonzero, but linear in fast coordinate and momentum. Its quadratic-form bound involves $\mathcal N_b^{1/2}$ without an additive vacuum constant. This yields the $L^{-2}$ error in (1).

## Coordinate convention

Use the real bracket $[A,B]=(AB-BA)/i$ on traceless Hermitian color matrices. Set

$$
Z=\operatorname{diag}(1,1,-2)/\sqrt6,
\qquad
\mathfrak k_0=\mathfrak{su}(2)\oplus\mathbb RZ,
\qquad
\mathfrak n=\mathfrak k_0^\perp.
$$

Then $\dim_{\mathbb R}\mathfrak n=4$ and

$$
\operatorname{ad}(Z)|_{\mathfrak n}=\kappa J,
\qquad \kappa=\sqrt{3/2},\qquad J^2=-I.
$$

Write the slow matrices as $b_i=B_i+a_iZ$, with $B_i\in\mathfrak{su}(2)$, and their scalar centers as $c_i=a_iZ$. Put $\rho=|a|$, $n=a/\rho$. On a local center-direction chart choose a smooth orthonormal frame $u_s(a)$ of $n^\perp$, $1\le s\le8$, homogeneous of degree zero in $a$. The intrinsic fast coordinates are $q_s\in\mathfrak n$, with conjugate momenta $p_s=-i\partial_{q_s}$. Thus there are 32 real fast bosonic coordinates. On a compact normalized chart,

$$
0<\rho_0\le\rho\le\rho_1,
\qquad |\partial_a u_s|\le C/\rho.
$$

The fermions are kept in a fixed ambient spatial basis. Let $\theta_0$ denote the sixteen center fermions and $\theta_f$ the off-block fermions. All slow and fast Clifford variables anticommute in the full graded module. Write $\Gamma(v)=v_i\gamma^i$ and

$$
\Gamma(v\wedge w)=\sum_{i<j}(v_iw_j-v_jw_i)\gamma^{ij}.
$$

The local intrinsic fast charge, for a real unit spinor $v$, is

$$
E_v(c)
=\sum_s\theta_f(\Gamma(u_s)v)\cdot p_s
-\kappa\sum_s\theta_f(\Gamma(a\wedge u_s)v)\cdot Jq_s.
\tag{2}
$$

This is the scalar-center operator obtained from the authorized threshold manuscript's equations `fast:E-coordinate` and `fast:neutral-square` in [fast analysis](../input/openai/threshold-bound-state/sections/04-fast-analysis.tex).

For the principal convention used here, $D^s_v(g)$ has flat derivatives in the displayed local variables $(a,B,q)$: it differentiates $a$ and $B$ while holding the coordinates $q_s$ fixed. If the full physical slice is first transported by a center-dependent unitary, its additional connection terms must be retained in the full remainder when selecting this bare principal part. They are not asserted to vanish.

## Slow positivity before internal Gauss law

On the full compact smooth core, let $Q_{2,v}(g)$ be the usual SU(2) charge acting on internal coordinates and internal fermions. Its square before imposing Gauss law has the form

$$
Q_{2,v}(g)^2
=H_2^{\mathrm{ung}}(g)
+g\sum_i(v^t\gamma^iv)\,\mathcal G_{\mathrm{int}}(B_i).
\tag{3}
$$

Here $\mathcal G_{\mathrm{int}}(w)$ is the total orbital-plus-fermion internal color generator. For example, in the real-bracket convention one may write it as

$$
\mathcal G_{\mathrm{int}}(w)
=p_B\cdot\operatorname{ad}(w)B
+\frac i2\theta_2^t\operatorname{ad}(w)\theta_2.
$$

The slow charge is

$$
D^s_v(g)=Q_{2,v}(g)+\sum_i\theta_0(\gamma^iv)p_{a_i}.
$$

The two displayed summands anticommute. The center summand squares to $T_a=\frac12p_a^2$. Averaging (3) over an orthonormal spinor basis removes its Gauss term, since $\operatorname{tr}\gamma^i=0$. Therefore the exact ungauged identity is

$$
\boxed{
\frac1{16}\sum_\alpha(D^s_\alpha(g))^2
=H_2^{\mathrm{ung}}(g)+T_a,
\qquad
\frac1{16}\sum_\alpha Q_{2,\alpha}(g)^2
=H_2^{\mathrm{ung}}(g).
}
\tag{4}
$$

The last operator is consequently nonnegative on the full nongauge core, and its Friedrichs form is nonnegative. The identity also holds after restriction to any internal color representation. A slow coefficient paired with an occupied fast fiber may therefore be color charged; no physical internal-singlet assumption is needed for either (4) or its positivity.

## Residual neutrality

The central U(1) generated by $Z$ acts trivially on the slow coordinates and slow fermions. Physical block-equivariant slice functions must therefore be neutral in their combined fast bosonic and fast fermionic variables. Only this common U(1) neutrality is imposed; separate neutrality in each off-block color plane is not required.

The square of (2) before neutrality contains the fast central gauge generator multiplied by $v^t\Gamma(a)v$. On the neutral space that term vanishes, and every unit-spinor charge has the same square:

$$
E_v(c)^2=H_f(c)
=\frac12\sum_s(p_s^2+\kappa^2\rho^2q_s^2)
-\frac{i\kappa}{2}\theta_f^t[J\otimes\Gamma(a)]\theta_f.
\tag{5}
$$

There are two charged real color planes. Their bosonic zero-point energy is $16\omega$, where $\omega=\kappa\rho$, and their fermion ground energy is $-16\omega$. Counting fermionic excitations from that filled/empty ground convention gives

$$
H_f(c)=\omega\bigl(\mathcal N_b(c)+\mathcal N_f(c)\bigr),
\qquad 0\le\mathcal N_f\le32.
\tag{6}
$$

In particular $H_f\ge\omega\mathcal N_b\ge0$. The common fast ground is neutral. Equation (6), rather than a vacuum projection, retains the cancellation at every occupation.

## Exact averaged cross

Every internal derivative and every slow potential multiplier anticommutes with $E_v(c)$ without a remainder. The fast coefficients depend only on the center $a$, so only the center derivatives contribute:

$$
\{E_v,D^s_v(g)\}
=-i\sum_i\theta_0(\gamma^iv)\,\partial_{a_i}E_v.
\tag{7}
$$

This identity is independent of $g$, internal Gauss law, and the size of $[B_i,B_j]$. Put

$$
\mathcal C=\frac1{16}\sum_\alpha\{E_\alpha,D^s_\alpha(g)\}.
$$

For the frame convention in (2), the spinor average gives the explicit operator

$$
\begin{aligned}
\mathcal C={}&-\frac i{16}\sum_s
\theta_0^t\left[\sum_i\gamma^i\Gamma(\partial_{a_i}u_s)\right]
\theta_f\cdot p_s\\
&-\frac{i\kappa}{16}\sum_s
\theta_0^t\left[
8\Gamma(u_s)+\sum_i\gamma^i\Gamma(a\wedge\partial_{a_i}u_s)
\right]\theta_f\cdot Jq_s.
\end{aligned}
\tag{8}
$$

For clarity, $\theta_0^tM\theta_f\cdot v$ means $\sum_{A,\beta,\gamma}\theta_{0,\beta}M_{\beta\gamma}\theta^A_{f,\gamma}v^A$. Formula (8) follows from

$$
\sum_\alpha(\gamma^iv_\alpha)(Mv_\alpha)^t=\gamma^iM^t,
\qquad
\sum_i\gamma^i\Gamma(e_i\wedge u)=8\Gamma(u).
$$

In a frame parallel at one point of the center sphere, $\partial_{a_i}u_s=-n(u_s)_i/\rho$ there. Equation (8) then becomes the aligned-point expression

$$
\mathcal C
=\frac{i}{16\rho}\sum_s
\theta_0^t\Gamma(u_s)\Gamma(n)\theta_f\cdot p_s
-\frac{i\kappa}{2}\sum_s
\theta_0^t\Gamma(u_s)\theta_f\cdot Jq_s.
\tag{9}
$$

Thus the averaged cross does not vanish. Formula (8), with its frame derivative terms, is the identity on a whole local chart; (9) alone must not be used as a chart-wide formula without changing the connection convention.

## Occupation-uniform absorption

On the normalized chart, (8) is a self-adjoint operator linear in $(q,p_q)$ with bounded Clifford coefficients. Its operator bound is

$$
\|\mathcal C\psi\|
\le C\|(\mathcal N_b+1)^{1/2}\psi\|.
$$

There is a stronger form estimate. Write the bosonic annihilation operators at frequency $\omega(c)$ as $a_j$, with $1\le j\le32$. Because the Clifford coefficients commute with the bosonic operators,

$$
\mathcal C=\sum_j(K_ja_j+K_j^\dagger a_j^\dagger)
$$

for uniformly bounded $K_j(c)$. Therefore

$$
\begin{aligned}
|\langle\psi,\mathcal C\psi\rangle|
&=\left|2\operatorname{Re}\sum_j\langle\psi,K_ja_j\psi\rangle\right|\\
&\le C_0\|\psi\|\,\|\mathcal N_b^{1/2}\psi\|.
\end{aligned}
\tag{10}
$$

The absence of $+1$ in (10) is essential. It follows from pairing the creation term with its adjoint, not from discarding a vacuum contribution or projecting onto the fast ground.

Let $\omega_0=\inf\omega(c)>0$. Young's inequality and (6) give

$$
L^{-1/2}|\langle\mathcal C\rangle_\psi|
\le\varepsilon L\langle H_f\rangle_\psi
+\frac{C_0^2}{4\varepsilon\omega_0}L^{-2}\|\psi\|^2.
\tag{11}
$$

On the common compact smooth core, expansion of the averaged principal square is exactly

$$
q_0[\psi]
=L\langle H_f\rangle_\psi
+L^{-2}\langle H_2^{\mathrm{ung}}(L^3)+T_a\rangle_\psi
+L^{-1/2}\langle\mathcal C\rangle_\psi.
\tag{12}
$$

Equations (11) and (12) prove (1), and the relative form bound extends it to the corresponding form domain. No bound on the number of occupied oscillator levels is used.

## Internal-only occupation cutoff

The scalar-center number operator $\mathcal N(c)=\mathcal N_b(c)+\mathcal N_f(c)$ depends on the center and fast variables, but not on the internal coordinates $B$. It is even in fermions. Hence

$$
[H_2^{\mathrm{ung}}(L^3),P_M(c)]=0,
\qquad P_M(c)=\mathbf1_{\{\mathcal N(c)\le M\}}.
\tag{13}
$$

This is an exact operator/form commutation, including on block-equivariant functions with charged slow coefficients. Since the ungauged internal form is nonnegative,

$$
q_2^{\mathrm{ung}}[\psi]
=q_2^{\mathrm{ung}}[P_M\psi]
+q_2^{\mathrm{ung}}[(1-P_M)\psi]
\ge q_2^{\mathrm{ung}}[P_M\psi].
\tag{14}
$$

One may therefore establish (1) on the unprojected vector, drop the positive center and fast terms, and introduce the occupation projection only in (14). This step has no commutator with a center derivative or the full charge. It is different from estimating the physical Hamiltonian form of $P_M\psi$, for which such commutators would matter.

## Frame recombination

The principal convention above permits a finite partition in center direction to choose the frames $u_s$. If $\sum_\ell\zeta_\ell(a)^2=1$, apply the local principal/remainder comparison to $\eta_\ell=\zeta_\ell\eta$. The center kinetic IMS cost is of order $L^{-2}$ on normalized annuli. The internal form satisfies the exact identity

$$
\sum_\ell q_2^{\mathrm{ung}}[\zeta_\ell\eta]
=q_2^{\mathrm{ung}}[\eta],
$$

because it has no center derivative. This allows the local estimates to be recombined before using ordinary angular branching on the globally covariant vector $P_M(c)\eta$. A noninvariant frame cutoff need not preserve a prescribed angular type, so the branching constraint should not be applied to each $\zeta_\ell\eta$ separately.

The connection terms from the actual center-dependent slice transport remain part of the full remainder estimate in this bare-principal convention. Alternatively, retaining the transported flat connection throughout is an exactly unitary version of the same principal calculation. Replacing that connection silently by a different normal-bundle connection is not justified. The present result supplies the principal positivity and absorption; geometric remainders and the physical localization estimate are separate inputs.
