# Selected ground energy equivalence

## Result

The rank-independent estimate in [Shifted fermion coercivity](shifted-fermion-coercivity.md) makes the remaining cross term in [the ground polarization Ward identity](ground-polarization-ward.md) relatively absorbable. Combining its shifted algebra uncertainty with the positive Ward norm identity gives a stronger conclusion: the actual selected positive energy, the signed Yukawa response and the radial spinor energy are equivalent up to a uniformly small inverse-radius error. The radial barrier supplies the required global inverse-radius estimate without an annular mass or outer-radius premise.

Let $\Omega_N$ be the normalized physical zero state supplied by the accepted [secondary input](../input/README.md). Retain the selected Cartan multipliers $A_{j,a}$ on branches $j=44,84,128$, with dimensions $n_j=450,1980,3900$, and the unital channel $\mathcal P$ from [the complete selected radial form](selected-radial-form.md). Define

$$
\begin{aligned}
\mathfrak E_N
&=\sum_j\frac j{16n_j}\sum_{\alpha,a}
\|Q_\alpha(A_{j,a}\Omega_N)\|^2,\\
\mathfrak S_N
&=\langle\Omega_N,(\mathcal Y-2F_{\rm rad})\Omega_N\rangle,
\qquad \mathcal Y=F_2+\mathcal P(F_2).
\end{aligned}
\tag{1}
$$

Here $F_{\rm rad}=F_2+F_{\rm mix}/2$ is the actual radial Yukawa multiplier defined in the preceding Ward calculation. The symbol $\mathfrak S_N$ is a scalar signed expectation; it is distinct from the positive shifted-fermion operator $\mathscr S(r,n)$ in the coercivity note. All the vectors in (1) belong to the physical charge form domain, as proved below.

Put $\mathfrak D_N=2\|\mathscr T\Omega_N\|^2$, where $\mathscr T=\partial_r+(9(N^2-1)-1)/(2r)$. The global form argument below also proves its finiteness. For every $0<\eta<1$, constants $C,C_\eta$ independent of $N\ge3$ satisfy

$$
\boxed{\begin{gathered}
\mathfrak D_N-CN^{-5/3}\le\mathfrak E_N
\le15\mathfrak D_N+CN^{-5/3},\\
\tfrac34\mathfrak D_N-CN^{-5/3}\le\mathfrak S_N
\le10\mathfrak D_N+CN^{-5/3},\\
\left|\mathfrak E_N-\frac32\mathfrak S_N\right|
\le\eta\mathfrak E_N+C_\eta\langle r^{-2}\rangle_{\Omega_N}
\le\eta\mathfrak E_N+C_\eta N^{-5/3}.
\end{gathered}}
\tag{2}
$$

Consequently

$$
\mathfrak S_N\ge-CN^{-5/3},
\qquad
\mathfrak E_N=O(N^{-1})
\quad\Longleftrightarrow\quad
\mathfrak S_N\le O(N^{-1})
\quad\Longleftrightarrow\quad
\mathfrak D_N=O(N^{-1}).
\tag{3}
$$

The middle condition means an upper bound $\mathfrak S_N\le C/N$ with a fixed constant; together with the first bound in (3), it is also equivalent to $|\mathfrak S_N|=O(N^{-1})$. None of these upper bounds has been proved. The result is a twenty-second-batch derivation, pending independent review. It identifies the radial derivative as the single remaining upper-estimate problem for this selected family and does not produce a positive spectral atom.

The subsequent [negative-weight calculation](radial-negative-weight.md) proves the unconditional global bound $\mathfrak D_N\le(4\,3^{1/3}+o(1))N^{1/3}$ and improves the inverse-moment constant. Its scalar comparison isolates why those weighted identities alone do not reach $O(N^{-1})$. The [full low-window extension](low-window-radial-bound.md) also controls singular observables and radial Clifford form images of arbitrary physical low spectral packets.

## Complete row comparison

First let $\chi\in C_c^\infty((0,\infty);\mathbb R)$ and use the polar half-density $\Phi=r^{(9(N^2-1)-1)/2}\Omega_N$. Set

$$
\begin{gathered}
b=\|\chi'\Phi\|,
\qquad c=\|\chi\Phi/r\|,
\qquad s=\sqrt2\|\chi\Phi'+\tfrac12\chi'\Phi\|,\\
\mathfrak E_\chi
=\sum_j\frac j{16n_j}\sum_{\alpha,a}
\|\widetilde Q_\alpha(\chi A_{j,a}\Phi)\|^2,
\qquad
L_\chi^2=\sum_jj\,\ell_j(\chi)^2.
\end{gathered}
\tag{4}
$$

The norms integrate radius and angle. The exact actual charge decomposition in [the selected Clifford trial, (39)--(45)](selected-clifford-trial.md#actual-clifford-twirl) gives

$$
\widetilde Q_\alpha(\chi A_{j,a}\Phi)
=\chi\mathcal L_\alpha(A_{j,a})
-\frac{i\chi'}{\sqrt2}C_\alpha A_{j,a}\Phi
+\chi(\mathcal E_\alpha A_{j,a}-A_{j,a}\mathcal E_\alpha)\Phi,
\qquad \|\mathcal E_\alpha\|\le2752/r.
\tag{5}
$$

Measure these rows in the weighted target norm $\sum_jj(16n_j)^{-1}\sum_{\alpha,a}\|\cdot\|^2$. Unitality says

$$
\sum_j\frac j{n_j}\sum_aA_{j,a}^*A_{j,a}=I.
\tag{6}
$$

For the cutoff row, (6) and $C_\alpha^*C_\alpha=I$ give norm exactly $b/\sqrt2$. For the two remainder rows, first estimate $\mathcal E_\alpha A_{j,a}$ with $\|\mathcal E_\alpha\|$ and then use (6); for $A_{j,a}\mathcal E_\alpha$, apply (6) to $\mathcal E_\alpha\Phi$. Each has weighted norm at most $2752c$. No extra branch dimension or charge factor occurs. Hence the two-sided triangle inequality yields

$$
\boxed{\quad
\left|\sqrt{\mathfrak E_\chi}-L_\chi\right|
\le b/\sqrt2+5504c.
\quad}
\tag{7}
$$

The actual cutoff consequence (29) of [shifted coercivity](shifted-fermion-coercivity.md#actual-cutoff-consequence) is

$$
\|\chi\Phi'\|^2
\le4L_\chi^2+6b^2+2C_0c^2,
\tag{8}
$$

where $C_0$ is numerical. Combining (7)--(8) proves a rank-independent estimate

$$
\boxed{\quad s\le C_*\bigl(\sqrt{\mathfrak E_\chi}+b+c\bigr).\quad}
\tag{9}
$$

It is essential here that the cubic term in the integrated potential has been made positive. Keeping the earlier uncontrolled loss $Cr|\tau|$ would not prove (9).

## Absorbed Ward identity

Use precisely the signed source and cross term of [the polarization Ward identity, (21)--(29)](ground-polarization-ward.md#selected-energy-and-remaining-term):

$$
\begin{aligned}
\mathfrak S_\chi&=\langle\chi^2(\mathcal Y-2F_{\rm rad})\rangle_{\Omega_N},\\
\mathfrak E_\chi
&=\tfrac12b^2+20a+4c^2+\tfrac32\mathfrak S_\chi
+\mathfrak C_\chi+\langle\chi^2\mathscr E_6\rangle_{\Omega_N},\\
|a|&\le bc,
\qquad |\mathfrak C_\chi|\le C_{\rm pol}cs,
\qquad \|\mathscr E_6(X)\|\le4200\sqrt{855}/r^2.
\end{aligned}
\tag{10}
$$

Equation (9) and Young's inequality imply, for any $\eta>0$,

$$
|\mathfrak C_\chi|
\le\eta\mathfrak E_\chi+C_\eta(b^2+c^2).
\tag{11}
$$

Substitution into (10) gives the complete annular assertion

$$
\boxed{\quad
\left|\mathfrak E_\chi-\frac32\mathfrak S_\chi\right|
\le\eta\mathfrak E_\chi+C_\eta(b^2+c^2).
\quad}
\tag{12}
$$

In particular, the degree-ten correlation identified in [the surviving correlation calculation](ground-polarization-ward.md#surviving-correlation) does not require a separate smallness premise. It has not been shown to vanish or to have a sign; (11) controls its complete contribution as a relative form error. Equation (12) is valid for every real compact annular cutoff, without a natural-radius support condition or a lower mass bound.

## Global inverse radius

The exact-eigenvector radial comparison in [the radial barrier, equation (6)](radial-barrier.md#radial-norm-comparison) applies to the normalized zero state. Write

$$
d=N^2-1,\qquad \mathfrak s_N=\sqrt d\,N^{-1/6},
\qquad R_N=\mathfrak s_N/4,
\qquad p_N(r)=\|\mathbf1_{\{|X|\le r\}}\Omega_N\|^2.
\tag{13}
$$

Using even the original coarse Yukawa bound $F\ge-24\sqrt{Nd}\,r$, that comparison gives, for $0<r\le R_N$,

$$
p_N(r)\le p_N(R_N)(r/R_N)^{\beta_N},
\qquad
\beta_N=2+\sqrt{78d^2-36d+4}>2.
\tag{14}
$$

The displayed discriminant is positive for every $N\ge3$. The origin regularity needed for this comparison follows from local elliptic regularity of the actual zero state. By integration against its radial probability measure,

$$
\begin{aligned}
\langle r^{-2}\rangle_{\Omega_N}
&\le R_N^{-2}+2\int_0^{R_N}r^{-3}p_N(r)\,dr\\
&\le R_N^{-2}\left(1+\frac2{\beta_N-2}\right)
\le\frac{32N^{1/3}}{N^2-1}
\le36N^{-5/3}.
\end{aligned}
\tag{15}
$$

The first line combines the outer contribution with the boundary term of the inner integration by parts. Thus no upper radius moment enters this rank estimate. More generally, (14) controls the inverse moment of every order less than $\beta_N$, with its explicit $R_N$ scale; only order two is needed here.

## Global form domain

For each fixed rank, [the accepted ground-state moment consequence](ground-measure.md) gives $\langle r^p\rangle<\infty$ for every $0<p<5$. Testing $H\Omega_N=0$ against scalar compact cutoffs and using $V\ge0$, $\|F(X)\|\le C_Nr$, and the finite first moment proves

$$
\nabla\Omega_N\in L^2,
\qquad V^{1/2}\Omega_N\in L^2.
\tag{16}
$$

For example the exact compact-cutoff identity is $\tfrac12\|\nabla(\chi\Omega_N)\|^2+\langle\chi^2V\rangle=-\langle\chi^2F\rangle+\tfrac12\|d\chi\,\Omega_N\|^2$; exhausting cutoffs and Fatou's lemma give (16). This step uses fixed-rank constants and claims no uniform kinetic bound.

Each $A=A_{j,a}$ is a bounded smooth degree-zero physical multiplier away from the origin, with $|\nabla A|\le C_N/r$. The charge is first order with constant principal matrices and a degree-two multiplication part. Consequently its distributional image on $A\Omega_N$ is bounded by fixed-rank multiples of

$$
|\nabla\Omega_N|+r^{-1}|\Omega_N|+r^2|\Omega_N|.
\tag{17}
$$

These are square integrable by (15)--(16) and the finite fourth radial moment. This retains the commutator of the principal charge matrices with $A$; it does not treat $A$ as a scalar charge multiplier.

For an explicit core approximation, take $0\le\chi_{\delta,L}\le1$, vanishing for $r\le\delta$ and $r\ge2L$, equal to one on $2\delta\le r\le L$, with inner and outer derivatives bounded by $C/\delta$ and $C/L$. Equation (14) gives

$$
\|\chi_{\delta,L}'\Omega_N\|^2
\le C\delta^{-2}p_N(2\delta)+CL^{-2}
\longrightarrow0
\quad(\delta\downarrow0,\ L\uparrow\infty).
\tag{18}
$$

At each fixed rank the first term tends to zero because $\beta_N>2$. Products $\chi_{\delta,L}A\Omega_N$ are smooth compact physical vectors. Equation (17), dominated convergence and (18) show convergence of these products and all sixteen charge images. Thus $A\Omega_N$ belongs to the closed physical charge form domain, establishing the finiteness of (1).

The same argument applies to $C_\alpha\Omega_N$ and makes the global radial derivative norm finite. In (12), $\mathfrak E_{\chi_{\delta,L}}\to\mathfrak E_N$, $b\to0$ and $c^2\to\langle r^{-2}\rangle$. The Yukawa expression in $\mathfrak S_\chi$ is bounded by $C_Nr$, so its expectation converges by the finite first moment. The inverse-square remainder converges by (15). Passing to the limit in (12) proves the last line of (2). The first two lines follow from the further comparison below.

## Variational scope

Let $m_j$ denote the global scalar branch mass. The exact singlet Gram calculation gives $\sum_jjm_j=1$, and the energy is scalar on each selected irreducible family. Therefore at least one nonzero branch has trial energy per norm at most $\mathfrak E_N$. Its dimension is at least 450, and it is orthogonal to the singlet zero state. This remains a full-space form trial statement in a sector with continuum from zero; it does not force any positive eigenvalue.

For a compact cutoff the earlier Dirichlet conclusion remains

$$
\lambda_{256}^D(R)
\le\min_{j:m_j(\chi)>0}\frac{\mathfrak e_j(\chi)}{m_j(\chi)}
\le\frac{\mathfrak E_\chi}{\|\chi\Omega_N\|^2},
\qquad \operatorname{supp}\chi\Subset(0,R).
\tag{19}
$$

Graph exhaustion can approximate the global trial energy, but it supplies no fixed multiple of the natural radius for $R$. Thus neither a natural-radius Dirichlet count nor an exact positive atom follows merely from a hypothetical global bound in (3). The proved gain is the removal of the independent correlation and Yukawa-cancellation bottlenecks, with an unconditional rank estimate for their inverse-radius remainder. The radial derivative upper bound and the physical conversion to point spectrum are distinct unresolved steps.

## Positive Ward comparison

There is an additional estimate that controls the signed response by the radial derivative in both directions. To keep the normalizations explicit, write $H_I^\perp$ for the perpendicular multiplier in [shifted coercivity](shifted-fermion-coercivity.md), $H_I^{\rm tot}$ for the total multiplier in [the polarization Ward identity](ground-polarization-ward.md), and

$$
R_I=\frac{i}{8}C^t\gamma^IC,
\qquad R_I^{\rm W}=8R_I,
\qquad \|H_I^{\rm tot}-H_I^\perp\|\le16,
\qquad \|R_I\|\le2.
\tag{20}
$$

The actual shifted coefficients and positive graph are

$$
g_I=-\frac9{16}H_I^\perp\quad(|I|=2),
\qquad
g_I=\frac3{16}H_I^\perp+3r^3\tau_I(n)\quad(|I|=3),
\qquad \mathscr S=\sum_Ig_I^2.
\tag{21}
$$

The unscaled cubic invariant in the Ward note is $r^3\tau_I(n)$. Its actual vectors $\mathcal K_I$ therefore satisfy exactly

$$
\mathcal K_I
=16\frac\chi r g_I\Omega_N
+\frac\chi r B_I\Omega_N
-\frac{\chi'}2R_I^{\rm W}\Omega_N,
\qquad
\|B_I\|\le
\begin{cases}152,&|I|=2,\\56,&|I|=3.\end{cases}
\tag{22}
$$

Indeed $B_I=-9(H_I^{\rm tot}-H_I^\perp)+R_I^{\rm W}/2$ on grade two and $B_I=3(H_I^{\rm tot}-H_I^\perp)+R_I^{\rm W}/2$ on grade three. With $Q_\chi=b^2+c^2$, the positive identity $\sum_I\|\mathcal K_I\|^2=1920s^2$ gives, for any $\epsilon>0$,

$$
\left\langle\frac{\chi^2}{r^2}\mathscr S\right\rangle
\le(1+\epsilon)\frac{15}{2}s^2+C_\epsilon Q_\chi.
\tag{23}
$$

Let $R_\tau=\sum_{|I|=3}\tau_I(n)R_I$, and set $M_{R,\chi}=\langle\chi^2r\|R_\tau\|\rangle$. The actual shifted uncertainty, equation (24) of the coercivity note, gives

$$
\left\langle\frac{\chi^2}{r^2}\mathscr S\right\rangle
\ge\eta\frac{63}{2}M_{R,\chi}-C_\eta c^2.
\tag{24}
$$

Choosing $\epsilon=1/6$ and $\eta=5/6$ in (23)--(24) yields $M_{R,\chi}\le s^2/3+CQ_\chi$. The exact relation $F_2=-12rR_\tau$ and the sharp selected-channel estimate $\|\mathcal P(R_\tau)\|\le|\tau|/10\le\sqrt2\|R_\tau\|/10$ then prove

$$
\boxed{\begin{aligned}
M_{R,\chi}&\le\tfrac13s^2+CQ_\chi,\\
\left|\langle\chi^2\mathcal Y\rangle\right|
&\le\left(4+\frac{2\sqrt2}{5}\right)s^2+CQ_\chi.
\end{aligned}}
\tag{25}
$$

This bounds the magnitude of the actual Yukawa expectation; it assumes no pointwise sign for it. The scalar cubic expectation also obeys $\langle\chi^2r|\tau|\rangle\le\sqrt2s^2/3+CQ_\chi$.

Subtracting the two exact selected-energy formulas (29)--(30) of the Ward note gives

$$
\langle\chi^2F_{\rm rad}\rangle
=-\frac83s^2+\frac43b^2-\frac83a+\frac43c^2.
\tag{26}
$$

Thus (25)--(26), with $|a|\le bc$, imply

$$
\boxed{\quad
\tfrac34s^2-CQ_\chi\le\mathfrak S_\chi
\le10s^2+CQ_\chi.
\quad}
\tag{27}
$$

For the lower coefficient, $16/3-4-2\sqrt2/5>3/4$; for the upper one, $16/3+4+2\sqrt2/5<10$.

More directly, the exact formula $\mathfrak E_\chi=8s^2+\tfrac32\langle\chi^2\mathcal Y\rangle-\tfrac72b^2+28a+\mathfrak C_\chi+\langle\chi^2\mathscr E_6\rangle$ and (25) bound its leading coefficient between $2-3\sqrt2/5$ and $14+3\sqrt2/5$. Applying Young's inequality to $|\mathfrak C_\chi|\le C_{\rm pol}cs$ with coefficient $1-3\sqrt2/5>0$ proves

$$
\boxed{\quad
s^2-CQ_\chi\le\mathfrak E_\chi
\le15s^2+CQ_\chi.
\quad}
\tag{28}
$$

This direct comparison is not circular: it uses the positive Ward identity, the actual shifted commutator uncertainty and the sharp selected channel. It does not use (7)--(12) to control its own right side. The global approximation established above sends $s^2$ to $\mathfrak D_N$ and $Q_\chi$ to $\langle r^{-2}\rangle$, completing the first two lines of (2). Neither scalar dilation virial nor the known ground-state moments give the remaining $\mathfrak D_N=O(N^{-1})$ bound.
