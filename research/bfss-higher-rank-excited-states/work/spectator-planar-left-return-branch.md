# Spectator planar left return branch

Date: 2026-10-23. Batch: 079. Status: a new analytic bound locating the finite-escape exception, and a return theorem for an entire incident half-line; new deductions await independent review. The unit [ENTRY](../ENTRY.md) was read fully. Inputs are the accepted [escape-parameter sign](spectator-planar-escape-parameter-sign.md), [next-port classification](spectator-planar-next-port-alternative.md), and [actual second-port enclosure](spectator-planar-next-port-certificate.md). No numerical integration, old trajectory enclosure, coefficient calculation, or earlier certificate is rerun.

Put

$$
\alpha=3\mu^2,\qquad \beta=6\alpha,\qquad
h=\sqrt{\alpha/2},\qquad
C_*=\sqrt{\frac{8(4\alpha-\kappa)}{17}}.
\tag{1}
$$

The accepted parameter interval satisfies \(0<\kappa<4\alpha\). The finite-escape exception obeys the strict bound

$$
\boxed{-C_*<\eta_{\mathrm{esc}}<0.}
\tag{2}
$$

In the full accepted physical parameter box, \(C_*<23/25=0.92\). Hence the actual second-port enclosure has the rigorous ordering

$$
\boxed{
\eta_2\in[-0.929875,-0.929824]
<-\frac{23}{25}<\eta_{\mathrm{esc}}<0.
}
\tag{3}
$$

There is also a uniform geometric conclusion: every incident datum with \(\eta<-C_*\), and therefore every datum with \(\eta<-0.92\), has a finite next \(c=0\) crossing with negative shear position. Before that crossing it crosses the shear axis exactly once. This identifies a whole smooth return branch containing the actual second port.

## Exact barrier

Use the accepted zero-energy invariant-sector equations

$$
\begin{aligned}
\ddot x&=-\kappa x^3+\beta xy^2,
&\ddot y&=\alpha y^3-\beta x^2y,\\
0&=\frac12(\dot x^2-\dot y^2)
+\frac\kappa4x^4-\frac\beta2x^2y^2+\frac\alpha4y^4.
\end{aligned}
\tag{4}
$$

Consider the reversed finite-escape branch, with

$$
x,y>0,\qquad v:=\dot x>0,\qquad w:=-\dot y>0.
\tag{5}
$$

The positivity in (5), its finite \(y=0\) endpoint with \(x>0\), and its local expansion are accepted from the escape-sign theorem. That expansion gives

$$
v^2
=16h^2x^2y^2+C_*^2x^4
+O(x^6/y^2)
\qquad (x/y\longrightarrow0).
\tag{6}
$$

For \(d^2>C_*^2\), define

$$
P_d:=v^2-16h^2x^2y^2-d^2x^4.
\tag{7}
$$

Equation (6) makes \(P_d<0\) sufficiently close to the planar endpoint. We will show that it remains strictly negative through the reversed branch's finite \(y=0\) crossing.

At any proposed zero of \(P_d\), put

$$
K=\frac{\kappa}{h^2}\in(0,8),\qquad
D=\frac{d^2}{h^2},\qquad
D_0=\frac{C_*^2}{h^2}=\frac{8(8-K)}{17}.
\tag{8}
$$

The positive velocities and zero energy give

$$
\begin{aligned}
v&=hx\sqrt{16y^2+Dx^2},\\
w&=h\sqrt{y^4+4x^2y^2+(D+K/2)x^4}.
\end{aligned}
\tag{9}
$$

Differentiating (7) using the actual equations yields

$$
\dot P_d
=2xv\left[-4h^2y^2-(\kappa+2d^2)x^2
+16h^2xy\frac{w}{v}\right].
\tag{10}
$$

All quantities compared below are nonnegative. The exact square difference

$$
\begin{aligned}
\mathcal Q_D(x,y)
&:=(16y^2+Dx^2)
\bigl[4y^2+(K+2D)x^2\bigr]^2\\
&\quad-256y^2
\bigl[y^4+4x^2y^2+(D+K/2)x^4\bigr]\\
&=16(8K+17D-64)x^2y^4\\
&\quad+8(K+2D)(2K+5D-16)x^4y^2\\
&\quad+D(K+2D)^2x^6
\end{aligned}
\tag{11}
$$

is strictly positive for \(x>0,y\ge0,D\ge D_0\). Indeed, its first coefficient is nonnegative, while

$$
2K+5D-16
\ge 2K+5D_0-16
=\frac{6(8-K)}{17}>0,
$$

and its final coefficient is strictly positive. Equations (9)–(11) therefore imply

$$
16y\,
\frac{\sqrt{y^4+4x^2y^2+(D+K/2)x^4}}
{\sqrt{16y^2+Dx^2}}
<4y^2+(K+2D)x^2,
\qquad \dot P_d<0.
\tag{12}
$$

A function initially negative cannot have a first zero with strictly negative derivative. Thus \(P_d<0\) along the entire reversed flight, including its endpoint.

Let \(d^2\downarrow C_*^2\). This proves \(P_{C_*}\le0\) everywhere on the branch. The strict derivative conclusion (12) also holds at \(D=D_0\), so equality at any finite point would give positive values immediately before it, contradicting the nonpositive bound. Consequently

$$
\boxed{
v^2<16h^2x^2y^2+C_*^2x^4
}
\tag{13}
$$

at every finite point of the reversed branch, including its \(y=0\) endpoint. There \(0<v/x^2<C_*\). Reversing time changes the sign of the incident shear momentum, proving (2).

## Accepted physical interval

No narrower parameter box is used. The accepted bounds imply

$$
\mu<\frac{457}{1000},\qquad
\kappa>\frac{363}{500}.
$$

Therefore

$$
\begin{aligned}
C_*^2
&=\frac8{17}(12\mu^2-\kappa)\\
&<\frac8{17}
\left(12\left(\frac{457}{1000}\right)^2-\frac{363}{500}\right)
=\frac{445047}{531250}\\
&<\frac{449650}{531250}
=\left(\frac{23}{25}\right)^2.
\end{aligned}
\tag{14}
$$

This exact rational comparison gives (3), with a separation greater than \(0.009824\) between \(\eta_2\) and \(\eta_{\mathrm{esc}}\). The other exceptional value is already separated: the accepted first-port enclosure and reversibility give

$$
\eta_{\mathrm{org}}=-\eta_u
\in(-0.2708463,-0.2708457).
\tag{15}
$$

## Entire incident half-line

Initialize the incoming section by

$$
y=0,\qquad x=X>0,\qquad
\dot x=\eta X^2,\qquad
\dot y=X^2\sqrt{\eta^2+\kappa/2},
\qquad \eta<-C_*.
\tag{16}
$$

Write \(P=P_{C_*}\). Initially

$$
P=X^4(\eta^2-C_*^2)>0,\qquad
\dot x<0,\qquad \dot y>0.
\tag{17}
$$

These three signs persist until the orbit reaches a configuration axis or a terminal time. To see this, suppose first that \(P\) reaches zero while \(x,y>0,\dot x<0,\dot y>0\). Reverse time at that point. The reversed velocities have the signs (5), so (12) gives \(\dot P<0\) in reversed time and hence \(\dot P>0\) in forward time. This is incompatible with a first zero approached from positive values.

Neither velocity can vanish first. At \(\dot x=0\), one has \(P<0\). At \(\dot y=0\), zero energy gives

$$
P=-h^2y^4-4h^2x^2y^2
-\left(\frac\kappa2+C_*^2\right)x^4<0.
\tag{18}
$$

Thus, before a configuration-axis crossing,

$$
\dot x<0,\qquad \dot y>0,\qquad
L=y\dot x-x\dot y<0.
\tag{19}
$$

If no finite axis crossing occurred, the accepted no-event classification would apply. Its infinite-time origin alternative is impossible because \(y\) is strictly increasing and positive. Its finite planar-escape alternative has the unique incident value \(\eta_{\mathrm{esc}}>-C_*\), whereas (16) has \(\eta<-C_*\). Therefore an axis crossing must occur at a finite time. Since \(y\) is increasing, it is necessarily

$$
x=0,\qquad y>0,\qquad \dot x<0,\qquad \dot y>0.
\tag{20}
$$

After this crossing replace \(x\) by \(X_1=-x\). Its angular quantity is

$$
y\dot X_1-X_1\dot y=-L>0.
$$

The accepted positive-angular-quantity theorem now gives a finite \(y=0\) crossing with \(X_1>0\), and no second zero of \(X_1\) before it. In the original coordinates, the next port therefore satisfies

$$
\boxed{x_{\mathrm{next}}<0,\qquad \dot y_{\mathrm{next}}<0.}
\tag{21}
$$

The cubic zero is transverse by zero energy. The whole interval \((-\infty,-C_*)\) is consequently a smooth next-port branch, with exactly one intervening shear-axis crossing. Its scale-normalized map satisfies the accepted canonical identity \(|A|^3 f'=1\).

In particular, the full interval \([-0.96,-0.925]\) lies on this branch throughout the accepted parameter box and contains the actual second-port enclosure. This provides an analytic domain for a possible two-step trapping calculation. It does not assert that this interval maps into itself, or that the actual subsequent orbit is globally bounded or escaping; those conclusions require the separate return-map closure.
