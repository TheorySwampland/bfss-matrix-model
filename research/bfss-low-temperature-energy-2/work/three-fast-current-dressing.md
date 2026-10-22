# Three-fast current dressing

Status: a physical homological inverse for the collective three-creation current, an exact identity in the actual positive-mass Gibbs state, and a uniform \(R^{-3}\) estimate for its frozen second-order Yukawa return. The inverse gains one fast-energy denominator without an occupation-density assumption. The leading return has a surviving scalar; it is not another vanishing center/internal contraction. Kinetic, higher-order, and actual-state interaction remainders remain uncontrolled.

The [entry](../ENTRY.md) was reread in full. The source is the coherent channel in [occupation-current obstruction](occupation-current-obstruction.md), which survives in the complete center current. The purpose is to use Gibbs stationarity to constrain this channel, rather than infer its smallness from fast occupation or entropy density.

## Physical creation channel

Use a separated ordered block chart for \(X_1\), with arithmetic block-center probe \(v\). Write \(r_{ab}=|\lambda_a-\lambda_b|\). For \(a\in p,b\in q,c\in r\), \(p<q<r\), set

\[
\Delta_{ac}=\lambda_a-\lambda_c<0,\qquad
E_{abc}=r_{ab}+r_{bc}+r_{ac}=2r_{ac}.
\tag{1}
\]

Choose the fast quasiparticle convention of the obstruction note, with \(s_\alpha=\pm1\), eight of each sign, and \(d_{ab,\alpha}\) annihilating the balanced fast vacuum. Let
\(\zeta_\beta=v\cdot\psi_\beta^{\rm center}\).
The normal-ordered pure-creation component is

\[
\boxed{
Z_3
=-\sum_{\substack{p<q<r\\a\in p,b\in q,c\in r}}
\frac1{16\Delta_{ac}}
\sum_{\beta,\gamma}(1-s_\beta s_\gamma)
d_{ab,\gamma}^{\dagger}
d_{bc,\gamma}^{\dagger}
d_{ac,\beta}^{\dagger}\zeta_\beta.
}
\tag{2}
\]

This definition has no global vacuum projection. Its adjoint supplies the pure-annihilation component. The Hermitian source
\(\mathcal A_3=Z_3+Z_3^\dagger\)
is a component of the complete center current, not the whole current. In particular, mixed creation/annihilation terms in its three-fast/one-slow sector remain separate.

Every triangle in (2) is a complete residual-color contraction, and the center Majorana is neutral. Thus the sum is physical in the associated gauge-singlet bundle. The same eigenvalue denominators can be defined by spectral functional calculus on the separated chart; the expression is invariant under changes of eigenvectors inside a block and extends smoothly across internal eigenvalue collisions.

Let \(W_3\) be (2) with its coefficient divided by \(E_{abc}\), and define

\[
\boxed{D_3=W_3-W_3^\dagger,\qquad D_3^\dagger=-D_3.}
\tag{3}
\]

This is an even, gauge-equivariant fermionic multiplication operator on the chart. The longitudinal Yukawa operator \(F_1=F(X_1,0,\ldots,0)\) is the fast number Hamiltonian plus its scalar filled-band energy and the internal longitudinal Yukawa term. The latter commutes with the center Majorana. Hence

\[
\boxed{[F_1,D_3]=\mathcal A_3.}
\tag{4}
\]

The same identity holds with the frozen full fast oscillator Hamiltonian: its bosonic part and its scalar massive residual energy commute with \(D_3\). No change of the BFSS energy zero is being made.

The source denominator is never an exchange denominator. If every assigned cross gap is at least \(R>0\), then \(r_{ac}\ge2R\) and \(E_{abc}\ge4R\). The exact vacuum-to-three-particle norm becomes

\[
\boxed{
\|D_3P_0\|^2
=\frac{\|v\|_{\rm HS}^2}{4}
\sum_{\substack{p<q<r\\a\in p,b\in q,c\in r}}
\frac1{r_{ac}^4}.
}
\tag{5}
\]

For the three equal blocks with centers \((-R,0,R)\), (5) is
\(\|D_3P_0\|=N^2/(36\sqrt2\,R)\).
This exhibits the gained inverse gap in the collective channel. It is a vacuum matrix-element calculation, not an operator-norm or actual-Gibbs estimate.

## Actual Gibbs identity

Return to the original Cartesian Hamiltonian

\[
H_s=T+V_B+sW+F_1+F_\perp,\qquad
F_\perp=\sum_{i>1}F(0,\ldots,X_i,\ldots,0).
\]

Let \(\chi(X_1)\) be a smooth real gauge-invariant multiplier supported strictly inside the chosen spectral chart, so that
\(B_3=\chi^2D_3\) extends smoothly by zero. A compact cutoff can first be used; removal requires the displayed thermal moments. Both bosonic multiplication potentials commute with \(B_3\), and (4) gives

\[
[H_s,B_3]
=\chi^2\mathcal A_3+[T,B_3]
+\chi^2[F_\perp,D_3].
\]

Ordinary Gibbs stationarity therefore proves the exact actual-state relation

\[
\boxed{
\langle\chi^2\mathcal A_3\rangle_{\beta,s}
=-\langle[T,B_3]\rangle_{\beta,s}
-\langle\chi^2[F_\perp,D_3]\rangle_{\beta,s}.
}
\tag{6}
\]

At fixed positive mass, smooth separated coefficients and the established Gibbs position/first-derivative estimates justify this trace identity. It uses neither a canonical actual fast marginal nor a small probability of leaving the fast vacuum.

The kinetic term is explicitly

\[
\boxed{
[T,B_3]=-\frac i{2N}\sum_a
\{P_1^a,\partial_{1a}B_3\}.
}
\tag{7}
\]

Derivatives in (7) are taken in the original matrix-coordinate space, including derivatives of the spectral projectors and fermion frame. Consequently the gauge-orbit and moving-frame contributions are included automatically. In reduced coordinates they must be redistributed into covariant slow derivatives and orbit terms; replacing (7) by derivatives of the scalar gaps alone would lose part of (6).

For a quantitative formulation, set

\[
t_N=\frac{\langle T\rangle}{N^2},\qquad
g_{3,N}=\frac1{N^3}
\left\langle\sum_a
(\partial_{1a}B_3)^\dagger(\partial_{1a}B_3)\right\rangle,
\]
\[
h_{3,N}=\frac1{N^4}
\left\langle
\bigl(\chi^2[F_\perp,D_3]\bigr)^2
\right\rangle.
\]

The commutator in the last line is Hermitian. Ordinary thermal Cauchy–Schwarz applied to (6)–(7) gives

\[
\boxed{
\frac{|\langle\chi^2\mathcal A_3\rangle|}{N^2}
\le\sqrt{2t_Ng_{3,N}}+\sqrt{h_{3,N}}.
}
\tag{8}
\]

Equation (8) is an actual-state bound with explicit positive remainders. The known thermal kinetic bound controls \(t_N\); the derivative and Yukawa moments \(g_{3,N},h_{3,N}\) still require estimates. The vacuum norm (5) cannot be substituted for them.

## Center-vertex commutator

There is a useful exact cancellation of lower Clifford grades in the leading interaction remainder. Let a summand of \(W_3\) be

\[
M=\eta_1\eta_2\eta_3\zeta,
\]

where the \(\eta_j\) are three distinct fast creation operators and \(\zeta\) is a center Majorana. Let \(V_c\) be any even quadratic Yukawa vertex containing one center and one fast fermion, with its bosonic coordinate coefficient included. Put

\[
B_j=[V_c,\eta_j]\quad\text{(slow and odd)},\qquad
L=[V_c,\zeta]\quad\text{(fast and odd)}.
\]

The commutator acts as a derivation. Since \(\{\eta_j,\zeta\}=0\),

\[
\{B_j,\zeta\}+\{\eta_j,L\}=0.
\tag{9}
\]

After moving each slow \(B_j\) past the remaining fast operators, and writing the four-fast product as its exterior Clifford product plus contractions, (9) cancels every apparent quadratic contact. The exact result is

\[
\boxed{
[V_c,M]
=\frac12\sum_{j=1}^3(-1)^{3-j}
\eta_1\cdots\widehat{\eta_j}\cdots\eta_3
[B_j,\zeta]
+\eta_1\wedge\eta_2\wedge\eta_3\wedge L.
}
\tag{10}
\]

The first term contains two fast fermions and a slow bivector. The second has Clifford grade four entirely in the fast sector. The wedge is the fully antisymmetrized Clifford product, so its contractions are not silently discarded; they are exactly the terms cancelled by (9).

For a fast-fast quadratic Yukawa vertex, its adjoint action instead preserves the three-fast/one-center Clifford grade. An internal slow Yukawa term commutes with (2). Summing (10) with the coefficients of \(W_3\), and using
\[
[V,D_3]=[V,W_3]+[V,W_3]^\dagger,
\tag{11}
\]
gives the leading source-specific Yukawa remainder in (6).

The frozen vacuum compression of this first Yukawa commutator is zero. A center-fast vertex changes fast excitation number by one, whereas \(D_3\) changes it by three, so their product cannot connect vacuum to vacuum. A fast-fast vertex has even fast parity and likewise cannot compensate the odd fast change of \(D_3\). This selection rule does not make the actual Gibbs expectation vanish: the remainder acts on correlated excited states.

The earlier second-order center/internal vacuum cancellation cannot be imported as a bound for (10). A mixed center-fast and fast-fast pair of Yukawa insertions can return a three-excitation channel to the vacuum. The next calculation keeps both orderings and the physical oscillator denominators.

## Frozen second-order return

For one ordered color triangle \(a<b<c\), set

\[
u=r_{ab},\qquad t=r_{bc},\qquad w=r_{ac}=u+t,
\qquad q_{ab}=v_a-v_b.
\tag{12}
\]

Take one real transverse coordinate \(Y_{ab,+}\), with oscillator frequency
\(\Omega_{ab}=\sqrt{u^2+s}\) and vacuum variance
\(\sigma_{ab}^2=1/(2N\Omega_{ab})\).
Let \(V_C\) be its center-fast Yukawa vertex and \(V_{FF}\) its fast-fast vertex connecting the other two roots. In this paragraph \(P_0\) includes the fast bosonic vacuum, \(K\) is the nonnegative boson-plus-fermion excitation Hamiltonian, and
\(\mathscr R=(1-P_0)K^{-1}(1-P_0)\).
The specified second-order source operator is

\[
\begin{aligned}
\mathcal A_{\rm eff}^{(2)}
=P_0\bigl(&\mathcal A_3\mathscr R V\mathscr R V
+V\mathscr R V\mathscr R\mathcal A_3\\
&+V\mathscr R\mathcal A_3\mathscr R V\bigr)P_0,
\qquad V=V_C+V_{FF}.
\end{aligned}
\tag{13}
\]

Only the mixed \(V_C,V_{FF}\) terms can connect the three-excitation source back to the vacuum. The middle term in (13) vanishes: after one vertex the fermion excitation number is one or two, and a change by three cannot be followed by a single vertex returning to zero.

For the first vertex ordering, the intermediate excitation has one boson and one fast fermion, with energy \(\Omega_{ab}+u\). For the reverse ordering it has one boson and two fast fermions, with energy \(\Omega_{ab}+t+w\). After both vertices the boson has returned to its vacuum and the three fast fermions have total energy \(2w\).

The two vertex products have the same sign. Contracting with the source and its Hermitian return cancels the slow bivector and leaves
\(\{\zeta_\beta,(H_{ab}\cdot\psi)_\beta\}=q_{ab}\).
The spin contraction uses the transverse gamma matrix between opposite \(\Gamma^1\) polarizations. Summing its sixteen spin components gives the exact scalar

\[
\boxed{
\mathcal A_{{\rm eff},ab}^{(2)}
=-\frac{q_{ab}\sigma_{ab}^2}{2w^2}
\left[
\frac1{\Omega_{ab}+u}
+\frac1{\Omega_{ab}+t+w}
\right]\mathbf1_{\rm slow}.
}
\tag{14}
\]

The \(bc\) expression interchanges \(u,t\), with \(q_{bc}=v_b-v_c\). The outer-root \(ac\) coordinate contributes zero: it would pair the two short-root fermions with the same \(\Gamma^1\) polarization through a transverse gamma matrix, which flips that polarization.

The other real quadrature has the same value by root-phase rotation. All eight transverse directions give the same contraction, so each adjacent-edge expression (14) is multiplied by \(16\) for the complete transverse complex root. For a nondecreasing probe, both \(q_{ab}\) and \(q_{bc}\) are nonpositive in the ascending convention, and these scalar contributions are nonnegative. They do not cancel among the two adjacent vertices.

For example, take \(v=X_1\), \(u=t=R\), and \(s=0\) in this separated auxiliary model. Each adjacent edge and each real transverse coordinate contributes
\[
\frac{3}{64NR^3}.
\]
For three equal blocks, summing the two edges, their sixteen real transverse coordinates, and all \(n^3\) color triangles gives
\[
\boxed{\mathcal A_{\rm eff}^{(2)}
=\frac{N^2}{18R^3}\,\mathbf1_{\rm slow},
\qquad N=3n.}
\tag{15}
\]

The rank dependence is controlled for arbitrary partitions as well. Suppose every cross gap is at least \(R\) and
\(|v_a-v_b|\le\Lambda r_{ab}\).
Using \(\Omega_{ab}\ge u\), the absolute coefficient of (14) is at most

\[
\frac{\Lambda(u+w)}{8Nu\,w^3}
\le\frac{3\Lambda}{64NR^3}.
\]

There are two adjacent edges and sixteen real transverse coordinates per edge. Since
\(\sum_{p<q<r}n_pn_qn_r\le N^3/6\), the complete frozen second-order return obeys

\[
\boxed{
\frac{\|\mathcal A_{\rm eff}^{(2)}\|}{N^2}
\le\frac{\Lambda}{4R^3}.
}
\tag{16}
\]

This is a finite-order source-specific calculation, not a convergence assertion for a perturbation series or a bound on the actual interacting Gibbs density. It shows that the surviving Yukawa scalar has useful rank-uniform gap suppression. The orbit part of (7), additional interaction insertions, and thermal occupation of already excited states remain in (6) and (8). No cancellation or uniform estimate for their complete sum is inferred from (16).
