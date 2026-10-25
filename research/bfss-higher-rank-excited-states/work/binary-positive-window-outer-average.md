# Binary positive window outer average

Date: 2026-10-25. Batch: 103. The [entry](../ENTRY.md) was read fully. A finite-time child averaging matrix gives a genuine unitary normal form for the varying physical outer coefficient $m(C)^{-5}$. Its prepared positive point block is strictly positive, while the complete output into the other point and continuous child sectors remains explicit. The center kinetic term is transformed exactly, including both derivatives of the outer coefficient. On the actual annular Schwartz source class this gives a normalized physical preparation with a positive fifth-order transported energy shift and an order-six source error. The averaging time may grow as $o(R)$, without inverse level spacings.

The result is a closed-form inequality for the specified full-child normal-form model and a one-time source comparison for the physical Hamiltonian. It does not declare the prepared point window invariant under either dynamics. These deductions await independent review.

## Point window and finite averaging matrix

Use $H=H_2$ and the actual residual

$$
\mathcal M=\frac14\bigl(|\nabla U|^2+V_F(\nabla U)\bigr),
\qquad
L=T_C+H,
\qquad T_C=\frac12|p_C|^2,
\qquad m(C)=\sqrt{3/2}|C|.
\tag{1}
$$

The [complete fifth-order normal form](binary-fifth-order-normal-form.md) leaves $L+m^{-5}\mathcal M$ with an order-six finite-source error. In particular there is no undetermined constant in (1). The [sharp multiplier bound](binary-force-yukawa-bound.md) is $\mathcal M\ge-c_*I$, $c_*=32/3$.

Let $P=P_W$ be a fixed finite sum of entire positive physical child eigenspaces, with spectrum in $[E_-,E_+]$ and $E_->E_*=24^{4/3}$. Retain the entire center Clifford carrier, and put $Q=1-P$. The accepted [positive child decay](su2-positive-eigenfunction-decay.md) gives finite rank and Schwartz range. Thus the full-output operators

$$
C_W=\|DP\|,
\qquad n_W=\|\mathcal MP\|,
\qquad M_W=P\mathcal MP,
\qquad m_W=\|M_W\|,
\qquad
D=\frac12(B\cdot p_B+p_B\cdot B)
\tag{2}
$$

are finite. No compression is inserted between $\mathcal M$ and its output in $n_W$.

For an averaging parameter $\tau>0$, define bounded self-adjoint operators, supported on $P$,

$$
\begin{aligned}
A_\tau&=\frac1\tau\int_0^\tau
e^{isH}M_We^{-isH}\,ds,\\
B_\tau&=\frac1\tau\int_0^\tau(\tau-s)
e^{isH}M_We^{-isH}\,ds,\\
\Delta_\tau&=A_\tau-M_W=i[H,B_\tau].
\end{aligned}
\tag{3}
$$

The last identity follows by integration by parts in $s$. In particular

$$
\|B_\tau\|\le\frac\tau2m_W,
\qquad \|\Delta_\tau\|\le2m_W,
\qquad
\|[\mathcal M,B_\tau]\|
\le2n_W\|B_\tau\|.
\tag{4}
$$

The last commutator extends boundedly because both $\mathcal MP$ and its adjoint $P\mathcal M$ are bounded full-output operators. This is where the output outside $P$ is used. There is no division by a child level spacing in (3) or (4).

The [coherent time-average theorem](binary-positive-child-force-sign.md#coherent-finite-window-time-average) gives

$$
A_\tau\ge\beta_\tau P,
\qquad
\beta_\tau=b\left(\frac{(E_--C_W/\tau)_+^2}{E_-}\right),
\tag{5}
$$

where $b(x)=-32/3$ for $0\le x\le12^{4/3}$ and $b(x)=2x^{3/4}(x^{3/4}-24)/27$ above that value. Fix $\tau_0$ strictly larger than

$$
\frac{C_W}{E_--\sqrt{E_-E_*}}.
\tag{6}
$$

Then every $\tau\ge\tau_0$ has $\beta_\tau\ge\beta_{\tau_0}>0$. Both off-energy entries and all charge partners are retained in $A_\tau$. The generator acts only in $P$; this is a choice of finite unitary frame, not an assertion that $P$ reduces $\mathcal M$.

## Actual outer coefficient and exact conjugation

Let $\mathcal A$ be a fixed compact center annulus. Choose a nonnegative smooth radial extension $a_R(C)$, equal to $m(C)^{-5}$ on a neighborhood of $R\mathcal A$, with support in a fixed larger annulus and

$$
|\partial_C^\alpha a_R(C)|\le C_\alpha R^{-5-|\alpha|}.
\tag{7}
$$

Define the explicit full-child model by its closed semibounded form,

$$
H_R=L+a_R\mathcal M,
\qquad
V_{R,\tau}(C)=\exp\bigl(ia_R(C)B_\tau\bigr).
\tag{8}
$$

The form for $H_R$ is the sum of the nonnegative form of $L$ and the nonnegative multiplication form of $a_R(\mathcal M+c_*)$, minus the bounded multiplier $c_*a_R$. It is therefore closed on their intersection. The smooth finite-rank unitary in (8) preserves this form domain. It preserves the physical Gauss subspace and the full simultaneous rotation covariance: $P$, $H$ and $\mathcal M$ are invariant, and $a_R$ is radial.

For concision write $a=a_R$ and $B=B_\tau$. The center kinetic transformation is exact:

$$
\begin{aligned}
V_{R,\tau}^*p_{C,j}V_{R,\tau}
&=p_{C,j}+B\partial_j a,\\
V_{R,\tau}^*T_CV_{R,\tau}
&=T_C+\mathcal K_{R,\tau},\\
\mathcal K_{R,\tau}
&=\frac12\sum_j\{p_{C,j},\partial_j a\,B\}
+\frac12|\nabla a|^2B^2\\
&=\left(\nabla a\cdot p_C-\frac i2\Delta_Ca\right)B
+\frac12|\nabla a|^2B^2.
\end{aligned}
\tag{9}
$$

On the physical plateau, write $r=|C|$ and $a=c_mr^{-5}$, $c_m=(3/2)^{-5/2}$. Then

$$
a'=-\frac{5a}{r},
\qquad a''=\frac{30a}{r^2},
\qquad
\Delta_{\mathbb R^9}a=a''+\frac8r a'
=-\frac{10a}{r^2}.
\tag{10}
$$

Thus (9) includes the actual first radial derivative, second radial derivative, radial measure term and connection square. Derivatives of the extension are also retained in (9); it agrees with (10) wherever the prescribed source is supported.

The child conjugation is equally concrete. Put

$$
M^{\rm av}_\tau=\mathcal M+\Delta_\tau,
\qquad
\mathfrak c_\tau
=\|B_\tau\|\,\|\Delta_\tau\|
+\|[\mathcal M,B_\tau]\|
\le\tau m_W(m_W+n_W).
\tag{11}
$$

There is a bounded child operator $E_{R,\tau}(C)$ such that

$$
\boxed{
V_{R,\tau}^*H_RV_{R,\tau}
=\frac12\sum_j(p_{C,j}+B_\tau\partial_j a_R)^2
+H+a_RM^{\rm av}_\tau+E_{R,\tau},
\qquad
\|E_{R,\tau}(C)\|\le\mathfrak c_\tau a_R(C)^2.
}
\tag{12}
$$

This is an exact closed-form identity, not a formal truncation of an unbounded commutator expansion. Indeed the remainder is exactly

$$
\begin{aligned}
E_{R,\tau}(C)
={}&\int_0^{a_R(C)}
\bigl(e^{-isB_\tau}\Delta_\tau e^{isB_\tau}-\Delta_\tau\bigr)\,ds\\
&+a_R(C)\int_0^{a_R(C)}
e^{-isB_\tau}i[\mathcal M,B_\tau]e^{isB_\tau}\,ds.
\end{aligned}
\tag{13}
$$

The first integrand is bounded by $2s\|B_\tau\|\|\Delta_\tau\|$ and the second by the last bound in (4). Formula (13) proves (12) on the common smooth core and extends it to the closed forms. Its source norm is $O(\tau R^{-10})$. No continuous-child inverse has been used.

## Full output and leakage budget

The four child corners of the averaged multiplier are

$$
PM^{\rm av}_\tau P=A_\tau,
\qquad QM^{\rm av}_\tau P=Q\mathcal MP,
\qquad PM^{\rm av}_\tau Q=P\mathcal MQ,
\qquad QM^{\rm av}_\tau Q=Q\mathcal MQ.
\tag{14}
$$

The entire off-window output is unchanged at first order. In particular it includes the continuous child spectrum. If $\ell_W=\|Q\mathcal MP\|$, (5), $\mathcal M\ge-c_*I$ and the scalar inequality for the mixed term give the full-child form bound

$$
\boxed{
M^{\rm av}_\tau
\ge\frac{\beta_\tau}{2}P-\Gamma_\tau Q,
\qquad
\Gamma_\tau=c_*+\frac{2\ell_W^2}{\beta_\tau}.
}
\tag{15}
$$

For example, the cross term is bounded below by $-\beta_\tau\|P\zeta\|^2/2-2\ell_W^2\|Q\zeta\|^2/\beta_\tau$. This explains the negative $Q$ term in (15); it has not been suppressed by calling the point window invariant.

For $0<\epsilon<1$, the exact covariant kinetic square in (12) gives the further closed-form inequality

$$
\boxed{
\begin{aligned}
V_{R,\tau}^*H_RV_{R,\tau}
\ge{}&(1-\epsilon)T_C+H
+a_R\left(\frac{\beta_\tau}{2}P-\Gamma_\tau Q\right)\\
&-\mathfrak c_\tau a_R^2
-\frac{\epsilon^{-1}-1}{2}
\|B_\tau\|^2|\nabla a_R|^2.
\end{aligned}}
\tag{16}
$$

This is a usable full-model inequality even on a field which has left $P$. If its weighted leakage obeys $\|a_R^{1/2}Q\zeta\|^2\le\beta_\tau\|a_R^{1/2}P\zeta\|^2/(4\Gamma_\tau)$, the displayed child contribution is at least $\beta_\tau\|a_R^{1/2}P\zeta\|^2/4$. No preservation of that condition by the dynamics is asserted.

## Annular physical source

Take the original bounded-carrier source class, now with a complete coherent point-window profile,

$$
f_{R,k}(C,B)=e^{ik\cdot C}R^{-9/2}F(C/R,B),
\qquad |k|\le K_0,
\qquad
F\in C_c^\infty(\mathcal A;\operatorname{Ran}P).
\tag{17}
$$

There is no restriction to a tensor-product child vector. The finite-dimensional range makes every child Schwartz seminorm of $F$ bounded by a fixed finite profile seminorm. Equations (7)–(9) give

$$
\|\mathcal K_{R,\tau}f_{R,k}\|
\le \mathfrak C_W\left[
\tau K_0R^{-6}p_0(F)
+\tau R^{-7}p_1(F)
+\tau^2R^{-12}p_0(F)\right].
\tag{18}
$$

The $R^{-7}$ term includes both the envelope derivative and the Laplacian in (9). Here $\mathfrak C_W$ is a fixed window-dependent constant. No center derivative is assigned to a discarded child tail.

The actual positive-Gram graph can be realized on (17) by the construction in [physical ground graph comparison](binary-ground-fast-graph-comparison.md#bounded-fast-graph), with its same proper cutoffs, but replacing the ground input by $P$. For precision, take child position scale $K=R^{7/8}$ and momentum scale $\Lambda=R^{29/16}$ there, and let $T_R$ denote its product of proper spatial and momentum cutoffs. Keep the same bounded graph $J_R$ and the cutoff-unitary normal-form map $\mathcal U_R$ from the [complete source theorem](binary-fifth-order-normal-form.md#removal-and-domain). Define

$$
\mathcal A_R=J_R\mathcal U_R^*T_R,
\qquad
N_R=(PT_R^*T_RP)^{-1/2}\big|_{\operatorname{Ran}P},
\qquad
\mathcal W_R=\mathcal A_RPN_R.
\tag{19}
$$

The graph and normal-form factors are the existing physical constructions, not a graph of the isolated child compression. The new input simplification is that $P$ has Schwartz range. Hence for every fixed polynomial differential source word and every $N$, its discarded $P$ and $\mathcal MP$ tails are $O(R^{-N})$, and

$$
N_R-P=O(R^{-N}),
\qquad [N_R,H|_P]=O(R^{-N}),
\qquad [H,T_R]P=O(R^{-N})
\tag{20}
$$

in the relevant finite source norms. The last statement retains the momentum-cap commutators of the quartic and linear potentials. It follows from their finite polynomial commutator expansions and the Schwartz tails; no separate-energy estimate for an arbitrary form vector is substituted. The same assertions hold after a fixed number of center/profile derivatives.

The bounded-graph proof quoted above uses the small parameter $O(R^{-1/16})$, an exact positive Gram and a complete full-child reconstruction. Those properties do not depend on the ground equation. With (20), its actual intertwining construction and the order-six source theorem therefore give, for the source (17),

$$
\begin{aligned}
H_{\rm phys}\mathcal W_R f_{R,k}
={}&\mathcal W_R Lf_{R,k}
+\mathcal A_Ra_R\mathcal MP f_{R,k}
+r_R(f_{R,k}),\\
\|r_R(f_{R,k})\|&\le C_{W,K_0}R^{-6}p(F).
\end{aligned}
\tag{21}
$$

Here $\mathcal W_R$ is an exact isometry on the point-window coefficient space in the chart, and $\mathcal A_R$ is uniformly bounded on the complete child coefficient space. The identity (21) includes the full fast reconstruction and physical chart cutoffs. It uses $H|_P$ instead of the ground value zero, with the finite normalization commutator paid by (20). This is a source estimate, not a global operator-norm expansion.

Now set

$$
\widehat{\mathcal W}_{R,\tau}=\mathcal W_RV_{R,\tau}P.
\tag{22}
$$

It is again an exact isometry on the prepared window. The unitary preserves that window as a change of input coordinates; the physical Hamiltonian need not do so. The profile $V_{R,\tau}f_{R,k}$ remains in the same finite child Schwartz space. Its finite profile seminorms are uniformly bounded whenever $\tau R^{-5}$ is bounded. Apply (21) to this profile and use (12)–(14). The result is the physical source identity

$$
\boxed{
\begin{aligned}
H_{\rm phys}\widehat{\mathcal W}_{R,\tau}f_{R,k}
={}&\widehat{\mathcal W}_{R,\tau}
\bigl(L+a_RA_\tau+\mathcal K_{R,\tau}\bigr)f_{R,k}\\
&+\mathcal A_Ra_RQ\mathcal MP f_{R,k}
+\widehat r_{R,\tau}(f_{R,k}),\\
\|\widehat r_{R,\tau}(f_{R,k})\|
\le{}&C_{W,K_0}R^{-6}p(F)
+\mathfrak C_W\tau R^{-10}p_0(F)
+O(R^{-N})p_N(F).
\end{aligned}}
\tag{23}
$$

For any prescribed fixed $N$, the last tails are controlled by taking sufficiently many of the available Schwartz seminorms. The difference between $\mathcal A_RP$ and $\mathcal W_R$ is absorbed by (20); the same cutoff map is used on both copies of $L$. The $O(\tau R^{-10})$ term is the bounded exact remainder (13). Since $V_{R,\tau}$ is the identity on $Q$, the leading full output in the second line of (23) is exactly the displayed $\mathcal A_Ra_RQ\mathcal MP$, with no new projection of its physical output.

For a normalized source with $F$ in a bounded set of these seminorms, pairing (23) with its physical preparation gives

$$
\begin{aligned}
&\langle\widehat{\mathcal W}_{R,\tau}f_{R,k},
H_{\rm phys}\widehat{\mathcal W}_{R,\tau}f_{R,k}\rangle
-\langle f_{R,k},Lf_{R,k}\rangle\\
&\qquad\ge
\beta_\tau\langle f_{R,k},a_Rf_{R,k}\rangle
-C_{W,K_0}\left[(1+\tau)R^{-6}
+\tau R^{-7}+\tau^2R^{-12}+\tau R^{-10}\right]p(F).
\end{aligned}
\tag{24}
$$

The off-window pairing in (23) is $O(R^{-N})$: before the common graph is applied it is $P T_R^*T_RQ\mathcal MP$, and (20) on the actual Schwartz output makes it negligible. This justifies the expectation statement without deleting the full-output source.

If $\tau\ge\tau_0$ is fixed, or more generally $\tau=\tau_R\ge\tau_0$ and $\tau_R=o(R)$, the right side of (24) has a strictly positive leading term of order $R^{-5}$. Indeed $a_R=c_m|C|^{-5}\asymp R^{-5}$ on the source and $\beta_{\tau_R}\ge\beta_{\tau_0}>0$, while every displayed error is $o(R^{-5})$. The restriction $\tau_R=o(R)$ explicitly pays for variation of the physical outer coefficient on bounded-carrier profiles. The leading center current is $O(\tau_R R^{-6})$; it is not treated as zero by freezing $C$.

## Scope

The reference energy in (24) is the transported coefficient energy $\langle f,Lf\rangle$ in the new unitary frame. It is not the untransformed instantaneous expectation of $\mathcal M$ on an arbitrary different-energy coherent superposition. The construction supplies a finite-window averaging normal form, an exact varying-coefficient center current, a full-model leakage inequality and an actual normalized physical source comparison.

The complete source $a_RQ\mathcal MP$ remains order $R^{-5}$. Its subsequent propagation, possible repeated returns, and preservation of a small leakage budget have not been established here. In particular (23) cannot be integrated over an arbitrary time interval using only its one-time source norm, and (24) yields neither a higher-rank eigenvalue nor a sign for the full physical Hamiltonian relative to all continuous states.
