# SU(4) complementary source return

Date: 2026-10-20. Batch: 066. Status: exact completion of the interface source to the strict product reference, its reflected whole-column return identities, and the cancellation of a linear amplitude in the local coherent penalty. The global physical atlas is kept distinct from its product direct sum. The flat consistency calculation identifies a critical commutator that completion alone does not remove. The unit [entry](../ENTRY.md) was reread in full. These deductions await independent review.

## Complete source

Let the coarse and fine source maps have the same complete source space after the actual source subdivisions and completions:

$$
C_3:\mathscr S\longrightarrow\mathscr H_c,\qquad
C_f:\mathscr S\longrightarrow\mathscr H_f.
\tag{1}
$$

Use the original commuting self-adjoint source multipliers \(c,s\), with \(c^2+s^2=1\). Do not move either multiplier through a physical source map. Define

$$
K=\binom{-C_3s}{C_fc},\qquad
J=\binom{C_3c}{C_fs},\qquad
L_{\rm int}=L_{\rm diag}+KK^*,
\quad
L_{\rm diag}=\operatorname{diag}(H_3+T_y,L_f).
\tag{2}
$$

The matrix
\[
\begin{pmatrix}-s&c\\c&s\end{pmatrix}
\]
is unitary. Therefore

$$
\boxed{
KK^*+JJ^*
=\operatorname{diag}(C_3C_3^*,C_fC_f^*),\qquad
B:=L_{\rm int}+JJ^*
=\operatorname{diag}(h_3+T_y,L_f+C_fC_f^*).
}
\tag{3}
$$

Here \(h_3=H_3+C_3C_3^*\) contains the actual recursive child penalty and its finite \(W_3\) source. The equality is an equality of the original closed forms and of the associated bounded-perturbation operators. It does not require a physical scalar path partition.

On unused source coordinates take \(C_f=0,s=0,c=1\). Then \(K=0\) and \(J=(C_3,0)^T\); these coordinates restore the complete coarse reference. They are not erased from the source Gram. If \(G_3=C_3^*C_3\) and \(G_f=C_f^*C_f\), the full Gram is

$$
[K\ J]^*[K\ J]
=
\begin{pmatrix}
sG_3s+cG_fc&-sG_3c+cG_fs\\
-cG_3s+sG_fc&cG_3c+sG_fs
\end{pmatrix}.
\tag{4}
$$

In particular a leaf–\(W_3\) entry can survive between active and unused coordinates.

For the original full positive band, \(C_f=\sqrt\gamma\,\iota_+\otimes1\) gives \(L_f+C_fC_f^*=h_2+T_{18}\). On one selected complete eigenspace it is \(e+\gamma+T_{18}\). For a \(22\) row the original source \(\sqrt\gamma[\iota\otimes1,1\otimes\iota]\) gives \(\gamma(P_1+P_2)\), hence \(2\gamma\) on the double-positive sector. The complete-product strict reference estimates are exactly those in [inherited threshold reference](su4-inherited-threshold-reference.md), equations (18)–(21). A source restricted to one eigenvalue does not regularize unrelated point thresholds of an unrestricted fine block.

## Preserved completion

Source enlargement must preserve the original interface. Let \(Q:\widetilde{\mathscr S}\to\mathscr S\) be a coisometry and \(P=Q^*Q\). The transported weights are

$$
\widetilde c=Q^*cQ+(1-P),\qquad
\widetilde s=Q^*sQ.
\tag{5}
$$

They satisfy
\[
\widetilde c^2+\widetilde s^2=1,\quad
[\widetilde c,\widetilde s]=0,\quad
Q\widetilde c=cQ,\quad Q\widetilde s=sQ.
\]
With \(\widetilde C_i=C_iQ\), one consequently has \(\widetilde K=KQ\) and \(\widetilde J=JQ\). Both penalties in (3) are individually preserved. The new kernel coordinates have \(c=1,s=0\), as required for an identity return block.

Pulling back only \(Q^*cQ,Q^*sQ\) would leave squared sum \(P\). Choosing unrelated new scalar weights can preserve the completed total penalty while changing the original \(KK^*\). More explicitly, for \(E_c=Q\widehat c-cQ\) and \(E_s=Q\widehat s-sQ\),
\[
\widehat K=KQ+\binom{-C_3E_s}{C_fE_c}.
\]
Its cross terms and square are actual changes unless these discrepancies vanish.

For the full product atlas put \(C_{\rm at}=\bigoplus_a C_a\). The finite original source subdivisions and rotations of [coisometric return reduction](su4-coisometric-return-reduction.md) give a single global coisometry when all their output columns are retained. If its columns are split as

$$
[K_{\rm at}\ J_{\rm at}]=C_{\rm at}\mathcal U,\qquad
\mathcal U\mathcal U^*=1,
\tag{6}
$$

then their sum of penalties is exactly \(C_{\rm at}C_{\rm at}^*\). This is a statement about that global source bookkeeping. It cannot be obtained by independently completing pairs which reuse a source row: the columns
\[
2^{-1/2}(-1,1,0)^T,\qquad
2^{-1/2}(0,-1,1)^T
\]
give \(ZZ^*\) with largest eigenvalue \(3/2\), so they admit no positive complement to one identity penalty per row. A prescribed contraction \(Z\) does admit \(K=C_{\rm at}Z\), \(J=C_{\rm at}(1-ZZ^*)^{1/2}\), but this formula preserves the intended interface only when \(Z\) is its actual global contraction.

Let \(S=[I_a]\) be the original physical atlas synthesis, with all physical cuts. After synthesis, (6) becomes

$$
K_{\rm phys}K_{\rm phys}^*+J_{\rm phys}J_{\rm phys}^*
=S\,\operatorname{diag}(C_aC_a^*)\,S^*.
\tag{7}
$$

This is the existing recursive physical penalty. Its source Gram retains \(S^*S\). Equation (7) is not a unitary diagonalization of \(H_4\), and the separate finite parent border stays present. The strict product reference in (3) therefore does not by itself establish a new physical limiting absorption principle.

## Product return

Let \(R_B(z)=(B-z)^{-1}\), and put

$$
M_J(z)=1-J^*R_B(z)J.
\tag{8}
$$

In the pair case, with the complete coarse and fine return factors \(M_3,M_f\), the exact formula is

$$
M_J=cM_3c+sM_fs.
\tag{9}
$$

The exterior multipliers keep their order. They need not commute with either return. The usual nonreal identity
\[
(L_{\rm int}-z)^{-1}
=R_B+R_BJ M_J^{-1}J^*R_B
\]
does not prove invertibility of \(M_J\) at a threshold. Its selected, possibly bordered, realization is the actual coupled construction in [coupled interface Fredholm family](su4-coupled-interface-fredholm.md).

## Whole physical column

Keep a physical source synthesis \(I\), a dressed column \(D(z)\), and their actual asymmetric identity

$$
(H_4-z)D(z)=I(L_{\rm diag}-z)+F(z).
\tag{10}
$$

Every raw cutoff commutator remains in \(F\) unless its common-frame cancellation has been performed. Set

$$
A=IJ,\quad E=IK,\quad
K_A=H_4+AA^*,\quad R_A=(K_A-z)^{-1},
\quad M_A=1-A^*R_AA,
\tag{11}
$$

and retain the complete discrepancies

$$
G_D=A^*D-J^*,\qquad
\Omega=F-EK^*.
\tag{12}
$$

Using \(B=L_{\rm diag}+KK^*+JJ^*\) gives

$$
\boxed{
(K_A-z)D=I(B-z)+\Omega+A G_D.
}
\tag{13}
$$

Thus, with \(Q_B=R_BJ\) and \(T_B=1+G_DQ_B\),

$$
\boxed{
\begin{aligned}
M_AT_B&=M_J+A^*R_A\Omega Q_B,\\
R_AAT_B&=D Q_B-R_A\Omega Q_B.
\end{aligned}
}
\tag{14}
$$

These identities are exact before passing to a boundary and require no inverse of \(T_B\). Reflection is \(X^\sharp(z)=X(\bar z)^*\); every resolvent and discrepancy in (14) retains this reflection.

An equivalent augmented equation is

$$
(B-z)f=Jg,\qquad
g-J^*f+A^*R_A\Omega f=0.
\tag{15}
$$

It reconstructs
\[
a=g+G_Df,\qquad u=Df-R_A\Omega f.
\]
Then \(u=R_AAa\), \(a=A^*u\), and \((H_4-z)u=0\). Establishing a one-to-one correspondence requires the actual synthesis and range controls: the displayed algebra alone does not rule out a zero reconstruction or prove that every physical null vector has such an \(f\).

For a reflected form version, write \(L=L_{\rm int}\), so (10) is also
\[
(H_4-z)D=I(L-z)+\Omega.
\]
Suppose the actual cut Gram satisfies \(I^*D=D^\sharp I=\Gamma\), and use \(Q_L=(L-z)^{-1}J\) on its admitted source range. Then

$$
\begin{aligned}
\widehat T&=1+A^*D Q_L,\\
M_A\widehat T&=1+A^*R_A\Omega Q_L,\\
R_AA\widehat T&=D Q_L-R_A\Omega Q_L,
\end{aligned}
\tag{16}
$$

and

$$
\boxed{
\widehat T^\sharp M_A\widehat T
=1+Q_L^\sharp
\bigl[\Gamma(L-z)+D^\sharp\Omega-\Omega^\sharp R_A\Omega\bigr]
Q_L.
}
\tag{17}
$$

The exact reflected Gram identity is

$$
D^\sharp\Omega-\Omega^\sharp D=[L,\Gamma].
\tag{18}
$$

It makes the local form \(\Gamma(L-z)+D^\sharp\Omega=D^\sharp(H_4-z)D\) reflected symmetric. No differentiated Gram or source cross term is deleted. Equations (16)–(18) apply first on a nonreal graph core; they do not declare arbitrary products of critical boundary inverses bounded on a negatively weighted space.

## Actual discrepancy slot

For the selected finite leaf use the whole-support maps \(U,U_d\) of [whole fine leaf extension](su4-whole-fine-leaf-extension.md), retaining \(U^*U_d=1\), the original weights, and all inverse tails. Write

$$
\delta=C_3s-UsC_f,\qquad
K=K_{\rm i}+\kappa,\qquad
K_{\rm i}=\binom{-UsC_f}{cC_f},
\quad \kappa=\binom{-\delta}{0}.
\tag{19}
$$

The contribution in (12) is exactly

$$
\Omega
=F-I K_{\rm i}K_{\rm i}^*
-I\bigl(\kappa K_{\rm i}^*+K_{\rm i}\kappa^*+\kappa\kappa^*\bigr).
\tag{20}
$$

This displays both linear original-amplitude terms and their square. The \(J\) in \(G_D\) also remains the original \(J\); its full Gram is not independently normalized.

Equivalently, under the actual reflected congruence \(\mathcal W(z)\), the transformed interface column is \(K_0+\varepsilon_z\), where

$$
K_0=\binom0{C_f},\qquad
\varepsilon_z=\mathcal W(\bar z)^*\binom{-\delta}{0}.
\tag{21}
$$

The exact penalty is
\[
K_0K_0^*+\varepsilon_zK_0^*
+K_0\varepsilon_{\bar z}^*
+\varepsilon_z\varepsilon_{\bar z}^*.
\]
These are the compact mixed-space terms of [mixed source discrepancy](su4-mixed-source-discrepancy.md). Completing the source transforms \(J\) to \(\mathcal W(\bar z)^*J\) at the same time; it is not legitimate to replace that transformed column by its ideal finite-leaf part while retaining (3). In particular the unused deep-child source is not a decaying error.

The improved kernel weight supplied by [conic kernel weight](su4-conic-kernel-weight.md) and [kernel weight stability](su4-kernel-weight-stability.md) is useful but does not make every individual geometric discrepancy a regular source of weight greater than one. The arbitrary-form geometric extraction gains \(3/2\), so an input of weight \(-1+\alpha\) yields only \(1/2+\alpha\). Its reflected retained compression, or its exact coherent cancellation, is essential.

## Coherent local square

There is a stronger exact identity for the coherent pair column

$$
D_{\rm coh}(z)=\binom{U_d(z)c}{s}.
\tag{22}
$$

On the selected leaf \(C_f=\sqrt\gamma\) commutes with \(c,s\). Equation \(U^*U_d=1\) gives

$$
\boxed{
K^*D_{\rm coh}(z)
=-\delta^*U_d(z)c.
}
\tag{23}
$$

Indeed the two ideal terms are \(-C_fsc\) and \(cC_fs\), which cancel exactly. The formula uses the original \(\delta\), without division by \(s\) and without introducing a new coarse discrepancy on the deep plateau.

Put \(a_z=U_d(\bar z)^*\delta\). Then

$$
\boxed{
D_{\rm coh}^\sharp(L_{\rm int}-z)D_{\rm coh}
=D_{\rm coh}^\sharp(L_{\rm diag}-z)D_{\rm coh}
+c\,a_z a_{\bar z}^*c.
}
\tag{24}
$$

Thus there is no linear original amplitude in this local coherent penalty. After genuine full-fast elimination, the coherent entry of the retained penalty is

$$
c\,a_zM_d(z)^{-1}a_{\bar z}^*c,\qquad
M_d=1+d^*R_{\rm f}d,\quad d=Q_{\rm f}\delta.
\tag{25}
$$

This is exactly the coherent entry of the retained source vector \((-ca_z,C_f+sa_z)^T\) in [interface fast factorization](su4-interface-fast-factorization.md). Its off-diagonal entries, including the linear amplitude coupled to the massive slot, remain present. Equation (25) uses the genuine full fast complement, not the complement of a finite child eigenspace.

The fixed-energy retained estimate there gives \(a_z\) gain three for the normalized mean/phase-aligned geometry and gain two for the original scalar amplitude. The \(V^\sharp d\) term in \(a_z\) and the exact \(M_d^{-1}\) are retained. Consequently (24)–(25) have at least gain four for the amplitude square in the admitted reflected form placement. This conclusion does not require the original scalar amplitude itself to gain more than two.

For an opening \(f\) of weight \(-1+\alpha\), \(\alpha>0\), the actual retained linear source \(a_{\bar z}^*cf\) has amplitude weight \(1+\alpha\) and normalized geometric weight \(2+\alpha\), in those fixed-energy placements. Multiplying by the original bounded source map \(K\), on the same supported collar with its admitted weight equivalence, therefore gives a regular source of weight greater than one. This is a usable source for radiation-free division once its exact optical pairing has been proved. It is not the unsupported estimate obtained by applying the arbitrary-form \(3/2\) extraction directly to the opening field.

The global algebraic version is also precise. Let \([W\ Z]\) be the original orthogonal or coisometric source splitting, with \(Z^*W=0\), and \(K=C_{\rm at}Z\). For an actual coherent dressed column define

$$
\mathcal E_D=C_{\rm at}^*D_{\rm coh}-W C_f^*.
\tag{26}
$$

Then

$$
K^*D_{\rm coh}=Z^*\mathcal E_D,\qquad
D_{\rm coh}^\sharp KK^*D_{\rm coh}
=(Z^*\mathcal E_D)^\sharp(Z^*\mathcal E_D).
\tag{27}
$$

Every original overlap is contained in \(\mathcal E_D\). Equations (26)–(27) state the actual global criterion; they do not prove its weighted estimate for an unspecified network or allow a separate pairwise rotation to replace the original \(W,Z\).

## Flat consistency

Completion alone leaves a critical source even when there is no geometric discrepancy. Take a flat physical model \(H=T\), a constant isometry \(I_0\), and

$$
I=D=I_0[c,s],\quad
J=\sqrt\gamma\binom c s,\quad
K=\sqrt\gamma\binom{-s}c.
\tag{28}
$$

Here \(L_{\rm diag}=\operatorname{diag}(T,T)\), \(A=\sqrt\gamma I_0\), \(E=IK=0\), and \(G_D=0\). Nevertheless

$$
\Omega=F=I_0([T,c],[T,s])
\tag{29}
$$

has a first-order conic commutator. The exact identity (14) reads

$$
M_A=M_J+A^*R_AF R_BJ,\qquad
M_A=\frac{T-z}{T+\gamma-z},
\quad
M_J=cM_Ac+sM_As.
\tag{30}
$$

Its correction is real and necessary even when \(\delta=0\). It is not a short-range remainder merely because the completed product reference is regular.

The coherent physical column is instead
\[
D\binom c s=I_0(c^2+s^2)=I_0.
\]
Its common commutator cancels. This is why a vector of independent product paths cannot be identified with the physically assembled coherent column.

More generally, on an admitted common fine collar suppose
\[
(H_4-z)D_p=I_p(h-z)+F_p,\qquad
p_p=w_p^2,\quad \sum_pp_p=1.
\]
Then the actual coherent columns
\[
D_{\rm c}=\sum_pD_pp_p,\qquad
I_{\rm c}=\sum_pI_pp_p
\]
obey

$$
\boxed{
(H_4-z)D_{\rm c}
=I_{\rm c}(h-z)
+\sum_pF_pp_p
+\sum_p(I_p-I_0)[h,p_p].
}
\tag{31}
$$

The removed term is precisely \(I_0[h,\sum_pp_p]=0\). The section difference supplies \(3/2\) powers and the scalar derivative supplies one, giving the admitted \(5/2\) source for the last term. This is the coherent cancellation needed by (17), not a consequence of (3).

The original physical source is still \(\sum_p\Theta_pI_pw_p\). Its discrepancy from \(I_{\rm c}\) is the exact equation (25) of [mixed source discrepancy](su4-mixed-source-discrepancy.md), including the omitted-terminal deficit \(D_\ell\). The stronger gain-three aggregate statement holds on the original physical fine atlas where that deficit has its proved rapid finite-leaf tail. It does not follow from an abstract relative-cone condition at a different fine collision.

There is an algebraic description of the critical correction in a scalar common-center network. For a real normalized incidence column \(W\), put \(P=WW^*\) and \(\Gamma_{\rm par}=[P,dP]\). Then \(\Gamma_{\rm par}^*=-\Gamma_{\rm par}\), \(dP+[\Gamma_{\rm par},P]=0\), and \((d+\Gamma_{\rm par})W=0\). The covariant kinetic form of \(d+\Gamma_{\rm par}\), plus \(\gamma(1-P)\), therefore restricts to the exact free kinetic form on \(Wf\). Its correction to the ordinary diagonal kinetic operator contains the critical orders \(R^{-1}\nabla\) and \(R^{-2}\). Merely choosing this connection does not realize it through the original physical synthesis or through a complete coarse child. The unresolved analytic requirement is that exact physical realization with the admitted \(5/2\) remainder.

On a deep \(31\) piece the whole \(H_3+T_y\) remains the product Hamiltonian. Equation (31) cannot replace it by one finite \(e+T_{18}\) block. A global reflected return therefore still requires the original network to connect the common fine cancellation to those complete-child pieces, with its actual full Gram, differential source, unused source coordinates, fast metric, and finite border. The results above provide exact identities and the retained source gain needed for that construction; they do not identify its remaining kernel with an unweighted physical eigenvector on their own.
