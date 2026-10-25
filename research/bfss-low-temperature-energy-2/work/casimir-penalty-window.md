# Casimir penalty window

The rank-first removal of a positive gauge-Casimir penalty is equivalent to a uniform comparison of charged multiplicity traces with the singlet trace in a vanishing Casimir-density window. Representation dimensions and the number of charge labels are removed from this criterion by an explicit Weyl-dimension bound. The comparison of multiplicity traces remains unproved; this note does not establish the fixed-mass planar limit.

The [entry](../ENTRY.md), [input authority](../input/README.md), and [proposition](../input/21-bfss-low-temperature-energy.md) were read in full. The ordinary trace, all original interactions, and the prescribed coupling are retained. The Markdown style skill was applied. The arguments below are new deductions without independent review.

## Trace and normalization

Fix a mass \(m>0\) and a compact positive inverse-temperature interval \(I\). On the complete ambient Hilbert space, write

\[
\mathcal H_N=\bigoplus_\lambda V_\lambda\otimes A_{\lambda,N},
\qquad
H_{N,m}=\bigoplus_\lambda1_{V_\lambda}\otimes h_{\lambda,N,m},
\qquad
z_{\lambda,N}=\operatorname{Tr}_{A_{\lambda,N}}e^{-\beta h_{\lambda,N,m}}.
\tag{1}
\]

Only representations occurring in this decomposition are included when taking maxima below. Put \(Z_N^s=z_{0,N}\). Because every coordinate and every fermion transforms in the adjoint, the center acts trivially. The highest weights can therefore be written as decreasing integers \(\lambda_1\ge\cdots\ge\lambda_N\), with \(\sum_i\lambda_i=0\). In the trace-normalized generator convention, their Casimir is

\[
C_\lambda
=\sum_i\lambda_i^2+\sum_i(N+1-2i)\lambda_i
=\sum_i\lambda_i^2+\sum_{i<j}(\lambda_i-\lambda_j).
\tag{2}
\]

In particular, \(C_{\mathrm{ad}}=2N\). Use the normalized Casimir \(\mathsf C_N\), whose eigenvalue is \(c_\lambda=C_\lambda/(2N)\), so the adjoint has eigenvalue one. The penalty parameter belongs in the Gibbs exponent:

\[
Z_N^{\mathrm{pen}}(\beta,m;\kappa)
=\operatorname{Tr}e^{-\beta H_{N,m}-\kappa\mathsf C_N}
=\sum_\lambda d_\lambda e^{-\kappa C_\lambda/(2N)}z_{\lambda,N},
\qquad d_\lambda=\dim V_\lambda.
\tag{3}
\]

Thus the corresponding Hamiltonian penalty is \((\kappa/\beta)\mathsf C_N\). No assertion that this auxiliary trace is already the physical trace is made.

The established [ambient oscillator bound and invariant Gaussian trial](../../bfss-low-temperature-energy/work/operator-audit.md#confinement-estimate) give constants \(A,B<\infty\), depending only on \(m,I\), such that

\[
Z_N^{\mathrm{amb}}\le e^{AN^2},
\qquad Z_N^s\ge e^{-BN^2},
\qquad
1\le\frac{Z_N^{\mathrm{pen}}}{Z_N^s}
\le\frac{Z_N^{\mathrm{amb}}}{Z_N^s}\le e^{DN^2},
\quad D=A+B.
\tag{4}
\]

The constants can be increased so they are positive. These are actual BFSS traces at the same \(m,\beta\). The ambient bound does not discard the fermion module from the trace.

## Dimension bound

For every center-neutral highest weight, one has

\[
\boxed{\quad \log d_\lambda\le2\sqrt{NC_\lambda}.\quad}
\tag{5}
\]

Here is a direct proof, including the dependence on rank. The Weyl product reads

\[
\log d_\lambda
=\sum_{i<j}\log\left(1+\frac{\lambda_i-\lambda_j}{j-i}\right).
\tag{6}
\]

For any \(x\ge0\), positive integer \(k\), and \(K>0\), maximization over \(x\) gives

\[
\log(1+x/k)
\le\frac{x}{K}+h_K(k),
\quad
h_K(k)=
\begin{cases}
\log(K/k)-1+k/K,&k<K,\\
0,&k\ge K.
\end{cases}
\tag{7}
\]

The maximizing value is \(x=(K-k)_+\). Since the second term in (2) is nonnegative and no larger than \(C_\lambda\), summing (7) gives

\[
\log d_\lambda
\le\frac{C_\lambda}{K}
+\sum_{k=1}^{N-1}(N-k)h_K(k)
\le\frac{C_\lambda}{K}+NK.
\tag{8}
\]

Indeed, \(0\le h_K(k)\le\log(K/k)\) for \(k<K\), and monotonicity of \(x\mapsto\log(K/x)\) implies

\[
\sum_{1\le k<K}\log(K/k)
\le\int_0^K\log(K/x)\,dx=K.
\tag{9}
\]

For \(C_\lambda>0\), choose \(K=\sqrt{C_\lambda/N}\). The zero-Casimir case is the trivial representation and satisfies (5) directly. No bound on the number of rows, the maximal weight, or the occurrence of the representation in the finite fermion module was used.

Let \(\mathcal L_N(\delta)\) be the set of center-neutral highest weights with \(C_\lambda\le\delta N^3\). Equation (2) also gives the elementary label count

\[
\#\mathcal L_N(\delta)
\le\bigl(1+2\lfloor\sqrt\delta N^{3/2}\rfloor\bigr)^N,
\qquad
\ell_N(\delta):=\frac1N
\log\bigl(1+2\lfloor\sqrt\delta N^{3/2}\rfloor\bigr).
\tag{10}
\]

For each fixed \(\delta<\infty\), \(\ell_N(\delta)\to0\). Counting every integer vector overcounts the ordered zero-sum weights, which is harmless. Combining (5) and (10),

\[
\frac1{N^2}\log\sum_{\lambda\in\mathcal L_N(\delta)}d_\lambda
\le2\sqrt\delta+\ell_N(\delta).
\tag{11}
\]

The representation and label entropy therefore vanish at the pressure scale when rank is taken first and then \(\delta\downarrow0\).

## Exact window comparison

Define two nonnegative quantities at the same physical parameters:

\[
\begin{aligned}
R_N(\kappa)&=\frac1{N^2}\log\frac{Z_N^{\mathrm{pen}}(\kappa)}{Z_N^s},\\
Q_N(\delta)&=\max_{\substack{\lambda\ \mathrm{occurs}\\C_\lambda\le\delta N^3}}
\frac1{N^2}\log\frac{z_{\lambda,N}}{Z_N^s}.
\end{aligned}
\tag{12}
\]

The maximum is finite by (10), and its set contains \(\lambda=0\). Thus it equals the supremum of the positive parts of the charged pressure differences, \(0\le Q_N(\delta)\le D\), and \(0\le R_N(\kappa)\le D\). The following finite-rank inequalities hold for every \(\delta,\kappa>0\):

\[
\boxed{\begin{aligned}
R_N(\kappa)&\ge Q_N(\delta)-\frac{\kappa\delta}{2},\\
R_N(\kappa)&\le
\max\left\{
Q_N(\delta)+2\sqrt\delta+\ell_N(\delta),
D-\frac{\kappa\delta}{2}
\right\}+\frac{\log2}{N^2}.
\end{aligned}}
\tag{13}
\]

For the lower bound, keep a maximizing charge from (12) in the positive sum (3), use \(d_\lambda\ge1\), and bound its penalty by \(\kappa\delta N^2/2\). For the upper bound, split that sum into \(C_\lambda\le\delta N^3\) and its complement. Equations (11)–(12) bound the first part. For the second part,

\[
\frac1{Z_N^s}
\sum_{C_\lambda>\delta N^3}
d_\lambda e^{-\kappa C_\lambda/(2N)}z_{\lambda,N}
\le
e^{-\kappa\delta N^2/2}
\frac{Z_N^{\mathrm{amb}}}{Z_N^s}
\le e^{(D-\kappa\delta/2)N^2}.
\tag{14}
\]

Adding the two positive contributions proves the upper bound. This argument retains every charged sector. It uses neither a pointwise nonnegative fermion path integrand nor a comparison of charged and neutral ground-state energies.

As a consequence,

\[
\boxed{
\lim_{\kappa\to\infty}\limsup_{N\to\infty}R_N(\kappa)
=
\lim_{\delta\downarrow0}\limsup_{N\to\infty}Q_N(\delta).
}
\tag{15}
\]

Both limits exist as monotone limits of numbers in \([0,D]\). To prove the first direction, fix \(\kappa\) in the lower inequality of (13), take \(\limsup_N\), and then send \(\delta\downarrow0\). This gives the right side of (15) no larger than \(\limsup_N R_N(\kappa)\), and \(\kappa\to\infty\) completes that direction. Conversely, fix \(\delta\), choose \(\kappa\ge2D/\delta\), and use \(Q_N\ge0\) in the upper inequality. Then

\[
\lim_{\kappa\to\infty}\limsup_N R_N(\kappa)
\le\limsup_N Q_N(\delta)+2\sqrt\delta.
\tag{16}
\]

Sending \(\delta\downarrow0\) proves equality. The same proof uses only pointwise inequalities and vanishing errors, so it also gives

\[
\lim_{\kappa\to\infty}\liminf_{N\to\infty}R_N(\kappa)
=
\lim_{\delta\downarrow0}\liminf_{N\to\infty}Q_N(\delta).
\tag{16a}
\]

The upper and lower rank envelopes are treated separately; their equality to each other is not asserted. Because (4) and (13) hold uniformly on \(I\), both (15) and (16a) also hold after putting \(\sup_{\beta\in I}\) inside the respective rank envelope.

Equation (15) sharpens the [penalty criterion](quantum-array-pressure.md#gauge-cutoff-and-penalty): uniform removal is exactly the assertion that no representation with vanishing \(C_\lambda/N^3\) retains a positive excess of multiplicity pressure. The representation dimension is not part of that remaining obstruction. Control only of the adjoint, or of a fixed finite family of charges, does not cover this window.

## Actual penalty-state entropy

The same estimates describe the ordinary Gibbs state of (3). Let \(p_{\lambda,N}^{\kappa}\) be its charge probability and \(\mathbb E_\kappa\) the corresponding expectation. Convexity of \(f_N(\kappa)=\log Z_N^{\mathrm{pen}}(\kappa)\) gives

\[
\frac{\mathbb E_\kappa C_\lambda}{2N}
=-f_N'(\kappa)
\le\frac{2}{\kappa}\left[f_N(\kappa/2)-f_N(\kappa)\right]
\le\frac{2DN^2}{\kappa}.
\tag{17}
\]

For \(\kappa>0\), differentiability and finite moments follow from the positive sector sum and boundedness of \(x^j e^{-\kappa x/2}\), using the finite trace at \(\kappa/2\). Jensen's inequality and (5) now yield

\[
\boxed{
\frac{\mathbb E_\kappa\log d_\lambda}{N^2}
\le4\sqrt{D/\kappa}.
}
\tag{18}
\]

The charge-label entropy itself is subquadratic. Comparing its distribution with the probability weights proportional to \(e^{-C_\lambda/N^3}\), and overcounting all integer vectors, gives

\[
\begin{aligned}
H(p_{\lambda,N}^\kappa)
&\le\frac{\mathbb E_\kappa C_\lambda}{N^3}
+\log\sum_\lambda e^{-C_\lambda/N^3}\\
&\le\frac{4D}{\kappa}
+N\log(1+\sqrt\pi N^{3/2}).
\end{aligned}
\tag{19}
\]

For the last line, use \(C_\lambda\ge\sum_i\lambda_i^2\) and
\(\sum_{k\in\mathbb Z}e^{-k^2/N^3}\le1+\sqrt\pi N^{3/2}\), obtained by comparing the decreasing Gaussian with its integral. The probability comparison can first be made on finite charge sets and then passed to the limit; the finite Casimir expectation and the finite Gaussian sum justify the entropy bound.

Finally, the actual probability of the high-Casimir region satisfies

\[
\mathbb P_\kappa\{C_\lambda>\delta N^3\}
\le\exp\left[(D-\kappa\delta/2)N^2\right],
\tag{20}
\]

since \(Z_N^{\mathrm{pen}}\ge Z_N^s\) in (14). These statements concern the true interacting penalty ensemble, not an arbitrary charge distribution.

## Remaining step

The precise missing estimate is

\[
\lim_{\delta\downarrow0}\limsup_{N\to\infty}
\max_{C_\lambda\le\delta N^3}
\frac1{N^2}\log\frac{z_{\lambda,N}(\beta,m)}{Z_N^s(\beta,m)}=0.
\tag{21}
\]

The existing [physical moment recovery](../../bfss-low-temperature-energy/work/moment-screen-recovery.md) does not imply (21). Its Gaussian normal construction retains the clipped degree \(L_\lambda=\sum_i(|\lambda_i|-8q)_+\) through the parameter

\[
\mathfrak B
=1+\frac{\overline L}{N}
+\frac{\overline C}{Nq^2}
+\frac{\overline{L^2}}{N^2q},
\qquad
z=\frac qN\mathfrak B^2,
\tag{22}
\]

and yields a small normalized energy allowance only when \(z\to0\), together with its stated shape hypotheses. If \(S=\sum_{\lambda_i>0}\lambda_i=\frac12\sum_i|\lambda_i|\), the positive-negative and zero cross pairs in (2) already contribute at least \(NS\). Consequently \(L_\lambda\le2C_\lambda/N\), but (17) then supplies only \(\overline L/N\le8DN/\kappa\). This available upper estimate grows with rank at every fixed \(\kappa\); it supplies no small \(z\). It is not a lower bound on the actual recovery cost or evidence that a better construction is impossible. The vanishing representation entropy in (18) does not control this energy allowance or the multiplicity trace.

If fixed-\(\kappa\) penalized pressure limits were proved and (21) were established, the original physical pressure would have a full-sequence rank limit by the squeeze in (13). Neither premise is proved here. Even that pressure conclusion would leave the required energy derivative, regulator removal, and exact low-temperature coefficient to establish separately.
