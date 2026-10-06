# Pinned cross operator response

The actual Yukawa coupling across a fixed \(\mathfrak{su}(n)\) color cut admits two quantitative controls. Its ambient CAR norm has an explicit boundary-size mass bound. More strongly, its restriction as a quadratic form to full singlets is exactly a fraction \(c=3k(n^2-1)/[N(N^2-1)]\) of the full Yukawa operator. Removing that coupling from the pinned physical form therefore reduces one global Yukawa coefficient. Bosonic inversion and Gibbs variation give a nonnegative shared budget for the change of pinned free energy and the relative entropy of the corresponding true mean-force references. The budget divided by \(n^2-1\) is \(O_{m,I,\kappa}(k/N)\), with explicit constants below.

The original Gaussian label law remains in this estimate. A second recorded-state estimate retains the new reference label divergence and has normalized cost \(O(n^{-2})+O(\alpha k/N)\). Neither result replaces a physical marginal by a lower-rank Gibbs state. The surviving quartic coupling and the physical Gauss constraint remain present.

The complete [next task](pinned-rank-next-task18.md) was read. The completed [pinning theorem](../work/gaussian-pinned-gibbs.md), [operator normalization](../work/operator-review.md#clifford-check), and [corner flow](../work/corner-coupling-flow.md) are inputs. No frozen source is edited.

## Exact color split

Set \(N=n+k\), \(d=N^2-1\), \(d_n=n^2-1\), \(x=n/N\), and \(\alpha=d_n/d\). Decompose the real traceless Hermitian color space as

\[
\mathfrak{su}(N)=\mathfrak h\oplus\mathfrak b,\qquad
\mathfrak h=\mathfrak{su}(n),\qquad
\mathfrak b=\mathfrak b_0\oplus\mathfrak y,
\qquad \dim_{\mathbb R}\mathfrak y=2nk.
\tag{1}
\]

Here \(\mathfrak b_0\) consists of the lower traceless block and the relative diagonal generator, while \(\mathfrak y\) is the off-diagonal rectangular block. Write \(X_I=A_I+Z_I\), with \(A_I=P_{\mathfrak h}X_I\), \(Z_I=P_{\mathfrak b}X_I\), and \(Y_I=P_{\mathfrak y}X_I\). All coordinates in this section use the original rank-\(N\) normalization, before the corner dilation. Define \(|A|^2=\sum_I\operatorname{Tr}A_I^2\), and similarly for \(Y\).

Let \(F_{\mathfrak h}(A)\) use only corner fermions and corner bosons, and let \(F_{\mathfrak b}(Z)\) use only boundary fermions and boundary bosons. The complete coupling is

\[
\mathcal C_Y
 :=F_N-F_{\mathfrak h}(A)-F_{\mathfrak b}(Z)
 =F_{\mathfrak h\mathfrak b}(Y)+F_{\mathfrak b\mathfrak b}(A).
\tag{2}
\]

This follows from \([\mathfrak h,\mathfrak h]\subset\mathfrak h\), \([\mathfrak h,\mathfrak b_0]=0\), and \([\mathfrak h,\mathfrak y]\subset\mathfrak y\). In particular \(F_{\mathfrak h\mathfrak b}\) depends only on off-diagonal bosons, while \(F_{\mathfrak b\mathfrak b}(A)\) is a genuine boundary-fermion operator depending on the corner background.

## CAR estimate

Use the real skew one-particle matrix \(M(X)_{a\mu,b\nu}=f^{abc}x_I^c\Gamma^I_{\mu\nu}\), so \(F=(i/2)\psi^TM\psi\). The problem's normalization gives \(\|F\|=\tfrac14\operatorname{Tr}|M|\). With \(B=P_{\mathfrak h}M(Y)P_{\mathfrak b}\),

\[
\begin{aligned}
\|B\|_{\rm HS}^2&=16\frac{d_n}{n}|Y|^2,
&\operatorname{rank}B&\le16\min(d_n,2nk),\\
\|P_{\mathfrak b}M(A)P_{\mathfrak b}\|_{\rm HS}^2&=32k|A|^2,
&\operatorname{rank}(P_{\mathfrak b}M(A)P_{\mathfrak b})&\le32nk.
\end{aligned}
\tag{3}
\]

Indeed, \(\sum_{a\in\mathfrak h}\|[t^a,Y]\|_{\rm HS}^2=(d_n/n)\|Y\|_{\rm HS}^2\), by the fundamental Casimir in the normalization \(\operatorname{Tr}t^at^b=\delta_{ab}\). Also \(\operatorname{Tr}_{\mathfrak y}(\operatorname{ad}_A^*\operatorname{ad}_A)=2k\operatorname{Tr}A^2\). The gamma trace gives the factor sixteen and removes mixed flavor terms. The rectangular coupling has the full skew matrix \(\left(\begin{smallmatrix}0&B\\-B^T&0\end{smallmatrix}\right)\), whose absolute trace is \(2\|B\|_1\). Therefore

\[
\begin{aligned}
\|F_{\mathfrak h\mathfrak b}(Y)\|
&\le8\sqrt{\frac{d_n}{n}\min(d_n,2nk)}\,|Y|,\\
\|F_{\mathfrak b\mathfrak b}(A)\|
&\le8k\sqrt n\,|A|.
\end{aligned}
\tag{4}
\]

The second coefficient is sharp within the actual BFSS matrix algebra. On the realification of the rectangular color space, \(\|F_{\mathfrak b\mathfrak b}(A)\|=(k/2)\operatorname{Tr}_{16n}|\sum_I\Gamma^I\otimes A_I|\). Commuting traceless \(A_I\) whose joint eigenvalue vectors all have equal length saturate (4). Thus the boundary-fermion term survives even when the off-diagonal bosonic coordinates vanish.

For every \(\delta>0\), a scalar Young inequality gives the ambient multiplication-form estimate

\[
\begin{aligned}
|\mathcal C_Y|
&\le\delta M_N+
\frac{32}{\delta Nm^2}
\left[nk^2+\frac{d_n}{n}\min(d_n,2nk)\right]I\\
&\le\delta M_N+\frac{64nk}{\delta m^2}I.
\end{aligned}
\tag{5}
\]

Here \(M_N=Nm^2R^2/2\). For the last inequality use the bracket bound \(nk^2+2kd_n\le nk(k+2n)\le2Nnk\). This controls the actual operator rather than a scalar fermion-vacuum energy. It retains all fermions and does not require independence of the two sides.

## Full-singlet compression

There is a stronger identity on the physical space. Let \(P_N\) project onto full \(SU(N)\) singlets and put

\[
r=\frac{k d_n}{N d}=\alpha(1-x),\qquad
c=3r,\qquad 0<c\le\frac49.
\tag{6}
\]

Haar averaging an invariant matrix element of a color tensor antisymmetric in its two fermion slots leaves only the invariant tensor \(f^{abc}\). The symmetric invariant tensor has zero contraction with the symmetric gamma matrix and the antisymmetric CAR bilinear. The full squared \(f\)-norm is \(2Nd\). Restricting the boson index to \(\mathfrak h\) and both fermion indices to \(\mathfrak b\) gives \(2kd_n\), since the unrestricted sum for a fixed corner index is \(2N\) and its all-corner contribution is \(2n\). The two possible placements of one corner fermion give \(4kd_n\). Hence, as quadratic-form identities on singlets,

\[
\begin{aligned}
P_NF_{\mathfrak b\mathfrak b}(A)P_N&=rF_N|_{\rm phys},\\
P_NF_{\mathfrak h\mathfrak b}(Y)P_N&=2rF_N|_{\rm phys},\\
P_N\mathcal C_YP_N&=cF_N|_{\rm phys}.
\end{aligned}
\tag{7}
\]

The bound on \(c\) follows from \(\alpha\le x^2\) and \(\max_{0\le x\le1}3x^2(1-x)=4/9\). Multiplication by any gauge-invariant function of \(Q\) preserves (7), so the same identity holds in every original Gaussian branch and every pinned physical reference. It does not require those branches to be thermal.

For example the global CAR estimate gives the explicit Gram-controlled physical form bound

\[
\pm P_N\mathcal C_YP_N
\le\frac{12\sqrt2\,k d_n}{\sqrt d}
\sqrt{\operatorname{tr}Q}\,I_{\rm phys}.
\tag{8}
\]

This uses \(\|F_N(X)\|\le\sqrt{32Nd}\,R\) and \(R^2=N\operatorname{tr}Q\). The exact compressed identity is stronger than treating the two ambient bounds in (4) separately. It concerns the restriction of a form to singlets, not a pointwise identity before projection.

## Pinned coupling removal

Keep the completed pin \(U_j=\kappa N^2\|Q-C_j\|^2\) and set \(\eta=1-c\in[5/9,1)\). On the original full physical space define

\[
\begin{gathered}
H_{j,\eta}=T_N+V_N+M_N+\eta F_N+U_j,\qquad
Z_{j,\eta}=\operatorname{Tr}_{\rm phys}e^{-\beta H_{j,\eta}},\\
f_{j,\eta}=\log Z_{j,\eta},\qquad
\Gamma_{j,\eta}=e^{-\beta H_{j,\eta}}/Z_{j,\eta}.
\end{gathered}
\tag{9}
\]

Equation (7) identifies this with the closed form obtained by deleting exactly \(\mathcal C_Y\) and restricting to full singlets. This is not the operation \(\operatorname{Tr}(P_Ne^{-\beta(H+U_j-\mathcal C_Y)}P_N)\) on an ambient deleted operator. Projection and exponentiation are not interchanged. The bosonic quartic coupling and the complete Gauss constraint remain in (9).

For \(|\eta|\le1\), the physical massless positivity and bosonic inversion give \(H_{j,\eta}\ge M_N+U_j\). Heat finiteness follows from the stronger coercive estimate

\[
H_{j,\eta}
\ge T_N+V_N+\frac12M_N+U_j-\frac{32d}{m^2}.
\tag{10}
\]

Thus all these operators have finite positive heat traces and the same dense form domain. The Gibbs variational expression makes \(f_{j,\eta}\) convex in \(\eta\); bosonic inversion leaves \(Q,U_j,T,V,M\) fixed and sends \(F\) to \(-F\), so this function is even. Consequently \(f_{j,\eta}\le f_{j,1}\) for \(0\le\eta\le1\). A trial with the actual pinned reference \(\Gamma_{j,1}\) gives the complementary bound

\[
0\le f_{j,1}-f_{j,\eta}
\le c\beta\bigl[-\langle F_N\rangle_{\Gamma_{j,1}}\bigr].
\tag{11}
\]

The right side is nonnegative: applying bosonic inversion as a physical trial unitary to \(\Gamma_{j,1}\) shows \(\langle F_N\rangle_{\Gamma_{j,1}}\le0\). No parameter derivative or presumed lower-rank Gibbs state is used.

## Shared reference budget

Use the original center law \(p_j\) throughout this section. Let \(E_j^{\rm pin}=\langle H+U_j\rangle_{\rho_j}\), so \(\sum_jp_jE_j^{\rm pin}=E+e_\epsilon+\overline U\). Convexity in inverse temperature and the original-branch Gibbs trial give

\[
\begin{aligned}
\langle H+U_j\rangle_{\Gamma_{j,1}}
&\le\frac2\beta
\left[\log Z_j^{\rm pin}(\beta/2)-\log Z_j^{\rm pin}(\beta)\right]\\
&\le\frac2\beta\log Z_N^s(\beta/2)+2E_j^{\rm pin}.
\end{aligned}
\tag{12}
\]

Physical positivity gives \(H\ge M_N\). The fixed-mass Yukawa estimate therefore implies \(|F_N|\le H/2+32d/m^2\) as forms on the physical space. With

\[
\mathcal B_Y
:=
c\left[
\bigl(\log Z_N^s(\beta/2)\bigr)_+
+\beta(E+e_\epsilon+\overline U)
+\frac{32\beta d}{m^2}
\right],
\tag{13}
\]

equations (11)–(12) and the exact reference logarithm give one shared bound:

\[
\boxed{
\begin{aligned}
0\le{}&
\sum_jp_jD(\Gamma_{j,1}\Vert\Gamma_{j,\eta})
+\sum_jp_j(f_{j,1}-f_{j,\eta})\\
={}&c\beta\sum_jp_j
\bigl[-\langle F_N\rangle_{\Gamma_{j,1}}\bigr]
\le\mathcal B_Y.
\end{aligned}
}
\tag{14}
\]

In particular, neither contribution spends a second copy of this budget. Relative-entropy monotonicity permits replacing both states in the first sum by their images under any fixed corner-plus-selected-boundary channel, including the prescribed corner dilation. The reference remains its true physical marginal, with its original conditional boundary correlations. Thus (14) is a quantitative estimate for a change of exact mean-force reference.

Countable finiteness precedes these subtractions. Each pinned reference has finite energy and entropy by its heat trace at \(\beta/2\). Equation (12) makes the reference energies summable against the actual \(p_j\), and the physical form bound then makes their absolute Yukawa expectations summable. Every individual reference-change relative entropy is finite. Its exact identity is \(D(\Gamma_{j,1}\Vert\Gamma_{j,\eta})=c\beta[-\langle F\rangle_{\Gamma_{j,1}}]-(f_{j,1}-f_{j,\eta})\). Both terms on the left of (14) are nonnegative, so their sums are finite without cancellation.

Here is an explicit mass-dependent version. If \(\beta_-\le\beta\le\beta_+\), set

\[
\begin{gathered}
C_Z=
8\log2+\frac{16\beta_+}{m^2}
+9\left[-\log\left(2\sinh\frac{\beta_-m}{4\sqrt2}\right)\right]_+,\\
e_0(m)=\frac{27}{4}+\frac{9m^2}{8},
\qquad
C_E=\frac{2C_Z}{\beta_-}+2e_0(m).
\end{gathered}
\tag{15}
\]

The established ambient oscillator bound gives \(\log Z_N^s(\beta/2)\le C_Zd\). The invariant Gaussian trial at frequency two gives \(\log Z_N^s(\beta)\ge-\beta e_0(m)d\); temperature convexity then gives \(E/d\le C_E\). Since \(H\ge M_N\), at \(\epsilon=1/n\) one has \(e_\epsilon/d\le5C_E/(m^2n^2)\). The pin estimate and \(N^2/d\le9/8\) give \(\overline U/d\le2025\kappa/(16n^2)\). Consequently

\[
\boxed{
\frac{\mathcal B_Y}{d_n}
\le3\frac{k}{N}
\left[
C_Z+\beta_+\left(
C_E+\frac{5C_E}{m^2n^2}
+\frac{2025\kappa}{16n^2}
+\frac{32}{m^2}
\right)
\right].
}
\tag{16}
\]

This is uniform over all \(N>n\ge2\). Its constants are explicit and need not stay bounded as \(m\downarrow0\).

## Recorded actual-state comparison

Because \(Z_{j,\eta}\le Z_{j,1}\), the complete sum \(\mathcal Z_\eta=\sum_jZ_{j,\eta}\) is finite. Define its actual label law \(r_{j,\eta}=Z_{j,\eta}/\mathcal Z_\eta\) and reference \(\Xi_\eta=\bigoplus_jr_{j,\eta}\Gamma_{j,\eta}\). Keep \(\Omega=\bigoplus_jp_j\rho_j\) from the original instrument. The new reference logarithm gives

\[
\boxed{
\begin{aligned}
D(\Omega\Vert\Xi_\eta)
&=D(p\Vert r_\eta)+
\sum_jp_jD(\rho_j\Vert\Gamma_{j,\eta})\\
&=\mathfrak D_{\rm pin}
-c\beta F
+\log\frac{\mathcal Z_\eta}{\mathcal Z_1}\\
&\le\mathfrak D_{\rm pin}+c\beta(-F).
\end{aligned}
}
\tag{17}
\]

Here \(F=\langle F_N\rangle_\rho\le0\) follows from bosonic inversion of the original Gibbs state, and the Gaussian multiplication identity gives \(\sum_jp_jF_j=F\). No sign is assigned to individual \(F_j\). Each original branch has finite \(H_{j,\eta}\) energy, its weighted energy is finite, and the same Gibbs lower bound used in the pinning theorem makes \(p_j\log Z_{j,\eta}\) absolutely summable. Thus (17) is finite before subtraction. The label divergence is retained with its changed law \(r_\eta\).

Combining the completed pin estimate with \(H\ge M_N\) yields

\[
\frac{D(\Omega\Vert\Xi_\eta)}{N^2}
\le
\frac{C_{m,I,\kappa}}{n^2}
+3\beta_+\frac{k d_n}{N^3}
\left(\frac{C_E}{2}+\frac{32}{m^2}\right).
\tag{18}
\]

The same bound holds after any fixed channel acting on each recorded physical block. This supplies an actual-state comparison with the true marginal of a reference whose physical form has the full fixed-cut Yukawa coupling removed. It is not a relative-entropy triangle inequality and does not discard the record.

## Remaining estimate

The near-full-rank regime \(k/N\to0\) makes the new mean-force-reference budget (16) subplanar after normalization by \(d_n\). At a fixed nontrivial rank ratio the budget is generally of leading order; narrowing the Gram pin does not insert an extra small factor into \(c\). The ambient CAR estimate also exhibits the boundary-fermion term depending on the corner background, even with zero off-diagonal bosonic coordinate.

These statements concern the actual BFSS color and CAR algebra. They supply a controlled removal of its Yukawa cross term within the full physical form and keep the resulting heat and information changes together. They do not remove the quartic cross potential, factor the physical trace, determine a lower-rank Hamiltonian of mean force, or estimate the complete charged rank defect.

An independent check passed the color Casimir identities, CAR factors, exact singlet coefficients, parity-convexity argument, shared reference budget, countable finiteness, and recorded-state signs. The distinction between restricting the deleted form and projecting its ambient exponential is essential and is retained above.
