# Weighted covariant charge defect

Date: 2026-10-12. Status: a full SU(3) projected-charge estimate on a fixed small $2+1$ tube, including the actual moving-slice and cutoff terms. The proof uses the accepted charge and fast-slice identities and the existing covariant fast line. It has not been independently reviewed. The result proves one physical-radius power in the $L^2$ norm of the complete charge defect and of a regularized form residual. It does not prove a first radial moment for the retained channel coefficient.

The subsequent [high-superspin theorem](high-superspin-first-moment.md) combines this estimate with internal coercivity and a single global extraction to prove a $3/2$-weighted boundedly regularized residual and full first spatial moment for actual SU(3) eigenfunctions with $\kappa_3\ge13$ and $E\notin\Sigma_9$. The final discussion below records the limitation of this one-power estimate alone.

Batch-011 update: [threshold complement reconstruction](threshold-complement-reconstruction.md) uses the actual localized eigenvalue equation and the newer retained diagonal cancellation to obtain a complete $5/2$-weighted charge defect on the stated high-superspin support. It includes rapid boundary-shell decay and does not assume that the actual complement is its formal minimizer.

## Result and weight convention

Let $Q_\alpha$ be the sixteen physical SU(3) charges, with $Q_\alpha^2=H_3$ on the physical domain. Let $S_\alpha$ be the exact physical internal-SU(2)-plus-free-center charges, with

$$
S_\alpha^2=K,\qquad K=H_2-\frac12\Delta_y,
$$

where $y\in\mathbb R^9$ is the mass-normalized relative center coordinate. The relative center separation differs from $y$ only by a fixed positive factor.

Fix a sufficiently small invariant conic $2+1$ tube and smooth dyadic cutoffs $a_R$, $R=2^j\ge1$, supported at $|X|\asymp R$ in that tube. Assume bounded overlap and $|\nabla a_R|\le C/R$. Use the exact positive slice density and the covariant fast section of [covariant-fast-moment.md](covariant-fast-moment.md) to define the physical slow extraction $L_R$ of $a_R\phi$.

For every physical charge-domain vector $\phi$, one has $L_R\phi\in D(S_\alpha)$ and

$$
F_{\alpha,R}(\phi):=S_\alpha L_R\phi-L_RQ_\alpha\phi,
$$

with the estimate

$$
\boxed{\quad
\sum_R\|\langle y\rangle F_{\alpha,R}(\phi)\|^2
\le C\bigl(q_3[\phi]+\|\phi\|^2\bigr),
\qquad \langle y\rangle=(1+|y|^2)^{1/2}.
\quad}
\tag{1}
$$

The constant is uniform in the charge index. It may depend on the fixed tube and cutoff family. In particular (1) applies to an actual eigenfunction and to every vector in its finite normalized-charge orbit.

Every $L_R\phi$ and $F_{\alpha,R}(\phi)$ is supported in the same slow-base projection of the support of $a_R$. On that projection,

$$
cR\le |y|\le CR,\qquad |B_{\mathrm{int}}|\le C\delta R.
\tag{2}
$$

Fast contraction integrates out the fast variable and creates no new slow support. Consequently (1) is equivalent, up to fixed constants, to

$$
\sum_R R^2\|F_{\alpha,R}(\phi)\|^2<\infty.
\tag{3}
$$

This is a **finite second spatial moment of the defect**, or **one radius power in its $L^2$ norm**. It is not the stronger assertion $\langle y\rangle^2F\in L^2$, which would correspond to $R^4$ in (3).

For an eigenfunction $H_3\psi=E\psi$, the actual regularized slow form residual

$$
g_R=(1+K)^{-1/2}(K-E)L_R\psi
$$

also satisfies

$$
\boxed{\quad
\sum_R\|\langle y\rangle g_R\|^2<\infty.
\quad}
\tag{4}
$$

Both conclusions hold also with the full slow radius $\rho=(1+|B_{\mathrm{int}}|^2+|y|^2)^{1/2}$ in place of $\langle y\rangle$. The nonthreshold Fourier criterion in [slow-channel-moment.md](slow-channel-moment.md) requires $\langle y\rangle^2g\in L^2$. Equation (4) does not close that criterion.

## Source and extraction

The accepted [fast analysis](../input/openai/threshold-bound-state/sections/04-fast-analysis.tex), its exact slice lemma, neutral fast-line lemma, and displayed remainder formula supply the fixed-slice charge identity. The intrinsic moving-slice identity and its coefficient classes are derived in [positive-energy-projection.md](positive-energy-projection.md), equations (14)–(16). The [covariant-line construction](covariant-fast-moment.md) supplies the section, its oscillator regularity, its commutator-sized fast-charge defect, and the quartic comparison on the tube. All references retain the authority and limitations assigned in [input/README.md](../input/README.md).

Write

$$
X=Rx,\qquad h=R^3,\qquad x=b+\frac{t}{\sqrt h}.
$$

Let $U_R$ be the full unitary slice and dilation map, including its exact density; let $V_R$ be the slow-coordinate unitary dilation from physical slow coordinates to $b$. In a local fast frame, set

$$
u_R=U_Ra_R\phi,\qquad
T_Ru(b)=\langle\chi(b),u(b,\cdot)\rangle_f,\qquad
L_R=V_R^{-1}T_RU_Ra_R,
\tag{5}
$$

where $\chi=\chi_{\mathrm{cov}}$ is the smooth even normalized section. The local frames are only bundle trivializations. Their transitions are unitary and all displayed scalar coefficients define one intrinsic extraction. In particular $L_R$ preserves the ordinary Spin(9) and canonical color-conjugation actions exactly.

On the support in question,

$$
U_RQ_\alpha U_R^{-1}
=R^{-1}\bigl(\sqrt h\,E_\alpha(b)+D_\alpha^s(h)+\mathcal R_{\alpha,R}\bigr),
\qquad
V_RS_\alpha V_R^{-1}=R^{-1}D_\alpha^s(h).
\tag{6}
$$

The slow charge $D_\alpha^s$ retains the entire internal multiplier $h[b_i,b_j]$. The operator $\mathcal R_{\alpha,R}$ contains the exact source remainder and the extra moving-slice terms. Its coefficients are smooth bounded functions of $(b,z)$, $z=t/\sqrt h$, on the fixed compact normalized tube, with the required finite number of derivatives bounded uniformly in $R$.

The relevant source remainder classes are

$$
t^2,\qquad tp_t,\qquad h^{-1/2}tp_b,
$$

and bounded Clifford/density multipliers. The moving slice adds

$$
tp_t,\qquad h^{-1/2}t^2p_t,\qquad h^{-1}t^2p_b,
\tag{7}
$$

as well as bounded terms and terms of size $t/\sqrt h$. The notation includes the bounded smooth coefficients, and hence the higher powers of $z$ incorporated in the exact inverse differential. No truncated Taylor polynomial is substituted for that inverse.

## Uniform regularity of the bra

For every prescribed finite range of oscillator orders, the accepted source gives uniform oscillator moments and parameter derivatives of $P_v(b)$ and of local normalized kernel sections. The construction

$$
A(b)=\int_{S^{15}}P_v(b)\,d\sigma(v),\qquad
P_{\mathrm{cov}}=\mathbf1_{(1/2,\infty)}(A),\qquad
\chi=\frac{P_{\mathrm{cov}}\xi(c)}
{\|P_{\mathrm{cov}}\xi(c)\|}
$$

preserves those bounds on a smaller fixed tube. The isolated spectral contour has a uniform gap, its resolvent derivatives use the same finite parameter bounds, and the denominator is uniformly positive. Thus, for the finitely many orders used below,

$$
\sup_b\bigl(\|\chi(b)\|_{\mathcal W^s}
+\|\partial_b\chi(b)\|_{\mathcal W^s}\bigr)<\infty.
\tag{8}
$$

For the spatial frame, $e=c/|c|$ has bounded derivatives on the normalized scalar-center annulus. Local frame derivatives and the slice density are already accounted for in (6)–(7). The calculation requires only a fixed finite number of oscillator moments; order three controls the largest projected monomial $t^2p_t$.

The commutator estimate from the covariant-line note gives

$$
\|E_\alpha(b)\chi(b)\|_f\le C\kappa(b),\qquad
\kappa(b)^2=\sum_{i<j}|[b_i,b_j]|^2.
\tag{9}
$$

Indeed $E_\alpha P_\alpha=0$, $\|P_{\mathrm{cov}}-P_\alpha\|_{L^2_f\to\mathcal W^1_f}\le C\kappa$, and $E_\alpha:\mathcal W^1_f\to L^2_f$ is uniformly bounded. Fixed graded-Clifford parity factors have norm one and are included in these estimates.

## Projected remainder estimate

Put

$$
n_R=\|u_R\|=\|a_R\phi\|,\qquad
d_R=q_3[a_R\phi]^{1/2}.
$$

The actual localized raw estimate, equation (1) of the projection note, is

$$
\|p_tu_R\|+\|tu_R\|+h^{-1/2}\|p_bu_R\|
\le C(n_R+R^{-1/2}d_R).
\tag{10}
$$

For the projected remainder, every fast derivative may instead be transferred onto the smooth bra and its coefficient. For example, if $c(b,t/\sqrt h)$ has uniformly bounded derivatives, then

$$
\begin{aligned}
\|\langle\chi,c\,t^2u\rangle_f\|&\le C\|u\|,\\
\|\langle\chi,c\,tp_tu\rangle_f\|&\le C\|u\|,\\
\|\langle\chi,c\,t^2p_tu\rangle_f\|&\le C\|u\|,\\
\|\langle\chi,c\,tp_bu\rangle_f\|+
\|\langle\chi,c\,t^2p_bu\rangle_f\|
&\le C\|p_bu\|.
\end{aligned}
\tag{11}
$$

These are $L^2$ norms in the slow variable after fiber contraction. In the fast derivative lines, integration by parts differentiates $\chi$, the polynomial, and $c$; $\partial_tc=h^{-1/2}\partial_zc$ is uniformly bounded. In the slow derivative lines, no derivative is moved onto the unknown slow coefficient: Cauchy–Schwarz in the fast fiber puts the powers of $t$ onto the bra and leaves $\|p_bu\|$. Matrix Clifford coefficients cause no change to this argument.

Since $h\ge1$, equations (7), (8), and (11) give

$$
\boxed{\quad
\|T_R\mathcal R_{\alpha,R}u_R\|
\le C\bigl(n_R+h^{-1/2}\|p_bu_R\|\bigr)
\le C(n_R+R^{-1/2}d_R).
\quad}
\tag{12}
$$

The $h^{-1}t^2p_b$ term is smaller than the displayed slow derivative term. The same is true of the extra $h^{-1/2}t^2p_t$ term after fast integration by parts. This estimate does not use diagonal cancellation at scalar blocks, an exact fast-kernel identity for $\chi$, or a separate unweighted kinetic expectation.

## Exact charge defect identity

The slow potential multipliers commute with contraction against the even fast section. Hence the large $h[b,b]$ terms cancel exactly in $D_\alpha^sT_R-T_RD_\alpha^s$. The only contribution is differentiation of the bra:

$$
(D_\alpha^sT_R-T_RD_\alpha^s)u
=-i\sum_{i,A}\theta_s^A(\gamma^iv_\alpha)
\langle\partial_{b_i^A}\chi,u\rangle_f.
\tag{13}
$$

Combining (6) and (13), and retaining the derivative of the actual physical cutoff, yields

$$
\begin{aligned}
V_RF_{\alpha,R}(\phi)
={}&-R^{1/2}\langle E_\alpha(b)\chi,u_R\rangle_f\\
&-R^{-1}T_R\mathcal R_{\alpha,R}u_R\\
&-iR^{-1}\sum_{i,A}\theta_s^A(\gamma^iv_\alpha)
\langle\partial_{b_i^A}\chi,u_R\rangle_f\\
&+T_RU_R[Q_\alpha,a_R]\phi.
\end{aligned}
\tag{14}
$$

The first line uses the symmetric fast operator to transfer its derivative onto $\chi$. The last line comes from $Q_\alpha(a_R\phi)=a_RQ_\alpha\phi+[Q_\alpha,a_R]\phi$. It includes the annular cutoff and the entire conic tube cutoff, including its overlap with another cluster region.

Equations (8), (9), and (12), together with the exact scalar commutator bound $|[Q_\alpha,a_R]|\le|\nabla a_R|/\sqrt2$, imply

$$
\boxed{\quad
\|F_{\alpha,R}(\phi)\|
\le C R^{1/2}\|\kappa(b)u_R\|
+C R^{-1}n_R+C R^{-3/2}d_R
+C\||\nabla a_R|\phi\|.
\quad}
\tag{15}
$$

This is the complete charge defect, rather than only the frozen-fast contribution.

## Weighted summation and physical support

The [proved tube comparison](covariant-fast-moment.md#quartic-comparison-on-the-tube) states

$$
\sum_{i<j}|[B_{\mathrm{int},i},B_{\mathrm{int},j}]|^2
\le C V_4(X).
\tag{16}
$$

Its proof uses $Y_e=0$ and the outer spectral gap to obtain $V_4(X)\ge cR^2|Y|^2$, then uses $|Y|\le\delta R$ to control $|Y|^4$. This is what prevents cancellation with $[Y_i,Y_j]$ from invalidating (16). The comparison is asserted only on the support inside the fixed small tube.

Since $b_{\mathrm{int}}=B_{\mathrm{int}}/R$, the square of the leading term in (15) obeys

$$
R\|\kappa(b)u_R\|^2
\le C R^{-3}\int V_4(X)|a_R\phi(X)|^2\,dX.
\tag{17}
$$

Multiply the square of (15) by $R^2$ and sum. The four contributions are bounded by

$$
C\left[
\sum_R R^{-1}\int V_4|a_R\phi|^2
+\sum_R n_R^2+\sum_R R^{-1}d_R^2
+\sum_R R^2\||\nabla a_R|\phi\|^2
\right].
\tag{18}
$$

The first term is finite by bounded overlap, $|X|\asymp R$, and the unconditional weighted form estimate

$$
\int\frac{V_4(X)}{\sqrt{1+|X|^2}}|\phi(X)|^2\,dX
\le C\bigl(q_3[\phi]+\|\phi\|^2\bigr).
\tag{19}
$$

The second and fourth terms are bounded by $C\|\phi\|^2$. For the third, the charge Leibniz rule gives

$$
\sum_Rd_R^2
=\sum_R\|Q_\alpha(a_R\phi)\|^2
\le C\bigl(q_3[\phi]+\|\phi\|^2\bigr).
\tag{20}
$$

For an eigenfunction, one may instead use the exact localization identity

$$
d_R^2=E n_R^2+\frac12\||\nabla a_R|\psi\|^2.
$$

Thus (18) proves the $R^2$ estimate for every physical charge-domain input.

It remains to identify this with an actual physical spatial weight. In the intrinsic slice, the slow coordinate consists of the internal tuple $B_{\mathrm{int}}$ and the relative center $y$. The tube and annular support give

$$
|X|^2=|B_{\mathrm{int}}|^2+|y|^2+|Y|^2,\qquad
|B_{\mathrm{int}}|+|Y|\le C\delta R,\qquad |X|\asymp R.
$$

For the fixed sufficiently small $\delta$, this proves (2), and also $\rho\asymp R$. Contraction against the fast bra and its derivatives does not enlarge the slow-base support. Neither does a slow derivative, nor the cutoff commutator in (14). Therefore the same comparability holds for every signed term of (14) and for their sum. This proves (1), with the actual factors $\langle y\rangle$ or $\rho$. There are no fast-fiber tails left in the extracted coefficient or its defect. A physical reconstruction of the fast-line state uses the oscillator-tail bounds from the earlier note and is a separate operation.

Equation (17) also sharpens the earlier frozen-fast statement: the physical leading-fast defect has finite second spatial moment. More generally the projection difference itself satisfies $\sum_RR^p\|(P_{\mathrm{cov}}-P_\alpha)u_R\|^2<\infty$ for $p\le3$, by the same scaling and (19). This strengthening does not improve the weight of the full geometric term $R^{-1}n_R$ in (15).

## Domain justification

First perform the calculation on the physical invariant smooth core. At fixed $R$, the cutoff has compact physical support and vanishes before the slice boundary. Its transformed vector has compact slow support, and the fast contraction of a smooth compactly supported vector against the smooth section is a smooth compactly supported slow equivariant vector. Thus $L_R\phi$ belongs to the slow charge core, and (14) is an ordinary integration-by-parts identity.

For a general physical charge-domain vector $\phi$, take invariant core approximants $\phi_n\to\phi$ in the common charge graph norm. The scalar cutoff preserves that domain. At each fixed $R$, equation (10), applied to differences, controls the slow derivatives appearing in (12). The parameter bounds (8) control the remaining bra operations. The multiplication $\kappa(b)$ is bounded on the fixed normalized base, so the leading term also converges at fixed $R$. Consequently (14) passes to a Cauchy sequence in the slow charge graph norm:

$$
S_\alpha L_R\phi_n=L_RQ_\alpha\phi_n+F_{\alpha,R}(\phi_n).
$$

Closedness of $S_\alpha$ gives $L_R\phi\in D(S_\alpha)$ and the stated identity for $\phi$. The weighted bound follows from (18)–(20), first for finite dyadic sums and then by monotone convergence. No unweighted separate kinetic or quartic expectation is assumed.

In addition, $\sum_R\|L_RQ_\alpha\phi\|^2\le C\|Q_\alpha\phi\|^2$ and (1) imply

$$
(L_R\phi)_R\in D\!\left(\bigoplus_RS_\alpha\right).
$$

Thus the extraction belongs to the genuine direct-sum slow form domain, not merely a distributional coefficient space.

## Eigenfunction orbit and actual form residual

Suppose $E>0$ and $H_3\psi=E\psi$. On this eigenspace define $\Gamma_\alpha=E^{-1/2}Q_\alpha$. The accepted charge algebra gives

$$
\{\Gamma_\alpha,\Gamma_\beta\}=2\delta_{\alpha\beta},\qquad
\|\Gamma_\alpha\psi\|=\|\psi\|.
$$

Every product of these normalized charges remains in the same eigenspace and common charge domain. Their algebraic orbit of a fixed vector is finite dimensional, since ordered products are indexed by subsets of the sixteen generators. For any finite family $\psi_I=\Gamma_I\psi$, (1) applies with the common bound $C(1+E)\|\psi\|^2$ per vector. In particular,

$$
S_\alpha L_R\psi_I
=\sqrt E\,L_R(\Gamma_\alpha\psi_I)+F_{\alpha,R}(\psi_I)
$$

is an actual finite system with the physical weighted defect (1). No projection onto a presumed asymptotic superspin is used here.

For a single $\psi$, applying the charge relation twice gives, in the slow form sense,

$$
(K-E)L_R\psi
=S_\alpha F_{\alpha,R}(\psi)
+F_{\alpha,R}(Q_\alpha\psi).
\tag{21}
$$

For a slow compactly supported test vector $\eta$, the precise interpretation is

$$
\langle S_\alpha\eta,S_\alpha L_R\psi\rangle
-E\langle\eta,L_R\psi\rangle
=\langle S_\alpha\eta,F_{\alpha,R}(\psi)\rangle
+\langle\eta,F_{\alpha,R}(Q_\alpha\psi)\rangle.
$$

The derivative of $F$ need not be an $L^2$ vector. Its regularization is well defined through

$$
g_R=M_\alpha F_{\alpha,R}(\psi)
+M_0F_{\alpha,R}(Q_\alpha\psi),\qquad
M_\alpha=(1+K)^{-1/2}S_\alpha,\quad
M_0=(1+K)^{-1/2}.
\tag{22}
$$

Both operators preserve $L^2_1(y)=\{f:\langle y\rangle f\in L^2\}$ uniformly. To see this directly, Fourier transform in $y$ and write $K(\xi)=H_2+|\xi|^2/2$. The slow charge $S_\alpha(\xi)$ has a bounded constant derivative in $\xi$ and square $K(\xi)$. The symbols $M_0(\xi)$ and $M_\alpha(\xi)$ have bounded operator norms. Their first derivatives do too: differentiating $(1+K(\xi))^{-1/2}$ contributes

$$
-\frac{\xi_j}{2}(1+K(\xi))^{-3/2},
$$

and differentiating $M_\alpha$ adds the bounded term $(1+K(\xi))^{-1/2}\partial_{\xi_j}S_\alpha$. The other term is bounded using $S_\alpha(\xi)^2=K(\xi)$ and $|\xi|^2\le2K(\xi)$. Hence these operator-valued multipliers preserve $H^1_\xi$, equivalently $L^2_1(y)$. The added constant $1$ avoids any zero-energy singularity in this argument. Applying these bounds to (22) and using (1) for $\psi$ and $Q_\alpha\psi$ proves (4).

The full slow-radius version follows without commuting an internal coordinate with an internal spectral projection. Let $b_L$ be smooth bounded truncations of $\rho$, with uniformly bounded gradient and $b_L\uparrow\rho$. Multiplication by $b_L$ preserves the slow physical constraint, and $[S_\alpha,b_L]$ is uniformly bounded. Put $S=S_\alpha$ and $R_t=(S^2+1+t^2)^{-1}$. The strong Stieltjes formulas are

$$
(1+S^2)^{-1/2}=\frac2\pi\int_0^\infty R_t\,dt,\qquad
S(1+S^2)^{-1/2}=\frac2\pi\int_0^\infty SR_t\,dt.
$$

Using $[b_L,S^2]=[b_L,S]S+S[b_L,S]$, the first integrand commutator is bounded by $C(1+t^2)^{-3/2}$ and the second by $C(1+t^2)^{-1}$. Both bounds are integrable and uniform in $L$. Thus $[b_L,M_0]$ and $[b_L,M_\alpha]$ are uniformly bounded. The inequality $\|b_LM_jf\|\le\|M_jb_Lf\|+C\|f\|$ and Fatou's lemma prove preservation of $L^2(\rho^2\,dB\,dy)$. Equation (22) therefore also has the full slow-radius weight. This does not give a second power of $\rho$.

## Regular singleton corollary

The existing invariant regular-singleton extraction in [su3-exterior-threshold.md](su3-exterior-threshold.md#annular-partition) and [superspin-exterior-threshold.md](superspin-exterior-threshold.md) uses the common scalar-center fast vacuum on the normal bundle of the compact regular commuting subset. At fixed distance from the $2+1$ collision stratum, its frozen coefficients, normal-coordinate remainder bounds, bra moments, and first parameter derivatives are uniform. The channel charges are the exact free charges in the two mass-normalized relative center variables, of total dimension eighteen.

There are no internal noncommuting blocks, so $E_\alpha(c)\chi_0(c)=0$ for every charge. The first line of (14) vanishes identically. The projected geometric remainder, bra derivative, and invariant cutoff derivative have exactly the other three bounds in (15). Therefore the same argument gives

$$
\sum_R\|\langle y_{\mathrm{rel}}\rangle
(S_\alpha^{\mathrm{free}}L_R^{\mathrm{reg}}
-L_R^{\mathrm{reg}}Q_\alpha)\phi\|^2
\le C_\delta\bigl(q_3[\phi]+\|\phi\|^2\bigr),
$$

where $|y_{\mathrm{rel}}|\asymp R$ on the slow support. A finite normal-bundle cover and the intrinsic scalar section define the already established ordinary-rotation-equivariant extraction; no new noninvariant angular localization is needed. The fixed partition distance $\delta$ is held positive throughout this estimate. It asserts no uniform constant as the regular region approaches a collision face.

This corollary supplies the same weighted charge-defect input for both pieces of the existing fixed SU(3) cluster partition. Deducing a weighted exact-superspin transfer from it is a separate normalized-charge argument.

## Remaining weight gap

The new estimate completes the full charge-defect calculation at the weight $\langle y\rangle$. The leading frozen-fast term, the moving-slice remainder, the bra derivative, and the annular and tube cutoff derivatives all satisfy the same summable physical estimate.

The retained coefficient may still have an infinite first moment. The previously proved Fourier criterion asks for $\langle y\rangle^2g\in L^2$, one additional radius power beyond (4). The bound $R^{-1}n_R$ from the geometric and cutoff terms cannot be multiplied by $R^2$ in norm and summed without precisely the radial information still being sought. Further cancellation, a different assembled extraction, or another decay argument is needed to improve that weight. The direct-sum estimate alone does not authorize such an improvement, establish weighted superspin transfer, or resolve a threshold channel.
