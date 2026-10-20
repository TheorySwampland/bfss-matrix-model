# SU(4) Mellin weak current

Date: 2026-10-20. Batch: 060. Status: a positive integral construction of a family of common cluster currents, including a degree-two current with a critical inverse-square mass bound, and a precise conditional operator criterion connecting that current to an endpoint inverse. The construction uses the already fixed physical plateau geometry. It does not establish the remaining relative commutator regularity or a threshold inverse for the original SU(4) Hamiltonian. The deductions await independent review.

The unit [entry](../ENTRY.md) was read in full. The input is the accepted [bounded pair cluster current](bounded-pair-cluster-current.md); its angular positivity proof is not repeated. The separate [spectral current](su4-mellin-spectral-current.md) concerns the actual bounded-energy physical source and assembly. The [exterior current](exterior-dirichlet-current.md) records both an exact radial product endpoint and a limitation of the unmodified plateau flow.

## Positive integral

Let

$$
q=(5\Phi_{\rm pair})^{1/5},\qquad
h_N(q)=\left(1+\frac qN\right)^{-4},
\qquad
U_N(q)=\int_0^q t^4h_N(t)\,dt .
\tag{1}
$$

The fixed common geometry gives $q\asymp\rho$, convexity of $q$, exact whole-child binary plateaus, and exact pair plateaus. With the same common tree weight $w$, the established estimates are

$$
\operatorname{Hess}U_N\ge0,\qquad
\mathcal R_w[U_N]\ge c h_N(q)\rho,
\qquad
\mathcal R_w[\Phi]
=-w^{-1}\operatorname{div}
(\operatorname{Hess}\Phi\,\nabla w)
-\frac14\Delta^2\Phi .
\tag{2}
$$

For $1<m<5$, put

$$
\beta_m=B(m-1,5-m)
=\int_0^\infty\frac{v^{m-2}}{(1+v)^4}\,dv .
\tag{3}
$$

Positive integration and a change of variables give the exact formulas

$$
\begin{aligned}
\int_0^\infty N^{m-6}h_N(q)\,dN
&=\beta_mq^{m-5},
\\
\int_0^\infty N^{m-6}U_N(q)\,dN
&=\beta_m\frac{q^m}{m}.
\end{aligned}
\tag{4}
$$

Both restrictions on $m$ are substantive. At small $N$, the integrand in the second line behaves as $N^{m-2}$ on a fixed positive $q$ interval. At large $N$ it behaves as $N^{m-6}$. The same integrability permits four local derivatives away from the collision strata. Thus (4) is an identity of smooth local potentials, not just a formal Mellin transform.

Set $\Phi_m=q^m/m$. Linearity of $\mathcal R_w$ in its potential and (2)--(4) imply

$$
\boxed{
\operatorname{Hess}\Phi_m\ge0,\qquad
\mathcal R_w[\Phi_m]
\ge c\rho q^{m-5}
\ge c_m\rho^{m-4},
\qquad 1<m<5.
}
\tag{5}
$$

The existing collision cutoff argument extends this inequality to the same complete model form cores as (2). Every plateau survives because the potential is a scalar function of the same $q$. No new matching margin or different angular profile is introduced.

In particular, $\beta_2=1/3$ and

$$
\int_0^\infty N^{-4}U_N(q)\,dN
=\frac{q^2}{6}.
\tag{6}
$$

After the harmless factor three, the degree-two choice is $\Phi_2=q^2/2$. Its current mass is bounded below by $c\rho^{-2}$.

The same integral applies to the identical positive family in the [fixed-rank cluster plateau current](fixed-rank-cluster-plateau-current.md), so (5) holds at the model level for every fixed rank. The physical spectral-current application below remains the proved SU(4) construction.

## Model source norm

Let $S$ be the complete retained product charge in a chart, and write

$$
A_m=\frac12(\nabla\Phi_m\cdot p+p\cdot\nabla\Phi_m),
\qquad
D_m=i[S,A_m],
\qquad
M_m=\operatorname{Hess}\Phi_m.
\tag{7}
$$

On a deep binary plateau these operators act only in the outer center. On a pair plateau they act in the macro centers. The unresolved child Hamiltonian remains complete and commutes with the scalar current there.

The exact positive current form is

$$
\mathcal E_m[f]
=\int w^2M_m\left(\nabla\frac f w,
\nabla\frac{\overline f}w\right)
+\int\mathcal R_w[\Phi_m]|f|^2.
\tag{8}
$$

It obeys

$$
\mathcal E_m[f]\ge
c_m\|\rho^{(m-4)/2}f\|^2.
\tag{9}
$$

The radial part of its Hessian is explicit:

$$
M_m
=(m-1)q^{m-2}\,dq\otimes dq
+q^{m-1}\operatorname{Hess}q.
\tag{10}
$$

The first term controls the derivative along $\nabla\Phi_m$. The finite angular jets also give
$M_m^2\le C_m\rho^{m-2}M_m$.
After writing $f=w(f/w)$, the scalar part of $A_m$ is of order $\rho^{m-2}f$. The possible singular child derivatives of $\log w$ are killed by the exact inactive normal and mixed blocks, exactly as in the input source estimate. Equations (5) and (10) therefore give

$$
\boxed{
\|\rho^{-m/2}A_mf\|^2
\le C_m\mathcal E_m[f],\qquad
\|\rho^{-m/2}D_mf\|^2
\le C_mR_0^{-2}\mathcal E_m[f]
}
\tag{11}
$$

on an exterior $\rho\ge R_0$. A fixed inner modification contributes the usual compactly supported product-form term. These are estimates on the entire child graph; they do not insert a child spectral projection.

For $m=2$, the source weight in (11) is exactly one:

$$
\mathcal E_2[f]\ge c\|\rho^{-1}f\|^2,
\qquad
\|\rho^{-1}A_2f\|
\le C\mathcal E_2[f]^{1/2}.
\tag{12}
$$

This is stronger information for the present threshold problem than the degree-five first-moment bound alone. It supplies a candidate homogeneous energy norm in which one physical inverse radius is a bounded source.

## Exterior error budget

The degree-two scaling changes the cost of the already established source and comparison terms. On $\rho\asymp R$, suppose a retained source has the actual bound $R^{-5/2}n_R$. Its pairing with $A_2f$ has size at most

$$
CR^{-3/2}n_R\,\mathcal E_{2,R}[f]^{1/2}
\le \varepsilon\mathcal E_{2,R}[f]
+C_\varepsilon R^{-3}n_R^2 .
\tag{13}
$$

A comparison field with Hilbert norm and active macro derivative both bounded by $R^{-3/2}n_R$ has a degree-two quadratic current of size $CR^{-3}n_R^2$. The required active macro derivative is stronger than an unrestricted complementary charge-graph bound of order $R^{-1}n_R$. The latter alone would give an error of order $R^{-2}n_R^2$, which is not small relative to (12).

Thus the useful target after actual physical assembly is

$$
\text{error}\ \le\
\varepsilon\mathcal E_2
+C_\varepsilon\sum_RR^{-3}n_R^2,
\tag{14}
$$

with the ordinary partition derivatives combined through the actual matched connection before estimating them. If the physical weighted graph accounting identifies the last sum with a constant times $\|\rho^{-3/2}u\|^2$, it is smaller by $R_0^{-1}$ than the critical mass outside a large fixed radius. The source and spectral-current companion addresses precisely this step. Neither the eigenvector-only source theorem nor an unmatched ordinary partition gives (14) for arbitrary physical vectors by itself.

The [spectral-current construction](su4-mellin-spectral-current.md) supplies this accounting for arbitrary vectors in a fixed smooth bounded-energy band. Its charge-orbit and macro-derivative estimates give an actual symmetric weak commutator form with

$$
\mathfrak b_{M,F}
\ge c_MF(H_4)\rho^{-2}F(H_4)-K_{M,F},
\qquad K_{M,F}\ \text{compact}.
\tag{14a}
$$

This is a weak form statement with the quantitative exterior error (14). It is not yet the commutator of a self-adjoint generator satisfying the relative regularity used next.

## Conditional endpoint criterion

The operator implication needed after an actual current realization has a short direct proof. It also shows why a positive form estimate alone is insufficient.

Let $H$ and $A$ be self-adjoint and let

$$
B=i[H,A]>0
\tag{15}
$$

be a positive commutator form. Assume the actual form domains and the $C^1(A)$ resolvent calculus justify the damped inverses
$G_\varepsilon(z)=(H-z-i\varepsilon B)^{-1}$
and their weak commutator identities. One sufficient setting is a semibounded $H$, a form bound $B\le C(H+c)$, preservation of the form domain by the $A$ group, and the corresponding form differentiability.

Assume also the homogeneous second-current bound

$$
|\langle u,i[B,A]v\rangle|
\le C\|B^{1/2}u\|\|B^{1/2}v\|.
\tag{16}
$$

For a bounded source map $W$, require the two weak bounds

$$
\|W^*u\|\le C_W\|B^{1/2}u\|,
\qquad
\|W^*Au\|\le C_{A,W}\|B^{1/2}u\|.
\tag{17}
$$

The second is a statement that $AW$ maps into the homogeneous form dual. It does not require $W$ to map every Hilbert-space vector into the ordinary domain of $A$. Smoothing in the $A$ group justifies the following pairings and then removes that smoothing.

For $\operatorname{Im}z>0$, let
$F_\varepsilon=W^*G_\varepsilon(z)W$ and
$f_\varepsilon=\|F_\varepsilon\|$.
The imaginary part of the damped equation gives, for both the inverse and its adjoint,

$$
\|B^{1/2}G_\varepsilon W\|
+\|B^{1/2}G_\varepsilon^*W\|
\le C\varepsilon^{-1/2}f_\varepsilon^{1/2}.
\tag{18}
$$

Combining (18) with the first bound in (17) also gives
$f_\varepsilon\le C/\varepsilon$, uniformly in $z$.
The exact derivative identity is

$$
G_\varepsilon'
=-[A,G_\varepsilon]
+i\varepsilon G_\varepsilon[A,B]G_\varepsilon.
\tag{19}
$$

The second source bound in (17) controls the first term after compression by $W$. The relative bound (16) controls the second. Consequently

$$
\|F_\varepsilon'\|
\le C\varepsilon^{-1/2}f_\varepsilon^{1/2}
+Cf_\varepsilon
\le C(1+\varepsilon^{-1/2})(1+f_\varepsilon).
\tag{20}
$$

The coefficient is integrable at zero. Starting at any fixed positive $\varepsilon_0$, backward Gronwall and (18)--(20) give a uniform bound and a uniform norm limit as $\varepsilon\downarrow0$. For each fixed nonreal $z$, the ordinary form-resolvent limit identifies that limit with $W^*(H-z)^{-1}W$. Taking adjoints handles the lower half-plane. Thus, under the stated operator hypotheses,

$$
\boxed{
\sup_{\operatorname{Im}z\ne0}
\|W^*(H-z)^{-1}W\|<\infty .
}
\tag{21}
$$

For a globally realized degree-two current with $B$ represented by (8), equations (12) are exactly the two candidate bounds (17) for $W=\rho^{-1}$. The assumption (16), the global domain realization, and any compact-core completion remain additional obligations.

## Physical application boundary

The Mellin integral proves (5)--(12) with the existing common plateau geometry. The error calculation (13) identifies a full inverse power of room at the weak critical mass scale, provided the actual source and active derivative estimates are supplied.

It does not remove a compact negative part of the physical current. An estimate $B\ge c\rho^{-2}-K_{\rm compact}$ cannot be substituted for (15) in the damping argument. Nor does positivity imply the relative regularity (16). The exterior-current companion gives a specific plateau example where the natural gradient flow fails that bound: the flow crosses a flat Hessian boundary transversely, while a normal derivative coefficient turns on from zero. This is a limitation of that unmodified generator, not an obstruction to every possible physical current with additional child terms.

Accordingly, the present construction does not supply a compact-core Fredholm return or eliminate the true parent eigenspace. The exact inherited-return construction and its finite border remain in force. The new route isolates a stronger physical current scale, an absorbable exterior error budget, and the precise operator hypothesis that must be achieved before it can replace that return.
