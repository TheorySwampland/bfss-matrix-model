# Full variation of an adapted critical window

Date: 2026-10-20. Batch: 068. The unit [ENTRY](../ENTRY.md) was reread in full.

This note extends the accepted local crossing and [child-phase derivative](anisotropic-critical-child-derivative.md) to the full first-derivative matrix in adapted endpoint coordinates. The original child angle is retained. Two small periodic corrections are used inside the proof and are undone at both endpoints.

The distinction needed in a composition is explicit: the outgoing child angle has a speed derivative of order \(\kappa^{-1}\), but its derivatives in normalized action and transverse direction are bounded. The scalar and transverse-direction part of the local map converges in \(C^1\) to the corresponding metric Weber map.

## Exact endpoint coordinate

Fix a sufficiently large finite \(M\), and write

$$
\kappa=\widehat\kappa_n,\qquad S=\mathcal S_n\asymp_H\kappa^2,
\qquad
x=\frac{r-r_n}{\kappa},\qquad -M\le x\le M.
\tag{1}
$$

Fixed constants in the definition of the intrinsic window are absorbed into \(M\). Both endpoints are actual sections \(r=e/a=\text{constant}\).

Use

$$
X=
\begin{pmatrix}\sqrt{ac_n}\,u\\u'/\sqrt{ac_n}\end{pmatrix},
\qquad
p=s-\frac{3euu'}{3e^2+2w^2},\qquad
c=\frac pS,\qquad
Y=\frac{P_n(r,\beta)^{-1}X}{S}.
\tag{2}
$$

The fixed rotation used to put the local logarithm into Weber form is included in \(P_n\). It does not depend on the source state. Write \(H_\pm=Q_n(r_n\pm M\kappa)^{1/2}\) for the positive metric square roots at the stable endpoints. Define the actual source coordinates by

$$
H_-Y_-=\sqrt{\iota}\,v_\phi,\qquad
\iota=\frac{I_-}{S^2},\qquad
v_\phi=(\cos\phi,-\sin\phi)^T,
\tag{3}
$$

and retain the original lifted child angle \(\beta\). The scalar variables \(c,\iota\) range over fixed positive compact intervals.

The exact energy solves for \(a\) near \(a_H=(H/4)^{1/4}\). Indeed, substitute \(s=p+d\), \(X=SP_nY\), and

$$
d=\frac{3rX_1X_2}{a(3r^2+2C(\beta/\alpha)^2)}
\tag{4}
$$

in

$$
4a^4+s^2+2\sqrt3\,arJ=H.
\tag{5}
$$

The derivative in \(a\) is bounded away from zero. On a fixed neighborhood of the normalized data,

$$
a-a_H=O_M(nS^2),
\tag{6}
$$

and its fixed finite collection of state derivatives is bounded by a polynomial in \(n\) times \(S^2\). These statements concern the exact energy surface.

At the output use the same convention,

$$
c_+=p_+/S,\qquad H_+Y_+=\sqrt{\iota_+}\,v_{\phi_+},
$$

and let \(\beta_+\) denote the original child-angle lift obtained by the actual flow.

## Derivative block

Let \(T_M(c)\) be the limiting Weber transfer with the two endpoint metrics included, in the normalization (1)–(3). Define

$$
G_M(c,\phi)=|T_M(c)v_\phi|^2,\qquad
F_M(c,\phi)=\arg_{\rm cw}\bigl(T_M(c)v_\phi\bigr).
\tag{7}
$$

Angular formulas are interpreted in local lifts. Set

$$
\epsilon_n=\frac{C_M}{n}+P_M(n)\kappa\longrightarrow0.
\tag{8}
$$

Here and below \(P_M\) is a fixed polynomial. The following estimates hold uniformly on the source compact set:

$$
\boxed{
\begin{aligned}
\|c_+-c\|_{C^1_{c,\iota,\phi}}&\le P_M(n)\kappa,\\
\|\iota_+-\iota G_M(c,\phi)\|_{C^1_{c,\iota,\phi}}
&\le\epsilon_n,\\
\|\phi_+-F_M(c,\phi)\|_{C^1_{c,\iota,\phi}}
&\le\epsilon_n .
\end{aligned}}
\tag{9}
$$

The child column is smaller in this adapted chart:

$$
\boxed{
|\partial_\beta c_+|
+|\partial_\beta\iota_+|
+|\partial_\beta\phi_+|
\le P_M(n)\kappa^2.
}
\tag{10}
$$

The useful refined entries are

$$
\boxed{
|\partial_\iota c_+|+|\partial_\phi c_+|\le C_M\kappa,
\qquad
|\partial_\iota\phi_+|
+\left|\partial_\iota\frac{\iota_+}{\iota}\right|
\le P_M(n)\kappa.
}
\tag{11}
$$

For the child angle,

$$
\boxed{
|\partial_c\beta_+|\le \frac{C_M}{\kappa},\qquad
|\partial_\iota\beta_+|+|\partial_\phi\beta_+|\le C_M,\qquad
|\partial_\beta\beta_+-1|\le P_M(n)\kappa.
}
\tag{12}
$$

The actual physical travel time \(T\), with time zero at the input section, satisfies

$$
\boxed{
|\partial_cT|\le \frac{C_M}{\kappa},\qquad
|\partial_\iota T|+|\partial_\phi T|\le C_M,\qquad
|\partial_\beta T|\le P_M(n)\kappa.
}
\tag{13}
$$

Thus the large clock derivative belongs to the speed column. An undifferentiated \(O(\kappa^{-1})\) bound for every scalar column would discard information essential to a composition.

## Fixed-window equation

All equations below use the actual intrinsic coordinate \(x\), not a common physical time. Put

$$
C_n(x,\beta)=P_n^{-1}(P_n)_r,\qquad
A_n(x)=\frac{a_H^2\kappa}{S}B_n(r_n+\kappa x),\qquad
b_n=\frac{2\alpha a_H^2\kappa^2}{S}.
\tag{14}
$$

The accepted frozen construction gives \(A_n=O_M(1)\), \(b_n\asymp_H1\), and convergence of \(A_n\) and the endpoint metrics to their Weber counterparts with error \(C_M/n+P_M(n)\kappa\). Also,

$$
C_n=O_M(n^{-1}),\qquad
\partial_\beta C_n=O_M(1).
\tag{15}
$$

For example, the second estimate follows by differentiating the exact frozen equation for \(P_n\) in \(r\): \(P_{n,r}=O(n^{-1})\), while the original frozen generator has size \(O(n)\). Higher derivatives needed in the finite calculation below have fixed polynomial bounds.

The exact transformed equations can be written

$$
\begin{aligned}
Y_x&=\frac{A_n(x)}cY-\kappa C_n(x,\beta)Y
+\kappa^2 R_{0,n}(x,c,Y,\beta),\\
c_x&=\kappa f_n(x,c,Y,\beta),\\
\beta_x&=\frac{b_n}{\kappa c}
+\kappa g_{0,n}(x,c,Y,\beta).
\end{aligned}
\tag{16}
$$

The functions \(R_{0,n},g_{0,n}\) and their required state derivatives have polynomial bounds. The radial coefficient has uniformly bounded derivatives in \(c,Y\) and satisfies

$$
f_n=\overline f_n(x,c,Y)+f_n^\circ(x,c,Y,\beta),
\qquad \langle f_n^\circ\rangle_\beta=0,
$$

$$
|f_n^\circ|+|D_{c,Y}f_n^\circ|
\le C_M/n,\qquad
|\partial_\beta f_n^\circ|
\le C_M/n+P_M(n)\kappa.
\tag{17}
$$

Here the mean is taken at fixed \(x,c,Y\), on the exact energy chart.

For completeness, the powers in (16) can be seen directly. By (4),

$$
s-ra_t=Sc+S^2\delta_n(x,c,Y,\beta),
$$

where \(\delta_n\) is bounded and its child derivatives can grow polynomially. Consequently

$$
SF=\frac{Sa^2}{s-ra_t}
=\frac{a_H^2}{c}+S E_n(x,c,Y,\beta).
\tag{18}
$$

The fixed-window logarithm is \(B_n=O_M(\kappa)\). Therefore the correction \(SE_n\) in (18) contributes \(O(P_M(n)\kappa^2)\) to the transverse equation in \(x\). The remaining normalization and nonlinear terms are no larger.

For the radial equation, use the exact quadratic form

$$
p_r=-\frac{\sqrt3F}{a}\,X^TW_pX+R_4.
\tag{19}
$$

Since \(X=SP_nY\), it has the second form in (16). The child fluctuation of \(P_n^TW_pP_n\) is \(O_M(n^{-1})\). Its first child derivative has the same order, up to exponentially small polynomial errors, by the frozen metric cancellation already used in the accepted child-derivative proof. The feedback in (18), the energy correction (6), and the quartic term are smaller and give (17).

The child equation \(\beta_r=2\alpha F+\varepsilon_\beta\) gives the last line of (16) directly. In particular, no approximation of the original child phase itself has been made.

## Two periodic corrections

The coefficient \(-\kappa C_n\) is small in \(C^0\), but differentiating it along a speed variation can introduce \(\partial_c\beta=O(\kappa^{-1})\). A bound for its size alone therefore does not prove the speed column of (9).

Let

$$
C_n^\circ=C_n-\langle C_n\rangle_\beta,\qquad
Z_n=\partial_\beta^{-1}C_n^\circ,\qquad
L_n=\partial_\beta^{-1}f_n^\circ,
\tag{20}
$$

using zero-mean periodic primitives. Define the auxiliary changes

$$
Y=\exp\left(-\frac{\kappa^2c}{b_n}Z_n\right)\widehat Y,
\qquad
\widehat c=c-\frac{\kappa^2c}{b_n}L_n(x,c,Y,\beta).
\tag{21}
$$

They are uniformly invertible near the compact set. Their size and their first derivatives in \(c,Y,\beta\) are \(O_M(\kappa^2/n)\). The original child coordinate is unchanged.

The leading child derivative of the first correction in (21) is \(-\kappa C_n^\circ\). It cancels the fluctuating connection in (16). The leading child derivative of the second is \(-\kappa f_n^\circ\), cancelling the radial fluctuation. Keeping the exact exponentials and their exact differentiated products, the resulting equations have the form

$$
\boxed{
\begin{aligned}
\widehat Y_x
&=\frac{A_n(x)}{\widehat c}\widehat Y
-\kappa\langle C_n\rangle_\beta\widehat Y
+\kappa^2 R_n(x,\widehat c,\widehat Y,\beta),\\
\widehat c_x
&=\kappa \overline f_n(x,\widehat c,\widehat Y)
+\kappa^2 r_n(x,\widehat c,\widehat Y,\beta),\\
\beta_x
&=\frac{b_n}{\kappa\widehat c}
+\kappa g_n(x,\widehat c,\widehat Y,\beta).
\end{aligned}}
\tag{22}
$$

The remainder functions and their first state derivatives have fixed polynomial bounds. The derivatives of \(\overline f_n\) in \(\widehat c,\widehat Y\) are bounded uniformly in \(n\); it is independent of \(\beta\).

These are exact equations with estimated remainder functions. The estimate follows from a finite chain of products. The commutator of the transverse correction with \(A_n/c\) is \(O(\kappa^2/n)\). A derivative of its coefficient through \(c_x\) contributes \(O(P_M(n)\kappa^3)\). A derivative through \(x\) costs at most a fixed polynomial and leaves the factor \(\kappa^2\). For the radial correction, \(D_YL_n\,Y_x\) contributes \(O(\kappa^2/n)\), and the difference between \(\beta_x\) and \(b_n/(\kappa c)\) contributes \(O(P_M(n)\kappa^3)\). The same products after one state derivative retain a factor \(\kappa^2\). Taylor remainder formulas for the exponential and inverse coordinate map give the same bounds for the exact, untruncated equations.

One important outcome is that every child-dependent coefficient left in the first two equations of (22) is multiplied by \(\kappa^2\), whereas their leading coefficients have no child dependence.

## First variation and limiting transfer

First consider arbitrary bounded variations of the input variables. For variations of (22), use

$$
\mathcal E=|\delta\widehat Y|+|\delta\widehat c|
+\kappa|\delta\beta|.
\tag{23}
$$

The coefficient multiplying \(\delta\beta\) in the first two equations is \(O(P_M(n)\kappa^2)\); after the weight in (23), it is \(O(P_M(n)\kappa)\). The large coefficient in the child equation is removed by that same weight. On the fixed interval, Gronwall therefore gives

$$
\mathcal E(x)\le C_M\mathcal E(-M).
\tag{24}
$$

Here \(P_M(n)\kappa\to0\), so the constant can be chosen independently of \(n\). In particular the speed column has \(\delta\beta=O_M(\kappa^{-1})\).

The first two equations in (22) also imply

$$
\|\widehat c(x)-c_-\|_{C^1_{c_-,\iota,\phi}}
\le P_M(n)\kappa.
\tag{25}
$$

For the differentiated equation, the potentially largest remainder is
\(\kappa^2 r_{n,\beta}\partial_c\beta=O(P_M(n)\kappa)\). This is now small. The same observation applies to the transverse equation. Variation of constants, with the uniformly bounded exact frozen propagator on the fixed window, gives

$$
\widehat Y_+
=\mathcal T_n(c_-)\widehat Y_-+
O_{C^1_{c_-,\iota,\phi}}\bigl(P_M(n)\kappa\bigr),
\tag{26}
$$

where \(\mathcal T_n(c)\) solves \(Y_x=A_n(x)Y/c\). The additional mean connection in (22) has size \(O_M(\kappa/n)\) and is included in the error.

Undoing (21) at an endpoint introduces a term at most

$$
\frac{C_M\kappa^2}{n}\,|\partial_c\beta_+|
=O_M(\kappa/n)
\tag{27}
$$

in the speed derivative. All other endpoint terms are smaller or of the same order. Thus (26) holds for the original adapted \(Y\) as well. The frozen convergence of \(A_n,H_\pm\) to the Weber data proves (9).

For an action or input-direction variation, the initial speed variation in the auxiliary chart is \(O_M(\kappa^2/n)\), and the initial child variation is zero. Use instead

$$
|\delta\widehat Y|+\frac{|\delta\widehat c|}{\kappa}
+|\delta\beta|.
\tag{28}
$$

Its variational coefficients remain bounded, with polynomial terms always multiplied by \(\kappa\). Hence

$$
|\delta\widehat Y|\le C_M,\qquad
|\delta\widehat c|\le C_M\kappa,\qquad
|\delta\beta|\le C_M.
\tag{29}
$$

This proves the action and direction bounds in (11)–(12). To obtain the second assertion of (11), compare an action variation with the corresponding infinitesimal scalar multiplication of \(Y\). The frozen transverse equation is linear and independent of amplitude. Its failure to commute with that multiplication comes only from the induced \(O(\kappa)\) speed variation and the remainders of (22). Therefore the output direction and the gain have action derivatives \(O(P_M(n)\kappa)\).

For the original-child column, (21) gives initial auxiliary speed and transverse variations \(O_M(\kappa^2/n)\), while \(\delta\beta(-M)=1\). The equations imply

$$
|\delta\widehat Y|+|\delta\widehat c|
\le P_M(n)\kappa^2,\qquad
|\delta\beta-1|\le P_M(n)\kappa.
\tag{30}
$$

One can obtain (30) by using (28) and then substituting its bounds once more into the first two equations of (22). Their direct child forcing has size \(P_M(n)\kappa^2\), and their leading radial coefficient has no child derivative. Undoing (21) preserves (30). The endpoint metrics are independent of \(\beta\), so (10) follows.

## Child clock and hitting time

Integrating the third equation of (22) gives

$$
\beta_+
=\beta_-+\frac{2Mb_n}{\kappa c_-}+O_M(1),
\tag{31}
$$

where the bounded correction includes the actual radial change. Formula (31) is only an undifferentiated description; (12) follows from the variational estimates, not from differentiating an unspecified bounded error.

The physical time satisfies an exact equation of the same type,

$$
T_x=\frac{\kappa a}{s-ra_t}
=\frac{a_H\kappa^2/S}{\kappa\widehat c}
+\kappa g_{T,n}(x,\widehat c,\widehat Y,\beta),
\tag{32}
$$

with polynomial first-derivative bounds for \(g_{T,n}\). Apply (24), (29), and (30) to its integral to obtain (13).

Every equation was solved at fixed intrinsic \(x\). Thus these estimates already include the actual first-hitting-time derivative. In particular, the order-one action contribution to the child exit phase is the product of an order-\(\kappa\) scaled crossing-time variation and the order-\(\kappa^{-1}\) child frequency; it must not be discarded.

## Physical input conversion

At either endpoint, the exact conversion from the adapted chart to physical speed and action has the form established in the [endpoint-coordinate note](anisotropic-critical-endpoint-coordinate.md):

$$
\frac{s}{S}=c+O_M(S\iota/n),\qquad
\frac J{S^2}=\iota h_n(\beta,\phi)+O_M(S^2\iota^2/n^3),
\tag{33}
$$

$$
h_n=1+O(M^{-1}+n^{-1}),\qquad
(h_n)_\phi=O(M^{-1}+n^{-1}),\qquad
(h_n)_\beta=O(n^{-1}+M\kappa).
\tag{34}
$$

The speed correction has child derivative \(O_M(S)\), including the fast rotation in \(P_n\). The action relation is uniformly invertible for large fixed \(M\). At fixed physical input speed, action, and premetric direction \(\psi=\arg(P_n^{-1}X)\), the corresponding adapted variations obey

$$
\partial_\beta c=O_M(S),\qquad
\partial_\beta\iota=O_M(n^{-1})+P_M(n)\kappa,\qquad
\partial_\beta\phi=0.
\tag{35}
$$

Here \(\psi=\arg(P_n^{-1}X)\) uses the usual counterclockwise convention, whereas \(\phi\) is clockwise. The last equality uses \(\phi=\arg_{\rm cw}[H_-(\cos\psi,\sin\psi)^T]\): the endpoint metric does not depend on the original child phase. Scalar input derivatives of this conversion are bounded. Replacing \(J/S^2\) or \(I/S^2\) by the normalized ratios \(J/s^2\) or \(I/p^2\) is a smooth scalar change on the chosen compact set and preserves the split in (12).

Composing (35) with (9)–(12) recovers the physical-input child column:

$$
\partial_{\beta_{\rm in}}c_+
=O_M(\kappa/n)+P_M(n)\kappa^2,
$$

$$
\partial_{\beta_{\rm in}}(\iota_+,\phi_+)
=O_M(n^{-1})+P_M(n)\kappa,
\qquad
\partial_{\beta_{\rm in}}\beta_+-1
=O_M(n^{-1})+P_M(n)\kappa.
\tag{36}
$$

Thus the stronger suppression in (10) is a property of the adapted action input. It does not contradict the accepted \(n^{-1}\) physical-input estimate.

For a later composition, it is useful to retain the adapted output. Converting the output action to physical \(J_+\) immediately introduces
\((h_n)_\beta\,\partial_c\beta_+=O_M((n\kappa)^{-1})\) in a speed derivative. Formula (33) is exact and can be composed when required, but the small \(C^0\) endpoint correction is not uniformly small in that scalar derivative.

## Regular adapted center

Let \(g_{0,n}(c,\iota)\) be a prescribed smooth gain level in a compact regular range of the metric Weber gain. Suppose a chosen branch satisfies

$$
G_M(c,\phi_{0,M,n}(c,\iota))=g_{0,n}(c,\iota),
\qquad
|\partial_\phi G_M|\ge m_M>0
\tag{37}
$$

on that branch. The scalar target and its first derivatives are bounded. This includes the adapted form of the critical-strip gain level; the strict scalar margins persist under the endpoint conversion (33) after \(M\) is selected sufficiently large.

The actual gain

$$
G_n(c,\iota,\beta,\phi)=\frac{\iota_+}{\iota}
$$

has the comparison (9) and the child derivative (10). The implicit function theorem, applied in the fixed regular branch neighborhood, therefore gives a unique periodic actual center

$$
G_n(c,\iota,\beta,\phi_{0,n}(c,\iota,\beta))
=g_{0,n}(c,\iota),
\tag{38}
$$

with

$$
\boxed{
|\partial_c\phi_{0,n}|+|\partial_\iota\phi_{0,n}|
\le C_M,\qquad
|\partial_\beta\phi_{0,n}|
\le P_M(n)\kappa^2.
}
\tag{39}
$$

The center has a real lift over the contractible scalar base after the branch is chosen. Its child periodicity follows from uniqueness in that neighborhood. There is no need for the original, uncentered angle to remain in one short arc as the scalar variables vary.

Thus centering by \(z=\phi-\phi_{0,n}(c,\iota,\beta)\) preserves the small original-child column. The scalar derivatives are controlled by the full \(C^1\) local comparison, rather than by differentiating only a \(C^0\) gain approximation. The endpoint metric and WKB choice from batch 066 may be used if bounds uniform as \(M\) grows are desired; the present theorem fixes \(M\) first.

## Composition scope

For reference, an input tangent satisfying

$$
|\delta c|\le A_sN,\qquad
|\delta\iota|\le A_IN,\qquad
|\delta\phi|+|\delta\beta|\le CN/S
$$

has child output bounded by

$$
S|\delta\beta_+|
\le C_M\left(\kappa A_s+SA_I+1\right)N.
\tag{40}
$$

The scalar costs are \(\kappa A_s\) and \(SA_I\), respectively. For the bridge bounds \(A_s=1+E/h^2\), \(A_I=1+E/h^3\), \(E=P(n)e^{-\gamma n}\), \(\gamma>3\pi/4\), and \(h=\kappa^{3/4}\), both scalar costs tend to zero. This observation does not require sending a tangent through a second critical window when the one-step return ends at its incoming section.

The result proved here is the complete local block (9)–(13), the physical-input conversion, and the regular adapted center. The full stable return still requires composition with the bridge, bulk, and incoming tail in compatible coordinates. No infinite orbit is asserted in this note.
