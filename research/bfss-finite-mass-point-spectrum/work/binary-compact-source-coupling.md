# Global coupling of the compact amplitude source

Batch-98 update: the [physical trial calculation](binary-coupling-trial.md) proves fixed-factor failure of scalar origin-seed trials, the first Yukawa two-channel radial family and every sufficiently exterior trial. A positive test must cross a fixed core annulus with additional correlations. Compact fast correction lowers the outward source energy from $R^{10}$ to $R^7$, but its optimized weighted and regular continuum budgets remain of order $R^{11}$. Nonzero coupling remains open.

## Scope

Batch 97 investigates a global nonvanishing mechanism for the compact physical source constructed in [global capacity flow](binary-global-capacity-flow.md). Two concrete results are obtained. First, a strict inequality for one compact physical trial vector would certify the missing coupling, with the regular continuum contribution explicitly subtracted. Second, the original operator has global, non-square-integrable, common-charge solutions with constant $44\oplus84$ asymptotic data. These solutions enter an exact sixteen-charge identity whose scalar term is the missing compact-source residue.

The second result explains why a terminating charge ladder cannot force that residue to be nonzero: its constant $84$ endpoint exists for the actual operator independently of the binary amplitude. The first result gives a precise positive test, but its sign is not established here. The original amplitude and positive point-spectrum questions remain open.

Write

$$
\begin{gathered}
H=H_2,\qquad \mathcal Z=\ker H,\qquad P_+=1-P_0,
\qquad \rho=\langle X\rangle,\\
G=HF\in C_c^\infty,\qquad
w=P_0G=-\frac{11}{2}A_2^*1,\qquad
p=\|w\|^2=\frac{121}{4}\|A_2^*1\|^2.
\end{gathered}
\tag{1}
$$

All functions and operators are physical: the actual gauge constraint, fermion module, density, chart correction and cutoffs are retained. The already established whole-kernel Spin$(9)$ invariance and even parity are used. No uniqueness assumption is needed for the identities below. Inner products are conjugate-linear in the first argument.

## Finite coupling test

Let $a>0$ be any valid constant in the actual reduced Hardy inequality

$$
q[u]\ge a\|\rho^{-1}P_+u\|^2.
\tag{2}
$$

The [improved threshold inverse](binary-improved-threshold-inverse.md) gives the actual vector $U=H^{-1}P_+G\in\mathcal D(H)$. The regular polarizability has the upper bound

$$
r_0=\langle G,H^{-1}P_+G\rangle
\le B_0:=a^{-1}\|\rho G\|^2.
\tag{3}
$$

For example, apply weighted Cauchy--Schwarz to $\langle G,U\rangle=q[U]$ and then (2). This proof does not replace the raw compact source by a compactly supported $P_+G$.

For $s>0$, the full spectral resolution gives

$$
\langle G,(H+s)^{-1}G\rangle
=\frac p s+r(s),
\qquad 0\le r(s)\le r_0\le B_0.
\tag{4}
$$

Let $D_L$ be the original physical Dirichlet operator in a ball containing $\operatorname{supp}G$. Form-domain inclusion yields the lower bound on the full resolvent, so

$$
\boxed{
p\ge s\left[\langle G,(D_L+s)^{-1}G\rangle-B_0\right].
}
\tag{5}
$$

The bracket involves one finite-radius operator and the complete source. An individual Dirichlet eigenpair gives a legitimate lower bound on the response; a sum of selected eigenpairs improves it. There is no deletion of an invisible low pole. Its effect is exactly what a positive bracket detects.

For this fixed finite $B_0$, existence of some $L,s$ with a positive bracket is equivalent to $p>0$. One direction is (5). For the other, choose $s$ small enough that $p/s>B_0$ and use monotone convergence of the Dirichlet resolvents as $L\to\infty$.

There is also a version involving only one compact physical trial $v$. Spectral Cauchy--Schwarz on the positive space gives

$$
|\langle P_+G,v\rangle|
\le\sqrt{r_0q[v]}
\le\sqrt{B_0q[v]}.
\tag{6}
$$

Separating $P_0G$ therefore proves

$$
\boxed{
p\ge
\frac{\bigl(|\langle G,v\rangle|-\sqrt{B_0q[v]}\bigr)_+^2}
{\|v\|^2}.
}
\tag{7}
$$

This is also the optimal bound obtained by inserting the span of $v$ in (5) and optimizing $s$ and the scalar trial amplitude. Its supremum over compact physical trials equals $p$: approximate $w$ in the physical form norm, using $q[w]=0$. Thus the subtraction loses no information after optimizing over all such trials. In particular, the genuinely positive condition is

$$
|\langle G,v\rangle|^2>B_0q[v].
\tag{8}
$$

Neither a certified numerical value of $a$ nor a trial satisfying (8) is supplied in this batch. Equations (5)--(8) are an exact criterion and a quantitative lower bound, not an already evaluated certificate.

An equivalent susceptibility distinguishes the alternatives without changing the original question. For the diagnostic rank-one perturbation

$$
H_\tau=H-\tau|G\rangle\langle G|,\qquad \tau>0,
\tag{9}
$$

an eigenvalue $-E<0$ satisfies $1=\tau[p/E+r(E)]$. If $p>0$, such an eigenvalue exists for every $\tau>0$, and $E(\tau)/\tau\to p$ as $\tau\downarrow0$. If $p=0$ and $G\ne0$, the threshold is $\tau_c=r_0^{-1}>0$; at $\tau_c$ the vector $H^{-1}G\in L^2$ supplies an additional zero vector. The degenerate case $G=0$ has no such perturbation or additional vector. Any finite-ball trial producing energy at most $-E$ for $H_\tau$, with $\tau B_0<1$, would prove

$$
p\ge E(\tau^{-1}-B_0)>0.
\tag{10}
$$

The perturbation is used only to test the coupling. No negative eigenvalue of $H$ or positive eigenvalue of the BFSS model is inferred.

## Global constant resonance

Let $c$ lie in the constant even relative-fermion module

$$
\mathcal C=\mathbf{44}\oplus\mathbf{84}.
\tag{11}
$$

Both summands are nontrivial Spin$(9)$ representations. Their constant Cartan data have the physical residual Weyl parity. The odd constant $\mathbf{128}$ is not inserted into this physical even construction.

The same finite actual Hamiltonian recursion used for the growing seed constructs an equivariant family $F_c$ with leading normalized fast-ground coefficient $c$. In the intrinsic center radius $s$, retain six terms,

$$
F_c=\sum_{j=0}^{5}s^{-3j/2}v_j[c],
\qquad v_0[c]=Jc,
\qquad HF_c=O_{\mathrm{fast}}(s^{-8}).
\tag{12}
$$

Here the notation includes the fixed inner cutoff and physical gate, and $O_{\mathrm{fast}}$ controls every finite Gaussian-polynomial graph norm used below. The leading effective Hamiltonian is the actual $-\Delta_{\mathbb R^9}/2$, after the normal Schur cancellation established in the preceding note. At these orders the open equations that must be inverted have exponents $-3/2,-3,-9/2$; no free indicial root lies in $(-7,0)$. Thus all required denominators are nonzero. Later resonant orders are not needed.

The source in (12) belongs to the actual weighted space $\{g:\rho^2g\in L^2\}$. Covariance and whole-kernel Spin$(9)$ invariance give $P_0HF_c=0$. Consequently

$$
U_c=H^{-1}HF_c\in\mathcal D(H),\qquad
V(c)=F_c-U_c,\qquad HV(c)=0.
\tag{13}
$$

It remains to justify that every original supercharge annihilates $V(c)$, rather than merely its leading open term. The finite expansion of $Q_\alpha F_c$ has candidate exponents

$$
-1,\quad-\frac52,\quad-4,\quad-\frac{11}{2},\ldots,
\qquad
H Q_\alpha F_c=Q_\alpha HF_c
=O_{\mathrm{fast}}(s^{-15/2}).
\tag{14}
$$

The leading fast $s^{1/2}$ coefficient vanishes because $v_0$ is in the normal ground space. If a first nonzero coefficient occurred at one of $p=-1,-5/2,-4$, the leading normal equation would place it in that ground space, and the next Schur equation would give

$$
\left[-\Delta_{S^8}-p(p+7)\right]a=0.
\tag{15}
$$

For $-7<p<0$, $p(p+7)<0$, whereas $-\Delta_{S^8}\ge0$. Hence those coefficients vanish. The remainder begins at $s^{-11/2}$ and is in $L^2$ with the nine-dimensional center measure. The cutoff and gate errors are already in $L^2$. Also $Q_\alpha U_c\in L^2$ since $U_c\in\mathcal D(H)$.

Thus $Q_\alpha V(c)$ is an odd $L^2$ distributional zero vector of $H$. The original positive form identifies it with an actual zero vector, and the accepted whole-kernel even parity makes it zero. We obtain the actual global statement

$$
\boxed{
Q_\alpha V(c)=0\quad(\alpha=1,\ldots,16),
\qquad V(c)-F_c\in L^2,
\qquad c\in\mathbf{44}\oplus\mathbf{84}.
}
\tag{16}
$$

Within each indicated Spin$(9)$ type this lift is unique modulo the stated $L^2$ equivalence: a difference lies in the singlet zero kernel and therefore vanishes. These are non-square-integrable threshold solutions. Their leading constant center norm grows as $R^{9/2}$ on a ball; weighted $L^2$ integrability starts at powers greater than $9/2$, outside the previously proved distributional-kernel recognition strip $s<7/2$.

## Exact charge extension

Let $Z(C)=|C|^2Y_*(C/|C|)$ be the normalized growing free quadrupole singlet and $D_\alpha$ the free Cartan charges. The compact-source construction gives

$$
F_{\mathrm{reg}}=F-H^{-1}P_+G,
\qquad HF_{\mathrm{reg}}=w.
\tag{17}
$$

Its leading fast-ground coefficient is $Z$. Since every $Q_\alpha w=0$, the odd fields

$$
L_\alpha=Q_\alpha F_{\mathrm{reg}}
\tag{18}
$$

are globally harmonic even when $w\ne0$. Their leading coefficients are the nonzero linear fields $D_\alpha Z$.

The constants

$$
c_{\beta\alpha}=D_\beta D_\alpha Z
\tag{19}
$$

are antisymmetric in $\alpha,\beta$, since $Z$ is harmonic. The map is nonzero and has precisely type $\mathbf{84}$: $\Lambda^2\mathbf{16}=\mathbf{36}\oplus\mathbf{84}$, while the constant even Cartan module is $\mathbf{44}\oplus\mathbf{84}$. Equivalently, its nonzero component is proportional to $\gamma^{ijk}_{\beta\alpha}|ijk\rangle$. The $\mathbf{36}$ component has zero leading constant.

Comparison with (16) gives the full exact identity

$$
\boxed{
Q_\beta L_\alpha
=V(c_{\beta\alpha})+\delta_{\alpha\beta}w,
\qquad
Q_\gamma Q_\beta Q_\alpha F_{\mathrm{reg}}=0.
}
\tag{20}
$$

Here is the domain and remainder argument. Extend the growing finite Hamiltonian jet by finitely many additional nonresonant orders, so its source is $O_{\mathrm{fast}}(s^{-9})$ or better. Its two-charge jet has leading constant (19), followed by powers $-3/2,-3,-9/2,\ldots$, and its Hamiltonian residual is $O_{\mathrm{fast}}(s^{-8})$. Comparing it with (12), equation (15) successively excludes a first difference at $-3/2,-3,-9/2$. The remaining difference is $O_{\mathrm{fast}}(s^{-6})\in L^2$.

The inverse corrections remain in $L^2$ after two charges: on the original physical operator domain, $\|Q_\beta Q_\alpha u\|=\|Hu\|$. The compact-source reduced inverse is in every higher Hamiltonian graph domain needed for a fixed finite comparison, because $G\in C_c^\infty$. Exterior finite-jet repairs can be taken to the same finite order. Thus the difference between the left side of (20) and $V(c_{\beta\alpha})$ is an actual $L^2$ zero vector. Covariance maps $\mathbf{16}\otimes\mathbf{16}$ to the whole singlet kernel only through $\delta_{\alpha\beta}$. The diagonal identity $Q_\alpha^2F_{\mathrm{reg}}=w$ fixes its coefficient. Equation (16) then proves the triple-charge identity without further domain assumptions.

The scalar compact-source residue is therefore the exact extension term of a global threshold multiplet:

$$
\frac1{16}\sum_{\alpha=1}^{16}Q_\alpha L_\alpha=w.
\tag{21}
$$

If $A_2=0$ on the whole kernel, this term vanishes and the multiplet has a terminating exterior-algebra action. There is no contradiction: the endpoint $V(c)$ exists independently by (16). This strengthens the free-channel observation to a statement about the actual interacting global operator. Conversely, proving that the scalar term in (20) is nonzero would be exactly the sought global coupling theorem; the algebra alone has not proved it.

## What positivity and localization currently give

The most immediate large-radius tests do not satisfy (8). For a fixed compact source $G$ and a scalar outer cutoff $v_L=\chi(r/L)F$, the numerator $\langle G,v_L\rangle=\langle G,F\rangle$ is eventually constant. The actual leading growing channel gives

$$
\|v_L\|^2\asymp L^{13},\qquad
q[v_L]=(c_\chi+o(1))L^{11},\qquad c_\chi>0.
\tag{22}
$$

The free leading coefficient of $c_\chi$ is the positive radial quadrupole form

$$
\frac12\int_0^\infty
\left[\left|(\chi(t)t^2)'\right|^2
+18t^{-2}|\chi(t)t^2|^2\right]t^8\,dt.
\tag{23}
$$

The complete physical corrections are lower order here. Hence simply truncating the growing dual makes the right side of (8) diverge while its left side stays fixed. A decaying formal test supported beyond $\operatorname{supp}G$ has zero source overlap exactly; extending it into the source region reintroduces the actual matching problem.

A test using only moments of the source is

$$
p\ge\|G\|^2-\sqrt{B_0q[G]}.
\tag{24}
$$

It follows by Cauchy--Schwarz between the positive spectral moments of orders $-1$ and $1$. Moving the raw cutoff source to a distant annulus does not make this bound positive. The full source then contains a leading normal term from radial differentiation of the changing fast Gaussian, as well as its scalar ground-channel term. In a fixed scaled annulus, the former is proportional to $-(s/R)\eta'(s/R)\mathcal A_{\mathrm{fast}}\chi$, where $\mathcal A_{\mathrm{fast}}=(x\cdot\partial_x+8)/2$ on the sixteen normalized fast bosonic coordinates. Its positive-fast component is nonzero. Its fast energy gives

$$
\|G_R\|^2\asymp R^9,\qquad
\|\rho G_R\|^2\asymp R^{11},\qquad
q[G_R]\asymp R^{10}.
\tag{25}
$$

Thus the subtraction in (24) is of order $R^{21/2}$, larger than the positive term of order $R^9$. Estimating $q[G_R]$ from the scalar cutoff coefficient alone would miss this normal term and incorrectly assign order $R^7$. Equation (25) concerns this specified raw physical cutoff family; no lower bound for every modified representative of the source class is inferred.

Finally, legitimate single-charge cohomology retains the same residue. For every real charge,

$$
\boxed{
G=w+Q_\alpha\bigl(Q_\alpha H^{-1}P_+G\bigr),
\qquad Q_\alpha H^{-1}P_+G\in\mathcal D(Q_\alpha).
}
\tag{26}
$$

A domain-valid proof that $G$ is $Q_\alpha$-exact would therefore prove $w=0$, not the desired nonvanishing. The formal primitive $Q_\alpha F$ grows linearly in the open channel and is outside that domain. Its boundary contribution is precisely the amplitude flux already retained in (1) and (20). In the invisible case, pairing polynomially controlled descendants with the Schwartz zero state is valid and kills their $L^2$ zero component; it does not reverse the non-square-integrable ladder.

## Remaining global condition

The two new formulations isolate the same missing information in different ways. A compact physical trial satisfying (8) would force a positive zero-pole residue with a quantitative lower bound. Equivalently, the actual globally harmonic linear multiplet in (18) must have a nonzero scalar charge component in (20). The constant supersymmetric endpoint, supersymmetry exactness, and raw exterior cutoff positivity do not force either statement.

The near-origin singlet construction also cannot be substituted for this step: its nonzero-at-origin premise does not prove the compact-source overlap. The published construction states that premise explicitly. [Hoppe, Lundholm and Trzetrzelewski, *Construction of the zero-energy state of SU(2)-matrix theory: Near the origin*](https://arxiv.org/abs/0809.5270v2)

The next useful input would be a controlled interior calculation of (8), or a genuine global cohomological pairing proving that the extension term in (20) is nonzero. This batch supplies neither. No amplitude-injectivity theorem, strict invisible-pole suppression, or finite-mass point-spectrum conclusion is claimed.

## Provenance

The own-unit entry was reread in full. A focused helper derived the source-specific positive spectral certificate, diagnostic rank-one susceptibility and the complete normal contribution to the moved cutoff source. A second derived the actual constant-resonance construction and the exact global charge multiplet. The route lead assembled the whole-kernel statement, finite-radius equivalence, domain arguments and failure of the proposed cohomological shortcut. A limited primary-literature search was used to check the scope of the near-origin claim. Only this unit and temporary resources were used; no forum, other unit or AGENTS2.md was consulted. The Markdown style skill is applied. Only this new note was written; shared metadata and publication remain with the root. The new derivation awaits independent review.
