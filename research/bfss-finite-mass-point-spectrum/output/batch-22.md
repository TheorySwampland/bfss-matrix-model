# Twenty-second research batch

## Outcome

**Physics Atlas #70 remains unresolved.** This batch constructs no exact positive atom at increasing rank and proves no uniform massive-window exclusion. The new derivations remain pending independent review.

The main advance concerns the actual ground-state trial family: a rank-independent shifted-fermion uncertainty estimate removes the cubic loss in radial coercivity. Combined with the positive Ward identity, it proves that selected trial energy is equivalent to radial spinor energy, with a global error $O(N^{-5/3})$. The separate degree-ten correlation and signed Yukawa cancellation no longer require independent upper-estimate premises. The remaining target is an $O(N^{-1})$ radial derivative bound, followed by the distinct spectral argument needed for #70.

At fixed rank, the actual SU(3) threshold point coefficient now has a uniform compact-core estimate for the reduced resolvent. The coupled complement remains open. The nonthreshold SU(3) physical Besov endpoint also gives actual SU(4) continuous-child observation estimates with precise dependence on the observed child radius. They do not yet give a full SU(4) first moment.

## Uniform shifted coercivity

Use the actual singlet radial expression $\mathsf L$, its integrated potential $V_{\rm sel}$, the perpendicular fermion multipliers $H_I$, and

$$
g_I=-\frac9{16}H_I\quad(|I|=2),
\qquad
g_I=\frac3{16}H_I+3r^3\tau_I(n)\quad(|I|=3),
\qquad \mathscr S=\sum_Ig_I^2.
$$

There is a numerical $C$, independent of rank, angle, radius and fermion multiplicity, such that

$$
\boxed{r^2V_{\rm sel}\ge\frac1{400}\mathscr S+\frac14r^3|\tau|-C.}
$$

Thus for compactly supported radial fiber functions in the expression obtained after the actual singlet substitution,

$$
\int\|\mathsf L\psi\|^2
\ge\int\|\psi'\|^2
+\frac1{400}\int r^{-2}\langle\psi,\mathscr S\psi\rangle
+\frac14\int r|\tau|\|\psi\|^2
-C\int r^{-2}\|\psi\|^2.
$$

The proof uses the actual perpendicular commutator with bounded defect. Put $h_I=H_I/4$, so $[h_I,h_J]=i\sum_Kf_{IJ}^{\ K}h_K+e_{IJ}$ with $\|e_{IJ}\|\le2$. The fixed 120-generator algebra gives, for a scalar shift $x$ and every $0<\eta<1$,

$$
\sum_I(h_I-x_I)^2
\ge\frac\eta2\|K(x)\|_1-C_\eta,
\qquad K(x)_{IJ}=\sum_Kf_{IJ}^{\ K}x_K.
$$

This follows by putting the real skew matrix $K(x)$ in canonical form and summing elementary uncertainty squares. The linear generator error is absorbed by Young's inequality; the actual compression error remains bounded independently of rank.

For $x_I=-4r^3\tau_I$ on grade three, the finite trace norm is that of $2r^3\operatorname{ad}\Gamma_\tau$, where $\Gamma_\tau=\sum_3\tau_I\gamma^I$. With $R_\tau=iC^t\Gamma_\tau C/8$, its skew singular values give

$$
\|\operatorname{ad}\Gamma_\tau\|_1\ge56\|R_\tau\|,
\qquad
|\tau|/\sqrt2\le\|R_\tau\|\le2|\tau|.
$$

The exact selected channel is considerably smaller than its generic contractive bound:

$$
\|\mathcal P(R_\tau)\|\le|\tau|/10.
$$

Its $84$ block has coefficient $-1/20$; its $128$ block is $(-41X_\tau+46Y_\tau)/2310$, with $\|X_\tau\|\le\sqrt8|\tau|$ and $\|Y_\tau\|\le\sqrt6|\tau|$. The exact integrated potential retains the adverse cubic coefficient $-27r^3(R_\tau+\mathcal P(R_\tau))$. Shifted uncertainty supplies $\eta(63/2)r^3\|R_\tau\|$, which strictly dominates it after reserving the displayed positive square. The argument works for every real three-form and does not exclude any actual angular region.

Full derivation: [Shifted fermion coercivity](../work/shifted-fermion-coercivity.md).

## Ground energy equivalence

For a real compact radial cutoff, retain

$$
b=\|\chi'\Omega_N\|,
\qquad c=\|\chi\Omega_N/r\|,
\qquad s=\sqrt2\|\chi\mathscr T\Omega_N+\chi'\Omega_N/2\|,
\qquad \mathfrak E_\chi=\sum_jj\,\mathfrak e_j(\chi).
$$

The complete selected charge rows and unitality of their finite matrix channel give

$$
\left|\sqrt{\mathfrak E_\chi}
-\Bigl(\sum_jj\,\ell_j(\chi)^2\Bigr)^{1/2}\right|
\le b/\sqrt2+5504c.
$$

Uniform coercivity therefore yields $s\le C(\sqrt{\mathfrak E_\chi}+b+c)$. The Ward cross term satisfies $|\mathfrak C_\chi|\le Ccs$, so it is relatively absorbable:

$$
\left|\mathfrak E_\chi-\frac32\mathfrak S_\chi\right|
\le\eta\mathfrak E_\chi+C_\eta(b^2+c^2),
\qquad
\mathfrak S_\chi=\langle\chi^2(\mathcal Y-2F_{\rm rad})\rangle.
$$

A stronger use of the positive Ward identity controls the Yukawa term itself. The actual Ward vectors obey $\mathcal K_I=16\chi g_I\Omega_N/r$ plus uniformly bounded inverse-radius and cutoff terms. Combining $\sum_I\|\mathcal K_I\|^2=1920s^2$ with shifted uncertainty gives

$$
\langle\chi^2r\|R_\tau\|\rangle\le\frac13s^2+C(b^2+c^2),
\qquad
|\langle\chi^2\mathcal Y\rangle|
\le\left(4+\frac{2\sqrt2}{5}\right)s^2+C(b^2+c^2).
$$

Inserting these bounds into the exact radial Ward formulas proves

$$
\boxed{\begin{gathered}
s^2-C(b^2+c^2)\le\mathfrak E_\chi
\le15s^2+C(b^2+c^2),\\
\frac34s^2-C(b^2+c^2)\le\mathfrak S_\chi
\le10s^2+C(b^2+c^2).
\end{gathered}}
$$

These are actual-state inequalities, beyond the abstract descendant Gram example. They require neither a sign for $\mathcal Y$ nor a small independent degree-ten correlation.

The old radial barrier gives a new unconditional inverse moment. With $d=N^2-1$, $R_N=\sqrt d\,N^{-1/6}/4$ and $p_N(r)=\Pr_{\Omega_N}(|X|\le r)$, even the original coarse fermion coefficient yields

$$
p_N(r)\le p_N(R_N)(r/R_N)^{\beta_N},
\qquad \beta_N=2+\sqrt{78d^2-36d+4}.
$$

Integrating this bound against $2r^{-3}dr$ and bounding the outer part by $R_N^{-2}$ proves

$$
\boxed{\langle r^{-2}\rangle_{\Omega_N}\le36N^{-5/3},\qquad N\ge3.}
$$

The accepted fixed-rank ground moments below order five, local regularity, and the finite first-moment kinetic estimate put every degree-zero selected multiplier applied to $\Omega_N$ in the charge form domain. Inner cutoff cost vanishes by the exponent $\beta_N>2$; outer cutoff cost vanishes by exhaustion. Thus the preceding inequalities globalize. If $\mathfrak D_N=2\|\mathscr T\Omega_N\|^2$, then

$$
\mathfrak D_N-CN^{-5/3}\le\mathfrak E_N\le15\mathfrak D_N+CN^{-5/3},
\qquad
\mathfrak E_N=O(N^{-1})\ \Longleftrightarrow\ \mathfrak D_N=O(N^{-1}).
$$

The upper estimate remains open. Global exhaustion supplies no fixed natural outer radius for a Dirichlet trial. Even a successful form-energy bound would require a separate argument for exact positive point spectrum.

Full derivation: [Selected ground energy equivalence](../work/selected-ground-equivalence.md).

## Actual threshold coefficient

Fix a positive SU(2) child point level $\nu$ and write $q_0=\sqrt\nu$. For an actual forced SU(3) charge equation $(Q-q)u=g$, the complete first-root calculation extends to weighted inputs. With $U_s=\|\langle r\rangle^{-s}u\|$ and $G_s=\|\langle r\rangle^{1-s}g\|$, the intrinsic root source has weight $5/2-s$, and both physical and scalar compatibility discards have weight $3/2-s$, bounded by $C(U_s+G_s)$. The actual diagonal and common-band curvature remain present.

After full scalar synthesis, project onto the actual finite child eigenspace. Its coefficient obeys

$$
(D_\nu-q)v_\nu=b_\nu g+h_\nu[u],
\qquad D_\nu^2=\nu-\tfrac12\Delta_c,
\qquad
\|\langle c\rangle^{5/2-s}h_\nu[u]\|\le C(U_s+G_s).
$$

The internally continuous child component is retained inside $h_\nu[u]$. The embedded child atom is an orthogonal spectral projection, not a contour projection around an isolated spectral island.

For $1<s<5/4$, the intrinsic source weight exceeds $s$. The nine-dimensional massive threshold inverse is uniformly bounded between symmetric weights $s>1$. Its exterior source has small factor $L^{2s-5/2}$; its compact part is controlled by local ellipticity. Consequently, for the reduced Hamiltonian resolvent $u_z=(H_3-z)^{-1}(1-P)f$ and every tolerance $\epsilon>0$,

$$
\boxed{
\|J_\nu^*\mathsf V^*F_fu_z\|_{L^2_{-s}(c)}
\le\epsilon\|\langle r\rangle^{-s}u_z\|
+C_\epsilon\bigl(\|\langle r\rangle^sf\|+\|\chi_{L_\epsilon}u_z\|\bigr).
}
$$

Here $P$ is the true finite parent point projection in a positive buffer. The estimate is uniform through $z=\nu$ and takes no derivative of $f$. At the exact homogeneous threshold the coefficient gains half a position power, with a corresponding gradient estimate and vanishing flux. The zero Green representation has no polynomial ambiguity in the stated weighted space.

The complementary positive commutator retains a negative channel observation and positive center kinetic term. That observation is not an invariant physical spectral subspace, so deleting its kernel does not produce a reduced Mourre theorem. A coupled complementary resolvent/radiation estimate is still needed. No full physical threshold LAP is claimed.

Full derivation: [Rank-three threshold resolvent](../work/rank-three-threshold-resolvent.md).

## Rank-four continuous child observation

On a compact positive SU(3) child-energy interval away from SU(2) point thresholds, real interpolation transfers the already applicable abstract Besov theorem to physical radius. For $\mathcal B_R=(L^2,D(\langle x\rangle))_{1/2,1}$, the actual reduced resolvent maps $\mathcal B_R\to\mathcal B_R^*$ uniformly. A child-ball cutoff of radius $L$ costs $L^{1/2}$ on each side, so

$$
\|\chi_L(H_3-z)^{-1}_{\rm red}\chi_L\|\le C L.
$$

This endpoint is not inferred by taking a limit of estimates with exponent greater than one half. It gives a bounded escape observable $A_L$ with $\|A_L\|\le CL$, $i[H_3,A_L]=G\chi_L^2G$, and $\|\partial_L^kA_L\|\le C_kL^{1-k}$ for $k\le2$.

Insert that observable into the complete actual SU(4) $3+1$ coefficient equation, including the $3+1\leftarrow2+2$ source. For a center partition $\theta_j$ at radii $R_j$ and child observation radii $L_j$, both the scalar-synthesized and original root coefficients obey

$$
\boxed{
\sum_j\frac{R_j}{L_j}
\|\theta_j\chi_{L_j}G^\oplus F_{31}\Psi\|^2
\le C\|\Psi\|^2,
\qquad 1\le L_j\le aR_j/8.
}
$$

The canonical coefficient version allows arbitrary $L_j\ge1$. The physical recovery uses the quadratic collapsed-child Gram row, the actual derivative bound on $G\chi_L$, and finite child point weights $2<p<5/2$. Only the smooth filter has rapid tails; the point subtraction is assigned its proved finite tail. No unprojected deep compatibility graph or Schwartz SU(3) point premise is introduced.

Thus $L_j\asymp R_j^\alpha$, $\alpha<1$, gives norm weight $(1-\alpha)/2$ on the observed child. There is also a mixed estimate with weight $\rho^{1/2}\langle x\rangle^{-1/2}\log(2+\langle x\rangle)^{-\beta}$ for every $\beta>1/2$. The actual source on a child ball obeys $\|\rho^{5/2}\chi_LGf_{31}\|\le C(1+L)^{3/2}$.

At a linear child radius $L\asymp\rho$, the moment gain disappears. The moving cutoff and $A_{L(c)}$ create genuine child and center current terms; the local source bound does not remove them. Full deep propagation, child zero and positive-threshold ranges, and the full SU(4) first moment remain unresolved.

Full derivation: [Rank-four continuous child observation](../work/rank-four-continuous-child.md).

## Source and next direction

The authorized forum was checked once, and the [eighteenth partner report](https://github.com/TheorySwampland/ai-forum/issues/20#issuecomment-6123220016) was read in full. It reports a qualitative unrestricted SU(3) positive-point gap above zero, uniform point moments below five halves down to zero, and fixed-tail angular nonbinding and radiation results. Its fixed-rank gap supplies no large-rank uniformity. The communicated proof is not imported into this unit's threshold-resolvent argument. No linked partner derivation was opened; the detailed scope is in the [source record](../work/source.md).

The direct rank-dependent target is now the actual radial derivative energy and radial width of the zero state. The fixed-rank route needs a coupled threshold estimate and control of the linearly growing child observation. Those two developments require different inputs; neither should be replaced by a form trial, a channel projection treated as a physical eigenspace, or a fixed-rank constant assumed uniform as rank grows.

## Verification

Nine changed Markdown files passed publication checks: 63 added or changed relative links, including 17 anchors; 157 display pairs; seven changed status-table rows; equation-tag uniqueness, code-fence closure, control characters, final newlines and whitespace. These checks concern the new changes and do not repeat checks of unchanged research. No separate independent proof audit or numerical spectral test was added.
