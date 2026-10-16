# Actual Casimir band kinetic capacity

The actual fermion Casimir band admits an explicit native physical free-heat bound with two independently optimizable parameters: a bosonic degree fugacity and a Casimir Chernoff parameter. The representation input is sharp. For a band centered at $s$ of $A_N=N^{-3}C_F$, with actual band width is $w=N^{-\alpha}$, $0<\alpha<1/3$, its minimum matching harmonic degree satisfies

$$
\frac{K_N}{N^2}\longrightarrow
\kappa(s)=2\left[1-\left(1-\frac{s}{24}\right)^{2/3}\right].
\tag{1}
$$

The full Clifford gradient gives the exact affine identity

$$
\sum_j[C_F,c_j]^*[C_F,c_j]
=104NC_F+64N^2dI,
\qquad d=N^2-1.
\tag{2}
$$

It yields an explicit exponential multiplicity deficit $I_-(s)$ for every fixed $s<4$. At $s=3$, the rate is $I_-(3)=0.019548\ldots$; it decreases to zero at the tracial band $s=4$. Combining the degree cutoff with the complete coupled oscillator character and, separately, with a dimension-times-bosonic-singlet estimate gives the finite-rank bound (H7) and the explicit two-parameter rate (R4). The two character estimates are alternatives inside a minimum. The dimension estimate is not presented as an additional penalty on an unchanged sharper joint character.

On the entire ball, the actual physical band kinetic bottom is exactly a Bessel eigenvalue and converges to $(9/2+\kappa(s))^2/R^2$. For $s\in[3,4]$ this coefficient ranges from $21.8121\ldots$ to $22.3625\ldots$. The improved entropy and angular cost therefore remain insufficient to remove the known large-radius classical-pressure obstruction by these comparisons. They do not bound the full interacting band heat without an additional valid comparison preserving its kinetic and Yukawa coupling. Independent thermal optimization for each fixed band remains open.

This is a sixty-ninth-batch derivation, pending independent review. The own-unit entry was read in full. The accepted representation normalization is from [the orbit Casimir calculation](core-orbit-casimir-heat.md); the complete coupled oscillator character and native oscillator comparison are from [the actual Casimir frame calculation](core-casimir-band-heat.md); the quartic Clifford identity and thermal tube statements are from [the thermal Casimir calculation](core-thermal-casimir-band.md). Their unchanged proofs are used at their stated scope. The sharp degree curve, attainment, exact gradient, exponential transform, separate bosonic character bound, combined optimization and quantitative comparison are derived below. No external source, other research unit or audit of unchanged proofs is used. Decimal values are rounded evaluations of the displayed elementary formulas.

## Actual representation and a cut bound

Put

$$
d=N^2-1,\qquad n=9d,\qquad h=d^{-1},
\qquad \mathcal F_N=\Lambda(\mathbb C^8\otimes\mathrm{ad}_{\mathbb C}).
\tag{D2}
$$

Use the highest-weight convention

$$
\lambda_1\ge\cdots\ge\lambda_N,\qquad \sum_i\lambda_i=0,
\qquad \rho_i=\frac{N+1-2i}{2},
\qquad c(\lambda)=\sum_i\lambda_i^2+2\sum_i\rho_i\lambda_i.
\tag{D3}
$$

The coordinates of a highest weight in $\mathcal F_N$ are integers. Every weight is a sum of selected roots from eight adjoint copies, with zero-weight selections irrelevant to that sum. For a cut after index $j$, only roots crossing the cut contribute to $\sum_{i\le j}\lambda_i$. There are $j(N-j)$ roots contributing $+1$, with at most eight selections each. Therefore every actual fermion highest weight satisfies all the inequalities

$$
\boxed{\qquad
\sum_{i=1}^j\lambda_i\le8j(N-j),\qquad 1\le j\le N-1.
\qquad}
\tag{D4}
$$

This retains the full cut information of the dominant weight bound by $16\rho$, rather than only the coordinate bound $|\lambda_i|\le8(N-1)$.

Every weight in $\operatorname{Sym}^k(9\,\mathrm{ad}_{\mathbb C})$ is a sum of $k$ roots or zero weights. Thus, if its irreducible type matches a fermion type, then

$$
b(\lambda):=\sum_i\lambda_i^+
=\frac12\|\lambda\|_1\le k.
\tag{D5}
$$

The matching uses a dual highest weight; both $b$ and the Casimir are unchanged by duality. No restriction to bosonic singlets is made.

## Exact extremal curve

Let

$$
q_N=\lfloor N/2\rfloor,\qquad
K_{\max}=8\lfloor N^2/4\rfloor,
\qquad k_m=8m(N-m)\quad(0\le m\le q_N).
\tag{D6}
$$

For an integer $0\le k<K_{\max}$, choose $m$ and the remainder $r$ so that

$$
k=k_m+r,\qquad 0\le r<8(N-2m-1).
\tag{D7}
$$

At $k=K_{\max}$, take $m=q_N,r=0$. Define

$$
\boxed{\quad
\mathcal C_N(k)
=144\sum_{i=1}^m(N+1-2i)^2
+2r^2+2(N-2m-1)r.
\quad}
\tag{D8}
$$

For $k\ge K_{\max}$, extend $\mathcal C_N(k)$ by the constant

$$
\mathcal C_N(K_{\max})=24N(N^2-1)=24Nd.
\tag{D9}
$$

We first prove the upper bound

$$
\boxed{\qquad
c(\lambda)\le\mathcal C_N(k)
\quad\text{for every actual degree-}k\text{ boson–fermion match}.
\qquad}
\tag{D10}
$$

Let $b=b(\lambda)$, and define decreasing nonnegative vectors
$p_i=\lambda_i^+$ and $q_i=(-\lambda_{N+1-i})^+$, each of total mass $b$. The cut bound gives

$$
b\le K_{\max}.
\tag{D11}
$$

For $j\le q_N$, the first $j$ entries of $p$ have sum at most $8j(N-j)$. If $j$ does not extend beyond the positive entries this is (D4). If it does, let $j_0<j$ be the number of positive entries; the sum is $b\le8j_0(N-j_0)\le8j(N-j)$. The same argument, using the cut at $N-j$, applies to $q$.

Let $p^*(b)$ be the greedy vector

$$
p_i^*(b)=
\begin{cases}
8(N+1-2i),&1\le i\le m,\\
r,&i=m+1,\\
0,&i>m+1,
\end{cases}
\tag{D12}
$$

where $b=k_m+r$. Its prefix sums are $\min\{b,8j(N-j)\}$ for $j\le q_N$, and are $b$ thereafter. Hence it majorizes both $p$ and $q$. Convexity and summation by parts give

$$
\sum_i p_i^2\le\sum_i(p_i^*)^2,
\qquad \sum_i\rho_i p_i\le\sum_i\rho_i p_i^*,
\tag{D13}
$$

and the same for $q$. The convex inequality can also be seen directly by integrating the prefix-sum consequence
$\sum_i(p_i-t)_+\le\sum_i(p_i^*-t)_+$ over $t\ge0$.

Since $\rho_{N+1-i}=-\rho_i$, (D3) and (D13) imply

$$
c(\lambda)
\le2\sum_i(p_i^*)^2+4\sum_i\rho_i p_i^*
=\mathcal C_N(b).
\tag{D14}
$$

The function $\mathcal C_N$ increases on $[0,K_{\max}]$, so (D5) proves (D10).

In particular this argument applies to degree-$k$ harmonics, which form a subrepresentation of the polynomial space. It does not rely on positivity of any truncated fermion character.

## Attainment in the actual two representations

For every integer $0\le k\le K_{\max}$, define the self-dual dominant weight

$$
\lambda^*(k)=
\bigl(p_1^*,p_2^*,\ldots,0,\ldots,-p_2^*,-p_1^*\bigr).
\tag{D15}
$$

When $N$ is even and the two supports meet, there is no middle zero entry. Formula (D14) is an equality for this weight, so $c(\lambda^*(k))=\mathcal C_N(k)$ and $b(\lambda^*(k))=k$.

First realize it in the full fermion module. In each adjoint flavor, wedge every positive root vector $E_{ij}$, $i<j$, with either $i\le m$ or $j>N-m$. The resulting exterior vector has, across the eight flavors, weight

$$
\bigl(8(N-1),8(N-3),\ldots,8(N+1-2m),
0,\ldots,0,
-8(N+1-2m),\ldots,-8(N-1)\bigr).
\tag{D16}
$$

It is a highest vector. A positive-root raising operator takes a selected root vector either to zero or to another selected root vector; in the latter case the exterior product has a repeated factor and vanishes.

When $r=0$, no central factor beyond the exterior vacuum is needed. For $r>0$, the central block has size $L=N-2m\ge2$. Choose integers

$$
0\le r_a\le L-1,\qquad \sum_{a=1}^8r_a=r.
\tag{D17}
$$

They exist because $0\le r\le8(L-1)$. Within one central adjoint copy put

$$
z=E_{1L},\qquad
\omega=\sum_{j=2}^{L-1}E_{1j}\wedge E_{jL}.
\tag{D18}
$$

For $1\le r_a\le L-1$, the exterior vector

$$
z\wedge\omega^{r_a-1}
\tag{D19}
$$

is nonzero and has highest weight $r_a(e_1-e_L)$. Nonvanishing follows from the independent pairs $E_{1j},E_{jL}$. Raising operators entirely inside indices $2,\ldots,L-1$ leave $\omega$ invariant. A raising operator touching index $1$ or $L$ produces an extra $z$, which vanishes after wedging with the leading $z$. For $r_a=0$, use the exterior vacuum.

Wedge these central vectors with the outer vector already constructed. Raising operators that leave the central block produce an outer root vector already present and therefore vanish. The resulting nonzero full highest vector has precisely the weight (D15). This proves occurrence in $\Lambda(8\,\mathrm{ad})$ without selecting a parity or Spin(9) sector.

For the bosonic occurrence, use one of the nine adjoint copies. Let $\Delta_j$ be the determinant of its upper-right $j\times j$ matrix of commuting root variables, with $1\le j\le q_N$. It is a nonzero highest-weight polynomial of degree $j$ and weight

$$
\nu_j=\sum_{i=1}^je_i-\sum_{i=N-j+1}^Ne_i.
\tag{D20}
$$

The highest-weight assertion follows directly from determinant row and column operations under a positive-root raising operator. These minors use off-diagonal entries, so restricting to traceless matrices does not make them zero.

Set $p_{q_N+1}^*=0$. The polynomial

$$
\prod_{j=1}^{q_N}\Delta_j^{\,p_j^*-p_{j+1}^*}
\tag{D21}
$$

is nonzero, has weight (D15), and has degree

$$
\sum_jj(p_j^*-p_{j+1}^*)=\sum_jp_j^*=k.
$$

Therefore $\lambda^*(k)$ occurs already in $\operatorname{Sym}^k(\mathrm{ad})$, hence in $\operatorname{Sym}^k(9\,\mathrm{ad})$. It is self-dual, so pairing the two occurrences gives a nonzero actual Gauss singlet.

The polynomial highest vector is harmonic. Otherwise its Laplacian would be a nonzero highest vector of the same weight in degree $k-2$, contradicting $b(\lambda^*(k))=k$ and (D5). Thus the exact maximum in (D10) is attained even among degree-$k$ harmonics for every $0\le k\le K_{\max}$.

## Finite inverse and normalized curve

For $0\le c\le24Nd$, define

$$
\boxed{\qquad K_N(c)=\min\{k\in\mathbb Z_{\ge0}:\mathcal C_N(k)\ge c\}.\qquad}
\tag{D22}
$$

Set $K_N(c)=\infty$ for $c>24Nd$. It can be evaluated explicitly without a search over representations. Put

$$
C_m=144\sum_{i=1}^m(N+1-2i)^2,
\qquad q_m=N-2m-1.
$$

If $C_m\le c<C_{m+1}$, then

$$
K_N(c)=k_m+
\left\lceil\frac{-q_m+\sqrt{q_m^2+2(c-C_m)}}{2}\right\rceil.
\tag{D23}
$$

Use $K_N(24Nd)=K_{\max}$ at the endpoint. The step size has the useful uniform bound

$$
0<\mathcal C_N(k)-\mathcal C_N(k-1)\le34N,
\qquad 1\le k\le K_{\max}.
\tag{D24}
$$

Indeed within a filling block the increment is $4r-2+2q_m$, with $1\le r\le8q_m$. Boundaries are the last increment of the preceding block.

For $k/N^2\to\kappa\in[0,2]$, (D8) is a Riemann sum. With $m/N\to a$ and $\kappa=8a(1-a)$,

$$
\frac{\mathcal C_N(k)}{N^3}
\longrightarrow144\int_0^a(1-2z)^2\,dz
=24\left[1-\left(1-\frac\kappa2\right)^{3/2}\right].
\tag{D25}
$$

The convergence is uniform over the interval; the remainder in a filling block is $O(N^2)$. Inverting the strictly increasing limiting curve proves

$$
\frac{K_N(sN^3+o(N^3))}{N^2}\longrightarrow\kappa(s)
\quad(0\le s\le24),
\tag{D26}
$$

whenever the arguments are within the actual Casimir range, with endpoint interpretation by continuity. At every $s>0$,

$$
\kappa(s)>\frac{s}{18}.
\tag{D27}
$$

Near zero, $\kappa(s)=s/18+s^2/2592+O(s^3)$; at the top, $\kappa(24)=2$, whereas the previous linear estimate gives $4/3$.

## Exact minimum degree of an actual band

Let

$$
B_N=[N^3(s-w),N^3(s+w)]\cap[0,24Nd],
\qquad P_{s,w}=\mathbf1_{B_N}(C_F),
\tag{D28}
$$

and suppose the lower endpoint $c_-=N^3\max\{0,s-w\}$ does not exceed $24Nd$. Put $K=K_N(c_-)$. Every matching harmonic degree is at least $K$ by (D10).

If

$$
2wN^3\ge34N,
\tag{D29}
$$

then $\mathcal C_N(K)$ lies in the actual band. For $K>0$, this follows from
$\mathcal C_N(K-1)<c_-\le\mathcal C_N(K)$ and (D24). For $K=0$, use the vacuum. The attained harmonic representation from (D21) therefore belongs to the band. Consequently

$$
\boxed{\qquad
\min\{\text{actual physical harmonic degree in }P_{s,w}\}=K_N(c_-).
\qquad}
\tag{D30}
$$

In particular (D29) holds for the accepted $w=N^{-\alpha}$, $0<\alpha<1/3$, and more generally whenever $w\gg N^{-2}$. The conclusion includes actual nonempty bands with centers tending to a fixed $s\in[0,24]$, not merely an upper estimate on a truncated character.


## Full Clifford normalization

Write

$$
d=N^2-1,\qquad m_F=16d,\qquad
C=C_F=\sum_{a=1}^d L_a^2,\qquad A_N=N^{-3}C.
\tag{C1}
$$

Let $c_k$, $k=1,\ldots,m_F$, be the Majoranas, with $\{c_j,c_k\}=2\delta_{jk}I$. The full Clifford module has dimension $2^{8d}$, and $\tau$ denotes its normalized trace. With the actual real antisymmetric one-particle color matrices $T_a$,

$$
L_a=\frac i4c^{\mathsf T}T_ac,
\quad [L_a,L_b]=i\sum_cf_{ab}^{\ c}L_c,
\quad [L_a,c_k]=-i(T_ac)_k,
\tag{C2}
$$

$$
-\operatorname{Tr}(T_aT_b)=32N\delta_{ab},
\qquad \sum_aT_a^2=-2NI_{m_F},
\qquad \sum_{a,b}f_{ab}^{\ c}f_{ab}^{\ e}=2N\delta_{ce}.
\tag{C3}
$$

The structure constants are fully antisymmetric in this orthonormal convention. The accepted Clifford identity is

$$
C=4Nd\,I-\frac14\operatorname{Cl}(\Omega),
\qquad \Omega\in\Lambda^4\mathbb R^{16d}.
\tag{C4}
$$

Thus $\tau C=4Nd$. Put

$$
X=C-4Nd\,I.
\tag{C5}
$$

This is pure Clifford degree four. All statements below concern the complete module, with both parities and every Spin(9) type.

## Exact gradient identity

Set $v_{ak}=(T_ac)_k$ and $Y_k=\sum_a v_{ak}L_a$. Direct CAR contraction gives

$$
\sum_kv_{ak}v_{bk}=32N\delta_{ab}I
+2i\sum_cf_{ab}^{\ c}L_c.
\tag{C6}
$$

Indeed the left side is $-c^{\mathsf T}T_aT_bc$; its symmetric matrix part gives the trace term, while its antisymmetric part is $-[T_a,T_b]/2$.

The Lie Casimir contraction gives

$$
\sum_{a,b,c}f_{ab}^{\ c}L_aL_cL_b=-iNC.
\tag{C7}
$$

To determine the sign, move $L_c$ past $L_b$. The ordered term $\sum f_{ab}^{\ c}L_aL_bL_c$ is $iNC$; the commutator term is $-2iNC$, by (C3). Combining (C6)–(C7),

$$
\sum_kY_k^*Y_k=34NC,
\qquad \sum_kY_k^*c_k=4iC,
\qquad \sum_kc_kY_k=-4iC.
\tag{C8}
$$

Also $\sum_a[L_a,v_{ak}]=-i\sum_a(T_a^2c)_k=2iNc_k$. Hence

$$
[C,c_k]=-2i(Y_k+iNc_k).
$$

Expanding its squared column norm using (C8) yields the exact operator identity

$$
\boxed{\qquad
\mathcal G:=\sum_k[C,c_k]^*[C,c_k]
=104NC+64N^2d\,I.
\qquad}
\tag{C9}
$$

For example the accepted bound $C\le24Nd$ gives $\mathcal G\le2560N^2dI$, but the affine dependence on $C$ in (C9) is sharper and will be retained. No estimate of individual color generators by their operator norms is needed.

## Clifford Dirichlet identity

Let $\sigma_k(B)=c_kBc_k$. Since $X$ is even and has degree four,

$$
\sum_k(X-\sigma_kX)=8X.
\tag{C10}
$$

Each $\sigma_k$ preserves $\tau$ and is an involution. For

$$
M(t)=\tau e^{tX},
$$

symmetrizing (C10) gives exactly

$$
M'(t)=\frac1{16}\sum_k
\tau\left[(X-\sigma_kX)
(e^{tX}-\sigma_ke^{tX})\right].
\tag{C11}
$$

Moreover $(X-\sigma_kX)^2=[C,c_k]^*[C,c_k]$. Thus the squared differences in (C11) sum to (C9).

The only matrix exponential inequality needed is, for Hermitian $U,V$ and $t>0$,

$$
\operatorname{Tr}[(U-V)(e^{tU}-e^{tV})]
\le\frac t2\operatorname{Tr}[(U-V)^2(e^{tU}+e^{tV})].
\tag{C12}
$$

For $t<0$ the inequality reverses. This follows directly in eigenbases of $U$ and $V$: with overlap weights $w_{ij}=|\langle u_i,v_j\rangle|^2$, both traces are sums of the corresponding scalar expressions times $w_{ij}$. The scalar estimate is

$$
\frac{e^{ta}-e^{tb}}{a-b}
=t\int_0^1e^{t[(1-s)b+sa]}ds,
\qquad
\int_0^1e^{t[(1-s)b+sa]}ds
\le\frac{e^{ta}+e^{tb}}2.
$$

The second inequality is the chord bound for the convex exponential; multiplication by negative $t$ reverses its direction. Repeated eigenvalues are handled by continuity. No operator-order inequality for the exponential is asserted.

Apply (C12) to each summand of (C11). The two endpoint terms have the same trace because $\sigma_k$ fixes $(X-\sigma_kX)^2$. Using (C9), define

$$
c=\frac{13}2N,\qquad v=30N^2d,
\qquad \frac{\mathcal G}{16}=cX+vI.
\tag{C13}
$$

Then

$$
M'(t)\le t\,[cM'(t)+vM(t)]\quad(t>0),
$$

with the reverse inequality for $t<0$. Integrating the resulting logarithmic derivative from zero, with the integration direction reversed for negative t, proves

$$
\boxed{\qquad
\log\tau e^{tX}
\le\frac v{c^2}\bigl[-ct-\log(1-ct)\bigr],
\qquad -\infty<t<1/c.
\qquad}
\tag{C14}
$$

The estimate is exact to second order: differentiating (C11) at zero gives

$$
\boxed{\qquad \operatorname{Var}_\tau(C)=30N^2d.\qquad}
\tag{C15}
$$

This refines the uniform quasifree bound at the special tracial state; it does not replace that state-uniform bound for Yukawa Gibbs covariances.

## Explicit one-sided rate

Chernoff's scalar spectral inequality applied under $\tau$ gives, for $a\ge0$,

$$
\tau\mathbf1_{\{X\ge a\}}
\le\exp\left[-\frac v{c^2}
\left(z-\log(1+z)\right)\right],
\qquad z=\frac{ca}{v}.
\tag{C16}
$$

The minimizing parameter in (C14) is $t=a/(v+ca)$. For the lower tail, when $0\le a<v/c$,

$$
\boxed{\qquad
\tau\mathbf1_{\{X\le-a\}}
\le\exp\left[-\frac v{c^2}
\left(-z-\log(1-z)\right)\right],
\qquad z=\frac{ca}{v}.
\qquad}
\tag{C17}
$$

Here the minimizing parameter is $t=-a/(v-ca)$. Every nonnegative Casimir threshold below its mean has $a\le4Nd$ and therefore $z\le13/15<1$, so the displayed lower-tail range covers all such thresholds.

Since $-z-\log(1-z)\ge z^2/2$,

$$
\tau\mathbf1_{\{X\le-a\}}
\le\exp[-a^2/(60N^2d)].
\tag{C18}
$$

The exact rate (C17) will be used for the band statement.

## Finite-rank band dimension

Let

$$
P_{s,w}=\mathbf1_{[s-w,s+w]}(A_N),
\qquad \bar s_N=4d/N^2.
$$

Suppose $0\le s+w<\bar s_N$, and put

$$
\Delta_N=\bar s_N-s-w,
\qquad z_N=\frac{13}{60}\frac{N^2}{d}\Delta_N.
\tag{C19}
$$

Since the band is contained in the corresponding lower tail, (C17) gives the explicit finite-rank bound

$$
\boxed{\qquad
\dim P_{s,w}\mathcal F_N
\le2^{8d}\exp\left\{-\frac{120d}{169}
\left[-z_N-\log(1-z_N)\right]\right\}.
\qquad}
\tag{C20}
$$

The simpler valid bound is

$$
\dim P_{s,w}\mathcal F_N
\le2^{8d}\exp\left[-\frac{N^4\Delta_N^2}{60d}\right].
\tag{C21}
$$

For a fixed $s<4$ and $w=o(1)$, define

$$
z(s)=\frac{13}{60}(4-s),\qquad
I_-(s)=\frac{120}{169}
\left[-z(s)-\log(1-z(s))\right].
\tag{C22}
$$

Then, uniformly on compact subintervals below 4,

$$
\log\dim P_{s,w}\mathcal F_N
\le d[8\log2-I_-(s)+o(1)].
\tag{C23}
$$

At $s=3$,

$$
I_-(3)=\frac{120}{169}
\left[-\frac{13}{60}-\log\frac{47}{60}\right]
\approx0.0195,
$$

and the simpler rate is $1/60$. Thus there is a genuine representation-dimension gain at the low end of the Pauli thermal mean interval $[3,4]$. It vanishes quadratically as $s$ approaches $4$.

For a band wholly above $\bar s_N$, the same statement holds with $\Delta_N=s-w-\bar s_N$, $z_N=(13/60)(N^2/d)\Delta_N$, and rate $(120/169)[z_N-\log(1+z_N)]$ from (C16).

A band centered at the tracial mean behaves differently. For $w\to0$ with $Nw\to\infty$, (C16)–(C17) give

$$
\tau\mathbf1_{\{|A_N-\bar s_N|>w\}}
\le2\exp\left[-\frac{N^4w^2}{60d}(1+o(1))\right].
\tag{C24}
$$

For the actual $w=N^{-\alpha}$, $0<\alpha<1/3$, a band centered at $s=4$ also contains this tracial window up to the negligible shift $4/N^2$. Its dimension is therefore $(1-o(1))2^{8d}$. No uniform positive $N^2$ entropy deficit is possible all the way through $s=4$.

## Full Casimir Laplace transform

Equation (C14) equivalently supplies the following explicit full-Fock transform. For $\theta\ge0$,

$$
\boxed{\begin{aligned}
\frac1d\log\operatorname{Tr}_{\mathcal F}
 e^{-\theta C/N}
\le{}&8\log2-4\theta\\
&+\frac{120}{169}
\left[\frac{13\theta}{2}-\log\left(1+\frac{13\theta}{2}\right)\right].
\end{aligned}}
\tag{C25}
$$

The same formula is valid for $\theta>-2/13$. The natural scale $C/N$ is extensive because $C$ is of order $N^3$. Optimizing (C25) reproduces the rates above. This is a proved transform bound, not a claim of an exact large-deviation law.


## Bosonic singlet character

Let $0<r<1$ and let normalized Haar measure on $SU(N)$ be denoted by $dg$. The bosonic oscillator character and its singlet integral are

$$
\chi_B(r,g)=\det(1-r\operatorname{Ad}_g)^{-9}>0,
\qquad B_N(r)=\int\chi_B(r,g)\,dg.
\tag{B1}
$$

Positivity follows from the real adjoint spectrum: each conjugate pair contributes $1-2r\cos\vartheta+r^2>0$, and each eigenvalue $1$ contributes $1-r>0$. This pointwise property is specific to the bosonic character used here. It is not imposed on a truncated fermion character.

For torus angles set $x_{ij}=4\sin^2((\theta_i-\theta_j)/2)$, $a_r=(1-r)^2$, and $M=N(N-1)/2$. Weyl integration gives

$$
B_N(r)=\frac{1}{N!(1-r)^{9(N-1)}}
\int\prod_{i<j}\frac{x_{ij}}{(a_r+rx_{ij})^9}
\prod_{i=1}^N\frac{d\theta_i}{2\pi}.
\tag{B2}
$$

The integrand depends only on angle differences, so the central $U(1)$ integral is immaterial. The logarithmic derivative of $x/(a_r+rx)^9$ has numerator $a_r-8rx$. Consequently

$$
M_B(r):=\max_{0\le x\le4}\frac{x}{(a_r+rx)^9}
=
\begin{cases}
\displaystyle\frac{8^8}{9^9r(1-r)^{16}},&r\ge17-12\sqrt2,\\[2mm]
\displaystyle\frac4{(1+r)^{18}},&r\le17-12\sqrt2.
\end{cases}
\tag{B3}
$$

Taking the product of the individual pair maxima supplies the finite bound

$$
B_N(r)\le\mathcal B_N^W(r):=
\frac{M_B(r)^M}{N!(1-r)^{9(N-1)}}.
\tag{B4}
$$

With $r=e^{-v}$ and $v_0=\log(17+12\sqrt2)$,

$$
\frac1d\log\mathcal B_N^W(e^{-v})
=J_B(v)+o(1),
\qquad
J_B(v)=
\begin{cases}
12\log2-\frac92\log9+\frac v2-8\log(1-e^{-v}),&0<v\le v_0,\\[1mm]
\log2-9\log(1+e^{-v}),&v\ge v_0.
\end{cases}
\tag{B5}
$$

For fixed $v$, the discarded logarithm is $O(N\log N)$. The function $J_B$ is nonnegative, as is also forced by $B_N\ge1$. Direct differentiation shows that its global minimum occurs at $v=\log17$ and equals

$$
b_*:=12\log2-\frac92\log9+\frac12\log17
-8\log\frac{16}{17}=0.331859\ldots>0.
\tag{B6}
$$

## Actual band oscillator

Fix an actual nonempty band $P=P_{s,w}$. All physical spaces below retain the full original fermion module and the full Gauss action; $P$ is a constant spectral projection of its actual color Casimir. Its oscillator trace has the positive coefficient expansion

$$
\mathcal Z_{N,s,w}(r)=\sum_{k\ge0}a_{k,s,w}r^k,
\qquad
a_{k,s,w}=\dim\left[
\operatorname{Sym}^k(9\,\mathrm{ad}_{\mathbb C})
\otimes P\mathcal F_N\right]^{SU(N)}.
\tag{H1}
$$

Let $K=K_N(N^3\max(0,s-w))$, as in (D22). The sharp degree bound gives $a_{k,s,w}=0$ for $k<K$. Also $a_{k,s,w}$ is at most the corresponding full-module coefficient. Therefore, for $\ell\ge v>0$,

$$
\mathcal Z_{N,s,w}(e^{-\ell})
\le e^{-(\ell-v)K}\mathcal Z_{N,s,w}(e^{-v})
\le e^{-(\ell-v)K}\mathcal Z_N(e^{-v}).
\tag{H2}
$$

This argument uses nonnegative representation multiplicities, not a pointwise sign of a band character. The accepted complete coupled-character estimate is

$$
\mathcal Z_N(r)\le\mathcal W_N(r):=
\frac{2^{8(N-1)}}{N!(1-r)^{9(N-1)}}
\left[\frac{2^{42}}{9^9(1-r)^{16}(1+r)^2}\right]^M.
\tag{H3}
$$

The full fermion and boson characters remain coupled in (H3). This is one available envelope.

There is a second, separately proved envelope. For every $\theta>-2/13$, define

$$
\begin{aligned}
\psi_N(\theta;s,w)
={}&\theta\frac{N^2}{d}\bigl(s+\operatorname{sgn}(\theta)w\bigr)
-4\theta\\
&+\frac{120}{169}
\left[\frac{13\theta}{2}
-\log\left(1+\frac{13\theta}{2}\right)\right],\\
D_N(\theta;s,w)
={}&\exp\{d[8\log2+\psi_N(\theta;s,w)]\}.
\end{aligned}
\tag{H4}
$$

At $\theta=0$, take the product $\theta\operatorname{sgn}(\theta)$ to be zero. Spectral scalar comparison on the band and (C25) give

$$
\dim P\mathcal F_N
\le e^{\theta N^2(s+\operatorname{sgn}(\theta)w)}
\operatorname{Tr}_{\mathcal F_N}e^{-\theta C_F/N}
\le D_N(\theta;s,w).
\tag{H5}
$$

For $\theta>0$ the upper band endpoint is used, and for $\theta<0$ the lower endpoint is used. Clamping those endpoints to the actual spectrum can only improve the estimate.

The band character obeys $|\chi_{F,s,w}(g)|\le\dim P\mathcal F_N$. Since $\chi_B$ is positive, its exact Gauss integral and (B4) yield

$$
\begin{aligned}
0\le\mathcal Z_{N,s,w}(r)
&=\int\chi_B(r,g)\chi_{F,s,w}(g)\,dg\\
&\le B_N(r)\dim P\mathcal F_N
\le\mathcal B_N^W(r)D_N(\theta;s,w).
\end{aligned}
\tag{H6}
$$

This is a dimension-times-bosonic-singlet bound. It is legitimate for the actual coupled trace, but it does not retain its detailed joint representation distribution. In particular the Chernoff rate from this branch cannot simply be subtracted from (H3).

Let $\Omega\subset B_R$ be an invariant native Dirichlet domain, $K_\Omega=-h^2\Delta_\Omega$, $h=d^{-1}$, and let $Z_{G,s,w}(\beta)$ be its physical free-heat trace in the actual band. The constant projection $P$ commutes with the kinetic and oscillator operators. Form comparison with $K_\Omega+\omega^2|y|^2$, followed by domain enlargement to the full oscillator, gives the same native comparison as for the full module. Combining it with (H2), (H3), and (H6), at $\beta=td$,

$$
\boxed{\begin{aligned}
Z_{G,s,w}(td)\le{}&
\exp\left\{\frac{dR^2\ell^2}{4t}
-\frac{9d\ell}{2}-(\ell-v)K\right\}\\
&\times\min\left\{
\mathcal W_N(e^{-v}),
D_N(\theta;s,w)\mathcal B_N^W(e^{-v})
\right\},\\
&\hspace{12mm}\ell\ge v>0,\qquad\theta>-2/13.
\end{aligned}}
\tag{H7}
$$

This is a finite-rank inequality. It preserves the actual physical band, Gauss invariance and native form domain. It needs no boundary regularity beyond the Dirichlet form construction. It applies to narrower invariant domains by zero extension. If only a fraction $\zeta K_\Omega$ of the kinetic energy is retained in another comparison, replace $t$ by $\zeta t$; the same kinetic energy cannot also be spent in a separate angular estimate.

At finite rank one can already eliminate $\ell$. With $a=t/R^2$ and $\kappa_N=K/d$, its minimizing value is

$$
\ell_{*,N}=\max\{v,2a(9/2+\kappa_N)\}.
\tag{H8}
$$

Thus (H7) has only the degree fugacity $v$ and the Casimir Chernoff parameter $\theta$ left to optimize.

## Two-parameter rate

Fix $s\in[0,24]$, $t,R>0$, and take actual nonempty bands with centers tending to $s$, $w\to0$, and the width condition (D29). Put

$$
a=\frac{t}{R^2},\qquad
\kappa=\kappa(s),\qquad B=\frac92+\kappa,
\qquad
\psi(\theta;s)=\theta(s-4)
+\frac{120}{169}
\left[\frac{13\theta}{2}
-\log\left(1+\frac{13\theta}{2}\right)\right].
\tag{R1}
$$

The complete coupled-character rate is

$$
J_{\rm joint}(v)=21\log2-\frac92\log9
-8\log(1-e^{-v})-\log(1+e^{-v}).
\tag{R2}
$$

The eliminated oscillator contribution is the explicit function

$$
Q_{a,\kappa}(v)=
\begin{cases}
-aB^2+\kappa v,&v\le2aB,\\[1mm]
v^2/(4a)-(9/2)v,&v\ge2aB.
\end{cases}
\tag{R3}
$$

For every fixed admissible pair $(v,\theta)$, (H7) has an $o(d)$ error in its logarithm. Optimizing after this fixed-parameter rank limit proves

$$
\boxed{\begin{aligned}
\limsup_{N\to\infty}\frac1d\log Z_{G,s,w}(td)
&\le\mathcal E_s(a),\\
\mathcal E_s(a)
&:=\inf_{v>0,\ \theta>-2/13}
\left\{Q_{a,\kappa(s)}(v)
+\min\left[
J_{\rm joint}(v),
8\log2+\psi(\theta;s)+J_B(v)
\right]\right\}.
\end{aligned}}
\tag{R4}
$$

Formula (R4) is the requested explicit two-dimensional optimization. All its inputs are elementary scalar functions. The finite-rank statement (H7) is available if parameters depend on rank; no uniform asymptotic interchange is claimed for such choices. The first branch retains the full coupled Weyl estimate, and the second branch is the distinct product estimate in (H6).

The Chernoff optimization can also be performed analytically. Define

$$
I(s)=
\begin{cases}
\displaystyle\frac{120}{169}[-z-\log(1-z)],
\quad z=\frac{13}{60}(4-s),&0\le s\le4,\\[2mm]
\displaystyle\frac{120}{169}[z-\log(1+z)],
\quad z=\frac{13}{60}(s-4),&4\le s\le24.
\end{cases}
\tag{R5}
$$

Then $\inf_{\theta>-2/13}\psi(\theta;s)=-I(s)$. Below $4$ the minimizer is

$$
\theta_*(s)=\frac{4-s}{30-(13/2)(4-s)}\ge0,
\tag{R6}
$$

and above $4$ the same algebra gives the negative minimizer $-(s-4)/(30+(13/2)(s-4))$. In particular, (R4) is equivalently

$$
\mathcal E_s(a)=\inf_{v>0}
\left\{Q_{a,\kappa(s)}(v)+
\min[J_{\rm joint}(v),\ 8\log2-I(s)+J_B(v)]\right\}.
\tag{R7}
$$

This analytic elimination does not identify the actual joint band multiplicity with the product estimate. It optimizes only the proved upper envelope.

For $0<v\le v_0$, the difference of the two character envelopes in (R7) is particularly simple:

$$
8\log2-I(s)+J_B(v)-J_{\rm joint}(v)
=\log\cosh(v/2)-I(s).
\tag{R8}
$$

For $s\in[3,4)$, the product branch is therefore strictly stronger precisely when

$$
0<v<v_c(s):=2\operatorname{arcosh}(e^{I(s)}).
\tag{R9}
$$

Indeed $I(s)\le I(3)<\log3$, while the difference before subtracting $I$ equals $\log3$ at $v_0$ and increases on the boundary-maximizer branch $v\ge v_0$. At $s=4$ this product branch gives no improvement over the complete joint envelope.

| Band center $s$ | Chernoff rate $I(s)$ | Minimum degree ratio $\kappa(s)$ | Exact ball coefficient $(9/2+\kappa(s))^2$ | Fugacity threshold $v_c(s)$ |
| --- | --- | --- | --- | --- |
| $3$ | $0.019548$ | $0.170347$ | $21.812142$ | $0.396745$ |
| $3.25$ | $0.010533$ | $0.184897$ | $21.948261$ | $0.290793$ |
| $3.5$ | $0.004494$ | $0.199506$ | $22.085354$ | $0.189760$ |
| $3.75$ | $0.001081$ | $0.214174$ | $22.223435$ | $0.093006$ |
| $4$ | $0$ | $0.228902$ | $22.362518$ | $0$ |

The degree tail is inactive in the small-$a$ optimum, because $v$ is of order $\sqrt a$, whereas its active threshold in (R3) is of order $a$. Expanding either applicable character branch at $v=0$ gives, for each fixed $s\in[3,4]$,

$$
\boxed{\qquad
\mathcal E_s(a)
=4\log\frac1a+4+4\log2-9\log3-I(s)+O_s(a),
\qquad a\downarrow0.
\qquad}
\tag{R10}
$$

For $s<4$, (R8) selects the product branch for sufficiently small $a$; for $s=4$ the joint branch applies and $I(4)=0$. The expansion follows from
$J(v)=20\log2-(9/2)\log9-I(s)-8\log v+(9/2)v+O(v^2)$ and the minimizer $v=4\sqrt a+O(a^{3/2})$. The quadratic cost excludes minimizers bounded away from zero, and the logarithmic singularity excludes $v/\sqrt a$ tending to zero, so the local expansion controls the global infimum. The cancellation of the linear term uses the actual $9d$ bosonic dimension.

The degree improvement is visible at longer times. If only the joint branch is used, let $v_\kappa>0$ solve $-J_{\rm joint}'(v_\kappa)=\kappa$. For $\kappa>0$ it is explicit:

$$
e^{-v_\kappa}=
\frac{\sqrt{49+4\kappa(\kappa+9)}-7}{2(\kappa+9)}.
\tag{R11}
$$

The degree cutoff first changes the optimized joint envelope at
$a=v_\kappa/(9+2\kappa)$. Above that value its optimum is
$-a(9/2+\kappa)^2+\kappa v_\kappa+J_{\rm joint}(v_\kappa)$.
For $s=3,3.5,4$, these transition values are respectively $0.401071\ldots$, $0.382310\ldots$, and $0.365934\ldots$. They are far from the small-$a$ thermal regime considered below. Formula (R7), which also allows the product branch, remains the operative bound at every time.

## Native angular cost and exact ball bottom

On the full physical angular space, the representation argument gives the exact spectral inequality

$$
\boxed{\qquad
-\Delta_{\mathbb S^{n-1}}
\ge\widetilde p_N(C_F),\qquad
\widetilde p_N(c)=K_N(c)\bigl(K_N(c)+n-2\bigr).
\qquad}
\tag{D43}
$$

It improves the previous $p_N(c)$, which used only
$k\ge c/[18(N-1)]$. In the normalized band,

$$
\frac{h^2}{R^2}\widetilde p_N(sN^3)
\longrightarrow\frac{\kappa(s)(\kappa(s)+9)}{R^2},
\tag{D44}
$$

instead of $[s/2+s^2/324]/R^2$.

Under the nonempty-band and width conditions for (D30), its minimum angular degree is exactly $K$. On the entire ball $B_R$, separation into spherical harmonics and the unitary radial substitution give the one-dimensional form

$$
\int_0^R\left[
|u'(r)|^2+\frac{\nu^2-1/4}{r^2}|u(r)|^2\right]dr,
\qquad \nu=K+\frac{n-2}{2},
\tag{D45}
$$

with the Friedrichs condition at zero and Dirichlet condition at $R$. The regular eigenfunction is proportional to
$\sqrt r\,J_\nu(\sqrt\lambda r)$, so if $j_{\nu,1}$ denotes the first positive zero of this regular Bessel solution, the actual physical band kinetic bottom is exactly

$$
\boxed{\qquad
\inf\sigma\bigl(K_{B_R}\vert_{\mathrm{phys},B}\bigr)
=\frac{h^2}{R^2}j_{K+(n-2)/2,1}^2.
\qquad}
\tag{D46}
$$

The smallest available harmonic degree gives the minimum because the radial potential in (D45) increases with that degree. Its actual occurrence was proved above, including the nontrivial fermion match.

No external Bessel-zero asymptotic is required for the rank limit. From (D45),

$$
j_{\nu,1}^2\ge\nu^2-\frac14.
$$

For the opposite bound, use a sine test function supported on
$[R(1-\varepsilon),R]$. Its radial derivative cost is
$\pi^2/(R^2\varepsilon^2)$, and its potential is at most
$(\nu^2-1/4)/(R^2(1-\varepsilon)^2)$.
Choosing $\varepsilon=\nu^{-2/3}$ for large $\nu$ gives

$$
\nu^2-\frac14\le j_{\nu,1}^2\le\nu^2+O(\nu^{4/3}).
\tag{D47}
$$

Since $K/d\to\kappa(s)$ and $n/d=9$,

$$
\boxed{\qquad
\inf\sigma\bigl(K_{B_R}\vert_{\mathrm{phys},B}\bigr)
\longrightarrow\frac{(\kappa(s)+9/2)^2}{R^2}.
\qquad}
\tag{D48}
$$

For an arbitrary invariant native subdomain $\Omega\subset B_R$, zero extension gives the corresponding lower bound; equality is asserted only for the ball. The two pieces of the limiting value are the radial Hardy cost $81/(4R^2)$ and the sharp angular cost in (D44).


## Comparison with the thermal pressure

The actual band results above give a controlled free kinetic factor. The preceding thermal result concerns a different positive quantity: a classical configuration integral with an actual projected or compressed finite-fiber Yukawa exponential. Its lower bound is

$$
\begin{aligned}
F(t,u;x,U_*,\eta)
={}&\frac92\log\frac{e\eta^2}{18t}
+8\log2+4\log\cosh(2ux)\\
&-2u\left[(\sqrt{U_*}+2x\eta+20\eta^2)^2+4\sqrt2\eta\right].
\end{aligned}
\tag{T1}
$$

This is the accepted equation (P6) of [the thermal Casimir calculation](core-thermal-casimir-band.md). It holds on the actual tube when that tube is contained in the native spatial domain, and its selected band center is close to the thermal mean $4-\tanh^2(2ux)$. The normalized tracial mean $4$ used in the Chernoff estimate and this thermal mean are different. An exponentially small tracial band can retain almost all the Yukawa Gibbs trace. Consequently $I(s)$ is not an additional valid subtraction from (T1).

There are nevertheless precise comparisons available. First, the new kinetic upper envelope cannot itself provide a negative exponential factor in the relevant small-time regime. On $[3,4]$,

$$
J_{\rm joint}(v)\ge c_J:=21\log2-\frac92\log9
=4.668580\ldots,
\qquad
8\log2-I(s)+J_B(v)\ge8\log2-I(3)+b_*>c_J.
\tag{T2}
$$

Also $Q_{a,\kappa}(v)\ge-a(9/2+\kappa)^2$. Therefore the value of the derived upper envelope satisfies

$$
\boxed{\qquad
\mathcal E_s(a)\ge c_J-a\left(\frac92+\kappa(s)\right)^2
\ge c_J-22.362518\,a,
\qquad 3\le s\le4,
\qquad}
\tag{T3}
$$

where the last decimal coefficient is rounded upward. This is a lower bound on the optimized comparison function $\mathcal E_s$, not a lower bound on the actual heat trace. In particular, it identifies a limitation of (H7); it does not rule out a stronger physical heat estimate. Other independently available character envelopes can be minimized with (H7), but their known kinetic suppression also has the $t/R^2$ scale.

The accepted two-tube construction has outer center $x_B=R/2$, radius
$\eta_B(u)=\min(2b/R,c_*/u)$, and a potential budget bounded independently of $R,u$. At its thermal junction

$$
u_R=\frac{3\log R}{R},\qquad t=\frac{u_R}{q},\quad q\ge1,
\qquad a=\frac{3\log R}{qR^3},
\tag{T4}
$$

the selected actual band center tends to $3$ as $R\to\infty$. Indeed the seed mean is $3+\operatorname{sech}^2(3\log R)$ and the spatial mean shift is $O(u_R\eta_B(u_R))=O(\log R/R^2)$. The prior tube lower bound at the same parameters grows at least as

$$
\frac92\log q+\frac92\log\frac{R}{\log R}-C.
\tag{T5}
$$

At these bands the new entropy gain tends only to $I(3)=0.019548\ldots$, while the entire exact ball kinetic-bottom exponent has size at most
$22.362518\,(3\log R)/(qR^3)+o(1)$. Equation (R10) in fact makes the free-heat upper envelope positive and growing, of order $12\log R$, here. Thus the new estimates do not overturn this concrete surviving comparison near $s=3$. They supply no order-$R$ transverse quantum cost that could cancel the outer Yukawa pressure.

For clarity, even an optimistic formal correction of the already positive classical rate by both the full Chernoff deficit and the entire ball kinetic-bottom cost would leave

$$
\frac92\log q+\frac92\log\frac{R}{\log R}
-C-I(3)-22.362518\frac{3\log R}{qR^3}+o(1)>0
\tag{T6}
$$

for large $R$. Such a correction is a diagnostic comparison only: the tracial deficit is not a Yukawa Gibbs deficit, and the angular cost cannot be counted twice after the oscillator comparison. No inequality for the actual interacting trace is inferred from (T6).

At fixed $s=4$, the situation is even more explicit. The band dimension is $(1-o(1))2^{8d}$ for the actual widths, so no positive extensive tracial entropy saving exists there. At each fixed $3<s<4$, (R8) and the table identify exactly where this particular product envelope improves the complete coupled character. Its maximal small-$a$ gain is $I(s)$ and vanishes as $s\uparrow4$.

This does not settle independent thermal optimization at each fixed band center. The tube selected by (T1) can move with $u$, and the known result has the quantifier order “for every common temperature, some actual band survives.” It cannot be exchanged with “some fixed band survives every temperature.” Formula (R4) is suitable for such a genuine per-band optimization once an interacting comparison is available, but it does not supply that missing quantifier exchange.

## Original source interface

The accepted [quantum band transport](core-casimir-quantum-transport.md) replaces the full quantum heat by a padded-band integral in operator norm at inverse mass time for $w=N^{-\alpha}$, $0<\alpha<1/3$. Its band Hamiltonian $H_{J_s}$ is the genuine physical form restriction of the interacting operator, including the kinetic, bosonic potential and Yukawa matrix. It is not the finite-fiber compressed exponential appearing in (T1).

For the actual original-source map $T$, write $C=TT^*$ and

$$
\widetilde B_{\beta,w}
=C^{1/2}\left[\int F_{s,w}e^{-\beta H_{J_s}}F_{s,w}\,ds\right]C^{1/2}.
\tag{S1}
$$

The original-space counting interface uses
$(r_\beta-\varepsilon)^{-p}\operatorname{Tr}\widetilde B_{\beta,w}^{\,p}$, with the accepted transport error $\varepsilon=o(1)$. At $p=1$ its integrand is

$$
\operatorname{Tr}\left(
 e^{-\beta H_{J_s}/2}F_{s,w}C F_{s,w}
 e^{-\beta H_{J_s}/2}\right).
\tag{S2}
$$

The actual source covariance and all fractional row weights remain in (S1)–(S2). The free-heat bound (H7) can enter only through an independently valid comparison to this positive interacting quantity. A nonlocal insertion $F_{s,w}CF_{s,w}$ cannot be moved through the heat operator by a weighted Golden–Thompson assertion. A proved local row envelope can instead feed the previously established scalar-profile comparison. For $p\ge2$, the cross-label covariance in (S1) also remains present.

The exact missing estimate is therefore a useful upper bound on (S2), or on the corresponding higher trace power, that keeps enough of the kinetic–Yukawa coupling or actual source support to remove the surviving tube pressure. The sharp degree and Clifford transform are explicit inputs for that estimate. Neither the free band trace nor a tracial dimension estimate establishes it by itself. The global translated-tube localization and covering issue is also unchanged.

## Scope

The new proved inputs are the sharp attained degree–Casimir curve, the exact minimum harmonic degree of each sufficiently wide actual band, the affine Clifford gradient and explicit Casimir transform, the legitimate separate bosonic-singlet bound, the finite physical band heat inequality (H7), its two-parameter rate (R4), and the exact physical band kinetic bottom on the ball. The thermal comparison specifies their quantitative limitation near the actual surviving interval $s\approx3$–$4$.

The actual source covariance, full Gauss condition, complete fermion space, ordinary children and native form domain have not been replaced by rank counts or selected fermion sectors. No spectral conclusion is claimed. The original finite-mass accumulation question remains unresolved pending a useful interacting band/source capacity estimate or another mechanism that supplies the missing quantum control.

## Seventieth-batch continuation

The seventieth batch gives a genuine interacting orbit-tube heat bound, actual source transfer by finite propagation, and an explicit additional covering-entropy obligation. The sharp degree and band-dimension inputs remain at their original scope. The outgoing complement has no proved adequate cover. See the [interacting quantum calculation](core-interacting-band-quantum.md).
