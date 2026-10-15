# Actual transverse first response and common spectral Gram

## Result

The first response admits a pointwise radial completion with a positive transverse remainder. Its sixteen real polarizations have one common norm coefficient, and every fixed resolvent weight of the actual Hamiltonian has one common coefficient as well. The latter coefficients identify a common actual charge source for the regularized transverse row.

The complete mixed position current gives a further conditional result: if its antisymmetric part stays nonzero, every real polarization of the transverse response retains a nonzero component in one common positive energy interval of order $h$. The current hypothesis is additional; the argument does not prove that this current, or the original diffuse observation, is nonzero.

These fifty-ninth-batch direct derivations are pending independent review. The raw first charge still has no proved higher form bound, and positivity of the unweighted transverse norm alone does not establish its energy tightness.

## Convention and actual input

Use the original global physical Hamiltonian or its native full Dirichlet realization, with all spin types and both fermion parities retained. Keep the actual observation and descendants from the [second-response theorem](core-diffuse-second-response.md):

$$
\begin{gathered}
d=N^2-1,\quad h=d^{-1},\quad s=\sqrt{d/N},\quad \delta=hs,\\
L=-h^2\Delta+2\Phi+2U,\quad B=\Phi+2U,\quad
\mathsf A=L/h,\quad S_\alpha=Q_\alpha/\sqrt h,\quad Y=B/\sqrt h,\\
u\in\operatorname{Ran}\mathbf1_{[0,\varepsilon]}(L),\quad
\|u\|=1,\quad \varepsilon\le C_0h^{5/3},\quad
w=gu,\quad g=G\chi,\quad z=Yw,\quad b_2=Y^2w,\\
r_\alpha=S_\alpha z,\qquad
v=xG\chi Du/\sqrt h,\qquad
K_\alpha=[S_\alpha,Y],\qquad
\mathcal C_\alpha=[Y,K_\alpha].
\end{gathered}
\tag{1}
$$

Here $D=h\partial_x$ in radial half-density coordinates. Every support lies in a fixed interior annulus $0<x_-\le x\le\rho$ with $s\mu(y)\le M$. Fixed enclosing balanced cutoffs have first weak derivatives bounded by $Cs$. Write $\mathcal H_{\mathsf A}$ for the actual form space with norm squared $\|f\|^2+q_L[f]/h$. The accepted estimates include

$$
\begin{gathered}
\|S_\alpha w\|+\|YS_\alpha w\|\le Ch^{1/4},\qquad
\|\mathcal C_\alpha f\|\le Ch^{1/4}\|f\|_{\mathcal H_{\mathsf A}},\\
\|z\|_{\mathcal H_{\mathsf A}}+\|b_2\|_{\mathcal H_{\mathsf A}}
+\|v\|_{\mathcal H_{\mathsf A}}+\|r_\alpha\|\le C,\\
\|Br_\alpha\|\le C\sqrt h,\quad
\|Bz\|_{\mathcal H_{\mathsf A}}\le C\sqrt h,\quad
\|B^2Q_\alpha w\|\le Ch^{19/12},\\
\|\mathsf Aw\|_{\mathcal H_{\mathsf A}'}\le Ch^{1/4},\qquad
\|\mathsf Av+6z\|_{\mathcal H_{\mathsf A}'}\le Ch^{1/4}.
\end{gathered}
\tag{2}
$$

No operator-domain assertion is contained in the last line. The [position-energy theorem](core-diffuse-position-energy.md) supplies the strong position constraint and the same-polarization charge relation used below. Inner products are linear in their second argument. All estimates for a real polarization $b\in\mathbb R^{16}$ are homogeneous in $|b|$.

## Exact radial completion

Let $\mathcal A(y)$ denote the one-particle skew matrix and put

$$
R_\alpha=c(E(y)e_\alpha),\qquad
P_\alpha=c(sb e_\alpha),\qquad
W_\alpha=c(E(\nabla U)e_\alpha),\qquad
a=\frac{6U}{x^2},\qquad K^\perp_\alpha=K_\alpha+iaR_\alpha.
\tag{3}
$$

The letter $b$ in $P_\alpha$ is the BFSS potential coefficient; a real polarization is always displayed as a subscript, for example $K_b=\sum_\alpha b_\alpha K_\alpha$. The superscript $\perp$ refers to the following exact algebraic completion, not to a spectral projection:

$$
\boxed{
\{K^\perp_b,R_b\}=2i|b|^2B,\qquad
R_b^2=|b|^2x^2I,\qquad
[K_b,a]=\delta c(\mathcal A E(\nabla a)b).
}
\tag{4}
$$

The last Clifford multiplier anticommutes with $R_b$. Indeed $a$ is a function of $U$ and $x$, and the potential-position and potential-force contractions both vanish. Expanding $K_b=K^\perp_b-iaR_b$ therefore gives the exact real quadratic identity

$$
\begin{aligned}
\|K_bw\|^2={}&\|K^\perp_bw\|^2
+36|b|^2\left\langle w,\frac{U^2}{x^2}w\right\rangle
-12|b|^2\left\langle w,\frac{UB}{x^2}w\right\rangle\\
&+\left\langle w,
i\delta c(\mathcal A E(\nabla a)b)R_bw\right\rangle.
\end{aligned}
\tag{5}
$$

The final multiplier is Hermitian. On the balanced annulus, $|\nabla a|\le C$ and $\delta\|\mathcal A\|\le Ch$, so its norm is at most $Ch|b|^2$. The preceding $B$ term is $O(\sqrt h)|b|^2$ on the actual packet.

The full supersymmetry relation also determines the joint first-response Gram. Define the symmetric double commutator
$\mathcal D_Y=[Y,[\mathsf A,Y]]$ as a physical form. Twice commuting $\{S_\alpha,S_\beta\}=2\delta_{\alpha\beta}\mathsf A$ with $Y$ gives

$$
\{K_\alpha,K_\beta\}
=-\delta_{\alpha\beta}\mathcal D_Y
+\frac12\bigl(\{\mathcal C_\alpha,S_\beta\}
+\{S_\alpha,\mathcal C_\beta\}\bigr).
\tag{6}
$$

The expectation of the last two anticommutators costs only products of $\|\mathcal C_\alpha w\|$ and $\|S_\beta w\|$, hence $O(\sqrt h)$. This uses no derivative of $\mathcal C_\alpha w$. Put

$$
m_d=36\left\langle w,\frac{U^2}{x^2}w\right\rangle,
\qquad
\lambda_\perp=\frac12\langle w,\mathcal D_Yw\rangle-m_d.
\tag{7}
$$

Real polarization of (5) and (6) proves

$$
\boxed{
\operatorname{Re}\langle K^\perp_\alpha w,K^\perp_\beta w\rangle
=\delta_{\alpha\beta}\lambda_\perp+O(\sqrt h),\qquad
\lambda_\perp\ge-C\sqrt h.
}
\tag{8}
$$

In particular the positive actual self-energy compression from the [constraint-return theorem](core-diffuse-constraint-return.md) has the sharper pointwise radial floor

$$
\frac12\langle w,\mathcal D_Yw\rangle
\ge36\left\langle w,\frac{U^2}{x^2}w\right\rangle-C\sqrt h,
\qquad
q_{\mathsf A}[z]\ge m_d-Ch^{1/4}.
\tag{9}
$$

This retains the pointwise radial variance, since $\langle U^2/x^2\rangle\ge\langle U\rangle^2/\langle x^2\rangle$. The local normal algebra of the remaining row is

$$
\begin{gathered}
[Y,K^\perp_\alpha]=\mathcal C_\alpha-2\sqrt h\,aP_\alpha,
\qquad [J,K^\perp_\alpha]=3\sqrt h(aR_\alpha-W_\alpha),\\
\{K^\perp_\alpha,P_\alpha\}=-i\sqrt h\{S_\alpha,W_\alpha\},
\qquad J=-i\sqrt h(y\cdot\nabla+9d/2).
\end{gathered}
\tag{10}
$$

The last relation is interpreted in the physical form dual. These small normal commutators do not remove the remaining transverse row.

## Complete mixed position current

The off-diagonal spin labels in the position anticommutator retain two- and three-gamma currents. Use real symmetric $\gamma_i$, and completely antisymmetric products $\gamma_{i_1\cdots i_k}$. Define

$$
\begin{aligned}
J^{(2)}_{ij}&=\mathcal J(\operatorname{ad}_{y_i}\otimes\gamma_j
-\operatorname{ad}_{y_j}\otimes\gamma_i),\\
T_{ijk}&=\langle[y_j,y_k],\partial_i\rangle
+\langle[y_k,y_i],\partial_j\rangle
+\langle[y_i,y_j],\partial_k\rangle,\\
H_{ijk}&=\sum_{l=1}^9\mathcal J(\operatorname{ad}_{y_l}\otimes\gamma_{lijk}).
\end{aligned}
\tag{11}
$$

The grade-four product vanishes when an index repeats. The multipliers $J^{(2)}_{ij}$ and $H_{ijk}$ are Hermitian. The vector field $T_{ijk}$ is divergence-free and skew on the compact core, so $H_{ijk}-8iT_{ijk}$ is a symmetric physical current.

Direct CAR and the physical Gauss identity give

$$
\boxed{
\begin{aligned}
\{K^\perp_\alpha,R_\beta\}
={}&2i\delta_{\alpha\beta}B\\
&+\frac{i\delta}{2}\left[
3\sum_{i<j}(\gamma_{ij})_{\alpha\beta}J^{(2)}_{ij}
-\sum_{i<j<k}(\gamma_{ijk})_{\alpha\beta}
(H_{ijk}-8iT_{ijk})\right].
\end{aligned}
}
\tag{12}
$$

One coefficient check is obtained by expanding the Clifford bilinear matrix over its symmetric spin grades zero, one and four. The gamma contractions give respectively the scalar term, the two-gamma coefficient $3i\delta/2$, and the three-gamma coefficient $-i\delta/2$. The differentiated three-gamma term has coefficient $-4\delta T_{ijk}$. Adding $iaR_\alpha$ changes only the scalar term from $\Phi-4U$ to $B$.

Write $R_2=\langle w,x^2w\rangle$, $\beta=\langle w,Bw\rangle$, and define the real antisymmetric matrix

$$
\mathcal I_w
=\frac{3\delta}{4}\sum_{i<j}\gamma_{ij}\langle w,J^{(2)}_{ij}w\rangle
-\frac{\delta}{4}\sum_{i<j<k}\gamma_{ijk}
\langle w,(H_{ijk}-8iT_{ijk})w\rangle.
\tag{13}
$$

Then the mixed real pairing is exactly

$$
F_{\alpha\beta}:=\operatorname{Im}\langle R_\beta w,K^\perp_\alpha w\rangle
=\beta\delta_{\alpha\beta}+(\mathcal I_w)_{\alpha\beta}.
\tag{14}
$$

The vectors $iR_\beta w$ have real Gram $R_2I_{16}$. Projection in the underlying real Hilbert space consequently gives the matrix inequality

$$
\boxed{
R_2\left(\operatorname{Re}\langle K^\perp_\alpha w,
K^\perp_\beta w\rangle\right)_{\alpha\beta}
\succeq FF^t=\beta^2I_{16}-\mathcal I_w^2.
}
\tag{15}
$$

For a nonvanishing observation, (8) implies
$\lambda_\perp\ge\|\mathcal I_w\|_{\rm op}^2/R_2-C\sqrt h$.
Thus a nonzero mixed current forces a positive transverse norm. The current may vanish; (15) alone gives no unconditional transverse gap.

## Actual weighted Gram

Set

$$
\mathsf R=(1+\mathsf A)^{-1},\qquad
d_\alpha=aR_\alpha w,\qquad \xi=av.
\tag{16}
$$

These are actual vectors for the same Hamiltonian. The position-energy identity and the scalar product rule imply, for every real polarization,

$$
\begin{gathered}
\|d_b\|^2=|b|^2m_d,\qquad
\|d_b\|_{\mathcal H_{\mathsf A}}\le C|b|,\qquad
\|\xi\|_{\mathcal H_{\mathsf A}}\le C,\\
S_bd_b=-2i|b|^2\xi+O_{L^2}(h^{1/4})|b|^2,
\qquad
K^\perp_bw=r_b+id_b+O_{L^2}(h^{1/4})|b|.
\end{gathered}
\tag{17}
$$

Here $[S_b,a]=-i\sqrt h\,c(E(\nabla a)b)$ on the support. The $O(h^{1/4})$ term in the first charge relation comes from the actual position relation, not from differentiating a norm-small vector.

The [native interior charge-resolvent interface](core-negative-charge-transfer.md#passing-through-the-true-native-charge), in the fixed-power form already used in the [charge-band theorem](core-diffuse-charge-band.md#spectral-and-form-gram), gives for each fixed integer $k\ge1$

$$
\begin{aligned}
\langle r_b,\mathsf R^kr_b\rangle
&=|b|^2\langle z,\mathsf A\mathsf R^kz\rangle
+O_k(h^{1/4})|b|^2,\\
\operatorname{Re}\langle r_b,\mathsf R^k i d_b\rangle
&=2|b|^2\operatorname{Re}\langle z,\mathsf R^k\xi\rangle
+O_k(h^{1/4})|b|^2,\\
\langle d_b,\mathsf A\mathsf R^kd_b\rangle
&=4|b|^2\langle\xi,\mathsf R^k\xi\rangle
+O_k(h^{1/4})|b|^2.
\end{aligned}
\tag{18}
$$

For the middle line, move the native charge through the fixed resolvent power using compact interior buffers and then onto $d_b$. The factor $i$ multiplies $-2i\xi$, giving the positive sign displayed. For the last line apply the same interface to the compact input $d_b$ and use $\|S_bf\|^2=|b|^2q_{\mathsf A}[f]$. This argument uses actual form maps and never assumes a Dirichlet spectral interval is charge invariant.

The exact identity $I-\mathsf R^k=\mathsf A\sum_{j=1}^k\mathsf R^j$ now determines the whole real weighted Gram. Define the real scalar

$$
\boxed{
\lambda_k=
\langle z,\mathsf A\mathsf R^kz\rangle+m_d
-4\sum_{j=1}^k\langle\xi,\mathsf R^j\xi\rangle
+4\operatorname{Re}\langle z,\mathsf R^k\xi\rangle,
\qquad k\ge1.
}
\tag{19}
$$

Then

$$
\boxed{
\operatorname{Re}\langle K^\perp_\alpha w,
\mathsf R^kK^\perp_\beta w\rangle
=\delta_{\alpha\beta}\lambda_k+O_k(h^{1/4}).
}
\tag{20}
$$

Every fixed $\lambda_k$ is nonnegative up to the indicated error. Their consecutive difference is an exact positive square:

$$
\boxed{
\lambda_k-\lambda_{k+1}
=\left\|\mathsf A\mathsf R^{(k+1)/2}z
+2\mathsf R^{(k+1)/2}\xi\right\|^2,
\qquad k\ge1.
}
\tag{21}
$$

All multipliers in (21) are bounded. In particular this identity makes no assertion that $\mathsf Az\in L^2$.

## Common source after regularization

Choose a real enclosing balanced cutoff $\eta=1$ near the support of every vector in (17), with two fixed separated buffers, and set

$$
t^\perp_\alpha=\eta\mathsf R K^\perp_\alpha w,
\qquad
\ell=\mathsf A\mathsf Rz+2\mathsf R\xi.
\tag{22}
$$

The local scalar resolvent commutator and two-buffer estimate from the [resolvent-constraint theorem](core-diffuse-resolvent-constraint.md) give
$\|t^\perp_\alpha-\mathsf R K^\perp_\alpha w\|_{\mathcal H_{\mathsf A}}\le C\sqrt h$.
The common actual charge source is

$$
\boxed{
\begin{gathered}
\|\eta(\mathsf R S_\alpha z-S_\alpha\mathsf Rz)\|_{\mathcal H_{\mathsf A}}
\le Ch^{1/4},\\
S_\alpha t^\perp_\alpha=\ell+O_{L^2}(h^{1/4}),
\qquad \|\ell\|_{\mathcal H_{\mathsf A}}\le C.
\end{gathered}
}
\tag{23}
$$

The first line of (23) is the accepted native form-norm interface, with an enclosing radial buffer equal to one near $\operatorname{supp}\eta$; its stronger $O(\sqrt h)$ estimate before multiplication by $\eta$ suffices. To verify the second line, first replace $K^\perp_\alpha w$ by $r_\alpha+id_\alpha$ inside the resolvent. The resulting error is small in the form norm. For the $r_\alpha=S_\alpha z$ term, apply $S_\alpha$ to the first line of (23); the interior identity $S_\alpha^2\mathsf Rz=\mathsf A\mathsf Rz$ then applies. For the $d_\alpha$ term, move the charge through the buffered resolvent and use (17). Scalar cutoff commutators cost $O(h^{1/4})$. The omitted tails of $\ell$ are form-small because $\mathsf A\mathsf Rz=z-\mathsf Rz$ and both $z,\xi$ are compact supported. Finally $z\in\mathcal H_{\mathsf A}$ implies $\mathsf A\mathsf Rz\in\mathcal H_{\mathsf A}$. No charge is applied to a merely $L^2$ intertwining error.

Equations (20) and (21) identify both Gram matrices:

$$
\boxed{
\begin{aligned}
\operatorname{Re}\langle t^\perp_\alpha,t^\perp_\beta\rangle
&=\delta_{\alpha\beta}\lambda_2+O(h^{1/4}),\\
\operatorname{Re}\langle\mathsf A^{1/2}t^\perp_\alpha,
\mathsf A^{1/2}t^\perp_\beta\rangle
&=\delta_{\alpha\beta}(\lambda_1-\lambda_2)+O(h^{1/4})\\
&=\delta_{\alpha\beta}\|\ell\|^2+O(h^{1/4}).
\end{aligned}
}
\tag{24}
$$

The normalized constraint is also retained in the form norm. Indeed
$BK^\perp_\alpha w=Br_\alpha-BYS_\alpha w+iBd_\alpha$,
where the middle term is $B^2Q_\alpha w/h=O(h^{7/12})$ and the other two terms are $O(\sqrt h)$. Apply the established local $B$-resolvent commutator to this compact input. Consequently

$$
\boxed{
\|t^\perp_\alpha\|_{\mathcal H_{\mathsf A}}\le C,\qquad
\|Bt^\perp_\alpha\|_{\mathcal H_{\mathsf A}}\le C\sqrt h,\qquad
\|\mathsf A^{1/2}\mathbf1_{(R,\infty)}(\mathsf A)t^\perp_b\|^2
\le C|b|^2(R^{-1}+h),\quad R\ge1.
}
\tag{25}
$$

No positive lower bound for $\lambda_2$ is asserted without an additional hypothesis. Resolvent regularization can suppress an unweighted transverse component that escapes to high scaled energy.

There is also a bounded spectral expression of the common source in terms of the actual mean image. Apply $\mathsf A\mathsf R^2$ to the last form-dual relation in (2). Since this map is bounded from $\mathcal H_{\mathsf A}'$ to $L^2$,

$$
\boxed{
(I-\mathsf R)^2v-12\mathsf R^2(av)
=-6\mathsf R\ell+O_{L^2}(h^{1/4}).
}
\tag{26}
$$

Thus the retained transverse form energy measures a residual of a concrete bounded actual spectral relation. The factor $12a$ is $72U/x^2$. Equation (26) uses only bounded spectral multipliers; it neither applies $\mathsf A^2$ to $v$ nor imposes a scalar oscillator equation.

## Conditional actual transverse band

The fixed resolvent moments also imply a complete real spectral isotropy statement. For every fixed real continuous function $F$ on $[0,\infty)$ with a finite limit at infinity,

$$
\operatorname{Re}\langle K^\perp_\alpha w,
F(\mathsf A)K^\perp_\beta w\rangle
=\delta_{\alpha\beta}\Lambda_{F,h}+o(1).
\tag{27}
$$

One may define $\Lambda_{F,h}$ as the average of the sixteen diagonal entries. For a polynomial in $\mathsf R$, (27) follows from (8) and (20). Uniform approximation in $(1+\lambda)^{-1}$ proves the stated scope. It includes every fixed continuous compactly supported spectral cutoff. It does not cover arbitrary rank-dependent sharp spectral tests.

Suppose now that along the actual packets

$$
\|\mathcal I_w\|_{\rm op}\ge\iota_0>0.
\tag{28}
$$

This hypothesis forces a positive actual transverse band. Here is the needed separation of its mixed current. Extend $a$ to a bounded real scalar physical multiplier $\widetilde a$ equal to $a$ near the support of $w$, with $|\nabla\widetilde a|\le Cs$. The scalar product rule gives $\|[\mathsf R,\widetilde a]\|=O(h^{1/4})$. Hence $\|[F(\mathsf A),\widetilde a]\|=o(1)$ for every fixed continuous $F$ vanishing at infinity, by the same polynomial approximation.

Let $F_{\rm low}$ be a fixed real continuous cutoff equal to one below $\ell_0$, zero above $2\ell_0$, and between zero and one. Charge-form duality gives
$\|F_{\rm low}(\mathsf A)r_b\|\le C\sqrt{\ell_0}|b|$.
The skew part in the spin labels of
$\operatorname{Re}\langle R_\beta w,F_{\rm low}(\mathsf A)\widetilde a R_\alpha w\rangle$
is $o(1)$, because the real Gram of a self-adjoint multiplier is symmetric and its antisymmetric part is bounded by the displayed commutator. Using (17), therefore,

$$
\left\|\operatorname{skew}_{\alpha\beta}
\operatorname{Im}\langle R_\beta w,
F_{\rm low}(\mathsf A)K^\perp_\alpha w\rangle\right\|_{\rm op}
\le C\sqrt{\ell_0}+o(1).
\tag{29}
$$

For a high cutoff supported above $R_0$, the witness form bound gives

$$
\|\mathbf1_{(R_0,\infty)}(\mathsf A)R_bw\|
\le C|b|R_0^{-1/2}.
\tag{30}
$$

Choose $\ell_0$ small and $R_0$ large in terms of $\iota_0$. Equations (14), (28)–(30) force a nonzero mixed pairing with a fixed continuous middle cutoff supported in $[\ell_0,2R_0]$. Cauchy–Schwarz supplies a positive norm for at least one real polarization of that middle transverse row. Apply (27) to the square of this middle cutoff. Its common scalar coefficient is positive, so the lower bound transfers to every real polarization:

$$
\boxed{
\|\mathbf1_{[\ell_0h,2R_0h]}(L)K^\perp_bw\|
\ge c_{\iota_0}|b|\qquad(b\in\mathbb R^{16})
}
\tag{31}
$$

for all sufficiently large rank. In particular $\lambda_2\ge c'_{\iota_0}>0$ asymptotically, and the regularized transverse row is nonvanishing under (28). As for the earlier charge row, the real Gram lower bound yields at least eight stable complex directions for this one input. It is not a multiplicative count over the original mass space and does not assert global eigenvalues.

## Provenance and limit

The new mechanisms are the exact pointwise radial completion, the complete mixed current, the actual resolvent Gram and its positive consecutive difference, and the conditional current-to-band passage. One existing helper independently checked the mixed coefficient calculation, projection inequality and weighted-source argument. No external source, numerical research computation, new helper, other research unit, linked partner derivation or excluded batch material was used. Previously accepted inputs were used at their stated scope.

All differential identities begin on compact smooth physical vectors and extend through the established physical form approximation. The original observation requires only first weak derivatives. The actual native resolvent and buffered interior charge interface handle the Dirichlet boundary; no charge-invariant Dirichlet spectral interval is assumed.

The transverse coefficient and the mixed current need not be nonzero. Without the current hypothesis, (8) does not imply a positive lower bound for (20) or (24). Even with that hypothesis, (31) retains a positive portion and does not prove tightness of the whole raw transverse energy. The phase-energy tail, full transverse coercivity, original observation probability, actual output-band upper count and finite-mass point-spectrum question remain unresolved. The three actual vectors $w,z,b_2$ and their established constraints are retained throughout; no Gaussian normal law or unproved higher form norm is introduced.

## Sixtieth-batch continuation

The [sixtieth-batch rigidity theorem](core-diffuse-transverse-rigidity.md) proves that degeneration of the common source forces the actual positive frequency branch, native spin endpoint and vanishing of the entire regularized row. It also derives a conditional Gaussian mixture for the normal constraint, keeping the spatial variance distribution. The raw high-energy form defect, fourth-moment limit and phase-energy tightness remain open.
