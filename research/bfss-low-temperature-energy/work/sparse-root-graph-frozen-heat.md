# Sparse root graph frozen heat comparison

## Result and boundary

A complete occupation and heat estimate holds for the surviving translated graph operator on its frozen diagonal-normal fast fiber. The estimate includes the actual A-dependent fast curl, perpendicular leakage, slow-output quadratic curvature, the full even Yukawa, paired half-Yukawa, and chain-rule fermionic term. It also absorbs the frequency-weighted kinetic penalty from the completed translation. No upper bound on fast frequencies or total diagonal spread is needed.

The main result is a same-rank heat comparison on all fast bosonic states and the complete slow and fast Clifford module. An optional upper bound on each actual slow-edge diagonal gap makes its remaining slow fermion factor explicitly subplanar. The result is a frozen normal-fiber theorem. It does not perform the longitudinal Gauss reduction, construct a physical moving normal chart, or estimate the new connections from B-dependent oscillator and fermion diagonalization.

The [entry](../ENTRY.md) and [problem](../input/problem.md) remain the objective. The completed [graph form](sparse-root-graph-form.md) and [leakage translation](sparse-root-graph-shift.md) are frozen inputs. New ingredients are the independently checked [bosonic estimate](../msg/live-graph-heat-boson18.md) and [fermionic estimate](../msg/live-graph-heat-fermion18.md). This source promotes the [reviewed response](../msg/live-graph-heat-response18.md) without changing any mathematical display. The [independent review](sparse-root-graph-frozen-heat-review.md) records a pass for all 23 numbered displays; the physical scope remains the frozen normal fiber stated above.

## Actual frozen fiber

Use the fixed graph and variable slow tuple `B=D+A` of the completed source, with maximum degree `Delta`, common-neighbor count `mu`, and cap

\[
 s_i^A=\sum_{I,j}|(A_I)_{ij}|^2\le\sigma^2,
 \qquad \omega_{ij}=|d_i-d_j|\ge r>0\quad(ij\text{ fast}).
\tag{1}
\]

Fix `B` as a parameter. Let `f` be the number of unordered fast pairs and `d_S=N−1+2|E|`. The real diagonal-normal fast space is

\[
\mathcal Y_D=\{Y:\ FY=Y,\ d_{ij}\cdot Y_{ij}=0\},
\qquad n=\dim_{\mathbb R}\mathcal Y_D=16f.
\tag{2}
\]

The full Clifford space remains `F_S graded-tensor F_F`, with dimensions `2^{8d_S}` and `2^n`. No fermion is removed with the two longitudinal real bosonic coordinates of a root pair. Their physical Gauss implementation remains a separate problem.

Write `s=Y_0(B)` for the completed Hermitian translation, and `Y=Z−s`. At this fixed `B`, both `s` and `Z` belong to `mathcal Y_D`. Let `mathcal D_B` be any open Dirichlet domain in that fiber contained in the actual fast cap `rho(Y)<tau`. Every derivative below is a derivative in its physical real orthonormal normal coordinates. Define

\[
\mathscr H_B
=T_Z+V_{\rm r}(B,Y)+F_{\rm r}(B,Y)+\Xi(B,Z),
\qquad Y=Z-s(B).
\tag{3}
\]

Here `V_r,F_r,Xi` are exactly the completed translated source's coefficients, evaluated after its slow derivatives have been calculated. Equation (3) does not set slow momenta to zero inside a supercharge and then square it; doing that would omit fermionic terms. It is the full frozen coefficient operator with ordinary normal kinetic energy. The massive fast potential may be retained or discarded as a nonnegative addition.

Let `Omega` multiply each normal fast root component by `omega_ij`, and introduce the nonnegative parameter `lambda` through the actual operator

\[
\mathscr K_{B,\lambda}
=\mathscr H_B-\lambda T_{\Omega^{-1}},
\qquad
T_{\Omega^{-1}}=\frac1{2N}\langle P_Z,\Omega^{-1}P_Z\rangle.
\tag{4}
\]

This penalty is part of the operator being estimated, not an independently displayed oscillator inequality.

## Actual coupled bosonic comparator

All array norms below sum over unordered spatial pairs `I<J` and the full physical Hermitian color norm. Put

\[
C_S=S(-i[B,B]),\qquad L=F(-i[B,B]),\qquad
TY=C_{DY}+F C_{AY},\qquad
V_S=\frac N2\|C_S\|^2.
\tag{5}
\]

The complete retained potential before the fixed translation is

\[
V_{\rm r}(B,Y)
=\frac N2\left(\|TY+L\|^2+\|C_S+S C_{YY}\|^2\right).
\tag{6}
\]

Choose `0<epsilon_b<1`, and set

\[
b=2\sqrt\Delta\,\sigma,\qquad g_B=r-b,\qquad
k^2=2(\varepsilon_b^{-1}-1)\tau^2,
\]
\[
K=T^*T-k^2I,\qquad
\nu_B=\sqrt{g_B^2-k^2}>0,\qquad
c=K^{-1}T^*L,\qquad G=K^{1/2},\qquad
\gamma=1+\frac br.
\tag{7}
\]

Require `g_B>0` and `g_B²>k²`. On `mathcal Y_D`, `C_D^*C_D=Omega²` and `||F C_A||≤b`; hence `K≥nu_B² I`. Its modes are actual coupled graph modes, not unchanged diagonal root frequencies.

Young's inequality in the second square of (6) and the actual Gram cap give

\[
\|C_S+S C_{YY}\|^2
\ge(1-\varepsilon_b)\|C_S\|^2
-(\varepsilon_b^{-1}-1)\|C_{YY}\|^2,
\qquad
\|C_{YY}\|^2\le2\tau^2|Y|^2.
\tag{8}
\]

Thus the signed slow-output curvature is controlled together with its full square. The first square in (6) is completed with its actual source, giving the center `Y=−c`. Its residual scalar obeys

\[
\frac N2\left(\|L\|^2-\langle T^*L,K^{-1}T^*L\rangle\right)
\ge-\mathcal E_{\rm aff},
\qquad
\mathcal E_{\rm aff}
=\frac{N^2\mu\sigma^4 k^2}{2\nu_B^2}.
\tag{9}
\]

Indeed `||T K^{-1}T^*||≤1+k²/nu_B²` and `||L||²≤N mu sigma⁴`. Perpendicular leakage has not been deleted: it is included in this exact affine completion before its residual is bounded.

The bosonic zero-point estimate uses trace-norm convexity, rather than a largest-frequency estimate. The polar isometry of `C_D` is `U_D=C_D Omega^{-1}`. Root support makes `Tr(U_D^* F C_A)=0`, and therefore

\[
\operatorname{Tr}|T|\ge\operatorname{Tr}\Omega,
\qquad
\frac12\operatorname{Tr}G
\ge E_D-\mathcal E_{\rm freq},
\]
\[
E_D=8\sum_{ij\text{ fast},i<j}\omega_{ij},\qquad
\mathcal E_{\rm freq}=\frac{n k^2}{2(g_B+\nu_B)}.
\tag{10}
\]

Let `mathsf n_B` be the total number operator of the actual centered `K` oscillator. It can be defined without choosing eigenvectors by

\[
\mathsf n_B
=\frac1{2N}\langle P_Y,G^{-1}P_Y\rangle
+\frac N2\langle Y+c,G(Y+c)\rangle-\frac n2.
\tag{11}
\]

Its spectrum on the full fiber is the ordinary total occupation spectrum of `n` real modes. The oscillator excitation is at least `nu_B mathsf n_B`.

The same comparator absorbs the translation penalty. The elementary upper bound `T^*T≤gamma² Omega²` implies `G≤gamma Omega`. Consequently

\[
T_{\Omega^{-1}}
\le\gamma\frac1{2N}\langle P_Y,G^{-1}P_Y\rangle
\le\gamma\left(\mathsf n_B+\frac n2\right).
\tag{12}
\]

With `nu_lambda=nu_B−lambda gamma>0`, the actual bosonic operator on the cap satisfies

\[
\boxed{
T_Z+V_{\rm r}(B,Z-s)-\lambda T_{\Omega^{-1}}
\ge(1-\varepsilon_b)V_S+E_D
+\nu_\lambda\mathsf n_B
-\mathcal E_B,
}
\]
\[
\mathcal E_B=\mathcal E_{\rm freq}+\mathcal E_{\rm aff}
+\frac{\lambda\gamma n}{2}.
\tag{13}
\]

In (11)–(13), `Y=Z−s` and `P_Y=P_Z`; the center in the `Z` coordinate is `s−c`. The actual Dirichlet cap is unchanged before comparison. Enlargement to the complete oscillator fiber occurs only for the trace bound.

## Complete fermionic comparator

Let `M_F(B)` be the actual Hermitian one-particle fast Dirac block for `D+A`, on all `16 dim(F)` real Majorana coefficients. Define

\[
a_F=2\sqrt{2\Delta}\,\sigma,\qquad g_F=r-a_F>0,
\qquad
F_{FF}(B)=E_F(B)+F_{\rm ex}(B).
\tag{14}
\]

The actual excitation has `n=16f` complex fermion modes, each of energy at least `g_F`. The off-color trace cancellation and weighted trace inequality give

\[
-E_D-\frac{4N^2\sigma^2}{r}
\le E_F(B)\le-E_D,
\qquad F_{\rm ex}(B)\ge g_F\mathsf n_F.
\tag{15}
\]

For completeness, if `M_0=M_F(D)` and `V=M_F(A)`, then `Tr(sign(M_0)V)=0`, `Tr V²≤32N²sigma²`, and
`0≤Tr|M_0+V|−Tr|M_0|≤Tr(V|M_0|^{-1}V)/2`. The full-Fock vacuum is `−Tr|M_F|/4`, which gives (15). A one-particle norm has not been substituted for a full-Fock norm.

The paired half-Yukawa and the complete chain-rule term are included through the following explicit constants:

\[
k_0=2\sqrt\mu\sqrt{\frac{\sigma^2}{r^2}+\frac{\sigma^4}{r^4}},
\qquad
k_1=2\sqrt\mu\sqrt{\sigma^2+\frac{\sigma^4}{r^2}},
\]
\[
R_S=2\sqrt2\,\tau k_0,\qquad
R_F=k_1+2\sqrt2\sqrt\Delta\,\sigma k_0,
\qquad
\mathcal K=\sqrt{N(\Delta+1)}(8\tau+4\sigma)
+\frac92\sqrt{d_S}\,R_F.
\tag{16}
\]

Here `k_0` bounds the full ambient shift derivative `J`, and `k_1` bounds `Omega J`, including its longitudinal output. Thus large diagonal coefficients in `Xi` are canceled by the shift denominator before estimating the finite Clifford operator. The gamma contraction gives `||Xi_SS||≤9d_S R_S` and `||K_Xi,SF||HS≤(9/2)sqrt(d_S)R_F`; there is no fast–fast block in `Xi`.

The restricted color Casimir is `sum_{a in S}(t^a)²=diag(1−1/N+deg(i))`. It bounds the full mixed coefficient of `F_SF(Y)+F_SF(A)/2+Xi_SF` in Hilbert–Schmidt norm by `mathcal K`. For a general mixed Majorana matrix `K_mix`, completing the fast annihilation square proves

\[
\pm i\psi_S^{\mathsf T}K_{\rm mix}\psi_F
\le\eta F_{\rm ex}
+\frac{\|K_{\rm mix}\|_{\rm HS}^2}{2\eta g_F},
\qquad \eta>0.
\tag{17}
\]

This is an operator inequality on all entangled slow and fast fermion states. In particular, for `0<eta<1`,

\[
\boxed{
F_{\rm r}(B,Y)+\Xi(B,Z)
\ge F_{SS}(B)-E_D+(1-\eta)F_{\rm ex}(B)
-\mathcal E_F,
}
\]
\[
\mathcal E_F=
\frac{4N^2\sigma^2}{r}+9d_S R_S
+\frac{\mathcal K^2}{2\eta g_F}.
\tag{18}
\]

The original half-Yukawa coefficient is the `4 sigma` contribution in (16). The full even mixed Yukawa gives `8 tau`, and the last term is the complete chain-rule correction, including its possible three-gamma component.

## Actual occupation and heat bound

Combining the two bounds cancels the common diagonal vacuum energy `E_D` exactly. Set `E=E_B+E_F`. The resulting comparator for the single actual operator (4) is

\[
\boxed{
\mathscr K_{B,\lambda}
\ge(1-\varepsilon_b)V_S+F_{SS}(B)
+\nu_\lambda\mathsf n_B
+(1-\eta)g_F\mathsf n_F-\mathcal E.
}
\tag{19}
\]

Every original fermion remains present. The modes in `mathsf n_B` are the actual coupled and centered bosonic modes, and those in `mathsf n_F` are the actual compressed fast Dirac modes. Their diagonalizing maps need only be chosen at this fixed `B`. The remaining slow even Clifford operator commutes with both occupation operators.

The condition `nu_lambda>0` implies `lambda<r`, so the kinetic matrix is bounded below by `(1−lambda/r)I>0`. The actual cap gives `|Y|²≤N tau²`; at fixed `B`, all multiplication coefficients are bounded on this bounded fiber domain. The Dirichlet closure consequently has compact resolvent. Zero extension of its form domain belongs to the full centered oscillator form domain, regardless of whether the oscillator center lies inside the cap.

For `beta>0`, Dirichlet min–max and zero extension to the full normal fiber therefore give the complete same-rank trace bound

\[
\boxed{
\begin{aligned}
\operatorname{Tr}_{\mathcal D_B\otimes\mathcal F}
 e^{-\beta\mathscr K_{B,\lambda}}
\le{}&e^{\beta\mathcal E-\beta(1-\varepsilon_b)V_S}
\operatorname{Tr}_{\mathcal F_S}e^{-\beta F_{SS}(B)}\\
&\times\left[
\frac{1+e^{-\beta(1-\eta)g_F}}
{1-e^{-\beta\nu_\lambda}}
\right]^n.
\end{aligned}
}
\tag{20}
\]

This is a comparison with one complete tensor comparator after the form estimate, not a multiplication of separate upper bounds for noncommuting pieces of the original operator. Both actual occupations act on independent bosonic and fermionic factors. The cap is used before its Dirichlet domain is enlarged.

If each actual slow edge also satisfies `|d_i−d_j|≤ar`, then

\[
\|F_{SS}(D)\|\le8ar|E|,\qquad
\|F_{SS}(A)\|\le4d_Sa_F,
\]
\[
\boxed{
\operatorname{Tr}_{\mathcal F_S}e^{-\beta F_{SS}(B)}
\le2^{8d_S}e^{\beta\mathcal S},
\qquad\mathcal S=8ar|E|+4d_Sa_F.
}
\tag{21}
\]

Only this optional uniform scalar estimate uses the upper slow-edge gap. No upper fast-gap or total-spread bound has entered (19)–(21). For bounded degree, `d_S≤N(Delta+1)` and `|E|≤N Delta/2`, so both the logarithm of the slow multiplicity and `S` are subplanar at each fixed `r`.

## Scale of the complete remainder

Take bounded `Delta,mu,sigma,L,a`, let `tau=L/sqrt(r)`, and choose

\[
\varepsilon_b=\eta=r^{-1/2},\qquad
\lambda=\frac{c_\omega^2}{1-\theta_1},\qquad
\theta_1=1-r^{-1/2},\qquad
c_\omega^2=4\mu\left(\frac{\sigma^2}{r}+\frac{\sigma^4}{r^3}\right),
\quad r>1.
\tag{22}
\]

This is precisely the weighted penalty appearing inside the complete reference after factoring out the common coefficient in the frozen translation theorem. For sufficiently large `r`, the two positive fast rates in (19) are asymptotic to `r`. The explicit error satisfies

\[
\boxed{
\frac{\mathcal E}{N^2}
=O(r^{-1/2})+O\!\left(\frac1{N\sqrt r}\right),
\qquad
\frac{\mathcal S}{N^2}=O\!\left(\frac rN\right).
}
\tag{23}
\]

The constants depend only on the displayed bounded graph and amplitude parameters. In particular, the connection penalty contributes `lambda gamma n/2=O(N²/sqrt(r))`; its actual oscillator control is (12), so this conclusion does not assume an upper fast frequency. The fast fermion vacuum defect is `O(N²/r)`, and the mixed fermionic costs exploit the `O(N Delta)` slow-color count.

Together with (20), this gives a uniform frozen-fiber thermal envelope with a vanishing normalized scalar allowance when `N` tends to infinity first at fixed `r`, and then `r` grows. It does not establish existence of either limit or identify the physical BFSS partition function with this fiber trace.

## Physical derivative and Gauss boundary

The completed full-coordinate comparison still contains all nine fast components, the actual slow translation connection `P_B+J*P_Z`, and the original Gauss generators conjugated by that unitary. Its positive flat reference includes `T_B` and the exact `Xi` retained above. Factoring its comparison gives the actual weighted penalty `lambda` in (22), but passing from that full-coordinate operator to the diagonal-normal fiber is a further geometric step.

The present theorem does not remove the two longitudinal real coordinates of each fast root by an independent rootwise gauge projection. A non-Lie slow graph is not a gauge subgroup. An admissible physical slice must implement the full Gauss constraint, its metric and measure, and the slow derivatives of the moving normal spaces. Likewise, promoting the frozen bosonic displacement/squeeze and fast Clifford rotation in (19) to B-dependent unitaries would produce additional derivative connections. These cannot be discarded on the basis of the fiber trace estimate.

The established next result is the actual frozen complete occupation bound (19) and heat bound (20), including the translation penalty and every retained interaction. The missing passage is now explicitly geometric and covariant, together with control of any new diagonalization connections; no physical global heat bound, cover, mass-removal limit, or low-temperature coefficient is claimed.
