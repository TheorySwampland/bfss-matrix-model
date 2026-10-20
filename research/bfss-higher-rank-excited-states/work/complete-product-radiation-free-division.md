# Complete product radiation-free division

Date: 2026-10-20. Batch: 060. Status: a uniform radiation-free division theorem for an arbitrary nonnegative child tensored with at least five free center dimensions, including fractional outer weights and physical charge-form sources. A conditional selected-product kernel theorem obtains the optical identity immediately and closes a five-half-power source bootstrap at every product energy. The complete SU(4) application still requires the actual matched source, reflected Gram identity and Fredholm realization. The unit [entry](../ENTRY.md) was read in full. These deductions await independent review.

This note keeps the entire child operator. It does not use a child limiting absorption principle, a child radiation-free division theorem, or a spatial moment of a child eigenvector. The elementary free estimate below is uniform in the scalar energy left after taking the child spectral decomposition.

## Product statement

Let $h\ge0$ be any self-adjoint operator on a separable Hilbert space $\mathscr H_{\rm c}$. Let

$$
\mathscr H=\mathscr H_{\rm c}\widehat\otimes L^2(\mathbb R^d_y),
\qquad
L=h+T_y,\qquad
T_y=-\frac12\Delta_y,\qquad
d\ge5,\qquad
r=\langle y\rangle.
\tag{1}
$$

Every child spectral component, including every atom, remains in (1). The tensor product can carry finite Clifford factors and a commuting physical exchange restriction.

The complete product weighted resolvent has the usual boundary realization for $s>1$:

$$
R_L^\pm(E):L^2_s(r)\longrightarrow L^2_{-s}(r),
\qquad E\ge0.
\tag{2}
$$

For $d=9$ this is the direct integral of the already established free critical estimate. More generally the free weighted estimate in $d\ge5$ gives (2). Only the boundary interpretation in (2), rather than any child resolvent boundary value, is used below.

For a Hilbert source $g$ with $r^2g\in L^2$, the following implication holds:

$$
\boxed{
\operatorname{Im}\langle g,R_L^+(E)g\rangle=0
\quad\Longrightarrow\quad
u=R_L^+(E)g\in D(L),
\qquad
\|u\|+\|Lu\|
\le C_{d,E_*}\|r^2g\|,
}
\tag{3}
$$

uniformly for $0\le E\le E_*$. The incoming statement follows by reflection. The two responses agree for such a source.

The unweighted Hilbert bound in (3) has a constant depending only on the free dimension and kinetic normalization. The dependence on $E_*$ is needed only for the operator graph, since $Lu=Eu+g$.

The condition in (3) is the actual positive optical pairing of the full product. No fiberwise radiation condition has to be imposed separately by hand.

## Uniform free division

Use the Fourier variable $k\in\mathbb R^d$ and write $r_k=|k|$. The needed free statement is

$$
\boxed{
F\in H^2(\mathbb R^d;\mathscr M),\quad
F|_{\{|k|=a\}}=0,\quad a>0
\quad\Longrightarrow\quad
\left\|\frac{F}{|k|^2-a^2}\right\|
\le C_d\|D_k^2F\|,
}
\tag{4}
$$

where $\mathscr M$ is any Hilbert multiplicity space. The constant is independent of $a$ and $\mathscr M$. The trace in (4) is the ordinary Sobolev trace; $H^2$ regularity is more than sufficient.

At $a=0$ there is no trace requirement:

$$
\left\|\frac{F}{|k|^2}\right\|
\le C_d\|D_k^2F\|.
\tag{5}
$$

For a closed scalar energy one likewise has

$$
\left\|\frac{F}{|k|^2+b^2}\right\|
\le C_d\|D_k^2F\|,
\qquad b\ge0.
\tag{6}
$$

The restriction $d\ge5$ is the one needed for the second-order Hardy, or Rellich, inequality at the origin.

Here is a proof with the uniformity in (4) explicit. Choose a fixed smooth radial $\chi_a(k)=\chi(|k|/a)$, supported in
$a/2<|k|<2a$, and equal to one on a smaller annulus containing $|k|=a$. On the support of $1-\chi_a$,

$$
\frac1{\bigl||k|^2-a^2\bigr|}
\le \frac C{|k|^2}.
\tag{7}
$$

The contribution of $(1-\chi_a)F$ is therefore controlled by (5).

For the near-sphere part, $|k|+a\asymp a$. For almost every angular variable, apply the one-dimensional Hardy inequality on each side of $r_k=a$ to $\chi_aF$, whose trace there is zero. The radial density is comparable to $a^{d-1}$ on this annulus. Hence

$$
\begin{aligned}
\left\|\frac{\chi_aF}{|k|^2-a^2}\right\|^2
&\le
C a^{-2}
\int_{a/2<|k|<2a}
|\nabla_k(\chi_aF)|^2\,dk
\\
&\le C\left(
\bigl\||k|^{-1}\nabla_kF\bigr\|^2
+
\bigl\||k|^{-2}F\bigr\|^2
\right).
\end{aligned}
\tag{8}
$$

The ordinary Hardy inequality applied to each component of $\nabla_kF$ and the Rellich inequality for $F$ give

$$
\bigl\||k|^{-1}\nabla_kF\bigr\|
+
\bigl\||k|^{-2}F\bigr\|
\le C_d\|D_k^2F\|.
\tag{9}
$$

This proves (4), uniformly as $a\downarrow0$ and as $a$ increases. Equations (5)–(6) follow directly from the second term in (9).

The same proof holds for Hilbert-valued functions: apply the scalar inequalities to finite-dimensional projections, sum squares, and pass to the limit. Smooth approximation in the Sobolev trace-zero subspace justifies the one-dimensional calculation for general $F\in H^2$.

The low-dimensional divergence that would occur in (5) is absent in the BFSS center dimensions nine, eighteen and twenty-seven.

## Optical zero in the child direct integral

Take a spectral representation of $h$,

$$
\mathscr H_{\rm c}
=\int^\oplus\mathscr M_\mu\,d\nu(\mu),
\qquad
h=\int^\oplus\mu\,d\nu(\mu).
\tag{10}
$$

It may have arbitrary spectral multiplicity and atoms. Fourier transform only in $y$, and write the source as $F_\mu(k)$.
The condition $r^2g\in L^2$ implies

$$
\int\|F_\mu\|_{H^2_k}^2\,d\nu(\mu)
\le C\|r^2g\|^2.
\tag{11}
$$

On an open fiber $\mu<E$, set $a_\mu=\sqrt{2(E-\mu)}$. Positivity of the upper resolvent jump gives

$$
\operatorname{Im}\langle g,R_L^+(E)g\rangle
=
\pi\int_{\mu<E}
a_\mu^{d-2}
\int_{S^{d-1}}
\|F_\mu(a_\mu\omega)\|_{\mathscr M_\mu}^2
\,d\omega\,d\nu(\mu).
\tag{12}
$$

The expression uses the Fourier convention in which the multiplier is
$|k|^2/2+\mu-E-i0$; a different unitary Fourier convention does not change the argument. The pairing is finite by (2) and $g\in L^2_2$.

If (12) vanishes, its nonnegative integrand vanishes for $\nu$-almost every open fiber:

$$
F_\mu|_{\{|k|=a_\mu\}}=0
\quad\text{for almost every }\mu<E.
\tag{13}
$$

At a threshold fiber $\mu=E$ the sphere has collapsed to the origin. No condition at that point is necessary: (5) supplies division. At $\mu>E$, equation (6) supplies division.

Apply (4) to (13), and (5)–(6) to the other fibers. The Fourier representative of the response is

$$
U_\mu(k)
=
\frac{F_\mu(k)}{|k|^2/2+\mu-E},
\tag{14}
$$

and

$$
\int\|U_\mu\|^2\,d\nu(\mu)
\le C_d\int\|D_k^2F_\mu\|^2\,d\nu(\mu)
\le C_d\|r^2g\|^2.
\tag{15}
$$

The delta-shell part of the outgoing response vanishes by (13). Thus (14) represents both boundary values, and proves their equality and the Hilbert part of (3).

For completeness, the vertical nonreal responses converge strongly in $L^2$ to (14). Their multipliers satisfy

$$
\left|
\frac{F_\mu(k)}
{|k|^2/2+\mu-E-i\eta}
\right|
\le
\left|
\frac{F_\mu(k)}
{|k|^2/2+\mu-E}
\right|,
\qquad\eta>0,
\tag{16}
$$

away from a null set. Equation (15) permits dominated convergence. The distributional identity
$(L-E)u=g$ now gives $u\in D(L)$ and the graph assertion of (3). No strong unweighted convergence is asserted for every tangential complex approach.

## Fractional outer division

The two-weight endpoint has a uniform interpolation that is useful before square integrability has been reached. For $1<A\le2$, the complete-product conclusion is

$$
\boxed{
g\in L^2_A(r),\qquad
\operatorname{Im}\langle g,R_L^+(E)g\rangle=0
\quad\Longrightarrow\quad
R_L^+(E)g\in L^2_{A-2}(r),
\qquad
\|R_L^+(E)g\|_{A-2}
\le C_{A,E_*}\|g\|_A .
}
\tag{16a}
$$

There is no loss in the exponent $A-2$. The statement includes every child atom and continuum and is uniform for $0\le E\le E_*$.

Interpolation must preserve the zero sphere trace. It is not enough to interpolate an estimate restricted to an unspecified energy-dependent source class. Construct one trace-killing projection for each shell as follows.

On the unit sphere let $\Lambda=(1-\Delta_{S^{d-1}})^{1/2}$. Choose an even Schwartz function $\psi$ with $\psi(0)=1$, and a smooth scalar collar cutoff $\eta$ equal to one near zero. Define the fixed trace extension

$$
(Ev)(1+t,\omega)=\eta(t)\psi(t\Lambda)v(\omega).
\tag{16b}
$$

Its support lies in a fixed annulus. Spherical spectral expansion gives, for the same operator $E$,

$$
E:H^{j-1/2}(S^{d-1})\longrightarrow H^j(\mathbb R^d),
\qquad j=1,2,
\qquad
\gamma_1E=1.
\tag{16c}
$$

For instance the radial integral for a spherical frequency $\ell$ has scale $\Lambda_\ell^{-1}$; $j$ total derivatives produce the weight $\Lambda_\ell^{2j-1}$. The use of an even smooth $\psi$ avoids the derivative jump of a two-sided exponential with $|t|$.

Dilate (16b) to radius $a>0$, obtaining $E_a$ and its trace $\gamma_a$. Set

$$
P_a=1-E_a\gamma_a.
\tag{16d}
$$

It kills the trace at $|k|=a$ and fixes every trace-zero function. The rescaled trace and extension bounds give

$$
\|D^j(E_a\gamma_aF)\|
\le
C_j\sum_{m=0}^j
a^{m-j}\|D^mF\|_{\{a/2<|k|<2a\}},
\qquad j=1,2.
\tag{16e}
$$

For $j=1$, Hardy controls the term $a^{-1}F$. For $j=2$, Hardy applied to $\nabla F$ and Rellich control $a^{-1}\nabla F$ and $a^{-2}F$. The analogous lower derivative estimates have only nonnegative powers of $a$ after those inequalities are used. Therefore, for each fixed $a_*<\infty$,

$$
\sup_{0<a\le a_*}\|P_a\|_{H^j\to H^j}<\infty,
\qquad j=1,2.
\tag{16f}
$$

This family is measurable in $a$ and acts componentwise on any Hilbert multiplicity space.

Let $\mathcal R_a^+$ denote multiplication by $(|k|^2-a^2-i0)^{-1}$. The free critical weighted estimate, expressed in the Fourier variable, gives the first endpoint below, and (4) gives the second:

$$
\mathcal R_a^+P_a:H^1\longrightarrow H^{-1},
\qquad
\mathcal R_a^+P_a:H^2\longrightarrow L^2,
\tag{16g}
$$

uniformly for $0<a\le a_*$. These are two bounds for the same operator on a compatible Sobolev scale. Interpolation yields

$$
\mathcal R_a^+P_a:H^A\longrightarrow H^{A-2},
\qquad 1\le A\le2.
\tag{16h}
$$

If $\gamma_aF=0$, then $P_aF=F$. At $a=0$ and on closed fibers the same interpolation uses the critical free estimate and (5)–(6), without a trace projection.

For $g\in L^2_A$, $A>1$, the optical pairing is defined by a boundary weight strictly between one and $A$. The sphere trace formula (12) remains valid with $F_\mu\in H^A$; Sobolev trace is available since $A>1/2$. Optical zero therefore gives (13). Apply (16h) on those fibers and the closed-fiber estimate on the rest, with $a_*\le\sqrt{2E_*}$. Since Fourier $H^A_k$ is the position-weighted space $L^2_A(y)$, the direct integral proves (16a).

## Physical form source

For the BFSS product, use one complete graded product charge $S$ with

$$
S^2=L=h+T_y.
\tag{17}
$$

For example $h=H_3$ with its actual child charge, and the center Clifford matrices anticommute with the graded child charge. Define the outer weighted form spaces

$$
\mathcal V_b^{\rm out}
=\{u:r^bu\in D(S)\},
\qquad
\mathcal Y_b^{\rm out}
=(\mathcal V_{-b}^{\rm out})^*.
\tag{18}
$$

The source-specific statement is

$$
\boxed{
g\in\mathcal Y_2^{\rm out},
\quad
\operatorname{Im}
\langle g,R_L^+(E)g\rangle=0
\quad\Longrightarrow\quad
R_L^+(E)g\in D(S),
\quad
\|R_L^+(E)g\|_{D(S)}
\le C_{E_*}\|g\|_{\mathcal Y_2^{\rm out}} .
}
\tag{19}
$$

The boundary pairing in (19) is the weighted form pairing. The product resolvent extends from $\mathcal Y_s^{\rm out}$ to $\mathcal V_{-s}^{\rm out}$ for $s>1$, by the Hilbert product estimate and a massive form normalization. Since $g$ has two weights, this interpretation is unambiguous.

One can prove (19) using a compact total-energy cutoff, without assuming a positive spatial moment of a general child vector. First represent

$$
g=g_0+Sg_1,
\qquad
r^2g_0,\ r^2g_1\in L^2,
\qquad
\|r^2g_0\|+\|r^2g_1\|
\le C\|g\|_{\mathcal Y_2^{\rm out}}.
\tag{20}
$$

Indeed $r^2g\in D(S)^*$ has an unweighted graph-dual representation
$f_0+Sf_1$. Move $r^{-2}$ through $S$ and use

$$
[S,r^{-2}]=O(r^{-3})
\tag{21}
$$

to obtain (20).

Choose $\chi\in C_c^\infty([0,\infty))$ equal to one on a neighborhood of the full target interval $[0,E_*]$. Set

$$
g_{\rm lo}=\chi(L)g.
\tag{22}
$$

The two operators $\chi(L)$ and $\chi(L)S$ map $L^2_2(r)$ boundedly into itself. This can be checked directly in (10) and the outer Fourier variables: the first is the multiplier
$\chi(\mu+|k|^2/2)$, and the second has the complete charge multiplier
$\chi(\mu+|k|^2/2)S_\mu(k)$. Their first two $k$ derivatives are uniformly bounded. The compact energy factor bounds both $|k|$ and the child charge magnitude $\sqrt\mu$, and $S_\mu(k)$ is affine in the center momentum. Thus

$$
\|r^2g_{\rm lo}\|
\le C_\chi\|g\|_{\mathcal Y_2^{\rm out}}.
\tag{23}
$$

All multiplier differences between the optical pairings of $g$ and $g_{\rm lo}$ are spectrally separated from $E$. They have real self-adjoint boundary forms. Therefore

$$
\operatorname{Im}
\langle g_{\rm lo},R_L^+(E)g_{\rm lo}\rangle
=
\operatorname{Im}\langle g,R_L^+(E)g\rangle=0.
\tag{24}
$$

Equations (3) and (23) give an $L^2$ low response. Its compact total-energy support gives its $D(S)$ norm as well.

The high response is already a bounded form inverse:

$$
R_L(E)(1-\chi(L)):
D(S)^*\longrightarrow D(S),
\tag{25}
$$

because

$$
\sup_{e\ge0}
\frac{(1+e)|1-\chi(e)|}{|e-E|}
<\infty
\tag{26}
$$

uniformly for $0\le E\le E_*$. Combining the low and high parts proves (19). The proof uses only the complete child spectral theorem, the graded product charge, and outer scalar commutators.

For an actual matrix-model product with total radius
$\varrho=(1+|B|^2+|y|^2)^{1/2}$, a source in the total-weight space $\mathcal Y_2(\varrho)$ belongs to $\mathcal Y_2^{\rm out}$. The dual embedding follows by multiplying a test vector by $r^2/\varrho^2$: this multiplier and its first physical derivative are bounded, and the scalar charge product rule preserves the form graph. Thus (19) also applies to such total-weight sources.

The theorem does not require positive internal weights on arbitrary spectral fibers. They are never extracted from (11).

The same proof gives the fractional graph version:

$$
\boxed{
g\in\mathcal Y_A^{\rm out},\quad
\operatorname{Im}\langle g,R_L^+(E)g\rangle=0
\quad\Longrightarrow\quad
R_L^+(E)g\in\mathcal V_{A-2}^{\rm out},
\qquad 1<A\le2 .
}
\tag{26a}
$$

Indeed the representation (20) works with $r^A$ in place of $r^2$, because $[S,r^{-A}]=O(r^{-A-1})$. The low-energy multipliers $\chi(L)$ and $\chi(L)S$ preserve $L^2_A$ by interpolation of their integer weighted bounds. Apply (16a) to the low source. A broader compact energy factor $\widetilde\chi(L)$, equal to one on the low support, satisfies $S\widetilde\chi(L):L^2_{A-2}\to L^2_{A-2}$; its weighted bound follows from the same multiplier calculus. Thus the low response has the graph in (26a). The high response belongs to the unweighted $D(S)$ by (25), hence to $\mathcal V_{A-2}^{\rm out}$. This proves (26a) without a fractional child resolvent assumption.

## Exact child return as principal

The preceding theorem has a direct application to the persistent child return in a deep $31$ row. This algebra is stated to identify the actual source to which the new division theorem applies, rather than to count an exact Woodbury identity as a new source estimate.

Factor the actual bounded child penalty as

$$
V_3=B_3B_3^*,\qquad
B_3:\mathscr K_3\longrightarrow\mathscr H_3,
\qquad
h_3=H_3+B_3B_3^*.
\tag{27}
$$

Here $\mathscr K_3$ contains the complete proper-opening coordinate family and the full finite reference border. It need not be finite dimensional. All physical cutoffs and any redundancy remain in $B_3$.

Tensor (27) with the outer center space, and suppress tensor identities. The exact child return principal is

$$
M_3(z)
=1-B_3^*(h_3+T_y-z)^{-1}B_3.
\tag{28}
$$

For nonreal $z$, its exact inverse is

$$
M_3(z)^{-1}
=1+B_3^*(H_3+T_y-z)^{-1}B_3.
\tag{29}
$$

Equations (28)–(29) preserve the entire $31$ child continuum and all persistent child terms. They do not expand an inner remainder into an outer source.

Because $B_3$ acts only on the child variables, it commutes with every outer position weight. The complete product estimate gives the weighted boundary kernel in (29) for outer weights $s>1$. This is a map $X_s^{\rm out}\to X_{-s}^{\rm out}$, not automatically an inverse bounded on $X_{-s}^{\rm out}$; products of two boundary kernels cannot be justified merely from their separate limiting absorption bounds. Moreover, if $f\in L^2_2(r;\mathscr K_3)$ and

$$
\operatorname{Im}\langle f,M_3^+(E)^{-1}f\rangle=0,
\tag{30}
$$

then the identity term in (29) has real pairing, so

$$
\operatorname{Im}
\langle B_3f,(H_3+T_y-E-i0)^{-1}B_3f\rangle=0.
\tag{31}
$$

Theorem (3) gives

$$
\begin{aligned}
u&=(H_3+T_y-E-i0)^{-1}B_3f
\in D(H_3+T_y),
\\
M_3^+(E)^{-1}f&=f+B_3^*u\in L^2,
\end{aligned}
\tag{32}
$$

with bounds by $\|r^2f\|$. This applies at any $E\ge0$, including inherited child thresholds and energies strictly above the product bottom. It requires no inverse or regularity theorem for an individual boundary fiber of the original child resolvent.

An unweighted coordinate graph beyond the last $L^2$ assertion would require the actual graph mapping of $B_3^*$ or the chosen massive coordinate normalization. It is not asserted merely from boundedness of $B_3$.

## Selected return realization

Put $N(z)=M_3(z)^{-1}$ for nonreal $z$ and use (29) to define its weighted boundary kernel. For $s\ge1$ the critical product bound gives

$$
\|r^{-s}N(z)r^{-s}\|
\le 1+C_s\|B_3\|^2.
\tag{32a}
$$

For $s>1$ the upper and lower kernels are separately norm continuous on compact total-energy intervals.

There is no high-outer-momentum singularity hidden in this principal. After outer Fourier transform, if $|p|^2/2\ge E+\delta$, then

$$
N(E,p)
=1+B_3^*(H_3+|p|^2/2-E)^{-1}B_3\ge1.
\tag{32b}
$$

Its inverse $M_3(E,p)$ is a bounded positive operator. For large $|p|$,

$$
\partial_p^\alpha(N(E,p)-1)
=O(|p|^{-2-|\alpha|})
\tag{32c}
$$

in operator norm, uniformly for $E$ in a compact interval. These statements follow from the positive child spectral theorem; no commutation of $B_3$ with $H_3$ is required.

A concrete preconditioned boundary return can therefore be defined if the actual remaining coupling $\mathcal E^\pm(E)$ satisfies

$$
\mathcal E^\pm(E):
X_{-s}^{\rm out}\longrightarrow X_s^{\rm out}.
\tag{32d}
$$

Its operator on the selected space is

$$
\boxed{
\mathcal A^\pm(E)
=1-N^\pm(E)\mathcal E^\pm(E)
\quad\hbox{on }X_{-s}^{\rm out}.
}
\tag{32e}
$$

The product in (32e) is legitimate by its displayed source and output spaces. An outer gain $\nu=5/2$ permits $1<s<5/4$. When its annular support placement supplies the corresponding weighted tail estimate, the exterior norm is $O(R^{2s-\nu})$.

Fredholmness of (32e) additionally requires compactness of its spatially truncated correction. The sufficient concrete condition is that the truncated operators $N^\pm\mathcal E^\pm$ be compact and converge to the full correction in norm. Outer decay by itself does not imply this. For example, with $H_3=0$ on $\ell^2$, $B_3=1$, and $\mathcal E=m(y)\otimes1_{\ell^2}$ for a nonzero smooth compactly supported $m$, the correction has infinite internal multiplicity and is not compact despite arbitrary outer decay.

For an actual BFSS row, the cut cone can make an outer bounded region into a bounded child-and-outer region before a nonlocal factor is applied. Local elliptic regularity and the actual source's derivative order may then give compactness. That physical support and smoothing calculation is a separate requirement; a nonlocal model factor is not assigned the support of the original cutoff.

Finally, equivalence of (32e) with the physical coupled return must come from the exact nonreal reconstruction identity and its admitted boundary limit. The notation $N=M_3^{-1}$ in the nonreal half-plane alone does not prove that equivalence on weighted boundary spaces.

## Selected product kernel

The fractional estimate closes an optical-first argument at any product energy, without first assigning a real pairing to the indefinite kinetic form.

Let the coordinate product be $L_0=h+T_y$, with complete child $h\ge0$. Write its outer weighted charge spaces as $\mathcal C_b$ and their duals as $\mathcal Z_b=(\mathcal C_{-b})^*$. Let the physical regular reference have the admitted boundary inverse

$$
G^\pm(E):\mathcal Y_t\longrightarrow\mathcal D_{-t},
\qquad t=\frac34,
\tag{33}
$$

and the already established physical radiation-free division for sources in $\mathcal Y_{A_*}$, where $A_*=17/8$.

Keep the complete finite border and put $x=(f,c)$. Suppose the actual selected return has the exact reflected form

$$
\begin{pmatrix}(L_0-E)f\\0\end{pmatrix}
+
\mathcal A_{\rm loc}x
-
\mathfrak F^*G^\pm(E)\mathfrak F x=0.
\tag{34}
$$

Here $\mathcal A_{\rm loc}$ is Hermitian on the true initial weighted pairing, including every local Gram term, overlap term and finite block. In particular an unmatched IMS term or a singular independent-row Gram cannot simply be omitted to obtain (34).

The source maps required below, with $p=5/2$, are

$$
\begin{aligned}
\mathfrak F:\mathcal C_b\oplus\mathbb C^m
&\longrightarrow
\mathcal Y_{\min\{b+p,A_*\}},
\\
(\mathfrak F^*v)_{\rm o}
&\in\mathcal Z_{\min\{b+p,A_*\}},
\qquad v\in\mathcal D_b,
\\
(\mathcal A_{\rm loc}x)_{\rm o}
&\in\mathcal Z_{\min\{b+p,A_*\}}.
\end{aligned}
\tag{35}
$$

The finite-column and finite-row pairings have the corresponding bounded extensions. The subscript ${\rm o}$ means the coordinate-product row. Bounds (35) are hypotheses about the actual assembled return, not deductions from an outer decay coefficient alone.

Set

$$
\Phi=\mathfrak F x,\qquad
v^\pm=G^\pm(E)\Phi,\qquad
k=-(\mathcal A_{\rm loc}x)_{\rm o}
+(\mathfrak F^*v^\pm)_{\rm o}.
\tag{36}
$$

The selected boundary condition is

$$
f=R_{L_0}^\pm(E)k.
\tag{37}
$$

It is part of the return realization. An arbitrary weighted distributional solution of $(L_0-E)f=k$ is not substituted for (37).

Start with

$$
f\in\mathcal C_{-s},
\qquad s=\frac98.
\tag{38}
$$

Equations (33)–(36) give

$$
\Phi\in\mathcal Y_{11/8},\qquad
v^\pm\in\mathcal D_{-3/4},\qquad
k\in\mathcal Z_{11/8}.
\tag{39}
$$

All optical pairings already exist: $11/8>s$, and $11/8>t$. The local form is bounded and real on the initial class by its hypothesis and $p>2s$. No unweighted kinetic pairing has been used.

Use the convention that the inner product is linear in the second argument. Pair the full equation (34), including its lower finite row, with $x$. Hermiticity gives

$$
\operatorname{Im}\langle f,k\rangle
=
\operatorname{Im}\langle\Phi,G^+(E)\Phi\rangle
\ge0.
\tag{40}
$$

On the other hand (37) gives

$$
\operatorname{Im}\langle f,k\rangle
=
-\operatorname{Im}\langle k,R_{L_0}^+(E)k\rangle
\le0.
\tag{41}
$$

Consequently

$$
\boxed{
\operatorname{Im}\langle\Phi,G^\pm(E)\Phi\rangle=0,
\qquad
\operatorname{Im}\langle k,R_{L_0}^\pm(E)k\rangle=0.
}
\tag{42}
$$

The incoming signs reverse together and give the same conclusion. This is a comparison of two positive optical forms. It avoids the divergent real term $-E\|\xi_Rf\|^2$ that obstructs copying the bottom-energy kinetic argument at $E>0$.

Apply the fractional graph division (26a) to (39) and (42). It gives

$$
f\in\mathcal C_{-5/8}.
\tag{43}
$$

The actual sources are the same distributions, now with better weights. Substitution into (35)–(36) improves $k$ to

$$
k\in\mathcal Z_{\min\{15/8,\,5/2-3/4,\,17/8\}}
=\mathcal Z_{7/4}.
\tag{44}
$$

Its optical zero in (42) persists. A second application of (26a) yields

$$
f\in\mathcal C_{-1/4}.
\tag{45}
$$

Now

$$
\Phi\in
\mathcal Y_{\min\{5/2-1/4,\,17/8\}}
=\mathcal Y_{17/8}.
\tag{46}
$$

The physical reference radiation-free theorem, applied to (42) and (46), gives $v^\pm\in\mathcal D_0$. Returning to (36) therefore gives

$$
k\in\mathcal Z_{17/8}\subset\mathcal Z_2.
\tag{47}
$$

The weight-two product graph theorem (19) finally gives

$$
\boxed{f\in\mathcal C_0,\qquad v^\pm\in\mathcal D_0.}
\tag{48}
$$

Thus any exact physical reconstruction from these coordinates by the admitted dressed column maps belongs to the unweighted physical charge domain. Its exact homogeneous form equation identifies an actual physical eigenvector. If the reconstruction also has the usual extraction identity, it is injective. The standard vertical-resolvent converse uses bounded physical extraction and the same source maps and does not require a preliminary positive moment of a parent eigenvector.

The argument includes a full child continuum, positive child thresholds, and energies strictly above the selected product bottom. It does not require a fractional radiation-free theorem for the physical reference: only the product uses (26a); the physical reference is invoked once the actual source reaches $17/8>2$.

## Global requirement

Equations (34)–(37) are the specific conditions that a full SU(4) matched return must still provide. The theorem closes its optical and square-integrability step; it does not construct its exact global Gram, source map, or compact Fredholm realization.

There is no conversion of an inner-scale error $L^{-5/2}$ into an outer-scale error $R^{-5/2}$ when $L\ll R$. The purpose of (28) is to keep that complete child dynamics in the principal operator. The remaining physical comparison must produce its own outer source, match the comparable-scale seam, and control the exact coordinate Gram.

Outer weights alone also do not make a product direct integral compact when the child coordinate remains unrestricted. A global Fredholm realization still needs the actual conic support, total or mixed spatial weights, local elliptic compactness, and a comparison across the matched interface.

The established advance is the complete-product division theorem, including the exact fractional gain (16a), its graph version (26a), and the immediate two-optical-form kernel argument (40)–(48). They remove the above-bottom product division and preliminary-weight barriers under an actual reflected return, while leaving its global physical construction explicit.
