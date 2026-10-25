# Robust spinor selection

The spinor direction in the charged frozen normal square can be selected from a predetermined menu with only \(O(N^2)\) entries. One choice has both an \(O(N^2)\) logarithmic heat cost and a weighted inverse-detuning moment of every fixed order below four. The choice persists on a quantified neighborhood of the center directions. A second result replaces a uniform perturbation condition by a spectral rank budget: after an arbitrary small coefficient perturbation, all but \(O(\Delta\varepsilon^{2q})\) oscillator modes retain a bounded total heat cost, for any fixed \(q<4\).

These are finite-dimensional selection and oscillator statements. They do not bound the unrestricted heat trace of the remaining soft modes, construct a physical gauge-slice transfer, or prove the desired angular heat estimate. The [entry](../ENTRY.md) was read in full, and the Markdown style skill was applied. The physical input is the frozen spinor-dependent normal coefficient map in [spinor-averaged charged heat](spinor-averaged-charged-heat.md) and its [Coulomb-slice version](frozen-coulomb-fast-heat.md); the selection and rank arguments below are derived explicitly. These deductions have not undergone independent review.

## Direction distribution

Let \(u\in S^8\subset\mathbb R^9\) be fixed, and let \(n\) be uniform on \(S^8\). Define

\[
a(n,u)=1-|n\cdot u|\in[0,1].
\tag{1}
\]

The scalar \(x=n\cdot u\) has density \(35(1-x^2)^3/32\) on \([-1,1]\). Indeed, slicing the sphere gives a density proportional to \((1-x^2)^{(9-3)/2}\), and its integral is \(32/35\). Thus \(a\) has density

\[
\boxed{\quad f_a(t)=\frac{35}{16}t^3(2-t)^3,\qquad 0<t<1.\quad}
\tag{2}
\]

In particular,

\[
\Pr\{a<\alpha\}\le C_0\alpha^4,
\qquad C_0=\frac{35}{8},\qquad 0\le\alpha\le1.
\tag{3}
\]

For \(0<q<4\), put

\[
\begin{aligned}
B_q&:=\mathbb E a^{-q}\\
&=\frac{35}{16}\left[
\frac8{4-q}-\frac{12}{5-q}
+\frac6{6-q}-\frac1{7-q}\right]<\infty.
\end{aligned}
\tag{4}
\]

For example, \(B_1=49/32\), \(B_2=91/32\), and \(B_3=525/64\). The logarithmic moment is smaller:

\[
\mathbb E\log\frac1a=\frac{611}{1680}.
\tag{5}
\]

All of these are elementary one-variable integrals of (2). The exponent four comes from the dimension of the sphere of spinor directions, not from a rank assumption.

## Finite menu

Consider \(M\ge1\) unit vectors \(u_e\in S^8\), with arbitrary positive weights \(w_e\), and write \(W=\sum_e w_e\). Set

\[
\alpha_M=(16C_0M)^{-1/4},\qquad
h_M=\frac14\sqrt{2\alpha_M}.
\tag{6}
\]

By (3), the probability that any \(a(n,u_e)<\alpha_M\) is at most \(1/16\). By (4) and Markov's inequality,

\[
\Pr\left\{\sum_e w_e a(n,u_e)^{-q}>4B_qW\right\}\le\frac14.
\tag{7}
\]

The complement of these two bad events is nonempty. Therefore some \(n_*\) obeys both

\[
\min_e a(n_*,u_e)\ge\alpha_M,
\qquad
\sum_e w_e a(n_*,u_e)^{-q}\le4B_qW.
\tag{8}
\]

Choose once and for all a maximal \(h_M\)-separated net \(\mathcal V_M\subset S^8\), independent of the vectors and weights. The disjoint Euclidean balls of radius \(h_M/2\) around its points lie in an annulus of thickness \(h_M\) in \(\mathbb R^9\). Comparing annulus and ball volumes gives

\[
|\mathcal V_M|\le C h_M^{-8}\le C'M.
\tag{9}
\]

The net is an \(h_M\)-cover. Choose \(n_j\in\mathcal V_M\) within \(h_M\) of \(n_*\). The useful identity is

\[
\sqrt{2a(n,u)}=\min\{|n-u|,|n+u|\}.
\tag{10}
\]

If also \(|u_e'-u_e|\le h_M\) for every \(e\), the triangle inequality and (6), (8) imply

\[
\sqrt{2a(n_j,u_e')}
\ge\sqrt{2a(n_*,u_e)}-2h_M
\ge\frac12\sqrt{2a(n_*,u_e)}.
\tag{11}
\]

Consequently this one menu direction works throughout the entire neighborhood:

\[
\boxed{
\min_e a(n_j,u_e')\ge\frac{\alpha_M}{4},
\qquad
\sum_e w_e a(n_j,u_e')^{-q}\le4^{q+1}B_qW.
}
\tag{12}
\]

The unperturbed direction \(u_e'=u_e\) is included. The menu can therefore be fixed before the center geometry is specified, and the successful choice is locally robust. For each menu direction choose once and for all a real unit spinor in the positive eigenspace of \(\Gamma(n_j)\); its vector bilinear is \(n_j\). No derivative of a selected spinor field is required if each local form comparison uses its selected constant spinor.

For \(k\) blocks of total rank at most \(N\), take one edge for each distinct nonzero center difference, with \(w_{ij}=n_in_j\). Then

\[
M\le\frac{k(k-1)}2\le\frac{N(N-1)}2,
\qquad W=\frac\Delta2,
\qquad \Delta=n^2-\sum_i n_i^2.
\tag{13}
\]

The menu has at most \(CN^2\) elements. Its extra logarithmic multiplicity is only \(O(\log N)\). The guaranteed minimum detuning is of order \(N^{-1/2}\), and its direction neighborhood has radius of order \(N^{-1/4}\). These rank-dependent lower bounds must not be treated as rank-independent coefficient stability.

## Frozen heat and soft-frequency count

Here is the precise normal-oscillator input used in this section. On a scalar-center edge with length \(r_e>0\), the charged frozen supercharge square has \(16w_e\) bosonic frequencies

\[
r_e(1+n\cdot u_e),\quad r_e(1-n\cdot u_e),
\quad\text{each with multiplicity }8w_e.
\tag{14}
\]

Its fermionic frequencies match the bosonic ones, so each mode contributes \(\coth(\beta\omega/2)\), with zero total vacuum energy. The dimensionless real coefficient matrix \(C_{c,e}\), in a phase coordinate with standard symplectic matrix \(J_e\), has singular values squared \(1\pm n\cdot u_e\), each with multiplicity \(16w_e\). Thus its size is \(32w_e\times32w_e\). This is the scalar-center coefficient structure; the subsequent finite-dimensional argument applies to any family with these properties.

For \(\beta r_e\ge b_0>0\), use \(\coth x\le1+x^{-1}\) and \(0<a\le1\) to obtain

\[
\log\coth\frac{\beta r_e a}{2}
\le\log(1+2/b_0)+\log\frac1a.
\tag{15}
\]

Because \(\log(1/a)\le(a^{-q}-1)/q\), (12) bounds the entire charged frozen heat product by

\[
\boxed{\log Z_{\rm fast}^{\rm full}\le C_{b_0,q}\Delta.}
\tag{16}
\]

In particular, the minimum frequency need not be bounded below independently of rank. It is the weighted logarithmic cost of all frequencies that is bounded.

The stronger inverse moment also gives a simultaneous tail estimate. If \(g=\min_e r_e>0\), the number \(d_{<\rho g}\) of frequencies below \(\rho g\), counted with multiplicity, obeys

\[
\boxed{
d_{<\rho g}\le C_q\Delta\rho^q,
\qquad 0<\rho\le1.
}
\tag{17}
\]

Indeed, any such edge frequency requires \(a_e<\rho\), and \(\mathbf1_{\{a_e<\rho\}}\le\rho^qa_e^{-q}\). Likewise, if \(P_{e,<a_0}\) is the right singular projection of \(C_{c,e}\) onto squared singular values below \(a_0\le1\), then

\[
\boxed{
r_0:=\sum_e\operatorname{rank}P_{e,<a_0}
\le C_q\Delta a_0^q.
}
\tag{18}
\]

The bounds hold at every scale simultaneously for the direction selected by (12). They are not statements that the soft-edge relation is a block partition. Taking its transitive closure can increase its rank cost and is not justified by (17) or (18).

## Perturbation with a rank budget

Suppose now that each frozen edge coefficient has a perturbation

\[
C_{b,e}=C_{c,e}+E_e,
\qquad \|E_e\|\le\varepsilon,
\qquad 0<\varepsilon\le\frac18.
\tag{19}
\]

The normalization is dimensionless separately on each edge; its physical supercharge carries the factor \(\sqrt{r_e}\). Choose \(a_0=16\varepsilon^2\le1/4\), and put

\[
P_e=P_{e,<a_0},\qquad
\widetilde C_e=C_{c,e}+E_e(1-P_e).
\tag{20}
\]

Since \(P_e\) is a right singular projection,

\[
\|(1-P_e)C_{c,e}^{-1}\|\le a_0^{-1/2}.
\]

Thus

\[
\widetilde C_e=L_eC_{c,e},
\qquad
L_e=1+E_e(1-P_e)C_{c,e}^{-1},
\qquad \|L_e-1\|\le\frac14.
\tag{21}
\]

Define the real skew matrices

\[
K_{c,e}=C_{c,e}J_eC_{c,e}^{\mathsf T},\quad
\widetilde K_e=\widetilde C_eJ_e\widetilde C_e^{\mathsf T},\quad
K_{b,e}=C_{b,e}J_eC_{b,e}^{\mathsf T}.
\tag{22}
\]

The positive eigenvalues of \(iK\) are the dimensionless oscillator frequencies. From (21),

\[
\widetilde K_e=L_eK_{c,e}L_e^{\mathsf T}.
\]

Their ordered positive eigenvalues therefore satisfy

\[
\left(\frac34\right)^2\nu_j(K_{c,e})
\le\nu_j(\widetilde K_e)
\le\left(\frac54\right)^2\nu_j(K_{c,e}).
\tag{23}
\]

For completeness, this positive-eigenvalue congruence estimate follows from the usual Hermitian min-max principle. Pull a positive spectral subspace of \(iK_{c,e}\) back by \(L_e^{\mathsf T}\); on that subspace its Rayleigh quotient loses at most the factor \(s_{\min}(L_e)^2\). Apply the same argument in the reverse direction for the upper bound. Negative eigenvalues cause no change to the positive-subspace argument.

The full supersymmetric oscillator associated with \(\widetilde C_e\) consequently has the heat bound (16), with \(b_0\) replaced by \(9b_0/16\).

On the other hand, \(C_{b,e}-\widetilde C_e=E_eP_e\) has rank at most \(\operatorname{rank}P_e\), and

\[
\operatorname{rank}(K_{b,e}-\widetilde K_e)
\le2\operatorname{rank}P_e.
\tag{24}
\]

To see (24), write \(B_e=E_eP_e\). The range of the difference is contained in the sum of the range of \(B_e\) and the range of \(\widetilde C_eJ_eB_e^{\mathsf T}\); the term \(B_eJ_eB_e^{\mathsf T}\) is already in the first range.

Let \(D_e=16w_e\), order the positive frequencies from largest to smallest, and put \(R_e=\min\{D_e,2\operatorname{rank}P_e\}\). Hermitian rank interlacing gives

\[
\nu_j(K_{b,e})\ge\nu_{j+R_e}(\widetilde K_e)>0,
\qquad 1\le j\le D_e-R_e.
\tag{25}
\]

This is also valid when \(K_{b,e}\) is singular, by padding its positive list with zero. Since \(\log\coth x\) is positive and decreasing, (23)–(25) prove

\[
\boxed{
\sum_e\sum_{j=1}^{D_e-R_e}
\log\coth\left(\frac{\beta r_e\nu_j(K_{b,e})}{2}\right)
\le C_{b_0,q}\Delta,
\qquad
\sum_eR_e\le C_q\Delta\varepsilon^{2q}.
}
\tag{26}
\]

Thus the perturbation can leave only the displayed number of soft oscillator modes outside an otherwise controlled heat product. No lower bound on the smallest perturbed frequency is needed for this partial statement.

## Radius-weighted soft cost

The selection can retain several weight budgets at once. For two positive weight families \(w_e^{(1)},w_e^{(2)}\), set \(W_\ell=\sum_e w_e^{(\ell)}\). The expectation of
\(\sum_{\ell=1}^2W_\ell^{-1}\sum_e w_e^{(\ell)}a_e^{-q}\)
is \(2B_q\). Replacing (7) by Markov's bound at \(8B_q\) gives a simultaneous version of (12), with each right side multiplied by two. The same minimum detuning and finite menu survive.

This avoids using the largest root length in a heat cost. Suppose the block centers belong to a tuple of ambient normalized radius \(y\ge1\), so that
\(\sum_i n_i|c_i|^2\le2Ny^2\), and the block has rank \(n\le N\). The exact pair identity gives

\[
\sum_{i<j}n_in_jr_{ij}^2
=n\sum_i n_i|c_i-\bar c|^2
\le2nNy^2,
\qquad \bar c=n^{-1}\sum_i n_ic_i.
\tag{27}
\]

Take

\[
w_e^{(1)}=w_e,\qquad
w_e^{(2)}=w_e\left[1+\log(1+r_e^2/y^2)\right].
\tag{28}
\]

Concavity of the logarithm proves

\[
\begin{aligned}
W_2
&\le W+W\log(1+2nN/W)\\
&\le W+2nN
\le C N^2.
\end{aligned}
\tag{29}
\]

The sharper first line retains the dependence on the rank defect \(2W=\Delta\). Both the inverse moment with weights \(w_e\) and the one with weights \(w_e^{(2)}\) are available for the same selected spinor. Thus (16) retains its \(C\Delta\) heat cost, while (18), (24) give

\[
\sum_eR_e[1+\log(1+r_e^2/y^2)]
\le C_q\varepsilon^{2q}W_2.
\tag{30}
\]

Since \(1+r_e^2y^2\le y^4(1+r_e^2/y^2)\), it follows that

\[
\boxed{
\sum_eR_e\log(1+r_e^2y^2)
\le C_q\varepsilon^{2q}
\left[N^2+\Delta\log(\mathrm e+y)\right].
}
\tag{31}
\]

Therefore a per-soft-mode logarithmic cost involving the actual root length need not create an \(N^2\log N\) loss. Equation (31) uses the weighted radius identity and the same spinor choice, rather than inserting a worst-root bound \(r_{\max}\). It is a numerical budget for a heat comparison; the comparison itself still requires an actual domain and operator argument.

## Use and remaining transfer

If an actual compact-domain comparison bounded the heat cost of each omitted mode by \(C(1+y)^p\), with fixed \(C,p\), then (26) would give an additional logarithmic heat cost at most

\[
C_q\Delta\varepsilon^{2q}\log(\mathrm e+y).
\tag{32}
\]

For every fixed \(q<4\), this is \(O(\Delta)\) whenever \(\varepsilon^{2q}\log(\mathrm e+y)\) is bounded. A perturbation shrinking as any positive power of \(y^{-1}\) would satisfy that numerical budget. Equation (32) is conditional: the compact-domain comparison, its transformed metric and volume, and its compatibility with the slow and gauge directions have not been proved here. Williamson coordinates may distort a physical domain, so a bare count of soft frequencies does not establish their heat cost.

The finite menu (9) also does not itself prove the global chart estimate. Robust directions require control of relative changes of each nonzero root vector. Near a root collision that condition may fail, and the affected modes must be retained or bounded by an additional argument. The available square-switch form comparison allows a constant spinor to be chosen on a local physical restriction; it does not replace that restriction by an unconstrained oscillator tensor factor.

For frozen coefficient families with a uniformly elliptic physical momentum block, [frozen soft-mode domain](frozen-soft-mode-domain.md) now proves the original-domain compact comparison just described by adding a scalar harmonic regulator. It yields the required heat bound under its physical radius hypotheses without transforming the domain. The moving-coefficient and global-coverage requirements above remain.

The concrete new input is the combined menu, inverse-moment and perturbation-rank estimate (12), (18), (26). It keeps charged oscillator sectors and quantifies the small spectral sector left by imperfect detuning, without promoting that frozen statement to a full interacting heat bound.
