# Point penalty uniform crossover

Date: 2026-10-20. Batch: 060. Status: the actual rank-three reduced second-moment penalty has the uniform crossover scale at an isolated positive child opening. The new lower bound uses the fixed physical opening extraction and its weighted source, rather than a shrinking physical energy filter or a quantitative global Mourre constant. New deductions await independent review. No parent eigenvector is constructed.

The unit [ENTRY](../ENTRY.md) was read fully. The forum is closed and there is no partner unit. Inputs are the [critical threshold estimate](su3-positive-threshold-endpoint.md), the complete fixed current and opening concentration in [threshold limit](point-penalty-threshold-limit.md), the finite physical column in [opening dressing](opening-threshold-fast-dressing.md), and the uniform upper construction in [nonthreshold scale](point-penalty-nonthreshold-scale.md#upper-crossover-near-a-positive-child-threshold). The finite normal jet and earlier checks are not rerun.

## Result

Fix an actual positive SU(2) child eigenvalue \(\tau\). Put

$$
H=H_3,\qquad \rho=\langle X\rangle,\qquad
P=\mathbf1_{\{\tau\}}(H),\qquad Q=1-P,\qquad
d=\operatorname{rank}P.
\tag{1}
$$

The projection \(P\) is the complete true parent projection at \(\tau\), and it may vanish. Choose a positive neighborhood of \(\tau\) containing no other child point energy and no other parent eigenvalue. Both choices are possible by the established local finiteness results. In particular the critical estimate holds there with this one fixed \(Q\).

On \(D(H)\cap D(\rho)\cap Q\mathcal H\), consider

$$
\mathfrak a_{\delta,\tau+\kappa}[u]
=\|(H-\tau-\kappa)u\|^2+\delta\|\rho u\|^2.
\tag{2}
$$

Let \(\lambda_j^Q(\delta,\tau+\kappa)\) denote its ordered compact-resolvent levels. There are \(\delta_0,\kappa_0,c>0\), and for each fixed \(j\) a constant \(C_j<\infty\), such that

$$
\boxed{
c\bigl(\delta^{2/3}+\sqrt{\kappa\delta}\bigr)
\le \lambda_j^Q(\delta,\tau+\kappa)
\le C_j\bigl(\delta^{2/3}+\sqrt{\kappa\delta}\bigr),
\quad
0<\delta\le\delta_0,\quad 0\le\kappa\le\kappa_0.
}
\tag{3}
$$

The lower constant is independent of \(j\). The upper constants concern each fixed finite number of levels. All constants may depend on the actual opening \(\tau\). This is a comparison of scales, not an asymptotic leading constant when \(\kappa\delta^{-1/3}\to\infty\).

For the full physical penalty, the same argument also gives

$$
c\bigl(\delta^{2/3}+\sqrt{\kappa\delta}\bigr)
\le \lambda_{d+j}(\delta,\tau+\kappa)
\le C_{d+j}\bigl(\delta^{2/3}+\sqrt{\kappa\delta}\bigr).
\tag{4}
$$

The codimension \(d\) in this statement does not assert that the true parent band occupies the first \(d\) positions throughout the crossover. Its detuned residual contribution is \(\kappa^2\), which can lie above many continuum penalty levels.

## Critical residual bound and the missing regime

Write

$$
\eta=\|(H-\tau-\kappa)u\|,\qquad
M=\|\rho u\|,\qquad \|u\|=1,\quad Qu=u.
$$

The uniform critical resolvent estimate and the imaginary-resolvent identity give

$$
\|\rho^{-1}u\|^2\le C\eta
\tag{5}
$$

for \(\eta\le1\), uniformly in the chosen energy neighborhood. The homogeneous version has the factor \(\|u\|\) on the right. This is the actual reduced residual estimate proved in [continuum scale](point-penalty-continuum-scale.md#resolvent-to-residual-inequality). It uses the unweighted residual and the fixed physical projection (1).

Since \(M\|\rho^{-1}u\|\ge1\), equation (5) implies

$$
\eta^2+\delta M^2\ge c_0\delta^{2/3}
\tag{6}
$$

uniformly in \(\kappa\). Residuals larger than one are harmless after decreasing \(\delta_0\). This settles the scale in (3) when \(\kappa\le\delta^{1/3}\).

The additional physical assertion needed above that range is:

$$
\boxed{
\text{There are }\epsilon_*,c_*,\kappa_*>0\text{ such that }
0<\kappa\le\kappa_*,\quad
\eta\le\epsilon_*\kappa
\quad\Longrightarrow\quad
\eta M\ge c_*\sqrt\kappa .
}
\tag{7}
$$

The proof below establishes (7) by excluding a sequence with

$$
\kappa_n\downarrow0,\qquad
\frac{\eta_n}{\kappa_n}\longrightarrow0,\qquad
\frac{\eta_nM_n}{\sqrt{\kappa_n}}\longrightarrow0.
\tag{8}
$$

Indeed, failure of (7) for every positive triple would allow such a sequence by taking all three candidate constants to zero. The constants obtained this way are qualitative; no numerical current margin is asserted.

## Fixed physical filtering and opening concentration

Assume a sequence (8) exists. Choose one real smooth physical energy factor \(F(H)\), equal to one on a fixed neighborhood of \(\tau\), supported in the isolated neighborhood above, and with \(0\le F\le1\). Set

$$
e_n=\tau+\kappa_n,\qquad v_n=F(H)u_n.
$$

The spectral theorem and the established bounded commutator \([\rho,F(H)]\) give

$$
\begin{aligned}
\|v_n-u_n\|&\le C\eta_n,&
\|(H-e_n)v_n\|&\le\eta_n,\\
\|\rho v_n\|&\le M_n+C,&
\|\rho^{-1}v_n\|^2&\le C\eta_n.
\end{aligned}
\tag{9}
$$

Thus \(\|v_n\|\to1\), \(Qv_n=v_n\), and \(v_n\rightharpoonup0\). For the last assertion, the norm on every fixed physical ball tends to zero by (9), and compactly supported Hilbert vectors are dense. Neither a shrinking physical filter nor a rate for its spatial commutator is used.

The fixed complete-band current used in [threshold limit](point-penalty-threshold-limit.md#concentration-in-the-actual-opening) applies to this sequence. For every fixed averaging error \(\epsilon_{\rm av}>0\), it gives a self-adjoint physical current \(A_{\epsilon_{\rm av}}\) with

$$
\begin{aligned}
F(H)i[H,A_{\epsilon_{\rm av}}]F(H)
&\ge c\,F(H)(1-II^*)F(H)
-C\epsilon_{\rm av}F(H)^2+K_{\epsilon_{\rm av}},\\
\|A_{\epsilon_{\rm av}}w\|
&\le C_{\epsilon_{\rm av}}\|\rho w\|,
\qquad K_{\epsilon_{\rm av}}\in\mathcal K.
\end{aligned}
\tag{10}
$$

Here \(I=\chi_0I_\tau\) is the actual normalized complete opening embedding, including its fixed inner cutoff; \(0\le II^*\le1\). The corrected child current vanishes exactly on the complete point fiber at \(\tau\). The other child point fibers, the continuous child, and the regular three-singleton region have a fixed positive speed on this fixed total-energy neighborhood. The physical density, output cutoffs, signed overlap comparison and actual frame identifications are the ones in the cited construction.

The current expectation on \(v_n\) is bounded by

$$
2C_{\epsilon_{\rm av}}\eta_n(M_n+C)\longrightarrow0.
$$

The compact expectation tends to zero by weak escape. First taking \(n\to\infty\) with the averaging choice fixed and then \(\epsilon_{\rm av}\downarrow0\) gives

$$
\|v_n-II^*v_n\|\longrightarrow0.
\tag{11}
$$

Only qualitative concentration is needed here. No small compact remainder is compared directly with \(\sqrt{\kappa_n}\).

The same fixed model-energy insertion used in the threshold-limit proof puts the extracted opening kinetic energy near zero: for each fixed \(b>0\), its part with \(T>b\) tends to zero after choosing a fixed physical interval narrower than \(b\). The comparison error is compact and therefore vanishes on this sequence. This is not a claim of \(\kappa_n\)-scale kinetic localization. That stronger statement will be proved from the actual source equation below.

## Global weighted finite-column slot

Use the global covariant finite column, with its fixed smooth inner cutoff,

$$
W=I_\tau+X_7,\qquad
B=HW-W(\tau+T),\qquad
T=-\Delta_y/2,\qquad r_y=\langle y\rangle.
\tag{12}
$$

The notation in (12) includes the inner cutoff in \(W\) and its true commutator in \(B\). Thus \(W\) agrees with the stated finite column on the far exterior. All opening charts are glued with their actual transitions. Let \(\chi\in C_c^\infty(\mathbb R)\) be real, equal to one near zero. Products involving \(W^*\) or \(B^*\) below are defined by adjunction from their fixed-momentum columns.

The finite-source estimate supplies \(X_7=O(r_y^{-3/2})\) and \(B=O(r_y^{-3})\), from a fixed finite center Sobolev graph to physical \(L^2\), with the differentiated coefficient bounds used in the localized adjoint estimate of the threshold-limit proof. Here the following global weighted versions are needed:

$$
\boxed{
\begin{aligned}
\|r_y^{-1}\chi(T)W^*v\|
&\le C\|\rho^{-1}v\|,\\
\|r_y\chi(T)W^*v\|
&\le C\|\rho v\|,\\
\|r_y^2\chi(T)B^*v\|
&\le C\|\rho^{-1}v\|.
\end{aligned}
}
\tag{13}
$$

The third line is an essential source-slot estimate; it is stronger than quoting an unweighted annular remainder. Its proof is as follows.

After the accepted finite ordering of the column, each term of \(B\) is a finite center derivative with a finite child/fast output column. On an exterior annulus its output-fiber norm is \(O(r_y^{-3})\). The actual internal and fast output cutoffs place that output in the proper tube. Consequently

$$
\rho\asymp r_y
\tag{14}
$$

on its support, with fixed constants. The upper comparison uses the true cutoff \(|B_{\rm child}|<c r_y\) and the compact fast collar; it is not inferred merely from normalization of a child eigenvector. The positive child is Schwartz, so all the finite child words and the cutoff derivatives in this column have the required fiber bounds. The physical input in the adjoint estimate remains arbitrary and need not satisfy a child cutoff.

For every fixed center multi-index \(\alpha\), the operator \(\partial_y^\alpha\chi(T)\) has a Schwartz convolution kernel. Therefore

$$
r_y^{-2}\partial_y^\alpha\chi(T)r_y^2
\tag{15}
$$

is bounded on the full opening \(L^2\) space: the weight ratio is bounded by a fixed polynomial of the separation of the two kernel variables, and that polynomial is integrable against the kernel. Combining (14), the \(r_y^{-3}\) coefficient, and (15) proves

$$
\rho B\chi(T)r_y^2\in\mathcal B.
\tag{16}
$$

The inner-interface terms have output in a fixed physical ball after the actual proper-tube cutoffs. Their finite center derivatives followed by \(\chi(T)\) have the same bound, since the fixed kernel has arbitrarily decreasing tails in its other center variable. The rapid neck terms obey (16) as well. Thus no inner conormal source has been discarded, and no compact term has been silently assigned a far-tail power.

Taking the adjoint of (16) proves the third line of (13), including against input with unbounded child coordinates. The factor \(\rho\) was estimated on the actual column output before taking that adjoint. The first two lines follow in exactly the same way from the bounded isometric leading column, the \(r_y^{-3/2}\) correction, both comparisons in (14), and the fixed smooth kernel. The constants in (13) are independent of \(\kappa_n\). All momentum smoothing here is fixed.

Put

$$
f_n=\chi(T)W^*v_n.
\tag{17}
$$

The opening concentration, the fixed kinetic cutoff, and \(W-I=O(r_y^{-3/2})\) give

$$
\|f_n\|\longrightarrow1.
\tag{18}
$$

The needed replacement of \(W\) by \(I\) is compact after the fixed momentum factor: its exterior norm tends to zero, and its fixed-radius truncation is compact by its finite smooth fiber and center kernel. Weak escape therefore removes that replacement error. This is the same actual normalization argument used for the bounded-detuning limit; no multiplicity is assigned to overlapping direction charts.

Define

$$
g_n=\chi(T)W^*(H-e_n)v_n,\qquad
b_n=\chi(T)B^*v_n.
$$

The exact adjoint column equation and (9), (13) yield

$$
\boxed{
\begin{aligned}
(T-\kappa_n)f_n&=g_n-b_n,\\
\|g_n\|&\le C\eta_n,&
\|r_y^2b_n\|&\le C\sqrt{\eta_n},\\
\|r_y^{-1}f_n\|&\le C\sqrt{\eta_n},&
\|r_y f_n\|&\le C(M_n+1).
\end{aligned}
}
\tag{19}
$$

The equation holds globally in the opening coordinates, including the actual fixed inner interface through \(b_n\). Its right side is in \(L^2\). Also \(f_n\) has fixed compact Fourier support, by (17). Thus all the free kinetic and current pairings below have their stated operator domains.

## Kinetic energy and shell mass

Pair (19) with \(f_n\). The source pairing has the stronger estimate

$$
|\langle f_n,b_n\rangle|
\le \|r_y^{-2}f_n\|\,\|r_y^2b_n\|
\le C\eta_n.
$$

Since \(\|f_n\|\) is bounded, it follows that

$$
\langle f_n,Tf_n\rangle
=\kappa_n\|f_n\|^2+O(\eta_n),
\qquad
\|\nabla f_n\|\le C\sqrt{\kappa_n}.
\tag{20}
$$

The last inequality uses \(\eta_n=o(\kappa_n)\). It is a consequence of the physical equation, rather than an assumed shrinking momentum cutoff.

Fix a large number \(b\), to be chosen independently of \(n\), and set

$$
L_n=b\kappa_n^{-1/2},\qquad
h_n=\theta(y/L_n)f_n,
\tag{21}
$$

where \(\theta\) is a smooth radial function equal to zero on \(|y|\le1\) and one on \(|y|\ge2\). Equation (19) gives

$$
\|h_n-f_n\|
\le C L_n\|r_y^{-1}f_n\|
\le Cb\sqrt{\eta_n/\kappa_n}
\longrightarrow0.
\tag{22}
$$

The exact free cutoff commutator is
\([T,\theta_L]=-\nabla\theta_L\cdot\nabla-(\Delta\theta_L)/2\).
Using (19)--(20),

$$
\begin{aligned}
\|(T-\kappa_n)h_n\|
&\le C\eta_n
+C L_n^{-2}\sqrt{\eta_n}
+C L_n^{-1}\sqrt{\kappa_n}
+C L_n^{-2},\\
\limsup_{n\to\infty}
\kappa_n^{-1}\|(T-\kappa_n)h_n\|
&\le C/b+C/b^2.
\end{aligned}
\tag{23}
$$

In the second term, the true source is estimated on the exterior support by \(r_y^{-2}\le C L_n^{-2}\), after its weighted bound in (19). It is never compared in unweighted norm with an arbitrarily tiny \(\eta_n\).

Let

$$
E_n=\mathbf1_{[\kappa_n/2,\,3\kappa_n/2]}(T).
$$

The spectral theorem gives
\(\|(1-E_n)h_n\|\le2\kappa_n^{-1}\|(T-\kappa_n)h_n\|\).
Choose \(b\) sufficiently large in (23), and then let \(n\to\infty\). Equations (18), (22) imply

$$
\liminf_{n\to\infty}\|E_nf_n\|^2\ge\tfrac12.
\tag{24}
$$

The shell projection is used only to read the free kinetic mass after the physical extraction. No such shrinking factor is applied to \(H\), \(W\), or a physical position commutator.

## Free velocity and the physical source pairing

For each fixed \(\kappa>0\), put

$$
v_\kappa(p)=\frac{p}{\sqrt{\kappa+|p|^2/2}},
\qquad
a_\kappa=\tfrac12(y\cdot v_\kappa+v_\kappa\cdot y).
\tag{25}
$$

The velocity has norm at most \(\sqrt2\), and

$$
\begin{aligned}
a_\kappa
&=y\cdot v_\kappa-\tfrac i2 d_\kappa(p),\\
d_\kappa(p)
&=\frac9{\sqrt{\kappa+T}}
-\frac{T}{(\kappa+T)^{3/2}},\\
i[T,a_\kappa]
&=\frac{2T}{\sqrt{\kappa+T}}.
\end{aligned}
\tag{26}
$$

In particular,

$$
\|a_\kappa f\|
\le C\bigl(\|r_yf\|+\kappa^{-1/2}\|f\|\bigr).
\tag{27}
$$

There is a second bound whose constant is uniform in \(\kappa\):

$$
\boxed{
\|r_y^{-2}a_\kappa f\|
\le C\|T^{1/2}f\|.
}
\tag{28}
$$

To prove it, apply the nine-dimensional Hardy inequality to each component of \(v_\kappa f\):

$$
\|r_y^{-1}v_\kappa f\|
\le C\|\nabla v_\kappa f\|
\le C\|T^{1/2}f\|.
$$

For the divergence term use the nine-dimensional Rellich inequality. Its scalar multiplier satisfies

$$
|t\,d_\kappa(t)|\le C\sqrt t,\qquad t\ge0,
$$

so

$$
\|r_y^{-2}d_\kappa f\|
\le C\|\Delta(d_\kappa f)\|
\le C\|T^{1/2}f\|.
$$

These two inequalities prove (28). They apply componentwise to the complete finite opening fiber and require no angular truncation. Replacing the homogeneous weights \(|y|^{-1},|y|^{-2}\) in Hardy and Rellich by the smaller weights \(r_y^{-1},r_y^{-2}\) is legitimate. The dimension nine is safely above both critical dimensions.

For domain precision, choose one fixed smooth \(\chi_1(T)\), equal to one on a neighborhood of the Fourier support of \(\chi(T)\), and use

$$
\widehat a_\kappa=\chi_1(T)a_\kappa\chi_1(T).
$$

In Fourier coordinates this is the symmetric transport operator for the smooth compactly supported velocity \(\chi_1(T)^2v_\kappa\). Its complete flow gives a self-adjoint realization, with \(D(y)\) in its domain. For each fixed \(\kappa\), its commutator with \(T\) is the bounded multiplier
\(\chi_1(T)^2\,2T/\sqrt{\kappa+T}\).
The usual bounded-current identity therefore holds on \(D(T)\cap D(y)\), by core approximation or bounded generator regularization. Since \(f_n\) has Fourier support inside the plateau of \(\chi_1\), both \(\widehat a_{\kappa_n}f_n=a_{\kappa_n}f_n\) and the current in (26) hold on this vector. No estimate uniform in a regularization parameter is replaced by an unproved domain product.

Apply this free identity to the exact physical source equation (19). It gives

$$
\begin{aligned}
\left\langle f_n,
\frac{2T}{\sqrt{\kappa_n+T}}f_n\right\rangle
&\le 2|\langle g_n,a_{\kappa_n}f_n\rangle|
+2|\langle b_n,a_{\kappa_n}f_n\rangle|\\
&\le C\eta_n(M_n+1+\kappa_n^{-1/2})
+C\sqrt{\eta_n}\,\sqrt{\kappa_n}.
\end{aligned}
\tag{29}
$$

For the last source pairing, retain its two different weights:

$$
|\langle b_n,a_{\kappa_n}f_n\rangle|
\le \|r_y^2b_n\|\,
\|r_y^{-2}a_{\kappa_n}f_n\|
\le C\sqrt{\eta_n}\,\|T^{1/2}f_n\|.
$$

Equations (20), (28) give exactly the last term of (29). In particular the interaction is paid by the critical weighted residual and the extracted kinetic energy, even if the raw local \(r_y^{-3}\) source is much larger than \(\eta_n\) on some region.

By (24), the left side of (29) is at least \(c\sqrt{\kappa_n}\). After dividing the right side by \(\sqrt{\kappa_n}\), all its terms tend to zero:

$$
C\frac{\eta_nM_n}{\sqrt{\kappa_n}}
+C\frac{\eta_n}{\kappa_n}
+C\sqrt{\eta_n}
\longrightarrow0.
\tag{30}
$$

This contradicts (29), excludes (8), and proves (7).

The argument uses a self-adjoint free current on an actual physical extraction and the exact physical source identity. It does not assert a new globally strict physical conjugate operator with a uniform \(\kappa\)-dependent Mourre constant. The existing global current is needed only for the qualitative concentration (11).

## Uniform lower scale

Decrease \(\kappa_0\) to the constant in (7). If \(\delta\le\kappa^3\), split normalized vectors into two cases. When \(\eta>\epsilon_*\kappa\),

$$
\eta^2+\delta M^2
\ge\epsilon_*^2\kappa^2
\ge\epsilon_*^2\sqrt{\kappa\delta}.
$$

When \(\eta\le\epsilon_*\kappa\), use (7) and the arithmetic-geometric mean inequality:

$$
\eta^2+\delta M^2
\ge2\sqrt\delta\,\eta M
\ge2c_*\sqrt{\kappa\delta}.
$$

Together with (6), these prove a fixed positive multiple of the sum in (3). If \(\delta\ge\kappa^3\), then
\(\sqrt{\kappa\delta}\le\delta^{2/3}\), and (6) alone gives that sum. The case \(\kappa=0\) is included in (6).

Homogeneity yields the lower form inequality on all of \(Q\mathcal H\), and min-max gives every reduced lower level in (3). This proof supplies constants on a whole two-parameter neighborhood; it is not an exchange of two pointwise limits. On any additional fixed compact interval of positive detunings avoiding the next child or parent point energy, the already established strict-current estimate and a finite cover provide the usual uniform square-root lower bound. No such extra interval is needed for the local result (3).

## Recovery and projection

For completeness, the already proved moving annular packets in the actual positive-child column satisfy, uniformly for \(0\le\kappa\le\kappa_0\),

$$
\begin{aligned}
\|v_{R,\kappa}\|&=1,\\
\|(H-\tau-\kappa)v_{R,\kappa}\|
&\le C(\sqrt\kappa R^{-1}+R^{-2}+R^{-3}),\\
\|\rho v_{R,\kappa}\|&\le CR.
\end{aligned}
\tag{31}
$$

The packets use radial oscillation and a fixed normalized angular vector in the complete opening. For any fixed number of packets, sufficiently separated physical shells give the corresponding finite-dimensional estimates. The actual output cutoffs and covariance are retained. One nonzero angular vector suffices on the unrestricted physical space.

Projection by the same \(Q\) preserves these estimates up to fixed constants. The overlap with \(P\) tends uniformly to zero on the finite packet span because \(P\) is finite dimensional and the supports escape to \(\rho\ge cR\), independently of the radial oscillation. Thus the projected Gram matrix tends to the identity. Since \(Q\) reduces \(H\), it cannot increase the residual norm. Also \(\rho P\) is bounded by the actual parent moment theorem, so

$$
\|\rho Qv\|\le\|\rho v\|+C\|v\|.
$$

Choose

$$
R=\max\{\delta^{-1/6},(\kappa/\delta)^{1/4}\}.
\tag{32}
$$

This tends to infinity uniformly in \(\kappa\) as \(\delta\downarrow0\), and (31) gives

$$
\mathfrak a_{\delta,\tau+\kappa}[Qv]
\le C\bigl(\delta^{2/3}+\sqrt{\kappa\delta}\bigr)
$$

on each normalized finite projected trial space. Min-max proves the upper inequality in (3). The full upper bound in (4) uses \(d+j\) unprojected packets. Its lower bound follows because every \((d+1)\)-dimensional full trial space has a nonzero vector in \(Q\mathcal H\).

## Scope

The result closes the comparison of physical scales for all bounded positive detunings sufficiently near the fixed isolated opening, including \(\kappa\delta^{-1/3}\to\infty\). For bounded values of that ratio, the preceding threshold-limit theorem still supplies the sharper ordered leading constants and multiplicities. Equation (3) does not replace those constants by the free large-detuning asymptotic coefficient.

The argument depends on an actual positive child eigenspace with the finite Schwartz words required by \(W\). It does not extend the finite column to a zero-energy child. The projection \(Q\) removes exactly the true parent eigenspace at \(\tau\); no artificial opening projection is substituted for it. Both fermion parities and the complete physical angular space are retained. A prescribed restricted type needs its separate channel admission.

No positive parent multiplicity is inferred. The high-energy behavior of the constants, inherited higher-rank openings, and the original unbounded positive point-spectrum assertion remain unresolved.
