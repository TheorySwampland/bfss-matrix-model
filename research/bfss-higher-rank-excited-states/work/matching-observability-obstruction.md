# Matching observability and calibrated count

Date: 2026-10-12. Status: exact finite algebra applied to the [actual finite core radiation matrix](finite-core-radiation-matrix.md), plus a conditional energy-interval count using the [physical kernel derivative](matching-kernel-energy-derivative.md). No BFSS matrix entry is evaluated here. The new deduction awaits independent review. The real $C^1$ matching family needed for the interval count remains an additional premise, even between admitted thresholds.

## Dimension statement

Fix an energy and write the exact finite matrices as

$$
M=A-iT^*T,\qquad A=A^*,\qquad
A:\mathbb C^n\to\mathbb C^n,\quad T:\mathbb C^n\to\mathbb C^m.
\tag{1}
$$

All open-channel multiplicities are included in $m$. Threshold and closed channels contribute to $A$ but not to the outgoing flux. If $d=\dim\ker A$, then the exact statement is

$$
\boxed{\quad
\dim\ker M=d-\operatorname{rank}(T|_{\ker A})
\ge\max\{0,d-\operatorname{rank}T\}.
\quad}
\tag{2}
$$

Thus $d>\operatorname{rank}T$ at a specified energy would force an actual eigenfunction. The total coordinate dimension $n$ cannot replace $d$. In particular, enlarging the boundary cutoff retains additional high boundary modes that can be eliminated invertibly; it increases $n$ without changing the physical kernel or the open-channel count. An inference based only on $n-m$ would depend on this arbitrary choice.

Ordinary representation multiplicities must be counted on both sides. If an irreducible ordinary representation is factored out, the corresponding multiplicity matrices replace both $A$ and $T$. Its large dimension does not by itself create an excess of core kernel vectors over radiation channels. The available supersymmetry action is on the genuine joint kernel, and supplies no independent lower bound on $\dim\ker A$.

## Radiation-free coordinate reduction

Let

$$
N=\ker T,\qquad R=N^\perp=\operatorname{ran}T^*,\qquad r=\operatorname{rank}T.
\tag{3}
$$

In orthonormal coordinates on $N\oplus R$, write

$$
A=\begin{pmatrix}B&C^*\\ C&D\end{pmatrix},
\qquad B=B^*,\quad C:N\to R.
\tag{4}
$$

Zero radiation places a candidate in $N$, but the complete matching equation still has two rows:

$$
\boxed{\quad
\ker M=\{(v,0):Bv=0,\ Cv=0\}.
\quad}
\tag{5}
$$

The off-diagonal equation $Cv=0$ cannot be discarded. Equivalently, the smaller positive matrix

$$
\boxed{\quad
\mathcal O_N=B^2+C^*C=P_NA^2|_N
\quad}
\tag{6}
$$

has precisely the physical kernel. It has dimension $n-r$, and its least eigenvalue is

$$
\lambda_{\min}(\mathcal O_N)
=\min_{v\in N,\ \|v\|=1}\|Av\|^2.
\tag{7}
$$

If $N=0$, absence at that energy follows immediately. Otherwise a positive lower bound in (7) is a finite quantitative exclusion certificate. A second rank reduction gives

$$
\dim\ker M
=\dim\ker B-\operatorname{rank}(C|_{\ker B}).
\tag{8}
$$

Thus only the mixing map out of the small compressed nullspace needs to be evaluated after $B$ has been determined.

There is also a version that does not require resolving an exact zero eigenvalue of $B$. Let $N_\varepsilon=\mathbf1_{[-\varepsilon,\varepsilon]}(B)N$, suppose

$$
\|Cv_0\|\ge c\|v_0\|\quad(v_0\in N_\varepsilon),
\qquad \|C\|\le K,
\tag{9}
$$

with $c>0$. Decomposing $v=v_0+v_1$ by this spectral projection gives $\|v_1\|\le\|Bv\|/\varepsilon$ and

$$
\|v\|\le c^{-1}\|Cv\|
+\varepsilon^{-1}(1+K/c)\|Bv\|.
$$

Consequently

$$
\boxed{\quad
\mathcal O_N\ge
\left[c^{-2}+\varepsilon^{-2}(1+K/c)^2\right]^{-1}I_N.
\quad}
\tag{10}
$$

If $N_\varepsilon=0$, the simpler bound $\mathcal O_N\ge\varepsilon^2I_N$ applies. Equations (9)--(10) turn a certified spectral slice and a mixing singular value into an actual exclusion bound.

For approximate full matrices, a coordinate-independent error check can instead use the stacked matrix $\mathcal D_\rho=(A,\rho T)^{\mathsf T}$ with a fixed positive normalization $\rho$. If $\|A-\widetilde A\|\le\epsilon_A$ and $\|T-\widetilde T\|\le\epsilon_T$, then

$$
\sigma_{\min}\!\begin{pmatrix}\widetilde A\\\rho\widetilde T\end{pmatrix}
>\sqrt{\epsilon_A^2+\rho^2\epsilon_T^2}
\tag{11}
$$

excludes the exact joint kernel. Neither a nonzero coupling entry nor an unbounded numerical condition number is such a certificate.

## Finite obstruction example

Take $T=(0,1)$ and

$$
A(t)=\begin{pmatrix}t&c\\c&1\end{pmatrix},\qquad c\in\mathbb R\setminus\{0\}.
\tag{12}
$$

Then $N=\mathbb Ce_1$, $B=t$ crosses zero, and $C=c$ prevents matching. Indeed,

$$
\det M(t)=t(1-i)-c^2
\tag{13}
$$

never vanishes for real $t$. Even a compressed Hermitian crossing inside the radiation-free coordinate space does not suffice.

A stronger obstruction to uncalibrated spectral flow is

$$
A(E)=\operatorname{diag}(a_1-E,a_2-E),\quad
T=(1,1),\quad a_1\ne a_2.
\tag{14}
$$

Here $n>\operatorname{rank}T$ and $A'(E)=-I$. Both eigenvalues of $A$ cross downward, yet each one-dimensional $\ker A(a_j)$ radiates, so $M(E)$ has no real kernel. Thus even global strict decrease of $A$, which is stronger than the available BFSS result, would not make its spectral flow alone an embedded-eigenvalue count.

## Matching unitary

Where $M(E)$ is invertible, define the finite unitary

$$
S_M(E)=I_m+2iT(E)M(E)^{-1}T(E)^*.
\tag{15}
$$

The resolvent identity and determinant lemma give

$$
S_M^*S_M=I_m,\qquad
\boxed{\det S_M=\frac{\det M^*}{\det M}.}
\tag{16}
$$

This definition uses the actual matrices and requires no separate scattering-normalization theorem. Interpreting it as a factor of a physical scattering matrix requires fixing the exterior reference and subtracting its background phase; an arbitrary absolute scattering determinant cannot be substituted without that step.

For example,

$$
M(E)=\operatorname{diag}(E_d-E,E_b-E-i\gamma),\quad
T=(0,\sqrt\gamma),\quad\gamma>0
\tag{17}
$$

has a true kernel at $E_d$, with the correct derivative $-1$, but

$$
S_M(E)=\frac{E_b-E+i\gamma}{E_b-E-i\gamma}
\tag{18}
$$

does not depend on $E_d$. Conversely the single radiating block $E_b-E-i\gamma$ has no real zero and gives one winding of (18) along the compactified real energy line. Its inverse has a resonance pole at $E_b-i\gamma$. These are algebraic counterexamples to counting embedded states from the scattering winding alone; they are not claimed to be BFSS realizations.

More generally, under the $C^1$ hypotheses below, the negative physical Gram derivative makes the singularity of (15) removable at a genuine joint zero. The singular inverse acts on $\ker M(E_0)$ to leading order, while $T(E_0)$ annihilates that space. The real determinant factor associated with the eigenstate cancels in (16).

## Calibrated interval count

There is nevertheless an exact combined count. Assume on a compact interval $[a,b]$ between admitted thresholds that the finite dimension and radiation space are fixed, $A,T$ are $C^1$, $A(a)$ and $A(b)$ are invertible, and every singular energy $E_j$ has

$$
P_jM'(E_j)P_j=-G_j<0
\quad\text{on }K_j=\ker M(E_j).
\tag{19}
$$

For the actual matching family, (19) is the physical reconstruction Gram identity whenever the stipulated real regularity is justified. It makes the zeros isolated; compactness then makes their number finite. The matching unitary extends continuously across them. Choose any continuous phase lift

$$
\det S_M(E)=e^{i\Phi(E)}\quad(a\le E\le b).
\tag{20}
$$

Only the difference $\Phi(b)-\Phi(a)$ is used, but it must come from the full path, not just the endpoint determinants. At the endpoints define the Hermitian radiation-space matrix and its principal phase by

$$
\mathcal K(E)=T(E)A(E)^{-1}T(E)^*,\qquad
\beta(E)=\operatorname{tr}\arctan\mathcal K(E),\quad E=a,b.
\tag{21}
$$

Then

$$
w_M=\frac{\Phi(b)-\Phi(a)-2[\beta(b)-\beta(a)]}{2\pi}\in\mathbb Z,
\tag{22}
$$

and the exact count is

$$
\boxed{\quad
\sum_{a<E_j<b}\dim\ker(H_3-E_j)
=n_-(A(b))-n_-(A(a))-w_M.
\quad}
\tag{23}
$$

The count is on the fixed reducing sum. With upward crossings positive, the right side is $-\operatorname{sf}(A)-w_M$. No sign of $A'$ away from the genuine kernel is required.

For completeness, every eigenvalue of a dissipative matrix $M=A-iT^*T$ lies in the closed lower half-plane. On its nonsingular set define

$$
\Theta(E)=\operatorname{Im}\operatorname{tr}\operatorname{Log}_{\downarrow}M(E),
\tag{24}
$$

where the logarithm has its cut on the positive imaginary axis and assigns arguments in $[-\pi,0]$ to nonzero lower-half-plane spectral points. This is well-defined for nonnormal matrices by finite-dimensional holomorphic functional calculus. It is continuous away from zeros. The kernel is a reducing nullspace because $\ker M=\ker M^*$, and its small eigenvalues at $E_j$ are $(E-E_j)\operatorname{spec}(-G_j)+o(|E-E_j|)$. Hence

$$
\Theta(E_j+)-\Theta(E_j-)=-\pi\dim K_j.
\tag{25}
$$

Equation (16) says $e^{i\Phi}=e^{-2i\Theta}$ off these zeros. Summing its phase change and (25) gives

$$
\sum_j\dim K_j
=-\frac{\Phi(b)-\Phi(a)+2[\Theta(b)-\Theta(a)]}{2\pi}.
\tag{26}
$$

When $A$ is invertible, factoring its determinant and continuously scaling $T^*T$ from zero yields

$$
\Theta=-\pi n_-(A)-\operatorname{tr}\arctan(TA^{-1}T^*),
\qquad
S_M=(I+i\mathcal K)(I-i\mathcal K)^{-1}.
\tag{27}
$$

Substitution proves (22)--(23). This count avoids a meromorphic continuation or a contour that would mix real eigenvalues with resonances. It still requires the actual endpoint inertia and the actual continuous phase path. None of those values has been supplied for BFSS. At an admitted threshold, the non-tangential derivative alone does not justify this real-axis argument.

## First physical matrix element

The reduced mixing block $C=P_RAP_N$ is a concrete target after the radiation map is known. For $n\in N$ and $r\in R$,

$$
\langle r,Cn\rangle=\langle r,An\rangle=\langle r,Mn\rangle.
\tag{28}
$$

In particular, testing a small spectral slice of $B$ requires the matrix of these actual mixing entries, rather than a bare-channel coupling. A preliminary task is to compute a complete radiation column for a specified finite core coordinate. Fix a boundary basis coordinate $x_i$, lift it by the exact high-boundary map, and denote its full trace by $b_i$. Choose a smooth compact exterior collar extension $e_i^{\rm ext}$ and put

$$
s_i^{\rm ext}=(H_3-E)e_i^{\rm ext}
=\left[-\frac12\Delta+V_4+V_F-E\right]e_i^{\rm ext}.
\tag{29}
$$

For an admitted open channel $a$, let $\Xi_a^-$ be the actual incoming adjoint test constructed in [distorted exterior matching](distorted-exterior-matching.md#physical-outgoing-inverse), and use its outgoing free normalization $h_a^+(R)$. The exact column entry is the compact source integral

$$
\boxed{\quad
T_{ai}(E)
=-\frac{\sqrt{2k_a}}{h_a^+(R)}
\int_{\Omega_{\rm ext}}
\Xi_a^-(X)^\dagger s_i^{\rm ext}(X)\,dX.
\quad}
\tag{30}
$$

The integral includes the fermion inner product and the stated physical gauge/ordinary projections. It is over a compact collar, although $\Xi_a^-$ is a generalized solution. The test, trace, and source retain the complementary reconstruction and exact high-boundary response. The factor and sign follow from the Poisson formula $P^+b=e_b-\mathscr R^+(H_3-E)e_b$ and the amplitude normalization $\sqrt{k_a/2}$.

The corresponding actual core Green integral is also explicit. For interior collar extensions $e_i^{\rm int}$ orthogonal to a frozen interior pole space, set $s_i^{\rm int}=(H_3-E)e_i^{\rm int}$. Then

$$
\boxed{\begin{aligned}
\langle b_i,\Lambda_{\rm int}^{\rm reg}(E)b_j\rangle
={}&q_{{\rm int},E}(e_i^{\rm int},e_j^{\rm int})\\
&-\langle s_i^{\rm int},R_{{\rm int},D}^{\perp}(E)s_j^{\rm int}\rangle.
\end{aligned}}
\tag{31}
$$

The second term is a Dirichlet Green double integral on the bounded physical core. Away from an interior pole it has the exact spectral expansion

$$
\sum_\nu
\frac{\langle s_i^{\rm int},\phi_\nu\rangle
\langle\phi_\nu,s_j^{\rm int}\rangle}{\epsilon_\nu-E}.
\tag{32}
$$

At a pole its eigenspace is omitted from this inverse and retained through the established augmentation. The exterior conormal has the same formula with $R_{{\rm int},D}^{\perp}$ replaced by the actual outgoing exterior inverse and the exterior collar form. Finally apply the exact high-boundary Schur correction; dropping it would change the finite matrix.

Equivalently, choose a smooth compact global coordinate extension $\eta_r$ for a finite row $r$, and let $\Psi_n$ be the actual reconstruction satisfying the high matching equations with coordinate $n$. Then (28) is the compact-source overlap

$$
\langle r,Cn\rangle
=\langle(H_3-E)\eta_r,\Psi_n\rangle,
\qquad n\in\ker T.
\tag{33}
$$

Equations (30)--(33) identify the first physical quantities to calculate: a complete distorted radiation column, followed by the mixing of its null combinations into the radiation-visible coordinate range. They are exact finite-source or bounded-core formulas suitable for a controlled evaluation. They are not already evaluated small matrices: the admitted internal eigenfunctions, the distorted exterior test, the high-boundary inverse, and the physical core Green operator remain required input. A single nonzero integral would establish a coupling, while an exclusion theorem needs a rank or singular-value bound such as (9)--(11), or the fully calibrated interval data in (23).
