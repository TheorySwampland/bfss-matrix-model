# Block dilation frame

## Result

An overcomplete collection of physical block coefficients can be reconstructed in the common ambient Hilbert space without identifying charts of different block ranks or slicing axes. For an angular partition of degree zero, ordinary ambient dilation has no cutoff derivative. It nevertheless moves every frozen fast Gaussian line: at a scalar-block background its off-line commutator has norm exactly $3\sqrt m$, where $m$ is the real off-block color dimension. This term does not become small by increasing the exterior radius.

A chart-adapted anisotropic dilation preserves the fast line exactly. Its commutator with a root angular cutoff is instead a multiplier of size $C\sqrt N\,t^2/r^2$ under the root cutoff derivative estimate stated below. These two exact identities separate the two possible sources of error. They do not establish a common local dilation operator for different block decompositions.

The useful ambient-frame identity is stronger than an operator-norm obstruction alone: after including its diagonal scalar connection, the slow dilation intertwining error acts only on the actual off-line component. Its norm is bounded by the fast capture defect times an explicit Gaussian dilation variance. No number of charts appears in that bound.

This note uses the exact one-axis slice of [the accepted fast analysis](../input/openai/threshold-bound-state/sections/04-fast-analysis.tex), the selected fast line of [Ordered block fast line](block-fast-line.md), and the full slow-coordinate identification in [Moving block energy](moving-block.md). The argument is a direct calculation; it has not received a separate independent review.

## Slice dilation

Fix a proper ordered partition and one slicing axis $e$. Put

$$
\begin{aligned}
\mathfrak k_0&=\left(\bigoplus_a\mathfrak u(n_a)\right)\cap\mathfrak{su}(N),
&\mathfrak n&=\mathfrak k_0^\perp,\\
d_0&=\dim\mathfrak k_0,
&m&=\dim\mathfrak n,\\
d_b&=9d_0,
&d_z&=8m.
\end{aligned}
\tag{1}
$$

The exact slice is $X=b+z$, with $b\in\mathfrak k_0^9$, $z\in e^\perp\otimes\mathfrak n$, and $z_e=0$. Its density is

$$
j(b)=\left|\det_{\mathfrak n}\operatorname{ad}(b_e)\right|,
\qquad j(\lambda b)=\lambda^m j(b),\qquad \lambda>0.
\tag{2}
$$

The normalized orbit volume is a constant and will be suppressed. The unitary slice map $U$ includes multiplication by $j^{1/2}$ and the color-frame action on fermions. The frame can be chosen constant under positive radial scaling, since the spectral projectors of $\lambda X_e$ equal those of $X_e$.

Write

$$
\begin{aligned}
\mathsf A&=-i\left(X\cdot\nabla_X+\frac{9(N^2-1)}2\right),\\
A_b&=-i\left(b\cdot\nabla_b+\frac{d_b}2\right),
&A_z&=-i\left(z\cdot\nabla_z+\frac{d_z}2\right).
\end{aligned}
\tag{3}
$$

Since $d_b+d_z=9(N^2-1)-m$, differentiation of the half-density gives exactly

$$
\boxed{\ U\mathsf A U^{-1}=A_b+A_z.\ }
\tag{4}
$$

The $m/2$ removed by differentiating $j^{1/2}$ is necessary in this identity. Gauge-orbit coordinates and the fermion frame have zero radial derivative.

## Fast scaling

Fix a constant unit spinor satisfying the hypothesis of the selected fast-line theorem. In canonical fast coordinates, its exact frozen charge has the form

$$
E(b)=\theta_f\cdot\bigl(M(b)p_z+C(b)z\bigr),
\qquad M(\lambda b)=M(b),\qquad C(\lambda b)=\lambda C(b).
\tag{5}
$$

The degree-zero kinetic coefficient includes the exact eliminated momentum, with its ordered factors $K_e^{-1}K_i$. Define the unitary fast scaling

$$
(S_\lambda f)(z)=\lambda^{d_z/4}f(\sqrt\lambda\,z)
=\exp\left(\frac i2\log\lambda\,A_z\right)f(z).
\tag{6}
$$

The canonical relations give

$$
E(\lambda b)S_\lambda=\sqrt\lambda\,S_\lambda E(b).
\tag{7}
$$

Let $P(b)$ be the unique fast kernel projection. Its covariance is therefore

$$
\boxed{
P(\lambda b)=S_\lambda P(b)S_\lambda^{-1},
\qquad
b\cdot\nabla_bP=\frac i2[A_z,P].
}
\tag{8}
$$

On a conic angular chart choose a normalized fast section $\varphi_b$ on $|b|=1$ and extend it by

$$
\varphi_{\lambda b}=S_\lambda\varphi_b.
\tag{9}
$$

This choice preserves block-gauge equivariance. It is a radial scaling gauge for the section, not an assumption about a common kernel of all sixteen charges. For the even isometric embedding

$$
(J\eta)(b,z)=\varphi_b(z)\eta(b),
\qquad JJ^*=P,
\tag{10}
$$

equations (8)--(9) imply

$$
\begin{aligned}
[A_b+A_z,P]&=\frac32[A_z,P],\\
(A_b+A_z)J-JA_b&=\frac32 A_zJ,\\
\boxed{\ [A_b-\tfrac12A_z,P]=0,\qquad
(A_b-\tfrac12A_z)J=JA_b.\ }
\end{aligned}
\tag{11}
$$

Thus the dilation preserving the line scales $b$ by $\lambda$ and $z$ by $\lambda^{-1/2}$. Ordinary ambient dilation scales both by $\lambda$; the mismatch is the factor $3/2$ in (11).

## Gaussian variance

The exact line is a normalized scalar Gaussian times a fast fermion vector independent of $z$. At a fixed background write its bosonic factor as

$$
\varphi(z)=c\exp\left[-\frac12z^t(A+iB)z\right],
\qquad A=A^t>0,\qquad B=B^t\text{ real}.
\tag{12}
$$

Set

$$
a(b)=\langle\varphi_b,A_z\varphi_b\rangle,
\qquad
\sigma(b)=\frac32\|(1-P(b))A_z\varphi_b\|.
\tag{13}
$$

Both functions have degree zero under $b\mapsto\lambda b$. Direct Gaussian integration gives

$$
\begin{aligned}
a(b)&=-\frac12\operatorname{tr}(A^{-1}B),\\
\operatorname{Var}_{\varphi_b}(A_z)
&=\frac{d_z}{2}
+\frac12\operatorname{tr}\left((A^{-1}B)^2\right),\\
\boxed{
\sigma(b)^2
=\frac98\left[d_z+\operatorname{tr}\left((A^{-1}B)^2\right)\right]
\ge9m.
}
\end{aligned}
\tag{14}
$$

Indeed $A_z\varphi=[i(z^tAz-d_z/2)-z^tBz]\varphi$, and the probability covariance is $A^{-1}/2$. The variance of $z^tAz$ is $d_z/2$, while the variance of $z^tBz$ is $\operatorname{tr}((A^{-1}B)^2)/2$.

For a rank-one projection, $\|[A_z,P]\|=\|(1-P)A_z\varphi\|$. Hence

$$
\boxed{\ \|[A_b+A_z,P](b)\|=\sigma(b)\ge3\sqrt m.\ }
\tag{15}
$$

For a real Gaussian, including the scalar-block reference, $B=0$ and the equality is exactly $3\sqrt m$. Anisotropy in the positive real covariance $A$ does not change this value. A quadratic Gaussian phase can increase it. In particular, it is not valid to assert a universal upper bound $3\sqrt m$ for a general complex Gaussian.

All these fiber norms are finite and are locally bounded on a regular angular subchart. Equation (14) gives their exact value. No radial decay follows: the variance is invariant under radial scaling.

There is also a polynomial bound suitable for the root region. Put $n=d_z$ and $\rho=1+\|b\|/s$, where $s$ is a lower bound for the slicing gap. Rescale the canonical variables to $p'=p_z/\sqrt s$ and $z'=\sqrt s\,z$. The exact symbol estimate in the fast-line theorem gives

$$
\|L\|\le C\rho,
\qquad
\|L^{-1}\|\le C\rho,
\qquad G=L^tL.
\tag{15a}
$$

For the ground state of the positive quadratic bosonic form, the symmetrized phase covariance is

$$
\Sigma=\frac12G^{-1/2}
\left|G^{1/2}\mathbb JG^{1/2}\right|G^{-1/2},
\tag{15b}
$$

where $\mathbb J$ is the canonical skew matrix. If $g_-I\le G\le g_+I$, then
$|G^{1/2}\mathbb JG^{1/2}|^2\le g_+G$. Monotonicity of the positive square root therefore gives $\Sigma\le\frac12\sqrt{g_+/g_-}\,I\le C\rho^2I$. Wick contraction of the quadratic generator $A_z=\frac12(z'\cdot p'+p'\cdot z')$ yields

$$
\boxed{
\sigma(b)\le\frac32\|A_z\varphi_b\|\le Cn\rho^2.
}
\tag{15c}
$$

On a root cone with $s\ge c\|b\|/N^{3/2}$, one has $n\le8N^2$ and $\rho\le CN^{3/2}$, hence $\sigma\le CN^5$, uniformly in the exterior radius. The constant depends on the fixed root gap parameter. If that parameter varies, (15c) retains its explicit $\rho$ dependence.

The scalar $a(b)$ should also be retained unless its vanishing has been proved for the background under consideration. Define

$$
A_b^{\rm eff}=A_b+\frac32a(b),
\qquad
B_\perp=(A_b+A_z)J-JA_b^{\rm eff}
=\frac32(1-P)A_zJ.
\tag{16}
$$

Then $J^*B_\perp=0$ and $\|B_\perp(b)\|=\sigma(b)$. One may instead remove the scalar in (16) by a radial phase choice for the section; that choice changes the simple scaling law (9). The projection identities (8) and (11) are independent of this choice.

## Root cutoff

Let $\chi_\alpha(X)$ be a real, gauge-invariant root angular cutoff of degree zero. Then

$$
\boxed{\ [\mathsf A,\chi_\alpha]=0.\ }
\tag{17}
$$

This statement is independent of the block ranks and the slicing axis of the chart. It concerns the angular cutoff alone; radial or transverse envelopes have their own commutators.

On its own root slice put $t^2=\sum_i\|z_i\|^2$ and $r^2=\|b\|^2+t^2$. The root tensor cutoff construction has the per-label estimate

$$
|\nabla_z\chi_\alpha|\le C\sqrt N\,\frac t{r^2}.
\tag{18}
$$

Here the selected spectral gaps depend on $b_e$ alone. Fast variables enter the radial and axis-size factors through $\|b_i\|^2+\|z_i\|^2$ and $r^2$, so differentiating those normalized squared norms contributes a factor $z_i/r^2$. The tensor partition derivative bound supplies the stated $C\sqrt N$. A different cutoff construction must supply its own version of (18).

Degree zero gives $(b\cdot\nabla_b+z\cdot\nabla_z)\chi_\alpha=0$. Therefore the line-preserving dilation $A_{\rm ad}=A_b-A_z/2$ satisfies

$$
\begin{aligned}
[A_{\rm ad},\chi_\alpha]
&=\frac{3i}{2}z\cdot\nabla_z\chi_\alpha,\\
\boxed{\ |[A_{\rm ad},\chi_\alpha]|\le
C\sqrt N\,\frac{t^2}{r^2}.\ }
\end{aligned}
\tag{19}
$$

Thus ordinary dilation commutes with the root cutoff but moves the fast line. The chart-adapted dilation preserves the line and has the small cutoff multiplier (19).

For reference, the same root covariance bound gives

$$
\|t\varphi_b\|\le C\sqrt n\,\rho/\sqrt s,
\qquad
\|t^2\varphi_b\|\le Cn\rho^2/s.
\tag{19a}
$$

Writing $B=\|b\|$, equations (18)--(19a), $r\ge B$, and the root bounds $n\le8N^2$, $\rho\le CN^{3/2}$, $s\ge cB/N^{3/2}$ give the per-label operator estimates

$$
\begin{aligned}
\|(\nabla_z\chi_\alpha)P_\alpha\|
&\le CN^{15/4}B^{-5/2},\\
\|[\chi_\alpha,P_\alpha]\|
+\|[A_{{\rm ad},\alpha},\chi_\alpha]P_\alpha\|
&\le CN^7B^{-3}.
\end{aligned}
\tag{19b}
$$

For the first commutator use $|\chi_\alpha(b,z)-\chi_\alpha(b,0)|\le C\sqrt N\,t^2/B^2$, obtained by integrating (18) along the fast ray, and the rank-one variance formula for a multiplication operator. These are uniform bounds on each component of the direct sum. Applying them to an original ambient sum still requires the quadratic tensor partition identity, rather than an uncontrolled count of labels.

## Overcomplete coefficient

Suppose the angular cutoffs satisfy $\sum_\alpha\chi_\alpha^2=1$ on the region in question. No equality of block ranks or axes is assumed. Let $U_\alpha$ be the corresponding exact slice unitaries and $J_\alpha$ the chosen fast-line embeddings. Define

$$
\begin{aligned}
(\mathcal F\Psi)_\alpha&=U_\alpha\chi_\alpha\Psi,
&\mathcal F^*\mathcal F&=I,\\
(T\Psi)_\alpha&=J_\alpha^*U_\alpha\chi_\alpha\Psi,
&T^*\eta&=\sum_\alpha\chi_\alpha U_\alpha^*J_\alpha\eta_\alpha.
\end{aligned}
\tag{20}
$$

The coefficient space is a Hilbert direct sum of different slow spaces. It need not be a bundle with one common fiber. With $P=\bigoplus_\alpha P_\alpha$,

$$
\boxed{
T^*T=I-\mathcal F^*(1-P)\mathcal F,
\qquad 0\le T^*T\le I.
}
\tag{21}
$$

In particular, writing

$$
\delta_\Psi^2
=\sum_\alpha\|(1-P_\alpha)U_\alpha\chi_\alpha\Psi\|^2,
\tag{22}
$$

one obtains

$$
\boxed{
\|T\Psi\|^2=\|\Psi\|^2-\delta_\Psi^2,
\qquad
\|\Psi-T^*T\Psi\|\le\delta_\Psi.
}
\tag{23}
$$

The reconstruction is an actual physical ambient vector. The last inequality uses $L^2\le L$ for the positive contraction $L=I-T^*T$.

Let $A_s^{\rm eff}=\bigoplus_\alpha A_{b,\alpha}^{\rm eff}$ and $B_\perp=\bigoplus_\alpha B_{\perp,\alpha}$. Equations (4), (16), and (17) imply exactly

$$
\boxed{
T\mathsf A-A_s^{\rm eff}T
=B_\perp^*\mathcal F
=B_\perp^*(1-P)\mathcal F.
}
\tag{24}
$$

Thus, if $\sigma_\alpha$ is bounded by $\sigma_*$ on the relevant supports,

$$
\boxed{
\|(T\mathsf A-A_s^{\rm eff}T)\Psi\|
\le\sigma_*\delta_\Psi.
}
\tag{25}
$$

Without a uniform bound, retain the square sum of $\|\sigma_\alpha(1-P_\alpha)U_\alpha\chi_\alpha\Psi\|$. There is no angular cutoff derivative and no factor counting charts. The adjoint identity is

$$
\mathsf A T^*-T^*A_s^{\rm eff}=\mathcal F^*B_\perp.
\tag{26}
$$

When paired with an ambient state $\Psi$, its right side tests only $(1-P)\mathcal F\Psi$. This is the precise weak cancellation available for the overcomplete physical coefficient construction.

Equation (25) does not by itself identify an ambient virial expectation with a slow one: the reconstruction defect is small in norm, whereas dilation is unbounded. Any step pairing that defect with $\mathsf A\Psi$ still needs the corresponding graph bound or a justified bounded dilation approximation.

## Transverse gate

Let $0\le\zeta(t)\le1$ equal one for $t\le1$ and zero for $t\ge2$, with bounded derivative. Insert this gate componentwise and write

$$
T_\zeta=J^*\zeta\mathcal F.
\tag{26a}
$$

The exact dilation identity becomes

$$
\boxed{
T_\zeta\mathsf A-A_s^{\rm eff}T_\zeta
=B_\perp^*(1-P)\zeta\mathcal F
+J^*[\zeta,A_b+A_z]\mathcal F.
}
\tag{26b}
$$

The additional multiplier is

$$
[\zeta,A_b+A_z]=i\,t\zeta'(t),
\tag{26c}
$$

supported on $1<t<2$. Its row at fixed $b$ has norm $\|t\zeta'(t)\varphi_b\|$. It is therefore controlled by the Gaussian shell tail, not by a derivative of the ambient state. For example,

$$
\|t\zeta'(t)\varphi_b\|
\le C_\zeta\|\mathbf1_{t\ge1}\varphi_b\|
\le C_\zeta\|t^2\varphi_b\|
\le C_\zeta n\rho^2/s.
\tag{26d}
$$

Higher Gaussian moments or the Gaussian exponential tail improve this bound. Multiplication of the output by $\sqrt B$ uses the supremum of $\sqrt B$ times the row norm in (26d), and does not require a first radius moment of the input state. On the root cone, the displayed second-moment bound is $CN^{13/2}/B$, so its $\sqrt B$-weighted row is at most $CN^{13/2}/\sqrt B$.

For the first term of (26b), define the actual weighted off-line defect

$$
W_1=\sum_\alpha\int B\,
\|(1-P_\alpha(b))\zeta(t)(\mathcal F\Psi)_\alpha(b,\cdot)\|^2\,db.
\tag{26e}
$$

Equation (15c) then gives

$$
\boxed{
\|\sqrt B\,B_\perp^*(1-P)\zeta\mathcal F\Psi\|
\le CN^5\sqrt{W_1}
}
\tag{26f}
$$

for a fixed root gap parameter. This is a dilation-row bound, not yet a transfer of a Hamiltonian virial identity.

The adjoint of $T_\zeta$ includes the gate. In particular,

$$
I-T_\zeta^*T_\zeta
=\mathcal F^*\bigl[(1-\zeta^2)+\zeta(1-P)\zeta\bigr]\mathcal F.
\tag{26g}
$$

If reconstruction intentionally omits the gate, denote that reconstruction by $R_0=\mathcal F^*J$, rather than $T_\zeta^*$. The separate exact estimate is

$$
\boxed{
\|\Psi-R_0T_\zeta\Psi\|
\le\|(1-\zeta)\mathcal F\Psi\|
+\|(1-P)\zeta\mathcal F\Psi\|.
}
\tag{26h}
$$

It follows by inserting $I-P\zeta=(1-\zeta)+(1-P)\zeta$ and using $\|\mathcal F^*\|=1$. Neither reconstruction convention supplies a dilation graph estimate from norm capture alone.

## Chart transition

Where two complete slice parametrizations overlap, their physical coordinate change $U_\alpha U_\beta^*$ is unitary before fast compression. The compressed map

$$
L_{\alpha\beta}=J_\alpha^*U_\alpha U_\beta^*J_\beta
\tag{27}
$$

is generally only a contraction. Common support restrictions can be inserted when needed. In particular,

$$
\begin{aligned}
L_{\alpha\beta}L_{\beta\gamma}-L_{\alpha\gamma}
={}&-J_\alpha^*U_\alpha U_\beta^*(1-P_\beta)
U_\beta U_\gamma^*J_\gamma.
\end{aligned}
\tag{28}
$$

An ordinary transition cocycle therefore requires an additional statement that the intermediate fast range contains the transported range. Different ranks or slicing axes do not supply that statement. Their compressed transition need not be a pointwise scalar phase, and scalar line-bundle connection cancellation cannot simply be assumed. The exact ambient frame identities (20)--(26) do not require such an assumption.

The adapted vector fields also depend on the chart. In ambient notation their directional part is

$$
V_{{\rm ad},\alpha}=B_\alpha-\frac12T_\alpha
=X-\frac32T_\alpha.
\tag{29}
$$

Consequently the difference between two such fields is $-3(T_\alpha-T_\beta)/2$. A small off-block radius makes this coefficient small, but does not bound the associated first-order operator without a derivative estimate. Thus (19) alone does not glue the adapted dilations into one common ambient dilation.

## Domain

Start on smooth compact slow support inside a regular conic angular chart, with Schwartz fast dependence, and impose the ordinary residual block-gauge equivariance. The Gaussian section and its parameter derivatives are locally Schwartz, so all displayed differentiations and fast integrations by parts are valid there.

Ordinary dilation preserves a conic chart. The adapted flow also preserves its ordered block spectrum, since it scales $b$ positively. The commutators in (8), (11), and (24) extend as bounded decomposable operators whenever the displayed Gaussian variance is bounded on the angular support. The resulting intertwining identities then extend by the closed dilation graph norms. With only local variance bounds, retain compact angular localization and pass to larger regions only when the corresponding bounds are available.

The reconstruction estimate (23) needs only the Hilbert-space maps and the quadratic partition, not dilation-domain membership. The identities concerning angular cutoffs do not remove commutators of any separately introduced radial or off-block cutoff. No spectral atom or global norm retention follows from these frame identities alone.
