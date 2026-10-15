# SU(4) pair stratum current

Date: 2026-10-16. Batch: 052. Status: an explicit simultaneous convex extension of the accepted binary potential, exact inactivity of each retained pair, and positivity on the new pair plateau. Positivity through the new normal transition is not proved here. The unit [ENTRY](../ENTRY.md) was read in full. This deduction awaits independent review.

## Result

Let $\Phi_{\rm bin}$ and $w$ be the homogeneous degree-five potential and the common tree weight in [common cluster tree weight](common-cluster-tree-weight.md). Fix its outer binary cone size $\delta$, its positive inner plateau width $\eta$, and its plateau constant $c>0$:

$$
\Phi_{\rm bin}=c r_P^5\quad(s_P/r_P\le\eta),
\qquad
\Phi_{\rm bin}=\rho^5/5
\quad\hbox{outside the binary cones}.
\tag{1}
$$

The same profile can be fixed for the finite mass lists $(1,1,1,1)$ and $(2,1,1)$: take the smaller of their finitely many permitted outer cone constants before making the logarithmic profile. The compatible calculation in [logarithmic cluster flattening](logarithmic-cluster-flattening.md) is valid for both internal dimensions $18$ and $9$.

For sufficiently small fixed $\varepsilon>0$, there is a specified smooth convex homogeneous degree-five potential $\Phi_\varepsilon$ on the punctured SU(4) center space with the following properties.

* It is invariant under spatial rotations and permutations of the four labels.
* Every sufficiently deep original $31$ and $22$ plateau retains exactly the value $c r_P^5$.
* For every pair $p=\{i,j\}$, it is exactly independent of that pair's internal coordinate on a fixed conic neighborhood of the $211$ stratum. This includes its intersection with a broad $31$ or $22$ transition.
* On that exact pair plateau, its common-weight remainder is at least a positive constant times the total radius.

The only new principal-current issue left by this note is the remainder on the normal transition between the pair plateau and $\Phi_{\rm bin}$. Convexity, exact pair compatibility, and gluing at the intersection of pair tubes do not require that remaining estimate.

## Orthogonal pair coordinate

Work in the mass metric on

$$
Z_4=\{(z_1,z_2,z_3,z_4)\in(\mathbb R^9)^4:
z_1+z_2+z_3+z_4=0\}.
$$

For $p=\{i,j\}$ and complementary labels $k,l$, put

$$
x=\frac{z_i-z_j}{\sqrt2},\qquad
c_p=\frac{z_i+z_j}{2},\qquad
y=(c_p,z_k,z_l),
\qquad
s=|x|,\quad R=|y|_{(2,1,1)}.
\tag{2}
$$

Thus $Z_4=X_p\oplus M_p$ orthogonally, where $\dim X_p=9$ and $\dim M_p=18$, and

$$
2c_p+z_k+z_l=0,
\qquad
R^2=2|c_p|^2+|z_k|^2+|z_l|^2,
\qquad
\rho^2=R^2+s^2.
\tag{3}
$$

A binary partition respects $p$ if $i,j$ belong to the same block. There are exactly three such partitions: $\{i,j,k\}\mid\{l\}$, $\{i,j,l\}\mid\{k\}$, and $\{i,j\}\mid\{k,l\}$. In any of their mass-normalized coordinates,

$$
r_P=r_P(y),\qquad
s_P^2=u_P(y)^2+s^2,
\qquad R^2=r_P^2+u_P^2.
\tag{4}
$$

For example,

$$
\begin{array}{c|c|c}
P&r_P^2&u_P^2\\ \hline
\{i,j,k\}\mid\{l\}
&\frac34\left|\frac{2c_p+z_k}{3}-z_l\right|^2
&\frac23|c_p-z_k|^2\\[2pt]
\{i,j\}\mid\{k,l\}
&\left|c_p-\frac{z_k+z_l}{2}\right|^2
&\frac12|z_k-z_l|^2 .
\end{array}
\tag{5}
$$

These are exact identities, including the mass factors. No child spectral projection is involved.

## Radial normal dependence

There is a fixed $a_0>0$ such that throughout $s<a_0R$ every active binary cone respects $p$. Indeed, on a sufficiently narrow binary cone, each pair of labels in different binary blocks has separation at least $c_0\rho$. If that binary partition split $i,j$, it would give

$$
\sqrt2s=|z_i-z_j|\ge c_0\rho,
\tag{6}
$$

contrary to $s<a_0R$ for $a_0<c_0/\sqrt2$. Consequently $\Phi_{\rm bin}$ is exactly radial in the normal variable $x$ on this entire tube. Its local formulas are precisely

$$
\Phi_{\rm bin}(y,x)=
\begin{cases}
r_P(y)^5F\!\left(
\dfrac{\sqrt{u_P(y)^2+|x|^2}}{r_P(y)}\right),
&\text{in a respecting binary cone},\\[4pt]
(R^2+|x|^2)^{5/2}/5,&\text{otherwise}.
\end{cases}
\tag{7}
$$

The formulas match to every order at their boundaries. In particular, no differentiability loss occurs where a pair tube crosses the outer boundary of a broad binary transition.

For any fixed unit vector $e\in X_p$, the restriction

$$
\varphi_p(y,t)=\Phi_{\rm bin}(y,te),\qquad t\ge0,
\tag{8}
$$

is convex in $(y,t)$. It is nondecreasing in $t$: pair exchange makes the restriction even in $t$, and an even convex function is nondecreasing on $[0,\infty)$. On $t<a_0R$, (7) makes (8) independent of the choice of $e$.

## Convex normal replacement

Here is one fully specified class of normal replacements. Choose a smooth nondecreasing function $q$ such that

$$
q=0\text{ on }(-\infty,1/2],\quad
q=1\text{ on }[3/2,\infty),\quad
q(1+t)+q(1-t)=1.
$$

Set

$$
h(t)=1+\int_{1/2}^{t}q(v)\,dv,
\qquad
G_\varepsilon(R,s)=\varepsilon R\,
h\!\left(\frac{s}{\varepsilon R}\right).
\tag{9}
$$

Then

$$
\begin{gathered}
h=1\quad(t\le1/2),\qquad h=t\quad(t\ge3/2),\\
h''\ge0,\qquad h'\ge0,\qquad h-th'\ge0.
\end{gathered}
\tag{10}
$$

The symmetry condition makes $\int_{1/2}^{3/2}q=1/2$, which proves the exact outer identity in (10). Also $(h-th')'=-th''$ and $h-th'=0$ at the outer endpoint. The homogeneous perspective in (9) is therefore convex and nondecreasing in both nonnegative variables. Composition with the two Euclidean norms proves that

$$
(y,x)\longmapsto G_\varepsilon(|y|,|x|)
\quad\hbox{is convex}.
\tag{11}
$$

It is smooth wherever it is used: $R>0$ on $s<2\varepsilon R$, and it is independent of $x$ near $x=0$.

Inside $s<2\varepsilon R$, with $2\varepsilon<a_0$, define

$$
\Psi_{p,\varepsilon}(y,x)
=\varphi_p\bigl(y,G_\varepsilon(R,s)\bigr).
\tag{12}
$$

This is convex. To check that statement directly, apply convexity of $G_\varepsilon$ to two points, use monotonicity of $\varphi_p$ in its last variable, then apply convexity of $\varphi_p$ in all its variables. No positive lower bound for the tangential Hessian is required. This matters at an old binary plateau edge, where that Hessian can vanish to every order.

For $s\ge3\varepsilon R/2$, (12) equals the old potential and agrees with it to all orders. For $s\le\varepsilon R/2$, it is exactly

$$
\Psi_{p,\varepsilon}(y,x)=\psi_{p,\varepsilon}(y)
:=\varphi_p(y,\varepsilon R).
\tag{13}
$$

The center restriction is allowed to change. Requiring it to stay equal to $\varphi_p(y,0)$ is unnecessary for the retained-row comparison. Equation (13) specifies its actual new value.

## Simultaneous extension

Let $D_{p,\varepsilon}=\Psi_{p,\varepsilon}-\Phi_{\rm bin}$ on $s<2\varepsilon R$, and extend it by zero elsewhere. This extension is smooth by the outer identity above. Put

$$
\boxed{
\Phi_\varepsilon=\Phi_{\rm bin}
+\sum_{p\subset\{1,2,3,4\},\ |p|=2}D_{p,\varepsilon}.
}
\tag{14}
$$

Although the six geometric tubes need not be disjoint, their nonzero corrections are disjoint when $\varepsilon$ is sufficiently small compared with $\eta$.

If two small pairs share a label, their three labels have diameter $O(\varepsilon\rho)$. The remaining label is separated from their center by a fixed multiple of $\rho$, so the point lies in a deep $31$ cone. If the pairs are disjoint, both pair diameters are $O(\varepsilon\rho)$ and their centers are separated by a fixed multiple of $\rho$, giving a deep $22$ cone. In either case the binary partition respects both pairs. Replacing either normal radius by $G_\varepsilon\le C\varepsilon\rho$ changes only its internal coordinate and leaves its outer coordinate fixed. Thus, for one finite constant $C_1$, the choice

$$
C_1\varepsilon<\eta/4
\tag{15}
$$

keeps the original point and every replaced point inside the same old binary plateau. Both corrections are identically zero on a neighborhood of the overlap.

At every point, therefore, (14) equals either the old convex function or one convex local function (12). Its Hessian is nonnegative everywhere. It is smooth, homogeneous of degree five, and invariant under permutations and rotations because the construction uses the same scalar profile for every pair and (7) removes the auxiliary direction $e$.

The same argument retains all sufficiently deep binary plateaus. For example, reduce their width from $\eta$ to a fixed smaller width first and then use (15). No modification changes their outer coefficient $c$.

## Actual retained restriction

On the inner pair tube the other five corrections vanish wherever they could overlap, and hence

$$
\boxed{
\Phi_\varepsilon(y,x)=\psi_{p,\varepsilon}(y),
\qquad
D_x\Phi_\varepsilon=0,
\qquad
D_xD^j\Phi_\varepsilon=0\quad(j\ge0).
}
\tag{16}
$$

This holds inside a broad respecting binary transition as well. There (13) is the explicit formula

$$
\psi_{p,\varepsilon}(y)
=r_P^5 F\!\left(
\frac{\sqrt{u_P^2+\varepsilon^2(r_P^2+u_P^2)}}{r_P}
\right).
\tag{17}
$$

Outside the binary cones, when the inserted point remains outside them, its value is $(1+\varepsilon^2)^{5/2}R^5/5$. Formula (13), rather than that special expression, applies at a boundary.

Any two mass-normalized Jacobi coordinate systems on $M_p$ differ by an orthogonal map. Thus the vector field $\nabla_y\psi_{p,\varepsilon}$ is the same field under the actual $211$ coordinate identifications. On the retained physical channel, extend it independently of the entire SU(2) child variable $B_p$, not merely independently of its commuting diagonal coordinate $x$. It then commutes with the complete child Hamiltonian. No discrete child window, moment condition, or child spectral cutoff is introduced.

The strict closed margins of the $211$ cover can be chosen within the inner tube in (16), while the deeper binary charts use the retained plateaus. The [lateral refinement assembly](su4-lateral-refinement-assembly.md) and [projection switch current](su4-projection-switch-current.md) then apply to this common principal field with their full continuous child spaces. They do not supply the missing scalar transition positivity.

## Contracted tree weight

Put $a=9/2$. There are exactly three labeled binary trees containing the pair $p$ as a proper internal node. Write

$$
u_k^2=\frac23|c_p-z_k|^2,\quad
u_l^2=\frac23|c_p-z_l|^2,\quad
v^2=\frac12|z_k-z_l|^2.
$$

Their contribution to the common weight is exactly

$$
\begin{aligned}
w_p^{\rm comp}(y,x)&=s^{-a}B_p(y,s^2),\\
B_p(y,s^2)&=(R^2+s^2)^{-5/2}
\left[
c_1(u_k^2+s^2)^{-a/2}
+c_2(u_l^2+s^2)^{-a/2}
+c_3v^{-a}
\right].
\end{aligned}
\tag{18}
$$

At $s=0$, $B_p(y,0)$ is precisely the three-leaf common tree weight for the masses $(2,1,1)$, with the inherited positive coefficients. This is an equality, not a comparison to a product of arbitrarily chosen Jacobi radii.

The only macro collision sets are $c_p=z_k$, $c_p=z_l$, and $z_k=z_l$. Each lies in one of the respecting old binary plateaus. In a fixed sufficiently small neighborhood of each collision, $\varphi_p(y,\varepsilon R)=\varphi_p(y,0)$ for small $\varepsilon$, since the insertion remains inside that plateau. Consequently all nonzero modifications of the macro restriction lie on a compact angular set on which

$$
\min\{|c_p-z_k|,|c_p-z_l|,|z_k-z_l|\}
\ge\gamma R
\tag{19}
$$

for a fixed $\gamma>0$ depending on the already chosen plateau width. This eliminates deep angular denominators from the active normal-extension problem. It does not make the macro Hessian uniformly positive.

On (19), the exact formula (18) gives

$$
B_p(y,s^2)=B_p(y,0)
\left[1+O\!\left(\frac{s^2}{R^2}\right)\right]
\tag{20}
$$

with the same relative estimate after any fixed number of scaled tangential derivatives. Every tree not containing $p$ has all its cluster radii bounded below by $c\gamma R$. Its weight and its first two tangential derivatives are therefore regular there, and

$$
\frac{w-w_p^{\rm comp}}{w_p^{\rm comp}}
\le C_\gamma\left(\frac{s}{R}\right)^{9/2}.
\tag{21}
$$

The finite constant may depend on the fixed binary profile. No ratio involving a remaining arbitrary child scale occurs.

## Positive pair plateau

The unmodified restriction $\psi_{p,0}(y)=\varphi_p(y,0)$ is exactly the three-macrocenter version of the original binary-profile construction. The finite mass choice made at the start therefore gives

$$
\mathcal R_{B_p(\cdot,0)}[\psi_{p,0}](y)\ge5R.
\tag{22}
$$

Smoothness and evenness of the normal dependence imply, for $0\le j\le4$,

$$
|D_y^j(\psi_{p,\varepsilon}-\psi_{p,0})|
\le C\varepsilon^2 R^{5-j}.
\tag{23}
$$

The difference vanishes in the protected macro-collision neighborhoods just described. On its remaining support, (19) bounds the first two logarithmic derivatives of the macro weight by $CR^{-1}$ and $CR^{-2}$. The exact remainder formula is linear in the potential, so (22)--(23) yield

$$
\mathcal R_{B_p(\cdot,0)}[\psi_{p,\varepsilon}]
\ge(5-C\varepsilon^2)R.
\tag{24}
$$

On the pair plateau the Hessian has no normal or mixed block. Its remainder therefore differentiates each tree weight only in $y$. Equations (20)--(21), and the identity expressing the remainder of a positive weight sum as the corresponding weighted average, show on the nonprotected region that

$$
\mathcal R_w[\psi_{p,\varepsilon}]
\ge\left[
5-C\varepsilon^2-C(s/R)^2-C(s/R)^{9/2}
\right]R.
\tag{25}
$$

For $s\le\varepsilon R/2$ and sufficiently small fixed $\varepsilon$, this is at least $4R$, hence at least a positive fixed multiple of $\rho$. In the protected region the new field is the old binary plateau, where the already established common-weight bound applies. This proves the stated positivity on the entire new pair plateau.

## Remaining normal transition

The simple convex replacement (9) has not been shown to make $\mathcal R_w[\Phi_\varepsilon]$ positive on $\varepsilon R/2<s<3\varepsilon R/2$. Convexity alone does not control the fourth-derivative term in the remainder. A generic small perturbation argument is also insufficient: the normal fourth derivatives have the reciprocal transition-scale factors, and the old tangential Hessian can be degenerate.

One useful variant is to build $G(R,s)=R\sqrt{F(s/R)}$ with $F=t^2$ outside a small interval, $b=F'$, and $1\le d\log b/d\log t\le4$ on a slow logarithmic ramp, followed by the accepted quartic flat start. The inequalities $b\le2t$, $F\ge t^2$, and $b'\ge b/t$ imply

$$
F b'\ge b^2/2,
\tag{26}
$$

so this replacement is again convex and monotone in the two radii. Its leading normal quadratic contribution has the same dimension-nine weighted radial identity as the logarithmic flattening note, with $\lambda=45/4$. Controlling the full composition with (7), including its nonquadratic source terms at an old flat boundary, remains necessary. Neither this variant nor (14) is asserted here to close that calculation.

The construction therefore proves exact global $211$ compatibility, convex assembly, and both the old binary and new pair plateau positivity. It supplies no bounded-current regularization and no unrestricted SU(4) first-moment theorem.
