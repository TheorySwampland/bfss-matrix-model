# Quadratic crossing wavepacket

Date: 2026-10-14. Status: a proved shrinking-interval transition theorem for a localized finite-band matrix Schrödinger PDE. It derives the packet estimates required by [quadratic crossing transport](quadratic-band-crossing-transport.md), rather than assuming a transport ODE. It retains exact diagonal-block propagation, including internal matrix transport and momentum-dependent subprincipal terms. The research [entry](../ENTRY.md) was reread in full. No claim about radiation injectivity or positive point spectrum follows.

## Result

Let the finitely many principal occupation blocks have Hamiltonians

$$
H_{j,h}=\left[-\frac{h^2}{2}\Delta+\lambda_j(x)\right]I_{d_j}
+hB_j^w,
\qquad
H_h=\bigoplus_jH_{j,h}+hC^w,
\qquad C_{jj}=0.
\tag{1}
$$

The superscript $w$ denotes semiclassical Weyl quantization. The matrix symbols $B_j$ and $C$ are smooth, Hermitian as a whole, and localized to a fixed compact phase-space region. This permits the momentum dependence of the resolved BFSS subprincipal coefficient. The local-to-unlocalized interpretation is justified below. The potentials have smooth extensions with bounded derivatives of order at least two, and the extended operators are self-adjoint.

Fix a contact phase point $z_*=(x_*,\xi_*)$ such that, for all distinct retained blocks,

$$
\begin{aligned}
\lambda_j(x_*)&=\lambda_k(x_*),&
\nabla\lambda_j(x_*)&=\nabla\lambda_k(x_*),\\
C_{jk}(z_*)&=0,&
\kappa_{jk}&=\tfrac12\xi_*^T
\nabla^2(\lambda_j-\lambda_k)(x_*)\xi_*\ne0.
\end{aligned}
\tag{2}
$$

Persistent equal-energy multiplicities are included inside the blocks. Condition (2) requires equality of the **full spatial gradients**; quadratic contact only along one selected ray would not suffice.

Let $z_k(t)=(q_k(t),p_k(t))$ be the classical trajectory of $|\xi|^2/2+\lambda_k(x)$ through $z_*$ at time zero. All these Hamilton vector fields agree at zero. Consequently the matrices

$$
b_{jk}=\left.\frac d{dt}C_{jk}(z_k(t))\right|_{t=0}
\tag{3}
$$

have $b_{kj}=b_{jk}^*$. Define

$$
\mathcal B_{jk}
=3^{1/6}\Gamma(2/3)
\operatorname{sgn}(\kappa_{jk})|\kappa_{jk}|^{-2/3}b_{jk},
\qquad \mathcal B_{jj}=0.
\tag{4}
$$

Then $\mathcal B^*=-\mathcal B$.

Choose a normalized Schwartz envelope $\varphi\in\mathcal S(\mathbb R^d)$ and its contact packet

$$
\varphi_h(x)=h^{-d/4}
e^{i\xi_*\cdot(x-x_*)/h}
\varphi\!\left(\frac{x-x_*}{\sqrt h}\right).
\tag{5}
$$

Write $\Phi_h a=\varphi_h\otimes a$ for the isometric embedding of the finite-dimensional direct-sum polarization space. Let $U_j(t,s)$ be the exact propagator of $H_{j,h}$, put $D_h(t,s)=\bigoplus_jU_j(t,s)$, and let $U_h(t,s)$ be the exact propagator of (1). With

$$
\rho=h^{3/10},\qquad
S_h=D_h(0,\rho)U_h(\rho,-\rho)D_h(-\rho,0),
\tag{6}
$$

the theorem is the operator norm statement

$$
\boxed{
\left\|S_h\Phi_h-\Phi_h(I+h^{2/3}\mathcal B)\right\|
\le C h^{7/10}.
}
\tag{7}
$$

The norm is from the finite polarization space into the full packet Hilbert space. In particular, for a unit input polarization $a$ in block $k$,

$$
\begin{aligned}
P_jU_h(\rho,-\rho)U_k(-\rho,0)(\varphi_h a)
&=h^{2/3}U_j(\rho,0)(\varphi_h\mathcal B_{jk}a)
+O_{L^2}(h^{7/10}),\qquad j\ne k,\\
\|P_jU_h(\rho,-\rho)U_k(-\rho,0)(\varphi_h a)\|^2
&=h^{4/3}\|\mathcal B_{jk}a\|^2+o(h^{4/3}).
\end{aligned}
\tag{8}
$$

These are transitions between exact block-propagated packets. There is no replacement of the incoming or outgoing packet by a free Gaussian at the interval endpoint. Large diagonal phase and shape errors are thereby excluded from the claimed transition error.

## Packet estimate

The proof uses elementary commutators and unitarity. It does not require a global Gaussian approximation of the propagator.

### Moment

For a solution $u_k(t)=U_k(t,0)(\varphi_h a)$, introduce centered operators

$$
Q=x-q_k(t),\qquad P=hD-p_k(t),\qquad Z=(Q,P),
\qquad
M_m(t)=\sum_{\alpha_1,\ldots,\alpha_m}
\|Z_{\alpha_1}\cdots Z_{\alpha_m}u_k(t)\|.
\tag{9}
$$

The sum is over ordered words. On a Schwartz core, the operator derivative $\mathcal D A=\partial_tA+(i/h)[H_{k,h},A]$ satisfies

$$
\begin{aligned}
\mathcal DQ&=P+h(\partial_\xi B_k)^w,\\
\mathcal DP&=-F_k-h(\partial_xB_k)^w,\\
F_k(x,t)&=\nabla\lambda_k(x)-\nabla\lambda_k(q_k(t)).
\end{aligned}
\tag{10}
$$

Bounded Hessian gives $|F_k|\le C|Q|$. Duhamel applied to $Z_\alpha u_k$ therefore yields

$$
M_1(t)\le M_1(0)+C\int_0^{|t|}(M_1+hM_0)\,ds.
\tag{11}
$$

For degree two, apply the Leibniz rule to $\mathcal D(Z_\alpha Z_\beta)$. Commuting a momentum past $F_k$ produces exactly

$$
[P_\ell,(F_k)_m]=-ih\,\partial_{\ell m}\lambda_k(x),
\tag{12}
$$

which costs $ChM_0$. Commuting $Z$ through a derivative of $B_k^w$ costs $h$ times another bounded symbol derivative. Thus

$$
M_2(t)\le M_2(0)+C\int_0^{|t|}
\left(M_2+hM_0+hM_1+h^2M_0\right)ds.
\tag{13}
$$

The same argument works backward in time. The initial packet has $M_1(0)=O(\sqrt h)$ and $M_2(0)=O(h)$, so Gronwall proves

$$
\boxed{M_1(t)\le C\sqrt h,\qquad M_2(t)\le Ch}
\tag{14}
$$

on any fixed sufficiently small time interval. These are exact propagated moment bounds. At these two degrees the potential estimate needs only bounded Hessian; higher derivatives are used for the higher-order localization statement below. Core calculations extend to the stated solutions by regularization and closure.

### Symbol evaluation

For a smooth compact phase-space symbol $A$, its Fourier representation as a superposition of the unitary Weyl operators $e^{i(\eta\cdot x+\zeta\cdot hD)}$ gives directly

$$
\|[A^w-A(z)]u\|
\le C_A\sum_\ell\|(Z_z)_\ell u\|,
\qquad Z_z=(x-q,hD-p).
\tag{15}
$$

Indeed, for the self-adjoint affine operator $L=\eta\cdot x+\zeta\cdot hD$ and scalar $\ell=\eta\cdot q+\zeta\cdot p$,

$$
\|(e^{iL}-e^{i\ell})u\|\le\|(L-\ell)u\|.
$$

Integrate this inequality against the Fourier transform of $A$, whose first weighted $L^1$ moment is finite. The same representation bounds $\|A^w\|$ by its Fourier $L^1$ norm, so no unproved operator norm of the localized symbols is being assumed.

Combining (14) and (15) gives, uniformly in input polarization,

$$
\|[C_{jk}^w-C_{jk}(z_k(t))]U_k(t,0)\Phi_{h,k}\|
\le C\sqrt h,
\tag{16}
$$

where $\Phi_{h,k}$ is the block-$k$ component of $\Phi_h$. Since $C_{jk}(z_*)=0$, the center value is $O(|t|)$, and hence

$$
\|C_{jk}^wU_k(t,0)\Phi_{h,k}\|
\le C(|t|+\sqrt h).
\tag{17}
$$

### Gap evaluation

Put $\delta_{jk}=\lambda_j-\lambda_k$. The full gradient condition in (2) and $q_k(t)-x_*=O(t)$ imply

$$
|\nabla\delta_{jk}(q_k(t))|\le C|t|.
$$

Taylor expansion in $Q$, followed by (14), therefore gives

$$
\boxed{
\|[\delta_{jk}(x)-\delta_{jk}(q_k(t))]
U_k(t,0)\Phi_{h,k}\|
\le C(|t|\sqrt h+h).
}
\tag{18}
$$

If only the directional derivative of the gap vanished at the contact, its transverse linear variation on a packet could instead be $O(\sqrt h)$. After division by $h$, that would invalidate the improvement in (18). This is why a scalar contact along a curve is insufficient as a PDE hypothesis.

## First Born reduction

### Relative propagation

Fix a constant matrix $A:\mathbb C^{d_k}\to\mathbb C^{d_j}$ and define

$$
T_A(t)=U_j(0,t)AU_k(t,0),\qquad
d_{jk,k}(t)=\delta_{jk}(q_k(t)),\qquad
\Phi_{jk,k}(t)=\int_0^t d_{jk,k}(s)\,ds.
\tag{19}
$$

The common scalar kinetic operator commutes through $A$. Exact differentiation yields

$$
\partial_tT_A
=\frac ih U_j(0,t)
\left[\delta_{jk}(x)A+h(B_j^wA-AB_k^w)\right]
U_k(t,0).
\tag{20}
$$

Subtract $(i/h)d_{jk,k}(t)T_A$, integrate with the scalar phase, and use (18). The $B_j,B_k$ terms have bounded norm and remain in the exact propagators. One obtains

$$
\boxed{
\|T_A(t)\Phi_{h,k}
-e^{i\Phi_{jk,k}(t)/h}\Phi_{h,j}A\|
\le C\|A\|\left(\frac{t^2}{\sqrt h}+|t|\right).
}
\tag{21}
$$

This comparison alone is much less accurate than $h^{2/3}$ at $t=\rho$. It will only be used after multiplication by a vanishing coupling.

### Coupling order

Set $A(t)=C_{jk}(z_k(t))$. First freeze the coupling on the **exact** block-$k$ packet using (16). Only then apply (21), treating $A(t)$ as constant while performing the intermediate integration in (20). Since $\|A(t)\|\le C|t|$,

$$
\begin{aligned}
&\bigl\|U_j(0,t)C_{jk}^wU_k(t,0)\Phi_{h,k}
-e^{i\Phi_{jk,k}(t)/h}\Phi_{h,j}A(t)\bigr\|\\
&\hspace{25mm}\le
C\left(\sqrt h+\frac{|t|^3}{\sqrt h}+t^2\right).
\end{aligned}
\tag{22}
$$

Integrating on $[-\rho,\rho]$ costs

$$
C\left(\rho\sqrt h+\frac{\rho^4}{\sqrt h}+\rho^3\right).
\tag{23}
$$

Applying $C_{jk}^w$ directly to an unweighted relative-propagation error would lose the factor $|t|$ in (22) and would not prove the desired result.

Internal matrix transport is retained exactly by the definition of $U_j$. If an explicit center transport is preferred, let $W_j'=-iB_j(z_j(t))W_j$, $W_j(0)=I$. Replacing $A(t)$ in the comparison integral by $W_j(t)^*A(t)W_k(t)$ changes it by at most $C\rho^3$, since $W_j-I=O(t)$ and $A(t)=O(t)$. Its derivative at zero is still $b_{jk}$. Thus bounded noncommuting internal transport has not been required to vanish or become scalar.

### Dyson remainder

In the exact diagonal interaction frame the generator is

$$
K_h(t)=-iD_h(0,t)C^wD_h(t,0),\qquad
\|K_h(t)\|\le C.
\tag{24}
$$

Equation (17), summed over the finitely many blocks, proves

$$
\int_{-\rho}^{\rho}\|K_h(t)\Phi_h\|\,dt
\le C(\rho^2+\rho\sqrt h).
\tag{25}
$$

Let $V_h(t,s)$ be the propagator of $K_h$. The reverse Duhamel identity is

$$
\begin{aligned}
&V_h(\rho,-\rho)\Phi_h-\Phi_h
-\int_{-\rho}^{\rho}K_h(s)\Phi_h\,ds\\
&\quad=\int_{-\rho}^{\rho}
[V_h(\rho,s)-I]K_h(s)\Phi_h\,ds.
\end{aligned}
\tag{26}
$$

Unitarity and the global bound in (24) give $\|V_h(\rho,s)-I\|\le C\rho$. Hence

$$
\boxed{\|\text{Dyson remainder}\|
\le C(\rho^3+\rho^2\sqrt h).}
\tag{27}
$$

Only the first outgoing coupling needs the packet estimate. A sharper $O(\rho^4)$ remainder is unnecessary. Conversely, a nonvanishing constant entry into any other unremoved block would invalidate (25); it cannot be ignored because the selected target entry vanishes.

## Cubic phase

Classical smoothness and (2) give

$$
d_{jk,k}(t)=\kappa_{jk}t^2+O(t^3),\qquad
\Phi_{jk,k}(t)=\kappa_{jk}t^3/3+O(t^4),\qquad
A(t)=b_{jk}t+O(t^2).
\tag{28}
$$

Replacing the amplitude by $b_{jk}t$ costs $C\rho^3$. Replacing the phase by its cubic part costs, using $|e^{ia}-e^{ib}|\le|a-b|$,

$$
C\int_{-\rho}^{\rho}\frac{|t|^5}{h}\,dt
\le C\rho^6/h.
\tag{29}
$$

The elementary cubic integral already derived in the [transport note](quadratic-band-crossing-transport.md#oscillatory-integral) is

$$
\int_{\mathbb R}t\,e^{i\kappa t^3/(3h)}\,dt
=i\,3^{1/6}\Gamma(2/3)
\operatorname{sgn}(\kappa)|\kappa|^{-2/3}h^{2/3}.
\tag{30}
$$

Integration by parts on each tail, with $t/(\kappa t^2)=1/(\kappa t)$, shows that restricting (30) to $[-\rho,\rho]$ changes it by $O(h/\rho)$. This is a tail of the **canonical integral used to extract the coefficient**. It is not a claim that physical PDE evolution outside this interval has already been controlled.

Combining (23), (27), (29), and this tail bound gives

$$
\left\|S_h\Phi_h-\Phi_h(I+h^{2/3}\mathcal B)\right\|
\le C\left(
\rho\sqrt h+\rho^3+\frac{\rho^4}{\sqrt h}
+\frac{\rho^6}{h}+\frac h\rho
\right).
\tag{31}
$$

At $\rho=h^{3/10}$ the five exponents are respectively $4/5$, $9/10$, $7/10$, $4/5$, and $7/10$. This proves (7). More generally, $\rho=h^\alpha$ gives an error $o(h^{2/3})$ whenever $7/24<\alpha<1/3$. The choice $3/10$ balances the two weakest elementary estimates, $\rho^4/\sqrt h$ and $h/\rho$; no optimality claim about the physical remainder is intended.

## Local realization

### Higher moment

The symbol localization in (1) can be imposed without changing the local matrix PDE transition. Here is the needed localization argument, rather than an assumption that a packet remains localized.

Choose one reference trajectory $z_0(t)$ through $z_*$ and center all words $Z$ on it. The classical trajectories of the retained quadratic blocks satisfy

$$
|p_j(t)-p_0(t)|\le Ct^2,\qquad
|q_j(t)-q_0(t)|\le C|t|^3.
\tag{32}
$$

This follows by integrating their force difference: $\nabla(\lambda_j-\lambda_0)(q_0(t))=O(|t|)$, with a Lipschitz term for the trajectory difference. Since $\rho^2\le\sqrt h$, shifting each block's initial ordered moments at $-\rho$ to the common center preserves their $O(h^{m/2})$ bounds for every fixed $m$.

For the **full coupled quadratic-cluster evolution**, the commutator argument for an ordered word of length $m$ has the following additional terms. A principal force evaluated at the common center differs from the reference force by $O(|t|)$, contributing $C_m|t|M_{m-1}$. Commuting a smooth principal coefficient through $r$ moment factors gives $h^rM_{m-1-r}$, $r\ge1$. The subprincipal matrix and its derivatives contribute $h^{r+1}M_{m-1-r}$, $r\ge0$. All coefficients are bounded for each fixed word length.

After setting $Y_m=h^{-m/2}M_m$, these estimates have uniformly bounded lower-order coefficients, apart from

$$
C_m\frac{|t|}{\sqrt h}Y_{m-1}.
$$

Its integral on the full interval is $O(\rho^2/\sqrt h)=O(h^{1/10})$. Induction on $m$ and Gronwall therefore prove

$$
\boxed{
\sup_{|t|\le\rho}M_m(t)\le C_mh^{m/2}
\quad\text{for every fixed }m.
}
\tag{33}
$$

This is a bound for the coupled quadratic system, not just for its diagonal reference. Smoothness of the local coefficients supplies the finitely many derivatives needed at each selected $m$.

### Cutoff

Take fixed position and momentum cutoffs equal to one on a neighborhood of all $z_0(t)$ in the shrinking interval. Position-tail norms are bounded by $C_m\|(x-q_0)^m u\|$; momentum-tail norms are bounded by the corresponding Fourier estimate using $(hD-p_0)^m$. Inserting one or two additional derivative factors is controlled by higher ordered moments. Equation (33) therefore gives an arbitrarily high power of $h$ for these tails and for the differential-operator errors supported there.

In particular, a fixed position cutoff can make the incoming packet $D_h(-\rho,0)\Phi_h a$ compactly supported inside the slow base with an arbitrarily small power-law error. The same is true of each outgoing reference packet. Thus these references also define actual interior seeds and output vectors for a tubular construction.

One can realize the localized subprincipal matrices by sandwiching the original finite-order differential operators between such cutoffs. Their Weyl symbols agree with the original symbols on a smaller fixed neighborhood through order $h^0$; ordering corrections are $O(h)$ inside the subprincipal operator and hence $O(h^2)$ in the Hamiltonian. A direct Fourier-product calculation justifies this order: the product of two Weyl exponentials acquires the factor $e^{-ih\sigma/2}$, whose difference from one is bounded by $h|\sigma|/2$; weighted Fourier $L^1$ bounds give the corresponding operator estimate.

Extend the potentials smoothly outside the same neighborhood and compare the two PDEs by Duhamel, placing their difference on the localized solution. The tail estimates control that difference in $L^2$, with any prescribed power of $h$; division by $h$ in Duhamel still leaves an arbitrarily high power after choosing enough moments. The explicit $O(h^2)$ ordering remainder contributes only $O(h\rho)$ on this interval. Thus the theorem applies to the original finite-band differential operator in an interior regular coordinate neighborhood, with its momentum-dependent subprincipal coefficient.

This argument uses only fixed local cutoffs. It does not impose a sharp $h$-dependent momentum cutoff or differentiate a discontinuous spectral projection.

## External block

The quadratic cluster must first be separated from nonresonant occupations. Otherwise constant subprincipal couplings into a gapped block would spoil (25), even though their actual transition is smaller after oscillatory elimination.

Let $R$ be the full principal eigenspace at the contact energy, including every coincident graph occupation and decoration. On a sufficiently small fixed neighborhood, its principal gaps to the remaining finite-band blocks satisfy $|\lambda_j-\lambda_\ell|\ge g>0$. Localize phase space as above and write $V$ for the complete subprincipal matrix before separating $R$. Define the anti-Hermitian off-block symbol

$$
S_{j\ell}=-\frac{V_{j\ell}}{\lambda_j-\lambda_\ell},
\qquad j\in R,\ \ell\notin R,
\qquad S_{\ell j}=-S_{j\ell}^*,
\tag{34}
$$

with zero diagonal blocks. It has bounded smooth coefficients. The exact unitary $T_h=e^{hS^w}$ has $\|T_h-I\|=O(h)$. Conjugating by it gives

$$
T_h^*H_hT_h
=H_h+h[H_{0,h},S^w]+O(h^2).
\tag{35}
$$

The principal algebraic commutator is $(\lambda_j-\lambda_\ell)S_{j\ell}$, which cancels the unwanted order-$h$ entry. The common kinetic commutator is $h$ times a bounded localized semiclassical operator, so it contributes only $O(h^2)$ in (35). The Weyl product remainder has the same order by the Fourier-product estimate above. Higher conjugation terms also start at $h^2$; the localized commutators are bounded and preserve the common operator domain.

Consequently the entire resonant cluster separates from the other finite-band levels through order $h$, with an $O(h^2)$ localized generator remainder. Duhamel costs $O(h\rho)$ on the present interval, and the endpoint change of frame costs $O(h)$. Both are $o(h^{2/3})$. The internal order-$h$ matrix on $R$ is unchanged by this off-block conjugation. This is a local separation from a uniformly gapped complement, not a scalar diagonalization inside the resonant cluster.

Extra blocks **inside** $R$ can have simple rather than quadratic gaps. The proof of (18) does not apply to them, since their principal gradients differ. They must either have their coupling to the quadratic cluster vanish identically at order $h$, or be controlled by a separate simple-crossing packet theorem. A curve-level ODE deletion estimate cannot supply that missing PDE statement.

## Frame identification

The coefficient computed in a fixed-axis spectral slice must be identified with the coefficient of the intrinsic band PDE. The following finite-occupation statement provides that identification at quadratic contact.

First make the exact leading linear normal-coordinate, half-density, and Clifford identification $U_0(b)$ between the two physical oscillator frames. The same regular-slice inverse-function argument as in the [nonlinear overlap calculation](su3-overlap-transition.md#nonlinear-physical-transition) gives, in the scaled variables,

$$
t'=t+hF_2(b,t)+O(h^2\langle t\rangle^3),\qquad
b'=b+h^2G_2(b,t)+O(h^3\langle t\rangle^3),
\tag{36}
$$

with the corresponding derivative bounds on a compact regular chart. The leading fast-coordinate corrections have bounded polynomial degree, and the residual density and Clifford factors have smooth order-$h$ polynomial coefficients. This applies equally to transition from the fixed-axis slice to the intrinsic normal slice, because both have the same commuting base and their fast tangent spaces have already been identified by $U_0$.

Taylor expansion of the exact physical coordinate unitary then gives

$$
U_h=I+hS_h+O(h^2)
\tag{37}
$$

on a fixed finite occupation band and bounded slow phase-space region. A term $h^2G_2\partial_b$ in the coordinate change is order $h$ here because $hD_b=O(1)$; it is retained in the symbol of $S_h$. The fast displacement contributes $F_2\partial_t$, and density and Clifford derivatives supply the remaining terms. Their polynomial oscillator moments are bounded at fixed occupation. Second-order Taylor terms are controlled using finitely many additional moments and the slow semiclassical $H_h^2$ graph.

Equation (37) is **not** a norm expansion on the full unbounded slow/fast Hilbert space. The first generator can change occupation by a fixed amount. One may enlarge the fixed occupation cutoff to include its image, or retain its discarded order-$h$ endpoint component in the error. The exact coordinate map is unitary; after the leading identification its first coefficient is anti-Hermitian on the physical core. Compression and Gram normalization therefore give the same anti-Hermitian first coefficient in any enlarged fixed-band comparison. These operations affect the present packet law by at most $O(h)$.

On this domain, conjugating the complete operator $H_{0,h}+hV_h+O(h^2)$ by (37) changes its order-$h$ inter-block symbol by

$$
V'_{jk}-V_{jk}=(\lambda_j-\lambda_k)S_{jk},
\tag{38}
$$

up to the sign corresponding to the chosen direction of the unitary. The common scalar kinetic operator contributes only at the next order: its commutator with a smooth bounded-phase-space $S_h$ is $O(h)$, multiplied by the extra $h$ in (37). Weyl ordering has that same next-order size. Equation (38) is understood for the retained matrix elements, and is unaffected by allowing the generator to visit the enlarged fixed band.

At the contact in (2), $\delta_{jk}=0$ and $d\delta_{jk}=0$. Hence

$$
V'_{jk}(z_*)=V_{jk}(z_*),\qquad
\left.X_{p_k}V'_{jk}\right|_{z_*}
=\left.X_{p_k}V_{jk}\right|_{z_*}.
\tag{39}
$$

Thus the vanishing value and the first ray derivative used in (3) are invariant under the nonlinear near-identity part of the slice change.

The leading $U_0$ acts rootwise on the oscillator and Clifford factors. Its connection has only zero or two-unit changes on one root. It therefore cannot add a triangle-to-long-pair or triangle-to-double-short-pair entry, each of which changes all three root occupations by one. At the contact a constant polarization-frame change simply conjugates the selected derivative matrix. Derivatives of that frame multiplying an already vanishing entry do not alter this conclusion. This identifies the explicit selected coefficient with the coefficient in (7), without claiming that every subprincipal matrix entry is independently invariant under an arbitrary frame change.

## BFSS use

For SU(3), the [resolved triangle-pair calculation](triangle-pair-transition.md) supplies a full collinear cross-occupation vanishing rule and a nonzero derivative for selected polarizations. The three quadratic principal graphs are

$$
2r_{\rm long},\qquad
r_{\rm short,1}+r_{\rm short,2}+r_{\rm long},\qquad
2r_{\rm short,1}+2r_{\rm short,2}.
\tag{40}
$$

Their differences are integer multiples of the smooth triangle deficit. At a regular collinear configuration this deficit and its full spatial gradient vanish. A transverse bend velocity gives the nonzero quadratic coefficients in (2). All bosonic, fermionic, and Cartan-Clifford decorations must remain in the corresponding blocks.

At the equal-length Euler event the additional resonant single-short-root four-quantum blocks have simple gaps. They are not included under hypothesis (2). The [complete occupation-support calculation](simple-crossing-wavepacket.md#occupation-support), equations (27)–(29), supplies the needed stronger BFSS fact: their order-$h$ coupling to the three quadratic occupations is identically zero on the regular neighborhood, with every Clifford decoration retained. The possible root-number changes are only $0$, $\pm2$ on one root, or $\pm1$ on each of the three roots; none connects an exceptional single-short-root occupation to (40). Therefore the whole event cluster is retained when applying (34), and its quadratic subspace then separates through order $h$. The remaining $O(h^2)$ operator term costs $O(h\rho)$ here. These extra resonant blocks are never eliminated by dividing by their vanishing principal gap. The same note also proves a separate $O(h^{4/5})$ simple-crossing packet estimate when that stronger support rule is unavailable.

The [subprincipal comparison](regular-band-subprincipal.md#propagator) and the [filtered dressing theorem](regular-band-dressed-dynamics.md#result) have $O(h)$ errors on fixed energy windows below the actual complementary gap. These errors are smaller than the $h^{2/3}$ amplitude and the $h^{7/10}$ error in (7). After the complete local resonant-cluster identification, they therefore preserve this packet law for the corresponding **tubular Dirichlet** physical evolution.

The relevant fixed energy filters can be inserted without a leading-order change. For a contact packet, the local quadratic cluster has all principal energies equal to $e_*=|\xi_*|^2/2+\lambda_j(x_*)$. A smooth filter equal to one near $e_*$ removes an arbitrarily high power of $h$ from the isolated cluster packet: powers of the local generator minus $e_*$ are estimated by the ordered moments, with $\rho^2\le\sqrt h$. For the unreduced full finite band, constant order-$h$ couplings to nonresonant blocks generally limit this conclusion to $O(h)$; the second residual already gives that sufficient bound. Explicitly, for the compactly cut incoming packet $f_{{\rm in},h}$, the ordered moments give $\|(B_h-e_*)^2 f_{{\rm in},h}\|\le Ch$, including the external order-$h$ entries. The spectral theorem then gives an $O(h)$ tail for a smooth filter equal to one near $e_*$. No stronger full-band energy localization is assumed. The normal-form endpoint change also costs only $O(h)$.

The separate [regular tube interior propagation theorem](regular-tube-interior-propagation.md#result), equation (5), now removes the artificial boundary for these prepared packets. Their slow position cutoff gives a fixed interior collar; the fast realization can use an interior cutoff with the oscillator tail control of the [intrinsic construction](regular-occupation-chart-gluing.md#actual-finite-band), changing it by an arbitrarily high power of $h$. The full model energy tail is $O(h)$ as just shown. The total duration $2\rho$ satisfies the theorem's fixed-collar propagation condition for sufficiently small $h$. Its actual full-space-to-Taylor error is therefore $O(h)$.

Consequently the local BFSS application can be stated without a remaining Dirichlet-boundary premise. Let $I_h$ be the intrinsic physical band embedding, $\mathcal E$ zero extension, and let the model input be the compactly cut exact reference packet $f_{{\rm in},h}=D_h(-\rho,0)\Phi_h a$, with the cutoff understood. In the physical root frame and after the local gapped-block reduction described above,

$$
\boxed{
e^{-2i\rho\mathbb H_h/h}\mathcal E I_h f_{{\rm in},h}
=\mathcal E I_h D_h(\rho,0)
\Phi_h(I+h^{2/3}\mathcal B)a
+O_{\mathcal H_{\rm phys}}(h^{7/10}).
}
\tag{41}
$$

The fixed interior cutoff is also understood on the outgoing reference. Its removal from the displayed model expressions changes only the stated negligible tails. Endpoint normal-form changes, spectral filters, actual compression and dressing, and the full-space interior comparison all contribute $O(h)$ or less and are absorbed in the remainder. Equation (41) is a constructed-packet statement for the actual normalized Hamiltonian. Projecting onto an embedded outgoing occupation block gives the corresponding selected-polarization probability in (8). It is not a statement about every incoming physical state.

## Scope

The theorem establishes a local conversion of prepared packets with a nonzero $\mathcal B_{jk}a$. It includes the full outgoing block norm in (8), rather than merely an overlap with one trial state. If $\mathcal B_{jk}$ has a kernel, this leading term supplies no uniform lower bound for all polarizations. The subsequent [transverse refinement](transverse-crossing-wavepacket.md) proves an $h^{5/6}$ amplitude into the double-short-pair block on the complete central-ray kernel. The [combined packet observation](triangle-packet-observation.md) then gives a uniform $ch^{5/3}$ probability bound for the specified fixed-envelope, constant-polarization family, without asserting escape. The result also makes no assertion that the prepared packet lies in a prescribed fixed ordinary Spin(9) representation.

The interval shrinks with $h$, while containing the entire leading cubic-phase transition layer. Subsequent propagation, return and interference, collision/core matching, and injection into open radiation channels are not part of (7). In particular, a local packet transition is not a proof that every positive-energy stationary state radiates, and it does not decide the higher-rank positive point-spectrum question.
