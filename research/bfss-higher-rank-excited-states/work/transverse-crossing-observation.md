# Transverse crossing observation

Date: 2026-10-14. Status: exact cross-Gram, common-kernel, and aggregate-coercivity identities for the actual decorated crossing derivative, pending independent review. This is new variation in the physical bend direction, not a re-audit of the earlier vertex. It does not identify a coherent passage amplitude or a radiation width.

The unit [ENTRY.md](../ENTRY.md) was reread in full. The coefficient and its normalization are those of [the decorated vertex](decorated-yukawa-vertex.md) and [the decorated crossing kernel](decorated-crossing-kernel.md). The complete aggregate spectrum has a separate short derivation in [the aggregate bend Gram](aggregate-bend-gram.md). All Clifford multiplicities and graded tensor products are retained.

## Result

Fix distinct collinear centers with short lengths $a,b>0$, set $s=a+b$, and write

$$
\lambda=\frac{s^3}{2a^3b^3}.
\tag{1}
$$

For every real transverse bend vector $\eta\in e^\perp\simeq\mathbb R^8$, let $K_{\pm,\eta}$ be the actual splitting derivative after removing $hz$, and let $L_\eta=(L_{D,\eta},L_{P,\eta})$ be the derivative from both decorated triangle orientations to the double-short-pair and long-pair occupations. A common collinear oscillator/spin frame is used for all directions.

The actual coefficients obey the stronger cross-Gram identity

$$
\boxed{
K_{\pm,\eta}^*K_{\pm,\nu}
=\lambda\,\langle\eta,\nu\rangle I_{16}.
}
\tag{2}
$$

In particular, fix a real unit bend $\eta_0$. On its full decorated kernel $\mathcal D_{\eta_0}=\ker L_{\eta_0}$, including arbitrary Cartan entanglement,

$$
\boxed{
P_{\mathcal D_{\eta_0}}L_\eta^*L_\nu
P_{\mathcal D_{\eta_0}}
=\lambda\bigl[
\langle\eta,\nu\rangle
-\langle\eta,\eta_0\rangle\langle\nu,\eta_0\rangle
\bigr]P_{\mathcal D_{\eta_0}}.
}
\tag{3}
$$

The long-pair component separately vanishes on this space for every bend: $L_{P,\eta}\mathcal D_{\eta_0}=0$. The positive observation in (3) is entirely in the double-short-pair output.

For an orthonormal basis $\eta_1,\ldots,\eta_8$,

$$
\boxed{
\sum_{\mu=1}^8\|L_{\eta_\mu}\psi\|^2
=7\lambda\|\psi\|^2,\qquad \psi\in\mathcal D_{\eta_0}.
}
\tag{4}
$$

Thus any direction independent of $\eta_0$ removes its kernel, and

$$
\ker L_\eta\cap\ker L_\nu=0
\quad\text{whenever }\eta,\nu\text{ are nonparallel and nonzero}.
\tag{5}
$$

A stronger bound holds on the entire decorated triangle space:

$$
\boxed{
7\lambda I
\le\sum_{\mu=1}^8L_{\eta_\mu}^*L_{\eta_\mu}
\le11\lambda I.
}
\tag{6}
$$

Both constants are sharp. At $a=b=1$, $\lambda=4$, so (4) has coefficient $28$ and (6) has bounds $28$ and $44$ in the middle-displacement bend coordinate used below.

## Common frame

The geometry used to define the derivative is

$$
c_1=-ae,\qquad c_2=z\eta,\qquad c_3=be.
\tag{7}
$$

The irrelevant center-of-mass translation is understood. The fixed-$e$ slice, gamma matrices, creator phases, and canonical graded factor order are chosen once at $z=0$. Different $\eta$ are derivatives in this same fiber, rather than matrices computed in separately rotated, unidentified frames.

The four actual vertex blocks are linear in $\eta$. To make the extension from unit vectors transparent, write the two-fermion block as

$$
K_{FF,\eta}w
=\frac1{\sqrt{2s}}\left[
-d(\eta\cdot w)I-q\gamma^{\eta,w}\right],
\qquad
d=\frac12\left(\frac1a-\frac1b\right),\quad
q=\frac12\left(\frac1a+\frac1b\right),
$$

where $\gamma^{\eta,w}=[\gamma(\eta),\gamma(w)]/2$. This is the same formula as in the vertex note and is bilinear without assuming $|\eta|=1$. The $BB$, $BF$, and $FB$ formulas there are visibly linear in $\eta$ as well. Thus $K_{\eta+\nu}=K_\eta+K_\nu$, and $K_{t\eta}=tK_\eta$ for real $t$.

The collective Ward operators

$$
Q_A=\frac{\sqrt a\,q_A^{(1)}+\sqrt b\,q_A^{(2)}}{\sqrt s}
$$

do not depend on the bend direction. The previously derived exact identities therefore hold in this common frame for every real $\eta$:

$$
Q_AK_\eta=K_\eta q_A,\qquad
K_\eta^*K_\eta=\lambda|\eta|^2I.
\tag{8}
$$

The second formula includes the gauge-spin contribution in the fermion-input blocks. It would not follow from the purely bosonic restriction alone.

## Cross-Gram proof

Taking the adjoint of the Ward identity in (8) gives

$$
q_AK_\eta^*K_\nu
=K_\eta^*Q_AK_\nu
=K_\eta^*K_\nu q_A.
$$

The eight source Clifford generators act irreducibly on the complex sixteen-dimensional one-quantum fiber, so $K_\eta^*K_\nu$ is a scalar matrix. In the explicit real gamma basis, the actual $K_\eta$ and $K_\nu$ are real. The scalar is consequently real. Its adjoint relation makes it symmetric in $\eta,\nu$.

Polarizing the diagonal identity in (8) now yields

$$
K_\eta^*K_\nu
=\frac{\lambda}{2}
\bigl(|\eta+\nu|^2-|\eta|^2-|\nu|^2\bigr)I
=\lambda\langle\eta,\nu\rangle I,
$$

which proves (2), separately for each charge orientation. The real coefficient structure is essential here: polarization of the diagonal Gram alone would not exclude an imaginary antisymmetric scalar cross term.

For orthonormal bends, the eight ranges $\operatorname{Ran}K_{\pm,\eta_\mu}$ are mutually orthogonal. Their direct sum has dimension $8\cdot16=128$ inside the $256$ dimensional short-pair space. This is a consequence of the actual intertwiner, rather than a representation-dimension assumption.

## Kernel observation

Use the preceding canonical graded factorization

$$
T_+=W_+\widehat\otimes U_-,
\qquad
T_-=U_+\widehat\otimes W_-.
$$

For a unit $\eta_0$, every vector in its full kernel is uniquely

$$
\psi_C^{(0)}
=\bigl((K_{+,\eta_0}\widehat\otimes I)C,
 -(I\widehat\otimes K_{-,\eta_0})C\bigr),
\qquad
\|\psi_C^{(0)}\|^2=2\lambda\|C\|^2,
\tag{9}
$$

where $C\in U_+\widehat\otimes U_-\widehat\otimes\mathcal F_C$. For another real bend $\nu$, its double-pair output is

$$
L_{D,\nu}\psi_C^{(0)}
=
\bigl(K_{+,\eta_0}\widehat\otimes K_{-,\nu}
-K_{+,\nu}\widehat\otimes K_{-,\eta_0}\bigr)C.
\tag{10}
$$

Its long-pair output is exactly zero, since (2) gives two equal terms with opposite signs:

$$
L_{P,\nu}\psi_C^{(0)}
=\lambda\langle\nu,\eta_0\rangle C
-\lambda\langle\nu,\eta_0\rangle C=0.
\tag{11}
$$

Applying (2) to both factors in the mixed inner product of (10) gives, for arbitrary $C,C'$,

$$
\begin{aligned}
\langle L_{D,\eta}\psi_C^{(0)},
L_{D,\nu}\psi_{C'}^{(0)}\rangle
={}&2\lambda^2
\bigl[\langle\eta,\nu\rangle
-\langle\eta,\eta_0\rangle\langle\nu,\eta_0\rangle\bigr]
\langle C,C'\rangle.
\end{aligned}
$$

Equations (9) and (11) prove the operator identity (3). It is valid with the complete Cartan module, because every $K_{\pm,\eta}$ is even and acts trivially on that factor.

The normalized embeddings
$J_\eta C=(2\lambda)^{-1/2}\psi_C^{(\eta)}$
of the individual kernel spaces satisfy

$$
J_\eta^*J_\nu=\langle\eta,\nu\rangle I
\quad\text{for unit real }\eta,\nu.
$$

Thus orthogonal bend directions have orthogonal cancellation spaces. More generally, every principal angle between these two equally dimensional spaces is the angle with cosine $|\langle\eta,\nu\rangle|$. This gives a precise geometric description of how the cancellation moves with the physical bend.

## Complete aggregate

The [aggregate Gram derivation](aggregate-bend-gram.md) gives the entire spectrum without building an $8192\times8192$ matrix. Write
$\mathcal K_\pm=\bigoplus_{\mu=1}^8\operatorname{Ran}K_{\pm,\eta_\mu}$.
In $T_+$ and $T_-$ the corresponding active parts each have dimension $128\cdot16=2048$. The complement has total dimension $4096$.

The operator

$$
R=\sum_{\mu=1}^8
K_{+,\eta_\mu}\widehat\otimes K_{-,\eta_\mu}^*
$$

is $\lambda$ times a partial isometry between the two active parts. Consequently

$$
\sum_\mu L_{D,\eta_\mu}^*L_{D,\eta_\mu}
=
\begin{pmatrix}8\lambda I&R\\R^*&8\lambda I\end{pmatrix}.
$$

Adding the long-pair component adds $\lambda$ to each active diagonal and adds one further $R$ to the off-diagonal. The exact fast spectra, before tensoring with the Cartan module, are:

| Observation | Eigenvalue | Multiplicity |
| --- | --- | --- |
| Double pair only | $7\lambda$ | $2048$ |
| Double pair only | $8\lambda$ | $4096$ |
| Double pair only | $9\lambda$ | $2048$ |
| Double pair and long pair | $7\lambda$ | $2048$ |
| Double pair and long pair | $8\lambda$ | $4096$ |
| Double pair and long pair | $11\lambda$ | $2048$ |

In particular, double-pair output alone proves the lower bound in (6). For any $m$ orthonormal bends, the analogous sharp lower bound is $(m-1)\lambda I$. Two orthogonal bends are already $\lambda$-coercive on the whole decorated triangle source.

## Covariance

Let $M$ be a real symmetric positive semidefinite matrix on the eight physical bend components, and define

$$
G_M=\sum_{\mu,\nu}M_{\mu\nu}L_{\eta_\mu}^*L_{\eta_\nu},
\qquad \tau=\operatorname{Tr}M.
$$

Diagonalizing $M$ by a real orthogonal change of bend basis and using (2), a positive eigenvalue $d$ of $M$ contributes an active two-by-two block with eigenvalues

$$
\lambda(\tau-d),\qquad \lambda(\tau+3d)
$$

for the full output, and $\lambda(\tau-d),\lambda(\tau+d)$ for double-pair output alone. The remaining eigenvalue is $\lambda\tau$. Therefore both have the sharp minimum

$$
\boxed{\lambda_{\min}(G_M)
=\lambda\bigl(\operatorname{Tr}M-\|M\|\bigr).}
\tag{12}
$$

This is strictly positive exactly when $M$ has rank at least two. For two real unit bends with inner product $\rho$, their combined unweighted observation has minimum $\lambda(1-|\rho|)$.

On the kernel of one fixed bend $\eta_0$, (3) gives the more precise compression

$$
\boxed{
P_{\mathcal D_{\eta_0}}G_M P_{\mathcal D_{\eta_0}}
=\lambda\bigl[\operatorname{Tr}M-\eta_0^tM\eta_0\bigr]
P_{\mathcal D_{\eta_0}}.
}
\tag{13}
$$

A covariance with any nonzero component perpendicular to the ray bend therefore observes its full cancellation space, even when that covariance has rank one. Rank at least two is the condition for observing all decorated sources simultaneously.

## Physical coordinate

The $z$ convention (7) is a middle-center displacement with fixed endpoints. For a general infinitesimal transverse variation, its invariant bend is

$$
z=\delta c_2-\frac b{s}\delta c_1-\frac a{s}\delta c_3.
\tag{14}
$$

This vanishes on common translations and on infinitesimal rotations of the collinear configuration. In the center-of-mass-free trace metric $\sum_a|dc_a|^2$, its normal gradient has squared norm

$$
\chi=1+\frac{a^2+b^2}{s^2}
=\frac{2(a^2+ab+b^2)}{s^2}.
\tag{15}
$$

A unit normal coordinate is therefore $q=z/\sqrt\chi$, and its derivative vertex is $\sqrt\chi\,L_\eta$. All normal-coordinate observation Grams acquire the factor $\chi$. At $a=b=1$, this changes $7\lambda=28$ to $42$. The two values refer to different specified coordinates; they are not competing normalizations.

For the same reason, the principal triangle–pair gap reads

$$
W_\triangle-W_P
=\frac{s}{2ab}|z|^2+O(|z|^4)
=\frac{a^2+ab+b^2}{abs}|q|^2+O(|q|^4).
$$

Packet covariance and phase curvature must use a consistent choice of $z$ or the unit normal $q$.

The full interoccupation order-$h$ coefficient vanishes at collinearity for every slow momentum $\xi$. Hence its $\xi$ derivative vanishes there too. Its tangential derivatives along the collinearity manifold vanish in compatible covariant frames. The eight bend derivatives computed above are therefore the relevant first spatial derivatives; they are not selected from an unaccounted momentum-dependent interoccupation coefficient.

## Scope

These identities concern the actual first derivative of the matrix coefficient and its squared observations. A coherent passage involves an oscillatory integral of matrix-valued amplitudes, so positivity of $G_M$ alone is not positivity of that integral. The [quadratic wavepacket theorem](quadratic-crossing-wavepacket.md) treats a leading nonzero ray derivative; the subsequent [transverse packet theorem](transverse-crossing-wavepacket.md) derives the next $h^{5/6}$ term on its kernel, with phase and centering corrections controlled. The [exact quadratic model](transverse-quadratic-model.md) makes the same mechanism explicit.

The present result supplies exact algebra for that calculation: the fixed-ray kernel has the compression (13), and only double-pair output contributes at this transverse order. It does not assert that an arbitrarily chosen packet samples a prescribed covariance, nor that a resulting local packet transition reaches an escape channel. Parent rotation/parity selection, global transport, and the actual radiation map remain separate.

No new large matrix calculation or independent rechecking of the existing coefficient certificate was required. Equation (2) follows from the already established actual Ward, real-structure, and scalar-Gram identities; the remaining statements use explicit tensor contractions and two-by-two blocks.
