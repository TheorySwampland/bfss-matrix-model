# Radial charge transfer

On a prescribed injective rank-one two-block normal tube with a fixed strong base-inertia gap, a radial expansion followed by a covariant word frame transfers every charged input of adjoint degree \(O(n)\) into the original same-rank full-singlet space with a trivial auxiliary label. Its complete original-Hamiltonian form cost is \(O(n^{7/4}\sqrt{\log n})=o(n^2)\). A countable shell construction removes the matrix-norm cap without losing that rate. It gives a same-temperature local charged-multiplicity heat comparison with the original unrestricted singlet partition function.

The transfer changes the bosonic coordinates. It therefore goes beyond the multiplication-preserving pointwise maps obstructed by [the charged inertia test](charged-inertia-form28.md). It uses the true orthogonal normal bundle, including its moving metric and both Jacobian drifts. A radial shift in the single-matrix spectral slice does not have the same kinetic property.

The complete [entry](../ENTRY.md) and [problem](../input/problem.md) were reread. Root proposed the radial expansion and the correction to true normal geometry. Lacia and the rank-pressure branch developed the exact form comparison, original interaction estimate, cap removal, and heat argument. The existing projected-color reviewer derived and checked the degree-dependent word-frame extension; the rank-pressure branch's existing collaborator checked the scalar normal geometry. The proof uses the reviewed [two-block geometry](../work/block-normal-geometry.md), [exact covariant metric](../work/two-block-covariant-kinetic.md), [trace-gradient contraction](../work/spectator-horizontal-jacobian.md), and [gap-independent word frame](gap-independent-word-frame27.md). These are shared development checks. Root read the entire completed source and independently checked the geometry, full-carrier estimate, cap removal, and heat comparison. The same existing focused reviewer completed the sole [full-file review](radial-charge-transfer-review29.md), covering every paragraph, all 28 displays, and the domain and scope statements. No mathematical correction was required; no blind discovery is claimed.

## Domain

Let \(n\ge3\), \(q=n-1\), \(d=n^2-1\), and retain the complete fermion fiber \(\mathscr F_n\). Choose a smooth invariant embedded branch \(\mathcal B_n\) of block-diagonal tuples with a labeled rank-one projector \(P\) and complement \(Q=I-P\). All block-diagonal traceless variations belong to its tangent space. Put

\[
t=\sqrt{\frac nq}\left(P-\frac1nI\right),\qquad
\mathcal I_B=\sum_{I=1}^9\operatorname{ad}_{B_I}^2,\qquad
\mathcal I_B|_{t^\perp}\ge gI,\qquad
\Gamma_B=L_B^*L_B|_{\mathfrak m}\ge gI.
\tag{1}
\]

Here \(g>0\) is fixed, \(L_BK=(i[K,B_I])_I\), and \(\mathfrak m\) is the real cross-block Hermitian color space, of dimension \(2q\). The first gap includes the child adjoint directions; it is stronger than an intertwiner gap alone. The only traceless infinitesimal stabilizer is \(\mathbb Rt\). No upper bound on the matrices \(B_I\) is imposed.

Fix \(0<r_0\le\sqrt g/256\). Assume the normal parametrization below is smooth, invariant, and injective on the entire indicated larger domain:

\[
\begin{gathered}
\Phi(B,Y)=B+Y,\qquad
Y\in N_B\mathcal B_n
 =\left\{Y\text{ cross-block}:\sum_I[B_I,Y_I]=0\right\},\\
\Omega_+=\{\Phi(B,Y):B\in\mathcal B_n,\ |Y|<2r_0\},\qquad
\Omega_-=\{\Phi(B,Y):B\in\mathcal B_n,\ |Y|<r_0\},\\
D:=\dim_{\mathbb R}N_B\mathcal B_n=16q,\qquad
a=a_n=n^{-1/4}<\min(1,r_0).
\end{gathered}
\tag{2}
\]

Only sufficiently large ranks are needed. Injectivity is an explicit domain hypothesis, as in the [two-block local heat theorem](two-block-adjoint-heat24.md); a global tube or cover is not inferred from the gap. The source is the ordinary Dirichlet restriction on \(\Omega_-\). The transport has image in the annulus \(a<|Y|<r_0+a\), strictly inside \(\Omega_+\). A global invariant branch can be used if it satisfies these hypotheses; all constants below are uniform in the choice of branch. An empty source is harmless.

Let \(E\) be an irreducible representation admitting a fixed isometric intertwiner \(E\hookrightarrow\mathrm{ad}^{\otimes s}\), where \(1\le s\le B_*n\) and \(B_*>0\) is fixed. Define

\[
\begin{gathered}
\mathscr H_E^-=
 [L^2(\Omega_-)\otimes\mathscr F_n\otimes E]^{SU(n)},\qquad
Z_E^-(\beta)=\operatorname{Tr}_{\mathscr H_E^-}e^{-\beta H_{E,m}^-},\\
\mathscr H_s=[L^2(\mathbb R^{9d})\otimes\mathscr F_n]^{SU(n)},\qquad
Z_s(\beta)=\operatorname{Tr}_{\mathscr H_s}e^{-\beta H_{n,m}},\qquad
L_n=\log(100n).
\end{gathered}
\tag{3}
\]

The first trace is the charged multiplicity trace selected by this invariant tensor product. It is not divided by \(\dim E\), and it has no additional carrier multiplicity factor. The Hamiltonian is the original one, acting componentwise on the external carrier. The finite-rank confinement and lower form bounds apply before restriction to singlets or to a fixed external representation.

## Normal Jacobian

Use the real cross-generator convention consistently, replacing Hermitian generators by their anti-Hermitian multiples when writing commutators. Let \(O_ZK=([K,Z_I])_I\). The signs of this replacement do not affect the following positive operators. In normalized tangent coordinates, the two-block shape is purely mixed:

\[
S_Y=
\begin{pmatrix}0&-W_Y\\-W_Y^*&0\end{pmatrix},
\qquad
W_Y=O_Y\Gamma^{-1/2},\qquad
\|S_Y\|\le\frac{2|Y|}{\sqrt g},\qquad
\operatorname{Tr}S_Z^2\le\frac{4n}{g}|Z|^2.
\tag{4}
\]

The first tangent factor is the complete block-diagonal space, and the second is the normalized cross orbit. The formulas follow from the second fundamental form in the geometry source: each diagonal block of that form vanishes, and \(\|O_YK\|\le2|Y|\|K\|\). The last bound is the full color Casimir contraction, valid for any cross normal vector \(Z\). In particular \(\operatorname{Tr}S_Y=0\).

Write \(A_Y=I-S_Y\), \(J=\det A_Y>0\), and \(\ell=\log J\). The exact volume is \(J\,d\operatorname{vol}_{\mathcal B_n}\,dY\). On \(|Y|<2r_0\), the flattened vertical Jacobian potential has a two-sided bound:

\[
\begin{gathered}
V_J=\frac{\Delta_Y\ell}{4n}
       +\frac{|\nabla_Y\ell|^2}{8n},\qquad
|V_J|\le C_g n,\\
\Delta_Y\ell=-\sum_{\nu=1}^{D}
 \operatorname{Tr}(A_Y^{-1}S_\nu A_Y^{-1}S_\nu),\qquad
|\nabla_Y\ell|^2
 \le\frac{16n^2|Y|^2}{g^2(1-\|S_Y\|)^2}.
\end{gathered}
\tag{5}
\]

Indeed, summing (4) over an orthonormal normal basis gives
\(\sum_\nu\operatorname{Tr}S_\nu^2\le4nD/g=O_g(n^2)\), which bounds the absolute Laplacian. Minimality gives
\(\operatorname{Tr}(A_Y^{-1}S_Z)=\operatorname{Tr}((A_Y^{-1}-I)S_Z)\). The operator norm of \(Z\mapsto S_Z\) into Hilbert–Schmidt matrices is at most \(2\sqrt{n/g}\). Cauchy–Schwarz and (4) therefore give the gradient bound in (5). Including the physical factor \(1/n\) yields the stated \(O_g(n)\), in both directions.

A cap-free bound for the complete horizontal drift is also needed. Since \(O_Y\) maps cross generators to block-diagonal tuples, the exact Schur determinant is

\[
\begin{gathered}
J=\frac{\det_{\mathbb R}P_Y}{\det_{\mathbb R}\Gamma},\qquad
P_Y=\Gamma-O_Y^*O_Y\ge\frac12\Gamma,\qquad
\mathcal R=\operatorname{Tr}_{\mathbb R}\Gamma^{-1}
 \le\frac{2q}{g},\\
\left\|X\mapsto
 2\operatorname{Tr}_{\mathbb R}(P_Y^{-1}O_X^*V)\right\|
 \le24v\sqrt{n\mathcal R}
 \quad\text{if }\|V\Gamma^{-1/2}\|\le v.
\end{gathered}
\tag{6}
\]

The last line is precisely the abstract trace-gradient contraction proved in the cited spectator source, now used on the cross-generator space. Its proof requires neither a fixed spectator nor a norm cap: for \(K_l=P_Y^{-1/2}e_l\), \(V_l=VP_Y^{-1/2}e_l\), one has \(\sum_l\|K_l\|^2\le2\mathcal R\) and \(\sum_l|V_l\rangle\langle V_l|\le2v^2I\). Matrix completeness and row–column Cauchy–Schwarz bound the representing commutator sum by \(12v\sqrt{n\mathcal R}\); the factor two in the functional gives (6). With \(P_Y\) replaced by \(\Gamma\) and \(V=O_B\), the sharper constant is twelve.

Hold the block splitting fixed and extend the determinant expression to arbitrary nearby block-diagonal \(B\) and cross \(Y\). Its free derivatives and actual normal-parallel derivative obey

\[
\begin{gathered}
\|d_B\ell\|\le36\sqrt{n\mathcal R},\qquad
\|d_Y\ell\|\le48\frac{|Y|}{\sqrt g}\sqrt{n\mathcal R},\\
H_\xi\ell=d_B\ell[H]+d_Y\ell[\widehat Y'],\qquad
\widehat Y'=O_B\Gamma^{-1}O_Y^*H,\qquad
\|\widehat Y'\|\le\frac{2|Y|}{\sqrt g}\|H\|,\\
|\nabla^h\ell|^2\le Cn\mathcal R\le C_g n^2.
\end{gathered}
\tag{7}
\]

To verify the first line, differentiate
\(\log\det(\Gamma-O_Y^*O_Y)-\log\det\Gamma\).
The \(B\) derivative uses \(V=O_B\) in (6), followed by the sharper twelve bound. The \(Y\) derivative uses \(V=-O_Y\), whose normalized norm is at most \(2|Y|/\sqrt g\). For \(\xi=H+O_BK\), normal parallel transport has ambient derivative \(-S_Y\xi\). Conjugating back to the moving block frame adds \(-[K,Y]\). These two orbit terms cancel exactly in a two-block branch; the remaining expression is the one in (7). Thus the orbital horizontal derivative of \(J\) is zero, while the block derivative is a bound on one complete functional, not a separate bound summed over the block dimension. This proves the last line without a base matrix cap.

## Radial isometry

In the fixed Cartesian fermion and external-carrier frame, let \(\mathcal H\) denote the metric-compatible normal horizontal derivative. After the exact unitary pullback \(u=J^{1/2}\psi\), the original kinetic form is

\[
T[\psi]=
 \frac1{2n}\int|\nabla_Yu|^2
 +\frac1{2n}\int
  \left|A_Y^{-1}
    \left(\mathcal Hu-\frac12\nabla^h\ell\,u\right)\right|^2
 +\int V_J|u|^2.
\tag{8}
\]

All integrals use \(d\operatorname{vol}_{\mathcal B_n}\,dY\). The base measure, including its orbit volume, is retained. No base-density factor is flattened or differentiated.

Put \(k=(D-1)/2\), write \(Y=r\omega\), and define on the flattened space

\[
(\mathcal U_a u)(B,r'\omega)=
 \begin{cases}
 ((r'-a)/r')^k\,u(B,(r'-a)\omega),&r'>a,\\
 0,&0\le r'\le a.
 \end{cases}
 \qquad
U_a=J^{-1/2}\mathcal U_a J^{1/2}.
\tag{9}
\]

The \(J^{-1/2}\) on the left is evaluated at the target normal vector. This is an exact isometry into the larger tube, preserves gauge equivariance, and retains every fermion and external-carrier component.

For a compact smooth test away from \(r=0\), put \(v=r^k u\). The complete fiber identity is

\[
\int|\nabla_Yu|^2\,dY
 =\int_0^\infty\!\int_{\mathbb S^{D-1}}
 \left(|\partial_rv|^2
 +\frac{|\nabla_{\mathbb S}v|^2+k(k-1)|v|^2}{r^2}\right)d\omega\,dr,
\qquad
\|\nabla_Y\mathcal U_a u\|_2^2\le\|\nabla_Yu\|_2^2.
\tag{10}
\]

The radial derivative is translated unchanged. Both angular and centrifugal terms decrease because \(D=16q>3\). The normal connection acts by orthogonal rotations of the fiber and hence commutes exactly with the radial translation and its half-density. Furthermore, since \(S_Y\) is linear in \(Y\),

\[
\mathcal H\mathcal U_a=\mathcal U_a\mathcal H,\qquad
\|A_{Y+a\omega}^{-1}A_Y-I\|\le C_g a.
\tag{11}
\]

The second identity follows from
\(A_{Y+a\omega}^{-1}A_Y=I+aA_{Y+a\omega}^{-1}S_\omega\).
It compares the two inverse tangent metrics directly; replacing each separately by a fixed ellipticity constant would lose this estimate.

Apply Young's inequality with \(0<\eta\le1\) to the difference between the two horizontal drifts in (8), and use (7), (10), and (11). The two-sided potential estimate (5) then gives

\[
T[U_a\psi]\le
 [1+C_g(a+\eta)]T[\psi]
 +C_g(1+\eta^{-1})n\,\|\psi\|^2.
\tag{12}
\]

More explicitly, the drift difference has squared norm at most \(C_g n^2\). Its physical Young cost is therefore \(C_g(1+\eta^{-1})n\). The horizontal square is bounded by \(T+C_g n\), because the vertical derivative is nonnegative and \(V_J\ge-C_g n\). This proves (12) for the complete original kinetic form, with no fiber freezing and no restriction to a chosen packet.

The compact core can first omit \(r=0\). Its normal codimension \(D>2\) makes that omission have zero \(H^1\) capacity: the cutoff derivative on a compact base has squared integral \(O(\varepsilon^{D-2})\). In the radial identity, the equivalent half-density trace at zero vanishes. Thus the translated function has zero Dirichlet trace at \(r'=a\). Equation (12) extends \(U_a\) to the full source Dirichlet kinetic form, with zero extension into \(\Omega_+\). Compact-base exhaustion handles an unbounded base; the estimates are uniform and gauge averaging preserves equivariance.

## Expanded inertia and interaction

Normality is essential also for the actual inertia after the shift. Set \(\kappa_t^2=n/q\). At \(X=B+Y\), for \(t\) from (1),

\[
\begin{gathered}
\langle t,\mathcal I_Xt\rangle=\kappa_t^2|Y|^2,\qquad
L_B^*L_Yt=0,\qquad
\mathcal I_Xt=\mathcal I_Yt,\\
\|P_{t^\perp}\mathcal I_Xt\|\le2\kappa_t|Y|^2,\qquad
\mathcal I_X|_{t^\perp}\ge(\sqrt g-2|Y|)^2I,\\
\mathcal I_{B+Y}\ge\frac12|Y|^2I
 \quad (|Y|<2r_0),\qquad
\mathcal I_{\Phi(B,Y+aY/|Y|)}>\frac{a^2}{2}I.
\end{gathered}
\tag{13}
\]

For the exact cancellation, expand
\(\sum_I[B_I,[Y_I,t]]\) and use \([B_I,t]=0\) and \(\sum_I[B_I,Y_I]=0\).
The off-diagonal block estimate uses \(\|L_Y\|\le2|Y|\).
The strong block is at least \(g/2\) in the stated radius range. In its quadratic form, Young's inequality spends half the weak diagonal and at most \(8|Y|^2\) of the strong block. The remaining strong block is at least \(g/4\), which dominates the retained weak value. This proves (13) with its loose constant. No weak-eigenvector identification is made.

Write \(R_X^2=\sum_I\|X_I\|_{\mathrm{HS}}^2\). The coordinate displacement \(\Delta=aY/|Y|\) has exactly \(|\Delta|=a\), and \(B\perp Y\). For \(a\le1\), the complete multiplication change obeys

\[
\begin{aligned}
|V(X+\Delta)-V(X)|
 &\le3aV(X)+10anR_X^2+3na^3,\\
M_m(X+\Delta)-M_m(X)
 &=nm^2(a|Y|+a^2/2)
 \le\frac{m^2}{2}anR_X^2+m^2na,\\
\|F(X+\Delta)-F(X)\|
 &\le\sqrt{32n(n^2-1)}\,a.
\end{aligned}
\tag{14}
\]

For the first line, the ordered commutator array changes in norm by at most \(4aR_X+2a^2\). Substituting \(V=n\|[X,X]\|^2/4\) and applying Young's inequality gives the displayed constants. The last line is the full-Fock linear Yukawa estimate from the [operator audit](../work/operator-audit.md). The half-density in (9) is an exact change of measure, so expectations of all multiplication operators after transfer are their values at \(X+\Delta\) against the original state.

Use the ambient coercivity
\(H_{n,m}+B_n\ge T+V+nm^2R_X^2/4\), with
\(B_n=32(n^2-1)/m^2\).
Equations (12)–(14) yield an all-input original-Hamiltonian form estimate:

\[
\begin{aligned}
H_{n,m}[U_a\psi]
&\le[1+C_{m,g}(a+\eta)]H_{E,m}^-[\psi]\\
&\quad+C_{m,g}\left[
 (a+\eta)n^2+(1+\eta^{-1})n+an^{3/2}
 \right]\|\psi\|^2.
\end{aligned}
\tag{15}
\]

The expression on the left still has the external representation \(E\); this is a radial transport before screening. It is not yet a singlet map. No source moment assumption, matrix cap, or Gibbs average is used. Taking \(\eta=a=n^{-1/4}\) makes the relative coefficient \(1+O(n^{-1/4})\) and the scalar allowance \(O(n^{7/4})\).

## Full carrier frame

We record why the adjoint word frame extends with the required degree dependence. On
\(\max_I\|X_I\|_{\rm op}<R\), \(\mathcal I_X>hI\), choose one fixed sampled word list from the gap-independent source. Its parameters are

\[
\begin{gathered}
P_R=100(3+n+R+R^{-1}+h+h^{-1}),\qquad
\delta=\frac{\sin^2(1)h}{36R^2},\\
M=\left\lceil8\delta^{-1}\log(100n)\right\rceil,\qquad
L=2M,\qquad \tau=(1-\delta)^M\le(100n)^{-8},\\
\log K\le271\log P_R,\qquad
\frac{L}{R^2}\le1000\frac{L_n}{h}.
\end{gathered}
\tag{16}
\]

Only nonempty regions need a list; they satisfy \(h<36R^2\). Let \(B\) be the sampled word synthesis, \(S=BB^*\), \(W=B^*S^{-1/2}\), and let \(B_{F,\alpha}\) be its centered innovation synthesis. With \(T_\alpha=B_{F,\alpha}B^*\), the source proves

\[
\begin{gathered}
\frac1{3n}I\le S\le\frac2nI,\qquad
\sum_\alpha B_{F,\alpha}B_{F,\alpha}^*\le\gamma I,\qquad
\left(\sum_\alpha\|T_\alpha\|_{\rm op}^2\right)^{1/2}\le b_F,\\
\gamma=\frac{19L}{9R^2}(1+n^2\tau)+P_R^{-98}\le\frac{6L}{R^2},\\
b_F=\frac{n\tau\sqrt{(n^2-1)L}}R+P_R^{-96}.
\end{gathered}
\tag{17}
\]

These sampled estimates hold uniformly on the whole capped gap region, with the list fixed before differentiation. Put \(A_\alpha=\operatorname{ad}_{C_\alpha}\), where the exact mean Lie rotation has coefficient covariance
\(CC^*\le[\sin^2(1)h]^{-1}I\).
The exact polar identity and its two orthogonal pieces give

\[
\begin{gathered}
\partial_\alpha W+WA_\alpha
 =B_{F,\alpha}^*S^{-1/2}
  +B^*D(S^{-1/2})[T_\alpha+T_\alpha^*],\\
D_\alpha=(I-WW^*)\partial_\alpha W,\qquad
E_\alpha=W^*\partial_\alpha W+A_\alpha,\\
\sum_\alpha D_\alpha^*D_\alpha\le\frac{18nL}{R^2}I,\qquad
\left(\sum_\alpha\|E_\alpha\|_{\rm op}^2\right)^{1/2}
 \le(3+\sqrt{54})n b_F,\qquad
\sum_\alpha\|E_\alpha\|_{\rm op}^2\le n^{-10}\frac L{R^2}.
\end{gathered}
\tag{18}
\]

For the residual bound, the exact expression is
\(E_\alpha=S^{-1/2}T_\alpha^*S^{-1/2}
 +S^{1/2}D(S^{-1/2})[T_\alpha+T_\alpha^*]\).
The inverse-square-root resolvent estimate and (17) give the middle inequality. Its square is at most
\(242[n^6\tau^2+n^2R^2P_R^{-192}/L]L/R^2\).
Use \(\tau\le(100n)^{-8}\), \(R^2\le P_R^2/10000\), \(L\ge2\), and \(P_R\ge100n\) to obtain the last bound. Thus no power of a small gap is hidden in the residual.

For the fixed intertwiner \(\iota_E:E\hookrightarrow\mathrm{ad}^{\otimes s}\subset\mathcal M_n^{\otimes s}\), set \(W_E=W^{\otimes s}\iota_E\). Normal insertions at distinct tensor positions are orthogonal to one another and to the entire tensor range, also for entangled inputs. The total Lie term acts on \(E\) with Casimir \(C_E\); the remaining residual row costs at most \(s^2\) times the last bound in (18). Hence

\[
\begin{gathered}
W_E^*W_E=I_E,\qquad
W_E(gXg^*)\rho_E(g)=W_E(X),\\
Q_E:=\sum_\alpha(\partial_\alpha W_E)^*(\partial_\alpha W_E)
 \le\left[
 \frac{18snL}{R^2}
 +\frac{2C_E}{\sin^2(1)h}
 +2s^2n^{-10}\frac L{R^2}
 \right]I_E
 \le C_{B_*}\frac{n^2L_n}{h}I_E,\\
\log(K^s)\le271s\log P_R.
\end{gathered}
\tag{19}
\]

Adjoint degree alone gives \(C_E\le2s(n+s-1)\): every highest weight in the tensor power is dominated by \(s\theta\), and the quadratic Casimir is increasing along that dominant order. Thus the last constant depends only on \(B_*\), not on \(R,h\), the base, or the fermion fiber.

In particular the previously obstructed carrier is included:

\[
E=\operatorname{Sym}^n\mathbb C^n,\qquad
s=n-1,\qquad C_E=2n(n-1),\qquad
\iota_E(E)\subset\Lambda^{n-1}\mathrm{ad}\subset\mathrm{ad}^{\otimes(n-1)}.
\tag{20}
\]

The highest-weight inclusion is generated by
\(E_{12}\wedge\cdots\wedge E_{1n}\).
The full-frame conclusion concerns all of \(E\), not just the coherent line selected in the earlier obstruction. Every estimate in (19) is an operator row bound and retains arbitrary auxiliary coefficients, including the full prescribed fermion space.

## Cap removal

Fix the threshold \(h=a^2/4\) once for each rank. Equation (13) puts the entire translated image strictly inside this gap region. Choose a smooth quadratic partition of unity in

\[
s_X=\log_2(1+R_X^2/n),\qquad
\sum_{j\ge0}\chi_j(s_X)^2=1,\qquad
\sum_{j\ge0}|\nabla_X\chi_j(s_X)|^2\le\frac Cn.
\tag{21}
\]

The partition has uniformly bounded overlap and first derivatives, with \(\chi_j\) supported where \(s_X<j+2\) and \(j<s_X+2\). Such a fixed one-dimensional partition exists on \([0,\infty)\); the last bound follows from \(|\nabla s_X|^2\le C/n\). On the \(j\)-th support choose \(R_j=4\sqrt{n2^{j+2}}\), with strict margin, and take the sampled frame (19). Write its label dimension as \(d_j=K_j^s\). Then

\[
\mathcal W_E(X)=\bigoplus_{j\ge0}\chi_j(s_X)W_{E,j}(X),\qquad
\mathcal W_E^*\mathcal W_E=I_E,\qquad
Q_{\mathcal W_E}\le C_{B_*}\frac{n^2L_n}{h}I_E,\qquad
\log d_j\le C_{B_*}n(L_n+j).
\tag{22}
\]

The partition derivative adds only \(C/n\). Its mixed derivative term vanishes exactly because \(W_{E,j}^*\partial W_{E,j}\) is skew-Hermitian and \(\chi_j\) is real. The derivative bound in (19) is independent of the cap, so a locally finite direct sum proves (22). Empty capped regions can be omitted. This constructs one fixed frame on the entire positive-gap region, without an unbounded label entropy being discarded.

Fix \(I=[\beta_-,\beta_+]\Subset(0,\infty)\), put \(\nu_0=\beta_-/2\), and assign every label in the \(j\)-th block the nonnegative energy

\[
\begin{gathered}
e_j=\nu_0^{-1}\bigl[\log d_j+2\log(j+2)+\log2\bigr],\qquad
\sum_{j\ge0}d_je^{-\nu e_j}\le1\quad(\nu\ge\nu_0),\\
\sum_{j\ge0}\chi_j(s_X)^2e_j
 \le C_{I,B_*}\bigl(nL_n+R_X^2\bigr).
\end{gathered}
\tag{23}
\]

The heat sum is bounded by \(\frac12\sum_{j\ge0}(j+2)^{-2}<1\). For the second line use (21)–(22) and
\(n\log(1+R_X^2/n)\le R_X^2\).
After radial translation,
\(R_{X+\Delta}^2=R_X^2+2a|Y|+a^2\le R_X^2+C_g\).
Coercivity therefore makes this ancillary expectation at most
\(C_{m,I,B_*}n^{-1}(H_{E,m}^-+B_n)+C_{g,I,B_*}nL_n\).
It is a lower-order form cost, not an assumed finite entropy of a shell law.

## Complete comparison

Let
\(\mathscr V_E=\mathcal W_E U_a\),
with the exact normal pullback and pushforward understood. Its target is
\(\bigoplus_j\mathscr H_s^{\oplus d_j}\), with component Hamiltonian
\(\mathbb H_{\rm out}=\bigoplus_j(H_{n,m}+e_j)\).
The map is an isometry, is gauge covariant in the required way, and has range supported in \(\Omega_+\).

For the frame product rule, use (22) with
\(\varepsilon=a\sqrt{L_n}\), and for radial transport use \(\eta=a\). The frame itself preserves all original multiplication terms pointwise. Equations (15), (19), (22), and (23), followed by the ambient coercivity bound, give

\[
\boxed{
\begin{gathered}
\mathbb H_{\rm out}[\mathscr V_E\psi]
 \le(1+\alpha_n)H_{E,m}^-[\psi]+A_n\|\psi\|^2,\\
0\le\alpha_n\le C_{m,g,I,B_*}n^{-1/4}\sqrt{L_n},\qquad
0\le A_n\le C_{m,g,I,B_*}n^{7/4}\sqrt{L_n}.
\end{gathered}}
\tag{24}
\]

For clarity, the row allowance before Young absorption is
\(Q_{\mathcal W_E}/(2n)=O_{B_*}(n^{3/2}L_n)\).
Multiplication by \(1+\varepsilon^{-1}\) gives
\(O_{B_*}(n^{7/4}\sqrt{L_n})\).
The radial geometric allowance is \(O_g(n^{5/4})\);
its relative coefficient, the original interaction change, and their coercivity shifts are \(O_{m,g}(n^{7/4})\).
The ancillary contribution is \(O(nL_n)\) plus an \(O(1/n)\) relative coefficient.
These are all bounded by (24). No actual Gibbs kinetic or position estimate was substituted into this form argument.

The map is initially defined on compact equivariant tests away from \(Y=0\). The capacity and radial boundary argument after (12), the uniform sampled-frame row bounds, locally finite shell partition, and mass control of (23) extend it to the entire source Hamiltonian form domain. A nonsmooth boundary of the chosen base region introduces no extra condition: its source and target use the corresponding Dirichlet closures, and radial transport leaves the base point unchanged. Target functions are extended by zero into the original full ambient singlet form domain.

For every density operator on the source, the map preserves its nonzero spectrum:

\[
\mu\longmapsto\mathscr V_E\mu\mathscr V_E^*,\qquad
S(\mathscr V_E\mu\mathscr V_E^*)=S(\mu),
\tag{25}
\]

whenever the entropy is defined, including equality in the extended nonnegative entropy sense. The auxiliary energy in (23), rather than an unaccounted label entropy, is what permits comparison with the original singlet trace.

## Heat consequence

The source Dirichlet Hamiltonian is a restriction of a finite-representation confining ambient Hamiltonian, so it has compact resolvent and a finite heat trace. The auxiliary target has finite heat trace for \(\nu\ge\nu_0\), by (23). The isometric form comparison (24), the variational eigenvalue principle, and the full target trace give, with \(u=\beta/(1+\alpha_n)\),

\[
Z_E^-(\beta)
 \le e^{uA_n}\operatorname{Tr}e^{-u\mathbb H_{\rm out}}
 =e^{uA_n}Z_s(u)\sum_jd_je^{-ue_j}
 \le e^{uA_n}Z_s(u),
\quad \beta\in I,\quad \alpha_n\le1.
\tag{26}
\]

This is a global spectral min–max step through an isometry. It is not exponentiation of an operator-order inequality, and the change of inverse temperature is retained.

Use the established [original full-singlet fixed-mass energy bound](unitary-word-adjoint-heat23.md#normalized-heat-comparison) on
\([\beta_-/2,\beta_+]\):
\(\operatorname{Tr}_s(H_{n,m}e^{-\nu H_{n,m}})/(n^2Z_s(\nu))
 \le\mathcal E_{m,I}<\infty\),
uniformly in rank. Integrating the logarithmic derivative yields

\[
\log Z_s(u)-\log Z_s(\beta)
 \le(\beta-u)\mathcal E_{m,I}n^2,\qquad
\log\frac{Z_E^-(\beta)}{Z_s(\beta)}
 \le\frac{\beta}{1+\alpha_n}
       (A_n+\alpha_n\mathcal E_{m,I}n^2).
\tag{27}
\]

Consequently, for fixed \(m,g,r_0,I,B_*\), every prescribed tube satisfying (1)–(2) and every such representation obey

\[
\boxed{\displaystyle
\sup_{\beta\in I}
 \log\frac{Z_E^-(\beta)}{Z_s(\beta)}
 \le C_{m,g,r_0,I,B_*}\,
       n^{7/4}\sqrt{\log(100n)}
 =o(n^2).
}
\tag{28}
\]

The denominator is the original same-rank, same-mass, same-temperature full-singlet partition function. The numerator is precisely (3), with no division by the carrier dimension. There is no matrix-norm cap in (28). The upper bound is uniform over the allowed representation family and over branches with the stated uniform geometry.

## Scope

The positive result concerns all charged inputs in the prescribed tube, not only the coherent packet of the preceding continuation. It includes growing degree \(s=O(n)\), the full fermion space, the original signed Yukawa term, moving normal geometry, exact entropy preservation, auxiliary coefficient cost, and the same-temperature full-singlet denominator.

The use of the true normal metric matters. In the simpler \(X_9\) spectral slice, a scalar split in \(X_1\) produces the phase metric \(M=I+c^2\Pi_1\) on the eight cross blocks. Spectral radial translation contracts Euclidean angular covectors but need not contract this anisotropic metric. This is why the proof uses (8)–(11) on the orthogonal normal bundle. Likewise a cross radius alone cannot control unresolved child gauge directions; the strong base gap in (1) is essential to (13) and to screening the complete carrier.

The theorem is local in configuration space. It does not place the actual Gibbs state or its actual corner mixture in these tubes, provide a global normal-tube cover and overlap estimate, control further weak child directions, or estimate the weight of charges whose degree is not \(O(n)\). Those are remaining requirements before (28) can enter the unrestricted leading rank comparison. No prescribed full-sequence planar limit, regulator-removal limit, low-temperature exponent, or numerical coefficient is established here.
