# Anisotropic slow-end classification

Date: 2026-10-20. Status: an all-orders conditional obstruction to bounded-child spatial escape, and exact finite-height outward asymptotes at arbitrarily large separation and fixed energy. The unit [ENTRY](../ENTRY.md) and [input description](../input/README.md) were read in full. The AI forum is closed and there is no partner unit.

The [bounded-child estimate](bounded-child-slow-escape.md) left open an escaping end with $e=O(t^{1/4})$. An exact sequence of quadratic multipliers strengthens this to

$$
e(t)=o(t^\alpha)\qquad\text{for every }\alpha>0.
\tag{1}
$$

This is a necessary condition, not a boundedness theorem. In particular, it does not eliminate logarithmic growth. A separate construction below shows that high separation alone does not prohibit transverse parametric contraction: nontrivial outward legs can approach periodic binary configurations at arbitrarily large finite heights, at the same fixed energy.

## Conditional theorem

Use the exact constrained four-coordinate system of [the anisotropic corridor](anisotropic-corridor-channel.md):

$$
\begin{aligned}
u''&=-(3e^2+v^2+d^2+u^2)u,&
e''&=-6eu^2,\\
v''&=-2u^2v-4d^2v,&
d''&=-2u^2d-4v^2d,
\end{aligned}
\tag{2}
$$

with finite conserved energy

$$
H=2u'^2+v'^2+d'^2+e'^2
+u^4+2u^2(v^2+d^2+3e^2)+4v^2d^2.
\tag{3}
$$

Suppose $u\not\equiv0$, $v,d$ are bounded on a terminal half-line, and $e(t)\to+\infty$. Write

$$
s=e',\qquad b=v^2+d^2,\qquad
\lambda=\sqrt3e,\qquad q=\lambda^2+b,
\qquad A=u'^2+qu^2+\frac12u^4.
\tag{4}
$$

For every integer $n\ge1$, there are constants $C_n$ and $t_n$ such that

$$
\boxed{
0<s(t)\le C_n e(t)^{-(2n+1)},\qquad
A(t)\le C_n s(t)e(t)^{-(2n+1)}
}\qquad(t\ge t_n).
\tag{5}
$$

Consequently,

$$
e(t)=O\!\left(t^{1/(2n+2)}\right),\quad
u(t)=O(e(t)^{-2n-2}),\quad
u'(t)=O(e(t)^{-2n-1})
\tag{6}
$$

for every fixed $n$. Choosing $n$ sufficiently large proves (1). The constants and starting times depend on $n$; no convergence of the correcting series is asserted.

The proof uses the already established terminal facts

$$
s>0,\quad s\to0,\quad A\to0,\quad
Q:=A+\frac12s^2\to0,\qquad
\int_t^\infty e u^2\,d\tau=\frac{s(t)}6,
\tag{7}
$$

and (5) at $n=1$, all proved in the [bounded-child note](bounded-child-slow-escape.md#vanishing-terminal-fast-energy-and-speed). The new ingredient is a finite-order induction that improves $n-1$ to $n$ without imposing time-integrability of a negative power of $e$.

## Exact multiplier

For any smooth scalar function $a(t)$ along the actual trajectory, put

$$
W=uu',\qquad
F_a=aA-a'W+\frac12a''u^2,\qquad
L_a=F_a+\frac12s^2.
\tag{8}
$$

The exact identities

$$
A'=q'u^2,\qquad
W'=A-2qu^2-\frac32u^4,\qquad
ss'=-2\lambda\lambda'u^2
\tag{9}
$$

give

$$
\boxed{
L_a'
=\left(2qa'+q'a+\frac12a'''-2\lambda\lambda'\right)u^2
+\frac32a'u^4.
}
\tag{10}
$$

Here $q$ excludes $u^2$; the last term accounts for the actual cubic force in (2). Thus (10) is an identity for the nonlinear system, not its transverse linearization.

The useful multiplier will satisfy $a=1+O(e^{-2})$ and $a',a''=O(e^{-2})$. Since $|W|\le A/(2\sqrt q)$ and $u^2\le A/q$, it then follows that

$$
L_a=Q+O(e^{-2}A),\qquad
\frac12Q\le L_a\le\frac32Q
\tag{11}
$$

eventually. In particular $L_a\to0$ along the proposed end.

## Finite differential-polynomial construction

Let $D$ differentiate $b,b',b'',\ldots$ while treating a new variable $z$ as constant. Define formal differential polynomials $f_j[b]$, with $f_0=1$, by requiring

$$
\mathfrak a^2
+z\left(b\mathfrak a^2+\frac12\mathfrak a D^2\mathfrak a
-\frac14(D\mathfrak a)^2\right)=1,\qquad
\mathfrak a=\sum_{j\ge0}f_jz^j.
\tag{12}
$$

At degree $z^j$, the only occurrence of the new $f_j$ is $2f_j$. Therefore (12) defines each coefficient algebraically from earlier coefficients and their derivatives. No antiderivative or solvability condition is needed. The first terms are

$$
f_1=-\frac b2,\qquad
f_2=\frac{3b^2+b''}{8},\qquad
f_3=-\frac{10b^3+10bb''+5b'^2+b''''}{32}.
\tag{13}
$$

The polynomial $f_j$ uses derivatives of $b$ only through order $2j-2$. For fixed $n$, use the actual finite function

$$
a_n(t)=\sum_{j=0}^n f_j[b(t)]\lambda(t)^{-2j}.
\tag{14}
$$

First hold $\lambda$ constant under $D$. With $z=\lambda^{-2}$, the defect of (12) for the truncated sum is $O(z^{n+1})$. Differentiation gives exactly

$$
D\!\left[
a_n^2+z\left(ba_n^2+\frac12a_nD^2a_n
-\frac14(Da_n)^2\right)-1
\right]
=za_n\left(2qa_{n,D}+b'a_n+\frac12D^3a_n\right).
\tag{15}
$$

Here $a_{n,D}=Da_n$. Whenever the required derivatives of $b$ are bounded, (15) and $a_n=1+O(\lambda^{-2})$ imply

$$
2qDa_n+b'a_n+\frac12D^3a_n=O(\lambda^{-2n}).
\tag{16}
$$

This is a finite polynomial estimate. Neither the infinite formal series nor an infinite-time adiabatic approximation has been used.

## Derivative bootstrap

Fix $n\ge2$ and suppose (5) is known at order $n-1$. It gives

$$
s=O(e^{-2n+1}),\qquad
A=O(e^{-4n+2}),\qquad
u=O(e^{-2n}),\qquad
u'=O(e^{-2n+1}).
\tag{17}
$$

Successive differentiation of the polynomial equations (2) then gives the finite collection of bounds

$$
\begin{aligned}
u^{(j)}&=O(e^{j-2n})
&& (0\le j\le2n+1),\\
e^{(j)}&=O(e^{j-4n-1})
&& (2\le j\le2n+1),\\
b^{(j)}&=O(1)
&& (0\le j\le2n+1).
\end{aligned}
\tag{18}
$$

The finite induction underlying (18) is triangular. In differentiating $u''=-qu-u^3$, the undifferentiated $q=O(e^2)$ produces the displayed factor $e^2$, while $q^{(r)}=O(1)$ for the required $r\ge1$. These latter bounds follow from bounded child derivatives and

$$
(e^2)'=O(e^{-2n+2}),\qquad
(e^2)^{(r)}=O(e^{r-4n})\quad(2\le r\le2n+1).
\tag{19}
$$

For the child equations, a derivative of order $j$ uses derivatives of $u^2$ only through order $j-2$, and

$$
(u^2)^{(r)}=O(e^{r-4n})
\quad(0\le r\le2n+1).
\tag{20}
$$

These are bounded over the required range. For $e^{(j)}$, differentiate $e''=-6eu^2$ exactly $j-2$ times; its largest allowed power is $e^{j-4n-1}$. Starting with the positions and velocities, these observations establish the displayed bounds jointly by derivative order. They do not assume bounded derivatives of $u$ of arbitrary order at a fixed induction stage.

Equation (18) supplies all $b$ derivatives through $2n+1$ needed in (16). It also supplies the actual derivatives of (14) through order three.

## Radial drift and sign

Since $\lambda$ varies, ordinary differentiation of $a_n$ is $D+\lambda'\partial_\lambda$. The extra third-derivative terms are exactly

$$
\begin{aligned}
a_n'''-D^3a_n={}&
3\lambda'D^2\partial_\lambda a_n
+3\lambda''D\partial_\lambda a_n
+3(\lambda')^2D\partial_\lambda^2a_n\\
&+\lambda'''\partial_\lambda a_n
+3\lambda'\lambda''\partial_\lambda^2a_n
+(\lambda')^3\partial_\lambda^3a_n.
\end{aligned}
\tag{21}
$$

Using (13)--(14), the remaining first-derivative drift in (10) is

$$
\begin{aligned}
2qa_n'+q'a_n+\frac12a_n'''-2\lambda\lambda'
={}&O(\lambda^{-2n})
+\lambda'\left[2q\partial_\lambda a_n
+2\lambda(a_n-1)\right]\\
&+\frac12(a_n'''-D^3a_n),\\
2q\partial_\lambda a_n+2\lambda(a_n-1)
={}&\frac b\lambda+O(\lambda^{-3}).
\end{aligned}
\tag{22}
$$

The leading radial term $\lambda'b/\lambda$ is nonnegative because $s>0$ and $b\ge0$. Every fixed mixed derivative $D^r\partial_\lambda^k a_n$ with $k\ge1$ appearing in (21) is $O(\lambda^{-2-k})$. Consequently the unsigned drift remainder is bounded by a constant times

$$
\frac{|s|+|s'|+|s''|}{e^3}
+\frac{s^2+|ss'|}{e^4}
+\frac{|s|^3}{e^5}.
\tag{23}
$$

From (17)--(18),

$$
s'=O(e^{-4n+1}),\qquad
s''=O(e^{-4n+2}).
\tag{24}
$$

Thus (23) is $O(e^{-2n})$, in fact of smaller order. Also $a_n'=O(e^{-2})$, so

$$
|a_n'|u^2=O(e^{-4n-2})=O(e^{-2n}).
\tag{25}
$$

Substituting (22)--(25) into the exact identity (10), retaining the nonnegative leading drift, proves

$$
\boxed{L_{a_n}'\ge-C_ne^{-2n}u^2.}
\tag{26}
$$

This is the step that permits arbitrarily long residence at large radius. It estimates the error against the actual concavity loss $-s'=6eu^2$, rather than requiring $\int e^{-2n}\,dt<\infty$.

## Terminal integration

The bounds just proved also give (11) for $a_n$. Integrate (26) from $t$ to infinity, using $L_{a_n}(\infty)=0$:

$$
\begin{aligned}
Q(t)&\le C_n\int_t^\infty e(\tau)^{-2n}u(\tau)^2\,d\tau\\
&=\frac{C_n}{6}\int_t^\infty
\frac{-s'(\tau)}{e(\tau)^{2n+1}}\,d\tau
\le\frac{C_ns(t)}{6e(t)^{2n+1}}.
\end{aligned}
\tag{27}
$$

The last inequality uses $e'>0$ and $s(\infty)=0$. Since $Q=A+s^2/2$ and $s>0$, (27) proves (5) at order $n$. The existing $n=1$ result starts the induction. Finally,

$$
(e^{2n+2})'=(2n+2)e^{2n+1}s\le C_n
\tag{28}
$$

proves (6). This completes the conditional theorem.

For example, the first new order is the explicit multiplier

$$
a_2=1-\frac{b}{2\lambda^2}
+\frac{3b^2+b''}{8\lambda^4},
\tag{29}
$$

which gives $s=O(e^{-5})$ and $e=O(t^{1/6})$. No claim about constants uniform in $n$ is needed for the exclusion of every positive power law.

## High finite-height terminal orbit

There is nevertheless no separation scale above which transverse contraction can be dismissed solely from bounded child amplitude and fixed energy. Retain the invariant subfamily $v=d=w$ and its periodic binary configuration

$$
u=0,\qquad e=e_0,\qquad
w=q_a(t)=a\operatorname{cn}(2at\mid1/2),\qquad H=4a^4.
\tag{30}
$$

With $\tau=2at$, the actual $u$ variational equation is

$$
u_{\tau\tau}
+\left(\Lambda-\frac12\operatorname{sn}^2(\tau\mid1/2)\right)u=0,
\qquad
\Lambda=\frac12+\frac{3e_0^2}{4a^2}.
\tag{31}
$$

This is Lamé's equation with modulus squared $1/2$ and irrational order

$$
\nu(\nu+1)=1,\qquad \nu=\frac{\sqrt5-1}{2}.
\tag{32}
$$

Every gap of (31) is open. Here is the precise source-based reason. In [Volkmer, *Eigenvalue Problems for Lamé's Differential Equation*, arXiv:1808.04877v2, §2, equations (2.7)--(2.8), Theorem 2.2](https://arxiv.org/html/1808.04877v2#S2), a Floquet eigenfunction corresponds to a two-sided recurrence solution recessive at both ends. The recessive solution at $+\infty$ is unique up to scale. For periodic or antiperiodic multiplier, the Floquet parameter is an integer; irrational $\nu$ makes every off-diagonal recurrence coefficient nonzero. The recessive sequence therefore extends uniquely across all indices. Each periodic or antiperiodic eigenspace is one-dimensional. A closed Hill gap would have two independent eigenfunctions with the same such multiplier, so no gap closes.

Let $\kappa=K(1/2)$ in elliptic-parameter notation and label the gaps by $m\ge1$. Their endpoints $\Lambda_m^-,\Lambda_m^+$ satisfy

$$
\left(\frac{m\pi}{2\kappa}\right)^2
\le\Lambda_m^\pm
\le\left(\frac{m\pi}{2\kappa}\right)^2+\frac12.
\tag{33}
$$

Indeed the potential in (31) lies between $0$ and $1/2$. Min--max comparison on $[0,\kappa]$ gives (33): for even $m$, use the matching Neumann--Neumann and Dirichlet--Dirichlet eigenvalues; for odd $m$, use the two mixed endpoint conditions. These are the paired periodic or antiperiodic endpoints by reflection symmetry.

Choose any $\Lambda_m$ inside its open gap and set

$$
e_m=\frac{2a}{\sqrt3}\sqrt{\Lambda_m-\frac12}.
\tag{34}
$$

For all sufficiently large $m$ this is real, and (33) gives

$$
\frac{e_m}{a}
=\frac{m\pi}{\sqrt3\,\kappa}+O(m^{-1})\longrightarrow\infty.
\tag{35}
$$

An open gap supplies a stable real Floquet mode with some exponent $\gamma_m>0$. Apply the exact nonlinear terminal contraction of the [bounded-child note](bounded-child-slow-escape.md#nonlinear-terminal-construction) with this mode. Its proof uses only positive $\gamma_m$, not a uniform lower bound. Choosing its small nonzero amplitude separately for each $m$ produces actual solutions with

$$
u\not\equiv0,\qquad e'(t)>0,\qquad e(t)\uparrow e_m<\infty,
\qquad (v,d)-(q_a,q_a)\to0,\qquad H=4a^4.
\tag{36}
$$

The amplitude can be chosen so that $|v|,|d|\le2a$ on the terminal half-line, uniformly in $m$. The exact terminal formula

$$
e_m-e(t)=6\int_t^\infty(\tau-t)e(\tau)u(\tau)^2\,d\tau
\tag{37}
$$

makes the outward motion and finite endpoint explicit. These trajectories start near their respective high periodic configurations. The construction does not connect them to one common compact region or concatenate them into an escaping trajectory.

## Remaining obstruction

The conditional theorem rules out every bounded-child escape with an eventual lower bound $e(t)\ge c t^\alpha$ for any $\alpha>0$. It does not prove that an end with subpower growth exists or is impossible. A divergent formal correcting series cannot be treated as an exact positive conserved action; no such convergence estimate was established here. The arbitrarily high hyperbolic periodic configurations give a concrete reason to retain this distinction.

The next genuinely new step would have to control an infinite succession of large-radius parametric interactions, or prove a positive terminal action by a mechanism that survives them. An estimate at any fixed algebraic order alone cannot do this. The alternatives of repeated returns through a bounded region and unbounded child coordinates also remain outside the conditional theorem.

All results concern the exact classical invariant family (2). They neither produce nor exclude an eigenvector of the full gauge-singlet BFSS Hamiltonian. In particular, a classical finite-height asymptote is not a quantum excited bound state, and a classical slow-escape obstruction does not establish the higher-rank positive point-spectrum assertion.
