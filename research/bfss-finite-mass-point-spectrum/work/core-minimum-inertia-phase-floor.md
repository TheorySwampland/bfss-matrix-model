# A spatial floor for the minimum-inertia heat comparison

Batch-94 update: the [orbital Ward bound](core-orbit-ward-character.md) and [full-inertia determinant](core-full-inertia-determinant.md) use the actual complete displacement, so they are outside the scalar least-inertia family excluded below. The [adaptive block theorem](core-adaptive-block-inertia.md) supplies an integrated spectral gain with the full flag-volume cost. The present comparison floor remains valid at its original scope; no global physical heat or source-capacity conclusion is reversed.

## Result and scope

The new joint thermal and displacement comparison has a rigorous positive extensive floor on a genuine positive-volume scalar patch. The obstruction is specific: replacing the complete orbit inertia by its smallest positive eigenvalue loses the stiff directions near an almost commuting Pauli tuple. Typical perturbations open soft directions while retaining a controlled quartic energy, full fermion pressure and spatial volume.

The theorem below includes the batch-93 spectral clipping and retained-spectrum moment bounds, the earlier norm and mixedness bounds, and Hölder combinations of their power-character estimates. Their parameters may be optimized pointwise. For an explicit patch at any fixed radius $x\ge100$, every fixed native time and harmonic parameter still give a lower exponent at least $1/10$ for the value of this upper comparison.

This is not a lower bound for physical heat. A proper color-compressed heat is covered only along the comparison route that first enlarges to the full Fock domain. The theorem does not apply to the exact gauge integral with its full displacement, a stronger estimate retaining the inertia spectrum, or a source mask that removes the constructed neighborhood. In particular it makes no assertion that the moderate-radius native well has the same obstruction. These batch-93 derivations await independent review.

## The comparison being tested

Use $d=N^2-1$, $h=d^{-1}$ and the full fermion space. At native time $t>0$ and harmonic parameter $\ell\ge0$ define

$$
\begin{gathered}
k_{t,\ell}=\left(\frac{\ell d}{4\pi t\sinh\ell}\right)^{9d/2},\qquad
H_{t,\ell}(r)=\frac{\ell(\ell-2\tanh(\ell/2))}{4t}r^2,\\
Z_F(y,t)=\operatorname{Tr}e^{-2td\Phi(y)},\qquad
b_y=\frac{\ell d\lambda_y}{4tN\sinh\ell},
\end{gathered}
\tag{1}
$$

where $\lambda_y$ is the smallest positive inertia eigenvalue for an irreducible tuple. A smaller certified lower bound may replace it. Continuous limits define the formulas at $\ell=0$. The scalar Haar integral is

$$
J_N(c)=\int_{U(N)}e^{-c(N^2-|\operatorname{Tr}g|^2)}\,dg.
\tag{2}
$$

Let $W_N(y;t,\ell)$ be the minimum of the applicable scalar majorants specified next. The value of the resulting physical heat upper comparison on a domain $D$ is

$$
\boxed{
\mathcal C_N(t,\ell;D)
=k_{t,\ell}\int_D
e^{d[H_{t,\ell}(|y|)-2tU(y)]}
Z_F(y,t)W_N(y;t,\ell)\,dy.
}
\tag{3}
$$

Almost every tuple is irreducible, which suffices for this integral. The original physical Dirichlet heat, and an ordinary constant-color compression after full-Fock form enlargement, are bounded above by (3), as in [the joint displacement theorem](core-orbit-displacement-phase.md). All actual scalar and Yukawa factors remain in (3).

## A common lower bound on the scalar majorant

Let $M_y=\operatorname{Tr}_{\mathbb R^{16}}(I+K_y^2)$ be the actual spin-averaged mixedness matrix on the adjoint space, so $0\preceq M_y\preceq16I$. The strongest scalar clipping family in [the invariant-moment theorem](core-thermal-invariant-moment.md#the-actual-gaussian-character-and-spectral-clipping) is

$$
W_N^{\rm clip}(b,M)
=\inf_{0\le\lambda\le2}
\exp\!\left[\operatorname{Tr}(\lambda I-M/8)_+\right]
J_N(b+\lambda).
\tag{4}
$$

Every prefactor is at least one and $J_N$ is decreasing. Consequently

$$
\boxed{W_N^{\rm clip}(b,M)\ge J_N(b+2).}
\tag{5}
$$

The same lower bound holds for the retained-spectrum alternative. Indeed, if $c_1,\ldots,c_d\in[0,2]$ are the eigenvalues of the clipped comparison matrix and $\overline c=d^{-1}\sum_jc_j$, that alternative equals

$$
\frac1d\sum_{j=1}^d
e^{d(c_j-\overline c)}J_N(b+c_j)
\ge J_N(b+2)\frac1d\sum_j e^{d(c_j-\overline c)}
\ge J_N(b+2).
\tag{6}
$$

For the power-character family with exponent $p>1$, the corresponding cap is $2p$. Thus each thermal majorant supplied by those two moment constructions is at least $J_N(2p)$. Combining it with displacement by Hölder cannot evade (5), since

$$
\boxed{
J_N(2p)^{1/p}J_N(bp')^{1/p'}\ge J_N(b+2),
\qquad p'=\frac p{p-1}.
}
\tag{7}
$$

This is ordinary Hölder applied to the scalar random variable $e^{-(N^2-|\operatorname{Tr}g|^2)}$. More generally, distributing a total displacement coefficient $b$ over several such Hölder factors gives the same conclusion.

The earlier norm-covariance family is $J_N(b+2a_y)$ with $0\le a_y\le1$, so it also obeys (5). The earlier concentration/Hölder bound has thermal base $e^{-T_y/128}$, $T_y\le16d$. For $N\ge2$, the elementary Haar moment bound gives

$$
J_N(2p)\le J_N(2)
\le\frac43e^{-N^2/4}\le e^{-d/8}\le e^{-T_y/128}.
\tag{8}
$$

Equation (7) therefore covers that bound as well. We may take the minimum of all these displayed comparisons, including their pointwise parameter optimizations and weaker radius-only specializations, and still have the exact common floor

$$
\boxed{W_N(y;t,\ell)\ge J_N(b_y+2).}
\tag{9}
$$

This is a lower bound on the *value of an upper estimate*. It is not a lower estimate for the actual thermal character. The full matrix orientation or the full orbital displacement can contain information absent from this scalar family.

## The genuine scalar patch

Take even $N=2m\ge4$. Fix $x\ge100$ and choose positive $a,b$ so that the actual Pauli tuple

$$
y_1^0=\frac a{\sqrt N}\sigma_3\otimes I_m,
\qquad y_2^0=\frac b{\sqrt N}\sigma_1\otimes I_m,
\qquad y_i^0=0\quad(i\ge3)
\tag{10}
$$

has $a^2+b^2=x^2$ and $a^2b^2=N^2/(2d)$. Thus $|y^0|=x$, $U(y^0)=1$, and $\|\sum_i(y_i^0)^2\|^{1/2}=x/\sqrt N$. Choose $a\ge b$; at large $x$ this is an anisotropic member of the same exact Pauli family.

Put

$$
\eta_0=\frac9{4\sqrt x},\qquad
M_x=x+21\eta_0,\qquad
U_x=2+\frac92x+\frac{729}{64x^2}.
\tag{11}
$$

Use the gauge-invariant open native domain

$$
\boxed{
D_{N,x}=\left\{
x-2\eta_0<|y|<x+2\eta_0,\quad
\sum_i y_i^2<\frac{M_x^2}{N}I,\quad
\frac12<U(y)<U_x
\right\}.
}
\tag{12}
$$

This is an ordinary bounded scalar patch with a fixed native matrix cap. Its physical Dirichlet realization is the original form restricted to this domain. It is not a finite matrix truncation or an imposed fermion state. Moreover the accepted color barrier has $F(c)=81/4+c/2+c^2/324$ and $0\le c\le24$, whereas throughout (12)

$$
2|y|^2U(y)>(x-2\eta_0)^2>F(24).
\tag{13}
$$

Thus the scalar/high-color observation does not discard this patch. A common low-color deletion may still be imposed; the present obstruction concerns its full-Fock enlargement route. Additional source masks, moment gates or a finer selected subdomain are not assumed to contain (12).

## Soft inertia opened by the perturbation

For even $N=2m\ge4$, the exact Pauli commutant contains the traceless Hermitian subspace

$$
\mathfrak h_0=
\{I_2\otimes A/\sqrt2:\ A=A^*,\ \operatorname{Tr}_mA=0\},
\qquad q=\dim\mathfrak h_0=m^2-1.
\tag{14}
$$

For an orthonormal basis $t_\alpha$ of this space, its adjoint Casimir on the complete matrix space is

$$
\sum_{\alpha=1}^q
\operatorname{ad}_{t_\alpha}^*\operatorname{ad}_{t_\alpha}
=m\Pi,
\qquad0\preceq\Pi\preceq I.
\tag{15}
$$

Indeed the normalization contributes $1/2$ to the ordinary $SU(m)$ adjoint Casimir $2m$. The projection $\Pi$ selects the four Pauli components whose $m\times m$ factor is traceless.

For $y=y^0+z$, every $t_\alpha$ commutes with the anchor. The variational principle and (15) therefore prove the deterministic estimate

$$
\boxed{
\lambda_y\le\frac1q\sum_\alpha
\sum_i\|[t_\alpha,z_i]\|_{\rm HS}^2
\le\frac{m}{m^2-1}|z|^2,
\qquad
b_y\le\frac{d}{8t(m^2-1)}|z|^2.
}
\tag{16}
$$

Here $y$ is irreducible; then its smallest positive inertia eigenvalue is the minimum on the full traceless space. The inequality $\ell/\sinh\ell\le1$ was used in the second bound. Generic perturbations are irreducible, but (16) makes their new soft directions explicit. The large anchor radius does not provide a lower bound for those directions.

## Full-volume perturbation with the actual quartic coefficient

Fix $\eta>0$ for the moment. Let the $9d$ real traceless Hermitian coordinates of $z$ be independent centered Gaussians with variance $\sigma^2=\eta^2/(9d)$. The exact expectation is

$$
\boxed{
\mathbb E U(y^0+z)
=1+\frac89x^2\eta^2+\frac49\eta^4.
}
\tag{17}
$$

To check it, the adjoint Casimir gives $\mathbb E\operatorname{ad}_{z_i}^2=2N\sigma^2I$. Each fixed $y_i^0$ meets eight independent perturbation matrices, so the mixed quadratic term contributes $8d\sigma^2x^2=(8/9)x^2\eta^2$. Each of the thirty-six perturbation pairs has expected commutator norm squared $2Nd\sigma^4$, giving $36d^2\sigma^4=(4/9)\eta^4$. Odd terms and the mixed expectation of two independent perturbations vanish. The anchor contribution is exactly one.

For fixed $x,\eta$, the quartic in (17) concentrates in probability as $N\to\infty$. A short proof uses the Gaussian Poincaré inequality and the accepted derivative bound

$$
|\nabla U(y)|^2\le16\frac dN
\left\|\sum_i y_i^2\right\|U(y).
\tag{18}
$$

A fixed sphere net and the scalar Gaussian tail give uniformly bounded moments of $\sqrt N\,\|\sum_i z_i^2\|^{1/2}/\eta$. The same elementary estimate gives $\|\sum_i z_i^2\|^{1/2}\le20\eta/\sqrt N$ with probability tending to one. Combining these moment bounds with $U(y)\le2(d/N)\|\sum_i y_i^2\||y|^2$ bounds $\mathbb E|\nabla U|^2$ by a constant depending only on $x,\eta$. Hence $\operatorname{Var}U\le\sigma^2\mathbb E|\nabla U|^2=O_{x,\eta}(d^{-1})$. The Gaussian Poincaré inequality here follows directly by the Hermite expansion, or integration by parts; no random spectral hypothesis is used.

The radius also concentrates at $|z|=\eta$. Therefore there are measurable typical sets $E_{N,\eta}$ with Gaussian probability tending to one such that, uniformly on them,

$$
\begin{gathered}
|z|=\eta+o(1),\qquad
\left\|\sum_i z_i^2\right\|^{1/2}\le\frac{20\eta}{\sqrt N},\\
U(y^0+z)=1+\frac89x^2\eta^2+\frac49\eta^4+o(1),\\
\liminf_N\frac1d\log\left[
\left(\frac d{4\pi t}\right)^{9d/2}
\operatorname{Vol}(E_{N,\eta})\right]
\ge\frac92\log\frac{e\eta^2}{18t}.
\end{gathered}
\tag{19}
$$

For the volume bound, additionally require $|z|^2\ge(1-\varepsilon_N)\eta^2$ with $\varepsilon_N\downarrow0$ slowly. The Gaussian density there is at most $(2\pi\sigma^2)^{-9d/2}e^{-9d(1-\varepsilon_N)/2}$. Dividing the probability of the typical set by that upper density gives (19). Thus the spatial volume is paid at its full $9d$-dimensional scale.

Irreducible tuples have full Lebesgue measure in these sets. One direct argument is that nontrivial simultaneous commutants are the rank-deficient locus of the linear commutator map, hence an algebraic null set: a diagonal matrix with distinct entries and a second matrix with all off-diagonal entries nonzero give an explicit scalar-commutant example. Removing that null set does not alter (19).

For $0<\eta\le\eta_0$, the translated typical set lies in $D_{N,x}$ for all sufficiently large $N$. The strict margins in (11)--(12), the operator-row triangle inequality and (17) prove this containment. No assertion that a chosen source occupies the set is needed for a lower bound on the value of (3).

## The full fermion factor and harmonic cost

The accepted exact Pauli trace gives

$$
Z_F(y^0,t)
=2^{4N^2-8}
\left[2\cosh\left(2tx\frac{\sqrt d}{N}\right)\right]^{4N^2}.
\tag{20}
$$

The original field is linear and obeys $\|\Phi(z)\|\le4\sqrt2|z|$. Eigenvalue min--max, followed by scalar exponentiation, consequently gives the actual uncompressed trace bound

$$
Z_F(y^0+z,t)\ge e^{-8\sqrt2td|z|}Z_F(y^0,t).
\tag{21}
$$

This does not claim operator monotonicity of the matrix exponential and is not transferred through a noncommuting color cut.

The harmonic reference can be handled uniformly. For $\ell\ge0$,

$$
\begin{aligned}
\log\frac{\sinh\ell}{\ell}
&=\int_0^\ell\left(\coth u-\frac1u\right)du
\le\int_0^\ell\tanh(u/2)\,du\\
&\le\sqrt{\ell\left(\ell-2\tanh(\ell/2)\right)}.
\end{aligned}
\tag{22}
$$

The first inequality uses $\coth u-\tanh(u/2)=1/\sinh u\le1/u$; the second is Cauchy--Schwarz. Completing the square now proves the exact bound

$$
\boxed{
\frac92\log\frac{\ell}{\sinh\ell}+H_{t,\ell}(r)
\ge-\frac{81t}{4r^2},\qquad r>0.
}
\tag{23}
$$

Thus the oscillator prefactor and its scalar compensation are both paid, uniformly in the harmonic parameter. This is stronger than discarding the compensation while bounding the prefactor separately.

## A complete spatial lower exponent

The [full Haar rate](core-orbit-displacement-phase.md#the-full-haar-rate) satisfies $-N^{-2}\log J_N(c)\to\mathscr I(c)$ uniformly for $c$ in bounded intervals, and

$$
\mathscr I(c)\le\frac34+\frac12\log(2c),\qquad c\ge1.
\tag{24}
$$

For the latter inequality insert $s_c=c+\sqrt{c(c-1)}$ into the explicit rate. Alternatively differentiate the difference between its right side and $\mathscr I(c)$; that difference decreases to zero and is positive at $c=1$.

Combining (9), (16), (19), (21) and (23), with the true quartic mean, gives for every fixed $0<\eta\le\eta_0$

$$
\boxed{
\begin{aligned}
\liminf_{N\to\infty,\ N\ {\rm even}}
\frac1d\log\mathcal C_N(t,\ell;D_{N,x})
\ge{}&\frac92\log\frac{e\eta^2}{18t}
+8\log2+4\log\cosh(2tx)\\
&-2t\left(1+\frac89x^2\eta^2+\frac49\eta^4\right)
-8\sqrt2t\eta
-\frac{81t}{4(x-\eta)^2}
-\mathscr I\left(2+\frac{\eta^2}{2t}\right).
\end{aligned}
}
\tag{25}
$$

Every factor in the new comparison has been retained or explicitly bounded in this inequality. Its set of integration has positive ambient volume and lies inside the physical scalar patch.

Write $s=tx$ and choose a perturbation radius separately for each tested time:

$$
v(s)=\min\left\{\frac{81}{16},\frac{81}{32s}\right\},
\qquad \eta^2=\frac{v(s)}x,
\qquad b(s)=\frac{v(s)}{2s}.
\tag{26}
$$

All these neighborhoods lie in the *same* fixed domain (12). Their leading expression in (25) is

$$
\begin{aligned}
P(s)&=\frac92\log\frac{ev(s)}{18s}
+8\log2+4\log\cosh(2s)-\frac{16}{9}s\,v(s),\\
\mathcal L(s)&=P(s)-\mathscr I(2+b(s)).
\end{aligned}
\tag{27}
$$

The remaining finite-$x$ debit is

$$
E_x(s)=\frac{2s}{x}
+\frac{8s\,v(s)^2}{9x^3}
+\frac{8\sqrt2s\sqrt{v(s)}}{x^{3/2}}
+\frac{81s}{4x(x-\sqrt{v(s)/x})^2}.
\tag{28}
$$

## An elementary all-time positive floor

For $s\ge1/2$, $v=81/(32s)$ and the first expression in (27) simplifies to

$$
P(s)=8\log2+4\log\cosh(2s)
-\frac92\log(64/9)-9\log s.
\tag{29}
$$

Using (24) and $\log\cosh(2s)\ge2s-\log2$ yields

$$
\mathcal L(s)\ge
8s-8\log s-\frac12\log(128s^2+81)
+9\log3-\frac{41}{2}\log2-\frac34.
\tag{30}
$$

For $1/2\le s\le1$, bound $128s^2+81\le209$ and minimize $8s-8\log s$ at one. For $s\ge1$, use $128s^2+81\le209s^2$ and minimize $8s-9\log s$ at $9/8$. Therefore

$$
\boxed{
\mathcal L(s)\ge
\delta_*:=\frac{33}{4}+\frac{13}{2}\log2-9\log3-\frac12\log209
=0.1967789\ldots,
\qquad s\ge\frac12.
}
\tag{31}
$$

For $s\ge2$, the same lower function has derivative at least $3$; hence it also gives $\mathcal L(s)\ge\delta_*+3(s-2)$.

For $0<s\le1/2$, use $v=81/16$, $\log\cosh(2s)\ge0$ and $4+81/(16s)\le113/(16s)$ in (24). The resulting function is decreasing in this interval, so its endpoint gives

$$
\boxed{
\mathcal L(s)\ge
\delta_0:=9\log3-\frac{17}{2}\log2-\frac12\log113-\frac34
=0.8820656\ldots .
}
\tag{32}
$$

The finite-$x$ errors do not close these margins. Since $x-\eta_0\ge x/2$, for $s\ge1/2$ equation (28) gives

$$
E_x(s)\le\varepsilon_x(1+s),\qquad
\varepsilon_x=\frac2x+\frac9{x^{3/2}}
+\frac{81+729/64}{x^3}.
\tag{33}
$$

Use $\sqrt s\le(1+s)/2$ and $1/s\le2(1+s)$ to obtain this expression. At $x=100$, $3\varepsilon_x<0.08728$, while $\delta_*>0.19677$. On $[1/2,2]$ the error is at most $3\varepsilon_x$, and on $[2,\infty)$ the additional $3(s-2)$ from (31) dominates its linear growth. For $s\le1/2$,

$$
E_x(s)\le\frac12\left[
\frac2x+\frac{18\sqrt2}{x^{3/2}}
+\frac{81+729/32}{x^3}\right]<0.02279
\quad(x\ge100).
\tag{34}
$$

All displayed constants decrease with $x$. Equations (25)--(34) prove the promised complete-parameter statement:

$$
\boxed{
\forall x\ge100,\ \forall t>0,\ \forall\ell\ge0:
\qquad
\liminf_{N\to\infty,\ N\ {\rm even}}
\frac1{N^2-1}\log\mathcal C_N(t,\ell;D_{N,x})
\ge\frac1{10}.
}
\tag{35}
$$

The thermal time and harmonic parameter are fixed before the increasing-rank limit. Equivalently, the infimum over fixed $(t,\ell)$ of the displayed rank lower limit is at least $1/10$; this does not interchange the infimum with that limit. The internal clipping and Haar-Hölder parameters may vary with the point and rank, because the common floor (9) is finite-rank and uniform. No assertion is made about native times or harmonic parameters that themselves depend on rank.

The decimal values only evaluate explicit elementary expressions. For example $\delta_*>0.19677$ follows from $\log2>0.693147$, $\log3<1.098613$ and $\log209<5.342335$; no spectral calculation or numerical minimization is used in (35).

## Consequence for the actual capacity route

The lower bound (35) concerns the complete value of a specified *upper comparison* on a physical positive-volume patch. It includes the actual quartic, the entire full-Fock Gibbs trace, the spatial measure, the harmonic scalar compensation and the strongest stated scalar mixedness/displacement factors. Consequently optimizing only those factors cannot produce a negative extensive exponent on a domain containing this patch.

The mechanism is visible in (16): the small perturbation controls the least inertia, even though the anchor has many stiff orbital directions. Using that least eigenvalue for every gauge direction discards the stiffness that could suppress the true integral. The result therefore identifies a concrete reason to retain the inertia spectrum, the actual conditional expectation onto a block commutant, or a genuinely joint gauge/spatial comparison.

The theorem does not show that every source patch contains this neighborhood. Narrower scalar domains or an actual source mask may remove it, and the selected radius is deliberately large. Nor does full-Fock enlargement prove a lower bound on a proper compressed heat or on its own compressed Golden--Thompson phase. The exact physical gauge diagonal can be smaller than the scalar majorants tested here, and Golden--Thompson cannot be reversed. The [companion coherent-spatial calculation](core-coherent-spatial-phase-lower.md) addresses that stronger uncompressed integral on its stated domains.

A global block decomposition with controlled entropy, a strict summed capacity on the actually retained source row, and the original finite-mass point-spectrum question all remain open.

## Provenance

The own-unit entry and the published batch-92 report were read in full. Accepted inputs are the exact Pauli spectrum, full field norm, quartic derivative, original physical heat interface and full scalar Haar rate. The same-batch invariant-moment note supplies the clipping and spectrum-retaining majorants tested here. The soft-subalgebra inertia estimate, exact perturbed quartic mean, positive-volume realization, harmonic compensation inequality and all-time spatial floor are derived above. The Markdown style skill is applied. No external source, other research unit, forum, AGENTS2.md, shared metadata edit or commit is part of this note. New mathematical conclusions await independent review.
