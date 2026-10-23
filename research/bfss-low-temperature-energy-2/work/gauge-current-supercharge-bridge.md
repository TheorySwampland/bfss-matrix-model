# Gauge current and supercharge bridge

The residual after full gauge-current cancellation and the slow supercharge in balanced transport satisfy one exact operator identity. The relation is an anticommutator with the original supercharge. It does not identify their ordinary thermal expectations, nor produce an additional rank-linear Cartan contact.

This note keeps the full gauge term inside that relation. Its ordinary KMS estimate must not be substituted for an estimate with extra supercharge or energy insertions.

## Individual current

For a smooth invariant gradient field \(B\), define on the physical compact core

\[
C_{B,\nu}=\sqrt N\,B\cdot c_\nu,\qquad
J_{B,\nu}=i[Q_\nu,C_{B,\nu}],\qquad
G_B=\frac12\{B,p\},
\tag{1}
\]

where \(c_{\nu,Ia}=\Gamma^I_{\nu\beta}\psi_\beta^a\). The original physical square identity and the gradient probe identity give, for each spinor label \(\nu\),

\[
Q_\nu^2=H_0,\qquad
\{Q_\nu,C_{B,\nu}\}=G_B.
\tag{2}
\]

Let \(H=DB\), \(r=X-B\), and let
\(Q_{{\rm s},\nu}=K_{H,\nu}+L_\nu(r)-L_\nu(B)\)
be the operator in [balanced supercharge split](balanced-supercharge-split.md). Quadratic polarization gives
\(L(r)-L(B)=L(X)-dL_X[B]\).
The complete symmetric kinetic commutator is
\(i[Q_\nu,G_B]=K_{H,\nu}-dL_{X,\nu}[B]\).
Consequently

\[
\boxed{
Q_{{\rm s},\nu}
=L_\nu+i[Q_\nu,G_B]
=L_\nu+i[H_0,C_{B,\nu}]
=L_\nu+\{Q_\nu,J_{B,\nu}\}.}
\tag{3}
\]

The two algebraic steps are
\([Q,\{Q,C\}]=[Q^2,C]\) and
\(\{Q,i[Q,C]\}=i[Q^2,C]\).
Thus every scalar connection, angular term, and Yukawa term is included in (3).

## Gauge and complementary part

Use the full-inertia filter and cubic from [full-inertia fermionic current](full-inertia-fermionic-current.md). Its notation is
\(\zeta_\nu=B\cdot c_\nu\), \(K_{\nu,R}\) for the odd cubic, and

\[
\mathcal E_g
=-\frac12\sum_\nu[\zeta_\nu,K_{\nu,R}],
\qquad
\overline J_B
=\mathcal E_g+\mathcal C_h+T_h+J_{L,B}.
\tag{4}
\]

A bar denotes the average over sixteen spinor labels. Define individual even operators

\[
E_{g,\nu}=-8[\zeta_\nu,K_{\nu,R}],
\qquad
\mathcal R_\nu=J_{B,\nu}-E_{g,\nu}.
\tag{5}
\]

Then
\(\overline E_g=\mathcal E_g\) and
\(\overline{\mathcal R}=\mathcal C_h+T_h+J_{L,B}\).
This definition does not assign the same scalar gauge contact separately to every spinor label; the full spatial-spin trace in the gauge-current proof is still respected.

Equation (3) becomes the exact bridge

\[
\boxed{
Q_{{\rm s},\nu}
=L_\nu+\{Q_\nu,E_{g,\nu}\}
+\{Q_\nu,\mathcal R_\nu\}.}
\tag{6}
\]

In particular the complementary current is not discarded. Nor may the estimate of \(\langle\overline E_g\rangle\) alone be used to discard its anticommutator in (6).

## Thermal stress

In the original physical Gibbs state at \(\beta,s>0\), write

\[
c_0=\frac1{16N^2}\sum_\nu
\operatorname{Re}\langle Q_\nu Q_{{\rm s},\nu}\rangle,
\qquad
u_0=\frac{\langle H_0\rangle}{N^2}.
\]

Anticommuting (3) once more with \(Q_\nu\) yields

\[
\begin{aligned}
\{Q_\nu,Q_{{\rm s},\nu}\}
&=\{Q_\nu,L_\nu\}
+\{H_0,J_{B,\nu}\}
+2Q_\nu J_{B,\nu}Q_\nu.
\end{aligned}
\tag{7}
\]

Since the spinor average of \(\{Q_\nu,L_\nu\}\) is
\(\mathcal F+2V\), the corresponding expectation is

\[
\boxed{
2c_0
=\frac{\langle\mathcal F+2V\rangle}{N^2}
+\frac1{16N^2}\sum_\nu
\left\langle
\{H_0,J_{B,\nu}\}+2Q_\nu J_{B,\nu}Q_\nu
\right\rangle.}
\tag{8}
\]

Replacing \(J_{B,\nu}\) by \(E_{g,\nu}+\mathcal R_\nu\) in (8) displays the gauge and complementary contributions with precisely the required energy insertions. Their ordinary expectations are different quantities.

There is also the useful stationary form

\[
2c_0
=\frac{\langle\mathcal F+2V+sN X\cdot B\rangle}{N^2}.
\tag{9}
\]

It follows either from (3) and
\(\{Q,[H_0,C_B]\}=[H_0,G_B]\), or from the hypervirial identity, keeping the regulator term. Together with the uniform dilation identity, it reproduces the relation proved in [finite balanced transport square](finite-balanced-transport-square.md):

\[
\boxed{
\beta\langle w\rangle
=\frac{\beta}{2s}(3c_0-u_0)
+\frac{3\beta}{2}
\left(\langle w\rangle-\frac{\langle X\cdot B\rangle}{2N}\right).}
\tag{10}
\]

For the smooth Moreau field the final term has the established mass-integrable source bound. The unresolved signed thermal quantity remains the temperature difference of \(\beta(3c_0-u_0)\). Equation (8) specifies how a gauge-current cancellation would have to enter that quantity.

## Spectral distinction and scope

The distinction can be expressed without selecting a discrete eigenbasis. In the spectral representation of the self-adjoint physical \(Q_\nu\), the map
\(J\mapsto\{Q_\nu,J\}\) multiplies a spectral block by \(q+q'\). On bounded spectral windows, (3) therefore reads

\[
(Q_{{\rm s},\nu}-L_\nu)(q,q')
=(q+q')J_{B,\nu}(q,q'),
\qquad
J_{B,\nu}(q,q')
=i(q-q')C_{B,\nu}(q,q').
\tag{11}
\]

Opposite-sign, equal-magnitude supercharge blocks are not recovered by division by \(q+q'\). In terms of \(H_0=Q_\nu^2\), they are equal-energy blocks. This is the exact algebraic reason that a bound on the slow square does not by itself give an ordinary-current bound. At positive regulator the Gibbs density also need not commute with \(Q_\nu\), so no diagonal trace reduction has been assumed.

A rank-linear Cartan contribution is visible in a regular commuting reference after its gauge tangent is removed. It is not an additional operator term in (6), and the regularized Moreau field may have noncommuting transition regions. No rank bound on its full Hessian is used here. The bridge (6) is unconditional on the physical core; controlling its signed thermal correlations requires the corresponding weighted or spectral estimate, rather than a termwise normal-contact bound.
