# Rank-three threshold current

## Result

The subsequent [critical threshold note](rank-three-critical-threshold.md) extends this argument to $s=1$ and improves the child-ball smoothing cost to exactly $CL^2$. It also separates critical boundedness from boundary continuity and records the remaining rank dependence. The argument below is retained as the original physical current construction.

Fix a positive actual child point level $\nu\in\sigma_{\mathrm{pp}}(H_2)$. The weighted forced-root estimate and projected equation of [Rank-three threshold resolvent](rank-three-threshold-resolvent.md) combine with a bounded, radially saturated Graf current to give a uniform physical reduced resolvent bound through $\nu$. If $P$ is the true finite parent point projection in a sufficiently small fixed positive buffer of $\nu$, $\Pi=1-P$, and $1<s<5/4$, there are $a_s,C_s>0$ such that

$$
\boxed{
\sup_{\substack{|\operatorname{Re}z-\nu|<a_s\\0<|\operatorname{Im}z|<a_s}}
\|\mathcal R^{-s}(H_3-z)^{-1}\Pi\mathcal R^{-s}\|
\le C_s,
\qquad \mathcal R=\langle r\rangle.
}
\tag{1}
$$

The conclusion also holds for every $s>1$, by using one smaller exponent in $(1,5/4)$. The proof retains the continuous child sector, the actual scalar compatibility defect, the full physical normal and fast-tail terms, and the true parent point projection. No asymptotic channel is declared to be an invariant physical subspace.

The assertion in (1) is a uniform resolvent estimate. This note does **not** assert norm-continuous boundary values at the threshold. Its uniqueness argument concerns limits of normalized resolvent sequences with forcing tending to zero. A difference between two inhomogeneous boundary clusters has not thereby been put in that class. The separate outgoing-class closure needed for that stronger conclusion remains open.

The inputs are the completed fixed-rank point and nonthreshold results, the actual forced equation and source bounds in the preceding threshold note, and the actual current identities in [Rank-three positive commutator](rank-three-positive-commutator.md). The modifications proved here are the radial saturation, the extra fast-tail test, the weighted current estimate, and the null-sequence bootstrap.

## Weighted equation

Fix $Q=Q_{3,\alpha}$, $Q^2=H_3$, and work first near $q_0=\sqrt\nu$. Put

$$
(Q-q)u=g,\qquad
U_a=\|\mathcal R^{-a}u\|,\qquad
F_a=\|\mathcal R^a g\|+\|\mathcal R^{1-a}g\|.
\tag{2}
$$

For the resolvent estimate $a=s\in(1,5/4)$, $F_s\le 2\|\mathcal R^sg\|$. The argument with zero forcing also uses smaller positive $a$. All parameter neighborhoods are bounded, so estimates from the weak equation

$$
q_H(\phi,u)-q^2\langle\phi,u\rangle
=\langle Q\phi,g\rangle+q\langle\phi,g\rangle
\tag{3}
$$

are uniform in $q$. No differentiated forcing occurs.

Choose a small fixed physical energy cutoff $\Phi_1$ around $\nu$. Initially assume $\Phi_1u=u$, with a slightly broader cutoff equal to one on its support. This can be arranged by a smooth spectral decomposition. The complementary resolvent multiplier has its pole removed and is uniformly bounded on the position weights used here, including its charge graph. It contributes at most $C F_s$ to the desired estimate. Weighted bounds for these smooth multipliers follow from finite propagation for the actual charge and the integrable weighted Fourier tails of the multiplier.

The child projection $P_\nu$ is the finite orthogonal spectral projection onto the actual eigenspace at $\nu$. Choose the fixed child observable $A_2$ so that

$$
A_2P_\nu=C_2P_\nu=0,
\qquad C_2=i[H_2,A_2].
\tag{4}
$$

This is the exact point removal in the child construction. On a sufficiently small total product-energy neighborhood of $\nu$, the accepted child spectral division gives a positive lower bound on $1-P_\nu$. A useful global version is

$$
\gamma K_c+\epsilon C_2
\ge c(1-P_\nu)+\gamma'K_cP_\nu
-C(1-\psi(H_2+K_c))^2,
\qquad \gamma'>0.
\tag{5}
$$

Here $\psi$ is one on the smaller neighborhood and supported where the division holds, and $\epsilon>0$ is fixed and sufficiently small. To obtain (5), first use the global diagonal lower bound for $C_2$ in the good and bad child spectral sectors, as in the preceding positivity proof. The resulting lower bound is a joint spectral function of $H_2,K_c,P_\nu$. It is positive on the support of $\psi$ and bounded below globally; outside that support $1-\psi=1$. This proves (5) directly. Expanding an energy-localized vector linearly against its error would lose a weight unnecessarily; the error in (5) is a square.

## Saturated Graf field

Let $g_G$ be the accepted positive convex degree-two Graf function outside a fixed bounded region, and put $r_G=(2g_G)^{1/2}$. Its homogeneous extension is a convex degree-one function, comparable to $r$, and agrees with a fixed multiple of $|c_i|$ on each internally flat plateau. Smooth changes in a fixed bounded region are included in the core term below.

Fix $\sigma\ge0$, $\sigma\ne1/2$, and an integer $m$ larger than $2s+4$. For $R\ge1$ set

$$
\begin{aligned}
p_{\sigma,R}(t)&=\langle t\rangle^{-2\sigma}
\bigl(1+t^2/R^2\bigr)^{-m/2},\\
F_{\sigma,R}'(t)&=\int_0^t p_{\sigma,R}(v)\,dv,
\qquad F_{\sigma,R}(0)=0,\\
g_{\sigma,R}&=F_{\sigma,R}(r_G),
\qquad \beta=\max\{1-2\sigma,0\}.
\end{aligned}
\tag{6}
$$

The profile $p$ is nonnegative and decreasing. Since $F'(t)/t\ge p(t)$ and $\nabla^2r_G\ge0$,

$$
\nabla^2g_{\sigma,R}
=p(r_G)\,dr_G\otimes dr_G+F'(r_G)\nabla^2r_G
\ge p(r_G)\nabla^2g_G.
\tag{7}
$$

Uniformly in $R$,

$$
|\partial^k\nabla g_{\sigma,R}|
\le C_{\sigma,m,k}\mathcal R^{\beta-k},
\qquad
|\partial^kp_{\sigma,R}|\le C_{\sigma,m,k}p_{\sigma,R}\mathcal R^{-k}.
\tag{8}
$$

For each fixed $R$, the vector field $\nabla g_{\sigma,R}$ is bounded. Its bound is uniform in $R$ when $\sigma>1/2$. Also $p_{\sigma,R}\uparrow\langle t\rangle^{-2\sigma}$ as $R\to\infty$.

Use the same actual near/free current partition as in the degree-two construction, replacing the Graf field by $\nabla g_{\sigma,R}$. On a near plateau write $p_i(c_i)=p_{\sigma,R}(r_G(c_i))$. Add the child term

$$
\epsilon\sum_i U_i^*\zeta_i\kappa(K_{c_i})
p_i(c_i)A_2\kappa(K_{c_i})\zeta_iU_i.
\tag{9}
$$

Since $p_i$ commutes with $A_2$, the middle factor equals $p_i^{1/2}A_2p_i^{1/2}$ and is symmetric. Sandwich the complete expression with the broad physical filter $\Phi_0$ used in the repaired construction, with $\Phi_0\Phi_1=\Phi_1$. Denote the resulting actual physical operator by $A_{\sigma,R}$.

For fixed $R$, $A_{\sigma,R}$, $QA_{\sigma,R}$, and their weighted versions needed in (2) are bounded. The child position estimate and the near support give $p_i\langle x\rangle\lesssim p_i\langle c_i\rangle$; the nonlocal center filter is handled by its Schwartz kernel and an enlarged tube. The actual analysis and synthesis maps preserve the fixed weighted graphs. These bounds are uniform in $R$ when $\sigma>1/2$. This bounded family is used only in first-commutator identities; no threshold $C^{1,1}$ theorem is being assumed.

## Strong tail and graph estimate

The forced root estimate gives, with all original source terms retained,

$$
\|\mathsf B^{5/2-a}E_\alpha u\|_{\mathrm{rms}}
+\|\mathcal R^{3/2-a}d\|
\le C(U_a+F_a).
\tag{10}
$$

Here $d$ includes the complete physical reconstruction discard. The exact diagonal remains on the left in the root equation. On a near tube its transfer to the canonical child/center equation is controlled by the unprojected quadratic two-core rows; those rows have weight $5/2-a$ on the weighted canonical graph. On a regular Cartan germ the same compact-normal argument gives the corresponding direct free row. Thus (10) is not a global assertion that every unprojected geometric row has this weight outside its valid tube.

One additional tail test is needed for the currents. The first tail test from the preceding note gives mass weight $3-2a$ and gradient weight $1-2a$ on the fast gate. On a slightly smaller complete fast-tail region, test (3) with

$$
m_j^2u,\qquad m_j=\mathcal R^{1-a}a_j\vartheta_j,
\qquad
Q(m_j^2u)=m_jQ(m_ju)+[Q,m_j]m_ju.
\tag{11}
$$

The forcing is bounded by $F_a\,q_H[m_ju]^{1/2}$ plus the derivative term. The fast derivative of $\vartheta_j$ now costs $\mathcal R^{2-2a}|u|^2$ on an enlarged tail, which the first test already controls. Angular and radial derivatives are lower order. Since $V\ge c\mathcal R^2$ there, scalar IMS and the Yukawa lower bound give

$$
\boxed{
\sum_j\left[
\|\mathcal R^{2-a}a_j\mathbf1_{\mathrm{tail}}u\|^2
+\|\mathcal R^{1-a}a_j\mathbf1_{\mathrm{tail}}\nabla_Xu\|^2
+\|\mathcal R^{1-a}a_j\mathbf1_{\mathrm{tail}}Q_\alpha u\|^2
\right]
\le C(U_a^2+F_a^2).
}
\tag{12}
$$

The charge statement includes the cutoff product terms and follows also from the common Hamiltonian form. The gradient is the physical slice gradient, with its density and connection. Bounded radial approximants justify the test if its multiplier grows.

For the scalar compatibility defect $z_i=(1-\mathsf V_i\mathsf V_i^*)\eta_{f,i}$, reconstruction and the actual Gram kernel give its $3/2-a$ norm. Its exact charge equation has the form

$$
D_iz_i=qz_i+(1-P_i)b_i[u,g]+L_i^*z_i,
\qquad P_i=\mathsf V_i\mathsf V_i^*,
\tag{13}
$$

where the near row $b_i$ has weight $5/2-a$, apart from the displayed analyzed forcing, and $L_i$ has coefficient $O(\mathcal R^{-1})$. Hence the localized scalar defect has the same $3/2-a$ charge and center graph gain. Auxiliary gates add only $O(\mathcal R^{-1})$ times the controlled coefficient. Applying (11)--(12) to the resulting forced canonical equation supplies the regular-neck child normal and tail estimates as well.

The common-cutoff nested/direct difference has $3/2-a$ free graph weight. Its norm estimate is the actual Gaussian amplitude and coordinate-shift estimate; its graph estimate follows by subtracting the two exact charge equations. This uses the selected equation $Qu=qu+g$ and (10), not a differentiated forcing. These observations provide the forced replacements for the ordinary filtered-vector graph estimates used in the earlier current comparison.

## Weighted child current

The new center-weight current in (9) must be retained. In one canonical product write $v=\kappa(K_c)\zeta u_i$, $p=p_i$, $w=p^{1/2}$. In the quadratic form its leading exact center term is

$$
\mathcal J_p[v]
=\sum_j\operatorname{Re}
\langle p_{c_j}v,(\partial_{c_j}p)A_2v\rangle.
\tag{14}
$$

Derivative rearrangements give the equivalent symmetrized expression; no derivative of $A_2$ in $c$ occurs. By (4), both factors in (14) may be replaced by their $1-P_\nu$ components. The estimates $|dp|\le Cp/\langle c\rangle$, bounded center momentum after $\kappa$, and $\|A_2v\|\le C\|\langle x\rangle v\|$ imply

$$
|\mathcal J_p[v]|
\le C\delta\|w(1-P_\nu)u_i\|^2
+C\|w\langle c\rangle^{-1}(1-P_\nu)u_i\|^2
+\mathcal E_{\mathrm{rapid}}[u_i].
\tag{15}
$$

The tube aperture is $\delta$. To justify the localized position estimate, first enlarge the tube before applying the nonlocal $\kappa$. Separated center supports have arbitrary inverse powers of $\langle c\rangle$ by its Schwartz kernel. The commutators of the genuine child ratio cutoff with $P_\nu$, and its products with $A_2$ and $C_2$, have the same arbitrary center decay because the child eigenvectors have all fixed polynomial moments and graph moments. Thus these terms belong to $\mathcal E_{\mathrm{rapid}}$, with bounds uniform in $R$. The term with $\langle c\rangle^{-1}$ is absorbed outside a large fixed center ball. The first term is absorbed by making the tube sufficiently narrow, or the fixed child coefficient sufficiently small, in the canonical complementary mass from (5).

First remove the $P_\nu$ component from the **whole** genuine $\zeta$ current, using $A_2P_\nu=C_2P_\nu=0$ and the rapid cutoff leakage just proved. Only after this operation split $A_2$ into its dilation and bounded escape pieces. Separate moment bounds on either piece applied to $P_\nu$ are not assumed. On the complementary component, the genuine $\zeta$ current from the child dilation is the current already computed in the positivity note, now multiplied by $p$. Its leading regular-neck symbol is $p\,j_{\zeta,\kappa}$. Derivatives of $p$ have one extra inverse radius. The same symmetric Schwartz-kernel expansion bounds this current by the $p$-weighted neck kinetic form, which (7) controls. It is absorbed by decreasing $\epsilon$. The bounded escape cutoff current has coefficient $p/\mathcal R$; its remaining complementary part is absorbed outside a large core, using the product-energy graph bound and its squared off-band error below. Merely calling that current compact would not suffice under the initial weak weight.

All constants in (15) and in these absorptions are independent of $R$. The factor $(1+t^2/R^2)^{-m/2}$ obeys the same relative derivative bounds as $\langle t\rangle^{-2\sigma}$, including on its outer transition.

## Weighted physical current inequality

The actual weighted comparison has a particularly useful range. Let

$$
0<a<\frac54,\qquad \sigma\ge0,\quad\sigma\ne\frac12,
\qquad
\beta=\max(1-2\sigma,0),
\qquad
\sigma>a-1,
\qquad
\frac52-2a-\beta>0.
\tag{16}
$$

The forced use below has $a=s\in(1,5/4)$; the later use with smaller $a$ is homogeneous. Put

$$
\varepsilon_{a,\sigma}
=\min\left\{\frac52-2a-\beta,\ 2(\sigma+1-a)\right\}>0.
\tag{17}
$$

For every sufficiently large fixed $L$ there is a fixed physical core cutoff $\chi_L$ such that, uniformly for $R\ge1$,

$$
\boxed{
\begin{aligned}
c\|p_{\sigma,R}(r_G)^{1/2}u\|^2
\le{}&\langle u,i[H_3,A_{\sigma,R}]u\rangle
+C\sum_i\|p_{\sigma,R}(r_G(c_i))^{1/2}v_{\nu,i}\|^2\\
&+C_L\bigl(\|\chi_Lu\|^2+F_a^2\bigr)
+C L^{-\varepsilon_{a,\sigma}}U_a^2.
\end{aligned}
}
\tag{18}
$$

Here $v_{\nu,i}=J_\nu^*\mathsf V_i^*\eta_{f,i}$ is the actual full-scalar threshold coefficient from the preceding note. The constants may depend on the fixed energy and geometric choices, $a,\sigma,m,L$, but the displayed tail constant is independent of $L,R$ after the fixed geometry is chosen.

The bookkeeping proving (18) is as follows. The exact free near/far cutoff currents cancel with the same scalar partition as before, for the single common field $\nabla g_{\sigma,R}$. The center field on a plateau depends only on $c_i$, so the normalized child fast section commutes with that current. Formula (7) supplies the $p$-weighted center and regular-neck kinetic form. Formulae (5) and (15) then supply the complementary $p$-weighted mass, leaving the actual $P_\nu$ observation on the right.

For clarity, the exterior error estimates needed to transfer these statements are recorded explicitly. In the following table the weight margin means that the quadratic error outside radius $L$ is bounded by $C L^{-\text{margin}}(U_a^2+F_a^2)$, after a fixed part of the positive kinetic or mass form has been absorbed.

| Term | Actual estimate used | Weight margin |
| --- | --- | --- |
| Intrinsic first-root and regular direct charge row against the generator | Row weight $5/2-a$ from (10); generator growth $\beta$ | $5/2-2a-\beta$ |
| Near geometric and diagonal transfer | Unprojected near second-jet row with weight $5/2-a$ | $5/2-2a-\beta$ |
| Scalar defect and common-cutoff nested/direct current | Graph weight $3/2-a$ from (13); cutoff-current coefficient $O(\mathcal R^{\beta-1})$ | $5/2-2a-\beta$ |
| Pure compact-normal and complete fast-tail current | Both physical graph factors have weight $1-a$ by the restricted-complement test and (12) | $3-2a-\beta$ |
| Scalar fourth derivative of the saturated Graf function | $\Delta^2g_{\sigma,R}=O(\mathcal R^{\beta-3})$ | $3-2a-\beta$ |
| Squared product-energy error | Charge cutoff row $O(\mathcal R^{-1})$, multiplied by $p^{1/2}$ | $2(\sigma+1-a)$ |
| Squared capture discard | Norm weight $3/2-a$ from (10), multiplied by $p^{1/2}$ | $2(\sigma+3/2-a)$ |

In the first line, the exact charge expansion uses $EQu=qEu+E\Phi g$. The second term is controlled by the ordinary weighted filtered-source graph, so it requires no derivative of $g$. The same expansion puts a charge on a graph-controlled coefficient instead of imposing a second slow derivative. The finite source terms are paid by $F_a^2$ and Young's inequality.

In the scalar and nested/direct line, one factor is the matched graph coefficient of weight $-a$ and the other has the displayed $3/2-a$ gain. Their genuine cutoff current has coefficient $\mathcal R^{\beta-1}$. In the complete fast-tail line, the second test (12) is essential; the earlier half-power tail gradient would not give the displayed margin. Mixed retained/normal terms use the exact orthogonality of the local normalized fast section and the fast-normal Clifford row. That row has its Gaussian factor $\mathcal R^{-5/2}$; the scalar cutoff difference has factor $\mathcal R^{-3}$. Thus these mixed terms are bounded by the intrinsic-row margin or a stronger one. They are not estimated by an unsupported full graph gain for the entire physical reconstruction discard.

For the product-energy line, apply $(1-\psi(D_i^2))(D_i-q)^{-1}$ to the exact localized canonical charge equation for $p^{1/2}\zeta_iU_iu$. The pole is outside this multiplier. Its weighted graph norm is uniform. The new source $[D_i,p^{1/2}\zeta_i]U_iu$ has norm bounded by $p^{1/2}\mathcal R^{-1}$ times the ordinary coefficient; the intrinsic and scalar sources are stronger. Equation (5) requires the square of this error, giving exactly the sixth margin. The same reasoning applies to the direct free coefficient. Inserting or removing $\kappa$ on the product energy band has this same squared error bound. Nonlocal filter leakage uses a larger collar before restriction and is rapidly decaying.

Finally apply the actual physical capture identity, with its complete physical discard and scalar compatibility defect, to the vector multiplied by $p^{1/2}$. Localized synthesis is bounded on this weight, and the extra multiplier commutators have one inverse radius. This gives the last line, together with the same product-energy margin. The cutoff version of the $P_\nu$ observation differs from $v_{\nu,i}$ by the positive-weight recovery defect and the fixed child's rapid tail. These are covered by the displayed margins. The bounded-radius derivative rows are bounded by local ellipticity for $(Q-q)u=g$, hence by a slightly larger compact $L^2$ norm and $F_a$.

This accounts for the original root gates, the complete tail, the restricted compact normal complement, the scalar defect, the near geometric connection, the regular overlap, the child dilation and bounded escape currents, the product-energy error, and the physical core. Summing the table and taking the minimum (17) proves (18).

## Uniform compact-core estimate

Set $a=\sigma=s\in(1,5/4)$. Then $\beta=0$, and $A_{s,R}$ and $QA_{s,R}$ are bounded on $L^2_{-s}$ uniformly in $R$. For $u=(Q-q)^{-1}\Pi g$, the exact commutator identity and (3) give

$$
|\langle u,i[H_3,A_{s,R}]u\rangle|
\le C\|\mathcal R^sg\|U_s
+C|\operatorname{Im}q|\,\|u\|^2.
\tag{19}
$$

The second term is also at most $C\|\mathcal R^sg\|U_s$, because self-adjointness of $Q$ yields

$$
|\operatorname{Im}q|\,\|u\|^2
\le |\langle u,\Pi g\rangle|
\le C U_s\|\mathcal R^sg\|.
\tag{20}
$$

The projection preserves these weights by the established parent point moments. The first term in (19) is the pairing of $g$ with $QA_{s,R}u+\bar qA_{s,R}u$, with the harmless convention-dependent conjugation; no $Qg$ is used.

Let $R\to\infty$ in (18), using monotone convergence for its nonnegative mass terms. Apply the actual threshold-coefficient compact-core estimate from the preceding note to each $v_{\nu,i}$. Its tolerance can be arbitrarily small, uniformly in $q$. Choose that tolerance small, then $L$ sufficiently large to absorb the last term of (18), and use Young's inequality in (19). The result is

$$
\boxed{
\|\mathcal R^{-s}u\|
\le C_s\left(\|\mathcal R^sg\|+\|\chi_{L_s}u\|\right),
\qquad 1<s<\frac54.
}
\tag{21}
$$

The same estimate holds before the harmless physical energy decomposition, after enlarging the constant. This is the full physical compact-core estimate; the continuous child sector has been controlled by the weighted child current rather than removed.

## Null-sequence classification

Suppose the corresponding reduced charge resolvent bound fails. After normalization there are

$$
u_n=(Q-q_n)^{-1}\Pi g_n,
\qquad U_s(u_n)=1,
\qquad \|\mathcal R^sg_n\|\longrightarrow0.
\tag{22}
$$

One can take $q_n\to q_0$. A limit at a different nearby real energy is excluded by the accepted reduced nonthreshold estimate; a limit off the real axis is excluded by the ordinary resolvent bound. The local elliptic estimate and (21) give, after passage to a subsequence, a nonzero local strong limit $u$, with

$$
(Q-q_0)u=0,\qquad u\in L^2_{-s},\qquad \Pi u=u
\quad\text{in the weighted pairing sense}.
\tag{23}
$$

The last assertion follows by testing against the finite parent point basis. Every such vector belongs to $L^2_s$, since its available moments extend to all exponents below $5/2$. Its tail pairing with the uniformly bounded $u_n$ therefore tends to zero uniformly.

The fixed-threshold Green estimate applied to the actual projected equation gives

$$
v_{\nu,i}[u]\in L^2_{1/2-s}(c_i).
\tag{24}
$$

Choose

$$
\max\{1/2,s-1/2\}<\sigma_1<1.
\tag{25}
$$

For each fixed $R$, use (18) on $u_n$ with $a=s$ and $\sigma=\sigma_1$. The bounded operator $A_{\sigma_1,R}$ makes its commutator expectation tend to zero by (19)--(20), now with a constant allowed to depend on $R$. The negative point-observation term converges: its child factor is finite rank, its center multiplier has the extra fixed-$R$ decay, and local elliptic compactness handles the bounded region. Its limit is bounded uniformly in $R$ by (24). The core and error terms remain bounded independently of $R$. Fatou followed by monotone convergence therefore gives

$$
u\in L^2_{-\sigma_1}.
\tag{26}
$$

Apply the homogeneous forced-root and point-equation estimates anew to this improved weight. They give $v_{\nu,i}[u]\in L^2_{1/2-\sigma_1}$. Choose

$$
\max\{\sigma_1-1/2,s-3/4\}<\sigma_2<1/2.
\tag{27}
$$

This interval is nonempty because $\sigma_1<1$ and $s<5/4$. In (18) still use the original sequence and the original bound $a=s$, but now take $\sigma=\sigma_2$. The critical margin is

$$
\frac52-2s-(1-2\sigma_2)
=\frac32-2s+2\sigma_2>0,
\tag{28}
$$

and $\sigma_2>s-1$ also holds. For each fixed $R$, $A_{\sigma_2,R}$ is bounded, so its commutator expectation again tends to zero. The newly improved point coefficient makes the limiting negative observation uniformly bounded in $R$. The same Fatou argument yields

$$
u\in L^2_{-\sigma_2},\qquad \sigma_2<1/2.
\tag{29}
$$

The order of limits is essential: first take the null-sequence limit for each fixed bounded field, then let its saturation radius tend to infinity. No uniform operator bound for $A_{\sigma_2,R}$ in $R$ is asserted.

The final step can now be performed on the homogeneous limit itself. The point equation with $a=\sigma_2$ gives $v_{\nu,i}[u]\in L^2_{1/2-\sigma_2}\subset L^2$. Take $\sigma=0$ in (18), with $a=\sigma_2$. Its margins are positive, since $\beta=1$ and $3/2-2\sigma_2>0$.

For fixed $R$, the homogeneous virial identity is legitimate at this improved weight. Indeed, put $\widetilde u_T=\Phi_1\chi(\mathcal R/T)u$. Its source is $g_T=\Phi_1[Q,\chi_T]u$. For $a=\sigma_2$, both source norms required by (18) tend to zero: before the bounded weighted filter, the $\mathcal R^{1-a}$ norm is bounded by the $\mathcal R^{-a}$ annular tail of $u$, and the $\mathcal R^a$ norm has the additional factor $T^{2a-1}$. Thus $F_a(g_T)\to0$. Boundedness of $A_{0,R}$ and $QA_{0,R}$ also gives

$$
|\langle \widetilde u_T,i[H_3,A_{0,R}]\widetilde u_T\rangle|
\le C_R T^{2\sigma_2-1}U_{\sigma_2}^2
\longrightarrow0.
\tag{30}
$$

This is a charge-product estimate: the source has norm $O(T^{\sigma_2-1})$, while the cutoff vector has norm $O(T^{\sigma_2})$. It does not substitute a flat gradient for the physical charge. The filtered cutoff converges to $u$ in the weighted local graph; all negative terms in (18) are integrable at this weight. Passing first $T\to\infty$ and then $R\to\infty$ proves

$$
u\in L^2.
\tag{31}
$$

Charge closedness now makes $u$ an actual parent eigenvector at $q_0$, hence an $H_3$ eigenvector at $\nu$. For example, the ordinary radial cutoffs converge in $L^2$ and their charge images converge to $q_0u$. This contradicts (23) and the nonzero local limit. The contradiction proves the reduced charge resolvent bound near $q_0$.

The same proof works near $-q_0$. Factoring the Hamiltonian resolvent,

$$
(H_3-z)^{-1}\Pi
=\frac{1}{2q}\left[(Q-q)^{-1}-(Q+q)^{-1}\right]\Pi,
\qquad q^2=z,
\tag{32}
$$

gives (1), since $q$ stays away from zero. The finite parent projection commutes with the selected charge, as it is a sum of actual full Hamiltonian eigenspaces.

## Propagation consequence

Let $\varphi$ be supported in the small positive window of (1). The uniform sandwiched resolvent bound gives the corresponding Kato smoothing estimate

$$
\int_{\mathbb R}
\|\mathcal R^{-s}e^{-itH_3}\Pi\varphi(H_3)f\|^2\,dt
\le C_{s,\varphi}\|f\|^2,
\qquad s>1.
\tag{33}
$$

Thus for a bounded cutoff $\chi_L$ supported where $\mathcal R\lesssim L$,

$$
\int_{\mathbb R}
\|\chi_Le^{-itH_3}\Pi\varphi(H_3)f\|^2\,dt
\le C_{\eta,\varphi}L^{2+\eta}\|f\|^2,
\qquad 0<\eta<\frac12.
\tag{34}
$$

This uses $s=1+\eta/2$. The exact exponent $2$ would require an endpoint estimate not proved here. A compact positive energy interval meets only finitely many positive child point thresholds; a finite smooth spectral partition combines (33)--(34) with the accepted nonthreshold estimates on the remaining pieces. This supplies a physical rank-three propagation input through those fixed thresholds, with fixed-rank and fixed-window constants. It does not provide a uniform rank bound or a zero-energy statement.

Norm boundary continuity at a positive child threshold remains a separate issue. Stronger weights and local compactness give precompactness of the sandwiched family, but the above null-sequence argument alone does not identify different inhomogeneous clusters. No such identification is used for (33)--(34).
