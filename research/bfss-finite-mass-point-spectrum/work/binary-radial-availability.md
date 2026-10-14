# Actual radial frequency and compact availability

## Result

This forty-fifth-batch note derives a new actual BFSS estimate that converts a single radial-frequency descent into the compact weak-energy datum needed by the [binary compact-data theorem](binary-compact-charge-data.md). It does not locate that descent inside a rank-uniform natural ball. Consequently the availability premise and the positive-atom question remain open.

For the normalized actual physical ground state at rank $n$, put

$$
d=n^2-1,\qquad D=9d,\qquad s=\sqrt d\,n^{-1/6},\qquad
\kappa=4\sqrt{2nd}.
\tag{1}
$$

Write its radial half-density as $\Phi(r)=f(r)v(r)$ in the full angular fermion Hilbert space, with $f>0$ and $\|v\|=1$. Define

$$
w=f^2,\quad M(r)=\int_0^r w(t)\,dt,\quad
\beta(r)=r\frac{f'(r)}{f(r)},\quad
y(r)=\frac{rM'(r)}{M(r)},\quad
G(r)=\|v'(r)\|^2.
\tag{2}
$$

The radial resistance and its natural-scale normalization are

$$
B(R)=\sup_{0<x<R}M(x)\int_x^R\frac{dt}{w(t)},
\qquad \Xi(C)=\frac{B(Cs)}{s^2}.
\tag{3}
$$

The earlier compact-data result gives $1/(8B)\le\lambda_{\rm cut}\le1/(2B)$ for the optimal radial ground-state cutoff. Thus $\Xi(C)\gtrsim n^{-2}$ gives a normalized compact physical child of energy $O(n^{1/3})$, and $\Xi(C)\gtrsim n^{-2/3}$ gives energy $O(n^{-1})$.

The actual anticommutator algebra proves the one-sided frequency estimate

$$
\boxed{\qquad
\frac{d\beta}{d\log r}
\ge-\frac98-3\sqrt{2\kappa r^3}
\quad\text{whenever }\beta(r)\ge-1.
\qquad}
\tag{4}
$$

For a proposed radius $R$, set

$$
L_R=\frac98+3\sqrt{2\kappa R^3},\qquad K_R=\sqrt{L_R}.
\tag{5}
$$

Suppose $\beta(0)>2K_R$, and let $r_c$ be its first downward crossing of $K_R$. If $r_c\le R$, then

$$
\boxed{\qquad B(R)\ge c_*\frac{r_c^2}{L_R},
\qquad c_*:=\frac{e^{-1}(1-e^{-1})^2}{16}>0.\qquad}
\tag{6}
$$

At $R=Cs$ with fixed $C>0$, $L_R=\Theta_C(d)$ and $K_R=\Theta_C(n)$. Combining (6) with the established balanced inner barrier gives

$$
r_c\ge R_*-O_C(n^{-1/6}),\qquad
R_*^3=\frac{(D-2)^2}{4\kappa}.
\tag{7}
$$

In particular, a crossing before any fixed $Cs$ automatically proves

$$
\boxed{\qquad
\Xi(C)\gtrsim_C n^{-2},\qquad
\lambda_{\rm cut}(Cs)=O_C(n^{1/3}).
\qquad}
\tag{8}
$$

The new estimate supplies the required interval of controlled density growth from a single descent; an independent interval hypothesis is unnecessary for the weak target. Neither (4) nor normalizability places $r_c$ below a fixed multiple of $s$. No such upper bound is claimed.

## Exact angular transport

Use the actual fixed-charge polar convention from [the angular transfer calculation](core-angular-transfer.md#convention), on the full angular space:

$$
\widetilde Q=-\frac{i}{\sqrt2}C_0
\left(\partial_r-\frac A r-r^2B_0\right),\qquad
A=A^*,\quad B_0=B_0^*,\quad
\{A+1,B_0\}=2F(\omega),\quad \|F(\omega)\|\le\kappa.
\tag{9}
$$

Here $B_0$ is the bounded cubic angular multiplier, not the radial resistance $B(R)$. No angular projection or angular-singlet replacement is made. The actual zero-charge equation says

$$
\Phi'=\left(\frac A r+r^2B_0\right)\Phi.
\tag{10}
$$

Analytic elliptic regularity and nonvanishing of the ground state give a finite Taylor order $k\ge0$ at the origin. Its nonzero leading homogeneous coefficient implies

$$
w(r)=a_n r^{\nu-1}(1+O_n(r)),\qquad
\nu=D+2k,\qquad
\beta(0)=\frac{\nu-1}{2},\qquad y(0)=\nu.
\tag{11}
$$

The radial norm is positive for $r>0$, as used in the preceding resistance theorem. All identities below are consequently classical away from zero. The leading Taylor expansion also makes the integrals from zero finite at each fixed rank.

Let

$$
h=f'/f,\qquad b=\langle v,B_0v\rangle,
\qquad T^2=\langle v,B_0^2v\rangle.
\tag{12}
$$

Since the drift in (10) is self-adjoint, $\langle v,v'\rangle=0$, including its imaginary part. If $\mathcal M=A/r+r^2B_0$, then

$$
h'=2\|(\mathcal M-h)v\|^2+\langle v,\mathcal M'v\rangle
=2G-\frac hr+3rb.
\tag{13}
$$

The resulting two exact scalar equations are

$$
\boxed{\quad
\beta'=2rG+3r^2b,\qquad
\frac{dy}{d\log r}=y(1+2\beta-y).
\quad}
\tag{14}
$$

The positive term $2rG$ records the radial variation of the entire angular and fermionic profile. Dropping it yields a lower frequency bound, which is the wrong direction for proving a downward crossing.

Equation (14) holds for each of the sixteen charges with the same $\beta$ and $G$. Therefore their angular expectations $\langle v,B_{0,\alpha}v\rangle$ are equal along the actual zero state. The convention in [the radial spinor calculation](radial-spinor-energy.md#coefficient-convention) gives

$$
B_{0,\alpha}=-\frac{2i}{r^3}c_\alpha B_{{\rm pot},\alpha},
\qquad
\frac{i}{r^2}\sum_{\alpha=1}^{16}c_\alpha B_{{\rm pot},\alpha}
=-F_{\rm rad}(X).
\tag{15}
$$

Consequently, with $\langle\cdot\rangle_r$ denoting the normalized angular expectation at radius $r$,

$$
b(r)=\frac1{8r}\langle F_{\rm rad}(X)\rangle_r,
\qquad
\boxed{\ \beta'=2rG+\frac38r\langle F_{\rm rad}(X)\rangle_r.\ }
\tag{16}
$$

This is the local signed version of the actual radial Ward identity. It retains the conditional expectation rather than replacing it by an unnormalized radial average.

## Controlled downward slope

The zero-charge equation gives

$$
Av=(\beta-r^3B_0)v+rv'.
\tag{17}
$$

Taking the expectation of the actual anticommutator in (9) and substituting (17) gives the exact identity

$$
r^3T^2=(\beta+1)b
+r\operatorname{Re}\langle v',B_0v\rangle
-\langle v,F(\omega)v\rangle.
\tag{18}
$$

When $\beta\ge-1$ and $b\le0$, Cauchy--Schwarz and Young's inequality imply

$$
\begin{aligned}
r^3T^2&\le r\sqrt G\,T+\kappa\\
&\le\frac{r^3}{2}T^2+\frac G{2r}+\kappa,
\end{aligned}
\qquad
T\le\frac{\sqrt G}{r^2}+\sqrt{\frac{2\kappa}{r^3}}.
\tag{19}
$$

Since $b\ge-T$, equation (14) now yields

$$
\begin{aligned}
\beta'
&\ge2rG-3r^2T\\
&\ge2rG-3\sqrt G-3\sqrt{2\kappa r}\\
&\ge-\frac9{8r}-3\sqrt{2\kappa r}.
\end{aligned}
\tag{20}
$$

For $b\ge0$, (14) already gives $\beta'\ge0$. These two cases prove (4). The gain over the direct bounded-multiplier estimate uses the actual relation between the kinetic angular operator, the interaction multiplier, and the Yukawa operator. It is not a scalar replacement of those operators.

At $R=Cs$, the identity $\kappa s^3=4\sqrt2d^2$ gives explicitly

$$
L_{Cs}=\frac98+3\sqrt{8\sqrt2C^3}\,d.
\tag{21}
$$

Thus $\beta(0)>2K_{Cs}$ holds for all sufficiently large ranks, regardless of its unknown Taylor order $k$.

## Descent produces an interval

Let $K=K_R\ge1$, and suppose its first crossing occurs at $r_c\le R$. The last previous point $a$ with $\beta(a)=2K$ exists by the initial value. On $(a,r_c)$ one has $K<\beta<2K$. Integrating (4) there gives

$$
K\le L_R\log(r_c/a),\qquad
\log(r_c/a)\ge\frac1K.
\tag{22}
$$

The interval $[a_0,r_c]$, where $a_0=r_ce^{-1/K}$, is therefore contained in $\{\beta\le2K\}$. Put $x=r_ce^{-1/(2K)}$. Since $d\log w/d\log r=2\beta\le4K$ on that interval,

$$
\begin{aligned}
M(x)&\ge\int_{a_0}^x w(t)\,dt
\ge\frac{xw(x)}{4K+1}
\left[1-e^{-(4K+1)/(2K)}\right],\\
\int_x^{r_c}\frac{dt}{w(t)}
&\ge\frac{x}{(4K-1)w(x)}
\left[1-e^{-(4K-1)/(2K)}\right].
\end{aligned}
\tag{23}
$$

Their product is a lower bound for $B(r_c)$. Using $K\ge1$, $x^2\ge e^{-1}r_c^2$, $16K^2-1\le16K^2$, and both bracketed terms at least $1-e^{-1}$ proves (6). No lower probability mass in this interval or in the full ball has been assumed; $w(x)$ cancels.

For completeness, the same interval mechanism can be expressed directly in terms of the cumulative growth. Let $z=1/y=M/(rw)$. From (14),

$$
\frac{dz}{d\log r}=1-(1+2\beta)z.
\tag{24}
$$

If $\beta\le(A-1)/2$ on $[a,b]$, then

$$
z(r)\ge\frac{1-(a/r)^A}{A},\qquad
y(r)\le\frac A{1-(a/r)^A}.
\tag{25}
$$

Thus a logarithmic interval of length $O(A^{-1})$ suffices to reduce the cumulative growth to $O(A)$, independently of its value at the beginning of the interval. Equation (22) supplies this interval at $A=O(n)$ in the actual model.

## Location forced by the inner barrier

The accepted balanced barrier from [the preceding compact-data calculation](binary-compact-charge-data.md) has

$$
a_*:=\frac{D-2}{2\sqrt2},\qquad
\lambda_1^D(r)\ge
\frac{a_*^2}{r^2}\left[1-(r/R_*)^3\right]_+^2.
\tag{26}
$$

Since radial ground cutoffs are admissible physical trials, $\lambda_1^D\le\lambda_{\rm cut}\le1/(2B)$. Therefore

$$
B(r)\le
\frac{r^2}{2a_*^2[1-(r/R_*)^3]^2}
\quad(0<r<R_*).
\tag{27}
$$

Apply the proof of (6) at $r_c$ and combine it with (27). It gives the explicit restriction

$$
\left[1-(r_c/R_*)^3\right]_+
\le\sqrt{\frac{L_R}{2c_*a_*^2}},\qquad
r_c\ge R_*\left[1-\sqrt{\frac{L_R}{2c_*a_*^2}}\right]_+^{1/3}.
\tag{28}
$$

For fixed $R=Cs$, the square root is $O_C(n^{-1})$, proving (7). Moreover

$$
\frac{R_*}{s}\longrightarrow
\rho_{\rm bal}=\left(\frac{81}{16\sqrt2}\right)^{1/3}>0.
\tag{29}
$$

Thus (6) supplies (8). This step uses an already established actual barrier; it does not presume a location for the ground-state radial mass.

## Necessary signed cancellation

The exact equations also identify what must cause the crossing. If $y$ first crosses downward through $K<\nu$ at $r_0$, then its derivative in (14) is nonpositive there, so $\beta(r_0)\le(K-1)/2$. Integrating the first equation of (14) from zero yields

$$
\boxed{\quad
-3\int_0^{r_0}t^2b(t)\,dt
\ge\frac{\nu-K}{2}+2\int_0^{r_0}tG(t)\,dt.
\quad}
\tag{30}
$$

Equivalently, by (16),

$$
-\frac38\int_0^{r_0}t\langle F_{\rm rad}(X)\rangle_t\,dt
\ge\frac{\nu-K}{2}+2\int_0^{r_0}tG(t)\,dt.
\tag{31}
$$

Availability requires such a cumulative-growth reduction. Indeed, if $y\ge K>2$ on $(0,R)$, then $M(t)\ge M(x)(t/x)^K$ for $t\ge x$, and $w(t)\ge KM(t)/t$. Consequently

$$
B(R)\le
\sup_{0<x<R}\frac{x^2}{K(K-2)}
\left[1-(x/R)^{K-2}\right]
=\frac{R^2}{K^2}\left(\frac2K\right)^{2/(K-2)}
\le\frac{R^2}{K^2}.
\tag{32}
$$

At fixed $R=Cs$, weak availability forces $y=O(n)$ somewhere, and strong availability forces $y=O(n^{1/3})$ somewhere. Both therefore require an order-$n^2$ negative signed interaction integral in (30), with the positive profile-variation integral added to the required cancellation. This is a necessary dynamical cancellation, not a lower bound proved here for the actual signed integral.

## Coupling-scaled limitation

The following comparison changes the coupling and is **not a counterexample to the canonical fixed-coupling BFSS problem**. Its purpose is to specify which available premises cannot locate the crossing on their own.

Write $Q_{n,g}=Q_{\rm kin}+gQ_{\rm pot}$ and $H_{n,g}=K+g^2V+gF$. For $0<g\le1$, the exact unitary dilation of the actual ground state is

$$
\Omega_{n,g}(X)=g^{D/6}\Omega_n(g^{1/3}X).
\tag{33}
$$

It is killed by all sixteen $Q_{n,g}$, has the same gauge and Spin(9) symmetry and uniqueness, and retains every fixed-rank moment property under dilation. The complete angular equations use $A$ and $gB_0$; all angular profile terms are retained. With $t=g^{1/3}$,

$$
w_{n,g}(r)=t\,w_n(tr),\qquad
M_{n,g}(r)=M_n(tr),\qquad
B_{n,g}(R)=t^{-2}B_n(tR).
\tag{34}
$$

Every upper Yukawa bound used with $\kappa_n$ remains valid, since $\|gF\|\le\kappa_n r$. The negative-weight bounds and global half-density derivative upper bound likewise persist, with their left sides decreased by the appropriate positive power of $t$. The actual signed radial Ward identity persists with $gF_{\rm rad}$. Thus this family preserves qualitative supersymmetry and the currently used common upper bounds, while changing the quantitative interaction strength.

For a pure radial power $w(r)=Ar^{\nu-1}$, direct optimization gives

$$
B_{\rm pow}(R)=\frac{R^2}{\nu^2}
\left(\frac2\nu\right)^{2/(\nu-2)}.
\tag{35}
$$

If $(1-\epsilon)Ar^{\nu-1}\le w(r)\le(1+\epsilon)Ar^{\nu-1}$ throughout $(0,R]$, then

$$
\frac{1-\epsilon}{1+\epsilon}B_{\rm pow}(R)
\le B(R)\le
\frac{1+\epsilon}{1-\epsilon}B_{\rm pow}(R).
\tag{36}
$$

For each rank, choose a Taylor radius $\delta_n>0$ at which (11) has relative error at most $\epsilon_n=1/n$. Choose

$$
0<t_n\le\min\left\{n^{-1},\frac{\delta_n}{ns_n}\right\},
\qquad g_n=t_n^3.
\tag{37}
$$

For every fixed $C$, all sufficiently large ranks have $t_nCs_n\le\delta_n$. Equations (34)--(36) therefore show, simultaneously for every fixed $C$,

$$
\boxed{\qquad
\Xi_{n,g_n}(C)
\le(1+o(1))\frac{C^2}{\nu_n^2}
\le(1+o(1))\frac{C^2}{D_n^2}
=O_C(n^{-4}).
\qquad}
\tag{38}
$$

The associated conditional radial cutoff cost is of order at least $n^{7/3}$, and the weak $n^{1/3}$ target fails for these conditional ground-state cutoffs. No claim about all trial states of the changed-coupling model is needed. Equation (38) rules out deriving canonical availability solely from qualitative zero-charge structure and estimates that remain uniform under these coupling decreases. A successful canonical proof must use the actual fixed interaction strength quantitatively, for example to locate the descent in (6) or the signed cancellation in (31).

## Remaining step

For every fixed rank and fixed positive level $K<\beta(0)$, a frequency crossing eventually occurs: if $\beta>K$ forever, then $f(r)\ge cr^K$ for large $r$, contradicting normalization. This argument contains no rank-uniform radius bound.

The new actual estimate (4) shows that, at a proposed fixed natural radius, entry into a level $K=O(n)$ automatically gives enough radial width for weak availability. The unresolved step is now the upper location of that entry. The global virial and signed radial identities currently give weighted averages; they do not bound the conditional signed integral in (31) from below before $Cs$.

For the strong $O(n^{-1})$ target, a level $K=O(n^{1/3})$ needs a logarithmic interval of length $O(n^{-1/3})$. The proved downward-slope control has size $O(n^2)$, and a descent through such a smaller level guarantees only length $O(n^{-5/3})$. Thus strong availability needs a longer actual interval or sharper information on the signed angular interaction and profile term. Neither is supplied by (4).

No compact natural-ball child datum is asserted unconditionally. The conditional binary lift from the preceding batch remains conditional, and no positive spectral atom has been produced or excluded.

The forty-sixth-batch [radial cancellation calculation](binary-radial-cancellation.md) derives normalized angular bounds at a first weak-frequency crossing and constructs a compact physical trial of energy $O(n^{1/3})$ by freezing that angular profile. These conclusions remain conditional on a crossing in a fixed natural-radius ball; a rank-uniform upper bound for its radius is still missing.
