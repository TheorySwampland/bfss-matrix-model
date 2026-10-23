# SU(4) massive connection Fredholm realization

Date: 2026-10-23. Batch: 081. Status: the complete two-slot covariant interface principal has a selected coefficient equation that is Fredholm of index zero at each energy in the fixed parent window. This includes the fine opening and retains an arbitrarily steep original incidence angle. The new step is compactness of the massive derivative-connection return at that opening. The actual complete SU(3) Hamiltonian stays in the coarse slot. Pointwise Fredholmness does not identify its finite kernel with physical square-integrable states, give a uniform reduced boundary inverse, or supply the original global source pullback. The unit [entry](../ENTRY.md) was read in full. These deductions await independent review.

## Complete covariant principal

Use the globally supported finite-leaf section and original angle of [whole fine leaf extension](su4-whole-fine-leaf-extension.md), together with the precise global cut convention of [conic Born comparison](su4-conic-born-comparison.md). Fix a complete positive SU(2) eigenspace at energy \(e>0\), including its physical angular, Clifford and finite identification factors. Put

\[
L=H_3+T_y,\qquad l=e+T_x+T_y,
\qquad \mathscr F=L^2(\mathbb R^{18};\mathscr E_e\otimes\mathscr C).
\tag{1}
\]

The coarse space contains the full original \(H_3\). Let \(U=U_e\chi\) be the cut finite-leaf section, with \(\chi=1\) on the complete support of every derivative of the original incidence angle \(\theta\). In particular this is the global cut map from the Born comparison, not a section continued through an actual child collision. Set

\[
v=\frac12|\nabla\theta|^2,\qquad
D=\nabla\theta\cdot\nabla+\frac12\Delta\theta,
\qquad D^*=-D.
\tag{2}
\]

The derivatives act in all eighteen fine center variables with their mass-normalized Euclidean metric. Their support lies in the original fixed comparable cone, and their bounds are

\[
|\nabla\theta|\le C\rho^{-1},\qquad
|\Delta\theta|\le C\rho^{-2},\qquad
\rho=\langle x,y\rangle.
\tag{3}
\]

The constants may be large. No original incidence weight is replaced by a gentler transition.

On the selected positive copy, the source mass is \(\gamma\), chosen above the parent ceiling. More generally the argument below allows its original constant multiplicity, such as \(2\gamma\). Write the mass as \(m_{\mathrm f}\) and require

\[
e+m_{\mathrm f}>\sup I+\delta_{\mathrm m},\qquad
I\Subset(0,M),\qquad\delta_{\mathrm m}>0.
\tag{4}
\]

The actual covariant principal obtained by the accepted dressed congruence is

\[
\boxed{
\mathbb P_\theta=
\begin{pmatrix}
L+UvU^*&UD\\
-DU^*&l+v+m_{\mathrm f}
\end{pmatrix}.
}
\tag{5}
\]

It is realized on the complete product form graphs by the closed form construction in the extension and factorization notes. The off-diagonal entry is a first-order form map, and all uses below preserve this meaning. The unused fine complement is kept as its original diagonal product. In particular no mass is added to the surviving child ground state or continuum.

The question addressed here is the selected coefficient realization of (5). The exact transformed physical source discrepancy, its whole fast metric, and the global incidence among different interfaces remain separate, unchanged terms.

## Gapped lower elimination

For \(z\) near \(I\), define

\[
B(z)=l+v+m_{\mathrm f}-z.
\tag{6}
\]

At real \(z\in I\), it is at least \(\delta_{\mathrm m}\). Its inverse and inverse square root are holomorphic on one fixed complex neighborhood of \(I\), with the reflected convention \(B(z)^\sharp=B(z)\), where \(T^\sharp(z)=T(\bar z)^*\). In particular

\[
B(z)^{-1/2}:\mathscr F\longrightarrow H^1_{x,y}(\mathscr F)
\tag{7}
\]

is bounded and norm-holomorphic in this graph norm. One direct proof uses

\[
B(z)^{-1/2}=\frac1\pi\int_0^\infty
t^{-1/2}(B(z)+t)^{-1}\,dt,
\tag{8}
\]

first for the Hilbert bound. The positive real quadratic form controls the center gradient, and the resolvent identity gives the graph-norm parameter differences. Equivalently, compare the fixed positive \(B(E_0)\) with the scalar shift \(E_0-z\). Thus (7) does not require a threshold estimate.

Let \(g=\sqrt v\), and define the two-column operator

\[
G(z)=\bigl(g,\ D^*B(z)^{-1/2}\bigr):
\mathscr F\oplus\mathscr F\longrightarrow\mathscr F,
\qquad J=\begin{pmatrix}1&0\\0&-1\end{pmatrix}.
\tag{9}
\]

The derivative column is bounded by (3), (7). Eliminating the lower slot in (5) gives exactly

\[
\boxed{
S_\theta(z)=L-z+UG(z)J G^\sharp(z)U^*.
}
\tag{10}
\]

Indeed

\[
GJG^\sharp=v-D^*B^{-1}D=v+DB^{-1}D.
\]

The negative term is retained. Positivity of the Born multiplier alone does not make this Schur form positive.

For the complete selected coarse product inverse \(R_L^\pm(E)\), the coefficient operator is

\[
\boxed{
\mathcal F_\theta(z)
=1+G^\sharp(z)U^*R_L(z)UG(z)J
\quad\text{on }\mathscr F\oplus\mathscr F.
}
\tag{11}
\]

All entries of the two-by-two source return are included. The complete free-nine-dimensional critical product theorem supplies the selected coarse resolvent in the conic sandwiches below; it retains every original \(H_3\) atom, its ground state, and its continuum.

## One common conic envelope

Choose a smooth real \(\beta\), equal to one on the support of \(D\) and \(v\), supported inside a slightly larger admitted comparable cone and away from the artificial section boundary. The fixed inner collar is included. Put

\[
g_0=\rho^{-1}\beta.
\tag{12}
\]

No division by a vanishing original source amplitude is involved. Since \(\beta=1\) wherever the coefficients of (9) are nonzero, there is the exact right factorization

\[
\boxed{
G(z)=g_0 M(z),\qquad
M(z)=\bigl(\rho g,\ \rho D^*B(z)^{-1/2}\bigr).
}
\tag{13}
\]

The coefficients \(\rho\nabla\theta\) and \(\rho\Delta\theta\) are bounded, so \(M(z)\) is a bounded norm-holomorphic row by (7). It is not moved through \(g_0\), a resolvent, or the physical section.

The proof of the accepted conic Born comparison applies to the envelope \(v_0=g_0^2\). In that proof the role of \(v\) is exactly a nonnegative conic multiplier with \(v=O(\rho^{-2})\); its relation to a particular angle is not used. Its global cut identity still has \(g_0\chi^2=g_0\). Therefore

\[
\Delta_0(z)=g_0U^*R_L(z)Ug_0-g_0R_l(z)g_0
\tag{14}
\]

has compact, norm-continuous selected boundary values through the full parent window, including \(E=e\). This uses precisely that note's complete low-child, finite point, genuine filtered source and separate off-energy terms. It creates no new estimate on an unfiltered finite-leaf complement.

Equations (13)–(14) give the full matrix comparison at once:

\[
\boxed{
G^\sharp U^*R_LUG-G^\sharp R_lG
=M^\sharp\Delta_0M.
}
\tag{15}
\]

The difference is compact and norm continuous on \(\mathscr F\oplus\mathscr F\), on each selected side. This includes both derivative cross entries. Their compactness is not inferred from the Born diagonal alone: it follows from the exact common-envelope factorization in (13).

The coarse and fine sandwiches themselves retain their established strong selected boundary realization at the critical opening. Norm continuity is asserted for their difference, not for the entire critical Born block.

## Derivative return at the fine opening

At \(E=e\), let \(R_0=T_{18}^{-1}\) have its positive form-selected meaning. The ordinary eighteen-dimensional Hardy inequality gives

\[
\|\nabla R_0g_0 f\|_2
+\|\rho^{-1}R_0g_0f\|_2
\le C\|f\|_2.
\tag{16}
\]

For the first term, dual Hardy bounds \(( -\Delta)^{-1/2}\rho^{-1}\) on \(L^2\), and the remaining gradient/Riesz factor is bounded. For the second, use the two-sided critical free bound. The bounded factor \(\rho g_0=\beta\) is kept on the input side. These estimates include the normalization \(T_{18}=-\Delta/2\).

The actual first-order connection has a further compactness consequence:

\[
\boxed{D R_0g_0:\mathscr F\longrightarrow\mathscr F
\quad\text{is compact}.}
\tag{17}
\]

Indeed, outside a center ball of radius \(R\), (3), (16) give

\[
\|\mathbf1_{\rho>R}D R_0g_0\|
\le C R^{-1}.
\tag{18}
\]

The first term uses \(|\nabla\theta|\le C/R\) against the unweighted gradient in (16). The zeroth-order term uses \(|\Delta\theta|\rho\le C/R\) against the second norm in (16). On a bounded center region, \(R_0g_0f\) is uniformly bounded in local \(H^2\): its equation has the \(L^2\) right side \(g_0f\), and (16) controls its local \(L^2\) norm. Thus the localized output under \(D\) is bounded in local \(H^1\), and the Rellich inclusion into \(L^2\) is compact. The finite leaf and Clifford fiber is important at this local step. Combining this local compactness with (18) proves (17).

Now write the complete free return as

\[
\mathcal B_f(z)=G^\sharp(z)R_l(z)G(z).
\tag{19}
\]

Its lower row at \(E=e\) is

\[
B(e)^{-1/2}D R_0g_0M(e),
\tag{20}
\]

which is compact by (17). Reflection makes the upper-right entry compact too. The upper-left entry is the unchanged critical Born return

\[
gR_0g\ge0.
\tag{21}
\]

Consequently

\[
\boxed{
\mathcal B_f(e)=
\begin{pmatrix}gR_0g&0\\0&0\end{pmatrix}
+\mathcal C_e,\qquad \mathcal C_e\text{ compact}.
}
\tag{22}
\]

This is the new threshold fact. An inverse-radius connection multiplying a derivative cannot be treated as a small ordinary coefficient at critical weight one. Here its complete return is compact because the zero-energy free response supplies the unweighted gradient in (16), and the massive slot contributes the bounded factor in (20). No bound on the magnitude of the angular derivative constant is required.

At \(E\ne e\), the complete \(\mathcal B_f^\pm(E)\) is compact. To see this, use (13). The scalar sandwich \(g_0R_l^\pm(E)g_0\) is compact: at positive free energy choose a LAP weight strictly between \(1/2\) and one, leaving a positive tail margin from each \(g_0\); at negative energy use the fixed gap. Bounded-region compactness follows from local ellipticity. Multiplication by \(M^\sharp,M\) preserves compactness.

## Pointwise Fredholm theorem

For every real \(E\in I\), on either selected side,

\[
\boxed{
\mathcal F_\theta^\pm(E)
\text{ is Fredholm of index zero on }
\mathscr F\oplus\mathscr F.
}
\tag{23}
\]

At \(E\ne e\), (15) and the last paragraph show that (11) is the identity plus a compact operator. At \(E=e\), equations (15), (22) give

\[
\mathcal F_\theta^\pm(e)
=\begin{pmatrix}1+gR_0g&0\\0&1\end{pmatrix}
+\mathcal K_\pm(e),
\qquad \mathcal K_\pm(e)\text{ compact}.
\tag{24}
\]

The first diagonal is boundedly invertible, since \(gR_0g\ge0\). Thus (24) has index zero even for the original narrow transition and its large fixed coefficients. This extends the earlier Born-only assertion to the complete off-diagonal kinetic connection and massive lower slot.

The unused complete fine sector remains present. With only the single leaf in (1) extracted, other positive leaves can still open there; keep its complete-product critical selected realization. When the whole original matching positive band is included as in the next paragraph, its remaining \(q=1-P_2^+\) sector has the positive-energy regular selected response furnished by [unpenalized fine product](su4-unpenalized-fine-product.md). Neither direct summand is normalized into the positive-source Gram or given the auxiliary mass in (4). Coupling it to other physical refinements is still part of the global incidence problem.

For a finite sum of complete positive leaf spaces, retain its full diagonal leaf-energy matrix and original positive mass matrix. The scalar center coefficients commute with the leaf-energy projections. At any fixed parent energy, apply (22) to the leaf spaces opening there; every other free block is compact. The direct sum of the positive threshold Born diagonals remains invertible in (24). Any source mixing beyond this already fixed principal stays in its original whole matrix; the argument does not diagonalize an actual source Gram to obtain that extension.

## Selected reconstruction and zero flux

The finite obstruction in (23) has a concrete selected interpretation. Let \(\xi\in\ker\mathcal F_\theta^\pm(E)\), and set

\[
u=R_L^\pm(E)UG(E)J\xi,
\qquad w=B(E)^{-1}DU^*u.
\tag{25}
\]

The conic selected estimates used in (14) make these expressions well defined in their actual weighted product form graphs. In the second expression the ordered realization is \(B(E)^{-1/2}[B(E)^{-1/2}DU^*u]\), with the bracket defined by the second return row. The kernel equation is

\[
\xi=-G(E)^*U^*u.
\tag{26}
\]

Equations (10), (25), (26) give the two coupled homogeneous equations for \(\mathbb P_\theta-E\). Conversely a field in this specified selected range satisfying those equations gives (26) and a kernel of (11). This is selected-range equivalence, not an assertion that every polynomially weighted distributional solution is selected.

In fact (26) gives \(w=-B(E)^{-1/2}\xi_2\). Thus the massive lower slot of every coefficient kernel is an unweighted \(H^1\) vector. This does not by itself make the complete coarse component \(u\) square integrable.

In particular the source map in (25) is injective on the coefficient kernel: if \(u=0\), then (26) gives \(\xi=0\), and then \(w=0\). No spurious kernel is introduced by the two-column coefficient representation.

The complete coarse forcing \(\Phi=UG(E)J\xi\) has zero selected flux:

\[
\boxed{
\operatorname{Im}\langle\Phi,R_L^\pm(E)\Phi\rangle=0.
}
\tag{27}
\]

Indeed the pairing equals \(\langle J\xi,G(E)^*U^*u\rangle=-\langle J\xi,\xi\rangle\), which is real. This identity retains both columns and their cross return. It does not assign zero absorption separately to the Born or derivative column. The lower massive block has no independent open radiation channel in the parent window.

The adjoint equation also has its exact reflected form. Since \(J^2=1\),

\[
\mathcal F_\theta^+(E)^*
=J\mathcal F_\theta^-(E)J.
\tag{28}
\]

Thus its finite cokernel is precisely \(J\ker\mathcal F_\theta^-(E)\) in these coefficient spaces. This identifies the reflected coefficient obstruction without presuming physical square integrability or equality of the incoming and outgoing physical kernels.

## Remaining global condition

The advance is a selected, pointwise Fredholm realization of the full covariant massive principal (5), with all four connection-return entries, a finite reflected coefficient obstruction, and its complete zero-flux identity. It uses the actual full coarse \(H_3\), the original incidence angle, and the previously proved complete-child conic comparison.

It does not give a uniform reduced inverse as \(E\) crosses a kernel or the fine opening. The critical Born block has not been declared norm continuous there. Finite coefficient kernels still require their actual physical domain and weighted improvement argument before they can be identified with eigenstates. Finally, the original global problem requires the complete source Gram, every unpenalized physical incidence, and both residual legs to reach this selected realization. The exact physical source discrepancy remains in its admitted mixed comparison; no part of it is absorbed by changing \(\theta\), deleting a source copy, or replacing the full coupled physical forcing by one convenient conic column.
