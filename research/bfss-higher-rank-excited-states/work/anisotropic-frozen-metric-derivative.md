# Frozen Floquet metric near a high-index gap

This note constructs an exact positive Floquet metric in the stable part of the frozen anisotropic channel, down to physical detuning $h_n=\kappa_n^{3/4}$ from a high-index gap. The new ingredient is an analytic Fourier estimate for the periodic Lewis multiplier. It retains the exponentially small resonant numerator and locates the reduced denominator's zero inside the actual spectral gap.

The conclusion concerns the frozen metric and its derivatives. It does not extend the actual Hamiltonian flight map to this detuning. In particular, parameter derivatives below contain additional inverse powers of detuning; their cancellation or compensation in an actual radial correction remains a separate step.

The centered period-$\pi$ Hill operator is

$$
L=-\partial_x^2+V(x),\qquad
V(x)=\sum_{m\ne0}v_m e^{2imx},
\qquad
v_m=-\frac{4|m|q^{|m|}}{1-q^{2|m|}},
\qquad q=e^{-\pi},\quad v_0=0.
\tag{1}
$$

Thus $V$ is real and even. Denote the closed $n$th spectral gap by

$$
\Gamma_n=[\lambda_{n,-},\lambda_{n,+}].
$$

Its location $\lambda_{n,\pm}=n^2+O(1)$, openness, and the asymptotic physical scale $\kappa_n\asymp q^n$ are established in [the fixed-order Lamé gap note](anisotropic-lame-gap-asymptotic.md). Only the location and openness enter the construction; the scale asymptotic is used in the final detuning corollary.

## Statement and normalization

Fix a compact interval $0<a_-\le a\le a_+<\infty$ of frozen child amplitudes. Let

$$
\alpha=\frac{\pi}{2K(1/2)},\qquad
\lambda(e,a)=\frac{3e^2}{4a^2\alpha^2}+c_0,
\tag{2}
$$

where $c_0$ is the fixed mean-subtraction constant from the centered Hill normalization. Let $G_n(a)$ be the closed physical gap obtained by the increasing map $e\mapsto\lambda(e,a)$ for positive $e$.

Work on the overlapping spectral windows

$$
\mathcal W_n=\{\lambda\in\mathbb R:|\lambda-n^2|\le 3n/2\}.
\tag{3}
$$

For large $n$, this window contains $\Gamma_n$ and no other gap. If $\lambda(e,a)\in\mathcal W_n\setminus\Gamma_n$, define the clipped physical detuning

$$
h(e,a)=\min\{1,\operatorname{dist}(e,G_n(a))\}.
\tag{4}
$$

The exact metric will be expressed first in the instantaneous centered-frequency state

$$
\Omega(e,a)=2a\alpha\sqrt{\lambda(e,a)},\qquad
X_\Omega=
\begin{pmatrix}\sqrt\Omega\,u\\ \dot u/\sqrt\Omega\end{pmatrix}.
\tag{5}
$$

For every fixed $\beta<\pi$, every fixed phase derivative order $j$, and every fixed pair of nonnegative integers $r_e,r_a$, write $r=r_e+r_a$. There are constants and polynomials in $n$, independent of the point in the indicated domain, such that the constructed metric satisfies

$$
\boxed{
\left\|
\partial_\theta^j\partial_e^{r_e}\partial_a^{r_a}
(G-I)
\right\|
\le
C_{j,r_e,r_a,\beta}n^{-2}
+P_{j,r_e,r_a,\beta}(n)
\frac{e^{-\beta n}}{h^{r+1}}.
}
\tag{6}
$$

Here $x=\alpha\theta$, and $G$ is periodic in $\theta$ with the period of the squared frozen child. The metric is symmetric, positive definite, and normalized by $\det G=1$. These assertions hold whenever $n$ is sufficiently large and the zeroth-order bound on the right is sufficiently small; in particular they hold uniformly on

$$
h(e,a)\ge\kappa_n(a)^{3/4}
\tag{7}
$$

if $3\pi/4<\beta<\pi$. All derivatives in (6) are derivatives of the exact smooth metric at the point under consideration; the domain boundary in (7) is not differentiated.

The same estimate holds in the instantaneous state with frequency $\sqrt3e$. A fixed reference-frequency normalization instead has a phase-independent zeroth-order mismatch. In a fixed physical window about that reference frequency, this mismatch is $O(n^{-1})$. Pure phase derivatives of positive order retain the $O(n^{-2})$ regular part. The precise coordinate conversion is given below.

## Lewis equation in the even Fourier sector

For the normalized equation

$$
u_{xx}+(\lambda-V(x))u=0,
\tag{8}
$$

a real function $f$ gives the quadratic expression

$$
\mathcal I_f=
f u_x^2-f_xu u_x+
\left[(\lambda-V)f+\frac12f_{xx}\right]u^2.
\tag{9}
$$

Direct differentiation shows

$$
\frac{d\mathcal I_f}{dx}
=\frac12
\left[f_{xxx}+4(\lambda-V)f_x-2V_xf\right]u^2.
$$

Hence it is invariant for every solution precisely when $f$ solves the Lewis equation

$$
f_{xxx}+4(\lambda-V)f_x-2V_xf=0.
\tag{10}
$$

Seek a real, even, $\pi$-periodic solution with mean one:

$$
f(x)=1+\sum_{m\ge1}f_m(e^{2imx}+e^{-2imx}).
\tag{11}
$$

For $m\ne0$, the Fourier equation is

$$
2m(\lambda-m^2)f_m
=\sum_{k\in\mathbb Z}(m+k)v_{m-k}f_k.
\tag{12}
$$

Here $f_0=1$ and $f_{-m}=f_m$. The $m=0$ equation is automatically satisfied: its right side $\sum_k k v_{-k}f_k$ cancels between $k$ and $-k$. Thus the mean normalization adds no omitted equation.

For $m\ge1$, (12) becomes

$$
(\lambda-m^2)f_m
=a_m+\sum_{k\ge1}K_{mk}f_k,
\qquad a_m=\frac12v_m,
\tag{13}
$$

where

$$
K_{mk}
=\frac{m+k}{2m}v_{m-k}
+\frac{m-k}{2m}v_{m+k}.
\tag{14}
$$

In particular, $K_{nn}=v_0=0$. The cancellation in the reflected term at $m=k=n$ is exact.

## Weighted operator estimate

For $0\le\eta<\pi$ and an integer $J\ge0$, use the sequence norm

$$
\|z\|_{\eta,J}
=\sum_{m\ge1}e^{\eta m}(1+m)^J|z_m|.
\tag{15}
$$

The Fourier coefficients satisfy, for every fixed nonnegative integer $s$,

$$
\sum_{\ell\in\mathbb Z}
(1+|\ell|)^s e^{\eta|\ell|}|v_\ell|<\infty
\qquad(\eta<\pi).
\tag{16}
$$

The matrix $K$ is bounded on every space (15), with norm independent of $n$ and $\lambda$. To see this, estimate the weighted column sum. In the first term of (14),

$$
\frac{m+k}{2m}\le 1+\frac{|m-k|}{2},
\qquad
\frac{(1+m)^J}{(1+k)^J}\le(1+|m-k|)^J,
\qquad
e^{\eta(m-k)}\le e^{\eta|m-k|}.
$$

The resulting column sum is bounded by a constant times the sum in (16) with $s=J+1$. For the second term, use

$$
\frac{|m-k|}{2m}\le \frac{m+k}{2m}\le 1+\frac{m+k}{2},
\qquad
\frac{(1+m)^J}{(1+k)^J}\le(1+m+k)^J,
\qquad
e^{\eta(m-k)}\le e^{\eta(m+k)}.
$$

Summation over $\ell=m+k$ gives another bound of the form (16). Thus

$$
\|K\|_{\eta,J\to\eta,J}\le C_{\eta,J}.
\tag{17}
$$

All projections used below have norm at most one in these spaces.

## Elimination of the nonresonant mode

Fix $n$ and write $P$ for the coordinate projection onto $m=n$, $Q=I-P$. On the window (3), for sufficiently large $n$,

$$
\min_{m\ge1,\ m\ne n}|\lambda-m^2|\ge c n.
\tag{18}
$$

Define the diagonal operator $D_Q(\lambda)$ by entries $\lambda-m^2$ on $Q$. Equation (17), (18), and a Neumann series give

$$
R_n(\lambda):=(D_Q(\lambda)-K_{QQ})^{-1},
\qquad
\|R_n(\lambda)\|_{\eta,J\to\eta,J}\le C_{\eta,J}/n.
\tag{19}
$$

The same series defines the operator consistently in all the weighted spaces, and it is analytic in a complex neighborhood of every real parameter in (3). Since $D_Q'(\lambda)=I$,

$$
\partial_\lambda^r R_n
=(-1)^r r!R_n^{r+1}.
\tag{20}
$$

There is a stronger estimate when a fixed amount of analyticity is spent. If $0\le\eta<\eta'<\pi$, then

$$
\|D_Q^{-1}\|_{\eta',J\to\eta,J}\le C_{\eta,\eta',J}/n^2.
\tag{21}
$$

Indeed, for $m\le n/2$ the denominator is bounded below by $c n^2$. For $m>n/2$, (18) and the weight quotient give the bound $C n^{-1}e^{-(\eta'-\eta)n/2}$, which is at most $C_{\eta,\eta'}n^{-2}$. From

$$
R_n=(I-D_Q^{-1}K_{QQ})^{-1}D_Q^{-1},
$$

and the bounded inverse on the target space in (19), one obtains

$$
\boxed{\|R_n\|_{\eta',J\to\eta,J}\le C_{\eta,\eta',J}/n^2.}
\tag{22}
$$

This gain is essential for parameter derivatives of the nonresonant part. For any fixed derivative order, divide a fixed analytic margin into finitely many positive pieces and apply (22) successively to powers of $R_n$.

Set

$$
\begin{aligned}
w_n&=R_n a_Q,\\
\phi_n&=e_n+R_nK_{Qn},\\
d_n(\lambda)&=\lambda-n^2-K_{nQ}R_nK_{Qn},\\
b_n(\lambda)&=a_n+K_{nQ}R_na_Q.
\end{aligned}
\tag{23}
$$

Here $e_n$ denotes the sequence with its $n$th coordinate equal to one, not a physical gap center; $w_n$ has zero $n$th coordinate, and the complement term in $\phi_n$ also has zero $n$th coordinate. For clarity, $b_n$ in (23) is a Schur forcing numerator and is unrelated to the rotation coefficient of the physical Floquet logarithm.

The Fourier coefficients solving (13), whenever $d_n\ne0$, are exactly

$$
\boxed{(f_m)_{m\ge1}=w_n+\frac{b_n}{d_n}\phi_n.}
\tag{24}
$$

The following estimates hold for every fixed finite set of derivative orders.

First, by (20), (22), and the analyticity of $a$,

$$
\boxed{\|\partial_\lambda^r w_n\|_{\eta,J}
\le C_{\eta,J,r}n^{-2r-2}.}
\tag{25}
$$

To justify every factor in this estimate, choose $\eta<\eta_1<\cdots<\eta_{r+1}<\pi$. The identity $\partial_\lambda^r w_n=(-1)^r r!R_n^{r+1}a_Q$ is estimated by applying (22) from $\eta_{j+1}$ to $\eta_j$ at each occurrence of $R_n$.

Second, for every fixed $\beta<\pi$,

$$
|\partial_\lambda^r b_n(\lambda)|
\le C_{\beta,r}e^{-\beta n}.
\tag{26}
$$

For $r=0$, the direct term $a_n=O(n e^{-\pi n})$ obeys this bound. The other term is the $n$th coordinate of $K w_n$, so (17), (25) in the $\beta$-weighted norm give the factor $e^{-\beta n}$. For $r>0$, only $w_n$ is differentiated, and the same argument applies. Fixed additional powers of $n$ can be retained if desired; they do not affect the exponential margin.

Third, use the unweighted polynomial norm to obtain

$$
\|\phi_n\|_{0,J}\le C_J(1+n)^J,\qquad
\|\partial_\lambda^r\phi_n\|_{0,J}
\le C_{J,r}(1+n)^{J-r-1}\quad(r\ge1).
\tag{27}
$$

These follow from $\|K_{Qn}\|_{0,J}\le C_J(1+n)^J$ and (19)--(20). In particular, any fixed number of phase or parameter derivatives of the resonant profile has at most polynomial growth.

Finally, using (19) in the unweighted norm for the row and column in (23),

$$
d_n(\lambda)=\lambda-n^2+O(n^{-1}),\qquad
d_n'(\lambda)=1+O(n^{-2}),
\tag{28}
$$

uniformly on (3), with higher fixed derivatives bounded by powers of $n$. For example, $d_n^{(r)}=O(n^{-r-1})$ for $r\ge2$. Hence $d_n$ has exactly one real zero in this window, denoted $\lambda_n^*$, and

$$
\lambda_n^*=n^2+O(n^{-1}).
\tag{29}
$$

Existence follows by evaluating (28) on both sides of $n^2$ at distance $C/n$; uniqueness follows from $d_n'>0$.

## Location of the reduced zero

At $\lambda=\lambda_n^*$, the sequence $\phi_n$ solves the homogeneous version of (13), with constant Fourier coefficient zero. Thus

$$
f_*(x)=\sum_{m\ge1}(\phi_n)_m(e^{2imx}+e^{-2imx})
\tag{30}
$$

is a nonzero, real, even, analytic, periodic solution of (10), with mean zero. Nonzero follows from its $n$th coefficient, which equals one. The constant-mode Lewis equation again vanishes by evenness.

Suppose $\lambda_n^*$ were in an open stable band. The real period monodromy of (8) would then be elliptic, with trace strictly between $-2$ and $2$. It is real-conjugate to a rotation through an angle different from $0$ modulo $\pi$. The real symmetric matrices invariant under such a rotation form the one-dimensional space of scalar matrices. Consequently every nonzero real symmetric quadratic form invariant under that elliptic monodromy is definite.

The Lewis expression (9) built from $f_*$ is a periodic invariant quadratic form. Its matrix cannot vanish identically, because its lower diagonal entry is $f_*$. Its matrix at one point is nonzero and invariant under the period monodromy; therefore it is definite. Transfer by the real fundamental matrix preserves definiteness at every point. It follows that its lower diagonal entry $f_*(x)$ has one strict sign for all $x$, contradicting its zero mean.

Thus $\lambda_n^*$ is outside every open stable band. By (29) and the high-energy spectral ordering, the only remaining possibility in this window is

$$
\boxed{\lambda_n^*\in\Gamma_n.}
\tag{31}
$$

This closed-gap inclusion is sufficient for all estimates below. In the present open-gap setting it can be strengthened to strict inclusion. At either edge the real monodromy is a nontrivial parabolic matrix: a scalar monodromy would give a double periodic or antiperiodic eigenvalue and a closed gap. In a real Jordan basis, its nonzero invariant symmetric quadratic forms are rank one and semidefinite. Their transfer preserves semidefiniteness, so the resulting lower diagonal entry has one weak sign. A nonzero analytic function with that property cannot have mean zero. Therefore $\lambda_n^*$ cannot equal an edge here.

The argument identifies the zero using the actual frozen spectrum. It does not replace a gap center by a finite-order expansion. From (28), (31), for any real $\lambda\in\mathcal W_n\setminus\Gamma_n$,

$$
\boxed{|d_n(\lambda)|
\ge c|\lambda-\lambda_n^*|
\ge c\,\operatorname{dist}(\lambda,\Gamma_n).}
\tag{32}
$$

Since $\partial_e\lambda\asymp n$ uniformly on (3) for $a\in[a_-,a_+]$, (32) gives

$$
|d_n(\lambda(e,a))|\ge c n\,h(e,a).
\tag{33}
$$

This is the required denominator estimate at exponentially small physical detuning.

## Mixed derivative bound for the multiplier

Write

$$
f(x;e,a)=1+f_{\mathrm{reg}}(x;e,a)
+z_n(e,a)f_{\mathrm{res}}(x;e,a),
\qquad z_n=\frac{b_n}{d_n},
\tag{34}
$$

where $f_{\mathrm{reg}}$ and $f_{\mathrm{res}}$ are the even Fourier functions associated to $w_n$ and $\phi_n$. Phase differentiation of order $j$ is bounded by a sequence norm with polynomial exponent at least $j$.

For the regular part, (25) compensates the parameter scaling in (2). On the compact amplitude interval and the spectral window,

$$
\partial_e\lambda=O(n),\qquad
\partial_a\lambda=O(n^2),
\tag{35}
$$

and every fixed higher physical parameter derivative of $\lambda$ is at most $C_r n^2$. In a chain-rule term containing $\ell$ derivatives with respect to $\lambda$, the product of derivatives of $\lambda$ is at most $C_r n^{2\ell}$. Equation (25) therefore gives, for every fixed $j,r_e,r_a$,

$$
\left\|
\partial_x^j\partial_e^{r_e}\partial_a^{r_a}
f_{\mathrm{reg}}
\right\|_\infty
\le C_{j,r_e,r_a}n^{-2}.
\tag{36}
$$

The forcing estimate (26), the polynomial profile estimate (27), and the denominator estimate (33) give

$$
\boxed{
\left\|
\partial_x^j\partial_e^{r_e}\partial_a^{r_a}
(z_n f_{\mathrm{res}})
\right\|_\infty
\le
P_{j,r_e,r_a,\beta}(n)
\frac{e^{-\beta n}}{h^{r+1}}.
}
\tag{37}
$$

Here $0<h\le1$. To verify the denominator power, differentiate $b_n/d_n$ finitely many times. A term with $s$ derivatives falling on the reciprocal has at most $s+1$ factors of $d_n^{-1}$, multiplied by derivatives of $d_n$ and $b_n$. All derivatives of these factors, after the physical chain rule, have polynomial bounds in $n$; derivatives of $b_n$ retain $e^{-\beta n}$. Since $s\le r$, (33) and $h\le1$ bound every term by the right side of (37). Differentiating the profile adds only another polynomial in $n$.

Equations (36)--(37) prove the basic multiplier estimate

$$
\left\|
\partial_x^j\partial_e^{r_e}\partial_a^{r_a}(f-1)
\right\|_\infty
\le C_{j,r_e,r_a}n^{-2}
+P_{j,r_e,r_a,\beta}(n)\frac{e^{-\beta n}}{h^{r+1}}.
\tag{38}
$$

In particular, phase derivatives alone cost powers of the high Fourier index but no additional inverse detuning. Each physical parameter derivative can cost one more factor $h^{-1}$. The latter loss is retained in the statement.

## Exact positive metric

Set $k=\sqrt\lambda$ and use the normalized state

$$
Y=\begin{pmatrix}\sqrt{k}\,u\\u_x/\sqrt{k}\end{pmatrix}.
$$

Dividing (9) by $k$ gives the exact invariant $Y^TG_0Y$, where

$$
\boxed{
G_0=
\begin{pmatrix}
f-\dfrac{Vf}{\lambda}+\dfrac{f_{xx}}{2\lambda}
&
-\dfrac{f_x}{2\sqrt\lambda}\\[6pt]
-\dfrac{f_x}{2\sqrt\lambda}&f
\end{pmatrix}.
}
\tag{39}
$$

This sign and normalization follow directly from (9); the cross term in the quadratic expression is $-f_xu u_x$. In particular, $G_0=I$ for $V=0,f=1$.

With

$$
\mathsf A(x,\lambda)=
\begin{pmatrix}0&k\\-(\lambda-V)/k&0\end{pmatrix},
$$

the invariant identity is equivalent to

$$
\partial_xG_0+\mathsf A^TG_0+G_0\mathsf A=0.
\tag{40}
$$

Since $\operatorname{tr}\mathsf A=0$, the determinant of $G_0$ is independent of $x$. Explicitly,

$$
\det G_0
=\frac{(\lambda-V)f^2+\frac12f f_{xx}-\frac14f_x^2}{\lambda},
\qquad
\partial_x\det G_0=0
\tag{41}
$$

by the Lewis equation.

For any fixed finite set of derivative orders, apply (38) up to two additional phase derivatives in (39). The factors $\lambda^{-1}$ and $\lambda^{-1/2}$, their physical parameter derivatives, and the fixed smooth function $V$ have polynomial bounds; their nonresonant contributions are $O(n^{-2})$. Consequently

$$
\left\|
\partial_x^j\partial_e^{r_e}\partial_a^{r_a}(G_0-I)
\right\|
\le C_{j,r_e,r_a}n^{-2}
+P_{j,r_e,r_a,\beta}(n)\frac{e^{-\beta n}}{h^{r+1}}.
\tag{42}
$$

Suppose the zeroth-order right side tends to zero. Then $G_0$ is positive definite for large $n$, and its constant determinant is bounded away from zero. Define

$$
G=(\det G_0)^{-1/2}G_0.
\tag{43}
$$

This is a positive definite, determinant-one, exact periodic invariant metric.

For clarity, normalization does not introduce an uncontrolled extra inverse detuning. Evaluate the phase-independent determinant at one fixed phase. Its physical parameter derivatives obey bounds of the form (42). In any finite chain-rule term for $(\det G_0)^{-1/2}$, a product of $s$ resonant terms contributes at most

$$
P(n)\frac{e^{-s\beta n}}{h^{r+s}}
=P(n)\frac{e^{-\beta n}}{h^{r+1}}
\left(\frac{e^{-\beta n}}h\right)^{s-1}.
$$

When the zeroth-order metric perturbation is small, $e^{-\beta n}/h\le1$ after increasing the index threshold. Such products are bounded by the single-resonant-term form in (42). Products containing only regular terms remain $O(n^{-2})$. Because the normalizing factor is independent of phase, phase differentiation causes no new denominator. This proves (6), first with $x$ in place of $\theta$ and then with $\partial_\theta=\alpha\partial_x$.

## Physical coordinate conversion

For the frozen child, $\theta=2at$ and $x=\alpha\theta=2a\alpha t$. The physical transverse equation is

$$
\ddot u+
\left[3e^2+2a^2\operatorname{cn}^2(\theta\mid1/2)\right]u=0.
\tag{44}
$$

The centered normalization (2) gives

$$
3e^2+2a^2\operatorname{cn}^2(\theta\mid1/2)
=(2a\alpha)^2(\lambda-V(x)).
$$

Since $\Omega=2a\alpha k$, the physical state in (5) is

$$
X_\Omega=\sqrt{2a\alpha}\,Y.
$$

The factor is constant along a frozen orbit. Therefore the same matrix $G$ gives an exact invariant quadratic form in $X_\Omega$, up to an irrelevant constant factor in its value. In particular, its physical invariance equation is

$$
2a\,\partial_\theta G+
\mathsf A_\Omega^TG+G\mathsf A_\Omega=0,
\qquad
\mathsf A_\Omega=
\begin{pmatrix}
0&\Omega\\
-\bigl(3e^2+2a^2\operatorname{cn}^2\theta\bigr)/\Omega&0
\end{pmatrix}.
\tag{45}
$$

On the high-index window,

$$
\frac{\Omega}{\sqrt3e}
=\left(1+\frac{4a^2\alpha^2c_0}{3e^2}\right)^{1/2}
=1+O(n^{-2}),
\tag{46}
$$

with the same $O(n^{-2})$ bound for any fixed collection of physical parameter derivatives of the correction. The states with frequencies $\Omega$ and $\sqrt3e$ differ by a phase-independent symplectic diagonal matrix $D=I+O(n^{-2})$. Their metric matrices are related by $G_{\sqrt3e}=D^{-T}GD^{-1}$. This preserves determinant one, positivity, exact frozen invariance, and the bounds (6).

If instead a reference frequency $\omega_n$ is held fixed in phase, the analogous conversion matrix is phase-independent but is generally only $I+O(n^{-1})$ when $\sqrt3e-\omega_n=O(1)$. Hence $G_{\omega_n}-I$ can have a phase-independent $O(n^{-1})$ term. For $j\ge1$, differentiation removes that term, and the phase derivative estimate with regular part $O(n^{-2})$ remains valid under this bounded conjugation. Mixed derivatives of the phase-independent coordinate factor must be kept explicitly when a reference-frequency convention is used; the full mixed estimate (6) is asserted in the instantaneous conventions above.

On overlapping windows the constructed positive determinant-one metric agrees. Indeed, in an open stable band the periodic invariant quadratic forms are one-dimensional, and positivity and determinant one fix their scale and sign. Thus the construction can be patched across the stable band between consecutive high-index gaps without introducing a choice of phase at the overlap. This statement concerns the frozen matrix field only.

## Exponentially close detuning

The fixed-order gap asymptotic and the accepted local physical normalization give, uniformly for $a$ in the fixed compact interval,

$$
\kappa_n(a)=
\frac{4a\alpha}{\pi}\sin(\pi\nu)\,q^n[1+O(n^{-1})],
\qquad
\nu=\frac{\sqrt5-1}{2}.
\tag{47}
$$

Fix $p=3/4$ and take

$$
h_n(a)=\kappa_n(a)^p\asymp e^{-p\pi n}.
\tag{48}
$$

Choose any

$$
p\pi<\beta<\pi.
\tag{49}
$$

On the stable region with $h\ge h_n$, the phase-only bound (6) becomes

$$
\boxed{
\|\partial_\theta^j(G-I)\|
\le C_jn^{-2}
+P_{j,\beta}(n)e^{-(\beta-p\pi)n}
=O(n^{-2})
}
\tag{50}
$$

for every fixed $j$, in an instantaneous frequency normalization. The exponential term in (50) is retained explicitly because it records the mechanism and the available analytic margin. For example, $\beta=7\pi/8$ gives the exponential factor $e^{-\pi n/8}$ before its polynomial prefactor.

For physical parameter derivative order $r$, the corresponding statement is

$$
\boxed{
\left\|\partial_\theta^j
\partial_e^{r_e}\partial_a^{r_a}(G-I)\right\|
\le C_{j,r_e,r_a}n^{-2}
+P_{j,r_e,r_a,\beta}(n)
e^{-[\beta-(r+1)p\pi]n}.
}
\tag{51}
$$

When $\beta-(r+1)p\pi$ is negative, the second bound grows with $n$. No smallness is claimed for that parameter derivative alone. In an actual slow trajectory it may be multiplied by small speeds or amplitudes, but that requires the actual equations and any proposed radial correction to be analyzed together.

The established frozen conclusion is therefore: arbitrarily many fixed phase derivatives are small down to $h_n=\kappa_n^{3/4}$, while mixed parameter derivatives have the explicit cost $h_n^{-(r+1)}$. Proving the actual bulk $C^1$ flight estimate at this moving detuning remains outside this note.

No previous spectral certificate or numerical computation was rerun.
