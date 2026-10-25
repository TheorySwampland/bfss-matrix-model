# Directional curvature weighted cover

The affine Mehler penalty admits an explicit lower bound that does not divide by the largest frequency or the largest matrix norm. It preserves the penalty of a noncommuting block when an arbitrarily distant commuting block is added. The full nonlinear heat comparison then replaces the number of orbit-cover centers by a sum of these energy weights.

The exact local analytic input is [displaced affine Mehler penalty](displaced-affine-mehler-penalty.md). This note supplies a new dual lower bound, its behavior under an actual common reducing decomposition, and the weighted orbit-cover consequence. The [entry](../ENTRY.md) was read in full, and the Markdown style skill was applied. No uniform coercivity by distance to commuting is asserted.

## Directional quantity

Let \(B\) be a traceless Hermitian nine-tuple of size \(n\). On the real Hilbert–Schmidt tuple space, define

\[
\begin{aligned}
(\mathcal L_BY)_{IJ}
&=[B_I,Y_J]_R+[Y_I,B_J]_R,
\qquad [X,Y]_R=-i[X,Y],\\
\Omega_B&=(\mathcal L_B^\dagger\mathcal L_B)^{1/2},\\
A_{\tau,B}&=\Omega_B\tanh(\tau\Omega_B/2),
\qquad \tau>0.
\end{aligned}
\tag{1}
\]

For \(L>0\), the retained displacement penalty is

\[
\mathcal P_{\tau,L}(B)
=
\inf_{\substack{Y\in\operatorname{Herm}_0(n)^9\\
\max_I\|Y_I\|_{\rm op}\le L}}
\left\langle B/2+Y,\,
A_{\tau,B}(B/2+Y)\right\rangle.
\tag{2}
\]

Define

\[
\begin{aligned}
\Phi_\tau(B)
&=\langle B,A_{\tau,B}B\rangle,\\
S_\tau(B)
&=\sum_{I=1}^9
\left\|(A_{\tau,B}B)_I\right\|_1,
\end{aligned}
\tag{3}
\]

where \(\|\cdot\|_1\) is the matrix trace norm. The explicit lower bound is

\[
\boxed{
\mathcal P_{\tau,L}(B)
\ge
\mathcal D_{\tau,L}(B)
:=
\frac{\bigl(\Phi_\tau(B)/2-LS_\tau(B)\bigr)_+^2}
{\Phi_\tau(B)}.
}
\tag{4}
\]

The right side is defined as zero when \(\Phi_\tau(B)=0\).

To prove (4), abbreviate \(A=A_{\tau,B}\) and \(\Phi=\Phi_\tau(B)\). For every admissible \(Y\), operator/trace-norm duality gives

\[
\begin{aligned}
\left\langle B,A(B/2+Y)\right\rangle
&=\frac{\Phi}{2}+\sum_I\operatorname{Tr}((AB)_IY_I)\\
&\ge\frac{\Phi}{2}-L\sum_I\|(AB)_I\|_1
=\frac{\Phi}{2}-LS_\tau(B).
\end{aligned}
\tag{5}
\]

Cauchy–Schwarz for the positive semidefinite quadratic form \(A\) gives

\[
\left|\left\langle B,A(B/2+Y)\right\rangle\right|^2
\le
\Phi\left\langle B/2+Y,A(B/2+Y)\right\rangle.
\tag{6}
\]

If the last member of (5) is positive, combine (5)–(6) and divide by \(\Phi\). Otherwise the claimed lower bound is zero. Taking the infimum proves (4). This proof permits a nontrivial kernel of \(A\) and never replaces \(A\) by its largest eigenvalue.

For instance, whenever

\[
\Phi_\tau(B)\ge4L S_\tau(B),
\tag{7}
\]

one has

\[
\boxed{\mathcal P_{\tau,L}(B)\ge\Phi_\tau(B)/16.}
\tag{8}
\]

## Vanishing and scale

For positive \(\tau\), the scalar function \(x\tanh(\tau x/2)\) vanishes exactly at \(x=0\). Moreover

\[
\mathcal L_BB=2([B_I,B_J]_R)_{I<J}.
\tag{9}
\]

Consequently

\[
\boxed{
\Phi_\tau(B)=0
\quad\Longleftrightarrow\quad
[B_I,B_J]=0\ \text{for all }I,J.
}
\tag{10}
\]

This is a statement about \(\Phi_\tau\), not about the infimum in (2): a fixed-width tube can have zero displacement penalty even when its center is not commuting.

The homogeneous large-frequency quantity is

\[
\Phi_\infty(B)=\langle B,\Omega_BB\rangle.
\tag{11}
\]

It has the same zero set and obeys \(\Phi_\infty(tB)=t^3\Phi_\infty(B)\) for \(t\ge0\). Fix a noncommuting tuple \(B_0\). Since \(\Omega_{tB_0}=t\Omega_{B_0}\), finite-dimensional spectral calculus gives

\[
\begin{aligned}
t^{-3}\Phi_\tau(tB_0)
&\longrightarrow\Phi_\infty(B_0)>0,\\
t^{-2}S_\tau(tB_0)
&\longrightarrow
\sum_I\|(\Omega_{B_0}B_0)_I\|_1.
\end{aligned}
\tag{12}
\]

The zero-frequency components contribute zero to both limits. Thus (7) eventually holds on every fixed noncommuting ray, and (8) gives cubic suppression there. No rate uniform over varying directions or matrix sizes is inferred.

## Common reducing block

Suppose \(B\) has an actual orthogonal common reducing decomposition,

\[
B_I=\bigoplus_{\alpha=1}^s
\left(c_{I\alpha}I_{n_\alpha}+B^0_{I\alpha}\right),
\qquad
\operatorname{Tr}B^0_{I\alpha}=0.
\tag{13}
\]

The scalar centers \(c_{I\alpha}\) may have arbitrary diameter. There is an orthogonal decomposition of the full tuple-coordinate space into the within-block traceless subspaces, the block-scalar subspace, and the off-block subspace. The map \(\mathcal L_B\) takes each color-block sector into the corresponding two-form sector. Its squared operator, and therefore \(A_{\tau,B}\), reduce these subspaces.

On a within-block traceless subspace, \(\mathcal L_B\) agrees with \(\mathcal L_{B^0_\alpha}\); the scalar center cancels from every commutator. On the block-scalar subspace, it is zero. Since \(B\) itself has no off-block part,

\[
\boxed{
A_{\tau,B}B
=
\bigoplus_\alpha
A_{\tau,B^0_\alpha}B^0_\alpha.
}
\tag{14}
\]

The operator on a block of size one is understood as zero. Orthogonality and additivity of the trace norm on block-diagonal matrices give

\[
\boxed{
\Phi_\tau(B)=\sum_\alpha\Phi_\tau(B^0_\alpha),
\qquad
S_\tau(B)=\sum_\alpha S_\tau(B^0_\alpha).
}
\tag{15}
\]

In particular, adding a commuting block of any size, norm, or scalar position changes neither quantity for the existing noncommuting blocks. Frequencies in off-block directions can grow arbitrarily without changing (14)–(15).

There is also the stronger blockwise bound

\[
\boxed{
\mathcal P_{\tau,L}(B)
\ge
\sum_{\alpha=1}^s
\mathcal D_{\tau,L}(B^0_\alpha).
}
\tag{16}
\]

To see this, compress an admissible global fluctuation \(Y\) to its diagonal blocks \(Y_{\alpha\alpha}\). Each compression still has operator norm at most \(L\). It need not be tracefree, but its scalar part lies in the kernel of the within-block operator. The quadratic form in (2) is the sum of its within-block contributions and a nonnegative off-block contribution. Apply the proof of (4) to each within-block contribution: the duality estimate uses the actual \(Y_{\alpha\alpha}\) of norm at most \(L\), while the scalar part does not enter. This yields each summand in (16), and summing proves the claim.

The hypothesis in (13) is an exact common reducing decomposition. No blockwise statement is being applied to an arbitrary compression of an irreducible tuple.

## Far commuting color

For a concrete consequence, fix a noncommuting traceless \(m\times m\) tuple \(C\), and append a scalar color:

\[
B_I(t,D)
=
\begin{pmatrix}
tC_I+a_I(D)I_m&0\\
0&-ma_I(D)
\end{pmatrix}.
\tag{17}
\]

This tuple is traceless. The vector \(a(D)\) may tend to infinity at any rate relative to \(t\). Equations (15)–(16) give

\[
\Phi_\tau(B(t,D))=\Phi_\tau(tC),
\qquad
S_\tau(B(t,D))=S_\tau(tC),
\qquad
\mathcal P_{\tau,L}(B(t,D))
\ge\mathcal D_{\tau,L}(tC).
\tag{18}
\]

Hence, for fixed \(C,\tau,L\) and all sufficiently large \(t\),

\[
\mathcal P_{\tau,L}(B(t,D))
\ge c_{C,\tau,L}t^3,
\tag{19}
\]

uniformly in \(D\). The same conclusion holds with an arbitrary commuting block in place of the scalar color. This establishes that a far commuting center cannot dilute this local penalty for a growing noncommuting core.

The constant in (19) is not claimed uniform over \(m\) or over all core directions. The result addresses the loss from a distant commuting block, not the remaining angular covering problem.

## Weighted orbit assembly

Let \(n\le N\le\Lambda n\), \(\beta\ge\beta_0>0\), and let an invariant open Dirichlet domain \(\Omega\) have a finite orbit cover by arbitrary centers \(B_1,\ldots,B_J\) at fixed inner operator width \(a>0\). Use the outer width \(L=3a\) in the orbit partition from [uniform local core heat](uniform-local-core-heat.md). Let \(\mathscr V\) be any unitary auxiliary \(G\)-module, with invariant positive auxiliary operator \(\mathsf A\) of finite thermal trace.

For the original unshifted BFSS operator, the exact penalty in (2) gives

\[
\boxed{
\begin{aligned}
&\operatorname{Tr}_G
e^{-\beta(H_0^{\Omega,D}\otimes I+I\otimes\mathsf A)}
\\
&\qquad\le
e^{C_{\Lambda,\beta_0,a}n^2}
\left(
\sum_{j=1}^J
e^{-N\mathcal P_{\beta_0/2,\,3a}(B_j)/2}
\right)
\operatorname{Tr}_{\mathscr V}e^{-\beta\mathsf A}.
\end{aligned}
}
\tag{20}
\]

Here the full fermionic space remains present. To obtain (20), first warm only the nonnegative original BFSS operator to \(\beta_0\). Apply the same isometric orbit partition and IMS bound as in the unweighted theorem. For each resulting ordinary outer tube, the displaced local estimate is

\[
\log\operatorname{Tr}e^{-\beta_0H_{B_j}^{\rm tube}}
\le
C_{\Lambda,\beta_0,a}n^2
-\frac N2\mathcal P_{\beta_0/2,\,3a}(B_j).
\tag{21}
\]

The IMS cost is independent of the center. The spectral functional calculus and the operator-width domain are covariant under color conjugation, so \(\mathcal P\) is constant along each center orbit. Summing the ordinary local traces therefore retains the displayed center weights. The auxiliary thermal factor is never warmed and remains at the original \(\beta\).

Replacing \(\mathcal P\) by \(\mathcal D\) from (4), or by the block sum in (16) when an actual reducing decomposition is available, gives weaker but more explicit valid bounds.

## Remaining geometric estimate

Equation (20) reduces the global issue to a weighted covering sum. A bound

\[
\log\sum_j
e^{-N\mathcal P_{\beta_0/2,\,3a}(B_j)/2}
\le Cn^2+Cn\log(\mathrm e+D)
\tag{22}
\]

for a suitable radius-\(D\) invariant cover would give the corresponding global heat estimate.

The established unweighted residual cover has a cost proportional to \(n^2r^2\), where \(r\) is the normalized Hilbert–Schmidt distance to commuting. This note does not prove that (2) uniformly dominates \(nr^2\), nor that such a pointwise coercivity statement is necessary for (22). Weighted entropy can distinguish low-dimensional weakly penalized families from the entire residual shell.

The concrete progress is the full-fermion local weight, its exact transfer into the orbit-cover sum, and the explicit lower bound (4) that survives arbitrarily distant commuting blocks. Uniform weighted entropy near changing almost-commuting directions remains the unresolved step.

## Spin comparison

The directional penalty can be strictly stronger than subtracting the entire scalar bosonic vacuum energy from the local potential floor. The latter weight and its spin obstruction are proved in [local curvature floor weight](local-curvature-floor-weight.md). The same explicit family permits a direct evaluation of the new bound.

Let \(n=2j+1\), let \(J_1,J_2,J_3\) be the spin-\(j\) matrices, and set

\[
B_i=\frac tjJ_i\quad(1\le i\le3),
\qquad B_i=0\quad(4\le i\le9).
\tag{23}
\]

The identities \([J_i,J_j]=i\varepsilon_{ijk}J_k\) and \(\sum_iJ_i^2=j(j+1)I\) give

\[
|B|^2=nt^2\frac{j+1}{j},
\qquad
\mathcal L_B^\dagger\mathcal L_BB
=4(t/j)^2B.
\tag{24}
\]

For the second identity, \((\mathcal L_B^\dagger C_B)_i=\sum_j[B_j,[B_i,B_j]_R]_R=2(t/j)^2B_i\), and \(\mathcal L_BB=2C_B\). Thus \(B\) is an eigenvector of \(\Omega_B\) with eigenvalue \(2t/j\), and

\[
\begin{aligned}
A_{\tau,B}B&=\lambda B,
\qquad
\lambda=\frac{2t}{j}\tanh(\tau t/j),\\
\Phi_\tau(B)
&=\frac{2nt^3(j+1)}{j^2}\tanh(\tau t/j),\\
\frac{S_\tau(B)}{\Phi_\tau(B)}
&=\frac{\sum_{i=1}^3\|B_i\|_1}{|B|^2}
\le\frac{3nt}{nt^2(j+1)/j}
\le\frac3t.
\end{aligned}
\tag{25}
\]

Therefore \(t\ge12L\) implies the margin (7). If also \(0<\tau t/j\le1\), the elementary inequality \(\tanh x\ge x/2\) on \(0\le x\le1\) yields

\[
\boxed{
\mathcal P_{\tau,L}(B)
\ge\frac{\tau nt^4(j+1)}{16j^3},
\qquad
\frac N2\mathcal P_{\tau,L}(B)
\ge\frac{\tau t^4}{8}.
}
\tag{26}
\]

The last inequality uses \(N\ge n=2j+1\) and \(n^2(j+1)/j^3\ge4\).

Choose \(t=j^\alpha\) with \(1/2<\alpha<2/3\), keeping \(\tau,L\) fixed. The two conditions preceding (26) hold for all sufficiently large \(j\). The scalar potential-minus-vacuum weight in the companion note vanishes along this family, even though its normalized distance from commuting tends to infinity. In contrast, (26) gives the local full-fermion estimate

\[
\boxed{
\log\operatorname{Tr}e^{-bH_B^{\rm tube}}
\le C_{\Lambda,b,L}n^2-\frac b{16}j^{4\alpha},
\qquad \tau=b/2.
}
\tag{27}
\]

Since \(4\alpha>2\), this penalty exceeds the local extensive cost in magnitude. This is a concrete success of retaining the directional oscillator cancellation. It does not estimate the entropy of all nearby spin directions or replace the unresolved weighted covering bound (22).
