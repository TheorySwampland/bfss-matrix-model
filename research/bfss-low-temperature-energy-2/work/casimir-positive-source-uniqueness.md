# Casimir positive source uniqueness

There is \(a_*>0\) such that the positive-source cylinder equilibrium problem has a unique maximizing measure modulo common angular rotation for every \(0<a<a_*\). Consequently the actual positive intermediate-Casimir pressure is continuously differentiable on that interval:

\[
\boxed{
h^+\in C^1((0,a_*)),\qquad
(h^+)'(a)=-\frac1{12}+\frac1{a^2}\int x^2\,d\nu_a(x,\theta).
}
\tag{1}
\]

Here \(\nu_a\) is any maximizing measure; its real second moment is independent of the angular rotation. The interval is obtained by a compactness argument, so this proof does not give an explicit value of \(a_*\).

The [entry](../ENTRY.md) was read in full. The functional and physical normalization are those of [positive Casimir tilt](casimir-positive-tilt.md), and existence of maximizers is established in [the cylinder variational limit](casimir-positive-tilt-variational.md). The new argument combines global contact geometry at zero source, support stability, and an explicit signed-energy estimate on a thin ellipse. It does not infer positive-source regularity from the zero-source variance. These deductions await independent review.

## Functional and contact

Write \(w=x+i\theta\in\mathbb R\times\mathbb T\), and put

\[
\begin{aligned}
L(w)&=\log|2\sinh(w/2)|^2
+8\log|2\cosh(w/2)|^2,\\
E(\nu)&=\frac12\iint L(w-w')\,d\nu(w)d\nu(w'),\\
F_a(\nu)&=E(\nu)-a^{-1}\nu(x^2),\\
S(a)&=\sup_\nu F_a(\nu).
\end{aligned}
\tag{2}
\]

The measures have mass one and finite real second moment. At \(a=0\), write

\[
L_0(\theta)=L(i\theta),\qquad
S_0=\sup_{\mu\in\mathcal P(\mathbb T)}
\frac12\iint L_0(\theta-\eta)\,d\mu(\theta)d\mu(\eta).
\tag{3}
\]

This supremum is finite and attained, by compactness and upper semicontinuity of the logarithmic kernel. A short-arc trial has finite energy, whereas an atom has infinite negative self-energy; every maximizer therefore has finite energy and is nonatomic.

For a positive-source maximizer define

\[
U_a(w)=\int L(w-w')\,d\nu_a(w'),\qquad
m_2(a)=\nu_a(x^2),\qquad
c_a=2E(\nu_a)-\frac{m_2(a)}a
=2S(a)+\frac{m_2(a)}a.
\tag{4}
\]

First variation against compact smooth probability densities gives \(U_a-x^2/a\le c_a\) almost everywhere for area measure. The function \(U_a\) is subharmonic, because both logarithmic kernels are logarithms of moduli of analytic functions. Its submean inequality, followed by shrinking the averaging circle, upgrades this to a pointwise bound. Since \(U_a\) is upper semicontinuous and its contact equality holds \(\nu_a\)-almost everywhere, it also holds at every support point:

\[
\boxed{
U_a(w)-\frac{x^2}a\le c_a\quad\hbox{everywhere},
\qquad
U_a(w)-\frac{x^2}a=c_a
\quad\hbox{on }\operatorname{supp}\nu_a.
}
\tag{5}
\]

The kernels have at most linear positive growth, so their potentials and the first variations are well-defined under the moment condition. Their negative parts are integrable against a maximizing measure of finite energy.

## Global zero-source contact

For a maximizer in (3), put \(U_0=L_0*\mu\) and \(c_0=2E(\mu)\). First variation gives \(U_0\le c_0\) for almost every angle. A Poisson regularization makes this inequality pointwise without a regularity assumption on the equilibrium density.

Indeed, for \(0<r<1\), define

\[
L_{0,r}(\theta)
=\log|1-re^{i\theta}|^2
+8\log|1+re^{i\theta}|^2.
\]

The Fourier series gives \(L_{0,r}=P_r*L_0\). The elementary bound
\(|1\pm re^{i\theta}|^2\ge r|1\pm e^{i\theta}|^2\) implies

\[
P_r*U_0\ge U_0+9\log r,\qquad P_r*U_0\le c_0.
\]

Letting \(r\uparrow1\) proves \(U_0\le c_0\) everywhere. Upper semicontinuity then shows that the contact set

\[
K_0=\{\theta:U_0(\theta)=c_0\}
\tag{6}
\]

is compact and contains \(\operatorname{supp}\mu\).

Use the constants from [fermion angular clustering](fermion-angular-clustering.md):

\[
\begin{aligned}
e_1&=\log\frac37+\frac43\log\frac47-3,\\
c_3&=2^{-18}\frac19\left(\frac89\right)^8,
\qquad c_3e^{-3e_1}<1.
\end{aligned}
\tag{7}
\]

The arc trial gives \(2S_0\ge18\log2+e_1\). For any triple \(\theta_1,\theta_2,\theta_3\) not contained in an open semicircle, the same clustering geometry proves, for every \(\eta\),

\[
\sum_{j=1}^3L_0(\theta_j-\eta)
\le54\log2+\log c_3
<3(18\log2+e_1)\le6S_0.
\tag{8}
\]

If all three points belonged to \(K_0\), integration against \(\mu\) would contradict \(3c_0=6S_0\). The bound includes the degenerate case of an antipodal pair with a repeated third point. The planar convex-hull criterion and Carathéodory's theorem therefore put the entire compact set \(K_0\) inside an open semicircle.

Center the real lift of each maximizing measure. It belongs to the centered class of support diameter at most \(\pi\) in [fermion equilibrium limit](fermion-equilibrium-limit.md). Strict quantile convexity there gives one common centered measure \(\mu_*\). Thus the maximizer of the unrestricted circle problem is unique modulo rotation, and

\[
S_0=s_{\mathrm F},\qquad
\mu_*\text{ is even},\qquad
\operatorname{supp}\mu_*\subset[-5/4,5/4].
\tag{9}
\]

The identity for the value follows from the circle normalization in the equilibrium note.

In this centered orientation the contact set is exactly a single interval:

\[
\boxed{
K_0=\operatorname{supp}\mu_*=[-\beta,\beta],
\qquad 0<\beta\le\frac54.
}
\tag{10}
\]

To see this, first exclude an internal support gap. For every source point outside that gap, \(L_0(\theta-\eta)\) stays in a single branch with

\[
L_0''(t)
=-\frac12\csc^2(t/2)-4\sec^2(t/2)<0,
\qquad 0<|t|<\pi.
\tag{11}
\]

Strict concavity between the two contact endpoints, integrated against \(\mu_*\), would give \(U_0>c_0\) inside the gap. Endpoint atoms are absent and the endpoint potentials are finite, so the integrated inequality is legitimate. Hence the support is an interval and contains zero.

The set \(K_0\) is even. A point with principal angle \(|\theta|\ge\pi/2\), its negative, and zero would form a forbidden bad triple. Thus \(K_0\subset(-\pi/2,\pi/2)\). Finally, between \(\beta\) and any proposed further contact point in \((\beta,\pi/2)\), every pair difference with the support lies in \([0,\pi)\); strict concavity again contradicts the pointwise upper bound. Reflection handles the other side. This proves (10).

## Uniform support stability

Every positive-source maximizer has zero real mean, since centering \(x\) preserves the pair energy and decreases the quadratic penalty. The bound

\[
L(w-w')\le9|x-x'|+18\log2
\]

and the trial measure \(\delta_0(dx)\mu_*(d\theta)\) imply

\[
S_0\le S(a)
\le9\log2+9\sqrt{m_2(a)}-\frac{m_2(a)}a.
\tag{12}
\]

Consequently \(m_2(a)=O(a)\), uniformly over all maximizers as \(a\downarrow0\). Moreover, \(c_a\ge2S_0\), and (5) gives, at every support point,

\[
\frac{x^2}a
\le9|x|+9\sqrt{m_2(a)}+18\log2-2S_0.
\]

Solving this quadratic inequality proves

\[
\boxed{
\sup_{w\in\operatorname{supp}\nu_a}|x|
\le C\sqrt a,
}
\tag{13}
\]

uniformly over the maximizing family.

Take any sequence \(a\downarrow0\) and maximizing measures. Compactness gives a weakly convergent subsequence with limit supported on \(x=0\). Upper semicontinuity of \(E\), together with \(E(\nu_a)\ge S(a)\ge S_0\), shows that its angular limit maximizes (3). Therefore, after suitable angular rotations, all maximizing measures approach \(\delta_0\otimes\mu_*\), uniformly over the family in the sense that every contrary sequence has a convergent subsequence with this limit. The same inequalities give

\[
E(\nu_a)\longrightarrow S_0,\qquad
S(a)\longrightarrow S_0,\qquad
\frac{m_2(a)}a\longrightarrow0.
\tag{14}
\]

The support itself approaches the contact interval from (10). Indeed, take support points \(w_a=(x_a,\theta_a)\) with a convergent angular subsequence. Equation (13) gives \(x_a\to0\), and (5) yields \(U_a(w_a)\ge c_a\ge2S_0\). Truncate \(L\) below, use joint weak convergence on the now uniformly compact real-coordinate range, and then remove the truncation. This gives

\[
2S_0\le\limsup_a U_a(w_a)
\le U_0(\lim_a\theta_a)\le2S_0.
\tag{15}
\]

Every limiting angle therefore belongs to \(K_0=[-\beta,\beta]\). For each \(\varepsilon>0\), all sufficiently small-source maximizers can consequently be rotated so that

\[
\operatorname{supp}\nu_a
\subset
\{|x|\le C\sqrt a,\ |\theta|\le5/4+\varepsilon\}.
\tag{16}
\]

This proves, in particular, a strict angular semicircle bound for the entire maximizing family.

## Cayley identity

Introduce the holomorphic coordinate

\[
t=-i\tanh(w/2)=\tan\frac{\theta-ix}{2}.
\tag{17}
\]

For \(s=-i\tanh(w'/2)\), the exact kernel identity is

\[
\boxed{
L(w-w')
=18\log2+2\log|t-s|+16\log|1+ts|
-9\log|1+t^2|-9\log|1+s^2|.
}
\tag{18}
\]

It follows by writing the hyperbolic difference formulas in terms of \(\tanh(w/2)=it\). The map is injective on the small angular region used below.

Let \(\sigma\) be a real signed measure of total mass zero in that region, and also denote its pushforward to the \(t\)-plane by \(\sigma\). Constants and one-body terms drop out of its quadratic energy. Define

\[
D(\sigma)=-2\iint\log|t-s|\,d\sigma(t)d\sigma(s),
\qquad m_n=\int t^n\,d\sigma(t).
\tag{19}
\]

For a signed measure, finite energy means that both Jordan parts have finite logarithmic energies, so no cancellation of infinities is used. On a fixed compact subset of a disk, their mutual energy is then finite by Cauchy–Schwarz for the positive disk Green kernel. For such compact signed measures of mass zero, \(D(\sigma)\ge0\), with equality only for \(\sigma=0\). On a region with \(|t|\le r<1\), (18) gives the convergent expansion

\[
Q_L(\sigma):=\iint L(w-w')\,d\sigma(w)d\sigma(w')
=-D(\sigma)+16\operatorname{Re}
\sum_{n\ge1}\frac{(-1)^{n+1}}n\,m_n^2.
\tag{20}
\]

Ordinary concavity of this quadratic form is not assumed. Its positive terms are controlled after imposing the single real gauge

\[
\operatorname{Re}m_1=0.
\tag{21}
\]

Then the \(n=1\) term is nonpositive. For odd \(n\ge3\), the positive contribution is at most \(16(\operatorname{Re}m_n)^2/n\); for even \(n\ge2\), it is at most \(16(\operatorname{Im}m_n)^2/n\).

## Dirichlet duality

The following estimate applies to arbitrary finite-energy measures inside the ellipse, including measures supported away from its boundary. If a real function \(f\) agrees with the desired polynomial on the ellipse and has finite whole-plane Dirichlet integral \(\mathscr D(f)=\int_{\mathbb R^2}|\nabla f|^2\), then

\[
\boxed{
\left|\int f\,d\sigma\right|^2
\le\frac{D(\sigma)}{4\pi}\mathscr D(f).
}
\tag{22}
\]

For the normalization, set \(V_\sigma(z)=\int\log|z-t|\,d\sigma(t)\). In distributions,
\(\Delta V_\sigma=2\pi\sigma\), and the zero mass removes the logarithmic term at infinity. Integration by parts gives

\[
\int_{\mathbb R^2}|\nabla V_\sigma|^2
=-2\pi\iint\log|t-s|\,d\sigma(t)d\sigma(s)
=\pi D(\sigma).
\]

Also

\[
\int f\,d\sigma
=-\frac1{2\pi}\int\nabla f\cdot\nabla V_\sigma.
\]

Cauchy–Schwarz proves (22), and the first identity proves strict positivity of \(D\) for a nonzero signed measure. These identities extend from smooth signed densities by finite-energy approximation. Constants in \(f\) do not affect either side because \(\sigma\) has zero mass.

## Ellipse certificate

Use the fixed ellipse

\[
\mathcal E=
\left\{u+iv:\frac{u^2}{r^2}+\frac{v^2}{h^2}\le1\right\},
\qquad r=\frac34,\quad h=\frac1{20}.
\tag{23}
\]

Its positively oriented boundary has the parametrization

\[
z(\varphi)=c e^{i\varphi}+d e^{-i\varphi},
\qquad c=\frac{r+h}{2}=\frac25,\quad
d=\frac{r-h}{2}=\frac7{20}.
\]

For \(k>0\), \(k\le n\), \(k\equiv n\pmod2\), write

\[
\begin{aligned}
p_{nk}
&=\binom n{(n+k)/2}
c^{(n+k)/2}d^{(n-k)/2},\\
q_{nk}
&=\binom n{(n-k)/2}
c^{(n-k)/2}d^{(n+k)/2}.
\end{aligned}
\tag{24}
\]

Thus the boundary Fourier coefficients of \(\operatorname{Re}z^n\) and \(\operatorname{Im}z^n\) are \(A_{nk}=p_{nk}+q_{nk}\) for the cosine modes and \(B_{nk}=p_{nk}-q_{nk}\) for the sine modes.

Extend each polynomial harmonically from the ellipse boundary to its exterior, retaining its boundary constant at infinity. Exterior conformal invariance gives the Dirichlet energies \(\pi\sum kA_{nk}^2\) and \(\pi\sum kB_{nk}^2\). The interior energy of either harmonic polynomial is
\(\int_{\partial\mathcal E}\operatorname{Re}z^n\,d(\operatorname{Im}z^n)=\pi\sum kA_{nk}B_{nk}\).
Therefore the whole-plane extensions \(f_n^{\rm R}\) and \(f_n^{\rm I}\) satisfy

\[
\begin{aligned}
\frac{\mathscr D(f_n^{\rm R})}{\pi}
&=2\sum_{\substack{1\le k\le n\\k\equiv n\ (2)}}
k\,p_{nk}(p_{nk}+q_{nk}),\\
\frac{\mathscr D(f_n^{\rm I})}{\pi}
&=2\sum_{\substack{1\le k\le n\\k\equiv n\ (2)}}
k\,p_{nk}(p_{nk}-q_{nk}).
\end{aligned}
\tag{25}
\]

Combining (20)–(22) bounds its positive harmonic part by \(T D(\sigma)\), where

\[
T=
4\sum_{\substack{n\ge3\\n\ {\rm odd}}}
\frac{\mathscr D(f_n^{\rm R})}{\pi n}
+4\sum_{\substack{n\ge2\\n\ {\rm even}}}
\frac{\mathscr D(f_n^{\rm I})}{\pi n}.
\tag{26}
\]

All terms in (25) are nonnegative rational numbers. The [exact rational certificate](casimir-ellipse-certificate.py), with its [recorded output](casimir-ellipse-certificate.json), verifies

\[
T_{\le20}<\frac{303494}{10^6}.
\tag{27}
\]

For completeness, the remaining infinite tail has an elementary bound. The interior gradient is at most \(n r^{n-1}\), and the ellipse has area \(\pi rh\). The exterior Dirichlet energy is bounded by the squared boundary derivative, whose integral is at most \(\pi n^2r^{2n-2}(r^2+h^2)\). Hence either extension satisfies

\[
\mathscr D(f_n)
\le\pi n^2r^{2n-2}(rh+r^2+h^2).
\]

Summing both parity cases by the full geometric tail gives

\[
\begin{aligned}
T_{>20}
&\le4(rh+r^2+h^2)
\sum_{n\ge21}n r^{2n-2}\\
&=4(rh+r^2+h^2)
r^{40}\frac{21-20r^2}{(1-r^2)^2}
<\frac{1235}{10^6}.
\end{aligned}
\tag{28}
\]

Thus \(T<0.305=61/200\). For every nonzero finite-energy signed measure supported in \(\mathcal E\) satisfying the two constraints \(\sigma(\mathcal E)=0\) and (21), this proves

\[
\boxed{
Q_L(\sigma)
\le-\frac{139}{200}D(\sigma)<0.
}
\tag{29}
\]

## Rotation gauge and uniqueness

After the phase alignment in (16), define

\[
G_\nu(\varphi)
=\operatorname{Re}\int
\tan\frac{\theta+\varphi-ix}{2}\,d\nu(x,\theta).
\tag{30}
\]

On a fixed region \(|\theta+\varphi|\le B<\pi/2\), \(|x|\le\delta\), its derivative is

\[
\begin{aligned}
G_\nu'(\varphi)
&=\int
\frac{1+\cosh x\cos(\theta+\varphi)}
{[\cosh x+\cos(\theta+\varphi)]^2}\,d\nu\\
&\ge\frac{1+\cos B}{(1+\cosh\delta)^2}>0.
\end{aligned}
\tag{31}
\]

The limiting centered measure is even, so \(G_\nu(0)\to0\) uniformly over the maximizing family. The intermediate value theorem and (31) give a unique small rotation \(\varphi_\nu\to0\) that imposes \(G_\nu(\varphi_\nu)=0\).

The limiting transformed support is the real interval

\[
\left[-\tan\frac\beta2,\tan\frac\beta2\right]
\subset
\left[-\tan\frac58,\tan\frac58\right]
\subset\left(-\frac34,\frac34\right).
\tag{32}
\]

The last strict inequality follows directly from
\(\sin u\le u-u^3/6+u^5/120\) and \(\cos u\ge1-u^2/2\) at \(u=5/8\):
\(\tan(5/8)\le460145/632832<3/4\).
Since the interval in (32) lies strictly inside \(\mathcal E\), support stability, continuity of (17), and \(\varphi_\nu\to0\) put every sufficiently small-source gauged maximizer in this same fixed ellipse.

Suppose \(\nu\) and \(\widetilde\nu\) are two such gauged maximizers. Their difference has zero mass and zero real first \(t\)-moment. Both have finite logarithmic energy on the ellipse; their mutual energy is finite as well by the disk Green-kernel Cauchy–Schwarz inequality. The confining term is linear in the measure, so

\[
F_a\left(\frac{\nu+\widetilde\nu}{2}\right)
-\frac{F_a(\nu)+F_a(\widetilde\nu)}2
=-\frac18Q_L(\nu-\widetilde\nu).
\tag{33}
\]

By (29), this is strictly positive unless the measures coincide. The maximizing property therefore forces \(\nu=\widetilde\nu\). This proves uniqueness modulo angular rotation for all \(0<a<a_*\), after decreasing \(a_*\) if needed.

## Differentiable pressure

The same support bounds are uniform when the source varies in a compact subinterval of \((0,a_*)\). Any weak limit of maximizing measures as \(b\to a\) maximizes \(F_a\), by continuity of \(S\) and upper semicontinuity of the pair energy. Uniqueness modulo angular rotation then makes the real second moment continuous:

\[
m_2(b)\longrightarrow m_2(a).
\tag{34}
\]

For \(b>a\), evaluating each variational problem at the other's maximizer gives

\[
\left(\frac1a-\frac1b\right)m_2(a)
\le S(b)-S(a)
\le\left(\frac1a-\frac1b\right)m_2(b).
\tag{35}
\]

The corresponding reversed inequalities hold for \(b<a\). Equations (34)–(35) prove

\[
S'(a)=\frac{m_2(a)}{a^2},
\qquad S\in C^1((0,a_*)).
\tag{36}
\]

Finally, the exact physical relation is
\(h^+(a)=-a/12-s_{\mathrm F}+S(a)\), which proves (1). Convex convergence of the finite-rank pressures therefore yields, at every source in this interval,

\[
\boxed{
\lim_{N\to\infty}
\frac{\langle C_+\rangle_{s,a}}{N^3}
=(h^+)'(a).
}
\tag{37}
\]

## Charged transfer and concentration

The pressure transfer in [half-Casimir charge](half-casimir-charge.md#pressure-limit-transfer) gives, for both \(\lambda=0\) and \(\lambda=\mathrm{ad}\),

\[
p_{\lambda,N}(a)
:=\frac1{N^2}
\log\frac{\operatorname{Tr}_{A_\lambda}e^{aC_+/N}}{m_\lambda}
\longrightarrow h^+(a)
\tag{38}
\]

locally uniformly on nonnegative source intervals. Here \(m_\lambda=\dim A_\lambda\), and expectations below use the normalized source-tilted trace on that multiplicity space.

For convex differentiable functions converging locally uniformly to a \(C^1\) limit, their first derivatives converge locally uniformly as well: bound each derivative between its two neighboring secant slopes, pass to the uniform function limit, and then shrink the secant interval using uniform continuity of the limiting derivative. Thus, for each compact \(J\subset(0,a_*)\),

\[
\boxed{
\sup_{\substack{a\in J\\\lambda\in\{0,\mathrm{ad}\}}}
\left|
\frac{\langle C_+\rangle_{\lambda,a}}{N^3}
-(h^+)'(a)
\right|\longrightarrow0.
}
\tag{39}
\]

For the one-direction reference \(A_1=9C_I\), the same charge-transfer result gives limiting pressure \(h^+(36u)\) at source \(u/N\). Therefore, in both sectors,

\[
\boxed{
\frac{\langle A_1\rangle_{\lambda,u}}{N^3}
\longrightarrow36(h^+)'(36u)
}
\tag{40}
\]

locally uniformly for \(0<u<a_*/36\).

Differentiability also gives exponential concentration at speed \(N^2\). For \(X_N=C_+/N^3\), the tilted exponential moment is exactly

\[
\frac1{N^2}\log
\left\langle e^{tN^2X_N}\right\rangle_{\lambda,a}
=p_{\lambda,N}(a+t)-p_{\lambda,N}(a).
\]

Fix a compact \(J\subset(0,a_*)\) and \(\varepsilon>0\). Uniform continuity of \((h^+)'\) permits one sufficiently small \(t>0\), with \(J\pm t\subset(0,a_*)\), such that the upper and lower limiting secant slopes differ from \((h^+)'(a)\) by less than \(\varepsilon/2\), uniformly on \(J\). Chernoff's inequality at \(t\) and \(-t\), followed by the uniform pressure limit (38), then gives constants \(c_{J,\varepsilon}>0\) and \(N_0\) such that

\[
\boxed{
\sup_{\substack{a\in J\\\lambda\in\{0,\mathrm{ad}\}}}
\mathbb P_{\lambda,a}
\left(
\left|\frac{C_+}{N^3}-(h^+)'(a)\right|
\ge\varepsilon
\right)
\le2e^{-c_{J,\varepsilon}N^2},
\qquad N\ge N_0.
}
\tag{41}
\]

The same argument applies to \(A_1/N^3\), with center \(36(h^+)'(36u)\) on compact subintervals of \((0,a_*/36)\).

The theorem supplies a positive-source interval of uniqueness, first-derivative convergence, and macroscopic concentration in both singlet and adjoint sectors. It does not give analyticity, a central limit theorem, convergence of second source derivatives, or the full nine-direction interacting pressure.
