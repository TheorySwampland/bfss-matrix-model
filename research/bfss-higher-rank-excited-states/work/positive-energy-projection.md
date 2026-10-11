# Positive-energy fast projection

This note extends the supplied fast-analysis estimates to a localized state of arbitrary finite physical energy on a large SU(3) $2+1$ chart. The result is a quantitative local lower comparison with the exact internal SU(2) plus center Hamiltonian. Its scalar fast projection is independent of the chosen supercharge. The initial derivation concerns one fixed spectral slice. The final section constructs an intrinsic SU(3) slice and extends the estimate to an exactly Spin(9)-equivariant extraction.

## Source and scope

The source is the authorized 2026-09-24 manuscript [The unique threshold bound state of the SU(N) BFSS model](../input/openai/threshold-bound-state/main.tex), specifically [Section 4](../input/openai/threshold-bound-state/sections/04-fast-analysis.tex): `lem:raw-estimates`, `lem:slice`, `lem:fast-line`, and the proof of `lem:fast-projection`. Its zero-energy or fixed graph-norm statements are used through their displayed exact identities; the positive-energy estimate is derived below. No additional spectral assertion about excited states is assumed.

Fix a compact $2+1$ spectral chart with scalar block centers separated by a positive constant in the dimensionless coordinates. All constants are uniform on a smaller compact chart. Write

$$
X=Rx,\qquad h=R^3,\qquad R\ge1,
$$

and use the source's unitary slice coordinates $(b,t)$, with $x=b+t/\sqrt h$. The charge is

$$
D=\sqrt h\,E_v(b)+D_v^s(h,0)+\mathcal R_v.
$$

For a fixed unit spinor $v$, its physical square is the full Hamiltonian on gauge-equivariant states. Thus, for a localized state $\psi$ in the flat slice representation, set

$$
n=\|\psi\|,\qquad d=R^{-1}\|D\psi\|,
\qquad q_3(\Psi)=d^2.
$$

The equality refers to the corresponding physical localized vector, before slice and dilation. A localized vector is sufficient: its cutoff cost belongs to the separate IMS argument.

Write $c=c(b)$ for the scalar block projection and assume

$$
|b-c(b)|\le\delta,\qquad 0\le\delta\le\delta_0,
$$

where $\delta_0$ is small enough for the source's neutral fast-line lemma. Let $P_v(b)$ be its exact fast kernel projection. Let $P_0(c)$ denote the common scalar-center projection, with normalized even section $\chi_0(c)$. Define the scalar extraction

$$
\eta_0(b)=\langle\chi_0(c(b)),\psi(b,\cdot)\rangle_f.
$$

After the inverse slow dilation $B=Rb$, the coefficient $\eta_0$ represents a physical slow state $\phi_0$. Its slow energy is

$$
q_s(\phi_0)=R^{-2}\|D_v^s(h,0)\eta_0\|^2.
$$

This is the exact internal SU(2) plus free relative-center form. The coefficient has ordinary slow $K_0$ equivariance, because the scalar fast section has the source's equivariance and carries no extra scalar character.

## Raw bound

The undeformed square identity and the compact support give, without requiring $\|D\psi\|=O(1)$,

$$
\|p\psi\|^2+h^2\|[x,x]\psi\|^2
\le C\bigl(\|D\psi\|^2+h n^2\bigr).
$$

The exact slice argument therefore gives

$$
\|p_t\psi\|+\|t\psi\|
+h^{-1/2}\|p_b\psi\|
\le C A,
\qquad
A=n+h^{-1/2}\|D\psi\|
=n+R^{-1/2}d.
\tag{1}
$$

The estimates are form-domain estimates. As in the source, one first uses local regularity and smoothing at each fixed $h$ to justify the intermediate separated operators, then passes to the graph domain.

## Quantitative fast concentration

Choose an even $K_0$-invariant fast cutoff $\rho_M(t)$, equal to one for $|t|\le M$, supported in $|t|\le2M$, and with $|\nabla\rho_M|\le C/M$. Then

$$
\|(1-\rho_M)\psi\|\le C A/M.
\tag{2}
$$

The exact remainder has only the types $t^2$, $tp_t$, $h^{-1/2}tp_b$, and bounded spin and density multipliers. On the cutoff support,

$$
\|\mathcal R_v\rho_M\psi\|
\le C(MA+n).
\tag{3}
$$

The useful bound on $t^2$ is $\|t^2\rho_M\psi\|\le2M\|t\psi\|$, which uses only the first moment already present in (1). No second-moment assumption on $\psi$ is needed. For $tp_t$, differentiate the cutoff once and use $|t\nabla\rho_M|\le C$; for $tp_b/\sqrt h$, use the last term of (1).

The cutoff commutator obeys

$$
\|[D/\sqrt h,\rho_M]\psi\|
\le C(M^{-1}+h^{-1/2})n.
\tag{4}
$$

The $tp_b$ term commutes with $\rho_M$, and the $tp_t/\sqrt h$ term contributes only $Ch^{-1/2}n$.

Put $\mathcal A=E_v+h^{-1/2}D_v^s$. Equations (3) and (4) imply

$$
\|\mathcal A\rho_M\psi\|
\le h^{-1/2}\|D\psi\|
+C M^{-1}n+C h^{-1/2}(MA+n).
\tag{5}
$$

The exact graded anticommutator is

$$
\{E_v,D_v^s\}
=-i\sum_{i,Q}\theta_s^Q(A_i)\,\partial_{b_i^Q}E_v.
$$

In particular the large slow multiplier $h[b,b]$ gives no contribution. Since the differentiated fast operator is linear in $(p_t,t)$,

$$
\left|
\langle\rho_M\psi,\{E_v,D_v^s\}\rho_M\psi\rangle
\right|
\le Cn(A+n/M).
\tag{6}
$$

Expanding $\|\mathcal A\rho_M\psi\|^2$, dropping the nonnegative slow square, and using the uniform fast gap gives

$$
\|(1-P_v)\rho_M\psi\|
\le C\left(
\|\mathcal A\rho_M\psi\|
+h^{-1/4}\sqrt{n(A+n/M)}
\right).
$$

Choose $M=h^{1/6}=R^{1/2}$. Combining this with (2) and (5) yields the quantitative estimate

$$
\boxed{
\|(1-P_v)\psi\|
\le C R^{-1/2}(d+n).
}
\tag{7}
$$

The estimate holds with one constant for all localized form-domain states; a physical energy bound is needed only to conclude concentration as $R\to\infty$. For this cutoff the dimensionless transverse support has size $M/\sqrt h=R^{-1}$, so the cutoff remains in the fixed chart for large $R$.

## Scalar projection of the fast charge

The common scalar-center section solves $E_v(c)\chi_0(c)=0$ for every unit $v$. The smooth coefficient and oscillator-moment bounds in the source imply

$$
\|E_v(b)\chi_0(c(b))\|_f\le C\delta.
\tag{8}
$$

Regarded as a fast-fiber map into the slow fiber, $\langle\chi_0,E_v(b)\,\cdot\rangle_f$ is consequently bounded with norm $C\delta$. Since $E_v(b)P_v(b)=0$, it only sees the complement of the exact fast kernel. This is the needed improvement over the estimate that would bound it on all of $\psi$:

$$
\begin{aligned}
R^{-1}\sqrt h\,
\|\langle\chi_0,E_v(b)\psi\rangle_f\|
&\le C R^{1/2}\delta\,\|(1-P_v)\psi\|\\
&\le C\delta(d+n).
\end{aligned}
\tag{9}
$$

There is no appeal to an unbounded operator norm for $E_v$: (8) estimates its action on the smooth oscillator bra, after integration by parts.

## Projected remainder and slow comparison

The source's proof of `fast:projected-remainder` works with the scalar bra $\chi_0$ as well as with the exact kernel bra $\chi_v$, because it needs only uniform oscillator moments. It yields

$$
\|\langle\chi_0,\mathcal R_v\psi\rangle_f\|
\le C\left(n+h^{-1/2}\|p_b\psi\|\right)
\le C(n+R^{-1/2}d).
\tag{10}
$$

Also, differentiating the scalar bra costs only $Cn$ on this compact chart. All slow Clifford multipliers commute with the even fast projection, including the possibly large $h[b,b]$ multiplier. Projecting the exact charge identity and using (9) and (10) therefore gives

$$
\boxed{
q_s(\phi_0)^{1/2}
\le
(1+C\delta+C R^{-3/2})q_3(\Psi)^{1/2}
+C(\delta+R^{-1})\|\Psi\|.
}
\tag{11}
$$

The cancellation in the source's diagonal-compression lemma is not needed for this positive-energy estimate: a bounded dimensionless projected remainder already costs only $R^{-1}$ in the physical charge.

For $\alpha=\delta+R^{-1}$ sufficiently small, elementary Young inequalities turn (11) into the uniform local form inequality

$$
\boxed{
q_3(\Psi)
\ge (1-C\alpha)q_s(\phi_0)
-C\alpha\|\Psi\|^2.
}
\tag{12}
$$

The scalar coefficient also retains the norm. The projection perturbation estimate $\|P_v(b)-P_0(c(b))\|\le C\delta$, together with (7), gives

$$
\|(1-P_0)\psi\|
\le C R^{-1/2}(d+n)+C\delta n.
$$

Since scalar extraction is a fiberwise orthogonal projection,

$$
\boxed{
\|\phi_0\|^2
\ge
\bigl[1-C(\delta^2+R^{-1})\bigr]\|\Psi\|^2
-C R^{-1}q_3(\Psi).
}
\tag{13}
$$

Thus bounded-energy normalized states supported where the physical internal block size is $o(R)$ have scalar-extracted norm $1-o(1)$ and satisfy

$$
q_3(\Psi)\ge(1-o(1))q_s(\phi_0)-o(1).
$$

The conclusion is uniform over such states. It applies to localization sequences rather than only to prepared oscillator trial states.

## Intrinsic SU(3) slice

The fixed spectral direction in the supplied coordinate formula can be replaced by an intrinsic center direction. This gives a single rotation-compatible construction throughout a sufficiently small neighborhood of the scalar $2+1$ cone. The following construction was developed jointly with the delegated equivariant-projection calculation.

For a trace-zero Hermitian tuple $x$, define

$$
F_x(Q)=\sum_{i=1}^9\bigl(\operatorname{tr}(Qx_i)\bigr)^2
$$

on the compact manifold of rank-one orthogonal projectors $Q\in\mathbb{CP}^2$. At scalar blocks $x_i=a_i I_2\oplus(-2a_i)$, write $s\in[0,1]$ for the squared overlap of the range of $Q$ with the singleton. Then

$$
F_x(Q)=|a|^2(1-3s)^2.
$$

Its unique global maximum is the singleton projector, at $s=1$. In local coordinates $s=1-|w|^2+O(|w|^4)$, the expansion is

$$
F_x(Q)=4|a|^2-12|a|^2|w|^2+O(|w|^4).
$$

Thus the maximum is nondegenerate. On the compact scalar-center annulus, the implicit-function theorem and compactness away from the maximum give a unique smooth global maximizing projector for every sufficiently small perturbation of the scalar cone. Denote it by $Q(x)$ and put $P(x)=1-Q(x)$. The construction is gauge-covariant and spatial-rotation invariant because $F_x$ has exactly those properties.

After a local gauge choice identifying $P$ with the rank-two block and $Q$ with the singleton, set

$$
b_i=Px_iP+Qx_iQ,\qquad
z_i=Px_iQ+Qx_iP,
$$

and define the center difference

$$
c_i=\tfrac12\operatorname{tr}(Px_i)-\operatorname{tr}(Qx_i).
$$

Trace zero gives $c_i=-\tfrac32\operatorname{tr}(Qx_i)$. The stationarity equation for $F_x$ is therefore precisely

$$
\boxed{\sum_i c_i z_i=0.}
\tag{14}
$$

Conversely, near the scalar cone this stationary projector remains the unique global maximizer. Hence (14), with $c=c(b)$, defines a genuine local orbit slice with fast fiber $c^\perp\otimes\mathfrak n$. Unlike a fixed-$e$ spectral cutoff, this entire construction commutes with Spin(9).

### Differential and density

Put $e=c/|c|$ and choose a local orthonormal frame $L(c)$ for $c^\perp$. Write $z=L(c)u$. The fast-frame changes are orthogonal, so local frames define one intrinsic fast Hilbert bundle. Split the ambient differential into slow, transverse-fast, and longitudinal-fast components. In columns $(\delta b,\delta u,w)$, where $w\in\mathfrak n$ is an infinitesimal off-block gauge rotation, the derivative of the orbit–slice map has the block matrix

$$
\begin{pmatrix}
I&0&B\\
C_t&I&D\\
C_\ell&0&K
\end{pmatrix},
$$

where

$$
Bw=[w,z],\qquad Kw=[w,b_e],\qquad
Dw=\Pi_{e^\perp}[w,b],\qquad C_t,C_\ell=O(z).
$$

For the $2+1$ splitting, $[\mathfrak n,\mathfrak n]\subset\mathfrak k_0$, which is why $[w,z]$ appears in the slow row. The terms $C_t,C_\ell$ come from differentiating $L(c(b))u$. Taking the determinant gives the exact orbit Jacobian, up to the same fixed orbit-volume factor as in the supplied slice formula,

$$
j(b,z)=|\det_{\mathfrak n}(K-C_\ell B)|
       =|\det K|\,[1+O(|z|^2)].
\tag{15}
$$

All coefficient bounds and a fixed finite number of derivatives are uniform on a small compact conic chart. In particular $\partial_z\log j=O(z)$. The density is intrinsically Spin(9)-invariant.

### Charge estimate on the moving slice

Inverting the displayed differential and putting $z=t/\sqrt h$ gives the same leading slow operator $D_v^s(h,0)$ and the supplied frozen fast oscillator $E_v(b)$, now evaluated with the instantaneous direction $e=c/|c|$. The changes caused by differentiating the transverse frame and by $(K-C_\ell B)^{-1}-K^{-1}=O(z^2)$ have derivative types

$$
tp_t,\qquad h^{-1/2}t^2p_t,\qquad h^{-1}t^2p_b,
\tag{16}
$$

in addition to the supplied $h^{-1/2}tp_b$ term. Here the type notation allows uniformly bounded smooth coefficients in $(b,z)$, so higher powers of $z$ are included. The density conjugation adds bounded multipliers and fast terms of size $t/\sqrt h$. These follow directly from (15).

The raw estimate (1) still holds. Tangential derivatives of this slice are bounded combinations of ambient derivatives. For the fast moment estimate, the pointwise condition $z_e=0$ implies $[x_e,x_r]_{\mathfrak n}=[b_e,z_r]$ at each base point, and $\operatorname{ad}(b_e)|_{\mathfrak n}$ remains uniformly invertible.

On $|t|\le2M$, the two additional quadratic derivative types in (16) have norm at most $CM^2A/\sqrt h$. With $M=h^{1/6}$ this is absorbed into the right side of (3). Their cutoff commutators are likewise smaller than (4). The anticommutator identity (6) is unchanged: $E_v$ still has only fast Clifford generators, its base derivatives are linear in $(p_t,t)$, and all slow potential multipliers anticommute with it. Thus the concentration rate (7) holds on this intrinsic slice.

For scalar projection, transfer every fast derivative in (16) onto the Schwartz bra and its smooth coefficient. Their projected norms are bounded by $Cn$ and $Ch^{-1}\|p_b\psi\|$, respectively. Thus (10), and consequently (11)–(13), also hold on the intrinsic slice. This extension uses the exact Jacobian, including its fast dependence; it does not discard that dependence in the unitary pullback.

### Exact angular covariance

The intrinsic scalar fast ground line has a globally Spin(9)-equivariant normalized section $\chi_0(c,t)$. This is the same scalar-center line as in the supplied fast-line lemma: the Spin(8) stabilizer has no nontrivial character on the line, and the Gaussian transforms by the natural transverse-fiber isometry. Local orthogonal fast-frame changes preserve its normalization and are compatible with this section.

Use the square root of (15) in the unitary orbit–slice pullback. Both that pullback and the scalar extraction

$$
T_0\psi(b)=\int_{c(b)^\perp\otimes\mathfrak n}
\chi_0(c(b),t)^*\psi_{\mathrm{flat}}(b,t)\,dt
$$

then exactly intertwine the full and slow Spin(9) actions. In particular an original $\lambda$-isotypic state supported in an invariant small $2+1$ neighborhood extracts into the same $\lambda$-isotypic slow subspace. The use of local coordinate frames does not require partitioning the state into noninvariant angular sectors.

Thus the local lower comparison can preserve the angular sector exactly. A full SU(3) exterior threshold theorem still requires a global invariant localization across the $2+1$ and singleton regimes and a proof that every discarded region has vanishing norm or sufficiently large energy. The present result supplies the positive-energy projection estimate needed in the $2+1$ region. Its local inequalities require only $\delta\to0$; a cutoff imposing the internal size condition typically also needs $R\delta\to\infty$ so that its own physical derivative tends to zero.
