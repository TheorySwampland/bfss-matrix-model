# Exact child outer current

Date: 2026-10-16. Batch: 050. Status: a uniform first-moment estimate from the exact product charge source, an actual cubic-current budget for the unreduced SU(3) child, and an improved comparable-scale current comparison with signed IMS cancellation. The [ENTRY](../ENTRY.md) was read in full. Global positivity of a matched Graf field is not proved here. These deductions await independent review.

## Exact internal operator

Let
$K=B+T_y$, where $B\ge0$ is the complete physical internal Hamiltonian and
$T_y=-\Delta_y/2$ on $\mathbb R^d$, $d\ge9$.
For the SU(4) $3+1$ channel, $B=H_3^{\rm phys}$ and $d=9$.
The internal Hilbert space, all its thresholds, and its whole continuous spectrum remain unchanged.

Use one physical product charge
$S=S_B+S_y$, with
$S^2=K$, $S_B^2=B$, $S_y^2=T_y$, and the graded anticommutation
$\{S_B,S_y\}=0$.
Let $(f_I,h_I,F_I,G_I)$ be a finite charge-orbit family satisfying

$$
Sf_I=h_I+F_I,\qquad
Sh_I=E f_I+G_I,\qquad
h_I=\pm\sqrt E\,f_{I'},\qquad
G_I=\pm\sqrt E\,F_{I'},\qquad 0<E\le M .
\tag{1}
$$

The same permutation and sign in the last two identities follow by applying the same extraction to the actual normalized-charge orbit. The input coefficient belongs to the full product form domain $D(K^{1/2})$. Both source columns are retained.

The result below is

$$
\boxed{
\sum_I\left(\|r^{1/2}f_I\|^2+
\|r^{3/2}\nabla_y f_I\|^2\right)
\le C_{d,M,R_0}
\sum_I\left(\|\langle r\rangle^{5/2}F_I\|^2+
\|f_I\|_{D(K^{1/2})}^2\right),
}
\tag{2}
$$

provided the source norm on the right is finite. Here $r=|y|$, the proof uses its exterior part $r\ge R_0>1$, and the final unweighted graph term pays a fixed inner cutoff. There is no separation of $E$ from an internal threshold and no child-position weight. The constant has no singular factor as $E\downarrow0$.

## Bounded coefficient regularization

For $N\ge1$, set

$$
a_N(r)=\frac{r^4}{(1+r/N)^4},\qquad
A_N=\tfrac12\left(a_N(r)\widehat y\cdot p_y+
p_y\cdot a_N(r)\widehat y\right).
\tag{3}
$$

Modify this field smoothly inside $r<R_0$, with uniform bounds there. At fixed $N$, its first-order coefficients are bounded: $a_N(r)\to N^4$ as $r\to\infty$. Thus $A_N$ and $i[S,A_N]$ map the existing center $H^1$ graph into $L^2$; no unknown first spatial moment is required to define the source pairings.

Write $s=r/N$. Direct differentiation gives

$$
a_N'=\frac{4r^3}{(1+s)^5},\qquad
a_N'''=\frac{24r(1-3s+s^2)}{(1+s)^7}
\le\frac{24a_N}{r^3}.
\tag{4}
$$

Let $u=r^{(d-1)/2}f$ be the radial half-density. In these coordinates the exterior current of $T_y$ is

$$
\begin{aligned}
\mathcal C_N[f]
={}&\int a_N'|\partial_r u|^2
+\frac{a_N}{r^3}|\nabla_\omega u|^2\\
&+\int\left(
\frac{(d-1)(d-3)}4\,\frac{a_N}{r^3}
-\frac14a_N'''\right)|u|^2 .
\end{aligned}
\tag{5}
$$

All integrals include the internal Hilbert norm. Consequently

$$
\mathcal C_N[f]\ge
\int a_N'|\partial_r u|^2+
\frac{a_N}{r^3}|\nabla_\omega u|^2+
c_d\frac{a_N}{r^3}|u|^2,\qquad
c_d=\frac{(d-1)(d-3)}4-6>0 .
\tag{6}
$$

In particular $c_9=6$ and $c_{18}=231/4$. Let $\mathcal E_N[f]$ denote the right side of (6) with the last coefficient replaced by one. A fixed inner cutoff changes the coercivity bound only by
$C_{R_0}\|f\|_{D(K^{1/2})}^2$, uniformly in $N$.

The internal operator commutes exactly with $A_N$:

$$
i[K,A_N]=i[T_y,A_N].
\tag{7}
$$

At the charge level the mixed $S_B$--$S_y$ terms cancel by graded anticommutation. Hence
$\mathcal C_N[f]=2\operatorname{Re}\langle Sf,i[S,A_N]f\rangle$.
No approximation of $B$ by its own channels appears in this identity.

## Source pairing without a differentiated source

The following two elementary coefficient inequalities are decisive:

$$
\frac{a_N^2}{r^5}\le\frac14a_N',\qquad
\frac{(a_N')^2}{r^5}\le16\,\frac{a_N}{r^3}.
\tag{8}
$$

Since the radial representative of $A_N$ is
$-i(a_N\partial_r+a_N'/2)$, they imply

$$
\|r^{-5/2}A_N f\|^2
\le C_d\mathcal E_N[f].
\tag{9}
$$

The commutator $D_N=i[S,A_N]=i[S_y,A_N]$ differentiates only the free center. Its radial derivative coefficient is $O(a_N')$, its angular derivative coefficient is $O(a_N/r^2)$, and its zero-order coefficient is bounded by
$C_d(|a_N''|+a_N'/r+a_N/r^2)$.
Equation (4) and the corresponding elementary bounds therefore give, on $r\ge R_0$,

$$
\|r^{-5/2}D_N f\|^2
\le C_dR_0^{-2}\mathcal E_N[f].
\tag{10}
$$

With the fixed smooth inner modification, add the same uniform local graph error as in (6).

Take the inner product conjugate-linear in its first entry. The two first-order equations in (1) imply the exact weak identity

$$
\boxed{
\mathcal C_N[f_I]
=
2\operatorname{Re}i\left(
\langle G_I,A_N f_I\rangle-
\langle A_Nh_I,F_I\rangle\right)
+2\operatorname{Re}\langle F_I,D_Nf_I\rangle .
}
\tag{11}
$$

This uses $A_N f_I$, $A_N h_I$ and $D_N f_I$, all with only one center derivative. In particular it does not estimate $SF_I$, $A_NF_I$, or a second derivative of $f_I$.

For a domain justification, use $(1+\epsilon K)^{-m}$ with $m$ sufficiently large on both equations. It commutes with $S$. Its center-weight conjugates of every fixed finite order are uniformly bounded for $0<\epsilon\le1$: use its Laplace representation, the contraction $e^{-tB}$ and the free heat kernel in $y$. Thus it converges strongly in the $5/2$-weighted source space as well as in the coefficient form graph. Prove (11) for these regularized vectors and pass to the limit. Alternatively, split the actual eigenvector into the two eigenspaces of one physical charge, with $q=\pm\sqrt E$. Then $(S-q)f=F$, and (11) reads

$$
\mathcal C_N[f]
=-4q\,\operatorname{Im}\langle F,A_Nf\rangle
+2\operatorname{Re}\langle F,D_Nf\rangle .
$$

The cancellation of the formal $A_NF$ term is already encoded in this identity; no such domain is assigned in its final form. The charge spectral projections have norm one. They introduce no inverse-energy estimate.

Sum (11) over the finite orbit and use (1), (9), and (10). Cauchy--Schwarz and Young's inequality give

$$
\boxed{
\sum_I\mathcal E_N[f_I]
\le C_{d,M,R_0}\sum_I
\left(\|\langle r\rangle^{5/2}F_I\|^2+
\|f_I\|_{D(K^{1/2})}^2\right),
}
\tag{12}
$$

uniformly in $N$. All terms involving $h_I$ are paid by the same orbit energy since $h_I=\pm\sqrt E f_{I'}$.

Both $a_N/r^3$ and $a_N'$ increase pointwise to $r$ and $4r^3$, respectively. Monotone convergence, followed by the inverse radial half-density transformation, proves (2). The angular and radial terms together control $r^{3/2}\nabla_yf$. The result is valid for an arbitrary exact nonnegative internal operator with its physical product charge; it does not require a child LAP or a discrete child decomposition.

## Actual SU(4) bulk budget

Apply this current inside an actual $3+1$ tube, keeping $B=H_3$ exactly. The [actual bulk source theorem](fixed-rank-bulk-threshold-source.md) supplies, for the enlarged original coefficient and its complete charge orbit,

$$
\sum_I\|r^{5/2}F_{I,\rm bulk}\|^2
\le C_M\|\psi\|^2 .
\tag{13}
$$

Ordinary angular cutoff sources are kept separately. Place the physical conic cutoff on both sides of the inserted current. The exact weak product formula leaves its full Hamiltonian partition current, rather than an estimated derivative of the charge source.

Equations (9)--(11) show that every bulk source contribution to this actual cubic current obeys

$$
\boxed{
|\mathfrak E_{N,\rm bulk}|
\le \varepsilon\sum_I\mathcal E_N[f_{I,\rm loc}]
+C_{\varepsilon,M}\|\psi\|^2,
}
\tag{14}
$$

with the corresponding finite enlarged localizations if a cutoff derivative is present. The coefficient of the first term can be chosen arbitrarily small. The proof pairs the $5/2$ source with $r^{-5/2}A_N f$ and with $r^{-5/2}D_Nf$ before applying Young's inequality. It never estimates $A_Nf$ by $R^4$ times an unweighted full child graph and then sums that crude bound.

This is a genuine estimate for the actual eigenvector in the deep region
$1\ll |x|\ll |y|$. All inner SU(3) interactions commute with the outer current before any inner extraction. There is no inner $|x|^{-5/2}$ source to multiply by an outer power. Thus the scale-ratio loss arising from that particular expansion is absent from (14).

The complete actual local identity still includes the angular boundary current. Equations (12)--(14) do not assert that the individual conic source has a $5/2$ norm. They pay the bulk current while leaving its exact boundary term available for matching.

## Cubic comparison in a common fine collar

There is also an improvement to the use of the [actual refinement neck theorem](su4-refinement-neck-current.md). On a comparable-scale $3+1\leftrightarrow2+1+1$ collar, put all fine outputs in the common complete space
$K_f=H_2+T_x+T_y$.
The shared-cutoff actual charge-orbit comparison gives

$$
d_{j,R}=f_{j,R}-f_{*,R},\qquad
\|d_{j,R}\|_{D(K_f^{1/2})}\le CR^{-3/2}n_R,
\qquad
\sum_Rn_R^2\le C_M\|\psi\|^2 .
\tag{15}
$$

Use the same radial current (3) in the full $d=18$ center variable $z=(x,y)$. At radius $R$, its coefficients satisfy
$a_N'\le CR^3$ and $a_N/r^3\le CR$.
Consequently

$$
\sum_R\mathcal E_N[d_{j,R}]
\le C_M\|\psi\|^2
\tag{16}
$$

uniformly in $N$. The same bound holds after padded conic and annular multipliers. Their derivatives cost $R^{-1}$, which is more than paid by (15).

The full Hamiltonian partition expression for a real common cutoff is

$$
\mathfrak N_N(\theta;f)
=2\operatorname{Re}i
\langle A_N\theta f,[K_f,\theta]f\rangle .
\tag{17}
$$

For degree-zero $\theta(z)$, its derivative is tangential to the center sphere. The estimates
$a_N^2/(r^2a_N')\le r^3/4$ and $a_N/r\le r^3$ show that a term in (17) containing one mismatch from (15) is bounded by
$C n_R\mathcal E_{N,R}[f]^{1/2}$, with harmless lower-order mass terms.
Young's inequality therefore gives an arbitrarily small multiple of the positive cubic center energy plus $C_\varepsilon n_R^2$.
This improves the earlier estimate obtained by replacing both differentiated coefficients by their unweighted annular graphs.

The common IMS term must also be kept with its sign. For $\sum_j\theta_j^2=1$ and homogeneous $\theta_j$,

$$
\sum_j\theta_j[K_f,\theta_j]
=\tfrac12\sum_j|\nabla_z\theta_j|^2=:M_\theta,\qquad
i[A_N,M_\theta]
=-\frac{a_N}{r}\sum_j|\nabla_z\theta_j|^2 .
\tag{18}
$$

On the other hand, localization of (5) produces exactly the positive term
$(a_N/r)\sum_j|\nabla_z\theta_j|^2|f_*|^2$,
because all cutoff gradients are tangential. The two terms cancel. Hence the identical principal coefficients reassemble into
$\mathcal C_N[f_*]$ before Hardy positivity is used. At cubic weight there is no need to bound this artificial common IMS contribution by an unsupported first-moment norm.

Together, (15)--(18) prove that the actual mismatch in a common fine retained current is bounded by

$$
\boxed{
\varepsilon\,\mathcal E_{N,\rm fine}
+C_{\varepsilon,M}\|\psi\|^2,
}
\tag{19}
$$

uniformly in $N$. This is a comparison of currents represented on the common fine retained range. Such a current acts as zero on the inner fast complement; its actual feedback into the retained equation is already the $5/2$ source in (13). It is not a claim that the original coarse outer generator, acting on every inner complementary vector, has the same estimate without a separate projection-switch calculation.

## Remaining principal construction

The exact-child current and source estimate remove the need for a false inequality
$i[H_3,A_3]\ge2H_3-\varepsilon$ on the whole child continuum.
The improved common-collar calculation removes both the crude cubic mismatch loss and the unsigned IMS loss.

A global SU(4) first moment still requires one compatible principal center field and its physical lift across all channel regions. Deep inside a $3+1$ region it must have the exact outer-center plateau used in (7); where a child center becomes comparable, it must agree with the selected fine-center field in the common output. Positivity of its Hessian together with the fourth-derivative term must control the first moment, and any change of retained projection must be included. This global Graf construction is not supplied by (19).

The new proven statements are the exact-product first-moment estimate (2), the actual unreduced-child bulk budget (14), and the absorbable fine-collar comparison (19) with signed IMS cancellation. They improve the deep-scale current calculation without asserting a global SU(4) point-count theorem.

