# Aspect-ratio Clifford rotation

Date: 2026-10-14. Status: exact finite-fiber coefficient identity and a specified Yukawa-free model consequence, pending independent review. The unit [ENTRY.md](../ENTRY.md) was reread in full. The actual vertex and its Clifford normalization are those of [the decorated crossing kernel](decorated-crossing-kernel.md). This note extends the auxiliary-factor question in [the factorized crossing channel](factorized-crossing-channel.md) to varying positive short-edge lengths. It does not identify that auxiliary model with the complete BFSS transport.

## Rotation

Put

$$
s=a+b,\qquad \lambda=\frac{s^3}{2a^3b^3},\qquad
\theta=\arctan\sqrt{b/a},\qquad
x=\cos\theta=\sqrt{a/s},\quad y=\sin\theta=\sqrt{b/s}.
$$

For either root orientation, use the Hermitian odd source Clifford generators $q_A$, parity $P$, and their graded lifts

$$
q_A^{(1)}=q_A\otimes I,\qquad q_A^{(2)}=P\otimes q_A.
$$

The real skew-symmetric matrix

$$
G=\frac12\sum_{A=1}^8q_A^{(1)}q_A^{(2)}
\tag{1}
$$

satisfies

$$
[G,q_A^{(1)}]=-q_A^{(2)},\qquad
[G,q_A^{(2)}]=q_A^{(1)}.
$$

Consequently $\mathcal U_\theta=e^{-\theta G}$ is real orthogonal, even, and

$$
\begin{aligned}
Q_A(\theta)&=xq_A^{(1)}+yq_A^{(2)}
=\mathcal U_\theta q_A^{(1)}\mathcal U_\theta^*,\\
R_A(\theta)&=yq_A^{(1)}-xq_A^{(2)}
=-\mathcal U_\theta q_A^{(2)}\mathcal U_\theta^*,\\
G&=-\frac12\sum_AQ_A(\theta)R_A(\theta).
\end{aligned}
\tag{2}
$$

Let $F_\eta(\theta)=K_\eta(a,b)/\sqrt\lambda$ be the normalized actual splitting map. Its exact aspect dependence is

$$
\boxed{
F_\eta(\theta)=\mathcal U_\theta F_\eta(0),\qquad
F_\eta(0)u=u\widehat\otimes|\eta_B\rangle,
\qquad \partial_\theta F_\eta=-GF_\eta.
}
\tag{3}
$$

The endpoint $\theta=0$ in (3) is an algebraic continuation of the normalized finite tensor; no regular BFSS chart at $b=0$ is asserted. The actual tensor has this smooth continuation. The [integer-arithmetic aspect certificate](aspect-ratio-vertex.py) verifies the differential identity directly on both chiralities and all source and bend columns after clearing denominators. Equivalently, conjugating the Ward identity by $\mathcal U_\theta$ makes $\mathcal U_\theta^*F_\eta(\theta)$ an intertwiner for $q_A^{(1)}$; even parity and Spin(8) covariance identify its relative vector with the real bosonic bend $\eta$, with its sign fixed at $\theta=0$.

The radial scale affects only $\sqrt\lambda$. For any varying $a,b$,

$$
d\theta=\frac{a\,db-b\,da}{2s\sqrt{ab}},\qquad
dK_\eta=\frac12(d\log\lambda)K_\eta-(d\theta)GK_\eta.
\tag{4}
$$

## Active connection

Let $\mathcal I_\theta:U\otimes\mathbb C_B^8\to W$ be the all-bend isometry $u\otimes\eta\mapsto F_\eta(\theta)u$. Since $G$ exchanges the bosonic and fermionic relative factors at $\theta=0$,

$$
\boxed{\mathcal I_\theta^*\partial_\theta\mathcal I_\theta=0.}
\tag{5}
$$

Thus the complete active-frame connection, including distinct bends, vanishes for aspect motion. This does not make the active range constant. Its derivative is

$$
\partial_\theta\mathcal I_\theta=-G\mathcal I_\theta,
\qquad
\operatorname{Ran}(\partial_\theta\mathcal I_\theta)
\subseteq(\operatorname{Ran}\mathcal I_\theta)^\perp.
\tag{6}
$$

For a fixed real unit bend,

$$
(\partial_\theta F_\eta)^*(\partial_\theta F_\eta)=2I_{16}.
\tag{7}
$$

On the entire 128-dimensional source-plus-bend space, the normal Gram $\mathcal I_\theta^*(-G^2)\mathcal I_\theta$ has the exact spectrum

| Eigenvalue | Multiplicity |
| --- | --- |
| $16$ | $1$ |
| $9$ | $8$ |
| $4$ | $28$ |
| $1$ | $56$ |
| $0$ | $35$ |

One short proof uses the eight commuting involutions $J_A=iq_A^{(1)}q_A^{(2)}$. The full spectrum of $iG=\frac12\sum_AJ_A$ is $4-k$ with multiplicity $\binom8k$. The relative parity anticommutes with $G$, so each nonzero eigenspace of $-G^2$ splits equally between the active and normal halves. The active half has dimension 128, leaving a 35-dimensional zero space. At $\theta=0$, that kernel is the symmetric traceless tensor in $\mathbb C_B^8\otimes\mathbb C_B^8$. The remaining source-plus-bend summands are the bosonic scalar and antisymmetric tensor, and the fermionic vector-spinor gamma trace and traceless part, with the multiplicities displayed above.

In a full moving short-root frame, $\mathcal U_\theta^*d\mathcal U_\theta=-G\,d\theta$. Thus a scalar slow derivative produces a connection mixing the active and normal halves. Its generator acts on both the source Clifford factor and the relative factor. The vanishing compressed connection (5) therefore does not preserve the frozen nine-dimensional auxiliary description by itself.

## Cross-aspect overlap

The rotation gives an exact formula depending only on the angle difference. Put

$$
\delta=\theta-\theta_0,\qquad x=\cos\delta,\quad y=\sin\delta,
\qquad c=\nu\cdot\eta,
\qquad M_{\nu,\eta}(\delta)=F_\nu(\theta)^*F_\eta(\theta_0).
$$

For arbitrary real bends, its bosonic and fermionic blocks are

$$
\boxed{
\begin{aligned}
M_{\nu,\eta;B}
&=x^2cI+y^2|\eta\rangle\langle\nu|
-x^2y^2|\nu\rangle\langle\eta|,\\
M_{\nu,\eta;F}
&=x^3cI+\frac{xy^2}{2}\gamma(\eta)\gamma(\nu)
\big|_{S_{\rm fast}}.
\end{aligned}
}
\tag{8}
$$

To obtain (8), use $F_\nu(\theta)^*F_\eta(\theta_0)=F_\nu(0)^*e^{\delta G}F_\eta(0)$, insert the explicit normalized vertex from (3), and contract its second bosonic output with $\nu$. Odd powers of $G$ have zero active compression, so reversing the sign of $\delta$ does not change the result. The two root orientations use their respective fast spinor chiralities in (8).

Define the physical rotation generator on $U$ by

$$
J_{\eta,\nu;B}=|\eta\rangle\langle\nu|-|\nu\rangle\langle\eta|,
\qquad J_{\eta,\nu;F}=\tfrac12\gamma^{\eta,\nu}\big|_{S_{\rm fast}}.
$$

Then

$$
M(0)=cI,\qquad M'(0)=0,\qquad
M''(0)=-2cI+2J_{\eta,\nu}.
\tag{9}
$$

This also identifies the mixed-bend normal Gram:

$$
(\partial_\theta F_\nu)^*(\partial_\theta F_\eta)
=2(\nu\cdot\eta)I-2J_{\eta,\nu}.
\tag{10}
$$

For $\nu=\eta$ a real unit bend, introduce the source projectors $\Pi_\parallel$ onto its bosonic line, $\Pi_\perp$ onto the other seven bosonic polarizations, and $\Pi_F$ onto the eight fermions. Equation (8) becomes

$$
\boxed{
M_{\eta,\eta}(\delta)
=f_\parallel(\delta)\Pi_\parallel
+f_\perp(\delta)\Pi_\perp
+f_F(\delta)\Pi_F,
}
\tag{11}
$$

where

$$
f_\parallel=\frac{7+\cos4\delta}{8},\qquad
f_\perp=\frac{1+\cos2\delta}{2},\qquad
f_F=\frac{7\cos\delta+\cos3\delta}{8}.
\tag{12}
$$

All three have second derivative $-2$ at zero, while

$$
M_{\eta,\eta}^{(4)}(0)
=32\Pi_\parallel+8\Pi_\perp+11\Pi_F.
\tag{13}
$$

## Long-pair observation

Prepare the derivative-dark triangle at the initial aspect ratio,

$$
\psi_C^{(\eta,\theta_0)}
=\bigl((K_{+,\eta}(\theta_0)\otimes I)C,
-(I\otimes K_{-,\eta}(\theta_0))C\bigr).
$$

The actual long-pair derivative at a different aspect ratio satisfies the exact coefficient identity

$$
\boxed{
L_{P,\nu}(\theta)\psi_C^{(\eta,\theta_0)}
=\sqrt{\lambda(\theta)\lambda(\theta_0)}
\bigl(M_{+,\nu,\eta}(\delta)\otimes I
-I\otimes M_{-,\nu,\eta}(\delta)\bigr)C.
}
\tag{14}
$$

Any dependence of the common length scale is included in the positive scalar prefactor. Its derivatives cannot change the first nonzero order because all earlier matrix coefficients cancel. For distinct bends the possible first nonzero aspect derivative is second order and proportional to

$$
2\lambda(\theta_0)
\bigl(J_{+,\eta,\nu}\otimes I-I\otimes J_{-,\eta,\nu}\bigr)C.
\tag{15}
$$

For the same bend it is fourth order and uses the difference of (13) on the two source factors. This difference is nonzero on mismatched source sectors. Hence the arbitrary-coefficient auxiliary antisymmetry of the frozen aspect-ratio model does not persist unchanged under aspect motion. Neither (14) nor its derivatives imply that the corresponding oscillatory passage coefficient survives.

## Fixed-bend remnant

Aspect motion leaves a smaller exact cancellation in the model that omits Yukawa and uses a common scalar slow operator. Fix the physical bend $\eta$, but allow arbitrary positive functions $a(q),b(q)$ and arbitrary common scalar vertex amplitudes. The following construction uses a constant physical fiber decomposition, so differentiating the slow variable causes no omitted moving-basis term.

Let $H_G=iG$, and for $j\in\{\parallel,\perp,F\}$ set

$$
\mathcal C_j=\operatorname{span}\{H_G^nF_\eta(0)x:n\ge0,
\ x\in\operatorname{Ran}\Pi_j\}\subset W.
$$

Equations (11)–(12) identify every compressed moment and give mutually orthogonal cyclic spaces. The finite spectral theorem yields

$$
\mathcal C_j\simeq\operatorname{Ran}\Pi_j\otimes L^2(\mu_j),
\qquad
F_\eta(\theta)x=x\otimes v_\theta,
\quad v_\theta(\omega)=e^{i\theta\omega},
\tag{16}
$$

with the following scalar measures, identical in both orientations:

| Sector | Measure $\mu_j$ | Short cyclic dimension per source vector |
| --- | --- | --- |
| $\parallel$ | $7/8$ at $0$, $1/16$ at each of $\pm4$ | $3$ |
| $\perp$ | $1/2$ at $0$, $1/4$ at each of $\pm2$ | $3$ |
| $F$ | $7/16$ at each of $\pm1$, $1/16$ at each of $\pm3$ | $4$ |

The extension from physical angles $0<\theta<\pi/2$ to the full finite cyclic span follows from analyticity. Add a long auxiliary state $|0\rangle$ and set $\mathcal A_j=\mathbb C|0\rangle\oplus L^2(\mu_j)$. On this constant subspace each one-orientation Yukawa-free factor is a source identity tensored with

$$
B_j(q)=\delta(q)P_{\rm short}
+g(q)\sqrt{\lambda(q)}
\bigl(|v_{\theta(q)}\rangle\langle0|
+|0\rangle\langle v_{\theta(q)}|\bigr).
\tag{17}
$$

The auxiliary dimensions are $4,4,5$. Their parity is even because $F$ and $G$ preserve physical fast parity. For a matched coefficient

$$
C\in\bigoplus_j\operatorname{Ran}
(\Pi_{j,+}\otimes\Pi_{j,-})\otimes\mathcal F_C,
\tag{18}
$$

the initial triangle is proportional to $|v_{\theta_0},0\rangle-|0,v_{\theta_0}\rangle$ in the corresponding $\Lambda^2\mathcal A_j$. The identical two-factor generator $B_j(q)\otimes I+I\otimes B_j(q)$ preserves that antisymmetric space. A common scalar slow differential operator preserves it too because its defining decomposition is constant. The long-pair vector $|0,0\rangle$ is orthogonal to it. Therefore these matched sectors remain exactly long-pair-invisible in this model through arbitrary aspect-ratio variation and repeated splitting vertices.

The source coefficient space in (18) has fast dimension $1^2+7^2+8^2=114$, before the full Cartan factor. This remnant is a fixed-bend, Yukawa-free model result. Changing the bend, adding the actual Cartan–root Yukawa term, or deriving the complete BFSS slow operator requires further analysis. Aspect motion removes the cancellation for arbitrary source coefficients but does not by itself establish a uniform long-pair observation bound.
