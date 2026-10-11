# SU(2) global occupation bound

Date: 2026-10-12. This note combines the exact occupation completion with the principal-axis measure and an invariant IMS partition. It improves the explicit uniform lower bound at internal second weight nine from $L(9)=1.3127368\ldots$ to $4$. Every fermion occupation and the full interacting complement are included in the comparison.

## Result

Use the source normalization

$$
h_2=-\tfrac12\Delta_X+V(X)+B(X),\qquad
V(X)=\sum_{a<b}|x^a\wedge x^b|^2,\qquad X\in\mathbb R^{9\times3}.
$$

For every nonzero physical ordinary Spin(9) sector $\mu$,

$$
\boxed{\quad \mu_2\ge9\quad\Longrightarrow\quad
q_2[\Psi]\ge4\|\Psi\|^2,\qquad e_2(\mu)\ge4.\quad}
\tag{1}
$$

The assertion remains valid after any further invariant symmetry restriction. Together with the necessary channel condition in [superspin-exterior-threshold.md](superspin-exterior-threshold.md), it gives

$$
\tau^W_{(9,9,9,0),+}\ge4.
\tag{2}
$$

The already constructed [internal channel trial](superspin-nine-channel-trial.md) gives the separate upper bound $\tau^W_{(9,9,9,0),+}\le49.406640551599\ldots$. Neither bound establishes an SU(3) bound state.

The analytic ingredients are the [full spherical degree estimate](su2-explicit-threshold.md), the [exact transverse occupation completion](su2-transverse-occupation.md), and the [principal-axis kinetic identity](su2-principal-axis-geometry.md). The companion [exact arithmetic certificate](su2_global_occupation_bound.py) verifies every numerical relaxation below with rational arithmetic; floating-point values are reported only for orientation.

## Invariant partition

Write $\rho=|X|$, let $R$ be the largest singular value of $X$, and put

$$
\tau=\frac{\rho^2-R^2}{R^2}\in[0,2],\qquad
\beta=\arctan\sqrt\tau.
$$

On the principal-axis chart,

$$
X=(Re,z_2,z_3),\qquad z_2,z_3\perp e,\qquad
Z=(z_2,z_3),\qquad |Z|^2=\tau R^2.
$$

Choose

$$
\eta_0=\frac3{10},\qquad \eta_1=\frac23,\qquad
\beta_i=\arctan\sqrt{\eta_i}.
$$

Let $\vartheta(\beta)$ be zero below $\beta_0$, linear from zero to $\pi/2$ on $[\beta_0,\beta_1]$, and $\pi/2$ above $\beta_1$. Set $\chi_{\rm in}=\cos\vartheta$ and $\chi_{\rm out}=\sin\vartheta$. Then $\chi_{\rm in}^2+\chi_{\rm out}^2=1$, the inner support has $\tau\le\eta_1$, and the outer support has $\tau\ge\eta_0$.

Both multipliers are gauge and Spin(9) invariant, so both localized vectors retain the exact physical sector. The identity $|\nabla\beta|^2=\rho^{-2}$ gives

$$
q_2[\Psi]\ge\sum_{j\in\{\mathrm{in},\mathrm{out}\}}
\left(q_2[\chi_j\Psi]-I\|\rho^{-1}\chi_j\Psi\|^2\right),
\qquad
I=\frac{\pi^2}{8(\beta_1-\beta_0)^2}.
\tag{3}
$$

The cutoffs are locally Lipschitz away from the origin and constant near every largest-singular-value collision: such a collision has $\tau\ge1>\eta_1$. One may first work with smooth vectors supported away from the origin and then use form closure. Smooth approximations to $\vartheta$ have arbitrarily close IMS constants; the strict bound below leaves room for them.

The only numerical estimate on this partition needed later is

$$
I<\frac{147}{4}.
\tag{4}
$$

Here is an elementary rational certificate. The tangent subtraction formula and the square bounds

$$
\sqrt{2/3}>\frac{81649}{100000},\qquad
\sqrt{3/10}<\frac{54773}{100000},\qquad
\sqrt{1/5}<\frac{44722}{100000}
$$

give $\tan(\beta_1-\beta_0)>x=1857/10000$. Since $\arctan x>x-x^3/3$ and $\pi<22/7$,

$$
I<\frac{(22/7)^2}{8(x-x^3/3)^2}
=36.641867\ldots<\frac{147}{4}.
\tag{5}
$$

For comparison, the actual partition constant is $I=36.588155\ldots$.

## Full spherical reserve

For $\mu_2\ge9$, the full fermion module has maximal $H_1+H_2$ weight six. A spherical harmonic of degree $k$ has maximal $H_1+H_2$ weight at most $k$. Thus $k\ge\mu_1+\mu_2-6\ge12$. The radial Hardy inequality in dimension 27 then gives

$$
K[\Psi]:=\|\nabla\Psi\|^2
\ge A\|\rho^{-1}\Psi\|^2,\qquad
A=\left(12+\frac{25}{2}\right)^2=\frac{2401}{4}.
\tag{6}
$$

This applies separately to both invariant localizations.

## Principal cone

In this section $\Psi$ denotes a vector supported in $\tau\le\eta_1$. Set

$$
\kappa=\frac{81}{200},\qquad
\delta=\frac{19}{200},\qquad
\kappa+\delta=\frac12,\qquad
a=\sqrt{2\kappa}=\frac9{10},\qquad
\epsilon=\frac{11}{20}=1-\frac a2.
\tag{7}
$$

The notation $a$ in this section is a dimensionless kinetic allocation, not a color or singular-value index.

### Exact measure

Write $G_Z=Z^TZ$. The exact principal-axis density, relative to $R^8dR\,d\Omega_e\,dZ$ and a constant orbit factor, is

$$
j(R,Z)=R^2\det(I_2-G_Z/R^2).
$$

The unitary half-density $\phi=j^{1/2}\Psi$ obeys the cone estimate

$$
K[\Psi]\ge\|\nabla_Z\phi\|^2+
\left[\frac{49}{4}-C_{\rm geom}(\eta_1)\right]\|R^{-1}\phi\|^2,
\qquad
C_{\rm geom}(\eta)=7+\frac2{(1-\eta)^2}-\frac1{1-\eta}.
\tag{8}
$$

This follows from the exact radial and transverse half-density correction and the radial Hardy inequality in the $R^8dR$ measure. The angular and gauge connection terms are retained as nonnegative squares before they are dropped. At $\eta_1=2/3$,

$$
C_{\rm geom}(\eta_1)=22,\qquad
\frac{49}{4}-C_{\rm geom}(\eta_1)=-\frac{39}{4}.
\tag{9}
$$

The radial Hardy inequality and the transverse oscillator decomposition are valid by zero extension of the cone-supported half-density, respectively in $R$ at fixed $Z$ and in $Z$ at fixed $R$. The density is strictly positive on this cone away from the origin, so there is no eigenvalue-collision boundary. Scalar half-density conjugation commutes with the stabilizer and fast occupation actions.

### Occupation comparison

Let $N\in\{0,\ldots,16\}$ be the fast fermion occupation, so $B_0=\sqrt2R(N-8)$. The exact operator completion, valid on the entire fermion space, gives

$$
B_0+B_\perp\ge\sqrt2R\left[(1-\epsilon)N-8+4\epsilon
-4\sqrt{\epsilon^2+4\eta_1}\right].
\tag{10}
$$

The transverse scalar oscillator $-\kappa\Delta_Z+R^2|Z|^2$ has eigenvalues

$$
2\sqrt\kappa R(N_b+8)=\sqrt2aR(N_b+8).
$$

Restriction from Spin(9) to the stabilizer Spin(8) puts every relevant stabilizer first weight at least $\mu_2\ge9$. The slow Clifford module contributes at most two, the fast occupation-$N$ exterior power contributes at most $\tfrac12\min\{N,16-N\}$, and oscillator level $N_b$ contributes at most $N_b$. Consequently only

$$
N_b+\frac12\min\{N,16-N\}\ge7
\tag{11}
$$

can occur. Zero extension is Spin(8) equivariant, so using the full oscillator spectral resolution does not alter this restriction.

Since $1-\epsilon=a/2$, equation (11) gives the particularly simple inequality

$$
aN_b+(1-\epsilon)N
=a(N_b+N/2)\ge7a.
\tag{12}
$$

The transverse quartic remainder $|z_2\wedge z_3|^2$ is nonnegative. Combining (8)–(12) yields a linear coefficient

$$
\Gamma=15a-8+4\epsilon-4\sqrt{\epsilon^2+4\eta_1}
=\frac{77}{10}-\sqrt{\frac{3563}{75}}>\frac45.
\tag{13}
$$

The last strict inequality follows by squaring the positive quantities in $\sqrt{3563/75}<69/10$.

Allocate $\delta K$ to (6), $\kappa K$ to (8), and subtract the IMS loss in (3). Because $\delta A-I>0$ and $\rho^2\le(1+\eta_1)R^2$ on the cone, the result is

$$
q_2[\Psi]-I\|\rho^{-1}\Psi\|^2
\ge\int\left(\sqrt2\Gamma R+\frac{C}{R^2}\right)|\phi|^2,
\tag{14}
$$

where

$$
C=\frac{\delta A-I}{1+\eta_1}
+\kappa\left[\frac{49}{4}-C_{\rm geom}(\eta_1)\right]
=\frac{60531}{2000}-\frac35I
>\frac{16431}{2000}.
\tag{15}
$$

The two Hardy contributions here use disjoint kinetic allocations. No kinetic term is charged twice. Minimization over $R>0$ gives

$$
E_{\rm in}=3(\Gamma^2C/2)^{1/3},\qquad
E_{\rm in}^3>
\frac{27}{2}\left(\frac45\right)^2\frac{16431}{2000}
=\frac{443637}{6250}>64.
\tag{16}
$$

Thus the cone contribution after IMS is strictly above four. In particular, the estimate treats all fast occupations by (10); it does not replace an interacting complementary resolvent by an oscillator resolvent.

## Complement

Now let $\Psi$ be supported in $\tau\ge\eta_0$. The full spherical estimate gives

$$
\frac12K[\Psi]-I\|\rho^{-1}\Psi\|^2
\ge A_0\|\rho^{-1}\Psi\|^2,\qquad
A_0=\frac{2401}{8}-\frac{147}{4}=\frac{2107}{8}.
\tag{17}
$$

### Quartic shape estimate

Let the singular values be $R,s_2,s_3$, and set $u=s_2^2/R^2$, $v=s_3^2/R^2$. Then $0\le u,v\le1$, $u+v=\tau$, and

$$
\frac{V}{\rho^4}=\frac{\tau+uv}{(1+\tau)^2}.
$$

For $0\le\tau\le1$, use $uv\ge0$ and the increasing function $\tau/(1+\tau)^2$. For $1\le\tau\le2$, use $uv\ge\tau-1$ and the increasing function $(2\tau-1)/(1+\tau)^2$. Hence throughout the outer support,

$$
V\ge c\rho^4,\qquad
c=\frac{\eta_0}{(1+\eta_0)^2}=\frac{30}{169}.
\tag{18}
$$

### Shape-sensitive Yukawa estimate

The exact fermion norm is $\|B\|=8\sqrt2\,t$, where

$$
t^3-\rho^2t-2p=0,\qquad p=Rs_2s_3,
$$

and $t$ is the largest root. Since the cubic is increasing on $[\rho,\infty)$, testing at $\rho+p/\rho^2$ gives

$$
t\le\rho+\frac p{\rho^2}.
$$

The algebraic inequality $V^2\ge3\rho^2p^2$ therefore implies

$$
B\ge-8\sqrt2\rho-K_*\frac V{\rho^3},\qquad
K_*=8\sqrt{2/3}.
\tag{19}
$$

If $\rho^3\ge K_*$, the coefficient of $V$ in (19) is nonnegative. Equations (17)–(19) give the pointwise scalar comparison

$$
q_2-I\rho^{-2}\ge
\frac{A_0}{\rho^2}+c\rho^4-(8\sqrt2+K_*c)\rho
>f(\rho):=\frac{2107}{8\rho^2}+\frac{30}{169}\rho^4-\frac{312}{25}\rho.
\tag{20}
$$

The strict coefficient estimate $8\sqrt2+K_*c<312/25$ follows, for example, from the rational upper square-root bounds $\sqrt2<707107/500000$ and $\sqrt{2/3}<816497/1000000$.

If $\rho^3<K_*$, use instead the global sharp norm bound $\|B\|\le16\sqrt{2/3}\rho<14\rho$. Since $K_*<8$ implies $\rho<2$, the comparison is

$$
\frac{A_0}{\rho^2}+V+B
>\frac{2107}{32}-28=\frac{1211}{32}>4.
\tag{21}
$$

This is an algebraic case split after the same invariant localization. No additional position cutoff or IMS term is introduced.

### Exact scalar certificate

To prove $f(r)>4$ for every $r>0$, define

$$
g(r)=r^2(f(r)-4)=cr^6-br^3-4r^2+A_0,
\qquad b=\frac{312}{25},\qquad r_* =\frac{10}{3}.
$$

Polynomial division at $r_*$ gives the identity

$$
g(r)=(r-r_*)^2Q(r)+g'(r_*)(r-r_*)+g(r_*),
\tag{22}
$$

where

$$
Q(r)=c\bigl(r^4+2r_*r^3+3r_*^2r^2+4r_*^3r+5r_*^4\bigr)
-b(r+2r_*)-4.
$$

All coefficients of $Q$ are positive. Its linear coefficient and constant term are

$$
[r]Q=\frac{525448}{38025}>0,\qquad
Q(0)=\frac{510532}{22815}>0.
$$

Moreover,

$$
g(r_*)=\frac{69929}{328536},\qquad
g'(r_*)=-\frac{19888}{4563},
$$

and completing the square yields, for every $r>0$,

$$
g(r)\ge Q(0)(r-r_*)^2+g'(r_*)(r-r_*)+g(r_*)
\ge g(r_*)-\frac{g'(r_*)^2}{4Q(0)}
=\frac{2342347}{3812003208}>0.
\tag{23}
$$

Thus both cases of the outer comparison are strictly above four.

## Form conclusion

Apply the cone and complement comparisons to the two vectors in (3). Since their squared norms add to $\|\Psi\|^2$, equations (16), (21), and (23) prove (1) on the physical invariant form core. All comparisons are lower form estimates; completion in the Friedrichs form norm proves them on the sector form domain. The already established coercive estimate in [su2-explicit-threshold.md](su2-explicit-threshold.md) supplies this form closure at $\mu_2\ge9$.

The useful new ingredient on the complement is the shape-sensitive estimate (19). Replacing it with the uniform linear norm bound at every radius would lose the small numerical margin in (23).

## Scalar method limit

For this same occupation and scalar cone comparison, write $a=\sqrt{2\kappa}\in(0,1)$, $\delta=(1-a^2)/2$. Optimization over $\epsilon$ gives $\epsilon=1-a/2$ and

$$
\Gamma(a,\eta)=13a-4-4\sqrt{(1-a/2)^2+4\eta},
$$

$$
C(a,\eta,I)=\frac{\delta A-I}{1+\eta}
+\frac{a^2}{2}\left(\frac{21}{4}-\frac2{(1-\eta)^2}+\frac1{1-\eta}\right).
$$

In the positive comparison regime with $\delta A\ge I\ge0$, both quantities decrease with $\eta$. Even before paying IMS, the formal zero-width limit therefore bounds this method by

$$
\max_{8/15<a<1}3\left(\frac{(15a-8)^2(2401-2384a^2)}{16}\right)^{1/3}
=29.5715505629\ldots,
\tag{24}
$$

with unique maximizer

$$
a_* =\frac{8+\sqrt{64+1800\cdot2401/2384}}{60}.
$$

This is a ceiling on the specified scalar comparison using the fixed universal reserve $A=2401/4$, not an upper bound on $e_2(\mu)$ or an obstruction to a different operator estimate. It quantifies why further scalar parameter adjustment alone cannot raise this comparison to the existing $49.40664055\ldots$ channel upper certificate.
