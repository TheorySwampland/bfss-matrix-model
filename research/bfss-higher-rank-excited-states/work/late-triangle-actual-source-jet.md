# Late triangle actual source jet

Date: 2026-10-20. Batch: 066. The new first asymmetry derivative into \(t_{5,A}\) is nonzero on the original internally transported source, for sufficiently large fixed bend speed. The actual source derivative includes a symmetric short-root component, but its contribution is two inverse-speed orders smaller than the computed basis derivative. This closes the source condition in [first-jet passage](late-triangle-first-jet-passage.md). The deductions await independent review.

The unit [ENTRY](../ENTRY.md) was reread in full. Inputs are the original [fixed-type preparation](fixed-type-crossing-packet.md#normalized-multiplicity), the exact [symmetric triangle transport](binary-late-triangle-transfer.md#exact-transported-source), and the new [axial frame jet](late-triangle-axial-jet-frame.md). No earlier certificate was rerun. This note derives the actual Jacobi equation and finite internal transport analytically; it introduces no numerical surrogate for the original ray.

## Original source

The preparation fixes its contact coefficient in the stated smooth isometric identification of nearby occupation fibers. It does not replace that coefficient by the unequal-spacing splitting tensor \(K(a,b)\). In the contact-parallel root frame, varying the collinear root lengths changes only the oscillator squeezing and introduces no occupation-diagonal connection. Thus the first internal source derivative at the initial section is zero.

Use the positive triangle and the common Clifford-family realization from [actual overlap](actual-double-short-overlap.md#exterior-realization). Write

$$
R=\frac{q_{12}-q_{23}}{\sqrt2},\qquad
S=\frac{q_{12}+q_{23}}{\sqrt2},\qquad
L=\gamma(u)q_{31}.
\tag{1}
$$

Here \(S\) names the symmetric short family; the physical unit column associated with it is \(S_{QA}\) in the axial-jet note. At symmetry the original family vector is

$$
x=(x_R,x_C,x_E,x_L),\qquad x(0)=(-1,0,0,0),
\tag{2}
$$

in \((R,C_+,E_-,L)\). The other Cartan factors remain in their original highest vectors. The relevant normalized physical projections have coefficients

$$
\operatorname{coeff}(S_{RA})=-x_Rx_A,\qquad
\operatorname{coeff}(S_{AL})=-x_Ax_L,
\qquad A=C,E.
\tag{3}
$$

These are the established coefficients of [four-column radiation](binary-four-column-radiation.md#physical-input), including the opposite-orientation completion and its normalization.

## Actual Jacobi equation

Use mass-normalized Cartesian Jacobi vectors

$$
X=\sqrt2\,a\,e,\qquad
Y=\sqrt{\frac23}\,b\,u,\qquad
r=\sqrt{a^2+b^2}.
\tag{4}
$$

The scalar triangle Hamiltonian is

$$
H_T=\frac{|P_X|^2+|P_Y|^2}{2}
+\left|\frac{X}{\sqrt2}+\sqrt{\frac32}Y\right|
+\left|\frac{X}{\sqrt2}-\sqrt{\frac32}Y\right|
+\sqrt2|X|.
\tag{5}
$$

Consequently its symmetric ray satisfies

$$
\ddot a=-a/r-1,\qquad
\ddot b=-3b/r,\qquad
(a,b,\dot a,\dot b)(0)=(a_0,0,0,v).
\tag{6}
$$

The late event is \(r=3a\). Set the dimensionless speed \(V=v/\sqrt{a_0}\); all large-speed statements below keep \(a_0>0\) fixed and let \(V\) be large. The flight remains in a fixed regular set, and

$$
t_\ell=\frac{2\sqrt2\,\sqrt{a_0}}{V}
+O(\sqrt{a_0}V^{-3}),\qquad
s_\ell=2a(t_\ell)=2a_0\bigl(1+O(V^{-2})\bigr).
\tag{7}
$$

Differentiate the original ray with respect to its initial mass-normalized axial momentum \(p_C\). At the symmetric ray write

$$
\partial_{p_C}X=p(t)u,\qquad
\partial_{p_C}Y=q(t)e.
\tag{8}
$$

These are variations, not new position coordinates. Direct differentiation of (5) gives the exact system

$$
\boxed{
\begin{aligned}
\ddot p&=-\left(\frac{a^2}{r^3}+\frac1a\right)p
+\frac{\sqrt3ab}{r^3}q,\\
\ddot q&=\frac{\sqrt3ab}{r^3}p-\frac{3b^2}{r^3}q,\\
p(0)&=\dot p(0)=q(0)=0,\qquad \dot q(0)=1.
\end{aligned}}
\tag{9}
$$

The \(1/a\) term is the long-root Hessian. It must be retained when following the actual long axis.

Let \(\phi\) denote the first variation of the long-axis angle and \(\chi\) that of the middle-center displacement along the moving long axis. Their exact linearized relations are

$$
\phi(t)=\frac{p(t)}{\sqrt2\,a(t)},\qquad
\chi(t)=\sqrt{\frac32}\,q(t)+b(t)\phi(t).
\tag{10}
$$

The second summand in \(\chi\) accounts for the axis motion. On a time interval of length \(O(\sqrt{a_0}/V)\), the coefficients of (9) are bounded by \(C/a_0\). Its integral equation therefore gives

$$
q(t)=t+O(\sqrt{a_0}V^{-3}),\qquad
p(t)=O(\sqrt{a_0}V^{-3}),\qquad
\phi(t)=O(a_0^{-1/2}V^{-3}),
\tag{11}
$$

uniformly through the late event. In particular,

$$
\boxed{
J(v):=\partial_{p_C}x_\ell
=\chi(t_\ell)
=\frac{2\sqrt3\,\sqrt{a_0}}{V}
+O(\sqrt{a_0}V^{-3})>0.
}
\tag{12}
$$

The perturbation is odd under the middle-center reflection. The first variations of \(a,b,s\), of the scalar energy, and of the late hitting time are therefore zero. This also follows directly from the orthogonality in (8) and from the gap \(6a-2r\). After dividing (9)–(10) by \(J(v)\), the endpoint-normalized displacement and angle obey

$$
\frac{\chi(t)}{J(v)}=\frac{t}{t_\ell}+O(V^{-2}),
\qquad
\frac{\phi(t)}{J(v)}=O(a_0^{-1}V^{-2}).
\tag{13}
$$

Thus the actual variation agrees to leading order with an axial displacement increasing linearly from zero to the prescribed late displacement. It is not a frozen asymmetry inserted only at the event.

## Seven-family equation

Every root remains in the same spatial plane. In the positive Gaussian frame its precision matrix has fixed \(u\) and \(u^\perp\) eigenspaces, so its derivative contains squeezing terms and no number-preserving rotation. The spin frame is a half-angle rotation \(\exp(\vartheta\gamma(u)\gamma(e)/2)\); its derivative has only chirality-off-diagonal pair terms. Their compression to a fixed oriented-root occupation is zero. In particular there is no direct Berry term between \(R\) and \(S\).

The complete rootwise Cartan-root Yukawa part couples seven families. The additional fixed-type angular term is retained separately below. Use the order

$$
(R,C_+,E_-,L;\ S,E_+,C_-).
\tag{14}
$$

Let the signed root spin rotations be

$$
U_{12}=e^{\theta_1K/2},\quad
U_{23}=e^{-\theta_2K/2},\quad
U_{31}=e^{\varphi K/2},\qquad K=\gamma(u)\gamma(e),
\tag{15}
$$

where \(\varphi\) is the actual long-axis angle. Define

$$
a_j=\frac{\cos(\theta_j/2)}{\sqrt{r_j}},\quad
b_j=\frac{\sin(\theta_j/2)}{\sqrt{r_j}},\quad
a_\pm=\frac{a_1\pm a_2}{2},\quad
b_\pm=\frac{b_1\pm b_2}{2},\quad
k=\sqrt{\frac2s}.
\tag{16}
$$

For \(h_{ij}=i\sum_\alpha(f^\dagger_{i,\alpha}f_{j,\alpha}-f^\dagger_{j,\alpha}f_{i,\alpha})\), the exact family Hamiltonian is

$$
\begin{aligned}
Y_T={}&a_+h_{S,E_+}+a_-h_{R,E_+}
+\sqrt3a_+h_{R,C_+}+\sqrt3a_-h_{S,C_+}\\
&+b_+h_{R,E_-}+b_-h_{S,E_-}
+\sqrt3b_+h_{S,C_-}+\sqrt3b_-h_{R,C_-}\\
&-k\cos(\varphi/2)h_{L,E_-}
+k\sin(\varphi/2)h_{L,E_+}.
\end{aligned}
\tag{17}
$$

This follows by inserting \(\eta_{12}=(E+\sqrt3C)/2\) and \(\eta_{23}=(E-\sqrt3C)/2\) into the rootwise half-angle coefficient. The reversed-root difference \(\eta_{31}=-E\) fixes the last two signs. At symmetry, set

$$
\theta=\arctan(b/a),\qquad
f=\frac{\cos(\theta/2)}{\sqrt r},\qquad
g=\frac{\sin(\theta/2)}{\sqrt r}.
\tag{18}
$$

Equation (17) then gives precisely the accepted active equation

$$
\dot x_R=\sqrt3f x_C+g x_E,\quad
\dot x_C=-\sqrt3f x_R,\quad
\dot x_E=-g x_R+kx_L,\quad
\dot x_L=-kx_E.
\tag{19}
$$

For the odd variation (8), the active coefficient derivatives vanish. Write the inactive family derivative as \(y=(y_S,y_{E_+},y_{C_-})=\partial_{p_C}w_{\rm inactive}\). The exact first variation of (17) is

$$
\boxed{
\begin{aligned}
\dot y_S&=f y_{E_+}+\sqrt3g y_{C_-}
+\sqrt3\,\delta a_-x_C+\delta b_-x_E,\\
\dot y_{E_+}&=-f y_S-\delta a_-x_R-\frac{k\phi}{2}x_L,\\
\dot y_{C_-}&=-\sqrt3g y_S-\sqrt3\,\delta b_-x_R,
\qquad y(0)=0.
\end{aligned}}
\tag{20}
$$

The actual Jacobi forcing in (20), including its long-axis motion, is

$$
\begin{aligned}
\delta a_-
&=-\frac{\cos(3\theta/2)}{2r^{3/2}}\chi
-\frac{\sin(\theta/2)}{2\sqrt r}\phi,\\
\delta b_-
&=-\frac{\sin(3\theta/2)}{2r^{3/2}}\chi
+\frac{\cos(\theta/2)}{2\sqrt r}\phi .
\end{aligned}
\tag{21}
$$

Indeed the relative short-angle variations are \(-b\chi/r^2\) and \(+b\chi/r^2\), while the common long-axis rotation adds \(\phi\) to the first signed angle and subtracts it from the second. The long-angle term in the middle equation of (20) is separate and has not been omitted.

The four possible short-BF components in this first variation are \(SC_+\), \(SE_-\), \(RE_+\), and \(RC_-\). Their positive-orientation coefficients in the original physical source are respectively

$$
-y_Sx_C,\qquad -y_Sx_E,\qquad
-x_Ry_{E_+},\qquad -x_Ry_{C_-}.
\tag{22}
$$

The last two have different changed Cartan half-factors from the \(t_{5,C}\) and \(t_{5,E}\) rows. At maximal degree five the coefficient is Cartan scalar, so they do not enter those rows. The opposite triangle is obtained by the established Pin conjugation

$$
(x_R,x_C,x_E,x_L;y_S,y_{E_+},y_{C_-})
\longmapsto
(x_R,-x_C,x_E,-x_L;y_S,-y_{E_+},y_{C_-}),
\tag{23}
$$

with the Cartan chiralities relabelled. This preserves the physical completion used in (3).

There is also a spectator exclusion needed for the full original source. The opposite triangle can acquire the formerly inactive Cartan half-factor matching the displayed detector. Its original long boson is nevertheless \(B_{13,z}\), whereas \(t_5\) has \(B_{13,u}\), \(F_{13}\), and two \(B_{31,z}\) factors. Since \(u\perp z\), the original long quantum cannot remain a spectator. Removing and replacing it requires at least seven external legs. The cross pairing from the positive triangle into the opposite \(t_5\) companion vanishes for the same reason. Thus the new Cartan halves in the other orientation do not supply an omitted degree-five term. This exclusion uses the specific \(t_5\) boson pattern; it would not apply unchanged to \(t_6\).

## Source correction

The active equation on the short flight gives

$$
x_R=-1+O(V^{-2}),\qquad
x_C,x_E=O(V^{-1}),\qquad x_L=O(V^{-2}).
\tag{24}
$$

Normalize the forcing in (20) by the late displacement \(J(v)\). Equations (13) and (21) give uniformly bounded forcing coefficients of size \(O(a_0^{-3/2})\). The inactive Cartan coordinates are generated directly from \(x_R\), whereas the symmetric short coordinate requires either one further internal coupling or a pre-existing \(x_C,x_E\). The integral equation of (20) consequently gives

$$
\frac{y_{E_+}}{J},\frac{y_{C_-}}{J}
=O(a_0^{-1}V^{-1}),\qquad
\frac{y_S}{J}=O(a_0^{-1}V^{-2}).
\tag{25}
$$

For clarity, the second estimate follows by inserting the first in the first equation of (20): both its homogeneous forcing from the inactive Cartan coordinates and its explicit forcing from \(x_C,x_E\) are \(O(a_0^{-3/2}V^{-1})\); integration over \(O(\sqrt{a_0}/V)\) supplies the stated bound. The term involving \(\phi x_L\) is smaller still. No arbitrary-control or reachable-space assumption enters this calculation.

For the Yukawa transport in (17), either tested Cartan projection therefore has the normalized local form

$$
\widetilde S_A^{Y}(x)
=S_{RA}(x)+x\alpha^{Y}(v)S_{QA}+O(x^2),
\qquad
\alpha^{Y}(v)=\frac{y_S(t_\ell)}{x_R(t_\ell)J(v)}
=O(a_0^{-1}V^{-2}).
\tag{26}
$$

The same Yukawa ratio occurs for both colors, since the common factor \(x_A\) cancels in normalization. A derivative of the scalar \(RA\) amplitude does not contribute to the new row, whose symmetric value is zero. The \(AL\) component cannot enter \(t_5\) at degree five because it would have to remove its long-root fermion spectator.

The fixed-type kinetic reduction also contains the order-\(h\) finite angular matrix proportional to

$$
-\frac1{R^2}\mathcal L_D\cdot M,\qquad
M=Cp_q-qp_C,
$$

with the notation of [the exact shape kinetic energy](fixed-type-crossing-packet.md#actual-shape-kinetic-energy). This term is not part of (17). It vanishes on the symmetric ray. For the actual variation (9), the free leading terms \(C=tp_C\), \(q=t p_q\) cancel in \(M\). Equivalently, the linearized zero-angular-momentum identity gives \(\partial_{p_C}M=-R^2\dot\phi\). Equation (9) therefore yields

$$
\partial_{p_C}M=O(a_0V^{-2}),\qquad
\partial_{p_C}\!\left(-R^{-2}\mathcal L_D\cdot M\right)
=O(a_0^{-1}V^{-2}).
$$

Its integrated internal derivative is \(O(a_0^{-1/2}V^{-3})\). The angular matrix preserves fast fermion parity and each Cartan-color parity. The original contact coefficient has even fast and even Cartan parity, whereas \(t_5\) tests an odd fast and odd Cartan component. Thus a Duhamel term involving this angular derivative requires at least one additional Yukawa insertion, before or after it, to enter the tested sector. That insertion costs \(O(V^{-1})\). The resulting derivative in the tested sector is \(O(a_0^{-1/2}V^{-4})\), and its radiation-row contribution is \(O(a_0^{-4}V^{-4})\). Dividing by the actual \(RA\) amplitude and by \(J(v)\), its normalized source-direction correction is \(O(a_0^{-1}V^{-2})\), the same order as (26). The seven-family equation records the Yukawa part explicitly, and this additional finite angular term is controlled at the order needed for the nonvanishing argument.

A covariant comparison with the moving long-axis frame gives the same leading conclusion. Its angle derivative is \(O(a_0^{-1/2}V^{-3})\). The \(t_5\) row requires odd fast and odd Cartan parity, so only the \(O(V^{-1})\) odd component of the original source can participate. Thus any remaining angular-frame contribution to the original scalar derivative is \(O(a_0^{-4}V^{-4})\). A common frame change cancels between coefficient and detector; the compensated ordinary right action multiplies the zero symmetric row. The variation of the scalar action likewise multiplies that zero. These facts prevent an omitted axis term from competing with the leading derivative below.

## Original row derivative

The exact new basis calculation and the accepted symmetric-placement row are

$$
\left.\partial_x\langle t_{5,A},b_3(x)S_{RA}(x)\rangle\right|_0
=\frac23s^{-9/2},
\qquad
\langle t_{5,A},b_3(0)S_{QA}\rangle=2s^{-7/2}.
\tag{27}
$$

The geometric exclusion for this target holds throughout the planar curve: a bosonic connection pair is a killed trace pair, while a fermionic pair has the wrong external fast-fermion count. Terms carrying the slow momentum at lower fast degree cannot supply the selected degree-five monomial. Thus the actual momentum variation introduces no independent missing quintic term.

Equations (26)–(27), including the retained angular bound, give the normalized projected derivative

$$
s^{-9/2}\left(\frac23+2s\alpha^{Y}(v)+O(V^{-2})\right)
=s^{-9/2}\left(\frac23+O(V^{-2})\right).
\tag{28}
$$

Its real part is positive for all sufficiently large fixed \(V\); the possible order-one cancellation of the \(2/3\) term is excluded by (25) and the angular bound.

Now retain the actual coefficient (3), rather than renormalizing the original source. Define

$$
\rho_A(v)=
\left.\partial_{p_C}
\langle t_{5,A},b_3u_{T,v}\rangle\right|_{p_C=0}.
\tag{29}
$$

The exact internal transport coefficients already established on the symmetric ray are

$$
x_C=\frac{2\sqrt3}{V}+O(V^{-3}),\qquad
x_E=\frac{2(\sqrt2-1)}{V}+O(V^{-3}),\qquad
x_R=-1+O(V^{-2}).
\tag{30}
$$

Using (12), (26), and \(s=2a_0(1+O(V^{-2}))\), the basis-jet contribution is

$$
(-x_Rx_A)J(v)\frac23s^{-9/2}.
\tag{31}
$$

The symmetric-placement source contribution, the fixed-type angular term, and any covariant axis correction are \(O(a_0^{-4}V^{-4})\). Consequently the actual two coefficients are

$$
\boxed{
\begin{aligned}
\rho_C(v)
&=a_0^{-4}\left(\frac{1}{2\sqrt2}V^{-2}+O(V^{-4})\right),\\
\rho_E(v)
&=a_0^{-4}\left(\frac{\sqrt2-1}{2\sqrt6}V^{-2}+O(V^{-4})\right).
\end{aligned}}
\tag{32}
$$

Both are nonzero for sufficiently large fixed \(V\). In the original speed variable their leading terms are \(1/(2\sqrt2\,a_0^3v^2)\) and \((\sqrt2-1)/(2\sqrt6\,a_0^3v^2)\). Formula (32) has the correct homogeneity: under \(a_0\mapsto\lambda a_0\) and \(v,p_C\mapsto\sqrt\lambda(v,p_C)\), a derivative of the degree-five coefficient scales as \(\lambda^{-4}\).

## Passage consequence

The condition \(\rho_A\ne0\) in [first-jet passage](late-triangle-first-jet-passage.md) is therefore satisfied by the original source, with its original odd asymmetry profile, full Cartan transport, physical companion and angular normalization. That note retains the first amplitude derivative and the exact switched phase. Its normalized even-profile detector gives

$$
\langle\Xi_{A,h},U(t_f)s_h\rangle
=h^{17/6}c_A+O(h^3),\qquad
|c_A|=\sqrt{\frac{2\pi}{|\beta_\ell|}}\,
|\rho_A|\sqrt{\frac32}>0.
\tag{33}
$$

The selected scalar phase can be absorbed in the detector. The speed is fixed before \(h\to0\); the nonzero coefficient is allowed to depend on that speed. Since \(17/6<3\), the fixed-time remainder in (33) is smaller than this component; the exact channel-completion error is \(O(h^5)\). With the unchanged cap comparisons of orders \(h^{11/2}\) and \(h^{7/2}\), the passage note consequently gives

$$
\|P_{\rm ch}s_h\|\ge c_vh^{17/6},\qquad
\|\widehat\beta_h\|\ge c_vh^{10/3},\qquad
\operatorname{Im}[g_h,\mathfrak A_h\widehat\beta_h]
\ge c_vh^{17/3}.
\tag{34}
$$

These are additional selected-component consequences. The already established \(h^{5/2}\) component gives stronger bounds for the total channel norm. The same channel map and source-exhaustive cap are used throughout; no new source, independent flux assumption, or changed physical type is introduced.

This result supplies a nonzero first transverse jet after the symmetric four-row rank cancellation. It does not prove full rank on all stationary matching data, exclude cancellation in a global Hermitian matching kernel, establish pointwise radiation at every real energy, or resolve the BFSS eigenvalue question. The complete symmetric observation and its restricted kernel in [canonical geometry](late-triangle-canonical-geometry.md#physical-observation) remain unchanged.
