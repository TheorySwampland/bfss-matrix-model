# Frozen graph curvature and bosonic heat bound

This note addresses the bosonic part of [the sparse graph heat task](live-graph-heat-task18.md), after reading the complete entry and problem. It treats the specified retained graph reference, including its signed slow curvature and affine leakage source. No frozen canonical source is edited or re-audited. The result is a frozen transverse normal-fiber theorem; it does not identify this fiber with the physical Gauss quotient or control the remaining complete fermionic and slow-derivative terms.

The main new conclusion is a bosonic heat bound with the original diagonal zero-point sum and a scalar loss of order $N^2/r$ for fixed degree, slow row cap, and slow-edge gap ratio. There is no upper bound on fast gaps. The signed curvature is retained in the comparison Hessian, and its weighted trace cancellation is used in a second-order estimate.

## Setting

Fix the graph, a diagonal tuple $D$, and a Hermitian slow off-diagonal tuple $A$. Write $B=D+A$. Assume

$$
\omega_{ij}=|d_i-d_j|\ge r>0\quad\text{on fast roots},\qquad
|d_i-d_j|\le ar\quad\text{on slow edges},
$$

$$
s_i^A=\sum_{I,j}|(A_I)_{ij}|^2\le\sigma^2,\qquad
\Delta=\max_i\deg(i),\qquad
\mu=\max_{ij\,\mathrm{fast}}|\mathcal N(i)\cap\mathcal N(j)|.
$$

The optional slow-edge upper bound is used for the uniform curvature norm. It imposes no bound on the total diagonal spread or on any fast gap.

Let $\mathcal F_D^\perp$ be the real Hilbert space of Hermitian fast tuples satisfying $d_{ij}\cdot Y_{ij}=0$ on every fast root. It has dimension $n=16M$, where $M$ is the number of unordered fast roots. All norms are physical real Hilbert–Schmidt norms; spatial two-form norms sum over $I<J$, while color entries sum over ordered pairs. Thus each unordered fast root contributes sixteen real transverse coordinates.

Define

$$
\begin{aligned}
C_{\mathrm s}&=P_{\mathrm s}(-i[B,B]),&
L&=P_{\mathrm f}(-i[B,B])=P_{\mathrm f}(-i[A,A]),\\
\mathcal C_DY&=-i([D_I,Y_J]-[D_J,Y_I])_{I<J},&
\mathcal C_AY&=-i([A_I,Y_J]+[Y_I,A_J])_{I<J},\\
T&=\mathcal C_D+P_{\mathrm f}\mathcal C_A,&
Q(Y)&=P_{\mathrm s}(-i[Y,Y]).
\end{aligned}
$$

The bosonic potential under analysis is exactly

$$
V_{\mathrm r}(Y)=\frac N2\left(\|TY+L\|_{\wedge}^2+
\|C_{\mathrm s}+Q(Y)\|_{\wedge}^2\right).
\tag{1}
$$

This is the retained graph reference from the task. It is not an unqualified formula for the generic original potential $V(B+Y)$, which also has the previously treated slow mixed output and fast quadratic output. Those terms are absent from (1) only through the authorized coherent comparison defining this reference.

## Signed curvature

Define the real selfadjoint curvature operator by

$$
\langle Y,KY\rangle=2\langle C_{\mathrm s},Q(Y)\rangle_{\wedge}.
\tag{2}
$$

On the full real space of Hermitian spatial tuples its formula is

$$
(K_{\mathrm{full}}Y)_I=i\sum_J[C_{\mathrm s,IJ},Y_J],\qquad
K=P_{\mathrm f,\perp}K_{\mathrm{full}}P_{\mathrm f,\perp}.
\tag{3}
$$

Indeed, cyclicity of the color trace gives

$$
\sum_I\operatorname{Tr}\left(Y_I i\sum_J[C_{\mathrm s,IJ},Y_J]\right)
=-2i\sum_{I<J}\operatorname{Tr}C_{\mathrm s,IJ}[Y_I,Y_J],
$$

which is (2). Antisymmetry in $I,J$ and skew-adjointness of $i\operatorname{ad}_{C_{\mathrm s,IJ}}$ on the real Hermitian space make $K_{\mathrm{full}}$ selfadjoint.

Let $b_{ik}=|((A_I)_{ik})_I|$, $W=(b_{ik})$, and $G_{ik}=|(C_{\mathrm s})_{ik}|_{\wedge}$. The scalar matrices $W,G$ are nonnegative and symmetric. Entrywise,

$$
G\le arW+W^2,
\qquad \|W\|_{\mathrm{op}}\le\sqrt\Delta\,\sigma.
$$

The first bound follows from the slow-edge estimate for $d_{ik}\wedge a_{ik}$ and the length-two path estimate for $[A,A]$. For a complex antisymmetric spatial matrix, contraction has operator norm at most its two-form norm. Consequently, if $U_{ik}=|Y_{ik}|$, the spatial-vector entries of (3) are bounded by $(GU+UG)_{ik}$. Therefore

$$
\boxed{
\|K\|\le2\|G\|_{\mathrm{op}}
\le\kappa:=2\left(ar\sqrt\Delta\,\sigma+\Delta\sigma^2\right).
}
\tag{4}
$$

The same reasoning in Hilbert–Schmidt norm gives

$$
\|C_{\mathrm s}\|_{\wedge}
\le(ar+\sqrt\Delta\,\sigma)\|A\|_{\mathrm{phys}},
\qquad \|A\|_{\mathrm{phys}}^2\le N\sigma^2.
\tag{5}
$$

## Trace cancellation

Let $\Omega$ multiply all sixteen real transverse coordinates of fast root $ij$ by $\omega_{ij}$. For any real scalar function $f$ on these finitely many frequencies,

$$
\boxed{\operatorname{Tr}_{\mathbb R}f(\Omega)K=0.}
\tag{6}
$$

Choose a real orthonormal transverse spatial basis separately for each root, and tensor it with each of the two normalized real root colors. Each resulting physical basis vector has the form $Y_I=v_I t^a$ for one real spatial vector $v$ and one Hermitian color generator $t^a$. Its spatial commutators vanish: $[Y_I,Y_J]=v_Iv_J[t^a,t^a]=0$. Equation (2) therefore gives a zero diagonal matrix element of $K$ for every basis vector. The same basis diagonalizes $f(\Omega)$, proving (6).

This argument includes the actual root-dependent transverse projectors. It does not assert that each root block of $K$ vanishes. A diagonal color component of $C_{\mathrm s}$ can generate nonzero couplings between the real and imaginary coordinates of one transverse root; their trace is still zero.

There is also an exact full-space second-moment identity and a useful compression bound:

$$
\operatorname{Tr}_{\mathbb R}K_{\mathrm{full}}^2
=4N\|C_{\mathrm s}\|_{\wedge}^2,
\qquad
\operatorname{Tr}_{\mathbb R}K^2
\le4N\|C_{\mathrm s}\|_{\wedge}^2.
\tag{7}
$$

For a traceless Hermitian color matrix $C$, the real Hilbert–Schmidt square of $i\operatorname{ad}_C$ is $2N\operatorname{Tr}C^2$ in the problem's normalization. Summing the ordered spatial blocks in (3) gives the factor $4N$. Orthogonal compression cannot increase the Hilbert–Schmidt norm.

## Fast curl and gap

On $\mathcal F_D^\perp$, write

$$
\mathcal C_D=U\Omega,\qquad U^*U=I,\qquad
E=P_{\mathrm f}\mathcal C_A,\qquad T=U\Omega+E.
$$

The mixed commutator bound gives

$$
\|E\|\le b:=2\sqrt\Delta\,\sigma,
\qquad T^*T\ge g^2I,\qquad g=r-b,
\tag{8}
$$

provided $r>b$. There is no same-root color block of $E$: an off-diagonal $A$ cannot send a fast root back to itself in $[A,Y]$. Since $U$ preserves each output root,

$$
\operatorname{Tr}_{\mathbb R}(U^*E)=0.
\tag{9}
$$

The full curl map has the exact physical Hilbert–Schmidt square

$$
\|\mathcal C_A\|_{\mathrm{HS},\mathbb R}^2
=16N\|A\|_{\mathrm{phys}}^2,
\qquad
\|E\|_{\mathrm{HS},\mathbb R}^2\le16N\|A\|_{\mathrm{phys}}^2.
\tag{10}
$$

For each input spatial component $J$, its eight output spatial pairs contain $-i\operatorname{ad}_{A_I}$ for $I\ne J$. Each color block has squared norm $2N\operatorname{Tr}A_I^2$. Summing over $J$ proves the full-space equality; the fast-output and transverse-input projections give the inequality.

The signed quadratic Hessian of (1), before its positive quartic part, is

$$
H=T^*T+K.
\tag{11}
$$

Assume

$$
h:=\sqrt{(r-b)^2-\kappa}>0,\qquad
c:=\frac{h^2}{r^2}>0,
\qquad r>b.
\tag{12}
$$

Then $0<c\le1$ and

$$
\boxed{H\ge h^2I,\qquad H\ge c\Omega^2.}
\tag{13}
$$

To prove the weighted inequality, use $\|TY\|\ge\|\Omega Y\|-b\|Y\|\ge(1-b/r)\|\Omega Y\|$ and $K\ge-\kappa I\ge-(\kappa/r^2)\Omega^2$. Thus the transverse Hessian is uniformly positive for sufficiently large $r$ at fixed $\Delta,\sigma,a$, even though individual fast gaps have no upper bound.

## Zero-point comparison

The signed curvature is not discarded in the following estimate. Put

$$
F_1=U^*E,\qquad Q_2=E^*E+K,\qquad
\delta=H-\Omega^2=\Omega F_1+F_1^*\Omega+Q_2.
$$

Equations (6) and (9) imply

$$
\frac12\operatorname{Tr}\Omega^{-1}\delta
=\frac12\operatorname{Tr}\Omega^{-1}E^*E\ge0.
\tag{14}
$$

This retains the exact first-order trace cancellation after the transverse projection.

For completeness, the needed uniform second-order estimate follows directly from resolvents. Let $R_0(t)=(\Omega^2+t)^{-1}$ and $R_H(t)=(H+t)^{-1}$. The integral formula for the square root and the exact second resolvent expansion give

$$
\operatorname{Tr}\sqrt H
=\operatorname{Tr}\Omega+
\frac12\operatorname{Tr}\Omega^{-1}\delta-\mathcal R,
$$

$$
\mathcal R=\frac1\pi\int_0^\infty\sqrt t\,
\operatorname{Tr}(R_0\delta R_H\delta R_0)\,dt\ge0.
$$

From $H\ge c\Omega^2$ and $0<c\le1$, $R_H(t)\le c^{-1}R_0(t)$. Diagonalizing $\Omega$ and symmetrizing the two indices yields

$$
\boxed{
\mathcal R\le\frac1c\sum_{\alpha,\beta}
\frac{|\delta_{\alpha\beta}|^2}
{4\omega_\alpha\omega_\beta(\omega_\alpha+\omega_\beta)}.
}
\tag{15}
$$

The diagonal kernel is $1/(8\omega_\alpha^3)$. The symmetrization is essential: the unsymmetrized integral is $1/[2\omega_\alpha(\omega_\alpha+\omega_\beta)^2]$.

For the linear part, weighted Cauchy–Schwarz gives

$$
\sum_{\alpha,\beta}
\frac{|\omega_\alpha(F_1)_{\alpha\beta}
+\omega_\beta\overline{(F_1)_{\beta\alpha}}|^2}
{4\omega_\alpha\omega_\beta(\omega_\alpha+\omega_\beta)}
\le\frac12\operatorname{Tr}\Omega^{-1}F_1^*F_1.
$$

Split $\delta$ into this part and $Q_2$, using $|x+y|^2\le2|x|^2+2|y|^2$. This gives either of the explicit bounds

$$
\mathcal R\le\mathcal R_1:=
\frac n c\left(\frac{b^2}{r}+
\frac{(b^2+\kappa)^2}{4r^3}\right),
\tag{16}
$$

$$
\mathcal R\le\mathcal R_2:=
\frac1c\left[
\frac{16N\|A\|_{\mathrm{phys}}^2}{r}
+\frac{8Nb^2\|A\|_{\mathrm{phys}}^2}{r^3}
+\frac{2N\|C_{\mathrm s}\|_{\wedge}^2}{r^3}
\right].
\tag{17}
$$

For (17), use $\|F_1\|_{\mathrm{HS}}\le\|E\|_{\mathrm{HS}}$, equation (10), and

$$
\|Q_2\|_{\mathrm{HS}}^2
\le2b^2\|E\|_{\mathrm{HS}}^2+2\operatorname{Tr}K^2
\le32Nb^2\|A\|_{\mathrm{phys}}^2+8N\|C_{\mathrm s}\|_{\wedge}^2.
$$

Set $\mathcal R_*:=\min(\mathcal R_1,\mathcal R_2)$. Since each fast root contributes sixteen eigenvalues to $\Omega$,

$$
\boxed{
\frac12\operatorname{Tr}\sqrt H
\ge8\sum_{e\,\mathrm{fast}}\omega_e-\frac{\mathcal R_*}{2}.
}
\tag{18}
$$

For fixed $\Delta,\sigma,a$, both uniform cap substitutions in (16)–(17) are $O(N^2/r)$. For example,

$$
\mathcal R_2\le\frac{N^2\sigma^2}{c}
\left[\frac{16}{r}+
\frac{8b^2+2(ar+\sqrt\Delta\,\sigma)^2}{r^3}\right].
\tag{19}
$$

No largest fast frequency occurs. The actual eigenfrequencies of $\sqrt H$ may differ from $\omega_e$; equation (18) compares their sum, rather than asserting equality root by root.

## Affine source and heat bound

Let $V_{\mathrm s}=N\|C_{\mathrm s}\|_{\wedge}^2/2$. Expanding (1), retaining the signed term in $H$, and dropping only the nonnegative quartic norm $N\|Q(Y)\|_{\wedge}^2/2$ gives

$$
V_{\mathrm r}(Y)\ge V_{\mathrm s}+
\frac N2\left(\langle Y,HY\rangle+
2\langle T^*L,Y\rangle+\|L\|_{\wedge}^2\right).
$$

Since $H\ge T^*T-\kappa I$ and $T^*T\ge g^2I$, completing the actual affine square gives

$$
\|L\|_{\wedge}^2-
\langle T^*L,H^{-1}T^*L\rangle
\ge-\frac{\kappa}{g^2-\kappa}\|L\|_{\wedge}^2.
$$

Indeed, the nonzero eigenvalues of $T(T^*T-\kappa I)^{-1}T^*$ are $s^2/(s^2-\kappa)\le g^2/(g^2-\kappa)$. Thus define

$$
E_{\mathrm{aff}}:=\frac{N\kappa}{2(g^2-\kappa)}\|L\|_{\wedge}^2
\le\frac{N^2\mu\sigma^4\kappa}{2(g^2-\kappa)}.
\tag{20}
$$

This is $O(N^2/r)$ under the same fixed-parameter regime. The perpendicular leakage and every other component of $L$ are included in this completion; none is assigned an unjustified zero value.

Let $\mathcal O$ be any open subset of the frozen transverse fiber, including the entire fiber or the interior of a fast Gram cap. Define the Dirichlet bosonic operator by the Friedrichs form

$$
H_{\mathrm b,\mathcal O}
=-\frac1{2N}\Delta_{\mathcal F_D^\perp}+V_{\mathrm r}(Y).
$$

The preceding pointwise comparison and extension by zero from the Dirichlet form domain compare this operator with the whole-space translated oscillator of stiffness $H$. Its frequencies are the eigenvalues $\nu_\alpha$ of $\sqrt H$, all at least $h$. Consequently, for every $\beta>0$,

$$
\boxed{
\operatorname{Tr}e^{-\beta H_{\mathrm b,\mathcal O}}
\le
\frac{\exp\left\{-\beta\left[
V_{\mathrm s}+8\sum_{e\,\mathrm{fast}}\omega_e
-E_{\mathrm{aff}}-\mathcal R_*/2\right]\right\}}
{(1-e^{-\beta h})^n}.
}
\tag{21}
$$

The corresponding bottom-of-spectrum lower bound is the quantity in square brackets. More precisely, before replacing all occupation frequencies by $h$, the comparison uses $\prod_{\alpha=1}^n(1-e^{-\beta\nu_\alpha})^{-1}$ and zero-point sum $\sum_\alpha\nu_\alpha/2$. Translation of the oscillator center need not preserve $\mathcal O$: the whole-space comparison after zero extension is sufficient. No fast amplitude cap is required for (21), although a Dirichlet cap may be imposed. For no fast roots the fiber is zero-dimensional and the assertion reduces to its constant potential.

## Capped alternative check

There is a separate valid route that does not use the slow-edge upper bound, at the cost of reducing the coefficient of $V_{\mathrm s}$. On the actual matrix Gram cap $\sum_IY_I^2\le\tau^2I$,

$$
\|[Y,Y]\|_{\wedge}^2
\le2\operatorname{Tr}\left(\sum_IY_I^2\right)^2
\le2\tau^2\|Y\|_{\mathrm{phys}}^2.
$$

For $0<\varepsilon<1$, set $k_\tau^2=2(\varepsilon^{-1}-1)\tau^2$. Young's inequality gives exactly

$$
\|C_{\mathrm s}+Q(Y)\|_{\wedge}^2
\ge(1-\varepsilon)\|C_{\mathrm s}\|_{\wedge}^2
-k_\tau^2\|Y\|_{\mathrm{phys}}^2.
\tag{22}
$$

When $g^2>k_\tau^2$, the affine comparison Hessian $H_\tau=T^*T-k_\tau^2I$ has gap $g^2-k_\tau^2$, and its source allowance is

$$
E_{\mathrm{aff},\tau}
\le\frac{N^2\mu\sigma^4 k_\tau^2}{2(g^2-k_\tau^2)}.
\tag{23}
$$

The nuclear-norm dual inequality and (9) give $\operatorname{Tr}|T|\ge\operatorname{Tr}(U^*T)=\operatorname{Tr}\Omega$. Hence

$$
\frac12\operatorname{Tr}\sqrt{H_\tau}
\ge8\sum_{e\,\mathrm{fast}}\omega_e
-\frac{n k_\tau^2}{2(g+\sqrt{g^2-k_\tau^2})}.
\tag{24}
$$

Equations (22)–(24) give a second frozen bosonic Dirichlet heat bound on the cap, with $(1-\varepsilon)V_{\mathrm s}$ in place of $V_{\mathrm s}$. Its pointwise restriction and subsequent whole-space oscillator comparison are legitimate; they do not assert that a translation preserves the cap. The direct curvature theorem (21) instead retains the full slow potential and controls the signed quadratic term itself.

## Verification and scope

An independent checker read the complete source and verified all twenty-four numbered equations, including the curvature sign, the operator norm, the weighted trace cancellation, the coefficients $4N$ and $16N$, the square-root resolvent kernel, both remainder estimates, and both heat comparisons. Full physical-basis enumeration on a complex three-vertex example checked the curvature quadratic form and second moment. Numerical stress checks of the spectral lemma with frequency ratios up to $10^6$ agreed with the exact remainder and the uniform bound. A typographical comma inside the trace calculation after (3) was corrected; no substantive formula or scope correction was needed.

Equation (21) is a concrete same-dimensional frozen bosonic heat comparison for the surviving potential (1). It retains the $A$-dependent curl and accounts for the signed curvature and affine leakage. It does not include a fermionic trace, identify the complete Clifford reference with this oscillator, or discard the paired half-Yukawa and chain-rule fermionic term. Freezing $D,A$ suppresses the slow derivative connection only for this labeled intermediate calculation; applying the result to the actual model still requires retaining that connection, the full Gauss constraint, and a physical chart or localization. No global thermal conclusion follows from this bosonic normal-fiber theorem alone.

## Capped source check

The complete [capped bosonic source](live-graph-heat-boson18.md), equations (1)–(22), passes this independent check. Its theorem is valid without a slow-edge upper bound. The normal-space metric, sparse curl norm, nuclear trace inequality, Gram-cap Young inequality, affine completion, oscillator zero-point estimate, and Dirichlet heat comparison agree with the calculations above. The explicit cap scaling gives its stated normalized scalar constants $16L_0^2r^{-3/2}$ and $8\mu\sigma^4L_0^2r^{-5/2}$.

Its appended weighted kinetic comparison also passes. In that source's notation, $K=T^*T-k^2I$, $G=\sqrt K$, and $\gamma=1+b/r$. The relative upper bound $K\le\gamma^2\Omega^2$ gives $G\le\gamma\Omega$ and $\Omega^{-1}\le\gamma G^{-1}$. Hence the inverse-frequency kinetic form is at most $\gamma(\mathbf n_{K,c}+n/2)$ for the ordinary number operator of the same centered oscillator. Subtracting a coefficient $\lambda$ therefore yields the exact occupation coefficients $\nu_j-\lambda\gamma$ and scalar allowance $\lambda\gamma n/2$ stated there.

The condition $\lambda\gamma<\nu_*$ implies $\lambda<r$, so the penalized operator retains a positive elliptic kinetic form on the cap. Dirichlet zero extension and min–max comparison justify the displayed heat estimate without assuming that the cap is invariant under translation or oscillator diagonalization. The source distinguishes ordinary occupation from frequency-weighted occupation and explicitly limits the conclusion to the frozen transverse normal fiber. Its claimed $O(r^{-1/2})$ additional normalized allowance and its longitudinal/Gauss limitation are correct. No correction is needed to that source's formulas or scope.
