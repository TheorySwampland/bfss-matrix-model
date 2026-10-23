# SU(3) complementary source reinjection

Date: 2026-10-23. Batch: 085. On the actual binary chart at \(R\gtrsim M\), the Hamiltonian Schur reinjection of a complementary Hilbert source gains \(R^{-3/2}\) in the energy-normalized complete retained dual. Its energy derivative gains one further inverse radius. The full return kernel has norm \(O(R^{-2})\) and energy derivative \(O(R^{-3})\), uniformly across a complete parent energy window without any child spectral subdivision.

The research [entry](../ENTRY.md) was read fully. The inputs are the raw binary coefficients and full physical leakage in [retained graph](su3-numerical-retained-graph.md), the compressed coefficient in [retained cancellation](su3-numerical-retained-cancellation.md), their explicit derivative/multiplier separation in [eigenfield mass residual](su3-eigenfield-mass-residual.md), and the actual Hamiltonian complementary gap in [binary complement gap](su3-numerical-binary-complement-gap.md). No coefficient calculation or diagonal Schur cancellation is repeated. The new deductions await independent review.

## Actual form block

Fix one actual annular binary chart, with its original fast embedding \(J\), physical density, complete SU(2) child and full Clifford fiber. Put \(P=JJ^*\), \(Q=1-P\), and use the charge blocks

\[
A=J^*S_oJ=S_f+\Delta,\quad
B=QS_oJ,\quad U=J^*S_oQ,\quad C=QS_oQ.
\tag{1}
\]

The complementary domain is the original minimal physical charge-form domain. On it define

\[
\ell_0[w]=\|Cw\|^2+\|Uw\|^2=\|S_ow\|^2,
\qquad L_0\leftrightarrow\ell_0,
\qquad\mathcal E_Q=D(L_0^{1/2}).
\tag{2}
\]

Here \(L_0=C^*C+U^*U\) denotes the operator associated with the closed form sum, not an assertion about a domain for formal products. The actual gap gives \(L_0\ge R/4\). The complete child and every macro momentum remain in \(S_f\) and \(L_0\).

The off-diagonal Hamiltonian block is the bounded form

\[
b(f,w)=\langle Bf,Cw\rangle+\langle Af,Uw\rangle,
\qquad b=C^*B+U^*A:\mathcal V_f\longrightarrow\mathcal E_Q^*.
\tag{3}
\]

Equation (3) is the meaning of both products below. It requires no extra charge derivative of a retained coefficient and no application of \(C^*\) to \(Bf\) as an \(L^2\) vector.

Let \(p=1+M\), and impose the numerical onset

\[
R\ge\max\{2^{17},64p\}.
\tag{4}
\]

The fixed energy-normalized retained graph and its dual are

\[
\|f\|_p^2=\|f\|^2+p^{-1}\|S_ff\|^2,
\qquad D_p=(1+K_{P,R}/p)^{1/2},
\qquad\|F\|_{p,*}=\|D_p^{-1}F\|.
\tag{5}
\]

Here \(K_{P,R}\) is the nonnegative self-adjoint operator associated with the closed form \(\|S_ff\|^2\) on the actual annular retained minimal domain; equivalently, \(K_{P,R}=S_{f,\min}^*S_{f,\min}\). The functional calculus in (5) therefore makes no choice of a self-adjoint first-order boundary realization. The parameters \(R,p\), chart, cutoff, and projection stay fixed when differentiating the spectral parameter. The norm in (5) uses the full retained Hamiltonian; it is not a low-energy projection.

## Numerical coupling norm

The separated accepted coefficients give

\[
\begin{aligned}
\|Bf\|&\le2^{14}(R^{-1}\|f\|+R^{-3/2}\|S_ff\|),\\
\|\Delta f\|&\le2^{35}(R^{-5/2}\|f\|+R^{-3}\|S_ff\|),\\
\|Uw\|&\le18000R^{-3/2}\|S_ow\|.
\end{aligned}
\tag{6}
\]

At (4), these imply

\[
\|Bf\|\le2^{14}R^{-1}\sqrt{1+p/R}\,\|f\|_p,
\qquad \|Af\|\le2\sqrt p\,\|f\|_p,
\qquad \|UL_0^{-1/2}\|\le18000R^{-3/2}.
\tag{7}
\]

The bound for \(A\) uses \(2^{35}R^{-5/2}<1\) and \(2^{35}R^{-3}<1\), with ample margin at (4). Since \(\|Cw\|\le\|L_0^{1/2}w\|\), the exact two terms of (3) give

\[
\|L_0^{-1/2}bf\|
\le\left(2^{14}R^{-1}\sqrt{1+p/R}
+36000\sqrt p\,R^{-3/2}\right)\|f\|_p.
\]

Using \(\sqrt{1+p/R}\le9/8\) and \(\sqrt{p/R}\le1/8\) proves the actual coupling estimate

\[
\boxed{
W:=L_0^{-1/2}bD_p^{-1},\qquad
\|W\|\le2^{15}R^{-1}.
}
\tag{8}
\]

In particular the term \(U^*A\) has not been omitted. Its apparent \(\sqrt p\) factor is paid by its extra \(R^{-1/2}\) at this onset.

## Reinjection and energy derivative

For \(\operatorname{Re}z\le M\), let

\[
R_Q(z)=(L_0-z)^{-1},\qquad
\mathcal T(z)=b^*R_Q(z):L^2_Q\longrightarrow\mathcal V_{p}^*.
\tag{9}
\]

Write \(\vartheta=4M/R\le1/16\). Spectral calculus for the actual positive \(L_0\) gives

\[
\|L_0^{1/2}R_Q(z)^{k+1}\|
\le\frac{2\,4^k}{(1-\vartheta)^{k+1}}R^{-k-1/2},
\qquad k\ge0.
\tag{10}
\]

No upper bound on \(|\operatorname{Im}z|\) is needed. Equation (10) follows from \(|\lambda-z|\ge\lambda-M\), \(\lambda\ge R/4\). Combining it with (8) proves

\[
\boxed{
\|\partial_z^k\mathcal T(z)\|_{L^2_Q\to\mathcal V_p^*}
\le\frac{2^{16}k!\,4^k}{(1-\vartheta)^{k+1}}
R^{-k-3/2}.
}
\tag{11}
\]

In particular,

\[
\|\mathcal T(z)s_Q\|_{p,*}\le2^{17}R^{-3/2}\|s_Q\|,
\qquad
\|\partial_z\mathcal T(z)s_Q\|_{p,*}
\le2^{20}R^{-5/2}\|s_Q\|.
\tag{12}
\]

These bounds apply to any actual complementary Hilbert source. They require no child moment or source derivative. A source varying with \(z\) has the additional derivative \(\mathcal T(z)\partial_zs_Q(z)\); (12) does not remove that leg.

For a source only in the actual energy dual, equip \(\mathcal E_Q^*\) with norm \(\|L_0^{-1/2}s_Q\|\). The corresponding bounds are

\[
\boxed{
\|\mathcal T(z)s_Q\|_{p,*}\le2^{16}R^{-1}\|s_Q\|_{\mathcal E_Q^*},
\qquad
\|\partial_z\mathcal T(z)s_Q\|_{p,*}
\le2^{18}R^{-2}\|s_Q\|_{\mathcal E_Q^*}.
}
\tag{13}
\]

Thus a form source need not be falsely promoted to \(L^2\). These statements follow from the bounded operators \((1-zL_0^{-1})^{-1}\) and \(L_0^{-1}(1-zL_0^{-1})^{-2}\), respectively.

For any \(z,w\) with real parts at most \(M\), the same calculation or the exact resolvent identity gives

\[
\|\mathcal T(z)-\mathcal T(w)\|_{L^2_Q\to\mathcal V_p^*}
\le2^{20}|z-w|R^{-5/2}.
\tag{14}
\]

The reflected adjoint is the actual reconstruction map \(R_Q(z)b\), with \(z\) conjugated on taking adjoints. Both residual legs therefore have the same numerical control in their respective dual spaces.

## Full return kernel

The complete Schur return form is

\[
\mathcal K(z)=b^*R_Q(z)b:\mathcal V_p\longrightarrow\mathcal V_p^*.
\tag{15}
\]

The same actual \(W\) in (8) gives the exact normalized identity

\[
D_p^{-1}\mathcal K(z)D_p^{-1}
=W^*(1-zL_0^{-1})^{-1}W.
\tag{16}
\]

Consequently

\[
\boxed{
\|\partial_z^k\mathcal K(z)\|_{p\to p,*}
\le\frac{2^{30}k!\,4^k}{(1-\vartheta)^{k+1}}
R^{-k-2},\qquad k\ge0.
}
\tag{17}
\]

Useful particular values are

\[
\boxed{
\|\mathcal K(z)\|_{p\to p,*}\le2^{31}R^{-2},\quad
\|\partial_z\mathcal K(z)\|_{p\to p,*}\le2^{33}R^{-3},\quad
\|\mathcal K(z)-\mathcal K(w)\|_{p\to p,*}
\le2^{33}|z-w|R^{-3}.
}
\tag{18}
\]

For real \(E<R/4\), the derivative is the positive form \(b^*(L_0-E)^{-2}b\). The sign in a Schur complement is opposite because that complement subtracts \(\mathcal K(E)\). No sign is assigned to the one-source map \(\mathcal T(E)\).

Across a complete real parent window of length at most \(M\), (18) bounds the return variation by \(2^{33}(M/R)R^{-2}\). This is a direct bound for the full retained graph and the full complementary kernel. It involves no spacing between child atoms, no deletion of child thresholds, and no restriction of macro momenta. The value bound \(O(R^{-2})\) does not by itself prove cancellation with the diagonal block; that is a separate calculation.

## Actual source equation and boundary

For the localized physical equation, the form decomposition of \(\Psi=Jf+w\) gives the exact complementary equation

\[
(L_0-z)w=s_Q-bf.
\tag{19}
\]

Eliminating it produces the retained forcing

\[
s_P-\mathcal T(z)s_Q,
\qquad w=R_Q(z)(s_Q-bf).
\tag{20}
\]

Every original inner cutoff, exceptional, and boundary-collar source remains in \(s_Q\). If \(s_Q=\sum_a s_{Q,a}\), (12) can be applied to their exact coherent sum. Squaring that norm retains its full source Gram; orthogonality or independent cancellation of different columns is not assumed. The energy-dual version (13) applies when a column is available only as a form source.

The construction uses the closed complementary Hamiltonian form throughout. It never replaces \(C\) by a self-adjoint extension, inverts \(C\) on its cokernel, or discards \(\ker C^*\). The minimal-domain boundary contribution is therefore still present in \(L_0\), \(R_Q(z)\), and (16). Applying (19) to a global field first requires its actual localized minimal-domain realization, with the resulting cutoff source retained. The bounds do not impose an artificial homogeneous boundary condition on an unlocalized eigenstate.

The source reinjection and full-kernel energy variation are now numerical in the complete energy-normalized graph. They supply no off-annulus decay estimate, global interface inverse, point-state exclusion, or all-rank result. A boundary-sensitive diagonal-return cancellation must retain the same form domain and original source equation when using these bounds.
