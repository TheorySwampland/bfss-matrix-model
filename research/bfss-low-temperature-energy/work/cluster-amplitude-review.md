# Cluster amplitude review

This note repairs the transverse quartic separation on a bounded transverse-amplitude region. The recovered internal quartic has its original coefficient. A direct estimate has error proportional to \(N^2M^2/r\); retaining the signed quadratic curvature improves it to \(N^2M^4/r^3\) when \(M/r\) stays sufficiently small. Here \(M\) bounds internal transverse operator norms and \(r\) is the minimum cross-block spectral gap of \(X_1\). The proof does not impose a cutoff on the cross matrices and reserves the complete fast Hamiltonian, so it does not discard the fermionic zero-point cancellation.

The complete [entry](../ENTRY.md) and [problem](../input/problem.md) were read. All statements use the exact spectral-block chart and fast Hamiltonian defined in [cluster trace upper](cluster-trace-upper.md). The algebraic comparison, both frequency-reservation bounds, and the internal-amplitude IMS constant were independently checked. The associated [finite matrix script](check-cluster-amplitude.py) passed. A gauge-invariant amplitude IMS partition has a rank-uniformly small cost, but the complementary large-amplitude region remains uncontrolled. In particular, these estimates do not prove a bound on the complete thermal trace. The separate [local trace theorem](cluster-local-trace.md) controls the specified bounded-internal-amplitude Dirichlet regions by an additional heat-trace argument.

## Quartic comparison

Let \(D=X_1\) have an ordered spectral-block decomposition whose cross gaps are at least \(r>0\). Write

\[
X_I=A_I+Z_I,\qquad 2\le I\le9,
\]

where \(A_I\) is block diagonal, including its relative scalar center, and \(Z_I\) is off block. Set

\[
\begin{aligned}
V_\perp(A,Z)&=\frac N2\sum_{2\le I<J\le9}
\|[A_I+Z_I,A_J+Z_J]\|_{\mathrm{HS}}^2,\\
V_{\mathrm{int}}(A)&=\frac N2\sum_{2\le I<J\le9}
\|[A_I,A_J]\|_{\mathrm{HS}}^2,\\
s(Z)&=\sum_{I=2}^9\|Z_I\|_{\mathrm{HS}}^2.
\end{aligned}
\tag{1}
\]

Let \(L_A\) be the real symmetric \(8\times8\) matrix with zero diagonal and entries

\[
(L_A)_{IJ}=\|[A_I,A_J]\|_{\mathrm{op}}\quad(I\ne J),
\qquad \lambda(A)=\lambda_{\max}(L_A)\ge0.
\tag{2}
\]

For any number and ranks of blocks,

\[
\boxed{\quad V_\perp(A,Z)\ge V_{\mathrm{int}}(A)-N\lambda(A)s(Z).\quad}
\tag{3}
\]

To prove this, let \(P_0\) be orthogonal projection to block-diagonal color matrices. The mixed commutators \([A_I,Z_J]\) are off block, so

\[
P_0[A_I+Z_I,A_J+Z_J]
=[A_I,A_J]+P_0[Z_I,Z_J].
\]

Contractivity of \(P_0\), expansion of the squared norm, and nonnegativity of the last square imply

\[
V_\perp\ge V_{\mathrm{int}}
+N\sum_{I<J}\operatorname{Re}\operatorname{Tr}
\bigl([A_I,A_J]^\dagger[Z_I,Z_J]\bigr).
\tag{4}
\]

For any matrix \(C\) and Hermitian \(U,V\), Schatten Hölder gives

\[
|\operatorname{Tr}(C^\dagger[U,V])|
\le2\|C\|_{\mathrm{op}}\|U\|_{\mathrm{HS}}\|V\|_{\mathrm{HS}}.
\tag{5}
\]

With \(z_I=\|Z_I\|_{\mathrm{HS}}\), the negative contribution in (4) is therefore bounded by \(Nz^TL_Az\le N\lambda(A)s\). This proves (3). Nothing in this argument requires \([Z_I,Z_J]\) itself to be block diagonal; the projection in (4) accounts for arbitrary multiblock cross terms.

If \(\|A_I\|_{\mathrm{op}}\le M\) for every transverse index, then

\[
\|[A_I,A_J]\|_{\mathrm{op}}\le2M^2,
\qquad \lambda(A)\le14M^2.
\tag{6}
\]

The second estimate follows from the maximal row sum. Relative scalar centers within each block commute with every \(A_I\), so they can be subtracted when checking (6) if a suitable bound on the resulting internal matrices is already available. Two IMS cutoffs are given below: one bounds the full transverse matrices, and the stronger construction bounds only their internal traceless blocks.

## Fast frequency reservation

For a uniform cap \(\lambda(A)\le\Lambda\), fix

\[
0<\sigma<\gamma,\qquad 2\Lambda<\sigma r^2.
\tag{7}
\]

Let \(p_c=\sum_{i<j}n_in_j\le N^2/2\) be the number of unordered cross color pairs. The complete fast Hamiltonian includes the bosonic kinetic and harmonic terms, the transverse scalar mass, and the Yukawa term linear in \(D\). Reserving the amount \(N\kappa^2s/2\) from it, with \(\kappa^2=2\Lambda/\sigma\), changes every cross frequency from \(\sqrt{\delta_{ab}^2+m^2}\) to \(\sqrt{\delta_{ab}^2+m^2-\kappa^2}\). Its fermionic minimum remains \(-8\sum_{a<b\ \mathrm{cross}}\delta_{ab}\). Consequently,

\[
\sigma H_{\mathrm{fast}}
\ge N\Lambda s
-\frac{16p_c\Lambda}
{r\bigl(1+\sqrt{1-2\Lambda/(\sigma r^2)}\bigr)}.
\tag{8}
\]

For completeness, one pair contributes at least

\[
8\sigma\left(\sqrt{\delta^2+m^2-\kappa^2}-\delta\right)
\ge-\frac{8\sigma\kappa^2}
{\delta+\sqrt{\delta^2-\kappa^2}}
\ge-\frac{16\Lambda}
{r\bigl(1+\sqrt{1-2\Lambda/(\sigma r^2)}\bigr)}.
\]

Thus the quantum ground energy is bounded after decreasing the bosonic frequency, rather than estimated by dropping the fermion energy. This is why the error decreases as \(1/r\).

Combining (3) with (8) proves the local quadratic-form comparison

\[
\boxed{
\begin{aligned}
\gamma H_{\mathrm{fast}}+V_\perp(A,Z)
\ge{}&(\gamma-\sigma)H_{\mathrm{fast}}+V_{\mathrm{int}}(A)\\
&-\frac{16p_c\Lambda}
{r\bigl(1+\sqrt{1-2\Lambda/(\sigma r^2)}\bigr)}.
\end{aligned}}
\tag{9}
\]

The error in (9) is at most \(8N^2\Lambda/r\). In particular, on \(\|A_I\|_{\mathrm{op}}\le M\), the sufficient condition and simplified error are

\[
28M^2<\sigma r^2,\qquad
\text{error}\le\frac{112N^2M^2}{r}.
\tag{10}
\]

The \(\Lambda=0\) case follows directly or by continuity. The estimates hold at every positive mass and also for the massless fast fiber. They are pointwise in the frozen slow coordinates \(D,A\), then integrate to quadratic-form inequalities. A uniform cap avoids differentiating \(\lambda(A)\); the proof needs no adiabatic approximation or slow-coordinate derivative estimate. Cross wave functions may be extended by zero from a Dirichlet domain before applying the oscillator inequality.

Combining (9) with the arbitrary-state Yukawa comparison in the source note, with \(\gamma=1-\varepsilon\), gives the following actual localized Hamiltonian estimate. If

\[
0<\sigma<1-\varepsilon,\qquad
r\ge\frac{16}{\varepsilon m^2},\qquad
2\Lambda<\sigma r^2,
\]

then, on a region where \(\lambda(A)\le\Lambda\),

\[
\begin{aligned}
H_{N,m}^{\mathrm{chart}}\ge{}&
T_D+T_A+V_{D,A}+V_{\mathrm{int}}+F_{\mathrm{int}}
+M_D+\frac12M_A
+(1-\varepsilon-\sigma)H_{\mathrm{fast}}\\
&-\frac{320(N^2-1)}{3\varepsilon r^2}
-\frac{16p_c\Lambda}
{r\bigl(1+\sqrt{1-2\Lambda/(\sigma r^2)}\bigr)}.
\end{aligned}
\tag{11}
\]

Here the nonnegative gauge-orbit form has been dropped, as in the source comparison. The complete internal transverse quartic is restored in (11). Its coefficient agrees with the kinetic and Yukawa coefficients of the internal BFSS Hamiltonian.

## Signed curvature

The first-order frequency loss in (8) can be avoided by retaining the sign of the quadratic cross term. Let \(\mathfrak p\) be the real space of off-block Hermitian matrices. Define the real self-adjoint operator \(K_A\) on \(\mathfrak p^8\) by

\[
(K_AZ)_I=\sum_{J=2}^9[[A_I,A_J],Z_J].
\tag{K1}
\]

For the real Hilbert–Schmidt inner product, \(\operatorname{ad}_{[A_I,A_J]}\) is skew adjoint. Interchanging \(I,J\) changes its sign, which makes \(K_A\) self-adjoint. Direct cyclicity of the trace shows that (4) is equivalently

\[
V_\perp\ge V_{\mathrm{int}}+\frac N2\langle Z,K_AZ\rangle,
\qquad \|K_A\|_{\mathrm{op}}\le2\lambda(A).
\tag{K2}
\]

The norm estimate follows from
\(\|[[A_I,A_J],Z_J]\|_{\mathrm{HS}}\le2(L_A)_{IJ}\|Z_J\|_{\mathrm{HS}}\).
Since \(L_A\) is symmetric with nonnegative entries, its operator norm is its Perron eigenvalue \(\lambda(A)\).

Freeze \(D,A\). Write \(\Omega\) for the positive frequency operator on the eight copies of \(\mathfrak p\); it acts identically in each transverse index and has eigenvalues \(\sqrt{\delta_{ab}^2+m^2}\). Crucially, \(K_A\) has zero diagonal in the transverse index, and therefore

\[
\operatorname{Tr}(\Omega^{-1}K_A)=0.
\tag{K3}
\]

For a uniform cap \(\lambda(A)\le\Lambda\) and \(2\Lambda<\sigma r^2\), put

\[
b=\frac{2\Lambda}{\sigma},\qquad a=r^2-b>0,
\qquad f(t)=\operatorname{Tr}\sqrt{\Omega^2+tK_A/\sigma}.
\]

The matrix under the square root is at least \((r^2-tb)1\). If \(B\) is Hermitian and \(G(t)\ge h1>0\), differentiation in an eigenbasis of \(G(t)\) gives

\[
\frac{d^2}{dt^2}\operatorname{Tr}\sqrt{G(t)}
=-\sum_{j,k}
\frac{|B_{jk}|^2}
{2\sqrt{g_j}\sqrt{g_k}(\sqrt{g_j}+\sqrt{g_k})}
\ge-\frac{\operatorname{Tr}B^2}{4h^{3/2}},
\quad G'(t)=B.
\tag{K4}
\]

The diagonal coefficient is understood by continuity. Equation (K3) says \(f'(0)=0\). Integrating (K4) twice with the floor \(h=r^2-tb\), and using

\[
\int_0^1\frac{1-t}{(r^2-tb)^{3/2}}\,dt
=\frac{2}{r(r+\sqrt{r^2-b})^2},
\]

gives

\[
f(1)-f(0)
\ge-\frac{\operatorname{Tr}K_A^2}
{2\sigma^2r(r+\sqrt a)^2}.
\tag{K5}
\]

The reserved oscillator \(\sigma H_{\mathrm{fast}}+(N/2)\langle Z,K_AZ\rangle\) has bosonic frequency matrix \(\sqrt{\Omega^2+K_A/\sigma}\), while its fermion operator is unchanged. Its original ground energy is nonnegative. Its change in bosonic ground energy is \(\sigma(f(1)-f(0))/2\). Consequently,

\[
\boxed{
\gamma H_{\mathrm{fast}}+V_\perp
\ge(\gamma-\sigma)H_{\mathrm{fast}}+V_{\mathrm{int}}
-\frac{\operatorname{Tr}K_A^2}
{4\sigma r(r+\sqrt{r^2-2\Lambda/\sigma})^2}.
}
\tag{K6}
\]

A weaker but simpler derivation replaces the varying floor by \(a\), giving error \(\operatorname{Tr}K_A^2/(16\sigma a^{3/2})\). Both estimates retain the complete internal quartic and a positive fraction of the complete fast Hamiltonian.

There is an exact color trace identity. Let \(V_{\mathrm{int},i}\) denote the contribution of block \(i\), still with the ambient coefficient \(N/2\). Since every internal commutator has zero trace within its block,

\[
\operatorname{Tr}_{\mathfrak p^8}K_A^2
=8\sum_i\left(1-\frac{n_i}{N}\right)V_{\mathrm{int},i}
\le8V_{\mathrm{int}}.
\tag{K7}
\]

Indeed, for a block-diagonal anti-Hermitian commutator \(C=\bigoplus_i C_i\), the real squared Hilbert–Schmidt norm of \(\operatorname{ad}_C\) on the cross color space is

\[
\|\operatorname{ad}_C|_{\mathfrak p}\|_{\mathrm{HS}}^2
=2\sum_i(N-n_i)\|C_i\|_{\mathrm{HS}}^2.
\]

On an \(i,j\) rectangular block this follows by tracing \(Z\mapsto C_iZ-ZC_j\); the cross trace vanishes because \(\operatorname{Tr}C_i=\operatorname{Tr}C_j=0\), and the real trace is twice the complex trace. Summing over both transverse orders \(I,J\) proves (K7).

If the internal traceless blocks satisfy \(\|A_{i,I}\|_{\mathrm{op}}\le M\), then \(V_{\mathrm{int}}\le56N^2M^4\). Thus (K6) yields the explicit additive error bound

\[
\boxed{\quad
\text{error}\le
\frac{112N^2M^4}
{\sigma r\bigl(r+\sqrt{r^2-28M^2/\sigma}\bigr)^2},
\qquad 28M^2<\sigma r^2.
\quad}
\tag{K8}
\]

For fixed \(M,\sigma\) and large \(r\), its leading upper scale is \(28N^2M^4/(\sigma r^3)\). The signed-curvature proof and real-color normalization were checked independently by two collaborators. The estimate can replace the last error in (11), without changing any internal Hamiltonian coefficient.

## Amplitude localization

Define on the original full matrix space

\[
\mathcal A(X)=\max_{2\le I\le9}\|X_I\|_{\mathrm{op}}.
\tag{12}
\]

This is gauge invariant and globally \(1\)-Lipschitz in the product Hilbert–Schmidt metric. Indeed,

\[
|\mathcal A(X)-\mathcal A(Y)|
\le\max_I\|X_I-Y_I\|_{\mathrm{op}}
\le\left(\sum_{I=2}^9\|X_I-Y_I\|_{\mathrm{HS}}^2\right)^{1/2}.
\]

It is independent of \(X_1\), so no derivative of a spectral projector appears. The pinching map is contractive in operator norm, and therefore \(\|A_I\|_{\mathrm{op}}\le\mathcal A(X)\) in every spectral-block chart.

Let \(\theta\) be smooth, zero on \([0,1]\), equal to \(\pi/2\) on \([2,\infty)\), and satisfy \(\|\theta'\|_\infty=C_\theta\). For \(M>0\) put

\[
\eta_{<}(X)=\cos\theta(\mathcal A(X)/M),\qquad
\eta_{>}(X)=\sin\theta(\mathcal A(X)/M).
\tag{13}
\]

They preserve the singlet Hilbert space, \(\eta_<^2+\eta_>^2=1\), and almost everywhere

\[
|\nabla\eta_<|^2+|\nabla\eta_>|^2
\le\frac{C_\theta^2}{M^2}.
\]

Hence the exact IMS error is at most

\[
\frac{C_\theta^2}{2NM^2}\|\Psi\|^2.
\tag{14}
\]

On the support of \(\eta_<\), \(\mathcal A\le2M\), so (9) applies with \(\Lambda=56M^2\) whenever \(112M^2<\sigma r^2\). If an open Dirichlet enlargement is needed, use \(\mathcal A<3M\); then the cap is \(\Lambda=126M^2\) and the sufficient condition is \(252M^2<\sigma r^2\).

The amplitude partition may be multiplied into the spectral-gap partition from the source note. Since both partition vectors have unit squared norm, the summed squared gradient is the sum of their separate squared gradients. The combined IMS energy error is thus bounded by

\[
\frac{C_{\mathrm{gap}}^2}{R^2}
+\frac{C_\theta^2}{2NM^2}.
\tag{15}
\]

There are \(2^N\) combined labels, so their contribution to normalized pressure is at most \(N\log2/N^2\). The amplitude IMS contribution itself is at most \(\beta C_\theta^2/(2N^3M^2)\). Both vanish in the first, rank limit at fixed positive parameters. This establishes a controlled localization procedure, but not a useful estimate for every resulting channel.

## Internal amplitude localization

A stronger cutoff leaves all relative scalar centers unbounded. For each block projector \(P_i(D)\), let

\[
\widehat A_{i,I}=P_iX_IP_i
-\frac{\operatorname{Tr}(P_iX_I)}{n_i}P_i,
\qquad
\mathcal A_{\mathrm{int}}(D,X)
=\max_{i,\,2\le I\le9}\|\widehat A_{i,I}\|_{\mathrm{op}}.
\tag{I1}
\]

The maximum is zero when every block has rank one. On a chart with cross gap at least \(r\), this function is gauge invariant, locally Lipschitz, and satisfies almost everywhere

\[
|\nabla\mathcal A_{\mathrm{int}}|^2
\le1+\frac{4s(Z)}{r^2}.
\tag{I2}
\]

The maximum in (I1) may also include the longitudinal internal matrix \(I=1\), without changing (I2). In the transported frame its variation is \(\delta\widehat D=\Pi_{\mathrm{int}}\delta D\): the frame commutator \([D,K]\) is off block, and a change of basis within a block does not change its operator norm. Hence each longitudinal internal operator norm has gradient at most one. Taking its maximum with the transverse norms preserves the bound (I2). This variant controls all nine internal matrices while leaving relative centers unbounded.

To verify the longitudinal derivative, move to a local frame transporting only the separated spectral subspaces. For a variation \(\delta D\), its off-block anti-Hermitian frame generator \(K\) solves the cross Sylvester equation. In a diagonal basis of \(D\), its entries are the corresponding entries of \(\delta D\) divided by cross gaps, so

\[
\|K\|_{\mathrm{HS}}\le r^{-1}\|\delta D\|_{\mathrm{HS}}.
\]

Denote by \(\Pi_{\mathrm{int}}\) the orthogonal Hilbert–Schmidt projection to block-diagonal matrices that are traceless in each block. In the transported frame, the internal transverse variation has the form

\[
\delta\widehat A_I
=\Pi_{\mathrm{int}}\delta X_I
+\Pi_{\mathrm{int}}[Z_I,K],
\tag{I3}
\]

up to an immaterial overall sign of \(K\). The block-diagonal part \(A_I\), including every relative center, has \([A_I,K]\) off block, and therefore contributes nothing to (I3). Any change of basis within a block conjugates \(\widehat A_{i,I}\) and leaves its operator norm unchanged. Since \(\Pi_{\mathrm{int}}\) is contractive and
\(\|[Z_I,K]\|_{\mathrm{HS}}\le2\|Z_I\|_{\mathrm{op}}\|K\|_{\mathrm{HS}}\), the longitudinal Lipschitz constant is at most \(2\sqrt{s}/r\). The transverse Lipschitz constant is at most one. Combining the two orthogonal sets of coordinates gives (I2). The same bound applies at differentiability points of the maximum; degeneracies are handled by local Lipschitz regularity and almost-everywhere differentiation. No separation of eigenvalues within a block is required.

Use (13) with \(\mathcal A_{\mathrm{int}}\) in place of \(\mathcal A\). The resulting IMS error multiplier obeys

\[
W_{\mathrm{IMS}}
\le\frac{C_\theta^2}{2NM^2}
+\frac{2C_\theta^2}{NM^2r^2}s(Z).
\tag{I4}
\]

The unbounded term in (I4) can be absorbed by a small fast fraction. Fix \(\alpha>0\) such that

\[
\kappa^2=\frac{4C_\theta^2}{\alpha N^2M^2r^2}<r^2.
\]

Applying the scalar frequency reservation (8), before substituting its special value of \(\kappa\), gives

\[
\boxed{\quad
W_{\mathrm{IMS}}
\le\alpha H_{\mathrm{fast}}
+\frac{C_\theta^2}{2NM^2}
+\frac{16C_\theta^2}{M^2r^3}.
\quad}
\tag{I5}
\]

The last term uses \(p_c\le N^2/2\) and the denominator \(1+\sqrt{1-\kappa^2/r^2}\ge1\). This is a quadratic-form bound at frozen slow coordinates and hence after integration. In spectral-block coordinates the cutoff depends on the slow internal matrices and is independent of \(Z\), so it commutes with \(H_{\mathrm{fast}}\). As a result, a reserved fast fraction can pay for the IMS multiplier in the sum of localized forms, while the scalar cost in (I5), divided by \(N^2\), vanishes in the rank limit. An additional fraction must still remain for (9) or (K6) and for the connecting Yukawa estimate.

On the low internal-amplitude branch, \(\mathcal A_{\mathrm{int}}\le2M\), all relative centers and all cross coordinates remain arbitrary. The quartic comparison applies with \(\Lambda=56M^2\); use \(126M^2\) on the enlarged Dirichlet region \(\mathcal A_{\mathrm{int}}<3M\). This improves the localization geometry but does not resolve the high internal-amplitude channel.

## Complement and coefficient loss

The large-amplitude channel \(\eta_>\Psi\), supported on \(\mathcal A\ge M\), is part of the original full trace. It cannot be omitted from an upper trace bound. The counterexample in [the source quartic obstruction](cluster-trace-upper.md#quartic-obstruction) also shows why (9) needs its amplitude or commutator cap: scaling the two commuting full transverse matrices by \(L\) gives \(V_\perp=0\) but \(V_{\mathrm{int}}\) of order \(L^4\), while the fixed-gap fast quadratic potential grows only as \(r^2L^2\). No constant multiple of that quadratic potential, plus a fixed error, recovers the complete internal quartic for all amplitudes.

A cutoff on the cross amplitude alone gives a different, weaker comparison. If \(\|Z_I\|_{\mathrm{op}}\le a\), then

\[
\sum_{I<J}\|P_0[Z_I,Z_J]\|_{\mathrm{HS}}^2
\le14a^2s.
\tag{16}
\]

Indeed, each commutator norm is at most \(2a\min(\|Z_I\|_{\mathrm{HS}},\|Z_J\|_{\mathrm{HS}})\); squaring and summing proves (16). Young's inequality then gives, for \(0<\eta<1\),

\[
V_\perp(A,Z)
\ge(1-\eta)V_{\mathrm{int}}(A)
-7Na^2(\eta^{-1}-1)s.
\tag{17}
\]

This again permits a fast frequency reservation, but it decreases the internal quartic coefficient while leaving its Yukawa term unchanged. Such an operator is not the original internal BFSS Hamiltonian and its supersymmetric oscillator cancellation cannot be assumed. Equations (3)–(11) avoid this coefficient loss on their stated amplitude region.

The unresolved task is to control the large-amplitude channels, perhaps by a further decomposition that changes the cluster direction or by an estimate retaining the complete coupled quartic. Neither a rank-uniform trace bound for those channels nor a block-product trace bound for (11) has been proved here. No full-sequence thermal limit, finite thermal mass-removal limit, or low-temperature exponent follows from the local result alone.

## Finite verification

The companion script runs from the repository root with

```sh
uv run research/bfss-low-temperature-energy/work/check-cluster-amplitude.py
```

It constructs explicit real orthonormal bases of off-block Hermitian matrices for ranks \((1,2,3)\), \((2,2,2)\), and \((1,1,2,2)\). The resulting real curvature matrices have dimensions \(176\), \(192\), and \(208\). It checks the direct quartic expansion, both operator-norm bounds, the real color trace identity, the vanishing first frequency derivative, and the actual matrix-square-root energy shift at masses zero and \(0.7\). The frequency and curvature matrices are verified not to commute, so these tests include the noncommuting Hessian case. All assertions passed; the largest relative error in (K7) was \(5.3\times10^{-16}\).

The script also differentiates the internal transverse amplitude through moving spectral projectors in all \(315\) physical traceless coordinate directions for a six-dimensional color example. Relative scalar centers have scale \(50\), while the internal and cross matrices remain of order one. Finite differences agree with the transported-frame derivative to \(1.15\times10^{-10}\), and the squared gradient is approximately \(0.669972\), below the bound \(1.441128\) from (I2). Gauge invariance is checked after an independent unitary conjugation. These finite tests check algebra, normalization, and projector differentiation; they do not test the complementary thermal trace, the rank limit, or the target low-temperature law.
