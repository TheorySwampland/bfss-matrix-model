# Radial reference current response

The linear term in the full radial Dyson expansion is an exact Duhamel pairing in the positive-square reference Gibbs state. It differs from an ordinary radial virial expression by a retained radial commutator. On an exterior Dirichlet domain, the uncut current additionally has a boundary-pressure term. A current cutoff that vanishes near the Dirichlet wall removes that boundary term.

This note records these exact identities. It does not assert that the commutator error or the localized radial kinetic term is already small uniformly in rank and mass. The [entry](../ENTRY.md) was read in full. The inputs are the [polar algebra](polar-supercharge-form.md), [angular graph bound](angular-reflection-entropy.md), and the full radial perturbation treated in [exterior radial current Dyson](exterior-radial-current-dyson.md).

## Reference family

Fix a supercharge index. Use

\[
\eta=\frac1{2N},\qquad
S(y)=iU A(y),\qquad M(y)=S(y)^2,
\qquad V(y)=-\eta S'(y).
\tag{1}
\]

Let \(I=(a,b)\subset(0,\infty)\), allowing \(b=\infty\). The reference Hamiltonian and its actual curvature perturbation are

\[
H_{\mathrm{ref},I}
=T_{\mathrm{rad},I}+M(y)+sN^2y^2,
\qquad T_{\mathrm{rad},I}=-\eta^2\partial_y^2,
\qquad H_{t,I}=H_{\mathrm{ref},I}+tV.
\tag{2}
\]

At finite endpoints these are Dirichlet form restrictions. At an original endpoint \(a=0\), the inherited physical Friedrichs condition is retained. The reference is positive and the mass is strictly positive. The unitary \(U\) is independent of \(y\), preserves the interval form domain, and satisfies

\[
UH_{\mathrm{ref},I}U=H_{\mathrm{ref},I},
\qquad UVU=-V,\qquad USU=-S.
\tag{3}
\]

Write \(\rho_{\mathrm{ref},I}=Z_{\mathrm{ref},I}^{-1}e^{-\beta H_{\mathrm{ref},I}}\), and use

\[
\mathscr D_{\mathrm{ref}}(X,Y)
=\int_0^1
\operatorname{Tr}
\bigl(\rho_{\mathrm{ref},I}^{1-u}X
\rho_{\mathrm{ref},I}^uY\bigr)\,du.
\tag{4}
\]

For a real radial cutoff \(f\), put \(h(y)=yf(y)\). The odd normalized current and the full source current are

\[
\widehat J_f=-\frac{hS}{\eta N^2},
\qquad
\frac{J_f}{N^2}
=\frac{h'}{2N^2}+\widehat J_f.
\tag{5}
\]

The second formula is the exact current of the source \(C_f=Nyf(y)U\). It retains its contact term. For \(f=1\), it becomes \(J/N^2=1/(2N^2)-2yS/N\).

## Exact linear response

The \(U\)-symmetry makes both \(\langle V\rangle_{\mathrm{ref}}\) and \(\langle\widehat J_f\rangle_{\mathrm{ref}}\) zero. Hence

\[
\boxed{
\mathcal L_{f,I}
:=
\left.\frac d{dt}
\langle\widehat J_f\rangle_{t,I}\right|_{t=0}
=-\frac{\beta}{N^2}
\mathscr D_{\mathrm{ref}}(hS,S').
}
\tag{6}
\]

This is a full radial pairing. In particular, \(S\) does not commute with the reference Hamiltonian:

\[
[H_{\mathrm{ref},I},hS]
=[T_{\mathrm{rad},I},hS].
\tag{7}
\]

The commutator first acts on the smooth Dirichlet core. Let

\[
\Lambda(y)=iU L(y),
\]

where \(L\) is the quadratic multiplication part of the original supercharge. The exact homogeneity \(S'=(-S+3\Lambda)/y\) gives

\[
(hS)'=yf'S+3f\Lambda.
\]

Thus, with \(p=-i\partial_y\) used only in differential expressions,

\[
\boxed{
C_h:=[H_{\mathrm{ref},I},hS]
=-i\eta^2
\{yf'S+3f\Lambda,p\}.
}
\tag{8}
\]

No self-adjoint half-line momentum is assumed.

To express the difference between Duhamel and equal-time pairings, set

\[
F(u)=\operatorname{Tr}
\bigl(\rho_{\mathrm{ref},I}^{1-u}
hS\,\rho_{\mathrm{ref},I}^u S'\bigr).
\]

Differentiation in \(u\), followed by integration by parts, gives

\[
\begin{aligned}
\mathscr D_{\mathrm{ref}}(hS,S')
-\frac12\langle\{hS,S'\}\rangle_{\mathrm{ref}}
&=\beta\int_0^1
\left(\frac12-u\right)
\operatorname{Tr}
\bigl(\rho_{\mathrm{ref},I}^{1-u}
C_h\,\rho_{\mathrm{ref},I}^uS'\bigr)\,du.
\end{aligned}
\tag{9}
\]

Since \(h\) commutes with every angular fiber operator,

\[
\{hS,S'\}=hM'.
\]

Therefore

\[
\boxed{
\mathcal L_{f,I}
=-\frac{\beta}{2N^2}
\langle hM'\rangle_{\mathrm{ref}}
+\mathcal E_{f,I},
}
\tag{10}
\]

where the exact retained error is

\[
\boxed{
\mathcal E_{f,I}
=-\frac{\beta^2}{N^2}\int_0^1
\left(\frac12-u\right)
\operatorname{Tr}
\bigl(\rho_{\mathrm{ref},I}^{1-u}
C_h\,\rho_{\mathrm{ref},I}^uS'\bigr)\,du.
}
\tag{11}
\]

The integral is real; taking its real part explicitly gives the same formula. When the displayed thermal graph norms are finite, Duhamel Cauchy--Schwarz and the logarithmic-mean inequality imply

\[
\boxed{
|\mathcal E_{f,I}|
\le\frac{\beta^2}{2N^2}
\left\langle C_h^\dagger C_h\right\rangle_{\mathrm{ref}}^{1/2}
\left\langle(S')^2\right\rangle_{\mathrm{ref}}^{1/2}.
}
\tag{12}
\]

For the anti-Hermitian \(C_h\), apply the Hermitian Duhamel inequality to \(iC_h\). The factor \(1/2\) comes from \(|1/2-u|\le1/2\). Equations (9)--(12) can first be proved with finite energy and spatial cutoffs; the stated thermal graph bounds are the condition for removing them. A bound on the mean reference energy alone does not supply the first norm in (12).

## Virial with an interior cutoff

Suppose \(f\) is smooth and \(h=yf\) vanishes near every finite Dirichlet endpoint. It may equal \(y\) at large radius when \(b=\infty\); the positive mass permits the usual additional cutoff at infinity and its removal under finite thermal moments. The generator

\[
G_h=\frac12(hp+ph)
\]

then preserves the Dirichlet boundary condition. Its virial commutator is

\[
i[H_{\mathrm{ref},I},G_h]
=2\eta^2p h'p-\frac{\eta^2}{2}h'''
-hM'-2sN^2yh.
\tag{13}
\]

Taking the Gibbs expectation gives

\[
\boxed{
-\frac{\beta}{2N^2}\langle hM'\rangle_{\mathrm{ref}}
=
\beta s\langle y^2f\rangle_{\mathrm{ref}}
-\frac{\beta\eta^2}{N^2}
\langle p h'p\rangle_{\mathrm{ref}}
+\frac{\beta\eta^2}{4N^2}
\langle h'''\rangle_{\mathrm{ref}}.
}
\tag{14}
\]

In particular, on \(I=(R,\infty)\) one may take \(f(y)=\chi(y/R)\), with \(\chi=0\) near \([0,1]\) and \(\chi=1\) on \([2,\infty)\). Then \(h'\) is bounded uniformly in \(R\), \(h'''=O(R^{-2})\), and there is no boundary-pressure term. Combining (10) and (14) yields the exact reference linear-response decomposition

\[
\boxed{
\begin{aligned}
\mathcal L_{f,I}
={}&\beta s\langle y^2f\rangle_{\mathrm{ref}}
-\frac{\beta\eta^2}{N^2}
\langle p h'p\rangle_{\mathrm{ref}}\\
&+\frac{\beta\eta^2}{4N^2}
\langle h'''\rangle_{\mathrm{ref}}
+\mathcal E_{f,I}.
\end{aligned}}
\tag{15}
\]

The radial kinetic term and the commutator term remain explicit. The current contact \(h'/(2N^2)\) from (5) is separate from this odd linear-response coefficient.

## Uncut Dirichlet pressure

For \(f=1\), the generator \(yp\) does not preserve a positive finite Dirichlet endpoint. Its missing contribution can be recorded without choosing a boundary trace formula. Define

\[
F_{\mathrm{ref},I}(\beta,s)
=N^{-2}\log Z_{\mathrm{ref},I}(\beta,s).
\]

Dilate the domain \(I\) to \(e^\theta I\). Pulling the dilated operator back to the fixed interval gives

\[
e^{-2\theta}T_{\mathrm{rad},I}
+M(e^\theta y)+sN^2e^{2\theta}y^2.
\]

Consequently the exact domain derivative is

\[
(a\partial_a+b\partial_b)\log Z_{\mathrm{ref},I}
=2\beta\langle T_{\mathrm{rad}}\rangle_{\mathrm{ref}}
-\beta\langle yM'\rangle_{\mathrm{ref}}
-2\beta sN^2\langle y^2\rangle_{\mathrm{ref}}.
\tag{16}
\]

An infinite endpoint contributes no term. Equations (10) and (16) therefore give

\[
\boxed{
\mathcal L_{1,I}
=\beta s\langle y^2\rangle_{\mathrm{ref}}
-\frac{\beta}{N^2}
\langle T_{\mathrm{rad}}\rangle_{\mathrm{ref}}
+\frac12(a\partial_a+b\partial_b)
F_{\mathrm{ref},I}
+\mathcal E_{1,I}.
}
\tag{17}
\]

For the exterior interval, the boundary term is \(R\partial_R F_{\mathrm{ref},(R,\infty)}/2\). It cannot be discarded on the ground that the radial kinetic coefficient is small. The cutoff construction in (14)--(15) removes it by preserving the boundary condition, rather than by asserting it is negligible.

## Remaining use

The exterior Dyson theorem controls the cubic curvature remainder for \(f\widehat J\), with the full radial kinetic operator retained. Equations (15) and (17) identify its leading coefficient. A transfer back to the full Gibbs state still needs a comparison of the cutoff heat/current traces with the exterior Dirichlet traces. A rank-vanishing replacement of the Duhamel coefficient by its virial term additionally needs control of (12) and of the localized radial kinetic term. None of these statements follows merely by freezing the angular operator at a radius.
