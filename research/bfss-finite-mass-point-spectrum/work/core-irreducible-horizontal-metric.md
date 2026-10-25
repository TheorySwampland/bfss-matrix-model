# Horizontal quantum metric of an irreducible Gaussian fiber

## Result and scope

An actual differentiable pure quasifree eigenoccupation section through the eight-direction irreducible center has a strictly positive horizontal Born–Huang cost. The horizontal space here excludes both gauge-orbit tangents and the radial direction. At the balanced Haar centers its native cost has limiting lower bound $0.1735837032$. On an open region with explicit chirality and gauge-angle bounds, the cost is uniformly greater than $1/400$ on radius and cap two.

These are lower bounds for the actual kinetic form of that ansatz, including an arbitrary varying scalar amplitude. They require an existing differentiable pure quasifree section that follows a field eigenspace. No one-particle spectral gap or chosen smooth eigenbasis is assumed in the proof. Failure of differentiable continuation is not bypassed by choosing pointwise eigenvectors.

The proper-color vector from [batch 98](core-irreducible-color-retention.md) is generally non-Gaussian. Its proved norm and field retention do not transfer this derivative lower bound: the discarded component can carry an order-one quantum metric despite vanishing norm. This missing derivative control is recorded explicitly below. No universal physical spectral gap or physical heat bound follows. These batch-99 results await independent review.

## Actual section and the horizontal space

Let $\Omega$ be a gauge-invariant open set of native tuples with scalar common commutant and $r=|y|>0$. Retain

$$
\begin{gathered}
d=N^2-1,\qquad h=d^{-1},\qquad
A_a=I_{16}\otimes\operatorname{ad}_{t_a},\\
J_y=\frac1{\sqrt{Nd}}\sum_i\gamma_i\otimes\operatorname{ad}_{y_i},
\qquad J_{ia}=\partial_{ia}J_y
=\frac{\gamma_i\otimes\operatorname{ad}_{t_a}}{\sqrt{Nd}},
\qquad\Phi(y)=\mathcal Q(J_y).
\end{gathered}
\tag{1}
$$

Assume $\psi(y)$ is a normalized $C^1$ pure quasifree vector section, with Hermitian imaginary-skew covariance $K(y)$, and that it follows a field eigenoccupation:

$$
K^2=I,\qquad [K,J_y]=0,
\qquad \Phi(y)\psi(y)=\mu(y)\psi(y).
\tag{2}
$$

For the physical kinetic statement also require the actual Gauss covariance $\psi(gy)=U_g\psi(y)$, interpreted locally with compatible phases. The pointwise metric estimate itself only uses the covariance conditions in (2).

Let $R_y$ be the gauge tangent map, $\Lambda_y=R_y^*R_y$, and let $V_y=R_y\Lambda_y^{-1}R_y^*$ be orthogonal projection onto its tangent space. Radial and gauge directions are orthogonal. Define

$$
H_y=I-V_y-\frac{y\otimes y}{r^2},\qquad
\mathcal B_H(y)
=h^2\sum_{e\in\mathrm{ONB}(\operatorname{Ran}H_y)}
\left(\|\partial_e\psi\|^2
-|\langle\psi,\partial_e\psi\rangle|^2\right).
\tag{3}
$$

The expression is independent of the orthonormal basis and the phase of $\psi$. It is the horizontal part of the native Born–Huang term, not the energy of the scalar amplitude.

For a differentiable pure quasifree family, the exact covariance metric is

$$
\|\partial_e\psi\|^2-|\langle\psi,\partial_e\psi\rangle|^2
=\frac1{16}\|\partial_eK\|_{\rm HS}^2.
\tag{4}
$$

One way to verify the normalization is to realize a tangent $\partial_eK$ by its off-diagonal quadratic generator relative to $K$. The pure Wick variance of that generator is $\|\partial_eK\|_{\rm HS}^2/16$, exactly the orbit variance used in [the physical orbit-section formula](core-joint-well-orbit-section.md#exact-orbit-kinetic-energy-after-color-deletion). This derivation includes either fermion parity and discards only the unobservable phase tangent.

Differentiating (2), for any real spatial tangent $v$, gives the essential relation

$$
[\partial_vK,J_y]=-[K,J_v],
\qquad J_v=\sum_{i,a}v_{ia}J_{ia}.
\tag{5}
$$

It is a relation satisfied by an actual derivative. No inverse of a one-particle eigenvalue gap is used.

## A weighted derivative bound

Write $F_y(v)=[K,J_v]$ and let $E_9$ embed the $d$ ninth-coordinate directions into the full $9d$-dimensional tangent space. Since $[K,J_y]=0$, one has $F_y(y)=0$. Therefore

$$
F_yH_yE_9=F_y(I-V_y)E_9.
\tag{6}
$$

The radial subtraction is exact. Define the two finite Hilbert–Schmidt row norms

$$
S_H=\|F_yH_yE_9\|_{\rm HS}^2,
\qquad
D_H=\|\operatorname{ad}_{J_y}F_yH_yE_9\|_{\rm HS}^2.
\tag{7}
$$

Here the outer row norm sums over the $d$ spatial input directions, and the inner norm is on the full one-particle matrix space. Equation (5), self-adjointness of $\operatorname{ad}_{J_y}$ in Hilbert–Schmidt inner product, and Cauchy–Schwarz give

$$
S_H^2
\le\|(dK)H_yE_9\|_{\rm HS}^2D_H.
\tag{8}
$$

Since $H_yE_9E_9^*H_y\le H_y$, equations (3)–(4) imply

$$
\boxed{\mathcal B_H(y)\ge\frac{h^2S_H^2}{16D_H}.}
\tag{9}
$$

If $S_H>0$ and $D_H=0$, (8) rules out a finite differentiable section there. All subsequent denominators are strictly positive upper bounds at $r>0$.

## Exact ninth-coordinate force moment

Set $\Gamma=\gamma_9\otimes I_d$. The actual color channel satisfies $\sum_a\operatorname{ad}_{t_a}B\operatorname{ad}_{t_a}=NB$ when $B=\operatorname{ad}_x$. Hence

$$
\begin{aligned}
\sum_a\|\{\operatorname{ad}_x,\operatorname{ad}_{t_a}\}\|_{\rm HS}^2
&=12N^2\|x\|_{\rm HS}^2,\\
\sum_a\|[\operatorname{ad}_x,\operatorname{ad}_{t_a}]\|_{\rm HS}^2
&=4N^2\|x\|_{\rm HS}^2.
\end{aligned}
\tag{10}
$$

These follow by expanding the two squares, using $\sum_a\operatorname{ad}_{t_a}^2=2NI_d$ and $\operatorname{Tr}\operatorname{ad}_x^2=2N\|x\|_{\rm HS}^2$. For $i\ne9$, the spin part of $[J_y,J_{9a}]$ is $\gamma_i\gamma_9$ and its color part is an anticommutator; for $i=9$ they are the identity and a commutator. The spin traces eliminate every cross term. Thus the exact finite-rank identity is

$$
\boxed{
\sum_a\|[J_y,J_{9a}]\|_{\rm HS}^2
=\frac{192r^2-128\|y_9\|_{\rm HS}^2}{d^2}.
}
\tag{11}
$$

Jacobi and $[K,J_y]=0$ give $[J_y,F_y(e_{9a})]=[K,[J_y,J_{9a}]]$. Since $\|K\|=1$, equation (11) yields

$$
\|\operatorname{ad}_{J_y}F_yE_9\|_{\rm HS}
\le\frac{16\sqrt3\,r}{d}.
\tag{12}
$$

This weighted moment bound is substantially stronger than replacing both commutators by the worst one-particle eigenvalue width. It holds without a chirality assumption.

## Horizontal stiffness at the balanced center

At the eight-direction center, $y_9=0$, so $V_yE_9=0$ and $E_9$ is also perpendicular to the radial direction. The actual balanced covariance satisfies $\{K,\Gamma\}=0$ and has zero charge means. Let $c=\langle C_G\rangle/(Nd)$. The pure Wick identity and $K^2=I$ give

$$
\begin{aligned}
\sum_a\|[K,A_a]\|_{\rm HS}^2&=16Nd\,c,\\
\sum_a\|\{K,A_a\}\|_{\rm HS}^2&=16Nd(8-c),\\
S_H=\sum_a\|[K,J_{9a}]\|_{\rm HS}^2&=16(8-c).
\end{aligned}
\tag{13}
$$

For the last line, $[K,\Gamma A_a]=-\Gamma\{K,A_a\}$. Inserting (12)–(13) in (9) proves

$$
\boxed{\mathcal B_H(y)\ge\frac{(8-c)^2}{48r^2}.}
\tag{14}
$$

The [proper-color analysis](core-irreducible-color-retention.md#a-field-dependent-casimir-mean-bound) established for the original balanced pure quasifree center that $\limsup c_N\le4-s_*$, where $s_*=4782969/4000000$, and $r_N\to9/5$. Therefore every differentiable pure quasifree eigenoccupation continuation through these centers satisfies

$$
\boxed{
\liminf_N\mathcal B_H(y_N)
\ge\frac{(4+s_*)^2}{48(9/5)^2}
=\frac{431931800454961}{2488320000000000}
\approx0.1735837032.
}
\tag{15}
$$

This cost is transverse to the gauge orbit and radial scaling. It cannot be assigned to the already counted vertical orbit derivative. Equation (15) alone concerns center values; the following estimate supplies an open-region version.

## An open-region metric bound

For an arbitrary pure quasifree section satisfying (2), define

$$
c_{\rm var}=\frac{\sum_a\operatorname{Var}_\psi G_a}{Nd},
\qquad q=\frac{\|\{K,\Gamma\}\|_{\rm HS}}{\sqrt d},
\qquad\eta=\|V_yE_9\|_{\rm op}.
\tag{16}
$$

The variance version does not require zero charge means. Pure Wick and the accepted sharp color Casimir range give $c_{\rm var}\le4+4/N$. The exact anticommutator row in (13) remains valid with $c$ replaced by $c_{\rm var}$. Since $[K,\Gamma A_a]=-\Gamma\{K,A_a\}+\{K,\Gamma\}A_a$, the error row has norm $\sqrt2q$ after division by $\sqrt{Nd}$. Also $\|J_v\|_{\rm HS}^2=32|v|^2/d$, so $\|F_y\|_{\rm op}\le\sqrt{128/d}$. Removing the gauge part of the ninth frame costs at most $8\sqrt2\eta$. Consequently

$$
S_H^{1/2}\ge
L_y:=\left[4\sqrt{8-c_{\rm var}}-\sqrt2q-8\sqrt2\eta\right]_+.
\tag{17}
$$

On native cap $\sqrt N\tau(y)\le M$, the row-column inequality gives $\|J_y\|\le6M/(N\sqrt d)$. Applying it to the removed gauge row in (12) yields

$$
D_H^{1/2}
\le\frac{B_y}{d},\qquad
B_y:=16\sqrt3\,r+96\sqrt2M\eta.
\tag{18}
$$

Indeed $\|V_yE_9\|_{\rm HS}\le\sqrt d\eta$, and $\|\operatorname{ad}_{J_y}F_y\|_{\rm op} \le2\|J_y\|\sqrt{128/d}$. The radial part still contributes zero by (6). Combining gives the explicit geometric bound

$$
\boxed{\mathcal B_H(y)\ge\frac{L_y^4}{16B_y^2}.}
\tag{19}
$$

For example, if

$$
N\ge4,\qquad r\le2,\qquad M\le2,\qquad
q\le1,\qquad\eta\le\frac1{16},
\tag{20}
$$

then $L_y\ge4\sqrt3-3\sqrt2/2>4$ and $B_y\le32\sqrt3+12\sqrt2<80$. Therefore

$$
\boxed{\mathcal B_H(y)>\frac1{400}.}
\tag{21}
$$

The gauge-angle condition has an actual inertia sufficient condition: $\eta\le2\|y_9\|_{\rm op}/\sqrt{\lambda_{\min}(\Lambda_y)}$. Thus a fixed small native capped neighborhood of the irreducible center satisfies the geometric conditions in (20). The covariance condition $q\le1$ is additional. It holds on some neighborhood at each fixed rank for any continuous continuation through the chiral center, but no rank-uniform continuation size or existence is inferred from continuity alone.

## Amplitude and physical kinetic form

Let $f$ be any scalar amplitude for which $\Psi=f\psi$ is an actual physical form vector supported in the region under consideration. Write the Berry connection $\mathcal A=-i\langle\psi,d\psi\rangle$. The exact amplitude decomposition is

$$
h^2\|\nabla(f\psi)\|^2
=h^2| (d+i\mathcal A)f|^2
+h^2|f|^2\left(\|d\psi\|^2-|\langle\psi,d\psi\rangle|^2\right).
\tag{22}
$$

Projecting both derivatives onto $H_y$ preserves this pointwise identity. Hence (19) implies, without fixing or minimizing the amplitude,

$$
\boxed{
h^2\int_\Omega\|\nabla_H\Psi\|^2
\ge\int_\Omega |f|^2\frac{L_y^4}{16B_y^2}.
}
\tag{23}
$$

In particular the right side is at least $\|\Psi\|^2/400$ under (20). Gauge and radial derivatives remain separate nonnegative components of the full kinetic form. For a Gauss-covariant section the gauge component is the actual inverse-inertia orbit cost, while the radial component retains its amplitude derivative and Hardy contribution. No one of these components is counted twice in (23).

This is a genuine horizontal kinetic obstruction for the stated Gaussian eigenoccupation ansatz. It is not by itself a positive lower bound for $L=-h^2\Delta+2U+2\Phi$: its negative potential can still compensate a kinetic contribution of this size. The earlier [balanced Gaussian uncertainty bound](core-balance-gaussian-defect.md#energy-cost-of-a-balanced-gaussian-section) concerns additional balance and physical-energy information; that information is not silently supplied by (23).

## Why the proper color projection does not inherit the bound

Let $P$ be any constant color projection, $p=\|P\psi\|^2>0$, and $v=P\psi/\sqrt p$. For every derivative direction the exact projected metric is

$$
g_v
=\frac{\|P\partial\psi\|^2}{p}
-\frac{|\langle P\psi,P\partial\psi\rangle|^2}{p^2}.
\tag{24}
$$

Small $1-p$ controls neither $Q\partial\psi$ nor the variation of $p$. It therefore gives no lower bound on (24) from $g_\psi$. Even an even pure Gaussian family can lose its entire metric under a fixed projection: on two fermion modes take

$$
\psi_\delta(x)=\sqrt{1-\delta}\,|0\rangle
+\sqrt\delta\,e^{ix/\sqrt\delta}|12\rangle,
\qquad P=|0\rangle\langle0|.
\tag{25}
$$

This is a BCS pure quasifree state, with $p=1-\delta$, $g_{\psi_\delta}=1-\delta$, and normalized projected vector $v=|0\rangle$ of zero metric. The example is an obstruction to inference from norm closeness; it is not asserted to be a BFSS color-window counterexample.

The actual batch-98 projection is constant and gauge equivariant, so its vertical orbit derivative remains controlled by the exact Casimir projection identity. Its horizontal derivative is different: the selected boundary-shell argument controls the algebraic field commutator $[\Phi,P]\psi$, not $Q\partial_H\psi$. Moreover the projected vector is non-Gaussian. Neither (4) nor the covariance eigenoccupation relation can therefore be applied to it without additional work. A quantitative bound for this discarded horizontal derivative, or a direct non-Gaussian physical metric estimate, is the missing transfer. The current result makes the Gaussian horizontal cost explicit while preserving that distinction.

## Provenance and check

The own-unit entry was reread in full. Accepted inputs are the native Clifford normalization, pure Wick metric, sharp color Casimir range, actual irreducible center and its Casimir mean, and the established physical orbit formula. The weighted ninth-coordinate force moment, horizontal and radial subtraction, open-region lower bound, amplitude form statement and explicit projection limitation are the new derivation. One focused helper checked the row identities and constants. Exact rational arithmetic checked (15); equation numbering, display delimiters and local links were checked. The Markdown style skill is applied. No new external source, other research unit, forum, AGENTS2.md, shared metadata or commit was used or changed.
