# Balance uncertainty and conditional capture of the scalar well

Batch 84 continuation: the [local balance current](core-balance-local-mean-current.md) controls the coarse conditional mean in the actual density's weighted gradient space and gives necessary mean-roughness and radial-width conditions. The [fourth-moment current](core-balance-fourth-moment-current.md) expresses the balance variance through an explicit angular fermion current and force term. These identities retain the actual transport information; they do not prove small unsmoothed conditional mean-square or connected defect, a sharper source coefficient, or actual well capture. No Poincaré inequality for an arbitrary actual weight is assumed.

## Result

The actual low-energy equations impose a quantitative balance variance on a component supported near the negative scalar-reference well. At radius squared three and quartic energy four, the necessary coefficient is $8\sqrt6$: a normalized physical sequence with $q_L[\psi]=o(h)$ in a shrinking copy of that well satisfies

$$
\boxed{\quad \liminf_{N\to\infty}\frac{\|B\psi\|^2}{h}\ge8\sqrt6.\quad}
\tag{1}
$$

This is a necessary condition, not a construction of states attaining equality. It excludes a nonvanishing source component only when its independently proved balance coefficient and captured norm violate the finite inequality below. The hypothesis $\|B\psi\|^2=O(h)$ alone does not do so.

The proof sharpens the earlier [natural constraint uncertainty](core-diffuse-resolvent-constraint.md#natural-constraint-uncertainty) by retaining the exact factor in the position-charge anticommutator. It uses no uniform graph estimate for $B\psi$. All sixteen charges can be retained in the estimate. Their normal-spin average has the same sharp pointwise endpoint as one charge, as established in the [complete normal-spin calculation](core-diffuse-position-energy.md#complete-normal-spin-fiber).

A separate pointwise construction shows why normal-spin polarization and balance alone cannot improve this into exclusion: on the capped negative-offset well, a full fermion-fibre vector can have maximal averaged normal spin and $\|Bv\|=O(h)$. Such a fibre vector does not satisfy any spatial charge equation. Its existence identifies the information that a further propagation or graph estimate must supply.

These are batch-83 direct derivations, pending independent review. The original finite-mass point-spectrum question remains unresolved.

## Actual form and multiplier

Use the native normalization

$$
\begin{gathered}
d=N^2-1,\qquad h=d^{-1},\qquad s=\sqrt{d/N},\qquad r=|y|,\\
L=-h^2\Delta+2\Phi+2U\ge0,\qquad
B=\Phi+2U,\qquad
S_\alpha=Q_\alpha/\sqrt h,\qquad
\mathsf A=L/h,\qquad Y=B/\sqrt h,\\
R_\alpha=c(E(y)e_\alpha),\qquad
P_\alpha=c(sb(y)e_\alpha),\qquad
C_\alpha=iR_\alpha P_\alpha,\qquad
\overline C=\frac1{16}\sum_\alpha C_\alpha,\\
J=-i\sqrt h\,(y\cdot\nabla+9d/2).
\end{gathered}
\tag{2}
$$

Here $L$ is the actual global physical operator, with compactly supported inputs, or its actual full Dirichlet realization on a bounded capped annulus. Every spin type and both fermion parities are retained. The coefficients $U,\Phi,R_\alpha,P_\alpha$ are the actual polynomial coefficients. On a compact region their coefficients and derivatives are bounded at each fixed rank. No rank-independent bound for $L^{1/2}B\psi$ is assumed.

For a physical form vector $\psi$ supported in $r\le\rho$, put

$$
\begin{gathered}
n=\|\psi\|,\qquad e=q_L[\psi],\qquad E=e/h,\qquad u=\langle\psi,U\psi\rangle,\\
a=\langle\psi,r\sqrt{2U}\,\psi\rangle,\qquad
b=\|B\psi\|,\qquad
\mu_B=\langle\psi,B\psi\rangle,\qquad
c=\langle\psi,\overline C\psi\rangle,\\
A=\frac1{16}\sum_\alpha\|rS_\alpha\psi\|^2\le\rho^2E.
\end{gathered}
\tag{3}
$$

These quantities are unnormalized: $u,a,c,A,E,b^2$ all scale by $|z|^2$ when $\psi$ is replaced by $z\psi$. The exact charge form identity is $\|S_\alpha\psi\|^2=E$ for every $\alpha$.

The accepted same-charge identities and positive position-form identity are

$$
\begin{gathered}
R_\alpha^2=r^2I,\qquad P_\alpha^2=2UI,\qquad
\{S_\alpha,R_\alpha\}=2J,\qquad
\{S_\alpha,P_\alpha\}=2Y,\\
[J,Y]=-i(B+6U),\qquad
C_\alpha^2=2r^2UI,\qquad
-r\sqrt{2U}\,I\le\overline C\le r\sqrt{2U}\,I,\\
q_{\mathsf A}[R_\alpha\psi]
=\|rS_\alpha\psi\|^2+6\langle\psi,C_\alpha\psi\rangle.
\end{gathered}
\tag{4}
$$

The last identity and its form-domain scope are proved in the [mixed position and potential-charge calculation](core-diffuse-resolvent-constraint.md#mixed-position-and-potential-charge). In particular, multiplying by $R_\alpha$ preserves the relevant form domain. The bound on $\overline C$ also follows by averaging the individual bounds; its endpoint is attainable in the complete pointwise fibre.

## Finite uncertainty

Apply the row triangle inequality to $2J\psi=S_\alpha R_\alpha\psi+R_\alpha S_\alpha\psi$, keeping the average over all sixteen labels. Equation (4) gives

$$
\begin{aligned}
2\|J\psi\|
&\le
\left(\frac1{16}\sum_\alpha\|S_\alpha R_\alpha\psi\|^2\right)^{1/2}
+\left(\frac1{16}\sum_\alpha\|R_\alpha S_\alpha\psi\|^2\right)^{1/2}\\
&=\sqrt{A+6c}+\sqrt A
\le\sqrt{\rho^2E+6a}+\rho\sqrt E.
\end{aligned}
\tag{5}
$$

The radicand $A+6c$ is nonnegative because it is an average of positive charge norms. In particular the sign of $c$ has not been presumed. The commutator in (4), interpreted as a quadratic-form pairing, now yields the exact estimate

$$
\boxed{
|6u+\mu_B|
\le2\|J\psi\|\frac b{\sqrt h}
\le\bigl(\sqrt{A+6c}+\sqrt A\bigr)\frac b{\sqrt h}.
}
\tag{6}
$$

Since $|\mu_B|\le nb$, the following finite-error lower bound holds for every nonzero input with positive denominator:

$$
\boxed{
\frac{b^2}{h}
\ge
\frac{36u^2}
{\left(\sqrt{\rho^2E+6a}+\rho\sqrt E+\sqrt h\,n\right)^2}.
}
\tag{7}
$$

The zero vector satisfies the undivided inequality trivially. There is also a useful alternative if the complete energy is available: the potential anticommutator in (4) gives $|\mu_B|\le\sqrt{2ue}$, so

$$
\boxed{
\frac{b^2}{h}
\ge
\frac{\bigl(6u-\sqrt{2ue}\bigr)_+^2}
{\left(\sqrt{\rho^2E+6a}+\rho\sqrt E\right)^2}.
}
\tag{8}
$$

As before, use the undivided statement if its denominator vanishes. Equation (6) is more precise than either scalar bound when the actual signed mean or spin average is known.

For a normalized sequence with $E\to0$, bounded $U$ and radius, the exact row identity in (5) also shows

$$
\|J\psi\|^2=\frac32c+o(1),
\qquad
\liminf\frac{b^2}{h}\ge
\liminf\frac{6u^2}{a}
\tag{9}
$$

whenever the displayed ratios have positive limiting denominators. The previous general estimate bounded $\|J\psi\|^2$ by $\rho^2E+3\rho p_*n^2$. Keeping the factor $1/2$ before squaring in (5) improves its zero-energy constant by a factor two. No additional commutator of $Q_\alpha$ with $B$ is needed for this improvement.

## Scalar-well capture

Consider a physical component supported in

$$
|r^2-3|<\epsilon,\qquad |U-4|<\epsilon,
\qquad 0<\epsilon<3.
\tag{10}
$$

The cap and negative-offset conditions of the [scalar-reference well](core-scalar-balance-well.md) may also be imposed, but are not needed for (7). Set

$$
\rho_\epsilon=\sqrt{3+\epsilon},\qquad
U_-=4-\epsilon,\qquad
a_+=\sqrt{2(3+\epsilon)(4+\epsilon)},\qquad
k_\epsilon=\frac{6(4-\epsilon)^2}{a_+}.
\tag{11}
$$

Thus $u\ge U_-n^2$ and $a\le a_+n^2$. Equation (7) implies the explicit captured-norm constraint

$$
\boxed{
6U_- n^2
\le\frac b{\sqrt h}
\left[
\bigl(\sqrt{6a_+}+\sqrt h\bigr)n
+2\rho_\epsilon\sqrt E
\right].
}
\tag{12}
$$

This statement retains the actual component norm and its unnormalized energy. If $n$ stays bounded below and $E\to0$, it yields

$$
\liminf\frac{b^2}{h n^2}\ge k_\epsilon,
\qquad
\lim_{\epsilon\downarrow0}k_\epsilon
=\frac{96}{\sqrt{24}}=8\sqrt6.
\tag{13}
$$

In particular (1) applies to normalized sequences whose actual moments obey $u\to4$ and $a\to\sqrt{24}$. A simultaneous shrinking cutoff must still satisfy the energy condition below; no zero-cost shrinking observation is being asserted.

Let $X$ be an actual source map, with an arbitrary environment tensored by the identity if needed, and assume

$$
\|X\|\le1,\qquad
q_L[Xf]\le e_N\|f\|^2,\qquad
\|BXf\|^2\le h C_{B,N}\|f\|^2.
\tag{14}
$$

Take a real gauge-invariant scalar cutoff $0\le g_N\le1$ supported in (10), with $\|\nabla g_N\|_\infty\le L_N$ and the support buffer required for the actual native Dirichlet domain. The actual charge product rule gives, for every unit input $f$,

$$
\begin{gathered}
\psi=g_NXf,\qquad
n=\|g_NXf\|\le1,\qquad
b^2/h\le C_{B,N},\\
E\le\mathcal E_N:=\frac{(\sqrt{e_N}+hL_N)^2}{h},\\
6U_-n^2
\le\sqrt{C_{B,N}}
\left[\bigl(\sqrt{6a_+}+\sqrt h\bigr)n
+2\rho_\epsilon\sqrt{\mathcal E_N}\right].
\end{gathered}
\tag{15}
$$

Only scalar multiplication is used; it commutes with $B$. In particular, if $\mathcal E_N\to0$ and $\limsup C_{B,N}\le C_B<\infty$, the finite inequality implies the operator-norm capture bound

$$
\boxed{
\limsup\|g_NX\|^2
\le\min\left\{1,\frac{C_B}{k_\epsilon}\right\}.
}
\tag{16}
$$

Indeed choose unit input vectors approaching the norm and apply (15) along each subsequence with nonzero limiting captured norm. If instead the observed source has $X^*g_N^2X\ge\gamma I$ for a fixed $\gamma>0$, then a necessary condition is $C_B\ge k_\epsilon\gamma$. A smaller upper coefficient excludes that specified observation. A merely finite upper coefficient supplies no general avoidance theorem.

There is also a fully finite operator statement. Put $c_h=\sqrt{6a_+}+\sqrt h$ and solve the quadratic inequality (15) for $n$. Then

$$
\boxed{
\begin{gathered}
X^*g_N^2X\le\min\{1,p_N\}I,\\
p_N=
\left[
\frac{\sqrt{C_{B,N}}c_h+
\sqrt{C_{B,N}c_h^2+48\rho_\epsilon U_-\sqrt{C_{B,N}\mathcal E_N}}}
{12U_-}
\right]^2.
\end{gathered}
}
\tag{17}
$$

The statement retains the original source row and its input covariance. A correlated environment is unaffected when the physical factor satisfies the displayed hypotheses.

For the actual mass cutoff $e_N=O(h^{5/3})$ and a fixed-buffer cap observation with $L_N=O(s)=O(h^{-1/4})$, one has $\mathcal E_N=O(h^{1/2})\to0$. More generally the required cutoff scale is $hL_N^2\to0$ together with $e_N=o(h)$. Cutoffs formed from the radius, $U$, the negative ground offset and the color cap have these fixed-buffer bounds on the established capped region. Shrinking buffers must be charged through their actual $L_N$ in (15).

The accepted original-source upper coefficient is not numerically calibrated below this threshold. Specifically, [the small-frequency constraint](core-configuration-frequency.md), equation (4), gives $\|G_a\chi\mathcal C\Pi_\varepsilon\|\le C_1\sqrt h(1+sa)^{1/4}$, where $B=r\mathcal C$. At $a=M/s$ and $r\le\rho$, it supplies the input coefficient $C_B\le\rho^2C_1^2\sqrt{1+M}$; the fixed observation, moment and commutator constant $C_1$ is left unspecified. Subsequent scalar well localization preserves this unnormalized upper bound, while normalization divides it by the actual captured mass. Neither that estimate nor the cap-dependent supported estimate (7) in [the transverse-control note](core-diffuse-transverse-control.md#supported-physical-constraint) establishes $C_B<k_\epsilon\gamma$ for a captured mass $\gamma$. Thus the accepted upper bound leaves the numerical coefficient comparison and actual well capture unresolved.

## Genuine penalized physical gap

The finite uncertainty also gives a positive form lower bound for the actual penalized operator. Suppose the entire physical native domain satisfies $0<U_-\le U\le U_+$ and $r\le\rho$. For this subsection set

$$
a_+=\rho\sqrt{2U_+},\qquad
A_0=6a_+,\qquad C_0=36U_-^2,\qquad
\eta_h=\sqrt{h/A_0}.
\tag{18}
$$

Here $A_0$ is a scalar constant, distinct from the charge norm $A$ in (3). For every $\kappa\ge0$, the genuine physical form obeys

$$
\boxed{
L+\kappa B^2\ge h\,g_{\kappa,h}I,
\qquad
g_{\kappa,h}=
\frac{A_0}{2\rho^2}
\left[
\sqrt{1+\frac{4\kappa C_0\rho^2}{A_0^2(1+\eta_h)^2}}-1
\right].
}
\tag{19}
$$

This is a form bound on the stated physical realization, with no scalar free-energy comparison and no assertion about other Gauss sectors. To prove it, take $n=1$ and use (7). Since $\sqrt{\rho^2E+A_0}+\rho\sqrt E\ge\sqrt{A_0}$, its added $\sqrt h$ is at most $\eta_h$ times this expression. Thus

$$
\begin{aligned}
\frac{q_L[\psi]+\kappa\|B\psi\|^2}{h}
&\ge E+
\frac{\kappa C_0}
{(1+\eta_h)^2\bigl(\sqrt{\rho^2E+A_0}+\rho\sqrt E\bigr)^2}\\
&=\frac{A_0}{\rho^2}\sinh^2t
+\frac{\kappa C_0}{A_0(1+\eta_h)^2}e^{-2t},
\qquad \rho\sqrt E=\sqrt{A_0}\sinh t,\quad t\ge0.
\end{aligned}
\tag{20}
$$

Writing $y=e^{2t}\ge1$, the final expression is $\alpha y/4+(\alpha/4+\beta)/y-\alpha/2$, where $\alpha=A_0/\rho^2$ and $\beta=\kappa C_0/[A_0(1+\eta_h)^2]$. Its minimum occurs at $y=\sqrt{1+4\beta/\alpha}\ge1$ and equals (19). Homogeneity proves the form bound for unnormalized vectors.

On the scalar-well domain (10), take $U_\pm=4\pm\epsilon$ and $\rho=\sqrt{3+\epsilon}$. For fixed $\kappa$,

$$
\boxed{
\lim_{\epsilon\downarrow0}\lim_{h\downarrow0}g_{\kappa,h}
=2\sqrt6\,\bigl(\sqrt{1+8\kappa}-1\bigr).
}
\tag{21}
$$

The bound supplies a spectral floor, not an upper state count. At native time $\beta=\tau/h$ its operator-norm heat saving is $e^{-\tau g_{\kappa,h}}$. For fixed $\kappa$ this is a fixed factor, and a spectral floor alone does not bound a heat trace's multiplicity.

The same formula identifies the precise limitation of this penalty tradeoff. At $h=0$,

$$
\frac{g_{\kappa,0}}{\kappa}
=\frac{2C_0/A_0}
{\sqrt{1+4\kappa C_0\rho^2/A_0^2}+1}
\searrow0,
\qquad
\lim_{\kappa\downarrow0}\frac{g_{\kappa,0}}{\kappa}
=\frac{C_0}{A_0}=\frac{6U_-^2}{\rho\sqrt{2U_+}}.
\tag{22}
$$

Consequently a normalized source supported in this domain with $e=o(h)$ and $b^2\le C_Bh$ contradicts (19) for a sufficiently small fixed penalty if $C_B<C_0/A_0$. If $C_B\ge C_0/A_0$, this particular bound cannot exclude it at any penalty: the source debit is $\kappa C_B$, whereas $g_{\kappa,0}/\kappa$ never exceeds the threshold. A growing penalty gives only $g_{\kappa,h}=O(\sqrt\kappa)$ while that debit is linear. This is a limitation of the proved physical lower bound, separate from the scalar-reference well obstruction.

## Pointwise normal spin and residual balance

The endpoint bound $\overline C\le r\sqrt{2U}$ cannot be uniformly lowered merely by imposing the pointwise balance constraint in the negative-offset well. This can be shown with an explicit full-fibre construction.

Write the Hermitian antisymmetric one-particle coefficient as $\mathcal Y$, with eigenvalues $\pm\lambda_j$ and $0\le\lambda_j\le\Lambda$. The actual normalization is

$$
\Phi=h\mathcal Q(\mathcal Y),\qquad
\mathcal Q(M)=\frac14c^{\mathsf T}Mc,\qquad
\|\mathcal Q(M)\|\le\frac14\|M\|_1,\qquad
G=\frac h4\|\mathcal Y\|_1.
\tag{23}
$$

The bound follows directly by putting a Hermitian antisymmetric matrix into its two-dimensional mode blocks. It uses the complete Clifford module. The [normal-spin calculation](core-diffuse-position-energy.md#complete-normal-spin-fiber) shows that $\overline C$ acts on the real subspace $W=\operatorname{span}(\operatorname{im}E,\operatorname{im}b)$, of dimension at most thirty-two. If necessary enlarge $W$ to an even-dimensional real subspace, still of dimension $k\le32$. Let $P_W$ be its real orthogonal projection and set

$$
\mathcal Y_{\rm res}=(1-P_W)\mathcal Y(1-P_W),\qquad
\Phi_{\rm res}=h\mathcal Q(\mathcal Y_{\rm res}),\qquad
G_{\rm res}=\frac h4\|\mathcal Y_{\rm res}\|_1.
\tag{24}
$$

The difference $K=\mathcal Y-\mathcal Y_{\rm res}$ has rank at most $2k$ and norm at most $2\Lambda$. Therefore

$$
\boxed{
\|K\|_1\le4k\Lambda,\qquad
\|\Phi-\Phi_{\rm res}\|\le kh\Lambda,\qquad
|G-G_{\rm res}|\le kh\Lambda.
}
\tag{25}
$$

Suppose $U\ge0$ and $G-2U\ge c_0>0$, with fixed $c_0$ and $\Lambda$. For sufficiently small $h$, the target $G_{\rm res}-2U$ lies in $[0,2G_{\rm res}]$. Fill residual occupation slots until their excitation sum first reaches this target. Each step is at most $h\Lambda$, so there is a residual eigenvector $v_{\rm res}$ satisfying

$$
\|\bigl(\Phi_{\rm res}+2U\bigr)v_{\rm res}\|
\le h\Lambda.
\tag{26}
$$

The complete normal-spin endpoint is exactly $r\sqrt{2U}$, including when some of its active mode weights vanish. Choose a normalized active vector attaining it and tensor with $v_{\rm res}$. Quadratic operators supported on the two orthogonal even-dimensional Clifford factors commute. Both factors can be chosen as pure quasifree occupation states of their respective quadratic operators, choosing occupations also in zero modes, so their product $v$ may be chosen pure quasifree. The resulting normalized full-fibre vector $v$ obeys

$$
\boxed{
\overline Cv=r\sqrt{2U}\,v,\qquad
\|Bv\|\le(k+1)h\Lambda\le33h\Lambda.
}
\tag{27}
$$

The active factor has at most sixteen complex fermion slots. The residual factor has dimension $2^{8d-k/2}\ge2^{8d-16}$. Equation (27) neither counts states after the physical Gauss condition nor supplies a measurable or differentiable family of physical sections. It constructs only a vector in the complete pointwise fibre. Its $O(h^2)$ balance variance is fully compatible with (1), because (1) also requires an actual low-energy spatial vector. The spatial charge equations are exactly the missing premise.

## Domain and scope

Equations (4)--(8) first hold for compact smooth physical inputs. At fixed rank the polynomial multipliers and their first derivatives are bounded on the compact region; form approximation therefore extends them to physical form inputs and native Dirichlet inputs. In the commutator pairing with $J$, this gives the required multiplier domain membership without giving any rank-uniform graph bound. The first-derivative scalar product rule proves (15) for Lipschitz cutoffs by the same closure argument. No charge is assumed to preserve a Dirichlet operator domain or a native spectral interval.

The result is a conditional obstruction with an explicit constant. The existing source bound must supply its actual coefficient $C_B$ and captured norm; neither is replaced by an unspecified constant. The pointwise construction demonstrates the limitation of a spin-and-balance-only improvement, while leaving genuine spatial transport, Gauss constraints and further weighted charge identities available.

The research-unit entry was reread in full. Accepted inputs are the existing native charge and position-form identities, complete normal-spin spectrum, actual finite-Fock normalization and scalar-well geometry. One focused helper independently derived the sharpened finite estimate and the residual-fibre construction; the mathematical result is recorded here without a broad review or an unchanged-certificate rerun. No other research unit, forum or `AGENTS2.md` was accessed.
