# Active spin-one quartic

Date: 2026-10-16. Batch: 045. Status: a new exact pure-spin-one periodic-cell coefficient, the complete strictly negative $c^2a^2$ coefficient, and a full scalar invariant subsystem; pending independent review. The unit [ENTRY](../ENTRY.md) was reread in full. The [weighted quartic cell](weighted-quartic-core-operator.md) and the already established [mixed perpendicular coefficient](perpendicular-positive-channel.md) are inputs. The latter certificate was not rerun. No quantum reducing subspace or frozen fermion state is inferred.

## Result

For the active spin-one profile

$$
a(v)_{i,jk}=\delta_{ij}v_k+\delta_{ik}v_j-\frac23\delta_{jk}v_i,
\qquad \|a(v)\|^2=\frac{20}{3}|v|^2,
$$

with periodic Jacobi field $Z=qra(v)$, the complete fixed-action quartic is

$$
\boxed{
\mathcal V_4(0,0,a,0)=-\frac{64}{27}|v|^4
=-\frac4{75}\|a\|^4.
}
\tag{1}
$$

The removed-charge correction is zero for every pure-$a$ profile. The negative sign in (1) comes from the actual radial Green response, not from omitting the charge term or selecting an extension of a noncompact operator.

In addition, the entire configuration subspace $s=c=0$ is invariant under the full scalar quartic force. For any fixed unit one-polarization vector $b_0=B_0\otimes u$, with $\operatorname{Tr}B_0^2=|u|^2=1$, its subspace

$$
\{(s,c,a,b)=(0,0,a,xb_0):a\in V_1,\ x\in\mathbb R\}
\tag{2}
$$

is also invariant under that force. Since the kinetic tensor is scalar on each representation block, its cotangent phase space is an invariant subsystem of the full scalar Hamiltonian. The restricted potential is exactly

$$
\boxed{
V_{a,b_0}(a,x)
=-\frac4{75}|a|^4-\frac{8\mu}{25}|a|^2x^2+\beta x^4,
\qquad \beta=\frac{\kappa-4/7}{4}>0,
}
\tag{3}
$$

where $a$ now denotes the mass-one Euclidean coordinate on $V_1$. A fixed line in the $a$ block gives a further two-coordinate scalar subsystem if its momentum is on the same line. These are statements about the full scalar force, including the gradients in the omitted coordinate directions. They are not restrictions of the quantum Hilbert space to a lower-dimensional support.

## Source contraction

Set the orbit amplitude to one, as permitted by the cell scaling, and use $(T_i)_{jk}=-i\epsilon_{ijk}$. Define

$$
D_i(a)=\sum_{j=1}^3\bigl(
[a_j,[a_j,T_i]]+[a_j,[T_j,a_i]]+[T_j,[a_j,a_i]]
\bigr).
\tag{4}
$$

Fresh symbolic multiplication with all three components of $v$ gives

$$
\boxed{
D_i(a)=\sum_j(15|v|^2\delta_{ij}-5v_iv_j)T_j,
\qquad V(a)=9|v|^4.
}
\tag{5}
$$

Thus the coefficient in the prior mixed calculation uses exactly the same profile normalization. For example, at $v=e_3$ the three source coefficients are $15T_1,15T_2,10T_3$; the direct quartic is $9$.

The source decomposes into the radial and shear Jacobi blocks:

$$
\begin{aligned}
(D_{\rm rad})_i&=\frac{40}{3}|v|^2T_i,\
(D_s)_i&=-5\sum_j\left(v_iv_j-\frac{|v|^2}{3}\delta_{ij}\right)T_j,\
\|D_{\rm rad}\|^2&=\frac{3200}{3}|v|^4,
\qquad \|D_s\|^2=\frac{100}{3}|v|^4,
\qquad (D_{\rm rad},D_s)=0.
\end{aligned}
\tag{6}
$$

The Hessian $D^2V(\mathbf T)$ acts by $6$ on $D_{\rm rad}$ and by $0$ on $D_s$. These source-block identities were checked directly on the new polynomial source in (5). No other periodic-cell block occurs.

## Green cell

Write $r=q'$, $r^2=1-q^4$, and $\mathcal J_\lambda=-\partial_t^2-\lambda q^2$. The time-dependent quadratic force is

$$
\mathcal C_a=q^3r^2(D_s+D_{\rm rad}).
\tag{7}
$$

For an integer $m\geq1$,

$$
\mathcal J_\lambda q^m
=-m(m-1)q^{m-2}+[m(m+1)-\lambda]q^{m+2}.
\tag{8}
$$

Consequently

$$
\begin{aligned}
\mathcal J_0^\dagger(q^3r^2)&=\frac q6-\frac{q^5}{30},\
\mathcal J_6^\dagger(q^3r^2)&=-\frac{q+q^5}{24}.
\end{aligned}
\tag{9}
$$

Both are the orthogonal periodic Green solutions. The first has zero mean, since it changes sign on a half period, and is therefore orthogonal to the constant kernel. The second is time even at the turning point and hence orthogonal to the time-odd kernel $r$. Thus

$$
\mathcal J^\dagger\mathcal C_a
=\left(\frac q6-\frac{q^5}{30}\right)D_s
-\frac{q+q^5}{24}D_{\rm rad}.
\tag{10}
$$

Using $\langle q^{m+4}\rangle=(m+1)\langle q^m\rangle/(m+3)$ gives

$$
\begin{aligned}
\langle q^4r^4\rangle&=\frac4{77},\
\left\langle q^3r^2,\mathcal J_0^\dagger(q^3r^2)\right\rangle
&=\frac{10}{693},\
\left\langle q^3r^2,\mathcal J_6^\dagger(q^3r^2)\right\rangle
&=-\frac4{693}.
\end{aligned}
\tag{11}
$$

The negative radial response in the last line is retained.

For every broken generator $\xi$, the bare quadratic charge vanishes pointwise:

$$
(Z_a',\xi Z_a)=(qr)'qr\,(a,\xi a)=0,
\tag{12}
$$

because $\xi$ is skew-adjoint. The response (10) is time even. The background tangent $\xi X_0'=r\xi\mathbf T$ is time odd. Hence its averaged pairing with (10) vanishes for all 26 removed directions, and

$$
d_\xi(a)=0.
\tag{13}
$$

Substituting (5), (6), (11) and (13) into the complete charge-corrected formula yields

$$
\begin{aligned}
\mathcal V_4(a)
&=\frac4{77}\,9|v|^4
+\frac12\frac{10}{693}\frac{100}{3}|v|^4
-\frac12\frac4{693}\frac{3200}{3}|v|^4\\
&=-\frac{64}{27}|v|^4,
\end{aligned}
\tag{14}
$$

which proves (1). In particular, the final coefficient is independent of $\mu$; the $\mu$ in the negative kinetic coefficient and in the mixed term (3) remains present.

## Full scalar gradient

At a turning point $q(-t)=q(t)$ and $r(-t)=-r(t)$. Define the normal involution

$$
\mathfrak R(s,c,a,b)=(s,c,-a,-b).
\tag{15}
$$

Then $Z_{\mathfrak RY}(t)=Z_Y(-t)$. The potential average and the Green pairing in the periodic-cell formula are invariant under (15), because $\mathcal J$ and its orthogonal periodic Green inverse commute with time reflection. The bare charge changes sign. The Green correction to that charge also changes sign because $\xi X_0'$ is time odd. Thus $d(\mathfrak RY)=-d(Y)$ and its quadratic charge correction is invariant. This proves the exact identity

$$
\mathcal V_4(s,c,a,b)=\mathcal V_4(s,c,-a,-b)
\tag{16}
$$

for the full scalar quartic, including the removed directions.

A term linear in either $s$ or $c$ and cubic in $(a,b)$ is odd under (15), so it vanishes. In particular $ca^3$ vanishes, even though Spin(3) representation theory alone allows coupling $V_3$ to the spin-three summand of $\operatorname{Sym}^3V_1$. This is the missing cross-gradient check that cannot be supplied merely by evaluating the pure-$a$ polynomial. It follows that

$$
\partial_s\mathcal V_4(0,0,a,b)
=\partial_c\mathcal V_4(0,0,a,b)=0.
\tag{17}
$$

The central $-I\in\operatorname{SO}(6)$ reverses $b$ and fixes $a$, so odd total $b$ degree is forbidden. The only surviving degree pattern on $s=c=0$ is therefore $a^4+a^2b^2+b^4$. The accepted mixed result gives

$$
\mathcal V_4(0,0,a,b)
=-\frac4{75}|a|^4
-\frac{8\mu}{25}|a|^2\|b\|^2+V_{4,\perp}(b).
\tag{18}
$$

For $b=xb_0$, the full perpendicular gradient is $4\beta x^3b_0$, not only its projection onto the line: the Spin(5) subgroup fixing $u$ excludes a component in $V_2\otimes u^\perp$, and the one-polarization formula $V_{4,\perp}(B\otimes u)=\beta(\operatorname{Tr}B^2)^2$, valid for every $B$, makes the remaining color gradient radial. This is the established argument in [quartic escape multiplier](quartic-escape-multiplier.md#actual-positive-ray). The mixed term in (18) also has radial $a$ and $b$ derivatives. Explicitly, on (2),

$$
\begin{aligned}
\nabla_a\mathcal V_4
&=-\frac{16}{75}|a|^2a-\frac{16\mu}{25}x^2a,\
\nabla_b\mathcal V_4
&=\left(4\beta x^3-\frac{16\mu}{25}|a|^2x\right)b_0,\
\nabla_s\mathcal V_4&=\nabla_c\mathcal V_4=0.
\end{aligned}
\tag{19}
$$

Equations (17) and (19), together with the block-scalar kinetic tensor, prove the scalar subsystem claim in (2). Its kinetic term is $-3\mu|p_a|^2/4+p_x^2/4$ in the mass-one convention. No phase-space spectral consequence is asserted here.

## Spin-three coupling

A targeted extension computes the full $c^2a^2$ coefficient. Let $C_{ijk}$ be the real fully symmetric trace-free spin-three tensor, put $C_i=(C_{ijk})_{jk}$, and set

$$
Q_c=(\operatorname{Tr}C_iC_j)_{ij},\qquad n_c=\|c\|^2=\operatorname{Tr}Q_c.
$$

With $a=a(v)$ in the tensor normalization above, the result is

$$
\boxed{
\mathcal V_{c^2a^2}
=\frac{16}{21}\bigl(3v^{\mathsf T}Q_cv-2n_c|v|^2\bigr).
}
\tag{20}
$$

Equivalently, for the mass-one spin-one vector $a=\sqrt{20/3}\,v$,

$$
\boxed{
\mathcal V_{c^2a^2}
=\frac4{35}\bigl(3a^{\mathsf T}Q_ca-2n_c|a|^2\bigr)
\leq-\frac4{175}n_c|a|^2.
}
\tag{21}
$$

Thus the mixed quartic is strictly negative when both blocks are nonzero. This is a full tensor identity, not an inference from the tetrahedral special case.

For the derivation, let $B_{ca}$ denote the coefficient of $\epsilon^2$ in $V(c+\epsilon a)$, and let $D_{ca}=D^3V(\mathbf T)[c,a]$. Direct polynomial matrix contraction with all seven $c$ and all three $v$ parameters gives

$$
D_{ca}=0,\qquad B_{ca}=-n_c|v|^2-v^{\mathsf T}Q_cv.
\tag{22}
$$

The vanishing is stronger than identifying a possible spin-two source block: that block is absent. It agrees with the accepted complete cubic cancellation of the $SCA$ tensor, but (22) is obtained directly from the new mixed source.

Use the accepted pure-$c$ source decomposition

$$
(D_{c,\rm rad})_i=\frac{n_c}{3}T_i,
\qquad (D_{c,s})_i=-5(Q_c-n_cI/3)_{ij}T_j.
\tag{23}
$$

The source for $Z=qc+\epsilon qra$ has no order-$\epsilon$ term by (22). Its pure terms are $q^3D_c$ and $\epsilon^2q^3r^2D_a$. The additional time averages are

$$
\langle q^4r^2\rangle=\frac2{21},\qquad
\langle q^3,\mathcal J_0^\dagger(q^3r^2)\rangle=\frac1{21},
\qquad
\langle q^3,\mathcal J_6^\dagger(q^3r^2)\rangle=-\frac1{42}.
\tag{24}
$$

They follow from (9). The spatial pairings are

$$
\begin{aligned}
(D_{c,s},D_{a,s})&=50\left(v^{\mathsf T}Q_cv-\frac{n_c|v|^2}{3}\right),\
(D_{c,\rm rad},D_{a,\rm rad})&=\frac{80}{3}n_c|v|^2.
\end{aligned}
\tag{25}
$$

The full bare mixed charge has time factor

$$
\bigl(qr^2-q(qr)'\bigr)(c,\xi a)
=2q^5(c,\xi a),
$$

whose average is zero. The Green response contains only the two time-even pure sources because $D_{ca}=0$; its pairing with $\xi X_0'$ vanishes by parity. Thus $d(c,a)=0$ for every broken direction, and no mixed charge term has been omitted.

Combining (22)–(25), the mixed coefficient is

$$
\frac2{21}B_{ca}
+\frac1{21}(D_{c,s},D_{a,s})
-\frac1{42}(D_{c,\rm rad},D_{a,\rm rad}),
$$

which reduces to (20).

For the inequality in (21), fix a unit direction $e$ and regard $e^{\mathsf T}Q_ce$ as a quadratic form on the seven-dimensional spin-three space with its trace norm. Its exact relative eigenvalues are

$$
0\ (2),\qquad \frac13\ (2),\qquad
\frac8{15}\ (2),\qquad \frac35\ (1),
\tag{26}
$$

where parentheses indicate multiplicity. They follow either from the axial weight decomposition or the exact seven-coordinate quadratic forms checked in the new script. Rotation covariance then gives $0\leq Q_c\leq(3/5)n_cI$. Hence $3a^{\mathsf T}Q_ca-2n_c|a|^2\leq-n_c|a|^2/5$, proving (21). The extremal ratio $3/5$ is attained by the zonal cubic with polynomial $2z^3-3zx^2-3zy^2$ when $a$ is axial.

As a concrete normalization check on the new coefficient, this zonal tensor has $n_c=10$, $Q_c=\operatorname{diag}(2,2,6)$; for $v=e_3$, the bare mixed coefficient is $-16$ and (20) is $-32/21$. At the previously established tetrahedral tensor, $Q_c=n_cI/3$, (21) specializes to $-4n_c|a|^2/35$, in agreement with the earlier value without rerunning its certificate.

The plane $s=b=0$ is itself invariant under the full scalar force: central $-I\in\operatorname{SO}(6)$ excludes its $b$ gradient, and canonical conjugation fixes $s$ while reversing $c,a$, excluding a term linear in $s$ and cubic in $(c,a)$. Time reflection excludes $c^3a$ and $ca^3$. Thus its complete scalar potential is the accepted pure-$c$ quartic plus (20) and (1). This statement still concerns the scalar classical operator only.

## Computation and scope

The focused new script [active-spin-one-quartic.py](active-spin-one-quartic.py) evaluates (5)–(6) for symbolic $v$, checks their actual Hessian blocks, applies the elementary Green identities and periodic moments, and verifies the exact coefficient $-4/75$. Its targeted extension verifies (20), (22), (25), and (26) on the complete $7\times3$ parameter tensor. It runs with `uv run --with sympy python research/bfss-higher-rank-excited-states/work/active-spin-one-quartic.py`; the successful [output](active-spin-one-quartic.txt) is recorded. It does not recompute the existing mixed $a^2b^2$ result. The zero-charge and full-gradient conclusions are the analytic parity arguments above.

The complete quantum operator still contains all 45 derivatives, the stabilizer and half-return covariance, and the matrix terms $\mathcal F_1(s)+\mathcal F_r(b)$. A classical invariant lower-dimensional scalar configuration space has zero measure in the normal Hilbert space. In particular neither (2) nor its two-coordinate specialization defines a quantum reducing subspace, and the fermion term has not been compressed to a fixed seed. Whether this scalar subsystem supports a useful construction for the full inherited operator requires additional analysis.
