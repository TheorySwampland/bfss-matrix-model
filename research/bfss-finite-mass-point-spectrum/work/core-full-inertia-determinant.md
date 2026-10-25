# A full-inertia determinant for the physical gauge integral

## Result and scope

The actual gauge-displacement integral has a finite-rank upper bound that retains every inertia eigenvalue. Its determinant has the correct half-dimensional decay when the nonzero inertia is scaled up, including when the commutant is extensive. No least-positive-eigenvalue substitution, orbit reach or local coordinate chart is required.

The same theorem incorporates the orientation of the actual thermal mixedness matrix through a positive commutator map. Its proof uses the polar decomposition of a square Gaussian matrix and a weighted integral over the positive radial matrix. The radial integral is essential: replacing it by a scalar norm debit would spend the full ambient dimension even when only a fraction of the orbital directions are stiff.

The estimate has an explicit entropy constant of order $N^2$. That cost remains in every physical application. It is a complementary estimate to the [entropy-free Ward bound](core-orbit-ward-character.md), and does not itself prove a strict total heat capacity. These batch-94 derivations await independent review.

## The full commutator integral

Let $Y_1,\ldots,Y_k$ be any finite family of Hermitian $N\times N$ matrices, and let

$$
\begin{gathered}
\mathscr L=\sum_{\alpha=1}^k
\operatorname{ad}_{Y_\alpha}^*\operatorname{ad}_{Y_\alpha},
\qquad
\mathcal E(G)=\langle G,\mathscr LG\rangle_{\rm HS}
=\sum_\alpha\|[G,Y_\alpha]\|_{\rm HS}^2,\\
\mathcal J_N(\mathscr L)=\int_{U(N)}e^{-\mathcal E(U)}\,dU,
\qquad
T=\mathscr L/N,\qquad D=N^2.
\end{gathered}
\tag{1}
$$

The positive operator $\mathscr L$ acts on the complete complex matrix space. It preserves the real Hermitian space, and its complexification is the displayed complex operator. Its determinant is therefore the same as the determinant on the $D$-dimensional real Hermitian space. Its kernel is the complete common commutant of the $Y_\alpha$, including the identity.

The integral is unchanged if $U(N)$ is replaced by $SU(N)$, because multiplying $U$ by a scalar phase preserves $\mathcal E(U)$. No tracelessness premise on the individual $Y_\alpha$ is needed.

Choose parameters

$$
0<\rho<1,\qquad \epsilon>0,\qquad a\ge\frac{24}{\rho^2},
\qquad
a_1=(1+\epsilon)(1+\rho),
\qquad
\tau=\frac1{4\epsilon(1-\rho^2)}.
\tag{2}
$$

Define the explicit dimension constant

$$
\boxed{
C_N(a)=
2e^{N^2}a^{N^2/2}
2^{N(N-1)/2}\pi^{-N/2}N^{-N^2/2}
\prod_{j=1}^N\Gamma(j).
}
\tag{3}
$$

Then the principal bound is

$$
\boxed{
\mathcal J_N(\mathscr L)
\le
\min\left\{
1,\quad
C_N(a)\,
\frac{\det(I+\tau T/a)^{1/2}}
{\det(I+T/a_1)}
\right\}.
}
\tag{4}
$$

Every determinant in (4) includes the whole matrix space. Zero eigenvalues contribute exactly one. The parameters may be optimized after evaluating the displayed expression; no additional asymptotic hypothesis is needed for (4).

## Gaussian polar decomposition

Let $G$ be a square complex Gaussian matrix with independent entries of density $(N/\pi)e^{-N|z|^2}$. Gaussian integration in an orthonormal eigenbasis of $\mathscr L$ gives

$$
\mathbb E_G e^{-\mathcal E(G)/a_1}
=\det\!\left(I+\frac{\mathscr L}{a_1N}\right)^{-1}.
\tag{5}
$$

Write $G=UP$, with $P=(G^*G)^{1/2}$ positive and $W=P^2$. The matrix is invertible with probability one. Left-unitary invariance of the Gaussian law implies that, conditional on $P$, the polar factor has the unique Haar probability law. Thus $U$ is Haar and independent of $P$.

In Hilbert--Schmidt Lebesgue coordinates on the real Hermitian space, $W$ has density

$$
f_N(W)=c_Ne^{-N\operatorname{Tr}W}\mathbf1_{\{W>0\}},
\qquad
c_N=
\frac{N^{N^2}}
{(2\pi)^{N(N-1)/2}\prod_{j=1}^N\Gamma(j)}.
\tag{6}
$$

Here is a direct normalization and distribution check. If $\mathcal I_N=\int_{W>0}e^{-\operatorname{Tr}W}\,dW$, write

$$
W=
\begin{pmatrix}
x&z^*\\ z&C+zz^*/x
\end{pmatrix},
\qquad x>0,\quad C>0.
\tag{7}
$$

The Hilbert--Schmidt measure contributes $2^{N-1}$ for the complex off-diagonal coordinates. The change from the lower block to $C$ has unit Jacobian. Integrating $z$ gives $\pi^{N-1}x^{N-1}$, and integrating $x$ gives $\Gamma(N)$. Consequently

$$
\mathcal I_N=(2\pi)^{N-1}\Gamma(N)\mathcal I_{N-1},
\qquad \mathcal I_1=1,
\qquad
\mathcal I_N=(2\pi)^{N(N-1)/2}\prod_{j=1}^N\Gamma(j).
\tag{8}
$$

Scaling the whole Hermitian matrix gives (6)'s normalizing constant. Its Laplace transform is $\det(I+A/N)^{-N}$ for positive Hermitian $A$: congruence by a positive matrix has real Jacobian $(\det B)^{2N}$ for $W\mapsto BWB$, as diagonalization and the individual diagonal/off-diagonal coordinates show. The same transform follows from the $N$ independent Gaussian rows of $G$ for $\operatorname{Tr}(AG^*G)$. Uniqueness of the finite-dimensional Laplace transform identifies (6). This argument avoids an unspecified polar-coordinate normalization.

## The radial commutator is retained

On the event

$$
W=I+H,\qquad H=H^*,\qquad \|H\|_{\rm op}\le\rho,
\tag{9}
$$

one has $\|P\|_{\rm op}^2\le1+\rho$. Diagonalizing $W$ also gives, entry by entry,

$$
\|[P,Y_\alpha]\|_{\rm HS}^2
\le\frac1{4(1-\rho)}
\|[H,Y_\alpha]\|_{\rm HS}^2.
\tag{10}
$$

Indeed the divided difference of the square root is $(\sqrt{w_i}+\sqrt{w_j})^{-1}\le[2\sqrt{1-\rho}]^{-1}$; equal eigenvalues cause no difficulty.

Use $[UP,Y_\alpha]=[U,Y_\alpha]P+U[P,Y_\alpha]$ and apply the quadratic Young inequality to the entire commutator row. Equations (2) and (10) yield

$$
\boxed{
\mathcal E(UP)\le
(1+\epsilon)(1+\rho)\mathcal E(U)
+\frac{1+\epsilon^{-1}}{4(1-\rho)}\mathcal E(H),
\qquad
\frac{\mathcal E(UP)}{a_1}
\le\mathcal E(U)+\tau\mathcal E(H).
}
\tag{11}
$$

Independence of $U$ and $W$, followed by restriction to (9), therefore gives

$$
\det(I+T/a_1)^{-1}
\ge \mathcal J_N(\mathscr L)\,\mathcal R_N,
\qquad
\mathcal R_N=
\mathbb E_W\!\left[
\mathbf1_{\{\|W-I\|_{\rm op}\le\rho\}}
e^{-\tau\mathcal E(W-I)}
\right].
\tag{12}
$$

The radial factor is weighted by the same full inertia. It is not replaced by an unweighted small-ball probability and a scalar error involving $\operatorname{Tr}\mathscr L$.

By (6), symmetry of the set $\{\|H\|_{\rm op}\le\rho\}$ and the evenness of $\mathcal E(H)$,

$$
\begin{aligned}
\mathcal R_N
&=c_Ne^{-N^2}
\int_{\|H\|_{\rm op}\le\rho}
e^{-N\operatorname{Tr}H-\tau\mathcal E(H)}\,dH\\
&=c_Ne^{-N^2}
\int_{\|H\|_{\rm op}\le\rho}
\cosh(N\operatorname{Tr}H)e^{-\tau\mathcal E(H)}\,dH\\
&\ge c_Ne^{-N^2}
\int_{\|H\|_{\rm op}\le\rho}
e^{-aN\|H\|_{\rm HS}^2-\tau\mathcal E(H)}\,dH.
\end{aligned}
\tag{13}
$$

Both $I+H$ and $I-H$ are positive on that set, so the symmetry step stays within the true positive radial domain.

## A dimension-uniform fraction of the radial Gaussian

Normalize the Gaussian density in the last integral of (13). Its real covariance is $(2aNI+2\tau\mathscr L)^{-1}\preceq(2aN)^{-1}I$. For every complex unit vector $v$, the real Gaussian $v^*Hv$ consequently has variance at most $1/(2aN)$.

A $1/4$-net of the complex unit sphere has at most $9^{2N}$ points. For a Hermitian matrix the supremum over that net is at least half the operator norm. The scalar Gaussian tail and the union bound therefore imply

$$
\mathbb P\{\|H\|_{\rm op}>\rho\}
\le
2\exp\!\left[-N\left(\frac{a\rho^2}{4}-2\log9\right)\right]
\le2e^{-N(6-2\log9)}<\frac12,
\tag{14}
$$

where the last inequality holds even for $N=1$. This proof uses only covariance domination and does not require the anisotropic Gaussian to be invariant under unitary conjugation.

The full real Gaussian integral is

$$
\int_{\operatorname{Herm}_N}
e^{-aN\|H\|_{\rm HS}^2-\tau\mathcal E(H)}\,dH
=
\left(\frac{\pi}{aN}\right)^{N^2/2}
\det(I+\tau T/a)^{-1/2}.
\tag{15}
$$

Equations (13)--(15) give

$$
\boxed{
\mathcal R_N\ge
\frac12c_Ne^{-N^2}
\left(\frac{\pi}{aN}\right)^{N^2/2}
\det(I+\tau T/a)^{-1/2}.
}
\tag{16}
$$

Combining (12) and (16), and substituting (6), proves (3)--(4). The factor two in (3) may be replaced by the reciprocal of the sharper positive probability lower bound in (14), but that change has no extensive effect.

## Spectral consequence and its cost

Elementary Stirling summation gives

$$
\sum_{j=1}^N\log\Gamma(j)
=\frac12N^2\log N-\frac34N^2+O(N\log N).
\tag{17}
$$

For example, write the sum as $\sum_{k=1}^{N-1}(N-k)\log k$ and compare the two elementary sums with their integrals. Consequently

$$
\boxed{
\frac1{N^2}\log C_N(a)
\longrightarrow c(a):=\frac14+\frac12\log(2a).
}
\tag{18}
$$

If $\tau a_1\le a$, the determinant ratio in (4) is at most $\det(I+T/a_1)^{-1/2}$. This proves the simpler full-spectrum form

$$
\mathcal J_N(\mathscr L)
\le
\min\{1,\ C_N(a)\det(I+T/a_1)^{-1/2}\}.
\tag{19}
$$

The sharper ratio in (4) should be retained when possible. A fixed, fully explicit parameter choice is

$$
\rho=\frac12,\qquad \epsilon=1,\qquad a=96,
\qquad a_1=3,\qquad \tau=\frac13,
\tag{20}
$$

which yields

$$
\boxed{
\mathcal J_N(\mathscr L)
\le
\min\left\{
1,\quad
C_N(96)\prod_{j=1}^{N^2}
\frac{(1+\lambda_j(T)/288)^{1/2}}
{1+\lambda_j(T)/3}
\right\},
\qquad
c(96)=\frac14+\frac12\log192.
}
\tag{21}
$$

The one-eigenvalue ratio in (21) is decreasing on $[0,\infty)$ and at most one. Thus if at least $r$ eigenvalues of $T$ are at least $b>0$, then

$$
\mathcal J_N(\mathscr L)
\le
\min\left\{
1,\quad C_N(96)
\left[\frac{(1+b/288)^{1/2}}{1+b/3}\right]^r
\right\}.
\tag{22}
$$

There is no cost from smaller or zero eigenvalues. For example, a sequence with $r/N^2\to\vartheta>0$ has a positive certified extensive deficit whenever

$$
\vartheta\left[
\log(1+b/3)-\frac12\log(1+b/288)
\right]>c(96).
\tag{23}
$$

This is a sufficient condition, not an assertion that a specified BFSS source patch satisfies it. The right side is about $2.87875$ and cannot be dropped.

At fixed rank, replacing a given nonzero inertia by $s\mathscr L$ and letting $s\to\infty$ makes the ratio in (4) decay as $s^{-r/2}$, where $r=\operatorname{rank}\mathscr L$. This is half the true orbit dimension: the stabilizer Lie algebra is the Hermitian part of the common commutant. The statement supplies an upper estimate with that power, not a matching lower bound or a uniform interchange of the rank and scale limits.

## The actual thermal commutator matrix

Let $V=\mathfrak{su}(N)$ be the real Hermitian traceless color space. For any positive symmetric operator $C$ on $V$, choose a factorization $C=\sum_\alpha|v_\alpha\rangle\langle v_\alpha|$ and define

$$
\mathfrak L(C)=
\sum_\alpha\operatorname{ad}_{v_\alpha}^*
\operatorname{ad}_{v_\alpha}.
\tag{24}
$$

This is independent of the factorization: in a fixed orthonormal basis its coefficients depend linearly on the entries of $C$. The map is positive and order preserving. Its elementary identities are

$$
\begin{gathered}
\operatorname{Tr}C-\operatorname{Tr}(C\operatorname{Ad}_U)
=\frac12\langle U,\mathfrak L(C)U\rangle_{\rm HS},\\
\operatorname{Tr}_{M_N}\mathfrak L(C)=2N\operatorname{Tr}_V C,
\qquad
\mathfrak L(I_V)=2N P_{I^\perp}.
\end{gathered}
\tag{25}
$$

The first follows by expanding each squared commutator. The second uses tracelessness and $\operatorname{Tr}_{M_N}\operatorname{ad}_v^*\operatorname{ad}_v=2N\operatorname{Tr}(v^2)$. The third follows from the complete orthonormal-generator identity, or from $\sum_a t_aBt_a=\operatorname{Tr}(B)I-B/N$.

For the actual tuple $y=(y_1,\ldots,y_9)$ put $A_y=\sum_i|y_i\rangle\langle y_i|$ and let $\Lambda_y=\mathfrak L(A_y)$ be its full inertia. The [Gaussian character bound](core-thermal-invariant-moment.md#the-actual-gaussian-character-and-spectral-clipping) uses the actual mixedness $M_y=\operatorname{Tr}_{\rm spin}(I+K_y^2)$. For $p>0$, every $0\preceq C\preceq pM_y/8$ gives the pointwise comparison

$$
\begin{aligned}
e^{-q|y-\operatorname{Ad}_U y|^2}|\chi_y(U)|^p
&\le
\exp\!\left[-q|y-\operatorname{Ad}_U y|^2
-\operatorname{Tr}\{C(I-\operatorname{Ad}_U)\}\right]\\
&=\exp[-\langle U,\mathscr L_{y,C}U\rangle_{\rm HS}],\\
\mathscr L_{y,C}
&=q\Lambda_y+\frac12\mathfrak L(C).
\end{aligned}
\tag{26}
$$

In particular $C=pM_y/8$ retains the complete orientation of the actual mixedness through $\mathscr L_{y,C}=q\Lambda_y+(p/16)\mathfrak L(M_y)$. There is no positive-part scalar clipping penalty in (26). Reducing $C$ is optional and changes only an auxiliary upper comparison.

Applying (4) to the Hermitian generators of this commutator form proves

$$
\boxed{
\int e^{-q|y-\operatorname{Ad}_U y|^2}|\chi_y(U)|^p\,dU
\le
\inf_{\substack{0\preceq C\preceq pM_y/8\\
0<\rho<1,\ \epsilon>0,\ a\ge24/\rho^2}}
\min\left\{
1,\quad C_N(a)
\frac{\det[I+\tau\mathscr L_{y,C}/(aN)]^{1/2}}
{\det[I+\mathscr L_{y,C}/(a_1N)]}
\right\}.
}
\tag{27}
$$

All factors on the right concern the same configuration and the same thermal density. The actual displacement is preserved globally. No independent gauge averages have been multiplied.

For full mixedness $M_y=16I$, the thermal contribution in $\mathscr L_{y,C}/N$ at the full choice is exactly $2pP_{I^\perp}$. For a general covariance the positive matrix $\mathfrak L(M_y)$ need not be a scalar shift. Equation (27) keeps that distinction.

The [complete actual Pauli spectrum](core-orbit-ward-character.md#exact-pauli-thermal-commutator) supplies every eigenvalue of $\mathscr L_{y,M_y/8}$, including the scalar Pauli directions, all spectator multiplicities and the identity zero mode. It can be substituted directly in (27). This is a particular commuting example; the general comparison does not require $\Lambda_y$ and $\mathfrak L(M_y)$ to commute.

## Physical heat interface and remaining target

At the original native time $\beta=td$, set $p=1$ and $q=\ell d/(4t\sinh\ell)$, with its continuous value at $\ell=0$. Insert (27) into the unchanged [physical heat interface](core-thermal-invariant-moment.md#joint-physical-heat-at-the-unchanged-time):

$$
\operatorname{Tr}_{\rm ph}e^{-tL_{\Omega}/h}
\le k_{t,\ell}\int_\Omega
e^{d[H_{t,\ell}(|y|)-2tU(y)]}
Z_F(y,t)\,
\mathcal G_{\rm full}(y;t,\ell)\,dy,
\qquad h=d^{-1}.
\tag{28}
$$

Here $\mathcal G_{\rm full}$ is any valid right side of (27). The original quartic, fermion trace, harmonic compensation and full spatial measure remain. A proper constant-color compression is first bounded by ordinary form restriction to the uncompressed physical domain; its compressed exponential is not called Gaussian.

The theorem is stable under newly opened soft inertia directions in the precise spectral sense that each small eigenvalue simply contributes its actual determinant factor. It therefore addresses the loss exposed by the minimum-inertia phase floor. It does not assign a stiff spectral fraction to every scalar patch, control its volume, or prove that the actual source occupies a favorable region.

For pure displacement, the simple determinant in (19) has parameter $q/(a_1N^2)$ in front of $N\Lambda_y$. This supplies a direct interface for an integrated full-inertia determinant estimate. Its dimension constant $C_N(a)$ must be paid together with the original scalar and Yukawa phase. Taking the minimum with the companion Ward estimate and the earlier exact scalar moment bounds is legitimate; multiplying those independently averaged upper bounds is not.

The [adaptive block theorem](core-adaptive-block-inertia.md#paying-every-block-profile) now supplies an integrated determinant estimate on a stated matrix cap, with the complete flag-volume cost. Its fixed-radius large-parameter half-determinant rate is at least $(2/9)N^2\log a_N$ for every $a_N\to\infty$. The finite formula must be used when the physical oscillator radius also varies. The same theorem constructs an actual two-component source row with exact Gram preservation, while paying its outer-tube factor and IMS energy separately.

The global patch sum, strict capacity below $256$, and the original exact point-spectrum question remain unresolved.

## Provenance

The unit entry and original problem were reread in full at the start of batch 94. The accepted own-unit inputs are the orientation-sensitive Gaussian character bound and the original physical heat comparison. The Gaussian polar argument, positive radial density normalization, weighted radial comparison, finite covariance-net estimate, full-spectrum determinant and its joint physical application are derived here. A focused helper independently developed the positive-color commutator formulation and the complementary Ward estimate during the same batch.

No external theorem beyond the displayed elementary Gaussian, matrix and integration arguments is imported. The Markdown style skill remains applied. Only this research unit and temporary files were used; no other unit, forum or AGENTS2.md was consulted. This is a research derivation, not a separate independent review or numerical spectral certificate.
