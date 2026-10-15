# Recurrent torus annular mass

Date: 2026-10-16. Batch: 051. Status: a multiannular mass estimate for arbitrary normalized minimal-domain candidates; pending independent review. The unit [ENTRY](../ENTRY.md) was reread fully. The [recurrent torus quantum gap](recurrent-torus-quantum-gap.md), including its actual equivariant phase-space tube and exact five-pair logarithmic commutator, is the accepted input. Its geometric construction and the analytic Floquet calculation are not repeated or rerun.

## Result

Let $\Lambda$ be the compact zero-charge recurrent set at fixed nonzero amplitude, including its compact symmetry orbit. Use the exact full operator

$$
P_{h,R}=R^{-4}U_R(K-\lambda)U_R^{-1},
\qquad h=R^{-3}.
\tag{1}
$$

There are constants $C,\kappa>0$, independent of $0<\delta<1/4$, with the following property. If $\|u_h\|=1$ and

$$
\|P_{h,R}u_h\|=o(h^{4/3}),
\tag{2}
$$

then its positive phase-space mass satisfies

$$
\boxed{\qquad
\limsup_{h\to0}
\mu_h\{\operatorname{dist}(\,·\,,\Lambda)
\le h^{1/2-\delta}\}
\le C\delta^\kappa.
\qquad}
\tag{3}
$$

The distance can be any fixed smooth tube metric equivalent to ambient phase-space distance. The measure $\mu_h$ is the full-fiber Husimi measure defined below. In particular,

$$
\boxed{\qquad
\mu_h\{\operatorname{dist}(\,·\,,\Lambda)\le r_h\}
\longrightarrow0
\quad\text{if}\quad
r_h\le h^{1/2-o(1)}.
\qquad}
\tag{4}
$$

This includes $r_h=\sqrt h\,\log(1/h)^A$ for every fixed $A$, and the usual $O(\sqrt h)$ quantum width. Equivalently, any bounded smooth phase-space cutoff supported in such a core has norm tending to zero on the candidate, using a slightly larger core in (3).

No collar-tail hypothesis is imposed on $u_h$. The proof uses the quadratic localized commutator to charge collar *mass*, then iterates through nested annuli. It retains all 45 coordinates, the entire Clifford fiber, the inherited fixed covariance, and the actual minimal domain.

The outer radius used in the argument remains $\varepsilon h^{1/4}$. Thus (3) is a new arbitrary-candidate nonconcentration statement, not a widening of that outer quantum normal-form radius. It does not exclude every measure supported on $\Lambda$, because concentration at a slower transverse rate remains possible within this argument.

## Radius-adapted bounded logarithm

Write $(X,\Xi)$ for the five physical hyperbolic pairs in the accepted tube, with $\Xi=hD_X$ and common positive Floquet rate $\gamma$. All other pairs and longitudinal actions remain present. Choose a large fixed $K_0$ and, for a tube radius $r$, set

$$
s_r=K_0r,
\qquad L_r=\log(s_r^2/h),
$$

$$
A_{h,r}=\frac1{L_r}\left[
\log\frac{|X|^2+h}{|X|^2+s_r^2}
-\log\frac{|\Xi|^2+h}{|\Xi|^2+s_r^2}
\right].
\tag{5}
$$

For $s_r>\sqrt h$, one has $\|A_{h,r}\|\le1$. The observable is scalar on the complete coefficient fiber and invariant under the common $O(5)$ frame action. It therefore glues and preserves covariance exactly as in the accepted construction.

The exact dilation commutator is

$$
\begin{aligned}
\frac{i}{h}\left[
\frac\gamma2(X\cdot\Xi+\Xi\cdot X),A_{h,r}\right]
=\frac{2\gamma}{L_r}\left[
\frac{|X|^2}{|X|^2+h}
+\frac{|\Xi|^2}{|\Xi|^2+h}\right.\\
\left.-\frac{|X|^2}{|X|^2+s_r^2}
-\frac{|\Xi|^2}{|\Xi|^2+s_r^2}
\right].
\end{aligned}
\tag{6}
$$

The first two fractions have a uniform positive uncertainty lower bound. On a profile of radius $Cr$, the final two have expectation at most $C'/K_0^2$. Fix $K_0$ sufficiently large to absorb them. The accepted heat-kernel commutator argument now has coefficient

$$
\frac{C(h^{-1/2}-s_r^{-1})}{L_r}
\le\frac{C}{\sqrt h\,L_r}.
$$

Consequently its cubic scalar remainder costs at most
$C\sqrt h\,r^2/L_r$, the full matrix variation costs at most
$Ch^{3/2}/L_r$, and the fixed finite-order transfer costs $Ch^2$.
For

$$
h^{1/2-\delta}\le r\le\varepsilon h^{1/4},
\qquad 0<\delta<1/4,
\tag{7}
$$

the same absorption as in the accepted proof gives a coercive term
$ch/L_r$. The constants can be chosen independently of $\delta$; the threshold for $h$ and the number of terms needed in separated-support calculus may depend on $\delta$.

The change from the previous fixed upper regularizer is essential:

$$
L_r=2\log(r/\sqrt h)+2\log K_0,
\tag{8}
$$

which records the number of annuli between the quantum width and the current radius.

## Quadratic collar cost

Let $\chi_r$ be a real invariant scalar Weyl cutoff in the original phase variables, equal to one for distance at most $r$ and supported at distance less than $2r$. Let $\Gamma_r$ be another such cutoff, equal to one on an enlarged full derivative support and supported in

$$
r/B<\operatorname{dist}(\,·\,,\Lambda)<Br,
\tag{9}
$$

for one sufficiently large fixed $B>1$. Fixed outer coordinate cutoffs give proper support. The transfer to the tube is used to apply (6), while the original polynomial operator supplies the cutoff commutator.

Localize the bounded observable symmetrically:

$$
C_{h,r}=\chi_r A_{h,r}\chi_r,
\qquad \|C_{h,r}\|\le C.
$$

The exact quadratic identity is

$$
i[P_{h,R},C_{h,r}]
=\chi_r i[P_{h,R},A_{h,r}]\chi_r
+i[P_{h,R},\chi_r]A_{h,r}\chi_r
+\chi_r A_{h,r}i[P_{h,R},\chi_r].
\tag{10}
$$

The principal cutoff commutator is $h$ times a uniformly bounded operator on the collar. The entire scalar and matrix polynomial remainder has norm at most

$$
C\left(h^2/r+h^3/r^3+h^2\right).
\tag{11}
$$

The logarithm is microlocally local on the smaller scale $\sqrt h$. Enlarging the collar by a fixed factor therefore allows both factors in each boundary pairing in (10) to be localized to $\Gamma_r u$, with separated-support errors. For the fixed-power interval (7), these errors can be made $O(h^N)$ to any prescribed order, uniformly in $r$. Thus the boundary pairing costs

$$
Ch\|\Gamma_r u\|^2
+C\left(h^2/r+h^3/r^3+h^2\right)\|u\|^2
+O_\delta(h^N)\|u\|^2.
\tag{12}
$$

This is a squared-norm collar cost. Using only the residual norm estimate on $\chi_ru$ would instead lose a second power of $L_r$ after squaring.

For $\|u\|=1$, the residual pairing on the left of (10) is at most $C\|P_{h,R}u\|$. Combining this with the positive term in (6) gives

$$
\boxed{\quad
\|\chi_ru\|^2
\le C L_r\|\Gamma_ru\|^2
+C L_r\left[
\frac{\|P_{h,R}u\|}{h}
+\frac h r+\frac{h^2}{r^3}+h\right]
+O_\delta(h^N).
\quad}
\tag{13}
$$

The full Clifford term is included in (11). No derivative or momentum norm of the candidate appears in (13). Boundedness of the localized observable and the cutoff commutators extends the identity from compact inherited tests to the actual minimal graph closure.

## Positive mass bookkeeping

Use the ordinary Gaussian coherent states in the original 45-dimensional rescaled configuration space, and sum their squared coefficients over the full finite fiber. The resulting Husimi measure is positive and satisfies

$$
\mu_h(\mathbb R^{90})=\|u_h\|^2=1.
\tag{14}
$$

The compact symmetry action is orthogonal in these variables, so this trace measure retains the inherited invariance. Positivity is used only for mass bookkeeping; it is not a scalarization of the operator.

For a bounded smooth symbol $a$ varying at scale $r\gg\sqrt h$, anti-Wick quantization is Weyl quantization of its Gaussian smoothing. Taylor expansion of that smoothing and bounded-symbol calculus at effective parameter $h/r^2$ give

$$
\left|\langle u,\operatorname{Op}_h^w(a)u\rangle
-\int a\,d\mu_h\right|\le C\frac h{r^2}\|u\|^2.
\tag{15}
$$

The same bound compares $\|\operatorname{Op}_h^w(a)u\|^2$ with $\int|a|^2d\mu_h$. The estimate is uniform for the fixed rescaled cutoff profiles used here. It follows either by applying the Weyl composition formula first, or by expanding the same Gaussian smoothing of $|a|^2$.

Set

$$
M(r)=\mu_h\{\operatorname{dist}(\,·\,,\Lambda)\le r\}.
$$

Equations (9), (13), and (15) imply, after increasing the fixed factor $B$ if necessary,

$$
M(r)\le C L_r\bigl[M(Br)-M(r/B)\bigr]
+C L_r\left[
\frac{\|P_{h,R}u\|}{h}+\frac h{r^2}
+\frac h r+\frac{h^2}{r^3}+h\right]
+O_\delta(h^N).
\tag{16}
$$

This formulation gives genuinely monotone masses and avoids treating noncommuting Weyl cutoffs as spectral projections.

## Annular recurrence

Fix $\delta\in(0,1/4)$ and choose radii

$$
r_j=B^j h^{1/2-\delta},
\qquad 0\le j\le J,
$$

with $J$ the largest integer for which $r_J\le\varepsilon_1h^{1/4}$. Here $\varepsilon_1$ is fixed small enough that the enlarged collars needed for $j<J$ stay inside the accepted outer tube. Put

$$
M_j=M(r_j),
\qquad \ell_j=1+\log(K_0^2r_j^2/h).
$$

The increments $\ell_{j+1}-\ell_j=s=2\log B$ are constant. Moreover

$$
\ell_0=2\delta\log(1/h)+O(1),
\qquad
\ell_J=\frac12\log(1/h)+O(1).
\tag{17}
$$

All error terms in (16), uniformly over these annuli, are bounded by a constant times

$$
\epsilon_h=\frac{\|P_{h,R}u_h\|}{h}+h^{2\delta},
\tag{18}
$$

for sufficiently small $h$ depending on $\delta$. For example,
$h/r_j^2\le h^{2\delta}$, and the other displayed powers are smaller. The separated-support remainder can be put below the same bound.

Hence for $1\le j<J$,

$$
M_{j+1}-M_{j-1}\ge\frac{cM_j}{\ell_j}-C\epsilon_h.
\tag{19}
$$

The elementary recurrence supplies the gain. Decrease $c$ if necessary so that $c<2s$, and choose a fixed $A$ sufficiently large. Then

$$
N_j=M_j+A\epsilon_h\ell_j
$$

is nondecreasing and satisfies

$$
N_{j+1}-N_{j-1}\ge\frac{cN_j}{\ell_j},
\qquad
N_{j+1}\ge\left(1+\frac c{\ell_j}\right)N_{j-1}.
\tag{20}
$$

Iterating on either parity and comparing the logarithm of the product with the harmonic sum gives constants $C,\kappa>0$ depending only on $c,s$ such that

$$
\boxed{\quad
M_0\le C\left(\frac{\ell_0}{\ell_J}\right)^\kappa
\left[M_J+C\epsilon_h\ell_J\right].
\quad}
\tag{21}
$$

One may, for example, decrease the exponent to any sufficiently small fixed value below $c/(2s)$. The constants are independent of $h$ and $\delta$. This is the multiannular estimate: an inner mass must generate increasing mass through the successive collars.

Under (2),

$$
\epsilon_h\ell_J
=o(h^{1/3}\log(1/h))
+O_\delta(h^{2\delta}\log(1/h))\longrightarrow0.
$$

Since $M_J\le1$, equations (17) and (21) prove (3).

## Quantum-core consequence and limit

If $r_h\le h^{1/2-o(1)}$, then for every fixed $\delta>0$ one eventually has $r_h\le h^{1/2-\delta}$. Monotonicity and (3) give

$$
\limsup_{h\to0}M(r_h)\le C\delta^\kappa.
$$

Letting $\delta\downarrow0$ proves (4). This order of limits is deliberate. The proof uses ordinary fixed-power microlocal calculus for each fixed $\delta$; it does not assume uniform all-order calculus at a width only a polylogarithmic factor above $\sqrt h$. Accordingly, no explicit decay rate in $\log(1/h)$ is asserted for (4).

In original quartic coordinates, the quantum core has configuration deviations at most $R^{-1/2+o(1)}$ and momentum deviations at most $R^{1/2+o(1)}$ from the scaled recurrent set, in adapted canonical coordinates. Its mass therefore vanishes for arbitrary normalized original candidates with residual $o(1)$ at any chosen scale $R\to\infty$.

This result removes the collar-tail assumption for that inner mass. It leaves concentration at fixed intermediate powers, slower concentration toward the recurrent set, and distribution over many configuration scales unresolved. The outer $h^{1/4}$ cutoff has not been enlarged. Improvements of the nonlinear normal form or of the anisotropic logarithmic observable can be inserted into the same recurrence if they supply a larger outer range; they are separate tasks from the mass argument proved here.
