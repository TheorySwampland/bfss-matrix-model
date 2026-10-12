# Passive radiation rank counterexample

Date: 2026-10-12. Status: an explicit comparison-model construction with a complete derivation. It addresses what can follow from finite matching structure, passivity, channel count, spectral flow, the genuine-kernel derivative identity, and sixteen-charge symmetry alone. It is not a BFSS spectral theorem and has not been independently reviewed.

## Result

There is a nonnegative self-adjoint Friedrichs Hamiltonian with two core coordinates and one continuum channel for which:

* The exact outgoing matrix is $M(E)=A(E)-iT(E)^*T(E)$ and $\operatorname{rank}T(E)=1$ at every $E>0$.
* The full complex matrix is strictly anti-Herglotz in the upper half-plane and satisfies the exact reconstruction norm identity.
* On $[1,4]$, $A'(E)\le-23I/32$, $A(1)>0$, and $A(4)<0$. There are exactly two simple downward Hermitian crossings.
* Nevertheless $\ker M(E)=0$ for every $E>0$, and the Hamiltonian has no point spectrum.

A second model has the same core spectrum, core and channel dimensions, endpoint inertias, monotonicity bound, and number of simple Hermitian crossings, but has a positive embedded eigenvalue. A calibrated version even has exactly the same real Hermitian inertia function as the first model throughout $[1,4]$. All these models admit an exact $\mathrm{Cl}_{16}$ and prescribed-superspin extension, and their genuine matching kernels obey the negative physical-Gram derivative identity.

Consequently these structural data do not determine whether the radiation map is injective on the Hermitian matching kernel. This is the remaining condition in [finite core radiation matrix](finite-core-radiation-matrix.md); the additional identities of [matching kernel energy derivative](matching-kernel-energy-derivative.md) and [radiation Clifford action](radiation-clifford-action.md) do not change this conclusion.

## Positive realization

Let $L$ be multiplication by $t$ on $L^2((0,\infty),dt)$ and set

$$
g(t)=\frac{\sqrt t}{(1+t)^{3/2}},\qquad
w(t)=|g(t)|^2=\frac{t}{(1+t)^3},\qquad
B=(1,0).
\tag{1}
$$

The density is strictly positive at every $t>0$, and

$$
\int_0^\infty w(t)\,dt
=\int_0^\infty\frac{w(t)}t\,dt=\frac12.
\tag{2}
$$

Define $Wx=gBx$ and, for a Hermitian $2\times2$ matrix $C$,

$$
H_C=\begin{pmatrix}C&W^*\\W&L\end{pmatrix}
\quad\text{on}\quad
\mathbb C^2\oplus D(L).
\tag{3}
$$

The off-diagonal operator is bounded and finite rank, so (3) is self-adjoint. Completing its form square gives

$$
q_C[x,f]
=\left\|\sqrt t\,f+\frac{g(t)}{\sqrt t}Bx\right\|^2
+x^*\left(C-\frac12B^*B\right)x.
\tag{4}
$$

The square is in $L^2(dt)$ and is well-defined on the form domain; no assertion that $g(t)/t$ belongs to unweighted $L^2$ is needed. Thus $C-\frac12B^*B>0$ makes $H_C$ nonnegative with zero kernel. Its essential spectrum is $[0,\infty)$ because the coupling is a finite-rank perturbation of $C\oplus L$.

The principal example uses

$$
C_{\rm mix}=\frac12\begin{pmatrix}5&1\\1&5\end{pmatrix},
\qquad \sigma(C_{\rm mix})=\{2,3\}.
\tag{5}
$$

Since $C_{\rm mix}\ge2I$, equation (4) has $C_{\rm mix}-\frac12B^*B\ge\frac32I$. The radiation row sees only the first coordinate directly, but the Hermitian off-diagonal entry couples both simple core eigenvectors to it.

## Exact matching function

For $z\notin[0,\infty)$ put

$$
F(z)=\int_0^\infty\frac{w(t)}{t-z}\,dt,
\qquad
M_C(z)=C-zI-F(z)B^*B.
\tag{6}
$$

This is the exact core Schur matrix of $H_C-z$. Its reconstruction is

$$
\Psi_zx=\bigl(x,-(L-z)^{-1}Wx\bigr).
\tag{7}
$$

For $\operatorname{Im}z>0$,

$$
\boxed{\quad
-\operatorname{Im}\langle x,M_C(z)x\rangle
=(\operatorname{Im}z)\|\Psi_zx\|^2.
\quad}
\tag{8}
$$

In particular $M_C$ is strictly anti-Herglotz, including its linear $-zI$ part. It is not an arbitrary non-Hermitian matrix with a prescribed real-axis sign.

Partial fractions evaluate (6) exactly:

$$
F(z)
=-\frac{z\log(-z)}{(1+z)^3}
-\frac{z}{(1+z)^2}
+\frac1{2(1+z)}.
\tag{9}
$$

Use the branch for which $\log(-E-i0)=\log E-i\pi$ when $E>0$; the apparent singularity at $z=-1$ is removable. The boundary value is

$$
F(E+i0)=s(E)+i\pi w(E),\qquad
s(E)=\frac{1-E}{2(1+E)^2}
-\frac{E\log E}{(1+E)^3}.
\tag{10}
$$

Therefore the exact outgoing matrix and radiation row are

$$
\begin{aligned}
M_C(E)&=A_C(E)-iT(E)^*T(E),\\
A_C(E)&=C-EI-s(E)B^*B,\\
T(E)&=\sqrt\pi\,g(E)B.
\end{aligned}
\tag{11}
$$

The open channel count is $n=1$, the core dimension is $m=2$, and $T(E)$ has rank one at every positive energy.

## Two Hermitian crossings without an eigenvalue

For the mixed core (5), write $d(E)=5/2-E$ and $\gamma(E)=\pi w(E)>0$. Then

$$
M_{\rm mix}(E)
=\begin{pmatrix}d(E)-s(E)-i\gamma(E)&1/2\\1/2&d(E)\end{pmatrix},
$$

and

$$
\det M_{\rm mix}(E)
=\bigl(d(E)-s(E)-i\gamma(E)\bigr)d(E)-\frac14.
\tag{12}
$$

A real positive zero would force $d(E)=0$ by the imaginary part. At that energy the determinant is $-1/4$. Hence

$$
\ker M_{\rm mix}(E)=0\qquad(E>0).
\tag{13}
$$

This also follows directly from the self-adjoint eigenvalue equation. If $(x,f)$ were an eigenvector at $E>0$, its continuum component would be

$$
f(t)=-\frac{g(t)Bx}{t-E}.
\tag{14}
$$

Continuity and positivity of $g(E)$ make this locally square-integrable only if $Bx=0$. Then $f=0$ almost everywhere and $(C_{\rm mix}-E)x=0$. But $\ker B=\mathbb Ce_2$ contains no eigenvector of $C_{\rm mix}$, because $C_{\rm mix}e_2=\frac12e_1+\frac52e_2$. Thus there is no positive point spectrum. Equation (4) already excludes nonpositive eigenvalues.

The real matrix nevertheless has two strict crossings. Differentiation of (10) gives

$$
s'(E)=
\frac{(E^2-4E-5)/2+(2E-1)\log E}{(1+E)^4}
\ge-\frac9{32}\qquad(1\le E\le4).
\tag{15}
$$

Indeed the polynomial numerator term is at least $-9/2$, the logarithmic term is nonnegative, and the denominator is at least $16$. Therefore

$$
A_C'(E)=-I-s'(E)B^*B\le-\frac{23}{32}I
\quad(1\le E\le4).
\tag{16}
$$

Since $s(1)=0$, $A_{\rm mix}(1)=C_{\rm mix}-I\ge I$. Also

$$
0<-s(4)=\frac3{50}+\frac{4\log4}{125}<\frac18,
$$

so $A_{\rm mix}(4)<-7I/8$. The constant nonzero off-diagonal entry makes its two eigenvalues distinct at every energy. Each decreasing eigenvalue therefore crosses zero exactly once in $[1,4]$, and each crossing is simple with negative derivative.

For a more precise location, $s(E)<0$ when $E>1$. At $E=2$, the matrix is positive definite because $d=1/2$ and $\det A=-s(2)/2>0$. At $E=5/2$, its determinant is $-1/4$, and at $E=3$ its determinant is $s(3)/2<0$. Denote the two roots by

$$
r_-\in(2,5/2),\qquad r_+\in(3,4).
\tag{17}
$$

Thus the real determinant crosses twice and the Hermitian spectral flow is two downward crossings, while the outgoing determinant never vanishes on the positive real axis.

The continuum in this example is genuine. The core part of the resolvent is $M_{\rm mix}(z)^{-1}$, and its absolutely continuous density on $E>0$ is

$$
\frac1\pi\operatorname{Im}M_{\rm mix}(E)^{-1}
=w(E)M_{\rm mix}(E)^{-*}B^*BM_{\rm mix}(E)^{-1}.
\tag{18}
$$

In particular the scalar core vector $e_2$ has strictly positive density

$$
\frac{w(E)}{4|\det M_{\rm mix}(E)|^2}>0
\qquad(E>0).
\tag{19}
$$

The invertibility in (13) and the smooth boundary functions make (18) an ordinary locally smooth density, without a real pole. A single continuum can therefore couple to both simple core eigenvectors over the entire positive half-line.

## Dark comparison

Keep $L,g,B$ unchanged, but set

$$
C_{\rm dark}=\begin{pmatrix}2&0\\0&3\end{pmatrix}.
\tag{20}
$$

This has the same bare core spectrum as (5), and (4), (8), (11), and (16) hold unchanged. Its real and outgoing matrices are

$$
A_{\rm dark}(E)=\operatorname{diag}(2-E-s(E),3-E),
$$

$$
M_{\rm dark}(E)=\operatorname{diag}(2-E-s(E)-i\gamma(E),3-E).
\tag{21}
$$

There are again two simple downward Hermitian crossings. The first lies in $(2,3)$: $2-E-s(E)$ is positive at $E=2$, negative at $E=3$, and strictly decreasing by (16). The second is at $E=3$, where

$$
H_{C_{\rm dark}}(e_2,0)=3(e_2,0),\qquad
M_{\rm dark}(3)e_2=T(3)e_2=0.
\tag{22}
$$

It is an embedded eigenvalue because $3$ is in the essential spectrum. The first crossing radiates and the second is dark. The two models have identical $(m,n)=(2,1)$, radiation rank, core spectrum, endpoint inertias, and total Hermitian crossing count; only their joint-kernel conclusion differs.

Even the full real inertia function on the interval does not decide the question. Using the two roots in (17), define another diagonal core by

$$
\widetilde C_{\rm dark}
=\operatorname{diag}\bigl(r_-+s(r_-),r_+\bigr).
\tag{23}
$$

Its first real matching eigenvalue vanishes precisely at $r_-$ and its second precisely at $r_+$. Equation (16) makes both crossings strict and unique. Thus its positive, zero, and negative inertia counts agree with those of $A_{\rm mix}(E)$ at every $E\in[1,4]$. Positivity of the realization still holds: (15), $s(1)=0$, and $r_-<5/2$ give $s(r_-)>-27/64$, hence $r_-+s(r_-)>3/2$. The second diagonal coordinate supplies an embedded eigenvalue at $r_+$, whereas (13) excludes every positive eigenvalue for the mixed model.

## Genuine-kernel derivative

In any of the constant-row models above, a genuine joint-kernel vector satisfies $Bx=0$ and $Cx=E_0x$. Its exact reconstruction is $\psi_x=(x,0)$, and

$$
M_C(z)x=-(z-E_0)x.
$$

Consequently the full kernel obeys

$$
\boxed{\quad
\langle x,M_C'(E_0)y\rangle
=-\langle\psi_x,\psi_y\rangle,
\qquad x,y\in\ker M_C(E_0).
\quad}
\tag{24}
$$

This is the exact physical Gram identity, not an assumed sign for an approximate matrix. The dark model has a nonzero kernel satisfying it; the mixed model has no kernel and hence no crossing on which it can impose an existence condition.

The identity is not an artifact of an undressed dark state. In a general finite-rank Friedrichs model with continuum coupling matrix $V(t)$, write

$$
M(z)=C-zI-\int\frac{V(t)^*V(t)}{t-z}\,dt.
$$

For genuine eigenkernel vectors, suppose $f_x(t)=-V(t)x/(t-E_0)$ and $f_y(t)=-V(t)y/(t-E_0)$ are square-integrable. The resolvent identity gives

$$
\frac{\langle x,M(z)y\rangle}{z-E_0}
=-\langle x,y\rangle
-\int\langle f_x(t),f_y(t)\rangle\frac{t-E_0}{t-z}\,dt.
\tag{25}
$$

Under non-tangential upper-half-plane approach, the scalar multiplier is uniformly bounded and tends to one almost everywhere. Dominated convergence gives minus the full Gram of $(x,f_x)$ and $(y,f_y)$, including the eliminated continuum norm. Thus the model class has the same genuine-kernel derivative mechanism as the physical matching construction.

## Clifford and superspin extension

Let $F\cong\mathbb C^{256}$ carry Hermitian generators $c_\alpha$ with $\{c_\alpha,c_\beta\}=2\delta_{\alpha\beta}$. Fix any Spin(9) type $V_\lambda$ and a conjugation sign $\chi$. On

$$
\mathscr H=F\otimes V_\lambda\otimes
\bigl(\mathbb C^2\oplus L^2(0,\infty)\bigr),
$$

define

$$
\mathsf H=I_F\otimes I_{V_\lambda}\otimes H_C,
\qquad
Q_\alpha=c_\alpha\otimes I_{V_\lambda}\otimes H_C^{1/2}.
\tag{26}
$$

These are self-adjoint on the common form domain, with $Q_\alpha^2=\mathsf H$ and $\{Q_\alpha,Q_\beta\}=2\delta_{\alpha\beta}\mathsf H$ on $D(\mathsf H)$. Give $F$ the usual Spin(9) Clifford implementation $V_F$, put $U(g)=V_F(g)\otimes V_\lambda(g)\otimes I$, and let color conjugation act by $\chi I$. The exact normalized charges are $c_\alpha\otimes I$, and the exact superspin is $V_\lambda$ on its displayed factor.

The matching and radiation matrices tensor with $I_F\otimes I_{V_\lambda}$. If $d=256\dim V_\lambda$, the core dimension is $2d$ and the radiation rank is $d$. The mixed model still has no eigenvalue. Each dark eigenvalue has a full multiplicity-$d$ charge/superspin multiplet, with derivative $-I_d$ in its reconstruction metric. The charges in (26) are generally nonlocal; this construction isolates the consequences of the exact algebra and positivity rather than asserting the BFSS differential form.

## Rank criterion

At a fixed energy the relevant dimension inequality is

$$
\dim\bigl(\ker A(E)\cap\ker T(E)\bigr)
\ge\dim\ker A(E)-\operatorname{rank}T(E).
\tag{27}
$$

The core dimension $m$ cannot replace $\dim\ker A(E)$ in (27). At each mixed-model crossing the Hermitian kernel is one-dimensional and the single radiation row is nonzero on it; the same row can detect different one-dimensional crossing directions at different energies. Two successive simple crossings are not a two-dimensional simultaneous kernel.

If a genuine symmetry constraint forced $\dim\ker A(E)>\operatorname{rank}T(E)$ at one energy, rank-nullity would force a joint kernel. The present structural inputs do not force that degeneracy. The negative derivative on an already existing joint kernel controls its local crossing and normalization; it does not produce the joint kernel. Exact Clifford symmetry multiplies the source, radiation, and possible kernel dimensions together and likewise does not change the reduced rank question.
