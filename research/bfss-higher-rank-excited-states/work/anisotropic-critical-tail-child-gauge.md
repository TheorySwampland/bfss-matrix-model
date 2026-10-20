# Fast-child gauge on a shrinking critical tail

This note proves a conditional mixed-derivative estimate for the child-dependent part of the actual outgoing-tail connection. It uses the original child phase and retains the exact actual clock. The estimate is suitable for a bootstrap with finite radial, child-phase, and dispersion-removed transverse variation norms; it does not assume that those variations already converge to their frozen values.

The connection and exact coordinate equation are those of the [tail-interface note](anisotropic-critical-tail-interface.md). The frozen Floquet factor and logarithm metric are taken from the [stable-flight construction](anisotropic-critical-stable-flight.md). The [frozen Fourier–Schur metric result](anisotropic-frozen-metric-derivative.md) is accepted without rechecking it.

The result below controls the fast-child gauge, its endpoint maps, the remaining mean micromotion connection, and the transformed nonlinear coefficient. It leaves the actual dispersion difference and the radial variation bootstrap to the full tail argument.

## Domain and fixed convention

Use intrinsic radius $r=e/a$, original child angle $\beta=\alpha\theta$, and abbreviate

$$
\kappa=\widehat\kappa_n,\qquad
S=\mathcal S_n\asymp\kappa^2,\qquad
y=r-r_n,\qquad
y_0=M\kappa,\qquad h=\kappa^p.
\tag{1}
$$

Here $M$ is sufficiently large and fixed, and initially $0<p<1$. The condition $p>2/3$ will enter only when the mean micromotion connection is integrated. The tail is $y_0\le y\le h$.

Write

$$
B(r)=b(r)\mathsf J+\mathsf S(r),\qquad
\mathsf J=\begin{pmatrix}0&1\\-1&0\end{pmatrix},
\qquad
\omega(r)=\sqrt{b(r)^2-\|\mathsf S(r)\|^2}>0.
$$

On this outgoing tail, $b>0$, $\omega\asymp y$, and the accepted metric is

$$
Q(r)=
\frac{I-\mathsf J\,\mathsf S(r)/b(r)}
{\sqrt{1-\|\mathsf S(r)/b(r)\|^2}},
\qquad
\mathsf H(r)=Q(r)^{1/2}.
\tag{2}
$$

It satisfies $\mathsf H B\mathsf H^{-1}=\omega\mathsf J$. The frozen micromotion $P(r,\beta)$ is the factor defined by the real matrix logarithm, with the original child phase retained. Its possible sign change under a half-period disappears from $P^{-1}P_r$.

Set

$$
A(r,\beta)=P(r,\beta)^{-1}P_r(r,\beta),
\qquad
\overline A(r)=\frac1{2\pi}\int_0^{2\pi}A(r,\beta)\,d\beta.
\tag{3}
$$

For any child-periodic matrix, a tilde denotes subtraction of this mean. All means and primitives hold $r,a,s$ fixed. In particular,

$$
\begin{aligned}
\mathcal C&=\mathcal C_0+\mathcal M+\widetilde{\mathcal C},\\
\mathcal C_0&=\mathsf H_r\mathsf H^{-1},\\
\mathcal M&=-\mathsf H\overline A\mathsf H^{-1},\\
\widetilde{\mathcal C}
&=-\mathsf H(A-\overline A)\mathsf H^{-1}.
\end{aligned}
\tag{4}
$$

This is an exact decomposition, with $\langle\widetilde{\mathcal C}\rangle_\beta=0$.

## Frozen partial-derivative bound

The finite-period construction extends to any prescribed fixed finite number of $r$ derivatives. In the interaction representation its parameter derivatives remain bounded on one period; differentiating the real matrix logarithm stays within a fixed analytic domain. Neither operation divides by a gap width. Consequently, for fixed nonnegative integers $k,j$,

$$
\|\partial_r^k\partial_\beta^j A\|
\le C_{k,j}n^{j-1},
\qquad
\|\partial_r^k\overline A\|\le C_k/n.
\tag{5}
$$

The factor $n^j$ in (5) is allowed: phase differentiation can hit the carrier $R(n\beta)$. Thus an $O(n^{-1})$ bound on $A$ does not imply an $O(n^{-1})$ bound on its child-phase derivative.

For reference, there is also a useful sharper primitive estimate:

$$
\left\|
\partial_r^k\partial_\beta^j
\partial_\beta^{-1}(A-\overline A)
\right\|
\le C_{k,j}n^{j-2},
\qquad j\ge0,
\tag{6}
$$

where the primitive has zero child mean. A proof is given below. The conditional residual estimate does not require this extra inverse power of $n$; the coarser primitive bound from (5) would suffice.

The matrix-logarithm Taylor expansion supplies, for every fixed $k\ge1$,

$$
\|\partial_r^k\mathsf H\|
+\|\partial_r^k\mathsf H^{-1}\|
\le C_k\left(\frac{\kappa}{y^{k+1}}+\frac1n\right),
\qquad
\|\mathsf H^{\pm1}\|\le C.
\tag{7}
$$

To see the form of all the higher-order terms, use $b$ as parameter and write exactly

$$
\frac{\mathsf S(b)}b
=\frac{\mathsf S(0)}b+\mathsf S_b(0)+bR(b),
\qquad
\|R\|_{C^k}\le C_k/n.
\tag{8}
$$

The gap-center coefficient has norm $\kappa$, and the metric is an analytic function of $\mathsf S/b$ on a fixed compact ellipticity region. Products of singular derivatives are no worse than a single derivative of the order shown in (7), since $\kappa/y\le1/M$.

Define

$$
D_0(y)=1,\qquad
D_k(y)=1+\frac{\kappa}{y^{k+1}}\quad(k\ge1).
\tag{9}
$$

Equations (4)--(8) give

$$
\begin{aligned}
\|\partial_r^k\partial_\beta^j\widetilde{\mathcal C}\|
&\le C_{k,j}n^{j-1}D_k(y),\\
\|\partial_r^k\mathcal C_0\|
&\le C_k\left(\frac{\kappa}{y^{k+2}}+\frac1n\right),\\
\|\mathcal M\|&\le C/n.
\end{aligned}
\tag{10}
$$

All these coefficients depend only on $r,\beta$ at fixed index $n$. There is no additional $a$ or $s$ partial derivative in intrinsic coordinates. Dependence on those variables enters the actual clock and the gauge scale below.

For a trace-free real matrix $T$, write

$$
T=T_{\mathrm{sk}}+T_{\mathrm{sym}},\qquad
T_{\mathrm{sk}}=\frac{T-T^T}{2}=t\mathsf J,\qquad
T_{\mathrm{sym}}=\frac{T+T^T}{2}.
\tag{11}
$$

This separates the rotation connection from the traceless symmetric connection. The bounds (10) apply to each part. A useful additional cancellation in $\mathcal C_0$ is

$$
\|(\mathcal C_0)_{\mathrm{sk}}\|
\le C\left(\frac{\kappa}{n y^2}+\frac1{n^2}\right).
\tag{12}
$$

Indeed, express $\mathsf H=h_0I+h_1\mathsf K_1+h_2\mathsf K_2$ in a symmetric trace-free basis. The skew coefficient of $\mathsf H_r\mathsf H^{-1}$ is $h_1(h_2)_r-h_2(h_1)_r$. The vector $(h_1,h_2)$ is a smooth radial multiple of the vector representing $-\mathsf J\mathsf S/b$. Its wedge with its derivative therefore has the same cancellation as

$$
\left(\frac{u}{b}+v+bw(b)\right)
\wedge
\partial_r\left(\frac{u}{b}+v+bw(b)\right),
\qquad |u|=\kappa,\quad |v|+\|w\|_{C^1}\le C/n.
$$

The apparent $\kappa^2/y^3$ term is the wedge of a vector with itself and vanishes. The remaining terms give (12). The fast gauge below does not rely on this sharpening or on canceling the symmetric part of $\mathcal C_0$.

## Primitive gain from the carrier

Here is a finite-order construction establishing (6) without diagonalizing the exponentially close Floquet eigenvalues. Normalize the scalar equation by its instantaneous large frequency $k(r)\asymp n$. The periodic Riccati expansion for a complex logarithmic derivative starts with

$$
z=ik+\frac{V}{2ik}-\frac{V_\beta}{(2ik)^2}+\cdots.
\tag{13}
$$

If $z=ik+\sum_{\ell\ge1}z_\ell(2ik)^{-\ell}$, the recursion obtained from $z_\beta+z^2+k^2-V=0$ is

$$
z_1=V,\qquad
z_{\ell+1}=-(z_\ell)_\beta
-\sum_{\substack{i+j=\ell\\i,j\ge1}}z_i z_j.
\tag{14}
$$

Truncating sufficiently far, restoring determinant one, and separating the mean phase gives a real approximate Floquet frame

$$
M_N(r,\beta)=D(r)R(\chi_N(r,\beta))S_N(r,\beta),
\tag{15}
$$

where $D$ is the phase-independent conversion from instantaneous to fixed frequency, $S_N$ is positive symmetric with determinant one, and all fixed finite phase derivatives satisfy

$$
\begin{aligned}
D^{-1}D_r&=O(n^{-1}),\\
\chi_N&=O(n^{-1}),\qquad (\chi_N)_r=O(n^{-2}),\\
S_N-I&=O(n^{-2}),\qquad (S_N)_r=O(n^{-3}).
\end{aligned}
\tag{16}
$$

The same displayed bounds, or stronger ones, hold after any prescribed fixed number of $r$ derivatives. They follow term by term from (14), since differentiating $k\asymp n$ with respect to $r$ costs a further inverse power of $n$. The coefficient $V$ and its phase derivatives are fixed smooth functions.

The residual can be made $O(n^{-N})$, with all prescribed fixed derivatives, by choosing the truncation order first. Propagate over one period and apply the analytic matrix logarithm to the signed monodromy. Its derivative is uniformly bounded near this resonance, including at the gap edges. This corrects the approximate factor to the exact folded $P$, with an error $O(n^{-N})$ in parameter derivatives and $O(n^{j-N})$ after $j$ phase derivatives. The resulting comparison is

$$
P(r,\beta)
=M_N(r,\beta)R(n\beta)M_N(r,0)^{-1}
+O(n^{-N}).
\tag{17}
$$

Thus no spectral eigenvector separation or inverse $\kappa$ occurs in this comparison.

Put $H_N=M_N^{-1}(M_N)_r$. Its symmetric part is $D^{-1}D_r+O(n^{-2})$, and its phase-dependent derivatives of positive order are $O(n^{-2})$. Its skew part is $O(n^{-2})$, with the same fixed phase derivative bound. Differentiating (17) gives

$$
A=
M_N(r,0)R(-n\beta)H_N(r,\beta)R(n\beta)M_N(r,0)^{-1}
-(M_N)_r(r,0)M_N(r,0)^{-1}
+O(n^{-N}).
\tag{18}
$$

The last phase-independent term disappears from $A-\overline A$. The skew part of $H_N$ commutes with the carrier and has a primitive of size $O(n^{-2})$. A symmetric component is rotated at frequency $2n$. In a complex coordinate for the symmetric trace-free plane it is $e^{2in\beta}z(\beta)$, where $z=O(n^{-1})$ and $z_\beta=O(n^{-2})$. Periodic integration by parts gives

$$
\left\|\partial_\beta^{-1}
\left(e^{2in\beta}z-\left\langle e^{2in\beta}z\right\rangle\right)\right\|
\le \frac Cn\left(\|z\|+\|z_\beta\|\right)
=O(n^{-2}).
\tag{19}
$$

The mean-zero primitive is bounded on a fixed child period. The same argument applies after any fixed number of $r$ derivatives. After $j\ge1$ phase derivatives, the primitive is estimated by differentiating its integrand $j-1$ times, which gives $O(n^{j-2})$. Choosing $N$ above the required finite derivative order absorbs the comparison error. This proves (6).

## Homological equation using only the fast child

For sufficiently large $n$, $\omega(r)\le Ch<\alpha/2$. On zero-mean child-periodic matrices define

$$
\mathcal L_f Z
=2\alpha Z_\beta-\omega[\mathsf J,Z].
\tag{20}
$$

The operator preserves the zero-mean space. Its inverse has no small near-gap denominator. In a nonzero child Fourier mode $\ell$, the skew part has denominator $2i\alpha\ell$, while the two complex symmetric components have denominators

$$
2i(\alpha\ell+\omega),\qquad
2i(\alpha\ell-\omega).
\tag{21}
$$

Their absolute values are bounded below by $c|\ell|$, independently of $\kappa,y$. The actual coefficients have period $\pi$, but the weaker $2\pi$ Fourier convention already gives this bound.

There is therefore a unique mean-zero trace-free solution

$$
\boxed{\mathcal L_f Z=\widetilde{\mathcal C}.}
\tag{22}
$$

In particular,

$$
Z_{\mathrm{sk}}
=\frac1{2\alpha}
\partial_\beta^{-1}(\widetilde{\mathcal C})_{\mathrm{sk}}.
$$

For the symmetric part one may use (21), or the convergent inverse

$$
Z=
\left[I-\frac{\omega}{2\alpha}
\partial_\beta^{-1}\operatorname{ad}_{\mathsf J}\right]^{-1}
\frac1{2\alpha}\partial_\beta^{-1}\widetilde{\mathcal C}
\tag{23}
$$

after increasing the index threshold so that $\omega$ is sufficiently small in the fixed periodic norm.

The quotient estimate (8) also gives $\omega_r=O(1)$ and polynomial quotient bounds for its higher $r$ derivatives. Differentiating (23), using (7), and using $\kappa/y\le1/M$ to bound products of singular factors yields, for fixed $k,j$,

$$
\boxed{\|\partial_r^k\partial_\beta^j Z\|
\le C_{k,j}n^{j-2}D_k(y).}
\tag{24}
$$

For the subsequent estimate it is enough to replace $n^{j-2}$ in (24) by an unspecified polynomial in $n$. The important features are that $Z$ has no inverse $\omega$, and that its first $r$ derivative costs only

$$
L(y):=1+\kappa/y^2.
\tag{25}
$$

Nonzero child modes of any fixed finite transverse harmonic degree admit the same fast inversion on a sufficiently small fixed detuning arc. Only the zero child mode can have a denominator proportional to $\omega$. No such zero mode is inverted in (22).

## Conditional variation envelope

Use the input coordinate

$$
\xi=(c,\zeta,\beta_0,\vartheta_0),\qquad
c=s_0/S,\qquad \zeta=I_0/s_0^2,
$$

on fixed compact positive scalar intervals. At fixed $r$, write

$$
\Phi_0(y)=\frac{a_0^2}{s_0}
\int_{y_0}^y\omega(r_n+\eta)\,d\eta,
\qquad
V(y)=R(-\Phi_0(y))U(y)/\sqrt{I_0}.
\tag{26}
$$

The symbols in the following envelope are finite bootstrap quantities, not conclusions of this note:

$$
\begin{aligned}
K_v&=\sup\|D_\xi V\|,\\
K_p&=\sup\frac{\|D_\xi(p/p_0-1)\|}{y},\\
K_\beta&=\sup\frac{S\|D_\xi\beta\|}{y+S},\\
\mathcal K&=1+K_v+K_p+K_\beta.
\end{aligned}
\tag{27}
$$

Assume the accepted all-phase zeroth-order bounds on the tail:

$$
I\asymp I_0\asymp S^2,\qquad
s\asymp S,\qquad
a\asymp1,\qquad
|p/p_0-1|\le Cy.
\tag{28}
$$

Use also the corresponding first-variation consequences of the physical coordinate and energy identities:

$$
\begin{aligned}
\|D_\xi I\|/I&\le C(1+K_v),\\
\|D_\xi\Phi_0\|&\le Cy^2/S,\\
\|D_\xi s\|/S
&\le C[1+yK_p+yK_\beta+S K_v],\\
\|D_\xi a\|
&\le \mathcal P(n)
\left[S^2(1+K_v)+S^2 yK_p+S yK_\beta+S y^2\right].
\end{aligned}
\tag{29}
$$

Here and below $\mathcal P$ denotes a fixed polynomial whose degree can increase between estimates. All derivatives hold the intrinsic section coordinate $r$ fixed. Thus there is no $D_\xi r$ factor multiplying the singular partial derivative in (24).

The following coarse consequences are sufficient:

$$
\|D_\xi U\|
\le \mathcal P(n)S
\left[1+K_v+y^2/S\right],
\qquad
\|D_\xi\beta\|\le(y+S)K_\beta/S.
\tag{30}
$$

No comparison between the actual child angle and a frozen child clock is assumed.

## Exact clock and nonlinear coefficient

The exact child identities are

$$
a_t=-u^2CC',\qquad
\beta_t=2a\alpha+\frac{\alpha u^2}{a}C^2,\qquad
s_t=-6aru^2,
\tag{31}
$$

where $C=\operatorname{cn}(\beta/\alpha\mid1/2)$ and $C'$ denotes its derivative in its argument. Define

$$
b_c=r a_t,\qquad
F=\frac{a^2}{s-b_c},\qquad
\rho=\frac{s}{a^2},\qquad
\varepsilon_\beta=\frac{\alpha u^2C^2}{s-b_c}.
\tag{32}
$$

Then

$$
r_t=(s-b_c)/a,\qquad
\beta_r=2\alpha F+\varepsilon_\beta,
\qquad
1-\rho F=-\frac{b_c}{s-b_c}.
\tag{33}
$$

The actual transverse equation is

$$
U_r=F\omega\mathsf J U+
(\mathcal C_0+\mathcal M+\widetilde{\mathcal C})U+
\mathcal N U.
\tag{34}
$$

Its nonlinear coefficient can be kept explicit:

$$
\begin{aligned}
\mathcal N={}&
\frac1{r_t}\mathsf H P^{-1}
\left[\frac{a_t}{2a}\mathsf K+N_u\right]
P\mathsf H^{-1}
-\varepsilon_\beta\mathsf H P^{-1}P_\beta\mathsf H^{-1},\\
\mathsf K={}&\begin{pmatrix}1&0\\0&-1\end{pmatrix},
\qquad
N_u=\begin{pmatrix}0&0\\-u^2/(ac_n)&0\end{pmatrix},
\qquad c_n=2\alpha n.
\end{aligned}
\tag{35}
$$

This formula includes child feedback, the derivative of the normalization, and the transverse cubic term.

On (28), $u^2=O(S^2/n)$, hence $b_c=O(S^2)$, $s-b_c\asymp S$, and

$$
|1-\rho F|\le CS,\qquad
|\varepsilon_\beta|\le CS/n,\qquad
|\rho_r|\le CS,\qquad
\|\mathcal N\|\le CS.
\tag{36}
$$

Here

$$
\rho_r=\frac{s_r}{a^2}-\frac{2s a_r}{a^3},
\qquad
s_r=-\frac{6a^2r u^2}{s-b_c},
\qquad
a_r=-\frac{a u^2CC'}{s-b_c}.
\tag{37}
$$

Differentiation along the family, using (29)--(30) and the polynomial phase derivatives of $P$, gives

$$
\begin{aligned}
|D_\xi(1-\rho F)|
+|D_\xi\varepsilon_\beta|
+|D_\xi\rho_r|
&\le\mathcal P(n)(y+S)\mathcal K,\\
|D_\xi\rho|&\le\mathcal P(n)S\mathcal K,\\
|D_\xi F|&\le\mathcal P(n)S^{-1}\mathcal K,\\
\|D_\xi\mathcal N\|
&\le\mathcal P(n)(y+S)\mathcal K.
\end{aligned}
\tag{38}
$$

For example, $u$ is a linear function of $P(r,\beta)\mathsf H^{-1}U$ divided by $\sqrt{ac_n}$. Thus

$$
|D_\xi(u^2)|
\le\mathcal P(n)S^2
\left[\mathcal K+\frac{y+S}{S}K_\beta+\frac{y^2}{S}\right]
\le\mathcal P(n)S(y+S)\mathcal K.
$$

Substitution in (32), (35), and (37) proves (38); each denominator $s-b_c$ is comparable to $S$. This uses only first derivatives and is linear in $\mathcal K$.

## Symplectic fast gauge

Define

$$
\mathsf E(r,a,s,\beta)=\exp(\rho Z(r,\beta)),
\qquad
U=\mathsf E\,\widetilde U.
\tag{39}
$$

Since $Z$ is trace free, $\det\mathsf E=1$. In dimension two this is a symplectic matrix. The gauge is mean-zero at its generator level and solves no equation involving division by the slow frequency.

For any fixed finite mixed partial order, (24) and $\rho=s/a^2$ give

$$
\left\|
\partial_r^k\partial_\beta^j\partial_a^u
(s\partial_s)^v(\mathsf E-I)
\right\|
\le C_{k,j,u,v}S\,n^{j-2}D_k(y).
\tag{40}
$$

An unweighted $s$ derivative may be estimated by inserting a factor $s^{-1}$ for each such derivative. The weighted form (40) is the one compatible with critical speed variations.

Use the actual derivative along the curve,

$$
\mathfrak D_r
=\partial_r+a_r\partial_a+s_r\partial_s
+(2\alpha F+\varepsilon_\beta)\partial_\beta.
$$

Then

$$
\widetilde U_r
=F\omega\mathsf J\widetilde U+
\mathcal C_0\widetilde U+
\mathcal M\widetilde U+
\mathcal R_g\widetilde U+
\mathsf E^{-1}\mathcal N\mathsf E\,\widetilde U,
\tag{41}
$$

where $\mathcal R_g$ is defined exactly by (39)--(41). To display its leading terms, put $T=\rho Z$. The exponential identities

$$
e^{-T}Ae^T=A+[A,T]+\mathcal R_{\mathrm{ad}}(A,T),
$$

$$
e^{-T}\mathfrak D_re^T
=\mathfrak D_rT+\mathcal R_{\mathrm{MC}}(T,\mathfrak D_rT)
$$

have remainder bounds

$$
\|\mathcal R_{\mathrm{ad}}(A,T)\|
\le C\|A\|\|T\|^2,\qquad
\|\mathcal R_{\mathrm{MC}}(T,\mathfrak D_rT)\|
\le C\|T\|\|\mathfrak D_rT\|.
\tag{42}
$$

Their first family derivatives satisfy the corresponding product-rule bounds, as follows directly from the integral exponential formulas.

Use (22) to combine the large rotation commutator with the actual child derivative. The result is

$$
\begin{aligned}
\mathcal R_g={}&
(1-\rho F)\widetilde{\mathcal C}
-\rho_r Z-\rho Z_r-\rho\varepsilon_\beta Z_\beta\\
&+\rho[\mathcal C_0+\mathcal M+\widetilde{\mathcal C},Z]\\
&+\mathcal R_{\mathrm{ad}}
\bigl(F\omega\mathsf J+\mathcal C_0+\mathcal M+\widetilde{\mathcal C},T\bigr)
-\mathcal R_{\mathrm{MC}}(T,\mathfrak D_rT).
\end{aligned}
\tag{43}
$$

This is an exact remainder identity. In particular, its principal cancellation is

$$
\rho F\{\omega[\mathsf J,Z]-2\alpha Z_\beta\}
=-\rho F\widetilde{\mathcal C}.
\tag{44}
$$

The factor $F$ has not been replaced by $a_0^2/s_0$ or by $a^2/s$. The only mismatch is the explicit factor $1-\rho F=O(S)$ in (43).

## Conditional mixed integral estimate

Equations (10), (24), (36)--(38), and (42)--(43) imply the conservative bounds

$$
\|\mathcal R_g\|\le\mathcal P(n)S L(y),
\qquad
\|D_\xi\mathcal R_g\|
\le\mathcal P(n)(y+S)L(y)\mathcal K.
\tag{45}
$$

Here the sharper factors $n^{-1}$ or $n^{-2}$ are absorbed into the polynomial; no exponential scale is absorbed.

A few terms explain why the estimate remains valid despite large phase derivatives. The term $\rho Z_r$ has size at most $\mathcal P(n)S L(y)$. A family derivative hitting its child phase contributes at most $\mathcal P(n)S L(y)|D_\xi\beta|$, bounded by $\mathcal P(n)(y+S)L(y)\mathcal K$. The commutator with $\mathcal C_0$ has the same structure because $\mathcal C_0=O(L(y))$. The product $\rho_r Z$ is controlled by (38). Finally, the large rotation in the first exponential remainder has size $F\omega=O(y/S)$ but is multiplied by $T^2=O(\mathcal P(n)S^2)$; its differentiated contribution is at most $\mathcal P(n)y(y+S)\mathcal K$. In the Maurer–Cartan remainder, $\mathfrak D_rT$ can be of polynomial size due to the fast child derivative, but it is multiplied by $T=O(\mathcal P(n)S)$. Its differentiated fast term is therefore again bounded by $\mathcal P(n)(y+S)L(y)\mathcal K$.

For any matrix coefficient $R$, the derivative of its conjugate by the frozen dispersion rotation satisfies

$$
\left\|D_\xi\bigl(R(-\Phi_0)R R(\Phi_0)\bigr)\right\|
\le C\bigl(\|D_\xi R\|+\|R\||D_\xi\Phi_0|\bigr).
$$

Using $|D_\xi\Phi_0|\le Cy^2/S$ in (45), and $y^2\le y$ on this tail, gives

$$
\boxed{
\left\|R(-\Phi_0)\mathcal R_gR(\Phi_0)\right\|_{C^1_\xi}
\le \mathcal P(n)(y+S)L(y)\mathcal K.
}
\tag{46}
$$

Consequently, uniformly on every prefix of the tail,

$$
\boxed{
\int_{M\kappa}^{h}
\left\|R(-\Phi_0)\mathcal R_gR(\Phi_0)\right\|_{C^1_\xi}\,dy
\le \eta_g(n)\mathcal K,
}
\tag{47}
$$

where one may take

$$
\eta_g(n)=
\mathcal P(n)
\left[
h^2+Sh+\kappa\log\frac{h}{M\kappa}+\frac{S}{M}
\right].
\tag{48}
$$

Indeed, the singular part is integrated exactly:

$$
\int_{M\kappa}^h
(y+S)\frac{\kappa}{y^2}\,dy
=\kappa\log\frac{h}{M\kappa}
+S\kappa\left(\frac1{M\kappa}-\frac1h\right).
$$

Since $\kappa\asymp e^{-\pi n}$ and $S\asymp\kappa^2$, $\eta_g(n)\to0$ for every fixed $0<p<1$.

The transformed nonlinear term obeys

$$
\boxed{
\int_{M\kappa}^{h}
\left\|
R(-\Phi_0)\mathsf E^{-1}\mathcal N\mathsf E R(\Phi_0)
\right\|_{C^1_\xi}\,dy
\le
\mathcal P(n)(h^2+Sh)\mathcal K.
}
\tag{49}
$$

This follows from $\|\mathcal N\|=O(S)$, (38), the endpoint-type derivative bound for $\mathsf E$ below, and the same frozen-phase conjugation. It does not treat $\mathcal N$ as independent of the actual transverse state.

The remaining mean micromotion coefficient has no child or state dependence at fixed $r$:

$$
\mathcal M(r)=-\mathsf H(r)\overline A(r)\mathsf H(r)^{-1},
\qquad \|\mathcal M(r)\|\le C/n.
$$

Its direct rotated estimate is therefore

$$
\boxed{
\int_{M\kappa}^{h}
\|R(-\Phi_0)\mathcal M R(\Phi_0)\|_{C^1_\xi}\,dy
\le
C\left(\frac hn+\frac{h^3}{nS}\right).
}
\tag{50}
$$

The second term is $O(\kappa^{3p-2}/n)$, which tends to zero if $p>2/3$. No division by $\omega$ or oscillatory integration is needed for this mean term.

## Endpoint derivative

At a fixed intrinsic section $y$, define the gauge in the frozen rotating frame by

$$
\mathsf E_\Phi=R(-\Phi_0)\mathsf E R(\Phi_0).
$$

Equations (24), (29), (38), and (39) give

$$
\|\mathsf E_\Phi-I\|
\le\mathcal P(n)S,
$$

$$
\|D_\xi\mathsf E_\Phi\|
\le\mathcal P(n)
\left[S+(y+S)+y^2\right]\mathcal K.
$$

The three terms respectively come from the slow gauge scale, the actual child angle, and the frozen dispersion rotation. Thus, at either endpoint and uniformly on every prefix,

$$
\boxed{
\|\mathsf E_\Phi-I\|_{C^1_\xi}
\le\mathcal P(n)(h+S)\mathcal K=o_n(1)\mathcal K.
}
\tag{51}
$$

This estimate is for fixed intrinsic section coordinates. Any additional section displacement in a later coordinate change must be included by that later argument.

## Scope of the new block

For every fixed $2/3<p<1$, the fast-child connection admits the exact gauge (39), with endpoint estimate (51), gauge-remainder estimate (47), mean estimate (50), and nonlinear estimate (49). All family-derivative errors are bounded by a vanishing coefficient times the finite bootstrap norm $\mathcal K$, and the exact actual clock $F$ remains in the principal rotation.

The term $(F-a_0^2/s_0)\omega\mathsf J$ is not included in $\mathcal R_g$ and is not discarded. The frozen reference also retains $\mathcal C_0=\mathsf H_r\mathsf H^{-1}$, whose large near-gap symmetric part requires the separate frozen-propagator or oscillatory argument. Closing the radial variation estimate and combining it with that propagator estimate are the remaining tasks of the full actual-tail proof.

This note establishes the conditional child-gauge block, not the full flight or an infinite surviving trajectory. No earlier certificate was rerun.
