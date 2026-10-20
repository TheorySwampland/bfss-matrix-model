# Critical tail interface and radial correction

Date: 2026-10-20. Batch: 066. The unit [ENTRY](../ENTRY.md) was reread in full at the start of this batch.

This note concerns the actual outgoing tail between a fixed critical window and the bulk stable region. It retains the exact frozen dispersion and the actual child clock. It gives exact radial correction identities and a precise mixed \(C^1\) interface for the remaining tail argument. The full interface estimate is not proved here.

The [endpoint-coordinate note](anisotropic-critical-endpoint-coordinate.md) already controls the endpoint phase coordinate and proves a \(C^1\) tail estimate for the Weber model. The present question is the coupled system on a growing rescaled window, where radial feedback changes the phase during the tail.

## Tail and phase scale

Use intrinsic radius \(r=e/a\), and abbreviate

$$
\kappa=\widehat\kappa_n,\qquad
S=\mathcal S_n\asymp_H\kappa^2,\qquad
y=r-r_n,\qquad
h=\kappa^{3/4}.
$$

The outgoing tail is

$$
y_0=M\kappa\le y\le h,
\tag{1}
$$

with one sufficiently large fixed \(M\). Constant factors in the definition of the window boundary can be absorbed into \(M\). Incoming speed and frozen-metric action satisfy

$$
s_0\asymp S,\qquad I_0\asymp S^2
\tag{2}
$$

on fixed positive compact normalized intervals.

Let

$$
B_n(r)=b_n(r)\mathsf J+\mathsf S_n(r),
\qquad
\omega_n(r)=\sqrt{b_n(r)^2-\|\mathsf S_n(r)\|^2}>0
\tag{3}
$$

be the exact outgoing stable logarithm and its positive frequency. On (1),

$$
\omega_n(r)\asymp y,\qquad
\omega_n'(r)=O(1).
\tag{4}
$$

The frozen metric satisfies the local bounds

$$
Q_n-I_2=O(\kappa/y+n^{-1}),
\qquad
(Q_n)_r=O(\kappa/y^2+n^{-1}),
\tag{5}
$$

from the logarithm Taylor estimate used in the [stable-flight note](anisotropic-critical-stable-flight.md). Fixed higher derivatives can be obtained by differentiating the finite-period construction and the same quotient expansion. No approximation of \(\omega_n\) by a linear detuning is made below.

The reason is quantitative. An \(O(n^{-1})\) relative error in the frozen frequency would produce an accumulated error of order

$$
\frac{h^2}{nS}\asymp\frac{\kappa^{-1/2}}n,
\tag{6}
$$

which does not tend to zero. In contrast, an \(O(y)\) relative speed drift gives a dispersion-phase correction of order

$$
\frac{h^3}{S}\asymp\kappa^{1/4}\longrightarrow0.
\tag{7}
$$

## Exact coordinate equation

Use the transverse coordinate of the endpoint note,

$$
X=
\begin{pmatrix}\sqrt{ac_n}\,u\\u'/\sqrt{ac_n}\end{pmatrix},
\qquad
U=Q_n^{1/2}P_n^{-1}X,
\qquad
I=|U|^2.
$$

For the radial correction below, use a **clockwise** angular coordinate:

$$
U=\sqrt I
\begin{pmatrix}\cos\vartheta\\-\sin\vartheta\end{pmatrix}.
\tag{8}
$$

This convention makes the principal angular derivative positive. Write

$$
F=\frac{a^2}{s-r a_t},
\qquad
r_t=\frac{s-r a_t}{a}.
\tag{9}
$$

Substitution of the exact equations into the Floquet transformation gives

$$
U_r=F\omega_n\mathsf J U+\mathcal C_n(r,\beta)U+\mathcal N U,
\tag{10}
$$

$$
\mathcal C_n
=(Q_n^{1/2})_rQ_n^{-1/2}
-Q_n^{1/2}P_n^{-1}(P_n)_rQ_n^{-1/2}.
\tag{11}
$$

Here \(\mathcal N\) contains the exact child-feedback, normalization, and transverse cubic terms. On the critical compact set,

$$
\|\mathcal C_n\|
\le C(\kappa/y^2+n^{-1}),
\qquad
\|\mathcal N\|\le CS.
\tag{12}
$$

Also

$$
\beta_r=2\alpha F+\varepsilon_\beta,
\qquad
\vartheta_r=F\omega_n+\varepsilon_\vartheta,
\tag{13}
$$

$$
|\varepsilon_\beta|\le CS/n,
\qquad
|\varepsilon_\vartheta|
\le C(\kappa/y^2+n^{-1}+S).
\tag{14}
$$

These are exact decompositions; the inequalities estimate their remainders. In particular, the potentially large actual child phase has not been replaced by a constant-speed phase.

## Dispersion comparison in \(C^0\)

The all-phase action bound on this short tail gives \(I\asymp I_0\). The exact radial force then gives

$$
|s(y)-s_0|\le CSy.
\tag{15}
$$

The energy identity gives \(a-a_H=O_H(nS^2)\), and \(|r a_t|\le CI=O(S^2)\). Thus the exact leading dispersion integral

$$
\Phi_{\mathrm{act}}(y)
=\int_{y_0}^{y}F(\eta)\omega_n(r_n+\eta)\,d\eta
$$

can be compared with

$$
\Phi_0(y)
=\frac{a_0^2}{s_0}
\int_{y_0}^{y}\omega_n(r_n+\eta)\,d\eta.
\tag{16}
$$

Uniformly over the tail,

$$
\boxed{
|\Phi_{\mathrm{act}}-\Phi_0|
\le C\left(\frac{h^3}{S}+h^2+nSh^2\right)
=o(1).
}
\tag{17}
$$

This comparison concerns the leading dispersion integral. The connection term in (11) remains in the transverse transfer.

The same constant-speed replacement is unsuitable for the original child angle. Its leading advance is of order \(h/S\), and a relative speed drift of order \(h\) can change that advance by order

$$
h^2/S\asymp\kappa^{-1/2}.
\tag{18}
$$

Even the constant-action radial model has this error. The correct interface therefore retains the actual child angle and estimates its derivative with the weight \(S\).

## Exact radial quadratic form

Put

$$
q_{\mathrm{pot}}=3e^2+2w^2,\qquad
k=\frac{3e}{q_{\mathrm{pot}}},
\qquad
p=s-k uu'.
$$

Direct differentiation gives the exact identity

$$
p_t
=-\frac{3e}{q_{\mathrm{pot}}}
\bigl(u'^2+q_{\mathrm{pot}}u^2\bigr)
-k_t uu'
+\frac{3e}{q_{\mathrm{pot}}}u^4.
\tag{19}
$$

Let \(W_J(r,\beta)\) be the quadratic matrix for the physical action from the endpoint note, and define

$$
\eta=\frac{3e^2}{q_{\mathrm{pot}}},
\qquad
W_p
=\eta W_J+\frac{k_t}{2\sqrt3}
\begin{pmatrix}0&1\\1&0\end{pmatrix}.
\tag{20}
$$

Then

$$
p_t=-\sqrt3\,X^TW_pX
+\frac{3e}{q_{\mathrm{pot}}}u^4.
\tag{21}
$$

All coefficients in (20) are explicit functions of \(r,a,s,\beta\). For example, with \(D=3r^2+2C(\beta/\alpha)^2\),

$$
k_t
=\frac{s}{a^2}
\left(\frac3D-\frac{18r^2}{D^2}\right)
-\frac{24rC(\beta/\alpha)C'(\beta/\alpha)}{D^2}.
\tag{22}
$$

This formulation includes the small quadratic correction in \(p_t+\sqrt3J\) exactly, rather than leaving a phase-dependent relative \(O(n^{-2})\) error to be differentiated later.

Let \(v_\vartheta=(\cos\vartheta,-\sin\vartheta)^T\), and define

$$
H_p(r,a,s,\beta,\vartheta)
=v_\vartheta^T
Q_n^{-1/2}P_n^TW_pP_nQ_n^{-1/2}
v_\vartheta.
$$

Equation (21) becomes

$$
\boxed{
p_r=-\frac{\sqrt3F}{a}I H_p+R_4,
\qquad
R_4=
\frac{3e\,u^4}{q_{\mathrm{pot}}r_t}.
}
\tag{23}
$$

In the critical region \(|R_4|\le C I^2/(n^3S)\).

## Oscillatory radial correction

Take the mean of \(H_p\) over the original child angle at fixed \(r,a,s,\vartheta\):

$$
\overline H_p
=h_0(r,a,s)
+\operatorname{Re}\!\left(h_2(r,a,s)e^{2i\vartheta}\right).
\tag{24}
$$

The quadratic dependence on \(v_\vartheta\) makes (24) exact. The available frozen bounds imply

$$
H_p-\overline H_p=O(n^{-1}),
\qquad
h_2=O(\kappa/y+n^{-1}),
\qquad
\partial_r h_2=O(\kappa/y^2+n^{-1}).
\tag{25}
$$

The mean-zero child primitive \(\partial_\beta^{-1}\) below is defined with period \(2\pi\), holding all other variables fixed.

Define

$$
K_f
=\frac{\sqrt3 I}{2\alpha a}\,
\partial_\beta^{-1}(H_p-\overline H_p),
\tag{26}
$$

$$
K_s
=\frac{\sqrt3 I}{2a\omega_n}\,
\operatorname{Im}\!\left(h_2e^{2i\vartheta}\right).
\tag{27}
$$

The principal child-frequency derivative of \(K_f\) cancels the mean-zero part of (23). The principal transverse-frequency derivative of \(K_s\) cancels the second term in (24). These cancellations use the actual common factor \(F\), so they do not require freezing the radial speed.

There is one additional fast commutator: differentiating \(K_f\) in the principal transverse direction produces \(F\omega_n\partial_\vartheta K_f\). It has zero child mean. Define

$$
K_2
=-\frac{\omega_n}{2\alpha}\,
\partial_\beta^{-1}\partial_\vartheta K_f.
\tag{28}
$$

Its principal child derivative cancels that commutator exactly.

The correction sizes are

$$
\boxed{
K_f=O(I/n),\qquad
K_s=O\!\left(I\kappa/y^2+I/(ny)\right),
\qquad
K_2=O(Iy/n).
}
\tag{29}
$$

### Exact corrected identity

Set

$$
L=K_f+K_s+K_2,\qquad
\Pi=p+L,
$$

and let

$$
\mathfrak D
=\partial_r+a_r\partial_a+s_r\partial_s+I_r\partial_I
$$

act on the displayed correction coefficients while holding both angles fixed. Equations (13) and (23)–(28) give

$$
\boxed{
\begin{aligned}
\Pi_r={}&-\frac{\sqrt3F}{a}I h_0+R_4
+\mathfrak D L\\
&+\varepsilon_\beta\,
\partial_\beta(K_f+K_2)
+\varepsilon_\vartheta\,\partial_\vartheta L
+F\omega_n\,\partial_\vartheta K_2.
\end{aligned}
}
\tag{30}
$$

This is an exact identity along the actual trajectory. The last principal-frequency term now has size \(O(Sy^2/n)\), rather than the \(O(Sy/n)\) term left after only (26)–(27).

For example, the bounds

$$
|I_r|\le CI(\kappa/y^2+n^{-1}+S),
\quad |s_r|\le CS,\quad |a_r|\le CS/n
$$

and the differentiated quotient bounds give

$$
|\partial_r K_s|
\le CI(\kappa/y^3+1/(ny^2)),
\qquad
|\partial_r K_f|
\le CI(\kappa/(ny^2)+n^{-1}).
$$

Together with (14), these show that the correction and its integrated nonprincipal remainder are small in \(C^0\). In particular, a sufficient coarse bound is

$$
\sup\frac{|L|}{S}
+\frac1S
\int_{y_0}^{h}
\left|
\Pi_r+\frac{\sqrt3F}{a}Ih_0
\right|dy
\le
C\left(
\frac{\kappa}{M^2}
+\frac{\kappa}{nM}
+\frac{h^2}{n}
+\frac{S}{n}
\right).
\tag{31}
$$

The bound is intended for fixed sufficiently large \(M\) and then large \(n\). It does not assert a mixed derivative estimate for the right side of (30).

## Required mixed \(C^1\) interface

Use incoming coordinates

$$
\xi=(c,\zeta,\beta_0,\vartheta_0),
\qquad
c=s_0/S,\qquad
\zeta=I_0/s_0^2,
$$

on fixed compact scalar intervals. Let \(U_{\mathrm{fr}}\) solve the exact frozen-parameter tail equation

$$
(Y_{\mathrm{fr}})_r
=\frac{a_0^2}{s_0}B_n(r)Y_{\mathrm{fr}},
\qquad
U_{\mathrm{fr}}=Q_n(r)^{1/2}Y_{\mathrm{fr}},
\tag{32}
$$

with the same input metric vector. This reference retains the exact \(B_n(r)\) and hence the exact dispersion in (16).

One useful sufficient interface would be, uniformly on every prefix of the tail,

$$
\boxed{
\left\|
\frac{R(-\Phi_0)U}{\sqrt{I_0}}
-\frac{R(-\Phi_0)U_{\mathrm{fr}}}{\sqrt{I_0}}
\right\|_{C^1_\xi}
=o_n(1),
}
\tag{33}
$$

together with a normalized radial estimate strong enough to differentiate (17), for example

$$
\left\|\frac{p}{p_0}-1\right\|_{C^1_\xi}
\le Ch,
\qquad
S\|D_\xi\beta\|\le C(h+S).
\tag{34}
$$

The second estimate in (34) keeps the actual child angle; it does not compare that angle in \(C^0\) with a frozen clock. Estimates (33)–(34), including section hitting-time derivatives at the outer endpoint, would supply the tail portion of a weighted return-map argument.

The formulas above establish neither (33) nor the full derivative estimate in (34). They identify a finite correction chain that removes the principal radial oscillations before those estimates are attempted.

## Remaining oscillatory estimate

The most direct unresolved transverse term can be displayed without replacing the exact dispersion. In the dispersion-removed frame, the metric connection has an oscillatory coefficient of size \(\kappa/y^2\). Comparing the actual and frozen phases produces an integral of the form

$$
\int_{M\kappa}^{h}
\frac{\kappa}{y^2}\,
e^{2i\Phi_0(y)}
\left(e^{2i(\Phi_{\mathrm{act}}-\Phi_0)(y)}-1\right)
\mathcal V(y)\,dy,
\tag{35}
$$

where \(\mathcal V\) contains bounded amplitude matrices.

The \(C^0\) estimate (17) does not justify differentiating (35) by an absolute bound. The model sizes

$$
\partial_c\Phi_0=O(y^2/S),
\qquad
\Phi_{\mathrm{act}}-\Phi_0=O(y^3/S)
$$

would give

$$
\int^{h}
\frac{\kappa}{y^2}
\frac{y^2}{S}
\frac{y^3}{S}\,dy
=O(\kappa h^4/S^2)=O(1).
\tag{36}
$$

Thus the desired vanishing mixed derivative cannot be inferred from the small phase difference alone.

An integration by parts in the exact phase, whose derivative is \(\asymp y/S\), formally replaces this loss by a boundary scale

$$
\kappa h^2/S\asymp\kappa^{1/2}\longrightarrow0.
\tag{37}
$$

To make that argument a theorem, the differentiated amplitude matrices and the remainders in (30) must be controlled in one coupled variation estimate. In particular, a bound already assuming the desired transverse \(C^1\) convergence would be circular.

The fast-child terms have a different scale. Their coefficients can be averaged with periodic primitives because \(\beta_r\asymp S^{-1}\). Pointwise phase derivatives need not be small throughout (1); integrated bounds can be sufficient on this shrinking tail. The explicit correction \(K_2\) records why retaining one more child primitive helps the radial derivative: the final principal remainder is quadratic, rather than linear, in the small detuning \(y\).

## Scope

The new actual statements are the retained-dispersion \(C^0\) estimate, the exact radial quadratic form, and the exact correction identity (30), with their displayed size bounds. The proposed mixed \(C^1\) interface remains open at the coupled oscillatory estimate (35).

This note does not close the full stable-flight criterion and does not claim an actual infinite critical survivor.
