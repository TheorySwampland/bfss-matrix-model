# Deep-potential exclusion and angular constraint propagation

The thirty-eighth-batch [full-image extension](core-full-image.md) and thirty-ninth-batch [scalar image](core-scalar-image.md) and [Yukawa image](core-yukawa-packet.md) retain their stated full and retained scopes. The fortieth-batch [joint multiplier constraint](core-packet-constraint.md) now proves $\|(f+2x^3V)\Pi_\varepsilon\|=O(h^{3/8})$ on the true mass-window packet. The separate [balanced barrier](core-balanced-barrier.md) enlarges the unconditional forbidden core radius by $2^{1/3}$. Full centered-charge norms and the coupled angular count remain open; the [second-moment count](core-potential-band-count.md) still shows exponential multiplicity in a sufficiently broad scalar band.

## Result

The actual low spectrum in a fixed natural core is exponentially suppressed in a sufficiently deep neighborhood of the commuting configuration set. This supplies a lower angular-potential observation, complementary to the existing upper observation. The argument uses the complete physical supercharge, its free Hardy bound, and the quantitative scalar force estimate. It does not count scalar-potential directions or assume that a potential-variance kernel is regular.

Write

$$
d=N^2-1,\qquad D=9d,\qquad
\mathfrak s_N=\sqrt d\,N^{-1/6},\qquad R=\rho\mathfrak s_N,
\qquad \Pi_{N,b}=\mathbf1_{[0,b/(2N)]}(H_N).
\tag{1}
$$

Distinguish the full bosonic potential from its angular coefficient by

$$
\mathcal V(X)=r^4v(\omega),\qquad
z(X)=\frac{r^2\mathcal V(X)}{d^2}
=\frac{r^6v(\omega)}{d^2}.
\tag{2}
$$

The function $z$ is a nonnegative polynomial, including at the origin. For every fixed $\rho,b>0$, at sufficiently large rank,

$$
\boxed{
\left\|\mathbf1_{\{r\le R\}}
\mathbf1_{\{z\le1/2\}}\Pi_{N,b}\right\|
\le C_{\rho,b}e^{-c_\rho\sqrt{Nd}}.
}
\tag{3}
$$

The same statement holds for the entire actual low Dirichlet spectral space of a ball or radial annulus with outer radius at most $R$, without the first indicator. Every physical Spin(9) type, both fermion parities, and, in (3), the continuous spectral subspace are included. In particular,

$$
\boxed{
\left\|\mathbf1_{\{r\le\rho\mathfrak s_N\}}
\mathbf1_{\{v\le c_\rho N/d\}}\Pi_{N,b}\right\|
\le C_{\rho,b}e^{-c_\rho'\sqrt{Nd}},
\qquad c_\rho=\frac1{2\rho^6}.
}
\tag{4}
$$

Together with the [upper potential observation](core-potential-observation.md), this confines the observed angular potential to a two-sided interval of order $N/d$. Together with the existing buffered ordinary-degree and high-color reduction, it supplies a fixed projection

$$
P_{\mathrm{band}}=
\mathbf1_{[cN/d,CN/d]}(QvQ)
\quad\hbox{on }\operatorname{Ran}Q,
\tag{5}
$$

where $Q$ has ordinary degree $O(d)$ and combined color Casimir at least $\gamma_0d^2$. Its actual annular Dirichlet restriction preserves every low ball-Dirichlet level and its multiplicity to every polynomial order. All outgoing charge columns must be recomputed for (5).

There is also an instantaneous constraint relevant to the existing angular count transfers. For $x\in I=[\rho_-,\rho]$, let

$$
K_\alpha(x)=\frac{A_\alpha}{dx}
+\sqrt{d/N}\,x^2B_\alpha,
\qquad
W(x)=\frac1{16}\sum_\alpha(K_\alpha P)^*(K_\alpha P),
\qquad z_x=\frac dN x^6v.
\tag{6}
$$

For any of the fixed retained projections considered here and every $u\in\operatorname{Ran}P$,

$$
\boxed{
\|\mathbf1_{\{z_x\le1/2\}}u\|^2
\le C_I\left(\langle u,W(x)u\rangle
+\frac1{Nd}\|u\|^2\right).
}
\tag{7}
$$

Consequently the low angular slices in either [radial count transfer](core-radial-count-transfer.md) have squared norm $O(h)$ in this deep-potential region, where $h=1/d$. Equation (7) uses the full columns in $W$ and permits the localizing multiplier to leave the retained space.

The actual same-charge square also separates the centered kinetic and potential matrix elements between low radial states. At $\varepsilon\asymp h^{5/3}$, each separate row, compressed on both sides to the full low radial spectral space, is $O(h^{1/3})$ in operator norm, even after an arbitrary bounded real radial multiplier. The derivation below retains the outgoing angular columns. It controls these low-space matrix elements, not the norms of their images outside the low spectral space.

These are new thirty-seventh-batch derivations, pending independent review. They remove deep-potential localization as a possible source of actual core low states. They do not bound the remaining angular rank, provide radial mass capture for global states, or decide the positive point-spectrum question.

## Complete-charge barrier

Fix any one of the sixteen actual physical charges and split it into its free derivative and potential terms:

$$
Q_\alpha=Q_\alpha^{\mathrm f}+Q_\alpha^{\mathrm p}.
\tag{8}
$$

On the physical form core, the [polar charge convention](core-joint-radial-transport.md#exact-sixteen-charge-radial-form), the free Clifford identity, and $B_\alpha^2=2v$ give

$$
q_{H_N}[u]=\|Q_\alpha u\|^2,
\qquad
\|Q_\alpha^{\mathrm f}u\|^2=\tfrac12\|\nabla u\|^2,
\qquad
\|Q_\alpha^{\mathrm p}u\|^2
=\langle u,\mathcal V u\rangle.
\tag{9}
$$

Thus this argument retains the derivative-potential interference responsible for the Yukawa term. It does not discard that term from the Hamiltonian.

The ordinary $D$-dimensional Hardy inequality gives

$$
\|Q_\alpha^{\mathrm f}u\|
\ge\frac{D-2}{\sqrt8}\|r^{-1}u\|.
\tag{10}
$$

For a vector supported in $z\le1$, equation (2) instead gives

$$
\|Q_\alpha^{\mathrm p}u\|
\le d\|r^{-1}u\|.
\tag{11}
$$

The reverse triangle inequality in (9) now proves the weighted barrier

$$
\boxed{
q_{H_N}[u]\ge
\left(\frac{9d-2}{\sqrt8}-d\right)^2
\|r^{-1}u\|^2,
\qquad \operatorname{supp}u\subset\{z\le1\}.
}
\tag{12}
$$

The coefficient in parentheses is positive and bounded below by a fixed positive multiple of $d$ for every $N\ge2$. If also $r\le2R$, it follows that

$$
q_{H_N}[u]\ge\nu_N^2\|u\|^2,
\qquad
\nu_N=\frac1{2R}
\left(\frac{9d-2}{\sqrt8}-d\right)
\asymp_\rho\frac dR.
\tag{13}
$$

In particular $\nu_N^2\asymp_\rho N^{7/3}$. The threshold one in (12) is conservative; any fixed threshold below the uniform squared Hardy coefficient would work.

The same proof holds for physical Dirichlet forms by extension by zero. Smooth physical tests are a core, and the bounds extend to the indicated supported form vectors. No invariance of a Dirichlet operator domain under a charge is needed.

## Localization derivative

The established actual force and scalar bounds are

$$
|\nabla\mathcal V|^2\le8r^2\mathcal V,
\qquad 0\le\mathcal V\le\tfrac49r^4.
\tag{14}
$$

They are recorded in [Potential observation](core-potential-observation.md#rank-independent-gradient); the angular version $|\nabla_Sv|^2\le8v$ is also used in the [approximate constraint](core-approximate-constraint.md). Differentiating the polynomial (2) at $r>0$ yields

$$
|\nabla z|
\le\frac{2z}{r}+\frac{\sqrt8\,r^2}{d}\sqrt z.
\tag{15}
$$

The first term does not create an origin singularity. Indeed $z\le4r^6/(9d^2)$, and hence

$$
\frac zr\le(4/9)^{1/6}d^{-1/3}z^{5/6}.
\tag{16}
$$

It follows that throughout $z\le1$, $r\le2R$,

$$
\boxed{
|\nabla z|\le C\left(d^{-1/3}+\frac{R^2}{d}\right).
}
\tag{17}
$$

At the origin the polynomial derivative vanishes, consistently with this bound. The important ratio is the cutoff derivative divided by the charge gap:

$$
\frac{R^{-1}+d^{-1/3}+R^2/d}{\nu_N}
\le C_\rho\left(\frac1d+
\frac R{d^{4/3}}+\frac{R^3}{d^2}\right)
\le\frac{C_\rho}{\sqrt{Nd}}.
\tag{18}
$$

Here $R^3/d^2=\rho^3/\sqrt{Nd}$ and
$R/d^{4/3}=(\rho/\sqrt{Nd})(N/d)^{1/3}$.
Thus the force estimate makes localization inexpensive compared with the actual derivative-potential barrier.

## Whole spectral propagation

Let $g$ be a smooth nonincreasing function equal to one on $(-\infty,0]$ and zero on $[1,\infty)$. For an integer $J\ge1$, put

$$
w=\frac1{2J},\qquad t_j=1-jw,
\qquad G_j=g((z-t_j)/w),\qquad 1\le j\le J.
\tag{19}
$$

Each $G_j$ is supported in $z\le1$. For $j\ge2$, $G_{j-1}=1$ on the support of $G_j$ and its derivative. The final function is one on $z\le1/2$.

For the global problem choose nested radial contractions $\chi_j$, supported in $r<2R$, equal to one on successively smaller balls, with $\chi_J=1$ on $r\le R$, $|\nabla\chi_j|\le CJ/R$, and $\chi_{j-1}=1$ on the support of $\chi_j$ and its derivative. Set

$$
X_j=\chi_jG_j,\qquad X_0=I.
\tag{20}
$$

Equations (17) and (19) give the pointwise nesting estimate

$$
|\nabla X_j|
\le CJ\left(R^{-1}+d^{-1/3}+R^2/d\right)X_{j-1}.
\tag{21}
$$

These are smooth bounded gauge-invariant scalar multipliers preserving the physical form domain. Put $E=b/(2N)$ and $m_j=\|X_j\Pi_{N,b}\|$. The actual scalar IMS identity, for a unit $u\in\operatorname{Ran}\Pi_{N,b}$, is

$$
q_{H_N}[X_ju]
=\operatorname{Re}\langle X_j^2u,H_Nu\rangle
+\tfrac12\||\nabla X_j|u\|^2.
\tag{22}
$$

For the entire spectral packet, rather than just an eigenfunction,

$$
|\langle X_j^2u,H_Nu\rangle|
\le\|\Pi_{N,b}X_j^2\Pi_{N,b}\|
\|H_N\Pi_{N,b}\|
\le E m_j^2.
\tag{23}
$$

Apply (13), take the supremum over $u$, and use (21). This gives

$$
(\nu_N^2-E)m_j^2
\le CJ^2\left(R^{-1}+d^{-1/3}+R^2/d\right)^2m_{j-1}^2.
\tag{24}
$$

For sufficiently small fixed $c_\rho>0$, choose $J=\lfloor c_\rho\sqrt{Nd}\rfloor$. Equations (18) and (24) then give $m_j\le m_{j-1}/2$ at large rank. Since $m_0=1$, this proves (3).

For the actual Dirichlet operator of a ball or radial annulus with outer radius at most $R$, take $X_j=G_j$. There is no radial outer cutoff. Multiplication preserves zero trace, (12) gives a barrier at least as strong as (13), and (22)--(24) use that realization's own spectral projection. This proves the asserted Dirichlet version, including the whole low spectral range and its multiplicity.

Finally, $r\le\rho\mathfrak s_N$ and $v\le N/(2\rho^6d)$ imply

$$
z=\left(\frac r{\mathfrak s_N}\right)^6\frac dN v\le\frac12,
\tag{25}
$$

which proves (4). The scalar at the origin can be defined arbitrarily in (4), a null set; the proof itself used the smooth polynomial $z$.

## Threshold corollary

The conservative thresholds in the preceding proof can be raised to any fixed pair

$$
0<\theta_0<\theta_1<81/8.
\tag{25a}
$$

For sufficiently large rank, the same global and actual Dirichlet statements give

$$
\boxed{
\left\|\mathbf1_{\{r\le\rho\mathfrak s_N\}}
\mathbf1_{\{z\le\theta_0\}}\Pi_{N,b}\right\|
\le C_{\rho,b,\theta_0,\theta_1}
e^{-c_{\rho,\theta_0,\theta_1}\sqrt{Nd}}.
}
\tag{25b}
$$

For the Dirichlet realization on a ball or radial annulus of outer radius at most $\rho\mathfrak s_N$, omit the radial indicator and use its own low spectral projection. Consequently the lower angular-potential threshold in (4) can be replaced by

$$
v\le\frac{\theta_0}{\rho^6}\frac Nd.
\tag{25c}
$$

Indeed support in $z\le\theta_1$ replaces (12) by

$$
q_{H_N}[u]\ge
\left(\frac{9d-2}{\sqrt8}-d\sqrt{\theta_1}\right)^2
\|r^{-1}u\|^2.
\tag{25d}
$$

The coefficient before squaring is positive and of order $d$ at sufficiently large rank because $\theta_1<81/8$. Equations (15)--(17) retain the same rank dependence on $z\le\theta_1$, with constants depending on $\theta_1$. Use $w=(\theta_1-\theta_0)/J$ and $t_j=\theta_1-jw$ in (19). The unchanged nesting and spectral IMS argument proves (25b).

The angular slice estimate (7) likewise strengthens to

$$
\boxed{
\|\mathbf1_{\{z_x\le\theta_0\}}u\|^2
\le C_{I,\theta_0,\theta_1}
\left(\langle u,W(x)u\rangle
+\frac1{Nd}\|u\|^2\right).
}
\tag{25e}
$$

To see this in the calculation below, support the angular cutoff in $z_x\le\theta_1$. Equation (28) then has $\sqrt{2\theta_1}$ in place of $\sqrt2$, so the gap in (29) is $x^{-1}(\alpha_N-\sqrt{2\theta_1})$. It stays uniformly positive at large rank because $\alpha_N\to9/2$. The commutator estimate (30) keeps the same rank dependence. Thus every fixed threshold below the moment floor $81/8$ is available; no endpoint assertion at $81/8$ is made.

## Instantaneous angular exclusion

For every charge label the actual free angular square is

$$
A_\alpha^2-A_\alpha=-\Delta_S+a(a-1),
\qquad a=(9d-1)/2.
\tag{26}
$$

Its degree-$\ell$ eigenvalues belong to $\{a+\ell,1-a-\ell\}$. Therefore, with $a_\alpha=A_\alpha/d$,

$$
\|a_\alpha f\|\ge\alpha_N\|f\|,
\qquad \alpha_N=(a-1)/d\ge4\quad(N\ge2).
\tag{27}
$$

Put $b_\alpha=\sqrt{d/N}\,B_\alpha$. On a vector supported where $z_x=(d/N)x^6v\le1$, its scalar square gives

$$
\|x^3b_\alpha f\|\le\sqrt2\|f\|.
\tag{28}
$$

Since $K_\alpha=x^{-1}(a_\alpha+x^3b_\alpha)$, the angular reverse triangle inequality proves

$$
\|K_\alpha f\|\ge x^{-1}(\alpha_N-\sqrt2)\|f\|.
\tag{29}
$$

Choose a fixed smooth scalar $\eta(z_x)$ equal to one on $z_x\le1/2$ and zero on $z_x\ge1$. The exact angular Leibniz rule gives

$$
\|[K_\alpha,\eta]\|
\le\frac h x\|\nabla_S\eta\|_\infty
\le C_Ih\sqrt{d/N}
=\frac{C_I}{\sqrt{Nd}}.
\tag{30}
$$

Indeed $|\nabla_Sz_x|^2\le8x^6(d/N)z_x$ on the derivative support. Apply (29) to $f=\eta u$ and write
$K_\alpha\eta u=\eta K_\alpha u+[K_\alpha,\eta]u$.
After squaring and averaging in the sixteen labels, this proves (7).

The vector $\eta u$ is allowed to leave $\operatorname{Ran}P$; its full angular first-order domain is controlled by the smooth multiplier. Replacing $K_\alpha P$ in (6) by $PK_\alpha P$ would lose this argument. Neither a projection onto a variance kernel nor its derivative occurs.

For the integral count slice $\mathbf1_{[0,M]}(W^2/h^2+J/\varepsilon)$, one has $\|Wu\|\le\sqrt M h\|u\|$. For the sampled slice $\mathbf1_{[0,M]}(W/h+J/\kappa_\Delta)$, one has $\langle u,Wu\rangle\le Mh\|u\|^2$. Both therefore satisfy the $O(h)$ squared-tail consequence of (7). This is an additional localization condition on actual small-singular-value directions, not an upper bound on their number.

## Two-sided retained band

Use the buffered preparation from the [simultaneous color and potential reduction](core-radial-count-transfer.md#simultaneous-color-and-potential-reduction). In its notation,

$$
Q=E_A\mathbf1_{[\gamma_0d^2,\infty)}(\mathcal C),
\qquad
w=g(A_{\mathrm c}/d)p_A\chi u\in\operatorname{Ran}Q,
\tag{31}
$$

where $u$ belongs to the actual low ball-Dirichlet range. The existing preparation has ordinary-degree and color buffers of order $d$, and its norm and Hamiltonian-graph errors are smaller than every prescribed power of $N^{-1}$. Multiplication by $v$ has fixed bandwidth in both buffered variables.

Equations (4) and the existing upper observation imply fixed $0<c_0<C_0$ such that, for every $L>0$,

$$
\|\mathbf1_{\{v\le c_0N/d\}}w\|
+\|\mathbf1_{\{v\ge C_0N/d\}}w\|
\le C_LN^{-L}\|u\|.
\tag{32}
$$

Increasing $C_0$ if necessary makes the two thresholds disjoint. This transfer uses the already controlled norm difference $w-u$, not commutation of the preparation with $v$.

Let $V_Q=QvQ$ on $\operatorname{Ran}Q$, and define

$$
P_{\mathrm{band}}
=\mathbf1_{[(c_0/2)N/d,\,2C_0N/d]}(V_Q).
\tag{33}
$$

The bounded polynomial filter construction in [Common angular space](core-joint-radial-transport.md#bounded-polynomial-filter) gives, for each desired $L$, a polynomial $p_L$ with

$$
\begin{gathered}
0\le p_L\le1\quad\hbox{on }[0,4/9],\qquad
\deg p_L=O_L(\sqrt{d/N}\log N),\\
p_L\ge1-N^{-L}\quad\hbox{on }[0,(c_0/2)N/d],\qquad
p_L\le N^{-L}\quad\hbox{on }[c_0N/d,4/9].
\end{gathered}
\tag{34}
$$

It is the complement of that construction's increasing filter with the indicated two thresholds. Its degree is $o(d)$, so every intermediate product stays in both buffers and

$$
p_L(V_Q)w=p_L(v)w.
\tag{35}
$$

By (32)--(35), the low spectral part of $V_Q$ discarded in (33) has norm at most $C_LN^{-L}\|u\|$. The increasing filter with thresholds $C_0N/d$ and $2C_0N/d$ gives the same estimate for the discarded high part. Thus

$$
\|(Q-P_{\mathrm{band}})w\|\le C_LN^{-L}\|u\|.
\tag{36}
$$

For completeness, this norm capture also gives the required form capture. On the fixed annulus, the actual form restriction to $Q$ has differential expression

$$
H_Q=-\tfrac12\partial_r^2+K_Q(r),\qquad
\sup_r\|K_Q(r)\|\le CN^4.
\tag{37}
$$

For $e=(Q-P_{\mathrm{band}})w$, this fixed projection commutes with radial differentiation. Nonnegativity of the full physical form gives

$$
\begin{aligned}
q_H[e]
&=\operatorname{Re}\langle e,
(Q-P_{\mathrm{band}})H_Qw
+[H_Q,Q-P_{\mathrm{band}}]w\rangle\\
&\le\|e\|\bigl(\|H_Qw\|+2\sup_r\|K_Q(r)\|\,\|w\|\bigr)
\le C_LN^{4-L}\|u\|^2.
\end{aligned}
\tag{38}
$$

The existing graph preparation bounds $H_Qw$ polynomially and $q_H[w-u]^{1/2}$ to every polynomial order. Raising $L$ in (36)--(38) therefore proves, for every fixed $K>0$,

$$
\|P_{\mathrm{band}}w-u\|
+q_H[P_{\mathrm{band}}w-u]^{1/2}
\le C_KN^{-K}\|u\|.
\tag{39}
$$

The map in (39) is injective on the complete actual low ball-Dirichlet range for large rank. If $\lambda_j^{\mathrm{band}}$ are the annular levels of the exact form restriction and $\lambda_j(R)$ the actual ball levels, min--max gives

$$
\boxed{
0\le\lambda_j^{\mathrm{band}}-\lambda_j(R)
\le C_KN^{-K},
\qquad \lambda_j(R)\le b/(2N).
}
\tag{40}
$$

This is an estimate for each whole low spectral subspace, with no multiplicity factor. On the new fixed range,

$$
\frac{c_0N}{2d}P_{\mathrm{band}}
\le P_{\mathrm{band}}vP_{\mathrm{band}}
\le\frac{2C_0N}{d}P_{\mathrm{band}},
\qquad
\mathcal C\ge\gamma_0d^2
\quad\hbox{as a form on that range}.
\tag{41}
$$

The lower potential inequality is a compressed-form statement, not pointwise support. The established full-column bounds and radial regularity continue to hold by the upper inequality and ordinary-degree bound. The original count transfers therefore apply after recomputing $W$ and $J$ for this projection, retaining every outgoing image, including lower-color and both discarded potential bands.

## Mean-drift separation

There is a further quantitative constraint from the actual radial drift, independent of the preceding scalar cutoff. Set

$$
a_\alpha=hA_\alpha,\qquad
b_\alpha=\sqrt{d/N}\,B_\alpha,\qquad
f=F/\sqrt{Nd},\qquad V=(d/N)v.
\tag{42}
$$

The actual same-charge identities read

$$
\{a_\alpha+h,b_\alpha\}=2f,\qquad
b_\alpha^2=2V,\qquad
K_\alpha^2+hK_\alpha'
=\frac{h^2\mathcal L}{x^2}+2xf+2x^4V,
\tag{43}
$$

where $\mathcal L=-\Delta_S+a(a-1)$ and the last expression is independent of the charge label. For any one of the fixed retained spaces, use

$$
m_\alpha=PK_\alpha P,\qquad
l_\alpha=(I-P)K_\alpha P,\qquad
m=\frac1{16}\sum_\alpha m_\alpha,\qquad
c_\alpha=m_\alpha-m.
\tag{44}
$$

Compress the last identity of (43) and subtract its label average. Since $W=m^2+J$, the result is the exact matrix identity

$$
\boxed{
h c_\alpha'+\{m,c_\alpha\}
=J-c_\alpha^2-l_\alpha^*l_\alpha.
}
\tag{45}
$$

The last term is necessary: a compressed charge square alone does not obey (43).

Let $\Pi_\varepsilon=\mathbf1_{[0,\varepsilon]}(L_P)$ and let $\phi$ be a normalized vector in its range. The established full charge form and mean-drift estimate give

$$
\|c_\alpha\phi\|+\|l_\alpha\phi\|
\le C\sqrt\varepsilon,
\qquad
\|m\phi\|\le C\sqrt{\varepsilon+h},
\qquad
\int_I\langle\phi,J\phi\rangle\,dx\le\varepsilon.
\tag{46}
$$

All norms here are radial $L^2$ norms. Take the absolute value of the pointwise diagonal matrix element in (45), integrate, and apply Cauchy--Schwarz to the anticommutator term. This yields

$$
\int_I|\langle\phi,c_\alpha'\phi\rangle|\,dx
\le C\left(\frac\varepsilon h+
\frac{\sqrt{\varepsilon(\varepsilon+h)}}h\right).
\tag{47}
$$

Write $\delta a_\alpha=a_\alpha-16^{-1}\sum_\beta a_\beta$ and similarly for $\delta b_\alpha$. Since the retained projection is fixed in $x$,

$$
c_\alpha=x^{-1}P\delta a_\alpha P+x^2P\delta b_\alpha P,
\tag{48}
$$

and its derivative separates the two coefficients algebraically:

$$
P\delta b_\alpha P=\frac{c_\alpha'+c_\alpha/x}{3x},
\qquad
P\delta a_\alpha P=\frac{2xc_\alpha-x^2c_\alpha'}3.
\tag{49}
$$

Because $I$ stays away from zero, (46)--(49) prove

$$
\boxed{
\int_I\left(
|\langle\phi,\delta a_\alpha\phi\rangle|
+|\langle\phi,\delta b_\alpha\phi\rangle|
\right)dx
\le C_I\eta,
\quad
\eta=\sqrt\varepsilon+\frac\varepsilon h+
\frac{\sqrt{\varepsilon(\varepsilon+h)}}h.
}
\tag{50}
$$

This holds uniformly over the entire low spectral space. For every real measurable radial multiplier $\xi$ with $\|\xi\|_\infty\le1$, the compressed operators are self-adjoint, so the same quadratic-form bound implies

$$
\boxed{
\|\Pi_\varepsilon\xi P\delta a_\alpha P\Pi_\varepsilon\|
+\|\Pi_\varepsilon\xi P\delta b_\alpha P\Pi_\varepsilon\|
\le C_I\eta=O(h^{1/3})
\quad(\varepsilon\asymp h^{5/3}).
}
\tag{51}
$$

No derivative of $\xi$ occurs: (45) is a pointwise matrix identity, and no integration by parts with $\xi$ was used. Equation (51) is a quantitative separation of the two centered constraints in their low-space matrix elements.

There is also a simple first-moment condition for every angular vector satisfying $\langle u,W(x)u\rangle\le\delta\|u\|^2$. The full row identity $a_\alpha=xK_\alpha-x^3b_\alpha$, together with (27), gives

$$
\boxed{
\langle u,V u\rangle
\ge\frac{(\alpha_N-x\sqrt\delta)_+^2}{2x^6}\|u\|^2.
}
\tag{52}
$$

Here the row norm uses the average over all sixteen labels, and $16^{-1}\sum_\alpha\|b_\alpha u\|^2=2\langle u,Vu\rangle$ exactly. Thus a small-$W$ vector requires scaled potential first moment $x^6V$ at least $81/8-O(h+\sqrt\delta)$ for fixed $x$. This is a moment bound, distinct from the support observation (7).

## Remaining constraint

The region excluded by (3) contains all sufficiently deep near-commuting localization, irrespective of angular multiplicity or auxiliary color. At $v=0$ the potential variance vanishes on the whole fermion fiber; that coefficient degeneracy cannot support actual low spectral mass inside a fixed natural core. The polynomially small radial mass-window energy cannot overcome the free charge barrier there, and (17)--(24) control the cost of making that conclusion local.

The surviving region has $v$ of order $N/d$. This does not give a positive gap for $S_B=2v-\overline B^2$: its exact kernel and arbitrarily small positive frequencies can still occur there. In the notation (42), the actual multiplier identity becomes $[\delta b_\alpha,f]=-[\delta a_\alpha,V]$. Equation (51) does not control the images of $f\phi$ or $V\phi$ outside the low radial spectral space. Thus this commutator still lacks the graph closure needed to deduce force concentration or a full variance bound. Neither the scalar localization nor the separated low-space matrix elements imply separate smallness of $\|\delta a_\alpha\phi\|$ and $\|\delta b_\alpha\phi\|$.

The new result is therefore a two-sided potential localization with actual spectral and angular-slice control. The remaining count concerns the complete radial constraint and mean transport on this high-color, two-sided-potential range. It cannot be replaced by the dimension of a scalar-potential band.
