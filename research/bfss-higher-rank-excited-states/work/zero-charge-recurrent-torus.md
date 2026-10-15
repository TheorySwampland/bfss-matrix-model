# Zero-charge recurrent torus

Date: 2026-10-16. Batch: 049. Status: an exact recurrent zero-energy set of the full scalar Hamiltonian with zero physical moment map, an exact radial stability calculation, and a new numerical transverse Floquet diagnostic; pending independent review. The unit [ENTRY](../ENTRY.md) was reread fully. The [complete quartic operator](weighted-quartic-core-operator.md), [active spin-one subsystem](active-spin-one-quartic.md), [perpendicular Gram formula](perpendicular-gram-reduction.md), and [local graph compactness](quartic-graph-local-compactness.md) are accepted inputs. Their coefficient certificates are not rerun.

## Result

The complete scalar principal symbol of the 45-variable quartic operator has a compact invariant two-angle torus on which

$$
T=0,\qquad V_4=0,\qquad J_{\operatorname{Spin}(3)}=0,
\qquad J_{\operatorname{Spin}(6)}=0,
\tag{1}
$$

with nonzero position and momentum. The motion is periodic or quasiperiodic according to its frequency ratio. Homogeneity produces these recurrent sets at arbitrarily large configuration radius $R$, with momentum of order $R^2$ and time scale $R^{-1}$.

Thus complete classical escape is false even after imposing the leading physical moment constraint. A smooth bounded classical escape symbol cannot have strictly positive Hamilton derivative on the whole zero-energy, zero-charge set. This is a concrete obstruction to the simplest global bounded-observable argument suggested by the preceding local compactness estimate.

The restricted radial linearization is elliptic. However, a new computation of genuine transverse equations finds three numerical hyperbolic pairs in each of five unused spatial copies. These directions satisfy the linearized moment constraints. The calculation is a diagnostic rather than an interval-certified theorem. It gives no normalized quantum approximate eigenvector, and no full transverse stability claim is made. The complete Clifford transport and the inherited equivariant tube remain necessary in any quantum construction.

## Full scalar invariant subsystem

Fix a unit perpendicular spatial vector $u\in\mathbb R^6$ and let

$$
s=c=0,\qquad b=B\otimes u,\qquad
a\in\mathbb R^3,\qquad B\in W=\operatorname{Sym}_0(3).
\tag{2}
$$

The accepted spin-one calculation proves that the omitted $s,c$ gradients vanish for every $(a,b)$ on $s=c=0$. The subgroup fixing $u$ excludes an unused-spatial component of the $b$ gradient at (2). The one-polarization quartic is $\beta(\operatorname{Tr}B^2)^2$ for every $B$, so its occupied-spatial gradient is radial in the entire five-dimensional space $W$. The mixed $a^2b^2$ term has the same property. Hence (2), with its cotangent variables, is an invariant subsystem of the full scalar Hamiltonian, not merely a restriction of the potential to a chosen curve.

In mass-one coordinates its Hamiltonian is

$$
\mathfrak h(a,B,p_a,p_B)
=-\frac{3\mu}{4}|p_a|^2+\frac14|p_B|^2
-\frac4{75}|a|^4-\frac{8\mu}{25}|a|^2|B|^2+\beta|B|^4,
$$

$$
\beta=\frac{\kappa-4/7}{4}>0.
\tag{3}
$$

Use the canonical change

$$
y=\frac a{\sqrt{3\mu}},\qquad p_y=\sqrt{3\mu}\,p_a,
\qquad k=\frac{12\mu^2}{25}.
$$

Then

$$
\boxed{\quad
\mathfrak h
=\frac14(|p_B|^2-|p_y|^2)
-k|y|^4-2k|y|^2|B|^2+\beta|B|^4.
\quad}
\tag{4}
$$

The corresponding equations are

$$
\ddot y=-2k(|y|^2+|B|^2)y,
\qquad
\ddot B=2k|y|^2B-2\beta|B|^2B,
\qquad p_y=-2\dot y,\quad p_B=2\dot B.
\tag{5}
$$

The accidental radial symmetry in the $y$ and $B$ factors is used only to construct scalar trajectories. It is not asserted to be a symmetry of the full quartic Hamiltonian off (2), or a reducing symmetry of the quantum operator.

## Circular zero-energy motion

Define

$$
\nu=\sqrt{1+\frac\beta k}-1>0,
\qquad \beta=k\nu(\nu+2).
\tag{6}
$$

For $\sigma>0$, put

$$
r=\sqrt\nu\,\sigma,
\qquad \Omega=\sigma\sqrt{2k(1+\nu)},
\qquad \omega=\sqrt\nu\,\Omega.
\tag{7}
$$

Let $E,F\in W$ be trace-orthonormal. For arbitrary phases $\phi_a,\phi_b$, set

$$
\begin{aligned}
y(t)&=r\bigl[\cos(\Omega t+\phi_a)e_1
+\sin(\Omega t+\phi_a)e_2\bigr],\\
B(t)&=\sigma\bigl[\cos(\omega t+\phi_b)E
+\sin(\omega t+\phi_b)F\bigr].
\end{aligned}
\tag{8}
$$

Substitution in (5) is exact: the first squared frequency is $2k(r^2+\sigma^2)$ and the second is $2\beta\sigma^2-2kr^2=\nu\Omega^2$. Moreover

$$
V_4=\sigma^4(-k\nu^2-2k\nu+\beta)=0,
\qquad
T=|\dot B|^2-|\dot y|^2
=\sigma^2\omega^2-r^2\Omega^2=0.
\tag{9}
$$

Thus the whole two-angle torus lies on the scalar zero-energy surface. Each orbit is periodic if $\sqrt\nu$ is rational, and otherwise is quasiperiodic and dense in this torus. No arithmetic claim about the actual constant is needed: in either case the motion is bounded and recurrent, and normalized angular Haar measure on the torus is invariant.

The accepted coefficient values give approximately

$$
\nu=0.1777382116,\qquad
\Omega/\sigma=0.4858759823,\qquad
\omega/\sigma=0.2048405035.
\tag{10}
$$

The analytic construction uses the definitions in (6)–(7), not these rounded numbers.

## Exact physical charge cancellation

The plane in (8) can be chosen to make the physical moment map zero. Use the trace-orthonormal matrices

$$
E_0=\frac1{\sqrt6}\operatorname{diag}(1,1,-2),\qquad
E_{2c}=\frac1{\sqrt2}\operatorname{diag}(1,-1,0),\qquad
E_{2s}=\frac1{\sqrt2}(e_{12}+e_{21}).
$$

If $L_z$ is the infinitesimal color rotation about the third axis, then $L_zE_{2c}=2E_{2s}$ and $L_zE_0=0$. Set

$$
\alpha=\frac{\sqrt\nu}{2},\qquad
E=\alpha E_{2c}+\sqrt{1-\alpha^2}\,E_0,
\qquad F=E_{2s}.
\tag{11}
$$

The accepted interval bounds in [the perpendicular coefficient calculation](perpendicular-positive-channel.md#actual-periodic-return) imply $0<\nu<1/4$, so (11) is real and orthonormal. Directly,

$$
\langle F,L_zE\rangle=\sqrt\nu,
\qquad
\langle F,L_xE\rangle=\langle F,L_yE\rangle=0.
\tag{12}
$$

The last two equalities follow because those generators send the weight-zero/two plane into the weight-one plane, orthogonal to $F$.

With the actual canonical momenta in (5), the two color angular momenta are

$$
J_y=-2y\times\dot y=-2r^2\Omega e_3,
\qquad
(J_B)_i=2\langle\dot B,L_iB\rangle
=2\sigma^2\omega\langle F,L_iE\rangle.
\tag{13}
$$

These expressions are independent of both phases. Equations (7) and (12) therefore give $J_y+J_B=0$ identically on the whole torus. The opposite kinetic signs are essential to this cancellation. There is no perpendicular spatial angular momentum, because both $b$ and its momentum have the same fixed spatial factor $u$. This proves all moment statements in (1).

For a fixed inherited finite type, the quantum covariance equations imply that the semiclassical stabilizer moment symbol vanishes on a limiting measure: the finite-dimensional fiber generators are multiplied by $h$. The torus therefore passes this necessary physical test. This is stronger than exhibiting a nonzero-charge scalar orbit. It is still only a necessary test; finite isotropy, available fiber vectors, normal excitation, and matrix transport are not supplied by classical charge cancellation.

## Radial stability and its limit

Hold the two accidental velocity angular momenta fixed and perturb only the radii $r=|y|$ and $\sigma=|B|$. Their equations are

$$
\ddot r=\frac{\ell_y^2}{r^3}-2k(r^2+\sigma^2)r,
\qquad
\ddot\sigma=\frac{\ell_B^2}{\sigma^3}+2kr^2\sigma-2\beta\sigma^3,
\tag{14}
$$

where at the circular solution $\ell_y=r^2\Omega$ and $\ell_B=\sigma^2\omega$. The radial acceleration matrix is

$$
4k\sigma^2N_\nu,
\qquad
N_\nu=
\begin{pmatrix}
-(3\nu+2)&-\sqrt\nu\\
\sqrt\nu&-\nu(3\nu+4)
\end{pmatrix}.
\tag{15}
$$

Its trace, determinant, and discriminant are

$$
\operatorname{tr}N_\nu=-(3\nu+1)(\nu+2),\qquad
\det N_\nu=9\nu(1+\nu)^2,
\qquad
\Delta_\nu=(3\nu^2+\nu-2)^2-4\nu.
\tag{16}
$$

The already established bound $24\mu^2/(25\beta)\in(5.16,5.18)$ gives $\beta/k<9/16$, hence $0<\nu<1/4$. On that interval,

$$
\Delta_\nu\ge\frac{369}{256}>0.
$$

Both eigenvalues in (15) are consequently real and negative. These two radial directions have oscillatory linearized motion. This calculation holds the accidental angular momenta fixed and concerns only two radial directions; it does not prove full stability or a KAM theorem. The kinetic signs also remain opposite.

## Actual unused-spatial variational equation

The full scalar system supplies a concrete transverse test that is absent from the radial calculation. Let an unused perpendicular spatial column be $Z\in W$. For $M=|B\rangle\langle B|$, write the accepted Gram operator as

$$
L(M)=-\frac27M+\frac{2\operatorname{tr}M}{21}I_W
+\tau J_C,
\qquad
\tau=\frac{3\kappa}{2}+\frac27,
\qquad C=B^2-\frac{|B|^2}{3}I_3,
$$

$$
J_CZ=\frac12(CZ+ZC)-\frac{\operatorname{tr}(CZ)}3I_3.
\tag{17}
$$

An unused column changes the Gram matrix only at second order. Its complete Hessian, including the mixed spin-one term, is therefore

$$
H_{\mathrm{unused}}=4L(M)-\frac{16\mu}{25}|a|^2I_W.
$$

The actual positive kinetic coefficient in this block is $1/2$, so

$$
\boxed{\quad
\ddot Z=
\left[-2L(|B(t)\rangle\langle B(t)|)
+2k\nu\sigma^2I_W\right]Z.
\quad}
\tag{18}
$$

There are five identical unused spatial copies. They decouple at the linearized level from the occupied column, $a$, $s$, and $c$. This follows from spatial orthogonality, the quadratic Gram expansion, and the vanishing omitted gradients on the full subsystem (2). Equation (18) is a genuine block of the complete 45-mode variational equation.

For the plane (11), the block splits exactly into

$$
W_{\mathrm{even}}=\operatorname{span}(E_0,E_{2c},E_{2s}),
\qquad
W_{\mathrm{odd}}=\operatorname{span}(E_{1c},E_{1s}),
$$

where $E_{1c}=(e_{13}+e_{31})/\sqrt2$ and $E_{1s}=(e_{23}+e_{32})/\sqrt2$. Its coefficient has period $\pi/\omega$, even when the full torus motion is quasiperiodic. Thus this transverse equation admits an ordinary Floquet calculation.

The new [diagnostic script](zero-charge-recurrent-torus.py), run once for this new equation, gives the following multipliers at $\sigma=1$; the complete [output](zero-charge-recurrent-torus.txt) records the integration tolerances and numerical symplectic defects.

| Block | Numerical multiplier pair |
|---|---|
| Even | $-313.9846955$, $-0.00318486861$ |
| Even | $33.17886081$, $0.03013967254$ |
| Even | $-1$, $-1$ |
| Odd | $35.94986567$, $0.02781651563$ |
| Odd | $0.04648925464\pm0.99891879009i$ |

This is evidence for three hyperbolic pairs per unused spatial copy, hence fifteen such pairs in the full scalar dynamics. The corresponding positive numerical rates are approximately $0.37487310\sigma$, $0.22833438\sigma$, and $0.23356445\sigma$. These are numerical diagnostics, not certified enclosures. The exact neutral solution below explains the double multiplier $-1$; its tiny numerical split is not interpreted as another instability.

The unstable directions, if certified, survive the linearized physical moment constraint. The color moment has zero first variation for an unused spatial column by spatial orthogonality. The spatial moment is proportional to

$$
\mathcal W(B,Z)=\langle\dot B,Z\rangle-\langle B,\dot Z\rangle.
\tag{19}
$$

The spatial-orbit solution $B(t)$ satisfies (18), so this Wronskian is constant. Over the coefficient period, $B$ is antiperiodic. If $Z$ has Floquet multiplier $\rho$, then the Wronskian changes by $-\rho$. Thus $\rho\ne-1$ forces $\mathcal W=0$. In particular, a hyperbolic mode satisfies the linearized charge constraint and cannot be identified with the neutral spatial-orbit direction $B(t)$.

The script uses the existing recorded coefficient values and integrates only this new Floquet equation. It does not rerun the perpendicular or spin-one coefficient certificates. Its execution is

```sh
uv run --with numpy --with scipy python research/bfss-higher-rank-excited-states/work/zero-charge-recurrent-torus.py
```

### Charge-reduced Hill equation

A further exact reduction removes the neutral spatial-orbit direction in the even block. Put $\theta=\omega t$, $\widehat b=E\cos\theta+F\sin\theta$, $\widehat t=-E\sin\theta+F\cos\theta$, and $n=\sqrt{1-\alpha^2}E_{2c}-\alpha E_0$. Write $Z=f\widehat b+g\widehat t+\ell n$. Since $L(M)B=\beta\sigma^2B$, the radial-frame equation is $\ddot f-2\omega\dot g=0$, while (19) at zero charge gives $\dot f=2\omega g$. The remaining equation is

$$
\frac{d^2}{dt^2}\binom g\ell
=\sigma^2
\begin{pmatrix}
\delta&\gamma\sin\theta\\
\gamma\sin\theta&C_0-d_0\sin^2\theta
\end{pmatrix}\binom g\ell,
\tag{19a}
$$

where

$$
\begin{aligned}
h_0&=\frac{2\tau}{3},\qquad
C_0=2\beta+\frac4{21}+2k\nu,\\
\delta&=C_0-h_0\alpha^2-6k\nu(1+\nu)
=\frac4{21}-4k\nu^2-\frac{\tau\nu}{6}>0,\\
\gamma&=h_0\alpha\sqrt{1-\alpha^2},\qquad
d_0=h_0(1-\alpha^2).
\end{aligned}
\tag{19b}
$$

The accepted coefficient bounds prove the displayed positive sign. However, $\gamma\ne0$, and the second diagonal entry changes sign. The first component is therefore not an invariant scalar Hill equation. This short reduction supplies a concrete starting point for an analytic instability proof, but no elementary invariant-cone or scalar comparison proof is established here. The transverse multiplier count retains its numerical status.

## Natural-scale quantum test

For the actual full operator $K$, dilate $Y=Ry$ and put $h=R^{-3}$. With the unitary dilation $U_R$, the exact rescaled expression is

$$
P_{h,R}=R^{-4}U_R(K-\lambda)U_R^{-1}
=\frac12(hD_y)^{\mathsf T}G(hD_y)+V_4(y)I
+hF(y)-\lambda R^{-4}I.
\tag{20}
$$

A normalized original approximate eigenvector with residual $o(1)$ would have rescaled residual $o(R^{-4})=o(h^{4/3})$. Consequently any nonzero locally tight semiclassical measure is supported on $p=T+V_4=0$ and its trace is locally invariant under $H_p$. The full matrix term remains at subprincipal order. Local invariance alone is a necessary condition, not a construction of such a measure or of an approximate vector. A sequence can also distribute its mass over increasingly many configuration scales, so a nonzero measure at one selected scale must not be assumed without a tightness argument.

For a real scalar symbol $a$, the complete polynomial Weyl commutator is

$$
\begin{aligned}
\frac{i}{h}[P_{h,R},\operatorname{Op}_h^w(a)]
=\operatorname{Op}_h^w\!\left(&H_pa\,I
-h\sum_j(\partial_jF)\partial_{\eta_j}a\right.\\
&\left.+\frac{h^2}{24}\sum_{i,j,k}
(\partial_{ijk}V_4)\partial_{\eta_i\eta_j\eta_k}a\,I\right).
\end{aligned}
\tag{21}
$$

There is no higher polynomial remainder. Suppose the observable and the two remainder symbol families are uniformly bounded, and its principal quadratic form satisfies

$$
\operatorname{Op}_h^w(H_pa)\ge cB_h^*B_h-\varepsilon I-ChI,
\qquad \|B_h\|\le C.
$$

Pairing (21) with the actual residual then gives, for a normalized physical vector,

$$
\boxed{\quad
\|B_hU_Ru\|^2
\le C\left[R^{-1}\|(K-\lambda)u\|+\varepsilon+R^{-3}\right].
\quad}
\tag{22}
$$

The identity is first used on compact inherited tests and extends to the actual minimal graph closure when the stated boundedness conditions hold. It selects no self-adjoint extension or outgoing boundary condition. Scalar invariant observables preserve the full inherited sector; compact-group averaging can enforce invariance without discarding the Clifford term.

Equation (22) states the kind of mass estimate that would advance global exclusion. The new torus shows why a uniform classical positive symbol on the whole physical zero shell cannot supply it. For its invariant probability measure $\mu_{\mathbb T}$,

$$
\int H_pa\,d\mu_{\mathbb T}=0
\tag{23}
$$

for every smooth single-valued $a$ near the torus. Hence $H_pa\ge c>0$ there is impossible. Adding a multiple of $p$ does not alter this conclusion on $p=0$. This obstruction concerns strict classical positivity with uniform symbol control; it does not rule out a quantum estimate exploiting transverse instability and uncertainty.

## Boundary and spectral limit

Finite classical escape in other directions would not by itself complete the minimal-domain argument. A finite orbit segment running from infinity to infinity can carry a finite time measure locally invariant against compact tests. More generally, for a finite locally invariant measure and the sets $D_t$ on which the flow exists through time $t$, local invariance gives $\mu(D_t)=\mu(D_{-t})$: outgoing loss can be balanced by incoming boundary flux. Minimal-domain membership does not automatically pass uniform endpoint traces to a local defect measure. A global bounded commutator estimate such as (22), or an equivalent zero-incoming-flux result, must still be proved. The recurrent torus adds a separate complete trapped set which cannot be disposed of by a finite-escape premise at all.

The torus therefore identifies an actual mixed-angle, natural-momentum regime left after local graph compactness and support-adapted regularization. It has zero classical physical charge, while its computed transverse dynamics warn against a stable Gaussian construction. No quantum reducing subspace is used, no fermion state is frozen, and no maximal-domain tail is promoted to a minimal-domain sequence.

The present batch proves neither a global residual gap nor a normalized minimal-domain Weyl sequence. The remaining quantum alternatives require control of the full transverse motion, equivariant fiber transport, and localization at infinity. The exact recurrent set and its physical charge calculation make that unresolved region concrete.
