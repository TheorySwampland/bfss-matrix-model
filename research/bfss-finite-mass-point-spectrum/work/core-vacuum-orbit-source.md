# Native energy of the actual orbit source

## Result

A fixed smooth inertia cutoff produces an actual orbit-gradient column with nonzero amplitude and uniformly bounded native energy. This advances beyond a scalar forbidden-region inequality.

Let $\Lambda_\omega=R_\omega^*R_\omega$ be the complete color inertia, put $X=s^2\Lambda_\omega$, and choose $0\le\chi_\kappa\le1$ smooth, zero on $[0,\kappa]$ and one on $[2\kappa,\infty)$. For the complete fermion color generators $G_a$, define the column

$$
C_\kappa=h\chi_\kappa(X)\Lambda_\omega^{\dagger/2}G
=\delta f_\kappa(X)G,
\qquad f_\kappa(t)=\frac{\chi_\kappa(t)}{\sqrt t}.
\tag{1}
$$

For every fixed sufficiently small $\kappa>0$, the actual physical vacuum representative satisfies

$$
\boxed{\quad
\|C_\kappa\psi\|^2\ge c\|\psi\|^2-o(1),\qquad
\sum_a\|C_{\kappa,a}\psi\|_{\mathcal H_{\mathsf A,\mathrm{amb}}}^2\le C_\kappa,
\quad}
\tag{2}
$$

where $c>0$ and $C_\kappa$ are independent of $N$. In particular,

$$
\sum_a\|\mathbf1_{(R,\infty)}(\mathsf A_{\mathrm{amb}})C_{\kappa,a}\psi\|^2
\le\frac{C_\kappa}{R}.
\tag{3}
$$

Thus nonzero actual mass gives a nonzero orbit-gradient packet whose norm is tight at fixed $\mathsf A$. The components live in the original full fermion Hilbert space, with the original ambient Hamiltonian and boundary condition. They form an adjoint-covariant column; individual components are generally not physical scalar sections. Equation (3) is not a physical raw-response tail estimate, an energy-tail estimate, or exclusion of the endpoint $\mathsf A=0$.

The same column obeys the actual constraints

$$
\|BC_\kappa\psi\|+\|(1-P_0)C_\kappa\psi\|=O_\kappa(\sqrt h),
\qquad B=\Phi+2U.
\tag{4}
$$

All statements use a genuine smooth spectral cutoff. There is no assumed lower bound on the nonzero inertia spectrum. The constants in the native energy estimate may diverge as $\kappa\downarrow0$. These seventieth-batch derivations are pending independent review.

## Actual input

Use the full representation and conventions of [the inertia-source identity](core-vacuum-inertia-source.md) and [the strong actual vacuum source](core-vacuum-angular-gap.md):

$$
\begin{gathered}
d=N^2-1,\quad h=d^{-1},\quad s=\sqrt{d/N},\quad
\delta=hs=(Nd)^{-1/2},\\
L=-h^2\Delta+2\Phi+2U,\qquad \mathsf A=L/h,\qquad
\psi=P_0\psi,\qquad q_L[\psi]=o(h),\qquad \|\psi\|\le C.
\end{gathered}
\tag{5}
$$

The existing compact positive-potential patch has $x_-\le x=|y|\le\rho$, $u_-\le U\le U_+$, and $s\|\mathcal A(\omega)\|\le M$, where $\omega=y/x$. In particular

$$
0\le X\le M^2I,\qquad
\|B\psi\|=O(\sqrt h),\qquad
K_S[\psi]^2:=\|h\nabla_S\widehat\psi\|^2
\le C_{\rm ang}\|\psi\|^2+o(1),
\tag{6}
$$

with $\widehat\psi=x^{9d/2}\psi$ in logarithmic radial measure. One may take any fixed $C_{\rm ang}\ge\max(1,2U_+\rho^2)$. The last inequality is the accepted positive angular identity; it includes the complete moving vacuum section. The estimate for $B\psi$ is the native same-charge estimate on physical sections, not an assumption that $B$ is small as an operator.

Let $\mathcal F=(F_{ia})$ denote the complete Yukawa coefficient column. The accepted full representation bounds are

$$
C_G:=\sum_aG_a^2\le24NdI,\qquad
\mathcal F^*\mathcal F+9C_G\le240NdI,\qquad
\Phi=\delta x\mathcal F_\omega.
\tag{7}
$$

We use $R_\omega X=([\omega_i,X])_i$. Physical Gauss gives, without differentiating an orbit projection,

$$
\|h\Lambda_\omega^{\dagger/2}G\psi\|^2
=\|hP_{\rm orb}\nabla_S\widehat\psi\|^2
\le K_S[\psi]^2.
\tag{8}
$$

The generator column vanishes on stabilizer directions of a physical fiber. The same statement follows by regularization at changing orbit rank. No nonzero eigenvalue of $\Lambda_\omega$ is divided by without either this form interpretation or the cutoff in (1).

## Ambient charge identity

Write the sixteen native supercharges as

$$
Q_\alpha=-ih\sum_j\Gamma_{j\alpha}\partial_j+P_\alpha,
\qquad \Gamma_{j\alpha}=c(E_{j\alpha}),\quad
P_\alpha=c(\mathcal B_\alpha),\quad S_\alpha=Q_\alpha/\sqrt h.
\tag{9}
$$

Here $\mathcal B_\alpha=s b_\alpha$ is the original quadratic potential vector. The notation $\mathcal B_\alpha$ distinguishes it from the scalar-plus-Yukawa multiplier $B$.

On the full ambient smooth core, including nonphysical sections,

$$
\boxed{\qquad
\sum_{\alpha=1}^{16}\|Q_\alpha z\|^2=16q_L[z].
\qquad}
\tag{10}
$$

In the superalgebra the Gauss remainder is multiplied by a diagonal entry of $\gamma_i$; summing over $\alpha$ removes it because $\operatorname{Tr}\gamma_i=0$. Equivalently, direct expansion gives $16(-h^2\Delta)$, $32U$, and $32\Phi$. The first-order potential cross term has spin trace $\operatorname{Tr}(\gamma_i\gamma_{kl})=0$. This is a trace identity for all sixteen full charges. It does not discard the cubic fermion Gauss contribution by applying a physical same-charge identity to a nonphysical component.

Equation (10) defines the same nonnegative ambient form by closure, with the original global or native Dirichlet boundary condition. No separately chosen self-adjoint realization of an individual $Q_\alpha$ is needed. In particular,

$$
\|z\|_{\mathcal H_{\mathsf A,\mathrm{amb}}}^2
=\|z\|^2+\frac1{16}\sum_\alpha\|S_\alpha z\|^2.
\tag{11}
$$

On the capped patch, boundedness of $2\Phi+2U$ also gives

$$
\|h\nabla z\|^2\le C\|z\|^2+hq_{\mathsf A,\mathrm{amb}}[z].
\tag{12}
$$

This is the only ordinary kinetic estimate used in the native multiplier argument below.

## Dimension-uniform charge commutator

First, (7) immediately gives the column bound

$$
\|C_\kappa\|_{\mathrm{col}}\le\sqrt{24}\|f_\kappa\|_\infty
\le\frac{\sqrt{24}}{\sqrt\kappa}.
\tag{13}
$$

The crucial additional estimate is

$$
\boxed{\quad
\sum_a\|[S_\alpha,C_{\kappa,a}]z\|^2
\le C_\kappa\bigl(\|z\|^2+\|h\nabla z\|^2\bigr).
\quad}
\tag{14}
$$

It holds on the ambient core supported in the existing patch. We give all three terms, since treating the derivative as an arbitrary matrix coefficient would lose a power of the dimension:

$$
\begin{aligned}
[S_\alpha,C_{\kappa,a}]z
={}&-i\sqrt h\delta\sum_{j,b}
\Gamma_{j\alpha}(\partial_j f_\kappa(X)_{ab})G_bz\\
&-i\frac\delta{\sqrt h}\sum_{j,b}
f_\kappa(X)_{ab}[\Gamma_{j\alpha},G_b]h\partial_jz\\
&+\frac\delta{\sqrt h}\sum_b
f_\kappa(X)_{ab}[P_\alpha,G_b]z.
\end{aligned}
\tag{15}
$$

For the second line, the color-by-coordinate Lie--Clifford matrix $([\Gamma_{j\alpha},G_b])_{b,j}$ has norm at most $C\sqrt N$. For completeness, for one fixed spatial index the basic block is $(\sum_c f_{abc}c(e_c\otimes v))_{a,b}$, with $v$ a unit spin vector. Its square has scalar contraction $2NI$ and an adjoint--spin Casimir coupling. The one-copy spin highest weight is $\varrho$; tensoring with the adjoint changes the Casimir by $O(N)$, since the possible weight shifts have root size and $(\varrho,\theta)=O(N)$. This bounds the square by $CN$. There are nine spatial blocks, a fixed number. Since $\delta/\sqrt h=N^{-1/2}$, the second line of (15) is bounded by $C_\kappa\|h\nabla z\|$.

For the first line, the corresponding Lie--Clifford block for $D R_\omega$ also has norm $C\sqrt N$, with the factors $x^{-1}$ bounded on the annulus. The normalization $\omega=y/x$ adds a radial rank-one term of no larger size. Therefore

$$
\left\|\sum_j\Gamma_{j\alpha}\partial_jX\right\|
\le Cs^2\|R_\omega\|\sqrt N+C
\le C\sqrt d.
\tag{16}
$$

This is a matrix norm on color tensored with the full fermion space. Extend $f_\kappa$ smoothly with compact support outside the interval $[0,M^2]$. The Fourier divided-difference formula for its derivative yields

$$
\left\|\sum_j\Gamma_{j\alpha}\partial_j f_\kappa(X)\right\|
\le C_\kappa\left\|\sum_j\Gamma_{j\alpha}\partial_jX\right\|
\le C_\kappa\sqrt d.
\tag{17}
$$

Indeed, every term is an integral of $e^{iuX}(\sum_j\Gamma_{j\alpha}\partial_jX)e^{ivX}$; the Clifford matrices commute with these color-only exponentials. This is why a dimension-dependent sum of individual derivative norms is unnecessary. Multiplying (17) by the full $G$ column, the coefficient in the first line of (15) is bounded by
$\sqrt h\delta\sqrt d\sqrt{Nd}=1$.

For the third line, covariance gives $[P_\alpha,G_b]$ as a Clifford multiplier with one-particle vector $D\mathcal B_\alpha[R_y e_b]$, up to a harmless unit factor. The accepted potential derivative estimate is $\|D\mathcal B_\alpha\|_{\mathrm{op}}\le C$ on the capped patch. Its Hilbert--Schmidt norm is at most $C\sqrt d$, and

$$
\|R_\omega f_\kappa(X)\|\le s^{-1},\qquad
\frac\delta{\sqrt h}\frac{\sqrt d}{s}=1.
\tag{18}
$$

The squared norm of a Clifford column is the sum of the squared one-particle lengths. Thus the third line of (15) is bounded by $C\|z\|$, completing (14). The bounds use the complete color generator and all fermions.

Combining (10), (13), (14), and (12) proves

$$
\boxed{\quad
\sum_a\|C_{\kappa,a}z\|_{\mathcal H_{\mathsf A,\mathrm{amb}}}^2
\le C_\kappa\|z\|_{\mathcal H_{\mathsf A,\mathrm{amb}}}^2.
\quad}
\tag{19}
$$

The estimate extends from the original core by closure. At each fixed $N$, multiplication is smooth on the supporting annulus and preserves the original Dirichlet condition. The uniform estimate then passes to the actual sequence. It also applies to an actual native-form source with the same support, with its own form norm on the right.

## Actual amplitude

The Casimir--Yukawa inequality from the preceding full-inertia argument says, pointwise for a physical fiber vector $v$,

$$
\delta^2\langle v,C_Gv\rangle
\ge\frac{|\langle v,\Phi v\rangle|^2}{240x^2a\,|v|^2},
\qquad a=\|X\|\le M^2.
\tag{20}
$$

The quotient is zero at $v=0$. Since $B\psi=O(\sqrt h)$ and $U\ge u_-$, integration gives

$$
\delta^2\|G\psi\|^2\ge c_0\|\psi\|^2-o(1),
\qquad c_0=\frac{u_-^2}{60\rho^2M^2}>0.
\tag{21}
$$

Only the bounded factors on the existing patch are used to replace the expectation of $\Phi$ by $-2U|\psi|^2$. No spectral projection of $C_G$ is inserted.

Let $E_{\le2\kappa}=\mathbf1_{[0,2\kappa]}(X)$ act on the color index. Since $\delta G=X^{1/2}h\Lambda_\omega^{\dagger/2}G$ on physical fibers, (8) gives

$$
\delta^2\|E_{\le2\kappa}G\psi\|^2
\le2\kappa K_S[\psi]^2
\le2\kappa C_{\rm ang}\|\psi\|^2+o(1).
\tag{22}
$$

The sharp projection here is used only in a pointwise quadratic inequality and is never differentiated. On $X\ge2\kappa$, $\chi_\kappa=1$ and $X\le M^2I$. Consequently

$$
\|C_\kappa\psi\|^2
\ge M^{-2}\delta^2\|\mathbf1_{(2\kappa,\infty)}(X)G\psi\|^2
\ge\frac{c_0-2\kappa C_{\rm ang}}{M^2}\|\psi\|^2-o(1).
\tag{23}
$$

Choose once and for all $0<\kappa<c_0/(4C_{\rm ang})$. This proves the amplitude claim in (2), while (19) proves its energy claim. The spectral theorem gives (3). If $\liminf\|\psi\|>0$, some fixed finite interval $[0,R]$ therefore retains a strictly positive norm of this actual column. This assertion includes the possible zero-energy endpoint.

Equation (22) controls the *charge* in low-inertia directions. It does not make the normalized energy $\|h\mathbf1_{[0,\kappa]}(X)\Lambda_\omega^{\dagger/2}G\psi\|^2$ small. That distinction prevents an unjustified removal of the cutoff.

## Constraint and vacuum compatibility

The exact first commutator has a bounded partial isometry in its coefficient:

$$
D_\kappa:=[C_\kappa,B]
=-ih\delta x\chi_\kappa(X)\Lambda_\omega^{\dagger/2}R_\omega^*\mathcal F,
\qquad \|D_\kappa\|_{\rm col}\le Ch.
\tag{24}
$$

The factor of modulus one follows the chosen Gauss convention and has no effect on any estimate. The norm estimate is independent of $\kappa$, because $\|\Lambda_\omega^{\dagger/2}R_\omega^*\|\le1$ and $\delta\|\mathcal F\|_{\rm col}\le\sqrt{240}$. Combining (24) with (6) and (13) proves $BC_\kappa\psi=O_\kappa(\sqrt h)$.

For the existing active vacuum projection, the fixed frame gap and full CAR construction give $\|D P_0\|_{\rm col}\le C\sqrt d$. Gauge covariance expresses $[G,P_0]$ through $DP_0$ in orbit directions. The color factor in (18) then gives

$$
\|[C_\kappa,P_0]\|_{\rm col}
\le C\frac\delta{s}\sqrt d=C\sqrt h.
\tag{25}
$$

This proves the second part of (4), with a constant independent of $\kappa$. It is an $L^2$ vacuum approximation. We have not replaced $C_\kappa\psi$ by its vacuum compression in the native form norm, nor claimed that its components become physical scalar sections.

There is also a second commutator estimate. The complete uncompressed coefficient column $\mathcal V$ in [the angular transport identity](core-vacuum-angular-transport.md) satisfies
$[B,\delta F_j]=hx\eta^2\mathcal V_j$, $\|\mathcal V\|_{\rm col}\le C$, where $\eta=\sqrt{2U}/x^2$. Hence

$$
E_\kappa:=[B,D_\kappa],\quad
\|E_\kappa\|_{\rm col}\le Ch^2.
\tag{26}
$$

For the bounded multiplication operator $H_\kappa=C_\kappa^*C_\kappa$, every component of $C_\kappa$ is self-adjoint and every component of $D_\kappa$ is skew-adjoint. The exact algebra is

$$
\begin{gathered}
[H_\kappa,B]=\sum_a(C_{\kappa,a}D_{\kappa,a}+D_{\kappa,a}C_{\kappa,a}),\\
[B,[H_\kappa,B]]
=2D_\kappa^*D_\kappa
+\sum_a(C_{\kappa,a}E_{\kappa,a}+E_{\kappa,a}C_{\kappa,a}),\\
\|[H_\kappa,B]\|\le C h\kappa^{-1/2},\qquad
\|[B,[H_\kappa,B]]\|\le Ch^2(1+\kappa^{-1/2}).
\end{gathered}
\tag{27}
$$

The second term in the double commutator has no asserted sign. These estimates do not prove a native form multiplier bound for $H_\kappa$: the adjoint row in $C_\kappa^*C_\kappa$ requires additional control not supplied by (19). Likewise, an $O(h)$ variation of an $L$-scale energy can be $O(1)$ after division by $h$; it cannot be omitted in an $\mathsf A$-scale identity.

## Actual radial source

The actual compressed source in [the vertical Casimir identity](core-vacuum-vertical-casimir.md) is $r_h=(\mathscr D+F)\psi$, with $\mathscr D=h\partial_r$, $\|r_h\|=o(\sqrt h)$, and $\mathscr Dr_h=o(h)$. The inertia and $P_0$ are angular. Thus the bounded compressed column $C_\kappa^0=P_0C_\kappa P_0$ commutes with $\mathscr D$, and

$$
\mathcal R_\kappa=C_\kappa^0r_h=o_\kappa(\sqrt h),\qquad
\mathscr D\mathcal R_\kappa=C_\kappa^0\mathscr Dr_h=o_\kappa(h).
\tag{28}
$$

This is a legitimate fixed-cutoff orbital source derivative estimate. The corresponding application of the unbounded untruncated orbit column to an $L^2$ error was not justified. Equation (28) retains the exact actual source and its full radial boundary bookkeeping; it does not by itself improve the complete vertical source correlation from $O(h)$ to $o(h)$.

## Remaining passage

The actual column (1) retains nonzero amplitude in bounded ambient energy, is close to the original vacuum in $L^2$, and nearly satisfies the same $B$ constraint. It is a concrete source packet available for the next step. The conclusion does not require the normalized orbit energy below the cutoff to vanish.

Two passages remain. First, the physical raw response contracts an orbit column against moving Clifford coefficients. A row contraction can have a color-dimension loss, even when the column has the bound (19); the scalar IMS formula cannot be applied to an operator-valued coefficient without its matrix current. Thus (3) does not establish fixed-$\mathsf A$ tightness of the raw response. Second, the vertical Casimir identity contains the inverse-inertia second commutator and a correlation of the orbit packet with its radial source. The first-commutator bounds (24)--(27) and the differentiated cutoff source (28) do not establish a sign or the required $o(h)$ cancellation in that complete correlation.

The full color representation, Gauss relation, cubic fermion content of the charges, native weak domain, and actual observation boundaries remain in these statements. No global point-spectrum conclusion follows from this batch.

## Seventy-first-batch continuation

The seventy-first batch closes both native multiplier orientations and a complete two-step covariant source equation. The charge, force and next source carry nonzero norm in a common fixed positive band, with quantitative endpoint and energy-tail bounds. The physical raw reconstruction and full current cancellation remain open. See [covariant transport](core-vacuum-covariant-transport.md).
