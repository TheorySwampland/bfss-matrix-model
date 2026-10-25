# Two matrix Mehler repair

For a center with two active matrices, the displaced affine Mehler penalty controls its operator-norm distance to the commuting locus, uniformly in matrix rank and center amplitude. If \(P=\mathcal P_{\tau,L}(B)\), then

\[
\boxed{
d_{\rm op}(B,\mathrm{Comm})
\le C\left[L+P^{1/3}+(P/\tau)^{1/4}\right].
}
\tag{1}
\]

In particular, a zero penalty forces the center into a commuting tube of width \(CL\). This is an operator-distance theorem; the right side uses the total penalty \(P\), not \(P/n\). It does not provide an extensive lower bound in terms of normalized residual curvature.

The [entry](../ENTRY.md) was read in full, and the Markdown style skill was applied. The local penalty and its full-fermion heat role are those of [displaced affine Mehler penalty](displaced-affine-mehler-penalty.md). The external input is the dimension-independent normal-approximation theorem identified below; the spectral repair argument is a new deduction. It has not undergone independent review.

## Definition and two matrix reduction

Let \(B=(B_1,B_2,0,\ldots,0)\), with traceless Hermitian \(n\times n\) matrices. Use the real Hilbert–Schmidt tuple norm and

\[
(\mathcal L_B Y)_{IJ}
=[B_I,Y_J]_R+[Y_I,B_J]_R,
\qquad
\Omega_B=(\mathcal L_B^*\mathcal L_B)^{1/2},
\qquad
A_{\tau,B}=\Omega_B\tanh(\tau\Omega_B/2).
\tag{2}
\]

For \(\tau>0\) and \(L\ge0\), set

\[
P=\mathcal P_{\tau,L}(B)
=\inf_{\max_{1\le I\le9}\|Y_I\|_{\rm op}\le L}
\langle B/2+Y,A_{\tau,B}(B/2+Y)\rangle.
\tag{3}
\]

The admissible set is compact in finite dimension, so the infimum is attained.

The two active fluctuation components form an invariant summand of \(\mathcal L_B^*\mathcal L_B\). Indeed, \((Y_1,Y_2)\) contributes only to output \((1,2)\), while each \(Y_j\), \(j\ge3\), contributes only to outputs \((1,j)\) and \((2,j)\). These output spaces are orthogonal. Consequently \(A_{\tau,B}\) is block diagonal for the active pair and the seven remaining fluctuation components. The latter have zero center and nonnegative quadratic energy, minimized by \(Y_j=0\). Thus (3) is exactly the same infimum with only \(Y_1,Y_2\) varied; this is not an approximation or a removal of fermions.

Define

\[
d_{\rm op}(B,\mathrm{Comm})
=\inf_{[C_1,C_2]=0}
\max_{i=1,2}\|B_i-C_i\|_{\rm op},
\tag{4}
\]

where the infimum is over traceless Hermitian pairs. Extending the approximating pair by seven zero matrices gives a commuting nine-tuple at the same distance.

## Normal approximation input

[Kachkovskiy–Safarov, *Distance to normal elements in C*-algebras of real rank zero*, Theorem 1.1, Remark 1.3, and equation (1.3)](https://arxiv.org/pdf/1403.2021) give a universal constant \(C_{\rm KS}\) such that every finite Hermitian pair \(X_1,X_2\) admits a commuting Hermitian pair \(C_1,C_2\) satisfying

\[
\|X_1-C_1\|_{\rm op}+\|X_2-C_2\|_{\rm op}
\le C_{\rm KS}\|[X_1,X_2]\|_{\rm op}^{1/2}.
\tag{5}
\]

Their additional quantity \(d_1\) vanishes for finite matrices, as stated in Remark 1.3. In particular, (5) has no factor involving \(n\), \(\|X_1\|\), or \(\|X_2\|\).

If \(X_i\) are traceless, replace each approximant by
\(C_i^{\rm tf}=C_i-(\operatorname{Tr}C_i/n)1\). Commutativity is preserved, and

\[
\|X_i-C_i^{\rm tf}\|_{\rm op}
\le2\|X_i-C_i\|_{\rm op},
\tag{6}
\]

because \(|\operatorname{Tr}(C_i-X_i)|/n\le\|C_i-X_i\|_{\rm op}\). Below, constants absorb this factor two. The real bracket \([\cdot,\cdot]_R=-i[\cdot,\cdot]\) has the same operator norm as the ordinary commutator.

## Zero penalty

Let \(Y\) be a minimizing pair and put \(z=B/2+Y\). If \(P=0\), then \(\Omega_Bz=0\), since the scalar function \(\omega\tanh(\tau\omega/2)\) is strictly positive for \(\omega>0\). Therefore

\[
[B_1,B_2]_R+(\mathcal L_BY)_{12}
=\mathcal L_Bz=0.
\tag{7}
\]

The actual shifted pair \(X=B+Y\) consequently satisfies

\[
[X_1,X_2]_R=[Y_1,Y_2]_R,
\qquad
\|[X_1,X_2]\|_{\rm op}\le2L^2.
\tag{8}
\]

Apply (5) and (6), then add the initial displacement \(Y\). This gives

\[
\boxed{
P=0\quad\Longrightarrow\quad
d_{\rm op}(B,\mathrm{Comm})
\le(1+2\sqrt2\,C_{\rm KS})L.
}
\tag{9}
\]

No bound on the operator norm of \(B\) is required.

## Spectral repair

Suppose \(P>0\). Let

\[
c_0=\tanh1,
\qquad s=P^{1/3},
\qquad h=\max\left\{\frac2\tau,\frac{P}{c_0s^2}\right\}.
\tag{10}
\]

For a minimizing \(Y\), let \(z=B/2+Y\) and remove its high-frequency component:

\[
\delta=-1_{[h,\infty)}(\Omega_B)z.
\tag{11}
\]

The active pair is an invariant summand, so \(\delta\) also has only two active components. Since \(\tau h/2\ge1\), the penalty gives

\[
\|\delta\|_{\rm HS}^2
\le\frac{P}{h\tanh(\tau h/2)}
\le\frac{P}{c_0h}\le s^2.
\tag{12}
\]

In particular, each \(\|\delta_i\|_{\rm op}\le s\). All these fluctuations remain traceless Hermitian, because the spectral projection acts on their real Hilbert space.

The remaining affine residual is

\[
R=\mathcal L_B(z+\delta)
=\mathcal L_B1_{[0,h)}(\Omega_B)z.
\tag{13}
\]

The function \(\omega\coth(\tau\omega/2)\) is increasing for \(\omega\ge0\), with its continuous value \(2/\tau\) at zero. Spectral calculus therefore gives

\[
\begin{aligned}
\|R\|_{\rm HS}^2
&\le h\coth(\tau h/2)P\\
&\le\frac{hP}{c_0}
\le\frac{2P}{c_0\tau}+\frac{P^{4/3}}{c_0^2}.
\end{aligned}
\tag{14}
\]

For completeness, monotonicity follows by writing \(x=\tau\omega/2\): the derivative of \(x\coth x\) has the sign of \(\sinh x\cosh x-x\), which is nonnegative.

Set

\[
X=B+Y+\delta,
\qquad T=Y+\delta.
\tag{15}
\]

The quadratic curvature identity is exact:

\[
[X_1,X_2]_R
=[B_1,B_2]_R+(\mathcal L_BT)_{12}+[T_1,T_2]_R
=R+[T_1,T_2]_R.
\tag{16}
\]

Since \(\max_i\|T_i\|_{\rm op}\le L+s\), (14) implies

\[
\|[X_1,X_2]\|_{\rm op}
\le
\left(\frac{2P}{c_0\tau}+\frac{P^{4/3}}{c_0^2}\right)^{1/2}
+2(L+s)^2.
\tag{17}
\]

Apply (5)–(6) to \(X\), and use \(\max_i\|B_i-X_i\|_{\rm op}\le L+s\). The elementary inequality \((a+b)^{1/4}\le a^{1/4}+b^{1/4}\) then yields

\[
\begin{aligned}
d_{\rm op}(B,\mathrm{Comm})
\le{}&L+s+2C_{\rm KS}
\left[
\left(\frac{2P}{c_0\tau}+\frac{P^{4/3}}{c_0^2}\right)^{1/4}
+\sqrt2(L+s)
\right]\\
\le{}&C_1L+C_2P^{1/3}+C_3(P/\tau)^{1/4},
\end{aligned}
\tag{18}
\]

where all constants are universal. This proves (1), including \(P=0\) by (9).

## Inverse distance penalty

Choose a universal \(C\ge1\) large enough that (1) holds, and put

\[
r=(d_{\rm op}(B,\mathrm{Comm})-CL)_+.
\tag{19}
\]

Then \(r\le C[P^{1/3}+(P/\tau)^{1/4}]\). At least one term in brackets is at least \(r/(2C)\), and hence

\[
\boxed{
\mathcal P_{\tau,L}(B)
\ge c\min\{r^3,\tau r^4\}
\ge c\frac{\tau r^4}{1+\tau r}.
}
\tag{20}
\]

The constant \(c>0\) is universal. In the exact local full-fermion heat estimate, the favorable contribution is \(N\mathcal P_{\tau,L}/2\), so (20) supplies the operator-distance suppression

\[
\frac N2\mathcal P_{\tau,L}(B)
\ge cN\frac{\tau r^4}{1+\tau r}.
\tag{21}
\]

Any separately retained nonnegative affine vacuum energy remains available. It was not needed for the repair argument and has not been subtracted from the physical Hamiltonian.

## Scope

The proof uses the total Hilbert–Schmidt penalty to control the operator norm of the spectral correction in (12). This step explains both the rank independence of (1) and its limitation: it does not replace \(P\) by \(P/n\). Equation (21) therefore does not yield an \(n^2\)-scale heat penalty for a fixed operator-distance threshold when \(N\) is comparable to \(n\).

The theorem nevertheless rules out a sequence of two-matrix centers with bounded total penalty and unbounded operator distance from every commuting pair, uniformly in rank. It also identifies a precise zero-penalty set contained in a universal enlargement of the original operator-width tube. An extensive curvature or residual-profile estimate requires additional information about the distribution of the noncommuting part over color directions.
