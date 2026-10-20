# Point penalty fixed type ladder

Date: 2026-10-20. Batch: 062. Status: the complete physical rank-three penalty has a discrete harmonic-oscillator ladder in each fixed ordinary rotation type in the small-detuning, large-crossover regime. The proof supplies physical recovery vectors, strong compactness of the extracted radial profile, and matching min-max bounds. New deductions await independent review. No parent eigenstate is constructed or excluded.

The unit [ENTRY](../ENTRY.md) was read fully. The accepted inputs are the [full-angular leading crossover](point-penalty-leading-crossover.md), the [uniform physical crossover](point-penalty-uniform-crossover.md), the [critical reduced resolvent](su3-positive-threshold-endpoint.md), the [finite dressed column](opening-threshold-fast-dressing.md), and the [exact parent block](point-penalty-detuning-crossover.md). The forum is closed and there is no partner unit. No accepted computation or validation is rerun.

## Result

Fix an actual positive SU(2) child point energy $\tau$, and put

$$
H=H_3,\qquad \rho=\langle X\rangle,\qquad
P=\mathbf1_{\{\tau\}}(H),\qquad Q=1-P.
\tag{1}
$$

Use the same fixed neighborhood of $\tau$, with no other child point energy and no other parent eigenvalue. Let $\lambda$ be a fixed ordinary irreducible $\operatorname{Spin}(9)$ representation. The physical $\lambda$-isotypic subspace includes its full representation multiplicity and all magnetic components. The penalty and its reduced restriction use the form

$$
\mathfrak a_{\delta,e}[u]
=\|(H-e)u\|^2+\delta\|\rho u\|^2.
\tag{2}
$$

Denote their ordered levels in that subspace by $\lambda_j^\lambda(\delta,e)$ and $\lambda_j^{Q,\lambda}(\delta,e)$. A repeated representation symbol in this notation is a sector label, not a numerical factor.

Let $\mathscr E_\tau$ be the complete finite physical opening fiber, including the child eigenspace and the center Clifford factor. In the global coefficient realization of the accepted opening, define

$$
\mathcal A_\lambda
=\bigl[L^2(S^8;\mathscr E_\tau)\bigr]_\lambda,
\qquad D_\lambda=\dim\mathcal A_\lambda.
\tag{3}
$$

This is a finite-dimensional angular space. Equivalently, if $V_\lambda$ is the irreducible representation space,

$$
D_\lambda
=\dim V_\lambda\,
\dim\operatorname{Hom}_{\operatorname{Spin}(8)}
\left(V_\lambda|_{\operatorname{Spin}(8)},
\mathscr E_\tau|_{\operatorname{Spin}(8)}\right).
\tag{4}
$$

The actual physical identifications are imposed before taking (3). In the unequal $2+1$ opening there is no additional outer exchange parity. Overlapping directional frames do not contribute additional copies.

If $D_\lambda>0$, then, for every fixed $j\ge1$,

$$
\boxed{
\begin{aligned}
\frac{\lambda_j^{Q,\lambda}(\delta,\tau+\kappa)}
{\sqrt{2\kappa\delta}}
&\longrightarrow
2\left\lfloor\frac{j-1}{D_\lambda}\right\rfloor+1,\\
\frac{\lambda_j^\lambda(\delta,\tau+\kappa)}
{\sqrt{2\kappa\delta}}
&\longrightarrow
2\left\lfloor\frac{j-1}{D_\lambda}\right\rfloor+1,
\end{aligned}
\qquad
\kappa\downarrow0,\quad \delta/\kappa^3\longrightarrow0.
}
\tag{5}
$$

Thus $1,3,5,\ldots$ occur with multiplicity $D_\lambda$. If $D_\lambda=0$, every fixed existing level of both restricted penalties divided by $\sqrt{2\kappa\delta}$ tends to $+\infty$.

The restriction is to one ordinary rotation type, kept fixed throughout the limit. It is not an exact superspin restriction. The result resolves the infinite leading degeneracy of the full-angular theorem: only the first $D_\lambda$ levels in this fixed type have coefficient one. Angular centrifugal splitting within each group, and other corrections below the scale in (5), remain undetermined.

## Scale and accepted physical extraction

Set

$$
k=\sqrt{2\kappa},\qquad
R=(k^2/\delta)^{1/4},\qquad
\Lambda=kR,\qquad
\eta_0=k/R,\qquad S=\eta_0^2=\delta R^2.
\tag{6}
$$

The joint regime is exactly $k\to0$ and $\Lambda\to\infty$. In particular $R\to\infty$ and $S=\sqrt{2\kappa\delta}$.

Consider normalized $u\in Q\mathcal H_\lambda$ with $\mathfrak a_{\delta,\tau+\kappa}[u]\le CS$. Write

$$
\eta=\|(H-\tau-\kappa)u\|,\qquad M=\|\rho u\|.
\tag{7}
$$

Then $\eta=O(\eta_0)$, $M=O(R)$, $\eta M=O(k)$, and $\eta/\kappa\to0$. The accepted fixed-current concentration and extraction apply to these families.

Retain one fixed covariant physical energy factor $F(H)$ and one fixed smooth center factor $\chi(T)$, both equal to one near the relevant energies and with norm at most one. Let

$$
v=F(H)u,\qquad
W=I+X,\qquad
B=HW-W(\tau+T),\qquad
f=\chi(T)W^*v,\qquad T=-\Delta_y/2.
\tag{8}
$$

The map $I$ is the normalized leading opening with its fixed inner cutoff. The correction $X$ is the finite local column from the dressing note. All maps are covariant, so $f$ belongs to the same ordinary type. The complete inner commutator and the proper physical output cutoffs remain in $B$.

The accepted physical estimates used below are

$$
\begin{gathered}
\|f\|\longrightarrow1,\qquad
\|\rho^{-1}v\|\le C\sqrt\eta,\qquad
\||y|f\|\le M+C,\\
(T-\kappa)f=g-b,\qquad
g=\chi(T)W^*(H-\tau-\kappa)v,\qquad
b=\chi(T)B^*v,\qquad \|g\|\le C\eta,\\
\left\|\mathbf1_{\{|T/\kappa-1|>\theta\}}f\right\|
\longrightarrow0
\quad\text{for every fixed }\theta>0.
\end{gathered}
\tag{9}
$$

The last statement is relative kinetic concentration from the leading-crossover proof. The coefficient one in the moment estimate is also from that proof. Norm convergence in the first line applies by homogeneity and polarization to each fixed finite collection of bounded-form vectors. These are full physical estimates before restricting to $\lambda$; they do not assume that the rest of the physical return is closed or gapped.

The finite-column estimate has a local differential realization with some fixed finite order $m_0$:

$$
X=O(r^{-3/2}),\qquad B=O(r^{-3}),
\qquad r=\langle y\rangle,
\tag{10}
$$

from the corresponding finite center Sobolev graph to the physical $L^2$ space. Its proper output satisfies $\rho\le Cr$. The true fixed inner collar contributes bounded local differential maps. Equations (10) therefore yield weighted bounds in terms of $r^{-3/2}\partial^\alpha f$ for $Xf$, and $r^{-2}\partial^\alpha f$ for $\rho Bf$, with $|\alpha|\le m_0$. This use of the finite column is essential to the next estimate.

## Finite angular shell estimate

The space $\mathcal A_\lambda$ consists of finitely many scalar spherical harmonics tensored with the finite fiber. This follows either from the finite branching multiplicity in (4), or by tensoring each finite fiber representation with the fixed $V_\lambda$. Consequently it has a finite maximum harmonic degree. Applying any one of the finitely many Cartesian derivatives required in (10) still gives a fixed finite angular space.

Use the unitary Fourier transform, write $p=|\xi|$, $\omega=\xi/p$, and define a shell profile by

$$
\widehat h(p,\omega)
=R^{1/2}p^{-4}\psi(R(p-k),\omega),
\qquad \psi(t)\in\mathcal A_\lambda.
\tag{11}
$$

For the next estimates assume only that $\psi$ is supported where $k/2\le p\le2k$, and that $\psi\in L^1_t(\mathcal A_\lambda)\cap L^2_t(\mathcal A_\lambda)$. The support in $t$ need not stay fixed as $\Lambda$ grows.

For each fixed harmonic degree $\ell$, radial Fourier inversion contains

$$
r_0^{-7/2}R^{-1/2}
\int (k+t/R)^{1/2}
J_{\ell+7/2}((k+t/R)r_0)\,\psi_\ell(t)\,dt,
\qquad r_0=|y|.
\tag{12}
$$

The fixed-order estimate

$$
|J_{\ell+7/2}(z)|
\le C_\ell\min(z^{\ell+7/2},z^{-1/2}),
\qquad z>0,
\tag{13}
$$

follows from the small-argument and large-argument formulas in [DLMF 10.7.3](https://dlmf.nist.gov/10.7.E3) and [DLMF 10.17.3](https://dlmf.nist.gov/10.17.E3), together with continuity on the intervening compact interval. Equations (12)--(13), summed over the fixed finite harmonic space, give

$$
|\partial^\alpha h(y)|
\le C_\lambda k^{|\alpha|}R^{-1/2}
\min(k^4,r_0^{-4})\|\psi\|_{L^1_t},
\qquad |\alpha|\le m_0.
\tag{14}
$$

In particular, for $1/2<s<9/2$ and $k\le1$,

$$
\boxed{
\|r^{-s}\partial^\alpha h\|
\le C_{\lambda,s}k^{|\alpha|+s-1/2}
R^{-1/2}\|\psi\|_{L^1_t}.
}
\tag{15}
$$

Indeed, the square of the radial integral in (14) is bounded by

$$
C R^{-1}\|\psi\|_{L^1_t}^2
\left[
k^8\int_0^{1/k}\langle r_0\rangle^{-2s}r_0^8\,dr_0
+\int_{1/k}^{\infty}r_0^{-2s}\,dr_0
\right]
\le C R^{-1}k^{2s-1}\|\psi\|_{L^1_t}^2.
\tag{16}
$$

The fixed inner collar has the stronger local bound $Ck^4R^{-1/2}\|\psi\|_{L^1_t}$. Combining (10) and (15), including that collar, proves

$$
\boxed{
\|\rho Bh\|\le C_\lambda k^{3/2}R^{-1/2}
\|\psi\|_{L^1_t},\qquad
\|Xh\|\le C_\lambda kR^{-1/2}\|\psi\|_{L^1_t}.
}
\tag{17}
$$

The powers of $k$ are uniform over the growing shell support in (11). They use the $L^1$ norm of its profile rather than the width of its support. Hard radial momentum cutoffs are allowed: the resulting vectors remain in every fixed center Sobolev graph because $p\le2k$, and the estimates extend from smooth profiles by approximation.

For profiles in any one fixed finite smooth compactly supported space, the moment of the correction has the additional simple bound

$$
\|\rho Xh\|\le C.
\tag{18}
$$

Here the coefficient of $\rho X$ is $O(r^{-1/2})$ outside the collar and bounded inside it, while the finitely many center Sobolev norms are bounded. This estimate is enough to retain the exact leading moment coefficient.

## Reduced resolvent moment

The upper bound requires correcting the complete source in (17). A real-energy distorted-wave moment theorem is unnecessary; a complex spectral parameter at a suitable scale gives an actual physical correction.

For $z=e+i\mu$ in the fixed positive neighborhood, $0<\mu\le1$, put

$$
\mathcal R_Q(z)=Q(H-z)^{-1}Q,\qquad
w=\mathcal R_Q(z)s,\qquad F_s=\|\rho s\|.
\tag{19}
$$

The critical reduced bound gives

$$
\|\rho^{-1}\mathcal R_Q(z)\rho^{-1}\|\le C.
\tag{20}
$$

Since $\rho P$ is bounded, $Q$ is bounded on the weight-one space. The spectral imaginary-part identity then gives

$$
\mu\|w\|^2
=\operatorname{Im}\langle s,\mathcal R_Q(z)s\rangle
\le C F_s^2.
\tag{21}
$$

There is also the first positive moment estimate

$$
\boxed{
\|w\|\le C\mu^{-1/2}F_s,\qquad
\|\rho w\|\le C\mu^{-3/2}F_s.
}
\tag{22}
$$

Here is a direct domain argument for the second inequality. Choose one normalized physical supercharge $D$ with $D^2=H$. Its commutator with a scalar radius cutoff is multiplication by a bounded matrix times the gradient. Let $\rho_L$ be smooth bounded truncations increasing to $\rho$, with uniformly bounded gradients and $\rho_L\le\rho$. Then

$$
c_L=[D,\rho_L],\qquad \|c_L\|\le C,\qquad
[H,\rho_L]=Dc_L+c_LD
\tag{23}
$$

as an identity between the charge form and its dual. From $(H-z)w=Qs$ and (21),

$$
\|Dw\|^2
=\operatorname{Re}\langle w,Qs\rangle+e\|w\|^2
\le C\mu^{-1}F_s^2.
\tag{24}
$$

Use the full resolvent $\mathcal R(z)=(H-z)^{-1}$ only in the following commutator identity:

$$
\rho_L w
=\mathcal R(z)\rho_L Qs
+\mathcal R(z)D c_Lw
+\mathcal R(z)c_LDw.
\tag{25}
$$

It is valid in the form-dual interpretation, so $c_Lw$ need not lie in $D(D)$. On the fixed bounded positive neighborhood,

$$
\|\mathcal R(z)\|\le\mu^{-1},\qquad
\|\mathcal R(z)D\|\le C\mu^{-1},\qquad
\|\rho_L Qs\|\le C F_s.
\tag{26}
$$

Equations (21), (24)--(26) bound the right side of (25) by $C\mu^{-3/2}F_s$, uniformly in $L$. Fatou's lemma gives (22). The full resolvent's possible parent pole is harmless in (26): only its universal nonreal $\mu^{-1}$ bound is used. The improved $\mu^{-1/2}$ bound in (21) is applied exclusively to the true reduced resolvent.

All operators in (19) preserve the fixed ordinary type. No estimate uniform in an angular label tending to infinity is claimed.

## Physical recovery

Let $\psi\in C_c^\infty(\mathbb R;\mathcal A_\lambda)$ be fixed, and take $f_{k,R}$ from (11). For large $\Lambda$, its support is inside $p\in[k/2,2k]$. Radial Plancherel is exact:

$$
\|f_{k,R}\|^2=\|\psi\|^2,\qquad
\widehat{(T-\kappa)f_{k,R}}
=\eta_0 R^{1/2}p^{-4}
\left(t+\frac{t^2}{2\Lambda}\right)\psi(t).
\tag{27}
$$

The exact position formula is

$$
\||y|f_{k,R}\|^2
=R^2\|\psi'\|^2+
\int\frac{\langle\psi(t),(-\Delta_{S^8}+12)\psi(t)\rangle}
{(k+t/R)^2}\,dt.
\tag{28}
$$

The number $12=(9-1)(9-3)/4$ comes from conjugating the radial Fourier measure $p^8dp$ by $p^4$. Since $\mathcal A_\lambda$ is finite dimensional, the second term divided by $R^2$ is $O(\Lambda^{-2})$. Thus

$$
\frac{\|(T-\kappa)f_{k,R}\|^2}{S}
\longrightarrow\|t\psi\|^2,\qquad
\frac{\||y|f_{k,R}\|^2}{R^2}
\longrightarrow\|\psi'\|^2.
\tag{29}
$$

Correct the complete physical source, with

$$
\mu=R^{-1},\qquad z=\tau+\kappa+i\mu,\qquad
w_{k,R}=\mathcal R_Q(z)Bf_{k,R},\qquad
u_{k,R}=QWf_{k,R}-w_{k,R}.
\tag{30}
$$

Equations (17) and (22) give

$$
\|w_{k,R}\|\le Ck^{3/2},\qquad
\|\rho w_{k,R}\|\le Ck^{3/2}R,\qquad
\frac{\mu\|w_{k,R}\|}{\eta_0}\le Ck^{1/2}.
\tag{31}
$$

All three quantities have the required smallness along every sequence in the joint regime. In particular there is no lower bound on $\delta$ by a higher power of $\kappa$.

The exact residual identity is

$$
(H-\tau-\kappa)u_{k,R}
=QW(T-\kappa)f_{k,R}-i\mu w_{k,R}.
\tag{32}
$$

The normalized slow residual in (27) belongs to a fixed finite profile space. Equations (17), (27), and the leading contraction therefore give

$$
\limsup\frac{\|(H-\tau-\kappa)u_{k,R}\|^2}{S}
\le\|t\psi\|^2.
\tag{33}
$$

For the moment, the exact trace-radius splitting of the leading embedding gives

$$
\|\rho If_{k,R}\|^2
=\||y|f_{k,R}\|^2+O(1)+o(R^2).
\tag{34}
$$

The bounded term uses the finite child second moment and the normalized fast moment. The fixed inner cutoff error tends to zero by (14); the child's normalized cut Gram is already part of $I$. Equation (18) makes the finite fast correction $o(R)$ in moment norm. The shell support shrinks toward $p=0$, so $f_{k,R}\rightharpoonup0$; boundedness of the fixed smooth column then gives $PWf_{k,R}\to0$. Its moment also tends to zero because $\rho P$ is bounded. With (31), this proves

$$
\|u_{k,R}\|^2\longrightarrow\|\psi\|^2,\qquad
\frac{\|\rho u_{k,R}\|^2}{R^2}
\longrightarrow\|\psi'\|^2.
\tag{35}
$$

The argument is uniform on every fixed finite profile subspace. Consequently the physical reduced form has recovery subspaces for the limiting form

$$
\mathfrak h[\psi]=\|\psi'\|^2+\|t\psi\|^2
\quad\text{on }L^2(\mathbb R;\mathcal A_\lambda).
\tag{36}
$$

Its operator is $-\partial_t^2+t^2$, with eigenvalues $1,3,5,\ldots$, each repeated $D_\lambda$ times. Approximate any fixed finite group of its Hermite eigenfunctions in the form norm by compact smooth functions, use (33)--(35), and let the approximation error tend to zero. This proves

$$
\limsup\frac{\lambda_j^{Q,\lambda}(\delta,\tau+\kappa)}S
\le 2\left\lfloor\frac{j-1}{D_\lambda}\right\rfloor+1.
\tag{37}
$$

The correcting resolvent acts on the actual complete physical source, including its fixed core contribution and all return channels. The recovery vectors are therefore in the physical reduced sector, rather than in an auxiliary free comparison space.

## Radial compactness

For a bounded-form family from (7)--(9), set

$$
q_{k,R}(t,\omega)
=R^{-1/2}p^4\widehat f(p,\omega),
\qquad p=k+t/R>0,
\tag{38}
$$

and extend it by zero for $t\le-\Lambda$. Its values lie in the same finite-dimensional $\mathcal A_\lambda$. Equation (28), now applied to an arbitrary finite-moment $f$, gives

$$
\|q_{k,R}\|=\|f\|\longrightarrow1,\qquad
\|q_{k,R}'\|\le R^{-1}\||y|f\|
\le M/R+C/R.
\tag{39}
$$

The nonnegative $12/p^2$ term imposes zero trace at $p=0$ on the radial half-line form domain. Hence the zero extension in (38) belongs to $H^1(\mathbb R;\mathcal A_\lambda)$. The derivatives in (39) are uniformly bounded.

A separate tightness estimate is needed: relative kinetic concentration alone would allow a profile to drift to $|t|\to\infty$ while $|t|/\Lambda\to0$. Fix $L>1$ and define

$$
f_{\rm out}
=\mathbf1_{\{k/2\le p\le2k,\ |R(p-k)|>L\}}f,
\qquad h=(T-\kappa)^{-1}f_{\rm out}.
\tag{40}
$$

On this support,

$$
T-\kappa=\eta_0\,t\left(1+\frac{t}{2\Lambda}\right),
\qquad
\frac34\le1+\frac{t}{2\Lambda}\le\frac32.
\tag{41}
$$

Thus $h$ has the form (11), with profile $\psi_h$ satisfying

$$
\|h\|\le \frac{C}{\eta_0 L},\qquad
\|\psi_h\|_{L^1_t}\le\frac{C}{\eta_0\sqrt L}.
\tag{42}
$$

For the second estimate use Cauchy--Schwarz with $|t|^{-1}$ and $\|q_{k,R}\|\le C$; the integral of $|t|^{-2}$ over $|t|>L$ is $2/L$. The growing width of the relative shell costs no additional power of $\Lambda$.

For small $k$, the fixed factor $\chi(T)$ equals one on the support of $h$. Pair the exact equation in (9) with $h$:

$$
\begin{aligned}
\|f_{\rm out}\|^2
&=\langle g,h\rangle-\langle b,h\rangle,\\
|\langle g,h\rangle|
&\le C/L,\\
|\langle b,h\rangle|
&=|\langle v,Bh\rangle|\\
&\le \|\rho^{-1}v\|\,\|\rho Bh\|\\
&\le C\sqrt{\eta_0}\,
k^{3/2}R^{-1/2}\frac1{\eta_0\sqrt L}
\le \frac{Ck}{\sqrt L}.
\end{aligned}
\tag{43}
$$

The pairing is legitimate in the fixed center Sobolev graph even though the radial cutoff in (40) is sharp. Approximation by bounded smooth shell multipliers gives the same identity if desired. It follows that

$$
\boxed{
\|f_{\rm out}\|^2\le C/L+Ck/\sqrt L.
}
\tag{44}
$$

By relative kinetic concentration in (9), the part with $p\notin[k/2,2k]$ tends to zero. Therefore

$$
\lim_{L\to\infty}\limsup
\|\mathbf1_{\{|t|>L\}}q_{k,R}\|=0.
\tag{45}
$$

Finite-dimensional local Rellich compactness, (39), and (45) show that every bounded-form sequence has a subsequence with

$$
q_{k,R}\longrightarrow q
\quad\text{strongly in }L^2(\mathbb R;\mathcal A_\lambda),
\qquad
q_{k,R}\rightharpoonup q\text{ in }H^1,
\qquad \|q\|=1.
\tag{46}
$$

This is the physical compactness statement that fails when the angular type is allowed to grow without bound.

## Lower form and min-max limit

Pass to a subsequence on which both bounded ratios $\eta/\eta_0$ and $M/R$ converge, and let $q$ be the limit in (46). To identify its oscillator potential, take any fixed $\phi\in C_c^\infty(\mathbb R;\mathcal A_\lambda)$ and construct the shell test $h_\phi$ by (11).

The complete source pairing is negligible at the residual scale:

$$
\frac{|\langle b,h_\phi\rangle|}{\eta_0}
\le
\frac{C\sqrt\eta\,k^{3/2}R^{-1/2}}{\eta_0}
\|\phi\|_{L^1_t}
\le Ck\|\phi\|_{L^1_t}\longrightarrow0.
\tag{47}
$$

For the physical residual, keep the coefficient of the leading contraction rather than replacing it by the rough bound for $g$:

$$
\begin{aligned}
|\langle g,h_\phi\rangle|
&=|\langle(H-\tau-\kappa)v,Wh_\phi\rangle|\\
&\le\eta\bigl(\|Ih_\phi\|+\|Xh_\phi\|\bigr)\\
&\le\eta\bigl(\|\phi\|+o(1)\bigr).
\end{aligned}
\tag{48}
$$

Here $\chi(T)h_\phi=h_\phi$ for small $k$, and the second estimate of (17) gives the $o(1)$ term. The slow residual pairing is exactly

$$
\eta_0^{-1}\langle(T-\kappa)f,h_\phi\rangle
=\left\langle
\left(t+\frac{t^2}{2\Lambda}\right)q_{k,R},\phi
\right\rangle.
\tag{49}
$$

Strong local convergence and $\Lambda\to\infty$ identify its limit as $\langle tq,\phi\rangle$. Equations (47)--(49), followed by density, imply

$$
\|tq\|\le\lim\eta/\eta_0.
\tag{50}
$$

Weak lower semicontinuity in (39) likewise gives $\|q'\|\le\lim M/R$. Combining them proves the full lower form inequality

$$
\boxed{
\mathfrak h[q]
\le
\liminf
\frac{\|(H-\tau-\kappa)u\|^2+\delta\|\rho u\|^2}{S}.
}
\tag{51}
$$

No free lower bound has been substituted for the physical penalty: the term $b$ in its exact extracted equation was tested against actual shell columns, and the complete physical residual in (48) retains coefficient one.

Now take orthonormal first $j$ reduced penalty eigenvectors in the fixed type. Equation (37) bounds their scaled forms uniformly. Apply (46) to their finite family and diagonalize the subsequence. Norm convergence in (9), with polarization, makes the limiting profiles orthonormal. Every fixed linear combination satisfies (51), and its physical scaled form is bounded by the $j$th eigenvalue times its norm squared. The limiting oscillator therefore has a $j$-dimensional trial subspace with maximum Rayleigh quotient at most the limiting physical $j$th level. Oscillator min-max gives

$$
2\left\lfloor\frac{j-1}{D_\lambda}\right\rfloor+1
\le
\liminf\frac{\lambda_j^{Q,\lambda}(\delta,\tau+\kappa)}S.
\tag{52}
$$

Together with (37), this proves the reduced assertion in (5).

If $D_\lambda=0$, the covariant extraction in (8) is identically zero in this type. A normalized family with bounded scaled form would contradict $\|f\|\to1$ in (9). Therefore no such family exists, which proves the stated divergence of all reduced levels.

## Full physical ordering

The exact parent moment theorem makes $P\rho^2P$ and $Q\rho^2P$ bounded. In the fixed ordinary type, the full penalty differs by an operator of norm $O(\delta)$ from the block diagonal form

$$
\begin{pmatrix}
\kappa^2 I+\delta P\rho^2P&0\\
0&A_{\delta,\tau+\kappa}^{Q,\lambda}
\end{pmatrix}.
\tag{53}
$$

The parent block may have dimension zero. In the joint regime,

$$
\frac{\kappa^2}{S}=\frac{\Lambda^2}{4}\longrightarrow\infty,
\qquad
\frac{\delta}{S}=R^{-2}\longrightarrow0.
\tag{54}
$$

For $D_\lambda>0$, every fixed bottom level of the block diagonal form consequently comes from the reduced block, and its $O(\delta)$ perturbation is negligible at scale $S$. This proves the second limit in (5). For $D_\lambda=0$, both diagonal blocks diverge at that scale, and the same perturbation estimate gives the full divergence statement.

The theorem concerns the auxiliary compact penalty, including an explicit nonzero residual. It leaves the existence and multiplicity of true parent point spectrum at $\tau$ unchanged. Its new information is the full radial ladder within each fixed admitted ordinary type, proved with the physical source, return, moment, and parent projection retained.
