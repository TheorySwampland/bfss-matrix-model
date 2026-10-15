# SU(4) retained projection current

Date: 2026-10-16. Batch: 051. Status: an absorbable transition from the exact coarse outer current to the common fine retained current at cubic kinetic weight, including the actual inner complement and both charge-source columns. The unit [ENTRY](../ENTRY.md) was read in full. The local corrected charge lift from Batch 050 is used as an established input. These new deductions await independent review. A global positive center field and lateral interface assembly are separate requirements.

## Result

Work on a fixed comparable-scale collar $|x|\asymp |y|\asymp R$, with all gaps required by the selected $2+1+1$ refinement bounded below by a fixed multiple of $R$. In the complete coarse and fine spaces put

$$
K_o=H_3+T_y=S_o^2,
\qquad K_f=H_2+T_x+T_y=S_f^2.
\tag{1}
$$

Let $T$ be the actual inner $2+1$ embedding, including its normal density and physical Clifford identification, and set $P=TT^*$, $Q=1-P$. The actual coarse coefficient and its charge partner decompose as

$$
f_o=Tf_n+g,
\qquad h_o=Th_n+k,
\qquad T^*g=T^*k=0.
\tag{2}
$$

The subscript $n$ denotes the nested retained coefficient. All $H_2$ and $H_3$ modes are present. The finite charge orbit satisfies $h_{o,I}=\pm\sqrt E f_{o,I'}$, $0<E\le M$, and the same relation holds in each projected row.

Use the bounded outer generator from [exact child outer current](exact-child-outer-current.md),

$$
a_N(r)=\frac{r^4}{(1+r/N)^4},
\quad A_N=\tfrac12(a_N\widehat y\cdot p_y+p_y\cdot a_N\widehat y),
\quad D_N=i[S_o,A_N],
\qquad r=|y|.
\tag{3}
$$

Let $\mathcal C_N$ be its center current and $\mathcal E_N$ its positive center energy from that note. Its derivative weight tends to $4r^3$. For a shared real transition cutoff $\theta$, with $|d\theta|\le C/R$, the complete ordinary cutoff-current expressions in the coarse row and the nested retained row obey

$$
\boxed{
|\mathfrak L_{o,N,R}-\mathfrak L_{n,N,R}|
\le\varepsilon\sum_I\mathcal E_N[\theta f_{n,I}]
+C_{\varepsilon,M}n_R^2.
}
\tag{4}
$$

Here every inherited ordinary cutoff source is retained in $\mathfrak L$; its definition is given below. The enlarged local masses have finite overlap and satisfy $\sum_Rn_R^2\le C_M\|\psi\|^2$. The constants in (4) are independent of the bounded regularizer $N$.

The same estimate holds for the complete complementary part of that cutoff current. Combining it with the actual nested/direct-fine comparison replaces $f_n$ by the common direct-fine coefficient. Thus the change of retained projection costs an arbitrarily small part of the positive center energy plus $C_{\varepsilon,M}\|\psi\|^2$. This concerns the outer generator transported to the fine row; a different principal center field must still be matched by the global construction.

## Spectator derivative estimate

The [actual refinement estimate](su4-refinement-neck-current.md) supplies

$$
\|g\|_{\mathcal V_o}\le CR^{-1}n_R,
\qquad \|g\|\le CR^{-3/2}n_R.
\tag{5}
$$

Its full graph estimate alone would give a nonsummable $R n_R^2$ bound for the cubic center current of $g$. The additional fact needed here is

$$
\boxed{\|p_y g\|\le C_MR^{-3/2}n_R.}
\tag{6}
$$

The following records the padded-source argument for (6). It also specifies why no derivative of a bulk source is required. Split an actual energy eigenvector into the two eigenspaces of one physical charge, with $q=\pm\sqrt E$. These projections are contractions and introduce no inverse-energy factor. Three nested padded coefficient restrictions have equations

$$
(S_o-q)f^{(j)}
=F_j+\sum_\nu M_{j\nu,R}(y)f^{(j+1)}_\nu,
\qquad j=0,1,2,
\tag{7}
$$

where

$$
\|F_j\|\le C_MR^{-5/2}n_R,
\quad
\|\partial_y^\alpha M_{j\nu,R}\|\le C_\alpha R^{-1-|\alpha|}
\quad (|\alpha|\le2),
\quad \|f^{(3)}\|_{\mathcal V_o}\le C_Mn_R.
\tag{8}
$$

The $M$ are bounded operators on the complete internal Hilbert space; they need not be scalar. They are the ordinary slow cutoff symbols between successive padded physical restrictions. Coercive cutoff tails and the actual symbol-extraction error belong to $F_j$. The same finite collar enlargement used in the actual charge-source construction provides (7)–(8). It does not replace an ordinary $R^{-1}$ source by a bulk source.

Choose fixed nested high-$p_y$ cutoffs $\chi_j$ with separated supports from $1-\chi_{j+1}$ and all supported where $|p_y|>2\sqrt{2M+1}$. Since $S_o^2=H_3+|p_y|^2/2$ and $H_3\ge0$, the high-momentum inverse of $S_o-q$ maps $L^2$ uniformly to the complete form graph. No lower bound on a positive internal threshold is needed.

The separated Fourier supports and Taylor expansion of the convolution kernel through first order imply

$$
\|\chi_jM_{j\nu,R}(1-\chi_{j+1})\|
\le C_MR^{-3}.
\tag{9}
$$

The constant and linear Taylor terms vanish by separated multiplier support; the quadratic remainder uses the second derivative in (8). This argument works for bounded operator-valued $M$. Setting $X_j=\|\chi_j f^{(j)}\|_{\mathcal V_o}$ gives

$$
X_j\le C_M\bigl(R^{-5/2}n_R+R^{-1}X_{j+1}+R^{-3}n_R\bigr),
\qquad X_0\le C_MR^{-5/2}n_R.
\tag{10}
$$

The inner projection is independent of $y$, so $[Q,p_y]=[Q,\chi_0]=0$. The fixed low-momentum part of $p_yg$ is bounded by $C\|g\|$; its high-momentum part is bounded by $CX_0$. Equations (5) and (10) prove (6). Apply this to every member of the finite charge orbit, including $k=\pm\sqrt E g'$. All collar enlargements are finite, so their squared $n_R$ remain summable.

## Corrected lift consequence

The same estimate applies to the correction in the [local coarse charge lift](su4-local-coarse-charge-lift.md), on these actual padded inputs. This is stronger than its operator estimate in the full form norm and does not differentiate its least-squares inverse.

Let a padded fine family satisfy the analogue of (7) for $S_f$, and set

$$
u^{(j)}=T_{q,R}f^{(j)}=(T+Z_{q,R})f^{(j)}.
\tag{11}
$$

Use a fixed enlarged local lift containing all three padded input supports. The established lift theorem gives $T^*T_{q,R}=I$ and

$$
(S_o-q)u^{(j)}
=TF_j+\mathcal E_{q,R}f^{(j)}
+\sum_\nu (TM_{j\nu,R}T^*)u^{(j+1)}_\nu,
\tag{12}
$$

with $\|\mathcal E_{q,R}f^{(j)}\|\le C_MR^{-5/2}n_R$. Because $\partial_yT=0$, the lifted matrices $TM T^*$ retain exactly the derivative bounds (8). The outputs have the complete coarse form bound required at the last padded level. Thus the same high-momentum argument, together with $\|Z_{q,R}f^{(0)}\|\le C_MR^{-3/2}n_R$, yields

$$
\boxed{
\|p_yZ_{q,R}f^{(0)}\|\le C_MR^{-3/2}n_R.
}
\tag{13}
$$

This is an estimate for the stated source-controlled families, not for arbitrary inputs to $Z_{q,R}$. It permits the compact corrected coarse extension to use the same projection-current bound below. No new construction or self-adjointness assertion for the compressed charge is involved.

## Exact outer projection

Inside $H_3^{\rm phys}\otimes L^2_y$, the inner embedding is $T_{2+1}\otimes I_y$. Its normal coordinate change, density, and Clifford unitary depend on $(B_2,x)$ only. The physical even Clifford identification intertwines the graded outer charge. Consequently

$$
[A_N,P]=[D_N,P]=0,
\qquad A_NT=TA_N^{f},
\qquad D_NT=TD_N^{f}.
\tag{14}
$$

These identities are exact. The outer physical extraction's $y$ dependence belongs to its embedding $J_o$ and the already estimated outer bulk source. It is not an extra connection in the inner projection $P$. In any other trivialization depending on $y$, the momentum and current must be transported with their connection; (14) then holds in its covariant form.

Choose the coarse and fine representatives of $\theta$ to agree on the entire compact fast support of $T$. Then $\theta_oT=T\theta_f$ and $[\theta_o,P]=0$. We suppress this representative label below. The orthogonal current and energy decompositions are

$$
\begin{aligned}
\mathcal C_N[\theta f_o]
&=\mathcal C_N[\theta f_n]+\mathcal C_N[\theta g],\\
\mathcal E_N[\theta f_o]
&=\mathcal E_N[\theta f_n]+\mathcal E_N[\theta g].
\end{aligned}
\tag{15}
$$

On $r\asymp R$, the current coefficients satisfy, uniformly in $N$,

$$
\begin{aligned}
|\mathcal C_N[\theta g]|+\mathcal E_N[\theta g]
&\le C\bigl(R^3\|p_y(\theta g)\|^2+R\|\theta g\|^2\bigr)
\le C_Mn_R^2,\\
\|A_N\theta g\|+\|A_N\theta k\|&\le C_MR^{5/2}n_R,\\
\|D_N\theta g\|&\le C_MR^{3/2}n_R.
\end{aligned}
\tag{16}
$$

The derivative of $\theta$ in the first line costs only $R^{-1}\|g\|$. These estimates follow from (5)–(6); the full child derivative of $g$ is never assigned the improved rate.

## Projected source and cutoff defect

Retain both actual charge equations,

$$
S_of_o=h_o+F_o,
\qquad S_oh_o=E f_o+G_o.
\tag{17}
$$

Their retained equations are

$$
S_ff_n=h_n+F_n,
\qquad S_fh_n=E f_n+G_n,
\tag{18}
$$

where the [retained charge and adjoint estimate](fixed-rank-retained-supercharge.md) give

$$
\begin{aligned}
F_n&=T^*F_o-r_f,&r_f&=\Delta f_n+Ug,\\
G_n&=T^*G_o-r_h,&r_h&=\Delta h_n+Uk,\\
\|r_f\|+\|r_h\|&\le C_MR^{-5/2}n_R.
\end{aligned}
\tag{19}
$$

Here $\Delta=T^*S_oT-S_f$ and $U=T^*S_oQ$. The complete inner connection appears in these actual operators and is already included in (19).

There is also a bounded cutoff-symbol defect,

$$
L_\theta=[S_o,\theta]T-T[S_f,\theta],
\qquad \|L_\theta\|\le CR^{-5/2}.
\tag{20}
$$

Indeed the actual inner slow symbol differs from its product value by $O(|z|/R)$, $|d\theta|=O(R^{-1})$, and the fast vacuum has $\||z|\chi\|=O(R^{-1/2})$. Density and zero-order spin terms do not enter a scalar commutator. The representatives of $\theta$ agree throughout the compact vacuum support, so its separate fast trimming derivatives do not change (20).

Define $F_{o,\theta}=\theta F_o+[S_o,\theta]f_o$, and define $G_{o,\theta},F_{n,\theta},G_{n,\theta}$ in the same way. Skew-adjointness of the real-cutoff commutators gives the exact identities

$$
\begin{aligned}
\kappa_f&:=T^*F_{o,\theta}-F_{n,\theta}
=\theta r_f-L_\theta^*f_o,\\
\kappa_h&:=T^*G_{o,\theta}-G_{n,\theta}
=\theta r_h-L_\theta^*h_o,\\
\|\kappa_f\|+\|\kappa_h\|&\le C_MR^{-5/2}n_R.
\end{aligned}
\tag{21}
$$

Thus the off-diagonal projection connection in the cutoff source is controlled as a bounded source, rather than by an estimate on an unbounded inner momentum acting on $g$.

## Joint current identity

For the inner product conjugate-linear in its first entry, write

$$
\mathfrak J_N(F,G;u,v)
=2\operatorname{Re}i\bigl(
\langle G,A_Nu\rangle-\langle A_Nv,F\rangle\bigr)
+2\operatorname{Re}\langle F,D_Nu\rangle.
\tag{22}
$$

The two charge equations give $\mathcal C_N[u]=\mathfrak J_N(F,G;u,v)$, with the same complete source columns as in (17). Both terms containing the partner $v$ remain present. At each finite $N$ all coefficients of $A_N$ are bounded; the form-domain regularization in the exact-child current theorem justifies this weak identity without a differentiated source.

Apply it to the localized coarse and nested rows. Equations (14)–(15) and (21) give the sign-exact joint formula

$$
\boxed{
\begin{aligned}
&\mathfrak J_{o,N}(QF_{o,\theta},QG_{o,\theta};\theta g,\theta k)\\
&\qquad=\mathcal C_N[\theta g]
-\mathfrak J_{f,N}(\kappa_f,\kappa_h;\theta f_n,\theta h_n).
\end{aligned}
}
\tag{23}
$$

This is an identity for the complete complementary source current. It does not assign a separate equation of the form $(S_o-q)g=QF_o$ to $g$; the omitted inner coupling in that false equation is precisely accounted for by (19) and (21).

The elementary current inequalities are

$$
\|r^{-5/2}A_Nu\|^2
+\|r^{-5/2}D_Nu\|^2
\le C\mathcal E_N[u]
\tag{24}
$$

on the exterior collar. Applying them to (21), and summing the finite orbit so that $h_{n,I}=\pm\sqrt E f_{n,I'}$ is paid by the same energy, proves

$$
\boxed{
\left|\sum_I\mathfrak J_{o,N}
(QF_{o,\theta,I},QG_{o,\theta,I};\theta g_I,\theta k_I)\right|
\le\varepsilon\sum_I\mathcal E_N[\theta f_{n,I}]
+C_{\varepsilon,M}n_R^2.
}
\tag{25}
$$

Every coefficient is uniform in $N$. This is the direct bound for changing the retained projection.

## Ordinary cutoff current

To state the cutoff bookkeeping explicitly, write

$$
F_o=B_o+N_o,\qquad G_o=B'_o+N'_o,
\qquad \|B_o\|+\|B'_o\|\le C_MR^{-5/2}n_R.
\tag{26}
$$

The symbols $N_o,N'_o$ include all inherited ordinary cutoffs; they are not assigned the rate in (26). The ordinary columns after multiplication by $\theta$ are

$$
N_{o,\theta}=\theta N_o+[S_o,\theta]f_o,
\qquad
N'_{o,\theta}=\theta N'_o+[S_o,\theta]h_o.
\tag{27}
$$

Equation (16) bounds the complementary bulk contribution
$\mathfrak J_{o,N}(\theta QB_o,\theta QB'_o;\theta g,\theta k)$ by $C_Mn_R^2$. Subtracting only this bulk part from (25) therefore gives

$$
\boxed{
\left|\sum_I\mathfrak J_{o,N}
(QN_{o,\theta,I},QN'_{o,\theta,I};\theta g_I,\theta k_I)\right|
\le\varepsilon\sum_I\mathcal E_N[\theta f_{n,I}]
+C_{\varepsilon,M}n_R^2.
}
\tag{28}
$$

This includes the full ordinary complementary transition current. In particular it includes inherited lateral cutoffs already present before applying $\theta$.

There is an equivalent comparison of complete coarse and nested cutoff currents. Define $\mathfrak L_o=\mathfrak J_o(N_{o,\theta},N'_{o,\theta};\theta f_o,\theta h_o)$ and define $\mathfrak L_n$ with the nested equation's ordinary columns. Its bulk columns are $T^*B_o-r_f$ and $T^*B'_o-r_h$, so they have the same $5/2$ bound by (19). The two exact source identities imply

$$
\mathfrak L_o-\mathfrak L_n
=\mathcal C_N[\theta g]
-(\mathfrak B_o-\mathfrak B_n),
\tag{29}
$$

where $\mathfrak B$ denotes the respective complete bulk source current. Each bulk term is bounded using (24) and Young's inequality. Equations (15)–(16) then prove (4).

This joint treatment is necessary at the stated information level. An isolated estimate of a Hamiltonian term containing $A_Ng$ and $[H_3,\theta]g$ can still cost $R^{1/2}n_R^2$: (6) improves only the outer derivative, while the available inner form norm is $O(R^{-1})n_R$. Equations (23) or (29) combine that term with its companion source and projection terms before any absolute-value estimate. No improved bound on the full inner derivative is assumed.

## Common fine current and scope

The actual shared-cutoff refinement comparison gives

$$
\|f_n-f_f\|_{\mathcal V_f}\le C_MR^{-3/2}n_R
\tag{30}
$$

for the common direct-fine output $f_f$, with the corresponding partner estimate. The outer current energy of the difference $f_n-f_f$ is therefore $O(n_R^2)$, by the same coefficient bound as (16). Polarization and Young's inequality compare the retained currents with an arbitrarily small multiple of their positive center energy. The nested and direct-fine bulk source budgets then compare their complete cutoff-current expressions by the exact identity (22). Alternatively this is the common fine-current comparison already established in [exact child outer current](exact-child-outer-current.md).

Combining (4), (28), and (30), and summing the finitely overlapping annuli, proves the claimed $\varepsilon$-energy plus $C_{\varepsilon,M}\|\psi\|^2$ projection-transition bound, uniformly in $N$. The signed common IMS cancellation remains the one in that existing fine-current calculation; it is not replaced by an unsigned estimate of an unknown first moment.

The new result resolves the inner-complement risk when the exact coarse outer current changes to its common fine retained representation. It also applies to the corrected extension on the source-controlled inputs in (11)–(13). It does not identify different lateral cluster labels, construct a global principal center field, or establish that field's Hessian and fourth-derivative positivity. Those remaining principal and interface questions are not consequences of the projection estimate alone.
