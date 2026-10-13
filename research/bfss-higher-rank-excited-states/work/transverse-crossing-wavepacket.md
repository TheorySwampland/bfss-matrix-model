# Transverse crossing wavepacket

Date: 2026-10-14. Status: a proved refinement of the local quadratic-crossing PDE theorem for input in the kernel of every outgoing ray derivative. The leading transition is a differential operator on the contact envelope, with amplitude $h^{5/6}$ and remainder $O(h^{9/10})$. For the actual decorated BFSS triangle block, the momentum derivative vanishes and the transverse bend Gram gives a positive coefficient on the full fixed-ray cancellation space. The research [entry](../ENTRY.md) was reread in full. This is a prepared-packet result; it does not establish a radiation map or decide the positive point-spectrum question.

## Result

Use the finite quadratic cluster, local smoothness, self-adjointness, and fixed phase-space localization of [the quadratic wavepacket theorem](quadratic-crossing-wavepacket.md#result):

$$
H_{j,h}=\left[-\frac{h^2}{2}\Delta+\lambda_j(x)\right]I_{d_j}+hB_j^w,
\qquad
H_h=\bigoplus_jH_{j,h}+hC^w,
\qquad C_{jj}=0.
\tag{1}
$$

The matrix symbols $B_j,C$ may depend on momentum; $B_j$ and the complete $C$ are Hermitian. Their localized derivatives are bounded. At $z_*=(x_*,\xi_*)$, all principal values and their full spatial gradients coincide, and all retained interblock coefficients vanish. For $j\ne k$, set

$$
\delta_{jk}=\lambda_j-\lambda_k,
\qquad
\kappa_{jk}=\frac12\xi_*^T\nabla^2\delta_{jk}(x_*)\xi_*\ne0,
\qquad
b_{jk}=X_{p_k}C_{jk}(z_*),
\tag{2}
$$

where $p_k(x,\xi)=|\xi|^2/2+\lambda_k(x)$. Coincident principal occupations are retained together inside a block. The existing reduction of a uniformly gapped complement, and the occupation-support separation of additional simple blocks at the BFSS Euler event, apply as in the preceding theorem.

Fix a source block $k$, a normalized Schwartz envelope $\varphi$, and a unit polarization

$$
v\in\mathcal D_k:=\bigcap_{j\ne k}\ker b_{jk}.
\tag{3}
$$

Define the unitary contact rescaling and the first derivative of the interblock symbol on envelope space by

$$
\begin{aligned}
(R_h f)(x)&=h^{-d/4}e^{i\xi_*\cdot(x-x_*)/h}
f\!\left(\frac{x-x_*}{\sqrt h}\right),\\
\mathscr L_{jk}&=\sum_{r=1}^d
\left[\partial_{x_r}C_{jk}(z_*)\,y_r+
\partial_{\xi_r}C_{jk}(z_*)\,D_{y_r}\right],
\qquad D_{y_r}=-i\partial_{y_r}.
\end{aligned}
\tag{4}
$$

Let $U_j$ be the exact diagonal-block propagators of (1), including their full subprincipal matrices, and put

$$
D_h(t,s)=\bigoplus_jU_j(t,s),\qquad
\rho=h^{3/10},\qquad
S_h=D_h(0,\rho)U_h(\rho,-\rho)D_h(-\rho,0).
\tag{5}
$$

For a source vector $\psi_{h,k}=R_h(\varphi v)$, the theorem is

$$
\boxed{
P_jS_h\psi_{h,k}
=-i c_0|\kappa_{jk}|^{-1/3}h^{5/6}
R_h[\mathscr L_{jk}(\varphi v)]
+O_{L^2}(h^{9/10}),\qquad j\ne k,
\quad c_0=3^{-1/6}\Gamma(1/3).
}
\tag{6}
$$

The estimate is uniform over the unit sphere of $\mathcal D_k$, with the envelope fixed. The source-block component is $\psi_{h,k}+O(h^{11/10})$. Equivalently, the outgoing reference in block $j$ is the exact packet
$U_j(\rho,0)R_h[\mathscr L_{jk}(\varphi v)]$, while the incoming reference is $U_k(-\rho,0)\psi_{h,k}$. Consequently

$$
\boxed{
\|P_jU_h(\rho,-\rho)U_k(-\rho,0)\psi_{h,k}\|^2
=c_0^2|\kappa_{jk}|^{-2/3}h^{5/3}
\|\mathscr L_{jk}(\varphi v)\|^2
+O(h^{26/15}).
}
\tag{7}
$$

For a general momentum-dependent symbol, the coordinate and momentum terms in (4) must both be retained. Their action can cancel for a particular envelope; a nonzero first derivative of the symbol alone is insufficient to conclude that (7) has a positive coefficient. The actual BFSS specialization below excludes that cancellation by identifying its momentum derivative as zero and evaluating its spatial Gram.

The same theorem holds with $\varphi v$ replaced by any fixed Schwartz fiber-valued envelope $F$ satisfying $F(y)\in\mathcal D_k$ pointwise. Every $b_{jk}$ then annihilates $F$ as a function, and scalar principal propagation commutes with that constant matrix. The moment and transport arguments below apply without a product factorization of the envelope and polarization.

## Packet estimate

Let $z_k(t)=(q_k(t),p_k(t))$ be the source classical trajectory through $z_*$. Set

$$
u_k(t)=U_k(t,0)\psi_{h,k},\qquad
Q=x-q_k(t),\qquad P=hD-p_k(t),\qquad Z=(Q,P).
\tag{8}
$$

For ordered words in $Z$, the moment argument in [the preceding theorem](quadratic-crossing-wavepacket.md#moment) extends by one degree and gives

$$
M_m(t):=\sum_{\alpha_1,\ldots,\alpha_m}
\|Z_{\alpha_1}\cdots Z_{\alpha_m}u_k(t)\|
\le C_m h^{m/2},\qquad m=1,2,3,
\tag{9}
$$

on a fixed small time interval. To see the additional degree explicitly, apply the operator derivative $\partial_t+(i/h)[H_{k,h},\cdot]$ to a word of length three. The centered principal force is $O(Q)$. Commuting it across a momentum gives $h$ times a bounded Hessian, and one further commutation gives $h^2$ times a bounded third derivative. The resulting principal lower-order terms are bounded by $C(hM_1+h^2M_0)$. Subprincipal terms are bounded by $C(hM_2+h^2M_1+h^3M_0)$. All are $O(h^{3/2})$ or smaller once the degree-one and degree-two estimates are inserted. Gronwall proves (9), forward and backward in time. The initial moments have the required size because $\varphi$ is Schwartz.

### Center

Let $G_k(t,0)$ be the propagator of the scalar principal Hamiltonian, tensored with the fiber identity. Since $B_k^w$ is bounded, Duhamel gives

$$
\|U_k(t,0)-G_k(t,0)I\|\le C|t|.
\tag{10}
$$

Smoothness, the vanishing contact coefficient, and (2) give
$C_{jk}(z_k(t))=tb_{jk}+O(t^2)$. As $b_{jk}v=0$, the scalar principal evolution satisfies $b_{jk}G_k(t,0)\psi_{h,k}=0$. Hence

$$
\boxed{\|C_{jk}(z_k(t))u_k(t)\|\le Ct^2.}
\tag{11}
$$

Internal matrix transport need not preserve $\mathcal D_k$. Its possible rotation costs $O(t)$ in (10), which multiplies the vanishing center coefficient $O(t)$ and gives the stated $O(t^2)$ bound. This estimate precedes any comparison of the source and target phases.

### Linear symbol

For a compact smooth symbol $A$, the Fourier representation by unitary Weyl operators gives the second-order Taylor estimate

$$
\|[A^w-A(z)-dA(z)Z_z]u\|
\le C_A\sum_{\alpha,\beta}\|(Z_z)_\alpha(Z_z)_\beta u\|.
\tag{12}
$$

Indeed, expand $e^{iL}$ through its linear term around the scalar center $\ell$ and use
$\|(e^{iL}-e^{i\ell}-ie^{i\ell}(L-\ell))u\|\le\tfrac12\|(L-\ell)^2u\|$; the second Fourier moment of $A$ is integrable. This argument retains Weyl ordering directly.

Put

$$
L_t=dC_{jk}(z_*)Z_k(t)
=\sum_r(A_rQ_r+E_rP_r),\quad
A_r=\partial_{x_r}C_{jk}(z_*),\quad
E_r=\partial_{\xi_r}C_{jk}(z_*).
\tag{13}
$$

Equations (9), (11), and (12), together with
$dC_{jk}(z_k(t))-dC_{jk}(z_*)=O(t)$, imply

$$
\boxed{
C_{jk}^wu_k(t)
=L_tu_k(t)+O_{L^2}(t^2+\sqrt h\,|t|+h).
}
\tag{14}
$$

In particular $\|C_{jk}^wu_k(t)\|\le C(t^2+\sqrt h)$. This improved first-action estimate is the only packet localization needed for the Dyson remainder.

## Relative propagation

The crucial comparison acts on the centered linear operator itself. It does not replace an unweighted relative propagator by a scalar phase and subsequently apply the coupling to its error.

Write

$$
d(t)=\delta_{jk}(q_k(t)),\quad
\Phi(t)=\int_0^t d(s)\,ds,\quad
F_k=\nabla\lambda_k(x)-\nabla\lambda_k(q_k(t)),\quad
T_L(t)=U_j(0,t)L_tU_k(t,0).
\tag{15}
$$

Exact differentiation, using the common scalar kinetic energy, yields

$$
\begin{aligned}
\left(\partial_t-\frac{i}{h}d(t)\right)T_L(t)
=U_j(0,t)\Bigg[
&\sum_r(A_rP_r-E_r(F_k)_r)\\
&+i(B_j^wL_t-L_tB_k^w)
+\frac{i}{h}(\delta_{jk}(x)-d(t))L_t
\Bigg]U_k(t,0).
\end{aligned}
\tag{16}
$$

The first line applied to $\psi_{h,k}$ is $O(\sqrt h)$ by (9) and the bounded Hessian. The internal matrices need not commute with $A_r,E_r$: boundedness of $B_j^w$ and the identities
$Z_\alpha B_k^w=B_k^wZ_\alpha+[Z_\alpha,B_k^w]$, with commutator $h$ times a bounded symbol derivative, give

$$
\|B_j^wL_tu_k\|+\|L_tB_k^wu_k\|\le C\sqrt h.
\tag{17}
$$

The full gradient equality at contact implies
$\nabla\delta_{jk}(q_k(t))=O(t)$. Taylor expansion of the gap, now acting on the extra linear factor, and (9) give the stronger estimate

$$
\|[\delta_{jk}(x)-d(t)]L_tu_k(t)\|
\le C(|t|M_2+M_3)
\le C(|t|h+h^{3/2}).
\tag{18}
$$

Removing the scalar phase in (16) therefore leaves a derivative bounded by $C(|t|+\sqrt h)$. Integration proves

$$
\boxed{
\|T_L(t)\psi_{h,k}-e^{i\Phi(t)/h}L_0\psi_{h,k}\|
\le C(t^2+\sqrt h\,|t|).
}
\tag{19}
$$

This is an exact diagonal-block transport estimate, including both position and momentum fluctuation operators. In particular, the phase variation across the packet has been controlled. At the cubic layer $t\sim h^{1/3}$, its contribution after integration is $O(h)$; it does not alter the $h^{5/6}$ coefficient in (6). The apparent possibility that a packet phase correction multiplies the larger ray term is removed by (11): the ray term annihilates the scalar-propagated source before relative propagation is compared.

The parallel [transverse quadratic model](transverse-quadratic-model.md) gives an exact metaplectic realization of this mechanism, retaining all coordinate and momentum fluctuations. Its explicit phase-centering calculation produces the same constant-amplitude coefficient and the same $O(h^{9/10})$ error. The present argument applies to the smooth nonquadratic potentials and momentum-dependent subprincipal symbols of (1).

Combining (14) and (19), the off-block first Born integral is

$$
\begin{aligned}
&-i\int_{-\rho}^{\rho}U_j(0,t)C_{jk}^wU_k(t,0)\psi_{h,k}\,dt\\
&\qquad=-i\sqrt h\,R_h[\mathscr L_{jk}(\varphi v)]
\int_{-\rho}^{\rho}e^{i\Phi(t)/h}\,dt
+O(\rho^3+\sqrt h\,\rho^2+h\rho),
\end{aligned}
\tag{20}
$$

because $L_0\psi_{h,k}=\sqrt h\,R_h[\mathscr L_{jk}(\varphi v)]$.

## Integral and remainder

The principal contact assumptions imply

$$
d(t)=\kappa_{jk}t^2+O(t^3),\qquad
\Phi(t)=\kappa_{jk}t^3/3+O(t^4).
\tag{21}
$$

The canonical cubic integral with constant amplitude is

$$
\int_{\mathbb R}e^{i\kappa t^3/(3h)}\,dt
=c_0|\kappa|^{-1/3}h^{1/3},
\qquad c_0=3^{-1/6}\Gamma(1/3).
\tag{22}
$$

It is real and independent of the sign of $\kappa$. Splitting into two half-lines and substituting $u=|\kappa|t^3/(3h)$ reduces it to $\int_0^\infty u^{-2/3}\cos u\,du=\Gamma(1/3)\cos(\pi/6)$. Integration by parts bounds the canonical tails outside $[-\rho,\rho]$ by $Ch/\rho^2$. After multiplication by the fluctuation amplitude $\sqrt h$, this costs $Ch^{3/2}/\rho^2$. Replacing the actual phase by its cubic part in (20) costs at most

$$
C\sqrt h\int_{-\rho}^{\rho}\frac{|t|^4}{h}\,dt
\le C\rho^5/\sqrt h.
\tag{23}
$$

These are coefficient-extraction estimates for the canonical integral; they make no assertion about physical evolution outside the shrinking interval.

For the interaction generator $K_h(t)=-iD_h(0,t)C^wD_h(t,0)$, one has $\|K_h(t)\|\le C$. Summing (14) over all targets and using (3) gives

$$
\|K_h(t)\psi_{h,k}\|\le C(t^2+\sqrt h).
\tag{24}
$$

If $V_h$ denotes its exact propagator, reverse Duhamel gives

$$
V_h(\rho,-\rho)\psi_{h,k}-\psi_{h,k}
-\int_{-\rho}^{\rho}K_h(t)\psi_{h,k}\,dt
=\int_{-\rho}^{\rho}[V_h(\rho,t)-I]K_h(t)\psi_{h,k}\,dt.
\tag{25}
$$

The global bound and unitarity imply $\|V_h(\rho,t)-I\|\le C\rho$. Therefore

$$
\|\text{Dyson remainder}\|
\le C(\rho^4+\sqrt h\,\rho^2).
\tag{26}
$$

In particular, the source-block correction has this size, since $C_{kk}=0$ makes its first Born term zero. The complete error in (6) is

$$
C\left(
\rho^3+\sqrt h\,\rho^2+h\rho+
\frac{\rho^5}{\sqrt h}+\frac{h^{3/2}}{\rho^2}+\rho^4
\right).
\tag{27}
$$

At $\rho=h^{3/10}$, these powers are respectively $9/10$, $11/10$, $13/10$, $1$, $9/10$, and $6/5$. This proves (6). More generally, every $\rho=h^\alpha$ with $5/18<\alpha<1/3$ makes (27) $o(h^{5/6})$; the displayed choice balances the first and canonical-tail errors. No higher central-ray stationary-phase coefficient or cancellation of an $O(t^2)$ amplitude is needed.

## Decorated BFSS coefficient

For the three quadratic graph occupations at a regular collinear SU(3) contact, let $k=T$ be the full decorated triangle block and $D,P$ the double-short-pair and long-pair blocks. Write the two short lengths as $a,b>0$, $s=a+b$, and define

$$
\lambda=\frac{s^3}{2a^3b^3},\qquad
\chi=1+\frac{a^2+b^2}{s^2}.
\tag{28}
$$

The invariant transverse bend is
$z=\delta c_2-(b/s)\delta c_1-(a/s)\delta c_3$.
An orthonormal normal coordinate in the center-of-mass-free trace metric is $q=z/\sqrt\chi$. Choose its eight axes $\eta_\mu$, and let the nonzero normal ray velocity point along a unit vector $\eta_0$.

The [actual transverse crossing observation](transverse-crossing-observation.md#physical-coordinate) establishes three facts about the full resolved order-$h$ interoccupation symbol:

* It vanishes on the collinearity manifold for every slow momentum, so $\partial_\xi C_{jT}(z_*)=0$.
* Its tangential spatial derivatives vanish in compatible covariant frames.
* Its normal derivatives are $\partial_{q_\mu}C_{jT}(z_*)=\sqrt\chi\,L_{j,\eta_\mu}$, where $L$ is the actual decorated splitting derivative.

Since $b_{jT}=\sqrt\chi\,|\dot q(0)|L_{j,\eta_0}$, condition (3) is precisely the full decorated cancellation space
$\mathcal D_{\eta_0}=\ker L_{\eta_0}$, with all Cartan entanglement retained. On this space the same note proves

$$
\begin{aligned}
P_{\mathcal D_{\eta_0}}L_{D,\eta_\mu}^*L_{D,\eta_\nu}P_{\mathcal D_{\eta_0}}
&=\lambda(\delta_{\mu\nu}-\eta_{0,\mu}\eta_{0,\nu})P_{\mathcal D_{\eta_0}},\\
L_{P,\eta_\mu}P_{\mathcal D_{\eta_0}}&=0.
\end{aligned}
\tag{29}
$$

For the envelope's normal-coordinate second moment, define

$$
M_{\mu\nu}=\int_{\mathbb R^d}y_\mu y_\nu|\varphi(y)|^2\,dy,
\qquad \mu,\nu=1,\ldots,8.
\tag{30}
$$

This is a covariance when the corresponding first moment is zero. Equations (4) and (29) give, for every unit $v\in\mathcal D_{\eta_0}$,

$$
\boxed{
\|\mathscr L_{DT}(\varphi v)\|^2
=\chi\lambda\,[\operatorname{Tr}M-\eta_0^TM\eta_0],
\qquad
\mathscr L_{PT}(\varphi v)=0.
}
\tag{31}
$$

Thus the full double-short-pair output probability is

$$
\boxed{
\mathsf P_{T\to D}(h)
=c_0^2|\kappa_{DT}|^{-2/3}\chi\lambda
[\operatorname{Tr}M-\eta_0^TM\eta_0]h^{5/3}
+O(h^{26/15}).
}
\tag{32}
$$

Its leading coefficient is uniform over the entire unit sphere of the fixed-ray cancellation space. Any nonzero normal spread perpendicular to $\eta_0$ makes it positive. A fixed normalized Schwartz envelope on the full slow configuration space necessarily has such spread: a zero perpendicular second moment would force its support into a positive-codimension linear subspace, which has zero Lebesgue measure. No lower bound uniform over all possible envelopes is asserted.

For a fixed normalized Schwartz envelope $F$ with values in $\mathcal D_{\eta_0}$, the pointwise form of (29) gives the corresponding coefficient directly:
$\|\mathscr L_{DT}F\|^2=\chi\lambda\int |(I-\eta_0\eta_0^T)y_{\rm normal}|^2\|F(y)\|^2\,dy$.
It is positive for every such nonzero $F$, including spatially varying source polarizations. Thus the positivity does not depend on separating the slow envelope from the cancellation-space vector.

For the standard isotropic envelope $\varphi(y)=\pi^{-d/4}e^{-|y|^2/2}$, $M=I_8/2$, so the geometric factor in (32) is $7\chi\lambda/2$. At unit short lengths $a=b=1$, $\lambda=4$ and $\chi=3/2$, giving

$$
\mathsf P_{T\to D}(h)
=21c_0^2|\kappa_{DT}|^{-2/3}h^{5/3}
+O(h^{26/15}).
\tag{33}
$$

The normal-coordinate gap is
$\lambda_D-\lambda_T=[(a^2+ab+b^2)/(abs)]|q|^2+O(|q|^4)$,
so $\kappa_{DT}=[(a^2+ab+b^2)/(abs)]|\dot q(0)|^2$.
The long-pair output has no $h^{5/6}$ amplitude on this space; the theorem bounds its amplitude by $O(h^{9/10})$, and hence its probability by $O(h^{9/5})$. It does not identify its next nonzero coefficient.

## Physical realization

The local PDE, frame, and physical comparisons already proved in [the preceding theorem](quadratic-crossing-wavepacket.md#local-realization) remain sufficiently accurate for (6). Higher ordered moments give arbitrarily small fixed-cutoff tails. The uniformly gapped normal form contributes $O(h)$ endpoint errors and $O(h\rho)$ evolution errors. Additional resonant simple blocks at the equal-length Euler event remain separated by the exact occupation-support rule, without division by their vanishing gaps.

There is one additional derivative identification to record. After the leading exact oscillator, half-density, and Clifford identification, a near-identity physical frame change alters the interblock symbol by

$$
C'_{jk}-C_{jk}=\delta_{jk}S_{jk}
\tag{34}
$$

through the relevant order. Both $\delta_{jk}$ and its full phase-space differential vanish at contact. Therefore $dC'_{jk}(z_*)=dC_{jk}(z_*)$: the complete derivative in (4), including its momentum component, has the same invariance as the ray derivative. The leading rootwise connection cannot connect triangle and pair occupations, because it changes occupation by zero or two on one root, whereas these transitions change all three roots by one. Derivatives of a compatible polarization frame multiply an already vanishing interoccupation coefficient. Thus the actual derivative used in (29) is the derivative entering (6).

The [subprincipal comparison](regular-band-subprincipal.md#propagator), [filtered dressing theorem](regular-band-dressed-dynamics.md#result), fixed-window energy filtering, and [full-space interior propagation theorem](regular-tube-interior-propagation.md#result) all contribute $O(h)$ or smaller to the prepared-packet comparison. Their endpoint frames and the finite-band physical embedding therefore preserve the $O(h^{9/10})$ transition law. Explicitly, let $I_h$ be the intrinsic physical band embedding, $\mathcal E$ zero extension, and use fixed interior cutoffs on the following model input and output:

$$
\begin{aligned}
f_{{\rm in},h}&=U_k(-\rho,0)R_h(\varphi v),\\
f_{{\rm out},h}&=U_k(\rho,0)R_h(\varphi v)
-ic_0h^{5/6}\sum_{j\ne k}|\kappa_{jk}|^{-1/3}
U_j(\rho,0)R_h[\mathscr L_{jk}(\varphi v)].
\end{aligned}
\tag{35}
$$

Then, in the same physical root frame and local resonant-cluster identification,

$$
\boxed{
e^{-2i\rho\mathbb H_h/h}\mathcal E I_hf_{{\rm in},h}
=\mathcal E I_hf_{{\rm out},h}+O_{\mathcal H_{\rm phys}}(h^{9/10}).
}
\tag{36}
$$

The projected outgoing occupation norm consequently has the coefficient (32). With the normalized high-energy parameter $h=E^{-3/2}$, the newly observed amplitude has size $E^{-5/4}$ and its probability has size $E^{-5/2}$.

## Scope

The transverse packet fluctuation removes the full fixed-ray cancellation for this prepared packet family, even though the leading $h^{2/3}$ ray transition vanishes on its polarization. The result retains all Clifford and Cartan multiplicities and makes no assumption that internal diagonal transport preserves the cancellation space.

It does not show that an arbitrary positive-energy stationary state contains such a prepared packet, that the output avoids return and destructive interference, or that it enters an open radiation channel. It also imposes no prescribed fixed ordinary Spin(9) representation. Those global and representation constraints remain separate from the local positive coefficient (32).

The subsequent [angular projection calculation](angular-projected-crossing-packet.md) gives a concrete reason for that last restriction: a coherent Spin(8) stabilizer average annihilates this leading double-pair coefficient for an explicit covariant family. Its projection norm tends to zero, so the present remainder cannot be divided by that norm to infer a normalized projected-packet law. The [zero-angular geometry](zero-angular-crossing-geometry.md) separately proves that fixed ordinary type forces the compact regular principal measure onto zero-angular-momentum planar rays.
