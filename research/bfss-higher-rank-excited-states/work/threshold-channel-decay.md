# Threshold channel decay

Date: 2026-10-12. Status: new threshold division theorem, smooth positive-internal-energy charge recoupling, and exact multipole criterion. Actual complement reconstruction closes the required residual estimate; the uniform internal-valley coercivity lowers the superspin cutoff to $\kappa_3>6$. Every such SU(3) eigenfunction has all spatial moments below order five, including admitted internal thresholds. Uniform unprojected division also gives finite total point-spectrum multiplicity below each finite positive energy bound across the whole high-superspin reducing sum. These research derivations have not been independently reviewed.

## Result

Let $H_3\psi=E\psi$, $E>0$, in an exact superspin/color sector $(\kappa,\chi)$ with $\kappa_3>6$. Combining the division theorem below with [actual threshold complement reconstruction](threshold-complement-reconstruction.md) and [internal valley coercivity](internal-valley-coercivity.md) gives

$$
\boxed{\quad
\int\langle X\rangle^p|\psi(X)|^2\,dX<\infty
\qquad(0\le p<5).
\quad}
\tag{A}
$$

There is no internal threshold exclusion in (A). In particular these eigenfunctions have a finite first spatial moment. Across the whole reducing sum $\kappa_3>6$, including both color signs, $(0,E_{\max}]$ contains only finitely many point eigenvalues counting full multiplicity for every finite $E_{\max}$. At nonadmitted internal energies the Schwartz conclusion holds. At an admitted threshold, the angular-refined range is $p<2\ell_0+5$, with $\ell_0$ defined by the smooth recoupling below.

The mechanism respects a sharp limitation: at a genuine internal threshold, division by the center kinetic energy loses two spatial weights. A fixed, arbitrarily large angular momentum does not reduce that loss. In fact, in every fixed angular sector there are channel vectors satisfying

$$
u\in L^2,\qquad
\langle y\rangle^2g\in L^2,\qquad
\langle y\rangle^\epsilon u\notin L^2\quad(\epsilon>0),
\qquad
g=(1+K)^{-1}(K-E)u.
\tag{1}
$$

Here the internal energy equals $E>0$, and the center dimension is nine. Thus the earlier BFSS residual gain $a\mapsto a+3/2$ cannot, by itself, initiate a positive-moment bootstrap at a threshold. Even replacing $3/2$ by $2$ would not suffice. The new reconstruction theorem supplies the stronger gain $a\mapsto a+5/2$, which is what closes (A).

There is nevertheless a sharp useful threshold theorem. In relative degree $\ell$, a source with two extra weights gives

$$
\boxed{
\langle y\rangle^{s+2}g\in L^2
\quad\Longrightarrow\quad
\langle y\rangle^s u\in L^2,
\qquad 0\le s<\ell+\frac52.
}
\tag{2}
$$

If the source is Schwartz, a nonzero degree-$\ell$ harmonic multipole gives the exact spatial-moment range

$$
\boxed{\quad
\int\langle y\rangle^p|u(y)|^2\,dy<\infty
\quad\Longleftrightarrow\quad
p<2\ell+5,
\quad p\ge0.
\quad}
\tag{3}
$$

For a finite collection of angular degrees, use the smallest degree with a nonzero multipole. If every multipole vanishes, the threshold coefficient is Schwartz. The endpoint in (3) diverges logarithmically.

At positive internal energy, the angular degree in these statements must be defined using a charge recoupling smooth at $p=0$. The usual free-active recoupling used to identify the unweighted channel spectrum contains $p/|p|$ and does not automatically preserve spatial moments. A suitable smooth recoupling and its exact color sign are supplied below.

The Schwartz argument of [high-superspin polynomial moment](high-superspin-polynomial-moment.md) extends to the lowered cutoff using the new internal coercivity. Its exceptional set can be reduced from the full internal spectrum $\Sigma_{>2}$ to the energies actually admitted by that exact channel sector. An eigenfunction is Schwartz whenever its energy avoids this smaller set, including when it belongs to $\Sigma_{>2}$ but its threshold component in that sector vanishes.

## Exact threshold splitting

Retain the notation

$$
A=H_2|_{\Pi_{>2}},\qquad K=A-\frac12\Delta_y,\qquad
v=PL\psi,\qquad
g=\bigl[I-(1+E)(1+K)^{-1}\bigr]v.
$$

Here $\Pi_{>2}$ is the entire ordinary internal sum $\mu_2>2$, and $\Sigma_{>2}=\sigma(A)$. The new internal-valley theorem proves compact resolvent, a positive gap $g_*$, and uniform control of internal radius, kinetic form, and quartic form by $A$. These qualitative estimates replace the earlier explicit $\Pi_9$ bounds. The established extraction argument then proves, whenever $\rho^a\psi\in L^2$,

$$
\langle y\rangle^{a+3/2}g\in L^2,
\qquad
\langle y\rangle^{a+1}(P-1)L\psi\in L^2.
\tag{4}
$$

These are weights in the actual center variable after the exact nonlocal projection. No slow support is assigned to $v$ or $g$. The original extracted coefficient is reconstructed only after combining $v$ with its projection error.

Use the full internal spectral projection $Q_E=\mathbf1_{\{E\}}(H_2)$ on the original slow space. It commutes with the center weight, $K$, the slow charges, and $P$. On $\operatorname{Ran}\Pi_{>2}$ it agrees with $\mathbf1_{\{E\}}(A)$ and vanishes if $E\notin\Sigma_{>2}$. The ordinary-type cutoff $\Pi_{>2}$ itself is not asserted to commute with the slow charges. All charge commutations below use the full internal operator, or the relevant complete internal multiplet identified below. On $1-Q_E$, the proof of [all-order channel division](all-order-channel-division.md) applies without change: the lower internal energies remain open channels and the upper complement remains gapped. Therefore

$$
\langle y\rangle^{a+1/2}(1-Q_E)v\in L^2.
\tag{5}
$$

No assumption that $E$ is the lowest channel threshold is used.

On the finite-dimensional threshold eigenspace, put $u=Q_Ev$ and $g_E=Q_Eg$. Fourier transformation in $y$ gives exactly

$$
\frac{|p|^2}{2}\widehat u(p)
=\left(1+E+\frac{|p|^2}{2}\right)\widehat g_E(p).
\tag{6}
$$

In particular, with $c=1+E$,

$$
u=g_E+2c(-\Delta_y)^{-1}g_E.
\tag{7}
$$

Equation (7) initially means equality of Fourier multipliers almost everywhere away from $p=0$. An $L^2$ homogeneous solution supported at that one momentum point is zero. This observation gives uniqueness and is used below when constructing the weighted inverse.

## Weighted radial inverse

The calculation works in dimension $d\ge5$. Fix a scalar spherical harmonic degree $\ell$, allowing any Hilbert multiplicity space. The positive radial Laplacian is

$$
\mathcal L_\ell
=-\partial_r^2-\frac{d-1}{r}\partial_r
 +\frac{\ell(\ell+d-2)}{r^2}.
$$

For a compactly supported smooth radial source $h$, the solution regular at zero and decaying at infinity is

$$
\begin{aligned}
\mathcal L_\ell^{-1}h(r)
=\frac1{2\ell+d-2}\biggl[
&r^{-\ell-d+2}\int_0^r t^{\ell+d-1}h(t)\,dt\\
&+r^\ell\int_r^\infty t^{1-\ell}h(t)\,dt
\biggr].
\end{aligned}
\tag{8}
$$

For $s\ge0$, set

$$
\alpha=\ell+\frac d2-2-s,\qquad
\beta=\ell+\frac d2+s.
$$

Use logarithmic radius $r=e^t$ and put

$$
w(t)=r^{d/2+s}\mathcal L_\ell^{-1}h(r),
\qquad z(t)=r^{d/2+s+2}h(r).
$$

The two terms in (8) become one-sided convolutions with exponential kernels of respective $L^1$ norms $1/\alpha$ and $1/\beta$. Since $\alpha+\beta=2\ell+d-2$, Young's inequality gives

$$
\boxed{
\|r^s\mathcal L_\ell^{-1}h\|_{L^2(r^{d-1}dr)}
\le
\frac{\|r^{s+2}h\|_{L^2(r^{d-1}dr)}}
{(\ell+d/2-2-s)(\ell+d/2+s)},
\qquad 0\le s<\ell+\frac d2-2.
}
\tag{9}
$$

Equivalently, the conjugated differential operator is

$$
-\partial_t^2+(2s+2)\partial_t+\alpha\beta.
$$

Its Fourier symbol has modulus at least $\alpha\beta$, giving the same constant. That homogeneous constant is optimal: a normalized test function almost constant on an increasingly long $t$ interval approaches it.

Approximate a general $h\in L^2(\langle r\rangle^{2s+4}r^{d-1}dr)$ by smooth compact sources. Apply (9) both at $s$ and at zero. The approximating inverses converge in $L^2$ and in the $r^s$-weighted space, yielding a distributional inverse and

$$
\|\langle r\rangle^s\mathcal L_\ell^{-1}h\|
\le C_{d,\ell,s}\|\langle r\rangle^{s+2}h\|.
\tag{10}
$$

The constructed inverse agrees with the Fourier inverse whenever an $L^2$ solution already exists, by uniqueness after (7). Applying (10) to (7) proves (2). Orthogonality of spherical harmonics permits summation over any collection $\ell\ge\ell_0$, uniformly for $0\le s<\ell_0+d/2-2$: the denominator in (9) is smallest at $\ell_0$.

The two-weight loss is a scaling property of the operator. The angular term changes the positive denominator and the upper admissible weight, but does not change that loss.

## Division uniform through every threshold

A stronger statement at output weight $1/2$ controls the energy dependence. Let $A\ge0$ be any self-adjoint operator on a Hilbert space $\mathcal H$, without a compactness or multiplicity assumption. Put $K=A-\Delta_y/2$ on the nine-dimensional center space. For $u\in L^2$, define the bounded residual

$$
g=\bigl[I-(1+E)(1+K)^{-1}\bigr]u,
\qquad E>0.
$$

Then

$$
\boxed{
\|\langle y\rangle^{1/2}u\|
\le C_9(1+E)\|\langle y\rangle^{5/2}g\|.
}
\tag{U1}
$$

The constant is independent of the internal spectrum, all gaps, and proximity to any threshold. In particular it is uniform for $E$ in a bounded set. Its proof retains the lower open channels and their $L^2$-forced shell cancellation.

The scalar lemma is the uniform estimate, for every real $b$ and Hilbert multiplicity space,

$$
(|p|^2-b)v=f,\quad v\in L^2,
\qquad
\|v\|_{\dot H^t}\le C\|f\|_{\dot H^{t+2}},
\qquad t=0,\frac12.
\tag{U2}
$$

First take $b=1$. Choose a smooth radial cutoff $\vartheta$ supported in $1/2<|p|<3/2$ and equal to one near the unit sphere. Near that sphere the $L^2$ quotient forces the trace of $f$ to vanish. In collar coordinates $t=r-1$, Hilbert-valued $H^1$ continuity in $t$ shows that a nonzero trace would make $f/t$ nonintegrable. The identity

$$
\frac{f(1+t,\omega)}t
=\int_0^1\partial_r f(1+\theta t,\omega)\,d\theta
$$

and the dilation factor $\theta^{-1/2}$ give

$$
\left\|\frac{\vartheta f}{r^2-1}\right\|_2
\le C\|f\|_{H^1(U)},\qquad
\left\|\frac{\vartheta f}{r^2-1}\right\|_{H^1}
\le C\|f\|_{H^2(U)}
\tag{U3}
$$

on a fixed bounded collar $U$. Derivatives of the quotient use one further derivative of $f$; differentiating in $t$ only improves the dilation factor. Smooth charts and cutoffs have fixed constants.

For a fixed bounded set $U$ and integer $k\le s<9/2$,

$$
\|f\|_{H^k(U)}\le C_{U,k,s}\|f\|_{\dot H^s}.
\tag{U4}
$$

To prove this, split Fourier frequencies at one. The high-frequency derivatives through order $k$ are controlled in $L^2$ because $k\le s$. Each low-frequency derivative of order $j\le k$ is bounded in $L^\infty$ by Cauchy–Schwarz and the finiteness of $\int_{|\xi|<1}|\xi|^{2j-2s}d\xi$. Apply (U4) with $(k,s)=(1,2)$ and $(2,5/2)$ in (U3). This controls the collar contribution to both norms in (U2).

Away from the sphere, the unrestricted smooth multiplier

$$
m(p)=\frac{1-\vartheta(p)}{|p|^2-1}
$$

satisfies $|m(p)|\le C|p|^{-2}$ and $|\nabla m(p)|\le C|p|^{-3}$. Iterated weighted Hardy inequalities give

$$
\||p|^{-k}h\|_2\le C\|h\|_{\dot H^k},
\qquad k=1,2,3,
$$

since $9>2k$. These follow by integration by parts from $\operatorname{div}(p|p|^{-2k})=(9-2k)|p|^{-2k}$. Therefore multiplication by $m$ maps $\dot H^2$ to $L^2$ and $\dot H^3$ to $\dot H^1$. Interpolation gives its map from $\dot H^{5/2}$ to $\dot H^{1/2}$. Only this unrestricted multiplier is interpolated; no interpolation of a trace-constrained family is invoked. This proves (U2) at $b=1$.

For $b=a^2>0$, use $F(q)=f(aq)$ and $V(q)=a^2v(aq)$. Both sides of (U2) acquire the same factor $a^{2+t-9/2}$, proving a constant independent of $a$. For $b=-a^2<0$, the multiplier $(|p|^2+a^2)^{-1}$ obeys the same unrestricted Hardy bounds, uniformly in $a$. At $b=0$ apply them to $|p|^{-2}$. Combining $L^2$ and $\dot H^{1/2}$ proves the uniform inhomogeneous version of (U2).

Finally use a spectral representation $\mathcal H=\int^\oplus\mathcal V_\lambda\,d\mu(\lambda)$ for $A$. Internal spectral transformation commutes with momentum Sobolev operators, so

$$
H^s(\mathbb R^9;\mathcal H)
=\int^\oplus H^s(\mathbb R^9;\mathcal V_\lambda)\,d\mu(\lambda)
$$

with the same Bessel norm. Define the already measurable $L^2$ field

$$
v_\lambda(p)=\frac{\widehat u_\lambda(p)-\widehat g_\lambda(p)}{2(1+E)}.
$$

The bounded residual formula gives

$$
\bigl(|p|^2-2(E-\lambda)\bigr)v_\lambda(p)=\widehat g_\lambda(p).
$$

Apply (U2) for almost every $\lambda$, square, and integrate. There is no need to construct a measurable family of inverses: $v_\lambda$ was defined directly from the given fields. This proves (U1), without requiring $u\in D(K)$.

## Sharp multipole obstruction

For a Schwartz source in a fixed degree, define its Hilbert-valued radial multipole

$$
M_\ell(h)=\int_0^\infty t^{\ell+d-1}h(t)\,dt.
\tag{11}
$$

If $h$ is compactly supported, (8) gives the exact exterior formula

$$
\mathcal L_\ell^{-1}h(r)
=\frac{M_\ell(h)}{2\ell+d-2}r^{-\ell-d+2}.
\tag{12}
$$

If $h$ is Schwartz, the difference between the two sides of (12), together with each fixed derivative, decreases faster than every power. This follows directly by replacing $\int_0^r$ by $\int_0^\infty-\int_r^\infty$ in (8).

For nonzero $M_\ell(h)$, the squared norm of the tail with spatial moment $p$ is proportional to

$$
\int_1^\infty r^{p-2\ell-d+3}\,dr.
$$

It converges precisely when $p<2\ell+d-4$. This proves (3) when $d=9$. It also proves that the upper endpoint of (2) cannot be included for arbitrary smooth sources. If $M_\ell(h)=0$, (8) instead has rapid decay; local elliptic regularity, or Fourier division below, gives a Schwartz solution.

For finitely many degrees, write $\ell_*$ for the smallest degree with a nonzero multipole vector. Orthogonality prevents cancellation between degrees and multiplicity components. The exact spatial-moment ceiling is then $2\ell_*+d-4$. If no multipole is nonzero, the solution is Schwartz.

There is a coordinate-free Fourier criterion. For a Schwartz source $h$, $(-\Delta)^{-1}h$ is Schwartz exactly when

$$
H(\partial_p)\widehat h(0)=0
\quad\text{for every homogeneous harmonic polynomial }H.
\tag{13}
$$

Equivalently, every harmonic spatial moment $\int H(y)h(y)\,dy$ vanishes, with complex conjugation inserted when using a complex harmonic basis. Indeed, Fischer decomposition writes each homogeneous Taylor polynomial of $\widehat h$ as its top harmonic term plus $|p|^2$ times a polynomial of two lower degrees. Condition (13) says precisely that every Taylor polynomial is divisible by $|p|^2$. The Taylor remainder and all its required derivatives remain divisible smoothly after choosing sufficiently high Taylor order. Thus $|p|^{-2}\widehat h$ is smooth at zero and Schwartz at infinity. The converse follows from smooth divisibility.

In a fixed angular degree only its leading harmonic Taylor coefficient is obstructed. If the source is Schwartz and the allowed degrees satisfy $\ell\le L$, an independently known moment $\langle y\rangle^{L+d/2-2}u\in L^2$ forces every multipole to vanish, hence forces $u$ to be Schwartz. Residual smoothness is essential to this last implication.

## Smooth positive-energy recoupling

Fix a finite-dimensional complete internal positive-energy multiplet at energy $e>0$. Write it as

$$
\mathcal E_e=F_a\otimes
\bigoplus_\eta V_\eta\otimes\mathbb C^{n_{e,\eta}},
\qquad F=44\oplus84\oplus128.
\tag{14}
$$

The $\eta$ labels are internal superspin. The ordinary internal representation is $F_a\otimes V_\eta$. Let $a_\alpha$ be the internal normalized charges and $d_\alpha(p)$ the unnormalized relative charges, with the graded tensor convention included. Thus

$$
\{a_\alpha,a_\beta\}=2\delta_{\alpha\beta},\qquad
\{d_\alpha(p),d_\beta(p)\}=2t\delta_{\alpha\beta},\qquad
\{a_\alpha,d_\beta(p)\}=0,
\qquad t=|p|^2/2.
$$

The total normalized charges are

$$
c_\alpha(p)=\frac{\sqrt e\,a_\alpha+d_\alpha(p)}{\sqrt{e+t}}.
$$

For $t>0$ put $b_\alpha=d_\alpha/\sqrt t$ and $\theta=\arctan\sqrt{t/e}$. Define

$$
U_e(p)=\exp\left[-\frac{\theta}{2}
\sum_{\alpha=1}^{16}a_\alpha b_\alpha(p)\right].
\tag{15}
$$

The sixteen anti-Hermitian terms commute with each other. Their elementary two-generator rotations give

$$
U_e(p)a_\alpha U_e(p)^*=c_\alpha(p).
\tag{16}
$$

Unlike the rotation to the free active module, (15) is smooth at $p=0$. Its exponent can be written

$$
-\frac12\frac{\arctan\sqrt{t/e}}{\sqrt t}
\sum_\alpha a_\alpha d_\alpha(p),
$$

where the scalar coefficient is analytic in $t$ near zero, with value $e^{-1/2}$. At large momentum the exponent is bounded and its derivatives of positive order are bounded. Consequently $U_e$ and $U_e^*$ have bounded derivatives of every finite order and preserve every $H^s_p$, equivalently every polynomial center-weight space. The matrices are ordinary-rotation equivariant, commute with the channel Hamiltonian, and commute with physical color conjugation including its momentum pullback.

After applying $U_e^*$, the total active module is $F_a$. The exact superspin acts on

$$
V_\eta\otimes F_{\mathrm{rel}}\otimes L^2(\mathbb R^9_p).
\tag{17}
$$

The original physical SU(2) color conjugation is the identity. On the relative factor it is fermion parity together with $p\mapsto-p$. Hence, writing

$$
F_+=44\oplus84,\qquad F_-=128,
$$

the exact degree-$\ell$ multiplicity in target $(\kappa,\chi)$ is

$$
\boxed{
N_{e,\kappa,\chi}(\ell)
=\sum_{\eta,\epsilon:\,\epsilon(-1)^\ell=\chi}
n_{e,\eta}\,
\dim\operatorname{Hom}_{\operatorname{Spin}(9)}
\bigl(V_\kappa,V_\eta\otimes F_\epsilon\otimes\mathcal H_\ell\bigr).
}
\tag{18}
$$

This is the degree and sign appropriate to physical moments at $p=0$. In the free-active trivialization the sign is plain $(-1)^\ell$, as in [low-rank superspin channel](low-rank-superspin-channel.md); its angular degrees are different because the intertwiner contains the direction-dependent free Clifford lift. There is no contradiction between the two unweighted representation descriptions. Only (15) has the smoothness needed here to transfer arbitrary spatial weights.

For explicit computation, decompose $V_\eta\otimes F_\epsilon=\bigoplus_\mu b_{\eta,\epsilon,\mu}V_\mu$ and use the finite harmonic multiplicity polynomial from [minimal channel orbit](minimal-channel-orbit.md):

$$
\dim\operatorname{Hom}(V_\kappa,V_\eta\otimes F_\epsilon\otimes\mathcal H_\ell)
=\sum_\mu b_{\eta,\epsilon,\mu}\,m_\ell(\kappa,\mu).
\tag{19}
$$

Only finitely many $\ell$ occur for a fixed finite internal multiplet and fixed $\kappa$. In the high-superspin range relevant here, any contributing $\mu$ obeys $\mu_2\ge\kappa_3$, while tensoring $V_\eta$ with $F$ shifts an orthogonal coordinate by at most two. Thus $\eta_2\ge\kappa_3-2$. Every ordinary constituent of its complete internal multiplet then has second coordinate at least $\kappa_3-4>2$. The entire relevant complete internal eigenspace is therefore contained in the compact-resolvent reducing sum $\Pi_{>2}$ and is finite dimensional. No assumption about unrelated low-type internal eigenspaces is needed.

Since $U_e$ commutes with $|p|^2$, the transformed threshold equation is still exactly (6). Apply (2)–(3) to each degree admitted by (18). If $\ell_0$ is the smallest admitted degree, (2) holds in the exact threshold sector for every $s<\ell_0+5/2$, with a constant for that finite internal eigenspace. If the transformed source is Schwartz, use its actual nonzero multipoles to determine $\ell_*$ and the sharp ceiling in (3). The transformations $U_e$ and $U_e^*$ preserve Schwartz space and every finite weight, so these conclusions transfer back to the original physical center coefficient.

## Failure of a threshold bootstrap from the earlier residual

Here is a fixed counterexample, not just failure of a uniform norm estimate. In dimension nine choose a nonzero degree-$\ell$ spherical harmonic $Y_\ell$, and a smooth radial cutoff $\zeta$ supported in $r<e^{-1}$ and equal to one near zero. In momentum coordinates set

$$
\widehat u(p)
=\zeta(r)\frac{r^{-9/2}}{\log(1/r)}Y_\ell(\omega),
\qquad
\widehat g(p)
=\frac{r^2}{r^2+2c}\widehat u(p),
\qquad c=1+E.
\tag{20}
$$

Equation (6) holds exactly. The $L^2$ radial integral for $\widehat u$ near zero is

$$
C\int_0^\delta\frac{dr}{r\log^2(1/r)}<\infty.
$$

For $|\alpha|\le2$,

$$
|\partial^\alpha\widehat g(p)|
\le C_\alpha\frac{r^{-5/2-|\alpha|}}{\log(1/r)}.
$$

At derivative order two its squared radial integral is the same convergent integral; lower orders are easier. These are the weak derivatives across zero, by cutoff integration by parts. Thus $\widehat g\in H^2$, or $\langle y\rangle^2g\in L^2$.

For $0<\epsilon<1$, restrict the Slobodeckij seminorm of $\widehat u$ to pairs of points in each annulus $2^{-n}<r<2^{1-n}$. After rescaling $p=2^{-n}z$, the normalized profiles

$$
n\,2^{-9n/2}\widehat u(2^{-n}z)
\longrightarrow
\frac{|z|^{-9/2}Y_\ell(z/|z|)}{\log2}
$$

converge smoothly on the fixed annulus to a nonconstant function. Each annulus therefore contributes at least $C_\epsilon2^{2\epsilon n}/n^2$ to the seminorm. Summing diverges. Sobolev nesting excludes every larger positive order too. The Fourier identity

$$
\|\widehat u\|_{H^s_p}=\|\langle y\rangle^su\|_{L^2_y}
$$

proves (1).

The example also fits an exact admitted superspin/color threshold sector: choose a nonzero angular intertwiner in (18), use its smooth-frame angular amplitude in (20), and then apply $U_E$. Its unitary multiplier preserves both the two source weights and the failure of every positive output weight. Thus exact nonlocal superspin projection does not remove the obstruction.

Even the finite normalized-charge orbit does not change this conclusion at the abstract channel level. In the smooth frame choose a fixed active Clifford vector and define the orbit by $f_I(p)=U_E(p)a_I f_0(p)$. Then

$$
S_\alpha(p)f_I(p)-\sqrt E\,f_{\alpha I}(p)
=\bigl(\sqrt{E+|p|^2/2}-\sqrt E\bigr)f_{\alpha I}(p).
\tag{21}
$$

The scalar mismatch vanishes quadratically at zero momentum. With (20), all these finitely many defects have two spatial weights. The construction is an obstruction to inferring moments from the channel residual, normalized-charge compatibility, and angular restriction alone; it is not an actual BFSS eigenfunction or counterexample to a stronger BFSS theorem.

## Smaller exceptional set

Define the admitted internal threshold set intrinsically by

$$
\Sigma^W_{\kappa,\chi}
=\{e\in\Sigma_{>2}:\ \mathbf1_{\{e\}}(A)P\ne0\}.
\tag{22}
$$

The preceding finite-dimensional representation calculation characterizes membership by $N_{e,\kappa,\chi}(\ell)>0$ for at least one $\ell$. Equivalently, one can use the original unweighted free-active channel description: an internal ordinary energy-$e$ type $\mu$ must admit $V_\kappa\subset V_\mu\otimes\mathcal H_\ell$ with the canonical sign $(-1)^\ell=\chi$. This equivalence concerns spectral support only and does not transfer a weighted estimate through the singular trivialization.

The set in (22) is a subset of $\Sigma_{>2}$, hence discrete with no finite accumulation point. If an actual eigenfunction has $E\notin\Sigma^W_{\kappa,\chi}$, its $Q_Ev$ and $Q_Eg$ both vanish. Equation (5) consequently supplies the half-power step for the whole projected coefficient. The existing projection-error, fast-complement, and reconstruction argument then gives

$$
\rho^a\psi\in L^2\quad\Longrightarrow\quad
\rho^{a+1/2}\psi\in L^2
$$

at every finite $a$. Therefore

$$
\boxed{
\kappa_3>6,\quad E>0,\quad
H_3\psi=E\psi,\quad E\notin\Sigma^W_{\kappa,\chi}
\quad\Longrightarrow\quad
\psi\in\mathcal S(\mathbb R^{72};\mathscr F).
}
\tag{23}
$$

All lower open channels remain in this argument and are handled by the original nonzero-shell division. Equation (23) does not exclude eigenvalues at those energies; it establishes regularity of any eigenfunctions there. No strict inclusion $\Sigma^W_{\kappa,\chi}\subsetneq\Sigma_{>2}$ is claimed without actual internal spectral information.

## Actual BFSS moment

The new [threshold complement reconstruction](threshold-complement-reconstruction.md) supplies the previously missing estimate. For the entire finite normalized-charge orbit, a full ambient moment $\rho^a\psi\in L^2$ implies, with one global compactly cut fast extraction,

$$
\begin{aligned}
&r^{a+5/2}g\in L^2,\qquad
r^{a+5/2}(P-1)L\psi\in L^2,\\
&r^{a+3/2}u_\perp\in L^2,
\end{aligned}
\tag{24}
$$

where $g=(1+K)^{-1}(K-E)PL\psi$ and $u_\perp$ is the reconstructed physical fast complement. The first line follows from an actual $L^2$ charge defect with weight $a+5/2$, then the existing gapped regularizer and normalized-charge transfer. The fast-complement estimate uses the localized eigenfunction equation, not a minimizer-only inference. The internal tube boundary has all moments by a separate invariant conic localization argument; its source is retained in that theorem. These are the substantive new inputs beyond (4).

At $a=0$, (U1) proves $r^{1/2}PL\psi\in L^2$ at every energy, including every admitted threshold. The error in (24) has a stronger weight. Recombine $PL\psi$ with that error to obtain the original $L\psi$ before using its slow support. Then reconstruct with $u_\perp$. On the physical tube $\rho\asymp r$, so its full first moment is finite. The regular singleton portion has vanishing scalar extraction and all moments by the same local conic argument; the remaining noncommuting portion has all moments by transverse localization. Thus the full eigenfunction has its first spatial moment.

For higher moments let $\ell_0$ be the smallest degree admitted at this $E$ by (18), if the threshold block is nonzero. On the nonthreshold internal complement the existing shell division gives an output weight $a+1/2$ from (24). On the threshold block use (2), after the smooth recoupling, to obtain the same output whenever

$$
a+\frac12<\ell_0+\frac52.
$$

The other terms in (24) have stronger weights, so the same reconstruction yields

$$
\rho^a\psi\in L^2
\quad\Longrightarrow\quad
\rho^{a+1/2}\psi\in L^2
\qquad\left(a+\frac12<\ell_0+\frac52\right).
\tag{25}
$$

The weighted eigenfunction localization identity and charge Leibniz rule propagate each obtained moment to the finite charge orbit, as in [the polynomial bootstrap](high-superspin-polynomial-moment.md#weighted-eigenfunction-orbit). Thus the hypothesis needed for the next application of (24) is satisfied.

Iterate (25) to the weight $a=\ell_0+2$. The resulting residual has weight $\ell_0+9/2$. For any $s<\ell_0+5/2$, (2) now uses only the smaller source weight $s+2<\ell_0+9/2$. The nonthreshold channel, projection error, and complement still have sufficient weight. Consequently

$$
\boxed{
\rho^s\psi\in L^2\quad(0\le s<\ell_0+5/2),
\qquad
\int\rho^p|\psi|^2<\infty\quad(0\le p<2\ell_0+5).
}
\tag{26}
$$

In particular $\ell_0\ge0$ proves (A) with no angular computation. If the threshold block vanishes, (23) gives Schwartz regularity instead. Equation (26) is a guaranteed range, not an assertion that its endpoint diverges for an actual BFSS state. Endpoint divergence requires a nonzero multipole; further cancellation can improve the range.

The accepted zero-mode theorem in [zero-mode moment](zero-mode-moment.md) also has the unconditional spatial range $p<5$. The number here is the nine-dimensional free degree-zero multipole edge, reached by the new positive-energy source estimate. The proofs are different: at a positive internal threshold the full sixteen physical charges do not annihilate the state.

## Uniform first moment and point spectrum

For the first moment, no exact channel superspin projector is needed. Let $\mathscr H_{\mathrm{hi}}$ be the whole positive spectral reducing sum with $\kappa_3>6$, including both color signs, and fix $E_{\max}<\infty$. An actual eigenvector in this space may contain arbitrarily many superspin labels. Its finite normalized-charge orbit still has ordinary support $\lambda_3>4$, so the unprojected extraction lies in $\Pi_{>2}$ and the regular singleton coefficient vanishes.

Use $f=L\psi$ directly and define

$$
\widetilde g=(1+K)^{-1}(K-E)f
=\bigl[I-(1+E)(1+K)^{-1}\bigr]f.
$$

The [uniform unprojected reconstruction](threshold-complement-reconstruction.md#uniform-high-superspin-sum), with its [lower cutoff extension](threshold-complement-reconstruction.md#lower-cutoff), gives

$$
\|r^{5/2}\widetilde g\|+\|r^{3/2}u_\perp\|
\le C_{E_{\max}}\|\psi\|,
\qquad 0<E\le E_{\max},\quad\psi\in\mathscr H_{\mathrm{hi}}.
$$

Its constants use the label-uniform internal coercivity, fixed conic geometry, and a complementary gap chosen using only $E_{\max}$. The source normalized-charge words have norm $\|\psi\|$, while their unnormalized charge images have norm $\sqrt E\|\psi\|$. No inverse energy factor or label-dependent Haar projection occurs on this route. The unprojected regularizers $(1+K)^{-1}$ and $S_\alpha(1+K)^{-1}$ preserve center weights uniformly using the added constant one.

Apply (U1) directly to $f$, then reconstruct the physical tube and the uniformly controlled exterior pieces. This proves

$$
\boxed{
H_3\psi=E\psi,\quad 0<E\le E_{\max},\quad\psi\in\mathscr H_{\mathrm{hi}}
\quad\Longrightarrow\quad
\|\rho^{1/2}\psi\|
\le C_{E_{\max}}\|\psi\|.
}
\tag{27}
$$

There is no distance-to-threshold constant in (27). Every internal lower open channel and every threshold is included, with uniformity over all the indicated superspin labels and down to zero energy.

The compactness argument of [high-superspin point spectrum](high-superspin-point-spectrum.md#compactness) now applies to the whole family. Equation (27) gives uniform spatial tightness of normalized eigenvectors. On each fixed ambient ball, their distributional equation

$$
\Delta\psi=2(V_4I+V_F-EI)\psi
$$

gives a uniform local $H^2$ bound because the polynomial matrix coefficient is bounded there and $E\le E_{\max}$. Gauge averaging justifies the ambient equation as in the existing regularity proof. Local Rellich compactness together with the uniform tails makes the set of these eigenvectors relatively compact in full $L^2$. An infinite orthonormal family is impossible. Therefore

$$
\boxed{
\sum_{0<E\le E_{\max}}
\dim\ker(H_3|_{\mathscr H_{\mathrm{hi}}}-E)<\infty
\qquad\text{for every finite }E_{\max}>0.
}
\tag{28}
$$

This removes both the internal threshold exception and the fixed-sector restriction from the earlier point-spectrum result. It also excludes accumulation at zero in this whole high-superspin sum. It does not assert compact resolvent or a finite-rank full spectral projection onto $(0,E_{\max}]$; that projection may include continuous spectrum.

## Actual monopole coefficient

The new moment range also identifies the first possible threshold obstruction without assuming a Schwartz residual. Fix one extraction with the finite kernel orders required for all weights $a\le3$ before shrinking the tube; this bounded range needs only finitely many oscillator and parameter orders. Let $u=Q_EPL\psi$ and $g_E=Q_Eg$ for that fixed extraction. Equation (26) at its universal range $a<5/2$, followed by (24), gives

$$
\widehat g_E\in H^{5-\epsilon}(\mathbb R^9;\mathcal E_E^{\mathrm{rel}})
\qquad\text{for every }\epsilon>0.
\tag{29}
$$

Here $\mathcal E_E^{\mathrm{rel}}$ is the finite sum of the relevant complete internal energy-$E$ multiplets identified after (19); the exact superspin projector itself also acts on momentum. In particular $\widehat g_E(0)$ is defined and $g_E\in L^1_y$ with values in that finite internal fiber. It lies in the degree-zero representation allowed by the smooth recoupling; if that degree is absent, this value is zero.

The following cancellation estimate crosses the first division endpoint:

$$
\frac92<s<\frac{11}2,\qquad
h\in H^s(\mathbb R^9;\mathcal V),\quad h(0)=0
\quad\Longrightarrow\quad
\left\|\frac{h}{|p|^2}\right\|_{H^{s-2}}
\le C_s\|h\|_{H^s}.
\tag{30}
$$

One proof begins with Schwartz $h$ with $h(0)=0$. Let $H$ be its Fourier transform and $\Phi(x)=|x|^{-7}$. Since $\int H=0$, the Fourier transform of $h/|p|^2$ is a constant times

$$
\int[\Phi(x-y)-\Phi(x)]H(y)\,dy.
$$

Apply Schur's test to

$$
|x|^{s-2}[\Phi(x-y)-\Phi(x)]|y|^{-s}
$$

with comparison weight $|x|^{-9/2}$. Homogeneity reduces both bounds to finite constants. At $y=0$, and equivalently $x=\infty$, the subtraction gains one order and requires $s<11/2$. At $y=\infty$, and equivalently $x=0$, convergence requires $s>9/2$. The diagonal singularity is locally integrable. This proves the homogeneous norm estimate; the ordinary Rellich inequality supplies the $L^2$ norm. Density preserving the continuous trace $h(0)=0$ proves (30), also for Hilbert-valued functions.

Choose a radial $\zeta\in C_c^\infty$ equal to one near zero. Subtract $\widehat g_E(0)\zeta$ and apply (30) with $s=5-\epsilon$, $0<\epsilon<1/2$. Equation (6) gives

$$
\boxed{
\widehat u(p)
=2(1+E)\widehat g_E(0)\frac{\zeta(p)}{|p|^2}
+\widehat R(p),
\qquad
\widehat R\in H^{3-\epsilon}\quad(\epsilon>0).
}
\tag{31}
$$

This statement can be proved directly in the original finite internal fiber. The smooth recoupling is useful only to determine which coefficient representations are permitted; it equals the identity at zero momentum and leaves the leading coefficient unchanged.

With the unitary Fourier convention and a smooth radial physical cutoff $\eta$ equal to one outside a ball and zero near zero, (31) is equivalently

$$
\boxed{
u(y)=\frac{15(1+E)}{16\pi^4}
\left(\int_{\mathbb R^9}g_E(z)\,dz\right)
\eta(y)|y|^{-7}+R(y),
\qquad
\langle y\rangle^{3-\epsilon}R\in L^2\quad(\epsilon>0).
}
\tag{32}
$$

The Newton kernel of $-\Delta$ in dimension nine is $15|y|^{-7}/(32\pi^4)$. Replacing its momentum cutoff by the physical cutoff in (32) changes it by a Schwartz function. Equations (31)–(32) are weighted $L^2$ expansions, not pointwise asymptotics of the full BFSS wavefunction.

Because the nonzero cutoff monopole fails precisely at weight $5/2$ and the remainder has larger weights, they give the exact first threshold-coefficient crossing criterion

$$
\boxed{
\widehat g_E(0)=0
\quad\Longleftrightarrow\quad
r^{5/2}Q_EPL\psi\in L^2.
}
\tag{33}
$$

This first crossing also has an exact full-eigenfunction consequence. If $\rho^{5/2}\psi\in L^2$, weighted extraction and the gapped projector imply $r^{5/2}Q_EPL\psi\in L^2$, so (33) forces the coefficient to vanish. Conversely, if it vanishes, (31) gives every threshold-coefficient weight below three. Starting from the already proved input weights $a<5/2$, the nonthreshold division, projection error, and fast complement in (24) all have more than those weights, so reconstruction gives $\rho^s\psi\in L^2$ for every $s<3$. Reinsert these improved moments into (24), then apply (30) with source order $a+5/2<11/2$ to obtain every output weight below $7/2$. Thus

$$
\boxed{
\widehat g_E(0)=0
\quad\Longleftrightarrow\quad
\rho^{5/2}\psi\in L^2,
\qquad
\widehat g_E(0)=0
\quad\Longrightarrow\quad
\int\rho^p|\psi|^2<\infty\quad(p<7).
}
\tag{34}
$$

If the coefficient is nonzero, (A) and (34) give the exact full spatial-moment range $0\le p<5$. No argument here forces this coefficient to vanish. Higher threshold moments require successive multipole cancellations or additional dynamical information; arbitrary polynomial moments at every admitted threshold remain unproved. No positive eigenvalue is constructed or excluded by these regularity statements.
