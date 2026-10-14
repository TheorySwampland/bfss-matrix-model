# Rectangular signed threshold mesh

Date: 2026-10-14. Batch: 043. Status: an explicit extension of the signed ordinary channel mesh to the higher rectangular types needed by a complete high-row compact core. The new deduction awaits independent review. The unit [ENTRY](../ENTRY.md) was read in full. The operator residual theorem and physical signed-ray reconstruction are used at their established scope; their unchanged proofs are not repeated.

## Result

Fix an even integer $m\ge6$ and the ordinary parent type

$$
\Lambda_m=(m,m,m,0).
$$

For every sufficiently large first row $a$, use the physical child type $\mu_a=(a,m-2,0,0)$. There are genuine positive SU(2) eigenvalues whose parent admission and location are

$$
\begin{array}{c|c|c|c}
\text{parent sign}&a&N_0&e_a\\
\hline
+&\text{even}&m-4&c_{m-4}a^{2/3}+O_m(a^{-1/3})\\
-&\text{odd}&m-2&c_{m-2}a^{2/3}+O_m(a^{-1/3}),
\end{array}
\qquad c_N=\frac32(\sqrt2N)^{2/3}.
\tag{1}
$$

Thus the actually admitted threshold set $\mathcal T_{m,\chi}$ satisfies

$$
\boxed{\operatorname{dist}(E,\mathcal T_{m,\chi})
\le C_{m,\chi}E^{-1/2},\qquad\chi=\pm,}
\tag{2}
$$

for every sufficiently large $E$. For the actual small fixed complex distortion,

$$
\boxed{e_a^\chi+e^{-2i\theta}[0,\infty)
\subset\sigma_{\mathrm{ess,F}}
(H_3(i\theta)|_{\Lambda_m,\chi}).}
\tag{3}
$$

In particular, $m=10$ uses occupations six and eight, with fixed child second row eight. Raising the compact core's ordinary third row does not remove the dense child mesh in that ordinary sector. The statement does not assert a mesh in a separately selected exact superspin component.

## Neutral fiber with both extensions

Use the canonical vacuum and normalizer convention of [signed child threshold mesh](signed-child-threshold-mesh.md#child-normalizer-and-canonical-phase). Let $u\in\mathbb C^8$ be an isotropic highest vector, and write the actual charge-$\pm1$ bosonic creators as $b_\pm^\dagger$. Set

$$
P_+=(u\cdot b_+^\dagger)(u\cdot b_-^\dagger),
$$

$$
P_-=(u\cdot b_+^\dagger)^2(b_-^\dagger\cdot b_-^\dagger)
-(b_+^\dagger\cdot b_+^\dagger)(u\cdot b_-^\dagger)^2.
\tag{4}
$$

These nonzero highest polynomials have fast types $H_2=(2,0,0,0)$ and occupations two and four, respectively. Their root-exchange extensions are $+$ and $-$. Each is color neutral. Let $v_{35}$ be a nonzero highest vector in the slow $35_v\subset44$, with positive disconnected extension, and put

$$
k=\frac{m-4}{2}\ge1.
$$

The two actual Fock vectors

$$
\Psi_{+,\mathrm f}=(P_+)^k v_{35}\Omega_f,
\qquad
\Psi_{-,\mathrm f}=P_-(P_+)^{k-1}v_{35}\Omega_f
\tag{5}
$$

are nonzero. Indeed the bosonic creator polynomial algebra has no zero divisors, and multiplication by its nonzero polynomial is injective on the vacuum times the chosen slow vector. A product of highest vectors is a highest vector of the sum of their weights. Therefore both vectors have stabilizer type

$$
\beta=(2k+2,0,0,0)=(m-2,0,0,0).
\tag{6}
$$

Their total occupations are $2k=m-4$ and $2k+2=m-2$, while their disconnected extensions remain $+$ and $-$. The even number of creator signs under the physical normalizer cancels in both cases. Full fermion parity is even.

The physical branch formula is

$$
\epsilon_{\mu_a,\beta}=(-1)^{|\mu_a|-|\beta|}=(-1)^a.
\tag{7}
$$

Interlacing holds for $a\ge m-2$. Hence (5) gives global physical angular sections at every sufficiently large even and odd $a$, respectively. All unselected fermion and oscillator components remain in the interacting Hamiltonian. No claim about a preserved oscillator occupation of the resulting eigenfunction is used.

## Unique outer coupling

For $a\ge m$, an ordinary parent occurrence has an intermediate Spin(9) type

$$
\eta\subset\Lambda_m\otimes\sigma,
\qquad
\eta\subset\mu_a\otimes\mathcal H_L,
\qquad \sigma\in\{44,84,128\}.
\tag{8}
$$

The harmonic factor forces $\eta_3\le m-2$ and $\eta_4=0$. The outer $128$ changes the weight lattice and cannot couple these integral types. The coordinates of an $84$ weight have absolute value at most one, so its possible shifted-Weyl constituents have third row at least $m-1$. Thus only outer $44$ remains.

The shifted parent is

$$
\Lambda_m+\rho=(m+7/2,m+5/2,m+3/2,1/2).
$$

To make its third sorted absolute coordinate at most $(m-2)+3/2=m-1/2$, a $44$ weight must lower the third coordinate by two. The first two coordinates cannot reach that bound, and every coordinate change has magnitude at most two. The unique contributing weight is $-2e_3$, with multiplicity one and positive Weyl sign. Consequently the only intermediate is

$$
\eta_m=(m,m,m-2,0),\qquad
\dim\operatorname{Hom}(V_{\eta_m},V_{\Lambda_m}\otimes44)=1.
\tag{9}
$$

For this intermediate, the [exact harmonic multiplicity rule](minimal-channel-orbit.md) has common lower interlacing tuple $(m,m-2,0,0)$, upper tuple $(a,m,m-2,0)$, vanishing gap factors, and minimal degree

$$
D=|a-m|+|(m-2)-m|+|0-(m-2)|=a.
$$

Thus the complete multiplicity polynomial is

$$
\boxed{
\sum_L\dim\operatorname{Hom}(V_{\eta_m},V_{\mu_a}\otimes\mathcal H_L)t^L=t^a.
}
\tag{10}
$$

In particular the relative harmonic is uniquely $L=a$. The physical child conjugation is the identity, and the outer $44$ is even. The actual channel involution therefore gives parent sign $(-1)^a$. This verifies the sign in (1) for every eigenvector in the selected child ordinary type, independently of how its interacting fast occupations mix.

## Actual eigenvalue and ray

The [fixed-occupation operator theorem](su2-fixed-tail-operator-quasimode.md) applies to each of the two fixed levels in (5). It supplies normalized vectors in the actual child operator domain with residual $O_m(a^{-1/3})$ near $c_Na^{2/3}$. The child second row is $m-2>2$, so its entire ordinary sector lies in the established compact-resolvent sum. The spectral theorem produces genuine eigenvalues satisfying (1).

For each large $E$, choose the required parity $a$ nearest to $(E/c_N)^{3/2}$. The mean-value theorem gives $|c_Na^{2/3}-E|\le C_ma^{-1/3}$; the operator residual supplies the same order. This proves (2), without a ground-state-spacing or monotonicity assumption.

The exact signed-ray construction in [the preceding mesh theorem](signed-child-threshold-mesh.md#actual-signed-essential-ray) applies with the new fixed type, full child multiplet, outer $44$ and harmonic $L=a$. For each fixed $a$ and ray parameter, take an escaping center annulus whose width tends to infinity and whose relative width tends to zero. Its radial residual tends to zero, and its fixed angular residual is $O((a+1)^2/R^2)$. The actual covariant vacuum and complex complementary correction preserve the physical type and sign. The existing child compact-form approximation and the order of limits give a physical form singular sequence. This proves (3), including after factoring the finite parent rotational carrier. No uniform-in-$a$ singular-sequence limit is required.

## Source and core consequence

Every selected eigenvalue obeys the energy hypothesis of [the inner barrier](high-child-inner-barrier.md). Hence, when $a\asymp E^{3/2}$, its complete eigenspace has exponentially small direct overlap with the compact child radius $O(E^{1/4})$. The corresponding mesh projection can be summed over $a$ with no dimension factor because radial restriction preserves child ordinary types.

For a compact core kept in the ordinary $(\Lambda_m,\chi)$ reducing sector, the spectral-distance and fixed-profile arguments in [core norm obstruction](core-resolvent-norm-obstruction.md) apply with constants depending on $m$. The actual ordinary-sector mesh still obstructs a circular operator-norm Rouché estimate for its $h^{4/3}$ residual. The direct source suppression explains why this says less about a source pairing than about the full inverse norm.

If instead one first projects to a single exact superspin, its admitted child multiplicities must be established separately. Ordinary-sector admission is not automatically inherited by that smaller reducing space. This note neither identifies those exact superspin meshes nor bounds the interacting parent source response. Its role is to make the changed ordinary core type concrete without losing the known threshold geometry.
