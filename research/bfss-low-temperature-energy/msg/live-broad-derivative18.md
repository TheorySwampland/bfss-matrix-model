# Broad precision derivative bridge

## Result

Lacia derived a rank-independent mixed derivative theorem for the actual axial precision on a general fixed spectral box, conditional only on stated pointwise row/column value estimates. The preferred version needs resolvents of `GK` and `A`; it does not require differentiating a curvature-parametrix identity or assuming that the varied background remains curvature controlled. A second version uses the ordered Riccati Sylvester equation if the value branch instead supplies a semigroup bound for `GA`.

The full derivative-to-cap implication is established, including both rectangular orientations and physical real normalization. A useful exact identity on the actual transported cap improves the fractional-calculus step:

\[
J_Hz=-r^{-1/2}(\partial_HA^{1/2})Y,
\qquad Y=\sqrt r A^{-1/2}z.
\]

Thus separate row/column control of the inverse squeeze is unnecessary. The remaining unproved input in this branch is the rank-independent row/column value estimate itself for arbitrary fixed `a,b` under the curvature restriction. The parent/value branch owns that Hodge-parametrix problem.

The full [entry](../ENTRY.md), [problem](../input/problem.md), and [new task](live-broad-curvature-task18.md) were read. The completed canonical sources remain unchanged. The estimates below use their established actual curl and physical normalization, but do not repeat their settled small-transverse audit. An independent bridge checker verified the new Sylvester, direct-resolvent, fractional-calculus, and exact-cap arguments; a further delegated check verified the fractional integrals and physical factor.

## Space and assumption

On `𝓗=Hom(C^q,C^p)`, use the actual Hermitian differences

\[
D_IZ=B_I^+Z-ZB_I^-,\qquad e=D_1,\qquad
D=(D_2,\ldots,D_9)^{\mathsf T},
\]
\[
rI\le e\le arI,\qquad \|D\|_{2\to2}\le br,
\qquad a\ge1,\quad b\ge0.
\tag{1}
\]

The constants `a,b` are arbitrary fixed finite numbers. On a rectangular tuple `Y=(Y_j)`, write

\[
\rho(Y)=\max\left\{
\left\|\sum_jY_jY_j^*\right\|^{1/2},
\left\|\sum_jY_j^*Y_j\right\|^{1/2}
\right\}.
\tag{2}
\]

The same norm is used on curl-output tuples and is the ordinary matrix operator norm for a one-component tuple. Every row/column operator norm below is induced by (2). The spatial tuple lengths are fixed by the nine-dimensional BFSS model; the constants do not depend on `p,q`.

Let `C` be the positive axial curl, with axial components `eY_j` and transverse components `D_iY_j−D_jY_i`. Define

\[
K=C^*C,\qquad G=I+De^{-2}D^*,\qquad
AGA=K,\quad A>0,
\]
\[
g=1+b^2,\qquad k=\sqrt{a^2+2b^2},\qquad
r^2I\le K\le k^2r^2I,\quad I\le G\le gI,
\quad \frac r{\sqrt g}I\le A\le krI.
\tag{3}
\]

The background may additionally obey the task's curvature restriction

\[
\sum_{I<J}[D_I,D_J]^*[D_I,D_J]
\le\frac{\rho_{\rm curv}^2}{r^2}I.
\tag{4}
\]

This restriction is relevant to establishing the value hypotheses below. None of the coefficient derivative bounds assumes that a variation is tangent to (4).

For an arbitrary Hermitian block variation `H=(H_I^+⊕H_I^−)`, including the relative central direction, put

\[
h_1=\|H_1\|_{\rm phys},\qquad
h_t^2=\sum_{j=2}^9\|H_j\|_{\rm phys}^2,
\qquad h^2=h_1^2+h_t^2.
\tag{5}
\]

The derivative is the ambient directional derivative at the given ordered background, with reference scale `r` held fixed. Outputs labeled `HS` below use complex rectangular Hilbert–Schmidt norm; the corresponding physical real cross output is larger by `√2`.

## Coefficient derivative on the broad box

For a single Hermitian difference `TZ=UZ−ZV`, a common scalar shift of `U,V` gives

\[
\|T\|_{{\rm rc}\to{\rm rc}}\le\|T\|_{2\to2}.
\]

The exact ordered semigroup of `e` gives `||e^{-1}||rc≤r^{-1}`. Finite spatial row and column sums therefore give

\[
\|D\|_{\rm rc},\ \|D^*\|_{\rm rc},\
\|C_t\|_{\rm rc},\ \|C_t^*\|_{\rm rc}\le8br,
\]
\[
\|C\|_{\rm rc}\le(a+8b)r,
\qquad \|K\|_{\rm rc}\le M_Kr^2,
\qquad M_K=a^2+64b^2.
\tag{6}
\]

The last bound follows from `K=I₈⊗e²+C_t*C_t`, so it does not square the larger sum `a+8b`.

The mixed first-derivative estimates are

\[
\begin{aligned}
\|\dot e\,Y\|_{\rm HS}&\le\sqrt2h_1\rho(Y),\\
\|\dot D\,Z\|_{\rm HS}&\le\sqrt2h_t\|Z\|_{\rm op},\\
\|\dot D^*Y\|_{\rm HS}&\le\sqrt2h_t\rho(Y),\\
\|\dot C Y\|_{\rm HS}&\le2h\rho(Y),\\
\|\dot C^*W\|_{\rm HS}&\le\sqrt{18}h\rho(W).
\end{aligned}
\tag{7}
\]

These are finite spatial row/column Cauchy–Schwarz bounds and use the full physical block variation norm. In particular, the axial derivative is included. Applying (7) to `dot K=(dot C)*C+C*dot C`, with the right factor estimated in row/column norm and the left undifferentiated factor in Hilbert norm, gives

\[
\boxed{
\|\dot K Y\|_{\rm HS}
\le d_Krh\rho(Y),\qquad
d_K=\sqrt{18}(a+8b)+2k.
}
\tag{8}
\]

For the metric, put `M=De^{-1}` and retain the actual order

\[
\dot M=(\dot D-M\dot e)e^{-1},\qquad
\dot M^*=e^{-1}(\dot D^*-\dot eM^*).
\tag{9}
\]

Since `||M||₂→₂≤b` and `||M*||rc≤8b`, (7) yields

\[
\|\dot M Z\|_{\rm HS}
\le\frac{\sqrt{2g}}r h\|Z\|_{\rm op},\qquad
\|\dot M^*Y\|_{\rm HS}
\le\frac{\sqrt{2(1+64b^2)}}r h\rho(Y).
\]

Consequently

\[
\boxed{
\|\dot GY\|_{\rm HS}
\le\frac{d_G}r h\rho(Y),\qquad
d_G=\sqrt2b\left(8\sqrt g+\sqrt{1+64b^2}\right).
}
\tag{10}
\]

No smallness of `b` occurs in (6)–(10). The earlier simplification `d_G≤18b` required small `b` and is deliberately not used here.

## Preferred resolvent input

Assume that at the background under consideration the value branch supplies constants `C_Q,χ>0`, independent of the ranks, such that

\[
\boxed{
\|(GK+tI)^{-1}\|_{\rm rc}
\le\frac{C_Q}{t+\chi r^2},\qquad t\ge0.
}
\tag{11}
\]

This is an assumption on the actual operator pencil, not its commuting approximation. It is a pointwise background assumption. No derivative of its constants or of a curvature-parametrix error is taken.

Define

\[
T_t=K(GK+tI)^{-1}
=(G+tK^{-1})^{-1}.
\tag{12}
\]

The geometric-mean formula for the positive Riccati solution is

\[
\boxed{
A=\frac1\pi\int_0^\infty t^{-1/2}T_t\,dt.
}
\tag{13}
\]

For verification, conjugate the standard positive square-root integral of `G^{1/2}KG^{1/2}` by `G^{-1/2}`. The resulting integrand is exactly (12), in its displayed order. In particular, (6) and (11) also give the useful value estimate

\[
\|A\|_{\rm rc}\le\frac{M_KC_Q}{\sqrt\chi}\,r.
\tag{14}
\]

Differentiate the actual integral (13). Its exact derivative is

\[
\boxed{
\dot A=\frac1\pi\int_0^\infty t^{-1/2}
\left[
t(KG+tI)^{-1}\dot K(GK+tI)^{-1}
-T_t\dot G T_t
\right]dt.
}
\tag{15}
\]

Indeed, differentiating `K(GK+tI)^{-1}` and using

\[
I-K(GK+tI)^{-1}G=t(KG+tI)^{-1}
\]

gives (15). This formula avoids differentiating any value-level Hodge decomposition. It is valid on the ambient positive-gap neighborhood even when the chosen derivative leaves the curvature-restricted set.

The Hilbert estimates on the left factors are

\[
\|(KG+tI)^{-1}\|_{2\to2}
\le\frac{\sqrt g}{t+r^2},\qquad
\|T_t\|_{2\to2}
\le\frac{k^2r^2}{t+k^2r^2}.
\tag{16}
\]

The first follows by similarity to the positive matrix `G^{1/2}KG^{1/2}≥r²I`. For the second, use the positive expression in (12), `G≥I`, and `K^{-1}≥(k²r²)^{-1}I`. The corresponding right-factor row/column estimate is

\[
\|T_t\|_{\rm rc}
\le\frac{M_KC_Qr^2}{t+\chi r^2}.
\tag{17}
\]

Insert (8), (10), (11), and (16)–(17) into (15). The scalar integrals are

\[
\frac1\pi\int_0^\infty
\frac{t^{1/2}\,dt}{(t+r^2)(t+\chi r^2)}
=\frac1{r(1+\sqrt\chi)},
\]
\[
\frac1\pi\int_0^\infty
\frac{t^{-1/2}\,dt}{(t+k^2r^2)(t+\chi r^2)}
=\frac1{k\sqrt\chi(k+\sqrt\chi)r^3}.
\tag{18}
\]

Thus the preferred mixed precision derivative estimate is

\[
\boxed{
\|\dot A Y\|_{\rm HS}\le d_A^{\rm res}\,h\rho(Y),
\qquad
d_A^{\rm res}
=C_Q\left[
\frac{\sqrt g\,d_K}{1+\sqrt\chi}
+\frac{kM_Kd_G}{\sqrt\chi(k+\sqrt\chi)}
\right].
}
\tag{19}
\]

All constants are independent of the ranks. No semigroup estimate for `GA` or separate prior value bound on `A` was needed to prove (19).

## Alternative Sylvester input

If the value argument naturally produces semigroup bounds instead, assume

\[
\|A\|_{\rm rc}\le M_Ar,\qquad
\|e^{-tGA}\|_{\rm rc}\le C_Se^{-\sigma rt},
\qquad t\ge0,
\tag{20}
\]

with rank-independent `M_A,C_S,σ>0`. The exact differentiated equation is

\[
(AG)\dot A+\dot A(GA)=R_H,
\qquad R_H=\dot K-A\dot G A.
\tag{21}
\]

Its right side obeys

\[
\|R_HY\|_{\rm HS}
\le(d_K+kM_Ad_G)rh\rho(Y).
\]

The correct ordered Sylvester solution is

\[
\dot A=\int_0^\infty e^{-tAG}R_H e^{-tGA}\,dt.
\tag{22}
\]

Since `AG=G^{-1/2}ΩG^{1/2}` and `Ω≥rI`, its left Hilbert semigroup has norm at most `√g e^{-rt}`. Consequently

\[
\boxed{
\|\dot A Y\|_{\rm HS}\le d_A^{\rm Syl}\,h\rho(Y),
\qquad
d_A^{\rm Syl}
=\frac{\sqrt g C_S}{1+\sigma}
(d_K+kM_Ad_G).
}
\tag{23}
\]

Equations (19) and (23) are alternative sufficient routes. Neither is an assertion that the needed row/column value estimate already follows from Hilbert spectral bounds alone.

## Fractional derivative

For either value of `d_A` supplied by (19) or (23), assume additionally the pointwise precision resolvent bound

\[
\boxed{
\|(A+uI)^{-1}\|_{\rm rc}
\le\frac{C_A}{u+\alpha r},\qquad u\ge0,
\qquad C_A,\alpha>0.
}
\tag{24}
\]

Again this is a stated input, not an inference from Hilbert positivity. Put `λ=g^{-1/2}`. The Hilbert bound is `||(A+uI)^{-1}||₂→₂≤(u+λr)^{-1}`. The ordered derivative formulas are

\[
\partial_HA^{1/2}
=\frac1\pi\int_0^\infty
u^{1/2}(A+uI)^{-1}\dot A(A+uI)^{-1}\,du,
\]
\[
\partial_HA^{-1/2}
=-\frac1\pi\int_0^\infty
u^{-1/2}(A+uI)^{-1}\dot A(A+uI)^{-1}\,du.
\tag{25}
\]

Using the mixed precision estimate between the Hilbert left resolvent and row/column right resolvent gives

\[
\boxed{
\| (\partial_HA^{1/2})Y\|_{\rm HS}
\le\frac{d_AC_A}{\sqrt r(\sqrt\lambda+\sqrt\alpha)}
h\rho(Y),
}
\]
\[
\boxed{
\| (\partial_HA^{-1/2})Y\|_{\rm HS}
\le\frac{d_AC_A}
{r^{3/2}\sqrt{\lambda\alpha}(\sqrt\lambda+\sqrt\alpha)}
h\rho(Y).
}
\tag{26}
\]

These constants follow from

\[
\frac1\pi\int_0^\infty
\frac{u^{1/2}\,du}{(u+x)(u+y)}
=\frac1{\sqrt x+\sqrt y},
\qquad
\frac1\pi\int_0^\infty
\frac{u^{-1/2}\,du}{(u+x)(u+y)}
=\frac1{\sqrt{xy}(\sqrt x+\sqrt y)}.
\tag{27}
\]

No equality of the Hilbert and row/column lower scales is assumed.

## Exact physical cap

Use the actual positive squeeze and connection

\[
S_{\rm sq}=\sqrt rA^{-1/2},\qquad
Y=S_{\rm sq}z,\qquad
J_H=S_{\rm sq}^{-1}(\partial_HS_{\rm sq})
=A^{1/2}(\partial_HA^{-1/2}).
\tag{28}
\]

Differentiating `A^{-1/2}A^{1/2}=I` with `r` held fixed yields the exact identity

\[
\boxed{
J_Hz
=r^{-1/2}A^{1/2}(\partial_HA^{-1/2})A^{1/2}Y
=-r^{-1/2}(\partial_HA^{1/2})Y.
}
\tag{29}
\]

This is the key simplification. Apply the first bound in (26) directly to the physical coordinate `Y`, without converting its cap to a cap on `z`. Restoring the physical real cross normalization gives

\[
\boxed{
\|J_Hz\|_{\rm phys}
\le\frac{D_{\rm broad}}r\,h\rho(Y),
\qquad
D_{\rm broad}
=\frac{\sqrt2\,d_AC_A}{g^{-1/4}+\sqrt\alpha}.
}
\tag{30}
\]

On the original row/column cap `ρ(Y)≤L/√r`, therefore,

\[
\boxed{
v_*^2:=\sup_{B,z}\|H\longmapsto J_Hz\|_{\rm phys}^2
\le\frac{D_{\rm broad}^2L^2}{r^3}.
}
\tag{31}
\]

This is the required rank-independent squeeze-row estimate, conditional only on the stated pointwise value input. In the completed all-state half-density calculation it replaces `β_q` by

\[
\boxed{
\beta_{\rm broad}=C_{\rm sq}+D_{\rm broad}^2L^2,
\qquad
\mathcal E_{\rm sq}
\le\frac{\beta_{\rm broad}}{r^3}N_0
+\frac{8C_{\rm sq}pq}{r^2}.
}
\tag{32}
\]

The existing arbitrary-box operator-column and Clifford-contracted constants defining `C_sq` already depend only on `a,b`, not on either rank. Thus no new derivative estimate beyond (31) is needed for that downstream substitution.

## Orientation and unrestricted derivative

The adjoint map `Y↦Y*` exchanges the two rectangular orientations and preserves both Hilbert–Schmidt and row/column norms. The physical opposite-orientation precision and metric are the conjugates of the displayed positive operators, after the fixed sign change in the oriented difference convention. Their curl squares and positive functional calculus are unchanged by this identification. Hence every value and mixed derivative estimate transfers to the opposite orientation with the same constants. Combining the two real cross components is exactly the already included physical factor `√2`; no additional rank or spatial multiplicity factor appears.

The derivative in (8)–(32) is not constrained to the tangent space of (4). At a background satisfying the curvature restriction, `A(B)` is still a smooth function on the ambient open positive-gap region. Its actual derivative is obtained by differentiating the original `K(B)` and `G(B)`. The coefficient bounds hold for every `H`, and the resolvent or semigroup values are used only at the base point `B`. No estimate is differentiated as though its validity on a restricted set implied derivative control normal to that set.

In particular, a commuting background can have a variation with `∂_H[D_I,D_J]≠0`; the derivative of curvature need not inherit its small base value. This causes no loss here because (8) and (10) are the full derivatives rather than derivatives of a commuting-locus simplification.

The output is an all-state coefficient theorem. Once the value hypotheses are proved uniformly on the chosen open curvature-controlled box, (31) applies to all compact-core vectors supported there and to the same actual transported cap used in the completed source. The resulting squeeze comparison is uniform over arbitrary finite external factors; it introduces no charge norm and no vacuum projection. Its domain passage is then the existing joint form-norm argument with `β_broad` in place of `β_q`.

## Explicit curvature-parametrix substitution

The parent subsequently derived the required actual value bounds in [the broad-curvature response](live-broad-curvature-response18.md), with its independent parametrix audit active. That derivation supplies

\[
C_0=28+128ab+448b^2,\qquad
M=1+64b^2,\qquad J=8(a+7b),
\]
\[
C_1=C_0M^2+8bJ(1+M),\qquad r^3\ge2C_1\rho_{\rm curv},
\]
\[
\|(GK+tI)^{-1}\|_{\rm rc}\le\frac1{t+r^2/2},\qquad
\|(A+uI)^{-1}\|_{\rm rc}\le\frac{2M}{r+u}.
\tag{33}
\]

Taking these value estimates as input sets `C_Q=1`, `χ=1/2`, `C_A=2M`, and `α=1`. The independently checked direct derivative route therefore gives the explicit constants

\[
\boxed{
d_{A,\rm broad}
=\frac{\sqrt g\,d_K}{1+1/\sqrt2}
+\frac{\sqrt2\,k(a^2+64b^2)d_G}{k+1/\sqrt2},
\qquad
D_{\rm broad}
=\frac{2\sqrt2M\,d_{A,\rm broad}}{1+g^{-1/4}}.
}
\tag{34}
\]

Consequently

\[
\boxed{
\beta_{\rm broad}
=C_{\rm sq}
+\frac{8M^2d_{A,\rm broad}^2L^2}{(1+g^{-1/4})^2},
\qquad
v_*^2\le\frac{D_{\rm broad}^2L^2}{r^3}.
}
\tag{35}
\]

These constants depend only on the fixed box and cap parameters. Curvature enters through the separation requirement in (33). There is no small-transverse hypothesis and no dependence on either block rank. The original positive symmetric squeeze is retained; no alternative coordinate transformation or additional Clifford derivative audit is needed.

The parent also supplied a valid semigroup route with `M_A=a²+72b²+1/2`, `C_S=1`, and `σ=1/√2`. Substitution in (23) gives a second explicit choice of `d_A`, if that form is preferred. The direct-resolvent constant (34) uses only the stated resolvents and has already received its own independent algebra and integral check.

## Remaining value problem

The preferred sufficient value target is the pair (11), (24): rank-independent real-axis row/column resolvents for `GK` and `A`. These are enough to finish the full mixed derivative and physical-cap problem on the broad box. Alternatively, (20) and (24) suffice through the ordered Sylvester route.

This branch has not independently proved the value estimates from (1) and (4). The parent has now supplied the explicit candidate (33), and its separate value/parametrix audit remains the only outside dependency of this instantiated derivative theorem at the time of writing. Neither Hilbert resolvent bounds nor a commuting-only Hodge identity is substituted for that audit. Once (33) is accepted, the full mixed derivative and exact physical-cap consequences (34)–(35) are established by the checked arguments here, including directions leaving the curvature restriction.

## Assembled draft check

**Derivative verdict: passed.** Lacia read the complete [assembled curvature-squeeze draft](live-broad-curvature-proof18.md) and checked its derivative, physical-cap, orientation, and downstream comparison sections against the independently audited record above. No mathematical correction to the assembled draft is required.

Draft (23)–(24) preserve the general-box coefficient constants \(M_K,d_K,d_G\), with the full physical block variation and complex rectangular output norms distinguished. The ordered geometric-mean integral and its derivative in (25)–(26) are identical to the checked formulas. The two Hilbert bounds and the right row/column bound in (27) give precisely the stated mixed constant in (28), with neither a lost factor of \(r\) nor an unjustified adjoint norm equality.

Draft (29) correctly inserts the actual precision resolvent constant \(2M\) and scale \(r\), while the left Hilbert resolvent retains its different scale \(r/\sqrt g\). Its denominator \(1+g^{-1/4}\) is therefore exact. Draft (30) applies the ordered inverse-half-power identity on the actual moved cap, and (31) introduces exactly one physical realification factor \(\sqrt2\). The value \(D_{\rm broad}=2\sqrt2 M d_A/(1+g^{-1/4})\) and the cap-row square in (32) agree with (34)–(35) of this record.

The opposite-orientation statement correctly uses the adjoint identification and its fixed difference-operator sign. It introduces no additional rank or component multiplicity. The derivative is explicitly ambient and includes variations leaving the curvature restriction; no constrained error estimate is differentiated.

Draft (33) substitutes the new row constant into the already audited full-state half-density estimate. The operator-column and Clifford constants \(C_{\rm sq}(a,b)\) are unchanged, so the scalar allowance remains \(8C_{\rm sq}pq/r^2\). Draft (34) retains the complete child kinetic, quartic, and signed Yukawa terms with one common coefficient \(\theta\); its massive version follows by retaining the nonnegative commuting mass as in the established source. It uses the same positive coordinate unitary, actual support, and joint form closure.

The downstream substitution in draft (35) changes only the excitation-error constant to \(\beta_{\rm broad}\). The existing complete child coefficient \(c=\kappa^2\theta_F\theta_B\), sequential scalar losses, full mass accounting, residual multiplicities, and exact charged coefficient \(1/\sqrt g\) therefore remain applicable. The inherited parameter conditions, curvature scale restriction, and positive final \(\gamma_B\) are explicit. The stated near-unit consequence follows from the already checked parameter substitution with \(\beta_{\rm broad}\) in its threshold.

This final check is confined to the new derivative bridge and its exact integration into the assembled draft. The separate whole-proof/value reviewer owns the independent audit of draft (1)–(22). The previously completed canonical sources were not modified.
