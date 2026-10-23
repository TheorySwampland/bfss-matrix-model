# Actual transport of the angular Ward operator

**Batch 83 continuation.** The [point-limit theorem](point-angular-connection-limit.md) makes the scalar and discard remainders vanish while retaining the complete angular connection column and the ordered physical-filter defect. The [angular flux theorem](point-resonant-angular-flux.md) supplies the outer angular input before filtering, its local whole-atom correction, and the exact free-center mean with a critical weighted-residual bound. These results do not identify the filtered physical source with the canonical connection source.

**Batch 82 continuation.** The [charge-scale theorem](point-ward-capture-scale.md) transfers the actual $q$-normalized physical source through a sufficiently slowly shrinking window, without proving positive capture. Identification with the original canonical connection source remains open; the transport defects displayed below remain explicit.

## Result and distinction

The physical angular Ward operator has an exact transport formula through the original complete forest. The formula needs only the bounded coordinate-Clifford defect and the bounded Euler defect; it does not require a charge derivative of the omitted fast-position row. Its leading connection term remains explicit.

There are three different operators in this calculation. Write

$$
\mathsf B_{\rm ph}=i\operatorname{av}_\alpha[C_{{\rm ph},\alpha},Q_\alpha],
\qquad
\mathsf B_{\rm can}=i\operatorname{av}_\alpha[C_\alpha,T_\alpha],
\qquad
\mathsf B_{\rm cov}=i\operatorname{av}_\alpha[C_\alpha,T_\alpha+B_\alpha].
\tag{1}
$$

Here $B_\alpha$ is the complete retained forest connection, while $\mathsf B_{\rm ph}$ is the [physical angular Ward operator](point-angular-ward-source.md). The first two use physical and canonical BFSS charges, respectively. The corrected charges $T_\alpha+B_\alpha$ are not asserted to obey the canonical Clifford algebra, so $\mathsf B_{\rm cov}$ has no automatic simultaneous-polarization factorization.

Let the actual primitive point multiplet and its original complete analysis satisfy

$$
\begin{aligned}
Q_\alpha\Psi&=q\Psi\Gamma_\alpha,\qquad
\eta=F\Psi,\qquad \|\Psi\|_{\rm col}=1,\\
(T_\alpha+B_\alpha)\eta&=q\eta\Gamma_\alpha+e_\alpha,\qquad
g_\alpha=e_\alpha-B_\alpha\eta,\\
Z_\alpha&=C_\alpha F-FC_{{\rm ph},\alpha},
\qquad X=A_{\rm can}F-FA_{\rm ph}.
\end{aligned}
\tag{2}
$$

Then the exact identities are

$$
\boxed{
\mathsf B_{\rm can}\eta-F\mathsf B_{\rm ph}\Psi
=2iq\operatorname{av}_\alpha Z_\alpha\Psi\Gamma_\alpha
+2i\operatorname{av}_\alpha C_\alpha e_\alpha
-2i\operatorname{av}_\alpha C_\alpha B_\alpha\eta-iX\Psi,
}
\tag{3}
$$

and

$$
\boxed{
\mathsf B_{\rm cov}\eta-F\mathsf B_{\rm ph}\Psi
=2iq\operatorname{av}_\alpha Z_\alpha\Psi\Gamma_\alpha
+2i\operatorname{av}_\alpha C_\alpha e_\alpha-i\mathcal J\Psi,
\qquad
\mathcal J=X+\operatorname{av}_\alpha\{C_\alpha,B_\alpha\}F.
}
\tag{4}
$$

At an exact scalar-copy stage the corresponding $\mathcal J$ is identically zero. For the actual fast contraction, a complete expression below retains its normal Euler row, diagonal charge term, coordinate defects and copied discard. No cancellation of those remaining terms is asserted.

The bounds established below make (3)--(4) bounded errors at fixed rank and fixed forest parameters. They do not compare physical and canonical resonant projections, supply a rank-uniform mass-window error, or prove a nonzero resonant source fraction. This is a batch-81 derivation, pending independent review.

## Actual coordinate defect

The map $F$ is the original even contraction, with every scalar column, common section, gate, density, phase and relative integral retained. At one operation, write $F_j=\Gamma_jV_j$. The scalar isometry $V_j$ exactly intertwines total coordinate Clifford multiplication. On an exterior slice the exact coordinate change and spin action give

$$
C_{{\rm in},\alpha}
\longmapsto C_{{\rm slow},\alpha}+C_{{\rm fast},\alpha},
\qquad
\|C_{{\rm fast},\alpha}(t)\|=\frac{|t|}{\sqrt2}.
\tag{5}
$$

The even common section intertwines the retained slow Clifford action. Thus the local defect is precisely contraction against the omitted fast-position multiplier. On the original gate $|t|\le2$, every remaining factor in $\Gamma_j$ is contractive. Summing the squared branch norms by $V_j^*V_j=I$ gives

$$
\|C_{j,\alpha}F_j-F_jC_{j-1,\alpha}\|
\le\sqrt2.
\tag{6}
$$

Identity core branches contribute zero. The full forest has at most $N-1$ operations, with identity padding and contraction prefixes and suffixes. Its exact telescoping sum therefore proves the conservative bound

$$
\boxed{\|Z_\alpha\|\le\sqrt2(N-1).}
\tag{7}
$$

No chart count enters (6) or (7). Fixed total-radius conjugations also remain bounded: the original gates remove a total squared radius at most $4(N-1)$, and all scalar weights are inserted in the same actual row and column estimates. This is the raw-map version of the order-zero coordinate-defect mechanism in [the inherited-current calculation, equation (24)](stopped-inherited-current.md#transport-of-the-radial-weight-source). It does not assign a charge graph to $Z_\alpha$.

For the Euler row, the accepted actual calculation gives

$$
X_j=-\frac32\mathscr R_jV_j-i\mathscr G_jV_j-i\Gamma_j e_j^{\rm Eul},
\qquad
\|X_j\|\le C(n_j+1),
\qquad
\boxed{\|X\|\le CN^2.}
\tag{8}
$$

Here $\mathscr R_j$ is the actual Gaussian squeeze row, $\mathscr G_j$ the original-gate Euler row, and $e_j^{\rm Eul}$ the scalar-partition Euler derivative. The bound and its dilation-domain extension are [physical squeeze identities (2), (16), and (17)](physical-squeeze-current.md#forest-composition). None of these terms is removed in (3)--(4).

## Derivation and domain

The canonical total-coordinate anticommutator is $\{T_\alpha,C_\alpha\}=A_{\rm can}$, with the same normalization as its physical counterpart. Hence, on common cores,

$$
\mathsf B_{\rm can}
=2i\operatorname{av}_\alpha C_\alpha T_\alpha-iA_{\rm can},
\qquad
\mathsf B_{\rm ph}
=2i\operatorname{av}_\alpha C_{{\rm ph},\alpha}Q_\alpha-iA_{\rm ph}.
\tag{9}
$$

Insert the complete equation $T_\alpha\eta=q\eta\Gamma_\alpha+g_\alpha$ and use the two defects in (2). This proves (3) directly. In particular, no term of the form $T_\alpha Z_\alpha\Psi$ is formed. Adding $i\operatorname{av}_\alpha[C_\alpha,B_\alpha]\eta$ to (3) gives (4).

Primitive regularity places the physical polynomial products in their closed domains. The accepted Euler transport gives $F D(A_{\rm ph})\subset D(A_{\rm can})$. The actual source has $\Omega e\in L^2$ and $\Omega B\eta\in L^2$, while $C_\alpha\Omega^{-1}$ is bounded. Thus the grouped expressions on the right of (9), applied to the actual column, belong to $L^2$. Compact radial truncation then extends the core identities to that column. This argument uses no unproved derivative of $g_\alpha$ or of the fast-coordinate defect.

At fixed rank let

$$
C_{N,B}=\max_\alpha\|\Omega B_\alpha\|,
\qquad
C_{N,e}=\|\Omega^{5/2}e\|_{\rm rms,col}.
\tag{10}
$$

Both are finite with the accepted polynomial rank dependence and admissible floors by [the complete recursive source theorem](recursive-eigenstate-source.md). Self-adjointness of $B_\alpha$ also gives $\|B_\alpha\Omega\|=C_{N,B}$. Since $\|C_\alpha\Omega^{-1}\|\le1/\sqrt2$ and $\Omega\ge R_0$,

$$
\begin{aligned}
\left\|\operatorname{av}_\alpha C_\alpha e_\alpha\right\|
&\le\frac{R_0^{-3/2}}{\sqrt2}C_{N,e},\\
\left\|\operatorname{av}_\alpha C_\alpha B_\alpha\right\|
&\le\frac{C_{N,B}}{\sqrt2},\\
\left\|\operatorname{av}_\alpha\{C_\alpha,B_\alpha\}\right\|
&\le\sqrt2 C_{N,B}.
\end{aligned}
\tag{11}
$$

Combining (7)--(11), either transport remainder in (3) or (4) is bounded by

$$
2\sqrt2q(N-1)+\sqrt2R_0^{-3/2}C_{N,e}
+CN^2+\sqrt2 C_{N,B}.
\tag{12}
$$

The complete $B_\alpha$ includes its diagonal and every inherited mixed kernel. The separate geometric connection estimate in [the adaptive forest, equation (26)](adaptive-forest-frame.md) does not by itself assign its $N^{7/2}$ coefficient to this complete $C_{N,B}$. No such stronger rank assertion is made.

In the fixed weighted module, $C_\alpha e_\alpha$ has radius order $3/2$ whenever the energy-filtered extraction error has its accepted order $5/2$. The complete products $C_\alpha B_\alpha$ and $B_\alpha C_\alpha$ retain order zero. Merely increasing the radius does not make their operator norms small.

## Exact scalar-copy cancellation

Before a fast contraction, let

$$
Vu=(a_ju)_j,\qquad \sum_ja_j^2=1,\qquad
L_\alpha=[Q_\alpha,V]=-i(c_\alpha(da_j))_j,
\qquad
\mathcal C_\alpha=L_\alpha V^*+VL_\alpha^*.
\tag{13}
$$

The real scalar normalization gives $V^*L_\alpha=L_\alpha^*V=0$, so $\mathcal C_\alpha V=L_\alpha$. With copied coordinate multiplier $C_{0,\alpha}$, the exact scalar connection is $B_{{\rm geo},\alpha}=-\mathcal C_\alpha$. Since $C_{0,\alpha}V=VC_{{\rm ph},\alpha}$,

$$
\begin{aligned}
\{C_{0,\alpha},B_{{\rm geo},\alpha}\}V
&=-C_{0,\alpha}L_\alpha-L_\alpha C_{{\rm ph},\alpha}\\
&=i(\operatorname{Eul}a_j)_j,\\
X_V:=A_0^{\oplus}V-VA_{\rm ph}
&=-i(\operatorname{Eul}a_j)_j.
\end{aligned}
\tag{14}
$$

The second equality is the exact scalar Clifford anticommutator, including the moving-floor derivative. Consequently

$$
\boxed{
X_V+\operatorname{av}_\alpha
\{C_{0,\alpha},B_{{\rm geo},\alpha}\}V=0.
}
\tag{15}
$$

This cancellation concerns the actual scalar-copy connection and its matching Euler defect. It does not say either term vanishes separately, and it does not apply after dropping its source counterpart.

## Remaining fast and discard term

At one actual fast contraction write

$$
\begin{gathered}
F=\Gamma V,\qquad
Z_{\Gamma,\alpha}=C_\alpha\Gamma-\Gamma C_{0,\alpha},
\qquad
X_\Gamma=A_{\rm can}\Gamma-\Gamma A_0^\oplus,\\
d=(I-\Gamma^*\Gamma)V,\qquad
B_\alpha=W_\alpha-\Gamma\mathcal C_\alpha\Gamma^*.
\end{gathered}
\tag{16}
$$

Here $W_\alpha$ is the full actual diagonal at this operation, and $d$ is the copied discard as a map. The local version of $\mathcal J$ in (4) has the exact grouped expression

$$
\boxed{
\begin{aligned}
\mathcal J={}&X_\Gamma V
+\operatorname{av}_\alpha\{C_\alpha,W_\alpha\}F\\
&-\operatorname{av}_\alpha Z_{\Gamma,\alpha}L_\alpha
-\operatorname{av}_\alpha
\Gamma\mathcal C_\alpha Z_{\Gamma,\alpha}^*F\\
&+\operatorname{av}_\alpha
\bigl(C_\alpha\Gamma\mathcal C_\alpha
+\Gamma\mathcal C_\alpha C_{0,\alpha}\bigr)d.
\end{aligned}
}
\tag{17}
$$

To obtain (17), insert $\Gamma^*\Gamma V=V-d$ into the geometric anticommutator and use (15). The term with $dC_{\rm ph}$ can be rewritten before estimation using

$$
dC_{{\rm ph},\alpha}
=C_{0,\alpha}d
+\Gamma^*Z_{\Gamma,\alpha}V
-Z_{\Gamma,\alpha}^*F.
\tag{18}
$$

The resulting $\Gamma\mathcal C_\alpha\Gamma^*Z_{\Gamma,\alpha}V$ terms cancel. This gives (17) with no derivative of the copied discard. On compact cores the algebra is exact; the bounded radial row estimates give the grouped extension on the actual input.

The first line of (17) retains the complete fast Euler row and diagonal anticommutator. In particular, the common fast section can have positive frozen ground energy and need not satisfy $E_\alpha\chi=0$ for each charge. The scalar cancellation (15) therefore cannot be promoted to cancellation of the first line. The last line retains the original copied discard, not merely a final synthesized reconstruction error.

For a complete forest, equations (3)--(4) use the full recursive $B_\alpha$ directly. If (17) is applied stage by stage, inherited connections and their Gram-defect feedback must be propagated by that original recurrence. No replacement by independent terminal products or diagonal-only connection is permitted.

## Provenance and remaining comparison

The own-unit entry was reread in full. This note derives the complete angular transport, a direct original-gate coordinate-defect bound, and the scalar cancellation with its actual fast/discard remainder. The accepted Euler domain and recursive source estimates are used at their established scope; unchanged proofs are not independently reviewed. No external source, computation, other research unit, forum action, metadata edit or commit is involved.

The identities compare actual angular images before spectral polarization. The physical source formula uses $\mathsf B_{\rm ph}$ and the physical charge projection; the canonical source equation uses $T_\alpha$ with its full forcing. Moving the physical smooth energy/polarization filter through $F$ requires a separate ordered estimate. The companion [Ward-source transfer](point-ward-source-canonical-transfer.md) supplies a source-specific norm transfer for a fixed-rank point sequence and relative width $\delta_j=\sqrt{q_j}$, retaining the complete source in its own canonical equation. It does not identify that equation with the original eigenvector's critical connection row. The corrected angular operator in (4) cannot supply such an identification by being treated as if its charges were canonical. The original finite-mass existence question remains open, and the new conclusions await independent review.
