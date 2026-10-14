# Core deformation and resonance obstruction

Date: 2026-10-14. Batch: 041. Status: an actual compact-core realization of the scalar problem with a uniformly admissible exterior deformation, an exact relative pole count, and a sharp obstruction to obtaining that count from small coupling mass alone. No BFSS resonance or positive eigenvalue is established. The deduction awaits independent review.

The unit [ENTRY](../ENTRY.md) was read in full. Inputs are the [weighted quartic transfer](weighted-quartic-core-operator.md), the [global physical deformation](su3-cluster-compatible-deformation.md), the [SU(3) distorted essential spectrum](su3-distorted-essential-spectrum.md), and the actual [scalar conservative crossing](core-scalar-conservative-crossing.md). The companion [continuation mass obstruction](core-continuation-mass-obstruction.md) supplies the positive-measure example stated below. Its multiplication operator is not identified with the differential BFSS Hamiltonian.

## Compact core before filtering

The distant Dirichlet filter is useful for its complete conormal estimate, but it is unnecessary for a compactly supported scalar core. Fix a normalized profile in the weighted-quartic construction and normalize its actual physical transfer. Denote it by $u_h$. In the same fixed ordinary type and conjugation sector,

$$
\operatorname{supp}u_h\subset K\Subset\mathbb R^{72},\qquad
\|u_h\|=1,\qquad
\|(P_h-e_h)u_h\|\le C_\phi h^{4/3},
\qquad e_h=1+O(h^{4/3}).
\tag{1}
$$

The set $K$ is fixed, and $u_h$ is smooth. Define

$$
\lambda_h=\langle u_h,P_hu_h\rangle,
\qquad
v_h=(P_h-\lambda_h)u_h,
\qquad
\delta_h=\|v_h\|=O(h^{4/3}).
\tag{2}
$$

Then $v_h\perp u_h$ is a genuine compactly supported $L^2$ source. This is a new scalar reduction, recomputed from the unfiltered vector. Its self-energy is not silently equated with the earlier filtered-core self-energy.

Let $B_h$ be the form restriction of $P_h\ge0$ to $u_h^\perp$. Since $u_h\in D(P_h)$, the orthogonal decomposition has the actual operator block

$$
P_h=
\begin{pmatrix}
\lambda_h&v_h^*\\
v_h&B_h
\end{pmatrix},
\qquad D(P_h)=\mathbb C u_h\oplus D(B_h).
\tag{3}
$$

The scalar form measure and total mass are consequently

$$
\begin{aligned}
\Omega_h(\Delta)
&=\langle v_h,(B_h+1)^{-1}\mathbf1_\Delta(B_h)v_h\rangle,\\
m_h&=\|(B_h+1)^{-1/2}v_h\|^2\le\delta_h^2=O(h^{8/3}),\\
\Sigma_h(z)&=\langle v_h,(B_h-z)^{-1}v_h\rangle
=\int\frac{t+1}{t-z}\,d\Omega_h(t).
\end{aligned}
\tag{4}
$$

The mass is positive: $m_h=0$ would give $v_h=0$, hence a nonzero compactly supported BFSS eigenfunction, contrary to local elliptic uniqueness. The admitted-sector constrained matching proof applies to this compact core as well. Indeed the direct sum $\lambda_h\oplus B_h$ differs from the full Hamiltonian by the bounded rank-two perturbation $-u_hv_h^*-v_hu_h^*$, with both sources compactly supported. Add their two source moments to the actual finite matching equation while leaving its reference inverse unchanged. The resulting finite Schur equation has the same weighted radiation-free kernel bootstrap and physical-Gram expansion, because its added source is compact. This gives the same finite real poles and continuous scalar remainder as in the previous constrained-background proof. The positive-measure argument therefore gives a scalar conservative center within $6\sqrt{m_h}$ of $\lambda_h$, with the same invisible-atom alternative.

This core also improves the source-weight factor of the charge identity. For any fixed $s\ge0$, unit real spinor $w$, and $K\subset\{|X|\le L\}$,

$$
\|\langle X\rangle^s Q_{w,h}u_h\|^2
\le\langle L\rangle^{2s}\lambda_h=O_s(1).
\tag{5}
$$

The charge source stays supported in $K$. No spectral-filter length or distant interface enters (2) or (5). These are actual source estimates; they are not bounds for a continued resolvent.

## Deformation fixed on the core

Write $E=h^{-4/3}$ and scale the accepted physical global deformation into the $P_h$ variables:

$$
\Phi_{s,h}(X)=E^{-1/4}\Phi_s(E^{1/4}X).
\tag{6}
$$

Choose an invariant smooth cutoff $\chi$ which is zero on a fixed neighborhood of $K$ and one outside a larger fixed ball, and set

$$
\widehat\Phi_{s,h}(X)
=X+\chi(X)\bigl(\Phi_{s,h}(X)-X\bigr).
\tag{7}
$$

This map is holomorphic in $s$, exactly the identity near $K$, and agrees with the established deformation at infinity. Its derivative differs from the identity by $O(|s|)$ uniformly in $h\le1$: the original map has that derivative bound and differs from $e^sX$ by a bounded correction, whose rescaling has size $O(E^{-1/4}|s|)$. The extra cutoff term is supported in a fixed scaled annulus. A fixed small real parameter therefore gives a genuine equivariant diffeomorphism.

The compact modification has a uniform semiclassical form bound. On its support the separate kinetic form satisfies

$$
\frac{h^2}{2}\|\nabla a\|^2
\le q_h[a]+C_L h\|a\|^2
\tag{8}
$$

for vectors supported there, because $V_4\ge0$ and $\|V_F\|\le C_L$. The quartic and linear fermion multipliers are bounded on this fixed set. The rescaled second derivatives of (6) are at worst $O(|s|E^{1/4})=O(|s|h^{-1/3})$; the half-density kinetic terms therefore carry $h^2$ and are bounded by the kinetic form plus $O(h^{4/3})\|a\|^2$. A compact squared partition and the physical IMS identity give, together with the scaled original common-form bound,

$$
|\widehat q_{h,s}[a]-q_h[a]|
\le C_L|s|\bigl(q_h[a]+C_L\|a\|^2\bigr),
\tag{9}
$$

with a fixed sufficiently small parameter disk. Polarization and closure give the common physical form domain. Spatial cutoffs are never evaluated at a complex point.

The exterior Fredholm construction is unchanged; the compact interior is handled by its elliptic Dirichlet inverse and compact embedding exactly as in that construction. Hence the modified deformed operator has the same essential channel set

$$
\Sigma_{h,\theta}
=E^{-1}\sigma(H_{2,\theta})+e^{-2i\theta}[0,\infty),
\tag{10}
$$

and is Fredholm of index zero off it. Every child pole ray remains in (10), including nonreal child poles. A positive real child eigenvalue remains a threshold after scaling. No estimate of the distance from $\lambda_h$ or its conservative center to this set is supplied by (1).

The real pullback fixes $u_h$ and $v_h$ exactly, and their complex continuations are the same constant vectors. Locality and the identity collar give both row and column identities. Thus, writing $B_{h,\theta}$ for the deformed restriction to $u_h^\perp$,

$$
\widehat P_{h,\theta}
=\begin{pmatrix}
\lambda_h&v_h^*\\
v_h&B_{h,\theta}
\end{pmatrix},
\qquad
F_{h,\theta}(z)
=\lambda_h-z-\langle v_h,(B_{h,\theta}-z)^{-1}v_h\rangle.
\tag{11}
$$

The two off-diagonal blocks retain their original adjoint relation because the deformation is absent on their entire support. No such adjoint assertion is made for general deformed blocks. The background has the same Fredholm essential set by the bounded finite-rank block perturbation. The real unitary identity first identifies (11) with the physical scalar reduction in the common negative-energy resolvent region. Meromorphic continuation on the outgoing component then gives its outgoing sheet.

## Pole count with the background retained

Factor the rotational carrier before taking this scalar reduction. The prepared vector is $\xi\otimes b_h$, and the physical and deformed Hamiltonians are $I_{V_{\lambda_0}}$ tensored with their multiplicity operators. All scalar formulas above are unchanged. Other magnetic copies are decoupled and are not used to manufacture apparent background singularities.

Let $\Gamma$ be a positively oriented simple contour whose interior closure lies in a single Fredholm continuation domain off (10). Suppose both full and constrained deformed operators are invertible on $\Gamma$. Let $N_P$ and $N_B$ count their enclosed poles with algebraic multiplicity in this multiplicity space. Exact finite-dimensional reduction of their Fredholm families, or the block resolvent identity followed by the trace argument principle, gives

$$
\boxed{
N_P-N_B=\frac1{2\pi i}\oint_\Gamma
\frac{F_{h,\theta}'(z)}{F_{h,\theta}(z)}\,dz.
}
\tag{12}
$$

This is a relative count, not a claim that background poles can be discarded. A scalar pole can cancel a background factor when the complete determinant is assembled.

For a circle $|z-\lambda_h|=r_h$ satisfying the geometric condition, a sufficient actual bound is

$$
\boxed{
\delta_h^2
\sup_{z\in\Gamma}\|(B_{h,\theta}-z)^{-1}\|
<r_h.
}
\tag{13}
$$

It gives a nonvanishing homotopy from $F_{h,\theta}$ to $\lambda_h-z$ on the contour. Consequently $N_P=N_B+1\ge1$, even when background poles lie inside the circle. The sharper source-specific replacement is to bound the absolute pairing in (11) by $r_h$ directly. For the earlier filtered form core, the corresponding quantity is instead

$$
m_h\sup_{z\in\Gamma}
\|(B_h+1)^{1/2}(B_{h,\theta}-z)^{-1}(B_h+1)^{1/2}\|.
\tag{14}
$$

The product in (14) denotes the actual form-dual inverse sandwich; it need not be defined as an unbounded operator composition on arbitrary vectors. Its mass factor is the recomputed scalar mass, not the original full-window conormal norm.

For a circle centered at the actual conservative center $e_{c,h}$, the same argument uses $r_h>|e_{c,h}-\lambda_h|$ and replaces the right side of (13) by $r_h-|e_{c,h}-\lambda_h|$. Thus the known displacement of at most $6\sqrt{m_h}$ causes only an explicit radius loss; it does not supply the missing inverse bound.

At the available scale $r_h=A h^{4/3}$, (13) requires an upper bound of order $h^{-4/3}$ with a controlled constant below $A/C_\phi^2$. At $r_h=h^\alpha$, it requires a bound smaller than order $h^{\alpha-8/3}$. Neither a qualitative Fredholm inverse nor the existing exterior complementary gap establishes either bound. The final inverse contains the compact interior Fredholm factor; its norm can be large near a full or background pole or in a nonnormal region without a pole.

## Why the available smallness does not count a pole

The companion example uses a strictly positive Gaussian spectral density, normalized on a fixed positive interval, with variance $O(\epsilon^2)$. The core is the constant vector for the bounded positive multiplication operator. Its exact constrained background is positive, its scalar mass is $O(\epsilon^2)$, and its exact conservative center is the middle of that interval. The physical scalar resolvent has a holomorphic outgoing continuation through a fixed disk, yet that continued resolvent has no pole there. Its reciprocal $F$ has no zero there, even after the background factors are retained.

More sharply, at the bottom $z=\lambda-iy$ of every centered circle in that disk the example satisfies

$$
|\Sigma^{\mathrm{out}}(\lambda-iy)|>y.
\tag{15}
$$

Thus the contour domination required in (13) fails for every such circle, although the mass tends to zero. At any fixed $y>0$, the continued self-energy tends to $iy$ rather than to zero. On the same line the full continued scalar resolvent grows like $\epsilon^{-1}\exp(y^2/(2\epsilon^2))$. This identifies precisely the continuation growth not controlled by a physical-sheet mass bound.

The example does not share the BFSS differential operator, compact configuration source, charge algebra, or cluster geometry. It therefore does not exclude an actual BFSS resonance. It does prove that small positive mass, a conservative crossing, and meromorphic continuation do not suffice to infer one. The actual locality estimates (2) and (5) provide the source factors missing from an abstract mass statement; they still do not bound $B_{h,\theta}$ or its compact interior Fredholm factor.

There is also an actual lower bound in the present BFSS construction. Because the deformation fixes the support of $u_h$,

$$
\| (\widehat P_{h,\theta}-\lambda_h)u_h\|=\delta_h.
$$

Whenever that full inverse exists,

$$
\|(\widehat P_{h,\theta}-\lambda_h)^{-1}\|
\ge\delta_h^{-1}\ge c_\phi h^{-4/3}.
\tag{16}
$$

This is a pseudospectral statement. It forces neither a pole nor an upper bound for the complementary inverse in (13). It does show that a uniform bounded-in-$h$ full deformed resolvent near the core energy is incompatible with the already constructed states.

Finally, the scaling is material. An enclosure $|z-\lambda_h|=O(h^{4/3})$ in normalized energy has radius $O(1)$ in the original energy because $E=h^{-4/3}$. The current fixed-profile residual is also only $O(1)$ there. A vanishing original-energy resonance width requires additional information beyond this scale. The unresolved inputs are a contour lying away from the complete child channel set and a quantitative bound for its actual continued background response; the existing source localization supplies neither.

## Threshold mesh and circular contour

The subsequent [fixed-tail operator quasimode](su2-fixed-tail-operator-quasimode.md#all-energy-mesh-and-channel-implication) proves the actual child spectral estimate

$$
\operatorname{dist}(T,\mathcal P_2)\le C T^{-1/2}
\quad\text{for every sufficiently large }T,
\qquad \mathcal P_2=\sigma_{\rm p}(H_2)\cap(0,\infty).
\tag{17}
$$

It uses operator-domain residuals $O(a^{-1/3})$ near $3a^{2/3}$ in a compact-resolvent child sector, on one fixed parity of $a$. Thus (17) concerns actual eigenvalues, not Rayleigh trial energies.

For any real $x_h\in[1/2,3/2]$, apply (17) at $T=Ex_h$, where $E=h^{-4/3}$. There is $p_h\in\mathcal P_2$ such that

$$
|p_h/E-x_h|\le C E^{-3/2}=C h^2.
\tag{18}
$$

The complete global channel set (10) contains the unbounded ray $p_h/E+e^{-2i\theta}[0,\infty)$. If $r_h/h^2\to\infty$, its initial point lies strictly inside the circle $|z-x_h|=r_h$ for small $h$. The ray must then meet that circle. Explicitly, writing $d_h=p_h/E-x_h$, its crossing parameter is

$$
t_h=-d_h\cos(2\theta)
+\sqrt{r_h^2-d_h^2\sin^2(2\theta)}>0.
\tag{19}
$$

Consequently the circles with $r_h=A h^{4/3}$, for any fixed $A>0$, fail the global Fredholm clearance condition imposed above (12), whether centered at $\lambda_h$ or at its real conservative center. A background norm bound cannot repair this failure of that particular contour condition. In original energy the threshold mesh is $O(E^{-1/2})$, whereas these circles have fixed positive radius.

The cited note also proves admission of this mesh to the ordinary parent type $(6,6,6,0)$ before imposing its canonical-conjugation sign. Admission to the specific sign-minus multiplicity space used for the core has not been established. Thus the conclusion here applies to the full channel set (10), and to the unsigned ordinary sector; it does not establish the same obstruction for a sharper sign-restricted channel set. Nor does it exclude thin or indented contours, off-axis disks, another continuation surface, or the existence of actual resonances.
