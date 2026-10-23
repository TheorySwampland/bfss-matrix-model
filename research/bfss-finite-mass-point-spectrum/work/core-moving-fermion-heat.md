# Heat comparison with the moving fermion free energy

Batch 81 continuation: [actual spatial-component capture and conditional heat](core-spatial-component-heat-transfer.md) integrates one matrix component against its exact nonlinear couplings, retaining the endpoint fiber and complete eight-component heat. The [capped scalar well](core-scalar-balance-well.md) shows a genuine negative well in this scalar reference, including the stated balance-penalty regime. That loss belongs to scalarization; it does not imply negative energy for the true matrix Hamiltonian.

## Result

The full fermion trace can be retained as a position-dependent free-energy potential before any local oscillator estimate is made. This gives an actual heat upper bound with no operator-norm replacement of the varying Yukawa term. Its local quadratic consequence keeps the thermal fermion force, together with an explicit thermal reduction of bosonic stiffness. Every fermion mode and every scalar nonlinear error remain.

Write the original doubled native operator on a bounded open Dirichlet domain $D$ as

$$
\mathscr H_D=-h^2\Delta+2U+2\Phi,
\qquad d=N^2-1,\quad h=d^{-1},\quad
\delta=(Nd)^{-1/2},\quad \beta=td>0.
\tag{1}
$$

It acts in the full ambient bosonic space and complete Fock module. Define

$$
\begin{aligned}
F_\beta(x)&=\log\operatorname{Tr}_{\mathcal F}e^{-2\beta\Phi(x)}
=8d\log2+\frac12\operatorname{Tr}\log\cosh(cA_x),\\
c&=\beta\delta,\qquad
A_x=\sum_i\gamma_i\otimes\operatorname{ad}_{x_i},\qquad
V_\beta(x)=2U(x)-\beta^{-1}F_\beta(x),\\
S_{\beta,D}&=-h^2\Delta_D+V_\beta.
\end{aligned}
\tag{2}
$$

Then

$$
\boxed{
\operatorname{Tr}e^{-\beta\mathscr H_D}
\le\operatorname{Tr}e^{-\beta S_{\beta,D}}.
}
\tag{3}
$$

The right side is a scalar bosonic heat trace with a temperature-dependent potential. The comparison applies equally to a nonnegative bounded scalar endpoint observation inside the trace. It is not a Loewner operator comparison, and its scalar operator is not asserted nonnegative. In a bounded domain both sides are well-defined trace class. The exact [thermal path entropy](core-thermal-path-entropy.md) identifies a further positive loss discarded by (3); no estimate of that loss is assumed below.

At every center $y$, the free energy satisfies the global native Taylor bound

$$
\boxed{
F_\beta(y+z)
\le F_\beta(y)+\nabla F_\beta(y)\cdot z
+8t^2d|z|^2.
}
\tag{4}
$$

Unlike an unsigned linear Yukawa debit, (4) keeps its actual force. Combining it with the existing affine commutator comparison gives the explicit local operator and diagonal-kernel bound below, including negative quadratic directions at the stated finite-time range. It does not prove that the resulting local trace or the complete source observation is small. The original increasing-rank point-spectrum question remains unresolved. These batch-80 derivations are pending independent review.

## Complete trace before localization

On a bounded domain the matrix potential is bounded. Take an $m$-step Dirichlet Trotter approximation to the heat trace. Its integral has positive scalar kinetic kernels, the scalar weight $\exp[-(2\beta/m)\sum_j U(x_j)]$, and the complete fermion factor

$$
\operatorname{Tr}_{\mathcal F}
\prod_{j=1}^{m}e^{-(2\beta/m)\Phi(x_j)}.
\tag{5}
$$

Schatten Hölder with all exponents $m$ gives

$$
\left|\operatorname{Tr}_{\mathcal F}
\prod_{j=1}^{m}e^{-(2\beta/m)\Phi(x_j)}\right|
\le\prod_{j=1}^{m}
\left(\operatorname{Tr}_{\mathcal F}e^{-2\beta\Phi(x_j)}\right)^{1/m}
=\exp\left[\frac1m\sum_jF_\beta(x_j)\right].
\tag{6}
$$

No commutation between the Yukawa matrices at different positions is used. A chronological product need not be self-adjoint; its trace is bounded in absolute value before the positive scalar integration. The right side of the resulting integral is exactly the scalar Trotter trace for $S_{\beta,D}$. Trace convergence for bounded potential perturbations of the Dirichlet heat, or its bounded-potential Brownian bridge representation, proves (3). Inserting a bounded nonnegative endpoint weight leaves the argument unchanged.

Equivalently, for the bridge with generator $h^2\Delta$ and its original killed-domain indicator, the fermion factor is bounded by

$$
\left|\operatorname{Tr}_{\mathcal F}
\mathcal T\exp\left[-\int_0^\beta2\Phi(x_s)\,ds\right]\right|
\le\exp\left[\frac1\beta\int_0^\beta F_\beta(x_s)\,ds\right].
\tag{7}
$$

Thus the full nonlinear position dependence in $U$ and $F_\beta$ may be kept in (3). A frozen-center expansion is optional. The scalar reduction has a real loss: it discards the mismatch between instantaneous and transported thermal fermion states, as quantified in the linked path-entropy theorem. It is an upper comparison, not a replacement of the actual fermionic dynamics.

## Force and Hessian

Let $f(a)=\log\cosh(ca)$. For Hermitian matrices $A,Z$, the trace Hessian in an eigenbasis of $A$ is

$$
D^2\operatorname{Tr}f(A)[Z,Z]
=\sum_{j,k}f'^{[1]}(a_j,a_k)|Z_{jk}|^2,
\qquad
0\le f'^{[1]}(a,b)\le c^2.
\tag{8}
$$

The coincident-eigenvalue value is $f''(a)=c^2\operatorname{sech}^2(ca)$. The divided-difference bounds follow by integrating this scalar derivative between $a$ and $b$. Repeated eigenvalues follow by continuity, so no spectral gap or simple eigenvalue assumption is needed.

The exact adjoint trace is

$$
\operatorname{Tr}A_z^2=32N|z|^2.
\tag{9}
$$

Equations (2), (8), and (9) consequently give

$$
0\le D^2F_\beta(y)[z,z]\le16Nc^2|z|^2
=16t^2d|z|^2.
\tag{10}
$$

Taylor's integral formula proves (4). The thermal force $v_\beta(y)=\beta^{-1}\nabla F_\beta(y)$ has the exact directional formula and uniform bound

$$
\begin{aligned}
v_\beta(y)\cdot z
&=\frac\delta2\operatorname{Tr}\bigl[\tanh(cA_y)A_z\bigr],\\
\|v_\beta(y)\|&\le8\sqrt2,
\qquad
0\le Dv_\beta(y)\le16tI.
\end{aligned}
\tag{11}
$$

For the norm bound use $\|\tanh(cA_y)\|_{\rm HS}\le4\sqrt d$ and (9). The Hessian bound is a quadratic-form bound on the original $9d$ real coordinates. All expressions are invariant under color conjugation and Spin(9), while the gradient is equivariant.

The radial component is retained exactly:

$$
v_\beta(y)\cdot y
=\frac\delta2\operatorname{Tr}A_y\tanh(cA_y)\ge0.
\tag{12}
$$

Neither (11) nor a low total source energy forces $v_\beta$ to agree with the bosonic affine force. That possible cancellation is visible in the next comparison and is not made a premise silently.

## Actual affine scalar operator

Let $y+\Omega\subset D$, where the original displacement domain obeys $|z|\le R$ and $\tau(z)\le T$. For $0<\varepsilon<1$, retain the actual averaged bosonic matrix and remainder

$$
B_\varepsilon=(1-\varepsilon)\frac dN M_y,
\qquad
E_4=\frac{2d}{N\varepsilon}T^2R^2.
\tag{13}
$$

The exact affine commutator identity used in [the transverse heat comparison](core-quantum-transverse-heat.md) gives

$$
2U(y+z)\ge
\langle z+y/2,B_\varepsilon(z+y/2)\rangle-E_4.
\tag{14}
$$

Combining (4) and (14), define

$$
\begin{gathered}
A_\beta=B_\varepsilon-8tI,\qquad
b_\beta=B_\varepsilon y-v_\beta(y),\\
c_0=\frac14\langle y,B_\varepsilon y\rangle
-\beta^{-1}F_\beta(y)-E_4,\\
V_\beta(y+z)\ge\langle z,A_\beta z\rangle+b_\beta\cdot z+c_0.
\end{gathered}
\tag{15}
$$

Every term is scalar. The symbol $b_\beta$ here is a vector force mismatch; it is unrelated to the scalar heat-observation weight in the earlier wave source note. Min–max comparison on the genuine bounded Dirichlet domain now gives

$$
\boxed{
\operatorname{Tr}e^{-\beta\mathscr H_{y+\Omega}}
\le e^{-\beta c_0}
\operatorname{Tr}_{L^2(\Omega)}
e^{-\beta(-h^2\Delta_\Omega+\langle z,A_\beta z\rangle+b_\beta\cdot z)}.
}
\tag{16}
$$

This conclusion is valid for every $t>0$. A negative eigenvalue of $A_\beta$ causes no domain issue in (16), since the local domain is bounded. The following explicit diagonal majorant uses a finite time restriction to integrate the unrestricted Brownian bridge, not to define (16).

## Finite-time quadratic bridge

For a real scalar $a$ and $\theta=\beta h\sqrt{|a|}$, introduce the real functions

$$
\begin{array}{c|ccc}
 & a>0 & a=0 & a<0\\ \hline
j_\beta(a)&\sinh(2\theta)/(2\theta)&1&\sin(2\theta)/(2\theta)\\
R_\beta(a)&\sqrt a\tanh\theta/h&0&-\sqrt{-a}\tan\theta/h\\
S_\beta(a)&\tanh\theta/(h\sqrt a)&\beta&\tan\theta/(h\sqrt{-a})
\end{array}
\qquad
U_\beta(a)=\frac{\beta-S_\beta(a)}{4a},
\quad U_\beta(0)=\frac{\beta^3h^2}{12}.
\tag{17}
$$

For negative $a$ require $\theta<\pi/2$. In this range $j_\beta(a)>0$, $S_\beta(a)>0$, and $U_\beta(a)\ge0$. The quotient definitions have the stated continuous limits at zero.

The unrestricted diagonal Brownian bridge integral for the one-dimensional potential $az^2+bz$ is

$$
K_{a,b}(z,z;\beta)
=(4\pi\beta h^2)^{-1/2}j_\beta(a)^{-1/2}
\exp[-R_\beta(a)z^2-S_\beta(a)bz+U_\beta(a)b^2].
\tag{18}
$$

For $a>0$ this is the ordinary shifted Mehler kernel. Completing the shift $z\mapsto z+b/(2a)$ gives exactly $S=R/a$ and $U=(\beta-R/a)/(4a)$. For $a=0$, the centered bridge has $\operatorname{Var}(\int_0^\beta x_s\,ds)=h^2\beta^3/6$, giving the last term $b^2h^2\beta^3/12$ directly. For $a<0$, diagonalizing the bridge covariance into its sine modes shows convergence precisely for $\beta h\sqrt{-a}<\pi/2$: its largest covariance eigenvalue is $2h^2\beta^2/\pi^2$, and the quadratic Gaussian moment needs $4(-a)h^2\beta^2/\pi^2<1$. The same convergent Gaussian determinant and mean-shift calculation yield the sine/tangent entries in (17). This also follows by analytic continuation of that convergent Gaussian integral from $a>0$.

The last case is used only as a finite, positive bridge integral. No bounded whole-space heat semigroup is asserted for an inverted oscillator. The local Dirichlet diagonal kernel is bounded by (18), since its killed-path indicator is at most one.

The matrix $A_\beta$ has eigenvalues at least $-8t$. Because $\beta h=t$, the bridge condition therefore holds at every rank and center whenever

$$
\boxed{0<t<t_*:=\left(\frac{\pi^2}{32}\right)^{1/3}.}
\tag{19}
$$

Functional calculus defines $j,R,S,U$ from (17) on $A_\beta$. Orthogonal diagonalization of its real symmetric quadratic form and translation of each linear component give

$$
K_{A_\beta,b_\beta}(z,z;\beta)
=(4\pi\beta h^2)^{-9d/2}\det(j)^{-1/2}
\exp[-\langle z,Rz\rangle-\langle Sb_\beta,z\rangle
+\langle b_\beta,Ub_\beta\rangle].
\tag{20}
$$

## Explicit local heat majorant

Choose a positive real matrix $\Gamma$ such that

$$
\langle z,\Gamma z\rangle\le dL\quad(z\in\Omega),
\qquad D_\Gamma:=\Gamma+R_\beta(A_\beta)>0.
\tag{21}
$$

Such a choice is always possible for bounded $\Omega$ and $t<t_*$ by increasing $\Gamma$ and keeping the resulting $L$ explicit. No commutation of $\Gamma$ and $A_\beta$ is required. Insert $\mathbf1_\Omega\le e^{dL-\langle z,\Gamma z\rangle}$ in (20), complete the real Gaussian integral, and use (16). This proves

$$
\boxed{
\begin{aligned}
\log\operatorname{Tr}e^{-\beta\mathscr H_{y+\Omega}}
\le{}&F_\beta(y)+\beta E_4
-\frac\beta4\langle y,B_\varepsilon y\rangle+dL\\
&-\frac12\log\det(4\beta h^2j)
-\frac12\log\det D_\Gamma\\
&+\langle b_\beta,U b_\beta\rangle
+\frac14\langle S b_\beta,D_\Gamma^{-1}S b_\beta\rangle.
\end{aligned}
}
\tag{22}
$$

All determinants act on the original $9d$ real bosonic directions. The force cost is a positive, explicit quadratic form in the actual mismatch $B_\varepsilon y-v_\beta(y)$. The negative affine term remains and satisfies

$$
\frac14\langle y,B_\varepsilon y\rangle=2(1-\varepsilon)U(y).
\tag{23}
$$

The equality uses $L_yy=2([y_i,y_j])_{i<j}$ with the normalization of (2). In particular, the affine term is not counted again as a free additional pressure gain. Every thermal negative direction is paid through $j,R,S,U$ and the positivity condition in (21).

Formula (22) differs from the previous frozen-Yukawa bound in three coupled respects: the actual force is retained, stiffness is reduced by the explicit thermal term $8tI$, and all force and affine contributions are computed in that changed quadratic geometry. Dropping the thermal stiffness debit or treating the force as zero would invalidate this comparison. The full scalar operator (3) remains available when a local affine or quartic expansion is too expensive.

## Source interface and limitation

The local domains in (16) and (22) are the same genuine Dirichlet intersections used in the [wave source comparison](core-pressure-wave-source-transfer.md). Their heat traces can therefore be inserted directly into that theorem's complete scalar observation. The original covariance, overlap factor, propagation term and source-energy error remain unchanged. A local heat calculation does not certify those additional terms.

The optional complete path representation is more informative than the static scalar upper bound:

$$
\text{actual fermion path factor}
\le
\exp\left[\beta^{-1}\int_0^\beta F_\beta(x_s)\,ds
-\beta^{-1}\int_0^\beta D(\sigma_s\|\rho_s)\,ds\right],
\tag{24}
$$

in absolute trace, with the actual transported thermal state $\sigma_s$ and instantaneous Gibbs state $\rho_s$ defined and proved in [the path-entropy note](core-thermal-path-entropy.md). This retains temporal fermion variation and does not require a gap. Proving a useful actual averaged lower bound on that path cost, or a negative complete scalar/local heat rate with every term in (22), is still necessary for a spectral application. No such lower bound or rate is assumed here.

## Provenance

The exact own-unit ENTRY was reread in full. The accepted inputs are the complete Fock trace normalization, original affine commutator identity, and genuine native Dirichlet/wave interface. The new arguments are the trace-level moving-free-energy comparison, its exact native force and Hessian bounds, and the full local quadratic bridge majorant including negative directions. The linked continuous-time entropy refinement was developed by a focused helper and is kept separate from the unconditional scalar bound. No numerical spectrum, external premise, unchanged certificate rerun, other research unit, forum or AGENTS2.md is used. New conclusions await independent review.
