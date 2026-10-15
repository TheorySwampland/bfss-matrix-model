# Multi-child threshold response

Date: 2026-10-16. Batch: 048. Status: a full-channel weighted $C^1$ theorem through arbitrary inherited child thresholds, with an explicit conditional transfer criterion for an interacting compact-source response. The free-channel theorem retains the complete self-adjoint child spectra and all center angular modes. The new deduction awaits independent review. The unit [entry](../ENTRY.md) was read in full.

## Result

Fix a proper partition $(n_1,\ldots,n_r)$, $r\ge2$. On the complete physical internal graded tensor product, including the finite center Clifford factor, let

$$
B=\sum_{a=1}^r H_{n_a}^{\rm phys}\ge0,\qquad
K=B\otimes I+I\otimes T_C,\qquad
T_C=-\tfrac12\Delta_C,\quad C\in\mathbb R^d,\quad d=9(r-1)\ge9.
\tag{1}
$$

These are the original self-adjoint child operators, not complex-distorted children. The sum is their actual tensor form realization. Restrict by the actual finite equal-block exchange action when required. Let

$$
w_q(C)=\langle C\rangle^{-q},\qquad
\mathcal H_q=\{u:\langle C\rangle^q u\in\mathscr H_K\},\qquad q>2.
\tag{2}
$$

The weights act only in the center variables and commute with every child operator. Then the two physical families

$$
R^\pm(E)=\lim_{\eta\downarrow0}(K-E\mp i\eta)^{-1}
\tag{3}
$$

exist in $\mathcal B(\mathcal H_q,\mathcal H_{-q})$, and each is $C^1$ through every real energy. More precisely, on each closed half-plane the resolvent and its complex derivative extend continuously in this operator norm, with bounds uniform over all real energies and all spectral heights. In particular,

$$
\boxed{
\begin{aligned}
\sup_{E\in\mathbb R,\ \eta\ge0}
\bigl(\|R(E\pm i\eta)\|_{\mathcal H_q\to\mathcal H_{-q}}
+\|R'(E\pm i\eta)\|_{\mathcal H_q\to\mathcal H_{-q}}\bigr)&<\infty,\\
\|R(E\pm i\eta)-R^\pm(E)\|_{\mathcal H_q\to\mathcal H_{-q}}
&\le C_q\eta.
\end{aligned}
}
\tag{4}
$$

At $\eta=0$ the notation in (4) means the boundary family for that sign. The constants depend on $d$ and $q$, but not on the number, multiplicity, or spectral type of internal states. No internal spectral window, child limiting absorption principle, or center angular cutoff is used.

For every

$$
0<\alpha<\min\{1,q-2\},
\tag{5}
$$

the derivative is also uniformly $\alpha$-Hölder on each closed half-plane. The same $C^1$ conclusion holds from the full weighted channel form antidual to its form domain on bounded energy-height sets, as proved below.

This theorem concerns the exact full product channel. The accepted general-rank Schur bounds do not yet transfer it to the actual interacting exterior. The missing weighted coupling and transformed-source estimates are stated explicitly at the end.

## Weighted free propagation

The scalar free propagator has kernel

$$
e^{-itT_C}(C,D)
=(2\pi i t)^{-d/2}\exp\left(\frac{i|C-D|^2}{2t}\right),\qquad t\ne0.
\tag{6}
$$

If $q_0>d/2$, its weighted Hilbert--Schmidt norm satisfies

$$
\|w_{q_0}e^{-itT_C}w_{q_0}\|
\le\|w_{q_0}e^{-itT_C}w_{q_0}\|_{\rm HS}
=(2\pi|t|)^{-d/2}\|w_{q_0}\|_2^2.
\tag{7}
$$

Interpolate this bound with unitarity. On the strip $0\le\operatorname{Re}\zeta\le1$, use the operator family

$$
F_t(\zeta)=\langle C\rangle^{-q_0\zeta}
e^{-itT_C}\langle C\rangle^{-q_0\zeta}.
\tag{8}
$$

At the first boundary the two multipliers are unitary. At the second boundary their imaginary powers are unitary outer factors of the weighted operator in (7). The three-lines estimate, first on compact test vectors and then by density, gives decay exponent $dq/(2q_0)$ at $\zeta=q/q_0$ whenever $q\le q_0$. Choosing $q_0$ just above $\max\{q,d/2\}$ proves

$$
\boxed{
\|w_qe^{-itT_C}w_q\|
\le C_{q,\rho}\langle t\rangle^{-\rho}
\quad\text{for every }0<\rho<\min\{q,d/2\}.
}
\tag{9}
$$

For bounded $t$, the contraction bound suffices. The proof is in the entire center space and includes all angular harmonics at once. It is not an estimate whose constant depends on a chosen angular degree.

The physical internal operator is self-adjoint, so

$$
e^{-itK}=e^{-itB}\otimes e^{-itT_C},\qquad
\|w_qe^{-itK}w_q\|=\|w_qe^{-itT_C}w_q\|.
\tag{10}
$$

Although the full weighted operator need not be Hilbert--Schmidt when the internal space is infinite dimensional, its operator norm obeys (9) exactly by this tensor identity. Radial center weights and the propagator commute with physical equal-block exchange. Restriction to its fixed subspace preserves the bound.

## Boundary derivative by an absolutely convergent integral

For $\operatorname{Im}z>0$, the weighted resolvent is

$$
\begin{aligned}
w_q(K-z)^{-1}w_q
&=i\int_0^\infty e^{itz}\,w_qe^{-itK}w_q\,dt,\\
\partial_z\{w_q(K-z)^{-1}w_q\}
&=-\int_0^\infty t e^{itz}\,w_qe^{-itK}w_q\,dt.
\end{aligned}
\tag{11}
$$

Initially the first identity follows from the self-adjoint resolvent integral. Since $q>2$ and $d/2>2$, choose $2<\rho<\min\{q,d/2\}$ in (9). Both integrals in (11) are then absolutely convergent in operator norm even at $\operatorname{Im}z=0$. Dominated convergence proves continuous extension and differentiation through every boundary energy. The incoming formula uses $-i\int_0^\infty e^{-itz}e^{itK}\,dt$ and is proved in the same way.

The integrable bounds have no dependence on $\operatorname{Re}z$. They prove the first line of (4). Integrating the derivative on a vertical segment proves its second line. If $z,w$ are on the same closed half-plane, then

$$
|e^{itz}-e^{itw}|\le C_\alpha |t(z-w)|^\alpha
\tag{12}
$$

for $0<\alpha\le1$, using the bounded exponential on the joining segment and the bound by two. Choose $\rho>2+\alpha$ in (9); the second integral in (11) then proves the asserted Hölder estimate. For $d\ge9$, condition (5) permits precisely this choice. No continuation from the outgoing side to the incoming side is claimed; their values can differ in open channels.

The same argument without the factor $t$ proves weighted norm-continuous boundary values for every symmetric weight $q>1$. The additional weight in (2) supplies the first energy derivative.

## Complete child spectrum

The internal spectral theorem gives a second description of the same result:

$$
w_qR(z)w_q
=\int_{[0,\infty)}^{\oplus}
w_q(T_C-(z-\lambda))^{-1}w_q\,dE_B(\lambda).
\tag{13}
$$

The scalar estimate from (11) is uniform for all shifted real energies $E-\lambda$, including zero and arbitrarily negative values. Its derivative modulus is uniform as well. Thus (13) may be differentiated and taken to the boundary in direct-integral operator norm. This does not use a density, boundary resolvent, or limiting absorption estimate for the child spectral measure.

In particular an internal atom at $\lambda_0$ contributes exactly

$$
\mathbf1_{\{\lambda_0\}}(B)\otimes(T_C-(z-\lambda_0))^{-1}.
\tag{14}
$$

It is retained with its entire multiplicity. Adding free center motion turns its internal eigenpole into a channel opening; (14) is not a discarded finite-rank block. A child zero eigenprojection, continuous spectrum near zero, a generalized child zero resonance, and further inherited threshold structure all remain inside $E_B$. None requires a separate regularity hypothesis here. The product-channel estimate does not assert absence of any such child phenomenon.

The full free product $K$ itself has no $L^2$ eigenstate: after the internal spectral decomposition, a fixed energy would require the center Fourier function to be supported on a sphere, or on a point at an opening, both of Lebesgue measure zero. The physical exchange restriction cannot add one. An actual interacting parent may still have a genuine finite-rank eigenpole produced by core matching; (4) is not an estimate for that inverse.

## Symmetric weight range

The sufficient range $q>2$ has no upper endpoint. It is also the sharp range for a norm-$C^1$ statement through zero on unrestricted symmetric weighted spaces. This sharpness concerns the weighted operator norm, not an individually fixed compact source.

It suffices to take $B=0$. At zero, the formal energy derivative is $T_C^{-2}$, whose kernel is a nonzero constant times $|C-D|^{4-d}$ because $d>4$. For a smooth nonnegative $\phi$ supported in a fixed annulus, let

$$
f_L(C)=L^{-q-d/2}\phi(C/L),\qquad L\to\infty.
\tag{15}
$$

Its $\mathcal H_q$ norm remains bounded above and below. On another fixed rescaled annulus, the $\mathcal H_{-q}$ norm of $T_C^{-2}f_L$ is bounded below by $cL^{4-2q}$. Thus a bounded zero derivative cannot exist when $q<2$.

At $q=2$, compare the negative energies $z_L=-L^{-2}$ to zero. The same rescaling converts

$$
\bigl[(T_C+L^{-2})^{-2}-T_C^{-2}\bigr]f_L
\tag{16}
$$

into a fixed nonzero profile with an $\mathcal H_{-2}$ norm bounded below. For example, positivity of the heat kernel shows that $T_C^{-2}-(T_C+1)^{-2}$ applied to nonnegative nonzero $\phi$ is nonzero on the chosen annulus. Any norm-continuous derivative at zero would have to agree with $T_C^{-2}$ on compact test vectors, contradicting (16). Hence the endpoint does not give norm-$C^1$ regularity. A particular compact response is allowed to use any stronger source weight and is not ruled out by this endpoint obstruction.

## Full energy-antidual lift

Let $\mathcal V=D((K+1)^{1/2})$ be the complete channel form domain, with norm

$$
\|u\|_{\mathcal V}^2
=\|u\|^2+\|B^{1/2}u\|^2+\tfrac12\|\nabla_Cu\|^2.
\tag{17}
$$

Define center-weighted form spaces and their antiduals by

$$
X_s=\{u:\langle C\rangle^s u\in\mathcal V\},\qquad
Y_s=(X_{-s})^*.
\tag{18}
$$

The full internal energy remains in (17). No bound on an individual child momentum or an unbounded orbital generator is substituted for it.

For any fixed finite collection of weights, choose $c>0$ large enough and put $M=K+c$. Then

$$
M^{-1}:Y_s\longrightarrow X_s
\tag{19}
$$

is bounded for each of those weights, with constants independent of the internal spectrum. Indeed, conjugating by $\langle C\rangle^s$ leaves the child form unchanged and changes the real part of the center kinetic form by

$$
-\tfrac12 s^2|\nabla_C\log\langle C\rangle|^2.
\tag{20}
$$

This bounded negative term is absorbed in $c$. The first-order terms are form bounded. Weighted Lax--Milgram, justified first with bounded truncated weights, proves (19).

The following identities hold off the real spectrum, with $a_z=z+c$:

$$
\begin{aligned}
R(z)&=M^{-1}+a_zM^{-2}+a_z^2M^{-1}R(z)M^{-1},\\
R'(z)&=M^{-1}\bigl[I+2a_zR(z)+a_z^2R'(z)\bigr]M^{-1}.
\end{aligned}
\tag{21}
$$

On the right sides use the already proved Hilbert weighted resolvent and derivative. The outer factors in (19) map $Y_q$ into $\mathcal H_q$ and $\mathcal H_{-q}$ into $X_{-q}$. Thus (21) proves, for $q>2$,

$$
\boxed{
R^\pm(z),\ \partial_zR^\pm(z)\in\mathcal B(Y_q,X_{-q}),
}
\tag{22}
$$

with a continuous derivative on each closed physical half-neighborhood. The bounds are uniform on bounded energy-height sets and retain the Hölder modulus in (5). Integrating the derivative gives the corresponding linear spectral-height estimate. All statements restrict to the physical exchange space because radial center weights and $M$ commute with that action.

## Compact source response

Let $S(z):\mathscr E\to Y_q$ be a holomorphic source column from a fixed finite-dimensional matching space, with locally bounded derivative in that topology; $q>2$. A source smooth and compact in all child and center coordinates is an example. Compactness in the children is not needed for this channel theorem: a source with an arbitrary internal tail is permitted whenever its complete $Y_q$ norm and derivative are controlled.

For a holomorphic elliptic contribution $\mathcal E(z)$ define

$$
\mathcal C(z)=\mathcal E(z)+S(\bar z)^*R(z)S(z).
\tag{23}
$$

The adjoint row is understood in the weighted form duality. Equations (22)--(23) give a $C^1$ boundary response on each physical side through every inherited threshold, with

$$
\begin{aligned}
\mathcal C'(z)={}&\mathcal E'(z)
+S'(\bar z)^*R(z)S(z)
+S(\bar z)^*R'(z)S(z)\\
&+S(\bar z)^*R(z)S'(z).
\end{aligned}
\tag{24}
$$

Consequently $\|\mathcal C(E\pm i\eta)-\mathcal C^\pm(E)\|\le C_J\eta$ on any bounded closed interval with bounded source data. This is a compact-response statement for the full channel, including the actual transformed source if it has the stipulated weighted bounds. It does not replace a transformed source with its compact part.

## Conditional interacting transfer

The exact corrected-source method of [compact response differentiation](positive-threshold-compact-response-c1.md) now extends to an unrestricted internal child space provided its interaction hypotheses are supplied. The required hypotheses are explicit. On a bounded physical half-neighborhood assume

$$
\begin{aligned}
G_z=(K-z+V_z)^{-1}&:Y_{s_0}\to X_{-s_0}
&&\text{bounded and norm-continuous},\qquad s_0>1,\\
V_z,\ V_z'&:X_{-s_0}\to Y_q
&&\text{bounded and continuous},\qquad q>\max\{2,s_0\},
\end{aligned}
\tag{25}
$$

with $V_z$ holomorphic in that stronger topology across the real interval and with the physical reflection relation. Require the complete source column and its derivative to lie in $Y_q$; retain its complementary and elliptic source terms as well. Put $u_z=G_zS(z)$ and $j_z=S(z)-V_zu_z$. Then $j_z\in Y_q$ continuously, and the exact finite-difference identity gives the derivative of the fixed-source part as

$$
\partial_z(S^*G_zS)
=j_{\bar z}^*R'(z)j_z-u_{\bar z}^*V_z'u_z.
\tag{26}
$$

Both pairings are now controlled by (22) and (25). Varying sources add the two differentiated column terms from (24), with $G_z$ in place of $R(z)$. This proves $C^1$ compact response under (25), without differentiating the weaker boundary inverse $G_z:Y_{s_0}\to X_{-s_0}$. The incoming reflected row is essential. The argument retains all internal spectra and therefore does not fail merely because a child threshold is nested or a child continuum is present.

A four-weight gain $V_z:X_{-s_0}\to Y_{4-s_0}$ with $1<s_0<5/4$ satisfies the stronger-source part of (25). More generally a gain $\beta$ suffices for that part when $q=\beta-s_0>\max\{2,s_0\}$. The initial bounded interacting inverse in the first line remains a separate requirement.

## Actual coupling boundary

The accepted general-rank [vacuum reduction](fixed-rank-vacuum-reduction.md) and [local Schur construction](fixed-rank-complement-schur.md) give decaying annular form errors for the actual global map on its padded low-potential support. Their general retained estimate is only of order $R^{-1/2}$, while the mixed estimate is of order $R^{-1}$. They do not establish (25), a four-weight interaction, or the required weighted tails of the transformed source at arbitrary rank.

In particular the existing retained estimate treats a normal fermion curvature contribution of order $\kappa/\rho$ without a stronger vacuum-expectation cancellation. Compactness or extra moments of a finite child point band would not by itself repair that bulk estimate. A possible improved expectation calculation is a new task; no such cancellation is assumed here. The low-potential restriction and its child-dependent cutoff also do not commute with the full internal Hamiltonian, so they cannot be inserted into (13) as harmless spectral multipliers.

The new proved conclusion is therefore the exact unrestricted channel estimate (4), its full form lift (22), and the source response (24). The conditional transfer (25)--(26) identifies what an actual interacting construction must still prove. The stronger filtered interaction available in the earlier finite-child construction can use this criterion, but it is not silently extended to all ranks. Genuine parent eigenpoles and the finite matching problem remain untouched.
