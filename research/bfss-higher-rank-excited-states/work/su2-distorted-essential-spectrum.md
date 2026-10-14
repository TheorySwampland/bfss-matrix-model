# SU(2) distorted essential spectrum

Date: 2026-10-14. Batch: 039. Status: new derivation, awaiting independent review. This note identifies the Fredholm essential spectrum of the actual global balanced SU(2) operator. The unit [ENTRY](../ENTRY.md) was read in full.

## Result

Let $H_\theta=H_2(i\theta)$ be the operator associated with the common physical form constructed in [global SU(2) balanced form](su2-global-balanced-form.md). For a sufficiently small fixed $\theta\in\mathbb R$, including either sign and zero,

$$
\boxed{
\sigma_{\mathrm{ess,F}}(H_\theta)
=e^{-2i\theta}[0,\infty).
}
\tag{1}
$$

Here $\sigma_{\mathrm{ess,F}}$ means the set where $H_\theta-z:D(H_\theta)\to\mathcal H_{\mathrm{phys}}$ fails to be Fredholm. Off this ray the Fredholm index is zero. The proof uses the full center Clifford module and all angular modes. It has no angular cutoff and no final artificial tube or radial boundary.

The new operator estimates are a coercive actual complementary form, a two-sided vacuum Schur bound, and an inverse outside a sufficiently large compact set. The ray inclusion uses actual operator-domain singular sequences. Thus (1) is more than a formal rotation of the free center expression. It does not exclude positive eigenvalues of the original operator or identify an all-rank essential spectrum.

The geometric input is the exact metric and half-density calculation in [SU(2) balanced chart](su2-balanced-chart.md). The argument below repeats the needed complex coefficient estimates directly; a real gap inequality is not analytically continued.

## Exterior and exact projection

Keep the fixed constants $K,R_0$ and the principal-color coordinates of the global form note. In the separated chart,

$$
c=re\in\mathbb R^9,\qquad
Y=(y_2,y_3)\in(e^\perp)^2,\qquad
\delta=|Y|.
$$

Choose a smooth invariant exterior radius $\varrho\asymp |X|$ outside a compact set, with bounded gradient, equal to $r$ whenever $r\ge3R_0$ and $\delta\le3K/4$. Such a radius is obtained there from

$$
\varrho=|X|+\zeta(X)(r-|X|),
\tag{2}
$$

where $\zeta=1$ on that smaller tube and has support in $r>2R_0$, $\delta<K$. Extend smoothly inside the fixed compact set. The principal singular value $r$ enters (2) only inside the separated support of $\zeta$, where it is smooth. The fixed cutoffs and $r-|X|=O(K^2/r)$ give $d\varrho-d|X|=O_K(r^{-1})$ there. Hence $|d\varrho|$ is bounded, its large level sets are regular, and each such level set is compact.

For $R$ sufficiently large define the temporary full exterior

$$
\Omega_R=\{\varrho>R\}.
$$

Let $\mathcal Q_R$ be the physical Dirichlet form domain, defined by completing physical smooth compact vectors in this exterior in the original physical form norm. It retains the entire region outside the fast tube. Restrictions of all the small-parameter forms have this same domain.

Flatten the exact principal-axis density before defining the projection. Write the fast operator as

$$
H_f(c)=\frac12p_Y^2+r^2|Y|^2+rM(e).
\tag{3}
$$

Its full zero space is the normalized bosonic Gaussian times the fast fermion ground line, tensored with the full center Clifford space $E$. Let $v_c:E\to\mathcal H_{\mathrm{fast},c}$ denote this isometry. The residual SO(2) condition is satisfied by the fast ground, and the color-axis reversal is retained as the finite Weyl rule on the slow coefficient. The complete oscillator gap is

$$
H_f(c)\ge\gamma r(1-P_0(c)),
\qquad P_0(c)=v_cv_c^*,
\tag{4}
$$

for some $\gamma>0$. The projection in (4) includes all of $E$.

Choose a smooth invariant even cutoff $\kappa(Y)$ equal to one for $\delta\le K/8$ and supported in $\delta<K/4$. Put

$$
j_c=N(r)\kappa v_c,\qquad
N(r)=\|\kappa v_c\|_{\mathrm{fiber}}^{-1},
\qquad
(Jf)(c,Y)=j_c(Y)f(c).
\tag{5}
$$

The normalization is scalar on $E$. Extend $Jf$ by zero beyond the tube, and undo density flattening to regard it as an actual physical vector. On its support $\varrho=r$ exactly. Thus $J$ is defined from the Weyl-equivariant slow space

$$
\mathcal F_R=L^2(\{|c|>R\};E)_{\mathrm W}
$$

into the full physical exterior space, with

$$
J^*J=1,\qquad P=JJ^*,\qquad Q=1-P.
\tag{6}
$$

There is no radial taper in (5). Multiplying $J$ by such a taper would destroy the projection identity (6).

All constructions descend through the residual gauge and normalizer identifications. In particular, $Q$ contains every fast excitation and the entire outer region, rather than a truncated oscillator complement.

## Vacuum connection and domain

The fast ground line admits a smooth Spin(9)-equivariant unit section on $S^8$. Indeed, the stabilizer is Spin(8), and its action on this one-dimensional line is a continuous unitary character. The character is trivial because Spin(8) is connected and semisimple. Transporting a fixed stabilizer-invariant unit vector therefore defines the section globally. The center space $E$ is kept in fixed spinor coordinates; no moving basis is imposed on it.

In this trivialization the Berry connection vanishes:

$$
j_c^*D_cj_c=0.
\tag{7}
$$

For the radial component this follows from real Gaussian normalization. The angular component is a Spin(9)-invariant one-form on $S^8$, and there is no nonzero Spin(8)-invariant covector in its tangent representation. The invariant even cutoff and its real normalization preserve this argument. The Weyl rule may give a finite holonomy on the quotient by $c\mapsto-c$; it is kept in $\mathcal F_R$ and does not create a local connection term.

Here $D_c$ is the horizontal center derivative, including the normal-bundle transport of $Y$. Gaussian differentiation and finite-dimensional smoothness give, for the finitely many orders used below,

$$
\begin{aligned}
\|D_c^k j_c\|_{\mathrm{fiber}}&\le C_k r^{-k},\\
\||Y|^mD_c^k j_c\|_{\mathrm{fiber}}
&\le C_{m,k}r^{-m/2-k}+C_{m,k}e^{-cr},\\
\|j_c-v_c\|_{\mathrm{fiber}}
+\|H_f(c)j_c\|_{\mathrm{fiber}}
&\le Ce^{-cr}.
\end{aligned}
\tag{8}
$$

Polynomial factors from differentiating $\kappa$ are absorbed into a smaller exponential rate. In particular, $q_f[j_c]\le Ce^{-cr}$.

Let $\eta_b^2+\eta_o^2=1$ be an invariant fast IMS partition, with $\eta_b=1$ for $\delta\le K/3$ and support in $\delta<2K/3$. On $\Omega_R$ there is no radial transition. The balanced part lies strictly where the deformation is exact and where $\varrho=r$.

The inner form norm is equivalent to $T_C+q_f+1$, while on the outer support it is equivalent to $t_0+V+1$, as proved in the global form note. Differentiating

$$
J^*u=J^*(\eta_bu)
$$

and using (8) proves that

$$
J^*:\mathcal Q_R\longrightarrow
\mathcal V_R:=H^1_0(\{|c|>R\};E)_{\mathrm W},
\qquad
J:\mathcal V_R\longrightarrow\mathcal Q_R
\tag{9}
$$

are bounded. These statements first hold on physical compact cores. Completion preserves them, including the trace at $\varrho=R$, because that trace is $r=R$ on the embedding support. Consequently $P$ and $Q$ preserve the actual form domain and

$$
\mathcal Q_R=J\mathcal V_R\mathbin{\dotplus}Q\mathcal Q_R.
\tag{10}
$$

No invariance of the operator domain under $P$ is asserted or needed.

## Actual complex complement

Write $a=e^{-2i\theta}$ and $b=e^{i\theta}$. On the balanced support the exact coefficients give

$$
q_{i\theta}=aT_C+bq_f+\mathcal R_{\mathrm{kin},\theta}
+a\,\det(Y^TY)+e^{-i\theta/2}V_F(Y),
\tag{11}
$$

where

$$
|\mathcal R_{\mathrm{kin},\theta}[u]|
\le C_KR^{-2}T_C[u]+C_K\|u\|^2.
\tag{12}
$$

Equation (12) is an estimate of the explicit holomorphic angular/gauge metric coefficients and the exact half-density multiplier. Its principal derivatives are horizontal center derivatives. There is no independent fast kinetic error.

Multiplying (11) by $e^{-i\theta}$ yields

$$
\operatorname{Re}\bigl(e^{-i\theta}q_{i\theta}[\eta_bw]\bigr)
\ge\left(\cos3\theta-C_KR^{-2}\right)T_C[\eta_bw]
+q_f[\eta_bw]-C_K\|\eta_bw\|^2.
\tag{13}
$$

For $w\in Q\mathcal Q_R$, $\eta_bJ=J$ implies

$$
J^*(\eta_bw)=0
\tag{14}
$$

exactly. Comparing $j_c$ with $v_c$ in (8), then applying (4) fiberwise, gives

$$
q_f[\eta_bw]\ge\frac{\gamma}{2}
\|r^{1/2}\eta_bw\|^2
\tag{15}
$$

after increasing $R$. This estimate is independent of angular momentum.

On the outer support, $V\ge c_K|X|^2$ and $\|V_F(\Phi_{i\theta}X)\|\le C|X|$. Uniform ellipticity of the explicit complex kinetic coefficients and the direct transformed-potential formula give, for small $|\theta|$,

$$
\operatorname{Re}\bigl(e^{-i\theta}q_{i\theta}[\eta_ow]\bigr)
\ge c(t_0+V)[\eta_ow]-C_K\|\eta_ow\|^2.
\tag{16}
$$

For example, each of the two nonnegative monomials in the exact potential has a coefficient with positive rotated real part for sufficiently small $|\theta|$. This uses their explicit coefficients at $i\theta$, rather than continuing a real order relation.

The complex IMS remainder is bounded. Equations (13)–(16), together with $\varrho\asymp|X|$, therefore imply

$$
\operatorname{Re}\bigl(e^{-i\theta}q_{i\theta}[w]\bigr)
+C_K\|w\|^2\ge c\|w\|_{\mathcal E_R}^2,
\tag{17}
$$

where

$$
\|w\|_{\mathcal E_R}^2
=T_C[\eta_bw]+q_f[\eta_bw]
+(t_0+V)[\eta_ow]+\|\varrho^{1/2}w\|^2,
\qquad
\mathcal E_R=Q\mathcal Q_R.
\tag{18}
$$

This is a complete norm equivalent to the restricted physical form norm. In particular, (15) also controls the separate inner fast kinetic and quadratic potential on the complement: since $\|M(e)\|\le C$,

$$
t_Y[\eta_bw]+\|rY\eta_bw\|^2
\le q_f[\eta_bw]+C\|r^{1/2}\eta_bw\|^2
\le Cq_f[\eta_bw].
\tag{19}
$$

Define $A_{\theta,R}$ as the operator associated with the restriction of $q_{i\theta}$ to $\mathcal E_R$. This is the rigorous meaning of $QH_\theta Q$ here. Given $M<\infty$, choose $R\ge R(M)$ so that the norm term in (17) and $|z|\|w\|^2$, $|z|\le M$, are absorbed by $\|\varrho^{1/2}w\|^2$. Complex Lax–Milgram gives

$$
R_Q(z)=(A_{\theta,R}-z)^{-1}:
\mathcal E_R^*\longrightarrow\mathcal E_R,
\qquad
\|R_Q(z)\|_{\mathcal E_R^*\to\mathcal E_R}\le C_M.
\tag{20}
$$

All dual spaces use the $L^2$ pivot. In particular,

$$
\begin{aligned}
\|R_Q(z)\|_{L^2\to L^2}&\le C_MR^{-1},\\
\|\varrho^{1/2}R_Q(z)\|_{L^2\to L^2}&\le C_MR^{-1/2},\\
\|\varrho^{1/2}R_Q(z)\varrho^{1/2}\|_{L^2\to L^2}
&\le C_M.
\end{aligned}
\tag{21}
$$

The last expression is first interpreted through (20). The adjoint estimates follow either from the same calculation at $-\theta$ or by duality.

The embedding $\mathcal E_R\hookrightarrow L^2$ is compact: its last norm term controls tails, and on each bounded configuration set the actual physical form controls ambient local $H^1$, so Rellich applies. Thus the actual complementary operator also has compact resolvent. Compactness is useful context; the Schur inversion below uses the stronger uniform form bound (20).

## Vacuum block and mixed form

Let $K_R=-\tfrac12\Delta_c$ on $\mathcal F_R$, with the Dirichlet form domain $\mathcal V_R$ and its Weyl rule. Define

$$
\eta(f)^2
=\|r^{-3/2}\nabla_cf\|^2+\|r^{-1}f\|^2.
\tag{22}
$$

The exact metric gives the following two estimates, uniformly for all $f,g\in\mathcal V_R$:

$$
\left|q_{i\theta}[Jg,Jf]-aK_R[g,f]\right|
\le C\eta(g)\eta(f),
\tag{23}
$$

and

$$
\begin{aligned}
|q_{i\theta}[w,Jf]|&\le C\|w\|_{\mathcal E_R}\eta(f),\\
|q_{i\theta}[Jg,w]|&\le C\eta(g)\|w\|_{\mathcal E_R},
\qquad w\in\mathcal E_R.
\end{aligned}
\tag{24}
$$

Here and below sesquilinear forms are conjugate-linear in the first entry. The estimates can be checked term by term without projecting a formal asymptotic series.

For (23), (7) removes the center first-order Berry term and

$$
T_C[Jg,Jf]=K_R[g,f]
+\frac12\int
\langle (D_cj_c)g,(D_cj_c)f\rangle_{\mathrm{fiber}}\,dc.
\tag{25}
$$

The last coefficient is $O(r^{-2})$. To see the relevant metric orders, put $G=Y^TY$, $S=r^2I-G$, and $p_{\mathrm{ang}}=\xi/r$ in the exact angular/gauge squares. Their difference from $\tfrac12|p_{\mathrm{ang}}|^2$ has a principal center coefficient $O(|Y|^2/r^2)$, a center-spin coefficient $O(|Y|/r^2)$, and a scalar spin coefficient $O(r^{-2})$. The same orders hold for their complex transformed coefficients on this fixed tube, by the uniformly convergent inverse of $I-e^{-3i\theta}G/r^2$.

The Gaussian moments in (8) make the compressed principal coefficient $O(r^{-3})$, the possible first-order coefficient $O(r^{-5/2})$, and the scalar coefficient $O(r^{-2})$. The exact density multiplier is $O(r^{-2})$, and the quartic fast expectation is $O(r^{-2})$. The diagonal expectation of $V_F(Y)$ vanishes by evenness of $\kappa v_c$ in $Y$. Finally, $H_fj_c$ is exponentially small. These bounds give exactly the two weights in (22), including the factorization $r^{-5/2}=r^{-3/2}r^{-1}$ of the mixed coefficient.

For (24), first consider the leading center form. Since $J^*w=0$, differentiation gives

$$
j_c^*D_cw=-(D_cj_c)^*w
\tag{26}
$$

in the weak sense. The term containing $j_c\nabla_cf$ can therefore be bounded by

$$
C\|r^{1/2}w\|\,\|r^{-3/2}\nabla_cf\|.
\tag{27}
$$

The other center term contains $(D_cj_c)f$ paired with $D_cw$, and is bounded by $C\|w\|_{\mathcal E_R}\|r^{-1}f\|$. There is no second derivative of $f$ in this form calculation.

The linear transverse fermion term obeys

$$
\|V_F(Y)j_cf\|_{\mathrm{fiber}}
\le Cr^{-1/2}|f|,
\tag{28}
$$

which gains a further $r^{-1/2}$ when paired with $w$ using the gap weight in (18). The quartic term, the fast cutoff error and the density term are smaller. For the remaining kinetic form, the fixed-tube principal coefficient is $O_K(r^{-2})$ and is paired with a controlled horizontal derivative of $w$; since $r^{-2}\le r^{-3/2}$, it is bounded by (22). Its spin first-order and scalar terms obey the same or stronger bounds. The support of every coefficient containing $j_c$ lies where $\eta_b=1$, so (18) controls precisely the needed derivatives of $w$ there.

This proves the first line of (24). The second follows from the same coefficient calculation, or from the form-adjoint identity $q_{i\theta}^*=q_{-i\theta}$. Both sides use the actual restricted form, including the full finite fermion matrices.

## Schur inverse

Regard the mixed forms as bounded maps

$$
M_\theta:\mathcal V_R\to\mathcal E_R^*,
\qquad
N_\theta:\mathcal E_R\to\mathcal V_R^*.
$$

Their defining pairings are $q_{i\theta}[w,Jf]$ and $q_{i\theta}[Jg,w]$, respectively. In general $N_\theta=M_{-\theta}^*$, rather than $M_\theta^*$. The shift $-z$ has no mixed block because $J$ is an isometry and $w\perp\operatorname{Ran}J$.

The exact form Schur complement is

$$
F_{\theta,R}(z)
=aK_R-z+V_{\theta,R}(z),
\tag{29}
$$

where

$$
V_{\theta,R}(z)
=\bigl(J^*H_\theta J-aK_R\bigr)
-N_\theta R_Q(z)M_\theta.
\tag{30}
$$

Every product in (30) is a bounded form-space product. Equations (20), (23), and (24) prove

$$
\boxed{
|V_{\theta,R}(z)[g,f]|
\le C_M\eta(g)\eta(f),
\qquad |z|\le M.
}
\tag{31}
$$

In particular,

$$
\|V_{\theta,R}(z)\|_{\mathcal V_R\to\mathcal V_R^*}
\le C_MR^{-2},
\tag{32}
$$

where $\|f\|_{\mathcal V_R}^2=K_R[f]+\|f\|^2$. The constants are independent of $R$ once it is sufficiently large.

Fix $z\notin a[0,\infty)$. The self-adjoint nonnegative Dirichlet operator $K_R$ gives

$$
\|(aK_R-z)^{-1}\|_{\mathcal V_R^*\to\mathcal V_R}
\le\sup_{\lambda\ge0}\frac{1+\lambda}{|a\lambda-z|}
=:C_{\theta,z}<\infty,
\tag{33}
$$

uniformly in the exterior radius and in all angular sectors. Choose $M>|z|$ and then enlarge $R$ until $C_{\theta,z}C_MR^{-2}<1$. Equations (32)–(33) invert (29) by a Neumann series.

Together with (20), exact block elimination now inverts the full exterior form map

$$
H_{\theta,R}^{D}-z:\mathcal Q_R\to\mathcal Q_R^*.
\tag{34}
$$

For a right side in physical $L^2$, the reconstructed vector belongs to the associated operator domain by its defining form identity. Thus

$$
\boxed{
H_{\theta,R}^{D}-z
\text{ is invertible on physical }L^2(\Omega_R)
\quad\text{for }z\notin a[0,\infty)
\text{ and sufficiently large }R=R(z).
}
\tag{35}
$$

The radius may depend on $z$. This suffices for Fredholmness.

There is no claim that the decaying second-order term in (30) is compact from $H^1$ to $H^{-1}$. That claim would fail on localized high-frequency sequences. The valid mechanism in (35) is its small exterior form norm. The estimate uses the whole $H^1$ norm and therefore retains unbounded angular momentum.

## Compact interface

The temporary exterior boundary can now be removed. Choose smooth invariant cutoffs $\chi_i,\chi_e$ with $\chi_i^2+\chi_e^2=1$, with $\chi_i$ supported in a bounded ambient region and $\chi_e$ vanishing near the exterior boundary in (35). All cutoff derivatives have bounded full-configuration support because $\varrho\asymp|X|$. Choose a larger bounded interior domain containing the support of $\chi_i$, and let $R_i(-C)$ be an interior Dirichlet resolvent at a sufficiently negative real number.

Set

$$
G(z)=\chi_iR_i(-C)\chi_i
+\chi_e(H_{\theta,R}^{D}-z)^{-1}\chi_e.
\tag{36}
$$

Cutoff extension maps these local resolvent outputs into the domain of the global associated operator. The interior resolvent is compact. On a compact set away from the auxiliary boundaries, the global coefficients form a smooth uniformly strongly elliptic system with bounded matrix potential. Interior elliptic regularity therefore gives local $H^2$ bounds for both resolvents in (36). The physical invariant subspace causes no loss: averaging an arbitrary test vector over the compact gauge group reduces the weak equation to the physical one.

It follows that

$$
[H_\theta,\chi_j]R_j:
L^2\longrightarrow L^2
\quad\text{is compact},
\tag{37}
$$

because the commutator is first order with compact support and local $H^2$ embeds compactly into local $H^1$. Consequently,

$$
(H_\theta-z)G(z)=1+\text{compact}.
\tag{38}
$$

The extra interior term is $(-C-z)\chi_iR_i(-C)\chi_i$ and is compact as well. Applying the same construction to $H_\theta^*=H_{-\theta}$ at $\bar z$ and taking adjoints supplies a left regularizer modulo compact operators. Hence $H_\theta-z$ is Fredholm whenever $z\notin a[0,\infty)$.

The complement of the ray is connected. It contains a sufficiently negative point in the resolvent set by the global closed sectorial form estimate. The Fredholm index is locally constant there, hence is zero throughout. This proves the off-ray part of (1) on the original global physical domain.

## Singular sequence on the ray

Fix $E\ge0$ and choose $k\in\mathbb R^9$ with $|k|^2/2=E$. Let $\phi\in C_c^\infty(\mathbb R^9)$ have unit norm. Choose $R_n\to\infty$ and $L_n\to\infty$ with $L_n/R_n\to0$, and define a center packet near $R_ne_0$ by

$$
f_n^+(c)=L_n^{-9/2}
\phi\!\left(\frac{c-R_ne_0}{L_n}\right)e^{ik\cdot c}u,
\qquad \|u\|_E=1.
\tag{39}
$$

Pair it with its prescribed Weyl image near $-R_ne_0$, and divide by $\sqrt2$, to obtain a normalized physical slow coefficient $f_n$. The two supports are disjoint for large $n$. Its Sobolev norms through order two are bounded, and

$$
\|(K_R-E)f_n\|\longrightarrow0.
\tag{40}
$$

The case $E=0$ uses $k=0$ and the same increasing packet width.

Set $\Psi_n=Jf_n$, with the exact normalized cutoff vacuum (5). These are smooth compact physical vectors in $D(H_\theta)$, with

$$
\|\Psi_n\|=1,\qquad \Psi_n\rightharpoonup0.
\tag{41}
$$

For completeness, the stronger operator estimate needed here follows from the same exact coefficients and the second derivatives in (8). If $f$ is supported where $r\asymp L\to\infty$, then

$$
\|(H_\theta J-JaK_R)f\|
\le C L^{-1/2}
\sum_{m=0}^2\|\nabla_c^mf\|.
\tag{42}
$$

Indeed, the leading center defect differentiates $j_c$ once or twice and is $O(L^{-1}\|\nabla f\|+L^{-2}\|f\|)$. The largest multiplier defect is $V_F(Y)j_c$, of norm $O(L^{-1/2})$. The quartic and exact density terms are $O(L^{-2})$. The angular metric coefficients and their differentiated coefficients have the moment bounds used in (23), now applied to at most two center derivatives; their contribution is smaller than the right side of (42). The fast cutoff defect is exponentially small. No fast derivative error of order one is present in the exact metric.

Applying (42) with $L\asymp R_n$ and using (40) yields

$$
\|(H_\theta-aE)\Psi_n\|\longrightarrow0.
\tag{43}
$$

A closed Fredholm operator cannot have normalized weakly null vectors satisfying (43): closed range gives a lower bound away from its finite-dimensional kernel, while the projections of $\Psi_n$ onto that kernel tend to zero. Thus every $aE$, including zero, belongs to the Fredholm essential spectrum. Together with (38), this proves (1).

## Scope

The construction now has a global common physical form, an actual complementary inverse, a vacuum Schur remainder small at infinity, compact interface gluing, and operator-domain singular sequences. These establish the rank-two Fredholm essential-spectrum formula without assuming continuum rotation in advance.

The argument retains the full finite center Clifford space and its Weyl rule. It does not require a scalar angular sector, bounded angular momentum, a separately finite fast bosonic energy on the vacuum channel, or projection invariance of the Hamiltonian domain. The separate fast energy is controlled only on the complement, where the actual gap justifies it.

No analogous higher-rank formula follows merely by inserting this child operator in a binary tube. The unbounded child geometry and its external kinetic coupling still require the recursive estimates identified in the global form note.
