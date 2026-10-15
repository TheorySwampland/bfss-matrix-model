# Native Casimir dynamics on the low-radius domain

The complete native Dirichlet low-energy space has exponentially little low fermionic Casimir content. This follows from the ordinary Hardy inequality, the actual Yukawa Casimir bandwidth, and a Sylvester equation between two separated spectral blocks. It does not require an interior constraint inherited from an original global spectral packet. A coordinate-independent Casimir filter is consequently exponentially close to the identity in the full native operator graph norm, including when the radius parameter is fixed. Its error on the native mass window is exponentially small, improving the generic $a^4/N^2$ matrix localization budget on this particular input space.

Two further native results are proved below: a joint angular/Casimir kinetic inequality and a complete physical counting bound with an exponential Gauss multiplicity saving. The counting bound still grows exponentially with $N^2$. None of these statements constructs a point eigenvalue or settles finite-mass accumulation. The new mathematical derivations are pending independent review.

## Native operator

Use the normalization and actual representation from [the accepted spectral transfer](core-casimir-spectral-transfer.md):

$$
d=N^2-1,\qquad n=9d,\qquad h=d^{-1},\qquad
m_N=hN^{-4/3},\qquad
L=-h^2\Delta_y+2\Phi(y)+2U(y),\qquad N\ge2.
\tag{1}
$$

Here $U\ge0$, the fermionic Hilbert space has dimension $2^{8d}$, and

$$
\|\Phi(y)\|\le4\sqrt2|y|.
\tag{2}
$$

Fix $0<x_0<x_1$ and $0<a\le a_0\le1$. Write

$$
x=|y|,\qquad \omega_i=y_i/x,\qquad
\rho^2=\left\|\sum_i\omega_i^2\right\|,\qquad r=x\rho,
\qquad
\Omega_a=\mathcal D\cap\{x_0<x<x_1,\ \rho<2a\},
\qquad R_a=2x_1a.
\tag{3}
$$

The optional domain $\mathcal D$ is invariant under the color group; it can be the original ordinary Dirichlet domain or the whole configuration space. Let $H=L_{\Omega_a}^{D}$ be the complete physical Dirichlet form realization on $\Omega_a$. Its domain is the physical subspace of $H_0^1(\Omega_a;\mathcal F_N)$. The form is the restriction, by zero extension, of the nonnegative full physical BFSS form, so $H\ge0$. All fermion components, both parities, and the original Spin(9) content are retained. No self-adjoint Dirichlet supercharge is assumed.

At each fixed $N$, both potentials are bounded on this bounded domain. With $K=-h^2\Delta_{\Omega_a}^{D}+2U$, the operator domain of $H=K+2\Phi$ equals that of $K$. The color Casimir $C_F$ acts only on the finite-dimensional fermionic factor. Its spectral projections commute with the color Gauss action, preserve the physical Dirichlet form and operator domains, and commute with $K$. These statements follow first on compactly supported smooth physical approximants and then by closure. Gauge averaging provides physical approximants. No smoothness of the level-set boundary $\rho=2a$ is required.

Zero extension to $\mathbb R^n$ and the ordinary Hardy inequality give

$$
K\ge-h^2\Delta_{\Omega_a}^{D}
\ge\frac{h^2(n-2)^2}{4x_1^2}
\ge\gamma:=\frac{625}{36x_1^2}>0.
\tag{4}
$$

The last constant is the minimum over $N\ge2$ of $(9-2/(N^2-1))^2/(4x_1^2)$. No lower bound on $U$ beyond nonnegativity enters this argument.

## Actual Casimir block

The accepted actual color representation is

$$
\mathcal F_N\cong\bigwedge(\mathbb C^8\otimes\mathrm{ad}_{\mathbb C}),
\qquad |\lambda_i|\le8(N-1),\qquad
c(\lambda)=\langle\lambda,\lambda+2\varrho\rangle,
\quad \varrho_i=(N+1-2i)/2.
\tag{5}
$$

This is a color representation statement; the chosen exterior polarization need not be Spin(9) invariant. The complete representation is used throughout. In the normalization $c(\mathrm{ad})=2N$, the accepted fiber estimate and actual bandwidth are

$$
\begin{aligned}
|\langle v,\Phi(y)v\rangle|
&\le\frac{\sqrt{960}\,r}{N}\|v\|\,\|C_F^{1/2}v\|,\\
\mathbf1_I(C_F)\Phi(y)\mathbf1_J(C_F)&=0
\quad\text{if }\operatorname{dist}(I,J)>q_N:=34N.
\end{aligned}
\tag{6}
$$

For provenance, the bandwidth in the accepted transfer comes from the actual adjoint tensor character of the coefficients of $\Phi$. A nonzero block from $V_\lambda$ to $V_\mu$ has $\mu-\lambda=e_i-e_j$ or zero; equation (5) then gives $|c(\mu)-c(\lambda)|\le34(N-1)+2\le34N$. All multiplicities are included.

Put $P_t=\mathbf1_{[0,t]}(C_F)$. On the native domain, equation (6) implies

$$
\|P_t\Phi P_t\|\le\frac{\sqrt{960}\,R_a\sqrt t}{N},
\qquad
P_t\Phi=P_t\Phi P_{t+q_N}.
\tag{7}
$$

Choose a fixed $\kappa>0$ sufficiently small that

$$
\beta:=2\sqrt{1920\kappa}\le\gamma/4,
\qquad T_a=\frac{\kappa N^2}{R_a^2},
\qquad E_0=\gamma/4,
\qquad \Pi_0=\mathbf1_{[0,E_0]}(H).
\tag{8}
$$

All constants below may depend on the fixed annulus, $a_0$, $\kappa$, and a fixed smooth filter profile, but not on $N$ or $a$. Empty domains or spectral spaces satisfy the assertions trivially.

For $t\le2T_a$, define the self-adjoint auxiliary diagonal block on $P_t\mathscr H_{\rm phys}(\Omega_a)$ by

$$
A_t=K\big|_{P_t\mathscr H_{\rm phys}}+2P_t\Phi P_t.
\quad\text{Then}\quad A_t\ge\gamma-\beta\ge3\gamma/4.
\tag{9}
$$

This block is used only to prove a statement about the full operator $H$. In particular, $\Pi_0$ is never replaced by a spectral projection of $A_t$.

## Sylvester estimate

Let $B=H|_{\operatorname{Ran}\Pi_0}$, so $0\le B\le E_0$, and regard $X_t=P_t\Pi_0$ as an operator from $\operatorname{Ran}\Pi_0$ to the $P_t$ physical space. Domain preservation above and the boundedness of $H\Pi_0$ imply that $A_tX_t$ is bounded. The exact full-operator equation is

$$
A_tX_t-X_tB
=-2P_t\Phi(P_{t+q_N}-P_t)\Pi_0=:Y_t.
\tag{10}
$$

For $t+q_N\le2T_a$, equations (7)--(9) give

$$
\|Y_t\|\le\beta\|P_{t+q_N}\Pi_0\|.
\tag{11}
$$

The separated spectra of $A_t$ and $B$ give the unique bounded solution

$$
X_t=\int_0^\infty e^{-sA_t}Y_t e^{sB}\,ds,
\qquad
\|X_t\|\le\frac2\gamma\|Y_t\|
\le\frac12\|P_{t+q_N}\Pi_0\|.
\tag{12}
$$

The integral converges in operator norm because the integrand is bounded by $e^{-s\gamma/2}\|Y_t\|$. Differentiating $e^{-sA_t}X_te^{sB}$ on the operator domain proves the integral identity; equivalently, it follows by the usual bounded spectral calculus approximation to $A_t$. This establishes a bound on the entire spectral space, without choosing an eigenbasis or assuming that $C_F$ commutes with $H$.

Start at $t=T_a+q_N$ and iterate (12) for

$$
J=\max\{0,\lfloor T_a/q_N\rfloor-1\}
\quad\text{steps}.\qquad
\|P_{T_a+q_N}\Pi_0\|
\le2^{-J}\le4e^{-c_0N/a^2},
\qquad
c_0=\frac{\kappa\log2}{136x_1^2}.
\tag{13}
$$

Every step obeys $t+q_N\le2T_a$. When $J=0$, the displayed bound remains true by the trivial norm bound one. The exponent uses $T_a/q_N=\kappa N/(136x_1^2a^2)$. This is the native low-Casimir exclusion estimate.

## Filter graph estimate

Choose a fixed smooth real function $0\le\zeta\le1$ with $\zeta(s)=0$ for $s\le1/2$ and $\zeta(s)=1$ for $s\ge1$. Define

$$
F_a=\zeta(C_F/T_a),\qquad \eta_{N,a}=e^{-c_0N/a^2}.
\tag{14}
$$

The filter is independent of $y$, commutes with the color and Spin(9) actions, preserves parity and the ordinary native domain, and has exact output support $C_F>T_a/2$. Equation (13) immediately gives

$$
\|(1-F_a)\Pi_0\|\le C\eta_{N,a},\qquad
0\le\|u\|^2-\|F_au\|^2\le C\eta_{N,a}^2\|u\|^2
\quad(u\in\operatorname{Ran}\Pi_0).
\tag{15}
$$

For the second inequality, use $0\le1-F_a^2\le P_{T_a}$. The actual bandwidth also implies the exact two-sided support identity

$$
[H,F_a]=2[\Phi,F_a]
=P_{T_a+q_N}[H,F_a]P_{T_a+q_N}.
\tag{16}
$$

Indeed a nonzero matrix element of this commutator has at least one endpoint at Casimir at most $T_a$; the other endpoint is at most $T_a+q_N$. By (2), its operator norm is bounded uniformly in $N,a$. Thus (13) implies $\|[H,F_a]\Pi_0\|\le C\eta_{N,a}$. Since $H\Pi_0=\Pi_0H\Pi_0$ and $\|H\Pi_0\|\le E_0$,

$$
H(1-F_a)\Pi_0
=(1-F_a)H\Pi_0+[H,1-F_a]\Pi_0.
\tag{17}
$$

Consequently the complete native graph estimate is

$$
\boxed{\quad
\|(1-F_a)\Pi_0\|
+\|H(1-F_a)\Pi_0\|
+\|H^{1/2}(1-F_a)\Pi_0\|
\le C\eta_{N,a}.
\quad}
\tag{18}
$$

The square-root term follows from $\|H^{1/2}v\|^2=\langle v,Hv\rangle\le\|v\|\|Hv\|$, using both previous bounds. Equation (18) is valid for fixed $a$, and also uniformly for any $N$-dependent $a\le a_0$. It depends on the actual native spectral input; it is not a graph estimate on an arbitrary bulk coefficient space.

The lower radial boundary $x_0$ has not been used in this proof. In fact, equations (4)--(22) hold on any gauge-invariant ordinary native Dirichlet domain $\Omega\subset B_{x_1}$ for which $r\le2x_1a$ almost everywhere, with the same constants. This includes a low-quadratic-radius ball domain. More generally, $\rho\le1$ follows from positivity and $\operatorname{Tr}\sum_i\omega_i^2=1$; thus any native domain in $B_{x_1}$ admits the choice $a=a_0=1$, giving a threshold of order $N^2$ and error $Ce^{-cN}$. The positive lower radial boundary is needed only for the later explicit full-annulus counting comparison.

## Native mass window

Let $\Pi_\varepsilon=\mathbf1_{[0,\varepsilon]}(H)$ with $0\le\varepsilon\le E_0$. For $u\in\operatorname{Ran}\Pi_\varepsilon$, the exact matrix IMS identity is

$$
q_H[F_au]
=\operatorname{Re}\langle Hu,F_a^2u\rangle
-\langle u,[F_a,[F_a,\Phi]]u\rangle.
\tag{19}
$$

There is no coordinate derivative term. The double commutator has both endpoints in $P_{T_a+q_N}$ by the same argument as (16), and its norm is uniformly bounded. Therefore

$$
\boxed{\begin{aligned}
\|F_au\|^2&\ge(1-C\eta_{N,a}^2)\|u\|^2,\\
q_H[F_au]&\le\bigl(\varepsilon\|F_a\Pi_\varepsilon\|^2
+C\eta_{N,a}^2\bigr)\|u\|^2
\le(\varepsilon+C\eta_{N,a}^2)\|u\|^2.
\end{aligned}}
\tag{20}
$$

For the spectral term in (19), compress $F_a^2$ back to $\operatorname{Ran}\Pi_\varepsilon$; its norm is $\|F_a\Pi_\varepsilon\|^2$, while $\|H\Pi_\varepsilon\|\le\varepsilon$. This proves (20) on the full spectral subspace, not only on individual eigenvectors.

In particular, for any fixed $\Lambda$ and sufficiently large $N$, the genuine native mass projection $\Pi_m=\mathbf1_{[0,\Lambda m_N]}(H)$ satisfies (18)--(20). Its raw image $F_a\operatorname{Ran}\Pi_m$ has the same ordinary spatial domain, exact support $C_F>T_a/2$, and a mass-order full BFSS form bound. The exponentially small error is $o(m_N)$ for all $a\le a_0$, including fixed $a$. The generic matrix cost $Ca^4/N^2$ from the accepted transfer is therefore unnecessary after the input has been matched to this actual native low-energy space. This does not remove the cost of establishing such a match for a different source.

An interface for arbitrary native form input is also available. Decomposing a form vector into $\Pi_0$ and $1-\Pi_0$ parts gives

$$
\|P_{T_a}v\|^2
\le C\eta_{N,a}^2\|v\|^2+\frac2{E_0}q_H[v].
\tag{21}
$$

Indeed $H\ge E_0(1-\Pi_0)$, and the low-energy part is controlled by (13). For every positive trace-class native form density $\Gamma$ with finite $\operatorname{Tr}(H\Gamma)$, this implies

$$
\operatorname{Tr}(P_{T_a}\Gamma)
\le C\eta_{N,a}^2\operatorname{Tr}\Gamma
+\frac2{E_0}\operatorname{Tr}(H\Gamma),
\qquad
\|(1-F_a)\Gamma^{1/2}\|_{\rm HS}^2
\le\operatorname{Tr}(P_{T_a}\Gamma).
\tag{22}
$$

No commutation between $\Gamma$ and $H$ is required. An unmatched external density does not satisfy this statement merely by having a formally similar energy expression; its columns must belong to the actual native form domain and its energy must be $q_H$.

## Angular Gauss coercivity

The following statements hold for every physical native form vector, without a low spectral hypothesis. Zero extend to the full annulus and decompose into spherical harmonics $\mathcal H_l$ in dimension $n$. As color representations,

$$
\mathcal H_l\subset\operatorname{Sym}^l(\mathbb C^9\otimes\mathrm{ad}_{\mathbb C})
\subset(\mathbb C^9\otimes\mathrm{ad}_{\mathbb C})^{\otimes l}.
\tag{23}
$$

A physical component pairs a fermion representation $V_\lambda$ with its dual in $\mathcal H_l$. Every weight of the latter is a sum of at most $l$ adjoint roots, each with coordinate $\ell^1$ norm two. The highest weight of the dual has the same $\ell^1$ norm as $\lambda$. Thus $\|\lambda\|_1\le2l$, and equation (5) gives

$$
c(\lambda)
\le\bigl(8(N-1)+(N-1)\bigr)\|\lambda\|_1
\le18(N-1)l.
\tag{24}
$$

Since the spherical Laplacian and $C_F$ commute, $l(l+n-2)$ is increasing in $l$, and all physical pairings obey (24), the exact angular form inequality is

$$
\boxed{\quad
-\Delta_{\mathbb S^{n-1}}\ge p_N(C_F),\qquad
p_N(c)=\frac{n-2}{18(N-1)}c
+\frac{c^2}{324(N-1)^2}.
\quad}
\tag{25}
$$

The zero-extended native vector is an angular Sobolev vector for almost every radius, even though $\Omega_a$ is not a product domain. Polar decomposition and the radial Hardy inequality therefore give

$$
h^2\|\nabla v\|^2
\ge h^2\|\partial_xv\|^2
+h^2\int x^{-2}\langle v,p_N(C_F)v\rangle\,dy
\ge\gamma\|v\|^2+\frac{h^2}{x_1^2}\langle v,p_N(C_F)v\rangle.
\tag{26}
$$

There is a complementary exact orbit estimate. If $\Lambda_y$ is the color-orbit inertia matrix, the Gauss equation specifies the orbit derivative as the fermion generator. Its least norm gradient has energy

$$
\mathcal E_{\rm orb}[v]
=h^2\int\langle\rho^{\rm F}v,\Lambda_y^+\rho^{\rm F}v\rangle\,dy
\ge\frac{h^2}{4}\int r^{-2}\langle v,C_Fv\rangle\,dy
\ge\frac{h^2}{4R_a^2}\langle v,C_Fv\rangle.
\tag{27}
$$

Here $\Lambda_y\le4r^2I$, and stabilizer directions annihilate a physical vector. The formula is applied almost everywhere on principal orbits and extended by physical form approximation. It assigns no separate derivative on a singular stratum. This energy is bounded by the ordinary angular kinetic energy. The angular contributions in (26) and (27) cannot be added; one may use either one or a convex combination. Both may be combined with the radial Hardy term.

For the full native Hamiltonian, (26) proves

$$
q_H[v]\ge
\gamma\|v\|^2+\frac{h^2}{x_1^2}\langle v,p_N(C_F)v\rangle
+2\int U|v|^2\,dy-8\sqrt2x_1\|v\|^2.
\tag{28}
$$

At $a=bN^{-1/3}$, the filtered sector has $C_F\gtrsim N^{8/3}$. The linear and quadratic angular contributions in (26) are respectively of order $N^{-1/3}$ and $N^{-2/3}$, whereas (27) gives order $N^{-2/3}$. These scales exceed $m_N$ but are below the available order-one negative Yukawa bound. Equation (28) consequently does not give an unconditional native mass gap. At $a\asymp N^{-1/2}$ the two angular contributions are order one; their constants and the Yukawa term still matter.

There is a precise conditional gap consequence. Define

$$
G_{N,a}=\gamma+
\max\left\{\frac{h^2}{x_1^2}p_N(T_a/2),
\frac{h^2T_a}{8R_a^2}\right\}-8\sqrt2x_1.
\tag{29}
$$

For large enough $N$ that $C\eta_{N,a}^2<1$, (20), (26), and (27) imply

$$
G_{N,a}>
\frac{\varepsilon+C\eta_{N,a}^2}{1-C\eta_{N,a}^2}
\quad\Longrightarrow\quad \Pi_\varepsilon=0.
\tag{30}
$$

This follows by applying the lower form bound to the nonzero vector $F_au$ for a hypothetical nonzero $u\in\operatorname{Ran}\Pi_\varepsilon$. No claim is made that the displayed inequality holds throughout the nonempty low-radius domain.

## Physical multiplicity

Define the complete physical angular multiplicity and the purely fermionic singlet dimension by

$$
g_{N,l}=\dim(\mathcal H_l\otimes\mathcal F_N)^{SU(N)},
\qquad D_N=\dim\mathcal F_N^{SU(N)}.
\tag{31}
$$

For $0<t<1$, exterior and symmetric character identities, harmonic decomposition, and Haar projection give the absolutely convergent identity

$$
\sum_{l\ge0}g_{N,l}t^l
=(1-t^2)\int_{SU(N)}
\frac{\det(I+\operatorname{Ad}_g)^8}
{\det(I-t\operatorname{Ad}_g)^9}\,dg.
\tag{32}
$$

Both factors in this integrand are nonnegative real numbers. Writing $e^{i\theta_i}$ for the fundamental eigenvalues of $g$ yields

$$
\begin{aligned}
\det(I+\operatorname{Ad}_g)^8
&=2^{8d}\prod_{i<j}\cos^{16}\!\left(\frac{\theta_i-\theta_j}{2}\right)
\le2^{8d}e^{-2(N^2-|\operatorname{Tr}g|^2)},\\
\det(I-t\operatorname{Ad}_g)
&=(1-t)^{N-1}\prod_{i<j}
\left((1-t)^2+4t\sin^2\frac{\theta_i-\theta_j}{2}\right)
\ge(1-t)^d.
\end{aligned}
\tag{33}
$$

The first inequality uses $\log(1-u)\le-u$ and $\sum_{i<j}\sin^2((\theta_i-\theta_j)/2)=(N^2-|\operatorname{Tr}g|^2)/4$.

Schur--Weyl decomposition gives

$$
\int_{SU(N)}|\operatorname{Tr}g|^{2k}\,dg
=\sum_{\lambda\vdash k,\ \ell(\lambda)\le N}(f^\lambda)^2
\le k!,\qquad
\int e^{\alpha|\operatorname{Tr}g|^2}\,dg\le(1-\alpha)^{-1}
\quad(0<\alpha<1).
\tag{34}
$$

The first identity is the usual $U(N)$ tensor decomposition; the integrand is scalar-unitary invariant, so its $SU(N)$ and $U(N)$ integrals coincide. The second assertion follows by expanding the exponential into nonnegative terms. In (33), replacing the coefficient $2$ by $\alpha=1-N^{-2}$ weakens the upper bound because $|\operatorname{Tr}g|^2\le N^2$. Integration gives

$$
\boxed{\quad
D_N\le2^{8d}N^2e^{-N^2+1}
=N^2e^{(8\log2-1)d}.
\quad}
\tag{35}
$$

The nonnegative character numerator allows the denominator estimate (33) inside (32). For every integer $J\ge0$,

$$
\boxed{\quad
\sum_{l=0}^Jg_{N,l}
\le(1-t^2)t^{-J}(1-t)^{-n}D_N
\le N^2e^{(8\log2-1)d}t^{-J}(1-t)^{-n},
\qquad 0<t<1.
\quad}
\tag{36}
$$

This does not restrict the fermions to singlets. Equation (32) includes every matching nontrivial bosonic and fermionic color representation. Positivity of the character integrand is the reason that $D_N$ can bound this complete multiplicity.

## Native count

Set

$$
E=\Lambda m_N,\qquad A=E+8\sqrt2x_1,\qquad B_0=x_1-x_0,
\qquad c_l=\left(l+\frac{n-2}{2}\right)^2-\frac14.
\tag{37}
$$

Since $U\ge0$ and $2\Phi\ge-8\sqrt2x_1$, min--max and zero extension bound the native count at energy $E$ by the complete physical free Dirichlet count on the full annulus at kinetic energy $A$. In angular degree $l$, radial unitary conjugation gives potential $h^2c_l/x^2$. Its $j$-th eigenvalue is at least $h^2((\pi j/B_0)^2+c_l/x_1^2)$. Hence

$$
\boxed{\quad
\operatorname{rank}\Pi_m
\le\sum_{l\ge0}g_{N,l}
\left\lfloor\frac{B_0}{\pi h}
\sqrt{\left(A-\frac{h^2c_l}{x_1^2}\right)_+}\right\rfloor.
\quad}
\tag{38}
$$

This finite bound counts the entire native spectral input. Define

$$
J_*=
\left\lfloor\sqrt{\frac{x_1^2A}{h^2}+\frac14-
\frac{\pi^2x_1^2}{B_0^2}}-\frac{n-2}{2}\right\rfloor,
\qquad R_*=
\left\lfloor\frac{B_0\sqrt A}{\pi h}\right\rfloor.
\tag{39}
$$

If the square root is not real or $J_*<0$, the sum in (38) is empty. Otherwise its right-hand side is at most $R_*\sum_{l=0}^{J_*}g_{N,l}$. For $J_*>0$, choose $t=J_* /(n+J_*)$ in (36), obtaining

$$
\boxed{\begin{aligned}
\operatorname{rank}\Pi_m\le R_*N^2\exp\biggl[
&(8\log2-1)d+n\log\left(1+\frac{J_*}{n}\right)\\
&+J_*\log\left(1+\frac n{J_*}\right)\biggr].
\end{aligned}}
\tag{40}
$$

For $J_*=0$, use $g_{N,0}=D_N$ directly. With $\tau_N=J_*/d>0$, the exponent in (40) is exactly

$$
d\left[8\log2-1+(9+\tau_N)\log(9+\tau_N)
-9\log9-\tau_N\log\tau_N\right].
\tag{41}
$$

For fixed $x_0,x_1,\Lambda$ with $\tau=x_1\sqrt{8\sqrt2x_1}-9/2>0$, equation (39) gives $J_*=\tau d+O(1)$. Then (41) may use $\tau$ in place of $\tau_N$ with $O(1)$ error, and the logarithm of the prefactor in (40) is $O(\log d)$. There is an $e^{-d+O(\log d)}$ saving against the corresponding unrestricted fermion-dimension and angular-multiplicity envelope. The remaining exponent is positive. This is not a uniform finite count, and no shrinking-volume gain in $a$ is claimed.

The actual high-Casimir image from (20) supplies an additional, rigorous counting restriction. Put

$$
E'=\frac{E+C\eta_{N,a}^2}{1-C\eta_{N,a}^2},\qquad
A'=E'+8\sqrt2x_1,\qquad
l_{\min}=\left\lfloor\frac{T_a}{36(N-1)}\right\rfloor+1.
\tag{42}
$$

For $C\eta_{N,a}^2<1$, $F_a$ is injective on $\operatorname{Ran}\Pi_m$, and its image has full form Rayleigh quotient at most $E'$. Equations (24) and its exact support $C_F>T_a/2$ force that image, after zero extension, into angular degrees $l\ge l_{\min}$. Min--max for the free annulus kinetic form restricted to $C_F>T_a/2$, followed by enlarging its multiplicity to $g_{N,l}$, therefore gives

$$
\operatorname{rank}\Pi_m
\le\sum_{l\ge l_{\min}}g_{N,l}
\left\lfloor\frac{B_0}{\pi h}
\sqrt{\left(A'-\frac{h^2c_l}{x_1^2}\right)_+}\right\rfloor.
\tag{43}
$$

The comparison restriction is only an auxiliary counting argument on the filtered image. The native Hamiltonian and its input remain the complete operator. At the critical radius $a\asymp N^{-1/3}$, the lower degree is of order $N^{5/3}$, while the free upper degree is generically of order $N^2$. Thus this restriction alone does not remove the exponential counting scale. If its lower degree exceeds the upper degree permitted by (39) with $A'$ in place of $A$, (43) does give a conditional native exclusion.

## Remaining issue

The principal completed result is (18): an actual native low-energy input satisfies exponentially strong Casimir filtering in norm and full operator graph norm. Equations (20) and (22) give respectively a mass-window and a finite-energy-density interface. No interior observation of the original global packet has been applied to a new boundary or a reduced bulk space.

The separate kinetic and representation arguments retain all Clifford components and the ordinary physical form domain. Their present counting conclusion is (40), with the further high-Casimir restriction (43). A uniform native count or an unconditional low-radius mass gap is still absent. The unresolved step is to combine native high-Casimir content with stronger control of the negative Yukawa contribution, or with a more restrictive actual Gauss geometry, without replacing the full Hamiltonian by a fermion compression.

The representation and fiber estimates (5)--(7) are the accepted input from the linked sixty-third-batch transfer. The Sylvester, graph, angular, and character-counting derivations above are the sixty-fourth-batch result. They use no original-packet constraint, external source, numerical calculation, or assumption about commuting spectral projectors for $H$ and $C_F$.

## Sixty-fifth-batch continuation

The sixty-fifth-batch continuation couples actual Yukawa frequency moments to a full native heat estimate and strengthens complete Gauss counting. The remaining count still does not imply a uniform rank bound. See the [new derivation](core-casimir-coupled-dynamics.md).
