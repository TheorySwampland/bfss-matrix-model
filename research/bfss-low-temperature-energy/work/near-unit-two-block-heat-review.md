# Near-unit two-block heat review

This independent review covers the complete [near-unit two-block heat comparison](near-unit-two-block-heat.md), equations (1)–(33). The complete [entry](../ENTRY.md), [problem](../input/problem.md), [external-charge theorem](two-block-external-charge-heat.md), [canonical connection comparison](two-block-canonical-connection.md), and [Gauss heat comparison](two-block-gauss-heat.md) were read. The numerical inputs were checked against the [bosonic squeeze](two-block-bosonic-squeeze.md) and [fermion dressing](block-fermion-dressing.md). A separate reviewer independently reconstructed the connection and dressing constants, then read all thirty-three equations of the final source and passed the complete theorem, including the heat parameter, arbitrary external representation, domain passage, and ambient dilation.

All thirty-three source equations pass. The result concerns the actual selected injective local Dirichlet tube and retains all charged internal sectors. It does not construct a global cover or prove a mass-uniform envelope.

The complete amended source was subsequently reread, including its fixed internal product-domain variant before equation (24). That variant also passes independently, with all thirty-three equation statuses unchanged. The additional domain audit below concerns this amended version.

## Geometric input

Put \(d=N^2-1\), \(r=R_0-6M\), and assume
\[
M\le R_0/64,\qquad r\ge256,\qquad
a_Y<r^{-1/2},\qquad
0<\delta\le\frac16,\qquad
\delta r^3\ge2^{24}.
\]
The constant cap \(M\), fixed gap lower bound \(r\), and tuning parameter \(\delta\) are independent of the internal and fast coordinates. Set \(\eta=36/r^3\) and \(c=1-\eta\).

The earlier external-charge theorem supplies the complete orbital Schur estimate. Its block coefficient is \(c\), and its scalar geometric allowance is \(14d/r^2\). This holds for arbitrary orbital covectors and introduces no external Casimir. At a fixed coset coordinate the external representation is constant in the internal directions, so it contributes no internal connection or curvature.

The frozen normal comparison has scalar allowance \(480d/r^2\). Its internal quartic loss is \(\varepsilon=2(1+2\sqrt2)/r^3<\eta\). The coherent internal repair gives
\[
\begin{aligned}
cT_A^\nabla+(1-\varepsilon)V_{\rm int}
+F_{\rm int}+M_m(A)
&=cH_{{\rm int},m}^\nabla
+(\eta-\varepsilon)V_{\rm int}
+\eta F_{\rm int}+\eta M_m(A)\\
&\ge cH_{{\rm int},m}^\nabla
-72\eta M d_{\rm int}.
\end{aligned}
\]
Since \(M\le r/58\), the last loss is less than \(45d/r^2\). Thus the previously established physical comparison, before the two new tunable square estimates, is
\[
\widetilde H_{\Omega,R}\ge
cT_C^\nabla+M_m(C)+cH_{{\rm int},m}^\nabla
+\frac12N_{\rm b}+F_{\rm exc}
-\frac{539d}{r^2}.
\]
The normal mass has been discarded only as a nonnegative term.

## Connection comparison

Write \(r_0=|c_1-c_2|\), \(\rho=r_0-6M\), \(r_{\rm f}=\lambda_{\min}(\Omega)\), and \(w=\lambda_{\max}(\Omega)\). The audited frequency estimates give
\[
\rho\ge r,\qquad
\frac{M}{r_0}\le\frac1{64},\qquad
\frac{M}{\rho}\le\frac1{58},\qquad
r_{\rm f}\ge\frac{\rho}{\sqrt2},\qquad
\frac{w}{r_{\rm f}}\le2,\qquad n_{\rm f}\le8d.
\]
The normal connection row estimate uses the physical endpoint amplitude:
\[
v(Y)\le\frac{90Ma_Y}{r_0^2},
\qquad
v(Y)^2\le\left(\frac{90}{64}\right)^2\frac1{r^3}.
\]
The factor \(1/64\) here comes from \(M/r_0\); replacing it by the weaker \(1/58\) would not recover the claimed rounded constant \(3\).

Equation (16) of the canonical connection source now gives
\[
\begin{aligned}
\mathcal E_\omega
&\le
\left[
\left(\frac{90}{64}\right)^2
+\frac{1872\sqrt2}{58^2}
\right]\frac{N_{\rm b}}{r^3}
+\frac{1584\cdot8}{58^2}\frac d{r^2}\\
&\le\frac3{r^3}N_{\rm b}+\frac{4d}{r^2}.
\end{aligned}
\]
This is an all-state form bound. The complete covariant supercharge curvature has allowance
\[
\frac{36\sqrt2}{r^3}N_{\rm b}
+\frac{288d}{r^2}
\le\frac{51}{r^3}N_{\rm b}+\frac{288d}{r^2}.
\]

For any two vectors and \(0<\delta<1\),
\[
\|x+y\|^2
\ge(1-\delta)\|x\|^2-\delta^{-1}\|y\|^2.
\]
Apply this inequality to every complete internal supercharge, with the connection contribution as \(y\). The canonical supercharge identity holds before an internal singlet constraint is imposed. Adding the positive mass leaves an additional favorable \(\delta M_m(A)\). Consequently
\[
H_{{\rm int},m}^\nabla
\ge(1-\delta)H_{{\rm int},m}^{\rm can}
-\left(\frac3\delta+51\right)\frac{N_{\rm b}}{r^3}
-\left(\frac4\delta+288\right)\frac d{r^2}.
\]
Multiplication by \(c\le1\) and insertion into the geometric input give
\[
\begin{aligned}
\widetilde H_{\Omega,R}\ge{}&
cT_C^\nabla+M_m(C)
+a_0 H_{{\rm int},m}^{\rm can}
+b_0N_{\rm b}+F_{\rm exc}\\
&-\left(827+\frac4\delta\right)\frac d{r^2},
\end{aligned}
\]
where
\[
a_0=c(1-\delta),\qquad
b_0=\frac12-\frac{3/\delta+51}{r^3}.
\]
The coefficient reduction in the negative terms is legitimate because their majorants are nonnegative. The tuning condition gives
\[
\frac{3/\delta+51}{r^3}
\le\frac{3+51/6}{2^{24}}<\frac18,
\qquad b_0>\frac38.
\]

## Dressing comparison

The squeeze source gives the physical row bound \(v_B\le720a_Y/r_0\). On the present narrow cone its averaged supercharge error obeys
\[
\mathcal E_B
\le
\frac{720^2+143/2}{r^3}N_0
+\frac{286d}{r^2},
\qquad N_0=r_0Q_{\rm b}^0.
\]
The complete fermion dressing error is
\[
\mathcal E_F\le\frac{110000d}{r^2}.
\]
Both dressings commute with the internal Clifford coefficients and superpotential and act trivially on the external factor. Their combined internal connection is the derivative of a complete unitary. There is no new curvature term.

The combined error satisfies
\[
\begin{aligned}
\mathcal E_{\rm total}
&\le2\mathcal E_B+2\mathcal E_F\\
&\le\frac{1036943}{r^3}N_0
+\frac{220572d}{r^2}\\
&\le\frac{1037000}{r^3}N_0
+\frac{220572d}{r^2}.
\end{aligned}
\]
The second tunable square comparison therefore yields
\[
a_0\mathscr D H_{{\rm int},m}^{\rm can}\mathscr D^*
\ge c(1-\delta)^2H_{{\rm int},m}^{\rm can}
-\frac{\mathcal E_{\rm total}}{\delta}.
\]
Using \(a_0\le1\) only weakens the negative error. The mass contribution is again favorable.

The actual fast gaps after dressing are
\[
\mathscr D N_{\rm b}\mathscr D^*
\ge\frac{29}{32\sqrt2}N_0,\qquad
\mathscr D F_{\rm exc}\mathscr D^*
\ge\frac{23r_0}{32}\mathsf n_{\rm ex}^0.
\]
Combining \(b_0>3/8\) with the dressing loss leaves a bosonic coefficient at least
\[
\frac{87}{256\sqrt2}-\frac{1037000}{\delta r^3}
\ge
\frac{87}{256\sqrt2}-\frac{1037000}{2^{24}}
>\frac{21}{128}>\frac1{16}.
\]
The penultimate inequality follows from \(\sqrt2<3/2\) and \(1037000<2^{20}\), so no decimal approximation is needed. Since \(N_0=r_0Q_{\rm b}^0\) and \(r_0\ge r\), the reference fast coefficient is at least \(r/16\) for both statistics.

The internal coefficient and scalar allowance satisfy
\[
\eta=\frac{36}{r^3}\le\delta,\qquad
c(1-\delta)^2\ge(1-\delta)^3\ge1-3\delta,
\]
and
\[
827+\frac{220576}{\delta}
\le\frac{827/6+220576}{\delta}
<\frac{222000}{\delta}.
\]
Reducing the coherent internal coefficient is valid because the complete canonical internal Hamiltonian with positive mass is nonnegative on the full internal space. The resulting actual form bound is
\[
\widehat H_{\Omega,R}\ge
cT_C^{\rm dressed}+M_m(C)
+(1-3\delta)H_{{\rm int},m}^{\rm can}
+\frac r{16}Q_{\rm ref}(C)
-\frac{222000d}{\delta r^2}.
\]

## Domain and heat audit

Each comparison is first made on smooth compactly supported equivariant sections of the actual transformed Dirichlet domain. The physical cone may depend on the internal coordinates after the squeeze. The proof does not replace that domain by a product before establishing the form inequality. Zero extension subsequently embeds it into the enlarged product comparison domain.

The amended source permits a fixed product \(\mathcal D=\mathcal D_1\times\mathcal D_2\subset\mathcal A_M\), with each \(\mathcal D_i\) open and invariant under its internal gauge action, provided \(\mathcal D\) contains the actual parent tube's internal-coordinate projection at every center. The requirement that \(\mathcal D\) be independent of the center and fast coordinates is essential. On compactly supported sections with internal support in \(\mathcal D\), the Kato frame and both dressings preserve \(A\), hence preserve that support. Their coefficients are defined on the entire amplitude cap before restriction; the radial construction need not remain inside \(\mathcal D\), and no star-shaped-domain assumption is needed.

The canonical internal Dirichlet forms are restrictions of the nonnegative complete-supercharge forms to compact cores in \(\mathcal D_i\), followed by Friedrichs closure. Their positivity therefore holds before gauge projection. Zero extension from the actual transformed tube goes into the chosen product \(\mathcal D\), with full fast fiber, and does not enlarge either internal factor to the full amplitude cap. The internal canonical operator is the tensor sum of the two operators on \(\mathcal D_i\); hence its representation multiplicity traces still factor exactly as \(Z_\lambda=Z_{1,\lambda_1}^{\mathcal D_1}Z_{2,\lambda_2}^{\mathcal D_2}\). All internal traces and assumed envelopes in source equations (24)–(33) retain these Dirichlet domains.

The reference Hermite projections depend on \(C\) and fast coordinates but not on \(A\). They preserve internal Dirichlet support and commute with the canonical internal operators on \(\mathcal D_i\). The same exact Galerkin restriction, gauge-invariant compact exhaustion, and projected diagonal-kernel argument therefore apply to the chosen product. This verifies the domain variant without assuming boundary regularity, connectedness, or star shape.

The center kinetic form retains its full unitary dressed connection and the constant coefficient \(c\). Its finite Hermite restriction splits into a unitary compressed connection and a nonnegative discarded square. Keeping the exact restricted forms for the Galerkin limit gives the same closed-form passage as in the complete Gauss heat source. The external factor is finite dimensional and does not change this argument. The projected positive-diagonal-kernel proof therefore applies with
\[
u=\beta(1-3\delta),\qquad s=\frac{\beta r}{16}.
\]
The nine relative-center coordinates have oscillator frequency \(m\sqrt c\). The sixteen real relative-center fermions contribute the factor \(256\).

At each reference fast degree \(j\), the exact residual multiplicity remains
\[
\dim\operatorname{Inv}_H
\left(V_R^*|_H\otimes V_\lambda\otimes\mathcal F_j\right).
\]
No representation dimension is inserted into this exact multiplicity. In particular, the fast vacuum can accompany a charged internal type occurring in \(R|_H\); the near-unit estimate does not assign such a contribution a positive fast penalty.

If the internal multiplicity traces satisfy \(Z_{i,\lambda_i}(u)\le d_{\lambda_i}B_i(u)\), their product satisfies \(Z_\lambda(u)\le d_\lambda B_1(u)B_2(u)\). For every finite \(H\)-representation \(W\),
\[
\sum_{\lambda\in\widehat H_0}
d_\lambda\dim\operatorname{Inv}_H(V_\lambda\otimes W)
\le\dim W.
\]
Apply this identity with \(W=V_R^*|_H\otimes\mathcal F_j\) and sum the nonnegative degrees. The complete fast heat factor is \(\coth(s/2)^{16n_1n_2}\). Thus the local normalized bound is
\[
\frac{Z_{\Omega,R}(\beta)}{\dim R}
\le
\exp\!\left(\frac{222000\beta d}{\delta r^2}\right)
\frac{256\,\coth(\beta r/32)^{16n_1n_2}}
{[2\sinh(\beta m\sqrt c/2)]^9}
B_1(u)B_2(u).
\]
The dimension argument applies directly to reducible \(R\) as well. For irreducible \(R\), the full physical isotypic heat trace has one additional factor \(\dim R\). The \(B_i\) remain assumed normalized multiplicity envelopes and need not be singlet traces.

## Ambient dilation audit

For \(n=n_1+n_2\), ambient coefficient \(K\ge n\), and \(\gamma=(n/K)^{1/3}\), the unitary coordinate dilation \(X=\gamma Z\) gives
\[
H_{n\mid K,m}\simeq\gamma H_{n\mid n,m/\gamma}.
\]
The kinetic, quartic, Yukawa, and mass coefficients each scale correctly:
\[
\frac1{K\gamma^2}=\frac{\gamma}{n},\qquad
K\gamma^4=\gamma n,\qquad
F(\gamma Z)=\gamma F(Z),\qquad
Km^2\gamma^2=\gamma n(m/\gamma)^2.
\]
The same dilation is used on both internal blocks; their ambient coefficient is inherited from the parent and is not replaced by their individual ranks.

For the fixed-domain variant, the unit-ambient internal domains are exactly \(\gamma^{-1}\mathcal D_i\). Dilation maps their compact cores and Friedrichs forms onto those of the original physical domains \(\mathcal D_i\). Undoing it therefore restores each chosen internal Dirichlet domain, as well as the physical inverse temperature; no enlargement to an amplitude ball occurs.

The physical hypotheses must become
\[
r\ge256\gamma,\qquad
a_Y<\frac{\gamma^{3/2}}{\sqrt r},\qquad
\delta r^3\ge2^{24}\gamma^3,\qquad
c_\gamma=1-\frac{36\gamma^3}{r^3}.
\]
Indeed, \(r_Z=r/\gamma\) and \(a_{Y,Z}=a_Y/\gamma\). These are exactly the original gap, cone, and tuning conditions in the \(Z\) variables.

Apply the unit-ambient estimate at inverse temperature \(\beta\gamma\) and mass \(m/\gamma\). Its scalar exponent becomes \(222000\beta\gamma^3(n^2-1)/(\delta r^2)\), its fast argument remains \(\beta r/32\), and its center argument is \(\beta m\sqrt{c_\gamma}/2\). Undoing the same dilation on each internal block gives physical inverse temperature \(u=\beta(1-3\delta)\), with no extra factor of \(\gamma\). The normalized ambient-\(K\) bound is therefore
\[
\frac{Z_{\Omega,R}^{(K)}(\beta)}{\dim R}
\le
\exp\!\left(\frac{222000\beta\gamma^3(n^2-1)}{\delta r^2}\right)
\frac{256\,\coth(\beta r/32)^{16n_1n_2}}
{[2\sinh(\beta m\sqrt{c_\gamma}/2)]^9}
B_1(u)B_2(u).
\]

## Equation audit

| Source equation | Result | Independent check |
| --- | --- | --- |
| (1) | Pass | The rank, cross multiplicity, and residual group agree with the established two-block convention. |
| (2) | Pass | The constant cap and narrow physical cone imply all inherited local hypotheses. |
| (3) | Pass | The tuning condition gives \(c>0\), \(p_\delta\ge1/2\), and \(r>256\). |
| (4) | Pass | This is the ambient external multiplicity trace, with no physical isotypic dimension inserted. |
| (5) | Pass | The two tunable complete-square comparisons yield the stated actual form bound. |
| (6) | Pass | The orbital Schur complement is \((1+BB^*)^{-1}\) for arbitrary orbital covectors. |
| (7) | Pass | Only the small \(\eta\)-weighted Yukawa remainder is signed; its cost is less than \(45d/r^2\). |
| (8) | Pass | Frozen, geometric, and coherent-repair allowances total \(539d/r^2\). |
| (9) | Pass | The physical endpoint cap and \(M/r_0\le1/64\) give the uniform row square below \(2/r^3\). |
| (10) | Pass | The frequency ratio and real fast dimension give the displayed bounds \(1/\rho^3\) and \(4d/\rho^2\). |
| (11) | Pass | Combining the row and remaining terms gives the new \(3N_{\rm b}/r^3+4d/r^2\) connection estimate. |
| (12) | Pass | The inherited two-sided curvature estimate is unchanged by the external factor; \(36\sqrt2<51\). |
| (13) | Pass | The sharp elementary coefficient is \((1-\delta)/\delta\), and the further relaxation is in the correct direction. |
| (14) | Pass | Comparing all complete supercharges and adding mass gives the stated coherent inequality. |
| (15) | Pass | Multiplication by \(c\le1\) gives \(a_\delta,b_\delta\) and scalar allowance \(827+4/\delta\). |
| (16) | Pass | The separation condition and \(\delta\le1/6\) leave more than \(3/8\) of \(N_{\rm b}\). |
| (17) | Pass | The new squeeze row uses \(a_Y<r^{-1/2}\), with numerator \(1036943/2=518400+143/2\). |
| (18) | Pass | The combined error has numerator \(1036943\) and scalar coefficient \(220572\). |
| (19) | Pass | The relaxed square bound gives \(a_\delta/\delta\), then \(a_\delta\le1\) permits the stated further weakening. |
| (20) | Pass | The exact bosonic and fermionic gaps survive the complete dressings. |
| (21) | Pass | A rational lower bound exceeds \(21/128\), and hence exceeds the claimed \(1/16\). |
| (22) | Pass | The tuning condition gives \(\eta\le\delta\); full-space internal positivity permits reduction to \(1-3\delta\). |
| (23) | Pass | All scalar losses sum to less than \(222000d/(\delta r^2)\). |
| (24) | Pass | The canonical multiplicity decomposition also holds on the chosen fixed product \(\mathcal D_1\times\mathcal D_2\); every fast degree remains. |
| (25) | Pass | This is the exact residual invariant sum on that product comparison space, at \(u=\beta(1-3\delta)\). |
| (26) | Pass | The projected diagonal-kernel proof and Hermite closure retain \(\mathcal D_i\), center frequency \(m\sqrt c\), fermion factor \(256\), and the scalar exponent. |
| (27) | Pass | The common normalized internal envelope is an explicit hypothesis on the retained \(\mathcal D_i\) at the correct inverse temperature. |
| (28) | Pass | Irreducible dimension decomposition proves the inequality, including a reducible external representation after substitution. |
| (29) | Pass | Summing the fast degrees produces exactly one external dimension factor and \(\coth(\beta r/32)^{16n_1n_2}\), with the chosen internal envelopes. |
| (30) | Pass | Each Hamiltonian coefficient obeys the unitary ambient dilation, which maps \(\gamma^{-1}\mathcal D_i\) back to \(\mathcal D_i\). |
| (31) | Pass | These are exactly the unit-ambient cone, gap, and tuning conditions after \(X=\gamma Z\). |
| (32) | Pass | Both form and exact heat bounds have scalar factor \(\gamma^3\); physical internal inverse temperature remains \(\beta(1-3\delta)\) on the same \(\mathcal D_i\). |
| (33) | Pass | The normalized envelope follows with inherited common ambient coefficient \(K\) and unchanged physical internal Dirichlet domains. |

The two source and review files passed checks for control bytes, trailing whitespace, balanced math delimiters, equation tags, local links, and anchors. Eight exact integer and rational checks independently passed the connection coefficients, dressing coefficients, fast margin, and scalar allowance. The final source required no mathematical correction during this review.

## Scope

The improvement is local: the internal inverse temperature approaches the full parent inverse temperature as \(\delta\downarrow0\), subject to the explicit separation condition and scalar cost. The full external representation, every internal charge, and every fast fermion state remain. No external-generator norm is estimated.

The selected branch, injectivity, amplitude cap, narrow physical cone, positive mass, and common internal envelope remain hypotheses. A collision cover, control of its complement, accumulated localization losses, and a mass-uniform global multiplicity envelope are not proved here. The local bound does not establish the ordered thermal limits or the requested \(14/5\) coefficient.
