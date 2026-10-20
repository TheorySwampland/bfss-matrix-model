# Spectator circular hyperbolic pair

Date: 2026-10-20. Batch: 056. Status: an actual smooth invariant symplectic hyperbolic pair and a full-fiber shrinking-tube quantum residual obstruction; new results await independent review. The unit [ENTRY](../ENTRY.md) was reread fully. The AI forum is closed and no partner unit is used. Inputs are the executed certificate in [circular cocycle](spectator-circular-cocycle.md), the full normal expression in [weighted quartic core](weighted-quartic-core-operator.md), and the already proved bounded-observable argument in [axial quantum tube](spectator-axial-quantum-tube.md). No numerical certificate or unchanged calculation is rerun.

## Result

The certified six-dimensional odd circular cocycle has a smooth invariant splitting

$$
\mathbb R^6=E^s\oplus E^0\oplus E^u,
\qquad (\dim E^s,\dim E^0,\dim E^u)=(1,4,1).
\tag{1}
$$

The plane $E^{\mathrm{hyp}}=E^s\oplus E^u$ is symplectic. In shear-angle time, its contraction and expansion rate is at least

$$
a_+=\frac{1329}{6400},
$$

while the four-dimensional middle flow has a two-sided upper growth rate

$$
a_0=\frac{1231}{6400}<a_+.
\tag{2}
$$

All bundles and their invariant projectors are $C^\infty$ over the circular torus. Neither a global orientation of either line nor bounded middle evolution is asserted. The separation in (2) is internal to the odd block; no dominance over the other spin-three, perpendicular, or occupied directions is needed.

Fix a nonzero circular amplitude $\sigma>0$, and let $M_\sigma$ be the compact rotation saturation of its zero-charge torus. For

$$
\frac13<b<\frac12,\qquad \delta_h=h^b,
\tag{3}
$$

every normalized full-fiber vector in the inherited minimal domain which is rapidly microlocalized in a $\delta_h$ phase-space tube around $M_\sigma$, in the precise sense of (20) below, satisfies

$$
\boxed{\quad
\|(P_h-e_h)v_h\|\ge c_{\sigma,b}\,h^{2-2b}
\qquad(e_h\in\mathbb R).
\quad}
\tag{4}
$$

In particular, these vectors cannot attain the required $o(h^{4/3})$ residual at $e_h=\varepsilon h^{4/3}$. Equation (4) includes non-Gaussian states, all 45 coordinate derivatives, the complete Clifford fiber, and the actual equivariant minimal domain. It does not exclude wider tubes, a nonnegligible localization collar, or approximate eigenvectors concentrated elsewhere.

## From the certificate to a dichotomy

Use the exact odd equation $X'=A(\theta,\psi)X$ in [circular cocycle, equation (6)](spectator-circular-cocycle.md#exact-reflection-reduction), with base velocity $(1,\rho)$. Put

$$
\alpha=\frac15,\quad B=A-\alpha I,
\quad \mathcal L=\partial_\theta+\rho\partial_\psi,
\quad H=\mathcal LQ+B^{\mathsf T}Q+QB.
$$

The accepted certificate gives

$$
H\ge\delta_0I,\qquad \delta_0=\frac{49}{100},\qquad
\|Q\|\le M_0=32,
\qquad \operatorname{inertia}Q=(1+,5-).
\tag{5}
$$

A convenient analytic coefficient bound is $\|B\|<11$. Indeed, $\rho^2<0.372$, the vector in the formula for $K_s$ has squared norm at most $\max(45\rho^2-5,25\rho^2)<12$, and its additional rank-one coefficient is less than $12$. Also $\|G_a/7\|=10/7$. Hence the stiffness in the odd equation has norm less than $0.372(24+10/7)<10$, so $\|A\|<10$ and $\|B\|<11$.

Here is a direct dichotomy proof. Write $\Psi(t,x)$ for the $B$ evolution at base $x=(\theta,\psi)$, and let $E_Q^-(x)$ be the negative spectral five-plane of $Q(x)$. For a finite horizon $T$, define

$$
F_T(x)=\Psi(T,x)^{-1}E_Q^-(x+T(1,\rho)).
$$

If $z(0)\in F_T(x)$ and $q(t)=z(t)^{\mathsf T}Q(x+t(1,\rho))z(t)$, then $q(T)<0$ and

$$
q'(t)=z(t)^{\mathsf T}H(x+t(1,\rho))z(t)\ge\delta_0|z(t)|^2.
\tag{6}
$$

Thus $q<0$ throughout $[0,T]$. With $K_0=11$ and $0\le t\le T-1$,

$$
-q(t)\ge\delta_0\int_t^{t+1}|z(r)|^2dr
\ge c_1|z(t)|^2,
\qquad c_1=\delta_0\int_0^1e^{-2K_0r}dr>0.
$$

The last inequality uses $|z(t+r)|\ge e^{-K_0r}|z(t)|$, which follows by applying the evolution bound to the inverse flow. Also

$$
(-q)'\le-\frac{\delta_0}{M_0}(-q).
$$

Consequently all vectors in $F_T$ satisfy a uniform decay estimate up to time $T-1$, with rate

$$
\nu=\frac{\delta_0}{2M_0}=\frac{49}{6400}.
\tag{7}
$$

Grassmann compactness as $T\to\infty$ produces a five-plane whose solutions decay forward at this rate. This limit is unique. Every nonzero bounded-forward solution has $q(t)<0$ for all $t$: a nonnegative value would cross strictly to the positive cone by (6), after which the cone estimate forces exponential growth. The bounded-forward vector space is therefore negative definite for $Q$ and has dimension at most five. The limiting five-plane is exactly that space; call it $F(x)$.

The reverse-time construction, with positive spectral terminal data, gives a one-dimensional space $U(x)$ of solutions decaying backward. Its nonzero vectors have $q>0$. Hence $U\cap F=0$ and their dimensions sum to six. The bounded-orbit descriptions give invariance. Taking Grassmann limits along a convergent sequence of base points and using the same uniform estimates proves continuity and uniqueness of both bundles.

After this limiting construction, the constants improve without estimating the smallest global eigenvalue of $Q$. On $F$, decay gives $q(t)\to0$ as $t\to+\infty$, so

$$
-Q(x)[z,z]=\int_0^\infty z(t)^{\mathsf T}H(x+t\omega)z(t)dt
\ge\frac{\delta_0}{2K_0}|z|^2.
$$

The same backward argument holds on $U$. Thus

$$
-Q|_F\ge c_0I,\qquad Q|_U\ge c_0I,
\qquad c_0=\frac{49}{2200}.
$$

Combining this coercivity with (6) gives the actual uniform exponential dichotomy

$$
\boxed{\quad
\|\Psi(t,x)|_{F(x)}\|\le C_0e^{-\nu t},\qquad
\|\Psi(-t,x)|_{U(x)}\|\le C_0e^{-\nu t},
\quad C_0=\sqrt{M_0/c_0}<38,
\quad t\ge0.
\quad}
\tag{8}
$$

This is stronger than forward growth of an open cone. It constructs the invariant spaces and both time directions directly.

## Smoothness and the symplectic partner

The two bundles are uniformly transverse. For a unit $u\in U$, let $f$ be its Euclidean orthogonal projection onto $F$. Since $Q[u,u]\ge c_0$ and $Q[f,f]\le0$,

$$
c_0\le |Q[u,u]-Q[f,f]|
\le2M_0|u-f|.
$$

Hence

$$
\operatorname{dist}(u,F)\ge d_0,
\qquad d_0=\frac{c_0}{2M_0}=\frac{49}{140800}.
\tag{9}
$$

To justify the regularity needed below, choose a sufficiently long fixed step $T$. The derivative of the forward Grassmann action at the line $U$, in graph coordinates $\operatorname{Hom}(U,F)$, is

$$
R\longmapsto\Psi_F(T)R\Psi_U(T)^{-1}.
$$

Equation (8) bounds its norm by $C_0^2e^{-2\nu T}$ in splitting norms. Transversality (9) gives fixed uniform comparisons with a smooth Grassmann metric. Increasing $T$ makes the graph transform a strict contraction on a uniform neighborhood of the continuous section $U$.

A smooth initial section in that neighborhood can be obtained by smoothing the continuous orthogonal projector and taking its nearby rank-one spectral projector. The successive graph transforms are smooth and converge uniformly. Their differentiated fixed-point equations justify convergence of derivatives as well: at order $j$, the highest derivative is multiplied by the same strict fiber contraction, while the base map is a rigid translation with derivative the identity and higher derivatives zero. All other terms involve already controlled lower derivatives and smooth coefficients. The resulting affine contraction estimates inductively give convergence in every $C^j$ norm. Applying the inverse-time graph transform to $F$ gives the same conclusion. Thus $U,F$ and their projectors are $C^\infty$. No Diophantine hypothesis or separation from other scalar blocks is used.

Let $\Omega$ be the standard symplectic form in the odd variables $X=(c_-,\partial_\theta c_-)$. The original $A$ is Hamiltonian because its stiffness is symmetric. Its physical canonical form differs from $\Omega$ by a fixed nonzero scalar on each fixed-amplitude torus; symplectic orthogonality is therefore the same. Set

$$
E^u=U,\qquad E^s=F^\Omega,\qquad E^0=F\cap U^\Omega.
\tag{10}
$$

The line $F^\Omega$ lies in $F$. It pairs nontrivially with $U$: otherwise it would be orthogonal to $U\oplus F=\mathbb R^6$, contradicting nondegeneracy of $\Omega$. Thus (10) gives (1), the pair $E^s\oplus E^u$ is symplectic, and $E^0$ is its symplectic orthogonal complement. All are smooth and invariant.

For unit $s\in E^s$ and $u\in U$, the symplectic pairing has magnitude at least $d_0$ by (9). Returning from $B$ to $A$, the backward unstable bound in (8) becomes $C_0e^{-a_+t}$, where $a_+=\alpha+\nu$. Symplectic invariance of this pairing gives the stable partner bound

$$
\|\Phi(t)|_{E^s}\|\le(C_0/d_0)e^{-a_+t},
\qquad
\|\Phi(-t)|_{E^u}\|\le C_0e^{-a_+t}.
\tag{11}
$$

The forward middle bound follows from $E^0\subset F$:

$$
\|\Phi(t)|_{E^0}\|\le C_0e^{a_0t},\qquad a_0=\alpha-\nu.
$$

The symplectic projection onto $E^0$ along the pair has norm at most $1+2/d_0$: in unit pair frames, each of its two complementary rank-one projections costs at most $1/d_0$. Consequently the inverse norm of the restricted symplectic form on $E^0$ has the same bound. Symplectic duality then gives

$$
\|\Phi(-t)|_{E^0}\|\le C_0(1+2/d_0)e^{a_0t}.
\tag{12}
$$

Equations (11)–(12) prove the symmetric gaps asserted in (2). They do not say that the four middle Lyapunov exponents vanish. Neither smoothness nor the dichotomy trivializes a possibly nonorientable real line bundle.

## A smooth quadratic escape without a line frame

There is an orientation-free escape form directly from the certificate. On $U$ use the positive metric $g_u=Q|_U$. Define the smooth scalar

$$
\lambda(x)=
\frac{u^{\mathsf T}(\mathcal LQ+A^{\mathsf T}Q+QA)u}
{2u^{\mathsf T}Qu},\qquad 0\ne u\in U(x).
$$

It is independent of the chosen nonzero local vector because $U$ is a line. Equation (5) and $Q[u,u]\le M_0|u|^2$ give $\lambda\ge\alpha+\nu=a_+$. Define the positive metric on the partner by symplectic duality,

$$
g_s(s)=\frac{|\Omega(s,u)|^2}{g_u(u)},\qquad s\in E^s(x).
\tag{13}
$$

Again this does not depend on the local choice of $u$. Along the actual linearized flow,

$$
\mathcal L_Ag_u=2\lambda g_u,\qquad
\mathcal L_Ag_s=-2\lambda g_s.
$$

Let $\pi_u,\pi_s$ be the smooth invariant projections in (1). The globally defined quadratic form

$$
g_2(x,z)=g_u(\pi_uz)-g_s(\pi_sz)
$$

therefore satisfies

$$
\boxed{\quad
\mathcal L_Ag_2=q_2
=2\lambda\,[g_u(\pi_uz)+g_s(\pi_sz)]
\ge2a_+[g_u(\pi_uz)+g_s(\pi_sz)].
\quad}
\tag{14}
$$

Its associated bilinear form has the middle four-plane as its radical and has nonzero inertia $(1+,1-)$. The positive form in brackets controls the entire hyperbolic pair, with uniform constants. For example $g_u\ge c_0|u|^2$ and $g_s\ge d_0^2|s|^2/M_0$. This construction avoids assuming a global periodic eigenvector or averaging the total norm of the four uncontrolled middle directions.

In physical time multiply (14) by $\omega_s=\sqrt\kappa\sigma$. The use of the physical symplectic form in (13), instead of its constant multiple $\Omega$, only changes the stable metric by a positive constant.

## Compact base and the full normal bundle

The circular saturation is a smooth compact isotropic five-manifold,

$$
M_\sigma\cong
(\operatorname{SO}(3)\times\mathbb T^2)/\mathbb Z_2,
\qquad
(g,\theta,\psi)\sim(gR_z(\pi),\theta,\psi+\pi).
\tag{15}
$$

To see the identification, the nonzero circular pair $(a,p_a)$ determines its oriented plane; any equality of parameterized states then reduces the two rotations to a rotation around its normal. The ordered shear pair is formed from $E=\eta E_{2c}+\sqrt{1-\eta^2}E_0$ and $F=E_{2s}$, with both coefficients in $E$ nonzero. A rotation about the normal preserves this ordered circle plane only at angles $0,\pi$, yielding exactly (15). The $E_0$ components of the shear position and momentum determine its phase, and the remaining planar spin-two components determine the rotation modulo that deck transformation. These observations also prove injective immersion. The deck action is free, and compactness gives an embedding.

The two fixed-radius phase circles are isotropic. Pairings with rotation directions vanish because the full physical moment map is zero on the family; rotation–rotation pairings vanish for the same reason. Thus $M_\sigma$ is isotropic. Its base flow is rigid phase translation with $g$ constant, so the derivative argument above also applies to the saturation.

Reflection in the plane normal to the spin-one circle gives a smooth odd cubic bundle. Its six-dimensional canonical phase bundle is an invariant direct summand of the full scalar variational equation. The pair (10) is a smooth symplectic rank-two summand inside it. Extend its invariant symplectic projection by zero on every other variational block. This does not require bounds on their growth. At quadratic order, neither the other four odd directions nor the even spin-three, perpendicular, occupied, or symmetry directions feed into this projected pair.

The construction respects the actual compact symmetries and finite identifications. Rotations transport it equivariantly. Canonical conjugation gives the phase shift $\psi\mapsto\psi+\pi$ and reverses the cubic canonical pair. The inherited half-return gives $(\theta,\psi)\mapsto(\theta+\pi,\psi+\pi)$ and its recorded cubic sign. The certificate is $\pi$-periodic in both phases; the uniquely selected invariant bundles and the quadratic metrics therefore descend. These transformations commute with forward scalar flow. No anti-symplectic time reversal is included in an averaging operation.

Use a smooth invariant tubular retraction around $M_\sigma$, and let $z$ be a normal displacement. Extend (14) using the projected pair. Taylor expansion of the **full** scalar Hamilton vector field then gives

$$
H_kg_2=q_2+R_3,\qquad
q_2\ge c_\sigma|\pi_{\mathrm{hyp}}z|^2,
\qquad R_3=O(r^3),\quad g_2=O(r^2),
\tag{16}
$$

where $r$ is distance to $M_\sigma$. All derivatives have their corresponding smooth vanishing-order bounds. The direct-summand property is precisely what excludes a quadratic error involving other modes; their coupling starts in $R_3$.

## Quantum uncertainty and bounded observable

The exact full scaled expression is

$$
P_h=\operatorname{Op}_h^w(k)+hF(x),\qquad
k=\tfrac12p^{\mathsf T}Gp+\mathcal V_4(x),
\qquad F=\mathcal F_1(s)+\mathcal F_r(b).
\tag{17}
$$

In a local symplectic frame of the pair, let $\ell_1,\ell_2$ be its two real linear normal coordinate functions. Their bracket is $1+O(r)$. The positive form $q_2$ can be factored locally as

$$
q_2=c(\ell_1^2+\ell_2^2)+\sum_j b_j^2,
\tag{18}
$$

with smooth coefficients and $c>0$. A fixed square partition on the compact base combines these factorizations. Thus no global symplectic frame or orientation of the individual lines is needed.

For vectors localized as below, Weyl multiplication of each real symbol with itself has no order-$h$ correction. The canonical uncertainty inequality for $L_j=\operatorname{Op}_h^w(\ell_j)$ then gives

$$
\langle\operatorname{Op}_h^w(q_2)v_h,v_h\rangle
\ge c h-C(h\delta_h+h^2).
\tag{19}
$$

This is the factorization argument of [axial quantum tube](spectator-axial-quantum-tube.md#quantum-uncertainty), now with the smooth pair proved above. It avoids an order-$h$ sharp Gårding error competing with the desired positive term.

Precisely, take invariant compact phase-space cutoffs $\psi_h=1$ for $r\le\delta_h$, supported in $r\le2\delta_h$, with derivative bounds $C_\alpha\delta_h^{-|\alpha|}$. The hypotheses for (4) are

$$
\boxed{\quad
\|v_h\|=1,\qquad v_h\in D(P_{h,\min,\chi}),\qquad
\|(I-\operatorname{Op}_h^w(\psi_h))v_h\|=O(h^\infty).
\quad}
\tag{20}
$$

This is full position-and-momentum localization. A merely $o(1)$ exterior mass is not substituted for it, and no localization of $P_hv_h$ is assumed.

Choose a cutoff $\chi_h=1$ for $r\le3\delta_h$, supported for $r\le4\delta_h$, and use the scalar self-adjoint observable

$$
A_h=\operatorname{Op}_h^w(\chi_hg_2),\qquad
\|A_h\|\le C\delta_h^2.
$$

Fixed symmetric configuration cutoffs may be inserted on both sides, making its range compact smooth while changing all tube calculations by $O(h^\infty)$. The scalar invariant observable acts on the identity of the full Clifford fiber and preserves the inherited fixed type, conjugation sign, and half-return sector.

The bounded commutator calculation from the axial note applies without changing its scope:

$$
\begin{aligned}
\left\langle\frac{i}{h}[P_h,A_h]v_h,v_h\right\rangle
&\ge ch-C\left(\delta_h^3+h\delta_h+h^2+\frac{h^2}{\delta_h}\right)-O(h^\infty)\\
&\ge\tfrac c2 h.
\end{aligned}
\tag{21}
$$

Here $\delta_h^3$ is the full nonlinear remainder (16). The scalar polynomial has degree four, so its only higher odd Moyal term, after division by $h$, costs $O(h^2/\delta_h)$. The Clifford term is fully retained: its pointwise matrix commutator with a scalar symbol vanishes, and its exact remaining first-derivative commutator is $O(h\delta_h)$ because $F$ is linear. The separated cutoff collar is negligible under (20). The condition $b<1/2$ ensures $h/\delta_h^2\to0$ for the shrinking-symbol calculus, and $b>1/3$ gives $\delta_h^3=o(h)$.

On the other hand, for every real $e_h$,

$$
\left|\left\langle\frac{i}{h}[P_h,A_h]v_h,v_h\right\rangle\right|
\le\frac2h\|(P_h-e_h)v_h\|\,\|A_hv_h\|
\le C\frac{\delta_h^2}{h}\|(P_h-e_h)v_h\|.
\tag{22}
$$

Combining (21)–(22) proves (4). Initially the identities hold on the inherited compact smooth core. The compactly cut smoothing observable maps $L^2$ into that core, and its commutator is bounded for each fixed $h$, so the residual pairing passes to the minimal graph closure. No self-adjoint extension at normal infinity is selected. Only bounded observables act on the discarded tail in (20), which is why a separate graph-small tail assumption is unnecessary.

## Logarithmic gap and arbitrary-candidate mass

The reusable hypothesis in [axial mass transfer](spectator-axial-mass-transfer.md#reusable-hypothesis) is now satisfied by the circular family, including its additional shared-model and cutoff requirements. Here are the remaining geometric checks; the logarithmic commutator and annular proof need not be repeated.

Choose a local $g_u$-unit frame in $U$ and its symplectically dual frame in $E^s$, using (13). On overlaps they change by the same locally constant sign. They therefore give a flat metric symplectic connection on the pair, even when its lines are nonorientable. Split the symplectic normal bundle as $N=E^{\mathrm{hyp}}\oplus(E^{\mathrm{hyp}})^\Omega$, give the complement any invariant symplectic connection, and use the shared split isotropic-tube construction from [axial mass transfer](spectator-axial-mass-transfer.md#shared-canonical-model). A relative Moser map with the prescribed differential produces one fixed ambient canonical tube. Its exact pair transition is simultaneous parity; the remaining changes act only on base and complementary variables.

The full invariant-direct-summand property proved above puts all longitudinal action variations and the other normal directions in the complementary symplectic bundle. There are consequently no missing quadratic action–pair or spectator–pair cross terms. The pair term in the shared model is $\lambda_{\mathrm{phys}}(m)(X\Xi+\Xi X)/2$, with $\lambda_{\mathrm{phys}}\ge\omega_s a_+>0$. The finite-order microlocally unitary transfer has the same bounded $h^2E_h$ error, a scalar $O(|w|^3)$ remainder, and the complete matrix $h(F_0(m)+O(|w|))$ as in that shared construction. Tangential, complementary quadratic, and $F_0$ terms commute with the pair logarithm. Pair parity, metaplectic signs, and action/Maslov holonomy remain in the model section space and do not require a global eigenfunction or a quantization condition.

Finally, the circular $M_\sigma$ is invariant, so its original polynomial Hamilton vector field is tangent to it. For a radius-$r$ cutoff, $H_k\chi_r=O(1)$, with the same exact scalar and Clifford boundary costs $O(h+h^3/r^3+h^2/r)$. This verifies the original-variable tangential cutoff requirement in [the collar argument](spectator-axial-mass-transfer.md#collar-identity-on-the-actual-domain). The shared tube, the transfer, and these cutoffs preserve the same inherited covariance and minimal domain as above. These checks use no information about growth in the complementary blocks.

It follows that there are fixed $B>1$, $\epsilon>0$, and $C>0$ such that, for every fixed $0<\eta<1/4$ and

$$
h^{1/2-\eta}\le r\le\epsilon h^{1/4},
\qquad L_r=\log(K_0^2r^2/h),
$$

every normalized $u\in D(P_{h,\varepsilon,\min,\chi})$, with $P_{h,\varepsilon}=P_h-\varepsilon h^{4/3}$, obeys

$$
\boxed{\quad
\|\chi_ru\|^2
\le CL_r\|\Gamma_ru\|^2
+CL_r\left[
\frac{\|P_{h,\varepsilon}u\|}{h}
+\frac h r+\frac{h^2}{r^3}+h
\right]+O_\eta(h^N).
\quad}
\tag{23}
$$

Here $\chi_r$ selects the inner circular tube, and the enlarged bounded derivative collar $\Gamma_r$ is contained in $r/B<\operatorname{dist}(\,\cdot\,,M_\sigma)<Br$. No tail hypothesis or derivative norm of $u$ appears in (23). Constants in the main terms can be chosen independently of $\eta$; the small-$h$ threshold and separated-support remainder constants may depend on it.

In particular, the all-normal tube of radius $\epsilon h^{1/4}$ has the local residual floor $ch/\log(1/h)$ when its inner mass tends to one and its collar is negligible at the scale required by (23), for example with $O(h^\infty)$ tails. For an arbitrary normalized candidate with $\|P_{h,\varepsilon}u_h\|=o(h^{4/3})$, positive inner mass instead requires collar mass at least $c/L_r$.

The same annular transfer, applied to its positive full-fiber Husimi measure $\mu_h$, yields constants $C_1,\kappa_{\mathrm{mass}}>0$ such that

$$
\limsup_{h\to0}
\mu_h\{\operatorname{dist}(\,\cdot\,,M_\sigma)\le h^{1/2-\eta}\}
\le C_1\eta^{\kappa_{\mathrm{mass}}}.
$$

Hence

$$
\boxed{\quad
\mu_h\{\operatorname{dist}(\,\cdot\,,M_\sigma)\le r_h\}\longrightarrow0
\qquad\text{if }r_h\le h^{1/2-o(1)}.
\quad}
\tag{24}
$$

This includes $O(\sqrt h)$ and $\sqrt h\,\log(1/h)^a$ widths for every fixed $a$. The proof takes $h\to0$ at each fixed $\eta$, then $\eta\downarrow0$; it does not assume a uniform symbolic expansion at a merely polylogarithmic distance from $\sqrt h$. Equations (23)–(24) apply to arbitrary minimal-domain candidates, not only to states satisfying the stronger localization hypothesis (20).

## Scope

For example, $b=5/12$ gives the full circular-tube residual floor $ch^{7/6}$. Under $h=R^{-3}$ and $P_h=R^{-4}U_RKU_R^{-1}$, it becomes a lower bound $ch^{-1/6}$ for the original normal operator on this localized family. It cannot produce a residual tending to zero. Constants are for fixed nonzero amplitude, or a compact amplitude interval bounded away from zero; no uniformity at collapse of the circular amplitude is asserted.

The initial estimate (4) excludes concentration in the shrinking tubes (3), including non-Gaussian states. The logarithmic corollary widens the local gap to $\epsilon h^{1/4}$ and proves the arbitrary-candidate nonconcentration (24), without a negligible-tail premise. The certificate alone previously excluded only bounded transported positive Gaussian covariance. Broader concentration, another invariant set, or a more global normal profile remains possible. There is no fixed-radius resolvent estimate here. The real approximate-point spectrum of the unrestricted complete equivariant minimal operator, and the higher-rank BFSS assertion itself, remain unresolved.
