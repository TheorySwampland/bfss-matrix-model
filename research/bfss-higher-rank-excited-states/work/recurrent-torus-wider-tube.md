# Recurrent torus wider tube

Date: 2026-10-16. Batch: 051. Status: a wider local quantum residual bound obtained from an actual cubic canonical transformation; pending independent review. The unit [ENTRY](../ENTRY.md) was reread fully. The [complete quartic operator](weighted-quartic-core-operator.md), [exact recurrent torus](zero-charge-recurrent-torus.md), and [bounded logarithmic estimate](recurrent-torus-quantum-gap.md) are accepted inputs. The new [cubic normal form](recurrent-torus-cubic-normal-form.md) supplies the classical transformation used here. No previous coefficient certificate or Floquet integration is rerun.

## Result

The all-normal tube in the preceding quantum estimate can be widened from radius $\varepsilon h^{1/4}$ to

$$
\boxed{\qquad \rho_h=\varepsilon h^{1/6},\qquad \varepsilon>0\text{ sufficiently small}.\qquad}
\tag{1}
$$

Here all directions transverse to the compact isotropic recurrent set $\Lambda$ are included, also the longitudinal action variables. The exact rescaled full operator is

$$
P_{h,R}=R^{-4}U_R(K-\lambda)U_R^{-1}
=\tfrac12(hD)^{\mathsf T}G(hD)+V_4+hF-\lambda R^{-4},
\qquad h=R^{-3}.
\tag{2}
$$

For a profile confined to the tube (1), with negligible microlocal tails in the operator graph norm, the residual obeys

$$
\boxed{\qquad
\|P_{h,R}v_h\|\ge \frac{ch}{\log(1/h)}\|v_h\|.
\qquad}
\tag{3}
$$

The same result holds for $\rho_h=h^\alpha$ with any fixed $1/6<\alpha<1/2$. An arbitrary-domain cutoff version is given below and imposes no tail hypothesis on the original candidate.

The proof keeps all 45 canonical pairs, the full Clifford subprincipal, the fixed inherited covariance, and the actual minimal domain. It uses every expanding and contracting subspace of the actual finite unused-spatial return. It needs neither a certified catalog of those multipliers nor a nonresonance assumption involving the unclassified $s,c$ block.

In original quartic variables the lower bound is still $cR/\log R$, but the permitted tube now has adapted configuration deviations $O(R^{1/2})$ and momentum deviations $O(R^{3/2})$. This is a radius gain, not a global approximate-spectrum exclusion.

## Actual cubic input

The classical normal form is finite and explicit at the level required by (3). Its structural input is the exact product decomposition

$$
H=H_{ab}+O\bigl((s,c,p_s,p_c)^2\bigr).
\tag{4}
$$

The symplectic tube, linear normal frame, and cubic generating function are chosen in the $(a,b,p_a,p_b)$ factor. They preserve the order-two spectator ideal in (4). Thus the invariant physical submanifold, rather than a generic nonresonance assertion, determines the available cubic terms.

At a point of $\Lambda$, the little group is $\operatorname{Spin}(5)$. Unused-spatial variables are copies of its vector representation. At degree three there is no invariant with one or three such vector factors. A cubic term involving an unused vector consequently contains exactly two vector factors and one occupied scalar factor. A term with a single $s$ or $c$ factor is excluded by (4). A term with two such factors and one vector is excluded by the little group.

The occupied $(a,B)$ variational flow is polynomially bounded in both time directions. Its four out-of-plane pairs are harmonic, its two radial pairs are elliptic by the accepted exact radial calculation, and its two phase/action pairs are neutral with possible Jordan growth. This statement is made before removing group and tangent directions, so passing to the physical subspace does not require adding a missing normal block.

For the full finite unused-spatial return, let $U$, $S$, and $C_v$ be its real expanding, contracting, and unit-circle generalized spectral subbundles. Every Jordan block in $C_v$ is retained. Floquet theory for this finite periodic system gives polynomial bounds on $C_v$ and exponential bounds on $U,S$. The already proved physical pair guarantees $\dim U\ge5$. No numerical identification of the remaining multipliers is used.

The exact cubic Green integrals remove the classes

$$
UU\,Z_0,\qquad SS\,Z_0,\qquad
U C_v\,Z_0,\qquad S C_v\,Z_0,
\tag{5}
$$

where $Z_0$ is an occupied scalar center variable. They converge because each removed class contracts exponentially in one time direction while both center factors grow at most polynomially. The class $US\,Z_0$ is retained, including all its possible resonances. Cubics with no hyperbolic variable are retained as well.

These Green integrals are taken on the actual invariant bundles over the torus. They respect the finite return identification and compact symmetry action. They do not invert a torus derivative by a Fourier small-divisor argument. The unknown $s,c$ variational flow is absent from (5) and is not silently declared elliptic or polynomially bounded.

The resulting real cubic generator $G_3$ is smooth on the compact torus bundle. Its time-one Hamiltonian flow is an actual symplectic map on a fixed neighborhood. Taylor's formula after this map gives a remainder vanishing to fourth order, with uniform differentiated bounds. This supplies a finite canonical transformation, rather than a formal infinite Birkhoff series.

## Hyperbolic metric

The argument does not need a real diagonal Floquet logarithm. Choose $\eta>0$ smaller than the least expanding rate of the actual finite unused-spatial return. On $U$ an adapted metric is obtained from the convergent integral

$$
g_u(\vartheta)[x,x]
=\int_0^\infty e^{2\eta t}
\bigl|\Phi_u(-t;\vartheta)x\bigr|^2\,dt.
\tag{6}
$$

Here $\Phi_u$ is the actual variational transport and the initial norm is any smooth invariant bundle norm. Along an expanding solution the derivative of (6) is its instantaneous squared initial norm plus $2\eta g_u$. In particular it is at least $2\eta g_u$. Use the symplectically dual metric on $S$. Its forward derivative is at most minus $2\eta$ times itself.

In local dual orthonormal frames write the hyperbolic variables as $(X,\Xi)$, with $X\in\mathbb R^d$, $5\le d\le20$. The quadratic generator then has the form

$$
Q_{2,h}=\tfrac12\bigl(\Xi\cdot B(\vartheta)X
+X\cdot B(\vartheta)^{\mathsf T}\Xi\bigr),
\qquad \operatorname{Sym}B\ge\eta I,
\qquad \Xi=hD_X.
\tag{7}
$$

The base-connection contribution is included in (7). The frame transitions on $U\oplus S$ are simultaneous orthogonal changes on $X$ and $\Xi$. Consequently a radial logarithm in these two variables glues globally. Other normal directions need only local spectator polarizations; no global real polarization of their symplectic bundle is asserted.

## Finite-order quantum transfer

Cut $G_3$ off in a fixed neighborhood, preserving its actual germ near $\Lambda$ and the symmetry action. A properly supported real Weyl quantization is self-adjoint and generates a unitary time-one quantum transfer. Fixed-time Egorov expansion, together with the already constructed tube transfer, gives on a fixed compact phase neighborhood

$$
\begin{aligned}
\widetilde P_{h,R}={}&T_{\Lambda,h}+Q_{2,h}
+P_{\mathrm{spec},h}+B_{3,h}
+\operatorname{Op}_h^w(r_4)\\
&+hF_0(\vartheta)+h\operatorname{Op}_h^w(F_1)
+h^2E_h-\lambda R^{-4}.
\end{aligned}
\tag{8}
$$

The operator $P_{\mathrm{spec},h}$ contains the remaining quadratic form and all pure spectator cubics, including the unclassified $s,c$ block. It commutes with the radial observable below. The tangential operator and its orthogonal frame connection do so as well. The uniform Taylor bounds are

$$
r_4=O(|w|^4),\qquad F_1=O(|w|),\qquad \|E_h\|\le C,
\qquad w=(I,Z,\zeta).
\tag{9}
$$

The matrix $F_0+F_1$ contains the complete original Clifford term, transported by both canonical maps, and every subprincipal frame contribution. The term $F_0$ is multiplication on the base and finite coefficient fiber and commutes with the scalar hyperbolic observable. No fermionic expectation or eigenbranch is substituted.

The retained balanced cubic is

$$
B_{3,h}=\operatorname{Op}_h^w\bigl(X^{\mathsf T}C_1(\vartheta,Z_0)\Xi\bigr),
\tag{10}
$$

where $C_1$ is linear in occupied scalar center variables. Its entries, quantized only in the center and base variables, commute with $X$ and $\Xi$. After an enlarged center cutoff at radius $\rho$, their joint operator norm is at most $C\rho$. The cutoff is independent of the hyperbolic variables. Its replacement on an inner microlocal profile has negligible separated-support error.

All transfers in this step are fixed as $h\to0$. The uniformly bounded $h^2E_h$ comes from conjugating the fixed smooth operator on a fixed phase neighborhood. There is no claim of a uniform ordinary-symbol Egorov expansion for the later shrinking cutoffs or for the logarithm.

## Relative cubic commutator

Put $L_h=\log(1/h)$ and use the same bounded functional-calculus observable as before, now on the entire expanding and contracting bundle:

$$
F_h(Y)=\log\frac{|Y|^2+h}{|Y|^2+1},\qquad
A_h=\frac{F_h(X)-F_h(\Xi)}{L_h},\qquad
\|A_h\|\le1.
\tag{11}
$$

Define the positive bounded multiplier

$$
D_h(Y)=\frac{|Y|^2}{|Y|^2+h}-\frac{|Y|^2}{|Y|^2+1}.
$$

The exact quadratic commutator and (7) give

$$
i[Q_{2,h},A_h]\ge
\frac{2\eta h}{L_h}\bigl(D_h(X)+D_h(\Xi)\bigr).
\tag{12}
$$

The retained cubic is estimated relative to this same positive weight. Since its center coefficients commute with $X,\Xi$, the first commutator is an exact first derivative, for example

$$
\frac{i}{h}[B_{3,h},F_h(X)]
=2\sum_{i,j}X_i\widehat C_{1,ij}X_j
\left(\frac1{|X|^2+h}-\frac1{|X|^2+1}\right).
\tag{13}
$$

The analogous formula for $F_h(\Xi)$ has the transposed coefficient. The $C\rho$ coefficient bound therefore gives

$$
\left|\langle v,i[B_{3,h},A_h]v\rangle\right|
\le\frac{C\rho h}{L_h}
\langle v,(D_h(X)+D_h(\Xi))v\rangle.
\tag{14}
$$

Thus the cubic is absorbed for small $\rho$, independently of any resonance between expanding rates. Estimating it merely as a generic cubic would lose this information and recover the previous radius restriction.

The dimension-independent uncertainty inequality established in the previous note remains valid:

$$
\frac{|X|^2}{|X|^2+h}+\frac{|\Xi|^2}{|\Xi|^2+h}\ge c_0I,
\qquad c_0=\frac{1-1/\sqrt{2\pi}}5>0.
\tag{15}
$$

On an inner phase tube of radius $\rho$, subtracting the two upper regularizers costs at most $C\rho^2\|v\|^2$. Equations (12)–(15) hence supply a positive term of order $h/L_h$ for every spectator state.

## Quartic remainder bound

Use the exact heat-functional-calculus commutator bound from the preceding note. For a bounded operator $B$ with bounded linear-coordinate commutators it states

$$
\|[B,A_h]\|\le
\frac{C}{\sqrt h\,L_h}
\sum_{j=1}^d\bigl(\|[B,X_j]\|+\|[B,\Xi_j]\|\bigr).
\tag{16}
$$

It follows by integrating Duhamel's formula for $e^{-t|X|^2}$ and $e^{-t|\Xi|^2}$. It does not expand the logarithm in a critical-symbol Moyal series.

Cut $r_4$ off in an enlarged phase tube. Its pair derivatives have operator norm $O(\rho^3)$: after scaling transverse variables by $\rho$, their differentiated symbols are bounded and the effective normal parameter is $h/\rho^2$. Linear-coordinate Weyl commutators are exact. Therefore

$$
\left\|i[\operatorname{Op}_h(r_{4,\rho}),A_h]\right\|
\le\frac{C\sqrt h\,\rho^3}{L_h}.
\tag{17}
$$

The same argument for the full matrix subprincipal variation, and boundedness for the transfer error, give

$$
\|i[h\operatorname{Op}_h(F_1),A_h]\|
\le\frac{Ch^{3/2}}{L_h},\qquad
\|i[h^2E_h,A_h]\|\le Ch^2.
\tag{18}
$$

For (1), the right side of (17) is $C\varepsilon^3h/L_h$. Choose $\varepsilon$ small enough, then $h$ small enough. The errors in (14), (17), and (18) are absorbed into the positive term. Consequently

$$
\langle v,i[\widetilde P_{h,R},A_h]v\rangle
\ge\frac{ch}{L_h}\|v\|^2.
\tag{19}
$$

The bounded residual pairing is at most $2\|\widetilde P_{h,R}v\|\,\|v\|$, proving (3). For $\rho=h^\alpha$, the quartic error is absorbable when $3\alpha>1/2$. At the endpoint $\alpha=1/6$ the small fixed prefactor is used. The upper restriction $\alpha<1/2$ ensures separated-support errors are negligible to any prescribed order; all assertions here use fixed powers of $h$.

## Actual-domain cutoff version

Choose nested invariant tube cutoffs directly as properly supported scalar Weyl operators in the original variables. Their symbols are pulled back from the final canonical tube. Let $\chi_{\rho,h}$ select an inner tube and let $\Gamma_{\rho,h}$ equal one near the enlarged full derivative support of $\chi_{\rho,h}$, with support in its collar. They have uniform operator bounds. Only the application of (3) to $\chi_{\rho,h}u$ uses the transfer.

The original operator in (2) is still the exact quadratic kinetic plus quartic scalar potential plus linear Clifford term. Its literal polynomial Weyl commutator, together with tangency of $H_p$ to $\Lambda$, gives

$$
\|[P_{h,R},\chi_{\rho,h}]u\|
\le Ch\|\Gamma_{\rho,h}u\|
+C\left(\frac{h^2}{\rho}+\frac{h^3}{\rho^3}\right)\|u\|
+O(h^N)\|u\|.
\tag{20}
$$

The separated enlarged collar permits factorization of the principal commutator to arbitrary order. Applying the local gap to the cutoff vector yields

$$
\boxed{\quad
\|\chi_{\rho,h}u\|
\le C\frac{L_h}{h}\|P_{h,R}u\|
+CL_h\|\Gamma_{\rho,h}u\|+o(1)\|u\|.
\quad}
\tag{21}
$$

This now holds with the wider radius (1), or any fixed power $1/6<\alpha<1/2$. The explicit vanishing remainder includes $L_h(h/\rho+h^2/\rho^3+h)$.

The estimate is first obtained on the actual compact smooth inherited domain. For fixed $h$, the proper cutoffs and commutator terms are bounded operators. Graph closure therefore gives (21) on the actual minimal domain. Compact symmetry averaging of the scalar observable preserves the positive estimate and the inherited finite sector; the Clifford fiber is unchanged. No self-adjoint extension or boundary condition at infinity is selected.

In particular, a normalized candidate with original residual $o(1)$ has $\|P_{h,R}u\|=o(h^{4/3})$. Positive mass in the inner tube then forces collar norm at least $c/L_h$. This is an arbitrary-candidate consequence, whereas the uncut residual bound (3) requires its stated graph-small tails.

## Scope

The radius gain uses the actual cubic selection rule and an exact finite homological inverse. The unknown $s,c$ behavior, every remaining normal derivative, and the entire matrix subprincipal are retained in terms controlled at quartic order or commuting with the chosen observable.

There is no claim of a fixed-radius gap, arbitrary-order normalization, or exclusion of every limiting measure supported on $\Lambda$. A quartic normal-form step would encounter new mixed terms and would require further analysis; the current argument does not assume its solvability. Broad or multiscale concentration and the global real approximate spectrum remain open.
