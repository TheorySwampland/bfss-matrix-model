# SU(2) continuous scattering transform

Date: 2026-10-12. Status: new deduction of asymptotic completeness for the actual SU(2) continuous subspace, using this unit's established operator estimates. All sixteen physical charges are intertwined. The construction does not remove the allowed point spectrum and does not supply a local position comparison for a higher-rank continuous child. The derivation awaits independent review.

## Result

Let $H=H_2$ on the specified physical Hilbert space $\mathcal H$, and let $\mathcal H_0$ be the Weyl-equivariant scalar $1+1$ channel space, including its full relative Clifford module. Write

$$
K=-\Delta_y/2,\qquad
S_\alpha^2=K,\qquad Q_\alpha^2=H,
\qquad P_{\rm c}=1-P_{\rm pp}.
\tag{1}
$$

The established reduced LAP excludes singular continuous spectrum, so $P_{\rm c}=P_{\rm ac}$. Let $I=J\chi$ be the actual compact-fast scalar embedding, with the exact physical half-density, where the radial factor $\chi$ vanishes near the artificial inner radius and equals one at infinity. Then

$$
\boxed{
W_\pm=\mathop{\rm s\!-\!lim}_{t\to\pm\infty}
e^{itH}I e^{-itK}
}
\tag{2}
$$

exist and obey

$$
\boxed{
W_\pm^*W_\pm=1_{\mathcal H_0},\qquad
W_\pm W_\pm^*=P_{\rm c},\qquad
H W_\pm=W_\pm K,\qquad
Q_\alpha W_\pm=W_\pm S_\alpha
}
\tag{3}
$$

for all $\alpha=1,\ldots,16$, with the corresponding operator domains. The maps preserve the ordinary rotation action, gauge descent and color-conjugation convention. The adjoints therefore give exact free scattering representations of the entire continuous SU(2) subspace.

No assertion that $W_\pm-I$ is small in position operator norm is made. The scattering operator

$$
\mathscr S=W_+^*W_-
\tag{4}
$$

is unitary, commutes with $K$ and all $S_\alpha$, and may be nontrivial.

## Actual input

Use the embedding and physical radius $w\asymp\langle X\rangle$ from [adapted Mourre](su2-adapted-mourre.md), with $w=r=\langle y\rangle$ on the complete embedding support. In particular,

$$
I^*I=\chi^2,\qquad
(1-II^*)(H+1)^{-1/2}\text{ is compact}.
\tag{5}
$$

The same note proves the compact resolvent-intertwining defect

$$
\mathcal B(z)=(H-z)^{-1}I-I(K-z)^{-1}.
\tag{6}
$$

Its compactness alone is insufficient for scattering. The new step below proves a two-sided position-weight factorization of $\mathcal B(-1)$.

On a distant annulus $r\asymp R$, one fixed physical charge has actual blocks

$$
Q=
\begin{pmatrix}
A&U\\ B&C
\end{pmatrix},
\qquad
A-S=O(R^{-3})\nabla_y+O(R^{-5/2}),
\tag{7}
$$

with

$$
\begin{aligned}
\|Bf\|&\le C(R^{-3/2}\|\nabla f\|+R^{-1}\|f\|),\\
\|Ug\|&\le C(R^{-3/2}q_H[g]^{1/2}+R^{-1}\|g\|).
\end{aligned}
\tag{8}
$$

The complement includes the whole exterior outside the compact fast line and has an actual gap $cR$. These are arbitrary-form-vector estimates from [the Schur resolvent map](su2-schur-resolvent-map.md), not estimates only on homogeneous eigenstates.

The [continuous-channel theorem](su2-continuous-channel.md) gives

$$
w^{-s}:\mathcal H_{\rm c}\longrightarrow\mathcal H
\quad\text{locally }H|_{\mathcal H_{\rm c}}\text{-smooth on }(0,\infty)
\tag{9}
$$

for every $s>1/2$, in the time-integrated sense obtained from the reduced LAP. The free weight $r^{-s}$ is locally $K$-smooth on the same energy range. Positive point levels are removed in (9); no boundedness of a globally weighted point projection is required.

## Two-sided resolvent weight

For $0\le s\le3/4$, the form initially defined on compactly supported smooth vectors by

$$
(v,f)\longmapsto
\langle w^s v,\mathcal B(-1)r^s f\rangle
\tag{10}
$$

extends boundedly to $\mathcal H\times\mathcal H_0$. Equivalently,

$$
\boxed{
C_s:=w^s\mathcal B(-1)r^s
\in\mathcal B(\mathcal H_0,\mathcal H).
}
\tag{11}
$$

To prove this, put

$$
u=(H+1)^{-1}w^sv,\qquad
k=(K+1)^{-1}r^sf.
\tag{12}
$$

Weighted negative-energy resolvents are bounded:

$$
\|w^{-s}u\|_{\mathcal Q}+\|r^{-s}k\|_{H^1}
\le C_s(\|v\|+\|f\|),\qquad
\mathcal Q=D(H^{1/2}).
\tag{13}
$$

For the physical statement, conjugate the charge form of $H+1$ by a bounded truncation of $w^{-s}$. The commutator is multiplication by the charge symbol applied to $d\log w^{-s}$. Flattening $w$ on a sufficiently large fixed ball makes this a small bounded form perturbation of $H+1$. Its equivalence with the original polynomial weight has a finite constant. Complex Lax–Milgram and removal of the truncation give (13). The free assertion is the same elementary argument. This uses the gap at the negative parameter $-1$, not a zero-energy LAP.

Let $\beta_R$ be the compatible slow annular partition. Write the actual localized decomposition as $\tau u=Jh+g$, enlarging the supports when taking derivatives. The inhomogeneous complementary estimate from the adapted-Mourre note, equations (9)–(11), also has its weighted form

$$
\sum_R R^{-2s}
\left(
\|u_R\|_{\mathcal Q}^2
+R^2\|g_R\|^2+R\,q_H[g_R]
\right)
\le C_s\|v\|^2.
\tag{14}
$$

Indeed its source on the annulus is $w^sv$, so multiplication by $R^{-s}$ gives the original $L^2$ source norm. The same bounded weight truncation as in (13) pays the additional charge commutator by $C_sR^{-1}$ times the localized vector. The resulting terms are absorbed in the distant complementary gap; the bounded inner region is controlled by (13). Equivalently, multiply the annular estimate before summing by $R^{-2s}$, retaining its enlarged-support terms. No derivative of $v$ occurs.

Also,

$$
\sum_R R^{-2s}\|k_R\|_{H^1}^2\le C_s\|f\|^2.
\tag{15}
$$

Up to an irrelevant overall sign, (10) is exactly the charge-form defect

$$
q_H(u,Ik)-q_K(I^*u,k).
\tag{16}
$$

The spectral-parameter mass terms cancel because $\langle u,Ik\rangle=\langle I^*u,k\rangle$. On a distant annulus its diagonal part uses $A^*A-K+B^*B$, and its complementary part is

$$
\langle Ug,Ak\rangle+\langle Cg,Bk\rangle.
\tag{17}
$$

Define annular control quantities

$$
U_R=R^{-s}\|u_R\|_{\mathcal Q},\qquad
G_R=R^{-s}\left(R\|g_R\|+R^{1/2}q_H[g_R]^{1/2}\right),
\qquad K_R=R^{-s}\|k_R\|_{H^1}.
\tag{18}
$$

Their squared sums are bounded by (14)–(15). Equations (7)–(8) give the decisive estimates

$$
\begin{aligned}
|\text{diagonal defect}|&\le C R^{2s-2}U_RK_R,\\
|\langle Ug,Ak\rangle|&\le C R^{2s-2}G_RK_R,\\
|\langle Cg,Bk\rangle|&\le C R^{2s-3/2}G_RK_R.
\end{aligned}
\tag{19}
$$

The last line uses the half-power graph improvement of the complementary resolvent vector. Without it, the desired two-sided factorization would not follow from the raw charge defect.

The compatible annular product rules contribute at most $CR^{2s-2}(U_R+G_R)K_R$. All radial embedding-transition terms have bounded physical support, where (13) and ordinary local ellipticity apply. For $2s\le3/2$, every power in (19) is nonpositive. Cauchy–Schwarz proves (11). For $s<3/4$, the distant part even has norm $O(R_1^{2s-3/2})$ beyond $R_1$. This last tail statement is about the weighted defect, not about the wave operator itself.

## Smooth factorization and existence

Fix $1/2<s<3/4$, let $H_{\rm c}=H|_{\operatorname{Ran}P_{\rm c}}$, and regard

$$
I_{\rm c}=P_{\rm c}I:\mathcal H_0\longrightarrow\mathcal H_{\rm c}
\tag{20}
$$

as the comparison identification. Equation (11) gives

$$
\mathcal B_{\rm c}(-1)
=(H_{\rm c}+1)^{-1}I_{\rm c}-I_{\rm c}(K+1)^{-1}
=P_{\rm c}w^{-s}C_s r^{-s}.
\tag{21}
$$

This is a product of two locally smooth operators: the adjoint of $w^{-s}|_{\mathcal H_{\rm c}}$, followed by the bounded $C_s$ and the free smooth weight. A bounded operator after a smooth factor preserves its time-integrated estimate.

For every nonreal $z$, the exact resolvent identity gives

$$
\mathcal B_{\rm c}(z)
=\left[1+(z+1)(H_{\rm c}-z)^{-1}\right]
\mathcal B_{\rm c}(-1)
\left[1+(z+1)(K-z)^{-1}\right].
\tag{22}
$$

The additional factors are bounded functions of their Hamiltonians, so the two local smoothness properties persist. The sign change between (22) and the convention $I_{\rm c}(K-z)^{-1}-(H_{\rm c}-z)^{-1}I_{\rm c}$ is absorbed into one factor.

Apply [De Nittis, Moscolari, Richard and Tiedra de Aldecoa, Theorem 4.4, printed pp. 28–30](https://www.math.nagoya-u.ac.jp/~richard/papers/PeriodicScattering.pdf). Its two-Hilbert-space hypothesis is precisely a factorization of this resolvent difference into locally smooth bounded maps for every nonreal parameter. It gives both local wave operators and their adjoints, spectral intertwining and completeness relative to the identification. Only this abstract theorem is used; the photonic-crystal application is not imported.

Thus, for every relatively compact positive interval $I_0$,

$$
\mathop{\rm s\!-\!lim}_{t\to\pm\infty}
e^{itH_{\rm c}}I_{\rm c}e^{-itK}\mathbf1_{I_0}(K)
\tag{23}
$$

exists, as does the corresponding reverse limit with $I_{\rm c}^*$. Neither a direct Cook estimate for $HI-IK$ nor a trace-class resolvent claim is needed.

## Isometry and full continuous range

The abstract identification-completeness statement still needs two concrete checks. On any compact positive spectral window, (5) implies

$$
(1_{\mathcal H_{\rm c}}-I_{\rm c}I_{\rm c}^*)\eta(H_{\rm c})
\quad\text{is compact}.
\tag{24}
$$

Every vector in $\mathcal H_{\rm c}$ has absolutely continuous spectral measure. Its time evolution therefore tends weakly to zero, so a compact operator applied to that evolution tends to zero in norm. For $u$ in such a window,

$$
\|I_{\rm c}^*e^{-itH_{\rm c}}u\|^2
=\|u\|^2-
\langle e^{-itH_{\rm c}}u,(1-I_{\rm c}I_{\rm c}^*)e^{-itH_{\rm c}}u\rangle
\longrightarrow\|u\|^2.
\tag{25}
$$

The subspace invisible to the identification is consequently zero. Identification-completeness is therefore completeness onto the whole continuous spectral window.

For the initial norm, $I^*I-1=\chi^2-1$ becomes compact after a free compact-energy cutoff. The point component also obeys

$$
P_{\rm pp}I\eta(K)\quad\text{compact}
\tag{26}
$$

when $\eta$ is supported in a compact subset of $(0,\infty)$. Choose $\phi\in C_c^\infty((0,\infty))$ equal to one on $\operatorname{supp}\eta$. Functional calculus applied to the already compact defect (6) makes $\phi(H)I-I\phi(K)$ compact. The term $P_{\rm pp}\phi(H)I\eta(K)$ is finite rank by the established total point-count theorem. Their sum gives (26). No statement about a weighted infinite point projection is used.

It follows that

$$
\|I_{\rm c}e^{-itK}f\|\longrightarrow\|f\|
\tag{27}
$$

on each free compact positive window. The wave operators in (23) are isometric there. Equation (26) also shows that replacing $I_{\rm c}$ by the original physical $I$ does not alter their limits.

The local limits agree on overlapping spectral windows, because they use the same identification. Compact positive windows exhaust $\mathcal H_0$ and $\mathcal H_{\rm c}$: the continuous spectral projection of the single point zero vanishes. Uniform boundedness of the identifications extends the limits by density. This proves (2) and the first three claims of (3) globally. It does not give a weighted estimate uniform as energy approaches zero.

## All-charge intertwining

For each $\alpha$ and $\eta\in C_c^\infty((0,\infty))$,

$$
D_\alpha\eta(K):=(Q_\alpha I-I S_\alpha)\eta(K)
\quad\text{is compact from }\mathcal H_0\text{ to }\mathcal H.
\tag{28}
$$

Indeed (7)–(8), now for $Q_\alpha$, give an exterior tail bounded by $CR^{-1}$ times the free $H^1$ norm. On a bounded slow region the known fast section and all its required derivatives have compact support and bounded smooth coefficients. The free energy cutoff is bounded into every finite Sobolev order; local Rellich makes the resulting first-order map compact. The finite number of charges permits one common choice of cutoffs.

For $f$ in a compact positive free-energy window,

$$
Q_\alpha e^{itH}I e^{-itK}f
-e^{itH}I e^{-itK}S_\alpha f
=e^{itH}D_\alpha e^{-itK}f\longrightarrow0.
\tag{29}
$$

Here physical supersymmetry makes $Q_\alpha$ commute strongly with $H$. The compactness in (28) and free weak decay give the limit. Both vectors on the left have strong limits, so closedness of $Q_\alpha$ proves $Q_\alpha W_\pm f=W_\pm S_\alpha f$. Spectral truncation and $Q_\alpha^2=H$, $S_\alpha^2=K$ extend this to the full square-root domains. The same argument applies to all charges, not just the one used to estimate the resolvent defect.

The covariance of $I$ and both Hamiltonians makes every symmetry intertwining in (3) immediate from the strong limit. Equation (4) consequently commutes with the free charges as well as the free Hamiltonian.

## Continuous child and remaining spatial issue

Let $x$ denote the free coordinate of the internal SU(2) representation, to distinguish it from an outer relative center $y$. The unitary transform

$$
\mathcal U_\pm=W_\pm^*\otimes1_y
\tag{30}
$$

maps the continuous $2+1$ product exactly to the free two-center system:

$$
\mathcal U_\pm
\left(H_2|_{P_{\rm c}}-\Delta_y/2\right)
\mathcal U_\pm^*
=-\Delta_x/2-\Delta_y/2.
\tag{31}
$$

It also intertwines the internal charge in every product supercharge, including the graded outer Clifford action. Because it acts only on the internal factor, it commutes exactly with every bounded outer position multiplier. Thus an outer source norm $\|\langle y\rangle^{5/2}F\|$ is preserved, and the same holds for a possible outer half moment. This statement follows from unitarity; it needs no regularity of the transform in the free momentum.

The physical tube cutoff $\vartheta(B/y)$ does not become the scalar cutoff $\vartheta(x/y)$ by (30). In particular, (2)–(3) do not identify physical internal radius with free scattering position on a fixed spatial neck. Incoming and outgoing representations differ by the generally nontrivial operator (4). Replacing either with the bare fast extraction in arbitrary stationary coefficients would discard genuine scattering information.

Consequently (31) provides an exact channel representation, but not yet the local compatibility needed to combine that representation with the regular three-singleton coefficient. The existing actual [overlap graph comparison](regular-chart-graph-comparison.md) remains a physical local statement and must be used with its own domains. No full SU(3) first-moment theorem, higher-rank asymptotic completeness, radiation injectivity or new positive eigenstate is inferred from this SU(2) scattering theorem.
