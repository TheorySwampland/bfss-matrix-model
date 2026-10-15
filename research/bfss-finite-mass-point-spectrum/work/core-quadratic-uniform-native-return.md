# Uniform native return in the quadratic slice

The actual outer and internal quadratic-slice maps now have a common explicit parameter budget. The outer construction retains the complete differential source, actual minimal complementary inverse, parity form, finite pair, ordinary returned coefficient and physical spectral filter. The internal construction retains the full Gauss, Spin and coarea terms, the weighted pair distances, and the actual native range. Both maps preserve the original Gram interface, all inherited centers and every ordinary child form. No child is projected onto its kernel in this construction.

A deliberately conservative consequence is a genuine shrinking-threshold range
$$
a=h^\gamma,\qquad 0<\gamma<2^{-26},
$$
over the finite bulk descent to a fixed positive terminal radius. The leading energy factor is $1+o(1)$, the additive form error is $o(\mathfrak m)$, and the total Gram loss is $o(1)$. The exponent is not optimized. This does not reach $a=N^{-1/3}$, prove a low-domain counting bound, or decide the positive point-spectrum problem.

This is a new batch-65 derivation, pending independent review. The [shrinking-radius interface](core-quadratic-shrinking-radius.md) supplies the proved actual symbol and vacuum jets and the single-spectrum scalar row. The [parameter-transfer construction](core-quadratic-parameter-transfer.md) supplies exact postfilter support and parameter dilation, and [bulk-radius descent](core-bulk-radius-descent.md) supplies the descent organization. The late temporary native calculation from batch 64 is developed below rather than used as an established premise.

## Parameter and statement

Use the parent normalization throughout:
$$
h=(N^2-1)^{-1},\quad
s^2=(N^2-1)/N,\quad
\varepsilon=h/s,\quad \lambda=hs,\quad
\mathfrak m=hN^{-4/3}\asymp h^{5/3}.
\tag{1}
$$
Fix the initial annulus, safe Hilbert--Schmidt radius and positive terminal bulk radius. Constants below depend only on these fixed quantities and numerical buffers. They do not depend on the threshold, ranks or labels. Put
$$
K\le C a^{-2},\qquad
\Lambda=C_{\rm ann}a^{-16}\ge2,\qquad
P=\Lambda^{512},\qquad
\rho=\sqrt h/s^{3/2},\qquad
\delta_0=\sqrt h/s.
\tag{2}
$$
Increasing $C_{\rm ann}$ absorbs the fixed finite sums in the subsequent bounds.

For an actual outer chart vector $\psi$, let $u=\mathcal U\psi$ use the exact coarea and graph unitary, $J$ be the normalized actual modified vacuum, $\eta=J^*u$, and
$\mathcal Q=\|Du\|^2$, $\mathcal M=\|u\|^2$.
There is an ordinary physical coefficient
$$
\xi=\chi f(S/\sigma)\eta,\qquad
\sigma=\sqrt h/8,
\tag{3}
$$
where $S$ is the complete ordinary canonical slow charge, $0\le f\le1$ is a fixed smooth function equal to one on $[-1/2,1/2]$ and supported in $[-1,1]$, and $\chi$ is an actual invariant buffered cutoff equal to one on the original slow support. It obeys
$$
\|S\xi\|
 \le (1+CP^{32}/s)\sqrt{\mathcal Q}
       +CP^{32}\rho\sqrt{\mathcal M},
\qquad
0\le\mathcal M-\|\xi\|^2
 \le CP^{64}\bigl(h^{-1}\mathcal Q+s^{-1}\mathcal M\bigr).
\tag{4}
$$
The exact restored bulk support of the preceding parameter-transfer construction can be included in $\chi$. Its cost is already covered by (4). A sufficient outer condition is
$$
N\ge C\Lambda^{64},\qquad
CP^{32}/\sqrt s\ll1,
\qquad
\kappa\le c a^{128}.
\tag{5}
$$
The last condition is the actual buffered commutator collar of the quantitative selected frame. The accepted force observation supplies it on the power range stated below.

For the internal rank-$k$ factor, $k\le K$, take a component gap $\tau$ and define
$$
g=\sqrt{\lambda\tau},\quad
\eta_{\rm int}=\sqrt{\varepsilon/\tau^3},\quad
\beta=h/\tau,\quad \beta_2=h/\tau^2,\quad
t_{\rm int}=\sqrt\varepsilon/\tau^{5/2},\quad
\sigma_{\rm int}=\beta_2^2/g.
\tag{6}
$$
The actual internal native contraction $f_{\rm int}=J_0^*\psi$, after its specified scalar localization, has
$$
\|S_{\rm int}f_{\rm int}\|
 \le\bigl[1+CK^{90}(t_{\rm int}+\eta_{\rm int}^2)\bigr]\|D\psi\|
       +CK^{90}\beta\|\psi\|.
\tag{7}
$$
All terminal-child forms, their centers and the unchanged spectators occur in $S_{\rm int}$, with their original parameters. The paid localization and its complete Gram estimate are given below.

## Actual outer coefficient envelope

The actual outer geometry has $k\le\Lambda$, $m_f=2k(N-k)\le C\Lambda N$, and
$$
\|(LV)^{-1}\|\le\Lambda,\quad
\|H\|\le\Lambda,\quad H=L^*(LV)^{-*}.
$$
The phase-space symbol $T_f$, its inverse, its first two structured jets, and the inverse one-particle reference overlap are bounded by $\Lambda$. A structured jet retains each rectangular Lie/Jordan insertion explicitly; its mass is the sum or absolutely convergent integral of the remaining operator-norm products. Three differentiations of the actual inverse and normal projector give the raw third-jet bound $\Lambda^2$. No almost-commuting comparison is differentiated.

Choose the enlarged physical normal radius
$$
R_f=C_f\Lambda^4s^{-3/2}.
\tag{8}
$$
The input force width $Cs^{-3/2}a^{-8}$ lies strictly inside this radius. Under (5), the tube and its fixed enlargement remain inside the actual slice and the buffered slow collar.

The exact identities used for the normal expansion are
$$
\begin{gathered}
\mathcal A_y=\mathcal A_0+R_zZ,\qquad \mathcal A_0=LV,\qquad
T_z=-C_fHZ^*C_s^*,\\
B^*=(I+R_z^*\mathcal A_0^{-*}Z^*)^{-1},\qquad
A=(I+ZH^*HZ^*)^{1/2}B^*.
\end{gathered}
\tag{9}
$$
Here $R_z,Z$ are linear and bounded by $C|z|$. The inverse series and graph square-root series converge absolutely when their arguments have norm at most $1/4$. In particular,
$$
A-I=M_2+M_{\ge4},\qquad
M_2=\tfrac12ZH^*HZ^*-R_z^*\mathcal A_0^{-*}Z^*,
\tag{10}
$$
with
$$
\|M_{\ge4}\|\le C\Lambda^8|z|^4,\quad
\|\nabla_\beta^FM_{\ge4}\|\le C\Lambda^{12}|z|^4|\beta|,
\quad \operatorname{rank}M_{\ge4}\le Cm_f.
\tag{11}
$$
The same series give a common norm envelope $C\Lambda^{16}$ for all required quadratic differential, slow quadratic, fast cubic, shear and quantum coefficient words. The identity
$$
\mathcal A_y^{-1}-\mathcal A_0^{-1}
=-\mathcal A_0^{-1}R_zZ\mathcal A_y^{-1}
$$
keeps the exact normal order. The graph-rotation derivative has integrated mass at most
$(1-\|T_z\|^2)^{-1}\le2$, so it introduces no nonpolynomial factor.

The full contracted Gauss/density and graph-Spin multiplier is bounded by
$C\Lambda^{16}N$. Indeed the rectangular cubic Clifford inequality costs
$CkN$ times its three coefficient norms. The complete uncontracted connection has summed squared norm at most $C\Lambda^{16}N^3$: the structure-tensor sum is $m_fN$, and converting a quadratic Spin generator from Hilbert--Schmidt to trace norm costs at most $Cm_f$. Logarithmic differentiation of the exact density
$$
j=|\det_{\mathbb R}\mathcal A_y|/\sqrt{\det_{\mathbb R}(LL^*)}
$$
gives a covector of norm at most $C\Lambda^8N$. These counts include the full slow and fast Gauss generators and all symmetric ordering terms.

## Outer kinetic and native gap

The actual intrinsic Jacobian has operator norm at most $C\Lambda^2$. Compact physical kinetic control, followed by the exact density and Spin transformation, gives
$$
K_{\rm all}(u)\le C\Lambda^{32}(\mathcal Q+\mathcal M),\qquad
K_I(u)\le C\Lambda^{32}(\mathcal Q+s^{-1}\mathcal M).
\tag{12}
$$
Here $I$ consists of the peeled and relative-center directions. For the second inequality, retain the sixteen positive covariant bulk squares on the actual fast bundle. Its curvature is the antisymmetrized product of
$-(LL^*)^{-1/2}(d_aL)E_b$. The scalar trace commutator vanishes by symmetry, and its remaining form is at most
$C\Lambda^4hNR_f\|hD_zu\|\|u\|$. Normal kinetic absorption costs at most $C\Lambda^{12}hs^{-3}\mathcal M$.

Choose the connection Young parameter $s^{-1}$. Its cost is
$C\Lambda^{16}h^2N^3s=O(\Lambda^{16}/s)$. The other negative terms are bounded by
$$
\lambda m_f\le C\Lambda/s,\quad
\lambda k^{3/2}\le C\Lambda^{3/2}\lambda,\quad
\lambda N^{3/2}R_f\le C\Lambda^4s^{-3/2},\quad
s^2\kappa R_f^2\le C\Lambda^8/s.
$$
Even the coarse distortion $C\Lambda^8R_f$ is smaller than $cs^{-1}$ under $N\ge C\Lambda^{64}$. This proves (12) without an independent singlet assumption on a fast-valued vector.

For $w=(1-P_J)u$, $P_J=JJ^*$, use
$pw=(1-P_J)pu-ih(\partial P_J)u$.
The actual vacuum estimate gives
$h^2\sum_a\|\partial_aP_J\|^2\le C\Lambda^{54}h^2N^2\le C\Lambda^{54}h$.
Consequently
$$
K_{\rm all}(w)\le C\Lambda^{60}(\mathcal Q+\mathcal M),\qquad
K_I(w)\le C\Lambda^{60}(\mathcal Q+s^{-1}\mathcal M).
\tag{13}
$$

Write $D=E'+S_0+\mathcal R$, keeping the complete symmetric linear shear inside $S_0$. The explicit remainder and its rank give
$$
\begin{aligned}
\|\mathcal Ru\|^2
&\le C\Lambda^{32}\left[
m_fR_f^4K_{\rm all}(u)
+(s^2R_f^4+h^2k^2N^2)\mathcal M\right]\\
&\le C\Lambda^{82}h(\mathcal Q+\mathcal M).
\end{aligned}
\tag{14}
$$
The exponent $32$ in the first line pays the square of the primitive envelope; it is not a norm bound used as a squared bound.

The actual frozen oscillator obeys
$$
E'^2\ge c\Lambda^{-2}\lambda(1-P_{\rm full}),\quad
\|\mathcal N_f^{1/2}u\|\le C\Lambda\lambda^{-1/2}\|E'u\|,
\quad
h\|\partial_zu\|\le C\Lambda\|E'u\|
+C\Lambda^2\sqrt{\lambda m_f}\|u\|.
\tag{15}
$$
Each mixed $E',S_0$ bilinear has one Lie/Jordan derivative column. Its squared Hilbert--Schmidt coefficient sum is at most $C\Lambda^{16}N$, so
$$
|2\operatorname{Re}\langle E'u,S_0u\rangle|
\le C\Lambda^{16}\left[
h\sqrt{N/\lambda}\|E'u\|^2
+\sqrt h\,\|E'u\|\|u\|\right].
\tag{16}
$$
On the cut vacuum complement the norm is at most
$C\Lambda\lambda^{-1/2}\|E'u\|$, up to the explicit Gaussian tail. Equations (14)–(16) therefore prove
$$
\|Du\|^2\ge c(\|E'u\|^2+\|S_0u\|^2)
\ge c\Lambda^{-2}\lambda\|u\|^2
\tag{17}
$$
when $C\Lambda^{48}s^{-1/2}$ is sufficiently small.

The complete vacuum row is still differential. Its quadratic metric coefficient has Hilbert--Schmidt norm at most
$C\Lambda^2\sqrt{m_f}R_f^2\le C\Lambda^{11}\sqrt h$.
The higher metric is smaller. Integrating a normal derivative onto $J$ produces the actual vacuum derivative and quantum columns, bounded by $C\Lambda^{64}\sqrt h$. Thus
$$
\|J^*Du\|\le C\Lambda^{64}\sqrt h
\bigl(K_{\rm all}(u)^{1/2}+\|u\|\bigr)
\le C\Lambda^{82}s^{-1/2}\|Du\|
\tag{18}
$$
on the complementary core. Subtracting this row proves, on the original minimal domain $\mathcal V$,
$$
C=Q D|_{\mathcal V},\quad K_C=C^\dagger,\quad
\|Cw\|\ge c\Lambda^{-1}\sqrt\lambda\|w\|,\quad
\|K_C\|\le C\Lambda/\sqrt\lambda,\quad
\|DK_C\|\le C,\quad
CK_C=\Pi_C,\quad K_CC=I.
\tag{19}
$$
The range projection $\Pi_C$ remains present. Core regularization requires only finite constants at each fixed $N$, not a uniform rate.

Expand the actual even and odd parts around $S_0,E'$, using (14), (16), (18). The resulting parity form is
$$
C^*C=H_d^{1/2}(I+W)H_d^{1/2},\qquad
\|W\|\le C\Lambda^{128}s^{-1/2},\qquad
\Gamma W\Gamma=-W.
\tag{20}
$$
The projection correction is covered by the complete row (18); its fast-odd vacuum part has a positive normal degree and is smaller. This is the actual minimal square, with full Gauss terms retained.

## Complete outer source

The uncut phased vacuum has position covariance factor
$\|\Sigma\|\le C\Lambda^2$, structured first jet at most $C\Lambda^{14}$, and
$$
\sum_j\|\Sigma_j\|_{\rm HS}^2\le C\Lambda^{28}Nm_f,\qquad
\sum_j\|\nabla_j^F\mathcal H\|^2\le C\Lambda^{54}N^2
\tag{21}
$$
on each fixed occupation bank used below. The latter includes scalar phase, Gaussian pair, Slater pair and complete shear. A fixed-number quadratic operator is estimated by its operator and pair Hilbert--Schmidt norms, not by the dimension of its Fock sector.

Factor (10) into finitely many terms
$X_1(z)^*UX_2(z)$, $X_i(z)e_a=T_{i,a}z$.
The fixed rectangular insertions have both Casimir orientations bounded by $CN$, and
$\|\sum_a\theta_a\otimes T_{i,a}\|\le C\sqrt N$.
The middle matrix and its first structured jet have norm at most $C\Lambda^2$.

For the actual ambient Hermite bank $M_2=\sum_\nu M_\nu H_\nu$, Wick contraction gives
$$
\begin{gathered}
C_0^2:=\sum_\nu\|M_\nu\|_{\rm HS}^2
 \le C\varepsilon^2\Lambda^{14}N^3,\\
C_1^2:=\sum_{j,\nu}\|\partial_jM_\nu\|_{\rm HS}^2
 \le C\varepsilon^2\Lambda^{38}N^4,\qquad
D_0^2:=\sum_\nu\left|\sum_j(\partial_jM_\nu)e_j\right|^2
 \le C\varepsilon^2\Lambda^{38}N^5.
\end{gathered}
\tag{22}
$$
For example $C_0^2\le C\Lambda^4N\mathbb E|z|^4 \le C\varepsilon^2\Lambda^{12}Nm_f^2$.
Differentiating either outer covariance contributes
$\mathbb E[|z|^2\sum_j|\delta z_j|^2] \le C\varepsilon^2\Lambda^{32}Nm_f^2$;
the insertion Casimir supplies the extra $C\Lambda^4N$.
The middle derivative and divergence are smaller. This proves (22) without summing unrelated coordinate bounds.

The bulk directional Wick bound is
$C\varepsilon^2\Lambda^{14}N|p_B|^2$;
the sum of peeled and center input columns is at most
$C\varepsilon^2\Lambda^{16}N^2$, including their $O(k^2)$ count.
A real coefficient extension across a slow margin $c\Lambda^{-8}$ has
$|\nabla\chi|\le C\Lambda^8$; its added $C_1,D_0$ costs fit (22).

The exact output-side Clifford integration by parts now bounds the bulk principal source by
$C\Lambda^{38}N^{-7/2}(K_B+\|f\|^2)$.
The peeled/center source is bounded by
$C\varepsilon^2\Lambda^{16}N^2K_I$.
For an ordinary physical coefficient,
$$
K_{\rm all}(f)\le C(\|Sf\|^2+\|f\|^2),\qquad
K_I(f)\le C(\|Sf\|^2+\lambda k^{3/2}\|f\|^2).
\tag{23}
$$
The unprojected moving-vacuum and moving-bank terms cost at most
$h^2C_0^2\,C\Lambda^{54}N^2\le C\Lambda^{68}N^{-4}$.
Symmetric ordering adds $hD_0$. Equation (11) bounds the higher metric: its principal squared row is at most
$C\varepsilon^4\Lambda^{37}N^5$, its moving squared source at most
$Ch^2\varepsilon^4\Lambda^{91}N^7$, and its ordering at most
$Ch^2\varepsilon^4\Lambda^{44}N^8$.
Thus the complete metric source has squared bound
$C\Lambda^{92}(N^{-3}\|Sf\|^2+N^{-7/2}\|f\|^2)$.

For the actual complementary row, the fixed-bank transfer commutator costs
$hC_1\le C\Lambda^{19}N^{-5/2}$.
The moving bank adds $hC_0\,C\Lambda^{27}N\le C\Lambda^{34}N^{-2}$.
Use (13), not a positivity assertion on a free fast vector. The resulting complete metric row has squared bound
$C\Lambda^{160}(N^{-3}\mathcal Q+N^{-7/2}\mathcal M)$.

The nonmetric source is also explicit. A normalized position or momentum factor costs at most $\Lambda^2$. The quadratic fast-kinetic, cubic potential and odd quantum source norms are bounded by
$$
C\Lambda^{22}h\sqrt\varepsilon\,m_f^{3/2}
+C\Lambda^{18}hN\sqrt{\varepsilon m_f}
\le C\Lambda^{24}N^{-7/4}.
$$
Here $s\varepsilon^{3/2}=h\sqrt\varepsilon$.
Even higher curvature, connection and shear cost at most
$$
C\Lambda^{24}s\varepsilon^2m_f^2+
C\Lambda^{20}hN\varepsilon m_f+
C\Lambda^{20}h\varepsilon m_f^2
\le C\Lambda^{26}N^{-5/2}.
$$
Their actual adjoint rows follow by moving fast derivatives onto the explicit coefficient and vacuum. The graph identity removes every slow derivative from the odd part. Consequently, with $B=QDJ=B_0+b$ and $J^*D|_{\mathcal V}=B_0^*+r$,
$$
\|bf\|\le C\Lambda^{80}(N^{-3/2}\|Sf\|+\rho\|f\|),\qquad
\|rw\|\le C\Lambda^{80}(N^{-3/2}\sqrt{\mathcal Q}+\rho\sqrt{\mathcal M}).
\tag{24}
$$
This is a complete native source/actual-row interface, not an unrestricted bound on $rK_CB_0$.

## Diagonal curvature and finite pair

The complete leading diagonal coefficient has the five actual imaginary-trace components and the explicit graph-curvature insertion of the accepted projected-connection ledger. Its parameter bound must be taken after those cancellations.

For a real color expression, move a base generator through products and inverses using
$[F^{-1},X]=-F^{-1}[F,X]F^{-1}$.
An entry-to-entry commutator uses two such insertions. The entrywise color-adjoint defect of a product is
$$
((FG)^\sharp-F^\sharp G^\sharp)_{\alpha\beta}
=\sum_\nu[G_{\nu\beta}^*,F_{\alpha\nu}^*].
$$
For an inverse, use
$G^\sharp-G=G(F^\sharp G^\sharp-I)+G(F-F^\sharp)G^\sharp$;
no inverse of $F^\sharp$ occurs. Positive-root and sign operations use their absolutely convergent paired real-resolvent integrals. These identities express each sharp defect in two-insertion words times the original color commutator norm. Only the fixed auxiliary dimension is summed.

The actual Gaussian chain extends to order three with masses
$$
A_3:\Lambda^{11},\quad (A^{-1})_3:\Lambda^{13},\quad
K_3:\Lambda^{12},\quad |K|_3:\Lambda^{28},\quad
C_3:\Lambda^{30},\quad R_3:\Lambda^{46},\quad I_3:\Lambda^{50}.
\tag{25}
$$
They follow from the Sylvester inverse
$\mathcal L_P^{-1}X=\int_0^\infty e^{-tP}Xe^{-tP}\,dt$
and the actual third raw jet. The normalized first-creation coefficient and its first two derivatives have masses
$\Lambda^{26},\Lambda^{40},\Lambda^{54}$.
The occupied sign has third-jet mass $\Lambda^{12}$; the actual Slater reference Berry trace and its first two derivatives have masses
$\Lambda^5,\Lambda^{10},\Lambda^{15}$.

Cyclically place the sole directional test insertion first in each trace. The remaining coefficient has two-insertion mass at most $C\Lambda^{64}$; the preceding sharp-defect recursion is bounded conservatively by $C\Lambda^{128}$. The graph term has an explicit internal commutator and is smaller. Thus
$$
|c_v|\le C\Lambda^{128}\sqrt N
(\sqrt\ell\,\kappa_A+\sqrt k\,\kappa_B).
\tag{26}
$$
Ordinary child potential positivity gives
$s^2\|\kappa_Af\|^2\le C(q_A+\lambda k^{3/2}\|f\|^2)$ and its bulk analogue. Therefore
$$
\|h\theta(c_v)f\|
\le C\Lambda^{132}(N^{-3/2}\|Sf\|+N^{-2}\|f\|).
$$
Combining this with (24) before orthogonal compression proves the complete diagonal estimate
$$
\|(A_0-S)f\|\le CP(N^{-3/2}\|Sf\|+\rho\|f\|).
\tag{27}
$$

The complete centered leading source retains all slow fermion indices and obeys
$$
\|B_0\|\le C\Lambda^{27}\sqrt h,\qquad
\|\mathcal P f\|\le CP h(\sqrt N\|Sf\|+\|f\|),\qquad
\mathcal P=A^\sharp B_0+B_0A_0.
\tag{28}
$$
Its positive insertion Gram carries weights $\ell,k,N$.
The weighted physical kinetic/potential bound is at most
$C\Lambda^2(N\|Sf\|^2+\|f\|^2)$.
The finite identity residual consists of
$h^2\Delta J,h^2V\partial J,h^2(\partial V)J,h^2V^2J$,
bounded by $C\Lambda^{54}h$.
Passing to the complete even operator adds the actual metric row on $B_0pf$, its differentiated column, ordering, higher terms and $B_0(A_0-A_{00})$.
Their respective coefficient powers fit $\Lambda^{34},\Lambda^{61},\Lambda^{61},\Lambda^{80},\Lambda^{107}$, with no larger $N$-power than the right side of (28). This proves the displayed form-dual identity as an actual $L^2$ source bound.

Let $Y_0=E'^\dagger B_0$. Its uncut part is exactly one boson and one fermion. The balanced pair-inverse heat words have mass at most $C\Lambda$:
$$
\int_0^\infty
\|\sqrt{\Omega_1}e^{-t\Omega_1}\|
\|e^{-t\Omega_2}\|\,dt\le C\Lambda,\qquad
\Omega_i\ge\Lambda^{-2}I.
$$
Consequently its one-insertion coefficient has mass $\Lambda^{28}$, its first structured jet has mass $\Lambda^{60}$, and
$$
\|Y_0\|^2\le C\Lambda^{56}/s,\quad
\sum_a\|\nabla_a^FY_0\|^2\le C\Lambda^{120}N^2/s,\quad
\|(FY_0-B_0)f\|\le CP h\|f\|.
\tag{29}
$$
No frequency eigenvectors are differentiated.

The complete even action and pair metric satisfy
$$
\begin{aligned}
\|AY_0f\|&\le C\Lambda^{200}
(s^{-1/2}\|Sf\|+\sqrt{h/s}\|f\|),\\
\|Y_0^*\mathscr M_2Y_0f\|&\le C\Lambda^{100}h(\|Sf\|+\|f\|),\\
\|[Y_0^*G_0Y_0-L_{\rm tr}A_{00}]f\|
&\le C\Lambda^{200}\bigl((hN/s)\|Sf\|+h\|f\|\bigr),
\quad L_{\rm tr}=Y_0^*Y_0.
\end{aligned}
\tag{30}
$$
Here is the complete coefficient budget. For $AY_0$, the ordered two-insertion contraction is at most
$\Lambda^{60}(Nm_f+m_f^2)\le C\Lambda^{64}N^2$,
with prefactor $h\sqrt\varepsilon$. The leading $hV$ multiplier has fixed-number norm $Ch\Lambda^6N$. Metric, moving and ordering terms have powers at most $\Lambda^{80}$, all at the displayed scales.

For the pair metric, the full Gaussian mean has
$\|\overline M_2\|_{\rm HS}\le C\varepsilon\Lambda^7N$.
The exact one-boson fourth-moment identity and both Casimir orientations give the connected complete row $C\varepsilon\Lambda^6N$, with the entire one-fermion space retained. Multiplying by $\|Y_0\|^2$ gives a principal row at most $C\Lambda^{63}h$.
The moving pair costs
$Ch(\Lambda^{28}/\sqrt s)(\varepsilon\Lambda^7N^{3/2}) (\Lambda^{60}N/\sqrt s)\le C\Lambda^{95}h$;
the symmetric ordering costs at most $C\Lambda^{90}h$.
This proves the second line of (30) for unrelated spinor-valued derivatives.

For the local Clifford part, the exact graded identity is
$$
Y_0^*\theta_\nu Y_0-L_{\rm tr}\theta_\nu
=-\varepsilon\sum_\mu\theta_\mu g_{\mu\nu},\qquad
g_{\mu\nu}=\lambda\langle n_\mu,(E'^\dagger)^2n_\nu\rangle.
\tag{31}
$$
The coefficient mass and first jet are bounded by $\Lambda^{56},\Lambda^{128}$.
The full variable kinetic square is at most
$$
C\Lambda^{368}
\bigl(N\mathcal K_{\rm an}[f]+h^2N^5\|f\|^2\bigr),\qquad
\mathcal K_{\rm an}\le C\Lambda^2(N\|Sf\|^2+\|f\|^2).
$$
The powers pay respectively the principal square, the ordered derivative product $\Lambda^{184}$ and its Young square, and the divergence square $\Lambda^{256}$.
After the prefactor $\varepsilon$, the norm has power $\Lambda^{185}$.
The remaining at-most-three-insertion terms cost
$C\Lambda^{128}(h^2/s)N^{3/2}m_f\le C\Lambda^{129}h$.
This proves the third line of (30), retaining the common phase in $L_{\rm tr}A_{00}$ and in its explicit residual contractions.

The actual cut finite banks have tails bounded by a polynomial times
$$
\exp(Cm_f-cR_f^2/(\varepsilon\Lambda^4))
\le \exp(C\Lambda N-cC_f^2\Lambda^4N).
\tag{32}
$$
The identity $s^{-3}/\varepsilon=N$ is exact. A fixed sufficiently large $C_f$ controls all finite Gram normalizations and derivatives above. The cut equivariant pair maps the buffered physical core into the original minimal complementary domain.

## Native return and smooth filter

All primitive interfaces (19), (20), (24), (27)–(30) are bounded by the common $P$ in (2), with the stated $N,h,s$ powers. The following algebra records how that common parameter is used.

Define
$$
T_0=A_0-B_0^*K_CB_0.
$$
On the genuine actual decomposition, the exact identity is
$$
T_0\eta=(J^*-B_0^*K_CQ)Du+B_0^*K_Cb\eta-rw,
\qquad
\|J^*-B_0^*K_CQ\|=\sqrt{1+\|B_0^*K_C\|^2}.
\tag{33}
$$
It uses $K_CCw=w$, not $CK_C=I$. In particular the leading factor tends to one.

The parity formula gives
$$
(H^{-1})_{\rm odd}
=-H_d^{-1/2}W(I-W^2)^{-1}H_d^{-1/2}.
$$
Use (28) in
$B_0^*K_CB_0=B_0^*H^{-1}F^\sharp B_0+ B_0^*H^{-1}\mathcal P-B_0^*H^{-1}B_0A_0$.
The first term is bounded by $CP^4\delta_0$, the second by
$CP^4(\sqrt h\,\|Sf\|+\delta_0\|f\|)$, and the last positive metric has norm at most $CP^4/s$.
Thus
$$
\|(T_0-S)f\|\le CP^8(s^{-1}\|Sf\|+\delta_0\|f\|),
\tag{34}
$$
and (33), absorption and (24) give
$$
\|S\eta\|\le(1+CP^{16}/s)\sqrt{\mathcal Q}
 +CP^{16}\delta_0\sqrt{\mathcal M},\qquad
\|T_0\eta\|\le(1+CP^{16}/s)\sqrt{\mathcal Q}
 +CP^{16}\rho\sqrt{\mathcal M}.
\tag{35}
$$
Graph membership follows first from compact-core contraction and (12), (21), then from actual charge closure. Its old numerical floor is not used in these absorptions.

Take the smooth $F_\sigma=f(S/\sigma)$ from (3), and $\Omega=\chi F_\sigma$.
Every argument needs only $F_\sigma S=SF_\sigma$, $\|F_\sigma\|\le1$,
$\|SF_\sigma\|\le\sigma$, and that $1-F_\sigma$ vanishes on $|S|\le\sigma/2$.
It does not require an idempotent sharp projection.

Set $B_1=B_0-CY_0$. The exact triangular comparison is
$$
\Omega^*[T_0-(A_0+Y_0^*AY_0)]\Omega
=-(B_1\Omega)^*K_C(B_1\Omega)
 +(Y_0\Omega)^*(1-\Pi_C)B_0\Omega.
\tag{36}
$$
The finite pair gives $\|B_1\Omega\|\le CP^2\sqrt{h/s}$, so the first term is at most $CP^5\rho$.
The second is an actual interior range error. A slow margin $c\Lambda^{-8}$ contains the normal tube. The principal symbol has norm at most $C\Lambda^4$, the native gap is at least $c\Lambda^{-1}\sqrt\lambda$, and a contraction layer has width $C\Lambda^5h/\sqrt\lambda$. There are at least $cs/\Lambda$ layers. The original minimal-domain argument therefore gives shifted-cokernel and reciprocity errors bounded by a polynomial times $\exp(-cs/\Lambda)$, uniformly for shifts below half the actual gap. The window $\sigma=\sqrt h/8$ lies there under (5).

Using (27), (30), (36) yields
$$
\|\Omega^*[T_0-(I+L_{\rm tr})S]\Omega\|\le CP^{16}\rho,
\qquad \|L_{\rm tr}\|\le CP^2/s.
\tag{37}
$$
For $r_\eta=\eta-\Omega\eta=\chi(1-F_\sigma)\eta$, (35) bounds its norm by
$C\sigma^{-1}(\sqrt{\mathcal Q}+P^{16}\delta_0\sqrt{\mathcal M})$.
Equation (34) bounds $(T_0-S)\Omega$; moving its adjoint uses only actual native reciprocity on the buffered $B_0\Omega$. The other high-frequency factor is the bounded column $B_0r_\eta$, never a differentiated remainder. Its additional leading factor is at most $CP^{24}/s$, and its additive term is at most $CP^{32}\rho$.
The positive $L_{\rm tr}$ term in (37) is absorbed in its original order.
The commutator $[S,\chi]$ costs $Ch\Lambda^8\le CP^{32}\rho$.
This proves the first inequality in (4).

For the Gram bound, the actual native identity and (24), (35) give
$\|Qu\|^2\le CP^{32}(\mathcal Q/\lambda+s^{-1}\mathcal M)$.
Since $F_\sigma=1$ on the smaller window,
$$
\|\eta\|^2-\|\chi F_\sigma\eta\|^2
\le C\|\mathbf1_{\{|S|\ge\sigma/2\}}\eta\|^2
\le CP^{64}(\mathcal Q/h+s^{-2}\mathcal M).
\tag{38}
$$
For the first inequality, use $0\le\chi,F_\sigma\le1$, $\chi\eta=\eta$, and bound both the smooth spectral defect and the cutoff defect by that same high spectral tail. This proves the second inequality in (4). It is a positive defect of the original input map.

## Internal coordinate and physical source

The new single-spectrum row acts on the actual rank-$k$ tuple. On
$\delta_A\le cK^{-18}\tau^2$, it has actual component gaps $\tau$,
leaf column radius $M\tau$, $M=C_0K^3$, and total retained curvature at most $2\delta_A$.
Its exact scalar square sum has cost $CKh^2/\tau^2$.
The actual whole-path selected frame has
$$
\alpha=cK^{-23/7},\quad \gamma_{\rm osc}=CM/\alpha\le CK^{44/7},
\quad d_{\rm int}\le CK^2,\quad
\text{selected IMS}\le CK^{19}h^2/\tau^2.
\tag{39}
$$
The letter $d_{\rm int}$ counts coefficient directions, not Fock states.

The spectral discarded tuple $e$, which has $e_n=0$, is distinct from the actual Coulomb normal $z$, which has $V_b^*z=0$.
The weighted tubular implicit-function argument uses
$$
\|V_b(V_b^*V_b)^{-1/2}\|=1,\qquad
\|(V_b^*V_b)^{-1}V_b^*\|\le C/\tau.
$$
Its second fundamental form is bounded by $C/\tau$: each orbit derivative contains a commutator $[\xi,\dot b]$, and
$|\xi|\le C|\dot b_{\rm orbit}|/\tau$.
The contraction on a ball $c\tau$ therefore gives
$$
|z|\le C|e|,\qquad |b'-b|\le C|e|^2/\tau.
\tag{40}
$$
Since $|e|\le C\delta_A/\tau$, the buffered gaps and $M\tau$ radii survive.
The exact diagonal commutator identity at the new base gives
$\Delta_{\rm leaf}'\le\delta_A+C|z|^2\le\delta_A+C\delta_A^2/\tau^2$.
It avoids multiplying a base drift by the full center radius.

In the orbit variable $w=(V_b^*V_b)^{1/2}\xi$, the exact coordinate differential is
$$
dx=db+E_b\,dy+(dE_b[db])y+
V_b(V_b^*V_b)^{-1/2}w+
[(V_b^*V_b)^{-1/2}w,z].
\tag{41}
$$
Thus $J_w=I+F_b(y)$, with
$\|F_b\|\le CM|z|/\tau$.
On $|z|\le c\tau/M$, its inverse is uniformly bounded.
The balanced pseudoinverse and normal Kato derivative give
$\|dE_b\|\le CM/\tau$, $\|d^2E_b\|\le CM^2/\tau^2$.
Pure normal derivatives of the inverse and graph square roots through order four cost at most $C_j(M/\tau)^j$.

Keep the whole block-matrix base; no residual within-leaf orbit is inverted.
A Hilbert--Schmidt unit off-block generator has full fermionic Gauss lift bounded by $Cd_{\rm int}$.
After the exact density and Spin transformation, the physical kinetic form is the squared norm of
$$
J_w^{-T}\bigl(p_{\rm horizontal}+h\mathcal A_{\rm horizontal},
             \ h(V_b^*V_b)^{-1/2}\mathcal G_{\rm ferm}\bigr).
\tag{42}
$$
The density derivative, Spin derivative and eliminated fermion Gauss row have respective per-coordinate or aggregate bounds
$Cd_{\rm int}M/\tau$, $Cd_{\rm int}M/\tau$,
$Cd_{\rm int}^{3/2}/\tau$.
Therefore the aggregate horizontal connection is at most $CK^6/\tau$,
and the complete contracted quantum multiplier is at most $CK^7h/\tau$.
The density connection is used at the form level; differentiating it again as an operator potential is unnecessary.

The full internal Yukawa floor on the safe ball is at worst $-CK^2\lambda$.
The actual wedge/divergence identity with $V_b^*z=0$, the component gap and
$\Delta_{\rm leaf}\ll\tau^2$ bounds the full quartic potential below by $c\tau^2|z|^2$.
Its cubic part is absorbed against the wedge square and $C|z|^4$.
Consequently
$$
\|pu\|+s\tau\|zu\|
 \le C(\|Du\|+K\sqrt\lambda\|u\|)
\tag{43}
$$
when $K^{10}\beta^2/\lambda$ is small.
All unchanged bulk and center forms remain nonnegative spectators.

## Internal parity and native inverse

Let $F,A$ be the actual fast-odd and fast-even charges after graph rotation.
The graph identity removes every slow derivative from $F$.
Physical supersymmetry on $u,\Gamma u$ gives
$$
2\operatorname{Re}\langle Fu,Au\rangle
=\tfrac12(q_D[u]-q_D[\Gamma u]).
$$
The scalar kinetic principal part and quartic potential cancel.
Equation (42) bounds the kinetic difference by
$CK^6\beta\|u\|\|pu\|+CK^{12}\beta^2\|u\|^2$.
The graph-rotated odd Yukawa coefficient is at most $CK^5\lambda|z|/\tau$.
Using (43),
$$
|2\operatorname{Re}\langle Fu,Au\rangle|
\le CK^6\beta_2\|u\|\|Du\|
 +CK^7\beta_2\sqrt\lambda\|u\|^2
 +CK^{12}\beta^2\|u\|^2.
\tag{44}
$$

Choose the physical normal tube
$$
R_{\rm int}=cK^{-22}\tau^{7/4},
\qquad \operatorname{supp}J_0\subset\{|z|<R_{\rm int}/4\}.
\tag{45}
$$
For the actual modified frozen charge $E$, the unequal-distance ellipticity bound is
$$
\|p_zu\|+s\tau\|zu\|
\le C\alpha^{-1}
\bigl(\|Eu\|+\sqrt{d_{\rm int}}M\sqrt\lambda\|u\|\bigr).
$$
The large-frequency additive term follows from the sum of actual frequencies and the fixed safe radius; it is not replaced by the least frequency.
The exact fast-odd error has normal principal coefficient $CM|z|/\tau$,
potential $CsM^2(|z|^2+|z|^3/\tau^2)$, and quantum multiplier $CK^7\beta$.
Relative to the true frozen gap $\alpha g$, its sufficient bound is
$$
CK^{17}(cK^{-22}\tau^{1/4}+c^2K^{-44})
 +CK^{11}\eta_{\rm int}.
\tag{46}
$$
Thus $\|Fu\|\ge c\alpha g\|u\|$ on the cut complement.
Inserting this in (44) gives relative parity coefficients
$CK^{10}t_{\rm int},CK^{14}\sqrt\varepsilon/\tau^3, CK^{19}\eta_{\rm int}^2$.
Their smallness proves the full complementary gap before its output row is removed.

The actual pair covariance retains
$$
\mathbb E(z_ep_e^*)=O(\gamma_{\rm osc}^2h),\qquad
\mathbb E(z_ez_e^*)=O(\gamma_{\rm osc}^2\varepsilon/d_e),
\qquad \mathbb E(z_ep_f^*)=0\quad(e\ne f).
\tag{47}
$$
The torus forbids cross-pair covariance. In a norm, the permitted distance loss is instead
$$
\|z_ep_fJ_0\|\le
C\sqrt{n_en_f}\gamma_{\rm osc}^2h\sqrt{d_f/d_e}.
$$
The safe radius and $d_e\ge\tau$ therefore give
$\||z|p_zJ_0\|\le Cd_{\rm int}\gamma_{\rm osc}^2h/\sqrt\tau$.
This loss is used only in the source norm, not the ordinary mean.

The actual Kato phase satisfies
$$
\|\nabla_bJ_0\|\le CK^{37}/\tau,\qquad
\|\nabla_b^2J_0\|\le CK^{73}/\tau^2.
\tag{48}
$$
These are the proved low-occupation resolvent and unitary-transport bounds of the preceding note. The normal angular connection costs at most
$Cd_{\rm int}^{3/2}M\gamma_{\rm osc}^2/\tau\le CK^{19}/\tau$, already included.
The center Fock character $\det(\operatorname{Hom})^{-8}$ cancels the filled-eight-spin character $\det(\operatorname{Hom})^8$.
All actual transports are equivariant, so every stabilizer fixes the line and $J_0(hb)=U_{\rm fast}(h)J_0(b)$.

The complete source table is as follows. Every row includes its Clifford contraction count.

| Actual coefficient | Sufficient norm |
| --- | --- |
| Slow principal difference multiplying full internal momentum | $CK^{12}\eta_{\rm int}$ |
| Normal principal difference integrated onto $J_0$ | $CK^{19}h/\tau^{3/2}$ |
| Differentiated normal coefficient | $CK^7\beta$ |
| Even graph-linear quadratic potential | $CK^{18}\beta_2$ |
| Bare and remaining quadratic curvature | $CK^{21}\beta$ |
| Cubic graph potential | $CK^{28}\eta_{\rm int}\beta_2$ |
| Complete density, Spin, Gauss and ordering multiplier | $CK^7\beta$ |
| Differentiated actual vacuum column | $CK^{38}\beta$ |

Higher terms have an extra $M|z|/\tau$.
For the adjoint row, integrate normal derivatives onto the coefficient and compactly supported $J_0$; differentiating $J_0^*u=0$ gives the last row exactly.
Changing to the complete projected base derivative $p_s^P$ adds at most
$CK^{49}\eta_{\rm int}\beta$, which is absorbed under the stated smallness conditions.
Since $h/\tau^{3/2}\le\beta_2$, the table proves
$$
\|P_0Du\|\le CK^{38}(\eta_{\rm int}\|pu\|+\beta_2\|u\|),
\qquad
\|B_Df\|\le CK^{38}(\eta_{\rm int}\|p_s^Pf\|+\beta_2\|f\|).
\tag{49}
$$
The first estimate is on $Q_0u=u$; the second is a full graph-source estimate.

Equations (43), (44), (46), (49) bound the removed-row ratio by $CK^{43}t_{\rm int}$.
On the original minimal complementary domain,
$$
\begin{gathered}
C_D=Q_0D|_{\mathcal V},\quad K_D=C_D^\dagger,\quad
\|C_Du\|\ge c\alpha g\|u\|,\quad
\|K_D\|\le C K^{23/7}/g,\quad \|DK_D\|\le C,\\
K_DC_D=I,\quad C_DK_D=\Pi_D,\quad
\|B_D^*K_D\|\le CK^{43}t_{\rm int}.
\end{gathered}
\tag{50}
$$
The derivative in (49) is not replaced by a bounded $L^2$ multiplier.

## Internal ordinary return

For the genuine coefficient $f=J_0^*\psi$, differentiation of contraction gives
$$
\nabla_s^Pf=J_0^*\nabla_s^{\rm fib}\psi+
(\nabla_s^{\rm fib}J_0)^*Q_0\psi.
\tag{51}
$$
The fiber angular term has coefficient $CMR_{\rm int}/\tau$;
the matrix connection is bounded by $CK^6\beta$.
Equations (43), (48), (51) imply
$$
\|p_s^Pf\|\le C(\|D\psi\|+K\sqrt\lambda\|\psi\|).
\tag{52}
$$
The extra $K^{37}\beta$ is absorbed because
$K^{36}\beta/\sqrt\lambda=K^{36}t_{\rm int}\tau^{3/2}$.
No inverse residual orbit speed is used.

The exact identities
$$
Q_0\psi=K_D(Q_0D\psi-B_Df),\qquad
A_0f=(J_0^*-B_D^*K_DQ_0)D\psi+B_D^*K_DB_Df
$$
now give
$$
\|Q_0\psi\|^2\le CK^7g^{-2}q_D[\psi]+CK^{85}t_{\rm int}^2\|\psi\|^2,
\quad
\|A_0f\|\le(1+CK^{43}t_{\rm int})\|D\psi\|
 +CK^{82}\sigma_{\rm int}\|\psi\|.
\tag{53}
$$
The unrounded second Gram exponent is $78+46/7<85$.
The leading term is one plus a small quantity.

For the ordinary mean, the actual first graph jet has pair bound
$\|H_e\|\le CM/d_e$, while $\|B_{1,e}\|\le CMd_e$.
Use the same-pair covariance (47) before summing.
The quadratic slow potential mean is at most $CK^{21}\beta$;
its quartic remainder is at most $CK^{42}\beta\,\varepsilon/\tau^4$.
The weighted normal-frame derivative is at most $CM^3/d_e$, by the balanced projector derivative and differentiated unitary Kato transport. Thus the leading normal kinetic mean is at most $CK^{26}\beta$, and its cubic remainder is at most
$CK^{40}\beta\,\varepsilon/\tau^{7/2}$.
The slow principal mean is at most
$CK^{22}\eta_{\rm int}^2\|p_s^{\rm ord}f\|$.
The complete quantum and Berry means fit $CK^{42}\beta$.
This proves
$$
\|(A_0-S_{\rm int})f\|
\le CK^{22}\eta_{\rm int}^2\|p_s^{\rm ord}f\|
 +CK^{42}\beta\|f\|.
\tag{54}
$$
Replacing the weighted leading mean by a $d_{\max}/d_{\min}$ bound would lose the mass margin and is not done.

Exact equivariance gives the ordinary residual Gauss law for $f$.
Compact-core contraction, (43), (48), (51) give ordinary graph-domain membership with all centers and spectators retained.
Only now use terminal-child positivity:
$\|p_s^{\rm ord}f\|\le\|S_{\rm int}f\|+CK^{5/2}g\|f\|$.
Since $\eta_{\rm int}^2g=\beta\eta_{\rm int}$, (53), (54) prove (7) when
$\sigma_{\rm int}\le\beta$.
The actual returned expression also satisfies
$$
\|(A_0-B_D^*K_DB_D-S_{\rm int})f\|
\le CK^{90}\varepsilon\tau^{-4}\|S_{\rm int}f\|
 +CK^{90}\beta\|f\|.
\tag{55}
$$
Indeed (49), (50), the connection difference and terminal kinetic floor give relative coefficient $K^{81}\varepsilon/\tau^4$ and additive $K^{84}\sigma_{\rm int}$.

## Paid internal localization and range

A sufficient common internal condition is
$$
K^{90}\sqrt\varepsilon/\tau^{7/2}\le c,\qquad
K^{90}\varepsilon\tau^{-9/2}L_h^2\le c,\qquad
L_h=1+|\log h|+\log K+|\log\tau|.
\tag{56}
$$
It implies every preceding absorption, $\varepsilon/\tau^4\le1$, and
$\sigma_{\rm int}\le\beta$.

The actual Gaussian tail is a polynomial times
$\exp(CK^2-cR_{\rm int}^2\tau/(\gamma_{\rm osc}^2\varepsilon))$.
The second condition in (56) dominates $K^2$ and all required logarithms.
The slow curvature buffer is at least $cK^{-21}\tau$, larger than the chosen normal radius.
A native scalar layer has width $Ch/(\alpha g)$, so the actual shifted range error is bounded by
$$
\operatorname{poly}\,\exp(-c\alpha R_{\rm int}g/h).
\tag{57}
$$
The same condition (56) makes this smaller than any prescribed fixed polynomial tolerance.
All cutoffs are constant on the full support of $J_0$, hence commute with $P_0$.
The original minimal-domain localization proof and its range projection remain unchanged.

For the paid curvature cutoff, the actual physical moment is
$$
s^2\|\delta_A\psi\|^2\le C(Q+K^2\lambda U).
$$
Its threshold is $cK^{-18}\tau^2$, and its scalar derivative is at most
$CK^{18}/\tau^2$. Its norm and IMS costs are respectively
$$
CK^{36}\tau^{-4}(s^{-2}Q+K^2\varepsilon U),\qquad
CK^{72}h^2\tau^{-8}(s^{-2}Q+K^2\varepsilon U).
\tag{58}
$$
The cutoff is paid on its transition annulus.

For the normal radius, use the genuine Coulomb coordinate from (40).
Its differential satisfies
$d|z|^2=2\langle z,dY\rangle$:
block base motion is orthogonal to $z$, orbit base motion vanishes by $V_b^*z=0$, and
$\langle z,[\xi,z]\rangle=0$.
Thus $|\nabla_Y|z||=1$ locally and almost everywhere, with no extra $\tau^{-1}$.
Equation (43) supplies
$\||z|\psi\|^2\le C\tau^{-2}(s^{-2}Q+K^2\varepsilon U)$.
At radius (45), the paid norm and form costs are
$$
CK^{44}\tau^{-11/2}(s^{-2}Q+K^2\varepsilon U),\qquad
CK^{88}h^2\tau^{-9}(s^{-2}Q+K^2\varepsilon U).
\tag{59}
$$

Combining the exact scalar rows and these paid cutoffs gives an actual localized family with
$$
Q_{\rm loc}\le(1+A_{\rm loc})Q+B_{\rm loc}U,
\tag{60}
$$
where a sufficient explicit choice is
$$
\begin{aligned}
A_{\rm loc}&=C(K^{72}h^2s^{-2}\tau^{-8}
                    +K^{88}h^2s^{-2}\tau^{-9}),\\
B_{\rm loc}&=C(K^{74}h^2\varepsilon\tau^{-8}
                    +K^{90}h^2\varepsilon\tau^{-9}
                    +K^{19}h^2\tau^{-2}).
\end{aligned}
\tag{61}
$$
Apply (53) to the actual localized form, with (58), (59) included.
The extra products are absorbed under (56).
The complete original Gram loss of the internal family map is
$$
\begin{aligned}
0\le U-\|\mathcal I_{K,\tau}\psi\|^2
\le C\bigl(K^{44}s^{-2}\tau^{-11/2}+K^7g^{-2}\bigr)Q
+C\bigl(K^{46}\varepsilon\tau^{-11/2}
       +K^{85}t_{\rm int}^2\bigr)U.
\end{aligned}
\tag{62}
$$
This keeps the actual total form $Q$, including entangled spectator factors. It never divides by an observed norm.

## Growing descent

Take
$$
\tau=h^{7/48},\qquad a=h^\gamma,\qquad 0<\gamma<2^{-26}.
\tag{63}
$$
The paid cutoff (58) supplies the actual collar
$\delta_A\le cK^{-18}\tau^2$; no uniform version of the old fixed-$K$ curvature cutoff is assumed.
The two quantities in (56) have respective $h$-powers
$11/96-180\gamma$ and $19/32-180\gamma$, apart from logarithms.
Thus they tend to zero.
The terminal leaf column radius is at most $CK^3h^{7/48}$, and the actual normal tube remains far inside the outer gap-restoration margin.

Let $L\le Ca^{-2}\log(R_0/r_{\rm term})$ be the bulk descent depth and
$D_{\rm rem}\le Ca^{-4}\log(R_0/r_{\rm term})$ its removed rank.
For the fixed radius ratio, $L=O(K)$. Each peeled rank-$k$ tree has at most $k-1$ strict internal splits along any sequential implementation, so its total internal depth is at most $K$. Write $L_{\rm int}\le LK$ for the resulting serial bound across all outer stages. Disjoint child operations can only improve this bound.
The single-stage charge factors from (4), (7), (60) have product $1+o(1)$.
In particular
$$
LP^{32}/s\to0,\qquad
L_{\rm int}K^{90}(t_{\rm int}+\eta_{\rm int}^2)\to0,\qquad
L_{\rm int}A_{\rm loc}\to0.
\tag{64}
$$

For the additive charge errors, sum them before applying Young's inequality.
The outer and internal leading squared serial sums, divided by $\mathfrak m$, are bounded by
$$
CP^{64}L^2h^{1/12}
 \le C h^{1/12}a^{-524292},\qquad
CK^{180}L_{\rm int}^2h^{1/24}\le CK^{184}h^{1/24}.
\tag{65}
$$
The scalar and paid-cutoff sums are smaller:
the largest selected scalar contribution is $CK^{21}h^{1/24}$ after division by mass;
the paid normal contribution is $CK^{92}h^{13/48}$;
the outer scalar contribution is $Ch^{1/3}a^{-260}$.
With the single final Young parameter $h^{1/48}$, all tend to zero under (63).
Indeed the tight outer exponent used here is
$1/16-524292\gamma>0$.
Consequently the full descendant family obeys
$$
Q_{\rm out}\le(1+o(1))Q_{\rm in}
 +o(\mathfrak m)U_{\rm in}.
\tag{66}
$$

The Gram estimates are likewise summable. The outer sufficient loss is
$CLP^{64}(\mathfrak m/h+s^{-1})=o(1)$ on a bounded-mass-energy family.
The internal norm terms have powers
$$
K^{46}h^{43/96},\qquad K^{85}h^{25/48},\qquad
K^7h^{37/48},
$$
before multiplication by $L_{\rm int}\le CK^2$; the remaining $Q$-weighted term is smaller.
All are $o(1)$ under (63).
Thus (66) is accompanied by the positive original-Gram defect $o(1)U_{\rm in}$.

A global refresh at stage $j$ may use $T_j\mathfrak m$ with total spectral loss tending to zero.
For example a total loss allowance $h^\gamma$ and $T_j\ge CLh^{-\gamma}$ keep every refresh energy below the force theorem's small-energy range.
The finite-propagation collar ratio
$h/(\delta_j\sqrt{T_j\mathfrak m})$, with $\delta_j\asymp a^2$ at a fixed positive bulk radius, tends to zero; a fixed sufficiently high decay order controls all $L$ tails.
This refresh uses its actual window energy when invoking the force observation.
The original norm-weighted whole-row energy accounting is retained.

Since $D_{\rm rem}/N=o(a^2)$, the exact parameter-transfer dilation inflates the next bulk support by less than its restored shrink margin.
One may also retain the parent $h,s$ through the chain: every active rank is $N-o(N)$, so the displayed estimates remain uniform, and the exact rank normalization can be applied at the interface.
The identity $c^2\mathfrak m_n/\mathfrak m_N=N/n$ controls its energy conversion.
No inherited center is dropped.

## Output moment and label budget

The only nonlocal operation in the actual outer output is the smooth ordinary filter in (3).
The native inverse and returned pair occur in its proof, not in the output map.
For the joint remaining Hilbert--Schmidt radius $r$, including all retained centers and the active bulk,
$$
\|[r,f(S/\sigma)]\|\le C_f h/\sigma.
\tag{67}
$$
This follows from Duhamel's formula and
$\|[r,S]\|\le Ch$, using the finite first Fourier moment of $f$.
Truncate $r$ first to justify the unbounded multiplier and then pass to its graph limit.
There is no spectator-dimension, $a$, or $K$ factor.
Every scalar cutoff commutes with $r$.
The exact coordinate unitary and fiber contraction satisfy the Pythagorean inequality for the remaining slow radius, so the internal output does not increase its moment.
Thus each outer step adds at most $C\sqrt h$ to the radius-moment norm; a refresh adds its actual $Ch/\sqrt{T_j\mathfrak m}$.
This supplies the actual smooth-filter interface for joint-center moment arguments.

The squared operator norm integrated over labels also has an explicit bound.
The outer quadratic threshold interval has length $O(a^2)$, while its scalar coefficient squared is at most $Ca^{-2}$.
The selected-spinor row has an absolute positive normalization denominator.
Splitting the target by $k\le K$ costs at most $K$.
For the internal row, each normalized scalar coefficient is at most $\sqrt2$, there are at most $2^{k-1}$ split patterns, and the axis and spinor measures are normalized.
Every paid cutoff, exact unitary, normalized vacuum contraction and smooth filter is a contraction.
Hence one internal split, together with the outer label at its initial layer, has integrated squared operator norm at most
$$
b(a,K)\le CK\,2^K,
\quad\text{or conservatively}\quad
b(a,K)\le\exp(CK\log(2+K)).
\tag{68}
$$
The conservative version also allows a finite ordering convention for the child factors. A complete peeled tree has at most $K$ sequential internal splits; the full outer stage therefore has log budget at most $CK^2\log(2+K)$.
No inverse norm from the proof is included.
Over $L$ outer stages,
$$
\log B_N\le CL K^2\log(2+K)
\le Ca^{-6}\log(1/a)\log(R_0/r_{\rm term})=o(N^2).
\tag{69}
$$
The exact scalar Gram row is stronger than this labelwise supremum estimate; both are retained for their different uses.

## Retained child and kernel condition

The output in (66) retains every ordinary child Hamiltonian. A typical target form has the exact structure
$$
H_{\rm target}=H_{\rm bulk}^{\rm ord}
 +\sum_{j=1}^{M_\lambda}H_{{\rm child},j}^{\rm ord}
 +H_{\rm center},\qquad M_\lambda\le LK.
\tag{70}
$$
All terms are nonnegative physical forms with inherited parameters; the factors may be entangled. The target's child state spaces are not replaced by finite-dimensional spaces. Therefore (4), (7), (62), (66) and the label estimate (69) require neither a uniform child spectral gap nor a bound on child kernel dimension.

The earlier fixed-threshold [actual product capacity](core-low-domain-capacity.md) instead has one bulk, centers, and genuine finite kernels of dimension $g_\lambda$. Its use after (70) would require an additional actual kernel-capture map that removes the retained positive child forms with uniformly summable norm and form errors. A mere assertion that each fixed-rank kernel is finite-dimensional supplies neither that map nor a uniform spectral separation as $K$ grows. Any spectral gap or compact kernel-capture estimate used for this further step must retain its full rank and geometric dependence. No such growing-rank estimate is proved here.

Even after such a capture has been supplied, the kernel factor has a separate counting cost. If $g_q$ bounds the actual retained rank-$q$ kernel multiplicity uniformly over the relevant parameters, then
$$
\log g_\lambda
 \le\sum_{j=1}^{M_\lambda}\log g_{q_j}
 \le LK\max_{q\le K}\log g_q.
\tag{71}
$$
For the present fixed terminal radius, a sufficient independent condition is
$\max_{q\le K(h)}\log g_q=o(h^{-1+4\gamma})$.
If the terminal radius is also varied, its additional descent logarithm must be included. Finiteness of every individual $g_q$ does not imply this growth condition. The rank-one fast vacuum contracted at each native split does not bound an ordinary child kernel. Thus the full native theorem does not, by itself, make the single-bulk-plus-kernel capacity formula unconditional at $a=h^\gamma$.

The companion [joint center and retained-child capacity](core-low-capacity-dynamics.md) gives another actual target after its final joint-radius cutoff: all ordinary peeled children remain on one native joint ball. Its complete Clifford heat comparison bounds their log count by $CKD_{\rm rem}|\log h|=o(N^2)$ on the range (63), without the optional kernel reduction above. This uses a new grouped native target and does not replace the spectrum of a larger separate-child domain by the grouped spectrum.

The uniform theorem is restricted to fixed safe radius, fixed positive terminal bulk radius, the explicit actual buffers and the power range (63). It improves the earlier nonquantitative continuation of the native maps to a prescribed positive power while retaining complete ordinary child forms. It supplies neither a Casimir-critical threshold nor the separate interacting low-bulk capacity estimate or uniform finite-kernel reduction.

## Provenance

This batch writes only this new research note. The actual source and pair-metric calculation, internal native calculation, and the displayed new coefficient estimates use this research unit and temporary derivations. No external result is newly imported. During a context recovery, an erroneous wildcard entry-read command displayed the ENTRY.md files of the two other research units as well as this unit's entry. No research result from those entries was used; no other material in those units was read, and subsequent reads used exact paths in this unit. This access event is recorded rather than covered by a claim that no other-unit file was read.

## Sixty-sixth-batch continuation

The sixty-sixth-batch [adaptive descent](core-quadratic-adaptive-descent.md) uses the true quadratic support to make outer depth fixed and retains ordinary children without internal recursion. It keeps the complete native theorem at the conservative power stated here; critical analytic control remains open.
