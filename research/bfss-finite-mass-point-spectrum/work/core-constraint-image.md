# Actual constraint image at the force-error scale

## Result

Retaining the small norm of the actual constraint image in the exact matrix multiplier identity improves its mass-packet norm from $O(h^{5/12})$ to $O(h^{7/16})$. Every fixed polynomial weight has the same improvement. The actual constraint image also has form energy $O(h^{7/4})$, below the mass-window order in the norm of the original input.

Use

$$
\begin{gathered}
d=N^2-1,\qquad h=d^{-1},\qquad s=\sqrt{d/N},\qquad
\delta=(Nd)^{-1/2},\\
x=r/\mathfrak s_N,\qquad V=s^2v,\qquad f=F/\sqrt{Nd},\\
L=-h^2\Delta_y+2xf+2x^4V,\qquad
\mathcal C=f+2x^3V,\qquad
\Pi_\varepsilon=\mathbf1_{[0,\varepsilon]}(L),\\
0\le\varepsilon\le C_0h^{5/3}.
\end{gathered}
\tag{1}
$$

Here $L$ is either the true full physical Dirichlet realization on a fixed natural ball or annulus, or the actual global normalized physical Hamiltonian. In the global case fix a real smooth compact radial cutoff $\chi$; for the native Dirichlet packet one may take $\chi=1$. All rotation types and both fermion parities are retained, as is the global continuous spectral part.

Let $p=p(x,V,f)$ be a fixed polynomial in the commuting multipliers $V,f$, with fixed smooth bounded radial coefficients and first radial derivatives on the relevant compact region. Complex coefficients are allowed. Then

$$
\boxed{
\begin{aligned}
\|L^{1/2}\chi p\mathcal C\Pi_\varepsilon\|^2
&\le C_{p,\chi,C_0}h^{7/4},\\
\|\chi p\mathcal C\Pi_\varepsilon\|
&\le C_{p,\chi,C_0}h^{7/16}.
\end{aligned}
}
\tag{2}
$$

The constants may depend on the fixed polynomial, its degree and radial coefficients, the radial domain or cutoff, and $C_0$, but not on rank. These are forty-fourth-batch derivations from the [actual force theorem](core-force-packet.md), the [global compact polynomial theorem](core-mass-scale-resolution.md#global-polynomial-image-and-joint-constraint), and the [exact charge pairing](core-packet-constraint.md#exact-charge-pairing). They do not give a $\sqrt h$ upper bound or a coupled state count.

## Small spectral term

The preceding weighted constraint theorem supplies

$$
\|\chi P\mathcal C\Pi_\varepsilon\|
\le C_{P,\chi,C_0}h^{5/12}
\tag{3}
$$

for every fixed polynomial $P$ with the same permitted radial coefficients. Its compact global version uses the actual global packet. The established compact scalar moments, inverse-radius moments and ordinary kinetic estimate are

$$
\begin{gathered}
\|\chi_0V^a\Pi_\varepsilon\|
+\|x^{-1}\chi_0V^a\Pi_\varepsilon\|\le C_a,
\qquad a\ge0\ \text{fixed},\\
\|h\nabla_y(\chi_0u)\|\le C\|u\|,
\qquad u\in\operatorname{Ran}\Pi_\varepsilon.
\end{gathered}
\tag{4}
$$

For a global cutoff choose $\chi_0=1$ near its support; in the native Dirichlet case use the corresponding full-domain estimates. The [weighted force bound](core-mass-scale-resolution.md#compact-global-moment) is

$$
\|x^{-1}\chi_0V^{m-1}|\nabla_SV|\Pi_\varepsilon\|^2
\le C_m(s^2\varepsilon+s),\qquad m\ge1.
\tag{5}
$$

For a Hermitian multiplier $A$ commuting with the Hamiltonian potential, the exact matrix identity gives, on a unit vector $u\in\operatorname{Ran}\Pi_\varepsilon$,

$$
\begin{aligned}
q_L[Au]
={}&\operatorname{Re}\langle Au,A Lu\rangle
+h^2\sum_j\|(\partial_jA)u\|^2\\
&+h^2\operatorname{Re}\sum_j
\langle\partial_ju,[A,\partial_jA]u\rangle.
\end{aligned}
\tag{6}
$$

In particular, the spectral term obeys the whole-packet bound

$$
\left|\langle Au,A Lu\rangle\right|
\le\varepsilon\|A\Pi_\varepsilon\|^2.
\tag{7}
$$

Both $u$ and $Lu$ belong to the same spectral packet. This justifies (7) without replacing its right side by the generally unavailable individual-vector expression $\varepsilon\|Au\|^2$.

Take $A=\chi R(x,V,f)\mathcal C$ for any fixed real polynomial $R$ with the permitted radial coefficients. It is again a fixed Hermitian polynomial multiplier. Its radial derivative costs $O(h^2)$ by (4). Differentiating its scalar-potential factors costs

$$
C_Rh^2(s^2\varepsilon+s)
\tag{8}
$$

by (5). Its Yukawa derivative column costs $O(h^2)$ by (4) and the complete Yukawa column estimate.

For clarity, radial derivatives and scalar-potential derivatives contribute no matrix commutator: their values remain polynomials in the commuting $V,f$. The remaining commutator is a fixed sum of terms with scalar potential weights and factors $f^a[f,\partial_jf]f^b$. The [correlated full Yukawa column](core-yukawa-mass-image.md#actual-yukawa-column), together with (4), therefore gives

$$
h^2\left|\sum_j\langle\partial_ju,[A,\partial_jA]u\rangle\right|
\le C_Rh\delta.
\tag{9}
$$

In the global case this pairing is supported where $\chi_0=1$, so (4) controls the localized ordinary derivative. No global ordinary kinetic bound is required. Combining (6)–(9) yields the useful form of the image estimate

$$
q_L[Au]
\le\varepsilon\|A\Pi_\varepsilon\|^2
+C_R\left[h^2(s^2\varepsilon+s)+h^2+h\delta\right].
\tag{10}
$$

Since $h^2s=h\delta=O(h^{7/4})$ and $h^2s^2\varepsilon=(Nd)^{-1}\varepsilon=O(h^{19/6})$, (3) now makes the spectral term smaller than all leading derivative costs:

$$
\varepsilon\|A\Pi_\varepsilon\|^2
\le C_Rh^{5/3+5/6}=C_Rh^{5/2}.
\tag{11}
$$

Thus $q_L[Au]\le C_Rh^{7/4}$. Separating real and imaginary parts proves the first line of (2) for complex $p$. The same argument applies directly to $A=x\chi p^*p\mathcal C$, which is the image needed for the norm improvement.

## Exact weighted charge pairing

Use the actual radial charge

$$
q_\alpha=h\partial_x-K_\alpha,
\qquad K_\alpha=x^{-1}a_\alpha+x^2b_\alpha,
\qquad b_\alpha^2=2V,
\tag{12}
$$

with $\|q_\alpha z\|^2=q_L[z]$ on the physical form domain. Its exact same-charge anticommutator is

$$
\{K_\alpha,b_\alpha\}
=\frac2x(\mathcal C-hb_\alpha).
\tag{13}
$$

Fix a unit $u\in\operatorname{Ran}\Pi_\varepsilon$, and set

$$
w=\chi u,\qquad P=p^*p,\qquad
\psi=xP\mathcal Cw,\qquad Y=\|p\mathcal Cw\|.
\tag{14}
$$

The multipliers $p,p^*,\mathcal C$ commute, while no commutation with $b_\alpha$ is imposed. Pair (13) with $\psi$, substitute $K_\alpha=h\partial_x-q_\alpha$, and integrate the two radial derivative terms together. Their sum is an endpoint pairing and vanishes. The resulting exact identity is

$$
\begin{aligned}
2Y^2-2h\operatorname{Re}\langle p\mathcal Cw,pb_\alpha w\rangle
={}&-\operatorname{Re}\langle q_\alpha\psi,b_\alpha w\rangle\\
&-\operatorname{Re}\langle b_\alpha\psi,q_\alpha w\rangle.
\end{aligned}
\tag{15}
$$

By the first line of (2), already proved independently of this pairing,

$$
\|q_\alpha\psi\|\le C_ph^{7/8}.
\tag{16}
$$

The scalar moments give $\|b_\alpha w\|+\|pb_\alpha w\|\le C_p$. For the latter, expand $p$ and use boundedness of $f$ and the identity $b_\alpha^2=2V$ while retaining the order $pb_\alpha$.

The other pairing term needs the prior small norm, rather than a bounded norm, of the constraint image. Since $V$ commutes with $P,\mathcal C$,

$$
\begin{aligned}
\|b_\alpha\psi\|
&=\sqrt2\|x\sqrt V P\mathcal Cw\|
\le C_ph^{5/12},\\
\|q_\alpha w\|
&\le\|\chi\|_\infty\sqrt\varepsilon
+h\|\chi'\|_\infty
\le C(h^{5/6}+h).
\end{aligned}
\tag{17}
$$

The half-power weight in the first line follows directly from
$\|\sqrt V P\mathcal Cw\|^2\le\|P\mathcal Cw\|\|VP\mathcal Cw\|$ and (3). It requires no commutation of $b_\alpha$ with $f$.

Equations (15)–(17) therefore imply

$$
2Y^2
\le C_p hY+C_ph^{7/8}+C_ph^{5/4}.
\tag{18}
$$

Young's inequality absorbs the first term at a cost $O(h^2)$. Hence $Y^2\le C_ph^{7/8}$, proving the second line of (2), uniformly on the whole packet unit sphere.

The present derivative bounds do not automatically iterate to a stronger exponent. Already for $A=a(x)\mathcal C$ one has the exact identity $[A,\partial_jA]=a(x)^2[f,\partial_jf]$. This term has no constraint factor, so its available gradient pairing retains the $h\delta=O(h^{7/4})$ error in (9). Improving the packet norm again requires additional cancellation or a stronger estimate for that pairing.

## Domain

All multipliers used above preserve the physical gauge constraint. At fixed rank they are bounded on the relevant compact region, smooth off the origin, and have derivatives bounded by rank-dependent constants times $1+x^{-1}$. Hardy and physical form approximation justify the matrix identity and charge pairing on a ball. On an annulus there is no origin issue. Global vectors are localized by compact radial cutoffs before the charge pairing; native Dirichlet vectors and their multiplier images have zero endpoint trace.

The integration by parts in (15) differentiates the two vectors together, so it remains valid when $p$ has radial coefficients. It does not require a charge to preserve a self-adjoint Dirichlet operator domain. All uniform constants enter through (3)–(5) and the correlated Yukawa column, rather than through the fixed-rank domain approximation.

## Capture and uncertainty consequence

Nonnegativity of the actual output Hamiltonian gives, for every $\tau>0$,

$$
\boxed{
\|\mathbf1_{(\tau,\infty)}(L)\chi p\mathcal C\Pi_\varepsilon\|^2
\le C_{p,\chi,C_0}\frac{h^{7/4}}{\tau}.
}
\tag{19}
$$

This is an absolute capture estimate in the original input norm. Normalization of an arbitrarily small weighted image is not controlled by (19).

There is a conditional relative consequence for the unweighted constraint image on a fixed compact annulus. The established [radial uncertainty identity and lower observation](core-centered-curvature.md#nonzero-observation-and-uncertainty) give

$$
\begin{gathered}
2\operatorname{Re}\langle hw',\mathcal Cw\rangle
=-6h\|x\sqrt Vw\|^2,\\
\|x\sqrt Vw\|^2
\ge c\|\chi u\|^2-Ce^{-c\sqrt{Nd}},\qquad
\|hw'\|\le C\sqrt h.
\end{gathered}
\tag{20}
$$

Consequently $\|\mathcal C\chi u\|\ge c\sqrt h\|\chi u\|^2-Ce^{-c\sqrt{Nd}}$, as already proved there. If $\|\chi u\|\ge a>0$ with $a$ fixed independently of rank, then (2) gives, for sufficiently large rank,

$$
\boxed{
q_L\!\left[\frac{\mathcal C\chi u}{\|\mathcal C\chi u\|}\right]
\le C_a h^{3/4},\qquad
\frac{\|\mathbf1_{(Ah^{3/4},\infty)}(L)\mathcal C\chi u\|^2}
{\|\mathcal C\chi u\|^2}
\le\frac{C_a}{A}.
}
\tag{21}
$$

The fixed positive observation hypothesis is essential. Equation (21) is a much wider spectral scale than the original mass interval; it gives no relative mass-window invariance.

The same uncertainty identity also sharpens the established lower bound for the compact radial mean $m(u)=\chi h\partial_xu$. Indeed $hw'=m(u)+h\chi'u$, and the new upper estimate in (2) gives

$$
\boxed{
\|m(u)\|
\ge c h^{9/16}\|\chi u\|^2-Ch-Ce^{-c\sqrt{Nd}}.
}
\tag{22}
$$

This replaces the previous power $h^{7/12}$, but it still leaves a gap to the upper bound $O(\sqrt h)$. Neither (2), (21), nor (22) separates all centered angular charges, bounds the dimension of the joint constraint band, or decides the original positive point-spectrum question.

## Forty-fifth-batch continuation

The [configuration-frequency continuation](core-configuration-frequency.md) retains the one-particle coefficient norm in both the force and Yukawa commutator. Its gauge and Spin(9) invariant observation gives constraint norm $O(\sqrt h)$ and image energy $O(h^2)$ where that norm is $O(s^{-1})$. No nonvanishing probability in the region is inferred. The unrestricted estimates here remain valid.
