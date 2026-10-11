# Rank bounds for the scalar-channel dressing

## Status

This note proves polynomial-rank bounds for the first scalar-channel dressing and its actual test-lift remainder. It also gives a lower bound showing that the first dressing need not be small near the natural matrix-radius scale. These are operator estimates for a specified lift; they do not establish an exact Schur reduction of an arbitrary BFSS eigenvector.

The setting, normalization, exact slice charge, and neutral fast-vacuum line are those of the accepted [threshold manuscript](../input/openai/threshold-bound-state/sections/04-fast-analysis.tex), at the authority specified in [input/README.md](../input/README.md). The charge decomposition and leading cancellation were recorded in [window-exclusion.md](window-exclusion.md). All constants denoted by $C$ are absolute for the fixed spatial dimension nine. Constants $C_L$ may additionally depend on a fixed bosonic excitation cutoff $L$, but not on $N$, the center configuration, or the slow spinor.

The main upper bounds are

$$
\|S(c)\|\le24\kappa N^4\rho^{-3/2},
\tag{1}
$$

and, for the first lift $J$ defined below,

$$
\|(DJ-JD_s)a\|+\|\delta(DJ-JD_s)a\|
\le a_N\|D_sa\|+b_N\|a\|,
\tag{2}
$$

with

$$
\begin{aligned}
a_N&\le C\left(\kappa N^5\rho^{-3/2}
                 +\kappa^{3/2}N^7\rho^{-3}\right),\\
b_N&\le C\left(\kappa^{5/2}N^8\rho^{-5/2}
                 +\kappa^3N^9\rho^{-4}\right).
\end{aligned}
\tag{3}
$$

Here $\delta$ is the combined channel-dilation derivative, not a commutator of an already reduced self-adjoint charge. Equations (2)–(3) consequently cannot be substituted directly into the conditional eigenvalue theorem of [window-exclusion.md](window-exclusion.md). The later [Schur-dilation calculation](schur-dilation.md) shows why this adapted dilation has no full-fast form bound for $N\ge3$, and replaces it with a bounded correction of total dilation when differentiating the actual Hamiltonian inverse. The finite-column identities here remain valid.

## Coordinate and scale

Take the all-scalar chart, with trace-zero centers $c_1,\ldots,c_N\in\mathbb R^9$, and choose a unit direction $e$ such that their $e$-projections are distinct. Put

$$
\rho(c)=\min_{a<b}|e\cdot(c_a-c_b)|,
\qquad
\kappa(c)=\frac{\max_{a<b}|c_a-c_b|}{\rho(c)},
\qquad
d=N^2-1,\quad m=N(N-1).
\tag{4}
$$

The flat slice has $d_f=8m$ fast bosonic coordinates. Its slow coordinate space has dimension $n_s=9(N-1)$ and the trace metric $|h|^2=\sum_a|h_a|^2$ on $\sum_a h_a=0$.

These shape and gap parameters are not independent of rank. Ordering the $N$ scalar $e$-projections gives

$$
\boxed{\kappa\ge N-1.}
\tag{5}
$$

In particular, a bounded-$\kappa$ large-rank regime does not exist for this definition on the all-scalar chart. Nor does a large total matrix radius imply a lower bound on $\rho$.

Write the exact massless unit-coupling charge as

$$
D=E+B+C,\qquad B=D_s+G,
\tag{6}
$$

where $E$ is the neutral fast oscillator charge, $D_s$ the free center charge, and $G$ the $zz$, $zp_z$, orbit-spin, and density terms in the source formula. Thus $D_s^2=-\Delta_c/2$. The remaining mixed derivative is

$$
C=-\sum_{A,r}\theta_f^A(A_e)
\langle\Pi_0[w_A,z_r],p_{c_r}\rangle,
\qquad
w_A=-K_e(c)^{-1}n_A.
\tag{7}
$$

We use the source's Clifford convention $\{\theta_\alpha^A,\theta_\beta^B\}=\delta^{AB}\delta_{\alpha\beta}$. In particular, a real Clifford-linear multiplier $\theta(v)$ has norm $|v|/\sqrt2$.

The neutral vacuum section $\chi(c)$ has zero Berry form. Let $P=|\chi\rangle\langle\chi|$, with the identity on the slow fermion fiber understood, $Q=1-P$, and

$$
R_f=QE^{-1}Q.
$$

The source's neutral-square formula gives

$$
E^2=\sum_{a<b}r_{ab}(\mathcal N_{B,ab}+\mathcal N_{F,ab}),
\qquad r_{ab}=|c_a-c_b|,
\tag{8}
$$

after choosing the pair's fermionic ground polarization. All occupation numbers on the right are nonnegative. Consequently

$$
\|R_f\|\le\rho^{-1/2}.
\tag{9}
$$

## Gaussian bound

For one pair, write $\lambda=c_a-c_b=(\delta,v)$ relative to $e\oplus e^\perp$ and $r=|\lambda|$. Pulling the perpendicular Gaussian back to the fixed $e$-slice gives the precision matrix

$$
M_\lambda=\left(rI_8-\frac{vv^t}{r}\right)\otimes I_2.
\tag{10}
$$

Its eigenvalues are $r$ with multiplicity fourteen and $\delta^2/r$ with multiplicity two. Thus, for the product precision matrix $M$,

$$
\frac{\rho}{\kappa}I\le M\le\kappa\rho I,
\qquad
\operatorname{Cov}(z)=\frac12M^{-1},
\qquad
\operatorname{Cov}(p_z)=\frac12M.
\tag{11}
$$

Let $\mathcal V_L(c)$ contain all vectors of total bosonic occupation at most $L$, with arbitrary fermionic states. For an ordered word with $a$ coordinates and $b$ momenta, collect all coordinate-index choices in an $\ell^2$ tensor. Creation and annihilation estimates, followed by $z=M^{-1/2}q$ and $p_z=M^{1/2}p_q$, give

$$
\|W_{a,b}u\|
\le C_{a+b,L}N^{a+b}
\left(\frac\kappa\rho\right)^{a/2}
(\kappa\rho)^{b/2}\|u\|,
\qquad u\in\mathcal V_L(c).
\tag{12}
$$

In particular,

$$
\|z u\|_{\ell^2}\le C_LN\sqrt{\kappa/\rho}\|u\|,
\quad
\|p_z u\|_{\ell^2}\le C_LN\sqrt{\kappa\rho}\|u\|,
\quad
\|z\otimes p_z u\|_{\ell^2}\le C_L\kappa N^2\|u\|.
\tag{13}
$$

Parameter derivatives of the normalized vacuum obey better shape dependence:

$$
\|\partial_h\chi\|\le C\frac{\sqrt N}{\rho}|h|,
\qquad
\|\partial_h\partial_k\chi\|
\le C\frac N{\rho^2}|h||k|.
\tag{14}
$$

These two bounds are independent of $\kappa$. For completeness, the pair Gaussian $g_\lambda$ satisfies

$$
\|\partial_hg_\lambda\|\le\sqrt2\frac{|h|}{|\delta|},
\qquad
\|\partial_h\partial_kg_\lambda\|
\le16\frac{|h||k|}{\delta^2}.
\tag{15}
$$

For the first bound, the normalized Gaussian differentiation identity is

$$
\|\partial_hg_M\|^2
=\frac18\operatorname{Tr}
\left[(M^{-1/2}(\partial_hM)M^{-1/2})^2\right].
$$

In a frame $v=t e_1$, set $d_0=|\delta|$, $h=(h_\delta,\beta,w)$, $a_0=\operatorname{sgn}(\delta)h_\delta$, and $u_0=(d_0a_0+t\beta)/r^2$. Before color duplication the normalized derivative matrix has entries

$$
T_{11}=2a_0/d_0-u_0,
\quad T_{1\perp}=-(t/r)w^t/d_0,
\quad T_{\perp\perp}=u_0I_7,
$$

so $\|T\|_F^2\le8|h|^2/d_0^2$. Differentiating once more gives
$\|M^{-1/2}(\partial_h\partial_kM)M^{-1/2}\|_F
\le(9+\sqrt8)|h||k|/d_0^2$ before color duplication; the centered quadratic Gaussian fourth-moment formula then yields the second bound in (15). The pair spin section is transported by a fixed-dimensional $\operatorname{Spin}(9)$ representation, hence has derivative bounds $C|h|/r$ and $C|h||k|/r^2$.

Product differentiation uses the zero Berry form and

$$
\sum_{a<b}|h_a-h_b|^2=N|h|^2.
\tag{16}
$$

For the second derivative, decompose each pair factor's second derivative into its vacuum component and its orthogonal component. Terms exciting different one-pair and two-pair sectors are orthogonal. Their squared norms are bounded by a constant times $(\sum_{a<b}|h_a-h_b|^2)^2/\rho^4$. Polarization gives the mixed bound in (14). Summing coordinate directions gives

$$
\|\nabla_c\chi\|\le CN/\rho,
\qquad
\|\nabla_c^2\chi\|_{\mathrm{HS}}\le CN^2/\rho^2.
\tag{17}
$$

The first two parameter derivatives have bosonic degree at most two and four, respectively.

## Vacuum column

Let $J_0a=\chi a$. The exact diagonal compression $PBP=D_s$ means that

$$
V(c)a:=B(\chi a)-\chi D_sa
=-i\sum_{\mu=1}^{n_s}\Gamma_\mu(\partial_\mu\chi)a+G\chi a
\tag{18}
$$

is already $Q$-valued. It is the bounded fiberwise column denoted by $QBP$; the full operator $BP$ is unbounded because it still contains $\chi D_s$.

Here is one explicit conservative coefficient estimate. The vacuum moments are

$$
\||z|^2\chi\|\le\frac\kappa{2\rho}\sqrt{d_f(d_f+2)},
\qquad
\||z||Mz|\chi\|\le\frac\kappa2\sqrt{d_f(d_f+2)}.
$$

Using $\|[X,Y]\|\le2\|X\|\|Y\|$ in the trace norm gives the following termwise bounds, divided by $\|a\|$:

| Term | Bound |
| --- | --- |
| $D_s(\chi a)-\chi D_sa$ | $6\sqrt6\,\kappa\sqrt m/\rho$ |
| $zz$ | $7\kappa\sqrt{d_f(d_f+2)}/(2\sqrt2\rho)$ |
| $zp_z$ | $\kappa\sqrt{d_f(d_f+2)}/(\sqrt2\rho)$ |
| Orbit spin | $4\sqrt2\,dm/\rho$ |
| Density | $m/(2\rho)$ |

The explicit derivative constant in this table uses the simpler bound $\|\nabla\chi\|^2\le432\kappa^2m/\rho^2$; the stronger shape dependence (17) can also be used. There is no extra slow-Clifford dimension loss in this term: zero Berry curvature makes $\langle\partial_\mu\chi,\partial_\nu\chi\rangle$ real symmetric, so antisymmetric Clifford cross terms cancel and its squared norm is $\frac12\|\nabla\chi\|^2\|a\|^2$.

For the orbital term, $p_zg_M=iMz\,g_M$. Collecting its coefficients into a single real Clifford-linear vector $f_A=\sum_r\langle[w_A,z_r],(Mz)_r\rangle$ gives $|f|\le2\rho^{-1}|z||Mz|$. For orbit spin, if $L$ is a real skew operator on $D_\theta$ Clifford generators, then $\|\theta^tL\theta\|\le(D_\theta/2)\|L\|$. Here $D_\theta=16d$, $\|\operatorname{ad}(w_A)\|\le2/\rho$, and there are $m$ outer fast-color terms. This bound holds on the whole fermion module. Finally $j=\prod_{a<b}\delta_{ab}^2$ gives $|\nabla\log j|\le\sqrt2m/\rho$.

Since $\sqrt{d_f(d_f+2)}\le9m$, summing the table yields

$$
\boxed{\|V(c)\|\le24\kappa dm/\rho\le24\kappa N^4/\rho.}
\tag{19}
$$

Define

$$
W=R_fV,\qquad
S=J_0W^*-WJ_0^*.
\tag{20}
$$

In the $P\oplus Q$ decomposition, $S$ has off-diagonal blocks $W^*$ and $-W$, so

$$
\|S\|=\|W\|\le24\kappa N^4\rho^{-3/2}.
\tag{21}
$$

This is a bounded operator on the entire fast fiber, because it extends a finite-rank column and its adjoint. It is not a bound on $B$, $G$, or $BR_f$ on that fiber.

## Differentiated bound

For $u\in\mathcal V_L(c)$, termwise creation and annihilation estimates give

$$
\|Gu\|\le C_L\kappa N^4\rho^{-1}\|u\|,
\qquad
\|(\partial_hG)u\|
\le C_L\kappa N^4\rho^{-2}|h|\|u\|.
\tag{22}
$$

These derivatives act on coefficients at fixed $z$. Indeed $\|w_A\|\le\rho^{-1}$, $\|\partial_hw_A\|\le2|h|\rho^{-2}$, and $\|\operatorname{Hess}(\log j)h\|\le2m|h|\rho^{-2}$. For general finite-level vectors the $zp_z$ estimate sums the $m$ outer Clifford terms, costing $C_Lm(d_f+1)\kappa/\rho$. No vacuum cancellation is used in (22).

Differentiating the fast kinetic ratios $\lambda_r/\lambda_e$ in the exact slice formula gives

$$
\|(\partial_hE)u\|
\le C|h|\left(\frac\kappa\rho\|p_zu\|_{\ell^2}
                          +\|zu\|_{\ell^2}\right)
\le C_LN\kappa^{3/2}\rho^{-1/2}|h|\|u\|.
\tag{23}
$$

There is no extra Clifford dimension factor in (23). The differentiated kinetic coefficients multiply commuting constant-coefficient momenta, so their Clifford square is their Euclidean squared norm; the potential part is pointwise real Clifford multiplication.

The reduced inverse satisfies the differentiated pseudoinverse identity

$$
\partial_hR_f
=-R_f(\partial_hE)R_f
 +R_f^2(\partial_hE)P+P(\partial_hE)R_f^2.
\tag{24}
$$

It follows that

$$
\|\partial_hR_f\|\le CN\kappa^{3/2}\rho^{-3/2}|h|.
\tag{25}
$$

In fact (25) holds on the full neutral space. Equation (8) gives $\|\mathcal N_B^{1/2}R_f\|\le\rho^{-1/2}$, while oscillator estimates give $\|p_zR_f\|_{\ell^2}\le CN\sqrt\kappa$ and $\|zR_f\|_{\ell^2}\le CN\sqrt\kappa/\rho$. Thus $\|(\partial_hE)R_f\|\le CN\kappa^{3/2}|h|/\rho$, which controls the first term of (24); the other terms use (23) on the vacuum and are adjoints of one another.

Differentiating (18), using (14), (17), and (22), gives

$$
\|\partial_hV\|
\le C\kappa N^{9/2}\rho^{-2}|h|.
\tag{26}
$$

The three contributions are $-i\sum_\mu\Gamma_\mu\partial_h\partial_\mu\chi$, $(\partial_hG)\chi$, and $G\partial_h\chi$. Their bounds are respectively $CN^2\rho^{-2}|h|$, $C\kappa N^4\rho^{-2}|h|$, and $C\kappa N^{9/2}\rho^{-2}|h|$. Combining (19), (25), and (26) yields

$$
\boxed{\|\partial_hW\|
\le C\kappa^{5/2}N^5\rho^{-5/2}|h|.}
\tag{27}
$$

The columns $V$ and $W$ have bosonic degree at most two and three. To see the latter assertion, $(E^2)^{-1}Q$ preserves bosonic degree, and $E$ raises or lowers it by one. First derivatives of $W$ have degree at most five. This bookkeeping legitimizes every subsequent use of (22).

## First lift and its remainder

Set

$$
Ja=J_0a-Wa.
\tag{28}
$$

Because $W$ is $Q$-valued,

$$
J^*J=I+W^*W.
\tag{29}
$$

The lift is therefore injective; it is close to an isometry when (21) is small. Its exact residual on compactly supported smooth slow amplitudes is

$$
\begin{aligned}
K:=DJ-JD_s&=K_1+K_2,\\
K_1&=CJ_0-(BW-WD_s),\\
K_2&=-CW.
\end{aligned}
\tag{30}
$$

The identity uses $EW=V$ and $BJ_0=J_0D_s+V$. In particular the residual is not obtained by discarding terms in a formal expansion.

For clarity, a crude row bound for the coefficient of $p_c$ in $C$ is

$$
\|C_{\rm row}(c)\|_{\ell^2\otimes\mathcal V_L\to\mathcal H_f}
\le C_L\kappa^{1/2}N^3\rho^{-3/2}.
\tag{31}
$$

For each $A$, the coefficient map is controlled by $2\rho^{-1}$ times the coordinate row; summing $m$ such terms and applying (13) gives (31). It is sufficient even when the slow derivatives have different fast-fiber components.

The difference $D_sW-WD_s$ includes a first-order term: $W$ need not commute with the slow Clifford matrices. Bounding that term by $C\sqrt{n_s}\|W\|\|\nabla a\|$ and its multiplication term by $C\sqrt{n_s}\|\nabla W\|\|a\|$, then using $\|\nabla a\|=\sqrt2\|D_sa\|$, gives

$$
\begin{aligned}
\|K_1a\|&\le
C\kappa N^5\rho^{-3/2}\|D_sa\|
+C\kappa^{5/2}N^8\rho^{-5/2}\|a\|,\\
\|K_2a\|&\le
C\kappa^{3/2}N^7\rho^{-3}\|D_sa\|
+C\kappa^3N^9\rho^{-4}\|a\|.
\end{aligned}
\tag{32}
$$

The rank powers are deliberately conservative. For example, the first-order term from $D_sW-WD_s$ only costs $N^{9/2}$ before rounding it up to $N^5$. The multiplication term $GW$ costs $\kappa^2N^8\rho^{-5/2}$; the displayed bound accommodates both this term and derivatives of $W$. For $CW$, (31) combines with (21) and with $\|\nabla W\|\le C\kappa^{5/2}N^{11/2}\rho^{-5/2}$.

Equations (2)–(3) are uniform on a slow support on which $\rho(c)\ge\rho_0$ and $\kappa(c)\le\kappa_0$, after replacing $\rho,\kappa$ by those bounds. Smooth test amplitudes may be supported in any labeled separated scalar chart. Chart cutoffs and their derivative errors are not included.

## Dilation derivative

Let $A=A_c-\frac12A_z$ on the slice and $A_s=A_c$ on slow amplitudes. For an operator $T$ from the slow space to the full slice space, define

$$
\delta T=i(TA_s-AT).
\tag{33}
$$

The vacuum lift has weight zero under $c\mapsto sc$, $z\mapsto s^{-1/2}z$. The weights of $E,B,C,W$ are $1/2,-1,-5/2,-3/2$, respectively. Hence, on test amplitudes,

$$
\delta K_1=\frac52K_1,
\qquad
\delta K_2=4K_2.
\tag{34}
$$

This proves the differentiated estimate in (2) with the same powers, by enlarging $C$. On the full slice space $S$ similarly satisfies $i[S,A]=\frac32S$. These statements concern the exact homogeneous local coefficients; localization introduces additional terms.

If $\eta=\kappa N^4\rho^{-3/2}\le1$, the second term in each line of (3) is dominated by the first, giving the simpler sufficient upper bounds

$$
a_N\le C\kappa N^5\rho^{-3/2},
\qquad
b_N\le C\kappa^{5/2}N^8\rho^{-5/2}.
\tag{35}
$$

Even if these coefficients belonged to an exact reduced charge, their sufficient massive-window conditions would be very strong: for $\kappa=O(N^k)$ and $\rho=N^\gamma$, the displayed estimates require $\gamma>\frac23(k+5)$ and $\gamma>k+\frac{17}{5}$ to make $a_N\to0$ and $Nb_N^2\to0$. Necessarily $k\ge1$ in this all-scalar parametrization. These are sufficient scales of a coarse estimate, not physical transition exponents.

## A noncancelling lower bound

There is an explicit scalar family on which smallness of the first correction requires a radius much larger than the natural $N^{5/6}$ scale. This is a lower bound on the actual column $W$, not a consequence of the conservative upper estimates.

Take ordered collinear centers

$$
c_a=s_ae_9,\qquad s_1<\cdots<s_N,\qquad r_{ab}=s_b-s_a.
\tag{36}
$$

For every slow Clifford vector $\eta$ and every unit charge spinor,

$$
\boxed{\quad
\|W(c)\eta\|^2\ge
14\sum_{a<b<c}\frac1{r_{ab}r_{bc}r_{ac}}\,\|\eta\|^2.
\quad}
\tag{37}
$$

Equivalently, (37) is the fiberwise operator inequality $W^*W\ge14\sum_{a<b<c}(r_{ab}r_{bc}r_{ac})^{-1}I_s$.

To isolate this contribution, let $\Pi$ project onto states with odd fast fermion parity and exactly two bosonic quanta in two distinct transverse spatial directions. On a collinear fiber the Gaussian precision is diagonal in those spatial directions. The following facts then eliminate all other terms of (18):

* Differentiating $\chi$ preserves its even fast fermion parity.
* Orbit-spin and density terms have bosonic degree zero.
* Since $p_{z_i}\chi_B=iM z_i\chi_B$, the $zp_z$ term creates two bosons in the same transverse spatial direction.
* The slow-color part of the $zz$ multiplier preserves even fast fermion parity.

Thus exactly

$$
\Pi V\eta=
\sum_{1\le i<j\le8}
\theta_f(B_{ij})\cdot\Pi_{\mathfrak n}[z_i,z_j]\,\chi\eta.
\tag{38}
$$

The normalization can be computed directly in the trace-orthonormal real root basis

$$
S_{ab}=\frac{E_{ab}+E_{ba}}{\sqrt2},
\qquad
T_{ab}=\frac{E_{ab}-E_{ba}}{i\sqrt2},
$$

with real bracket $[X,Y]=(XY-YX)/i$. For two different root planes sharing a vertex, the four real-color brackets each have squared norm $1/2$ and lie in the third root plane. Also $|B_{ij}|=1$, the Clifford squared norm is $1/2$, and a Gaussian coordinate on root plane $\alpha$ has variance $1/(2r_\alpha)$. For one ordered input-root pair, one transverse spatial pair, and the four color combinations, the total norm squared is therefore

$$
4\cdot\frac12\cdot\frac12\cdot
\frac1{4r_\alpha r_\beta}
=\frac1{4r_\alpha r_\beta}.
$$

Reverse input ordering doubles this contribution. Summing the $\binom82=28$ spatial pairs, whose bosonic states are orthogonal, gives

$$
\begin{aligned}
\|\Pi V\eta\|^2
&=14\sum_{a<b<c}
\left(\frac1{r_{ab}r_{bc}}+
      \frac1{r_{ab}r_{ac}}+
      \frac1{r_{bc}r_{ac}}\right)\|\eta\|^2\\
&=28\sum_{a<b<c}\frac1{r_{ab}r_{bc}}\|\eta\|^2.
\end{aligned}
\tag{39}
$$

Every component for a fixed triangle has one boson on each of two root planes and one fermionic excitation on the third. Its $E^2$ energy is $r_{ab}+r_{bc}+r_{ac}=2r_{ac}$. The projection $\Pi$ commutes with $E^2$, although it need not commute with $E$. Therefore

$$
\|W\eta\|^2
=\langle V\eta,(E^2)^{-1}V\eta\rangle
\ge\langle\Pi V\eta,(E^2)^{-1}\Pi V\eta\rangle.
$$

Dividing the triangle contributions in (39) by $2r_{ac}$ proves (37). This projection prevents cancellation with any of the other leading slice terms and makes the lower bound uniform over slow fermion states.

For the equally spaced family

$$
s_a=\rho\left(a-\frac{N+1}{2}\right),
\qquad \kappa=N-1,
$$

the selected contribution in (37) is

$$
\frac{14}{\rho^3}
\sum_{\substack{p,q\ge1\\p+q\le N-1}}
\frac{N-p-q}{pq(p+q)}
=\frac{28\zeta(3)N+O((\log N)^2)}{\rho^3}.
\tag{40}
$$

Here $\sum_{p,q\ge1}[pq(p+q)]^{-1}=2\zeta(3)$; grouping by $p+q$ or using its elementary integral representation gives this identity. The finite sum in (40) approaches its leading term from below.

The scalar-center radius is

$$
R_c^2=\sum_a s_a^2=\frac{\rho^2N(N^2-1)}{12}.
$$

Consequently

$$
W^*W\ge
\left(\frac{28\zeta(3)}{12^{3/2}}+o(1)\right)
\frac{N^{11/2}}{R_c^3}I_s.
\tag{41}
$$

Norm-smallness of this first correction along the equally spaced family therefore requires

$$
\rho\gg N^{1/3},
\qquad\text{equivalently}\qquad
R_c\gg N^{11/6}.
\tag{42}
$$

The radius exponent is not an artifact of equal spacing. For any trace-zero collinear configuration, at least $M=\lfloor N/2\rfloor$ centers lie in an interval of length $L\le2\sqrt2R_c/\sqrt N$. Take their consecutive gaps $g_j$. Positivity of the triangle sum and Jensen's inequality imply, for $M>2$,

$$
\begin{aligned}
\sum_{a<b<c}\frac1{r_{ab}r_{bc}r_{ac}}
&\ge\sum_{j=1}^{M-2}\frac4{(g_j+g_{j+1})^3}\\
&\ge\frac{(M-2)^4}{2L^3}.
\end{aligned}
$$

Thus the general lower bound is

$$
W^*W\ge
\frac7{16\sqrt2}(M-2)^4
\frac{N^{3/2}}{R_c^3}I_s,
\tag{43}
$$

which again grows like $N^{11/2}/R_c^3$. These are fiberwise statements, extending by continuity to rank-dependent neighborhoods. They obstruct a norm-small first correction uniformly on charts containing those families. They do not place a candidate eigenvector in such a chart, rule out a nonperturbative dressing, or establish point-spectrum exclusion. At $R_c\asymp N^{5/6}$ the lower bound gives $\|W\|\gtrsim N^{3/2}$.

## Obstruction to a direct Schur argument

The preceding analysis removes two ambiguities: the first dressing really has a polynomial-rank norm bound, and its corrected test lift really has a controlled remainder and dilation derivative. It does not prove that $QDQ-\lambda$ is invertible, or that an eigenvector is represented by this lift.

The simplest proposed inverse construction already fails as a bounded-operator Neumann argument. The $zz$ multiplier and the $zp_z$ terms in $G$ have degree two in creation and annihilation operators, whereas $R_f$ gains only one oscillator order. In particular, $GR_f$ is generally unbounded on the whole fast Fock space, for every finite separation. This is already visible in the two-color case: the nonzero quadratic commutator multiplier grows quadratically along fast configurations while $E$ grows linearly. Fixed-level estimates (22) cannot supply a whole-space bound $\|GR_f\|<1$. The mixed term $C$ additionally contains an unrestricted slow momentum.

This is a failure of that inverse estimate, not a proof that the exact closed block lacks a gap. Supersymmetric anticommutation is also important: with coefficients frozen, $E$ anticommutes with the free slow charge, so arbitrary slow momentum does not by itself close the gap of $E+D_s$. An exact argument would have to retain that structure and control the full higher-occupation sector, rather than treating every term as a bounded perturbation of $E$.

The remaining requirements for point-spectrum exclusion are consequently unchanged in kind: an exact reduction acting on arbitrary candidate eigenvectors, a controlled closed-block inverse or an equivalent positive-commutator estimate, and treatment of collisions and proper-cluster internal thresholds. The bounds above are actual local input for that task; they are not its completion.
