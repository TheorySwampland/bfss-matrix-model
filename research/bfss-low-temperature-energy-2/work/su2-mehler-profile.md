# SU(2) Mehler profile

The affine displacement penalty has an exact formula for a two-active-component SU(2) tuple. It can vanish while normalized commutator energy diverges; the complete frozen vacuum floor then decays at an explicitly computable rate. After discarding a fixed Hilbert–Schmidt neighborhood of the commuting cone, however, a lower bound proportional to the square root of commutator energy holds for every nine-component SU(2) tuple.

The extension to all nine components uses a variational proof that the Mehler weight is operator monotone. It does not restrict the allowed fluctuations or discard any original fermions. The [entry](../ENTRY.md) was read in full, and the Markdown style skill was applied. The penalty and actual local heat comparison are those of [displaced affine Mehler penalty](displaced-affine-mehler-penalty.md); the ordinary frozen normalization is that of [low-rank curvature frequency](low-rank-curvature-frequency.md). These deductions have not undergone independent review.

## Convention

Use

\[
t_a=\frac{\sigma_a}{\sqrt2},\qquad
\operatorname{Tr}(t_at_b)=\delta_{ab},\qquad
[t_a,t_b]_R=\sqrt2\,\epsilon_{abc}t_c,
\qquad [X,Y]_R=-i[X,Y].
\tag{1}
\]

Thus, for a traceless Hermitian two-by-two matrix \(Y=y\cdot t\),

\[
\|Y\|_{\rm HS}=|y|,\qquad
\|Y\|_{\rm op}=|y|/\sqrt2.
\tag{2}
\]

For the full nine-tuple space, set

\[
\begin{aligned}
(\mathcal L_BY)_{IJ}
&=[B_I,Y_J]_R+[Y_I,B_J]_R,\qquad I<J,\\
H_B&=\mathcal L_B^*\mathcal L_B,\\
f_\tau(t)&=\sqrt t\tanh(\tau\sqrt t/2),\\
\mathcal P_{\tau,L}(B)
&=\inf_{\max_I\|Y_I\|_{\rm op}\le L}
\langle B/2+Y,f_\tau(H_B)(B/2+Y)\rangle.
\end{aligned}
\tag{3}
\]

The normalized commutator quantity used here is

\[
v(B)=\frac1n\sum_{I<J}\|[B_I,B_J]_R\|_{\rm HS}^2,
\qquad n=2.
\tag{4}
\]

Accordingly the BFSS potential, with the original kinetic parameter \(N\), is \(V_N(B)=N v(B)\) in this SU(2) core. The factor \(N\) need not equal the core rank two.

## Exact two-component penalty

Take

\[
B_1=x t_1,\qquad B_2=y t_2,\qquad B_I=0\ (I\ge3),
\qquad x\ge y\ge0,
\qquad s=\sqrt{x^2+y^2}.
\tag{5}
\]

Then \(v(B)=x^2y^2\). Write the color coefficients of \(Y_1,Y_2\) as
\((a,b,c)\) and \((d,e,f)\). The only output from these two spatial components is

\[
(\mathcal L_BY)_{12}
=\sqrt2\,(-yc,-xf,ya+xe)\cdot t.
\tag{6}
\]

On the two coordinates \((a,e)\), the positive normal direction is
\((y,x)/s\), with frequency \(\sqrt2s\). The projection of \(B/2\) onto that direction is \(xy/s\). The other pair modes and all seven remaining spatial components are orthogonal positive or zero blocks, and \(B/2\) has no component in them.

The operator-norm constraints allow \(|a|,|e|\le\sqrt2L\). Every value in those intervals is attainable with the other color components set to zero. The least possible absolute normal coordinate is therefore
\([xy-\sqrt2L(x+y)]_+/s\). This proves the exact formula

\[
\boxed{
\mathcal P_{\tau,L}(B)
=\frac{\sqrt2}{s}\tanh\left(\frac{\tau s}{\sqrt2}\right)
\bigl[xy-\sqrt2L(x+y)\bigr]_+^2.}
\tag{7}
\]

At \(s=0\), the value is defined as zero. Equation (7) minimizes over all twenty-seven real fluctuation coordinates, not just a two-dimensional trial subspace: the omitted coordinates cannot cancel the displayed normal component, and choosing them zero attains the minimum.

For \(x\ge y\), one useful consequence is

\[
\boxed{
\mathcal P_{\tau,L}(B)
\ge x\tanh(\tau x/\sqrt2)
\bigl(y-2\sqrt2L\bigr)_+^2.}
\tag{8}
\]

Here \(s\le\sqrt2x\), \(s\ge x\), and
\(xy-\sqrt2L(x+y)\ge x(y-2\sqrt2L)\).
In particular, if \(y\ge4\sqrt2L\),

\[
\boxed{
\mathcal P_{\tau,L}(B)
\ge\sqrt2L\tanh(4\tau L)\sqrt{v(B)}.}
\tag{9}
\]

The lower cutoff on \(y\) is essential.

## Vacuum floor and noncoercive family

For (5) with \(x,y>0\), the full frozen bosonic frequencies are eight copies each of

\[
\sqrt2x,\qquad\sqrt2y,\qquad\sqrt2s,
\]

together with three zero-frequency bosonic coordinates. The full forty-eight-dimensional fermionic one-particle matrix has eigenvalues \(+\sqrt2s\), \(-\sqrt2s\), and zero, each with multiplicity sixteen. Consequently the complete ordinary vacuum floor is

\[
\boxed{
E_{\rm vac}(B)
=4\sqrt2(x+y-s)
=\frac{8\sqrt2xy}{x+y+s}.}
\tag{10}
\]

This includes every original fermionic state in computing the ground floor. It is independent of the kinetic parameter \(N\), because the factors \(N\) in the oscillator stiffness and inverse kinetic mass cancel. Formula (10) extends continuously to \(xy=0\).

Now choose

\[
x=t,\qquad y=t^{-1/2},\qquad t\longrightarrow\infty.
\tag{11}
\]

Then

\[
\begin{aligned}
v(B)&=t\longrightarrow\infty,\\
E_{\rm vac}(B)
&=4\sqrt2\,t^{-1/2}
-2\sqrt2\,t^{-2}+O(t^{-5})
\longrightarrow0.
\end{aligned}
\tag{12}
\]

For every fixed \(L>0\), the penalty is exactly zero once
\(t^{-1/2}/\sqrt2\le L\). Indeed, take \(Y_2=-B_2\) and all other \(Y_I=0\); then \(\mathcal L_B(B/2+Y)=0\). Thus neither the displacement penalty nor its sum with the frozen vacuum floor admits a divergent lower bound depending only on \(v\) over all tuples. The leading vacuum decay is \(t^{-1/2}\), not \(t^{-2}\).

The mechanism is proximity to the commuting cone: deleting the second matrix changes the tuple by Hilbert–Schmidt norm \(t^{-1/2}\), even though its commutator with the growing first matrix is large.

## Spatial rotation width

Color conjugation preserves the operator-norm constraint in (3). Spatial rotations require a width adjustment. If \(O\in SO(9)\), then

\[
\max_J\left\|\sum_I O_{JI}Y_I\right\|_{\rm op}
\le3\max_I\|Y_I\|_{\rm op}.
\tag{13}
\]

This follows from the row \(\ell^1\) bound \(\sum_I|O_{JI}|\le3\). The quadratic form in (3) is spatially covariant, but the product operator-norm domain is not invariant. Therefore

\[
\mathcal P_{\tau,L}(B)
\ge\mathcal P_{\tau,3L}(OB).
\tag{14}
\]

If only a rotation in two initially active spatial coordinates is needed, the factor three can be replaced by \(\sqrt2\). In particular, (7) is an exact formula at the displayed canonical tuple; after singular-value reduction of an arbitrary tuple, it gives a lower bound with the adjusted width, rather than an unchanged-width equality.

## Operator monotonicity

For positive semidefinite matrices \(H\), the function \(f_\tau\) in (3) is operator monotone. A direct variational proof avoids an assumption about scalar monotonicity implying operator monotonicity.

Let \(a=\tau/2\). For every vector \(u\),

\[
\boxed{
\langle u,f_\tau(H)u\rangle
=\inf_{\substack{z\in H^1([0,a])\\z(a)=u}}
\int_0^a\bigl(|z'(t)|^2+\langle z(t),Hz(t)\rangle\bigr)\,dt.}
\tag{15}
\]

The left endpoint is free. Diagonalizing \(H\), the minimizer in each positive eigendirection is proportional to \(\cosh(t\sqrt H)\), with Neumann condition at zero; the zero-eigenvalue minimizer is constant. Evaluating the energy gives \(\sqrt H\tanh(a\sqrt H)\), proving (15). If \(H\succeq H_0\), every admissible energy on the right is at least its \(H_0\) counterpart. Hence

\[
\boxed{H\succeq H_0\quad\Longrightarrow\quad
f_\tau(H)\succeq f_\tau(H_0).}
\tag{16}
\]

## All-component SU(2) bound

Represent a general SU(2) nine-tuple by its real \(9\times3\) color-coefficient matrix. Spatial and color rotations put it in the form

\[
B_1=x t_1,\qquad B_2=y t_2,\qquad B_3=z t_3,
\qquad B_I=0\ (I\ge4),
\qquad x\ge y\ge z\ge0.
\tag{17}
\]

Unused spatial directions allow the rotations to be chosen in \(SO(9)\), while the color rotation lies in the adjoint \(SO(3)\) action of \(SU(2)\). The invariant quantities are

\[
\begin{aligned}
v(B)&=x^2y^2+x^2z^2+y^2z^2,\\
|B|^2&=x^2+y^2+z^2,\\
\operatorname{dist}_{\rm HS}(B,\mathcal C)^2&=y^2+z^2,
\end{aligned}
\tag{18}
\]

where \(\mathcal C\) is the commuting cone. For the last identity, commuting SU(2) tuples have all color vectors in one common real line. Maximizing the squared projection onto that line retains the largest singular value \(x\), leaving precisely \(y^2+z^2\).

Let \(M_{12}\) denote the linearized commutator map retaining only output pair \(12\). Since all other squared outputs are nonnegative,

\[
H_B=\mathcal L_B^*\mathcal L_B\succeq M_{12}^*M_{12}.
\tag{19}
\]

By (16), the same order holds after applying \(f_\tau\). The lower quadratic form depends only on \(Y_1,Y_2\), and ignores the \(B_3/2+Y_3\) component. Its infimum is exactly the two-component expression (7) for \(x,y\). Combining this observation with the rotation-width loss (14), define \(L_*=3L\) and obtain

\[
\boxed{
\begin{aligned}
\mathcal P_{\tau,L}(B)
&\ge\frac{\sqrt2}{\sqrt{x^2+y^2}}
\tanh\left(\frac{\tau\sqrt{x^2+y^2}}{\sqrt2}\right)
\bigl[xy-\sqrt2L_*(x+y)\bigr]_+^2\\
&\ge x\tanh(\tau x/\sqrt2)
\bigl(y-2\sqrt2L_*\bigr)_+^2.
\end{aligned}}
\tag{20}
\]

All nine components of \(Y\) are still allowed in this lower bound. They are controlled by the operator order (19)–(16), rather than being set to zero in the original minimization.

Suppose that the center lies outside the fixed commuting tube

\[
\operatorname{dist}_{\rm HS}(B,\mathcal C)\ge24L.
\tag{21}
\]

Since \(y\ge\sqrt{y^2+z^2}/\sqrt2\), this implies
\(y\ge12\sqrt2L=4\sqrt2L_*\). Also \(v\le3x^2y^2\). Equation (20) therefore proves

\[
\boxed{
\mathcal P_{\tau,L}(B)
\ge\sqrt6\,L\tanh(12\tau L)\sqrt{v(B)}
\qquad\text{under (21)}.}
\tag{22}
\]

There is also an exterior radial bound. Under (21),
\(y-2\sqrt2L_*\ge6\sqrt2L\), \(x\ge|B|/\sqrt3\), and
\(\tau x/\sqrt2\ge12\tau L\). Hence

\[
\boxed{
\mathcal P_{\tau,L}(B)
\ge24\sqrt3\,L^2\tanh(12\tau L)\,|B|
\qquad\text{under (21)}.}
\tag{23}
\]

Both constants are positive for fixed \(\tau,L>0\). They are uniform on compact positive temperature intervals after replacing \(\tau\) by the lower endpoint.

## Actual local heat consequence

The existing ordinary local heat comparison retains the entire \(2^{24}\)-dimensional SU(2) fermion module. For any open fluctuation domain \(\Omega\subset\{\max_I\|Y_I\|_{\rm op}<L\}\), it gives

\[
\log\operatorname{Tr}e^{-bH_B^{\Omega,D}}
\le C+144bN L^4+\frac{18NL^2}{\mathrm e\,b}
-\frac N2\mathcal P_{b/2,L}(B).
\tag{24}
\]

No additional fluctuation restriction is introduced here. When (21) holds, (22) turns the last term into

\[
-\frac{N\sqrt6}{2}\,L\tanh(6bL)\sqrt{v(B)}.
\tag{25}
\]

Equation (23) supplies linear decay in \(|B|\) as well. Thus the actual local heat has a curvature penalty outside a fixed commuting tube even though a global curvature-only penalty is false. The near-commuting tube remains a separate region; this SU(2) result does not supply a corresponding uniform statement at arbitrary core rank.
