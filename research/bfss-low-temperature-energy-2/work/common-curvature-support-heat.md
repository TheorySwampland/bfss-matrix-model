# Common curvature support heat

The original physical BFSS Hamiltonian has an extensive local-to-global heat bound on a fixed-width neighborhood of the entire class whose commutators share a low-dimensional support modulo scalar identity. The support and the curvature may vary between configurations. The logarithmic radius cost is \(C(nr+n)\log(\mathrm e+D)\), and the gauge group is the original full \(SU(n)\).

The center need not commute or solve a prescribed shifted equation. The arbitrary-center local theorem retains its actual constant curvature inside the complete affine supercharge square. No fixed source is substituted into the original Hamiltonian.

The [entry](../ENTRY.md) was read in full, and the Markdown style skill was applied. The inputs are the actual-center geometric cover in [common curvature support cover](common-curvature-support-cover.md), read in full, and the arbitrary-center analytic theorem in [uniform local core heat](uniform-local-core-heat.md). These new deductions have not undergone independent review.

## Variable curvature class

For \(0\le r<n\), let \(\mathcal C_r(D)\) be the traceless Hermitian nine-tuples \(B\) with \(\max_I\|B_I\|_{\rm op}\le D\) for which there is a subspace \(W_B\subset\mathbb C^n\), of dimension at most \(r\), such that

\[
\boxed{
Q_B[B_I,B_J]_R Q_B=\gamma_{IJ}Q_B,
\qquad
Q_B[B_I,B_J]_R P_B=0,
}
\tag{1}
\]

where \(P_B\) projects onto \(W_B\), \(Q_B=I-P_B\), and \(\gamma_{IJ}\) are real scalars. Both \(W_B\) and the scalars may vary. Equivalently,

\[
[B_I,B_J]_R=J_{IJ}+\gamma_{IJ}I,
\qquad
J_{IJ}=P_BJ_{IJ}P_B,
\qquad
\gamma_{IJ}=-\frac{\operatorname{Tr}J_{IJ}}n.
\tag{2}
\]

The raw-support subclass has \(\gamma_{IJ}=0\). At \(r=0\), trace zero forces every commutator to vanish. At \(r=n\), define \(\mathcal C_n(D)\) to be the full operator-radius ball.

For \(D\ge1\) and a fixed \(w>0\), put

\[
\mathcal U_{r,w}(D)
=\left\{
X\in\mathfrak{su}(n)^9:
\inf_{B\in\mathcal C_r(D)}
\max_I\|X_I-B_I\|_{\rm op}<w
\right\}.
\tag{3}
\]

This is an open \(SU(n)\)-invariant set. The complementary space \(W_B^\perp\) is not assumed to reduce the tuple.

## Original physical theorem

Let \(H_{n,s}\) be the original rank-\(n\) BFSS Hamiltonian with kinetic coefficient \(1/(2n)\), its complete fermion module \(\mathscr F_n\), and an unchanged nonnegative scalar mass potential \(V_s\). Take any \(SU(n)\)-invariant open Dirichlet region
\(\Omega\subset\mathcal U_{r,w}(D)\).
Let \(M_\Omega\ge0\) be any lower bound for \(V_s\) on the original source region.

Let \(\mathscr V\) be any unitary \(SU(n)\)-module, and let \(A\ge0\) have spectral projections commuting with that representation and finite \(\operatorname{Tr}_{\mathscr V}e^{-\beta A}\). For every fixed \(\beta_0>0\),

\[
\boxed{
\begin{aligned}
&\operatorname{Tr}_{(L^2(\Omega)\otimes\mathscr F_n\otimes\mathscr V)^{SU(n)}}
e^{-\beta(H_{n,s}^{\Omega,D}\otimes I+I\otimes A)}\\
&\quad\le
\exp\!\left[
C_{\beta_0,w}n^2
+\kappa_{n,r}\log(\mathrm e+D)
-\beta M_\Omega
\right]
\operatorname{Tr}_{\mathscr V}e^{-\beta A},
\qquad \beta\ge\beta_0,
\\
&\kappa_{n,r}=9(2nr-r^2+n-r-1)\le C(nr+n).
\end{aligned}
}
\tag{4}
\]

The same coefficient formula at \(r=n\) is \(9(n^2-1)\). The operator superscript denotes the Dirichlet realization. Constants do not depend on the curvature values, their scalar parts, the support orientation, any spectral gap, or the auxiliary representation.

Thus \((r+1)\log(\mathrm e+D)=O(n)\) makes the exponent extensive. The trace is the full joint physical trace, with no separately neutral matrix sector. The same proof allows an inherited coefficient \(1/(2N)\) and stiffness \(N/2\), for \(n\le N\le\Lambda n\), with constants depending on \(\Lambda\).

## Arbitrary-center local input

For any center \(B\), translate \(X=B+Y\). In the original unshifted operator, the complete affine residual is

\[
E_0=[B,B]_R=\frac12\mathcal L_BB,
\qquad
(\mathcal L_BY)_{IJ}
=[B_I,Y_J]_R+[Y_I,B_J]_R.
\tag{5}
\]

The whole-supercharge inequality on a tube of fixed width \(L\) gives

\[
H_{n,0}^{B+\Omega,D}
\succeq\frac12H_{\rm aff}^{\Omega,D}-72n^2L^4,
\qquad
H_{\rm aff}
=-\frac1{2n}\Delta_Y+
\frac n2\|E_0+\mathcal L_BY\|^2+F_n(B).
\tag{6}
\]

The affine term is positive. Translation \(Z=Y+B/2\) removes \(E_0\), but also translates the domain. Its radius is unchanged. The homogeneous bosonic oscillator together with the full constant \(F_n(B)\) has nonnegative vacuum energy. A translated soft-ball Mehler estimate and the bound
\(\sup_{k\ge0}(k/2)\log_+(\mathcal A/k)=\mathcal A/(2\mathrm e)\)
therefore prove

\[
\boxed{
\operatorname{Tr}_{L^2(B+\Omega)\otimes\mathscr F_n}
e^{-bH_{n,0}^{B+\Omega,D}}
\le e^{C_{b,L}n^2}
}
\tag{7}
\]

for any open \(\Omega\subset\{Y:\max_I\|Y_I\|_{\rm op}<L\}\), uniformly in every \(B\). This is the self-contained local theorem proved in the cited analytic note; it needs no curvature-rank hypothesis.

In particular, no scalar contribution from a source chosen to cancel \([B,B]\) is added to \(H_{n,0}\). The actual nonlinear \(F_n(B+Y)\) and quartic commutator are retained before the complete form comparison.

## Full gauge assembly

Choose \(\eta=\min\{w/4,1/4\}\). The variable-support covering theorem supplies actual centers in \(\mathcal C_r(D)\), with full-\(SU(n)\) orbit operator mesh \(\eta\), and

\[
\log J\le Cn^2+
\kappa_{n,r}\log(1+D/\eta).
\tag{8}
\]

The source lies in the union of their orbit balls of radius \(2w\). Use the arbitrary-center orbit transfer from the local heat note: seeds have width \(4w\), outer ordinary tubes have width \(6w\), and the invariant convolution scale is \(w/2\). The physical IMS loss is \(O_w(n^2)\), independent of \(J\).

First retain the scalar source floor \(M_\Omega\), then warm the remaining original nonnegative BFSS operator to \(\beta_0\). Apply the ambient isometry and (7) at this one fixed temperature. The auxiliary factor remains at \(\beta\). This gives

\[
Z_{{\rm phys},\Omega}(\beta;A)
\le
e^{C_{\beta_0,w}n^2+\log J-\beta M_\Omega}
\operatorname{Tr}_{\mathscr V}e^{-\beta A}.
\tag{9}
\]

Equation (8) proves (4). No common curvature is assumed across the centers. The original Hamiltonian is globally \(SU(n)\)-covariant, and every ordinary local comparison uses that same Hamiltonian. Aligning a support in the geometric proof is only a pointwise coverage argument; no moving support projection is differentiated.

## Commuting tuple plus a low-rank perturbation

Suppose \(C_1,\ldots,C_9\) commute, and \(E_I\) are Hermitian with a common range in a subspace \(S\) of dimension at most \(q\). Let \(B=C+E\) be traceless; scalar corrections may be absorbed into the commuting tuple when needed. Hermiticity gives \(E_I=P_SE_IP_S\).

Every commutator of \(B\) is supported on

\[
T=S+\sum_{I=1}^9 C_IS,
\qquad
\dim T\le10q.
\tag{10}
\]

Indeed,
\([B_I,B_J]=[C_I,E_J]+[E_I,C_J]+[E_I,E_J]\);
each term and its adjoint have range in \(T\). Hence
\[
B\in\mathcal C_{\min(n,10q)}^0(D)
\quad\text{whenever }\max_I\|B_I\|_{\rm op}\le D.
\]
The perturbation amplitudes are unrestricted apart from the radius of the actual tuple \(B\). A fixed global operator-width residual added to \(B\) is covered by (4), with logarithmic radius cost \(O((nq+n)\log(\mathrm e+D))\).

This includes a growing commuting core with an arbitrary small defining-space buffer. For a rank-\(q\) buffer \(Q\), choose a commuting block-diagonal reference whose core is the given commuting core and whose buffer blocks are scalar. A scalar choice makes the whole reference traceless. The difference \(E\), containing every arbitrary buffer-incident entry, has common range in

\[
S=Q\mathbb C^n+
\sum_{I=1}^9\operatorname{ran}(P E_IQ),
\qquad \dim S\le10q,
\qquad P=I-Q.
\tag{11}
\]

Applying (10) gives the harmless common-support budget \(r\le\min(n,100q)\). Thus an invariant Dirichlet region within fixed operator width of this class has the same \(Cn^2+C(nq+n)\log(\mathrm e+D)\) heat bound. A bounded internal error in the commuting core belongs to that fixed-width residual. No bound on the arbitrary buffer amplitudes is introduced.

## Scope

The curvature-support class is larger than the class of matrices with low-rank commutators. For example, a commutator proportional to \(I-nP\), with \(P\) rank one, has projective support rank one although its matrix rank is full. Such examples can be irreducible; an invariant complementary block is unnecessary.

The theorem concerns a fixed operator-width neighborhood of the stated bounded center class. It does not prove that every low-potential configuration belongs to that neighborhood, or that a general matrix tuple has such a curvature support. The low-rank perturbation and buffer statements above are concrete sufficient conditions.

All coordinates and original fermions remain dynamic. There is no frozen-source replacement, background-field integration, or discarded mixed buffer term. The source trace is Dirichlet; a full-space heat trace with an inserted spatial cutoff requires its own comparison.
