# Global relative-commutator capture of actual packets

## Result

The fifty-third batch removes the child operator-cylinder hypothesis from a different, global capture estimate. All thirty-six commutator rows enter one Cartesian Ward identity. Its multiplier adapts to the actual row operator norm of the full matrix tuple. Consequently neither a separating spectral projector nor a partition of the actual state into operator-norm shells is required.

This gives an actual-packet localization theorem, with an absorbable full-charge IMS error at the natural radius. The retained region consists of tuples with small commutators relative to their own operator size. It is not yet a cover by the operator-gap cylinders of [the preceding batch](binary-operator-capture.md). The final section gives a concrete diffuse commuting configuration that explains the remaining distinction.

Use traceless Hermitian matrices and the real Hermitian bracket $[A,B]=-i(AB-BA)$. Define

$$
r^2=\sum_{i=1}^9\operatorname{Tr}X_i^2,
\qquad
R(X)=\left\|\sum_{i=1}^9X_i^2\right\|_{\mathrm{op}}^{1/2},
\qquad
F(X)=\left\|\sum_{i<j}[X_i,X_j]^2\right\|_{\mathrm{op}}^{1/2}.
\tag{1}
$$

Both $R$ and $F$ are gauge invariant and invariant under the spatial rotation group. As before, write

$$
q_\tau[\psi]=\frac1{16}\sum_{\alpha=1}^{16}\|Q_{\alpha,\tau}\psi\|^2,
\qquad
\mathcal E_\tau[\psi]=\frac1{16}\sum_{\alpha=1}^{16}\|rQ_{\alpha,\tau}\psi\|^2.
\tag{2}
$$

On the actual Gauss-law space, $q_\tau$ is the physical Hamiltonian form. No separate child Gauss law or fermion-parity hypothesis is imposed.

There are absolute constants $C,c>0$ with the following property. Let $N\ge2$, $a>0$, $0<\epsilon\le1$, and

$$
\boxed{\qquad \tau\epsilon^2a^3\ge C N^{5/2}.\qquad}
\tag{3}
$$

Every actual physical graph vector supported in $r\ge a$ obeys

$$
\boxed{
\|1_{\{F\ge\epsilon R^2\}}\psi\|^2
\le C\exp\left(-c\frac{\tau\epsilon^2a^3}{N^{3/2}}\right)\|\psi\|^2
+\frac{CN^2}{\tau^2\epsilon^2a^4}\,q_\tau[\psi].
}
\tag{4}
$$

The constants are independent of rank and of the geometry of the matrix tuple. There is no upper bound on $r$, no assumed spectral gap, no child operator cutoff, and no restriction to a normal-vacuum or interacting-band subspace. A weighted-energy version follows from $q_\tau[\psi]\le a^{-2}\mathcal E_\tau[\psi]$.

Choose a smooth angle $\beta$ that is zero on $[0,1]$, equals $\pi/2$ on $[2,\infty)$, and has bounded derivative. Set

$$
u(X)=\frac{F(X)}{\epsilon R(X)^2},
\qquad
\chi_0=\cos\beta(u),\quad \chi_1=\sin\beta(u).
\tag{5}
$$

The exact full-charge IMS error satisfies

$$
\boxed{
\begin{aligned}
\mathcal D[\psi]
&:=\int\bigl(|\nabla\chi_0|^2+|\nabla\chi_1|^2\bigr)|\psi|^2\\
&\le\frac{CN}{\epsilon^2a^2}
\exp\left(-c\frac{\tau\epsilon^2a^3}{N^{3/2}}\right)\|\psi\|^2
+\frac{CN^3}{\tau^2\epsilon^4a^6}\,q_\tau[\psi].
\end{aligned}
}
\tag{6}
$$

The analogous error for the weighted form is

$$
\boxed{
\begin{aligned}
\mathcal D_r[\psi]
&:=\int r^2\bigl(|\nabla\chi_0|^2+|\nabla\chi_1|^2\bigr)|\psi|^2\\
&\le\frac{CN}{\epsilon^2}
\exp\left(-c\frac{\tau\epsilon^2a^3}{N^{3/2}}\right)\|\psi\|^2
+\frac{CN^3}{\tau^2\epsilon^4a^6}\,\mathcal E_\tau[\psi].
\end{aligned}
}
\tag{7}
$$

An overall fixed factor in the IMS convention can be included in $C$. These are bounds for the full ambient charge form and its weighted version; no density or orbit term has been omitted.

## Natural-scale consequence

In unit-annulus coordinates, the natural scaling from the preceding batch is

$$
\mathfrak s_N=\sqrt{N^2-1}\,N^{-1/6},
\qquad
\tau=(A\mathfrak s_N)^3.
\tag{8}
$$

For fixed $a>0$, condition (3) holds when $A^3\epsilon^2a^3$ exceeds an absolute constant. Equations (4), (6), and (7) then give, with constants depending only on $a$,

$$
\begin{aligned}
\|1_{\{F\ge\epsilon R^2\}}\psi\|^2
&\le C_a e^{-c_aA^3\epsilon^2N}\|\psi\|^2
+\frac{C_a}{A^6\epsilon^2N^3}\,q_\tau[\psi],\\
\mathcal D[\psi]
&\le\frac{C_aN}{\epsilon^2}e^{-c_aA^3\epsilon^2N}\|\psi\|^2
+\frac{C_a}{A^6\epsilon^4N^2}\,q_\tau[\psi],\\
\mathcal D_r[\psi]
&\le\frac{C_aN}{\epsilon^2}e^{-c_aA^3\epsilon^2N}\|\psi\|^2
+\frac{C_a}{A^6\epsilon^4N^2}\,\mathcal E_\tau[\psi].
\end{aligned}
\tag{9}
$$

Thus a fixed relative-commutator tolerance has an absorbable actual-packet IMS error at the natural radius. For bounded scaled charge energy, the discarded mass is $O(N^{-3})$ plus the stated exponential term.

The parameter tradeoff is also explicit. Taking

$$
\epsilon=\kappa A^{-3/2}\le1
\tag{10}
$$

with sufficiently large fixed $\kappa$ makes the exponential $e^{-c_a\kappa^2N}$ and the IMS energy coefficient $C_a\kappa^{-4}N^{-2}$. Hence a tolerance tending to zero can be obtained if $A$ is allowed to increase. At fixed $A$, this argument does not produce a tolerance tending to zero with rank. For example, $\epsilon_N=N^{-\gamma}$ requires $A_N\gtrsim N^{2\gamma/3}$, and therefore a physical radius at least of order $N^{5/6+2\gamma/3}$ by this estimate.

For polynomial or subexponential growth of $A_N$, the accompanying IMS norm remainder $C_aA_N^3N\kappa^{-2}e^{-c_a\kappa^2N}$ still vanishes. For unrestricted faster growth one can instead choose $\kappa_N^2=C_a[1+N^{-1}\log(2+A_N)]$, with the constant enlarged, to control this norm remainder as well. The vanishing relative tolerance and the energy coefficient then retain their stated forms with $\kappa_N$ in place of $\kappa$.

## Cartesian Ward identity

The canonical charge convention is the one in the supplied [algebra section](../input/openai/threshold-bound-state/sections/02-algebra.tex):

$$
Q_{v,\tau}
=\sum_j\theta(\gamma^jv)\cdot p_j
-\tau\sum_{i<j}\theta(\gamma^{ij}v)\cdot C_{ij},
\qquad C_{ij}=[X_i,X_j].
\tag{11}
$$

For a real Hermitian traceless coefficient tuple $W=(W_{ij})_{i<j}$, put

$$
O_v(W)=-\sum_{i<j}\theta(\gamma^{ij}v)\cdot W_{ij}.
\tag{12}
$$

The average over a real orthonormal spinor basis gives the exact identity

$$
\boxed{
\frac1{16}\sum_{\alpha=1}^{16}
\{Q_{v_\alpha,\tau},O_{v_\alpha}(W)\}
=\tau\sum_{i<j}\langle C_{ij},W_{ij}\rangle+\mathcal R_W.
}
\tag{13}
$$

The scalar first-order term vanishes because the trace of a gamma one-form times a gamma two-form is zero. Orthogonality of the thirty-six gamma two-forms gives the displayed potential term, with no omitted commutator row. The remaining operator is a fermion bilinear in the full Cartesian derivative $DW$.

As a real linear map from $\mathbb R^9\otimes\mathfrak{su}(N)$ to $\Lambda^2\mathbb R^9\otimes\mathfrak{su}(N)$, this derivative obeys

$$
\|\mathcal R_W\|\le C\|DW\|_1.
\tag{14}
$$

Indeed, each rank-one term in a real singular-value decomposition of $DW$ factors into one kinetic Clifford row and one two-form Clifford row. Their CAR norms are bounded by fixed constants times the norms of the two tuple factors. The latter row has thirty-six components, a fixed number. Summing singular values therefore gives (14), without a factor of $N$ or of the fermion-space dimension.

The individual thirty-six vectors $\gamma^{ij}v$ need not be orthogonal. What is needed, and holds exactly, is the spin-averaged identity

$$
\frac1{16}\sum_\alpha O_{v_\alpha}(W)^2
=\frac12\sum_{i<j}|W_{ij}|^2\,\mathbf 1.
\tag{15}
$$

Consequently, for an actual physical vector,

$$
\left|
\left\langle\psi,
\tau\langle C,W\rangle+\mathcal R_W
\,\psi\right\rangle
\right|
\le\sqrt{2q_\tau[\psi]}\,\||W|\psi\|.
\tag{16}
$$

This is an identity in the original coordinates. The Gauss constraint is imposed on the state; no independent block constraint or gauge-slice Hamiltonian is introduced.

## Operator geometry

The row operator represented by $[X_1\ \cdots\ X_9]$ has norm $R$. Hence

$$
\frac r{\sqrt N}\le R\le r,
\qquad
|DR[H]|\le |H|_{\mathrm{HS}}.
\tag{17}
$$

The derivative statement is interpreted almost everywhere, as usual for an operator norm. For a unit vector $v$,

$$
\begin{aligned}
\sum_{i<j}\|C_{ij}v\|^2
&\le2\sum_{i,j}\|X_iX_jv\|^2\\
&\le2R^2\sum_j\|X_jv\|^2
\le2R^4.
\end{aligned}
\tag{18}
$$

The commutator map $C(X)=(C_{ij}(X))_{i<j}$ also satisfies

$$
\|DC(X)[H]\|_{\mathrm{HS}}\le2\sqrt2 R(X)|H|_{\mathrm{HS}}.
\tag{19}
$$

For example, expand $DC_{ij}[H]=[H_i,X_j]+[X_i,H_j]$, use the square inequality, and then use

$$
\sum_j\|[H_i,X_j]\|_{\mathrm{HS}}^2
\le4R^2\|H_i\|_{\mathrm{HS}}^2.
\tag{20}
$$

Equations (18)--(19) imply

$$
F\le\sqrt2R^2,
\qquad
|DF[H]|\le2\sqrt2R|H|_{\mathrm{HS}}.
\tag{21}
$$

These estimates include arbitrary child matrices, arbitrary intercluster geometry, and arbitrary noncommuting tuples.

## Adaptive Haar multiplier

Regard the commutator row as a map $\mathbb C^{36N}\to\mathbb C^N$. Let $u\in\mathbb C^N$ and $v=(v_{ij})_{i<j}\in\mathbb C^{36N}$ be independent Haar unit vectors. With their product probability measure denoted by $\mu$, define

$$
\ell_{u,v}(X)=\operatorname{Re}\sum_{i<j}u^*C_{ij}(X)v_{ij}
=\langle C(X),W_{u,v}\rangle.
\tag{22}
$$

Here $W_{u,v}$ is the constant Hermitian traceless projection of the corresponding rank-one coefficient tuple. Orthogonal projection in the real Hilbert--Schmidt metric gives

$$
|W_{u,v}|_{\mathrm{HS}}\le1,
\quad
|\ell_{u,v}|\le F,
\quad
|D\ell_{u,v}|\le C R.
\tag{23}
$$

Set $b(X)=\epsilon R(X)^2$. For a constant concentration parameter $s>0$, put

$$
h_{u,v}(X)=\frac{\ell_{u,v}(X)}{b(X)},
\qquad
I(X)=\int e^{s h_{u,v}(X)}\,d\mu,
\qquad
\xi(X)=\frac1s\log I(X),
\qquad
d\rho_X=I(X)^{-1}e^{s h_{u,v}(X)}d\mu.
\tag{24}
$$

The symmetry $u\mapsto-u$ implies $\xi\ge0$. Fixed-size spherical caps around a pair of singular vectors realizing $F$ have product measure at least $e^{-C_0N}$ and satisfy $\ell\ge F/2$. Therefore

$$
\xi\ge\frac{F}{2\epsilon R^2}-\frac{C_0N}{s}.
\tag{25}
$$

The exact constants in the cap radii are immaterial; both complex sphere dimensions are fixed multiples of $N$.

Define

$$
G(X)=\int W_{u,v}\,d\rho_X,
\qquad
m(X)=\langle C(X),G(X)\rangle.
\tag{26}
$$

Relative entropy with respect to $\mu$ gives

$$
m=b\int h\,d\rho_X\ge b\xi,
\qquad |G|_{\mathrm{HS}}\le1.
\tag{27}
$$

The Haar construction is invariant under independent unitary transformations of the source and target of the commutator row. In particular, $\xi$ is gauge and spatially invariant, and $G$ transforms covariantly. This remains true after using the invariant scalar $R(X)$ in (24).

All derivatives of the adaptive scale must be retained. Equations (17), (21), and (23) give

$$
|h|\le\frac{\sqrt2}{\epsilon},
\qquad
|Dh|\le\frac{C}{\epsilon R}.
\tag{28}
$$

In particular, differentiating the Gibbs weights gives the real linear-map identities

$$
D\xi=\int Dh\,d\rho_X,
\qquad
DG=s\int (W_{u,v}-G)\otimes Dh_{u,v}\,d\rho_X,
\tag{29}
$$

and hence

$$
|D\xi|\le\frac{C}{\epsilon R},
\qquad
\|DG\|_1\le\frac{Cs}{\epsilon R}.
\tag{30}
$$

The last bound follows by integrating the nuclear norms of the displayed rank-one real maps. There is no trace over the $O(N^2)$ ambient coordinate directions and no additional rank factor. The $DR$ terms are already present in $Dh$.

Use the bounded tilt

$$
g(X)=\exp\bigl(s(\min\{\xi(X),1/4\}-1/4)\bigr),
\qquad
W(X)=g(X)G(X).
\tag{31}
$$

It satisfies

$$
|W|\le g\le1,
\qquad
\|DW\|_1\le\frac{Cs}{\epsilon R}\,g,
\qquad
\langle C,W\rangle=g m\ge\epsilon R^2g\xi.
\tag{32}
$$

The multiplier has only weak first derivatives at operator-norm degeneracies and at the corner in the tilt; those suffice for the charge-form integration by parts. Equivalently, the formulas follow by bounded Lipschitz approximation on compact sets away from $R=0$.

## Actual-state estimate

On $r\ge a$, write

$$
R_*:=a/\sqrt N,
\qquad
B:=\tau\epsilon R_*^2.
\tag{33}
$$

Choose a sufficiently small absolute $c_*>0$ and set

$$
s=c_*\tau\epsilon^2R_*^3.
\tag{34}
$$

Condition (3), with a sufficiently large absolute constant, ensures $s\ge16C_0N$. Smallness of $c_*$ ensures that the derivative error in (32) is absorbed by a fixed fraction of the positive force on $\xi\ge1/8$. More explicitly,

$$
\tau\langle C,W\rangle+\mathcal R_W
\ge c B g\,1_{\{\xi\ge1/8\}}
-CB e^{-s/8}\mathbf1.
\tag{35}
$$

For the low region, use $g\le e^{-s/8}$ and $Cs/(\epsilon R)\le Cs/(\epsilon R_*)\le CB$. For the high region, use $m\ge\epsilon R^2/8$ and $R\ge R_*$. No upper bound on $R$ occurs in either argument.

Let

$$
x=\int_{\{\xi\ge1/8\}}g|\psi|^2,
\qquad M=\|\psi\|^2.
\tag{36}
$$

Since $\||W|\psi\|^2\le x+e^{-s/4}M$, equations (16) and (35) imply

$$
cBx\le CB e^{-s/8}M
+\sqrt{2q_\tau[\psi]}\sqrt{x+e^{-s/4}M}.
\tag{37}
$$

Young's inequality yields

$$
x\le Ce^{-cs}M+\frac{C}{B^2}q_\tau[\psi].
\tag{38}
$$

By (25), $F\ge\epsilon R^2$ implies $\xi\ge7/16>1/4$ and hence $g=1$. Substitution of (33)--(34) proves (4).

The argument first applies to compact physical cores with support separated from $r<a$. On the exterior region the multiplier and its weak first derivative are bounded. Extend it with a fixed inner radial cutoff below the support, apply the Ward identity to graph approximants, and use Fatou's lemma for the nonnegative force. This gives the result on the supported graph domain. Allowing a fixed arbitrarily small enlargement of the exterior region handles support on its boundary. Outer radial cutoff removal produces no new rank-dependent estimate.

## Full-charge cutoff cost

Equations (17) and (21) give, almost everywhere on $R>0$,

$$
\left|D\left(\frac{F}{\epsilon R^2}\right)\right|
\le\frac{C}{\epsilon R}.
\tag{39}
$$

The angle partition (5) therefore satisfies

$$
|\nabla\chi_0|^2+|\nabla\chi_1|^2
\le\frac{C}{\epsilon^2R^2}1_{\{F\ge\epsilon R^2\}}.
\tag{40}
$$

This is an actual ambient derivative. Gauge invariance of the cutoffs preserves the physical subspace, and the ordinary charge-product identity gives the exact quadratic-partition IMS formula. Using $R^{-2}\le N/a^2$ and then (4) proves (6). For the weighted form, instead use the pointwise inequality $r^2/R^2\le N$, apply (4), and use $q_\tau\le a^{-2}\mathcal E_\tau$. This proves (7) without an upper radial bound.

## Remaining diffuse geometry

Small relative commutators do not by themselves produce a macroscopic empty spectral gap. An exact example is

$$
X_1=\operatorname{diag}\left[
\sqrt{\frac{12}{N(N^2-1)}}\left(j-\frac{N+1}{2}\right)
\right]_{j=1}^N,
\qquad
X_2=\cdots=X_9=0.
\tag{41}
$$

It has $r=1$, $F=0$, and $R\asymp N^{-1/2}$. Every spatially rotated separating axis has every adjacent eigenvalue gap at most

$$
\delta_N=\sqrt{\frac{12}{N(N^2-1)}}\asymp N^{-3/2}.
\tag{42}
$$

At (8), even the largest such gap satisfies

$$
\tau\delta_N^3=12^{3/2}A^3N^{-2}.
\tag{43}
$$

Thus at fixed $A$ no ordered binary cut of this tuple satisfies the preceding batch's operator-gap capture condition $\tau\theta^2\delta^3\ge cN$, for $\theta\le1$. The new global filter retains the tuple exactly. This is a geometric limitation of gluing those particular gap cylinders; it is not a counterexample involving a low-energy actual state and does not rule out a different local charge estimate.

One possible next localization uses coarse spectral occupancy. Fix a unit spatial direction $e$, real $t$, width $h>0$, and a smooth real function $f$ with bounded derivative. Put $X_e=\sum_i e_iX_i$ and

$$
p_{e,t,h}(X)
=\frac1N\operatorname{Tr}
f\left(\frac{\sqrt N X_e/r-tI}{h}\right).
\tag{44}
$$

The trace derivative formula and $|X_e|_{\mathrm{HS}}\le r$ give

$$
|Dp_{e,t,h}|
\le\frac{2\|f'\|_\infty}{hr}.
\tag{45}
$$

Indeed, the factor $N^{-1}$ in the normalized trace cancels the two factors $\sqrt N$ coming from the matrix rescaling and the Hilbert--Schmidt norm of $f'$; differentiating $r$ obeys the same bound. Fixed-threshold cutoffs of a fixed finite collection of these occupancies therefore have rank-independent weighted IMS cost $O(h^{-2})$.

Equation (45) supplies a way to separate coarse diffuse spectral geometry without resolving an empty gap of occupancy $1/N$. It supplies no lower bound for the full charge form on that diffuse region. Such a bound, or another argument controlling its actual low-energy mass, remains necessary before this global capture theorem can yield a natural-scale channel cover, a radius theorem, or a conclusion about the target positive point spectrum.

## Precise child-slope condition

There is also a local improvement of the preceding batch's actual fast capture theorem. It is independent of the global commutator theorem above. It replaces a bound on the sizes of the diagonal child blocks by a bound on their variation relative to the separating Sylvester operator.

Let $A=X_9$, with upper and lower spectral groups separated by an ordered gap at least $\delta>0$, and let $P$ and $Q=1-P$ be their spectral projectors. Write

$$
A_+=PAP,\quad A_-=QAQ,\quad
B_i=PX_iP,\quad D_i=QX_iQ,\quad Z_i=PX_iQ
\quad(1\le i\le8).
\tag{46}
$$

On rectangular complex matrices, define

$$
\mathcal L_A(S)=A_+S-SA_-,
\qquad
\mathcal T_X(H)
=\bigl(B_i\mathcal L_A^{-1}H-\mathcal L_A^{-1}H D_i\bigr)_{i=1}^8,
\qquad
\eta(X)=\|\mathcal T_X\|_{\mathrm{HS}\to\mathrm{HS}}.
\tag{47}
$$

This definition permits large child operator norms. For a bound $\eta\le\Lambda$, let $b_\Lambda=\sqrt{1+\Lambda^2}$. With the fast norm

$$
F_{\mathrm f}(X)=\max\left\{
\left\|\sum_iZ_iZ_i^*\right\|_{\mathrm{op}}^{1/2},
\left\|\sum_iZ_i^*Z_i\right\|_{\mathrm{op}}^{1/2}
\right\},
\tag{48}
$$

the actual-packet conclusion becomes

$$
\begin{gathered}
\tau\theta^2\delta^3\ge CN b_\Lambda,
\qquad 0<\theta\le1,\\
\boxed{
\|1_{\{F_{\mathrm f}\ge\theta\delta\}}\psi\|^2
\le C\exp\left(-\frac{c\tau\theta^2\delta^3}{b_\Lambda}\right)\|\psi\|^2
+\frac{C}{\tau^2\theta^2\delta^4}\,q_\tau[\psi].
}
\end{gathered}
\tag{49}
$$

Here the actual state is supported in the ordered-gap region and in $\eta\le\Lambda$. No cutoff on $\eta$ is constructed or differentiated. An angle partition on $F_{\mathrm f}\asymp\theta\delta$ has loss

$$
\boxed{
\mathcal D_{\mathrm f}[\psi]
\le\frac{Cb_\Lambda^2}{\theta^2\delta^2}
\exp\left(-\frac{c\tau\theta^2\delta^3}{b_\Lambda}\right)\|\psi\|^2
+\frac{Cb_\Lambda^2}{\tau^2\theta^4\delta^6}\,q_\tau[\psi].
}
\tag{50}
$$

To see the improvement, for a full ambient variation $H$ set

$$
S=\mathcal L_A^{-1}(PH_9Q),
\qquad
K(H_9)=\begin{pmatrix}0&-S\\S^*&0\end{pmatrix}.
\tag{51}
$$

Then $DP[H_9]=[K,P]$. In the moving frame generated by $K$, the fast rectangular variation is exactly

$$
\dot Z_i=PH_iQ-B_iS+SD_i.
\tag{52}
$$

All terms containing the old $Z_i$ in the frame commutator lie in diagonal blocks. Consequently they do not enter the derivative of a frame-invariant scalar function of the $Z_i$. Denote the Hermitian off-diagonal embedding of (52) by $\mathcal V_XH$. The same factor $\sqrt2$ occurs in the input and output embeddings, so

$$
\|\mathcal V_X\|\le\sqrt{1+\eta(X)^2}.
\tag{53}
$$

Use the preceding batch's horizontal/vertical Haar soft maximum $\Phi(Z)$, with concentration parameter $\lambda$. Its gradient $L=D_Z\Phi$ and Hessian $\mathsf H_Z=D_Z^2\Phi$ satisfy

$$
\sum_i\|L_i\|_{\mathfrak S_1}\le C,
\qquad
\mathsf H_Z=\lambda\operatorname{Cov}_\rho(L_{\mathrm{label}})\ge0,
\qquad
\|\mathsf H_Z\|_1\le C\lambda.
\tag{54}
$$

The first estimate follows from the fixed eight-component rank-one labels; the last is their bounded second moment in the Hilbert--Schmidt metric. Put $G_i=J_PL_i$ with $J_PL=-i[P,L]$, the quarter rotation of the real off-diagonal space. The complete Cartesian derivative is

$$
DG_i[H]=[K(H_9),G_i]+J_P(\mathsf H_Z\mathcal V_XH)_i.
\tag{55}
$$

For a unit vector $u$, the real map $K\mapsto[K,uu^*]$ has rank at most $2N$ and Hilbert--Schmidt operator norm at most $2$, so its nuclear norm is at most $4N$. Apply this to a spectral decomposition of every Hermitian $G_i$. Since $\|H_9\mapsto K(H_9)\|\le\delta^{-1}$, the first term of (55) has nuclear norm at most $CN/\delta$. The ideal property of the nuclear norm controls the second term using (53)--(54). Thus

$$
\boxed{
\|DG\|_1\le C\left[\frac N\delta+\lambda\sqrt{1+\eta^2}\right],
\quad
|D\Phi|\le C\sqrt{1+\eta^2},
\quad
|DF_{\mathrm f}|\le C\sqrt{1+\eta^2}.
}
\tag{56}
$$

There is no $F_{\mathrm f}/\delta$ term in these improved scalar and gradient estimates. The frame term remains present and has the displayed $O(N/\delta)$ nuclear norm.

For completeness, the Haar gradient in each horizontal or vertical concatenation shares the singular vectors of that concatenation and has nonnegative singular-value derivatives. The two products of the matrix with its gradient are therefore positive semidefinite. The ordered Sylvester gap implies that the scalar potential force in the eight-row Ward identity is at least $\delta$ times the radial derivative of $\Phi$, and convexity gives

$$
\mathcal V_\Phi\ge\delta D_{\mathrm{rad}}\Phi\ge\delta\Phi.
\tag{57}
$$

Set

$$
\lambda=\kappa=\frac{c_*\tau\theta\delta^2}{b_\Lambda},
\qquad t=\theta\delta/4,
\qquad g=e^{\kappa(\min\{\Phi,t\}-t)}.
\tag{58}
$$

The entropy requirement $\lambda\theta\delta\gtrsim N$ is exactly the first line of (49), up to absolute constants. Equation (56) gives

$$
\|D(gG)\|_1
\le Cg\left[\frac N\delta+(\lambda+\kappa)b_\Lambda\right].
\tag{59}
$$

For small enough $c_*$ this is absorbed by the full Ward force on $\Phi\ge t/2$. On the complementary set $g$ has the exponential size in (49). The Ward--Cauchy--Young argument of (35)--(38), now with force scale $\tau\theta\delta^2$, proves (49); the last estimate in (56) proves (50). The proof never differentiates $\eta$ and stays in the original Cartesian Gauss-law space.

## Limit of an adaptive separating axis

The exact slope (47) cannot be made uniformly bounded at every commuting tuple merely by selecting an axis and a binary split. Consider the regular polygon configuration

$$
X_1=N^{-1/2}\operatorname{diag}\cos(2\pi a/N),
\qquad
X_2=N^{-1/2}\operatorname{diag}\sin(2\pi a/N),
\qquad
X_3=\cdots=X_9=0.
\tag{60}
$$

It is traceless and has $r=1$. For every separating spatial axis $e$ and every nonempty proper upper spectral group with a positive ordered gap,

$$
\boxed{\qquad\eta(X;e,P)\ge\cot(\pi/N).\qquad}
\tag{61}
$$

Here is the elementary geometric proof. Put $h=2\pi/N$. The projection of $e$ on the polygon plane is nonzero; denote its angle by $\phi$. An upper group consists of consecutive vertices $k,k+1,\ldots,k+m-1$, with indices modulo $N$. Choosing a consistent angular lift, its middle angle is $c=(k+(m-1)/2)h$, and strict separation implies

$$
c-h/2<\phi<c+h/2.
\tag{62}
$$

The pairs $(k,k+m)$ and $(k+m-1,k-1)$ both cross the split. Their chord middle angles are $c+h/2$ and $c-h/2$, respectively. At least one of these angles differs from $\phi$ by at most $h/2$. A chord is perpendicular to its middle radius, so for that crossing pair

$$
\frac{|\text{transverse difference}|}{|\text{axial difference}|}
\ge\cot(h/2).
\tag{63}
$$

Tilting the axis out of the polygon plane can only increase the ratio. On commuting diagonal tuples the map (47) is diagonal on matrix units, and its norm is the maximum of exactly these crossing-pair ratios. This proves (61), including one-vertex groups and their complements.

This last result only excludes a uniform bound on the maximal Hilbert--Schmidt slope obtained by choosing one axis and one split. It does not exclude an improved estimate of the Haar-Hessian-weighted nuclear norm, an average over geometry, or a different full-charge localization. In particular the Haar Hessian at zero fast coordinate contains a factor of order $\lambda/N^2$, so replacing its weighted action by the largest slope may lose useful averaging. Neither (61) nor the diffuse ray (41) is an actual low-energy mass counterexample.

## Fifty-fourth-batch continuation

The fifty-fourth-batch [diffuse-geometry theorem](binary-diffuse-geometry.md) proves conditional actual capture on an open balanced region by averaging the Haar covariance, inverse gaps and force. It also gives an actual smooth bridge partition of the general diffuse sector with rank-independent weighted IMS. Entry into the specified neighborhood and the full bridge/moving-splitting charge remain unproved; the global commutator theorem here is unchanged.
