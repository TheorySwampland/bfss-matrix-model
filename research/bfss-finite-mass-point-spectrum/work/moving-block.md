# Moving block energy

## Result

The spectral tree admits an actual-state comparison with the sum of the canonical internal BFSS forms of all its leaves. The comparison retains the internal quartic potential. It uses the full physical eigenvector, a scalar cutoff of the off-block coordinates, and the positive square of the complementary charge. It imposes no oscillator-level restriction, fermion-vacuum condition, global radius moment, or bound on the internal radii relative to the spectral gaps.

The [spectral tree construction](tree-localization.md) supplies gauge-invariant multipliers $\eta_\alpha$ for a normalized physical eigenvector $h_N\Psi=\varepsilon\Psi$. Put

$$
\begin{aligned}
r^2&=\sum_i\|X_i\|_{\rm HS}^2,
&\delta^2&=\sum_{i<j}\|[X_i,X_j]\|_{\rm HS}^2,\\
s&=\tau r/N^{3/2},
&C_N&=4\sqrt{2N(N^2-1)},\\
\phi_\alpha&=\eta_\alpha\Psi,
&M_0&=\sum_\alpha\|\phi_\alpha\|^2,\\
Q_0&=\sum_\alpha q_N(\phi_\alpha),
&E_0&=C\tau^{-4}N^6/R^2.
\end{aligned}
\tag{1}
$$

Here $0<\tau<1/6$, all retained vectors are supported in $r>R$, and $Q_0\le\varepsilon M_0+E_0$. Constants denoted by $C$ are absolute and may increase between displays. The bracket is the real Hermitian bracket $[A,B]=-i(AB-BA)$.

On branch $\alpha$, let $P_a$ be its final color projectors, $n_a=\operatorname{rank}P_a$, and write

$$
\begin{aligned}
B_i&=\sum_aP_aX_iP_a,& T_i&=X_i-B_i,\\
Y_{ai}&=P_aX_iP_a-\frac{\operatorname{Tr}(P_aX_i)}{n_a}P_a,
&t_\alpha^2&=\sum_i\|T_i\|_{\rm HS}^2.
\end{aligned}
\tag{2}
$$

The tree gives $t_\alpha^2\le36\delta^2/s^2$. Define the measured bound

$$
\boxed{
\mathcal T_2=C\tau^{-2}N^3
\left\{\frac{Q_0}{R^2}
+\left(\frac{C_N}{R}+\frac1{R^4}\right)M_0\right\}.
}
\tag{3}
$$

Then $\sum_\alpha\int t_\alpha^2|\phi_\alpha|^2\le\mathcal T_2$. Choose a fixed Lipschitz function $\zeta$ equal to one for $t\le1$, zero for $t\ge2$, and with bounded derivative, and set

$$
\psi_\alpha=\zeta(t_\alpha)\phi_\alpha,
\qquad M=\sum_\alpha\|\psi_\alpha\|^2,
\qquad Q=\sum_\alpha q_N(\psi_\alpha).
\tag{4}
$$

These remain physical vectors. Their norm and full energy obey

$$
\begin{aligned}
M&\ge M_0-\mathcal T_2,\\
Q&\le\varepsilon M+E,
&E&=2E_0+C\tau^{-2}N^3\mathcal T_2.
\end{aligned}
\tag{5}
$$

There are unitary local representations $u_{\alpha,z}$ of these vectors in flat internal variables, with complementary variables collectively denoted by $z$, such that

$$
\sum_\alpha\int\|u_{\alpha,z}\|^2\,dz=M.
\tag{6}
$$

Their total canonical internal energy satisfies

$$
\boxed{
\begin{aligned}
\mathcal I
&:=\sum_\alpha\int
  \sum_{a\in\alpha}q_{n_a}^{\rm amb}(u_{\alpha,z})\,dz\\
&\le
\left[
\sqrt{Q+CN^{3/2}\sqrt{M\mathcal T_2}
+\mathcal E_{\rm con}(Q,M)}
+\sqrt{C\mathcal T_2}
\right]^2,\\
\mathcal E_{\rm con}(Q,M)
&=C\left\{
\frac aR\sqrt{QM}
+\left[a\sqrt{\frac{C_N}{R}}
+\frac{a^2+a}{R^2}\right]M
\right\},\\
a&=C\tau^{-1}N^4.
\end{aligned}
}
\tag{7}
$$

Each $q_{n_a}^{\rm amb}$ is the nonnegative canonical internal form, including its kinetic, quartic, and Yukawa terms, acting on the indicated internal factor and the identity on every other factor. Separate internal gauge invariance is not required. The form for a rank-one leaf is zero. The direct sum in (7) counts the full energy once, rather than once for each leaf.

In particular, if $0\le\varepsilon\le b/(2N)$ and

$$
\boxed{
R\gg \tau^{-2}N^{23/2}+\tau^{-4}N^{17/2},
}
\tag{8}
$$

then

$$
\boxed{
\mathcal I\le\varepsilon M+o(N^{-1}),
\qquad
M\ge\Pr_\Psi\{r\ge2R\}-o(1).
}
\tag{9}
$$

This permits $\tau=\tau_N\downarrow0$ and is a sufficient, unoptimized radius scale. It controls whatever norm the eigenstate actually has at those radii. It does not prove that a positive proportion of its norm reaches them. It also does not force the internal radii below their natural rank scales. Those remain separate dynamical questions.

The argument below is a form calculation from the canonical charge algebra and the geometric bounds of the spectral tree. It has not received a separate independent review.

## Geometric input

The complete relative-frame and affine-leaf proof is recorded in [tree-frame.md](tree-frame.md). The bounds needed by the energy argument are stated here with their rank dependence.

Work on one tree branch, suppressing $\alpha$. Let

$$
\mathfrak h(X)=\bigoplus_a\mathfrak{su}(n_a),
\qquad \pi(X):\mathfrak{su}(N)\longrightarrow\mathfrak h(X),
\qquad P=I_9\otimes\pi.
\tag{10}
$$

The projection removes the scalar center in each leaf. Write $D=9(N^2-1)$ for the real bosonic dimension. A local choice of color frame gives a relative connection $K_\mu$ with

$$
\partial_\mu\pi=[\operatorname{ad}K_\mu,\pi],
\qquad
\kappa^2:=\sum_\mu\|K_\mu\|_{\rm HS}^2
\le\frac{CN^2}{s^2}.
\tag{11}
$$

Only rotations between distinct terminal leaves are needed. Arbitrary rotations inside a leaf are discarded. The relative Sylvester equations at the tree vertices give

$$
\kappa^2\le C\sum_v\frac{n_{v,L}n_{v,R}}{g_v^2}
\le\frac{CN^2}{s^2},
\qquad
\|K(V)\|_{\rm HS}\le C\|V\|/s.
\tag{12}
$$

The last operator-norm estimate follows by resolving each pair of final color subspaces at its first separating cut and composing the nine spatial stages. Within a stage these pair spaces are orthogonal. The covariant differential of the retained tuple has distortion less than two on $\delta\le s^2/256$. Consequently neither estimate acquires the depth of an unbalanced binary tree.

The adjoint Casimir bound $\|\operatorname{ad}K\|_{\rm HS}^2\le CN\|K\|_{\rm HS}^2$ gives

$$
\ell^2:=\sum_\mu\|\partial_\mu P\|_{\rm HS}^2
\le CN\kappa^2\le\frac{CN^3}{s^2}.
\tag{13}
$$

The moving off-block radius has the elementary Lipschitz estimate

$$
|\nabla t|\le C(1+r/s)\le C\tau^{-1}N^{3/2}.
\tag{14}
$$

Indeed, differentiate $T=X-B$ covariantly. Differentiating $X$ and the pinching contributes $C\|V\|$, whereas restoring the ambient frame contributes at most $C\|K(V)\|\|X\|$. Taking the norm and using (12) proves (14), including at $t=0$ in the weak Lipschitz sense.

There is one further structural fact. If $V$ is terminal-block diagonal, then

$$
D_V\pi=0.
\tag{15}
$$

Every ancestral splitting coordinate is block diagonal across its selected spectral cut. Adding a terminal-block diagonal perturbation preserves this property and preserves the selected spectral subspaces until a gap closes. Recursing through the nine stages proves (15). In particular it holds for every internal traceless variation $V\in\operatorname{Ran}P$. The integral leaves of this internal distribution are therefore open subsets of affine subspaces, and $P$ is constant along each such leaf.

## Curvature allocation

For a unit spinor $e_\beta$, write the canonical charge as

$$
\begin{aligned}
Q_\beta&=T_\beta+\mathcal B_\beta,\\
T_\beta&=\sum_\mu c_\beta(e_\mu)p_\mu,
&p_\mu&=-i\partial_\mu,\\
\mathcal B_\beta(X)&=-\sum_{i<j}
\theta(\Gamma^{ij}e_\beta)\cdot[X_i,X_j].
\end{aligned}
\tag{16}
$$

Here $c_\beta$ is the Clifford map from the real bosonic space, normalized by

$$
\{c_\beta(v),c_\beta(w)\}=\langle v,w\rangle.
\tag{17}
$$

Define the symmetric projected kinetic charges by

$$
D_{h,\beta}=\frac12\sum_\mu
\{c_\beta(Pe_\mu),p_\mu\},
\qquad
D_{q,\beta}=T_\beta-D_{h,\beta}.
\tag{18}
$$

The symbol $\pi_f$ means projection of the color coefficient of a linear fermion multiplier onto $\mathfrak h$. Allocate *all* the internal-fermion curvature to the first charge:

$$
\boxed{
A_\beta=D_{h,\beta}+\pi_f\mathcal B_\beta,
\qquad
R_\beta=D_{q,\beta}+(1-\pi_f)\mathcal B_\beta,
\qquad Q_\beta=A_\beta+R_\beta.
}
\tag{19}
$$

For any one of these families use the averaged square convention $q_A=16^{-1}\sum_\beta\|A_\beta\phi\|^2$, and similarly for $q_R$. Both forms are nonnegative.

Let $F_{\rm mix}(T)$ denote the full Yukawa term with one $\mathfrak h$ fermion and one off-block fermion. On compactly supported smooth vectors in the branch, direct expansion gives the weak identity

$$
\boxed{
q_N(\phi)=q_A(\phi)+q_R(\phi)
+\langle\phi,F_{\rm mix}(T)\phi\rangle
+\mathcal E_{\rm kin}(\phi)+\mathcal E_{\rm geom}(\phi).
}
\tag{20}
$$

For a fixed projection this follows term by term. The potential anticommutator vanishes because its two linear fermion coefficients have orthogonal color supports. The principal kinetic cross term vanishes because $P(1-P)=0$. The two kinetic-potential terms each yield half of the mixed Yukawa term, using $\sum_i\Gamma^i\Gamma^{ij}=8\Gamma^j$ and the average over sixteen spinors. Every unmixed Yukawa term is already contained in one of the two positive squares. This proves (20) with its last two terms absent.

For varying $P$, the same expansion produces only derivatives of the projection in the two displayed errors. In particular, (20) has no scalar quartic cross term. This is the essential difference from allocating only $[Y_i,Y_j]$ to the internal charge, as in the earlier [fixed-block compression estimate](block-localization.md).

The mixed term satisfies

$$
\|F_{\rm mix}(T)\|
\le8\sqrt{k\sum_{a<b}(c_a+c_b)t_{ab}^2}
\le CN^{3/2}t,
\tag{21}
$$

where $c_a=(n_a^2-1)/n_a$, $k=\min(\dim\mathfrak h,\dim\mathfrak m_{\rm off})$, and $t_{ab}$ is the off-block radius for the unordered pair $a,b$. This is the finite-dimensional Clifford trace-norm estimate derived in [Internal block localization](block-localization.md), applied once to the direct sum of the internal algebras.

## First derivative error

The moving kinetic cross term obeys

$$
|\mathcal E_{\rm kin}(\phi)|
\le C\int\left[
\sqrt D\,\ell\,|\phi|\,|\nabla\phi|
+D\ell^2|\phi|^2\right]dX.
\tag{22}
$$

More explicitly, for each spinor index, define

$$
\begin{aligned}
\mathsf T_{\beta,\nu}
&=-\frac i2\sum_\mu
\bigl[c_\beta((I-2P)e_\mu),
c_\beta((\partial_\mu P)e_\nu)\bigr],\\
\mathsf S&=\sum_{\lambda,\mu,\nu}
(\partial_\mu P_{\lambda\nu})
(\partial_\nu P_{\lambda\mu}).
\end{aligned}
\tag{22a}
$$

Expansion of the symmetrized operators and differentiation of $P^2=P$ give the exact identity

$$
\{D_{h,\beta},D_{q,\beta}\}
=\frac12\sum_\nu\{\mathsf T_{\beta,\nu},p_\nu\}
-\frac14\mathsf S.
\tag{22b}
$$

Its weak expectation is $\operatorname{Re}\sum_\nu\langle\phi,\mathsf T_{\beta,\nu}p_\nu\phi\rangle-\frac14\int\mathsf S|\phi|^2$. The second-order symbol cancels by orthogonality, and second derivatives of $P$ are contained in the derivative of the first-order coefficient and disappear from this weak expression. The bounds $|\mathsf S|\le\ell^2$ and $(\sum_\nu\|\mathsf T_{\beta,\nu}\|^2)^{1/2}\le C\sqrt D\,\ell$ imply (22), with room to spare in its quadratic term. This calculation holds for an arbitrary smooth orthogonal projection; it does not require the affine-leaf property.

For the geometric potential error the differentiated projection contributes, after spinor average,

$$
\mathcal E_{\rm geom}(X)
=-\frac i{16}\sum_{\beta,\mu}
c_\beta((I-2P)e_\mu)
(\partial_\mu\pi_f)\mathcal B_\beta(X).
\tag{23}
$$

The scalar anticommutators from differentiating the symmetrization vanish after this average because $\operatorname{tr}(\Gamma^i\Gamma^{jk})=0$. The averaged expression (23) is Hermitian. Since $(\partial_\mu\pi_f)\mathcal B_\beta$ is bounded by $C\|K_\mu\|\delta$, Cauchy--Schwarz over $\mu$ gives

$$
\|\mathcal E_{\rm geom}(X)\|
\le C\sqrt D\,\kappa\,\delta
\le\frac{CN^2\delta}{s}.
\tag{24}
$$

The full curvature $\delta$ occurs here. There is no additional factor involving the internal radius $r_h=(\sum_{a,i}\|Y_{ai}\|^2)^{1/2}$.

Combining (13), (22), and (24), with $s=\tau r/N^{3/2}$, yields

$$
|\mathcal E_{\rm kin}(\phi)+\mathcal E_{\rm geom}(\phi)|
\le C\int\left[
\frac a r|\phi|(|\nabla\phi|+\delta|\phi|)
+\frac{a^2}{r^2}|\phi|^2\right]dX,
\quad a=C\tau^{-1}N^4.
\tag{25}
$$

The $N^4$ power comes from $\sqrt D\,\ell\le CN^{5/2}/s$; the potential error separately has the smaller coefficient $C\tau^{-1}N^{7/2}/r$. Formula (25) keeps the larger coefficient for a single usable bound.

## Weighted physical form

The separated global kinetic and quartic expectations of an eigenvector need not be finite. The connection estimate therefore uses a weighted consequence of the actual physical charge form.

Let $\phi$ be physical and supported in $r\ge R\ge1$. For $p=1,2$,

$$
\boxed{
\int r^{-p}\bigl(|\nabla\phi|^2+\delta^2|\phi|^2\bigr)dX
\le C_p\left[
R^{-p}q_N(\phi)
+C_NR^{1-p}\|\phi\|^2
+R^{-p-2}\|\phi\|^2\right].
}
\tag{26}
$$

To prove this, first work on a compact core and put $f=r^{-p/2}$ on the support of $\phi$. The charge product rule and (17) imply

$$
q_N(f\phi)
\le2R^{-p}q_N(\phi)+C_pR^{-p-2}\|\phi\|^2.
\tag{27}
$$

The canonical fermion bound $\|F_N(X)\|\le C_Nr$ and $V=\delta^2/2$ then give

$$
\frac12\|\nabla(f\phi)\|^2
+\frac12\int f^2\delta^2|\phi|^2
\le q_N(f\phi)+C_N\int r^{1-p}|\phi|^2.
\tag{28}
$$

For $p\ge1$ the last weight is bounded on $r\ge R$. Comparing $f\nabla\phi$ with $\nabla(f\phi)$ proves (26). Radial exhaustion and closure of the charge form extend the estimate to its form domain. The cutoff derivatives at the exhaustion boundary vanish in the charge norm, and the nonnegative terms on the left pass by lower semicontinuity. No unweighted kinetic, quartic, or radius moment is presumed in this extension.

Apply (26) with $p=2$ to each vector in a family supported beyond $R$, and let $Q$ and $M$ be its total full form energy and norm. Cauchy--Schwarz in both the configuration variable and the family label turns (25) into

$$
\sum_\alpha
|\mathcal E_{\rm kin}(\psi_\alpha)+\mathcal E_{\rm geom}(\psi_\alpha)|
\le\mathcal E_{\rm con}(Q,M)
\tag{29}
$$

with the expression in (7). Alternatively, for any $0<\vartheta\le1$, Young's inequality bounds the right side by

$$
\vartheta Q+
C\left[\frac{a^2}{\vartheta R^2}
+a\sqrt{\frac{C_N}{R}}\right]M.
\tag{30}
$$

The square-root version in (7) is convenient when $Q=O(N^{-1})$, since it avoids imposing a fixed multiplicative loss on the energy.

## Actual off-block cutoff

Applying (26) with $p=2$ to the original tree-localized family and using $t_\alpha^2\le36\tau^{-2}N^3\delta^2/r^2$ proves (3). This is a weighted second moment of the off-block coordinates on the actual state; it is not an assumption on fast oscillator levels.

For a general threshold $h>0$, let $\zeta_h(t)=\zeta(t/h)$. The removed norm is at most $h^{-2}\mathcal T_2$. From (14),

$$
|\nabla\zeta_h(t_\alpha)|^2
\le C\tau^{-2}N^3h^{-2}
\mathbf1_{\{h<t_\alpha<2h\}}.
\tag{31}
$$

The transition-shell probability is at most $h^{-2}\mathcal T_2$. The exact scalar localization identity for an eigenvector,

$$
q_N(f\Psi)=\varepsilon\|f\Psi\|^2
+\frac12\int|\nabla f|^2|\Psi|^2,
\tag{32}
$$

applied to $f=\zeta_h(t_\alpha)\eta_\alpha$ and summed over $\alpha$ therefore gives

$$
\sum_\alpha q_N(\zeta_h(t_\alpha)\phi_\alpha)
\le\varepsilon M_h+2E_0
+C\tau^{-2}N^3h^{-4}\mathcal T_2.
\tag{33}
$$

Taking $h=1$ proves (5). This fixed threshold is sufficient because the measured second moment becomes small as $R$ increases.

The curvature omitted from the canonical internal charge is

$$
\mathcal B_{K,\beta}
=-\sum_{i<j}\theta_h(\Gamma^{ij}e_\beta)
\cdot\pi[T_i,T_j].
\tag{34}
$$

Indeed, $\pi[X_i,X_j]=[Y_i,Y_j]+\pi[T_i,T_j]$, since leaf centers commute with the internal algebra and brackets of a block-diagonal and an off-block matrix are off-block. Its averaged square is the scalar multiplier

$$
V_K=\frac1{16}\sum_\beta\mathcal B_{K,\beta}^2
=\frac12\sum_{i<j}\|\pi[T_i,T_j]\|^2
\le\frac{t^4}{2}.
\tag{35}
$$

On $t\le2$, this implies $V_K\le2t^2$, and hence

$$
\sum_\alpha\int V_{K,\alpha}|\psi_\alpha|^2
\le C\mathcal T_2.
\tag{36}
$$

The near-commutation tree gate alone does not give this estimate: the bound $t^4\le C\delta^4/s^4$ cannot be replaced by $C\delta^2/s^2$ without another dimensional scale or cutoff. The actual coordinate cutoff and its measured IMS cost in (31)--(33) supply the required step.

Similarly (21), Cauchy--Schwarz, and (3) give

$$
\sum_\alpha
|\langle\psi_\alpha,F_{{\rm mix},\alpha}\psi_\alpha\rangle|
\le CN^{3/2}\sqrt{M\mathcal T_2}.
\tag{37}
$$

Drop the single positive remainder $q_R$ from (20) and use (29) and (37). This yields

$$
\mathcal A:=\sum_\alpha q_{A,\alpha}(\psi_\alpha)
\le Q+CN^{3/2}\sqrt{M\mathcal T_2}
+\mathcal E_{\rm con}(Q,M).
\tag{38}
$$

The moving canonical internal charge is

$$
Q_{h,\beta}^{\rm mov}
=D_{h,\beta}
-\sum_{i<j}\theta_h(\Gamma^{ij}e_\beta)\cdot[Y_i,Y_j]
=A_\beta-\mathcal B_{K,\beta}.
\tag{39}
$$

The triangle inequality in the Hilbert direct sum over the sixteen charges and all branch labels gives

$$
\sqrt{\sum_\alpha q_{h,\alpha}^{\rm mov}(\psi_\alpha)}
\le\sqrt{\mathcal A}+\sqrt{C\mathcal T_2}.
\tag{40}
$$

There is no factor counting branches or leaves. Equations (38)--(40) prove the numerical estimate (7), once its canonical interpretation is established.

## Canonical internal form

Property (15) gives local coordinates $(y,z)$ in which $y$ consists of all terminal traceless block entries and $z$ labels the affine leaves. Choose an orthonormal internal color basis that is constant along each leaf. The Euclidean measure has the form

$$
dX=J(y,z)\,dy\,dz,
\qquad J>0.
\tag{41}
$$

This density is the density of the actual coordinate transformation; no product or asymptotic approximation is used. A fermion rotation chosen constant along each leaf identifies its internal Clifford factor with a fixed one.

To calculate the symmetric charge, put $d=\operatorname{div}P$. Since internal-direction derivatives of $P$ vanish and every derivative of an orthogonal projection exchanges its image and kernel, $d\in\operatorname{Ran}P$. For an internal basis vector $E_A$, differentiation of $PE_A=E_A$ gives

$$
\langle d,E_A\rangle=\operatorname{div}E_A
=\partial_{y_A}\log J.
\tag{42}
$$

Thus, exactly,

$$
D_{h,\beta}
=-i\sum_Ac_{h,\beta}(E_A)
\left(\partial_{y_A}+\frac12\partial_{y_A}\log J\right).
\tag{43}
$$

The unitary density transformation $u=J^{1/2}\phi$ therefore sends $Q_{h,\beta}^{\rm mov}$ to the flat canonical charge for $\bigoplus_a\mathfrak{su}(n_a)$. This conclusion does not require $\Delta_y\sqrt J=0$. In fact an internal-only harmonicity assertion can fail even when the full slice density has a harmonic square root.

Different internal algebras have disjoint fermion and boson factors, so their odd charges anticommute. Their averaged square is exactly

$$
q_h^{\rm mov}(\phi)
=\int\sum_aq_{n_a}^{\rm amb}(u_z)\,dz.
\tag{44}
$$

The spinor average removes the Gauss term in each canonical charge algebra; hence this identity and nonnegativity hold on the full internal kinematic space. The transformed state can remain entangled with every other block, the off-block variables, all block centers, and the complementary fermions.

For the domain statement, start with smooth compact support inside a branch. For fixed $z$, extend the transformed internal function by zero from its open leaf domain to the full flat internal space. Compact support makes this a valid canonical form vector. Local leaf-coordinate charts can be patched by a quadratic partition depending only on $z$; its commutator with every internal charge is zero. Consequently the patching adds no internal IMS term. Approximation and closure then extend (44) to the localized form vectors above. This also justifies the representations and norm identity in (6).

## Rank scale

For $\varepsilon\le b/(2N)$ and $M_0\le1$, the leading terms in the measured budgets are

$$
\begin{aligned}
E_0&=O(\tau^{-4}N^6/R^2),\\
\mathcal T_2
&=O\!\left(
\frac{\tau^{-2}N^2}{R^2}
+\frac{\tau^{-2}N^{9/2}}R
+\frac{\tau^{-6}N^9+\tau^{-2}N^3}{R^4}
\right),\\
E&\le2E_0+C\tau^{-2}N^3\mathcal T_2.
\end{aligned}
\tag{45}
$$

The leading new scalar localization cost is $C\tau^{-4}N^{15/2}/R$. The mixed fermion error is at most $C\tau^{-1}N^{15/4}/\sqrt R$ to leading order. The largest connection term is

$$
Ca\sqrt{C_N/R}
\le C\tau^{-1}N^{19/4}/\sqrt R.
\tag{46}
$$

Condition (8) makes these terms, $E_0$, $\mathcal T_2$, and the remaining terms in (7) small enough to give $\mathcal I\le\varepsilon M+o(N^{-1})$. More explicitly, $Q=O(N^{-1})$, $\mathcal E_{\rm con}=o(N^{-1})$, $N^{3/2}\sqrt{\mathcal T_2}=o(N^{-1})$, and $\mathcal T_2=o(N^{-1})$. The cross term from squaring (7) is therefore also $o(N^{-1})$.

Finally, the norm estimate from the tree construction and (5) give the quantitative lower bound

$$
M\ge\Pr_\Psi\{r\ge2R\}
-C\tau^{-4}N^5\mathcal B_N(R/2)-\mathcal T_2,
\tag{47}
$$

where

$$
\mathcal B_N(u)
=\frac{2N\varepsilon}{u^4}
+\frac{48N\sqrt{N(N^2-1)}}{u^3}
+\frac{16N}{u^6}.
\tag{48}
$$

Both losses are $o(1)$ under (8). Thus the actual-state energy transfer is established on the far exterior, while substantial exterior norm and a useful distribution of internal ranks and radii remain to be proved before it can decide the finite-mass point-spectrum question.

## Gauge type

There is an actual low-energy obstruction to interpreting (7) as approximate internal Gauss invariance. For every fixed $n\ge2$, the canonical kinematic form admits normalized vectors $v_R$ entirely in the adjoint gauge representation such that

$$
\boxed{
q_n^{\rm amb}(v_R)=O_n(R^{-2}),
\qquad P_{\rm phys}v_R=0.
}
\tag{49}
$$

In particular, their distance to the gauge-invariant subspace is exactly one, despite their form energy tending to zero. These are form-domain test vectors; no adjoint eigenvector or point-spectrum assertion is made.

First choose a normalized, nonzero scalar-block profile in the partition $1^n$, supported in a compact center set on which one spatial direction $e$ separates all ordered centers by at least $c>0$. Impose the finite permutation symmetry of the profile space. The accepted [corrected test-lift proposition](../input/openai/threshold-bound-state/sections/05-lifts.tex), applied within this single spectral-window chart, gives physical states $I_{h,v,0}f$ with

$$
\|I_{h,v,0}f\|\longrightarrow1,
\qquad
\|D_v(h,0)I_{h,v,0}f\|=O_{n,f}(1).
\tag{50}
$$

Their slow support stays inside that chart; the [exact slice](../input/openai/threshold-bound-state/sections/04-fast-analysis.tex) has $z_e=0$, so the eigenvalues of $X_e$ are exactly the ordered scalar centers. The allowed physical transverse cutoff preserves this statement and the charge bound. With the ambient unitary dilation $U_R$, define

$$
\Phi_R=
\frac{U_RI_{R^3,v,0}f}{\|I_{R^3,v,0}f\|}.
\tag{51}
$$

The exact scaling identity $D_v(1,0)U_R=R^{-1}U_RD_v(R^3,0)$ gives

$$
\|\Phi_R\|=1,
\qquad q_n(\Phi_R)=O_n(R^{-2}),
\qquad \lambda_{a+1}(X_e)-\lambda_a(X_e)\ge cR
\quad\text{on its support}.
\tag{52}
$$

This is the same zero-energy test-lift argument used in [Positive-energy channel](positive-channel.md), without a spatial rotation projection or radial phase.

On the open set of simple spectrum, let $P_a(X_e)$ be the eigenprojectors in increasing eigenvalue order. Fix real numbers $h_a$ with $\sum_ah_a=0$ and $\sum_ah_a^2=1$, and put

$$
\Xi(X)=\sum_{a=1}^nh_aP_a(X_e),
\qquad
\Xi_A=\operatorname{Tr}(t_A\Xi),
\qquad A=1,\ldots,d,
\quad d=n^2-1,
\tag{53}
$$

for an orthonormal Hermitian basis $t_A$ of $\mathfrak{su}(n)$. These real multipliers satisfy $\sum_A\Xi_A^2=1$. The exact spectral derivative in an eigenbasis is

$$
(D\Xi[H])_{ab}
=\frac{h_a-h_b}{\lambda_a-\lambda_b}H_{ab}
\quad(a\ne b),
\qquad (D\Xi[H])_{aa}=0.
\tag{54}
$$

Consequently, on the support in (52),

$$
\sum_A|\nabla\Xi_A|^2
=2\sum_{a<b}\frac{(h_a-h_b)^2}{(\lambda_a-\lambda_b)^2}
\le\frac{2n}{c^2R^2}.
\tag{55}
$$

A gauge-invariant smooth spectral cutoff equal to one on this support and vanishing near collisions extends the multipliers to bounded global form multipliers. All identities below use only their values on the support.

Set $\psi_{A,R}=\Xi_A\Phi_R$. The exact averaged-charge product rule, together with $\sum_A\Xi_A\nabla\Xi_A=0$, gives

$$
\begin{aligned}
E_R:=\sum_Aq_n^{\rm amb}(\psi_{A,R})
&=q_n(\Phi_R)
+\frac12\int\sum_A|\nabla\Xi_A|^2|\Phi_R|^2\\
&\le q_n(\Phi_R)+\frac{n}{c^2R^2}
=O_n(R^{-2}),\\
\sum_A\|\psi_{A,R}\|^2&=1.
\end{aligned}
\tag{56}
$$

This uses the actual canonical charge form, not an effective orbit Laplacian.

Gauge covariance $\Xi(gXg^{-1})=g\Xi(X)g^{-1}$ and physical invariance of $\Phi_R$ make the map $t_A\mapsto\psi_{A,R}$ an intertwiner from the irreducible complex adjoint representation. Both its norm Gram matrix and its form Gram matrix are invariant. Schur's lemma and (56) therefore imply

$$
\langle\psi_{A,R},\psi_{B,R}\rangle=\frac{\delta_{AB}}d,
\qquad
q_n^{\rm amb}(\psi_{A,R},\psi_{B,R})
=\frac{E_R\delta_{AB}}d.
\tag{57}
$$

For any $A$, the vector $v_R=\sqrt d\,\psi_{A,R}$ proves (49). Thus an additional estimate involving Gauss generators or the complementary variables is necessary to extract physical internal blocks from the small kinematic internal energy established above.

The ninth-batch [physical block transfer](physical-block-transfer.md) supplies such additional information for a first binary split: it captures the actual fast norm on an even equivariant line, contracts that line, and controls its Berry connection. This produces ordinary physical internal coefficients at a larger polynomial exterior radius. It does not infer Gauss invariance from (7) alone or provide a simultaneous projection for every leaf of the multi-axis tree.
