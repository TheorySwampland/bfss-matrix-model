# Potential endpoint and residual Yukawa energy

## Result

The actual pointwise potential endpoint leaves a large residual fermion Hamiltonian. The joint multiplier constraint does not remove that freedom. At an angular critical configuration, the Yukawa multiplier on each endpoint splits exactly into a small scalar and the unrestricted quadratic Hamiltonian on the orthogonal fermion coefficient space. At an arbitrary configuration, the entire coupling to the active potential frame has operator norm $O((Nd)^{-1/2})$, independently of the angle between the two frames.

There is an actual family demonstrating the limitation quantitatively while also satisfying the known lower-potential condition for the actual low core. For the four-block configurations from [the full potential-variance calculation](core-potential-variance.md#full-rank-configuration), take $N=8k$, $q=99/100$, and $x=3$. For all sufficiently large $N$, there is a full pointwise fermion subspace of dimension at least

$$
2^{32k^2-8}=2^{N^2/2-8}
$$

on which the centered potential variance vanishes exactly and

$$
\|(f+2x^3V)u\|\le Ch\|u\|,
\qquad x^6V>\frac{81}{8}+4.
$$

This is a full-fiber statement at actual BFSS configurations. It does not count physical angular sections or control their kinetic energy. In particular, it is not a construction of low spectral states. It shows that the joint multiplier constraint, even imposed more accurately than its present packet estimate and combined with the known radial lower-potential condition, cannot alone give a small count of pointwise potential saturation channels.

These are forty-fifth-batch direct derivations, pending independent review.

## Actual frame

Put

$$
d=N^2-1,\qquad h=d^{-1},\qquad s=\sqrt{d/N},\qquad
\delta=(Nd)^{-1/2},\qquad \delta/s=h.
\tag{1}
$$

At a unit angular configuration $n$, use the coefficient maps from [the potential-frame calculation](core-potential-frame-frequency.md#convention):

$$
E\xi=\left(\sum_i n_i^a\gamma^i\xi\right)_a,\qquad
b^{\mathrm{coef}}\xi=-\left(\sum_{i<j}[n_i,n_j]_{\mathfrak g}^a\gamma^{ij}\xi\right)_a,
\qquad B=s b^{\mathrm{coef}},
\qquad A=\sum_i\operatorname{ad}_{n_i}\otimes\gamma^i.
\tag{2}
$$

The superscript distinguishes the coefficient map from the even radial drift $b_\alpha$. The actual identities are

$$
\begin{gathered}
E^{\mathsf T}E=I_{16},\qquad B^{\mathsf T}B=2V I_{16},\qquad
E^{\mathsf T}B\text{ is skew},\qquad V=s^2v,\\
AE=-2B/s,\qquad AB=sG_v,\qquad
(G_v\xi)^a=\sum_i(\partial_{n_i^a}v)\gamma^i\xi,\\
f=\delta\mathcal J(A),\qquad
\mathcal J(M)=-\frac i4c^{\mathsf T}Mc,\qquad
[\mathcal J(M),c(z)]=-ic(Mz).
\end{gathered}
\tag{3}
$$

Here the derivative in $G_v$ is that of the homogeneous quartic polynomial before restriction to the sphere. The frame identities are proved in [the actual-frame calculation](core-potential-variance.md#actual-frame), and the two identities involving $A$ are the coefficient identities in [the scalar-force calculation](core-force-packet.md#actual-cartesian-charge).

The cross Gram matrix is generally nonzero. More explicitly,

$$
E^{\mathsf T}B=-3s\sum_{i<j<k}
\langle n_i,[n_j,n_k]_{\mathfrak g}\rangle\gamma^{ijk}.
\tag{4}
$$

Thus skewness must not be replaced by orthogonality of the two frames.

Suppose $V>0$, and set

$$
\nu=\sqrt{2V},\qquad F=B/\nu,\qquad M=E^{\mathsf T}F,
\qquad \mathcal W=\operatorname{span}_{\mathbb R}(\operatorname{im}E,\operatorname{im}F).
\tag{5}
$$

Then $M^{\mathsf T}=-M$, $\|M\|\le1$, and

$$
J(E\xi)=F\xi,\qquad J(F\xi)=-E\xi
\tag{6}
$$

defines an orthogonal complex structure on $\mathcal W$. Write $\dim_{\mathbb R}\mathcal W=2\kappa$. If exactly $m$ of the eight skew singular values $t_1,\ldots,t_8$ of $M$ equal one, then

$$
\kappa=16-m,\qquad 8\le\kappa\le16.
\tag{7}
$$

The even potential drifts are

$$
C_\alpha=c(Ee_\alpha),\qquad t_\alpha=c(Be_\alpha),\qquad
b_\alpha=-iC_\alpha t_\alpha,\qquad b_\alpha^2=\nu^2I.
\tag{8}
$$

Let $P_\sigma$, for $\sigma=\pm1$, be the common endpoint projection characterized by $b_\alpha P_\sigma=\sigma\nu P_\sigma$ for every label. It fixes the active Clifford vacuum of one sign on $\mathcal W$, and leaves the residual Clifford module on $\mathcal W^\perp$ unrestricted. Consequently

$$
\boxed{\dim\operatorname{Ran}P_\sigma=2^{8d-\kappa}.}
\tag{9}
$$

The full potential-variance kernel is $\operatorname{Ran}P_+\oplus\operatorname{Ran}P_-$. At $V=0$, all potential drifts vanish and the full fiber is the kernel instead.

## Residual decomposition

Let $P_{\mathcal W}$ denote the one-particle orthogonal projection and define

$$
A_\perp=(I-P_{\mathcal W})A(I-P_{\mathcal W}),\qquad
\lambda=\frac\delta4\operatorname{Tr}_{\mathcal W}
\bigl((P_{\mathcal W}AP_{\mathcal W})J\bigr).
\tag{10}
$$

The active vacuum has covariance $\langle c_i c_j\rangle=-i\sigma J_{ij}$ for distinct active indices. Quadratic terms containing one active and one residual factor have zero compression. This gives the exact endpoint compression

$$
\boxed{
P_\sigma fP_\sigma
=\bigl(\sigma\lambda+\delta\mathcal J(A_\perp)\bigr)P_\sigma.
}
\tag{11}
$$

There is no cross term between the two endpoints: a quadratic Clifford operator changes at most two active occupations, whereas the endpoints differ in all $\kappa\ge8$ occupations. In particular $P_+fP_-=0$.

The difference $A-A_\perp$ has rank at most $4\kappa\le64$ and operator norm at most $2\|A\|$. For every real skew matrix $D$, diagonalization into real two-dimensional rotation blocks gives $\|\mathcal J(D)\|=\|D\|_1/4$, with the same norm on a larger Clifford module. Therefore

$$
\boxed{
\|f-\delta\mathcal J(A_\perp)\|
\le32\delta\|A\|,\qquad
|\lambda|\le8\delta\|A\|.
}
\tag{12}
$$

The actual bound $\|A(n)\|\le6$ makes the first error $O(\delta)=O(h^{3/4})$, uniformly through all frame-angle degeneracies. The residual operator preserves both endpoints. Thus the entire Yukawa interaction involving the active potential frame is already smaller than the present order-$h^{7/16}$ joint-constraint tolerance. This observation does not assert that the remaining residual energy is small.

## Gradient correction

Write $G_{\nabla_S V}$ for the coefficient map constructed from the tangent gradient in the same manner as $G_v$. Homogeneity and (3) give

$$
AE=-a_*F,\qquad AF=a_*E+H,
\qquad
a_*=2\nu/s,\qquad H=\frac1{s\nu}G_{\nabla_SV}.
\tag{13}
$$

The Clifford contraction for a real coefficient vector gives

$$
H^{\mathsf T}H=g^2I_{16},\qquad
g=\frac{|\nabla_SV|}{s\nu}.
\tag{14}
$$

Set $F_\perp=F-EM$. Then

$$
F_\perp^{\mathsf T}F_\perp=I+M^2.
\tag{15}
$$

If $F_\perp\xi=0$, (13) implies $H\xi=0$: apply $A+a_*J$ to $F\xi=EM\xi$. Equation (14) therefore proves a useful actual restriction,

$$
\boxed{\|M\|=1\quad\Longrightarrow\quad\nabla_SV=0.}
\tag{16}
$$

This is one direction only. A critical configuration need not have a saturated cross Gram singular value.

There is also a quantitative version. Choose a unit eigenvector of $I+M^2$ with its smallest eigenvalue and apply $A+a_*J$ to its $F_\perp$ image. Equations (13)--(15) give

$$
\frac{|\nabla_SV|}{s\nu}
\le(\|A\|+a_*)\sqrt{1-\|M\|^2}.
\tag{16a}
$$

When $\gamma=1-\|M\|^2>0$, put

$$
D=A-\bigl(-a_*J P_{\mathcal W}+A_\perp\bigr).
\tag{17}
$$

It is skew, has zero residual-to-residual block, and satisfies $DE=0$, $DF_\perp=H$. Its restriction to $\mathcal W$ is consequently $H(I+M^2)^{-1}F_\perp^{\mathsf T}$. Hence

$$
\|D\|_{\mathrm{HS}}^2
\le2\|H(I+M^2)^{-1/2}\|_{\mathrm{HS}}^2
\le\frac{32g^2}{\gamma}.
\tag{18}
$$

Using its rank bound as in (12) proves the pointwise estimate

$$
\boxed{
\left\|
\bigl[f-\sigma\kappa h\nu-\delta\mathcal J(A_\perp)\bigr]P_\sigma
\right\|
\le\frac{8\sqrt2\,h|\nabla_SV|}{\nu\sqrt\gamma}.
}
\tag{19}
$$

At an angular critical point, (13) instead gives the exact identities $A|_{\mathcal W}=-a_*J$ and $A\mathcal W^\perp\subset\mathcal W^\perp$, with no frame-angle denominator. Thus

$$
\boxed{
\nabla_SV=0\quad\Longrightarrow\quad
fP_\sigma=
\bigl(\sigma\kappa h\nu+\delta\mathcal J(A_\perp)\bigr)P_\sigma.
}
\tag{20}
$$

On a region with $\nu\ge\nu_0>0$ and $\gamma\ge\gamma_0>0$, the actual packet force estimate gives an integrated bound for the error in (19), even though the pointwise endpoint projection need not preserve a form domain:

$$
\left\|\mathbf1_{\{\nu\ge\nu_0,\,\gamma\ge\gamma_0\}}
\bigl[f-\sigma\kappa h\nu-\delta\mathcal J(A_\perp)\bigr]P_\sigma u\right\|
\le C_{\nu_0,\gamma_0}h\sqrt{s^2\eta+s}.
\tag{21}
$$

Here $u$ is a normalized true compact packet vector for which [the angular force estimate](core-force-packet.md#result) applies. At mass energy the right side is $O(h^{7/8})$. Only a multiplication estimate is used after the packet force bound; no charge is applied to $P_\sigma u$.

## Actual family with residual multiplicity

Use $N=8k$ and the four-block family $n(q)$ from [the potential-variance construction](core-potential-variance.md#full-rank-configuration). Its eight separate spatial matrices have amplitude $A_q$, and its common ninth spatial matrix has amplitude $C_q$, where

$$
A_q^2=\frac{1-q}{N},\qquad C_q^2=\frac{2q}{N},\qquad
v(q)=\frac{(1-q)(1+3q)}{2N}\le\frac2{3N}.
\tag{22}
$$

For $0<q<1$, the estimate $\|\operatorname{ad}_X\|\le2\|X\|_{\mathrm{op}}$ and $\|\tau_i\|_{\mathrm{op}}=1/\sqrt2$ give

$$
\|A(n(q))\|
\le\sqrt2(8A_q+C_q)
=\frac{K(q)}{\sqrt N},
\qquad K(q)=8\sqrt{2(1-q)}+2\sqrt q.
\tag{23}
$$

Fix $q_0=99/100$. Then $K_0=K(q_0)=(4\sqrt2+\sqrt{99})/5<16/5$. All constants below are independent of $N$.

The actual coefficient identity $\|A(n)\|_{\mathrm{HS}}^2=32N$ holds at every unit angular configuration. Removing the active frame loses at most $64\|A\|^2$ from its squared Hilbert--Schmidt norm:

$$
\|A_\perp\|_{\mathrm{HS}}^2\ge32N-64\|A\|^2.
\tag{24}
$$

Let $\mu_j\ge0$ be the positive rotation frequencies of $A_\perp$. The residual quadratic Hamiltonian has spectrum

$$
\operatorname{spec}\bigl(\delta\mathcal J(A_\perp)\bigr)
=\left\{\sum_j\epsilon_j a_j:\epsilon_j\in\{-1,1\}\right\},
\qquad a_j=\delta\mu_j/2.
\tag{25}
$$

Its positive endpoint $M_\perp=\sum_j a_j=\delta\|A_\perp\|_1/4$ obeys

$$
\begin{aligned}
M_\perp
&\ge\frac\delta{4\|A\|}
\bigl(32N-64\|A\|^2\bigr)\\
&\ge\frac{8N}{K_0\sqrt d}-\frac{16K_0}{N\sqrt d}\\
&\ge\frac52\frac N{\sqrt d}-\frac{256}{5N\sqrt d}
\ge2
\end{aligned}
\tag{26}
$$

for $N=8k\ge16$. The largest $a_j$ is at most $K_0/(2N\sqrt d)=O(h)$. Starting with all negative signs in (25) and changing signs one at a time gives an increasing sequence from $-M_\perp$ to $M_\perp$ whose consecutive gaps are at most $2\max_j a_j$. Every number in that interval is therefore within $\max_j a_j$ of a residual eigenvalue.

At $q=q_0$ and $x=3$, the actual scaled potential and the required residual spectral target obey

$$
\begin{gathered}
V_N=\frac{397}{20000}\frac d{N^2},\qquad
x^3\nu^2=54V_N=\frac{10719}{10000}\frac d{N^2}<\frac{11}{10},\\
x^6V_N=729V_N=\frac{289413}{20000}\frac d{N^2}
>\frac{81}{8}+4\qquad(N\ge8).
\end{gathered}
\tag{27}
$$

Thus the known necessary lower-potential condition $x^6V\gtrsim81/8$ holds with a fixed margin. Moreover (12) and (23) give $\lambda=O(h)$ and leakage of $f$ out of an endpoint of order $h$. The target $-x^3\nu^2-\sigma\lambda$ lies strictly inside the interval in (26) for all sufficiently large $N$. Choose a residual eigenvalue within $O(h)$ of that target and tensor its eigenvector with the active endpoint vacuum. Equations (11)--(12) then give

$$
S_bu=0,\qquad
\|(f+x^3\nu^2)u\|\le Ch\|u\|,
\qquad S_b=\nu^2-\overline b^{\,2}.
\tag{28}
$$

This construction has a large exact multiplicity. The common color centralizer of all nine matrices is the traceless part of four copies of $I_2\otimes\operatorname{Herm}(k)$, of real dimension $4k^2-1$. Its tensor product with the sixteen-dimensional real spinor space lies in $\ker A$ and is orthogonal to both frame ranges. Thus it supplies $16(4k^2-1)$ real residual Clifford zero modes. All operators in (28) act trivially on this factor. The selected residual eigenvector can consequently be tensored with its entire Clifford module, proving

$$
\boxed{
\begin{gathered}
\exists\ \mathcal U_\sigma(q_0)\subset\operatorname{Ran}P_\sigma,
\qquad \dim\mathcal U_\sigma(q_0)\ge2^{32k^2-8},\\
\|(f+2x^3V)u\|\le Ch\|u\|\quad
(u\in\mathcal U_\sigma(q_0),\ x=3),\qquad
x^6V>\frac{81}{8}+4.
\end{gathered}
}
\tag{29}
$$

This is an operator-norm statement on the displayed subspace, not merely a separate expectation estimate for chosen vectors.

At $q=1/3$, each occupied color block is an isotropic Pauli triple with $A_q=C_q$. Directly summing its double brackets gives $\nabla v=4v n$, so this configuration is angular-critical. Its skew singular values are $1,1/2,1/2,1/2,1/2,0,0,0$; consequently $\kappa=15$ and the exact scalar in (20) is $\sigma15h\nu$. The general construction above does not require this critical value.

For comparison, the same spectral-net argument also works at $x=1/2$ throughout a fixed neighborhood of $q=1/3$: there $K(q)\le12$, $M_\perp\ge1/2$ for large $N$, and $x^3\nu^2<1/6$. That small-radius version has $x^6V<1/96$ and falls inside the excluded region of the actual low core. The choice in (27) is what makes the present family compatible with its lower-potential condition.

## Variance gap and scope

For completeness, the pointwise endpoint geometry has an explicit gap. Let

$$
w=\min\{1+t_j,1-t_j:1\pm t_j>0\}.
\tag{30}
$$

The full mean-potential spectrum from [the Clifford block calculation](core-potential-variance.md#mean-drift-spectrum) gives the smallest positive eigenvalue of $S_b$ as

$$
g_b=\nu^2\left(\frac w4-\frac{w^2}{64}\right).
\tag{31}
$$

In a region with $\gamma\ge\gamma_0>0$ and $\nu\ge\nu_0>0$, this supplies a fixed pointwise bound on the component outside the two endpoints. It leaves each endpoint's residual multiplicity untouched. In the actual family, $w=1-t(q)$ off $q=1/3$, with

$$
t(q)^2=\frac{9q(1-q)}{1+3q},\qquad
1-t(q)\sim\frac94(q-1/3)^2.
\tag{32}
$$

Thus the positive gap in a punctured neighborhood is of order $(q-1/3)^2$, while the analogous small-radius endpoint spaces still satisfy the stronger joint constraint. At the critical value an additional frequency becomes zero and joins the endpoint; the gap above the enlarged kernel is a different quantity. At the chosen value $q_0=99/100$, both $\nu$ and $w$ have positive lower bounds independent of $N$, so (29) holds even with a fixed positive variance gap above the two endpoint spaces.

The centralizer acts nontrivially on its zero-mode Clifford module. Its full dimension in (29) is not a count of stabilizer-invariant vectors. No passage to gauge-invariant angular sections, no control of derivatives of the endpoint projection, and no kinetic or radial trial estimate is made. The active kinetic constraints can still remove these pointwise channels. The new conclusion is the precise residual algebra that such a differential restriction must use: potential saturation, the current joint multiplier constraint, and the known radial lower-potential condition together still leave a large pointwise fiber.

The separate [stabilizer continuation](core-stabilizer-endpoint.md) proves a smaller but still growing invariant family at the same configuration: at least $2^{24}k^{32}$ vectors invariant under the connected stabilizer retain (28). It does not supply the missing angular-section kinetic control.
