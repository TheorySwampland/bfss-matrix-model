# Heat volume near the irreducible balanced fiber

Batch-100 update: the [actual family-source theorem](core-fiber-family-source.md) adds all spatial rotations at subextensive covering cost and converts this whole-family volume bound into a genuine physical Dirichlet gap $>500$. The original global low source has $e^{-cN^{3/2}}$ occupation on the narrower fixed neighborhood. Scalar deletion preserves source, low spectrum and true heat. The [actual current transfer](stopped-fiber-family-current.md) removes its large-child current as well. The ambient complement remains unresolved.

## Result and scope

The finite-endpoint determinant has a stronger coefficient when the actual linear-field correlation is retained. Its suppression remains extensive after every gauge tangent direction is removed. This is a statement about the endpoint commutator form, rather than a lower bound for the spatial kinetic operator.

The coefficient persists uniformly on the fixed native-cap neighborhood of the accepted irreducible Haar-eight construction. An elementary cover of all four unitary parameters then pays the volume of the entire good fiber family. At $t=2$, radius parameter $r=9/5$, original matrix cap $M=2$ and fixed width $\varepsilon=10^{-3}$, this neighborhood contributes at most $\exp[-(5.2216256-o(1))d]$ to the positive upper comparison for the original full-domain physical heat trace.

This does not cover the remaining retained core. The result isolates a spatially controlled family inside that core while preserving the original heat operator, domain, scalar potential and proper color restriction. It is distinct from the earlier single-orbit tube of width proportional to $N^{-1/2}$. These batch-99 derivations await independent review.

## The original comparison and the actual linear correlation

Retain the notation and native cap of [the finite-endpoint heat theorem](core-opposite-band-heat.md):

$$
\begin{gathered}
d=N^2-1,\quad n=9d,\quad h=d^{-1},\quad c=t\sqrt{d/N},\quad
\mathsf A_x=\sum_i\gamma_i\otimes\operatorname{ad}_{x_i},\\
Q_x=\operatorname{sech}(c\mathsf A_x)-i\tanh(c\mathsf A_x),\quad
\langle z,G_xz\rangle=\|[Q_x,\mathsf A_z]\|_{\rm HS}^2,\\
\eta=\frac{N}{4608M^2},\quad S_x=I_n+2ht\eta G_x,\quad
F(x)=\log Z_F(x,td),\quad
\ell_N=\log\left(1+\frac{tN^2}{18dM^2}\right).
\end{gathered}
\tag{1}
$$

For measurable $E\subset\Omega$, define its contribution to that positive comparison by

$$
\mathcal C_t(E)=k_t(0)\int_E
e^{-2tdU(x)+F(x)}\det S_x^{-1/2}
\int_{SU(N)}e^{-|x-gx|^2/(4ht)}\,dg\,dx,
\qquad k_t(0)=(4\pi ht)^{-9d/2}.
\tag{2}
$$

The original physical heat trace, with the same constant proper color projection $P$, satisfies

$$
Z_{\Omega,P}(t)\le\mathcal C_t(\Omega)
=\mathcal C_t(E)+\mathcal C_t(\Omega\setminus E).
\tag{3}
$$

Thus a spatial estimate on (2) is used inside the original full-domain upper bound. It is not a Dirichlet-bracketing upper bound obtained by summing subdomain heat traces.

Let $m=16d$, $T_{ia}=\gamma_i\otimes\operatorname{ad}_{t_a}$ for trace-orthonormal color generators, and let $P_{\rm lin}$ be the Hilbert--Schmidt projection onto their complex linear span. The accepted [force Casimir theorem](core-sharp-force-casimir.md#actual-linear-thermal-generator) gives eigenvalue $50N$ on that span and gap $16N$ on the entire nonscalar matrix space. Orthogonal spectral splitting therefore proves

$$
\operatorname{Tr}G_x
\ge16N\left\|Q_x-\frac{\operatorname{Tr}Q_x}{m}I\right\|_{\rm HS}^2
+34N\|P_{\rm lin}Q_x\|_{\rm HS}^2.
\tag{4}
$$

This uses the exact eigenvalue only on the linear projection. It does not assign eigenvalue $50N$ to the nonlinear matrix $Q_x$.

Define

$$
\xi(x)=1-\left[\frac1m\operatorname{Tr}\operatorname{sech}(c\mathsf A_x)\right]^2,
\qquad
\zeta_{\rm lin}(x)=\frac{\|P_{\rm lin}Q_x\|_{\rm HS}^2}{m}.
\tag{5}
$$

The symbol basis satisfies $\operatorname{Tr}(T_{ia}T_{jb})=32N\delta_{ij}\delta_{ab}$. Differentiating the exact Gaussian partition function gives the useful spatial identity

$$
\partial_{ia}F=\frac c2\operatorname{Tr}\bigl[T_{ia}\tanh(c\mathsf A_x)\bigr],
\qquad
\boxed{\zeta_{\rm lin}(x)=\frac{|\nabla F(x)|^2}{128t^2d^2}.}
\tag{6}
$$

The symmetric $\operatorname{sech}$ part is orthogonal to the imaginary skew symbol basis. Projection onto $\mathsf A_x$ alone yields, with empirical spectral averaging denoted by $\mathbb E$,

$$
\begin{gathered}
\mu_1=\mathbb E a^2=2t^2|x|^2,
\qquad a\in\sigma(c\mathsf A_x),\\
\zeta_{\rm lin}(x)\ge\zeta(x):=
\frac{(\mathbb E[a\tanh a])^2}{\mu_1}
=\frac{\langle\Phi(x)\rangle_{\rho_x}^{\,2}}{32|x|^2},\qquad
\rho_x=\frac{e^{-2td\Phi(x)}}{Z_F(x,td)}.
\end{gathered}
\tag{7}
$$

Use zero for the ratios at $x=0$. The field mean in (7) belongs to the full Gibbs density. It is not the field mean of the separately constructed balanced eigenvector.

Combining (4) with the accepted bound $0\preceq G_x\preceq128NI_n$ and the same logarithmic chord estimate as in the preceding note gives

$$
\boxed{
\begin{gathered}
\operatorname{Tr}G_x\ge256Nd\,B(x),\qquad
B(x):=\xi(x)+\frac{17}{8}\zeta_{\rm lin}(x),\\
\det S_x^{-1/2}\le e^{-dB(x)\ell_N}.
\end{gathered}
}
\tag{8}
$$

This retains a spatial derivative of the actual thermal phase. Moment estimates will now evaluate it on the specific irreducible family, without optimizing a radius-only relaxation over the full core.

## Moment evaluation and transverse rank

Let $\mu_2=\mathbb E a^4$. The preceding [actual fourth-moment theorem](core-opposite-band-heat.md#a-moment-evaluation-using-the-actual-quartic-potential) gives

$$
\xi\ge2p-p^2,\qquad p=\frac{\mu_1^2}{2\mu_1+\mu_2}.
\tag{9}
$$

There is a complementary bound for (7). Since $\sinh u\ge u$ for $u\ge0$, one has $\tanh\sqrt s\ge\sqrt{s/(1+s)}$. Jensen under the probability weight $s/\mu_1$, with $s=a^2$, gives

$$
\mathbb E[a\tanh a]
\ge\mathbb E\frac{s}{\sqrt{1+s}}
\ge\frac{\mu_1^{3/2}}{\sqrt{\mu_1+\mu_2}},
\qquad
\boxed{B(x)\ge 2p-p^2+\frac{17}{8}\frac{\mu_1^2}{\mu_1+\mu_2}.}
\tag{10}
$$

For a tuple with scalar commutant, let $P_\perp$ be the orthogonal projection onto the $8d$-dimensional normal space to its gauge orbit. Removing all $d$ gauge tangent directions costs at most $128Nd$ in the trace of $G_x$. Consequently

$$
\begin{gathered}
\operatorname{Tr}(P_\perp G_xP_\perp)\ge128Nd(2B(x)-1),\\
\operatorname{rank}(P_\perp G_xP_\perp)\ge d(2B(x)-1),\\
\det\!\left[I_{\perp}+2ht\eta(P_\perp G_xP_\perp)|_{\perp}\right]^{-1/2}
\le e^{-d(B(x)-1/2)\ell_N}.
\end{gathered}
\tag{11}
$$

When a displayed lower bound is negative it may be replaced by zero, and the determinant bound may be replaced by one. A more concrete spectral count follows by bounding every normal eigenvalue by $128N$:

$$
\#\{\lambda(P_\perp G_xP_\perp)\ge32N\}
\ge d\left(\frac83B(x)-4\right)
\quad\text{whenever the right side is positive}.
\tag{12}
$$

Thus the endpoint gain is not exhausted by the gauge tangent directions. Equations (11)--(12) are linear normal-space statements; they do not replace the quotient volume form or supply a lower bound on the full kinetic operator.

## The retained Haar family and its fixed neighborhood

Use the [accepted irreducible construction](core-irreducible-fiber-inertia.md#native-convention-and-haar-tuple) with $r=9/5$. Four unitaries $U_1,\ldots,U_4\in U(N)$ give

$$
\begin{gathered}
X_{2j-1}=\frac r2\operatorname{Re}U_j,\qquad
X_{2j}=\frac r2\operatorname{Im}U_j,\qquad
y_i=\frac{X_i-\operatorname{tr}_N(X_i)I}{\sqrt N},\qquad y_9=0,\\
|y|\longrightarrow r,\qquad
\sqrt N\tau(y)\longrightarrow r,\qquad
U(y)\longrightarrow U_*:=\frac{3r^4}{8},\qquad
\mu_2(y)\longrightarrow6t^4r^4,\qquad
N\Lambda_y\ge gI,\quad g=\frac{81}{40}.
\end{gathered}
\tag{13}
$$

The original moment and expander results provide deterministic tolerances $a_N\downarrow0$ such that the set $\mathcal H_N$ of parameter tuples satisfying the scalar limits in (13) to accuracy $a_N$ and the displayed exact inertia gap has Haar probability tending to one. All limits used below are uniform on this defined good set. Let $\mathcal Y_N$ be its image in configuration space.

At the centers, (9)--(10) give, for $t=2$,

$$
p\ge\frac{324}{511}-o(1),\qquad
B(y)\ge\frac{585037161}{260337637}-o(1),\qquad
B(y)\ell_N\ge0.0615716507918\ldots-o(1)
\quad(M=2).
\tag{14}
$$

Now fix $\varepsilon=10^{-3}$ and retain the original domain by defining

$$
E_N=\Omega\cap\left\{z:
\exists y\in\mathcal Y_N,\quad
\sqrt N\,\tau(z-y)<\varepsilon\right\}.
\tag{15}
$$

The family is gauge invariant. The [uniform neighborhood theorem](core-irreducible-fiber-inertia.md#a-uniform-capped-neighborhood) gives scalar commutant, radius and cap below two, and normalized distance greater than one from every nontrivial block profile throughout this neighborhood for sufficiently large $N$. Thus these points satisfy the retained geometric restrictions; the intersection in (15) keeps any additional original-domain condition explicit.

Write $z=y+\Delta$. The cap perturbation implies $|\Delta|\le\varepsilon$. The fourth-moment cap estimate applied to $\Delta$ gives $\mu_2(\Delta)\le12t^4\varepsilon^4$. The normalized Schatten-four triangle inequality therefore proves, uniformly on $E_N$,

$$
\begin{gathered}
\liminf\mu_1(z)\ge u_-:=2t^2(r-\varepsilon)^2,\qquad
\limsup\mu_2(z)\le v_+:=t^4(6^{1/4}r+12^{1/4}\varepsilon)^4,\\
p_-:=\frac{u_-^2}{2u_-+v_+},\qquad
B_-:=2p_--p_-^2+\frac{17}{8}\frac{u_-^2}{u_-+v_+},\\
B(z)\ge B_--o(1),\qquad
\det S_z^{-1/2}\le e^{-(B_-\ell-o(1))d},\qquad
\ell=\log\left(1+\frac{t}{18M^2}\right).
\end{gathered}
\tag{16}
$$

At $t=M=2$, the defining expressions give

$$
\begin{gathered}
B_-=2.23847520658\ldots,\qquad
B_-\ell=0.0613319244060\ldots,\\
(B_--1/2)\ell=0.0476324373120\ldots,\qquad
\frac83B_--4=1.96926721757\ldots.
\end{gathered}
\tag{17}
$$

In particular, the fixed neighborhood retains an extensive normal determinant gain and at least $(1.9692672-o(1))d$ normal eigenvalues above $32N$.

## Covering the entire four-unitary family

The parameter map in (13) obeys the elementary Lipschitz bound

$$
|y(U)-y(V)|^2
\le\frac{r^2}{4N}\sum_{j=1}^4\|U_j-V_j\|_{\rm HS}^2
\le r^2\max_j\|U_j-V_j\|_{\rm op}^2.
\tag{18}
$$

Indeed real and imaginary parts are orthogonal for this sum of squared norms, and removing the scalar trace is an orthogonal projection.

Every unitary is $e^{iH}$ for Hermitian $H$ with $\|H\|_{\rm op}\le\pi$. Duhamel's formula gives $\|e^{iH}-e^{iK}\|_{\rm op}\le\|H-K\|_{\rm op}$. A maximal separated packing in the $N^2$-dimensional real Hermitian operator-norm ball therefore gives a $\delta$-net of $U(N)$ of cardinal at most $(1+2\pi/\delta)^{N^2}$: the disjoint radius-$\delta/2$ balls lie in the radius-$(\pi+\delta/2)$ ball, and norm-ball volumes scale by the $N^2$-th power.

Take $\delta=\varepsilon/r$ in each of the four factors. By (18), their image is a Euclidean $\varepsilon$-net for the full parameter family, including $\mathcal Y_N$. Since a native-cap $\varepsilon$ perturbation has Euclidean norm at most $\varepsilon$, it follows that

$$
\boxed{
\operatorname{Vol}E_N
\le\left(1+\frac{2\pi r}{\varepsilon}\right)^{4N^2}
\operatorname{Vol}B_{9d}(2\varepsilon).
}
\tag{19}
$$

The net centers need not belong to the good set: they are used only to cover its spatial neighborhood. The phase estimate below is applied to the actual points of $E_N$, each of which is close to a good center. No gauge quotient Jacobian or injectivity radius enters this ambient-volume estimate, and no extra orbit-cover factor is needed because the full parameter family is already invariant under simultaneous conjugation.

## Evaluating the original weighted contribution

The accepted quartic continuity estimate and (13) give, uniformly on $E_N$,

$$
\liminf U(z)\ge
U_-:=\left(\sqrt{U_*}-2r\varepsilon-\varepsilon^2\right)^2>0,
\qquad
\limsup |z|\le r+\varepsilon.
\tag{20}
$$

The full Gaussian thermal second moment gives the upper bound

$$
F(z)\le8d\log\left[2\cosh\bigl(\sqrt2t|z|\bigr)\right].
\tag{21}
$$

To see this directly, write $F$ as the sum of $8d$ terms $\log(2\cosh b_j)$ with average $b_j^2=2t^2|z|^2$. The function $s\mapsto\log(2\cosh\sqrt s)$ is concave because $\tanh u-u\operatorname{sech}^2u\ge0$, and Jensen gives (21). No thermal field mean is substituted for the scalar potential.

Drop only the nonnegative gauge-displacement penalty in (2). Combining (16), (19)--(21) with Stirling's formula yields the evaluated bound for the original comparison contribution:

$$
\boxed{
\begin{aligned}
\limsup_{N\to\infty}\frac1d\log\mathcal C_t(E_N)
\le{}&4\log\left(1+\frac{2\pi r}{\varepsilon}\right)
+\frac92\log\left(\frac{e(2\varepsilon)^2}{18t}\right)\\
&+8\log\left[2\cosh\bigl(\sqrt2t(r+\varepsilon)\bigr)\right]
-2tU_- -B_-\ell.
\end{aligned}
}
\tag{22}
$$

The first term pays all four unitary parameters. The second is the native free-kernel normalization times one Euclidean ball volume. The last line retains the actual quartic neighborhood estimate, the full thermal partition bound and the endpoint determinant.

For $r=9/5$, $t=M=2$ and $\varepsilon=10^{-3}$, the five contributions in (22) evaluate as

$$
\begin{gathered}
\text{parameter cover}=37.3340297032\ldots,\qquad
\text{kernel and volume}=-67.5573081089\ldots,\\
\text{thermal and quartic phase}=25.0629846623\ldots,\qquad
\text{endpoint determinant}=-0.0613319244\ldots,\\
\boxed{
\limsup_{N\to\infty}\frac1d\log\mathcal C_2(E_N)
\le-5.2216256677\ldots<-5.22.
}
\end{gathered}
\tag{23}
$$

The exact expression (22) with its stated parameters is the bound; decimals are its evaluation. This is a fixed-width neighborhood of a whole good four-unitary family, not only one selected orbit or a neighborhood shrinking like $N^{-1/2}$.

## Exact remaining deficit

Inserting (23) into the original-domain decomposition (3) gives

$$
\boxed{
Z_{\Omega,P}(2)
\le e^{-(5.22-o(1))d}
+\mathcal C_2(\Omega\setminus E_N).
}
\tag{24}
$$

No bound sufficient for the required core threshold is proved here for the second term. The good Haar family has large probability in its own four-unitary parameter measure, but that is not a statement that its fixed neighborhood exhausts the ambient retained core or captures an unknown source. Extending the volume argument to other geometric families requires paying their parameter entropy and retaining their actual quartic and thermal correlations.

The normal estimate (11) also leaves a separate interface: it concerns the finite-endpoint commutator matrix at each point. Turning it into a spatial uncertainty inequality would require control of its moving normal directions and the actual source or heat kernel. No such kinetic lower bound is inferred from its rank alone.

## Provenance

The unit entry was reread in full. Accepted inputs are the batch-98 physical endpoint determinant, the batch-83 force spectral decomposition, and the irreducible Haar construction with its actual moment and neighborhood estimates. The new results are the retained linear-force projection, its transverse consequence, uniform fixed-neighborhood determinant rate and complete four-unitary parameter-volume evaluation inside the original heat comparison. One focused helper checked the linear projection and moment constants; no helper tree was opened. The Markdown style skill remains applied. Work is confined to this research unit and temporary files, with no AGENTS2.md, other research unit, forum, shared metadata or commit.
