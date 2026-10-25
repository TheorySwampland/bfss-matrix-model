# Invariant moments of the thermal gauge character

Batch-94 update: the [direct orbital Ward estimate](core-orbit-ward-character.md) and [full-inertia determinant](core-full-inertia-determinant.md) keep the complete spatial displacement and the actual thermal commutator orientation in one comparison. The former has no extra normalization constant; the latter pays an explicit extensive constant while retaining every inertia eigenvalue. Positive tensor monotonicity also extends the clipping argument below to an arbitrary positive displacement background.

## Result and scope

Positive tensor-invariant moments replace the group concentration estimate in the preceding batch. The resulting finite-rank bound retains the complete spectrum of the actual spin-averaged Majorana mixedness. It combines with the physical bosonic displacement inside one group integral, with no Hölder loss and no change of interaction time.

A spectral clipping argument also improves the radius-only estimate. Its explicit convex envelope uses the actual Yukawa second moment and permits arbitrarily large individual frequencies. The same theorem strengthens the thermal low-Casimir estimate and can be evaluated exactly on the actual Pauli fiber.

These are upper bounds for the actual full Gaussian thermal multiplier and its physical heat interface. They do not establish a negative complete spatial exponent, a strict summed capacity below $256$, or the original positive point-spectrum conclusion. New batch-93 mathematical conclusions await independent review.

## Positive tensor moments

Let $V=\mathfrak{su}(N)$ with its real Hilbert--Schmidt metric, $d=N^2-1$, and let $O_g=\operatorname{Ad}_g$. For a positive real symmetric matrix $M$ on $V$, put

$$
F_M(g)=\operatorname{Tr}(MO_g),\qquad
\Pi_k=\int_{SU(N)}O_g^{\otimes k}\,dg,\qquad
b_{N,k}=\operatorname{rank}\Pi_k.
\tag{1}
$$

Haar averaging of an orthogonal representation is the orthogonal projection onto its invariant vectors. Consequently, for every integer $k\ge0$,

$$
\boxed{
\int F_M(g)^k\,dg
=\operatorname{Tr}(M^{\otimes k}\Pi_k)\ge0,
\qquad
0\preceq M\preceq aI
\ \Longrightarrow\
\int F_M^k\le a^k b_{N,k}.
}
\tag{2}
$$

This remains true for odd $k$, although $F_M$ need not be positive pointwise. It is positivity of the tensor projection that licenses termwise comparison of the exponential series.

There is a stronger retained-spectrum moment bound. For $b_{N,k}>0$, diagonalize $M$ and use the nonnegative diagonal entries of $\Pi_k/b_{N,k}$ as a probability distribution on $k$ indices. Each one-factor marginal is $I/d$: its partial trace commutes with the irreducible complexified adjoint representation and has trace one. Ordinary Hölder for that probability distribution gives

$$
\boxed{
\int F_M(g)^k\,dg
\le\frac{b_{N,k}}d\operatorname{Tr}(M^k).
}
\tag{3}
$$

If $b_{N,k}=0$, both sides vanish; $k=0$ is interpreted separately as one. No assumption on the orientation of the eigenvectors of $M$ is used.

The needed invariant count is

$$
b_{N,k}\le {!k},\qquad
!k=k!\sum_{j=0}^k\frac{(-1)^j}{j!},
\qquad
\sum_{k=0}^\infty\frac{!k}{k!}z^k=\frac{e^{-z}}{1-z}
\quad(0\le z<1).
\tag{4}
$$

Here $!k$ is the number of permutations without a fixed point. To prove the bound, complexify $V$ as the traceless subspace of $\operatorname{End}(\mathbb C^N)$. Schur--Weyl duality says that the invariant tensors in the full $k$-fold endomorphism space are spanned by permutation contractions. This precise all-rank spanning statement is [Collins--Śniady, Theorem 2.1 and Proposition 2.2](https://arxiv.org/pdf/math-ph/0402073v1), read in the primary version. Project each endomorphism factor onto its traceless part. A contraction with a one-cycle has an identity in that factor and is killed. The remaining derangement contractions span the invariant traceless tensors, whether or not they are linearly independent at this rank. Inclusion--exclusion gives the last two formulas in (4).

Define the exact scalar moment generator

$$
\begin{aligned}
\Psi_N(z)
&=\int e^{z\operatorname{Tr}O_g}\,dg
=e^{zd}J_N(z),\\
J_N(z)
&=\int e^{-z(N^2-|\operatorname{Tr}_{\mathbb C^N}g|^2)}\,dg.
\end{aligned}
\tag{5}
$$

The adjoint character is $|\operatorname{Tr}g|^2-1$. The exact Bessel expression and full large-rank rate of $J_N$ are established in [the displacement note](core-orbit-displacement-phase.md#the-full-haar-rate).

Since all series here converge absolutely on compact parameter intervals, (2)--(4) imply

$$
\boxed{
\begin{aligned}
\int e^{F_M(g)}\,dg
&\le\frac1d\operatorname{Tr}\Psi_N(M)
\le\Psi_N(a),\qquad 0\preceq M\preceq aI,\\
\Psi_N(z)&\le\frac{e^{-z}}{1-z},\qquad0\le z<1.
\end{aligned}
}
\tag{6}
$$

The first line holds for every finite $a$, including above the subcritical interval. The scalar functional calculus in its middle expression is applied to the positive matrix $M$. No scalar pointwise inequality $F_M\le a\operatorname{Tr}O_g$ is asserted.

## The actual Gaussian character and spectral clipping

Use the full thermal covariance convention of [the mixedness theorem](core-thermal-mixedness-character.md). More generally, for any even Gaussian density on $16d$ Majoranas, define

$$
S=I+K^2,\qquad
M=\operatorname{Tr}_{\mathbb R^{16}}S,\qquad
0\preceq M\preceq16I,\qquad
\chi_K(g)=\operatorname{Tr}(\rho_KU_g).
\tag{7}
$$

The preceding orientation-sensitive determinant inequality gives

$$
|\chi_K(g)|
\le
\exp\!\left[-\frac18
\operatorname{Tr}\{M(I-O_g)\}\right].
\tag{8}
$$

The trace is real. Moreover $I-(O_g+O_g^T)/2\succeq0$. Thus every positive lower matrix $0\preceq Q\preceq M$ may replace $M$ in the exponent in (8), producing a weaker but valid upper bound. In particular spectral clipping is legitimate; it changes an auxiliary comparison matrix, not the physical density.

Let $p>0$, let $m_1,\ldots,m_d$ be the eigenvalues of $M$, and put

$$
Z=\frac p8M,\qquad
C_\lambda=\min(Z,\lambda I),\qquad
\mathcal D_{p,M}(\lambda)
=\operatorname{Tr}(\lambda I-Z)_+
=\sum_{j=1}^d\left(\lambda-\frac{pm_j}{8}\right)_+.
\tag{9}
$$

For a nonnegative displacement coefficient $b$, combine its factor with the clipped character before averaging:

$$
\begin{aligned}
&\int e^{-b(N^2-|\operatorname{Tr}g|^2)}
|\chi_K(g)|^p\,dg\\
&\quad\le
e^{-bd-\operatorname{Tr}C_\lambda}
\int
\exp\!\left[\operatorname{Tr}\{(bI+C_\lambda)O_g\}\right]\,dg\\
&\quad\le
e^{-bd-\operatorname{Tr}C_\lambda}\Psi_N(b+\lambda).
\end{aligned}
\tag{10}
$$

Both matrices in the last moment comparison are positive. Equation (5) now proves the principal finite-rank theorem:

$$
\boxed{
\int e^{-b(N^2-|\operatorname{Tr}g|^2)}
|\chi_K(g)|^p\,dg
\le
\inf_{0\le\lambda\le2p}
e^{\mathcal D_{p,M}(\lambda)}J_N(b+\lambda).
}
\tag{11}
$$

The endpoint $\lambda=0$ is the pure displacement comparison. For fixed $\lambda$, $C_\lambda$ maximizes the trace among all $0\preceq C\preceq Z$ with $C\preceq\lambda I$: ordered eigenvalue monotonicity gives $\operatorname{Tr}C\le\sum_j\min(\lambda,\lambda_j(Z))$. Thus (11) is optimal within this clipping followed by scalar moment domination. It is not claimed optimal among all estimates of the physical integral. Taking $\lambda>2p$ only increases $\Psi_N(b+\lambda)$ with the remaining prefactor fixed, so it cannot improve this family.

The spectrum-sensitive middle bound in (6) gives another legitimate finite-rank option:

$$
\int e^{-b(N^2-|\operatorname{Tr}g|^2)}
|\chi_K(g)|^p\,dg
\le
\frac{e^{-bd-\operatorname{Tr}C_\lambda}}d
\operatorname{Tr}\Psi_N(bI+C_\lambda).
\tag{12}
$$

One may compare (12) and (11). A small spectral weight at a large eigenvalue is retained in (12); it is not silently deleted from the exponential average.

## A simple extensive bound

For $0<a\le16$ write

$$
r_a=\frac{\operatorname{Tr}\min(M,aI)}a,
\qquad 0\le r_a\le d.
\tag{13}
$$

Fix $p\ge1$ and use $a=8$. For every $0\le\lambda<1$, the cap $8\lambda/p$ used in (9) is at most eight, so its normalized clipped trace is at least $r_8$. The subcritical bound in (6) therefore yields

$$
\int|\chi_K(g)|^p\,dg
\le\frac{e^{-\lambda(r_8+1)}}{1-\lambda}.
\tag{14}
$$

Choose $\lambda=r_8/(1+r_8)$. This proves

$$
\boxed{
\int|\chi_K(g)|^p\,dg
\le(1+r_8)e^{-r_8},
\quad p\ge1,\qquad
r_8\ge\frac{\operatorname{Tr}M}{16}.
}
\tag{15}
$$

The last inequality follows from $\min(m,8)\ge m/2$ for $0\le m\le16$. Even this simpler form improves the preceding total-mixedness exponent by a factor of eight at leading order; clipping can give a larger gain. The polynomial prefactor is displayed rather than absorbed into an unspecified finite-rank constant.

For example, using only $f=\operatorname{Tr}M/(16d)$ and the cap $M\le16I$ gives the large-rank lower deficit

$$
\begin{aligned}
\mathscr H(f)
&=\sup_{0\le\lambda\le2}
\{\mathscr I(\lambda)-\lambda(1-f)\}\\
&=
\begin{cases}
f,&0\le f\le1/4,\\
\dfrac14-\dfrac12\log[2(1-\sqrt f)],
&1/4\le f\le(3+2\sqrt2)/8,\\
\mathscr I(2)-2(1-f),
&(3+2\sqrt2)/8\le f\le1.
\end{cases}
\end{aligned}
\tag{16}
$$

This is obtained by maximizing the full rate from the displacement note. On its supercritical branch the stationary point is $\lambda=[4\sqrt f(1-\sqrt f)]^{-1}$; the other branches are the transition point one and the endpoint two. Equation (11), with the actual lower spectral tail, is at least as strong as this trace-only specialization.

## Radius-only clipped mixedness

Return to the actual native thermal multiplier at time $\beta=t/h=td$, with $h=d^{-1}$. If $b_j=\beta(Nd)^{-1/2}\nu_j$ are its $8d$ positive-frequency parameters, the accepted exact moment and covariance give

$$
\frac1{8d}\sum_{j=1}^{8d}b_j^2=2t^2r^2,
\qquad
\operatorname{spec}S
=\{\operatorname{sech}^2b_j,\operatorname{sech}^2b_j\}_{j=1}^{8d}.
\tag{17}
$$

For $0<u\le1$, averaging $S$ by unitary conjugations on the spin factor gives $I_{16}\otimes M/16$. Trace concavity of the spectral function $A\mapsto\operatorname{Tr}\min(A,uI)$ therefore gives

$$
\boxed{
r_{16u}
\ge\frac1{16u}\operatorname{Tr}\min(S,uI)
=d\,\frac1{8d}\sum_{j=1}^{8d}
\min\!\left(\frac{\operatorname{sech}^2b_j}{u},1\right).
}
\tag{18}
$$

Trace concavity is sufficient here; no operator-concavity claim about the minimum function is used. One direct proof is $\operatorname{Tr}\min(A,uI)=\operatorname{Tr}A-\operatorname{Tr}(A-uI)_+$, and the second trace is convex. The spin average is a convex combination, or a Haar limit, of unitary conjugates.

The exact lower convex envelope of $z\mapsto\min(\operatorname{sech}^2\sqrt z/u,1)$ is explicit. For $0<u<1$, let $x_u>0$ be the unique solution

$$
\operatorname{sech}^2x_u(1+x_u\tanh x_u)=u,
\qquad
\sigma_u=\frac{\tanh x_u}{x_u(1+x_u\tanh x_u)}.
\tag{19}
$$

Then define

$$
h_u(z)=
\begin{cases}
1-\sigma_u z,&0\le z\le x_u^2,\\
\operatorname{sech}^2\sqrt z/u,&z\ge x_u^2,
\end{cases}
\qquad
h_1(z)=\operatorname{sech}^2\sqrt z.
\tag{20}
$$

For completeness, the derivative of the left side of (19) is $-\operatorname{sech}^2x[\tanh x+x(3\tanh^2x-1)]<0$ for $x>0$. The bracket is positive because it starts at zero and has derivative $2\tanh^2x+6x\tanh x\,\operatorname{sech}^2x$. Thus (19) has exactly one solution. The line in (20) is tangent to the convex function $\operatorname{sech}^2\sqrt z/u$ there and joins $(0,1)$ to that tangent point. It lies below the capped function. Any convex minorant lies below that chord before the tangent point and below the function afterward, proving the envelope assertion. Since $\operatorname{sech}^2\sqrt z$ is itself an admissible convex minorant, $h_u(z)\ge\operatorname{sech}^2\sqrt z$.

Jensen's inequality in (17)--(18) proves the radius-only estimate

$$
\boxed{
r_{16u}\ge d\,h_u(2t^2r^2).
}
\tag{21}
$$

In particular, write $h_*(z)=h_{1/2}(z)$. Its tangent parameters are $x_{1/2}=1.3736816368\ldots$, $x_{1/2}^2=1.8870012393\ldots$, and $\sigma_{1/2}=0.2899525744\ldots$; the defining equation (19), not these rounded values, fixes the bound. Equations (15) and (21) give

$$
\boxed{
\int|\chi_{K_y}(g)|^p\,dg
\le
[1+d\,h_*(2t^2r^2)]
\exp[-d\,h_*(2t^2r^2)],
\qquad p\ge1.
}
\tag{22}
$$

The function $h_*$ equals $2\operatorname{sech}^2\sqrt z$ beyond its tangent point. Thus the improvement over the old total-mixedness estimate is not confined to small time. It still tends to zero as $tr\to\infty$, and it supplies no uniform large-time heat tail by itself.

## Joint physical heat at the unchanged time

For an irreducible tuple with actual inertia gap $\lambda_y$, let

$$
b_y=\frac{\ell d\lambda_y}{4tN\sinh\ell},
\qquad
\mathcal G_{t,\ell}(y)
=\int e^{-q_{t,\ell}|y-gy|^2}|\chi_{K_y}(g)|\,dg,
\qquad
q_{t,\ell}=\frac{\ell d}{4t\sinh\ell}.
\tag{23}
$$

The definitions at $\ell=0$ use their continuous limits. The global commutant chord estimate from the preceding batch gives the displacement factor in (11). Hence

$$
\boxed{
\begin{aligned}
\mathcal G_{t,\ell}(y)
&\le
\inf_{0\le\lambda\le2}
e^{\operatorname{Tr}(\lambda I-M_y/8)_+}
J_N(b_y+\lambda)\\
&\le
\inf_{0\le\lambda\le2}
\exp\!\left\{\lambda d
[1-h_{\lambda/2}(2t^2r^2)]\right\}
J_N(b_y+\lambda).
\end{aligned}
}
\tag{24}
$$

The second line at $\lambda=0$ is interpreted as $J_N(b_y)$. The actual spectral version in the first line is stronger. In particular $\lambda=1$ gives

$$
\mathcal G_{t,\ell}(y)
\le
e^{d[1-h_*(2t^2r^2)]}J_N(b_y+1).
\tag{25}
$$

For coefficients in a fixed compact range, the uniform Haar limit gives the corresponding leading deficit $\mathscr I(b_y+1)-1+h_*(2t^2r^2)$, with the harmless $d/N^2$ correction understood. More generally optimize the second line of (24). These estimates arise directly from positive moments of $b_yI+C_\lambda$ in one group integral. There is no change of Yukawa time or additional kinetic allocation.

For the genuine spectator anchor and fixed-width anchored tube, retain exactly the exponential commutant and perturbation prefactors proved in [the displacement note](core-orbit-displacement-phase.md#the-actual-spectator-block), and use (24) with its corresponding coefficient $b$. No irreducible gap is assigned to a reducible tuple or to a whole scalar patch without proof.

The original physical Golden--Thompson/Mehler interface now reads

$$
\boxed{
\operatorname{Tr}_{\rm ph}e^{-tL_D/h}
\le
k_{t,\ell}\int_D
\exp\!\left\{\frac1h
\left[
\frac{\ell(\ell-2\tanh(\ell/2))}{4t}r^2-2tU(y)
\right]\right\}
Z_F(y,t/h)\,\mathcal G_{\rm bound}(y)\,dy,
}
\tag{26}
$$

where $k_{t,\ell}=[\ell/(4\pi th\sinh\ell)]^{9d/2}$ and $\mathcal G_{\rm bound}$ is any applicable bound above. Without an inertia input, (22) with $p=1$ is valid on the entire physical domain. Proper constant color compressions are first compared by ordinary form restriction to the uncompressed physical operator. No compressed Yukawa exponential is declared Gaussian.

## Thermal low-color consequence

Let $P_c=\mathbf1_{\{C_G\le cNd\}}$ with adjoint Casimir $2N$. The accepted central-projector inequality and Weyl count give

$$
\begin{aligned}
p_c(y)&=\operatorname{Tr}(\rho_yP_c)
\le\left(\sum_{c_\mu\le cNd}(\dim V_\mu)^2\right)^{1/2}
\|\chi_{K_y}\|_2,\\
\left(\sum_{c_\mu\le cNd}(\dim V_\mu)^2\right)^{1/2}
&\le
(1+\lfloor2\sqrt{cNd}\rfloor)^{(N-1)/2}
\exp[4\sqrt2\,c^{1/4}N^2].
\end{aligned}
\tag{27}
$$

On $r\le R$, put $h_R=h_*(2t^2R^2)>0$ and $c_R=(h_R/(16\sqrt2))^4$. Taking $p=2$ in (22) yields

$$
\boxed{
p_{c_R}(y)
\le e^{-h_RN^2/4+O_{t,R}(N\log N)}.
}
\tag{28}
$$

The full $p=2$ optimization in (11) may improve this simple coefficient. For every fixed $s>0$, the same positive trace argument gives $\operatorname{Tr}(\rho_y e^{-sC_G/N})\le p_{c_R}(y)+e^{-sc_Rd}$. These are statements about the explicit full thermal density. They do not establish the corresponding color law for an unknown low-energy source.

## Exact Pauli specialization

For the actual Pauli tuple write $N=2m$, $d=4m^2-1$, $x^2=a^2+b^2$, and

$$
q=\frac{a^2}{x^2},\qquad
\vartheta=2tx\frac{\sqrt d}{N},\qquad
v=\tanh^2\vartheta.
\tag{29}
$$

The one-body field has spectrum $0,\pm\nu_0$, so $S=I-vA_y^2/\nu_0^2$. Spin trace gives $M=16I-16v\Lambda_y/\nu_0^2$. The actual Pauli commutant and its three orthogonal matrix components therefore give

$$
\begin{array}{c|c}
\text{eigenvalue of }M&\text{multiplicity}\\ \hline
16&m^2-1\\
16(1-vq)&m^2\\
16(1-v)&m^2\\
16(1-v+vq)&m^2 .
\end{array}
\tag{30}
$$

For balanced amplitudes $q=1/2$, choose $\lambda=2-v$ in (11) with $p=1$ and $b=0$. Only the lowest mixedness band contributes to the positive-part penalty. This gives the exact finite-rank estimate

$$
\boxed{
\int|\chi_{K_y}(g)|\,dg
\le e^{vm^2}J_N(2-v).
}
\tag{31}
$$

When $v$ converges, its leading deficit is $\mathscr I(2-v)-v/4$. It decreases from $\mathscr I(2)=1.4068668075\ldots$ at $v=0$ to $3/4$ as $v\to1$. Within the clipping/scalar-moment family this is the best leading exponent for this balanced spectrum: the penalty is $\tfrac14[\lambda-(2-2v)]_++\tfrac12[\lambda-(2-v)]_+$, and the derivative of the Haar rate places its maximum at the middle breakpoint $2-v$. This claim concerns the displayed comparison family, not optimality of the exact physical character.

At the zero-temperature covariance limit $v=1$, the $p=2$ choice $\lambda=2$ also gives

$$
\boxed{
\int|\chi_{K_y}(g)|^2\,dg
\le e^{2m^2}J_N(2),
\qquad
\limsup_N\frac1{N^2}\log\|\chi_{K_y}\|_2
\le-\frac{\mathscr I(2)-1/2}{2}
=-0.4534334037\ldots .
}
\tag{32}
$$

The full Fock zero-frequency modes remain in this limiting Gaussian density. Equation (32) is not a claim that the physical state is a unique ground Slater vector. It can be inserted into (27) as a sharper thermal color comparison. For finite temperature, (30) and (11) retain the exact value of $v$.

## Remaining target and provenance

The theorem replaces the coarse concentration constant by positive invariant moments and a retained lower spectral tail. The convex envelope makes a stronger version uniform on a radius cap, while the actual Pauli calculation shows that clipping matters beyond the total trace. All spatial phase factors, actual source masks and patch multiplicities remain in (26).

The original existence question is still open. A positive extensive gauge saving is not a proof that the complete heat exponent is negative. The radius-only saving also decays at large $tr$ and does not itself control the global zero-subtracted Green observation required by the rank route.

The unit entry and original problem were reread in full for batch 93. The Gaussian determinant inequality, actual Yukawa second moment, physical heat interface and full Haar rate are accepted own-unit inputs. The only new external input is the all-rank Schur--Weyl permutation spanning statement in Collins--Śniady, arXiv:math-ph/0402073v1, Theorem 2.1 and Proposition 2.2, read at the linked primary source. Its traceless derangement consequence and all new moment, clipping, envelope and physical applications are derived above. A focused helper developed the retained-spectrum Hölder refinement, clipping improvement and exact Pauli specialization, with further algebraic support. Rounded constants are illustrations of the defining formulas, not spectral certificates. The Markdown style skill remains applied. No other research unit, forum or AGENTS2.md is used, and unchanged proofs are not broadly re-audited.
