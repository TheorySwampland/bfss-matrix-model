# Finite child column through the actual first-cut connection

## Result

The finite first-cut connection at rank three has a useful weighted comparison on a finite child column. Its different-axis kernels are retained. The comparison is a center graph estimate, rather than an operator-norm identification of those kernels with the identity. It makes the commutator with a suitable finite-rank child operator an energy-order form on the canonical product.

Use the original grouped rank-three first cuts of [the paired construction](paired-first-cut-curvature.md), with their actual extraction maps and all fast gates, common-band cutoffs, density factors and fermion actions. On the exterior direct sum write

$$
K_\alpha^r=\Gamma_{\rm cut}\mathcal C_\alpha^r\Gamma_{\rm cut}^*,
\qquad
\mathcal C_\alpha^r=[Q_\alpha,r]r^*+r[Q_\alpha,r]^*.
\tag{1}
$$

The root floor is fixed. The core-to-exterior terms are not included in (1); they retain their existing compact-core estimates. Every nontrivial child is the physical rank-two factor. After the constant ordered-block and Weyl identifications, denote its coordinate by $x$, the canonical center by $c\in\mathbb R^9$, and set

$$
B=(1+|x|^2+|c|^2)^{1/2},\qquad L=|c|.
\tag{2}
$$

Let $\Phi:\mathbb C^k\to\mathcal H_2$ be any fixed finite physical column. It need not consist of zero modes or be isometric. Assume its columns have fixed fermion parity, allowing a separate parity on each column, and

$$
A_\Phi:=\|\langle x\rangle^2\Phi\|
+\|\langle x\rangle\nabla_x\Phi\|<\infty.
\tag{3}
$$

The norms in (3) may be replaced by the sum of the column norms. The ordinary ambient derivative is meant; a child charge norm alone is not substituted for it. Let $\Phi_\oplus$ insert the same column in every identified first-cut copy.

There is a free-center reference connection $C_{\infty,\alpha}$ on the finite label and center-fermion factor, with the inherited child parity retained, such that

$$
\boxed{
\|B(K_\alpha^r\Phi_\oplus-\Phi_\oplus C_{\infty,\alpha})v\|
\le C_\Phi\left(\|L^{-1}v\|+\|\nabla_cv\|\right).
}
\tag{4}
$$

The reference agrees with the actual scalar axis frame at $x=0$ outside a fixed center ball. Inside that ball it has a fixed bounded smooth extension. The constant depends on the fixed rank, floor, column and extension. Equation (4) holds on the center $H^1$ domain. It includes the full ordered-chart transport; it does not assume that different fast sections coincide at a noncommuting child background.

Let $b$ be a finite matrix on the column space and suppose

$$
\mathsf B=\Phi_\oplus b\Phi_\oplus^*
=\mathsf B^*,\qquad
[b,C_{\infty,\alpha}]=0.
\tag{5}
$$

In (5), the reference is understood on the column space, so the condition includes parity compatibility. Then, on the complete exterior canonical product form,

$$
\boxed{
\left|\langle\eta,i[K_\alpha^r,\mathsf B]\eta\rangle\right|
\le C_{\Phi,b}\,\mathfrak q_{\rm can}[\eta].
}
\tag{6}
$$

Here $\mathfrak q_{\rm can}$ contains the nonnegative physical child Hamiltonian and $-\Delta_c/2$ on every copy. The estimate is for the actual connection (1), not only its scalar counterpart. Its application to a full physical current still requires the exact current identity and the remaining extraction terms. No new full-rank compression or point-spectrum theorem is claimed in this note.

## Reference and ground-column eligibility

In the deep $2+1$ region $|x|\le\delta L$, with $\delta>0$ sufficiently small and fixed, all active grouped first cuts separate the same rank-two block from the singleton. Their gap factors are on their plateaus, and their scalar entries equal the axis weights $\omega_e$. This is the exact statement in [the paired first-cut theorem](paired-first-cut-curvature.md), equations (24)–(27). At $x=0$, the full slow background is block-scalar. The exact linear fast-coordinate identification, its positive density factor and the fermionic gauge action identify the central fast vacuum in every active axis. This is the block-scalar specialization of [the intrinsic chart comparison](binary-intrinsic-channel-gluing.md), equations (4)–(6).

An orientation reversal retains its constant ordered-block and Weyl action. The residual child gauge action is already built into the physical child Hilbert space. Constant vacuum phases can be incorporated in the label identification. Any smooth scalar center phase left by the common-section convention is retained in the reference and acts trivially on the child coordinate. Thus the reference connection has only center Clifford coefficients, label coefficients and the conserved child grading. It preserves every fixed parity-homogeneous column. No uniqueness of the child ground state is used.

Both the complete ground column $P_{0,2}$ and the enlarged finite span

$$
\operatorname{Ran}P_{0,2}
+\operatorname{Ran}(h_2 fP_{0,2}),
\qquad f=|x|^2/2,
\tag{7}
$$

obey (3). The complete kernel is finite dimensional. Its full physical moments below nine are proved in [the rank-two reconstruction](binary-rank-two-collar-transfer.md). The ordinary shell graph estimate in [the expanding-child construction](binary-expanding-charge-parametrix.md), equations (5)–(9), assigns cost one to a coordinate and one-half to a momentum or curvature letter. The exact identity $h_2f\Omega=-iA\Omega$ makes the second column in (7) a sum of words of cost at most $3/2$. Consequently $\langle x\rangle^2h_2f\Omega$ has cost at most $7/2$, and $\langle x\rangle\nabla(h_2f\Omega)$ has cost at most three. A position norm weight strictly between $7/2$ and $9/2$ supplies both. The same estimates are uniform on the finite kernel. The dilation and the Hamiltonian preserve fermion parity, so (7) can be organized by parity.

## Actual transport on a center shell

Take $v$ supported where $R<L<2R$, for large $R$. First retain the deep child part by a smooth cutoff supported in $|x|<2\delta R$ and equal to one for $|x|<\delta R$. Use fixed margins in the angular and fast tubes. All overlap maps below are the genuine physical diffeomorphisms on these enlarged tubes.

The exact full-background linear fast-coordinate change is applied before estimating any error. After that identification, the nonlinear transition between two active slices has

$$
h=O(z/R),\qquad
\delta x,\delta c=O(z^2/R),\qquad
\delta z=O(z^3/R^2),
\tag{8}
$$

with uniformly controlled Jacobians. These are [the actual gauge-map bounds](binary-intrinsic-channel-gluing.md), equation (6), and do not invert any child eigenvalue difference. The fast Gaussian has $z=O(R^{-1/2})$ in every fixed moment. Thus the slow shifts in (8) have averaged size $O(R^{-2})$, and the gauge-spin change has size $O(R^{-3/2})$. The half-density, nonlinear fast transformation and their normalization factors are part of the same kernel.

The common section has weighted first slow derivative $O(R^{-1})$ by [the common-band parameter estimate](common-fast-band.md), equations (12)–(13). The path from $(0,c)$ to $(x,c)$ remains in its simple collar when $|x|<2\delta R$: the bound $e_0/\delta_0\le C|x|^4/R^4$ makes its band cutoff identically one after choosing $\delta$ sufficiently small. Integrating the derivative, with any fixed fast oscillator weight, gives

$$
\|\chi_e(x,c)-\chi_e(0,c)\|_{\rm fast,weighted}
\le C|x|/R.
\tag{9}
$$

Any phase change is included in (9), using the phase-sensitive section estimate. The same integration applies to the normalized bosonic precision and the finite fermionic factors after the exact linear identification. Equation (9) compares each actual section to its central section. It does not identify the two noncentral sections with each other.

At the central background the leading kernel, with its density and vacuum normalization, is the identity on the child module times the reference center/label kernel. Inserting the original scalar commutator in (1), the deep-tube error has the following sizes before the $x$ and fast integration:

| Contribution | Kernel size after fast averaging |
| --- | --- |
| Common-section and full-background linear identification change | $C|x|R^{-2}$ |
| Internal derivative of the grouped axis weight | $C|x|R^{-2}$ |
| Center derivative relative to its $x=0$ value | $C|x|^2R^{-3}$ |
| Nonlinear gauge-spin, density and fast-coordinate change | $CR^{-5/2}$ |
| Shift of the child column | $CR^{-3}\nabla_x\Phi$ |
| Shift of the center coefficient | $CR^{-3}\nabla_cv$ |

The scalar entries follow from their dependence on $c_i^2+\|x_i\|^2$ and $L^2+|x|^2$, as in the paired theorem. Their leading center derivative is $O(R^{-1})$. This factor multiplies the $O(|x|/R)$ change in (9), the $O(R^{-3/2})$ spin change, and the $O(R^{-2})$ slow shifts in (8). Derivatives of the smooth deep-child cutoff have size $O(R^{-1})$ on its transition and satisfy the same or better estimates by (3).

For the shift terms, use the integral first-order Taylor formula along the actual coordinate flow. Gaussian Cauchy–Schwarz and the bounded flow Jacobian control the resulting $L^2$ norms. The child derivative acts on the fixed column $\Phi$, whose graph norm is in (3); the center derivative acts on $v$. No derivative of an arbitrary excited child vector is introduced. Multiplication by the output $B$ costs $CR$ in this region. Summing the finite axis overlap cover therefore gives

$$
\|B(K_\alpha^r\Phi_\oplus-\Phi_\oplus C_{\infty,\alpha})v\|_{\rm deep}
\le C_\Phi\left(R^{-1}\|v\|+R^{-2}\|\nabla_cv\|\right).
\tag{10}
$$

Every kernel used in this calculation keeps its original fixed fast gate. Replacing its Gaussian integral by the full fast space adds an exponentially small tail. The auxiliary collars equal one on the scalar support or are retained in a fixed larger sign collar; their central restrictions belong to the reference. Smooth vanishing at inactive axes avoids an ordering-plane extension problem.

## Child tail and weighted assembly

The remaining part of the fixed column obeys, on the shell $L\asymp R$,

$$
\|\mathbf1_{\{|x|>\delta R\}}\Phi\|
\le C A_\Phi R^{-2},
\qquad
\|B\mathbf1_{\{|x|>\delta R\}}\Phi\|
\le C A_\Phi R^{-1}.
\tag{11}
$$

The complete scalar connection has norm at most $C/r$ on the exterior. The original fast gate preserves the total slow radius up to a bounded change, because $r^2=B_{\rm slow}^2+|t|^2$ in every slice. Weighted contraction on both physical legs of $\Gamma$ consequently gives

$$
\|B K_\alpha^r\|\le C.
\tag{12}
$$

This is a weighted bound on the whole exterior coefficient space; it does not restrict the child to its deep tube. Thus the first tail term is bounded using the first estimate in (11) and (12). The reference term is bounded using the second estimate in (11) and $\|C_{\infty,\alpha}\|\le C/R$. Together,

$$
\|B(K_\alpha^r\Phi_\oplus-\Phi_\oplus C_{\infty,\alpha})v\|_{\rm tail}
\le C_\Phi R^{-2}\|v\|.
\tag{13}
$$

Here the notation means the two pieces obtained by splitting the column before the comparison. It does not claim that the connection preserves the child-tail support. That is precisely why (12), rather than a support assertion, is used.

Apply (10)–(13) to a smooth dyadic partition of the center coefficient. The deep outputs have finite overlap in total radius, since their child and center radii are comparable to $R$. The tail outputs need not have finite overlap. Their sum is nevertheless bounded by

$$
\sum_R R^{-2}\|v_R\|
\le C\left(\sum_R R^{-2}\|v_R\|^2\right)^{1/2}
\le C\|L^{-1}v\|.
\tag{14}
$$

The derivative of the dyadic partition contributes $R^{-1}v_R$ and is absorbed by the same right side. A fixed inner center ball is handled by boundedness of the original maps, (3), and $\|v\|_{L\le R_0}\le R_0\|L^{-1}v\|$. This proves (4) on smooth center coefficients and then on $H^1$ by closure. The slow-coordinate Taylor derivative in (10) explains why no derivative-free ambient overlap norm is asserted.

## Finite-rank commutator form

Put $D_\alpha=K_\alpha^r\Phi_\oplus-\Phi_\oplus C_{\infty,\alpha}$. The reference term cancels from the finite-rank commutator in (5), leaving the exact form identity

$$
[K_\alpha^r,\mathsf B]
=D_\alpha b\Phi_\oplus^*
-\Phi_\oplus bD_\alpha^*.
\tag{15}
$$

For $v=b\Phi_\oplus^*\eta$, center differentiation commutes with the fixed column, so $\|\nabla_cv\|\le C_{\Phi,b}\|\nabla_c\eta\|$. The nine-dimensional free Hardy inequality gives

$$
\|L^{-1}w\|\le\frac27\|\nabla_cw\|,
\qquad
\|B^{-1}\eta\|\le\|L^{-1}\eta\|
\le\frac27\|\nabla_c\eta\|.
\tag{16}
$$

The inequality is fiberwise in the entire physical child and label module, and requires no child gap. Pair (15), use (4) with the weight on its output, and then use (16):

$$
\begin{aligned}
|\langle\eta,i[K_\alpha^r,\mathsf B]\eta\rangle|
&\le2\|B^{-1}\eta\|\,\|BD_\alpha b\Phi_\oplus^*\eta\|\\
&\le C_{\Phi,b}\|\nabla_c\eta\|^2
\le2C_{\Phi,b}\mathfrak q_{\rm can}[\eta].
\end{aligned}
\tag{17}
$$

This proves (6). It uses a column comparison and the adjoint in the same paired form; no unproved $L^2$ ground-output row estimate is required. Both full covariance and all finite-label cross terms survive.

## Retained root core

The radial collar is not omitted from the physical application. Extend $\mathsf B$ by zero on the root core and extend the reference connection by zero there. The actual core-to-exterior connection block is

$$
K_{0c,\alpha}=\Gamma_0\bigl([Q_\alpha,a_0]r_c-a_0[Q_\alpha,r_c]\bigr)\Gamma_c^*,
\tag{18}
$$

with $\Gamma_0$ the identity core extraction in the common-frame convention. Its physical support has $r\le C R_0$, where $R_0$ is the fixed root floor. The actual fast gate implies $|c|\le C R_0$ on its exterior input. Hence the additional column satisfies

$$
\|\langle r\rangle K_{0f,\alpha}\Phi_\oplus v\|
\le C_{R_0,\Phi}\|\mathbf1_{\{L\le C R_0\}}v\|
\le C'_{R_0,\Phi}\|L^{-1}v\|.
\tag{19}
$$

Thus the weighted column comparison itself includes this core row, with the physical radius on that row. Its pairing is estimated separately in a full physical argument. Equation (17) uses free-center Hardy only on the exterior and does not assign a free-center factor to the retained core. On an actual shrinking physical spectral interval, the already proved compact-core estimate supplies the required additional small factor. In particular, a fixed-radius physical cutoff has norm $O(E^{3/4})$ by the accepted weighted Hardy estimate at exponent $3/2$. The exact analysis map and the bounded core/exterior connection preserve that estimate. Neither (18) nor its adjoint is identified with a free reference term.

The exact own-unit entry was read in full. The Markdown style skill is applied. The argument uses accepted own-unit physical coordinate, common-band and ordinary graph estimates at their stated fixed-rank scope. No external input, numerical experiment, other research unit, forum or AGENTS2.md was used. This is a new batch-79 derivation, pending independent review. It supplies an energy-order connection commutator interface and does not decide the original increasing-rank finite-mass point-spectrum question.
