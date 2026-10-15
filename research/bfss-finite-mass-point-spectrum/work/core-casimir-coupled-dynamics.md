# Coupled Yukawa moment and native counting

The full Yukawa spectrum gives a stronger native counting bound than replacing it by its lowest possible value on the entire Clifford module. Its exact fermionic heat factor is a product of hyperbolic cosines. The second, fourth, and sixth one-particle frequency moments couple this product to the actual quadratic matrix moments. Independently, a sharper integration of the complete color character improves the Gauss entropy saving from $N^2$ to $31N^2/25$, up to a polynomial factor. A physical heat-kernel inequality combines the two mechanisms without commuting the Yukawa operator through the color Casimir.

These are sixty-fifth-batch derivations, pending independent review. They retain the complete native Hamiltonian, both parities, all Clifford components, and the ordinary physical Dirichlet domain. The resulting count is still exponential in $N^2$. A uniform rank bound and a general low-radius mass gap remain open.

## Native normalization

Use the normalization of [the accepted native Casimir theorem](core-casimir-native-dynamics.md):

$$
d=N^2-1,\qquad n=9d,\qquad h=d^{-1},\qquad
\delta=(Nd)^{-1/2},\qquad m_N=hN^{-4/3},
\qquad H=-h^2\Delta+2U+2\Phi.
\tag{1}
$$

Here $U\ge0$. Let $\Omega\subset B_R\subset\mathbb R^n$ be a bounded gauge-invariant native open domain, and let $H_\Omega$ denote its full physical Dirichlet realization. Its form domain is the physical part of $H_0^1(\Omega;\mathcal F_N)$, where $\dim\mathcal F_N=2^{8d}$. Set $K_\Omega=-h^2\Delta_\Omega^D$ on that physical space. At fixed $N$, both potentials are bounded on $\Omega$, and the heat operators below are trace class. Zero extension and gauge averaging implement all domain comparisons; no regularity of the native boundary is required.

The canonical operator used in [the new quadratic purity barrier](core-quadratic-purity-barrier.md) is $H/2$. Thus a canonical cutoff $Em_N$ is the cutoff $2Em_N$ here. This fixed conversion applies to every use of that geometric observation below.

For $x=|y|>0$, write

$$
Q_y=\sum_{i=1}^9y_i^2,\qquad
Q=Q_y/x^2,\qquad p_j=\operatorname{Tr}Q^j,
\qquad \rho^2=\|Q\|,
\qquad Z=Np_2-1,\qquad W=N^2(p_3-p_2^2).
\tag{2}
$$

The matrices $y_i$ are traceless Hermitian and $\operatorname{Tr}Q_y=x^2$. All statements at $x=0$ below follow by continuity when relevant; normalized moment statements are only asserted at $x>0$.

## Actual frequency moment

Let

$$
A_y=\sum_i\operatorname{ad}_{y_i}\otimes\gamma^i,
\qquad \operatorname{spec}A_y=\{\pm\nu_j:1\le j\le8d\},
\qquad \nu_j\ge0.
\tag{3}
$$

Zero frequencies are included with multiplicity. This is the self-adjoint complex convention for the real antisymmetric one-particle fermion matrix. The corresponding Clifford spin lift diagonalizes as

$$
\Phi(y)\simeq\delta\sum_{j=1}^{8d}\nu_j
\left(n_j-\frac12\right),\qquad n_j\in\{0,1\}.
\tag{4}
$$

Indeed each real two-dimensional frequency block has spin lift $(i\nu_j/2)c_{2j-1}c_{2j}$ with $\{c_a,c_b\}=2\delta_{ab}$; introducing its complex fermion gives (4), up to a harmless exchange of occupied and empty states. No polarization is imposed on the Hamiltonian or on its physical states. The complete trace uses every occupation and both parities.

Put

$$
\mathcal G_y=\sum_{i,j}\bigl(\operatorname{Tr}y_iy_j\bigr)^2,
\qquad
\mathcal C_y=\sum_{i<j}\|[y_i,y_j]\|_{\rm HS}^2.
$$

The exact second and fourth positive-frequency moments are

$$
\boxed{\begin{aligned}
\sum_j\nu_j^2&=16Nx^2,\\
\sum_j\nu_j^4
&=16N\operatorname{Tr}Q_y^2+16x^4
+32\mathcal G_y+16N\mathcal C_y.
\end{aligned}}
\tag{5}
$$

Here is a direct derivation. On the full color matrix space, let $D_i=\operatorname{ad}_{y_i}$ and $B=\sum_iD_i^2$. The identity color direction is annihilated, so full-matrix traces equal adjoint traces for the positive powers in question. Clifford contraction gives

$$
\operatorname{Tr}A_y^2=32Nx^2,\qquad
\operatorname{Tr}A_y^4
=16\operatorname{Tr}B^2
-16\sum_{i<j}\operatorname{Tr}[D_i,D_j]^2.
\tag{6}
$$

Writing $L_A(X)=AX$ and $R_A(X)=XA$ yields

$$
B=L_{Q_y}+R_{Q_y}-2\sum_iL_{y_i}R_{y_i},\qquad
\operatorname{Tr}B^2
=2N\operatorname{Tr}Q_y^2+2x^4+4\mathcal G_y.
\tag{7}
$$

The mixed linear terms vanish because every $y_i$ is traceless. Also $[D_i,D_j]=\operatorname{ad}_{[y_i,y_j]}$, whose squared trace is $-2N\|[y_i,y_j]\|_{\rm HS}^2$. Taking half of each paired trace in (6) proves (5).

Normalize the squared frequencies to mean one:

$$
z_j=\frac{d\nu_j^2}{2Nx^2},\qquad
\frac1{8d}\sum_jz_j=1,\qquad
v_y:=\frac1{8d}\sum_j(z_j-1)^2.
$$

Equation (5) gives the exact identity

$$
\boxed{\quad
v_y=\frac d{N^2}
\left(1+\frac Z2+\frac{\mathcal G_y}{x^4}
+\frac{N\mathcal C_y}{2x^4}\right)-1.
\quad}
\tag{8}
$$

The spatial Gram matrix $(\operatorname{Tr}y_iy_j)_{i,j=1}^9$ is positive with trace $x^2$, so $\mathcal G_y\ge x^4/9$. In particular

$$
v_y\ge\frac d{N^2}\left(\frac{10}{9}+\frac Z2\right)-1,
\qquad
v_y\ge\frac1{18}+\frac d{2N^2}Z\quad(N\ge5).
\tag{9}
$$

The fixed spatial dimension thus forces a nonzero frequency-square variance even without a prescribed purity excess. The noncommutative scalar potential contributes through the additional nonnegative term in (8).

The third moment of the squared frequency also sees the moment $W$:

$$
\boxed{\begin{aligned}
\sum_j\nu_j^6
&\ge8\left(N\operatorname{Tr}Q_y^3
+3x^2\operatorname{Tr}Q_y^2+\frac{4x^6}{N}\right),\\
\frac1{8d}\sum_jz_j^3
&\ge\left(\frac d{N^2}\right)^2
\left(1+\frac{5Z+Z^2+W}{8}\right).
\end{aligned}}
\tag{10}
$$

For the proof, normalized partial trace over the sixteen-dimensional spin factor sends $A_y^2$ to $B$. Trace Jensen for the convex function $t^3$ gives $\operatorname{Tr}A_y^6\ge16\operatorname{Tr}B^3$. Next, normalized partial trace over the second color factor in (7) sends $B$ to $Q_y+x^2I/N$, because $\operatorname{Tr}y_i=0$. A second trace Jensen inequality gives

$$
\operatorname{Tr}B^3
\ge N\operatorname{Tr}(Q_y+x^2I/N)^3
=N\operatorname{Tr}Q_y^3+3x^2\operatorname{Tr}Q_y^2+4x^6/N.
\tag{11}
$$

These trace inequalities require no operator-convexity claim for $t^3$: diagonalize the partial trace, apply scalar Jensen to the diagonal matrix elements of the original positive operator, and sum. Dividing the paired trace and using $N^2p_3=(1+Z)^2+W$ proves (10).

## Full Clifford heat factor

Equation (4) gives the exact finite-dimensional identity

$$
\operatorname{Tr}_{\mathcal F_N}e^{-2\beta\Phi(y)}
=\prod_{j=1}^{8d}2\cosh(\beta\delta\nu_j).
\tag{12}
$$

For $s=\sqrt2\beta x/d$, the arguments are $s\sqrt{z_j}$. The function $f_s(z)=\log\cosh(s\sqrt z)$ is concave on $z\ge0$. Hence

$$
\boxed{\quad
\operatorname{Tr}_{\mathcal F_N}e^{-2\beta\Phi(y)}
\le\left[2\cosh\left(\frac{\sqrt2\beta x}{d}\right)\right]^{8d}
\le2^{8d}e^{8\beta^2x^2/d}.
\quad}
\tag{13}
$$

This retains the distribution of all occupied and empty fermion modes. Replacing $\Phi$ by $-4\sqrt2x$ would instead multiply the entire fermion dimension by $e^{8\sqrt2\beta x}$.

A strict version records the geometric moments. Suppose $0\le z_j\le L$, where necessarily $L\ge1$. Set

$$
k_s(L)=\min_{0\le z\le L}[-f_s''(z)]>0\quad(s>0).
$$

Since

$$
-f_s''(z)=\frac{s^4}{4}
\frac{\tanh w-w\operatorname{sech}^2w}{w^3},\qquad
w=s\sqrt z,
$$

with value $s^4/6$ at $z=0$, one has

$$
k_s(L)\ge
\frac{c_*s^4}{4(1+s^2L)^{3/2}},\qquad
c_*:=\min\left\{\frac23\operatorname{sech}^2(1)\tanh(1),
\tanh(1)-\operatorname{sech}^2(1)\right\}>0.
\tag{14}
$$

For $w\le1$, integrate $2w\operatorname{sech}^2w\tanh w$ and use $\tanh w\ge w\tanh1$; for $w\ge1$, the numerator is increasing and bounded below by its value at one. Strong concavity and the mean-one identity now give

$$
\boxed{\quad
\operatorname{Tr}_{\mathcal F_N}e^{-2\beta\Phi(y)}
\le[2\cosh s]^{8d}\exp[-4d\,k_s(L)v_y].
\quad}
\tag{15}
$$

The accepted actual frequency bound $\|A_y\|\le12x\rho$ permits

$$
L=72\frac dN\rho^2.
\tag{16}
$$

The third-moment bound can be used in the same expression. Since $\mathbb E z=1$,
$\mathbb E z^3-1=\mathbb E[(z-1)^2(z+2)]\le(L+2)v_y$. Thus, in addition to (9),

$$
v_y\ge\frac{
(d/N^2)^2\left(1+(5Z+Z^2+W)/8\right)-1}{L+2}.
\tag{17}
$$

The maximum of zero and the lower bounds (9), (17) is valid in (15). The $W$ term need not improve the fixed lower bound in (9) for every choice of constants; its content is the explicit additional constraint on the actual frequency distribution.

For a genuine domain in a fixed annulus $x_0<x<R$ with $\rho\le2a$, take $\beta=td$ with fixed $t>0$. Equations (9), (14), and (16) give a uniform factor in (15) of at most

$$
\exp\left[-\frac{c_{t,x_0,R}\,d}{(1+Na^2)^{3/2}}\right].
\tag{18}
$$

At $a\asymp N^{-1/3}$ this is $e^{-cN^{3/2}}$. On a genuinely available balanced domain $\rho\le M/\sqrt N$, it is $e^{-c_Md}$. These statements do not infer capture in a balanced cap. At a vanishing radial coordinate, the pointwise estimate (15) remains valid, but the fixed positive annular constant in (18) is not asserted.

The new scalar purity observation has output $Z>z_0$ or $W>\eta_0$, as well as $Z>\kappa N^{-1/3}$. Equations (9), (10), and (17) identify how those actual moment restrictions enter the fermion factor. Its output is not automatically a spectral space of a new domain. Applying a native count after that scalar observation still requires its genuine form-domain and mass-window transfer, with the factor-two normalization stated above.

## Stronger full color entropy

The complete color representation is
$\mathcal F_N=\bigwedge(\mathbb C^8\otimes\mathrm{ad}_{\mathbb C})$.
Let $D_N=\dim\mathcal F_N^{SU(N)}$. A new estimate is

$$
\boxed{\quad
D_N\le CN^3\,2^{8d}e^{-31N^2/25}.
\quad}
\tag{19}
$$

The proof below uses the complete nonnegative character; it cannot automatically be applied to a truncated high-Casimir character.

For Haar $g\in U(N)$, put $v=|\operatorname{Tr}g|^2/N^2$. The color character is scalar-unitary invariant, so its $U(N)$ and $SU(N)$ integrals coincide. If $e^{i\theta_i}$ are the fundamental eigenvalues, then

$$
\chi_F(g)=2^{8d}\prod_{i<j}
\cos^{16}\frac{\theta_i-\theta_j}{2}.
$$

Apply $\log(1-u)\le-u-u^2/2$ to $u=\sin^2((\theta_i-\theta_j)/2)$. The exact first two sums and a phase rotation give

$$
\begin{gathered}
\sum_{i<j}u_{ij}=\frac{N^2-|\operatorname{Tr}g|^2}{4},\qquad
\sum_{i<j}u_{ij}^2
=\frac{3N^2-4|\operatorname{Tr}g|^2+|\operatorname{Tr}g^2|^2}{16},\\
\frac{|\operatorname{Tr}g^2|^2}{N^2}\ge(2v-1)_+^2.
\end{gathered}
$$

The last inequality follows by making $\operatorname{Tr}g$ nonnegative real and applying Cauchy to the real eigenvalue parts. Consequently

$$
\chi_F(g)\le2^{8d}e^{-N^2\phi(v)},\qquad
\phi(v)=\frac{11}{4}-3v+\frac{(2v-1)_+^2}{4}.
\tag{20}
$$

Two Haar trace bounds suffice to integrate (20). Write $F(g)=\operatorname{Re}\operatorname{Tr}g$. Schur--Weyl decomposition and Haar phase invariance imply

$$
\mathbb E|\operatorname{Tr}g|^{2k}\le k!,\qquad
\mathbb Ee^{tF}\le e^{t^2/4}.
\tag{21}
$$

For the second bound, equip $U(N)$ with its trace-orthonormal Hermitian generator metric. Direct differentiation gives

$$
\Delta F=-NF,\qquad
|\nabla F|^2=\frac{N-\operatorname{Re}\operatorname{Tr}g^2}{2}
\le N-F^2/N.
\tag{22}
$$

If $\psi(t)=\log\mathbb Ee^{tF}$ and $m(t)=\psi'(t)$, integration by parts yields

$$
Nm(t)=t\mathbb E_t|\nabla F|^2
\le t\left(N-m(t)^2/N\right).
$$

Thus $m(Nz)/N\le r(z)$, where $z=r/(1-r^2)$. Integrating gives $\psi(Nz)\le N^2J(z)$ with

$$
J(z)=zr-I(r),\qquad I(r)=-\frac12\log(1-r^2).
$$

In particular, $r_0=2/\sqrt5$, $z_0=2\sqrt5$, and $J_0=4-\tfrac12\log5$ give
$\mathbb Ee^{Nz_0F}\le e^{N^2J_0}$. A phase net of $\lceil\pi N\rceil$ points has angular error $O(N^{-1})$ and bounded exponential cost in these two estimates. A union bound therefore gives, uniformly for $0\le v\le1$,

$$
\begin{aligned}
\mathbb P(|\operatorname{Tr}g|^2/N^2\ge v)&\le CN e^{-N^2v},\\
\mathbb P(|\operatorname{Tr}g|^2/N^2\ge v)&\le CN
e^{-N^2(2\sqrt{5v}-4+\frac12\log5)}.
\end{aligned}
\tag{23}
$$

Use the first exponent for $v\le4/5$ and the second for $v\ge4/5$, calling the resulting function $\mathcal I(v)$. Then

$$
\phi(v)+\mathcal I(v)\ge31/25.
\tag{24}
$$

For $v\le1/2$ the sum is $11/4-2v\ge7/4$. For $1/2\le v\le4/5$ it is $3-3v+v^2$, decreasing to $31/25$. On the remaining interval its derivative is $2v-4+\sqrt5/\sqrt v$, positive at $4/5$ and increasing. Its value at that endpoint is $11/25+\tfrac12\log5>31/25$.

Finally $\phi$ decreases and $-\phi'\le3$, so tail integration gives

$$
\mathbb Ee^{-N^2\phi(v)}
\le e^{-11N^2/4}+CN^3
\int_0^1e^{-N^2(\phi(v)+\mathcal I(v))}\,dv
\le CN^3e^{-31N^2/25}.
\tag{25}
$$

Integrating the actual character proves (19).

For $g_{N,l}=\dim(\mathcal H_l\otimes\mathcal F_N)^{SU(N)}$, the accepted full angular generating identity consequently obeys

$$
\begin{aligned}
\mathcal G_N(z):=\sum_{l\ge0}g_{N,l}z^l
&=(1-z^2)\int\frac{\chi_F(g)}{\det(I-z\operatorname{Ad}_g)^9}\,dg\\
&\le(1-z^2)(1-z)^{-n}\,CN^3\,2^{8d}e^{-31N^2/25},
\qquad0<z<1.
\end{aligned}
\tag{26}
$$

Both integrand factors are nonnegative, and the denominator is at least $(1-z)^n$. All matching nontrivial bosonic and fermionic representations remain included. Inserting (26) into the accepted free native comparison improves its counting exponent by $6d/25+O(\log N)$, without any balanced capture or high-Casimir support premise.

## Physical heat comparison with the full Yukawa operator

Let

$$
Z_G(\beta)=\operatorname{Tr}_{\rm phys}e^{-\beta K_\Omega},\qquad
k_\beta=(4\pi\beta h^2)^{-n/2}.
$$

For every $q\ge1$ and $\beta>0$, the following inequality keeps the full matrix potential:

$$
\boxed{\quad
\operatorname{Tr}_{\rm phys}e^{-\beta H_\Omega}
\le Z_G(\beta)^{1-1/q}
\left[
k_\beta\int_\Omega e^{-2q\beta U(y)}
\operatorname{Tr}_{\mathcal F_N}e^{-2q\beta\Phi(y)}\,dy
\right]^{1/q}.
\quad}
\tag{27}
$$

To prove it, first apply the Golden--Thompson inequality on the physical Hilbert space:

$$
\operatorname{Tr}_{\rm phys}e^{-\beta H_\Omega}
\le\operatorname{Tr}_{\rm phys}
\left(e^{-\beta K_\Omega}e^{-2\beta(U+\Phi)}\right).
\tag{28}
$$

The standard trace inequality is stated and proved in [Thompson, “Inequality with Applications in Statistical Mechanics”](https://www.math.cmu.edu/~af1p/Teaching/ATIRS/Papers/LRA/Thompson.pdf). Here its semibounded form follows by spectral approximation to the Dirichlet kinetic operator; the potential is bounded at each fixed $N$ and the kinetic heat operator is trace class.

Let $A_\beta(y)$ be the diagonal matrix kernel of the physical kinetic heat operator, considered in the unrestricted vector-valued space. The orthogonal Gauss projection commutes with the scalar kinetic operator. Consequently

$$
0\le A_\beta(y)\le k_\beta I_{\mathcal F_N},\qquad
\int_\Omega\operatorname{Tr}A_\beta(y)\,dy=Z_G(\beta).
\tag{29}
$$

The first assertion follows from positivity of the operator difference between unrestricted and physical heat operators, followed by the scalar Dirichlet heat-kernel bound. Diagonal evaluation can be obtained first with localized test functions, or directly from the interior heat kernels. It does not assert pointwise gauge-invariant fermion fibers.

For positive finite-dimensional $A,B$, scalar Hölder in the spectral measure of $B$ gives

$$
\operatorname{Tr}(AB)
\le(\operatorname{Tr}A)^{1-1/q}
(\operatorname{Tr}AB^q)^{1/q}.
$$

Apply this with $A=A_\beta(y)$ and $B=e^{-2\beta\Phi(y)}$, then use (29). A second Hölder inequality in $y$, with the scalar factor $e^{-2\beta U}$, proves (27). The case $q=1$ follows directly from (29). No joint diagonalization of $C_F$, $\Phi$, and the kinetic operator is used.

The actual native count at any $E\ge0$ satisfies

$$
\operatorname{rank}\mathbf1_{[0,E]}(H_\Omega)
\le e^{\beta E}\operatorname{Tr}_{\rm phys}e^{-\beta H_\Omega}.
\tag{30}
$$

Equations (12), (15), and (27) are therefore a direct interacting counting interface. The nonnegative scalar potential remains inside its integral and may improve the bound. Dropping it gives a weaker, explicit estimate without discarding a negative Yukawa term.

## Explicit Gauss kinetic factor

Zero extension compares $Z_G(\beta)$ with the full physical free Dirichlet heat trace on $B_R$. In degree $l$, radial unitary conjugation gives potential $h^2c_l/x^2$, where

$$
\alpha=(n-2)/2,\qquad c_l=(l+\alpha)^2-1/4.
$$

The transformed radial form lies in $H_0^1(0,R)$, so its $j$-th eigenvalue is at least $h^2[(\pi j/R)^2+c_l/R^2]$. Also, for every $\ell>0$,

$$
\begin{aligned}
\sum_{j\ge1}e^{-\beta h^2\pi^2j^2/R^2}
&\le\frac{R}{2h\sqrt{\pi\beta}},\\
e^{-\beta h^2c_l/R^2}
&\le\exp\left(\frac{\beta h^2}{4R^2}
+\frac{\ell^2R^2}{4\beta h^2}-\ell\alpha\right)e^{-\ell l}.
\end{aligned}
\tag{31}
$$

The second line is completion of the square in $l+\alpha$. Summing against (26) gives the finite-$N$ estimate

$$
\boxed{\begin{aligned}
Z_G(\beta)\le{}&
\frac{R}{2h\sqrt{\pi\beta}}\,
CN^3\,2^{8d}e^{-31N^2/25}\,
(1-e^{-2\ell})(1-e^{-\ell})^{-n}\\
&\times\exp\left(\frac{\beta h^2}{4R^2}
+\frac{\ell^2R^2}{4\beta h^2}-\frac{\ell(n-2)}2\right).
\end{aligned}}
\tag{32}
$$

This bound applies to any invariant native subdomain of the ball, including a nonproduct low-radius or moment domain. It is a trace on the complete physical space, not on a selected Fock sector.

## Explicit interacting exponent

Take $\beta=td$ with fixed $t>0$, $q\ge1$, and $\ell>0$. Define

$$
\begin{aligned}
S_G(t,\ell;R)
&=8\log2-\frac{31}{25}
+\frac{R^2\ell^2}{4t}-\frac92\ell
-9\log(1-e^{-\ell}),\\
S_B(t;R)&=\frac92\log\frac{eR^2}{18t},\\
S_F(qt;R)&=8\log\left[2\cosh(\sqrt2qtR)\right].
\end{aligned}
\tag{33}
$$

Using (13), $U\ge0$, the volume of $B_R$, and Stirling's formula in (27)--(32) gives, for $E=\Lambda m_N$ with fixed $\Lambda$,

$$
\boxed{\quad
\log\operatorname{rank}\mathbf1_{[0,E]}(H_\Omega)
\le d\left[
\left(1-\frac1q\right)S_G(t,\ell;R)
+\frac{S_B(t;R)+S_F(qt;R)}q
\right]+O(\log N).
\quad}
\tag{34}
$$

When the rank is zero the bound is interpreted through its exponential form. The term $\beta E=t\Lambda N^{-4/3}$ is absorbed in the remainder. All parameters in (34) are fixed as $N\to\infty$; their optimization is optional. At fixed $t$, the minimizing $\ell$ solves $\ell\tanh(\ell/2)=9t/R^2$.

For comparison, replacing the full Yukawa operator by its lowest uniform bound in the same heat calculation gives the exponent $S_G+8\sqrt2tR$. The difference between the new exponent in (34) and that expression is exactly

$$
\frac1q\left[
S_B-S_G+8\log(1+e^{-2\sqrt2qtR})
\right].
\tag{35}
$$

Thus (34) is strictly stronger whenever the displayed bracket is negative. It provides a concrete test for combining the Gauss saving with the actual occupation spectrum, rather than automatically assigning the worst Yukawa energy to every Fock state.

The case $q=1$ already gives a simple independent complete native bound. Writing $s=\sqrt2tR$, its exponent is

$$
\frac{27}{2}\log R+C(s),\qquad
C(s)=8\log(2\cosh s)+\frac92\log\frac{e}{9\sqrt2s}.
\tag{36}
$$

It may be minimized at the unique $s>0$ with $s\tanh s=9/16$. This case drops the Gauss saving but retains the full Yukawa frequency distribution. The minimum of this bound, (34), and the improved direct angular count from (26) is available. No assertion that one of them dominates for every outer radius is needed.

On a genuine annular low-radius domain, substitute the strict factor (18), with $qt$ in place of $t$, into (27). This improves the right side of (34) by

$$
-\frac{c_{q,t,x_0,R}}q\,
\frac{d}{(1+Na^2)^{3/2}}.
\tag{37}
$$

For a fixed balanced cap the improvement is a fixed multiple of $d$. At the critical radius it is a multiple of $N^{3/2}$. The pointwise version (15) also retains the sharper $Z,W$ dependence and the positive scalar potential inside the integral in (27); replacing all of those functions by their worst values is only the explicit corollary (34).

## Remaining issue

The actual native input is now restricted by three distinct mechanisms: the accepted high-Casimir graph observation, the new exact frequency-moment relations (8)--(10), and a full physical entropy bound that keeps the Yukawa occupation spectrum. The latter yields the strict color improvement (19), the complete interacting trace interface (27), and the explicit native bound (34). The argument does not compress the Hamiltonian to a color representation or discard its negative matrix potential.

The moment-domain observation from the quadratic purity barrier can supply genuine geometric restrictions after its actual form-domain transfer. Its purity floor alone does not force a fixed positive $Z$, and none of the arguments here supplies balanced-cap capture. The resulting counting exponents remain positive in the unresolved regimes; this work does not prove a uniform count or a general gap. Further progress would need a stronger evaluation of the actual potential and moment integral in (27), or another restriction on the surviving interacting space.

The unchanged representation, bandwidth, native-domain, and Casimir graph inputs are those of the linked sixty-fourth-batch note. The fourth/sixth moment calculations, strict Clifford heat factor, improved Haar character integration, and physical heat comparison above are the new work. The only external analytic source used is the linked original Golden--Thompson paper; the matrix, group, and counting calculations are displayed explicitly.

## Sixty-sixth-batch continuation

The sixty-sixth-batch [interaction continuation](core-casimir-potential-entropy.md) gives uniform full-Yukawa entropy and an actual quartic phase bound. A separate [full Casimir heat estimate](core-orbit-casimir-heat.md) supplies an allocated extensive angular penalty. Their complete costs enter the actual native comparison; the useful final sign remains unproved.
