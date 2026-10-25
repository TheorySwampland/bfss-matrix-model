# A multiplication formula for the physical resonant source

Batch-93 update: the [bounded spin-source theorem](point-bounded-spin-source.md) evaluates the whole-atom constants and proves exact proportionality of the cubic and fermion resonant responses. The full source consequently has an $O(N^2)$ norm bound without any upper position or weighted potential moment. The mixed multiplication identity below remains valid, but its cubic-moment budget is no longer required for that upper estimate. Near-energy decay and exterior capture remain open.

## Result and scope

The actual physical resonant Ward source can be obtained from a multiplication operator on the point multiplet. Its coefficients are a bounded physical fermion bilinear and the bosonic cubic tensor $\tau_{ijk}=\langle[X_i,X_j],X_k\rangle$. There is no angular derivative in this input. The total-rotation contribution is removed by the whole physical energy-atom complement, without assuming that the point multiplet is a Spin(9) singlet.

The complete sixteen-charge projection remains in the formula. The surviving multiplication operator has no asserted positive sign, and neither its projected norm nor its exterior mass is proved small. This gives an explicit physical response in place of the unresolved resonant quadratic-position measure from [the Gram/capture theorem](point-source-gram-capture.md#remaining-response-and-provenance). It does not resolve the original existence question. The new conclusions await independent review.

Let $H=H_N$ and let the normalized primitive point multiplet satisfy

$$
H\Psi=q^2\Psi,\qquad
Q_\alpha\Psi=q\Psi\Gamma_\alpha,\qquad
\{\Gamma_\alpha,\Gamma_\beta\}=2\delta_{\alpha\beta}I,
\qquad \|\Psi\|_{\rm col}=1.
\tag{1}
$$

Write $E=q^2>0$, $P_E=\mathbf1_{\{E\}}(H)$, $P_+=\mathbf1_{(0,\infty)}(H)$ and $s=\sqrt H$. The projection $P_E$ includes the entire physical eigenspace. On column space, $\mathsf R_\alpha V=V\Gamma_\alpha$ and

$$
\mathscr P=P_+\prod_{\alpha=1}^{16}
\frac{I+Q_\alpha H^{-1/2}\mathsf R_\alpha}{2}
\tag{2}
$$

is the original physical simultaneous resonant projection. The normalized charges in (2) are their bounded extensions on $P_+$.

Use the real symmetric spatial gamma matrices and real color bracket from [the accepted mixed-anticommutator calculation](radial-clifford-trial.md#mixed-anticommutator). For an increasing spatial multi-index $I$ of length two or three, define

$$
\begin{gathered}
F_I=\sum_{A=1}^{N^2-1}(\theta^A)^t\gamma^I\theta^A,
\qquad S_I=\frac i4F_I,
\qquad
R_I=\frac i8\sum_{\alpha,\beta=1}^{16}
(\gamma^I)_{\alpha\beta}\Gamma_\alpha\Gamma_\beta,\\
\tau_{ijk}=\langle[X_i,X_j],X_k\rangle,
\qquad i<j<k.
\end{gathered}
\tag{3}
$$

The physical fermions satisfy $\{\theta_\alpha^A,\theta_\beta^B\}=\delta^{AB}\delta_{\alpha\beta}$. The matrices $R_I$ act on the point-multiplet column index; they are distinct from the physical fermions and from the spatial gamma matrices. Both $S_I$ and $R_I$ are Hermitian.

Define the following self-adjoint multiplication operator on column space:

$$
\boxed{
\mathcal V U
=-\frac3{40}\sum_{|I|=2}S_IUR_I
+\frac1{40}\sum_{|I|=3}S_IUR_I
+\frac1{10}\sum_{|I|=3}\tau_IUR_I.
}
\tag{4}
$$

Its constant fermion part is bounded, and its last part is cubic in position. The exact source formula is

$$
\boxed{
\begin{aligned}
\mathscr P(I-P_E)\mathcal V\Psi
&=(s-q)^2\mathscr P f\Psi,
\qquad f=r^2/2,\\
W&=\frac{s+q}{3}\mathscr P(I-P_E)\mathcal V\Psi,\\
X_{q,\delta}:=q^{-1}\chi_\delta(H/q^2)W
&=\frac{s+q}{3q}\chi_\delta(H/q^2)
\mathscr P(I-P_E)\mathcal V\Psi.
\end{aligned}
}
\tag{5}
$$

Here $W$ is precisely the physical Ward source of [the quadratic Ward theorem](point-quadratic-ward-resonance.md#physical-joint-polarization), and $\chi_\delta(t)=\chi((t-1)/\delta)$ with $0\le\chi\le1$, supported in $(-2,2)$. For $0<\delta\le1/4$, (5) gives the explicit bound

$$
\boxed{
\|X_{q,\delta}\|
\le\frac{1+\sqrt{1+2\delta}}3
\left[
\frac{96}{5}(N^2-1)
+\frac{\sqrt{56}}5\|r\sqrt{V_B}\Psi\|
\right].
}
\tag{6}
$$

The potential convention in (6) is $V_B=\tfrac12\sum_{i<j}\|[X_i,X_j]\|^2$. This is an actual point-source estimate with a specified weighted potential moment, not a bound with an unspecified rank constant. No useful uniform upper bound for that moment is proved here. In particular, (6) alone does not give source decay in the mass window.

## Exact pair descendant

Put $C_\alpha=c_\alpha(X)$, the unnormalized physical coordinate Clifford multiplier. The accepted identities are

$$
[Q_\alpha,f]=-iC_\alpha,
\qquad
\{Q_\alpha,C_\alpha\}=A,
\qquad
A=X\cdot p-i\,9(N^2-1)/2.
\tag{7}
$$

For distinct charge labels, let $M_{\alpha\beta}=\{Q_\alpha,C_\beta\}$. This mixed anticommutator is distinct from the quadratic charge multiplier $M_\alpha$. The charge algebra and (7) give $M_{\alpha\beta}=-M_{\beta\alpha}$.

On the actual point column, direct substitution of $C_\beta\Psi=i(Q_\beta f\Psi-qf\Psi\Gamma_\beta)$ gives

$$
\boxed{
M_{\alpha\beta}\Psi\Gamma_\beta\Gamma_\alpha
=i(Q_\alpha\mathsf R_\alpha-q)
(Q_\beta\mathsf R_\beta-q)f\Psi,
\qquad\alpha\ne\beta.
}
\tag{8}
$$

The two left/right charge operators in the last line commute. On positive energy this follows from the mutually commuting involutions $K_\alpha=Q_\alpha H^{-1/2}\mathsf R_\alpha$; the zero-energy block is separate. Applying the full projection (2) therefore yields

$$
\mathscr P\left[
-\frac i{120}\sum_{\alpha<\beta}
M_{\alpha\beta}\Psi\Gamma_\beta\Gamma_\alpha
\right]
=(s-q)^2\mathscr P f\Psi.
\tag{9}
$$

This uses all sixteen signs through $\mathscr P$. It does not replace that projection by an average over charge pairs.

For clarity, the other physical polarizations are also explicit. Let $\Pi_j$ select the positive-energy joint sectors with exactly $j$ negative $K_\alpha$, $0\le j\le16$, and write $m_j=1-j/8$. If the bracketed pair column in (9) is denoted by $Y_2$, then

$$
\boxed{
\begin{aligned}
\Pi_jY_2&=p_j(s,q)\Pi_jf\Psi,\\
p_j(s,q)&=q^2-2sqm_j
+\frac{16m_j^2-1}{15}s^2\\
&=(s-q)^2+\frac{qs}{4}j
-\frac{s^2}{60}j(16-j).
\end{aligned}
}
\tag{10}
$$

Indeed, average the products $(sk_\alpha-q)(sk_\beta-q)$ over the 120 unordered pairs. Equation (10) follows from $\sum k_\alpha=16-2j$ and $k_\alpha^2=1$. At the whole physical energy atom,

$$
p_j(q,q)=\frac{q^2}{60}j(j-1),
\qquad
P_0Y_2=q^2P_0f\Psi,
\qquad P_0=I-P_+.
\tag{11}
$$

Thus the pair column can retain nonresonant responses at $E$, and it has a separate zero-energy response. Only its $j=0$ component is used in (9). No polarization is assigned to the zero-energy atom.

## Removing the conserved rotation

The accepted mixed anticommutator is an exact local BFSS identity before a rotation or gauge restriction:

$$
\begin{aligned}
M_{\alpha\beta}={}&
\sum_{i<j}(\gamma^{ij})_{\alpha\beta}
\left(J_{ij}-\frac{9i}{16}F_{ij}\right)\\
&+\sum_{i<j<k}(\gamma^{ijk})_{\alpha\beta}
\left(3\tau_{ijk}+\frac{3i}{16}F_{ijk}\right),
\qquad\alpha\ne\beta,\\
J_{ij}={}&X_j\cdot p_i-X_i\cdot p_j+\frac i4F_{ij}.
\end{aligned}
\tag{12}
$$

The rotation convention is fixed by the last line. The color bracket is $[X,Y]=(XY-YX)/i$ and its Euclidean inner product is $\operatorname{Tr}(XY)$. Its invariance makes $\tau$ fully alternating.

For either spatial gamma rank, skew symmetry gives

$$
\sum_{\alpha<\beta}
(\gamma^I)_{\alpha\beta}\Gamma_\beta\Gamma_\alpha
=4iR_I.
\tag{13}
$$

Inserting (12) into the actual pair column therefore proves

$$
\boxed{
Y_2=\frac1{30}\sum_{i<j}J_{ij}\Psi R_{ij}
+\mathcal V\Psi.
}
\tag{14}
$$

The primitive Schwartz theorem supplies every polynomial differential product used here. In particular, $J_{ij}\Psi\in D(H)$ and the exact rotation symmetry gives

$$
(H-E)J_{ij}\Psi=0,
\qquad
(I-P_E)J_{ij}\Psi=0.
\tag{15}
$$

This argument does not require $J_{ij}\Psi=0$ or require the selected finite charge multiplet to be rotation invariant. It needs the whole energy atom in (15), rather than the projection onto the chosen columns alone.

Both $P_E$ and $\mathscr P$ commute with the physical energy calculus. Removing the whole atom from (9), and then using (14)--(15), proves the first line of (5). The remaining two lines follow from the accepted factorization $W=(s+q)(s-q)^2\mathscr P f\Psi/3$.

The atom complement in (5) must not be omitted from the new multiplication input. In fact its exact atomic part obeys

$$
P_E\mathscr P\mathcal V\Psi
=-\frac1{30}P_E\mathscr P
\sum_{i<j}J_{ij}\Psi R_{ij}.
\tag{16}
$$

Neither side is separately asserted to vanish. The original Ward source has a zero whole-atom component because these contributions cancel there.

## Explicit multiplication budget

For $|I|=2$ or $3$, $\gamma^I$ is a real skew orthogonal matrix with square $-I$. A real orthogonal change of the sixteen spinor coordinates splits it into eight two-dimensional skew blocks. The CAR normalization then gives, for each color, $\|i(\theta^A)^t\gamma^I\theta^A\|=8$. The same argument for $\{\Gamma_\alpha,\Gamma_\beta\}=2\delta_{\alpha\beta}$ gives

$$
\|S_I\|\le2d,
\qquad \|R_I\|=2,
\qquad d=N^2-1.
\tag{17}
$$

These estimates hold on the full physical fermion module and on every finite charge-multiplet representation. No average over physical fermion states is used. There are 36 two-indices and 84 three-indices. Consequently the first two terms of (4), denoted by $\mathcal V_F$, satisfy

$$
\|\mathcal V_F\|
\le\frac3{40}(36)(2d)(2)
+\frac1{40}(84)(2d)(2)
=\frac{96}{5}d.
\tag{18}
$$

For the cubic term, Cauchy--Schwarz and the alternating tensor convention yield

$$
\begin{aligned}
3\sum_{i<j<k}\tau_{ijk}^2
&=\sum_{i<j,k}\langle[X_i,X_j],X_k\rangle^2\\
&\le r^2\sum_{i<j}\|[X_i,X_j]\|^2
=2r^2V_B.
\end{aligned}
\tag{19}
$$

The normalization $V_B=\tfrac12\sum_{i<j}\|[X_i,X_j]\|^2$ is the one in [the physical coefficient convention](radial-spinor-energy.md#coefficient-convention). Equations (17)--(19) imply the pointwise column-operator bound

$$
\|\mathcal V_\tau(X)\|
\le\frac{\sqrt{84}}5
\left(\sum_{i<j<k}\tau_{ijk}^2\right)^{1/2}
\le\frac{\sqrt{56}}5\,r\sqrt{V_B(X)}.
\tag{20}
$$

Primitive regularity makes the right side applied to $\Psi$ square integrable. Since the scalar prefactor in the last line of (5) is at most $(1+\sqrt{1+2\delta})/3$ on its support, (18) and (20) prove (6).

The reduction keeps the actual covariance between the bounded fermion term and the cubic term. Bounding their norms separately is only an upper estimate; no cancellation or positive source fraction follows. The cubic multiplier changes sign under $X\mapsto-X$, and the right matrices $R_I$ have both positive and negative eigenvalues. The displayed operator has no sign supplied by its formula.

## Complete sixteen-charge expansion

The finite projection can also be expanded without normalized-charge derivatives of the unbounded coordinate multiplier. This records precisely why the pair identity above is compatible with all sixteen factors and why it does not itself select the resonant sector.

For a homogeneous physical operator $O$, define its graded descendant by $\delta_\alpha O=Q_\alpha O-(-1)^{|O|}OQ_\alpha$. For an increasing charge subset $B=\{b_1<\cdots<b_k\}$, put $\Gamma_B=\Gamma_{b_1}\cdots\Gamma_{b_k}$ and

$$
D_k=\sum_{|B|=k}
(\delta_{b_1}\cdots\delta_{b_k}f)\Psi\Gamma_B^*,
\qquad D_0=f\Psi.
\tag{21}
$$

Let $A_\alpha=Q_\alpha\mathsf R_\alpha$. Moving the point charge through each distinct-label graded product proves

$$
D_k=e_k(A_1-q,\ldots,A_{16}-q)f\Psi,
\qquad D_2=120Y_2,
\tag{22}
$$

where $e_k$ is the elementary symmetric polynomial in these commuting operators. There are no discarded higher descendants: their polynomial coefficients and derivatives act on actual Schwartz vectors.

On any positive physical energy interval bounded away from zero, expand $\prod_\alpha(s+A_\alpha)=\prod_\alpha[(s+q)+(A_\alpha-q)]$. Equations (2) and (22) give the exact finite formula

$$
\boxed{
\mathscr P f\Psi
=\frac1{2^{16}s^{16}}
\sum_{k=0}^{16}(s+q)^{16-k}D_k.
}
\tag{23}
$$

An outer energy projection onto that interval is understood on both sides. In particular (23) is legitimate on the entire support of the source filter in (5). Its individual inverse-power terms are not asserted to extend across zero; the original bounded product (2) defines the full positive-energy projection.

Every charge polarization is retained explicitly in (22). On the $j$-negative sector its coefficient is

$$
\Pi_jD_k
=\sum_{h=0}^k
\binom jh\binom{16-j}{k-h}
(-s-q)^h(s-q)^{k-h}\Pi_jf\Psi.
\tag{24}
$$

At $s=q$ this is $(-2q)^k\binom jk\Pi_jf\Psi$; at the separate zero atom it is $(-q)^k\binom{16}kP_0f\Psi$. Thus no truncation at $k=2$ follows from the quadratic degree of $f$. The useful physical input is the explicit mixed anticommutator (12), followed by whole-atom removal, rather than a claim that only two charge factors are needed.

## Remaining physical measure

Let $\mu_{\rm res}$ be the spectral measure of $\mathscr P f\Psi$ and let $\nu_{\mathcal V}$ be the spectral measure of $\mathscr P(I-P_E)\mathcal V\Psi$. The first line of (5) gives the exact measure relation

$$
\boxed{
d\nu_{\mathcal V}(\lambda)
=(\sqrt\lambda-q)^4\,d\mu_{\rm res}(\lambda),
\qquad\lambda>0,
}
\tag{25}
$$

with the whole atom at $E$ removed on the left. Equivalently, on $(0,\infty)\setminus\{E\}$ the measure $d\mu_{\rm res}$ is $(\sqrt\lambda-q)^{-4}d\nu_{\mathcal V}$. This is an identity on the actual response measure, not a bounded reduced-resolvent estimate on arbitrary data.

The remaining charge-normalized source norm is consequently

$$
\boxed{
\|X_{q,\delta}\|^2
=\int_0^\infty
\chi_\delta(\lambda/q^2)^2
\frac{(\sqrt\lambda+q)^2}{9q^2}
\,d\nu_{\mathcal V}(\lambda).
}
\tag{26}
$$

This identifies the required near-energy, off-atom correlation of an explicit multiplication operator. The existing unpolarized quadratic-response lower bound and the positive scalar mean at the killed atom do not determine (26). The bounded fermion contribution in (18) and the potential-moment budget in (20) supply upper controls, without determining that correlation or its mass outside the root core. Those remain the concrete norm and capture questions for the canonical source after the preceding Gram theorem.

## Provenance

The unit entry was reread in full. The Markdown style skill remains applied. The physical charge algebra, primitive Schwartz domain, exact mixed anticommutator and Ward source are accepted own-unit inputs at their stated scopes. The route lead derived the pair reduction, whole-atom removal, multiplication source and response-measure identity; one focused helper obtained matching coefficients, the explicit norm budget and the finite descendant expansion. Only this new own-unit note is written. No unchanged proof is broadly re-audited, and no external source, other research unit, forum, AGENTS2.md, shared metadata or commit is used.
