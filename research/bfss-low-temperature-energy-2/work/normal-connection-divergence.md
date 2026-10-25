# Normal connection divergence

The nonlinear normal vector field in the exact Gauss completion has a divergence bounded at the required inverse-gap scale. The estimate uses a Hilbert–Schmidt duality contraction for the differentiated \(B^*B\) term. It introduces no extra factor of the normal dimension.

The [entry](../ENTRY.md) was read in full, and the style-markdown skill was applied. This is a new finite-dimensional deduction without independent review. Its geometric input is the connection in [moving normal slice density](moving-normal-slice-density.md). The statement concerns the divergence of the original vector field in the reference measure \(db\,dY\); it does not replace that derivative by a symmetrized momentum.

## Fixed normal fiber

Fix a block-diagonal background \(b\) of total rank \(n\), with offblock real color space \(\mathfrak m\), slow space \(\mathcal K=\mathfrak k^9\), and

\[
G=G_b,
\qquad M=G^*G\succeq g^2I,
\qquad U=GM^{-1/2},
\qquad \mathcal E=\ker G^*\subset\mathfrak m^9.
\tag{1}
\]

Write \(P_E\) and \(P_k\) for the orthogonal projections onto \(\mathcal E\) and \(\mathcal K\), respectively. The ambient real vector space is \(\mathcal X=\mathfrak{su}(n)^9\). For an orthonormal basis \(e_t\) of \(\mathfrak m\), put

\[
w_t=M^{-1/2}e_t,
\qquad
J_tz=G_z w_t=([z_I,w_t]_R)_I,
\qquad
\mathscr Z(z)e_t=J_tz.
\tag{2}
\]

Each \(J_t\) is skew-adjoint on \(\mathcal X\). For \(Y\in\mathcal E\), define

\[
A=U^*\mathscr Z(Y),
\qquad B=P_k\mathscr Z(Y),
\qquad C=P_E\mathscr Z(Y).
\tag{3}
\]

The constraint \(G_b^*Y=0\) makes \(A\) symmetric. Assume

\[
\|A\|,\|B\|,\|C\|\le\kappa<1.
\tag{4}
\]

The operator-norm tube in the geometric application supplies \(\kappa=6K/g\). Set

\[
L=I+A,
\qquad Q=L^2+B^*B,
\qquad S=Q^{-1},
\qquad T=S(I+L).
\tag{5}
\]

Then \(L\succeq(1-\kappa)I\). In particular

\[
\|L\|\le\ell:=1+\kappa,
\qquad
\|S\|\le s_0:=(1-\kappa)^{-2},
\qquad
\|T\|\le t_0:=(2+\kappa)s_0.
\tag{6}
\]

The nonlinear correction to the slow horizontal lift is the map

\[
\boxed{R(Y)=CTB^*:\mathcal K\longrightarrow\mathcal E.}
\tag{7}
\]

For a slow direction \(v\), its normal vector field is \(R_v(Y)=R(Y)v\). The vector \(\operatorname{div}_Y R\in\mathcal K\) is defined by

\[
\langle\operatorname{div}_Y R,v\rangle
=\operatorname{div}_Y R_v
=\sum_\mu\langle z_\mu,dR[Y](z_\mu)v\rangle,
\tag{8}
\]

where \(z_\mu\) is any orthonormal basis of \(\mathcal E\).

## Two bracket contractions

Let

\[
\alpha^2=\frac{2n}{g^2}.
\tag{9}
\]

The trace-metric Casimir identity, the restriction to offblock color, and \(M^{-1}\preceq g^{-2}I\) imply the row and column bounds

\[
\sum_tJ_t^*J_t\preceq\alpha^2I,
\qquad
\sum_tJ_tJ_t^*\preceq\alpha^2I,
\qquad
\|\mathscr Z(Y)\|_{\rm HS}\le\alpha|Y|.
\tag{10}
\]

For any matrix \(D\) on \(\mathfrak m\), define the vector

\[
\mathcal F_D(Y)=\sum_{t,s}D_{ts}J_tP_EJ_sY.
\tag{11}
\]

The first two bounds in (10), applied to the corresponding row and column operators, give

\[
\boxed{\|\mathcal F_D(Y)\|\le\alpha^2\|D\|\,|Y|.}
\tag{12}
\]

The second contraction concerns the map from weighted color to Hilbert–Schmidt operators:

\[
u\longmapsto
P_k\operatorname{ad}_R(M^{-1/2}u)\big|_{\mathcal E}.
\]

The sign of this map relative to (2) is immaterial for its norm. On nine spatial copies, the full adjoint Hilbert–Schmidt identity gives

\[
\left\|P_k\operatorname{ad}_R(M^{-1/2}u)
\big|_{\mathcal E}\right\|_{\rm HS}^2
\le18n\|M^{-1/2}u\|^2
\le9\alpha^2|u|^2.
\tag{13}
\]

Consequently, if \(D:\mathcal E\to\mathcal K\) is Hilbert–Schmidt and

\[
q_t=\operatorname{Tr}_{\mathcal E}
\left[(P_kJ_t|_{\mathcal E})^*D\right],
\]

then duality yields

\[
\boxed{|q|\le3\alpha\|D\|_{\rm HS}.}
\tag{14}
\]

There is no \(\sqrt{\dim\mathcal E}\) in (14). It is the operator norm of the entire color-to-Hilbert–Schmidt map that is estimated.

## Differentiated rational coefficient

At fixed \(b\), write \(dA_\mu=dA[z_\mu]\), and similarly for \(B,C,T\). Since the maps in (3) are linear in \(Y\),

\[
dA_\mu=U^*\mathscr Z(z_\mu),
\qquad
dB_\mu=P_k\mathscr Z(z_\mu),
\qquad
dC_\mu=P_E\mathscr Z(z_\mu).
\tag{15}
\]

The matrices \(dA_\mu\) are symmetric because \(z_\mu\in\mathcal E\). Differentiation of \(T^*=(I+L)S\) gives the exact identity

\[
\boxed{
dT_\mu^*
=dA_\mu S
-T^*\left[dA_\mu L+LdA_\mu
+dB_\mu^*B+B^*dB_\mu\right]S.
}
\tag{16}
\]

Define

\[
q=\sum_\mu dT_\mu^*C^*z_\mu.
\tag{17}
\]

Every contraction in (16) is controlled as follows. For an arbitrary color matrix \(D\), direct expansion of the spatial indices gives

\[
\begin{aligned}
\sum_\mu dA_\mu D C^*z_\mu
&=U^*\mathcal F_D(Y),\\
\sum_\mu dB_\mu D C^*z_\mu
&=P_k\mathcal F_D(Y).
\end{aligned}
\tag{18}
\]

Thus the \(dA\,L\), \(L\,dA\), and \(B^*dB\) terms are bounded immediately by (12).

For the remaining term, put

\[
q_B=\sum_\mu dB_\mu^*BSC^*z_\mu.
\]

Its \(t\)-th coordinate is precisely

\[
(q_B)_t
=\operatorname{Tr}_{\mathcal E}
\left[(P_kJ_t|_{\mathcal E})^*(BSC^*)\right].
\tag{19}
\]

Apply (14), then use \(\|B\|\le\kappa\), (6), and \(\|C\|_{\rm HS}\le\alpha|Y|\):

\[
\boxed{
|q_B|
\le3\alpha\|BSC^*\|_{\rm HS}
\le3\kappa s_0\alpha^2|Y|.
}
\tag{20}
\]

Equations (16)–(20) establish the explicit, nonoptimized bound

\[
\boxed{
|q|\le
\alpha^2|Y|s_0\left[1+t_0(2+6\kappa)\right].
}
\tag{21}
\]

In particular, the differentiated inverse contributes only constants depending on \(\kappa\). No commutation among \(L,B^*B,S\), or their derivatives is used.

## Divergence estimate

Differentiate (7) and use (8). The term containing \(dC\) vanishes, because each projected linear gauge field is divergence-free:

\[
\sum_\mu dC_\mu^*z_\mu=0,
\qquad
\operatorname{Tr}_{\mathcal E}(P_EJ_tP_E)=0.
\tag{22}
\]

The term containing \(dB^*\) is \(P_k\mathcal F_{T^*}(Y)\), by (18). The middle term is \(Bq\). Therefore

\[
\boxed{
\operatorname{div}_Y R
=P_k\mathcal F_{T^*}(Y)+Bq.
}
\tag{23}
\]

Combining (6), (12), and (21) gives

\[
\boxed{
\|\operatorname{div}_Y R\|
\le c_{\rm div}(\kappa)\frac{2n}{g^2}|Y|,
\qquad
c_{\rm div}(\kappa)
=t_0+\kappa s_0\left[1+t_0(2+6\kappa)\right].
}
\tag{24}
\]

This proves the required estimate uniformly in the child ranks and in the largest eigenvalue of \(M\). On each compact interval \(0\le\kappa\le\kappa_*<1\), the displayed constant is uniform.

For the block split, let \(q_*=n-\max_p n_p\) and \(\Delta=n^2-\sum_p n_p^2\). Every offblock \(Y_I\) has rank at most \(2q_*\), so the operator-norm tube gives

\[
|Y|^2\le18q_*K^2,
\qquad nq_*\le\Delta.
\tag{25}
\]

Thus (24) also implies

\[
\boxed{
\|\operatorname{div}_Y R\|^2
\le C_{\kappa_*}\frac{n\Delta}{g^2}
\quad\text{if }6K/g\le\kappa_*.
}
\tag{26}
\]

## Operator scope

The orthogonal normal-frame horizontal derivatives \(D_a\) have zero divergence for \(db\,dY\). Hence the full modified vector field \(V_a=D_a+R_a\cdot\nabla_Y\) satisfies \(\operatorname{div}V_a=\operatorname{div}_YR_a\), exactly the quantity bounded above. This estimate can be paired with the logarithmic density derivative in the integration-by-parts expansion of the original unsymmetrized quadratic form.

If one instead introduces the symmetric half-divergence momentum \(-i(V_a+\tfrac12\operatorname{div}V_a)\), its square has additional scalar terms involving \(V_a(\operatorname{div}V_a)\). Equation (24) does not by itself control that derivative. No such replacement is used in this lemma, and no assertion about the full slow-supercharge square follows from the divergence bound alone.
