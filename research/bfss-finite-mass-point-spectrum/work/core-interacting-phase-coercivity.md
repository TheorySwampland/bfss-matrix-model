# Quartic–Yukawa phase coercivity and its obstruction

The complete classical phase has a stronger limitation than the preceding independent entropy estimates reveal. At fixed radius, the quartic energy can change by a macroscopic amount while the leading full-Clifford Gibbs pressure stays unchanged, even inside the actual quadratic-radius cap and moment gate. On a sufficiently large positive annulus, two explicit tubes with the positive potential floor rule out a negative complete phase exponent at every fixed thermal parameter. The same obstruction survives the full Casimir–Yukawa trace obtained by replacing part of the kinetic energy with the accepted spherical and orbit Casimir floors.

These are statements about specified actual coefficient domains and the explicit classical heat comparison. They do not give lower bounds on the physical quantum heat trace. A sharp fermion projection or an actual weight can remove the tubes, and the transverse kinetic operator has not been retained in these classical factors. The original exact-point question remains unresolved.

This is a sixty-seventh-batch derivation, pending independent review. The accepted normalization, potential derivative, Clifford norm and native-domain transfer are from [the positive-potential entropy calculation](core-casimir-potential-entropy.md). The accepted full physical heat interface is from [the coupled dynamics calculation](core-casimir-coupled-dynamics.md), and the kinetic allocation is from [the orbit and Casimir heat calculation](core-orbit-casimir-heat.md). Their unchanged proofs are not re-audited. The new frequency, tube, decoupling and complete-parameter arguments are proved below; this derivation introduces no external source or numerical input.

## Normalization and statement

Write

$$
d=N^2-1,\qquad n=9d,\qquad h=d^{-1},\qquad
\delta=(Nd)^{-1/2},
$$

$$
x(y)^2=\sum_{i=1}^9\operatorname{Tr}y_i^2,\qquad
U(y)=\frac d{2N}\sum_{i<j}\|[y_i,y_j]\|_{\mathrm{HS}}^2.
\tag{1}
$$

All matrices are traceless Hermitian. If the nonnegative frequencies $\nu_j(y)$, including zero slots, list one from each signed pair of the color-spin operator

$$
A(y)=\sum_i\operatorname{ad}_{y_i}\otimes\gamma^i,
$$

the accepted full-Clifford formula is

$$
\operatorname{Tr}_{\mathcal F}e^{-2ud\Phi(y)}
=\prod_{j=1}^{8d}2\cosh\bigl(u\sqrt{d/N}\,\nu_j(y)\bigr),
\qquad \|\Phi(z)\|\le4\sqrt2\,|z|.
\tag{2}
$$

Keep the heat parameter $t$ and interaction parameter $u$ distinct, as required by the accepted Hölder interface:

$$
\mathcal Z_N(t,u;D)=
\left(\frac d{4\pi t}\right)^{n/2}
\int_D e^{-2udU(y)}
\operatorname{Tr}_{\mathcal F}e^{-2ud\Phi(y)}\,dy,
\qquad u=qt\quad\text{when used in that interface}.
\tag{3}
$$

The lower bound below concerns $w=1,J=I$ in (C1). Arbitrary masks or Clifford contractions can remove the constructed contribution.

Fix $x\in(x_0,R)$ and

$$
u_0<U_*<x^4/2.
\tag{4}
$$

There are exact seeds with $|y^0|=x$, $U(y^0)=U_*$, and

$$
\lim_{N\to\infty,\ N\ \mathrm{odd}}
\frac1d\log\operatorname{Tr}_{\mathcal F}e^{-2ud\Phi(y^0)}
=8\log2+4\log\cosh(2ux).
\tag{5}
$$

They can satisfy the actual moment gate, and a fixed-thickness tube around them remains in that gate and above the floor. For any domain containing that tube,

$$
\boxed{\begin{aligned}
\liminf_{N\to\infty,\ N\ \mathrm{odd}}
\frac1d\log\mathcal Z_N(t,u;D)
\ge F(t,u):={}&\frac92\log\frac{e\eta^2}{18t}
+8\log2+4\log\cosh(2ux)\\
&-2u\left[(\sqrt{U_*}+q_\eta)^2+4\sqrt2\eta\right],\\
q_\eta:={}&2x\eta+20\eta^2.
\end{aligned}}
\tag{6}
$$

Here $\eta>0$ is fixed, independent of $N$, and chosen to obey the explicit margins below. In particular the full $d\log d$ volume cost cancels against the kinetic prefactor.

## Exact Pauli family

First take $N=2k$, $a,b\ge0$, $a^2+b^2=x^2$, and

$$
y_1=\frac a{\sqrt N}\sigma_3\otimes I_k,
\qquad y_2=\frac b{\sqrt N}\sigma_1\otimes I_k,
\qquad y_i=0\quad(i\ge3).
\tag{7}
$$

Since $[\sigma_3,\sigma_1]=2i\sigma_2$,

$$
|y|^2=x^2,\qquad U(y)=\frac{2d}{N^2}a^2b^2.
\tag{8}
$$

Decompose the complexified color space as
$\operatorname{End}(\mathbb C^2)\otimes\operatorname{End}(\mathbb C^k)$.
The scalar Pauli component is in the kernel. On the three nonscalar Pauli components, order $\sigma_2$ against $\sigma_1,\sigma_3$. The operator has an off-diagonal block $S$, with

$$
Sv=\frac1{\sqrt N}(-2ia\gamma^1v,\ 2ib\gamma^2v),
\qquad S^*S=\frac{4x^2}{N}I_{16}.
\tag{9}
$$

Thus the nonzero frequencies are exactly

$$
\nu_0=\frac{2x}{\sqrt N}
\quad\text{with positive multiplicity }16k^2=4N^2.
\tag{10}
$$

Removing the scalar color line removes sixteen zero eigenvalues. The remaining zero frequency slots number $4N^2-8$. Therefore

$$
\boxed{\quad
\operatorname{Tr}_{\mathcal F}e^{-2ud\Phi(y)}
=2^{4N^2-8}\bigl[2\cosh(2ux\sqrt d/N)\bigr]^{4N^2}.
\quad}
\tag{11}
$$

This is independent of $a/b$, whereas (8) ranges from zero to $dx^4/(2N^2)$. The exact ground energy is

$$
\lambda_{\min}\Phi(y)
=-\frac\delta2\sum_j\nu_j
=-\frac{4xN}{\sqrt d}.
\tag{12}
$$

Consequently, at fixed radius there is no forced additional fermion Gibbs deficit as $U$ increases along this family. More precisely, any pointwise upper envelope depending only on $(x,U,u)$ must dominate (11) throughout this entire interval. This does not exclude upper bounds with additional geometric inputs or with slack above this exact value.

The uniform Pauli family has angular $Q=I/N$, so it does not belong to the moment gate. The next construction addresses that issue directly.

## Outlier with exact floor

Let $N=2k+1$, $M=N-1=2k$, fix $c>0$, and put

$$
\alpha=cN^{-2/3},\qquad x_b^2=x^2(1-\alpha),\qquad
v^2=\alpha x^2\frac MN.
\tag{13}
$$

On an outlier line plus an $M$-dimensional bulk define

$$
\begin{aligned}
y_1^0&=0\oplus\frac{a}{\sqrt M}(\sigma_3\otimes I_k),\\
y_2^0&=0\oplus\frac{b}{\sqrt M}(\sigma_1\otimes I_k),\\
y_9^0&=v\operatorname{diag}(1,-I_M/M),
\end{aligned}
\qquad y_i^0=0\quad(3\le i\le8),
\tag{14}
$$

where

$$
a^2+b^2=x_b^2,\qquad a^2b^2=\frac{U_*N}{2(N+1)}.
\tag{15}
$$

Because $U_*<x^4/2$ is strict, these equations have nonnegative solutions for all sufficiently large $N$. The outlier commutes with both bulk matrices. Thus

$$
|y^0|=x,\qquad
U(y^0)=\frac{2d}{NM}a^2b^2
=\frac{2(N+1)}N a^2b^2=U_*.
\tag{16}
$$

Define the angular moments

$$
Q=\frac{\sum_i y_i^2}{|y|^2},\quad p_j=\operatorname{Tr}Q^j,
\quad Z=Np_2-1,\quad W=N^2(p_3-p_2^2),\quad \rho^2=\|Q\|.
\tag{17}
$$

At the seed the eigenvalues of $Q$ are

$$
p=\frac{\alpha M}N,
\qquad \frac{1-p}{M}\quad\text{with multiplicity }M.
\tag{18}
$$

In particular

$$
Z=\frac{(Np-1)^2}{M}
=(c^2+o(1))N^{-1/3},
\tag{19}
$$

$$
W=\frac{N^2p(1-p)(Np-1)^2}{M^2}=c^3+o(1),
\qquad \rho=(\sqrt c+o(1))N^{-1/3}.
\tag{20}
$$

The outlier carries only $\alpha x^2\to0$ of the Hilbert–Schmidt mass but changes the third moment by order one.

## Exact outlier frequency

The color space decomposes into $\operatorname{End}(\mathbb C^M)$, the outlier line, and the two cross blocks. On bulk endomorphisms the outlier is scalar and has zero adjoint action. The Pauli computation therefore gives

$$
\nu_0=\frac{2x_b}{\sqrt M}
\quad\text{with positive multiplicity }4M^2.
\tag{21}
$$

The bulk has $4M^2$ zero slots before removal of its scalar line. Including the outlier color line and then removing the overall scalar color line leaves precisely those $4M^2$ zero slots.

Put $g=vN/M$, the outlier-to-bulk eigenvalue gap. On either cross block, up to signs that do not affect the spectrum, the operator is

$$
g\gamma^9+\frac a{\sqrt M}\sigma_3\gamma^1
+\frac b{\sqrt M}\sigma_1\gamma^2.
\tag{22}
$$

The Hermitian involutions $B=\sigma_3\gamma^1$ and $C=\sigma_1\gamma^2$ commute. Each of the four joint eigenspaces in $\mathbb C^2\otimes\mathbb C^{16}$ has dimension eight: $B,C,BC$ have zero trace. The involution $\gamma^9$ anticommutes with both and pairs the $(+,+)$, $(-,-)$ spaces and the $(+,-)$, $(-,+)$ spaces. The two positive frequencies are consequently

$$
\nu_\pm=\sqrt{g^2+\frac{(a\pm b)^2}{M}},
\tag{23}
$$

each with multiplicity $4M$ in one cross block, hence $8M$ in both. The total number of nonnegative slots is

$$
4M^2+4M^2+8M+8M=8(N^2-1)=8d.
$$

The exact full trace is

$$
\boxed{\begin{aligned}
\operatorname{Tr}_{\mathcal F}e^{-2ud\Phi(y^0)}
={}&2^{4M^2}
\left[2\cosh\left(2ux_b\sqrt{\frac{N+1}{N}}\right)\right]^{4M^2}\\
&\times\prod_{\epsilon\in\{+,-\}}
\left[2\cosh\left(u\sqrt{\frac dN}\,\nu_\epsilon\right)\right]^{8M}.
\end{aligned}}
\tag{24}
$$

Here $g=O(N^{-1/3})$, $\nu_\pm=O(N^{-1/3})$, and the cross arguments are $O(N^{1/6})$. Using $0\le\log\cosh s\le|s|$, their total logarithm is $O(N^{7/6})=o(d)$. Since $x_b\to x$ and $M^2/d\to1$, (24) proves (5), now inside the moment regime. Likewise (2) gives

$$
\lambda_{\min}\Phi(y^0)=-4x+o(1).
\tag{25}
$$

Thus the exact asymptotic center contribution to the joint phase is

$$
\frac1d\log\left(e^{-2udU(y^0)}
\operatorname{Tr}_{\mathcal F}e^{-2ud\Phi(y^0)}\right)
\longrightarrow8\log2+4\log\cosh(2ux)-2uU_*.
\tag{26}
$$

The quartic term remains fully present; it is the fermion exponent that is independent of $U_*$.

## Tube with fixed thickness

Fix $K=20$ and a small $\eta>0$. In the full $n=9d$ dimensional space put

$$
\mathcal B_{N,\eta}=
\left\{z: |z|\le\eta,\quad
\left(\sum_i\|z_i\|_{\mathrm{op}}^2\right)^{1/2}
\le\frac{K\eta}{\sqrt N}\right\}.
\tag{27}
$$

For all sufficiently large $N$,

$$
\operatorname{Vol}(\mathcal B_{N,\eta})
\ge\frac12\operatorname{Vol}(B_n(\eta))
=\frac{\pi^{n/2}\eta^n}{2\Gamma(n/2+1)}.
\tag{28}
$$

For completeness, take nine isotropic standard Gaussian traceless Hermitian matrices $G_i$. For every unit vector $v$, $v^*G_iv$ has variance $1-1/N\le1$. A $1/4$-net of the complex unit sphere has at most $9^{2N}$ points, and the Hermitian operator norm is at most twice the largest absolute quadratic form on that net. Hence

$$
\mathbb P\{\max_i\|G_i\|_{\mathrm{op}}>8\sqrt N\}
\le18e^{(2\log9-8)N}.
$$

Also $|G|\ge\sqrt n/2$ except with probability $e^{-c_0n}$, by the elementary chi-square lower-tail bound. On their intersection,

$$
\left(\sum_i\|G_i/|G|\|_{\mathrm{op}}^2\right)^{1/2}
\le16\sqrt N/\sqrt d\le20/\sqrt N.
$$

The Gaussian direction is uniform, so its set of acceptable directions has probability at least one half. Radial integration proves (28).

We next retain the floor on the entire translated tube $y^0+\mathcal B_{N,\eta}$. The diffuse bulk part in (14) has
$\sum_i\|y_i^{\mathrm{bulk}}\|_{\mathrm{op}}^2=x_b^2/M$.
The triangle inequality for the commutator row gives a bulk cross contribution to $|\sqrt{U(y^0+z)}-\sqrt{U(y^0)}|$ of at most

$$
2x_b\eta\sqrt{\frac{N+1}{N}},
$$

and the pure-$z$ contribution is at most $K\eta^2\sqrt d/N$. For the outlier, with $P$ its rank-one projection,

$$
y_9^0=gP-\frac vM I,\qquad
\sum_j\|[y_9^0,z_j]\|_{\mathrm{HS}}^2
=2g^2\sum_j\|Pz_j(1-P)\|_{\mathrm{HS}}^2
\le\frac{2g^2K^2\eta^2}{N}.
\tag{29}
$$

After the potential normalization this adds at most $K|g|\eta\sqrt d/N=o(1)$. Therefore, uniformly on the tube,

$$
\left|\sqrt{U(y^0+z)}-\sqrt{U_*}\right|
\le q_{\eta,N}:=
2x_b\eta\sqrt{\frac{N+1}{N}}
+K\eta^2\frac{\sqrt d}{N}
+K|g|\eta\frac{\sqrt d}{N}
=q_\eta+o(1).
\tag{30}
$$

This rank-one estimate avoids any loss from the different $N^{-1/3}$ outlier and $N^{-1/2}$ diffuse operator scales. Choose the fixed radius so that

$$
\eta<\min(x-x_0,R-x),\qquad
\sqrt{U_*}-q_\eta>\sqrt{u_0}.
\tag{31}
$$

Then for all large $N$, the whole tube lies in the strict annular floor domain and

$$
U(y^0+z)\le U_{+,N}:=(\sqrt{U_*}+q_{\eta,N})^2.
\tag{32}
$$

## Uniform moment condition on the tube

For $T_y\xi=(y_i\xi)_i$, one has $T_y^*T_y=\sum_i y_i^2$ and

$$
\|T_z\|\le K\eta N^{-1/2}.
\tag{33}
$$

The seed has largest singular value $x\sqrt p\asymp N^{-1/3}$ and every other singular value $x\sqrt{(1-p)/M}=O(N^{-1/2})$. The singular-value variational inequality, together with $x-\eta\le|y^0+z|\le x+\eta$, yields uniformly

$$
\lambda_1(Q(y^0+z))
=\frac{cx^2}{|y^0+z|^2}N^{-2/3}(1+O(N^{-1/6})),
\qquad \lambda_j(Q(y^0+z))\le\frac C N\quad(j\ge2).
\tag{34}
$$

Set

$$
c_-:=\frac{cx^2}{(x+\eta)^2},\qquad
c_+:=\frac{cx^2}{(x-\eta)^2}.
\tag{35}
$$

The trace-one constraint is essential for the second moment: Cauchy–Schwarz on the other $N-1$ eigenvalues gives

$$
Z\ge N\lambda_1^2+\frac{N(1-\lambda_1)^2}{N-1}-1
=\frac{(N\lambda_1-1)^2}{N-1}
\ge(c_-^2+o(1))N^{-1/3}.
\tag{36}
$$

Moreover (34) implies
$p_2\le\lambda_1^2+(C/N)(1-\lambda_1)=O(N^{-1})=o(\lambda_1)$.
The exact variance identity then gives

$$
W=N^2\sum_j\lambda_j(\lambda_j-p_2)^2
\ge N^2\lambda_1(\lambda_1-p_2)^2
\ge c_-^3+o(1).
\tag{37}
$$

Thus the entire tube satisfies

$$
Z>\kappa N^{-1/3},\qquad Z>z_0\ \text{or}\ W>\eta_0,
\tag{38}
$$

provided $c_-^2>\kappa$ and $c_-^3>\eta_0$. We use the $W$ alternative; the fixed $Z>z_0$ alternative is not claimed. These inequalities are always possible by first choosing $c>\max(\sqrt\kappa,\eta_0^{1/3})$ and then taking $\eta$ small enough.

If an additional critical cap $\rho<2b_0N^{-1/3}$ is imposed, it is retained when $c_+<4b_0^2$. A sufficient strict compatibility condition for all three margins is

$$
\max(\sqrt\kappa,\eta_0^{1/3})<4b_0^2.
\tag{39}
$$

Without this compatibility the construction still gives the annular floor plus moment gate, with no claim about that extra cap. No $N$-dependent shrinkage of the $9d$-dimensional tube radius is involved.

## Full phase lower bound

The norm estimate in (2) and the eigenvalue variational inequality imply, for every $z\in\mathcal B_{N,\eta}$,

$$
\operatorname{Tr}_{\mathcal F}e^{-2ud\Phi(y^0+z)}
\ge e^{-8\sqrt2ud\eta}
\operatorname{Tr}_{\mathcal F}e^{-2ud\Phi(y^0)}.
\tag{40}
$$

This comparison is for the entire Clifford trace. It makes no compression to a fermion ground space or to a representation type. For any measurable domain $D$ containing the tube, (28), (32), and (40) give the finite-$N$ inequality

$$
\boxed{\quad
\mathcal Z_N(t,u;D)
\ge\frac1{2\Gamma(9d/2+1)}
\left(\frac{d\eta^2}{4t}\right)^{9d/2}
e^{-2ud(U_{+,N}+4\sqrt2\eta)}
\operatorname{Tr}_{\mathcal F}e^{-2ud\Phi(y^0)}.
\quad}
\tag{41}
$$

Substitute the exact trace (24). Stirling's formula gives

$$
\frac1d\log\left[
\frac1{2\Gamma(9d/2+1)}
\left(\frac{d\eta^2}{4t}\right)^{9d/2}\right]
=\frac92\log\frac{e\eta^2}{18t}+o(1).
\tag{42}
$$

Together with (5) and (30), this proves (6). All radius, floor, and moment conditions hold pointwise throughout the set integrated in (41).

## Endpoint obstruction and limit

Assume the stronger available margin

$$
\boxed{\qquad u_0<\min(x^4/2,4x)
\quad\text{for some }x\in(x_0,R).\qquad}
\tag{43}
$$

Choose $U_*$ strictly between the floor and both upper thresholds, then decrease $\eta>0$ to enforce (31), the desired moment margins, and

$$
\gamma:=4x-(\sqrt{U_*}+q_\eta)^2-4\sqrt2\eta>0.
\tag{44}
$$

For each fixed $q>0$, using $\log\cosh s\ge s-\log2$ gives

$$
F(t,qt)\ge
2q\gamma t-\frac92\log t
+\frac92\log\frac{e\eta^2}{18}+4\log2.
\tag{45}
$$

It follows that the full phase integral has a positive extensive lower exponent for all sufficiently large fixed $t$. Its lower exponent also tends to $+\infty$ as $t\downarrow0$, directly from (6). Thus a proposed negative exponent for this containing domain cannot hold at either endpoint of the fixed-$t$ range.

The available inequality $u_0<625/(72R^2)$ by itself does not imply (43) for arbitrary $R$; the actual floor and radius must be used. In particular the potential floor has not been dropped or replaced by a commuting center with $U=0$.

For the single-tube estimate, the following limits remain. The two-tube theorem later in this note resolves the intermediate-temperature issue when the outer radius is sufficiently large and the actual domain contains both tubes.

* Equation (6) alone is not proved positive at every intermediate $t$. At a fixed moderate outer radius, a negative phase upper exponent at some intermediate fixed $t$ remains possible.
* A mere inclusion $D\subset\{x_0<x<R,U>u_0\}$, even with moment conditions, does not imply that $D$ contains the tube. An additional actual cutoff can remove it. The lower bound applies to the full displayed domain, to its optional compatible cap, or to any domain for which tube containment is established.
* A full-Clifford classical lower bound does not provide a lower bound for the Gauss-projected heat trace, nor for the native count. The accepted physical heat comparison runs in the opposite direction and cannot be inverted.
* This construction constrains a pointwise $U$-sensitive fermion envelope and the full classical phase integral. It does not settle the physical quantum spectral question.

The exact Pauli frequency independence, its persistence inside the genuine moment gate, and the complete positive-floor lower bound (41) will now be used in two further results.

## General macroscopic decoupling in a native cap

The fixed-family calculation has a more general counterpart. Let

$$
a_N\longrightarrow0,\qquad \sqrt N\,a_N\longrightarrow\infty,
\tag{D1}
$$

and let $y^{(N)}$ be any sequence of actual traceless Hermitian nine-matrix tuples satisfying

$$
x_0\le |y^{(N)}|=x_N\le R,\qquad
U(y^{(N)})\le U_{\max},\qquad
\left\|\sum_i(y_i^{(N)})^2\right\|^{1/2}
\le \frac{a_Nx_N}{16}.
\tag{D2}
$$

Here $x_0,R,U_{\max}$ are fixed. For every fixed $v>0$, there is a new actual tuple $z^{(N)}$, in the same full-$N$ color space, such that

$$
\boxed{\begin{gathered}
|z^{(N)}|=x_N,\qquad
U(z^{(N)})=U(y^{(N)})+v,\qquad
\rho(z^{(N)})<a_N,\\
|z^{(N)}-y^{(N)}|\longrightarrow0.
\end{gathered}}
\tag{D3}
$$

For every fixed compact interval of $u>0$, the complete Clifford pressures therefore obey

$$
\boxed{\quad
\frac1d\log
\frac{\operatorname{Tr}_{\mathcal F}e^{-2ud\Phi(z^{(N)})}}
{\operatorname{Tr}_{\mathcal F}e^{-2ud\Phi(y^{(N)})}}
\longrightarrow0
\quad\text{uniformly in }u.
\quad}
\tag{D4}
$$

The output also has a fixed positive $Z$ lower bound and satisfies every fixed alternative $Z>z_0$ or $W>\eta_0$, for all sufficiently large $N$. This includes the genuine moment restriction used above. The critical scale $a_N=N^{-1/3}$ and every slower vanishing cap satisfy (D1).

This theorem is about actual coefficients and their complete fermion traces. Its color compression is a construction of a nearby coefficient tuple, not a map on a physical state or a compression of the fermion module.

To prove it, suppress the index $N$ and choose

$$
k=\left\lceil\frac{256vN}{d\,a^4x^4}\right\rceil,
\qquad m=2k,\qquad M=N-m.
\tag{D5}
$$

Then $m/N\to0$, so $M>0$ for large $N$. Let $P^\perp$ project onto $m$ smallest eigenvalues of $Q_y=\sum_i y_i^2$. Since $\operatorname{Tr}Q_y=x^2$,

$$
\operatorname{Tr}(P^\perp Q_y)\le\frac{mx^2}{N}.
$$

On the $M$-dimensional range of $P$, define traceless compressed coefficients

$$
\widetilde y_i=Py_iP-\alpha_iP,\qquad
\alpha_i=M^{-1}\operatorname{Tr}(Py_iP).
$$

The original tracelessness, Cauchy--Schwarz on the discarded block, and orthogonality of matrix blocks give

$$
\sum_i\alpha_i^2\le\frac{m^2x^2}{NM^2},\qquad
|\widetilde y-y|^2
\le\frac{2mx^2}{N}+\frac{m^2x^2}{NM},
\tag{D6}
$$

$$
\sum_i\widetilde y_i^2
\le2PQ_yP+2\sum_i\alpha_i^2P.
\tag{D7}
$$

In particular $\widetilde x^2:=|\widetilde y|^2=x^2+o(1)$, and its operator radius is at most $a x/8$ for all sufficiently large $N$. To check the scalar correction relative to $a^2x^2$, use

$$
\frac{m^2}{NM^2a^2}
=O\!\left(\frac1{N^3a^2}+\frac1{N^5a^{10}}\right)=o(1).
$$

The accepted derivative bound for $U$ implies the locally Lipschitz estimate

$$
|\nabla\sqrt U|\le2\sqrt{d/N}\,r,
\qquad r=\left\|\sum_i y_i^2\right\|^{1/2}.
\tag{D8}
$$

At the zero set it follows by the same commutator-row norm inequality, or by a regularization of $\sqrt U$. Along the line segment between $y$ and $\widetilde y$, the row-operator radius is at most $Cax$. Equations (D6) and (D8) consequently show

$$
|\sqrt{U(\widetilde y)}-\sqrt{U(y)}|
\le Ca\sqrt m
=O\!\left(a+\frac1{\sqrt N\,a}\right)=o(1).
\tag{D9}
$$

Since the original $U$ is bounded, $U(\widetilde y)=U(y)+o(1)$.

For a temporary parameter $w\in[v/2,3v/2]$, put on each of the $k$ discarded two-dimensional color blocks

$$
B_1=b\sigma_3,\qquad B_2=b\sigma_1,\qquad B_i=0\ (i\ge3),
\qquad b^4=\frac{wN}{4dk}.
\tag{D10}
$$

These blocks are individually traceless. Their total squared Hilbert--Schmidt norm and quartic energy are exactly

$$
\mu(w)=4kb^2=2\sqrt{\frac{wNk}{d}}=o(1),
\qquad
\frac d{2N}\sum_{\text{blocks}}\|[B_1,B_2]\|_{\rm HS}^2=w.
\tag{D11}
$$

The $o(1)$ is uniform on this fixed $w$ interval. Scale the compressed bulk by

$$
s(w)=\left(\frac{x^2-\mu(w)}{\widetilde x^2}\right)^{1/2}=1+o(1)
$$

and take the direct sum with the blocks (D10). The resulting tuple has radius exactly $x$, and its quartic energy is

$$
s(w)^4U(\widetilde y)+w=U(y)+w+o(1)
\tag{D12}
$$

uniformly in $w$. By continuity and the strict endpoint margins, there is $w_N\to v$ for which (D12) equals $U(y)+v$ exactly.

The normalized quadratic eigenvalue in each inserted block is

$$
\lambda_s=\frac{2b^2}{x^2}
=\frac1{x^2}\sqrt{\frac{w_NN}{dk}}
\le a^2\sqrt{\frac{3}{512}}.
\tag{D13}
$$

Together with (D7) and $s(w_N)\to1$, this proves the strict cap in (D3). Equations (D6), (D11) and the small scaling change prove its Hilbert--Schmidt convergence.

The full Clifford norm bound and the eigenvalue variational inequality give, for any two tuples,

$$
\left|
\frac1d\log\operatorname{Tr}e^{-2ud\Phi(z)}
-\frac1d\log\operatorname{Tr}e^{-2ud\Phi(y)}
\right|
\le2u\|\Phi(z-y)\|
\le8\sqrt2\,u\,|z-y|.
\tag{D14}
$$

No commutation of the two Yukawa matrices is needed. Applying (D14) proves (D4).

Finally check the actual moment gate. The inserted quadratic eigenvalue $\lambda_s$ has multiplicity $2k$, and

$$
N(2k)\lambda_s^2=\frac{2w_NN^2}{d x^4},
\qquad
N\lambda_s\asymp\sqrt{N/k}\longrightarrow\infty.
\tag{D15}
$$

The remaining quadratic eigenvalues have total mass $1-\mu(w_N)/x^2$. Cauchy--Schwarz on the $M$ bulk entries therefore gives

$$
Z\ge
\frac{2w_NN^2}{d x^4}
+\frac{N}{M}\left(1-\frac{\mu(w_N)}{x^2}\right)^2-1
\ge\frac{2v}{x^4}-o(1).
\tag{D16}
$$

If $p_2\ge\lambda_s/2$, then $Z+1=Np_2\ge N\lambda_s/2\to\infty$. Otherwise the exact weighted-variance identity gives

$$
W\ge N^2(2k)\lambda_s(\lambda_s/2)^2
=\frac12(N\lambda_s)(Nk\lambda_s^2)\longrightarrow\infty.
\tag{D17}
$$

Thus the alternative $Z>z_0$ or $W>\eta_0$ holds eventually, and (D16) also implies $Z>\kappa N^{-1/3}$ for every fixed $\kappa$. This proves the theorem with all moment and cap conditions visible.

In particular, at the level of complete Gibbs pressure, a fixed increase in $U$ need not cause any further extensive fermion loss. The actual joint integrand does, of course, retain its scalar loss $-2uv$: (D3)--(D4) say precisely that this loss cannot be universally strengthened by an additional fermion penalty based only on that increase in $U$. The small-block construction alone gives no positive-volume lower bound; the fixed-thickness tube above supplies that separate ingredient.

## Two tubes and all thermal parameters

The single-tube endpoint obstruction can be made complete for a family of sufficiently large annuli. The required domain containment is explicit.

Let the outer radius $R$ vary, and assume the source inner radius is bounded above by a fixed $\overline x_0$. Suppose its potential floor satisfies

$$
0<u_0(R)\le A_0/R^2
\tag{T1}
$$

with fixed $A_0$. Assume the moment thresholds $\kappa$ and $\eta_0$ in (38) are bounded above by fixed constants. The fixed $Z>z_0$ alternative is not needed because the tubes satisfy the $W$ alternative.

Choose a fixed inner center radius $x_A>\max(\overline x_0,1)$ and fixed $0<U_*<x_A^4/2$. Choose $\eta_A>0$ so that

$$
\eta_A<x_A-\overline x_0,\qquad
2x_A\eta_A+20\eta_A^2<\sqrt{U_*}/2.
$$

The floor margin then holds for all sufficiently large $R$. Choose the outlier constant $c$ with fixed strict margins for (38). Decrease $\eta_A$ if necessary. This constructs an inner tube of radius $\eta_A$, independent of $R$ and $N$.

For the outer tube take

$$
x_B=R/2,\qquad \eta_B=b/x_B=2b/R
\tag{T2}
$$

with a fixed sufficiently small $b>0$. Then

$$
q_{\eta_B}=2b+20b^2/x_B^2<\sqrt{U_*}/2
$$

for all sufficiently large $R$. The same $U_*$ and a fixed outlier constant give the outer floor and moment margins. Its potential and fermion perturbation budget is bounded independently of $R$:

$$
K_B:=(\sqrt{U_*}+q_{\eta_B})^2+4\sqrt2\eta_B
\le K_*.
\tag{T3}
$$

Both tubes obey any cap with $a_NN^{1/3}\to\infty$. A critical cap requires the explicit compatibility in (39), with a common strict margin for the two tubes. The domain $D_{N,R}$ must actually contain the two translated sets (27). The full open annular floor and moment domain has this property under the stated margins; an arbitrary subdomain or analysis mask need not.

Let $u=qt$ with $q\ge1$. Applying (6) to each tube, and using $\log\cosh s\ge0$ on the inner one, gives

$$
\liminf_{N\to\infty,\ N\ {\rm odd}}
\frac1d\log\mathcal Z_N(t,u;D_{N,R})
\ge \max\{A_R(u,q),B_R(u,q)\},
\tag{T4}
$$

where, with constants independent of $R,u,q$,

$$
\begin{aligned}
A_R(u,q)&=\frac92\log\frac qu+C_A-2K_Au,\\
B_R(u,q)&=\frac92\log\frac qu+C_B-9\log R
+(4R-2K_*)u.
\end{aligned}
\tag{T5}
$$

Here

$$
K_A=(\sqrt{U_*}+q_{\eta_A})^2+4\sqrt2\eta_A,\qquad
C_A=\frac92\log\frac{e\eta_A^2}{18}+8\log2,
$$

and one can take $C_B=\frac92\log(2eb^2/9)+4\log2$, using $\log\cosh(2ux_B)\ge2ux_B-\log2$.

For every fixed $L\ge0$, there are constants $R_L,C_L$ such that, for $R\ge R_L$ and all fixed $u>0,q\ge1$,

$$
\boxed{\quad
\liminf_{N\to\infty,\ N\ {\rm odd}}
\frac1d\log\mathcal Z_N(u/q,u;D_{N,R})
-\frac{Lu}{R^2}
\ge\frac92\log q+\frac92\log\frac R{\log R}-C_L.
\quad}
\tag{T6}
$$

To prove (T6), put $u_R=3\log R/R$. If $u\le u_R$, the inner bound minus $Lu/R^2$ is at least

$$
\frac92\log q+\frac92\log\frac R{\log R}
+C_A-\frac92\log3-(2K_A+L/R^2)\frac{3\log R}{R}.
$$

The last term has absolute value at most one for large $R$. If $u\ge u_R$, the outer bound minus $Lu/R^2$ has linear coefficient

$$
4R-2K_*-L/R^2\ge3R.
$$

Its derivative in $u$ is positive on $[u_R,\infty)$ for large $R$. At $u_R$ it is at least

$$
\frac92\log q+\frac92\log\frac R{\log R}
+C_B-\frac92\log3.
$$

These two cases prove (T6). All parameters are fixed before the limit in $N$; the assertion concerns the entire class of fixed-parameter heat bounds, not an unproved uniform remainder for parameters growing with $N$.

Since the right side of (T6) tends to $+\infty$ with $R$, the full positive-floor phase integral has a positive extensive lower exponent at every fixed thermal parameter once the containing annulus is sufficiently large. This conclusion retains the entire intermediate-temperature range. It is more than the observation that one particular Gaussian envelope has a positive exponent.

## Full Casimir correlation does not remove this phase obstruction

The same two-tube theorem applies before a Schatten separation of Casimir and Yukawa. Use the accepted kinetic allocation, writing its retained kinetic fraction as $0<\sigma\le1$:

$$
H_D\ge \sigma K_D+g_{N,R}+f_N(C_F)+2U+2\Phi,
\tag{J1}
$$

$$
\begin{aligned}
g_{N,R}&=(1-\sigma)\frac{h^2(n-2)^2}{4R^2},\\
f_N(c)&=\frac{\eta h^2}{R^2}
\left[\frac{n-2}{18(N-1)}c+\frac{c^2}{324(N-1)^2}\right]
+\frac{\zeta h^2}{4a_N^2R^2}c,\qquad
\eta+\zeta=1-\sigma.
\end{aligned}
\tag{J2}
$$

The orbit term is included only when the actual cap is available. The accepted full fermion highest-weight bound gives $0\le C_F\le24Nd$. Direct substitution yields the simple uniform estimate

$$
h^2p_N(C_F)
\le12\frac N{N-1}+\frac{16}{9}\left(\frac N{N-1}\right)^2
<32.
\tag{J3}
$$

On a nonempty cap $a_N^2\ge1/N$, its orbit counterpart satisfies

$$
\frac{h^2C_F}{4a_N^2}
\le\frac{6N}{d a_N^2}\le8.
\tag{J4}
$$

Therefore on the complete Fock module

$$
0\le f_N(C_F)\le\frac{32(1-\sigma)}{R^2}I,\qquad
0\le g_{N,R}\le\frac{81(1-\sigma)}{4R^2}.
\tag{J5}
$$

For $Y=2\Phi(y)$ and $b\ge0$, the eigenvalue variational inequality, followed by scalar exponentiation of eigenvalues, gives

$$
\operatorname{Tr}e^{-b(f_N(C_F)+Y)}
\ge e^{-32b(1-\sigma)/R^2}\operatorname{Tr}e^{-bY}.
\tag{J6}
$$

Also positivity directly gives

$$
\operatorname{Tr}\!\left(e^{-bf_N(C_F)}e^{-bY}\right)
\ge e^{-32b(1-\sigma)/R^2}\operatorname{Tr}e^{-bY}.
\tag{J7}
$$

No commutation of $C_F$ and $\Phi$ is used. Thus the obstruction concerns the complete joint finite-dimensional factor both before and after its Golden--Thompson comparison. It does not depend on a Schatten loss.

To state its implication for the explicit heat method precisely, let $S_G(s,\ell;R)$ be the accepted Gauss kinetic exponent. It satisfies, for all $s,\ell>0$,

$$
S_G(s,\ell;R)\ge c_G-\frac{81s}{4R^2},
\qquad c_G=8\log2-\frac{31}{25}>0.
\tag{J8}
$$

This follows by completing the square in $R^2\ell^2/(4s)-(9/2)\ell$ and retaining the nonnegative term $-9\log(1-e^{-\ell})$. The leading exponent of the explicit native upper comparison, with the full joint Casimir--Yukawa trace retained, is the exponent of

$$
\begin{aligned}
\mathcal M_N={}&e^{-td\,g_{N,R}}
\exp\!\left\{d(1-1/q)S_G(\sigma t,\ell;R)\right\}\\
&\times\left[
k_{\sigma td}\int_{D_{N,R}}e^{-2udU(y)}
\operatorname{Tr}e^{-ud(f_N(C_F)+2\Phi(y))}\,dy
\right]^{1/q},
\qquad u=qt.
\end{aligned}
\tag{J9}
$$

The polynomial factor in the accepted kinetic upper bound does not change this exponent. Formula (J9) is the value of an upper comparison, not the physical heat trace itself.

Because $k_{\sigma td}\ge k_{td}$, equations (J5)--(J8) and (T6), with $L=53>32+81/4$, imply

$$
\boxed{\quad
q\liminf_{N\to\infty,\ N\ {\rm odd}}
\frac1d\log\mathcal M_N
\ge(q-1)c_G+\frac92\log q+\frac92\log\frac R{\log R}-C_{53}.
\quad}
\tag{J10}
$$

Indeed all negative radial and kinetic contributions after multiplication by $q$ are bounded below by $-81u/(4R^2)$; the Casimir trace adds at most $-32u/R^2$. These are precisely the costs absorbed by $L=53$. Hence for sufficiently large $R$ the leading exponent in (J9) is strictly positive for every fixed $t>0$, $q\ge1$, $0<\sigma\le1$, and $\ell>0$. It remains positive after any further upper estimate of that same joint phase factor. In particular, refining only its quartic integral or its full Casimir--Yukawa correlation cannot produce a negative exponent for these containing domains.

The argument applies to any replacement kinetic envelope with the same form of lower bound (J8), with another positive $c_G$ and a fixed coefficient of $s/R^2$. It does not apply to a sharp Casimir projection or another positive weight that may annihilate the tubes, nor to a heat estimate retaining the actual transverse differential operator instead of the bounded Casimir floor.

In particular, the new joint Gauss envelope in [the Casimir band heat calculation](core-casimir-band-heat.md), equations (23)--(24), satisfies

$$
S_{G,\mathrm{joint}}(s,\ell;R)
\ge c_G^{\mathrm{joint}}-\frac{81s}{4R^2},
\qquad c_G^{\mathrm{joint}}=20\log2-\frac92\log9>0.
\tag{J11}
$$

Complete the same square, use $-8\log(1-e^{-\ell})\ge0$, and use $-\log(1+e^{-\ell})\ge-\log2$. Thus (J10) remains valid with $c_G^{\mathrm{joint}}$ when using this new envelope. If the old and new kinetic bounds are replaced by their minimum, the same conclusion holds with $\min(c_G,c_G^{\mathrm{joint}})>0$. The sharper kinetic entropy therefore preserves the stated large-annulus obstruction.

## Remaining quantum interface

The new exact conclusions are the variable-$U$ full-frequency family, its positive-volume realization inside the actual moment gate, the general small-color-block decoupling theorem, and the all-parameter obstruction (T6), (J10) for sufficiently large containing annuli. The strongest earlier upper bounds remain valid; the present lower bounds identify where those classical interfaces cannot close the problem.

At a fixed moderate $R$, an intermediate-parameter negative upper exponent is not excluded by this argument. At any $R$, an actual coefficient mask or a sharp fermion restriction can remove the constructed sets; the lower proof then requires a new containment or weighted lower bound and cannot simply be reused. The pointwise coefficient construction (D3) is not such a weighted lower bound.

The full Clifford phase lower bound cannot be inverted into a lower bound for the physical heat trace. Its negative classical potential is compatible with a compensating transverse kinetic zero-point energy. The accepted spherical and orbit Casimir floors have size $O(R^{-2})$, whereas the explicit tube has Yukawa ground energy of size $-R$. A method retaining that transverse quantum energy, or a proved actual mask excluding the tube, is therefore a distinct remaining route. Nothing here assumes balanced capture, finite internal kernel multiplicity, ordinary positive-spectrum discreteness, or a restricted Spin(9) or parity sector. The original existence question is still unresolved.

## Sixty-eighth-batch continuation

The [sixty-eighth-batch thermal band theorem](core-thermal-casimir-band.md) proves that the constructed pressure survives the actual high-Casimir projection and some fixed shrinking Casimir bands on a fixed spatial volume fraction, even for the compressed Clifford exponential. The surviving band may depend on the common thermal parameter; independent band times, actual band kinetic and genuine quantum heat remain separate.
