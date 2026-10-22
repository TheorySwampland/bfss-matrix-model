# Charged macro child transfer

Batch 75 continuation: the [coherent normal reference return](core-macro-normal-reference-return.md) removes the normal factor on a quantitatively covered source while retaining every child covariance. Wide collars give an actual mass-order ordinary return and identify the correlated child core that remains. The comparison below is the native input to that result.

The actual two-block native operator admits a comparison with its **complete ordinary children** whose error tends to zero at large block separation, even when the ordinary residual radius is not small. The comparison retains the full quadratic normal Hessian and all cross fermions together. Their linear trace variations cancel because the internal child matrices are traceless. The remaining normal vacuum deficit is of order $L^2/X$, rather than the preceding order-$L$ scalar loss.

A narrow spatial angular frame allows all additional gauge-orbit kinetic squares to remain nonnegative and be dropped. Their spectator charge is never bounded by a child fermion Casimir. The result therefore holds with an arbitrary unitary spectator gauge representation, including charged ancestor normal variables. The actual normal excitation operator is retained. After absorbing the full normal–child Yukawa mixing, the new native form bound is

$$
H_{N,\Omega,J}\ge H_m+H_n+\tfrac12\mathscr N
-C\left(Xa^2+\frac{L^2}{X}+X^{-1/2}\right).
\tag{C1}
$$

Here the children have their exact inherited coefficients, $a$ is the angular aperture, and $\mathscr N\ge0$ is the complete shifted normal oscillator. The notation and proof below specify this inequality on the genuine native domain; it is not a frozen-operator substitution for the ambient heat.

An actual normalized angular frame gives $a\asymp L/X+X^{-3/4}$ on the previously retained regular macro family, so the error becomes $\epsilon_X=C(L^2/X+X^{-1/2})$. Thus a growing residual $L=o(\sqrt X)$ is allowed. For moderate fixed residual radii, a full kinematic child barrier gives a positive native gap and deletes the whole covered branch. For larger residuals, the actual native heat source transfers to low spectral windows of both complete children, with its normal factors and complete cross-covariance retained. An unrestricted capacity bound for that returned source remains open.

This is a batch-74 derivation, pending independent review. The exact unit entry was reread in full. The accepted inputs are the gauge-slice density and exact kinetic identity in [the macro geometry calculation](core-source-quantum-geometry.md), full kinematic positivity in [the averaged-charge calculation](block-localization.md), and the actual heat-frame and source interfaces in [the fixed-residual transfer](core-macro-residual-transfer.md) and [the asymmetric descent](core-macro-fallback-descent.md). The new bosonic filling bound is used only in the explicitly stated returned-source cancellation consequence. No forum, partner unit, other research unit, or `AGENTS2.md` was accessed.

## Native geometry with spectator charge

Put

$$
d=N^2-1,\quad h=d^{-1},\quad a_N=d/N,\quad
\delta_N=(Nd)^{-1/2},\quad N=m+n,\quad m,n\ge2,
\qquad q=\sqrt{N/(mn)}.
\tag{C2}
$$

The actual differential expression is

$$
H_N=-h^2\Delta+a_N\sum_{i<j}\|[y_i,y_j]\|^2
+\delta_NQ(A_y).
\tag{C3}
$$

Fix a unit spatial axis $e$. After a fixed spatial rotation take $e=1$. The spectral clusters of $y_1$ define

$$
y_i=r_iD+z_i+W_i,\qquad W_1=0,\qquad
D=\sqrt{\frac n{mN}}I_m\oplus-\sqrt{\frac m{nN}}I_n.
\tag{C4}
$$

Each $z_i=z_i^m\oplus z_i^n$ is traceless in each block. Let $R=|r|$, $v=(r_2,\ldots,r_9)$, and impose the native cuts

$$
X<R<2X,\qquad r_1>0,\qquad |v|\le aR,\qquad
|z|<L,\qquad \tau(z)\le ML/\sqrt N,
\qquad a\le\tfrac12,\quad X\ge32ML.
\tag{C5}
$$

Strict open versions and their Dirichlet form restrictions are understood. No bound on $|W|$ or $\tau(W)$ is needed for the native inequality. Additional genuine Dirichlet cuts only restrict its domain.

Allow an arbitrary unitary spectator representation $\mathcal K$ of $SU(N)$ and impose total equivariance of the coordinate, child fermion and spectator factors. The spectator representation can be infinite dimensional. The exact slice density remains $J=\det(T)^2$ with harmonic square root, where $T$ is the cross-cluster Sylvester operator of $y_1$. Its unitary half-density flattening therefore has zero scalar correction, exactly as in the accepted native calculation.

For an off-block infinitesimal gauge generator $K_\delta$, the additional kinetic derivative is

$$
\rho_{\mathcal F\otimes\mathcal K,*}(K_\delta)
-\sum_{j=2}^9\langle[K_\delta,y_j],\nabla_j\rangle.
\tag{C6}
$$

The Cartesian kinetic form equals the flat slice kinetic form plus the squares of (C6). These squares are nonnegative on the actual equivariant domain. They can be discarded without estimating either the spectator charge or its Casimir. The statement follows first on smooth coordinate vectors with smooth spectator vectors and then by form closure; finite isotypic approximation of the compact group action gives the same bound for an arbitrary spectator representation.

This step explains the angular restriction in (C5). Dropping (C6) loses a part of the normal kinetic energy which mattered at a fixed wide angle. Its exact scalar-background loss is evaluated below and becomes small with $a$. There is no charge-dependent negative error and no reduction of the retained child kinetic coefficient.

The heat-frame interface also extends to this charged space. One must use the complete charge row $A:u\mapsto(Q_\alpha u/4)_{\alpha=1}^{16}$, whose closed form satisfies $H_N=A^*A$ before any Gauss restriction. Its scalar commutator has norm at most $Ch|\nabla\chi|$, uniformly in the spectator representation. The self-adjoint dilation $\begin{psmallmatrix}0&A^*\\A&0\end{psmallmatrix}$ therefore gives exactly the normalized scalar heat-frame estimate by the accepted two-Duhamel proof. A genuine native or constant-band form restriction uses the corresponding closed restricted row. An individual selected charge is not substituted for this averaged row on a charged child. Local wave propagation uses the same second-order principal symbol $h^2|\xi|^2$, so its boundary comparison also retains the spectator representation.

## Exact quadratic normal operator

Let $V=\operatorname{Hom}(\mathbb C^n,\mathbb C^m)$ and define Hermitian operators on $V$ by

$$
Z_i=L_{z_i^m}-R_{z_i^n},\qquad D_i=qr_iI+Z_i,
\qquad
S=\sum_i\operatorname{Tr}_V Z_i^2
=n|z^m|^2+m|z^n|^2\le NL^2.
\tag{C7}
$$

In particular $\operatorname{Tr}_V Z_i=0$. Write $W_i=\begin{psmallmatrix}0&w_i\\w_i^*&0\end{psmallmatrix}$, with $w_1=0$. The full bosonic potential decomposes exactly into the child quartic, a quadratic form in $w$, and a nonnegative quartic in $W$. The quadratic part is $2a_N\langle w,Qw\rangle$, where, for $i,j=2,\ldots,9$,

$$
\boxed{\quad
Q_{ij}=\delta_{ij}\sum_{\ell=1}^9D_\ell^2-D_jD_i+[D_i,D_j].
\quad}
\tag{C8}
$$

The last term is retained. It is the contribution of $2\sum_{i<j}\langle[z_i,z_j],[W_i,W_j]\rangle$ to the full quartic expansion. The remaining $\sum_{i<j}\|[W_i,W_j]\|^2$ is nonnegative. Thus the comparison does not pay the earlier scalar $O(L^4)$ bound for this cross term.

Let $C_zw=(Z_iw_j-Z_jw_i)_{i<j}$ and let $C_0$ be its scalar-background counterpart. Then

$$
\begin{aligned}
Q&=Q_0+Q_1+Q_2,\\
Q_0&=q^2(R^2I_8-vv^{\mathsf T})\otimes I_V,\\
Q_1&=C_0^*C_z+C_z^*C_0,\qquad
Q_2=C_z^*C_z+K,\qquad K_{ij}=[Z_i,Z_j].
\end{aligned}
\tag{C9}
$$

The full cross-fermion one-body matrix is

$$
A=\sum_{i=1}^9\gamma_i\otimes D_i
\quad\text{on }\mathbb C^{16}\otimes V.
\tag{C10}
$$

In the accepted Clifford convention its second-quantized ground energy is $-\delta_N\operatorname{Tr}|A|$. The corresponding bosonic oscillator ground energy, with flat normal kinetic coefficient $h^2$, is $2\delta_N\operatorname{Tr}\sqrt Q$. The factor two here is the realification of the complex normal space $V^8$. At $z=0$ these expressions are respectively $-16mn\delta_NqR$ and $2mn\delta_Nq(7R+r_1)$.

## Vanishing linear trace and normal floor

Set $g=qR$ and $\tau=\tau(z)$. The following dimension-independent estimates follow from Cauchy–Schwarz on $V$ and the commutator square identity:

$$
\begin{aligned}
\Big\|\sum_iZ_i^2\Big\|&\le4\tau^2,&
\|C_z\|^2&\le8\tau^2,&
\|C_z\|_{\rm HS}^2&\le8S,\\
\|K\|&\le8\tau^2,&
\|K\|_{\rm HS}^2&\le16\tau^2S.
\end{aligned}
\tag{C11}
$$

For example, $\sum_i\|z_i^mw-wz_i^n\|^2\le4\tau^2\|w\|^2$, and $\operatorname{Tr}C_z^*C_z\le8\sum_i\operatorname{Tr}Z_i^2$. The curvature Hilbert–Schmidt bound follows from $\sum_{i<j}\|[Z_i,Z_j]\|_{\rm HS}^2\le2\|\sum_iZ_i^2\|\operatorname{Tr}\sum_iZ_i^2$. These are estimates on the full normal space, not a gauge-singlet compression.

For $U=Q-Q_0$, (C11) gives

$$
\|U\|\le4\sqrt2g\tau+16\tau^2,
\qquad
\|U\|_{\rm HS}^2\le64g^2S+320\tau^2S.
\tag{C12}
$$

Since $q\sqrt N\ge2$, (C5) implies $\tau/g\le1/64$. Also $r_1\ge R/2$. Hence

$$
Q_0+sU\ge g^2I/8\quad(0\le s\le1),\qquad
\|U\|_{\rm HS}^2\le65g^2S.
\tag{C13}
$$

The crucial trace identities are exact:

$$
\operatorname{Tr}(Q_0^{-1/2}Q_1)=0,\qquad
\operatorname{Tr}(Q_0^{-1/2}K)=0.
\tag{C14}
$$

The first uses $\operatorname{Tr}_VZ_i=0$. The second uses the vanishing trace of a color commutator. Since $C_z^*C_z\ge0$, the complete first variation of $\operatorname{Tr}\sqrt{Q_0+sU}$ at zero is nonnegative.

For a positive Hermitian matrix $B\ge bI$, diagonalization of $B$ gives the trace Hessian of $f(B)$ as $\sum_{p,q}f'^{[1]}(\lambda_p,\lambda_q)|U_{pq}|^2$. With $f(x)=\sqrt x$, the divided difference is at least $-1/(4b^{3/2})$. Therefore (C13) implies

$$
\frac{d^2}{ds^2}\operatorname{Tr}\sqrt{Q_0+sU}
\ge-\frac{\|U\|_{\rm HS}^2}{4(g^2/8)^{3/2}}.
\tag{C15}
$$

Integrating twice, retaining the nonnegative first variation, proves

$$
\operatorname{Tr}\sqrt Q
\ge mnq(7R+r_1)-130\sqrt2\,\frac S{qR}.
\tag{C16}
$$

The fermion estimate is even simpler. Scalar functional calculus gives $|A|\le(g^2I+A^2)/(2g)$, while spin trace and child tracelessness give

$$
\operatorname{Tr}A^2=16mn g^2+16S.
\tag{C17}
$$

Thus

$$
\operatorname{Tr}|A|\le16mnqR+\frac{8S}{qR}.
\tag{C18}
$$

No fermion eigenvalue truncation or occupation assumption enters (C18). Combining (C16) and (C18), and writing $e_0(r,z)$ for the exact quadratic normal ground energy, yields

$$
\begin{aligned}
e_0(r,z)
&=\delta_N\left(2\operatorname{Tr}\sqrt Q-\operatorname{Tr}|A|\right)\\
&\ge-2\sqrt{\frac{mn}{d}}(R-r_1)
-(260\sqrt2+8)\sqrt{\frac{mn}{d}}\frac{L^2}{R}\\
&\ge-C\left(Xa^2+\frac{L^2}{X}\right).
\end{aligned}
\tag{C19}
$$

The negative normal vacuum is included in this bound. Both complete child Hamiltonians remain outside the normal calculation. Dependence of the fiber on $r,z$ creates no derivative correction when taking this fiberwise lower bound: their actual kinetic derivatives are retained in the full form.

## Full mixing and retained excitation

Let $H_{ m osc}(r,z)$ be the flat normal bosonic oscillator and $F_{ m cross}(r,z)$ its full cross Clifford term. Define their shifted normal operator by

$$
\mathscr N(r,z)=H_{
m osc}(r,z)+F_{
m cross}(r,z)-e_0(r,z)\ge0.
\tag{C20}
$$

The bosonic ground energy $E_b=2\delta_N\operatorname{Tr}\sqrt Q$ obeys $E_b\le CX$. Since $Q\ge g^2/8$ and $a_Nq^2=d/(mn)\ge3$, the oscillator potential is at least $cX^2|W|^2$. Moreover $F_{ m cross}-\inf F_{ m cross}\ge0$, so

$$
H_{
m osc}\le\mathscr N+E_b,
\qquad
|W|^2\le\frac C{X^2}\mathscr N+\frac C X
\quad\text{as forms}.
\tag{C21}
$$

The exact remaining Yukawa term is the part linear in $W$ which mixes child and cross fermions. Its full-Fock norm satisfies the accepted global bound

$$
\|F_W\|\le8\sqrt2|W|.
\tag{C22}
$$

For a unit vector $u$, (C21), Cauchy–Schwarz and scalar completion of a square give

$$
|\langle u,F_Wu\rangle|
\le\frac C X\langle u,\mathscr Nu\rangle^{1/2}
+CX^{-1/2}
\le\tfrac12\langle u,\mathscr Nu\rangle
+C(X^{-2}+X^{-1/2}).
\tag{C23}
$$

Drop only the nonnegative quartic in $W$, the relative-center kinetic term when not needed, and the extra gauge squares (C6). Combining (C19)–(C23) proves the claimed native inequality, for $X\ge1$:

$$
\boxed{\quad
H_{N,\Omega,J}\ge H_m^{\rm inh}+H_n^{\rm inh}
+\tfrac12\mathscr N-\epsilon_{X,L,a},\qquad
\epsilon_{X,L,a}=C\left(Xa^2+L^2/X+X^{-1/2}\right).
\quad}
\tag{C24}
$$

The full inherited child operators have exactly the parent kinetic coefficient $h^2$, quartic coefficient $a_N$, and Clifford coefficient $\delta_N$. In particular there is no $\kappa<1$ kinetic loss and no compensating child Clifford error. They are nonnegative on their full kinematic spaces by the averaged sixteen-charge identity, regardless of their charge under the residual Gauss group.

Under (C5), $\|A-A_0\|\le6\tau<g/2$. All cross fermion one-body levels therefore stay away from zero. The shifted normal fiber has a unique ground projection $P_0(r,z)$ and a gap

$$
\mathscr N\ge c\delta_NqX(1-P_0)\ge c\frac Xd(1-P_0).
\tag{C25}
$$

This is the complete bosonic and fermionic normal oscillator, not a selected real-spinor vacuum. Its ground line is an equivariant fiber over the child configuration; a constant frame or a vanishing induced connection is not asserted.

## Actual angular source coverage

The native theorem is useful only with a legal source frame. Start with a strict, buffered version of an already canonical two-cluster macro chart, with center $r$, $X<R<2X$, and

$$
|z|^2+|W|^2<L_0^2,\qquad
\tau(z)+\tau(W)\le M_0L_0/\sqrt N,
\qquad L_0/X\ll1.
\tag{C26}
$$

This is the regular general-residual family retained by the earlier fallback; neither child is required to be small. Its canonical spectral gap has size comparable to $qX$. The center direction $u=r/R$ is an invariant $C/X$-Lipschitz function in the actual Cartesian metric. To see the rank independence, differentiation of the cluster projector contributes only its off-block part to $dr_i$; its pairing with $r_iD+z_i$ vanishes. Thus

$$
|dr|\le\left(1+C\frac{|W|}{X}\right)|dy|,
\qquad |du|\le C X^{-1}|dy|.
\tag{C27}
$$

Choose a finite smooth square partition $\sum_j\theta_j(u)^2=1$ on $S^8$, with support in caps of radius $a$ around fixed axes $e_j$, bounded overlap, and $\sum_j|\nabla\theta_j|^2\le C/a^2$. Such a frame follows by taking a separated $a$-net, fixed-profile bumps and normalization by their squared sum. The overlap constant depends only on the fixed sphere dimension. Its pullback has summed Cartesian gradient at most $C/(a^2X^2)$.

For an active cap, diagonalize the actual component $y_{e_j}$ into the same two spectral clusters. Its projector $P'$ differs from the original $P$ by

$$
\|P'-P\|_{\rm HS}\le\frac{CL_0}{qX},\qquad
\|P'-P\|_{\rm op}\le\frac{CM_0L_0}{qX\sqrt N}.
\tag{C28}
$$

These follow from the Sylvester equation for the off-block projector and the persisting cluster gap. In the aligned block gauge, the transformed residual has operator radius at most $CM_0L_0/\sqrt N$.

There is also a near-isometry for the Hilbert–Schmidt residual, so this change does not require shrinking its allowable radius by an uncontrolled constant. Let $r'$ denote the new center and $\Delta P=P'-P$. The exact expression

$$
r'_i-r_i=-\frac{q^2}{2}\|\Delta P\|_{\rm HS}^2r_i
+q\operatorname{Tr}\bigl(\Delta P(z_i+W_i)\bigr)
\tag{C29}
$$

gives $|r'-r|\le CL_0^2/X$. The new top-cluster projector maximizes $\operatorname{Tr}(P'y_{e_j})$, so $e_j\cdot(r'-r)\ge0$. With $|u-e_j|\le a$ this implies

$$
|r'|^2\ge|r|^2-CaL_0^2,\qquad
|z'|^2+|W'|^2\le(1+Ca)L_0^2.
\tag{C30}
$$

Equations (C28)–(C30) show that the active support lies in a genuine axial domain of the form (C5), with any fixed residual-radius margin $L>L_0$ once $a$ is small, a fixed enlarged operator-cut constant, and angular aperture $Ca$ provided $a\ge CL_0/X$. Fixed radial and operator-cut margins provide a buffer $cL_0/\sqrt N$ from every newly imposed boundary. The old native boundary is shared by the compared operators and needs no additional buffer.

Take

$$
a=C_0\left(L_0/X+X^{-3/4}\right),
\tag{C31}
$$

with $C_0$ sufficiently large and $X$ sufficiently large that $a<1/2$. Then every strict regular macro source branch in (C26) enters an axial domain, and

$$
\epsilon_{X,L,a}\le C\left(L^2/X+X^{-1/2}\right)=:\epsilon_X.
\tag{C32}
$$

The error tends to zero for any fixed general residual radius and, more generally, for $L=o(\sqrt X)$. The native result itself allows unbounded $W$; the source coverage just proved uses the actual bounded-residual family (C26), and does not claim to cover every large-$W$ source configuration.

Combining the existing canonical macro distance frame with this angular frame gives an exactly normalized scalar row, with the original macro fallback retained. At a common heat time $\beta$, the accepted scalar-frame and native wave comparison bound its operator error by

$$
\delta_{\rm geom}\le
C\beta h^2\left(\frac N{L_0^2}+\frac1{a^2X^2}\right)
+C\exp\left[-\frac{cL_0^2}{N\beta h^2}\right].
\tag{C33}
$$

The number of angular caps does not multiply this error. The cap functions have bounded overlap and their squared weights sum to one. Actual chart and half-density unitaries are retained when passing to the flat slice reference; no covariance block is diagonalized.

## A whole moderate-radius branch

There is a concrete deletion consequence before any spectral descent. Set

$$
\ell=d_m+d_n,\qquad s=\ell/d,\qquad
w=\frac{m d_m+n d_n}{Nd}=1-\frac{3mn}{d}.
\tag{C34}
$$

On the joint child Dirichlet ball $|z|<L$, radial integration by parts gives $T\ge81s^2/(4L^2)$ for the total child kinetic form. The full child Yukawa norm obeys

$$
|Y|\le8\sqrt2\sqrt w\,L.
\tag{C35}
$$

This follows by applying the inherited one-child Clifford bound to both factors and using Cauchy–Schwarz in their two radii. On the full kinematic child space, the averaged sixteen-charge row also gives $Y\ge-2\sqrt{TU}$, where $U\ge0$ is the full child quartic form. The scalar minimization used in [the balanced barrier](core-balanced-barrier.md) therefore applies without independent child Gauss constraints: it is Cauchy–Schwarz for the entire averaged charge row.

Consequently the complete child sum has the lower bound

$$
H_m^{\rm inh}+H_n^{\rm inh}\ge
G_{N,m,n}(L):=
\left(\frac{9s}{2L}
-\frac{8\sqrt2\sqrt w\,L^2}{9s}\right)_+^2.
\tag{C36}
$$

For an explicit block-uniform range, write $s_0=(1-3/d)/2$. One has $s\ge s_0$ and $w=(3s-1+3/d)/2$. The function $s^2/\sqrt w$ is increasing on this range: its logarithmic derivative has the sign of $9s-4+12/d>0$. Thus

$$
\frac{s^2}{\sqrt w}\ge\frac12(1-3/d)^{3/2}.
\tag{C37}
$$

It follows that every fixed

$$
0<L<\rho_{\rm joint}:=
\left(\frac{81}{32\sqrt2}\right)^{1/3}
\tag{C38}
$$

has a positive lower bound $G_{N,m,n}(L)\ge\gamma(L)>0$ at sufficiently large $N$, uniformly over $m,n\ge2$. For example, a finite-rank lower bound is obtained by replacing $9s/(2L)$ in (C36) by $9(1-3/d)/(4L)$ and the bracketed relative loss by $32\sqrt2 L^3/[81(1-3/d)^{3/2}]$.

Taking $X$ large enough that $\epsilon_X<\gamma(L)/2$, (C24) proves

$$
\boxed{\quad H_{N,\Omega,J}\ge\gamma(L)/2.\quad}
\tag{C39}
$$

This controls the whole joint child ball in the stated range, with arbitrary spectator charge, rather than requiring one child to satisfy the much smaller asymmetric radius from the previous batch. For a strict original residual cap $L_0<L<\rho_{\rm joint}$, the near-isometry (C30) gives actual angular source coverage. At a reference heat time $\beta$, deletion of all such good branches costs at most $e^{-\beta\gamma(L)/2}$ in operator norm, in addition to (C33). No normal trace or Fock-dimension factor is introduced.

## Complete child spectral descent

For a general residual $L=o(\sqrt X)$, retain the whole positive child sum instead of estimating it by (C36). Let $\widetilde H_m,\widetilde H_n$ denote its two inherited canonical operators on the full Cartesian child product, including all child Fock states. After half-density flattening, extend native vectors by zero into this reference product. For $\Lambda>0$, define

$$
P_\Lambda=
\mathbf1_{[0,\Lambda]}(\widetilde H_m)
\mathbf1_{[0,\Lambda]}(\widetilde H_n)
\otimes I_{\rm relative,normal,spectator}.
\tag{C40}
$$

The child operators commute with each other and are nonnegative. They commute with their group actions, so (C40) preserves total residual Gauss equivariance without imposing separate singlet conditions. The projector includes the continuous child spectrum and every allowed child Clifford state.

Let $U_\Omega$ be the actual native half-density unitary followed by zero extension into the product, and let $E_\Omega=e^{-\beta H_{N,\Omega,J}/2}$. From (C24),

$$
\widetilde H_m+\widetilde H_n\le H_{N,\Omega,J}+\epsilon_X
\quad\text{on the native form domain},
\qquad
1-P_\Lambda\le\frac{\widetilde H_m+\widetilde H_n}{\Lambda}.
\tag{C41}
$$

The first inequality is understood through $U_\Omega$. Spectral calculus for the actual native operator gives

$$
\boxed{\quad
\|(1-P_\Lambda)U_\Omega E_\Omega\|^2
\le\frac{1/(e\beta)+\epsilon_X}{\Lambda}=:q_{\rm child}.
\quad}
\tag{C42}
$$

No exponential operator monotonicity is used: $E_\Omega^*H_{N,\Omega,J}E_\Omega$ has norm at most $1/(e\beta)$, and the form inequality is applied between the same heat factors. The child projector need not commute with the native heat.

This is an actual ordinary-child spectral transfer for the previously uncontrolled general-residual macro branch. For example, taking $\beta=\epsilon_X^{-1}$ and $\Lambda=\sqrt{\epsilon_X}$ gives $q_{\rm child}=O(\sqrt{\epsilon_X})$. In the current parent normalization, the retained range has total child form energy at most $2\Lambda$. The geometry error (C33) must still be paid at this chosen time. For fixed $L$ and $\epsilon_X\asymp X^{-1/2}$, its principal requirement is $\sqrt X/(N^3L_0^2)\ll1$; the angular term is no larger in the stated frame. No uniform claim outside the explicit error budget is made.

The exact inherited scaling is unchanged:

$$
\widetilde H_k\simeq s_{N,k}H_k,\qquad
s_{N,k}=\frac{d_k}{d}(k/N)^{1/3},\qquad
z^{(k)}=\lambda_{N,k}\widetilde z^{(k)},\qquad
\lambda_{N,k}=(N/k)^{1/6}\sqrt{d_k/d}.
\tag{C43}
$$

Thus (C40) is the complete child's own spectral window $[0,\Lambda/s_{N,k}]$, not $[0,\Lambda]$ in every rank. Balanced children inherit a small window as $\Lambda\to0$. For a small child, the factor $s_{N,k}\asymp(k/N)^{7/3}$ can offset this gain. To obtain a desired child window $E_k$, the actual condition is $\Lambda\le s_{N,k}E_k$. The vanished order-$L$ error makes such a choice possible by increasing $X$; it does not erase that condition or the heat-frame budget.

## Original source and complete covariance

Choose the reference time on the actual original source, before any earlier optional shortening of a reference heat. Let the original depleted source contraction $\mathsf T$ and its retained original low subspace $V$ satisfy the accepted heat-retention inequality

$$
\Pi_V\mathsf T^*e^{-\beta H}\mathsf T\Pi_V
\ge r_\beta\Pi_V,\qquad \|\mathsf T\|\le1.
\tag{C44}
$$

Keep all original filters in their original order. Apply the normalized macro and angular reference frames discussed above, including the fallback label $0$. Denote the resulting scalar multipliers by $\chi_j$, native restrictions by $H_j$, and extension by zero by $\mathcal E_j$. In each good branch use its actual flattening $U_j$ and its complete child projector $P_j$. Form the exact new row

$$
\begin{aligned}
T_0'&=e^{-\beta H_0/2}\mathcal E_0^*\chi_0\mathsf T,\\
T_j'&=P_jU_j e^{-\beta H_j/2}\mathcal E_j^*\chi_j\mathsf T,
\qquad j\text{ good},\\
T'&=(T_j')_j,\qquad C'=T'T'^*.
\end{aligned}
\tag{C45}
$$

In particular every cross-label block is retained:

$$
C'_{jj'}=T_j'T_{j'}'^*.
\tag{C46}
$$

The same formula includes the original outer source labels when present. Every normal coordinate and normal Clifford state remains in the good reference space. The sole new projection is the complete ordinary-child spectral projector.

Equations (C33) and (C42), summed with the normalized scalar weights, give

$$
\Pi_VT'^*T'\Pi_V
\ge(r_\beta-\delta_{\rm geom}-q_{\rm child})\Pi_V.
\tag{C47}
$$

Therefore

$$
\boxed{\quad
\dim V\le
N_{[\,r_\beta-\delta_{\rm geom}-q_{\rm child},\,\infty)}(C'),
\qquad \delta_{\rm geom}+q_{\rm child}<r_\beta.
\quad}
\tag{C48}
$$

This follows on the input Gram space before using the equality of nonzero singular spectra. It is not a Loewner comparison obtained by deleting output covariance cross blocks. The terminal operator (C48) is still an interacting source covariance with normal spectators; it is not replaced by a product of two independently physical child heat traces.

The good source range in (C45) has the actual inherited child energy bound

$$
\sum_{j\ {\rm good}}T_j'^*
(\widetilde H_{j,m}+\widetilde H_{j,n})T_j'
\le2\Lambda I.
\tag{C49}
$$

The child spectral projection can spread outside the old native slow domain. It is an operator in the explicitly enlarged ordinary reference product; no reconstruction of that enlarged support as a parent chart is assumed. This is why the next stage must use the actual reference covariance, its exact inherited coefficients, and its still-present spectator charge. The charged native estimate (C24) applies to such spectator representations, but it does not automatically supply new geometric capture.

In particular, the illustrative choice $\beta\asymp\epsilon_X^{-1}$ is a fresh legal reference to (C44) when it is shorter than the original source's allowed time. It is not obtained by increasing a previously shortened batch-73 native heat time. If one starts only from an already shortened reference row, its inherited-time condition must instead be imposed and the actual value of $q_{\rm child}$ in (C42) retained.

An additional inherited ordinary factor of a larger rank uses the exact time and buffer transformations from the preceding descent: $\beta\mapsto\beta/s_{M,N}$ and $\ell\mapsto\lambda_{M,N}\ell$, with $h_M^2/\lambda_{M,N}^2=s_{M,N}h_N^2$. Thus the local error budget transforms exactly. A later reference time must still not exceed the time already assigned to that native node. The present result does not license reheating a previously shortened branch.

## Normal occupation and filling constraint

The retained normal excitation in (C24) yields a separate quantitative statement. Apply (C25) to the same native heat row, before any child spectral projection. One obtains

$$
\boxed{\quad
\|(1-P_0)U_\Omega E_\Omega\|^2
\le C\frac dX\left(\frac1\beta+\epsilon_X\right).
\quad}
\tag{C50}
$$

For fixed $L$, the bound with $\beta\asymp\epsilon_X^{-1}$ tends to zero if $X\gg d^{2/3}\asymp N^{4/3}$. The inherited heat and geometry budgets must be checked simultaneously. At smaller macro separations the theorem still retains all normal states and gives the child transfer (C42); it does not assert normal ground-state capture there.

Even when (C50) is small, its varying ground line carries its actual connection. The child projector (C40) and $P_0(r,z)$ need not commute. No ordinary energy estimate for a coefficient obtained by silently dropping that connection follows from (C50).

The new [bosonic filling bound](point-bosonic-filling-bound.md) gives an additional actual-source constraint which preserves this cancellation. Let

$$
b_k=\max\left\{0,\frac{2\mathfrak B_k}{d_k k^{1/3}}\right\},
\qquad
\mathfrak B_k=
\frac{27\pi^{2/3}}{5\,2^{5/3}}k^{2/3}(k-1)^{5/3}
-\frac{27}{4\pi^{1/3}}k.
\tag{C51}
$$

In the child's normalized units its ordinary bosonic part is at least $b_k$, and $b_k\to2c_B>0$. The complete inherited child bosonic sum is therefore bounded below by

$$
B_{m,n}^{\rm fill}=s_{N,m}b_m+s_{N,n}b_n.
\tag{C52}
$$

This quantity has a positive block-uniform lower bound at large parent rank, since at least one child has rank at least $N/2$.

To state the domain-correct consequence, use the native heat row **before** the global child spectral projection, $S_j=U_j e^{-\beta H_j/2}\mathcal E_j^*\chi_j\mathsf T$. It has bounded native child coordinates and finite ordinary child form energy. Writing $Y_{j,\rm child}$ for the complete inherited child Yukawa term, (C24) and (C52) give the matrix form inequality

$$
S_j^*Y_{j,\rm child}S_j
\le\left(\frac1{e\beta}+\epsilon_X\right)
(\mathcal E_j^*\chi_j\mathsf T)^*(\mathcal E_j^*\chi_j\mathsf T)
-B_{m,n}^{\rm fill}S_j^*S_j.
\tag{C53}
$$

Thus a substantially retained low-energy macro source must carry an order-one negative child Yukawa response which cancels its positive bosonic filling energy. The filling estimate cannot be inserted as a positive lower bound for the full child Hamiltonian. No ordinary-energy moment bound is inferred for arbitrary vectors after the nonlocal child projector (C40); such a conclusion would need its own domain control.

## Remaining scope

The main advance is the charged native comparison (C24), with a vanishing error for general ordinary residuals and with its positive normal excitation retained. The scalar angular frame (C26)–(C33) provides actual coverage of the previously retained regular macro family. It supports deletion of the whole moderate-radius branch (C39), or the complete ordinary-child source descent (C45)–(C49) at larger radii.

The unresolved part is now more specific. Failed component gaps and operator regularity remain in the explicit macro fallback. The larger-radius returned source still contains all normal spectators and the full correlated child covariance. Small descendants can inherit a large own-normalization energy window, and a new child geometric frame must be paid on that actual source. Normal rank-one capture is presently confined to the far-radius condition in (C50), with its induced connection retained. None of these remaining capacities is replaced by an independent-child singlet product, a bosonic gap, or an assumed finite-mass eigenstate sequence. Physics Atlas #70 remains open.
