# Weak binary channel asymptotic

Batch 78 continuation: [rank-two physical reconstruction](binary-rank-two-collar-transfer.md) lifts the coefficient asymptotic below to the complete SU(2) zero state, gives all whole-state moments below nine, and pays a specified raw SU(3) collar mismatch. General-rank nonlocal closure and amplitude nonvanishing remain open.

Batch 76 continuation: [the full-kernel observation](binary-full-kernel-observation.md) promotes this amplitude to an ordinary operator between complete finite-dimensional zero kernels and proves its physical Gram limit. [Child-kernel transport](binary-child-kernel-transport.md) removes the dilation connection, while [the boundary source](binary-inner-boundary-source.md) identifies the remaining compact trace and moving-collar requirements. Nonvanishing and injectivity remain unproved.

## Result

The actual global $H^8$ channel equation determines a complete leading angular profile in a negative Sobolev topology, not only its individual smoothed quadratic fluxes. The leading profile belongs to the common kernel of all sixteen free relative charges. It is allowed to be zero.

Use the actual normalized intrinsic coefficient $a(C)$ of [the smoothed-amplitude note](binary-smoothed-channel-amplitude.md), with the physical common target, child dilation, variable cutoff and full $256$-component relative Clifford module specified there. Fix actual parent and child common zero modes with

$$
4<p_0<5,\qquad 2<s<\frac52,\qquad
q:=p_0+2s>9,
\tag{1}
$$

and the corresponding finite parent $p_0$th and child $2s$th position moments. The available fixed-rank moments below five permit these choices. The center $C$ is canonically normalized.

There is a unique vector-valued degree-two spherical harmonic $Y_2$ such that

$$
\begin{aligned}
a(C)&=|C|^{-9}Y_2(C/|C|)+w(C),\\
D_\alpha\bigl(|C|^{-9}Y_2(C/|C|)\bigr)&=0
\quad(C\ne0),\qquad \alpha=1,\ldots,16,
\end{aligned}
\tag{2}
$$

and, on every fixed bounded annulus $A$ away from zero,

$$
\boxed{
\sum_{R\ \mathrm{dyadic}}R^q
\bigl\|R^{9/2}w(R\,\cdot)\bigr\|_{H^{-7}(A)}^2<\infty.
}
\tag{3}
$$

The sum starts at a sufficiently large fixed radius. The leading term in (2) is used only in the exterior; it can be smoothly cut off near the origin. In particular,

$$
\boxed{
\left\|R^9a(R\,\cdot)-|\,\cdot\,|^{-9}
Y_2\left(\frac{\,\cdot\,}{|\,\cdot\,|}\right)\right\|_{H^{-7}(A)}
=o\left(R^{-(q-9)/2}\right).
}
\tag{4}
$$

The limit holds as $R\to\infty$, not just on one dyadic sequence. Thus it determines the entire rescaled angular distribution on an annulus.

Actual $L^2$ regularity of the projected coefficient improves this topology by interpolation. For $0\le t\le7$, put

$$
q_t=p_0+\frac{2st}{7}.
\tag{5}
$$

Then (3) also holds with $(q,H^{-7})$ replaced by $(q_t,H^{-t})$. Whenever $q_t>9$, (4) holds in $H^{-t}$ with rate $o(R^{-(q_t-9)/2})$. Choosing the available moments close to five gives, in particular,

$$
\boxed{
R^9a(R\,\cdot)\longrightarrow
|\,\cdot\,|^{-9}Y_2\left(\frac{\,\cdot\,}{|\,\cdot\,|}\right)
\quad\text{in }H^{-6}(A),
}
\tag{6}
$$

with rate $o(R^{-\delta})$ for every $0<\delta<1/7$. More generally, the available moment range permits convergence in every $H^{-t}$ with $t>28/5$.

The theorem so far uses only the global $H^8$ interface and remains independent of any lower-test-regularity improvement. The stronger input in [the one-test-derivative note](binary-low-test-regularity.md) now also gives the strong $L^2$ corollary below. Neither result proves $Y_2\ne0$, injectivity of a collection of channel-amplitude maps, a rank-uniform coefficient bound, or an unsmoothed radial-flux limit. The chosen child zero mode and binary channel remain part of the definition of $a$.

## Actual source norm

The inputs are the proved global common-target interface in [the intrinsic gluing note](binary-intrinsic-channel-gluing.md) and its full local remainder from [the expanding-child parametrix](binary-expanding-charge-parametrix.md). For every smooth annular test $\varphi_R(C)=R^{-9/2}\varphi(C/R)$,

$$
|\langle a,D_\alpha\varphi_R\rangle|
\le\epsilon_R R^{-1-s}\sqrt{M_R}\,\|\varphi\|_{H^8},
\qquad \epsilon_R\longrightarrow0,
\qquad \sum_RR^{p_0}M_R<\infty.
\tag{7}
$$

All sixteen rows refer to the same actual output coefficient. $M_R$ is the full parent mass on the enlarged physical shell, not the mass of the selected child channel. In addition,

$$
\|a\|_{L^2(\mathcal A_R)}^2\le C_NM_R.
\tag{8}
$$

Choose one smooth inner cutoff $\eta$ that is one in the sufficiently far exterior, and set $a_0=\eta a$, extended by zero through the inner region. Define $f_\alpha=D_\alpha a_0$ on all of $\mathbb R^9$. This includes the compact commutator source $[D_\alpha,\eta]a$. It is essential to keep that source: an exterior equation alone would leave undetermined inner boundary data.

For a smooth dyadic partition $f_{\alpha,S}=\eta_Sf_\alpha$, including one compact initial piece, define the scaled distributions

$$
F_{\alpha,S}(y)=S^{11/2}f_{\alpha,S}(Sy),\qquad
\delta_{\alpha,S}=\|F_{\alpha,S}\|_{H^{-8}(\mathbb R^9)}.
\tag{9}
$$

The compactly supported global negative-Sobolev norm in (9) follows from the annular norm by multiplication inside a slightly larger fixed annulus. Scaling (7) gives

$$
\delta_{\alpha,S}\le C\epsilon_S S^{-s}\sqrt{M_S},
\qquad
\boxed{\sum_S S^q\delta_{\alpha,S}^2<\infty.}
\tag{10}
$$

The compact initial piece has finite norm because $a_0\in L^2$ and $f_\alpha$ is its first distributional derivative. The exponent in (10) is $q=p_0+2s$, so $9<q<10$. No lower-order source estimate at the improved precision is used.

## Distributional Dirac multipole

Fix one row $D=D_1=-iM_j\partial_j$. The matrices satisfy

$$
M_jM_k+M_kM_j=\delta_{jk}I,\qquad D^2=-\frac12\Delta.
\tag{11}
$$

Its fundamental solution is

$$
G(C)=\frac{105i}{16\pi^4}\frac{M\cdot C}{|C|^9},
\qquad DG=\delta_0I.
\tag{12}
$$

The following lemma applies to Hilbert-space-valued distributions as well as to the finite relative Clifford module.

**Dipole lemma.** Let $a_0\in L^2(\mathbb R^9)$, $f=Da_0$, and suppose its dyadic source norms satisfy $\sum_SS^q\delta_S^2<\infty$ for $9<q<11$. Then the vector moments

$$
b=\sum_S\langle f_S,1\rangle,\qquad
m_j=\sum_S\langle f_S,C_j\rangle
\tag{13}
$$

are absolutely convergent, and

$$
a_0=Gb-\sum_{j=1}^9(\partial_jG)m_j+w
\tag{14}
$$

in the exterior. Its remainder satisfies (3).

The polynomial pairings in (13) use smooth cutoffs equal to the polynomial on the source support. Distributional duality and scaling give

$$
|\langle f_S,1\rangle|\le CS^{7/2}\delta_S,
\qquad
|\langle f_S,C_j\rangle|\le CS^{9/2}\delta_S.
\tag{15}
$$

Cauchy–Schwarz proves absolute convergence because $q>9$.

For the remainder of one source shell, put

$$
w_S=G*f_S-Gb_S+\sum_j(\partial_jG)m_{S,j}.
\tag{16}
$$

When $S\ll R$, Taylor expansion through first order in the source coordinate gives

$$
\|R^{9/2}w_S(R\,\cdot)\|_{H^{-7}(A)}
\le C(S/R)^{11/2}\delta_S.
\tag{17}
$$

The smooth separated kernel is paired against the source in $H^8$; no pointwise or $L^1$ source is assumed. When $S\gg R$, the convolution itself has the smaller bound $C(R/S)^{9/2}\delta_S$, and its subtracted dipole gives the bound

$$
\|R^{9/2}w_S(R\,\cdot)\|_{H^{-7}(A)}
\le C(S/R)^{9/2}\delta_S.
\tag{18}
$$

For $S\asymp R$, the bound is $C\delta_S$. Here the compact-source inverse maps $H^{-8}$ to $H^{-7}$. At high frequency this follows from its order-$-1$ Fourier multiplier. At low frequency, compact source support implies $\|\widehat F(\xi)\|\le C\|F\|_{H^{-8}}$ on a fixed ball, and $\int_{|\xi|\le2}|\xi|^{-2}d\xi$ is finite in dimension nine.

After multiplication by $R^{q/2}$, (17)–(18) form an absolutely summable dyadic convolution kernel with exponents $(11-q)/2$ and $(q-9)/2$. Discrete Young's inequality proves (3), with a bound by $C_q\sum_SS^q\delta_S^2$.

Both strict endpoints matter for this lemma. At $q=9$, the dipole moments need not converge. At $q=11$, a nonzero next multipole from a compact source already makes the weighted remainder sum diverge unless it is subtracted as well. The actual interface lies strictly inside this range.

## Exact reconstruction

There is no additional exterior homogeneous term hidden in (14). Let $T=G*$ and let $\rho_N$ be the sum of the source cutoffs through radius $2^N$. Since $f=Da_0$ on the whole space,

$$
T(\rho_NDa_0)=\rho_Na_0-T((D\rho_N)a_0).
\tag{19}
$$

The Fourier multiplier of $\nabla T$ has norm $\sqrt2$. The nine-dimensional Hardy inequality and duality therefore give

$$
\|T|C|^{-1}\|_{L^2\to L^2}\le\frac{2\sqrt2}{7}.
\tag{20}
$$

Because $|C|\,|\nabla\rho_N|$ is bounded on its annular support,

$$
\|T((D\rho_N)a_0)\|_2
\le C\|a_0\|_{L^2(\operatorname{supp}\nabla\rho_N)}
\longrightarrow0.
\tag{21}
$$

The partial Green sums thus converge to $a_0$ in $L^2$. The separated-shell estimates also give their local distributional convergence to the multipole construction. These two limits agree, proving (14) with the actual inner-cutoff data included.

## Common sixteen-row constraint

Apply the dipole lemma to $f_1$, and write its two displayed homogeneous pieces as

$$
a_{-8}=Gb,\qquad a_{-9}=-\sum_j(\partial_jG)m_j.
\tag{22}
$$

The second piece is purely quadratic-harmonic in angle. Indeed

$$
\partial_j\left(C_i|C|^{-9}\right)
=|C|^{-9}(\delta_{ij}-9\omega_i\omega_j),
\qquad \omega=C/|C|,
\tag{23}
$$

whose angular constant part cancels. Thus $a_{-9}=|C|^{-9}Y_2(\omega)$ for a vector-valued degree-two spherical harmonic.

Every other source $f_\alpha$ satisfies (10), and the derivative of the remainder has the same weighted bound in $H^{-8}$ after scaling. The source of $a_{-8}$ scales as $R^{-7/2}$ in (9); the source of $a_{-9}$ scales as $R^{-9/2}$. Since $q>9$, neither can have a nonzero coefficient in that weighted space. Separating their distinct homogeneous degrees gives

$$
D_\alpha a_{-8}=0,\qquad D_\alpha a_{-9}=0
\quad\text{off zero, for all }\alpha.
\tag{24}
$$

The common degree-$-8$ term is zero on the full relative Clifford module. The explicit finite-dimensional argument was established in [the common-row monopole calculation](binary-effective-channel-transport.md#十六行共同约束排除-monopole). In brief, write it as $|C|^{-9}C_iv_i$. The sixteen charge equations imply $v_i=2M_{\alpha i}M_{\alpha9}v_9$ and $\|v_i\|=\|v_9\|$ for $i<9$. Summing over rows gives $v_i=(i/2)J_{i9}v_9$, hence $\sum_{i<9}\|J_{i9}v_9\|^2=32\|v_9\|^2$. But the complete $256=44\oplus84\oplus128$ module has total Spin(9) Casimir $18$, so this sum is at most $18\|v_9\|^2$. Therefore all $v_i$ vanish. No prior singlet or fermion-parity restriction is used.

This proves (2)–(3). It leaves $Y_2$ in the finite-dimensional space

$$
\mathcal K_2=
\{Y\in\mathcal Y_2(S^8)\otimes\mathcal F_{\mathrm{rel}}:
D_\alpha(|C|^{-9}Y)=0\text{ for every }\alpha\}.
\tag{25}
$$

No dimension assertion is needed for the preceding analytic proof. The subsequent exact [quadrupole-kernel calculation](binary-quadrupole-kernel.md) determines this space without restricting the relative module in advance:

$$
\mathcal K_2=\mathbb C Y_*,\qquad
\|Y_*\|_{L^2(S^8)}=1,
\qquad Y_2=A\,Y_*.
\tag{25a}
$$

$Y_*$ is the unique diagonal Spin(9) singlet in $\mathcal Y_2\otimes44$. The proof is the positive identity $\sum_\alpha\|D_\alpha(r^{-9}Y)|_{r=1}\|^2=22\langle Y,C_{\mathrm{tot}}Y\rangle$ followed by the multiplicity-one decomposition; it excludes the $84$, $128$, and nonsinglet components as a conclusion. The scalar $A$ may be zero. This linked finite-dimensional classification does not change any source assumption or remainder estimate above.

Uniqueness of $Y_2$ follows from $q>9$: a nonzero homogeneous degree-$-9$ difference would contribute a fixed nonzero multiple of $R^{q-9}$ to every large weighted shell in (3). Consequently $Y_2$ is independent of the auxiliary inner cutoff, dyadic partition, and row used to construct the Green inverse.

## Improved weak topology

Equation (8) gives $\sum_RR^{p_0}\|R^{9/2}a(R\,\cdot)\|_2^2<\infty$ on enlarged fixed annuli. The leading term in (2) has every exterior moment below nine. Hence

$$
\sum_RR^{p_0}\|R^{9/2}w(R\,\cdot)\|_2^2<\infty.
\tag{26}
$$

Insert a smooth cutoff equal to one on the observation annulus and supported in a slightly larger annulus. Fourier-space interpolation on that fixed domain gives

$$
\|v\|_{H^{-t}}
\le\|v\|_{H^{-7}}^{t/7}\|v\|_2^{1-t/7},
\qquad0\le t\le7.
\tag{27}
$$

Hölder's inequality in the shell sum combines (3) and (26) into the weighted assertion with $q_t$ in (5). Multiplying a single shell norm by $R^{9/2}$ proves the stated profile convergence whenever $q_t>9$. Fixed enlargements of the annulus control intermediate radii between adjacent dyadic scales, so the convergence holds for every $R\to\infty$.

At the available moment endpoints, $q_t$ can approach $5+5t/7$. It exceeds nine precisely for $t>28/5$. For $t=6$, the rate exponent $(q_t-9)/2$ can approach $1/7$ from below. No claim is made at the excluded position-moment or topology endpoints.

## Amplitude and kernel

Let $Z(C)=|C|^2Z_2(C/|C|)$ be any fixed vector-valued harmonic quadratic test. The shell test $[\Delta,\chi(|C|/R)]Z$ is smooth after scaling. Equation (3) therefore makes the remainder in its flux pairing tend to zero at rate $o(R^{-(q-9)/2})$. The explicit normalization from the smoothed-amplitude note gives

$$
\boxed{
\mathcal A_\infty(Z)=
\langle Y_2,Z_2\rangle_{S^8}.
}
\tag{28}
$$

Thus the existing collection of smoothed quadratic functionals is the coefficient of a unique full angular leading profile, rather than merely an unrelated collection of scalar limits.

To fix the complex convention, the distributional pairing used here is linear in the channel coefficient: $\langle a,\phi\rangle_{\mathrm{lin}}=\int\phi^\dagger a$. Thus the scalar in (25a) is

$$
A=\int_{S^8}Y_*^\dagger Y_2
=\mathcal A_\infty(|C|^2Y_*).
\tag{28a}
$$

The quadrupole-kernel note writes this same number as $\langle Y_*,Y_2\rangle$ with a conjugate-linear first slot. There is no complex conjugation discrepancy between the two formulas.

If all these functionals vanish for this chosen child channel, then $Y_2=0$ and the complete coefficient $a$ has the improved weighted negative-Sobolev remainder property (3). This is a concrete conclusion about the kernel of this channel map. It does not show that the parent state vanishes. Other child zero modes, other binary or multi-cluster channels, and parent mass outside this tube have not been removed. Even simultaneous vanishing of selected channel profiles is not a global observability theorem.

All constants and starting radii remain fixed-rank quantities. The weak topology permits finer high-frequency structure than an $L^2$ expansion would, and interpolation from the $H^8$ interface alone does not reach $t=0$. The strong conclusion below uses a separately proved $H^1$ interface. Neither conclusion supplies rank-uniform amplitude suppression, a nonzero asymptotic coefficient, or a positive point-spectrum atom.

## Full child-kernel pairing

The one-dimensional relative profile does not reduce the child zero-mode space to a chosen vector. Define the weighted physical zero-mode spaces

$$
\begin{aligned}
\mathcal Z_N^{p_0}
&=\{\Psi\in\ker H_N:\ \|\langle\rho\rangle^{p_0/2}\Psi\|<\infty\},\\
\mathcal Z_M^s
&=\{\Omega\in\ker H_M:\ \|\langle U\rangle^s\Omega\|<\infty\},
\qquad M=N-1.
\end{aligned}
\tag{29}
$$

Use the weighted norms displayed in (29). For a fixed sufficiently small physical tube and inner radius, form the target with the **unnormalized** cutoff child vector,

$$
\widetilde a_{\Omega,\Psi}(C)
=\left(J_{\mathrm{ref}}\,
 e^{i|c|^{-3}A(c/|c|)}\chi(U/L(C))\Omega\right)^*
 \widetilde\Psi(C,\cdot,\cdot).
\tag{30}
$$

It is exactly linear in $\Psi$ and conjugate-linear in $\Omega$. No choice of a child-kernel basis or dimension is made.

For a unit child vector, $n(C)=\|\chi(U/L(C))\Omega\|$ obeys $n(C)-1=o(R^{-2s})$ on a shell. The normalized and unnormalized coefficients differ by $(n^{-1}-1)\widetilde a$. Equation (8) then shows that this difference has a weighted $L^2$ moment of order $p_0+4s>9$. It cannot change the leading profile in (2). For a general nonzero child vector the corresponding constant normalization factor is restored; (30) is the definition used for the pairing.

Let $\mathscr A_N(\Omega,\Psi)$ be the scalar multiplying $Y_*$ in the leading profile of (30). The cutoff normalization observation, the linearity of all finite parametrix operations before that normalization, and the convergent flux/source sum prove that

$$
\boxed{
\mathscr A_N:\mathcal Z_M^s\times\mathcal Z_N^{p_0}\longrightarrow\mathbb C
\quad\text{is conjugate-linear in its first slot and linear in its second.}
}
\tag{31}
$$

Its natural continuity is in the weighted norms. Indeed the fixed inner-shell flux is bounded by $C\|\Omega\|\|\Psi\|$, while the dyadic source sum is bounded by Cauchy–Schwarz with the summable factor $R^{-(p_0+2s-9)/2}$. The graph hierarchy bounds every child coefficient by $C\|\langle U\rangle^s\Omega\|$. Consequently

$$
|\mathscr A_N(\Omega,\Psi)|
\le C_{N,p_0,s,\delta,R_0}
\|\langle U\rangle^s\Omega\|
\|\langle\rho\rangle^{p_0/2}\Psi\|.
\tag{32}
$$

Thus the amplitude map takes $\mathcal Z_N^{p_0}$ into the continuous **anti-dual** of $\mathcal Z_M^s$, meaning the space of continuous conjugate-linear functionals on that weighted child space. There is no assertion of a uniform bound into the child kernel's plain-$L^2$ Hilbert dual. In particular no kernel-dimension assumption, equivalence of weighted and unweighted kernel norms, or rank-uniform constant is being used.

The reference, radial cutoff, and child dilation are equivariant, and $Y_*$ is a relative Spin(9) singlet. Therefore

$$
\mathscr A_N(U_M(g)\Omega,U_N(g)\Psi)
=\mathscr A_N(\Omega,\Psi),\qquad g\in\operatorname{Spin}(9).
\tag{33}
$$

With the usual relative grading, $44\oplus84$ is even and $128$ is odd. The reference fast sea and its common first jet are even, so

$$
\mathscr A_N(\Gamma_M\Omega,\Gamma_N\Psi)
=\mathscr A_N(\Omega,\Psi).
\tag{34}
$$

In particular parent and child parity eigenvectors of opposite parity have zero pairing. These are selection rules for the complete amplitude pairing, not assumptions that every zero mode is a singlet or has a prescribed parity.

The remaining nonvanishing question can now be stated without choosing one child vector: is the map $\Psi\mapsto\mathscr A_N(\,\cdot\,,\Psi)$ nonzero or injective, possibly after adjoining other independently controlled channels? Nothing proved here answers that question. A vanishing pairing with one child vector is not a vanishing pairing with the full child kernel, and even vanishing against that full kernel does not remove other channels or interior parent mass.

## Strong channel corollary

The actual global estimate in equations (2) and (24) of [the one-test-derivative note](binary-low-test-regularity.md) uses the **same** intrinsic coefficient $a$, child dilation, variable cutoff, physical density and fast-cutoff order as above. Its proved parameter range is $2<s<9/4$. Choose parent and child moments so that

$$
2<s<\frac94,\qquad 4<p_0<5,
\qquad 9<q\le p_0+2s<\frac{19}{2}.
\tag{35}
$$

These choices are available from the accepted moments below five. The stronger source estimate is

$$
\delta^{(1)}_{\alpha,R}
:=\|R^{11/2}f_{\alpha,R}(R\,\cdot)\|_{H^{-1}}
\le C\varepsilon_R R^{-s}\sqrt{M_R},
\qquad
\sum_RR^q(\delta^{(1)}_{\alpha,R})^2<\infty.
\tag{36}
$$

Use precisely the dipole proof above, with $H^{-1}$ source and $L^2$ target. The compact-source near-scale inverse now satisfies $\|G*F\|_2\le C\|F\|_{H^{-1}}$: its high-frequency multiplier has order $-1$, while the same compact-support argument controls its integrable low-frequency singularity. The separated-source estimates (17)–(18) have unchanged scale powers, since their smooth kernels can be paired in $H^1$. Exact reconstruction still follows from (19)–(21). The sixteen-row elimination and uniqueness are unchanged.

Consequently the same coefficient $A$ and unit profile $Y_*$ satisfy

$$
\boxed{
a(C)=A|C|^{-9}Y_*(C/|C|)+w(C),
\qquad
\int_{|C|>R_0}|C|^q|w(C)|^2\,dC<\infty.
}
\tag{37}
$$

This is an actual weighted $L^2$ remainder theorem for the selected channel. In particular,

$$
\boxed{
\left\|R^9a(R\,\cdot)-A|\,\cdot\,|^{-9}
Y_*\left(\frac{\,\cdot\,}{|\,\cdot\,|}\right)\right\|_{L^2(A_0)}
=o\left(R^{-(q-9)/2}\right)
}
\tag{38}
$$

on every fixed annulus $A_0$ away from zero, for all $R\to\infty$. The available exponents give every rate $o(R^{-\delta})$ with $0<\delta<1/4$. The narrower rate range, compared with the original weak topology, records the actual loss $s<9/4$ in the stronger interface. No endpoint assertion at $q=19/2$ or $\delta=1/4$ is made.

## Ninth moment and tail mass

Equation (37) gives every exterior channel moment below nine. It also supplies an exact criterion at the ninth moment. Write $F(C)=A|C|^{-9}Y_*(C/|C|)$, with $\|Y_*\|_{S^8}=1$. Since $q>9$, both correction integrals

$$
\int_{|C|>R_0}|C|^9|w|^2<\infty,
\qquad
\int_{|C|>R_0}|C|^9|F|\,|w|<\infty
\tag{39}
$$

are finite. For the second, pair $|C|^{q/2}w$ with $|C|^{9-q/2}F$; its remaining radial integral is $\int_{R_0}^\infty r^{8-q}dr$.

Expanding $|F+w|^2$ and integrating therefore gives a finite real constant $B_{R_0}$ such that

$$
\boxed{
\int_{R_0<|C|<T}|C|^9|a(C)|^2\,dC
=|A|^2\log(T/R_0)+B_{R_0}
 +o\left(T^{-(q-9)/2}\right).
}
\tag{40}
$$

The rate follows by applying the same weighted Cauchy–Schwarz estimate to the tail of the cross term; the squared-remainder tail is smaller. It follows in particular that

$$
\boxed{
A=0
\quad\Longleftrightarrow\quad
\int_{|C|>R_0}|C|^9|a(C)|^2\,dC<\infty
\quad\Longleftrightarrow\quad
a\text{ has some finite exterior moment of order greater than }9.
}
\tag{41}
$$

In the last implication from left to right, any $q$ in (35) works. If $A\ne0$, every channel moment of order at least nine diverges. This is a nonvanishing criterion for the already defined coefficient, not a proof that its premise occurs for a physical parent state.

The unweighted exterior channel probability also has a sharp leading term:

$$
\boxed{
\int_{|C|>R}|a(C)|^2\,dC
=\frac{|A|^2}{9R^9}
 +o\left(R^{-(q+9)/2}\right).
}
\tag{42}
$$

Indeed $\int_R^\infty r^8r^{-18}dr=R^{-9}/9$, the cross term is bounded by the $q$-weighted tail of $w$ times $O(R^{-(q+9)/2})$, and the squared-remainder tail is $o(R^{-q})$. Thus $|A|^2$ is the actual limit of $9R^9$ times this selected channel's exterior probability. It is also the logarithmic coefficient in (40).

These statements concern the projected intrinsic channel, not the entire parent probability distribution. Vanishing of $A$ gives the stronger channel moment in (41), but does not imply $\Psi_N=0$. Opposite-parity child channels vanish by (34) without providing such an implication, and parent mass in other channels or outside the selected tube remains unrestricted by this corollary. Strong annular $L^2$ convergence does not by itself provide a pointwise value on each sphere or an unsmoothed radial derivative flux.

## Provenance

The unit entry was reread in full. The forum is closed, there is no partner, and no other unit or `AGENTS2.md` was read. The Markdown style skill is used. A focused helper derived the distributional dipole estimate and exact whole-space reconstruction; the actual-source substitution, sixteen-row constraint, Sobolev interpolation, full-child pairing and amplitude identification are developed here. The original weak theorem uses only the established $H^8$ interface. The strong corollary was added only after the actual intrinsic $H^1$ construction in the linked one-test-derivative note was completed and its target/cutoff identity confirmed. The quadrupole classification is a separate linked finite-dimensional result. These supplied physical and algebraic interfaces are used as inputs, not re-audited. Only this new owned note was written; no shared metadata, other note or commit was changed. The new conclusions remain pending independent review.
