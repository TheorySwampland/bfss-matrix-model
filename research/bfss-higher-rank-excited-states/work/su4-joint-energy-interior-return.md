# SU(4) joint energy interior return

Date: 2026-10-25. Batch: 108. Status: a joint child/center energy partition controls the entire bounded continuous positive-source return observed in the growing physical \(22\) interior. The estimate uses the original positive plateau forcing and keeps the moving source caps in their actual order. The outer-positive piece has a full unrestricted-child return; the child-positive pieces retain their physical child observation. The exact opposite-current sum is estimated after cancellation of its auxiliary current. Its original padding-current return and moving-cap field commutator remain explicit. The unit [entry](../ENTRY.md) was read fully; current status and next step 5 were consulted.

## Original source and observation

Keep the actual global constraint
\[
(H_4-z)u=F=Ar_a+I_{\rm phys}r_s,\qquad
r_a=M_d^{-1}(\xi-j^\sharp f),\qquad
r_s=\mathcal S_Af-jM_d^{-1}\xi.
\]
The original coupled norm \(N\) controls the critical physical graph, both positive global residuals and the independent old graph and residual. All source Gram and incidence entries retain their original meaning.

On the actual larger \(22\) padding put
\[
K=h_1+h_2+T_Y,\quad h_i=D_i^2,\quad T_Y=-\tfrac12\Delta_Y,
\quad Y\in\mathbb R^9,\quad m=\langle Y\rangle,
\quad a=J_{22}^*\zeta u.
\]
Its complete source remains
\[
S=(K-z)a
=J_{22}^*\zeta F-\Delta_{22}a-\mathcal M_{22}^*g
+J_{22}^*[H_4,\zeta]u.
\tag{1}
\]

Use a real smaller coefficient padding \(\beta\) whose complete physical section kernel and charge support lie in the plateau of \(\zeta\), as in [upper cone current admission](su4-upper-cone-current-admission.md), equation (14). It has the original upper cone \(r_i=\langle X_i\rangle\le Cm\), bounded scaled derivatives and
\[
\boxed{
F_+=\beta S\in\mathcal Y_\sigma^{\rm out},\qquad
\|F_+\|_{\mathcal Y_\sigma^{\rm out}}\le CN,\qquad
\tfrac12<\sigma<1.
}
\tag{2}
\]
This is a bound for the complete source multiplied by \(\beta\). The field \(\beta a\) has the additional source \([K,\beta]a\).

Let
\[
\Theta=\theta_1\theta_2,\qquad
\theta_i=\chi_i(r_i/(c_i m^{\alpha_i})),\qquad 0<\alpha_i<1,
\]
where these are the actual proper physical interior cuts. Take a compact parent interval \(I=[E_-,E_+]\subset(0,\infty)\), a fixed ceiling \(M>E_++2\), and the original bounded continuous source factors
\[
E_{i,c,M}=\mathbf1_{[0,M]}(h_i)(1-G_i-P_{i,M}),
\quad
C_{i,R}=(1-G_i)(1-\chi_i(h_i/\varepsilon_{i,R})).
\]
Here \(P_{i,M}\) is the entire finite positive point space through \(M\), and \(\varepsilon_{i,R}\to0\) is the same shrinking auxiliary band in the two opposite sources. Define
\[
\mathcal C_{\rm src}
=\sum_R C_{1,R}E_{1,c,M}C_{2,R}E_{2,c,M}\pi_R(Y).
\tag{3}
\]
It is bounded on every fixed outer form and dual form, with first outer derivative \(O(m^{-1})\). No spatial support is assigned to its child-spectral output.

The new result is
\[
\boxed{
\Theta R_K^\pm(z)\mathcal C_{\rm src}\beta:
\mathcal Y_\sigma^{\rm out}\longrightarrow
\mathcal V_{-t}^{\rm out}
\quad\hbox{uniformly bounded with strong selected limits},
\quad \sigma,t>\tfrac12,\quad t<1.
}
\tag{4}
\]
The full child charge and outer derivative endpoints are included. The reflected selected limits are strong as well. The output in (4) is the actual interior observation; the factor \(\Theta\) is essential in the child-positive pieces. In applying (4) to (2), one can choose a larger padding equal to one near \(\operatorname{supp}\beta\), or simply use the proved support condition on \(F_+\). No extra \(\beta\) is inserted into the original source equation.

## Uniform outer-positive return

Let \(A\ge0\) be any self-adjoint physical child, with arbitrary spectrum and multiplicity. If \(q(T_Y)\) is smooth, vanishes for \(T_Y\le c>0\), and is constant outside a bounded energy interval, then
\[
\boxed{
R_{A+T_Y}^\pm(z)q(T_Y):
\mathcal Y_\sigma^{\rm out}\longrightarrow\mathcal V_{-t}^{\rm out},
\qquad \sigma,t>\tfrac12,
}
\tag{5}
\]
uniformly and in operator norm continuously on a closed selected strip over \(I\). Both endpoints use the complete \(A+T_Y\) form.

Indeed resolve the actual spectrum of \(A\). For bounded \(\lambda\), the fiber is the free operator
\[
(T_Y-(z-\lambda))^{-1}q(T_Y).
\]
When its energy meets the support of \(q\), the strict positive-energy free form LAP applies uniformly on a compact interval bounded away from zero. Near and below zero the cutoff gives an actual spectral gap. At large outer frequency the usual elliptic form bound supplies the remaining part. These are the free estimates used in [ground and unrestricted child return](su4-ground-unrestricted-child-return.md); no threshold estimate with source exponent \(2-t\) is needed after this positive kinetic cutoff. The bounded-\(\lambda\) fiber forms have uniformly equivalent mass.

For \(\lambda>L>2(E_++1)\), the full form ratio
\[
\sup_{\mu\ge L}\frac{1+\mu}{|\mu-z|}
\]
is bounded, and the corresponding difference ratio is \(O(|z-w|/L)\). The embeddings of a positive outer source into the unweighted form dual and of the unweighted form into \(\mathcal V_{-t}^{\rm out}\) finish the high-child part. Thus the actual direct integral proves (5), including its uniform norm-continuity modulus. No child spectral trace or finite-dimensional replacement is used.

In particular (5) can be applied directly to the literal source (3), since that source multiplier is bounded on \(\mathcal Y_\sigma^{\rm out}\). Multiplication by \(\Theta\) afterward preserves the target form.

## Positive child and physical residence

The companion [positive child local return](su4-positive-child-local-return.md), equation (3), supplies the following actual tensor estimate. Fix a smooth child energy profile \(\eta\) in a compact subset of \((0,\infty)\), and remove the complete finite point space in a larger interval. For \(s>1/2\), the accepted physical child LAP and the spectral resolution of an arbitrary nonnegative spectator \(A\) give
\[
R_{h+A}^\pm(z)\eta(h)P_c:
\mathcal Y_s^{\,r}\longrightarrow\mathcal V_{-s}^{\,r}.
\tag{6}
\]
The spaces carry the child position weight \(r^{\pm s}\), but their form includes both child and spectator energies. On bounded spectator energy this is the original child LAP with uniformly equivalent forms. The high spectator tail uses its genuine gap and a softened child weight. Thus all spectator thresholds and multiplicities remain.

For completeness, the only weight conversions required here are literal multiplier maps:
\[
\begin{aligned}
\beta &: \mathcal Y_\sigma^{\rm out}\longrightarrow\mathcal Y_s^{\,r_i},
&&s<\sigma,\quad r_i\le Cm\ \hbox{on its support},\\
\Theta &: \mathcal V_{-s}^{\,r_i}\longrightarrow\mathcal V_{-t}^{\rm out},
&&\alpha_i s<t.
\end{aligned}
\tag{7}
\]
For the first line, duality reduces the assertion to
\[
\|m^{-\sigma}\beta v\|_{\mathcal V_0}
\le C\|r_i^{-s}v\|_{\mathcal V_0};
\]
the coefficient \(m^{-\sigma}r_i^s\beta\) and its charge product-rule coefficients are bounded. The second uses \(m^{-t}r_i^s\Theta\), bounded by \(Cm^{\alpha_i s-t}\), and the proper cut derivatives. This proof retains the full physical child radius and does not substitute a scattering position.

Choose
\[
\tfrac12<s_i<\min\{\sigma,t/\alpha_i\}.
\tag{8}
\]
Such a choice exists for every \(\sigma,t>1/2\) and \(\alpha_i<1\). Equations (6)–(8) pay the entire upper-cone positive source observed in the sublinear child interior. For fixed physical cuts of radius \(L\), (6) has the familiar bound \(CL^{2s}\), which approaches the residence power \(L\). This is a bound with physical observation on both sides. Dropping the child observation would change its target space and is not justified.

## Exact joint energy partition

Choose \(c>0\) with \(6c<E_-\), and a smooth \(\ell\), equal to one below \(c\), zero above \(2c\), and between zero and one. The commuting joint spectral factors
\[
\begin{aligned}
B_0&=1-\ell(T_Y),\\
B_1&=\ell(T_Y)(1-\ell(h_1)),\\
B_2&=\ell(T_Y)\ell(h_1)(1-\ell(h_2)),\\
B_-&=\ell(T_Y)\ell(h_1)\ell(h_2)
\end{aligned}
\qquad
B_0+B_1+B_2+B_-=1
\tag{9}
\]
are inserted after the literal source (3). The \(B_-\) term has \(K\le6c<E_-\), hence an ordinary full-form gap. The \(B_0\) term is (5).

For \(B_i\), split its positive child factor using a fixed smooth \(\rho(h_i)\), equal to one through \(E_++1/2\) and supported below \(E_++1<M\). The part with \(1-\rho(h_i)\) has child energy above the entire parent interval and is another full-form gap. The remaining child factor is
\[
\eta_i(h_i)=(1-\ell(h_i))\rho(h_i),
\tag{10}
\]
supported in one fixed positive band. Thus its own sharp ceiling \(E_{i,c,M}\) reduces there to the actual continuous projection. The sharp ceiling is not commuted through a physical cut, and no weighted LAP at that ceiling is needed.

For all sufficiently large outer annuli, \(\varepsilon_{i,R}<c\), so
\[
\eta_i(h_i)C_{i,R}=\eta_i(h_i).
\tag{11}
\]
The other child's cap remains before the inverse. It preserves the \(i\)-th child support and commutes with its position weight. Its bounded outer derivative makes it bounded on the complete outer source space and on the complete \(i\)-child weighted graph. Apply the first conversion in (7) before any outer momentum multiplier: the remaining source still has \(r_i\le Cm\). Then the spectator factors in (9) are bounded on that child-weighted space, (6) applies, and the second conversion gives the observed return.

There are only finitely many remaining outer annuli before (11) holds. On them \(\eta_iC_{i,R}\) is a finite family of smooth positive-energy profiles. Use (6) for that finite family directly. Their original outer and physical child supports are bounded before the spectral factor; all required conversions have finite constants. No positive spatial weight is assigned to a projected source.

These four pieces prove (4). Every spectral factor is used either adjacent to the resolvent or on its actual spectator space; no cap is moved through \(\Theta\), \(\beta\), or the physical current. Strict inequalities in (8) give vanishing tails for the two weight-conversion maps. The accepted selected child limits and the gap terms give strong selected limits of the complete finite decomposition, including its reflection. Thus strongly convergent inputs in the stated source graph have strongly convergent outputs. No operator-norm continuity or compactness of the complete form return is asserted.

## Complete opposite current sum

Put \(b=\beta a\), \(J_\Theta=[K,\Theta]\), and \(J_\beta=[K,\beta]\). The exact two equations are
\[
\begin{aligned}
(K-z)\Theta b&=\Theta(\beta S+J_\beta a)+J_\Theta b,\\
(K-z)(1-\Theta)b&=(1-\Theta)(\beta S+J_\beta a)-J_\Theta b.
\end{aligned}
\tag{12}
\]
All child currents, outer derivatives and mixed zeroth-order companions occur in these identities. Apply the same source operator (3) and the same original nonreal inverse to both complete right sides, and observe by \(\Theta\). Their sum is exactly
\[
\boxed{
\Theta R_K(z)\mathcal C_{\rm src}\beta S
+\Theta R_K(z)\mathcal C_{\rm src}J_\beta a.
}
\tag{13}
\]
The two \(J_\Theta b\) sources cancel before the estimate. Equation (4) proves a regular selected bound \(CN\) for the entire first term of (13), on the actual original positive forcing. It does not require either separate returned auxiliary current to have such a bound.

The second term is the original larger-padding current and remains in its inherited complete source equation. Its child support can lie at a relative-cone boundary and is not assigned the positive norm (2). Estimating it requires actual matching to the adjoining product descriptions or further physical propagation.

There is also an exact distinction between a source cap and a field cap. Since (3) depends on \(Y\),
\[
\Theta R_K(z)\mathcal C_{\rm src}(K-z)b
=\Theta\mathcal C_{\rm src}b
-\Theta R_K(z)[K,\mathcal C_{\rm src}]b,
\tag{14}
\]
where
\[
[K,\mathcal C_{\rm src}]
=-\nabla_Y\mathcal C_{\rm src}\cdot\nabla_Y
-\tfrac12\Delta_Y\mathcal C_{\rm src}.
\]
The derivatives of every annular partition are retained. Formula (14) is stated on the original nonreal form cores and in their actual completions. Source boundedness alone does not control this additional field-cap source, and the note does not omit it when comparing (13) with an extracted coefficient.

The new controlled object is therefore the complete positive-source contribution to the correlated continuous interior return, for the whole bounded continuous \(22\) sector and every sublinear observation exponent. The remaining padding return in (13), field-cap term in (14), full \(31\) row, and independent old/global source incidence are still present. Finite positive-point current transport and the six previously controlled sectors retain their earlier estimates. All original source metrics and opposite-current companions remain unchanged.
