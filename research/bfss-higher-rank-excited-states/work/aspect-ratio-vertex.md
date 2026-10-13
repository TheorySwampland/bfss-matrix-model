# Aspect-ratio vertex

Date: 2026-10-14. Status: exact finite-fiber ratio derivative of the normalized splitting vertex, with an integer coefficient certificate. The active-frame connection vanishes, while the derivative has a nonzero component normal to the entire all-bend active space. This note does not identify a full slow covariant Hamiltonian or infer radiation.

The unit [ENTRY.md](../ENTRY.md) was reread in full. The inputs are the actual [decorated splitting vertex](decorated-yukawa-vertex.md), its common real Clifford frame, and the active identification in [the factorized channel](factorized-crossing-channel.md). Old coefficient certificates, output, and status files are unchanged.

## Normalized vertex

Let $r=a/b$, fix $b=1$, and write

$$
\theta=\arctan(r^{-1/2}),\qquad
x=\cos\theta=\sqrt{\frac a{a+b}},\qquad
y=\sin\theta=\sqrt{\frac b{a+b}}.
$$

With $\lambda=(a+b)^3/(2a^3b^3)$, put $F_\eta=K_\eta/\sqrt\lambda$. This normalization removes uniform scaling of $a,b$. For a real unit bend $\eta$, retain the real triality matrices $g_i$ and set $J_i=g_\eta g_i^t$, where $g_\eta=\sum_i\eta_i g_i$. The negative circulation uses fast chirality $S_+$; the positive circulation replaces every $g_i$ by $g_i^t$ and uses $S_-$. All formulas below hold for both.

The four normalized blocks simplify to

$$
\begin{aligned}
(F_{BB,\eta}w)_{ij}
&=-x^2y^2\delta_{ij}(\eta\cdot w)
+y^2\eta_iw_j+x^2\eta_jw_i,\\
(F_{FF,\eta}w)_{\mu\nu}
&=xy\left[x^2(\eta\cdot w)I-\frac12J(w)\right]_{\mu\nu},\\
(F_{BF,\eta}\chi)_{i\nu}
&=\left[\left(y^3\eta_iI+\frac12x^2yJ_i\right)\chi\right]_\nu,\\
(F_{FB,\eta}\chi)_{\mu j}
&=\left[\left(x^3\eta_jI+\frac12xy^2J_j\right)\chi\right]_\mu.
\end{aligned}
\tag{1}
$$

The target order is the same as in the decorated-vertex note, including the two-fermion creation order. Every Cartan Clifford factor remains a spectator in this coefficient calculation.

## Rotation identity

Let $q_A$ be the eight odd Clifford matrices on $U=V_B\oplus S_F$, and let $\Pi$ be its parity. On $W=U\widehat\otimes U$, define

$$
q_{1,A}=q_A\otimes I,\qquad
q_{2,A}=\Pi\otimes q_A,
\qquad
G=\frac12\sum_{A=1}^8q_{1,A}q_{2,A}.
\tag{2}
$$

In the real coefficient basis, $G$ is real skew-symmetric. Directly differentiating (1) gives the exact identity

$$
\boxed{\partial_\theta F_\eta=-GF_\eta.}
\tag{3}
$$

At $\theta=0$, the smooth endpoint of (1) is

$$
F_{\eta,0}u=u\otimes\eta_B.
$$

Although this endpoint need not be used as a physical finite-ratio configuration, it is a convenient exact initial value for the finite coefficient identity. Consequently

$$
\boxed{
F_{\eta,\theta}=e^{-\theta G}F_{\eta,0}.
}
\tag{4}
$$

This agrees with the collective Clifford frame $Q_A=xq_{1,A}+yq_{2,A}$ and relative frame $R_A=yq_{1,A}-xq_{2,A}$. Indeed,

$$
[G,q_{1,A}]=-q_{2,A},\qquad
[G,q_{2,A}]=q_{1,A},\qquad
G=-\frac12\sum_AQ_AR_A.
$$

## Connection

For an orthonormal bend basis, let $F$ denote the $256\times128$ isometry with columns $F_{e_j}$. Its active image is $\mathcal W=\operatorname{Ran}F$. At $\theta=0$, the second tensor factor of this image is bosonic; every summand of $G$ changes its parity. Hence

$$
F_{\eta,0}^*GF_{\nu,0}=0
$$

for every pair of bends. Since $G$ commutes with its own exponential, (4) gives

$$
\boxed{
\Gamma_{\eta\nu}(r)
\equiv F_\eta^*\partial_rF_\nu=0,
\qquad
\partial_rF_\nu=-\theta'(r)GF_\nu,
\quad
\theta'(r)=-\frac1{2\sqrt r(1+r)}.
}
\tag{5}
$$

The derivative is entirely normal to the full $128$-dimensional all-bend active space:

$$
P_{\mathcal W}\partial_rF=0.
\tag{6}
$$

Both orientations have the same zero connection in their common coefficient frames. The conclusion is stronger than vanishing of a single-bend scalar Berry form; every $16\times16$ cross-bend connection block vanishes. It does not say that the active subspace is constant: $G$ maps it into its orthogonal complement.

## Normal Gram

The normal Gram is independent of $\theta$ before inserting the scalar $\theta'(r)^2$. Define

$$
N_{\eta\nu}=(\partial_\theta F_\eta)^*
\partial_\theta F_\nu.
$$

For basis bends, or by bilinear extension for arbitrary real bends, its two source parity blocks are

$$
\boxed{
\begin{aligned}
N_{\eta\nu}\big|_{V_B}
&=2(\eta\cdot\nu)I
+2\bigl(|\eta\rangle\langle\nu|
-|\nu\rangle\langle\eta|\bigr),\\
N_{\eta\nu}\big|_{S_F}
&=(\eta\cdot\nu)I+g_\eta g_\nu^t.
\end{aligned}
}
\tag{7}
$$

Thus the non-scalar cross-bend part is the source Spin(8) rotation generator, with its vector and chiral spinor actions. The vector blocks coincide for the two orientations; the spinor blocks use the two opposite chiralities. In particular,

$$
N_{\eta\eta}=2I_{16}\quad (|\eta|=1),
\qquad
F_\eta^*\partial_r^2F_\nu
=-\theta'(r)^2N_{\eta\nu}.
\tag{8}
$$

The last equality uses (5), so the $\theta''$ term has zero compression. The first ratio jet has no active Clifford-bivector connection, while the compressed second jet has the explicit bivector structure (7).

For completeness, the spectrum of the full normal Gram on bend–source coefficients is elementary. If $C$ is a bosonic coefficient matrix with bend index first, its action is

$$
NC=2C-2C^t+2(\operatorname{Tr}C)I.
$$

It has eigenvalue $16$ on the scalar line, $4$ on the $28$-dimensional antisymmetric space, and $0$ on the $35$-dimensional symmetric traceless space. On vector-spinors, define

$$
(P_\gamma\chi)_i=\frac18g_i\sum_jg_j^t\chi_j.
$$

The Clifford relation makes $P_\gamma$ an orthogonal rank-eight projection, and (7) gives $N=I+8P_\gamma$. Therefore the ratio derivative has singular values

| Singular value of $(I-P_{\mathcal W})\partial_rF$ | Multiplicity |
| --- | --- |
| $4|\theta'|$ | $1$ |
| $3|\theta'|$ | $8$ |
| $2|\theta'|$ | $28$ |
| $|\theta'|$ | $56$ |
| $0$ | $35$ |

Its rank is $93$, and its kernel is exactly $\operatorname{Sym}^2_0(V_B)$ in the source-boson–bend coefficient space. This kernel is independent of the ratio in the stated source trivialization. Each fixed real unit bend is nevertheless injective:

$$
(\partial_rF_\eta)^*(\partial_rF_\eta)
=\frac1{2r(1+r)^2}I_{16}.
\tag{9}
$$

The kernel of the all-bend derivative thus requires correlated source and bend coefficients.

## Certificate

The [exact finite probe](aspect-ratio-vertex.py) imports only the real gamma construction from the earlier certificate. It checks both chiralities and all $128$ source–bend columns using integer arithmetic. Set

$$
X=q^2-1,\qquad Y=2q,\qquad Z=q^2+1,
\qquad x=X/Z,\quad y=Y/Z.
$$

Multiplying (1) and its angular derivative by $2Z^4$ gives integer polynomial numerators of degree at most eight in $q$. The residual $2\partial_\theta F+(2G)F$ has the same degree bound. Its exact vanishing for $q=1,\ldots,9$ therefore proves (3) identically, rather than merely sampling it. The probe separately checks the initial connection and all normal cross-Gram blocks (7). The command `uv run --no-project --with numpy python research/bfss-higher-rank-excited-states/work/aspect-ratio-vertex.py` passes.

These are ratio derivatives of the actual normalized finite splitting coefficient in a fixed normalized oscillator trivialization. Incorporating frequency-dependent oscillator squeezing, the full slow kinetic connection, or a varying physical propagation ray remains a separate step.
