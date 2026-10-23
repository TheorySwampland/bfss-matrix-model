# Casimir positive source edge

The positive intermediate-Casimir pressure has the correct right derivative at zero, with a quantitative limiting-pressure remainder:

\[
\boxed{
0\le h^+(a)-\frac{16}{15}a\le Ca^{3/2},
\qquad
0\le(h^+)'(a)-\frac{16}{15}\le C\sqrt a
}
\tag{1}
\]

for all sufficiently small \(a>0\). In particular, \((h^+)'(0+)=16/15\).

There is also a modulus \(\omega(a)\downarrow0\) as \(a\downarrow0\) such that the actual finite-rank pressures satisfy

\[
\boxed{
0\le
p_N(a)-\frac{16}{15}(1-N^{-2})a
\le a\,\omega(a),
\qquad N\ge2,
}
\tag{2}
\]

where \(p_N(a)=N^{-2}\log\langle e^{aC_+/N}\rangle_s\). Thus the right-edge remainder is uniform in rank. The explicit \(a^{3/2}\) bound in (1) is a statement about the limiting pressure; no uniform finite-rank power rate is asserted.

The [entry](../ENTRY.md) was read in full. The proof uses the actual cylinder variational limit from [positive Casimir tilt](casimir-positive-tilt.md), the support and signed-energy result in [positive source uniqueness](casimir-positive-source-uniqueness.md), and the bounded one-cut density established in [free log-gas expansion](free-log-gas-expansion.md#equilibrium-and-soft-edge). It constructs and compares an explicit trial measure; it does not assume a regular boundary or a density formula for the actual two-dimensional maximizer. These deductions await independent review.

## Input and trial measure

Retain

\[
F_a(\nu)=E(\nu)-a^{-1}\nu(x^2),\qquad
E(\nu)=\frac12\iint L(w-w')\,d\nu(w)d\nu(w'),
\]

\[
L(x+i\theta)=
\log[2(\cosh x-\cos\theta)]
+8\log[2(\cosh x+\cos\theta)],
\qquad S(a)=\sup_\nu F_a(\nu).
\tag{3}
\]

The relation to the physical pressure is

\[
h^+(a)=-\frac a{12}-S_0+S(a),
\qquad S_0=s_{\mathrm F}.
\tag{4}
\]

The centered zero-source equilibrium has density

\[
d\mu_*(\theta)=\rho(\theta)\,d\theta,\qquad
\operatorname{supp}\rho=[-\beta,\beta],
\qquad 0<\beta\le\frac54.
\tag{5}
\]

The density is a strictly positive analytic factor times \(\sqrt{\beta^2-\theta^2}\) on the support. Extended by zero, \(\rho\) is bounded and \(1/2\)-Hölder continuous, while \(\rho^2\) is Lipschitz. Put

\[
M=\|\rho\|_\infty,\qquad
f(\theta)=\pi^2\rho(\theta)^2,\qquad
K=\frac{\pi^2}{3}\int\rho(\theta)^3\,d\theta.
\tag{6}
\]

The zero-source potential

\[
U_0(\theta)=\int L(i(\theta-\eta))\rho(\eta)\,d\eta
\]

satisfies \(U_0\le2S_0\) everywhere, with equality exactly on \([-\beta,\beta]\).

Define the probability measure

\[
\boxed{
d\widehat\nu_a(x,\theta)
=\frac1{2\pi a}
\mathbf1_{\{|x|\le\pi a\rho(\theta)\}}\,dx\,d\theta.
}
\tag{7}
\]

Its angular marginal is exactly \(\mu_*\), and

\[
\widehat\nu_a(x^2)=a^2K.
\tag{8}
\]

It is symmetric under \(x\mapsto-x\) and \(\theta\mapsto-\theta\). Consequently its Cayley coordinate \(t=\tan((\theta-ix)/2)\) satisfies \(\operatorname{Re}\int t\,d\widehat\nu_a=0\), the same rotation gauge used for the actual maximizing measure.

Fix an angular interval \(I=[-b,b]\) with \(5/4<b<\pi/2\). The support theorem gives, for all sufficiently small \(a\), an angularly rotated maximizer \(\nu_a\) whose support is in \(I\), and whose transformed support lies in the fixed ellipse from the uniqueness note. The trial measure has that property as well. All potential estimates below that use an antipodal gap concern \(\theta\in I\); their real-coordinate bound is unrestricted.

## Uniform local potential

Let \(\widehat U_a=L*\widehat\nu_a\). Uniformly for \(|t|\le d<\pi\), \(t\ne0\), and sufficiently small real \(b_1\),

\[
L(b_1+it)-L(it)
=\log\left(1+\frac{b_1^2}{t^2}\right)+O(b_1^2).
\tag{9}
\]

For the first logarithm, write
\(2(1-\cos t)=t^2A(t)\) and \(2(\cosh b_1-1)=b_1^2B(b_1)\).
Here \(A>0\), \(A(t)=1+O(t^2)\), and \(B(b_1)=1+O(b_1^2)\). The difference from the logarithm in (9) is

\[
\log\left[
1+\frac{b_1^2(B(b_1)-A(t))}
{A(t)(t^2+b_1^2)}
\right]=O(b_1^2).
\]

The second logarithm in (3) changes by \(O(b_1^2)\), because \(1+\cos t\) is bounded below on this interval. The removable difference at \(t=0\) is understood by a limit.

Conditionally on \(\eta\), the trial coordinate is \(x'=a\pi\rho(\eta)Z\), where \(Z\) is uniform on \([-1,1]\). For \(|y|\le Y\), (9) and the change of variable \(\eta=\theta+as\) give

\[
\begin{aligned}
\widehat U_a(ay,\theta)-U_0(\theta)
={}&a\int_{\mathbb R}
F(\rho(\theta+as);s,y)\,ds+O(a^2),\\
F(r;s,y)
={}&r\,\mathbb E_Z
\log\left(1+\frac{(y-\pi rZ)^2}{s^2}\right).
\end{aligned}
\tag{10}
\]

For \(0\le r\le M\), \(|y|\le Y\), differentiation gives

\[
|\partial_rF(r;s,y)|
\le
\begin{cases}
C/|s|,&0<|s|\le1,\\
C/s^2,&|s|\ge1.
\end{cases}
\tag{11}
\]

For example, the derivative of the inner logarithm is bounded by \(C/|s|\) near zero and \(C/s^2\) at infinity; the undifferentiated logarithm has the same integrable bounds after multiplication by \(|s|^{1/2}\). The Hölder estimate
\(|\rho(\theta+as)-\rho(\theta)|\le C\sqrt{a|s|}\) therefore makes the error from replacing \(\rho(\theta+as)\) by \(\rho(\theta)\) in (10) at most \(Ca^{3/2}\), uniformly in \(\theta\in I\) and \(|y|\le Y\). This includes the support endpoints, where \(\rho(\theta)=0\).

Finally,
\(\int_{\mathbb R}\log(1+c^2/s^2)\,ds=2\pi|c|\).
If \(Y_\theta\) is uniform on \([-\pi\rho(\theta),\pi\rho(\theta)]\), with the point mass at zero understood when \(\rho(\theta)=0\), then

\[
\boxed{
\widehat U_a(ay,\theta)
=U_0(\theta)
+2\pi a\rho(\theta)\,\mathbb E|y-Y_\theta|
+O(a^{3/2}).
}
\tag{12}
\]

The error is uniform on every fixed bounded \(y\)-interval and on \(I\).

## Trial contact bound

The real derivative of the cylinder kernel has a useful exact integral. For \(b_1\ne0\),

\[
\partial_xL(b_1+it)
=\frac{\sinh b_1}{\cosh b_1-\cos t}
+8\frac{\sinh b_1}{\cosh b_1+\cos t},
\qquad
\int_{-\pi}^{\pi}|\partial_xL(b_1+it)|\,dt=18\pi.
\tag{13}
\]

Both terms have the sign of \(b_1\), and the standard Poisson-kernel integral gives the last equality. Since the trial density is at most \((2\pi a)^{-1}\) and is supported in \(|x'|\le\pi aM\), Tonelli's theorem yields

\[
\|\partial_x\widehat U_a\|_\infty\le18\pi M=:B.
\tag{14}
\]

This is a uniform Lipschitz bound, including across the trial support.

Put \(\widehat\Phi_a=\widehat U_a-x^2/a\). For \(|x|\ge Ba\), (14) gives
\(\widehat\Phi_a(x,\theta)\le\widehat U_a(0,\theta)\).
For \(|x|\le Ba\), use (12). Writing \(r=\pi\rho(\theta)\), the elementary uniform-interval formula gives

\[
2r\,\mathbb E|y-Y_\theta|-y^2
=
\begin{cases}
r^2,&|y|\le r,\\
r^2-(|y|-r)^2,&|y|\ge r.
\end{cases}
\tag{15}
\]

Together these facts prove the uniform upper bound

\[
\boxed{
\widehat\Phi_a(x,\theta)
\le U_0(\theta)+af(\theta)+Ca^{3/2},
\qquad x\in\mathbb R,\quad \theta\in I.
}
\tag{16}
\]

On the trial support, equality holds up to an error bounded in absolute value by \(Ca^{3/2}\). In particular,

\[
\int\widehat\Phi_a\,d\widehat\nu_a
=2S_0+3aK+O(a^{3/2}).
\]

Since
\(F_a(\widehat\nu_a)=\frac12\int\widehat\Phi_a\,d\widehat\nu_a
-\frac1{2a}\widehat\nu_a(x^2)\), equation (8) gives

\[
\boxed{
F_a(\widehat\nu_a)=S_0+aK+O(a^{3/2}).
}
\tag{17}
\]

## Comparison with the actual maximizer

Let \(\sigma=\nu_a-\widehat\nu_a\), with both measures in the common Cayley gauge and ellipse. Write
\(D(\sigma)=-2\iint\log|t-s|\,d\sigma(t)d\sigma(s)\).
The exact signed-energy bound already proved is

\[
Q_L(\sigma)\le-\gamma D(\sigma),
\qquad \gamma=\frac{139}{200}.
\tag{18}
\]

The function \(f(\theta)=\pi^2\rho(\theta)^2\) is Lipschitz. In the Cayley coordinate, \(\theta=2\operatorname{Re}\arctan t\) is smooth on a neighborhood of the fixed ellipse. Thus \(f(\theta(t))\) has a compactly supported Lipschitz extension \(f_{\rm ext}\) to the plane with finite Dirichlet integral independent of \(a\). The same Dirichlet duality used in (18) gives

\[
\left|\int f(\theta)\,d\sigma\right|
\le C\sqrt{D(\sigma)}.
\tag{19}
\]

Expanding the quadratic energy around the trial measure,

\[
F_a(\nu_a)-F_a(\widehat\nu_a)
=\int\widehat\Phi_a\,d\sigma+\frac12Q_L(\sigma).
\]

Use (16), its trial-support equality, and
\(\int U_0\,d\nu_a\le2S_0=\int U_0\,d\widehat\nu_a\).
Equations (18)–(19) then give

\[
\begin{aligned}
0
&\le S(a)-F_a(\widehat\nu_a)\\
&\le Ca\sqrt{D(\sigma)}
-\frac\gamma2D(\sigma)+Ca^{3/2}\\
&\le C'a^2+Ca^{3/2}.
\end{aligned}
\tag{20}
\]

The last step optimizes a quadratic in \(\sqrt{D(\sigma)}\). Combining (17) and (20) proves

\[
\boxed{S(a)=S_0+Ka+O(a^{3/2}).}
\tag{21}
\]

The comparison retains the actual maximizing measure throughout. No assertion about the shape or density of its droplet is needed.

## Evaluation of the cubic density integral

Define

\[
T(\theta)=\int\tan\frac{\theta-\eta}{2}\rho(\eta)\,d\eta,
\qquad
H(\theta)=\operatorname{PV}\int
\cot\frac{\theta-\eta}{2}\rho(\eta)\,d\eta.
\tag{22}
\]

Differentiating the zero-source contact equality on the interior of the support gives

\[
H(\theta)=8T(\theta)
\quad\text{for }\rho(\theta)\,d\theta\text{-almost every }\theta.
\tag{23}
\]

The density regularity above justifies the principal value.

The exact finite-rank Ward mean from [fermion antipodal moment](fermion-antipodal-moment.md#angular-identity) is

\[
\mathbb E_{\nu_N}R=\frac{N(N^2-1)}{60},
\qquad
R=\frac14\sum_i
\left(\sum_j\tan\frac{\theta_i-\theta_j}{2}\right)^2.
\tag{24}
\]

Divide by \(N^3\) and pass to the angular equilibrium limit. The triple kernel is bounded on the confined arc; on its complement, the uniform fourth antipodal moment and the exponential angular tail give a vanishing contribution by Hölder. Repeated indices are included, with the zero diagonal tangent. Therefore

\[
\frac14\int \rho T^2=\frac1{60},
\qquad
\int\rho H^2=\frac{64}{15}.
\tag{25}
\]

For completeness, the circular Hilbert identity in this normalization is

\[
\int\rho H^2
=\frac{4\pi^2}{3}\int\rho^3-\frac13.
\tag{26}
\]

To prove it, let \(g=2\pi\rho\) on the circle and use normalized circle measure \(d\lambda=d\theta/(2\pi)\). Its mean is one, and its circular Hilbert transform is \(H\). The boundary function \(g+iH\) has only nonnegative Fourier modes and constant term one. Hence
\(\int(g+iH)^3\,d\lambda=1\).
Taking real parts gives
\(\int g^3\,d\lambda-3\int gH^2\,d\lambda=1\), which is (26). Poisson regularization proves the identity first for smooth boundary functions; the \(1/2\)-Hölder regularity permits passage to the boundary.

Equations (25)–(26) evaluate the constant exactly:

\[
\boxed{
K=\frac{\pi^2}{3}\int\rho^3
=\frac{23}{20}.
}
\tag{27}
\]

Now (4) and (21) give
\(h^+(a)=\frac{16}{15}a+O(a^{3/2})\).
Jensen's inequality for the finite-rank trace gives the nonnegative error in (1). Convexity and the already proved \(C^1\) property on the positive interval imply

\[
\frac{16}{15}\le(h^+)'(a)
\le\frac{h^+(2a)-h^+(a)}a
\le\frac{16}{15}+C\sqrt a,
\]

after shrinking the source interval. This proves (1). The actual maximizing measure consequently satisfies

\[
\boxed{
\frac{\nu_a(x^2)}{a^2}
=\frac{23}{20}+O(\sqrt a),
}
\tag{28}
\]

by the derivative formula from positive-source uniqueness.

## Uniform finite-rank edge

Put \(m_N=\frac{16}{15}(1-N^{-2})\) and \(m=\frac{16}{15}\). The finite-rank pressures are convex, satisfy \(p_N(0)=0\) and \(p_N'(0)=m_N\), and converge locally uniformly to \(h^+\). Their spectral bound makes

\[
\omega(a):=
\sup_{N\ge2}
\left[\frac{p_N(a)}a-m_N\right]
\tag{29}
\]

finite and nonnegative. It is nondecreasing in \(a>0\).

Fix \(\varepsilon>0\). Choose \(\delta>0\) such that
\(h^+(\delta)/\delta-m<\varepsilon/3\).
At this fixed source, pressure convergence and \(m_N\to m\) give an \(N_0\) such that

\[
\frac{p_N(\delta)}{\delta}-m_N<\varepsilon
\qquad(N\ge N_0).
\]

Convexity and \(p_N(0)=0\) preserve this bound at every \(0<a\le\delta\). For the finitely many ranks \(N<N_0\), differentiability at zero gives a common smaller interval on which the same bound holds. Therefore \(\omega(a)\to0\), proving (2).

This argument is qualitative in rank; it does not transfer the limiting \(a^{3/2}\) rate to all finite ranks. It also gives the uniform tilted-mean statement

\[
0\le p_N'(a)-m_N\le2\omega(2a),
\tag{30}
\]

by bounding the derivative with the secant between \(a\) and \(2a\).

## Full nine-direction real-source remainder

Let \(C_9=S_9=\sum_{I=1}^9C_I\), and define the actual singlet pressure

\[
p_{9,N}(u)=\frac1{N^2}
\log\left\langle e^{uC_9/N}\right\rangle_s.
\tag{31}
\]

Convexity of the log trace exponential applied to
\(C_9=\frac19\sum_I9C_I\), together with spatial rotation symmetry and the singlet identity \(C_1=4C_+\), gives

\[
p_{9,N}(u)\le p_N(36u).
\tag{32}
\]

Its exact zero-source mean is
\(\langle C_9\rangle_s=\frac{192}{5}N(N^2-1)\).
Jensen's inequality supplies the matching lower tangent. Hence, for \(u>0\),

\[
\boxed{
0\le
p_{9,N}(u)-\frac{192}{5}(1-N^{-2})u
\le36u\,\omega(36u),
\qquad N\ge2.
}
\tag{33}
\]

This is a uniform-in-rank \(o(u)\) remainder for the full noncommuting nine-direction singlet trace at real positive source. It requires neither a full-source planar limit for \(C_9\) nor an equality of its spectral law with that of \(C_+\).

The proof concerns the effective fermion trace and positive real source. It does not supply a negative-source edge estimate, a rank-uniform quadratic remainder, or an interacting oscillator/BFSS remainder.
