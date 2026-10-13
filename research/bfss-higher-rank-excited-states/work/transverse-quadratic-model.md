# Transverse quadratic model

Date: 2026-10-14. Status: an exact quadratic-propagator derivation of the transverse $h^{5/6}$ packet term for a polarization in the kernel of the central bend derivative, with an $O(h^{9/10})$ norm remainder. The proof retains the position and momentum dependence of the relative propagator. It applies to arbitrary fixed Schwartz envelopes, including envelopes entangled with the contact-kernel polarization. Constant nonabelian block transport does not change the leading term. The BFSS application of the algebra sends this term into the double-short-pair block; it does not produce a leading long-pair or radiation amplitude. The unit [entry](../ENTRY.md) was read in full.

## Model

Let $z\in\mathbb R^d$, $P=-ih\nabla_z$, and take the exact scalar diagonal Hamiltonians

$$
H_k=\frac{P^2}{2},\qquad
H_j=\frac{P^2}{2}+\alpha|z|^2,
\qquad \alpha\ne0.
\tag{1}
$$

The formulas below use their unitary quadratic propagators $U_\ell(t)=e^{-itH_\ell/h}$. Their internal fibers are finite dimensional spaces $E_k,E_j$. Let the order-$h$ coupling be

$$
hC(z),\qquad C(z)=\sum_{\mu=1}^d z_\mu L_\mu,
\qquad L_\mu:E_k\longrightarrow E_j.
\tag{2}
$$

Choose a nonzero incoming velocity $v e_1$, and use the coherent dilation and carrier

$$
(S_hF)(z)=h^{-d/4}e^{ivz_1/h}F(z/\sqrt h),
\qquad \kappa=\alpha v^2.
\tag{3}
$$

Here $F\in\mathcal S(\mathbb R^d;E_k)$ is arbitrary subject to

$$
L_1F(X)=0\quad\hbox{for every }X.
\tag{4}
$$

In particular, $F(X)=f(X)a$ is allowed for any scalar Schwartz envelope $f$ and any $a\in\ker L_1$. The incoming state at $-\rho$ is $U_k(-\rho)S_hF$. The outgoing first Born term, expressed in the target reference frame at time zero, is $-iI_hF$, where

$$
I_hF=\int_{-\rho}^{\rho}
U_j(-t)C(z)U_k(t)S_hF\,dt.
\tag{5}
$$

The physical output at $+\rho$ is therefore $-iU_j(\rho)I_hF$. This convention fixes the sign of the amplitude; unitary outgoing propagation has no effect on its norm.

## Result

Define

$$
\mathcal T F(X)=\sum_{\mu=2}^d X_\mu L_\mu F(X),
\qquad C_0=3^{-1/6}\Gamma(1/3).
\tag{6}
$$

For $\rho=h^{3/10}$,

$$
\boxed{
I_hF=C_0|\kappa|^{-1/3}h^{5/6}S_h\mathcal TF
+O_{L^2}(h^{9/10}).
}
\tag{7}
$$

The error is bounded by a fixed finite collection of weighted Schwartz seminorms of $F$, the $L_\mu$ norms, $|\alpha|$, $|v|$, and $|\kappa|^{-1}$. It is uniform on bounded families of those seminorms. Thus the theorem covers arbitrary packet phase, anisotropy, position-momentum correlation, and contact-kernel polarization entanglement within that fixed-envelope class. It does not make a uniform claim for increasingly squeezed envelopes whose required seminorms diverge with $h$.

More generally, for $0<\rho\le1$ the error in (7) is bounded by

$$
\boxed{
C_F\left(\rho^3+\sqrt h\,\rho^2+
\frac{h^{3/2}}{\rho^2}\right).
}
\tag{8}
$$

Every $\rho=h^\gamma$ with $5/18<\gamma<1/3$ gives $o(h^{5/6})$. The choice $\gamma=3/10$ balances the first and last terms in (8). If $\mathcal TF\ne0$, the Born norm is asymptotic to a positive multiple of $h^{5/6}$ and its squared norm is

$$
\|I_hF\|^2
=C_0^2|\kappa|^{-2/3}h^{5/3}\|\mathcal TF\|^2+o(h^{5/3}).
\tag{9}
$$

## Exact relative propagator

Set $W_h(t)=U_j(-t)U_k(t)$. The free Heisenberg identity is exact:

$$
U_k(-t)zU_k(t)=z+tP.
\tag{10}
$$

Differentiating $W_h$ and moving the gap through $U_k(t)$ gives

$$
W_h'(t)=W_h(t)\frac{i\alpha}{h}|z+tP|^2,
\qquad W_h(0)=I.
\tag{11}
$$

The components $z_\mu+tP_\mu$ commute with one another at each fixed time, so the square in (11) has no ordering ambiguity. The $zP+Pz$ contribution remains part of the displayed square.

Under $S_h$, position and momentum become $\sqrt hX$ and $ve_1+\sqrt hD_X$. Factor the scalar cubic phase by defining a unitary family $Q_h(t)$ through

$$
W_h(t)S_h=e^{i\kappa t^3/(3h)}S_hQ_h(t).
\tag{12}
$$

Equations (10)–(11) give the exact equation

$$
Q_h'(t)
=Q_h(t)i\alpha\left[
|X+tD_X|^2+\frac{2vt}{\sqrt h}(X_1+tD_{X,1})
\right],\qquad Q_h(0)=I.
\tag{13}
$$

In particular, every transverse position and momentum fluctuation of the principal gap is retained. For a fixed Schwartz vector $G$, integrate (13) and use unitarity of the left factor $Q_h(t)$:

$$
\begin{aligned}
\|(Q_h(t)-I)G\|
&\le |\alpha|\int_0^{|t|}
\left\|\left[|X+sD_X|^2+
\frac{2vs}{\sqrt h}(X_1+sD_{X,1})\right]G\right\|ds\\
&\le C\left(|t|+\frac{t^2}{\sqrt h}\right)\|G\|_{\Sigma^2},
\qquad |t|\le1,
\end{aligned}
\tag{14}
$$

where $\|G\|_{\Sigma^m}$ is a fixed sum of $\|X^\beta D_X^\delta G\|$ for $|\beta|+|\delta|\le m$. For negative $t$, the signs of the terms inside the integral change but the stated norm bound is unchanged. No propagation estimate for $Q_h(s)G$ in a weighted norm is required in (14): the generator acts on the fixed vector $G$ to the right of the unitary factor.

This is an exact metaplectic calculation. For example, when $\alpha>0$ and $\omega=\sqrt{2\alpha}$, the classical relative map associated with $W_h(t)$ is, in each coordinate,

$$
M(t)=
\begin{pmatrix}
\cos\omega t&t\cos\omega t-\omega^{-1}\sin\omega t\\
\omega\sin\omega t&\omega t\sin\omega t+\cos\omega t
\end{pmatrix}.
\tag{15}
$$

It is the inverse harmonic flow composed with the free flow. Applied to the central initial point $(0,ve_1)$, it produces relative position $-(2\alpha v/3)t^3e_1+O(t^5)$ and relative momentum $\alpha vt^2e_1+O(t^4)$. Equation (14) keeps precisely the resulting $t^2/\sqrt h$ packet-scale displacement, as well as the squeezing of the envelope; these effects are not discarded by identifying the two scalar trajectories.

## Born calculation

Use (10) to rewrite the integrand in (5) as $W_h(t)C(z+tP)S_hF$. The condition (4) removes both the central term $vtL_1F$ and the longitudinal fluctuation. Since $L_1$ is constant, it also removes $L_1D_{X,1}F$. Exactly,

$$
C(z+tP)S_hF
=\sqrt h\,S_h(F_0+tF_1),
\qquad
F_0=\mathcal TF,
\quad F_1=\sum_{\mu=2}^dL_\mu D_{X,\mu}F.
\tag{16}
$$

Consequently

$$
I_hF=\sqrt h\,S_h\int_{-\rho}^{\rho}
e^{i\kappa t^3/(3h)}Q_h(t)(F_0+tF_1)\,dt.
\tag{17}
$$

Equations (14), (16) bound the difference between this expression and its $F_0$ term with $Q_h$ replaced by $I$ by

$$
\begin{aligned}
&\sqrt h\int_{-\rho}^{\rho}
\left[\|(Q_h(t)-I)F_0\|+|t|\|F_1\|\right]dt\\
&\hspace{2em}\le C_F(\sqrt h\,\rho^2+\rho^3).
\end{aligned}
\tag{18}
$$

The factor $Q_h(t)$ multiplying $tF_1$ can be bounded by unitarity, so no extra error or weighted norm of its evolution enters this step. Weighted seminorms through order three of $F$ suffice for (18).

The remaining scalar cubic integral is elementary:

$$
\int_{-\rho}^{\rho}e^{i\kappa t^3/(3h)}dt
=C_0|\kappa|^{-1/3}h^{1/3}
+O(h\rho^{-2}).
\tag{19}
$$

The full-line value follows by substituting $u=|\kappa|t^3/(3h)$ separately on the two half-lines. Integrating the two tails by parts with phase derivative $\kappa t^2/h$ gives the remainder. Multiplication by $\sqrt h$ proves (7)–(8). This direct calculation uses neither a ray-only crossing formula nor an external matrix crossing theorem.

## Centering

There is no cancellation of $\mathcal TF$ from a packet-dependent displacement of the crossing time. On the cubic layer $t\sim h^{1/3}$, the potentially largest longitudinal phase correction in (13) has integrated size $t^2/\sqrt h=O(h^{1/6})$. Acting on the already dark source, whose size is $\sqrt h$, it contributes strictly below the leading $h^{5/6}$ order. The transverse quadratic gap fluctuation has integrated size $O(t)=O(h^{1/3})$ and is smaller still. Momentum fluctuations are contained in $F_1$ and in the $D_X$ terms of (13), with the bounds already proved.

The commuting-position part of the phase also explains the geometry explicitly. It is

$$
\frac{\kappa t^3}{3h}
+\frac{\alpha vX_1t^2}{\sqrt h}+\alpha|X|^2t
=\frac{\kappa}{3h}\left(t+\frac{\sqrt hX_1}{v}\right)^3
+\alpha|X_\perp|^2t-\frac{\alpha\sqrt hX_1^3}{3v}.
\tag{20}
$$

The central-time shift has size $\sqrt h$. Under that shift, the affine coupling decomposes as

$$
vtL_1+\sqrt h\sum_\mu X_\mu L_\mu
=v\left(t+\frac{\sqrt hX_1}{v}\right)L_1
+\sqrt h\sum_{\mu\ge2}X_\mu L_\mu.
\tag{21}
$$

Thus recentering absorbs the longitudinal fluctuation into the central coupling; on (4) that entire term is already zero. It leaves the transverse coefficient unchanged. Equations (20)–(21) are an explanation of the shift mechanism, while the noncommuting momentum effects are justified by the exact estimate (14). They are not used as a substitute for that estimate.

## Block transport

Constant Hermitian internal matrices $A_k,A_j$ may be retained by replacing the diagonal Hamiltonians in (1) with $H_k+hA_k$ and $H_j+hA_j$. In the Born integral their contribution dresses the vertex as $e^{itA_j}C(z+tP)e^{-itA_k}$. They need not preserve $\ker L_1$.

The central contribution on the input nevertheless obeys

$$
vtL_1e^{-itA_k}F=O_{L^2}(t^2),
\tag{22}
$$

because $L_1F=0$. The change in the fluctuation contribution is $O_{L^2}(\sqrt h\,|t|)$ in the required weighted seminorms. Their integrals are bounded by $C_F(\rho^3+\sqrt h\rho^2)$, so (7) remains unchanged with the same remainder. This permits finite nonabelian transport within each occupation block. Smooth position-dependent block transport belongs to the separate variable-coefficient packet theorem and is not inferred from this constant-matrix argument alone.

For completeness, the model can be made into a full coupled local evolution rather than only a Born calculation. Replace $C(z)$ and its adjoint by $\chi(z)C(z)$ and its adjoint, with a fixed smooth cutoff $\chi=1$ near zero. The diagonal propagators are still exact quadratics. The packet remains inside that fixed neighborhood on $|t|\le\rho$, and Schwartz tails make the change in the Born term smaller than any prescribed power of $h$. The off-diagonal interaction is now bounded. Its first action on the diagonally propagated dark packet is $O(\sqrt h+t^2)$, including the constant internal matrices. The ordinary second Duhamel remainder is therefore

$$
O\!\left(\rho\int_{-\rho}^{\rho}(\sqrt h+t^2)dt\right)
=O(\sqrt h\rho^2+\rho^4)=o(h^{9/10}).
\tag{23}
$$

Hence the outgoing block of this actual finite-matrix PDE has the amplitude $-iU_j(\rho)$ times (7), with the same $O(h^{9/10})$ remainder. This is a local quadratic model assertion; it does not identify a full BFSS state without the separate operator comparisons and smooth-coefficient reduction.

## Observation

For a product envelope $F=fa$, the leading squared norm is determined by the position second-moment matrix

$$
M_{\mu\nu}=\int X_\mu X_\nu|f(X)|^2dX,
\qquad
\|\mathcal T(fa)\|^2
=\sum_{\mu,\nu\ge2}M_{\mu\nu}
\langle L_\mu a,L_\nu a\rangle.
\tag{24}
$$

When the envelope is centered this is its covariance matrix. No Gaussian or diagonal-covariance assumption is required. The leading observation uses position variance; arbitrary momentum variance and position-momentum correlation affect the rigorously smaller terms.

The actual decorated BFSS derivative satisfies the stronger [transverse cross-Gram identity](transverse-crossing-observation.md#result). In the middle-displacement coordinate $z$, write $\lambda=s^3/(2a^3b^3)$. On the central-direction kernel $\mathcal D_{e_1}$,

$$
P_{\mathcal D_{e_1}}L_\mu^*L_\nu P_{\mathcal D_{e_1}}
=\lambda(\delta_{\mu\nu}-\delta_{\mu1}\delta_{\nu1})P_{\mathcal D_{e_1}},
\qquad L_{P,\mu}P_{\mathcal D_{e_1}}=0.
\tag{25}
$$

Here $P$ on the last vertex labels the long-pair output, and all of the positive Gram in the first identity is in the double-short-pair output. The algebra includes all fast and Cartan Clifford decorations.

For a pointwise dark envelope $F(X)\in\mathcal D_{e_1}$, (25) gives the pointwise identity

$$
\|\mathcal TF\|^2
=\lambda\int |X_\perp|^2\|F(X)\|^2dX
\tag{26}
$$

when the coefficients are expressed in that coordinate. This is strictly positive for every nonzero square-integrable envelope with a finite second moment and $d\ge2$: a nonzero $L^2$ function cannot be supported on the measure-zero set $X_\perp=0$. Polarization entanglement in the envelope therefore cannot cancel this leading coefficient under the actual identity (25).

The metric normalization must also be included when relating (26) to the Euclidean kinetic model (1). The [physical bend coordinate calculation](transverse-crossing-observation.md#physical-coordinate) gives

$$
\chi=1+\frac{a^2+b^2}{s^2},\qquad
q=\frac z{\sqrt\chi},\qquad
L^{(q)}_\mu=\sqrt\chi L^{(z)}_\mu,
\qquad
\alpha_q=\frac{s\chi}{2ab}.
\tag{27}
$$

The orthonormal normal coordinate $q$ has the kinetic normalization of (1). Its velocity is $v_q=v_z/\sqrt\chi$, so the cubic phase coefficient is invariant:

$$
\kappa=\alpha_qv_q^2=\frac{s}{2ab}v_z^2.
\tag{28}
$$

For a normalized envelope in that orthonormal coordinate, (9) specializes in the quadratic model to the double-short-pair probability

$$
\boxed{
\mathsf P_D
=C_0^2|\kappa|^{-2/3}\lambda\chi
\left(\int|X_\perp|^2\|F(X)\|^2dX\right)h^{5/3}
+o(h^{5/3}).
}
\tag{29}
$$

For the normalized standard Gaussian and a unit constant dark polarization, $d=8$ gives the integral $7/2$. At $a=b=1$, $\lambda=4$ and $\chi=3/2$, so the factor multiplying $C_0^2|\kappa|^{-2/3}h^{5/3}$ is $21$. This numerical factor uses an isotropic unit-normal packet, not a packet whose middle-displacement coordinate has been assigned the same variance without its metric conversion.

In contrast, $L_{P,\mu}a=0$ for every $\mu$ makes the direct long-pair Born integral in the unrotated linear model identically zero for every $h$. With constant internal transport that does not preserve the common kernel, it remains below the $h^{5/6}$ order by (22). Neither this observation nor (29) asserts an all-orders decoupling from the long pair. Higher spatial jets, internal rotation, and repeated interoccupation transitions can matter at smaller orders.

## Scope

This exact model proves that quantum spread transverse to a classically dark bend produces a nonzero $h^{5/6}$ local packet amplitude under the actual derivative Gram, and it identifies both its envelope and its destination. The leading effect is conversion into the double-short-pair occupation. That occupation is not identified here with an open escape channel. The separate [smooth-coefficient packet theorem](transverse-crossing-wavepacket.md) now extends this coefficient to the actual prepared full-space BFSS passage. Imposing a prescribed parent symmetry sector and analyzing later transport and radiation remain separate questions. No $h^{5/6}$ long-pair amplitude or positive radiation width is inferred.
