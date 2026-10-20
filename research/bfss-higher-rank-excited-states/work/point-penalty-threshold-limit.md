# Point penalty threshold limit

Date: 2026-10-20. Batch: 059. Status: a complete leading spectral limit for the physical rank-three second-moment penalty at the scale of an isolated positive child opening. The proof uses concentration in the actual opening, annular compactness, and the finite dressed column. It does not construct a parent eigenvector. New deductions await independent review.

The unit [ENTRY](../ENTRY.md) was read fully. The forum is closed and there is no partner unit. Inputs are the [critical reduced bound](su3-positive-threshold-endpoint.md), the complete child current and physical compression in [nonthreshold continuous resolvent](su3-nonthreshold-continuous-resolvent.md), the normalized global column and finite source estimate in [opening threshold dressing](opening-threshold-fast-dressing.md), and the upper construction in [detuning crossover](point-penalty-detuning-crossover.md). No earlier certificate is rerun.

## Result

Fix an actual positive SU(2) child point energy $\tau$ and put

$$
H=H_3,\qquad \rho=\langle X\rangle,\qquad
P=\mathbf1_{\{\tau\}}(H),\qquad Q=1-P,\qquad d=\operatorname{rank}P.
\tag{1}
$$

The actual normalized opening space is denoted by $\mathscr K_\tau$. It retains the complete child eigenspace, the center Clifford factor, and the physical Weyl and gauge identifications. Directional chart copies of the same field are glued before defining this space. Its free center Hamiltonian is $T=-\Delta_y/2$ in nine dimensions. On this space define

$$
\mathfrak q_a[f]=\|(T-a)f\|^2+\||y|f\|^2,\qquad
\mathcal Q_a^{\rm op}=(T-a)^2+|y|^2,
\qquad a\in\mathbb R.
\tag{2}
$$

Write $\nu_j^\tau(a)$ for its ordered compact-resolvent eigenvalues, with the actual opening multiplicities. In a global coefficient realization these are the scalar nine-dimensional free levels from the preceding note, repeated over the finite physical opening fiber. No multiplicity is assigned to overlapping frame charts.

Let $\lambda_j(\delta,e)$ be the full physical penalty levels for

$$
\mathfrak a_{\delta,e}[u]=\|(H-e)u\|^2+\delta\|\rho u\|^2.
$$

Let $\lambda_j^Q(\delta,e)$ instead denote the levels of this form restricted to $Q\mathcal H$. Then

$$
\boxed{
\delta^{-2/3}\lambda_j^Q
(\delta,\tau+a\delta^{1/3})
\longrightarrow \nu_j^\tau(a)
}
\tag{3}
$$

for every fixed $j$ and $a$. Convergence is uniform for $a$ in each fixed compact real interval.

For the full physical form, let $\Lambda_j(a)$ be the ordered union of $d$ copies of $a^2$ and the complete sequence $\{\nu_j^\tau(a)\}$. Then

$$
\boxed{
\delta^{-2/3}\lambda_j
(\delta,\tau+a\delta^{1/3})
\longrightarrow \Lambda_j(a).
}
\tag{4}
$$

Thus the earlier normalized upper limit has a matching physical lower limit. Equation (4) retains the unknown true parent multiplicity. It does not infer that $d>0$.

The limit concerns bounded $\kappa\delta^{-1/3}$, with $\kappa=e-\tau$. It does not yet give a uniform physical crossover estimate when this ratio tends to infinity.

## Scaled family and radial tightness

Set $\delta=R^{-6}$ and $e_R=\tau+aR^{-2}$. The scaled form is

$$
\mathfrak b_{R,a}[u]
=R^4\|(H-e_R)u\|^2+R^{-2}\|\rho u\|^2.
\tag{5}
$$

Consider any sequence $u_R\in Q\mathcal H$ with bounded norm and bounded (5). Thus

$$
\|(H-\tau)u_R\|=O(R^{-2}),\qquad
\|\rho u_R\|=O(R).
\tag{6}
$$

The critical reduced resolvent estimate, with its fixed projection $Q$, gives the homogeneous version of the residual estimate:

$$
\|\rho^{-1}u_R\|^2
\le C\|(H-\tau)u_R\|\,\|u_R\|
=O(R^{-2}).
\tag{7}
$$

This follows by applying the imaginary resolvent identity with imaginary part comparable to the normalized residual, as in [continuum scale](point-penalty-continuum-scale.md#resolvent-to-residual-inequality). Consequently

$$
\boxed{
\|\mathbf1_{\rho<\epsilon R}u_R\|\le C\epsilon,\qquad
\|\mathbf1_{\rho>MR}u_R\|\le C/M.
}
\tag{8}
$$

The estimates are uniform in $R$, with harmless changes for bounded $R$. In particular $u_R\rightharpoonup0$. They rule out an unobserved component at physical radius $o(R)$ or at radius much larger than $R$. Orthogonality to the true parent space is essential to (7).

We may insert a real smooth physical energy factor $\eta(H)$, equal to one near $\tau$ and with $0\le\eta\le1$. Indeed

$$
\|u_R-\eta(H)u_R\|=O(R^{-2}),\qquad
\|(H-e_R)\eta(H)u_R\|\le\|(H-e_R)u_R\|.
\tag{9}
$$

The established scalar spatial calculus gives $[\rho,\eta(H)]$ bounded, so

$$
\|\rho\eta(H)u_R\|\le\|\rho u_R\|+C\|u_R\|.
$$

Hence this insertion preserves all bounds and does not increase the limiting moment term. It also preserves $Q$. Below $v_R=\eta(H)u_R$ is used when a current or a fixed energy graph is needed.

## Concentration in the actual opening

This is a new consequence of the complete-band current already constructed in the nonthreshold note; it does not require a strict parent current at $\tau$.

Choose a small fixed interval about $\tau$ containing no other child point energy. On a larger admitted child band the corrected child current can be chosen, for every $\epsilon_{\rm av}>0$, so that

$$
i[H_2,a_{2,*}]
\ge 2H_2(1-\pi_2)-\epsilon_{\rm av},
\tag{10}
$$

where $\pi_2$ is the complete finite child point projection, including its ground space. Its current vanishes exactly on each point fiber and has no mixed point/continuous block. On the complete product $H_2+T$, the continuous-child current is therefore at least $2(H_2+T)-\epsilon_{\rm av}$; on a child point fiber $\lambda$, it is $2T$.

After a sufficiently narrow fixed total-energy factor about $\tau$, all these speeds have a uniform positive lower bound except on the complete $\tau$-child opening. For a point $\lambda<\tau$ the outer kinetic energy is bounded below by the fixed gap to $\tau$; a point $\lambda>\tau$ is excluded by the total-energy factor. The regular three-singleton channel has positive total kinetic current as well.

The actual compression, mass comparison, and form-norm spectral insertion of the cited note hold before its final nonthreshold minimum. They therefore give, for a self-adjoint physical current $A_{\epsilon_{\rm av}}$,

$$
\begin{aligned}
\eta(H)i[H,A_{\epsilon_{\rm av}}]\eta(H)
&\ge
c\,\eta(H)(1-II^*)\eta(H)
-C\epsilon_{\rm av}\eta(H)^2+K_{\epsilon_{\rm av}},\\
\|A_{\epsilon_{\rm av}}w\|
&\le C_{\epsilon_{\rm av}}\|\rho w\|,
\qquad K_{\epsilon_{\rm av}}\in\mathcal K.
\end{aligned}
\tag{11}
$$

Here $I=\chi_0I_\tau$ is the actual global Gram-normalized opening embedding, with its fixed inner cutoff. Thus $I^*I=\chi_0^2$, and $II^*$ is a contraction. The normalized realization is the one recorded in [positive threshold reference](positive-threshold-penalty-reference.md#shifted-model); equivalently it is obtained by gluing the column in equation (5) of the dressing note.

To justify the replacement of the local point-fiber lifts by $II^*$ in (11), retain their squared physical partition first. On a deep binary end they are the same normalized finite child section. Their internal-neck differences have arbitrary inverse powers because the child columns are Schwartz. The inner activation difference is at finite physical radius after the original cone cutoffs. Smooth parent energy factors make both differences compact. Directional frame transitions are the actual unitary transitions of one opening field, and are glued exactly rather than estimated as separate inverse-radius errors. These are precisely the normalization and finite-frame qualifications in the cited reference and dressing constructions.

Since $v_R\in D(H)\cap D(\rho)\subset D(A_{\epsilon_{\rm av}})$, the actual bounded-current identity gives

$$
\left|\langle v_R,i[H,A_{\epsilon_{\rm av}}]v_R\rangle\right|
\le
2\|(H-e_R)v_R\|\,
\|A_{\epsilon_{\rm av}}v_R\|
=O_{\epsilon_{\rm av}}(R^{-1}).
\tag{12}
$$

The compact term in (11) tends to zero by weak convergence. First let $R\to\infty$ with the averaging choice fixed, then let $\epsilon_{\rm av}\downarrow0$. It follows that

$$
\langle v_R,(1-II^*)v_R\rangle\longrightarrow0,\qquad
\|v_R-II^*v_R\|\longrightarrow0.
\tag{13}
$$

The second implication uses $0\le II^*\le1$.

The same model-energy insertion shows that $I^*v_R$ concentrates at free center kinetic energy zero. More explicitly, for every fixed $b>0$ choose the physical energy interval narrower than $b$; on the $\tau$ point fiber its model energy is $\tau+T$. The insertion error is compact and hence vanishes on $v_R$. Thus the norm of the part with $T>b$ tends to zero. This step concerns each fixed $b$, not an assumed quantitative $R^{-2}$ kinetic localization.

## Fixed momentum cutoff and exact adjoint equation

Choose a fixed real $\chi\in C_c^\infty(\mathbb R)$, equal to one near zero, and put

$$
W=W_7=I_\tau+X_7,\qquad
B=HW-W(\tau+T),\qquad
f_R=\chi(T)W^*v_R.
\tag{14}
$$

A smooth fixed inner cutoff is included in $W$. Its commutator is included in $B$ as an inner-interface term. All expressions in (14) are defined by adjunction from the bounded column $W\chi(T)$. There is no unrestricted boundedness assertion for the finite differential column $W$ itself.

The accepted finite-source construction gives, on exterior annuli and for one fixed integer $M_0$,

$$
X_7=O(r^{-3/2}):H_y^{M_0}\to L^2_{\rm phys},
\qquad
B=O(r^{-3}):H_y^{M_0}\to L^2_{\rm phys}.
\tag{15}
$$

Their differentiated coefficient bounds and the rapid separated-support kernel of $\chi(T)$ are part of this finite-column estimate. For any fixed annular profile $\beta$, supported in $\epsilon<|z|<M$, they imply the two-sided localized adjoint estimate

$$
\boxed{
\|\beta(y/R)\chi(T)B^*\|_{\mathcal H\to\mathscr K_\tau}
\le C_{\beta,\chi}R^{-3}+O_N(R^{-N}).
}
\tag{16}
$$

Here is the slot argument needed for (16). Split the input of the adjoint column according to whether its center lies in a fixed padded annulus about the output of $\beta(y/R)$. On the padded part, each finite center derivative is moved onto the smooth fixed-momentum kernel, whose Sobolev bounds are fixed; the differentiated coefficients retain their $R^{-3}$ factor. The internal and fast finite columns have their uniformly controlled norms. On the separated part, integration by parts in the smooth momentum kernel gives any prescribed inverse power of $R$, even after the finite number of derivatives in the column. Its coefficients are bounded on the fixed inner region and have polynomial bounds elsewhere. The compact inner-interface term is treated by this same separated estimate. This proves (16) against arbitrary physical Hilbert input. It does not ask that the input have center derivatives.

The corresponding estimates for $X_7$, together with (8), (13), and the fixed kinetic cutoff, give

$$
\|f_R\|^2-\|u_R\|^2\longrightarrow0.
\tag{17}
$$

They also give asymptotic preservation of inner products for any two such families. The original output cutoff and exact density are retained throughout. Finite child tails and the fixed smooth center kernel transfer (8) to $f_R$, with constant enlargements of the two annuli. Thus its dilation

$$
\widetilde f_R(z)=R^{9/2}f_R(Rz)
\tag{18}
$$

is tight in $L^2$ both at zero and infinity.

Taking the distributional adjoint of the exact column identity gives

$$
(T-aR^{-2})f_R
=\chi(T)W^*(H-e_R)v_R-\chi(T)B^*v_R.
\tag{19}
$$

The first operator on the right is bounded on the physical Hilbert space because it is the adjoint of $W\chi(T)$. Combining (6), (16), and (19) proves

$$
\|\beta(y/R)(T-aR^{-2})f_R\|\le C_\beta R^{-2}.
\tag{20}
$$

No commutator of a shrinking cutoff with $H$ is used here. In particular there is no loss of $R^{-1}$ from an uncontrolled physical derivative.

## Strong compactness and lower form

After the exact dilation (18), equation (20) gives a uniform local $H^2$ bound on every compact annulus in $\mathbb R^9\setminus\{0\}$, by the ordinary interior estimate for $-\Delta/2-a$. Rellich compactness there, followed by the two tightness bounds, gives a subsequence with

$$
\widetilde f_R\longrightarrow f
\quad\hbox{strongly in }\mathscr K_\tau,
\qquad
\|f\|=\lim_R\|u_R\|.
\tag{21}
$$

This is the step that rules out loss to unbounded rescaled center momentum. Weak extraction alone would not have sufficed.

The moment has its exact lower comparison. The trace metric gives $\rho^2\ge |y|^2$ on a physical opening fiber, and the normalized extraction is a contraction fiberwise. Moreover $[|y|,\chi(T)]$ is bounded; its kernel is bounded by $|y-y'|$ times a rapidly decreasing kernel. The weighted $X_7$ contribution is bounded uniformly, since $r\,r^{-3/2}$ is bounded on the exterior and the inner part is fixed. Together with the energy filtering estimate after (9), this gives

$$
\||z|f\|^2
\le\liminf_R R^{-2}\|\rho u_R\|^2.
\tag{22}
$$

One may first prove (22) on bounded annuli, using strong convergence and the pointwise trace-radius inequality, and then exhaust the opening space. This avoids requiring convergence of the full weighted extraction.

For the residual, take $\phi\in C_c^\infty(\mathbb R^9\setminus\{0\};\mathscr F_\tau)$ in the actual opening fiber, with the physical identifications understood, and let $\phi_R(y)=R^{-9/2}\phi(y/R)$. The accepted column estimate gives

$$
R^2(H-e_R)W\phi_R
=W[(T-a)\phi]_R+O_\phi(R^{-1}),\qquad
\|W\phi_R\|\longrightarrow\|\phi\|.
\tag{23}
$$

The fixed momentum factor may be inserted in these pairings with an error of arbitrary inverse order: $\phi_R$ has physical momenta of order $R^{-1}$, while $\chi=1$ near zero. Pair (23) with $v_R$, use (14), (21), and self-adjointness, and then use duality in the physical Hilbert space. It follows that

$$
\|(T-a)f\|
\le\liminf_R R^2\|(H-e_R)u_R\|.
\tag{24}
$$

Initially the left side is a distribution on the punctured opening space. It extends to the full space with the stated $L^2$ bound. For completeness, the Laplacian on $\mathbb R^9\setminus\{0\}$ has no additional $L^2$ point-boundary extension here: if $f\in L^2$ has $(T-a)f\in L^2$ away from zero, any distributional defect at zero is a finite sum of derivatives of a delta distribution. Applying $(T+1)^{-1}$, its Fourier transform is a polynomial divided by $1+|p|^2/2$, which is not in $L^2(\mathbb R^9)$ unless the polynomial vanishes. Thus there is no defect, and $f\in H^2$. Equivalently, the point has zero $H^2$ capacity in dimension nine.

Equations (22)--(24) prove the full lower-form inequality

$$
\boxed{
\mathfrak q_a[f]
\le\liminf_R\mathfrak b_{R,a}[u_R].
}
\tag{25}
$$

The coefficient in this inequality is one. A qualitative current was used only to identify the channel; the actual column identity and trace radius fix the limiting kinetic and penalty normalizations.

## Recovery and ordered spectrum

For each finite-dimensional smooth opening trial space supported away from zero, the construction of the preceding detuning note gives

$$
u_R=W\phi_R,\qquad
\|u_R\|^2\to\|\phi\|^2,\qquad
\mathfrak b_{R,a}[u_R]\to\mathfrak q_a[\phi].
\tag{26}
$$

The convergence is uniform on its unit sphere. Projecting these fields by $Q$ preserves (26). Indeed $Pu_R\to0$ by the escaping support and finite-dimensionality, while $\rho^2P$ is bounded by the actual rank-three parent moment theorem. The resulting moment cross terms, after multiplication by $R^{-2}$, tend to zero.

Smooth compact functions avoiding zero are dense in the model form domain. Removing a small ball costs $O(b^{9-4})$ in the squared second-derivative norm of a fixed smooth function. Hence (26) supplies recovery spaces for every fixed model spectral level.

Min-max gives the upper inequality in (3). For the lower inequality, take the first $j$ orthonormal eigenvectors of the reduced form. Their scaled levels are bounded by the recovery construction. Apply (21) to all $j$ vectors along a common subsequence. Asymptotic inner-product preservation makes their limits orthonormal. Apply (25) to every linear combination, first on a countable dense set of coefficients and then by continuity. The model form on this $j$-dimensional limit space is at most the limiting $j$th physical scaled level. Model min-max proves the reverse inequality. This establishes (3) including multiplicity.

For the parent part, the scaled form has the exact block decomposition

$$
\mathfrak b_{R,a}\ \leftrightarrow\
\begin{pmatrix}
a^2I_d+R^{-2}M & R^{-2}B_P^*\\
R^{-2}B_P & \mathfrak b_{R,a}|_{Q\mathcal H}
\end{pmatrix},
\quad
M=P\rho^2P,\quad B_P=Q\rho^2P.
\tag{27}
$$

Both finite blocks involving $P$ are bounded. The off-diagonal operator has norm $O(R^{-2})$, so bounded-perturbation min-max and (3) give the ordered union in (4). Degenerate intersections between a parent level and an opening level require no choice of individual eigenvectors.

Finally the square roots of the scaled physical levels are uniformly Lipschitz in $a$:

$$
\left|
\sqrt{R^4\lambda_j(R^{-6},\tau+aR^{-2})}
-\sqrt{R^4\lambda_j(R^{-6},\tau+bR^{-2})}
\right|\le |a-b|.
\tag{28}
$$

This follows from the triangle inequality for the norm of the pair
$(R^2(H-\tau)u-au,\ R^{-1}\rho u)$ and min-max. The same argument holds on $Q\mathcal H$ and for the model levels. Pointwise convergence on a finite mesh, followed by (28), proves uniform convergence on every compact $a$ interval.

## Consequence and limitation

At $a=0$, the continuum levels above the actual parent band have definite leading constants $\nu_j^\tau(0)$, not only upper and lower bounds with unrelated constants. At bounded moving detuning, the physical leading competition is exactly between the actual parent parabola and the complete free opening spectrum.

In particular, if a parent space at $\tau$ is nonzero, its leading parabola meets the lowest opening curve at the unique scalar free crossing $2<a_*<19/8$ derived in the preceding note. The statement is conditional on that true parent space. It predicts a leading scaled spectral intersection, not an exact finite-$\delta$ crossing or the absence of smaller-order avoided crossings.

This result uses the complete positive child eigenspace already known at rank two. It gives no new parent eigenvalue. Neither the critical reduced constant, the parent moment matrix, nor a numerical physical enclosure has been evaluated. Uniformity for $a\to\infty$, higher-rank inherited openings, and the high-energy limit remain separate. The original unbounded-positive-point-spectrum assertion is unresolved.
