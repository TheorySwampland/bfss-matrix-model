# Spectator weighted asinh functional calculus

Date: 2026-10-20. Batch: 068. Status: a weighted functional-calculus lemma and its actual full-operator shifted \(h/\log(1/h)\) consequence, with the signed cone term and transformed cutoff defect retained. New deductions await independent review. The unit [ENTRY](../ENTRY.md) was read fully. This note extends the accepted [complete perpendicular quantum form](spectator-complete-perpendicular-quantum-form.md); no unchanged certificate is rerun.

All forty-five configuration variables and the complete Clifford space remain present. The conclusion is a shifted estimate. It does not remove the signed cone term, estimate the transformed defect by ordinary collar mass, or prove an unrestricted nonlinear quantum return contraction.

## Actual operator and cutoff

Use the occupied variables \(z\), the thirty perpendicular configuration variables \(b\), and the seven complementary configuration variables \(c\). Write

$$
H=|b|^2+|hD_b|^2\ge30hI,\qquad
H_c=|c|^2+|hD_c|^2,
$$

$$
\widehat Q=q^w,\qquad
q(z,\zeta_b)=\zeta_b^{\mathsf T}Q(z)\zeta_b,\qquad
\zeta_b=(b,p_b).
\tag{1}
$$

The accepted cone matrix has inertia \((18+,42-)\). Extend its occupied coefficients smoothly with bounded derivatives outside a larger certified compact region; all conclusions involving its sign are localized inside that region. The occupied coefficients commute with the perpendicular canonical operators.

Keep the actual operator

$$
P_\zeta=P_0-\zeta h^{4/3},\qquad
P_0=p^w+hF,
\tag{2}
$$

where \(p\) is the original scalar quartic polynomial and \(F\) is the complete Hermitian linear Clifford symbol. The shift commutes with every observable below. The inherited compact smooth core and its minimal graph closure are the only domain realization used.

It is useful to choose a normal cutoff that commutes with \(H\). Let \(0\le A_{\rm occ}\le I\) be a scalar selfadjoint occupied cutoff, with proper compact kernel support and phase localization strictly inside the certified region. Let \(f\in C_c^\infty([0,\infty))\), \(0\le f\le1\), equal one near zero, and put

$$
R=R_h=\frac{\kappa}{\sqrt{\log(1/h)}},\qquad
\theta=\frac h{R^2},\qquad
\chi=A_{\rm occ}f((H+H_c)/R^2).
\tag{3}
$$

The two factors commute. The normal factor has finite Hermite range and Schwartz kernel. Its phase localization is rapid beyond a larger normal ball; it does not have literal compact normal configuration support. This is sufficient for the polynomial operator (2), and separated-support errors at this mesoscopic scale are \(O_N(h^N)\) for every fixed \(N\).

Define

$$
Q=\chi\widehat Q\chi,\qquad
\Gamma=(I-\chi^2)^{1/2}.
\tag{4}
$$

Both \(\chi\) and \(\Gamma\) strongly commute with \(H\). Thus the energy partition is exact:

$$
\chi H\chi+\Gamma H\Gamma=H.
\tag{5}
$$

No derivative estimate for the square root defining \(\Gamma\) is needed. Quadratic oscillator estimates give

$$
\|\widehat QH^{-1}\|\le C,\qquad
\|QH^{-1}\|\le C,\qquad
\|Q\|\le C_QR^2.
\tag{6}
$$

The first estimate follows by writing each perpendicular quadratic monomial in creation and annihilation operators; its coefficient grows at most linearly in oscillator number. The second uses the commutation of \(\chi\) with \(H\). The last uses \(H\le CR^2\) on the normal range of \(\chi\).

In particular \(Q^2\le C^2H^2\) as forms on \(\mathcal D(H)\). Taking positive square roots gives the stronger form comparison needed below:

$$
|Q|\le CH.
\tag{7}
$$

The weaker statement \(-CH\le Q\le CH\) would not by itself justify (7).

## Weighted divided difference

The next lemma is independent of the BFSS coefficients. Let \(Q\) be bounded selfadjoint, \(H>0\), and let

$$
D=\frac ih[P_0,Q],\qquad E_2=[Q,[Q,D]].
\tag{8}
$$

Assume, on a common form core,

$$
|\langle v,i[Q,H]v\rangle|
\le C_1h\langle v,Hv\rangle,
$$

$$
|\langle v,E_2v\rangle|
\le C_2h^2\langle v,Hv\rangle.
\tag{9}
$$

These hypotheses include form-domain invariance under the bounded \(Q\)-group; the energy inequality below also supplies it by closure from the core. For fixed sufficiently large \(M\), set

$$
\epsilon=Mh,\qquad
g=(Q^2+\epsilon^2)^{-1/4},\qquad
\Phi_\epsilon(x)=\operatorname{arsinh}(x/\epsilon).
\tag{10}
$$

Then

$$
\boxed{
\frac ih[P_0,\Phi_\epsilon(Q)]
=gDg+\mathcal R,\qquad
|\langle v,\mathcal Rv\rangle|
\le\frac C{M^2}\langle gv,Hgv\rangle.
}
\tag{11}
$$

The estimate is relative to the same energy weight as the positive term. It does not use operator monotonicity of \(\operatorname{arsinh}\).

Here is an explicit proof. For a divided-difference kernel \(\psi\), write

$$
\mathcal T_\psi(B)=\iint\psi(x,y)\,dE_Q(x)B\,dE_Q(y).
$$

Define

$$
r(s,t)=
\frac{
((1+s^2)(1+t^2))^{1/4}
\dfrac{\operatorname{arsinh}s-\operatorname{arsinh}t}{s-t}
-1
}{(s-t)^2},
\qquad
r_\epsilon(x,y)=\epsilon^{-2}r(x/\epsilon,y/\epsilon).
\tag{12}
$$

The displayed product means the positive fourth roots on the real line, continued analytically as the product of the individual fourth roots. The diagonal singularities are removable. Indeed, the numerator before subtracting one is symmetric in \(s,t\), equals one at \(s=t\), and hence has a double zero in the difference variable after subtracting one.

For any \(\eta<1\), \(r\) is analytic in the product strip

$$
|\operatorname{Im}s|<\eta,\qquad
|\operatorname{Im}t|<\eta.
$$

On each smaller closed product strip, and for \(|\alpha|\le2\),

$$
|\partial^\alpha r(s,t)|
\le
\frac{C_{\eta,\alpha}
(1+\log(2+|\operatorname{Re}s|+|\operatorname{Re}t|))}
{1+|\operatorname{Re}s|^2+|\operatorname{Re}t|^2}.
\tag{13}
$$

To check the bound, split into two regions. If \(|\operatorname{Re}s-\operatorname{Re}t|\) is a fixed fraction of \(1+|\operatorname{Re}s|+|\operatorname{Re}t|\), the explicit quotient gives (13). In the complementary unbounded region the real parts have the same sign and comparable magnitude. Rescale both by that magnitude and use the removable second difference; the result is \(O((1+|s|+|t|)^{-2})\). On the remaining compact region analyticity supplies the bound. Differentiation up to order two preserves these estimates.

Consequently all shifted boundary functions have bounded \(H^2(\mathbb R^2)\) norm. Plancherel, Cauchy–Schwarz with the weight \((1+s^2+t^2)^{-1}\), and contour shift separately in the four Fourier quadrants give, for every \(\eta'<\eta\),

$$
\int_{\mathbb R^2}
e^{\eta'(|s|+|t|)}|\widehat r(s,t)|\,ds\,dt<\infty.
\tag{14}
$$

The elementary kernel identity is

$$
\frac{\Phi_\epsilon(x)-\Phi_\epsilon(y)}{x-y}
-g(x)g(y)
=g(x)g(y)(x-y)^2r_\epsilon(x,y).
\tag{15}
$$

The double spectral integral therefore gives the exact identity

$$
\frac ih[P_0,\Phi_\epsilon(Q)]-gDg
=g\mathcal T_{r_\epsilon}(E_2)g.
\tag{16}
$$

The first estimate in (9), integrated along the \(Q\)-group, gives

$$
\|H^{1/2}e^{itQ/\epsilon}H^{-1/2}\|
\le e^{C_1|t|/(2M)}.
\tag{17}
$$

The second estimate in (9) says \(E_2=H^{1/2}KH^{1/2}\), with \(\|K\|\le C_2h^2\). Fourier factorization yields

$$
\mathcal T_{r_\epsilon}(E_2)
=\epsilon^{-2}\int_{\mathbb R^2}
\widehat r(s,t)e^{isQ/\epsilon}E_2e^{itQ/\epsilon}\,ds\,dt,
\tag{18}
$$

with Fourier normalization absorbed in \(\widehat r\). Equations (14), (17), and (18) prove (11) when \(M\) is large enough that the energy-growth exponent is smaller than \(\eta'\). The factor \(h^2/\epsilon^2=M^{-2}\) is the required small constant.

## Actual relative hypothesis

For (1)–(4), both estimates (9) hold uniformly as \(h\to0\). The first is particularly direct:

$$
i[Q,H]=\chi\,i[\widehat Q,H]\,\chi,\qquad
|i[\widehat Q,H]|\le ChH
\tag{19}
$$

in form sense. This is the canonical commutation relation for two perpendicular quadratic forms, followed by bounded occupied coefficients.

For clarity, the bookkeeping that proves the second estimate is recorded here. Use normal variables \(y=RY\), with normal semiclassical parameter \(\theta=h/R^2\). A scalar symbol with two exterior perpendicular factors has the form

$$
a=\sum_{j,k}(\zeta_b)_j(\zeta_b)_k
a_{jk}(z,Y;\theta)+h\,a_0(z,Y;\theta),
\tag{20}
$$

where the coefficient families have bounded derivatives on the enlarged normal ball and occupied compact set. Quantization of (20) is \(H\)-form bounded uniformly. Symmetric factorization places the two perpendicular canonical factors outside the coefficient operator. Its ordering correction has size at most \(Ch\), which is absorbed by \(H\ge30h\).

The following closure statements are used only for smooth mesoscopic cutoffs, before applying the critical functional calculus (10).

* The scalar symbol of \(Q\) belongs to (20); its leading part vanishes quadratically in \(\zeta_b\). Symmetric cutoff composition can create a degree-zero correction of size \(h^2/R^2=h\theta\), which belongs to the \(h a_0\) term.
* Commutation with \(Q\) maps the class (20) to \(h\) times that class, with uniform seminorms. A perpendicular Poisson bracket of two functions vanishing quadratically in \(\zeta_b\) still vanishes quadratically there. A complementary or occupied bracket retains all exterior perpendicular factors. Normal cutoff differentiation costs \(R^{-1}\), while the quadratic symbols supply the corresponding normal factors.
* In a higher odd Moyal term, a loss of the remaining perpendicular factors costs at least the quantum unit \(h\). For example, the first possible constant correction from two radius-\(R\) quadratic symbols is \(h^3/R^2=h^2\theta\) in their commutator. After removing the leading commutator factor \(h\), it has size at most \(h\), as required in (20). Higher terms carry further powers of \(\theta\).

These statements can also be checked without an infinite symbolic expansion. In the Hermite basis, the normal polynomial factors have finite bandwidth. A shift across the spectral cutoff replaces \(f(E/R^2)\) by a finite difference with step \(O(h/R^2)\). Each such difference is bounded by the corresponding derivative of \(f\) times a power of \(\theta\). Reordering the creation and annihilation factors contributes \([a_j,a_k^*]=h\delta_{jk}\). These are exactly the factors just counted. The occupied calculus stays at the fixed \(h\) scale. Remainders after any prescribed finite expansion are rapidly localized smoothing operators; taking the expansion sufficiently far absorbs them in the stated \(H\)-form bound, using \(H\ge30h\).

The actual scalar drift

$$
D_{\rm sc}=\frac ih[p^w,Q]
\tag{21}
$$

belongs to (20). The scalar Hamiltonian is even in the full perpendicular group. Its normal quadratic part preserves quadratic perpendicular vanishing under the Poisson bracket, and its actual \(b^4\) and \(b^2c^2\) terms do so as well. The occupied part only differentiates the coefficients. The actual polynomial Moyal terms, as well as the cutoff ordering terms, fit the \(h a_0\) allowance. Applying the closure statement twice gives

$$
|\langle v,[Q,[Q,D_{\rm sc}]]v\rangle|
\le Ch^2\langle v,Hv\rangle.
\tag{22}
$$

For the Clifford contribution, scalarity of \(Q\) rules out an order-zero matrix commutator. Linearity of \(F\) leaves

$$
D_{\rm Cl}=\frac ih[hF,Q]
=h\,(\text{a symbol linear in }\zeta_b)
+h\,(\text{terms with two perpendicular factors}),
\tag{23}
$$

with the same cutoff ordering allowance. A factor \(R^{-1}\) from a normal cutoff is accompanied by two perpendicular factors, so that \(|\zeta_b|^2/R\le C|\zeta_b|\) on its support. Two commutations with \(Q\) contribute two more factors of \(h\). Thus

$$
|\langle v,[Q,[Q,D_{\rm Cl}]]v\rangle|
\le
Ch^3\|v\|\langle v,Hv\rangle^{1/2}
+Ch^3\langle v,Hv\rangle
+Ch^3\|v\|^2.
\tag{24}
$$

Using \(H\ge30hI\), (24) is bounded by \(Ch^2\langle v,Hv\rangle\). This proves the second estimate in (9). The estimate retains the full matrix norm of \(F\); it does not project onto a Clifford eigenspace.

## Shifted logarithmic estimate

Define the exact cutoff commutator and signed cone form by

$$
D_\chi=
\frac ih[P_0,\chi]\widehat Q\chi
+\frac ih\chi\widehat Q[P_0,\chi],
\qquad
T_\chi=\chi\,\sigma\{\Omega^w,\widehat Q\}\,\chi.
\tag{25}
$$

Here \(\sigma=1/200\), and braces denote an anticommutator. The accepted actual perpendicular inequality gives, for a fixed \(\delta>0\) and small \(h\),

$$
D=\chi\frac ih[P_0,\widehat Q]\chi+D_\chi
\ge T_\chi+\delta\chi H\chi+D_\chi-O_N(h^N).
\tag{26}
$$

The small \(R^2H\), \(\sqrt hH\), and \(h^2I\) errors have been absorbed using \(R\to0\) and \(H\ge30hI\). Rapid phase localization of the smooth oscillator cutoff transfers the same inequality to (3). This step occurs before inserting \(g(Q)\).

Set

$$
L=\operatorname{arsinh}\!\left(\frac{C_QR^2}{Mh}\right),
\qquad
A=\frac{\operatorname{arsinh}(Q/(Mh))}{L}.
\tag{27}
$$

Then \(\|A\|\le1\), and \(L\asymp\log(1/h)\). From (11) and (26),

$$
i[P_\zeta,A]
\ge
\frac hL g(T_\chi+D_\chi)g
+\frac{\delta h}L g\chi H\chi g
-\frac{Ch}{M^2L}gHg-O_N(h^N).
\tag{28}
$$

Every fixed polynomial loss from \(g\), whose norm is \((Mh)^{-1/2}\), is included by increasing the index in the preceding rapidly decaying remainder. Equation (28) uses no separated-support assertion about \(g\).

Choose \(M\) fixed and sufficiently large. Add \(\delta h g\Gamma H\Gamma g/L\) and use (5). Equations (7) and \(H\ge30hI\) imply

$$
H\ge c(|Q|+hI),\qquad
gHg\ge
c\frac{|Q|+h}{\sqrt{Q^2+M^2h^2}}
\ge\frac{c'}M I.
\tag{29}
$$

Consequently,

$$
\boxed{
i[P_\zeta,A]
-\frac hL g(T_\chi+D_\chi)g
+\frac{C_*h}L g\Gamma H\Gamma g
\ge\frac{c_*h}{ML}I-O_N(h^N).
}
\tag{30}
$$

Here \(C_*,c_*>0\) are independent of \(h\), while \(M\) is the chosen sufficiently large fixed constant. This is an actual bounded-observable shifted \(h/\log(1/h)\) estimate on the complete Hilbert space, interpreted on the localized form domain below.

The signed form \(gT_\chi g\) is retained exactly. No uniform norm estimate for it follows by commuting \(\Omega^w\) past \(g\), since those operators need not commute.

## Source and minimal domain

Let \(\chi_0\) be an input cutoff with proper compact phase support strictly inside the enlarged region, and put \(v=\chi_0u\). Every weighted form in (30) is then finite. Indeed, \(\chi_0\) maps into the oscillator form domain, \(Q\) has proper occupied smoothing and finite Schwartz normal range, and

$$
g(Q)=\epsilon^{-1/2}I+Qk_\epsilon(Q)
\tag{31}
$$

for a bounded function \(k_\epsilon\) on the bounded spectrum of \(Q\). Thus \(g\) preserves the form regularity needed here. Similarly \(A=Q\ell_\epsilon(Q)\) has range in the minimal domain of the actual polynomial differential operator. Schwartz normal vectors can be approximated by compact smooth vectors in its graph norm.

On the inherited core,

$$
P_\zeta v=\chi_0P_\zeta u+[P_0,\chi_0]u.
\tag{32}
$$

Analytic functional calculus of the bounded \(Q\), or the divided-difference formula already proved, gives the bounded commutator used in (28). Thus, by graph closure,

$$
|\langle v,i[P_\zeta,A]v\rangle|
\le2\|P_\zeta v\|\|v\|
+2|\operatorname{Im}\zeta|h^{4/3}\|v\|^2.
\tag{33}
$$

The last term is absent for real \(\zeta\). It is needed for a complex spectral shift even though that shift does not change the commutator.

Equations (30)–(33) give the explicit source form

$$
\boxed{
\begin{aligned}
&\frac{c_*h}{ML}\|v\|^2
+\frac hL\langle gv,T_\chi gv\rangle\\
&\quad\le
2\|\chi_0P_\zeta u+[P_0,\chi_0]u\|\,\|v\|
+2|\operatorname{Im}\zeta|h^{4/3}\|v\|^2\\
&\qquad
+\frac hL|\langle gv,D_\chi gv\rangle|
+\frac{C_*h}L\|H^{1/2}\Gamma gv\|^2
+O_N(h^N)\|u\|^2.
\end{aligned}
}
\tag{34}
$$

This formulation requires neither a selfadjoint extension of \(P_0\) nor a global \(P_0\)-propagator.

## Remaining obstruction

The improvement over direct normalization of \(Q\) is genuine: (30) has scale \(h/L\), whereas \(Q/R^2\) only supplies the uncertainty scale \(h^2/R^2\). The weighted divided-difference estimate is what prevents the noncommuting functional calculus from losing this improvement.

Two terms still prevent an unrestricted positive escape conclusion. First, \(Q\) has negative directions and \(gT_\chi g\) can cancel the displayed positive lower bound. Second, the defect in (34) is the actual weighted quantity \(\|H^{1/2}\Gamma g v\|^2\), together with the transformed boundary form \(\langle gv,D_\chi gv\rangle\). It is not ordinary collar mass of \(u\).

At \(\epsilon=Mh\), the Fourier representation of \(g(Q)\) samples \(Q\)-evolution at physical times of order \(1/M\). Fixed separated collars therefore do not automatically give \(O(h^\infty)\) tails after applying \(g\); exponential decay in the fixed parameter \(M\) is not such a remainder. No critical-scale pseudolocality replacement is made in this note.

The completed result is precisely (11), the actual relative hypothesis (19)–(24), and the shifted source estimate (34). Removing its signed term or controlling its weighted defect requires additional input.
