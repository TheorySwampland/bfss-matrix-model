# SU(2) exponential zero channel

Date: 2026-10-25. Batch: 106. The [entry](../ENTRY.md) was read fully, together with the second next step in [status](../STATUS.md). The scalar singlet channel has an explicit inverse from infinity that removes both homogeneous zero-energy branches. It preserves a prescribed exponential phase \(a r^{3/2}\), gains one power of radius on an ordinary source, and has a bounded first-graph extension to divergence sources. Its inner trace is selected by the source; imposing zero Dirichlet trace instead generally adds an \(r^{-9}\) tail.

The accepted inputs are the actual scalar singlet identification and normalization in [singlet ground decay](su2-singlet-ground-decay.md), the amplitude convention of [ground force valley response](su2-ground-force-valley-response.md), and the [actual exterior construction](su2-zero-resolvent.md). No preceding coefficient, symmetry or transport calculation is repeated. The result here is a free scalar-channel inverse and its exact boundary compatibility, not a continuation theorem for the full physical Hamiltonian. The new deductions await independent review.

## Inverse from infinity

Let \(\Xi(e)\) be the fixed normalized singlet contraction of the degree-two harmonic with the neutral \(44\):
\(\|\Xi\|_{L^2(S^8)}=1\) and \(-\Delta_{S^8}\Xi=18\Xi\).
Write \(u(r,e)=f(r)\Xi(e)\) and suppress any finite center Clifford spectator. The scalar kinetic operator and radial measure are

\[
K_2f=-\frac12\left(f''+\frac8r f'-\frac{18}{r^2}f\right),
\qquad
\|f\|_8^2=\int_R^\infty |f(r)|^2r^8\,dr.
\tag{EZ1}
\]

Its homogeneous branches are \(r^2\) and \(r^{-9}\). Put \(f=r^2y\). Then

\[
K_2(r^2y)=-\frac12r^{-10}(r^{12}y')'.
\tag{EZ2}
\]

For an exponentially decreasing ordinary source \(h\), setting both homogeneous amplitudes to zero means
\(y(\infty)=0\) and \((r^{12}y')(\infty)=0\).
The second condition removes the \(r^{-9}\) branch after the first removes the \(r^2\) branch. Two integrations from infinity give

\[
\boxed{
\begin{aligned}
(T_\infty h)(r)
&=-2r^2\int_r^\infty t^{-12}
       \int_t^\infty s^{10}h(s)\,ds\,dt\\
&=\frac2{11}\left[
r^2\int_r^\infty s^{-1}h(s)\,ds
-r^{-9}\int_r^\infty s^{10}h(s)\,ds
\right].
\end{aligned}
}
\tag{EZ3}
\]

Thus \(K_2T_\infty h=h\). The kernel in radial measure \(s^8ds\) is

\[
\mathcal K_\infty(r,s)
=\frac2{11}\mathbf1_{\{s\ge r\}}
\left(r^2s^{-9}-r^{-9}s^2\right).
\tag{EZ4}
\]

It is negative for \(s>r\). In particular, a nonnegative real scalar forcing gives \(T_\infty h\le0\). This sign distinguishes the inverse from infinity from the positive Dirichlet Green operator. If \(h\) has compact support, \(T_\infty h\) vanishes beyond its outer support.

Any two solutions with the same forcing differ by \(c_+r^2+c_-r^{-9}\). Consequently (EZ3) is the unique solution in any of the positive exponential graph spaces defined below. No inner boundary condition is included in this uniqueness statement.

## Ordinary source bound

Fix

\[
S(r)=a r^{3/2},\qquad a>0,\qquad p\in\mathbb R.
\tag{EZ5}
\]

For a sufficiently large fixed onset, for example
\(R\ge1\) and \(aR^{3/2}\ge C_0(2+|p|)\) with one numerical \(C_0\), the inverse satisfies

\[
\boxed{
\begin{aligned}
&a^2\|e^S r^{p+1}u\|_{L^2(\mathbb R^9)}
+a\|e^S r^{p+1/2}\nabla u\|_{L^2(\mathbb R^9)}
+\|e^S r^p\nabla^2u\|_{L^2(\mathbb R^9)}\\
&\hspace{35mm}\le
C\|e^S r^ph\|_8,\qquad
u=(T_\infty h)\Xi.
\end{aligned}
}
\tag{EZ6}
\]

The constant \(C\) is independent of \(R\), \(a\), and \(p\) once the displayed onset condition is imposed; the angular degree is the fixed value two. A prescribed bounded range of polynomial weights therefore uses one fixed onset. The derivatives in (EZ6) are derivatives of the unweighted field, followed by multiplication by the displayed weight.

Here is a direct proof. Flatten the radial measure by \(w=r^4f\), \(H=r^4h\). Then

\[
r^4K_2r^{-4}
=-\tfrac12\partial_r^2+\frac{15}{r^2},\qquad
\widetilde{\mathcal K}_\infty(r,s)
=\frac2{11}\mathbf1_{\{s\ge r\}}
\left(r^6s^{-5}-r^{-5}s^6\right).
\tag{EZ7}
\]

For \(s\ge r\), its ordinary kernel and first \(r\)-derivative obey

\[
|\widetilde{\mathcal K}_\infty(r,s)|
\le2(s-r)(s/r)^5,\qquad
|\partial_r\widetilde{\mathcal K}_\infty(r,s)|
\le2(s/r)^6.
\tag{EZ8}
\]

Put \(v=s^{3/2}-r^{3/2}\). Since
\(\log(s/r)\le2v/(3R^{3/2})\), the onset absorbs every polynomial ratio occurring in the weighted kernels into half of the factor \(e^{-av}\). The kernels for \(e^Sr^{p+1}w\) and \(e^Sr^{p+1/2}w'\) are then bounded by
\(2r(s-r)e^{-av/2}\) and \(2\sqrt r\,e^{-av/2}\), respectively.

Changing variables to \(v\) in either the row or column integral bounds those integrals by \(Ca^{-2}\) and \(Ca^{-1}\). For example,
\(s-r\le2v/(3\sqrt r)\);
the Jacobian is \(2/(3\sqrt s)\) for a row integral and \(2/(3\sqrt r)\) for a column integral.
The Schur test proves the first two flattened estimates. The equation

\[
w''=\frac{30}{r^2}w-2H
\tag{EZ9}
\]

gives the second derivative. The extra \(r^{-1}w'\) and \(r^{-2}w\) terms from undoing the radial flattening are absorbed using \(aR^{3/2}\ge C_0\). The same bounds control the angular derivative and Hessian terms because \(\Xi\) has one fixed finite angular degree. This proves (EZ6).

The gain is adapted to this exponential phase: one radius power for the field, one half-power for its first derivative, and no radius gain for its second derivative. It is not the two-power gain of a polynomially weighted zero-energy estimate.

## Exact first-graph convention

Define the two exponential first-graph norms by

\[
\|u\|_{\mathcal E^\pm_{a,p}}^2
=\|e^{\pm S}r^p\nabla u\|^2
+a^2\|e^{\pm S}r^{p+1/2}u\|^2.
\tag{EZ10}
\]

All fields in this section are in the complete scalar singlet channel, including the finite spectator. The output space \(\mathcal E^+_{a,p}\) has unrestricted inner trace. Let
\(\mathcal E^-_{a,-p,0}\)
be the closure of compact smooth singlet tests on \(\{r>R\}\) in the negative-phase norm, so it has zero inner trace. Set

\[
\mathcal D^+_{a,p}
=\bigl(\mathcal E^-_{a,-p,0}\bigr)^*.
\tag{EZ11}
\]

Its norm has the exact quotient representation

\[
\boxed{
\|h\Xi\|_{\mathcal D^+_{a,p}}^2
=
\inf_{h\Xi=h_0+\operatorname{div}F}
\left[
a^{-2}\|e^Sr^{p-1/2}h_0\|^2
+\|e^Sr^pF\|^2
\right].
}
\tag{EZ12}
\]

The divergence is in the nine slow Cartesian variables. The field \(F\) takes values in the full vector-valued slow fiber; it is not reduced to its radial part in this norm. Equation (EZ12) follows by embedding the test space isometrically into the direct sum of its weighted mass and gradient spaces, then using Hilbert-space duality. The representation is a quotient, so it does not presume a unique pair \((h_0,F)\).

The norms in (EZ10) are equivalent to using the gradient of the weighted field, together with the weighted mass term, on the stated onset. Indeed the additional logarithmic derivative is \(\pm S'+p/r\), controlled by \(Ca\sqrt r\) there.

## Divergence source

For the source representation in (EZ12), angular projection gives

\[
h=q+\left(\partial_r+\frac8r\right)b,
\quad
b(r)=\langle\Xi,F_r(r,\cdot)\rangle_{S^8},
\quad
q(r)=\langle\Xi,h_0(r,\cdot)\rangle_{S^8}
-\frac1r\langle\nabla_{S^8}\Xi,F_{\tan}(r,\cdot)\rangle_{S^8}.
\tag{EZ13}
\]

The angular brackets include the neutral Clifford pairing and leave the spectator component. Cauchy–Schwarz gives
\(|b|\le\|F_r\|_{L^2(S^8)}\), while the tangent contribution to \(q\) is at most
\(\sqrt{18}\,r^{-1}\|F_{\tan}\|_{L^2(S^8)}\).

For a smooth radial divergence source, integration by parts in (EZ3) cancels both lower-endpoint terms and gives the exact formula

\[
T_\infty\!\left[\left(\partial_r+\frac8r\right)b\right]
=\frac2{11}\left[
9r^2\int_r^\infty s^{-2}b(s)\,ds
+2r^{-9}\int_r^\infty s^9b(s)\,ds
\right].
\tag{EZ14}
\]

In flat measure, with \(B=r^4b\), the corresponding kernel is

\[
\mathcal J_\infty(r,s)
=\frac2{11}\mathbf1_{\{s\ge r\}}
\left[9(r/s)^6+2(s/r)^5\right].
\tag{EZ15}
\]

Its diagonal value is two. Thus the derivative of the integral has the local term \(-2B(r)\); the remaining differentiated kernel is bounded by \(Cr^{-1}(s/r)^6\). The same weighted Schur argument as above gives
\[
a\|e^Sr^{p+1/2}f_b\|_8
+\|e^Sr^pf_b'\|_8
\le C\|e^Sr^pb\|_8.
\]
The ordinary-source estimate at weight \(p-\tfrac12\) handles \(q\). Its tangent contribution costs only
\(C/(aR^{3/2})\) times the weighted \(F\) norm. Taking the infimum in (EZ12) proves

\[
\boxed{
T_\infty:\mathcal D^+_{a,p}\longrightarrow\mathcal E^+_{a,p},
\qquad
\|(T_\infty h)\Xi\|_{\mathcal E^+_{a,p}}
\le C\|h\Xi\|_{\mathcal D^+_{a,p}}.
}
\tag{EZ16}
\]

The constant has the same onset convention as (EZ6). Smooth-source approximation extends the formula and estimate to every source in (EZ12), independently of its representation. In distribution terms the kernel (EZ4), viewed as a test in its source variable, is continuous and vanishes at \(s=r\); it belongs to the required first-graph test space. Thus no derivative of a step-function jump is silently paired with the weak source.

The resulting field satisfies \(K_2f=h\) in the open exterior and is the unique solution in \(\mathcal E^+_{a,p}\). For weak data, this graph condition selects the inverse; no pointwise derivative trace at infinity is needed. Its inner trace exists, but is not set to zero. In particular, using (EZ16) on the distributional coupling from a complementary field with nonzero inner trace does not impose a hidden boundary condition on that field.

## Boundary moment

Let

\[
\phi_R(r)=r^2-R^{11}r^{-9},
\qquad
A_R(h)=\frac2{11}\langle\phi_R\Xi,h\Xi\rangle.
\tag{EZ17}
\]

The pairing is taken in radial measure \(r^8dr\), or in the full slow singlet space. It is well defined for the weak data above because
\(\phi_R\Xi\in\mathcal E^-_{a,-p,0}\).
For an ordinary source,
\[
A_R(h)=\frac2{11}\int_R^\infty
\left(s^{10}-R^{11}s^{-1}\right)h(s)\,ds.
\]
The zero inner trace of \(\phi_R\) is essential for this weak formulation; no trace of the divergence coefficient \(F\) is required.

Let \(G_D(0)\) denote the free singlet zero Green operator with zero trace at \(r=R\) and no growing branch. Direct comparison of the two Green kernels gives

\[
\boxed{
G_D(0)h=T_\infty h+A_R(h)r^{-9},
\qquad
(T_\infty h)(R)=-R^{-9}A_R(h).
}
\tag{EZ18}
\]

Thus \(G_D(0)h\) generally has an algebraic tail even when \(h\) decreases exponentially. Its coefficient can be exponentially small in the chosen onset without being zero; that still destroys membership in every positive exponential weighted space.

More generally, prescribe an inner trace \(b_R\) and remove only the growing branch. The solution and its subordinate amplitude are

\[
f_{b_R}=T_\infty h+
\bigl(R^9b_R+A_R(h)\bigr)r^{-9},
\qquad
A_{\mathrm{tail}}=R^9b_R+A_R(h).
\tag{EZ19}
\]

Consequently the exact exponential solution forces
\[
\boxed{
b_R=-R^{-9}A_R(h).
}
\tag{EZ20}
\]
Zero Dirichlet trace is compatible with an exponential solution if and only if \(A_R(h)=0\). This is one explicit nonlocal source moment, not a consequence of the fast gap or of smallness of the forcing.

For ordinary sources with the stated exponential integrability, the complete inner Cauchy data selected from infinity are

\[
\begin{aligned}
f(R)&=\frac2{11}\left[
R^2\int_R^\infty s^{-1}h(s)\,ds
-R^{-9}\int_R^\infty s^{10}h(s)\,ds\right],\\
f'(R)&=\frac2{11}\left[
2R\int_R^\infty s^{-1}h(s)\,ds
+9R^{-10}\int_R^\infty s^{10}h(s)\,ds\right].
\end{aligned}
\tag{EZ21}
\]

No ordinary derivative trace is asserted for a general divergence source. Equations (EZ17)–(EZ20), using the Hilbert trace of \(f\), remain valid in that case.

## Coupling gain and scope

For a fixed \(a>0\), (EZ6) gives a useful conditional coupling estimate. If an actual ordinary source satisfies \(h=r^{-1/2}Bg\) with a bounded coefficient \(B\) in the indicated weighted norm, then

\[
\|e^Sr^{p+3/2}f\|_8
+\|e^Sr^{p+1}\nabla(f\Xi)\|
\le C_{a,B}\|e^Sr^pg\|,
\qquad f=T_\infty h.
\tag{EZ22}
\]

Weak couplings instead use the exact dual norm (EZ12). These conclusions retain the entire slow singlet channel and finite spectator.

The present result does not extend an already proved polynomial Schur bound to exponential weights without a new conjugated estimate. It also does not invert the closed oscillator tower or prove that an exact Hamiltonian solution is killed by all physical charges. It supplies the scalar inverse needed in such a construction, with both algebraic branches removed and with the resulting scalar inner trace retained explicitly. Matching that trace and the complementary boundary data to the compact core remains a separate condition.
