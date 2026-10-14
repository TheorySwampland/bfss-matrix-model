# Actual packet capture in an operator-gap cylinder

## Result

The fifty-second batch upgrades the normal-vacuum operator capture in [the preceding batch](binary-rank-onset.md) to a bound for actual physical graph vectors. It uses all sixteen canonical charges in the original Cartesian variables. It does not project onto a normal vacuum, discard the orbit square, or replace an actual packet by its quadratic oscillator model.

The estimate is conditional on an ordered spectral gap for the separating matrix and an operator bound for the diagonal blocks of the other eight matrices. There is no prior bound on the off-diagonal fast matrices. The proof first treats two narrow spectral windows; the Haar extension below removes their width restriction. The remaining child operator-cutoff problem is stated explicitly below.

Write $Q_{\alpha,\tau}$ for the canonical charge of coupling $\tau>0$ and

$$
q_\tau[\psi]=\frac1{16}\sum_{\alpha=1}^{16}\|Q_{\alpha,\tau}\psi\|^2.
\tag{1}
$$

On the actual Gauss-law space this is the physical Hamiltonian form, and each selected charge has the same squared norm.

Fix a binary split $N=m+\ell$, numbers $c_+>c_-$, and $\delta=c_+-c_->0$. The separating matrix $X_9$ has exactly $m$ eigenvalues in

$$
I_+=[c_+-\epsilon\delta,c_++\epsilon\delta]
\quad\text{and }\ell\text{ eigenvalues in }\quad
I_-=[c_--\epsilon\delta,c_-+\epsilon\delta].
\tag{2}
$$

Let $P=P(X_9)$ be its upper spectral projector and $P^\perp=1-P$. For $1\le i\le8$, require only

$$
\|PX_iP\|_{\mathrm{op}}+\|P^\perp X_iP^\perp\|_{\mathrm{op}}
\le L\delta,
\tag{3}
$$

where $L$ is fixed independently of rank. These conditions define the operator-gap cylinder used below. They include a fixed cone of center directions and a bounded relative child operator tube. They do not impose separate child Gauss laws or choose a child ground state.

Set $Z_i=PX_iP^\perp$ and use the same intrinsic fast norm as in the preceding batch,

$$
F(X)=\max\left\{
\left\|\sum_{i=1}^8Z_iZ_i^*\right\|_{\mathrm{op}}^{1/2},
\left\|\sum_{i=1}^8Z_i^*Z_i\right\|_{\mathrm{op}}^{1/2}
\right\}.
\tag{4}
$$

There are absolute $\epsilon_0,c>0$ and constants $C_L$ depending only on $L$ such that, for $0<\epsilon\le\epsilon_0$, $0<\theta\le1$, and

$$
\boxed{\quad \tau\delta^3\theta^2\ge C_LN,\quad}
\tag{5}
$$

every actual physical graph vector supported in this cylinder satisfies

$$
\boxed{
\|1_{\{F\ge\theta\delta\}}\psi\|^2
\le C_Le^{-cN}\|\psi\|^2
+\frac{C_L}{\tau^2\theta^2\delta^4}\,q_\tau[\psi].
}
\tag{6}
$$

The constants are uniform in $N,m,\ell,\tau,\delta$. In particular, the energy term is an actual charge-form term, not an assumed normal excitation number. The proof is first on compact physical cores inside the cylinder and then by graph closure; closed spectral-window or block-norm support is allowed with an arbitrarily small fixed enlargement.

## Natural-scale consequence

For a unit balanced two-center configuration with odd $N=2m+1$, the preceding batch's exact identities are

$$
\delta^2=\frac{4N}{N^2-1},
\qquad
\tau=(A\mathfrak s_N)^3,
\qquad
\mathfrak s_N=\sqrt{N^2-1}\,N^{-1/6},
\qquad
\tau\delta^3=8A^3N.
\tag{7}
$$

Thus (5) holds for fixed $\theta,L$ and sufficiently large fixed $A$. For a normalized actual packet of scaled energy $q_\tau[\psi]\le E$ in the cylinder, (6) becomes

$$
\|1_{\{F\ge\theta\delta\}}\psi\|^2
\le C_Le^{-cN}
+\frac{C_LE}{A^6\theta^2N(N^2-1)}.
\tag{8}
$$

The relevant bounded weighted-energy annular packets have $E=O(1)$ in these scaled coordinates. Their transition mass is therefore $O(N^{-3})$, plus an exponential term.

The actual ambient IMS coefficient of an operator cutoff on $F\asymp\theta\delta$ is $O_L((\theta\delta)^{-2})$, as proved in the preceding batch. Consequently (6) yields the homogeneous loss bound

$$
\boxed{
D_{\mathrm{fast}}[\psi]
\le\frac{C_Le^{-cN}}{\theta^2\delta^2}\|\psi\|^2
+\frac{C_L}{\tau^2\theta^4\delta^6}\,q_\tau[\psi].
}
\tag{9}
$$

For (7), the coefficient of the actual charge energy is $C_L/(A^6\theta^4N^2)$, and the norm term is $C_LNe^{-cN}/\theta^2$. This absorbs the formerly bare $O(N)$ fast-cutoff IMS coefficient on actual packets at the natural scale. It is a local improvement inside the child operator cylinder, not a global rank-onset theorem.

In physical variables with coupling one and center gap $d=R\delta$, the equivalent condition and tail estimate are

$$
d^3\theta^2\ge C_LN,
\qquad
\|1_{\{F_{\mathrm{phys}}\ge\theta d\}}\Psi\|^2
\le C_Le^{-cN}\|\Psi\|^2
+\frac{C_L}{\theta^2d^4}\,q_1[\Psi].
\tag{10}
$$

This form also displays the distinction between an ordinary physical energy window and a bounded weighted-energy annular packet.

## Exact charge Ward identity

Use the real Hermitian bracket $[A,B]=-i(AB-BA)$ and the canonical charge convention from the supplied [algebra section](../input/openai/threshold-bound-state/sections/02-algebra.tex):

$$
Q_{v,\tau}
=\sum_j\theta(\gamma^jv)\cdot p_j
-\tau\sum_{j<k}\theta(\gamma^{jk}v)\cdot[X_j,X_k].
\tag{11}
$$

For real Hermitian coefficient matrices $W_i(X)$, $1\le i\le8$, define the odd multiplication operator

$$
O_v(W)=\sum_{i=1}^8\theta(\gamma^{i9}v)\cdot W_i(X).
\tag{12}
$$

The spin trace gives the exact identity

$$
\boxed{
\frac1{16}\sum_{\alpha=1}^{16}
\{Q_{v_\alpha,\tau},O_{v_\alpha}(W)\}
=\tau\sum_{i=1}^8\langle[X_9,X_i],W_i\rangle+\mathcal R_W.
}
\tag{13}
$$

Here $\mathcal R_W$ is the fermion bilinear containing the full Cartesian derivative $DW$. The trace of $\gamma^j\gamma^{i9}$ vanishes, so there is no principal first-order differential term after the spin average. Orthogonality of the gamma two-forms kills every potential row except the $i9$ row. In particular, no transverse slow potential or quadratic fast commutator term survives in that scalar part.

Treat $DW$ as a real linear map from the ambient Hilbert--Schmidt tuple space $\mathbb R^9\otimes\mathfrak{su}(N)$ to $\mathbb R^8\otimes\mathfrak{su}(N)$. Its trace-nuclear norm controls the remaining row:

$$
\|\mathcal R_W(X)\|\le C\|DW(X)\|_1,
\tag{14}
$$

with an absolute constant. To see the rank dependence, take a singular-value decomposition of $DW$. For each rank-one summand the fermion bilinear factors into a kinetic Clifford row and a two-form Clifford row. Their CAR norms are bounded by absolute constants for unit tuple coefficients. Sum the singular values, not the dimensions of the two tuple spaces. The fixed sixteen-spin average introduces no rank factor.

For each unit $v$, the eight vectors $\gamma^{i9}v$ are orthonormal. Thus

$$
O_v(W)^2=\frac12\sum_i|W_i|^2,
\tag{15}
$$

and integration of (13) against an actual physical vector gives

$$
\left|
\left\langle\psi,
\tau\sum_i\langle[X_9,X_i],W_i\rangle+\mathcal R_W
\,\psi\right\rangle
\right|
\le\sqrt{2q_\tau[\psi]}\,\||W|\psi\|.
\tag{16}
$$

All sixteen full charges occur in this identity. It is written before any gauge slice or half-density transformation, so there is no omitted Jacobian, orbit-spin, or reconstructed slow-derivative term. The state obeys the actual Gauss law. The auxiliary multiplier need not preserve the physical subspace: the integration by parts takes place in the ambient space, and no Hamiltonian positivity is applied to $O_v\psi$. It may also be gauge averaged after construction without increasing its source norm.

## Rank-one soft maximum

We construct the coefficient row used in (13). Regard the horizontal and vertical concatenations in (4) as maps between subspaces of $\mathbb C^N$ and $\mathbb C^{8N}$. Use fixed $1/4$-nets of their ambient complex unit spheres, including the negative of every resulting real linear functional. Their cardinality $K$ satisfies

$$
\log K\le C_0N
\tag{17}
$$

for an absolute $C_0$. Each label $a$ gives a real functional $u_a(X)$ of the off-diagonal matrices, with coefficients containing only fixed rank-one matrices and the projectors $P,P^\perp$. The standard two-net inequality gives

$$
0\le \max_a u_a\le F\le2\max_a u_a.
\tag{18}
$$

For example, a horizontal label has

$$
u_a=\operatorname{Re}\sum_{i=1}^8
u^*P X_iP^\perp v_i,
\qquad |u|=1,\quad\sum_i|v_i|^2=1.
\tag{19}
$$

Write $L_{a,i}$ for its derivative in the $X_i$ direction while $P$ is fixed. It is an off-diagonal Hermitian matrix; explicitly,

$$
L_{a,i}=\frac12\left(P^\perp v_i u^*P+P u v_i^*P^\perp\right).
\tag{20}
$$

Its tuple Hilbert--Schmidt norm is bounded by an absolute constant and $\sum_i\|L_{a,i}\|_1\le C$, independently of rank. Define

$$
J_P L=-i[P,L],
\qquad K_{a,i}=J_PL_{a,i}.
\tag{21}
$$

The map $J_P$ is the unit complex structure on the real off-diagonal Hermitian space. Vertical labels obey the same bounds.

For $\lambda>0$, set

$$
\Phi=\lambda^{-1}\log\left(K^{-1}\sum_a e^{\lambda u_a}\right),
\qquad
\pi_a=\frac{e^{\lambda u_a}}{\sum_b e^{\lambda u_b}},
\qquad
m_\lambda=\sum_a\pi_a u_a,
\qquad
h=\frac{\log K}{\lambda}.
\tag{22}
$$

Symmetry of the label set and the entropy identity give

$$
\Phi\ge0,
\qquad
m_\lambda\ge\Phi,
\qquad
\max_a u_a-h\le\Phi\le\max_a u_a,
\qquad
F\le2(\Phi+h).
\tag{23}
$$

Use the soft-maximum coefficient

$$
G_i=\sum_a\pi_a K_{a,i}.
\tag{24}
$$

Its tuple norm is bounded by an absolute constant. The use of $\Phi$, rather than $m_\lambda$, as the subsequent cutoff variable matters: $D\Phi=\sum_a\pi_aDu_a$ has no extra covariance factor.

## Complete derivative bound

The spectral derivative estimate of the preceding batch applies uniformly on (2):

$$
\|DP[H]\|_{\mathrm{HS}}\le C\delta^{-1}\|H\|_{\mathrm{HS}}.
\tag{25}
$$

For a fixed rank-one label, differentiating $K_a$ in $X_9$ factors through a fixed finite collection of vectors of the form $DP[H]u$ and $DP[H]v_i$. Consequently this derivative map has real rank at most $CN$ and Hilbert--Schmidt operator norm at most $C/\delta$. Therefore

$$
\|D K_a\|_1\le\frac{CN}{\delta}.
\tag{26}
$$

This is the crucial rank count. Bounding all color directions independently by the projector derivative would instead introduce an unnecessary $N^2$.

The complete derivative of the scalar label includes the separating-matrix variation of both projectors. By (3), (25), and the fixed rank of its coefficient,

$$
\|Du_a\|_{\mathrm{HS}}
\le C\left(1+L+\frac{F}{\delta}\right).
\tag{27}
$$

This estimate permits arbitrarily large $F$. For instance, a differentiated term is a matrix element of $X_iDP[H]$, and $\|X_i\|_{\mathrm{op}}\le L\delta+F$.

Differentiate (24). The derivative of its weights is a covariance sum of rank-one maps,

$$
DG=\sum_a\pi_aDK_a
+\lambda\sum_a\pi_a(K_a-G)\otimes Du_a.
\tag{28}
$$

The nuclear norm of $a\otimes b$ is $|a||b|$. Equations (26)--(28) prove

$$
\boxed{
\|DG\|_1
\le C\left[\frac N\delta
+\lambda\left(1+L+\frac F\delta\right)\right].
}
\tag{29}
$$

There is no factor equal to the number of net points. There is also no requirement that $F$ already lie in an operator tube.

## Outward force

In the two spectral ranges, write

$$
X_9^+=c_+I+w_9^+,
\qquad X_9^-=c_-I+w_9^-,
\qquad \|w_9^\pm\|_{\mathrm{op}}\le\epsilon\delta.
\tag{30}
$$

For a fixed label, the pairing of $[X_9,X_i]$ with $J_PL_{a,i}$ is the derivative of its linear functional in the direction

$$
Z_i\longmapsto X_9^+Z_i-Z_iX_9^-
=\delta Z_i+w_9^+Z_i-Z_iw_9^-.
\tag{31}
$$

The two error terms contribute at most $2\epsilon\delta F$ for either concatenation label. Averaging with $\pi_a$ and using (23) gives

$$
\begin{aligned}
\mathcal V_\Phi
&:=\sum_i\langle[X_9,X_i],G_i\rangle\\
&\ge\delta m_\lambda-2\epsilon\delta F\\
&\ge\delta\bigl[(1-4\epsilon)\Phi-4\epsilon h\bigr].
\end{aligned}
\tag{32}
$$

This is an actual commutator force in the full charge. It does not use the fast quadratic Hamiltonian or any occupation estimate.

## Bounded exponential multiplier

Choose a sufficiently large absolute $K_0$ and put

$$
\lambda=\kappa=\frac{K_0N}{\theta\delta},
\qquad
t=\frac{\theta\delta}{4},
\qquad
g(\Phi)=\exp\!\bigl(\kappa[\min(\Phi,t)-t]\bigr).
\tag{33}
$$

Then $0<g\le1$, $|g'|\le\kappa g$ almost everywhere, and $h\le\theta\delta/16$ after choosing $K_0\ge16C_0$. Lipschitz smoothing at $t$ can be used without changing any constant.

Apply the Ward identity to $W=g(\Phi)G$. Its full derivative satisfies

$$
\|D(gG)\|_1
\le Cg\left[\frac N\delta
+(\lambda+\kappa)\left(1+L+\frac F\delta\right)\right].
\tag{34}
$$

Indeed, the new derivative term $g'G\otimes D\Phi$ is again rank one. Insert $F\le2(\Phi+h)$ in (34). Choose $\epsilon_0$ small, then increase the constant $C_L$ in (5). Equations (32)--(34) give the pointwise quadratic-form bounds

$$
\tau g\mathcal V_\Phi+\mathcal R_{gG}
\ge c\tau\theta\delta^2g
\quad\text{on }\{\Phi\ge t/2\},
\tag{35}
$$

and

$$
\tau g\mathcal V_\Phi+\mathcal R_{gG}
\ge-C_L\tau\theta\delta^2e^{-cN}
\quad\text{on }\{\Phi<t/2\}.
\tag{36}
$$

For clarity, the constant part of the derivative row is $O_L(N/(\theta\delta))$, whereas the force at $\Phi\asymp\theta\delta$ is $\tau\theta\delta^2$. Their ratio is $O_L(N/(\tau\delta^3\theta^2))$. The part linear in $F$ is absorbed by the part of (32) linear in $\Phi$ under the same condition. On the second region, $g\le e^{-\kappa t/2}=e^{-K_0N/8}$. These observations prove both displayed bounds, including arbitrarily large $F$ in the first region.

Put

$$
x=\int_{\{\Phi\ge t/2\}}g(\Phi)|\psi|^2.
\tag{37}
$$

The source estimate (16), together with $|gG|^2\le Cg^2$, gives

$$
c\tau\theta\delta^2 x
\le C_L\tau\theta\delta^2e^{-cN}\|\psi\|^2
+C\sqrt{q_\tau[\psi]}
\sqrt{x+e^{-cN}\|\psi\|^2}.
\tag{38}
$$

Young's inequality proves

$$
x\le C_Le^{-cN}\|\psi\|^2
+\frac{C_L}{\tau^2\theta^2\delta^4}\,q_\tau[\psi].
\tag{39}
$$

If $F\ge\theta\delta$, then (23) gives $\Phi\ge\theta\delta/2-h>t$. Hence $g=1$ there and its mass is at most $x$. This proves (6).

## Actual cutoff loss

Take a scalar angle function which is constant below $F=\theta\delta$, constant above $F=2\theta\delta$, and has derivative at most $C/(\theta\delta)$. Its cosine and sine give an exact quadratic partition. On its transition region, the intrinsic projector calculation gives

$$
|\nabla F|\le C_L,
\tag{40}
$$

because $F/\delta\le2\theta$ there. This is a bound in the original ambient metric and is gauge invariant. The exact charge IMS formula therefore bounds the loss by

$$
D_{\mathrm{fast}}[\psi]
\le\frac{C_L}{\theta^2\delta^2}
\|1_{\{F\ge\theta\delta\}}\psi\|^2.
\tag{41}
$$

Combining (41) with the actual packet bound proves (9). It does not identify or truncate the packet's fast excitation sector.

On a fixed scaled annulus $a\le r\le b$, the same statement holds for the weighted charge form after multiplying the loss by $b^2$ and using $q_\tau\le a^{-2}\|rQ_{v,\tau}\psi\|^2$. The constants then also depend on the fixed annulus, but remain uniform in rank.

## Extension to an ordered spectral gap

There is a separate strengthening which removes the small-width condition in (2). Assume instead that the upper rank-$m$ and lower rank-$\ell$ spectral groups of $X_9$ are ordered and satisfy

$$
\min\sigma(X_9|_{\operatorname{ran}P})
-\max\sigma(X_9|_{\operatorname{ran}P^\perp})
\ge c_0\delta>0.
\tag{42}
$$

Keep (3). Then (5)--(6) and (9) hold with constants depending only on $c_0,L$. No width or condition-number bound inside either spectral group is needed. Equivalently, one may take $\delta$ to be a prescribed lower bound on the actual ordered gap and take $c_0=1$.

To prove this, replace the finite nets by Haar-distributed rank-one directions. For the horizontal concatenation $Z_h=[Z_1\ \cdots\ Z_8]$, define

$$
I_h(Z_h)=\int\exp\!\left(\lambda\operatorname{Re}u^*Z_hv\right)\,d\sigma(u)d\sigma(v),
\tag{43}
$$

using the unit spheres of the ambient spaces $\mathbb C^N$ and $\mathbb C^{8N}$. Define $I_v$ in the same way for the vertical concatenation and put

$$
\Phi=\lambda^{-1}\log\frac{I_h+I_v}{2}.
\tag{44}
$$

Both functions are convex, even, smooth, and invariant under left and right unitary transformations of their rectangular arguments. A fixed-radius spherical cap around a maximizing pair has measure at least $e^{-C_0N}$ and retains at least half of its maximal matrix element. Thus

$$
0\le\Phi\le F,
\qquad
\Phi\ge F/2-C_0N/\lambda.
\tag{45}
$$

The derivative and covariance arguments (26)--(29) apply to the Haar integral with the same bounds. Each integrand still has a fixed rank-one coefficient; integration does not add a dimension factor. The projector derivative is bounded by $C/(c_0\delta)$ directly from the Sylvester equation between the two ordered spectral groups. This only uses their gap, not their diameters.

The new advantage is an exact force inequality. For a bi-unitarily invariant convex even function of a rectangular matrix, its singular-value derivatives are nonnegative. If $G_h$ is the gradient of $\lambda^{-1}\log I_h$, then

$$
Z_hG_h^*\ge0,
\qquad G_h^*Z_h\ge0.
\tag{46}
$$

These assertions follow by taking a singular-value decomposition. The gradient has the same two singular-vector bases; convexity and evenness in each singular value make its diagonal coefficients nonnegative. Degenerate and zero singular values follow by continuity.

Write $A=X_9|_{\operatorname{ran}P}$, $D=X_9|_{\operatorname{ran}P^\perp}$, and $D_8=I_8\otimes D$. The horizontal drift then satisfies

$$
\begin{aligned}
\operatorname{Re}\operatorname{Tr}
G_h^*(AZ_h-Z_hD_8)
&=\operatorname{Tr}(A Z_hG_h^*)
-\operatorname{Tr}(D_8G_h^*Z_h)\\
&\ge c_0\delta\,D_{\mathrm{rad}}(\lambda^{-1}\log I_h).
\end{aligned}
\tag{47}
$$

The vertical concatenation obeys the same inequality. The gradient of (44) is a positive weighted average of the two gradients. Since $\Phi$ is convex and vanishes at zero, its radial derivative is at least $\Phi$. Consequently the complete Ward force obeys

$$
\boxed{\quad \mathcal V_\Phi\ge c_0\delta\,\Phi.\quad}
\tag{48}
$$

This replaces (32), with no small-$\epsilon$ error. The bounded exponential multiplier argument now proves the stated extension. Haar integration also makes $\Phi$ gauge invariant and its matrix gradient gauge covariant, so its odd multiplier may itself be chosen to preserve the physical subspace.

The original two windows may therefore have any fixed relative width $\epsilon<1/2$, using $c_0=1-2\epsilon$, instead of requiring $\epsilon\le\epsilon_0$. This widens the possible child cylinder, but does not prove that the actual packet is confined to it.

## Coupling-dependent exponential remainder

The exponential remainder can also be sharpened without changing the energy term. In either version of the theorem, replace the choice in (33) by

$$
\lambda=\kappa=a_L\tau\theta\delta^2,
\tag{49}
$$

where $a_L>0$ is sufficiently small, with additional dependence on $c_0$ in the gap-only version. The linear derivative term remains absorbable because its coefficient is now a sufficiently small multiple of the force coefficient. Increasing the constant in (5) ensures the same entropy bound $C_0N/\lambda\le\theta\delta/16$. On the low region the multiplier is bounded by $\exp(-a_L\tau\theta^2\delta^3/8)$.

Thus the factors $C_Le^{-cN}$ in (6) and (9) may be replaced by

$$
C_L\exp(-c_L\tau\theta^2\delta^3).
\tag{50}
$$

At balanced natural scaling this is $C_L\exp(-c_LA^3\theta^2N)$. The energy coefficient and the child-cylinder scope are unchanged.

## Remaining child condition

The estimate proves the fast transition control under (3) and the ordered-gap condition (42), including the two-window cylinder (2). It does not establish that a general actual low-energy packet or the ground state has most of its mass in that cylinder. Localizing to the diagonal child operator condition still has its own transition region. The present Ward force controls $[X_9,X_i]$ between the two separated spectral groups; it supplies no corresponding positive force for a commuting displacement within either group.

In particular, applying (6) to a child-localized ground state retains the complete charge energy of that localization, including its child cutoff derivative. That term cannot be silently set to zero. A rank-uniform control of the child transition mass, or a global construction that changes the spectral clustering before that transition is reached, remains necessary for a global natural-radius onset.

The result does remove one previously independent gap: on any such actual child-localized packet, the additional fast operator cutoff has exponentially small norm error plus a charge-controlled error, and its IMS loss costs only $O(N^{-2})$ of the packet energy at balanced natural scaling. The full normal/Gauss/Jacobian content is already retained through the Cartesian charge identity.

## Source and scope

The accepted inputs are the canonical all-sixteen algebra in the supplied [charge section](../input/openai/threshold-bound-state/sections/02-algebra.tex) and the relative operator spectral-projector geometry and invariant scalar cutoff from [the fifty-first batch](binary-rank-onset.md). The actual packet Ward multiplier, its rank-$O(N)$ spectral derivative, the soft-maximum force estimate and the tail/IMS bound are new derivations in this batch. No fixed-rank convergence theorem is used in place of a rank-uniform bound. No external source, old-file edit, numerical test, point-spectrum claim, or ground-state radius conclusion is used.

## Fifty-third-batch continuation

The [global relative-commutator theorem](binary-child-operator-control.md) gives an actual exterior tail and absorbable full-charge IMS estimate without a child cylinder or separating projector. Its retained diffuse commuting sector is not a cover by the gap cylinders used here. Separately, the local theorem above is sharpened by replacing child operator size with the exact transverse Sylvester slope and retaining the full moving-frame derivative.
