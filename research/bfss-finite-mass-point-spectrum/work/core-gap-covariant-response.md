# Core-gap covariant response

The actual complementary response has a positive metric decomposition that does not require its unweighted slow commutator to be small. It uses the positive operator $C^*C$ of the original minimal complementary charge. An exact parity reduction identifies the additional mixed-square term that a frozen calculation would miss. The complete odd and mixed branch has a corresponding identity in terms of the full physical Hamiltonian acting normally to the original Gaussian line.

There is also a convergent actual Sylvester construction on a low spectral window of the global canonical slow charge. Its column lies in the original minimal domain, and its retained Dirichlet residual is exponentially small on an interior source. The construction uses $C^\dagger$ and $C^*C$ as operators; it does not quantize a frozen full inverse. Two explicit operator calculations explain why an unweighted response-commutator bound and an unrestricted bounded Sylvester inverse are unnecessarily strong or false general targets.

These are fifty-second-batch results. The [normal-response construction](core-gap-normal-response.md) and its accepted predecessors are inputs, not re-audited. The returned covariant source is not yet bounded at canonical mass order. The original point-spectrum problem remains open.

## Setting

Use

$$
h=(N^2-1)^{-1},\qquad s^2=(N^2-1)/N,
\qquad\lambda=hs,\qquad N=k+\ell,\quad k\le K.
\tag{1}
$$

The true component gap, slow support and force-width constants are fixed. On the accepted buffered tube, retain the complete physical charge

$$
D=F+G,\qquad F=E+R_{\rm der},\qquad
G=D_s+Z,\qquad Z=R_{\rm curv}+h\mathcal C_v.
\tag{2}
$$

The density correction remains in $\mathcal C_v$. Fast parity $\Gamma$ anticommutes with $F$ and commutes with $G$. The original even neutral cut section is $J=J_R$, with $P=JJ^*$ and $Q=1-P$. All Hilbert spaces and inherited domains are the original residual-Gauss spaces. Write

$$
A_0=J^*DJ=D_s+W,\qquad B=QDJ=B_{\rm e}+B_{\rm o},
\qquad R=J^*D|_{\mathcal F_Q},\qquad
C=QD|_{\mathcal F_Q},
\tag{3}
$$

where $B_{\rm e}=QGJ$ is bounded by $C\sqrt h$, while $B_{\rm o}=QFJ$ contains a slow derivative. The domain $\mathcal F_Q=\mathcal F\cap Q\mathcal H$ is the original minimal Dirichlet charge domain. The accepted estimates give

$$
\|Cw\|\ge\gamma\|w\|,\qquad
\gamma=c_0\sqrt\lambda,\qquad
\|Rw\|\le a_N\|Cw\|,\qquad a_N\le Cs^{-1/2}.
\tag{4}
$$

The closed symmetric operator $C$ is injective with closed range. Let $\Pi$ be its range projection. The actual Schur charge and its range defect are

$$
T=RC^\dagger,\qquad S_0=A_0-TB,\qquad
d=(1-\Pi)B,
\qquad \|T\|\le Cs^{-1/2}.
\tag{5}
$$

For an actual $u=J\eta+w$, the accepted comparison is
$\|S_0\eta\|^2+\|d\eta\|^2\le(1+O(s^{-1}))q[u]$.
No self-adjointness or surjectivity of $C$ is assumed below.

## Why the bare response commutator is too strong

An exact finite-dimensional model separates a large response commutator from a harmless returned metric. Let the slow space be $\mathbb C^2$ and the complement be $\mathbb C^2_{\rm f}\otimes\mathbb C^2_{\rm s}$. Set

$$
\begin{gathered}
\Gamma=\sigma_z\otimes I,\qquad
F=m\sigma_x\otimes I,\qquad
G=t\sigma_z\otimes\sigma_z,\qquad D_s=t\sigma_z,\\
N=\sqrt h\,e_+\otimes\sigma_x,\qquad
m^2=\lambda,\qquad \sigma_z e_+=e_+.
\end{gathered}
\tag{6}
$$

Here $C=F+G$ is self-adjoint and $C^2=(\lambda+t^2)I$. The source is fast even and linear in a slow Clifford generator. Adjoining a slow block $A_0=D_s$ and off-diagonal blocks $N,N^*$ gives a symmetric complete block charge. This is an exact operator test of a proposed general estimate, not a BFSS counterexample.

For $U=C^{-1}N$, direct multiplication gives

$$
\begin{aligned}
\mathcal R_U=GU-UD_s
&=\frac{2t^2}{\lambda+t^2}N,\\
K_{\rm ee}=N^*U
&=-\frac{h}{\lambda+t^2}D_s,\\
D_s-K_{\rm ee}
&=\left(I+\frac{h}{\lambda+t^2}\right)D_s.
\end{aligned}
\tag{7}
$$

At $t^2=\lambda$, the norm of $\mathcal R_U$ is $\sqrt h$, although the complete return is a positive metric of size $O(s^{-1})$ times $D_s$. The actual signed metric of the preceding note is, in this model,

$$
U^*\Gamma U=\frac{h(t^2-\lambda)}{(\lambda+t^2)^2}I,
\qquad
U^*\Gamma\mathcal R_U
=-\frac{2ht^2}{(\lambda+t^2)^2}D_s.
\tag{8}
$$

Thus part of what that decomposition calls a returned commutator is another slow metric. In fact the relative bound
$\|\mathcal R_U\eta\|\le s^{-1/2}\|D_s\eta\|$
holds for every $t$, since $2x^2/(1+x^2)\le |x|$. The unweighted smallness target in the preceding note was sufficient, not necessary. The appropriate actual target permits a metric or a relative canonical-charge term.

## Positive metric from the actual normal operator

Let

$$
H_C=C^*C\ge\gamma^2I.
\tag{9}
$$

This is the positive self-adjoint operator associated with the closed form $\|Cw\|^2$ on $\mathcal F_Q$. It is not $C^2$ with an unstated boundary domain. Polar decomposition gives the bounded extension

$$
C^\dagger=H_C^{-1}C^*.
\tag{10}
$$

Define the actual even-source metric

$$
L_{\rm e}=B_{\rm e}^*H_C^{-1}B_{\rm e}\ge0,
\qquad \|L_{\rm e}\|\le C/s.
\tag{11}
$$

On the compact inherited slow core, $B_{\rm e}\eta$ is smooth and in the required local adjoint domain. Define the covariant anticommutator source

$$
\mathcal A_{\rm e}=G_QB_{\rm e}+B_{\rm e}D_s,
\qquad G_Q=QGQ,\quad F_Q=QFQ.
\tag{12}
$$

Using (10), with its indicated ordering, gives the exact actual identity

$$
\boxed{
K_{\rm ee}=B_{\rm e}^*C^\dagger B_{\rm e}
=-L_{\rm e}D_s
+B_{\rm e}^*H_C^{-1}
\left(F_QB_{\rm e}+\mathcal A_{\rm e}\right).
}
\tag{13}
$$

Consequently the complete Schur charge is

$$
\boxed{
S_0=(I+L_{\rm e})D_s+W
-B_{\rm e}^*H_C^{-1}(F_QB_{\rm e}+\mathcal A_{\rm e})
-K_{\rm rest},
}
\tag{14}
$$

where the unchanged odd and mixed return is

$$
K_{\rm rest}=R_{\rm e}C^\dagger B_{\rm o}
+R_{\rm o}C^\dagger B_{\rm e}
+R_{\rm o}C^\dagger B_{\rm o}.
$$

The metric $I+L_{\rm e}\ge I$ is an actual operator. In (6), $\mathcal A_{\rm e}=0$ and parity removes the $F_QB_{\rm e}$ return, reproducing (7) directly. Equation (13) does not commute $H_C^{-1}$ with slow Clifford generators or use a frozen Gram matrix. Its unbounded source factors have their compact-core or weak-form meaning; (13) is not a uniform norm estimate on those factors.

There is an exact Hamiltonian-transport expression for (12). Since $J^*GJ=D_s+W$ and $QJ=0$,

$$
\boxed{
\mathcal A_{\rm e}=QG^2J-B_{\rm e}W
=Q\left([D_s^2,J]+\{D_s,Z\}J+Z^2J\right)-B_{\rm e}W.
}
\tag{15}
$$

All terms in this identity are retained. In particular $D_s^2$ on the fast-valued column has its original slow Gauss term. The full constraint is the sum of slow and fast generators; it does not authorize setting the slow generator separately to zero on $J\eta$.

## Two centered source estimates

Two individual contributions in (15) already have mass-compatible actual returns. With $d_c=k\ell$, the original cut Gaussian obeys

$$
\boxed{
\|Q\Delta_bJ\|\le CN\sqrt{d_c}+Ce^{-cN},\qquad
\|QZ^2J\|\le Ch^2N\sqrt{d_c}+Ce^{-cN}.
}
\tag{15a}
$$

Polynomial prefactors in the cut-section error are absorbed by reducing $c$. These are bounds on actual multiplication columns over the bounded true-gap slow region. They impose no occupation restriction on the complementary response.

For the first estimate, use the fixed fast dilation and the accepted Gaussian covariance and polar formulas. A vacuum derivative is a scalar phase plus two-boson or two-fermion creation. Its pair coefficient is a fixed finite sum, or bounded coefficient integral, of $UT_aV$, where $T_a=i\operatorname{ad}(q_a)|_{\operatorname{Hom}(\mathbb C^\ell,\mathbb C^k)}$. Its phase coefficients are corresponding traces of one insertion. After differentiating again and summing the slow index, the surviving normal terms have degree two or four. The accepted exact contractions give

$$
\begin{aligned}
\left\|\sum_a UT_aVT_aZ_0\right\|_{\rm HS}&\le CN\sqrt{d_c},\\
\left\|\sum_a(UT_aV)\otimes(Y_0T_aZ_0)\right\|_{\rm HS}&\le Cd_c,\\
\left\|\sum_aT_a\operatorname{Tr}(T_aZ_0)\right\|_{\rm HS}&\le N\|Z_0\|_{\rm HS}.
\end{aligned}
\tag{15b}
$$

The coefficient matrices in these formulas are uniformly bounded; resolvent representations preserve the estimates under their convergent integrals. The scalar phase derivative, normalization derivative and annihilation/creation vacuum contraction are removed by $Q$. Fixed creation degree converts the tensor bounds into vacuum column bounds with fixed constants. This proves the first part of (15a). Slow derivatives of the radial fast cutoff and its normalization have the accepted exponentially small tails.

The second estimate requires keeping the slow Clifford bilinear in a product of fast quadratics. The relevant finite-dimensional color bound is

$$
\left\|\sum_a\theta_a\otimes q_a\right\|\le C\sqrt n
\tag{15c}
$$

for an orthonormal Hermitian basis of $\mathfrak{su}(n)$ in the fundamental or antifundamental representation, with $\{\theta_a,\theta_b\}=\delta_{ab}$. Here is a dimension-explicit proof. The Clifford spin generators of the adjoint action are
$S_c=-(i/2)\sum_{a,b}f_{cab}\theta_a\theta_b$.
For $M=\sum_a\theta_aq_a$, Clifford multiplication gives

$$
M^2=\tfrac12C_{\rm fund}I-\sum_cS_cq_c,
\qquad
\sum_cS_cq_c=\tfrac12(C_{S\otimes{\rm fund}}-C_S-C_{\rm fund}).
\tag{15d}
$$

In an adjoint root-plane basis, a Clifford spin weight is one half of a signed sum of positive roots. Every weight coordinate, including each irreducible highest-weight coordinate $\mu_i$, therefore has absolute value at most $(n-1)/2$. Tensoring an irreducible representation with the fundamental adds a single defining weight $\varepsilon_i$ when the result is dominant; in highest-weight diagrams this is the one-box tensor rule. Since $\rho_i=O(n)$ and $C_{\rm fund}=O(n)$, each resulting Casimir difference is

$$
C(\mu+\varepsilon_i)-C(\mu)-C_{\rm fund}
=2\langle\mu+\rho,\varepsilon_i\rangle
+|\varepsilon_i|^2-C_{\rm fund}=O(n).
$$

The antifundamental uses $-\varepsilon_i$ and has the same bound. Thus (15d) bounds $M^2$ by $Cn$ on every summand, proving (15c). Spectator Clifford factors do not change it. Applying this to the two rectangular color actions, and adding the bounded relative-center action for $k\le K$, gives

$$
\left\|\sum_a\theta_aT_a\right\|\le C_K\sqrt N.
\tag{15e}
$$

It also holds for fixed sums or bounded coefficient integrals of $UT_aV$, when $U,V$ act on fast one-particle and fixed auxiliary indices and commute with the slow Clifford algebra: they factor outside the contraction in (15e).

In the actual scaled charge, $Z=hV$ with $V=\sum_a\theta_aV_a$ and each $V_a$ a fast boson or fermion quadratic. The curvature coefficient has one rectangular adjoint insertion $T_a$; the cubic density/spin coefficient has the same insertion with bounded $K_e^{-1}$ factors. Passing to Gaussian normal coordinates preserves the fixed sum or integral structure $UT_aV$. No coefficient used in (15e) acquires a slow Clifford factor in this step.

Normally order

$$
V=\alpha+\mathsf L+\mathsf P+\mathsf P^*,
\qquad
\alpha=\sum_a\theta_a\mu_a,\qquad
\mathsf P=\sum_a\theta_aP_a,
$$

where $\mathsf L$ is number preserving and annihilates the vacuum, and $P_a$ contains only creation pairs. Removing the vacuum component after squaring leaves exactly

$$
QV^2J=(\{\alpha,\mathsf P\}+\mathsf L\mathsf P+\mathsf P^2)J.
\tag{15f}
$$

The first term is $\sum_a\mu_aP_a$; its trace/pair contraction is bounded by $CN\sqrt{d_c}$ using (15b). For the second, the operator-valued one-particle matrices of $\mathsf L$ and $\mathsf P$ each have norm at most $C\sqrt N$ by (15e). Contracting a number-preserving leg against a creation leg gives products of those matrices. Reversing slow Clifford order adds only $\sum_a A_aB_a$, whose matrix norm is $O(N)$ by $\sum_aT_a^2=NI$ and the bounded word estimate. Each resulting pair matrix therefore has operator norm $O(N)$ on one-particle space tensored with slow spin. If its one-particle dimension is $d\le Cd_c$, then for any slow spin vector $\zeta$,

$$
\sum_{i,j}\|K_{ij}\zeta\|^2
=\sum_j\|K(e_j\otimes\zeta)\|^2
\le d\|K\|^2\|\zeta\|^2.
$$

Its vacuum pair action is thus bounded by $CN\sqrt{d_c}$, including the slow-bilinear quadratic contribution. Finally all pure boson or fermion creation pairs commute as even operators. Consequently $\mathsf P^2=\tfrac12\sum_aP_a^2$, and the four-creation tensor bound in (15b) gives $Cd_c$. This proves the second estimate in (15a); multiplication by the radial cutoff changes it only by the stated Gaussian tail.

Because $d_c\le C_KN$,

$$
h^2N\sqrt{d_c}\le C\sqrt h\,\lambda,
\qquad
\|B_{\rm e}^*H_C^{-1}\|\le C\sqrt h/\lambda.
$$

The centered Laplacian term in the scalar kinetic part of $[D_s^2,J]$ and the static square therefore have the actual returned estimates

$$
\boxed{
\|B_{\rm e}^*H_C^{-1}h^2Q\Delta_bJ\|
+\|B_{\rm e}^*H_C^{-1}QZ^2J\|
\le Ch+Ce^{-cN}.
}
\tag{15g}
$$

Their individual squared scale is $h^2$. The first-order transport and Gauss part of $[D_s^2,J]$, the whole $\{D_s,Z\}J$, and the remaining ordered source are not removed by (15g). In particular this estimate on $QZ^2J$ does not assert that the response-space term $U^*ZU$ from the preceding note is separately small.

## Exact parity reduction of the normal inverse

The odd term in (13) cannot be discarded merely because $B_{\rm e}$ is even. The actual $H_C^{-1}$ need not commute with fast parity. This issue can be isolated without a symbol expansion.

Write $\pi_{\rm e,o}=(I\pm\Gamma)/2$. On the even and odd inherited form domains, respectively, the diagonal forms of $H_C$ are

$$
\mathfrak h_{\rm e,o}[x]=\|F_Qx\|^2+\|G_Qx\|^2,
\qquad \mathfrak h_{\rm e,o}[x]\ge\gamma^2\|x\|^2.
\tag{16}
$$

Let $H_{\rm e},H_{\rm o}$ be their positive operators. The off-diagonal form $V_{\rm eo}$ is specified by the cross pairing

$$
\mathfrak v(x_{\rm e},y_{\rm o})
=\langle F_Qx_{\rm e},G_Qy_{\rm o}\rangle
+\langle G_Qx_{\rm e},F_Qy_{\rm o}\rangle.
\tag{17}
$$

This is the actual mixed square, including derivative and static terms. Set

$$
E_{\rm ee}=\pi_{\rm e}H_C^{-1}\pi_{\rm e},\qquad
E_{\rm eo}=\pi_{\rm e}H_C^{-1}\pi_{\rm o}.
$$

Solving the odd variational equation first gives

$$
E_{\rm eo}=-E_{\rm ee}V_{\rm eo}H_{\rm o}^{-1}
\tag{18}
$$

in the form-dual sense. More explicitly, if $x=H_C^{-1}(f_{\rm e}+f_{\rm o})$, its odd equation gives
$x_{\rm o}=H_{\rm o}^{-1}f_{\rm o}-H_{\rm o}^{-1}V_{\rm oe}x_{\rm e}$;
substitution in the even equation proves (18). The inverse of the resulting positive Schur operator can equivalently be defined as $E_{\rm ee}$. This avoids imposing an unsupported operator domain on $V_{\rm eo}$.

Both $\mathcal A_{\rm e}$ and $B_{\rm e}$ are even, while $F_QB_{\rm e}$ is odd. Therefore the returned source in (13) is exactly

$$
\boxed{
B_{\rm e}^*E_{\rm ee}
\left(\mathcal A_{\rm e}
-V_{\rm eo}H_{\rm o}^{-1}F_QB_{\rm e}\right).
}
\tag{19}
$$

Products involving $V_{\rm eo}$ in (18)--(19) are variational products, not newly asserted bounded $L^2$ multipliers. This formula states precisely which mixed-square correction accompanies the actual covariant source. Frozen anticommutation sets its analogue to zero at a phase point; it does not remove (17) from the physical operator.

## Complete odd and mixed response

There is a useful exact version for the full source $B$, even though its odd part is differential. By (4),

$$
Y=RH_C^{-1/2}
\tag{20}
$$

extends to a bounded map with $\|Y\|\le a_N$. Its adjoint is the weak extension of $H_C^{-1/2}B$. Define

$$
L_B=YY^*\ge0,\qquad \|L_B\|\le C/s.
\tag{21}
$$

On the inherited core this is $RH_C^{-1}B$. If $C=V H_C^{1/2}$ is its polar decomposition, then $V^*V=I$ and $T=YV^*$. Thus

$$
L_B=TT^*.
\tag{22}
$$

This is the same positive slow-target metric appearing in the accepted Hamiltonian Schur form. Its boundedness here follows from the complete row estimate, without incorrectly treating $B_{\rm o}$ as a bounded source before smoothing.

Let $H_D=D^*D$ be the full physical Hamiltonian associated with the minimal charge form. On the compact inherited slow core, direct block multiplication gives

$$
C^*B=QH_DJ-B(D_s+W).
\tag{23}
$$

The identity also specifies its distributional continuation. On this core $DJ\eta$ is again a valid local test vector, so no extra first-order self-adjoint boundary realization has been inserted. Equations (10), (21), and (23) yield

$$
\boxed{
S_0=(I+L_B)(D_s+W)-RH_C^{-1}QH_DJ.
}
\tag{24}
$$

Every original odd and mixed term is included in (24). The term $QH_DJ$ is the actual normal Hamiltonian column, including all density and Gauss contributions. This identity neither replaces it by a frozen force nor claims it to be small. The original range equation $d=(1-\Pi)B$ remains necessary; (24) has not made $C$ onto.

For example, a sufficient remaining estimate on the actual coefficient domain would be

$$
\left\|(I+L_B)^{-1}RH_C^{-1}QH_DJ\eta\right\|
\le a\|D_s\eta\|+Ch\|\eta\|,
\qquad a<1
\tag{25}
$$

with enough room to absorb the accepted small relative diagonal $W$. Combined with (5), this would give the desired canonical energy comparison. No estimate of the strength (25) is established here. Equations (19) and (24) give two actual formulations of what must be controlled after the positive metric has been extracted.

## Canonical spectral window

Let $S$ denote the global self-adjoint physical canonical slow charge, with both blocks and the free relative center. This is distinct from imposing a slow Dirichlet boundary on the actual tube. Its realization can be justified for each fixed $N$: the selected kinetic Clifford symbol is elliptic, its Hermitian polynomial potential is locally bounded, and a maximal-domain deficiency vector has local $H^1$ regularity. Test it against invariant radial cutoffs with $\|[S,\chi_R]\|\le Ch/R$. The imaginary-part identity forces the deficiency vector to vanish as $R\to\infty$. Compact-group averaging gives the invariant core, and equivariance makes the physical Gauss space reducing. No uniform regularity constant from this argument is used below.

Let $\mathcal N$ be a bounded physical column into $Q\mathcal H$, with

$$
\|\mathcal N\|\le\beta,
\tag{26}
$$

whose output is supported in an interior set $U_0$ with the accepted fast and slow buffers. The immediate example is $\mathcal N=B_{\rm e}\chi$, where $\chi$ is a smooth invariant slow cutoff compactly inside the true-gap region; then $\beta\le C\sqrt h$. Localization is on the output side before the nonlocal canonical spectral projection is applied on the input side.

Fix $0<\rho<1$. The buffered adjoint-domain estimate extends uniformly to

$$
f\in\ker(C^*-\bar z),\qquad |z|\le\rho\gamma.
$$

To retain the correct domain, use the accepted self-adjoint block-diagonal completion and an invariant compact product cutoff $\zeta$ whose fast plateau contains the full support of $J$. Then $[\zeta,P]=0$, and dual testing gives

$$
D_{\rm diag}(\zeta f)=\bar z\,\zeta f+Q[D,\zeta]f.
\tag{27}
$$

The right side is in $L^2$, so the completion's $H^1$ domain places $\zeta f$ in $\mathcal F_Q$. Its exact local equation and (4) give

$$
(1-\rho)\gamma\|\zeta f\|
\le Ch\||\nabla\zeta|f\|.
\tag{28}
$$

Choose nested cutoffs with thickness $A h/((1-\rho)\gamma)$ for a sufficiently large fixed $A$. Each layer reduces the interior norm by at least one half. The force-width buffer accommodates a number of layers bounded below by a fixed multiple of
$s^{-3/2}\gamma/h\asymp s$.
Thus

$$
\boxed{
\|1_{U_0}f\|\le C_\rho e^{-c_\rho s}\|f\|,
\qquad |z|\le\rho\gamma.
}
\tag{29}
$$

The argument never assumes $Df\in L^2$ before localization. Its fixed-$N$ domain constants disappear before (28).

## Actual square-based Sylvester column

Put $A_C=H_C^{-1}$. Symmetry of $C$ and (10) give
$A_CCw=C^\dagger w$ on $\operatorname{Dom}C$.
For $|z|<\gamma$ define

$$
\mathcal T(z)=(I-z^2A_C)^{-1}(C^\dagger+zA_C).
\tag{30}
$$

This is analytic into the graph domain of $C$. Polar decomposition bounds its series terms by

$$
\|A_C^nC^\dagger\|\le\gamma^{-2n-1},\quad
\|CA_C^nC^\dagger\|\le\gamma^{-2n},\quad
\|CA_C^{n+1}\|\le\gamma^{-2n-1}.
$$

Moreover

$$
\mathcal T(z)(C-z)w=w,
\qquad
\|\mathcal T(z)\|\le(\gamma-|z|)^{-1},
\qquad
\|C\mathcal T(z)\|\le(1-|z|/\gamma)^{-1}.
\tag{31}
$$

The first equation follows from
$(C^\dagger+zA_C)(C-z)w=(I-z^2A_C)w$.
It is a left-inverse statement on the actual minimal domain. Define the retained right residual

$$
\mathcal D(z)=I-(C-z)\mathcal T(z).
\tag{32}
$$

It satisfies $\mathcal D(z)(C-z)=0$, hence

$$
\operatorname{Ran}\mathcal D(z)^*
\subset\ker(C^*-\bar z),\qquad
\|\mathcal D(z)\|\le 2/(1-\rho)
\quad (|z|\le\rho\gamma).
\tag{33}
$$

The source support and (29) therefore imply, by duality,

$$
\sup_{|z|\le\rho\gamma}\|\mathcal D(z)\mathcal N\|
\le C_\rho e^{-c_\rho s}\beta.
\tag{34}
$$

No exact range assumption on $\mathcal N$ was needed.

Choose $0<a<\rho\gamma$, put $E_a=1_{[-a,a]}(S)$, and define

$$
\boxed{
X=-\sum_{n\ge0}
\left(A_C^nC^\dagger\mathcal N S^{2n}
+A_C^{n+1}\mathcal N S^{2n+1}\right)E_a.
}
\tag{35}
$$

No coefficient is commuted through $S$. Since $\|S^jE_a\|\le a^j$, the series converges in operator norm and in the graph norm of $C$, with

$$
\|X\|\le\frac\beta{\gamma-a},\qquad
\|CX\|\le\frac\beta{1-a/\gamma},\qquad XE_a=X.
\tag{36}
$$

Write $\mathcal D(z)\mathcal N=\sum_{j\ge0}d_jz^j$. Cauchy's estimate in (34) gives
$\|d_j\|\le C_\rho e^{-c_\rho s}\beta(\rho\gamma)^{-j}$.
Expanding (32) with the ordering in (35) proves

$$
\boxed{
CX-XS=-\mathcal N E_a+\mathcal R,
\qquad
\mathcal R=\sum_{j\ge0}d_jS^jE_a,
\qquad
\|\mathcal R\|
\le\frac{C_\rho e^{-c_\rho s}\beta}{1-a/(\rho\gamma)}.
}
\tag{37}
$$

Here $XS$ means its bounded extension $XSE_a$. Thus (37) is an actual operator equation with a minimal-domain column. For $\beta=O(\sqrt h)$ and fixed $a/\gamma<\rho$, its correction has norm $O(s^{-1/2})$.

The corresponding square equation is valid without assigning $\mathcal N$ an adjoint domain. For $w\in\mathcal F_Q$,

$$
\begin{aligned}
\langle Cw,CX\eta\rangle-\langle w,XS^2\eta\rangle
={}&-\langle Cw,\mathcal N E_a\eta\rangle
-\langle w,\mathcal N SE_a\eta\rangle.
\end{aligned}
\tag{38}
$$

This is the form meaning of
$H_CX-XS^2=-C^*\mathcal N E_a-\mathcal N SE_a$.
Substituting (37) gives $C^*\mathcal R+\mathcal R S=0$ in the corresponding weak adjoint-domain sense. The actual residual is retained; neither $C^2$ nor a boundary-free inverse was substituted for $H_C$.

## Full source and slow cutoff on the low window

The old odd source can also be included in this construction, using its actual graph bound. For a physical canonical coefficient $\eta$ compactly supported in the true-gap region,

$$
\boxed{
\|B_{\rm o}\eta\|^2
\le C\frac hs\left(N\|S\eta\|^2+\|\eta\|^2\right).
}
\tag{38a}
$$

To see the scope of this estimate, apply the accepted fixed-window derivative-remainder estimate to the actual supported vector $J\eta$. The uncut Gaussian is in the lowest oscillator window; the radial cut section differs by an exponentially small Gaussian tail in all the finitely many weighted derivatives used in that estimate. The latter errors have polynomial canonical-graph bounds and can be absorbed. The fast-charge part of $FJ$ is likewise exponentially small. Therefore

$$
\|B_{\rm o}\eta\|^2
\le C\frac hs\left(Nq[J\eta]+\|\eta\|^2\right)
+Ce^{-cN}\left(\|S\eta\|^2+\|\eta\|^2\right).
$$

Fast parity gives the exact split
$q[J\eta]=\|GJ\eta\|^2+\|B_{\rm o}\eta\|^2$,
because $FJ$ has zero even-line component. The bounded columns $W,B_{\rm e}$ imply
$\|GJ\eta\|^2\le C(\|S\eta\|^2+h\|\eta\|^2)$.
Absorbing the coefficient $ChN/s=o(1)$ of $\|B_{\rm o}\eta\|^2$ proves (38a). This argument uses the complete physical form of $J\eta$ and the accepted fixed fast window; it does not apply a vacuum covariance to an unrelated slow derivative vector.

Choose a real invariant $0\le\chi\le1$ compactly inside the true-gap region, with dimension-independent first derivative bound and with the buffered support required above. For $a$ a fixed fraction of $\gamma$,

$$
\|S\chi E_a\|\le a+Ch,
\qquad
\|B_{\rm o}\chi E_a\|\le C\sqrt{h/s},
\qquad
\|B\chi E_a\|\le C\sqrt h.
\tag{38b}
$$

Here $[S,\chi]$ is the ordinary first-order cutoff multiplier of norm $O(h)$. Equation (38a) gives the second inequality because $Na^2\le CN\lambda=O(s^{-1})$. These are actual physical canonical estimates. In particular the bounded source

$$
\mathcal N=B\chi E_a
\tag{38c}
$$

includes the derivative of $\chi$ in its odd part and has interior output support, despite the nonlocal projection on its input. Use this $\mathcal N$ in (35). Its right factor $E_a$ commutes with the powers of $S$, so (37) cancels the entire original complementary source. With

$$
I_a=J\chi E_a+X,
\tag{38d}
$$

the exact full residual rows are

$$
\boxed{
\begin{aligned}
Q(DI_a-I_aS)&=\mathcal R,\\
J^*(DI_a-I_aS)&=[S,\chi]E_a+W\chi E_a+RX.
\end{aligned}
}
\tag{38e}
$$

Both summands of $I_a$ take values in the original minimal domain. Local regularity of the global canonical spectral window, followed by multiplication by $\chi$ and the smooth cut Gaussian, justifies the first summand; graph convergence already justifies the second. Equivariance preserves the original Gauss law. No odd or mixed branch has been removed from $X$.

The accepted diagonal estimate gives
$\|W\chi E_a\|^2\le Ch^2N(a^2+h^2)+Ch^2\le Ch^2$.
Thus the first two slow-row terms in (38e) have norm $O(h)$. The generic bound on the remaining return is only

$$
\|RX\|\le a_N\|CX\|\le C\sqrt{h/s}.
\tag{38f}
$$

The full complementary equation has been solved up to the exponentially small true boundary residual, but the slow return is still above mass order. Neither (38e) nor the positive metric identity has proved the cancellation needed to improve (38f).

The low window retains most of the already localized actual coefficient. Extend such an $\eta$ by zero to the global physical slow space. With $\mathcal Q=q[u]$ and $\mathcal M=\|u\|^2$, the accepted canonical estimate gives

$$
\|(1-E_a)\eta\|^2
\le a^{-2}\|S\eta\|^2
\le C\left(\frac{\mathcal Q}{\lambda}+\frac{\mathcal M}{s^2}\right).
\tag{38g}
$$

If $\chi\eta=\eta$, leakage of $E_a\eta$ past that cutoff is bounded by the same tail. There is no asserted global inverse of $\chi E_a$. This observation makes the actual low-window construction applicable to captured coefficients without converting it into a canonical mass comparison.

## Fixed-phase resonance of an operator Sylvester equation

The restriction to a low canonical spectral window has substantive content even when the allowed scaled momentum region is compact. A one-dimensional exact operator model demonstrates the obstruction to a generic bounded extension.

On $L^2(\mathbb R)$ take $p=-ih\partial_b$, a slow Clifford matrix $\sigma_z$, and

$$
S=\sigma_z p,\qquad
C=m\sigma_x\otimes I+\sigma_z\otimes\sigma_z p,
\qquad
\mathcal N=\beta e^{i\kappa b}e_+\otimes\sigma_z,
\qquad m^2=\lambda.
\tag{39}
$$

Here $\kappa>0$ is fixed. The complement has its self-adjoint $H^1$ domain, no cokernel, and $C^2=m^2+p^2\ge m^2$. Fast parity and fast/slow anticommutation hold exactly. The gauge representation is trivial. This tests an operator construction, not the BFSS color structure or its point spectrum.

Put $q=h\kappa$ and restrict the slow spin to $\sigma_z=+1$. The source shifts physical momentum from $p$ to $p+q$. At

$$
p_*=-\frac{m^2+q^2}{2q},
\qquad
p_*^2=m^2+(p_*+q)^2,
\tag{40}
$$

the target eigenvalue $p_*$ equals the negative complementary eigenvalue at momentum $p_*+q$. A corresponding normalized fast eigenvector $v_*$ has nonzero source overlap

$$
|\langle v_*,e_+\rangle|
=\frac m{\sqrt{m^2+q^2}}.
\tag{41}
$$

Suppose a bounded $X$ solved $CX-XS=-\mathcal N$ on a common differential core. Choose a normalized smooth Fourier packet $f_\delta$ supported within $\delta$ of $p_*$, and let $g_\delta$ be its momentum shift by $q$ with fast spin $v_*$. Then

$$
\|(S-p_*)f_\delta\|\le\delta,
\qquad
\|(C-p_*)g_\delta\|\le\delta.
$$

Testing the Sylvester equation between these packets gives

$$
\beta\frac m{\sqrt{m^2+q^2}}
\le 2\delta\|X\|,
\tag{42}
$$

which is impossible as $\delta\downarrow0$. The argument does not assume $X$ is a Fourier multiplier. In the present normalization,

$$
\frac{p_*}{s}=-\frac1{2\kappa}-\frac{h\kappa}{2s}.
\tag{43}
$$

Thus this resonance remains in a fixed compact scaled-momentum region. Comparing frozen matrices at the same momentum misses the transfer by the actual source. The low window in (35), of size $O(\sqrt\lambda)$ in physical canonical charge, excludes it. Additional BFSS structure could permit a stronger graph estimate, but a generic full-phase bounded Sylvester lemma cannot follow from the gap and parity alone.

## Remaining comparison and source record

The closed new actual results are the positive normal metric (13), its covariant Hamiltonian source (15), the two centered $O(h)$ returns (15g), the variational parity correction (19), the complete odd/mixed identity (24), and the minimal-domain low-window Sylvester construction (35)--(38e). The latter includes the old odd source through (38a), leaving the returned slow row (38f) open. The finite model (6)--(8) shows why a large unweighted response commutator can be harmless; the differential model (39)--(43) shows why an unrestricted bounded Sylvester construction requires more than the accepted gap.

The missing estimate is on the returned covariant source, for example (25), or on the remaining slow row of an actual corrected column. No canonical bound of order $q[u]+h^2\|u\|^2$ or $q[u]+h\lambda\|u\|^2$, positive observed mass, or canonical child spectral atom is claimed.

The accepted inputs are this unit's [capture estimate](core-gap-capture.md), [effective-charge estimate](core-gap-effective-charge.md), [mass-comparison construction](core-gap-mass-comparison.md), and [normal-response construction](core-gap-normal-response.md). The unit ENTRY was reread in full. Two existing helpers supplied complementary actual normal-response and operator-Sylvester derivations, recorded temporarily in `/tmp/bfss-batch52-covariant-response.md` and `/tmp/bfss-batch52-operator-sylvester.md`; no further agent was spawned.

No external literature, external research unit, partner-local or partner-linked derivation, excluded batch-30 material, or forum exchange was used. No new numerical or spectral computation was performed. The examples and constants above follow from the displayed exact matrix, Fourier, variational, and operator calculations. Only this new research note is changed by this task; accepted notes and status files are not edited.

## Fifty-third-batch continuation

The [returned-transport theorem](core-gap-returned-transport.md) controls the actual directional source and complete parity mixed-square inverse, improving the canonical floor to $h/s^2\asymp h^{3/2}$. Its finite low-window return has a tail below mass order and an interior positive-metric interface. The remaining normal Hamiltonian return and cutoff-energy inheritance are retained; the original mass scale is not yet reached.
