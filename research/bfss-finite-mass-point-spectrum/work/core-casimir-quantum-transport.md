# Quantum heat transport in actual Casimir bands

The finite bandwidth of the full Yukawa operator controls the actual quantum heat semigroup, including the kinetic and quartic terms. At inverse mass time, a shrinking Casimir band of width $N^{-\alpha}$, $0<\alpha<1/3$, is stable under a padded form restriction. The full heat operator is approximated in operator norm by a positive continuous integral of true compressed quantum heat operators. This gives an original-space counting interface with the entire coherent source covariance retained.

These sixty-eighth-batch derivations use the accepted bandwidth and continuous frame from [Casimir band heat](core-casimir-band-heat.md). They do not replace the interacting heat by a classical phase integral or introduce spatial IMS cutoffs. They do not establish a useful estimate for the compressed quantum heat, a small trace-norm error, or the original point-spectrum conclusion. The new derivations are pending independent review.

## Native setting

On a bounded gauge-invariant native domain $\Omega\subset B_R$, use the full physical doubled Hamiltonian

$$
H=K_\Omega+2U+V\ge0,\qquad V=2\Phi,\qquad
d=N^2-1,\quad h=d^{-1},\quad m_N=hN^{-4/3}.
\tag{1}
$$

The full Clifford module, both parities and every Spin(9) type are retained. Put

$$
A=N^{-3}C_F,\qquad 0\le A<24,\qquad
b=34N^{-2},\qquad \|V\|\le M_R.
\tag{2}
$$

The operator $V$ has $A$-spectral bandwidth $b$, and $K_\Omega+2U$ commutes with $A$. All bounded functions of $A$ preserve the Gauss condition and native form and operator domains. This follows because $A$ is a constant color-invariant fiber operator, the scalar Dirichlet operator commutes with it, and $V$ is bounded. The accepted finite Fourier calculation gives

$$
\|\operatorname{ad}_A^2 V\|\le C_\chi b^2M_R.
\tag{3}
$$

Only nonnegativity, the bounded perturbation structure and (2)--(3) are used below. In particular the estimates also apply to a direct sum of restrictions to $A$-spectral intervals, with the same constants.

## Bounded imaginary conjugation

For any bounded operator $B$ with bandwidth $b$, let $P_j=\mathbf1_{[jb,(j+1)b)}(A)$. Write

$$
B=\sum_{|k|\le2}B_k,\qquad
B_k=\sum_jP_jBP_{j+k},\qquad \|B_k\|\le\|B\|.
\tag{4}
$$

The norm bound holds because the input and output summands for a fixed $k$ are orthogonal. The five shifts also cover possible endpoint contact. Write $A=bD+A_0$, where $D=\sum jP_j$ and $0\le A_0<b$. The two summands commute; conjugation of $B_k$ by $e^{abD}$ is multiplication by $e^{-abk}$, and the residual conjugation costs at most $e^{|a|b}$. Therefore

$$
\|e^{aA}Be^{-aA}\|\le5e^{3|a|b}\|B\|,
\qquad a\in\mathbb R.
\tag{5}
$$

This bound is independent of the number of Casimir values, the fiber dimension and the dimension of the physical Hilbert space. Apply it to $B=\operatorname{ad}_A^2V$, which has the same bandwidth. The symmetric second-order Taylor integral for $e^{aA}Ve^{-aA}$ gives

$$
\begin{aligned}
\|\operatorname{Re}(e^{aA}Ve^{-aA})-V\|
&\le D_R(ab)^2e^{3|a|b},\\
D_R&=\max\{1,5C_\chi M_R/2\}.
\end{aligned}
\tag{6}
$$

Indeed the linear terms in the conjugations at $a$ and $-a$ cancel. The integral of the absolute second-derivative remainder is at most $a^2/2$ times its supremum.

Let $H_a=e^{aA}He^{-aA}$ and $\omega_R(a)=D_R(ab)^2e^{3|a|b}$. The common-domain identity and $H\ge0$ imply

$$
\operatorname{Re}\langle u,H_au\rangle
\ge-\omega_R(a)\|u\|^2.
\tag{7}
$$

The semigroup of $H_a$ is the bounded similarity transform of the actual semigroup. Differentiating its squared norm first on the operator domain and then using density proves

$$
\boxed{
\|e^{aA}e^{-\beta H}e^{-aA}\|
\le\exp\{\beta D_R(ab)^2e^{3|a|b}\},\qquad \beta\ge0.
}
\tag{8}
$$

No operator-monotonicity claim for exponentials enters this argument.

## Actual off-band heat

For $P_-=\mathbf1_{(-\infty,v]}(A)$ and $P_+=\mathbf1_{[v+\ell,\infty)}(A)$, with $\ell>0$, (8) gives

$$
\|P_+e^{-\beta H}P_-\|
\le\inf_{a\ge0}
\exp\{-a\ell+\beta D_R(ab)^2e^{3ab}\}
=:\mathcal T_{\beta,b}(\ell).
\tag{9}
$$

The same estimate holds in the reverse direction by adjoints. For $0<\ell\le2e^3D_R\beta b$, choose $a=\ell/(2e^3D_R\beta b^2)$ to obtain the explicit Gaussian range

$$
\mathcal T_{\beta,b}(\ell)
\le\exp\left\{-\frac{\ell^2}{4e^3D_R\beta b^2}\right\}.
\tag{10}
$$

Outside that range, (9) remains valid and is the claimed bound. For fixed $t,\ell>0$ and $\beta=tN^2$, taking $a=q/b$ with sufficiently small fixed $q>0$ proves $\mathcal T_{\beta,b}(\ell)\le e^{-c_{R,t,\ell}N^2}$. For shrinking distances $\ell\asymp N^{-\alpha}$, the Gaussian exponent has size $N^{2-2\alpha}$ at $\beta\asymp N^2$, and size $N^{2/3-2\alpha}$ at $\beta\asymp m_N^{-1}$. These are quantum transport estimates; they do not evaluate the heat trace inside a band.

## A second heat commutator

The entire bounded-operator-valued function

$$
F(z)=e^{zA}e^{-\beta H}e^{-zA},\qquad z\in\mathbb C,
\tag{11}
$$

satisfies $\|F(z)\|\le e^{\beta\omega_R(\operatorname{Re}z)}$, because its imaginary conjugations are unitary. On the circle of radius

$$
r=\frac1{b\sqrt{1+D_R\beta}},
\tag{12}
$$

the exponent is at most $e^3$. The Banach-valued Cauchy formula gives

$$
\boxed{
\|\operatorname{ad}_A^2(e^{-\beta H})\|
\le2e^{e^3}b^2(1+D_R\beta).
}
\tag{13}
$$

This large but uniform constant is sufficient. The linear dependence on time for $\beta\ge1$ comes from the symmetric accretivity estimate (6); bounding two independent first commutators would produce an unnecessary quadratic time loss.

Take the real normalized function $g\in C_c^\infty((-1,1))$ used in the accepted frame and define

$$
F_{s,w}=w^{-1/2}g((A-s)/w),\qquad
\int F_{s,w}^2\,ds=I.
\tag{14}
$$

The exact autocorrelation identity and its even Fourier measure imply, for every bounded $B$ with bounded double commutator,

$$
\left\|\int F_{s,w}BF_{s,w}\,ds-B\right\|
\le\frac{\|g'\|_2^2}{2w^2}\|\operatorname{ad}_A^2B\|.
\tag{15}
$$

Combining (13)--(15), for $\beta\ge1$,

$$
\left\|e^{-\beta H}-\int F_{s,w}e^{-\beta H}F_{s,w}\,ds\right\|
\le C_{g,R}\frac{\beta b^2}{w^2}.
\tag{16}
$$

The integral is a bounded positive operator and is supported in labels $-w\le s\le24+w$. This is an operator-norm estimate in the full physical space, with no Hilbert-space-dimension factor.

## Padded quantum restriction

Let $I_s=[s-w,s+w]$ and $J_s=[s-2w,s+2w]$, and write $P_s^+=\mathbf1_{J_s}(A)$. Let $H_{J_s}$ be the genuine restriction of the native form to the $P_s^+$-valued physical space. Extend its heat operator by zero on the complement when it is used below. Also set

$$
\widehat H_s=H_{J_s}\oplus H_{J_s^c}\ge0,
\qquad H-\widehat H_s=V_s^{\rm cross}.
\tag{17}
$$

The difference is a bounded off-diagonal part of $V$, of norm at most $2M_R$. Each retained compression has bandwidth at most $b$, and (8)--(10) apply to $\widehat H_s$ with the same constants. If

$$
B_s=\mathbf1_{[s-2w-b,s-2w+b]\,\cup\,[s+2w-b,s+2w+b]}(A),
\tag{18}
$$

then $V_s^{\rm cross}=B_sV_s^{\rm cross}B_s$. The distance from the support of $F_{s,w}$ to either boundary strip is at least $w-b$. For $w>2b$, Duhamel's formula, the contraction bound for $e^{-tH}$, and (9) therefore give

$$
\|(e^{-\beta H}-e^{-\beta\widehat H_s})F_{s,w}\|
\le C_R\beta w^{-1/2}\|g\|_\infty\,
\mathcal T_{\beta,b}(w-b).
\tag{19}
$$

To see the uniform time estimate, fix any $a\ge0$ in (9); for every $0\le t\le\beta$ its upper exponent is bounded by $-a(w-b)+\beta\omega_R(a)$. Integrate in $t$ and then optimize $a$. The two boundary strips only change the constant. Since $F_{s,w}$ is supported inside $J_s$, its neighboring heat in (19) is exactly $e^{-\beta H_{J_s}}F_{s,w}$.

Define the positive actual band heat integral

$$
\mathcal A_{\beta,w}
=\int_{-w}^{24+w}F_{s,w}e^{-\beta H_{J_s}}F_{s,w}\,ds.
\tag{20}
$$

It satisfies $0\le\mathcal A_{\beta,w}\le I$. Measurability is elementary at fixed rank: $A$ has finitely many eigenvalues, so the restriction $J_s$ changes at finitely many labels, while $F_{s,w}$ is smooth. Combining (16) and (19), for $0<w\le1$, $w>2b$, and $\beta\ge1$,

$$
\boxed{
\|e^{-\beta H}-\mathcal A_{\beta,w}\|
\le\delta_{\beta,w}:=
C_{g,R}\left[
\frac{\beta b^2}{w^2}
+\frac{\beta}{w}\mathcal T_{\beta,b}(w-b)
\right].
}
\tag{21}
$$

The second term may be bounded using (10) whenever its stated range holds. In particular, for fixed positive time multiples and $w=N^{-\alpha}$,

$$
\begin{array}{ll}
\beta\asymp N^2,&
\delta_{\beta,w}\le C N^{-2+2\alpha}
+C N^{2+\alpha}e^{-cN^{2-2\alpha}},\quad 0<\alpha<1,\\[2mm]
\beta\asymp m_N^{-1},&
\delta_{\beta,w}\le C N^{-2/3+2\alpha}
+C N^{10/3+\alpha}e^{-cN^{2/3-2\alpha}},\quad 0<\alpha<1/3.
\end{array}
\tag{22}
$$

Thus the same width range that makes the accepted Casimir-frame form error smaller than $m_N$ also makes the actual full heat approximation small at inverse mass time. This correspondence requires the second-order bandwidth estimate at both stages.

The conclusion is operator-norm convergence. Multiplying that norm error by the dimension of a low-energy or spatially truncated space is not justified as a small trace error. In particular (21) is not a license to replace the full physical heat trace with (20) up to $o(1)$.

## Coherent original-space counting

Let $T:\mathcal H_{\rm in}\to\mathcal H_\Omega$ be an ambient bounded analysis map, and let $\mathcal V\subset\mathcal H_{\rm in}$ be a finite-dimensional original input space. Write $X=T|_{\mathcal V}$. Assume the actual original-space inequalities

$$
X^*X\succeq aI_{\mathcal V},\qquad
X^*HX\preceq E m_N I_{\mathcal V},\qquad a>0.
\tag{23}
$$

The second inequality is a quadratic-form statement. For a unit $u\in\mathcal V$, scalar spectral Jensen on $Xu$ yields

$$
\langle Xu,e^{-\beta H}Xu\rangle
\ge \|Xu\|^2\exp\left\{-\frac{\beta q_H[Xu]}{\|Xu\|^2}\right\}
\ge r_\beta,
\qquad r_\beta=a e^{-\beta Em_N/a}.
\tag{24}
$$

The last step uses that $z\mapsto z e^{-c/z}$ is increasing for $z>0$. Define the full coherent ambient covariance

$$
C=TT^*,\qquad
B_\beta=C^{1/2}e^{-\beta H}C^{1/2},\qquad
\widetilde B_{\beta,w}=C^{1/2}\mathcal A_{\beta,w}C^{1/2}.
\tag{25}
$$

The nonzero spectrum of $T^*e^{-\beta H}T$ agrees, with multiplicity, with that of $B_\beta$, by the polar decomposition of $T$. The variational principle and (21)--(24) show that whenever $r_\beta>\|C\|\delta_{\beta,w}$,

$$
\boxed{
\dim\mathcal V
\le\operatorname{rank}\mathbf1_{[r_\beta-\|C\|\delta_{\beta,w},\infty)}
(\widetilde B_{\beta,w})
\le
\frac{\operatorname{Tr}(\widetilde B_{\beta,w})^p}
{(r_\beta-\|C\|\delta_{\beta,w})^p},\qquad p>0.
}
\tag{26}
$$

The trace inequality is asserted when its numerator is finite; otherwise it has no counting content. On the single bounded native domain above the heat operators are compact, and the usual finite-rank variational statement applies. On a more general row direct integral, compactness or a finite Schatten bound for the coherent product must be supplied; a decomposable heat operator over continuous labels does not itself have a finite Hilbert-space trace.

For $p=1$, positivity gives the exact weighted band expression

$$
\operatorname{Tr}\widetilde B_{\beta,w}
=\int\operatorname{Tr}\bigl(
e^{-\beta H_{J_s}/2}F_{s,w}CF_{s,w}e^{-\beta H_{J_s}/2}
\bigr)\,ds,
\tag{27}
$$

with both sides allowed to be infinite. Higher powers retain the cross-label factors $F_{s,w}CF_{t,w}$. In particular $C$ must not be replaced by its Casimir diagonal, arbitrary source weight, or chosen-state support without a proved inequality in the required direction.

At $\beta\asymp m_N^{-1}$, the threshold $r_\beta$ is fixed positive for fixed $a,E$, and (22) makes its perturbation tend to zero whenever $\|C\|$ stays bounded. The full original Gram survives. Every source, finite return, ordinary-child factor and interlabel coherence contained in $T$ stays in $C$. For uniformly bounded comparable-rank native summands the same estimates can be applied fiberwise before forming that coherent product, provided the accepted dilations and the radius bound are uniform.

## Remaining task

The new estimate isolates genuine quantum heat on narrow but dynamically stable actual Casimir bands. The [classical phase obstruction](core-interacting-phase-coercivity.md) does not by itself determine these compressed quantum heat traces, and a low Casimir label does not by itself prove suppression of the actual source covariance. A useful bound on (26) must retain the transverse quantum cancellation and actual source occupation together. Global quantum assembly, uniform bulk capacity, and exact spectral atoms remain unproved.

## Provenance

Equations (1)--(3) and (14)--(15) use the accepted sixty-seventh-batch normalization, bandwidth and finite Fourier/frame identities from [Casimir band heat](core-casimir-band-heat.md), with their original native-domain scope. Equations (4)--(13) and (17)--(27) are new sixty-eighth-batch analytic derivations. No external theorem with an unverified rank-uniform constant, numerical computation, partner-local material or additional physical hypothesis is used.
