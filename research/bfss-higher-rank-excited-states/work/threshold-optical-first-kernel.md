# Threshold optical-first kernel

Date: 2026-10-20. Batch: 057. Status: a conditional kernel theorem using the actual five-half-power binary source. The optical identity is justified before the opening coefficient is known to be square integrable. Radiation-free division then closes the opening bootstrap without a stronger normal-jet source. The required regular SU(4) reference and its division property are not established here. These deductions await independent review. The unit [entry](../ENTRY.md) was read in full on this continuation.

The actual source input is [SU(4) positive threshold resolvent](su4-positive-threshold-resolvent.md). The algebra of the fixed reference, massive normalization and complete finite border is the one in [opening return elimination](smooth-opening-return-elimination.md) and [optical source](positive-threshold-optical-source.md). The present proof does not import their stronger three-power source estimate. The [radiation-free division theorem](radiation-free-source-division.md) is used only through the separately stated reference hypothesis below.

## Conditional statement

Let \(H=H_4\), let \(\tau>0\), and let the opening space be a finite direct sum

$$
\mathscr H_{\rm o}
=\bigoplus_{j=1}^J L^2(\mathbb R^9;\mathscr E_j),
\qquad
T=\bigoplus_{j=1}^J-\frac12\Delta_y,
\qquad
X_a=L^2_a(\mathscr H_{\rm o}).
\tag{1}
$$

Each \(\mathscr E_j\) is the complete finite internal point eigenspace for a binary opening at energy \(\tau\). Its entire physical multiplicity is retained. The argument also works with center dimensions greater than nine; only the nine-dimensional case is needed for the binary source proved in the preceding note. Every internal continuous spectrum remains in the physical reference, rather than being replaced by opening coordinates.

Use the physical spaces

$$
\mathcal D_a=\{u:\rho^a u\in D(Q)\},
\qquad
\mathcal Y_a=(\mathcal D_{-a})^*,
\qquad \rho=\langle X\rangle.
\tag{2}
$$

Fix the numerical exponents

$$
s=\frac98,\qquad
t=\frac34,\qquad
a_0=\frac38,\qquad
A_0=\frac{17}{8}.
\tag{3}
$$

Suppose the following actual fixed-reference structure is available.

First, \(I:\mathscr H_{\rm o}\to\mathcal H_{\rm phys}\) is the cut opening embedding, including its fixed inner collar, and

$$
I^*I=G_0,\qquad
G_0=\chi_0^2,\qquad
K=H+\gamma II^*+\Psi\Psi^*,
\qquad \gamma>0.
\tag{4}
$$

Here \(\Psi:\mathbb C^m\to\mathcal H_{\rm phys}\) is bounded and its columns belong to \(\mathcal Y_{A_0}\). No arbitrary-moment assertion for those columns is required. The self-adjoint reference \(K\) has a form equivalent to the physical charge form, with a fixed shift if necessary.

Second, its resolvent \(G(z)=(K-z)^{-1}\) has separately continuous boundary values near \(\tau\) as

$$
G(z):\mathcal Y_t\longrightarrow\mathcal D_{-t}.
\tag{5}
$$

In particular \(K\) has no atom at \(\tau\). The exact dressed columns and massive factors below have their corresponding norm-continuous weighted boundary limits.

Third, put

$$
D(z)=T+\gamma-(z-\tau),\qquad
P(z)=J_{\rm d}(z)D(z)^{-1/2}.
\tag{6}
$$

The fixed branch has \(\operatorname{Re}(\gamma-(z-\tau))>\gamma/2\). The actual column identities are

$$
\begin{aligned}
I^*J_{\rm d}(z)
&=J_{\rm d}(\bar z)^*I=G_0,\\
(K-z)P(z)
&=ID(z)^{1/2}+F(z),\\
F(z)&=F_0(z)+\Psi\Psi^*P(z).
\end{aligned}
\tag{7}
$$

The map \(F_0\) includes the binary source and the genuine compact Gram collar, but excludes the last finite reference term displayed in (7). The established five-half-power input is

$$
P(z):X_b\longrightarrow\mathcal D_b,
\qquad
F_0(z):X_b\longrightarrow\mathcal Y_{b+5/2}
\tag{8}
$$

for the fixed finite range of weights used below. Its reflected adjoint has the dual bound. The cut extraction and the massive factor also act on the corresponding unweighted spaces. Equations (7) are physical form identities, with the actual inner and transverse sources retained.

Finally, assume the following source-specific property of this same reference:

$$
\boxed{
\begin{gathered}
\Phi\in\mathcal Y_{A_0},\qquad
\operatorname{Im}\langle\Phi,G^+(\tau)\Phi\rangle=0\\
\Longrightarrow\quad
G^+(\tau)\Phi\in\mathcal D_0.
\end{gathered}}
\tag{9}
$$

The property is also assumed on the lower branch, or follows there by reflection. This is radiation-free division, not a consequence of (5) alone.

Under (4)–(9), every homogeneous outgoing or incoming coordinate in \(X_{-s}\oplus\mathbb C^m\) for the exact normalized bordered return reconstructs to an actual vector in \(\ker(H-\tau)\). The reconstruction is injective. Conversely, every actual eigenvector at \(\tau\) gives such a coordinate, without a preliminary positive spatial moment assumption. Thus the complete return kernel and the physical eigenspace are isomorphic.

The theorem identifies the kernel. It does not by itself prove a pole-subtracted weighted inverse: that step also needs a way to impose true physical orthogonality in the chosen weighted topology.

## Finite-column weight

The finite term in (7) matters when the columns of \(\Psi\) have only the finite weight stated above. It cannot be silently assigned every weight available to the binary source.

Duality of (8) gives \(P(\bar z)^*\Psi:\mathbb C^m\to X_{A_0}\). Consequently \(\Psi^*P(z)\) acts on \(X_b\) whenever \(b\ge-A_0\). The full source and its adjoint therefore obey the capped bounds

$$
\begin{aligned}
F(z)&:X_b\longrightarrow
\mathcal Y_{\min\{b+5/2,A_0\}},\\
F(\bar z)^*&:\mathcal D_b\longrightarrow
X_{\min\{b+5/2,A_0\}},
\end{aligned}
\tag{10}
$$

in the ranges used here. These follow by treating \(F_0\) and \(\Psi\Psi^*P\) separately. In particular (10) is available for the opening inputs between weights \(-s\) and zero and for regular outputs between weights \(-t\) and zero. No weight beyond \(A_0\) is needed for a finite reference column.

At the real energy \(\tau\), suppress the parameter in \(D,P,F\), and define

$$
C_0=D^{1/2}(1-G_0)D^{-1/2}.
\tag{11}
$$

The operator \(C_0\) has order zero and maps between any two fixed opening weights. Its compact collar and massive separated-support tails are the ones retained in the source construction. It is not claimed to be compact on unweighted \(L^2\).

## Exact bordered return

Set

$$
\mathcal I=(\sqrt\gamma I,\Psi),\qquad
\mathcal A=\operatorname{diag}(D^{1/2},1),\qquad
\mathcal L^\pm
=\mathcal A(1-\mathcal I^*G^\pm\mathcal I)\mathcal A.
\tag{12}
$$

The exact form interpretation of this expression is

$$
\mathcal L^\pm
=
\begin{pmatrix}
T+V^\pm&b^\pm\\
\ell^\pm&a^\pm
\end{pmatrix},
\tag{13}
$$

where

$$
\begin{aligned}
V^\pm
&=\gamma\bigl(C_0+P^*F-F^*G^\pm F\bigr),\\
b^\pm
&=-\sqrt\gamma\bigl(P^*\Psi-F^*G^\pm\Psi\bigr),\\
\ell^\pm
&=-\sqrt\gamma\bigl(\Psi^*P-\Psi^*G^\pm F\bigr),\\
a^\pm&=1-\Psi^*G^\pm\Psi.
\end{aligned}
\tag{14}
$$

Every finite coordinate remains in these equations; the matrix \(a^\pm\) need not be invertible.

For \(b\ge-s\) in the required weight range, (5), (8) and (10) give

$$
V^\pm:X_b\longrightarrow
X_{\min\{b+5/2,\,5/2-t,\,A_0\}},
\qquad
b^\pm\mathbb C^m\subset X_{7/4}.
\tag{15}
$$

The hypothesis needed to place \(Ff\) in \(\mathcal Y_t\) already holds at \(b=-s\), since \(5/2-s=11/8>t\). The finite lower row is bounded on \(X_{-s}\oplus\mathbb C^m\).

Let \(R_0(0)=T^{-1}\) be the Newton inverse on the selected threshold class. The kernel coordinate satisfies

$$
f=-R_0(0)(V^\pm f+b^\pm c),
\qquad
\ell^\pm f+a^\pm c=0.
\tag{16}
$$

This is the boundary return equation on \(X_{-s}\oplus\mathbb C^m\). It does not mean an arbitrary inverse of \(T\) on unweighted \(L^2\).

For completeness, (15) also gives the usual compact Fredholm realization of (16). Choose \(1<s_0<s\). The finite-fiber Newton inverse maps \(X_s\) into local \(H^2\cap X_{-s_0}\), and the strict weight difference gives compactness into \(X_{-s}\). Thus \(R_0(0)V^\pm\) is compact there; the remaining border is finite dimensional. This establishes finite coordinate-kernel dimension under the displayed reference hypotheses, but compactness is not the reason that its physical reconstruction is square integrable.

## Preliminary opening improvement

The nine-dimensional Newton estimate used here is

$$
k\in X_b,\quad f=R_0(0)k
\quad\Longrightarrow\quad
f\in X_q
\quad\text{for}\quad
q<b-2,\qquad q<\frac52,
\tag{17}
$$

in the ranges below. It is the same asymmetric weighted estimate proved for the existing opening return. All inequalities are strict.

Starting with \(f\in X_{-9/8}\), equations (15)–(17) give

$$
f\in X_{-3/4},
\qquad\text{then}\qquad
f\in X_{-3/8}.
\tag{18}
$$

Indeed the first source has weight \(11/8\), whose Newton output permits every \(q<-5/8\). With input weight \(-3/4\), the source has weight \(7/4\), whose output permits every \(q<-1/4\). The selected two intermediate exponents in (18) stay strictly within these ranges.

At this stage

$$
Tf=-(V^\pm f+b^\pm c)\in X_{7/4}.
\tag{19}
$$

Define the actual regular source and response

$$
\Phi=\Psi c-\sqrt\gamma Ff,
\qquad
v^\pm=G^\pm\Phi.
\tag{20}
$$

The capped source bound (10) gives

$$
\boxed{\Phi\in\mathcal Y_{17/8}.}
\tag{21}
$$

The opening coefficient need not yet be in \(L^2\). In particular no unweighted pairing with the full opening operator is assumed at this point.

## Kinetic pairing before square integrability

We use a direct cutoff fact. Suppose

$$
f\in X_{-a},\qquad
Tf=k\in X_b,\qquad
0<a<1,\qquad b\ge a.
\tag{22}
$$

Local elliptic regularity gives \(f\in H^2_{\rm loc}\). Let \(\xi_R\) be a real smooth cutoff to the ball of radius \(2R\), equal to one on the ball of radius \(R\), with \(|d\xi_R|\le C/R\). The weak equation implies

$$
\frac12\|\nabla(\xi_Rf)\|^2
=\operatorname{Re}\langle\xi_R^2f,k\rangle
+\frac12\|\,|d\xi_R|f\|^2.
\tag{23}
$$

The pairing on the right is bounded uniformly in \(R\), because \(f\in X_{-a}\) and \(k\in X_a\). The cutoff term is bounded by \(CR^{2a-2}\|f\|_{X_{-a}}^2\) and tends to zero. Hence

$$
\nabla f\in L^2.
\tag{24}
$$

The imaginary part is controlled separately. Integration by parts gives

$$
\left|\operatorname{Im}\langle\xi_R^2f,Tf\rangle\right|
\le C R^{-1}
\|\mathbf1_{R\lesssim r\lesssim2R}f\|\,
\|\mathbf1_{R\lesssim r\lesssim2R}\nabla f\|
\le C R^{a-1}\|f\|_{X_{-a}}\|\nabla f\|.
\tag{25}
$$

It tends to zero. The full pairing \(\langle f,k\rangle\) exists by the weighted Cauchy–Schwarz inequality, so

$$
\boxed{
\langle f,Tf\rangle
=\frac12\|\nabla f\|^2\in\mathbb R.
}
\tag{26}
$$

This is an extended weighted pairing. It does not assert that \(f\) belongs to the unweighted operator or form domain of \(T\).

Apply this fact to (18)–(19) with \(a=3/8\) and \(b=7/4\). The boundary term in (25) is \(O(R^{-5/8})\). Thus the opening kinetic term already has a real pairing before radiation-free division is used.

## Gram reflection and optical zero

The actual local reflection identity is indispensable. From (7) at the real energy, self-adjointness of \(K\), and the two Gram identities, one obtains

$$
D(1-G_0)+J_{\rm d}^*E
=(1-G_0)D+E^*J_{\rm d},
\qquad E=FD^{1/2}.
\tag{27}
$$

Massive conjugation gives

$$
C_0+P^*F=C_0^*+F^*P.
\tag{28}
$$

Thus the core commutator in \(C_0\) is part of the reflected local form. No commutation of \(G_0\) and \(D\), and no replacement of \(G_0\) by one, has been made.

Let \(\mathfrak F(f,c)=\Psi c-\sqrt\gamma Ff\). The complete bordered factorization is

$$
\mathcal L^\pm=\mathcal A_{\rm loc}-\mathfrak F^*G^\pm\mathfrak F,
\tag{29}
$$

where

$$
\mathcal A_{\rm loc}
=
\begin{pmatrix}
T+\gamma(C_0+P^*F)&-\sqrt\gamma P^*\Psi\\
-\sqrt\gamma\Psi^*P&1
\end{pmatrix}.
\tag{30}
$$

On the unweighted core, the bounded part of (30) is self-adjoint by (28). It also extends as a bounded form on \(X_{-3/8}\oplus\mathbb C^m\): the local source term maps \(X_{-3/8}\) into \(X_{17/8}\), and \(P^*\Psi\) has the same output weight. Since \(\xi_Rf\to f\) in \(X_{-3/8}\), its pairings converge from the compact opening core. They remain real in the limit.

Together with (26), this proves that the entire pairing
\(\langle(f,c),\mathcal A_{\rm loc}(f,c)\rangle\) exists and is real. The regular pairing is legitimate by (5) and (21). The adjoint identities in (29) extend to these weighted pairings by the same cutoff approximation. Therefore a homogeneous coordinate satisfies

$$
\boxed{
\operatorname{Im}\langle\Phi,G^\pm\Phi\rangle=0.
}
\tag{31}
$$

No opening \(L^2\) conclusion or regular \(L^2\) conclusion was used to derive (31).

Positivity of the upper resolvent jump gives an additional conclusion. If
\(\mathcal B=(G^+-G^-)/(2i)\), then \(\mathcal B\) is a positive form on \(\mathcal Y_t\). Equation (31) and the Cauchy–Schwarz inequality for that form imply

$$
\mathcal B\Phi=0,\qquad G^+\Phi=G^-\Phi.
\tag{32}
$$

Thus the two regular responses agree for this source. Equality of the responses is still not an unweighted norm estimate.

## Division and final opening improvement

Now apply the separate hypothesis (9) to (21) and (31):

$$
v^\pm=G^\pm\Phi\in\mathcal D_0.
\tag{33}
$$

Return to the top row of (29), keeping this actual response fixed:

$$
Tf
=-\gamma C_0f-\gamma P^*Ff
+\sqrt\gamma P^*\Psi c-\sqrt\gamma F^*v^\pm.
\tag{34}
$$

Every term on its right belongs to \(X_{17/8}\). The first is a core term, the next two use (10) and (21), and the last uses

$$
F^*:\mathcal D_0\longrightarrow X_{\min\{5/2,A_0\}}
=X_{17/8}.
\tag{35}
$$

Thus the same Newton equation now has source weight \(17/8>2\). Equation (17) gives

$$
\boxed{
f\in X_q\quad\text{for every fixed }0\le q<\frac18.
}
\tag{36}
$$

In particular \(f\in L^2\); (34) then gives \(f\in H^2_y\). This improvement uses the unweighted regular response obtained in (33), rather than a larger initial decay exponent for the bulk source.

The physical reconstruction is

$$
u^\pm=\sqrt\gamma Pf+v^\pm.
\tag{37}
$$

Equations (8), (33) and (36) put it in \(\mathcal D_0\). The exact return reconstruction identities are

$$
(H-\tau)u^\pm
=\mathcal I\mathcal A^{-1}\mathcal L^\pm(f,c)=0,
\qquad
\mathcal I^*u^\pm=\mathcal A(f,c).
\tag{38}
$$

The first is a physical form identity, so the representation theorem gives \(u^\pm\in D(H)\) and \(Hu^\pm=\tau u^\pm\). The second proves injectivity. Equation (32) also identifies the two reconstructions and the two coordinate kernels.

## Eigenvector converse

Let \(u\in D(H)\) satisfy \(Hu=\tau u\). Define

$$
f=D^{-1/2}\sqrt\gamma\,I^*u,\qquad
c=\Psi^*u.
\tag{39}
$$

The physical extraction is bounded on \(L^2\), and the massive inverse maps the opening \(L^2\) space into \(H^1\). Therefore \(f\in H^1\subset X_{-s}\). A positive spatial moment of \(u\) is not required here.

For nonreal \(z\), set \(f_z=D(z)^{-1/2}\sqrt\gamma I^*u\), with \(c\) unchanged. The exact column identity gives

$$
\begin{aligned}
G(z)(K-\tau)u
&=u+(z-\tau)G(z)u\\
&=\sqrt\gamma P(z)f_z
+G(z)\bigl(\Psi c-\sqrt\gamma F(z)f_z\bigr).
\end{aligned}
\tag{40}
$$

Take the vertical approach \(z=\tau\pm i\eta\), \(\eta\downarrow0\). The first line then converges strongly in \(L^2\) to \(u\), since \(K\) has no atom at \(\tau\) and the spectral multiplier \(\eta/(\lambda-\tau\mp i\eta)\) is bounded by one. In the second line, \(f_z\to f\) in the unweighted opening graph, and the capped source bound places its regular source in \(\mathcal Y_{A_0}\), uniformly and continuously. Consequently (5) gives convergence of that line in the physical weighted graph. The limits agree, proving (37) for the original eigenvector. Its definition (39) and the exact extraction identity then give \(\mathcal L^\pm(f,c)=0\).

This proves the asserted bijection. It does not prove that the resulting physical eigenvectors have every weight needed to make their orthogonal projection bounded on \(\mathcal H_{\pm s}\).

## Actual premise and missing premise

The new [SU(4) binary source](su4-positive-threshold-resolvent.md) supplies (8), the fast dressing, its physical domain, and the opening Gram collar. It does so for \(31\) and \(22\), including inherited child eigenvalues and child ground factors. The opposite slow slot retains the full continuum. No new coefficient or high child-word calculation is needed for the implication proved here.

The following remain separate physical requirements for an SU(4) application:

* The chosen physical embeddings must give the actual complete fixed reference (4) and the exact return schema, including every relevant inherited opening and overlap.
* That reference must have the boundary bound (5) for at least one \(t<1\), together with the weighted form interpretation used above.
* Its actual regular source must satisfy radiation-free division (9).
* The finite reference columns must have the stated finite weight \(A_0>2\). Arbitrary moments are unnecessary, but this finite source property cannot be omitted.

The existing [radiation-free division proof](radiation-free-source-division.md) provides a sufficient method for the third item when the reference has a compact-error strictly positive Mourre estimate near \(\tau\), the corresponding local Dini current, and a weighted spectral calculus that places the regularized source in \(D(A_{\rm cur}^2)\). Its auxiliary finite-rank argument is independent of matrix rank once those actual hypotheses hold. Those hypotheses have not been proved here for an inherited-threshold SU(4) reference.

In particular, the positive nonthreshold SU(4) current cannot be invoked at an inherited zero-speed channel merely because the selected total energy is positive. The \(31\) continuum can still contain \(H_2=\tau\) with both inner and outer free kinetic energies tending to zero.

## Why a product-threshold bound alone is insufficient

Keep the source gain \(p=5/2\), but suppose only a reference bound with \(t>1\) is available. The preliminary return improvement then has ceiling

$$
q\longmapsto q'<\min\{q+\tfrac12,\tfrac12-t\}.
\tag{41}
$$

For \(1<t<5/4\), one can still choose \(t<s<5/4\) and justify the weighted optical pairing: a preliminary exponent \(-a\) with \(t-1/2<a<1\) gives the finite-energy cutoff argument above. The regular source, however, reaches only

$$
A<3-t<2.
\tag{42}
$$

Thus the \(A\ge2\) radiation-free theorem used in (9) is unavailable. This is a division issue, not a failure to form the optical identity.

A bare threshold LAP does not supply the missing lower-weight division. For an explicit example take \(T=-\Delta/2\) on \(\mathbb R^9\), a smooth radial cutoff \(\chi\) equal to zero near the origin and one outside a ball, and

$$
w(y)=\chi(|y|)|y|^{-\beta},
\qquad
\frac72<\beta<\frac92,
\qquad
g=Tw.
\tag{43}
$$

Then \(w\notin L^2\), whereas

$$
g\in L^2_A\quad\text{for every }A<\beta-\frac52.
\tag{44}
$$

The Newton inverse satisfies \(R_0(0)g=w\). For any \(1<t<\beta-5/2\), the ordinary free threshold LAP and its weighted zero limit make the boundary pairing well defined and real:

$$
\operatorname{Im}\langle g,R_0^+(0)g\rangle=0.
\tag{45}
$$

Nevertheless its response is not in \(L^2\). Choosing \(\beta\) arbitrarily close to \(9/2\) places the source at any prescribed weight below two. Adding the constant \(\tau\) shifts this example to a positive threshold. The example does not represent a BFSS return source; it proves that the product bound and optical zero alone cannot replace an actual source-division theorem.

If an independent source-specific division property below weight two were proved for the actual reference and the actual source, then (41) would suffice. After its regular response is in \(\mathcal D_0\), the reflected equation (34) can be iterated again, gaining almost one half of a weight at each step until the opening is in \(L^2\). Such a lower-weight division property is additional information. It is not inferred here from a product model estimate, smoothness of a finite-rank perturbation under dilation, or optical vanishing.

The proved conditional advance is the order of the argument: preliminary weighted opening improvement, weighted optical identity, physical radiation-free division, and only then the final opening \(L^2\) conclusion. A stronger low-momentum source is sufficient for other arguments, but is not necessary for this kernel theorem.
