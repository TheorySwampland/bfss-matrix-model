# Binary fifth-order center quadrupole

Date: 2026-10-24. Batch: 095. The [entry](../ENTRY.md) was reread in full and the current status inspected. This note calculates one actual order-five coefficient left open in the [fourth-order normal form](binary-fourth-order-normal-form.md): the term homogeneous of degree two in the child coordinate and degree two in the center momentum. It agrees with the corresponding center part of the joint coordinate coefficient and is removed by the established unitary. The remaining physical order-five operator is not evaluated.

Use trace-orthonormal center coordinates and the existing notation

$$
\kappa=\sqrt{3/2},\qquad R_c=\kappa C,\qquad
m=|R_c|,\qquad e=R_c/m,\qquad
A(R_c)=m^{-3}(I-3ee^{\mathsf T}).
\tag{1}
$$

The source class remains the bounded carrier family $f_{R,k}(C)=e^{ik\cdot C}R^{-9/2}F(C/R)$, $|k|\le P$, with annular $F$ taking values in the complete child Schwartz space. Child output is not recompressed. All statements refer to the same normalized true-normal physical graph used in the preceding note.

## Actual second child jet

Take first the commuting family $B_i=b_iq_3$, $q_3=\sigma_3/\sqrt2$. The two massive root planes have separations $r_s=R_c+s b/\sqrt2$. At $p_B=0$, the accepted rootwise quadratic coefficient in [the bounded-momentum calculation](binary-bounded-center-momentum.md#first-mixed-quadratic-coefficient) is

$$
k_{CC}(b)
=\frac{\kappa^2}{2}
p_{C,i}p_{C,j}
\left[A_{ij}(R_c+b/\sqrt2)+A_{ij}(R_c-b/\sqrt2)\right].
\tag{2}
$$

Only its new second child jet is taken here. Taylor expansion of (2) gives

$$
[k_{CC}]_{b^2}
=\frac{\kappa^2}{4}
p_{C,i}p_{C,j}b_kb_l
\partial_{R_{c,k}}\partial_{R_{c,l}}A_{ij}(R_c).
\tag{3}
$$

The coefficient is a neutral identity. At this child degree, color invariance pairs the two child indices with $\delta_{ab}$. The resulting spatial quadratic form is determined by all rank-one choices $B_i=b_iq_3$: polarization in $b$ determines its symmetric spatial tensor. Thus (3) fixes the scalar center–center coefficient for arbitrary noncommuting child tuples. A term linear in $[B_i,B_j]$ has zero fast color trace and cannot give a further scalar color invariant at this degree.

The source count also separates this tensor from nonlinear corrections. The leading complementary center derivative source is $O(m^{-1})p_C$ and has even fast fermion parity. Its quadratic return has size $m^{-3}p_C^2$; the second child jet supplies the two additional inverse masses in (3). The first nonlinear Yukawa graph is $O(m^{-3/2})$ and has odd fast fermion parity. The first cross with the quadratic derivative source vanishes. Its center derivative is $O(m^{-5/2})$, so the additional inverse in the quadratic return places the first nonlinear center quantum-metric term at $m^{-6}p_C^2$. The gauge-spin momentum source is likewise $O(m^{-5/2})p_C$, with quadratic return starting at order six. Common scalar and neutral child Hamiltonian terms are retained in the normalized Sylvester construction; the common leading part cancels, rather than being inverted using a child gap.

Consequently no neutral Clifford term changes this homogeneous $B^2p_C^2/m^5$ coefficient. This conclusion does not exclude different monomials in the physical order-five operator. In particular, the statement about this principal tensor does not evaluate its independent first-order or multiplication partners.

Using $\partial_C=\kappa\partial_{R_c}$, the actual tensor is

$$
\boxed{
k_{CC,B^2}^{(5)}
=\frac14\sum_a
p_{C,i}p_{C,j}B_k^aB_l^a
\partial_{C_k}\partial_{C_l}A_{ij}(R_c).
}
\tag{4}
$$

This calculation extends the previously accepted rootwise coefficient by one new child jet; it does not rerun its metric or virtual-return calculation.

## Explicit tensor

Twice differentiating (1) gives

$$
\begin{aligned}
\partial_{R_{c,k}}\partial_{R_{c,l}}A_{ij}
=\frac1{m^5}\bigl[&
-3(\delta_{ij}\delta_{kl}
+\delta_{ik}\delta_{jl}+\delta_{il}\delta_{jk})\\
&+15(\delta_{ij}e_ke_l+\delta_{ik}e_je_l
+\delta_{il}e_je_k+\delta_{jk}e_ie_l
+\delta_{jl}e_ie_k+\delta_{kl}e_ie_j)\\
&-105e_ie_je_ke_l\bigr].
\end{aligned}
\tag{5}
$$

In particular, with $B_e^a=e\cdot B^a$ and $p_{C,e}=e\cdot p_C$, (4) is

$$
\boxed{
\begin{aligned}
k_{CC,B^2}^{(5)}
=\frac{\kappa^2}{4m^5}\sum_a\bigl[&
-3|p_C|^2|B^a|^2-6(p_C\cdot B^a)^2
+15|p_C|^2(B_e^a)^2\\
&+60p_{C,e}B_e^a(p_C\cdot B^a)
+15p_{C,e}^2|B^a|^2
-105p_{C,e}^2(B_e^a)^2\bigr].
\end{aligned}}
\tag{6}
$$

The coefficient is nonzero before the coordinate change. For example, with $p_C=p e$ and a single child color $B=b e$, it equals $-9p^2b^2/m^5$.

## Joint removal

Recall the exact scalar functions and center double commutator from the preceding normal form:

$$
Q=-\frac2m+Q_B,\qquad
Q_B=\frac12\sum_a B^a\cdot A B^a,\qquad
J_5=-\frac12[T_C,[T_C,Q_B]],
\qquad T_C=\frac12|p_C|^2.
\tag{7}
$$

The Weyl symbol of this double commutator is exactly

$$
\sigma^{\mathrm W}(J_5)
=\frac12p_{C,i}p_{C,j}\partial_{C_i}\partial_{C_j}Q_B
=\frac14\sum_a p_{C,i}p_{C,j}B_k^aB_l^a
\partial_{C_i}\partial_{C_j}A_{kl}.
\tag{8}
$$

Since $A=-\nabla_{R_c}^2(m^{-1})$, its second derivative is fully symmetric in all four spatial indices. Equations (4) and (8) therefore agree:

$$
\boxed{\sigma^{\mathrm W}(J_5)=k_{CC,B^2}^{(5)}.}
\tag{9}
$$

Equation (9) identifies the actual order-five principal tensor. The differential operator $J_5$ also contains the order-six and order-seven terms supplied by its Weyl ordering; those terms are not identified here with the corresponding higher physical coefficients.

For the established $G=i[L,Q]/2$ and $U=e^{iG}$, the exact identity $i[G,L]=\tfrac12[L,[L,Q]]$ removes this tensor along with the independently completed order-three and order-four terms. The first quadratic coordinate commutator starts at order six on the bounded carrier source class. Hence

$$
\boxed{
\left[UH_{\mathrm{eff}}U^*-L\right]_{m^{-5}B^2p_C^2}=0.
}
\tag{10}
$$

This is a statement about a specified homogeneous coefficient in the fixed frame. It does not improve the full residual estimate $\|\mathcal E_5f_{R,k}\|\le C_PR^{-5}p(F)$: the other physical order-five child, Clifford and multiplication terms remain uncomputed. No invariant prepared child window, unrestricted high-momentum estimate, long-window propagation or point-spectrum conclusion follows. The new coefficient and its removal await independent review.

