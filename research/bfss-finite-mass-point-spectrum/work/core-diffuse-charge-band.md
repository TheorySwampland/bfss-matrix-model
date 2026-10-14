# Actual diffuse charge band and form regularization

## Result

Every real polarization of the actual constraint charge has a nonzero component in one common energy interval of order $h$, provided the original diffuse observation is nonvanishing. A compact radial Clifford witness proves this even though the unregularized charge image has no established form-energy bound.

Applying the resolvent of the same actual Hamiltonian gives a nonvanishing charge row with bounded form energy, retained joint constraint and a controlled energy tail. Its complete real spectral Gram is determined by one common constraint image. This closes a regularized physical charge branch without treating its sixteen entries as independent copies of the input space.

Keep the actual observation and descendants from the [transverse-control theorem](core-diffuse-transverse-control.md):

$$
\begin{gathered}
h=(N^2-1)^{-1},\qquad s=\sqrt{(N^2-1)/N},\qquad
B=\Phi+2U,\\
w=G\chi u,\qquad G=\beta(s\mu(\omega)/M_0),\qquad
u\in\operatorname{Ran}\mathbf1_{[0,\varepsilon]}(L),
\quad \|u\|=1,\quad \varepsilon\le C_0h^{5/3},\\
z=h^{-1/2}Bw,\qquad
\mathsf A=L/h,\qquad S_\alpha=Q_\alpha/\sqrt h,
\qquad r_\alpha=S_\alpha z=Q_\alpha(Bw)/h.
\end{gathered}
\tag{1}
$$

The operator $L$ is the original global physical Hamiltonian or its native full Dirichlet realization. The radius cutoff $\chi$ has fixed compact interior annular support. All spin types and both fermion parities remain. The scalar frequency cutoff is the accepted balanced observation, with fixed $M_0$.

Let $\eta$ be a real physical scalar cutoff equal to one on an open neighborhood of the supports of $w$ and $r_\alpha$, with a fixed larger compact balanced support and $|\nabla\eta|\le Cs$. Define

$$
\mathsf R=(1+\mathsf A)^{-1},\qquad
t_\alpha=\eta\mathsf Rr_\alpha,
\qquad a=\eta\mathsf Rz.
\tag{2}
$$

The resolvent in (2) is that of $L$ itself. No auxiliary Hamiltonian or projected angular operator is substituted. For $\liminf\|w\|>0$, each $t_\alpha$ has norm bounded above and below, and

$$
\boxed{
\|t_\alpha\|_{\mathcal H_{\mathsf A}}\le C,
\qquad \|Bt_\alpha\|\le Ch^{1/4},
\qquad
\|\mathsf A^{1/2}\mathbf1_{(R,\infty)}(\mathsf A)t_\alpha\|^2
\le C/R+Ch^{1/2}
\quad(R\ge1).
}
\tag{3}
$$

Here $\mathcal H_{\mathsf A}$ is the actual form space with norm squared $\|v\|^2+q_L[v]/h$. The regularized row has the common spectral intensity

$$
\boxed{
\operatorname{Re}\langle t_\alpha,F(\mathsf A)t_\beta\rangle
=\delta_{\alpha\beta}
\left\langle z,\frac{\mathsf A F(\mathsf A)}{(1+\mathsf A)^2}z\right\rangle
+o(1)
}
\tag{4}
$$

for every fixed bounded continuous real $F$. Its form Gram also closes:

$$
\boxed{
\operatorname{Re}\langle\mathsf A^{1/2}t_\alpha,
\mathsf A^{1/2}t_\beta\rangle
=\delta_{\alpha\beta}
\left\langle z,\frac{\mathsf A^2}{(1+\mathsf A)^2}z\right\rangle
+O(h^{1/4}).
}
\tag{5}
$$

These are fifty-fourth-batch direct derivations, pending independent review. They provide a genuine nonvanishing, form-controlled charge branch at the actual output scale. They do not bound the whole output-band dimension, prove nonvanishing diffuse observation, or decide the original positive point-spectrum problem.

## Accepted input

Write $n=\|w\|$ and $\upsilon=\langle w,Uw\rangle$. The preceding theorem gives

$$
\begin{gathered}
\|z\|_{\mathcal H_{\mathsf A}}\le C,\qquad
\|r_\alpha\|\le C,\qquad
\|Bz\|\le Ch^{1/4},\qquad
\|Br_\alpha\|\le C\sqrt h,\\
\|Bw\|\le C\sqrt h,\qquad q_L[w]\le Ch^{3/2},\qquad
\phi:=\langle w,\Phi w\rangle=-2\upsilon+O(\sqrt h\,n),\\
\upsilon\ge cn^2-Ce^{-c\sqrt{N(N^2-1)}}.
\end{gathered}
\tag{6}
$$

The compact supported-vector estimate established there is also used at its proved scope: if $g$ is a physical form vector on a fixed balanced annulus, then

$$
\|Bg\|^2\le C\bigl(\|g\|\sqrt{q_L[g]}+h\|g\|^2\bigr).
\tag{7}
$$

The absence of a form bound for $r_\alpha$ is retained. In particular (6) is not used to assert tightness of its energy or that of $z$.

## A physical witness for each polarization

Let $m_{\mathrm{amb}}=9(N^2-1)$ and use the skew dilation operator

$$
\mathcal D=h\left(y\cdot\nabla+\frac{m_{\mathrm{amb}}}{2}\right),
\qquad R_\alpha=c(E(y)e_\alpha).
\tag{8}
$$

For a real vector $b\in\mathbb R^{16}$, put

$$
Q_b=\sum_\alpha b_\alpha Q_\alpha,\qquad
R_b=\sum_\alpha b_\alpha R_\alpha,\qquad
r_b=\sum_\alpha b_\alpha r_\alpha,
\qquad f_b=R_bw.
\tag{9}
$$

The complete Cartesian charge has the exact same-polarization identities

$$
\boxed{
\{Q_b,R_b\}=-2i|b|^2\mathcal D,
\qquad R_b^2=x^2|b|^2I,
\qquad \|Q_bg\|^2=|b|^2q_L[g]
}
\tag{10}
$$

on compact physical inputs. The kinetic anticommutator gives the dilation and its full ambient dimension. The potential anticommutator vanishes: the remaining real spinor contraction is a skew three-gamma contraction. Thus (10) is a statement for every real polarization, not just a summed spin trace.

In radial half-density coordinates $\mathcal D=xD+h/2$, where $D=h\partial_x$. The accepted bound $\|Dw\|\le C\sqrt h$ and (6) imply

$$
Q_bf_b=-2i|b|^2\mathcal Dw-R_bQ_bw,
\qquad
\|f_b\|^2=|b|^2\langle w,x^2w\rangle,
\qquad
q_L[f_b]\le Ch|b|^2.
\tag{11}
$$

Also $Bf_b=R_bBw+[B,R_b]w$. The finite coefficient identity $[B,R_b]=-i\delta c(AE(y)b)$ and $s\|A\|\le C$ on the observation show

$$
\|Bf_b\|\le C\sqrt h\,|b|.
\tag{12}
$$

These compact witnesses lie in the actual form domain of either realization.

The dilation pairing with the Hermitian multiplier $B$ is exact:

$$
2\operatorname{Re}\langle\mathcal Dw,Bw\rangle
=-h\langle w,(\Phi+8U)w\rangle.
\tag{13}
$$

Move $Q_b$ from $Bw$ onto $f_b$ and use (11). The remaining term involving $R_bQ_bw$ has absolute value at most $C|b|^2\sqrt{q_L[w]}\,\|Bw\|/h=O(h^{1/4})|b|^2$. Hence

$$
\boxed{
\operatorname{Im}\langle f_b,r_b\rangle
=-(\phi+8\upsilon)|b|^2+O(h^{1/4})|b|^2
=-6\upsilon|b|^2+O(h^{1/4})|b|^2.
}
\tag{14}
$$

The nonzero current is now paired with a witness whose own actual form energy is $O(h)$. This prevents all of that current from being carried by an arbitrarily high output energy.

## A common actual charge band

Write $P_I=\mathbf1_I(\mathsf A)$. Charge-form duality, with the compact input $z$, gives

$$
\|P_{[0,\ell]}r_b\|\le |b|\sqrt\ell\,\|z\|
\le C|b|\sqrt\ell.
\tag{15}
$$

No commutation of a native spectral projection with $Q_b$ is used. On the other hand (11) gives $\|P_{(R,\infty)}f_b\|\le C|b|/\sqrt R$. Combining these two tails with (14), for $I=[\ell,R]$, yields

$$
6\upsilon|b|^2
\le C|b|\,\|P_Ir_b\|
+C\bigl(\sqrt\ell+R^{-1/2}+h^{1/4}\bigr)|b|^2.
\tag{16}
$$

Thus if $\|w\|\ge b_0>0$, there are fixed $0<\ell_0<1<R_0$ and $c_{b_0}>0$, independent of rank and of the real polarization, such that for sufficiently large rank

$$
\boxed{
\|\mathbf1_{[\ell_0h,R_0h]}(L)r_b\|
\ge c_{b_0}|b|\qquad(b\in\mathbb R^{16}).
}
\tag{17}
$$

This is a retained positive part of the actual first charge. It is not a claim that the whole unregularized row is captured with arbitrarily small loss.

For clarity, (17) also gives a precise finite-dimensional consequence for this one input. Let $\mathsf G_{\alpha\beta}=\langle P_Ir_\alpha,P_Ir_\beta\rangle$. Then $\operatorname{Re}\mathsf G\ge c_{b_0}^2I_{16}$. Since $\mathsf G$ is positive Hermitian and $\mathsf G$ and $\overline{\mathsf G}$ have the same spectrum, their eighth largest eigenvalue is at least $c_{b_0}^2$. Indeed if both had nine-dimensional spectral subspaces below that value, those subspaces would intersect, contradicting $\mathsf G+\overline{\mathsf G}\ge2c_{b_0}^2I$. There are therefore at least eight stable complex directions in that actual band. This conclusion is attached to a fixed input; it cannot be multiplied by the dimension of the input space, and in the global case it does not assert eight eigenvalues.

## Actual resolvent regularization

The scalar charge product rule gives, for every real cutoff $\eta$,

$$
\|[\mathsf A,\eta]\|_{\mathcal H_{\mathsf A}\to
\mathcal H_{\mathsf A}'}
\le C\sqrt h\|\nabla\eta\|_\infty,
\qquad
\|[\mathsf R,\eta]\|_{L^2\to\mathcal H_{\mathsf A}}
\le C\sqrt h\|\nabla\eta\|_\infty.
\tag{18}
$$

The first estimate follows by expanding the two form pairings and using $[S_\alpha,\eta]=-i\sqrt h\,c(E(\nabla\eta)e_\alpha)$. The second follows from the resolvent identity in the form dual. It requires no second derivative of $\eta$.

Because $\eta r_\alpha=r_\alpha$ and $\eta z=z$, the definitions (2) satisfy

$$
\boxed{
\|t_\alpha-\mathsf Rr_\alpha\|_{\mathcal H_{\mathsf A}}
+\|a-\mathsf Rz\|_{\mathcal H_{\mathsf A}}
\le Ch^{1/4}.
}
\tag{19}
$$

The full resolvent has $\|\mathsf A\mathsf Rr_\alpha\|\le\|r_\alpha\|\le C$. It follows at once that $t_\alpha$ has bounded actual form norm. Equation (7) applied to its compact balanced support gives $\|Bt_\alpha\|\le Ch^{1/4}$; the same estimate holds for $a$.

Equation (17) implies $\|\mathsf Rr_b\|\ge c_{b_0}|b|/(1+R_0)$. Equation (19) then proves a uniform lower bound for $\|t_b\|$, where $t_b=\sum b_\alpha t_\alpha$. The regularization therefore retains a nonzero branch for every real polarization.

For $R\ge1$, (19) and the spectral theorem also give the useful explicit tails

$$
\boxed{
\begin{aligned}
\|\mathsf A^{1/2}P_{(R,\infty)}t_b\|^2
&\le C|b|^2(R^{-1}+h^{1/2}),\\
\|P_{(R,\infty)}t_b\|^2
&\le C|b|^2(R^{-2}+h^{1/2}/R),\\
\|P_{[0,\ell]}t_b\|^2
&\le C|b|^2(\ell+h^{1/2})\qquad(0<\ell\le1).
\end{aligned}
}
\tag{20}
$$

The last line uses (15) and $\mathsf R\le1$. Thus under nonvanishing observation the regularized row has relative capture in a fixed actual interval of order $h$, with arbitrarily small fixed loss. Its energy is tight at that scale as well. Neither statement requires an energy-tail bound for the original $z$ or $r_\alpha$.

## One common charge source

The [interior resolvent-charge interface](core-negative-charge-transfer.md#passing-through-the-true-native-charge) is used only as a physical operator statement; its negative-endpoint premises are not needed. For a compact physical $z$ and a fixed radial interior cutoff $\zeta$ equal to one near its support, it gives

$$
\|\mathsf R S_\alpha z-\zeta S_\alpha\mathsf Rz\|_{\mathcal H_{\mathsf A}}
\le C\sqrt h\,\|z\|.
\tag{21}
$$

Here the compactly supported $\zeta S_\alpha\mathsf Rz$ is in the native form domain. The proof uses $S_\alpha^2f=\mathsf Af$ only in the physical interior and the actual resolvent. It makes no assertion that a native Dirichlet charge is self-adjoint or preserves a spectral interval.

Choose $\zeta=1$ near the support of $\eta$. Multiplying (21) by $\eta$ and expanding $S_\alpha(\eta\mathsf Rz)$ yields

$$
\boxed{\ \|t_\alpha-S_\alpha a\|\le Ch^{1/4}.\ }
\tag{22}
$$

Thus all sixteen regularized charges come from the same actual coefficient $a=\eta\mathsf Rz$. In particular their real norm Gram is

$$
\begin{aligned}
\operatorname{Re}\langle t_\alpha,t_\beta\rangle
&=\delta_{\alpha\beta}q_{\mathsf A}[a]+O(h^{1/4})\\
&=\delta_{\alpha\beta}
\left\langle z,\frac{\mathsf A}{(1+\mathsf A)^2}z\right\rangle
+O(h^{1/4}).
\end{aligned}
\tag{23}
$$

The physical charge form gives the first line by real polarization. The second uses (19). It is an actual common-source relation, rather than a claim of sixteen independent complex channels.

## Spectral and form Gram

The same interior argument passes fixed powers of the actual resolvent through the compact input charge. Inserting finitely many nested radial cutoffs in (21), and using (18) for their first derivatives, gives for each fixed integer $k\ge1$

$$
\operatorname{Re}\langle r_\alpha,\mathsf R^k r_\beta\rangle
=\delta_{\alpha\beta}\langle z,\mathsf A\mathsf R^kz\rangle
+O_k(\sqrt h).
\tag{24}
$$

One can see the first step directly: replace $\mathsf Rr_\beta$ by $\zeta S_\beta\mathsf Rz$ in (21), remove $\zeta$ in its pairing with the compact $r_\alpha$, and use the charge-form identity. At each further step, the scalar cutoff commutator is $O(\sqrt h)$ from $L^2$ to the form space. Fixed finitely many steps therefore retain that order. Real polarization in $Q_b$ proves the mixed real statement in (24); no complex polarization is substituted for the actual supersymmetry relation.

For a polynomial in $\mathsf R$, (19) and (24) prove (4). Uniform polynomial approximation in the variable $(1+\lambda)^{-1}$ extends it to continuous functions vanishing at infinity. For a fixed bounded continuous $F$, truncate at a large scaled energy. The left tail is controlled by (20), and the right weight obeys $\lambda/(1+\lambda)^2\le1/R$ for $\lambda>R$. This proves (4) as stated. The error is for each fixed observable; it is not uniform for arbitrary rank-dependent sharp spectral tests.

The form identity (5) also follows quantitatively without an unbounded-observable limit. For a real polarization, write $r_b=S_bz$. Then

$$
q_{\mathsf A}[\mathsf Rr_b]
=\langle r_b,(\mathsf R-\mathsf R^2)r_b\rangle
=|b|^2\left\langle z,\mathsf A^2\mathsf R^2z\right\rangle
+O(\sqrt h)|b|^2,
\tag{25}
$$

by the first two resolvent moments in (24). The form-small difference (19) and real polarization prove (5). Its scalar coefficient is bounded because $\lambda^2/(1+\lambda)^2\le1$. This argument never uses tightness of the unregularized constraint image's energy.

Finally let $v_h=xG\chi Du/\sqrt h$ be the mean image from the preceding theorem. Its accepted weighted spectral comparison, with the bounded test $\lambda F(\lambda)/(1+\lambda)$, gives

$$
\boxed{
\operatorname{Re}\langle t_\alpha,F(\mathsf A)t_\beta\rangle
=\frac{\delta_{\alpha\beta}}{36}
\left\langle v_h,
\frac{\mathsf A^3F(\mathsf A)}{(1+\mathsf A)^2}v_h\right\rangle
+o(1)
}
\tag{26}
$$

for fixed bounded continuous real $F$. The multiplier in (26) grows at most linearly, so the accepted form bound for $v_h$ defines its pairing. Equations (4), (23) and (26) locate the regularized charge row on the same actual spectral measure as the mean and constraint images, with the additional charge weight. The form Gram (5) is left in terms of $z$; converting it into an unproved second moment of $v_h$ is not justified.

## Remaining question and source

The new witness proves that a nonzero part of the first charge is available for actual form regularization. The resulting branch is nonvanishing, inherits $B=o(1)$, has a controlled energy tail, and obeys a common real norm and form Gram. The unregularized charge's full energy remains uncontrolled, and the regularization is not claimed to preserve all of its norm.

An upper bound for the actual output-band dimension, or a coercive comparison for the transverse gradient in the signed angular identity, is still missing. The finite eight-direction consequence concerns one input and is a lower bound. It provides no multiplicative count for a family of inputs. No exact positive spectral atom is created or retained by the argument, and no global diffuse exclusion follows.

All differential identities begin on compact physical smooth sections and extend by the accepted form approximation. The frequency cutoffs use only first weak derivatives. The actual native resolvent and interior charge interface handle the boundary issue; no artificial boundary condition is placed on a charge output.

This note uses only accepted material in this research unit and new direct derivations. One existing helper developed the polarized witness and spectral Gram argument. There was no external source, numerical research calculation, other research unit, linked partner derivation, excluded batch material or forum use. Unchanged accepted proofs were not independently re-audited.

## Fifty-fifth-batch continuation

The fifty-fifth-batch [resolvent constraint](core-diffuse-resolvent-constraint.md) improves the common source and charge row to a $\sqrt h$ constraint in the actual form norm, proves nonvanishing normalized constraint under the existing observation premise, and gives a mixed position Ward and nonzero actual position-resolvent response. Observation probability, transverse coercivity and an upper count remain open.
