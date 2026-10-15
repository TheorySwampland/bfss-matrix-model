# Bounded current resolvent flux

Date: 2026-10-16. Batch: 053. Status: an exact source and outgoing-flux calculation closes the direct reuse of the degree-five first-moment current as a uniform resolvent estimate. It does not obstruct a limiting absorption principle obtained with a different current. The unit [ENTRY](../ENTRY.md) was read in full. The accepted [SU(4) first-moment theorem](su4-global-current-first-moment.md) is used as starting evidence and is not reviewed here.

## Result

The bounded family used in that theorem has an exact outer plateau

$$
A_N=\tfrac12(a_N(r)e_r\cdot p+p\cdot a_N(r)e_r),
\qquad a_N(r)=\frac{r^4}{(1+r/N)^4}.
\tag{1}
$$

An irrelevant fixed plateau normalization has been set to one. Its positive current controls a weighted derivative energy of size $r^3|\nabla u|^2$ and a mass term of size $h_Nr|u|^2$, where $h_N=(1+r/N)^{-4}$. The exact resolvent identity contains $2\varepsilon\langle u,A_Nu\rangle$. This term is an outgoing flux. It does not tend to zero when $\varepsilon\downarrow0$ at fixed $N$, and it cannot be absorbed with a fixed coefficient less than one uniformly in $N$.

The obstruction already occurs for the free principal product, with no extraction, gluing, or comparison error. The same current has sharp dual source exponent $5/2$. Thus the established first-moment pairing does not by itself become a symmetric weighted LAP estimate with exponent near $1/2$ or $1$.

## Exact source

Inner products are conjugate-linear in their first argument. Let $K=S^2$ be a complete product Hamiltonian, with $S=S^*$, and let

$$
(K-E-i\varepsilon)u=g,\qquad h=Su,
\qquad \varepsilon>0.
$$

The two charge equations are $Su=h$ and $Sh=(E+i\varepsilon)u+g$. For any fixed $N$, the exact current identity is

$$
\boxed{
\langle u,i[K,A_N]u\rangle
=2\operatorname{Re}i\langle g,A_Nu\rangle
+2\varepsilon\langle u,A_Nu\rangle.
}
\tag{2}
$$

There is no differentiated source $Sg$ in (2). The last term is real because $A_N$ is symmetric. Bounded coefficients justify the usual form closure at fixed $N$; they do not make the last term uniformly small as $N$ varies.

The actual extracted equation has the same term. To display its source without assuming a new global current domain, let $H=\mathsf Q^2$ be the physical Hamiltonian and let $L_a$ be an extraction on a common form core. Write its exact charge defect as

$$
\mathfrak r_a=S_aL_a-L_a\mathsf Q.
$$

For $(H-E-i\varepsilon)\psi=g$, define

$$
\begin{aligned}
u_a&=L_a\psi,& v_a&=L_a\mathsf Q\psi,\\
F_a&=\mathfrak r_a\psi,&
G_a&=L_ag+\mathfrak r_a\mathsf Q\psi.
\end{aligned}
\tag{3}
$$

Then $S_au_a=v_a+F_a$ and $S_av_a=(E+i\varepsilon)u_a+G_a$. With $D_{a,N}=i[S_a,A_{a,N}]$, the full two-column identity is

$$
\begin{aligned}
\mathcal C_{a,N}[u_a]
={}&2\varepsilon\langle u_a,A_{a,N}u_a\rangle\\
&+2\operatorname{Re}i\left(
\langle G_a,A_{a,N}u_a\rangle
-\langle A_{a,N}v_a,F_a\rangle\right)
+2\operatorname{Re}\langle F_a,D_{a,N}u_a\rangle.
\end{aligned}
\tag{4}
$$

Thus the new physical source is exactly $L_ag$ in the second column, while the absorptive contribution remains. The retained child is its complete operator in these equations; no continuous child component is discarded. Bounds for the defects on arbitrary resolvent vectors remain part of the separate full-domain construction. Even setting every defect to zero leaves the obstruction below.

## Sharp dual source scale

The established [bounded source estimate](bounded-binary-cluster-current.md#current-and-source-domain) gives

$$
|\langle g,A_Nu\rangle|
\le C\|r^{5/2}g\|\,\mathcal E_N[u]^{1/2}
\tag{5}
$$

outside a fixed inner ball. The exponent $5/2$ is sharp for this direct pairing with the same positive energy. Indeed, take a normalized smooth test $u_R$ supported on an annulus $r\asymp R$, in a fixed angular cone, with a fixed nonzero radial momentum component. Choose $N\ge R^2$. The leading coefficients in (1) and its Hessian give

$$
\|r^{-s}A_Nu_R\|^2\asymp R^{8-2s},
\qquad
\mathcal E_N[u_R]\asymp R^3.
\tag{6}
$$

For example, use $u_R(y)=R^{-9/2}\chi(y/R)e^{ik y_1}$ with $k\ne0$ and $\chi$ supported where $1<|y|<2$ and $y_1/|y|>1/2$. Derivatives of $\chi$ and the scalar part of $A_N$ have lower order. Therefore a bound $\|r^{-s}A_Nu\|^2\le C\mathcal E_N[u]$ uniform in $R,N$ requires $s\ge5/2$. This is a statement about this multiplier and pairing, not a lower bound on the weight exponent of every possible LAP.

## Exact outgoing test

Take the exact free center operator $T=-\Delta_{\mathbb R^9}/2$. This is already one of the product principal operators to which the bounded outer construction applies. Put

$$
k_\varepsilon=\sqrt{2(E+i\varepsilon)}
=k_R+i\eta,\qquad
k_R\eta=\varepsilon,\qquad k=\sqrt{2E}>0.
$$

There is an exact outgoing radial solution on $r>0$ of the form

$$
v_\varepsilon(r)=r^{-4}e^{ik_\varepsilon r}
P((k_\varepsilon r)^{-1}),\qquad
P(z)=1+6iz-15z^2-15iz^3,
\tag{7}
$$

Indeed, removing the radial half density reduces the equation to $f''+(k_\varepsilon^2-12/r^2)f=0$, and substitution of $f=e^{ik_\varepsilon r}P((k_\varepsilon r)^{-1})$ verifies it directly. Let $\chi$ vanish near zero and equal one beyond a fixed radius, and set

$$
u_\varepsilon=\chi v_\varepsilon,
\qquad
g_\varepsilon=(T-E-i\varepsilon)u_\varepsilon.
\tag{8}
$$

The source is supported in one fixed annulus, is uniformly smooth as $\varepsilon\downarrow0$, and converges there. For $\varepsilon>0$, $u_\varepsilon\in D(T)$ and is exactly the resolvent applied to $g_\varepsilon$. Every fixed polynomially weighted source norm is bounded. Its source pairing in (2) is bounded uniformly in both $N$ and small $\varepsilon$, since $A_N$ and its needed coefficients are uniformly bounded on that fixed annulus.

Let $\omega_8$ denote the area of the unit sphere. The leading outgoing flux is

$$
\langle u_\varepsilon,A_Nu_\varepsilon\rangle
\sim \omega_8 k_R\int^\infty a_N(r)e^{-2\eta r}\,dr.
\tag{9}
$$

Here the difference comes from the fixed cutoff and the inverse-radius terms of $P$; those terms do not affect either leading limit below. The real expectation in (9) can also be read directly as $\int a_N\operatorname{Im}(\overline u\,\partial_ru)\,dy$.

At fixed $N$, $a_N(r)\to N^4$ at infinity. Using $\varepsilon=k_R\eta$ in (9) gives the exact limit

$$
\boxed{
\lim_{\varepsilon\downarrow0}
2\varepsilon\langle u_\varepsilon,A_Nu_\varepsilon\rangle
=\omega_8 k^2N^4.
}
\tag{10}
$$

Consequently (2) gives
$\lim_{\varepsilon\downarrow0}\mathcal C_N[u_\varepsilon]
=\omega_8k^2N^4+O(1)$ as $N\to\infty$, with the $O(1)$ supplied by the compact source pairing. There is no uniform bound on this positive current energy as the cutoff is removed.

If $N\to\infty$ first at fixed $\varepsilon>0$, the field tends to $a(r)=r^4$. Since $\int_0^\infty r^4e^{-2\eta r}\,dr=3/(4\eta^5)$, the opposite regime is

$$
\boxed{
2\varepsilon\langle u_\varepsilon,A_\infty u_\varepsilon\rangle
\sim\frac32\omega_8 k^2\eta^{-4}
\sim\frac32\omega_8 k^6\varepsilon^{-4}.
}
\tag{11}
$$

The positive kinetic current has exactly the same leading term: $a'(r)=4r^3$, so its leading radial integral is $4\omega_8k^2\int r^3e^{-2\eta r}\,dr=(3/2)\omega_8k^2\eta^{-4}$. The absorptive term pays the escaping flux; it is not an error that this identity can absorb away.

## Order of limit

Both unnormalized iterated energies diverge. A precise noncommutation statement uses the actual finite-$N$ flux
$\mathcal F_{N,\varepsilon}=2\varepsilon\langle u_\varepsilon,A_Nu_\varepsilon\rangle$:

$$
\lim_{N\to\infty}\lim_{\varepsilon\downarrow0}
\frac{\mathcal F_{N,\varepsilon}}{N^4}
=\omega_8k^2,
\qquad
\lim_{\varepsilon\downarrow0}\lim_{N\to\infty}
\frac{\mathcal F_{N,\varepsilon}}{N^4}=0.
\tag{12}
$$

For the second order, the flux has a finite limit as $N\to\infty$ at each fixed positive $\varepsilon$, before division by $N^4$. Thus taking the real boundary at fixed $N$ does not supply a bound uniform in $N$, while taking the current limit first gives the divergence in (11). In particular, no estimate $|\mathcal F_{N,\varepsilon}|\le\theta\mathcal E_N[u_\varepsilon]+C\|\langle r\rangle^sg_\varepsilon\|^2$ with one $\theta<1$ can hold uniformly for this family: (2) and its bounded source term make the ratio of flux to positive current tend to one.

This does not contradict the usual weighted behavior of an outgoing wave. For this very family,

$$
\sup_{0<\varepsilon\le\varepsilon_0}
\|\langle r\rangle^{-s}u_\varepsilon\|<\infty
\quad\text{for every }s>1/2,
\tag{13}
$$

because its exterior radial density is comparable to $e^{-2\eta r}\,dr$ and $\int_1^\infty r^{-2s}\,dr<\infty$. The degree-five current energy diverges even though these ordinary LAP-weighted norms stay bounded. Equation (13) concerns this explicit test family, not a proof of a full operator LAP.

## Scope

The two-column supersymmetry identity extends algebraically to resolvent sources without differentiating the external source. Its new absorptive term prevents direct reuse of the accepted first-moment argument as a uniform resolvent bound. Neither deletion of a complete child continuum nor a different order of the two limits removes the free outgoing example. A current with a different spatial scale, or an estimate that explicitly subtracts outgoing flux, requires a separate calculation. The full-domain quadratic-gauge current and its localized Dini estimate remain independent tasks; this note supplies no substitute abstract criterion and makes no claim that the physical reduced LAP fails.
