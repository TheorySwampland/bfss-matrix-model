# Finite coordinate source heat obstruction

Dependence of a curvature source on only a few coordinates does not, by itself, give a logarithmic defect bound relative to a colder unshifted heat trace. This remains false when every source value gives a nonnegative operator, the potential is a completed quartic square, and the family is a sum of first-order charge squares. A source can move a large multiplicity of internal states into the low-energy window.

The construction below is an abstract comparison obstruction, not a BFSS or fixed-Gram counterexample. Its purpose is to identify an extra structural requirement in a possible source-rank theorem: one must control how the cold core's conditional multiplicity changes with the affected coordinates. The [entry](../ENTRY.md) was read in full, and the Markdown style skill was applied. The calculation is direct and has not undergone independent review.

## Positive family

Fix \(\beta>0\), a proposed temperature factor \(c>0\), and a parameter \(\kappa\ge1\). On the interval

\[
I_\kappa=(-4\sqrt\kappa,4\sqrt\kappa)
\]

use Dirichlet boundary conditions and retain the two-component internal space of the first-order operator

\[
Q_t=
\begin{pmatrix}
0&-\partial_z+z^2-t\\
\partial_z+z^2-t&0
\end{pmatrix}.
\tag{1}
\]

Its squared form is

\[
Q_t^2=-\partial_z^2+(z^2-t)^2
+\begin{pmatrix}-2z&0\\0&2z\end{pmatrix}.
\tag{2}
\]

The form domain is \(H_0^1(I_\kappa;\mathbb C^2)\). Equivalently, use the closed nonnegative form \(\|Q_t\psi\|^2\); no boundary condition for a self-adjoint first-order realization is needed.

Introduce two branch potentials,

\[
V_A(z)=\kappa z^2,
\qquad
V_B(z)=\kappa(z-\sqrt\kappa)^2.
\tag{3}
\]

For an integer \(D\ge1\), set

\[
H_t=(Q_t^2+V_A)
\oplus (Q_t^2+V_B)^{\oplus D}.
\tag{4}
\]

Both internal components of every branch are retained. Each branch is a sum of the first-order square in (2) and the square of a multiplication operator. Therefore

\[
\boxed{H_t\succeq0\quad\hbox{for every real }t.}
\tag{5}
\]

The difference from the unshifted operator is the scalar multiplication operator

\[
\boxed{H_t-H_0=-2tz^2+t^2.}
\tag{6}
\]

Only one coordinate is affected. In particular, this family has more structure than positivity at the two endpoints alone.

## Unshifted heat

On the interval, either sign of the linear term in (2) is bounded below by \(-8\sqrt\kappa\). The first branch thus satisfies

\[
Q_0^2+V_A\succeq T-8\sqrt\kappa,
\qquad T=-\partial_z^2.
\tag{7}
\]

For the second branch, put \(x=z/\sqrt\kappa\). The elementary inequality

\[
x^4+(x-1)^2\ge\frac1{16}
\tag{8}
\]

holds for every real \(x\): if \(|x-1|\ge1/2\), the second term is at least \(1/4\); otherwise \(x>1/2\), so the first is at least \(1/16\). Consequently

\[
Q_0^2+V_B\succeq T+\frac{\kappa^2}{16}-8\sqrt\kappa.
\tag{9}
\]

The ordinary Dirichlet heat trace \(Z_t(s)=\operatorname{Tr}e^{-sH_t}\) obeys, by min–max and the interval heat-kernel bound,

\[
Z_0(c\beta)
\le2e^{8c\beta\sqrt\kappa}
\operatorname{Tr}e^{-c\beta T}
\left[1+D e^{-c\beta\kappa^2/16}\right],
\qquad
\operatorname{Tr}e^{-sT}\le\frac{8\sqrt\kappa}{\sqrt{4\pi s}}.
\tag{10}
\]

## Shifted low-energy multiplicity

At \(t=\kappa\), choose a fixed normalized even test function \(\psi\in C_c^\infty((-1,1))\), and put

\[
\psi_\kappa(z)=\kappa^{1/8}
\psi\bigl(\kappa^{1/4}(z-\sqrt\kappa)\bigr).
\tag{11}
\]

For sufficiently large \(\kappa\), its support lies in \(I_\kappa\). Use the first internal component, whose linear term is \(-2z\). With \(u=\kappa^{1/4}(z-\sqrt\kappa)\), parity removes the odd terms and gives exactly

\[
\begin{aligned}
\langle\psi_\kappa,(Q_\kappa^2+V_B)\psi_\kappa\rangle
={}&\sqrt\kappa\left[
\int|\psi'(u)|^2du
+5\int u^2|\psi(u)|^2du-2\right]\\
&+\kappa^{-1}\int u^4|\psi(u)|^2du
\le C\sqrt\kappa.
\end{aligned}
\tag{12}
\]

Min–max in each of the \(D\) identical branches therefore yields

\[
Z_\kappa(\beta)\ge D e^{-C\beta\sqrt\kappa}.
\tag{13}
\]

Now take

\[
D=\left\lfloor e^{c\beta\kappa^2/64}\right\rfloor.
\tag{14}
\]

Equations (10) and (13) imply

\[
\boxed{
\begin{aligned}
\log Z_0(c\beta)&\le O_{c,\beta}(\sqrt\kappa+\log\kappa),\\
\log Z_\kappa(\beta)&\ge
\frac{c\beta}{64}\kappa^2-O_{c,\beta}(\sqrt\kappa+1).
\end{aligned}}
\tag{15}
\]

The coordinate radius is \(O(\sqrt\kappa)\), and the shift parameter is \(\kappa\). Thus a loss of order
\(p\log(\mathrm e+R+|t|)\), with \(p=1\), is only \(O(\log\kappa)\), whereas the relative pressure in (15) is of order \(\kappa^2\). The same argument permits any fixed enlargement of the comparison interval: its free heat bound remains polynomial in \(\kappa\), and (8) holds on the entire real line.

## Consequence for the BFSS route

For a fixed Gram curvature supported in a defining-color space \(W\), the actual BFSS source difference depends only on the \(O(n\dim W)\) incident coordinates. That exact support statement is useful, but an abstract heat comparison based only on it, global positivity, and charge-square structure would also apply to (4), and hence cannot be valid.

A successful BFSS argument must additionally control the large complementary core conditioned on the incident coordinates, or prove a joint buffer–core comparison that prevents the multiplicity transfer exhibited here. The construction supplies no counterexample to such a BFSS-specific result, and it does not settle the proposed fixed-Gram source-rank bound.
