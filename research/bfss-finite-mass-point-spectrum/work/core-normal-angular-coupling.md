# Complete angular coupling at the four-block endpoint

## Result

The actual four-block frame has thirty-two charge directions orthogonal to every free derivative inside its potential endpoint. They also annihilate the radial and potential sources. In these directions the complete angular connection, including all color components outside the centralizer, reduces to an explicit quadratic fermion multiplier. For the positive endpoint sign and a negative compressed Yukawa band, its sum of squares has a strictly positive lower bound of order $h$. Thus the other angular derivatives cannot remove this source in that sign.

The statement is at the actual unit configuration $n=n(99/100)$, with $N=8k$, and at radius $x$ in a fixed compact subset of $(0,\infty)$. Write

$$
\begin{gathered}
d=N^2-1,\quad h=d^{-1},\quad s=\sqrt{d/N},\quad
\delta=(Nd)^{-1/2}=hs,\\
\nu_N=\sqrt{2V(n)}=\nu_*\frac{\sqrt d}{N},\qquad
\nu_*=\frac{\sqrt{397}}{100},\qquad
t=\sqrt{\frac{891}{39700}}.
\end{gathered}
\tag{1}
$$

Let $P_\sigma(n)$ be the exact endpoint projection, with sign $\sigma=\pm1$. For every differentiable endpoint section $P_+\psi=\psi$ whose value at $n$ satisfies

$$
\langle\psi,f(n)\psi\rangle\le-\frac12\|\psi\|^2,
\tag{2}
$$

the actual sixteen supercharges obey the pointwise bound

$$
\boxed{
\sum_{\alpha=1}^{16}\|Q_\alpha\psi\|^2
\ge
\frac{\eta_*}{4x^2\nu_*(1+t)}h\|\psi\|^2
-C_xh^2\|\psi\|^2,
\qquad
\eta_*=192-\frac{288\sqrt2}{5}>0.
}
\tag{3}
$$

Every endpoint-compatible first derivative is allowed in (3), including all physical gauge-orbit derivatives and all other angular derivatives. The result therefore strengthens the preceding [normal-source bound](core-normal-charge-spectrum.md), which still allowed compensation by the other forced angular terms.

The spectral condition here is a pointwise Yukawa condition. More precisely, let $f_\sigma=P_\sigma fP_\sigma$ act on $\operatorname{Ran}P_\sigma$. Condition (2) holds throughout its actual spectral subspace $\mathbf1_{(-\infty,-1/2]}(f_+)$. It also follows from the tuned estimate $\|(f+54V_N)\psi\|\le Ch\|\psi\|$ in [the invariant endpoint construction](core-stabilizer-endpoint.md), because $54V_N\longrightarrow1.0719$. Thus (3) applies to that entire positive-sign invariant family at $x=3$. This is not a spectral band of the global or Dirichlet Hamiltonian.

For $\sigma=-1$ the same exact multiplier reduction holds, but the sign of its Yukawa term is reversed. The complete compressed operator family has no pure Gaussian common kernel, for either sign, by the one-particle argument below. A general non-Gaussian common kernel and a rank-uniform positive lower bound on the negative branch remain unresolved. In particular the reversed product of an operator and its adjoint is not substituted for the square dictated by the charge equation.

These are forty-eighth-batch direct derivations, pending independent review. No Spin(9) singlet or fermion-parity restriction is imposed. The pointwise result has not been transferred to an actual approximate spectral packet or to a fixed neighborhood of this high-symmetry configuration.

## Actual free angular symbol

Let $p_a=2a-1$, $q_a=2a$, $1\le a\le4$, and normalize the twelve Pauli color directions as $e_{a\ell}=k^{-1/2}(\tau_\ell\otimes I_k)$ in their occupied blocks. Put

$$
u=\sqrt{\frac{1-q}{8}},\qquad w=\frac{\sqrt q}{2},\qquad
v=\sqrt{\frac{q}{2(1+3q)}},\qquad
z=\sqrt{\frac{1-q}{4(1+3q)}}.
\tag{4}
$$

In the Pauli orientation of the original construction, the actual coefficient frames are

| Color direction | $E$ | $F=B/\nu$ |
| --- | --- | --- |
| $e_{a1}$ | $u\gamma_{p_a}$ | $-v\gamma_{q_a9}$ |
| $e_{a2}$ | $u\gamma_{q_a}$ | $v\gamma_{p_a9}$ |
| $e_{a3}$ | $w\gamma_9$ | $-z\gamma_{p_aq_a}$ |

Both frames vanish in every other color direction. Consequently

$$
M=E^{\mathsf T}F=-\frac t4\sum_{a=1}^{4}\gamma_{p_aq_a9},
\qquad H=I-i\sigma M,
\qquad U=E+i\sigma F.
\tag{5}
$$

For a real configuration direction $Z$, define $D_Z\xi=(\sum_i Z_i^a\gamma_i\xi)_a$ and

$$
L_Z=U^{\mathsf T}D_Z=E^{\mathsf T}D_Z+i\sigma F^{\mathsf T}D_Z.
\tag{6}
$$

Let $a_\alpha=c(Ue_\alpha)$, so $a_\alpha P_\sigma=0$ and $\{a_\alpha,a_\beta^*\}=4H_{\alpha\beta}$. If $\eta_Z=P_\sigma\partial_Z\psi$ is an arbitrary derivative inside the endpoint, its one-active-excitation contribution is exactly

$$
\boxed{
(1-P_\sigma)c(D_Ze_\alpha)\eta_Z
=\frac12\sum_{\beta,\gamma}
a_\beta^*(H^{-1})_{\beta\gamma}(L_Z)_{\gamma\alpha}\eta_Z.
}
\tag{7}
$$

This follows by applying $a_\beta$ to the left side: its scalar anticommutator with $c(D_Ze_\alpha)$ is $2(L_Z)_{\beta\alpha}$. Any component outside the active space preserves the endpoint and disappears from (7).

The table shows that the three-form part of every $L_Z$ is supported on the twenty-eight triples containing $9$, and the twenty-four triples without $9$ that contain one complete pair $(p_a,q_a)$. Define the remaining set

$$
\mathcal C=
\{\gamma_{ijk}:i,j,k\in\{1,\ldots,8\},
\ i,j,k\text{ belong to three different pairs }(p_a,q_a)\}.
\tag{8}
$$

It contains $\binom43 2^3=32$ real skew matrices. Clifford trace orthogonality gives, for every real or complex direction $Z$,

$$
\operatorname{Tr}(C^*L_Z)=0,\qquad
\operatorname{Tr}(C^*H)=0
\qquad(C\in\mathcal C).
\tag{9}
$$

The first identity separately kills the $E$ and $F$ contributions. It uses all coordinate directions, not a restriction to centralizer directions or to a gauge slice.

## True charge cokernel

For $C\in\mathcal C$, define the map from the endpoint fiber to the sixteen-component charge fiber

$$
(X_C\zeta)_\alpha=\sum_\beta a_\beta^*C_{\beta\alpha}\zeta.
\tag{10}
$$

Equations (7) and (9) imply that $X_C^*$ annihilates every free endpoint derivative. They also imply that it annihilates the common radial coefficient $(a_\alpha^*\eta)_\alpha$ and the potential charge, which has the same form. These are orthogonality statements in the actual fermion Hilbert space; the nonorthogonal active frame has not been replaced by an orthogonal one.

Indeed the exact Gram matrix is

$$
X_C^*X_D=4\operatorname{Tr}(C^*HD)I,
\qquad
64(1-t)I\le (X_C^*X_D)_{C,D\in\mathcal C}
\le64(1+t)I.
\tag{11}
$$

Here $\operatorname{Tr}(C^*D)=16\delta_{CD}$. In particular for any charge array $q=(q_\alpha)_\alpha$,

$$
\sum_{C\in\mathcal C}\|X_C^*q\|^2
\le64(1+t)\sum_\alpha\|q_\alpha\|^2.
\tag{12}
$$

The previous centralizer normal source contributes $12h\mathcal J_r(C)\psi/x$ to each such contraction. The next calculation includes every other forced angular contribution before taking a lower bound.

## Complete forced source

Let $A=A(n)=\sum_i\operatorname{ad}_{n_i}\otimes\gamma_i$ and lift $C$ to $\widehat C=I_{\mathfrak{su}(N)}\otimes C$ on the full real fermion coefficient space. Write

$$
J_C=\mathcal J(\widehat C),\qquad
\mathcal J(D)=-\frac i4c^{\mathsf T}Dc,
\qquad f=\delta\mathcal J(A).
\tag{13}
$$

The full Clifford vector $c$ in (13) includes all diagonal and off-diagonal color directions. The endpoint section equation $a_\beta\psi=0$ gives

$$
P_\sigma a_\beta Q_\alpha\psi
=P_\sigma\{a_\beta,Q_\alpha\}\psi.
\tag{14}
$$

In the $C$ contraction, its differential principal symbol vanishes by (9), as do the potential term and radial terms. Only the derivative of the actual annihilator coefficient remains.

For clarity, the required coefficient calculation can be done before any endpoint compression. With $j=(i,a)$ denoting a Cartesian coordinate, put $E_j\xi=e_a\otimes\gamma_i\xi$ and $G_j\xi=[e_a,n_i]_{\mathfrak g}\otimes\xi$. Differentiating the actual quadratic potential coefficient gives

$$
B'_j=-s(AE_j+G_j).
\tag{15}
$$

It follows either by direct differentiation of $B=-s\sum_{i<k}[n_i,n_k]\gamma_{ik}$, or by differentiating $AE=-2B/s$ and using $A_jE=AE_j+2G_j$. Since $C$ has Clifford degree three, $\sum_i\gamma_iC\gamma_i=-3C$. The two sums in (15) therefore give

$$
\begin{aligned}
\sum_{j,\alpha,\beta}C_{\beta\alpha}
c(E_je_\alpha)c(AE_je_\beta)
&=-\frac32c^{\mathsf T}[\widehat C,A]c,\\
\sum_{j,\alpha,\beta}C_{\beta\alpha}
c(E_je_\alpha)c(G_je_\beta)
&=\frac12c^{\mathsf T}[\widehat C,A]c.
\end{aligned}
\tag{16}
$$

These retain both the diagonal and off-diagonal color terms. The derivative of $F=B/\nu$ has in addition a term $-F\,d\log\nu$. After compression its contraction vanishes by the two separate orthogonality identities in (9): for an arbitrary coefficient direction $D_Z$, the compressed product with the active frame $F$ is $D_Z^{\mathsf T}F+i\sigma D_Z^{\mathsf T}E$. The radial corrections from restricting to the sphere vanish for the same reason, using $C\perp I,M$.

The derivative of $E$ contributes $3P_\sigma c^{\mathsf T}\widehat CcP_\sigma$, and (16) gives the complete derivative of $F$. Substituting in (14), including the angular factor $x^{-1}$, proves

$$
\boxed{
X_C^*(Q_\alpha\psi)_\alpha
=\frac1xP_\sigma
\left[12hJ_C-\frac{4\sigma}{\nu_N}[J_C,f]\right]
P_\sigma\psi
=\frac{4h}{x}P_\sigma K_CP_\sigma\psi,
}
\tag{17}
$$

where

$$
\boxed{
K_C=3J_C+i\sigma\frac{s}{\nu_N}
\mathcal J([\widehat C,A]).
}
\tag{18}
$$

The equivalence uses $[\mathcal J(C),\mathcal J(A)]=-i\mathcal J([C,A])$ and $\delta=hs$. Formula (17) is independent of every allowed first derivative of the endpoint section. Its second term is the contribution that would be missed by retaining only the centralizer normal source.

## Exact square and its sign

Split the actual Yukawa multiplier as

$$
A=A_8+A_9,\qquad
A_8=\sum_{i=1}^{8}\operatorname{ad}_{n_i}\otimes\gamma_i,
\qquad A_9=\operatorname{ad}_{n_9}\otimes\gamma_9,
\qquad f_j=\delta\mathcal J(A_j)\quad(j=8,9).
\tag{19}
$$

Thus $f=f_8+f_9$. A grade-three $C\in\mathcal C$ commutes with $\gamma_i$ when its triple contains $i$, and its double commutator with $\gamma_i$ is $-4\gamma_i$ otherwise. Each $i\le8$ belongs to twelve of the thirty-two triples, whereas $9$ belongs to none. Consequently

$$
\sum_{C\in\mathcal C}
[\widehat C,[\widehat C,A]]=-80A_8-128A_9.
\tag{20}
$$

All $J_C$ and $\mathcal J([\widehat C,A])$ are Hermitian. Expanding the square in its required order and using their Clifford commutator gives the exact full-fiber identity

$$
\boxed{
\sum_{C\in\mathcal C}K_C^*K_C
=9\sum_CJ_C^2
+\frac{s^2}{\nu_N^2}\sum_C\mathcal J([\widehat C,A])^2
-\frac{\sigma}{h\nu_N}(240f_8+384f_9).
}
\tag{21}
$$

The last term has this sign for $K_C^*K_C$. The opposite product $K_CK_C^*$ reverses it and is not the operator imposed by (17).

## Uniform endpoint compression error

The loss in compressing (21) is a bounded operator column, uniformly in rank. This follows from the finite active coefficient space, rather than a bound on the exponentially large fermion dimension.

At $q=99/100$, the actual one-particle estimate is

$$
\|A(n)\|\le\frac{K_q}{\sqrt N},\qquad
K_q=8\sqrt{2(1-q)}+2\sqrt q<\frac{16}{5},
\qquad \frac{s}{\nu_N}=\frac{\sqrt N}{\nu_*}.
\tag{22}
$$

Set $M_0=3+2K_q/\nu_*$. The complex skew one-particle matrix

$$
Z_C=3\widehat C+i\sigma(s/\nu_N)[\widehat C,A]
\tag{23}
$$

has real and imaginary operator norms whose sum is at most $M_0$. Let $\pi_\perp$ project onto the complement of the thirty-two-dimensional active coefficient space. The real and imaginary parts of $Z_C-\pi_\perp Z_C\pi_\perp$ each have rank at most sixty-four and operator norm at most twice that of the corresponding part of $Z_C$. The real skew trace-norm bound $\|\mathcal J(D)\|\le\|D\|_1/4$, applied separately to these two parts, yields

$$
\|\mathcal J(Z_C-\pi_\perp Z_C\pi_\perp)\|
\le32M_0.
\tag{24}
$$

The residual quadratic operator $\mathcal J(\pi_\perp Z_C\pi_\perp)$ preserves the endpoint. Therefore

$$
\boxed{
\sum_{C\in\mathcal C}
\|(I-P_\sigma)K_CP_\sigma\psi\|^2
\le E_0\|\psi\|^2,
\qquad E_0=32(32M_0)^2.
}
\tag{25}
$$

This explicit constant is deliberately coarse but independent of $N$. Orthogonality of the compression gives

$$
\sum_C\|P_\sigma K_CP_\sigma\psi\|^2
\ge\sum_C\|K_C\psi\|^2-E_0\|\psi\|^2
\qquad(P_\sigma\psi=\psi).
\tag{26}
$$

No relative approximation to a small vector and no invariance of a Hamiltonian spectral window is used.

## Positive endpoint in the negative Yukawa band

The first eight configuration matrices have total squared norm $1-q$. The established full Yukawa bound for any coefficient vector, $\|f(Y)\|\le4\sqrt2|Y|$, thus gives

$$
\|f_8\|\le4\sqrt{2(1-q)}=\frac{2\sqrt2}{5}.
\tag{27}
$$

For a vector satisfying (2),

$$
\begin{aligned}
\langle\psi,(240f_8+384f_9)\psi\rangle
&=384\langle\psi,f\psi\rangle
-144\langle\psi,f_8\psi\rangle\\
&\le-\left(192-\frac{288\sqrt2}{5}\right)\|\psi\|^2
=-\eta_*\|\psi\|^2.
\end{aligned}
\tag{28}
$$

Taking $\sigma=+1$ in (21), retaining its two nonnegative sums, and then using (26), gives

$$
\sum_C\|P_+K_CP_+\psi\|^2
\ge\left(\frac{\eta_*}{h\nu_N}-E_0\right)\|\psi\|^2.
\tag{29}
$$

Finally (12) and (17) imply

$$
\begin{aligned}
\sum_\alpha\|Q_\alpha\psi\|^2
&\ge\frac{h^2}{4x^2(1+t)}
\sum_C\|P_+K_CP_+\psi\|^2\\
&\ge\left[
\frac{\eta_*}{4x^2\nu_N(1+t)}h
-\frac{E_0}{4x^2(1+t)}h^2
\right]\|\psi\|^2.
\end{aligned}
\tag{30}
$$

Since $\nu_N\le\nu_*$, this proves (3), with $C_x=E_0/[4x^2(1+t)]$.

The pointwise band in the result can be read directly from the exact compressed Yukawa decomposition

$$
f_\sigma=\sigma\lambda+\delta\mathcal J(A_\perp)
\quad\text{on }\operatorname{Ran}P_\sigma.
\tag{31}
$$

The previously selected invariant residual eigenvalue obeys $\sigma\lambda+\delta\mathcal J(A_\perp)=-54V_N+O(h)$, uniformly on its centralizer zero-mode multiplicity. This lies below $-1/2$ for all sufficiently large rank. Thus the endpoint subspace used in that construction is covered, with its actual stabilizer invariance and both residual parities retained. The full $f$ has an additional active coupling of order $h$, but its expectation on an endpoint vector is exactly that of $f_\sigma$, so it causes no error in (28).

## Remaining negative endpoint

Equation (17) gives a finite quadratic-fermion problem for the negative branch as well. A vanishing complete charge would require

$$
P_-K_CP_-\psi=0\qquad(C\in\mathcal C).
\tag{32}
$$

The undeformed matrices in $\mathcal C$ generate all of $\mathfrak{so}(16)$. For instance two triples sharing two indices generate a two-form, then their brackets generate all three-forms without $9$; disjoint triples and Clifford duality supply the remaining generators. The ordinary collective Spin(16) action has no invariant vector when the number of color copies is odd, since its central element $-1$ acts as $-I$. Both $d$ and the centralizer dimension $4k^2-1$ are odd.

That observation alone does not solve (32). The matrices $Z_C$ in (23) are an $A$-dependent complex deformation, and their endpoint compressions need not carry the same compact Lie algebra representation. In the negative branch, the Yukawa contribution in (21) has the unfavorable sign on the band (2). The following one-particle argument excludes a pure Gaussian common vacuum, but a non-Gaussian entangled common kernel has neither been constructed nor excluded. The normal centralizer generators cannot be isolated by simply discarding the other color components in (17).

## No Gaussian common kernel

A second exact result applies to both signs, without the Yukawa band condition. The complete compressed family in (32) has no nonzero pure Gaussian common kernel. Here a pure Gaussian residual vector means one whose complex Clifford annihilator is a maximal isotropic subspace of the residual one-particle coefficient space. This includes either fermion parity. The proof is algebraic and does not give a rank-uniform lower bound for vectors close to Gaussian states.

Write $P_W$ for the active one-particle projection and $R=I-P_W$. Put

$$
\widehat A=\frac{s}{\nu_N}A,\qquad
D_C=R\bigl(3\widehat C+i\sigma[\widehat C,\widehat A]\bigr)R,
\qquad
S=\sum_{C\in\mathcal C}D_C^2.
\tag{33}
$$

These $D_C$ are complex skew matrices on the residual coefficient space. The corresponding compressed quadratic operators have the form

$$
P_\sigma K_CP_\sigma
=\mathcal J(D_C)+\kappa_C I
\quad\text{on the residual Clifford module}.
\tag{34}
$$

The scalar $\kappa_C$ comes from the active vacuum. If a pure Gaussian vector $\psi$ were killed by every operator in (34), its annihilator plane $\mathcal L=\{z:c(z)\psi=0\}$ would satisfy

$$
D_C\mathcal L\subset\mathcal L\qquad(C\in\mathcal C).
\tag{35}
$$

Indeed $[\mathcal J(D_C),c(z)]=-ic(D_Cz)$, while the scalar in (34) disappears from this commutator. Thus it is enough to rule out a common invariant maximal isotropic plane for the one-particle matrices $D_C$.

Let $\mathcal Z=\mathfrak h\otimes\mathbb C^{16}$ denote the centralizer coefficient space. It has color multiplicity $r=4k^2-1$, lies in the residual space, and is killed by $A$. On this space $D_C=3\widehat C$, so

$$
S|_{\mathcal Z}=-288I.
\tag{36}
$$

On its orthogonal complement the Hermitian part of $S+288I$ is strictly positive. The useful exact identity on the whole residual space is

$$
\boxed{
\operatorname{Herm}(S+288I)
=9\sum_C(P_W\widehat C R)^*(P_W\widehat C R)
+\sum_C\bigl(R[\widehat C,\widehat A]R\bigr)^*
\bigl(R[\widehat C,\widehat A]R\bigr).
}
\tag{37}
$$

To prove it, set $B_C=R\widehat C R$ and $T_C=R[\widehat C,\widehat A]R$. Both are real skew and hence skew-adjoint. The mixed term $3i\sigma(B_CT_C+T_CB_C)$ in $D_C^2$ is anti-Hermitian. Also

$$
B_C^2=-R+(P_W\widehat C R)^*(P_W\widehat C R),
\qquad -T_C^2=T_C^*T_C.
\tag{38}
$$

Summing the thirty-two copies proves (37).

The strictness assertion can be proved on the actual color decomposition. Before endpoint removal, there are the centralizer coefficients, four Pauli-adjoint blocks of real dimension $48$ with multiplicity $k^2-1$, six off-diagonal block-pair coefficients of real dimension $128$ with multiplicity $k^2$, and the scalar Pauli coefficient space of dimension $192$. Removing the active space changes only the last summand, leaving dimension $160$. These dimensions add to $16d-32$, the complete residual coefficient dimension. The color and spatial labels in this decomposition are preserved by $\widehat C$ and $A$; only the active projection mixes the twelve scalar Pauli color directions.

On an uncompressed Pauli-adjoint or off-diagonal block, suppose $[\widehat C,\widehat A]z=0$ for all $C$. Write $T_i=(s/\nu_N)\operatorname{ad}_{n_i}\otimes\gamma_i$. Since a triple $I$ in (8) commutes with $\gamma_i$ for $i\in I$ and anticommutes otherwise, this condition is equivalent to

$$
\sum_{i\notin I}T_i z=0
\quad\text{for all triples }I\text{ in (8)}.
\tag{39}
$$

Comparing the two choices inside any pair shows that $T_{p_a}z=T_{q_a}z$. Comparing the omitted pair then gives a common value $T_i z=v$ for every $i\le8$, with $T_9z=-5v$. A Pauli-adjoint block is acted on by only one of the four separate Pauli pairs; an off-diagonal block pair is acted on by only two. Thus at least one of these $T_i$ vanishes identically on each block, forcing $v=0$. All color commutators $\operatorname{ad}_{n_i}z$ then vanish. These color blocks contain no common centralizer component, so $z=0$. The second positive sum in (37) is therefore strictly positive on these blocks.

On the remaining $160$-dimensional scalar Pauli block, the first sum in (37) is already strictly positive. To see this, suppose $v\perp W$ and $P_W\widehat C v=0$ for every $C$. Write its twelve spinor components as $v_{a\ell}$ and define

$$
z_{a1}=u\gamma_{p_a}v_{a1},\qquad
z_{a2}=u\gamma_{q_a}v_{a2},\qquad
z_{a3}=w\gamma_9v_{a3}.
\tag{40}
$$

The conditions $E^{\mathsf T}v=0$ and $E^{\mathsf T}\widehat C v=0$ imply that the sum of the three chosen $z_{a1}$ or $z_{a2}$ is zero for every triple in (8). Comparing choices within a pair and then comparing omitted pairs forces all eight of $z_{a1},z_{a2}$ to vanish, hence $v_{a1}=v_{a2}=0$.

Set $y_a=\gamma_{p_aq_a}v_{a3}$. The remaining equations $F^{\mathsf T}v=0$ give $\sum_a y_a=0$. If a triple omits pair $b$, the corresponding $F^{\mathsf T}\widehat C v=0$ is

$$
C\left(2y_b-\sum_a y_a\right)=0.
\tag{41}
$$

It follows that every $y_b$, and hence every remaining component of $v$, vanishes. This proves the claimed strictness without a matrix-rank computation.

Consequently $S+288I$ is invertible on the complement of $\mathcal Z$, while $S=-288I$ on $\mathcal Z$. The spectral projection onto this isolated generalized eigenspace is a polynomial in $S$ at each finite rank. Any plane satisfying (35) is invariant under that projection and therefore splits as

$$
\mathcal L=(\mathcal L\cap\mathcal Z)
\oplus(\mathcal L\cap\mathcal Z^\perp).
\tag{42}
$$

The two coefficient spaces are orthogonal and nondegenerate for the complex bilinear Clifford form. If $\mathcal L$ were maximal isotropic, its component in $\mathcal Z$ would have to be maximal isotropic there, with dimension $8r$.

But the matrices in $\mathcal C$ generate the full $\mathfrak{so}(16)$ on that component. Its standard sixteen-dimensional complex representation occurs with multiplicity $r$. Every invariant subspace consequently has the form $\mathbb C^{16}\otimes M_0$ for a color-multiplicity subspace $M_0\subset\mathbb C^r$. Isotropy requires $M_0$ to be isotropic for its nondegenerate symmetric color form, and hence

$$
\dim(\mathcal L\cap\mathcal Z)
\le16\lfloor r/2\rfloor<8r
\qquad(r=4k^2-1\text{ odd}).
\tag{43}
$$

This contradicts maximal isotropy and proves the Gaussian exclusion. It holds on the full residual fiber and therefore also for Gaussian vectors invariant under the actual stabilizer. It does not exclude a common kernel consisting of non-Gaussian entangled fermion vectors, and it provides no uniform distance or spectral estimate for approximately Gaussian vectors.

## Scope of the pointwise constraint

At the configuration considered here, (30) holds after allowing an arbitrary endpoint-compatible first derivative. The radial derivative, every free angular derivative, and the entire forced endpoint connection have all been included. Thus no choice of such a first derivative removes the positive-sign source in the stated Yukawa band.

The thirty-two cokernel directions arise from the twelve-color Pauli support in the displayed frame. Their exact orthogonality has not been asserted at a generic neighboring configuration. Without a bound on derivatives, a small change in the principal symbol can act on a large first derivative; the pointwise inequality is therefore not automatically a uniform neighborhood estimate. Nor does the present proof turn a small endpoint variance of a true packet into an approximation by a differentiable exact endpoint section. A spectral exclusion would require those additional controls, in addition to resolving or otherwise bypassing the negative branch.

The subsequent [endpoint kernel and stability result](core-endpoint-kernel.md) excludes a common kernel for general entangled residual vectors in both endpoint signs at this configuration. The negative-sign gap still has no effective bound uniform in rank. That result also supplies an exact defect identity and a positive-sign strong stability estimate for actual sections; transferring it to a spectral packet requires explicit control of $Q_\alpha(a_\beta u)$ and the transverse geometric terms $\beta h\nabla u$ and $\beta u$.
