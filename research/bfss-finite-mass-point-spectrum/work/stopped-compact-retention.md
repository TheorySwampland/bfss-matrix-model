# A growing identity core and the compact-retention branch

## Result and scope

At fixed rank, failure of the half-position moment for an actual positive-energy point multiplet forces its energy to be an exact proper-child point threshold. The additional internal-escape assumption in the preceding batch is no longer needed. In particular, the original compact-retention branch is covered.

Let $h_n$ be the nonnegative internal BFSS Hamiltonian of rank $n$, set $\mathcal E_1=\{0\}$, and set $\mathcal E_n=\sigma_{\rm pp}(h_n)\cap[0,\infty)$ for $n\ge2$. Define the exact set

$$
\mathcal T_N^{\rm pp}
=\bigcup_{\substack{m\ge2,\ n_1+\cdots+n_m=N\\1\le n_j<N}}
\left\{\epsilon_1+\cdots+\epsilon_m:
                  \epsilon_j\in\mathcal E_{n_j}\right\}.
\tag{1}
$$

For the actual physical point multiplet and the fixed-rank forest used below, the new implication is

$$
\boxed{
\begin{gathered}
Q_\alpha\Psi=q\Psi\Gamma_\alpha,\qquad q>0,\qquad
\|\Omega_{\rm phys}^{1/2}\Psi\|=\infty\\
\Longrightarrow\qquad q^2\in\mathcal T_N^{\rm pp}.
\end{gathered}}
\tag{2}
$$

Equivalently, a point multiplet with $q^2\notin\mathcal T_N^{\rm pp}$ has finite half-position moment. The set in (1) is not replaced by its closure. A positive summand is an actual point eigenvalue of a strictly smaller rank, but need not equal $q^2$.

The mechanism is a new complete auxiliary analysis. It retains the identity on an expanding internal core and applies the preceding complete forest to the complementary row. A slowly varying two-row scalar column makes the connection between those rows small. The growing core replaces internal escape in every reconstruction error, while its bounded radius at each fixed auxiliary parameter lets total-radius escape handle the inherited connection and the weight source. No internal compact observation is assigned energy $q^2$ before the full free energy has been proved to vanish.

This is a seventieth-batch forward derivation, pending independent review. The entry was reread in full. The accepted inputs are the [complete forest module and new connection calculation](stopped-tail-current-closure.md), [point-origin total-radius current calculation](stopped-inherited-current.md), and [weighted-residual descent and point observation](stopped-energy-observation.md). They are used at their established scope. The new work is the growing identity core, its uniform module and current estimates, and the resulting removal of the internal-escape hypothesis. No rank-uniform bound, exclusion of positive point spectrum, or answer to the finite-mass accumulation question is asserted.

## Point-origin input without internal escape

Keep the original physical analysis and every inherited term:

$$
\begin{aligned}
\eta&=F\Psi,\qquad
(T_\alpha+B_\alpha)\eta=q\eta\Gamma_\alpha+e_\alpha,\\
T_\alpha&=S_\alpha+D_{z,\alpha},\qquad
T_\alpha^2=H_s+H_z,\\
B_\alpha&=B_{{\rm aux},\alpha}+HB_{0,\alpha}H^*,\\
r&=(R_0^2+|y|^2)^{1/2},\qquad
\Omega=(R^2+|y|^2+|z|^2)^{1/2}.
\end{aligned}
\tag{3}
$$

All old free coordinates $z$, copies and right multiplet indices are retained. The inner product is linear in its second argument, and $\nu=1/2$ is the canonical kinetic normalization. The rms subscript and $\operatorname{av}_\alpha$ refer to the normalized quadratic and linear averages over the sixteen charges.

Put

$$
\begin{aligned}
h_L(t)&=\frac{Lt}{L+t},\qquad W_L=\sqrt{h_L(\Omega)},\\
X_L&=\|W_L\eta\|^2\longrightarrow\infty,\qquad
\xi_L=\frac{W_L\eta}{\sqrt{X_L}},\\
b_{\alpha,L}&=\frac{W_LB_\alpha\eta}{\sqrt{X_L}},\qquad
e^W_{\alpha,L}=\frac{W_Le_\alpha}{\sqrt{X_L}},\\
g_{\alpha,L}&=[T_\alpha,W_L]W_L^{-1}\xi_L
             =-i a_L(\Omega)C_\alpha\xi_L,\\
a_L(t)&=\frac{L}{2t^2(L+t)},\qquad C_\alpha=c_\alpha(y,z),\\
\Delta_{\alpha,L}&=(T_\alpha-q\Gamma_\alpha^R)\xi_L
                 =e^W_{\alpha,L}-b_{\alpha,L}+g_{\alpha,L}.
\end{aligned}
\tag{4}
$$

The accepted physical/output weighted Gram comparison at exponent $1/2$ identifies failure of the physical moment with $X_L\to\infty$. Normalization gives total-radius escape,
$\|\mathbf1_{\{\Omega\le A\}}\xi_L\|\to0$ for each fixed $A$.
There is no assumption on $\|\mathbf1_{\{r\le A\}}\xi_L\|$.

The point-origin estimates from the preceding total-radius calculation use no internal escape:

$$
\begin{gathered}
\|\xi_L\|=1,\qquad
\|\Omega b_L\|_{\rm rms}\le C,\qquad
\|b_L\|_{\rm rms}\longrightarrow0,\\
\|\Omega e^W_L\|_{\rm rms}\longrightarrow0,\qquad
\|\Omega g_L\|_{\rm rms}\le C,\qquad
\|\Omega^{1/2}\Delta_L\|_{\rm rms}\longrightarrow0.
\end{gathered}
\tag{5}
$$

In particular $\xi_L$ is a canonical Weyl family with bounded free gradient. Choose a fixed smooth compact $0\le f(H_s)\le1$ equal to one on $[0,E]$, where $E>q^2$. The separated reduced-inverse argument and the BFSS kinetic form from that calculation give

$$
\begin{aligned}
\|\Omega^{1/2}(1-f^2)\xi_L\|
+\|\Omega^{1/2}T_\alpha(1-f^2)\xi_L\|&\longrightarrow0,\\
\|\nabla_y(1-f^2)\xi_L\|
+\|\nabla_z(1-f^2)\xi_L\|&\longrightarrow0.
\end{aligned}
\tag{6}
$$

The same statements hold with $1-f$. These estimates use (5), $H_s\le T_\alpha^2$ and the nonnegative quartic potential; no compact-retention alternative is discarded.

## Complete identity-core column

Fix sufficiently small $\varepsilon,\delta,\tau>0$. Let $G=G_{\varepsilon,\delta}$ be the complete internal forest of the sixty-seventh batch, with new Hermitian connection $U_\alpha$, source
$E_{G,\alpha}=(\mathsf S_\alpha+U_\alpha)G-GS_\alpha$,
and $D_G=I-G^*G$. Here $\mathsf S=S'_s+D_u$ includes its new free centers. The old $z$ variables are exact spectators.

Choose a fixed smooth $\Theta$ equal to zero on $(-\infty,0]$ and to $\pi/2$ on $[1,\infty)$. For $J$ above the fixed radius floor set

$$
\theta_J(r)=\Theta\!\left(\tau\log\frac rJ\right),\qquad
a_J=\cos\theta_J,\qquad b_J=\sin\theta_J,\qquad
V_J=\binom{a_J}{b_J}.
\tag{7}
$$

Thus $a_J=1,b_J=0$ for $r\le J$, and $a_J=0,b_J=1$ for $r\ge J e^{1/\tau}$. The scalar column is exactly isometric, and

$$
|r\nabla\theta_J|\le C\tau,\qquad
|\operatorname{Eul}\theta_J|\le C\tau,\qquad
|r^k\partial^k a_J|+|r^k\partial^k b_J|\le C_{k,\tau}.
\tag{8}
$$

All constants in (8) are independent of $J$.

Complete this binary column before applying the old complete forest. Write

$$
\begin{aligned}
L_{J,\alpha}&=[S_{\alpha,{\rm copy}},V_J],\\
C_{J,\alpha}&=L_{J,\alpha}V_J^*+V_JL_{J,\alpha}^*,\\
\Lambda&=\operatorname{diag}(I,G),\\
\widehat G_J&=\Lambda V_J,\qquad
\widehat U_{J,\alpha}
 =\operatorname{diag}(0,U_\alpha)-\Lambda C_{J,\alpha}\Lambda^*.
\end{aligned}
\tag{9}
$$

The first output is the unchanged internal product; its new-free Euler operator is zero. The second output is the entire old $G$ history sum. Its augmented internal charge is $\widehat{\mathsf S}_\alpha=\operatorname{diag}(S_\alpha,\mathsf S_\alpha)$, and the full output charge is $T'_\alpha=\widehat{\mathsf S}_\alpha+D_{z,\alpha}$. Both rows, all their descendants, and every cross kernel in $\widehat U_J$ are retained.

As for the original activity column,
$C_JV_J=L_J$, $V_J^*C_JV_J=0$, and both diagonal blocks of $C_J$ vanish. Its off-diagonal entries are $i c_\alpha(d\theta_J)$ and $-i c_\alpha(d\theta_J)$.
Consequently the following identities are exact:

$$
\boxed{
\begin{aligned}
\widehat D_J:=I-\widehat G_J^*\widehat G_J
 &=b_JD_Gb_J,\\
\widehat E_{J,\alpha}f
:=(\widehat{\mathsf S}_\alpha+\widehat U_{J,\alpha})
       \widehat G_Jf-\widehat G_JS_\alpha f
 &=\binom{0}{E_{G,\alpha}b_Jf}
   +\Lambda C_{J,\alpha}\binom{0}{D_Gb_Jf}.
\end{aligned}}
\tag{10}
$$

The copied Gram term in the second line is essential. It is not removed by declaring the scalar column complete.

Let $r_{\rm out}$ contain all retained internal coordinates, both newly free and stopped, and let $r_s$ contain only the remaining stopped coordinates. On the identity row, $r_s=r$. On every actual output support,

$$
\begin{aligned}
r_s&\le C_N\varepsilon r_{\rm out}+c_J,
\qquad c_J=J e^{1/\tau}+C_NR_0,\\
\|r_s\widehat G_Jv\|
&\le C_N\varepsilon\|rv\|+C_Nc_J\|v\|.
\end{aligned}
\tag{11}
$$

The refined row uses the original terminal geometry and the identity row has bounded radius $J e^{1/\tau}$. The norm inequality uses the original scalar weights and Gaussian/gate Cauchy--Schwarz estimates at each operation level. It is valid for arbitrary input $v$, so a preceding smooth filter creates no support assumption. The output total radius $\Omega'$ includes the unchanged $z$ variables.

## A uniform module with an active lower radius

The new right input to the old forest is $v_J=b_Jf(H_s)$, not a spectral projection. It is nevertheless a uniform instance of the accepted bounded right-energy module. On a fixed energy input space containing the support of $f$, the right charge is bounded, and

$$
S_\alpha b_Jf=b_JfS_\alpha+[S_\alpha,b_J]f,\qquad
\|b_Jf\|+\|S_\alpha b_Jf\|
+\|r[S_\alpha,b_J]f\|\le C_f(1+\tau).
\tag{12}
$$

This is precisely a bounded canonical input with one radial power of forcing. The bounded-module prefix induction applies directly to (12). No unfiltered boundedness of $E_G$ is used.

For completeness, the induction proceeds in the same order as the original proof. At each actual active prefix, the selected gap is at least $c_{N,\varepsilon,\delta}r$ outside its fixed proof neck. The local bounded-module capture first supplies the three-halves copied discard. The actual main local source has one radial power; a local connection acting on a discard preserves its three-halves bound by fixed radial conjugation. This supplies the next prefix's one-power forcing. Only after all prefixes are available is complete suffix capture used. All initial bounds in this induction are uniform in $J$ by (12). The same argument applies to $b_Jd(H_s)$ for any fixed smooth $d$ used on a left module.

It follows that the ordered module estimates

$$
\begin{gathered}
D_Gb_Jf,\ E_{G,\alpha}b_Jf\in\mathcal R_{3/2}^{(r)},\qquad
U_\alpha Gb_Jf\in\mathcal R_1^{(r)},\\
(I-H_j^*H_j)P_jb_Jf\in\mathcal R_{3/2}^{(r)}
\end{gathered}
\tag{13}
$$

have constants depending on $N,\varepsilon,\delta,\tau,f$ but not on $J$. Here $P_j,H_j$ are the complete actual prefixes and suffixes of $G$. The notation includes the fixed ordered radial conjugations used in the current estimates.

There is also an actual support fact. The original gates and extractions change total radius squared by a bounded removed fast norm. Scalar columns and their differentiated multipliers do not change it. Hence every raw term in (13) that starts after $b_J$, or after a derivative of $b_J$, has output radius at least $(J^2-C_N)^{1/2}$, with an enlarged fixed constant for finitely many operations. In particular it is at least $J/2$ for large $J$. This applies to coherent returns as well as forward analysis. A smooth filter preceding $b_J$ does not alter this fact.

Combining this support with (10), (13), and $|C_J|\le C\tau/r$ gives

$$
\boxed{
\begin{aligned}
\|\widehat D_Jf\|&\le C_{\varepsilon,\delta,\tau,f}J^{-3/2},\\
\|r_{\rm out}\widehat E_Jf\|_{\rm rms}
&\le C_{\varepsilon,\delta,\tau,f}J^{-1/2},\\
\|\widehat U_J\widehat G_Jf\|_{\rm rms}
&\le C_{\varepsilon,\delta,\tau,f}J^{-1},\\
\|r_{\rm out}^{1/2}\widehat U_J\widehat G_Jf\|_{\rm rms}
&\le C_{\varepsilon,\delta,\tau,f}J^{-1/2}.
\end{aligned}}
\tag{14}
$$

The last two estimates concern the actual source, not the operator norm of $\widehat U_J$ on arbitrary output vectors. Indeed its exact action is

$$
\widehat U_{J,\alpha}\widehat G_Jf
=\binom{0}{U_\alpha Gb_Jf}
 -\Lambda L_{J,\alpha}f
 +\Lambda C_{J,\alpha}\binom{0}{D_Gb_Jf}.
\tag{15}
$$

All terms in (15) start at radius at least $J$. In the notation below, $\eta_{\varepsilon,\delta,\tau}(J)$ denotes any of the finitely many nonnegative errors supplied by these estimates, enlarged as needed, and tending to zero for fixed $\varepsilon,\delta,\tau$. Its constants are not asserted to be uniform as those parameters vanish.

## Synthesized source and total internal Euler current

The needed synthesized bound also remains uniform in $J$. Put
$\mathcal M_{J,\alpha}=\widehat G_J^*\widehat U_{J,\alpha}\widehat G_J$.
Using $C_{J,22}=0$, $V_J^*C_JV_J=0$, and
$\operatorname{diag}(0,D_G)C_J\operatorname{diag}(0,D_G)=0$ gives the exact identity

$$
\boxed{
\mathcal M_{J,\alpha}
=b_JG^*U_\alpha Gb_J
 +b_JD_G[S_\alpha,b_J]
 +[S_\alpha,b_J]^*D_Gb_J.
}
\tag{16}
$$

Choose fixed smooth $d(H_s)$ with $df=f$. Then

$$
d\mathcal M_{J,\alpha}f\in\mathcal R_{3/2}^{(r)}
\quad\text{uniformly in }J.
\tag{17}
$$

Here is the required application of the synthesized module. For the first term in (16), expand the old complete connection as in its exact prefix/suffix identity:
$G^*U_\alpha G=\sum_j P_j^*M_j C_{j,\alpha}M_jP_j$,
where $M_j=I-D_j^{\rm suf}$. The right and left initial modules are now $b_Jf$ and $b_Jd$, both admitted uniformly by (12). The term with no suffix discard vanishes for each scalar-isometry step; the intrinsic extraction term is the accepted strong diagonal synthesized term on this bounded module. Every remaining term has an actual right discard or the adjoint of an actual left discard. Equation (13) and fixed radial conjugations prove (17). For the last two terms in (16), use respectively the adjoint left capture and the right capture from (13), together with $r[S_\alpha,b_J]$ bounded. No inherited $B_0$ enters this new synthesized calculation.

The leftmost multiplier in each term of (16) is $b_J$ or $[S_\alpha,b_J]^*$. Therefore
$\mathbf1_{\{r<J\}}\mathcal M_{J,\alpha}f=0$ exactly.
Although $d$ destroys this strict support, finite-propagation smooth spectral calculus gives arbitrarily rapid radial off-diagonal decay between $r\le J/2$ and $r\ge J$. Split the output of $d\mathcal M_Jf$ at $J/2$. On the outer part use (17); on the inner part use this off-diagonal bound and
$\|\mathcal M_Jf\|\le\|\widehat U_J\widehat G_Jf\|=O(J^{-1})$.
This proves

$$
\boxed{\|r\,d\mathcal M_Jf\|_{\rm rms}
\le C_{\varepsilon,\delta,\tau,f}J^{-1/2}.}
\tag{18}
$$

Let $A_{\rm int}$ be the total input internal Euler operator, and let
$A'_{\rm int}=A_u+A_s$ on the augmented output. The accepted raw Euler defect and (8) give

$$
X_{A,J}=A'_{\rm int}\widehat G_J-\widehat G_JA_{\rm int},
\qquad
\|X_{A,J}\|\le C_{\varepsilon,\delta,\tau},
\qquad
r^{-1}A_{\rm int}f,\ [A_{\rm int},f]\ \text{bounded}.
\tag{19}
$$

The constant in (19) is independent of $J$. For any norm-bounded input $\xi$, set $\rho=\widehat G_Jf\xi$. The exact three-term decomposition is

$$
\begin{aligned}
\langle\widehat U_{J,\alpha}\rho\Gamma_\alpha,A'_{\rm int}\rho\rangle
={}&\langle d\mathcal M_{J,\alpha}f\xi\Gamma_\alpha,
                                      A_{\rm int}f\xi\rangle\\
&+\langle\mathcal M_{J,\alpha}f\xi\Gamma_\alpha,
                              (1-d)[A_{\rm int},f]\xi\rangle\\
&+\langle\widehat U_{J,\alpha}\rho\Gamma_\alpha,X_{A,J}f\xi\rangle .
\end{aligned}
\tag{20}
$$

Equations (14), (18), and (19) make its absolute value at most
$C_{\varepsilon,\delta,\tau,f}J^{-1/2}$.
This total internal Euler cancellation holds uniformly on the bounded input family; no internal escape or point equation is used in (20).

## Complete stopped source and an output test bound

Apply the original exact full-connection expansion to input $b_Jf\xi$. Its copied-return part contains
$d_j=(I-H_j^*H_j)P_jb_Jf\xi$.
Equation (13) and the active lower radius give

$$
\|r_jd_j\|\le C_{\varepsilon,\delta,\tau,f}J^{-1/2}.
\tag{21}
$$

Thus the complete copied-discard contribution to the left stopped-radius source is small without any assumption on the input's local mass.

For the actual main sources, the original running-minimum geometry gives $C_N\varepsilon$ for selection/root and diagonal sources, and $C_N\delta$ for the old activity sources. The estimates use their actual squared scalar weights at each level. The fixed bounded-core output contributes $O(J^{-1})$ by (14). Once $J$ exceeds the fixed parameter-dependent proof neck, its input pieces are absent. The new binary activity source in (15) contributes at most $C_N\tau$: its derivative is bounded by $C\tau/r$, and both the identity row and all descendants have remaining-stopped radius bounded by a constant times the radius at that step. Its copied-return term is covered by (21).

Consequently the full source, including every mixed kernel, satisfies

$$
\boxed{
\|r_s\widehat U_J\widehat G_Jf\|_{\rm rms}
\le C_{N,f}(\varepsilon+\delta+\tau)
    +\eta_{\varepsilon,\delta,\tau}(J).
}
\tag{22}
$$

The leading constant in (22) is independent of all three small parameters. This is an actual-source bound, not a small norm assertion for $r_s\widehat U_J$ on arbitrary outputs.

To pair this source with $A_s$, choose a fixed smooth output filter
$k(H'_{\rm int})$, equal to one on an interval strictly larger than the support of $f$, where
$H'_{\rm int}=(\widehat{\mathsf S}_\alpha)^2$.
The internal canonical intertwining error is

$$
\mathscr I_{J,\alpha}
=(\widehat{\mathsf S}_\alpha\widehat G_J-\widehat G_JS_\alpha)f
=\widehat E_{J,\alpha}f-\widehat U_{J,\alpha}\widehat G_Jf.
\tag{23}
$$

It has norm $O(J^{-1})$ and left half-radius norm $O(J^{-1/2})$, by (14). The separated Sylvester formula from the preceding complete-forest proof, with its fixed radial conjugations, therefore gives for
$A_J^{\rm hi}=(1-k)\widehat G_Jf$

$$
\|A_J^{\rm hi}\|+\|\widehat{\mathsf S}_\alpha A_J^{\rm hi}\|
\le C_{\varepsilon,\delta,\tau,f}J^{-1},\qquad
\|r_{\rm out}^{1/2}A_J^{\rm hi}\|
\le C_{\varepsilon,\delta,\tau,f}J^{-1/2}.
\tag{24}
$$

No unfiltered graph of the analysis map is required. The BFSS form, with nonnegative quartic potential and fermionic potential bounded by $C_Nr_s$, now implies
$\|\nabla_s A_J^{\rm hi}\|\le\eta_{\varepsilon,\delta,\tau}(J)$.
The low output band has the uniform canonical estimate
$\|r_s^{-1}A_s k(H'_{\rm int})\|\le C_{N,k}$.
There are finitely many canonical rank patterns; spectator free energies and duplicate history labels do not change this constant. Hence

$$
\boxed{
\|r_s^{-1}A_s\widehat G_Jf\|
\le C_{N,k}+\eta_{\varepsilon,\delta,\tau}(J).
}
\tag{25}
$$

Define $j_{\widehat U,A}=-2q\operatorname{av}_\alpha
\operatorname{Im}\langle\widehat U_{J,\alpha}\rho\Gamma_\alpha,A\rho\rangle$.
Combining (20), (22), and (25), and using $A_u=A'_{\rm int}-A_s$, proves

$$
\boxed{
|j_{\widehat U,A_u}|
\le C_{N,q,f}(\varepsilon+\delta+\tau)
   +\eta_{\varepsilon,\delta,\tau}(J).
}
\tag{26}
$$

This is the replacement for the internally escaping new-connection theorem. Its proof retains the entire augmented output and has not selected an exterior or fully free row.

## Canonical packet and old-free bridge

Set

$$
\begin{aligned}
K_J&=\widehat G_Jf,\qquad
\rho_{J,L}=K_J\xi_L,\qquad A_F=A_z+A_u,\\
D_{K,J}&=I-K_J^*K_J=(1-f^2)+f\widehat D_Jf.
\end{aligned}
\tag{27}
$$

All fixed-parameter limits below first take $L\to\infty$. Equations (6), (14), and (23) give

$$
\begin{aligned}
\limsup_L\bigl|\|\rho_{J,L}\|^2-1\bigr|
&\le\eta_{\varepsilon,\delta,\tau}(J),\\
\limsup_L\|(T'_\alpha-q\Gamma_\alpha^R)\rho_{J,L}\|_{\rm rms}
&\le\eta_{\varepsilon,\delta,\tau}(J).
\end{aligned}
\tag{28}
$$

The canonical and free charge graphs are uniformly bounded once $J$ is sufficiently large at fixed parameters. The old free derivative and Clifford action pass through $K_J$ exactly. Thus (6) and the first line of (14) give

$$
\begin{aligned}
\limsup_L\bigl(\|D_{K,J}\xi_L\|
                    +\|D_{K,J}\nabla_z\xi_L\|\bigr)
&\le\eta_{\varepsilon,\delta,\tau}(J),\\
\limsup_L\left|
\|\nabla_z\rho_{J,L}\|^2-\|\nabla_z\xi_L\|^2
\right|
&\le\eta_{\varepsilon,\delta,\tau}(J).
\end{aligned}
\tag{29}
$$

In the first line the new Gram contribution is in fact $O(J^{-3/2})$. This replaces the old use of internal escape. It is not claimed to vanish as $L\to\infty$ at fixed $J$.

For a source $c_L$ with $\|\Omega c_L\|_{\rm rms}\le C$, define
$j_{c,K,A}=-2q\operatorname{av}_\alpha
\operatorname{Im}\langle K_Jc_{\alpha,L}\Gamma_\alpha,A\rho_{J,L}\rangle$.
Internality gives $K_J^*A_zK_J=(I-D_{K,J})A_z$, and
$\|\Omega^{-1}D_{K,J}A_z\xi_L\|$ is controlled by the first line of (29). Therefore

$$
\begin{aligned}
j_{c,K,A_z}
={}&-2q\operatorname{av}_\alpha\operatorname{Im}
 \langle c_{\alpha,L}\Gamma_\alpha,A_z\xi_L\rangle\\
&+o_{\varepsilon,\delta,\tau,J}(1)
 +O\!\left(\eta_{\varepsilon,\delta,\tau}(J)\right).
\end{aligned}
\tag{30}
$$

This will be used for both $b_L$ and $g_L$. In particular no total-radius weight is imposed on the internal refinement error.

The output family escapes every fixed total-radius ball at fixed parameters. The maps and their input-filtered canonical defects have bounded fixed total-radius conjugations, uniformly in the old free spectator. Apply such a conjugation to $\Omega^{-p}\xi_L\to0$ and use $T'_\alpha\rho_{J,L}=q\rho_{J,L}\Gamma_\alpha+K_J\Delta_{\alpha,L}+\mathscr I_{J,\alpha}\xi_L$, with $\Delta_{\alpha,L}\to0$. This proves local norm and local charge escape for $\rho_{J,L}$; local ellipticity with bounded potential then gives local ordinary derivative escape. This statement does not require the global residual in (28) to vanish at fixed $J$.

Using (11) on $\Omega'>A$, and this local derivative escape on $\Omega'\le A$, gives

$$
\limsup_L\|\Omega'^{-1}A_s\rho_{J,L}\|
\le C_N\varepsilon
       \left(C_{N,k}+\eta_{\varepsilon,\delta,\tau}(J)\right).
\tag{31}
$$

Here $A\to\infty$ is taken after $L\to\infty$ with $J$ fixed, so the large but finite $c_J/A$ term disappears. No comparison uniform in $c_J$ is needed.

## Inherited current and radial weight source

The original total Euler estimate, which retains the full $B_\alpha$, is

$$
\left|-2q\operatorname{av}_\alpha\operatorname{Im}
\langle B_\alpha\eta\Gamma_\alpha,
             W_LA_{\rm tot}W_L\eta\rangle\right|\le C\|\Psi\|^2.
\tag{32}
$$

Transport its internal part exactly as a source pairing:

$$
\begin{aligned}
\langle K_Jb_{\alpha,L},A'_{\rm int}K_J\xi_L\rangle
={}&\langle b_{\alpha,L},fA_{\rm int}f\xi_L\rangle\\
&-\langle\widehat D_Jfb_{\alpha,L},A_{\rm int}f\xi_L\rangle\\
&+\langle K_Jb_{\alpha,L},X_{A,J}f\xi_L\rangle .
\end{aligned}
\tag{33}
$$

The last two terms tend to zero as $L\to\infty$ at fixed parameters and $J$: use the bounded $r\widehat D_Jf$ module, $r^{-1}A_{\rm int}f$, (19), and $b_L\to0$. Boundedness of $[A_{\rm int},f]$ and the ordinary off-band gradient in (6), paired with $\Omega b_L$, remove $f$ from the first term. Combine this with the old-free bridge (30) and (32).

For the remaining-stopped part, (11) applied to $fb_L$ gives
$\limsup_L\|r_sK_Jb_L\|_{\rm rms}\le C\varepsilon$,
since $c_J\|fb_L\|\to0$ for fixed $J$. Pair it with (25). The result is

$$
\boxed{
\limsup_L|j_{b,K,A_F}|
\le C\varepsilon+\eta_{\varepsilon,\delta,\tau}(J).
}
\tag{34}
$$

Every original mixed term, including $HB_0H^*$, remains inside $b_L$ throughout. The representation $b_L=W_LB_\alpha W_L^{-1}\xi_L$ has not been treated as a Hermitian operator.

The radial weight-source transport from the preceding total-radius calculation also applies to $\widehat G_J$. The added scalar column commutes with coordinate Clifford multiplication and with scalar radial multipliers; its derivatives enter only the already bounded modules. Thus, at fixed parameters and $J$,

$$
K_Jg_{\alpha,L}
=-i a_L(\Omega')C'_\alpha\rho_{J,L}
  +\epsilon_{\alpha,J,L},\qquad
\|\Omega'\epsilon_{J,L}\|_{\rm rms}\longrightarrow0.
\tag{35}
$$

For explicit bounds, the raw coordinate-Clifford defect is bounded with fixed total-radius conjugations, the raw change in $\Omega^2$ is bounded, and
$|\partial_t^ka_L(t)|\le C_kt^{-2-k}$.
The filter commutator has order three. Consequently the error in
$K_Ja_L(\Omega)C_\alpha-a_L(\Omega')C'_\alpha K_J$
has order two; total-radius escape supplies (35).

Let $v_L=a_L(\Omega')x'$. The radial Ward identity and its real-part calculation are

$$
\begin{aligned}
\{T'_\alpha,c_\alpha(v_L)\}
&=2\nu A_{v_L},\qquad
A_{v_L}=\tfrac12\{a_L(\Omega'),A_F+A_s\},\\
2\operatorname{Re}\langle c_\alpha(v_L)T'_\alpha\rho,A_F\rho\rangle
&=2\nu\operatorname{Re}\langle A_{v_L}\rho,A_F\rho\rangle\\
&\quad-\operatorname{Re}\langle[A_F,c_\alpha(v_L)]\rho,T'_\alpha\rho\rangle\\
&\quad-\operatorname{Re}\langle c_\alpha(v_L)\rho,[T'_\alpha,A_F]\rho\rangle .
\end{aligned}
\tag{36}
$$

The last two terms and the zero-order derivative of $a_L$ tend to zero by total-radius escape and bounded charge/free graphs. Replacing $q\rho\Gamma_\alpha$ by $T'_\alpha\rho$ now costs $\eta_{\varepsilon,\delta,\tau}(J)$ by (28), rather than a fixed-$J$ vanishing error. The bound $\sqrt{a_L(\Omega')}\le C/\Omega'$ and (31) control the stopped cross term. Therefore

$$
\boxed{
\limsup_L\left(
j_{g,K,A_F}
+\nu\|\sqrt{a_L(\Omega')}A_F\rho_{J,L}\|^2
\right)
\le C\varepsilon^2+\eta_{\varepsilon,\delta,\tau}(J).
}
\tag{37}
$$

The favorable sign is retained. These are form identities with outer cutoffs removed at fixed $L$ and fixed auxiliary parameters.

## Actual physical test and the strong residual

Use precisely the sum of the original old-free test and the augmented new-free test:

$$
\boxed{
\mathcal A_{J,L}
=b_{\rm ph}F^*W_L\bigl(A_z+K_J^*A_uK_J\bigr)W_LFb_{\rm ph},
\qquad b_{\rm ph}\Psi=\Psi .
}
\tag{38}
$$

Begin with bounded symmetric outer-cutoff versions. At fixed $L,J$ and small parameters, $W_L$ is bounded; physical energy filtering supplies the old free graph, and $f$ supplies the new internal graph. The weighted source pairings established above remove the cutoffs. In particular the full new equation is tested only with $A_u$, not with $A_F$.

The two exact forced equations are (4) and

$$
(T'_\alpha+\widehat U_{J,\alpha})\rho_{J,L}
=q\rho_{J,L}\Gamma_\alpha
 +\widehat E_{J,\alpha}f\xi_L
 +K_Je^W_{\alpha,L}-K_Jb_{\alpha,L}+K_Jg_{\alpha,L}.
\tag{39}
$$

Test the first with $A_z$ and the second with $A_u$, and add. The old source and kinetic terms transfer by (29)--(30). The refinement source costs $\eta_{\varepsilon,\delta,\tau}(J)$ using
$\|r_{\rm out}\widehat E_Jf\|$ and the bounded new-free test
$r_{\rm out}^{-1}A_u\rho_{J,L}$.
The original point source vanishes using $\Omega e^W_L\to0$. No estimate for $\Omega'\widehat E_Jf$ is asserted or required.

The canonical identity $i[T,A_z]=D_z$, its new-free counterpart, and stopped/free anticommutation give the complete normalized current relation

$$
\nu\|\nabla_F\rho_{J,L}\|^2
+j_{b,K,A_F}+j_{\widehat U,A_u}
=j_{g,K,A_F}
 +o_{\varepsilon,\delta,\tau,J}(1)
 +O\!\left(\eta_{\varepsilon,\delta,\tau}(J)\right).
\tag{40}
$$

The approximate canonical residual in (28) accounts for the displayed $J$ error in the new kinetic term. Combining (26), (34), and (37) proves

$$
\boxed{
\limsup_L\left(
\nu\|\nabla_F\rho_{J,L}\|^2
+\nu\|\sqrt{a_L(\Omega')}A_F\rho_{J,L}\|^2
\right)
\le C(\varepsilon+\delta+\tau)
   +\eta_{\varepsilon,\delta,\tau}(J).
}
\tag{41}
$$

The strong residual needed for further descent follows from the same exact equation, with no current identity added. Let
$\gamma'_{\alpha,J,L}=(T'_\alpha-q\Gamma_\alpha^R)\rho_{J,L}$.
In (39), the left $r_s$ norm of the refinement error is small by (14), the old point source tends to zero, and the inherited source is bounded by $C\varepsilon$ as in (34). Equation (35) and (11) give
$\limsup_L\|r_sK_Jg_L\|_{\rm rms}\le C\varepsilon$.
The complete new-connection source is controlled by (22). Thus

$$
\boxed{
\limsup_L\|r_s\gamma'_{J,L}\|_{\rm rms}
\le C(\varepsilon+\delta+\tau)
   +\eta_{\varepsilon,\delta,\tau}(J).
}
\tag{42}
$$

This weighted residual includes both the original identity row and every refined row.

## Limit order and proper rank

The order is essential. First fix $\varepsilon,\delta,\tau,J$ and remove the physical-test outer cutoffs at fixed $L$. Next take $L\to\infty$, so every $c_J$ times a vanishing point-source norm disappears. Then take $J\to\infty$ at fixed small parameters. Finally let $\varepsilon,\delta,\tau\downarrow0$.

Equivalently, choose $\varepsilon_n,\delta_n,\tau_n\to0$, then choose $J_n$ so that all the finitely many $\eta_{\varepsilon_n,\delta_n,\tau_n}(J_n)$ tend to zero, and finally choose $L_n$ large enough for all fixed-parameter limits. A common finite ambient history space works for all these scalar profiles. Equations (28), (41), and (42) produce

$$
\boxed{
\|\rho_n\|\longrightarrow1,\qquad
\nu\|\nabla_F\rho_n\|^2\longrightarrow0,\qquad
\|r_s(T'_\alpha-q\Gamma_\alpha^R)\rho_n\|_{\rm rms}
\longrightarrow0.
}
\tag{43}
$$

These are actual point-origin packets $K_{J_n}W_{L_n}F\Psi/\sqrt{X_{L_n}}$.
No internal-escape condition has been used on $\xi_L$.

It remains to ensure that a subsequent positive compact observation is proper. A canonical forest pattern containing a rank-$N$ stopped factor has no released relative center: it is the unsplit pattern, with all global center-of-mass coordinates already removed. On this pattern the identity row of $\widehat G_J$ has bounded total radius at each fixed $J$, so its normalized mass tends to zero by total-radius escape and smooth-filter quasilocality. A no-split row of the original $G$ is its fixed bounded core and has the same property. Every other row makes a true split and has only factors of rank less than $N$.

Include vanishing mass of these rank-$N$ rows in the finite diagonal conditions above. Then

$$
\|\mathbf1_{\{\text{some stopped factor has rank }N\}}\rho_n\|
\longrightarrow0.
\tag{44}
$$

All rows are retained; (44) is an asymptotic mass statement. Later complete refinements cannot increase a stopped rank, and their contractions preserve the negligible contribution in (44).

## Finite observation and exact threshold

The family (43) is exactly the admissible class of the preceding weighted-residual descent theorem. Its first consequence is

$$
\|(S'_\alpha-q\Gamma_\alpha^R)\rho_n\|\longrightarrow0,\qquad
\|(\sqrt{H'_s}-q)\rho_n\|\longrightarrow0.
\tag{45}
$$

The vanishing free charge is subtracted only at this stage. This is why an original compact observation below $q^2$ has not been mistaken for a point atom at $q^2$.

Apply the established finite alternative on the complete pattern sum. If a fixed compact internal Gram has positive mass, observe it. Otherwise all fixed internal balls have vanishing mass, and a further complete forest preserves (43), including its one-power incoming residual, while decreasing the asymptotic stopped rank complexity. At most finitely many such decreases are possible. Concentration at the fixed positive $q^2$ rules out all mass reaching the zero-dimensional stopped factor. Therefore some finite stage has a fixed pattern $\sigma$, a compact internal operator $J_\sigma$, and $\gamma>0$ such that, after a subsequence,

$$
\liminf_n\|(J_\sigma\otimes I_{\rm sp})\psi_{\sigma,n}\|^2\ge\gamma.
\tag{46}
$$

Every current in this descent uses the full complete family and its incoming source. The observer is inserted only after the current argument. By (44), the pattern in (46) has only proper stopped factors.

For clarity, the compact-to-point step keeps the full continuous spectrum. Set
$P=\mathbf1_{\{q^2\}}(H_{s,\sigma})$ and
$P_\eta=\mathbf1_{[q-\eta,q+\eta]}(\sqrt{H_{s,\sigma}})$.
Then

$$
\|J_\sigma(1-P)\psi_{\sigma,n}\|
\le
\|J_\sigma(P_\eta-P)\|\,\|\psi_{\sigma,n}\|
+\frac{\|J_\sigma\|}{\eta}
  \|(\sqrt{H_{s,\sigma}}-q)\psi_{\sigma,n}\|.
\tag{47}
$$

Compactness and strong convergence $P_\eta\to P$ make the first operator norm tend to zero as $\eta\downarrow0$. First take $n\to\infty$, then $\eta\downarrow0$. Equations (45)--(47) imply $P\ne0$, and quantitatively
$\liminf_n\|P\psi_{\sigma,n}\|^2\ge\gamma/\|J_\sigma\|^2$.
This excludes continuous and singular continuous contributions to the observed Gram without excluding them from the canonical Hilbert space or the source.

Finally the stopped Hamiltonian on this proper pattern is a tensor sum. Its exact point projection is

$$
\mathbf1_{\{q^2\}}\!\left(\sum_j h_{n_j}\right)
=\mathop{\bigoplus}^{\rm strong}_{\substack{
       \epsilon_j\in\sigma_{\rm pp}(h_{n_j})\cap[0,\infty)\\
       \sum_j\epsilon_j=q^2}}
\bigotimes_j\mathbf1_{\{\epsilon_j\}}(h_{n_j}).
\tag{48}
$$

A continuous factor contributes zero to every singleton sum-energy fiber by spectral Fubini; on the pure point factors the countable orthogonal sum gives (48). Rank-one leaves contribute the zero energy, and missing rank-one leaves are restored to the partition of $N$. Since $P\ne0$, one actual tuple in (48) exists. Its factors are proper by (44), and at least one energy is positive. This proves (2) with the exact set (1).

## Preserved physical source and remaining scope

The auxiliary energy filter is part of the physical test, not a change in the unfiltered forest equation. The complete unfiltered recursion is still

$$
\begin{aligned}
\widehat F&=\widehat G_JF,\qquad
\widehat B_\alpha
 =\widehat U_{J,\alpha}+\widehat G_JB_\alpha\widehat G_J^*,\\
\widehat e_\alpha
 &=\widehat E_{J,\alpha}\eta+\widehat G_Je_\alpha
   -\widehat G_JB_\alpha\widehat D_J\eta .
\end{aligned}
\tag{49}
$$

The original compatibility source
$M_I^{1/2}P(s-B_0\chi)+[T_I,M_I^{1/2}]P\chi$
retains the full $\chi$, and the angular orders
$P\kappa_{\rm ang}F_c^*$ and $F_c\kappa_{\rm ang}P$
are unchanged. Neither a child point projector nor the compact observer has been commuted through those kernels. The original inherited current is realized by the Hermitian physical test (38); no Hermiticity is assigned to $W_LB_\alpha W_L^{-1}$.

The new conclusion is the fixed-rank off-threshold half-moment theorem, or equivalently the exact-threshold consequence of any half-moment failure. It covers both the original internal-escape and compact-retention branches. It does not exclude positive point eigenstates at a proper threshold, prove absence of off-threshold eigenstates with finite half moment, or give a constant uniform in $N$. Those distinctions remain relevant to the original finite-mass accumulation question.

No external literature, forum source, numerical research calculation, or symbolic research calculation was used. Only this new note was written.

## Seventy-first-batch continuation

The seventy-first batch treats the finite-half-moment point branch: whole-eigenspace Ward compression, strict leakage, nonthreshold finite multiplicity and a necessary expected-radius scale. Exact child descent reaches finite-moment point leaves but retains zero-mass or fixed-rank near-zero degeneration. It does not settle increasing-rank exact point spectrum. See [finite-moment point state](stopped-finite-moment-point.md).
