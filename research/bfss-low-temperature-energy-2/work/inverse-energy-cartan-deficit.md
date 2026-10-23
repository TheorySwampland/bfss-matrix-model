# Inverse-energy Cartan deficit

The actual inverse-energy supercharge deficit has two useful controls. First, the physical spectrum obeys \(H_s\ge(33/40)N^2s\) for \(0<s\le1\). This makes the zero-filter resolvent well defined and gives a rank-uniform temperature-integrated comparison between the inverse-energy deficit and the ordinary mass-energy fraction. Second, the full actual \(SU(2)\) heat asymptotic proves that the deficit tends to \(1/2\) as mass and filter both vanish at fixed rank. The latter is a temperature-independent Cartan contribution, not a vanishing isometry error.

The [entry](../ENTRY.md) was read in full. The square, Yukawa and virial inputs are those of [supercharge mass response](supercharge-mass-response.md); the filter is the one in [polar KMS and inverse-energy pairing](polar-kms-energy-filter.md). The fixed-rank heat input is used under its recorded scope in [actual infrared current](weak-commuting-infrared-current.md), without rechecking its geometric proof. All traces below are ordinary physical singlet traces for the original Hamiltonian.

## Actual spectral floor

Write \(D=N^2-1\), and fix a normalized eigenvector of \(H_s\), with energy \(E\). Put
\[
w=\langle W\rangle,\qquad t=\langle T\rangle,\qquad f=\langle\mathcal F\rangle.
\]
The coordinate uncertainty inequality in the \(9D\)-dimensional Cartesian space and the established Yukawa norm give
\[
tw\ge\frac{81D^2}{16},\qquad
|f|\le8\sqrt{Dw}.
\tag{1}
\]
These inequalities remain valid after restricting to physical wavefunctions. The actual eigenstate virial identity gives
\[
t=\frac{2E-sw}{3}-\frac f2
\le\frac{2E-sw}{3}+4\sqrt{Dw}.
\tag{2}
\]
The use of virial in (2) is an eigenstate statement, justified by the positive-mass weighted domain estimates. No arbitrary-state virial assertion is needed.

Since \(sW\le H_s\), write \(E=Ds\,e\) and \(w=Dx\), with \(0<x\le e\). Multiplying (2) by \(w\) and using (1) gives
\[
\frac{81}{16}
\le\frac s3(2ex-x^2)+4x^{3/2}
\le\frac s3e^2+4e^{3/2}.
\tag{3}
\]
Let \(a(s)>0\) be the unique root of
\[
\frac s3a(s)^2+4a(s)^{3/2}=\frac{81}{16}.
\]
Every energy eigenvalue therefore satisfies \(E\ge Ds\,a(s)\). For \(0<s\le1\), one has \(a(s)>11/10\): at \(e=11/10\), use \(\sqrt{11/10}<21/20\) to bound the left side by \(1507/300<81/16\). Completeness of the positive-mass eigenbasis proves
\[
\boxed{
H_s\ge\frac{11}{10}(N^2-1)s
\ge c_*N^2s,\qquad
c_*=\frac{33}{40},\qquad N\ge2,\quad0<s\le1.
}
\tag{4}
\]
In particular,
\[
\|(H_s+\lambda)^{-1}\|
\le\frac1{c_*N^2s+\lambda},\qquad \lambda\ge0.
\tag{5}
\]
This is a lower bound for the actual unshifted energy. Its proportionality to \(s\) does not prove a nonzero massless gap.

## Positive temperature mixture

Abbreviate
\[
\rho_\beta=Z(\beta,s)^{-1}e^{-\beta H_s},\qquad
U(\beta,s)=\langle H_s\rangle_\beta,\qquad
\mu(\beta,s)=s\langle W\rangle_\beta.
\]
For \(\lambda\ge0\), define
\[
d_\lambda(\beta,s)
=\operatorname{Tr}\rho_\beta(H_s+\lambda)^{-1}(sW+\lambda).
\tag{6}
\]
The trace equals the expectation of the positive sandwich with \((H_s+\lambda)^{-1/2}\) on both sides. Thus \(0\le d_\lambda\le1\). Equation (4) permits \(\lambda=0\).

The Laplace representation of the resolvent gives the exact actual-state formula
\[
\boxed{
d_\lambda(\beta,s)
=\int_0^\infty e^{-\lambda t}
\frac{Z(\beta+t,s)}{Z(\beta,s)}
\bigl[\mu(\beta+t,s)+\lambda\bigr]\,dt.
}
\tag{7}
\]
No commutation of \(W\) with \(H_s\) is assumed; the resolvent and Gibbs factor commute, and the remaining trace is the ordinary expectation of \(W\) at inverse temperature \(\beta+t\).

Put
\[
F_{\beta,\lambda}(t)
=e^{-\lambda t}\frac{Z(\beta+t,s)}{Z(\beta,s)},\qquad
k_{\beta,\lambda}(t)
=-\partial_tF_{\beta,\lambda}(t)
=[U(\beta+t,s)+\lambda]F_{\beta,\lambda}(t).
\tag{8}
\]
The positive function \(k_{\beta,\lambda}\) integrates to one. Hence
\[
\boxed{
d_\lambda(\beta,s)
=\int_0^\infty k_{\beta,\lambda}(t)
\frac{\mu(\beta+t,s)+\lambda}{U(\beta+t,s)+\lambda}\,dt.
}
\tag{9}
\]
This is a probability average of the ordinary mass-energy fraction at colder temperatures. Its tail is exactly \(F_{\beta,\lambda}(t)\), and (4) gives
\[
\int_t^\infty k_{\beta,\lambda}(v)\,dv
\le e^{-(c_*N^2s+\lambda)t},\qquad
\int_0^\infty t^j k_{\beta,\lambda}(t)\,dt
\le\frac{j!}{(c_*N^2s+\lambda)^j}.
\tag{10}
\]
The temperature width is therefore \(O((N^2s+\lambda)^{-1})\), without an energy-concentration assumption.

## Rank estimate in temperature

For this section, \(\lambda\) may depend on \(N,s\), but is independent of temperature. Use the bounded positive contraction
\[
B_\lambda=(H_s+\lambda)^{-1/2}(sW+\lambda)(H_s+\lambda)^{-1/2},
\qquad 0\le B_\lambda\le1.
\]
It is independent of temperature, and \(d_\lambda=\langle B_\lambda\rangle_\beta\). The identity \(\langle H_sB_\lambda\rangle=\mu+\lambda-\lambda d_\lambda\) and differentiation of the Gibbs factor give
\[
\boxed{
\partial_\beta d_\lambda
=-\operatorname{Cov}_\beta(H_s,B_\lambda)
=(U+\lambda)d_\lambda-(\mu+\lambda).
}
\tag{11}
\]
At fixed positive mass, boundedness of \(B_\lambda\) and finite energy moments justify the derivative. Since \(\operatorname{Var}_\beta(B_\lambda)\le1/4\),
\[
|\partial_\beta d_\lambda|
\le\frac12\sqrt{\operatorname{Var}_\beta(H_s)}.
\tag{12}
\]

Let \(I=[\beta_0,\beta_1]\) be a compact positive interval, \(u=U/N^2\), and
\[
\Delta_Iu=u(\beta_0,s)-u(\beta_1,s)\ge0.
\]
Using \(-\partial_\beta U=\operatorname{Var}(H_s)\), (11)–(12) imply
\[
\left\|
\left(u+\frac{\lambda}{N^2}\right)d_\lambda
-\left(\frac{\mu}{N^2}+\frac{\lambda}{N^2}\right)
\right\|_{L^2(I)}
\le\frac{\sqrt{\Delta_Iu}}{2N}.
\tag{13}
\]
The signed integral of the expression in (13) is exactly
\((d_\lambda(\beta_1,s)-d_\lambda(\beta_0,s))/N^2\), so its absolute value is at most \(N^{-2}\).

Dividing (13) by the lower bound in (4), and then using Cauchy–Schwarz in temperature, proves
\[
\boxed{
\left\|d_\lambda-\frac{\mu+\lambda}{U+\lambda}\right\|_{L^1(I)}
\le
\frac{\sqrt{|I|\Delta_Iu}}
{2N(c_*s+\lambda/N^2)}.
}
\tag{14}
\]
Also \(0\le\mu\le U\), so
\[
0\le\frac{\mu+\lambda}{U+\lambda}-\frac{\mu}{U}
\le\frac{\lambda}{c_*N^2s+\lambda}.
\]
Consequently,
\[
\boxed{
\left\|d_\lambda-\frac{\mu}{U}\right\|_{L^1(I)}
\le
\frac{\sqrt{|I|\Delta_Iu}}
{2N(c_*s+\lambda/N^2)}
+\frac{|I|\lambda}{c_*N^2s+\lambda}.
}
\tag{15}
\]
The recorded [actual energy bound](eigenvalue-crowding.md#integrable-actual-gibbs-estimate) \(u\le C_I\ell(s)\), \(\ell(s)=\log(e/s)\), makes the right side at most
\[
C_I\frac{\sqrt{\ell(s)}}{Ns}
+\frac{|I|\lambda}{c_*N^2s}.
\tag{16}
\]
Thus at fixed positive \(s\), and for \(\lambda=o(N^2)\), the inverse-energy deficit and ordinary mass-energy fraction become equal in \(L^1\) in inverse temperature as rank grows. No pointwise heat-capacity estimate or existence of either planar limit has been asserted. In particular,
\[
\left\|d_0-\frac{\mu}{U}\right\|_{L^1(I)}
\le\frac{20}{33Ns}\sqrt{|I|\Delta_Iu}
\le C_I\frac{\sqrt{\ell(s)}}{Ns}.
\tag{17}
\]
The corresponding squared estimate is
\[
\boxed{
\int_I\left|d_0-\frac{\mu}{U}\right|^2\,d\beta
\le
\frac{400}{1089N^2s^2}\,\Delta_Iu
\le C_I\frac{\ell(s)}{N^2s^2}.}
\tag{17a}
\]
At every fixed \(s>0\) in this mass range, the right side is summable over the integer ranks \(N\ge2\). Tonelli's theorem therefore gives
\(d_0-\mu/U\to0\) for almost every \(\beta\in I\) along the full rank sequence. The same argument, integrated over \(s\in[\varepsilon,S]\subset(0,1]\), gives convergence for almost every \((\beta,s)\) on each such positive-mass compact rectangle. These are identifications of the difference; they assert neither the existence of the two individual planar limits nor a mass-removal limit.

The surviving ordinary fraction \(\mu/U\) has not been proved to vanish.

## Zero-filter consequence

For the actual supercharge filter
\[
S_{\alpha,\lambda}=Q_\alpha(H_s+\lambda)^{-1/2},
\]
the original contraction and commutator bounds remain
\[
\|S_{\alpha,\lambda}\|\le1,\qquad
\|[H_s,S_{\alpha,\lambda}]\|\le\sqrt s.
\]
The spectral floor improves the skew estimate to
\[
\boxed{
\|S_{\alpha,\lambda}-S_{\alpha,\lambda}^\dagger\|
\le\frac{2\sqrt s}{\pi(c_*N^2s+\lambda)}.
}
\tag{18}
\]
Indeed, for \(a\ge0\), \(W\le H_s/s\) gives
\[
\|(H_s+a)^{-1}C_{X,\alpha}(H_s+a)^{-1}\|
\le\frac1{\sqrt s(c_*N^2s+a)^{3/2}}.
\]
Insert this in the inverse-square-root resolvent integral and use
\(\int_0^\infty t^{-1/2}(b+t)^{-3/2}dt=2/b\).
At \(\lambda=0\), (18) is \(80/(33\pi N^2\sqrt s)\). Thus the zero-filter contraction becomes Hermitian in operator norm in the first, fixed-mass rank limit. Its thermal isometry deficit remains \(d_0\), which (17) identifies with the ordinary mass-energy fraction only in the stated temperature-integrated sense.

## Actual rank-two limit

Now fix \(N=2\). The carried-forward theorem for the full physical heat trace is
\[
Z_2(\beta,s)=128\,\beta^{-9}s^{-9/2}(1+o(1))
\qquad(s\downarrow0,\ \beta>0).
\tag{19}
\]
The [mass-convexity secant argument](weak-commuting-infrared-current.md#radius-derivative-from-the-heat-asymptotic) gives
\[
\mu_2(\beta,s)\longrightarrow\frac9{2\beta}.
\]
Convexity of \(\log Z_2\) in \(\beta\), applied to secants of
\(\log Z_2+(9/2)\log s\), similarly gives
\[
U_2(\beta,s)\longrightarrow\frac9\beta.
\tag{20}
\]
The limiting function \(\log128-9\log\beta\) is differentiable. These arguments do not differentiate the uncontrolled \(o(1)\) in (19).

For fixed \(\lambda>0\), (7), (19) and (20) imply
\[
\boxed{
\lim_{s\downarrow0}d_\lambda(\beta,s)
=D_\lambda(\beta)
:=
\frac12+\frac{\lambda}{2}
\int_0^\infty e^{-\lambda t}
\left(\frac{\beta}{\beta+t}\right)^9dt.
}
\tag{21}
\]
To justify dominated convergence, use \(Z(\beta+t,s)/Z(\beta,s)\le1\) and
\(\mu(\beta+t,s)\le U(\beta+t,s)\le U(\beta,s)\). The last quantity is bounded for small \(s\) by (20), so \(e^{-\lambda t}[U(\beta,s)+\lambda]\) is an integrable majorant. Integration by parts using
\[
-\partial_t\left(\frac{\beta}{\beta+t}\right)^9
=\frac9{\beta+t}\left(\frac{\beta}{\beta+t}\right)^9
\]
evaluates the limiting mass term and gives (21).

The surviving half is explicit:
\[
\frac12\le D_\lambda(\beta)
\le\min\left(1,\frac12+\frac{\beta\lambda}{16}\right).
\tag{22}
\]
For \(g_\lambda(\beta)\) equal to the integral in (21),
\[
0\le\partial_\beta g_\lambda(\beta)
=\int_0^\infty e^{-\lambda t}
\frac{9t\beta^8}{(\beta+t)^{10}}\,dt
\le\frac18.
\]
Therefore the actual limiting signed response obeys
\[
\boxed{
|D_\lambda(\beta)-D_\lambda(\beta_*)|
\le\frac{\lambda}{16}|\beta-\beta_*|.
}
\tag{23}
\]
In particular, taking mass to zero and then \(\lambda\) to zero gives \(1/2\), while its signed temperature difference vanishes.

## Joint fixed-rank limit

The same half persists for every choice \(\lambda(s)\ge0\) with \(\lambda(s)\to0\); no rate for the heat remainder is required. The key is the positive tail bound, valid before taking a limit:
\[
\begin{aligned}
&\int_T^\infty
e^{-\lambda t}\frac{Z(\beta+t,s)}{Z(\beta,s)}
[\mu(\beta+t,s)+\lambda]\,dt\\
&\hspace{2em}\le
\int_T^\infty k_{\beta,\lambda}(t)\,dt
=e^{-\lambda T}\frac{Z(\beta+T,s)}{Z(\beta,s)}.
\end{aligned}
\tag{24}
\]
For \(N=2\), the limsup of this tail as \(s\downarrow0\) is at most
\((\beta/(\beta+T))^9\), independently of the rate at which \(\lambda(s)\) vanishes. On \([0,T]\), (20), monotonicity of \(U\), and (19) permit dominated convergence in (7). Letting \(T\to\infty\) proves
\[
\boxed{
\lim_{s\downarrow0}d_{\lambda(s)}(\beta,s)=\frac12,
\qquad N=2,\quad \lambda(s)\longrightarrow0.
}
\tag{25}
\]

This also quantifies the defect of the Hermitian filtered supercharge in the actual state. Choose \(\lambda(s)=s^a\), \(0<a<1/2\), and put
\[
F_{\alpha,\lambda}
=\frac12(S_{\alpha,\lambda}+S_{\alpha,\lambda}^\dagger).
\]
The bounds in the filter note give
\[
\|[H_s,F_{\alpha,\lambda}]\|\le\sqrt s\to0,\qquad
\|S_{\alpha,\lambda}-S_{\alpha,\lambda}^\dagger\|
\le\frac{\sqrt s}{\pi\lambda}\to0.
\]
Nevertheless,
\[
\boxed{
\lim_{s\downarrow0}
\langle1-F_{\alpha,\lambda(s)}^2\rangle_{2,\beta,s}
=\frac12.
}
\tag{26}
\]
Here the difference from \(d_{\lambda(s)}\) is bounded by the same skew norm. Thus the actual almost-Hermitian contraction with small energy commutator retains a nonvanishing isometry deficit. The leading deficit is independent of temperature.

If a matching full heat asymptotic \(Z_N(\beta,s)\sim C_N\beta^{-k}s^{-k/2}\) were available at another fixed rank, the same proof would replace \(9\) by \(k\) in (21)–(25), and give the Lipschitz constant \(\lambda/[2(k-1)]\) for \(k>1\). Taking \(k=9(N-1)\) at higher rank is conditional: the existing fixed-rank Cartan lower bound alone does not supply that matching asymptotic.

The rank-two conclusions never exchange rank and mass. Equations (14)–(18) are rank estimates at fixed positive mass, while (21)–(26) are actual fixed-rank infrared statements. None proves that the ordinary mass-energy fraction disappears in the prescribed rank-first limit, or that the original signed mass response has a uniformly integrable bound.
