# Connected binary response through the moving inverse

The forty-first-batch [transport-defect theorem](binary-transport-defect.md) proves the conditional full Hilbert-valued row bound for $\mathcal L_h$ below, with sharp scale $t/d$. Its three specified moving response defects are $O(N^{-7/12})$. The leading slow-denominator contraction and off-axis energy defect remain unclosed.

## Result

Several nonmetric pieces of the physical square column can be passed through the complete moving Schur row without preserving a frozen Wick contraction inside the inverse. On the natural singleton data, the full quartic and orbit-square contributions are each $O(N^{-5/6})$, and the complete mixed orbit–reconstructed contribution is $O(N^{-7/12})$. These statements retain the actual nonlocal inverse and both finite Schur corrections.

There is also a uniform moving-vacuum Gram estimate. It bounds the uncontracted first-derivative vacuum column by $O(N^{1/3})$ and therefore makes its two additional Schur corrections $O(N^{-7/12})$. Its leading response still requires a new contraction. An exact moving intertwiner below identifies the associated two-excitation transport problem and its slow-charge defects; it does not solve that problem.

This is fortieth-batch exploration, pending independent review. [ENTRY.md](../ENTRY.md) was read in full. The [complete response graph](binary-response-form.md), [physical square column](binary-square-column.md), and [finite Schur algebra](binary-schur-algebra.md) are inputs. Their established estimates are not reaudited. A focused helper supplied the moving derivative intertwiner. The original increasing-rank positive point-spectrum question remains unresolved.

Retain

$$
\begin{gathered}
M=N-1,\qquad d\asymp N^{5/6},\qquad
t=\frac{\sqrt{NM}}d,\qquad \delta=\frac t{\sqrt d},\\
P=JJ^*,\quad Q=1-P,\quad C=Q\mathcal QP,\quad G=C^*,\\
S=QsQ,\quad B=E+S,\quad R=B^{-1},\quad
V=Q(R_0+R_1)Q,\\
W_\chi=\chi_1R^2-\chi_2RV\chi_1R^2-\chi_2R^2V\chi_1R.
\end{gathered}
\tag{1}
$$

The charge $s$ is complete, including child curvature and its action on intermediate nonsinglets. The symbol $R$ denotes the completed moving inverse, never a frozen fast inverse. Let $f=Ju$ have the compact physical support and natural first kinetic allowance

$$
\|u\|\le C,\qquad \|p_*u\|\le CN^{7/6}.
\tag{2}
$$

The singleton norm $p_*$ has weight one on child momenta and weight $N$ on normalized relative-center momenta. Write $X_k$ for any of the finitely many fixed excitation weights consumed by the established row estimates.

## Uniform vacuum Gram

Define the horizontal moving derivative column

$$
D_h=Q\partial_hJ,\qquad h=(i,q).
\tag{3}
$$

It satisfies, throughout the fixed sufficiently small physical operator tube,

$$
\boxed{
\left\|\sum_h D_h\xi_h\right\|^2
\le\frac C{d^2}\sum_h\omega_h|\xi_h|^2,
\qquad
\omega_h=1\ \text{on the child},\quad \omega_h=N\ \text{on the center}.
}
\tag{4}
$$

The bound first concerns scalar complex coefficients. Since $D_h^*D_k$ is scalar on the slow Clifford module, the positive Gram inequality also holds for arbitrary slow-Hilbert-space-valued columns. Every $D_h$ has total fast occupation two, so (4) holds with any prescribed fixed output weight, with a changed constant.

Here is a direct rank-uniform proof. Normalize the actual selected oscillator as

$$
E=\sqrt d\,\theta_f\cdot L(b)y.
\tag{5}
$$

Its fixed finite spatial and spin blocks are analytic functions of $K_e/d$ and $K_r/d$ on the tube. The inverse of $K_e/d$ has a uniform operator bound. For a slow variation $\xi$, the singleton trace Gram gives

$$
\|\partial_\xi L\|_{\mathrm{HS}}
\le\frac C d\left(\sum_h\omega_h|\xi_h|^2\right)^{1/2}.
\tag{6}
$$

Indeed, each differentiated factor inserts a cross-color matrix $T_q$, and
$\operatorname{Tr}_{\mathbb R}(T_q^*T_{q'})=2\omega_q\delta_{qq'}$. Multiplication on either side by the undifferentiated coefficient matrices is bounded on the Hilbert–Schmidt class. There are only fixed spin and spatial multiplicities. In particular no estimate by the full matrix dimension is made.

Write the normalized Gaussian precision and phase as $\mathsf R/d$ and $\mathsf I/d$, and its fermion polarization as $\mathsf J_f$. These are the analytic matrix functions of $L$ given in [the actual compression calculation](binary-effective-charge.md#actual-compression-coefficient). Resolvent differentiation, or the convergent matrix series on the tube, is bounded on the Hilbert–Schmidt class. Consequently each differentiated covariance or polarization has the bound (6).

The squared norm of a horizontal Gaussian derivative is a fixed trace quadratic in the relative precision and phase derivatives. The fermionic contribution is a fixed trace quadratic in $\partial_\xi\mathsf J_f$. Their sum is therefore bounded by $C\|\partial_\xi L\|_{\mathrm{HS}}^2$. The projection $Q$ removes the phase-dependent tangential derivative. This proves (4) for real $\xi$. Splitting a complex $\xi$ into real and imaginary parts proves its complex version, with at most a fixed factor. The Gram-matrix interpretation then proves the asserted Hilbert-valued version.

For the actual first-derivative vacuum column

$$
r_{\mathrm{der}}=-i\sum_hD_hp_hu,
\tag{7}
$$

equations (2) and (4) imply

$$
\boxed{\quad
\|r_{\mathrm{der}}\|_{X_k}
\le C_kd^{-1}\|p_*u\|
\le C_kN^{1/3}.
\quad}
\tag{8}
$$

This is a bound on the full moving tube, not only the scalar-axis coefficient. It is still too large to combine with the leading even retained-row allowance $t/d=O(N^{-2/3})$ at the target scale.

## Correction to the derivative response

Put

$$
W_{\mathrm{corr}}
=-\chi_2RV\chi_1R^2-\chi_2R^2V\chi_1R.
\tag{9}
$$

The ordered finite Schur estimate gives

$$
\|GW_{\mathrm{corr}}r\|
\le C\frac{\delta^2}{\sqrt d}\|r\|_{X_k}.
\tag{10}
$$

All derivatives of the actual cutoffs are already included in this estimate. Applying it to (8) proves

$$
\boxed{\quad
\|GW_{\mathrm{corr}}r_{\mathrm{der}}\|
\le C\frac{\delta^2}{d^{3/2}}\|p_*u\|
\le CN^{-7/12}.
\quad}
\tag{11}
$$

Thus the first-derivative vacuum contribution needs a new estimate only in $G\chi_1R^2r_{\mathrm{der}}$. Equation (11) does not apply to the whole odd column: its mixed Yukawa source is larger, and the corresponding correction allowance remains $O(N^{-1/3})$.

## Connected static multiplier

For any even compact column $r$ with fixed finite excitation degree, the established full-row estimate is

$$
\|GW_\chi r\|\le C\frac td\|r\|_{X_k}.
\tag{12}
$$

In particular a connected source bound

$$
\|r\|_{X_k}\le \frac{CN\sqrt M}{d^2}\|u\|
\tag{13}
$$

propagates through the true nonlocal row with bound

$$
\frac td\frac{CN\sqrt M}{d^2}
=\frac{CNM\sqrt N}{d^4}=O(N^{-5/6}).
\tag{14}
$$

No color contraction inside $R$ is needed once (13) holds for the source itself. The axial static estimate in [the Wick calculation](binary-axial-contraction.md#static-nonmetric-column) has precisely this favorable size. An axial coefficient estimate alone is not an estimate of a column on an open support; its off-axis continuation must be proved piece by piece.

Two pieces have that continuation directly. First, the complete quartic potential obeys

$$
\boxed{\quad
\|QV_4Ju\|_{X_k}\le\frac{C_kM^{3/2}}{d^2}\|u\|
\le\frac{C_kN\sqrt M}{d^2}\|u\|.
\quad}
\tag{15}
$$

At each slow background, the modulus squared of the actual moving Gaussian is a real Gaussian with covariance bounded by $C/d$. Since $V_4$ is a scalar bosonic multiplier,

$$
\|QV_4\Omega\|^2
=\operatorname{Var}_{\Omega}(V_4)
\le\frac C d\mathbb E_{\Omega}|\nabla_zV_4|^2.
\tag{16}
$$

The trace bracket estimate, with only a fixed number of spatial slots, gives $|\nabla_zV_4|\le C|z|^3$. Also $\mathbb E|z|^6\le C(M/d)^3$. Equation (16) proves (15). The Gaussian phase and changing fermion vacuum do not alter this scalar variance. Multiplication by a degree-four polynomial creates at most four instantaneous bosons, justifying the fixed excitation weight in (15).

Second, retain the exact orbit-spin multiplier $S_A$ of the physical square-column note. It obeys

$$
\boxed{\quad
\left\|Q\frac12\sum_AS_A^2Ju\right\|_{X_k}
\le\frac{C_kN\sqrt M}{d^2}\|u\|.
\quad}
\tag{17}
$$

This follows from the same connected creation argument as at the axis, now before choosing the instantaneous fast polarization. The coefficient of each $S_A$ is obtained from a color-Dirac matrix, of norm $C\sqrt N$, followed by $K_e^{-1}$, of norm $C/d$. Summing over $A$ in the square therefore gives an operator-valued quadratic fast-Clifford coefficient matrix of norm at most $CN/d^2$ on color, fixed spin, and slow Clifford space. Passing to the actual fast polarization preserves that operator norm. Subtraction of the vacuum compression by $Q$ leaves only its two-creation part. The creation row from occupation one to two has norm $\sqrt2$, and the vacuum creation column has norm $C\sqrt M$. Their product proves (17) also on vectors entangled with the slow Clifford module. There is no derivative of the polarization in this multiplier argument.

Combining (12), (15), and (17) yields the actual full-row statement

$$
\boxed{
\left\|GW_\chi Q\left(V_4+\frac12\sum_AS_A^2\right)Ju\right\|
\le CN^{-5/6}.
}
\tag{18}
$$

This proves neither a corresponding bound for $Q\mathcal F_b\Omega$ nor one for $QV_c\Omega$. Both vanish at the scalar axis, but the selected moving vacuum is not the physical quadratic vacuum on a general noncommuting background. Their off-axis curvature contribution must be retained.

## Mixed orbit term

Let $\mathbf M=(M_A)_A$ be the reconstructed momentum column. The accepted input estimate and complete adjoint response give

$$
\|\mathbf MJu\|\le CN^{-1/12},\qquad
\phi_v=W_\chi^*Cv,\qquad
\|\phi_v\|\le Cd^{-1/2}\delta\|v\|.
\tag{19}
$$

The physical orbit-spin column has operator norm $Ct$. Since each $S_A$ is symmetric and commutes with $M_A$, the actual order gives

$$
\begin{aligned}
\left|\left\langle v,GW_\chi\sum_AS_AM_AJu\right\rangle\right|
&=\left|\left\langle(S_A\phi_v)_A,\mathbf MJu\right\rangle\right|\\
&\le Ct\,d^{-1/2}\delta\,N^{-1/12}\|v\|.
\end{aligned}
\tag{20}
$$

Only values near the compact source support occur; a physical slow cutoff equal to one there makes this localization literal and commutes with $S_A$. Thus

$$
\boxed{\quad
\left\|GW_\chi\sum_AS_AM_AJu\right\|
\le C\delta^2N^{-1/12}
=CN^{-7/12}.
\quad}
\tag{21}
$$

This uses the complete response, requires no slow derivative of $v$, and imposes no additional low-charge condition on $u$. It does not estimate the separate term $\sum_AS_AL_AJu$.

## Moving derivative intertwiner

The remaining leading derivative response has an exact identity that retains the slow operator inside the denominator. Use the completed moving fields and put

$$
\widehat s=J^*sJ,\qquad
\mathcal A_k=J^*\partial_kJ,\qquad
K=\{E,S\}.
\tag{22}
$$

Here $\mathcal A_k$ is imaginary scalar; it differs by a factor of $i$ from the real Berry convention in the compression note. Define

$$
\mathcal L_h=SD_h-D_h\widehat s.
\tag{23}
$$

The slow derivatives of a test coefficient cancel exactly in (23). On the common core,

$$
\boxed{\quad
\mathcal L_h
=-i\sum_k a_k^s\left(Q\partial_kD_h-D_h\mathcal A_k\right).
\quad}
\tag{24}
$$

Thus $\mathcal L_h$ is a multiplication column containing the actual second derivative of the moving vacuum. This is an intertwiner identity for the complete slow charge; its child curvature commutes with the fast-even scalar column $D_h$ and cancels from (24), rather than being bounded or set to zero.

Multiplying (23) once more by $S$ gives

$$
S^2D_h-D_h\widehat s^2=S\mathcal L_h+\mathcal L_h\widehat s.
\tag{25}
$$

Also differentiation of $E^2J=0$ gives

$$
E^2D_h=-Q(\partial_hE^2)J.
\tag{26}
$$

Take $d$ to be the fixed reference separation of the chart, and set

$$
\begin{aligned}
\Lambda&=\widehat s^2+2d,\\
\mathcal F_h
&=(E^2-2d)D_h+S\mathcal L_h+\mathcal L_h\widehat s+KD_h.
\end{aligned}
\tag{27}
$$

Since $B^2=E^2+S^2+K$, equations (25)–(27) imply

$$
\boxed{
B^2D_h=D_h\Lambda+\mathcal F_h,
\qquad
R^2D_h=D_h\Lambda^{-1}-R^2\mathcal F_h\Lambda^{-1}.
}
\tag{28}
$$

The second formula is the common-core resolvent intertwiner, with the ordered compositions extended only when their indicated graph or form maps are controlled. It contains the true $R$. No coefficient is frozen and no cutoff is moved through an inverse. If one inserts a multiplier $\eta$ into the column, its exact additional defect is $[B^2,\eta]D_h$; this term cannot be silently dropped.

Equation (28) isolates two substantive issues. At the scalar axis, $E^2D_h=2dD_h$. Off-axis, $(E^2-2d)D_h$ is a genuine matrix-valued two-excitation energy defect. Analyticity on a fixed tube only gives a fixed-small-fraction perturbation of $2dD_h$, not a new negative power of $N$. A scalar replacement of the energy is therefore insufficient.

Moreover, even the first term on the right of (28) has the slow resolvent $\Lambda^{-1}$ between the connected coefficient and the input derivative. For example its axial coefficient involves

$$
\sum_h\omega_h a_h^s\Lambda^{-1}p_hu.
\tag{29}
$$

The frozen kinetic Clifford estimate does not apply to (29) by replacing $\Lambda^{-1}$ by its scalar norm. The child Yukawa and Gauss terms in $\widehat s^2$ need not commute with the individual $a_h^s$. Their actual commutators must be retained. Positivity of the inverse graph alone supplies no cancellation here.

A precise conditional gain is visible in the other defects. If the operator-column estimate

$$
\left\|\sum_h\mathcal L_hg_h\right\|_{X_k}
\le C_k\frac td\|g\|_{\ell^2_*}
\tag{30}
$$

is established with the completed coefficient and cutoff control needed in (28), then the $S\mathcal L$, $\mathcal L\widehat s$, and $KD$ terms after the leading even row have allowance

$$
C\frac{t^2}{d^{5/2}}\|p_*u\|
=O(N^{-7/12}).
\tag{31}
$$

Indeed $\|G_0\chi_1R^2S\|\le C\delta$, $\|G_0\chi_1R^2\|\le Ct/d$, $\|\Lambda^{-1}\|\le(2d)^{-1}$, $\|\widehat s\Lambda^{-1}\|\le Cd^{-1/2}$, and the established finite-weight bound for $K$ has size $t\sqrt d$. The Gram estimate (4) treats the $D$ factor. Equation (30) is not proved here: a scalar-covector bound would not suffice, because its coefficient contains slow Clifford matrices and must act on arbitrary slow-Hilbert-space-valued columns. Equations (28)–(31) state a concrete remaining transport route, not a completed BFSS estimate.

## Remaining column

Combining the completed metric theorem with (11), (18), and (21) removes the full reconstructed metric, the quartic and orbit-square multipliers, the mixed $SM$ term, and the two Schur corrections to the vacuum first derivative from the target obstruction. All removed terms are below $N^{-1/2}$ under (2).

The remaining actual nonmetric response still contains the leading vacuum first derivative, its Laplacian coefficient, $\mathcal F_b\Omega$, the ordered $\{L_A,M_A\}$ contribution, $V_c\Omega$, and $Y_z+\sum_AS_AL_A$. The last odd column retains both of its Schur corrections. Their combination must account for the noncommuting child curvature and for the slow propagation in (29). Neither the scalar-axis frozen coefficient, whose old isotropy statement is superseded by [the sea-sign correction](binary-cubic-charge-factorization.md#sea-sign), nor the positive moving graph supplies that combination. No complete target lift, compact-child probability theorem, or exact positive spectral atom follows from the partial closures above.
