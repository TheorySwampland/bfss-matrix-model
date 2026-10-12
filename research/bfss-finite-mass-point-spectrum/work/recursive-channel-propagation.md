# Propagation in an actual child sector

Sixteenth-batch continuation: [Uniform charge division](threshold-uniform-charge.md) removes the canonical resonance exception under a stronger complete source weight $5/2$. The [actual two-core comparison](two-core-overlap.md) supplies the physical $SU(3)$ nonresonant point-child row. Its [quadratic refinement](two-core-second-jet.md), combined with the [complete eigenstate root source](eigenstate-fast-source.md), now proves that physical point-child moment also at resonance. These refinements do not identify the general adaptive forest with one product charge.

## Result

Three concrete first-moment statements are available for canonical channels with actual interacting children.

* A canonical product charge has a source-only weighted division estimate on every child spectral sector separated from the parent energy. Its constant is uniform on a relative spectral gap, independent of child spectral type or multiplicity.
* In an exact scalar partition frame over one such product charge, the child ground-product rows have a first center moment even if the child-excited coefficient does not. A first-order internal commutator controls leakage of excited children into a ground row. No spatial moment, finite multiplicity, or existence assertion for a child ground state is needed.
* The same frame argument controls every actual child point level distinct from the parent energy. Only a resonant child level loses the spectral separation used by the argument.

The second statement resolves a genuine coupling issue beyond projecting an uncoupled free equation. It uses exact scalar-frame geometry and remains valid with a known first-moment defect from the constrained frame range. The current common-fast BFSS extraction is contractive and joins different product charts. Identifying its compressed geometry with this product frame, or proving the corresponding projected row bound, remains necessary before the theorem applies to the complete physical coefficient.

This note extends [Root cone and internal propagation](root-threshold-propagation.md) and [Frame propagation stability](frame-propagation-stability.md), using the complete-source formulation of [Common frame connection](common-frame-connection.md). Written 2026-10-12, fourteenth batch.

## Canonical product

Let

$$
\mathcal H=L^2(\mathbb R^d_c;\mathcal K),\qquad d>4,\qquad r=|c|,
\qquad
D=D_c+M,\qquad
D_c=-\frac i{\sqrt2}\Gamma\cdot\nabla_c .
\tag{1}
$$

The Hermitian center matrices satisfy the Clifford relations. The internal charge $M=M^*$ acts on $\mathcal K$, and each $\Gamma_j$ preserves its domain and anticommutes with $M$. Put

$$
h=M^2\ge0,\qquad
D^2=-\frac12\Delta_c+h .
\tag{2}
$$

The product charge is realized by Fourier transform in $c$ and the spectral calculus of $h$. Its domain is the square-root domain of the right side of (2). The center Clifford matrices commute with every spectral projection of $h$.

For a canonical binary BFSS channel, $d=9$ and $M$ is the graded sum of the two actual physical child charges in one fixed supercharge direction. Thus

$$
h=H_{N_1}\otimes I+I\otimes H_{N_2},
\qquad
P_0:=\mathbf1_{\{0\}}(h)
=\mathbf1_{\{0\}}(H_{N_1})
\otimes\mathbf1_{\{0\}}(H_{N_2}).
\tag{3}
$$

The last identity follows from nonnegativity and the joint spectral theorem. Also $MP_0=0$. The construction does not replace either child by a free Hamiltonian.

## Division away from a child threshold

Fix $q\ne0$, put $\varepsilon=q^2$, and let $\Omega\subset[0,\infty)$ be Borel. Suppose

$$
|\lambda-\varepsilon|\ge\gamma(\lambda+\varepsilon)
\quad\hbox{for almost every }\lambda\in\Omega,
\qquad 0<\gamma\le1,
\tag{4}
$$

with respect to the spectral measure of $h$. Write $E_\Omega=\mathbf1_\Omega(h)$. For $0\le a\le1$, there is a single regularized division operator on that sector with

$$
\boxed{
\mathcal B_{q,\Omega}:
L^2(r^{2+2a}dc;\mathcal K)\longrightarrow
L^2(r^{2a}dc;\mathcal K),
\qquad
\|\mathcal B_{q,\Omega}\|\le C_{d,a}\gamma^{-1/2}.
}
\tag{5}
$$

It acts on the $\Omega$ component of its argument. For an actual distributional solution,

$$
u\in E_\Omega\mathcal H,\qquad
(D-q)u=f,\qquad r^{1+a}f\in\mathcal H,
\tag{6}
$$

the regularized division agrees with $u$, and consequently

$$
\boxed{
\|r^a u\|\le C_{d,a}\gamma^{-1/2}\|r^{1+a}f\|.
}
\tag{7}
$$

In particular, a genuine three-halves weighted charge source yields a first center moment. No derivative of $f$ is used. The same theorem applies to
$Du=q\,u\Upsilon+f$ with a constant right Hermitian involution $\Upsilon$, by diagonalizing its right action and treating the energies $q$ and $-q$. Norms of a multiplet mean Hilbert--Schmidt norms.

For one internal fiber $h=\lambda$, the more informative constant in (7) is

$$
C_{d,a}\left(
1+\frac{\sqrt\lambda+|q|}{\sqrt{|\lambda-\varepsilon|}}
\right).
\tag{8}
$$

Thus an arbitrary child spectral sector $0\le h\le\varepsilon/2$ has a universal constant. So does $h\ge2\varepsilon$. The zero sector is included, whether its dimension is zero, finite, or infinite. The deterioration near a positive threshold is real; the threshold examples in [Internal threshold division](threshold-division.md) rule out a bound uniform through $\lambda=\varepsilon$.

### Fourier proof

Decompose $\mathcal K$ spectrally for $h$. On a fiber with $\lambda\ne\varepsilon$, the bounded internal charge satisfies $M^2=\lambda$, $\|M\|=\sqrt\lambda$. Set

$$
k=\sqrt{2|\lambda-\varepsilon|},\qquad
\tau=\operatorname{sgn}(\lambda-\varepsilon),\qquad
A=\frac{\sqrt2(M+q)}k .
\tag{9}
$$

At $\xi=k\zeta$, the formal inverse of the Fourier symbol is

$$
\left(\frac{\Gamma\cdot\xi}{\sqrt2}+M-q\right)^{-1}
=\frac{\sqrt2}{k}
\frac{\Gamma\cdot\zeta+A}{|\zeta|^2+\tau}.
\tag{10}
$$

A regularization of the quotient on the right has the two bounds

$$
B_{\tau,A}:\dot H^1_\zeta\longrightarrow L^2_\zeta,
\qquad
B_{\tau,A}:\dot H^2_\zeta\longrightarrow\dot H^1_\zeta,
\qquad
\|B_{\tau,A}\|\le C_d(1+\|A\|).
\tag{11}
$$

Here is an explicit construction. When $\tau=1$, use the smooth rational multiplier in (10). Its operator norm is at most $C(1+\|A\|)/|\zeta|$, and its first derivative is at most $C_d(1+\|A\|)/|\zeta|^2$. Hardy's inequality, its application to first derivatives, and the weighted Hardy inequality in $d>4$ give both bounds in (11).

When $\tau=-1$, take a smooth radial cutoff $\chi$ supported in
$||\zeta|-1|<1/4$ and equal to one in a smaller annulus. Outside this annulus use
$(1-\chi)(\Gamma\cdot\zeta+A)/(|\zeta|^2-1)$, which obeys the same multiplier bounds. In the annulus write $t=|\zeta|-1$, $\omega=\zeta/|\zeta|$. Choose a second fixed cutoff $\kappa$ equal to one throughout the radial segments from $t=0$ to the support of $\chi$. For an arbitrary source $g$, put

$$
\begin{aligned}
f_g(t,\omega)&=\kappa(t)(\Gamma\cdot\zeta+A)g(\zeta),\\
T f_g(t,\omega)&=\int_0^1
\partial_t f_g(\theta t,\omega)\,d\theta,\\
N g&=\frac{\chi(t)}{2+t}\,T f_g(t,\omega).
\end{aligned}
\tag{12}
$$

The dilation bound
$\|v(\theta t,\omega)\|_{L^2}\le\theta^{-1/2}\|v\|_{L^2}$
shows that $T:H^1\to L^2$ and $\chi T:H^2\to H^1$. Multiplication by the fixed annular factors, followed by the Hardy inequalities, bounds the localized inhomogeneous norms by the corresponding homogeneous norms. Adding $N$ to the off-annulus multiplier proves (11), with constants independent of fiber multiplicity.

Interpolation of the same operator between the two endpoints gives

$$
\|B_{\tau,A}g\|_{\dot H^a}
\le C_{d,a}(1+\|A\|)\|g\|_{\dot H^{1+a}},
\qquad 0\le a\le1.
\tag{13}
$$

For an actual $L^2$ solution, multiplication of the Fourier equation by the opposite factor in (10) shows that the annular numerator divided by $t$ belongs to $L^2$. The localized numerator is at least $H^1$, so it has a continuous angular-$L^2$ trace in the normal variable. That trace must vanish. The fundamental theorem of calculus therefore identifies (12) with the actual quotient. Away from the sphere the rational inverse already agrees with the solution. This proves the solution identity; no interpolation of a trace-constrained source space is used.

Finally,
$\|F(k\,\cdot)\|_{\dot H^b}=k^{b-d/2}\|F\|_{\dot H^b}$.
The factor $k^{-1}$ in (10) cancels the one-derivative difference between the source and target norms. Since

$$
1+\|A\|\le
1+\frac{\sqrt\lambda+|q|}{\sqrt{|\lambda-\varepsilon|}}
\le C\gamma^{-1/2},
\tag{14}
$$

this proves (8) and (7) fiberwise. The formulas form a measurable operator family. Direct integration proves (5)--(7), because multiplication by $r$ commutes with the internal spectral decomposition. All homogeneous exponents used are below $d/2$.

If only the weighted source is initially specified, its canonical distributional interpretation follows by cutting it off in $1/n<r<n$ and taking the limit in the weighted space, exactly as in the free division proof. The physical sources used below also belong to ordinary $L^2$.

## Ground row in an exact product frame

The preceding theorem alone controls $P_0u$, but a componentwise ground projection after an internal-position-dependent partition need not equal the partition of $P_0u$. The following estimate handles this distinction.

Let $a_j(c,y)$ be real scalar multipliers on the same product space, with

$$
\sum_j a_j^2=1,\qquad
Vu=(a_ju)_j,\qquad
V^*V=I.
\tag{15}
$$

Assume the multipliers preserve the charge core, the commutator column
$L=\operatorname{diag}(D)V-VD=([D,a_j])_j$ extends boundedly, and the internal commutator column obeys, for almost every $c$,

$$
\boxed{
\left(\sum_j\|[a_j,M]w\|_{\mathcal K}^2\right)^{1/2}
\le\frac{A_*}{R+r}\|w\|_{\mathcal K},
\qquad R>0.
}
\tag{16}
$$

For first-order BFSS charges the internal potential commutes with scalar $a_j$. Thus (16) follows directly from a square-summed internal derivative budget; it is not a ground-state tail estimate. Infinite index sets are permitted when the stated column bounds hold.

The partition identity gives $V^*L=0=L^*V$. Define

$$
\mathcal C=LV^*+VL^*,\qquad
\mathcal D=\operatorname{diag}(D)-\mathcal C .
\tag{17}
$$

This is a bounded symmetric perturbation of the direct-sum charge. On its full domain,

$$
\mathcal DV=VD,\qquad
V^*\mathcal D=DV^*,\qquad
[\mathcal D,VV^*]=0.
\tag{18}
$$

These follow first on the core and then by closedness. They are the exact scalar-frame identities; no smallness of $r\mathcal C$ is assumed.

Suppose an actual coefficient multiplet satisfies

$$
\eta\in D(\mathcal D),\qquad
\mathcal D\eta=q\,\eta\Upsilon+e,\qquad
e\in L^2,\qquad r^{3/2}e\in L^2,\qquad q^2=\varepsilon>0.
\tag{19}
$$

Set

$$
u=V^*\eta,\qquad
z=(I-VV^*)\eta,\qquad
\eta=Vu+z,
\qquad r^{1/2}z\in L^2.
\tag{20}
$$

The constrained case $\eta=Vu$ has $z=0$. Write $P_0^\oplus=\operatorname{diag}(P_0)$. Then

$$
\boxed{
\|r^{1/2}P_0^\oplus\eta\|
\le C_d\|r^{3/2}e\|
+\frac{A_*}{\sqrt{2\varepsilon R}}\|\eta\|
+\|r^{1/2}z\|.
}
\tag{21}
$$

In particular the actual componentwise child ground-product coefficient has a first center moment. This theorem assumes no first moment of $(1-P_0^\oplus)\eta$.

### Internal derivative gain

Synthesis in (18) gives the exact product equation

$$
Du=q\,u\Upsilon+V^*e.
\tag{22}
$$

This holds even when $z\ne0$, since the orthogonal frame complement reduces $\mathcal D$. Let

$$
E_-=\mathbf1_{[0,\varepsilon/2]}(h),
\qquad E_+=I-E_- .
\tag{23}
$$

Equation (7), with a universal relative gap, yields

$$
\|r^{1/2}E_-u\|
\le C_d\|r^{3/2}E_-V^*e\|
\le C_d\|r^{3/2}e\|.
\tag{24}
$$

Because $P_0^\oplus V$ is a contraction commuting with $r$, the same bound controls $r^{1/2}P_0^\oplus VE_-u$.

On $E_+\mathcal K$, the bounded map $Mh^{-1}E_+$ has norm at most $\sqrt{2/\varepsilon}$ and takes values in $D(M)$. Using $P_0M=0$ gives the exact identity

$$
\boxed{
P_0a_jE_+
=P_0[a_j,M]\,Mh^{-1}E_+.
}
\tag{25}
$$

There is no differentiated source in (25). Applying (16) at each $c$ gives

$$
\begin{aligned}
\|r^{1/2}P_0^\oplus VE_+u\|
&\le A_*\sqrt{\frac2\varepsilon}\,
\sup_{r\ge0}\frac{\sqrt r}{R+r}\,\|u\|\\
&=\frac{A_*}{\sqrt{2\varepsilon R}}\|u\|.
\end{aligned}
\tag{26}
$$

Equations (20), (24), and (26), together with $\|u\|\le\|\eta\|$, prove (21). This explains why an uncontrolled first moment in the child-excited input is harmless for these particular ground rows: only its commutator with the scalar partition can reach the ground output.

The same proof works with an additional genuine weighted source in (22). It also works on a fixed exterior region with an $A_*/r$ derivative budget, after one fixed radial cutoff; its compact annular commutator is an ordinary finite weighted source.

## Nonresonant child point row

Under the same frame hypotheses, let $\nu>0$ be any point level of $h$ with $\nu\ne\varepsilon$, and write $P_\nu=\mathbf1_{\{\nu\}}(h)$. No finiteness of its multiplicity is required. Put

$$
t_\nu=\frac{\nu+\varepsilon}{2},\qquad
\gamma_\nu=\frac{|\nu-\varepsilon|}{\nu+3\varepsilon},
\qquad
d_\nu=\left|\sqrt\nu-\sqrt{t_\nu}\right|>0.
\tag{26a}
$$

Then

$$
\boxed{
\|r^{1/2}P_\nu^\oplus\eta\|
\le C_d\gamma_\nu^{-1/2}\|r^{3/2}e\|
+\frac{A_*}{\sqrt2\,d_\nu\sqrt R}\|\eta\|
+\|r^{1/2}z\|.
}
\tag{26b}
$$

To prove this, let $E_{\rm good}$ be $\mathbf1_{[0,t_\nu]}(h)$ if $\nu<\varepsilon$, and $\mathbf1_{[t_\nu,\infty)}(h)$ if $\nu>\varepsilon$. This sector obeys (4) with $\gamma_\nu$, so the first term in (26b) controls $P_\nu^\oplus VE_{\rm good}u$. Set $E_{\rm bad}=I-E_{\rm good}$.

Decompose $P_\nu=P_++P_-$ into the two spectral projections of $M$ at $b=\sqrt\nu$ and $b=-\sqrt\nu$; either projection may be zero. On $E_{\rm bad}$ the spectrum of $M$ has distance at least $d_\nu$ from each of these values. For each of these projections one has

$$
P_ba_jE_{\rm bad}
=P_b[a_j,M](M-b)^{-1}E_{\rm bad}.
\tag{26c}
$$

The inverse is a bounded spectral operator with norm at most $d_\nu^{-1}$, taking values in $D(M)$. Summing the two orthogonal output projections, then using (16) and $\sup\sqrt r/(R+r)=1/(2\sqrt R)$, gives the second term in (26b). Adding the projected range defect proves the result.

At $\nu=\varepsilon$ both gaps in (26a) vanish. This is a true limitation of the argument, consistent with the explicit sourced paired-charge threshold examples. The theorem controls nonresonant point rows; it does not exclude a child point level or the corresponding parent threshold.

## Scope for the physical coefficient

For the actual common-fast construction, the complete equation is

$$
(D^0_\alpha-K_\alpha)\eta
=\sqrt\varepsilon\,\eta\Gamma_\alpha+e_\alpha,
\qquad
\eta=F\Psi,\qquad
\|B^{3/2}e_\alpha\|<\infty,
\tag{27}
$$

with the self-adjoint realization and complete source proved in [Common frame connection](common-frame-connection.md). Each exterior diagonal block of $D^0_\alpha$ is an actual canonical product of the form (1).

On one such block, let $P_{0,j}$ be the child ground-product projection. It commutes with the canonical slow charge, kills its internal charge, and commutes with its center radius. Therefore the exact projected equation is

$$
D_{c,j,\alpha}P_{0,j}\eta_j
=\sqrt\varepsilon\,P_{0,j}\eta_j\Gamma_\alpha
+P_{0,j}e_{\alpha,j}
+P_{0,j}(K_\alpha\eta)_j.
\tag{28}
$$

The first source on the right has the required weight. The second is a retained geometric row. Its available critical bound

$$
\|B^{3/2}K_\alpha\eta\|
\lesssim N^2\|B^{1/2}\eta\|
\tag{29}
$$

does not by itself establish its finiteness on the actual coefficient. Decomposing it into ground and excited child projections does not change this issue. The excited retained slow coefficient is distinct from the discarded fast vector whose moment is already proved.

Here the projected conclusion concerns the center radius $r_j=|c_j|$. This weight commutes with $P_{0,j}$ and is bounded above by the slow radius $B_j$, so the known $B_j^{3/2}$ source estimate suffices. An internal spectral projection need not preserve the root-cone support or a full internal-position moment. Neither property is asserted by the projected theorem.

Equation (21) gives a concrete way around this row if the relevant coefficients can be put into one exact product scalar frame with a controlled range defect. It cannot yet be applied by substituting $F$ for $V$: $F=\mathcal A V$ includes fast extraction, and its different branches carry different canonical product spaces. The uncompressed exact identity transports the full parent charge, which is not the same operator as any one of these product charges.

Likewise, bounded radial commutators of $K_\alpha$ do not supply the needed internal commutator identity. A multiplication operator of Coulomb order commutes with every scalar radius weight; the explicit Hermitian counterexample in [Frame propagation stability](frame-propagation-stability.md#critical-coulomb-obstruction) nevertheless has an $L^2$ positive-energy solution without a first moment. The useful information in (25) is its internal spectral cancellation, beyond radial regularity.

The [compatibility-penalized comparison](compatible-form-comparison.md) retains this physical distinction. Its ordinary form domain and resolvent control do not furnish the exact product synthesis identity (22), a weighted replacement for it, or removal of the retained core. The results above establish canonical spectral-sector propagation and an exact-frame ground-row gain, while leaving that specific physical comparison open.

There is an additional issue under recursive refinement: an all-form child capture estimate is not automatically a weighted capture estimate in an independent ancestor center. If a child map discards a nonzero vector $v$, then tensoring $v$ with a center vector $g$ gives a discarded tensor proportional to $g$; $g\in H^1$ can still have $\|r^{1/2}g\|=\infty$. Small unweighted capture loss therefore cannot replace the explicit defect hypothesis in (20). Applying these propagation theorems after recursion requires the actual eigenstate source and defect correlations, or a separate estimate preserving the ancestor weight.

The subsequent [Adaptive physical forest frame](adaptive-forest-frame.md) supplies that separate weighted construction. It proves a complete total-radius weighted source and equivalence of the physical first moment with the final free-center moment, using an ancestor-dependent cutoff at every refinement. The resulting forest still contains stopped physical cores and compressed retained connections; it has not been identified with the exactly reducible same-product scalar frame of (17)--(22). The projected retained connection therefore still requires treatment before the propagation theorem above applies to that general forest.
