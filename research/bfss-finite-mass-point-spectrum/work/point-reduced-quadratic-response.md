# The reduced quadratic response of a positive point multiplet

**Batch 80 update.** The [angular Ward source](point-angular-ward-source.md) replaces the quadratic primitive in the physical source by an explicit local angular/cubic operator. Its weighted, fully polarized filtered estimate shows that any retained order-one leakage fraction escapes every $o(N^{3/2})$ radius, allowing widths $\delta_N\gtrsim N^{-1/3}$. A lower resonant capture fraction and canonical identification remain open.

## Result and scope

The quadratic response of an actual primitive positive point multiplet has a quantitatively nonzero component outside its entire physical energy eigenspace. This is stronger than merely subtracting its scalar mean. In the original finite-mass window, the squared norm of that reduced response and the variance of the squared radius are both at least order $N^{4/3}$.

Let $H=h_N$, let $H\Psi=E\Psi$ with $E=q^2>0$, and use the normalized column norm of a finite-dimensional invariant charge multiplet. Put

$$
F=\frac{r^2}{2}\Psi,\qquad
P_E=\mathbf1_{\{E\}}(H),\qquad
G=(I-P_E)F,\qquad
m_j=\langle r^j\rangle_\Psi.
\tag{1}
$$

The projection $P_E$ is the projection onto the whole physical eigenspace, including every multiplicity and symmetry sector. Define

$$
a=\frac{m_2}{2},\qquad
c=9\langle V_B\rangle_\Psi+E,\qquad
s=\|G\|_{\rm col}^2.
\tag{2}
$$

Then

$$
\boxed{
s\ge
\begin{cases}
a^{3/2}/\sqrt c,&c\ge aE^2/4,\\[2mm]
3a/E-4c/E^3,&c<aE^2/4.
\end{cases}
}
\tag{3}
$$

For the primitive multiplets in a fixed positive finite-mass window,

$$
\frac{a_0}{2N}\le E_N\le\frac{b_0}{2N},
\qquad 0<a_0<b_0<\infty,
\tag{4}
$$

there is a constant $c_{b_0}>0$, independent of the multiplet and of all its upper position moments, such that for sufficiently large $N$,

$$
\boxed{
\|(I-P_{E_N})F_N\|_{\rm col}^2\ge c_{b_0}N^{4/3},
\qquad
m_4(N)-m_2(N)^2\ge4c_{b_0}N^{4/3}.
}
\tag{5}
$$

These are absolute response bounds. They do not give a positive fraction of $\|F_N\|^2=m_4(N)/4$, a lower bound in the simultaneous resonant polarization, or a transfer of the physical Ward source into the canonical forest. Physics Atlas #70 remains unresolved.

This is a batch-79 derivation, pending independent review. Its accepted inputs are the [quadratic response sum rule](point-quadratic-ward-resonance.md#centered-quadratic-response-sum-rule), [primitive Schwartz theorem](stopped-primitive-moment-bootstrap.md), [whole-low-window inverse-radius bound](low-window-radial-bound.md), and the physical charge decomposition in the [quadratic probe theorem](point-quadratic-probe-transfer.md).

## Exact removal of the energy atom

Primitive regularity gives the domains of $F$, $HF$, and the polynomial differential expressions used in the accepted sum rule. For the spectral measure of $F$, translate the energy variable by $x=\lambda-E$. Remove its entire atom at $x=0$, and write the resulting positive measure as $\nu$. Since $H\ge0$,

$$
\operatorname{supp}\nu\subset[-E,\infty)\setminus\{0\},
\qquad
\int d\nu=s,\qquad
\int x\,d\nu=a,\qquad
\int x^3\,d\nu=c.
\tag{6}
$$

Removing the atom does not alter either centered moment. The part with $-E\le x<0$ is retained; the odd moments in (6) are not replaced by moments of a positive random variable.

For every $t\ge E/2$ and $x\ge-E$, the elementary polynomial

$$
(x-t)^2(x+2t)=x^3-3t^2x+2t^3
\tag{7}
$$

is nonnegative. Integration against the actual reduced measure gives

$$
0\le c-3t^2a+2t^3s,
\qquad
s\ge\frac{3a}{2t}-\frac{c}{2t^3},
\qquad t\ge E/2.
\tag{8}
$$

The derivative of the last expression is $3(c-at^2)/(2t^4)$. Its maximum occurs at $t=\sqrt{c/a}$ when that value is at least $E/2$, and otherwise at $t=E/2$. This proves (3). In particular,

$$
\boxed{
s\ge\min\left\{\frac{a^{3/2}}{\sqrt c},\frac{2a}{E}\right\}.
}
\tag{9}
$$

The estimate is sharp as an inequality involving only the support and the two moments in (6). In the first regime, a single atom at $x=\sqrt{c/a}$ with mass $a^{3/2}/\sqrt c$ is an equality measure. In the second regime, equality uses the two allowed zeros of (7), $x=-E$ and $x=E/2$, with masses

$$
\nu(\{-E\})=\frac{a}{3E}-\frac{4c}{3E^3},
\qquad
\nu(\{E/2\})=\frac83\left(\frac aE-\frac c{E^3}\right).
\tag{10}
$$

Both are nonnegative in that regime. These equality measures establish the scope of the moment inequality; they are not asserted to be BFSS spectral measures.

## Rank-uniform consequence

The accepted point-state virial identity is

$$
\langle Y\rangle=-2\langle V_B\rangle+\frac{2E}{3}.
\tag{11}
$$

The actual fermion multiplier obeys the pointwise form bound

$$
Y(X)\ge-\kappa_Nr,\qquad
\kappa_N=4\sqrt{2N(N^2-1)}.
\tag{12}
$$

Thus, using Cauchy--Schwarz on the scalar position measure,

$$
\begin{aligned}
\langle V_B\rangle
&\le\frac{\kappa_N}{2}\langle r\rangle+\frac E3
\le\frac{\kappa_N}{2}\sqrt{m_2}+\frac E3,\\
c&\le\frac{9\kappa_N}{2}\sqrt{m_2}+4E.
\end{aligned}
\tag{13}
$$

This upper bound uses the full actual Yukawa expectation. The bosonic lower filling bound is not substituted for the upper bound needed here.

Every normalized vector in the physical window $[0,b_0/(2N)]$ satisfies

$$
\langle r^{-2}\rangle\le C_{b_0}\mathfrak s_N^{-2},
\qquad
\mathfrak s_N=\sqrt{N^2-1}\,N^{-1/6}.
\tag{14}
$$

Cauchy--Schwarz, applied to $r$ and $r^{-1}$ under its position probability measure, therefore gives

$$
m_2\ge\frac1{\langle r^{-2}\rangle}
\ge c_{b_0}\mathfrak s_N^2
\ge c'_{b_0}N^{5/3}.
\tag{15}
$$

In (4), the last term in (13) is bounded by a constant times $\kappa_N\sqrt{m_2}$ for sufficiently large $N$. Equations (9), (13), and (15) consequently imply

$$
\begin{aligned}
s
&\ge c_{b_0}\min\left\{
\frac{m_2^{5/4}}{\sqrt{\kappa_N}},
\frac{m_2}{E}
\right\}\\
&\ge c'_{b_0}\min\{N^{4/3},N^{8/3}\}
\ge c''_{b_0}N^{4/3}.
\end{aligned}
\tag{16}
$$

Neither branch requires an upper bound on $m_2$ or $m_4$. The lower endpoint $a_0$ is not needed for this absolute lower bound; it will matter for relative resonance criteria.

Scalar centering gives $F_{\rm c}=(f-a)\Psi$, where $f=r^2/2$. Since $(I-P_E)\Psi=0$,

$$
G=(I-P_E)F_{\rm c},
\qquad
s\le\|F_{\rm c}\|_{\rm col}^2
=\frac{m_4-m_2^2}{4}.
\tag{17}
$$

This proves the second part of (5). In particular, the squared radius of an actual mass-window primitive point multiplet cannot be deterministic to variance $o(N^{4/3})$.

## Centering changes the normalization problem

For the scalar-centered primitive, the exact physical residual is unchanged:

$$
(Q_\alpha-q\mathsf R_\alpha)F_{\rm c}
=[Q_\alpha,f]\Psi=:S_\alpha,
\qquad
\|S\|_{\rm rms,col}^2=a.
\tag{18}
$$

Set $v_{\rm c}=F_{\rm c}/\|F_{\rm c}\|$. Its residual and mean energy are therefore

$$
\boxed{
d_{\rm c}^2
=\frac{2m_2}{m_4-m_2^2},
\qquad
\langle v_{\rm c},Hv_{\rm c}\rangle=E+d_{\rm c}^2.
}
\tag{19}
$$

In contrast, the uncentered quadratic probe has residual squared $2m_2/m_4$. The monotone positive-multiplier argument proving rank-uniform resonance for that probe does not apply after subtracting its mean.

Let $\mathcal I_{q,\delta}^{\rm ph}$ select $|\sqrt H/q-1|\le\delta$, and let $\mathscr P^{\rm ph}$ be the full simultaneous resonant charge projection. The accepted normal-operator bound, applied now to (18), gives

$$
\boxed{
\|\mathcal I_{q,\delta}^{\rm ph}\mathscr P^{\rm ph}v_{\rm c}\|^2
\ge
1-(16+\delta^{-2})
\frac{2m_2}{E(m_4-m_2^2)}.
}
\tag{20}
$$

Hence a sufficient condition for scalar-centered resonance is

$$
\frac{m_2}{E(m_4-m_2^2)}\longrightarrow0.
\tag{21}
$$

The absolute variance lower bound (5) does not establish (21). For example, at the conditional scales $m_2\asymp N^{5/3}$ and $m_4-m_2^2\asymp N^{4/3}$, the exact quantity $d_{\rm c}^2/E$ is of order $N^{4/3}$, whereas the uncentered probe still has a small residual relative to $q$. This is a calculation of the criterion under specified moment scales, not an assertion that an actual point sequence realizes those scales.

Whole-atom subtraction has a different exact relation. Because $P_E$ commutes with the charges,

$$
\begin{aligned}
(Q_\alpha-q\mathsf R_\alpha)G&=(I-P_E)S_\alpha,\\
\|(Q-q\mathsf R)G\|_{\rm rms,col}^2
&=a-\|P_ES\|_{\rm rms,col}^2\le a,\\
\langle G,(H-E)G\rangle&=a.
\end{aligned}
\tag{22}
$$

The scalar-centered and whole-atom-reduced residuals must therefore not be identified. The atom can contain nonintertwining components even though its Hamiltonian centered moment is zero. A sufficient bound obtained from (22) is

$$
\left\|\mathcal I_{q,\delta}^{\rm ph}\mathscr P^{\rm ph}
\frac{G}{\sqrt s}\right\|^2
\ge1-(16+\delta^{-2})\frac{a}{Es}.
\tag{23}
$$

Again, (3) or (5) alone does not make its last term small.

## Remaining source obligation

The physical Ward source is unchanged by either scalar centering or whole-atom subtraction:

$$
W=\frac{(H-E)^2}{3(\sqrt H+q)}
\mathscr P^{\rm ph}G.
\tag{24}
$$

Equation (5) removes the possibility that the entire unpolarized quadratic response lies at the energy atom, and it quantifies the unavoidable response in the original mass window. It does not force any fixed fraction of $G$ into $\mathscr P^{\rm ph}$ or a shrinking relative shell. It also does not bound the ordered physical-to-canonical charge and Hamiltonian defects acting on $G$. Those are the remaining steps needed before the Ward double zero can constrain the actual stopped resonant connection source.

## Provenance

The own-unit entry was reread in full. A focused helper derived the optimized polynomial moment inequality, its equality measure and the variance consequence. The lead combined it with the actual Yukawa and inverse-radius estimates and derived the centered and whole-atom-reduced normalization formulas. The primitive domain, centered response sum rule, charge normal-operator estimate and low-window inverse moments were used at their accepted scope; no unchanged proof or certificate was rerun. No external source, numerical calculation, other research unit, forum action, shared metadata edit or commit is part of this note. All new mathematical conclusions await independent review.
