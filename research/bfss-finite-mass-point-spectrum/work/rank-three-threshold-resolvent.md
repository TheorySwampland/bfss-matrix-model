# Rank-three threshold resolvent

The subsequent [saturated physical current](rank-three-threshold-current.md) complements this point-coefficient calculation and proves the full uniform reduced threshold bound for every position weight greater than one. Its smoothing consequence is also established. Norm boundary continuity and the critical weight one remain separate; the intermediate limitations recorded below describe this coefficient proof itself.

## Status

This twenty-second-batch calculation treats a fixed positive actual $SU(2)$ point level $\nu$ as a threshold for the physical $SU(3)$ operator. It proves a weighted forced first-root estimate, the resulting actual projected threshold equation, and a uniform compact-core estimate for that threshold coefficient. At the threshold itself, the coefficient gains a half position weight. These are actual physical statements; their sources retain the internally continuous child sector and every original root contribution.

A full physical reduced limiting-absorption estimate at $\nu$ is **not yet proved**. The remaining step is an estimate for the coupled complementary coefficient. The penalized positive-commutator formula below isolates this issue but does not resolve it by deleting an asymptotic channel as though it were a physical spectral subspace. All twenty-first-batch files are left unchanged.

## Setting

Fix one physical charge $Q=Q_{3,\alpha}$, so $Q^2=H_3$, and put $q_0=\sqrt\nu$. Let $q$ range over a fixed small complex neighborhood of $q_0$, with nonzero imaginary part when a resolvent is used. Write

$$
(Q-q)u=g,
\qquad
U_s=\|\mathcal R^{-s}u\|,
\qquad
G_s=\|\mathcal R^{1-s}g\|,
\qquad \mathcal R=\langle r\rangle.
\tag{1}
$$

Initially $u\in D(Q)$; the weighted homogeneous extension is obtained by radial cutoff below. Constants are uniform for bounded $q$. The useful threshold range is

$$
1<s<\frac54,
\tag{2}
$$

although the forced root argument also applies to each fixed $0\le s\le s_*$ with $s_*<3/2$.

Let $P_\nu$ be the finite orthogonal child point projection and $J_\nu$ its isometric insertion. Its positive-energy eigenvectors have the established polynomial moments and derivative bounds. Since this point level is embedded in the child continuum, no ordinary contour Riesz projection around an isolated spectral island is invoked. Only the actual spectral projection, its finite basis, and its commutation with the child charges are used.

The first-root notation is that of [Eigenstate fast source](eigenstate-fast-source.md): $F=\mathcal A V$, $S=F^*$, $\eta=Fu$, the exact diagonal extension $\widetilde W_\alpha$, and the symmetric geometric connection $K_\alpha$. Put

$$
\widetilde D_\alpha=D^0_\alpha+\widetilde W_\alpha-K_\alpha,
\qquad
E_\alpha=\widetilde D_\alpha F-FQ_\alpha.
\tag{3}
$$

The diagonal in (3) remains on the left until the fixed child projection supplies its separate estimate.

## Weighted forced root

The actual first-root estimate is

$$
\boxed{
\begin{aligned}
\|\mathsf B^{5/2-s}E_\alpha u\|_{\mathrm{rms}}
&+\|\mathcal R^{3/2-s}(u-SFu)\|\\
&+\|\mathcal R^{3/2-s}(I-\mathcal A^*\mathcal A)Vu\|
\le C_{q_*,s}(U_s+G_s).
\end{aligned}}
\tag{4}
$$

Only the selected equation (1) is assumed. The common Hamiltonian form controls every physical charge after weighting, so the all-charge row and column budgets used in (4) remain available. In particular no equations with differentiated forcing are required for the other charges.

Here are the changes to the compact-complement proof which establish (4). The exact weak equation is

$$
q_H(\phi,u)-q^2\langle\phi,u\rangle
=\langle Q\phi,g\rangle+q\langle\phi,g\rangle.
\tag{5}
$$

Taking real parts uses $\operatorname{Re}q^2$; every absorption only requires the fixed bound on $|q|$. The charge product rule and the physical Yukawa lower bound give

$$
q_H[\mathcal R^{-s}u]
+\|\mathcal R^{-s-1/2}\nabla_Xu\|^2
+\int\mathcal R^{-1-2s}V|u|^2
\le C_{q_*,s}(U_s^2+G_s^2).
\tag{6}
$$

The first term follows directly from $Q(\mathcal R^{-s}u)$; applying the same argument with one further half power separates kinetic and potential energy. Weighted actual extraction consequently controls the slow charge graph of $\mathsf B^{-s}\eta$, including the center derivative and the weighted curvature budget.

For the complete fast tail use the scalar multiplier $m_j=\mathcal R^{1/2-s}a_j\vartheta(t_j)$, with bounded radial truncations if needed. The tail potential satisfies $V\ge c\mathcal R^2$. In the new forcing term expand

$$
Q(m_j^2u)=m_jQ(m_ju)+[Q,m_j]m_ju.
\tag{7}
$$

Both terms pair with $g$ using $G_s$, the tail gap, and the summed derivative budget. The fast derivative of $\vartheta$ is paid by the last term of (6). Scalar IMS therefore gives

$$
\sum_j\int a_j^2\left[
\mathcal R^{3-2s}\mathbf1_{t_j\ge1/2}|u|^2
+\mathcal R^{1-2s}\mathbf1_{\operatorname{supp}d\zeta_j}
|\nabla_Xu|^2\right]
\le C(U_s^2+G_s^2).
\tag{8}
$$

The physical gradient in (6)--(8) is transported by the exact slice unitary. No flat-gradient replacement or omitted density term is made.

For a localized compact common line write $u_j=J_h\eta_j+v_j$, with $v_j$ in the positive restricted Hamiltonian complement. Its gap and full kinetic estimate are those of the accepted compact-line construction. Test with $w^2v_j$, where $w=B^{1-s}$, using bounded approximants when $s<1$. If $X^2=q_H[wv_j]$, the weak localization terms cost

$$
\|B^{1/2-s}f_{0,j}\|+\|B^{1-s}F_{1,j}\|,
\tag{9}
$$

and their sum is bounded by (6) and (8). The original forcing in (5) costs $C G_sX$, since

$$
Q(w^2v_j)=wQ(wv_j)+[Q,w]wv_j.
\tag{10}
$$

The weighted normal column satisfies

$$
\|B^{1-s}\mathfrak B_{h,\beta}\eta_j\|_{\mathrm{rms}}
\le C\left(
\|B^{-s}\eta_j\|
+\|B^{-s-1/2}\nabla_b\eta_j\|
+\|B^{-s-1/2}\delta_b\eta_j\|\right).
\tag{11}
$$

The last term is the common-band curvature contribution. It is paid by the weighted form budget, and is not dropped by pretending that every frozen charge kills the common fast line.

For the other mixed term retain the complete normal row

$$
\|J_h^*D_\beta v\|_{\mathrm{rms}}
\le C\left(
\|B^{-1}v\|+\|B^{-3/2}\nabla_bv\|
+\|B^{-3/2}\delta_bv\|\right).
\tag{12}
$$

Its weighted application obeys

$$
\|B^sJ_h^*D_\beta(w^2v_j)\|_{\mathrm{rms}}
\le C R_0^{-1/2}X.
\tag{13}
$$

For example, $B^{s-3/2}\delta_bw^2v_j=B^{-1/2}\delta_b(wv_j)$; the derivative term has the same bound after its product rule. This pairs with the controlled $B^{-s}A_{h,\beta}\eta_j$. Absorbing the bounded energy by the complement gap and applying Young's inequality proves

$$
\sum_j\left(
\|B_j^{3/2-s}v_j\|^2
+\|B_j^{1-s}\nabla_bv_j\|^2
+\|B_j^{1-s}\delta_bv_j\|^2\right)
\le C(U_s^2+G_s^2).
\tag{14}
$$

The high-band transition uses the same test without a retained line. Compact-line tails have arbitrary fixed polynomial decay. Combining (8) and (14) in the exact reconstruction formula gives the discard terms in (4). Each intrinsic charge row then has weight $5/2-s$: its static normal term uses the first norm in (14), its derivative and common-fast terms use the other two, and its original fast gate uses Gaussian moments. The original radial and angular partition terms cancel against the retained symmetric connection. Their remaining feedback is bounded by

$$
\|\mathsf B^{5/2-s}\mathcal A\mathcal C_\alpha d\|
\le C\|\mathcal R^{3/2-s}d\|.
\tag{15}
$$

This proves (4), including its complete source list. It is a forced extension of the root calculation, not a claim that the forcing $Fg$ itself gains $5/2$ powers.

For a weighted homogeneous solution, take $u_R=\chi(\mathcal R/R)u$. Its forcing is $[Q,\chi_R]u$, and

$$
\|\mathcal R^{1-s}[Q,\chi_R]u\|
\le C\|\mathbf1_{R\lesssim\mathcal R\lesssim2R}
\mathcal R^{-s}u\|\longrightarrow0.
\tag{16}
$$

Local elliptic regularity makes the compactly supported tests legitimate; Fatou and weak graph closure extend (4) to such solutions. This avoids assuming unweighted membership in $D(Q)$ for a putative threshold resonance.

## Actual point equation

Use the full scalar product frame $\mathsf V$ from [Quadratic two-core comparison](two-core-second-jet.md) and define

$$
v_\nu=J_\nu^*\mathsf V^*\eta_f,
\qquad
D_\nu=J_\nu^*D_sJ_\nu,
\qquad
D_\nu^2=\nu+K_c,
\qquad K_c=-\tfrac12\Delta_c.
\tag{17}
$$

Synthesize the scalar frame before projecting. The exact selected-charge equation is

$$
(D_\nu-q)v_\nu=b_\nu g+h_\nu[u],
\qquad b_\nu=J_\nu^*\mathsf V^*F_f,
\tag{18}
$$

where

$$
\begin{aligned}
h_\nu[u]={}&J_\nu^*\mathsf V^*E_{\alpha,f}u
-J_\nu^*\mathsf V^*\widetilde W_{\alpha,f}\eta_f\\
&+J_\nu^*\mathsf V^*(K_{ff,\alpha}-C_{\mathsf V,\alpha})\eta_f
+J_\nu^*\mathsf V^*K_{f0,\alpha}\eta_0.
\end{aligned}
\tag{19}
$$

In particular the internally continuous and other point components remain inside $\eta_f$ in (19). They have not been discarded or turned into a point-channel source known independently of $u$.

The actual projected second-jet rows extend to the fixed radial shifts by applying their kernel proof on annuli. On the near tube $B\asymp\rho$; the Gaussian coordinate displacement gives bounded weight ratios and the same derivative error. Outside that tube the fixed positive child eigenvectors supply every required polynomial moment. The center derivative in the row is controlled by (6). Consequently

$$
\boxed{
\begin{aligned}
\|\langle c\rangle^{5/2-s}h_\nu[u]\|
&\le C_{\nu,q_*,s}(U_s+G_s),\\
\|\langle c\rangle^s b_\nu g\|
&\le C_{\nu,s}\|\mathcal R^sg\|,\\
\|\langle c\rangle^{-s}v_\nu\|
&\le C_{\nu,s}U_s.
\end{aligned}}
\tag{20}
$$

The core-to-exterior row has bounded center output. Its child tail is controlled by the same fixed point moments. Thus (20) includes the core and is not only a formal exterior equation.

## Nine-dimensional threshold inverse

The elementary free estimate required here is

$$
\sup_{\substack{|q-q_0|<a\\\operatorname{Im}q\ne0}}
\|\langle c\rangle^{-s}(D_\nu-q)^{-1}
\langle c\rangle^{-s}\|<\infty,
\qquad s>1.
\tag{21}
$$

The two boundary families are norm-continuous at $q_0$. To see the threshold part, write

$$
(D_\nu-q)^{-1}
=(D_\nu+q)(K_c-(q^2-\nu))^{-1}.
\tag{22}
$$

For the scalar resolvent, scale $c$ by $k=|q^2-\nu|^{1/2}$. The weighted sandwich has the factor $k^{2s-2}$ and the scaled weights $(k^2+|y|^2)^{-s/2}$. On a fixed inner ball each such weight is bounded by $k^{1-s}|y|^{-1}$. With both variables in that ball, the local Green kernel is bounded by $C|y-y'|^{-7}$, and the Hardy inequality bounds its sandwich by $|y|^{-1}$ on both sides. The two factors $k^{1-s}$ cancel $k^{2s-2}$. With just one inner variable, local elliptic regularity and Hardy give a single such loss, leaving the bounded factor $k^{s-1}$. With both variables outside, the usual fixed nonzero-energy free weighted resolvent bound applies uniformly to the scaled spectral parameter on the unit semicircle. The center derivative in (22) is controlled by weighted scalar IMS. This proves (21).

For continuity, choose $1<s_0<s$. The bound with $s_0$ makes the spatial tails small in the stronger $s$ sandwich, uniformly in the spectral parameter. Local elliptic compactness and distributional convergence to the zero Green operator give norm convergence; the adjoint family handles the opposite side. This argument uses only the free resolvent, not a physical threshold LAP.

There is also an exact two-weight estimate at zero. In dimension nine,

$$
G_0=K_c^{-1},\qquad
G_0(c,c')=C|c-c'|^{-7},\qquad
G_0:L^2_t\longrightarrow L^2_{t-2},
\quad -\frac52<t<\frac92.
\tag{23}
$$

An annular proof keeps the endpoints transparent. For annuli of radii $2^j,2^k$, comparable-radius blocks have norm at most $C2^{2j}$. After the input weight $t$ and output weight $t-2$ are inserted, the two separated block orientations have bounds

$$
C2^{-(9/2-t)(j-k)}\quad(j>k+1),
\qquad
C2^{-(t+5/2)(k-j)}\quad(k>j+1).
\tag{24}
$$

Both are summable exactly in the range (23). The gradient kernel gives $\nabla G_0:L^2_t\to L^2_{t-1}$ for $-7/2<t<9/2$; its second derivative is bounded on the weights used below by the same local singular-integral and annular decomposition.

At $q=q_0$, a solution of $(D_\nu-q_0)v=h$ in $L^2_{-s}$ therefore equals

$$
v=(D_\nu+q_0)G_0h.
\tag{25}
$$

Indeed the difference solves $K_cv=0$ distributionally. A tempered harmonic distribution is a harmonic polynomial, and no nonzero polynomial belongs to $L^2_{-s}(\mathbb R^9)$ when $s<9/2$. Thus no hidden homogeneous threshold term occurs in (25).

## Threshold coefficient estimate

For $1<s<5/4$, the exponent $5/2-s$ in (20) is strictly larger than $s$. Equations (18)--(22) give a useful stronger formulation: for every $\epsilon>0$ there are a fixed physical cutoff $\chi_{L_\epsilon}$ and a constant $C_\epsilon$ such that

$$
\boxed{\quad
\|v_\nu\|_{L^2_{-s}(c)}
\le\epsilon U_s+
C_\epsilon\bigl(\|\mathcal R^sg\|
+\|\chi_{L_\epsilon}u\|\bigr).
\quad}
\tag{26}
$$

The exterior source has the explicit small factor

$$
\|\mathbf1_{\rho\ge L}\langle c\rangle^sh_\nu[u]\|
\le C L^{2s-5/2}(U_s+G_s).
\tag{27}
$$

For bounded output center radius, first cut the internal child coordinate at a sufficiently large fixed radius. Its omitted part is small by the positive child point moments. On the remaining physical compact set, the charge equation and local ellipticity bound all first derivatives by a slightly larger compact $L^2$ norm of $u$ and the displayed norm of $g$. The actual gated kernels preserve this separation. This proves (26); it does not require treating a first-derivative row as a compact operator on arbitrary unweighted inputs.

At the exact threshold and with $g=0$, apply (23)--(25) to (20), with $t=5/2-s$. One obtains

$$
\boxed{\quad
v_\nu\in L^2_{1/2-s}(c),
\qquad
\nabla_cv_\nu\in L^2_{3/2-s}(c).
\quad}
\tag{28}
$$

The threshold coefficient's annular radial current consequently tends to zero: its absolute value is bounded by $C L^{2s-3}$ times bounded weighted annular norms, and $s<5/4$. Equation (28) is a gain of one half power for the actual coupled coefficient. It is not yet an $L^2$ assertion for the whole physical solution.

The estimate also applies directly to the Hamiltonian resolvent named in the task. Let $P$ be the true finite parent point projection in a fixed positive buffer, let $\Pi=1-P$, and put

$$
u_z=(H_3-z)^{-1}\Pi f,\qquad q^2=z,
\qquad u_\pm=(Q\pm q)u_z.
\tag{28a}
$$

Then $(Q\mp q)u_\pm=\Pi f$. Weighted scalar IMS for $(H_3-z)u_z=\Pi f$ gives

$$
\|\mathcal R^{-s}Qu_z\|
\le C\bigl(\|\mathcal R^{-s}u_z\|
+\|\mathcal R^sf\|\bigr),
\tag{28b}
$$

and the same local Caccioppoli estimate controls its compact-core norm. The point moments make $\Pi$ bounded on the fixed weights in (2). Apply (26) near both charge thresholds $q_0$ and $-q_0$, and use $u_z=(u_+-u_-)/(2q)$. For every tolerance $\epsilon>0$ this proves the actual reduced-resolvent coefficient estimate

$$
\boxed{
\|J_\nu^*\mathsf V^*F_f(H_3-z)^{-1}\Pi f\|_{L^2_{-s}(c)}
\le\epsilon\|\mathcal R^{-s}u_z\|
+C_\epsilon\bigl(\|\mathcal R^sf\|
+\|\chi_{L_\epsilon}u_z\|\bigr),
\quad 1<s<\tfrac54.
}
\tag{28c}
$$

The constants are uniform as $z$ approaches $\nu$ from either half-plane. No derivative of $f$ occurs. The unresolved full physical norm remains explicit on the right.

For comparison, retaining only the old all-form $3/2$ row would yield a source of weight $3/2-s$. The massive threshold inverse loses two weights, so it would miss even a bounded map back to $L^2_{-s}$ by one half power. The nonzero mass term in (22) prevents replacing this inverse by an order-one zero Dirac inverse. Thus the forced gain in (4) is essential.

## Complementary positive form

The repaired positive-commutator construction gives an additional precise statement at $\nu$. Choose a sufficiently small positive interval $I$ containing no other child point threshold. In the child observable include $P_\nu$ in the finite removed point projection. Then

$$
A_2P_\nu=C_2P_\nu=0
\tag{29}
$$

exactly. The other bad child point levels are separated from $I$, and the low child sector has a positive center-energy gap. The same child spectral division as in the nonthreshold proof therefore gives, on the fixed total product-energy support,

$$
\gamma K_c+\epsilon_0 C_2
\ge c(1-P_\nu)+\gamma K_cP_\nu.
\tag{30}
$$

Here $\epsilon_0$ is the fixed small coefficient in the conjugate operator, distinct from the error tolerance in (26). Transfer (30) with the actual graph comparisons and capture estimate. If $C=i[H_3,A_\kappa]$ and $Z_\nu$ denotes the finite direct sum of the actual near observations $P_\nu\psi(D_i^2)\zeta_iU_iE_I(H_3)$, the result is

$$
\boxed{
E_I C E_I
\ge c_0E_I-c_1Z_\nu^*Z_\nu
+\gamma_0\sum_i Z_{\nu,i}^*K_{c_i}Z_{\nu,i}
+E_I K E_I,
\qquad K=K^*\text{ compact}.
}
\tag{31}
$$

Inserting the product filter $\psi$ changes the observation by a compact ordinary-graph map. The finite true parent point projection can be removed as in the preceding batch, and the compact term becomes norm-small after shrinking the physical spectral window. The observation $Z_\nu$ remains. It is a bounded actual channel map, not a physical orthogonal spectral projection.

Equation (31) cannot be fed into the strict Mourre theorem by restricting to a supposed orthogonal complement of that channel. The observation kernel is not shown invariant under $H_3$. Nor can the known half-moment remainder simply be absorbed by the nine-dimensional Hardy term: the latter is of order $\rho^{-2}$, while a half position moment is a weaker decay assertion. The preceding [nonthreshold physical LAP](rank-three-lap.md) and its Besov endpoint remain valid inputs on genuinely nonthreshold pieces; they do not by themselves furnish the missing coupled estimate at $\nu$.

## Remaining kernel step

The new equations identify what a threshold uniqueness argument would still need. Suppose an outgoing physical solution of $(Q-q_0)u=0$ lies in $L^2_{-s}$ with (2). If its complementary coefficient could be proved to have an $L^2$ reconstruction, (28) and the existing point-coefficient recovery would improve the full solution by one half weight. Repeating (4), (18), and (28) three times would put $u$ in $L^2$. Physical charge closedness would then make it an actual parent eigenvector. Orthogonality to the finite parent point space would eliminate it.

The finite point removal is legitimate in the weights used here: the established parent point moments include every $s<5/2$, hence the true finite projection preserves the input weights in (2), and weighted convergence passes its orthogonality. What is not yet proved is the complementary $L^2$ conclusion, or an equivalent coupled radiation/Fredholm estimate. The coefficient improvement (28) alone leaves the other channels untouched.

Thus the present batch supplies the actual threshold source with the required decay, the uniform point-channel compact-core bound, and the exact complementary positive form. Completing a physical reduced LAP through $\nu$ requires joining these estimates while retaining the embedded continuous child sector.
