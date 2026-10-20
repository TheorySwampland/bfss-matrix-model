# SU(4) low probe dyadic criterion

Date: 2026-10-20. Batch: 072. Status: an explicit growth condition on the actual low-energy derivative constants that suffices for a fractional outer-moment correction, and an exact zero-Schur reduction of those constants. Each shell constant is finite by Batch 070 on its positive half and by the ordinary spectral gap on its negative half. No uniform growth rate as the shell approaches zero is proved here. The original reference, finite probe, complete source space, and ground principal coordinate remain unchanged. The unit [entry](../ENTRY.md) was reread in full. These deductions await independent review.

## Literal low endpoint

Keep the fixed whole-band reference and the actual normalized dressing of [probe return first moment](su4-probe-return-first-moment.md):

$$
h=H_3+C_3C_3^*,\qquad
\mathcal N=\ker h,\qquad Q_h=1-\Pi_{\mathcal N},
\qquad
R_h(\zeta)=Q_h(h-\zeta)^{-1}Q_h.
\tag{1}
$$

Use one small fixed interval \((0,\delta_*)\) with no positive \(h\)-atom, as supplied by [penalty zero resolvent](su3-penalty-zero-resolvent.md), equation (18). The finite probe is \(B_3\), and

$$
\mathcal E(\zeta)=C_3^*Q_d(\zeta),\qquad
\mathcal S(\zeta)=Q_d^\#(\zeta)B_3,\qquad
F(\zeta)=\mathcal E(\zeta)R_h(\zeta)\mathcal S(\zeta).
\tag{2}
$$

The complete child variable is retained in \(R_h\). The parameter is the shifted energy \(\zeta=z-|p_y|^2/2\), on a fixed compact momentum cap. Every cutoff in \(Q_d\) is in its original supported position.

The actual gapped inverse calculation in the 071 note gives, at every required fixed weight,

$$
\begin{aligned}
\mathcal E,\ \mathcal E'
&:\mathcal D_t\longrightarrow\mathscr C_{3,t+3/2},\\
\mathcal S,\ \mathcal S'
&:\mathbb C^m\longrightarrow\mathcal Y_N
\quad\text{for every prescribed finite }N .
\end{aligned}
\tag{3}
$$

Only the full-fast inverse is differentiated in these endpoint statements. The maps are holomorphic on a fixed neighborhood of the zero shifted-energy interval.

For \(1<s<3/2\), the stronger-weight zero limit and its graph realization imply that \(F(\zeta)\) has a common limit \(F(0)\) in the unweighted child source norm as \(\zeta\to0\) from either half-plane. To retain the form endpoints, insert wider fixed smooth functions of the actual \(h\) on the two sides of its localized reduced resolvent. Their scalar-weight calculus maps \(\mathcal Y_s\) to \(L_s^2\) and \(L_{-s}^2\) to \(\mathcal D_{-s}\); the remaining spectral part is analytic. This uses the zero limit in its actual placement and does not commute a spatial weight through \(Q_h\). Equation (3) then leaves positive output weight \(3/2-s\). In particular,

$$
\sup_{0<|\zeta|<\delta_*}\|F(\zeta)\|<\infty,
\qquad
F(\zeta)\longrightarrow F(0)\quad\text{in norm}.
\tag{4}
$$

No power rate is assigned to (4).

## Exact shifted-shell constant

Fix \(0<\epsilon<1/4\) and put

$$
b=\frac52-\epsilon,\qquad a=b-\frac32=1-\epsilon,
\qquad
\delta_n=2^{-n}\delta_*.
\tag{5}
$$

Shrink \(\delta_*\) once so that the doubled shell below remains in the atom-free zero window. Both signs of the real shifted energy are included in this definition; the two selected values coincide at negative energies. Define the literal derivative constant

$$
\boxed{
D_n=
\max_{\pm}\,
\sup_{\delta_n/2\le|\lambda|\le2\delta_n}
\left\|
r_x^{-a}\mathcal E(\lambda)\,
Q_h(h-\lambda\mp i0)^{-2}Q_h\,
\mathcal S(\lambda)
\right\|.
}
\tag{6}
$$

On the finite probe output, \(r_x=1\). On every proper source component it is the original child source radius. These constants include all original source multiplicities and the reflected dressing. There is no replacement by an arbitrary Schwartz column or by a cutoff current.

For every fixed \(n\),

$$
D_n<\infty.
\tag{7}
$$

Indeed, apply [reduced derivative resolvent](su3-positive-reference-reduced-derivative-resolvent.md) on a compact positive interval containing that shell. There are no positive atoms there. Its ground contribution, if first retained in the off-energy part, can be subtracted explicitly. The right endpoint has the required \(5/2\) input weight by (3), and the \(3/2\) extraction converts the physical output weight \(-b\) to \(-a\). The negative half of each fixed shell has an ordinary spectral gap, so its constant is also finite. This argument fixes one finite constant per shell; it supplies no bound uniform in \(n\).

The full derivative of \(F^\pm(\lambda)\) is

$$
\frac{dF^\pm}{d\lambda}
=\mathcal E'R_h^\pm\mathcal S
+\mathcal E R_h^{[2],\pm}\mathcal S
+\mathcal E R_h^\pm\mathcal S'.
\tag{8}
$$

Here \(R_h^{[2],\pm}\) denotes the selected limit of \(Q_h(h-\zeta)^{-2}Q_h\); it is not formed by composing two weighted first-boundary maps. The first and last terms are uniformly bounded in unweighted source norm near zero, by the ordinary zero LAP and (3). Thus, for a fixed constant \(C_0\),

$$
\sup_{\delta_n/2\le|\lambda|\le2\delta_n}
\left\|r_x^{-a}\frac{dF^\pm}{d\lambda}\right\|
\le C_0+D_n .
\tag{9}
$$

The derivative in (8) is the actual weighted boundary derivative on each positive compact interval and the ordinary resolvent derivative on each negative one. It is not inferred from zero-energy continuity.

## Sufficient growth rate

A sufficient quantitative condition is

$$
\boxed{
D_n\le C\,\delta_n^{-\kappa}
\quad\text{for some }0\le\kappa<\epsilon.
}
\tag{10}
$$

This condition is strictly weaker than a uniform zero derivative bound when \(\kappa>0\). Set \(\alpha=1-\kappa\). Equations (9)–(10) give

$$
\left\|r_x^{-a}\frac{dF^\pm}{d\lambda}\right\|
\le C'|\lambda|^{-\kappa}.
\tag{11}
$$

Integrating on either side of zero and using \(0\le\kappa<1\) proves

$$
\left\|r_x^{-a}
\bigl(F^\pm(\lambda)-F^\pm(\mu)\bigr)\right\|
\le C''|\lambda-\mu|^\alpha.
\tag{12}
$$

By (4), the endpoint obtained by integrating (11) is the actual \(F(0)\). In particular (12) holds with \(\mu=0\). If the two arguments have opposite signs, apply this bound twice through the common zero limit; \(|\lambda|^\alpha+|\mu|^\alpha\le2^{1-\alpha}|\lambda-\mu|^\alpha\). No summation of unknown boundary distributions at zero is involved.

The comparison of exponents is

$$
\boxed{
a=1-\epsilon<1-\kappa=\alpha,\qquad a>\frac34.
}
\tag{13}
$$

Consequently there is room to choose

$$
a\le s<\alpha,\qquad s>\frac12.
\tag{14}
$$

This is precisely the relation required by the [fractional momentum criterion](mixed-weight-fractional-symbol-bound.md) for a symbol that is bounded without a child weight and is \(\alpha\)-Hölder after multiplication by \(r_x^{-a}\). On the compact momentum cap, the map \(p\mapsto E-|p|^2/2\) is Lipschitz. The centered positive-side contribution \(1_{\{\lambda>0\}}(F^\pm(\lambda)-F(0))\) extends by zero across \(\lambda=0\) with the same weighted Hölder exponent, by (12).

Condition (10) explicitly includes both signs of the shifted energy. The ordinary negative-energy gap proves finiteness of each negative-shell constant but supplies no growth rate adequate for (10). Neither sectorial analyticity nor (4) alone gives that rate on the positive boundary.

## Actual zero-Schur derivative

Here is a concrete reduction of the constants in (6), keeping the complete penalty. Use the notation of the 069 zero construction:

$$
\begin{gathered}
H=H_3,\quad P_0=1-\Pi_0,\quad
R(\zeta)=P_0(H-\zeta)^{-1}P_0,\\
C_0=\Pi_0C_3,\quad
\mathcal E_0=\operatorname{Ran}C_0,\quad
A=C_0C_0^*|_{\mathcal E_0}>0,\\
C_1=P_0C_3,\quad
B=C_1C_0^*:\mathcal E_0\to P_0\mathscr H_3,\\
\Pi_{\mathcal R}=C_0^*A^{-1}C_0,\quad
D=C_1(1-\Pi_{\mathcal R}),\quad
M(\zeta)=1+D^*R(\zeta)D.
\end{gathered}
\tag{15}
$$

The source \(D\) remains infinite dimensional. The actual zero theorem proves a uniform bound \(C_M=\sup\|M(\zeta)^{-1}\|<\infty\) in a fixed neighborhood of zero. With

$$
R_D=R-RDM^{-1}D^*R,\qquad
J(\zeta)=1-DM(\zeta)^{-1}D^*R(\zeta),
\tag{16}
$$

the derivative identity is exactly

$$
\boxed{
R_D'(\zeta)=J^\#(\zeta)\,R(\zeta)^2\,J(\zeta).
}
\tag{17}
$$

In particular, for an actual finite test column \(f\), its effective source is

$$
\boxed{
J_f=f-DM^{-1}D^*Rf,
\qquad
R_D'f=R^2J_f-RDM^{-1}D^*R^2J_f.
}
\tag{18}
$$

Thus a quantitative bound requires information about this source, not only about the original finite column \(f\). For example, define on the same two-sided shifted shell

$$
\begin{aligned}
A_{n,f}&=\sup\|R^2J_f\|_{\mathcal D_{-b}},\\
B_{n,f}&=\sup\|D^*R^2J_f\|_{\mathrm{source}},\\
C_{\mathrm{mix}}&=\sup\|RD\|_{\mathrm{source}\to\mathcal D_{-1}}.
\end{aligned}
\tag{19}
$$

The last constant is already finite by the actual 069 mixed-factor estimate and its graph form. Since \(\mathcal D_{-1}\subset\mathcal D_{-b}\),

$$
\boxed{
\sup\|R_D'f\|_{\mathcal D_{-b}}
\le A_{n,f}+C_{\mathrm{mix}}C_M B_{n,f}.
}
\tag{20}
$$

This identifies two literal original-child derivative placements whose growth would control this part of (6). No weighted boundedness of \(M^{-1}\) on an unstated source scale is assumed.

## Finite ground reconstruction

The lifted original ground directions are retained exactly. With

$$
\begin{aligned}
T(\zeta)&=(A-\zeta)^{-1}A^{-1},\\
\mathcal B(\zeta)&=1-\zeta T(\zeta)B^*R_D(\zeta)B,\\
K(\zeta)&=\mathcal B(\zeta)^{-1}T(\zeta),\\
L(\zeta)&=\binom{-(A-\zeta)^{-1}B^*}{1},
\end{aligned}
\tag{21}
$$

the actual reduced resolvent is

$$
\boxed{
R_h(\zeta)
=(A-\zeta)^{-1}|_{\mathcal E_0}
+L(\zeta)
\bigl[R_D(\zeta)
+\zeta R_D(\zeta)BK(\zeta)B^*R_D(\zeta)\bigr]
L^\#(\zeta).
}
\tag{22}
$$

Differentiating (22) is an exact finite product rule. Beyond the controlled ordinary resolvent factors, it requires \(R_D'f\), \(R_D'B\), and their finite pairings with \(B^*\); \(K'\) contains \(B^*R_D'B\). The finite list of columns in (19) therefore includes the literal \(P_0\)-component of the input in (2) and \(B\), with the finite coefficients supplied by \(L^\#\).

The column \(B\) is not declared Schwartz. Its established moments are every order strictly below \(5/2\). Since the present \(b=5/2-\epsilon\) is strictly below that endpoint, pairing \(B^*\) against \(\mathcal D_{-b}\) is justified. If the exact endpoint \(b=5/2\) were requested instead, those finite pairings would need a separate estimate.

## Source weight still required

The actual source information entering (15) is

$$
\rho^t\chi(H)D\in\mathcal B
\quad\text{for every }1<t<\frac32.
\tag{23}
$$

The stronger original exterior zero inverse in [all-rank zero Green](all-rank-zero-green.md), equations (13)–(14), allows

$$
G_R(0):L^2_{q+2}\longrightarrow\mathcal Z_q,
\qquad -\frac92<q<\frac52.
\tag{24}
$$

In particular the two original exterior inverses would accept the exact input weight \(3/2\) and reach \(\mathcal Z_{-5/2}\). Using only (23), however, the literal weight bookkeeping is

$$
L^2_{3/2-\eta}
\longrightarrow\mathcal Z_{-1/2-\eta}
\longrightarrow\mathcal Z_{-5/2-\eta},
\qquad \eta>0.
\tag{25}
$$

There is no Hardy endpoint obstruction at \(3/2\); that strict loss comes from the available penalty source estimate. Moreover, (24) is an exact-zero exterior result. Even an improvement of (23) to its endpoint would still require a real-boundary argument to bound (19) on the positive halves of the shells.

The original probe itself has a useful low spectral gap. In the prescribed construction \(B_3\) consists of positive-band smooth spectral images of probes for \(h_{3,0}\), and \(h=h_{3,0}+B_3B_3^*\). The corresponding positive spectral subspace of \(h_{3,0}\) reduces \(h\). Hence a sufficiently low fixed \(\chi(h)\) obeys

$$
\chi(h)B_3=0,\qquad
\boxed{\chi(h)\mathcal S
=-\chi(h)U\,U_d^\#B_3.}
\tag{26}
$$

The construction is specified in [inherited threshold reference](su4-inherited-threshold-reference.md), equations (2)–(4), through the probe prescription of [positive threshold penalty reference](positive-threshold-penalty-reference.md), equations (35)–(38). The slow coefficient \(U_d^\#B_3\) retains its actual moments and fixed collars. Equation (26) does not remove this dressing leakage, and does not show that its effective source \(J_f\) in (18) has a better weight or quantitative shell growth.

The ground term of the full product resolvent remains \(\Pi_{\mathcal N}\otimes(T_y-z)^{-1}\), with its actual endpoint coefficients. The finite result of this note is the explicit rate requirement \(\kappa<\epsilon\), the already finite shell constants (6), and their exact complete-source reduction (17)–(22). That rate remains unproved.
