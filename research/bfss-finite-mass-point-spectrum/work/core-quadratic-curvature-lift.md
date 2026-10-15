# Physical mass lift after a slow correction

## Result

The ordinary canonical mass coefficient now has an actual physical lift with a remainder below the original mass scale. The construction adds one bounded canonical high-frequency correction and one correction using the original minimal complementary inverse. It retains the full slow spinor, actual Gaussian phase, graph Spin rotation, Gauss connection, moving source and coefficient ordering.

Use the inherited parameters and the following charge scales:

$$
h=(N^2-1)^{-1},\qquad s^2=(N^2-1)/N,\qquad
\lambda=hs,\qquad
\beta=\sqrt h,\quad \alpha=s^{-1/2},\quad
\delta=\beta/s,\quad \rho=\beta/s^{3/2}.
\tag{1}
$$

For one actual selected scalar output, let $u=\mathcal U_v\psi$ be its complete density-flat, graph-rotated representative, and set $\mathcal Q=\|Du\|^2$, $\mathcal M=\|u\|^2$. There is a bounded linear physical lift $\psi^{\mathrm{new}}$ of its accepted canonical filtered coefficient such that, at fixed observation geometry and for sufficiently large $N$,

$$
\boxed{
q_{\rm phys}[\psi^{\mathrm{new}}]
\le 2\mathcal Q+C\frac h{s^3}\mathcal M,
\qquad
\|\psi-\psi^{\mathrm{new}}\|^2
\le C\left(\mathcal Q/h+s^{-2}\mathcal M\right).
}
\tag{2}
$$

All sixteen original physical charge forms obey the first inequality on this same vector. The additive floor is $h/s^3\asymp N^{-7/2}=o(h^{5/3})$. A harmless factor $1+O(s^{-1})$ can normalize the lift to a contraction; this convention is used in (2).

The [preceding compatibility theorem](core-quadratic-vacuum-compatibility.md) bounded the physical charge of the finite trial $(J-Y)f$ with the larger floor $h/s$. That bound is not improved by assigning an unproved curvature factor to its derivative. The new physical vector includes the further correction below. The mass-order canonical coefficient remains $f$; an auxiliary coefficient $\phi$ used inside the lift need not have mass-order canonical energy.

This is a fifty-eighth-batch derivation. The accepted [mass coefficient](core-quadratic-mass-coefficient.md), [pair-metric closure](core-quadratic-pair-metric.md), [native complementary domain](core-quadratic-covariant-return.md), and [actual differential row](core-quadratic-bulk-derivative.md) are used at their proved scopes. The new steps are a mixed two-cutoff compression, a single native cutoff-tail estimate, a slow high-frequency correction and a compact physical lift.

## Native setting

Fix the scalar observation label and selected spinor. All radius, quadratic gap, selected-symbol gap, corrected gap, Slater-graph buffer, peeled-rank and outer curvature constants remain fixed. The selected spinor is held fixed during every slow derivative. Let $J$ be the normalized actual cut Gaussian–Slater column, and write

$$
P=JJ^*,\quad Q=I-P,\qquad
C=QD|_{\mathcal V},\quad K=C^\dagger,\qquad
CK=\Pi,\quad KC=I\text{ on }\mathcal V.
\tag{3}
$$

Here $\mathcal V$ is the original minimal physical complementary domain. It is not replaced by a self-adjoint realization. The accepted gap and graph estimate give

$$
\|Cw\|\ge\gamma\|w\|,\quad
\gamma\asymp\sqrt\lambda,\quad
\|K\|\le\gamma^{-1},\quad
\|J^*Dw\|\le C\alpha\|Cw\|,
\quad w\in\mathcal V.
\tag{4}
$$

Thus $\|Dw\|\le(1+C/s)\|Cw\|$ on this domain. The cut vacuum and all sources have an interior fast buffer in the same larger normal collar. The original native shifted-cokernel theorem applies to every source with the stated slow and fast buffers, not only to a source whose input was spectrally localized.

Let $S$ be the global ordinary physical canonical slow charge. Retain the actual block decomposition and bounded-source comparison

$$
\begin{gathered}
B=QDJ=B_0+b,\qquad
R=J^*D|_{\mathcal V}=B_0^*+r,\qquad A_0=J^*DJ,\\
T_0=A_0-B_0^*KB_0,\qquad V=T_0-S.
\end{gathered}
\tag{5}
$$

$B_0$ is the complete leading even source, acting on the full slow spinor module. In particular it includes the phase, Gauss/density, linear shear, normal-curvature and graph terms identified in the accepted source calculation. Set $\kappa_N=N^{-3/2}$. The accepted estimates are

$$
\begin{aligned}
\|B_0\|&\le C\beta,\\
\|Vg\|&\le Cs^{-1}\|Sg\|+C\delta\|g\|,\\
\|bg\|&\le C\kappa_N\|Sg\|+C\rho\|g\|.
\end{aligned}
\tag{6}
$$

The coefficients $g$ in (6) are ordinary physical canonical graph vectors with fixed safe compact slow support. The actual residual row has the separate scope

$$
\boxed{\|rv\|\le C\kappa_N\|Dv\|+C\rho\|v\|,}
\qquad J^*v=0,
\tag{7}
$$

when $v$ is a physical charge-domain vector with fixed safe compact slow support. This is the accepted actual-vector row with the actual vector chosen to be $v$. It is not asserted here for an unrestricted nonlocal vector $KB_0g$.

For clarity about closure in (7), choose native physical compact core approximants and multiply them by the fixed slow cutoff in question. The metric bank and its coefficient extension can be chosen on that cutoff's fixed safe support. The same uniform coefficient budgets and zero-extension argument then give (7) on these approximants. The right side is continuous in the actual charge graph norm, so the inequality passes to their limit. This retains the proved actual-row scope.

Multiplication by a bounded invariant slow Lipschitz cutoff preserves $\mathcal V$. On the original compact core it commutes with $P,Q$ and has a bounded charge commutator; pass to the graph closure. For each of the fixed cutoffs used below,

$$
\|[D,\chi]\|+\|[C,\chi]\|+\|[S,\chi]\|\le C_\chi h.
\tag{8}
$$

The bound is dimension independent: the exact slow principal coefficient after graph rotation is bounded in operator norm on the collar, and its contraction with one real covector has the real Clifford norm. No sum over unrelated spin-valued derivatives occurs in (8).

## Finite-trial input

Let $Y=E'{}^\dagger B_0$ be the accepted actual odd boson–fermion pair trial, with its interior fast cutoff. Define

$$
B_1=B_0-CY,\quad R_1=B_0^*-Y^*C,\quad
A_1=A_0+Y^*C_+Y,\quad L=Y^*Y.
\tag{9}
$$

The accepted finite-trial estimates give

$$
\|Y\|\le C\alpha,\quad 0\le L\le C/s,
\qquad
\|B_1g\|\le C\alpha\|Sg\|+C\beta s^{-1/2}\|g\|.
\tag{10}
$$

The fast-odd error $\|(B_0-C_-Y)g\|\le Ch\|g\|$ is included in (10). The complete local comparison, before output compression, is

$$
\boxed{
\|[A_1-(I+L)S]g\|
\le C\kappa_N\|Sg\|+C\rho\|g\|.
}
\tag{11}
$$

Here (11) is an assembly of the already proved local output bounds. The diagonal has bound $C\kappa_N\|Sg\|+C\rho\|g\|$. The local Clifford comparison costs $C(hN/s)\|Sg\|+Ch\|g\|$, with $hN/s=O(\kappa_N)$. The excited-pair metric has the full-output bound $Ch(\|Sg\|+\|g\|)$ from the pair-metric theorem; its moving, ordering and higher terms have the accepted $O(h)$ or smaller bound. The phase and the full Gauss source stay in these terms. No frozen-symbol estimate replaces a variable operator in (11).

Choose three real invariant cutoffs $0\le\chi_i\le1$, $i=0,1,2$, with nested fixed safe compact slow supports. Require $\chi_0=1$ on the original observation support, $\chi_1=1$ on a neighborhood of $\operatorname{supp}\chi_0$, and $\chi_2=1$ on a neighborhood of $\operatorname{supp}\chi_1$. Their gradients are bounded uniformly at fixed observation parameter. The accepted safe-neighborhood construction allows any fixed finite number of these nested margins, after decreasing the gaps and increasing the radius by fixed amounts. All three supports lie inside the original native chart. The outer curvature threshold stays fixed.

Set

$$
\tau=c_*\beta,\quad E=\mathbf1_{[-\tau,\tau]}(S),\quad
F=I-E,\qquad \Omega_i=\chi_iE.
\tag{12}
$$

For now let $\zeta$ be any ordinary physical slow vector and put

$$
f=\chi_0E\zeta,\qquad m=\|\zeta\|,\qquad d=\|Sf\|.
\tag{13}
$$

Then $d\le C\beta m$ by (8). The original observation application will take $\zeta=\eta=J^*u$. Stating the intermediate construction for (13) also records its scope for a prescribed canonical coefficient.

## Mixed triangular compression

The preceding symmetric-window estimate does not directly bound $EV\chi_0E$. Its needed mixed version follows from the exact native identity itself. Both $Y\Omega_i$ and $KB_1\Omega_i$ take values in $\mathcal V$. Symmetry of $C$ on that original domain gives $\Omega_i^*R_1=(B_1\Omega_i)^*$. Therefore

$$
\boxed{
\Omega_1^*(T_0-A_1)\Omega_0
=-(B_1\Omega_1)^*K(B_1\Omega_0)
 +(Y\Omega_1)^*(I-\Pi)B_0\Omega_0.
}
\tag{14}
$$

The identity uses $KCY=Y$ and $CKB_0=\Pi B_0$, retaining the range defect. In particular it uses two different finite-trial columns, rather than assuming that a one-cutoff compressed estimate controls the full low output.

Equations (8), (10) imply $\|B_1\Omega_i\|\le C\beta/\sqrt s$. The buffered-source cokernel theorem gives $\|(I-\Pi)B_0\Omega_0\|\le Ce^{-cs}\beta$. Thus

$$
\|E\chi_1(T_0-A_1)\chi_0E\|
\le C\gamma^{-1}\beta^2/s+Ce^{-cs}\alpha\beta
\le C\rho.
\tag{15}
$$

Equation (11), applied to $\chi_0E$, gives the same $O(\rho)$ bound for its local difference, because $\kappa_N\beta=O(\rho)$. It follows that

$$
\|E\chi_1[T_0-(I+L)S]\chi_0E\|\le C\rho,
\qquad
\|E\chi_1Vf\|\le Cs^{-1}d+C\rho m.
\tag{16}
$$

This argument retains the full slow spin space and needs no dimension-dependent polarization or trace.

## Native cutoff tail

Suppose $g$ is supported where one of the fixed invariant cutoffs $\chi$ equals one. Write

$$
w_g=KB_0g,\qquad d_g=(I-\Pi)B_0g,
\qquad \|d_g\|\le Ce^{-cs}\beta\|g\|.
\tag{17}
$$

The last inequality uses only the fixed buffered output support of $B_0g$. It therefore also applies to graph-domain $g$ by closure. Since $(1-\chi)B_0g=0$, cutoff stability and (3) give on the original domain

$$
C(1-\chi)w_g=-(1-\chi)d_g-[C,\chi]w_g.
\tag{18}
$$

Apply the native gap, (8), and $\|w_g\|\le C\alpha\|g\|$. This proves

$$
\begin{aligned}
\|(1-\chi)KB_0g\|
&\le Ch\beta\gamma^{-2}\|g\|
 +Ce^{-cs}\beta\gamma^{-1}\|g\|,\\
\|B_0^*(1-\chi)KB_0g\|
&\le C(h/s)\|g\|+Ce^{-cs}\alpha\beta\|g\|.
\end{aligned}
\tag{19}
$$

This is one cutoff application of the singular gap. It requires neither a spatial-decay theorem for $K$ nor a new boundary condition on its charge image.

The operator $A_0-S$ is local. Since $\chi_1=1$ near the support of $f$, (19) gives

$$
\|(1-\chi_1)Vf\|\le C(h/s)m+Ce^{-cs}\alpha\beta m.
\tag{20}
$$

Combining (16), (20), and $EVf=E\chi_1Vf+E(1-\chi_1)Vf$ now proves the actual full low-output estimate

$$
\boxed{\|EVf\|\le Cs^{-1}d+C\rho m.}
\tag{21}
$$

When necessary, the $L^2$ slow output $Vf$ is extended by zero from the native chart to the global physical canonical Hilbert space before applying $E$. This only embeds an output vector in that Hilbert space. It does not extend the chart coefficients or change $C,K$.

## One slow correction

Use the bounded global canonical spectral multiplier $S^{-1}F$, with norm at most $\tau^{-1}$, and define

$$
z=-S^{-1}FVf,\qquad \phi=f+\chi_1z.
\tag{22}
$$

Then $z\in\operatorname{Dom}S$, $Sz=-FVf$, and $\phi$ is physical with fixed safe compact slow support. If $v=\|Vf\|$, (6) gives

$$
v\le Cs^{-1}d+C\delta m,\qquad
\|z\|\le\tau^{-1}v\le C m/s,
\qquad \|Sz\|\le v.
\tag{23}
$$

The last norm bound for $z$ uses $d\le C\beta m$, valid for the input (13). The exact comparison-charge identity is

$$
\boxed{
T_0\phi
=Sf+\chi_1EVf+(1-\chi_1)Vf
 +[S,\chi_1]z+V\chi_1z.
}
\tag{24}
$$

It follows by expanding $S\chi_1z$ and inserting $Sz=-FVf$. Hence the construction does not assume that the original spectral filter preserves $T_0$ energy. Equations (6), (8), (23) give

$$
\|[S,\chi_1]z\|\le Ch\tau^{-1}v,\qquad
\|V\chi_1z\|
\le C\left[s^{-1}+(h/s+\delta)\tau^{-1}\right]v
\le Cs^{-1}v.
\tag{25}
$$

Here $\delta/\tau=O(s^{-1})$ and $h/\tau=O(\beta)=O(s^{-1})$. Since $\beta/s^2=O(h)=o(\rho)$, equations (16), (20), (24), and (25) prove

$$
\boxed{\|T_0\phi\|\le(1+C/s)d+C\rho m.}
\tag{26}
$$

The auxiliary coefficient also satisfies

$$
\begin{aligned}
\|\phi-f\|&\le Cs^{-1}(m+d/\beta)\le Cm/s,\\
\|\phi\|&\le(1+C/s)m,\\
\|S\phi\|&\le(1+C/s)d+C\delta m.
\end{aligned}
\tag{27}
$$

Thus $\phi$ can have a canonical charge floor $\delta$, above $\rho$. The canonical mass coefficient is still $f$. The cancellation in (24) concerns the comparison charge applied to the modified coefficient.

## Compact physical lift

Set

$$
w=KB_0\phi,\qquad \widetilde w=\chi_2w,\qquad
\Psi=J\phi-\widetilde w,\qquad
d_\phi=(I-\Pi)B_0\phi.
\tag{28}
$$

Both terms defining $\Psi$ belong to the original actual physical charge domain. For $J\phi$, use the accepted source graph estimate and canonical approximation. For $\widetilde w$, use $w\in\mathcal V$ and cutoff stability. All approximants can be taken in the original physical compact core. In particular the construction is compatible with the full residual Gauss law.

The third cutoff is essential to the stated proof scope. Equations (4), (8), and $Cw=\Pi B_0\phi$ give

$$
\|D\widetilde w\|
\le C\beta\|\phi\|+Ch\alpha\|\phi\|,
\qquad \|\widetilde w\|\le C\alpha\|\phi\|.
\tag{29}
$$

Apply the actual row (7) only to this safely supported vector $\widetilde w$. It follows that

$$
\boxed{
\|r\widetilde w\|
\le C(\kappa_N\beta+\rho\alpha+\kappa_Nh\alpha)\|\phi\|
\le Ch\|\phi\|.
}
\tag{30}
$$

This avoids promoting (7) to an unrestricted bound on $rKB_0$. The complete charge identity, with every range and cutoff term retained, is

$$
\boxed{
D\Psi
=J\left[T_0\phi+B_0^*(1-\chi_2)w-r\widetilde w\right]
 +b\phi+\chi_2d_\phi-[C,\chi_2]w.
}
\tag{31}
$$

Indeed $C\widetilde w=\chi_2\Pi B_0\phi+[C,\chi_2]w$, while $\chi_2B_0\phi=B_0\phi$. Its remaining terms obey

$$
\begin{aligned}
\|B_0^*(1-\chi_2)w\|&\le C(h/s)\|\phi\|+\mathrm{exp},\\
\|b\phi\|&\le C\kappa_N\|S\phi\|+C\rho\|\phi\|,\\
\|\chi_2d_\phi\|&\le Ce^{-cs}\beta\|\phi\|,\\
\|[C,\chi_2]w\|&\le Ch\alpha\|\phi\|.
\end{aligned}
\tag{32}
$$

The first line is (19), now with $g=\phi$ and $\chi=\chi_2$. All exponentially small terms below include harmless polynomial factors. Combining (26)–(32), using $h=o(\rho)$ and $h\alpha=o(\rho)$, proves the new physical charge estimate

$$
\boxed{\|D\Psi\|\le(1+C/s)\|Sf\|+C\rho\|\zeta\|.}
\tag{33}
$$

No curvature factor in $C_+Y$ is used. The nonlocal correction always uses the actual inverse $K$; the finite trial is used only in the proved mixed comparison and later norm comparison.

## Norm and physical symmetry

The two terms in (28) are orthogonal because $J^*\chi_2Q=0$. Consequently (4), (27) give

$$
\|\Psi\|^2=\|\phi\|^2+\|\chi_2KB_0\phi\|^2
\le(1+C/s)\|\zeta\|^2.
\tag{34}
$$

Thus the operator

$$
\mathscr L_v
=(J-\chi_2KB_0)
\left[I-\chi_1S^{-1}(1-E)V\right]\chi_0E
\tag{35}
$$

is bounded from the ordinary physical canonical space into the actual charge domain. Choose a scalar $c_N=1+C/s$ large enough for $\|c_N^{-1}\mathscr L_v\|\le1$. The physical lift is $\mathcal U_v^{-1}c_N^{-1}\mathscr L_v\zeta$. This rescaling changes norm comparisons only by $O(s^{-1})\|\zeta\|$ and does not increase its energy. Constants can be chosen uniformly over the actual scalar family at fixed observation threshold.

Every factor is equivariant for the residual block group. The physical canonical spectral calculus acts on the Gauss-constrained space, and the scalar cutoffs are invariant. Total fermion parity is preserved: $S^{-1}(1-E)V$ and $KB_0$ are even. Spatial rotations relabel the selected spinor and the actual geometric data covariantly. No choice $v=v(b)$ is differentiated.

The pulled-back vector is an original physical form vector. The physical supersymmetry identity therefore yields, for each of the sixteen real orthonormal original charge labels $\beta$,

$$
\|Q_\beta\mathcal U_v^{-1}\Psi\|^2
=q_{\rm phys}[\mathcal U_v^{-1}\Psi]
=\|D\Psi\|^2.
\tag{36}
$$

This controls all charges on one actual lift. It does not compare sixteen frozen kernels or identify their separate selected graph rotations.

## Original packet reconstruction

Return to $\zeta=\eta=J^*u$. The accepted canonical filter, with its retained leading charge constant, gives

$$
\begin{aligned}
\|Sf\|&\le(1+C/s)\sqrt{\mathcal Q}+C\rho\sqrt{\mathcal M},\\
\|\eta-f\|^2&\le C(\mathcal Q/h+s^{-2}\mathcal M),\qquad
\|\eta\|\le\sqrt{\mathcal M}.
\end{aligned}
\tag{37}
$$

Equation (33) then gives $\|D\Psi\|\le(1+C/s)\sqrt{\mathcal Q}+C\rho\sqrt{\mathcal M}$. A fixed Young inequality, for sufficiently large $N$ at the fixed geometry, gives the universal leading multiplier two in (2).

The new vector stays close to the first finite-trial lift of the same canonical coefficient. From $KCYf=Yf$ one has $Yf-KB_0f=-KB_1f$. Equations (10), (19), (23), (27), and (28) therefore imply

$$
\begin{aligned}
\|\Psi-(J-Y)f\|
&\le\|(J-\chi_2KB_0)(\phi-f)\|
 +\|KB_1f\|+\|(1-\chi_2)KB_0f\|\\
&\le Cs^{-1}(\|\zeta\|+\|Sf\|/\beta).
\end{aligned}
\tag{38}
$$

In particular it is at most $C\|\zeta\|/s$ for the input (13). The preceding actual corrected capture is

$$
\|u-(J-Y)\eta\|^2
\le C(\mathcal Q/\lambda+s^{-2}\mathcal M).
\tag{39}
$$

Combine (37)–(39), use $\|J-Y\|\le1+C/s$, and then apply the normalization after (35). This proves the squared reconstruction estimate in (2). It is an actual charge-domain reconstruction at the same norm-error scale as the preceding norm-only reconstruction.

There is also a useful prescribed-coefficient version. If a physical canonical coefficient $f_0$ has safe compact support where $\chi_0=1$, take $\zeta=f_0$ and $f=\chi_0Ef_0$. Then

$$
\|Sf\|\le\|Sf_0\|+Ch\|f_0\|,\qquad
\|f-f_0\|\le\tau^{-1}\|Sf_0\|.
\tag{40}
$$

Thus (33) supplies a physical mass-order lift whenever $q_s[f_0]$ is of mass order. Its squared norm error relative to the first finite-trial lift $(J-Y)f_0$ is bounded by $C(q_s[f_0]/h+s^{-2}\|f_0\|^2)$. This is a form-energy assertion. The output is not claimed to lie in an exact physical mass spectral window.

## Actual scalar family

Use the original refined row $\psi_{\alpha,g}=f_{\alpha,g}\psi_\alpha$ and normalized Haar measure. Put

$$
M_a=\sum_\alpha\int\|\psi_{\alpha,g}\|^2dg,
\qquad Q_a=\sum_\alpha\int q_{\rm phys}[\psi_{\alpha,g}]dg.
\tag{41}
$$

The complete frame derivative is already included in $Q_a$. For fixed rank the canonical window is independent of $g$, because $S_{k,g}^2=H_{s,k}$ on the ordinary physical slow space. All three cutoffs can be chosen measurably and covariantly with one fixed-$a$ margin; their construction uses the same uniform safe-gap Lipschitz bounds as the preceding one-cutoff theorem. There is no additional rank sum or atlas partition.

Apply the normalized lift to each actual $\eta_{\alpha,g}$ and denote the pulled-back physical outputs by $\psi^{\mathrm{new}}_{\alpha,g}$. Integrating the charge-level estimate before using Young's inequality proves

$$
\boxed{
\begin{aligned}
\sum_\alpha\int q_{\rm phys}[\psi^{\mathrm{new}}_{\alpha,g}]dg
&\le2Q_a+F(a)h s^{-3}M_a,\\
\sum_\alpha\int
\|\psi_{\alpha,g}-\psi^{\mathrm{new}}_{\alpha,g}\|^2dg
&\le C_a(Q_a/h+s^{-2}M_a),\\
\sum_\alpha\int\|\psi^{\mathrm{new}}_{\alpha,g}\|^2dg&\le M_a.
\end{aligned}
}
\tag{42}
$$

The frame can also be synthesized in the original physical space:

$$
\overline\psi_\alpha^{\mathrm{new}}
=\int f_{\alpha,g}\psi^{\mathrm{new}}_{\alpha,g}\,dg.
\tag{43}
$$

The globally regularized scalar frame satisfies $\int f_g^2dg\le1$, equals one on the original observation support, and has $\int|\nabla f_g|^2dg\le C_a$ on the fixed safe neighborhood. Its actual coordinate pullback has the same fixed bound on the collar. The row of scalar charge commutators therefore has operator norm at most $C_a h$: for a real scalar gradient the Clifford square is a scalar, and integrating that square gives the stated gradient bound. Consequently

$$
\left(\sum_\alpha q_{\rm phys}[\overline\psi_\alpha^{\mathrm{new}}]\right)^{1/2}
\le\left(\sum_\alpha\int q_{\rm phys}[\psi^{\mathrm{new}}_{\alpha,g}]dg\right)^{1/2}
 +C_a h\sqrt{M_a}.
\tag{44}
$$

Use the stronger charge-level bound preceding (42), and $h=o(\rho)$, before squaring. The synthesis is contractive and preserves the actual reconstruction error. It obeys

$$
\boxed{
\begin{aligned}
\sum_\alpha q_{\rm phys}[\overline\psi_\alpha^{\mathrm{new}}]
&\le2Q_a+F(a)h s^{-3}M_a,\\
\sum_\alpha\|\psi_\alpha-\overline\psi_\alpha^{\mathrm{new}}\|^2
&\le C_a(Q_a/h+s^{-2}M_a),\\
\sum_\alpha\|\overline\psi_\alpha^{\mathrm{new}}\|^2&\le M_a.
\end{aligned}
}
\tag{45}
$$

For the reconstruction line, write the difference as $\int f_g(f_g\psi_\alpha-\psi^{\mathrm{new}}_{\alpha,g})dg$ and use the contractive frame row. This establishes actual physical mass reconstruction of the scalar observation row, rather than only an estimate on its canonical coefficients.

On the original low spectral input with cutoff $e_N\le C_0h^{5/3}$, retain the accepted whole-row estimate

$$
Q_a\le\left[e_N\|\mathcal R_a\Pi_{e_N}\|^2+C_a h^2+e_a(N)\right]\|\psi\|^2.
\tag{46}
$$

Inserting (46) in (42) or (45) gives the physical row energy bound $[2e_N\|\mathcal R_a\Pi_{e_N}\|^2+F(a)(h/s^3+h^2)+e_a(N)]\|\psi\|^2$. The spectral factor stays the operator norm of the entire observation row. It is not replaced by $e_NM_a$ for an individual input vector.

At mass order the stronger charge estimate preserves the leading energy coefficient one. Before applying Young's inequality, both the lifted family and its synthesis obey $\sqrt{Q_{\rm new}}\le(1+C_a/s)\sqrt{Q_a}+C_a\rho\sqrt{M_a}$. If $Q_a\le C_a h^{5/3}U$ and $M_a\le U$, its cross term has size $\rho h^{5/6}U=O(h^{41/24})U$, while $Q_a/s$ and $\rho^2M_a$ are smaller. Therefore

$$
\boxed{
Q_{\rm new}\le Q_a+C_a h^{41/24}U
\le\left[e_N\|\mathcal R_a\Pi_{e_N}\|^2
+C_a h^{41/24}+e_a(N)\right]\|\psi\|^2,
\qquad U=\|\psi\|^2.
}
\tag{47}
$$

Since $41/24>5/3$, this is an energy-preserving reduction up to $o(h^{5/3})$ at each fixed observation parameter. It applies to either physical row in (42) or (45); it does not substitute the actual observed norm for the whole-row spectral factor.

## Curvature scope

The preceding theorem gives the original physical weighted-curvature moment $\int\mathfrak W\|\Psi\|^2\lesssim Q_a/\lambda+s^{-2}M_a$. That observation does not, by itself, bound the derivative of a selected vacuum or the derivative of $Y$. In particular no estimate $\|C_+Yf\|^2\lesssim(h/s)\int\mathfrak W|f|^2+h/s^3\|f\|^2$ has been inferred here. The new construction removes the problematic charge component through (22) and the actual inverse in (28).

The [paid postfilter curvature collar](core-quadratic-curvature-collar.md) supplies a canonical mass coefficient with shrinking $\mathfrak W$ support. The lift theorem can be applied to that coefficient by using (40). Its new spectral multiplier and native correction need not preserve the shrinking support. Neither (38) nor the small reconstruction error transfers a curvature moment to the new physical output without an additional weighted argument.

The separate [vacuum-geometry theorem](core-quadratic-vacuum-geometry.md) proves scalar dispersion comparable to $\min\{1,\mathfrak W\}$ and a common modified-fast source of size $C\lambda\mathfrak W$. It also exhibits a nonzero normal derivative of the selected-vacuum difference at a commuting background. These statements explain why scalar norm closeness alone does not remove the differentiated trial term. The native lift above uses the complete source instead of differentiating a scalar overlap bound.

The closed conclusions are a physical mass-order lift, all-sixteen-charge control on the same lifted vector, and actual physical reconstruction of the scalar row. They do not prove a positive original observed norm, an exact common selected vacuum, an exact physical mass spectral range, a positive-energy point-spectrum atom, or the original finite-mass accumulation claim. Fixed-parameter constants also do not provide an explicit power-law rate for a shrinking observation threshold.

## Source record

The unit ENTRY was read in full at the start of this batch and after context recovery. One existing helper was reused, without further delegation, for the mixed compression, native cutoff and compact-lift calculation; its complete new temporary proof was read. The complete new curvature-collar and vacuum-geometry notes were also read; their geometric statements are not premises of the native lift proof above. Accepted unchanged proofs were used only at the interfaces explicitly stated here.

This task used no external retrieval, numerical research computation, other research unit, partner-local or partner-linked source, excluded batch-30 source, forum action, index edit or git operation. Only this new repository note was written. The new direct derivation remains subject to independent review.

## Fifty-ninth batch continuation

The fifty-ninth batch proves a [mass-scaled physical graph comparison](core-quadratic-graph-reconstruction.md) for this same lift and its [untruncated weighted-curvature bound](core-quadratic-weighted-lift.md). A [finite peeled-cluster localization](core-quadratic-cluster-geometry.md) then has leading energy coefficient one and submass added cost. The observation lower bound, exact child dynamics and spectral atoms remain separate.
