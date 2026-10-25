# Connection heat selection

A common fast thermal envelope still gives a joint heat bound in the presence of a unitary slow connection, provided the slow auxiliary heat estimate is uniform for that connection. Commutation of the connection with the fixed fast reference operator does not supply this additional estimate. Even for a trivial gauge group and a one-dimensional auxiliary space, adding a flat scalar connection can increase the heat trace by an arbitrarily large factor when the slow potential is matrix valued and positive.

The [entry](../ENTRY.md) was read in full, and the Markdown style skill was applied. This note supplements the frozen [equivariant fiber heat selection](equivariant-fiber-heat-selection.md) without changing it. The construction below is an obstruction to a general inference, not a counterexample to a BFSS estimate with its actual geometric and analytic hypotheses.

## Exact sufficient assumption

Let \(\mathscr H_s=L^2(X;E)\), let \(\mathscr V\) be the fixed auxiliary representation, and let \(P_K\) project onto their joint invariant space. Consider the equivariant connected slow operator

\[
T_{\mathcal A}
=\kappa(\nabla+\mathcal A)^*(\nabla+\mathcal A)
+V_s\otimes I_{\mathscr V},
\tag{1}
\]

where \(V_s\) acts on the slow fiber and \(\mathcal A\) is a unitary connection on the full joint fiber \(E\otimes\mathscr V\). The connection may couple the slow and fast Clifford factors; it need not act only on the auxiliary fiber. All expressions below require their self-adjoint form realizations and finite indicated traces. Define the positive auxiliary operator

\[
\mathcal S_{\beta,\mathscr V,\mathcal A}
=\operatorname{Tr}_{\mathscr H_s}
\left[P_K e^{-\beta T_{\mathcal A}}\right].
\tag{2}
\]

The sufficient strengthened induction hypothesis is

\[
\boxed{
\mathcal S_{\beta,\mathscr V,\mathcal A}
\preceq A_s^{\rm conn}(\beta)I_{\mathscr V}
}
\tag{3}
\]

uniformly over the auxiliary representations and the particular class of connections that arise in the induction. The connection class and the allowed dependence of \(A_s^{\rm conn}\) must be specified. The usual representation multiplicity estimate establishes (3) only for \(\mathcal A=0\).

Let \(B(x)\) be the equivariant fast operator and suppose there is a fixed positive trace-class envelope

\[
e^{-\beta B(x)}\preceq D_\beta
\quad\text{for all }x,
\qquad [D_\beta,K]=0.
\tag{4}
\]

Golden–Thompson on the joint invariant space, followed by (4) and (3), gives

\[
\begin{aligned}
\operatorname{Tr}_{\rm inv}e^{-\beta(T_{\mathcal A}+B)}
&\le\operatorname{Tr}\left[P_K e^{-\beta T_{\mathcal A}}e^{-\beta B}\right]\\
&\le\operatorname{Tr}_{\mathscr V}
\left[\mathcal S_{\beta,\mathscr V,\mathcal A}D_\beta\right]\\
&\le A_s^{\rm conn}(\beta)\operatorname{Tr}_{\mathscr V}D_\beta.
\end{aligned}
\tag{5}
\]

The middle inequality uses positivity of \(P_K e^{-\beta T_{\mathcal A}}\). It does not require \(D_\beta\) to commute with the connection. A weaker sufficient premise for this particular envelope is exactly the weighted estimate

\[
\boxed{
\operatorname{Tr}_{\mathscr V}
\left[\mathcal S_{\beta,\mathscr V,\mathcal A}D_\beta\right]
\le A_s^{\rm conn}(\beta)\operatorname{Tr}_{\mathscr V}D_\beta.
}
\tag{6}
\]

The operator bound (3) is the natural version when the induction must carry every positive auxiliary weight. Positivity and equivariance make (3) equivalent to (6) for every positive trace-class \(K\)-invariant auxiliary weight. This equivalence concerns the weighted product trace in (6), rather than a separately asserted factorization of the connected Hamiltonian.

If a fixed auxiliary energy \(R\) is \(K\)-invariant and \(T_{\mathcal A}\) strongly commutes with \(I\otimes R\), then (3) also implies the following estimate. Commutation of the connection coefficients with \(I\otimes R\) supplies this hypothesis only with compatible operator domains.

\[
\operatorname{Tr}_{\rm inv}
e^{-\beta(T_{\mathcal A}+I\otimes R)}
\le A_s^{\rm conn}(\beta)\operatorname{Tr}_{\mathscr V}e^{-\beta R}.
\tag{7}
\]

This commutation justifies the factorization used in (7). It does not prove the connected heat estimate (3), or identify its prefactor with the flat one.

## A positive matrix potential

Take \(K\) trivial and a circle parameter \(\theta\in[0,2\pi]\). Slow wavefunctions are periodic \(\mathbb C^2\)-valued functions. For a fixed \(V>0\), let

\[
U(\theta)=e^{-i\theta\sigma_y/2},
\qquad
F(\theta)=U(\theta)
\begin{pmatrix}0&0\\0&V\end{pmatrix}
U(\theta)^*.
\tag{8}
\]

Although \(U(2\pi)=-U(0)\), the positive rank-one potential \(F\) is smooth and periodic. On a circle with length scale \(L\), define

\[
H_a(L)=L^{-2}\left[(-i\partial_\theta+a)^2+F(\theta)\right].
\tag{9}
\]

Here \(a\) is a scalar unitary connection. It can act on a one-dimensional auxiliary factor, so it commutes with every auxiliary reference energy; take \(R=0\).

Under \(\psi=U\phi\), the transformed spinor \(\phi\) is antiperiodic, and

\[
U^*(-i\partial_\theta+a)U
=-i\partial_\theta+a-\frac12\sigma_y.
\tag{10}
\]

Thus its Fourier momenta are \(m\in\mathbb Z+1/2\). For \(q=m+a\), the two exact eigenvalues are

\[
\boxed{
\lambda_\pm(q;L)
=L^{-2}\left[
q^2+\frac14+\frac V2
\pm\sqrt{q^2+\frac{V^2}{4}}
\right].
}
\tag{11}
\]

Set \(V=4\). The lower branch is strictly increasing as a function of \(q^2\), since

\[
\frac{d}{d(q^2)}
\left(q^2+\frac94-\sqrt{q^2+4}\right)
=1-\frac1{2\sqrt{q^2+4}}>0.
\tag{12}
\]

For the unconnected operator \(a=0\), the smallest \(|q|\) is \(1/2\), and its ground energy and multiplicity are

\[
E_0(L)=\frac{5-\sqrt{17}}{2L^2},
\qquad d_0=2.
\tag{13}
\]

For the flat connection \(a=1/2\), the allowed \(q\)'s are integers. Its ground energy and multiplicity are

\[
E_{1/2}(L)=\frac1{4L^2},
\qquad d_{1/2}=1.
\tag{14}
\]

The upper branch lies strictly above these minima. Therefore, for every fixed \(\beta>0\), compact-resolvent heat asymptotics applied with \(\beta/L^2\to\infty\) yield

\[
\boxed{
\frac{\operatorname{Tr}e^{-\beta H_{1/2}(L)}}
{\operatorname{Tr}e^{-\beta H_0(L)}}
=\frac12\exp\left[
\frac{\beta(9-2\sqrt{17})}{4L^2}
\right](1+o(1))
\longrightarrow\infty.
}
\tag{15}
\]

The coefficient \((9-2\sqrt{17})/4\) is positive. No constant independent of \(L\) can therefore compare the connected heat trace with the unconnected one.

For trivial \(K\), the flat representation multiplicity bound is simply the scalar slow trace bound, and it may be taken with the valid prefactor \(A_s(\beta,L)=\operatorname{Tr}e^{-\beta H_0(L)}\). The auxiliary factor in this example has dimension one, \(R=0\), and fast heat envelope \(D_\beta=1\). Formula (15) disproves the deduction of a connection-uniform estimate with a universal constant times that flat prefactor from unitarity and \([\mathcal A,R]=0\) alone.

## Connection boundary

The null line of \(F(\theta)\) has a local normalized section \(U(\theta)e_1\) with zero local Berry connection, but the section changes sign around the circle. Its holonomy is \(-1\). The auxiliary connection \(a=1/2\) has the same sign holonomy and cancels this shift. The full two-component spectrum (11) makes this explanation exact at \(V=4\); no adiabatic limit is used.

This example has a positive slow matrix potential. Positivity of that matrix potential does not imply scalar pathwise positivity of its spin transport, and does not give comparison with the unconnected matrix heat trace. Scalar diamagnetic estimates, or a bound using the lowest eigenvalue of \(F\), are different estimates with different prefactors.

The example does not exclude a controlled kinetic comparison with an explicit connection energy loss, a direct estimate of (6) for the actual envelope, or a proof of (3) using additional BFSS structure. The exact remaining premise for the envelope route is (6), with (3) as the uniform induction formulation. A fixed fast envelope settles the varying fast potential; it does not settle the connected slow heat trace.
