# Kinetic Gauss reduction

Date: 2026-10-12. The unit [ENTRY.md](../ENTRY.md) and current [STATUS.md](../STATUS.md) were read in full. This note records an exact finite-dimensional kinetic reduction for arbitrary SU(3) coordinates and momentum. It explains why the full Gauss constraint is weaker than symmetry of the coordinate-momentum Gram matrix, including the role of momentum outside the coordinate color span. The derivation is new work in this unit and has not been independently reviewed. It makes no quantum spectral claim.

## Convention

Use the real Hilbert space of traceless Hermitian matrices with inner product $\langle A,B\rangle=\operatorname{Tr}(AB)$. For fixed coordinates $X=(X_1,\ldots,X_9)$, define two real linear maps on momentum tuples:

$$
(\mathcal A_XP)_{ij}=\langle X_i,P_j\rangle-\langle X_j,P_i\rangle,
\qquad
\mathcal B_XP=-i\sum_i[X_i,P_i].
$$

Thus $L=\mathcal A_XP$ is the angular two-form and Gauss law is $\mathcal B_XP=0$. The skew-matrix inner product is $\langle L,M\rangle_{\wedge^2}=\tfrac12\operatorname{Tr}(L^TM)=\sum_{i<j}L_{ij}M_{ij}$; the momentum norm is $\|P\|^2=\sum_i\operatorname{Tr}P_i^2$. In these conventions,

$$
(\mathcal A_X^*\Omega)_i=-\sum_j\Omega_{ij}X_j,
\qquad
(\mathcal B_X^*\xi)_i=i[X_i,\xi].
$$

The kinetic energy is $T=\|P\|^2/2$. A superscript $+$ below denotes the Moore-Penrose inverse of a positive semidefinite operator.

## Locked inertia

The gauge inertia and orthogonal projection onto Gauss-constrained momenta are

$$
\mathcal M_X=\mathcal B_X\mathcal B_X^*,
\qquad
\mathcal M_X\xi=\sum_i[X_i,[X_i,\xi]],
$$

$$
\Pi_X=1-\mathcal B_X^*\mathcal M_X^+\mathcal B_X.
$$

Set

$$
\mathcal I_X=\mathcal A_X\Pi_X\mathcal A_X^*.
$$

For an admissible angular two-form $L\in\operatorname{ran}\mathcal I_X$, the exact minimum kinetic energy at these coordinates, fixed $L$, and Gauss law is

$$
\boxed{
T_{\min}(X,L)
=\frac12\langle L,\mathcal I_X^+L\rangle_{\wedge^2}.
}
$$

It is attained by $P_{\min}=\Pi_X\mathcal A_X^*\mathcal I_X^+L$. If $L$ is outside the range, no momentum realizes the constraints. These formulas follow from the least-norm solution of the linear map $\mathcal A_X$ restricted to $\ker\mathcal B_X$; no relative-equilibrium assumption is involved.

In particular, this formula includes all color components of $P$. Projecting momentum onto the coordinate color span before imposing Gauss law is generally an additional restriction.

## Angular-first reduction

A spatial orthogonal transformation gives a convenient coordinate normal form

$$
X_i=\sqrt{q_i}B_i\quad(1\le i\le r),
\qquad X_a=0\quad(a>r),
$$

where $q_i>0$, the $B_i$ are trace orthonormal, and $r\le8$. Let $W=\operatorname{span}_{\mathbb R}\{B_i\}$. Write $M_{ij}=\langle B_j,P_i\rangle$. Angular admissibility first requires $L_{ab}=0$ for $a,b>r$.

Ignoring Gauss law, the unique least-norm momentum $P^{(0)}$ has

$$
M^{(0)}_{ij}=-\frac{\sqrt{q_j}}{q_i+q_j}L_{ij},
\qquad
M^{(0)}_{ji}=\frac{\sqrt{q_i}}{q_i+q_j}L_{ij}
\quad(i<j\le r),
$$

$$
M^{(0)}_{ii}=0,
\qquad
P_a^{(0)}=\sum_{i=1}^r\frac{L_{ia}}{\sqrt{q_i}}B_i
\quad(a>r),
$$

and no momentum component in $W^\perp$. Consequently

$$
T_0(X,L)=\frac12\sum_{i<j\le r}\frac{L_{ij}^2}{q_i+q_j}
+\frac12\sum_{i\le r<a}\frac{L_{ia}^2}{q_i}.
$$

Let $G_0=\mathcal B_XP^{(0)}$, and let $\Pi_0$ be the orthogonal projection onto $\ker\mathcal A_X$. Put

$$
\mathcal C_X=\mathcal B_X\Pi_0\mathcal B_X^*.
$$

Every momentum with the prescribed $L$ is $P^{(0)}+Z$ with $Z\in\ker\mathcal A_X$. The two summands are orthogonal. The least-norm correction satisfying $\mathcal B_XZ=-G_0$ therefore gives the alternative exact formula

$$
\boxed{
T_{\min}(X,L)=T_0(X,L)
+\frac12\langle G_0,\mathcal C_X^+G_0\rangle,
\qquad G_0\in\operatorname{ran}\mathcal C_X.
}
$$

Outside that range there is no Gauss-constrained momentum with the requested $L$. The correction itself is $Z=-\Pi_0\mathcal B_X^*\mathcal C_X^+G_0$. This separates the free angular cost from the exact cost of restoring Gauss law.

## Correction form

Define the Hermitian commutator vectors $C_{ij}=-i[B_i,B_j]$. The residual of the angular least-norm solution is

$$
G_0=-2\sum_{i<j\le r}
\frac{\sqrt{q_iq_j}}{q_i+q_j}L_{ij}C_{ij}.
$$

The correction inertia has the explicit positive quadratic form

$$
\boxed{
\begin{aligned}
\langle\xi,\mathcal C_X\xi\rangle
&=\sum_{i=1}^r q_i
\left\|\operatorname{pr}_{W^\perp}i[B_i,\xi]\right\|^2\\
&\quad+\sum_{i<j\le r}
\frac{(q_i-q_j)^2}{q_i+q_j}
\langle C_{ij},\xi\rangle^2.
\end{aligned}
}
$$

To derive it, start from $\|\mathcal B_X^*\xi\|^2$. Its $W$-component associated with a pair $i,j$ has squared norm $(q_i+q_j)\langle C_{ij},\xi\rangle^2$. Projecting away the angular-changing component subtracts $4q_iq_j\langle C_{ij},\xi\rangle^2/(q_i+q_j)$. Their difference is the displayed coefficient. The components in $W^\perp$ already lie in $\ker\mathcal A_X$ and remain unchanged.

Equivalently,

$$
\langle\xi,\mathcal C_X\xi\rangle
=\sum_i q_i\|i[B_i,\xi]\|^2
-4\sum_{i<j}\frac{q_iq_j}{q_i+q_j}
\langle C_{ij},\xi\rangle^2.
$$

The positive decomposition is preferable when some radii coincide. In the isotropic case $q_i=q$, the entire second line of the positive formula vanishes: only outside-color momentum can restore a nonzero residual $G_0$. Whether it can do so is a range question, not an automatic consequence of having additional color directions.

## Color-span caveat

For momentum constrained to $W$, define

$$
K_{ij}=\sqrt{q_i}M_{ij}-\sqrt{q_j}M_{ji}.
$$

Its Gauss constraint is the commutator projection

$$
\sum_{i<j}K_{ij}C_{ij}=0.
$$

This says that the bivector $K$ belongs to the kernel of $\beta_W:\Lambda^2W\to\mathfrak{su}(3)$, $\beta_W(B_i\wedge B_j)=C_{ij}$. It does not imply $K=0$. General momentum adds

$$
-i\sum_i\sqrt{q_i}[B_i,P_i^\perp]
$$

to that Gauss equation. These terms can overlap the first image for a general subspace $W$, so the condition $K\in\ker\beta_W$ cannot simply be imposed on unrestricted phase space. The locked-inertia formulas retain the possible cancellation exactly.

There is a useful exception. If $W=\mathfrak m$ is the offblock space for the symmetric decomposition $\mathfrak{su}(3)=\mathfrak h\oplus\mathfrak m$, where $\mathfrak h=\mathfrak{su}(2)\oplus\mathfrak u(1)$, then

$$
[\mathfrak m,\mathfrak m]\subset\mathfrak h,
\qquad
[\mathfrak m,\mathfrak h]\subset\mathfrak m.
$$

The two Gauss contributions are orthogonal. Momentum outside $W$ cannot cancel the inside contribution and can be dropped when minimizing energy. This holds for arbitrary radii in this particular coordinate subspace.

## Rank-four geometry

The rank-four commutator kernel can be genuinely different from a sum of commuting planes. For the orthonormal frame

$$
(B_1,B_2,B_3,B_4)=(S_{13},A_{13},S_{23},A_{23}),
$$

where $S_{ij}=(E_{ij}+E_{ji})/\sqrt2$ and $A_{ij}=-i(E_{ij}-E_{ji})/\sqrt2$, direct commutation gives

$$
\ker\beta_W
=\operatorname{span}\{e_1\wedge e_3-e_2\wedge e_4,
\ e_1\wedge e_4+e_2\wedge e_3\}.
$$

Every nonzero combination has positive Pfaffian in the orientation $(e_1,e_2,e_3,e_4)$ and hence rank four. Thus no nonzero kernel element is decomposable, and this coordinate subspace contains no independent commuting pair. An attempted rank-four reduction to Cartan-plane motion would miss this case.

At equal radii the same frame has $\sum_iB_i^2=\operatorname{diag}(1,1,2)$ and $V=3q^2$, rather than the universal minimum $2q^2$ among isotropic rank-four frames. The larger potential matters when comparing kinetic savings with the breakup function. The paired kinetic estimate by itself is not valid for these unpaired momenta.

## Scope

These formulas solve the momentum minimization exactly at fixed coordinates and angular two-form; they do not require a paired ansatz, relative equilibrium, or momentum confined to the coordinate color span. They also identify a real obstruction to replacing the Gauss condition with full Gram symmetry.

The separate [full classical obstruction](full-classical-obstruction.md) bypasses this kinetic reduction and establishes the classical breakup lower bound for every coordinate rank, even without Gauss law. Thus higher coordinate rank is also covered; it is no longer an unresolved classical extension. The present finite-dimensional formulas remain useful for the exact momentum minimization and Gauss geometry. No claim about a quantum eigenstate follows from either classical statement.
