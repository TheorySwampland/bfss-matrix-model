# Thermal CAR recovery

The linear CAR map has an exactly quantized nonzero Gram spectrum. It can therefore be normalized on its image with a polynomial conditioning bound. Completing that partial recovery by an arbitrary isometry on the missed component gives a genuine channel into the singlet sector, with only \(d+16\) environment labels. Its free-energy cost is controlled by the actual adjoint Gibbs state's missed energy and thermal energy-transfer error; no lower frame bound on the entire adjoint sector is required.

There are two useful forms. Regularized least squares adds at most \(240n\) to the unresolved energy. Partial-polar normalization, combined with the actual Majorana commutator bound, gives an unconditional energy-transfer allowance \(5040\sqrt2\,n\sqrt d\), already subleading for planar pressure at source \(a=u/n\). The remaining state-dependent quantity is the Gibbs-weighted energy outside the CAR image. No bound making that quantity small is asserted here.

The [entry](../ENTRY.md) was reread in full. The source conventions and single-Majorana isometries are those of [charged creation comparison](charged-creation-comparison.md#useful-thermal-comparison-in-the-opposite-direction). The free-character dimension inequality and the operator estimate \(0\le C\le240nd\) are recorded in [effective charge bound](effective-charge-edge.md). The constructions and inequalities below are finite-dimensional exact deductions awaiting independent review.

## CAR Gram

Write \(d=n^2-1\), and let \(A_0\), \(A_{\rm ad}\) be the singlet and adjoint multiplicity spaces of the actual sixteen-flavor Clifford module. Use \(\{\psi_{\alpha b},\psi_{\beta c}\}=\delta_{\alpha\beta}\delta_{bc}\), and let

\[
S_\alpha:A_0\longrightarrow A_{\rm ad},\qquad 1\le\alpha\le16,
\]

be the normalized Majorana isometries. Equivalently, in the invariant-tensor realization of the adjoint multiplicity space,

\[
S_\alpha\phi=\sqrt{\frac2d}\sum_b e_b\otimes\psi_{\alpha b}\phi.
\tag{1}
\]

Define the collective Hermitian flavor generators

\[
L_{\alpha\beta}=i\sum_b\psi_{\alpha b}\psi_{\beta b}
\quad(\alpha<\beta),\qquad L_{\beta\alpha}=-L_{\alpha\beta},
\]

restricted to \(A_0\). Gauge covariance and the CAR give the full operator Gram, including its off-diagonal entries:

\[
\boxed{
S_\alpha^\dagger S_\beta
=\delta_{\alpha\beta}1-\frac{2i}{d}L_{\alpha\beta},
\qquad L_{\alpha\alpha}=0.
}
\tag{2}
\]

For example, the color-index contraction in (1) is \((2/d)\sum_b\psi_{\alpha b}\psi_{\beta b}\). Its diagonal is one, and its off-diagonal is \(-2iL_{\alpha\beta}/d\). The flavor generators preserve singlets, so no missing compression occurs in this formula.

Let \(S:\mathbb C^{16}\otimes A_0\to A_{\rm ad}\) send \(e_\alpha\otimes\phi\) to \(S_\alpha\phi\). In the vector representation of \(\mathfrak{so}(16)\), choose Hermitian generators \(t_{\alpha\beta}\) whose \((\alpha,\beta)\) entry is \(i\) and \((\beta,\alpha)\) entry is \(-i\). Their vector Casimir is \(15\). Put

\[
\mathcal C_{16}=\sum_{\alpha<\beta}L_{\alpha\beta}^2,
\qquad
\mathcal C_{\rm tot}=\sum_{\alpha<\beta}
(t_{\alpha\beta}\otimes1+1\otimes L_{\alpha\beta})^2.
\]

The CAR map is flavor equivariant. Expanding the total Casimir in (2) gives

\[
\boxed{
S^\dagger S
=\frac{d+15+1\otimes\mathcal C_{16}-\mathcal C_{\rm tot}}d.
}
\tag{3}
\]

The two Casimirs on the right commute. In this normalization every \(\operatorname{Spin}(16)\) Casimir is an integer: for a dominant highest weight \(\lambda\),

\[
c(\lambda)=\sum_{j=1}^8\lambda_j\bigl(\lambda_j+2(8-j)\bigr)\in\mathbb Z.
\tag{4}
\]

The coordinates are either all integral or all half-integral. In the latter case the eight squared half-integer terms have integral sum, and the remaining terms are integral as well. Positivity of the Gram matrix and (3) therefore imply

\[
S^\dagger S\ge\frac1d\,1_{S^\dagger S>0}.
\tag{5}
\]

Use the reverse contraction frame

\[
B=\frac14\begin{pmatrix}S_1^\dagger\\ \vdots\\ S_{16}^\dagger\end{pmatrix}
:A_{\rm ad}\longrightarrow A_0\otimes\mathbb C^{16},
\qquad A=B^\dagger B,
\qquad P=1_{A>0}.
\tag{6}
\]

Every \(S_\alpha\) is an isometry, so \(A\le1\). The nonzero spectra of \(S^\dagger S\) and \(SS^\dagger\) agree, giving

\[
\boxed{\frac1{16d}P\le A\le P.}
\tag{7}
\]

This bounds conditioning on the actual CAR image. It makes no claim that \(P=1\).

## Complete least-squares map

The free-character comparison gives \(\dim A_{\rm ad}\le d\dim A_0\). Choose any isometry

\[
V:A_{\rm ad}\longrightarrow A_0\otimes\mathbb C^d.
\tag{8}
\]

No energy property of this fallback map is assumed. For \(\tau>0\), define

\[
T_\tau=B(A+\tau)^{-1/2},
\qquad M_\tau=T_\tau^\dagger T_\tau=A(A+\tau)^{-1},
\qquad R_\tau=\sqrt{1-M_\tau}.
\]

Then

\[
\boxed{
W_\tau=T_\tau\oplus V R_\tau
:A_{\rm ad}\longrightarrow A_0\otimes\mathbb C^{16+d},
\qquad W_\tau^\dagger W_\tau=1.
}
\tag{9}
\]

The exact identity follows from \(V^\dagger V=1\). A Gram kernel causes no loss of trace preservation: it is included in the fallback branch. Tracing out the carrier after \(W_\tau\) defines a channel into singlets.

Let

\[
\rho=\frac{e^{aC_{\rm ad}}}{\mathcal Z_{\rm ad}(a)},
\qquad a\ge0,
\qquad D=C_0\otimes1_{16},
\]

and set

\[
\begin{aligned}
p_\tau&=\operatorname{Tr}\rho M_\tau,\\
E_\tau&=\operatorname{Tr}\rho C_{\rm ad}\,\tau(A+\tau)^{-1},\\
\Omega_\tau&=T_\tau C_{\rm ad}-D T_\tau,\\
\epsilon_\tau^2&=\operatorname{Tr}\rho\,\Omega_\tau^\dagger\Omega_\tau.
\end{aligned}
\tag{10}
\]

These are evaluated in the actual adjoint Gibbs state of the full nine-direction \(C\). No reference-state variance or finite-source concentration assertion enters.

Since \(\rho\) commutes with \(C_{\rm ad}\), \(\rho C_{\rm ad}\) is positive. Consequently \(E_\tau\ge0\), although neither \(A\) nor its support need commute with \(C_{\rm ad}\). Direct expansion gives the exact energy loss

\[
\begin{aligned}
\operatorname{Tr}\rho\bigl[
C_{\rm ad}-W_\tau^\dagger(C_0\otimes1_{16+d})W_\tau\bigr]
={}&E_\tau+\Re\operatorname{Tr}\rho T_\tau^\dagger\Omega_\tau\\
&-\operatorname{Tr}\rho R_\tau V^\dagger(C_0\otimes1_d)V R_\tau.
\end{aligned}
\tag{11}
\]

The final term is nonpositive in (11), because \(C_0\ge0\). Hilbert–Schmidt Cauchy–Schwarz gives

\[
\left|\operatorname{Tr}\rho T_\tau^\dagger\Omega_\tau\right|
\le\sqrt{p_\tau}\,\epsilon_\tau.
\]

Thus

\[
\boxed{
\operatorname{Tr}\rho\bigl[
C_{\rm ad}-W_\tau^\dagger(C_0\otimes1)W_\tau\bigr]
\le E_\tau+\sqrt{p_\tau}\,\epsilon_\tau.
}
\tag{12}
\]

For clarity, the commutation used in deriving (11) is only \([\rho,C_{\rm ad}]=0\): it converts \(\operatorname{Tr}\rho M_\tau C_{\rm ad}\) to \(\operatorname{Tr}\rho C_{\rm ad}M_\tau\). No commutation of the frame with the energy is imposed.

The isometric image \(W_\tau\rho W_\tau^\dagger\) has entropy \(S(\rho)\). Its singlet marginal has entropy at least \(S(\rho)-\log(d+16)\), by subadditivity and the carrier dimension. Gibbs variation on \(A_0\), followed by (12), proves

\[
\boxed{
\log\frac{\mathcal Z_{\rm ad}(a)}{\mathcal Z_0(a)}
\le\log(d+16)+a\bigl[E_\tau+\sqrt{p_\tau}\,\epsilon_\tau\bigr].
}
\tag{13}
\]

## Regularization allowance

Define the actual missed energy

\[
E_{\rm miss}=\operatorname{Tr}\rho C_{\rm ad}(1-P)\ge0.
\tag{14}
\]

Choose \(\tau=1/(16d^2)\). Equation (7) gives the operator inequality

\[
\tau(A+\tau)^{-1}
\le(1-P)+\frac1{d+1}P.
\]

Taking its trace against the positive operator \(\rho C_{\rm ad}\) is legitimate without any frame-energy commutation. Since \(C_{\rm ad}\le240nd\),

\[
\boxed{
E_\tau
\le E_{\rm miss}+\frac{\operatorname{Tr}\rho C_{\rm ad}P}{d+1}
\le E_{\rm miss}+240n.
}
\tag{15}
\]

In particular,

\[
\log\frac{\mathcal Z_{\rm ad}(a)}{\mathcal Z_0(a)}
\le\log(d+16)+a\bigl[E_{\rm miss}+240n+\sqrt{p_\tau}\,\epsilon_\tau\bigr].
\tag{16}
\]

At \(a=u/n\), regularization itself contributes at most \(240u\). The carrier entropy is \(O(\log n)\). The two remaining quantities are actual Gibbs-weighted missed energy and energy transfer, rather than a worst Gram eigenvalue.

## Partial-polar energy bound

A useful alternative dispenses with regularization. The following elementary lemma includes kernels.

Let \(B:\mathcal H\to\mathcal K\) be a finite-dimensional map with every nonzero singular value at least \(\sigma>0\), and let \(B=U|B|\) be its partial polar decomposition. For self-adjoint \(C\) on \(\mathcal H\) and \(D\) on \(\mathcal K\),

\[
\boxed{
\|UC-DU\|\le\frac2\sigma\|BC-DB\|.
}
\tag{17}
\]

To prove it, decompose the domain into \(P=U^\dagger U\) and its kernel, and the codomain into \(Q=UU^\dagger\) and its orthogonal complement. Identify \(Q\mathcal K\) with \(P\mathcal H\) using \(U\), and write \(H=|B||_{P\mathcal H}\ge\sigma\). Put \(F=BC-DB\). The active-active block of \(UC-DU\) is \(X=C_{PP}-U^\dagger DU\), and satisfies

\[
HX+XH=F_{11}+F_{11}^\dagger.
\]

The integral solution of this Sylvester equation gives \(\|X\|\le\|F\|/\sigma\). Each of the two active-kernel blocks is bounded by \(\|F\|/\sigma\) after multiplying its corresponding block of \(F\) by \(H^{-1}\). The kernel-kernel block vanishes. The block-diagonal part and the off-diagonal part consequently each have norm at most \(\|F\|/\sigma\), proving (17).

Apply this to (6). Equation (7) gives \(\sigma\ge1/(4\sqrt d)\). The complete partial-polar map is

\[
W=U\oplus V(1-P),\qquad W^\dagger W=1.
\]

The same proof as (11)–(13), now with \(T=U\) and \(M=P\), yields

\[
\boxed{
\log\frac{\mathcal Z_{\rm ad}(a)}{\mathcal Z_0(a)}
\le\log(d+16)
+a\left[E_{\rm miss}+8\sqrt d\,
\|BC_{\rm ad}-(C_0\otimes1)B\|\right].
}
\tag{18}
\]

This is an unconditional reduction to the raw CAR energy-transfer norm and one thermal missed-energy observable. It avoids a lower frame bound outside the CAR image.

### Actual energy-transfer bound

The [spectral-band calculation](thermal-energy-frame.md) proves, for every normalized real Majorana combination \(\gamma(v)\),

\[
\|[C,\gamma(v)]\|\le b_n:=630\sqrt2\,n.
\tag{19}
\]

That proof uses the exact spectral-band inequality \(\|[A,T]\|\le D\|T\|\), the adjoint transition bands of the half and full gauge Casimirs, and the nine actual BFSS gamma directions. It is an operator estimate for the full \(C\), independent of the Gibbs source.

Let \(R_\alpha=C_{\rm ad}S_\alpha-S_\alpha C_0\), and put \(\gamma_{\alpha b}=\sqrt2\psi_{\alpha b}\). A Majorana applied to a singlet lies entirely in the adjoint sector. Gauge covariance identifies each of its \(d\) color components with the same multiplicity-space map \(R_\alpha\). Consequently

\[
R_\alpha^\dagger R_\alpha
=\frac1d\sum_b P_0[C,\gamma_{\alpha b}]^\dagger
[C,\gamma_{\alpha b}]P_0
\le b_n^2\,1_{A_0}.
\tag{20}
\]

The reverse frame in (6) satisfies

\[
BC_{\rm ad}-(C_0\otimes1)B
=\frac14\begin{pmatrix}R_1^\dagger\\ \vdots\\ R_{16}^\dagger\end{pmatrix},
\]

and hence

\[
\|BC_{\rm ad}-(C_0\otimes1)B\|
\le b_n.
\tag{21}
\]

Combining (18) and (21) proves the explicit implication

\[
\boxed{
\log\frac{\mathcal Z_{\rm ad}(a)}{\mathcal Z_0(a)}
\le\log(d+16)
+a\left[E_{\rm miss}+5040\sqrt2\,n\sqrt d\right].
}
\tag{22}
\]

At \(a=u/n\), the second term in brackets contributes \(5040\sqrt2\,u\sqrt d=O(un)\). Thus the single sufficient state-dependent condition \(E_{\rm miss}=o(n^3)\) gives an \(o(n^2)\) upper pressure difference. The established reverse CAR trace inequality supplies the corresponding lower comparison. Equation (22) is unconditional; it does not establish the missed-energy condition.

For this linear frame, that condition already fails at zero source. Its image has rank at most \(16m_0\), whereas \(m_{\rm ad}/m_0=\Theta(n^2)\). Therefore

\[
\operatorname{Tr}\rho_0 C_{\rm ad}P
\le240nd\,\frac{16m_0}{m_{\rm ad}}=O(n).
\]

The exact free adjoint mean is \((192/5)nd-6n/5\), so

\[
\boxed{E_{\rm miss}(0)=\frac{192}{5}nd+O(n)=\Theta(n^3).}
\tag{23}
\]

Thus the sufficient missed-energy condition is not uniform down to zero source. The [energy-bin criterion](thermal-energy-frame.md#actual-gibbs-frame-criterion) instead needs only a sufficient retained Gibbs fraction; the free CAR fraction \(\Theta(n^{-2})\) meets its capture scale.

## Scope

The construction uses the actual adjoint Gibbs state and is valid at every finite source. It neither replaces that state by a free or flavor-averaged density nor assumes that its finite-source variance is controlled by a zero-source calculation. The fallback channel is explicit up to an arbitrary finite-dimensional isometry whose existence follows from the known dimension inequality; no energy advantage is attributed to that isometry. The new bounds are polynomial conditioning on the CAR image, the rank-linear regularization allowance, and the partial-polar energy-transfer estimate. Thermal coverage of the CAR image remains the BFSS-specific input needed to turn the criterion into a full charge comparison.
