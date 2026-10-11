# Eight-charge polynomial bound

Date: 2026-10-12. Status: analytic finite-cutoff bounds; no energy exclusion or binding claim. This supplements the [eight-charge Gaussian trial](superspin-eight-charge-trial.md) and its [evaluation](eight-charge-evaluation.md).

## Result

For any normalized fermion-valued state

$$
\Phi_\omega(X)=e^{-\omega r^2/2}P(\sqrt\omega X),\qquad \deg P\le16,
$$

whose scalar coefficient functions contain only spherical harmonic degrees at least six, put $T=-\Delta/2$. In the trace-orthonormal SU(3) convention,

$$
\boxed{\langle T\rangle>13\omega,\qquad
\frac{26}{\omega}<\langle r^2\rangle<\frac{72}{\omega},\qquad
\langle V\rangle>\frac{104}{5\omega^2}.}
\tag{1}
$$

The optimal kinetic and radius constants for this enlarged polynomial space are

$$
\langle T\rangle\ge\tfrac12\xi_-\omega,\qquad
\frac{\xi_-}{\omega}\le\langle r^2\rangle\le\frac{\xi_+}{\omega},
\tag{2}
$$

where $\xi_-$ and $\xi_+$ are the smallest and largest roots of $L_6^{41}$, respectively. Their approximate values are $26.31693158$ and $71.73407192$. The exact polynomial definition, rather than these decimal evaluations, specifies the constants.

The full eight-charge polynomial has ordinary highest weight $(10,10,10,0)$, hence $h=e_1+e_2+e_3$ weight $30$. Its fermion module has maximum $h$ weight $24$, so every scalar coefficient has orbital $h$ weight at least six. Consequently (1) applies to the complete Gaussian trial at every positive width, including all interference between its coupling coefficients.

## Oscillator calculation

Rescale to $\omega=1$ and write $t=r^2$. The dimension is $D=72$. In spherical harmonic degree $\ell$, the allowed radial polynomial degree is

$$
m=\left\lfloor\frac{16-\ell}{2}\right\rfloor,
$$

and the radial measure is $t^{35+\ell}e^{-t}\,dt$. In the normalized Laguerre basis, compressed multiplication by $t$ is the matrix $J_{m+1}(\alpha)$, $\alpha=35+\ell$, with

$$
(J_k(\alpha))_{jj}=2j+\alpha+1,\qquad
(J_k(\alpha))_{j,j+1}=\sqrt{(j+1)(j+\alpha+1)}.
\tag{3}
$$

Here $j=0,\ldots,k-1$ on the diagonal. Its characteristic polynomial is proportional to $L_k^\alpha$.

For $\ell\ge6$, $k\le6$ and $\alpha\ge41$. The derivative $J_6'(\alpha)$ has diagonal one and off-diagonal entries $\frac12\sqrt{(j+1)/(j+\alpha+1)}<1/6$. It is positive definite by diagonal dominance. Decreasing $k$ takes a principal compression. Thus the smallest eigenvalue over every allowed block is attained at $\ell=6$, $k=6$.

For the largest eigenvalue, increasing $\ell$ by two decreases $k$ by one. The new matrix has the same diagonal as the trailing principal submatrix of the old one and smaller positive off-diagonal entries: their squares differ by $\alpha+1>0$. Perron monotonicity and principal-submatrix interlacing show that its largest eigenvalue decreases. An odd-$\ell$ block is bounded above by the next even-$\ell$ block of the same size, using $J_k'(\alpha)>0$. Therefore the largest eigenvalue also occurs at $\ell=6$, $k=6$.

For this extremal block, the diagonal is $(42,44,46,48,50,52)$ and the squared off-diagonal entries are $(42,86,132,180,230)$. The leading principal minors of $J_6(41)-26I$ are

$$
16,\ 246,\ 3544,\ 45496,\ 453984,\ 1339504,
$$

and those of $72I-J_6(41)$ are

$$
30,\ 798,\ 18168,\ 330696,\ 4005072,\ 4041360.
$$

All are positive. Fourier transformation preserves the polynomial degree cutoff and each harmonic degree, and interchanges $r^2$ with $2T$. This proves (1)–(2) for the radius and kinetic energy.

## Quartic calculation

For any one-variable polynomial $p$ of degree at most sixteen, including vector-valued coefficients,

$$
\int x^2|p(x)|^2e^{-x^2}\,dx>
\frac1{15}\int|p(x)|^2e^{-x^2}\,dx
\tag{4}
$$

unless $p=0$. The even-parity compression has eigenvalues given by the roots of $L_9^{-1/2}$. The first three elementary symmetric functions of their reciprocals are $18$, $48$, and $224/5$, so the sum of reciprocal cubes is

$$
18^3-3\cdot18\cdot48+3\cdot\frac{224}{5}
=\frac{16872}{5}<15^3.
$$

Every reciprocal root is therefore smaller than fifteen. The odd-parity compression uses $L_8^{1/2}$; its reciprocal-root sum is $16/3$, giving a still stronger minimum of at least $3/16$.

Write $q_{IJ}^c=f_{abc}X_I^aX_J^b$. Condition on all rows except $X_I$, then rotate the linear coefficient of $q_{IJ}^c$ into one coordinate of that row. Equation (4), applied conditionally, gives

$$
\langle|q_{IJ}^c|^2\rangle\ge
\frac1{15}\left\langle\sum_a\left|\sum_bf_{abc}X_J^b\right|^2\right\rangle.
$$

Using $V=\frac14\sum_{I\ne J,c}|q_{IJ}^c|^2$, nine spatial rows, and $\sum_{a,c}f_{abc}f_{adc}=6\delta_{bd}$ yields

$$
\langle V\rangle\ge\frac{(9-1)6}{4\cdot15}\langle r^2\rangle
=\frac45\langle r^2\rangle.
\tag{5}
$$

Rescaling gives $\langle V\rangle\ge4\langle r^2\rangle/(5\omega)$, proving the last part of (1). Replacing $26$ by $\xi_-$ gives the stronger exact coefficient $4\xi_-/5$.

The actual eight-charge polynomial has the stronger property that its degree in any complete spatial row $X_I\in\mathbb R^8$ is at most eight. Each Gaussian-conjugated kinetic charge introduces at most one factor from that row, while each quadratic commutator term contains a given row at most once; differentiation only lowers degree. Color rotation within a row preserves this property. The conditional one-variable cutoff above can therefore be reduced to eight. For the even block $L_5^{-1/2}$, the reciprocal-root elementary sums are $10$, $40/3$, and $16/3$, and their reciprocal cube sum is $616<9^3$. The odd block $L_4^{1/2}$ has reciprocal-root sum $8/3$. Thus the conditional constant improves from $1/15$ to $1/9$, proving the trial-specific bound

$$
\boxed{\langle V\rangle\ge\frac4{3\omega}\langle r^2\rangle
>\frac{104}{3\omega^2}.}
\tag{5a}
$$

## Exterior grade

In exterior grade $k\in\{0,2,4,6,8\}$ relative to the seed, every creator lowers fermionic $h$ weight by at least $1/2$. Hence that grade has harmonic degree at least

$$
\ell_k=6+k/2.
$$

Let $\xi_k$ be the smallest root of

$$
L_{\lfloor(16-\ell_k)/2\rfloor+1}^{35+\ell_k}.
$$

For grade probabilities $p_k$, the bounds improve to

$$
\langle T\rangle\ge\frac\omega2\sum_kp_k\xi_k,\qquad
\langle V\rangle\ge\frac4{5\omega^2}\sum_kp_k\xi_k.
\tag{6}
$$

For the actual eight-charge polynomial, (5a) replaces the coefficient $4/5$ by $4/3$ in (6).

Individual coupling coefficients $F_r$ also obey degree $\le8+r$ and parity $r$, so the corresponding Laguerre cutoff can be reduced when studying that coefficient alone. Distinct $F_r$ of the same parity need not be orthogonal. Coefficientwise estimates therefore cannot be summed as though they were bounds on the full norm polynomial. The Yukawa operator also couples adjacent even exterior grades.

## Limitation

For the standard Yukawa form $B=(i/2)\theta^tK(X)\theta$, the real skew matrix $K$ acts on 128 Majoranas and satisfies $\|K(X)\|_{\mathrm F}^2=96r^2$. Clifford diagonalization and Cauchy–Schwarz give

$$
\|B(X)\|=\tfrac14\operatorname{tr}|K(X)|\le16\sqrt3\,r.
$$

Consequently (1) and (5a) only guarantee, for the actual eight-charge trial,

$$
\langle H\rangle\ge
13\omega+\frac{104}{3\omega^2}-\frac{96\sqrt6}{\sqrt\omega}.
\tag{7}
$$

At $\omega=3$, the right side is approximately $-92.91$. Supersymmetry improves a negative bound to zero, but neither result excludes energy below $49.406$. This failure concerns the displayed estimates; it does not prove that a sharper finite-space argument is impossible or that the particular trial is subthreshold. Controlling the actual Yukawa matrix elements and the intermediate coupling coefficients remains necessary.

Equation (7) does rigorously restrict the width of any trial beating the channel upper certificate $U=51534881/1043076$. For $\omega\ge10$, dropping the quartic term gives

$$
\langle H\rangle\ge130-96\sqrt{3/5}>55.6>U.
$$

For $0<\omega\le1/4$, the function $104/(3\omega^2)-96\sqrt6/\sqrt\omega$ is decreasing, and therefore

$$
\langle H\rangle\ge\frac{1664}{3}-192\sqrt6>84>U.
$$

Consequently any member of this family with quotient below $U$ must lie in the compact width window $1/4<\omega<10$, or equivalently $1/\sqrt{1000}<g<8$. The interior comparison remains unresolved.

## Whole-family criterion

The exact scale functional can be reduced to one polynomial positivity problem once its missing coefficients are obtained. Set $z=g^2=\omega^{-3}$ and write

$$
N_0(g)=g^2A(z),\qquad
N_T(g)+gN_B(g)+g^2N_V(g)=g^2C(z).
$$

Here $\deg A\le7$ and $\deg C\le8$. The absence of a constant term follows from $F_0=0$; spatial parity gives the even dependence on $g$. Nonvanishing of the trial gives $A(z)>0$ for $z>0$, and charge-form positivity gives $C(z)\ge0$. The quotient is exactly

$$
\mathcal E(\omega)=z^{-1/3}\frac{C(z)}{A(z)}.
$$

For any positive rational comparator $U$, a full-family inequality $\mathcal E(\omega)\ge U$ for every $\omega>0$ is equivalent to

$$
\boxed{R_U(z):=C(z)^3-U^3zA(z)^3\ge0\qquad(z>0).}
\tag{8}
$$

The degree is at most 24. The equivalence uses the signs above before cubing. Exact rational coefficients would permit a univariate real-root or sum-of-squares certificate; rigorous interval coefficients would require corresponding uniform polynomial bounds. The [actual channel certificate](superspin-nine-channel-trial.md) supplies the rational comparator $U=51534881/1043076$. Positivity of (8) at that value would exclude this Gaussian family from demonstrating binding. Equation (8) is a reduction of the unfinished computation, not a positivity certificate: the required coefficients have not been evaluated here.

## Spectral weighting limitation

Let $P$ denote the exact superspin projection and $c=399/1196$. The local construction obeys

$$
N=\|\mathcal T\psi_\omega\|^2=c\langle\psi_\omega,H^8P\psi_\omega\rangle,
\qquad
\mathcal E=\frac{\langle\psi_\omega,H^9P\psi_\omega\rangle}
{\langle\psi_\omega,H^8P\psi_\omega\rangle}.
$$

Positivity and Hölder yield the valid lower estimate

$$
\mathcal E\ge
\left(\frac{N}{c\|P\psi_\omega\|^2}\right)^{1/8}
\ge\left(\frac{N}{c\|\psi_\omega\|^2}\right)^{1/8}.
\tag{9}
$$

The $H^8$ weighting by itself gives no absolute lower energy above a prescribed channel: an arbitrary nonzero positive measure supported at energy $e$ has every successive moment ratio equal to $e$. The selected spectral measure therefore still needs quantitative information specific to the Gaussian. In particular, the known positive leading coefficient of $N$ cannot be substituted as a global lower bound for $N(g)$; same-parity interference between $F_1,F_3,F_5,F_7$ can affect its intermediate-coupling coefficients.
