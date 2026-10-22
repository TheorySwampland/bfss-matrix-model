# SU(3) numerical retained graph

Date: 2026-10-22. Batch: 076. Status: explicit individual-charge lift and extraction bounds for the actual physical binary chart, a numerical retained graph contraction, and a numerical minimal complementary charge inverse. The [ENTRY](../ENTRY.md) was read fully.

The new inputs are the [full fast-vacuum derivative](su3-explicit-fast-vacuum-derivative.md) and the [frozen-charge curvature and principal coefficient](su3-numerical-frozen-charge-curvature.md). The physical kinetic, density, potential and Hamiltonian gap are the completed batch-075 inputs. No sharper retained bulk cancellation or global cover is inferred from the graph estimate proved here.

## Actual annulus and charge

Use the true binary normal chart, exact density flattening, and actual physical Gauss action. Let \(r=|C|\), \(\varepsilon=1/4096\), and work on

$$
R<r<5R,\qquad |B|<\varepsilon r,\qquad |Y|<1,\qquad R\ge1024.
\tag{1}
$$

The normalized covariant cut vacuum is denoted by \(\chi_b\), and \(Jf=\chi_bf\). It is the actual positive-overlap section, including its many-body phase. Put \(P=JJ^*\) and \(Q=1-P\). For any one unit real charge spinor let \(S_o\) be the actual physical SU(3) charge and let \(S_f\) be the complete physical SU(2)-plus-center charge. Write

$$
S_o^2=H_3,\qquad S_f^2=K:=H_2^{\mathrm{phys}}+T_C,\qquad
\|w\|_{\mathcal V_o}^2=\|w\|^2+q_{H_3}[w],\qquad
\|f\|_{\mathcal V_f}^2=\|f\|^2+k[f].
\tag{2}
$$

All equalities are on the physical spaces and their closed charge graphs. An independent free macro charge may be added to both sides, with its entire kinetic form added to both graph norms. The even \(J\) intertwines that factor exactly, so every constant below is unchanged for unrestricted macro momenta.

Define the unprojected lift defect and its formal adjoint on the compact physical core by

$$
\mathcal A=S_oJ-JS_f,\qquad
\mathcal R=\mathcal A^*=J^*S_o-S_fJ^*.
\tag{3}
$$

The unprojected choice avoids differentiating a fast projection in the coefficient divergence.

## Numerical coefficient inventory

Let
\(\kappa(B)^2=\sum_{i<j}\|[B_i,B_j]_{\mathbb R}\|^2=2V_2(B)\).
The curvature note gives, for every unit real charge spinor,

$$
\|E_\alpha\chi_b\|_{\mathrm{fast}}
\le8\kappa(B)r^{-3/2}+r^{-1},
\qquad r\ge1024.
\tag{4}
$$

This is a curvature estimate for the actual normal charge and covariant vacuum. A bound proportional to \(|B|r^{-1/2}\) would not suffice for the graph argument.

In the exact inverse differential, the additional slow principal symbol is the ambient covector map

$$
F=
\begin{pmatrix}
C_\ell^*\mathsf H^{-*}\mathcal A_0^*\\
-V\mathsf H^{-*}\mathcal A_0^*
\end{pmatrix},
\qquad V=LS^{-1/2}.
\tag{5}
$$

The principal part of \(\mathcal A\) is
\(\sum_j a_j(b,Y)\partial_{b_j}\).
The cited coefficient calculation, including the actual normal-frame derivative, proves

$$
\|a\|_{\mathrm{row}}\le5r^{-3/2},\qquad
\left\|\sum_j\nabla_{b_j}a_j\right\|_{\mathrm{fast}}
\le13200r^{-5/2},\qquad
\|F\|_{\mathrm{HS}}\le\frac32\,\frac{|Y|}{r}.
\tag{6}
$$

The derivatives are independent child Cartesian derivatives and canonical horizontal center derivatives. Their formal adjoints use the same measure and connection. The full phase derivative is included in the second estimate of (6).

Here is a deliberately generous numerical inventory for the remaining multiplier. Every entry is for one charge and is uniform on (1).

| Actual multiplier | Bound on the normalized fast section |
|---|---:|
| Slow horizontal derivative \(p_h\chi_b\) contracted with its reference Clifford symbol | \(4096/r\) |
| Additional symbol \(F\) applied to \(p_h\chi_b\) | \(2/r\) |
| Full physical coarse Gauss momentum | \(100/r\) |
| Exact half-density derivative | \(4/r\) |
| Quadratic fast bracket | \(70/r\) |
| Fast-cutoff part of the frozen charge | \(1/r\) |
| Coefficient divergence in the adjoint | \(1/r\) |

For the first row, the vacuum note gives the actual horizontal derivative bound \(160/r\) in every unit slow direction. There are 36 slow coordinates, so the full derivative norm is at most \(960/r\). The Clifford row Cauchy inequality costs at most \(\sqrt{36/2}\), giving \(2880\sqrt2/r<4096/r\).

For the second row, use \(|Y|\le1\) in (6): the bound is
\((3/(2\sqrt2)r)(960/r)<1100/r^2\le2/r\).
No estimate of an unweighted child momentum is used in these two rows.

For the Gauss row, impose the exact physical identity
\(\eta(w)=i\theta^t\operatorname{ad}(w)\theta/2\), with its actual orientation. For a trace-unit color generator the full 128-Majorana trace bound gives \(\|\eta(w)\|\le28\). There are four coarse orbit directions. The ambient inverse orbit map has Hilbert–Schmidt norm at most \(2/r\); hence its Clifford contraction is at most \(56\sqrt2/r<100/r\). The orbit term is retained and estimated, not set to zero.

The density row is at most
\(|\mathsf A\,d\log j|/(2\sqrt2)\le9/(2\sqrt2r)<4/r\).
For the bracket row, the 36 spatial two-form components give charge norm at most \(6\|\mathcal F(Y)\|/\sqrt2\le3\sqrt2|Y|^2\). The cut Gaussian has \(\||Y|^2\chi_b\|\le14/r\), giving the stated bound. This moment follows from \(\Omega\ge6r/5\), dimension 32, and cut normalization at least \(255/256\).

The last row uses \(13200/r^{3/2}<1\) for \(r\ge1024\). The complete slow child charge and unchanged center charge are exactly the \(JS_f\) term of (3); they do not enter the multiplier inventory again. Combining the table with (4)–(6) gives the actual bounds

$$
\begin{aligned}
\|\mathcal A f\|
&\le5\|r^{-3/2}p_bf\|
+8\|r^{-3/2}\kappa f\|
+8192\|r^{-1}f\|,\\
\|\mathcal R w\|
&\le5\|r^{-3/2}p_bw\|
+8\|r^{-3/2}\kappa w\|
+8192\|r^{-1}w\|.
\end{aligned}
\tag{7}
$$

For \(w\), the momentum is the complete scalar-normal reference momentum from the kinetic comparison. Fast derivatives that originally hit \(w\) have been integrated onto the finite coefficient bra in (3). Their actual connection and oscillator moments are precisely those accounted for above.

## Physical graph contraction

On (1), the inhomogeneous physical radius is at most \(6R\), so \(\|V_F\|\le168R\). The numerical kinetic lower bound and the actual child-potential comparison therefore give

$$
\begin{aligned}
\|p_bw\|^2&\le4q_{H_3}[w]+673R\|w\|^2,\\
\|\kappa w\|^2&\le5q_{H_3}[w]+840R\|w\|^2.
\end{aligned}
\tag{8}
$$

Indeed \(T_{\mathrm{ref}}\le2T_{\mathrm{flat}}+81\|w\|^2/(4R)\),
\(T_{\mathrm{flat}}+V_3\le q_{H_3}+168R\), and
\(\kappa^2=2V_2\le(201/50)V_3<5V_3\).
These are weighted local consequences of the full physical form. They are not an unweighted global estimate of kinetic energy by \(H_3\).

For a retained coefficient, the complete child Yukawa bound gives the simpler estimates

$$
\|p_bf\|^2\le2k[f]+R\|f\|^2,\qquad
\|\kappa f\|^2\le2k[f]+R\|f\|^2.
\tag{9}
$$

Here \(|B|\le5R/4096\) and \(140/4096<1\); all child and macro energies remain in \(k\). Equations (7)–(9) imply the uniform individual-charge errors

$$
\boxed{
\|\mathcal A f\|\le\frac{16384}{R}\|f\|_{\mathcal V_f},
\qquad
\|\mathcal Rw\|\le\frac{16384}{R}\|w\|_{\mathcal V_o},
\qquad R\ge1024.
}
\tag{10}
$$

For example the second bound follows by separating the two square roots in (8):
the coefficient of \(R^{-3/2}\sqrt{q_{H_3}[w]}\) is below 28, and that of \(R^{-1}\|w\|\) is below 9000. The displayed constant includes both with substantial margin.

Use (3) in the graph pairs \((Jf,S_oJf)\) and \((J^*w,S_fJ^*w)\). Since \(J\) is an exact isometry and \(J^*\) a contraction,

$$
\boxed{
\|Jf\|_{\mathcal V_o}
\le\left(1+\frac{16384}{R}\right)\|f\|_{\mathcal V_f},
\qquad
\|J^*w\|_{\mathcal V_f}
\le\left(1+\frac{16384}{R}\right)\|w\|_{\mathcal V_o}.
}
\tag{11}
$$

These inequalities are first obtained on compact physical cores and then extend by closure. In particular the extraction estimate itself proves graph convergence of extracted core approximants, so it does not assume the numerical graph contraction it asserts. Above the explicit onset,

$$
\boxed{
R\ge16384
\quad\Longrightarrow\quad
\|J^*w\|_{\mathcal V_f}^2
\le4\bigl(q_{H_3}[w]+\|w\|^2\bigr).
}
\tag{12}
$$

This is the numerical retained extraction graph bound for the actual binary channel.

## Physical localization consequence

For any actual real gauge-invariant scalar cutoff \(\tau\) supported inside the annulus and valid normal tube, the eigenvector localization identity gives

$$
\boxed{
\|J^*(\tau\zeta_I)\|_{\mathcal V_f}^2
\le4\left[
(E+1)\|\tau\zeta_I\|^2
+\tfrac12\||\nabla_X\tau|\zeta_I\|^2
\right],\qquad R\ge16384.
}
\tag{13}
$$

Summing the complete orbit preserves the same coefficient. Every norm on the right is an actual physical mass integral. Thus a chosen physical cutoff's numerical gradient budget can now be inserted directly, without another extraction constant.

For clarity, the three already specified primitive factors can be bounded together. Choose a radial factor supported in \(R<r<2R\), equal to one on \(5R/4\le r\le7R/4\), with \(|d\chi_r/dr|\le20/R\). Use the cone factor
\(1-\theta(2|B|/(\varepsilon r))\), and a fast factor
\(1-\theta(4|Y|-2)\), equal to one through \(|Y|=3/4\) and zero at \(|Y|=1\). Their product \(\tau_{\mathrm{prim}}\) satisfies, in the actual chart,

$$
|\nabla_X\tau_{\mathrm{prim}}|
\le\frac{40+81920}{R}+20<26,
\qquad R\ge16384.
\tag{14}
$$

Here the radial factor uses the actual metric, the cone factor uses the numerical bound from the complement note, and the fast radius has its exact unit gradient. Wherever these are the complete physical support factors, (13) gives
\[
\|J^*(\tau_{\mathrm{prim}}\zeta_I)\|_{\mathcal V_f}^2
\le4(M+339)\|\mathbf1_{\operatorname{supp}\tau_{\mathrm{prim}}}\zeta_I\|^2.
\]
This is \(1360\) times the local mass when \(M\le1\).

If an additional actual angular or chart factor \(a\) is needed, its derivative must remain present. For \(|a|\le1\), (13) and the product rule give explicitly

$$
\|J^*(a\tau_{\mathrm{prim}}\zeta_I)\|_{\mathcal V_f}^2
\le4(M+677)\|\mathbf1_{\operatorname{supp}(a\tau_{\mathrm{prim}})}\zeta_I\|^2
+4\|\tau_{\mathrm{prim}}|\nabla_Xa|\zeta_I\|^2.
\tag{15}
$$

Equation (15) does not assign a derivative bound to an unspecified normalized global cover.

## Complementary individual charge

The actual Hamiltonian gap gives \(\|w\|^2\le4q_{H_3}[w]/R\) on \(Qw=w\). Combining this with (7)–(8), and using \(J^*w=0\), gives the stronger adjoint coefficient

$$
\boxed{
U:=J^*S_oQ,\qquad
\|Uw\|\le18000R^{-3/2}\|S_ow\|,
\qquad Qw=w,\quad R\ge1024.
}
\tag{16}
$$

For instance the three coefficients are bounded by
\(5\sqrt{2696}+8\sqrt{3365}+16384<18000\).
The complementary forward coefficient \(B:=QS_oJ\) satisfies
\(\|Bf\|\le16384R^{-1}\|f\|_{\mathcal V_f}\) by (10).

On the closure of the compact complementary physical core, set \(C=QS_oQ\). Orthogonality of its two charge-output rows gives
\(\|Cw\|^2=\|S_ow\|^2-\|Uw\|^2\).
Thus, for

$$
R\ge R_{\mathrm{charge}}(M):=\max\{2048,64M\},
\qquad |q|\le\sqrt M,
\tag{17}
$$

one has

$$
\begin{aligned}
\|(C-q)w\|
&\ge
\left(\sqrt{1-18000^2R^{-3}}-2\sqrt{M/R}\right)\|S_ow\|\\
&\ge\tfrac12\|S_ow\|,
\qquad
\|(C-q)w\|\ge\tfrac14\sqrt R\,\|w\|,
\qquad
\|w\|_{\mathcal V_o}\le3\|(C-q)w\|.
\end{aligned}
\tag{18}
$$

Consequently \(C-q\) is closed with closed range in this minimal realization. If \(\Pi_q\) projects onto \(\ker(C-q)^*\), its inverse on the range, extended by zero on the cokernel, obeys

$$
\boxed{
(C-q)G_q=1-\Pi_q,\qquad
\|G_q\|\le4R^{-1/2},\qquad
\|G_q\|_{L^2\to\mathcal V_o}\le3.
}
\tag{19}
$$

The cokernel is retained explicitly. No self-adjointness or surjectivity of the compressed individual charge is inferred from the Hamiltonian gap.

## Remaining assembly

The actual vacuum phase, the weighted first coefficient, the retained graph contraction and the minimal complementary inverse are now numerical. The raw retained defect \(J^*S_oJ-S_f\) inherits only the \(16384R^{-1}\) graph bound from this note. The sharper \(R^{-5/2}\) retained bulk coefficient still requires numerical evaluation of the exact commuting-curvature and leading orbit-density cancellation. That sharper constant, the actual coarse/direct-fine comparison, and the normalized global angular-cover derivatives remain necessary for the complete degree-four capture budget.

In particular \(G_qBf\) is not presented as a completed compact charge lift: its cokernel overlap and boundary trimming must be treated together with the sharper retained residual. The estimates above supply the numerical actual inputs for that next construction while preserving the complete child and macro operators.
