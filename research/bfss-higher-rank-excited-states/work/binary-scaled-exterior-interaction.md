# Binary scaled exterior interaction

Date: 2026-10-20. Batch: 065. Status: a new semiclassical bound for the complete physical exterior Schur interaction in the original ordinary sector. Its norm gains \(5/2\) radial weights with coefficient \(O(h^2)\), on an exterior beginning at one sufficiently large fixed scaled radius. The estimate includes the inner Dirichlet boundary, the high child complement, and the nonlocal complementary inverse. The deduction awaits independent review. The unit [ENTRY](../ENTRY.md) was reread in full; no earlier coefficient certificate was rerun.

The result concerns the physical Dirichlet exterior problem. It does not supply a full-space clock graph estimate, a uniform physical outgoing-sign propagation theorem, or a bound for the core matching inverse.

## Result

Fix the physical ordinary type \(\Lambda_{\mathrm{phys}}=(6,6,6,0)\), its original physical conjugation sign, a compact scaled energy interval \(I\), and a fixed positive scaled buffer \(\delta\). More generally the argument applies to a fixed finite ordinary reducing sum whose third coordinate exceeds four. Restore the complete ordinary projection before using the child-sector assertion below; individual constant-boost summands need not be type-pure.

Let \(A_h\) be the exact child Hamiltonian in the resulting reducing sum \(\Pi_{>2}\), and choose one complete child window

$$
P_{\lambda,h}=\mathbf 1_{[0,\lambda]}(A_h),
\qquad
\lambda>\sup I+4\delta .
\tag{1}
$$

The scaled ceiling \(\lambda\) is fixed. All its child eigenspaces and the relative angular degrees allowed by the fixed parent ordinary type are retained. Define \(K_h=A_h+p_y^2/2\) on this window, with the actual radial Dirichlet condition at the inner exterior boundary.

Use the actual energy-independent physical projection and normalized embedding \(\mathcal I_h\) of [global exterior Feshbach reduction](global-exterior-feshbach.md), with the scaled complete window (1). Write

$$
P_h=\mathcal I_h\mathcal I_h^*,
\qquad Q_h=1-P_h,
\qquad
R_{Q,h}(z)=(L_{Q,h}-z)^{-1}.
\tag{2}
$$

Here \(L_{Q,h}\) is the closed physical complementary form compression, including both omitted child states and all fast and off-tube components. It has a fixed scaled gap above a complex neighborhood \(\mathcal U\) of \(I\). The width of \(\mathcal U\) depends on the reserved \(\delta\), and is independent of \(h\).

The natural semiclassical retained graph includes \(A_h^{1/2}\), \(h\partial_r\), and the complete angular kinetic form. Put

$$
X_{h,q}
=\{f:r^qf\text{ belongs to that graph and has zero Dirichlet trace}\},
\qquad
Y_{h,q}=(X_{h,-q})^* .
\tag{3}
$$

On the complete window (1), these norms are uniformly equivalent to the radial semiclassical \(H^1_h/H^{-1}_h\) norms with the bounded child and angular terms included. In particular \(h\ell_{\max}=O(1)\); no factor counting angular or child multiplicities occurs.

For each fixed finite weight range, the exterior may be chosen with

$$
R_0\ge C_{I,\lambda,\delta,q},
\tag{4}
$$

where \(R_0\) is independent of \(h\), so that its exact retained Schur form is

$$
\mathfrak f_{h,z}=K_h-z+V_{h,z},
\qquad
\boxed{
\sup_{z\in\mathcal U}
\|V_{h,z}\|_{X_{h,q}\to Y_{h,q+5/2}}
\le C_qh^2 .
}
\tag{5}
$$

The same physical projection is used throughout \(\mathcal U\). The interaction is holomorphic there in the displayed weighted operator topology. After reserving a slightly smaller neighborhood, Cauchy's estimate gives

$$
\boxed{
\|\partial_z^j V_{h,z}\|_{X_{h,q}\to Y_{h,q+5/2}}
\le C_{q,j,\delta}h^2
}
\tag{6}
$$

for each fixed finite \(j\). This is an energy derivative of the actual nonlocal interaction.

## Scaled child graph

The [uniform child moment](binary-uniform-child-moment.md) calculation is the essential improvement over importing an unspecified polynomial growing-window constant. Under the exact dilation,

$$
A_h=h^{2/3}\mathcal D_h A\mathcal D_h^*,
\qquad
B_h=h^{2/3}B_{\mathrm{old}},
\qquad
p_{B,h}=h^{1/3}p_{B,\mathrm{old}} .
\tag{7}
$$

The original child ceiling corresponding to (1) is \(O(h^{-2/3})\). The coordinate and sharp first-derivative estimates in [growing child window word bound](growing-child-window-word-bound.md), equations (2), (7), and (8), therefore imply

$$
\|\langle B_h\rangle^aP_{\lambda,h}\|
+\|\langle B_h\rangle^a p_{B,h}P_{\lambda,h}\|
+\|\langle B_h\rangle^a h^{-1}\mathfrak c(B_h)P_{\lambda,h}\|
\le C_a
\tag{8}
$$

for every fixed \(a\ge0\). Here \(\mathfrak c(B)^*\mathfrak c(B)=\sum_{i<j}|[B_i,B_j]|^2\). These are complete-window operator norms. Their constants are independent of its rank and of the propagation time.

The same dilation of the child angular estimate gives \(h\ell_{\max}\le C\). These facts control the charge graph of every cut child column, its radial parameter derivatives, and its Gram normalization. No higher child derivative estimate, commutator \([p_B,A_h]\), or inverse child-level spacing is used in the argument below.

There is also a uniform exponential estimate. The operator-norm Agmon argument in [uniform child moment](binary-uniform-child-moment.md), equations (11)–(16), uses scaled internal coercivity and the exact IMS identity on the entire projection range. For a smooth radial \(\phi\) which vanishes on a fixed ball and satisfies \(\phi(B)\asymp |B|^{3/2}\) outside a larger ball, with a sufficiently small fixed coefficient, it gives

$$
\|e^{\phi/h}P_{\lambda,h}\|
+\|e^{\phi/h}p_{B,h}P_{\lambda,h}\|
+\|e^{\phi/h}h^{-1}\mathfrak c(B_h)P_{\lambda,h}\|
\le C.
\tag{8a}
$$

The estimate is first uniform for bounded weight truncations and then follows by monotone limiting. It takes the supremum over the spectral projection range before removing the truncation; there is no eigenbasis or rank sum. The weighted kinetic estimate follows by retaining the kinetic part of coercivity in the same IMS calculation.

For a smooth child cutoff \(\theta(B/R)\), equal to one in a smaller tube, (8a) therefore gives, once \(R\) is larger than a fixed constant,

$$
\|(1-\theta(B/R))P_{\lambda,h}\|_{\text{required charge graph}}
\le C\exp(-cR^{3/2}/h).
\tag{9}
$$

The same estimate, with harmless finite polynomial factors absorbed by decreasing \(c\), holds for each prescribed finite family of external parameter derivatives. Differentiating a child cutoff requires coordinate moments and the one-momentum graph, not additional child derivatives.

Consequently the cut-column Gram operator is uniformly invertible for a fixed sufficiently large scaled radius, and its normalized columns differ from the uncut spectral columns by the exponential bound (9) in the charge graphs used here. Its inverse square root is handled by bounded functional calculus. These cutoff and Gram errors will be absorbed explicitly, rather than called \(O(h^\infty)\).

## Local charge cancellation

Work first on a larger actual annular product tube at scaled radius \(R\), with a retained input supported in a smaller tube. Use the actual normalized physical charge \(q_h\), whose squared norm is the physical Hamiltonian form. In the fast splitting supplied by the covariant embedding \(I\), write

$$
q_h=
\begin{pmatrix}
\mathsf A&U\\ B&C
\end{pmatrix},
\qquad
S^2=K_h,
\qquad
\Delta=\mathsf A-S,
\qquad
m=\|Sf\|,
\quad n=\|f\|.
\tag{10}
$$

No individual charge output is assigned a fixed ordinary type. The Hamiltonian Schur form can be restricted to the physical ordinary sector after the charge calculation.

The scaled charge bounds are the dilation of [threshold local Schur comparison](threshold-local-schur-comparison.md), equation (7), or directly the contracted estimates in [binary Hamiltonian intertwining](binary-hamiltonian-intertwining.md), equations (7)–(9), using (8):

$$
\begin{aligned}
\|\Delta f\|
&\le Ch^2(R^{-3}m+R^{-5/2}n),\\
\|Bf\|
&\le Ch(R^{-3/2}m+R^{-1}n),\\
G&=(C^*C)^{-1},
&\|G\|&\le C/R,
&\|UG^{1/2}\|&\le ChR^{-3/2}.
\end{aligned}
\tag{11}
$$

The actual minimal charge domain and its possible boundary cokernel remain. The Hamiltonian complementary form is \(L_0=U^*U+C^*C\). Thus

$$
\begin{aligned}
Z_z&=(UG^{1/2})^*(UG^{1/2})-zG,\\
\|Z_z\|&\le C(h^2R^{-3}+|z|/R),\\
(L_0-z)^{-1}
&=G^{1/2}(1+Z_z)^{-1}G^{1/2}.
\end{aligned}
\tag{12}
$$

For \(R\ge C(1+\sup_{\mathcal U}|z|)\), the last inverse has a uniform bound. Let \(\mathcal K_C=CG^{1/2}\), the isometry onto the closed range of \(C\), and denote the orthogonal complement of that range by \(\Pi_{\mathrm{bd}}\). Then

$$
C(L_0-z)^{-1}C^*
=\mathcal K_C(1+Z_z)^{-1}\mathcal K_C^*
=1-\Pi_{\mathrm{bd}}+O(h^2R^{-3}+|z|/R).
\tag{13}
$$

For an interior input, the nested-collar proof of equation (17) in the local Schur note gives

$$
\|\Pi_{\mathrm{bd}}Bf\|
\le C_N(hR^{-3/2})^N\|Bf\|.
\tag{14}
$$

The factor is the charge commutator \(h/R\) divided by the complementary charge gap of size \(R^{1/2}\). This explains its scaling without assuming surjectivity of the minimal charge.

For real \(E\in I\), put \(T=(U(L_0-E)^{-1/2})^*\) and \(V=(C(L_0-E)^{-1/2})^*\). The exact completion of the square, equation (25) of the local Schur note, is

$$
\mathfrak f^{\mathrm{fast}}_{h,E}[f]
=\|\mathsf Af\|^2-E n^2+\|Bf\|^2
-\|T\mathsf Af+VBf\|^2.
\tag{15}
$$

Here \(\|T\|\le ChR^{-3/2}\) and \(\|V\|\le C\). The direct retained term, the \(T\mathsf Af\) square, and its mixed pairing with \(VBf\) are bounded by

$$
Ch^2(R^{-3}m^2+R^{-5/2}mn)
+\text{terms bounded by }Ch^2R^{-3}n^2.
\tag{16}
$$

Equation (13) bounds the remaining cancellation error by

$$
C(h^2R^{-3}+E/R)\|Bf\|^2
+\|\Pi_{\mathrm{bd}}Bf\|^2.
\tag{17}
$$

The potentially largest part of (17) is \(Ch^2E(R^{-4}m^2+R^{-3}n^2)\). Since the scaled energy ceiling is fixed, (14)–(17) prove

$$
\boxed{
\left|\mathfrak f^{\mathrm{fast}}_{h,E}[f]
-q_{K_h}[f]+E\|f\|^2\right|
\le Ch^2\bigl(R^{-3}m^2+R^{-5/2}mn+R^{-3}n^2\bigr).
}
\tag{18}
$$

In particular the local perturbation has \(h^2R^{-5/2}\) form size. The \(h^2\) factor comes from the complete charge cancellation; it is not obtained by estimating the two mixed Hamiltonian terms separately.

The same estimate holds for \(z\in\mathcal U\). Indeed the complex Schur expression uses the resolvent in (12), and its \(BB\) part is controlled by (13). The other three terms use \(UG^{1/2}\) and \(\mathcal K_C\) on the two sides of \((1+Z_z)^{-1}\). This is a holomorphic algebraic identity and does not require choosing a square root of a non-self-adjoint resolvent.

## Inner boundary

The first annulus meets the actual physical radial Dirichlet boundary. The macroscopic interior estimate (14) cannot be applied there. Use the first-block argument (B1)–(B2) of [global exterior Feshbach reduction](global-exterior-feshbach.md), with the scaled collar width

$$
d_h=hR^{-1/4}.
\tag{19}
$$

Split only the retained low input into a near part and an away part, with the near part supported where \(0<r-R<2d_h\). The zero trace gives

$$
\|f_{\mathrm n}\|
\le C\frac{d_h}{h}\|h\partial_r f\|_{\{r-R<2d_h\}}
\le CR^{-1/4}\|f\|_{X_{h,0}}.
\tag{20}
$$

The cutoff derivative is of size \(h/d_h=R^{1/4}\). Its product with the first bound in (20) is bounded by the original semiclassical radial derivative. Hence both split inputs have \(X_{h,0}\) norm at most \(C\|f\|_{X_{h,0}}\). The raw bound (11) now yields

$$
\|Bf_{\mathrm n}\|
\le ChR^{-5/4}\|f\|_{X_{h,0}}.
\tag{21}
$$

For the away part, each nested fast-complement collar step costs

$$
\frac{h}{d_h\sqrt R}=R^{-1/4}.
\tag{22}
$$

The corresponding quadratic cutoff cost is \(h^2/d_h^2=R^{1/2}\); relative to the fast gap \(cR\), it is \(O(R^{-1/2})\) and is absorbed for large \(R\). Thus no inverse power of \(h\) is lost in the charge-domain or collar estimate. Taking a fixed sufficiently large number of steps gives

$$
\boxed{
\|\Pi_{\mathrm{bd}}Bf\|
\le ChR^{-5/4}\|f\|_{X_{h,0}}.
}
\tag{23}
$$

Its square is \(Ch^2R^{-5/2}\|f\|_{X_{h,0}}^2\), exactly the required order.

The thin cutoff is not applied to an arbitrary high-child test. Accordingly its large unscaled normal derivative is never charged against the fixed high-child gap. The second minimization below uses that high test in its original form domain. Pairing (23) with its raw \(B\)-bound gives a mixed boundary term \(O(h^2R^{-9/4})\); squaring this term in the fixed-gap high-child minimization gives \(O(h^4R^{-9/2})\).

## Complete child complement

On the larger annular tube the range of the cut finite-window projection is contained in the fast retained range. Perform the actual Feshbach minimization in the same order as the first step following equation (23) of the global exterior note: first the fast complement, then the slow complement of the cut child window.

The uncut child spectral projection commutes with \(A_h\). The cutoff/Gram difference and its charge graph satisfy (9). The complementary child form therefore keeps a fixed margin above \(\mathcal U\), after the harmless enlargement of the radius. The unperturbed low/high-child mixed term has that same exponential bound. Its remaining interior mixed term is \(O(h^2R^{-5/2})\), by polarization of the local charge calculation with the interior low input retained. Eliminating the high-child block adds \(O(h^4R^{-5})\), together with the cutoff errors. At the first radial block, (23) gives instead the still smaller-than-required \(O(h^4R^{-9/2})\) correction.

For any prescribed finite \(M,N\), and all \(R\ge R_0\) with \(R_0\) sufficiently large and fixed, the exponential bound obeys

$$
\exp(-cR^{3/2}/h)\le C_{M,N}h^M R^{-N}.
\tag{24}
$$

In particular,

$$
\exp(-cR^{3/2}/h)\le C h^2R^{-5/2}.
\tag{25}
$$

This absorbs every required cutoff and Gram error at the fixed radius (4). Their constants have no child-window \(h\)-loss by (8a). Any specified finite polynomial graph factor is covered by (24). The near-boundary graph estimates above already account for the thin collar; they introduce no additional \(h^{-1}\) factor into (25).

The resulting annular Schur form for the actual cut complete window consequently satisfies

$$
|\mathfrak f^{\mathrm{ann}}_{h,z}[f]
-\langle f,(K_h-z)f\rangle|
\le Ch^2R^{-5/2}\|f\|_{X_{h,0}}^2
\tag{26}
$$

on every annulus, including the first physical Dirichlet block.

## One global nonlocal interaction

The preceding annular minimizers are not identified with one another. Use the actual global complementary inverse (2), exactly as in equations (18)–(19) and (25)–(26) of [global exterior Feshbach reduction](global-exterior-feshbach.md).

The scaled weighted form identity contains

$$
\operatorname{Re}\mathfrak a_{h,z,\varphi}[u]
=\mathfrak a_{h,\operatorname{Re}z}[u]
-\frac{h^2}{2}\|\nabla\varphi\,u\|^2 .
\tag{27}
$$

The scaled complementary gap is fixed. Thus its inverse has uniform fixed polynomial-weight bounds, and separated radial or transverse pieces obey

$$
\|\mathbf1_{I_2}R_{Q,h}(z)\mathbf1_{I_1}\|_{\mathcal D_h^*\to\mathcal D_h}
\le C\exp\!\left(-c\,\frac{\operatorname{dist}(I_1,I_2)}h\right).
\tag{28}
$$

Compatible smooth cutoffs are understood. The distance weights used for transverse comparison are constant on the support of the physical projection kernel, so they commute with that projection. The graph \(\mathcal D_h\) is the actual complementary physical charge graph; no separate global kinetic coercivity is substituted for it.

The global-versus-annular geometric resolvent identity has its commutator source in a collar separated from the retained input by distance comparable with \(R\). Its charge commutator contains \(h/R\). Equation (28) therefore makes its form contribution smaller than \(h^2R^{-M}\) for every required fixed \(M\), uniformly for \(R\ge R_0\) in (4). This is a comparison of the actual domain problems and retains the whole nonlocal complementary tail.

For overlapping radial pieces, polarize (26). For separated pieces, the direct differential retained form vanishes and the complementary resolvent term has (28). The weighted dyadic Schur summation of the global note then gives

$$
|V_{h,z}(g,f)|
\le C_qh^2
\|r^qf\|_{X_{h,0}}
\|r^{-q-5/2}g\|_{X_{h,0}},
\tag{29}
$$

which proves (5). There is no sum over individual child eigenvectors or angular magnetic states.

The construction is uniform on the fixed complex neighborhood \(\mathcal U\): (12), the buffered high-child inverse, and (27) all have the same uniform margins there. The cutoff projection is independent of \(z\). Consequently (29) is a locally bounded holomorphic family between the indicated weighted spaces, proving (6). On the real axis the exact derivative identity is also retained:

$$
\partial_E\mathfrak f_{h,E}[f]
=-\|\mathcal I_hf-R_{Q,h}(E)b_hf\|^2,
\qquad
\partial_E V_{h,E}
=-b_h^*R_{Q,h}(E)^2b_h .
\tag{30}
$$

Here \(b_hf\) is the actual mixed Hamiltonian form source. Formula (30) includes the norm of the eliminated component.

Finite external parameter derivatives on interior annular blocks are treated by differentiating the contracted charge coefficients and the coercive inverse, using the common-form calculus of [binary capture time moment](binary-capture-time-moment.md), equations (5) and (10)–(11). Each prescribed derivative keeps the \(h^2\) factor, and an external center derivative gains the usual \(R^{-1}\). Child cutoff derivatives are covered by (9) and (24), and separated-block sums are controlled by (28). This assertion is for properly localized interior families. It does not assert that an unrestricted normal momentum commutator preserves the inner Dirichlet domain, or that differentiating the thin first-block cutoff has only macroscopic \(R^{-1}\) cost.

## Physical exterior inverse and source

The original \(5/2\) gain already suffices for the exterior inverse; no four-weight normal form or high ordinary derivative graph is needed for this step. In the semiclassical natural graph, the all-angular free Dirichlet estimate has

$$
\|G_{0,h}^{\pm}(z)\|_{Y_{h,s}\to X_{h,-s}}
\le C_s h^{-2}R_0^{2-2s},
\qquad 1<s<5/4 .
\tag{31}
$$

Indeed the exact radial kernel bound \(2r_<\) in [uniform free radial derivative](uniform-free-radial-derivative.md), equations (16)–(24), becomes \(2h^{-2}r_<\). The coercive massive-inverse form lift uses \(h\partial_r\), the nonnegative child term, and the nonnegative \(h^2\)-weighted angular term. Its constants are bounded at the fixed scaled energy ceiling. This proves (31) uniformly in every retained threshold and angular degree, including closed and threshold channels.

Equations (5) and (31) give

$$
\|G_{0,h}^{\pm}(z)V_{h,z}\|_{X_{h,-s}\to X_{h,-s}}
\le C_sR_0^{-1/2}.
\tag{32}
$$

Choose the fixed radius in (4) sufficiently large. The inverse

$$
G_{h,z}^{\pm}
=(1+G_{0,h}^{\pm}(z)V_{h,z})^{-1}G_{0,h}^{\pm}(z)
\tag{33}
$$

then exists with the same bound as (31), up to a fixed factor. The \(h^{-2}\) free bound and the \(h^2\) interaction cancel in its smallness condition. Smooth energy elimination, if used for other purposes, is not needed to justify (33).

For an actual compact physical source \(q\), or a weighted physical form-dual source in the stated spaces, define

$$
\begin{aligned}
\mathcal T_{h,z}
&=\mathcal I_h-R_{Q,h}(z)b_h,\\
S_{h,z}(q)
&=\mathcal I_h^*q-b_h^*R_{Q,h}(z)Q_hq .
\end{aligned}
\tag{34}
$$

The full physical exterior inverse is exactly

$$
\boxed{
\mathscr R_{e,h}^{\pm}(z)q
=R_{Q,h}(z)Q_hq
+\mathcal T_{h,z}G_{h,z}^{\pm}S_{h,z}(q).
}
\tag{35}
$$

The independently forced complementary component and the noncompact tail of \(S_{h,z}(q)\) are part of (35). They are controlled by the actual weighted complementary inverse, not deleted or replaced by a compact free source. The source derivative includes \(R_{Q,h}'(z)=R_{Q,h}(z)^2\), and an input derivative when \(q\) depends on \(z\). The same applies to the reconstruction derivative.

## Scope

Equations (5)–(6) and (31)–(35) establish a quantitative physical exterior problem on the complete allowed child window, starting at a fixed scaled radius. They remove the large unscaled growing-window losses from this particular interaction and inverse calculation. The fixed onset uses the complete-window Agmon estimate (8a); polynomial child moments alone would only yield the simpler \(R_0\ge C h^{-\varepsilon}\) version.

The first-block boundary treatment, the actual high-child minimization, and the global complementary comparison are essential to that conclusion. The local moving-generator gap alone would not prove it.

The estimate does not show that the full field in (35) remains on a positive normal root. A strict incoming/outgoing separation of a free source or of individual Schur factors cannot be imposed on \(G_{h,z}^{\pm}S_{h,z}(q)\) without an additional propagation argument. In particular no \(O(h^\infty)\) remainder is propagated for unbounded physical time and then discarded.

Likewise (35) solves a Dirichlet exterior problem. Gluing it to the physical core retains the actual core matching response. Neither (6) nor the exterior Neumann bound controls that response, proves a strong graph bound for \(T_KW^*\) on the completed Cook defect, or supplies the prescribed-energy radiation conclusion.
