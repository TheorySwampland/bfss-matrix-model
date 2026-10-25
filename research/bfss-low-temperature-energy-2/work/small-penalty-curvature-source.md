# Small penalty curvature source

A small Mehler displacement penalty implies that a bounded operator correction leaves only an absolutely controlled curvature error and a curvature source of controlled common support rank. The conclusion is independent of the largest matrix in the original center.

More precisely, if \(p=\mathcal P_{\tau,L}(B)\), then for every \(T,K>0\) there is a traceless Hermitian tuple \(C\), a common-support Hermitian two-form \(J\), and a Hermitian two-form \(R\) such that

\[
\boxed{
\begin{aligned}
\max_I\|C_I-B_I\|_{\rm op}
&\le L+2K,\\
[C,C]_R&=J+R,\\
\dim\operatorname{supp}J
&\le\min\left\{n,\frac{10p}{K^2T\tanh(\tau T/2)}\right\},\\
\|R\|
&\le
\sqrt{\frac{Tp}{\tanh(\tau T/2)}}+
12\sqrt n\,(L+2K)^2.
\end{aligned}
}
\tag{1}
\]

Every component of \(J\) is already traceless. Taking the tracefree part of the bounded correction creates no full-rank scalar term in the curvature source.

The [entry](../ENTRY.md) was read in full, and the Markdown style skill was applied. This is a new deduction from the spectral functional defining the penalty in [displaced affine Mehler penalty](displaced-affine-mehler-penalty.md). No entropy or heat conclusion is inferred from (1) alone.

## Setup

Let

\[
\mathcal V=\operatorname{Herm}_0(n)^9,
\qquad
|X|^2=\sum_{I=1}^9\operatorname{Tr}X_I^2,
\qquad
\|X\|_{\max}=\max_I\|X_I\|_{\rm op}.
\tag{2}
\]

For a fixed \(B\in\mathcal V\), define

\[
\begin{aligned}
(\mathcal L_B X)_{IJ}
&=[B_I,X_J]_R+[X_I,B_J]_R,
&[A,C]_R&=-i[A,C],\\
\Omega_B&=(\mathcal L_B^*\mathcal L_B)^{1/2},
&A_{\tau,B}&=\Omega_B\tanh(\tau\Omega_B/2),\\
\mathcal P_{\tau,L}(B)
&=
\min_{\substack{Y\in\mathcal V\\ \|Y\|_{\max}\le L}}
\langle B/2+Y,A_{\tau,B}(B/2+Y)\rangle.
\end{aligned}
\tag{3}
\]

The two-form norm sums the squared Hilbert–Schmidt norms over \(I<J\). The minimum in (3) is attained because its domain is compact in the finite-dimensional real space \(\mathcal V\).

Choose a minimizer \(Y\) and put

\[
Z=B/2+Y,\qquad
p=\langle Z,A_{\tau,B}Z\rangle.
\tag{4}
\]

All spectral projections below act on the tuple space \(\mathcal V\). In particular, each projected tuple still has traceless Hermitian components.

## Spectral split

Fix \(T>0\), and abbreviate

\[
a_T=T\tanh(\tau T/2),
\qquad
b_T=\frac{T}{\tanh(\tau T/2)}.
\tag{5}
\]

Set

\[
E=\mathbf 1_{(T,\infty)}(\Omega_B)Z,
\qquad
Z_{\rm low}=Z-E.
\tag{6}
\]

Then

\[
\boxed{
|E|^2\le\frac p{a_T},
\qquad
\|\mathcal L_B Z_{\rm low}\|^2\le b_Tp.
}
\tag{7}
\]

For the first inequality, the scalar function
\(x\tanh(\tau x/2)\) is increasing on \(x\ge0\), so its value on the high spectral subspace is at least \(a_T\).

For the second, the ratio

\[
\frac{x^2}{x\tanh(\tau x/2)}
=\frac{x}{\tanh(\tau x/2)}
\tag{8}
\]

is increasing for \(x>0\), with limit \(2/\tau\) at zero. Indeed, its derivative has the sign of
\(\tanh u-u\operatorname{sech}^2u\), where \(u=\tau x/2\); multiplying by \(\cosh^2u\) gives
\((\sinh(2u)-2u)/2\ge0\).
The ratio on \(0<x\le T\) is therefore at most \(b_T\). Spectral calculus gives the second inequality in (7); the zero eigenspace contributes zero to both sides.

These bounds involve no upper frequency or matrix-norm estimate.

## Matrix clipping and trace

For each component \(E_I\), apply the real scalar clipping function

\[
c_K(\lambda)=
\begin{cases}
-K,&\lambda<-K,\\
\lambda,&|\lambda|\le K,\\
K,&\lambda>K.
\end{cases}
\tag{9}
\]

Write

\[
E_I^{\rm low}=c_K(E_I),
\qquad
E_I^{\rm high}=E_I-E_I^{\rm low},
\qquad
q_I=\operatorname{rank}E_I^{\rm high}.
\tag{10}
\]

Only eigenvalues of \(E_I\) with absolute value larger than \(K\) contribute to \(E_I^{\rm high}\). Consequently

\[
\|E_I^{\rm low}\|_{\rm op}\le K,
\qquad
q:=\sum_Iq_I
\le\frac{|E|^2}{K^2}
\le\frac p{K^2a_T}.
\tag{11}
\]

Although \(E_I\) is traceless, its clipped part need not be. Define

\[
c_I=\frac1n\operatorname{Tr}E_I^{\rm low}
=-\frac1n\operatorname{Tr}E_I^{\rm high},
\qquad
\widetilde E_I^{\rm low}=E_I^{\rm low}-c_II.
\tag{12}
\]

Then \(\widetilde E^{\rm low}\in\mathcal V\) and

\[
\|\widetilde E_I^{\rm low}\|_{\rm op}\le2K,
\qquad
|\widetilde E^{\rm low}|\le|E|.
\tag{13}
\]

The Hilbert–Schmidt inequality follows because clipping decreases the Hilbert–Schmidt norm and orthogonal projection to the tracefree subspace decreases it again.

There is also a useful refinement of the scalar correction:

\[
\begin{aligned}
|c_I|
&\le K,\\
|c_I|
&\le\frac{\|E_I^{\rm high}\|_1}{n}
\le\frac{\|E_I\|_{\rm HS}^2}{nK}
\le\frac p{nKa_T}.
\end{aligned}
\tag{14}
\]

For the second line, a tail eigenvalue satisfies
\((|\lambda|-K)_+\le\lambda^2/K\).
Thus the bound \(2K\) in (13) can be replaced by

\[
K+\min\left\{K,\frac p{nKa_T}\right\}.
\tag{15}
\]

Crucially,

\[
E-\widetilde E^{\rm low}
=E^{\rm high}+(c_II)_I,
\qquad
\mathcal L_B(E-\widetilde E^{\rm low})
=\mathcal L_BE^{\rm high}.
\tag{16}
\]

The potentially full-rank scalar tuple disappears from every commutator.

## Corrected tuple and curvature identity

Set

\[
\delta=Y-\widetilde E^{\rm low},
\qquad
C=B+\delta.
\tag{17}
\]

Both tuples are traceless Hermitian, and

\[
\boxed{
\|\delta\|_{\max}\le L+2K,
\qquad
|\delta|\le3\sqrt n\,L+\sqrt{p/a_T}.
}
\tag{18}
\]

Because \(\mathcal L_B(B/2)=[B,B]_R\),

\[
\begin{aligned}
[C,C]_R
&=[B,B]_R+\mathcal L_B\delta+[\delta,\delta]_R\\
&=\mathcal L_B(Z-\widetilde E^{\rm low})
+[\delta,\delta]_R\\
&=\mathcal L_B Z_{\rm low}
+\mathcal L_BE^{\rm high}
+[\delta,\delta]_R.
\end{aligned}
\tag{19}
\]

Define

\[
J=\mathcal L_BE^{\rm high},
\qquad
R=\mathcal L_BZ_{\rm low}+[\delta,\delta]_R.
\tag{20}
\]

Then \([C,C]_R=J+R\) exactly.
For any nine-tuple with operator radius at most \(\rho\),
each of its 36 commutators has Hilbert–Schmidt norm at most \(2\sqrt n\,\rho^2\).
Hence, with \(\rho=L+2K\),

\[
\boxed{
\|R\|\le\sqrt{b_Tp}+12\sqrt n\,\rho^2,
\qquad
\|R\|^2\le2b_Tp+288n\rho^4.
}
\tag{21}
\]

One may replace \(\rho\) throughout by
\(L+K+\min\{K,p/(nKa_T)\}\), using (15).
Another valid refinement uses

\[
\|[\delta,\delta]_R\|
\le4\rho|\delta|
\le4\rho\left(3\sqrt n\,L+\sqrt{p/a_T}\right).
\tag{22}
\]

Indeed,
\(\|[\delta_I,\delta_J]_R\|_{\rm HS}^2
\le2\rho^2(\|\delta_I\|_{\rm HS}^2+\|\delta_J\|_{\rm HS}^2)\);
summing over pairs gives \(16\rho^2|\delta|^2\).

## Common support

Let

\[
S=\sum_{I=1}^9\operatorname{ran}E_I^{\rm high},
\qquad
W=S+\sum_{I=1}^9B_IS.
\tag{23}
\]

Then

\[
\boxed{
\dim W\le\min\{n,10q\}
\le\min\left\{n,\frac{10p}{K^2a_T}\right\}.
}
\tag{24}
\]

Each term \(B_IE_J^{\rm high}\) has range in \(B_IS\), while each
\(E_J^{\rm high}B_I\) has range in \(S\).
Therefore every component

\[
J_{IJ}=[B_I,E_J^{\rm high}]_R+
[E_I^{\rm high},B_J]_R
\tag{25}
\]

has range in \(W\).
Since \(J_{IJ}\) is Hermitian, the same range statement for its adjoint gives

\[
J_{IJ}=P_WJ_{IJ}P_W.
\tag{26}
\]

Every term in (25) is a commutator, so \(\operatorname{Tr}J_{IJ}=0\).
This proves that \(J\) is an actual common-support, tracefree source.
No tracefree projection of a supported matrix needs to be reinterpreted as a full-rank source.
Equations (18), (21), and (24) prove (1).

In the convention of a shifted curvature equation, choose \(K_{\rm source}=-J\). Then

\[
[C,C]_R+K_{\rm source}=R
\tag{27}
\]

with the same common support and the absolute error bound (21).

## Parameter regime and boundary

If \(p\le\eta n\), then

\[
\boxed{
\frac{\dim W}{n}\le\frac{10\eta}{K^2a_T},
\qquad
\frac{\|R\|^2}{n}
\le2b_T\eta+288(L+2K)^4.
}
\tag{28}
\]

For fixed \(\tau,L,\eta\), any prescribed positive support fraction can therefore be reached by fixed choices of \(T,K\), at the cost of larger but finite correction width and absolute-curvature constant. There is no dependence on \(\max_I\|B_I\|_{\rm op}\).

If

\[
p<K^2a_T,
\tag{29}
\]

then the integer \(q\) in (11) is zero.
In that case \(E^{\rm high}=0\), \(J=0\), and
\(\widetilde E^{\rm low}=E\) is already traceless.
The corrected tuple obeys the sharper bounds

\[
\|C-B\|_{\max}\le L+K,
\qquad
\kappa(C)\le\sqrt{b_Tp}+12\sqrt n\,(L+K)^2.
\tag{30}
\]

The general statement controls support rank and the residual two-form norm. It supplies no upper bound for \(\|J\|\): the products \(B_IE_J^{\rm high}\) may still be large. Nor does a rank bound alone count the possible sources, their supports, or the associated matrix fibers. Establishing a quantitative cover for the resulting class remains a separate geometric task.

Thus the proved bridge is precise: low displacement penalty places the original center within bounded operator distance of a tuple with a controlled-rank curvature source and an absolute Hilbert–Schmidt curvature error. It does not assert that every such tuple is close to commuting, or that its entropy already has the desired extensive bound.
