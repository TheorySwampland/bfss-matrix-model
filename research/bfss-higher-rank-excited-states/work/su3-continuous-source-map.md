# SU(3) continuous source map

Date: 2026-10-12. Status: new unrestricted local graph estimate, actual complementary reconstruction, and source decomposition for the $2+1$ channel. The internal low-type continuum is allowed. The bulk charge source has the same five-half-power weight as in the high-superspin argument; the surviving obstruction is the retained internal cutoff transport. A stronger full-radius LAP for the decoupled continuous child is also deduced below. These deductions are not independently reviewed and do not establish a low-superspin first-moment theorem or a higher-rank eigenvalue.

The input is the actual [covariant diagonal and charge block](covariant-channel-diagonal-form.md), the whole-space annular complementary gap and source equation in [threshold complement reconstruction](threshold-complement-reconstruction.md), the global extraction in [weighted covariant charge defect](weighted-covariant-charge-defect.md), and the [SU(2) continuous-channel LAP](su2-continuous-channel.md). The local two-sided consequence is the comparison of [threshold local Schur comparison](threshold-local-schur-comparison.md), now with a different justification of its retained graph estimates. The [threshold Green source](threshold-green-source.md) tests a positive internal eigenvector; that point-channel construction does not control the continuous-child cutoff term considered here.

## Local graph without angular coercivity

Let $B$ be the physical internal SU(2) tuple, $y$ the outer center, and

$$
b=\langle B\rangle,\qquad r=\langle y\rangle,\qquad
\rho_s=(1+|B|^2+|y|^2)^{1/2},\qquad
K=H_2-\tfrac12\Delta_y=S_\alpha^2.
\tag{1}
$$

Use a fixed small $2+1$ tube. On a slow annulus its support satisfies $r\asymp R$ and $|B|\le\delta R$. The internal Hamiltonian has the physical form $T_B+V_{4,B}+V_{F,B}$, with $\|V_{F,B}(B)\|\le C|B|$. Hence every supported slow form vector obeys

$$
\boxed{
\|\nabla_{B,y}f\|^2+\|\mathcal C(B)f\|^2
\le Cq_K[f]+CR\|f\|^2,
\qquad
\mathcal C^*\mathcal C=\sum_{i<j}|[B_i,B_j]|^2.
}
\tag{2}
$$

This is a local estimate with a radius-dependent mass term. It makes no false claim that $T_B+V_{4,B}$ is globally bounded by $H_2+1$ on its continuous spectral subspace.

For the exact compactly cut fast embedding $J$, write the charge blocks as

$$
D_R=\begin{pmatrix}A_R&U_R\\B_R&C_R\end{pmatrix}.
\tag{3}
$$

The uncoerced retained bounds of the covariant diagonal note are

$$
\begin{aligned}
\|(A_R-S_\alpha)f\|
&\le CR^{-3}\bigl(\|\nabla f\|+\|\mathcal C f\|\bigr)+CR^{-5/2}\|f\|,\\
\|B_Rf\|
&\le CR^{-3/2}\bigl(\|\nabla f\|+\|\mathcal C f\|\bigr)+CR^{-1}\|f\|.
\end{aligned}
\tag{4}
$$

Substitution of (2) leaves exactly the previously useful scales:

$$
\boxed{
\begin{aligned}
\|(A_R-S_\alpha)f\|
&\le CR^{-3}q_K[f]^{1/2}+CR^{-5/2}\|f\|,\\
\|B_Rf\|
&\le CR^{-3/2}q_K[f]^{1/2}+CR^{-1}\|f\|,\\
\|A_Rf\|&\le C\bigl(q_K[f]+\|f\|^2\bigr)^{1/2}.
\end{aligned}
}
\tag{5}
$$

Indeed, the added $R^{1/2}\|f\|$ in (2) is multiplied by $R^{-3}$ in the diagonal and by $R^{-3/2}$ off the diagonal. The resulting powers are precisely $R^{-5/2}$ and $R^{-1}$. No ordinary-type, superspin, or internal spectral restriction occurs in (2)–(5).

The actual complementary estimates already hold on the whole annular physical input space:

$$
\begin{aligned}
\|U_Rw\|&\le C\left(R^{-3/2}q_3[w]^{1/2}+R^{-1}\|w\|\right),\\
q_3[w]&\ge cR\|w\|^2\qquad(P_fw=0).
\end{aligned}
\tag{6}
$$

For every fixed energy ceiling, these give $L_{0,R}-E\ge c_gR$ outside a fixed inner radius. Consequently the collar argument and exact Schur identity in the local comparison note apply to interior-supported low-type tests as well, proving

$$
\left|\mathfrak f_{E,R}[f]-q_K[f]+E\|f\|^2\right|
\le C_E\left(R^{-3}q_K[f]+R^{-5/2}q_K[f]^{1/2}\|f\|+R^{-3}\|f\|^2\right).
\tag{7}
$$

Equation (7) remains local. For SU(3), the complement of a single $2+1$ channel in the entire physical exterior contains another open scalar channel in the regular three-singleton region. It therefore cannot acquire a global growing gap merely by the exterior construction used for SU(2).

## Actual complementary reconstruction

Let $H_3\psi=E\psi$, $0<E\le E_{\max}$, with arbitrary angular support. Keep a finite normalized-charge orbit $\{\zeta_I\}$ and assume, for a fixed $a\ge0$,

$$
\mathcal M_a^2=\sum_I\|\langle X\rangle^a\zeta_I\|^2<\infty.
\tag{8}
$$

At $a=0$ this holds automatically. Use the same globally compatible covariant fast section on every annulus and define

$$
f_I=L\zeta_I=J^*\tau\zeta_I,\qquad
g_I=(1-JJ^*)\tau\zeta_I.
\tag{9}
$$

The exact density pullback is included. The cutoff $\tau$ has inner radial, internal conic, and fast conic factors and no outer radial factor. Choose an enlarged cutoff $\tau_+$ equal to one near its support and derivative support, within the same covariant-line neighborhood; $f_{+,I}$ and $g_{+,I}$ use the same $J$.

The global extraction graph bound is valid for arbitrary physical form vectors. Multiplying an eigenvector by bounded truncations of a center weight, extended to an invariant ambient weight constant along the extraction fibers, gives

$$
\sum_RR^{2a}\left(q_K[\beta_Rf_I]+\|\beta_Rf_I\|^2\right)
\le C_{a,E_{\max}}\mathcal M_a^2.
\tag{10}
$$

This uses the physical eigenfunction localization identity and $[Q_\alpha,w]$ only; no internal unweighted kinetic expectation or internal position moment is used.

For $u_R=\beta_R\tau\zeta_I$, the exact complementary equation is

$$
q_3(u_R,z)-E\langle u_R,z\rangle
=\langle[Q_\alpha,\beta_R\tau]\zeta_I,Q_\alpha z\rangle
-\langle Q_\alpha\zeta_I,[Q_\alpha,\beta_R\tau]z\rangle.
\tag{11}
$$

Its derivatives have size $C/R$, including those on the internal conic boundary. Testing with $(L_{0,R}-E)^{-1/2}v$ gives the same form-dual source bound as in the reconstruction note:

$$
\|b_R\|\le C_E\left(R^{-1}n_R^++R^{-3/2}d_R^+\right).
\tag{12}
$$

Together with (5)–(6), the Schur minimizer formula and its exact difference from the actual complement prove

$$
R^3\|g_{I,R}\|^2+R^2q_3[g_{I,R}]
\le C_E\left(R^{-1}q_K[f_{I,R}]+\|f_{I,R}\|^2
+(n_R^+)^2+R^{-1}(d_R^+)^2\right).
\tag{13}
$$

The support enlargements have bounded overlap, and each charge image is $\sqrt E$ times another orbit vector. Summing (13) with (10) gives the unrestricted conclusion

$$
\boxed{
\|r^{a+3/2}g_I\|+
\|r^{a+1}g_I\|_{D(H_3^{1/2})}
\le C_{a,E_{\max}}\mathcal M_a.
}
\tag{14}
$$

The same estimate holds for $g_{+,I}$. The second term is justified by bounded weights, the charge product rule, and closedness. In particular, proving (14) requires no decay on the internal cutoff boundary: its unknown mass enters (12) at the permissible unweighted scale.

## Bulk source and exact moving cutoff

The actual global charge defect is

$$
F_\alpha\zeta_I
=(S_\alpha-A_\alpha)f_I-U_\alpha g_I
+J^*[Q_\alpha,\tau]\zeta_I.
\tag{15}
$$

Equations (5), (10), and (14) imply

$$
\boxed{
\|r^{a+5/2}\bigl((S_\alpha-A_\alpha)f_I-U_\alpha g_I\bigr)\|
\le C_{a,E_{\max}}\mathcal M_a.
}
\tag{16}
$$

For the diagonal term, the annular commutator is $[S_\alpha-A_\alpha,\beta_R]=O(R^{-4})$, since its first-order coefficient is $O(R^{-3})$. For the complementary term the estimate is

$$
\sum_RR^{2a+5}\|U_\alpha g_{I,R}\|^2
\le C\sum_R\left(R^{2a+2}q_3[g_{I,R}]+R^{2a+3}\|g_{I,R}\|^2\right).
\tag{17}
$$

The commutator with $\beta_R$ is bounded by $CR^{-1}\|g_I\|$ and is paid by the second sum. Thus (16) concerns the actual global bulk term, rather than unrelated annular minimizers.

The inner radial source is compact. The fast conic boundary is transversely quartic and has all required moments for an actual eigenfunction. It may also be eliminated from the extracted source by the following nested choice: take the fast factor of $\tau$ identically one on a neighborhood of the entire compact fast support of $J$ and its first derivatives. Then its derivative has disjoint support from the extracting bra. This is a geometric choice of support, not an assumption about an off-diagonal principal symbol.

The internal cutoff is different. Write its slow factor as

$$
\vartheta(B,y)=\vartheta_0(|B|^2/|y|^2),
\qquad
\operatorname{supp}d\vartheta\subset
\mathcal S:=\{\delta_1\le |B|/|y|\le\delta_2\},
\qquad |d\vartheta|\le C/r.
\tag{18}
$$

With the nested fast choice above, scalar multiplication intertwines the embedding exactly on its support. Therefore

$$
\boxed{J^*[Q_\alpha,\vartheta]J=[A_\alpha,\vartheta].}
\tag{19}
$$

This identity follows by applying $Q_\alpha$ to $J(\vartheta f)=\vartheta Jf$ and subtracting the reversed product. It includes the exact slice density and every fast contribution. The known first-order coefficient of $A_\alpha-S_\alpha$ then gives

$$
[A_\alpha,\vartheta]
=[S_\alpha,\vartheta]+O(r^{-4})\mathbf1_{\mathcal S}.
\tag{20}
$$

On the derivative support use $\tau_+\zeta_I=Jf_{+,I}+g_{+,I}$. The discarded source is bounded by

$$
\|r^{a+5/2}J^*[Q_\alpha,\vartheta]g_{+,I}\|
\le C\|r^{a+3/2}\mathbf1_{\mathcal S}g_{+,I}\|
\le C\mathcal M_a.
\tag{21}
$$

The $O(r^{-4})f_{+,I}$ error in (20) is smaller still. Absorbing it and the inner/fast terms into $F_{\alpha,I}^{\mathrm{bulk}}$ proves the exact source decomposition

$$
\boxed{
\begin{aligned}
F_\alpha\zeta_I
&=F_{\alpha,I}^{\mathrm{bulk}}+[S_\alpha,\vartheta]f_{+,I},\\
\|r^{a+5/2}F_{\alpha,I}^{\mathrm{bulk}}\|
&\le C_{a,E_{\max}}\mathcal M_a,\\
\|r^{a+1}[S_\alpha,\vartheta]f_{+,I}\|
&\le C_{a,E_{\max}}\mathcal M_a.
\end{aligned}
}
\tag{22}
$$

The notation in (22) suppresses the harmless fixed inner radial factor; its derivative is already included in the bulk term. No equality between a projected fast Clifford coefficient and a slow coefficient was guessed: (19) proves the needed statement.

The leading cutoff size is real. Since $S_\alpha^2$ has scalar principal part $-\Delta_{B,y}/2$, its principal symbol satisfies the Clifford norm identity

$$
\|[S_\alpha,\vartheta](B,y)v\|^2
=\tfrac12|d\vartheta(B,y)|^2\|v\|^2.
\tag{23}
$$

On a subregion of a nontrivial transition, $|d\vartheta|\ge c/r$. Thus no extra inverse radius can be obtained from its coefficient norm alone.

## Continuous resolvent with one full radius

Let $P_c=1-P_{\mathrm{pp}}(H_2)$, and extend the reduced decoupled resolvent by zero to the ambient slow Hilbert space:

$$
R_c(z)=P_c(K-z)^{-1}P_c.
\tag{24}
$$

The weights need not preserve $P_c\mathcal H$. For $E\in[E_{\min},E_{\max}]\Subset(0,\infty)$ the continuous-channel note proves a low/high internal spectral decomposition $1=\chi_\ell(H_2)+\chi_h(H_2)$ satisfying, for $s>1/2$,

$$
\begin{aligned}
\|r^{-s}\chi_\ell(H_2)R_c(E+i\epsilon)r^{-s}\|&\le C,\\
\|b^{-s}\chi_h(H_2)R_c(E+i\epsilon)b^{-s}\|&\le C.
\end{aligned}
\tag{25}
$$

The second estimate is first proved for $s\le1$, with larger exponents added afterwards. These two statements imply more than the product-weight estimate. Put $W=\rho_s^{-s}$ and

$$
M_y=Wr^s,\qquad M_B=Wb^s,
\qquad \|M_y\|,\|M_B\|\le1.
$$

Then the literal sandwich identity is

$$
\begin{aligned}
WR_c(z)W
={}&M_y\bigl[r^{-s}\chi_\ell(H_2)R_c(z)r^{-s}\bigr]M_y\\
&+M_B\bigl[b^{-s}\chi_h(H_2)R_c(z)b^{-s}\bigr]M_B.
\end{aligned}
\tag{26}
$$

No commutation of $W$ with an internal spectral projection occurs. It follows that

$$
\boxed{
\sup_{\substack{E\in[E_{\min},E_{\max}]\\0<|\epsilon|\le1}}
\|\rho_s^{-s}R_c(E+i\epsilon)\rho_s^{-s}\|<\infty,
\qquad s>\tfrac12.
}
\tag{27}
$$

The notation $\rho_s$ denotes the slow spatial radius from (1), independently of the exponent $s$. Boundary values inherit those in (25). This estimate includes the internal zero-energy strip and removes the unnecessary double position-weight cost on $|B|\asymp|y|$.

For comparison, the dual product weight applied directly to the cutoff in (22) requires

$$
\|b^{s_B}r^{s_y}[S_\alpha,\vartheta]f_+\|^2
\le C\int_{\mathcal S}r^{2(s_B+s_y-1)}|f_+|^2,
\qquad s_B,s_y>\tfrac12.
\tag{28}
$$

This asks for a positive shell moment. The full-radius estimate (27) avoids that source-space requirement: for $1/2<s<1$,

$$
\boxed{
\|\rho_s^s[S_\alpha,\vartheta]f_+\|
\le CR_0^{s-1}\|\mathbf1_{\mathcal S}f_+\|.
}
\tag{29}
$$

The corresponding Hamiltonian source is handled as a charge-form source. In particular $[K,\vartheta]=S_\alpha[S_\alpha,\vartheta]+[S_\alpha,\vartheta]S_\alpha$ in forms. Alternatively, the exact physical source identity is

$$
(K-E)f_I=S_\alpha F_\alpha\zeta_I+F_\alpha Q_\alpha\zeta_I.
\tag{30}
$$

The negative resolvent regularizers $(1+K)^{-1}$ and $S_\alpha(1+K)^{-1}$ preserve full-radius weights of exponents $0\le s\le1$, by the bounded commutator $[S_\alpha,\rho_s]$ and the charge resolvent formulas. Thus (29) gives an actual admissible regularized source for (27). The projection $P_c$ stays inside $R_c$; no weighted bound on $P_c$ is assumed.

## Exact first-moment obstruction

The source entrance in (29) is not a positive output moment. The LAP maps a positively weighted source to a negatively weighted solution. Nor does (29) make the cutoff a small perturbation between the two LAP spaces: as a multiplication coefficient between $L^2_{-s}$ and $L^2_s$, it has weight $r^{2s-1}$ on $\mathcal S$, which grows for every $s>1/2$.

The direct first-center-moment route uses the established threshold-uniform division estimate for every nonnegative internal operator, including the entire continuous child. With

$$
G_I=(1+K)^{-1}(K-E)f_I,
$$

its sufficient source norm is

$$
\|r^{1/2}f_I\|\le C(1+E)\|r^{5/2}G_I\|.
\tag{31}
$$

Center-weight preservation of the regularizers in (30) holds over all of $\sigma(H_2)\subset[0,\infty)$, without internal coercivity. The bulk part of (22) therefore has the required weight already at $a=0$. The remaining source bound is exactly

$$
\|r^{5/2}[S_\alpha,\vartheta]f_{+,I}\|
\le C\|r^{3/2}\mathbf1_{\mathcal S}f_{+,I}\|.
\tag{32}
$$

On a transition subregion where $|d\vartheta|\ge c/r$, (23) gives the reverse comparison as well. Thus the current coefficient estimate requires a three-half-power $L^2$ boundary weight, not merely the desired half-power moment. In the high-superspin proof this was supplied by vanishing of the regular three-singleton scalar coefficient and the resulting growing-gap iteration. That vanishing is unavailable in the low-type region.

Neither $L^2$ nor the unweighted channel charge form supplies (32). Actual scalar SU(2) valley packets can be placed at $|B|\asymp\delta R$, with uniformly bounded internal form norm, and multiplied by outer packets at $|y|\asymp R$ with bounded free form norm. They lie in the transition region and have no uniform positive radius moment. Disjoint dyadic packets with square-summable coefficients give the corresponding failure of any fixed positive-moment bound from these norms alone. This is a statement about available form estimates, not a counterexample consisting of SU(3) eigenvectors.

Shrinking the tube does not improve this elementary cutoff calculation. For $|B|\asymp r^\alpha$, $0<\alpha<1$, its internal derivative has size $r^{-\alpha}$, and the product-source exponent becomes $s_y+\alpha(s_B-1)$. For $1/2<s_B<1$ it is minimized at $\alpha=1$, so shrinking makes the product requirement worse. The associated center division also has less than one source power available from the cutoff.

The result is therefore a precise separation. The actual low-type complementary component and every bulk source term have the same useful weights as in the high-type argument. The continuous child admits a full-radius LAP and the retained cutoff source enters its dual space. A first spatial moment still needs a mechanism for the leading transport term $[S_\alpha,\vartheta]f_+$, most naturally an exact compatibility or cancellation with the neighboring regular three-singleton extraction. An estimate on an isolated tube or a local Schur minimizer cannot supply that compatibility.
