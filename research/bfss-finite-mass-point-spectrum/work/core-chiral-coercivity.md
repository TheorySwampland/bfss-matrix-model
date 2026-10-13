# Chiral coercivity in the natural core

## Result

The thirty-first batch strengthens the Dirichlet truncation to an [angular interval bounded below and above by multiples of $N^2$](core-angular-band.md#exact-form-in-an-angular-interval), and derives [actual scalar Schur normal forms](core-schur-transport.md) with an explicit finite-cutoff buffer.

There are two actual BFSS conclusions.

* The entire low Dirichlet spectral subspace in a fixed natural-radius ball has exponentially small angular tail beyond a fixed multiple of $N^2$. The exponent is of order $N^{3/2}$. Consequently the finite angular restriction approximates every mass-scale Dirichlet level, with its multiplicity, to exponentially small mass-scaled error. No global radial-derivative premise is transferred to the Dirichlet problem.
* A positive Schur matrix gives a sufficient coercivity condition for the retained radial charge, including its radial derivative term. If that matrix stays below one by more than a specified multiple of $N^{-1}$ throughout the ball, there is no mass-scale Dirichlet vector. Conversely, any actual low Dirichlet level forces this finite matrix to approach one within $O(N^{-1})$ at some radius.

The second conclusion is a concrete necessary condition on the actual retained matrices, not a proof that it fails. No uniform count of their near-critical directions has been obtained. An explicit abstract radial model further shows that exact angular-crossing counts alone cannot count low radial modes: it has no angular zero anywhere but does have positive radial levels of order $N^{-1}$. Its scope is restricted to the stated single-charge identities; it is not a BFSS counterexample.

These are thirtieth-batch derivations. They keep every physical rotation type and both fermion parities, and give no inference from a Dirichlet level to a global spectral atom.

## Dirichlet angular block

Use the conventions of [Angular transfer in the natural core](core-angular-transfer.md):

$$
d=N^2-1,\qquad D=9d,\qquad a=\frac{D-1}{2},\qquad
\mathfrak s_N=\sqrt d\,N^{-1/6},\qquad
\kappa_N=4\sqrt{2Nd}.
\tag{1}
$$

Let $H_R$ denote the canonical physical Dirichlet Hamiltonian on $B_R$, and let $\mathsf L$ be ordinary spherical harmonic degree. Its half-density expression is

$$
H_R=-\frac12\partial_r^2+
\frac{\mathsf L(\mathsf L+D-2)+a(a-1)}{2r^2}
+r^4V(n)+rF(n),
\tag{2}
$$

with the inherited Friedrichs condition at zero and Dirichlet condition at $R$. The angular multipliers satisfy

$$
0\le V(n)\le\frac49,\qquad \|F(n)\|\le\kappa_N.
\tag{3}
$$

Quartic multiplication has harmonic shifts $0,\pm2,\pm4$; the linear Yukawa multiplier has shifts $\pm1$. All projections used in this section commute with gauge and Spin(9) actions and with fermion parity.

Fix an integer $L_0\ge1$, set $T_0=\mathbf1_{\{\mathsf L\ge L_0\}}$, and let $H_>$ be the form restriction of $H_R$ to $T_0\mathcal H$. The scalar radial kinetic form is nonnegative. Dropping $V$ and using $r\le R$ proves

$$
\boxed{\quad H_>\ge G,
\qquad
G:=\frac{L_0(L_0+D-2)+a(a-1)}{2R^2}-\kappa_NR.
\quad}
\tag{4}
$$

Let

$$
S:=\frac49R^4+\kappa_NR.
\tag{5}
$$

This bounds the norm of the entire bounded multiplication part of (2). In particular the coupling $T_0H_R(I-T_0)$ has norm at most $S$: the scalar kinetic operator commutes with $T_0$. Its output is confined to degrees $L_0,\ldots,L_0+3$.

For $R=\rho\mathfrak s_N$, choose $L_0=\lceil\Lambda d\rceil$ with a fixed $\Lambda=\Lambda(\rho)$ sufficiently large. Then

$$
G\ge c_\rho dN^{1/3},\qquad
S\le C_\rho(d^2N^{-2/3}+dN^{1/3}).
\tag{6}
$$

For example a strict margin in $(\Lambda+9/2)^2>8\sqrt2\rho^3$ suffices at large rank. Thus the high Dirichlet block has a genuine gap of order $N^{7/3}$.

## Angular weight and whole-subspace estimate

The gap (4) controls an actual exponentially weighted high block. For $M>0$ define the bounded invertible angular weight on $T_0\mathcal H$

$$
W_M=\exp\{\tau\min(\mathsf L-L_0,M)\},\qquad 0<\tau\le1.
\tag{7}
$$

It commutes with the scalar kinetic operator and preserves its operator domain, including the radial Dirichlet boundary. The conjugated generator

$$
A_M=W_MH_>W_M^{-1}
\tag{8}
$$

has the same kinetic part and a bounded multiplication-block perturbation. Uniformly in $M$,

$$
\boxed{\quad
\operatorname{Re}\langle v,A_Mv\rangle
\ge(G-C_0\tau^2S)\|v\|^2.
\quad}
\tag{9}
$$

Here and below constants in the bandwidth estimates are numerical. To prove (9), decompose either self-adjoint potential multiplier into its finitely many harmonic shifts. If its matrix entry links degrees $j,k$, the Hermitian part of its conjugation differs from the original entry by

$$
\cosh(w_j-w_k)-1,\qquad
w_j=\tau\min(j-L_0,M).
\tag{10}
$$

For $|j-k|\le4$, the absolute value of (10) is at most $C\tau^2$. Each fixed shift has operator norm at most that of the original multiplier, by orthogonality of the degree blocks; multiplication of its coefficients by a bounded scalar sequence preserves that bound up to the scalar supremum. Summing the finitely many shifts proves (9). The same argument proves that the nonsymmetric conjugated perturbation is bounded uniformly in $M$.

Choose

$$
\tau=c_0\min\left(1,\sqrt{G/S}\right)
\tag{11}
$$

with $c_0>0$ small enough that $C_0\tau^2S\le G/2$. Since (8) is a bounded perturbation of the nonnegative kinetic generator, its semigroup exists. Differentiation of its squared norm on the generator domain and density give

$$
\|e^{-sA_M}\|\le e^{-Gs/2}\qquad(s\ge0),
\tag{12}
$$

uniformly in $M$. This is a bound on the weighted high Dirichlet block; no low-subspace spectral projection is commuted through an angular weight.

Let $\Pi_E^D=\mathbf1_{[0,E]}(H_R)$, assume $0\le E<G/2$, and let $H_{\mathrm{lo}}$ be the bounded restriction of $H_R$ to its low spectral range. The operator $Y=T_0\Pi_E^D$, viewed as a map from that range to the high angular space, satisfies the exact Sylvester equation

$$
H_>Y-YH_{\mathrm{lo}}=-J,
\qquad
J=T_0H_R(I-T_0)\Pi_E^D.
\tag{13}
$$

Indeed $H_R\Pi_E^D=\Pi_E^DH_R$ is used only here, before the angular restriction. Both the full and high Dirichlet operators have the scalar kinetic domain plus bounded potential, and $T_0$ preserves that domain. Thus (13) is an operator identity on the low range. The finite-dimensionality of this range at each fixed rank causes no dimension factor.

Multiplying by $W_M$ and using the gap between the two generators gives

$$
W_MY=-\int_0^\infty
e^{-sA_M}W_MJ e^{sH_{\mathrm{lo}}}\,ds.
\tag{14}
$$

This integral follows directly by differentiating $e^{-sA_M}W_MY e^{sH_{\mathrm{lo}}}$. Its terminal term vanishes by (12) and $\|H_{\mathrm{lo}}\|\le E$. The source in (13) is supported within four degrees of the cutoff, so

$$
\|W_MJ\|\le e^{4\tau}S.
\tag{15}
$$

Equations (12)--(15) imply $\|W_MY\|\le e^{4\tau}S/(G/2-E)$, uniformly in $M$. Monotone convergence of the squared degree weights then removes the truncation in (7). The resulting whole-subspace bound is

$$
\boxed{\quad
\left\|\mathbf1_{\{\mathsf L\ge L_0+m\}}\Pi_E^D\right\|
\le\frac{e^{4\tau}S}{G/2-E}\,e^{-\tau m}
\qquad(m\ge0).
\quad}
\tag{16}
$$

This proof handles arbitrary low spectral combinations; it does not sum estimates for individual eigenvectors.

At $R=\rho\mathfrak s_N$, $E=b/(2N)$ and the fixed cutoff in (6), one has

$$
\tau\ge c_\rho\sqrt{N/d},\qquad
\frac{S}{G/2-E}\le C_{b,\rho}\frac dN
\tag{17}
$$

at sufficiently large rank. In particular, increasing the fixed angular cutoff by $d$ gives

$$
\boxed{\quad
\left\|\mathbf1_{\{\mathsf L\ge(\Lambda+2)d\}}\Pi_{b/(2N)}^D\right\|
\le C_{b,\rho}N e^{-c_\rho\sqrt{Nd}}
\le C_{b,\rho}e^{-c'_{\rho}N^{3/2}}.
\quad}
\tag{18}
$$

Integer roundings are absorbed in the fixed constants. No radial derivative estimate, global eigenvector, exterior comparison or bound on the number of low levels enters this conclusion.

## Finite angular Dirichlet spectrum

Choose the ordinary smooth angular cutoff $P_L=p(\mathsf L/L)$ from [the preceding transfer note](core-angular-transfer.md#actual-core-cutoff-at-degree-proportional-to-rank-squared), with a fixed $L=C_\rho d$ sufficiently far above the cutoff in (18). Its exact charge formula and cubic bandwidth are

$$
\begin{aligned}
\widetilde Q_\alpha P_L
&=C_\alpha P_LC_\alpha\widetilde Q_\alpha
-\frac{i}{\sqrt2}C_\alpha r^2[P_L,B_\alpha],\\
\|[P_L,B_\alpha]v\|
&\le\frac{C}{L}\|\mathbf1_{\{\mathsf L\ge L-3\}}v\|.
\end{aligned}
\tag{19}
$$

They hold on the physical Dirichlet form domain by smooth-core approximation. The cutoff commutes with radius, preserves the scalar gradient domain and preserves the zero boundary trace. Set

$$
\eta_N=C_{b,\rho}e^{-c_{\rho}N^{3/2}},\qquad
\delta_N=C\frac{R^2}{L}\eta_N.
\tag{20}
$$

After decreasing the exponential constant if necessary, equations (18)--(19) prove uniformly on the entire actual low Dirichlet spectral range

$$
\boxed{\begin{aligned}
\|(I-P_L)u\|&\le\eta_N\|u\|,\\
\|P_Lu\|^2&\ge(1-\eta_N^2)\|u\|^2,\\
\sqrt{q_{H_R}[P_Lu]}
&\le\sqrt{q_{H_R}[u]}+\delta_N\|u\|.
\end{aligned}}
\tag{21}
$$

Let $\lambda_j(R)$ be the physical Dirichlet eigenvalues and $\lambda_j^{(2L)}(R)$ the eigenvalues of the same form restricted to ordinary degrees at most $\lfloor2L\rfloor$. The map $P_L$ is injective on the low range. Therefore min--max gives, simultaneously for every $j$ with $\lambda_j(R)\le b/(2N)$,

$$
\lambda_j(R)\le\lambda_j^{(2L)}(R)
\le\frac{(\sqrt{\lambda_j(R)}+\delta_N)^2}{1-\eta_N^2},
\tag{22}
$$

and hence

$$
\boxed{\quad
0\le2N\bigl(\lambda_j^{(2L)}(R)-\lambda_j(R)\bigr)
\le C_{b,\rho}e^{-c_{\rho}N^{3/2}}.
\quad}
\tag{23}
$$

Every multiplicity is retained. Thus a fixed positive margin for the 256th eigenvalue of this finite angular system would prove the corresponding actual Dirichlet count premise. The finite angular system is the exact form restriction of $H_R$. It must not be replaced by the square of a compressed charge: for an orthogonal cutoff $P$,
$PH_RP=(PQ_\alpha P)^*(PQ_\alpha P)+((I-P)Q_\alpha P)^*((I-P)Q_\alpha P)$
at the form level. The outgoing charge column is part of the retained physical energy.

## Positive Schur matrix

Fix a real charge label and use the paired chiral representation from [the preceding note](core-angular-transfer.md#chiral-angular-pencil). For a finite paired monogenic cutoff $0\le k\le J$, it has the exact form

$$
A_J=\begin{pmatrix}T&0\\0&-T\end{pmatrix},\qquad
B_J=\begin{pmatrix}\mathsf P&\mathsf Z\\-\mathsf Z&-\mathsf P\end{pmatrix},
\quad a\le T\le a+J,
\quad\mathsf P^*=\mathsf P,\quad\mathsf Z^*=-\mathsf Z.
\tag{24}
$$

The cutoff retains both branches and commutes with $C$. Compression preserves the degree selection rules: $\mathsf P$ changes monogenic degree by $\pm1$, while $\mathsf Z$ changes it by $0,\pm2$. Hence monogenic parity makes $T$ and $\mathsf Z$ block diagonal and $\mathsf P$ off diagonal. Write their parity blocks with subscripts $e,o$, and define

$$
U_e=T_e^{-1/2}\mathsf Z_eT_e^{-1/2},\qquad
U_o=T_o^{-1/2}\mathsf Z_oT_o^{-1/2},\qquad
p=T_e^{-1/2}\mathsf P_{eo}T_o^{-1/2}.
\tag{25}
$$

Both $U_e,U_o$ are skew-adjoint. For $t=r^3$, the angular pencil $K_J=A_J+tB_J$ is unitarily equivalent to the chiral matrix with off-diagonal entries $W(t)$ and $W(t)^*$, where

$$
W(t)=T+t\mathsf P+t\mathsf Z.
\tag{26}
$$

Normalizing by $T^{-1/2}$ gives

$$
\mathcal M(t)=T^{-1/2}W(t)T^{-1/2}
=\begin{pmatrix}I+tU_e&tp\\tp^*&I+tU_o\end{pmatrix}.
\tag{27}
$$

The odd diagonal block is always invertible with inverse norm at most one. Its even Schur complement is

$$
\mathcal S(t)=I+tU_e-t^2p(I+tU_o)^{-1}p^*.
\tag{28}
$$

Since $U_o$ is skew-adjoint,

$$
\operatorname{Re}(I+tU_o)^{-1}=(I-t^2U_o^2)^{-1}.
\tag{29}
$$

Consequently the exact positive matrix

$$
\boxed{\quad
\mathcal R_J(t)=t^2p(I-t^2U_o^2)^{-1}p^*\ge0,
\qquad \operatorname{Re}\mathcal S(t)=I-\mathcal R_J(t)
\quad}
\tag{30}
$$

measures the loss of accretivity after eliminating the odd sector. It can give coercivity even when $T+t\mathsf P$ itself is indefinite; the skew block suppresses the negative Schur contribution through the inverse in (30).

If $\mathcal R_J(t)\le(1-\delta)I$ with $0<\delta\le1$, triangular factorization of (27) gives

$$
\|\mathcal M(t)^{-1}\|\le\frac{(1+t\|p\|)^2}{\delta},
\qquad
\boxed{\quad
\|K_J(t)v\|\ge\frac{a\delta}{(1+t\|p\|)^2}\|v\|.
\quad}
\tag{31}
$$

Each triangular factor or its inverse has norm at most $1+t\|p\|$, while the diagonal factors have inverse norms at most $\delta^{-1}$ and one. The Sylvester bound on the same-branch multiplier yields

$$
\|p\|\le\frac{\kappa_N}{a(a+1)},\qquad
h_*:=R^3\|p\|\le\frac{R^3\kappa_N}{a(a+1)}=O_\rho(1).
\tag{32}
$$

There is a count interpretation at each fixed radius. If a subspace $\mathcal Y$ obeys $\|\mathcal M(t)v\|\le\epsilon\|v\|$ for every $v\in\mathcal Y$, with $0<\epsilon<1$, its projection onto the even sector is injective and

$$
\boxed{\quad
\dim\mathcal Y\le
n_{[1-\zeta,\infty)}(\mathcal R_J(t)),\qquad
\zeta=\frac{\epsilon(1+t\|p\|)^2}{1-\epsilon}.
\quad}
\tag{33}
$$

Indeed, the odd row of (27) implies $\|v\|\le(1+t\|p\|)\|v_e\|/(1-\epsilon)$. The Schur residual on $v_e$ then has norm at most $\zeta\|v_e\|$, so $\langle v_e,(I-\mathcal R_J)v_e\rangle\le\zeta\|v_e\|^2$. Min--max gives (33). In particular $\dim\ker K_J(t)\le2n_{[1,\infty)}(\mathcal R_J(t))$; the factor two accounts for the two chiral kernels of a finite square matrix.

For an additional explicit target, put $\Pi_\eta=\mathbf1_{[0,\eta]}(|U_o|)$. If $\eta>\|p\|$, then

$$
\mathcal R_J(t)
\le t^2p\Pi_\eta p^*+\left(\frac{\|p\|}{\eta}\right)^2I,
\qquad
n_{[1,\infty)}(\mathcal R_J(t))\le\operatorname{rank}(p\Pi_\eta).
\tag{34}
$$

The spectral estimate follows from $(1+t^2\lambda^2)^{-1}\le(t\eta)^{-2}$ on $|U_o|>\eta$. For $J=O(d)$, the relevant scale $\eta\asymp\kappa_N/a^2$ is $N^{-5/2}$ in $U_o$, corresponding to a skew-block singular scale of order $N^{-1/2}$ before the $T$ normalization. No uniform BFSS bound on the rank in (34) is presently supplied.

## Retained radial coercivity

Angular invertibility alone is not used as a radial gap. The radial derivative can instead be retained exactly. On the paired finite angular space define

$$
M_J(r)=K_J(r)/r,\qquad
Q_J=-\frac{i}{\sqrt2}C(\partial_r-M_J(r)).
\tag{35}
$$

For compact radial vectors, and then by Friedrichs form closure,

$$
\begin{aligned}
\|Q_Ju\|^2
&=\frac12\int\left(\|u'\|^2+
\langle u,(M_J^2+M_J')u\rangle\right)dr,\\
M_J^2+M_J'
&=\frac{K_J^2+2K_J-3A_J}{r^2}.
\end{aligned}
\tag{36}
$$

The second equality uses the exact derivative $K_J'=3r^2B_J$. There is no dropped connection or boundary term. The paired projection commutes with $C$, so the full charge of a vector in this retained space has squared norm at least $\|Q_Ju\|^2$; its outgoing angular component only increases the form.

Suppose, throughout $0\le t\le R^3$,

$$
\mathcal R_J(t)\le(1-\delta)I,
\qquad
k_0:=\frac{a\delta}{(1+h_*)^2}>1.
\tag{37}
$$

Equation (31) gives $|K_J|\ge k_0$. Functional calculus yields $K_J^2+2K_J\ge(k_0^2-2k_0)I$, while $A_J\le(a+J)I$. Therefore, whenever the numerator below is positive, every retained physical Dirichlet vector satisfies

$$
\boxed{\quad
q_{H_R}[u]\ge\|Q_Ju\|^2
\ge\frac{k_0^2-2k_0-3(a+J)}{2R^2}\|u\|^2.
\quad}
\tag{38}
$$

This is an actual radial charge coercivity criterion, rather than a count of exact angular zeros. An explicit sufficient condition for a gap above $E$ is

$$
\delta>
\delta_{\mathrm{crit}}(E,J,R):=
\frac{(1+h_*)^2}{a}
\left[1+\sqrt{1+3(a+J)+2R^2E}\right].
\tag{39}
$$

At $R=\rho\mathfrak s_N$, $J=O_\rho(d)$ and $E=b/(2N)$, this threshold is $O_{b,\rho}(N^{-1})$. A sufficiently large fixed multiple of $N^{-1}$ as the uniform margin in (37) gives a retained radial gap of order $N^{1/3}$.

The ordinary angular cutoff in (21) has range inside a paired cutoff with $J=O_\rho(d)$: on ordinary degree $\ell$, monogenic degree is $\ell$ or $\ell-1$. Hence (21) and (38) give a necessary condition for an actual natural-core low level. If $\Pi_{b/(2N)}^D\ne0$, there is a radius parameter $t\in[0,R^3]$ such that

$$
\boxed{\quad
\lambda_{\max}(\mathcal R_J(t))
\ge1-\frac{C_{b,\rho}}N.
\quad}
\tag{40}
$$

One may use $(b+1)/(2N)$ in (39) to absorb the exponentially small truncation error. The matrix family in (40) is continuous and finite dimensional. This conclusion leaves its near-critical rank and radial transport uncontrolled. It does not claim that near-criticality constructs a low radial level.

## Obstruction to counting only exact angular crossings

The following explicit comparison shows why the radial term in (36) and a quantitative near-critical window cannot be replaced by a count of exact zeros of $K(t)$. It uses only the single-charge algebra and the same degree selection rules. It does not realize the actual BFSS angular multiplication operators or sixteen simultaneous charges.

Let $a>3/2$, $p>0$, $q\ge0$, use Pauli matrices $\tau_i$ on the chiral factor, and put

$$
T=\operatorname{diag}(a,a+1),\qquad P=p\sigma_x,
\qquad C=\tau_x\otimes I,
\qquad A=\tau_z\otimes T,
\qquad B_q=\tau_z\otimes P-q\tau_y\otimes I.
\tag{41}
$$

Assign ordinary degrees $(0,1)$ to the positive branch and $(1,2)$ to the negative branch. Direct multiplication verifies

$$
\begin{gathered}
CAC=-A,\qquad CB_qC=-B_q,\qquad
B_q^2=(p^2+q^2)I,\\
A^2-A=\mathsf L(\mathsf L+2a-1)+a(a-1),\qquad
F_q=\frac12\{A+1,B_q\},\\
\|F_q\|\le p(a+3/2)+q.
\end{gathered}
\tag{42}
$$

The $P$ block changes monogenic degree by $\pm1$, and the skew block is $iqI$, preserving it. The Yukawa matrix changes ordinary degree only by one. Define the half-line charge and its closed nonnegative square by

$$
\begin{aligned}
Q_q&=\frac1{\sqrt2}\left[-i\tau_x\partial_r+
\tau_y(T/r+r^2P)+qr^2\tau_z\right],\\
H_q&=Q_q^*Q_q
=-\frac12\partial_r^2+\frac{A^2-A}{2r^2}
+rF_q+\frac{p^2+q^2}{2}r^4.
\end{aligned}
\tag{43}
$$

Its inherited Friedrichs realization has compact resolvent: the quartic term confines, the linear term is dominated by it, and the displayed centrifugal coefficients are positive.

At $q=0$ an explicit positive-branch zero vector is

$$
u(r)=r^{a+2}
\begin{pmatrix}
K_{2/3}(pr^3/3)\\-K_{1/3}(pr^3/3)
\end{pmatrix},
\qquad u'=(T/r+r^2P)u.
\tag{44}
$$

The equation follows by differentiating the modified Bessel functions, using $K_\nu'(z)=-K_{\nu-1}(z)-\nu K_\nu(z)/z$. The primary formula references are [NIST DLMF §10.29](https://dlmf.nist.gov/10.29), the [small-argument expansion (10.30.2)](https://dlmf.nist.gov/10.30.E2), and the [large-argument expansion (10.40.2)](https://dlmf.nist.gov/10.40.E2). At zero the two leading powers are $r^a,r^{a+1}$, and at infinity the vector is proportional to $r^{a+1/2}e^{-pr^3/3}(1,-1)$ to leading order. Thus it is in the closed charge domain. The zero is simple: the regular positive-branch origin space has dimension two and its infinity-stable space has dimension one, while the negative branch has only the nonintegrable origin exponents $-a,-a-1$.

For every $q>0$ the anticommutator

$$
\{Q_q,\tau_z\}=\sqrt2q r^2I
\tag{45}
$$

excludes a normalized zero vector. Its pairing is legitimate first with radial cutoffs and then by the confining form domain. Nevertheless the normalized $q=0$ vector gives

$$
0<\lambda_1(H_q)
\le\frac{q^2}{2}\langle r^4\rangle_u.
\tag{46}
$$

Meanwhile, writing $t=r^3$, $b_0=a+1/2$ and $c=q/p$, exact matrix multiplication gives

$$
\begin{aligned}
s_{\min}(A+tB_q)^2
&=\left(b_0-\sqrt{1/4+p^2t^2}\right)^2+q^2t^2,\\
\inf_{t\ge0}s_{\min}(A+tB_q)^2
&=c^2\left(\frac{b_0^2}{1+c^2}-\frac14\right)
\quad\text{if }c^2\le2a.
\end{aligned}
\tag{47}
$$

Thus $q>0$ removes every exact angular crossing.

Take $a\asymp N^2$, $p\asymp N^{-1/2}$ with fixed slack in the Yukawa bound, and $q=\gamma N^{-13/6}$. Fixed-order Bessel asymptotics, or the elementary Laplace estimate for the density $r^{2a+1}e^{-2pr^3/3}$ in its dominant region, give

$$
r_0=(a/p)^{1/3}\asymp N^{5/6},\qquad
\langle r^4\rangle_u=O(N^{10/3}).
\tag{48}
$$

Equations (46)--(47) therefore give

$$
\boxed{\quad
\lambda_1(H_q)\le C\gamma^2/N,
\qquad
\inf_{t\ge0}s_{\min}(A+tB_q)\asymp N^{1/3}>0.
\quad}
\tag{49}
$$

The conclusion holds in a fixed natural Dirichlet ball as well. For a cutoff $\chi$ ending at any fixed radius ratio $R/r_0>1$, the normalized tail has size $e^{-c_Ra}$ and the exact trial energy is

$$
\frac{\|Q_q(\chi u)\|^2}{\|\chi u\|^2}
=\frac{\int[(\chi')^2+q^2r^4\chi^2]|u|^2\,dr}
{2\int\chi^2|u|^2\,dr}.
\tag{50}
$$

The cross term vanishes because the derivative cutoff changes chirality and the $q$ term preserves it. The cutoff error is exponentially small.

For a count obstruction, take one block with $(p_0,q_0)=(\sqrt{p^2+q^2},0)$ and arbitrarily many blocks with $(p,q)$. Every block has the same scalar quartic coefficient. The direct sum has one simple global zero and arbitrarily many positive radial levels below $C/N$, with coefficient bounds and degree rules independent of the number of copies. Only the sole zero block has an exact angular crossing. Hence normalizability, these single-charge identities, the degree rules and zero uniqueness do not determine a radial low-level count.

The comparison omits the nonconstant BFSS scalar angular potential, its actual spherical matrix elements, Gauss reduction and the full sixteen-charge structure. It therefore identifies the scope of the obstruction rather than answering #70. For the actual problem, (30), (38) and (40) leave a precise target: control the near-critical Schur subspace and its radial evolution using those additional BFSS data.
