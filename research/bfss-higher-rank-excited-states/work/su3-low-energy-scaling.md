# SU(3) low-energy scaling

Date: 2026-10-12. Status: a new consequence of the accepted actual charge-profile compactness and the [all-rank zero-energy Hardy and Green estimate](all-rank-zero-green.md). A hypothetical sequence of positive SU(3) eigenstates approaching zero must escape beyond every fixed multiple of its wavelength. Its inverse-square spatial norm is then strictly smaller than its energy. These conclusions do not alone exclude the sequence. The deductions await independent review.

## Result

Let $H=H_3$, $\rho=(1+|X|^2)^{1/2}$, and suppose

$$
H\psi_j=E_j\psi_j,
\qquad E_j>0,\quad E_j\longrightarrow0,
\qquad \|\psi_j\|=1.
\tag{1}
$$

No angular restriction is imposed. Then, for every finite $L$,

$$
\boxed{
\big\|\mathbf1_{\{\sqrt{E_j}\rho\le L\}}\psi_j\big\|
\longrightarrow0.
}
\tag{2}
$$

Thus the scale $E_j^{-1/2}$ is not a tight spatial scale for such eigenstates. Every fixed positive mass quantile has radius much greater than $E_j^{-1/2}$. The stronger inverse-square conclusion is

$$
\boxed{
\|\rho^{-1}\psi_j\|^2=o(E_j).
}
\tag{3}
$$

The same assertions hold for every member of a fixed finite normalized-charge orbit. Consequently a sum over that orbit also satisfies (3).

For each fixed compactly supported smooth multiplier $\chi$,

$$
\|\chi\psi_j\|^2+q_3[\chi\psi_j]=o(E_j).
\tag{4}
$$

For every $0<s<1$, interpolation additionally gives

$$
\|\rho^{-s}\psi_j\|=o(E_j^{s/2}).
\tag{5}
$$

If the positive moment of order $s$ is finite, (2) implies

$$
\boxed{
E_j^{s/2}\|\rho^s\psi_j\|\longrightarrow\infty,
\qquad s>0.
}
\tag{6}
$$

In particular, the established [all-label moment theorem](su3-all-label-polynomial-decay.md) makes this an assertion about finite norms for $0<s<5/2$. For the first spatial moment, $\sqrt{E_j}\int\rho|\psi_j|^2\to\infty$.

The proof uses the actual eigen-equation and the full collection of proper-stratum profiles. It does not infer a positive-axis LAP from a sectorial zero Green estimate. The same argument applies at any fixed rank where the accepted profile theorem and the all-rank Hardy/Green conclusion are available.

## Actual charge scaling

Fix one physical real unit-spinor supercharge $Q$, so $Q^2=H$. Define

$$
\xi_j=E_j^{-1/2}Q\psi_j.
\tag{7}
$$

Then $\|\xi_j\|=1$, both vectors are energy-$E_j$ eigenvectors, and

$$
Q\psi_j=\sqrt{E_j}\xi_j,
\qquad Q\xi_j=\sqrt{E_j}\psi_j.
\tag{8}
$$

Using the pair avoids a choice of charge sign or any lower bound on a sign-projected component.

Let $D=72$ be the ambient SU(3) dimension, put $R_j=E_j^{-1/2}$, and use the unitary dilation

$$
(U_Rv)(x)=R^{D/2}v(Rx).
$$

The derivative part of the charge scales as $R^{-1}$ and its quadratic matrix part as $R^2$. Thus, with the source notation for the massless charge,

$$
D_u(R^3,0)=R U_R Q U_R^{-1}.
\tag{9}
$$

Set $\Psi_j=U_{R_j}\psi_j$, $\Xi_j=U_{R_j}\xi_j$, and $h_j=R_j^3$. The exact rescaled equations are

$$
\boxed{
D_u(h_j,0)\Psi_j=\Xi_j,
\qquad D_u(h_j,0)\Xi_j=\Psi_j,
\qquad h_j\longrightarrow\infty.
}
\tag{10}
$$

Both sequences have unit norm and unit global charge-output norm. Their local charge graph norms are bounded because commuting any fixed smooth compact scalar cutoff through the charge has a uniformly bounded Clifford symbol. These are precisely the hypotheses of the accepted profile-compactness theorem.

## Positive-energy profile exclusion

Apply Proposition `prop:profile-compactness` of the accepted [profile section](../input/openai/threshold-bound-state/sections/06-profiles.tex) simultaneously to the two sequences in (10). On every proper cluster stratum $C$, obtain globally square-integrable profiles $F_C,G_C$ with the exact norm-density restrictions and coherent test overlaps.

The charge-passing identity in the proof of Proposition `prop:profile-liminf` states, for every fixed compact profile test $a_C$,

$$
\begin{aligned}
\lim_j\langle D_u(h_j,0)\Psi_j,I_{h_j}a_C\rangle
&=\langle F_C,D_u^C(0)a_C\rangle,\\
\lim_j\langle \Xi_j,I_{h_j}a_C\rangle
&=\langle G_C,a_C\rangle.
\end{aligned}
\tag{11}
$$

The first equality moves the actual self-adjoint charge onto its accepted graph-accurate test lift. Equation (10) identifies the two limits. Repeating with the two sequences interchanged proves

$$
D_u^C(0)F_C=G_C,
\qquad D_u^C(0)G_C=F_C
\tag{12}
$$

off the collision set. The accepted collision-removal lemma applies to each equation because both its input and output are in global $L^2$. All collision subspaces have codimension nine, and their cutoff-gradient squared norm on a compact set is $O(\varepsilon^7)$. Therefore (12) holds on the full center space, with both profiles in the actual free charge domain.

The profile square is

$$
\bigl(D_u^C(0)\bigr)^2
=-\frac12\Delta_c,
\qquad d_C=9(k_C-1)\ge9,
\tag{13}
$$

tensored with the internal zero-mode fiber and restricted to the appropriate permutation symmetry. Equations (12) give

$$
-\frac12\Delta_c F_C=F_C.
\tag{14}
$$

After Fourier transformation, the $L^2$ function $\widehat F_C$ is supported on the sphere $|p|^2/2=1$, which has Lebesgue measure zero. Hence

$$
F_C=G_C=0
\quad\text{for every proper }C.
\tag{15}
$$

There is no extra collision boundary condition that could change this free-space argument. Norm exhaustion includes all proper strata, not only the regular three-singleton region; concentration in a collapsing collision tube on a fixed radial annulus is therefore included.

## Removal of the collapsed mass

The global Hardy estimate after the ground-state shift gives

$$
\|\rho^{-1}\psi_j\|^2\le C E_j,
\tag{16}
$$

because a positive eigenvector is orthogonal to the zero eigenspace. In the coordinates of (9), this is exactly

$$
\int\frac{|\Psi_j(x)|^2}{E_j+|x|^2}\,dx\le C.
\tag{17}
$$

In particular,

$$
\int_{|x|\le a}|\Psi_j(x)|^2\,dx
\le C(E_j+a^2).
\tag{18}
$$

One must retain $E_j$ in (17); the displayed global Hardy bound does not directly give a uniform integral with $|x|^{-2}$. Equation (18) is enough to exclude an atom at $x=0$ in every limiting local norm measure. It also holds for $\Xi_j$.

The accepted norm-measure statement places all remaining finite-radius mass on proper commuting strata, and (15) makes every such restricted measure zero. Thus every limiting local norm measure is zero. If (2) failed for some $L$, a subsequence with positive mass in that fixed rescaled ball would have a profile extraction and a local norm measure contradicting this conclusion. This proves (2) without assuming tightness.

The distinction matters: tightness would contradict unit norm, but it is not supplied by Hardy or fixed-annulus compactness. What is proved is loss of the entire normalized mass to infinity in the energy-scaled variable.

## Compact core estimate

Let $P=1-\Pi_0$. The zero Green result proves that

$$
C_s=\rho^{-s}H^{-1/2}P
\tag{19}
$$

is compact for every $s>1$, with the inverse half-power interpreted through its established bounded extension. Every normalized positive eigenvector sequence as in (1) converges weakly to zero: for every fixed $v$ and every $\delta>0$, eventually

$$
|\langle v,\psi_j\rangle|
\le\|\mathbf1_{(0,\delta)}(H)v\|,
$$

and the right side tends to zero as $\delta\downarrow0$. Distinctness or a prior orthogonal selection of the eigenvalues is unnecessary.

Compactness of (19) now gives

$$
E_j^{-1/2}\|\rho^{-s}\psi_j\|
=\|C_s\psi_j\|\longrightarrow0,
\qquad s>1.
\tag{20}
$$

It follows that every fixed compact local mass is $o(E_j)$. The exact eigenfunction localization identity

$$
q_3[\chi\psi_j]
=E_j\|\chi\psi_j\|^2
+\frac12\||\nabla\chi|\psi_j\|^2
\tag{21}
$$

then proves (4). This use of the compact zero Green operator concerns its inverse half-power, not a resolvent boundary value at $E_j$.

## Critical inverse-square improvement

Fix an exterior Hardy constant $\gamma>0$ and a corresponding radius. Choose a smooth radial $\chi_0$ that vanishes inside that radius and equals one outside a fixed larger radius. Let $\eta$ be one on $[0,1]$ and zero on $[2,\infty)$. Choose a fixed $\varepsilon>0$ with $4\varepsilon^2<\gamma$, and put

$$
v_j(X)=\chi_0(X)\eta\!\left(\frac{\sqrt{E_j}|X|}{\varepsilon}\right)\psi_j(X).
\tag{22}
$$

Its support lies in $|X|\le2\varepsilon/\sqrt{E_j}$. Exterior Hardy and (21) give

$$
\begin{aligned}
(\gamma-4\varepsilon^2)\||X|^{-1}v_j\|^2
\le{}&C\|\mathbf1_{\operatorname{supp}d\chi_0}\psi_j\|^2\\
&+C\frac{E_j}{\varepsilon^2}
\big\|\mathbf1_{\{\varepsilon\le\sqrt{E_j}|X|\le2\varepsilon\}}\psi_j\big\|^2.
\end{aligned}
\tag{23}
$$

The first term is $o(E_j)$ by (20), and the second is $o(E_j)$ by (2), with $\varepsilon$ fixed. Thus the critical inverse-square norm inside $\varepsilon/\sqrt{E_j}$ is $o(E_j)$; its fixed inner portion is covered separately by (20).

For a fixed $L>\varepsilon$, the intermediate annulus satisfies

$$
\big\|\rho^{-1}\mathbf1_{\{\varepsilon\le\sqrt{E_j}|X|\le L\}}\psi_j\big\|^2
\le\frac{E_j}{\varepsilon^2}
\big\|\mathbf1_{\{\sqrt{E_j}|X|\le L\}}\psi_j\big\|^2
=o(E_j).
\tag{24}
$$

The remaining tail is at most $E_j/L^2$. Therefore

$$
\limsup_j E_j^{-1}\|\rho^{-1}\psi_j\|^2\le L^{-2}.
$$

Letting $L\to\infty$ proves (3). It is stronger than either the original Hardy bound or subcritical interpolation alone.

## Consequence for an actual current

The estimate pays fixed-core errors and inverse-square annular errors at a rate $o(E_j)$. For example, let $\beta_R,\widetilde\beta_R$ be compatible dyadic physical cutoffs in a fixed exterior region and set

$$
n_{j,R}^2=\|\beta_R\psi_j\|^2+q_3[\beta_R\psi_j].
$$

The actual localization identity gives

$$
q_3[\beta_R\psi_j]
\le C(E_j+R^{-2})\|\widetilde\beta_R\psi_j\|^2.
\tag{25}
$$

Bounded overlap and (3) therefore imply

$$
\boxed{
\sum_R R^{-2}n_{j,R}^2=o(E_j).
}
\tag{26}
$$

The same conclusion holds for the corresponding finite charge-orbit sum. Thus an actual positive-current inequality of the form

$$
cE\|\psi\|^2
\le C\|\rho^{-1}\psi\|^2
+C\bigl(\|\chi\psi\|^2+q_3[\chi\psi]\bigr),
\qquad c>0,
\tag{27}
$$

with constants independent of sufficiently small positive $E$, would exclude zero accumulation immediately. Equations (3), (4), and (26) provide the needed smallness if the actual matched neck, filter, and bulk errors have this inverse-square form. This note does not prove that current inequality.

Finally, (6) follows directly from (2): for every $L$,

$$
E_j^s\|\rho^s\psi_j\|^2
\ge L^{2s}\bigl(1-\|\mathbf1_{\{\sqrt{E_j}\rho\le L\}}\psi_j\|^2\bigr),
$$

and $L$ is arbitrary. Hence even a uniform bound at the natural moment scale $\|\rho^s\psi_E\|\le C E^{-s/2}$ would already rule out the hypothetical sequence. A zero-uniform first moment is sufficient but stronger than what this compactness route needs.

## Remaining scale

If $R_j^{\mathrm{med}}$ is any radius containing a fixed fraction strictly between zero and one of the norm, (2) forces $R_j^{\mathrm{med}}\sqrt{E_j}\to\infty$. Rescaling at that larger radius makes the charge-output norm $R_j^{\mathrm{med}}\sqrt{E_j}$ diverge. The accepted bounded-graph profile theorem therefore cannot simply be applied a second time at the median radius.

Excluding that regime needs additional propagation or a uniform actual current estimate, such as (27). It is not a contradiction with the accepted profile theorem: the theorem has shown exactly where compactness is lost. The present result supplies a sharper actual low-energy error estimate and a concrete closure target, while leaving positive-eigenvalue existence and zero accumulation unresolved.
